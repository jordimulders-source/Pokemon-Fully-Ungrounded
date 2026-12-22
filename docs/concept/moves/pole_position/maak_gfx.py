"""Effectsprites voor Pole Position (startlichten, finishvlag, stof). Draaien vanuit de repo."""
import math
from PIL import Image
D = 'graphics/battle_anims/sprites/'
# 0 doorzichtig, 1 contour, 2-4 grijs, 5 wit, 6-8 rood, 9-11 groen, 12-14 stof
PAL = [(90, 130, 90), (24, 24, 32), (56, 56, 72), (96, 96, 112), (168, 168, 184), (255, 255, 255),
       (96, 16, 24), (224, 40, 40), (255, 160, 136), (16, 80, 40), (56, 208, 80), (184, 255, 168),
       (136, 104, 72), (192, 160, 120), (232, 216, 184), (0, 0, 0)]

def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([c for p in PAL for c in p]); return im

# startlichten: balk met drie lampen, 5 standen (uit, 1, 2, 3 rood, alles groen)
im = nieuw(64, 32 * 5); p = im.load()
for f in range(5):
    o = f * 32
    for y in range(5, 27):
        for x in range(1, 63):
            rand = x in (1, 62) or y in (5, 26)
            if (x in (1, 62)) and (y in (5, 26)): continue
            p[x, o + y] = 1 if rand else 4 if y == 6 else 2 if y > 23 or x > 59 else 3
    for i in range(3):
        cx, cy = 12 + i * 19.5, 15.5
        aan = f == 4 or i < f
        don, mid, licht = (9, 10, 11) if f == 4 else (6, 7, 8) if aan else (1, 2, 3)
        for y in range(6, 26):
            for x in range(64):
                r = math.hypot(x - cx, y - cy)
                if r <= 8.6: p[x, o + y] = 1
                if r <= 7.4:
                    q = math.hypot(x - cx + 2.4, y - cy + 2.6)
                    p[x, o + y] = (5 if aan and q < 1.6 else licht if q < 3.2 else mid if q < 7.4 else don)
im.save(D + 'fu_pole_lights.png')

# geblokte finishvlag aan een stok, 4 golfstanden
im = nieuw(32, 32 * 4); p = im.load()
for f in range(4):
    o = f * 32
    for y in range(2, 31):
        p[3, o + y] = 4; p[4, o + y] = 3
        p[2, o + y] = 1; p[5, o + y] = 1
    p[3, o + 1] = p[4, o + 1] = 1
    for x in range(5, 29):
        fase = (x - 5) / 24 * 2 * math.pi * 1.1 - f * math.pi / 2
        amp = 2.6 * (x - 5) / 24 + 0.4
        top = round(4 + amp * math.sin(fase) + (x - 5) * 0.06)
        helling = math.cos(fase)
        for k in range(16):
            y = o + top + k
            wit = ((x - 5) // 4 + (k - 1) // 4) % 2 == 0
            p[x, y] = (1 if k in (0, 15) or x == 28 else (4 if helling < -0.35 else 5) if wit
                       else (1 if helling < -0.35 else 2))
im.save(D + 'fu_pole_flag.png')

# stofwolkjes 16x16, 4 standen: opzwellen en oplossen
im = nieuw(16, 64); p = im.load()
for f, (R, gat) in enumerate(((3.6, 0), (5.4, 0), (6.6, 1), (6.8, 2))):
    bol = [(-1.6, 1.2, R * .72), (1.9, 1.0, R * .66), (0.2, -1.4, R * .74)]
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            m = max(r - math.hypot(dx - a * R / 4, dy - b * R / 4) for a, b, r in bol)
            if m <= 0: continue
            if gat and (x * 3 + y * 5) % 4 < gat and m < 2.6 * gat: continue
            l = -dx * .5 - dy
            p[x, f * 16 + y] = 14 if l > R * .25 else 13 if l > -R * .5 else 12
im.save(D + 'fu_pole_dust.png')
