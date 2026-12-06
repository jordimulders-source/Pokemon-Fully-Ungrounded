# Datol Berry: Gemini-prompt voor de berryboom (6 dec)

Jordi: "maak ook een prompt voor de berryboom".
Formaat in de game: `graphics/object_events/pics/berry_trees/<naam>.png`, 96×32, **zes frames van 16×32** naast elkaar:
1–2 = groeiende plant (twee wiegstanden), 3–4 = bloeiend, 5–6 = met vruchten. Kiemplant (`sprout.png`) en hoopje aarde (`dirt_pile.png`) zijn gedeeld, die hoeven niet.
Bijlage voor Gemini: `referentie_bomen.png` (van boven naar beneden Roseli, Cheri, Wepear, Pamtre, Custap; 5× vergroot).

**Eigen keuze van Claude (niet van Jordi):** de plant is een klein dadelpalmpje (waaier van veerbladeren op een korte geschubde stam), bloemen in crème trosjes, vruchten = hangende tros dadels in de kleuren van de goedgekeurde Datol (roodbruin, lijn #3a1c17, glans #ead8b6). Zeg het als dat anders moet.

## Prompt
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
