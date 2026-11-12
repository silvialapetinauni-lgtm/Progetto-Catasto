# ⚠️ Taranto (fascicolo 73): PDF INCOMPLETO

**File:** `pdf_province/taranto.pdf` (43 pagine)

**Pagine mancanti:** l'indice del fascicolo mette la Tav. 10 a p. 40 e la Tav. 11 a p. 42. Il PDF passa dalla Tav. 9
(pagine 36-40 del PDF) direttamente alla pagina stampata 42 (pagina 41 del PDF, "Segue Tav. 10"), che contiene la
RA 5 e, sotto, l'inizio della Tav. 11. Mancano quindi **le pagine stampate 40 e 41**, cioè la Tav. 10 delle
**regioni agrarie 1 (Colline litoranee di Castellaneta), 2 (Colline litoranee di Martina Franca), 3 (Pianura di
Massafra) e 4 (Pianura di Taranto)**.

## Cosa è stato digitalizzato
| blocco | pagina PDF | aziende | superficie (ha) |
|---|---|---|---|
| RA 5 (P) – Pianura di Manduria | 41 | 12.890 | 44.572,25 |
| Tav. 1 provinciale | 12 | 45.054 | 227.007,53 |

Procedura:
- **Pass 1:** strato di testo del PDF. Su p. 41 la colonna Totale dello strato di testo è spostata di una riga, quindi
  quasi tutte le celle della RA 5 risultano discordanti.
- **Pass 2:** lettura visiva indipendente dei crop `<BLOCCO>_strip.png`. In RA 5 e nella Tav. 1 la somma delle 34 classi
  è uguale al TOTALE stampato.
- **Verifica di RA 5 senza Tav. 1:** tutte le 35 righe sono state lette anche sulla riga intera (conduzione diretta,
  con salariati, altra forma; la colonia è vuota) e per ogni riga la somma delle colonne di conduzione coincide con il
  Totale letto, sia per le aziende sia per la superficie (anche la riga TOTALE: 10.661 + 1.499 + 730 = 12.890;
  27.324,63 + 9.856,25 + 7.391,37 = 44.572,25).
- **Validazione:** `02_validate.py Taranto` dà **0 flag**.

## Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − RA 5, cioè le
  RA 1-4 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media dentro i
  limiti della classe. Tutte le righe passano. Il residuo è in `output/long/tav10_taranto_residuo_ra_mancanti.csv`:
  32.164 aziende e 182.435,28 ha. **È un totale derivato e non sostituisce i dati per singola RA.**

## Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `1;2;3;4` e `note`.
- `output/validation/validation_taranto.md`: avviso in testa al report.
- `output/xlsx/tav10_taranto.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_taranto.dta` e `tav10_merged.dta` contengono solo `TA5`.

## Per completare
Serve una copia del fascicolo con le pagine stampate 40-41. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_first_page`;
3. rieseguire la procedura dalle pagine nuove.
