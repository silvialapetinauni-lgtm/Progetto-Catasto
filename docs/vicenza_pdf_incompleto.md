# ⚠️ Vicenza (fascicolo 24): PDF INCOMPLETO

**File:** `pdf_province/vicenza.pdf` (47 pagine)

**Pagine mancanti:** il PDF passa dalla pagina stampata 43 (pagina 44 del PDF, "Segue Tav. 10", RA 3–4)
direttamente alla pagina stampata 46 (pagina 45 del PDF, "Segue Tav. 10", RA 9 e inizio di Tav. 11). Mancano quindi
**le pagine stampate 44 e 45**, cioè la Tav. 10 delle **regioni agrarie 5–8**.

## Cosa è stato digitalizzato
| blocco | pagina PDF | aziende | superficie (ha) |
|---|---|---|---|
| RA 1 (M) | 43 | 2.148 | 36.261,51 |
| RA 2 (M) | 43 | 7.275 | 36.435,64 |
| RA 3 (M) | 44 | 5.187 | 28.927,70 |
| RA 4 (C) | 44 | 6.866 | 19.896,55 |
| RA 9 (P) | 45 | 4.203 | 21.130,28 |
| Tav. 1 provinciale | 12 | 52.673 | 242.293,55 |

È stata seguita la stessa procedura delle altre province:
- **Pass 1:** strato di testo del PDF; per p. 43 lo strato di testo fa trovare un solo blocco su due,
  quindi in `books.csv` è impostato `ocr=tesseract:43`.
- **Pass 2:** lettura visiva indipendente dei crop `<BLOCCO>_strip.png`. In p. 44 (RA 3–4) lo strato di testo non
  dà l'intestazione della prima colonna, e nel crop la colonna di sinistra mostra "con salariati" invece delle
  etichette delle classi; le colonne Totale sono intere, l'ordine delle 34 righe + TOTALE è quello standard e le
  medie per classe lo confermano.
- **Celle in disaccordo:** tutte e 122 rilette sullo zoom (`work/vicenza/resolutions.csv`). Quasi tutte sono il
  "1." delle migliaia perso dall'OCR (`567,36` per `1.567,36`) o celle che l'OCR non leggeva.
- **RA 9, TOTALE superficie:** la scansione taglia l'ultima cifra (`21.130,2?`). La riga TOTALE delle quattro
  colonne di conduzione dà 17.033,31 + 2.000,36 + 2.051,32 + 45,29 = `21.130,28`, che chiude la somma del blocco.
- **Validazione:** `02_validate.py Vicenza` dà **0 flag**. In tutti e sei i blocchi la somma delle 34 classi è
  uguale al TOTALE stampato.

## Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto `02_validate.py` controlla il **residuo**
  Tav. 1 − (RA 1 + 2 + 3 + 4 + 9), cioè le RA 5–8 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se
  lo è anche per la superficie, superficie media dentro i limiti della classe. Tutte e 35 le righe passano. Il
  residuo è in `output/long/tav10_vicenza_residuo_ra_mancanti.csv`: 26.994 aziende e 99.641,87 ha, ma **è un
  totale derivato e non sostituisce i dati per singola RA**.

## Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `5;6;7;8` e `note`.
- `output/validation/validation_vicenza.md`: avviso in testa al report.
- `output/xlsx/tav10_vicenza.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_vicenza.dta` e `tav10_merged.dta` contengono solo `VI1`–`VI4` e `VI9`. Le RA 5–8 **non**
  compaiono: non ci sono righe vuote né valori imputati.

## Audit manuale
`output/audit/audit_vicenza.xlsx` (20 celle) è stato controllato a mano sul PDF il 2026-11-15: tutte le celle sono
corrette, con **0 errori**. Delle 20 celle, 15 erano state rilette sullo zoom o ricostruite dalla somma di riga e 5
sono il controllo casuale. L'esito è in `output/audit_results/audit_result_vicenza.md`.

## Per completare
Serve una copia del fascicolo con le pagine stampate 44–45. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_last_page`;
3. rieseguire la procedura dalle pagine nuove.
