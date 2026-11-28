"""Pass 1+2: paginate and write the PDF + a TOC map for the DOCX build."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import build_pdf, content

TMP = 'paper/_pass1.pdf'


def main():
    n1, heads = build_pdf.render(content.DOC, TMP)
    toc = [[lvl, t, pg] for lvl, t, pg in heads if t not in ('Summary', 'Contents')]
    n2, heads2 = build_pdf.render(content.DOC, 'paper/MCM2027_A.pdf', toc_pages=toc)
    shift = [(a[1], a[2], b[2]) for a, b in zip(heads, heads2) if a[2] != b[2]]
    print('pages pass1/pass2:', n1, n2, 'shifted:', shift)
    b0 = [h for h in heads2 if h[1].startswith('1. Introduction')][0][2]
    rf = [h for h in heads2 if h[1] == 'References'][0][2]
    print('body pages: %d..%d = %d' % (b0, rf - 1, rf - b0))
    json.dump({t: pg for _, t, pg in heads2}, open('paper/toc.json', 'w'))
    json.dump(toc, open('paper/toc_list.json', 'w'))


main()
