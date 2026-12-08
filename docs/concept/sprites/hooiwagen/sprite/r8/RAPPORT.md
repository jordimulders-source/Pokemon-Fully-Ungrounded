# Hooiwagen frontsprite r8 (vanaf r7; Jordi: "Onderkant poten zijn rechte lijnen en de achterste links staat ook verticaal")

**Bestanden**
- `sprite.png`, `sprite_8x.png`: de sprite.
- `vel.png`: r8 | r7 | model op 8×, plus 1× en 2×.
- `recht_poten.txt`: rechte stukken in de poten.
- Script: `gereedschap/r8.py`.

Kop, lijf en bovenpoten (rij ≤ 33) wijken 0 px af van r7. Er zijn 194 px gewijzigd in de onderpoten en voeten. Palet: 15 kleuren + transparant.

## 1. Voeten
Elke voet is opgebouwd naar de wortelvoet uit het model:
- 1 rij verbreding;
- dan de volle breedte;
- dan twee teentjes met een inkeping van 2 px in het midden;
- dan de teenpunten, 1 px verder naar buiten en lager.

Kleur: zwarte of donkerbruine lijn aan de onder- en rechterkant, selout links, glans op de tweede pixel.

Spreiding per voet (links/rechts, in px):

| poot | links | rechts | opmerking |
|---|---|---|---|
| L1 | 3 | 2 | |
| L2 | 2 | 2 | |
| L4 | 3 | 3 | |
| L6 | 2 | 4 | |
| L3 (verre, antraciet) | 1 | 1 | 1 px lucht naar L2 |
| L5 (verre, antraciet) | 1 | 3 | 1 px lucht naar L4 |

- Er is geen horizontaal stuk van 4 px of meer meer in de poten. Het langste platte stuk onderaan is 3 px.
- Overgang rood → aarde: als trapje. Rood loopt links 1 rij verder door en de aarde begint rechts 1 rij eerder, in plaats van een rechte horizontale rand. Bij de verre poten (bordeaux → antraciet) heb ik dit niet gedaan.

## 2. Achterste linkerpoot L3
- De knie blijft op zijn plek.
- De onderpoot loopt nu met een helling van −0,16 px per rij (L2: −0,11), van x 24,9 op rij 37 naar ±22 op rij 53.
- De rechterrand volgt de helling. De verbreding van 3 naar 4 px gaat naar buiten (links).
- Bij −0,18 kwam de voet tegen L2 aan. Daarom −0,16, en eindigt de poot 1 rij hoger (rij 53) dan de voorpoten. Dat past bij het perspectief van een verre poot.

## Resterende rechte stukken ≥ 4 px in de poten (rij ≥ 34, volledig in `recht_poten.txt`, 38 stuks, allemaal verticaal)
- 14 px: L2 rechts x 18, rij 39–52.
- 11 px: L4 links x 40, rij 38–48.
- 9 px: L2 links x 16, rij 39–47.
- 8 px: L4 x 41/44, rij 49–56 en L5 links x 48, rij 48–55.
- 7 px: L3 rechts x 24, rij 46–52.
- 6 px: L1 x 8, L5 x 47/49, L4 x 43, L3 x 25.
- Verder 4–5 px: de gelijkmatige trappen van de diagonalen.

## Twijfels
- De verre voeten (L3, L5) zijn klein en donker. Ze lezen als een klauwtje, niet als het laarsje uit het model. Er is te weinig ruimte tussen de voorpoten voor een bredere voet.
- L2 en L4 blijven bijna verticaal, zoals in het model (helling −0,11 en +0,13).
