# PDF dei fascicoli provinciali

I PDF non sono nella repository (circa 800 MB). Si scaricano dalla biblioteca digitale ISTAT:

- catalogo del Volume II, *Dati provinciali su alcune principali caratteristiche strutturali delle aziende*:
  <https://ebiblio.istat.it/SebinaOpac/resource/2-dati-provinciali-su-alcune-principali-caratteristiche-strutturali-delle-aziende/IST00007012?tabDoc=tabcontiene>
- cartella con i 92 fascicoli:
  <https://ebiblio.istat.it/digibib/Censimenti%20agricoltura/censagr1961/IST0006383CensAgr1961Vol2/>

[`fonti.csv`](fonti.csv) ha una riga per provincia:

| colonna | contenuto |
|---|---|
| `provincia`, `fascicolo` | come in `config/books.csv` |
| `file` | dove va salvato il PDF (`pdf_province/<prov>.pdf`) |
| `url` | link diretto al PDF sul sito ISTAT |
| `sha256` | impronta del file usato per la digitalizzazione: un file scaricato con la stessa impronta è identico byte per byte |
| `copia_divisa`, `ruota` | solo per le 6 scansioni a doppia pagina: la copia divisa in pagine singole letta dagli script e le pagine da raddrizzare (vedi `scripts/split_spreads.py`) |

Per scaricare tutto (o solo alcune province) e ricostruire le copie divise:

```bash
python3 scripts/scarica_pdf.py
```

```bash
python3 scripts/scarica_pdf.py Enna Trapani
```

Lo script controlla l'impronta di ogni file e si ferma se il PDF sul sito ISTAT non è più lo stesso.

## Note sui file
- Il 2026-12-09 i PDF sul sito ISTAT sono stati confrontati con quelli usati: 85 erano identici byte per byte.
  Bergamo, Napoli e Cosenza erano versioni diverse, che differiscono solo in pagine della Tav. 11 (fuori dal
  progetto): le pagine della Tav. 10 e della Tav. 1 hanno lo stesso numero e la stessa immagine. Frosinone, Novara e
  Rovigo sono stati digitalizzati direttamente dalle versioni ISTAT. Con i file oggi in `fonti.csv` la pipeline
  ridà le stesse trascrizioni e gli stessi dataset (verificato su tutte le 92 province).
- Le 6 copie divise (`pagine_singole/`) si rigenerano con `split_spreads.py`: il contenuto è lo stesso, i byte del
  file no (data di creazione), quindi per loro non c'è un'impronta.
- Torino: il pilota è stato fatto su una copia del PDF non conservata; gli script di Torino usano le pagine già
  renderizzate in `work/torino/pages/`. Il PDF ISTAT è in `fonti.csv` come riferimento.
- 6 PDF sono incompleti anche sul sito ISTAT (Aosta, Vicenza, Belluno, Pescara, Taranto, Matera): vedi
  [`docs/pdf_incompleti.md`](../docs/pdf_incompleti.md).
