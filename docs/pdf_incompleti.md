# PDF incompleti e province mancanti

In 6 fascicoli il PDF non contiene tutte le pagine della Tav. 10. Le regioni agrarie presenti sono digitalizzate e
controllate come le altre; quelle mancanti **non** compaiono nei dataset (nessuna riga vuota, nessun valore
imputato). Il loro totale, ricavato come Tav. 1 − RA presenti, è in
`output/long/tav10_<prov>_residuo_ra_mancanti.csv`, ma è un dato derivato e non sostituisce i dati per singola RA.

| provincia | RA presenti | RA mancanti | pagine stampate mancanti |
|---|---|---|---|
| Aosta | 5–7 | 1–4 | 32–33 |
| Vicenza | 1–4, 9 | 5–8 | 44–45 |
| Belluno | 5–6 | 1–4 | 32–33 |
| Pescara | 5–6 | 1–4 | 40–41 |
| Taranto | 5 | 1–4 | 40–41 |
| Matera | 1–4 | 5–8 | 44–45 |

In tutto mancano 24 regioni agrarie su 770: `dataset completo.dta` ha 746 righe.

Fino al 2026-12-09 anche Frosinone era incompleto (RA 9-10): il PDF oggi sul sito ISTAT ha le pagine mancanti e le
due regioni agrarie sono state digitalizzate (sezione su Frosinone più sotto).

