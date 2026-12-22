"""Effectsprites voor Bicycle Kick (signature Hitmonlee (regional)): vlammen in de kleuren van zijn gloeiende glas.
Draaien vanuit de repo. 16x16, 4 frames: vol, kleiner, sintel, glasdruppel."""
import math
from PIL import Image
D = 'graphics/battle_anims/sprites/'
# 0 doorzichtig, 1-7 van donkerrood naar wit
PAL = [(90, 130, 90), (96, 32, 24), (160, 48, 40), (216, 72, 48), (248, 144, 80), (248, 184, 104), (248, 224, 144),
       (255, 255, 255)] + [(0, 0, 0)] * 8
im = Image.new('P', (16, 64), 0); im.putpalette([c for p in PAL for c in p]); p = im.load()
for f, (maat, cy) in enumerate(((6.4, 9), (4.6, 9), (2.6, 8), (3.2, 8))):
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - cy
            if f < 2 and dy < 0:  # vlam: spitse, licht gebogen tong naar boven
                dx += math.sin(dy * .55) * 1.4; dx *= 1 + -dy * .16; dy *= .8
            r = math.hypot(dx, dy) / maat
            if r > 1: continue
            if f == 3: v = 1 if r > .8 else 7 if math.hypot(dx + 1, dy + 1) < 1 else 5 if dx + dy < 0 else 3
            else: v = 2 if r > .86 else 3 if r > .7 else 4 if r > .52 else 5 if r > .38 else 6 if r > .2 else 7
            p[x, f * 16 + y] = v
im.save(D + 'fu_bicycle_flame.png')
