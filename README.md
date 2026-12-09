# Progetto Catasto — Censimento dell'agricoltura 1961, Tav. 10 per regione agraria

Digitalizzazione, validazione e strutturazione della **Tav. 10** dei fascicoli provinciali del
*1° Censimento generale dell'agricoltura, 15 aprile 1961* (ISTAT, Volume II, *Dati provinciali*): aziende e relativa
superficie per classe di superficie totale, per regione agraria. La **Tav. 1** (totali provinciali per classe) è
digitalizzata come controllo.

## Stato del progetto (dicembre 2026)
| | |
|---|---|
| province digitalizzate | **92** su 92 |
| regioni agrarie nel dataset | **744** su 770 (26 mancano perché il PDF non ha quelle pagine) |
| celle lette due volte (Tav. 10 + Tav. 1) | 35 classi × aziende/superficie per ogni blocco |
| flag di validazione aperti | **0** in tutte le province |
| audit manuale sul PDF | 1.992 celle in 90 province, **0 errori** (Novara e Rovigo: fogli pronti, audit da fare) |
| totale nel dataset | 4.170.485 aziende, 25.678.755,21 ha (Tav. 1 delle 92 province: 4.291.004 aziende, 26.571.897,73 ha) |

La differenza tra dataset e Tav. 1 corrisponde alle 26 regioni agrarie dei PDF incompleti.

## I dati
| file | contenuto |
|---|---|
| `output/dta/tav10_merged.dta` | **dataset nazionale**: 744 righe (una per regione agraria), 76 variabili, Stata 118 |
| `output/dta/tav10_<prov>.dta` | lo stesso, una provincia per file |
| `output/xlsx/tav10_<prov>.xlsx` | lo stesso in Excel; foglio `AVVISO` per le province con PDF incompleto |
| `output/long/tav10_<prov>_long.csv` | formato long, cella per cella: valore stampato, lettura OCR, lettura visiva, esito |
| `output/long/tav1_<prov>_long.csv` | lo stesso per la Tav. 1 |
| `output/long/tav10_<prov>_residuo_ra_mancanti.csv` | solo PDF incompleti: Tav. 1 − RA presenti (dato derivato) |
| `output/validation/validation_<prov>.md`, `output/flags/flags_<prov>.csv` | report di validazione e flag (tutti vuoti) |
| `output/audit/audit_<prov>.xlsx`, `output/audit_results/audit_result_<prov>.md` | fogli di audit manuale compilati ed esiti |

Variabili del dataset (layout "Summary Progetto Catasto §0.4", Figura 3):
1. `provincia`, `reg_agr` (numero della regione agraria), `id` (sigla + numero, es. `TO1`);
2. 35 coppie `az_<classe>` (numero di aziende) e `sup_<classe>` (superficie in ettari, 2 decimali), dalla classe
   `senza_terreno` a `oltre_2500`, più `az_totale` e `sup_totale`. Le 35 classi sono in `config/classes.csv`;
3. `zona` (zona altimetrica: `M` montagna, `C` collina, `P` pianura), `sigla`, `cod_prov` (codice ISTAT, testo a 3
   cifre, es. `"001"`).

Nella stampa il trattino (—) indica zero ed è registrato come 0. I valori sono quelli della colonna TOTALE (tutte le
forme di conduzione).

```stata
use "output/dta/tav10_merged.dta", clear
```

```python
import pandas as pd
df = pd.read_stata("output/dta/tav10_merged.dta")
```

## Copertura e limiti
- **Novara (fascicolo 3) e Rovigo (fascicolo 29)** sono state aggiunte per ultime (dicembre 2026), dai PDF scaricati
  dalla biblioteca digitale ISTAT; l'audit manuale di queste due è ancora da fare.
- **7 PDF incompleti**: mancano pagine della Tav. 10. Le regioni agrarie presenti sono complete e controllate;
  quelle mancanti non compaiono (nessuna riga vuota, nessun valore imputato).

  | provincia | RA presenti | RA mancanti |
  |---|---|---|
  | Aosta | 5–7 | 1–4 |
  | Vicenza | 1–4, 9 | 5–8 |
  | Belluno | 5–6 | 1–4 |
  | Frosinone | 1–8 | 9–10 |
  | Pescara | 5–6 | 1–4 |
  | Taranto | 5 | 1–4 |
  | Matera | 1–4 | 5–8 |

  Dettagli in [`docs/pdf_incompleti.md`](docs/pdf_incompleti.md).
