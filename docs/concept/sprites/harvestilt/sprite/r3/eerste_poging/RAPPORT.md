# Hooiwagen frontsprite r3: rapport van de maker

r3 bouwt op de bevroren r2 (`r2_idx.npy` = `../r2/sprite_idx.npy`). Het script is `gereedschap/r3.py`, het vel `gereedschap/vel.py` (`vel.png` = r3 | r2 | model, met r3 1× en 2× op licht en donker).
Silhouet, lijfmaat, rugkoepel, knieën en lijfschaduw: pixeldiff 0 met r2, behalve in de vier zones hieronder. Palet gelijk aan r2: 15 kleuren + transparant.

## Reparaties
1. **Gezicht**
   - Elk oog is een ronde vorm met open hoeken: rechteroog 6×6, linkeroog 5×6 (smaller door het perspectief).
   - Opbouw: omlijning 1 px in donkerrood, bovenin een crème oogbol met een lichte ring (crème schaduw), een bruine iris van 3×3 links-onder met een donkere bovenrand zoals in het model, een zwarte pupil van 2×2 en 1 glanspixel linksboven in de pupil. De glans raakt het oogwit niet.
   - Het linkeroog staat 1 rij hoger en steekt 3 rijen boven de lijfrand uit (bol oog).
   - De oude r2-ogen en de donkere randjes eromheen zijn lijfrood geworden, dus er is geen donkere balk meer boven de ogen.
   - Afwijking van r2: 59 px.
2. **Kaak en mond**
   - De rood/crème-grens is een glimlachboog: U-vorm, 3 rijen diep, laagste punt tussen en onder de ogen zoals in het model.
   - De lip is 1 px rood diep. Er zit geen zwart in, dus geen snorstreepje meer.
   - Rood boven de boog, crème (wit, daarna crème schaduw) eronder.
   - De onderkaak is links 1 px naar voren bol gemaakt, met crème-selout.
   - Afwijking van r2: 30 px.
3. **Poten**
   - Elke rode run per rij (rij 29–56, zonder knieën en aarde) is op zijn plek opnieuw ingekleurd:
     - 3 px: schaduw, basis, lijn;
     - 4 px: selout, glans, basis, lijn;
     - 5 px: selout, glans, basis, basis, lijn.
   - Daardoor is de glans één doorlopende lijn en is de roze zigzag weg.
   - Verre poten effen bordeaux: licht, donker, lijn.
   - Twee runs in rij 30 zijn 1 px verschoven (tweede linkerpoot −1, verste rechterpoot +1), zodat de diagonalen gelijkmatig stappen.
   - Afwijking van r2: 87 px.
4. **Voeten:** de twee voetinkepingen van het model (tussen de teentjes van de verste linkervoet en de tweede linkervoet) zijn terug, zoals in r1. Afwijking van r2: 3 px in rij 57–63, plus 1 in rij 56.

Totaal 179 px afwijkend van r2.

## Eigen controle op 8× naast het model, met resterende twijfels
- **Ogen:** ze lezen nu als bolle ogen. Door de donkere irisbovenrand van het model kijken ze een beetje "loens naar beneden". Is dat te zwaar, dan kan de bovenste irisrij als volgende stap crème worden (dat is 2 tot 3 px per oog).
- **Aarde:** de aarde aan de pootpunten is nog gevlekt zoals in r2 (niet in deze opdracht).
- **Lagere rode poten:** die zijn maar 3 px breed en hebben daardoor geen glans (schaduw, basis, lijn). Alleen waar een poot 4–5 px breed is, staat een glanslijn.
