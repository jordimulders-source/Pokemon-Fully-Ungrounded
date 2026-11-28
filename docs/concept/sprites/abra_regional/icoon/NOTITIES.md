# Party-icoon regionale Abra (paletwissel, 28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.
Jordi: "verder vind ik het prima als je abra en mr mime gewoon een pallette swap doet". Geen vorm- of kenmerkwijziging.

**Af = r2. Palet: pal2** (`.iconPalIndex = 2`, zoals het origineel). De front is grijs; de grijzen zijn in alle paletten vrijwel gelijk (pal3/4 scoren iets lager alleen doordat de donkerste blauwgrijze plaat daar naar blauw 4 zou gaan).

## Zones
- Geel 9 -> 2 (front (180,179,191)), donkergeel 8 -> 1 (front (130,126,150)), lichtbruin 7 en wit 3 -> 2, bruin pantser 6 -> 14 (front (89,88,103)), e blijft.
- Staart (x ≥ 22, y ≤ 23): 9 -> 1, 8 -> 14 (r2; de staart is in de front middengrijs).
- Ogen: de dichte spleetogen van het origineel blijven (front: ogen dicht).

## Pixelfixes: geen.

## Check: 14/17
- NEE kleuren 4: de front is alleen grijs.
- NEE binnenlijnen 0,270: het pantser (14) telt als donker.
- NEE hoekig 0,34: het origineel faalt zelf ook (0,34).

## Schaduwronde (28 nov, Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste")
Elke toonlaag van het origineel een eigen paleettoon in dezelfde volgorde. Vorige af-versie in `af_oud/`.
- **Af = r3:** lijf al 2 / 1 / 14; nieuw: binnen-e naast het pantser -> 15, zodat het pantser twee tonen heeft (14 + schaduw 15). Klein verschil. Check 14/17.
