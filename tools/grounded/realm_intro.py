#!/usr/bin/env python3
"""Fully Ungrounded: art voor de drie gevechtsintro's van het Realm Trio (src/data/realm_intro.h).

Kunturay = boven de wolken (B_TRANSITION_KUNTURAY), Pumakay = de kale mijn die weer bos wordt (B_TRANSITION_PUMAKAY),
Yakuray = de diepte (B_TRANSITION_YAKURAY). De drie zelf zijn de gekozen Gemini-modellen, X
Uitvoer: graphics/battle_transitions/realm_*.png + *_map.bin en src/data/realm_intro_pal.h.
Gebruik: python3.11 tools/grounded/realm_intro.py"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamallpa_intro import noise, clean, ridge, grad, mix, light, rgb15, save_sheet, BAYER, REPO, OUT

W = 256
SPR = os.path.join(REPO, 'docs/concept/sprites')


def grid(h, w=W):
    y, x = np.mgrid[0:h, 0:w]
    return y, x, BAYER[y % 4, x % 4]


# ---------------------------------------------------------------- de modellen
def silhouette(path, w, h, ghost=False):
    """Omtrek van een gekozen Gemini-model (volle 1024 pixels, niets getekend), verkleind tot w x h."""
    from PIL import ImageDraw, ImageFilter
    ff = Image.open(os.path.join(SPR, path)).convert('RGB')
    rgb = np.array(ff)
    n = ff.size[0]
    for x in range(0, n, 32):                          # achtergrond = alles wat vanaf de rand bereikbaar is
        for pt in ((x, 0), (x, n - 1), (0, x), (n - 1, x)):
            if min(ff.getpixel(pt)) > 225:
                ImageDraw.floodfill(ff, pt, (255, 0, 255), thresh=40)
    m = (np.array(ff) != (255, 0, 255)).any(2)
    if ghost:                                          # Yakuray: ingesloten wit en zijn spookvlam (licht werpt geen schaduw) eruit
        m[n * 4 // 10:] &= rgb[n * 4 // 10:].min(2) < 236
        m[:, n * 74 // 100:] &= rgb[:, n * 74 // 100:, 1] < 135
        b = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9)).convert('RGB')
        ImageDraw.floodfill(b, (n * 45 // 100, n * 80 // 100), (255, 0, 0))   # alleen wat aan het lijf vastzit
        m = np.array(b)[..., 1] == 0
        m &= np.array(b)[..., 0] > 0
    ys, xs = np.where(m)
    print(path, 'verhouding', round((xs.max() - xs.min() + 1) / (ys.max() - ys.min() + 1), 3), 'gebruikt', round(w / h, 3))
    im = Image.fromarray((m[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8))
    return (np.array(im.resize((w, h), Image.BOX)) > 127).astype(int)


def make_flame():
    """Vlam 32x64, 8 standen die rondlopen: een taps toelopende gloed waar ruis doorheen omhoog trekt (niets getekend)."""
    y, x = np.mgrid[0:64, 0:32].astype(float)
    r = np.random.default_rng(4)
    big = np.zeros((64, 32))
    for cell, amp in ((16, .55), (8, .45)):            # ruis die in de hoogte rondloopt
        g = r.random((64 // cell, 32 // cell + 2))
        gy, gx = y / cell, x / cell
        iy, ix = gy.astype(int), gx.astype(int)
        fy, fx = gy - iy, gx - ix
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        G = lambda a, b: g[a % g.shape[0], b]
        big += amp * ((G(iy, ix) * (1 - fx) + G(iy, ix + 1) * fx) * (1 - fy) + (G(iy + 1, ix) * (1 - fx) + G(iy + 1, ix + 1) * fx) * fy)
    out = []
    for f in range(8):
        n = np.roll(big, -f * 8, 0)
        up = np.minimum(1, (63 - y) / 56)                             # 0 onder, 1 boven
        sway = 3.0 * np.sin(f * np.pi / 4 + up * 4) * up
        half = 11.5 * (1 - up) ** .75 * (.55 + .45 * np.minimum(1, up * 7))
        body = 1 - np.abs(x - 15.5 - sway) / np.maximum(half + 2, .1)
        v = body * 1.25 - up * .55 - (n - .35) * (.5 + 1.5 * up)
        v[:3] = -1
        out.append(np.where(v > .62, 1, np.where(v > .42, 2, np.where(v > .24, 3, np.where(v > .08, 4, np.where(v > -.03, 5, 0))))))
    return out


def blocks_of(cols, rws):
    """(x, y, breed, hoog); buren overlappen 1 pixel, zodat er bij het schalen geen naden ontstaan"""
    return [(x, y, w, h) for y, h in rws for x, w in cols]


def save_blocks(img, bl, name):
    big = np.pad(img, 80)
    save_sheet([big[80 + y + a:88 + y + a, 80 + x + b:88 + x + b] for x, y, w, h in bl for a in range(0, h, 8) for b in range(0, w, 8)],
               f'{OUT}/realm_{name}.png')


def compose(ls):
    """lagen (beeld, palet, dx, dy, rondlopend) op elkaar, 240x160 RGB"""
    a = np.zeros((160, 240, 3))
    for img, pal, dx, dy, wrap in ls:
        pp = np.array(([(0, 0, 0)] + [tuple(c) for c in pal] + [(0, 0, 0)] * 16)[:16], float)
        for yy in range(160):
            if 0 <= yy - dy < img.shape[0]:
                xs = np.arange(240) - dx
                row = img[yy - dy, xs % img.shape[1]] if wrap else np.where((xs >= 0) & (xs < img.shape[1]), img[yy - dy, np.clip(xs, 0, img.shape[1] - 1)], 0)
                a[yy][row > 0] = pp[row[row > 0]]
    return a


def cast(a, sil, x, y, col, k):
    """schaduw met deklaag k op het beeld"""
    for yy in range(sil.shape[0]):
        for xx in range(sil.shape[1]):
            if sil[yy, xx] and 0 <= y + yy < 160 and 0 <= x + xx < 240:
                a[y + yy, x + xx] = a[y + yy, x + xx] * (1 - k) + np.array(col, float) * k
    return a


def save_still(a, name, P):
    """slotbeeld voor de inzoom: bitmap van 240x160 met 256 kleuren (mode 4), als rij van 600 'tiles' in geheugenvolgorde"""
    q = (np.round(a / 255 * 31)).astype(int)
    key = q[..., 0] | q[..., 1] << 5 | q[..., 2] << 10
    cols, inv = np.unique(key, return_inverse=True)
    print(name, 'slotbeeld', len(cols), 'kleuren')
    if len(cols) > 255:
        c = np.stack([cols & 31, cols >> 5 & 31, cols >> 10 & 31], 1).astype(float)
        cnt = np.bincount(inv.ravel())
        keep = np.argsort(-cnt)[:255]
        near = ((c[:, None] - c[keep][None]) ** 2).sum(2).argmin(1)
        inv, cols = near[inv], cols[keep]
    idx = (inv.reshape(-1) + 1).astype(np.uint8)
    sheet = np.concatenate([idx[k * 64:k * 64 + 64].reshape(8, 8) for k in range(600)])
    im = Image.fromarray(sheet, 'P')
    im.putpalette(sum([[int(c & 31) * 8, int(c >> 5 & 31) * 8, int(c >> 10 & 31) * 8] for c in np.concatenate([[0], cols])], []) + [0] * 3 * (255 - len(cols)))
    im.save(f'{OUT}/realm_{name}_still.png')
    P[name] = np.concatenate([[0], cols, np.zeros(255 - len(cols), int)])


# ---------------------------------------------------------------- bolle vormen (wolken, rook, boomkruinen)
def puffs(h, circles, tones, base, seed, wrap=True, img=None, light_=(-.45, -.75, .5), rough=.35, dark=.82):
    """cirkels (x, y, r) van achter naar voren; elke bol krijgt `tones` tinten (base = lichtst)."""
    y, x = np.mgrid[0:h, 0:W]
    n = noise((h, W), 7, seed, True)
    n2 = noise((h, W), 3.5, seed + 1, True)
    img = np.zeros((h, W), int) if img is None else img
    L = np.array(light_) / np.linalg.norm(light_)
    for cx, cy, r in circles:
        dx = (x - cx + W / 2) % W - W / 2 if wrap else x - cx
        dy = y - cy
        rr = r * (1 + (n - .5) * rough)
        d2 = (dx * dx + dy * dy) / (rr * rr)
        m = d2 < 1
        nz = np.sqrt(np.clip(1 - d2, 0, 1))
        s = (dx / rr * L[0] + dy / rr * L[1] + nz * L[2]) + (n2 - .5) * .22
        k = np.clip(np.floor((dark - s) / 1.25 * tones), 0, tones - 1).astype(int)
        img[m] = base + k[m]
    return img


# ================================================================ KUNTURAY: Hanan Pacha, boven de wolken
SUN = (124, 62)


def kun_sky():
    y, x, b = grid(160)
    r = np.hypot(x - SUN[0], (y - SUN[1]))
    a = np.arctan2(y - SUN[1], x - SUN[0])
    ray = ((a * 12 / np.pi + .3 * np.sin(a * 5)) % 2) < .8 + .15 * np.sin(a * 7)   # stralen: eigen kleuren, pas later zichtbaar
    lev = np.clip(np.floor((r - 30) / 24.0 + b * .9), 0, 5).astype(int)
    img = np.where(ray, 9 + lev, 3 + lev)
    img[r < 30] = 2
    img[r < 27.5 - b * 3] = 1
    img[y >= 126] = 8
    return img


def kun_sea():
    """Wolkenzee tot aan de horizon (y 88), naar voren steeds groter; loopt rond op 256 breed."""
    r = np.random.default_rng(31)
    c = []
    y = 94.0
    while y < 236:
        s = 4 + min(y - 90, 60) * .26
        for k in range(int(W / (s * 1.15)) + 1):
            c.append((k * s * 1.15 + r.uniform(-s, s) * .5, y + r.uniform(-.35, .35) * s, s * r.uniform(.8, 1.35)))
        y += s * .62
    img = puffs(224, c, 5, 1, 41, light_=(-.35, -.9, .25), dark=1.0)
    m = np.mgrid[0:224, 0:W][0] > 118
    img[(img == 0) & m] = 4
    return clean(img)


def kun_smoke():
    """Rookmuur (160 hoog, rijen eronder leeg: hij mag tot 96 px zakken); de bovenste 34 px zijn leeg."""
    r = np.random.default_rng(77)
    c = []
    for y0 in np.arange(62, 185, 8):
        for k in range(9):
            c.append((k * 29 + r.uniform(-12, 12), y0 + 10 * np.sin(k * 1.4) + r.uniform(-7, 7), r.uniform(12, 25)))
    img = puffs(160, c, 5, 1, 61, rough=.5, dark=.95)
    img[110:][img[110:] == 0] = 4
    img[:34] = 0
    return clean(img)


def kun_front():
    r = np.random.default_rng(5)
    c = []
    for y0, s, n in ((142, 13, 11), (149, 17, 8), (161, 22, 7), (180, 24, 7), (200, 24, 7), (220, 24, 7)):
        for k in range(n):
            c.append((k * W / n + r.uniform(-8, 8), y0 + r.uniform(-5, 5), s * r.uniform(.8, 1.2)))
    img = puffs(224, c, 5, 1, 51, light_=(-.35, -.9, .25), dark=1.0)
    img[150:][img[150:] == 0] = 3
    return clean(img)


# ================================================================ PUMAKAY: Kay Pacha, de mijn wordt weer bos
def pum_sky():
    y, x, b = grid(160)
    img = 1 + np.clip(np.floor(y / 104 * 7 + (noise((160, W), 36, 3) - .5) * .6 + b * .95), 0, 7).astype(int)
    r = np.random.default_rng(8)
    for _ in range(80):
        sx, sy = r.integers(0, 240), int(r.random() ** 1.2 * 80)
        img[sy, sx] = 9 + int(r.integers(0, 2))
    d = np.hypot(x - 196, y - 32)                      # de maan
    img[d < 15] = 12
    img[(d < 14) & (np.hypot(x - 193, y - 29) < 12)] = 11
    for cx, cy, cr in ((192, 27, 3.2), (200, 35, 2.4), (190, 38, 1.8), (203, 27, 1.6)):
        img[np.hypot(x - cx, y - cy) < cr] = 12
    for lay, (seed, base, amp) in enumerate(((13, 104, 44), (71, 112, 30))):
        t = ridge(seed, base, amp, ((44, 1.0), (19, .5), (7, .16)))
        for k in range(W):
            img[int(t[k]):, k] = 13 + lay
    return img


def fg_y(x):
    return 116 + 3 * np.sin(x / 31.0) + 2 * np.sin(x / 13.0 + 1)


def pum_mine():
    """Afgegraven land: terrassen van een open mijn, scheuren, stronken. 1-3 vlak, 4-6 wand, 7-8 scheur, 9-12 hout."""
    y, x, b = grid(160)
    img = np.zeros((160, W), int)
    n, n2 = noise((160, W), 13, 14), noise((160, W), 5, 15)
    # achterste terrassen: twee afgegraven hellingen met een put ertussen
    for k in range(9):
        off = k * 6.4
        for sx in range(W):
            side = abs(sx - 126 + 9 * np.sin(k * 1.7)) / 128
            t = 74 + off + 34 * (1 - min(1, side * 1.25)) ** .8 - (8 - k) * side * 2.4 + 3 * np.sin(sx / 17 + k) + (n[60 + k, sx] - .5) * 5
            t = int(round(t))
            if t >= 160:
                continue
            img[t:t + 3, sx] = 1 if side > .25 or k > 5 else 2
            img[t + 3:160, sx] = 5
            for j in range(3, 14):
                if t + j < 160:
                    g = n2[t + j, sx] + (.18 if (sx + int(3 * n[t + j, sx])) % 9 < 3 else 0)
                    img[t + j, sx] = 4 if g > .72 else 6 if g < .42 else 5
    for sx in range(W):                                # de grond waarop hij staat
        t = int(fg_y(sx))
        img[t:t + 2, sx] = 1
        for j in range(t + 2, 160):
            v = n[j, sx] * .7 + n2[j, sx] * .5 - (j - t) * .006
            img[j, sx] = 1 if v > .82 else 2 if v > .5 else 3
    r = np.random.default_rng(19)
    for _ in range(26):                                # droogtescheuren
        px, py = float(r.integers(0, 250)), float(r.integers(124, 158))
        a = r.choice([0, np.pi]) + r.normal(0, .4)
        for _ in range(int(r.integers(8, 26))):
            a += r.normal(0, .5)
            px, py = px + np.cos(a), py + np.sin(a) * .5
            if 120 < py < 159 and 0 <= px < W - 1:
                img[int(py), int(px)] = 8
                img[int(py) + 1, int(px)] = 1
    for sx, sy, w, h in ((28, 132, 17, 13), (212, 128, 15, 12), (186, 146, 22, 15), (58, 150, 20, 12), (236, 150, 18, 17), (8, 148, 14, 14),
                         (92, 113, 9, 7), (166, 113, 8, 7), (232, 114, 9, 8), (46, 112, 8, 7)):   # stronken (voet y = sy)
        for j in range(-h, 4):
            half = w / 2 + (max(0, j + 2) * 1.3) + (.6 if j < -h + 2 else 0)
            for i in range(int(-half - 2), int(half + 3)):
                if abs(i) > half + (j > 0) * 1.5 * np.sin(i * 1.7):
                    continue
                X, Y = sx + i, sy + j
                if not (0 <= X < W and 0 <= Y < 160):
                    continue
                f = i / half
                img[Y, X] = 12 if abs(i) > half - 1 else 10 if f < -.25 else 11 if (i * 3 + j) % 7 else 12
        for j in range(-h - 3, -h + 3):                # zaagvlak met jaarringen
            for i in range(-w // 2, w // 2 + 1):
                e = (i / (w / 2)) ** 2 + ((j + h) / 3.0) ** 2
                X, Y = sx + i, sy + j
                if e <= 1 and 0 <= X < W and 0 <= Y < 160:
                    img[Y, X] = 12 if e > .82 else 9 if int(np.sqrt(e) * w / 4) % 2 == 0 else 10
    return img


def frond(img, x, y, length, ang, c, curl=.045, leaf=6):
    """varenblad: nerf met deelblaadjes"""
    px, py, a = float(x), float(y), ang
    for i in range(length):
        k = 1 - i / length
        ll = leaf * (k ** .7) * min(1, (i + 2) / 6)
        for s in (-1, 1):
            if i % 2 == 0:
                for j in range(int(ll)):
                    lx, ly = px + np.cos(a + s * 1.15) * j, py + np.sin(a + s * 1.15) * j + j * .12
                    if 0 <= int(ly) < img.shape[0]:
                        img[int(ly), int(lx) % W] = c if s < 0 else c + 1
        if 0 <= int(py) < img.shape[0]:
            img[int(py), int(px) % W] = c + 1
        px, py = px + np.cos(a), py + np.sin(a)
        a += curl if np.cos(a) > 0 else -curl


def pum_forest():
    """Het bos dat terugkomt. 1-5 kruin, 6-8 stam, 9-11 grond en mos, 12-13 varen, 14-15 bloem."""
    r = np.random.default_rng(23)
    img = np.zeros((160, W), int)
    n = noise((160, W), 9, 24, True)

    def trunk(tx, top, foot, w, lianas=True):
        for yy in range(top, foot + 4):
            hw = w / 2 + max(0, yy - foot + 9) ** 1.6 * .10 + .8 * np.sin(yy * .16 + tx)
            c = tx + 2.5 * np.sin(yy / 23 + tx)
            for X in range(int(c - hw), int(c + hw) + 1):
                f = (X - c) / hw
                img[min(yy, 159), X % W] = 6 if f < -.35 else 7 if f < .4 else 8
                if (X * 5 + yy // 3) % 11 == 0:
                    img[min(yy, 159), X % W] = 8
    # achterste rij: donkere kruinen
    back = [(k * 26 + r.uniform(-8, 8), r.uniform(66, 82), r.uniform(13, 20)) for k in range(10)]
    img = puffs(160, back + [(x + 9, y + 15, s) for x, y, s in back], 2, 4, 25, img=img, rough=.6)
    for X in range(W):
        img[92:int(fg_y(X)), X] = np.where(noise((160, W), 6, 26)[92:int(fg_y(X)), X] > .56, 4, 5)
    for tx, top, w in ((18, 40, 10), (60, 60, 6), (186, 58, 7), (222, 36, 11), (246, 60, 6), (96, 70, 5), (152, 72, 5)):
        trunk(tx, top, int(fg_y(tx)) + 3, w)
    crowns = []
    for tx, ty, s in ((18, 34, 24), (222, 30, 26), (60, 56, 15), (186, 54, 16), (246, 54, 15), (96, 68, 11), (152, 69, 11)):
        for _ in range(9):
            a = r.uniform(0, 2 * np.pi)
            crowns.append((tx + np.cos(a) * s * .85, ty + np.sin(a) * s * .5 + 5, s * r.uniform(.42, .62)))
    crowns.sort(key=lambda c: -c[1])
    img = puffs(160, crowns[::-1][::-1], 5, 1, 27, img=img, rough=.75)
    for X in range(W):                                 # mosgrond
        t = int(fg_y(X))
        for Y in range(t, 160):
            v = n[Y, X] + (.25 if Y < t + 2 else 0) - (Y - t) * .004
            img[Y, X] = 9 if v > .66 else 10 if v > .36 else 11
    for x, y, l in ((30, 134, 20), (212, 131, 20), (188, 148, 24), (56, 152, 22), (238, 152, 24), (6, 150, 22), (108, 158, 18), (146, 159, 18)):
        for a in (-2.7, -2.2, -1.75, -1.35, -.95, -.45):   # varens precies waar de stronken stonden
            frond(img, x, y, int(l * r.uniform(.75, 1.05)), a, 12)
    for _ in range(26):
        x, y = int(r.integers(4, 236)), int(r.integers(122, 156))
        if 84 < x < 160 and y < 145:
            continue
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            img[y + dy, x + dx] = 14
        img[y, x] = 15
    return clean(img, 1)


def pum_front():
    """Vooraan: grote bladeren in de hoeken, die als laatste omhoog komen."""
    img = np.zeros((160, W), int)
    for x, y, l, a in ((-2, 172, 62, -1.25), (6, 176, 58, -.75), (-10, 166, 50, -1.6), (26, 180, 46, -.95), (240, 174, 60, -1.95), (232, 178, 56, -2.4),
                       (250, 168, 48, -1.5), (214, 182, 44, -2.2)):
        p = np.zeros((190, W), int)
        frond(p, x, y, l, a, 1, .02, 13)
        q = p[:160]
        sh = np.roll(q, 1, 0); sh[0] = 0
        img[(sh > 0) & (q == 0)] = 3
        img[q > 0] = q[q > 0]
    return img


# ================================================================ YAKURAY: Uku Pacha, de diepte
GATE = (122, 74)


def yak_deep():
    """Diep water met lichtbundels van boven (eigen kleuren), en de poort naar de onderwereld (eigen kleuren)."""
    y, x, b = grid(160)
    n = noise((160, W), 34, 6)
    lev = np.clip(np.floor(y / 160 * 4.4 + (n - .5) * .9 + b * .95), 0, 4).astype(int)
    img = 1 + lev
    a = (x - 150 + (y + 60) * .42) / (y + 60) * 14
    shaft = (np.sin(a * 2.1) + .6 * np.sin(a * 4.7 + 1)) > .55 + y / 150 + b * .3
    img[shaft] = 6 + np.clip(lev, 0, 2)[shaft]
    # poort: trapezium (Inca), drie sponningen, binnenin gloed
    cx, top, bot = GATE[0], 14, 132
    half = lambda e: (31 + e) + (y - top) * .20
    d = np.abs(x - cx)
    out = (d < half(17)) & (y > top - 15) & (y < bot)
    img[out] = 13
    brick = noise((160, W), 5, 9)
    row = (y - top + 15) // 13
    jx = (x + row * 17 + (row % 3) * 5) % (23 + (row % 2) * 5)
    img[out & ((jx == 0) | ((y - top + 15) % 13 == 0))] = 14
    img[out & ((jx == 1) | ((y - top + 15) % 13 == 1)) & (img != 14)] = 12
    img[out & (brick > .74) & (img == 13)] = 14
    for e, c in ((7, 14), (5, 12), (2, 14)):
        img[(d < half(e)) & (y > top - e * .8) & (y < bot)] = c
    ins = (d < half(0)) & (y > top) & (y < bot)
    g = np.hypot((x - cx) / 1.0, (y - 78) / 1.5) + (noise((160, W), 12, 4) - .5) * 14
    k = np.clip(np.floor(g / 13 + b * .9), 0, 2).astype(int)
    img[ins] = (9 + k)[ins]
    img[bot:] = np.where(noise((160, W), 7, 2)[bot:] > .5, 14, 15)
    return img


def yak_walls():
    """Rotswanden links en rechts, 128 px herhaalbaar in de hoogte (de camera zakt erlangs)."""
    img = np.zeros((128, W), int)
    r = np.random.default_rng(12)
    yy = np.arange(128)
    f = lambda s: sum(np.sin(yy * 2 * np.pi * k / 128 + s * k * 2.1) * a for k, a in ((1, 8), (2, 6), (3, 5), (5, 3), (9, 2)))
    L, R = 30 + f(1.3), 214 + f(2.7)
    y, x = np.mgrid[0:128, 0:W]
    nz = noise((128, W), 16, 71)[:, ::1]
    t = np.minimum(1, yy / 24.0)[:, None]              # onder- en bovenrand op elkaar laten aansluiten
    nz = nz * t + noise((128, W), 16, 71)[0][None] * (1 - t)
    for side in (0, 1):
        dep = (L[:, None] - x) if side == 0 else (x - R[:, None])
        m = dep > 0
        ledge = ((y * 3 + nz * 90 + dep * .8) % 48) / 48
        c = np.where(ledge < .16, 1, np.where(ledge < .5, 2, np.where(ledge < .85, 3, 4)))
        c = np.where(dep < 2.5, 1 if side == 0 else 3, c)
        c = np.where(dep > 26 + nz * 12, 4, c)
        img[m] = c[m]
    return clean(img, 1)


def yak_floor():
    """Voorgrond: rotsblokken, wier en oude stenen; hier komt hij achter omhoog."""
    r = np.random.default_rng(3)
    c = [(k * 22 + r.uniform(-6, 6), 158 + r.uniform(-4, 6) + (6 if 60 < k * 22 < 180 else -8), r.uniform(13, 21)) for k in range(12)]
    img = puffs(160, c, 4, 1, 33, light_=(.1, -.9, .3), rough=.7)
    for x, y, h in ((20, 150, 46), (32, 152, 34), (12, 152, 30), (222, 150, 50), (210, 153, 32), (234, 152, 38), (52, 156, 18), (192, 156, 20)):
        for j in range(h):
            cx = x + 4 * np.sin(j / 8.0 + x) * j / h * 1.3
            wd = 1 + 2.4 * np.sin(np.pi * min(1, (h - j) / h * 1.1)) * (.6 + .4 * np.sin(j * .8))
            for i in range(int(-wd), int(wd) + 1):
                if 0 <= y - j < 160:
                    img[y - j, int(cx + i) % W] = 6 if i < 0 else 5 if i == 0 else 7
    return img


# ---------------------------------------------------------------- sprites
def rows(t):
    return np.array([[0 if c == '.' else int(c, 16) for c in l] for l in t])


EMBER = [["........", "...1....", "..121...", "..1221..", ".122321.", ".123321.", "..2332..", "...33..."],
         ["........", "........", "...1....", "..121...", "..1231..", "..2332..", "...33...", "........"],
         ["........", "........", "........", "...1....", "..123...", "...3....", "........", "........"],
         ["........", "........", "........", "...2....", "...3....", "........", "........", "........"]]
LEAF = [["........", ".....11.", "...1121.", "..11212.", ".112123.", ".12123..", ".3233...", "3......."],
        ["........", "........", ".111....", "1112211.", "32222211", ".333222.", "....3...", "........"],
        ["..11....", ".1121...", ".1121...", ".11221..", "..1221..", "..3223..", "...32...", "....3..."],
        ["........", "........", "..555...", ".56665..", ".56465..", ".56665..", "..555...", "........"]]
BUBBLE = [["........", "..222...", ".2...2..", ".2.1..2.", ".2....2.", "..2..2..", "...22...", "........"],
          ["........", "........", "...22...", "..21.2..", "..2..2..", "...22...", "........", "........"]]


def make_soul():
    """dwalende ziel, 16x16, vier standen: vlammetje met staart (de vorm van zijn eigen staartvlam)"""
    out = []
    y, x = np.mgrid[0:16, 0:16].astype(float)
    for f in range(4):
        img = np.zeros((16, 16), int)
        ph = f * np.pi / 2
        for yy in range(16):
            k = yy / 15.0
            cx = 7.5 + (2.6 * (1 - k)) * np.sin(ph + (1 - k) * 4.2)
            hw = 4.6 * np.sin(np.pi * min(1, k ** 1.7 * .98 + .02)) + (.6 if yy > 1 else 0)
            for xx in range(16):
                d = abs(xx - cx)
                if d <= hw:
                    img[yy, xx] = 3 if d > hw - 1 else 2 if d > hw - 2.3 or yy < 7 else 1
        out.append(img)
    return out


# ---------------------------------------------------------------- tiles
def pack(layers, limit, name):
    """layers: [(beeld, palet)], hoogte 160 of 256; geeft tilesheet + tilemaps 32x32 (rijen na het beeld: laatste rij)."""
    sheet, idx, maps = [np.zeros((8, 8), int)], {np.zeros((8, 8), int).tobytes(): (0, 0)}, []
    for img, pal in layers:
        m = np.zeros((32, 32), np.uint16)
        for ty in range(img.shape[0] // 8):
            for tx in range(32):
                t = img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].astype(int)
                if t.tobytes() not in idx:
                    k = len(sheet)
                    sheet.append(t)
                    for fl, v in ((0, t), (0x400, t[:, ::-1]), (0x800, t[::-1]), (0xC00, t[::-1, ::-1])):
                        idx.setdefault(np.ascontiguousarray(v).tobytes(), (k, fl))
                k, fl = idx[t.tobytes()]
                m[ty, tx] = k | fl | pal << 12 if k else 0
        maps.append(m)
    print(name, len(sheet), 'tiles van', limit)
    assert len(sheet) <= limit, (name, len(sheet), limit)
    return sheet, maps



def main():
    P = {}                                             # paletten: naam -> standen
    # ---- schaduwen, uit de gekozen modellen
    KM, PM, YM = 'hanan_pacha/gemini/r7.png', 'kay_pacha/referenties/gemini_gekozen_r10a.png', 'uku_pacha/gemini/r2.png'
    ki, kun_up, kun_flat = silhouette(KM, 138, 157), silhouette(KM, 141, 160), silhouette(KM, 190, 92)
    pum_sil, yak_sil = silhouette(PM, 116, 127), silhouette(YM, 110, 124, True)

    # ---- Kunturay
    sky, sea, smoke, front = kun_sky(), kun_sea(), kun_smoke(), kun_front()
    g = grad([(255, 236, 150), (255, 206, 108), (246, 160, 92), (196, 118, 116), (120, 96, 138), (74, 82, 132)], 6)
    s = grad([(150, 52, 30), (108, 42, 34), (78, 36, 36), (56, 32, 36), (42, 28, 34), (30, 24, 30)], 6)
    f = grad([(255, 224, 110), (255, 170, 62), (240, 112, 40), (196, 62, 34), (132, 34, 34), (84, 22, 34)], 6)
    fr = grad([(255, 250, 200), (255, 220, 120), (255, 170, 70), (244, 116, 48), (204, 70, 42), (148, 40, 40)], 6)
    P['KunSky'] = [[(255, 255, 240), (255, 246, 190)] + g + g, [(222, 78, 40), (184, 58, 34)] + s + s, [(255, 255, 236), (255, 246, 180)] + f + fr]
    P['KunSea'] = [grad([(255, 246, 220), (255, 214, 164), (240, 164, 138), (184, 118, 138), (124, 92, 136)], 5),
                   grad([(140, 76, 62), (104, 58, 56), (78, 46, 52), (56, 36, 46), (40, 28, 38)], 5),
                   grad([(255, 232, 160), (255, 176, 96), (226, 108, 62), (160, 62, 54), (100, 38, 50)], 5)]
    P['KunSmoke'] = [grad([(150, 112, 104), (112, 84, 88), (82, 64, 74), (60, 48, 60), (44, 36, 48)], 5),
                     grad([(104, 66, 58), (76, 50, 50), (56, 40, 44), (40, 30, 36), (28, 22, 28)], 5),
                     grad([(255, 176, 84), (196, 92, 48), (122, 52, 42), (74, 34, 38), (46, 24, 32)], 5)]
    P['KunFront'] = [grad([(255, 252, 238), (255, 228, 188), (246, 186, 156), (204, 138, 146), (148, 106, 146)], 5),
                     grad([(118, 70, 62), (88, 54, 54), (66, 42, 48), (48, 34, 42), (34, 26, 34)], 5),
                     grad([(255, 242, 184), (255, 196, 110), (238, 128, 70), (176, 74, 58), (112, 44, 54)], 5)]
    # ---- Pumakay
    psky, mine, forest, pfront = pum_sky(), pum_mine(), pum_forest(), pum_front()
    star = lambda c: [c, c]
    nsky = grad([(10, 12, 30), (18, 24, 50), (30, 40, 70), (52, 62, 88)], 8)
    dsky = grad([(94, 148, 190), (150, 192, 196), (222, 220, 168), (255, 226, 140)], 8)
    P['PumSky'] = [nsky + star((168, 176, 206)) + [(206, 208, 220), (160, 164, 186), (24, 30, 52), (18, 22, 40)],
                   dsky + [dsky[1], dsky[3]] + [(238, 242, 226), (206, 224, 214), (112, 150, 150), (78, 122, 120)]]
    m = [(150, 132, 112), (120, 104, 92), (94, 82, 76), (112, 90, 78), (84, 68, 64), (62, 50, 52), (52, 42, 44), (40, 32, 36),
         (196, 168, 124), (164, 132, 96), (104, 80, 64), (62, 46, 42)]
    P['PumMine'] = [[light(c, (.36, .42, .62), (0, 2, 8)) for c in m], [light(c, (.95, .92, .84)) for c in m]]
    v = [(214, 232, 110), (142, 198, 82), (86, 154, 74), (48, 110, 70), (30, 76, 62), (150, 112, 78), (112, 80, 64), (74, 54, 52),
         (150, 204, 86), (92, 156, 76), (56, 112, 68), (120, 192, 90), (62, 134, 74), (206, 112, 214), (255, 236, 150)]
    P['PumForest'] = [[light(c, (.40, .52, .66), (0, 4, 12)) for c in v], v]
    P['PumFront'] = [[light(c, (.3, .4, .5)) for c in ((58, 122, 70), (34, 84, 62), (18, 46, 44))], [(58, 122, 70), (34, 84, 62), (18, 46, 44)]]
    # ---- Yakuray
    deep, walls, floor = yak_deep(), yak_walls(), yak_floor()
    w0 = grad([(44, 112, 150), (28, 82, 128), (18, 56, 100), (12, 36, 74), (8, 22, 50)], 5)
    w1 = grad([(14, 26, 58), (12, 22, 50), (10, 18, 42), (8, 14, 34), (6, 10, 26)], 5)
    w2 = grad([(22, 58, 98), (18, 50, 90), (14, 40, 78), (12, 30, 64), (8, 22, 50)], 5)
    P['YakDeep'] = [w0 + [(120, 194, 208), (76, 148, 184), (42, 100, 148)] + [w0[2], w0[3], w0[3], w0[3], w0[3], w0[4], w0[4]],
                    w1 + w1[:3] + [(14, 22, 50), (12, 18, 42), (10, 14, 36), (22, 32, 58), (16, 24, 48), (8, 12, 28), (6, 8, 20)],
                    w2 + w2[:3] + [(206, 255, 244), (120, 226, 220), (56, 152, 178), (104, 130, 158), (66, 88, 124), (32, 46, 80), (16, 24, 48)]]
    P['YakWall'] = [grad([(74, 128, 150), (46, 92, 122), (28, 62, 92), (16, 38, 64)], 4), grad([(22, 34, 62), (16, 26, 50), (12, 18, 38), (6, 10, 24)], 4),
                    grad([(86, 126, 158), (52, 80, 118), (32, 50, 84), (16, 26, 52)], 4)]
    P['YakFloor'] = [[(40, 70, 100), (28, 52, 80), (18, 36, 60), (10, 20, 38), (30, 92, 92), (44, 116, 106), (16, 58, 68)],
                     [(18, 26, 50), (12, 20, 40), (8, 12, 28), (4, 6, 16), (10, 26, 38), (14, 34, 46), (6, 16, 26)],
                     [(92, 126, 158), (58, 82, 118), (32, 48, 80), (14, 22, 46), (30, 100, 104), (62, 156, 140), (14, 58, 72)]]
    P['Ember'] = [[(255, 250, 200), (255, 190, 70), (232, 92, 36)]]
    P['Leaf'] = [[(196, 226, 104), (110, 176, 78), (56, 112, 66), (255, 240, 160), (150, 60, 170), (224, 140, 232)]]
    P['Soul'] = [[(236, 255, 250), (142, 236, 230), (70, 168, 196), (18, 40, 72)]]
    P['Flame'] = [[(240, 255, 250), (150, 244, 236), (70, 196, 220), (36, 118, 176), (22, 58, 116)]]

    def bank(name, layers, limit, names):
        sheet, maps = pack(layers, limit, name)
        save_sheet(sheet, f'{OUT}/realm_{name}.png')
        for mp, nm in zip(maps, names):
            if nm in ('kun_sky', 'pum_sky', 'pum_mine', 'pum_forest', 'yak_deep'):   # onder- en bovenrand doortrekken (schudden)
                mp[20], mp[31] = mp[19], mp[0]
            mp.astype('<u2').tofile(f'{OUT}/realm_{nm}_map.bin')
    # charblock 0-2: 512 tiles, charblock 3: 256 (daarna de tilemaps)
    bank('kun_sky', [(sky, 0)], 512, ['kun_sky'])
    bank('kun_sea', [(sea, 1)], 512, ['kun_sea'])
    bank('kun_smoke', [(smoke, 2), (front, 3)], 768, ['kun_smoke', 'kun_front'])   # charblock 2 loopt door in 3
    bank('pum_sky', [(psky, 0)], 512, ['pum_sky'])
    bank('pum_mine', [(mine, 1)], 512, ['pum_mine'])
    bank('pum_forest', [(forest, 2)], 512, ['pum_forest'])
    bank('pum_front', [(pfront, 3)], 256, ['pum_front'])
    bank('yak_deep', [(deep, 0)], 512, ['yak_deep'])
    bank('yak_wall', [(np.concatenate([walls, walls]), 1)], 512, ['yak_wall'])
    bank('yak_floor', [(floor, 3)], 256, ['yak_floor'])
    # de schaduw over de kaart: zijn eigen omtrek, liggend; BG0 van de kaart (1 kleur)
    flat = ki[::2] > 0                                 # plat op de grond: half zo hoog (dan past hij onder het beeld)
    shade = np.zeros((160, W), int); shade[:flat.shape[0], 51:51 + ki.shape[1]] = flat
    bank('kun_shadow', [(shade, 15)], 384, ['kun_shadow'])
    # wateroppervlak: schuimrand, daaronder water; loopt rond
    wat = np.zeros((256, W), int)
    for xx in range(W):
        t = int(round(10 + 3 * np.sin(xx * 2 * np.pi / 64) + 1.6 * np.sin(xx * 2 * np.pi / 32 + 1)))
        wat[t:t + 2, xx] = 1; wat[t + 2:t + 5, xx] = 2; wat[t + 5:, xx] = 3
        if (xx // 4) % 5 == 0:
            wat[t + 7, xx] = 2
    bank('yak_water', [(wat, 15)], 384, ['yak_water'])
    BL = {'KunFlat': blocks_of([(0, 64), (63, 64), (126, 64)], [(0, 64), (63, 32)]),
          'KunUp': blocks_of([(0, 64), (63, 64)], [(0, 64), (63, 64), (126, 32)]) + blocks_of([(126, 16)], [(k * 32, 32) for k in range(5)]),
          'Pumakay': blocks_of([(0, 64), (63, 64)], [(0, 64), (63, 64)]),
          'Yakuray': blocks_of([(0, 64), (63, 64)], [(0, 64), (63, 64)])}
    SIL = {'KunFlat': kun_flat, 'KunUp': kun_up, 'Pumakay': pum_sil, 'Yakuray': yak_sil}
    for nm in BL:
        save_blocks(SIL[nm], BL[nm], 'sil_' + nm.lower())
    save_sheet([f[a:a + 8, b:b + 8] for f in make_flame() for a in range(0, 64, 8) for b in range(0, 32, 8)], f'{OUT}/realm_flame.png')
    # ---- slotbeelden (tel 14): dezelfde lagen als in beeld, met de schaduw erin; daarop zoomt de camera in
    ST = {}
    a = compose([(sky, P['KunSky'][2], 0, 0, True), (sea, P['KunSea'][2], 57, 0, True), (smoke, P['KunSmoke'][2], -156, 34, True), (front, P['KunFront'][2], 14, 4, True)])
    save_still(cast(a, kun_up, 54, 2, (22, 6, 12), .94), 'kunturay', ST)
    a = compose([(psky, P['PumSky'][1], 0, 0, True), (forest, P['PumForest'][1], 0, 0, True), (pfront, P['PumFront'][1], 0, 0, True)])
    save_still(cast(a, pum_sil, 64, 23, (2, 12, 14), .93), 'pumakay', ST)
    a = compose([(deep, P['YakDeep'][2], 0, 0, True), (np.concatenate([walls, walls]), P['YakWall'][2], 0, -44, True)])
    a = cast(a, yak_sil, 67, 14, (4, 10, 26), .85)
    for i, (x, y) in enumerate(((24, 138), (216, 136), (46, 144), (198, 144), (64, 146), (182, 146), (82, 148), (164, 148))):   # sFlames
        spr = make_flame()[(78 + i * 3) & 7]; pf = np.array([(0, 0, 0)] + P['Flame'][0])
        yy, xx = np.where(spr > 0); ok = y - 58 + yy < 160
        a[(y - 58 + yy)[ok], (x - 16 + xx)[ok]] = pf[spr[yy, xx]][ok]
    fl = compose([(floor, P['YakFloor'][2], 0, 0, True)]); m = floor[:, :240] > 0
    a[m] = fl[m]
    save_still(a, 'yakuray', ST)
    save_sheet([rows(t) for t in EMBER], f'{OUT}/realm_ember.png')
    save_sheet([rows(t) for t in LEAF], f'{OUT}/realm_leaf.png')
    save_sheet([rows(t) for t in BUBBLE] , f'{OUT}/realm_bubble.png')
    save_sheet([t[a:a + 8, b:b + 8] for t in make_soul() for a in (0, 8) for b in (0, 8)], f'{OUT}/realm_soul.png')

    with open(f'{REPO}/src/data/realm_intro_pal.h', 'w') as fh:
        fh.write('// Gemaakt door tools/grounded/realm_intro.py; niet met de hand aanpassen.\n')
        for nm, bl in BL.items():                      # midden van elk blok t.o.v. het midden van de schaduw
            h_, w_ = SIL[nm].shape
            fh.write(f'static const struct RealmBlock sRealmBlocks_{nm}[] = {{' + ', '.join(f'{{{x + w // 2 - w_ // 2}, {y + h // 2 - h_ // 2}, {w}, {h}}}' for x, y, w, h in bl) + '};\n')
        for nm, q in ST.items():
            fh.write(f'static const u16 sRealmStillPal_{nm}[256] = {{' + ', '.join('0x%04X' % c for c in q) + '};\n')
        for k, v_ in P.items():
            fh.write(f'static const u16 sRealmPal_{k}[{len(v_)}][16] =\n{{\n')
            for q in v_:
                q = [(0, 0, 0)] + [tuple(c) for c in q]
                fh.write('    {' + ', '.join('0x%04X' % rgb15(c) for c in (q + [(0, 0, 0)] * 16)[:16]) + '},\n')
            fh.write('};\n')


if __name__ == '__main__':
    main()
