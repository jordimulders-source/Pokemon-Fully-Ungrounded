# Ronde 4: r3 + Jordi's punten (bol rond, minder rechte lijnen, vleugel->bol kleurovergang, staart, kop-deuk, nek) + nopje dij.
# Vormen uit het model op volle resolutie (../sprite_r2/cellen.npz = dekking per natief-cel; cirkel.json = fit op de
# vrije bolomtrek van het model, fit_bol.py). Natief-coordinaten; sprite = natief + (-1, +7). Draaien vanuit deze map.
import numpy as np, json
from PIL import Image

OX, OY = -1, 7
d = np.load('../sprite_r2/cellen.npz'); cov, bgc, Lp, Lm = d['cov'], d['bg'], d['Lp'], d['Lm']
Z = np.load('../sprite_r1/_zones.npy')
r3 = Image.open('../sprite_r3/sprite_r3.png'); PAL = r3.getpalette(); s3 = np.array(r3)
N = 66
S = np.zeros((N, N), int)
for y in range(N):
    for x in range(N):
        if 0 <= y + OY < 64 and 0 <= x + OX < 64: S[y, x] = s3[y + OY, x + OX]
S3 = S.copy()
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
N8 = N4 + ((1, 1), (1, -1), (-1, 1), (-1, -1))
BLAUW = (1, 2, 3, 4, 5, 6); BOL = (9, 10, 11, 12); LIJN = (1, 2)
log = {}
def zet(zone, y, x, v):
    if S[y, x] != v: log.setdefault(zone, []).append((y, x, int(S[y, x]), v)); S[y, x] = v

