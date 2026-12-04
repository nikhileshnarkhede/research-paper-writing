# Project reference: the TrustGate paper

Title (final): "Confident, Not Calibrated: Auditing System-One Decision Models and LLMs for Automated Triage".
Submission keywords: calibration, uncertainty quantification, selective prediction, LLM cascades, decision models,
multilingual evaluation. arXiv: cs.LG primary, cross-list cs.CL. Target: TMLR (anonymous submission), arXiv preprint first (same source, `[preprint]`).

## Paths
- Repository: `D:\ML_AI\LLM\TrustGate` (public repo anonymized; paper folder is git-ignored).
- Paper: `D:\ML_AI\LLM\TrustGate\Paper` - `main.tex`, `sections/00_abstract.tex` ... `11_broader_impact.tex`,
  `appendix.tex`, `references.bib`, `figures/` (from `collect_figures.py`), build with `build.ps1`.
- Anonymous code link (submission): https://anonymous.4open.science/r/TrustGate-D5DD (macro `\codeurl`).
- Result sources (always read numbers from here):
  - `results/07_comparison/compare_laya_vs_qwen3/table_methods.csv`, `table_deltas.csv` (matched items)
  - `results/07_comparison/cascade_laya_vs_qwen3/table_operating_points.csv`
  - `results/07_comparison/paper_figures/fig2_temperature_direction.csv`
  - `results/01_clinc150_laya/_positions_clinc150_order/`, `_sweep_clinc150_prompt/`
  - `results/02_banking77_laya/_sweep_banking77_cardinality/`
  - `results/03_massive_laya/_sweep_massive_languages/`
  - `results/04_clinc150_qwen3/_positions_llm_clinc150/`

## Story (six findings)
- F1 (RQ1): Laya's miscalibration direction is not a model property; its shipped temperatures miscorrect in both
  directions. Qwen3-8B is consistently over-confident.
- F2: per-deployment temperature refit is necessary but not sufficient.
- F3: decisions are fragile to option order, wording and number of options (truncation mechanism).
- F4 (RQ4): silent failure under shift; calibrated is not useful (Khmer).
- F5 (RQ2): Qwen more accurate and better ranked; verbalized ranks worse than Laya; self-consistency's low ECE is
  an artifact of coarse votes.
- F6 (RQ3): cascade savings bounded by the fast model's competence; risk control mostly reduces it to the LLM;
  point thresholds leak out-of-scope traffic.

## Verified numbers (with source)
Laya audit counts: 35 Laya configurations (16 CLINC150, 7 Banking77, 11 MASSIVE multilingual, 1 MASSIVE English
checkpoint); plus 9 Qwen configurations = 44 dots in Fig 2. Do not call the Laya audit "44 configurations".

F1, from `fig2_temperature_direction.csv` (correction = T_refit / T_shipped):
- CLINC150 under-confident 15 of 16 (0.53 to 0.97); exception "labels only" 1.40.
- Banking77 over-confident 6 of 7; K = 5 is under-confident as shipped (0.64) because Laya ships T = 1.76 for 3-5
  options while raw logits need 1.12.
- MASSIVE multilingual over-confident 11 of 11 (1.39 to 3.80). English checkpoint: raw 0.72 (under), shipped 1.43
  (over) because of the clamped 0.5 temperature for 18 options.
- Qwen3-8B over-confident 9 of 9 (3.22 to 4.81).
- Shipped temperatures: 1.76 for 3-5 options; 1.0 (effectively none) for 6-10; invalid 0.10 clamped to 0.5 for 11+.
  K = 77 ECE 0.337 raw -> 0.495 shipped.
- Act/escalate head: constant 1.000 on CLINC150, AUROC 0.500.

F1 extras: CLINC150 original prompt shipped mean confidence 0.385 vs accuracy 0.585. Multilingual checkpoint ships no
temperatures (T_shipped = 1.0). K=77 needed correction 1.96 raw vs 3.92 shipped. Contrast: modern networks are usually
over-confident (Guo et al. 2017); Laya is under-confident on CLINC150 and over-confident elsewhere.

