#!/usr/bin/env python3
"""Fully Ungrounded: art voor de gevechtsintro van Mamallpa (B_TRANSITION_MAMALLPA, src/data/mamallpa_intro.h).

Alles wordt hier getekend (geen bestaande Pokémon-sprite in beeld): de berg is een hoogteveld met twee uitlopers naar
voren (haar armen) in de gesteentebanden van haar eigen palet (sneeuw, crème, rood, roze, oker, turquoise).
Uitvoer: graphics/battle_transitions/mamallpa_{sky,mountain,land}.png + *_map.bin, mamallpa_{sun,flower,petal}.png en
src/data/mamallpa_intro_pal.h (paletten voor nacht, dageraad en dag).
Gebruik: python3.11 tools/grounded/mamallpa_intro.py [voorbeeld.png]"""
import os, sys
import numpy as np
from PIL import Image
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(REPO, 'graphics/battle_transitions')
W, H = 256, 160
rng = np.random.default_rng(1208)                      # 1 augustus = dag van de Pachamama
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
yy, xx = np.mgrid[0:H, 0:W]
DITHER = BAYER[yy % 4, xx % 4]


def noise(shape, cell, seed, wrap=False):
    """Gladde ruis (0..1) met cellen van `cell` pixels."""
    r = np.random.default_rng(seed)
    gh, gw = int(shape[0] / cell) + 3, int(shape[1] / cell) + 3
    g = r.random((gh, gw))
    if wrap:
        g[:, int(shape[1] / cell):] = g[:, :gw - int(shape[1] / cell)]
    y, x = np.mgrid[0:shape[0], 0:shape[1]] / cell
    y0, x0 = y.astype(int), x.astype(int)
    fy, fx = y - y0, x - x0
    fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
    return ((g[y0, x0] * (1 - fx) + g[y0, x0 + 1] * fx) * (1 - fy)
            + (g[y0 + 1, x0] * (1 - fx) + g[y0 + 1, x0 + 1] * fx) * fy)


def clean(img, rounds=2):
    """Losse pixels weg: een pixel zonder buur (4) van dezelfde kleur neemt de meest voorkomende buurkleur over."""
    for _ in range(rounds):
        p = np.pad(img, 1, mode='edge')
        n = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]])
        lonely = (n == img).sum(0) <= 1
        votes = np.array([(n == n[k]).sum(0) for k in range(4)])
        best = np.take_along_axis(n, votes.argmax(0)[None], 0)[0]
        img = np.where(lonely & (votes.max(0) >= 2) & (best != 0) & (img != 0), best, img)
    return img


# ---------------------------------------------------------------- lucht (palet 0): 1-10 verloop, 11-12 melkweg, 13-15 sterren
def make_sky():
    v = yy / 118.0 * 9 + (noise((H, W), 40, 5) - 0.5) * 0.5
    img = 1 + np.clip(np.floor(v + DITHER * 0.95), 0, 9).astype(int)
    # melkweg (Mayu, de hemelrivier): een schuine band met donkere wolken erin
    d = (yy - (112 - xx * 0.46)) + (noise((H, W), 30, 8) - 0.5) * 26
    dens = np.exp(-(d / 17.0) ** 2) * (0.45 + 0.75 * noise((H, W), 11, 9))
    dark = noise((H, W), 15, 12) > 0.66
    dens[dark & (np.abs(d) < 12)] *= 0.25
    dens[yy > 100] = 0
    img = np.where(dens > 0.40 + DITHER * 0.42, 11, img)
    img = np.where(dens > 0.68 + DITHER * 0.42, 12, img)
    for k in range(120):                               # sterren, drie groepen die om en om fonkelen
        x, y = rng.integers(0, 240), int(rng.random() ** 1.3 * 104)
        c = 13 if y < 34 else 14 if y < 68 else 15          # per hoogte, zodat ze overdag in de lucht oplossen
        img[y, x] = c
        if k % 17 == 0:                                # een paar grote
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= y + dy < H and 0 <= x + dx < 240:
                    img[y + dy, x + dx] = c
    return img


# ---------------------------------------------------------------- de berg (palet 2)
# 1-2 sneeuw, 3-4 crème, 5-7 rood, 8-9 roze, 10-12 oker, 13-15 turquoise (telkens licht -> donker)
BANDS = [(1, 2), (3, 4), (5, 3), (8, 2), (10, 3), (13, 3)]
PEAK_X = 120


def heightfield():
    D = 150                                            # diepte (z: 0 = voor)
    z, x = np.mgrid[0:D, 0:W].astype(float)
    fb = (noise((D, W), 34, 21) + noise((D, W), 17, 22) * 0.55 + noise((D, W), 8, 23) * 0.28) / 1.83
    ridged = 1 - np.abs(noise((D, W), 26, 31) * 2 - 1)

    def cone(cx, cz, hgt, rx, rz, p, spurs, phase, amp):
        dx, dz = (x - cx) / rx, (z - cz) / rz
        r = np.sqrt(dx * dx + dz * dz)
        a = np.arctan2(dz, dx)
        spur = 1 - np.abs(((a * spurs / np.pi / 2 + phase + (fb - .5) * 1.1) % 1) * 2 - 1)
        return hgt * np.clip(1 - r, 0, None) ** p + amp * (spur - .5) * np.clip(r * (1.15 - r), 0, None) * 4
    m = cone(PEAK_X, 92, 128, 128, 100, 1.10, 9, 0.15, 11)
    left = cone(46, 34, 70, 56, 46, 0.85, 6, 0.3, 7)   # de uitlopers: haar armen, elk met een eigen besneeuwd topje
    right = cone(190, 28, 66, 58, 44, 0.85, 6, 0.55, 7)
    h = np.maximum(np.maximum(m, left), right)
    h += (fb - .5) * 11 + (ridged - .5) * 7
    own = np.argmax(np.stack([m, left, right]), 0)
    return np.clip(h, 0, None), own


