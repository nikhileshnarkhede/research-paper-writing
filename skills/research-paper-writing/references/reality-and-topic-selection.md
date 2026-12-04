# Reality check, topic selection and reviewer handling (read BEFORE proposing any topic or saying a paper is ready)

Built from a database of 1,026 real TMLR papers (619 accepted, 407 rejected, 4,197 reviews, every editor decision; 687 topic-relevant) in
calibration, uncertainty, selective prediction, conformal prediction, cascades and LLM evaluation, plus TMLR's own
2026 policies. Database location: D:\ML_AI\LLM\Paper DataBase
  - tmlr_reviews_full.db (USE THIS): SQLite, 1,026 papers. Tables `papers` (forum, title, outcome, length, decision,
    decision_claims, decision_audience, n_reviews, n_claims_no, n_aud_no, ptype, llm, topic, batch) and `reviews`
    (forum, claims, audience, requested, strengths_weaknesses).
  - tmlr_papers_full_summary.csv: one row per paper (1,026 rows + header).
  - Sources: tmlr_reviews_254_papers.json (batch 1), tmlr_reviews_batch2.json, tmlr_reviews_batch3.json.
  - Superseded (254-paper version): tmlr_reviews.db, tmlr_papers_summary.csv. Do not cite their numbers.
Theme counts are keyword-based and approximate.

