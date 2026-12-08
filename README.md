# Progetto Catasto — Digitalizzazione Censimento Agricoltura 1961 (Tav. 10 & Tav. 1)

> ⚠️ **Valle d'Aosta — PDF INCOMPLETO.** In `pdf_province/aosta.pdf` mancano le pagine stampate 32–33
> (Tav. 10, regioni agrarie 1–4). Sono digitalizzate solo le RA 5–7 e la Tav. 1. Dettagli in
> [`docs/aosta_pdf_incompleto.md`](docs/aosta_pdf_incompleto.md).

> ⚠️ **Frosinone — PDF INCOMPLETO.** In `pdf_province/frosinone.pdf` mancano le pagine stampate 44–45
> (Tav. 10, regioni agrarie 9–10). Sono digitalizzate le RA 1–8 e la Tav. 1. Dettagli in
> [`docs/frosinone_pdf_incompleto.md`](docs/frosinone_pdf_incompleto.md).

> ⚠️ **Pescara — PDF INCOMPLETO.** In `pdf_province/pescara.pdf` mancano le pagine stampate 40–41
> (Tav. 10, regioni agrarie 1–4). Sono digitalizzate solo le RA 5–6 e la Tav. 1. Dettagli in
> [`docs/pescara_pdf_incompleto.md`](docs/pescara_pdf_incompleto.md).

> ⚠️ **Taranto — PDF INCOMPLETO.** In `pdf_province/taranto.pdf` mancano le pagine stampate 40–41
> (Tav. 10, regioni agrarie 1–4). Sono digitalizzate solo la RA 5 e la Tav. 1. Dettagli in
> [`docs/taranto_pdf_incompleto.md`](docs/taranto_pdf_incompleto.md).

> ⚠️ **Matera — PDF INCOMPLETO.** In `pdf_province/matera.pdf` mancano le pagine stampate 44–45
> (Tav. 10, regioni agrarie 5–8). Sono digitalizzate solo le RA 1–4 e la Tav. 1. Dettagli in
> [`docs/matera_pdf_incompleto.md`](docs/matera_pdf_incompleto.md).

> ⚠️ **Vicenza — PDF INCOMPLETO.** In `pdf_province/vicenza.pdf` mancano le pagine stampate 44–45
> (Tav. 10, regioni agrarie 5–8). Sono digitalizzate le RA 1–4, la RA 9 e la Tav. 1. Dettagli in
> [`docs/vicenza_pdf_incompleto.md`](docs/vicenza_pdf_incompleto.md).

> ⚠️ **Belluno — PDF INCOMPLETO.** In `pdf_province/belluno.pdf` mancano le pagine stampate 32–33
> (Tav. 10, regioni agrarie 1–4). Sono digitalizzate solo le RA 5–6 e la Tav. 1. Dettagli in
> [`docs/belluno_pdf_incompleto.md`](docs/belluno_pdf_incompleto.md).

> ⚠️ **Novara e Rovigo — NON DIGITALIZZATE.** I fascicoli 3 (Novara) e 29 (Rovigo) non sono in `pdf_province/` e
> non hanno una riga in `config/books.csv`: il dataset copre 90 delle 92 province del 1961.

> ⚠️ **File del pilota di Torino nella radice — da non usare, da non cancellare.** `activate*`, `activate_this.py`,
> `deactivate.bat`, `pydoc.bat`, `f2py`, `numpy-config`, `python`, `python3`, `python3.13` sono il virtualenv del
> computer su cui è stata fatta la prima digitalizzazione (Torino), fuori da questo GitHub: contengono percorsi macOS
> (`/Users/gianluca/...`) e non funzionano su altre macchine. Restano come riferimento della linea guida originale.
> Per lo stesso motivo `torino.pdf` non è nel repo. Dettagli in `AGENTS.md` §6.4.

