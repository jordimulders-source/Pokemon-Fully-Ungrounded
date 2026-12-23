# Gemini-prompts Gaucho, ronde 1 (23 dec)
Bijlagen: Wattson (front, gedrongen oude man) en Gentleman (overworld, hoofddeksel + baard), alleen als grafisch voorbeeld (`bijlagen.py`).
## Front (nieuw gesprek, bijlage: bijlage_front.png)
```
The attached image is an official trainer sprite from Pokémon Emerald (Game Boy Advance), enlarged 12 times. Use it ONLY as a reference for the graphics: pixel size, line thickness, dark outline, hard-edged shading, small number of colors, and how large a short, stocky old man is on the canvas. Do not copy his face, hair, clothes or pose.

Draw a NEW trainer in exactly those graphics: an old gaucho, a cattle herder from the plains of South America.

WHO HE IS: a short, stocky, broad grandfather of about 70 with weathered tan skin and a full, short white beard with a mustache. A natural, respectful portrayal, not a caricature.
CLOTHES, only these and nothing else:
1. a plain black beret, flat and wide, pulled slightly to one side, with white hair visible at the temple;
2. a heavy deep red wool poncho that hangs from his shoulders to just below his knees, with exactly one broad black band near the hem. It is one big, simple shape with three or four large clear folds;
3. below the poncho, a short piece of loose cream trousers and plain black boots.
POSE: he stands solid and relaxed, feet apart, and does not bother to take a battle stance. His arm on the left side of the picture comes out from under the poncho, bent at the elbow, and casually holds one Poké Ball at chest height. The poncho is lifted a little by that arm. His other arm stays hidden under the poncho.
FACE: he looks as if you just interrupted his break: dry, unimpressed, calm. Heavy white eyebrows, half-closed eyes looking straight at the opponent on the left. Each eye is one dark column 2 pixels high with a little white next to it. The mouth is closed and hidden by the mustache.

GRAPHICS: the whole figure is 50 to 56 pixels tall on a 64×64 pixel grid, so every pixel is as large and chunky as in the attachment. The head with beret is about 17 pixels tall. At most 15 flat colors in total, 2 to 3 clearly different shades per material, also in the black beret and in the white beard, strong contrast between light and dark, nearly black outline, light from the upper left. No gradients, no anti-aliasing, no soft texture. Full body, three-quarter view facing left, both boots visible inside the square. Show only the new character, enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.

AVOID: any extra accessories (no cup, gourd, knife, rope, lasso, belt, bag, scarf, cane, pipe or jewelry), any animal or Pokémon, a grin, an angry shout, hands in the pockets, a cowboy hat, a sombrero, a Mexican serape, small patterns or fringe on the poncho, chibi proportions, finer pixels than in the attachment, modern HD pixel art.
```

## Overworld (zelfde gesprek, pas na een goede front; bijlage: bijlage_overworld.png)
```
The newly attached image shows an official overworld sprite from Pokémon Emerald, enlarged 16 times. Use it ONLY as a reference for the graphics: size, pixel size, head-to-body proportions, outline, strong contrast and simple eyes. Do not copy his hat, clothes or colors.

Now draw the overworld sprite of the old gaucho you just designed, in exactly those graphics. Three views, each in its own box of 16×32 pixels, side by side on one baseline:
1. facing down toward the viewer, straight front view, both eyes visible;
2. facing up, straight back view;
3. facing left, side view.

Same flat black beret, same white hair and white beard, same tan skin, same long deep red poncho with its one black band (the band only 1 pixel high), same black boots. Use exactly the same colors as the battle sprite. Standing still, calm face, both arms hidden under the poncho, no Poké Ball. The figure is about 20 pixels tall and 14 to 16 pixels wide, and the head with beret is a little more than half of the height. From behind, the black beret, the white hair and the red poncho must be three clearly separate areas. Strong contrast: a visible lighter highlight on the beret and on the poncho, a nearly black outline. At most 15 flat colors, no gradients, no anti-aliasing. Show it enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.
```

