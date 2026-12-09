# Validation — Frosinone

- blocks: 11 (10 regioni agrarie + Tav. 1)
- cells: 770
- pass 2 complete: True
- cell status: agree 543, resolved 227

| check | flags |
|---|---|
| (none) | 0 |

## Incoerenze della stampa documentate (2, non sono flag aperti)

Elencate in `work/frosinone/source_discrepancies.csv`; i dati restano quelli stampati nella Tav. 10.

| check | block | class | var | detail | note |
|---|---|---|---|---|---|
| sum classes ≠ TOTALE | TAV1 | 35 | az | sum of classes 69,796.00 vs TOTALE 66,796.00 | Printed misprint: Tav. 1 TOTALE aziende printed 66.796, but the 34 classes sum to 69.796, the 4 conduzione columns give 61.898 + 3.191 + 2.672 + 2.035 = 69.796 and Tav. 2 gives 69.418 aziende with land + 378 senza terreno = 69.796. Checked on the zoom (work/frosinone/zoom/TAV1_c35.png). Superficie TOTALE 288.169,21 closes. |
| sum RA ≠ Tav. 1 | TAV1 | 35 | az | sum of RAs 69,796.00 vs Tav. 1 66,796.00 | Same misprint, seen from the RA side now that RA 9-10 are digitized (new ISTAT PDF): the 10 RA TOTALE aziende sum to 69.796, equal to the sum of the Tav. 1 classes; the printed Tav. 1 TOTALE is 66.796. |
