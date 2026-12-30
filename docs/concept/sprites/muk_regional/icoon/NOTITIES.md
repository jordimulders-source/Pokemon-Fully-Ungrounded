# Party-icoon regionale Muk (drolletje op het hoofd, 28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.

**Af = r2b. Palet: pal5** (`.iconPalIndex = 5`). Origineel: `graphics/pokemon/muk/icon.png` (pal2). Oud Ungrounded-icoon in `graphics/pokemon/muk/hoenn/icon.png` niet aangeraakt.

## Zones
- c -> 6, b -> 6, e/4 -> 14, oog 3/5 -> 3/2, mond 1/2 blijven.
- **Afwijking van de strenge paletregel (twijfel voor Jordi):** de hoofdkleur van de front-Muk (116,74,38) ligt het dichtst bij 14 (afstand 60) en niet bij 6 (100). Strikt (r1a) wordt het onderlijf grijs; dat valt negatief op. r2b houdt bruin (6). r1a staat als alternatief in `r1a/`.

## Drolletje
- Onderdeel uit de front: rijen 10-21, kolommen 13-30; rijen/kolommen schrappen met factor 1/3 in x en y (rijen 1,3,4,6,8,10, kolommen 0,3,6,9,12,15) -> 6×6. Een 2×-reductie (9 breed) paste niet tussen kop en opgeheven arm.
- Kleuren als bij Grimer (b -> 15, 6 -> 7, 7/8 -> 6, 9/a -> 14).
- Plek: kolom 0 -> x8, onderste rij -> y13 (bovenste kopomlijning), links van de arm. Frame 2: 1 px lager.
- Pixelfixes (omlijning sluiten waar het schrappen een gat liet): (12,9), (9,10), (9,11), (13,11), (8,12), (13,12) -> 15 (frame 2 dezelfde, 1 px lager).
- r1: andere rijen (zonder de lichte bovenkant per laag) en 3 fixes; r2: rijen 4 en 8 voor de lichte laagbovenkant zoals de front.

## Check: 15/17
- NEE hoogte 25 (doel ±22) en onderkant 31: het origineel faalt op precies dezelfde twee (zelfde maten).

## Schaduwronde (28 nov, Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste")
Elke toonlaag van het origineel een eigen paleettoon in dezelfde volgorde. Vorige af-versie in `af_oud/`.
- **Af = r3:** c 7 / b 6 / e+4 14, zoals Grimer; proef r3x (c 6 / b 14 / e 15) gaf een grijs onderlijf. Drol en fixes ongewijzigd. Check 15/17 (zelfde als het origineel).
- Jordi: "lichtbruine grimer en muk niet erg" (r3 blijft af).