def herlijn_blauw(zone, y0, y1, x0, x1):
    """Buitenlijn van een blauw onderdeel opnieuw: randcel (4-buur transparant) = 2 lichtkant / 1 schaduwkant;
    een oude randcel die geen rand meer is krijgt de tint van zijn binnenbuur (geen lijn midden in een vlak)."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if S[y, x] not in BLAUW: continue
            t = [(dy, dx) for dy, dx in N8 if S[y + dy, x + dx] == 0]
            t4 = [(dy, dx) for dy, dx in N4 if S[y + dy, x + dx] == 0]
            if t4:
                sx = sum(dx for dy, dx in t); sy = sum(dy for dy, dx in t)
                zet(zone, y, x, 2 if (sx + sy < 0 or (sx + sy == 0 and sy < 0)) else 1)
            elif S3[y, x] in LIJN and S[y, x] in LIJN and any(S3[y + dy, x + dx] == 0 for dy, dx in N4):
                # was buitenrand, nu binnen: tint van de binnenbuur met de meeste vlakkleur
                nb = [S[y + dy, x + dx] for dy, dx in N8 if S[y + dy, x + dx] in (3, 4, 5, 6)]
                if nb: zet(zone, y, x, max(set(nb), key=nb.count))

# ---- 5. kop: deuk/inham t.o.v. het model vullen (dekking per cel uit het model)
# bovenkant: model-bovenrand op rij 14,55 (dekking rij 14 x21-25: 0,42-0,48) en rij 15 x19 (0,79) / x27 (0,62):
# in r1 waren (15,19)/(15,27) weggehaald -> plat/ingedeukt. Achterhoofd rechts: (18,30) 0,62 (r3 springt daar 1 px in).
# voorhoofd boven de snuit: (20,15) 0,40 (inham tussen snuit en voorhoofd).
for y, x in [(14, 21), (14, 22), (14, 23), (14, 24), (14, 25), (15, 19), (15, 27), (18, 30), (20, 15)]:
    nb = [S[y + dy, x + dx] for dy, dx in N4 if S[y + dy, x + dx] in (3, 4, 5, 6)]
    zet('5 kop', y, x, max(set(nb), key=nb.count) if nb else 4)
for y, x in [(15, 21), (15, 22), (15, 23), (15, 24), (15, 25)]:   # oude bovenlijn wordt vlak: tint van eronder
    zet('5 kop', y, x, S[y + 1, x] if S[y + 1, x] in (3, 4, 5, 6) else 4)
herlijn_blauw('5 kop', 13, 24, 12, 32)

# ---- 6. nek: kop loopt rechtsonder schuin in de bol (model: onderrand kop rij 26 x31 -> 27,5 x29-30 -> 28,5 x26-28 -> 29,5 x22-25).
# (27,30) Lm 123 en (29,26) Lm 167 = mengcellen kop/bol -> kop. Daarna binnenlijn (2) op elke kopcel die aan de bol grenst.
zet('6 nek', 27, 30, 3); zet('6 nek', 29, 26, 3)
for y in range(25, 30):
    for x in range(22, 32):
        if S[y, x] in (3, 4, 5, 6) and any(S[y + dy, x + dx] in BOL and Z[y + dy, x + dx] == 'P' for dy, dx in N4):
            zet('6 nek', y, x, 2)
# de kaaklijn loopt in het model van rij 28 (x16-21) naar rij 29 (x22-25): (28,22)/(28,23) waren een tweede lijn
# boven de nieuwe onderlijn (2 px dik) -> vlak; (28,21) grenst aan de bol -> binnenlijn
zet('6 nek', 28, 22, 3); zet('6 nek', 28, 23, 3); zet('6 nek', 28, 21, 2)

# ---- 1. bol: een nette cirkel. Fit op de vrije modelomtrek: midden (31,78; 35,34) R 11,45 (buitenrand).
# Gerasterd met midden (31,5; 35,5) R 11,3 (0,28/0,16 cel verschoven): symmetrisch 23x23, curvepatroon
# 1-1-1-1-1-1-3-5-3-1-... per kwart, kolommen 20-42 en rijen 24-46 = model 20,33-43,23 / 23,89-46,79.
CX, CY, R = 31.5, 35.5, 11.3
def hoek(y, x): return np.degrees(np.arctan2(y + .5 - CY, x + .5 - CX))
def binnen(y, x): return np.hypot(x + .5 - CX, y + .5 - CY) < R
def vrij(y, x):
    a = hoek(y, x)
    return (-35 <= a <= 12) or a >= 95 or a <= -145
mag = lambda y, x: S[y, x] in (0, 7, 8) + BOL and Z[y, x] not in 'WVE'
boog = []
for y in range(20, 50):
    for x in range(16, 47):
        dd = np.hypot(x + .5 - CX, y + .5 - CY)
        if 9 < dd < 13 and vrij(y, x) and mag(y, x):
            boog.append((y, x))
for y, x in boog:
    rand0 = any(S[y + dy, x + dx] == 0 for dy, dx in N4)
    if binnen(y, x) and S[y, x] == 0 and any(S[y + dy, x + dx] in BOL + (7, 8) for dy, dx in N4):
        zet('1 bolomtrek', y, x, 9)            # tint volgt hieronder
    elif not binnen(y, x) and S[y, x] != 0 and rand0 and all(S[y + dy, x + dx] in (0, 7, 8) + BOL for dy, dx in N4):
        zet('1 bolomtrek', y, x, 0)
for y, x in boog:
    if not binnen(y, x) or S[y, x] == 0: continue
    if any(S[y + dy, x + dx] == 0 for dy, dx in N4):
        nx, ny = x + .5 - CX, y + .5 - CY
        zet('1 bolomtrek', y, x, 8 if (-nx - ny) > 0 else 7)
    elif S[y, x] in (7, 8) and all(S[y + dy, x + dx] in BOL + (7, 8) for dy, dx in N4):
        # oude lijn die nu binnen ligt: tint van de buur richting het midden
        nx, ny = CX - (x + .5), CY - (y + .5); n = np.hypot(nx, ny)
        zet('1 bolomtrek', y, x, S[y + int(round(ny / n)), x + int(round(nx / n))] if S[y + int(round(ny / n)), x + int(round(nx / n))] in BOL else 10)
# nieuwe binnencellen: tint van de buur richting het midden
for y, x in boog:
    if S[y, x] == 9 and S3[y, x] == 0:
        nx, ny = CX - (x + .5), CY - (y + .5); n = np.hypot(nx, ny)
        v = S[y + int(round(ny / n)), x + int(round(nx / n))]
        if v in BOL: zet('1 bolomtrek', y, x, v)

# randverloop rechts evenwijdig aan de (nu ronde) omtrek: euclidische afstand tot de rechter bollijn
# (model rij 33: d1 206 -> 10, d2-d3 176/177 -> 9, d4 206 -> 10)
lijnR = [(y, x) for y in range(26, 40) for x in range(36, 44) if S[y, x] == 7 and -50 <= hoek(y, x) <= 15]
for y in range(26, 40):
    for x in range(34, 43):
        if S[y, x] in BOL and -50 <= hoek(y, x) <= 25 and Z[y, x] == 'P':
            dmin = min(np.hypot(y - a, x - b) for a, b in lijnR)
            t = 10 if dmin < 1.2 else 9 if dmin < 3.2 else 10 if dmin < 4.2 else None
            if t: zet('1 bolomtrek (randverloop)', y, x, t)

# ---- 3. onderkant vleugel -> bol: geleidelijk (model Lp rij 28-29 van bol naar vlies: 170 -> 196 -> 210 -> 230 -> 242).
# Tussentint 10 (bleek ijsblauw, ligt tussen vlies 14 en ijsblauw 9 in): vliescellen die aan de bol raken en
# bolcellen (9) die aan het vlies raken -> 10, zodat 14 -> 10 -> 9 zonder harde band.
paren = []
for y in range(24, 32):
    for x in range(35, 46):
        if S[y, x] in (13, 14) and any(S[y + dy, x + dx] in BOL and Z[y + dy, x + dx] == 'P' for dy, dx in N8): paren.append((y, x))
        elif S[y, x] == 9 and Z[y, x] == 'P' and any(S[y + dy, x + dx] in (13, 14) for dy, dx in N8): paren.append((y, x))
for y, x in paren: zet('3 vleugel->bol', y, x, 10)
# (30,42) is sinds r3 een vliescel op de buitenrand (onder is transparant): open lichte rand -> vliesrand schaduwkant (3)
zet('3 vleugel->bol', 30, 42, 3)
# ---- 4. staart: kromming uit het model (bovenrand zakt bij x45 en loopt op naar de punt; onderrand)
# (36,43) dekking 0,55, (36,47) 0,73 (in r1 als AA weggehaald), (43,43) 0,50.
for y, x in [(36, 43), (36, 47), (43, 43)]:
    zet('4 staart', y, x, 3)
herlijn_blauw('4 staart', 34, 44, 42, 51)

# ---- keurder: nopje (39,37) bovenop de dij -> bol (model: Lp 134, dekking 0,7 is de dijlijn die in rij 40 al staat)
zet('dij-nopje', 39, 37, 9)
for x in (35, 36, 37, 38):
    if S[40, x] in (3, 4, 5, 6): zet('dij-nopje', 40, x, 2)

# ---- uitvoer
out = np.zeros((64, 64), np.uint8)
for y in range(N):
    for x in range(N):
        if 0 <= y + OY < 64 and 0 <= x + OX < 64: out[y + OY, x + OX] = S[y, x]
im = Image.fromarray(out, 'P'); im.putpalette(PAL); im.save('sprite_r4.png', transparency=0)
im.convert('RGB').resize((512, 512), Image.NEAREST).save('sprite_r4_8x.png')
np.save('_S4.npy', S)
json.dump({k: [list(map(int, t)) for t in v] for k, v in log.items()}, open('_log.json', 'w'))
for k, v in log.items(): print(k, len(v))
