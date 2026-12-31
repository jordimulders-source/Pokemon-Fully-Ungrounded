# Battle! Wild (gestart 31 dec, ronde 1 afgekeurd)

## Jordi, letterlijk (31 dec)
- Over joropo, surfrock, currulao, champeta en forró: "allemaal tof, maar geen echte wild battle themes".
- "Ik wil inspiratie halen uit Dry Bones Burnout"; "Wat ik tof vind is die salsa piano, maar dan daar een opzwepende battle theme van maken waar diverse invloeden uit genres in zitten, dansbaar, ritmisch, opzwepend".
- "gezien het in de hele regio gaat spelen is een pan-amerikaans theme ook goed passend".
- "ik sluit niet uit dat er meerdere wild themes komen".
- "de eerdere salsa proef was zonder bladmuziek en goede inspiratie erbij. Je moet je niet blind staren op de genres die je net in clips stuurt, denk breed".
- "en kijk wat goed zou klinken"; "niet mixen om het mixen"; "keccles is lager tempo dan wat ik hier van plan ben".

## Wat we weten van Dry Bones Burnout
- Ontleed aan bladmuziek van Jordi: `../THEORIE.md` (Salsapiano en het hoofdnummer).
- Super Mario Wiki, via een zoekresultaat en niet zelf gelezen: big band en mariachi, D harmonisch mineur, 130 bpm, 3/4; sax, accordeon, mariachitrompetten, piano in de begeleiding.
- Dus een piano in montunostijl, maar in drieën; salsa is in vieren.

## Ronde 1 (31 dec, afgekeurd)
Vier begeleidingen **zonder melodie** (wat koper als aanzet), om te kiezen welk pianoritme en welke dans het wordt. Per clip een idee. Bron: `tools/grounded/fu_wild.py`; opnames uit de game-engine in `r1/`; niet in de ROM. Noten van Claude, uit de vaste ritmes van het genre; niet gemeten aan opnames.

| Clip | Idee | Tempo | Tijden |
|---|---|---|---|
| `r1/drieen.mp3` | maat van 4 x 3 en maat van 3 x 4 om en om; het dichtst bij Dry Bones Burnout | 176, in drieën | 0:04 bas en drums, 0:08 trombone, 0:13 koperstoten |
| `r1/salsa.mp3` | echte salsapiano op clave 2-3, bas zet het akkoord te vroeg in | 236 | 0:04 band, 0:08 koebel, 0:16 koper |
| `r1/boogaloo.mp3` | salsapiano in blokken op een soulbeat, klappen op 2 en 4 | 172 | 0:03 band, 0:08 trombone, 0:17 naar de break, 0:20 terug |
| `r1/neworleans.mp3` | rumba links (3+3+2), triolen rechts, tuba en paradetrom | 212, licht swingend | 0:05 tuba, 0:09 trombone, 0:14 volle band |

- Keccles staat op 190. Boogaloo telt lager (172), maar heeft de zwaarste tel op 2 en 4.
- Gemeten: 0 noten weggevallen, geen botsende lange tonen, 5,5 tot 6,4 melodische inzetten per seconde (Keccles 6,2; wild gevecht Emerald 6,8). Het basritme verschilt per clip; drie verschillende basklanken.
- De piano draagt nu alles: dat hoort bij deze proef, in het echte nummer komen er eigen lijnen bij.

## Oordeel Jordi op ronde 1 (31 dec): alle vier afgekeurd
"nee dit klinkt nergens naar"; "maar je doet ook teveel meteen"; "dit moeten we geleidelijker aan doen om goed een nummer te bouwen". Niet op doorbouwen.
- Wat er mis is volgens Claude (niet door Jordi gezegd): patronen uit het geheugen in plaats van uit een echt nummer; per clip een of twee pianomaten die met andere akkoorden herhaald worden, bijna even hard en precies op het raster; geen idee dat blijft hangen.
- Voorstel, wacht op Jordi: eerst een echt voorbeeld (bladmuziek of opname van Dry Bones Burnout), daarvan een studie van een paar maten buiten de ROM om klank en speelwijze goed te krijgen, dan pas een eigen riff.

## Ronde 2, stap 1: alleen het pianoritme (31 dec, wacht op Jordi)
Jordi: "Ik wil idd in eerste instantie het piano ritme want dat is de ruggengraat".
- `r2/piano_studie.mp3`: oefening buiten de ROM, alleen piano. Linkerhand van de piano-intro van Dry Bones Burnout, 5+5+2 zestienden (aanslagen 0 2 3 5 7 8 10 van 12), 130 bpm in 3/4, D en Es, uit `../THEORIE.md`.
- Aanname van Claude: het octaaf, de aanslagsterkte en dat de akkoorden om de twee maten wisselen. De rechterhand ontbreekt.
- Een volgend ritme moet van onszelf zijn.

