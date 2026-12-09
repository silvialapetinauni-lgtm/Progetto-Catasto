# Audit manuale

Date dei controlli: 2026-10-02, 2026-10-04, 2026-10-07, 2026-11-13, 2026-11-15, 2026-11-16, 2026-11-17, 2026-11-18, 2026-11-19, 2026-12-03, 2026-12-07 e 2026-12-08.

Ogni provincia ha un audit manuale **mirato** di 20–40 celle (`scripts/audit_targeted.py`, 2 celle per
blocco). Le celle sono state confrontate a mano con il PDF, nella colonna TOTALE.
- Circa 3/4 delle celle sono scelte dove l'OCR ha avuto problemi: celle rilette sullo zoom o ricostruite dalla
  somma di riga, celle in cui l'OCR aveva letto un valore diverso, celle che l'OCR non leggeva.
- Circa 1/4 sono un controllo casuale tra le celle in cui OCR e lettura visiva coincidevano.

| provincia | celle controllate | zoom / somma di riga | OCR diverso | OCR illeggibile | controllo | errori |
|---|---|---|---|---|---|---|
| Torino | 34 | 1 | 25 | 0 | 8 | 0 |
| Vercelli | 20 | 2 | 10 | 3 | 5 | 0 |
| Cuneo | 34 | 0 | 26 | 0 | 8 | 0 |
| Asti | 20 | 0 | 3 | 12 | 5 | 0 |
| Alessandria | 24 | 18 | 0 | 0 | 6 | 0 |
| Aosta (solo RA 5–7, PDF incompleto) | 20 | 15 | 0 | 0 | 5 | 0 |
| Imperia | 20 | 0 | 1 | 14 | 5 | 0 |
| Savona | 20 | 7 | 8 | 0 | 5 | 0 |
| Genova | 20 | 0 | 15 | 0 | 5 | 0 |
| La Spezia | 20 | 0 | 15 | 0 | 5 | 0 |
| Varese | 20 | 15 | 0 | 0 | 5 | 0 |
| Como | 26 | 15 | 5 | 0 | 6 | 0 |
| Sondrio | 20 | 15 | 0 | 0 | 5 | 0 |
| Milano | 22 | 1 | 10 | 6 | 5 | 0 |
| Bergamo | 20 | 0 | 15 | 0 | 5 | 0 |
| Brescia | 28 | 21 | 0 | 0 | 7 | 0 |
| Pavia | 22 | 17 | 0 | 0 | 5 | 0 |
| Cremona | 20 | 0 | 15 | 0 | 5 | 0 |
| Mantova | 20 | 15 | 0 | 0 | 5 | 0 |
| Bolzano | 26 | 0 | 15 | 5 | 6 | 0 |
| Trento | 22 | 0 | 7 | 10 | 5 | 0 |
| Verona | 20 | 0 | 15 | 0 | 5 | 0 |
| Vicenza (solo RA 1–4, 9: PDF incompleto) | 20 | 15 | 0 | 0 | 5 | 0 |
| Treviso | 20 | 0 | 7 | 8 | 5 | 0 |
| Belluno (solo RA 5–6: PDF incompleto) | 20 | 15 | 0 | 0 | 5 | 0 |
| Padova | 20 | 0 | 15 | 0 | 5 | 0 |
| Venezia | 20 | 0 | 15 | 0 | 5 | 0 |
| Udine | 30 | 23 | 0 | 0 | 7 | 0 |
| Gorizia | 20 | 15 | 0 | 0 | 5 | 0 |
| Trieste | 20 | 0 | 8 | 7 | 5 | 0 |
| Piacenza | 20 | 0 | 5 | 10 | 5 | 0 |
| Parma | 20 | 0 | 4 | 11 | 5 | 0 |
| Reggio Emilia | 20 | 15 | 0 | 0 | 5 | 0 |
| Modena | 20 | 0 | 7 | 8 | 5 | 0 |
| Bologna | 20 | 0 | 3 | 12 | 5 | 0 |
| Ferrara | 20 | 0 | 11 | 4 | 5 | 0 |
| Ravenna | 20 | 0 | 8 | 7 | 5 | 0 |
| Forlì | 20 | 15 | 0 | 0 | 5 | 0 |
| Pesaro e Urbino | 20 | 0 | 9 | 6 | 5 | 0 |
| Ancona | 20 | 0 | 3 | 12 | 5 | 0 |
| Macerata | 20 | 0 | 5 | 10 | 5 | 0 |
| Ascoli Piceno | 20 | 0 | 5 | 10 | 5 | 0 |
| Massa Carrara | 20 | 0 | 3 | 12 | 5 | 0 |
| Lucca | 20 | 0 | 15 | 0 | 5 | 0 |
| Pistoia | 20 | 0 | 15 | 0 | 5 | 0 |
| Firenze | 20 | 15 | 0 | 0 | 5 | 0 |
| Livorno | 20 | 0 | 2 | 13 | 5 | 0 |
| Pisa | 20 | 0 | 12 | 3 | 5 | 0 |
| Arezzo | 20 | 0 | 15 | 0 | 5 | 0 |
| Siena | 20 | 0 | 15 | 0 | 5 | 0 |
| Grosseto | 20 | 9 | 6 | 0 | 5 | 0 |
| Perugia | 24 | 18 | 0 | 0 | 6 | 0 |
| Terni | 20 | 15 | 0 | 0 | 5 | 0 |
| Viterbo | 20 | 0 | 8 | 7 | 5 | 0 |
| Rieti | 20 | 0 | 5 | 10 | 5 | 0 |
| Roma | 32 | 1 | 20 | 3 | 8 | 0 |
| Latina | 20 | 0 | 15 | 0 | 5 | 0 |
| Frosinone | 20 | 8 | 3 | 4 | 5 | 0 |
| Caserta | 20 | 15 | 0 | 0 | 5 | 0 |
| Benevento | 20 | 0 | 12 | 3 | 5 | 0 |
| Napoli | 20 | 0 | 15 | 0 | 5 | 0 |
| Avellino | 20 | 0 | 15 | 0 | 5 | 0 |
| Salerno | 34 | 0 | 26 | 0 | 8 | 0 |
| L'Aquila | 28 | 4 | 17 | 0 | 7 | 0 |
| Teramo | 20 | 0 | 15 | 0 | 5 | 0 |
| Pescara (solo RA 5–6: PDF incompleto) | 20 | 15 | 0 | 0 | 5 | 0 |
| Chieti | 20 | 10 | 4 | 1 | 5 | 0 |
| Campobasso | 22 | 17 | 0 | 0 | 5 | 0 |
| Foggia | 22 | 17 | 0 | 0 | 5 | 0 |
| Bari | 20 | 0 | 3 | 12 | 5 | 0 |
| Taranto (solo RA 5: PDF incompleto) | 20 | 15 | 0 | 0 | 5 | 0 |
| Brindisi | 20 | 15 | 0 | 0 | 5 | 0 |
| Lecce | 20 | 0 | 8 | 7 | 5 | 0 |
| Potenza | 26 | 0 | 20 | 0 | 6 | 0 |
| Matera (solo RA 1–4: PDF incompleto) | 20 | 15 | 0 | 0 | 5 | 0 |
| Cosenza | 38 | 0 | 14 | 15 | 9 | 0 |
| Catanzaro | 38 | 0 | 29 | 0 | 9 | 0 |
| Reggio di Calabria | 22 | 0 | 17 | 0 | 5 | 0 |
| Trapani | 20 | 15 | 0 | 0 | 5 | 0 |
| Palermo | 28 | 0 | 9 | 12 | 7 | 0 |
| Messina | 22 | 0 | 17 | 0 | 5 | 0 |
| Agrigento | 20 | 0 | 1 | 14 | 5 | 0 |
| Caltanissetta | 20 | 0 | 15 | 0 | 5 | 0 |
| Enna | 20 | 3 | 12 | 0 | 5 | 0 |
| Siracusa | 20 | 0 | 15 | 0 | 5 | 0 |
| Catania | 20 | 0 | 4 | 11 | 5 | 0 |
| Ragusa | 20 | 0 | 15 | 0 | 5 | 0 |
| Sassari | 26 | 20 | 0 | 0 | 6 | 0 |
| Nuoro | 28 | 0 | 11 | 10 | 7 | 0 |
| Cagliari | 34 | 0 | 26 | 0 | 8 | 0 |
| Novara | 26 | 0 | 10 | 10 | 6 | 0 |
| Rovigo | 20 | 0 | 4 | 11 | 5 | 0 |
| **totale** | **2.038** | 467 | 758 | 313 | 500 | **0** |

