"""Effectsprites voor Batucada (trommels, stok, muzieknoten, confetti, geluidsring, barst). Draaien vanuit de repo."""
import math, random
from PIL import Image
D = 'graphics/battle_anims/sprites/fu_batucada_'
# 0 doorzichtig, 1 contour, 2-4 groen, 5-7 goud, 8-10 blauw, 11-13 trommelvel/wit, 14-15 aarde
PAL = [(90, 130, 190), (24, 24, 32), (16, 88, 48), (40, 152, 72), (112, 208, 104), (176, 112, 24), (240, 184, 40), (255, 232, 120),
       (32, 64, 152), (64, 120, 216), (144, 192, 248), (184, 168, 152), (232, 216, 192), (255, 255, 255), (112, 72, 40), (192, 136, 80)]
def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([c for p in PAL for c in p]); return im
def contour(im, fh):  # per frame, niet over de framegrens
    q = im.copy(); a, b = q.load(), im.load()
    for x in range(im.width):
        for y in range(im.height):
            if a[x, y] == 0 and any(0 <= x+i < im.width and (y+j) // fh == y // fh and 0 <= y+j < im.height and a[x+i, y+j] > 1
                                    for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): b[x, y] = 1

# trommels 32x32, onder elkaar: surdo (groot, groen), repinique (blauw), timba (hoog en smal, groen/goud)
im = nieuw(32, 96); p = im.load()
def trommel(f, rb, ro, ry, top, bot, ramp, touw):
    for x in range(32):
        u = x + .5 - 16
        for y in range(32):
            v = y + .5
            t = min(1, max(0, (v - top) / (bot - top))); r = rb + (ro - rb) * t
            if abs(u) > r: continue
            boog = ry * math.sqrt(max(0, 1 - (u / r) ** 2)); e = (u / rb) ** 2 + ((v - top) / ry) ** 2
            if e <= 1:  # vel met rand; licht linksboven, schaduw langs de achterrand
                c = 6 if e > .74 else 11 if v < top - ry * .35 and u > -rb * .3 else 13 if u < 1 and v < top + 1 else 12
            elif top <= v and v <= bot + boog:
                w = v - boog  # hoogte langs de ronde wand
                s = u / r
                licht = 2 if -.72 < s < -.3 else 0 if s > .45 else 1
                if w < top + 3 or w > bot - 3: c = (5, 6, 7)[licht]
                else:
                    c = ramp[licht]
                    if touw:
                        k = (math.asin(max(-1, min(1, s))) / math.pi + .5) * 5
                        z = abs((k % 1) * 2 - 1); q = (w - top - 3) / (bot - top - 6)
                        if abs(z - q) < .13: c = 13 if licht else 12
            else: continue
            p[x, y + 32 * f] = c
trommel(0, 14.4, 13.4, 4.6, 6, 25.5, (2, 3, 4), True)
trommel(1, 10.4, 10, 3.6, 12, 26.5, (8, 9, 10), True)
trommel(2, 8.4, 5.6, 3, 5, 27.5, (14, 14, 15), False)
contour(im, 32); im.save(D + 'drums.png')

# stok 16x16: witte kop linksonder, steel naar rechtsboven
im = nieuw(16, 16); p = im.load()
for i in range(9):
    p[5 + i, 9 - i] = 7; p[6 + i, 9 - i] = 5
for x in range(16):
    for y in range(16):
        d = math.hypot(x - 4, y - 10.5)
        if d <= 3: p[x, y] = 13 if x + y < 14 else 12 if x + y < 16 else 11
contour(im, 16); im.save(D + 'mallet.png')

