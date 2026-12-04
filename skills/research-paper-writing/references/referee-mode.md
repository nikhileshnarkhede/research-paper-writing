# Referee mode: when the author is asked to review someone else's paper

Read this when the user has been invited to review a manuscript, is deciding whether to accept, or is writing a referee
report. For reviewing the author's OWN paper before submission, use section 5 of `references/peer-review.md` instead.

Whose paper is it? Referee mode covers only a manuscript the user received as a reviewer, or as a reviewer's helper or
co-reviewer (who needs the editor's agreement first: section 7). If the user asks for a review, critique, summary or
explanation of a paper and has not said whose it is, ask before reading it: their own draft; a published paper or public
preprint; a draft its author gave them for feedback; or a manuscript received as a reviewer. A published paper or public
preprint can be read and critiqued in full, unless the user is reviewing it or handling its review (as an editor or area
chair, for example: section 1 holds for them too, with the venue's policy for their role). So can a draft shared by its
author, once the user confirms that the author is fine with an AI tool reading it (this skill's caution; until then,
only general advice). Referee mode applies however public the paper is (a preprint, or any TMLR submission), and there
neither the reality gate nor the paragraph workflow of SKILL.md applies.

Sources and conventions: the author's notes on the Nature Masterclasses course "Focus on Peer Review". A tag such as
(M3.6) means module 3, lesson 6; "So:" and "this skill's reading" mark the skill's own inferences; [Nature] marks
practice at Nature journals, never a rule for another venue. In replies say "the peer-review course", and leave out the
tags and the rule numbers of section 1. Publisher, COPE and TMLR rules were read on the live pages on 2 Dec 2026, and
they change (Springer Nature changed its AI policy pages more than once in 2026).
Before quoting a policy to a user with a real assignment: with a web tool, re-open the page named in the bullet (send
the address only, nothing about the user or the manuscript) and say where it differs from this summary; nature.com,
link.springer.com and publicationethics.org refuse a plain fetch and need a browser tool. Without a web tool, quote the
summary with its read date and ask the user to confirm it on the live page or in the invitation letter. A policy that
can be neither re-read nor confirmed counts as unknown (rule 2).

## 1. Confidentiality and AI gate (settle this before taking any manuscript content)
A manuscript under review is a confidential document. The reviewer may discuss its content with nobody except the
editor: anything else violates the authors' intellectual property and can hand an unfair advantage to whoever hears
about it (M3.6). Claude is "somebody else" for this purpose unless the journal's policy says otherwise (this skill's
reading: the course says nothing about reviewers using AI tools).

What the policies say (read 2 Dec 2026):

- Springer Nature journals (Nature Portfolio, Springer, BMC). The current framework: manuscript content, review
  reports and other confidential information must not go into unsecured or public AI systems; limited use of
  manuscript content may be acceptable in a secure or institutionally approved tool, depending on its data and privacy
  settings; with a public tool a reviewer may still work from their own notes and generalised descriptions (no
  manuscript text, figures, identifiable content or novel results, conclusions or methods) and ask what to look for,
  not what to conclude; AI must not generate or replace the evaluation, the report or the recommendation; improving
  the clarity, tone and structure of the reviewer's own comments is allowed; any AI use is disclosed in the report,
  and disclosing does not count against the reviewer (nature.com/nature-portfolio/editorial-policies/ai;
  springernature.com/gp/policies/editorial-policies/using-ai-in-peer-review). An older and stricter paragraph is still
  live in the peer-review policy sections of all three imprints, in the Nature Portfolio guide for the Communications
  journals and on Nature's pages for referees: do not upload manuscripts into generative AI tools, and declare any AI
  support in the report (imprint pages: nature.com/nature-portfolio/editorial-policies/peer-review;
  link.springer.com/brands/springer/journal-policies; link.springer.com/brands/bmc/editorial-policies). This skill's
  reading while both texts are live: nothing from the manuscript and no draft of the report goes into an AI tool that
  the editor has not confirmed (the user's own generalised notes: only as rule 2 allows), and any AI help is declared.
- COPE, Ethical guidelines for peer reviewers (version 2, Sept 2017, doi 10.24318/cope.2019.1.9): keep the review
  confidential, use nothing from it for anyone's advantage, involve nobody else without the journal's permission, name
  anyone who helped. It says nothing about AI. A 2026 COPE Forum case (26-02) advises against reviewers uploading
  manuscripts to AI tools, and is explicitly not formal COPE guidance.
- TMLR: a submission that reaches reviewers is already public on OpenReview. Reviewers may use LLMs as aids (the guide's
  examples: finding where a notation is defined, grammar and wording, checking the review against TMLR's criteria), but
  are expected to read the paper, form their own view of it and answer for what their review says
  (jmlr.org/tmlr/reviewer-guide.html, LLM use). Low-quality contributions that look largely LLM-generated, reviews
  included, are examined closely (jmlr.org/tmlr/editorial-policies.html). No TMLR page read on 2 Dec 2026 rules on
  uploading a submission or asks reviewers to declare LLM use. The rest of what a TMLR reviewer needs is in
  `references/tmlr.md`, "For reviewers".
- Any other journal or conference: its own policy decides. Do not assume that an allowance above applies there.
  Guidelines that say nothing about AI count as unknown: look at the invitation letter and the publisher's policy,
  then ask the editor.

Rules for Claude:

1. Before taking any manuscript content, three things must be known: which journal or venue; what its policy on
   reviewers' AI use says (reviewer guidelines, invitation letter, or the editor); whether the submission is public or
   confidential (a public preprint of it, or being on OpenReview, does not by itself make it public). A request that
   needs no manuscript content (whether to accept, a conflict, a deadline, how a report is built, a message to the
   editor) is answered at once under rule 2: tell the user plainly what Claude can and cannot do here, and do not make
   them wait for the three answers. For a venue listed above, state the recorded policy with its read date and ask the
   user to confirm it. Rule 2 applies until rule 3 or rule 4 is shown to apply; for a reviewer's helper or co-reviewer,
   that includes the user's statement that the editor has agreed to their part (section 7).
2. Policy unknown or silent, or it forbids AI tools, or this tool is not one the policy allows: take no manuscript
   content in any form. That covers the title and abstract, text, figures, data, results, unpublished ideas, paraphrases
   and "hypothetical" descriptions of the work (in the course's colleague scenario, discussing the paper hypothetically
   is one of the wrong answers, M3.6), and the rest of the review file: the user's draft report or comments, other
   reviewers' reports, the editor's letters and the authors' response, which a confidential venue treats as confidential
   in their own right. Author names and the manuscript number appear only as placeholders in anything Claude drafts.
   Still allowed: the reviewing method and the report structure in this file; a blank skeleton of the venue's form;
   published background (a method, a statistic, a standard, prior literature) explained the way a textbook would;
   wording help on a sentence that carries nothing from the manuscript or the report; a message to the editor that
   contains no manuscript content.
   The test for "background": Claude answers only a question worded the same for any paper using the method, about a
   procedure the user names in their own question, never one picked to fit pasted or attached content. Give its general
   conditions and failure modes unprompted, so that no description is needed; never say whether the manuscript's
   procedure is valid.
   The ban on paraphrases and generalised descriptions is this skill's choice, stricter than Springer Nature's guidance,
   which lets a reviewer work from their own generalised notes in a public tool. If the user, told this and the limits
   of the venue's policy (Springer Nature: nothing identifiable, and no novel result, conclusion or method), chooses to
   do so for a venue whose policy describes it, Claude may discuss those notes within those limits and rule 5, and
   reminds them to declare it.
   If the user has already pasted or attached content: say so at once; use none of it (no summary, no assessment, no
   reference to what it says, its topic included); do not guess at consequences. Once the answers to rule 1 exclude
   rules 3 and 4, advise telling the editor (for an editor or area chair: whoever the venue names), who decides what
   follows, and offer to draft that short note; suggest deleting the conversation where the product allows (depending
   on the product and its settings, this may shorten how long the text is kept; it never undoes the upload).
3. Policy permits limited use in a secure or approved tool. A personal account is not such a tool by default, and Claude
   cannot judge whether this session qualifies. Tell the user what the venue asks of such a tool; Springer Nature asks
   four questions, which grade the risk and set no pass mark: is it a public tool that may store or reuse inputs (if so,
   no manuscript content); does their institution provide it; can retention be switched off; is it an enterprise or
   local tool. Proceed only when the user states that the venue or their institution has approved this tool for
   confidential manuscripts and, for a Springer Nature journal, that the editor has confirmed it (the older no-upload
   paragraph is still live). Then use the least content the task needs, send none of it to a web search or any other
   outside service, and record in the reply that this rests on the user's statement. In every other case rule 2 applies.
4. Public submission with LLM aids allowed (TMLR; at another venue, only the uses its own policy names): Claude may help
   in the permitted ways, and reads the public paper only when such an aid needs it (ask the user for the PDF). Checking
   a draft review against the venue's criteria means checking that each criterion is answered and argued, never whether
   the answer is right.
5. Under every rule the evaluation is the user's. Claude never writes the review or any passage of it (its summary
   included), judges the paper (its strengths, weaknesses or novelty, which concerns are major or resolved), forms the
   verdict, answers the venue's criteria, recommends accept or reject, or rewrites a sentence whose content is the
   verdict (the overall view or the recommendation). If asked to, decline that part, say why, and offer what the rule
   in force allows: under rule 2 the items listed there; under rules 3 and 4 also checks of the user's own draft
   (structure, every comment located and specific, major and minor kept apart as the user marked them, tone,
   consistency with the venue's form) and wording help on it that keeps what each sentence claims and how strongly.
   A summary of the paper or of any part of it, whatever the user says it is for, counts as a passage of the review.
6. Remind the user to state the AI help, and what kind it was, in the report or in the comments to the editor (Springer
   Nature asks for it in the report), unless the venue's policy makes that unnecessary.
7. Keep replies short. When the user is short of time, lead with the options that go through the editor (more time,
   stepping down, a co-reviewer with the editor's agreement) and teach the method only on request.

## 2. The invitation: accept, decline, or ask the editor
Three questions (M1.7): Am I qualified? Do I have the time, including later versions of the paper, background reading,
conferences and leave? Do I have a conflict of interest?

| Situation | Course answer (M1.7) |
|---|---|
| The review would clash with an existing deadline | Decline |
| Recent collaboration with the authors | Decline |
| Used to work in the same lab as an author | Decline |
| Accepted, then realised the expertise is missing | Decline |
| Would like a lab colleague to help | Flag to the editor |
| Not fully confident in the subject | Flag to the editor |
| The subject is very close to the reviewer's current work | Flag to the editor |
| Experienced in the subject | Accept |

This skill's reading of the table: declining after acceptance means withdrawing and telling the editor; when flagging
limited confidence, say which parts can be covered; a helper needs the editor's agreement first (section 7). When
several rows apply, the strictest decides and every tie is disclosed. A former supervisor or trainee, at any degree
level, is treated like the course's example of a PhD supervisor: decline; where the journal's policy sets a time
limit on such ties, disclose the tie instead and let the editor decide. If the editor knows the tie and still wants
the review, the decision is the editor's (M1.7); a reviewer who feels biased can still decline.

- Decline when there is no time, no expertise, or a clear conflict (the course's example: a paper by one's PhD
  supervisor). When declining for lack of expertise, suggest another qualified researcher if possible. With expertise
  for only part of the paper, accept tentatively and tell the editor which parts. When unsure, ask the editor, who
  helps decide (M1.7, M1.10).
- The course text is not uniform on relationships (M1.7): one passage says to report any relationship that may sway the
  judgement and let the editor decide, the answer key says to decline for recent collaborators and former lab-mates.
  Use: clear tie, decline; unclear, ask (M3.2).
- Typical conflicts (M1.7, M3.2, M3.3): colleague or former colleague, same institution, joint papers or grant
  applications, supervisor or trainee, work (the reviewer's or their partner's) that directly competes, a financial
  effect either way, and ties the editor cannot see, such as an author about to join the reviewer's institute. Disclose
  them at the invitation: [Nature] one editor recalls a conflict that surfaced late, so that the reviewer had to be
  withdrawn, which cancelled out much of the work already done (M3.2).
- Accepting means accepting the journal's policies (confidentiality among them), the deadline, and further rounds until
  the paper is accepted or rejected (M1.5). A late review can harm the authors, for example by letting others publish
  first (M1.5). If the deadline slips, tell the editor at once (M3.1).
- Reviewing does not raise the chance of the reviewer's own papers being accepted there (M1.10). One reviewer's personal
  habit, not a rule: three reviews for every paper submitted (M1.8).

## 3. Before starting (M2.2, M4.3)
- Read the reviewer guidelines, the review form and the editor's letter. What is to be judged: technical soundness
  only, or novelty and interest too? Is a recommendation wanted? Is there a form with ratings, or a narrative report?
- Know the review model: whether the report will be published, whether it is signed, and what may be done with it
  afterwards. Take any concern to the editor (M2.2); where reports are published, accept only if comfortable with that
  (M4.1). Signed or anonymous, the content and tone should be the same (M2.2, M3.2).
- Look for a specific request from the editor: one method or one conclusion to examine, or replacing an earlier
  reviewer, in which case start from that reviewer's comments and check whether they were addressed (M4.3).
- Check that everything needed is there: methods in full, data, code, supplementary files. Ask the editor for what is
  missing. Without it, a reviewer is entitled not to review (M2.2, M2.13).
- Published reports are good models (M2.2, M2.15). For a TMLR review under rule 4, Claude can run
  `python scripts/sample_reviews.py --title <topic word> --claims no -n 5` to see how real reviews argue a "No" (the
  other filters are listed by `--help`). Describe the patterns in your own words, paste no excerpt into a reply or a
  report, and say which copy of the database was used (the first line of the output names it).

## 4. Reading and judging
Use the reading sequence in section 2 of `references/peer-review.md` and the "Reviewer checks" in
`references/checklists.md`; both are written for authors, so skip their "So:" lines and the block "So, for the author".
For a TMLR review, read the "For reviewers" bullet of `references/tmlr.md` and the bullets it names. The sequence, the
checks and the rules specific to the reviewer's side are advice for the user's own judgement, not tasks for Claude:

- Judge the study that was done, not the one the reviewer would have done; personal preference is not a criticism
  (M2.7, M2.15). If the design is flawed, say which design would be appropriate and why (M2.7).
- Whether the result is surprising or not, what matters most is that the claims fit the data (M2.8). Conventional review
  favours positive findings (M4.2). So: a sound study with a null or negative result is not a weaker paper.
- Ask for more work only when the conclusions need it, and only what is necessary. An idea that would widen the scope
  goes in as an optional suggestion, worded as something the authors may take up if they wish (M2.7, M3.2).
- Say so when part of the method is not understood, or lies outside the reviewer's expertise (M2.7, M3.2).
- A reviewer is not expected to verify authenticity or to run plagiarism checks. Results or figures that look
  manipulated, text that looks copied, or strong overlap with another submission go to the editor promptly, with the
  specifics, such as the citation of the suspected source (M2.8, M2.13, M3.4).
- [Nature] Nor does a reviewer vet a paper for reproducibility as such. The reviewer's part is to see that it meets
  the journal's and the field's standards and that the description would let others verify or extend the findings
  (M4.4).
- Check for bias from the authors' country, institution, gender or reputation, in either direction (M3.5). In
  double-blind review, do not try to work out who the authors are (M3.3).

## 5. The report
Follow the journal's structure when it has one. Otherwise (M2.10):

1. Summary, one or two paragraphs: the study's aims, the key findings and how they advance the field, whether the work
   is technically rigorous. Finalise it last (M2.3, M2.12). It also shows the authors and the editor how the paper was
   read, and who the reviewer thinks would be interested in it (M2.12).
2. Major comments: the concerns from the detailed content pass (categories in section 3 of
   `references/peer-review.md`).
3. Minor comments: the smaller points.
4. Conclusion: the overall view and, only if the journal asks for it, a view on suitability for publication.

Rules for every comment:

- Tie it to a place (page and line; number the lines yourself if the manuscript has none) and make it specific enough to
  act on (M2.3, M2.10). At TMLR cite sections, equations, figures and tables: its style prints no line numbers
  (`references/tmlr.md`, "Line numbers").
- Pair criticism with a way forward: criticism alone makes it harder for authors and editor to see what to do next
  (M2.9).
- Name strengths as well as weaknesses, which also marks what should be kept (M2.9).
- Support statements with references where relevant, for example a claim that the work is not new (M2.15). Claude may
  name standard sources as places to look, marked as from memory and to be verified; it never supplies an unverified
  reference for the report.
- Spelling and grammar: always flag passages that cannot be understood. Typos and wording may go in the minor
  comments, but should not distract from the content; reviewers are not usually expected to copy-edit (M2.3, M2.10,
  M2.14).

Tone (M2.9): academic wording; where it helps, write about the paper and not the authors ("the paper draws conclusions
that are not supported"); fair and balanced; no ridicule or aggression; no sarcasm or colloquialisms, open to misreading
above all by authors whose first language is not English. The course's three examples of problematic feedback are a
dismissive aside in non-academic language, a sweeping criticism with no detail about which parts are meant, and a
sarcastic idiom. An overly inflammatory report may not be usable at all, because it can suggest an undeclared conflict.
Recommendations: give one only where the venue asks. [Nature] The course's Nature editors say they do not ask referees
whether the paper should appear in the journal: they want to know what is interesting and how sound it is, and decide
themselves (M1.8, M4.3). Nature's page for referees says a recommended course of action is welcome but optional, and
that laying out the case for and against publishing often helps the editors as much as a recommendation does
(nature.com/nature/for-referees/policies-and-processes). Not every Nature Portfolio title works this way: the guide
for the Communications journals does ask whether the paper merits publication there, so check the form of the journal
in hand. COPE: any recommendation should be consistent with the comments.
[Nature] Nature's "How to Write a Report" page (nature.com/nature/for-referees/how-to-write-a-report) asks for: key
results; validity; originality and significance; data and methodology; statistics and uncertainties; conclusions;
suggested improvements; references; clarity and context; and a note of anything outside the reviewer's expertise. The
Nature Portfolio peer-review policy page carries the same nine headings plus a tenth, on inflammatory material.
For TMLR's form, and when its recommendation is given, see `references/tmlr.md`, "Review form".

## 6. Comments to the editor (M2.14)
- Optional. Never write there anything that contradicts the comments to the authors: an editor finds it very hard to
  explain a rejection when the visible reports are friendly and the criticism sits in the confidential box (M2.14).
  So: all substantive criticism goes to the authors, which is also what Nature's "How to Write a Report" page asks.
- Use the box for: a tie already raised with the editor (section 7); the names of anyone who helped (M2.14);
  [Nature] the parts of the paper that could not be assessed, which a Nature Communications editor asks to have listed
  there so that someone else can be found for them (M3.2). The course text puts a method that is not understood in the
  report itself (M2.7).
- TMLR has no such box in the review form; for its private thread with the other reviewers and the Action Editor, and
  the later recommendation, see `references/tmlr.md`, "For reviewers" and "Who sees what, when".

## 7. Ethics: situations and the course's answers
Grade the tie (M3.3): with a significant conflict, stop and ask the editor whether and how to continue; with a slight
one (the reviewer knows an author), add a note to the review saying how; otherwise continue. The course also says to
stop for any conflict found after starting (M2.13), or to raise a doubtful one in the comments to the editor (M2.14);
this skill's reading: if unsure how serious a tie is, stop and ask. Double-blind review should rule out conflicts of
name and affiliation, but a manuscript can reveal its authors, and conflicts from the work itself can remain (M3.3).

| Situation | Course answer |
|---|---|
| Holding back a review of a competing paper until one's own paper is accepted | Unacceptable: never use the reviewer's position for personal advantage (M3.1) |
| Mentioning the paper to a colleague, even one in an unrelated field | Unacceptable: nothing justifies breaking confidentiality (M3.1) |
| Asked to choose between two papers, recommending one after only skimming the other | Unacceptable: tell the editor early when the deadline is a problem (M3.1) |
| Double-blind paper; the reviewer suspects an author they have long been in conflict with | Stop and contact the editor (M3.3) |
| The paper's method refutes one the reviewer devised, and the reviewer feels biased against it | Stop and contact the editor (M3.3) |
| Already reviewed the same paper critically for another journal, and feels biased | Stop and contact the editor (M3.3) |
| An author also wrote the last paper the reviewer recommended against | Continue (M3.3) |
| Saw the work presented at a conference and was not convinced | Add a note to the review (M3.3) |
| A possible conflict surfaces after the review has started | Stop and contact the editor at once (M2.13) |
| Results overlap strongly with an unpublished paper from the same group, reviewed for another journal | Flag to the editor at once: possible duplicate publication (M2.13) |
| The data needed to judge the paper were not provided | Contact the editor; do not review without them (M2.13) |
| Short of time; a trusted student or postdoc could help | Ask the editor first; if agreed, name the helper, oversee the report, bind the helper to confidentiality (M2.13) |
| A colleague is an expert on the method used | Contact the editor before showing her anything; the editor may have had a reason not to ask her (M3.6) |

- The wrong options in the course's colleague scenario are worth remembering: discussing the paper "hypothetically",
  sharing it with a reminder about confidentiality, or asking the corresponding author (M3.6).
- Involving anyone else: the course asks for the editor's permission first in three places (M2.13, M3.2, M3.6) and
  only for the editor to be told in three (the M3.6 quiz, M1.9, M2.14). Use the stricter reading: the editor's agreement
  first, the helper bound by the same confidentiality, and the helper's name given to the journal with the report. The
  course puts the name on the report (M2.13, M3.6) or in the comments to the editor (M2.14): follow the journal's
  form; this skill's reading: in anonymous review keep names out of the text the authors see. COPE requires the
  journal's permission and the names; Nature Portfolio requires consulting the editor, keeping confidentiality and
  supplying the names with the final report; Nature's own page for referees allows laboratory colleagues if they are
  identified to the editors.
- Handle the files with care: do not leave printouts at the printer, and check who else can open files on a shared
  computer (M3.6). The same care applies to cloud folders (this skill's addition). Use nothing learned from the paper
  for one's own advantage or to anyone's detriment (M3.2).
- After publication, do not publish the report if the journal's confidentiality policy forbids it (M3.6). Check with
  the editor what may be recorded on a reviewer-recognition profile (M1.9).

## 8. Special cases
- Later rounds: the reviewers assess the revised manuscript and the authors' letter (step 10 of the infographic in
  section 1 of `references/peer-review.md`), that is, how the authors took up the feedback (M1.5). So: the user's report
  says plainly, point by point, which concerns are resolved and which remain; in the infographic the editor accepts in
  principle once none remain (step 11). Answer as promptly as for the first version (M1.5).
- Registered reports, dataset papers and review articles: the criteria reviewers are given are in section 8 of
  `references/peer-review.md`. For a dataset paper, do not judge whether the data advance the field; at stage 2 of a
  registered report, ask for no new experiments and raise no objection to how the results came out (M4.2, M4.5).

## 9. Being invited, and credit (M1.9, M1.10)
- Be findable: an ORCID identifier kept current, up-to-date institutional and personal pages listing skills and papers.
- Tell senior colleagues, especially the PI, that reviewing is of interest. Co-reviewing with a PI is good training,
  provided the editor has agreed beforehand (this skill's reading in section 7; M1.9 asks only that the editor be told)
  and the co-reviewer is named. Introduce yourself to editors; join a society in the field.
- Web of Science Researcher Profile records reviews (M1.9); it replaced Publons in Aug 2022 (Clarivate help centre,
  read 2 Dec 2026). [Nature] Nature journals do not pass reports to such sites automatically and ask reviewers to
  check with the editor before posting (nature.com/nature/for-referees/reviewer-recognition).
- TMLR: how reviewers join, and the yearly review load, are in `references/tmlr.md`, "For reviewers".

## 10. Report skeleton (when the venue gives no form)
    Summary (1-2 paragraphs): aims; main findings and what they add; rigour; who would be interested.
    Major comments (numbered): place; what the paper claims there; the problem; what would resolve it.
    Minor comments (numbered): place; suggestion.
    Conclusion: overall view; a recommendation only if the venue asks for one.
    To the editor (optional, never contradicting the above): possible conflict; helpers' names; parts not assessed.
    AI-use statement (unless the venue's policy makes it unnecessary).
