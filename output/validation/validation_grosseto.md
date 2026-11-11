# Validation — Grosseto

- blocks: 8 (7 regioni agrarie + Tav. 1)
- cells: 560
- pass 2 complete: True
- cell status: agree 372, resolved 188

| check | flags |
|---|---|
| (none) | 0 |

## Incoerenze della stampa documentate (4, non sono flag aperti)

Elencate in `work/grosseto/source_discrepancies.csv`; i dati restano quelli stampati nella Tav. 10.

| check | block | class | var | detail | note |
|---|---|---|---|---|---|
| sum RA ≠ Tav. 1 | TAV1 | 19 | az | sum of RAs 1,259.00 vs Tav. 1 1,260.00 | Printed inconsistency (conduzione diretta): RA sum 1.102 vs Tav. 1 1.103; every RA row and both Tav. 1 rows checked on the zoom, the 4 conduzione columns sum to the printed Totale. One 12,00 ha farm is in class 20 in a Tav. 10 block and in class 19 in Tav. 1; the print does not say which RA. |
| sum RA ≠ Tav. 1 | TAV1 | 19 | sup | sum of RAs 14,241.77 vs Tav. 1 14,253.77 | Same farm: conduzione diretta RA sum 12.444,58 vs Tav. 1 12.456,58 (difference 12,00 ha). |
| sum RA ≠ Tav. 1 | TAV1 | 20 | az | sum of RAs 1,123.00 vs Tav. 1 1,122.00 | Same farm: conduzione diretta RA sum 933 vs Tav. 1 932. |
| sum RA ≠ Tav. 1 | TAV1 | 20 | sup | sum of RAs 15,538.17 vs Tav. 1 15,526.17 | Same farm: conduzione diretta RA sum 12.904,61 vs Tav. 1 12.892,61 (difference 12,00 ha). |
