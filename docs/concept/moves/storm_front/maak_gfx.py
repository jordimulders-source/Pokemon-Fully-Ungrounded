"""Tekent de onweerswolkjes en de losse onderdelen (vonk, windstreep) van Storm Front.
Gebruik: python3 docs/concept/moves/storm_front/maak_gfx.py (vanuit de hoofdmap). Kleuren: de wolk van Altaria (regional)."""
import math
from PIL import Image
PAL = [(0, 255, 0), (12, 18, 38), (20, 36, 64), (29, 50, 81), (40, 66, 98), (50, 82, 116), (68, 110, 144), (87, 137, 171), (116, 172, 198),
       (144, 205, 223), (188, 224, 238), (248, 200, 40), (255, 248, 176), (128, 192, 224), (224, 248, 255)]
def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([v for c in PAL + [(0, 0, 0)] * (16 - len(PAL)) for v in c]); return im
# r2 (Jordi: "Ik heb liever een paar kleine wolkjes boven de tegenstander die dan samen komen"): drie wolkjes van
# 32x32, elk in vier maten (groeien bij het ontstaan, krimpen bij het oplossen). Eén hoogteveld per wolkje, samen belicht.
VORM = [[(9, 19, 6.2), (16, 15, 7.6), (23, 19, 6.0), (16, 20, 6.2), (12, 14, 4.4), (21, 14, 4.2)],
        [(8, 20, 5.2), (14, 16, 6.6), (21, 16, 7.0), (25, 20, 5.0), (17, 20, 6.0)],
        [(10, 19, 6.0), (17, 14, 6.4), (22, 19, 6.4), (15, 20, 6.0), (11, 14, 3.6)]]
MAAT = [.35, .6, .82, 1.0]
def wolkje(vorm, m):
    im = nieuw(32, 32)
    bol = [(16 + (cx - 16) * m, 18 + (cy - 18) * m, r * m) for cx, cy, r in vorm]
    def z(x, y): return max([math.sqrt(r * r - (x - cx) ** 2 - (y - cy) ** 2) if r * r > (x - cx) ** 2 + (y - cy) ** 2 else -1 for cx, cy, r in bol])
    basis = 18 + 5 * m  # platte onderkant
    vol = lambda x, y: z(x, y) >= 0 and y <= basis - 3 * (abs(x - 16) / (13 * m)) ** 4
    for y in range(32):
        for x in range(32):
            if not vol(x, y): continue
            if not all(vol(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): c = 2 if y > 18 else 3
            else:
                gx = (max(z(x + 1, y), 0) - max(z(x - 1, y), 0)) / 2; gy = (max(z(x, y + 1), 0) - max(z(x, y - 1), 0)) / 2
                l = (.45 * gx + .8 * gy + .75) / math.sqrt(gx * gx + gy * gy + 1)
                c = int(max(4, min(10, 5.2 + 5 * l - .22 * max(0, y - 16))))
            im.putpixel((x, y), c)
    return im
uit = nieuw(32, 32 * 12)
for s, vorm in enumerate(VORM):
    for m, maat in enumerate(MAAT): uit.paste(wolkje(vorm, maat), (0, 32 * (4 * s + m)))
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
    x = 12 - y // 3; w.putpixel((x, y + 1), 13 if y < 12 else 14)
    if y > 10: w.putpixel((x + 1, y + 1), 13)
w.save('graphics/battle_anims/sprites/fu_storm_wind.png', bits=4)
v = Image.new('RGB', (128 * 12, 240), (150, 190, 150))
def plak(q, x, y, s): v.paste(q.convert('RGB').resize((q.width * s, q.height * s), 0), (x, y), q.point(lambda p: 255 if p else 0, 'L').resize((q.width * s, q.height * s), 0))
for f in range(12): plak(uit.crop((0, 32 * f, 32, 32 * f + 32)), 128 * f, 0, 4)
plak(o, 10, 130, 4); plak(w, 80, 130, 3); v.save('docs/concept/moves/storm_front/onderdelen.png')
