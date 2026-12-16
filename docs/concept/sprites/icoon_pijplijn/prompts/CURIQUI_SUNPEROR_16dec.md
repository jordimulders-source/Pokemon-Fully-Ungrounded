# Curiqui en Sunperor: nieuwe kijkhoekmodellen (16 dec, proef §7 op 2 soorten)
Waarom: met de vastgelegde modellen (`nachtaap_fase3/icoon/gemini/h_r2b.png`, `koningstiran/icoon/gemini/h_r3a.png`) geen definitie in het icoon.
- Sunperor: figuur 62 natieve px hoog → icoon 24 = factor 2,6 (geen hele factor): binnenlijnen 0,017 (in-game 0,16), oog en lijfschaduw één brontint.
- Curiqui: ook exact 2× (o_naar_icoon `k: 2`, k5; half_icoon via maak_varianten, m1) geeft een verwassen kop: masker en ogen zijn in het model dunne lijnen van 1–2 px.
Twee toevoegingen aan de prompts die de modellen gaven (h_r2b, h_r3a), verder letterlijk gelijk: (1) de figuur op 2× de icoonmaat, zodat het icoon een exacte 2×2-reductie is (`half_icoon.py` via `maak_varianten.py`, zoals de goedgekeurde iconen); (2) het gezicht uit grote vlakken met maat in pixels (les Pachamama, ICOON_WERKWIJZE §7). Geen "icon"/"chibi"/verhoudingswoorden (§0 nr. 13).
Bijlage: alleen `front_8x.png` uit de map `<soort>/icoon/gemini/`. Resultaten: `h_r5a.png` (Curiqui) en `h_r5a.png` (Sunperor), tweede poging `h_r5b.png`.

## Curiqui (bijlage `nachtaap_fase3/icoon/gemini/front_8x.png`)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the white crescent moon on it; we see its whole back from neck to tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; its body lies flat and level behind its head, so it is wider than tall, and its spiral tail curls up at the far right end, just above its back; its arms and legs look shorter in perspective. One pose change: the leg that points straight up in my image is now bent at the knee and pulled in close to its body. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the spiral tail, the open hand with the light blue glow under its head, palm towards the viewer, and the pink muzzle, which stays visible. It floats in the air; it does not curl up into a ball. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

The face is made of large, simple areas: each eye is a solid light blue patch of at least 3 by 3 pixels inside the dark mask, and the pink muzzle is a solid patch of at least 6 by 4 pixels.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. The whole creature is about 54 pixels wide. Plain white background, no ground, no shadow, no effects, no text.
```

## Sunperor (bijlage `koningstiran/icoon/gemini/front_8x.png`)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs are hidden under its belly, so only its feet show. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

The face is made of large, simple areas: the orange-red mask is a solid band at least 5 pixels tall, the eye is a dark patch of at least 3 by 3 pixels with one white shine pixel, and the beak is a solid pale grey shape of at least 4 by 4 pixels. The outline and the eye are darker than any brown on its body.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. The whole creature, crown included, is about 48 pixels tall. Plain white background, no ground, no shadow, no effects, no text.
```

## Daarna (Claude)
Model keuren (§6) → Jordi's akkoord op het model → natief raster → `half_icoon.py` via `maak_varianten.py` met gezichtstabel (§3) → keurder-agent → één vel.