- **Errata-corrige**: 46 fascicoli su 92 hanno un foglietto di correzioni; nessuna correzione riguarda le colonne TOTALE
  della Tav. 10 o della Tav. 1, quindi il dataset non cambia. Elenco in `config/errata.csv`, dettagli in
  [`docs/procedura.md`](docs/procedura.md#errata-corrige).
- **Incoerenze del volume stampato**: in Grosseto e Frosinone alcune somme della stampa non tornano; i dati restano
  quelli stampati nella Tav. 10, e le celle sono elencate in `work/<prov>/source_discrepancies.csv`.

## Come è stato fatto
Ogni blocco (regione agraria o Tav. 1) è stato letto due volte in modo indipendente: una volta dallo strato di testo
del PDF o con OCR (Pass 1), una volta a vista (Pass 2). Ogni cella è poi controllata con:
- il confronto tra le due letture;
- la somma delle 34 classi, che deve dare il TOTALE stampato del blocco;
- la somma delle regioni agrarie, che deve dare la Tav. 1 in ognuna delle 35 righe;
- la plausibilità della superficie media per azienda rispetto alla classe.

Una cella in cui le due letture differiscono è accettata solo se chiude entrambe le somme; altrimenti è riletta su un
ingrandimento della scansione. Infine un audit manuale mirato (20–40 celle per provincia, scelte soprattutto dove
l'OCR aveva sbagliato) ha confrontato i valori con il PDF: 0 errori su 1.992 celle.

Procedura completa in [`docs/procedura.md`](docs/procedura.md).

## Struttura della repository
```
.
├── README.md
├── AGENTS.md                 # manuale operativo per chi (persona o agente AI) riprende il lavoro
├── config/
│   ├── books.csv             # un fascicolo per riga: PDF, pagine di Tav. 10 e Tav. 1, n. di RA, OCR, pagine mancanti
│   ├── classes.csv           # le 35 classi di superficie (limiti in ettari, nomi delle variabili)
│   └── errata.csv            # errata-corrige che toccano Tav. 10 e Tav. 1
├── docs/
│   ├── procedura.md          # metodo, controlli, file di lavoro, casi particolari, errata-corrige
│   ├── province.md           # tabella dei risultati e note per provincia
│   ├── audit_manuale.md      # audit manuale: metodo ed esiti
│   ├── pdf_incompleti.md     # i 7 PDF incompleti; Novara e Rovigo
│   └── pilota_torino.md      # report del pilota (Torino, settembre 2026)
├── output/                   # dataset finali e report (vedi "I dati")
├── pdf_province/             # PDF dei fascicoli (<prov>.pdf); pagine_singole/: copie divise delle scansioni a doppia pagina
├── scripts/                  # pipeline (vedi sotto)
├── work/<prov>/              # trascrizioni: blocks.csv, pass1.csv, pass2.csv, resolutions.csv
└── archivio/                 # file storici non più usati (virtualenv del computer del pilota)
```

Le immagini di lavoro (pagine a 400 DPI, ritagli dei blocchi, ingrandimenti) si rigenerano dagli script e non sono
nella repository. Fa eccezione `work/torino/pages/`: il PDF di Torino non è disponibile e quelle pagine ne sono la
sorgente.

## Riprodurre o aggiungere una provincia
Requisiti: Python 3.10+ e

```bash
pip install pandas numpy pillow openpyxl pymupdf
```

Facoltativi: `poppler-utils` (`pdftoppm`, `pdftotext`) e `tesseract-ocr` con la lingua italiana, per le pagine senza
strato di testo; Stata 17+ solo per `scripts/03_build.do` (lo script Python fa lo stesso).

Per ricostruire i dataset dalle trascrizioni già presenti:

```bash
python3 scripts/02_validate.py Torino
```

```bash
python3 scripts/03_build_python.py Torino
```

```bash
python3 scripts/04_append_dta.py
```

Per una provincia nuova (riga in `config/books.csv`, PDF in `pdf_province/`):

| passo | comando | risultato |
|---|---|---|
| 1 | `python3 scripts/01b_locate_senza_totale.py <Prov>` | localizza i blocchi, ritagli in `work/<prov>/crops/`, `blocks.csv` |
| 2 | `python3 scripts/01c_pass1_ocr.py <Prov>` | Pass 1 dall'OCR in `work/<prov>/pass1.csv` |
| 3 | `python3 scripts/fill_pass2.py <Prov> <BLOCCO> <ra> <zona> < lettura.txt` | Pass 2 (lettura visiva) in `pass2.csv` |
| 4 | `python3 scripts/check_pass.py <Prov> --write` | decide le celle chiuse da entrambe le somme, elenca le altre |
| 5 | `python3 scripts/zoom_senza.py <Prov> <BLOCCO> <classe>` | ingrandimenti per rileggere le celle; esito in `resolutions.csv` |
| 6 | `python3 scripts/02_validate.py <Prov>` | long CSV, flag e report (deve dare 0 flag) |
| 7 | `python3 scripts/03_build_python.py <Prov>` e `04_append_dta.py` | `.dta` e `.xlsx` |
| 8 | `python3 scripts/audit_targeted.py <Prov>`, poi `02_validate.py <Prov> --score` | audit manuale ed esito |

Script di supporto: `split_spreads.py` (scansioni a doppia pagina), `pagesource.py` (testo o OCR delle pagine),
`passfile.py` (formato di `pass1.csv`/`pass2.csv`), `01_render_crop.py` e `zoom.py` (pilota di Torino).

## Fonte
ISTAT, *1° Censimento generale dell'agricoltura, 15 aprile 1961*, Volume II, *Dati provinciali su alcune principali
caratteristiche strutturali delle aziende*, fascicoli provinciali, Roma 1961–1962.