Progetto per la digitalizzazione, la validazione e la strutturazione dei dati relativi al 1° Censimento Generale dell'Agricoltura ISTAT del 15 aprile 1961 (Volume II, fascicoli provinciali).

---

## Struttura del Progetto

```
.
├── config/                  # File di configurazione
│   ├── books.csv            # Mappatura dei fascicoli provinciali e pagine del PDF
│   ├── classes.csv          # Mappatura delle 35 classi di superficie e totale
│   └── errata.csv           # Registro delle correzioni errata-corrige ISTAT
├── docs/                    # Documentazione di dettaglio e report
│   ├── audit_2026-10.md     # Procedura, risultati e note per provincia, audit manuale
│   ├── pilot_report_torino.md # Report pilota per la provincia di Torino
│   └── <prov>_pdf_incompleto.md # Province con pagine della Tav. 10 mancanti nel PDF
├── output/                  # Datasets finali validati e report, una sottocartella per tipo di file
│   ├── dta/                 # tav10_<prov>.dta e tav10_merged.dta (Stata)
│   ├── xlsx/                # tav10_<prov>.xlsx (tavole digitalizzate in Excel)
│   ├── long/                # tav10_<prov>_long.csv, tav1_<prov>_long.csv (formato long, cella per cella)
│   ├── validation/          # validation_<prov>.md (report di validazione)
│   ├── flags/               # flags_<prov>.csv (anomalie segnalate dalla validazione)
│   ├── audit/               # audit_<prov>.xlsx (fogli di audit manuale mirato, 20–40 celle)
│   └── audit_results/       # audit_result_<prov>.md (esito dell'audit compilato)
├── pdf_province/            # PDF dei fascicoli provinciali (<prov>.pdf)
├── scripts/                 # Script di elaborazione e validazione
│   ├── 01_render_crop.py    # Rendering PDF e ritaglio blocchi/colonne (pilota; usato anche come modulo)
│   ├── 01b_locate_senza_totale.py # Localizzazione blocchi tra "Senza terreno agrario" e "TOTALE"
│   ├── 01c_pass1_ocr.py     # Pass 1 dal testo OCR del PDF
│   ├── pagesource.py        # Testo e immagini delle pagine (strato di testo o Tesseract)
│   ├── split_spreads.py     # Divisione dei PDF scansionati a doppia pagina
│   ├── fill_pass2.py        # Scrittura del Pass 2 dalla lettura visiva
│   ├── check_pass.py        # Controllo somme del Pass 2 e risoluzione delle celle discordanti
│   ├── zoom.py, zoom_senza.py # Crop ingranditi di una riga per il ricontrollo
│   ├── 02_validate.py       # Validazione, controllo aritmetico e generazione dati
│   ├── audit_targeted.py    # Foglio di audit manuale mirato
│   ├── 03_build_python.py   # Costruzione di .dta e .xlsx (senza Stata)
│   ├── 03_build.do          # Stata script per la costruzione del dataset finale
│   ├── 04_append_dta.py     # Unione dei .dta provinciali in tav10_merged.dta
│   └── fill_template.py     # Helper per compilare un template CSV da stdin
└── work/                    # Workspace per file temporanei e trascrizioni per provincia
    └── torino/
        ├── blocks.csv       # Indice blocchi e coordinate pagine
        ├── resolutions.csv  # Risoluzione anomalie di lettura/ambiguità
        ├── pass1/           # Prima lettura trascrizione per blocco (RA01..RA17, TAV1)
        ├── pass2/           # Seconda lettura indipendente per blocco
        ├── crops/           # Immagini ritagliate per ciascun blocco (_full.png, _strip.png)
        └── pages/           # Immagini renderizzate ad alta risoluzione delle pagine PDF
```

---

## Workflow e Funzionamento