# noten 16x16: achtste en dubbele achtste, in groen, goud en blauw
im = nieuw(16, 96); p = im.load()
for f in range(6):
    dk, md, lt = ((2, 3, 4), (5, 6, 7), (8, 9, 10))[f % 3]; o = 16 * f
    def kop(cx):
        for x in range(16):
            for y in range(16):
                if ((x - cx) / 2.9) ** 2 + ((y - 11.5) / 2.2) ** 2 <= 1: p[x, y + o] = lt if x < cx and y < 12 else md
    if f < 3:
        kop(5)
        for y in range(2, 12): p[7, y + o] = md; p[8, y + o] = dk
        for i, (x0, x1) in enumerate(((8, 10), (8, 12), (9, 13), (11, 13), (12, 13))):
            for x in range(x0, x1): p[x, 2 + i + o] = lt if i < 2 else md
    else:
        kop(3); kop(11)
        for y in range(3, 12): p[5, y + o] = p[13, y + o] = md
        for x in range(5, 14):
            for y in range(2, 5): p[x, y + o] = lt if y == 2 else md if y == 3 else dk
contour(im, 16); im.save(D + 'notes.png')

# 8x8: confetti (3 kleuren, plat en op zijn kant), daarna 2 brokken aarde
im = nieuw(8, 64); p = im.load()
for f in range(6):
    md, lt = ((3, 4), (6, 7), (9, 10))[f % 3]
    cel = [(2, 3), (3, 3), (4, 3), (3, 4), (4, 4), (5, 4)] if f < 3 else [(3, 2), (3, 3), (4, 3), (4, 4)]
    for i, (x, y) in enumerate(cel): p[x, y + 8 * f] = lt if i < len(cel) // 2 else md
for f, cel in ((6, ["..xx..", ".xooo.", "xoooo#", ".oo##.", "..##.."]), (7, [".xx.", "xoo#", ".##."])):
    for y, r in enumerate(cel):
        for x, c in enumerate(r):
            if c != '.': p[x + 1, y + 1 + 8 * f] = {'x': 7, 'o': 15, '#': 14}[c]
im.save(D + 'bits.png')

# geluidsring 64x32, 4 frames: uitdijende ovaal, lost op in streepjes
im = nieuw(64, 128); p = im.load()
for f, (rx, dik, gat) in enumerate(((12, 4, 0), (19, 4, 0), (26, 3, .3), (31, 2, .55))):
    for x in range(64):
        for y in range(32):
            dx, dy = x + .5 - 32, (y + .5 - 16) * 2.05; r = math.hypot(dx, dy)
            if abs(r - rx + dik / 2) <= dik / 2 and (math.atan2(dy, dx) / (2 * math.pi) * 12) % 1 >= gat:
                p[x, y + 32 * f] = 13 if r > rx - dik * .35 else 7 if r > rx - dik * .7 else 6
im.save(D + 'ring.png')

# barst in de grond 64x32, 3 frames: spleet, wijd open met gouden licht, dovend
im = nieuw(64, 96); p = im.load(); random.seed(11)
takken = []
for k in range(9):
    a = k / 9 * 2 * math.pi + random.uniform(-.2, .2); pt = [(32, 16)]
    for s in range(1, 6):
        a2 = a + random.uniform(-.45, .45); pt.append((pt[-1][0] + math.cos(a2) * 5.8, pt[-1][1] + math.sin(a2) * 2.7))
    takken.append(pt)
def lijn(o, pt, n, breed, c):
    for i in range(n):
        (x0, y0), (x1, y1) = pt[i], pt[i + 1]
        for t in range(13):
            x, y = x0 + (x1 - x0) * t / 12, y0 + (y1 - y0) * t / 12; b = breed * (1 - (i + t / 12) / (n + .3))
            for X in range(64):
                for Y in range(32):
                    if ((X + .5 - x) / max(b, .6)) ** 2 + ((Y + .5 - y) / max(b * .65, .55)) ** 2 <= 1: p[X, Y + o] = c
for f, (n, lagen) in enumerate(((3, ((2.6, 14), (1.2, 6))), (5, ((5, 14), (3.5, 5), (2.3, 6), (1.2, 7))), (5, ((3.6, 15), (2.2, 14), (.8, 5))))):
    for b, c in lagen:
        for pt in takken: lijn(32 * f, pt, n, b, c)
im.save(D + 'crack.png')
