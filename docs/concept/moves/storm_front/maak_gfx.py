"""Tekent de onweerswolkjes en de losse onderdelen (vonk, windstreep) van Storm Front.
Gebruik: python3 docs/concept/moves/storm_front/maak_gfx.py (vanuit de hoofdmap). Wolk: de stoom van Sauna Session, omgekleurd."""
from PIL import Image
# 1-4 wolk (donker naar licht), 5-6 vonk, 7-8 wind
PAL = [(0, 255, 0), (40, 44, 60), (104, 112, 134), (140, 150, 170), (216, 224, 234), (248, 200, 40), (255, 248, 176), (128, 192, 224), (224, 248, 255)]
def nieuw(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([v for c in PAL + [(0, 0, 0)] * (16 - len(PAL)) for v in c]); return im
# r3 (Jordi koos wolk D van het keuzevel): de stoomwolk uit Sauna Session in onweersgrijs, vier frames van 32x32
# (klein, middel, groot, losse pluisjes). Elke bronkleur gaat naar de grijstint met dezelfde rang in helderheid.
stoom = Image.open('graphics/battle_anims/sprites/fu_sauna_steam.png'); rgb = stoom.convert('RGB')
lum = lambda x, y: sum(a * b for a, b in zip(rgb.getpixel((x, y)), (3, 6, 1)))
plek = [(x, y) for y in range(128) for x in range(32) if stoom.getpixel((x, y))]
rang = sorted({lum(*q) for q in plek}); assert len(rang) == 4
uit = nieuw(32, 128)
for q in plek: uit.putpixel(q, 1 + rang.index(lum(*q)))
uit.save('graphics/battle_anims/sprites/fu_storm_cloud.png', bits=4)
VONK = [["...XX...", "..XoX...", ".XoXXX..", ".XXooX..", "...XoX..", "..XoX...", "..XX....", "..X....."],
        ["........", ".XX...X.", "XooX.XoX", ".XXoXoX.", "...XoXX.", "....XX..", "........", "........"],
        ["...X....", "...X....", "..XoX...", "XXoooXX.", "..XoX...", "...X....", "...X....", "........"]]
o = nieuw(8, 24)
for f, rs in enumerate(VONK):
    for y, r in enumerate(rs):
        for x, c in enumerate(r):
            if c != '.': o.putpixel((x, 8 * f + y), {'X': 5, 'o': 6}[c])
o.save('graphics/battle_anims/sprites/fu_storm_spark.png', bits=4)
w = nieuw(16, 32)  # valwind: schuine streep, licht aan de onderkant
for y in range(30):
    x = 12 - y // 3; w.putpixel((x, y + 1), 7 if y < 12 else 8)
    if y > 10: w.putpixel((x + 1, y + 1), 7)
w.save('graphics/battle_anims/sprites/fu_storm_wind.png', bits=4)
v = Image.new('RGB', (128 * 4, 240), (150, 190, 150))
def plak(q, x, y, s): v.paste(q.convert('RGB').resize((q.width * s, q.height * s), 0), (x, y), q.point(lambda p: 255 if p else 0, 'L').resize((q.width * s, q.height * s), 0))
for f in range(4): plak(uit.crop((0, 32 * f, 32, 32 * f + 32)), 128 * f, 0, 4)
plak(o, 10, 130, 4); plak(w, 80, 130, 3); v.save('docs/concept/moves/storm_front/onderdelen.png')
