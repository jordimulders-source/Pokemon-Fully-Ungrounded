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

## M1 ronde 3: Brendans sprite met het ontwerp van M1 (23 dec, getest: vijf beelden)
Jordi: "Laten we gewoon weer de brendan/may sprites met de ontwerpen van onze protags doen". Mannen op Brendan (`r3/bijlage_rug_man.png`), vrouwen op May (`r3/bijlage_rug_vrouw.png`); vakken staan al in gamevolgorde. Nieuw gesprek. Beeld 1: `rug/bijlage_m1.png`; beeld 2: `r3/bijlage_rug_man.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: cap, hair, skin, clothes, bag and colors.

THE HERO FROM BEHIND:
1. CAP: an orange baseball cap worn backwards, in place of the white hat. The crown is a high, smooth, round dome that follows the back of his skull. The turquoise brim sits at the back of his head and points to the LEFT and slightly down, short and slightly curved. The same cap in all four boxes.
2. HAIR AND FACE: a tuft of blond hair sticks out from under the cap above his forehead, on the RIGHT; short blond hair at the neck. Light skin, blue eye.
3. TOP: a pale grey hood lying on his upper back; the football shirt, turquoise at the top, a white zigzag band across the middle, orange below; long white sleeves with turquoise cuffs down to the wrist.
4. BAG: one orange strap runs diagonally across his back, from the shoulder on the RIGHT side of the image down to the hip on the LEFT side, where the orange bag hangs, partly cut off by the bottom edge. No backpack.
5. HANDS: bare hands without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```

## Algemene rugprompt, voor alle acht mensen (23 dec, getest: alle zeven gaven meteen het juiste personage)
Jordi: "Ah damn ik dacht dat je een algemene prompt had gedaan". Per personage een nieuw gesprek. Beeld 1: `rug/bijlage_<m1..m4, v1..v4>.png`; beeld 2: `r3/bijlage_rug_man.png` (mannen) of `r3/bijlage_rug_vrouw.png` (vrouwen).
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of a player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person.

FROM IMAGE 2, the build of the sprite: the four boxes, the pixel size, the four poses, the viewing angle from behind, the size and place of head, body, arms and hands, and where the body is cut off at the bottom.

FROM IMAGE 1, the person: hair, headwear, skin, eye color, clothes, bag and all colors. Think about how this outfit looks from behind: the back of the hair or headwear, the back of the clothes, the sleeves exactly as long as in IMAGE 1. Hair or headwear keeps its own shape and may be larger or smaller than that of the person in IMAGE 2. A bag worn over the shoulder is visible on the back or hip, with its strap across the back; a bag carried in the hand is left out. Both hands are empty: no Poké Ball.

Nothing of the hair, hat, clothes, gloves, bag or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.

AVOID: legs or a full body, finer pixels, a different design per box, anything crossing the left, right or top edge of a box.
```

## Uitslag M1 ronde 3 (`m1_rug_r3_1..5.jpg`)
- Jordi: "ik had slechts bij 1 ook de blonde protagonist toegevoegd. De andere vier waren de zwarte man, 2 vrouwen en de alien". Alle vijf werden toch M1, op Brendan (1, 2) of May (3, 4, 5): de details komen uit de tekst van de M1-prompt, dus die beschrijving wint van het front in de bijlage. Voor de anderen de algemene prompt, die geen personage beschrijft.
- Raster: 2, 3 en 5 staan zuiver op 64x64 en zijn omgezet zonder rijen of kolommen te schrappen (`rug64.py`, `m1_rug_64_r3_*.png`); 1 en 4 zijn te fijn (80) en alleen ter vergelijking. Vel `vel_m1_r3.png`, worp `worp_m1_r3.gif`. Keuze wacht op Jordi.
- Jordi: "Ze zijn niet allemaal consistent met het ontwerp ook". Nagekeken: 1 mist de tas in drie vakken en de kuif wisselt; 2 heeft overal de tas, maar een veel te kleine kuif; 3 mist de tas in twee vakken en de kuif in een; 4 en 5 hebben overal kuif en tas (4 is te fijn; bij 5 loopt de riem in "los" langs de borst).
- Jordi: "Bij 5 verandert de tas idd bij het 3e beeld". Versie 5b (`riem_m1.py`, `m1_rug_64_r3_5b.png`, vel `vel_m1_5b.png`): alleen in dat beeld de riem verplaatst naar de schouder dicht bij ons, schuin over de borst zoals bij Brendan; de tas hangt daar aan de andere heup, uit beeld. Wacht op Jordi.
- **5b goedgekeurd** (Jordi, 23 dec: "Prima. Niemand die dat op zal vallen verder. Armgrootte van May zie ik niet erin, dus prima."): `af/m1_rug.png`.

## M3, eigen prompt (23 dec, nog niet getest)
Jordi vroeg of een algemene of een specifieke prompt beter werkt; advies Claude: specifiek per protagonist, want Gemini volgt de tekst sterker dan de bijlage. Deze is de proef. Nieuw gesprek. Beeld 1: `rug/bijlage_m3.png`; beeld 2: `r3/bijlage_rug_man.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: hat, hair, skin, clothes and colors.

