# Langpootmug: frontsprite r1 (maker, 29 nov)

**Resultaat:** `langpootmug.png` (64×64, geïndexeerd, index 0 = transparant) + `normal.pal`. Figuur 44×48 (x 10–53, y 7–54), 1008 px, één samenhangend geheel, geen losse pixels. Variant ter keuze: `langpootmug_B_modelglans.png` (alleen de ogen anders, zie onder). Vel: `vel.png`.

## Methode (Hanan Pacha-recept: natief raster → exacte 2× met regels → schrappen)
1. `natief.py`: pitch gemeten met randsterkte over 4,5–12 px: **5,867 px = 1408/240** (raster 240×131, lijnen op k·P−0,5; op 4× gecontroleerd). Modelkleuren geclusterd tot 26 labels; elke natieve cel = meest voorkomende label in de kern van de cel. Figuur natief 99×109.
2. `half.py`: exacte 2×-reductie met regels (≤1 figuurpixel → leeg; zwarte lijn ≥2 → lijn; 1 lijnpixel → lijn als hij buiten het blok aan twee kanten doorloopt; anders meest voorkomende groep, gelijk = donkerste; kleine wit/rood/geel-vormen terug). Alle 4 fases gemaakt, **fase (1,0)** gekozen (rond oog, sikkel van het valse oog). → 50×55.
3. `schrap.py`: naar 44×48 door 7 rijen en 6 kolommen te schrappen die het meest op hun buur lijken (Gengas-methode, ±12 %); beschermd: rijen door ogen/handjes, kolommen door de ogen en het valse oog.
4. `palet.py`: labels → 15 kleuren + transparant (twee ramps: bruin lijf/poten B1–B4, grijsbeige vleugel/kop T1–T5; zwart, iris, wit, geel, rood, verre-pootkleur).
5. `bouw.py`: alleen de reparaties hieronder, elk gelogd. `vel.py` maakt het vel; `kaart.py` rekent spritepixel ↔ natieve cellen om (voor alle metingen).

## Afwijkingen van de kale reductie (per zone; totaal 438 van 1008 px, waarvan 81 alleen kleur)
| zone | px | wat en waarom |
|---|---|---|
| poten | 256 (119 leeg↔gevuld) | In de reductie werden de poten zwarte strepen (lijnvoorrang) of stippels. Nu: de 6 poten liggen in het natieve raster los (rij ≥ 63); per natieve rij het midden van de modelpoot = as (`poten.py`, `poten.json`), via de kaart naar de sprite, doorlopend verbonden, 2 px breed (as = vulkleur, rechts/onder = lijn). Knieën op de natieve rijen waar de modelpoot ≥ 5 breed is (A, B, D, F en de twee knobbels laag op E en F). Verre poten C en E donker grijsbruin + zwart, nabije A, B, D, F bruin. Geen vrij getekende vorm: elke pootpixel ligt op de gemeten modelas. |
| zwartgrijs → zwart | 81 | alleen kleur: modellabel 35,33,30 buiten de ogen (vals oog, mond, verre poten) = zwart; de iristint blijft alleen voor de ogen. |
| oog nabij | 7 | modelvorm (rand, iris, lichtere band onderaan uit het model) blijft; pupil 2×2 naar de kijkrichting (links), witte pixel in de onderhoek van de pupil (SPRITE_KERN). De grote glans linksboven uit het model vervalt (regel Jordi "niet linksboven"). |
| oog ver | 7 | rand rondom, iris boven, pupil, witte pixel onderaan in de pupil. |
| handjes | 10 | 1 pixel bijna-wit (model: gat van de lus = achtergrond) → leeg; vleugeltint van modellabel 108,84,67 in de handjes → bruine ramp. Vorm = reductie. |
| vals oog | 17 | binnen de zwarte amandel geel/rood/zwart uit de 2×-reductie van alleen die zone in fase (0,1) (`valsoog.py`, `valsoog_fases.png`): gele ring links en onder, rode binnenlijn, zwarte pupil, rode punt rechtsboven. |
| vleugeladers | 28 | 1-px modeladers vielen uiteen in streepjes; dezelfde lijnregel als voor zwart toegepast op de aderlabels (≥2 aderpixels, of 1 die buiten het blok aan twee kanten doorloopt) → doorlopende aders op de modelplekken, alleen toegevoegd op vlakpixels. |
| ontkorrelen vleugel | 18 | tintclusters < 3 px in het vleugelvlak nemen de buurtint aan (Krassault-regel); aders, lijnen, vals oog en rand bevroren. |
| buitenlijn | 23 | lichte tinten op de buitenrand (verloren modelomlijning): lichtkant → selout T1/B2, schaduwkant → zwart. Poten en geel/rood niet. |

Plaatsing: hele figuur 9 rijen omhoog (bodem y 54), zoals Gen 3-vliegende insecten (Ninjask 15–53, Beautifly 8–54, Ledyba 11–51); telt niet als afwijking.

## Kleuren (16 incl. transparant)
0 transparant · 1 zwart 16,12,8 · 2 iris 86,76,70 · 3 wit · 4 geel 240,204,96 · 5 rood 200,72,56 · 6–9 bruin 64,42,28 / 96,66,46 / 140,102,76 / 178,138,106 · 10–14 vleugel/kop 110,90,76 / 140,124,110 / 164,146,128 / 194,172,152 / 214,194,176 · 15 verre poten 66,58,52. Tinten uit de modellabels, licht bijgesteld; nog geen Gen 3-kleurronde (hue shift, stappen tegen Taillow) gedaan.

## Geprobeerd en teruggedraaid
- Binnenlijnen zwart → donkere vlaktint (DC-regel): handjes en kin versmolten tot een bruine klont; het model scheidt ze met zwarte lijnen. Laat ik aan de eindkeuring.
- Handjes per fase (4 fases, met/zonder lijnvoorrang, `handjes_fases.png`): alle varianten even druk; de gekozen fase houdt de lus met het gat het best. Gaten forceren (≥2 lege cellen → leeg) brak de onderkant van de lus.

## Zwakke punten / twijfels (eerlijk)
1. **Handjes:** zijn aanwezig (linker gekrulde hand met gat, rechter hand ervoor, donkere mond ertussen), maar lezen op 1× als een bruin-zwart kluwen onder de kop; het model heeft meer detail dan 9×14 px kan dragen. Volgende stap zou per pixel tegen het model moeten (geen eigen tekenwerk); vraag van de maker: mag dat, of eerst een keurder?
2. **Ogen:** variant A volgt de regel (pupil + witte pixel onderhoek, geen glans linksboven); variant B (kale reductie, glans linksboven zoals het model) leest naast het model meer als "het model". Keuze voor Jordi/coördinator.
3. **Kleur nog model-tinten:** vleugel/kop-ramp T2–T5 ligt dicht bij elkaar (volume vooral via aders en rand); een Gen 3-kleurronde (licht linksboven, sikkel rechtsonder op vleugel en achterlijf) moet nog.
4. Poten zijn in de vorm het meest "opgebouwd" (as uit het model, breedte en knieën per regel); controleren op 12× of de knieën op de juiste plek lezen.
