# Hooiwagen frontsprite r9 (vanaf r8; Jordi over r7: "Onderkant poten zijn rechte lijnen en de achterste links staat ook verticaal"; over r8: "Niks verbeterd")

**Bestanden**
- `sprite.png`, `sprite_8x.png`: de sprite.
- `vel.png`: r9 | r8 | model op 8×, plus 1× en 2× op licht en donker.
- `poten_12x.png`: onderpoten (rij 33–63) r9 | r8 | model op 12×.
- `recht_poten.txt`: rechte stukken van ≥ 4 px in de poten (rij ≥ 37).
- Scripts: `gereedschap/r9.py` (onderpoten + voeten), `vel.py`, `poten.py`, `recht.py`.

**Bevroren:** rij ≤ 36 (kop, lijf, ogen, bovenpoten, knieën) wijkt 0 px af van r8. Dat staat in de scriptuitvoer: `t.o.v. r8: rij<=36 0`. Alleen rij 37–63 is opnieuw opgebouwd (371 px). Palet: 15 kleuren + transparant, hetzelfde palet als r8.

## 1. Onderpoten lopen naar onderen uit (stammetje/laars)
- **Meting in het model** (per spriterij, op dezelfde afbeelding model → sprite):
  - onder de knie ±2,7 px breed;
  - boven de voet ±3,8 px breed;
  - daarna loopt de voet uit tot 9–10 px.
  - De uitloop zit vooral aan de **buitenkant**: L1 loopt links uit, L4 en L6 lopen rechts uit. De binnenkant volgt de helling.
- **r9:** onder de knie 3 px, boven de voet 5–5,5 px (voorpoten) en 4,4–4,6 px (verre poten).
  - Dat is breder dan de modelmeting, om de opdracht "duidelijk breder" te halen.
  - De breedte neemt geleidelijk toe (macht 1,0–1,3). Elke rand loopt in één richting door (monotoon), zonder knik.
  - Het midden volgt de modelhelling. De uitloop gaat naar de buitenkant (bij L1 links, bij L4 en L6 rechts), zoals in het model.
- **Overgang rood → aarde** komt uit het model, per pixel gesampled op dezelfde relatieve plek in de modelpoot.
  - De overgangsrij ligt per poot vast: L1 46, L2 45, L3 47, L4 47, L5 44, L6 47.
  - De rij erboven en de rij zelf zijn rafelig, per pixel uit het model.
  - Is de grens daar toch recht: links loopt het rood 1 rij door en rechts begint de aarde 1 rij eerder.
  - Losse pixels zijn weggehaald.
- **Kleur per rij:** selout links (rood 3 / aarde 9 / bordeaux b / antraciet d), glans op de 2e pixel, lijn rechts (zwart e / donkerbruin a).
- **Vlekken in de aarde** uit de modelhelderheid: 8 waar het model lichter is, 9 waar het donkerder is. Alleen clusters van ≥ 2 px, geen losse pixels.

## 2. Achterste linkerpoot L3
- De poot loopt van de knie schuin naar links-onder: x 25,5 → 21,6 over rij 37–55, een helling van −0,22 per rij. In r8 was dat −0,16, in het model +0,03.
- Hij heeft de volle lengte, geen stompje. De voetzool ligt op rij 58, de voorvoeten van L1/L2 op rij 59–60, dus 1–2 rijen hoger.
- De onderpoot loopt ook uit: 3 → 4 px, aan de buitenkant (links).
- De voet is een klein antraciet laarsje met de teen naar rechts.
- Overal zit 1 px lucht naar L2: een verre pixel die een voorpoot raakt (ook schuin) wordt weggehaald, en het script controleert dit. Daardoor is het linkerteentje van L3 weggevallen.

## 3. Voeten
- **Voorvoeten:** de r8-vorm (verbreding, volle breedte, twee teentjes met inkeping, teenpunten), nu op de bredere onderpoot. Spreiding: L1 2/0, L2 1/1, L4 1/2, L6 1/2. Geen voorvoet raakt een andere (gecontroleerd).
- **Verre voeten (L3, L5):** 3 rijen (verbreding, volle breedte, twee teentjes), antraciet met zwarte lijn onder en rechts.

## Resterende rechte stukken ≥ 4 px in de poten (rij ≥ 37; 29 stuks, alle verticaal; r8 had er 35, met als langste 14)
- 8 px: L4 links x 40, rij 41–48.
- 7 px: L5 links x 47, rij 43–49; L4 links x 41, rij 49–55.
- 6 px: L2 rechts x 18, rij 41–46 en x 17, rij 47–52; L5 links x 48, rij 50–55 en x 46, rij 37–42.
- 5 px: L1 rechts x 7; L5 rechts x 49; L4 rechts x 42 en x 45; L3 rechts x 24.
- 4 px: de overige 15, gelijkmatige trappen van de diagonalen.
- **Waarom niet ≤ 3:**
  - De lange stukken zitten allemaal aan de **binnenkant** van de bijna verticale poten L2, L4 en L5. Hun modelhelling is maar ±0,11–0,15 px per rij, en de uitloop werkt aan die kant tegen de helling in.
  - Rekensom: wil je beide randen op ≤ 3 px houden, dan moet elke rand ≥ 0,33 px per rij verschuiven. Bij L4 (23 rijen) wordt de poot dan onderaan ±12 px breed, of hij moet ±2× schuiner dan in het model.
  - Ik heb gekozen voor modelhelling + uitloop aan de buitenkant, met de kromming per poot gezocht op de kortste maximale run.
  - Wil Jordi die binnenranden ook trapsgewijs, dan moeten L2, L4 en L5 schuiner dan het model. Dat is een afwijking die hij moet goedkeuren.

## Twijfels
- De verre voeten zijn klein, vooral L3: links ligt L2 te dichtbij, dus de teen kan alleen naar rechts.
- De onderpoten zijn breder dan de modelmeting (5,5 tegen 3,8 px). Dat volgt de opdracht ("duidelijk breder"), maar is een afwijking van het model.
