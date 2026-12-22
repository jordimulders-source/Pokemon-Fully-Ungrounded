#!/usr/bin/env python3
"""Fully Ungrounded: art voor de opening (src/data/fu_opening.h): de landschappen van Sielo.

Elk landschap is één kant-en-klaar beeld van het videogeheugen (tiles in charblock 0-3, tilemaps vanaf screenblock 27), dat tijdens
het vorige landschap in het werkgeheugen klaargezet wordt en dan in één keer in beeld springt.
De grond is 512 breed en schuift per beeldlijn (hoe dichterbij, hoe sneller): zo vliegt de camera eroverheen.
Uitvoer: graphics/opening/<naam>.bin, src/data/fu_opening_pal.h. `python3.11 tools/grounded/opening.py [voorbeeldmap]`"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamallpa_intro import noise, clean, grad, mix, light, rgb15, BAYER, REPO
from realm_intro import puffs, pum_sky, pum_forest, pum_front, pack, frond
OUT = os.path.join(REPO, 'graphics/opening')
W = 256


def grid(h, w=W):
    y, x = np.mgrid[0:h, 0:w]
    return y, x, BAYER[y % 4, x % 4]


def wn(h, w, cell, seed):
    return noise((h, w), cell, seed, True)


def fbm(h, w, cell, seed, n=3):
    a = sum(wn(h, w, cell / 2 ** k, seed + k) * .5 ** k for k in range(n))
    return a / sum(.5 ** k for k in range(n))


# ---------------------------------------------------------------- bergen: een echt hoogteveld, van achter naar voren getekend
def relief(w, D, peaks, seed, base, tilt=.42, rough=16, h=160, sun=(-.7, .5, .5)):
    """peaks: (x, z, hoogte, breedte). Geeft per pixel (masker, licht 0..1, hoogte in px, z)."""
    z, x = np.mgrid[0:D, 0:w].astype(float)
    fb = fbm(D, w, 32, seed)
    rid = 1 - np.abs(fbm(D, w, 32, seed + 9, 2) * 2 - 1)
    rid2 = 1 - np.abs(wn(D, w, 12.8, seed + 17) * 2 - 1)
    H = np.zeros((D, w))
    for px, pz, ph, pw in peaks:
        dx = (x - px + w / 2) % w - w / 2
        dz = z - pz
        a = np.arctan2(dz, dx)
        r = np.hypot(dx / pw, dz / (pw * .8))
        spur = 1 - np.abs(((a * 7 / np.pi / 2 + px * .37 + (fb - .5) * 1.5) % 1) * 2 - 1)
        H = np.maximum(H, ph * np.clip(1 - r, 0, None) ** 1.15 + ph * .22 * (spur - .5) * np.clip(r * (1.1 - r), 0, None) * 4)
    H = np.clip(H + (rid - .5) * rough + (rid2 - .5) * rough * .55 + (fb - .5) * rough * .6, 0, None)
    gx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) / 2
    gz = np.gradient(H)[0]
    n = np.stack([-gx, np.ones_like(H) * .9, gz]); n /= np.linalg.norm(n, axis=0)
    L = np.array(sun); s = np.tensordot(L / np.linalg.norm(L), n, 1)
    mask = np.zeros((h, w), bool); sh = np.zeros((h, w)); al = np.zeros((h, w)); zz = np.zeros((h, w))
    for k in range(D - 1, -1, -1):
        top = base - H[k] - k * tilt
        for X in range(w):
            t, b = int(round(top[X])), int(round(base - k * tilt)) + 2
            t = max(t, 0)
            if t < b:
                mask[t:b, X] = True; sh[t:b, X] = s[k, X]; al[t:b, X] = H[k, X]; zz[t:b, X] = k
    return mask, sh, al, zz


def tone(v, n, d, lo=0., hi=1.):
    """0 = licht ... n-1 = donker, met een klein beetje dither"""
    return np.clip(np.floor((1 - (v - lo) / (hi - lo)) * n + (d - .5) * .55), 0, n - 1).astype(int)


def sky_grad(h, w, n, y1, seed, base=1):
    y, x, b = grid(h, w)
    return base + np.clip(np.floor(y / y1 * n + (b - .5) * .9), 0, n - 1).astype(int)


def clouds(img, w, items, base, tones, seed, flat=None):
    """stapelwolken: (x, y, breedte); platte onderkant"""
    r = np.random.default_rng(seed)
    for cx, cy, s in items:
        c = []
        for k in range(int(5 + s / 4)):
            u = r.uniform(-1, 1)
            c.append((cx + u * s, cy - (1 - u * u) * s * .30 * r.uniform(.2, 1), s * r.uniform(.16, .30) * (1.15 - .5 * abs(u))))
        c.sort(key=lambda q: q[1])
        t = puffs(img.shape[0], c, tones, base, seed, rough=.5, light_=(-.5, -.8, .35), dark=.9) if w == W else None
        cut = int(cy + s * .05)
        t[cut:] = 0
        img[t > 0] = t[t > 0]
    return img


# ---------------------------------------------------------------- 1. de zoutvlakte
def voronoi(u, v, size, seed, wrapu):
    """afstand tot de rand van de cel (0 = rand) en het celnummer; rooster met schuivende middens"""
    r = np.random.default_rng(seed)
    nu = int(round(wrapu / size))
    J = r.random((64, nu, 2)) * .62 + .19
    iu, iv = np.floor(u / size).astype(int), np.floor(v / size).astype(int)
    d1 = np.full(u.shape, 9e9); d2 = d1.copy(); idn = np.zeros(u.shape, int)
    for a in (-2, -1, 0, 1, 2):
        for b in (-1, 0, 1):
            cu, cv = iu + a, iv + b
            j = J[cv % 64, cu % nu]
            off = (cv % 2) * .5
            d = np.hypot((cu + j[..., 0] + off) * size - u, (cv + j[..., 1]) * size - v)
            near = d < d1
            d2 = np.where(near, d1, np.minimum(d2, d)); idn = np.where(near, (cu % nu) * 71 + cv * 13, idn); d1 = np.where(near, d, d1)
    return d2 - d1, idn


HOR = 78


def salt():
    # 1-6 lucht, 7-10 wolken, 11-13 zon/licht
    sky = sky_grad(160, W, 6, HOR, 3)
    clouds(sky, W, [(40, 40, 34), (150, 30, 44), (215, 52, 26), (96, 60, 20), (250, 64, 18), (180, 66, 16)], 7, 4, 5)
    sky[HOR:] = 6
    # verre vulkanen + hun spiegeling in het laagje water: 1-4 rots, 5-7 sneeuw, 8-11 spiegeling
    m, s, a, z = relief(W, 40, [(60, 20, 40, 52), (128, 24, 26, 44), (206, 18, 34, 60)], 40, HOR, tilt=.05, rough=7)
    y, x, b = grid(160)
    far = np.zeros((160, W), int)
    snow = a > 25 + (wn(160, W, 8, 44) - .5) * 9
    far[m] = np.where(snow, 5 + tone(s, 3, b, .2, .95), 1 + tone(s, 4, b, .1, .95))[m]
    far[HOR:] = 0
    for yy in range(1, 34):                            # gespiegeld, uitgerekt en gebroken door het zout
        src = far[HOR - 1 - int(yy * 1.15)] if HOR - 1 - int(yy * 1.15) >= 0 else np.zeros(W, int)
        sh = np.roll(src, 1 if (yy // 2) % 3 == 0 else 0)
        far[HOR + yy - 1] = np.where(sh == 0, 0, np.where(sh >= 5, 8 + (sh - 5 > 1), 10 + (sh > 2)))
    # de korst: zeshoeken in perspectief, 512 breed. 1-3 vlak, 4 rand licht, 5 rand schaduw, 6-9 water (spiegel van de lucht), 10 barst
    H = 160 - HOR
    yy, xx = np.mgrid[0:160, 0:512].astype(float)
    d = np.maximum(yy - HOR + 3, 1)
    Z = 900 / d
    u, v = (xx - 256) * Z / 90, Z * 1.7
    e, ident = voronoi(u + 4000, v, 9.0, 8, 9.0 * 999)
    px = Z / 90                                       # wereldmaat van een pixel
    r = (ident * 7919 % 101) / 101
    bb = BAYER[yy.astype(int) % 4, xx.astype(int) % 4]
    g = 1 + (r + (fbm(160, 512, 32, 12) - .5) * 1.3 > .55).astype(int) + (r > .86)
    ground = g.copy()
    wet = fbm(160, 512, 64, 15) + (26 - (yy - HOR)) * .012 > .60 + (bb - .5) * .03   # plassen, vooral verder weg
    refl = 6 + np.clip((yy - HOR) / 82 * 4 + (bb - .5) * .8, 0, 3).astype(int)
    ground = np.where(wet, refl, ground)
    ground = np.where(wet & (yy < HOR + 34), 0, ground)      # hier spiegelen de lucht en de vulkanen
    rim = e < np.maximum(.5, px * 1.5)
    ground = np.where(rim & ~(wet & (yy < HOR + 12)), 4, ground)
    e2, _ = voronoi(u + 4000, v - np.maximum(.9, px * 1.6), 9.0, 8, 9.0 * 999)
    ground = np.where((e2 < np.maximum(.55, px * 1.5)) & ~rim & (d > 9), 5, ground)
    fade = (yy - HOR) < 5                              # aan de horizon alleen glans
    ground = np.where(fade, np.where((yy - HOR) < 1, 4, np.where(wet, 0, 1)), ground)
    ground[:HOR] = 0
    # zoutbergjes vooraan
    front = np.zeros((160, W), int)
    n = wn(160, W, 5, 71)
    for cx, by, s in ((46, 150, 17), (92, 143, 11), (190, 156, 24)):
        for Y in range(int(by - s * 1.05), by + 1):
            k = max((Y - (by - s * 1.05)) / (s * 1.05), 0)
            hw = s * 1.25 * k ** 1.12
            for X in range(int(cx - hw), int(cx + hw) + 1):
                f = (X - cx) / max(hw, 1) + (n[Y % 160, X % W] - .5) * .7
                front[min(Y, 159), X % W] = 1 if f < -.15 else 2 if f < .3 else 3 if f < .75 else 4
        for X in range(int(cx - s * 1.2), int(cx + s * 1.9)):
            for Y in (by + 1, by + 2, by + 3):
                if Y < 160 and X < cx + s * 1.9 - (Y - by) * 4:
                    front[Y, X % W] = 5
    pal = [grad([(52, 116, 206), (104, 172, 232), (178, 220, 244), (232, 244, 248)], 6) + [(255, 255, 255), (238, 244, 252), (206, 222, 242), (170, 194, 228)],
           [(214, 158, 146), (184, 128, 138), (148, 104, 134), (116, 88, 128), (255, 255, 255), (226, 232, 248), (190, 200, 232),
            (240, 246, 252), (212, 226, 244), (196, 180, 208), (172, 156, 196)],
           [(246, 248, 252), (234, 238, 248), (222, 228, 242), (255, 255, 255), (164, 178, 214), (214, 234, 246), (176, 216, 242), (134, 190, 234), (98, 160, 222), (150, 168, 206)],
           [(255, 255, 255), (232, 238, 250), (192, 206, 234), (150, 168, 210), (186, 198, 226)]]
    return [sky, far, clean(ground, 1), front], pal


# ---------------------------------------------------------------- 2. de rode lagune
def lagoon():
    sky = sky_grad(160, W, 7, 84, 3)
    clouds(sky, W, [(30, 26, 30), (110, 44, 38), (196, 22, 40), (240, 54, 22), (160, 62, 18)], 8, 4, 15)
    sky[84:] = 7
    m, s, a, z = relief(W, 60, [(76, 30, 66, 62), (196, 26, 44, 60), (140, 40, 30, 50), (10, 30, 30, 48)], 70, 86, tilt=.06, rough=10, sun=(-.75, .45, .4))
    y, x, b = grid(160)
    snow = a > 46 + (wn(160, W, 8, 72) - .5) * 14
    band = ((a + (wn(160, W, 16, 73) - .5) * 14) // 9).astype(int) % 2
    far = np.zeros((160, W), int)
    far[m] = np.where(snow, 1 + tone(s, 3, b, .2, .95), 4 + tone(s, 4, b, .1, .95) + 4 * band)[m]
    far[86:] = 0
    # water, 512 breed: 1-6 rood, 7-9 borax, 10-11 glans, 12 spiegel van de berg
    yy, xx = np.mgrid[0:160, 0:512].astype(float)
    bb = BAYER[yy.astype(int) % 4, xx.astype(int) % 4]
    d = np.maximum(yy - 86 + 3, 1)
    Z = 900 / d
    gx, gz = (xx - 256) * Z / 90 + 200, Z * 4
    N = lambda cell, seed: noise((160, 512), 1, seed)  # vervangen hieronder door bemonstering in de wereld
    big = noise((420, 1200), 40, 80); sm = noise((420, 1200), 9, 77); str_ = noise((420, 1200), 5, 82)
    S = lambda t, sx, sz: t[(np.clip(gz * sz, 0, 1e6).astype(int)) % 420, (np.clip(gx * sx + 300, 0, 1e6).astype(int)) % 1200]
    isl = S(big, 1.6, 1.2) + (S(sm, 2.4, 2.4) - .5) * .28
    rip = S(str_, 1.0, 5.0)
    lev = (yy - 86) / 74
    water = 1 + np.clip(np.floor(lev * 5 + (S(big, 3, 2) - .5) * 2.4 + (bb - .5) * .7), 0, 5).astype(int)
    water = np.where(rip > .80, np.maximum(water - 1, 1), np.where(rip < .17, np.minimum(water + 1, 6), water))
    water = np.where((rip > .90) & (lev > .08), 10, water)
    t = .665
    water = np.where(isl > t - .02, 11, water)         # natte rand
    water = np.where(isl > t, np.where(isl > t + .10, 7, 8), water)
    e, _ = voronoi(gx + 900, gz, 3.4, 9, 3.4 * 999)
    water = np.where((isl > t + .02) & (e < np.maximum(.30, Z / 90 * 1.2)) & (d > 14), 9, water)
    water = np.where(yy < 88, 10, water)
    water[:86] = 0
    # oever vooraan: graspollen (ichu)
    front = np.zeros((160, W), int)
    r = np.random.default_rng(90)
    for cx, by, s in ((20, 164, 26), (52, 166, 20), (206, 165, 24), (236, 168, 30), (172, 168, 16)):
        for k in range(int(s * 4)):
            a0 = -np.pi / 2 + r.normal(0, .55)
            ln = s * r.uniform(.6, 1.15); c = 1 + int(r.integers(0, 4))
            X, Y = cx + r.uniform(-s * .3, s * .3), float(by)
            for i in range(int(ln)):
                if 0 <= int(Y) < 160:
                    front[int(Y), int(X) % W] = c if i < ln * .75 else max(c - 1, 1)
                X += np.cos(a0); Y += np.sin(a0); a0 += .02 * np.sign(np.cos(a0))
    pal = [grad([(72, 90, 170), (150, 126, 186), (232, 164, 170), (255, 206, 160), (255, 232, 184)], 7) + [(255, 244, 226), (255, 214, 190), (232, 170, 178), (180, 130, 170)],
           [(255, 248, 240), (240, 216, 220), (196, 172, 200), (226, 142, 92), (190, 104, 82), (146, 76, 78), (104, 58, 76), (244, 176, 112), (208, 128, 92), (164, 92, 86), (120, 68, 80)],
           grad([(250, 150, 110), (232, 92, 74), (206, 58, 60), (170, 38, 54), (124, 28, 50)], 6) + [(255, 246, 232), (244, 220, 208), (214, 176, 174), (255, 206, 160), (150, 40, 58)],
           [(250, 214, 110), (216, 164, 78), (156, 108, 62), (104, 70, 54)]]
    return [sky, far, clean(water, 1), front], pal


# ---------------------------------------------------------------- 3. de sneeuwbergen
def pine(img, cx, by, h, c, r):
    """spar met sneeuw: hangende takken in lagen; c = eerste van 5 kleuren (2 sneeuw, 3 groen)"""
    n = max(4, int(h / 9))
    jag = r.uniform(-.5, .5, 64)
    for Y in range(int(by - h), by + 1):
        k = (Y - (by - h)) / h
        wide = h * .34 * (k * .86 + .08)
        for X in range(int(cx - wide - 2), int(cx + wide) + 3):
            f = (X - cx) / max(wide, 1)
            q = k * n - abs(f) * .75 + jag[(X - int(cx)) % 64] * .28       # de takken hangen naar buiten toe omlaag
            tier = q % 1
            if abs(f) > .52 + .50 * tier or q < -.4:
                continue
            snow_ = tier > .30 and tier < .86 - .28 * max(f, -.2)
            v = (c if f < .05 else c + 1) if snow_ else c + 2 + (f > -.3) + (f > .3 or tier < .16)
            if 0 <= Y < 160:
                img[Y, X % img.shape[1]] = min(v, c + 4)


def snow():
    sky = sky_grad(160, W, 7, 120, 3)
    clouds(sky, W, [(60, 34, 30), (170, 48, 40), (240, 26, 24)], 8, 3, 25)
    y, x, b = grid(160)
    def rng_(peaks, seed, base, line, rough, D=80, tilt=.12):
        m, s, a, z = relief(W, D, peaks, seed, base, tilt=tilt, rough=rough, sun=(-.8, .42, .42))
        steep = wn(160, W, 6.4, seed + 3)
        rock = (s < .36 + (steep - .5) * .5) & (a > line)
        o = np.zeros((160, W), int)
        o[m] = np.where(rock, 6 + tone(s, 3, b, -.1, .6), 1 + tone(s, 5, b, .05, .98))[m]
        return o
    far = rng_([(48, 30, 74, 60), (126, 34, 100, 72), (204, 28, 80, 62), (250, 36, 56, 50)], 110, 122, 8, 15)
    far[122:] = np.where(far[122:] == 0, 3, far[122:])
    mid = rng_([(20, 22, 52, 58), (96, 16, 34, 60), (168, 24, 56, 64), (232, 14, 30, 50)], 130, 142, 6, 11, 56)
    r = np.random.default_rng(6)
    for k in range(60):
        X = int(r.integers(0, W)); col = np.where(mid[:, X] > 0)[0]
        by = int(r.uniform(118, 146))
        if len(col) and by > col[0] + 14:
            pine(mid, X, by, 9 + (by - 116) * .28, 9, r)
    mid[142:] = np.where(mid[142:] == 0, 2, mid[142:])
    front = np.zeros((160, W), int)
    n = fbm(160, W, 32, 140)
    top = 146 + 5 * np.sin(np.arange(W) * 2 * np.pi / W + 1) + 3 * np.sin(np.arange(W) * 6 * np.pi / W)
    for X in range(W):
        t = int(top[X])
        front[t:, X] = 1 + np.clip((np.arange(t, 160) - t) / 7 + (n[t:, X] - .5) * 3, 0, 2).astype(int)
    for X, h in ((14, 74), (38, 52), (120, 40), (186, 88), (214, 60), (240, 46)):
        pine(front, X, int(top[X]) + 5, h, 4, r)
    pal = [grad([(38, 84, 176), (84, 142, 214), (158, 202, 238), (222, 236, 248)], 7) + [(255, 255, 255), (226, 236, 250), (186, 206, 236)],
           grad([(250, 252, 255), (206, 224, 246), (160, 188, 230), (118, 150, 208)], 5) + [(122, 122, 158), (92, 94, 136), (68, 72, 116)],
           grad([(255, 255, 255), (216, 232, 250), (164, 194, 236), (108, 144, 206)], 5) + [(108, 104, 136), (78, 76, 112), (54, 56, 92), (232, 242, 252), (176, 202, 234), (62, 118, 118), (40, 88, 100), (26, 62, 82)],
           [(255, 255, 255), (222, 236, 250), (180, 206, 238), (244, 250, 255), (176, 204, 236), (48, 112, 104), (28, 80, 86), (16, 50, 66)]]
    return [sky, far, mid, front], pal


# ---------------------------------------------------------------- 4. de jungle
def jungle():
    sky, forest, front = pum_sky(), pum_forest(), pum_front()
    nd = grad([(94, 148, 190), (150, 192, 196), (222, 220, 168), (255, 226, 140)], 8)
    psky = nd + [nd[1], nd[3]] + [(238, 242, 226), (206, 224, 214), (112, 150, 150), (78, 122, 120)]
    v = [(214, 232, 110), (142, 198, 82), (86, 154, 74), (48, 110, 70), (30, 76, 62), (150, 112, 78), (112, 80, 64), (74, 54, 52),
         (150, 204, 86), (92, 156, 76), (56, 112, 68), (120, 192, 90), (62, 134, 74), (206, 112, 214), (255, 236, 150)]
    # tussenlaag: dichtbij, dikke stammen met lianen, sneller dan het bos
    near = np.zeros((160, W), int)
    r = np.random.default_rng(50)
    n = wn(160, W, 6.4, 51)
    for tx, w in ((34, 22), (150, 28)):
        for Y in range(160):
            c = tx + 4 * np.sin(Y / 30 + tx); hw = w / 2 + max(0, Y - 128) ** 1.35 * .16 + max(0, 26 - Y) * .3
            for X in range(int(c - hw), int(c + hw) + 1):
                f = (X - c) / hw + (n[Y, X % W] - .5) * .5
                near[Y, X % W] = 1 if f < -.55 else 2 if f < .1 else 3 if f < .6 else 4
                if n[Y, X % W] > .70 and f < .45:
                    near[Y, X % W] = 5 if f < -.2 else 6          # mos
    for X0, dx, dip in ((40, 108, 38), (158, 126, 52), (44, 100, 20)):   # lianen
        for i in range(dx * 2):
            k = i / (dx * 2)
            X, Y = X0 + dx * k, 6 + dip * 4 * k * (1 - k)
            near[int(Y):int(Y) + 2, int(X) % W] = (5, 7)
            if i % 9 == 0:
                for j in range(int(r.integers(3, 8))):
                    near[int(Y) + 2 + j, int(X + (j % 2)) % W] = 5 + (j % 2)
    crown = [(tx + r.uniform(-44, 44), r.uniform(-8, 13), r.uniform(9, 17)) for tx in (34, 150) for _ in range(16)]
    near = puffs(160, crown, 4, 5, 52, img=near, rough=.7)
    pal = [psky, v, [(134, 98, 74), (100, 70, 60), (68, 48, 50), (44, 32, 42), (112, 172, 78), (62, 128, 68), (34, 90, 60), (18, 58, 50)],
           [(58, 122, 70), (34, 84, 62), (18, 46, 44)]]
    return [sky, forest, near, front], pal


# ---------------------------------------------------------------- 5. de grote waterval
def falls():
    """BG3 het vallende water (schuift omlaag, rondlopend op 128), BG2 lucht en bovenrivier, BG1 rotsen en jungle, BG0 nevel"""
    y, x, b = grid(160)
    r = np.random.default_rng(61)
    X_ = np.arange(W)
    lip = 58 + 13 * np.cos((X_ - 128) * 2 * np.pi / W) + 2.5 * np.sin(X_ * 10 * np.pi / W + 1) + (np.repeat(r.random(W // 8), 8) - .5) * 5   # hoefijzer: het midden ligt verder weg
    yy, xx = np.mgrid[0:128, 0:W]
    pat = np.zeros((128, W))
    for cx, cy, a in ((2.56, 32, .42), (5.12, 64, .34), (12.8, 32, .34)):   # uitgerekte ruis, ook in de hoogte rondlopend
        gh, gw = 128 // cy, int(round(W / cx))
        g = r.random((gh, gw))
        u, v = xx / cx, yy / cy
        iu, iv = u.astype(int), v.astype(int); fu, fv = u - iu, v - iv
        fu, fv = fu * fu * (3 - 2 * fu), fv * fv * (3 - 2 * fv)
        G = lambda p, q: g[p % gh, q % gw]
        pat += a * ((G(iv, iu) * (1 - fu) + G(iv, iu + 1) * fu) * (1 - fv) + (G(iv + 1, iu) * (1 - fu) + G(iv + 1, iu + 1) * fu) * fv)
    pat = (pat - pat.min()) / (pat.max() - pat.min())
    col = np.interp(X_, np.arange(0, W + 1, 8), np.append(r.random(W // 8), .5))
    depth = np.exp(-((X_ - 128) / 34.) ** 2)            # de keel: donkerder
    wat = 1 + np.clip(np.floor((1 - pat) * 6 - .9 + col * 1.3 + depth * 1.3 + (BAYER[yy % 4, xx % 4] - .5) * .3), 0, 6).astype(int)
    wat = np.concatenate([wat, wat])
    sky = sky_grad(160, W, 5, 62, 3)
    clouds(sky, W, [(56, 16, 40), (176, 24, 46), (244, 10, 24)], 6, 3, 35)
    n1, n2 = fbm(160, W, 25.6, 63), wn(160, W, 5.12, 64)
    for X in range(W):                                  # verre bosrand en de rivier die over de lip komt
        t = int(lip[X] - 13 - 5 * n1[20, X] - 2 * n2[30, X])
        for Y in range(t, int(lip[X]) - 5):
            sky[Y, X] = 9 if n2[Y, X] > .55 and Y < t + 5 else 10
        sky[int(lip[X]) - 5:int(lip[X]) + 1, X] = (11, 12, 11, 12, 13, 13)
        sky[int(lip[X]) + 1:, X] = 0
    rock = np.zeros((160, W), int)
    holes = [(-6, 20), (46, 62), (86, 172), (194, 206), (232, 250)]                 # tussen de laatste en de eerste geen rots
    tr = [(lambda q, sd=sd: noise((160, 8), 9, sd)[:, 0])(0) for sd in range(80, 92)]
    ledge = [(X, int(Y)) for X, Y in ((30, 96), (72, 116), (184, 108), (222, 90), (78, 84), (190, 136), (38, 126), (214, 122))]
    for i, (a, c) in enumerate(zip([h[1] for h in holes[:-1]], [h[0] for h in holes[1:]])):
        for Y in range(30, 160):
            grow = max(0, Y - 100) * .10
            l = int(a - (tr[i][Y] - .5) * 9 - grow); q = int(c + (tr[i + 5][Y] - .5) * 9 + grow)
            for X in range(l, q + 1):
                XX = X % W
                if Y < lip[XX] - 1:
                    continue
                f = (X - l) / max(q - l, 1)
                s_ = n2[Y, XX] * .55 + n1[Y, XX] * .5 + (.5 - f) * .5 + (.12 if (Y + int(6 * n1[Y, XX])) % 13 < 3 else 0)
                rock[Y, XX] = 1 if s_ > .84 else 2 if s_ > .62 else 3 if s_ > .40 else 4
    cr = []
    for i, (a, c) in enumerate(zip([h[1] for h in holes[:-1]], [h[0] for h in holes[1:]])):
        for _ in range(20):                             # oerwoud op de rand
            X = r.uniform(a - 3, c + 3)
            cr.append((X, lip[int(X) % W] - r.uniform(-3, 13), r.uniform(4, 8)))
    for X, Y in ledge:                                  # begroeide richels in de wand
        for _ in range(6):
            cr.append((X + r.uniform(-9, 9), Y + r.uniform(-4, 4), r.uniform(3, 6)))
    cr.sort(key=lambda q: q[1])
    rock = puffs(160, cr, 4, 5, 69, img=rock, rough=.6)
    for X, Y in ledge + [(33, 62), (74, 66), (184, 66), (219, 62)]:       # hangplanten
        for k in range(7):
            XX = int(X + r.uniform(-9, 9)) % W
            for j in range(int(r.integers(6, 20))):
                if Y + j < 160 and rock[Y + j, XX] in (1, 2, 3, 4):
                    rock[Y + j, XX] = 6 + (k % 2)
    c = []
    for y0 in np.arange(142, 184, 7):
        for k in range(12):
            c.append((k * 21.3 + r.uniform(-9, 9), y0 + 8 * np.sin(k * 2.1) - 10 * np.exp(-((k * 21.3 - 128) / 50) ** 2) + r.uniform(-5, 5), r.uniform(9, 19)))
    mist = puffs(160, c, 4, 1, 70, rough=.5, dark=.75, light_=(-.3, -.95, .3))
    pal = [grad([(255, 255, 255), (224, 242, 252), (176, 216, 242), (122, 178, 226), (84, 136, 200)], 7),
           grad([(56, 128, 212), (122, 184, 234), (208, 234, 244)], 5) + [(255, 255, 255), (228, 240, 252), (190, 216, 242), (92, 150, 96), (52, 104, 88), (96, 160, 206), (150, 202, 232), (236, 248, 255)],
           [(150, 134, 122), (112, 98, 100), (78, 68, 80), (48, 42, 60), (150, 206, 92), (90, 158, 76), (48, 112, 70), (28, 76, 62)],
           [(255, 255, 255), (236, 246, 254), (206, 228, 246), (172, 206, 236)]]
    return [wat, sky, clean(rock, 1), mist], pal


# ---------------------------------------------------------------- inpakken
# ---------------------------------------------------------------- de schermen: New moves!!, New regional forms!!, New evolutions!!, And...
# Letters: dezelfde blokletters als FULLY UNGROUNDED op het titelscherm. Achtergrond: de snelheidslijnen van het dubbelgevecht (BG3, BG2),
# elk scherm in een eigen kleur. BG1 wolken of balken, BG0 letters. Namen onder de Pokemon hebben elk een eigen kleur (3-6, 10, 11):
# de game kleurt ze pas in als de Pokemon er is.
from titelscherm import G as BLOCK
BLOCK = dict(BLOCK)
BLOCK.update({
    'M': '###.....### ####...#### #####.##### ########### ########### ###.###.### ###..#..### ###.....### ###.....### ###.....### ###.....###',
    'W': '###.....### ###.....### ###.....### ###.....### ###..#..### ###.###.### ########### ########### #####.##### ####...#### ###.....###',
    'V': '###..### ###..### ###..### ###..### ###..### ###..### ###..### ###..### .######. ..####.. ..####..',
    'S': '.######. ######## ###..### ###..... #######. .####### ....#### ....#### ###..### ######## .######.',
    'I': '###..... ###..... ###..... ###..... ###..... ###..... ###..... ###..... ###..... ###..... ###.....',
    'T': '######## ######## ..####.. ..####.. ..####.. ..####.. ..####.. ..####.. ..####.. ..####.. ..####..',
    'P': '#######. ######## ###..### ###..### ###..### ######## #######. ###..... ###..... ###..... ###.....',
    'A': '..####.. .######. ###..### ###..### ###..### ######## ######## ###..### ###..### ###..### ###..###',
    'C': '.######. ######## ###..### ###..... ###..... ###..... ###..... ###..... ###..### ######## .######.',
    '!': '###..... ###..... ###..... ###..... ###..... ###..... ###..... ........ ........ ###..... ###.....',
    '.': '........ ........ ........ ........ ........ ........ ........ ........ ........ ###..... ###.....'})
PROMO_NAMES = {'promo_forms': ['Vileplume', 'Poliwrath', 'Altaria', 'Alakazam'],
               'promo_evos': ['Ledinaut', 'Krassault', 'Shuppetto', 'Krickestro', 'Sunova', 'Dundragoon']}
PROMO_AT = {'promo_forms': [(60, 77), (180, 77), (60, 149), (180, 149)],
            'promo_evos': [(42, 77), (120, 77), (198, 77), (42, 149), (120, 149), (198, 149)]}


def double(g):
    """Scale2x: vergroten zonder kartels, hoeken blijven pixelhoeken"""
    u, d = np.pad(g, ((1, 0), (0, 0)))[:-1], np.pad(g, ((0, 1), (0, 0)))[1:]
    l, r = np.pad(g, ((0, 0), (1, 0)))[:, :-1], np.pad(g, ((0, 0), (0, 1)))[:, 1:]
    q = np.zeros((g.shape[0] * 2, g.shape[1] * 2), bool)
    q[0::2, 0::2] = np.where((l == u) & (l != d) & (u != r), u, g)
    q[0::2, 1::2] = np.where((u == r) & (u != l) & (r != d), r, g)
    q[1::2, 0::2] = np.where((d == l) & (d != r) & (l != u), l, g)
    q[1::2, 1::2] = np.where((r == d) & (r != u) & (d != l), d, g)
    return q


def lettering(text, doubles):
    out = []
    for ch in text:
        if ch == ' ':
            out.append(np.zeros((11, 5), bool)); continue
        g = np.array([[q == '#' for q in r] for r in BLOCK[ch].split()])
        out += [g[:, :np.where(g.any(0))[0].max() + 1], np.zeros((11, 2), bool)]
    m = np.pad(np.concatenate(out[:-1], 1), 1)
    for _ in range(doubles):
        m = double(m)
    e = 1 << doubles
    return m[e:-e, e:-e]


def grow(m, d):
    out = m.copy()
    for a in range(-d, d + 1):
        for b in range(-d, d + 1):
            if a * a + b * b <= d * d + 1:
                out |= np.roll(np.roll(m, a, 0), b, 1)
    return out


TITLE = [(255, 252, 224), (255, 222, 98), (242, 160, 40)]


def title(img, text, cx, y, doubles, ids, edge=None):
    """licht boven, donker onder, donkere rand die onderaan dikker is: zoals op het titelscherm"""
    l = lettering(text, doubles); h, w = l.shape; x = cx - w // 2
    print(text, w, 'x', h)
    m = np.zeros((160, W), bool); m[y:y + h, x:x + w] = l
    e = edge or 1 << doubles
    o = grow(m, e)
    for k in range(1, e + 1):
        o |= np.roll(o, 1, 0)
    k = (np.mgrid[0:160, 0:W][0] - y) / h
    if ids[3]:
        img[o] = ids[3]
    img[m] = np.where(k < .3, ids[0], np.where(k < .55, ids[1], ids[2]))[m]
    return img


def promo(name, tones, streak, cloud, parts):
    back = streaks(7, ((64, 16, .5), (128, 8, .3), (64, 4, .3)), 0, 8)
    fast = streaks(8, ((64, 4, .6), (128, 2, .5)), .60, 4)
    mid, top = np.zeros((160, W), int), np.zeros((160, W), int)
    for t, y0, dbl in parts:
        title(top, t, 120, y0, dbl, (1, 2, 7, 8))
    bar = cloud[2]
    if name in PROMO_AT:                               # balken op BG1, namen op BG0 (voor de Pokemon langs)
        font = np.array(Image.open(os.path.join(REPO, 'graphics/fonts/latin_normal.png')))
        for y0 in (77, 149):
            mid[y0:y0 + 11] = 1; mid[y0] = 2; mid[y0 + 10] = 2
        for k, (nm, (cx, y0)) in enumerate(zip(PROMO_NAMES[name], PROMO_AT[name])):
            glyphs = []
            for ch in nm:                              # het gewone font van de game
                i = (0xBB + ord(ch) - 65) if ch.isupper() else (0xD5 + ord(ch) - 97)
                g = font[i // 16 * 16:i // 16 * 16 + 16, i % 16 * 16:i % 16 * 16 + 16] == 1
                glyphs += [g[:, :np.where(g.any(0))[0].max() + 1], np.zeros((16, 1), bool)]
            m = np.concatenate(glyphs, 1)[3:min(14, 162 - y0)]
            full = np.zeros((160, W), bool); x0 = int(cx - m.shape[1] / 2)
            full[y0 + 1:y0 + 1 + m.shape[0], x0:x0 + m.shape[1]] = m
            top[grow(full, 1) & (mid == 1)] = 12; top[full] = (3, 4, 5, 6, 10, 11)[k]
        edge = [bar, mix(bar, (255, 255, 255), .5)]
    else:                                              # dezelfde wolkenrand als in het gevecht
        r = np.random.default_rng(12)
        c = [(k * 16 + r.uniform(-6, 6), y0 + r.uniform(-7, 7), r.uniform(10, 20)) for y0 in (168, -4) for k in range(16)]
        mid = puffs(160, c, 4, 1, 13, rough=.6, dark=1.0, light_=(0, -.6, .5))
        edge = grad(cloud, 4)
    ink = (22, 16, 44)
    text = TITLE[:2] + [(255, 255, 255)] * 4 + [TITLE[2], ink, ink, (255, 255, 255), (255, 255, 255), bar]
    return [back, fast, mid, top], [grad(tones, 8), grad(streak, 4), edge, text]


def promo_moves():
    return promo('promo_moves', [(66, 10, 30), (132, 20, 36), (200, 44, 34), (238, 104, 40), (255, 178, 84)], [(255, 196, 70), (255, 230, 140), (255, 250, 220)],
                 [(110, 26, 46), (78, 16, 40), (50, 10, 32), (28, 6, 22)], [('NEW MOVES!!', 40, 1)])


def promo_forms():
    return promo('promo_forms', [(6, 26, 48), (8, 52, 76), (12, 90, 104), (28, 134, 130), (92, 188, 164)], [(50, 160, 146), (96, 200, 172), (176, 236, 206)],
                 [(16, 70, 84), (12, 52, 68), (8, 36, 54), (4, 20, 34)], [('NEW REGIONAL FORMS!!', 2, 0)])


def promo_evos():
    return promo('promo_evos', [(16, 8, 46), (36, 16, 84), (66, 32, 132), (104, 56, 178), (160, 108, 220)], [(122, 72, 196), (164, 112, 226), (212, 172, 250)],
                 [(58, 30, 104), (42, 20, 80), (28, 12, 58), (14, 6, 34)], [('NEW EVOLUTIONS!!', 2, 0)])


def sphere(img, cx, cy, r, first, n, seed, bands=0., rough=3., sun=(-.62, -.62, .48)):
    """bol met licht van linksboven, in n tinten (licht naar donker), met banden of vlekken"""
    Y, X = np.mgrid[0:160, 0:W].astype(float)
    x, y = (X - cx) / r, (Y - cy) / r
    q = x * x + y * y; m = q < 1
    z = np.sqrt(np.clip(1 - q, 0, 1))
    v = 1 - np.clip(x * sun[0] + y * sun[1] + z * sun[2], -.15, 1)
    nz = fbm(160, W, 24, seed) - .5
    v = v * (n - .6) + nz * rough + bands * np.sin(y * 9 + x * 2.6 + nz * 6)
    v = v + (BAYER[Y.astype(int) % 4, X.astype(int) % 4] - .5) * .8
    img[m] = (first + np.clip(np.floor(v), 0, n - 1)).astype(int)[m]
    return m


def ring(img, cx, cy, a, b, tilt, ids, body):
    """ring om een planeet: eerst alles, dan het deel achter de bol weg"""
    Y, X = np.mgrid[0:160, 0:W].astype(float)
    c, s_ = np.cos(tilt), np.sin(tilt)
    u, v = (X - cx) * c + (Y - cy) * s_, -(X - cx) * s_ + (Y - cy) * c
    e = np.hypot(u / a, v / b)
    on = (e > .74) & (e < 1) & (~body | (v > 0))
    img[on] = np.where(e > .95, ids[2], np.where(e > .88, ids[0], np.where(e > .85, ids[2], ids[1])))[on]
    return on


def promo_space():
    """And... (zwart), A new type!! met het Cosmic-logo (de ringplaneet), daarna de ruimte zelf. Zelfde soort hemel als het titelscherm."""
    Y, X = np.mgrid[0:160, 0:W].astype(float)
    d = BAYER[Y.astype(int) % 4, X.astype(int) % 4] - .5
    n = fbm(160, W, 64, 21)
    band = np.exp(-((Y - 78 - 26 * np.sin((X + 30) * 2 * np.pi / W)) / 30) ** 2)      # nevelband, sluit rond op 256
    v = band * (n * 2.1 - .35) * 7 + d * .9
    sky = 1 + np.clip(np.floor(v + .6), 0, 7).astype(int)
    r = np.random.default_rng(5)
    for k in range(110):
        x, y, b = r.integers(0, W), r.integers(0, 160), r.random()
        sky[y, x] = 9 if b > .45 else 10
        if b > .93:
            for a_, b_ in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                sky[(y + a_) % 160, (x + b_) % W] = 11
            sky[y, x] = 9
    far = np.zeros((160, W), int)
    sphere(far, 214, 170, 74, 1, 6, 33, bands=.55, rough=2.2)
    m = sphere(far, 42, 40, 17, 7, 5, 8, bands=.5, rough=1.2)
    ring(far, 42, 40, 32, 9, -.42, (12, 13, 14), m)
    sphere(far, 132, 24, 7, 12, 3, 9, rough=2.)
    logo = np.zeros((160, W), int)
    m = sphere(logo, 120, 92, 33, 1, 6, 12, bands=.35, rough=1.4)
    on = ring(logo, 120, 92, 74, 21, -.42, (7, 8, 9), m)
    logo[grow(m | on, 2) & ~(m | on)] = 10
    title(logo, 'COSMIC', 120, 82, 1, (11, 12, 13, 10), 3)
    top = np.zeros((160, W), int)
    title(top, 'A NEW TYPE!!', 120, 12, 1, (1, 2, 3, 4))
    word = lettering('AND...', 1); x0 = 120 - word.shape[1] // 2
    cols = np.zeros(word.shape, int); cols[word] = 5
    left = word.shape[1] - (3 * 6 + 2 * 4)
    for k in range(3):
        cols[:, left + k * 10:left + k * 10 + 6][word[:, left + k * 10:left + k * 10 + 6]] = 6 + k
    top[64:64 + word.shape[0], x0:x0 + word.shape[1]] = cols
    dark = [(6, 7, 24), (12, 12, 40), (22, 18, 60), (36, 26, 84), (54, 36, 110), (78, 50, 138), (108, 70, 164), (144, 100, 190)]
    P = [dark + [(255, 255, 255), (150, 160, 214), (120, 130, 200)],
         grad([(176, 236, 232), (84, 176, 200), (40, 104, 160), (24, 54, 112), (10, 20, 56)], 6) + grad([(255, 224, 170), (238, 150, 104), (176, 78, 90), (70, 28, 64)], 5) + [(238, 226, 214), (184, 164, 178), (104, 88, 124)],
         grad([(150, 176, 255), (88, 108, 214), (56, 64, 144), (34, 40, 100), (18, 20, 60)], 6) + [(255, 255, 255), (196, 204, 250), (112, 122, 200), (10, 10, 32), (255, 255, 255), (232, 236, 255), (176, 186, 240)],
         TITLE + [(22, 16, 44)] + [(255, 255, 255)] * 4]
    return [sky, far, logo, top], P


NAMES = ['salt', 'lagoon', 'snow', 'jungle', 'falls', 'duel', 'promo_moves', 'promo_forms', 'promo_evos', 'promo_space']
# laag -> eerste charblock; de lagen staan in één geheugenbeeld van 64 KB (tiles t/m 0xD7FF, tilemaps vanaf screenblock 27)
def pack_scene(name, layers):
    ram = np.zeros(0x10000, np.uint8)
    cnt, screen, pos = [], 27, 0
    order = sorted(range(4), key=lambda i: 0)
    base = 0
    for i, img in enumerate(layers):
        wide = img.shape[1] == 512
        parts = [img[:, :256], img[:, 256:]] if wide else [img]
        sheet, maps = pack([(p, i) for p in parts], 1024, f'{name} {i}')
        if base + len(sheet) * 32 > 0xD800:
            raise SystemExit(f'{name}: te groot, laag {i}, {base // 32 + len(sheet)} van 1728 tiles')
        cb = base // 0x4000
        off = (base - cb * 0x4000) // 32
        if off + len(sheet) > 1024:
            base = (cb + 1) * 0x4000; cb += 1; off = 0
        for k, t in enumerate(sheet):
            f = t.reshape(-1).astype(np.uint8)
            ram[base + k * 32:base + k * 32 + 32] = f[0::2] | f[1::2] << 4
        for mp in maps:
            mp = np.where((mp & 0x3FF) > 0, mp + off, off).astype('<u2')     # tile 0 van elke laag is leeg
            if img.shape[0] == 160:                                        # onderrand doortrekken
                mp[20:26] = mp[19]; mp[26:32] = mp[0]
            ram[screen * 0x800 + (len(cnt) == i) * 0:(screen + 1) * 0x800] = np.frombuffer(mp.tobytes(), np.uint8)
            screen += 1
        cnt.append((3 - i) | cb << 2 | (screen - len(maps)) << 8 | (1 << 14 if wide else 0))
        base += len(sheet) * 32
    print(name, 'totaal', base // 32, 'tiles van 1728')
    ram[:0x8000].tofile(f'{OUT}/{name}_a.bin')           # twee helften: compresSmol kan geen 64 KB aan
    ram[0x8000:].tofile(f'{OUT}/{name}_b.bin')
    return cnt


def shot(layers, pal, cam=0):
    a = np.zeros((160, 240, 3), np.uint8)
    for img, p in zip(layers, pal):
        pp = np.array([(0, 0, 0)] + [tuple(int(v) for v in c) for c in p] + [(255, 0, 255)] * 16, np.uint8)
        im = np.roll(img, -cam, 1)[:160, :240] if img.shape[1] == 256 else img[:160, 136:376]
        a = np.where((im > 0)[..., None], pp[im], a)
    return Image.fromarray(a)


# ---------------------------------------------------------------- het dubbelgevecht: snelheidslijnen en projectielen
def streaks(seed, cells, thr, n):
    """256 x 128, rondlopend in beide richtingen; schuin (2 opzij, 1 omlaag)"""
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:128, 0:W]
    p = np.zeros((128, W)); tot = 0
    for cx, cy, a in cells:
        gh, gw = int(128 / cy), W // cx
        g = r.random((gh, gw))
        u, v = x / cx, y / cy
        iu, iv = u.astype(int), v.astype(int); fu, fv = u - iu, v - iv
        fu = fu * fu * (3 - 2 * fu)
        G = lambda q, w_: g[q % gh, w_ % gw]
        p += a * ((G(iv, iu) * (1 - fu) + G(iv, iu + 1) * fu) * (1 - fv) + (G(iv + 1, iu) * (1 - fu) + G(iv + 1, iu + 1) * fu) * fv)
        tot += a
    p = (p / tot - thr) / (1 - thr)
    img = np.where(p < 0, 0, 1 + np.clip(np.floor(p * 1.5 * n + (BAYER[y % 4, x % 4] - .5) * .5), 0, n - 1)).astype(int)
    out = np.zeros_like(img)
    for Y in range(128):
        out[Y] = np.roll(img[Y], 2 * Y)
    return np.concatenate([out, out])


BEAM = [(255, 255, 238), (255, 240, 130), (255, 200, 40), (240, 140, 24)]


def duel():
    back = streaks(7, ((64, 16, .5), (128, 8, .3), (64, 4, .3)), 0, 8)
    fast = streaks(8, ((64, 4, .6), (128, 2, .5)), .60, 4)
    r = np.random.default_rng(12)
    c = [(k * 16 + r.uniform(-6, 6), y0 + r.uniform(-7, 7), r.uniform(10, 20)) for y0 in (166, 0) for k in range(16)]
    edge = puffs(160, c, 4, 1, 13, rough=.6, dark=1.0, light_=(0, -.6, .5))
    foe = [grad([(14, 10, 40), (34, 20, 82), (66, 34, 130), (108, 56, 178), (164, 104, 220)], 8), grad([(176, 90, 226), (226, 150, 246), (255, 224, 255)], 4),
           BEAM, grad([(58, 20, 74), (40, 14, 56), (26, 8, 40), (14, 4, 26)], 4)]
    # Charge Beam: vier getekende beelden onder elkaar (64 hoog), geen lus: hij begint als punt bij de snavel en zwelt aan
    beam = np.zeros((256, W), int)
    X = np.arange(W)
    for f in range(4):
        r_ = np.random.default_rng(40 + f)
        rough = np.interp(X, np.arange(0, W + 8, 8), r_.uniform(-1, 1, W // 8 + 1))      # rafelige rand, elk beeld anders
        grow = np.clip(X / 34, 0, 1) ** .7
        w_ = .8 + grow * (12 + 1.6 * np.sin(X * np.pi / 32 - f * np.pi / 2) + 1.5 * rough)
        c0 = 31.5 + grow * 1.2 * np.sin(X * np.pi / 40 + f * np.pi / 2)
        for Y in range(64):
            q = np.abs(Y - c0) / w_
            beam[f * 64 + Y] = np.select([q < .42, q < .64, q < .84, q < 1], [1, 2, 3, 4], 0)
        for s_ in (-1, 1):                             # bliksem die uit de punt springt en om de straal slaat
            pts = r_.uniform(1, 16, W // 7 + 2); pts[0] = 0
            i = X // 7; k = X / 7 - i
            y_ = c0 + s_ * np.clip(X / 26, 0, 1) * (10 + pts[i] + (pts[i + 1] - pts[i]) * k)
            for x_ in range(1, W):
                lo, hi = sorted((int(y_[x_ - 1]), int(y_[x_])))
                for Y in range(max(lo, 1), min(hi, 62) + 1):
                    beam[f * 64 + Y, x_] = 1
                    if beam[f * 64 + Y + 1, x_] == 0:
                        beam[f * 64 + Y + 1, x_] = 3
    return [back, fast, beam, edge], foe


OURS = [grad([(12, 18, 66), (24, 44, 124), (38, 92, 190), (70, 160, 232), (170, 226, 250)], 8), grad([(255, 214, 90), (255, 236, 150), (255, 252, 224)], 4),
        BEAM, grad([(24, 40, 104), (16, 28, 78), (10, 18, 54), (4, 8, 32)], 4)]


def projectiles():
    """losse sprites, elk met een eigen palet van 5-6 tinten; alles gerekend, niets getekend"""
    y, x = np.mgrid[0:64, 0:64].astype(float)
    dx, dy = x - 31.5, y - 31.5
    r, a = np.hypot(dx, dy), np.arctan2(dy, dx)
    d = BAYER[y.astype(int) % 4, x.astype(int) % 4]
    out = {}
    for f in range(2):                                 # Flash Cannon: lichtbal met stralen
        ray = np.abs(((a * 8 / np.pi / 2 + f * .5) % 1) * 2 - 1)
        v = np.maximum(1.35 - r / 19, (1.02 - r / 31) * ray ** 2.2)
        out[f'light{f}'] = np.where(v < .12, 0, 1 + np.clip(np.floor((1 - v) * 5 + (d - .5) * .6), 0, 4)).astype(int)
        n = noise((64, 64), 9, 30 + f)                 # Shadow Ball: donkere kern, paarse rand die walmt
        rr = r + (n - .5) * 13 * np.clip((r - 12) / 14, 0, 1)
        sw = np.sin(a * 3 + r * .28 + f * np.pi)
        c = np.where(rr < 20, np.where(sw > .55, 4, 5), np.where(rr < 23, 2, np.where(rr < 25, 1, np.where(rr < 28, 3, np.where(rr < 31, 4, 0)))))
        out[f'shadow{f}'] = np.where((np.hypot(dx + 8, dy + 9) < 4.5), 1, np.where(np.hypot(dx + 8, dy + 9) < 7, 2, c)).astype(int)
    e = np.hypot(dx / .62, dy)                         # Psybeam: ring, schuin gezien
    out['ring'] = np.where((e > 24) & (e < 31), np.where(e < 26, 3, np.where(e < 29, 1, 2)), 0).astype(int)
    sp = np.zeros((64, 64), int)                       # vonk 16x16 (2 standen) linksboven
    for f, s in ((0, 7), (1, 4)):
        for Y in range(16):
            for X in range(16):
                p, q = abs(X - 7.5), abs(Y - 7.5)
                v = (p ** .55 + q ** .55) / (s ** .55)
                sp[Y, X + f * 16] = 1 if v < .75 else 2 if v < 1.0 else 3 if v < 1.15 else 0
    out['spark'] = sp[:16, :32]
    PAL = {'light': [(255, 255, 255), (232, 246, 255), (180, 220, 246), (128, 176, 226), (92, 128, 190)],
           'shadow': [(244, 214, 255), (196, 118, 232), (134, 62, 184), (78, 32, 122), (34, 12, 58)],
           'ring': [(255, 236, 255), (246, 130, 214), (150, 70, 200)],
           'beam': BEAM}
    return out, PAL


# ---------------------------------------------------------------- de scherf: drie schaduwen in een gebroken beeld
P0 = (122, 80)                                        # hier komen de drie breuken samen
ENDS = [(-1, 58), (240, 34), (96, 160)]                # links, rechts, onder
SPR = os.path.join(REPO, 'docs/concept/sprites')
MODELS = ['hanan_pacha/gemini/r7.png', 'kay_pacha/referenties/gemini_gekozen_r10a.png', 'uku_pacha/gemini/r2.png']


def model_box(path):
    a = np.array(Image.open(os.path.join(SPR, path)).convert('RGB')).min(2) < 225
    ys, xs = np.where(a)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def shards():
    from realm_intro import silhouette, make_flame, yak_deep, compose, frond
    y, x = np.mgrid[0:160, 0:240].astype(float)
    b = BAYER[y.astype(int) % 4, x.astype(int) % 4]
    def side(p, q):                                    # afstand tot de breuklijn p-q (teken = kant)
        ux, uy = q[0] - p[0], q[1] - p[1]; l = np.hypot(ux, uy)
        return ((x - p[0]) * uy - (y - p[1]) * ux) / l
    L, R, D = (side(P0, e) for e in ENDS)
    jag = (noise((160, 240), 5, 3) - .5) * 1.5
    up = (L <= 0) & (R >= 0) if False else None
    ang = np.arctan2(y - P0[1], x - P0[0])
    aL, aR, aD = (np.arctan2(e[1] - P0[1], e[0] - P0[0]) for e in ENDS)
    reg = np.where((ang > aR) & (ang <= aD), 2, np.where((ang > aD) | (ang <= aL), 1, 0))   # 0 Kunturay, 1 Pumakay, 2 Yakuray
    dist = np.full((160, 240), 99.)
    for e in ENDS:
        ux, uy = e[0] - P0[0], e[1] - P0[1]; l = np.hypot(ux, uy)
        k = ((x - P0[0]) * ux + (y - P0[1]) * uy) / l
        dist = np.where(k > -2, np.minimum(dist, np.abs((x - P0[0]) * uy - (y - P0[1]) * ux) / l), dist)
    crack = dist + jag < 1.9
    # --- Kunturay: de zon erachter
    sx, sy = 118, 26
    r = np.hypot(x - sx, y - sy); a = np.arctan2(y - sy, x - sx)
    ray = ((a * 11 / np.pi + .3 * np.sin(a * 5)) % 2) < .8 + .15 * np.sin(a * 7)
    lev = np.clip((r - 36) / 100 + (b - .5) * .10, 0, .999)
    g = np.array(grad([(255, 236, 130), (255, 190, 70), (246, 124, 44), (206, 66, 40), (140, 34, 44), (78, 20, 44)], 12), float)
    g2 = np.array(grad([(255, 252, 200), (255, 224, 110), (255, 170, 66), (240, 108, 50), (190, 58, 48), (116, 32, 48)], 12), float)
    kun = np.where(ray[..., None], g2[(lev * 12).astype(int)], g[(lev * 12).astype(int)])
    kun[r < 38] = (255, 248, 190); kun[r < 34 - b * 3] = (255, 255, 238)
    # --- Pumakay: tussen de bladeren
    v = [(214, 232, 110), (142, 198, 82), (86, 154, 74), (48, 110, 70), (30, 76, 62), (150, 112, 78), (112, 80, 64), (74, 54, 52),
         (150, 204, 86), (92, 156, 76), (56, 112, 68), (120, 192, 90), (62, 134, 74), (206, 112, 214), (255, 236, 150)]
    rr = np.hypot(x - 58, (y - 104))
    glow = np.clip(1 - rr / 92 + (b - .5) * .12, 0, .999)
    gp = np.array(grad([(10, 40, 40), (22, 78, 58), (58, 134, 70), (134, 194, 84), (226, 240, 140)], 10), float)
    pum = gp[(glow * 10).astype(int)]
    lf = np.zeros((160, W), int); rg = np.random.default_rng(4)
    for k in range(34):                                # krans van varens en bladeren rondom hem
        t = k / 34 * 2 * np.pi
        px, py = 58 + np.cos(t) * 76, 108 + np.sin(t) * 62
        frond(lf, px, py, int(rg.uniform(26, 40)), np.arctan2(108 - py, 58 - px) + rg.uniform(-.5, .5), 1 + 2 * int(rg.integers(0, 3)), curl=.03, leaf=8)
    lp = np.array([(0, 0, 0), (70, 150, 74), (40, 108, 66), (112, 182, 78), (66, 136, 70), (26, 82, 60), (14, 54, 48)], float)
    m = lf[:, :240] > 0; far_ = np.hypot(x - 58, y - 108) > 34
    pum[m & far_] = lp[lf[:, :240]][m & far_]
    # --- Yakuray: de blauwe vlammen
    gy = np.array(grad([(4, 8, 28), (10, 26, 62), (20, 62, 112), (46, 126, 172), (120, 214, 226)], 10), float)
    fl = np.zeros((160, 240))
    for cx, cy, w_, h_ in ((146, 176, 40, 128), (172, 180, 44, 160), (206, 178, 48, 168), (234, 176, 40, 150), (120, 176, 30, 90), (190, 180, 40, 172)):
        up_ = np.clip((cy - y) / h_, 0, 1.4)
        n = noise((160, 240), 11, int(cx)) ; n2 = noise((160, 240), 5, int(cx) + 1)
        cxx = cx + 5 * np.sin(up_ * 6 + cx)
        hw = w_ * np.clip(1 - up_, 0, None) ** .8 * .9 + .1
        fl = np.maximum(fl, 1.15 * (1 - np.abs(x - cxx) / hw) - up_ * .35 - (n * .6 + n2 * .3 - .45) * (.3 + up_ * 1.3))
    yak = gy[(np.clip(fl * 1.05 + .06 + (b - .5) * .07, 0, .999) * 10).astype(int)]
    out = np.where((reg == 0)[..., None], kun, np.where((reg == 1)[..., None], pum, yak))
    # --- de schaduwen: omtrek van de gekozen modellen
    eyes, info = [], []
    DARK = [(26, 8, 14), (3, 16, 18), (2, 6, 20)]
    # plaats van het beeld (linksboven, breedte), ogen in het model (512-schaal), kleur van de ogen
    SPEC = [((61, -6), 118, [(183, 173)], (255, 250, 200)),
            ((8, 58), 104, [(592 - 512, 166), (632 - 512, 163)], (214, 255, 120)),
            ((141, 52), 96, [(1128 - 1024, 146), (1350 - 1024, 63)], (170, 255, 250))]
    dark = np.zeros((160, 240), bool)
    for i, ((ox, oy), w_, ev, col) in enumerate(SPEC):
        x0, y0, x1, y1 = model_box(MODELS[i])
        if i == 2:
            x1 = x0 + int(.886 * (y1 - y0))                # zonder zijn spookvlam (die hoort niet bij de schaduw)
        f = Image.open(os.path.join(SPR, MODELS[i])).size[0]
        h_ = int(round(w_ * (y1 - y0) / (x1 - x0)))
        s_ = silhouette(MODELS[i], w_, h_, i == 2)
        if i == 2:                                       # restjes van zijn vlam: weg wat dunner is dan 5 pixels aan de rechterkant
            from PIL import ImageFilter
            b_ = np.array(Image.fromarray((s_ * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))) > 0
            s_ = np.where((np.arange(w_)[None] > w_ * .80) & (np.arange(h_)[:, None] > h_ * .55), s_ & b_, s_)
        for Y in range(h_):
            for X in range(w_):
                if s_[Y, X] and 0 <= oy + Y < 160 and 0 <= ox + X < 240 and reg[oy + Y, ox + X] == i:
                    dark[oy + Y, ox + X] = True; out[oy + Y, ox + X] = DARK[i]
        es = []
        for ex, ey in ev:
            px = ox + (ex * f / 512 - x0) * w_ / (x1 - x0); py = oy + (ey * f / 512 - y0) * h_ / (y1 - y0)
            es.append((int(round(px)), int(round(py))))
        eyes.append(es); info.append(col)
        print('ogen', i, es, 'hoogte', h_)
    # paletten: per scherf 80 kleuren, daarna 5 oogkleuren (oog, gloed) en zwart op 0
    idx = np.zeros((160, 240), np.uint8); pal = [(0, 0, 0)] * 256
    from mamallpa_intro import kmeans, quant
    for i in range(3):
        px = out[(reg == i) & ~crack]
        u = np.unique((np.round(px / 8)).astype(int) * 8, axis=0).astype(float)
        c = u if len(u) <= 76 else kmeans(px[::3], 76)
        for k, q in enumerate(c):
            pal[1 + i * 80 + k] = tuple(np.clip(q, 0, 255))
        qd = ((out[..., None, :] - np.array(c)[None, None]) ** 2).sum(3).argmin(2)
        mm = (reg == i) & ~crack
        idx[mm] = (1 + i * 80 + qd)[mm]
        for n_, (ex, ey) in enumerate(eyes[i]):
            shape = [(-1, 0), (0, 0), (1, 0), (0, 1), (1, 1)] if n_ == 0 or i == 2 else [(-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1)]
            if i == 0:
                shape = [(-1, 0), (0, 0), (1, 0), (0, 1)]
            for dx, dy in shape:
                idx[ey + dy, ex + dx] = 78 + i * 80         # oog
        pal[78 + i * 80] = DARK[i]
        pal[79 + i * 80] = info[i]                           # niet in beeld: de kleur waar het oog naartoe gaat
        pal[80 + i * 80] = DARK[i]
    return idx, pal, reg, crack, eyes


# ---------------------------------------------------------------- Mamallpa, heel groot
def big():
    from mamallpa_intro import MODEL, kmeans
    im = Image.open(MODEL).convert('RGB')
    s = im.size[0] / 300.
    # uitsnede rond haar hoofd en handen
    cw = 186 * s; ch = cw * 160 / 240
    cx, cy = 146 * s, 66 * s
    box = (int(cx - cw / 2), int(cy - ch * .42), int(cx + cw / 2), int(cy + ch * .58))
    pad = Image.new('RGB', (im.size[0] + 800, im.size[1] + 800), (255, 255, 255)); pad.paste(im, (400, 400))
    from PIL import ImageDraw
    ImageDraw.floodfill(pad, (0, 0), (255, 0, 255), thresh=60)
    c = pad.crop(tuple(v + 400 for v in box))
    a = np.array(c).astype(float); m = (a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] > 200)
    al = np.array(Image.fromarray(((~m) * 255).astype(np.uint8)).resize((240, 160), Image.BOX)) > 127
    rgb = np.array(Image.fromarray(np.where(m[..., None], 0, a).astype(np.uint8)).resize((240, 160), Image.BOX)).astype(float)
    wt = np.array(Image.fromarray(((~m) * 255).astype(np.uint8)).resize((240, 160), Image.BOX)).astype(float) / 255
    rgb = rgb / np.maximum(wt, .3)[..., None]
    y, x = np.mgrid[0:160, 0:240].astype(float); b = BAYER[y.astype(int) % 4, x.astype(int) % 4]
    r = np.hypot(x - 120, (y - 62) * 1.05); an = np.arctan2(y - 62, x - 120)
    ray = ((an * 13 / np.pi + .25 * np.sin(an * 6)) % 2) < .85
    v = np.clip((r - 40) / 110 + (b - .5) * .10 - ray * .10, 0, .999)
    g = np.array(grad([(255, 244, 190), (255, 206, 120), (240, 140, 96), (176, 84, 110), (92, 52, 112), (36, 30, 84)], 14), float)
    bg = g[(v * 14).astype(int)]
    return np.where(al[..., None], rgb, bg), al


def save8(idx, pal, name):
    """240 x 160 met 256 kleuren, als 600 'tiles' in geheugenvolgorde (mode 4)"""
    flat = idx.reshape(-1).astype(np.uint8)
    sheet = np.concatenate([flat[k * 64:k * 64 + 64].reshape(8, 8) for k in range(600)])
    im = Image.fromarray(sheet, 'P')
    im.putpalette(sum([[int(v) for v in c] for c in pal], []))
    im.save(f'{OUT}/{name}.png')


def quant8(out, regions, first=1):
    """regions: (masker, aantal kleuren); geeft index en palet"""
    from mamallpa_intro import kmeans
    idx = np.zeros(out.shape[:2], np.uint8); pal = [(0, 0, 0)] * 256
    for m, n in regions:
        px = out[m]
        u = np.unique(np.round(px / 8) * 8, axis=0)
        c = u if len(u) <= n else kmeans(px[::2], n)
        idx[m] = first + ((px[:, None] - np.asarray(c, float)[None]) ** 2).sum(2).argmin(1)
        for k, q in enumerate(c):
            pal[first + k] = tuple(np.clip(q, 0, 255))
        first += n
    return idx, pal


def tiles8(img):
    return [img[a:a + 8, b:b + 8] for a in range(0, img.shape[0], 8) for b in range(0, img.shape[1], 8)]


def write_extra(f):
    from mamallpa_intro import save_sheet
    arr = lambda c: ', '.join('0x%04X' % rgb15(tuple(int(v) for v in q)) for q in c)
    # de scherf
    idx, pal, reg, crack, eyes = shards()
    even = np.zeros_like(crack)                        # de game tekent per twee pixels: randen op even kolommen
    for Y in range(160):
        for i in range(3):
            xs = np.where((reg[Y] == i) & ~crack[Y])[0]
            if len(xs):
                even[Y, (xs.min() + 1) & ~1:(xs.max() + 1) & ~1] = True
    idx[~even] = 0
    save8(idx, pal, 'shards')
    f.write('static const u16 sShardPal[256] = {' + arr(pal) + '};\n// per beeldlijn: [Pumakay tot, Kunturay van, tot, Yakuray van] (leeg = van >= tot)\nstatic const u8 sShardSpans[160][4] =\n{\n')
    for Y in range(160):
        sp = []
        for i in (1, 0, 2):
            xs = np.where((reg[Y] == i) & ~crack[Y])[0]
            sp.append((int(xs.min()), int(xs.max()) + 1) if len(xs) else (240, 0))
        f.write('    {%d, %d, %d, %d},\n' % (sp[0][1], sp[1][0], sp[1][1], sp[2][0]))
    f.write('};\n')
    # Mamallpa: haar ogen (laatste 16 kleuren) lichten eerst op
    a, al = big()
    y, x = np.mgrid[0:160, 0:240]
    eye = al & (a.min(2) > 150) & (((x > 73) & (x < 92)) | ((x > 105) & (x < 131))) & (y > 47) & (y < 66)
    for lo, hi in ((73, 92), (105, 131)):              # ook de pupil en alles binnen het oogwit
        for Y in range(160):
            xs = np.where(eye[Y, lo:hi])[0]
            if len(xs):
                eye[Y, lo + xs.min():lo + xs.max() + 1] = True
    idx, pal = quant8(a, [(~al, 60), (al & ~eye, 170), (eye, 16)])
    save8(idx, pal, 'mamallpa')
    f.write('static const u16 sBigPal[256] = {' + arr(pal) + '};\n')
    # projectielen
    pr, P = projectiles()
    sheet = sum((tiles8(pr[k]) for k in ('light0', 'light1', 'shadow0', 'shadow1', 'ring')), [])
    sheet += tiles8(pr['spark'][:, :16]) + tiles8(pr['spark'][:, 16:])
    save_sheet(sheet, f'{OUT}/projectiles.png')
    f.write('static const u16 sProjPal[4][16] =\n{\n' + ''.join('    {0, ' + arr((list(P[k]) + [(0, 0, 0)] * 15)[:15]) + '},\n' for k in ('light', 'shadow', 'ring', 'beam')) + '};\n')
    f.write('static const u16 sLandPal_duelOurs[4][16] =\n{\n' + ''.join('    {0, ' + arr((list(p) + [(0, 0, 0)] * 15)[:15]) + '},\n' for p in OURS) + '};\n')
    # leven in de landschappen: Flamigo (de overworldsprite) en sneeuw
    fl = np.array(Image.open(os.path.join(REPO, 'graphics/pokemon/flamigo/overworld.png')))
    side = fl[:, 160:192]
    flake = np.zeros((8, 8), int); flake[2:5, 3:4] = 1; flake[3, 2:5] = 1
    flake2 = np.zeros((8, 8), int); flake2[2:6, 2:6] = 1; flake2[(2, 2, 5, 5), (2, 5, 2, 5)] = 0
    save_sheet(tiles8(side) + [flake, flake2], f'{OUT}/life.png')


def main():
    os.makedirs(OUT, exist_ok=True)
    prev = sys.argv[1] if len(sys.argv) > 1 else None
    only = sys.argv[2].split(',') if len(sys.argv) > 2 else NAMES
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex:
        made = dict(zip(only, ex.map(make, only)))
    res = {}
    for nm in only:
        layers, pal = made[nm]
        if prev:
            shot(layers, pal).resize((480, 320), 0).save(f'{prev}/land_{nm}.png')
        res[nm] = (pack_scene(nm, layers), pal)
    if only != NAMES:
        return
    with open(f'{REPO}/src/data/fu_opening_pal.h', 'w') as f:
        f.write('// Gemaakt door tools/grounded/opening.py; niet met de hand aanpassen.\n')
        for nm, (cnt, pal) in res.items():
            f.write(f'static const u16 sLandCnt_{nm}[4] = {{' + ', '.join('0x%04X' % c for c in cnt) + '};   // BG3, BG2, BG1, BG0\n')
            f.write(f'static const u16 sLandPal_{nm}[4][16] =\n{{\n')
            for p in pal:
                q = [(0, 0, 0)] + [tuple(int(v) for v in c) for c in p]
                f.write('    {' + ', '.join('0x%04X' % rgb15(c) for c in (q + [(0, 0, 0)] * 16)[:16]) + '},\n')
            f.write('};\n')
        write_extra(f)


def make(nm):
    return globals()[nm]()


if __name__ == '__main__':
    main()
