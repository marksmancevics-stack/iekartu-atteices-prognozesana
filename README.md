# Iekārtas atteices prognozēšana

## Par projektu

Šajā darbā izmantoju AI4I 2020 datu kopu, lai pēc iekārtas sensoru rādītājiem mēģinātu noteikt, vai varētu notikt iekārtas atteice.

Datu kopā ir gaisa un procesa temperatūra, rotācijas ātrums, griezes moments un instrumenta nolietojums. Dati ir sintētiski, nevis paņemti no vienas konkrētas rūpnīcas iekārtas.

## Projekta struktūra

```text
iekartu_kopesanas_modelis/
├── dati/
│   ├── ai4i2020.csv
│   └── AVOTS.txt
├── tirisana.py
├── modelis.py
├── tirs.csv
├── rezultati.md
├── requirements.txt
└── README.md
```

## Nepieciešamās bibliotēkas

- Python 3
- pandas
- scikit-learn

Bibliotēkas var uzinstalēt ar komandu:

```bash
pip install -r requirements.txt
```

## Kā palaist projektu

1. Oriģinālais `ai4i2020.csv` fails jau atrodas mapē `dati/`. Ja to vajag lejupielādēt vēlreiz, to var atrast [UCI datu kopas lapā](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset).
2. Pārbaudi, vai `ai4i2020.csv` atrodas mapē `dati/` kopā ar `AVOTS.txt`.
3. Atver termināli projekta mapē un palaid datu tīrīšanu:

```bash
python tirisana.py
```

4. Pēc tam palaid modeli:

```bash
python modelis.py
```

Pirmais skripts izveido `tirs.csv`, bet otrais izvada modeļa un bāzes līnijas precizitāti, kā arī kļūdu skaitu. Šajā datu kopā tīrīšanas laikā tika izņemtas 27 rindas, kurās kopējā atteices atzīme nesakrita ar atteices veidu atzīmēm.

## Ko dara skripti

- `tirisana.py` nolasa oriģinālo CSV, pārbauda dublikātus un datu tipus, izņem rindas ar tukšām vai savstarpēji pretrunīgām atteices atzīmēm un saglabā sakārtotos datus.
- `modelis.py` sadala datus apmācības un testa daļā, apmāca Random Forest modeli un salīdzina to ar vienkāršu bāzes līniju.
- `rezultati.md` apraksta iegūtos rezultātus un izvērtē, kā prognozi drīkst izmantot.

## Svarīgi

Modelis ir tikai palīglīdzeklis. Tas pats nedrīkst izslēgt vai vadīt reālu iekārtu. Datu kopa ir sintētiska, tāpēc rezultāti automātiski nepierāda, ka modelis darbotos tikpat labi īstā ražošanā.
