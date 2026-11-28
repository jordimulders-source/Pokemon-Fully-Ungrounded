# Test O, Coathief (slank, nog geen overworld): Gemini-prompt driekwartframe in overworldstijl (28 nov)
Plan: `icoon_pijplijn/PLAN.md` fase 1, stap 3. Nieuw Gemini-gesprek, één bijlage: `front_8x.png` (deze map). Resultaat opslaan als `gemini_r1.png` in deze map.
Kenmerken uit `coathief/SPEC.md` (Besloten); maat = icoonhoogte (front 62 px → 24 px).

> The image shows the battle sprite of my own Pokémon, a South American coati (Nasua nasua). Draw it as a Pokémon HeartGold/SoulSilver walking (overworld) sprite, but in a three-quarter view facing left: its left side is closer to the viewer, the far side turns away, and we still see its face. It may be seen slightly from above. One figure in a 32×32 pixel square.
>
> Body plan (keep it): a FOUR-LEGGED coati with a long body, standing on all fours, NOT upright on two legs. Long snout with a black nose. The head is black like a balaclava, with a light ring around the small dark eye. Warm reddish-brown body, dark lower legs, two long light claws on each front paw. Long tail with light and dark rings. Copy the colors from the image.
>
> AVOID: a bag or any other object, standing on two legs, big shiny anime eyes, any effects.
>
> Chibi proportions like HGSS walking sprites: head a bit larger, body compact, about 24 pixels tall. Black outline, flat colors with one shade (light from the upper left). Show it enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.

## Uitkomsten
- r1 (`gemini_r1.png`, 28 nov): profiel (zijaanzicht), geen driekwart en niet chibi (kop klein t.o.v. het lijf). Afgekeurd volgens §0 nr. 3/19; r2 = één wijziging: de pose concreet als driekwart beschreven + kop zo groot als het lijf.

## Prompt r2 (één wijziging: driekwart concreet beschreven, kop zo groot als het lijf)
Nieuw Gemini-gesprek, zelfde bijlage `front_8x.png`; resultaat `gemini_r2.png`.

```
The image shows the battle sprite of my own Pokémon, a South American coati (Nasua nasua). Draw it as a Pokémon HeartGold/SoulSilver walking (overworld) sprite, NOT a side view and NOT a profile. Three-quarter view: the creature walks diagonally toward the viewer and to the left. Its head and chest are closest to the viewer, we see the face from the front-left with BOTH eyes visible (the far eye a bit smaller), the body goes back diagonally behind the head and the hips and tail are further away. It may be seen slightly from above. One figure in a 32×32 pixel square.

Body plan (keep it): a FOUR-LEGGED coati with a long body, standing on all fours, NOT upright on two legs. Long snout with a black nose. The head is black like a balaclava, with a light ring around the small dark eye. Warm reddish-brown body, dark lower legs, two long light claws on each front paw. Long tail with light and dark rings. Copy the colors from the image.

AVOID: a bag or any other object, standing on two legs, big shiny anime eyes, any effects.

Chibi proportions like HGSS walking sprites: the head is about as big as the whole body, body short and compact, about 24 pixels tall. Black outline, flat colors with one shade (light from the upper left). Show it enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.
```
