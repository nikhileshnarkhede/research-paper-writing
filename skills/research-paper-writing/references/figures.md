# Figures and diagrams: plan, make, check

Read this before making or changing any figure: a results plot, a method or pipeline diagram, or a teaser figure.
A figure is evidence, so it follows the same rules as a paragraph: every number traceable to a result file, every box
traceable to the method text, and the author able to explain and defend every mark on it.

## 1. Rules (non-negotiable)

1. **One figure, one claim.** Each figure supports one claim stated in the text. If no sentence in the paper needs it,
   it does not go in the main text.
2. **No retyped numbers.** Plot data is read by code straight from the result file. Never copy numbers from a table,
   from chat or from memory into plotting code, and never ask a model to list the data points in a description first.
   Every number on a figure appears with the same value and rounding in the text and tables.
3. **Diagrams are drawn as code the author can read** (TikZ, or an editable SVG exported to PDF), never painted by an
   image-generation model. Every box, arrow and label maps to a named step in the method section. A painted diagram
   cannot be traced, edited or defended, and its labels can come out garbled.
4. **Vector output.** Plots and diagrams are PDF (or TikZ compiled inside the paper). Raster (PNG or JPG) only for
   photographs, screenshots or images that are themselves data.
5. **The author approves the plan before anything is drawn, and the result before it goes into the `.tex`.**
6. **AI use.** If any part of a figure was produced by an AI tool beyond writing plotting or TikZ code from the
   author's data and method, the venue's AI-use rules apply (TMLR: the first-page footnote; see `references/tmlr.md`,
   "AI use by authors"). Prefer not to need it.

## 2. Figure plan (once per paper, before drawing)

Make a short table with one row per figure and get the author's approval:

| id | type | claim it supports | source | first referenced in | main text or appendix |
|---|---|---|---|---|---|
| `fig:pipeline` | diagram | what the method does, step by step | Section 3 text | Section 1, last paragraph | main |
| `fig:main-results` | plot | the headline comparison | result file name | Section 5.1 | main |

- Type is **plot** (numbers from a result file), **diagram** (structure from the method text), or **table** (when exact
  values matter more than the pattern; then use a table, not a figure).
- Most empirical papers need a pipeline or method diagram (page 1 or 2) and one plot per headline claim. Ablations,
  sensitivity and per-dataset breakdowns usually go to the appendix, with the main text naming the exact item.
- Order the figures in the order the text first references them.

## 3. Plots (data figures)

**Code.** Write one small Python file per figure (for example `figures/code/fig_main_results.py`) that:

- opens the result file named in the plan and selects the values by column or key, never by retyped literals;
- computes nothing new that the paper does not report (if it aggregates, the same aggregate appears in the text);
- draws error bars or bands from the intervals in the result file (bootstrap CIs, seed spread), and says in the caption
  what they are and over how many runs;
- is deterministic (fixed seed for any jitter; no random sampling of what to show);
- saves a PDF next to the paper and prints the values it plotted, so they can be compared with the text.

**Settings that avoid common problems** (matplotlib):

- `matplotlib.rcParams["pdf.fonttype"] = 42` and `["ps.fonttype"] = 42`, so fonts are embedded as TrueType, not Type 3,
  which some venues and arXiv checks reject.
- Size the figure for the column it will print in (TMLR is single column, about 6.5 in wide), then include it at
  `width=\linewidth` so fonts are not scaled. Text on the figure should print at 8 pt or larger.
- A colour-blind-safe palette, plus a second cue (marker or line style) so the plot also reads in greyscale.
- Axis labels with units; the sample size or number of runs on the figure or in the caption.
- Start a bar axis at zero; if a line axis does not start at zero, make that visible.
- Same method names, colours and order in every figure of the paper.
- `savefig(..., bbox_inches="tight", metadata={"Creator": None, "Producer": None})` so no tool or user names leak
  into the PDF (check anonymity anyway, `SKILL.md`, Anonymity).

**In the `.tex`:**

```latex
% Source: results/main_results.csv via figures/code/fig_main_results.py
\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{figures/fig_main_results.pdf}
  \caption{<What is plotted, on what data, over how many runs; what the bars or bands are. One sentence on what to
  notice, stated no stronger than the numbers allow.>}
  \label{fig:main-results}
\end{figure}
```

