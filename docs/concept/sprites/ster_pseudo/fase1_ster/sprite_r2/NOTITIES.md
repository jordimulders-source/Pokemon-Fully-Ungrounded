# Sprite r2, fase 1 ster-lijn

Basis: `../sprite_r1/sprite_r1.png`. Alleen de 5 benoemde reparaties; zelfde palet (`../sprite_r1/normal.pal`) en plaatsing (sprite = natief + (−1, +7)).
Scripts: `raster.py` (rastergeometrie van natief, `raster.json`), `cellen.py` (per natief-cel: dekking blauw/achtergrond en helderheid uit het model op 1024 px), `maak_r2.py` (de reparaties), `diff_r2.py` (bewijs), `vel_r2.py` (vel model | r1 | r2).

## Werkwijze per punt
1. **Ovaal:** vorm = natief-cellen waar het model ≥ 35 % blauw/donker is (+ (38,31), modellijn 30 %), rijgaten (glans) gedicht. Rand 1 px: donkerblauw (2) linksboven, zwart (1) rechtsonder; binnen tinten uit de gemiddelde celhelderheid van het model (glans linksboven = 5). Maat 7 breed × 9 hoog incl. lijn (binnen ±5 × 7), gekanteld zoals in het model.
2. **Bolverloop:** modelhelderheid per cel gefit met een cirkelvormige paraboloïde (kleinste kwadraten; lichtpunt natief (29,0; 33,4), linksboven van het bolmidden), zodat alle tintgrenzen cirkelbogen rond dat lichtpunt zijn. Aantal pixels per tint = dat van de kale per-pixel-indeling van het model (12: 76, 11: 37, 10: 76, 9: 65); alleen de grenzen zijn glad. De binnenste ring langs de bollijn rechts/onder blijft de lichte rand uit het model (10/11). Eilandjes < 4 px opgeruimd.
3. **Oog:** cellen met ≤ 50 % blauw in het model; tonen uit de modelhelderheid: wit 2×2 midden, bleekblauwe rand (10/11). Vorm per rij 3-3-4-2 (rond), geen pupil (ontwerpregel lijn).
4. **Linker voorpootje:** cellen met ≥ 30 % blauw in het model (x ≤ 19): onderkant krijgt (37,17) en (37,18) erbij (de onderste modellijn), zodat de punt een ronde stomp wordt (linkerprofiel 18-17-17-16-16-17). Rand: donkerblauw lichtkant, zwart schaduwkant.
5. **Bolomtrek linksonder:** (40,21) weg (modeldekking 50 %, maakte de hoek), (40,22) wordt randpixel (lichtteal 8). Verloop links nu 5-2-2-1-1-1 i.p.v. 5-3-1-1-1-1.

## Diff r1 → r2 (diff_r2.py)
| zone | px anders | waarvan silhouet |
|---|---|---|
| 1 ovaal | 22 | 0 |
| 2 bolverloop | 95 | 0 |
| 3 oog | 7 | 0 |
| 4 voorpootje links | 9 | 2 (erbij: (37,17), (37,18)) |
| 5 bolomtrek linksonder | 2 | 1 (weg: (40,21)) |
| buiten de zones | **0** | 0 |

## Rechte stukken (rond houden)
- Bol linksonder: 5-2-2-1-1-1 (geen hoek meer). Bol rechts: buitenlijn 6 px verticaal (ongewijzigd uit r1, model); daardoor lopen ook de ijsblauwe ring en de lichte rand daar 6–8 px recht (evenwijdig aan de omtrek).
- Ovaal: links 6 px verticaal (x 31, rij 33–38): het model heeft daar een rechte linkerkant (gekanteld ovaal); rechts 1-1-0-0-1-1-1.
- Voorpootje: geen stuk > 4 (onderkant 4).

## Zwak (eigen oordeel)
- Rechterkant van de bol: ijsblauwe band + lichte rand zijn verticale stroken naast de rechte buitenlijn.
- De ring 11 is op veel plekken maar 1 px breed.
- Voorpootje heeft geen glans (model: licht vlekje linksboven); de celgemiddelden kwamen daar niet boven tint 4 uit.
