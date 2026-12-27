"""Query a venue review database built by build_venue_review_db.py (ICLR, NeurIPS, ICML, ...).

    python venue_reviews.py iclr2026 --summary                 # scope, outcome shares, mean ratings, themes
    python venue_reviews.py neurips2026 --reviews --grep baseline -n 5 --seed 1
    python venue_reviews.py iclr2026 --meta --outcome rejected --title calibrat -n 3

The first argument is a bundled snapshot name (assets/<name>_reviews.db) or a path to a .db file.
Always read the scope line first: for NeurIPS and ICML only accepted papers (plus opt-in rejected ones) are public,
so outcome shares there are NOT acceptance rates. Excerpts are for calibrating a mock referee report or a reply;
never paste them into a paper and never present one as a review of the author's own paper.
"""
import argparse
import json
import random
import re
import sqlite3
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
THEMES = {
    "missing baselines/comparisons": r"baseline|comparison",
    "insufficient evidence": r"insufficient|not (sufficient|enough|convinc)|lack(s|ing)? (of )?(evidence|experiment)"
                             r"|limited (experiment|evaluation|comparison)|unconvinc",
    "theory/assumptions": r"theor|assumption|proof|derivation",
    "clarity/presentation": r"clarity|unclear|writing|presentation|hard to follow|typo",
    "novelty/prior-work overlap": r"novel|prior work|overlap|existing work|related work",
    "statistics": r"variance|significance|confidence interval|seed|statistical",
    "claims overreach": r"overclaim|unsupported|too strong|not backed|not (well[- ])?supported",
}


def open_db(name):
    p = Path(name)
    if not p.exists():
        p = ASSETS / f"{name}_reviews.db"
    if not p.exists():
        sys.exit(f"No database {name!r}; available: {sorted(x.stem for x in ASSETS.glob('*_reviews.db'))}")
    return p, sqlite3.connect(p)


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "-"


def summary(db, path):
    meta = dict(db.execute("select key, value from meta"))
    print(f"Database: {path}\nVenue: {meta.get('venue')}  built {meta.get('built')}  sample: {meta.get('sample')}")
    print(f"SCOPE: {meta.get('public_scope')}")
    print(f"Public population by outcome: {meta.get('population_by_outcome')} (n = {meta.get('n_public')})")
    rows = db.execute("select outcome, count(*), avg(mean_rating), avg(n_reviews) from papers group by outcome "
                      "order by count(*) desc").fetchall()
    n = sum(r[1] for r in rows)
    print(f"\nIn this database: {n} papers")
    for o, c, r, k in rows:
        print(f"  {o:14s} {c:6d} ({pct(c, n)})  mean rating {r if r is None else round(r, 2)}  "
              f"reviews/paper {round(k or 0, 1)}")
    if meta.get("text", "full") != "full":
        print(f"\nReview text: {meta['text']}. Theme shares and excerpts need a full local copy.")
        return
    print("\nShare of reviews mentioning each theme, by paper outcome (keyword match; approximate):")
    texts = db.execute("select p.outcome, r.text from reviews r join papers p using(forum)").fetchall()
    outcomes = sorted({o for o, _ in texts})
    print("  " + " " * 30 + "".join(f"{o[:12]:>14s}" for o in outcomes))
    for name, rx in THEMES.items():
        cells = []
        for o in outcomes:
            sub = [t or "" for oo, t in texts if oo == o]
            cells.append(pct(sum(bool(re.search(rx, t, re.I)) for t in sub), len(sub)))
        print(f"  {name:30s}" + "".join(f"{c:>14s}" for c in cells))


def excerpts(db, a, meta_reviews):
    text = dict(db.execute("select key, value from meta")).get("text", "full")
    if text != "full":
        sys.exit(f"This copy has no review text ({text}). Use a full copy built with build_venue_review_db.py.")
    where, args = [], []
    if a.outcome:
        where.append("p.outcome = ?"); args.append(a.outcome)
    for w in a.title or []:
        where.append("p.title like ?"); args.append(f"%{w}%")
    if meta_reviews:
        sql = "select p.title, p.outcome, p.decision, p.meta_review from papers p"
        where.append("p.meta_review is not null")
    else:
        sql = "select p.title, p.outcome, r.rating, r.text from reviews r join papers p using(forum)"
    if where:
        sql += " where " + " and ".join(where)
    rows = db.execute(sql, args).fetchall()
    if a.grep:
        rows = [r for r in rows if re.search(a.grep, r[3] or "", re.I)]
    random.Random(a.seed).shuffle(rows)
    print(f"{len(rows)} matching; showing {min(a.n, len(rows))} (seed {a.seed})\n")
    for title, outcome, x, text in rows[:a.n]:
        print(f"--- {title} [{outcome}; {'decision' if meta_reviews else 'rating'}: {x}]")
        t = (text or "").strip()
        print(t[:a.chars] + (" ..." if len(t) > a.chars else "") + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("db", help="snapshot name (e.g. iclr2026) or path to a .db file")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--summary", action="store_true")
    g.add_argument("--reviews", action="store_true", help="print review excerpts")
    g.add_argument("--meta", action="store_true", help="print meta-review (area chair) excerpts")
    ap.add_argument("--outcome", choices=["accepted", "rejected", "withdrawn", "desk_rejected", "unknown"])
    ap.add_argument("--title", nargs="+", help="words that must all appear in the title")
    ap.add_argument("--grep", help="regular expression the text must match")
    ap.add_argument("-n", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--chars", type=int, default=1200)
    a = ap.parse_args()
    path, db = open_db(a.db)
    if a.summary:
        summary(db, path)
    else:
        excerpts(db, a, a.meta)


if __name__ == "__main__":
    main()
