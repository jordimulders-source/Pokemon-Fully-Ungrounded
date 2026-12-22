# Ronde 7: nieuwe opzet (22 dec) — alleen beelden, wacht op Jordi
Antwoord op de feedback op de beta-wereld (letterlijk onderaan `../proto6/README.md`). Bouwer: `tools/concept/kaarten/landschap.py`, plekken: `proef7.py` (`proef7.py <map> [plek]` = beeld, met `rom` erbij = budgetmeting). Vrije vormen, hoogtes boven elkaar, paden die zelf hun trappen zoeken, wanden van elke hoogte, omgeving van mist, zee, lucht, sterren of zeebodem.

**Harde regel (Jordi, 22 dec: "dat wordt al mooier, maar het moet echt binnen de gba grenzen anders heeft het geen zin"):** elk beeld hier is gerenderd uit de echte GBA-data (tegels, paletten, metatiles) en past volledig, met marge voor gedrag (`proef7.py <map> <plek> rom` moet `PAST` geven). Een plek die niet past, wordt niet getoond.

| Beeld | Plek | Tegels getekend (max 1008) | Metatiles (max 1024, streef 960) |
|---|---|---|---|
| `waterval.png` | de enorme waterval | 1164 | 774 |
| `wolken.png` | Wolken | 1103 | 755 |
| `ruimte.png` | ruimtegebied | 937 | 744 |
| `zeeroute.png` | waterroute met duikplekken | 743 | 565 |
| `onderwater.png` | onderwaterroute | 671 | 496 |
| `gletsjergrot.png` | grote grot met zalen, verdiepingen, lussen | ±1080 | ≤960 |
| `zwammenrijk.png` | gloeiend zwammenrijk onder de jungle (idee van Claude) | 1294 | 906 |
| `inkaklim1`–`3.png` | klim van het dal naar de League (1 = onder) | 925 / 1028 / 951 | 761 / 879 / 743 |
| `jungleafdaling1`–`4.png` | van de sneeuw naar de jungle (1 = boven) | 987 / 1108 / 933 / 920 | 910 / 954 / 835 / 661 |
| `havenstad1`–`2.png` | havenwijk en bovenstad | 1398 / 1424 | 815 / 930 |

Boven 1008 worden bijna gelijke tegels samengevoegd; zichtbaar anders is dan hooguit 0,1% van het beeld, bij de Havenstad 0,6–0,7%. De delen van één plek overlappen: je wisselt op een stuk dat in beide kaarten hetzelfde is (warp op dezelfde plek).

Nog niets staat in de ROM of is beloopbaar getest. Bij het inbouwen: duiken, surfen, obstakels, sprongranden en de wissels tussen delen aansluiten; één zijtak in het zwammenrijk loopt nog dood.

## Metroidvania-voorstel (van Claude, nog niet besloten)
Uitgangspunt blijft `docs/concept/REGIO.md`: een obstakel ruim je één keer op en daarna is het voorgoed weg; geen Pokémon nodig.
- **Vroeg zien, later pakken:** elke plek heeft minstens één item of doorgang die je ziet maar nog niet haalt (eiland voorbij het rif, richel boven je, wolk naast de route).
- **Vier soorten obstakels:** doorns, ijswand, diep water (duiken), energieveld. Elk komt in minstens vier gebieden voor, zodat een nieuw middel overal tegelijk iets opent.
- **Afkortingen:** lange routes hebben sprongranden omlaag en één afkorting die je van de andere kant opent, zodat terugkomen snel gaat.
- **Lussen onder de grond:** grotten hebben minstens twee uitgangen in verschillende gebieden (gletsjergrot: pas en meer; zwammenrijk: jungle en verlaten ruïnes).
- **De ruimte in:** voorstel vanaf de Wolken, laat in het spel, via een energieveld achter de wolkentempel. Jordi kiest.
