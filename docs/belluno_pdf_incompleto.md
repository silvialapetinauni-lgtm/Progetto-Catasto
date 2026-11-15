# ⚠️ Belluno (fascicolo 25): PDF INCOMPLETO

**File:** `pdf_province/belluno.pdf` (35 pagine)

**Pagine mancanti:** il PDF passa dalla pagina stampata 31 (pagina 32 del PDF, fine di Tav. 9) direttamente
alla pagina stampata 34 (pagina 33 del PDF, "Segue Tav. 10"). Mancano quindi **le pagine stampate 32 e 33**, cioè
l'inizio di Tav. 10 con le **regioni agrarie 1–4**. La Tav. 10 di Belluno ha 6 regioni agrarie: dopo RA 6 a
p. 34 stampata inizia la Tav. 11.

## Cosa è stato digitalizzato
| blocco | pagina PDF | aziende | superficie (ha) |
|---|---|---|---|
| RA 5 (M) | 33 | 9.756 | 52.369,25 |
| RA 6 (M) | 33 | 10.685 | 59.308,65 |
| Tav. 1 provinciale | 12 | 33.817 | 286.670,68 |

È stata seguita la stessa procedura delle altre province:
- **Pass 1:** strato di testo del PDF; per p. 33 lo strato di testo non dà le intestazioni delle colonne, quindi
  in `books.csv` è impostato `ocr=tesseract:33` (OCR Tesseract della pagina a 400 DPI).
- **Pass 2:** lettura visiva indipendente dei crop `RA05_strip.png`, `RA06_strip.png`, `TAV1_strip.png`.
- **Celle in disaccordo:** tutte e 88 rilette sullo zoom (`work/belluno/resolutions.csv`). Quasi tutte sono
  righe assegnate male dall'OCR (in p. 33 la colonna Totale è stampata più in basso delle etichette) o con il
  "1." delle migliaia perso. Le aziende "Senza terreno agrario" (4 in RA 5, 1 in RA 6) sono confermate sulla
  riga intera: l'unica colonna di conduzione non vuota è "con salariati".
- **Validazione:** `02_validate.py Belluno` dà **0 flag**. In tutti e tre i blocchi la somma delle 34 classi è
  uguale al TOTALE stampato.

## Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto `02_validate.py` controlla il **residuo**
  Tav. 1 − (RA 5 + 6), cioè le RA 1–4 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è
  anche per la superficie, superficie media dentro i limiti della classe. Tutte e 35 le righe passano. Il residuo
  è in `output/long/tav10_belluno_residuo_ra_mancanti.csv`: 13.376 aziende e 174.992,78 ha, ma **è un totale
  derivato e non sostituisce i dati per singola RA**.

## Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `1;2;3;4` e `note`.
- `output/validation/validation_belluno.md`: avviso in testa al report.
- `output/xlsx/tav10_belluno.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_belluno.dta` e `tav10_merged.dta` contengono solo `BL5` e `BL6`. Le RA 1–4 **non** compaiono:
  non ci sono righe vuote né valori imputati.

## Audit manuale
`output/audit/audit_belluno.xlsx` (20 celle) è stato controllato a mano sul PDF il 2026-11-15: tutte le celle sono
corrette, con **0 errori**. Delle 20 celle, 15 erano state rilette sullo zoom o ricostruite dalla somma di riga e 5
sono il controllo casuale. L'esito è in `output/audit_results/audit_result_belluno.md`.

## Per completare
Serve una copia del fascicolo con le pagine stampate 32–33. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_first_page`/`tav10_last_page`;
3. rieseguire la procedura dalle pagine nuove.
