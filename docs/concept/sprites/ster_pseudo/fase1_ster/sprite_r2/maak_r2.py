# Ronde 2: r1 + 5 benoemde reparaties (ovaal, bolverloop, oog, linker voorpootje, bolomtrek linksonder).
# Vormen komen uit het model op volle resolutie (dekking per natief-cel, cellen.py), tonen uit de modelhelderheid.
# Werkt in natief-coordinaten; sprite = natief + (-1, +7). Draaien vanuit deze map.
import numpy as np
from PIL import Image
from collections import Counter

OX, OY = -1, 7
d = np.load('cellen.npz'); cov, bgc, Lb, Lp, Lm = d['cov'], d['bg'], d['Lb'], d['Lp'], d['Lm']
Z = np.load('../sprite_r1/_zones.npy')
r1 = Image.open('../sprite_r1/sprite_r1.png'); PAL = r1.getpalette()
s1 = np.array(r1)
N = 66
S = np.zeros((N, N), int)
for y in range(N):
    for x in range(N):
        if 0 <= y + OY < 64 and 0 <= x + OX < 64: S[y, x] = s1[y + OY, x + OX]
S1 = S.copy()
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def blauwtoon(l): return 3 if l < 80 else 4 if l < 115 else 5 if l < 150 else 6

# ---- 1. ovaal: dekking blauw >= 0.5 in het vak, gaten (glans) gevuld
oy0, oy1, ox0, ox1 = 29, 39, 30, 38
ov = np.zeros((N, N), bool)
for y in range(oy0, oy1 + 1):
    for x in range(ox0, ox1 + 1):
        ov[y, x] = cov[y, x] >= 0.35
ov[38, 31] = True                                        # onderkant: modellijn loopt over x 31-32 (dekking 0.3)
ov[28:30, :] = False                                     # rij 28/29 = vleugelstijl, niet het ovaal
for y in range(oy0, oy1 + 1):                            # rijgaten dichten (glans linksboven)
    xs = np.where(ov[y])[0]
    if len(xs): ov[y, xs.min():xs.max() + 1] = True
ovaal_oud = (S1 > 0) & np.isin(S1, [1, 2, 3, 4, 5, 6])
for y in range(oy0, oy1 + 1):
    for x in range(ox0, ox1 + 1):
        if ov[y, x]:
            rand = any(not ov[y + dy, x + dx] for dy, dx in N4)
            if rand:
                S[y, x] = 2 if (x - 34) + (y - 34) < 0 else 1    # lijn: donkerblauw linksboven, zwart rechtsonder
            else:
                S[y, x] = blauwtoon(Lm[y, x])               # gemiddelde celhelderheid: glans linksboven blijft
        elif ovaal_oud[y, x] and Z[y, x] in 'PTBK' and (x - 31.25) ** 2 + (y - 35) ** 2 < 10 ** 2:
            S[y, x] = -1                                    # oude ovaalpixel buiten de nieuwe vorm -> bol
# ---- 3. oog: cellen met dekking blauw <= 0.5 in het oogvak; tonen uit Lp
for y in range(20, 26):
    for x in range(21, 28):
        if cov[y, x] <= 0.5 and Lp[y, x] > 0:
            l = Lp[y, x]; S[y, x] = 12 if l >= 230 else 11 if l >= 200 else 10
        elif S1[y, x] in (10, 11, 12):                      # oude oogpixel die nu kop is
            S[y, x] = blauwtoon(Lb[y, x])
# ---- 4. linker voorpootje: dekking >= 0.5, x <= 19, rij 31-37
arm = np.zeros((N, N), bool)
for y in range(31, 38):
    for x in range(14, 20):
        arm[y, x] = cov[y, x] >= 0.3 and bgc[y, x] < 0.7
for y in range(30, 39):
    for x in range(13, 20):
        if arm[y, x]:
            buren_t = [(dy, dx) for dy, dx in N4 if not arm[y + dy, x + dx] and not (x + dx >= 20 and S1[y + dy, x + dx] > 0)]
            if buren_t:
                sx = sum(dx for dy, dx in buren_t); sy = sum(dy for dy, dx in buren_t)
                S[y, x] = 2 if sx + sy < 0 else 1
            else:
                S[y, x] = blauwtoon(Lm[y, x])
        elif S1[y, x] > 0:
            S[y, x] = 0
