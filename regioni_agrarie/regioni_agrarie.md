# Regioni agrarie delle 92 province (Censimento dell'agricoltura 1961)

92 province, 770 regioni agrarie. Per ogni provincia sono indicati il numero di regioni agrarie, il codice e il nome di ciascuna, come stampato nelle *Avvertenze* (§ 2, *Circoscrizioni territoriali*) del fascicolo provinciale ISTAT (Vol. II).

- Il **codice** è quello della variabile `id` del dataset: sigla della provincia + numero della regione agraria (es. `TO1`). Collega i nomi a `dataset completo.dta`.
- **(\*)**: regione agraria che non compare nel dataset, perché le sue pagine della Tav. 10 mancano dal PDF ISTAT (24 in tutto, vedi [`docs/pdf_incompleti.md`](../docs/pdf_incompleti.md)).
- I nomi sono stati trascritti con l'OCR e verificati a vista sulle pagine del PDF.
- Gli stessi dati sono in `regioni_agrarie.csv` (una riga per regione agraria), in `regioni_agrarie.txt` e in `regioni_agrarie.pdf`.

## Riepilogo

| provincia | sigla | cod. ISTAT | regioni agrarie |
|---|---|---|---:|
| [Torino](#torino) | TO | 001 | 17 |
| [Vercelli](#vercelli) | VC | 002 | 10 |
| [Novara](#novara) | NO | 003 | 13 |
| [Cuneo](#cuneo) | CN | 004 | 17 |
| [Asti](#asti) | AT | 005 | 5 |
| [Alessandria](#alessandria) | AL | 006 | 12 |
| [Aosta](#aosta) | AO | 007 | 7 |
| [Imperia](#imperia) | IM | 008 | 5 |
| [Savona](#savona) | SV | 009 | 6 |
| [Genova](#genova) | GE | 010 | 8 |
| [La Spezia](#la-spezia) | SP | 011 | 4 |
| [Varese](#varese) | VA | 012 | 6 |
| [Como](#como) | CO | 013 | 13 |
| [Sondrio](#sondrio) | SO | 014 | 6 |
| [Milano](#milano) | MI | 015 | 11 |
| [Bergamo](#bergamo) | BG | 016 | 10 |
| [Brescia](#brescia) | BS | 017 | 14 |
| [Pavia](#pavia) | PV | 018 | 11 |
| [Cremona](#cremona) | CR | 019 | 7 |
| [Mantova](#mantova) | MN | 020 | 7 |
| [Bolzano](#bolzano) | BZ | 021 | 13 |
| [Trento](#trento) | TN | 022 | 11 |
| [Verona](#verona) | VR | 023 | 9 |
| [Vicenza](#vicenza) | VI | 024 | 9 |
| [Belluno](#belluno) | BL | 025 | 6 |
| [Treviso](#treviso) | TV | 026 | 7 |
| [Venezia](#venezia) | VE | 027 | 6 |
| [Padova](#padova) | PD | 028 | 7 |
| [Rovigo](#rovigo) | RO | 029 | 3 |
| [Udine](#udine) | UD | 030 | 15 |
| [Gorizia](#gorizia) | GO | 031 | 3 |
| [Trieste](#trieste) | TS | 032 | 1 |
| [Piacenza](#piacenza) | PC | 033 | 6 |
| [Parma](#parma) | PR | 034 | 6 |
| [Reggio Emilia](#reggio-emilia) | RE | 035 | 5 |
| [Modena](#modena) | MO | 036 | 6 |
| [Bologna](#bologna) | BO | 037 | 8 |
| [Ferrara](#ferrara) | FE | 038 | 3 |
| [Ravenna](#ravenna) | RA | 039 | 4 |
| [Forlì](#forlì) | FO | 040 | 6 |
| [Pesaro e Urbino](#pesaro-e-urbino) | PS | 041 | 8 |
| [Ancona](#ancona) | AN | 042 | 6 |
| [Macerata](#macerata) | MC | 043 | 6 |
| [Ascoli Piceno](#ascoli-piceno) | AP | 044 | 5 |
| [Massa Carrara](#massa-carrara) | MS | 045 | 4 |
| [Lucca](#lucca) | LU | 046 | 7 |
| [Pistoia](#pistoia) | PT | 047 | 3 |
| [Firenze](#firenze) | FI | 048 | 10 |
| [Livorno](#livorno) | LI | 049 | 3 |
| [Pisa](#pisa) | PI | 050 | 6 |
| [Arezzo](#arezzo) | AR | 051 | 6 |
| [Siena](#siena) | SI | 052 | 7 |
| [Grosseto](#grosseto) | GR | 053 | 7 |
| [Perugia](#perugia) | PG | 054 | 12 |
| [Terni](#terni) | TR | 055 | 6 |
| [Viterbo](#viterbo) | VT | 056 | 6 |
| [Rieti](#rieti) | RI | 057 | 6 |
| [Roma](#roma) | RM | 058 | 16 |
| [Latina](#latina) | LT | 059 | 7 |
| [Frosinone](#frosinone) | FR | 060 | 10 |
| [Caserta](#caserta) | CE | 061 | 8 |
| [Benevento](#benevento) | BN | 062 | 5 |
| [Napoli](#napoli) | NA | 063 | 7 |
| [Avellino](#avellino) | AV | 064 | 10 |
| [Salerno](#salerno) | SA | 065 | 17 |
| [L'Aquila](#laquila) | AQ | 066 | 14 |
| [Teramo](#teramo) | TE | 067 | 6 |
| [Pescara](#pescara) | PE | 068 | 6 |
| [Chieti](#chieti) | CH | 069 | 8 |
| [Campobasso](#campobasso) | CB | 070 | 11 |
| [Foggia](#foggia) | FG | 071 | 11 |
| [Bari](#bari) | BA | 072 | 9 |
| [Taranto](#taranto) | TA | 073 | 5 |
| [Brindisi](#brindisi) | BR | 074 | 3 |
| [Lecce](#lecce) | LE | 075 | 7 |
| [Potenza](#potenza) | PZ | 076 | 13 |
| [Matera](#matera) | MT | 077 | 8 |
| [Cosenza](#cosenza) | CS | 078 | 19 |
| [Catanzaro](#catanzaro) | CZ | 079 | 19 |
| [Reggio di Calabria](#reggio-di-calabria) | RC | 080 | 11 |
| [Trapani](#trapani) | TP | 081 | 6 |
| [Palermo](#palermo) | PA | 082 | 14 |
| [Messina](#messina) | ME | 083 | 11 |
| [Agrigento](#agrigento) | AG | 084 | 8 |
| [Caltanissetta](#caltanissetta) | CL | 085 | 5 |
| [Enna](#enna) | EN | 086 | 4 |
| [Catania](#catania) | CT | 087 | 8 |
| [Ragusa](#ragusa) | RG | 088 | 4 |
| [Siracusa](#siracusa) | SR | 089 | 5 |
| [Sassari](#sassari) | SS | 090 | 13 |
| [Nuoro](#nuoro) | NU | 091 | 14 |
| [Cagliari](#cagliari) | CA | 092 | 17 |
| **totale** | | | **770** |


## Torino

TO, codice ISTAT 001: 17 regioni agrarie.

| codice | nome |
|---|---|
| TO1 | Val Locana e Soana |
| TO2 | Montagna del Canavese |
| TO3 | Valli di Lanzo |
| TO4 | Montagna della media e bassa Val di Susa |
| TO5 | Alta Val di Susa |
| TO6 | Val Chisone |
| TO7 | Val Pellice |
| TO8 | Morenica di Ivrea |
| TO9 | Colline di Lanzo |
| TO10 | Morenica di Rivoli |
| TO11 | Colline di Pinerolo |
| TO12 | Colline del Po |
| TO13 | Pianura canavesana orientale |
| TO14 | Pianura canavesana occidentale |
| TO15 | Pianura di Torino |
| TO16 | Basso Pellice |
| TO17 | Pianura di Carmagnola |

## Vercelli

VC, codice ISTAT 002: 10 regioni agrarie.

| codice | nome |
|---|---|
| VC1 | Alta Valsesia |
| VC2 | Montagna della media Valsesia |
| VC3 | Valle del Cervo |
| VC4 | Alto Elvo |
| VC5 | Colline di Biella |
| VC6 | Morenica della Serra |
| VC7 | Pianura tra l'Elvo e il Cervo |
| VC8 | Pianura delle Baraggie |
| VC9 | Pianura del Canale Cavour |
| VC10 | Pianura di Vercelli |

## Novara

NO, codice ISTAT 003: 13 regioni agrarie.

| codice | nome |
|---|---|
| NO1 | Valli Antigorio e Formazza |
| NO2 | Valli Antrona e Anzasca |
| NO3 | Val d'Ossola |
| NO4 | Val Vigezzo |
| NO5 | Valle Cannobina |
| NO6 | Valle Strona e Lago d'Orta |
| NO7 | Montagna del Verbano occidentale |
| NO8 | Colline del Verbano occidentale |
| NO9 | Colline nord-occidentali tra Sesia e Agogna |
| NO10 | Colline sud-orientali tra Sesia e Agogna |
| NO11 | Colline tra Terdoppio e Ticino |
| NO12 | Pianura novarese settentrionale |
| NO13 | Pianura di Novara |

## Cuneo

CN, codice ISTAT 004: 17 regioni agrarie.

| codice | nome |
|---|---|
| CN1 | Alta Valle del Po e Val Varaita |
| CN2 | Alte Valli Maira e Grana |
| CN3 | Montagna delle medie Valli Maira e Grana |
| CN4 | Alta Valle di Stura di Demonte |
| CN5 | Alta Valle del Gesso |
| CN6 | Montagna delle medie Valli Stura di Demonte e Gesso |
| CN7 | Alto Tanaro |
| CN8 | Alta Valle dell'Ellero |
| CN9 | Colline saluzzesi |
| CN10 | Colline del Monferrato cuneese |
| CN11 | Colline della bassa Langa di Alba |
| CN12 | Colline dell'alta Langa di Alba |
| CN13 | Colline della Langa monregalese |
| CN14 | Colline di Mondovì |
| CN15 | Pianura di Saluzzo |
| CN16 | Pianura tra Stura e Tanaro |
| CN17 | Pianura di Cuneo |

## Asti

AT, codice ISTAT 005: 5 regioni agrarie.

| codice | nome |
|---|---|
| AT1 | Colline dell'alto Monferrato astigiano |
| AT2 | Medio Monferrato astigiano |
| AT3 | Colline del Belbo e del Tiglione |
| AT4 | Colline del basso Bormida di Millesimo e di Spigno |
| AT5 | Pianura del Tanaro astigiano |

## Alessandria

AL, codice ISTAT 006: 12 regioni agrarie.

| codice | nome |
|---|---|
| AL1 | Alte Valli del Curone e del Borbera |
| AL2 | Alto Lemme |
| AL3 | Colline dell'alto Monferrato alessandrino |
| AL4 | Medio Monferrato alessandrino |
| AL5 | Medie Valli del Curone e del Grue |
| AL6 | Medio Bormida |
| AL7 | Medie Valli dello Scrivia e dell'Orba |
| AL8 | Colline dell'alto Bormida |
| AL9 | Pianura di Casale Monferrato |
| AL10 | Pianura padana alessandrina |
| AL11 | Pianura del Tanaro alessandrino e del Bormida |
| AL12 | Pianura di Alessandria |

## Aosta

AO, codice ISTAT 007: 7 regioni agrarie.

| codice | nome |
|---|---|
| AO1 | Alta Valle d'Aosta (\*) |
| AO2 | Valle del Gran San Bernardo e Valpelline (\*) |
| AO3 | Montagna della media Valle d'Aosta (\*) |
| AO4 | Valtournanche (\*) |
| AO5 | Valle d'Ayas |
| AO6 | Valli di Gressoney e di Champorcher |
| AO7 | Valle di Rhème, Valsavaranche e Val di Cogne |

## Imperia

IM, codice ISTAT 008: 5 regioni agrarie.

| codice | nome |
|---|---|
| IM1 | Alte Valli dell'Arroscia |
| IM2 | Alte Valli dell'Argentina e del Nervia |
| IM3 | Colline dell'alto Impero |
| IM4 | Colline litoranee di San Remo |
| IM5 | Colline litoranee di Imperia |

## Savona

SV, codice ISTAT 009: 6 regioni agrarie.

| codice | nome |
|---|---|
| SV1 | Alto Bormida di Spigno e alto Erro |
| SV2 | Alto Bormida di Millesimo |
| SV3 | Montagna litoranea di Varazze |
| SV4 | Media Valle dell'Arroscia e del Neva |
| SV5 | Colline litoranee di Savona |
| SV6 | Colline litoranee di Albenga |

## Genova

GE, codice ISTAT 010: 8 regioni agrarie.

| codice | nome |
|---|---|
| GE1 | Alto Stura |
| GE2 | Alto Scrivia |
| GE3 | Montagna dell'Antola |
| GE4 | Alto Trebbia |
| GE5 | Alto Entella e alto Stura |
| GE6 | Montagna litoranea di Genova |
| GE7 | Colline dell'alto Lavagna |
| GE8 | Colline litoranee di Chiavari |

## La Spezia

SP, codice ISTAT 011: 4 regioni agrarie.

| codice | nome |
|---|---|
| SP1 | Alto Vara |
| SP2 | Medio Vara |
| SP3 | Colline litoranee di Levanto |
| SP4 | Colline litoranee di La Spezia |

## Varese

VA, codice ISTAT 012: 6 regioni agrarie.

| codice | nome |
|---|---|
| VA1 | Montagna dell'alto Verbano orientale |
| VA2 | Montagna tra Verbano e Ceresio |
| VA3 | Colline del Verbano orientale |
| VA4 | Colline di Varese |
| VA5 | Colline dello Strona |
| VA6 | Pianura Varesina |

## Como

CO, codice ISTAT 013: 13 regioni agrarie.

| codice | nome |
|---|---|
| CO1 | Montagna dell'alto Lario |
| CO2 | Val Cavargna |
| CO3 | Montagna del Varrone e del basso Pioverna |
| CO4 | Montagna della Val d'Intelvi e del Ceresio |
| CO5 | Montagna del Lario occidentale |
| CO6 | Montagna del Lario orientale |
| CO7 | Valsassina |
| CO8 | Alto Lambro |
| CO9 | Colline di Como |
| CO10 | Brianza comasca occidentale |
| CO11 | Brianza comasca nord-orientale |
| CO12 | Brianza comasca sud-orientale |
| CO13 | Pianura comasca |

## Sondrio

SO, codice ISTAT 014: 6 regioni agrarie.

| codice | nome |
|---|---|
| SO1 | Alta Valtellina e Val di Livigno |
| SO2 | Valli di San Giacomo e del Mera |
| SO3 | Val Malenco e Val Masino |
| SO4 | Valtellina di Tirano |
| SO5 | Valtellina di Sondrio |
| SO6 | Versante orobico settentrionale |

## Milano

MI, codice ISTAT 015: 11 regioni agrarie.

| codice | nome |
|---|---|
| MI1 | Brianza milanese |
| MI2 | Pianura di Legnano |
| MI3 | Pianura di Seveso |
| MI4 | Pianura di Monza |
| MI5 | Pianura del Canale Villoresi |
| MI6 | Pianura di Milano |
| MI7 | Pianura tra Lambro e Adda |
| MI8 | Pianura tra Ticino e Lambro |
| MI9 | Pianura di Lodi |
| MI10 | Pianura di Codogno |
| MI11 | Pianura lodigiana del Lungopò |

## Bergamo

BG, codice ISTAT 016: 10 regioni agrarie.

| codice | nome |
|---|---|
| BG1 | Val Brembana settentrionale |
| BG2 | Val Seriana settentrionale |
| BG3 | Val Brembana meridionale |
| BG4 | Val Seriana meridionale |
| BG5 | Val Cavallina e montagna del Lago d'Iseo occidentale |
| BG6 | Colline di Bergamo |
| BG7 | Colline del medio Cherio |
| BG8 | Pianura dell'Isola |
| BG9 | Pianura bergamasca occidentale |
| BG10 | Pianura bergamasca orientale |

## Brescia

BS, codice ISTAT 017: 14 regioni agrarie.

| codice | nome |
|---|---|
| BS1 | Alta Val Camonica |
| BS2 | Montagna della media Val Camonica |
| BS3 | Montagna del Lago d'Iseo orientale |
| BS4 | Alta Val Trompia |
| BS5 | Alta Val Sabbia |
| BS6 | Montagna del Benaco occidentale |
| BS7 | Montagna della media Val Trompia |
| BS8 | Montagna della media Val Sabbia |
| BS9 | Morenica del Lago d'Iseo |
| BS10 | Colline di Brescia |
| BS11 | Morenica nord-occidentale del Benaco |
| BS12 | Pianura bresciana occidentale |
| BS13 | Pianura bresciana centrale |
| BS14 | Pianura bresciana orientale |

## Pavia

PV, codice ISTAT 018: 11 regioni agrarie.

| codice | nome |
|---|---|
| PV1 | Alto Staffora |
| PV2 | Colline settentrionali dell'Oltrepò pavese |
| PV3 | Colline meridionali dell'Oltrepò pavese |
| PV4 | Lomellina occidentale |
| PV5 | Lomellina orientale |
| PV6 | Pianura di Pavia |
| PV7 | Pianura pavese settentrionale |
| PV8 | Pianura pavese del Po |
| PV9 | Lomellina padana |
| PV10 | Pianura dell'Oltrepò pavese |
| PV11 | Basso Pavese |

## Cremona

CR, codice ISTAT 019: 7 regioni agrarie.

| codice | nome |
|---|---|
| CR1 | Pianura cremasca |
| CR2 | Pianura di Crema |
| CR3 | Pianura soresinese dell'Adda |
| CR4 | Pianura di Soresina |
| CR5 | Pianura di Cremona |
| CR6 | Pianura tra Oglio e Po |
| CR7 | Pianura di Piadena |

## Mantova

MN, codice ISTAT 020: 7 regioni agrarie.

| codice | nome |
|---|---|
| MN1 | Morenica meridionale del Benaco |
| MN2 | Pianura tra Mincio e Oglio |
| MN3 | Pianura tra Mincio e Po |
| MN4 | Pianura tra Oglio e Po |
| MN5 | Pianura di Mantova |
| MN6 | Pianura occidentale dell'oltre-Po mantovano |
| MN7 | Pianura orientale dell'oltre-Po mantovano |

## Bolzano

BZ, codice ISTAT 021: 13 regioni agrarie.

| codice | nome |
|---|---|
| BZ1 | Alta Valle Isarco |
| BZ2 | Valli di Tures, Aurina e di Fundres |
| BZ3 | Val Passiria |
| BZ4 | Valle Isarco di Bressanone |
| BZ5 | Alta Pusteria |
| BZ6 | Alta Val Venosta |
| BZ7 | Val Venosta di Silandro |
| BZ8 | Montagna di Renon e Monti Sarentini |
| BZ9 | Val Badia |
| BZ10 | Val d'Adige di Merano |
| BZ11 | Val Gardena |
| BZ12 | Val d'Adige di Bolzano e di Salorno |
| BZ13 | Val d'Ega |

## Trento

TN, codice ISTAT 022: 11 regioni agrarie.

| codice | nome |
|---|---|
| TN1 | Val di Sole |
| TN2 | Val di Noce |
| TN3 | Valli di Fiemme e di Fassa |
| TN4 | Val Cismon |
| TN5 | Alto Sarca |
| TN6 | Val d'Adige di Trento |
| TN7 | Valli di Cembra e di Pinè |
| TN8 | Val Sugana |
| TN9 | Valli Giudicarie Interiori |
| TN10 | Montagna del Benaco settentrionale |
| TN11 | Val Lagarina |

## Verona

VR, codice ISTAT 023: 9 regioni agrarie.

| codice | nome |
|---|---|
| VR1 | Montagna del Benaco orientale |
| VR2 | Monti Lessini |
| VR3 | Morenica nord-orientale del Benaco |
| VR4 | Colline di Valpolicella |
| VR5 | Colline del Progno e dell'Alpone |
| VR6 | Pianura di Verona |
| VR7 | Pianura veronese dell'Alpone e del Guà |
| VR8 | Pianura veronese del Tartaro |
| VR9 | Pianura di Legnago |

## Vicenza

VI, codice ISTAT 024: 9 regioni agrarie.

| codice | nome |
|---|---|
| VI1 | Altopiano di Asiago |
| VI2 | Alto Astico occidentale e alto Agno |
| VI3 | Alto Astico orientale e Brenta |
| VI4 | Colline del medio Astico |
| VI5 | Colline dell'Agno (\*) |
| VI6 | Colli Berici (\*) |
| VI7 | Pianura di Vicenza (\*) |
| VI8 | Pianura del basso Astico (\*) |
| VI9 | Pianura di Lonigo |

## Belluno

BL, codice ISTAT 025: 6 regioni agrarie.

| codice | nome |
|---|---|
| BL1 | Cadore nord-occidentale (\*) |
| BL2 | Cadore nord-orientale (\*) |
| BL3 | Alto e medio Cordevole (\*) |
| BL4 | Cadore meridionale (\*) |
| BL5 | Montagna tra Piave e Cismon |
| BL6 | Valle del Piave di Belluno |

## Treviso

TV, codice ISTAT 026: 7 regioni agrarie.

| codice | nome |
|---|---|
| TV1 | Colline del Soligo |
| TV2 | Colline del Montello e del Grappa |
| TV3 | Pianura trevigiana nord-orientale |
| TV4 | Pianura trevigiana occidentale |
| TV5 | Pianura di Nervesa della Battaglia |
| TV6 | Pianura tra Piave e Livenza |
| TV7 | Pianura di Treviso |

## Venezia

VE, codice ISTAT 027: 6 regioni agrarie.

| codice | nome |
|---|---|
| VE1 | Pianura tra Livenza e Tagliamento |
| VE2 | Basso Piave |
| VE3 | Lagunare di Caorle |
| VE4 | Pianura del Brenta e Dese |
| VE5 | Lagunare di Venezia |
| VE6 | Basso Adige |

## Padova

PD, codice ISTAT 028: 7 regioni agrarie.

| codice | nome |
|---|---|
| PD1 | Colli Euganei |
| PD2 | Pianura padovana nord-occidentale |
| PD3 | Pianura padovana nord-orientale |
| PD4 | Pianura di Padova |
| PD5 | Pianura tra Frassine e Adige |
| PD6 | Pianura padovana meridionale |
| PD7 | Pianura del basso Brenta |

## Rovigo

RO, codice ISTAT 029: 3 regioni agrarie.

| codice | nome |
|---|---|
| RO1 | Polesine occidentale |
| RO2 | Polesine di Rovigo |
| RO3 | Polesine orientale |

## Udine

UD, codice ISTAT 030: 15 regioni agrarie.

| codice | nome |
|---|---|
| UD1 | Carnia occidentale |
| UD2 | Carnia orientale |
| UD3 | Montagna del Canal del Ferro |
| UD4 | Val Canale |
| UD5 | Alte valli del Cellina e del Meduna |
| UD6 | Montagna dell'alta Slavia |
| UD7 | Medio Cellina e medio Meduna |
| UD8 | Colline di San Daniele |
| UD9 | Colline tra Tagliamento e Iudrio |
| UD10 | Pianura tra Cellina e Livenza |
| UD11 | Pianura tra Tagliamento e Cellina |
| UD12 | Pianura friulana centrale |
| UD13 | Pianura di Udine |
| UD14 | Pianura friulana meridionale |
| UD15 | Bassa friulana |

## Gorizia

GO, codice ISTAT 031: 3 regioni agrarie.

| codice | nome |
|---|---|
| GO1 | Colline di Gorizia |
| GO2 | Pianura di Cormons |
| GO3 | Pianura del basso Isonzo |

## Trieste

TS, codice ISTAT 032: 1 regione agraria.

| codice | nome |
|---|---|
| TS1 | Colline litoranee di Trieste |

## Piacenza

PC, codice ISTAT 033: 6 regioni agrarie.

| codice | nome |
|---|---|
| PC1 | Montagna del medio Trebbia |
| PC2 | Alto Nure |
| PC3 | Colline del Trebbia e del Tidone |
| PC4 | Colline del Nure e dell'Arda |
| PC5 | Pianura di Piacenza |
| PC6 | Basso Arda |

## Parma

PR, codice ISTAT 034: 6 regioni agrarie.

| codice | nome |
|---|---|
| PR1 | Alto Taro |
| PR2 | Alto Parma |
| PR3 | Colline di Salsomaggiore |
| PR4 | Medio Parma |
| PR5 | Pianura di Busseto |
| PR6 | Pianura di Parma |

## Reggio Emilia

RE, codice ISTAT 035: 5 regioni agrarie.

| codice | nome |
|---|---|
| RE1 | Montagna tra alto Enza e alto Dolo |
| RE2 | Montagna tra medio Enza e Dolo |
| RE3 | Colline tra Enza e Secchia |
| RE4 | Bassa reggiana |
| RE5 | Pianura di Reggio nell'Emilia |

## Modena

MO, codice ISTAT 036: 6 regioni agrarie.

| codice | nome |
|---|---|
| MO1 | Valli del Dragone e del Rossenna |
| MO2 | Alto Panaro |
| MO3 | Colline modenesi |
| MO4 | Bassa modenese |
| MO5 | Pianura di Carpi |
| MO6 | Pianura di Modena |

## Bologna

BO, codice ISTAT 037: 8 regioni agrarie.

| codice | nome |
|---|---|
| BO1 | Montagna del medio Reno |
| BO2 | Alto Reno |
| BO3 | Colline di Bologna |
| BO4 | Colline del Reno |
| BO5 | Colline del Sillaro e del Santerno |
| BO6 | Pianura a sinistra del Reno |
| BO7 | Pianura a destra del Reno |
| BO8 | Pianura dell'Idice e del Santerno |

## Ferrara

FE, codice ISTAT 038: 3 regioni agrarie.

| codice | nome |
|---|---|
| FE1 | Pianura di Ferrara |
| FE2 | Bonifica ferrarese occidentale |
| FE3 | Bonifica ferrarese orientale |

## Ravenna

RA, codice ISTAT 039: 4 regioni agrarie.

| codice | nome |
|---|---|
| RA1 | Colline del Senio e del Lamone |
| RA2 | Pianura del Senio e del Santerno |
| RA3 | Pianura di Ravenna |
| RA4 | Pianura del Lamone |

## Forlì

FO, codice ISTAT 040: 6 regioni agrarie.

| codice | nome |
|---|---|
| FO1 | Montagna del Savio e del Montone |
| FO2 | Colline del Montone e del Bidente |
| FO3 | Colline del Savio |
| FO4 | Colline litoranee del Conca |
| FO5 | Pianura di Forlì |
| FO6 | Pianura di Rimini |

## Pesaro e Urbino

PS, codice ISTAT 041: 8 regioni agrarie.

| codice | nome |
|---|---|
| PS1 | Montagna del Montefeltro |
| PS2 | Alto Metauro |
| PS3 | Montagna del Burano |
| PS4 | Colline del Montefeltro |
| PS5 | Colline di Urbino |
| PS6 | Colline del Metauro e del Cesano |
| PS7 | Colline litoranee di Pesaro |
| PS8 | Colline litoranee di Fano |

## Ancona

AN, codice ISTAT 042: 6 regioni agrarie.

| codice | nome |
|---|---|
| AN1 | Montagna del Misa |
| AN2 | Montagna dell'Esino e del Sentino |
| AN3 | Colline tra Cesano e Musone |
| AN4 | Colline litoranee di Senigallia |
| AN5 | Colline litoranee di Falconara |
| AN6 | Colline litoranee di Ancona |

## Macerata

MC, codice ISTAT 043: 6 regioni agrarie.

| codice | nome |
|---|---|
| MC1 | Alto Potenza e alto Chieti |
| MC2 | Montagna dell'alto Nera e del Fiastrone |
| MC3 | Colline di Camerino |
| MC4 | Colline del medio Potenza |
| MC5 | Colline del basso Potenza e del Fiastra |
| MC6 | Colline litoranee di Macerata |

## Ascoli Piceno

AP, codice ISTAT 044: 5 regioni agrarie.

| codice | nome |
|---|---|
| AP1 | Monti Sibillini |
| AP2 | Medio Tenna |
| AP3 | Colline di Ascoli Piceno |
| AP4 | Colline litoranee di Fermo |
| AP5 | Colline litoranee di San Benedetto del Tronto |

## Massa Carrara

MS, codice ISTAT 045: 4 regioni agrarie.

| codice | nome |
|---|---|
| MS1 | Montagna della Lunigiana settentrionale |
| MS2 | Montagna della Lunigiana sud-orientale |
| MS3 | Montagna litoranea di Massa |
| MS4 | Colline della Lunigiana sud-occidentale |

## Lucca

LU, codice ISTAT 046: 7 regioni agrarie.

| codice | nome |
|---|---|
| LU1 | Garfagnana occidentale |
| LU2 | Garfagnana centrale |
| LU3 | Garfagnana orientale |
| LU4 | Montagna della Val di Lima lucchese |
| LU5 | Montagna litoranea della Versilia |
| LU6 | Pianura della Versilia |
| LU7 | Pianura di Lucca |

## Pistoia

PT, codice ISTAT 047: 3 regioni agrarie.

| codice | nome |
|---|---|
| PT1 | Montagna di Pistoia |
| PT2 | Colline della Val di Nievole |
| PT3 | Colline dell'Ombrone pistoiese |

## Firenze

FI, codice ISTAT 048: 10 regioni agrarie.

| codice | nome |
|---|---|
| FI1 | Alto Santerno e alto Lamone |
| FI2 | Alto Bisenzio |
| FI3 | Montagna di Vallombrosa |
| FI4 | Colline del Mugello |
| FI5 | Colline di Prato e del medio Valdarno |
| FI6 | Colline di Firenze |
| FI7 | Colline della Val d'Elsa inferiore |
| FI8 | Colline del Greve e del Pesa |
| FI9 | Colline di Incisa in Val d'Arno |
| FI10 | Pianura di Fucecchio |

## Livorno

LI, codice ISTAT 049: 3 regioni agrarie.

| codice | nome |
|---|---|
| LI1 | Colline litoranee di Livorno |
| LI2 | Colline litoranee di Piombino |
| LI3 | Arcipelago toscano |

## Pisa

PI, codice ISTAT 050: 6 regioni agrarie.

| codice | nome |
|---|---|
| PI1 | Colline del Valdarno inferiore |
| PI2 | Colline tra Era e Fine |
| PI3 | Colline dell'alto Cecina |
| PI4 | Colline litoranee del Monte Pisano |
| PI5 | Colline litoranee del medio Cecina |
| PI6 | Pianura di Pisa |

## Arezzo

AR, codice ISTAT 051: 6 regioni agrarie.

| codice | nome |
|---|---|
| AR1 | Casentino |
| AR2 | Alto Tevere |
| AR3 | Colline del Valdarno superiore |
| AR4 | Colline dell'Alta Valle Tiberina |
| AR5 | Colline della Media Val di Chiana |
| AR6 | Colline di Arezzo |

## Siena

SI, codice ISTAT 052: 7 regioni agrarie.

| codice | nome |
|---|---|
| SI1 | Versante orientale dell'Amiata |
| SI2 | Colline dell'alta Val d'Elsa |
| SI3 | Colline del Chianti |
| SI4 | Colline di Siena |
| SI5 | Colline di Val d'Arbia |
| SI6 | Colline dell'alta Val di Chiana |
| SI7 | Colline di Val d'Orcia |

## Grosseto

GR, codice ISTAT 053: 7 regioni agrarie.

| codice | nome |
|---|---|
| GR1 | Versante occidentale dell'Amiata |
| GR2 | Colline dell'Ombrone |
| GR3 | Colline del Fiora |
| GR4 | Colline litoranee di Follonica |
| GR5 | Colline litoranee dell'Albegna |
| GR6 | Isola del Giglio |
| GR7 | Pianura di Grosseto |

## Perugia

PG, codice ISTAT 054: 12 regioni agrarie.

| codice | nome |
|---|---|
| PG1 | Alto Chiascio |
| PG2 | Val Topina |
| PG3 | Alta Valnerina |
| PG4 | Montagna del Corno |
| PG5 | Colline di Città di Castello |
| PG6 | Colline del Trasimeno |
| PG7 | Colline di Perugia |
| PG8 | Colline di Assisi |
| PG9 | Colline del Nestore |
| PG10 | Colline di Todi |
| PG11 | Colline del Maroggia e del Clitunno |
| PG12 | Colline di Montefalco |

## Terni

TR, codice ISTAT 055: 6 regioni agrarie.

| codice | nome |
|---|---|
| TR1 | Montagna della Valnerina inferiore |
| TR2 | Colline del Paglia |
| TR3 | Colline di San Venanzo |
| TR4 | Colline del Tevere di Baschi |
| TR5 | Colline di Terni |
| TR6 | Colline del basso Nera |

## Viterbo

VT, codice ISTAT 056: 6 regioni agrarie.

| codice | nome |
|---|---|
| VT1 | Colline del Lago di Bolsena |
| VT2 | Colline del Fiora e del Marta |
| VT3 | Colline di Viterbo |
| VT4 | Colline del Cimino |
| VT5 | Colline di Orte e di Civitacastellana |
| VT6 | Pianura del Fiora e del Marta |

## Rieti

RI, codice ISTAT 057: 6 regioni agrarie.

| codice | nome |
|---|---|
| RI1 | Alto Tronto, Velino e Corno |
| RI2 | Montagna di Rieti |
| RI3 | Montagna del Turano |
| RI4 | Montagna del Salto |
| RI5 | Colline della Sabina nord-occidentale |
| RI6 | Colline del Farfa |

## Roma

RM, codice ISTAT 058: 16 regioni agrarie.

| codice | nome |
|---|---|
| RM1 | Alto Aniene |
| RM2 | Montagna nord-occidentale dei Lepini |
| RM3 | Colline dei Sabatini |
| RM4 | Colline del basso Tevere |
| RM5 | Colline della Sabina meridionale |
| RM6 | Colline dei Tiburtini |
| RM7 | Colline di Palestrina |
| RM8 | Colline dell'alto Sacco |
| RM9 | Colline litoranee della Tolfa |
| RM10 | Colline litoranee dei Colli Albani |
| RM11 | Pianura dell'Arrone |
| RM12 | Città di Roma |
| RM13 | Pianura dell'Aniene |
| RM14 | Porto e Maccarese |
| RM15 | Lido di Roma |
| RM16 | Pianura di Anzio e Nettuno |

## Latina

LT, codice ISTAT 059: 7 regioni agrarie.

| codice | nome |
|---|---|
| LT1 | Montagna sud-occidentale dei Lepini |
| LT2 | Colline dei Lepini |
| LT3 | Colline meridionali degli Ausoni |
| LT4 | Colline litoranee di Gaeta |
| LT5 | Isole Ponziane |
| LT6 | Pianura di Latina |
| LT7 | Pianura di Terracina e Fondi |

## Frosinone

FR, codice ISTAT 060: 10 regioni agrarie.

| codice | nome |
|---|---|
| FR1 | Monti Ernici |
| FR2 | Montagna tra il Liri e il Melfa |
| FR3 | Montagna orientale dei Lepini |
| FR4 | Monte Cairo |
| FR5 | Montagna delle Mainarde e Monte Maio |
| FR6 | Colline di Frosinone |
| FR7 | Colline del Liri |
| FR8 | Colline settentrionali degli Ausoni |
| FR9 | Colline del Rapido e del Liri inferiore |
| FR10 | Colline degli Aurunci |

## Caserta

CE, codice ISTAT 061: 8 regioni agrarie.

| codice | nome |
|---|---|
| CE1 | Matese sud-occidentale |
| CE2 | Colline di Roccamonfina |
| CE3 | Colline di Monte Maggiore |
| CE4 | Medio Volturno |
| CE5 | Colline di Caserta |
| CE6 | Colline litoranee di Sessa Aurunca |
| CE7 | Pianura del Volturno inferiore |
| CE8 | Piano campano settentrionale |

## Benevento

BN, codice ISTAT 062: 5 regioni agrarie.

| codice | nome |
|---|---|
| BN1 | Matese sud-orientale |
| BN2 | Alto Tammaro e alto Fortore |
| BN3 | Monti del Taburno e del Camposauro |
| BN4 | Colline del Calore irpino inferiore |
| BN5 | Colline di Benevento |

## Napoli

NA, codice ISTAT 063: 7 regioni agrarie.

| codice | nome |
|---|---|
| NA1 | Colline di Roccarainola e Visciano |
| NA2 | Colline litoranee di Napoli |
| NA3 | Colline litoranee della Penisola Sorrentina |
| NA4 | Isole di Capri, Ischia e Procida |
| NA5 | Piano campano sud-occidentale |
| NA6 | Piano campano sud-orientale |
| NA7 | Pianura di Nola e Pompei |

## Avellino

AV, codice ISTAT 064: 10 regioni agrarie.

| codice | nome |
|---|---|
| AV1 | Alto Cervaro |
| AV2 | Monte Partenio e Pizzo d'Alvano |
| AV3 | Alto Calaggio e alto Ofanto |
| AV4 | Montagna tra Calaggio e Ofanto |
| AV5 | Alto Sabato |
| AV6 | Alto Sele e alto Calore irpino |
| AV7 | Colline di Avella e del Vallo di Lauro |
| AV8 | Colline di Avellino |
| AV9 | Colline dell'Irpinia centrale |
| AV10 | Colline dell'Ufita |

## Salerno

SA, codice ISTAT 065: 17 regioni agrarie.

| codice | nome |
|---|---|
| SA1 | Versante meridionale dei Picentini |
| SA2 | Montagna tra alto Sele e Platano |
| SA3 | Monte Alburno |
| SA4 | Alto Calore |
| SA5 | Alto Mingardo e alto Bussento |
| SA6 | Colline orientali dei Picentini |
| SA7 | Medio Sele |
| SA8 | Medio Calore |
| SA9 | Colline del Vallo di Diano |
| SA10 | Colline del Cilento occidentale |
| SA11 | Colline del Cilento orientale |
| SA12 | Colline del Bussento |
| SA13 | Colline litoranee di Salerno |
| SA14 | Colline litoranee del Cilento |
| SA15 | Colline litoranee del Golfo di Policastro |
| SA16 | Agro Nocerino |
| SA17 | Piana del Sele |

## L'Aquila

AQ, codice ISTAT 066: 14 regioni agrarie.

| codice | nome |
|---|---|
| AQ1 | Alto Aterno e bacino di Campotosto |
| AQ2 | Montagna di L'Aquila |
| AQ3 | Versante meridionale del Gran Sasso |
| AQ4 | Altipiani di Navelli e di Prata d'Ansidonia |
| AQ5 | Altopiano di Rocca di Mezzo |
| AQ6 | Montagna della Conca Subequana e del medio Aterno |
| AQ7 | Alto Turano e alto Salto |
| AQ8 | Altopiano del Fucino |
| AQ9 | Valle Peligna |
| AQ10 | Valle Roveto |
| AQ11 | Montagna della Marsica sud-orientale |
| AQ12 | Valle del Sagittario |
| AQ13 | Altipiani tra Sangro e Gizio |
| AQ14 | Alto Sangro |

## Teramo

TE, codice ISTAT 067: 6 regioni agrarie.

| codice | nome |
|---|---|
| TE1 | Monti della Laga |
| TE2 | Versante settentrionale del Gran Sasso |
| TE3 | Colline di Teramo |
| TE4 | Colline del Mavone e del Fino |
| TE5 | Colline litoranee di Giulianova |
| TE6 | Colline litoranee di Roseto degli Abruzzi |

## Pescara

PE, codice ISTAT 068: 6 regioni agrarie.

| codice | nome |
|---|---|
| PE1 | Versante orientale del Gran Sasso (\*) |
| PE2 | Alto Pescara (\*) |
| PE3 | Versante nord-occidentale della Maiella (\*) |
| PE4 | Colline di Penne (\*) |
| PE5 | Colline del medio Pescara |
| PE6 | Colline litoranee di Pescara |

## Chieti

CH, codice ISTAT 069: 8 regioni agrarie.

| codice | nome |
|---|---|
| CH1 | Versante orientale della Maiella |
| CH2 | Montagna del medio Sangro |
| CH3 | Montagna del Trigno e del Sinello |
| CH4 | Colline nord-orientali della Maiella |
| CH5 | Colline del Trigno e del Sinello |
| CH6 | Colline litoranee di Chieti |
| CH7 | Colline litoranee di Ortona |
| CH8 | Colline litoranee di Vasto |

## Campobasso

CB, codice ISTAT 070: 11 regioni agrarie.

| codice | nome |
|---|---|
| CB1 | Alto Molise |
| CB2 | Montagna tra medio Trigno e Biferno |
| CB3 | Alto Volturno |
| CB4 | Montagna dell'alto Trigno e del Sannio settentrionale |
| CB5 | Montagna di Campobasso |
| CB6 | Matese settentrionale |
| CB7 | Medio Biferno |
| CB8 | Colline del Molise nord-orientale |
| CB9 | Colline del Volturno |
| CB10 | Colline del Molise sud-orientale |
| CB11 | Colline litoranee di Termoli |

## Foggia

FG, codice ISTAT 071: 11 regioni agrarie.

| codice | nome |
|---|---|
| FG1 | Montagna del Cervaro |
| FG2 | Colline di San Giovanni Rotondo |
| FG3 | Colline della Daunia |
| FG4 | Colline del Carapelle |
| FG5 | Colline litoranee del Gargano |
| FG6 | Basso Fortore |
| FG7 | Pianura del Lago di Lesina |
| FG8 | Tavoliere di Foggia |
| FG9 | Pianura delle Saline |
| FG10 | Pianura della Capitanata meridionale |
| FG11 | Isole Tremiti |

## Bari

BA, codice ISTAT 072: 9 regioni agrarie.

| codice | nome |
|---|---|
| BA1 | Murge di Andria |
| BA2 | Murge ofantine |
| BA3 | Murge di Bitonto |
| BA4 | Murge di Altamura |
| BA5 | Murge di Gioia del Colle |
| BA6 | Murge di Castellana |
| BA7 | Pianura di Barletta |
| BA8 | Pianura di Bari |
| BA9 | Pianura di Monopoli |

## Taranto

TA, codice ISTAT 073: 5 regioni agrarie.

| codice | nome |
|---|---|
| TA1 | Colline litoranee di Castellaneta (\*) |
| TA2 | Colline litoranee di Martina Franca (\*) |
| TA3 | Pianura di Massafra (\*) |
| TA4 | Pianura di Taranto (\*) |
| TA5 | Pianura di Manduria |

## Brindisi

BR, codice ISTAT 074: 3 regioni agrarie.

| codice | nome |
|---|---|
| BR1 | Colline litoranee di Ostuni |
| BR2 | Pianura di Latiano |
| BR3 | Pianura di Brindisi |

## Lecce

LE, codice ISTAT 075: 7 regioni agrarie.

| codice | nome |
|---|---|
| LE1 | Pianura di Copertino |
| LE2 | Pianura di Lecce |
| LE3 | Pianura di Nardò |
| LE4 | Pianura Salentina centrale |
| LE5 | Pianura di Otranto |
| LE6 | Pianura di Gallipoli |
| LE7 | Pianura di Leuca |

## Potenza

PZ, codice ISTAT 076: 13 regioni agrarie.

| codice | nome |
|---|---|
| PZ1 | Montagna di Avigliano e Muro Lucano |
| PZ2 | Montagna di Potenza |
| PZ3 | Montagna del Melandro |
| PZ4 | Alto Basento |
| PZ5 | Alto Agri |
| PZ6 | Montagna del medio Agri |
| PZ7 | Alto Sinni |
| PZ8 | Versante settentrionale del Pollino |
| PZ9 | Montagna litoranea di Maratea |
| PZ10 | Colline del Vulture |
| PZ11 | Colline di Venosa |
| PZ12 | Colline dell'alto Bradano |
| PZ13 | Colline del medio Sinni |

## Matera

MT, codice ISTAT 077: 8 regioni agrarie.

| codice | nome |
|---|---|
| MT1 | Montagna tra Basento e Sauro |
| MT2 | Colline di Irsina |
| MT3 | Medio Basento |
| MT4 | Colline di Matera |
| MT5 | Colline del Sauro e del Salandrella (\*) |
| MT6 | Colline tra Bradano e Salandrella (\*) |
| MT7 | Colline del basso Sinni (\*) |
| MT8 | Pianura di Metaponto (\*) |

## Cosenza

CS, codice ISTAT 078: 19 regioni agrarie.

| codice | nome |
|---|---|
| CS1 | Versante meridionale del Pollino |
| CS2 | Versante nord-orientale della Catena Costiera |
| CS3 | Sila Greca |
| CS4 | Sila Grande |
| CS5 | Versante sud-orientale della Catena Costiera |
| CS6 | Sila Piccola cosentina |
| CS7 | Montagna litoranea del Lao |
| CS8 | Montagna litoranea del Sangineto |
| CS9 | Montagna litoranea di Paola |
| CS10 | Colline di Oriolo |
| CS11 | Colline di Castrovillari |
| CS12 | Medio Crati occidentale |
| CS13 | Medio Crati orientale |
| CS14 | Colline di Cosenza |
| CS15 | Colline litoranee di Amendolara |
| CS16 | Colline litoranee di Rossano |
| CS17 | Colline litoranee di Cariati |
| CS18 | Colline litoranee di Amantea |
| CS19 | Piana di Sibari |

## Catanzaro

CZ, codice ISTAT 079: 19 regioni agrarie.

| codice | nome |
|---|---|
| CZ1 | Montagna di Savelli |
| CZ2 | Montagna del Reventino |
| CZ3 | Sila Piccola settentrionale |
| CZ4 | Sila Piccola meridionale |
| CZ5 | Montagna di Serra San Bruno |
| CZ6 | Colline del Lipuda e del Vitravo |
| CZ7 | Medio Neto |
| CZ8 | Colline dell'Amato |
| CZ9 | Colline dell'Ancinale |
| CZ10 | Colline occidentali del Mesima |
| CZ11 | Colline orientali del Mesima e dell'Angitola |
| CZ12 | Colline litoranee di Cirò |
| CZ13 | Colline litoranee di Capo Suvero |
| CZ14 | Colline litoranee di Catanzaro |
| CZ15 | Colline litoranee di Pizzo |
| CZ16 | Colline litoranee del Poro |
| CZ17 | Colline litoranee di Soverato |
| CZ18 | Piana del Marchesato |
| CZ19 | Piana di Sant'Eufemia |

## Reggio di Calabria

RC, codice ISTAT 080: 11 regioni agrarie.

| codice | nome |
|---|---|
| RC1 | Monte Arenella |
| RC2 | Montagna litoranea occidentale delle Serre |
| RC3 | Montagna litoranea orientale delle Serre |
| RC4 | Montagna litoranea settentrionale dell'Aspromonte |
| RC5 | Montagna litoranea meridionale dell'Aspromonte |
| RC6 | Colline litoranee del Mesima e Marepotamo |
| RC7 | Colline litoranee tra Assi e Torbito |
| RC8 | Colline litoranee di Reggio di Calabria |
| RC9 | Colline litoranee del Novito e del La Verde |
| RC10 | Colline litoranee di Capo Spartivento |
| RC11 | Piana di Rosarno |

## Trapani

TP, codice ISTAT 081: 6 regioni agrarie.

| codice | nome |
|---|---|
| TP1 | Colline del Belice e del Fiumefreddo |
| TP2 | Colline litoranee di Erice |
| TP3 | Isola di Pantelleria |
| TP4 | Pianura di Trapani |
| TP5 | Pianura di Mazara del Vallo |
| TP6 | Isole Egadi |

## Palermo

PA, codice ISTAT 082: 14 regioni agrarie.

| codice | nome |
|---|---|
| PA1 | Montagna di Corleone |
| PA2 | Madonie occidentali |
| PA3 | Madonie orientali |
| PA4 | Montagna litoranea delle Madonie |
| PA5 | Colline di Monreale |
| PA6 | Colline dell'Eleutero |
| PA7 | Colline del San Leonardo |
| PA8 | Colline del Belice Sinistro |
| PA9 | Colline di Alimena |
| PA10 | Colline litoranee di Carini |
| PA11 | Colline litoranee di Termini Imerese |
| PA12 | Pianura di Partinico |
| PA13 | Conca d'Oro |
| PA14 | Isola di Ustica |

## Messina

ME, codice ISTAT 083: 11 regioni agrarie.

| codice | nome |
|---|---|
| ME1 | Nebrodi nord-occidentali |
| ME2 | Nebrodi nord-orientali |
| ME3 | Alto Fantina e alto Mela |
| ME4 | Montagna litoranea dei Nebrodi |
| ME5 | Montagna litoranea di Messina |
| ME6 | Montagna litoranea dei Peloritani |
| ME7 | Colline litoranee del Tusa e del Santo Stefano |
| ME8 | Colline litoranee di Patti |
| ME9 | Colline litoranee di Milazzo |
| ME10 | Colline litoranee di Taormina |
| ME11 | Isole Lipari |

## Agrigento

AG, codice ISTAT 084: 8 regioni agrarie.

| codice | nome |
|---|---|
| AG1 | Versante meridionale dei Sicani |
| AG2 | Colline del Carbo |
| AG3 | Colline del Platani |
| AG4 | Colline del Salso e del Naro |
| AG5 | Colline litoranee di Agrigento |
| AG6 | Colline litoranee di Licata |
| AG7 | Pianura tra Belice e Platani |
| AG8 | Isole di Lampedusa e Linosa |

## Caltanissetta

CL, codice ISTAT 085: 5 regioni agrarie.

| codice | nome |
|---|---|
| CL1 | Colline dell'alto Platani |
| CL2 | Colline di Caltanissetta |
| CL3 | Colline del Disueri |
| CL4 | Colline litoranee di Butera |
| CL5 | Pianura di Gela |

## Enna

EN, codice ISTAT 086: 4 regioni agrarie.

| codice | nome |
|---|---|
| EN1 | Nebrodi meridionali |
| EN2 | Colline di Enna |
| EN3 | Colline del Salso |
| EN4 | Colline di Piazza Armerina |

## Catania

CT, codice ISTAT 087: 8 regioni agrarie.

| codice | nome |
|---|---|
| CT1 | Versante occidentale dell'Etna |
| CT2 | Versante litoraneo dell'Etna |
| CT3 | Colline del Gornalunga |
| CT4 | Colline di Caltagirone |
| CT5 | Colline nord-occidentali degli Iblei |
| CT6 | Colline litoranee di Paternò |
| CT7 | Colline litoranee di Acireale |
| CT8 | Piana di Catania |

## Ragusa

RG, codice ISTAT 088: 4 regioni agrarie.

| codice | nome |
|---|---|
| RG1 | Colline sud-occidentali degli Iblei |
| RG2 | Colline litoranee di Ragusa |
| RG3 | Colline litoranee di Modica |
| RG4 | Pianura di Vittoria |

## Siracusa

SR, codice ISTAT 089: 5 regioni agrarie.

| codice | nome |
|---|---|
| SR1 | Colline orientali degli Iblei |
| SR2 | Colline litoranee di Carlentini |
| SR3 | Colline litoranee di Noto |
| SR4 | Piana di Lentini |
| SR5 | Piana di Siracusa |

## Sassari

SS, codice ISTAT 090: 13 regioni agrarie.

| codice | nome |
|---|---|
| SS1 | Montagna del Goceano e di Alà |
| SS2 | Colline dell'Anglona |
| SS3 | Colline dell'alto Coghinas |
| SS4 | Colline del Logudoro occidentale |
| SS5 | Colline del Logudoro orientale |
| SS6 | Colline del Mellogu |
| SS7 | Colline dell'alto Tirso |
| SS8 | Arcipelago della Maddalena |
| SS9 | Colline litoranee della Gallura occidentale |
| SS10 | Colline litoranee della Gallura orientale |
| SS11 | Colline litoranee di Castelsardo |
| SS12 | Colline litoranee dell'alto Temo |
| SS13 | Pianura di Sassari |

## Nuoro

NU, codice ISTAT 091: 14 regioni agrarie.

| codice | nome |
|---|---|
| NU1 | Montagna di Bitti |
| NU2 | Gennargentu occidentale |
| NU3 | Gennargentu orientale |
| NU4 | Montagna della Barbagia Seulo |
| NU5 | Colline di Campeda e del Marghine |
| NU6 | Colline di Nuoro |
| NU7 | Colline del Mandrolisai e Barbagie occidentali |
| NU8 | Colline del Sarcidano |
| NU9 | Colline del Flumendosa e Flumineddu |
| NU10 | Colline litoranee di Bosa |
| NU11 | Colline litoranee di Posada |
| NU12 | Colline litoranee di Orosei |
| NU13 | Colline litoranee di Dorgali |
| NU14 | Colline litoranee dell'Ogliastra e del Salto di Quirra |

## Cagliari

CA, codice ISTAT 092: 17 regioni agrarie.

| codice | nome |
|---|---|
| CA1 | Colline del Lago Omodeo e del Monte Ferro |
| CA2 | Colline di Fordongianus |
| CA3 | Colline dell'Arborea |
| CA4 | Colline del Trexenta |
| CA5 | Colline dell'Iglesiente settentrionale |
| CA6 | Colline del Sarrabus |
| CA7 | Colline dell'Iglesiente meridionale |
| CA8 | Colline litoranee di Iglesias |
| CA9 | Colline litoranee di Capo Ferrato |
| CA10 | Colline litoranee del Sulcis |
| CA11 | Colline litoranee di Capo Carbonara |
| CA12 | Colline litoranee di Capo Teulada |
| CA13 | Tirso inferiore |
| CA14 | Campidano di Oristano |
| CA15 | Campidano di San Gavino |
| CA16 | Campidano di Serrenti |
| CA17 | Campidano di Cagliari |
