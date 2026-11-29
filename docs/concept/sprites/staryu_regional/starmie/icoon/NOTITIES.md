# Party-icoon regionale Starmie (versierd koekje, 28 nov)
Route 1 (bestaand icoon overnemen en omkleuren), batch 28 nov. Gereedschap: `../../icoon_proefrit/route1.py` (frame 2 wordt niet apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de overeenkomende frame 1-pixel, dus de beweging is die van het origineel). Bouwen: `python3 maak.py <ronde>` in deze map. Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png` (front 4× | origineel 8× | frame 1 8× | frame 2 8×), `af/icon_anim.gif`. Overzicht: `docs/concept/sprites/icoon_proefrit/batch_route1.png`.

**Af = r2b. Palet: pal5** (`.iconPalIndex = 5`). Origineel: `graphics/pokemon/starmie/icon.png` (pal2). Pal5 benadert het best (44,5): paars glazuur 11/12 en koek 7/13/6.

## Zones
- Achterste ster 4 (blauw) -> 13 koek (front (228,160,72)).
- Voorste ster: c -> 12 (licht glazuur (223,168,232)), b en 1 -> 11 (glazuur (172,112,198)), e -> 14.
- Koekrand: pixels van de voorste ster die aan de omlijning of de achterste ster grenzen -> 7 (licht koek), zoals de koekrand om het glazuur in de front (automatisch in `maak.py`, omkleuring van bestaande pixels).
- Gouden ring 9/8 -> 11 glazuur; kern rood/wit -> paars juweel (rood 10 en 6 -> 11, wit 3 en 7 -> 12 facet), donkere rand e blijft.

## Rondes
r1a/r1b (zonder koekrand; c -> 11 of 12), r2a/r2b (met koekrand). r2b gekozen: met rand leest hij als koekje, met lichte glazuurstrepen als in het origineel.

## Niet overgenomen (gemeld)
Witte glazuurkrullen en gekleurde hagelslag van de front: te klein voor het icoon, geen tegenhanger in het origineel.

## Check: 14/17
- NEE hoogte 18 (doel ±22), omlijning boven/onder 65/65, binnenlijnen 0,263: alle drie faalt het origineel zelf ook (binnenlijnen 0,263, identiek).

## Schaduwronde (28 nov, Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste")
Elke toonlaag van het origineel een eigen paleettoon in dezelfde volgorde. Vorige af-versie in `af_oud/`.
- **Af = r3:** ster c 12 / b 11 / 1 14 (pal5 heeft geen donkerder paars), ring 9 12 / 8 11. Koekrand en kern blijven. Check 14/17; binnenlijnen nu 0,289 (de schaduwlaag 14 telt als donker; origineel 0,263).
