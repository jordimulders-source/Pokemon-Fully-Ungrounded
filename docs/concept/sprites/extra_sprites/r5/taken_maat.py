#!/usr/bin/env python3
"""Vier taken voor de Gemini-balie met de maat concreet beschreven: per deel vergeleken met het poppetje uit bijlage B. Schrijft r5/taak_<id>.json."""
import json
GR="GRAPHICS: Pixel art in the style of a Game Boy Advance Pokémon game. At most 15 flat colors, taken from A. Every pixel is a clear square on one grid. No gradients, no anti-aliasing. Plain white background, no shadow, no text. Do not draw the kid, the red box or Snorlax."
KLEIN="""This is a TINY sprite that walks around on the map of the game, not a battle picture.

HOW SMALL: look at B. The kid is the player of the game: 14 pixels wide and 19 pixels tall. The blue Pokémon is a real sprite from the same game. The red box is the space for my Pokémon, in exactly the same pixel size as the kid. Count in the pixels of the kid:
%s

WHAT SMALL MEANS: look at how the kid and the blue Pokémon are drawn. An eye is 1 or 2 pixels. An arm is 3 pixels wide. There are no separate feathers, hairs or folds, only patches of 2 or 3 shades. So do NOT copy A and shrink it: draw it new with few, big pixels, and keep only what makes it recognizable: %s.
Show the result enlarged, with every pixel as a big clear square, just as coarse as the kid in B. If your pixels are finer than those of the kid, the drawing is too big."""
T={}
T['sc-hexpress-trein-r3']=dict(naam="Hexpress, trein ronde 3 (één groot beeld)",at=1798709000000,asset='44b3c50aa380bed096a817838488241d',waarom="Ronde 2 was mooi maar te klein. Nu staat er concreet bij hoe groot hij is: acht poppetjes lang, wielen zo hoog als jij. Eén beeld; de beweging maakt Claude.",prompt="""The image shows A: my own Pokémon, a ghost train locomotive made of rusty scrap metal, driven by a green ghost. Left its design, right a side view that I already have. That side view is good, but it is much too small. B shows the size it must get.

Draw the side view of A again as ONE single BIG locomotive. One picture, not a sheet, not several frames. It fills a wide landscape image.

HOW BIG: this is a real train that people ride in. Look at B. The kid is the player of the game: 14 pixels wide and 19 pixels tall. The red box is the space for the locomotive, 128 pixels wide and 80 pixels tall, in exactly the same pixel size as the kid. Compared to the kid:
- The locomotive is as long as nine kids standing side by side.
- The top of the chimney is three kids high. The smoke rises to four kids high.
- Each wheel is as tall as the kid: about 20 pixels across.
- The round metal head is two kids high: about 38 pixels. The kid could stand inside the grinning mouth up to its waist: the mouth is about 26 pixels wide and 12 pixels tall. The glowing eye is as big as the head of the kid: about 9 pixels.
- A rivet is 1 or 2 pixels. A metal plate is about as big as the whole kid.

WHAT BIG MEANS: do not enlarge the old drawing with bigger pixels. The pixels stay as small as those of the kid, there are just many more of them, so each part gets more detail: more rivets, dents, torn edges and rust stains. Do not add new parts.

THE SAME AS IN A: seen exactly from the side, facing left; the head with the glowing eye and the wide jagged green grin; the bumper of broken metal at the front; the short chimney with green ghost smoke blowing to the right; the patched plates of rust orange, dark red-brown and grey; the glowing green cracks between the plates; the back that dissolves into green ghost fire; the dark iron coupling hook at the back.

THE WHEELS: three wheels of green ghost fire, a light ring around a dark green center, each with a short flame trail to the right. The bottoms stand on one straight horizontal line.

AVOID: more than one locomotive, a sprite sheet, a wagon, rails, a ground, a three-quarter view, a clean new train.

"""+GR.replace(', the red box or Snorlax',' or the red box'))
T['sc-skinguin-skiet-r2']=dict(naam="Skinguin, skiet ronde 2 (klein)",at=1798709100000,asset='ed1b4ff411428ab3741e027d25007ba2',waarom="Ronde 1 was bijna de front, en drie keer zo hoog als de speler. Nu staat er concreet bij hoe klein hij is. Eén beeld; de beweging maakt Claude.",prompt="The image shows A: my own Pokémon, a red bird with a white face that skis on its own long yellow feet. B shows the size it must get.\n\nDraw ONE small sprite of A, seen exactly from the side, facing left, skiing downhill.\n\n"+KLEIN%("""- The whole bird is 28 pixels wide and 22 pixels tall: only 3 pixels taller than the kid.
- The head with the red hood is about 9 pixels wide, a little smaller than the head of the kid. The eye is 1 dark pixel. The beak is 3 pixels long.
- The body is about 12 pixels long. The wing is one dark red shape of 8 by 4 pixels.
- Each yellow foot is a ski of 16 pixels long and 2 pixels thick, longer than the kid is wide. The legs are 2 pixels thick.""","the red hood with the white tip, the white face, the white belly, the red wing and the two long yellow ski feet")+"""

THE POSE IS DIFFERENT FROM A: a skier in a tuck. The knees are bent deep, the belly almost touches the feet, the body lies forward, the head is low and forward, the wings are pressed flat along the back. Both feet are flat, straight and parallel to each other, pointing left.

AVOID: standing upright with straight legs as in A, more than one bird, ski poles, a separate hat, snow, a slope.

"""+GR)
T['sc-batango-hangt-r2']=dict(naam="Batango, hangt ronde 2 (klein)",at=1798709200000,asset='a882bf07eeb5c1db77b113b63b076a3b',waarom="Ronde 1 was mooi, maar ruim drie keer zo hoog als de speler. Nu staat er concreet bij hoe klein hij is.",prompt="The image shows A: my own Pokémon, a bat that hangs upside down, wrapped in its wings. B shows the size it must get.\n\nDraw TWO small sprites of A side by side, straight front view, hanging upside down by its feet. Left: asleep, eyes closed. Right: exactly the same, but the eyes are open.\n\n"+KLEIN%("""- The whole bat is 14 pixels wide and 27 pixels tall: as wide as the kid, and only 8 pixels taller.
- From top to bottom: the feet are 3 pixels tall, the wrapped wings 12 pixels, the white and grey face 6 pixels, the two ears that point down 6 pixels.
- The face is about 9 pixels wide, a little smaller than the head of the kid. A closed eye is a line of 2 dark pixels. An open eye is 2 by 2 pixels: dark with 1 white pixel.
- The yellow edge of the wing is a line of 1 pixel.""","the dark wings with the thin yellow edge, crossed over the chest, the white face with the grey mask, the small yellow nose and the two long dark ears that point down")+"""

AVOID: a branch, spread wings, standing upright, Zubat, Noibat.

"""+GR)
T['sc-bibuilder-bouwt-r2']=dict(naam="Bibuilder, bouwt ronde 2 (klein)",at=1798709300000,asset='d28cfe95d6fb021d9c73ff797ff123ea',waarom="Ronde 1 was leuk, maar te groot, en hij had twee potloden. Nu staat er concreet bij hoe klein hij is. Eén beeld; de beweging maakt Claude.",prompt="The image shows A: my own Pokémon, a beaver builder with a big pencil made of a gnawed log and a striped orange and white tail. B shows the size it must get.\n\nDraw ONE small sprite of A, seen from the side, facing left: it stands behind a wooden plank on two trestles, bends forward and draws a line on the plank with its pencil.\n\n"+KLEIN%("""- Everything together, beaver, plank and trestles, is 46 pixels wide and 30 pixels tall.
- The beaver is about 24 pixels wide with its tail, and 28 pixels tall: one and a half kids high.
- Its head is about 12 pixels wide, as big as the head of the kid. The eye is 2 by 2 pixels: white with 1 dark pixel. The two front teeth together are 2 by 2 pixels.
- The pencil is 11 pixels long and 3 pixels thick. The tail is 7 pixels wide and 10 pixels tall, with two white stripes of 2 pixels.
- The plank is 44 pixels long and 3 pixels thick, and lies at the height of the kid's chest: 10 pixels above the ground. The trestles are simple legs of 1 or 2 pixels thick.""","the brown fur, the brow ridge of fur that looks like a helmet, the dark muzzle with the two white teeth, the cream belly, the one big pencil and the striped tail")+"""

ONLY ONE PENCIL: it holds the pencil in both hands with the point on the plank. There is nothing behind its head or on its shoulder.

AVOID: a second pencil, a dark lump behind the head, a separate helmet, clothing, a hammer, a human, a flat tail.

"""+GR)
for k,t in T.items():
    json.dump(dict(naam=t['naam'],groep='Scènes',sj='eigen',waarom=t['waarom'],prompt=t['prompt'],bij=['a:'+t['asset']],results=[],at=t['at']),open(f'r5/taak_{k}.json','w'),ensure_ascii=False,indent=1); print(k,len(t['prompt']))
