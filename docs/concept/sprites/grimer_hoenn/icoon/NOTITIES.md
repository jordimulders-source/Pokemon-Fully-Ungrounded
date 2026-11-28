# Party-icoon regionale Grimer (drolletje op het hoofd, 28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.

**Af = r2a. Palet: pal5** (`.iconPalIndex = 5`). Origineel: `graphics/pokemon/grimer/icon.png` (pal2). Pal5 benadert het best (69,7). Let op: er staat al een oud Ungrounded-icoon in `graphics/pokemon/grimer/hoenn/icon.png` (lichte tan, losse paarse pixels); niet aangeraakt.

## Zones
- c en b -> 6 bruin (front 8 (146,98,54) ligt even ver van 6 als van 14 (60 / 60,6): warm blijft warm; front 7 -> 6), e -> 14.
- Oog: wit 3 blijft, oogschaduw 5 -> 2 (front (172,180,189)), pupil f. Mond 2 -> 2 (front-tong (172,180,189)).

## Drolletje (Jordi: "grimer en muk hebben alleen een drolletje op het hoofd gekregen")
- Onderdeel uit de front: rijen 6-16, kolommen 24-33, exacte 2×-reductie met regels (omlijning wint bij ≥ 2 van 4, anders meerderheid; kolomoffset 1) -> 6×6, omlijning al dicht.
- Kleuren: b -> 15, licht 6 -> 7, 7/8 -> 6, 9 -> 14, a (88,54,26) -> 14 (dichtstbij is 15, maar dat is de omlijning; als vulling 14).
- Plek: kolom 0 -> x13, onderste rij -> y12 (de bovenste kopomlijning; de punt leunt naar rechts zoals in de front). Frame 2: 1 px lager, met de kop mee.
- Pixelfixes: (13,12) en (18,12) houden de kopomlijning 15 naast de drolvoet. Verder geen.

## Rondes
- r1: b -> 14: onderlijf grijs, viel negatief op. r2b: c -> 7, te licht (zoals het oude hoenn-icoon). r2a gekozen.

## Check: 17/17

## Schaduwronde (28 nov, Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste")
Elke toonlaag van het origineel een eigen paleettoon in dezelfde volgorde. Vorige af-versie in `af_oud/`.
- **Af = r3:** c 7 / b 6 / e 14 (pal5 heeft maar twee bruinen). Bovenkant wordt lichter dan de front-middentoon. Proef r3x (c 6 / b 14 / e 15) liet het onderlijf weer grijs worden. Drol ongewijzigd. Check 17/17.
- Jordi: "lichtbruine grimer en muk niet erg" (r3 blijft af).
