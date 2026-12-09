"""Split a PDF scanned as two-page spreads (two printed pages side by side on one landscape PDF page) into single
pages, keeping the text layer. PDF page p becomes pages 2p-1 (left half) and 2p (right half) of the output.

Trapani: pdf_province/trapani.pdf has 23 landscape pages; the split copy pdf_province/pagine_singole/trapani_pagine.pdf has 46.
Messina: pdf_province/messina.pdf has 26 landscape pages; the split copy pdf_province/pagine_singole/messina_pagine.pdf has 52.
Caltanissetta, Enna, Ragusa, Siracusa: 23 landscape pages each, split copies pdf_province/pagine_singole/<prov>_pagine.pdf
with 46. scripts/scarica_pdf.py rebuilds all six from pdf_province/fonti.csv (columns copia_divisa, ruota).

--rotate p1,p2,...: those PDF pages are spreads scanned turned by 90 degrees (a portrait PDF page whose two
printed pages read bottom-to-top); they are turned clockwise into a landscape spread before the split.
Siracusa: PDF page 22 (printed pages 40-41, Tav. 10) -> --rotate 22.

Usage:  python3 scripts/split_spreads.py pdf_province/trapani.pdf pdf_province/pagine_singole/trapani_pagine.pdf
        python3 scripts/split_spreads.py pdf_province/siracusa.pdf pdf_province/pagine_singole/siracusa_pagine.pdf --rotate 22
"""
import sys

import fitz


def main(src, dst, rotate=()):
    doc, out = fitz.open(src), fitz.open()
    for page in doc:
        sdoc, pno = doc, page.number
        if page.number + 1 in rotate:               # turn the page into an upright landscape spread first
            sdoc = fitz.open()
            land = sdoc.new_page(width=page.rect.height, height=page.rect.width)
            land.show_pdf_page(land.rect, doc, page.number, rotate=-90)
            pno = 0
        r = sdoc[pno].rect
        for x0, x1 in ((r.x0, r.x0 + r.width / 2), (r.x0 + r.width / 2, r.x1)):
            clip = fitz.Rect(x0, r.y0, x1, r.y1)
            new = out.new_page(width=clip.width, height=clip.height)
            new.show_pdf_page(new.rect, sdoc, pno, clip=clip)
    out.save(dst, garbage=3, deflate=True)
    print(f"{src}: {len(doc)} pages -> {dst}: {len(out)} pages")


if __name__ == "__main__":
    rot = sys.argv[sys.argv.index("--rotate") + 1].split(",") if "--rotate" in sys.argv else []
    main(sys.argv[1], sys.argv[2], {int(p) for p in rot})
