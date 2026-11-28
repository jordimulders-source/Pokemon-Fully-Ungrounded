# Party-icoon bokser-Mr. Mime (paletwissel, 28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.
Jordi: "verder vind ik het prima als je abra en mr mime gewoon een pallette swap doet". Geen vorm- of kenmerkwijziging (geen snor, geen aparte handschoen rechts).

**Af = r2. Palet: pal0** (`.iconPalIndex = 0`, zoals het origineel). Zwart-wit; grijzen in alle paletten vrijwel gelijk.

## Zones
- Haar en schoenen: blauw 9 -> 14, lichtblauw 8 -> 1 (front zwart/donkergrijs).
- Gezicht en benen: roze b -> 3 wit, roze schaduw a -> 2 (front (208,208,208)).
- Rood 6 (schouders, lijf) -> 1 (front-schouderstukken (112-144)).
- Linkerhand (x ≤ 10, y 20-24): wit -> donkergrijze bokshandschoen (1 -> 14, 2/3 -> 1).
- r2: broekje (x 11-18, y 23-24): 2/3 -> 1, e/6 -> 14 (front donkergrijs (80,80,80)).
- Oog: opbouw van het origineel (wit met pupil).

## Pixelfixes: geen.

## Check: 12/17
- NEE kleuren 5 en binnenlijnen 0,280: zwart-witte front; haar/handschoen/broek (14) tellen als donker.
- NEE hoogte 18 (doel ±23), omlijning boven/onder 65/65, pose IoU 0,47: alle drie faalt het origineel zelf ook (de front heeft een andere pose; paletwissel).

## Schaduwronde (28 nov, Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste")
Elke toonlaag van het origineel een eigen paleettoon in dezelfde volgorde. Vorige af-versie in `af_oud/`.
- **Af = r3:** handschoen 3 2 / 2 1 / 1 14 (was 2 en 3 beide 1), broekje 3 1 / 2 14. Haar 8 1 / 9 14 en gezicht b 3 / a 2 hadden al volgorde. Check 12/17; binnenlijnen nu 0,309.
