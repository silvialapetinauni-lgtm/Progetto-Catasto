"""Write one block of pass 2 from a visual reading of the strip crop.

Usage: python3 scripts/fill_pass2.py <prov> <BLOCK> <ra_num> <zona> < reading.txt
reading.txt: 35 lines "az sup" in class order (34 classes + TOTALE), "—" for a printed dash.
The block is written into work/<prov>/pass2.csv (format in scripts/passfile.py); the other blocks are kept.
For the Tav. 1 block use '' for ra_num and zona.
"""
import csv
import sys
from pathlib import Path

import passfile

ROOT = Path(__file__).resolve().parents[1]
prov, block, ra_num, zona = sys.argv[1:5]
vals = [l.split() for l in sys.stdin.read().strip().splitlines() if l.strip()]
assert len(vals) == 35 and all(len(v) == 2 for v in vals), f"{len(vals)} lines / bad line"
classes = list(csv.DictReader(open(ROOT / "config" / "classes.csv")))
work = ROOT / "work" / prov.lower().replace(" ", "").replace("ì", "i").replace("'", "")
passfile.write_block(work / "pass2.csv", block, passfile.block_rows(classes, ra_num, zona, vals))
print(f"{block}: written")
