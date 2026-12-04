# Peer review: how it runs, how reviewers read, and how to write for it

Sources: the author's private notes on the Nature Masterclasses course "Focus on Peer Review" (four modules, completed
17 Nov 2026; files Moduel 01.txt to Moduel 04.txt, not bundled) and the Nature process infographic (2017). Not sources:
the handbook derived from those notes (Peer-Review-Guide.html), and the four answer paragraphs of the unheaded quiz
after Lesson 7 in Moduel 03.txt, which are not course text and must not be cited as the course's view. Venue and
publisher rules were read on the live pages on 2 Dec 2026, unless another date is given.
Conventions: a tag such as (M2.4) means module 2, lesson 4 of those notes, and marks what the course says about
reviewers and editors. A sentence starting "So:" is this skill's author-side reading of it, not a course statement.
[Nature] marks Nature-journal practice or a dated Nature figure: context, never a rule for another venue.
Precedence: the course describes journal review in general, mostly as practised at Nature journals. For a TMLR paper,
`references/tmlr.md` wins wherever the two differ. For acting as a reviewer, read `references/referee-mode.md`.

## 1. The process and who decides
- The steps (infographic): (1) the paper goes to the journal editor; (2) the editor makes a first decision and, if it is
  positive, picks 2 to 3 reviewers; (3) the editor asks them whether they are available and interested; (4) those who
  accept start reviewing, and can send queries to the editor; (5) reports go back to the editor by the agreed date;
  (6) the editor reads the reports and decides: revise or reject; (7) the authors receive the reports with a decision
  letter; (8) the authors return a revised manuscript and a rebuttal letter; (9) the editor sends both to the reviewers,
  and can bring in new reviewers when a specific expertise is needed; (10) the reviewers assess the revision and the
  letter; (11) when no concerns remain, the editor accepts in principle.
- [Nature] averages printed on the infographic (copyright 2017; the averages carry no year, only its count of reviews
  is dated, to 2016): 7 days to decide whether a paper goes out for review, 2.5 reviewers per paper, 42 days from
  submission to the first reports, 2 to 3 rounds, 173 days from submission to acceptance. They are about a decade old.
  TMLR's own timeline is in `references/tmlr.md`.
- The editor decides; reviewers advise. The editor chooses the reviewers, weighs reports that disagree, and is the one
  responsible for the decision (M1.8).
  So: write for two readers. The editor needs the question, the result and the fit quickly; the reviewers need to be
  able to check every claim.
- The first editorial decision comes before any reviewer is chosen (infographic, step 2). [Nature] the editor first
  reads the paper for its editorial fit to the journal, and only then decides which parts need technical advice (M1.8).
  So: a rejection that arrives without reports was decided by the editors without formal review. At a journal like
  Nature it usually concerns fit or interest. At TMLR it can also concern evidence, technical depth or clarity (the
  desk-reject gate in `references/reality-and-topic-selection.md`). Read the stated reason and fix that. Do not rebut
  it, and do not assume the science was reviewed.
