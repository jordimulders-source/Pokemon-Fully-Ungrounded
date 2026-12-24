# Wat het muziekarchief leert: gen 1, gen 2 en Crown Tundra (24 dec)

Jordi: "ga maar alvast kijken of je leuke dingen haalt eruit nu deze nummers zijn toegevoegd qua muziektheorie". Naslag voor het gesprek; geen besluiten, niets hieruit in de game.
63 van de 202 nummers gemeten (gen 1: 14, gen 2: 29, Crown Tundra: alle 20). Gemeten uit mp3's = benaderd; "exact" = uit de MIDI's van Emerald/FireRed.

## 1. Wilde gevechten: thuis en een halve toon erboven
| Nummer | Thuis | Halve toon hoger | Weer thuis | Bron |
|---|---|---|---|---|
| Gen 1 | C, 2,0 s | C#, 5,4 s | 8,0 s | mp3 |
| Gen 2 Johto | G, 2,6 s | G#, 5,2 s | 7,8 s | mp3 |
| Gen 2 Kanto | C, 3 s | C#, 5 s | 9 s | mp3 |
| Ruby/Sapphire/Emerald | C | C# (tel 12) | tel 16 | exact |
| FireRed/LeafGreen | D | D# (tel 16) | | exact |

- Een halve toon is de kleinste stap en schuurt het hardst tegen thuis. Je bent dus nooit ver weg, maar het blijft onrustig.
- Zelfde afstand als D en Es in Dry Bones Burnout (`THEORIE.md`).
- **Intro als schaar (exact):** in beide gen 3-versies zakt de melodie in groepjes van vier halve tonen, elk groepje begint twee lager. In FireRed klimt de bas tegelijk (D# E F F# G G# A); in Emerald blijft hij vier tellen op G liggen en klimt daarna.
- Emerald zet de eerste melodie in 3-3-2 (lengtes 1,5 1,5 1), net als Realm Trio en Groudon/Kyogre.

## 2. Lavender Town: F# tegen F
- Klokje C G B F# (exact in FireRed, zelfde tonen in gen 1). C-F# is een tritonus. Het blijft doorlopen onder een melodie rond E.
- Gen 2 speelt hetzelfde klokje twee keer, laat het rond 7 s los en gaat verder met F in plaats van F#: F-aandeel van 7% naar 13%, F# van 9% naar 7%. Dat is gewoon C-groot, dus vriendelijk.
- Les: een bekend begin plus een andere toon vertelt dat een plek veranderd is.

## 3. Johto, wild gevecht: dag en nacht
- Zelfde noten (overeenkomst 0,95). Nacht is 3% langzamer en doffer: boven 1 kHz 12% van de energie tegen 20% overdag.
- Les: voor een nachtversie hoef je geen nieuw nummer te schrijven.

## 4. Crown Tundra
- **Leitmotif:** Crown Shrine (vanaf 7,2 s) en Calyrex Rides Again (vanaf 6,1 s) delen dezelfde passage: zelfde toonsoort en tempo, overeenkomst 0,965 (mediaan van alle paren 0,59). Bas daalt D C Bb en keert terug naar D.
- Tussen de andere nummers kwam geen betrouwbare overeenkomst uit de meting. Dat bewijst niet dat ze er niet zijn: een motief in een ander ritme mist deze zoeker.
- **The Crown Tundra opent met Ab, Bb, C** (0-5 s): twee geleende akkoorden uit C-mineur en dan C-groot. Klinkt als aankomen, groots. Rond 30 s komt Eb langs, ook geleend.
- Het nummer duurt 3:38 voor het herhaalt en wisselt sterk in volume; het ademt meer dan een route uit gen 1 (Route 1: 63 s met herhaling).

## Mogelijk bruikbaar (voorstel Claude, Jordi kiest)
- Wild gevecht: thuis plus halve toon als vloer, met eigen riff en melodie.
- Mamallpa's motief op een plek die verandert: zelfde motief, een toon anders.
- Aankomst op een grote plek: Ab Bb C in de toonsoort van dat nummer.

## Meten
`archief_rol.py` (mp3 naar toonhoogtes), `archief_noten.py` (lijnen lezen), `archief_zoek.py` (gedeelde passages); alle in `tools/grounded/`, met `S=<werkmap>` en mp3's in `$S/mz/<map>/`. Alleen de nodige mp3's ophalen: clone met `--filter=blob:none --no-checkout`, dan `checkout` met een padenlijst (nooit `ls-tree -l`, dat haalt elk bestand apart op).
