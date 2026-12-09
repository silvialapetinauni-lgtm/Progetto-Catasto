# AGENTS.md — Progetto Catasto Instruction Manual

This document serves as the operational guide and technical standard for AI agents (e.g., Claude, Jules) and developers working on **Progetto Catasto**. It describes the core goals, environment setup, execution workflows, business logic, codebase architecture, and known edge cases required to autonomously digitize, validate, and structure data from the 1st ISTAT General Agricultural Census of April 15, 1961 (Volume II provincial fascicles).

---

## 1. Project Purpose & Context

### 1.1 Core Goal
The primary objective of Progetto Catasto is the high-fidelity digitization and verification of historical agricultural census data from the 1961 ISTAT publication (*1° Censimento Generale dell'Agricoltura - 15 Aprile 1961, Vol. II, Fascicoli Provinciali*).

The project specifically targets:
- **Tavola 10 (Tav. 10):** *Aziende e relativa superficie per classe di superficie totale, secondo la forma di conduzione e il titolo di possesso del terreno (per Regione Agraria)*.
- **Tavola 1 (Tav. 1):** Provincial summary table (*Tavola Provinciale*) containing aggregate totals per farm size class for cross-validation across all Regioni Agrarie in a province.

### 1.2 Target Outcomes
For each processed province (identified by its name and 3-digit ISTAT code):
1. **Long Validation Datasets:** `output/long/tav10_<prov>_long.csv` and `output/long/tav1_<prov>_long.csv` containing cell-by-cell double-pass transcriptions, parsed values, and status flags.
2. **Final Provincial Stata Datasets:** `output/dta/tav10_<prov>.dta` formatted in Stata 17 (version 118) following the **Summary Progetto Catasto §0.4 (Figure 3)** specification: 1 row per Regione Agraria, 76 variables.
3. **Final Provincial Excel Workbooks:** `output/xlsx/tav10_<prov>.xlsx` containing formatted tables with variable labels.
4. **Validation Reports & Flags:** `output/validation/validation_<prov>.md` and `output/flags/flags_<prov>.csv` logging all arithmetic, plausibility, and pass-disagreement checks.
5. **Human Audit Sheets:** `output/audit/audit_<prov>.xlsx` (targeted sample of 20–40 cells from `scripts/audit_targeted.py`) and `output/audit_results/audit_result_<prov>.md` (results by selection reason, from `02_validate.py --score`).
6. **Merged Dataset:** `dataset completo.dta` (repository root) combining all provincial Stata datasets into a single national file.

---

## 2. Environment & Prerequisites

### 2.1 Language & Dependencies
- **Python Version:** Python 3.10+ (tested on Python 3.13)
- **Python Packages:**
  - `pandas` (data manipulation and Stata/Excel I/O)
  - `numpy` (array processing for vertical rule detection in image analysis)
  - `pillow` (PIL - image manipulation and cropping)
  - `openpyxl` (Excel sheet creation, formatting, and data validation rules)
  - `pymupdf` (`fitz` - PDF rendering fallback and word position extraction)
- **System / CLI Tools:**
  - `poppler-utils` (`pdftotext`, `pdftoppm`) — required for high-resolution 400 DPI rendering and fast XML bounding-box text extraction. If absent, `pymupdf` fallback is automatically used.
- **Optional External Software:**
  - **Stata v17+**: optional. Script `scripts/03_build.do` can be executed in Stata, but Python script `scripts/03_build_python.py` reproduces the exact layout natively without requiring Stata.

### 2.2 Environment Setup Commands

```bash
# The virtualenv files of the original Torino pilot computer are kept in archivio/ only as
# historical reference (see §6.4). Install the required dependencies via pip instead:
pip install pandas numpy pillow openpyxl pymupdf
```

### 2.3 Required Files & Configuration
- `config/books.csv`: Index mapping provincial fascicles to PDF locations, page ranges for Tav. 10 and Tav. 1, total Regioni Agrarie count (`n_ra`), and ISTAT codes. Optional columns: `ocr` (`tesseract` for the whole book, or `tesseract:<page>[@<psm>];...` for single pages), `missing_ra` (RAs whose pages are missing from the PDF, e.g. `1;2;3;4`) and `note` (warning text, e.g. for incomplete PDFs). Page numbers are PDF page indices (of the split copy for double-page scans).
- `config/classes.csv`: Standard definition of all 35 farm size classes (1 to 34 size classes + class 35 TOTALE), lower/upper hectare bounds, variable suffixes, and Excel headers.
  Column `errata_page`: PDF page of the errata-corrige slip, where the fascicle has one (46 do).
- `config/errata.csv`: ISTAT errata-corrige corrections that touch Tav. 10 or Tav. 1 (all other corrections concern tables outside the project). See `docs/procedura.md`, section "Errata-corrige".
- Source PDFs: not in the repository. `pdf_province/fonti.csv` gives for each province the ISTAT link, the local file `pdf_province/<prov>.pdf`, its SHA-256 and, for double-page scans, the split copy `pdf_province/pagine_singole/<prov>_pagine.pdf` read by the scripts. Download them with `python3 scripts/scarica_pdf.py [<Prov> ...]` (checks the SHA-256, rebuilds the split copies). They are ignored by git: never commit PDFs. A new province needs a row in `fonti.csv` too.

---

## 3. Step-by-Step Execution Workflow

To process a new or existing province end-to-end, execute the following commands in sequence:

### Step 0: Download the PDFs
The PDFs are not in the repository. Download them (all, or only the provinces needed) before any step that reads them:
```bash
python3 scripts/scarica_pdf.py [<Provincia> ...]
```
Steps 4, 7 and 8 work from the transcriptions alone and do not need the PDFs.

### Step 1: Configure Book Metadata (`config/books.csv`)
Ensure `config/books.csv` contains an entry for the province:
```csv
provincia,sigla,cod_prov,fascicolo,pdf,tav10_first_page,tav10_last_page,tav1_page,n_ra,errata_page,ocr,missing_ra,note
Vercelli,VC,002,2,pdf_province/vercelli.pdf,31,35,10,10,2,,,
Bergamo,BG,016,16,pdf_province/bergamo.pdf,43,47,12,10,,tesseract:44;46;47,,
Enna,EN,086,86,pdf_province/pagine_singole/enna_pagine.pdf,43,44,14,4,2,tesseract:43@6;44;14@6,,"PDF a doppia pagina: ..."
```
Add the province to `pdf_province/fonti.csv` too (ISTAT link, local file, SHA-256 of the downloaded file).
For a PDF scanned as two-page spreads (two printed pages on one landscape PDF page), first split it with
`python3 scripts/split_spreads.py pdf_province/<prov>.pdf pdf_province/pagine_singole/<prov>_pagine.pdf [--rotate <pages>]` and point
`pdf` at the split copy.

### Step 2: PDF Page Rendering & Image Cropping
Run `01b_locate_senza_totale.py` to render pages at 400 DPI, locate each block between the "Senza terreno agrario" and "TOTALE" rows, create full-block and strip crops, and generate template CSV files (`01_render_crop.py`, used for the Torino pilot, is kept as a helper module):
```bash
python3 scripts/01b_locate_senza_totale.py <Provincia>
# Example: python3 scripts/01b_locate_senza_totale.py Vercelli
```
*Outputs generated:*
- High-res page renders in `work/<provincia>/pages/p*.png` (regenerable, ignored by git; only `work/torino/pages/` is tracked, because `torino.pdf` is not in the repository)
- Block crops in `work/<provincia>/crops/<BLOCK>_full.png` and `<BLOCK>_strip.png` (regenerable, ignored by git)
- Block index coordinates in `work/<provincia>/blocks.csv`
- Empty blocks in `work/<provincia>/pass1.csv` and `work/<provincia>/pass2.csv` (blocks already filled are kept)

### Step 3: Double Independent Transcription
Transcribe data twice independently into CSV format:
- **Pass 1 (`work/<provincia>/pass1.csv`):** `python3 scripts/01c_pass1_ocr.py <Provincia>`, from the PDF text layer or Tesseract OCR only; unreadable cells become `?`.
- **Pass 2 (`work/<provincia>/pass2.csv`):** independent visual reading of `<BLOCK>_strip.png`, written with `python3 scripts/fill_pass2.py <Provincia> <BLOCK> <ra_num> <zona> < reading.txt` (35 lines "az sup").
- Then `python3 scripts/check_pass.py <Provincia> --write`: a cell where the passes differ is decided only if the Pass 2 value closes both the block sum and the Tav. 1 sum (reason logged in `resolutions.csv`); everything else is listed for a zoomed re-read (Step 5).

*Pass file structure (one file per province and pass, blocks one after the other; read/written by `scripts/passfile.py`):*
```csv
block,class_code,label,az_totale,sup_totale
RA01,ra_num,numero regione agraria,1,1
RA01,zona,M / C / P,M,M
RA01,1,Senza terreno agrario,2,—
RA01,2,"fino a 0,10",31,"2,47"
...
RA01,35,TOTALE,1.451,"1.451,79"
RA02,ra_num,numero regione agraria,2,2
...
TAV1,35,TOTALE,...
```

### Step 4: Validation & Arithmetic Checking
Run `02_validate.py` to compare Pass 1 vs Pass 2, perform arithmetic verification, check plausibility, and produce validation outputs:
```bash
python3 scripts/02_validate.py <Provincia>
# Example: python3 scripts/02_validate.py Vercelli
```
*Outputs generated:*
- `output/long/tav10_<prov>_long.csv` (long dataset for Tav. 10)
- `output/long/tav1_<prov>_long.csv` (long dataset for Tav. 1)
- `output/flags/flags_<prov>.csv` (flagged anomalies and disagreements)
- `output/validation/validation_<prov>.md` (summary validation report)

### Step 5: Resolving Disagreements & Flagged Anomalies
If `flags_<prov>.csv` contains pass disagreements or sum errors:
1. Generate high-definition zoomed crops for cell re-reading:
   ```bash
   python3 scripts/zoom_senza.py <Provincia> <BLOCK> <class_code> [<class_code> ...]
   # Example: python3 scripts/zoom_senza.py Alessandria RA08 12 13
   ```
2. Inspect the images generated in `work/<provincia>/zoom/` (`<BLOCK>_c<class_code>.png` and `_row.png`, the whole row with the four conduction columns: where the scan cuts the Totale column, the Totale is their sum).
3. Log the confirmed value in `work/<provincia>/resolutions.csv`:
   ```csv
   block,class_code,var,value_raw,note
   RA02,20,sup,"643,97",broken 9 stroke resolved via zoom
   ```
4. Re-run validation: `python3 scripts/02_validate.py <Provincia>`.

### Step 6: Human Quality Audit (Targeted Sample)
1. Generate the audit sheet:
   ```bash
   python3 scripts/audit_targeted.py <Provincia>
   ```
   *Creates `output/audit/audit_<prov>.xlsx`: 2 cells per block (20–40 in all), about 3/4 where the OCR had problems and 1/4 random controls; column "motivo" gives the reason.*
2. Human verifier checks the sampled cells against PDF source pages and fills column `corretto? (si/no)` and `valore corretto (se no)`.
3. Score the audit results:
   ```bash
   python3 scripts/02_validate.py <Provincia> --score
   ```
   *Generates `output/audit_results/audit_result_<prov>.md`.*

### Step 7: Build Final Provincial Datasets
Generate the Stata `.dta` dataset and Excel spreadsheet:
```bash
python3 scripts/03_build_python.py <Provincia>
# Or via Stata: do scripts/03_build.do <Provincia>
```
*Outputs generated:*
- `output/dta/tav10_<prov>.dta`
- `output/xlsx/tav10_<prov>.xlsx`

### Step 8: Append Provincial Datasets into Merged File
Combine all provincial `.dta` files into the aggregate national file:
```bash
python3 scripts/04_append_dta.py
```
*Output generated:*
- `dataset completo.dta`

---

## 4. Technical Logic & Rules

### 4.1 Number Formatting & Parsing Rules
- **Italian Delimiters:**
  - Thousands separator: `.` (e.g. `1.451`)
  - Decimal separator: `,` (e.g. `1.451,79`)
- **Zero Representation:** Printed dashes (`—`, `-`, `–`, `−`) denote `0` (zero farms / zero hectares).
- **Unreadable Digits:** Represented by `?` in transcription passes, triggering an `unparseable` flag during validation.
- **Data Types:**
  - `az` (Aziende): Integer count of farms.
  - `sup` (Superficie): Floating point area in hectares (2 decimal places precision, tolerance `TOL = 0.005`).

### 4.2 Mathematical & Plausibility Checks (`02_validate.py`)
1. **Double Pass Agreement:** `pass1` raw string must match `pass2` raw string for every cell.
2. **Within-Block Sum Check (Column Check):**
   $$\sum_{c=1}^{34} \text{az}_c = \text{az}_{35} \quad \text{and} \quad \left| \sum_{c=1}^{34} \text{sup}_c - \text{sup}_{35} \right| \le 0.005$$
3. **Across-Block Sum Check (Row / Provincial Check):**
   For each class $c \in [1, 35]$ across all $N$ Regioni Agrarie in the province:
   $$\sum_{r=1}^{N} \text{az}_{r,c} = \text{az}_{\text{TAV1}, c} \quad \text{and} \quad \left| \sum_{r=1}^{N} \text{sup}_{r,c} - \text{sup}_{\text{TAV1}, c} \right| \le 0.005$$
4. **Plausibility Check (Mean Farm Size Bounds):**
   For all classes $c \in [2, 34]$ where $\text{az} > 0$:
   $$\text{lower\_ha} - 0.005 \le \frac{\text{sup}}{\text{az}} \le \text{upper\_ha} + 0.005$$
   - Class 1 ("Senza terreno agrario"): requires `sup == 0`.
5. **Zero Mismatch Check:**
   $$\text{az} = 0 \iff \text{sup} = 0$$

### 4.3 Target Schema Specification (Summary §0.4, Figure 3)
The final provincial dataset structure (`tav10_<prov>.dta` and `tav10_<prov>.xlsx`) must contain exactly **76 variables** in the following rigid order:

1. `provincia` (string): Name of province (e.g., `"Torino"`)
2. `reg_agr` (int): Region number (1 to `n_ra`)
3. `id` (string): Sigla + Region number (e.g., `"TO1"`, `"VC2"`)
4. 35 pairs of (`az_<suffix>`, `sup_<suffix>`) for classes 1 to 34 + class 35 (`totale`), in exact order:
   - `az_senza_terreno`, `sup_senza_terreno`
   - `az_fino_0p10`, `sup_fino_0p10`
   - `az_0p11_0p20`, `sup_0p11_0p20`
   - ...
   - `az_oltre_2500`, `sup_oltre_2500`
   - `az_totale`, `sup_totale`
74. `zona` (string): Altimetric zone (`"M"` = Montagna, `"C"` = Collina, `"P"` = Pianura)
75. `sigla` (string): 2-letter provincial abbreviation (e.g., `"TO"`, `"VC"`)
76. `cod_prov` (string): Zero-padded 3-digit ISTAT code (e.g., `"001"`, `"002"`, `"004"`, `"005"`)

### 4.4 Errata Slip Protocol
Errata entries in `config/errata.csv` document corrections printed in ISTAT errata-corrige slips. Note that errata impacting columns outside the Summary §0.4 scope (e.g. conduzione diretta columns) are recorded for completeness but do not alter the TOTALE dataset columns.

---

## 5. Codebase Architecture & Conventions

### 5.1 Repository Directory Tree
```
.
├── dataset completo.dta     # Merged national dataset (all provinces), built by 04_append_dta.py
├── regioni_agrarie/         # Names of the 770 Regioni Agrarie per province (md, txt, pdf, csv), from the fascicoli's "Avvertenze"
├── config/                  # Global configuration files
│   ├── books.csv            # Provincial fascicle registry & page indices
│   ├── classes.csv          # 35 farm size class definitions & variable suffixes
│   └── errata.csv           # ISTAT errata-corrige log
├── docs/                    # Documentation and pilot reports
│   ├── procedura.md         # Method, checks, work files, special cases, errata-corrige
│   ├── province.md          # Results table and notes per province (in processing order)
│   ├── audit_manuale.md     # Manual audit: method and results per province
│   ├── pdf_incompleti.md    # The 6 incomplete PDFs; Frosinone, Novara and Rovigo (completed last)
│   └── pilota_torino.md     # Torino pilot report (September 2026)
├── output/                  # Final validated datasets and reports, one subfolder per file type
│   ├── dta/                 # Provincial Stata .dta files (tav10_<prov>.dta)
│   ├── xlsx/                # tav10_<prov>.xlsx: Excel formatted final outputs
│   ├── long/                # tav10_<prov>_long.csv, tav1_<prov>_long.csv: validated long datasets
│   ├── validation/          # validation_<prov>.md: validation report summaries
│   ├── flags/               # flags_<prov>.csv: validation flag logs
│   ├── audit/               # audit_<prov>.xlsx: human audit workbooks
│   └── audit_results/       # audit_result_<prov>.md: audit scoring reports
├── pdf_province/            # fonti.csv (ISTAT links + SHA-256) and README; PDFs downloaded by scarica_pdf.py, ignored by git
│   └── pagine_singole/      # Split copies of double-page scans (<prov>_pagine.pdf), rebuilt by scarica_pdf.py
├── scripts/                 # Core Python and Stata pipeline scripts
│   ├── 01_render_crop.py    # PDF rendering & cropping (Torino pilot; helper module for the others)
│   ├── 01b_locate_senza_totale.py # Block location between "Senza terreno agrario" and "TOTALE"
│   ├── 01c_pass1_ocr.py     # Pass 1 from the PDF text layer / Tesseract
│   ├── pagesource.py        # Page words and images (text layer or Tesseract, per books.csv "ocr")
│   ├── scarica_pdf.py       # Download the PDFs listed in pdf_province/fonti.csv and check their SHA-256
│   ├── split_spreads.py     # Split double-page scans into single pages (--rotate for turned spreads)
│   ├── passfile.py          # Read/write work/<prov>/pass1.csv and pass2.csv
│   ├── fill_pass2.py        # Write one Pass 2 block from a visual reading
│   ├── check_pass.py        # Pass 2 sums; decides disagreements closed by both sums
│   ├── zoom.py, zoom_senza.py # Zoomed single-row crops for flagged cells
│   ├── 02_validate.py       # Pass comparison, arithmetic checks, long CSV build, audit scoring
│   ├── audit_targeted.py    # Targeted manual audit sheet
│   ├── 03_build_python.py   # Native Python builder for .dta and .xlsx
│   ├── 03_build.do          # Stata builder for .dta and .xlsx
│   └── 04_append_dta.py     # Aggregator script merging all output/dta/*.dta
└── work/                    # Intermediate workspace per province
    └── <provincia>/         # Folder for province (e.g., torino, vercelli, asti)
        ├── blocks.csv       # Block coordinates and PDF page mapping
        ├── resolutions.csv  # Manual resolutions for flagged cell discrepancies
        ├── source_discrepancies.csv # Only Grosseto, Frosinone: inconsistencies of the printed volume
        ├── pass1.csv        # First pass (OCR) transcription, all blocks
        ├── pass2.csv        # Second pass (visual) transcription, all blocks
        ├── crops/, pages/, zoom/, ocr/ # Regenerated by the scripts, ignored by git (except work/torino/pages/)
```
```
archivio/                    # Historical files not used by the pipeline (Torino pilot virtualenv)
```

### 5.2 Coding & File Conventions
- **Path Resolution:** Always resolve paths relative to the project root directory using `Path(__file__).resolve().parents[1]`.
- **Lower vs Capital Case:**
  - Province names in CLI arguments use Title Case (e.g., `Torino`, `Vercelli`, `Cuneo`, `Asti`).
  - Output filenames and workspace folders use lower case (e.g., `work/torino/`, `tav10_torino_long.csv`).
- **Data Preservation:**
  - Never modify files in `config/` unless adding new provinces or logging verified errata.
  - Never manually edit files in `output/dta/` directly; always build them via scripts.

---

## 6. Known Issues & Constraints

1. **PDF Vector Text Stream Omissions (e.g., Asti):**
   - Certain PDF scans (such as `asti.pdf`) omit vector text values in the TOTALE columns for small farm size classes (< 2.50 ha) in PDF text streams extracted by `pdftotext` or `pymupdf`.
   - *Requirement:* For such provinces, perform visual crop inspection (`work/<provincia>/crops/<block>_strip.png`) or sum across the conduction form columns (*conduzione diretta, con salariati, ecc.*) to guarantee accurate ground-truth transcription.
2. **OCR / Text Artifacts:**
   - Historical typography includes broken strokes (e.g., a broken `9` resembling a `3` or `?`) and heavy background speckling causing thousands separators to look like colons (`:`).
   - Validation double-sum checks (block sum + Tavola 1 sum) reliably detect single-digit transcription errors.
3. **`cod_prov` Zero-Paddings:**
   - Stata and Excel exports must preserve `cod_prov` as a 3-character string with leading zeros (e.g. `'001'` for Torino, `'002'` for Vercelli, `'004'` for Cuneo, `'005'` for Asti).
4. **Legacy virtualenv files from the Torino pilot (kept on purpose in `archivio/venv_pilota_torino/` — do not use, do not delete):**
   - The Torino pilot digitization was done on another computer, outside this GitHub repository, and then copied here as the reference workflow for all other provinces.
   - The files `activate`, `activate.bat`, `activate.csh`, `activate.fish`, `activate.nu`, `activate.ps1`, `activate.xsh`, `activate_this.py`, `deactivate.bat`, `pydoc.bat`, `f2py`, `numpy-config`, `python`, `python3`, `python3.13` in `archivio/venv_pilota_torino/` (in the repository root until 2026-12) are leftovers of that machine's Python virtualenv. They hard-code macOS paths of that computer and do not work elsewhere.
   - For the same reason `torino.pdf` (referenced in `config/books.csv`) is not in the repository: Torino scripts fall back to the pages already rendered in `work/torino/pages/`.
   - Keep these files until the owner decides otherwise; set up the environment with `pip install` (§2.2) instead.

---

## 7. Directives for AI Agents

When instructed to process a province or repository task:
1. **Autonomous Pipeline Execution:** Run steps sequentially (`01b_locate_senza_totale.py` $\rightarrow$ `01c_pass1_ocr.py` + visual Pass 2 $\rightarrow$ `check_pass.py --write` $\rightarrow$ `02_validate.py` $\rightarrow$ `03_build_python.py` $\rightarrow$ `04_append_dta.py` $\rightarrow$ `audit_targeted.py`), and record each province in `config/books.csv`, `docs/province.md` (results table and notes) and, once audited, `docs/audit_manuale.md`. Check the first pages of the PDF for an errata-corrige slip (`errata_page`, `config/errata.csv`).
2. **Verification First:** Always inspect outputs after modifications using read-only commands (`read_file`, `list_files`).
3. **No Environment Alteration without Diagnosis:** Do not install/uninstall packages unless diagnosing a missing dependency.
4. **Validation Integrity:** Ensure zero unhandled flags in `flags_<prov>.csv` before building final `.dta` and `.xlsx` artifacts.
