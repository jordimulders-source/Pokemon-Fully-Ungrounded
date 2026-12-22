# Ronde 7: nieuwe opzet (22 dec) — alleen beelden, wacht op Jordi
Antwoord op de feedback op de beta-wereld (letterlijk onderaan `../proto6/README.md`). Bouwer: `tools/concept/kaarten/landschap.py`, plekken: `proef7.py` (`proef7.py <map> [plek]` = beeld, met `rom` erbij = budgetmeting). Vrije vormen, hoogtes boven elkaar, paden die zelf hun trappen zoeken, wanden van elke hoogte, omgeving van mist, zee, lucht, sterren of zeebodem.

| Beeld | Plek | Past in het GBA-budget |
|---|---|---|
| `inkaklim.png` | Inkapad tot en met de League als één klim: dal, jacaranda's, kale rots, sneeuw | nee, wordt 2–3 aansluitende kaarten |
| `jungleafdaling.png` | lange route van de sneeuw naar de jungle, langs een rivier met watervallen | nee, wordt 2–3 aansluitende kaarten |
| `waterval.png` | de enorme waterval: vier stromen, twee trappen, over de rand lopen | nee, iets te groot en te veel verschillende metatiles (1190 van 1024) |
| `wolken.png` | Wolken: torens van wolk, regenboogbruggen, avondlucht | ja |
| `ruimte.png` | ruimtegebied: maanrots, koepels, planeten, nevels | bijna (metatiles 1115 van 1024) |
| `zeeroute.png` | waterroute: eilanden, rifmuren met gaten, donkere duikplekken, wrak, draaikolken | ja |
| `onderwater.png` | onderwaterroute: koraal, wrak, verzonken tempel | ja |
| `gletsjergrot.png` | grote grot met zalen, verdiepingen, lussen | nee (metatiles 1370 van 1024) |
| `zwammenrijk.png` | nieuw idee van Claude: gloeiend zwammenrijk onder de jungle | nee (metatiles 1435 van 1024) |
| `havenstad.png` | Havenstad: drie niveaus rond de haven, vuurtoren, kranen, schip | nee, te veel verschillende tegels |

Nog niets staat in de ROM of is beloopbaar getest. Te doen bij het inbouwen: trappen en paden nalopen (o.a. de zijtakken van de gletsjergrot en het zwammenrijk), kaarten opdelen, duiken/surfen/obstakels aansluiten. De bruggen, trappen en obstakels zijn nu alleen getekend.

## Metroidvania-voorstel (van Claude, nog niet besloten)
Uitgangspunt blijft `docs/concept/REGIO.md`: een obstakel ruim je één keer op en daarna is het voorgoed weg; geen Pokémon nodig.
- **Vroeg zien, later pakken:** elke plek heeft minstens één item of doorgang die je ziet maar nog niet haalt (eiland voorbij het rif, richel boven je, wolk naast de route).
- **Vier soorten obstakels:** doorns, ijswand, diep water (duiken), energieveld. Elk komt in minstens vier gebieden voor, zodat een nieuw middel overal tegelijk iets opent.
- **Afkortingen:** lange routes hebben sprongranden omlaag en één afkorting die je van de andere kant opent, zodat terugkomen snel gaat.
- **Lussen onder de grond:** grotten hebben minstens twee uitgangen in verschillende gebieden (gletsjergrot: pas en meer; zwammenrijk: jungle en verlaten ruïnes).
- **De ruimte in:** voorstel vanaf de Wolken, laat in het spel, via een energieveld achter de wolkentempel. Jordi kiest.
