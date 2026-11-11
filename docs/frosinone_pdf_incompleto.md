# ⚠️ Frosinone (fascicolo 60): PDF INCOMPLETO

**File:** `pdf_province/frosinone.pdf` (47 pagine)

**Pagine mancanti:** l'indice del fascicolo mette la Tav. 10 alle pagine stampate 40-44 e la Tav. 11 a p. 45. Il PDF
contiene le pagine stampate 40-43 (pagine 41-44 del PDF, RA 1-8, due per pagina) e passa poi direttamente alla
Tav. 11 (pagina 45 del PDF, "Segue Tav. 11"). Mancano quindi le pagine stampate 44-45 circa, cioè la Tav. 10
delle **regioni agrarie 9 (Colline del Rapido e del Liri inferiore) e 10 (Colline degli Aurunci)**, e l'inizio
della Tav. 11.

## Cosa è stato digitalizzato
| blocco | pagina PDF | aziende | superficie (ha) |
|---|---|---|---|
| RA 1 (M) | 41 | 11.228 | 53.996,77 |
| RA 2 (M) | 41 | 5.570 | 26.903,24 |
| RA 3 (M) | 42 | 2.777 | 10.053,93 |
| RA 4 (M) | 42 | 2.281 | 13.473,62 |
| RA 5 (M) | 43 | 1.931 | 17.453,67 |
| RA 6 (C) | 43 | 16.600 | 50.702,71 |
| RA 7 (C) | 44 | 9.187 | 26.541,68 |
| RA 8 (C) | 44 | 5.339 | 28.697,21 |
| Tav. 1 provinciale | 12 | 69.796 (stampato 66.796) | 288.169,21 |

Procedura:
- **Pass 1:** strato di testo del PDF; per p. 42 lo strato di testo fa trovare un solo blocco su due, quindi
  `ocr=tesseract:42`.
- **Pass 2:** lettura visiva indipendente dei crop `<BLOCCO>_strip.png`. In tutti gli otto blocchi e nella Tav. 1
  la somma delle 34 classi è uguale al TOTALE stampato (salvo l'errore di stampa sotto).
- **Celle in disaccordo (157):** con le RA 9-10 mancanti la somma con la Tav. 1 non può chiudere, quindi nessuna cella
  è decisa da `check_pass.py`. In `work/frosinone/resolutions.csv`:
  - 56 celle: il valore del Pass 2 è uguale alla somma delle 4 colonne di conduzione sulla stessa riga (strato di
    testo);
  - 8 celle con un valore OCR diverso, rilette sullo zoom (es. RA 1, 0,51-0,75 ha: `660,93`, l'OCR leggeva `640,93`);
  - 29 celle della Tav. 1: l'OCR attacca alle aziende le cifre della colonna tagliata a sinistra; le cifre finali
    sono il valore del Pass 2, uguale alla somma delle aziende delle 4 colonne di conduzione;
  - le altre sono celle che l'OCR non leggeva (`?`) o in cui ha perso le migliaia: vale la lettura visiva, che chiude
    la somma del blocco.
- **Tav. 1, TOTALE aziende:** stampato `66.796`. La somma delle classi, la somma delle colonne di conduzione
  (61.898 + 3.191 + 2.672 + 2.035) e la Tav. 2 (69.418 aziende con terreno + 378 senza terreno) danno **69.796**.
  È un errore di stampa: il dato resta quello stampato ed è in `work/frosinone/source_discrepancies.csv`.
- **Validazione:** `02_validate.py Frosinone` dà **0 flag** (più l'incoerenza documentata).

## Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − (RA 1-8), cioè
  le RA 9-10 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media
  dentro i limiti della classe. Tutte le righe passano. Il residuo è in
  `output/long/tav10_frosinone_residuo_ra_mancanti.csv`: 60.346,38 ha. Nella riga TOTALE le aziende del residuo
  (11.883) partono dal TOTALE stampato 66.796; con il valore corretto 69.796 sarebbero 14.883, pari alla somma delle
  34 classi del residuo. **È un totale derivato e non sostituisce i dati per singola RA.**

## Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `9;10` e `note`.
- `output/validation/validation_frosinone.md`: avviso in testa al report.
- `output/xlsx/tav10_frosinone.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_frosinone.dta` e `tav10_merged.dta` contengono solo `FR1`-`FR8`.

## Per completare
Serve una copia del fascicolo con le pagine della Tav. 10 per le RA 9-10. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_last_page`;
3. rieseguire la procedura dalle pagine nuove.