# Ronde 2 (23 dec)
Jordi over r1: "Is dit echt een gaucho? Ik vind het niet heel kenmerkend"; daarna: "Ik wil veel meer een kenmerkende look, maar dan wel een oudere man". De kleding, snor, riem en houding hieronder zijn van Claude. De overworldprompt van ronde 1 vervalt; nieuwe versie na een goede front.
## Front (nieuw gesprek, bijlage: r1/gemini_front.jpg)
```
The attached image is a pixel art trainer sprite in the style of Pokémon Emerald (Game Boy Advance). Use it ONLY for the graphics: the pixel size, the 64×64 grid, the outline and the hard-edged shading. The character himself is not recognizable enough. Draw a NEW old man with a COMPLETELY NEW POSE and NEW CLOTHES.

He must be recognized at first glance, even as a black silhouette, as a classic GAUCHO: the traditional horseman of the Argentine pampas.

WHO HE IS: a proud, tough old gaucho of about 70. Weathered tan skin, deep lines in his cheeks, thick white eyebrows, a huge white mustache that hangs down past the corners of his mouth, and white hair down to his neck. No full beard: his chin is visible. A natural, respectful portrayal, not a caricature.

CLOTHES, only these:
1. HAT: a black gaucho hat with a low, flat-topped crown and a very wide, perfectly straight, flat brim. The brim is about 26 pixels wide, much wider than his head.
2. NECKERCHIEF: red, tied in one knot at the front of his neck.
3. SHIRT: plain white, with long loose sleeves.
4. PONCHO: deep red with exactly one broad black band near the edge. He does not wear it over his whole body: it is thrown over one shoulder only, the shoulder on the right side of the picture, and hangs down beside his body to his knee in two or three large folds. His chest, belt and both legs stay visible.
5. BELT: one wide dark brown leather belt with a single big round silver buckle.
6. TROUSERS: bombachas, extremely wide and baggy sand-colored gaucho trousers. Each leg balloons out far to the side and is gathered tightly at the top of the boot.
7. BOOTS: tall, plain black riding boots.

POSE: the stance of a man who has spent his whole life on a horse. Legs: planted wide apart and slightly bow-legged, with a clear open gap between them, both feet flat at the bottom. Arm on the left side of the picture: stretched out toward the left at chest height, holding out one Poké Ball. Arm on the right side of the picture: bent, the hand resting on the belt buckle, partly in front of the poncho. Back straight, chest forward, chin up.
FACE: calm, dry and unimpressed. The eyes are just below the hat brim and look at the opponent on the left. Each eye is one black column 2 pixels high with a little white next to it. The mouth is hidden by the mustache.

GRAPHICS: the whole figure is 56 to 60 pixels tall on a 64×64 pixel grid, with at least 2 empty pixels on every side, so every pixel is as large and chunky as in the attachment. The head with hat is about 16 pixels tall. At most 15 flat colors in total, 2 to 3 clearly different shades per material, strong contrast between light and dark, nearly black outline, light from the upper left. No gradients, no anti-aliasing. Full body, three-quarter view facing left. Show only the new character, enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.

AVOID: the beret, the closed poncho, the full beard and the pose from the attachment; a cowboy hat with a curled brim, a sombrero, a Mexican serape, jeans, narrow trousers; any other accessories (no knife, rope, lasso, cup, gourd, bag, cane, cigar, spurs); any animal or Pokémon; small patterns or fringe; chibi proportions; finer pixels than in the attachment; modern HD pixel art.
```

