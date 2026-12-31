#!/usr/bin/env python3
"""Taak werkplaats ronde 3. python3 r10/taak_r3.py <id ruimte> <id plekken> <id acht> <id beelden>"""
import sys,json,time
P='''Image 1 is an empty workshop where carnival floats are built. Image 2 is the same room with eight numbered boxes. Image 3 shows eight Pokémon with the same numbers. Image 4 shows how the statues must look: big figures of paper and wood that stand on wooden stands. Use image 4 only for that; do not draw its Ledyba.

Draw image 1 again and put the eight Pokémon in it as big statues, each one in the box with its own number.

THE ROOM: keep it exactly as in image 1: the closed doors, the beams, the floor, the two yellow platforms, the benches, the colors, the camera. Change nothing about it.

THE STATUES, each exactly once, as big as its box:
1. Ledinaut stands upright on a wooden stand, both feet on it. The biggest statue, finished.
2. Caterpie sits on a low stand. The front is painted green, the back is still white paper.
3. Yanma hangs on two ropes from the roof beam.
4. Combee hangs on two ropes from the roof beam.
5. Whirlipede stands on the floor like a big wheel, between two wooden blocks.
6. Kricketot stands on the shelf.
7. Paras sits on a wooden crate on the floor.
8. Snom sits on a small shelf on the wall.
They are heavy things that somebody built, not living Pokémon: they rest on wood or hang on ropes, and they are lit like the rest of the room. Do not copy the poses of image 3; use it only for the shapes and the colors.
Add a few paint pots and rolls of colored paper next to the statues.

KEEP EMPTY: the middle of the doors, the floor in the middle and both platforms.

PIXELS: the same big square pixels as image 1. The whole picture is 240 pixels wide and 112 pixels tall. If a detail is smaller than one pixel, leave it out.

AVOID: a missing statue, a second copy of a statue, a floating or jumping statue, other Pokémon, people, the red boxes or the numbers of image 2, text, open doors, small pixels.

GRAPHICS: pixel art like the battle backgrounds of a Game Boy Advance Pokémon game. Flat colors, dark outlines, no gradients, no dithering. Fill the whole picture, no border.'''
json.dump(dict(naam='Bug-gym, de werkplaats ronde 3 (acht beelden)',groep='Modellen',sj='eigen',stand='voorstel',prompt=P,bij=['a:'+x for x in sys.argv[1:]],results=[],at=int(time.time()*1000),
waarom='Je vroeg of de prompt van ronde 2 klopte: nee. Mijn indeling paste niet op de ruimte (deuren maar half), de Pokémon mochten te klein en werden geplakte sprites, en Kricketot ontbreekt. Nu is de lege ruimte al klaar en hoeven alleen de beelden erin. Yanma hangt er als achtste bij.'),open('r10/taak_md-bug-zaal-r3.json','w'),ensure_ascii=False,indent=1)