- Editors choose reviewers for the aspects of the paper that need an expert check, from their own knowledge or by
  starting from the paper's reference list (M1.8). A reviewer may be asked to judge only the part they know (M1.7).
  So: describe the closest work accurately and fairly, because the search for reviewers may start there. Assume that
  any technical component may be sent to a specialist in it; a component the author could not defend to one is fixed
  or cut. Where a venue takes a cover letter (this skill's inference; the course gives authors no rule for one), write
  it for the editor's first read: the question, the result, why this venue's readers, and what the editor cannot see,
  such as related manuscripts, conflicts and the kinds of expertise the paper needs.
- Reviewers do this on top of their own work, in limited time (M3.2), and tend to answer the first version quickly
  and later versions slowly (M1.5).
  So: make every claim easy to check and every revision easy to verify.
- Review cannot be expected to detect deliberate fraud; it runs on trust that authors submit original manuscripts and
  that reviewers and editors act with integrity (M3.7, the view of a research-integrity editor at BMC). Reviewers are
  told they need not verify authenticity, and that plagiarism checks are the journal's job, not theirs; tools for
  image checks exist (M2.8, M3.2, M3.4, M3.7).
  So: passing review certifies nothing the author did not verify. The claim discipline in SKILL.md is the real
  safeguard.

## 2. How a reviewer reads a paper
This sequence is this skill's composite of the course's suggested five-step strategy (M2.3: steps 2 to 6 below), an
editor's pre-check (M2.2), one editor's account of what a typical reviewer notices first (M2.4) and one reviewer's own
routine (M2.5). Before starting, the reviewer checks that everything needed to judge the paper is there: methods
described in full, data at the level of detail required (raw data, calibrations, how uncertainties were calculated and
propagated), access to data and code (M2.2). Then:

1. First impressions come from the title and abstract, then the introduction, the figures, perhaps the conclusion and
   the reference list. The reviewer registers what stands out: new and exciting, or already seen; key references
   missing; a possible serious flaw. A paper whose content is very hard to grasp is already a major concern. The bigger
   the claim, the stronger the data must be, most of all at selective journals (M2.4).
2. One full read from start to finish, with one question: is the study intelligible? Eight things are checked: a clear
   and important research question; whether the study answers it; whether all claims are supported by data; whether the
   level of novelty fits the journal; who would want to read it; whether the design is appropriate; whether the design
   has a fundamental flaw; whether the technical rigour is strong (M2.3).
3. The paper often rests for a couple of days (M2.3); one reviewer says this lets first reactions and biases settle
   (M2.5).
4. A detailed pass on content: are the methods and the analysis appropriate and robust, and do the results support the
   conclusions. The reviewer notes page and line numbers. These notes become the major comments (M2.3).
5. A pass on readability: logical flow, structure, whether the writing gets in the way of the science, whether the
   figures are presented logically. These become the minor comments (M2.3).
6. Last, the reviewer writes a short summary of the paper and an overall view. It is usually finalised last and is
   often the first thing the editor and the authors read (M2.3, M2.12).

So, for the author:

- The first-impression surface is the title, abstract, introduction, figures with captions, conclusion and reference
  list. It must carry the question, the answer, the scale of the evidence and the position against prior work without
  the body. Run the first-impression pass in `references/checklists.md` on it.
- Reviewers cite places. Give every claim an address: numbered sections, equations, figures and tables. Where the
  venue's template allows line numbers, switch them on: reviewers cite page and line, and otherwise have to number the
  lines themselves (M2.3, M2.10). TMLR's style prints none and must not be modified (`references/tmlr.md`).

## 3. What a reviewer escalates: major and minor
- Major comments (M2.10, M2.11): problems with the study design; incorrect analyses; insufficient data; missing or
  inappropriate controls; improper referencing, including a cited paper that is not the right one for the statement;
  wrong interpretation of results; conclusions the data do not support; limitations the paper does not address. A paper
  that is very hard to understand is a major concern from the first read (M2.4). The short names used across this
  skill, nine categories: design, analysis, evidence, controls, referencing, interpretation, conclusions beyond the
  data, limitations, intelligibility.
- Minor comments (M2.10, M2.11): wording that would be clearer; small additional analyses; small errors or changes in
  figures; typos; the order and arrangement of figures; moving material between the main text and the supplement;
  colours and font sizes.
- [Nature] One Nature-journal editor hopes never to judge a manuscript on how it is written, as long as it can be
  understood, and notes that accepted papers are copyedited (M2.14). The course tells reviewers that content is their
  main concern and that copy-editing is not usually expected of them (M2.3).
  So: do not count on that elsewhere. At TMLR, communicating the findings clearly is part of an acceptance criterion and
  the authors prepare the camera-ready version themselves (`references/tmlr.md`).
- TMLR's form asks a different question about each requested change: does the reviewer's accept recommendation depend
  on it (critical), or would it only strengthen the work (`references/tmlr.md`)? This skill's reading: the two sets of
  labels do not map one to one. Most major comments are critical, but a clarity point can be critical too, and an
  extra analysis can be only strengthening. A mock referee report therefore labels each comment both ways.
- The section-by-section questions behind these comments are the "Reviewer checks" in `references/checklists.md`.

## 4. Requests for more work
- A reviewer may ask for further experiments when the conclusions are not fully supported by the data. A reviewer
  should not ask the authors to broaden the scope: the authors define the terms of their study. A request should be
  necessary, not nice to have, because it costs the authors real time; an idea for extending the work goes in the report
  as an optional suggestion (M2.7). [Nature] A Nature Communications editor asks reviewers to assess the work as
  submitted and not to delay publication with extensions it does not need (M3.2).
- Reviewers are told to judge whether the methods are sound, not whether they would have run the study differently; if
  they find the design flawed, they should say which design would be appropriate and why (M2.7).

So: sort every comment, real or anticipated, into one of five kinds and answer accordingly. Classify by the honest
answer, not by the reviewer's wording: if clarifying would reveal a weakness, the kind is the first one.

1. Needed for a claim the paper makes: do it, or narrow the claim until the existing evidence carries it. (This is also
   how TMLR's first criterion works: `references/tmlr.md`.)
2. Extends the scope: thank the reviewer, say plainly that it lies outside the questions the paper asks, and add it to
   future work if it is sensible. Do not promise it.
3. Prefers another method: show that the method used is sound for the stated aim; add the alternative only if a claim
   depends on it.
4. A misunderstanding: treat it as a defect in the text (section 6), fix the text, and say where.
5. Minor (it asks for no new work and rests on no misunderstanding): make the change and say where.

At TMLR the reviewer's own flag outranks this sort: a request flagged critical is never just declined (the flag rule in
section 8 of `references/reality-and-topic-selection.md`).

## 5. The reviewer's-eye pass (self-review)
Run it at three moments. It never replaces the independent human reader required by the HARD STOP.

- (a) Each paragraph, inside the paragraph workflow: take the "Reviewer checks" that bear on the paragraph from
  `references/checklists.md`. They seed the reviewer questions in the delivery format. Mark each question major or
  minor.
- (b) Each finished section: go figure by figure, as one senior reviewer does (M2.11), and claim by claim (evidence
  complete, comparison fair, conclusion supported, link to the next item). Check that the text says exactly what each
  figure and table shows, with nothing described that is not shown and nothing shown that is not described (M2.8).
- (c) The whole paper, before any submission: the mock referee report below. It is item 6 of the HARD STOP in
  `references/reality-and-topic-selection.md`, which also says when it is run.

Step 3 of section 2 gives reviewers a pause between readings (M2.3, M2.5). So: the author's own last read-through
comes after some days away from the text, and a reply drafted in irritation waits a day before it is sent.

Mock referee report, step by step:

1. Read as a reviewer has to: the paper and its supplement only, as the compiled PDF shows them (a referee sees no
   source comments and, at a double-blind venue, no author block; put source-only observations in a separate note).
   No chat history, no author explanations, no result files. When a subagent is available, give a fresh one only the
   PDF or the .tex and the venue's criteria. If none is available and this conversation helped write the paper, this
   condition cannot be met: say at the top of the report that the reader was not fresh, cite only what is on the page,
   and recommend repeating the report in a fresh conversation that receives only the PDF.
2. Do the first-impression pass first (`references/checklists.md`) and write the impression down before reading on.
3. Then the full read, the detailed content pass (the whole-paper check in `references/checklists.md`, once for each
   major-comment category) and the readability pass (section 2).
4. Write the report. For TMLR use this one template. For another venue use its form, or the course's structure of
   summary, major comments, minor comments and conclusion (M2.10).
   - Summary of contributions in the reviewer's own words: what the paper set out to do, what it found, how that
     advances what was known, whether it is rigorous (M2.10); the strengths worth keeping (M2.9); then the weaknesses
     (TMLR's form puts both here), as comments numbered major first and then minor. Each major comment: where (section,
     figure, table, equation); what the paper claims there; why the evidence does not carry it, or what is missing;
     what would resolve it (the evidence to add, or the narrower claim). Each minor comment: where, and the suggestion.
   - Claims and evidence (criterion 1): yes or no, with reasons. Credit appendix or supplement evidence only where the
     main text states it and names the item (this skill's reading; `references/tmlr.md`, "Appendix and supplement").
   - Audience (criterion 2): yes or no, with reasons. Answer it as TMLR tells reviewers to: when in doubt about
     interest, assume it. Answer "no" only when a reader could not tell from the paper what was found or (this skill's
     reading) when nothing of interest remains once the unsupported claims are removed.
   - Requested changes: the comment numbers, each flagged critical or strengthening. Do not write the resolutions out
     a second time.
   - Broader impact concerns (`references/tmlr.md`, "Review form").
5. Rules for the mock reviewer: every comment specific and located; a claim that something is not new names the earlier
   paper (M2.15); ask only for what the claims need (section 4); name strengths as well as weaknesses; neutral wording
   about the paper, not the author (M2.9); no softening and no invented defences. Titles and forum ids from the
   bundled database may be given as pointers; a reference recalled from memory is marked "verify before citing".
6. Compare the mock summary with the message the author intends. Any difference is fixed first: clarify the text where
   the evidence carries the intended message; where it does not, add the evidence or narrow the claim (section 4).
7. Calibrate against real reviews, in at most two runs:
   `python scripts/sample_reviews.py --title <topic words> --all-words --claims no` prints excerpts of real TMLR
   reviews of similar papers, and `--decisions` prints what editors wrote. Look for three things: which kinds of
   request recur, how requests are located and worded, and which ones reviewers call critical. Never copy the
   excerpts. For another venue, read published review files of similar papers where the venue or a neighbouring one
   publishes them (the course names eLife, F1000Research, some BMC journals, Nature Communications, EGU journals and
   PeerJ: M2.15).
8. Report to the author bad news first (realism protocol). The pass criterion: no major comment is left open (each is
   fixed with evidence, or the claim is narrowed, or it is stated in Limitations and no remaining claim depends on it),
   no requested change that the mock reviewer flagged critical is left open, and at TMLR the mock reviewer answers yes
   on both criteria. Say plainly: a mock referee report by Claude can catch weaknesses before a reviewer does; whether
   it changes the outcome is untested. It predicts nothing and does not replace the independent human reader.

## 6. Answering reviewers and revising
Mindset, from an author's account in the course (M1.8): review is not a contest to win, and the reviewer's outside view
is the useful part. Far more often than a real flaw, the reviewer has not understood something. The productive answer
is to improve the presentation at that point, not to argue that the reviewer did not read properly.

So, the procedure for a round of reports (the tags name the course statements each step rests on):

- Read the decision letter first, then the reports (the authors receive both together: infographic, step 7). The
  letter carries the outcome and may single out what the editor wants answered. "Revise" is not an acceptance: every
  round ends in a new decision (infographic).
- Read each reviewer's summary next. Where it differs from the intended message, either that passage is unclear or the
  message claims more than the evidence carries (the first kind in section 4). The conclusion of a report shows which
  issue drives that reviewer's view (M2.10), and the strengths it names mark what should survive the revision (M2.9).
- Answer every comment from every reviewer: an adequate response to the critique is part of getting published (M1.1).
  Sort each comment with section 4. Put first what the letter singles out and what more than one reviewer raised.
- Write one response document, organised by reviewer and then by comment: the comment quoted, the answer, the change
  made and where it is (section, figure, page). Add a short list of all changes. Keep the changes targeted.
- When two reviewers ask for opposite things, say so in both replies, state which course was taken and why, and leave
  the weighing to the editor: reports differ, and mediating between them is the editor's job (M1.8). Do not try to
  satisfy both halfway. When it is unclear which requests decide the outcome, ask the editor (at TMLR, the Action
  Editor) before revising.
- Before sending, check every reply against the rebuilt PDF: each change the letter claims is in the paper at the place
  it names, and the paper contains no change the letter does not list. At re-review the reviewers read the letter
  against the revised manuscript (infographic, step 10; M1.5).
- Contact the editor, briefly and factually, in four more cases: a round that runs well past the venue's stated time
  (a neutral status query); a deadline that cannot be met (ask before it passes); an error found in the submitted
  paper (at once); specific evidence that a reviewer has a significant conflict (in a separate note, never in the
  response to the reviewers). Reviewers are told the same: raise a delay, a problem or an ethical concern with the
  editor early (M2.13, M3.1, M3.9).
- Use the tone asked of reviewers: neutral and academic, about "the paper" and "the comment", specific, and free of
  sarcasm and colloquialisms, which readers whose first language is not English can misread (M2.9). No irritation.

What else the course says, each with this skill's reading:

- The editor forwards the revised paper and the letter to the reviewers, and may bring in a new reviewer for a specific
  expertise (infographic) or, more rarely, replace a reviewer; the replacement starts from the earlier reviewer's
  comments, to see whether they were addressed (M4.3).
  So: make the response stand alone.
- Editors read the reports against each other. In one editor's account, two of three reviewers found important flaws,
  the third wrote a glowing report, and the editor put the difference down to the author's reputation (M3.5).
  So: a favourable report does not cancel a flaw another reviewer found. Answer the flaw.
- A reviewer may cover only part of the paper (M1.7). [Nature] A Nature Communications editor asks reviewers to say in
  confidence which parts they could not assess, so that someone else can be found for them (M3.2).
  So: a section no reviewer commented on has not passed. Do not cite silence as approval; a later round can bring a
  specialist for it (infographic, step 9).
- Reviewers may discuss the paper with nobody except the editor, unless the editor has agreed to a named helper (M3.6).
  So: all contact goes through the editor or the venue's system. Never approach a reviewer directly, even when the
  identity seems obvious.
- Where reports and correspondence are published with the paper (transparent review, M4.1), the response is public and
  permanent. TMLR's reviews and replies are public on OpenReview (`references/tmlr.md`). Write it as part of the record.
- A decision can rest on more than the visible reports: many journals give reviewers a confidential box for the editor,
  although reviewers are told not to contradict there what they tell the authors (M2.14).
  So: answer the decision letter, and do not argue that the reviews were positive.
- Reviewers are told to be specific, to back a statement such as "this is not new" with a reference, and that an overly
  inflammatory report may be unusable for the editor (M2.9, M2.15).
  So: if a report is vague, hostile or wrong, answer its checkable content calmly and specifically, ask (through the
  editor) which earlier work is meant when none is named, and leave the tone to the editor.
- Expect more than one round at a journal: two or three cycles are typical (M1.5). At TMLR the exchange happens inside
  one discussion period (`references/tmlr.md`).
- A paper sent on to another journal can land with a reviewer who already reviewed it elsewhere (one of the course's
  conflict scenarios, M3.3).
  So: after a rejection, fix what the reports found before sending the paper anywhere else.

The TMLR-specific playbook, with what the review database shows, is section 8 of
`references/reality-and-topic-selection.md`.

## 7. Ethics and integrity that touch the author
- Anonymity. In double-blind review authors sometimes give themselves away, for example in how they refer to earlier
  work, and reviewers are told not to try to work out who the authors are (M3.3). Double-blind review exists to remove
  bias from the authors' country, institution, gender or name; a reviewer who recognises a well-known name may assume
  quality, and an unknown name may be assumed weaker (M3.5, M4.1).
  So: for a little-known author, intact anonymity is protection. Follow the Anonymity section of SKILL.md exactly, and
  take double-blind review where a journal offers it as an option ([Nature] the course says Nature journals do, M3.5;
  the policy page now says some do: nature.com/nature-portfolio/editorial-policies/peer-review, read 3 Dec 2026).
  A named preprint has two sides: it makes the author findable, but it dates the work, and a slow round can let others
  publish first (M1.5). State both to the author and let them choose.
- Reuse of text and figures. Copying published text or figures without proper credit is plagiarism even when the earlier
  work is the author's own (M3.4).
  So: wording reused from a thesis, a preprint or an earlier paper is cited or rewritten.
- Duplicate submissions, and results spread over several papers. Sending the same or a similar paper to several
  journals at once, or spreading one set of results over several papers, is what reviewers notice when they see both,
  and they are told to report it (M2.13, M3.4).
  So: one manuscript per set of results, at one venue at a time. Where a workshop version, a thesis chapter or a
  companion paper overlaps, cite it (in the third person at a double-blind venue), say in the paper what is new here,
  and tell the editor wherever the venue gives a place for it.
- Suggested and excluded reviewers. Authors sometimes suggest whom to approach or to avoid. A BMC research-integrity
  editor lists this among the ways review gets manipulated, says no editor will honour a request that excludes
  reviewers by country, and reports one large-scale case, across publishers, of fake reviewer identities (M3.7).
  So, where a venue asks for names: suggest only independent experts (no co-author, grant co-applicant, colleague past
  or present, supervisor or trainee of any author); oppose only named individuals or, where the venue allows it, named
  laboratories ([Nature] Nature Portfolio does: the policy page cited under Anonymity, read 3 Dec 2026), never a
  country or any other category of reviewers, each with one factual reason; treat the names as advice the editor may
  ignore. Beyond that, do not try to steer the choice.
- Conflicts. [Nature] A Nature Communications editor describes screening reviewers for joint publications, shared
  institutions and supervisor or postdoc ties, says editors cannot know every conflict, and recalls a case where a
  conflict found late meant withdrawing the reviewer, with a risk of delay (M3.2).
  So: keep the conflict information in the submission system complete. A reviewer's slight, declared acquaintance is
  no ground for a complaint; only a significant conflict, with evidence, is worth raising with the editor (the course
  grades conflicts the same way for reviewers, M3.3).
- Reproducibility. [Nature] Reviewers do not vet a paper for reproducibility as such; they check that it meets the
  journal's and the field's standards, including a description that lets others verify or extend the findings (M4.4).
  So: find the reporting or reproducibility checklist the venue or the field uses, fill it in while writing, and keep
  it consistent with the Method section and the released code.
- AI use is governed by the venue. TMLR requires a first-page footnote (`references/tmlr.md`). Springer Nature journals
  do not accept an AI tool as an author and require generative-AI use to be declared in the manuscript: in the Methods
  when it was part of the research, plus an AI Use Declaration (read 2 Dec 2026:
  group.springernature.com/gp/group/ai/ai-guidance-for-researchers-editors-reviewers and
  nature.com/nature-portfolio/editorial-policies/ai). Check the target journal's own page before submitting; these
  policies changed more than once in 2026 (archived copies of the nature.com page, read 3 Dec 2026).

## 8. Review models and special cases
- Review models (M4.1): single-blind, double-blind, open, transparent and post-publication. What open and transparent
  review mean differs from journal to journal; one systematic review counted 122 definitions of open review.
  So: read the venue's own description.
- What reviewers are asked differs by journal. In one editor's description, less selective journals probably want to
  know only whether the methods are right and the data support the conclusions; selective journals also want to know
  whether the result is interesting to the reviewer and the community. Some forms ask for a recommendation (M4.3).
  So: read the venue's reviewer guide and review form before writing, and write to that form.
- Registered reports (M4.2, M4.7): at stage 1 reviewers judge the importance of the question, the plausibility of the
  hypotheses and the soundness and feasibility of the methods and design, before any data exist; acceptance in
  principle follows. At stage 2 they check that the authors did what they said and that the conclusions follow; they
  cannot ask for new experiments or object to the outcome. Results-free review hides the results of a finished study
  from reviewers until the rationale and methods have been judged (M4.7).
  So: use stage 1 as a test for any topic (section 7 of `references/reality-and-topic-selection.md`).
- Dataset papers (M4.5): reviewers check completeness and clarity: everything supplied, how the data were generated,
  well-organised files, the description, public access, a standard reusable format. They do not judge whether the data
  advance the field and need not analyse the whole set.
  So: prepare a released dataset or results archive to that list.
- Review articles (M4.6): a broad and fair account of the topic, timely, with the right references, balanced between
  arguments and counter-arguments, logically organised, conclusions supported. [Nature] One Nature Reviews editor says
  that at her journal an opinion piece may argue one side but should still acknowledge the other (M4.6). (TMLR no
  longer considers surveys: `references/tmlr.md`.) For the introduction, the course asks for relevant recent work, not
  an exhaustive survey (M2.6).
  So: hold a related-work section to the same standard.
