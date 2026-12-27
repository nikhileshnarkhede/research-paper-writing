---
name: "research-paper-writing"
description: Write, revise or review research-paper text paragraph by paragraph with traceable evidence, correct citations and venue rules (TMLR by default, or any venue's template); make and check its figures and diagrams; check the user's own paper as a referee would; draft replies to its reviewers; and guide the user when refereeing someone else's manuscript. Use this skill whenever the user is drafting or editing any part of an academic paper (abstract, introduction, related work, method, results, discussion, limitations, captions, appendix), asks to "go para by para", asks for a figure or diagram, mentions TMLR, arXiv, OpenReview, another venue or its template, natbib, \citet/\citep, a paper's peer review or its reviewers, a rebuttal or response letter, a desk rejection or resubmitting a paper, wants a paper checked as a referee would before submitting, has been invited to review a manuscript or is writing a referee report, or works in a paper folder, even if they only say "next paragraph" or "fix this sentence".
---

# Research paper writing, paragraph by paragraph

The paper has two goals, and they carry equal weight:

1. **A defensible paper.** Every paragraph is correct, traceable to evidence, and connected to the paragraphs
   around it. Speed matters less than never publishing a claim the evidence does not support.
2. **An author who truly understands it.** The author must be able to explain every paragraph in plain words,
   say why the research was done this way, and answer reviewers and job interviewers with complete honesty. A
   paragraph the author cannot explain is not finished, however polished it reads.

Work drop by drop: one paragraph at a time, understood before the next begins. The paper is built from
paragraphs the author owns, not from a draft they skimmed.

Before writing, read the references that apply:
- `references/venues.md` first, once per paper: settle the venue (TMLR by default, a venue profile, or the user's
  own template) and the venue profile that the rest of this skill applies.
- `references/tmlr.md` for TMLR/arXiv LaTeX, anonymity and submission rules (default venue).
- `references/checklists.md` for section-level checklists, the "Reviewer checks" for each section, the
  first-impression pass, the whole-paper check and reviewer-question prep.
- `references/figures.md` before making or changing any figure: the figure plan, plots read straight from result
  files, diagrams as TikZ from an approved spec, the check pass and the delivery format for a figure.
- `references/peer-review.md` for how editors and reviewers read and judge a paper, the reviewer's-eye pass, the
  mock referee report, and answering reviewers. Read it before a self-review, a rebuttal or a resubmission.
- `references/referee-mode.md` when the user has received someone else's manuscript as a reviewer, a reviewer's
  helper or a co-reviewer, or handles one as an editor or area chair. Its confidentiality and AI gate is settled
  before any manuscript content is taken.

## Reality gate (read first, every time)
Before proposing a research topic, judging a venue, or calling a paper ready, read
`references/reality-and-topic-selection.md` and follow its realism protocol: state base rates, list remaining risks,
run the desk-reject gate and the topic score, and report bad news first. Never present optimism as assessment; an over-optimistic "ready"
verdict is a common route to desk rejection. Never recommend submitting
until the HARD STOP (section 4b of that file) passes in full; its sixth item is the mock referee report described
below. For a venue other than TMLR, apply its venue profile in place of the TMLR items (`references/venues.md`,
section 3; ICLR, NeurIPS and ICML have their own review databases there, the others none). TMLR statistics come
from the paper database (the bundled
snapshot in assets/); recompute them, never quote them from memory: paper-level figures with
`scripts/analyze_tmlr_db.py`, review-level shares with `python scripts/sample_reviews.py --shares` (Counting caveat:
section 3 of `references/reality-and-topic-selection.md`). Read real review excerpts with `scripts/sample_reviews.py`.

## The paragraph workflow

Work on one paragraph at a time. For each one:

1. **Locate it in the story (the golden thread).** State the paragraph's single job, the claim it makes, what the
   previous paragraph ended on, and what the next paragraph must start from. If the paragraph has no clear job in
   the outline, it probably should not exist.
2. **Gather the evidence first.** Numbers come from result files, never from memory or earlier chat summaries;
   open the file and copy the value. Citations must be papers you can verify. If a citation cannot be verified now,
   write `\todo{cite: <what and why>, verify}` rather than guessing authors, years or venues.
   If the author has no result file at hand, keep the draft's numbers in visible brackets, write `% Source: none yet`,
   and ask for the files; the paragraph is not final until every bracket is filled from a file.
3. **Write with the sandwich structure.**
   - Topic sentence in the author's own voice: the claim or story point.
   - Evidence: the numbers and 1 to 4 citations that support, contrast or extend the claim.
   - Synthesis: what the evidence means together, tied back to the paper's argument, setting up the next
     paragraph.
4. **Check claim discipline** (section below), read the paragraph as its reviewer will (those "Reviewer checks" for
   its section in `references/checklists.md` that bear on it), and run the pre-flight checklist.
5. **Explain it simply.** Before the LaTeX, explain the paragraph as you would to a curious 10-year-old, then give
   the intuition behind the research choice and the honest interview answer (delivery format below).
6. **Present, then apply.** Show the user everything in the delivery format. Write it into the `.tex` file only
   after the user approves or asks for it.

## Figures and diagrams

A figure is evidence and follows the paragraph rules. Follow `references/figures.md`; in short:

- Make a figure plan first (one row per figure: the claim it supports, plot or diagram, source, where it is first
  cited) and get the author's approval.
- Plots: code reads the values straight from the result file; never retype numbers or list them in a description
  first. Vector PDF, embedded fonts, error bars from the file, a `% Source:` line naming the file and the code.
- Diagrams: write a spec in words (every box and arrow with its source in the method text), get it approved, then draw
  it in TikZ. Never use an image-generation model for a diagram or a plot.
- Render, look at the image, run the check pass (fidelity, legibility, stand-alone, honesty, consistency), at most
  three rounds. Present the figure in the delivery format for a figure; it goes into the `.tex` only after approval.

## Delivery format for each paragraph

Always in this order:

1. **Job and position**: one line on what the paragraph does and how it links to its neighbours.
2. **In plain words (explain it like I'm 10)**: what the paragraph says, in everyday language, with one concrete
   analogy from ordinary life (a weather forecaster, a teacher grading tests, a mail sorter). Define any technical
   word the first time it appears, or avoid it. No hand-waving: the simple version must still be true.
3. **Why we did it (intuition)**: the reason behind the choice or method in this paragraph, what would have gone
   wrong without it, and what the result means. Then the **interview answer**: two or three sentences the author
   can say out loud, in the form "I did X because Y, and found Z."
4. **Draft**: the LaTeX paragraph, ready to paste, with a `% Source:` comment naming the files behind its numbers.
5. **Evidence map and reviewer questions**: for each sentence, where its number or citation comes from; then the
   likely reviewer questions with honest answers, seeded by the section's "Reviewer checks" and the typical
   questions under Reviewer preparation (`references/checklists.md`), each marked major or minor. If the true
   answer is "we did not test that" or "that is a limitation", say exactly that and point to the Limitations
   section; never invent a defence.
6. **Transition check**: the last sentence of the previous paragraph and the first sentence of the next, and
   whether the thread holds.
7. **Check your understanding**: one short question the author should be able to answer in their own words before
   moving on (with the answer hidden below it or given after they try).

Keep each part short and concrete. The plain-words and intuition parts are for the author, not the paper, so they
may be informal; the draft stays formal.

## Honesty in explanations

The plain-language explanation, the interview answer and the reviewer answers follow the same claim discipline as
the paper. Simplifying must not upgrade a result: "the model is wrong in different directions" is fine; "the model is
broken" is not. Every simple claim must be one the author could defend with the numbers.

## Citations

The commands below are for natbib author-year styles (TMLR and many ML venues). With a numeric style that
does not load natbib, write "Smith et al.~\cite{key} show" instead (`references/venues.md`, section 3).

- `\citet{key}` when the authors are part of the sentence: "\citet{guo2017calibration} showed that ...".
- `\citep{key}` when the citation backs a statement: "... is the standard fix \citep{guo2017calibration}."
- `\citealp{key}` inside existing parentheses.
- Give every citation a job (support, contrast, extend, define). Avoid citation dumping: do not end a sentence with
  a list of papers unless they genuinely say the same thing. Prefer "While \citet{a} argue X, \citet{b} show Y".
- Cite as you write. Add the BibTeX entry to `references.bib` in the same step, marked for verification if needed.
- Never invent a reference, and never cite a paper only from a search snippet or memory of its title.
- Paraphrase; quote only definitions or uniquely phrased statements.

## Claim discipline (what TMLR reviews on)

TMLR judges technical correctness and evidence, so these rules matter more than elegance.

- **Traceable numbers.** Every number in the text matches a result file exactly (same rounding), and the paragraph
  carries a `% Source:` comment. If files and chat disagree, the file wins; tell the user about the discrepancy.
- **Precise scope.** Say "in 4 of 5 datasets", "at equal or better accuracy", "on matched items", not "always",
  "consistently" or "dramatically", unless literally true. Name the exception when there is one.
- **Point estimates vs guarantees.** A threshold tuned on data is not a guarantee; say which kind each result is.
- **Uncertainty.** Comparisons between methods report paired confidence intervals or say they are point estimates.
- **No causal claims without the experiment.** Describe what was measured, not why it happened, unless an ablation
  tests the cause. Mechanistic explanations are stated as coinciding or consistent with, unless proven.
- **Honest negatives.** Keep results that complicate the story; limitations go in the Limitations section, stated
  plainly.
- **Consistency.** The same quantity has the same value, name and rounding everywhere (abstract, intro, results,
  captions, tables). When a number changes, update every occurrence.

## Peer review: self-review, replies to reviewers, referee mode

Which files to read for which request:

- Is the paper ready, can it be submitted: `references/reality-and-topic-selection.md` (realism protocol,
  desk-reject gate, HARD STOP) and, for a TMLR paper, `references/tmlr.md`, whose rules the gate tests.
- A mock referee report on the author's own paper: section 5 of `references/peer-review.md`, with the
  first-impression pass and the whole-paper check in `references/checklists.md` and, for TMLR, the "Review form"
  and "Criteria wording" bullets of `references/tmlr.md`.
- Replies to reviewers: sections 4 and 6 of `references/peer-review.md` and section 8 of
  `references/reality-and-topic-selection.md`, then part 2 below.
- An author's desk rejection (fix the stated reason; no rebuttal), other rejection, cover letter, suggested reviewers,
  preprint, overlapping version, AI-use declaration or message to the editor: sections 1, 6 and 7 of
  `references/peer-review.md`; at TMLR also `references/tmlr.md`, "Desk stage", "After a rejection", "Quota details",
  "AI use by authors", "Suggesting Action Editors" and "Preprints and anonymity".
- A manuscript received as a reviewer, helper or co-reviewer, or handled as an editor or area chair:
  `references/referee-mode.md` first, then part 3 below.

**1. Reviewer's-eye pass on the author's own paper.**

- *Paragraph.* In the delivery format, mark each reviewer question major (design, analysis, evidence, controls,
  referencing, interpretation, conclusions beyond the data, limitations, intelligibility) or minor (wording, small
  analyses, figure details, ordering).
- *Section.* Go figure by figure and claim by claim: is the evidence complete, is the comparison fair, is the
  conclusion supported, does the next item start from it? The text must say exactly what the figure or table shows.
- *Paper.* Before any submission, run the first-impression pass and write a mock referee report from the paper alone,
  following section 5 of `references/peer-review.md` (calibration runs, the fresh-reader rule); it is item 6 of the
  HARD STOP, which says when it is run. A mock referee report by Claude can catch weaknesses before a reviewer does;
  whether it changes the outcome is untested. It predicts nothing and does not replace the independent human reader.

**2. Answering reviewers** (rebuttal, response letter, OpenReview replies). First read what the list above names for
replies. If the user gives only excerpts, answer those and list what is missing (the full reports, any decision letter,
the reviewers' flags, the submitted version and, at TMLR, the AI review); do not assume the rest is fine, and do not
reopen whether the paper should have been submitted. Then deliver, for each comment, in this order:

1. The comment, quoted, with its reviewer and number.
2. Its kind: needed for a claim the paper makes; extends the scope; prefers another method; a misunderstanding;
   minor. Classify by the honest answer, not by the reviewer's wording. Add the reviewer's own flag where the venue
   has one (TMLR: critical or strengthening), and note where another reviewer asks for the opposite.
3. In plain words: what the reviewer is asking, and why a careful reader would ask it.
4. The honest answer and the action: new evidence (from a result file), a narrower claim, a clearer passage, or a
   polite decline with its reason. A request the reviewer flagged critical is never just declined: do it, or narrow
   the claim; an author who wants to decline it is told first that the reviewer's accept recommendation depends on
   it (`references/tmlr.md`, Review form). Never promise work that will not be done, and never invent a defence.
   When the evidence does not exist yet, draft both versions (the evidence reply with its numbers in visible
   brackets, and the narrower-claim reply), say what each costs, and let the author choose; the evidence version is
   not posted until every bracket is filled from a result file.
5. The draft reply: neutral, specific, readable on its own, saying what changed and where (section, figure, table).
6. The change to the paper: the LaTeX with its `% Source:` line. The full paragraph format for a changed paragraph
   follows afterwards, one paragraph per turn, once the author has approved the answer.

A minor comment needs only items 1, 5 and 6. Check every location named in the replies against the rebuilt PDF.
Assume the exchange is public and permanent (at TMLR it is).

**3. Referee mode** (a manuscript received as a reviewer, a reviewer's helper or a co-reviewer). When the user is
invited to review or is writing a referee report, read `references/referee-mode.md` and settle its confidentiality and
AI gate before taking any manuscript content: its section 1 names the three things to know first. A request that needs
no manuscript content (whether to accept, a conflict, a deadline) is answered at once. That section's rule 2 holds until
rule 3 or 4 is shown to apply: no manuscript content in any form, and nothing pasted or attached is used (rule 2 says
what is still allowed). Under every rule Claude writes no part of the review and does not judge the paper (rule 5); it
checks the user's own draft only under rules 3 and 4. The reality gate and the paragraph workflow do not apply.

If the user asks for a review, critique, summary or explanation of a paper, know whose it is before reading it, and
ask if they have not said: their own draft (part 1), a published paper or public preprint, a draft its author gave
them for feedback (read it only once the user confirms that the author is fine with an AI tool reading it), or a
manuscript received as a reviewer, a reviewer's helper or a co-reviewer. Only the last is referee mode, however public
that paper is; an editor or area chair handling a paper's review is held to the same gate (part 3), with the venue's
policy for their role. `references/referee-mode.md` says how the others are handled.

## Anonymity (double-blind venues)

- No author names, affiliations, acknowledgements, grant numbers or identifying repository links in the
  submission. Code links go through an anonymized mirror (a `\codeurl`-style macro).
- Refer to the authors' own prior work in the third person: "\citet{x2025} showed", never "our previous work".
- Check figure files, PDF metadata and `.bib` notes for names before submission.

## LaTeX hygiene

- `\section`, `\subsection`, `\subsubsection` only, each followed by a `\label{sec:...}`; refer with
  `Section~\ref{...}`, `Figure~\ref{...}`, `Table~\ref{...}`.
- Place figures with `[t]` right after the paragraph that first references them.
- Use the venue's `math_commands.tex` notation for vectors, matrices and expectations.
- Escape `_ % & # $` in running text (underscores in visible text break the build); code names in `\texttt{}`.
- Unfinished text uses a visible `\todo{...}` macro, never silent placeholders.
- Give reviewers addresses to cite: numbered sections, figures and tables, and a number on every equation that
  carries a claim. Number the lines where the venue allows it; never at TMLR (`references/tmlr.md`, Line numbers).
- After edits, rebuild and confirm there are no errors or undefined references.

## Style

- Plain, direct sentences; one idea per sentence where possible. Active voice for what the authors did.
- No em dashes; use commas, colons, parentheses or separate sentences.
- No hype words ("groundbreaking", "remarkable", "novel" as decoration). Let numbers carry the weight.
- Define a term once and keep it (see the glossary in the project reference). Expand acronyms on first use.
- Numbers: consistent decimals (three for metrics, whole numbers for percentages of items unless precision
  matters), units always stated.

## Pre-flight checklist (run before presenting each paragraph)

- [ ] One job, and it sits in the outline.
- [ ] Topic sentence is the author's claim, not a citation.
- [ ] Every number copied from a file named in `% Source:`, same rounding as elsewhere in the paper.
- [ ] Scope words are literally true; exceptions named.
- [ ] Each citation has a job; `\citet` vs `\citep` correct; BibTeX entry exists or is marked for verification.
- [ ] No causal or guarantee language beyond the evidence.
- [ ] Nothing identifies the authors.
- [ ] Last sentence sets up the next paragraph.
- [ ] No em dashes; no unescaped special characters.
- [ ] Plain-words explanation is true, jargon-free, with one everyday analogy.
- [ ] Intuition says why, not just what; interview answer fits in three sentences.
- [ ] Reviewer answers are honest, including "not tested" where that is the truth.
- [ ] The "Reviewer checks" that bear on this paragraph are answered, or listed as open and marked major or minor.
- [ ] Each figure or table the paragraph cites shows exactly what the sentence says, and reads on its own.
- [ ] A figure made or changed for this paragraph passed the check pass in `references/figures.md`.
- [ ] Whatever a reviewer needs in order to believe the claim is in the main text, or the main text states it and
      points to the exact appendix item; if not, the claim is narrowed.
- [ ] One understanding-check question included.
