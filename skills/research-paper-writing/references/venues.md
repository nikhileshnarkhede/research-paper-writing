# Venues: the default, any template, and common venue profiles

TMLR is the default venue (`references/tmlr.md`). Any other venue works the same way: settle the venue first, build or
load its **venue profile**, then apply the profile wherever this skill names a venue rule. The paragraph workflow,
claim discipline, figures and peer-review guidance do not change with the venue; the rules listed in section 3 do.

## 1. Settle the venue (before the first paragraph, once per paper)

1. If the user names a venue with a profile in section 4, load it, and re-check every field against the venue's
   current official pages (rules change every year; a profile is a starting point, not a source).
2. If the user gives their own template (a folder, a zip, a `.cls` or `.sty`, a template `.tex`, author guidelines or
   a call for papers), build a profile from it (section 2).
3. If the user names no venue and gives no template, use TMLR and say so in one line.
4. Save the profile beside the paper (for example `venue-profile.md`, or the paper's project notes) and show it to the
   user before drafting. Every field carries its source and the date it was read.

## 2. Build a profile from the user's template

Read the template files first, then the venue's official author instructions or call for papers. Never fill a field
from memory or from a search snippet; write `unknown, verify` and ask the user or read the official page.

| Field | Where to find it | Why it matters |
|---|---|---|
| Class or style file and its options (review, anonymous, final, preprint) | `\documentclass` and `\usepackage` lines; the guide | Build mode; never edit the style file |
| May the style be modified? | Author guide | Most venues desk-reject altered margins or fonts |
| Columns and text width | Class options, the template's own figures | Figure width: `\linewidth` in one column; `figure*` for full width in two columns |
| Citation style | `\bibliographystyle`, whether natbib is loaded | Which citation commands work (section 3) |
| Page limit, and what is excluded (references, appendix, checklists, statements) | Author guide | The most common mechanical desk rejection |
| Required sections, statements or checklists (limitations, broader impact, AI use, reproducibility, ethics, paper checklist) | Template `.tex`, author guide | Missing ones are often desk rejected |
| Review model (double-blind, single-blind, open) | Call for papers | Whether the anonymity rules apply |
| Line numbers in the review copy | Template in review mode | Reviewers cite them; do not add `lineno` where the style has none |
| AI-use policy and where the disclosure goes | The venue's AI or LLM policy page | Disclosure wording and position differ by venue |
| Preprint policy | Call for papers or FAQ | Whether an arXiv version is allowed during review, and how to refer to it |
| Supplementary material and appendix rules | Author guide | Whether reviewers must read the appendix; where evidence must sit |
| Submission caps, reciprocal reviewing, author profiles | Call for papers | Desk-rejection risks outside the paper itself |
| Review criteria or review form | Reviewer guide | Drives the mock referee report |

Compile the template unchanged once, before any writing, and keep that clean build as the reference.

## 3. What the profile changes in this skill

- **Citations.** Check whether the style loads natbib (search the `.sty` or `.cls` for `natbib`):
  - natbib, author-year: use `\citet` and `\citep` as in `SKILL.md`.
  - natbib in numeric mode (for example the CVPR 2025 style, `numbers` option): `\citet{key}` still works and prints
    "Guo and Pleiss [1]"; use `\cite{key}` for a plain bracketed number.
  - no natbib (for example plain numeric BibTeX styles): `\citet` is an undefined command and breaks the build; write
    "Smith et al.~\cite{key} show" and "... \cite{key}." Never add natbib to a style that forbids package changes.
- **Anonymity.** Apply `SKILL.md`, Anonymity, only for double-blind venues; follow the venue's preprint rule for how
  to refer to an arXiv version.
- **Length.** Check the page limit on the compiled PDF in submission mode, counting only what the venue counts.
- **Required sections and statements.** Add each one the profile lists, with the venue's exact heading and position
  (for example a "Limitations" section before the references, an AI or LLM usage statement, a paper checklist).
- **Figures.** Size for the venue's column width (`references/figures.md`, Plots).
- **Line numbers.** Use them only where the venue's style provides them.
- **Base rates and real reviews.** Each venue has its own database or none; never transfer one venue's numbers to
  another.
  - TMLR: `assets/tmlr_reviews_full.db` (`references/reality-and-topic-selection.md`, sections 3 and 9).
  - ICLR, NeurIPS, ICML: `assets/<venue><year>_reviews.db`, built from OpenReview with
    `scripts/build_venue_review_db.py` and queried with `scripts/venue_reviews.py <name> --summary` (also `--reviews`
    and `--meta` for excerpts). Read the SCOPE line first. ICLR makes every review public, so its outcome shares are
    base rates. NeurIPS and ICML make reviews public for accepted papers only (plus rejected papers whose authors
    opted in), so their databases show what reviewers write, even about accepted papers, but give NO acceptance rate.
  - ACL and other ARR venues, CVPR, AAAI, JMLR: reviews are not public, so no database exists; say so.
  - Bundled databases are seeded random samples of 1,000 papers (seed 0) from the 2026 editions, downloaded
    2026-12-27, with **scores and outcomes only**: no review, meta-review or abstract text, because the reuse licence
    of OpenReview review text is unclear. The meta table keeps the full public counts per outcome. Review themes and
    excerpts (`--reviews`, `--meta`, the theme table) need a full local copy (`<name>_reviews_full.db`), which the user
    builds with `scripts/build_venue_review_db.py` and their own OpenReview account; prefer it when accessible and say
    which copy was used. Never publish or commit a full copy.
  - Read them with care: rating scales differ by venue (compare within a venue, never across); ICML publishes no
    meta-reviews; ICLR desk-rejected papers can carry reviews (desk rejection during the review period); theme shares
    are keyword matches, so treat them as approximate.
  - Recompute every number with the script; never quote one from memory.
- **Desk-reject gate and HARD STOP** (`references/reality-and-topic-selection.md`, sections 4 and 4b). Items that name
  TMLR are replaced by the profile's equivalents: its own AI-use rule, its unmodified style, its page limit, its
  required sections and checklists, its caps. The mock desk review against the database (HARD STOP item 2) is
  TMLR-only; for other venues, compare pages 1 and 2 with that venue's database where one exists (ICLR for accepted
  versus rejected; NeurIPS and ICML for accepted papers only), otherwise with recent accepted papers from the official
  proceedings, and say how much weaker the check is. Items that do not depend on the venue (general
  question, plain writing, independent human reader, oral defence, novelty, mock referee report) stay as they are.