# Ronde 3 (23 dec): Emerald-vorm (GELUKT, Jordi: "Qua stijl en ontwerp vind ik deze subliem")
Jordi over r2: "Ik vind hem behoorlijk uit de toon vallen qua stijl idd", "Misschien nieuwe prompt met die veteran als bijlage", "Ik vind namelijk ook de vorm niet in de stijl", "Rechte lijnen enso". Design r2 is ok en blijft, in woorden; het r2-beeld gaat niet mee, want de blokvorm zou meekomen. Bijlage: Expert ♂ (aanname van Claude, "Veteran" staat niet in de repo).
## Front (nieuw gesprek, bijlage: alleen bijlage_expert.png)
```
The attached image is an official old man trainer sprite from Pokémon Emerald (Game Boy Advance), enlarged 12 times. Redesign him into a new trainer: an old GAUCHO, the traditional horseman of the Argentine pampas. The result must look as if the same Game Freak artist drew it for the same game.

KEEP from the attachment: the drawing style and the way the body is built. The same size and the same small head compared to the body, the same soft, curved and tapered shapes, the same slim wrists and small hands with separate fingers, the same shading in curved areas, the same thin outline.

SHAPE, the most important rule: no straight lines and no blocks. Every contour is a curve or a diagonal that keeps changing direction. No straight vertical or horizontal edge is longer than 5 pixels, except the hat brim. The shoulders slope, the back is slightly rounded, the arms taper toward the wrist, the head is round with a clear cheek and chin, the legs bend at the knee, the boots have a narrow ankle and a pointed toe. Cloth hangs in flowing, uneven folds that become narrower toward the end.

CHANGE:
1. FACE: weathered tan skin, thick white eyebrows, a big white mustache that hangs down past his mouth, no beard, white hair down to his neck. Calm, dry and unimpressed. Keep the face as simple as in the attachment.
2. HAT: a black gaucho hat with a low, flat crown and a wide, thin brim, seen slightly from above so that the brim is a flat oval, not a straight bar. Tilted a little.
3. CLOTHES: a loose white shirt with wide sleeves; a small red neckerchief; a dark brown leather belt with one round silver buckle.
4. PONCHO: deep red with one black band near the edge, thrown over the shoulder on the right side of the picture. It falls beside his body to his knee and swings out a little at the bottom.
5. TROUSERS instead of the blue robe: very wide, baggy, sand-colored gaucho trousers (bombachas) that balloon around the knees and are gathered into black riding boots.
6. POSE: he leans back slightly, with his weight on the leg on the right side of the picture and the other foot forward, knees bent outward like a man who has always ridden horses. The arm on the left side of the picture is stretched out in a relaxed curve and holds up one Poké Ball between his fingers: a full round ball, 7 pixels wide, red on top, white below. The other hand rests on his belt.

GRAPHICS: 64×64 pixel grid, every pixel as large as in the attachment. The figure is 56 to 60 pixels tall. The head is about 13 pixels wide without the hat. At most 15 flat colors, 3 clearly different shades per material, bright highlights, light from the upper left. OUTLINE as in the attachment: on the light side it is a darker shade of the material itself (brown along skin and trousers, blue-gray along the shirt, dark red along the poncho); nearly black only on the shadow side. The black hat and boots are drawn in dark blue-gray with a visible lighter highlight. No gradients, no anti-aliasing. Full body, three-quarter view facing left. Show only the new character, enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.

AVOID: a square head, a straight back, legs like posts, a rectangular torso, a thick black outline around everything, a cowboy hat, a sombrero, a Mexican serape, any other accessories (no knife, rope, cup, bag, cane, spurs), any animal or Pokémon, chibi proportions, finer pixels than in the attachment, modern HD pixel art.
```
## Overworld r3 (NIEUW gesprek, bijlagen: bijlage_1_hiker_overworld.png, bijlage_2_gaucho_front.png)
```
Two images are attached. IMAGE 1 is the finished overworld sprite of another character, the Hiker, from my Game Boy Advance game, enlarged 16 times: front view, back view and left side view. IMAGE 2 is the battle sprite of the Gaucho.

Edit IMAGE 1: turn the Hiker into the Gaucho by changing his clothes and colors. Treat image 1 as a fixed template. Keep the same image size, the same pixel size, the same positions, the same three views, the same total height, the same big head, the same short stubby body, the same eyes and the same tiny legs. Do not make him taller, slimmer or more realistic.

SIZE CHECK, in sprite pixels: the whole figure is exactly 21 pixels tall and at most 14 pixels wide. The hat and head together take the top 11 rows. Everything below the chin is only 10 rows: about 6 rows shirt and poncho, 2 rows trousers, 2 rows boots.

CHANGE only this, with the colors of image 2:
- Hat: the dark blue-gray gaucho hat with a low, flat crown, the same width as the Hiker's hat, without the feather; one lighter blue-gray highlight on the crown and brim, a nearly black underside.
- Face: light tan skin, a white mustache of 1 or 2 rows below the eyes. Hair: white, visible beside the face in the front and side view, and as a clear white band under the hat in the back view.
- Body: white shirt with light blue-gray shadow and a small red neckerchief of 1 or 2 pixels at the throat.
- Poncho: deep red, over his right shoulder only. Front view: it covers the left third of the body in the picture. Back view: it covers the right half of the back, the other half is white shirt. Side view (facing left): plain white shirt with a red strip of poncho along his back. One black row near the bottom edge of the poncho.
- Remove the backpack and its straps in all views.
- Trousers: sand-colored and baggy. Boots: dark blue-gray with a nearly black sole.

Keep the strong contrast and nearly black outline of image 1. At most 15 flat colors, no gradients, no anti-aliasing. No Poké Ball. Plain white background, no ground, no shadow, no text.
```