THE HERO FROM BEHIND:
1. BEANIE: a mustard yellow knitted beanie in place of the white hat, worn far back on his head, soft and rounded, with a folded edge. The same beanie in all four boxes.
2. HAIR AND FACE: very short black hair, visible in front of the beanie above his forehead, on the RIGHT, and below the beanie at his neck. Dark brown skin, dark eye.
3. COAT: a camel brown trench coat with a wide collar lying around his neck. From behind the coat covers his whole back, with a fold running down the middle. Long camel sleeves down to the wrist.
4. BOX 3 (bottom left), where his chest is visible: the coat hangs open, with the burgundy vest and the small white shirt collar under it.
5. HANDS: bare dark brown hands without gloves, empty. No bag, no backpack and no strap in any box.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```
Uitslag (`m3_rug_r1.jpg` → `m3_rug_64_r1.png`, vel `vel_m3_r1.png`, worp `worp_m3_r1.gif`): in een keer goed. Zuiver 64x64, beanie, haar en jas in alle vakken gelijk, 12 kleuren uit zijn frontpalet. De eigen prompt werkt dus. Wacht op Jordi.

# De andere zeven, elk een eigen prompt (23 dec, nog niet getest)
Jordi: "Schrijf de andere zeven prompts ook alvast". Per personage een nieuw gesprek; beeld 1 = eigen front, beeld 2 = Brendan of May (alien: Brendan). Kanten van tassen afgeleid van de fronts en gespiegeld naar de rug; in vak 3 is de borst zichtbaar en wisselt de riem dus van kant. Hoe de kleding er van achteren uitziet is invulling van Claude.

## M2, de man met de sombrero
Beeld 1: `rug/bijlage_m2.png`; beeld 2: `r3/bijlage_rug_man.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: hat, hair, skin, clothes, bag and colors.

THE HERO FROM BEHIND:
1. HAT: a Colombian straw hat (sombrero vueltiao), cream with black bands, in place of the white hat. A round crown and a wide brim that curls up at the sides. The whole hat stays inside the box. The same hat in all four boxes.
2. HAIR AND FACE: shaggy, half-long black hair that covers his neck and ear under the hat. Brown skin, dark eye.
3. SWEATER: a loose red knitted sweater with darker red knit bands. From behind it is red all over. Long red sleeves with frayed cuffs at the wrist.
4. BAG: a cream shoulder bag on a cream strap. The strap hangs over the shoulder on the LEFT side of the image, close to his neck, and the bag hangs at the hip on the LEFT, partly cut off by the bottom edge. No backpack.
5. BOX 3 (bottom left), where his chest is visible: the cream band with the turquoise zigzag runs across his chest. The strap lies over the far shoulder, on the RIGHT; the bag is hidden behind his body.
6. HANDS: bare brown hands without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```

## M4, de man met de bucket hat
Beeld 1: `rug/bijlage_m4.png`; beeld 2: `r3/bijlage_rug_man.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: hat, hair, skin, clothes, bag and colors.

