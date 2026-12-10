
# Workout FIT Generator

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey)
![Format](https://img.shields.io/badge/Format-FIT-orange)
![Version](https://img.shields.io/badge/Version-1.0.0-green)

Pythonil põhinev käsureaprogramm korduvate
treeningute ajaloo taastamiseks FIT-failidena.

Programm võimaldab koostada tegelikult toimunud
treeningute hinnangulisi ajaloolisi kirjeid
nädalagraafiku ja kuupäevavahemiku põhjal.

Genereeritud faile saab importida FIT-vormingut
toetavatesse treeninguplatvormidesse, näiteks MapMyRun.

## Funktsioonid

- Muudetav nädalagraafik.
- Seadistatav kuupäevavahemik.
- Seadistatavad treeningute algusajad.
- Hinnanguliste kestuste vahemikud.
- Vahele jäetavad kuupäevad ja perioodid.
- Automaatne FIT-failide genereerimine.
- Duplikaatide vältimine.
- Kohalik konfiguratsioonifail.
- Eesti suve- ja talveaja arvestamine.
- Windowsi ja Linuxi tugi.

## Toetatud spordialad

| Sport | Toetatud |
|-------|----------|
| Basketball | Jah |
| Volleyball | Jah |
| Gym | Jah |
| Running | Jah |

## Nõuded

- Python 3.11 või uuem
- Windows või Linux
- Internetiühendus sõltuvuste paigaldamiseks

## Paigaldamine Windowsis

1. Laadi Python alla aadressilt:
   https://www.python.org/downloads/

2. Paigalda Python koos Python Launcheriga.

3. Laadi GitHubist projekt alla:
   Code > Download ZIP.

4. Paki ZIP-fail lahti.

5. Käivita `setup_windows.bat`.

6. Käivita `start_windows.bat`.

Järgmistel kasutuskordadel piisab
`start_windows.bat` käivitamisest.

## Paigaldamine Linuxis

Ava terminal projekti kaustas.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Programmi käivitamine:

```bash
.venv/bin/python generate.py
```

## Kasutamine

Programmi käivitamisel avaneb peamenüü.

```text
MAPMYRUN WORKOUT GENERATOR

1. Generate workouts
2. Change sport settings
3. Show current settings
4. Edit weekly schedule
5. Change date range
6. Manage excluded dates
0. Exit
```

### 1. Treeningute seadistamine

Vali `Change sport settings`.

Määra spordiala, tavapärane algusaeg,
hinnanguline kestuse vahemik ja algusaja
võimalik varieeruvus.

### 2. Nädalagraafiku koostamine

Vali `Edit weekly schedule`.

Vali nädalapäev ja sellel päeval toimuv
treening.

Ühele nädalapäevale saab määrata ühe treeningu.
Uus valik asendab eelmise.

### 3. Kuupäevavahemiku määramine

Vali `Change date range`.

Sisesta esimene ja viimane kuupäev.

Toetatud kuupäevavormingud:

- DD.MM.YYYY
- YYYY-MM-DD

### 4. Erandite lisamine

Vali `Manage excluded dates`.

Lisa perioodid, mille jooksul treeninguid
ei toimunud.

### 5. Failide genereerimine

Vali `Generate workouts`.

Kontrolli nädalagraafikut ja kuupäevavahemikku.

Kinnita, et treeningud tegelikult toimusid.

Genereeritud FIT-failid asuvad `workouts/` kaustas.

## MapMyRuni importimine

1. Logi MapMyRuni sisse.
2. Ava https://www.mapmyfitness.com/workout/import
3. Vali FIT-fail.
4. Impordi treening.
5. Kontrolli imporditud andmeid.

MapMyRun ei toeta ajalooliste treeningute
massimporti. Failid tuleb importida ükshaaval.

## Projekti struktuur

```text
workout-fit-generator/
├── generate.py
├── requirements.txt
├── setup_windows.bat
├── start_windows.bat
├── README.md
├── LICENSE
└── .gitignore
```

Automaatselt genereeritud failid:

```text
.venv/
config.json
workouts/
```

## Andmete täpsus

Programm ei mõõda füüsilist aktiivsust.

Genereeritud kestused ja algusajad võivad olla
hinnangulised. Programm on mõeldud ainult
tegelikult toimunud treeningute ajaloo taastamiseks.

Hinnangulisi kirjeid ei tohi käsitleda täpsete
mõõtmistulemustena.

Programm ei genereeri GPS-marsruute,
pulsiandmeid ega muid mõõtmata näitajaid.

## Privaatsus

Seadistused ja treeningufailid salvestatakse
kohalikult kasutaja arvutisse.

Programm ei vaja MapMyRuni parooli ega
ligipääsu kasutaja kontole.

## Tehnoloogiad

- Python
- fit-tool
- JSON
- Garmin FIT file format

## Piirangud

- Üks treening nädalapäeva kohta.
- Automaatset MapMyRuni üleslaadimist ei toetata.
- Importimise ühilduvus sõltub platvormist.
- Windowsi tugi vajab täiendavat testimist.

## Contributing

Veateated, parandusettepanekud ja pull request'id
on teretulnud.

## License

Litsents määratakse projekti avaldamisel.

## Disclaimer

Projekt ei ole seotud MapMyRuni, MapMyFitnessi
ega Garminiga.
