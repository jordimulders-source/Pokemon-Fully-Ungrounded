# Hooiwagen frontsprite r1: rapport van de maker

Model: `../../model/model.png` (Gemini r5, Jordi 1 dec). Eén toegestane afwijking: het witte torentje met de stipjes is weg.
Uitkomst: `sprite.png` (64×64, geïndexeerd, index 0 = achtergrond (152,208,160)), `sprite_8x.png`, `vel.png`.
Pijplijn: `gereedschap/maak.sh` (geeft dezelfde sprite opnieuw).

## Methode (model overnemen, niet hertekenen)
1. **Pitch** (`pitch.py`, kamfunctie over 3–40 px, geen vast bereik): toppen op 10,24 en 30,72, maar beide fases van 10,24 scoren hoog (3,42 en 2,64), dus de echte cel is **5,12 px** (1024/200), fase ±4,1. Op 4× bij de ogen nagekeken: cellen van ±5 px.
2. **Natief raster** (`natief.py`): 200×200, figuur **188×157**. Per cel de meest voorkomende modelkleur (k-means, 26 modelkleuren), geen mediaan of menging. Achtergrond = wit dat met de beeldrand verbonden is (zo blijft de witte oogglans figuur).
3. **Torentje weg** (`torentje.py`, op het natieve raster vóór de reductie): torentjecellen = niet-rode cellen in het vak boven de rug. De rugcontour is gemeten op de bovenste lijfcellen links (kol. 78–86) en rechts (113–126) van het torentje, en er is een parabool door gelegd (`torentje.txt`; top op natieve rij ±31). Boven de parabool achtergrond; daaronder per kolom de opbouw van de rand ernaast (randtint, tint eronder, daarna het rode vlaklabel dat in die kolom onder het torentje stond). 144 natieve cellen gewijzigd; niets verzonnen buiten die afleiding.
4. **Exacte 2×-reductie met regels** (`reduceer.py 2 1 1`): 94×74. Lijn wint (≥2 lijncellen, of 1 als de lijn buiten het blok doorloopt), daarna de meest voorkomende materiaalgroep (bij gelijkspel de donkerste), en kleine vormen (glans, pupil, knie) die verdwenen worden teruggezet (11). Materiaalgroepen worden uit de RGB afgeleid (`groepen.py`).
5. **Naar 64** (`smal.py 64 56 5 4 0.75 0.6 0.8`). Een 3×-reductie gaf 62×50 maar de ogen verdwenen en de poten braken (getest, verworpen). Gewone kolomschrapping (`schrap.py`, niet gebruikt) maakte de poten 1 px dun. Wel gebruikt:
   - **Hoogte** 74 → 56: per doelrij de dichtstbijzijnde bronrij. Gezichtsrijen helling 1, overige lijfrijen 0,8, poten 0,72. Geen menging.
   - **Breedte** 94 → 64 per rij: een vaste afbeelding g(x) met helling 1 in de gezichtskolommen (gezicht beschermd), 0,6 in de rest van het lijf en 0,58 voor de poten. Poten (runs ≤ 5 px) worden **als onderdeel verschoven**: hun midden komt op g(midden) en de randpixels blijven staan. Uit het midden valt hoogstens 1 px weg, tot minstens 4 px breed. Brede runs (lijf, voeten) worden geschrapt door de dichtstbijzijnde bronpixel te nemen.
6. **Technisch opschonen** (`afwerk.py`): elk modellabel krijgt een tint van zijn materiaal (op helderheid). Buitenlijn: lijf in 4 richtingen; poten alleen links en rechts (anders wordt een schuine poot over de hele breedte lijn), en de onderkant alleen bij de voeten. Rechts/onder zwart (aarde: donkerbruin zoals in het model), links/boven de selout-tint. Ruis: 5 losse pixels.
7. **Ogen en mond per pixel naar het model** (`oog.py`): de 2×-regels maakten de ogen tot vlekken. Ze zijn opgebouwd uit de modelcellen (natief rij 39–50, linkeroog kol. 70–80, rechteroog 85–96), 2 cellen = 1 px. Ring, oogwit, donkere iris links-onder met de donkere irisrand bovenaan, zwarte pupil, glans op de modelplek, bruine iris onder en crème schaduw rechts in het oogwit. Linkeroog met een crème-schaduwring zoals in het model; rechteroog met een donkerrode ring. Mond: de modelglimlach (antraciet + zwart) als doorlopende lijn.
8. **Pootvorm** (`eind.py`): bij de verste rechterbovenpoot zijn rij 29, 30 en 32 als geheel 1 px naar rechts geschoven, zodat de rand gelijkmatig 1 px per rij daalt (vormen leidend). Geen kleur veranderd. Twee voetinkepingen tussen de tenen komen terug uit de 2×-reductie (verste linkervoet en tweede linkervoet: onderste pixel leeg, de pixel erboven wordt aardelijn); het schrappen van brede runs had ze weggehaald.

