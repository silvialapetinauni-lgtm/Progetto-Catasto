# Audit result — Caserta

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
| CE3 | 3,01 - 3,50 | Superficie | 914,08 | controllo: OCR e lettura visiva concordi | valore corretto, è l'etichetta a essere stampata male: la riga porta "2,51 - 3,50" ma è la classe 3,01 - 3,50 (errore di stampa ISTAT in RA 3: il limite inferiore ripete quello della riga sopra); 914,08 ha / 278 aziende = 3,29 ha e la somma delle RA coincide con la Tav. 1 |
