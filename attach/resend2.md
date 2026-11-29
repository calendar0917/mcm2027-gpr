paper-text.txt was rejected by the uploader because of its size. I have split the identical content into four parts, attached to this message as paper-part1.txt through paper-part4.txt. Concatenated in order 1,2,3,4 they reproduce paper-text.txt byte for byte (91239 characters total). Treat their concatenation as the authoritative full text.

You already have: all eleven figures, figmap.txt, task-zh.tex, control-sheet.txt, and you already built a working XeLaTeX preamble with xeCJK + Noto Serif CJK SC that compiles the Chinese pages.

Now do the FULL job:

1. Read paper-part1..4 and typeset the entire paper from them, verbatim: every sentence, every number, every table row, every caption. Do not paraphrase, do not summarise, do not drop a sentence.
2. Structure: pledge page; Control Sheet; "2027 Mathematical Contest in Modeling (MCM) Summary Sheet" heading + title + the one-page Summary; auto-generated Contents with page numbers; numbered body; References; AI Use Report; Appendix A. The body (from "1. Introduction" through the end of "15. Conclusion / Strengths and weaknesses") must occupy exactly 25 pages, pages 5 through 29, total about 33.
3. All 18 numbered tables plus A1, A2, A3, built with booktabs + longtable: repeating headers across page breaks, no row split across pages, never squeeze cell text below \footnotesize, cell text vertically centred, and rules on exact row boundaries so no rule crosses a line of text.
4. All eleven figures with \includegraphics, captions exactly as in the text, no colourbar overlapping the image, panel letters visible on Figures 3, 4 and a single common colour scale on Figure 9.
5. Every formula in real math mode. The plain text uses a lightweight syntax ($...$ with \alpha, \tau, \Gamma, \frac{}{}, \sqrt{}, ^{}, _{}); translate properly. A literal command such as \cos or \alpha must never be printed.
6. Keep the existing object numbers and cross-references. Do not renumber.
7. Requirements to verify and report: 0 overfull hbox > 5pt, 0 missing characters, all fonts embedded, body exactly 25 pages.

Deliver: (a) the complete .tex project as code blocks, (b) an actual compiled PDF of the WHOLE paper, (c) the page count you achieved. If a whole-document compile fails twice on something you cannot fix, deliver the .tex and say exactly what failed.
