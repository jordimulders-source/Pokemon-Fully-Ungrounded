# Langpootmug: frontsprite r2 (maker, 29 nov)

Start = `../r1/langpootmug.png`. Alleen de drie benoemde reparaties, in volgorde (`bouw2.py`, alles gelogd).
**Diff buiten de zones = 0** (gecontroleerd in `bouw2.py`). Figuur 1027 px, 16 kleuren incl. transparant.
Paletwijziging: alleen index 2 (iris, komt alleen in de ogen voor) 86,76,70 → 118,108,102 (grijze iris zoals in het model).
Lijf- en vleugeltinten ongewijzigd.

| zone | px t.o.v. r1 | wat |
|---|---|---|
| oog nabij (y 22–27, x 20–24) | 4 (+ iristint) | Rond Gen 3-oog: omtrek van Spinarak (`anim_front_gba` r34–38 c36–40, rijen 3-5-5-5-3, donkere ring), één middenrij herhaald tot de modelhoogte 6 (model 9×11 natief = 4,5×5,5 px). Binnen de ring: grijze iris, pupil 2×2, witte pixel in de onderhoek van de pupil (regel). De donkerste kern van het model ligt midden en iets omhoog (gemeten), dus geen aparte kijkrichting; de pupil ligt links, naar de kijkrichting van het lijf. Onderhoeken nu kopkleur, dus het oog is rond en geen vierkant blok meer. |
| oog ver (y 23–27, x 14–16) | 3 (+ iristint) | Half oog aan de rand: de linkerrand is iris (model kol. 10 = oogkleur, geen zwarte lijn), ronde boven- en onderkant, pupil 1×2 met witte pixel onderaan. |
| handjes (y 28–35, x 13–21) | 29 | Per spritepixel het 2×2-blok van het model opnieuw beslist (`handjes2.py`): ≥2 lege cellen → gat, ≥2 lijncellen → lijn, anders meest voorkomende pootbruintint. Daarna zwart alleen als buitenlijn aan de schaduwkant (lege buur rechts/onder); zwart binnenin → B1, zwart aan de lichtkant → selout B2. Resultaat: de linker hand is een gesloten lus met gat (y 32–33), de rechter hand een lichte poot naar beneden met een gat tussen beide (y 34–35). |
| knieën | 40 | Op elke poot een knobbel op de gemeten modelplek (natieve rijen waar de modelpoot ≥ 5 breed is; A, B, C, D, E ×2, F ×2 = 8 knobbels): 2×2 lichtere pootkleur (nabij B4/B3, ver T1/E) met omlijning (lichtkant B2/zwart, schaduwkant B1/zwart; omlijning alleen op lege pixels). |

## Zoektocht oog
`zoek_oog.py` doorzoekt alle `_gba`-sprites op donkere ogen met glans van 5–7 px (57 treffers, `kandidaten.png`). Bekeken: Paras, Poliwag en Seaking (ring + iris + pupil, maar 7–9 px breed met wit oogwit), Wigglytuff (7×7, wit oogwit), Dragonair (6×5, breder dan hoog) en Spinarak (5×5 rond, donkere ring). Gekozen is Spinarak: de enige ronde donkere ring op de modelmaat zonder oogwit. De binnenkant komt uit het model (iris) plus de regel (pupil, witte pixel), want Spinarak heeft de glans linksboven.

## Twijfels
- Het verre oog leest nu als een grijs halfrond met een pupil. Het model heeft daar meer glans; die zou volgens de regel linksboven komen en blijft dus weg.
- De handjes lezen op 2× als lus met gat. Op 1× blijven het kleine lichte vormpjes; de lussen zijn kleiner dan de vloeiende haken van het model.
- De knobbels op de verre poten (T1 op E) zijn bewust minder licht dan die op de nabije poten (perspectief).
