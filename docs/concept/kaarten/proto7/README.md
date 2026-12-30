# Ronde 7: nieuwe opzet (22 dec) — beloopbaar in de ROM
Antwoord op de feedback op de beta-wereld (letterlijk onderaan `../proto6/README.md`). Bouwer: `tools/concept/kaarten/landschap.py`, plekken: `proef7.py` (`proef7.py <map> [plek]` = beeld, met `rom` erbij = budgetmeting). Vrije vormen, hoogtes boven elkaar, paden die zelf hun trappen zoeken, wanden van elke hoogte, omgeving van mist, zee, lucht, sterren of zeebodem.

**Harde regel (Jordi, 22 dec: "dat wordt al mooier, maar het moet echt binnen de gba grenzen anders heeft het geen zin"):** elk beeld hier is gerenderd uit de echte GBA-data (tegels, paletten, metatiles) en past volledig, met marge voor gedrag (`proef7.py <map> <plek> rom` moet `PAST` geven). Een plek die niet past, wordt niet getoond.

| Beeld | Plek | Tegels getekend (max 1008) | Metatiles (max 1024, streef 960) |
|---|---|---|---|
| `waterval.png` | de enorme waterval | 1194 | 784 |
| `wolken.png` | Cloud Concourse (Wolken) | 1164 | 740 |
| `ruimte.png` | ruimtegebied | 971 | 744 |
| `zeeroute.png` | waterroute met duikplekken | 766 | 575 |
| `onderwater.png` | onderwaterroute | 691 | 507 |
| `gletsjergrot.png` | grote grot met zalen, verdiepingen, lussen | 1040 | 952 |
| `zwammenrijk.png` | gloeiend zwammenrijk onder de jungle (idee van Claude) | 1321 | 905 |
| `inkaklim1`–`3.png` | klim van het dal naar de League (1 = onder) | 1029 / 1057 / 1066 | 926 / 904 / 857 |
| `jungleafdaling1`–`4.png` | van de sneeuw naar de jungle (1 = boven) | 902 / 1108 / 1062 / 968 | 700 / 978 / 983 / 759 |
| `havenstad1`–`2.png` | havenwijk en bovenstad | 1375 / 1453 | 818 / 930 |

Boven 1008 worden bijna gelijke tegels samengevoegd; zichtbaar anders is dan hooguit 0,1% van het beeld, bij Malos Aires (Havenstad) 0,6–0,7%. De delen van één plek overlappen: je wisselt op een stuk dat in beide kaarten hetzelfde is (warp op dezelfde plek).

## Oordeel van Jordi (22 dec)
- Beelden: "yes degelijke vooruitgang voor nu, de rest gaan we op maatwerk fixen".
- "zijn die kleuren nou opeens super effen?", "ah want texturen zijn wel echt belangrijk", "want definitie zorgt ervoor dat iets mooi eruit ziet". Daarop kregen gras, sneeuw, wolk, grotvloer en aarden paden structuur tot aan de randen, binnen het budget (`textuur_voor_na.png`).

## In de game
16 kaarten, verbonden met de beta-wereld van ronde 6. Uitgangen: `UIT` in `nieuw7.py`; teksten, wilde Pokémon, items en verbindingen: `sielo_regio.py`. Een plek met delen wissel je halverwege een trap.

Voorlopige keuzes van Claude, allemaal nog te wijzigen:
- **Surfen en duiken:** een zeeman op de pier van Malos Aires geeft HM Surf en HM Dive. De HM in de tas is genoeg: geen badge en geen Pokémon die de move kent.
- **Azul Strait (Zeeroute)** tussen Malos Aires en Rio de Saudade (Strandstad); de duikplekken (donker water) leiden naar de onderwaterroute.
- **Ruimte** via de koepel van de wolkentempel; **zwammenrijk** via de holle boom onder in de jungleafdaling.
- **League:** het oude plein ligt achter de tempeldeur boven aan Inti Trail (Inkapad).
- **Nog niet:** obstakels (doorns, ijswand, energieveld) zijn alleen decor; items op losse eilandjes in de wolken zijn niet geplaatst; geen trainers in de nieuwe gebieden (de trainernummers zijn op).

## Metroidvania-voorstel (van Claude, nog niet besloten)
Uitgangspunt blijft `docs/concept/REGIO.md`: een obstakel ruim je één keer op en daarna is het voorgoed weg; geen Pokémon nodig.
- **Vroeg zien, later pakken:** elke plek heeft minstens één item of doorgang die je ziet maar nog niet haalt (eiland voorbij het rif, richel boven je, wolk naast de route).
- **Vier soorten obstakels:** doorns, ijswand, diep water (duiken), energieveld. Elk komt in minstens vier gebieden voor, zodat een nieuw middel overal tegelijk iets opent.
- **Afkortingen:** lange routes hebben sprongranden omlaag en één afkorting die je van de andere kant opent, zodat terugkomen snel gaat.
- **Lussen onder de grond:** grotten hebben minstens twee uitgangen in verschillende gebieden (gletsjergrot: pas en meer; zwammenrijk: jungle en verlaten ruïnes).
- **De ruimte in:** voorstel vanaf Cloud Concourse, laat in het spel, via een energieveld achter de wolkentempel. Jordi kiest.
