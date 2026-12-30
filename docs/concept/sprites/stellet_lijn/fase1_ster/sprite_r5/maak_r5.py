# Ronde 5: r4 + Jordi: "In de staart zit nog een rechte lijn bovenop wat niet moet. Het hoofd is ook te rechthoekig".
# Vormen uit de modelcontour op volle resolutie (fit_kop.py -> kop_ellips.json; staartbovenrand gemeten per halve cel).
# Natief-coordinaten; sprite = natief + (-1, +7). Draaien vanuit deze map.
import numpy as np, json
from PIL import Image

OX, OY = -1, 7
d = np.load('../sprite_r2/cellen.npz'); Lm = d['Lm']
r4 = Image.open('../sprite_r4/sprite_r4.png'); PAL = r4.getpalette()
S = np.load('../sprite_r4/_S4.npy').copy(); S4 = S.copy()
Z = np.load('../sprite_r1/_zones.npy')   # 'P' = bol (oogpixels hebben ook bleke tinten maar zone 'E')
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
BOL = (9, 10, 11, 12)
def blauwtoon(l): return 3 if l < 80 else 4 if l < 115 else 5 if l < 150 else 6
log = {}
def zet(zone, y, x, v):
    if S[y, x] != v: log.setdefault(zone, []).append((y, x, int(S[y, x]), int(v))); S[y, x] = v

# ---- 1. staart bovenkant
# Modelbovenrand (rij, per halve cel): x43,5 36,67 | x44 36,80 | x44,5 36,97 | x45 37,07 | x45,5 37,11 | x46 36,64 |
# x46,5 36,55 | x47 36,29 | x47,5 35,96 | x48 35,96 | x48,5 35,76 | x49 35,16.
# r4: x43 rij 36, x44-46 rij 37 (3 recht), x47-48 rij 36, x49 rij 35 -> 1-3-2-1 met een rechte donkere band.
# Cel (36,46) heeft ~0,4 dekking (rand 36,55-36,64) en is het begin van de opgaande bocht -> erbij:
# bovenrand nu 36 | 37 37 | 36 36 36 | 35 = 1-2-3-1, een dal met de opgang naar de punt.
zet('1 staart', 36, 46, 2)
# lijn langs de bovenrand volgt nu de kromming; de cellen onder het opgaande deel worden vlak met modeltint
# (Lm rij 37 x46-48: 94 / 83 / 82 -> 4), zodat er onder de lijn een lichte strook meebuigt i.p.v. een rechte band
for x in (46, 47, 48):
    zet('1 staart', 37, x, blauwtoon(Lm[37, x]))

# ---- 2. kop ronder (ellipsfit op de modelomtrek: midden (23,63; 22,43), halve assen 8,47 x 7,95;
# afwijking per kant <= 0,07 cel). Gerasterd met dekking >= 0,4 geeft de achterkant x 31 in rij 20-24 (5) en dan
# 30-30-29-28 naar de nek; r4 had x 31 in rij 20-26 (7 recht) met een inham in rij 24 (bollijn (24,31) stak de kop in).
# Bovenkant (rij 14 x21-25, dan 2-1-1-1) en voorkant/snuit/oog blijven zoals r4.
# - (24,31): binnen de ellips (modeldekking Lm 130, mengcel) -> kop, randcel tegen de bol = binnenlijn 2
# - (25,31), (26,31), (27,30), (28,29): buiten de ellips -> bol (tint van de bolbuur rechts/onder)
# hoeken ronder (Jordi r4 -> nog 'te rechthoekig'): alleen cellen met lage modeldekking (cov <= 6/9) eraf,
# de cel eronder/ernaast wordt de nieuwe lijn. Boven: rij 14 dekking 0,2 -> top 5 wordt 3 (x22-24),
# daarna 2-2-1 naar voren en 2-2-1 naar achteren. Achter: (20,31) dekking 0,55 eraf -> 3-3 i.p.v. 5 recht.
# (24,31) blijft bollijn 7 zoals r4. Onder: (28,16) dekking 0,65 eraf -> kaak 3-4 i.p.v. 2-5.
for y, x in [(14, 21), (14, 25), (15, 19), (15, 27), (20, 31), (28, 16)]:
    zet('2 kop', y, x, 0)
for y, x in [(15, 21), (15, 25), (16, 19), (16, 27), (24, 30), (25, 30)]:
    zet('2 kop', y, x, 2)
for y, x in [(20, 30), (27, 16)]:
    zet('2 kop', y, x, 1)
for y, x in [(25, 31), (26, 31), (27, 30), (28, 29)]:
    nb = [S[y + dy, x + dx] for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)) if S[y + dy, x + dx] in BOL]
    zet('2 kop', y, x, nb[0] if nb else 10)
# nieuwe neklijn: elke kopcel die nu aan de bol grenst wordt binnenlijn 2 (rij 24-28)
for y in range(24, 29):
    for x in range(24, 32):
        if S[y, x] in (3, 4, 5, 6) and any(S[y + dy, x + dx] in BOL and Z[y + dy, x + dx] == 'P' for dy, dx in N4):
            zet('2 kop', y, x, 2)
# oude lijncellen die nu niet meer aan de bol grenzen: vlak met de tint van de kopbuur links
for y in range(24, 29):
    for x in range(28, 32):
        if S[y, x] == 2 and S4[y, x] == 2 and not any(S[y + dy, x + dx] in BOL + (7, 8, 0) for dy, dx in N4):
            l = [S[y, x - 1], S[y - 1, x]]; l = [v for v in l if v in (3, 4, 5, 6)]
            zet('2 kop', y, x, l[0] if l else 3)

out = np.zeros((64, 64), np.uint8)
for y in range(66):
    for x in range(66):
        if 0 <= y + OY < 64 and 0 <= x + OX < 64: out[y + OY, x + OX] = S[y, x]
im = Image.fromarray(out, 'P'); im.putpalette(PAL); im.save('sprite_r5.png', transparency=0)
im.convert('RGB').resize((512, 512), Image.NEAREST).save('sprite_r5_8x.png')
np.save('_S5.npy', S)
json.dump(log, open('_log.json', 'w'))
for k, v in log.items(): print(k, len(v), v)
for y in range(13, 31): print('%2d' % y, ' '.join('%2d' % S[y, x] if S[y, x] else ' .' for x in range(12, 35)))
for y in range(34, 41): print('%2d' % y, ' '.join('%2d' % S[y, x] if S[y, x] else ' .' for x in range(40, 52)))
