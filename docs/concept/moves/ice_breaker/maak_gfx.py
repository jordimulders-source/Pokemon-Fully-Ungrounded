"""Effectsprites voor Ice Breaker (signature Hitmonchan (regional)): zijn vuist, een gehakt blok ijs, en de scherven.
Draaien vanuit de repo. Kleuren = zijn eigen palet; vorm naar zijn kubusvuist (schuin van boven, gehakte facetten)."""
import random
from PIL import Image, ImageDraw
D = 'graphics/battle_anims/sprites/'
# 0 doorzichtig, 1 contour, 2-7 ijs van donker naar licht, 8 wit
PAL = [(90, 130, 90), (16, 24, 40), (24, 80, 128), (48, 112, 160), (80, 152, 184), (128, 200, 208), (192, 232, 232),
       (232, 240, 248), (255, 255, 255)] + [(0, 0, 0)] * 7

def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([c for p in PAL for c in p]); return im

# hoekpunten van het blok: bovenvlak, linkervoorvlak, rechterzijvlak
A, B, C, E = (9, 19), (34, 8), (55, 17), (32, 29)     # boven: links, achter, rechts, voor
F, G, H = (12, 45), (33, 57), (53, 43)                # onder: links, voor, rechts
FACETTEN = [  # (punten, toon, tegentoon voor kapsporen)
    ((A, B, (27, 18)), 7, 8), ((B, C, (40, 19), (27, 18)), 8, 7), ((A, (27, 18), (40, 19), E), 6, 7), ((C, E, (40, 19)), 7, 6),
    ((A, E, (21, 34)), 5, 6), ((A, (21, 34), (18, 47), F), 4, 5), ((E, (32, 44), (21, 34)), 6, 5),
    (((21, 34), (32, 44), G, (18, 47)), 4, 3), ((E, C, (43, 32)), 4, 5), ((C, H, (46, 41), (43, 32)), 2, 3),
    ((E, (43, 32), (46, 41), (33, 44)), 3, 4), (((33, 44), (46, 41), H, G), 2, 3),
]
im = nieuw(64, 128)
for f in range(2):
    k = nieuw(64, 64); d = ImageDraw.Draw(k); r = random.Random(7)
    for pts, toon, tegen in FACETTEN:
        d.polygon(pts, fill=toon)
        mx, my = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        for _ in range(3):  # kapsporen van de beitel, evenwijdig, binnen het facet
            q = r.choice(pts); t = r.uniform(.2, .6)
            x, y = mx + (q[0] - mx) * t, my + (q[1] - my) * t
            d.line((x - 1, y + 1, x + 2, y - 1), fill=tegen)
    for lijn in ((A, E), (E, C), (E, (32, 44), G)): d.line(lijn, fill=8)        # vangrand op de ribben
    d.line(((21, 34), (18, 47)), fill=6); d.line(((43, 32), (46, 41)), fill=5)
    d.line(((15, 20), (22, 17)), fill=8); d.line(((16, 21), (20, 19)), fill=8)  # glans
    if f:  # barsten vanuit het raakpunt
        for lijn in (((32, 30), (28, 36), (31, 41), (25, 48), (27, 53)), ((32, 30), (39, 35), (38, 40), (47, 46)),
                     ((32, 30), (26, 24), (29, 20), (22, 15)), ((28, 36), (19, 37), (13, 33)), ((39, 35), (47, 30), (53, 31)),
                     ((32, 30), (38, 23), (44, 15))):
            d.line(lijn, fill=1); d.line([(x + 1, y) for x, y in lijn[1:]], fill=8); d.line(lijn, fill=1)
    p = k.load(); vol = [[p[x, y] != 0 for x in range(64)] for y in range(64)]
    for y in range(1, 63):
        for x in range(1, 63):
            if vol[y][x] and not (vol[y - 1][x] and vol[y + 1][x] and vol[y][x - 1] and vol[y][x + 1]): p[x, y] = 1
    im.paste(k, (0, 64 * f))
im.save(D + 'fu_ice_breaker_cube.png')

# scherven 16x16: twee grote brokken, twee splinters
im = nieuw(16, 64); d = ImageDraw.Draw(im)
S = [
    [((2, 6), (8, 2), (13, 6), (7, 9)), 7, ((2, 6), (7, 9), (6, 14), (3, 11)), 5, ((7, 9), (13, 6), (12, 11), (6, 14)), 3],
    [((3, 9), (7, 3), (10, 8)), 8, ((3, 9), (10, 8), (8, 13)), 5, ((7, 3), (13, 7), (10, 8)), 6, ((10, 8), (13, 7), (8, 13)), 2],
    [((5, 11), (9, 4), (8, 9)), 8, ((9, 4), (11, 9), (5, 11), (8, 9)), 4],
    [((6, 9), (8, 6), (10, 8), (8, 10)), 7, ((8, 10), (10, 8), (9, 11)), 4],
]
for f, vorm in enumerate(S):
    k = nieuw(16, 16); d = ImageDraw.Draw(k)
    for pts, toon in zip(vorm[::2], vorm[1::2]): d.polygon(pts, fill=toon)
    p = k.load(); vol = {(x, y) for x in range(16) for y in range(16) if p[x, y]}
    if f < 3:
        for x in range(16):
            for y in range(16):
                if (x, y) not in vol and any((x + i, y + j) in vol for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): p[x, y] = 1
    im.paste(k, (0, 16 * f))
im.save(D + 'fu_ice_breaker_shard.png')
