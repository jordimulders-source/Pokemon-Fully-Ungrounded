# Rugprompts protagonisten (23 dec)
Eén proef eerst: **M1**. Enige bijlage: het eigen front (`rug/bijlage_m1.png`, `af/m1_front.png` 16× vergroot). Nieuw gesprek.
- Gekozen omdat zijn front ook al een worp is, met dezelfde arm (links in beeld van achteren), en pet, capuchon en schoudertas meteen testen of losse onderdelen in alle vakken gelijk blijven.
- Vakken in de prompt: 1 stilstaan, 2 uithalen laag, 3 arm hoog, 4 losgelaten. **Volgorde in de game is anders** (`sBackAnims_Hoenn`): frame 0 = vak 2, 1 = vak 3, 2 = vak 4, 3 = vak 1.
- De hand is leeg: de game tekent de bal zelf. Maat uit Brendan (stilstaan: bovenkant hoofd op rij 12 van 64, hoofd met muts ±26 hoog en 34 breed, onderkant afgesneden bij het middel).

## Uitslag proef M1 (23 dec, `m1_rug_v1.jpg`): het recept werkt
- In één keer raak: zuiver raster (12,19 beeldpixels), vier juiste houdingen, zelfde ontwerp per vak. Afwijking: vakken van 80×80 in plaats van 64×64, alles dus 1,25× te fijn; bij 0,8 is hij precies zo hoog als Brendan (51 px).
- `natief.py` leest uit, `omzet_rug.py` maakt 64×256 in gamevolgorde met het palet van het front: hele rijen en kolommen weg, in het hoofd overal dezelfde. Versies op `vel_m1_v1.png`: A Brendan-maat, B tussenmaat, C hoofd heel (armen ingekort). Worp in gametempo: `worp_m1_v1.gif`. Alle drie afgevallen, zie ronde 2 onderaan.
- Zwakste plek van A: de open hand in het vak "arm hoog" (vingers gaan samen).

## M1
```
The attached image is my own character sprite: one person on a grid of exactly 64×64 pixels, enlarged. Draw the BACK SPRITE of this same person, as seen in a Pokémon Emerald battle (Game Boy Advance), when the player's own trainer stands in the lower left of the screen.

LAYOUT: one square image with four equal boxes, two by two, each with a thin light grey border. Each box is its own grid of exactly 64×64 pixels. The same person in all four boxes, always seen from the same side.

VIEW: we stand close behind him. We see his back. His head is turned to the RIGHT side of the image, so we see the back of the cap and a small part of his face in profile: one ear, one eye, nose, mouth. He is drawn much larger than in the attached image: only head, back and arms, cut off at the waist by the bottom edge of the box. No legs. The head with cap is about 26 pixels tall and there are about 12 empty rows above it.

THE FOUR BOXES are one throw:
1. TOP LEFT, standing still: back straight, both arms hanging down loosely, slightly away from the body.
2. TOP RIGHT, winding up: the arm on the LEFT side of the image swings out to the left, elbow bent, hand open at shoulder height. The other arm is bent in front of his body.
3. BOTTOM LEFT, about to throw: the same left arm is now raised, the open hand next to the back of his head. The upper body turns to the right.
4. BOTTOM RIGHT, just thrown: he leans forward to the right. The same arm is now stretched out to the upper right, past his face, fingers spread. The other arm hangs back at the lower left.
The hands are EMPTY in all four boxes: no Poké Ball anywhere. He has exactly two arms in every box.

HIS DESIGN FROM BEHIND, colors exactly as in the attached image:
- the orange cap is worn backwards, so its turquoise brim points to the LEFT, away from his face; the tuft of blond hair sticks out at the front, on the RIGHT, above his forehead; a little blond hair below the cap.
- the pale grey hood hangs down on his upper back, just below the neck.
- the football shirt: turquoise at the top, a white zigzag band across the middle of the back, orange below it.
- long white sleeves with turquoise cuffs, bare hands.
- one orange bag strap runs diagonally across his back, from his shoulder on the RIGHT side of the image down to his hip on the LEFT side, where the orange bag hangs, partly cut off by the bottom edge.
The head, cap, hair and shirt have the same size and the same shapes in all four boxes; only the pose changes.

GRAPHICS: every pixel is a clear square, all pixels the same size, no smaller pixels anywhere. The eye is one column of 2 dark pixels with one column of 2 white pixels next to it. At most 15 flat colors in the whole image, 2 to 3 shades per material, dark outline as in the attached image, no gradients, no anti-aliasing. White background, no ground, no shadow, no text.

AVOID: a full body with legs, a front view, a view straight from behind without a face, a small figure in a large empty box, anything crossing the edge of a box except at the bottom, a different design per box.
```

## Reserve: vakkenrecept met Brendan als tweede bijlage (niet getest)
Uit een parallel gesprek; alleen gebruiken als het recept van M1 qua maat of raster niet lukt. Neemt de worp van Brendan over.
Recept: vakkenrecept van de overworlds (beeld 1 eigen front, beeld 2 Brendan of May in vier vakken).

