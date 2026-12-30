# Hooiwagen frontsprite r5 (op r4 A)

**Bestanden**
- `sprite.png` en `sprite_8x.png`: de sprite.
- `vel.png`: r5 | r4A | model op 8×, met daaronder r5 op 1× en 2× op een lichte en een donkere achtergrond.
- `kop_12x.png`: de kop op 12× met raster, in de volgorde r5 | r4A | model.
- Script: `gereedschap/r5.py A`.

## Punten uit de opdracht
1. **Ogen rond**
   - Rechteroog 6×6 met rijbreedtes 2-4-6-6-4-2. Ik heb die naast 4-6-6-6-6-4 (variant K) bekeken: deze leest het meest als de ronde modelogen.
   - Linkeroog 5×5 met rijbreedtes 3-5-5-5-3.
   - De omlijning volgt de ronde vorm; geen rechte lijn is langer dan 3 px. Hoekpixels hebben de lijfkleur, of zijn leeg buiten het lijf.
   - Kijkrichting en glans zijn zoals in het model en in A: pupil links, glans linksboven, iris eronder, lichte ring rechts.
   - Waar het oog buiten de koepel steekt, is de omlijning links en boven tan en elders zwart. Tegen het rode lijf is ze rood diep.
   - Plek: rechteroog rij 14–19, linkeroog rij 15–19.
2. **Rugcontour**
   - Gemeten top-y op het model:

     | x | 30 | 36 | 38 | 40 | 42 | 43 | 44 | 45 |
     |---|---|---|---|---|---|---|---|---|
     | top-y | 12,9 | 12,9 | 13,6 | 14,8 | 16,3 | 17,3 | 18,9 | 21,5 |

   - Gezet als een curve die gelijkmatig steiler wordt:
     - rechts: rij 13–19 eindigt op x 35, 38, 40, 42, 43, 44, 45 (trappen 3-2-2-1-1-1);
     - links achter de ogen: x 30, 27, 24, 23, 22, 21, 20.
   - Een modellijn die tegen de buitenrand lag (dubbele donkere rand rechts) is rood donker geworden.
3. **Glimlach en donkere hoek**
   - De glimlach is níet omhoog gegaan. Met ronde ogen tot rij 19 zou de lip dan direct tegen het linkeroog liggen, en dan komt de donkere hoek terug.
   - Hij blijft dus op hoeken (22–23 en 27–28, rij 21) met bodem (24–26, rij 22).
   - Rij 20 is nu helemaal rood tussen oog en lip. De donkere hoek onder het linkeroog is daarmee weg.

## Afwijking ten opzichte van r4 A
- Ogen 16 px, mond/kaakrand 8 px, lijf rest 24 px: 48 px in totaal.
- **Poten 0 px:** rij ≥ 27 en de linkerpoot zijn identiek aan r4A en r3. Dat is met een script gecontroleerd.
- Palet: 15 kleuren + transparant (hetzelfde palet).

## Twijfels
- De rechterzijkant loopt van rij 19 tot 26 recht verticaal op x 45. Dat staat ook zo in het model (x 44,9–45,5), maar het is wel een recht stuk van 8 px.
- Het rechteroog steekt met zijn bovenste 2 px (rij 14) net buiten de koepel; het linkeroog steekt links buiten de koepel.