1. **Estrazione e Ritaglio Immagini (`scripts/01_render_crop.py`)**:
   - Renderizza le pagine del fascicolo PDF ad alta risoluzione (400 DPI).
   - Identifica automaticamente i blocchi delle **Regioni Agrarie** (Tav. 10) e della **Tavola Provinciale (Tav. 1)**.
   - Crea due immagini per ciascun blocco: `<BLOCK>_full.png` (blocco completo) e `<BLOCK>_strip.png` (colonna classi affiancata alle colonne TOTALE).
   - Genera i file di trascrizione CSV vuoti per i due passaggi di lettura.

2. **Trascrizione in Doppia Lettura Indipendente**:
   - I dati vengono trascritti due volte in modo indipendente (`work/<prov>/pass1/` e `work/<prov>/pass2/`).

3. **Validazione e Controlli Aritmetici (`scripts/02_validate.py`)**:
   - **Confronto Tra Passaggi**: verifica la concordanza cella per cella tra la prima e la seconda lettura.
   - **Somma per Blocco**: verifica che la somma delle 34 classi sia uguale al valore stampato nella riga `TOTALE` (per aziende e superficie).
   - **Somma Provinciale**: verifica che la somma di tutte le Regioni Agrarie per classe corrisponda alla Tavola 1 provinciale.
   - **Controlli di Plausibilità**: verifica che la superficie media per azienda sia compresa negli intervalli specificati dalla classe di ettari.
   - **Gestione Anomalie e Risoluzioni**: registra eventuali discordanze in `work/<prov>/resolutions.csv` dopo ricontrollo visivo (tramite `scripts/zoom.py`).
   - Genera i file di output in `output/` e il report di validazione (`output/validation/validation_torino.md`).

4. **Generazione Dataset Finale (`scripts/03_build.do`)**:
   - Costruisce i dataset finali in formato Excel (`output/xlsx/tav10_<prov>.xlsx`) e Stata (`output/dta/tav10_<prov>.dta`) nel formato standard "Summary Progetto Catasto" §0.4.

---

## Script Pronti da Eseguire

I seguenti script sorgente Python si trovano nella cartella `scripts/` e sono pronti all'uso:

- **`python3 scripts/02_validate.py Torino`**:
  Esegue il controllo di validazione completo per la provincia di Torino, esegue le verifiche aritmetiche e genera i dataset validati in `output/`.
- **`python3 scripts/audit_targeted.py Torino`**:
  Genera il foglio di audit manuale mirato (`output/audit/audit_torino.xlsx`): 2 celle per blocco (20–40 in tutto), circa 3/4 scelte dove l'OCR ha avuto problemi (zoom/somma di riga, OCR diverso, OCR illeggibile) e 1/4 a caso tra le celle concordi, come controllo. La colonna "motivo" dice perché ogni cella è stata scelta.
- **`python3 scripts/02_validate.py Torino --score`**:
  Calcola l'esito dell'audit manuale compilato (`output/audit_results/audit_result_torino.md`), diviso per motivo di selezione.
- `python3 scripts/02_validate.py Torino --audit` genera ancora il vecchio foglio casuale di 200 celle; non è più usato.
- **`python3 scripts/zoom.py Torino RA02 20`**:
  Genera un ritaglio ad alta definizione per una singola riga/cella di una regione agraria in `work/torino/zoom/` per il controllo visivo.
- **`python3 scripts/01_render_crop.py Torino`**:
  Richiede il PDF provinciale (`torino.pdf`) per effettuare il rendering e il ritaglio iniziale dei blocchi ed estrarre le pagine.

---

## Libri dove `01_render_crop.py` fallisce (es. Alessandria)

