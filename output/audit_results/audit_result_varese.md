# Audit result — Varese

- sample: targeted (scripts/audit_targeted.py)
- cells checked by hand: 20 of 20
- errors found: 0

| motivo della selezione | celle controllate | errori |
|---|---|---|
| controllo: OCR e lettura visiva concordi | 5 | 0 |
| riletta su zoom / ricostruita da somma di riga | 15 | 0 |

The sample over-represents the cells where the OCR failed, so its error rate is an upper estimate for the hardest cells, not a random-sample bound for the whole table.

Celle corrette con annotazione del verificatore:

| id | classe | colonna | trascritto | motivo | annotazione |
|---|---|---|---|---|---|
| VA6 | 150,01 - 200,00 | Superficie | 665,82 | riletta su zoom / ricostruita da somma di riga | secondo decimale illeggibile |
| VA6 | 200,01 - 250,00 | Superficie | 234,50 | riletta su zoom / ricostruita da somma di riga | non chiaro se 234,4 o 234,5 |
| VA6 | 250,01 - 500,00 | Superficie | 374,32 | riletta su zoom / ricostruita da somma di riga | decimale illeggibile |
