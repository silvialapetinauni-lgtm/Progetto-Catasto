# ⚠️ Matera (fascicolo 77): PDF INCOMPLETO

**File:** `pdf_province/matera.pdf` (47 pagine)

**Pagine mancanti:** la Tav. 10 comincia alla pagina stampata 42 (pagina 43 del PDF, RA 1-2) e prosegue a p. 43
(pagina 44 del PDF, RA 3-4). La pagina successiva del PDF (45) è la p. 46 stampata, con la Tav. 11. Mancano quindi
**le pagine stampate 44 e 45**, cioè la Tav. 10 delle **regioni agrarie 5 (Colline del Sauro e del Salandrella),
6 (Colline tra Bradano e Salandrella), 7 (Colline del basso Sinni) e 8 (Pianura di Metaponto)**.

## Cosa è stato digitalizzato
| blocco | pagina PDF | aziende | superficie (ha) |
|---|---|---|---|
| RA 1 (M) | 43 | 1.543 | 17.102,17 |
| RA 2 (C) | 43 | 2.141 | 25.346,00 |
| RA 3 (C) | 44 | 5.352 | 45.253,59 |
| RA 4 (C) | 44 | 2.839 | 34.670,58 |
| Tav. 1 provinciale | 12 | 29.518 | 314.686,13 |

Procedura:
- **Pass 1:** strato di testo del PDF. Su p. 43 le colonne Totale dello strato di testo sono spostate di una riga
  rispetto alle etichette, quindi molte celle di RA 1-2 risultano discordanti.
- **Pass 2:** lettura visiva indipendente dei crop `<BLOCCO>_strip.png`. In tutti e quattro i blocchi e nella Tav. 1
  la somma delle 34 classi è uguale al TOTALE stampato.
- **Celle in disaccordo (160):** con le RA 5-8 mancanti la somma con la Tav. 1 non può chiudere. In
  `work/matera/resolutions.csv`: 60 celle in cui il valore del Pass 2 è uguale alla somma delle 4 colonne di
  conduzione sulla stessa riga (strato di testo); le aziende della Tav. 1 in cui l'OCR attacca le cifre della colonna
  tagliata a sinistra; le altre sono celle spostate di riga o illeggibili nello strato di testo, decise dalla lettura
  visiva e dalla somma del blocco.
- **Validazione:** `02_validate.py Matera` dà **0 flag**.

## Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − (RA 1-4), cioè
  le RA 5-8 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media dentro i
  limiti della classe. Tutte le righe passano. Il residuo è in `output/long/tav10_matera_residuo_ra_mancanti.csv`:
  17.643 aziende e 192.313,79 ha. **È un totale derivato e non sostituisce i dati per singola RA.**

## Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `5;6;7;8` e `note`.
- `output/validation/validation_matera.md`: avviso in testa al report.
- `output/xlsx/tav10_matera.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_matera.dta` e `tav10_merged.dta` contengono solo `MT1`-`MT4`.

## Per completare
Serve una copia del fascicolo con le pagine stampate 44-45. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_last_page`;
3. rieseguire la procedura dalle pagine nuove.
