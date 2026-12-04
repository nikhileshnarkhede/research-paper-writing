# TMLR and arXiv: venue rules

## Template and build
- Official style files: https://github.com/JmlrOrg/tmlr-style-file (`tmlr.sty`, `tmlr.bst`, `fancyhdr.sty`,
  `math_commands.tex`). Bibliography via natbib with `\bibliographystyle{tmlr}` (author-year).
- Three modes from one source, switched on the `\usepackage{tmlr}` line:
  - `\usepackage{tmlr}`: submission, authors hidden automatically, header "Under review as submission to TMLR".
  - `\usepackage[preprint]{tmlr}`: arXiv version, authors shown, no mention of TMLR.
  - `\usepackage[accepted]{tmlr}`: camera-ready (fill `\month`, `\year`, `\openreview`).
- Without Perl, build with `pdflatex -> bibtex -> pdflatex -> pdflatex` (latexmk needs Perl on Windows/MiKTeX).

## Review model
- Double-blind, rolling submissions on OpenReview. Reviews weigh technical correctness and whether claims are
  supported by evidence over perceived significance. Clear, supported claims and candid limitations help.
- No strict page limit; a main text of roughly 12 pages is common, with appendices after the references.
- A Broader Impact statement is encouraged when relevant.
- Who sees what, review form, timeline, decisions, reviewer rules, 2027 changes: "How TMLR review runs, step by step".

## Preprints and anonymity
- Authors may post to arXiv at any time, anonymously or with names. The TMLR submission must not link to the
  named version, and the paper must not cite its own arXiv version as the authors' work.
- The submitted code link must be anonymized (for example an anonymous.4open.science mirror); the real repository
  and DOI go into the camera-ready version.
- Every author needs a complete OpenReview profile (affiliations, conflicts, publication history). Profiles without
  an institutional email can take a while to be approved: create them early.

## Before submitting
- Build in submission mode; search the PDF text for author names and handles; check PDF metadata is empty.
- No acknowledgements, funding or personal URLs in the submission.
- All `\todo{}` markers resolved; no undefined references or citations in the log.
- Every BibTeX entry verified against the official source (venue, year, authors, pages).
- Also check, each a desk-rejection risk (this skill's reading): unmodified style file, no `lineno` ("Line numbers"
  below); first-page AI-use footnote, required if an LLM helped write it, so for every paper written with this skill
  ("AI use by authors"); every author's remaining quota ("Quota details"). And that no pause is on ("Submission pause").

## arXiv packaging (verified against arXiv help pages and blog, Sept 2026)
- Submit LaTeX source, not a PDF made from LaTeX. pdflatex figures must be PDF, PNG or JPG.
- File names: only a-z A-Z 0-9 _ + - . , = ; arXiv's file system is case-sensitive.
- Ship custom style files (tmlr.sty, tmlr.bst, fancyhdr.sty) and math_commands.tex.
- Include the compiled .bbl (arXiv now also processes .bib since Nov 2025, but the .bbl is safest). \pdfoutput=1 in the
  first lines of main.tex.
- arXiv publishes the source: strip % comments (they contain internal notes and paths).
- Abstract field: plain text, at most 1,920 characters; comments field: pages, figures, tables, code link.
- TMLR requires author-year citations; numbered [1] citations are for the arXiv build only (switch \numberedcitestrue).
- TrustGate paper tooling (in Paper/): verify_numbers.py (checks every number against results/ and writes
  number_check.md), make_arxiv.py (builds arxiv/, arxiv_submission.zip, arxiv_preview.pdf; flips [preprint], numbered
  cites, real GitHub URL), arxiv_metadata.md (form text).

## Full TMLR guideline digest (read Oct 2026 from jmlr.org/tmlr: acceptance criteria, editorial policies, author,
## reviewer and AE guides, FAQ, ethics). Apply to every TMLR paper.
- [Dec 2026 corrections: most desk rejections now come from the Editors-in-Chief; a paper can proceed with two reviews;
  the step-by-step section below is more exact on the review form and the AI-use rules and wins where the two differ.]
- Criterion 1 (most important): claims supported by accurate, convincing evidence; gaps are closed by more experiments
  OR by reducing claims.