def make_mountain():
    h, own = heightfield()
    D = h.shape[0]
    gz, gx = np.gradient(h)
    n = np.stack([-gx, np.ones_like(h) * 1.0, gz], 0)  # licht van linksboven-voor
    n /= np.linalg.norm(n, axis=0)
    L = np.array([-0.62, 0.55, 0.56])
    shade = np.tensordot(L / np.linalg.norm(L), n, 1)
    warp = (noise((D, W), 38, 41) - .5) * 26 + (noise((D, W), 12, 42) - .5) * 9
    detail = noise((D, W), 9, 51)
    shade = shade + (detail - .5) * .30 + (noise((D, W), 5, 52) - .5) * .16
    img = np.zeros((H, W), int)
    for z in range(D - 1, -1, -1):                     # van achter naar voren
        for x in range(W):
            top = int(round(158 - z * 0.10 - h[z, x]))
            if h[z, x] < 2 and z > 3:
                continue
            alt = h[z, x] + warp[z, x] + (x - PEAK_X) * 0.05
            if own[z, x]:                              # armen: dezelfde lagen, samengedrukt, met een sneeuwtopje
                alt = h[z, x] * 1.75 + warp[z, x] * 0.8
                snow = h[z, x] > (57 if own[z, x] == 1 else 51) + warp[z, x] * 0.15
            else:
                snow = h[z, x] > 101 + warp[z, x] * 0.45
            b = 0 if snow else 1 if (alt > 97 and not own[z, x]) else 2 if alt > 74 else 3 if alt > 57 else 4 if alt > 36 else 5
            base, cnt = BANDS[b]
            s = shade[z, x]
            if cnt == 3:
                k = 0 if s > 0.80 else 1 if s > 0.42 else 2
            else:
                k = 0 if s > 0.52 else 1
            f = ((alt + detail[z, x] * 5) / 6.5) % 1       # gesteentelagen: dunne strepen die met de hoogte meelopen
            if b >= 2 and f < 0.24 and detail[z, x] > .33:
                k = min(k + 1, cnt - 1)
            y0 = max(top, 0)
            img[y0:H, x] = base + k
    # een kolom vult alles eronder; de voorste rijen overschrijven dat vanzelf
    return clean(img, 2)