## 1. The lesson that created this file
The first TrustGate submission (TMLR #12776) was presented to the author as "ready" and TMLR as "close to ideal". It was
desk-rejected within a day. The causes were knowable in advance: product-specific framing, appearance of limited depth,
"first" novelty phrasing, and a missing mandatory AI-use footnote. Optimism was not checked against base rates.

## 2. Realism protocol (rules for Claude, non-negotiable)
- NEVER call a paper "ready", "ideal", "strong", "likely accepted" or similar without stating the base rates in
  Section 3 and the specific risks that remain.
- Express outcomes as honest ranges, e.g. "acceptance chance roughly 25-35% at best for this venue", never certainty.
- Separate in every assessment: (a) what the evidence shows, (b) what is assumed, (c) what is hoped.
- Before recommending a topic or a submission, run the desk-reject gate (Section 4) and the red-team (Section 7), and
  report every item that fails, even if it is uncomfortable.
- Report bad news first and plainly. The author explicitly asked for reality, not encouragement.
- Do not let the author's effort or enthusiasm change the assessment.

## 3. Base rates (TMLR, 2026) — from the FULL database of 1,026 papers (619 accepted, 407 rejected, 4,197 reviews)
- Desk rejection: about 53% of all submissions (EiC, Sept 2026; about 6% in 2023). Most desk-rejected authors in an EiC
  interview trial were single authors who could not answer technical questions about their work.
- Reviewed stage: about 23% of public search hits were rejected (407 of 1,752). Desk-rejected papers are not public.
- By paper type (accepted reweighted for sampling; approximate): methods ~22%, EMPIRICAL/ANALYSIS ~28%, surveys ~28%,
  theory ~23%, reproducibility ~48% (n=12, small). Empirical studies face a slightly HIGHER bar than methods.
- Length does not matter much (regular ~22%, long ~25%).
- Combined estimate for an empirical paper: P(accept) about 0.47 x 0.72 = roughly 30-35% at best, and LOWER for a
  solo, first-time TMLR author with a prior desk rejection. Plan for rejection; treat acceptance as the upside.
- Quota: a solo author has about 2 TMLR submissions per year; desk rejections count.
- Sampling caveat: all rejected papers found were downloaded, but accepted papers were partly selected by topic
  keywords, so rejection rates by subgroup are approximate. Within-group statistics (verdict rates) are robust.
- Counting caveat (2 Dec 2026; the older figures here and in tmlr.md were NOT changed): the "4,197 reviews" of the
  header and of this section's heading are rows; 3,171 carry text and 3,032 carry yes/no answers. Paper-level figures
  come from `scripts/analyze_tmlr_db.py`; its review-level shares are per row. For review-level shares on the answered
  basis run `python scripts/sample_reviews.py --shares` (it prints both bases), quote that basis and say so: claims "No"
  28% of accepted-paper reviews and 55% of rejected (per row 20% and 40%); audience "No" 3% and 14% (per row 2% and
  10%). Papers with any claims "No": 57% of accepted (60% of those with an answered review), 85% of rejected (89%).

### Corrections versus the earlier 254-paper analysis (do NOT repeat the old claims)
- "LLM-related papers are rejected more (~35%)": NOT confirmed. With 1,026 papers the estimate is ~18% (LLM) vs ~25%
  (non-LLM), and it is sampling-sensitive. Conclusion: no reliable evidence either way.
- "Theory-framed papers: 6 of 6 rejected": WRONG (small sample). Full data: ~23%, same as average.
- Stable findings (held up): 57-58% of ACCEPTED papers had >= 1 reviewer "No" on claims; audience "No" is rare (2% of
  accepted-paper reviews, 10% of rejected); rejection reasons (below) unchanged in ranking.
  The 2% and 10% are per-row values; on the answered basis they are 3% and 14% (Counting caveat above).
- Accepted-vs-rejected gaps in raised concerns SHRANK with more data (e.g. generalization +15 -> +7 to +9 points,
  baselines +9 -> +3). Concerns are near-universal; rejection depends on SEVERITY and whether they are RESOLVED.

## 4. Desk-reject gate (every item must pass before submission)
1. AI-use disclosure footnote on page 1 (mandatory); ideas and claims human-sourced; author can defend every line
   orally (editors may interview authors).
2. Unmodified TMLR style, fully anonymized, no links to named versions.
3. The title, abstract and first page state a GENERAL question and a generalizable insight, not a product or tool.
4. Technical depth visible on page 1-2: a correct formal component OR clearly broad, rigorous evidence.
5. No "first", "novel", "always", "never" unless proven; related work engaged on page 1-2.
6. Clear, plain writing (clarity is an explicit criterion since Aug 2026; AI-style convoluted prose is penalized).
7. No overlap with published or under-review work.

- Who applies the gate (TMLR blog, 15 Oct 2026, read 2 Dec 2026; `references/tmlr.md`, Desk stage and People): the
  Editors-in-Chief screen every submission, the Action Editor can use an AI-generated claims-versus-evidence review
  at this stage, and most desk rejections come without individual feedback. So: the first pages must pass on their own.
- Announced for January 2027 (TMLR blog, 1 Dec 2026, read 2 Dec 2026; `references/tmlr.md`, under that name; re-read the
  blog before submitting): a substantially higher bar for ambition and, for some papers, an automated, video-recorded
  author interview at desk triage, among other changes. So: assume items 3 and 4 and the oral defence in 4b get harder.

## 4b. HARD STOP before any submission (author's explicit requirement: "no desk rejection")
Desk rejection can never be guaranteed away (an editor decides), so never promise it. Instead, do NOT recommend
submitting until ALL six pass, and say plainly which ones fail:
1. Desk-reject gate (Section 4): all 7 items pass.
2. Mock desk review: compare the title, abstract and first two pages with accepted and rejected papers in
   tmlr_reviews_full.db; list every weakness an editor would see in a 2-minute read.
   List the closest titles with `python scripts/sample_reviews.py --titles --title <words> --all-words -n 50` and
   their editors' decisions with `--decisions` in place of `--titles` (the database stores no abstracts).
3. Independent human reader (e.g. a professor) reads ONLY pages 1-2 and states the general lesson and the technical
   contribution in one sentence each. If either is unclear, stop and fix.
4. Oral defence: ask the author hard technical questions on every section (TMLR EiCs interviewed desk-reject
   candidates in 2026); any shaky answer means fix or cut that part.
5. Novelty confirmed in writing: a positioning paragraph against the closest 2024-2026 work, no overlap unaddressed.
6. Mock referee report (section 5 of `references/peer-review.md`, which also has the rule for answering criterion 2): a
   full review written from the paper alone, in TMLR's review form, after the first-impression pass in
   `references/checklists.md`. Write it only when items 1 to 5 pass, or when the author asks for it; until then report
   item 6 as "not run", with the blockers already known. Pass = no major comment left open (fixed with evidence, or the
   claim narrowed, or stated in Limitations with no remaining claim depending on it), no requested change that the mock
   reviewer flagged critical left open, and a "yes" on both criteria. It does NOT replace item 3 (Claude is not an
   independent human reader), and it predicts nothing: at best it catches some of the weaknesses a reviewer would find.

Quota reminder: about 2 submissions per year for a solo author, desk rejections count; never spend one early.
Also check TMLR's news for a submission pause before planning the date (`references/tmlr.md`, Submission pause).

## 5. What reviewers commonly reward (commonalities of the 106 accepted papers)
- A general question with an actionable answer ("when does X matter", "does X improve Y", "miscalibrated but still
  predicts correctness"); accepted even when "not super novel" if claims are backed and reproducible.
- Breadth matched to claims: closest accepted empirical papers used 6-15 models and 3-8 datasets; every claim tested
  on >= 3 models.
- Strong baselines and fair comparisons on IDENTICAL evaluation populations.
- Statistics: bootstrap CIs, variance across seeds, significance tests where differences are small.
- Proper scoring rules (Brier, NLL) and binning sensitivity beside ECE; every numeric choice justified.
- Honest failure cases and trade-offs; claims scoped to the tested setting.
- Clear figures over dense tables; pseudocode/formulas for pipelines; a comparison table against prior studies.

## 6. Why papers were rejected (editor decisions with text: 391 overall, 203 topic-relevant)
- Missing baselines/comparisons 24-26%; insufficient evidence/experiments 23-25%; theory problems or unverified
  assumptions 22-23%; clarity/presentation 21-22%; novelty or prior-work overlap 15-16%; statistics 6-7%; claims
  overreach 5-6%; unresolved after rebuttal 3-4%; narrow scope 3%; no author response 2%.
- Concerns RAISED by reviewers are similar in accepted and rejected papers (topic subset: clarity 57% vs 63%, related
  work 55% vs 58%, baselines 46% vs 50%, generalization 21% vs 30%, statistics 17% vs 22%). Ablation requests are MORE
  common in accepted papers (31% vs 21%): reviewers ask for strengthening ablations on papers they already like.
- Process failures: not responding to reviewers (rejected outright); rewriting the paper so heavily during rebuttal
  that the editor could not assess it (rejected, told to resubmit).

## 7. Topic brainstorming: score every candidate honestly (0-2 each; report the total and the weakest items)
1. General question, interesting to some TMLR readers, independent of any single product.
2. Feasible on the author's hardware (one 8 GB laptop GPU) at the breadth reviewers expect (>= 3 model families,
   >= 3-5 datasets) within the time available.
3. Strong baselines exist and can be run.
4. Any formal claim is CORRECT and its assumptions can be measured in the data (check prior work first: e.g.
   monotone-invariance of risk-coverage is already known; temperature scaling can re-rank multiclass scores).
5. Novelty checked against recent literature (2024-2026) with a written positioning paragraph; no inflated claims.
6. Failure cases and limits can be stated honestly without collapsing the contribution.
7. The author can explain and defend every part in an interview.
Red flags (from real rejections): single model or tiny evaluation (e.g. 1 model, 50 questions); survey without claims;
"protocol" papers with one case study; unequal comparison populations; unverified theory; LLM-as-judge without checks.
Stage-1 test (unscored, the total stays out of 14; borrowed from registered reports, `references/peer-review.md`
section 8): before any result exists, write half a page with the research question, the hypotheses, the design and the
analysis plan. Would a reviewer call the question important, the hypotheses plausible, and the design sound and
feasible on the author's hardware? Would the study be worth reporting whichever way the results come out? A topic that
is only publishable if the result is positive fails this test: say so before work starts.

## 8. Reviewer handling playbook (expect at least one "No": 58% of ACCEPTED papers had one)
- Reply to EVERY reviewer within the window, point by point, politely; thank them; quote each request.
- Classify requests: critical vs strengthening; do all critical ones; do strengthening ones when feasible or explain.
- Resolve, do not argue: add the requested baseline/model/statistic, or NARROW the claim to what the evidence shows.
- Keep revisions targeted; summarize changes in a list; never rewrite the whole paper.
- Report variance and trade-offs when asked; admit limitations plainly.
- Never reveal identity; never link the arXiv version.
- General rules for answering reviewers: sections 4 and 6 of `references/peer-review.md`. Below: only what is specific
  to TMLR (read 2 Dec 2026; facts and sources: `references/tmlr.md`, "How TMLR review runs, step by step").
- TMLR flag rule (it makes "do all critical ones" above exact). Sort each request by kind (the five kinds: section 4 of
  `references/peer-review.md`) and record the reviewer's own flag, critical or strengthening, next to the kind: their
  accept recommendation depends on the critical ones (`references/tmlr.md`, Review form). A request the reviewer flagged
  critical is done, or the claim it targets is narrowed until the request no longer bears on any claim; the reply says
  so and asks the reviewer whether that resolves it. It is never answered with a plain decline, whatever its kind.
- Timing: respond and revise within 2 weeks of the third review (TMLR strongly advises it), because from then on
  reviewers can file their recommendation (`references/tmlr.md`, Timeline). It is not shown to authors (a setting in
  OpenReview's journal code, not a stated TMLR rule), so the replies and the revised PDF have to convince on their own.
- The AI-generated review each submission receives: reply factually and completely, and fix what it gets right. The
  Action Editor can use it in the decision, with the human reviews and author replies (`references/tmlr.md`, People).
- Cite changes by section, table or figure: the TMLR style prints no line numbers (`references/tmlr.md`, Line numbers).
- After a rejection: do NOT reveal the authors' names on the rejected OpenReview submission while a revised version is
  still possible; revealing them closes that route (`references/tmlr.md`, After a rejection).

## 8b. Which database copy to use (rule)
- Live copy (may be newer): D:\ML_AI\LLM\Paper DataBase\tmlr_reviews_full.db, reachable only in sessions with the
  Filesystem connector (Claude Desktop). Copy it into the sandbox, then query.
- Bundled snapshot (always available): assets/tmlr_reviews_full.db inside this skill (1,026 papers, Oct 2026).
- Use the live copy when accessible; otherwise the snapshot. Always say which copy was used.
- Recompute numbers with scripts/analyze_tmlr_db.py instead of retyping figures; if the live copy has more papers than
  the snapshot, report what changed and update this file and the bundled snapshot.

## 9. How to query or extend the database
Query (copy the .db into the sandbox with the Filesystem copy tool, then sqlite3/pandas):
  SELECT outcome, COUNT(*) FROM papers WHERE topic=1 GROUP BY outcome;
  SELECT title, decision_claims FROM papers WHERE outcome='rejected' AND title LIKE '%calibrat%';
Read real review excerpts, list titles or print shares (read-only, repeatable with --seed; all options: --help):
  python scripts/sample_reviews.py --title calibrat --claims no -n 5   # how a "No" on claims is argued
  python scripts/sample_reviews.py --title conformal --decisions --outcome rejected   # what editors wrote
  python scripts/sample_reviews.py --titles --title selective prediction --all-words   # papers with both title words
  python scripts/sample_reviews.py --shares   # "No" shares on claims and audience, per row and per answered review
Use the excerpts to calibrate a mock referee report or a reply; never paste them, and never present one as a review of
the author's own paper.
Extend (worked Oct 2026):
  1. Playwright MCP: navigate to https://api2.openreview.net/notes?forum=<any id>; wait ~20 s for the Cloudflare check
     to clear. If it shows an INTERACTIVE check, stop and ask the user to complete it or sign in (never bypass it).
  2. Search: api2.openreview.net/notes/search?term=<t>&group=TMLR&limit=50&offset=<0,50,..>&source=forum; keep notes
     whose content.venue is "Accepted by TMLR" or "Rejected by TMLR" (desk rejections are not public).
  3. Download: api2.openreview.net/notes?forum=<id>; take Submission, Decision and Review notes. Sequential, ~1 s apart;
     on 429 wait; on 403 the clearance expired (about every 85-90 requests): re-navigate and wait. Keep progress in
     localStorage and keep each tool call under ~4 minutes (about 80 papers).
  4. Save with browser_evaluate(filename=...): files land in the Claude Desktop app folder
     (C:\Users\nikhi\AppData\Local\AnthropicClaude\app-<version>\; the version changes on updates; trigger a
     disallowed-path error to see the current root). The user copies them to D:\ML_AI\LLM\Paper DataBase.
  5. Merge into tmlr_reviews_full.db (deduplicate by forum), re-run the analysis, and report any finding that changes.