F2 (computed from the three sweep reports, 35 Laya configurations): median ECE 0.164 shipped (range 0.036 to 0.529)
-> 0.053 refit (range 0.013 to 0.155). Only 16 of 35 are <= 0.05 after refit (do NOT write "most"). Six above 0.09:
alt wording 0.098, intent names 0.155, intent names long head 0.135, K=40 0.102, K=77 0.106, English checkpoint on
MASSIVE en-US 0.091. Refit slightly WORSE than shipped in 3: intent names 0.151->0.155, intent names long head
0.125->0.135, Banking77 K=10 label set 1 0.036->0.041. CLINC150 original prompt: 0.201 -> 0.049.

F3 (CLINC150, 11 orders): 28.2% of items identical under all orders; pairwise agreement 0.619; last position gets
18.7% of predictions (gold 10%), first three 5-7%; Spearman rho 0.40 (p = 1.4e-5); recall SD 5.3x binomial; accuracy
0.481 to 0.591. Travel 0.65-0.71 in every order; home 0.02-0.08 in every order.
Wording (SIX prompt versions = 4 wordings + 2 untruncated; the other 2 of the 8 sweep variants are reorderings):
accuracy 0.239 to 0.585; intent names 0.292 (auto_and_commute recall 0.989, all other classes but one < 0.31);
full-text options 0.385; AUROC 0.771 to 0.798 across the six.
Banking77: accuracy 0.960 (K=5), 0.785-0.880 (K=10, three label sets), 0.794 (K=20), 0.464 (K=40), 0.373 (K=77);
4 tokens per option from K = 40; risk-controlled coverage at K = 10: 68.5% for one label set, 0 for another.

F4: CLINC150 OOS AUROC 0.75 (refit 0.747), FPR@95 0.818 (write 82%); 0.48 to 0.75 across the six prompt versions;
OOS auto-routed 5.9% (point, 0.90), 2.1% (point, 0.95), 1.8% (risk-controlled, 0.90). Act head outputs 1.000 for every
input (in- and out-of-scope). MASSIVE accuracy 0.671 (en), 0.56-0.61 (de, es, fr, ja, zh), 0.43-0.47 (hi, ar),
0.17-0.22 (sw, am, km); ECE 0.131 (en) to 0.49-0.53 (lowest-resource); refit T 1.39 to 3.80. Khmer accuracy 17%
(0.168), mean confidence 0.69 (0.168 + 0.523); predictions collapse: qa recall 0.885, 12 of 18 scenarios < 0.06.
There is NO verified majority-baseline number (do not write 13.5%). Khmer refit (matched items): ECE 0.012, debiased L2 0.000, AUROC 0.60, no
certified coverage at 0.90.

F5 (matched items, `table_methods.csv`): accuracy Laya -> Qwen: CLINC 0.589 -> 0.801; Banking77 K=10 0.828 -> 0.890;
K=77 0.372 -> 0.537; MASSIVE en 0.687 -> 0.825; de 0.588 -> 0.774; hi 0.473 -> 0.721; km 0.173 -> 0.511 (all paired
CIs exclude 0). AUROC higher for Qwen on 7 of 7, significant on 6 (German +0.025, CI [-0.004, 0.053]).
Qwen order robustness: pairwise 0.849 vs Laya 0.619; SD ratio 2.2x vs 5.3x; rho 0.16 (p = 0.39).
Verbalized (5 datasets): AUROC below Laya on 4 of 5 by 0.12 to 0.25 (Khmer -0.03 n.s.); refit ECE above 0.09 on 3 of 5.
Self-consistency: AUROC 0.55 to 0.72; zero certified coverage everywhere; ECE rises with n on 3 of 4 datasets
(CLINC 0.059 -> 0.134 vs scores 0.177; K=77 0.121 -> 0.153; en 0.066 -> 0.079); Banking77 K=10 is the exception.
Latency: Laya 11-57 ms, Qwen 150-365 ms (10 to 26x); K=77 Qwen 4541 ms is throughput inflated by memory spill.

