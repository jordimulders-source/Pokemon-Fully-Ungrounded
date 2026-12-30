# Hooiwagen frontsprite r6 (r5 + de punten uit keuring_r5/KEURING.md)

**Bestanden**
- `sprite.png`, `sprite_8x.png`: de sprite.
- `vel.png`: r6 | r5 | model op 8×, met r6 op 1× en 2×.
- `kop_12x.png`: de kop op 12×, r6 | r5 | model.
- Script: `gereedschap/r6.py`. Het bewerkt r5 per pixel; posities komen uit `keuring_r5/model64.png` en de keuring.

## Uitgevoerd
1. **Glimlach = hele rood/crème-grens.** Lip in rood donker (3) op deze plekken:
   - rij 21, x 21–23;
   - rij 22, x 24–28 (laagste punt);
   - rij 21, x 29–33.

   Direct onder de lip ligt crème, erboven rood.
2. **Schaduwgrens van de koepel.** Rood donker begint nu op:

   | rij | 17 | 18 | 19 | 20 |
   |---|---|---|---|---|
   | x | 41 | 41 | 39 | 36 |

   Rij 21 en lager zijn ongewijzigd (x 35 = model).
3. **Rechterflank.**
   - Rij 19–22: rand op x 45.
   - Rij 23–26: rand op x 46, met rood 3 erachter.
   - Rij 27–28 is de aansluiting van de rechterpoot (r3) en is niet gewijzigd.
4. **Buikbodem 1 px lager.**
   - Crème (6) tot rij 28 bij x 30–35, lijn op rij 29 bij x 30–36.
   - Rij 28, x 25–26 is nu lijf (lijn), met crème op rij 27 erboven.
   - x 27–29 op rij 28–29 blijft zoals het was: daar begint de bordeaux verre poot, en poten blijven 0 px.
5. **Selout aan de lichtkant.**
   - Rij 13, x 30–34 en x 20 op rij 20 zijn nu rood donker (3).
   - Rij 15, x 34–37 is geen randpixel in de sprite (rij 14 ligt erboven), dus daar is niets gewijzigd.
6. **Hooglicht.**
   - Rij 14 is nu basisrood.
   - Lichte band op rij 15, x 31–37 en rij 16, x 32–36. In het model loopt de band op rij 15 vanaf x 29, maar x 29–30 is het rechteroog.

## Cijfers
- 56 px gewijzigd ten opzichte van r5, waarvan 10 in de buikbodem.
- Poten 0 px (rij ≥ 27 buiten de buikbodem x 24–35), met een script gecontroleerd.
- 15 kleuren + transparant.

## Twijfels
- Linksvoor onder het linkeroog vormen de randkolom x 20 (rij 19–22, rood 3) en het begin van de lip (x 21–23, rij 21) samen een donker L-hoekje. Zo vroeg de keuring het, maar het lijkt op de "donkere hoek" uit r4.
- De buikboog heeft op x 29/30 een trapje, omdat de verre poot op x 27–29 niet mocht veranderen.