## Palet (14 kleuren + transparant)
| idx | RGB | gebruik |
|---|---|---|
| 0 | 152,208,160 | achtergrond |
| 1–4 | 248,104,88 · 224,56,56 · 176,32,48 · 112,24,40 | rood: licht (naar oranje), basis, schaduw, diep/selout (naar paars) |
| 5–7 | 248,240,216 · 216,200,168 · 160,136,112 | crème: kaak, knieën, oogwit, ring linkeroog |
| 8–10 | 144,108,76 · 100,70,50 · 58,40,32 | aarde; 10 = lijn van de aarde en irisrand |
| 11–12 | 120,40,56 · 80,24,36 | bordeaux (verre poten) |
| 13 | 60,56,64 | antraciet (verre pootpunten, mondhoek) |
| 14 | 24,16,24 | lijn |

Licht linksboven komt uit het model: lichte band en licht vlak linksboven op de koepel, schaduw rechts. Helderheidsstappen in het rood: ±141 / 95 / 66 / 45.

## Afwijking van de kale reductie (op het palet gezet), per zone (`afwijking.txt`)
- Ogen en mond (rijen 11–20, kol. 19–32): **51 px** (oog.py: rechteroog 26, linkeroog 19, mond 2; de rest is selout aan de lijfrand).
- Torentjeplek (rijen 7–11, kol. 28–42): **7 px** (selout op de nieuwe rugrand; het torentje zelf ging al op het natieve raster weg).
- Rest van het lijf: **20 px** (buitenlijn/selout).
- Poten: **150 px** (vooral buitenlijn links/rechts en de onderrand van de voeten; ±12 px door het verschuiven in stap 8, 4 px door de voetinkepingen).
- Totaal 228 van 1319 figuurpixels.

## Eigen zwakke punten / twijfels
1. **Verhouding lijf : poten.** Het gezicht is beschermd (helling 1), dus het lijf is relatief groter dan in het model: ±56 % van de breedte tegen 41 % in het model. De knieën en voeten staan wel op dezelfde relatieve plekken als in het model (verste linkerknie 14 % tegen 18 %, verste rechterknie 83 % tegen 83 %, middelste poot 39 % tegen 39 %). Met de ogen op modelschaal (3 px) verdwijnen de pupillen; dit is de afweging "ogen leesbaar". Ik heb het niet verder gerepareerd: kleinere ogen zijn slechter. Keurder/Jordi beslist.
2. **Glans in de pupil staat linksboven in het donker**, op de modelplek (het model heeft hem daar in beide ogen). Dat botst met de les van de vuurduivel ("in de onderhoek ... niet linksboven"). Ik heb het model gevolgd (eis 1); de glans raakt het oogwit niet. Als het een onderhoek moet zijn: 1 px per oog verplaatsen.
3. **Voeten** (gerepareerd): de inkepingen van de gevorkte wortelvoeten zijn waar het model ze heeft teruggezet. De donkere voeten hebben in het model geen inkeping en blijven plankjes op een zwarte onderrand. Op 64 px blijven het vereenvoudigde vorkjes.
4. **Rechts onder het lijf** liggen de donkere rechterpoot en de verste rechterpoot dicht tegen elkaar (rijen 26–33). In het model liggen ze ook dicht bij elkaar, maar op 64 px is het drukker. Niet "opgeruimd" (rustig = verknald).
5. **Aarde** heeft modelvlekken (tinten 8/9) als losse pixels in 2–3 px brede poten. Dat is bewust textuur uit het model, maar de clusterregel (< 3 px) wordt daar niet gehaald.
6. Het model toont **6 poten** (3 links, 3 rechts, 2 daarvan donker), niet 8. De sprite volgt het model.
