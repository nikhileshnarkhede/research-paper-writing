"""Recompute TMLR base rates from the paper database (never retype numbers from memory).

    python analyze_tmlr_db.py [path/to/tmlr_reviews_full.db]

Default path: the bundled snapshot next to this skill (assets/tmlr_reviews_full.db). Prefer the live copy at
D:\\ML_AI\\LLM\\Paper DataBase\\tmlr_reviews_full.db when it is accessible (it may be newer); copy it into the sandbox first.
Rejection-rate estimates reweight accepted papers because all rejected search hits were downloaded but only part of
the accepted ones; treat subgroup rates as approximate. Verdict statistics within each outcome are robust.
"""
import re
import sqlite3
import sys
from pathlib import Path

DB = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets" / "tmlr_reviews_full.db"
ACCEPTED_FOUND, REJECTED_FOUND = 1345, 407   # search hits when the snapshot was built (Oct 2026); update when extending

THEMES = {
    "missing baselines/comparisons": r"baseline|comparison",
    "insufficient evidence": r"insufficient|not (sufficient|enough|convinc)|lack(s|ing)? (of )?(evidence|experiment)|limited (experiment|evaluation|comparison)|unconvinc",
    "theory/assumptions": r"theor|assumption|proof|derivation",
    "clarity/presentation": r"clarity|unclear|writing|presentation|hard to follow|typo",
    "novelty/prior-work overlap": r"novel|prior work|overlap|existing work|related work",
    "statistics": r"variance|significance|confidence interval|seed|statistical",
    "claims overreach": r"overclaim|unsupported|too strong|not backed|not (well[- ])?supported",
    "no author response": r"did not (respond|engage)|no response|not respond|have not responded",
}


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "-"


def main():
    db = sqlite3.connect(DB)
    q = lambda s, a=(): db.execute(s, a).fetchall()
    n_acc = q("select count(*) from papers where outcome='accepted'")[0][0]
    n_rej = q("select count(*) from papers where outcome='rejected'")[0][0]
    wa = ACCEPTED_FOUND / n_acc
    print(f"Database: {DB}\nPapers: {n_acc + n_rej} ({n_acc} accepted, {n_rej} rejected)")
    print(f"Reviewed-stage rejection among search hits: {pct(REJECTED_FOUND, ACCEPTED_FOUND + REJECTED_FOUND)}")
    for scope, where in (("all", ""), ("topic-relevant", "and topic=1")):
        print(f"\n[{scope}] verdicts")
        for o in ("accepted", "rejected"):
            n, revs, cno, ano, anyno = q(f"select count(*),sum(n_reviews),sum(n_claims_no),sum(n_aud_no),sum(n_claims_no>0) "
                                         f"from papers where outcome=? {where}", (o,))[0]
            print(f"  {o:9s} n={n:4d} reviews claims-No {pct(cno, revs)} audience-No {pct(ano, revs)} "
                  f"papers with any claims-No {pct(anyno, n)}")
    print("\nEstimated reviewed-stage rejection by group (approximate):")
    groups = [("method", "and ptype='method'"), ("empirical/analysis", "and ptype='empirical/analysis'"),
              ("survey", "and ptype='survey'"), ("theory", "and ptype='theory'"), ("LLM-related", "and llm=1"),
              ("regular length", "and length like 'Regular%'"), ("long", "and length like 'Long%'")]
    for label, where in groups:
        a = q(f"select count(*) from papers where outcome='accepted' {where}")[0][0]
        r = q(f"select count(*) from papers where outcome='rejected' {where}")[0][0]
        print(f"  {label:20s} acc {a:4d} rej {r:4d} est. rejection {pct(r, r + a * wa)}")
    rows = [t for (t,) in q("select coalesce(decision_claims,'')||' '||coalesce(decision_audience,'') from papers "
                            "where outcome='rejected' and length(coalesce(decision_claims,''))>40")]
    print(f"\nEditor rejection reasons (n={len(rows)} decisions, keyword-based):")
    for k, v in sorted(THEMES.items(), key=lambda kv: -sum(bool(re.search(kv[1], t, re.I)) for t in rows)):
        print(f"  {k:30s} {pct(sum(bool(re.search(v, t, re.I)) for t in rows), len(rows))}")


if __name__ == "__main__":
    main()
