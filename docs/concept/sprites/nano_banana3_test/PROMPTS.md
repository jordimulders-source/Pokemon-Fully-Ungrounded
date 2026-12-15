# Test Nano Banana 3 (9 dec)

Nano Banana 3 (Gemini, 8 dec) kan één object bewerken terwijl de rest blijft staan, beelden in lagen splitsen en transparante achtergronden maken. Test op drie dingen die nog niet goed of nog niet gedaan zijn (Jordi koos 1, 3 en 4).
Elke prompt in een nieuw gesprek, alleen de genoemde bijlage. Resultaten als `<soort>_nb3_p1.png` in deze map.

## 1. Kunturay: aansluiting van de klauwen
Bijlage: `kunturay_front_8x.png` (onze af-sprite, 8×). Stand: "aansluiting klauwen kan later beter"; Jordi eerder: klauwen duidelijker omlijnd tegen de staart, kleur C (karmijn), "fearow goed, maar nu is het 2 keer dezelfde klauw".

```
Edit the attached image. It is a finished Gen 3 Pokémon battle sprite, enlarged 8 times: every sprite pixel is an 8×8 block. Edit only one object: the two crimson talons under the body. Everything else (wings, head, collar, body, tail, colors, outline, position) stays exactly the same, block for block.

What to change in the talons: they should connect cleanly to the legs under the body, and be clearly separate from the tail feathers behind them, with a dark outline all around each talon. The near talon is in front; the far talon sits a little higher and partly behind the near one, so they do not look like two copies of the same foot. Keep the same crimson colors and the same size as now.

Keep the same pixel grid of 8×8 blocks and the same limited palette. Transparent background, no shadow, no effects, no text.
```

Resultaat: `kunturay_nb3_p1.png` (15 dec). Teruggemeten op het 64×64-raster: 1825 van 1862 pixels gelijk; de verschillen zitten in rij 47–53 (de klauwen) plus 2 ruispixels. Alleen de klauwen zijn dus bewerkt, maar de wijziging is klein (een paar pixels omlijning; `kunturay_klauw_vergelijk.png`: links nu, rechts NB3). Achtergrond grijs met ruis, niet transparant.

## 3. Sunperor: driekwart-model voor het icoon (route 3)
Bijlage: `sunperor_front_8x.png`. Route 3 uit `docs/lessen/ICOON_WERKWIJZE.md` §2 (Cuyby-prompt als basis): Gemini maakt alleen een driekwart-model op frontgrootte; het icoon komt daarna via route 2 (geen icoon vragen). Eerder liep Sunperor vast op de kop en de kroon (r3/r4).

```
This is a Pokémon battle sprite of my creature, seen from the front, enlarged 8 times. Draw the same creature in a three-quarter view: turned toward the left, so its left side is closer to the viewer and the right side turns away. The face stays visible: both eyes and the beak, with the far eye a little narrower and closer to the edge of the head.

Keep my creature exactly as it is: same colors, same art style and dark outline, the same big fan-shaped orange-red crown with lilac edge and gold dots, the same white face mask, the same dark brown body with the golden belly, the same golden staff in its right hand, the same raised dark wing on the other side, the same golden legs. Same size and same proportions as in my image. Do not add anything new and do not redesign it.

Gen 3 pixel art, transparent background, no ground, no shadow, no effects, no text.
```

Resultaat: `sunperor_nb3_p1.png` (15 dec). 1529 van 1636 pixels gelijk aan de front: geen driekwart, vrijwel dezelfde sprite. Achtergrond grijs, niet transparant.

## 4. Cosmodome: frame 2
Bijlage: `cosmodome_front_8x.png`. Frame 2 was het zwakst van batch A (`graphics_proef/frame2/batch_a/`). Test van bewerken per object: alleen de bollen en panelen bewegen, de rest blijft blok voor blok gelijk.

```
Edit the attached image. It is a finished Gen 3 Pokémon battle sprite, enlarged 8 times: every sprite pixel is an 8×8 block. Make the second animation frame by editing only these objects: the four round eye pods and the dark purple solar panels. The central hub and the white tubes between them stay exactly the same, block for block, in the same position.

Changes: each eye pod turns slightly, so its teal eye looks a little more toward the lower left; each solar panel tilts a few degrees around the point where it attaches. Nothing grows, shrinks or moves away from the station.

Keep the same pixel grid of 8×8 blocks, the same colors and the same dark outline. Transparent background, no shadow, no effects, no text.
```

Resultaat: `cosmodome_nb3_p1.png` (15 dec). 1216 van 1228 pixels gelijk, geen enkele sterk afwijkend: bollen en panelen niet bewogen. Achtergrond grijs, niet transparant.

## Conclusie p1 (15 dec)
NB3 laat wat niet bewerkt mag worden echt staan (98–99 % pixelgelijk op het sprite-raster), maar voert de gevraagde verandering op een 8×-sprite nauwelijks of niet uit, en levert geen transparante achtergrond.

## 1b. Kunturay: klauwen op het model (15 dec)
Bijlage: `kunturay_model_r7.png` (= `hanan_pacha/gemini/r7.png`, het model, 1024²). In r7 zijn de klauwen goud, net als de staart, en vormen ze een kluwen ("model heeft zelf een kluwen bij de voeten", SPEC r7). In de sprite koos Jordi kleur C (karmijn) en de Fearow-klauw. Daarna weer overnemen zoals altijd (natief raster → 2×).

```
Edit the attached image. Edit only one object: the two feet with talons under the body, where they now blend into the golden tail feathers. Everything else (wings, head, collar, body, tail feathers, colors, outline, pose, position, size) stays exactly the same, pixel for pixel.

What to change in the feet: two clear bird-of-prey feet with curved talons, like a Fearow foot, in crimson red with a dark outline all around, so they stand out clearly against the golden tail behind them. They connect to the legs under the white thigh feathers. The near foot is in front; the far foot sits a little higher and partly behind it, so they are not two copies of the same foot.

Same pixel-art style and pixel size as the rest of the image. Plain white background, no shadow, no effects, no text.
```

Resultaat: `kunturay_model_nb3_p1.jpg` (15 dec). Per pixel tegen r7: 4,0 % van de voorgrond anders, waarvan 13 816 px in het voetenvak (y 640–860) en 119 px daarbuiten (JPEG-ruis). Twee karmijnrode voeten met klauwen en donkere omlijning, los van de staart; links van opzij (grijpend), rechts van voren: niet twee keer dezelfde.