- Criterion 2: (a) some readers interested: novelty/significance NOT required, but the paper must surface
  GENERALIZABLE INSIGHTS and actionable lessons (TMLR's example: a reproducibility study with actionable lessons
  qualifies; a class-report rerun does not); (b) the paper must COMMUNICATE CLEARLY what it found, why it matters and
  what readers learn. A fully AI-generated paper with little human involvement is unlikely to meet this.
- Papers to reject: bold unsupported statements, unclear writing, INCORRECT NOVELTY CLAIMS, mere re-implementation of
  already-reproduced ideas. Avoid "first", "always", "novel" unless proven.
- AI-ASSISTANCE DISCLOSURE IS MANDATORY: a footnote on the FIRST PAGE stating that an LLM/AI tool was used and how.
  Ideas, claims and results must be human-sourced; authors are fully responsible (plagiarism, fabrication).
- Desk rejection (AE decides within a week): not anonymized; modified style file; overlap with published or
  under-review work; out of scope; no reviewer expertise; low likelihood of meeting criteria, e.g. LACK OF TECHNICAL
  DEPTH. Desk-rejected papers are never made public.
- QUOTA: authors have a yearly submission budget (Generalized Harmonic Quota Rule, N_1 = 2, N_9 = 9); budget is spent
  even on desk-rejected submissions; reviewers/AEs get double. Check remaining budget with TMLR's quota tool before
  submitting. A solo author has roughly 2 submissions per year.
- Resubmission after rejection: new submission + link to the previous one + description of changes (only the AE sees
  the link).
- Surveys are no longer considered (since Sept 1, 2026).
- Review: >= 3 reviewers; reviews within 2 weeks (<= 12 pages main content) or 4 weeks; discussion 2 to 4 weeks with
  unlimited revisions; decision about 9 weeks after submission. Review form: summary; criterion 1 yes/no; criterion 2
  yes/no; requested changes (critical vs strengthening); broader impact concerns.
- Certifications: Featured, Reproducibility, J2C (NeurIPS/ICLR/ICML Journal-to-Conference track), Outstanding.
- Broader Impact Statement required if significant risk of harm; ethics expects discussion of harms and mitigations.
- Copyright: CC BY 4.0, authors keep copyright; arXiv allowed anytime if the submission does not link to it.

## How TMLR review runs, step by step (read 2 Dec 2026 from the jmlr.org/tmlr pages, blog.tmlr.org and the
## tmlr-style-file repository; the rules changed several times in 2026, so re-read the live pages before submitting)
Who re-reads: Claude, with a web tool, before a readiness verdict that would otherwise be yes; without one, it tells the
author to re-read before submitting. The review form has no "comments to the editor" box (reviewer guide).

