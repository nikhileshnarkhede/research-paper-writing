# research-paper-writing

The text-only edition (main branch) is live in the Claude plugin directory: [Research Paper Writing](https://claude.ai/plugins/id/c039fc5a-11da-461d-b296-acdf92d3610b%40anthropic-plugin-directory)

A Claude skill for writing research papers one paragraph at a time. For each paragraph it explains what the paragraph is for, drafts the LaTeX, links each claim and number to its source, and checks that you can explain and defend the text yourself.

## What it does

- Drafts and revises any part of a paper: abstract, introduction, related work, method, results, discussion, limitations, captions and appendix.
- Plans, makes and checks figures: plots drawn straight from your result files (no retyped numbers) and method or pipeline diagrams in TikZ, each traced to its source and approved by you.
- Applies the rules for TMLR (OpenReview) and arXiv LaTeX by default. Give it your venue's template and author guidelines and it builds a venue profile and follows it; profiles for NeurIPS, ICML, ICLR, ACL (ARR), CVPR, AAAI and JMLR are included, each to be re-checked against the venue's current pages.
- Checks your paper the way a referee would and writes a mock referee report.
- Drafts replies to reviewers and helps you resubmit after a desk rejection.
- Guides you when you referee someone else's manuscript.

## How to use it

Install the plugin, then work on your paper as usual. The skill starts when you draft or edit paper text, mention TMLR, arXiv or OpenReview, or ask to "go para by para".

## Changes

- 1.1.0: figures and diagrams (`references/figures.md`); any venue's template and common venue profiles (`references/venues.md`); review databases for ICLR, NeurIPS and ICML 2026 (1,000-paper samples, scores and outcomes only) with `scripts/venue_reviews.py`, and `scripts/build_venue_review_db.py` to rebuild them with your own OpenReview account.

## Setup

This is the full version, on the `full` branch. It includes review databases (TMLR, plus 1,000-paper samples of ICLR, NeurIPS and ICML 2026 in `skills/research-paper-writing/assets/`) and Python scripts that query them. ICLR publishes every review, so its outcome shares are base rates; NeurIPS and ICML publish reviews of accepted papers only (plus opt-in rejected ones), so those databases give no acceptance rates. The ICLR, NeurIPS and ICML samples hold scores and outcomes only, no review text (its reuse licence is unclear); build a full local copy with `scripts/build_venue_review_db.py` and your own OpenReview account to read review text. The `main` branch holds the text-only edition listed in the plugin directory.

Writing and review need no setup. Reference notes are in `skills/research-paper-writing/references/`.
