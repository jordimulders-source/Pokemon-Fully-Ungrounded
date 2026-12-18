# Datol Berry (dadel, Cosmic-resistberry): Gemini-prompts (6 dec)

Jordi: "we maken een sprite zoals andere pokemon berries, dus maak daarvoor een prompt". Twee graphics nodig:
- berryplaatje 48×48 (`graphics/berries/`, berry tag/Pokédex-achtig), 
- item-icoon 24×24 (`graphics/items/icons/`).
Bijlage voor Gemini: `referentie_berries.png` (Roseli, Chesto, Babiri, Custap, Starf, Kasib; 4× vergroot).

## Prompt 1: berryplaatje 48×48
```
Create a single berry sprite in the exact style of the official Pokémon berry artwork from the Game Boy Advance games (Ruby/Sapphire/Emerald berry tag pictures). The attached image shows six existing berries in that style (Roseli, Chesto, Babiri, Custap, Starf and Kasib Berry); match their pixel art style, outline, shading and level of detail.

THE BERRY: the Datol Berry, based on a date (the fruit of the date palm). One single date: an elongated oval fruit, about twice as long as it is wide, lying slightly diagonally (top end toward the upper right, like the attached berries). Smooth, glossy skin in deep reddish-brown, with a few soft wrinkles running along its length. At the top end a small pale, dry cap where the stem was attached.

STYLE: 48x48 pixels, pixel art, at most 15 colors plus a plain white background. Soft colored outline (darker shade of the fruit's own color, not black), light coming from the upper left with a small white shine spot, 3-4 shades per color like the examples. The berry fills most of the 48x48 square with a small margin.

DO NOT: no leaves, no branch, no second fruit, no face, no stars or sparkles, no glow, no shadow under the berry, no background, no text.
```

## Prompt 2: item-icoon 24×24 (na prompt 1, in hetzelfde gesprek)
```
Now make the bag item icon of this same Datol Berry: 24x24 pixels, same pose, colors and shine as the 48x48 version, simplified for the small size, with the same colored outline. At most 15 colors plus a plain white background. Nothing else in the image.
```
