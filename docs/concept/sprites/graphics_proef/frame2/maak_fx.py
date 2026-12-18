# Maakt de effectsprites voor de eigen send-out-animaties (src/pokemon_animation.c, ANIM_FU_*), Jordi 18 dec.
# Kleuren en vormen 1-op-1 uit de goedgekeurde proefscripts (gemini/batch_09/kunturay_zon.py, hitmonchan_shoryuken.py,
# legendaries/legend_anim.py, batch_b/regis_creatief.py). Uitvoer: graphics/pokemon_anim_fx/.
import os, sys, math, numpy as np
from PIL import Image
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HIER, 'batch_b'))
UIT = os.path.join(HIER, '../../../../../graphics/pokemon_anim_fx/')
PAL = [(0, 255, 0), (214, 40, 32), (255, 206, 33), (189, 140, 16),        # 0 transparant, 1 rood, 2 goud, 3 donkergoud
       (60, 150, 40), (120, 200, 70), (30, 90, 30),                       # 4-6 blad
       (176, 176, 184),                                                    # 7 mist
       (40, 140, 40), (80, 190, 60),                                       # 8-9 spriet
       (250, 210, 60), (255, 255, 255), (230, 248, 255), (170, 220, 240),  # 10 geel, 11 wit, 12-13 vlok
       (0, 0, 0), (0, 0, 0)]
def bewaar(a, naam, pal=PAL, w=None):
    if w: a = np.concatenate([a[:, i:i+w] for i in range(0, a.shape[1], w)], 0)  # frames onder elkaar (tilevolgorde = 1D-sprite)
    im = Image.fromarray(a.astype(np.uint8), 'P'); p = [c for k in pal for c in k]; im.putpalette(p + [0]*(768-len(p)))
    im.save(UIT + naam)
# zon: schijf straal 31 (rood, gouden rand 3 px, buitenste px donkergoud), wordt affine geschaald
yy, xx = np.mgrid[0:64, 0:64]; d = np.hypot(xx-31.5, yy-31.5); r = 31.5
z = np.zeros((64, 64)); z[d <= r] = 1; z[(d <= r) & (d > r-3)] = 2; z[(d <= r) & (d > r-1)] = 3
bewaar(z, 'sun.png')
# klein 8x8: 0 blad, 1-2 vlok (twee kleuren), 3 bloempje
k = np.zeros((8, 32))
for (dx, dy), c in [((0, 0), 4), ((1, 0), 4), ((0, -1), 5), ((1, 1), 6)]: k[4+dy, 3+dx] = c
for f, c in [(1, 12), (2, 13), (3, 10)]:
    for dx, dy in [(0, -1), (-1, 0), (1, 0), (0, 1)]: k[4+dy, 8*f+4+dx] = c
    k[4, 8*f+4] = 11 if f < 3 else 10
bewaar(k, 'small.png', w=8)
# mist 32x32: 0 dicht, 1 geditherd (ellips r 15, verticaal 1.3x platter)
m = np.zeros((32, 64)); yy, xx = np.mgrid[0:32, 0:32]; e = (xx-15.5)**2 + ((yy-15.5)*1.3)**2 <= 15.5**2
m[:, :32][e] = 7; m[:, 32:][e & ((yy+xx) % 2 == 0)] = 7
bewaar(m, 'mist.png', w=32)
# spriet 8x16: frames 0-9 hoogte 1-10 recht, 10-19 met knik (oneven sprieten: k > 3 een px opzij)
s = np.zeros((16, 160))
for f in range(20):
    h = f % 10 + 1; knik = f >= 10
    for kk in range(h): s[15-kk, 8*f+3+(1 if knik and kk > 3 else 0)] = 8 if kk % 2 else 9
bewaar(s, 'sprout.png', w=8)
# Regicosmo: planeet zonder manen (64x64) + 6 manen (16x16), op het eigen palet van Regicosmo
from f2b import comps
im = Image.open(os.path.join(HIER, '../../regicosmo/af/regicosmo.png')); a = np.array(im)[:64]
pal = [tuple(im.getpalette()[3*i:3*i+3]) for i in range(16)]
cs = sorted(comps(a), key=lambda q: -q.sum()); planeet = a.copy()
for q in cs[1:]: planeet[q] = 0
bewaar(planeet, 'regicosmo_planet.png', pal)
manen = np.zeros((16, 16*6)); midden = []
for i, q in enumerate(cs[1:]):
    ys, xs = np.where(q); cx, cy = (xs.min()+xs.max()+1)//2, (ys.min()+ys.max()+1)//2
    for y, x in zip(ys, xs): manen[y-cy+8, 16*i+x-cx+8] = a[y, x]
    midden.append((cx, cy))
bewaar(manen, 'regicosmo_moons.png', pal, w=16)
print('manen (midden in het 64x64-vak):', midden)
