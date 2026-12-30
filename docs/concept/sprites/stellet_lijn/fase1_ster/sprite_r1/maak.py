# Sprite r1 fase 1 ster-lijn: natief.png OVERNEMEN en technisch opschonen (niet hertekenen).
# Draaien vanuit deze map: python3 maak.py
import numpy as np
from PIL import Image
from collections import deque, Counter

a = np.asarray(Image.open('natief.png').convert('RGB')).astype(int)
H, W, _ = a.shape
R, G, B = a[..., 0], a[..., 1], a[..., 2]
L = 0.3 * R + 0.59 * G + 0.11 * B
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
N8 = N4 + ((1, 1), (1, -1), (-1, 1), (-1, -1))

# ---- 1. masker: achtergrond = vanaf de rand bereikbaar en (bijna) puur wit
bgl = a.min(2) >= 248
bg = np.zeros((H, W), bool); q = deque([(0, 0)]); bg[0, 0] = 1
while q:
    y, x = q.popleft()
    for dy, dx in N4:
        yy, xx = y + dy, x + dx
        if 0 <= yy < H and 0 <= xx < W and not bg[yy, xx] and bgl[yy, xx]:
            bg[yy, xx] = 1; q.append((yy, xx))
m0 = ~bg

# ---- 2. zones (positie + kleur van het model)
def inbol(y, x): return (x - 31.25) ** 2 + (y - 35) ** 2 <= 11.6 ** 2
def cls(y, x):
    r, g, b = a[y, x]; l = L[y, x]
    if l < 45: return 'K'
    if x >= 36 and y <= 31 and not inbol(y, x):
        return 'V' if g < 150 else 'W'          # vleugel: blauwe voorrand / vlies
    if 20 <= y <= 24 and 21 <= x <= 26 and g >= 170: return 'E'  # oog
    if r < 110 and b - g < 45 and g > 80 and b - r < 110: return 'T'  # lijn van de bol
    if inbol(y, x) and g >= 150: return 'P'   # lichte bolrand, ook als hij blauwig is
    if g < 150 or b - g >= 42: return 'B'      # diep blauw (kop, poten, staart, ovaal)
    if y <= 28 and x <= 30: return 'B'          # glans op de kop
    return 'P'                                  # bol
Z = np.full((H, W), '.')
for y in range(H):
    for x in range(W):
        if m0[y, x]: Z[y, x] = cls(y, x)
for it in range(3):  # glanspixels in blauwe delen (omringd door blauw) horen bij blauw
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if Z[y, x] == 'P' and sum(Z[y + dy, x + dx] in 'BK' for dy, dx in N4) >= 3:
                Z[y, x] = 'B'

# anti-aliasranden: lichte P-pixels aan de buitenrand zonder bol-buur = witte AA van de achtergrond
removed_aa = []
for y in range(1, H - 1):
    for x in range(1, W - 1):
        if Z[y, x] == 'P' and any(Z[y + dy, x + dx] == '.' for dy, dx in N4):
            if not any(Z[y + dy, x + dx] in 'PTE' for dy, dx in N4):
                Z[y, x] = '.'; removed_aa.append((y, x))
# kop: rond houden (Jordi: "ronde vormen rond blijven") - bovenste rij 9 px recht -> hoeken eraf
removed_rond = [(15, 19), (15, 27)]
for y, x in removed_rond: Z[y, x] = '.'

m = Z != '.'
# ---- 3. palet
PAL = [
    (255, 0, 255),    # 0 transparant
    (16, 18, 44),     # 1 K  buitenlijn schaduwkant
    (28, 44, 108),    # 2 D  binnenlijn / selout blauw
    (40, 72, 160),    # 3 B4 blauw schaduw
    (52, 100, 200),   # 4 B3 blauw midden
    (84, 136, 226),   # 5 B2 blauw licht
    (150, 186, 240),  # 6 B1 glans blauw
    (40, 84, 116),    # 7 bol-lijn schaduwkant (donker teal)
    (92, 150, 186),   # 8 bol-selout lichtkant
    (146, 204, 236),  # 9 W3 ijsblauw rand
    (192, 230, 248),  # 10 W2 bleek ijsblauw
    (228, 245, 252),  # 11 W1
    (252, 254, 255),  # 12 W0 wit/gloed
    (180, 206, 244),  # 13 vlies midden (lavendelblauw)
    (218, 232, 252),  # 14 vlies licht
]
GLANS = {6, 12}
S = np.zeros((H, W), int)

# vlies: tintgebied uit het model, eerst 3x3-mediaan (sterlichtruis/twinkels weg; Jordi: binnenkant mag afwijken)
Lw = L.copy()
for y in range(H):
    for x in range(W):
        if Z[y, x] == 'W':
            v = [L[y + dy, x + dx] for dy in (-2, -1, 0, 1, 2) for dx in (-2, -1, 0, 1, 2) if 0 <= y + dy < H and 0 <= x + dx < W and Z[y + dy, x + dx] == 'W']
            Lw[y, x] = np.median(v)

