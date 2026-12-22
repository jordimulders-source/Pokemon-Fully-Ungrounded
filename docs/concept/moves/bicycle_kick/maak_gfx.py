"""Effectsprites voor Bicycle Kick (signature Hitmonlee (regional)): vlammen in de kleuren van zijn gloeiende glas.
Draaien vanuit de repo. 16x16, 4 frames: vol, kleiner, sintel, glasdruppel.
Het schoppende been (32x32) is letterlijk uit zijn frontsprite geknipt; alles gebruikt het palet van die frontsprite."""
import math
from PIL import Image
D = 'graphics/battle_anims/sprites/'
FRONT = Image.open('graphics/pokemon/hitmonlee_regional/anim_front.png')
PAL = FRONT.getpalette()[:48]
NAAR = [0, 2, 3, 4, 6, 7, 8, 10]  # vlamkleur 1-7 (donkerrood naar wit) -> index in het frontpalet
im = Image.new('P', (16, 64), 0); im.putpalette(PAL); p = im.load()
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
            p[x, f * 16 + y] = NAAR[v]
im.save(D + 'fu_bicycle_flame.png')

# been: kolom 24-55, rij 0-31 van de frontsprite; vanaf rij 20 alleen rechts van kolom 36 (links daarvan zit het lijf)
been = Image.new('P', (32, 32), 0); been.putpalette(PAL); b, q = been.load(), FRONT.load()
for y in range(32):
    for x in range(24, 56):
        if y < 20 or x >= 37: b[x - 24, y] = q[x, y]
been.save(D + 'fu_bicycle_leg.png')
