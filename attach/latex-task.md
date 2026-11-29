TASK: convert the attached paper into a complete, COMPILABLE LaTeX project and compile it in your sandbox to PDF.

Attached files:
- paper-text.txt  — the full text of the paper, in plain text. This is the authoritative content. Every number, every sentence must survive the conversion; do not reword, do not shorten, do not add anything.
- fig1_resolution.png ... fig11_3d_orthogonal.png — the 11 figures. See figmap.txt for which figure number maps to which file and how many panels each has.
- figmap.txt — the figure-number to filename map.
- task-zh.tex — the Chinese pledge page, verbatim source text (this is text to typeset, NOT LaTeX code; the filename is misleading). Keep every line and every placeholder exactly, including the blank `__________` after 是否愿意参加 2026年美国赛.
- control-sheet.txt — the Control Sheet page content.

REQUIREMENTS

1. Engine: XeLaTeX. Chinese pages with xeCJK. You may pick any CJK font available in your sandbox; if none is available, put the Chinese pages in a separate file `front-zh.tex` and tell me, and compile the English body only.
2. Page order: (p1) Chinese pledge page; (p2) Control Sheet; (p3) "2027 Mathematical Contest in Modeling (MCM) Summary Sheet" heading + paper title + the one-page Summary; (p4) Contents (auto-generated, with page numbers); (p5 onwards) numbered body; then References; AI Use Report; Appendix A.
3. Body must occupy exactly 25 pages (p5 through p29) and the total should be about 33 pages. Use A4, 10.5 pt, margins 2.5 cm left/right, 2.2/2.0 cm top/bottom (that is the geometry the current text was laid out for). Adjust \linespread slightly if needed to land on 25 body pages, but do not delete content.
4. Tables: 18 numbered tables plus A1, A2, A3 in the text (they appear as "[TABLE] Table N. ..." blocks with pipe-separated rows). Typeset them with booktabs + longtable or tabularx. Requirements: header repeats across page breaks, no row splits across pages, never squeeze text into a 5-6 pt cell (use \small or \footnotesize and let the table run to a full page width), and cell text must be vertically centred with rules exactly on row boundaries (no rule crossing a data line).
5. Figures: use \includegraphics on the attached PNGs, width=\linewidth or slightly less. Captions exactly as in the text. Do NOT let a colourbar overlap the image. For figures with multiple panels keep the (a)(b)(c) labels legible; Figure 3 and Figure 4 need explicit (a)(b)(c) panel letters if the bitmap lacks them; Figure 9 must use one common colour scale across its six panels.
6. Mathematics: convert every inline/display formula to real LaTeX math mode. In the plain text, formulas appear with a small LaTeX-like syntax ($...$, \alpha, \tau, \Gamma, \frac{}{}, \sqrt{}, ^{}, _{}), which you must translate properly. A literal command like \cos or \alpha must NEVER appear as printed text.
7. Tables and figures must keep their existing numbers and the body text's cross-references must still resolve to the right object. Do not renumber anything.
8. No missing characters, no overfull hbox larger than 5 pt, all fonts embedded.

DELIVERABLES — all of these:
(a) the complete .tex source (main file plus any included files), in your reply as a single code block per file, or as files in the sandbox;
(b) the compiled PDF — you must actually compile it, not just write source;
(c) a list of which figure file went to which figure number.

If compilation fails on something you cannot fix in two attempts, stop and report the exact LaTeX error, and deliver the .tex source anyway so it can be compiled elsewhere. Report the page count you obtained.
