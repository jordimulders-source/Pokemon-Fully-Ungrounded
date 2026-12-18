# Datol Berry: Gemini-prompt voor de berryboom (6 dec)

Jordi: "maak ook een prompt voor de berryboom".
Formaat in de game: `graphics/object_events/pics/berry_trees/<naam>.png`, 96×32, **zes frames van 16×32** naast elkaar:
1–2 = groeiende plant (twee wiegstanden), 3–4 = bloeiend, 5–6 = met vruchten. Kiemplant (`sprout.png`) en hoopje aarde (`dirt_pile.png`) zijn gedeeld, die hoeven niet.
Bijlage voor Gemini: `referentie_bomen.png` (van boven naar beneden Roseli, Cheri, Wepear, Pamtre, Custap; 5× vergroot).

**Eigen keuze van Claude (niet van Jordi):** de plant is een klein dadelpalmpje (waaier van veerbladeren op een korte geschubde stam), bloemen in crème trosjes, vruchten = hangende tros dadels in de kleuren van de goedgekeurde Datol (roodbruin, lijn #3a1c17, glans #ead8b6). Zeg het als dat anders moet.

## Prompt v2 (zonder bijlagen)
Jordi, 6 dec: "gemini doet niks met bijlagen". Daarom beschrijft de prompt nu alles in woorden; de oude versie met bijlagen staat hieronder als naslag.
```
Pixel art sprite sheet of a tiny berry tree, in the style of the berry trees in Pokémon Ruby, Sapphire and Emerald on the Game Boy Advance. Plain flat white background.

FORMAT: one wide horizontal strip with an aspect ratio of exactly 3:1, representing 96x32 game pixels: six frames of 16x32 pixels side by side, evenly spaced, each with the plant standing at the bottom center. Every game pixel is a clearly visible square block, all blocks the same size, aligned to one grid. No anti-aliasing, no gradients, no blur.
- frames 1 and 2: the grown plant without flowers or fruit; frame 2 is the same plant leaning slightly to the other side (a small sway animation).
- frames 3 and 4: the same plant in bloom; frame 4 leans slightly.
- frames 5 and 6: the same plant carrying its fruit; frame 6 leans slightly.

THE PLANT: a tiny date palm, about 14 pixels wide and 28 pixels tall per frame. A thin, short, slightly scaly brown trunk (2-3 pixels wide) with a fan of 4-5 arching feather-like palm leaves on top in bright leaf green with darker green shading. In bloom: 2-3 small creamy-white flower clusters hanging just under the leaves. With fruit: a small hanging cluster of 2-3 dates just under the leaves, each date an elongated oval of about 3x5 pixels in deep reddish-brown (#93342c with darker #5a2421), a 1-pixel pale shine (#ead8b6) and a tiny pale cap at the top.

STYLE: simple, chunky Game Boy Advance overworld sprite, at most 15 colors. Every shape has a 1-pixel dark outline in a darker shade of its own color (dark green around the leaves, very dark brown #3a1c17 around trunk and dates), never pure black. Light from the upper left, 2-3 shades per color.

DO NOT: no ground, no soil, no pot, no shadow, no face, no stars or sparkles, no glow, no text, no frame borders, no extra plants, nothing else in the image.
```

## Prompt v1 (met bijlagen, werkt niet: Gemini negeert bijlagen)
```
Create a berry tree sprite sheet in the exact style of the berry trees in Pokémon Ruby/Sapphire/Emerald (Game Boy Advance). The attached image shows five existing berry tree sheets in that style (from top to bottom: Roseli, Cheri, Wepear, Pamtre and Custap Berry trees); match their pixel art style, outline, shading, size and level of detail exactly.

FORMAT: one horizontal strip of 96x32 pixels made of six frames of 16x32 pixels each, side by side, the plant standing at the bottom center of every frame, like the attached sheets:
- frames 1 and 2: the grown plant without flowers or fruit; frame 2 is the same plant swaying slightly to the other side.
- frames 3 and 4: the same plant in bloom, with a few small flowers; frame 4 sways slightly.
- frames 5 and 6: the same plant carrying its berries; frame 6 sways slightly.

THE PLANT: the Datol Berry tree, a tiny date palm: a short, scaly brown trunk with a fan of 4-5 arching green feather-like palm leaves on top. The flowers are small creamy-white clusters hanging under the leaves. The berries are a small hanging cluster of 2-3 dates under the leaves: elongated oval fruits in deep reddish-brown with a tiny pale shine spot and a pale dry cap at the top, the same colors as the attached Datol Berry.

STYLE: pixel art, at most 15 colors plus one plain flat background color, dark colored outline like the examples, light from the upper left, the plant fills the 16x32 frame height like the examples.

DO NOT: no ground, no soil, no shadow, no face, no stars or sparkles, no glow, no text, no frame borders, no gaps or extra margin outside the 96x32 strip.
```
Bijlagen: `referentie_bomen.png` en `sprite_r1.png` (de goedgekeurde Datol).

## Resultaat v2 + prompt v3: jongere plant voor fase 1 (6 dec)
Gemini v2 gaf zes keer dezelfde volgroeide palm (kaal, bloeiend, met dadels). Jordi koos B: frames 3–6 (bloei, vruchten) uit v2 houden, voor frames 1–2 een kleinere, jongere plant.
```
Pixel art of a young date palm, in the style of the berry trees in Pokémon Ruby, Sapphire and Emerald on the Game Boy Advance. Plain flat white background.

FORMAT: two frames side by side in one image with an aspect ratio of exactly 1:1, representing 32x32 game pixels: two frames of 16x32 pixels each, with the plant standing at the bottom center of each frame. Frame 2 is the same plant leaning slightly to the other side (a small sway animation). Every game pixel is a clearly visible square block, all blocks the same size, aligned to one grid. No anti-aliasing, no gradients, no blur.

THE PLANT: a young date palm, clearly not yet fully grown: about 10 pixels wide and 18 pixels tall, standing at the bottom of the 32-pixel-tall frame with empty space above it. A very short, thin brown trunk (2 pixels wide, only a few pixels tall) with 3 small arching feather-like palm leaves on top, in bright leaf green with darker green shading. No flowers, no fruit.

STYLE: simple, chunky Game Boy Advance overworld sprite, at most 10 colors. Every shape has a 1-pixel dark outline in a darker shade of its own color (dark green around the leaves, very dark brown #3a1c17 around the trunk), never pure black. Light from the upper left, 2-3 shades per color.

DO NOT: no ground, no soil, no pot, no shadow, no face, no sparkles, no glow, no text, no frame borders, no extra plants, nothing else in the image.
```

## In de game (8 dec, r1)
Jordi: "Ik vind deze plant ook niet super belangrijk, zolang het maar bruikbaar is". Frames 1–2 = de jonge palmen uit `boom_jong_gemini_b.png`, frames 3–6 = `boom_gemini_v2.jpg` (bloei, dadels), verkleind met `maak_boom.py` naar 16 breed (volgroeid 16×20, jong ±12×13) in het gedeelde boompalet (alle Gen 3-bomen delen één palet); bloemen omgekleurd naar wit/grijs zoals de Gen 3-bomen. Resultaat `boom_r1.png`, vergelijking met Roseli/Cheri in `boom_r1_vergroot.png`. Jordi's derde Gemini-beeld (`boom_gemini_v3_teal.jpg`, conische stam, gedempt groen, geen jonge fase) niet gebruikt.
