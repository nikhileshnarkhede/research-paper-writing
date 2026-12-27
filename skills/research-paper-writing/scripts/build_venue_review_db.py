"""Build a review database for an OpenReview venue (ICLR, NeurIPS, ICML, ...) like the bundled TMLR one.

    python build_venue_review_db.py ICLR.cc/2026/Conference iclr2026_reviews.db
    python build_venue_review_db.py NeurIPS.cc/2026/Conference neurips2026_reviews.db --sample 1000 --seed 0

Uses the official openreview-py client (pip install openreview-py) with YOUR OpenReview account: set the environment
variables OPENREVIEW_USERNAME and OPENREVIEW_PASSWORD yourself before running (never paste them into a chat).
It reads only what is public, downloads the venue in pages of 1,000 submissions with their replies, and writes SQLite.

Scope warning, stored in the database's meta table and printed at the end:
- ICLR publishes reviews of every submission, so outcome shares are real base rates.
- NeurIPS and ICML publish reviews of accepted papers only, plus rejected papers whose authors opted in. Outcome
  shares there are NOT acceptance rates; use those databases only for what reviewers write.
With --sample N, a seeded simple random sample of N papers is kept (in_sample = 1); the meta table keeps the
population counts per outcome so shares can be checked against the full public set.
"""
import argparse
import datetime
import json
import random
import re
import sqlite3
import sys

ALL_PUBLIC = ("ICLR.cc",)  # venues known to publish reviews of rejected and withdrawn submissions too
REVIEW_TEXT_KEYS = ("summary", "strengths", "weaknesses", "strengths_and_weaknesses", "questions", "limitations",
                    "key_questions_for_authors", "final_justification", "review")
META_TEXT_KEYS = ("metareview", "meta_review", "summary", "reviewer_concerns", "reviewer_scores", "final_justification")
RATING_KEYS = ("rating", "overall_recommendation", "recommendation")


def val(content):
    return {k: (v.get("value") if isinstance(v, dict) else v) for k, v in (content or {}).items()}


def kind(invitations):
    for inv in invitations or []:
        tail = inv.split("/-/")[-1]
        for k in ("Official_Review", "Meta_Review", "Decision", "Withdrawal", "Desk_Reject"):
            if tail.startswith(k):
                return k
    return None


def number(x):
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return float(x)
    m = re.match(r"\s*(-?\d+(\.\d+)?)", str(x))
    return float(m.group(1)) if m else None


def rating(review):
    for k in RATING_KEYS:
        if review.get(k) is not None:
            return number(review[k])
    return None


def outcome(venue_id, venueid, decision):
    v = venueid or ""
    if v.endswith("Withdrawn_Submission"):
        return "withdrawn"
    if v.endswith("Desk_Rejected_Submission") or (decision or "").lower().startswith("desk"):
        return "desk_rejected"
    if v.endswith("Rejected_Submission") or (decision or "").lower().startswith("reject"):
        return "rejected"
    if v == venue_id or (decision or "").lower().startswith("accept"):
        return "accepted"
    return "unknown"


def compact(venue_id, note):
    if isinstance(note, dict):
        sub = note
    else:  # openreview-py Note: to_json() drops details (the replies) and number, so add them back
        sub = note.to_json()
        sub["details"] = getattr(note, "details", None) or {}
        sub["number"] = getattr(note, "number", None)
    s = val(sub.get("content"))
    rec = {"forum": sub.get("forum") or sub.get("id"), "number": sub.get("number"), "title": s.get("title"),
           "keywords": s.get("keywords"), "primary_area": s.get("primary_area"), "abstract": s.get("abstract"),
           "venue_label": s.get("venue"), "venueid": s.get("venueid"), "reviews": [], "meta": None, "decision": None}
    replies = (sub.get("details") or {}).get("replies") or []
    for r in replies:
        k = kind(r.get("invitations"))
        c = val(r.get("content"))
        if k == "Official_Review":
            rec["reviews"].append(c)
        elif k == "Meta_Review":
            rec["meta"] = c
        elif k == "Decision":
            rec["decision"] = c.get("decision")
        elif k == "Desk_Reject":
            rec["decision"] = "Desk Reject"
    rec["outcome"] = outcome(venue_id, rec["venueid"], rec["decision"])
    return rec