- **`python3 scripts/01b_locate_senza_totale.py Alessandria`**: localizza ogni blocco tra la riga "Senza terreno agrario" e la riga "TOTALE" (match fuzzy sull'OCR; fallback TOTALE − 300 pt se "Senza" manca), ricava le colonne TOTALE dalle intestazioni "Aziende"/"Superficie" e scrive crop, `blocks.csv` (con la geometria delle colonne) e template.
- **`python3 scripts/01c_pass1_ocr.py Alessandria`**: Pass 1 dal testo OCR del PDF (`pdftotext -bbox`); celle illeggibili → `?`.
- **`python3 scripts/fill_pass2.py Alessandria RA01 1 M < lettura.txt`**: scrive il Pass 2 da una lettura visiva indipendente della strip.
- **`python3 scripts/zoom_senza.py Alessandria RA08 12 13`**: zoom di una riga (colonne TOTALE) più la riga intera con le 4 forme di conduzione, per risolvere le celle e, dove il margine della scansione è tagliato, ricostruire il TOTALE come somma di riga.
- `work/<prov>/resolutions.csv` accetta anche `var = ra_num / zona` (class_code vuoto) per i titoli dei blocchi.
- `work/<prov>/source_discrepancies.csv` (colonne `check,block,class_code,var,note`): incoerenze presenti nel volume
  stampato, verificate cella per cella sullo zoom (es. Grosseto, classi 19-20: Σ RA ≠ Tav. 1). `02_validate.py` le
  riporta in una sezione a parte del report e non come flag aperti; i dati restano quelli stampati nella Tav. 10.
- **`python3 scripts/check_pass.py Alessandria --write`**: controlla le somme del Pass 2 e decide le celle in disaccordo il cui valore chiude sia la somma del blocco sia quella della Tav. 1 (motivo scritto in `resolutions.csv`); elenca le celle da rileggere sullo zoom.
- `scripts/pagesource.py`: se il PDF non è nel repo (Torino) usa le pagine già renderizzate in `work/<prov>/pages/` con OCR Tesseract (`apt-get install tesseract-ocr`).
- Procedura completa e risultati dell'audit di ottobre 2026: `docs/audit_2026-10.md`.

## Libri scansionati a doppia pagina (es. Trapani)

- `pdf_province/trapani.pdf` ha 23 pagine orizzontali, ognuna con due pagine stampate affiancate. **`python3 scripts/split_spreads.py pdf_province/trapani.pdf work/trapani/trapani_pagine.pdf`** divide ogni pagina in due (pagina p → pagine 2p−1 e 2p) mantenendo lo strato di testo; in `config/books.csv` la colonna `pdf` punta alla copia divisa e i numeri di pagina si riferiscono a quella. Lo stesso per Messina (`pdf_province/messina.pdf`, 26 pagine → `work/messina/messina_pagine.pdf`, 52 pagine), Caltanissetta, Enna, Ragusa e Siracusa (23 → 46 pagine). Una doppia pagina scansionata ruotata di 90° (pagina PDF verticale, Siracusa p. 22) si raddrizza con `--rotate <pagina>`.

## Libri incompleti o senza livello di testo (es. Aosta)

- `config/books.csv`, colonna `missing_ra` (es. `1;2;3;4`): RA le cui pagine mancano dal PDF. I blocchi
  trovati vengono numerati saltando quelle RA. `check_pass.py` non decide nessuna cella, perché la somma con la
  Tav. 1 non può chiudere, quindi tutto si rilegge sullo zoom. `02_validate.py` sostituisce Σ RA = Tav. 1 con il
  controllo sul residuo (Tav. 1 − RA presenti) e lo scrive in `output/long/tav10_<prov>_residuo_ra_mancanti.csv`.
  `03_build_python.py` aggiunge all'xlsx un foglio `AVVISO`. La colonna `note` contiene il testo dell'avviso.
- `config/books.csv`, colonna `ocr` = `tesseract`: OCR con Tesseract sulle pagine a 400 DPI invece del livello di
  testo del PDF. Lo stesso succede in automatico per le pagine che non hanno un livello di testo.
  Con `<pagina>@<psm>` (es. `tesseract:43@6;44` per Enna) quella pagina usa la segmentazione Tesseract indicata invece
  di quella di default (psm 11), quando con psm 11 le intestazioni delle colonne vanno perse.