Savona, Genova, La Spezia e Varese sono state controllate il 2026-10-04. Como e Sondrio il 2026-10-07. Milano, Bergamo, Brescia,
Pavia, Cremona, Mantova, Bolzano e Trento il 2026-11-13: tutte le 180 celle corrette, senza annotazioni. Verona,
Vicenza, Treviso, Belluno, Padova e Venezia il 2026-11-15: tutte le 120 celle corrette, senza annotazioni. In Varese tre celle corrette hanno
un'annotazione del verificatore. Sono tutte in RA 6, dove la scansione taglia il margine destro (p. 45):
- 150,01–200,00, superficie `665,82`: secondo decimale illeggibile.
- 200,01–250,00, superficie `234,50`: non è chiaro se `234,4` o `234,5`.
- 250,01–500,00, superficie `374,32`: decimale illeggibile.

In queste tre classi l'unica colonna di conduzione non vuota è "con salariati". Lì le cifre si leggono intere
(`665,82`, `234,50`, `374,32`), e i valori chiudono sia la somma del blocco sia la Tav. 1.

Udine e Gorizia sono state controllate il 2026-11-16: tutte le 50 celle corrette. Le annotazioni del verificatore
riguardano tutte celle in cui la scansione taglia il margine destro, e la superficie Totale è ricostruita come somma
delle colonne di conduzione:
- Udine, 13 celle (8 in RA 6, p. 46; 5 in RA 10, p. 48): sul PDF non si vedono la seconda cifra decimale, o entrambe.
- Gorizia RA 2, TOTALE superficie `13.639,61`: sul PDF non si legge, ed è corretto se lo sono le celle sommate. È la
  somma delle 34 classi del blocco, che chiudono anche la Tav. 1.

