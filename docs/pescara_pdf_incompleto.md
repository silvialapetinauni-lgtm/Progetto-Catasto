# ⚠️ Pescara (fascicolo 68): PDF INCOMPLETO

**File:** `pdf_province/pescara.pdf` (43 pagine)

**Pagine mancanti:** l'indice del fascicolo mette la Tav. 10 a p. 40. Il PDF passa dalla Tav. 9 (pagine 36-40 del PDF)
direttamente alla pagina stampata 42 (pagina 41 del PDF, "Segue Tav. 10", RA 5-6), seguita dalla Tav. 11 (pagina 42
del PDF, p. 43 stampata). Mancano quindi **le pagine stampate 40 e 41**, cioè la Tav. 10 delle
**regioni agrarie 1 (Versante orientale del Gran Sasso), 2 (Alto Pescara), 3 (Versante nord-occidentale della
Majella) e 4 (Colline di Penne)**.

## Cosa è stato digitalizzato
| blocco | pagina PDF | aziende | superficie (ha) |
|---|---|---|---|
| RA 5 (C) | 41 | 5.371 | 20.166,01 |
| RA 6 (C) | 41 | 7.038 | 26.816,37 |
| Tav. 1 provinciale | 12 | 23.505 | 109.450,01 |

Procedura:
- **Pass 1:** strato di testo del PDF; su p. 41 lo strato di testo sposta le colonne del Totale, quindi
  `ocr=tesseract:41`.
- **Pass 2:** lettura visiva indipendente dei crop `<BLOCCO>_strip.png`. In RA 5, RA 6 e nella Tav. 1 la somma
  delle 34 classi è uguale al TOTALE stampato.
- **Celle in disaccordo (59):** con le RA 1-4 mancanti la somma con la Tav. 1 non può chiudere. In
  `work/pescara/resolutions.csv`: 26 celle in cui il valore del Pass 2 è uguale alla somma delle 4 colonne di
  conduzione sulla stessa riga (strato di testo); le aziende della Tav. 1 in cui l'OCR attacca le cifre della colonna
  tagliata a sinistra (le cifre finali sono il valore del Pass 2); le altre sono celle che l'OCR non leggeva, decise
  dalla lettura visiva e dalla somma del blocco.
- **Validazione:** `02_validate.py Pescara` dà **0 flag**.

## Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − (RA 5 + 6), cioè
  le RA 1-4 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media dentro i
  limiti della classe. Tutte le righe passano. Il residuo è in `output/long/tav10_pescara_residuo_ra_mancanti.csv`:
  11.096 aziende e 62.467,63 ha. **È un totale derivato e non sostituisce i dati per singola RA.**

## Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `1;2;3;4` e `note`.
- `output/validation/validation_pescara.md`: avviso in testa al report.
- `output/xlsx/tav10_pescara.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_pescara.dta` e `tav10_merged.dta` contengono solo `PE5` e `PE6`.

## Per completare
Serve una copia del fascicolo con le pagine stampate 40-41. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_first_page`;
3. rieseguire la procedura dalle pagine nuove.
