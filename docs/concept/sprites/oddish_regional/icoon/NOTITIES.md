# Party-icoon regionale Oddish (28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.

**Af = r2. Palet: pal0** (`.iconPalIndex = 0`). Origineel: `graphics/pokemon/oddish/icon.png` (pal4).
Pal0 is het enige palet met turquoise (13 = (106,172,156), front (98,180,150), afstand 12) én goud voor de kelp (4 = (189,164,65), front (188,157,72)). Pal4 scoort totaal iets beter (51,9 tegen 52,9) maar houdt het lijf blauw zoals de gewone Oddish; Jordi wilde juist een andere lijfkleur.

## Zones
- Lijf c en 6 -> 13 turquoise (schaduw (66,138,122) ligt bijna even ver van 13 als van 14: kleurtoon turquoise), e -> 14.
- Kelpblad: 5 en 4 -> 4 goud (front-middentoon (147,119,36) ligt het dichtst bij 4), e -> 14 (donkere kelp (89,63,19)).
- Hechtvoetjes (y ≥ 26): 6 -> 4 goud (kelp-hechtorgaan in de front).
- Ogen d (rood) -> 6 rood (front (206,72,62)). Oogopbouw van het origineel.

## Rondes
- r1a: kelp 4 -> 14: blad te grijs/donker. r1b: kelp alles 4: goed.
- r2 = r1b + mond + verschuiving.

## Pixelfixes
- (13,22) mond: omlijningskleur -> rood 6 (front heeft een rode mond; omkleuring van de bestaande mondpixel).
- Heel icoon 1 px naar links (midden 17 -> 16; het origineel staat zelf op 17).

## Check: 14/17
- NEE kleuren 5 en kleurvlakken 6: pal0 heeft maar één turquoise en één goud; het lijf en de kelp worden daardoor vlakker dan in het origineel (schaduw zit alleen nog in 14).
- NEE omlijning boven/onder (65/65): het origineel faalt hier zelf ook.
