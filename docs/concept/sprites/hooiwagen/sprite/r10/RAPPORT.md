# Hooiwagen frontsprite r10 (vanaf r9)

Jordi: "Het is zeker niet mogelijk om de poten wat minder korrelig te maken?" · "Ja maar geen lijnen opnieuw hertekenen, alleen pixel fixes".

**Bestanden:** `sprite.png`, `sprite_8x.png`, `vel.png` (r10 | r9 | model op 8×, plus 1× en 2×). Script `gereedschap/r10.py`; de uitvoer, met het bewijs, staat in `r10_uitvoer.txt`.

**Bewijs** (uit het script, vergeleken met r9):
- het masker is gelijk: `True`;
- 0 randpixels gewijzigd (randpixel = elke pixel die aan transparant grenst, dus selout + lijn);
- 0 px gewijzigd in rij ≤ 36 (kop, lijf, bovenpoten, knieën);
- in totaal zijn 113 binnenpixels in de onderpoten en voeten gewijzigd;
- het palet blijft 15 kleuren + transparant.

**Wat er veranderd is** (alleen de vulkleur van binnenpixels):
- **Rood:** effen 2. De glans (1) is weg, want die stond er alleen in losse pixels.
- **Aarde:** effen 8. De vlekjes zijn weg. De schaduwkant is de bestaande donkerbruine lijn rechts.
  - Een 9-schaduwkolom heb ik geprobeerd. Die viel weg in rijen met maar 2 binnenpixels en las daardoor weer als vlekjes, dus die is eruit.
- **Verre poten:** bordeaux effen b. De c-pixels zijn weg, want die kwamen maar af en toe voor. Antraciet effen d.
- **Voeten:** binnenkant effen 8 (antraciet d bij de verre poten), dus dezelfde tint als de onderpoot. Er is geen 9-band meer bij de enkel.
- **Overgang rood → aarde** volgt waar de selout (links) en de lijn (rechts) van r9 omslaan. Die blijven vast, dus de grens kan niet hoger of lager:
  - voorpoten: één schuin trapje. De rechterhelft wordt eerder aarde, links 2 rijen later: L1 rij 45 → 47, L2 44 → 46, L4 46 → 48, L6 46 → 48;
  - verre poten: één rechte grens, L3 rij 48, L5 rij 45.

**Tinten per poot** (inclusief selout en lijn):

| poot | tinten |
|---|---|
| L1, L2, L4, L6 | rood 3/2/e (selout, vul, lijn) en aarde 9/8/a (selout, vul, lijn) |
| L3, L5 | bordeaux b, antraciet d, lijn e |

**Niet aangeraakt: knieknobbels (rij 33–36).** Die vallen onder "0 px boven de knieën". Ze hebben 2 crèmetinten (5/6) + de donkere crème 7 als selout + lijn. Dat is al 2 tinten + lijn, als je 7 als selout telt.