## 4. Profiles of common venues

Read on 2026-12-26 from each venue's official pages (page titles given). Editions are the latest published at that
date; re-read the current pages before every submission, because limits, statements and policies change each year.
"Not stated" means the page read did not say; check the venue's other official pages.

**TMLR (default).** `references/tmlr.md`.

**NeurIPS** (NeurIPS 2026 Main Track Handbook; NeurIPS 2025 Call for Papers).
- Main text: 9 content pages including figures and tables; references, optional technical appendices and the
  mandatory paper checklist do not count. One extra content page for the camera-ready version.
- Use that year's LaTeX style file (its "preprint" option for preprints); style or page-limit violations may be desk
  rejected. Double-blind, including supplementary and linked material; no acknowledgements at submission.
- Paper checklist, included in the template: mandatory.
- LLM policy: describe LLM or agent use in the experimental setup when it is an important, original or non-standard
  component; spell checking, editing and basic code help need no documentation; LLMs cannot be authors.
- Non-anonymous preprints do not cause rejection; a public version must not say "under review at NeurIPS".
- A limitations section is not stated as required; reviewers are asked whether limitations are addressed.

**ICML** (ICML 2027 Author Instructions).
- Main body up to 8 pages, then any number of pages for references and appendices; 1 extra page for the camera-ready
  version. LaTeX only, with the year's style files; US letter.
- Double-blind; refer to the authors' prior work in the third person.
- An AI Disclosure Statement is required (unnumbered section before the references; not counted in the page limit).
  The details are in ICML's Generative AI Policy for Authors: read it before writing the statement.
- Works made public less than two months before the full-paper deadline count as concurrent. Submission quotas and
  reciprocal reviewing: a separate ICML page.

**ICLR** (ICLR 2027 Author Guidelines).
- Main text 9 pages or fewer at submission, 10 at rebuttal and camera-ready; strictly enforced. References and
  appendices after the bibliography are unlimited, but reviewers need not read appendices.
- Not counted: the AI use statement (required; see ICLR's AI Policy for Authors), the optional ethics statement (at
  most 1 page), the optional reproducibility statement, acknowledgements.
- Double-blind; arXiv posting allowed during review; dual submission is not.
- Caps: at most 20 papers per author; reciprocal reviewing required for authors of 3 or more papers, and every paper
  needs a qualifying reviewer author unless exempt.

**ACL and other ARR venues** (ACL Rolling Review Call for Papers).
- Long papers up to 8 pages of content, short papers up to 4. Not counted: the Limitations section, an optional ethics
  section, references, appendices (after the references).
- A section titled "Limitations", before the references, is mandatory; papers without one are desk rejected. It
  discusses limitations only, with no new methods or results.
- The Responsible NLP checklist is completed at submission; wrong or incomplete answers can lead to desk rejection.
- Official ACL style template, unmodified. Two-way anonymized; non-anonymous preprints allowed (no anonymity period
  since 15 February 2024) unless the author chose the binding no-preprint option.
- Generative AI use for writing or coding is disclosed in the checklist and the acknowledgements; grammar and spell
  checkers need no disclosure. Hidden prompt injections can lead to desk rejection.

**CVPR** (CVPR 2027 Author Guidelines).
- 8 pages including figures and tables; extra pages only for references and the mandatory LLM Usage Statement.
- The year's template is required; altered margins or fonts are grounds for desk rejection.
- A section titled "LLM Usage Statement" after the main text and before the references is required; if no tools were
  used it must say so in the prescribed words.
- Double-blind; arXiv posting allowed; do not call the paper "under submission to CVPR" in public.
- At most 25 submissions per author. Rebuttal: one page with the rebuttal template, no new experiments.

**AAAI** (AAAI-27 Submission Instructions).
- Up to 9 pages, pages 8 and 9 for references only, so at most 7 pages of non-reference content.
- AAAI two-column camera-ready style from the year's author kit; US letter; Type 1 or TrueType fonts.
- Double-blind. A reproducibility checklist from the author kit is uploaded separately from the paper.
- Preprints (such as arXiv) allowed. At most 10 technical-track submissions per author. AI policy: not stated on
  that page.

**JMLR** (JMLR Information for Authors).
- No fixed limit; papers over 35 pages may take longer, and papers over 50 pages need a justification in the cover
  letter and may be desk rejected (appendices count).
- JMLR LaTeX style file required. The title page includes the corresponding author's details; the review model is
  not stated on that page.
- A cover letter is required: overlapping prior publications, co-author consent, conflicts, 3 to 5 suggested action
  editors and reviewers, keywords.
- An extended conference paper must go into much greater depth; attach the prior paper and explain the differences.
  Preprints allowed. AI policy: not stated on that page.

**arXiv only.** `references/tmlr.md`, arXiv packaging.

To add a venue, build its profile with section 2 and add it here with the page titles and the date read.
