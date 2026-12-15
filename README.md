# research-paper-writing

The text-only edition (main branch) is live in the Claude plugin directory: [Research Paper Writing](https://claude.ai/plugins/id/c039fc5a-11da-461d-b296-acdf92d3610b%40anthropic-plugin-directory)

A Claude skill for writing research papers one paragraph at a time. For each paragraph it explains what the paragraph is for, drafts the LaTeX, links each claim and number to its source, and checks that you can explain and defend the text yourself.

## What it does

- Drafts and revises any part of a paper: abstract, introduction, related work, method, results, discussion, limitations, captions and appendix.
- Applies the rules for TMLR (OpenReview) and arXiv LaTeX by default.
- Checks your paper the way a referee would and writes a mock referee report.
- Drafts replies to reviewers and helps you resubmit after a desk rejection.
- Guides you when you referee someone else's manuscript.

## How to use it

Install the plugin, then work on your paper as usual. The skill starts when you draft or edit paper text, mention TMLR, arXiv or OpenReview, or ask to "go para by para".

## Setup

This is the full version, on the `full` branch. It includes a TMLR review database (`skills/research-paper-writing/assets/tmlr_reviews_full.db`) and Python scripts that query it. The `main` branch holds the text-only edition listed in the plugin directory.

Writing and review need no setup. Reference notes are in `skills/research-paper-writing/references/`.
