# Ronde 3: r2 + 2 benoemde reparaties (rechterkant bol, nabije dij/poot). Zelfde methode als r2:
# vorm per natief-cel uit het model op volle resolutie (../sprite_r2/cellen.npz), tonen uit de modelhelderheid.
# Natief-coordinaten; sprite = natief + (-1, +7). Draaien vanuit deze map.
import numpy as np
from PIL import Image

OX, OY = -1, 7
d = np.load('../sprite_r2/cellen.npz'); cov, bgc, Lp, Lm = d['cov'], d['bg'], d['Lp'], d['Lm']
r2 = Image.open('../sprite_r2/sprite_r2.png'); PAL = r2.getpalette(); s2 = np.array(r2)
N = 66
S = np.zeros((N, N), int)
for y in range(N):
    for x in range(N):
        if 0 <= y + OY < 64 and 0 <= x + OX < 64: S[y, x] = s2[y + OY, x + OX]
S2 = S.copy()
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def blauwtoon(l): return 3 if l < 80 else 4 if l < 115 else 5 if l < 150 else 6
BOL = (9, 10, 11, 12)

# ---- 1. rechterkant bol (rij 30-38, x 36-42)
# Gemeten modellijn (midden, in cellen): rij 30: 41,3 | rij 31-32: 42,0 (41,67-42,32) | rij 33-36: 42,7 (42,38-42,97) | rij 38-39: 42,05.
# De bol zelf eindigt in rij 31-32 bij 41,67: cel 42 is daar voor 68 % bleek vlies/achtergrond, niet bol.
# -> lijn rij 31-32 naar x 41 (zoals rij 30), rij 33-36 blijft x 42: de omtrek buigt 0,7 cel naar buiten (runs 3-4 i.p.v. 6).
for y in (31, 32):
    S[y, 42] = 0          # bleek vlies-sliver van 0,68 cel past niet met eigen lijn in 1 px; transparant
    S[y, 41] = 7          # bollijn schaduwkant
# randverloop evenwijdig aan de omtrek, uit het model gemeten (rij 33: d1 206, d2 176, d3 177, d4 206, d5 211):
# d1 = lichte rand (10), d2-d3 = ijsblauw (9), d4 = 10; verder naar binnen blijft r2.
for y in range(30, 39):
    xs = [x for x in range(38, 44) if S[y, x] not in BOL]   # rechts van het ovaal
    xr = min(xs)                                  # eerste niet-bolcel rechts (lijn of staart)
    for dd, t in ((1, 10), (2, 9), (3, 9), (4, 10)):
        x = xr - dd
        if S[y, x] in BOL: S[y, x] = t

# ---- 2. nabije dij + poot (rij 39-49, x 33-40): vorm = cellen >= 40 % blauw in het model, glansgaten per rij gedicht
dij = np.zeros((N, N), bool)
for y in range(39, 50):
    for x in range(33, 41):
        dij[y, x] = cov[y, x] >= 0.4 and (S2[y, x] not in (7, 8) or (y >= 45 and cov[y, x] >= 0.6)) and bgc[y, x] < 0.5   # dij ligt voor de bollijn
    xs = np.where(dij[y])[0]
    if len(xs): dij[y, xs.min():xs.max() + 1] = True
for y in range(39, 50):                          # gedichte gaten mogen geen bollijn/achtergrond overschrijven
    for x in range(33, 41):
        if dij[y, x] and ((S2[y, x] in (7, 8) and cov[y, x] < 0.6) or bgc[y, x] >= 0.5): dij[y, x] = False
for y in range(39, 50):
    for x in range(33, 41):
        if dij[y, x]:
            nb = [(dy, dx) for dy, dx in N4 if not dij[y + dy, x + dx] and not (x + dx >= 41 and S2[y + dy, x + dx] in (1, 2, 3, 4, 5, 6))]
            buiten = [(dy, dx) for dy, dx in nb if S2[y + dy, x + dx] == 0]
            if buiten:                            # buitenlijn: lichtkant donkerblauw, schaduwkant zwart
                sx = sum(dx for dy, dx in buiten); sy = sum(dy for dy, dx in buiten)
                S[y, x] = 2 if sx + sy < 0 else 1
            elif nb:                              # grens met de bol: binnenlijn donkerblauw
                S[y, x] = 2
            elif Lm[y, x] < 60 and Lm[y, x] == min(Lm[y, xx] for xx in range(33, 41) if dij[y, xx]):   # donkere modellijn tussen dij en rug/staart, 1 px per rij
                S[y, x] = 2
            else:
                S[y, x] = blauwtoon(Lm[y, x])
        elif S2[y, x] in (1, 2, 3, 4, 5, 6) and (x <= 40):
            # oude blauwe pixel buiten de nieuwe dij: bol als hij in de bol ligt, anders transparant
            S[y, x] = 9 if (x - 31.25) ** 2 + (y - 35) ** 2 <= 10.5 ** 2 else 0

out = np.zeros((64, 64), np.uint8)
for y in range(N):
    for x in range(N):
        if 0 <= y + OY < 64 and 0 <= x + OX < 64: out[y + OY, x + OX] = S[y, x]
im = Image.fromarray(out, 'P'); im.putpalette(PAL); im.save('sprite_r3.png', transparency=0)
im.convert('RGB').resize((512, 512), Image.NEAREST).save('sprite_r3_8x.png')
for y in range(28, 50):
    print(y, ' '.join('%2d' % S[y, x] if S[y, x] else ' .' for x in range(30, 46)))