## Ronde 2, stap 1b: eigen pianoriff (31 dec, wacht op Jordi)
Het ritme van de studie vond Jordi "prima". Op zijn "ja" een clip met alleen piano: `r2/piano_riff.mp3` (bron: `piano_riff` in `fu_wild.py`; niet in de ROM).
- Zelfde scheve ritme (5+5+2), eigen noten, G-mineur, 138 bpm in 3/4 (studie: 130). Akkoorden: Gm Gm Cm D Gm Eb Cm D.
- Speelwijze uit `../THEORIE.md`: octaven op de zware aanslagen, twee binnennoten ertussen, links een octaaf lager.
- Om de maat valt tel 1 weg, omdat het akkoord al net voor de maatstreep komt.
- **Andere piano (31 dec, wacht op Jordi):** op zijn voorstel dezelfde riff met de staande piano van het afrobeat battle theme (VSCO-2-CE, CC0): `r2/piano_riff_staande_piano.mp3`. Noten gelijk, alleen de klank is anders. Nagespeeld buiten de game-engine en zonder stemmenlimiet; maken: `fu_wild_piano.py`. In de ROM ±100 tot 170 KB (schatting uit `../afrobeat/README.md`), gedeeld door beide nummers.

## Ronde 2, stap 1c: montuno (31 dec, wacht op Jordi)
Jordi over 1b: "ik vind het nog niet genoeg salsa, het stuitert teveel en te snel". Over de staande piano zei hij niets; die is aangehouden.
- Oorzaak volgens Claude: het Dry Bones-ritme in drieën, met korte losse nootjes, was als basis genomen; dat is geen salsapatroon.
- `r2/piano_montuno.mp3` (bron: `piano_montuno` in `fu_wild.py`, klank via `fu_wild_piano.py`, niet uit de game-engine): 4/4, 200 bpm, clave 2-3. Maat 1 op 1, 2, 2&, 3&, 4&; maat 2 op 1&, 2&, 3&, 4&. Octaaf en twee binnennoten om en om, elke noot klinkt door tot de volgende.
- Aanslagen per seconde: 3,8 (1b: 5,0). G-mineur, acht maten, twee keer.

## Ronde 2, stap 1d: montuno 2 (31 dec, wacht op Jordi)
Gemaakt naar het echte blad dat Jordi stuurde (Aguanile, `../THEORIE.md`). Over 1c heeft hij nog niets gezegd.
- `r2/piano_montuno2.mp3` (bron: `piano_montuno2` in `fu_wild.py`): zelfde ritme en bouw als op het blad, eigen akkoorden (Gm Es Cm D, twee maten elk) en eigen lijn. 200 bpm, gelijk aan 1c; het blad staat op 220.
- Verschil met 1c: geen octaven rechts, een lijn in kleine stapjes, tweeklanken maar twee keer per akkoord, maat 2 landt op tel 3 en 4. De linkerhand volgt de lijn een octaaf lager (keuze van Claude).

## Ronde 2, stap 1e: montuno 3 (31 dec, wacht op Jordi)
Jordi over 1d: "ik mis er iets in, het mag meer battle theme, iets vrolijker, opzwepender".
- `r2/piano_montuno3.mp3` (bron: `piano_montuno3` in `fu_wild.py`): het salsaritme van 1d blijft. Nieuw: 220 bpm (tempo van het blad), elke maat een akkoord hoger (Gm Bes C D Es F) tot G-majeur, twee maten aanloop, een stop met opstapje, tweede keer extra grepen.

## Ronde 2, stap 1f: montuno 4 (31 dec, wacht op Jordi)
Jordi over 1e: "de piano klinkt dof, verder wel een goed idee, al wordt die soms iets te hoog en iets too much".
- `r2/piano_montuno4.mp3` (bron: `piano_montuno4` in `fu_wild.py`; klank: `fu_wild_piano.py ... 18`). Zelfde idee en tempo.
- **Dof:** boven ±1,5 kHz tot 18 dB erbij in de pianosamples; aandeel boven 2 kHz van 0,6% naar 5,5%, boven 5 kHz vrijwel niets.
- **Te hoog:** alles een kwart lager; hoogste noot van D6 naar A5.
- **Too much:** de extra grepen van de tweede keer weg, en de loop bij de top van vijf naar drie noten.

## Ronde 2, stap 1g: montuno 5 (31 dec, wacht op Jordi)
Jordi over 1f: "ik twijfel of maat 3 en 4 niet te hoog worden, wat vind jij als je naar muziektheorie kijkt"; op het voorstel hieronder: "akkoord".
- `r2/piano_montuno5.mp3` (bron: `piano_montuno5`): zelfde akkoorden, ritme, tempo en klank. De hand blijft liggen (omkeringen) in plaats van met elk akkoord mee te schuiven. Hoogste noot per maat van de riff: A A B C# D E F# (was A C D E F G A).
- Reden: vingers verschuiven in plaats van de hele hand hoort bij een montuno, de top komt pas in maat 7, en er blijft ruimte boven voor een melodie.
