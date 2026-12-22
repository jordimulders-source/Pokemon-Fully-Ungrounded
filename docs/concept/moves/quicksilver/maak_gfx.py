"""Effectsprites voor Quicksilver (kwikvuist en kwikdruppels). Draaien vanuit de repo.
De vuist is de vuist van de game zelf (hands_and_feet.png, frame 0), overgezet naar vloeibaar metaal."""
import math
from PIL import Image
D = 'graphics/battle_anims/sprites/'
# 0 doorzichtig, 1 contour, 2-6 kwik van donker naar licht, 7 wit
PAL = [(90, 130, 90), (24, 28, 48), (64, 72, 104), (104, 116, 152), (152, 164, 192), (200, 208, 224), (232, 240, 248),
       (255, 255, 255)] + [(0, 0, 0)] * 8

def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([c for p in PAL for c in p]); return im

# vuist 32x32: vorm en vingerlijnen van het origineel, elke vinger een spiegelende bolling
bron = Image.open(D + 'hands_and_feet.png').crop((0, 0, 32, 32)); b = bron.load()
im = nieuw(32, 32); p = im.load()
kolom = lambda x, y: 0 <= x < 32 and 0 <= y < 32 and b[x, y] != 0
for y in range(32):
    for x in range(32):
        if not b[x, y]: continue
        rand = not all(kolom(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        if rand: p[x, y] = 1; continue
        if b[x, y] == 4: p[x, y] = 2; continue
        l = 0  # afstand tot de vingerlijn links: licht zit links op elke bolling
        while b[x - l - 1, y] == 2: l += 1
        toon = {0: 5, 1: 6, 2: 4}.get(l, 3 if l < 6 else 4)
        if y > 19: toon = max(3, toon - 1)
        if y < 13 and l == 1: toon = 7
        p[x, y] = toon
im.save(D + 'fu_quicksilver_fist.png')

# druppels 16x16: groot rond, uitgerekt (vliegt), klein rond, plasje
im = nieuw(16, 64); p = im.load()
for f, (rx, ry, cy) in enumerate(((5.4, 5.4, 7.5), (6.6, 3.4, 7.5), (3.2, 3.2, 7.5), (5.6, 2.4, 9.5))):
    for y in range(16):
        for x in range(16):
            dx, dy = (x - 7.5) / rx, (y - cy) / ry
            r = math.hypot(dx, dy)
            if r > 1.08: continue
            l = -dx * .6 - dy * .8
            p[x, f * 16 + y] = (1 if r > .84 else 7 if math.hypot(dx + .3, dy + .38) < .26 else 6 if l > .35
                                else 5 if l > .1 else 3 if l > -.4 else 4 if l < -.62 else 2)
im.save(D + 'fu_quicksilver_drop.png')
