"""Effectsprites voor Double Barrel (granaat, mondingsvuur, rook). Draaien vanuit de repo."""
import math
from PIL import Image
D = 'graphics/battle_anims/sprites/'
# 0 doorzichtig, 1 contour, 2-4 staal, 5 wit, 6-8 vuur (oranje -> geel), 9-11 rook (donker -> licht)
PAL = [(90, 130, 90), (40, 40, 64), (88, 88, 112), (136, 144, 168), (200, 208, 224), (255, 255, 255),
       (208, 72, 24), (248, 152, 40), (255, 232, 128), (72, 64, 72), (120, 112, 120), (176, 168, 176)] + [(0, 0, 0)] * 4

def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([c for p in PAL for c in p]); return im

# granaat 32x32, punt naar rechtsboven (22 graden), koperen band achteraan
im = nieuw(32, 32); p = im.load(); a = math.radians(22)
def deel(x, y):
    u = (x - 15.5) * math.cos(a) - (y - 15.5) * math.sin(a)   # langs de baan
    v = (x - 15.5) * math.sin(a) + (y - 15.5) * math.cos(a)   # dwars, + = onder
    if not -9 <= u <= 11: return None
    h = 5.2 if u < 2 else 5.2 * math.sqrt(max(0, 1 - ((u - 2) / 9) ** 2))
    return (u, v, h) if abs(v) <= h else None
for x in range(32):
    for y in range(32):
        q = deel(x, y)
        if q is None: continue
        u, v, h = q
        if any(deel(x + i, y + j) is None for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): p[x, y] = 1
        elif -6.5 <= u <= -4: p[x, y] = 8 if v < -1.5 else 7 if v < 2 else 6
        else: p[x, y] = 5 if -3.4 < v < -1.8 and u < 6 else 4 if v < 0 else 3 if v < 2.6 else 2
im.save(D + 'fu_barrel_shell.png')

# mondingsvuur 32x32, 3 frames onder elkaar: stervormige vlam die uitdooft
im = nieuw(32, 96); p = im.load()
for f, (r, kern) in enumerate(((9, .75), (15, .55), (13, .0))):
    for x in range(32):
        for y in range(32):
            dx, dy = x - 15.5, y - 15.5; d = math.hypot(dx, dy); w = math.atan2(dy, dx)
            rand = r * (0.62 + 0.38 * abs(math.cos(w * 4 + f * .5)) ** 1.5)
            if d > rand: continue
            k = d / rand
            if f == 2:
                if k > .5: p[x, y + 64] = 6 if k > .8 else 7
            else: p[x, y + 32 * f] = 5 if k < kern * .6 else 8 if k < kern else 7 if k < .85 else 6
im.save(D + 'fu_barrel_flash.png')

# rook 16x16, 4 frames: dikke pluim die oplost
im = nieuw(16, 64); p = im.load()
for f, bol in enumerate((((7, 8, 5), (10, 7, 4)), ((6, 9, 5), (10, 7, 5), (8, 5, 4)),
                         ((5, 9, 4), (11, 8, 4), (8, 4, 3)), ((4, 9, 2), (11, 9, 2), (9, 4, 2)))):
    for x in range(16):
        for y in range(16):
            raak = [(x + .5 - a) ** 2 + (y + .5 - b) ** 2 <= r * r for a, b, r in bol]
            licht = any((x + 2 - a) ** 2 + (y + 2 - b) ** 2 <= (r - 1.5) ** 2 for a, b, r in bol)
            laag = all(y + .5 > b + r * .35 for a, b, r in bol if (x + .5 - a) ** 2 + (y + .5 - b) ** 2 <= r * r)
            if any(raak): p[x, y + 16 * f] = 11 if licht else 9 if laag else 10
im.save(D + 'fu_barrel_smoke.png')