def fetch(venue_id):
    import os
    import openreview  # official client; reads OPENREVIEW_USERNAME / OPENREVIEW_PASSWORD from the environment
    if not (os.environ.get("OPENREVIEW_USERNAME") and os.environ.get("OPENREVIEW_PASSWORD")):
        sys.exit("Set OPENREVIEW_USERNAME and OPENREVIEW_PASSWORD in this terminal first; anonymous requests are "
                 "blocked by OpenReview's bot check.")
    client = openreview.api.OpenReviewClient(baseurl="https://api2.openreview.net")
    print(f"Logged in as {client.profile.id if client.profile else None}; downloading {venue_id} ...", flush=True)
    notes = client.get_all_notes(invitation=f"{venue_id}/-/Submission", details="replies")
    return [compact(venue_id, n) for n in notes]


def txt(x):
    return x if x is None or isinstance(x, (str, int, float)) else json.dumps(x)


def write_db(path, venue_id, recs, sample, seed, scores_only=False):
    keep = set(range(len(recs)))
    if sample and sample < len(recs):
        keep = set(random.Random(seed).sample(range(len(recs)), sample))
    db = sqlite3.connect(path)
    db.executescript("""
        DROP TABLE IF EXISTS papers; DROP TABLE IF EXISTS reviews; DROP TABLE IF EXISTS meta;
        CREATE TABLE papers(forum TEXT PRIMARY KEY, number INT, title TEXT, keywords TEXT, primary_area TEXT,
            outcome TEXT, decision TEXT, venue_label TEXT, n_reviews INT, mean_rating REAL, meta_review TEXT,
            abstract TEXT, in_sample INT);
        CREATE TABLE reviews(forum TEXT, rating REAL, confidence REAL, text TEXT, fields_json TEXT);
        CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
    """)
    pop = {}
    for i, r in enumerate(recs):
        pop[r["outcome"]] = pop.get(r["outcome"], 0) + 1
        if i not in keep:
            continue
        ratings = [rating(v) for v in r["reviews"]]
        ratings = [x for x in ratings if x is not None]
        meta = r["meta"] or {}
        db.execute("INSERT OR REPLACE INTO papers VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            r["forum"], r["number"], txt(r["title"]), json.dumps(r["keywords"]), txt(r["primary_area"]), r["outcome"],
            txt(r["decision"]), txt(r["venue_label"]), len(r["reviews"]),
            sum(ratings) / len(ratings) if ratings else None,
            None if scores_only else ("\n\n".join(f"{k}: {txt(meta[k])}" for k in META_TEXT_KEYS if meta.get(k)) or None),
            None if scores_only else txt(r["abstract"]), 1 if sample else 0))
        for v in r["reviews"]:
            text = "\n\n".join(f"{k}: {txt(v[k])}" for k in REVIEW_TEXT_KEYS if v.get(k))
            db.execute("INSERT INTO reviews VALUES (?,?,?,?,?)", (
                r["forum"], rating(v), number(v.get("confidence")), None if scores_only else text,
                json.dumps({k: x for k, x in v.items() if k not in REVIEW_TEXT_KEYS and not
                            (scores_only and isinstance(x, str) and len(x) > 40)})))
    scope = ("all submissions (true base rates)" if venue_id.startswith(ALL_PUBLIC)
             else "accepted papers plus opt-in rejected papers only: outcome shares are NOT acceptance rates")
    info = {"venue": venue_id, "built": datetime.date.today().isoformat(), "public_scope": scope,
            "population_by_outcome": json.dumps(pop), "n_public": str(len(recs)),
            "sample": str(sample or "all"), "seed": str(seed),
            "text": "none (scores and outcomes only; rebuild locally for review text)" if scores_only else "full"}
    db.executemany("INSERT INTO meta VALUES (?,?)", info.items())
    db.commit()
    return info


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("venue_id", help="OpenReview venue id, e.g. ICLR.cc/2026/Conference")
    ap.add_argument("db_path")
    ap.add_argument("--sample", type=int, default=0, help="keep a seeded random sample of N papers (0 = all)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--from-json", help="build from a JSON list of compact records instead of downloading")
    ap.add_argument("--scores-only", action="store_true",
                    help="leave out review, meta-review and abstract text (for public copies)")
    ap.add_argument("--save-json", help="also save the downloaded compact records to this JSON file")
    a = ap.parse_args()
    if a.from_json:
        recs = json.load(open(a.from_json, encoding="utf-8"))
    else:
        recs = fetch(a.venue_id)
        if a.save_json:
            json.dump(recs, open(a.save_json, "w", encoding="utf-8"))
    n_rev = sum(len(r["reviews"]) for r in recs)
    print(f"{len(recs)} submissions, {n_rev} reviews, {sum(1 for r in recs if r['meta'])} meta-reviews", flush=True)
    if recs and n_rev == 0:
        sys.exit("No reviews were collected: the replies did not come through. Not writing the database.")
    info = write_db(a.db_path, a.venue_id, recs, a.sample, a.seed, a.scores_only)
    for k, v in info.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    sys.exit(main())
