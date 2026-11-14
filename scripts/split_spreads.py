"""Split a PDF scanned as two-page spreads (two printed pages side by side on one landscape PDF page) into single
pages, keeping the text layer. PDF page p becomes pages 2p-1 (left half) and 2p (right half) of the output.

Trapani: pdf_province/trapani.pdf has 23 landscape pages; the split copy work/trapani/trapani_pagine.pdf has 46.
Messina: pdf_province/messina.pdf has 26 landscape pages; the split copy work/messina/messina_pagine.pdf has 52.
Caltanissetta, Enna: 23 landscape pages each, split copies work/<prov>/<prov>_pagine.pdf with 46.

Usage:  python3 scripts/split_spreads.py pdf_province/trapani.pdf work/trapani/trapani_pagine.pdf
"""
import sys

import fitz


def main(src, dst):
    doc, out = fitz.open(src), fitz.open()
    for page in doc:
        r = page.rect
        for x0, x1 in ((r.x0, r.x0 + r.width / 2), (r.x0 + r.width / 2, r.x1)):
            clip = fitz.Rect(x0, r.y0, x1, r.y1)
            new = out.new_page(width=clip.width, height=clip.height)
            new.show_pdf_page(new.rect, doc, page.number, clip=clip)
    out.save(dst, garbage=3, deflate=True)
    print(f"{src}: {len(doc)} pages -> {dst}: {len(out)} pages")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
