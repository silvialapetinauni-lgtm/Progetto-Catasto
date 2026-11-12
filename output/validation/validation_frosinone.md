# Validation — Frosinone

> **ATTENZIONE — PDF INCOMPLETO: mancano le pagine stampate 44-45 (Tav. 10, regioni agrarie 9-10).**
> Regioni agrarie mancanti: 9, 10. Il controllo Σ RA = Tav. 1 non è possibile: è sostituito dal controllo sul residuo Tav. 1 − RA presenti (≥ 0, media nella classe), scritto in `output/long/tav10_frosinone_residuo_ra_mancanti.csv`.

- blocks: 9 (8 regioni agrarie + Tav. 1)
- cells: 630
- pass 2 complete: True
- cell status: agree 473, resolved 157

| check | flags |
|---|---|
| (none) | 0 |

## Incoerenze della stampa documentate (1, non sono flag aperti)

Elencate in `work/frosinone/source_discrepancies.csv`; i dati restano quelli stampati nella Tav. 10.

| check | block | class | var | detail | note |
|---|---|---|---|---|---|
| sum classes ≠ TOTALE | TAV1 | 35 | az | sum of classes 69,796.00 vs TOTALE 66,796.00 | Printed misprint: Tav. 1 TOTALE aziende printed 66.796, but the 34 classes sum to 69.796, the 4 conduzione columns give 61.898 + 3.191 + 2.672 + 2.035 = 69.796 and Tav. 2 gives 69.418 aziende with land + 378 senza terreno = 69.796. Checked on the zoom (work/frosinone/zoom/TAV1_c35.png). Superficie TOTALE 288.169,21 closes. |
