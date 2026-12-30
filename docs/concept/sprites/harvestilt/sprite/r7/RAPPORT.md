# Hooiwagen frontsprite r7 (vanaf r6; Jordi: "nog wat hoekerig, boven de ogen is ook nog niet helemaal rond ... veel rechte lijnen in de poten, teveel")

**Bestanden**
- `sprite.png`, `sprite_8x.png`: de sprite.
- `vel.png`: r7 | r6 | model op 8×, plus r7 op 1× en 2×.
- `kop_12x.png`: de kop op 12×, r7 | r6 | model.
- `recht.txt`: alle rechte stukken van ≥ 4 px in de buitenomtrek.
- `poten.txt`: meetgegevens per poot.
- Scripts: `gereedschap/figuur.py` (hele figuur uit het model naar spriteruimte), `gereedschap/r7.py`, `gereedschap/recht.py`.

## Kop
- **Ogen:** maat en vorm onveranderd (bevroren).
- **Koepel en oogbovenkant als één lijn.** Modelmeting: top x 25 = 14,45 en x 26 = 14,04. Daarom zijn (25,14) en (26,14) nu lijf.
  - Rij 14 loopt daardoor door van x 25 tot 38, met de bovenkant van het rechteroog erin.
  - De bovenrand van het rechteroog (rij 14, x 28–29) is nu rood diep in plaats van tan. In het model ligt dat oog binnen de koepel, met een rode rand.
  - Omtrek per rij: rij 13 x 30–35, rij 14 x 25–38, rij 15 x 21–39, rij 16 x 20–41. Links trappen 5-4-1, rechts 3-1-2-2-1-1-1.
  - De top van 6 px (rij 13) en de linkertrap van 5 px komen uit het model: de koepel is daar breed en laag.
- **L-hoekje:** (21,21) is rood. De lip begint nu op x 22 (model 21,8).

## Poten
- **Onderpoten opnieuw opgebouwd**, van onder de knie tot de voet:
  - middenlijn = lineaire fit door de modelmiddens per rij, dus gelijkmatige stappen;
  - breedte = modelbreedte (3, onderaan 4);
  - vaste rijpatronen: selout links, glans mee in de 4-brede delen, zwart rechts;
  - kleurgroep per rij uit het model: rood/bordeaux boven, aarde/antraciet onder.
- Knieën, bovenpoten en voeten zijn van r6. Voeten en knieën staan op de modelplek.
- Gemeten hellingen in het model (`poten.txt`):

  | poot | helling (px per rij) |
  |---|---|
  | L1 | −0,26 |
  | L2 | −0,11 |
  | L3 (verre poot links) | +0,03 |
  | L4 | +0,13 |
  | L5 | +0,18 |
  | L6 | +0,23 |

- Ook in het model op 1024 px zijn de onderpoten ±3 px breed en lopen ze bijna recht naar beneden.

## Resterende rechte stukken ≥ 4 px (volledig in `recht.txt`)
- 18 px: L3, de verre poot links, x 24, rij 37–54. Die staat in het model verticaal.
- 14 px: L3 rechts x 26; L2 rechts x 18, rij 39–52.
- 11 px: L4 links x 40, rij 38–48.
- 9 px: L2 links x 16; voet L6 onderkant rij 59.
- 8 px: L4 en L5 onderste deel; linkerkant van de kop x 20, rij 16–23; onderkant van de voeten van L3 en L5.
- 7 px: buikbodem rij 29.
- 6 px: koepeltop rij 13 en enkele pootstukken.
- Daarnaast een reeks stukken van 4–5 px. Bij de buitenste poten (L1, L6) zijn dat de gelijkmatige 1-op-4-trappen van de diagonaal.

## Twijfel / keuze voor Jordi
De lange rechte stukken zitten vooral in de middelste en verre poten. Die zijn in het model zelf bijna verticaal. Met de modelhoeken kunnen ze niet schuiner. Om ze echt weg te krijgen moeten die onderpoten schuiner staan dan in het model (bijvoorbeeld 2× de modelhelling, met de voeten mee naar buiten). Dat is een afwijking van het model die Jordi moet goedkeuren.