# ---------------------------------------------------------------- achterste keten (palet 1) + voorgrond (palet 3), samen 1 tileset
def ridge(seed, base, amp, cells):
    y = np.zeros(W)
    for c, a in cells:
        g = np.random.default_rng(seed + c).random(W // c + 3)
        x = np.arange(W) / c
        i = x.astype(int)
        y += (g[i] * (1 - (x - i)) + g[i + 1] * (x - i)) * a
    return base - amp * y / sum(a for _, a in cells)


def make_far():
    img = np.zeros((H, W), int)
    for lay, (seed, base, amp, c0) in enumerate(((3, 112, 58, 1), (90, 124, 46, 4))):   # 1-3 verre keten, 4-6 dichterbij
        t = ridge(seed, base, amp, ((42, 1.0), (19, .45), (7, .16)))
        slope = np.gradient(np.convolve(np.pad(t, 3, mode='edge'), np.ones(7) / 7, 'valid'))
        for x in range(W):
            y0 = int(t[x])
            img[y0:, x] = c0 + 1
            zig = int(4 * np.sin(x * .9 + lay) + 3 * np.sin(x * .37))
            for y in range(y0, H):
                lit = slope[min(W - 1, max(0, x + (y - y0) // 3 + zig // 2))] < 0   # links = lichtkant
                snowy = y < y0 + max(0, (base - 22 - t[x])) * .42 + zig * .8
                img[y, x] = (7 if lit else 8) if snowy else (c0 if lit else c0 + 1)
                if y > base - 6 + 5 * DITHER[y, x]:
                    img[y, x] = c0 + 2
    return clean(img)


def fg_top(x):
    return 128 + 15 * np.exp(-((x - 122) / 62.0) ** 2) + 3 * np.sin(x / 23.0) - 6 * np.exp(-((x - 20) / 34.0) ** 2)


def make_fore():
    """Akkerterrassen (andenes): bochten met een grasrand (1-4) en een stenen muurtje (5-7), ichu-pollen (8-9)."""
    img = np.zeros((H, W), int)
    n = noise((H, W), 9, 61)
    for x in range(W):
        t = fg_top(x)
        for y in range(int(t), H):
            d = (y - t) * (1 + 0.004 * abs(x - 122)) + 1.4 * np.sin(x / 13.0)
            per = 11.0
            k, f = divmod(max(d, 0), per)
            if f < 6.5:
                c = 1 if f < 1.2 else 2 if f + n[y, x] * 4 < 5.5 else 3
            else:
                brick = (x + int(k) * 5 + (3 if f > 8.7 else 0)) % 7
                c = 7 if brick == 0 or f > 10.2 else 5 if f < 8 else 6
            img[y, x] = c
    img = clean(img, 1)
    r = np.random.default_rng(77)
    for _ in range(44):                                # pollen
        x = int(r.integers(3, 252)); k = int(r.integers(0, 4))
        y = int(fg_top(x) + k * 11 + 1)
        if y >= H + 2:
            continue
        for dx, hh in ((-3, 3), (-2, 5), (-1, 6), (0, 7), (1, 6), (2, 4), (3, 3)):
            hh += int(r.integers(-1, 2))
            for j in range(hh):
                xx_ = x + dx + (int(np.sign(dx)) if j > hh * .6 else 0)
                if 0 <= y - j < H and 0 <= xx_ < W:
                    img[y - j, xx_] = 8 if dx <= 0 else 9
    return img


# ---------------------------------------------------------------- sprites
def make_sun():
    img = np.zeros((64, 64), int)
    y, x = np.mgrid[0:64, 0:64] - 31.5
    r = np.hypot(x, y)
    b = BAYER[np.arange(64)[:, None] % 4, np.arange(64)[None] % 4]
    img[r < 31.5 - b * 6] = 5
    img[r < 27 - b * 5] = 4
    img[r < 21] = 3
    img[r < 19.5 - b * 2] = 2
    img[(np.hypot(x + 3, y + 3) < 14 - b * 4)] = 1
    return img


FLOWER = [   # cantuta (de bloem van de Andes): spriet, steel met knop, knop open, hangende klokken
    ["................"] * 11 + [".......1........", ".....1.1........", "......11.1......", ".......11.......", ".......1........"],
    ["................"] * 6 + ["........3.......", ".......343......", ".......343......", "........1.......", ".....1..1.......",
     "......1.1..1....", ".......11.1.....", "........11......", "........1.......", "........2......."],
    ["................"] * 3 + ["......1111......", ".....1....1.....", "....34....34....", "....344..344....", "....355..355....",
     ".....5....5.....", ".......11.......", ".....1.1..1.....", "......111.1.....", "........11......", "........1.......",
     "........1.......", "........2......."],
    [".......11.......", ".....11..11.....", "....1.1....1....", "...33.1...333...", "..3343.1..3443..", "..3443.33.3443..",
     "..3443.343.44...", "..5665.3443.55..", ".56.65.34435665.", ".......5665.....", "...1..56.165....", "....11..1..1....",
     ".....111111.....", "........1.......", "........1.......", "........2......."],
]


def make_flower():
    img = np.zeros((64, 16), int)
    for f, rows in enumerate(FLOWER):
        for y, row in enumerate(rows):
            assert len(row) == 16, (f, y, row)
            for x, c in enumerate(row):
                img[f * 16 + y, x] = 0 if c == '.' else int(c)
    return img


def make_petal():
    rows = ["........", "...33...", "..3443..", "..3444..", "...455..", "....5...", "........", "........",
            "........", "........", "..33....", ".344445.", "..34455.", "........", "........", "........"]
    return np.array([[0 if c == '.' else int(c) for c in r] for r in rows])


# ---------------------------------------------------------------- Mamallpa zelf: het gekozen model (r7), 1:1 op zijn eigen raster (199 breed)
MODEL = os.path.join(REPO, 'docs/concept/sprites/pachamama/referenties/gemini_gekozen_r7.png')
HX, HY = 120 - 97, 21                                  # kap precies onder de top van de berg
ARM_LOW = 11                                           # zoveel lager liggen de armen als ze nog bij de berg horen
ARM_R = [(69, 101), (80, 92), (92, 81), (107, 80), (117, 70), (124, 61), (132, 64), (139, 74), (143, 90), (143, 108), (136, 118),
         (120, 121), (100, 119), (82, 110)]
EYES = [(71, 29, 79, 38), (89, 28, 101, 37)]           # x0, y0, x1, y1 in het model


def kmeans(px, k, seed=3, rounds=25):
    px = px.astype(float)
    r = np.random.default_rng(seed)
    c = [px[r.integers(len(px))]]
    for _ in range(k - 1):
        d = np.min([((px - q) ** 2).sum(1) for q in c], 0)
        c.append(px[np.argmax(d * r.random(len(px)) ** .3)])
    c = np.array(c)
    for _ in range(rounds):
        l = ((px[:, None] - c[None]) ** 2).sum(2).argmin(1)
        c = np.array([px[l == i].mean(0) if (l == i).any() else c[i] for i in range(k)])
    return c


def quant(rgb, pal):
    d = ((rgb[..., None, :] - np.asarray(pal, float)) ** 2).sum(-1)
    return d.argmin(-1) + 1, d.min(-1)


def poly(points, shape):
    im = Image.new('1', (shape[1], shape[0]))
    from PIL import ImageDraw
    ImageDraw.Draw(im).polygon(points, fill=1)
    return np.array(im)


def make_her():
    from PIL import ImageDraw
    src = Image.open(MODEL).convert('RGB').crop((28, 41, 1049, 966))
    ff = src.copy()
    for pt in ((0, 0), (src.width - 1, 0), (0, src.height - 1), (src.width - 1, src.height - 1), (0, 600)):
        ImageDraw.floodfill(ff, pt, (255, 0, 255), thresh=24)
    solid = (np.array(ff) != (255, 0, 255)).any(2).astype(float)
    size = (199, 180)
    cov = np.array(Image.fromarray(solid.astype(np.float32), 'F').resize(size, Image.BOX))
    rgb = np.stack([np.array(Image.fromarray((np.array(src)[..., i] * solid).astype(np.float32), 'F').resize(size, Image.BOX)) for i in range(3)], -1)
    rgb = rgb / np.maximum(cov, 1e-3)[..., None]
    mask = cov > .5
    y, x = np.mgrid[0:180, 0:199]
    # het gezicht ligt in de schaduw van de kap: alleen de ogen blijven helder (geen baardlijnen, zoals in de eindsprite)
    lum = rgb.sum(2)
    im = Image.fromarray(((lum < 330) * 255).astype(np.uint8))
    hole = poly([(80, 18), (88, 22), (96, 17), (103, 22), (109, 33), (111, 45), (106, 57), (92, 65), (80, 68), (74, 62), (66, 48), (65, 40), (70, 28)], mask.shape)
    eye = np.zeros_like(mask)
    for x0, y0, x1, y1 in EYES:
        eye |= ((x - (x0 + x1) / 2) / ((x1 - x0) / 2 + .5)) ** 2 + ((y - (y0 + y1) / 2) / ((y1 - y0) / 2 + .5)) ** 2 < 1
    depth = np.clip((y - 18) / 48.0, 0, 1)
    base = np.array([104, 92, 88])[None, None] * (1 - .72 * depth[..., None])
    detail = np.clip(rgb / 150.0, .45, 1.25) ** (1 - .85 * np.clip((y - 38) / 8.0, 0, 1))[..., None]
    side = 1 - .35 * np.clip(np.abs(x - 88) / 24.0, 0, 1)[..., None] ** 2
    rgb = np.where((hole & ~eye)[..., None], base * detail * side, np.where(eye[..., None], np.clip(rgb * 1.12, 0, 255), rgb))
    armL = mask & (x < 58 - (y - 60) * .27) & (y > 57) & (y < 117)
    armR = mask & poly(ARM_R, mask.shape)
    # het lijf achter de armen: per rij de kleur van het dichtstbijzijnde lijf ernaast
    body = rgb.copy()
    bmask = mask & ~(armL & (x < 52 - (y - 60) * .27))   # 6 px lijf onder de arm door, anders komt er lucht tussen als hij stijgt
    for yy_ in range(180):
        xs = np.where(armR[yy_])[0]
        if len(xs):
            a, b = xs[0], xs[-1]
            near = lambda k0, k1: (lambda z: np.median(z[z.sum(1) >= np.percentile(z.sum(1), 40)], 0))(rgb[yy_, max(0, k0):min(199, k1)])
            left, right = near(a - 14, a - 2), near(b + 3, b + 12)
            for q in xs:
                body[yy_, q] = left if q - a < (b - a) * .62 + 5 * np.sin(yy_ / 3.0) else right
    canvas = lambda: (np.zeros((H, W, 3)), np.zeros((H, W), bool))

    def put(dst, img, m, dy=0):
        c, cm = dst
        for yy_, xx_ in zip(*np.where(m)):
            Y, X = yy_ + HY + dy, xx_ + HX
            if 0 <= Y < H and 0 <= X < W:
                c[Y, X], cm[Y, X] = img[yy_, xx_], True
        return dst
    noarm = put(canvas(), body, bmask)
    low = put(put((noarm[0].copy(), noarm[1].copy()), rgb, armL, ARM_LOW), rgb, armR, ARM_LOW)
    facezone = np.zeros((H, W), bool)
    facezone[HY + 8:HY + 76, HX + 58:HX + 120] = True
    palB = kmeans(rgb[mask & ~hole], 15)
    m = noarm[1] & facezone
    fpx = noarm[0][m]
    ep = np.concatenate([rgb[eye]] * 5)
    palF = kmeans(np.concatenate([fpx, ep]), 15, 5)
    return dict(noarm=noarm, low=low, palB=palB, palF=palF, armL=(rgb, armL), armR=(rgb, armR), hole=hole, rgb=rgb)


def her_index(cm, her):
    """Kiest per tile het lijf- of het gezichtspalet (4 of 5)."""
    c, m = cm
    ib, eb = quant(c, her['palB'])
    if_, ef = quant(c, her['palF'])
    out, pm = np.zeros((H, W), int), np.full((20, 32), 4)
    for ty in range(20):
        for tx in range(32):
            sl = np.s_[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            f = (ef[sl] * m[sl]).sum() < (eb[sl] * m[sl]).sum()
            pm[ty, tx] = 5 if f else 4
            out[sl] = np.where(m[sl], (if_ if f else ib)[sl], 0)
    return out, pm


def make_cracks(mount, her):
    """Barsten langs haar eigen omtrek (armen, kap) plus vertakkingen; kleurindex 4 = gloed in palet 6."""
    r = np.random.default_rng(44)
    edge = np.zeros((H, W), bool)
    parts = [(her['armL'][1], ARM_LOW), (her['armR'][1], ARM_LOW), (her['hole'], 0)]
    for m, dy in parts:
        full = np.zeros((H, W), bool)
        ys, xs = np.where(m)
        ok = (ys + HY + dy < H)
        full[ys[ok] + HY + dy, xs[ok] + HX] = True
        inner = full & np.roll(full, 1, 0) & np.roll(full, -1, 0) & np.roll(full, 1, 1) & np.roll(full, -1, 1)
        edge |= full & ~inner
    ys, xs = np.where(edge)
    for k in r.integers(0, len(ys), 26):               # vertakkingen, van het midden af
        px, py = float(xs[k]), float(ys[k])
        a = np.arctan2(py - 85, px - 120) + r.normal(0, .5)
        for _ in range(int(r.integers(8, 26))):
            a += r.normal(0, .35)
            px, py = px + np.cos(a), py + np.sin(a)
            if 0 <= int(py) < H and 0 <= int(px) < W:
                edge[int(py), int(px)] = True
    edge &= (mount > 0)
    edge[:24] = False
    out = np.where(mount == 4, 3, mount)
    out[edge] = 4
    out[np.roll(edge, 1, 0) & ~edge & (mount > 0)] = 7  # donkere onderkant: diepte
    return out, edge


def make_arm_sheet(her, key, x0, y0, boxes):
    """OAM-blokken (w, h) naast elkaar, tiles in 1D-volgorde."""
    rgb, m = her[key]
    ib, _ = quant(rgb, her['palB'])
    img = np.where(m, ib, 0)
    big = np.zeros((64, sum(b for b in boxes)), int)
    sub = img[y0:y0 + 64, x0:x0 + big.shape[1]]
    big[:sub.shape[0], :sub.shape[1]] = sub
    assert big.astype(bool).sum() == m.sum(), ('arm valt buiten het blok', key)
    tiles, ox = [], 0
    for w in boxes:
        tiles += [big[ty:ty + 8, ox + tx:ox + tx + 8] for ty in range(0, 64, 8) for tx in range(0, w, 8)]
        ox += w
    return tiles


def make_lids(her):
    """Oogleden (16x16 per oog, 3 standen: dicht, half, bijna open) in het gezichtspalet."""
    c = her['noarm'][0]
    tiles = []
    for x0, y0, x1, y1 in EYES:
        for k in (1.0, .62, .3):
            img = np.zeros((16, 16), int)
            for j in range(16):
                for i in range(16):
                    X, Y = x0 - 1 + i, y0 - 1 + j
                    e = ((X - (x0 + x1) / 2) / ((x1 - x0) / 2 + .5)) ** 2 + ((Y - (y0 + y1) / 2) / ((y1 - y0) / 2 + .5)) ** 2
                    lim = y0 - 1 + (y1 - y0 + 2) * k - 1.2 * abs((X - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2
                    if e < 1.05 and Y <= lim:
                        col = (92, 80, 76) if Y < lim - 1.2 else (30, 22, 26)
                        img[j, i] = quant(np.array([[col]], float), her['palF'])[0][0, 0]
            tiles += [img[a:a + 8, b:b + 8] for a in (0, 8) for b in (0, 8)]
    return tiles


def make_rocks():
    rows = [["...11...", "..1122..", ".112223.", ".122233.", "1222333.", ".22333..", "..333...", "........"],
            ["........", "........", "...12...", "..1223..", "..2233..", "...33...", "........", "........"]]
    return [np.array([[0 if c == '.' else int(c) for c in l] for l in t]) for t in rows]


# ---------------------------------------------------------------- de berg wordt Mamallpa, per pixel
# Kleuren krijgen een vast nummer: 0 leeg, 1-15 berg, 16-30 lijf, 31-45 gezicht, 46 gloed. Elke tile die verandert is uniek en
# heeft een mengpalet waar berg, gloed en zij samen in passen; de game zet dan pixel voor pixel om.
GLOW, MIXPALS, MIXFIRST = 46, 10, 6


def fnoise(r, cell):
    """Vloeiende ruis (0-1) met korrel `cell`."""
    a = r.random((H // cell + 3, W // cell + 3)).astype(np.float32)
    im = Image.fromarray(a, 'F').resize((a.shape[1] * cell, a.shape[0] * cell), Image.BICUBIC)
    return np.array(im)[cell:cell + H, cell:cell + W]


def pack_palettes(need, weight, rgb):
    """Verdeelt de tiles over MIXPALS paletten van 14 kleuren (+ gloed) met zo min mogelijk kleurverschil (k-modes)."""
    cells = list(need)
    w = np.array([weight[c][:46] for c in cells], float); w[:, 0] = 0
    d = ((rgb[:46, None] - rgb[None, :46]) ** 2).sum(-1); d[:, 0] = 1e9
    d = np.minimum(d, 1e9)
    best = None
    for seed in range(12):
        r = np.random.default_rng(seed)
        lab = r.integers(0, MIXPALS, len(cells))
        if seed % 2:                                   # start van dichtbij elkaar liggende tiles
            mid = r.permutation(len(cells))[:MIXPALS]
            lab = np.array([np.argmin([abs(c[0] - cells[q][0]) * 2 + abs(c[1] - cells[q][1]) for q in mid]) for c in cells])
        for _ in range(14):
            pals = []
            for i in range(MIXPALS):
                tot = w[lab == i].sum(0) if (lab == i).any() else w[r.integers(len(cells))]
                p = []
                near = np.full(46, 3e4)
                for _k in range(14):                   # steeds de kleur die het meeste scheelt
                    gain = (np.maximum(near[:, None] - d, 0) * tot[:, None]).sum(0); gain[0] = -1; gain[p] = -1
                    q = int(np.argmax(gain)); p.append(q); near = np.minimum(near, d[:, q])
                pals.append(p)
            cost = np.stack([w @ d[:, p].min(1) for p in pals], 1)
            new = cost.argmin(1)
            if (new == lab).all():
                break
            lab = new
        c = cost.min(1).sum()
        if best is None or c < best[0]:
            best = (c, [sorted(p) for p in pals], {k: int(l) for k, l in zip(cells, lab)})
    print('kleurverschil per pixel (rms)', round(float(np.sqrt(best[0] / w.sum())), 2))
    return best[1], best[2]


def make_change(mount, crack, edge, low, pl, noarm, pn, cover, her, mrgb):
    ident = lambda a, pm: np.where(a > 0, a + np.where(np.kron(pm, np.ones((8, 8), int)) == 5, 30, 15), 0)
    start = mount.copy()
    lowid, armid = ident(low, pl), ident(noarm, pn)
    closed = lowid.copy()
    lids = make_lids(her)
    for e, (x0, y0, _, _) in enumerate(EYES):           # onder de sneeuw zijn haar ogen nog dicht
        img = np.block([[lids[e * 12], lids[e * 12 + 1]], [lids[e * 12 + 2], lids[e * 12 + 3]]])
        sl = np.s_[HY + y0 - 1:HY + y0 + 15, HX + x0 - 1:HX + x0 + 15]
        closed[sl] = np.where(img > 0, img + 30, closed[sl])
    target = np.where(cover, start, closed)
    target[:, 240:] = start[:, 240:]
    change = target != start
    cells = [(ty, tx) for ty in range(20) for tx in range(30) if change[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].any()]
    crackid = np.where(change & (crack != start), np.where(edge, GLOW, 7), 0)
    rgb = np.zeros((47, 3)); rgb[1:16], rgb[16:31], rgb[31:46], rgb[46] = mrgb[1:], her['palB'], her['palF'], (255, 220, 110)
    need, weight = {}, {}
    for ty, tx in cells:
        sl = np.s_[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
        n = np.bincount(np.concatenate([start[sl].ravel(), target[sl].ravel(), crackid[sl].ravel()]), minlength=47)
        need[ty, tx] = set(np.flatnonzero(n[1:46]) + 1); weight[ty, tx] = n
    pals, where = pack_palettes(need, weight, rgb)
    lut = {}
    for i, p in enumerate(pals):
        q = np.zeros(47, int)
        for k in range(1, 46):
            q[k] = p.index(k) + 1 if k in p else int(np.argmin([((rgb[k] - rgb[v]) ** 2).sum() for v in p])) + 1
        q[GLOW] = 15
        lut[i] = q
    lost = sum(weight[c][k] for c in cells for k in need[c] if k not in pals[where[c]])
    print('mengpaletten', len(pals), 'tiles', len(cells), 'benaderde pixels', lost)
    # wanneer: van de voet naar de top, met een grillige rand (klonten, geen blokken)
    r = np.random.default_rng(12)
    z = fnoise(r, 16) * 9 + fnoise(r, 6) * 7 + fnoise(r, 3) * 4 + r.random((H, W)) * 2.5
    z -= np.median(z)
    T = 25 + (150 - yy) * .43 + np.clip(z, -9, 9) + np.abs(xx - 120) * .03
    T[yy > 80] = np.minimum(T[yy > 80], 57)
    T = np.clip(T, 20, 88).astype(int)
    TC = np.minimum(26, np.hypot(xx - 120, (yy - 80) * 1.3) / 5.5).astype(int)
    def events(time, vals, sel):
        ev = []
        for n, (ty, tx) in enumerate(cells):
            sl = np.s_[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            for j, i in zip(*np.where(sel[sl])):
                ev.append((time[sl][j, i], r.integers(0, 1 << 20), n * 64 + j * 8 + i, lut[where[ty, tx]][vals[sl][j, i]]))
        ev.sort()
        count = np.cumsum(np.bincount([e[0] for e in ev], minlength=96))
        return np.array([e[2] for e in ev], '<u2'), np.array([e[3] for e in ev], np.uint8), count.astype('<u2')
    out = dict(change=events(T, target, change), crack=events(TC, crackid, crackid > 0))
    # tiles: vast deel van de berg, de veranderende tiles, en wat er na afloop onder de armen en oogleden zit
    static = mount.copy()
    for ty, tx in cells:
        static[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = 0
    sheet, maps = tiles_of([(static, 2)], 1024)
    m = maps[0]
    first = len(sheet)
    for n, (ty, tx) in enumerate(cells):
        sheet.append(lut[where[ty, tx]][start[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]])
        m[ty, tx] = first + n | (MIXFIRST + where[ty, tx]) << 12
    m[20] = m[19]
    final = m.copy()
    for ty, tx in cells:
        sl = np.s_[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
        if (np.where(cover[sl], target[sl], armid[sl]) != target[sl]).any():
            final[ty, tx] = len(sheet) | int(pn[ty, tx]) << 12
            sheet.append(noarm[sl])
    final[20] = final[19]
    assert len(sheet) <= 1024, len(sheet)
    diff = np.argwhere(final != m)[:, 0]
    assert not ((diff == 8) | (diff == 9)).any(), diff  # rij 0-9 ogen, 10+ armen
    src = [[(k + 32 if k < 16 else k - 15 + 64 if k < 31 else k - 30 + 80) for k in p] for p in pals]
    print('berg', len(sheet), 'tiles; pixels', len(out['change'][0]), 'barst', len(out['crack'][0]))
    return sheet, m, final, first, src, out


# ---------------------------------------------------------------- paletten
def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def grad(stops, n):
    out = []
    for i in range(n):
        p = i / (n - 1) * (len(stops) - 1)
        j = min(int(p), len(stops) - 2)
        out.append(mix(stops[j], stops[j + 1], p - j))
    return out


def light(c, mul, add=(0, 0, 0)):
    return tuple(min(255, max(0, c[i] * mul[i] + add[i])) for i in range(3))


def palettes():
    nsky = grad([(6, 8, 30), (14, 20, 58), (32, 38, 88), (62, 56, 112)], 10)
    asky = grad([(38, 44, 104), (110, 76, 134), (222, 118, 112), (255, 190, 112), (255, 226, 150)], 10)
    dsky = grad([(54, 128, 206), (96, 168, 226), (156, 206, 236), (222, 236, 228), (252, 240, 200)], 10)
    sky = [nsky + [(48, 52, 104), (94, 92, 148), (255, 255, 255), (200, 214, 255), (255, 236, 190)],
           asky + [None, None, (236, 220, 232), None, None], dsky + [None] * 5]
    # verloopkleur op de plek van melkweg/sterren in de dag: ongeveer de lucht op die hoogte
    for s, col in ((1, asky), (2, dsky)):
        for i, h in ((10, 3), (11, 4), (12, 1), (13, 4), (14, 6)):
            if sky[s][i] is None:
                sky[s][i] = mix(col[h], (255, 255, 255), .25 if i < 12 else 0)   # melkweg wordt een sliert wolk
    far = [(150, 142, 176), (112, 108, 152), (128, 128, 168), (128, 116, 142), (92, 86, 120), (112, 108, 138),
           (244, 246, 252), (186, 196, 224)]
    mount = [(246, 250, 252), (178, 196, 222), (244, 236, 214), (190, 170, 146), (200, 112, 92), (168, 84, 74), (112, 60, 60),
             (200, 140, 142), (154, 96, 108), (226, 190, 100), (190, 146, 70), (134, 98, 52),
             (128, 188, 162), (84, 144, 124), (44, 92, 92)]
    fore = [(170, 208, 96), (116, 172, 84), (76, 132, 76), (60, 104, 66), (188, 166, 132), (146, 122, 100), (92, 74, 70),
            (236, 206, 112), (176, 136, 70)]
    night, dawn = ((.26, .32, .56), (4, 6, 18)), ((.98, .74, .72), (14, 4, 8))
    nfar, ndawn = ((.24, .28, .50), (6, 8, 26)), ((.92, .66, .72), (22, 10, 14))
    out = {}
    out['Sky'] = [[(0, 0, 0)] + s for s in sky]
    out['Far'] = [[(0, 0, 0)] + [light(c, *nfar) for c in far], [(0, 0, 0)] + [light(c, *ndawn) for c in far], [(0, 0, 0)] + far]
    out['Mountain'] = [[(0, 0, 0)] + [light(c, *night) for c in mount], [(0, 0, 0)] + [light(c, *dawn) for c in mount], [(0, 0, 0)] + mount]
    out['Land'] = [[(0, 0, 0)] + [light(c, (.16, .22, .36), (2, 4, 12)) for c in fore], [(0, 0, 0)] + [light(c, *dawn) for c in fore],
                   [(0, 0, 0)] + fore]
    return {k: [(p + [(0, 0, 0)] * 16)[:16] for p in v] for k, v in out.items()}


OBJ = {'Sun': [(0, 0, 0), (255, 255, 236), (255, 240, 170), (255, 212, 104), (252, 178, 92), (240, 148, 96)],
       'Cantuta': [(0, 0, 0), (112, 176, 84), (56, 104, 60), (248, 128, 112), (222, 52, 72), (255, 214, 92), (232, 156, 48)],
       'Lila': [(0, 0, 0), (112, 176, 84), (56, 104, 60), (252, 206, 236), (222, 128, 196), (255, 240, 176), (240, 190, 88)]}


def rgb15(c):
    r, g, b = (min(31, int(round(v / 255 * 31))) for v in c)
    return r | g << 5 | b << 10


# ---------------------------------------------------------------- tiles en tilemaps
def tiles_of(layers, limit):
    """layers: (beeld, palet); geeft tilesheet (tile 0 leeg) + tilemaps van 32x32 (rij 20 = rij 19, tegen schudden)."""
    sheet, idx, maps = [np.zeros((8, 8), int)], {}, []
    idx[sheet[0].tobytes()] = (0, 0)
    for img, pal in layers:
        m = np.zeros((32, 32), np.uint16)
        for ty in range(20):
            for tx in range(32):
                t = img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].astype(int)
                if t.tobytes() not in idx:
                    k = len(sheet)
                    sheet.append(t)
                    for fl, v in ((0, t), (0x400, t[:, ::-1]), (0x800, t[::-1]), (0xC00, t[::-1, ::-1])):
                        idx.setdefault(v.astype(int).tobytes(), (k, fl))
                k, fl = idx[t.tobytes()]
                m[ty, tx] = k | fl | int(pal if np.isscalar(pal) else pal[ty, tx]) << 12 if k else 0
        m[20] = m[19]
        maps.append(m)
    assert len(sheet) <= limit, ('te veel tiles', len(sheet), limit)
    return sheet, maps


def save_indexed(img, path):
    im = Image.fromarray(img.astype(np.uint8), 'P')
    im.putpalette([v for i in range(16) for v in (i * 17,) * 3])
    im.save(path, bits=4)


def save_sheet(sheet, path):
    rows = -(-len(sheet) // 16)
    img = np.zeros((rows * 8, 128), int)
    for i, t in enumerate(sheet):
        img[i // 16 * 8:i // 16 * 8 + 8, i % 16 * 8:i % 16 * 8 + 8] = t
    save_indexed(img, path)


def main():
    sky, far, mount, fore = make_sky(), make_far(), make_mountain(), make_fore()
    pals = palettes()
    if len(sys.argv) > 1:
        big = Image.new('RGB', (240 * 3, 160 * 1))
        for s in range(3):
            a = np.zeros((H, W, 3))
            for img, name in ((sky, 'Sky'), (far, 'Far'), (mount, 'Mountain'), (fore, 'Land')):
                a = np.where((img > 0)[..., None], np.array(pals[name][s])[img], a)
            big.paste(Image.fromarray(a.astype(np.uint8)).crop((0, 0, 240, 160)), (240 * s, 0))
        big.resize((big.width * 2, big.height * 2), 0).save(sys.argv[1])
    her = make_her()
    low, pl = her_index(her['low'], her)
    noarm, pn = her_index(her['noarm'], her)
    # wat achter de akkers verdwijnt niet tekenen (scheelt tiles)
    cover = yy > np.array([fg_top(v) for v in range(W)])[None] + 16
    low[cover], noarm[cover] = 0, 0
    crack, edge = make_cracks(mount, her)
    cells = lambda a: a.reshape(20, 8, 32, 8).any((1, 3))
    crackcell = cells(edge)
    pc = np.where(crackcell, 6, 2)
    crack = np.where(np.kron(crackcell, np.ones((8, 8), bool)), crack, mount)
    if len(sys.argv) > 1:
        def show(img, pm):
            pp = np.zeros((7, 16, 3)); pp[2] = pals['Mountain'][2]; pp[6] = pals['Mountain'][2]; pp[6][4] = (255, 230, 120)
            pp[4][1:], pp[5][1:] = her['palB'], her['palF']
            a = pp[np.kron(pm, np.ones((8, 8), int)), img]
            a[img == 0] = (90, 150, 220)
            return Image.fromarray(a.astype(np.uint8)).crop((0, 0, 240, 160)).resize((720, 480), 0)
        o = Image.new('RGB', (1440, 960))
        for i, (a, b) in enumerate(((mount, np.full((20, 32), 2)), (crack, pc), (low, pl), (noarm, pn))):
            o.paste(show(a, b), (i % 2 * 720, i // 2 * 480))
        o.save(sys.argv[1].replace('.png', '_her.png'))
    for name, names, layers, limit in (('sky', ['sky', 'land'], [(sky, 0), (fore, 3)], 512), ('far', ['far'], [(far, 1)], 192)):
        sheet, maps = tiles_of(layers, limit)
        save_sheet(sheet, f'{OUT}/mamallpa_{name}.png')
        for m, nm in zip(maps, names):
            m.astype('<u2').tofile(f'{OUT}/mamallpa_{nm}_map.bin')
        print(name, len(sheet), 'tiles')
    sheet, m, final, first, mix, events = make_change(mount, crack, edge, low, pl, noarm, pn, cover, her, np.array(pals['Mountain'][2], float))
    save_sheet(sheet, f'{OUT}/mamallpa_mountain.png')
    m.astype('<u2').tofile(f'{OUT}/mamallpa_mountain_map.bin')
    final.astype('<u2').tofile(f'{OUT}/mamallpa_final_map.bin')
    for k, (pos, val, count) in events.items():
        pos.tofile(f'{OUT}/mamallpa_{k}_pos.bin'); val.tofile(f'{OUT}/mamallpa_{k}_val.bin'); count.tofile(f'{OUT}/mamallpa_{k}_count.bin')
    save_indexed(make_sun(), f'{OUT}/mamallpa_sun.png')
    save_indexed(make_flower(), f'{OUT}/mamallpa_flower.png')
    save_indexed(make_petal(), f'{OUT}/mamallpa_petal.png')
    save_sheet(make_arm_sheet(her, 'armL', 0, 54, [64]), f'{OUT}/mamallpa_arm_left.png')
    save_sheet(make_arm_sheet(her, 'armR', 66, 60, [64, 32]), f'{OUT}/mamallpa_arm_right.png')
    save_sheet((make_lids(her) + [np.zeros((8, 8), int)] * 8)[:32], f'{OUT}/mamallpa_lids.png')
    save_sheet((make_rocks() + [np.zeros((8, 8), int)] * 14)[:16], f'{OUT}/mamallpa_rock.png')
    top = [int(np.argmax(mount[:, x] > 0)) for x in range(240)]
    slots = [(int(x), int(fg_top(x)) + 11 * k + 1) for x, k in FLOWERS]
    with open(f'{REPO}/src/data/mamallpa_intro_pal.h', 'w') as f:
        f.write('// Gemaakt door tools/grounded/mamallpa_intro.py; niet met de hand aanpassen.\n')
        f.write(f'#define MAMALLPA_PEAK_X {int(np.argmin(top))}\n#define MAMALLPA_PEAK_Y {min(top)}\n\n')
        for k, v in pals.items():
            f.write(f'static const u16 sMamallpaPal_{k}[3][16] = // nacht, dageraad, dag\n{{\n')
            for p in v:
                f.write('    {' + ', '.join('0x%04X' % rgb15(c) for c in p) + '},\n')
            f.write('};\n')
        for k, v in (('Body', her['palB']), ('Face', her['palF'])):
            f.write(f'static const u16 sMamallpaPal_{k}[16] = {{0x0000, ' + ', '.join('0x%04X' % rgb15(c) for c in v) + '};\n')
        f.write(f'\n// mengpaletten (vanaf BG-palet {MIXFIRST}): plek van elke kleur in het BG-palet; kleur 15 = gloed\n#define MM_CHANGE_TILE {first}\n')
        f.write('static const u8 sMamallpa_MixSrc[][14] =\n{\n')
        for p in mix:
            f.write('    {' + ', '.join(str(v) for v in p + [p[0]] * (14 - len(p))) + '},\n')
        f.write('};\n')
        for k, v in OBJ.items():
            f.write(f'static const u16 sMamallpaPal_{k}[16] = {{' + ', '.join('0x%04X' % rgb15(c) for c in v) + '};\n')
        f.write('\n// bloemen: x en y van de voet, van het midden naar buiten\nstatic const u8 sMamallpaFlowers[][2] =\n{\n')
        for x, y in sorted(slots, key=lambda s: abs(s[0] - 120)):
            f.write(f'    {{{x}, {min(y, 158)}}},\n')
        f.write('};\n')


FLOWERS = [(118, 1), (134, 0), (100, 0), (150, 1), (84, 1), (112, 2), (166, 0), (66, 0), (178, 2), (72, 2), (194, 1), (48, 1),
           (208, 0), (32, 0), (222, 2), (24, 2), (232, 1), (10, 1), (142, 2), (54, 3)]

if __name__ == '__main__':
    main()
