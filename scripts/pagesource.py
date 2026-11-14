"""Words and page images for a book page, from the PDF when it is in the repo, otherwise from the page
images already rendered in work/<prov>/pages/ (400 DPI) with Tesseract OCR (Torino: torino.pdf is not in
the repo). Coordinates are always PDF points (1/72 in).
"""
import csv
import importlib.util
import os
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("rc", ROOT / "scripts" / "01_render_crop.py")
rc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rc)
PT = 72 / rc.DPI


def _pdf(book):
    p = ROOT / book["pdf"]
    return p if p.exists() else None


def _ocr_page(book, page):
    """books.csv "ocr": "tesseract" for the whole book, "tesseract:44;46" for those pages only (Bergamo, Brescia,
    Pavia: the text layer loses the "Senza terreno agrario" / "TOTALE" rows of some blocks)."""
    ocr = book.get("ocr") or ""
    if ocr == "tesseract":
        return True
    if ocr.startswith("tesseract:"):
        return str(page) in [e.split("@")[0] for e in ocr.split(":", 1)[1].split(";")]
    return False


def _psm(book, page):
    """Tesseract page segmentation mode: 11 (sparse text) unless books.csv gives "<page>@<psm>" (Enna p. 43:
    with psm 11 the "Aziende" column headers are lost, psm 6 reads them)."""
    ocr = book.get("ocr") or ""
    if ocr.startswith("tesseract:"):
        for e in ocr.split(":", 1)[1].split(";"):
            if "@" in e and e.split("@")[0] == str(page):
                return e.split("@")[1]
    return "11"


def words(book, work, page):
    """(page_w, page_h, [(x0, y0, x1, y1, text)]) in points. The PDF's own text layer is used unless books.csv
    says ocr=tesseract (Aosta: the text layer misses most of the Totale column and p. 34 has none), or
    ocr=tesseract:<pages> lists the page, or the page
    has no text layer: then the 400 DPI rendering is OCR-ed with Tesseract."""
    pdf = _pdf(book)
    if pdf:
        if not _ocr_page(book, page):
            pw, ph, ws = rc.words_on_page(pdf, page)
            if ws:
                return pw, ph, ws
        rc.render(pdf, page, work / "pages")
    png = work / "pages" / f"p{page:03d}.png"
    psm = _psm(book, page)
    tsv = work / "ocr" / (f"p{page:03d}.tsv" if psm == "11" else f"p{page:03d}_psm{psm}.tsv")
    if not tsv.exists():
        tsv.parent.mkdir(exist_ok=True)
        # one OpenMP thread: with the default, Tesseract 5 runs can take >10 min per page on a few-core host
        subprocess.run(["tesseract", str(png), str(tsv.with_suffix("")), "--psm", psm, "tsv"],
                       check=True, capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT="1"))
    img = Image.open(png)
    out = []
    for r in csv.DictReader(open(tsv), delimiter="\t", quoting=csv.QUOTE_NONE):
        t = (r["text"] or "").strip()
        if t:
            x, y, w, h = (int(r[k]) * PT for k in ("left", "top", "width", "height"))
            out.append((x, y, x + w, y + h, t))
    return img.width * PT, img.height * PT, out


def image(book, work, page):
    pdf = _pdf(book)
    if pdf:
        return rc.render(pdf, page, work / "pages")
    return Image.open(work / "pages" / f"p{page:03d}.png")
