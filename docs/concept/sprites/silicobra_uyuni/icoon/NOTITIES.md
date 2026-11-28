# Party-icoon Uyuni-Silicobra (28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.
Jordi: "kijk maar of je silicobra kan doen met een lichte pixel fix" (eerder: "bijna helemaal maar wijkt in de nek/hoofd af").

**Af = r3a. Palet: pal3** (`.iconPalIndex = 3`). Origineel: `graphics/pokemon/silicobra/icon.png` (pal1). Pal3 benadert het best (47,7): turquoise 5/4 voor oog en halsband, oker 9, wit/grijs.

## Zones
- Kap: licht c -> 11 (front (228,220,202): 11 afstand 44, 2 afstand 51, bijna gelijk -> warme tint; variant met 2 in `r1b/`), olijf 9 -> 9 oker (front (176,160,136)), e (kapnaden) blijft.
- Snuit/lijf: 3 -> 3, lichtgeel b -> 2 (front (220,204,170)), 1 -> 1.
- Oog: groen 5 -> turquoise 5 (front-iris (96,204,192)); half dichte lid (f) en opbouw van het origineel blijven.

## Lichte pixelfix nek/hoofd (alleen bestaande pixels binnen het silhouet omgekleurd, geen silhouetwijziging)
De halsband zit in de front direct onder de kop (±14 % van de hoogte = ±3 icoonrijen) en loopt rechts omhoog langs de achterkop; daaronder is de nek lijf.
- Rij 20: (18,20) (19,20) -> 5, (20,20) (21,20) -> 4 (onderkant achterkop, was olijf).
- Rij 21: (14..16,21) -> 5 (was e: onderkant kop), (17..19,21) -> 5, (20,21) -> 4.
- Rij 22: (18,22) -> 5, (19,22) -> 4. Rij 23 (nek onder de band) blijft oker 9 = lijf.
- 13 px; licht linksboven, schaduw rechtsonder.

## Rondes
- r1a/r1b: alleen de olijfnek turquoise: band nauwelijks zichtbaar.
- r2a: band onder de kop en langs de achterkop, met lichte rand 6: die las als lila streep. r3a: band alleen 5/4.

## Check: 16/17
- NEE hoekig 0,36: het origineel faalt zelf ook (0,36).

## Schaduwronde (28 nov, Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste")
Elke toonlaag van het origineel een eigen paleettoon in dezelfde volgorde. Vorige af-versie in `af_oud/`.
- **Af ongewijzigd (r3a, ook in `af/`):** kap 11 / 9 / 14, snuit en lijf 3 / 2 / 1, halsband 5 / 4: elke laag had al een eigen toon in de volgorde van het origineel.
