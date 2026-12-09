# Procedura di digitalizzazione e controllo

Questo documento descrive come sono state digitalizzate la Tav. 10 e la Tav. 1 di ogni fascicolo provinciale, quali
controlli sono stati fatti e come trattare i casi particolari (PDF senza testo, scansioni a doppia pagina, pagine
mancanti, errata-corrige). I risultati per provincia sono in [`province.md`](province.md), l'audit manuale in
[`audit_manuale.md`](audit_manuale.md), i PDF incompleti in [`pdf_incompleti.md`](pdf_incompleti.md).

Il lavoro è partito il 2026-10-01 con l'audit e il rifacimento di Torino, Vercelli, Cuneo, Asti e Alessandria ed è
stato poi esteso a tutte le 92 province. Ogni provincia è stata fatta con la stessa procedura e ha zero flag
di validazione.

## Procedura (identica per tutte le province)
1. `01b_locate_senza_totale.py <Prov>`: localizza i blocchi tra le righe "Senza terreno agrario" e "TOTALE", con
   le colonne TOTALE ricavate dalle intestazioni. Torino non ha il PDF nel repo, quindi si usano le pagine a 400
   DPI già presenti con OCR Tesseract (`pagesource.py`).
2. **Pass 1**: `01c_pass1_ocr.py`, solo dal testo OCR. Le celle illeggibili diventano `?`.
3. **Pass 2**: lettura visiva indipendente dei ritagli `<BLOCCO>_strip.png` (`fill_pass2.py`). I ritagli si
   rigenerano con il passo 1 e non sono conservati nel repository.
4. `check_pass.py <Prov> --write`. Una cella in cui i due pass differiscono viene decisa solo se il valore del
   Pass 2 chiude **sia** la somma del blocco (34 classi = TOTALE) **sia** la somma della Tav. 1 (Σ regioni =
   provincia). Il motivo viene scritto in `work/<prov>/resolutions.csv`. Tutto il resto si rilegge sullo zoom
   (`zoom_senza.py`).
5. `02_validate.py <Prov>`, che deve dare **0 flag**. Solo dopo si eseguono `03_build_python.py` e `04_append_dta.py`.
6. `audit_targeted.py <Prov>`: foglio di audit manuale mirato (20–40 celle), controllato a mano sul PDF e valutato
   con `02_validate.py <Prov> --score`. Vedi [`audit_manuale.md`](audit_manuale.md).

## Controlli
Per ogni cella (classe × aziende/superficie, colonna TOTALE) `02_validate.py` verifica:
- **concordanza dei due pass** (Pass 1 OCR e Pass 2 visivo), salvo le celle decise in `resolutions.csv`;
- **somma del blocco**: Σ delle classi 1–34 = TOTALE stampato (aziende esatte, superficie con tolleranza 0,005 ha);
- **somma provinciale**: Σ delle regioni agrarie = Tav. 1, per ognuna delle 35 righe;
- **plausibilità**: la superficie media per azienda cade dentro i limiti della classe; "Senza terreno agrario" ha
  superficie zero; aziende = 0 se e solo se superficie = 0.

Una cella sbagliata sopravvive solo se altri errori la compensano esattamente sia nella somma del blocco sia nella
somma della Tav. 1.

## File di lavoro (`work/<prov>/`)
| file | contenuto |
|---|---|
| `blocks.csv` | un blocco per riga (RA01…, TAV1): pagina del PDF, posizione e geometria delle colonne TOTALE |
| `pass1.csv` | Pass 1 (OCR): colonne `block, class_code, label, az_totale, sup_totale`; per ogni blocco due righe di titolo (`ra_num`, `zona`) e le 35 classi, valori come stampati (formato in `scripts/passfile.py`) |
| `pass2.csv` | Pass 2 (lettura visiva), stesso formato |
| `resolutions.csv` | celle in cui i due pass differivano, con il valore deciso e il motivo (somme, zoom, somma di riga) |
| `source_discrepancies.csv` | solo Grosseto e Frosinone: incoerenze del volume stampato, verificate cella per cella |