Nelle celle ricostruite la parte visibile coincide con la somma, e le aziende delle colonne di conduzione sommano al
Totale stampato. Le annotazioni sono riportate in `output/audit_results/audit_result_{udine,gorizia}.md`.

Trieste, Piacenza, Parma, Reggio Emilia, Modena, Bologna, Ferrara, Ravenna e Forlì sono state controllate lo stesso
giorno: tutte le 180 celle corrette, senza annotazioni.
Pesaro e Urbino, Ancona, Macerata, Ascoli Piceno, Massa Carrara, Lucca, Pistoia, Firenze, Livorno e Pisa sono state
controllate il 2026-11-17: tutte le 200 celle corrette, senza annotazioni.
Arezzo, Siena, Grosseto, Perugia, Terni, Viterbo, Rieti, Roma, Latina e Frosinone sono state controllate il
2026-11-18: tutte le 216 celle corrette, senza annotazioni.

Caserta è stata controllata il 2026-11-19: tutte le 20 celle corrette. Il verificatore aveva segnato come errata la
superficie di RA 3, classe 3,01–3,50 (`914,08`), leggendola come il valore della classe 2,51–3,00. Il valore è giusto:
è l'etichetta a essere stampata male. In RA 3 (p. 44) il limite inferiore di molte classi ripete quello della riga
sopra, e la riga con `914,08` porta l'etichetta "2,51 - 3,50". I numeri invece sono allineati in tutte le colonne e
seguono l'ordine standard delle 35 classi: 914,08 ha su 278 aziende fa 3,29 ha di media, dentro la classe, e la somma
delle regioni agrarie coincide con la Tav. 1 (2.292 aziende, 7.538,86 ha). La cella è registrata come corretta, con
l'annotazione in `output/audit_results/audit_result_caserta.md`.

Benevento, Napoli, Avellino, Salerno, L'Aquila, Teramo, Pescara, Chieti e Campobasso sono state controllate il
2026-12-03: tutte le 204 celle corrette, senza annotazioni.

Foggia, Bari, Taranto, Brindisi, Lecce, Potenza, Matera e Cosenza sono state controllate il 2026-12-07: tutte
le 186 celle corrette, senza annotazioni.

Catanzaro, Reggio di Calabria, Trapani, Palermo, Messina, Agrigento, Caltanissetta ed Enna sono state controllate il
2026-12-08: tutte le 190 celle corrette, senza annotazioni. Lo stesso giorno Siracusa, Catania, Ragusa, Sassari,
Nuoro e Cagliari: tutte le 148 celle corrette, senza annotazioni. Con queste l'audit manuale copre tutte le 90 province
fatte fino ad allora.

Novara e Rovigo, aggiunte il 2026-12-09, sono state controllate lo stesso giorno: tutte le 46 celle corrette, senza
annotazioni. Con queste l'audit manuale copre tutte le 92 province.

I fogli compilati sono in `output/audit/audit_<prov>.xlsx` e gli esiti in `output/audit_results/audit_result_<prov>.md`.

Il precedente `audit_torino.xlsx` (200 celle, tutte "si") era stato compilato dal bot Jules senza alcun
controllo umano. È stato sostituito.

## Residuo
Una cella sbagliata sopravvive ai controlli solo se altri errori la compensano esattamente sia nella somma del
blocco sia nella somma della Tav. 1. L'audit manuale ha trovato 0 errori su 2.038 celle, 1.538 delle quali scelte
proprio tra quelle in cui l'OCR aveva sbagliato o non leggeva, o ricostruite dalla somma di riga.

Il campione è mirato, quindi non dà un intervallo statistico per l'intera tabella. Indica però che anche le
celle più difficili sono corrette.
