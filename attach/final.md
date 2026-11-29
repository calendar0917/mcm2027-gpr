Convert the attached paper into a complete compilable XeLaTeX project and COMPILE IT to PDF in your sandbox.

Attached: paper-text.txt (the authoritative full text, 91239 characters - if this file did not arrive, tell me immediately and stop), figmap.txt, task-zh.tex (Chinese pledge page source text; its first line starting with % is a comment, do not typeset it), control-sheet.txt, and eleven figure PNGs mapped by figmap.txt.

Typeset the whole paper VERBATIM: every sentence, every number, every table row, every caption. Do not paraphrase, summarise or drop anything.

Structure: (p1) Chinese pledge; (p2) Control Sheet; (p3) "2027 Mathematical Contest in Modeling (MCM) Summary Sheet" + paper title + the one-page Summary; (p4) auto Contents with page numbers; (p5-p29) numbered body, exactly 25 pages; then References; AI Use Report; Appendix A. Total about 33 pages. A4, 10.5 pt, margins 25 mm left/right.

Tables: 18 numbered tables plus A1, A2, A3, built with booktabs + longtable - repeating header across page breaks, no row split across pages, cell text never below \footnotesize (never 5-6 pt), vertically centred cells, rules on exact row boundaries so no rule crosses a line of text.

Figures: \includegraphics at \linewidth, captions exactly as written, no colourbar overlapping the image, panel letters visible on Figures 3 and 4, one common colour scale on Figure 9.

Math: real LaTeX math mode everywhere. The plain text uses a light syntax ($...$, \alpha, \tau, \Gamma, \frac{}{}, \sqrt{}, ^{}, _{}); translate properly. A literal \cos or \alpha must never appear in the printed output. Keep all object numbers and cross-references unchanged.

Report and achieve: 0 overfull hbox > 5 pt, 0 missing characters, all fonts embedded, body exactly 25 pages.

Deliver: the complete .tex project, an actually compiled PDF of the WHOLE paper, and the page count.