## Novara e Rovigo (risolto)
I fascicoli 3 (Novara) e 29 (Rovigo) erano rimasti fuori perché non si riuscivano a scaricare. A dicembre 2026 si
scaricano dalla biblioteca digitale ISTAT
([cartella del Vol. II](https://ebiblio.istat.it/digibib/Censimenti%20agricoltura/censagr1961/IST0006383CensAgr1961Vol2/))
e sono completi: sono stati digitalizzati con la procedura standard (note in [`province.md`](province.md)).

Gli allora 7 PDF incompleti sono stati confrontati con quelli oggi sul sito ISTAT: 6 sono identici byte per byte
(quindi ancora incompleti); quello di Frosinone è una versione nuova con le pagine mancanti (vedi sotto).

## Valle d'Aosta (Aosta, fascicolo 7): PDF INCOMPLETO

**File:** `pdf_province/aosta.pdf` (35 pagine)

**Pagine mancanti:** il PDF passa dalla pagina stampata 31 (pagina 32 del PDF, fine di Tav. 9) direttamente
alla pagina stampata 34 (pagina 33 del PDF). Mancano quindi **le pagine stampate 32 e 33**, cioè la Tav. 10
delle **regioni agrarie 1–4**:
- RA 1, Alta Valle d'Aosta;
- RA 2, Valle del Gran San Bernardo e Valpelline;
- RA 3, Montagna della media Valle d'Aosta;
- RA 4, Valtournanche.

Mancano anche le ultime pagine di Tav. 11, che però non rientra nel progetto.

### Cosa è stato digitalizzato
| blocco | pagina PDF | aziende | superficie (ha) |
|---|---|---|---|
| RA 5, Valle d'Ayas (M) | 33 | 2.389 | 29.501,90 |
| RA 6, Valli di Gressoney e di Champorcher (M) | 33 | 1.997 | 31.309,00 |
| RA 7, Valle di Rhêmes, Valsavarenche e Val di Cogne (M) | 34 | 1.390 | 31.033,59 |
| Tav. 1 provinciale | 12 | 13.139 | 212.789,28 |

È stata seguita la stessa procedura delle altre province:
- **Pass 1:** OCR con Tesseract. Il livello di testo del PDF perde gran parte della colonna TOTALE e la
  pagina 34 non ce l'ha affatto, perciò in `books.csv` è impostato `ocr=tesseract`.
- **Pass 2:** lettura visiva indipendente.
- **Celle in disaccordo:** tutte e 60 rilette sullo zoom.
- **RA 6:** il margine destro della scansione taglia la colonna Superficie TOTALE. Le superfici sono state
  ricostruite come somma delle forme di conduzione (conduzione diretta + con salariati). I valori ricostruiti
  coincidono con le cifre ancora visibili.
- **Validazione:** `02_validate.py Aosta` dà **0 flag**. In tutti e quattro i blocchi la somma delle 34 classi è
  uguale al TOTALE stampato.

### Audit manuale
`output/audit/audit_aosta.xlsx` (20 celle) è stato controllato a mano sul PDF il 2026-10-02: tutte le celle sono
corrette, con **0 errori**. Delle 20 celle, 15 erano state rilette sullo zoom o ricostruite dalla somma di riga e 5
sono il controllo casuale. L'esito è in `output/audit_results/audit_result_aosta.md`.

### Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto `02_validate.py` controlla il **residuo**
  Tav. 1 − (RA 5 + 6 + 7), cioè le RA 1–4 prese insieme. Per ogni classe il residuo deve essere ≥ 0, uguale a zero
  per le aziende solo se lo è anche per la superficie, e con superficie media dentro i limiti della classe.
  Tutte e 35 le righe passano il controllo. Il residuo è in `output/long/tav10_aosta_residuo_ra_mancanti.csv`: sono
  7.363 aziende e 120.944,79 ha, ma **è un totale derivato e non sostituisce i dati per singola RA**.
- Per questo motivo le celle in disaccordo non sono state decise in automatico da `check_pass.py`, che richiede
  entrambe le somme: sono state tutte rilette sullo zoom (`work/aosta/resolutions.csv`).

### Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `1;2;3;4` e `note`.
- `output/validation/validation_aosta.md`: avviso in testa al report.
- `output/xlsx/tav10_aosta.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_aosta.dta` e `dataset completo.dta` contengono solo `AO5`, `AO6` e `AO7`. Le RA 1–4 **non** compaiono:
  non ci sono righe vuote né valori imputati.

### Per completare
Al 2026-10-02 le pagine stampate 32–33 non sono reperibili, quindi per ora la Valle d'Aosta resta limitata alle RA 5–7.
Se in futuro si trova una copia del fascicolo con quelle pagine: Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_first_page`;
3. rieseguire la procedura dalle pagine nuove.

## Vicenza (fascicolo 24): PDF INCOMPLETO

**File:** `pdf_province/vicenza.pdf` (47 pagine)

**Pagine mancanti:** il PDF passa dalla pagina stampata 43 (pagina 44 del PDF, "Segue Tav. 10", RA 3–4)
direttamente alla pagina stampata 46 (pagina 45 del PDF, "Segue Tav. 10", RA 9 e inizio di Tav. 11). Mancano quindi
**le pagine stampate 44 e 45**, cioè la Tav. 10 delle **regioni agrarie 5–8**.

### Cosa è stato digitalizzato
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

### Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto `02_validate.py` controlla il **residuo**
  Tav. 1 − (RA 1 + 2 + 3 + 4 + 9), cioè le RA 5–8 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se
  lo è anche per la superficie, superficie media dentro i limiti della classe. Tutte e 35 le righe passano. Il
  residuo è in `output/long/tav10_vicenza_residuo_ra_mancanti.csv`: 26.994 aziende e 99.641,87 ha, ma **è un
  totale derivato e non sostituisce i dati per singola RA**.

### Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `5;6;7;8` e `note`.
- `output/validation/validation_vicenza.md`: avviso in testa al report.
- `output/xlsx/tav10_vicenza.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_vicenza.dta` e `dataset completo.dta` contengono solo `VI1`–`VI4` e `VI9`. Le RA 5–8 **non**
  compaiono: non ci sono righe vuote né valori imputati.

### Audit manuale
`output/audit/audit_vicenza.xlsx` (20 celle) è stato controllato a mano sul PDF il 2026-11-15: tutte le celle sono
corrette, con **0 errori**. Delle 20 celle, 15 erano state rilette sullo zoom o ricostruite dalla somma di riga e 5
sono il controllo casuale. L'esito è in `output/audit_results/audit_result_vicenza.md`.

### Per completare
Serve una copia del fascicolo con le pagine stampate 44–45. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_last_page`;
3. rieseguire la procedura dalle pagine nuove.

## Belluno (fascicolo 25): PDF INCOMPLETO

**File:** `pdf_province/belluno.pdf` (35 pagine)

**Pagine mancanti:** il PDF passa dalla pagina stampata 31 (pagina 32 del PDF, fine di Tav. 9) direttamente
alla pagina stampata 34 (pagina 33 del PDF, "Segue Tav. 10"). Mancano quindi **le pagine stampate 32 e 33**, cioè
l'inizio di Tav. 10 con le **regioni agrarie 1–4**. La Tav. 10 di Belluno ha 6 regioni agrarie: dopo RA 6 a
p. 34 stampata inizia la Tav. 11.

### Cosa è stato digitalizzato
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

### Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto `02_validate.py` controlla il **residuo**
  Tav. 1 − (RA 5 + 6), cioè le RA 1–4 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è
  anche per la superficie, superficie media dentro i limiti della classe. Tutte e 35 le righe passano. Il residuo
  è in `output/long/tav10_belluno_residuo_ra_mancanti.csv`: 13.376 aziende e 174.992,78 ha, ma **è un totale
  derivato e non sostituisce i dati per singola RA**.

### Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `1;2;3;4` e `note`.
- `output/validation/validation_belluno.md`: avviso in testa al report.
- `output/xlsx/tav10_belluno.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_belluno.dta` e `dataset completo.dta` contengono solo `BL5` e `BL6`. Le RA 1–4 **non** compaiono:
  non ci sono righe vuote né valori imputati.

### Audit manuale
`output/audit/audit_belluno.xlsx` (20 celle) è stato controllato a mano sul PDF il 2026-11-15: tutte le celle sono
corrette, con **0 errori**. Delle 20 celle, 15 erano state rilette sullo zoom o ricostruite dalla somma di riga e 5
sono il controllo casuale. L'esito è in `output/audit_results/audit_result_belluno.md`.

### Per completare
Serve una copia del fascicolo con le pagine stampate 32–33. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_first_page`/`tav10_last_page`;
3. rieseguire la procedura dalle pagine nuove.

## Frosinone (fascicolo 60): completato il 2026-12-09

**Aggiornamento 2026-12-09.** Il PDF oggi sul sito ISTAT (`IST0006456CensAgr1961_60FR.pdf`, 49 pagine) ha le pagine
1-44 identiche al PDF usato prima (stesse immagini), più le due pagine che mancavano: pagina 45 del PDF = pagina
stampata 44 (Tav. 10, RA 9 e RA 10) e pagina 46 = pagina stampata 45 (inizio della Tav. 11). Il PDF in
`pdf_province/frosinone.pdf` è stato sostituito con questa versione; le pagine delle RA 1-8 e della Tav. 1 non cambiano
numero.
- RA 9 (C, p. 45): 10.019 aziende, 37.991,73 ha; RA 10 (C, p. 45): 4.864 aziende, 22.354,65 ha. Lette con la
  procedura standard (Pass 1 dallo strato di testo, Pass 2 a vista); le somme dei due blocchi chiudono.
- Ora la somma delle 10 RA coincide con la Tav. 1 in tutte le 35 righe, sia per le aziende sia per la superficie,
  tranne il TOTALE aziende stampato `66.796` (errore di stampa già noto: le RA danno 69.796, come le classi). Questo
  conferma anche le celle delle RA 1-8 decise prima senza il controllo sulla Tav. 1. Le 71 celle discordanti delle
  RA 9-10 sono decise da entrambe le somme; il TOTALE aziende della RA 10 (OCR `—`) è letto a vista e chiude la somma
  del blocco.
- Il residuo calcolato prima (Tav. 1 − RA 1-8, 60.346,38 ha) coincide classe per classe con RA 9 + RA 10.
- `missing_ra` e `note` in `books.csv` sono vuoti, il file del residuo e il foglio `AVVISO` sono stati tolti,
  `dataset completo.dta` contiene `FR1`-`FR10`. 0 flag.

Il resto della sezione descrive la situazione precedente.

**File (prima):** `pdf_province/frosinone.pdf` (47 pagine)

**Pagine mancanti:** l'indice del fascicolo mette la Tav. 10 alle pagine stampate 40-44 e la Tav. 11 a p. 45. Il PDF
contiene le pagine stampate 40-43 (pagine 41-44 del PDF, RA 1-8, due per pagina) e passa poi direttamente alla
Tav. 11 (pagina 45 del PDF, "Segue Tav. 11"). Mancano quindi le pagine stampate 44-45 circa, cioè la Tav. 10
delle **regioni agrarie 9 (Colline del Rapido e del Liri inferiore) e 10 (Colline degli Aurunci)**, e l'inizio
della Tav. 11.

### Cosa è stato digitalizzato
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

### Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − (RA 1-8), cioè
  le RA 9-10 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media
  dentro i limiti della classe. Tutte le righe passano. Il residuo è in
  `output/long/tav10_frosinone_residuo_ra_mancanti.csv`: 60.346,38 ha. Nella riga TOTALE le aziende del residuo
  (11.883) partono dal TOTALE stampato 66.796; con il valore corretto 69.796 sarebbero 14.883, pari alla somma delle
  34 classi del residuo. **È un totale derivato e non sostituisce i dati per singola RA.**

### Dove compariva il segnale (prima del 2026-12-09)
- `config/books.csv`: colonne `missing_ra` = `9;10` e `note`.
- `output/validation/validation_frosinone.md`: avviso in testa al report.
- `output/xlsx/tav10_frosinone.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_frosinone.dta` e `dataset completo.dta` contengono solo `FR1`-`FR8`.

### Per completare
Fatto il 2026-12-09 con il nuovo PDF ISTAT (vedi l'aggiornamento in testa alla sezione).

## Pescara (fascicolo 68): PDF INCOMPLETO

**File:** `pdf_province/pescara.pdf` (43 pagine)

**Pagine mancanti:** l'indice del fascicolo mette la Tav. 10 a p. 40. Il PDF passa dalla Tav. 9 (pagine 36-40 del PDF)
direttamente alla pagina stampata 42 (pagina 41 del PDF, "Segue Tav. 10", RA 5-6), seguita dalla Tav. 11 (pagina 42
del PDF, p. 43 stampata). Mancano quindi **le pagine stampate 40 e 41**, cioè la Tav. 10 delle
**regioni agrarie 1 (Versante orientale del Gran Sasso), 2 (Alto Pescara), 3 (Versante nord-occidentale della
Majella) e 4 (Colline di Penne)**.

### Cosa è stato digitalizzato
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

### Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − (RA 5 + 6), cioè
  le RA 1-4 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media dentro i
  limiti della classe. Tutte le righe passano. Il residuo è in `output/long/tav10_pescara_residuo_ra_mancanti.csv`:
  11.096 aziende e 62.467,63 ha. **È un totale derivato e non sostituisce i dati per singola RA.**

### Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `1;2;3;4` e `note`.
- `output/validation/validation_pescara.md`: avviso in testa al report.
- `output/xlsx/tav10_pescara.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_pescara.dta` e `dataset completo.dta` contengono solo `PE5` e `PE6`.

### Per completare
Serve una copia del fascicolo con le pagine stampate 40-41. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_first_page`;
3. rieseguire la procedura dalle pagine nuove.

## Taranto (fascicolo 73): PDF INCOMPLETO

**File:** `pdf_province/taranto.pdf` (43 pagine)

**Pagine mancanti:** l'indice del fascicolo mette la Tav. 10 a p. 40 e la Tav. 11 a p. 42. Il PDF passa dalla Tav. 9
(pagine 36-40 del PDF) direttamente alla pagina stampata 42 (pagina 41 del PDF, "Segue Tav. 10"), che contiene la
RA 5 e, sotto, l'inizio della Tav. 11. Mancano quindi **le pagine stampate 40 e 41**, cioè la Tav. 10 delle
**regioni agrarie 1 (Colline litoranee di Castellaneta), 2 (Colline litoranee di Martina Franca), 3 (Pianura di
Massafra) e 4 (Pianura di Taranto)**.

### Cosa è stato digitalizzato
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

### Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − RA 5, cioè le
  RA 1-4 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media dentro i
  limiti della classe. Tutte le righe passano. Il residuo è in `output/long/tav10_taranto_residuo_ra_mancanti.csv`:
  32.164 aziende e 182.435,28 ha. **È un totale derivato e non sostituisce i dati per singola RA.**

### Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `1;2;3;4` e `note`.
- `output/validation/validation_taranto.md`: avviso in testa al report.
- `output/xlsx/tav10_taranto.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_taranto.dta` e `dataset completo.dta` contengono solo `TA5`.

### Per completare
Serve una copia del fascicolo con le pagine stampate 40-41. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_first_page`;
3. rieseguire la procedura dalle pagine nuove.

## Matera (fascicolo 77): PDF INCOMPLETO

**File:** `pdf_province/matera.pdf` (47 pagine)

**Pagine mancanti:** la Tav. 10 comincia alla pagina stampata 42 (pagina 43 del PDF, RA 1-2) e prosegue a p. 43
(pagina 44 del PDF, RA 3-4). La pagina successiva del PDF (45) è la p. 46 stampata, con la Tav. 11. Mancano quindi
**le pagine stampate 44 e 45**, cioè la Tav. 10 delle **regioni agrarie 5 (Colline del Sauro e del Salandrella),
6 (Colline tra Bradano e Salandrella), 7 (Colline del basso Sinni) e 8 (Pianura di Metaponto)**.

### Cosa è stato digitalizzato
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

### Cosa NON si può controllare
- Il controllo Σ RA = Tav. 1 non è possibile. Al suo posto c'è il controllo sul **residuo** Tav. 1 − (RA 1-4), cioè
  le RA 5-8 prese insieme: per ogni classe ≥ 0, zero per le aziende solo se lo è anche per la superficie, media dentro i
  limiti della classe. Tutte le righe passano. Il residuo è in `output/long/tav10_matera_residuo_ra_mancanti.csv`:
  17.643 aziende e 192.313,79 ha. **È un totale derivato e non sostituisce i dati per singola RA.**

### Dove compare il segnale
- `config/books.csv`: colonne `missing_ra` = `5;6;7;8` e `note`.
- `output/validation/validation_matera.md`: avviso in testa al report.
- `output/xlsx/tav10_matera.xlsx`: foglio `AVVISO`.
- `output/dta/tav10_matera.dta` e `dataset completo.dta` contengono solo `MT1`-`MT4`.

### Per completare
Serve una copia del fascicolo con le pagine stampate 44-45. Quando c'è:
1. sostituire il PDF;
2. svuotare `missing_ra` in `books.csv` e aggiornare `tav10_last_page`;
3. rieseguire la procedura dalle pagine nuove.