- Who sees what, when: the paper becomes public once the Action Editor (AE) sends it to reviewers. Each review is shown
  to the authors once it is posted, and to the public and the other reviewers once the third review is in, or once the
  paper moves to the recommendation stage with two reviews (wording of 8 Oct 2026). Reviews are public but anonymous;
  author replies and the later discussion are visible at once; signed-in users may comment. Threads between reviewers
  and AE stay private, as do the official recommendations (OpenReview's journal code, not a TMLR page). Rejected,
  withdrawn and retracted submissions stay public with their review record. Desk-rejected papers are never public.
- Blindness: reviewers are told not to look for the authors (arXiv, talks) and, if they learn by accident who they are
  and believe it may influence their judgement, to contact the AE, who decides whether to replace them (reviewer guide,
  FAQ). The AE's identity is known to the authors. Before acceptance, only the AE and the Editors-in-Chief see names.
- People: an AE is assigned within about a week. Three reviewers are the norm (a paper can move on with two). Since Oct
  2026 every submission also gets one AI-generated review (by CSPaper) on claims versus evidence only: marked as such,
  advisory, authors may reply, it does not reply back. The AE can use it in the decision, with the human reviews and the
  authors' reply, and at the desk stage (blog, 4 Jul and 15 Oct 2026). Experimental, with a voluntary author survey
  (marking and survey: jmlr.org/tmlr/ai-review-authors.html, read 3 Dec 2026).
- Review form: five items in the reviewer guide, with no score and no recommendation in the first review. Summary of
  contributions, in the reviewer's own words, with key strengths and weaknesses; criterion 1 ("claims and evidence") and
  criterion 2 ("audience"), each yes or no with an explanation; requested changes, each marked as critical for the
  reviewer's accept recommendation or as merely strengthening; broader impact concerns. Later each reviewer sends the AE
  an Official Recommendation (accept, leaning accept, leaning reject, reject, plus certifications). OpenReview's test
  configuration (not the live form, which sat behind a bot check on 2 Dec 2026 and wins where it differs) uses those two
  names, with a yes/no and an explanation field for each, an optional field for additional comments and no separate
  strengths-and-weaknesses box; older reviews in the bundled database have one (the guide listed it until Jul 2025).
- Timeline: reviews due after 2 weeks (main content up to 12 pages) or 4 weeks (longer); discussion 2 to 4 weeks;
  authors are strongly advised to respond and revise within 2 weeks of the third review, and should generally not expect
  an extension (FAQ). Reviewers can file recommendations 2 to 4 weeks after the third review (AE guide; reviewer guide:
  up to 1 month); AE decision within 1 week of the recommendations; target about 9 weeks from submission, with no
  guarantee. TMLR recommends waiting for all three reviews before uploading a revised PDF, and a comment to announce
  each revision. Reviewers are told to acknowledge changes and to signal when they would recommend acceptance.
- Decisions: three outcomes only. Accept as is. Accept with minor revision: the changes go into the camera-ready
  version, which the AE checks. Reject: the AE says whether a significantly revised version would be considered. There
  is no major-revision state. AE decisions are reviewed and approved by the Editors-in-Chief (blog, 15 Oct 2026).
- After a rejection: a revised paper is a new submission that links to the rejected one and describes the changes (only
  the AE sees the link; the AE may reuse the reviewers). TRAP: authors who reveal their names on the rejected OpenReview
  submission can no longer resubmit it to TMLR. A desk rejection may or may not allow resubmission (blog, 16 Sep 2026).
- Criteria wording: on the Acceptance Criteria page, criterion 2 has two halves since 28 Aug 2026: some of TMLR's
  audience would be interested, and the paper communicates its findings clearly to its intended audience (about readers
  understanding the contributions, not elegant prose: blog, 28 Aug). Other pages and the review form keep the older
  wording. Reviewers are told not to reject for missing state-of-the-art results or limited novelty, and to assume
  interest when unsure. A gap between claims and evidence can be closed with more evidence or with narrower claims.
- Requests for experiments: no TMLR page forbids them. The usable argument is the criterion: evidence must match the
  claims actually made, so an author can argue that a request is not critical when no claim depends on it (this skill's
  reading; the reviewer decides, and the reply rule is in section 8 of `references/reality-and-topic-selection.md`).
- Desk stage: the Editors-in-Chief screen all submissions and issue about 90% of desk rejections, usually without
  individual feedback (blog, 15 Oct 2026). Working tests: claims or evidence not clear from the writing; evidence that
  does not appear to support the claims; content unlikely to interest the audience. Authors who break policy or send
  several very low-quality papers can be barred from full review for one year (159 authors in the previous 12 months).
- Line numbers: `tmlr.sty` prints none (open requests: issue 5 and pull request 6 in the style repository). Template
  changes that alter formatting, font or layout risk rejection without review (submissions page). This skill's reading:
  `lineno` is such a change, so do NOT add it. Reviewers cite sections, equations, figures and tables: number them all.
- AI use by authors: allowed as an assistive tool; ideas, claims and results human-sourced; an LLM cannot be an author;
  first-page footnote required if an LLM helped write it (FAQ only; no wording given). Reviewers: "For reviewers" below.
- Quota details: every submission counts, including desk-rejected, rejected and withdrawn ones; the author list is
  frozen at submission; reviewers and AEs have a doubled quota (N_1 = 4, N_9 = 18). No rule obliges authors to review.
- Appendix and supplement: reviewers consult both at their discretion (author guide, FAQ). So: evidence a claim depends
  on goes in the main text, or the main text states it and names the exact appendix item.
- Submission pause: no new submissions from 2 Dec to early Jan in 2024/25 and 2025/26 (news page); the blog calls the
  December pause annual (17 Jun 2026). For 2026/27 the home page's news list says the pause is on and submissions
  reopen on 4 Jan 2027 (read 3 Dec 2026). Before planning a submission date, check the home page and the news page.
- Suggesting Action Editors: authors must recommend suitable AEs; an e-mail asks for them after submission (author
  guide, submissions page). A false conflict stated to block reviewers is forbidden (editorial policies). Whom to
  suggest: section 7 of `references/peer-review.md`, "Suggested and excluded reviewers".
- Integrity violations: TMLR will de-anonymise major, well-evidenced ones after a chance to respond (blog, 15 Oct 2026).
- For reviewers: see "Review form", "Criteria wording", "Timeline", "Who sees what, when" and "Blindness". LLMs are
  allowed as aids (reviewer guide's examples: finding a notation's definition, grammar and wording, checking the review
  against the criteria) if the reviewer has read the paper, formed their own opinion and takes responsibility; the guide
  asks for no declaration of LLM use (read 3 Dec 2026). Low-quality contributions that look largely LLM-generated are
  examined closely (editorial policies). A private thread with reviewers and AE is possible only once all three reviews
  are posted (FAQ). Reviewers join by volunteering or nomination; default load at most 6 reviews a year. Cite sections,
  equations, figures and tables (no line numbers). How Claude handles a review is in `references/referee-mode.md`.

### Announced for January 2027 (TMLR blog, 1 Dec 2026; some details were still to come, so re-read blog.tmlr.org first)
- A new submission-form field: one text box, a line per author (name, then 1 to 2 sentences on how the paper fits their
  broader research agenda), public once the paper is de-anonymised. Fit is judged loosely; one may say it does not fit.
- A much higher bar for ambition: what a few generic prompts to an agentic system can produce counts as a class project.
  More ambitious, per the post: preregistered LLM-as-judge studies, human studies for benchmarks, user-facing tools.
- Relaxed author-anonymity requirements, so that authors can release larger public artifacts (details in a later post).
- A desk triage with three routes: straight to full review, desk rejection, or, as a pilot, an automated, video-recorded
  interview on their own paper that the authors are asked to take to proceed to full review. It tests comprehension and
  justification (facts, concepts, procedures); no pass mark is stated, nor what follows a poor or refused interview.
- This skill's reading: the oral-defence item of the HARD STOP matters more, not less, and every author needs a true,
  specific answer to "why this paper, in your research agenda" before submission.

## TrustGate history
- Submission #12776 (30 Sept 2026) desk-rejected 1 Oct 2026 without comments. Likely causes: no AI-use footnote;
  product-specific framing (Laya/System-One) hiding generalizable insights; appearance of limited technical depth;
  "first independent audit" novelty phrasing. One 2026 quota unit spent.
- Restart plan: general research question (recommended: "calibration is not what gates automation" with a formal
  invariance result for certified coverage under monotone recalibration), Laya as one case study, + 2 open LLMs
  (Llama 3.1 8B, Gemma 3 4B) and new datasets (AG News, SST-2, Yelp, contamination-checked), author's own voice,
  AI footnote, careful claims.

## REAL reviewer feedback on accepted TMLR papers close to TrustGate (read Oct 2026 via OpenReview API in a browser;
## anonymous fetches hit Cloudflare, but api2.openreview.net/notes?forum=<id> works after the browser check clears)
- Chhikara 2025 (solo, 9 LLMs x 3 QA; forum lyaHnHDdZl): Accept w/ minor revision. Reviewer "No" on claims: verbalized vs
  token log-prob confidence unexplored; also majority voting missing. Critical: single model (GPT-4o-mini) as generator
  AND judge -> bias. AE accepted after a "Why Elicited Confidence?" section + findings framed as conditional on pipeline.
- Plaut et al. 2025 (15 LLMs x 5 MCQA; E6LOh5vz5x): AE: "results are not super novel or surprising, [but] claims are
  backed up by evidence and are reproducible. This satisfies TMLR's criteria." Requests: engage existing LLM calibration
  literature ("misconstruing the landscape"); add base (non-chat) models; letter-based MSP is "non-standard" -> use
  normalized log-likelihood over the full option string (LM Eval Harness); compare to verbalized uncertainty work.
- Pedapati et al. 2025 (6 LLMs x 6; WrWYChkyRI): requests: statistical tests; will results hold for newer models;
  reproducibility details; presentation ("no formulas, no algorithms, no graphs"; visualize tables).
- Yang et al. 2026 multilingual (4klghu2PTj): critical: extend beyond one model; add significance tests where ECE
  differences are small; one reviewer doubted calibration differs from accuracy -> motivate early.
- Valmeekam et al. 2025 o1 audit (FkKBxp0FhR): single-model audit accepted as "timely and systematic", AFTER toning down
  "grand claims" and dismissive language.
- Rejected predecessor forums (z5ka18AYpd, ZKdDLhshDA) returned no notes.
LESSONS FOR TRUSTGATE: lead with the 3-signal comparison (strength); add full-option-string log-likelihood scoring as a
check (our identifier scoring may be called non-standard); engage LLM calibration literature, no "first" claims; neutral
tone (drop "sobering", "fails silently"); paired significance tests + >= 3 models per claim; figures/pseudocode over
dense tables; motivate why calibration != accuracy on page 1; condition claims on the tested pipeline.

## More real TMLR reviews (14 papers read via OpenReview API in browser, Oct 2026)
REJECTED (all failed criterion 1, claims vs evidence; audience was almost always "Yes"):
- 0AeW5ZZ1Ua "When Answers Change" (stability+calibration under perturbation): missing cross-product of comparisons for
  central claims; reposition vs consistency literature and narrow novelty.
- znJYiHnvWk "On Verbalized Confidence Scores": add proper scoring rules (Brier/log loss) + binning sensitivity, bootstrap
  CIs, compare to established UQ methods, many models (proprietary/open/reasoning).
- ogZu6QM6tY "What Predicts Correctness in Text-to-SQL? A Selective-Prediction Study": comparisons on DIFFERENT
  evaluation populations; only GPT-4.1/4.2 generators; unscoped "ceiling" claim; missing reproducibility details;
  possible train/test overlap; CIs missing.
- GrzrPoRfEH "A Within-Model Protocol for Auditing LLM Responses": 1 model, 50 questions -> "at least one more substantive
  real-LLM case study"; findings judged unlikely to interest in that form. WARNING for audit-protocol framing.
ACCEPTED:
- YCBVcGSZeR "Rational Tuning of LLM Cascades via Probabilistic Modeling": formal copula model + derived thresholds,
  accepted as is -> formal cascade analysis is valued.
- Aoj9H6jl6F selective recalibration; dmxMGW6J7N selective classification under shift: requests mainly clarity (define
  the setting, compare to related problems).
- cSimKw5p6R FrugalGPT: reviewer asked for a single-threshold confidence cascade baseline (= TrustGate's design).
- 6DDaTwTvdE calibration vs conformal: reviewers asked for the trade-off (calibration cost of ConfTS; X-conditional
  coverage) -> always report what you give up.
- xYSzkg5qPD weak-to-strong confidence: concern about out-of-distribution generalization; compare to zero-shot
  confidence prompt; report all predictors, not only the best.
COMBINED CHECKLIST: >= 3 confidence signals; Brier/NLL + binning sensitivity beside ECE; bootstrap CIs + paired tests;
every claim on >= 3 models; identical evaluation populations; claims scoped to tested setting; engaged related work, no
inflated novelty; standard full-option log-likelihood scoring as a check; reproducibility details incl. split hygiene;
figures/pseudocode; neutral tone; report trade-offs and all variants, not just the best.

## Round 3 of real TMLR reviews (31 papers total: 20 accepted, 11 rejected)
REJECTED (new): 0tkcWwVtaK LLM selection (limited comparisons, missing related work/baselines); DMH79qfzsU UQ via
embeddings (more baselines/datasets, unconvincing design justification); lWCLnGrHhH consensus/overconfidence (rewritten
so much in rebuttal that AE could not judge -> resubmit); DQc5tVVx3D judge calibration (ECE traceability, overlap with
prior work, unverified assumptions, typos); Cc6hCcVlOY confidence-based model selection (more baselines; "10 bins comes
out of nowhere"); ayRu5RL4Hb MetaCog-Bench (AUTHORS NEVER RESPONDED -> reject); jOYTx34FAY survey (makes no claims).
ACCEPTED (new): jn9B7LMlzk agreement-based cascading (ablations, baselines, formal threshold guarantee, FAILURE
scenarios where savings vanish); 1NYKXlRU2H calibration under shift (accept as is; asked for a TABLE vs earlier
studies); isUKzVxmOB LLM judges calibration (two initial "No" -> accepted after narrowing "consistently outperform" to
"outperform on optimized metric", admitting trade-offs, reporting variance); BDPvuD5FTg graph calibration (significance,
rephrasing sensitivity, correctness-label robustness); cJDhDC69m9 chance-constrained risk control (initial "No" for
theorem-before-algorithm ordering + missing ablations); RA0TDqt3hC "when to choose similarity-based calibration"
(compare isotonic + modern methods); others mostly clarity.
NEW LESSONS: an initial "No" is recoverable by narrowing claims, reporting variance, admitting trade-offs; ALWAYS reply
to every reviewer; never rewrite the whole paper in rebuttal; justify every numeric choice (bins, thresholds); report
failure cases; add a comparison table vs prior studies; include isotonic calibration beside temperature scaling.
TRUSTGATE ADVANTAGES vs reviewer patterns: gold dataset labels (no LLM-judge bias); prompt/order sensitivity sweeps;
Clopper-Pearson threshold guarantees; honest failure cases (Khmer, K=77, cascade overhead).

## LARGE-SCALE ANALYSIS: 254 TMLR papers (106 accepted, 148 rejected; 1,033 reviews) in calibration / uncertainty /
## selective prediction / conformal / cascades / LLM evaluation (Oct 2026, OpenReview API via browser; theme counts are
## keyword-based, approximate). Raw data: D:\ML_AI\LLM\Paper DataBase (now superseded by the 1,026-paper database; see reality-and-topic-selection.md).
- Initial "No" is NORMAL: 58% of ACCEPTED papers had >= 1 reviewer answer "No" on claims (21% of all accepted-paper
  reviews). Rejected: 84% of papers, 39% of reviews. -> Plan for rebuttal; narrowing claims and adding evidence works.
- Interest is rarely the problem: audience "No" in 3% of accepted-paper reviews, 11% of rejected; editors flagged
  audience in only ~5% of rejection decisions.
- The review shares above (21%, 39%, 3%, 11%) are per row, over 1,033 rows of which 254 are empty; on the answered basis
  they are 30.0%, 54.5%, 4.5% and 14.7% (Counting caveat, section 3 of `references/reality-and-topic-selection.md`).
- Concerns RAISED are similar for both groups (clarity 63% vs 71%, related work 61% vs 62%, baselines 43% vs 52%,
  theory 46% vs 55%): the difference is whether they get RESOLVED. Largest gaps (rejected minus accepted):
  generalization/OOD +15 pts, theory/assumptions +9, baselines +9, clarity +8, statistics +6.
- Reasons in editors' REJECTION decisions: missing baselines/comparisons 27%; theory issues/unverified assumptions 25%;
  clarity/presentation 21%; insufficient evidence/experiments 20%; novelty/prior-work overlap 13%; statistics 6%.
- Length does not predict outcome (long submissions: 31% of accepted vs 28% of rejected).
IMPLICATIONS FOR TRUSTGATE RESUBMISSION: (1) strong baselines: several recalibration methods (temperature, isotonic,
Platt/vector scaling), all 3 confidence signals, a single-threshold cascade baseline (FrugalGPT-style); (2) any formal
result must be correct with its assumptions CHECKED empirically (e.g., measured cross-item re-ranking rate);
(3) show generalization across models, datasets and shift (MASSIVE languages, OOS); (4) clarity; (5) position against
prior work; (6) budget time for rebuttal: expect at least one "No".

## Paper database (current)
D:\ML_AI\LLM\Paper DataBase\tmlr_reviews_full.db: 1,026 TMLR papers (619 accepted, 407 rejected, 4,197 reviews).
The authoritative numbers and corrections are in references/reality-and-topic-selection.md; earlier 254-paper figures
in this file (e.g. "LLM papers ~35% rejected", "theory 6 of 6 rejected") are superseded and must not be repeated.