Le immagini (`pages/` a 400 DPI, `crops/`, `zoom/`) e la cache OCR (`ocr/`) si rigenerano dagli script e sono
escluse dal repository (`.gitignore`). Fa eccezione `work/torino/pages/`: `torino.pdf` non è nel repository e quelle
pagine sono la sorgente di Torino.

Fino al 2026-12 pass1 e pass2 erano un file per blocco (`pass1/RA01.csv`, …); sono stati uniti in un file per
provincia senza cambiare alcun valore (le validazioni rigenerate sono identiche byte per byte).

## Casi particolari
### Blocchi difficili da localizzare (es. Alessandria)
- `01b_locate_senza_totale.py` localizza ogni blocco tra la riga "Senza terreno agrario" e la riga "TOTALE" (match
  fuzzy sull'OCR; se "Senza" manca, TOTALE − 300 pt), ricava le colonne TOTALE dalle intestazioni
  "Aziende"/"Superficie" e scrive ritagli, `blocks.csv` (con la geometria delle colonne) e i blocchi vuoti di
  `pass1.csv`/`pass2.csv`. `01_render_crop.py`, usato per il pilota di Torino, resta come modulo di supporto.
- `zoom_senza.py <Prov> <BLOCCO> <classe> [...]`: ingrandimento di una riga (colonne TOTALE) più la riga intera con
  le 4 forme di conduzione, per risolvere le celle e, dove il margine della scansione è tagliato, ricostruire il
  TOTALE come somma di riga.
- `resolutions.csv` accetta anche `var = ra_num / zona` (class_code vuoto) per i titoli dei blocchi.
- `source_discrepancies.csv` (colonne `check,block,class_code,var,note`): incoerenze presenti nel volume stampato
  (es. Grosseto, classi 19-20: Σ RA ≠ Tav. 1). `02_validate.py` le riporta in una sezione a parte del report e non
  come flag aperti; i dati restano quelli stampati nella Tav. 10.

### PDF senza strato di testo
`config/books.csv`, colonna `ocr`:
- `tesseract`: OCR con Tesseract sulle pagine a 400 DPI per tutto il fascicolo. Lo stesso succede in automatico per
  le pagine che non hanno uno strato di testo.
- `tesseract:<pagina>[@<psm>];...` (es. `tesseract:43@6;44` per Enna): solo quelle pagine; `@<psm>` imposta la
  segmentazione Tesseract (default psm 11) quando con psm 11 le intestazioni delle colonne vanno perse.

### Scansioni a doppia pagina (Trapani, Messina, Caltanissetta, Enna, Ragusa, Siracusa)
Ogni pagina del PDF contiene due pagine stampate affiancate. `split_spreads.py` divide ogni pagina in due (pagina p →
pagine 2p−1 e 2p) mantenendo lo strato di testo; le copie divise (rigenerate da `scripts/scarica_pdf.py`) sono in `pdf_province/pagine_singole/` e
`books.csv` punta a quelle (i numeri di pagina si riferiscono alla copia divisa):

    python3 scripts/split_spreads.py pdf_province/trapani.pdf pdf_province/pagine_singole/trapani_pagine.pdf

Una doppia pagina scansionata ruotata di 90° (pagina PDF verticale, Siracusa p. 22) si raddrizza con
`--rotate <pagina>`.

### PDF con pagine mancanti
`books.csv`, colonna `missing_ra` (es. `1;2;3;4`): regioni agrarie le cui pagine mancano dal PDF. I blocchi trovati
vengono numerati saltando quelle RA. `check_pass.py` non decide nessuna cella, perché la somma con la Tav. 1 non può
chiudere, quindi tutto si rilegge sullo zoom. `02_validate.py` sostituisce Σ RA = Tav. 1 con il controllo sul residuo
(Tav. 1 − RA presenti) e lo scrive in `output/long/tav10_<prov>_residuo_ra_mancanti.csv`. `03_build_python.py`
aggiunge all'xlsx un foglio `AVVISO` con il testo della colonna `note`. Dettagli in
[`pdf_incompleti.md`](pdf_incompleti.md).

## Errata-corrige
Molti fascicoli hanno un foglietto di errata-corrige incollato sulla copertina o sulla seconda pagina. Il 2026-12-08
sono state controllate le prime pagine di tutti gli 89 PDF (OCR anche sulle pagine ruotate, poi lettura a vista di
ogni foglietto trovato).
- **46 fascicoli hanno un foglietto** (45 PDF più Torino, registrato nel pilota). La pagina del PDF è nella colonna
  `errata_page` di `config/books.csv`; per le scansioni a doppia pagina si riferisce alla copia divisa. Negli altri
  44 PDF non è stato trovato nessun foglietto, e nemmeno in quelli di Novara e Rovigo (aggiunti il 2026-12-09).
- Quasi tutte le correzioni riguardano le Tav. 2–9 e 11, fuori dal progetto.
- Le correzioni che toccano la Tav. 10 o la Tav. 1 sono 6 e sono registrate in `config/errata.csv`: Torino (Tav. 10
  RA 16), Sondrio, Verona e Catanzaro (Tav. 10), Vercelli e Campobasso (Tav. 1). Riguardano tutte colonne di forma di
  conduzione, **nessuna le colonne TOTALE** che formano il dataset, che quindi non cambia. Dove è verificabile, il
  TOTALE stampato è già coerente con il valore corretto: Verona RA 9, "Senza terreno agrario", 10 + 9 = 19 aziende;
  Vercelli Tav. 1, classe 0,11–0,20, 2.842 + 760 = 3.602 aziende.

## Confronto con la revisione manuale (`tav10_merged_5.dta`: Asti, Cuneo fino a CN11)
Restano 38 celle di Asti e 161 di Cuneo diverse dalla revisione manuale.
- In quel file chiudono con il TOTALE solo 3 somme di blocco su 10 per Asti e 14 su 22 per Cuneo (CN1–CN11).
- I valori di questa revisione chiudono **tutte** le somme di blocco e di Tav. 1.

Esempi:
- **CN3.** La somma delle classi fa 2.905 e il TOTALE stampato è 2.905; nel file manuale c'è 2.995.
- **CN6.** Dalla classe 23 in poi il file manuale ha i valori slittati di una riga; il TOTALE stampato è 6.416.
- **AT1.** Il TOTALE aziende stampato è 8.531, non 8.522. Le classi 26–27 sono `3 / 172,95` e `— / —`.
- **AT5.** Le classi 16–25 sono slittate di una riga nel file manuale.

## Cosa non andava nei dati precedenti (Vercelli, Cuneo, Asti)
- **Nessuna doppia lettura reale.** `scripts/transcribe_<prov>.py` scriveva gli stessi valori in `pass1/` e in
  `pass2/`, quindi il 100% di accordo tra i due pass non dimostrava nulla.
- **Validazione ignorata.** I `.dta` erano stati costruiti con 873 (Vercelli), 1.419 (Cuneo) e 376 (Asti) flag
  aperti. In nessun blocco la somma delle classi coincideva con il TOTALE stampato.
- **Errori tipici.**
  - Colonne o righe slittate. In Asti RA01 la superficie era spostata di una riga dalla classe 4 in poi.
  - Totali letti come 0, oppure NaN.
  - Cifre sbagliate, per esempio CN3 TOTALE aziende 2.995 invece di 2.905, e CN6 8.418 invece di 6.416.
  - Separatori malformati (`27,,50`, `12,136,05`).
- **Torino** (pilota del 2026-09): i valori erano già corretti. Il rifacimento indipendente coincide cella per
  cella con il `.dta` precedente (0 differenze).
