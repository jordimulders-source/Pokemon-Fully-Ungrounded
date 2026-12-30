# Hooiwagen frontsprite r3: rapport van de maker

Bestanden: `sprite.png` (64×64, geïndexeerd, index 0 = achtergrond), `sprite_8x.png` en `vel.png`.
Op `vel.png` staan bovenaan r3, r2 en het model; linksonder de omtrekcheck (het model met dezelfde afbeelding in spriteruimte, met de r3-lijfomtrek als rode lijn), en r3 op 1× en 2× op licht en donker.
Pijplijn: `gereedschap/maak.sh`.

`eerste_poging/` bevat een r3-versie die op de bevroren r2-lijfvorm was gebouwd. Die is achterhaald door Jordi's opmerking "de hele vorm van het hoofd/lichaam klopt niet".

## Aanpak (Jordi: "de hele vorm van het hoofd/lichaam klopt niet" · "verhouding en vorm" · "is niet rond genoeg")
- **Eén uniforme schaal voor de hele figuur.** Ik heb `smal2.py` gedraaid met oogzone ×1,0: 0,677 breed en 0,685 hoog per 2×-cel. Er is dus geen zone-vervorming van kop of lijf meer; die maakte r2 doosvormig.
- **Lijf en gezicht als één geheel uit het model** (natieve rijen ≤ 77, kol. 60–146):
  - De omtrek ontstaat door het pixelmidden van elke spritepixel terug op het natieve model te leggen. Ligt daar een figuurcel, dan is het figuur. Zo wordt de gladde modelcurve op 1/3 px nauwkeurig gevolgd, met gelijkmatige trappen.
  - De kleur komt uit het natieve blok (±3×3 cellen) onder de pixel. Er wordt niets gemengd.
  - Verhouding en plek komen daardoor uit het model:
    - lijf 30×16 px;
    - hoogste punt rij 13 bij kol. 31–34, rechts van het midden;
    - voorkant links lager;
    - linkeroog steekt uit;
    - crème kaak bolt links.
- **Glimlachboog.** Ik heb drie punten op het model gemeten: linksboven (natief 66,51), laagste punt (81;56,5) en rechtsboven (104,50). Daardoor gaat een parabool, ±2 px diep. Rood erboven, crème eronder, met 1 px lip in rood diep en geen zwart.
- **Ogen.** Op modelschaal is elk oog ±5×5 px (rechts x 26–30, links x 21–25, y 16–19,5).
  - Rechteroog 6×5, linkeroog 5×5, met open hoeken.
  - Opbouw: donkerrode omlijning van 1 px, een lichte ring en wit oogbol boven, bruine iris links en een zwarte pupil van 2×2 met 1 glanspixel linksboven.
  - Ze staan op rij 15–19, zodat er tussen oog en lip één rij rood blijft zoals in het model (de lip ligt op rij 21). Ze blijven binnen de modelomtrek; alleen het linkeroog steekt 1 rij verder uit dan in het model.
- **Poten.** Effen rood met één doorlopende glanslijn waar de poot 4–5 px breed is, en schaduw, basis en lijn waar hij 3 px breed is. Verre poten zijn effen bordeaux met een donkere kant.
- **Knieën en voeten.** De ronde crème knieknobbels staan op de modelmiddens. De twee voetinkepingen komen uit het model.

## Afwijkingen (`afwijking.txt`)
- Stappen in px:

  | Stap | px |
  |---|---|
  | Lijf + gezicht uit het model | 88 |
  | Glimlachboog | 19 |
  | Buitenlijn | 169 |
  | Poten effen | 78 |
  | Knieën | 52 |
  | Voetinkepingen | 4 |
  | Ogen | 44 |

- Afwijkend van de kale uniforme reductie: lijfzone 139, poten en voeten 229, totaal 368 van 1044.
- Palet: 15 kleuren + transparant (zelfde als r2).

## Eigen controle (8× naast het model, omtrekcheck) en twijfels
- **Omtrek.** De omtrek volgt het model langs de hele rug. Op de plek van het torentje is de bovenkant een gladde boog: daar ligt de r1-parabool, ±1 px hoger dan de zichtbare rand naast het torentje.
- **Lijf.** Het lijf is nu zo klein als in het model. De ogen zijn wel groter dan op modelschaal en nemen een groot deel van de voorkant in.
- **Donkere rand rond de ogen.** Het onderste deel van de oogomlijning ligt bij de mondhoeken (kol. 21–22 en 31–32) direct boven de lip. Daar loopt de donkere rand nog als een strookje door.
- **Glimlach.** De boog is volgens de modelmeting maar ±2 px diep, met een vlakke bodem van 8 px.
- **Aarde.** De aarde aan de pootpunten is nog gevlekt zoals in het model.