## 4. Diagrams (method, pipeline, teaser)

**First a diagram spec, in words** (approved by the author before drawing):

- Components: each box with its label, and the sentence or section of the method it comes from.
- Connections: each arrow, what flows along it (data, scores, a decision), and its source in the text.
- Grouping: which boxes form a stage; what is inputs, what is the method, what is output.
- What is left out on purpose, so the simplification is honest.

A box with no source in the method text is either missing from the text or should not be in the figure; fix one or
the other.

**Then the drawing**, in TikZ by default:

- Keep it in its own file (`figures/fig_pipeline.tex`) and `\input` it, or build it with the `standalone` class
  into a PDF, which also keeps arXiv builds simple.
- Use named nodes and relative positioning (`positioning` library, `right=of a`), one style per kind of element (input,
  process, output, decision), and at most three or four colours with a meaning the caption or the text explains.
- Labels use the paper's own terms and notation, exactly as defined in the text.
- Left to right or top to bottom; no crossing arrows if a different layout avoids them.

Example skeleton:

```latex
% Source: Section 3 (method). Spec approved: <date>
\begin{tikzpicture}[
    node distance=6mm and 10mm,
    box/.style={draw, rounded corners, align=center, minimum height=8mm, font=\small},
    io/.style={box, fill=gray!10},
    proc/.style={box, fill=blue!8},
    arr/.style={-Latex, thick}]
  \node[io]   (in)    {Input\\data};
  \node[proc, right=of in]    (s1) {Step 1\\(Sec.~3.1)};
  \node[proc, right=of s1]    (s2) {Step 2\\(Sec.~3.2)};
  \node[io,   right=of s2]    (out) {Output};
  \draw[arr] (in) -- (s1);
  \draw[arr] (s1) -- node[above, font=\scriptsize] {scores} (s2);
  \draw[arr] (s2) -- (out);
\end{tikzpicture}
```

Needs `\usepackage{tikz}` and `\usetikzlibrary{positioning, arrows.meta}` in the preamble.

## 5. Check pass (after every render; at most three rounds)

Render the figure, look at the image itself (not the code), and check:

- **Fidelity.** Plot: the values printed by the plotting code match the result file and the text, at the same
  rounding. Diagram: every box and arrow is in the approved spec, and nothing in the spec is missing.
- **Legibility.** All text readable at print size; nothing clipped, overlapping or hidden behind a legend.
- **Stand-alone.** The figure plus its caption can be understood without the text: axes, units, what error bars are,
  what the colours mean, the sample size.
- **Honesty.** The axis range, the selection of runs or examples and the visual emphasis do not make a difference look
  larger than the numbers say. If only some runs or examples are shown, the caption says how they were chosen.
- **Consistency.** Names, notation, colours and method order match the rest of the paper.
- **The sentence that cites the figure** says exactly what the figure shows, no more.

Fix and render again. If the same problem survives three rounds, stop and tell the author what is wrong; do not keep
patching.

## 6. Delivery format for a figure

Use the paragraph delivery format from `SKILL.md`, adapted:

1. **Job and position**: the claim the figure supports and the sentence that first cites it.
2. **In plain words**: what the figure shows, with one everyday analogy.
3. **Why this figure**: why this form (plot, diagram or table) and these choices (axes, grouping, what is left out);
   the interview answer.
4. **Draft**: the plotting code or TikZ, the `figure` environment with caption and `% Source:` line, and the rendered
   image.
5. **Evidence map and reviewer questions**: for a plot, each plotted series and its column in the result file; for a
   diagram, each box and its method section. Then likely reviewer questions (for example "why this axis range?",
   "how were these examples chosen?", "what are the error bars?") with honest answers.
6. **Placement check**: placed with `[t]` after the paragraph that first references it; main text or appendix.
7. **Check your understanding**: one question the author should answer about the figure in their own words.

## 7. Before submission

- Every figure in the plan is cited in the text, in order, and every `\ref{fig:...}` resolves.
- Each figure's code or TikZ file is kept with the paper and rebuilds the same figure from the result files.
- Fonts embedded (no Type 3), PDF metadata free of names, no figure files with identifying names or paths.
- The first-impression pass (`references/checklists.md`) includes the figures: a reviewer looks at them early.
