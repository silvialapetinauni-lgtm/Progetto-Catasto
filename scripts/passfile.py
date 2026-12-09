"""Read and write the transcription files work/<prov>/pass1.csv and work/<prov>/pass2.csv.

One file per province and pass, one block after the other (RA01, RA02, ..., TAV1). Columns:
    block, class_code, label, az_totale, sup_totale
Each block has 37 rows: two metadata rows from the block title (class_code "ra_num" and "zona", value in both
value columns; empty for TAV1), then the 35 classes (34 size classes + 35 TOTALE) with the values as printed.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADER = ["block", "class_code", "label", "az_totale", "sup_totale"]


def read_rows(path):
    """{block: [[class_code, label, az, sup], ...]} in file order."""
    out = {}
    if Path(path).exists():
        for r in csv.DictReader(open(path, newline="")):
            out.setdefault(r["block"], []).append([r["class_code"], r["label"], r["az_totale"], r["sup_totale"]])
    return out


def write_block(path, block, rows, overwrite=True):
    """Put the rows of one block into the file, keeping the other blocks; blocks are kept in name order."""
    blocks = read_rows(path)
    if block in blocks and not overwrite:
        return False
    blocks[block] = rows
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        for b in sorted(blocks):
            w.writerows([b, *r] for r in blocks[b])
    return True


def block_rows(classes, ra_num="", zona="", values=None):
    """The 37 rows of one block; values = 35 (az, sup) pairs in class order, or None for an empty template."""
    values = values or [("", "")] * len(classes)
    return ([["ra_num", "numero regione agraria", ra_num, ra_num], ["zona", "M / C / P", zona, zona]]
            + [[c["class_code"], c["label"], az, sup] for c, (az, sup) in zip(classes, values)])


def read_pass(path):
    """{block: {"ra_num":..,"zona":.., "cells": {(class_code, var): raw}}}; empty templates are skipped."""
    out = {}
    for block, rows in read_rows(path).items():
        meta = {r[0]: r[2].strip() for r in rows[:2]}
        cells = {}
        for r in rows[2:]:
            cells[(int(r[0]), "az")], cells[(int(r[0]), "sup")] = r[2], r[3]
        if all(v.strip() == "" for v in cells.values()):
            continue
        out[block] = {"ra_num": meta.get("ra_num", ""), "zona": meta.get("zona", ""), "cells": cells}
    return out
