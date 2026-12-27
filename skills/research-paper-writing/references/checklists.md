# Section checklists and reviewer preparation

Each section gives the author's checklist and then "Reviewer checks": questions the peer-review course gives reviewers
for that part of a paper (the tags such as (M2.6) and the full account are in `references/peer-review.md`). Items tagged
M2.11 are one senior reviewer's routine and items tagged M2.4 one editor's account of a first read: useful, single
views. Use the checks to seed the reviewer questions in the delivery format, and mark each question major (design,
analysis, evidence, controls, referencing, interpretation, conclusions beyond the data, limitations, intelligibility) or
minor (wording, small analyses, figure details, ordering). ML reading of the course's lab vocabulary (this skill's
translation, not the course's): controls = baselines, ablations and sanity checks; repetitions = seeds and runs;
materials = datasets, splits, model versions and prompts; instruments = metrics and evaluation code.

## Title
Short, clear and descriptive; the detail belongs in the body.
Reviewer checks (M2.6): does it describe the paper; does it centre on the main and most novel finding; would it draw
the intended reader; is there hype, or catchiness bought at the cost of clarity?

## Abstract (about 150 to 250 words, one paragraph)
Five moves, one or two sentences each: context, gap, what was done (data, models, scale), findings with the
strongest numbers, takeaway. Every number must appear, identically, in the body. No citations, no undefined
acronyms, no claims absent from the results.
Reviewer checks (M2.6): can a reader find the answer to five questions: why was the study done, what was done, how,
what was found, what does it mean? Is the tone academic, and is it more than a list of findings?

## Introduction
1. Context: the setting and why it matters now.
2. Stakes: what goes wrong if the problem is ignored.
3. Gap: what is unknown or unverified, with citations to what exists.
4. What we do: approach and research questions.
5. Findings: one clause per finding, pointing to sections.
6. Contributions: 3 to 5 concrete, checkable items.

Reviewer checks (M2.6): is there enough context for this venue's readers (a broad readership needs more than a
specialist one); is recent, relevant work described accurately, with referenced statements, and are its limitations,
controversies or gaps named; is it clear why the study was needed; do the references reflect the current state of the
field, fairly and in balance? Relevant recent work is wanted, not an exhaustive survey.

## Related work / background
Organise by idea, not by paper. Each subsection ends with how this paper differs from or builds on the cited work.
Reviewer checks (M2.6): is recent work on the topic described accurately and cited in balance, with limited
self-citation and the seminal studies present; is each cited paper the right source for its statement (M2.11)? A
reviewer who knows the field checks the reference list early for significant omissions (M2.4).
So: describe the closest earlier results fairly.

## Method / protocol
Enough detail to reproduce: data and splits, models and versions, exact procedures, metrics and their definitions,
statistical tests, compute. Point to the code.
Reviewer checks (M2.7): do the design and methods fit the aims stated in the introduction; could another researcher
repeat the work from this description; are there proper controls; are the outcomes defined; are the instruments and
techniques validated; are the conditions acceptable and the materials identified; are the statistics sound, with errors
and uncertainties reported; was the study run objectively and under ethical guidelines? The reviewer judges whether the
method is sound, not whether another would have been preferred. A flawed design is a major comment (M2.10).

## Results sections
Open each with the question it answers. Lead with the main finding, then the evidence (figure/table first
mention), then exceptions, then what it means. Captions must be readable on their own: what is plotted, how to
read it, and the takeaway.
Reviewer checks (M2.8): whether the results surprise or not, do the claims go no further than the data (an assessment
the course calls critical for the editor); are there enough repetitions; if a result looks unreasonable for the design,
does the paper explain it; does the text describe exactly what the figures and tables show, with nothing described that
is not shown and nothing shown that is left undescribed? Then figure by figure (M2.11): was the experiment appropriate,
are the necessary controls there, is the conclusion supported, and does the logic carry from one figure to the next?
So: report a null or negative result as plainly as a positive one, and show the design could have detected the effect.

