"""Wandelstok voor Bartitsu (signature Mr. Prime), in de kleuren van zijn eigen stok. Draaien vanuit de repo.
De treffer gebruikt de snij- en vonksprites van Twin Blades (fu_twin_slash, fu_twin_spark)."""
import math
from PIL import Image
# 0 doorzichtig, 1 contour, 2-4 stok (tinten uit mr_prime.png), 5 wit, 6-8 zilver (vonken en beslag)
PAL = [(90, 130, 90), (16, 16, 24), (40, 40, 54), (66, 70, 92), (128, 124, 146), (255, 255, 255),
       (100, 106, 132), (164, 162, 178), (224, 224, 234)] + [(0, 0, 0)] * 7
im = Image.new('P', (32, 64), 0); im.putpalette([c for p in PAL for c in p]); p = im.load()
def tint(d): return 5 if -0.62 < d < -0.3 else 4 if d < 0 else 3 if d < 0.55 else 2
R, CX, CY, H = 7.5, 11.5, 11.5, 2.2     # haak: halve boog om (CX, CY), stok aan de rechterkant
for y in range(64):
    for x in range(32):
        dx, dy = x - CX, y - CY
        if dy <= 0 and abs(math.hypot(dx, dy) - R) <= H:
            p[x, y] = tint((R - math.hypot(dx, dy)) / H)
        elif 0 < dy <= 4 and abs(dx + R) <= H: p[x, y] = tint((dx + R) / H)
        elif dy > 0 and y <= 60 and abs(dx - R) <= H:
            d = (dx - R) / H
            p[x, y] = (8 if d < 0 else 7 if d < .5 else 6) if y in (17, 18) or y > 55 else tint(d)
q = im.copy().load()
for x in range(32):
    for y in range(64):
        if q[x, y] == 0 and any(0 <= x+i < 32 and 0 <= y+j < 64 and q[x+i, y+j] > 1 for i, j in ((1,0),(-1,0),(0,1),(0,-1))):
            p[x, y] = 1
im.save('graphics/battle_anims/sprites/fu_bartitsu_cane.png', bits=4)
