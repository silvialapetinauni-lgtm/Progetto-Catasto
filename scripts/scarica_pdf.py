"""Download the source PDFs of the fascicoli from the ISTAT digital library into pdf_province/.

The PDFs are not kept in the repository. pdf_province/fonti.csv lists, for each province, the ISTAT link, the
local file name and the SHA-256 of the file used for the digitization: a downloaded file is accepted only if its
SHA-256 matches. For the double-page scans the split copy (pdf_province/pagine_singole/<prov>_pagine.pdf, the file
the pipeline reads) is then rebuilt with scripts/split_spreads.py.

Usage:  python3 scripts/scarica_pdf.py                 all provinces
        python3 scripts/scarica_pdf.py Enna Trapani    only these
Files already present with the right SHA-256 are not downloaded again.
"""
import csv
import hashlib
import importlib.util
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("split_spreads", ROOT / "scripts" / "split_spreads.py")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(row):
    dst = ROOT / row["file"]
    if dst.exists() and sha256(dst) == row["sha256"]:
        return "già presente"
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(".part")
    with urllib.request.urlopen(row["url"], timeout=600) as r, open(tmp, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    got = sha256(tmp)
    if got != row["sha256"]:
        tmp.unlink()
        raise RuntimeError(f"{row['provincia']}: SHA-256 diverso da quello in fonti.csv ({got}): il file sul sito "
                           "ISTAT è cambiato, controllare prima di usarlo")
    tmp.replace(dst)
    return "scaricato"


def split(row):
    if not row["copia_divisa"]:
        return
    dst = ROOT / row["copia_divisa"]
    if dst.exists():
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    ss = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(ss)
    ss.main(str(ROOT / row["file"]), str(dst), {int(p) for p in row["ruota"].split(",") if p})


def main(only):
    rows = list(csv.DictReader(open(ROOT / "pdf_province" / "fonti.csv")))
    if only:
        rows = [r for r in rows if r["provincia"] in only]
    for row in rows:
        print(f"{row['provincia']}: {fetch(row)}")
        split(row)


if __name__ == "__main__":
    main(set(sys.argv[1:]))