THE HERO FROM BEHIND:
1. HAT: a cream bucket hat with a soft, sloping brim all around, in place of the white hat. The same hat in all four boxes.
2. HAIR AND FACE: long, wavy brown hair that falls from under the hat down to his shoulders and covers his neck. Light tanned skin, green eye.
3. SHIRT: a loose Hawaiian shirt, orange with purple patches and dark red edges, with a collar. Wide SHORT sleeves that end above the elbow; his forearms are bare.
4. BAG: a purple cloth tote bag. Its strap hangs over the shoulder on the LEFT side of the image, and the bag hangs at the hip on the LEFT, partly cut off by the bottom edge. No backpack.
5. BOX 3 (bottom left), where his chest is visible: the shirt hangs open over his bare chest, no undershirt. The purple strap lies over the far shoulder, on the RIGHT; the bag is hidden behind his body.
6. HANDS: bare hands without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```

## V1, de blonde vrouw
Beeld 1: `rug/bijlage_v1.png`; beeld 2: `r3/bijlage_rug_vrouw.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: hair, skin, clothes, bag and colors.

THE HERO FROM BEHIND:
1. HAIR: golden blond hair in two round space buns high on her head, one on the LEFT and one on the RIGHT, each with a pink center. No hat and no bandana. The hair is combed up, so her neck is bare; one loose pink strand hangs in front of her ear. The same hair in all four boxes.
2. FACE: light skin, blue eye.
3. TOP: a short, light blue off-shoulder top. Her neck, shoulders and upper back are bare; the blue top starts below the shoulders, with short puffed sleeves around the upper arms. The rest of her arms is bare. Below the top a strip of bare skin, and at the bottom edge the white waistband of her skirt.
4. BAG: one pink strap runs diagonally across her back, from the shoulder on the RIGHT side of the image down to the hip on the LEFT side, where the pink bag hangs, partly cut off by the bottom edge. No backpack.
5. BOX 3 (bottom left), where her chest is visible: the pink strap runs from the near shoulder, on the LEFT, diagonally down across the blue top to the RIGHT; the bag is hidden behind her body.
6. HANDS: bare hands without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```

## V2, de zwarte vrouw
Beeld 1: `rug/bijlage_v2.png`; beeld 2: `r3/bijlage_rug_vrouw.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: hair, skin, clothes, backpack and colors.

THE HERO FROM BEHIND:
1. HAIR: dark brown hair with volume, combed back into a round, curly bun LOW at the back of her head, against the neck, on the LEFT side of the image. No bun on top of the head, no hat and no bandana. The same hair in all four boxes.
2. FACE: deep brown skin, dark eye, a small golden hoop earring.
3. JACKET: a short, wide, sunny yellow windbreaker with purple shoulders and a high yellow collar. The sleeves are pushed up to the elbow; her forearms are bare.
4. BACKPACK: a purple and yellow travel backpack in the middle of her back, between her shoulders, partly cut off by the bottom edge.
5. BOX 3 (bottom left), where her chest is visible: the jacket hangs open over a white sports top. One purple strap lies over the near shoulder, on the LEFT, and a part of the backpack is visible behind that shoulder.
6. HANDS: bare deep brown hands without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```

## V3, de vrouw met de vlechtjes
Beeld 1: `rug/bijlage_v3.png`; beeld 2: `r3/bijlage_rug_vrouw.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: hair, skin, clothes, bag and colors.

