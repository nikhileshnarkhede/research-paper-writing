"""Print real TMLR review excerpts from the paper database, as exemplars for a mock referee report or a rebuttal.

    python scripts/sample_reviews.py [DB] [--db PATH] [--title WORD ...] [--text WORD ...] [--all-words]
                                     [--outcome accepted|rejected|any] [--claims yes|no|any] [--topic-only]
                                     [--decisions] [--titles] [--shares] [-n N] [--seed S]

Database (opened read-only): by default the bundled snapshot (assets/tmlr_reviews_full.db). Prefer the live copy at
D:\\ML_AI\\LLM\\Paper DataBase\\tmlr_reviews_full.db when it is accessible (it may be newer): copy it into the sandbox
first and pass the copy with --db PATH. The first output line names the file and says whether it is the bundled one.
Why: published reviews show how reviewers at a venue structure and word their requests. Use the excerpts to calibrate
a mock referee report (which requests are typical, how critical and strengthening changes are worded) and to see what
editors cite when they decide. Never paste an excerpt into a paper, a rebuttal or a review, and never present one as a
review of the author's own paper. Paper titles and forum ids (OpenReview links) may be given to the author as pointers.
Matching: a WORD matches as a case-insensitive substring; "%" and "_" are ordinary characters. --title and --text
match when any of their words occurs; with --all-words every word must occur.
Limits: the stored text is cut. In the Oct 2026 snapshot batch b1 keeps 500 characters per review field, 700 of the
editor's text on claims and 300 on audience; batches b2 and b3 keep 400, 600 and 250; titles keep 100 (all counted in
UTF-16 units, so a character beyond U+FFFF, such as an emoji, counts as two). The script reads these caps from the
database (the longest stored value of each field per batch) and marks every text that reaches its cap with "[...]",
so the longest value of a field in a batch is always marked, cut or not. The topic flag is keyword-based. Sampling
is deterministic for a given --seed, so a run can be repeated exactly.
Counts: the reviews table has 4,197 rows in the Oct 2026 snapshot, but only 3,171 hold review text (every paper
carries one empty row, and 139 reviews have text without the yes/no answers). Excerpts come only from rows with text,
and the claims-No share in their header is taken over the reviews that answered, so it is higher than the per-row
share printed by analyze_tmlr_db.py (which divides by all rows). --shares prints every share on both bases, labelled;
which basis to quote: the Counting caveat in references/reality-and-topic-selection.md, section 3.

Examples (run from the skill folder; the "#" line under each command explains it):
    python scripts/sample_reviews.py --title calibrat --claims no -n 5
        # how a "No" on claims is argued
    python scripts/sample_reviews.py --text baseline --outcome rejected
        # baseline requests on rejected papers
    python scripts/sample_reviews.py --decisions --outcome rejected --title conformal
        # what editors wrote when rejecting
    python scripts/sample_reviews.py --titles --title calibration confidence --all-words -n 20
        # the papers with both words in the title, and their outcome
    python scripts/sample_reviews.py --shares --topic-only
        # shares of "No" answers per outcome among the topic-relevant papers, on both bases
"""
import argparse
import os
import random
import sqlite3
import sys
import textwrap
from pathlib import Path

DEFAULT_DB = Path(__file__).resolve().parent.parent / "assets" / "tmlr_reviews_full.db"
CUT_FIELDS = ("title", "decision_claims", "decision_audience", "requested", "strengths_weaknesses")
SHARES_SQL = (   # one row per outcome: review rows, answered, claims No, audience No, papers, with a No, with an answer
    "select p.outcome, count(r.forum), sum(r.claims in ('Yes','No')), sum(r.claims = 'No'), sum(r.audience = 'No'), "
    "count(distinct p.forum), count(distinct case when r.claims = 'No' then p.forum end), "
    "count(distinct case when r.claims in ('Yes','No') then p.forum end) "
    "from papers p left join reviews r on r.forum = p.forum where {} group by p.outcome")


