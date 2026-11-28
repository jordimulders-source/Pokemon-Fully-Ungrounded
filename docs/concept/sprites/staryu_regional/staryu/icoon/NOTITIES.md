# Party-icoon regionale Staryu (koekje, 28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.

**Af = r6. Palet: pal5** (`.iconPalIndex = 5`). Origineel: `graphics/pokemon/staryu/icon.png` (pal2). Pal5 benadert de koek het best (gemiddelde afstand 51,0).

## Zones
- Koek: licht 7 -> 7 (244,198,118), middentoon 6 -> 13 oranje (front (228,160,72)), schaduw 1 -> 10 (front (198,112,50), afstand 25), e -> 14.
- Gouden ring rond de kern bestaat in de front niet (koek loopt door tot de kern): 9 en 8 -> 13; de binnenlijnen van de ring bovenaan -> 10.
- Kern 3×3: rood 10 met witte glans linksboven (origineel wit midden: (13,22) en (12,23) blijven 3, (13,23) -> 10); donkere rand e blijft. In frame 2 knippert de kern zoals in het origineel.

## Rondes
- r1: alles per index, ring-binnenlijnen grijs: te veel grijze vlekken.
- r2a/r2b: schaduw 6 (bruin) of 10 (dichtstbij); r2b gekozen. r3–r5: chocoladestukjes. r6: ring vlak 13 (8 -> 10 gaf een schaakbord dat de front niet heeft).

## Pixelfixes (kenmerk dat het origineel niet heeft: chocoladestukjes, bestaande koekpixels omgekleurd)
- (15,16) top, (10,19) linkerarm, (20,19) rechterarm, (18,21) rechts van de kern -> 15 (front-chip (56,26,18) ligt het dichtst bij 15). Alleen binnenpixels: r3/r4 met chips tegen de omlijning lazen als randbobbels. In frame 2 gaan ze mee.

## Check: 14/17
- NEE hoogte 17 (doel ±20), omlijning boven/onder 65/65, trapjes 45,1: alle drie faalt het origineel zelf ook.

## Schaduwronde (28 nov, Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste")
Elke toonlaag van het origineel een eigen paleettoon in dezelfde volgorde. Vorige af-versie in `af_oud/`.
- **Af = r7:** r6 + onderste ringhelft (8, y ≥ 22) als schaduwlaag 10; bovenin blijft 13 (geen schaakbord). Check 14/17 (zelfde als het origineel).
