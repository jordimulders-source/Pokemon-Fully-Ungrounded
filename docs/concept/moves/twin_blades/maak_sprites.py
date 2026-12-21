"""Effectsprites voor Twin Blades (hoornzwaard, snijspoor, vonken). Draaien vanuit de repo."""
import math
from PIL import Image
D = 'graphics/battle_anims/sprites/'
# 0 doorzichtig, 1 contour, 2-4 staal, 5 wit, 6-8 goud
PAL = [(90, 130, 90), (40, 40, 64), (88, 88, 112), (136, 144, 168), (200, 208, 224), (255, 255, 255),
       (152, 96, 24), (224, 168, 48), (255, 232, 128)] + [(0, 0, 0)] * 7

def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([c for p in PAL for c in p]); return im

def contour(im):
    q = im.copy(); a, b = q.load(), im.load()
    for x in range(im.width):
        for y in range(im.height):
            if a[x, y] == 0 and any(0 <= x+i < im.width and 0 <= y+j < im.height and a[x+i, y+j] > 1
                                    for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                b[x, y] = 1

# hoornzwaard: gedraaide stalen kudu-hoorn als kling, gouden stootplaat en greep; punt boven
im = nieuw(32, 64); p = im.load()
for y in range(2, 50):
    t = (y - 2) / 47
    half = 0.4 + 4.4 * t ** 0.75
    mid = 15.5 + 3.2 * math.sin(t * 2.25 * 2 * math.pi) * (0.25 + 0.75 * t)
    draai = (t * 4.5) % 1  # licht/donker per halve draai, zoals de hoorns
    for x in range(32):
        d = (x - mid) / half
        if abs(d) <= 1:
            k = d + (draai - 0.5) * 1.6
            p[x, y] = 5 if d < -0.45 else 4 if k < 0.1 else 3 if k < 0.75 else 2
for x in range(8, 24):
    for y in (50, 51, 52): p[x, y] = 8 if y == 50 else 7 if y == 51 else 6
for y in range(53, 61):
    for x in range(14, 18): p[x, y] = 6 if y % 3 == 0 else 8 if x == 14 else 7
for x in range(13, 19): p[x, 61] = 7
contour(im); im.save(D + 'fu_twin_blade.png')

# snijspoor: diagonale streep van rechtsboven naar linksonder, 4 frames onder elkaar
im = nieuw(64, 256); p = im.load()
for f, (a, b, dik) in enumerate(((0.0, 0.55, 3.0), (0.0, 1.0, 4.2), (0.25, 1.0, 2.6), (0.6, 1.0, 1.3))):
    for x in range(64):
        for y in range(64):
            t = ((63 - x) + y) / 126; d = abs((63 - x) - y) / math.sqrt(2)
            if a <= t <= b:
                u = (t - a) / (b - a); h = dik * math.sin(math.pi * min(max(u, 0.02), 0.98)) ** 0.7
                if d <= h: p[x, y + 64 * f] = 5 if d < h * 0.5 else 4 if d < h * 0.8 else 3
im.save(D + 'fu_twin_slash.png')

# vonken 8x8: groot kruis, klein kruis, staalsplinter, punt
V = ["...55......55......55...55588555" + "55588555...55......55......55...",
     "...........8.......5......858......5.......8....................",
     "............54.....543....543....432....32......................",
     "...........................54......43..........................."]
im = nieuw(8, 32); p = im.load()
for f, s in enumerate(V):
    for i, c in enumerate(s[:64]):
        if c != '.': p[i % 8, f * 8 + i // 8] = int(c)
im.save(D + 'fu_twin_spark.png')
