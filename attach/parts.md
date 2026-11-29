paper-text.txt is too large for the attachment channel, so the identical content is uploaded as four files: paper-part1.txt, paper-part2.txt, paper-part3.txt, paper-part4.txt. Concatenated in order 1-2-3-4 they are byte-identical to paper-text.txt (91239 characters total) and are the authoritative text.

All eleven figures and the aux files are already in this conversation from my previous message.

Now produce the complete paper:
1. Typeset the concatenation of part1..part4 VERBATIM - every sentence, number, table row and caption. Nothing paraphrased, nothing dropped.
2. Structure: pledge; Control Sheet; Summary Sheet heading + title + one-page Summary; auto Contents with page numbers; numbered body exactly 25 pages (p5-p29); References; AI Use Report; Appendix A. Total about 33 pages. A4, 10.5 pt, 25 mm side margins.
3. Tables: 18 numbered + A1-A3, booktabs + longtable, repeating headers, no split rows, minimum \footnotesize, vertically centred cells, rules on exact row boundaries.
4. Figures: \includegraphics at \linewidth, captions as written, no colourbar over the image, panel letters on Figures 3 and 4, one common colour scale on Figure 9.
5. Real math mode; no literal \cos or \alpha in the output.
6. Keep all object numbers and cross-references.
7. Report: overfull hbox > 5 pt, missing characters, fonts embedded, body page count.

Deliver the complete .tex project, an actually compiled PDF of the whole paper, and the page count.