THE HERO FROM BEHIND:
1. HAIR: smooth black hair with a middle parting, in two braids that start low behind her ears. One braid points diagonally down to the LEFT, the other diagonally to the RIGHT. Each braid has a small golden band near its end. No hat and no bandana. The braids stay inside the box. The same two braids in all four boxes.
2. FACE: warm brown skin, dark eye.
3. JACKET: a short, thick, fluffy cream faux fur jacket with a big soft collar. It covers her whole upper back and ends above the waist. Long, thick, fluffy sleeves down to the wrist. Below the jacket a strip of bare skin, and at the bottom edge the top of her light blue jeans.
4. BAG: a small mustard yellow bag at the hip on the LEFT side of the image, partly cut off by the bottom edge. Its strap runs under the jacket, so no strap is visible on her back. No backpack.
5. BOX 3 (bottom left), where her chest is visible: the jacket hangs open over a short white top and a bare belly.
6. HANDS: bare hands without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```

## V4, de vrouw met de baret
Beeld 1: `rug/bijlage_v4.png`; beeld 2: `r3/bijlage_rug_vrouw.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: hat, hair, skin, clothes, bag and colors.

THE HERO FROM BEHIND:
1. HAT: a dark green beret, soft and round, with a tiny stem on top, in place of the green bandana. It is worn sloping toward the back of her head. No loose ends of cloth. The same beret in all four boxes.
2. HAIR AND FACE: long, wavy brown hair that falls from under the beret over her neck and shoulders. Light skin, green eye.
3. CAPE: a green cape that covers her shoulders, her whole back and her upper arms, with a few folds. Under it cream sleeves cover her forearms down to the wrist.
4. BAG: one dark brown strap runs diagonally over the cape, from the shoulder on the LEFT side of the image down to the hip on the RIGHT side, where the brown leather bag hangs, partly cut off by the bottom edge. No backpack.
5. BOX 3 (bottom left), where her chest is visible: the cape has two small golden buttons at the front, with a small cream collar. The strap runs from the far shoulder, on the RIGHT, diagonally down to the near hip, on the LEFT, where the bag hangs.
6. HANDS: bare hands without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```

## Alien
Beeld 1: `rug/bijlage_alien.png`; beeld 2: `r3/bijlage_rug_man.png`.
```
IMAGE 1 is the front sprite of my own hero. IMAGE 2 shows the official back sprites of the player character from Pokémon Emerald (Game Boy Advance): four frames of throwing a Poké Ball, in four grey boxes of exactly 64×64 pixels, enlarged 10 times.

Draw the back sprites of IMAGE 2 with the hero from IMAGE 1 in place of that person. Everything about the build of the sprite comes from IMAGE 2: the four boxes, the pixel size, the four poses, the viewing angle, the size and place of head, body, arms and hands, and where the body is cut off at the bottom. Everything about the person comes from IMAGE 1: head, eyes, skin, patterns, cape, bag and colors.

THE HERO FROM BEHIND:
1. HEAD: this hero is an alien, not a human. A large, perfectly round, glossy black ball in place of the head and the hat, about as large as the head and the white hat of IMAGE 2 together, on a thin neck. No hair, no hat, no ears, no nose, no mouth. A soft purple shine on the upper LEFT. The whole head stays inside the box. The same head in all four boxes.
2. EYE: because the head is turned to the right, one eye is visible, near the RIGHT edge of the ball: a white square ring with a blue iris and a small light, as in IMAGE 1.
3. BODY: cream-colored skin. The arms are bare and cream, with a blue-red-blue band around each wrist.
4. CAPE: a short red woven cape with a golden edge lies over the upper back and hangs down over the shoulder on the RIGHT side of the image. Below the cape the back is red.
5. BAG: a small cream shoulder bag at the hip on the RIGHT side of the image, partly cut off by the bottom edge. Its strap disappears under the cape. No backpack.
6. BOX 3 (bottom left), where the chest is visible: the chest is red with the golden woven mask pattern of IMAGE 1. The cape hangs over the near shoulder, on the LEFT.
7. HANDS: bare cream hands with fingers, without gloves, empty.

Nothing of the clothes, hat, hair or colors of the person in IMAGE 2 remains. It is the same hero in all four boxes, with the same head, clothes and colors.

GRAPHICS: at most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing, every pixel a clear square as large as in IMAGE 2. White background, no shadow, no text.
```