F6 (`table_operating_points.csv`): savings at equal or better accuracy: CLINC -17% (0.90), MASSIVE en -42% (0.912 vs
0.888), hi -11%, Banking77 K=10 -49% at 0.95 (0.971 vs 0.960). With accuracy cost: K=10 at 0.90 -75% (0.883 vs 0.919);
de -27% (0.7 points lower). Khmer and K=77: no savings. Risk-controlled: mostly Qwen alone plus Laya latency (CLINC
403 vs 365 ms); exceptions K=10 (Laya certifies 59%, cascade 0.970) and MASSIVE en (32%, -27% compute). OOS leakage:
K=10 at 0.90, cascade 47% (Qwen 62%), risk-controlled 16%; CLINC Laya 6%, cascade 27%, Qwen 32%.

Other: Laya raw-logit parity 5e-5 (fp32); bf16 parity 0.0106; bf16 vs fp32 accuracy 0.583 vs 0.585, ECE 0.199 vs 0.201.
CLINC150 membership probe gap 0.023 (CI [0.000, 0.046]). LLM subsample: up to 1,000 calib, 1,500 test, 500 OOS.

## Corrections already made (do not reintroduce)
- Verbalized ANSWERS are more accurate than Laya on 4 of 5 datasets only (K=77: 0.340 vs 0.372, CI [-0.065, 0.001]).
  The ABSTRACT currently says verbalized "ranks answers worse than Laya's" without "on four of five": fix in the
  abstract pass.
- Qwen is 10 to 27x slower (German 27x), excluding K=77 (memory spill); not "10 to 26x".
- Risk-controlled cascade savings (K=10 -49%, MASSIVE en -27%) come WITH LOWER COVERAGE (0.59 vs 0.90; 0.60 vs 0.75).
  Always state the coverage cost.
- Qwen order analysis used 3 orders vs Laya's 11: compare only pairwise agreement (0.849 vs 0.619), never the
  all-orders-identical share (0.783 vs 0.282).
- FrugalGPT gates on a separately trained scorer; say "follows its cascade pattern, gated on each model's own
  confidence (the setting of Jitkrittum et al. 2023)".
- Self-consistency AUROC is significantly below Laya's on ALL 7 datasets (stronger than first drafted).
- Qwen recalls 'home' at 0.833 (Laya 0.049): home failure is Laya-specific.
- Wording analysis covers SIX prompt versions, not eight (two sweep variants are reorderings).
- OOS admitted at 95% in-scope: 82% (0.818), not 81%. OOS automated at the 0.90 point threshold: 5.9%, not "about 5%".
- No Khmer majority-baseline figure (13.5% was unverified and removed).
- Banking77 cliff at K=40 COINCIDES with 4-token truncation; not shown to be caused by it (CLINC150 untruncated was
  worse). Never write "caused by truncation". Check the Introduction's "collapse once options are truncated" wording.
- Related work: Zhao 2021 recency is about labels near the end of a FEW-SHOT prompt, not option lists; say "similar".
- Refit ECE is NOT "at most 0.05 in most configurations": median 0.053, only 16 of 35 at or below 0.05; refit made
  ECE slightly worse in 3 of 35.
- Laya audit = 35 configurations, not 44.
- Verbalized was measured on 5 datasets, not 7: worse than Laya on 4 of 5.
- Self-consistency ECE rises with n on 3 of 4 datasets, not all.
- Cascade "11 to 49%" is at equal or better accuracy; larger savings cost accuracy.
- K = 5 is under-confident as shipped; the checkpoint contrast on MASSIVE en holds for raw logits only.
- No causal claim about RLCD: the RLCD vs cross-entropy ablation was never run.

## Terminology (use consistently)
System-One decision model; shipped / raw / refit probabilities; correction = T_refit / T_shipped; exact scores,
verbalized confidence, self-consistency (derived); point threshold vs risk-controlled threshold; certified
coverage; matched items; out-of-scope (OOS); cascade tiers (Laya first, Qwen3-8B second, human).