# ---- 5. bolomtrek linksonder: (40,21) heeft modeldekking 0.5 en maakt een hoek (5-3-1-1-1-1 -> 5-2-2-1-1-1)
S[40, 21] = 0
S[40, 22] = 8                                              # nieuwe randpixel, lichtkant (zoals de rest van die boog)

# ---- 2. bolverloop: modelhelderheid per cel, gemaskeerd gladgestreken (sigma 1 cel), dan 4 tinten
bol = np.zeros((N, N), bool)
for y in range(N):
    for x in range(N):
        if (S[y, x] in (9, 10, 11, 12) and Z[y, x] == 'P' and not (20 <= y <= 25 and 21 <= x <= 27)) or S[y, x] == -1:
            bol[y, x] = True
# Model per ring gladgestreken: L ~ c0 + c1 x + c2 y + c3 (x^2 + y^2) (cirkelvormige paraboloide, kleinste kwadraten)
# -> tintgrenzen zijn cirkelbogen rond het lichtpunt van het model. Drempels zo gekozen dat elke tint
# evenveel pixels krijgt als bij de kale per-pixel-indeling van het model (zelfde verdeling, alleen glad).
yy, xx = np.where(bol & (Lp > 0))
# binnenste ring langs de bollijn telt niet mee in de fit (die is de lichte rand, apart hieronder)
keep = [i for i in range(len(yy)) if not any(S[yy[i] + dy, xx[i] + dx] in (7, 8) for dy, dx in N4)]
yy, xx = yy[keep], xx[keep]
A = np.c_[np.ones(len(yy)), xx, yy, xx ** 2 + yy ** 2]
c, *_ = np.linalg.lstsq(A, Lp[yy, xx], rcond=None)
by, bx = np.where(bol)
F = c[0] + c[1] * bx + c[2] * by + c[3] * (bx ** 2 + by ** 2)
kaal = np.array([12 if l >= 240 else 11 if l >= 223 else 10 if l >= 200 else 9 for l in Lp[by, bx]])
orde = np.argsort(-F); tonen = np.empty(len(F), int); i0 = 0
for t in (12, 11, 10, 9):
    n = (kaal == t).sum(); tonen[orde[i0:i0 + n]] = t; i0 += n
for (y, x), t in zip(zip(by, bx), tonen): S[y, x] = t
cx, cy = -c[1] / (2 * c[3]), -c[2] / (2 * c[3])
print('lichtpunt bol (natief)', round(cx, 2), round(cy, 2), 'aantallen', {t: int((kaal == t).sum()) for t in (12, 11, 10, 9)})
# lichte rand rechts/onder (model: binnenste ring langs de bollijn is daar weer lichter, Lp ~205-240)
for y in range(N):
    for x in range(N):
        if bol[y, x] and (x - 31.25) + (y - 35) > 2 and any(S[y + dy, x + dx] in (7, 8) for dy, dx in N4):
            S[y, x] = 10 if Lp[y, x] < 228 else 11
# eilandjes < 4 px in de bol naar de meest voorkomende bolbuur
for rnd in range(4):
    seen = np.zeros((N, N), bool)
    for y in range(N):
        for x in range(N):
            if not bol[y, x] or seen[y, x]: continue
            c = S[y, x]; st = [(y, x)]; seen[y, x] = 1; cc = []
            while st:
                p = st.pop(); cc.append(p)
                for dy, dx in N4:
                    q = (p[0] + dy, p[1] + dx)
                    if bol[q] and not seen[q] and S[q] == c: seen[q] = 1; st.append(q)
            if len(cc) < 4 and c != 12:
                cnt = Counter(S[p[0] + dy, p[1] + dx] for p in cc for dy, dx in N4 if bol[p[0] + dy, p[1] + dx] and S[p[0] + dy, p[1] + dx] != c)
                if cnt:
                    for p in cc: S[p] = cnt.most_common(1)[0][0]

# ---- uitvoer
out = np.zeros((64, 64), np.uint8)
for y in range(N):
    for x in range(N):
        if 0 <= y + OY < 64 and 0 <= x + OX < 64: out[y + OY, x + OX] = S[y, x]
im = Image.fromarray(out, 'P'); im.putpalette(PAL); im.save('sprite_r2.png', transparency=0)
im.convert('RGB').resize((512, 512), Image.NEAREST).save('sprite_r2_8x.png')
np.save('_bol.npy', bol)
