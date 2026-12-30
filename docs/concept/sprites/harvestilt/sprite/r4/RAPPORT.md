# Hooiwagen frontsprite r4: rapport van de maker

**Bestanden**
- `sprite_A.png`, `sprite_B.png`, `sprite_C.png`, elk met een `_8x.png`.
- `vel.png`: A | B | C | r3 | model op 8× (het model in spriteruimte, op dezelfde schaal), met daaronder 1× en 2× op een lichte en een donkere achtergrond.
- `kop_12x.png`: close-up van de kop op 12× met raster, in de volgorde A | B | C | r3 | model.
- Pijplijn: `gereedschap/maak.sh`.

## Werkwijze
- **Schaal en plek:** gelijk aan r3. Poten, knieën en voeten (rij ≥ 27, plus de linkerpoot naast de kaak) zijn 1-op-1 r3: 0 px verschil.
- **Omtrek:** het lijfmasker komt uit het model op 1024 px.
  - Poten zijn weggehaald met een opening (schijf r = 22).
  - Het torentje is weggehaald: alles boven de eerste rode pixel in kol. 440–575.
  - Daarna is de rand glad gemaakt als curve (sigma 6 modelpx) en per spritepixel bepaald met dekking ≥ 50 %.
  - Het lijf heeft dus geen hoeken en geen platte koepel; de koepel heeft zijn hoogste punt bij x 32–35.
- **Binnenkant:** per pixel de meest voorkomende modeltint onder 8×8 subpunten (geen middeling):
  - rood in 4 tinten: glans linksboven, rood 2 in het midden, rood 3 rechts en onder;
  - crème in 3 tinten.
  - Er zijn geen donkere kaders meer. Rij 13 had de schaduwrand onder het torentje; die krijgt nu de koepeltint van de rij eronder.
  - Selout aan de lichtkant is één stap donkerder dan de eigen tint (naast glans dus rood 2, anders rood 3). Aan de schaduwkant is de buitenlijn zwart.
- **Ogen:**
  - Maat en plek: rond, 6×6 rechts en 5×6 links, rij 15–20. Het midden ligt op het modelmidden (y 17,5).
  - Opbouw: oogbol wit, lichte ring rechts, bruine iris, zwarte pupil van 2×2 en 1 glanspixel.
  - Omlijning: rood diep alleen rond de oogbol. Waar het oog buiten de koepel steekt, is de omlijning links en boven tan (zoals de ring in het model) en elders zwart.
  - Het linkeroog steekt linksboven buiten de koepel; het rechteroog ligt op de koepelrand.
- **Glimlach:** gemeten op het model (in spriteruimte):
  - linkerhoek x 21,8–23 stijgend;
  - vlakke bodem x 23,4–26 op y 21,5;
  - rechterhoek x 26,6–28.
  - Als pixels: hoeken (22–23, 21) en (27–28, 21), bodem (24–26, 22). Lip in rood 3, met de crème direct eronder. De crème bolt links naar voren en loopt rechts als wang tot x 33 omhoog.

## Afwijking ten opzichte van r3 (px, zie `afwijking_X.txt`)

| | ogen | mond/kaakrand | lijf rest | poten/voeten |
|---|---|---|---|---|
| A | 43 | 22 | 36 | 0 |
| B | 69 | 21 | 32 | 0 |
| C | 45 | 22 | 36 | 0 |

Kleuren: 15 + transparant, hetzelfde palet als r3.

## Varianten
- **A, zo dicht mogelijk bij het model:** de pupil zit links in de oogbol met de glans linksboven, en de bruine iris eronder. In het model kijken de ogen naar links (de kijkrichting van het dier), niet naar rechts zoals de opdracht zei.
- **B:** ogen 1 px groter (7×7 en 6×7, rij 14–20), dezelfde opbouw.
- **C, afwijking op leesbaarheid:** de glanspixel staat in de onderhoek van de pupil, volgens de KERN-regel van Jordi ("in de onderhoek … niet linksboven"). De iris omringt de pupil rechts en onder.

## Twijfels
1. **Pupilrichting en glans:** het model kijkt naar links met de glans linksboven. Dat botst met de opdracht ("naar rechts") en met de KERN-glansregel. A volgt het model, C volgt de KERN-regel.
2. **Ogen staan lager dan in r3:** omdat de ogen 6 hoog zijn en op het modelmidden staan, ligt de glimlach 1 rij lager dan in het model (y 21–22 in plaats van 20,5–21,5).
3. **Omtrek bijna gelijk aan r3:** de omtrek wijkt maar ±36 px af. Ook r3 kwam uit het model, en op deze schaal heeft het model een vrij vlakke koepeltop (7 px) en bijna rechte zijkanten (rechts x 44–45 van rij 19 tot 27). Het "doos"-gevoel van r3 zat vooral in het oogkader. Blijft Jordi de vorm niet rond genoeg vinden, dan ligt dat aan de schaal en verhouding van het model zelf. Dan is een bewuste vormkeuze nodig, bijvoorbeeld een koepel die 1–2 rijen hoger is, of een groter lijf ten opzichte van de poten.
4. **Donkere hoek onder het linkeroog:** de onderkant van de oogomlijning plus de mondhoek geven daar nog een kleine donkere hoek. Die komt uit het model (de mondhoek ligt direct onder het oog).