def read_caps(db):
    """Cap of every (batch, field): the longest value stored there, in UTF-16 units (the unit the batch was cut in)."""
    db.create_function("units", 1, lambda text: None if text is None else len(str(text).encode("utf-16-le")) // 2)
    rows = db.execute(
        "select p.batch, max(units(p.title)), max(units(p.decision_claims)), max(units(p.decision_audience)), "
        "max(units(r.requested)), max(units(r.strengths_weaknesses)) "
        "from papers p left join reviews r on r.forum = p.forum group by p.batch")
    return {(batch, field): length for batch, *lengths in rows for field, length in zip(CUT_FIELDS, lengths)}


def clean(text, cap):
    """The text on one line, marked "[...]" when its raw length in UTF-16 units (before collapsing) reaches the cap."""
    line = " ".join((text or "").split())
    return line + " [...]" if line and cap and len(text.encode("utf-16-le")) // 2 >= cap else line


def show(label, text, cap):
    text = clean(text, cap)
    if text:
        print(textwrap.fill(f"{label}: {text}", width=118, initial_indent="    ", subsequent_indent="      "))


def word_match(columns, words, every, args):
    """SQL for: any word (with every: each word) occurs in one of the columns. Case-insensitive, no wildcards."""
    parts = []
    for word in words:
        parts.append("(" + " or ".join(f"instr(lower(coalesce({col},'')), ?) > 0" for col in columns) + ")")
        args.extend([word.lower()] * len(columns))
    return "(" + (" and " if every else " or ").join(parts) + ")"


def pct(a, b, digits=0):
    return f"{100 * a / b:.{digits}f}%" if b else "-"


def main():
    ap = argparse.ArgumentParser(description=__doc__, usage=argparse.SUPPRESS,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("db", nargs="?", metavar="DB", help="database file; kept for compatibility, --db PATH wins")
    ap.add_argument("--db", dest="db_option", metavar="PATH", help="database file (default: the bundled snapshot)")
    ap.add_argument("--title", nargs="+", action="extend", default=[], metavar="WORD",
                    help="paper title contains any of these words")
    ap.add_argument("--text", nargs="+", action="extend", default=[], metavar="WORD",
                    help="review text (with --decisions: decision text) contains any of these words")
    ap.add_argument("--all-words", action="store_true", help="--title and --text must contain every word, not any")
    ap.add_argument("--outcome", choices=["accepted", "rejected", "any"], default="any", help="outcome of the paper")
    ap.add_argument("--claims", choices=["yes", "no", "any"], default="any",
                    help="this reviewer's answer on claims and evidence; with --decisions: papers where a reviewer "
                         "answered No (no), or where every answer was Yes (yes; papers without answers are left out)")
    ap.add_argument("--topic-only", action="store_true",
                    help="only papers flagged topic-relevant (calibration, uncertainty, ...)")
    ap.add_argument("--decisions", action="store_true", help="show editor decision texts instead of reviewer excerpts")
    ap.add_argument("--titles", action="store_true",
                    help="list the matching papers (outcome, title, forum id) without review text; uses only "
                         "--title, --all-words, --topic-only, --outcome, -n and --seed")
    ap.add_argument("--shares", action="store_true",
                    help='print, per outcome, the share of "No" answers on claims and on audience (of all review '
                         "rows; of rows that answered) and the share of papers with at least one claims No (of all "
                         "papers; of papers with an answered review); uses only --title, --all-words, --topic-only "
                         "and --outcome")
    ap.add_argument("-n", type=int, default=6, metavar="N", help="how many to print (default 6)")
    ap.add_argument("--seed", type=int, default=0, metavar="S", help="sampling seed (default 0)")
    a = ap.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for word in a.title + a.text:   # a database path written after --title or --text would become a search word
        named = Path(word)   # a bare word that only equals a file name in the current folder stays a search word
        if word.lower().endswith(".db") or (os.path.isfile(named) and (named.suffix or named.name != word)):
            ap.error(f'"{named.name}" looks like a file, not a search word: give the database with --db PATH')
    path = Path(next((given for given in (a.db_option, a.db) if given is not None), DEFAULT_DB))
    if not os.path.isfile(path):   # never raises OSError; Path.is_file can, on Python 3.11 and 3.12
        ap.error(f"database file not found: {path.name or path} (give an existing file with --db PATH)")
    bundled = os.path.isfile(DEFAULT_DB) and path.samefile(DEFAULT_DB)

    outcomes = ["accepted", "rejected"] if a.outcome == "any" else [a.outcome]
    where, args = (["1=1"], []) if a.outcome == "any" else (["p.outcome = ?"], [a.outcome])
    if a.topic_only:
        where.append("p.topic = 1")
    if a.title:
        where.append(word_match(["p.title"], a.title, a.all_words, args))
    if a.shares:
        sql = SHARES_SQL
    elif a.titles:
        sql = "select p.forum, p.title, p.outcome, p.batch from papers p where {} order by p.forum"
    elif a.decisions:
        where.append("length(coalesce(p.decision_claims,'')) > 0")
        if a.claims == "no":
            where.append("p.n_claims_no > 0")
        elif a.claims == "yes":   # every answer was Yes: a paper without any answered review does not count
            where.append("p.n_claims_no = 0 and exists (select 1 from reviews r where r.forum = p.forum "
                         "and r.claims in ('Yes','No'))")
        if a.text:
            where.append(word_match(["p.decision_claims", "p.decision_audience"], a.text, a.all_words, args))
        sql = ("select p.forum, p.title, p.outcome, p.batch, p.decision, p.ptype, p.n_claims_no, p.n_aud_no, "
               "p.decision_claims, p.decision_audience from papers p where {} order by p.forum")
    else:
        where.append("length(coalesce(r.requested,'')) + length(coalesce(r.strengths_weaknesses,'')) > 0")
        if a.claims != "any":
            where.append("r.claims = ?")
            args.append(a.claims.capitalize())
        if a.text:
            where.append(word_match(["r.requested", "r.strengths_weaknesses"], a.text, a.all_words, args))
        sql = ("select p.forum, p.title, p.outcome, p.batch, p.decision, p.ptype, r.claims, r.audience, r.requested, "
               "r.strengths_weaknesses from reviews r join papers p on p.forum = r.forum where {} "
               "order by p.forum, r.rowid")
    db = None
    try:   # every read happens here, before anything is printed
        uri = path.resolve().as_uri()   # a UNC path gives file://server/share/...; SQLite wants an empty authority
        db = sqlite3.connect(("file:////" + uri[7:] if uri[7] != "/" else uri) + "?mode=ro", uri=True)
        db.row_factory = sqlite3.Row
        rows = db.execute(sql.format(" and ".join(where)), args).fetchall()
        caps = {} if a.shares else read_caps(db)
    except sqlite3.Error as err:
        ap.error(f"{path.name} cannot be read as a review database ({err}); expected: a copy of tmlr_reviews_full.db")
    finally:
        if db is not None:
            db.close()

    print(f"Database: {path.name} ({'bundled snapshot' if bundled else 'copy given on the command line'})")
    flags = [f"--title {' '.join(a.title)}{' --all-words' if a.all_words else ''}"] if a.title else []
    flags += (["--topic-only"] if a.topic_only else []) + ([f"--outcome {a.outcome}"] if a.outcome != "any" else [])
    used = "Paper filters used: " + (", ".join(flags) or "none") + "."   # --shares and --titles use no other filter
    if a.shares:
        print(f'Shares of "No" answers. {used}\nTwo bases, to be named with every share that is quoted: "of all rows" '
              'counts every row of the reviews\ntable, answered or not; "of answered rows" counts the rows with a Yes '
              "or No on claims.")
        found = {row[0]: tuple(row)[1:] for row in rows}
        for outcome in outcomes:
            n_rows, answered, c_no, a_no, papers, p_no, p_answered = (v or 0 for v in found.get(outcome, [0] * 7))
            print(f"{outcome}: {n_rows} review rows, {answered} answered")
            for label, n_no in (("claims", c_no), ("audience", a_no)):
                print(f'  {label} "No": {n_no} = {pct(n_no, n_rows, 1)} of all rows, '
                      f"{pct(n_no, answered, 1)} of answered rows")
            print(f'  papers with at least one claims "No": {p_no} = {pct(p_no, papers, 1)} of all {papers} papers, '
                  f"{pct(p_no, p_answered, 1)} of the {p_answered} papers with an answered review")
        return

    split = ", ".join(f"{sum(r['outcome'] == outcome for r in rows)} {outcome}" for outcome in outcomes)
    if a.titles or a.decisions:
        print(f"Matched {len(rows)} " + (f"papers ({split}). {used}" if a.titles else f"editor decisions ({split})."))
    else:
        print(f"Matched {len(rows)} reviews with text on {len({r['forum'] for r in rows})} papers.")
        for outcome in outcomes:
            mine = [r["claims"] for r in rows if r["outcome"] == outcome]
            line = f"  {outcome}: {len(mine)} reviews"
            if a.claims == "any":   # the share is only informative when the sample was not filtered on it
                answered = [claims for claims in mine if claims in ("Yes", "No")]
                line += f", claims-No in {pct(answered.count('No'), len(answered))} of those that answered"
            print(line)
    if not rows:
        print("Nothing matched: loosen the filters (fewer words, no --all-words, --outcome any, --claims any, "
              "drop --topic-only).")
        return
    picked = random.Random(a.seed).sample(rows, min(max(a.n, 0), len(rows)))
    if a.titles:
        print(f"Showing {len(picked)} of {len(rows)} (seed {a.seed}); -n sets how many.\n")
        for r in sorted(picked, key=lambda r: (r["outcome"] or "", (r["title"] or "").lower())):
            print(f"  {r['outcome']} | {clean(r['title'], caps.get((r['batch'], 'title')))} | {r['forum']}")
        return
    print(f"Showing {len(picked)} (seed {a.seed}). Excerpts only: read the full review at the forum link before "
          "relying on one.\n")
    for i, r in enumerate(picked, 1):
        head = f"[{i}] {r['outcome']} | {r['decision'] or 'n/a'} | {r['ptype'] or 'n/a'} | "
        if a.decisions:
            print(head + f"reviewers answering No: {r['n_claims_no']} on claims, {r['n_aud_no']} on audience")
            fields = (("Editor on claims and evidence", "decision_claims"), ("Editor on audience", "decision_audience"))
        else:
            print(head + f"this reviewer: claims {r['claims'] or 'n/a'}, audience {r['audience'] or 'n/a'}")
            fields = (("Requested changes", "requested"), ("Strengths and weaknesses", "strengths_weaknesses"))
        print(f"    {clean(r['title'], caps.get((r['batch'], 'title')))}\n    {r['forum']}")
        for label, field in fields:
            show(label, r[field], caps.get((r["batch"], field)))
        print()


if __name__ == "__main__":
    main()
