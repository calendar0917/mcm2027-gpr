"""Two-pass build: paginate the PDF, fill the table of contents, then emit PDF + DOCX."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import build_pdf, build_paper, content

TMP = 'paper/_pass1.pdf'


def main():
    n1, heads = build_pdf.render(content.DOC, TMP)
    toc = [[lvl, t, pg] for lvl, t, pg in heads if t not in ('Summary', 'Contents')]
    n2, heads2 = build_pdf.render(content.DOC, 'paper/MCM2027_A.pdf', toc_pages=toc)
    shift = [(a[1], a[2], b[2]) for a, b in zip(heads, heads2) if a[2] != b[2]]
    print('pages pass1/pass2:', n1, n2, 'shifted headings:', shift)
    body_start = [h for h in heads2 if h[1].startswith('1. Introduction')][0][2]
    refs = [h for h in heads2 if h[1] == 'References'][0][2]
    print('body pages: %d..%d = %d' % (body_start, refs - 1, refs - body_start))
    json.dump(toc, open('paper/toc.json', 'w'))
    build_paper.build(content.DOC, 'paper/MCM2027_A.docx',
                      toc_pages=[(l, t, p) for l, t, p in toc])


main()