## Figures and tables
Fig temperature direction (Sec 4); position share + recall (Sec 5); languages (Sec 6); cascade Banking77 K=10
(Sec 8). Table 1 data (Sec 3); Table 3 Laya vs Qwen (Sec 7); Table 4 cascade (Sec 8). Appendix: position heatmap,
prompt sweep, cardinality, reliability CLINC150, cascade MASSIVE en.

## Writing progress
Sections 3 to 10 written, approved and cited. Limitations use a lawyer-style structure per item
(constraint -> what we did -> scope of claim), 9 items: models, self-consistency, sample sizes, setting, causes,
versions, contamination, measurement (Kumar 2019 + same-distribution assumption), latency.
Research gate done (Brier 1950 verified; Laya README verified: RLCD against strictly proper scoring rules,
head_max_len 192 English / 256 others, README itself says options are trimmed beyond about 20 short options so
similar labels read the same; Laya confidence field = 1 - normalised entropy, AUROC 0.790 vs max-prob 0.795 on CLINC150).
Section 2 written: each subsection ends with how the paper differs (first independent audit of a System-One model;
options given at inference time; certified TWO-tier cascade, cf. Shen 2026 single model; order sensitivity without
generation). Do NOT name specific scoring rules inside RLCD (log/spherical/RPS unverified).
Section 1 written (opens with a ticket-routing scene; plain definition of calibrated; findings as quotable one-number
sentences; 5 bold contributions; truncation fix applied: "accuracy drops sharply in step with the truncation").
Abstract (about 240 words, mirrors the introduction, verbalized "4 of 5" fixed) and title written.
Appendix done: Table tab:clinc_options copied verbatim from configs/questions/clinc150_domain.yaml; each option cut to
17 tokens (27 to 35 long) at the 192 budget; six prompt versions described exactly (descriptive and intent-names also
run at 512 tokens); contamination clause about "no difference in confidence or NLL" REMOVED (unverified).
Unclaimed hypothesis (for reviewer Q&A only): 'home' description begins "personal organizer and home: music,
playlists..." so the 17-token cut may hide "home"; never state it in the paper (untested).
Broader impact done. Final pass in progress: arXiv build tested under TeX Live (19 pages, 0.23 MB, all checks pass,
numbered refs, real GitHub URL). PDF table numbering: Table 1 data, Table 2 Laya vs Qwen, Table 3 cascade, Table 4
CLINC options (use these numbers in chat). verify_numbers.py: 398 numbers, all traced (2 documented derived: Qwen position-9 +4.4 points = 0.044; cascade
K=10 -75% = (15.4 + 0.15 x 150)/150). TMLR length: main body (incl. broader impact) ends on page 12 (regular track);
achieved by moving fig:languages and fig:cascade to the appendix and compressing broader impact, Latency and
Versions limitation wording. Submission tooling: make_supplementary.py (anonymised code + all results incl.
predictions, <100 MB), tmlr_submission.md (OpenReview form text), make_arxiv.py, arxiv_metadata.md.
STATUS: ready to submit (arXiv first, then anonymous TMLR). Camera-ready later: restore name in LICENSE/CITATION,
real GitHub URL/DOI in \codeurl, [accepted] option.
Section 3.4 includes the temperature equation (eq:temperature); Appendix has the SciPy/Brent search details.

## Open TODOs
Jev announcement citation; 2026 calibrated-cascade / certified-deferral papers (look up and verify); CLINC150 option
description table in the appendix; verify every BibTeX entry before submission.

## Status (Oct 2026)
Submission #12776 desk-rejected 1 Oct 2026. Restarting with a new research question. Evidence base for venue
realism: D:\ML_AI\LLM\Paper DataBase\tmlr_reviews_full.db (1,026 TMLR papers). Leading candidate "When does
calibration matter for certified automation?" scored 9/14; novelty 0/2 (overlap risk with "Calibrated Triage, Not
Autonomy", arXiv 2606.15910, and selective-classification work) -> thorough novelty check required before any GPU time.
Realistic acceptance estimate for an empirical TMLR paper: roughly 30-35% at best, lower for a solo first-time author.
