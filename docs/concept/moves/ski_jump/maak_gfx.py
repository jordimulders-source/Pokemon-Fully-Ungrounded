#!/usr/bin/env python3
"""Sprites voor de animatie van Ski Jump (signature Skinguin): de schans van sneeuw en ijs (128x64, twee frames van
64x64 onder elkaar, rijdt naar rechts af) en de sneeuwdeeltjes (3 frames van 8x8).
Gebruik (vanuit de repo): python3 docs/concept/moves/ski_jump/maak_gfx.py
Het profiel is hetzelfde als FuSki_RampY in src/battle_anim_fu_ski_jump.c."""
import sys
from PIL import Image
uit = sys.argv[1] if len(sys.argv) > 1 else 'graphics/battle_anims/sprites'
PAL = [(255, 0, 255), (32, 48, 96), (64, 96, 160), (104, 152, 208), (152, 200, 240), (200, 232, 248), (248, 248, 248)]
def nieuw(w, h):
    im = Image.new('P', (w, h), 0)
    im.putpalette([c for k in PAL for c in k] + [0] * (768 - 3 * len(PAL)))
    return im
def ry(x):
    return 4 + 46 - 46 * (100 - x) ** 2 // 10000 if x <= 100 else 50 - 9 * (x - 100) ** 2 // 729
schans = nieuw(128, 64)
IJS = {9: 5, 21: 8, 34: 4, 47: 7, 59: 5, 72: 8, 84: 4, 97: 7, 110: 5}  # ijspegels: midden -> lengte
for x in range(128):
    y = ry(x)
    dik = 8 if x < 124 else 8 - (x - 123)
    kl = [6, 6, 6, 5, 5, 4, 3, 2]
    for i in range(dik):
        schans.putpixel((x, min(63, y + i)), kl[i])
    if y + dik < 64: schans.putpixel((x, y + dik), 1)
    if x % 7 == 3: schans.putpixel((x, y + 3), 6); schans.putpixel((x, y + 4), 5)
    for m, l in IJS.items():
        d = abs(x - m)
        if d <= 2:
            n = [l, l * 2 // 3, l // 4][d]
            for i in range(n):
                if y + dik + i < 63: schans.putpixel((x, y + dik + i), 5 if x < m else (4 if d == 0 else 3))
            if y + dik + n < 64: schans.putpixel((x, y + dik + n), 1)
for x in (126, 127):  # afgeronde lip
    schans.putpixel((x, ry(x)), 5)
blad = nieuw(64, 128)
for k in range(2): blad.paste(schans.crop((64 * k, 0, 64 * k + 64, 64)), (0, 64 * k))
blad.save(f'{uit}/fu_ski_ramp.png', bits=4)
V = ["...66...", ".566665.", ".666666.", "66666665", "66666654", ".6666554", ".5665543", "...443..",
     "........", "...6....", "..666...", ".666665.", "..66554.", "...554..", "........", "........",
     "........", "........", "........", "...66...", "...65...", "........", "........", "........"]
sn = nieuw(8, 24)
for y, r in enumerate(V):
    for x, c in enumerate(r):
        if c != '.': sn.putpixel((x, y), int(c))
sn.save(f'{uit}/fu_ski_snow.png', bits=4)
if __name__ == '__main__' and len(sys.argv) > 2:
    schans.convert('RGB').resize((768, 384), 0).save(sys.argv[2])