### M3 trenchcoat
Nieuw gesprek. Beeld 1: `rug/bijlage_m3.png`; beeld 2: `r3/bijlage_rug_man.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of a player character from Pokémon Emerald (Game Boy Advance): one person seen diagonally from behind, in four grey boxes of exactly 64×64 pixels, enlarged 10 times. The four boxes are four frames of throwing a Poké Ball.

Redraw IMAGE 2 so that it shows the hero from IMAGE 1. Keep the layout exactly: the same four boxes in the same 2×2 order, the same pixel size, the same viewing angle from behind, the head equally large and in the same place in each box, the body cut off by the bottom edge of the box in the same way.
Box 1 (top left): ready to throw, throwing hand held out behind him. Box 2 (top right): the throwing arm pulled up and back. Box 3 (bottom left): the arm stretched forward, just after the throw. Box 4 (bottom right): standing still, both arms down.

REPLACE:
1. HEAD: his mustard yellow beanie, seen from behind, with a strip of short black hair under it at the neck; dark brown skin, one ear and a bit of his cheek and eye visible.
2. TOP: the long camel trench coat seen from behind: wide collar, a seam down the middle of the back, the belt at the bottom edge. Long sleeves down to the wrist in all four boxes.
3. HANDS: bare dark brown hands, no gloves, no wristbands. All hands are empty: no Poké Ball, no bag.
4. Remove everything of the person in IMAGE 2: the white hat, the headband, the green backpack, the red and blue shirt.

It is the same man in all four boxes, with exactly the same colors as in IMAGE 1.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, black outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.

AVOID: legs or a full body, a smaller figure, a fifth pose, finer pixels, anything crossing the edge of a box.
```

## M1 ronde 2: op de juiste maat laten tekenen (23 dec, afgekeurd)
Jordi over versie A: "Maar de Brendan maat is dus niet netjes want dan kloppen de vormen niet meer". Rijen en kolommen schrappen (A, B en C) is dus geen eindroute, hooguit een maatbijlage. Bijlagen, in deze volgorde: 1 = `m1_rug_v1.jpg` (vormen), 2 = `bijlage_maat_m1.png` (maat en raster, `bijlage_maat.py`). Nieuw gesprek.
Kort gehouden: "exactly 64×64" in woorden werd in ronde 1 genegeerd (het werd 80×80); een bijlage met vakken werkte wel bij de overworlds (proef d). Dus één taak, en de maat uit de bijlage.
```
Two images are attached: the same back sprite of my own character, four frames of one throw in four boxes.

IMAGE 1 has the correct SHAPES, but its pixels are too small.
IMAGE 2 has the correct PIXEL SIZE: every box is exactly 64×64 pixels. Its shapes are damaged, because it was shrunk by deleting rows and columns.

Your only task: repair IMAGE 2. Keep its pixel size, its boxes and the place and size of the head, body, arms and hands. Redraw the damaged outlines, curves, face and fingers so that they look like the shapes in IMAGE 1, with the larger pixels of IMAGE 2.

Design, colors, poses and order of the boxes stay the same. Hands empty. Every pixel is one clear square, no smaller pixels anywhere, no gradients, no anti-aliasing, white background.
```

**Uitslag (`m1_rug_v2.jpg`):** raster klopt nu precies (64×64 per vak), maar Gemini trok de vervormde vormen van de maatbijlage over. Jordi: "Ik heb niet het gevoel dat dit werkt. De pet heeft zon lelijke vorm". Les: maat uit een bijlage werkt, maar geef nooit een beschadigde versie van het eigen ontwerp mee.

## M1 ronde 3: Brendans vakken voor de maat, eigen front voor het ontwerp (23 dec, nog niet getest)
Nieuw gesprek. Beeld 1: `rug/bijlage_m1.png`; beeld 2: `r3/bijlage_rug_man.png`. Vakken staan al in gamevolgorde. Jordi: "Gemini kan ook niet afbeeldingrn licht aanpassen, dus die aanpak moeten we niet doen": de prompt vraagt daarom een nieuw beeld.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of a player character from Pokémon Emerald (Game Boy Advance): one person seen diagonally from behind, in four grey boxes of exactly 64×64 pixels, enlarged 10 times. The four boxes are four frames of throwing a Poké Ball.

Draw a completely NEW image: the back sprite of the hero from IMAGE 1, in four frames. Do not edit or trace either image. IMAGE 1 is only for his design and colors. IMAGE 2 is only a guide for size and layout: the same four boxes in the same 2×2 order, the same pixel size, the same viewing angle from behind, the head equally large and in the same place in each box, the body cut off by the bottom edge of the box in the same way.
Box 1 (top left): ready to throw, throwing hand held out behind him. Box 2 (top right): the throwing arm pulled up and back. Box 3 (bottom left): the arm stretched forward, just after the throw. Box 4 (bottom right): standing still, both arms down.

THE HERO FROM BEHIND:
1. CAP: his orange baseball cap, worn backwards. The crown is a high, smooth, round dome that follows the back of his skull, curved at the top, not flat and not squashed. The turquoise brim starts at the lower edge of the cap at the back of his head and points to the LEFT and slightly down: a short, slightly curved brim. The cap is exactly the same shape in all four boxes.
2. HAIR AND FACE: a tuft of blond hair sticks out from under the cap above his forehead, on the RIGHT; short blond hair at the neck. Light skin, one ear, one blue eye, nose and mouth in profile.
3. TOP: a pale grey hood lying on his upper back; the football shirt, turquoise at the top, a white zigzag band across the middle, orange below; long white sleeves with turquoise cuffs down to the wrist in all four boxes.
4. BAG: one orange strap runs diagonally across his back, from the shoulder on the RIGHT side of the image down to the hip on the LEFT side, where the orange bag hangs, partly cut off by the bottom edge.
5. HANDS: bare hands, no gloves, all empty: no Poké Ball.
6. Nothing of the person in IMAGE 2 appears: no white hat, no headband, no green backpack, no red and blue shirt, no gloves.

It is the same man in all four boxes, with exactly the same colors as in IMAGE 1.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, black outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.

AVOID: legs or a full body, a smaller figure, a fifth pose, finer pixels, anything crossing the edge of a box.
```
