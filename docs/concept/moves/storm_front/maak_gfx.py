"""Tekent de shelf cloud (5 stukken van 64x64, samen 320 breed) en de losse onderdelen (vonk, windstreep) van Storm Front.
Gebruik: python3 docs/concept/moves/storm_front/maak_gfx.py (vanuit de hoofdmap). Kleuren: de wolk van Altaria (regional)."""
import math, random
from PIL import Image
PAL = [(0, 255, 0), (12, 18, 38), (20, 36, 64), (29, 50, 81), (40, 66, 98), (50, 82, 116), (68, 110, 144), (87, 137, 171), (116, 172, 198),
       (144, 205, 223), (188, 224, 238), (248, 200, 40), (255, 248, 176)]
W, H = 320, 64
def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([v for c in PAL + [(0, 0, 0)] * (16 - len(PAL)) for v in c]); return im
def taper(x):  # hoeveel de wolk aan de uiteinden omhoog trekt
    d = min(x, W - 1 - x)
    return 0 if d > 56 else 34 * ((56 - d) / 56) ** 2
def bol(im, cx, cy, rx, ry, lo, hi, rand=1):
    """een wolkenbol: licht van linksboven, tinten lo..hi (index in PAL), donkere onderrand"""
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if not (0 <= x < W and 0 <= y < H): continue
            u, v = (x - cx) / rx, (y - cy) / ry; r = u * u + v * v
            if r > 1: continue
            nz = math.sqrt(1 - r); l = max(0, -.38 * u - .68 * v + .62 * nz)
            c = lo + l * (hi - lo + .99) + (.3 if (x + y) & 1 else 0) - .15
            c = max(lo, min(hi, int(c)))
            if r > .8 and v > .25: c = max(rand, lo - 1)
            im.putpixel((x, y), c)
random.seed(11)
im = nieuw(W, H)
# massa bovenin zodat er nergens gaten zitten
for x in range(W):
    for y in range(0, int(40 - taper(x))): im.putpixel((x, y), 3)
# rafelige donkere onderkant, dan twee gladde richels (de shelf), dan bloemkooltorens erboven
for x in range(10, W - 6, 13): bol(im, x, 45 - taper(x) + random.randint(-2, 3), 11, 8, 1, 3)
for x in range(8, W, 30): bol(im, x + random.randint(-3, 3), 39 - taper(x) + random.randint(-1, 1), 30, 7, 3, 6, 1)
for x in range(-6, W + 10, 34): bol(im, x + random.randint(-4, 4), 31 - taper(min(max(x, 0), W - 1)) + random.randint(-1, 1), 30, 8, 3, 8, 2)
# bloemkool: hoogteveld van grote bollen met veel kleine bobbels erop, samen belicht (dus geen losse knikkers)
Z = [[-1.] * W for _ in range(H)]
def bobbel(cx, cy, z0, r):
    for y in range(max(0, int(cy - r)), min(H, int(cy + r) + 1)):
        for x in range(max(0, int(cx - r)), min(W, int(cx + r) + 1)):
            q = r * r - (x - cx) ** 2 - (y - cy) ** 2
            if q > 0: Z[y][x] = max(Z[y][x], z0 + math.sqrt(q))
for rij, y0 in enumerate((3, 14)):
    for x in range(-6 + rij * 13, W + 12, 25):
        R = random.randint(11, 15); cx = x + random.randint(-5, 5); cy = y0 - taper(min(max(cx, 0), W - 1)) + random.randint(-3, 3); z0 = rij * 5
        bobbel(cx, cy, z0, R)
        for _ in range(16):
            a = random.uniform(0, 2 * math.pi); d = random.uniform(.25, .95) * R; r = random.uniform(3.2, 6.5)
            bobbel(cx + d * math.cos(a), cy + d * math.sin(a) * .85, z0 + math.sqrt(max(0, R * R - d * d)) - r * .45, r)
def z(x, y): return Z[min(max(y, 0), H - 1)][min(max(x, 0), W - 1)]
for y in range(H):
    for x in range(W):
        if Z[y][x] < 0: continue
        gx = (max(z(x + 1, y), 0) - max(z(x - 1, y), 0)) / 2; gy = (max(z(x, y + 1), 0) - max(z(x, y - 1), 0)) / 2
        n = math.sqrt(gx * gx + gy * gy + 1.6); l = (.35 * gx + .75 * gy + .9) / n  # licht van linksboven
        occ = min(0, Z[y][x] - (max(z(x - 3, y), z(x + 3, y), z(x, y + 3), z(x, y - 3)))) * .06
        c = 3 + 5.2 * l + occ * 3 - .035 * max(0, y - 8)
        if z(x, y + 1) < 0 or z(x, y + 2) < 0: c = 3
        im.putpixel((x, y), int(max(3, min(9, c))))
# elk stuk onder elkaar: 64x64 per frame
uit = nieuw(64, 320)
for k in range(5): uit.paste(im.crop((64 * k, 0, 64 * k + 64, 64)), (0, 64 * k))
uit.save('graphics/battle_anims/sprites/fu_storm_cloud.png', bits=4)
VONK = [["...XX...", "..XoX...", ".XoXXX..", ".XXooX..", "...XoX..", "..XoX...", "..XX....", "..X....."],
        ["........", ".XX...X.", "XooX.XoX", ".XXoXoX.", "...XoXX.", "....XX..", "........", "........"],
        ["...X....", "...X....", "..XoX...", "XXoooXX.", "..XoX...", "...X....", "...X....", "........"]]
o = nieuw(8, 24)
for f, rs in enumerate(VONK):
    for y, r in enumerate(rs):
        for x, c in enumerate(r):
            if c != '.': o.putpixel((x, 8 * f + y), {'X': 11, 'o': 12}[c])
o.save('graphics/battle_anims/sprites/fu_storm_spark.png', bits=4)
w = nieuw(16, 32)  # valwind: schuine streep, licht aan de onderkant
for y in range(30):
    x = 12 - y // 3; w.putpixel((x, y + 1), [6, 7, 8, 9, 10][min(4, y // 6)])
    if y > 10: w.putpixel((x + 1, y + 1), [6, 7, 8, 9][min(3, (y - 10) // 5)])
w.save('graphics/battle_anims/sprites/fu_storm_wind.png', bits=4)
v = Image.new('RGB', (W * 3, H * 3 + 110), (150, 190, 150))
def plak(q, x, y, s): v.paste(q.convert('RGB').resize((q.width * s, q.height * s), 0), (x, y), q.point(lambda p: 255 if p else 0, 'L').resize((q.width * s, q.height * s), 0))
plak(im, 0, 0, 3); plak(o, 10, 200, 4); plak(w, 80, 200, 3); v.save('docs/concept/moves/storm_front/onderdelen.png')
print(', '.join('RGB(%d, %d, %d)' % tuple(c >> 3 for c in p) for p in PAL[1:]))
