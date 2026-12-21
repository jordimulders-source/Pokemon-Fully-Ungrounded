"""Effectsprites voor Sauna Session (saunastenen, opgietlepel, stoomwolk, druppels). Draaien vanuit de repo."""
import math, random
from PIL import Image
D = 'graphics/battle_anims/sprites/'
# 0 doorzichtig, 1 contour, 2-4 steen, 5-6 gloed (start donker, zie de C-code), 7-9 hout, 10-11 water, 12-15 stoom
PAL = [(90, 130, 90), (40, 32, 40), (80, 72, 80), (120, 112, 120), (168, 160, 160), (56, 40, 48), (64, 56, 64),
       (112, 64, 32), (176, 112, 56), (224, 168, 96), (88, 152, 224), (200, 232, 255),
       (168, 176, 192), (208, 216, 224), (232, 240, 240), (255, 255, 255)]
def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([c for p in PAL for c in p]); return im
def contour(im):
    q = im.copy(); a, b = q.load(), im.load()
    for x in range(im.width):
        for y in range(im.height):
            if a[x, y] == 0 and any(0 <= x+i < im.width and 0 <= y+j < im.height and a[x+i, y+j] > 1
                                    for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): b[x, y] = 1

# stapel stenen, achterste eerst; elke steen eigen contour, licht linksboven, gloed onderin de kieren
im = nieuw(64, 32); p = im.load()
S = [(24, 13, 7, 5), (38, 12, 8, 6), (31, 7, 7, 5), (17, 22, 9, 7), (47, 22, 9, 7), (32, 21, 10, 8)]
random.seed(4)
for cx, cy, rx, ry in S:
    kart = [random.uniform(.9, 1.06) for _ in range(7)]
    for x in range(64):
        for y in range(32):
            dx, dy = (x - cx) / rx, (y - cy) / ry
            a = (math.atan2(dy, dx) / (2 * math.pi) % 1) * 7; k = kart[int(a) % 7] * (1 - a % 1) + kart[(int(a) + 1) % 7] * (a % 1)
            r = math.hypot(dx, dy) / k
            if r <= 1:
                l = -dx * .55 - dy * .85
                p[x, y] = 1 if r > .86 else 4 if l > .42 else 3 if l > -.12 else 2 if l > -.5 else 6
    for x0, y0 in ((cx + rx // 3, cy), (cx + rx // 3 - 1, cy + 1), (cx + rx // 3, cy + 2)):  # barst
        if p[x0, y0] > 1: p[x0, y0] = 5
for x in range(12, 53):  # gloeiende kolen onder de stapel
    if p[x, 29] in (0, 1) and (x * 7) % 5 < 3: p[x, 29] = 5
im.save(D + 'fu_sauna_stones.png')

# opgietlepel: steel naar links, kom rechts, gevuld met water
im = nieuw(32, 32); p = im.load()
for x in range(1, 20):
    for i, c in enumerate((9, 8, 7)): p[x, 12 + i] = c
for y in range(11, 20):
    half = 5 if y < 17 else 4 if y < 19 else 3
    for x in range(24 - half, 25 + half):
        p[x, y] = 11 if y == 11 else 10 if y == 12 else 9 if x < 22 else 8 if x < 27 else 7
for x in range(19, 30):
    if y < 32 and p[x, 15]: p[x, 15] = 7  # hoepel
contour(im); im.save(D + 'fu_sauna_ladle.png')

# stoomwolk 32x32, 4 frames onder elkaar: klein, groter, vol, oplossend
im = nieuw(32, 128); p = im.load()
F = [[(16, 18, 6), (12, 20, 4), (20, 20, 4)],
     [(16, 14, 8), (9, 19, 6), (23, 19, 6), (16, 21, 7)],
     [(16, 11, 9), (8, 17, 7), (24, 16, 7), (12, 23, 6), (21, 23, 6)],
     [(10, 9, 4), (23, 12, 5), (8, 22, 4), (20, 24, 4)]]
for f, cs in enumerate(F):
    for x in range(32):
        for y in range(32):
            m = [(cx, cy, r) for cx, cy, r in cs if math.hypot(x + .5 - cx, y + .5 - cy) <= r]
            if m:
                cx, cy, r = max(m, key=lambda c: c[2] - math.hypot(x + .5 - c[0], y + .5 - c[1]))
                l = (-(x + .5 - cx) * .5 - (y + .5 - cy) * .85) / r
                p[x, y + 32 * f] = 15 if l > .15 else 14 if l > -.3 else 13 if l > -.68 else 12
im.save(D + 'fu_sauna_steam.png')

# druppels 8x8: druppel, spatje
V = ["...11......11.....1BB1....1BA1....1AA1.....11...................",
     "..........................1.....1BA1.....1......................"]
im = nieuw(8, 16); p = im.load()
for f, s in enumerate(V):
    for i, c in enumerate(s): 
        if c != '.': p[i % 8, f * 8 + i // 8] = 10 if c in '1A' else 11
im.save(D + 'fu_sauna_drop.png')