## Figures, tables and captions
Reviewer checks (M2.3, M2.8): publishable quality; understandable as a stand-alone item; data shown clearly and
accurately; presented logically; nothing that could look manipulated. Minor, but noticed (M2.11): arrangement and order,
colours, font sizes, and whether an item belongs in the main text or in the supplement.
So: axes, units and sample sizes are on the figure; the same number reads the same in the figure, the table and the
text; where only some runs or examples are shown, say how they were chosen.
How to plan, draw and check figures (plots from result files, TikZ diagrams): `references/figures.md`.

## Discussion, limitations, broader impact
Discussion synthesises across results and gives actionable recommendations. Limitations list every assumption and
gap a reviewer could raise, plainly and without hedging them away. Broader impact states who is affected and how.
Reviewer checks (M2.8): does the conclusion answer the research question and match the stated aims; is it supported by
the findings, or are there alternative explanations for the results; are the implications explained; are the results set
in the context of published studies; does the final conclusion hold against that literature as well as against the
paper's own data (M2.11)? Nothing is introduced here that the paper has not set up earlier. Limitations the paper does
not address are a major comment (M2.10).

## References
Reviewer checks: those under Introduction and Related work above, on top of the Citations rules in SKILL.md.

## Data, code and supplementary material
Reviewer checks (M2.2, M2.13, M4.5): can the reviewer open the data and code; is the level of detail enough to judge the
claims (raw data, how uncertainties were calculated); are the files organised and described; is the description
sufficient for others to verify or extend the work ([Nature], M4.4); is the format standard and reusable?
So: on the day of submission, test the anonymised link from a clean browser; add a README that maps each table and
figure to the script and the result file behind it.

## First-impression pass (on the finished draft, and again before submission)
Read only what a reviewer looks at first (M2.4): title, abstract, introduction, figures, perhaps the conclusion and the
reference list. Here, read all six, captions included. If this conversation helped write the paper, the reader is not
fresh: say so (details in section 5 of `references/peer-review.md`). Then answer without opening the body:

1. What is the question, and what is the answer?
2. What is new against the papers cited? Would a reviewer think "I have seen this before"?
3. How large is the claim, and is evidence on that scale visible here (models, datasets, runs)? Large claims need
   strong data, most of all at highly selective journals (M2.4).
4. Is a key paper missing from the reference list?
5. Does anything look like a serious flaw at a glance (one model, a tiny sample, an unequal comparison)?
6. Is it easy to grasp what is reported? A paper that is very hard to grasp is a major concern for a reviewer (M2.4);
   this skill's stricter rule: anything short of easy gets fixed.
7. Who would want to read this (M2.3, M2.12), and can they tell from these parts that it is for them? At TMLR:
   criterion 2 and one of the desk tests (`references/tmlr.md`, Criteria wording and Desk stage).

Every answer a reviewer would hold against the paper is dealt with before submission. If the weakness is real, fix the
work or narrow the claim. If the body already answers it, bring that answer into these parts: the first impression must
not depend on the body. This pass is a working step: show the author the first impression in at most five lines.

## Whole-paper check against the major-comment categories (before any submission)
Go through the paper once per category: design; analysis; evidence; controls (M2.11); referencing; interpretation;
conclusions beyond the data (M2.3, M2.11); limitations; intelligibility (M2.4). The other six are the course's examples
of major comments (M2.10). For each, write "clear" or where the weakness sits. Also a working step: show the author only
those not clear. The mock reviewer does this as the detailed content pass (section 5 of `references/peer-review.md`).

## Reviewer preparation (do this for every paragraph)
For each claim, write the most likely reviewer question and a one-line answer grounded in evidence or in a stated
limitation. Typical questions: is the comparison fair; is the baseline strong enough; is the effect significant;
does the result depend on a prompt, seed or subset; could contamination explain it; is the metric appropriate;
what is the scope of the claim; can it be reproduced.
A question whose honest answer is "not tested" leads to one of three things: new evidence, a narrower claim, or a
stated limitation on which no remaining claim depends.