for y in range(H):
    for x in range(W):
        z, l = Z[y, x], L[y, x]
        if z == '.': continue
        if z == 'K': S[y, x] = 2
        elif z in 'BV':
            S[y, x] = 3 if l < 80 else 4 if l < 115 else 5 if l < 150 else 6
        elif z == 'T': S[y, x] = 7
        elif z == 'P':
            S[y, x] = 9 if l < 200 else 10 if l < 228 else 11 if l < 246 else 12
        elif z == 'E':
            S[y, x] = 10 if l < 215 else 11 if l < 235 else 12
        elif z == 'W':
            S[y, x] = 9 if Lw[y, x] < 200 else 13 if Lw[y, x] < 218 else 14

# ---- 4. kleine tintvlakjes (<3 px) opruimen binnen dezelfde zone (glans blijft)
def comps(S, keep):
    seen = np.zeros_like(S, bool); out = []
    for y in range(H):
        for x in range(W):
            if seen[y, x] or S[y, x] == 0: continue
            c = S[y, x]; st = [(y, x)]; seen[y, x] = 1; cc = []
            while st:
                p = st.pop(); cc.append(p)
                for dy, dx in N4:
                    yy, xx = p[0] + dy, p[1] + dx
                    if 0 <= yy < H and 0 <= xx < W and not seen[yy, xx] and S[yy, xx] == c:
                        seen[yy, xx] = 1; st.append((yy, xx))
            out.append((c, cc))
    return out
for rnd in range(3):
    for c, cc in comps(S, None):
        if len(cc) >= 3 or c in GLANS or c in (2, 7): continue
        zc = {Z[y, x] in 'BV' for y, x in cc}
        cnt = Counter()
        for y, x in cc:
            for dy, dx in N4:
                yy, xx = y + dy, x + dx
                n = S[yy, xx]
                if n and n != c and n not in (2, 7) and ((Z[yy, xx] in 'BV') in zc):
                    cnt[n] += 1
        if cnt:
            for y, x in cc: S[y, x] = cnt.most_common(1)[0][0]

# ---- 5. buitenlijn: elke maskerpixel die aan transparant grenst (4-buren)
edge = np.zeros((H, W), bool); side = np.zeros((H, W))
for y in range(1, H - 1):
    for x in range(1, W - 1):
        if not m[y, x]: continue
        if any(not m[y + dy, x + dx] for dy, dx in N4):
            edge[y, x] = 1
            sx = sum(dx for dy, dx in N8 if not m[y + dy, x + dx])
            sy = sum(dy for dy, dx in N8 if not m[y + dy, x + dx])
            side[y, x] = sx + sy           # <0 = naar linksboven = lichtkant
# afvlakken langs de rand (geen om-en-om): gemiddelde over 8-buren op de rand
side2 = side.copy()
for y in range(1, H - 1):
    for x in range(1, W - 1):
        if edge[y, x]:
            v = [side[y + dy, x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if edge[y + dy, x + dx]]
            side2[y, x] = np.mean(v)
for y in range(H):
    for x in range(W):
        if not edge[y, x]: continue
        light = side2[y, x] < -0.3
        if Z[y, x] in 'PT':   # bol: licht/donker uit de hoek t.o.v. het bolmidden (een boog per kant, geen om-en-om)
            nx, ny = x - 31.25, y - 35
            S[y, x] = 8 if (-nx - ny) / max(1e-6, (nx * nx + ny * ny) ** .5) > 0.0 else 7
        elif Z[y, x] == 'W':
            S[y, x] = 5 if light else 3       # lichtblauwe/blauwe rand om het vlies
        else:
            S[y, x] = 2 if light else 1

# ---- 5b. tweede opruimronde na de lijnen: losse vulpixels (<3 px, geen lijn/glans) naar de meest voorkomende vulbuur
FILL = {3, 4, 5, 9, 10, 11, 13, 14}
for rnd in range(3):
    for c, cc in comps(S, None):
        if len(cc) >= 3 or c not in FILL: continue
        if all(edge[y, x] for y, x in cc): continue   # randpixels (selout) blijven
        blauw = Z[cc[0]] in 'BVK'
        cnt = Counter()
        for y, x in cc:
            for dy, dx in N8:
                yy, xx = y + dy, x + dx
                n = S[yy, xx]
                if n in FILL and n != c and not edge[yy, xx] and ((Z[yy, xx] in 'BVK') == blauw):
                    cnt[n] += 1
        if cnt:
            for y, x in cc: S[y, x] = cnt.most_common(1)[0][0]

# ---- 6. plaatsen op 64x64
ys, xs = np.where(m)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
out = np.zeros((64, 64), np.uint8)
ox = 32 - (x0 + x1 + 1) // 2
oy = 56 - y1
out[ys + oy, xs + ox] = S[ys, xs]
im = Image.fromarray(out, 'P')
flat = [c for p in PAL for c in p] + [0] * (768 - 3 * len(PAL))
im.putpalette(flat)
im.save('sprite_r1.png', transparency=0)
im.convert('RGB').resize((512, 512), Image.NEAREST).save('sprite_r1_8x.png')
np.save('_zones.npy', Z)
with open('normal.pal', 'w') as f:
    f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % p for p in PAL + [(0, 0, 0)] * (16 - len(PAL))))
print('bbox natief', x0, x1, y0, y1, 'offset', ox, oy, 'AA weg', removed_aa, 'rond weg', removed_rond)
print('kleuren gebruikt', sorted(set(out.flatten().tolist())))
