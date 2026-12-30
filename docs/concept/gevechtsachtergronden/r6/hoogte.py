#!/usr/bin/env python3
"""Ronde 6, groep hoogte: sneeuwtoppen, hoogvlakte, bergroute, kleurenberg. Bouwen: python3 bouw.py hoogte [scene]"""
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import (Scene, schijf, platform, heel, grens, onder, puffs, pine, fbm, wn, noise, voronoi, clean, xx, yy, DI, vrij, bodem, VRIJ,
                                   W, H, L, HOR, FOE, ME)
X_ = np.arange(W)
GOLF = lambda n, f=0.: np.sin(X_ * 2 * np.pi / W * n + f)


# ---------------------------------------------------------------- gereedschap
def licht(c, m, plus):
    """kleur onder ander licht: vermenigvuldigen per kanaal, een deel grijs erdoor, dan optillen"""
    c = np.array(c, float); g = c @ (.3, .55, .15)
    return tuple(int(v) for v in np.clip((c * (1 - m[3]) + g * m[3]) * m[:3] + plus, 0, 255))


class Sfeer:
    """tekent met dagkleuren; avond en nacht volgen uit twee lichtsoorten"""
    def __init__(q, s, av, na): q.s, q.av, q.na = s, (np.array(av[:4]), np.array(av[4:])), (np.array(na[:4]), np.array(na[4:]))
    def __call__(q, *dag): return q.s.k(list(dag), [licht(c, *q.av) for c in dag], [licht(c, *q.na) for c in dag])


def lijn(pts, ruw=0., seed=1, cel=5):
    """hoekige lijn door (x, y)-punten die rondloopt; geeft y per kolom"""
    p = sorted(pts); p = [(p[-1][0] - W, p[-1][1])] + p + [(p[0][0] + W, p[0][1])]
    y = np.interp(X_, [a for a, _ in p], [b for _, b in p])
    return y + (wn(160, W, cel, seed)[7] - .5) * 2 * ruw


def vlak(pts):
    """gevulde veelhoek, loopt rond"""
    b = Image.new('1', (W * 3, H)); d = ImageDraw.Draw(b)
    for k in range(3): d.polygon([(x + W * k, y) for x, y in pts], fill=1)
    m = np.asarray(b)[:, W:2 * W].copy(); return m & (np.roll(m, 1, 1) | np.roll(m, -1, 1))   # geen uitsteeksels van een pixel


def klif(s, top, hoog, c, seed, cel=8., plat=1.25, waar=None):
    """rotsrichel zoals op onze kaarten: gestapelde stenen. c = licht, midden, donker, voeg. top en hoog per kolom"""
    top = np.round(np.broadcast_to(top, (W,))).astype(int); d = yy - top[None]; hoog = np.broadcast_to(hoog, (W,))[None]
    m = (d >= 0) & (d < hoog)
    if waar is not None: m &= waar
    _, idn = voronoi(xx + 0. , d * plat + 400., cel, seed, float(W)); v = grens(idn)
    r = np.where(np.roll(v, 1, 0) | np.roll(v, 1, 1), 0, np.where(np.roll(v, -1, 0) | np.roll(v, -1, 1), 2, 1))
    b = np.where(v, c + 3, c + r); b = np.where((d >= hoog - 1.5), c + 3, b); b = np.where((d < 1), c + 2, b)
    s.img[m] = b[m]; return m


def kei(s, x, y, w, h, c, seed):
    """rotsblok met voet op y: lichtkant links boven, zijvlak rechts, contour"""
    r = np.random.default_rng(seed); j = lambda a: r.uniform(-a, a)
    om = [(x - w, y), (x - w * (.95 + j(.05)), y - h * .5), (x - w * .5, y - h * (.95 + j(.05))), (x + w * .25, y - h), (x + w * .85, y - h * (.62 + j(.1))), (x + w, y - 1), (x + w * .7, y + 1), (x - w * .6, y + 1)]
    m = vlak(om); knik = [(x - w * .35, y - h * .55), (x + w * .45, y - h * .6)]
    boven = vlak([om[1], om[2], om[3], om[4], knik[1], knik[0]]) & m; zij = vlak([knik[1], om[4], om[5], om[6], (x + w * .3, y + 1)]) & m
    s.img[m] = c + 1; s.img[zij] = c + 2; s.img[boven] = c
    s.img[m & (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1) | ~np.roll(m, -1, 0)) & (yy > y - h * .62)] = c + 3
    return m


def pol(s, x, y, l, c, seed, n=7, breed=1.1):
    """graspol: sprieten uit een punt; c = licht, midden, donker"""
    r = np.random.default_rng(seed)
    for k in range(n):
        a = (k / (n - 1) - .5) * 2 * breed; q = l * (1 - .35 * abs(k / (n - 1) - .5) * 2) * r.uniform(.85, 1.1)
        for i in range(int(q)):
            f = i / q; X, Y = int(round(x + (k - n / 2) * .7 + np.sin(a) * i * (.35 + .65 * f))), int(round(y - i * np.cos(a * f)))
            if 0 <= Y < H: s.img[Y, X % W] = c + (2 if f < .3 else 1 if f < .72 or a > .5 else 0)


def boom(s, x, voet, r_, c, st, seed):
    """ronde boom van onze kaart: stam plus kruin met contour. c = 4 kleuren (de laatste is contour)"""
    s.img[int(voet - r_):voet + 1, x - 1:x + 1] = st; s.img[int(voet - r_):voet + 1, x + 1] = st + 1
    y0 = voet - r_ * 1.75
    t = puffs(160, [(x, y0, r_ * .8), (x - r_ * .5, y0 + r_ * .3, r_ * .6), (x + r_ * .5, y0 + r_ * .3, r_ * .6), (x - r_ * .1, y0 - r_ * .35, r_ * .62)], 3, 1, seed, rough=.3)[:H]
    m = t > 0; s.img[m] = c + t[m] - 1; s.img[m & (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1) | ~np.roll(m, -1, 0))] = c + 3


def buiten(rand=4): return (schijf(FOE, rand) > 1) & (schijf(ME, rand) > 1)


# ---------------------------------------------------------------- detailronde: DET[0] = True tekent de nieuwe afwerking
DET = [False]
VER = [0]                                                # versienummer binnen de detailronde (4, 5: feedback op versie 3)
GEEN = (0, 0, 0, 0, [(0, 0, 0)] * 3)


def detail(f, naam, wolken=False, ver=0):
    """nieuwe versie van een scene met de afwerking van de detailronde; de oude versies blijven gelijk"""
    def g():
        DET[0], VRIJ[0], VER[0] = True, wolken, ver
        try: s = f()
        finally: DET[0] = VRIJ[0] = False; VER[0] = 0
        s.naam = naam; s.zacht = True; return s
    g.__name__ = naam; return g


def alleen_nacht(s, st):
    """sterren (kleur st en st + 1) bestaan alleen in het nachtbeeld"""
    n = s.img.copy(); m = (s.img == st) | (s.img == st + 1); s.img[m] = L; s.anders = {2: n}


def cactus3(s, x, voet, h, d, armen, c, grond):
    """zuilcactus met ronde ellebogen, een stam die niet overal even dik is, en een voet in het zand. armen = (kant, hoogte elleboog 0-1, lengte, uitstap)"""
    m = np.zeros((H, W), bool); u = np.zeros((H, W)); best = np.full((H, W), 9.)
    sch = ((xx - x - 5) / (d + 8.)) ** 2 + ((yy - voet - .3) / 2.1) ** 2 < 1; s.img[sch] = grond
    def buis(pts, r_):
        for px, py, k in pts:
            q = np.hypot(xx - px, yy - py) / (r_ * k); w = (q < 1) & (q < best); m[q < 1] = True; best[w] = q[w]; u[w] = ((xx - px) * .92 + (yy - py) * .38)[w] / (r_ * k)
    for kant, k_, lang, uit in armen:
        ye = voet - h * k_; xa = x + kant * uit; r_ = d * .74; R = min(uit - 1, 5)
        p = [(x + kant * a, ye + .6 * np.sin(a / 2.), 1) for a in np.arange(0, uit - R, .5)] + [(xa - kant * R * (1 - np.sin(a)), ye - R * (1 - np.cos(a)), 1) for a in np.linspace(0, np.pi / 2, 14)]
        p += [(xa + kant * .5 * np.sin(b / 6.), ye - R - b, 1.02 - .16 * (b / max(lang - R, 1)) ** 4) for b in np.arange(0, lang - R + .1, .5)]; buis(p, r_)
    best[:] = 9.; buis([(x + .6 * np.sin(b / 11.), voet - b, (1 + .07 * np.sin(b / 4.3) - .10 * (b < 2) - .22 * max(0, b - h + d * 1.6) / d)) for b in np.arange(0, h - d, .5)], d + .3)
    m &= yy <= voet
    b = np.where(u < -.30, c, np.where(u < .42, c + 1, c + 2)); b = np.where((np.abs(u - .06) < .13) & (yy < voet - 1), c + 2, b)
    s.img[m] = b[m]; s.img[m & (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1) | ~np.roll(m, 1, 0))] = c + 3
    s.img[m & ~np.roll(m, -1, 0) & (yy < voet)] = c + 3
    dn = m & (u < -.30) & ((yy + xx) % 7 == 0) & np.roll(m, 1, 1) & np.roll(m, 2, 1); s.img[dn] = c + 1


def klif3(s, top, hoog, c, seed, cel, lip, schaduw):
    """rotsrichel met stenen van wisselende maat; waar `hoog` naar 0 gaat, loopt de richel uit in het gras"""
    t = np.round(np.broadcast_to(top, (W,))); d = yy - t[None]; h = np.round(np.broadcast_to(hoog, (W,)))[None]; h = np.where(h < 3, 0, h); m = (d >= 0) & (d < h)
    rek = cel * (.75 * GOLF(3, seed * 1.) + .10 * GOLF(8, seed * 2.))[None]
    _, idn = voronoi(xx + rek + d * .25 + 0., d * (1.05 + .25 * GOLF(4, seed)[None]) + 400. + cel * .4 * GOLF(5, seed)[None], cel, seed, float(W)); v = grens(idn)
    tint = (idn * 7 % 5 == 0)
    r = np.where(np.roll(v, 1, 0) | np.roll(v, 1, 1), 0, np.where(np.roll(v, -1, 0) | np.roll(v, -1, 1), 2, 1)); r = np.where(tint & (r == 1), 2, r)
    b = np.where(v, c + 3, c + r); b = np.where((d >= h - 1), c + 3, b); b = np.where(d < 1, np.where(v, c + 2, c), b); s.img[m] = b[m]
    s.img[(d >= -1) & (d < 0) & (h > 1)] = lip; s.img[(d >= h) & (d < h + 1.6) & (h > 2)] = schaduw; return m


# ---------------------------------------------------------------- 1. Sneeuwtoppen: op de top, boven een zee van wolken
ZAAD4 = 4
ZEE4, EIND4 = 32, 51                                     # versie 4 en 5: de wolkenzee beweegt op deze lijnen (tot EIND4)


def wolkenzee4(s, wo, sn):
    """onder en boven de grens dezelfde effen kleur, zodat je niet ziet waar het bewegen begint: stilstaande ronde koppen in de lichtste tint, daaronder drijvende schaduwbuiken,
    en onderaan de kleur van de sneeuw (het verloop is daar al sneeuw)"""
    q = np.random.default_rng(ZAAD4); env = 30.2 + .9 * GOLF(5, 1) + .7 * GOLF(9, 3)
    for X, h, b in ((20, 6, 9), (43, 4, 7), (67, 8.5, 11), (97, 5, 9), (124, 2.5, 7), (155, 10, 13), (193, 7, 9), (214, 3.5, 6), (240, 8, 11)):       # hoge koppen met kleinere ernaast, daartussen dalen
        for dx_, f, g in ((0, 1, .62), (-b * .72, .62, .5), (b * .66, .72, .5), (b * 1.25, .38, .42), (-b * 1.25, .3, .4)):
            u = ((X_ - X - dx_ + 128) % W - 128) / (b * g); env = np.where(np.abs(u) < 1, np.minimum(env, ZEE4 + 1 - (h * f + 1) * np.sqrt(np.clip(1 - u * u, 0, 1))), env)
    env = np.minimum(np.round(env), ZEE4 - 1)[None]; m = (yy >= env) & (yy < ZEE4)
    s.img[(yy >= env - 2) & (yy < env) & (s.img == sn)] = sn + 1; s.img[m] = wo                    # een zachte schaduw op de sneeuw houdt de wolk los van de berg
    zee = (yy >= ZEE4) & (yy < EIND4); s.img[zee] = wo
    X = q.uniform(0, 9); e_ = X + W - 12; i = 0          # trossen van twee tot vier ronde buiken, om en om hoog en laag; de schaduw is de tros min dezelfde tros naar linksboven geschoven
    while X < e_:
        Y = (40.6, 47.2, 43.4, 48.4, 41.4, 45.6)[i % 6] + q.uniform(-.6, .6); i += 1; n = int(q.integers(2, 5)); bol = []; x = X
        for j in range(n):
            rand_ = j in (0, n - 1); rx = q.uniform(5, 9.5) * (.78 if rand_ else 1); r_ = min(rx * q.uniform(.5, .66), Y - ZEE4 - 5.2)
            x += rx * .75 * (j > 0); bol.append((x, Y - (2.4 if rand_ and n > 2 else 0) + q.uniform(-.7, .7), rx, r_)); x += rx * .75
        X = x + q.uniform(-6, 5)
        def tros(ox, oy): return np.any([(((xx - A + ox + 128) % W - 128) / rx) ** 2 + ((yy - B + r_ + oy) / r_) ** 2 < 1 for A, B, rx, r_ in bol], 0)
        vorm = tros(0, 0) & zee & (yy >= ZEE4 + 2); s.img[vorm] = wo; sch = vorm & ~tros(1.3, 3.)
        s.img[sch] = wo + 1; s.img[sch & ~tros(1.6, 1.4) & np.roll(sch, 1, 1)] = wo + 2
    for k in (wo + 1, wo + 2): s.img[zee & (s.img >= k) & (s.img <= wo + 2) & ~heel(zee & (s.img >= k) & (s.img <= wo + 2), 10 if k == wo + 1 else 5)] = k - 1      # geen losse restjes
    s.img[zee & (yy >= EIND4 - 3.8 + 1.5 * GOLF(3, 2)[None] + 1.1 * GOLF(7)[None] + .6 * GOLF(13, 4)[None])] = L; s.img[(yy >= EIND4 - 2) & (yy < 54)] = L


def uitlopers5(s, sn, rk, vk):
    """lagere besneeuwde kammen die aan de berg vastzitten en tot in de wolken doorlopen"""
    berg = np.isin(s.img, range(sn, rk + 4)) & (yy < 38); f = np.zeros((H, W), int)
    def top(x, y, l_, r_, h=39):                         # zelfde opbouw als de grote berg: lichte kant links, graat, donkere kant met sneeuwgeulen rechts
        k = h - y; gr = [(x, y), (x + 1, y + k * .25), (x - 1, y + k * .45), (x + 2, y + k * .7), (x + 1, h)]
        li = vlak([(x, y), (x - l_ * .22, y + k * .17), (x - l_ * .40, y + k * .42), (x - l_ * .68, y + k * .60), (x - l_, h)] + gr[::-1]); re = vlak([(x, y), (x + r_ * .20, y + k * .22), (x + r_ * .42, y + k * .38), (x + r_ * .66, y + k * .66), (x + r_, h)] + gr[::-1])
        f[re] = rk + 1; f[li] = sn
        def st_(p, br, kl, w): f[vlak(p + [(a + c, b) for (a, b), c in zip(p, br)][::-1]) & w] = kl
        for u in (.16, .52): st_([(x + r_ * u * .5, y + k * (.12 + u * .5)), (x + r_ * (u * .5 + .16), y + k * (.45 + u * .35)), (x + r_ * (u * .5 + .30), h)], (1, 2.4, 4), sn + 2, re)
        st_([(x + r_ * .10, y + k * .3), (x + r_ * .22, y + k * .6), (x + r_ * .34, h)], (1, 1.6, 2), rk + 2, re)
        for u, br in ((.10, 2.6), (.46, 3.)):
            p = [(x - l_ * u, y + k * (.2 + u * .6)), (x - l_ * (u + .10), y + k * (.45 + u * .5)), (x - l_ * (u + .12), h)]; st_(p, (.5, br, br + 1.5), sn + 1, li); st_(p, (.3, br * .7, br * .5), rk, li)
    for p in ((224, 20, 24, 26), (7, 22, 22, 22), (206, 26, 16, 14), (32, 25, 14, 16), (180, 22, 20, 20), (50, 19, 24, 22), (81, 24, 18, 18)): top(*p)
    m = (f > 0) & ~berg; s.img[m] = f[m]


def sneeuwtoppen():
    s = Scene('sneeuwtoppen'); K = Sfeer(s, (1.02, .70, .74, .15, 6, 6, 22), (.68, .74, .88, .45, -26, -18, 4))
    s.schaduw = [(170, 176, 214), (170, 112, 146), (62, 74, 130)]
    s.helling = [(0, (96, 128, 206), (70, 44, 120), (6, 8, 36)), (18, (168, 186, 234), (196, 88, 128), (22, 28, 80)), (34, (255, 232, 200), (255, 178, 108), (74, 84, 150)),
                 (42, (232, 226, 242), (240, 156, 146), (92, 104, 172)), (53, (186, 194, 230), (170, 104, 150), (54, 64, 128)),
                 (54, (244, 246, 254), (250, 204, 192), (140, 156, 214)), (74, (232, 236, 250), (238, 180, 184), (112, 128, 192)), (111, (206, 210, 238), (200, 140, 168), (80, 94, 160))]
    if DET[0]: s.helling[2:5] = [(30, (255, 234, 206), (255, 182, 112), (70, 80, 146)), (37, (228, 226, 244), (244, 168, 152), (96, 108, 176)), (53, (204, 208, 238), (222, 136, 156), (84, 96, 166))]   # nevel in de kleur van de wolken
    if VER[0]: s.helling[-4:-3] = []; s.helling[-3:-3] = [(47, (244, 246, 254), (250, 204, 192), (140, 156, 214))]      # onder de wolkenzee is het al sneeuw
    s.img[:] = L; r = np.random.default_rng(4)
    st = s.k([(112, 142, 214), (150, 172, 228)], [(180, 120, 170), (220, 130, 150)], [(250, 252, 255), (168, 184, 236)])
    for _ in range(44):
        x, y = int(r.integers(1, 255)), int(r.integers(1, 26)); s.img[y, x] = st + (y > 10)
    # de ene grote top
    sn = K((255, 255, 255), (222, 228, 248), (176, 186, 226)); rk = K((146, 148, 180), (104, 106, 146), (68, 70, 112), (48, 50, 88))
    n = wn(160, W, 5, 12)[:H]; n2 = fbm(160, W, 14, 13)[:H]
    LI = [(131, 1), (127, 5), (125, 10), (118, 15), (113, 16), (106, 23), (101, 25), (92, 32), (80, 36), (66, 43)]
    RE = [(131, 1), (135, 4), (137, 9), (145, 14), (149, 20), (160, 25), (166, 30), (180, 35), (198, 43)]
    AR = [(131, 1), (133, 7), (130, 12), (136, 18), (134, 23), (142, 31), (141, 36), (147, 43)]
    b = np.zeros((H, W), int); lk, rt = vlak(LI + AR[::-1]), vlak(RE + AR[::-1])
    def strook(pts, br, kleur, waar): b[vlak(pts + [(x + w_, y) for (x, y), w_ in zip(pts, br)][::-1]) & waar] = kleur
    b[rt] = rk + 1; b[lk] = sn
    for pts, br in (([(132, 6), (129, 12), (134, 18), (131, 24), (138, 32), (136, 43)], (1, 1, 2, 3, 4, 9)), ([(124, 11), (120, 18), (122, 23), (113, 31), (115, 35), (106, 43)], (1, 3, 4, 7, 7, 12)),
                    ([(109, 21), (106, 27), (99, 32), (98, 36), (88, 43)], (1, 4, 5, 7, 12)), ([(90, 33), (86, 37), (76, 43)], (1, 4, 7))): strook(pts, br, sn + 1, lk)
    for pts, br in (([(127, 6), (124, 11), (122, 14)], (2, 3, 1)), ([(131, 11), (127, 16), (128, 20), (124, 24)], (0, 5, 4, 1)), ([(122, 22), (117, 27), (118, 31), (112, 36)], (1, 6, 5, 1)),
                    ([(133, 24), (130, 28), (133, 33), (129, 38)], (0, 5, 6, 2)), ([(108, 26), (103, 30), (104, 34), (99, 38)], (0, 5, 5, 1)), ([(111, 17), (107, 22), (105, 25)], (3, 4, 1)), ([(92, 32), (87, 36), (84, 39)], (2, 5, 1)), ([(119, 34), (116, 38), (117, 43)], (1, 5, 5))):
        strook(pts, br, rk + 1, lk); strook(pts, [q * .5 for q in br], rk, lk)
    for pts, br in (([(135, 5), (139, 12), (146, 19), (149, 25), (160, 34), (166, 43)], (1, 2, 1, 4, 3, 8)), ([(133, 10), (139, 19), (138, 23), (147, 31), (150, 43)], (0, 2, 3, 3, 7)), ([(150, 21), (158, 27), (169, 33), (182, 43)], (0, 3, 3, 8))):
        strook(pts, br, sn + 2, rt); strook([(x - 2, y + 1) for x, y in pts], [2] * len(pts), rk + 2, rt)
    m = (lk | rt) & (yy < 42); mooi = lk & ~np.roll(lk, 1, 1); b[mooi] = sn
    # verre toppen die net boven de wolken uitsteken
    vk = s.k([(196, 198, 232), (156, 162, 212)], [(226, 134, 144), (178, 96, 142)], [(66, 76, 142), (44, 52, 112)])
    for X, h, w in ((10, 9, 26), (36, 5, 17), (222, 12, 26), (248, 7, 18)):
        if VER[0]: h, w = h + 5, w + 8                   # hoger, zodat ze boven de wolkenkoppen uitkomen
        dx = (xx - X + 128) % W - 128; t = 38 - h + np.abs(dx) * h / w + (n - .5) * 2.4; mm = (yy >= t); s.img[mm & (yy < 40)] = np.where(dx + (n2 - .5) * 14 < 1, vk, vk + 1)[mm & (yy < 40)]
    s.img[m] = b[m]
    # wolkenvoet: vast tot lijn 38, daaronder de drijvende zee
    wo = s.k([(255, 252, 250), (222, 222, 244), (190, 194, 232), (150, 158, 212)], [(255, 224, 188), (250, 180, 160), (216, 130, 156), (158, 88, 142)], [(172, 186, 236), (124, 138, 204), (84, 96, 166), (52, 60, 126)])
    def deken(basis, van, eind, br, sd, laag=0):         # een wolkenlaag: brede golvende koppen met lichtkant, daaronder een dichte deken
        q = np.random.default_rng(sd); X = q.uniform(0, 20); eind_ = X + W; env = np.full(W, 999.); u = np.zeros(W); ry = np.ones(W)
        while X < eind_ - br[0] * .5:
            rx = q.uniform(*br); hg = rx * .36 + 1.2; c = X + rx * .62; dx = (X_ - c + 128) % W - 128
            y = np.where(np.abs(dx) < rx, basis + q.uniform(-1, 1) - hg * np.sqrt(np.clip(1 - (dx / rx) ** 2, 0, 1)), 999); w = y < env
            env = np.where(w, y, env); u = np.where(w, dx / rx, u); ry = np.where(w, hg, ry); X += rx * 1.24
        env = np.round(np.minimum(env, basis)); d = yy - env[None]; m = (d >= 0) & (yy >= van) & (yy < eind)
        kop = d < (ry * (.42 - .40 * u))[None]; s.img[m] = wo + 1 + laag; s.img[m & kop] = wo; s.img[m & (d > (ry * (1.0 - .45 * u))[None])] = wo + 2
        return m
    def zee(y, ry, br, van, eind, sd, mist=0):           # een rij ronde koppen van ongelijke hoogte; mist = de voet lost licht op in plaats van donker te worden
        q = np.random.default_rng(sd); rij = []; X = q.uniform(0, 9); e_ = X + W - br[0] * .6
        while X < e_: rx = q.uniform(*br); rij.append((X, y + q.uniform(-1, 1), rx, ry * q.uniform(.5, 1.1))); rij.append((X + rx * .55, y + 1, rx * .6, ry * q.uniform(.4, .8))); X += rx * q.uniform(1.1, 1.5)
        for X, Y, rx, r_ in sorted(rij, key=lambda k_: k_[1] - k_[3]):
            a, b = ((xx - X + 128) % W - 128) / rx, (yy - Y) / r_; bol = (a * a + np.where(b > 0, b * .4, b) ** 2 < 1) & (yy >= van) & (yy < eind); li = -a * .75 - b * .5
            s.img[bol] = np.where(li > .1, wo, np.where((li > -.45) | (mist & (b > .1)), wo + 1, wo + 2))[bol]
    if DET[0]:                                           # de zee beweegt als een geheel: alle koppen beginnen op lijn 38 of lager; daarboven lost de voet van de bergen op in nevel
        if VER[0]:                                       # de bewegende wolken beginnen direct onder de berg: geen strook ertussen
            if VER[0] == 5: uitlopers5(s, sn, rk, vk)
            wolkenzee4(s, wo, sn)
        else: s.img[(yy >= 33.6 + 1.1 * GOLF(4, 1)[None] + .9 * GOLF(9)[None] + .7 * GOLF(17, 2)[None]) & (yy < 54)] = L
        q = np.random.default_rng(23)
        if not VER[0]: s.img[(s.img >= rk) & (s.img < rk + 4) & ~heel((s.img != L) & (yy < 38), 12) & (yy > 25) & (yy < 38)] = L      # losse puntjes aan de voet
        for y, br, ry, kleur in () if VER[0] else ((44, (7, 13), 6.4, 1), (52, (11, 20), 9, 0)):          # twee rijen brede koppen; elke rij is een dicht dek dat naar beneden toe in de schaduw loopt
            env = np.full(W, 999.); u = np.zeros(W); X = q.uniform(0, 9); e_ = X + W - br[0] * .7
            while X < e_:
                rx = q.uniform(*br); r_ = ry * q.uniform(.45, 1.); dx = ((X_ - X + 128) % W - 128) / rx; top_ = np.where(np.abs(dx) < 1, y + 1 - r_ * np.sqrt(np.clip(1 - dx * dx, 0, 1)), 999); w = top_ < env
                env = np.where(w, top_, env); u = np.where(w, dx, u); X += rx * q.uniform(1.15, 1.5)
            d = yy - np.round(np.minimum(env, y + 1))[None]; m = (d >= 0) & (yy >= 38) & (yy < 54); uu = u[None]
            s.img[m] = np.where(d < 2.8 - 2.6 * uu - 1.2 * uu * uu, wo, np.where((d < 5.0 - 3.2 * uu) & (uu < .86), wo + 1, wo + 2))[m]
        if not VER[0]: s.img[(yy < 54) & (yy > 52 + .9 * GOLF(5, 1)[None] + .7 * GOLF(11)[None])] = wo + 1
    elif VRIJ[0]:                                        # geen harde rand onderaan: de voorste wolken lossen op in de sneeuw
        s.img[(yy >= 38) & (yy < 54)] = wo + 2; zee(38, 6, (6, 13), 0, 39, 5); zee(44, 5.5, (8, 15), 39, 54, 6); zee(50, 6, (12, 22), 39, 54, 8, 1)
        s.img[(yy < 54) & (yy > 51 + GOLF(5, 1)[None] + .8 * GOLF(11)[None])] = wo
    elif not DET[0]: deken(37, 0, 39, (6, 13), 5, 0)
    if not VRIJ[0] and not DET[0]:
        s.img[(yy >= 39) & (yy < 54)] = wo + 2
        deken(43, 39, 54, (6, 12), 6); deken(48, 39, 54, (8, 16), 7); deken(53, 39, 54, (12, 22), 8, 1)
    dal = (not VRIJ[0] and not DET[0]) & (yy > 52 - GOLF(3, 2)[None] - GOLF(8)[None]); s.img[dal & (yy < 54) & (s.img >= wo) & (s.img < wo + 4)] = wo + 3   # achter de rand gaat het steil omlaag
    # sneeuwvaan: de wind blaast sneeuw van de top
    va = s.k([(255, 255, 255), (234, 238, 252), (206, 216, 244), (234, 238, 252)], [(255, 236, 214), (252, 190, 170), (222, 130, 150), (252, 190, 170)], [(206, 216, 252), (140, 154, 214), (86, 98, 168), (140, 154, 214)]); s.kring(va, 4, 14 if DET[0] else 7)
    for x in range(132, 206):
        e = (x - 132) / 74; mid = 2.5 + 7 * e + 1.3 * np.sin(e * 11); dik = 2.4 * np.sin(np.pi * min(1, e * 1.3 + .12)) ** .8 if e < .7 else 1.6 * (1 - e) / .3
        for k_, (o, w_, van, tot) in enumerate(((0, dik, 0, 1), (-3.4 * e - 1.2, .6, .25, .75), (3.6 * e + 1.4, .6, .15, .6))):
            if van <= e <= tot:
                for y in range(max(0, int(np.ceil(mid + o - w_))), int(mid + o + w_) + 1): s.img[y, x] = va + int(e * 17 - (y - mid) * .4 + 40) % 4
    mn = s.k([(214, 222, 246), (180, 194, 236)], [(255, 230, 196), (236, 160, 156)], [(250, 252, 255), (188, 202, 242)])
    ma = np.hypot(xx - 18, yy - 7.5); s.img[ma < 5.6] = mn; s.img[(ma < 5.6) & (np.hypot(xx - 15.6, yy - 6) > 5.4)] = mn + 1; s.img[(np.hypot(xx - 16, yy - 6) < 1.3) | (np.hypot(xx - 19.5, yy - 9) < 1.1)] = mn + 1
    # grond: de rand van de top, daarvoor een richel van blauwgrijze rots
    rand = lijn([(0, 54), (30, 55), (60, 54), (96, 56), (128, 54), (200, 54), (240, 55)], .6, 31); d = yy - rand[None]
    s.img[d >= 0] = L; s.img[(d >= 0) & (d < 1)] = L if VER[0] else sn
    top = lijn([(0, 62), (14, 62), (26, 66), (44, 66), (54, 63), (78, 63), (90, 67), (104, 67), (112, 71), (124, 78), (134, 89), (150, 93), (170, 93), (184, 97), (206, 97), (218, 91), (236, 87), (246, 68)], .5, 33)
    if DET[0]: top = lijn([(0, 62), (14, 62), (26, 66), (44, 66), (54, 64), (70, 65), (80, 70), (90, 79), (102, 88), (116, 93), (134, 96), (160, 95), (184, 99), (206, 99), (220, 94), (237, 89), (246, 68)], .5, 33)      # ruim onder de den en het platform door
    hoog = np.interp(X_, [0, 104, 124, 150, 206, 236, 246, 255], [8, 9, 9, 11, 11, 8, 6, 8])
    s.img[(yy >= top[None] - 3) & (yy < top[None])] = sn; ri = rk
    klif(s, top, hoog, rk, 35, 9.); 
    vo = top + hoog; dd = yy - vo[None]; s.img[(dd >= 0) & (dd < 2.2)] = sn + 2; s.img[(dd >= 2.2) & (dd < 3.4 + 1.4 * GOLF(9)[None])] = sn + 1
    # sneeuwranden (door de wind geribbeld)
    for yc, f, a, ph in ((88, 2, 2.5, .4), (99, 3, 2, 2.), (107, 2, 2, 4.), (59, 3, 1, 1.)):
        ka = yc + a * GOLF(f, ph) + .8 * GOLF(7, ph); q = yy - ka[None]; ok = (GOLF(f * 2, ph + 1)[None] > -.35) & (s.img == L)
        s.img[ok & (q >= 0) & (q < 1)] = sn; s.img[ok & (q >= 1) & (q < 2.3)] = sn + 1
    gn = K((252, 254, 255), (206, 222, 240), (62, 140, 128), (36, 104, 104), (22, 66, 80))
    p = np.full((160, W), -1)
    for X, Y, h in ((99, 70, 15) if DET[0] else (103, 76, 21), (4, 92, 37), (22, 84, 28)):
        if h: pine(p, X, Y, h, 0, r)
    p = p[:H]; p[:54] = -1; p[~buiten(2)] = -1; s.img[p >= 0] = gn + p[p >= 0]
    for X, Y, w, h, sd in ((8, 104, 8, 7, 1), (52, 93, 5, 5, 2) if DET[0] else (118, 96, 6, 6, 2), (228, 109, 7, 6, 3) if DET[0] else (228, 106, 9, 8, 3), (142, 110, 5, 4, 4)):
        kei(s, X, Y, w, h, rk, sd)
    for q, sd in ((FOE, 9), (ME, 12)):
        s.img[schijf(q, 3) < 1] = np.where(np.isin(s.img, range(rk, rk + 4)), sn + 2, s.img)[schijf(q, 3) < 1]
        s.img[(schijf(q, 2) < 1.03) & (yy < q[1])] = sn + 2
        f = platform(s, q, (sn, sn + 1, rk + 1, sn + 2), sd)
        zij = (f >= 1) & np.isin(s.img, [rk + 1]) & (schijf(q, 6) < 1.4) & (yy > q[1])
        s.img[zij & ((xx + yy // 3 * 5) % 11 < 1)] = rk + 3; s.img[zij & ~np.roll(zij, 1, 0)] = rk
        for a, k in ((-3, .62), (3, .5)):
            z = yy - q[1] - a - 1.4 * np.sin((xx - q[0]) / 11 + a); s.img[(f < .84) & (np.abs(z) < .6) & (np.abs(xx - q[0] - a * 6) < q[2] * k)] = sn
    if VER[0]: s.img[EIND4 - 2:EIND4] = L
    s.banden = [(0, 0, 0), (39, 5, 0), (54, 0, 0)]
    s.deeltjes = (30, 7, 0, 14, [(255, 255, 255), (255, 232, 214), (214, 224, 255)])
    if DET[0]: s.banden = [(0, 0, 0), (ZEE4 if VER[0] else 38, 2, 0), (EIND4 if VER[0] else 54, 0, 0)]; s.deeltjes = (9, 6, 0, 7, s.deeltjes[4]); alleen_nacht(s, st)
    return s


# ---------------------------------------------------------------- 2. Altiplano Trail: gouden gras, tafelbergen en een lagune onder hoge wolken
def stapel(s, bollen, c, onder_):
    """grote stapelwolk uit bollen (x, y, r), achterste eerst; c = licht, midden, donker; vlakke, iets golvende onderkant"""
    m = np.zeros((H, W), bool); to = np.zeros((H, W), int)
    for X, Y, R in bollen:
        dx = (xx - X + 128) % W - 128; dy = yy - Y; bol = np.hypot(dx, dy) < R; m |= bol
        a = np.hypot(dx + R * .26, dy + R * .30) < R * .82; b = np.hypot(dx + R * .10, dy + R * .16) < R * .92
        to = np.where(bol, np.where(a, 0, np.where(b, 1, 2)), to)
    if VRIJ[0]: onder_ = bodem(onder_ + 1, onder_ + 6, 4.)
    m &= yy < onder_ + (0 if VRIJ[0] else np.round(.8 * GOLF(9))[None])
    if VRIJ[0]:                                          # geen dunne staartjes: een wolk is overal minstens 4 lijnen dik
        dun = m.sum(0) < 4; m[:, dun] = False
    s.img[m] = c + to[m]
    s.img[m & (yy >= onder_ - 3)] = c + 2; s.img[m & (yy >= onder_ - 5) & (yy < onder_ - 3) & (to == 0)] = c + 1


def cactus(s, x, voet, h, d, armen, c):
    """zuilcactus: ribben, lichtkant links, contour. d = halve dikte; armen = (kant, hoogte van de elleboog 0-1, lengte, uitstap)"""
    m = np.zeros((H, W), bool); u = np.zeros((H, W)); dk = np.ones((H, W))
    def buis(x0, y0, y1, r_):
        q = (np.abs(xx - x0) <= r_) & (yy >= y0 + r_) & (yy <= y1) | (np.hypot(xx - x0, (yy - y0 - r_)) <= r_ + .2) & (yy <= y0 + r_); u[q] = (xx - x0)[q] / (r_ + .01); dk[q] = r_; m[q] = True
    top = voet - h
    for kant, k_, lang, uit in armen:
        ye = voet - h * k_; xa = x + kant * uit; r_ = d * .68
        q = (np.abs(yy - ye) <= r_) & ((xx - x) * kant >= 0) & ((xx - xa) * kant <= r_ * .6); m[q] = True; u[q] = ((yy - ye) / (r_ + .01))[q]; dk[q] = r_
        buis(xa, ye - lang, ye + r_ * .4, r_)
    buis(x, top, voet, d)
    b = np.where(u < -.35, c, np.where(u < .40, c + 1, c + 2)); b = np.where((dk > 2.2) & (np.abs(u - .02) < .2), c + 2, b)
    s.img[m] = b[m]; s.img[m & (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1) | ~np.roll(m, 1, 0))] = c + 3
    s.img[m & (u < -.35) & (yy % 5 == 0) & np.roll(m, 1, 1)] = c + 1
    s.img[(np.abs(xx - x - 1) <= d + 2) & (np.abs(yy - voet) <= .6) & ~m] = c + 3


def poel4(s, K, lag, zo):
    """stil water met een vaste kleur; golflijntjes en de waterrand gaan twee beeldlijnen op en neer: rij 0, 1, 2, 1. Even kringen, dus ze lopen altijd gelijk"""
    del s.kringen[-1]; w, li = [(60, 168, 220), (214, 104, 92), (44, 62, 118)], [(134, 210, 236), (246, 166, 112), (92, 116, 178)]; z = s.kleur[zo]
    kr = lambda *q: s.k(*[[c[t] for c in q] for t in range(3)])
    wa = kr(w); a = kr(li, w, w, w); b = kr(w, li); e = kr(z, w, w, w)
    for c, n in ((a, 4), (b, 2), (e, 4)): s.kring(c, n, 38)
    s.img[lag & (s.img != zo + 1)] = wa
    rand = lag & ~np.roll(lag, -1, 0) & (yy > 57); s.img[rand] = e
    s.paletten = [[0, 6, 12, 16, 17, 19, 21, 23, 25, 36, 37, 42, 43, 44, 45], [0, 16, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 45],
                  [0, 6, 7, 8, 9, 10, 11, 16, 29, 31, 33, 35, 39, 40, 41], [0, 1, 2, 3, 4, 5, 6, 7, 35, 37, 38, 42, 43, 44, 45]]      # uitgezocht: elke tegel past
    vrij_ = lag & (s.img == wa); rij = ((36, 52, 5, 0), (77, 52, 6, 1), (22, 54, 7, 1), (56, 55, 8, 0), (88, 56, 7, 1), (34, 58, 9, 0), (4, 57, 6, 0), (70, 59, 10, 1), (49, 60, 6, 1), (24, 60, 5, 1))
    for X, Y, l_, fase in rij:                           # licht gebogen lijntjes van ongelijke lengte, om en om in tegenfase
        for i in range(l_):
            y, x = Y + (1 if i < l_ * .25 or i > l_ * .72 else 0), (X + i) % W
            if vrij_[y:y + 3, x].all(): s.img[y, x] = a + 2 * fase; s.img[y + 1, x] = b; s.img[y + 2, x] = a + 2 - 2 * fase


def hoogvlakte():
    s = Scene('hoogvlakte'); K = Sfeer(s, (1.02, .66, .52, .12, 4, 0, 26), (.52, .58, .74, .45, -14, -6, 24))
    s.schaduw = [(186, 146, 74), (150, 82, 66), (44, 54, 84)]
    s.helling = [(0, (18, 116, 206), (92, 46, 112), (6, 12, 44)), (26, (98, 188, 236), (226, 92, 88), (24, 40, 94)), (46, (222, 240, 226), (255, 196, 104), (84, 96, 148)), (47, (236, 244, 220), (255, 208, 116), (92, 102, 152)),
                 (48, (240, 216, 134), (250, 168, 88), (112, 116, 136)), (70, (232, 196, 102), (226, 134, 74), (88, 94, 120)), (111, (206, 158, 74), (172, 92, 66), (58, 64, 98))]
    s.img[:] = L; r = np.random.default_rng(6)
    st = s.k([(30, 124, 210), (70, 160, 224)], [(110, 56, 112), (170, 74, 100)], [(255, 250, 232), (176, 188, 232)])
    wo = s.k([(255, 255, 252), (222, 236, 246), (168, 200, 230)], [(255, 226, 150), (250, 150, 110), (172, 74, 100)], [(106, 122, 172), (66, 82, 138), (40, 52, 106)])
    for _ in range(40):
        x, y = int(r.integers(1, 255)), int(r.integers(1, 26)); s.img[y, x] = st + (y > 12)
    stapel(s, [(126, 22, 7), (138, 14, 9), (152, 8, 8), (166, 12, 10), (180, 18, 8), (146, 20, 9), (160, 22, 9), (190, 24, 5), (117, 25, 4), (172, 23, 7)], wo, 28)
    stapel(s, [(20, 14, 6), (30, 8, 7), (42, 12, 8), (10, 18, 5), (52, 17, 6), (28, 17, 7)], wo, 22)
    stapel(s, [(222, 12, 5), (231, 8, 6), (240, 12, 5), (222, 14, 4), (247, 14, 4)], wo, 17)
    # verre heuvels en tafelbergen met lagen
    ver = K((168, 176, 196), (140, 150, 180))
    ka = 41 + 2.5 * GOLF(3, .6) + 1.4 * GOLF(7, 2) + (wn(160, W, 7, 3)[5] - .5) * 2; d = yy - ka[None]; s.img[(d >= 0) & (yy < 50)] = ver + 1; s.img[(d >= 0) & (d < 2)] = ver
    rk = K((240, 160, 118), (212, 112, 82), (164, 72, 66), (104, 42, 56))
    n = wn(160, W, 5, 12)[:H]
    if DET[0]:                                           # verweerde richels uit rotspijlers van ongelijke hoogte, elk met een lichtkant, een schaduwkant en puin aan de voet
        q = np.random.default_rng(44)
        for x0, br, schuin in ((-7, [(4, 41), (5, 36), (4, 33), (7, 31), (3, 32), (6, 30), (4, 33), (3, 37), (5, 35), (3, 39), (5, 42), (4, 44)], .10), (122, [(4, 44), (3, 41), (6, 38), (4, 39), (3, 43), (5, 42), (4, 45)], -.10), (188, [(5, 45), (6, 42), (4, 43), (5, 38), (3, 35), (5, 32), (3, 34), (4, 37), (6, 36), (4, 41), (5, 43)], -.12)):
            X = x0
            for w, y0 in br:
                e = 1 - (yy - y0 + 1) * .5; m = (xx >= X) & (xx < X + w) & (yy < 49) & (yy >= y0 + np.where((xx == X) | (xx == X + w - 1), 1, 0)); lg = (yy + schuin * (xx - x0) + (n - .5) * 1.5 + 3 * ((X * 5) % 3)) % 9
                b = np.where(xx - X < w * .34, rk, np.where(xx - X < w * .75, rk + 1, rk + 2)); b = np.where(lg < 1, np.where(b == rk + 2, rk + 3, rk + 2), b); b = np.where((yy < y0 + 1.5), rk, b); s.img[m] = b[m]; X += w
            br_ = X - x0; pu = 45.6 + 2.6 * np.abs((X_ - x0 - br_ / 2) / br_ * 2) ** 2 + 1.1 * np.sin(X_ * .9) + .8 * np.sin(X_ * .37); m = (yy >= pu[None]) & (yy < 49) & (xx > x0 - 3) & (xx < X + 3); s.img[m] = np.where(yy - pu[None] < 1, rk, rk + 1)[m]
    for pts, y0 in () if DET[0] else (([(-14, 50), (-9, 43), (-5, 32), (6, 31), (24, 32), (30, 31), (35, 40), (46, 45), (56, 50)], 31), ([(112, 50), (124, 44), (127, 36), (140, 35), (154, 36), (158, 43), (172, 50)], 35), ([(196, 50), (206, 44), (211, 34), (218, 33), (228, 34), (232, 40), (246, 50)], 33)):
        m = vlak(pts) & (yy < 50); lg = (yy - y0 + np.round((n - .5) * 1.6)).astype(int)
        b = np.array([rk, rk + 1, rk + 1, rk, rk + 1, rk + 2, rk + 1, rk + 1, rk, rk + 1, rk + 2, rk + 1, rk + 1, rk, rk + 1, rk + 1, rk + 1, rk + 1, rk + 1, rk + 1])[np.clip(lg, 0, 19)]
        gl = (wn(160, W, 5, 40 + y0)[3][None] + (n - .5) * .3) < .36; b = np.where(gl & (lg > 0), np.minimum(b + 1, rk + 2), b)     # geulen in de wand
        sch = ((xx - pts[-1][0] + 160) % W - 160) > (yy - 50) * .9 - 9; b = np.where(sch & (lg > 0), rk + 2, b)
        s.img[m] = b[m]; s.img[m & ~np.roll(m, -1, 1)] = rk + 2
    # grond, lagune
    s.img[yy >= 48] = L
    oev = ((xx - 53 + 128) % W - 128)
    lag = (oev / 60.) ** 2 + ((yy - 57) / 6.6) ** 2 + (wn(160, W, 9, 51)[:H] - .5) * .35 < 1
    wa = s.k([(60, 168, 220), (84, 186, 228), (150, 220, 240), (84, 186, 228)], [(214, 104, 92), (236, 130, 92), (255, 206, 130), (236, 130, 92)], [(44, 62, 118), (56, 78, 138), (120, 146, 204), (56, 78, 138)]); s.kring(wa, 4, 22 if DET[0] else 10)
    lag &= np.roll(lag, 1, 0) | (np.roll(lag, 1, 1) & np.roll(lag, -1, 1))
    zo = K((252, 240, 190), (184, 140, 78))
    s.img[lag] = wa
    s.img[lag & ((np.sin(xx / 5. + np.sin(yy * 1.7) * 3 + yy * 2.1) > .45) & (yy % 2 == 0))] = wa + 1
    gls = lag & (yy % 2 == 1) & (np.sin(xx / 3.3 + yy * 2.9) > .72); s.img[gls] = wa + 2 + (xx // 6 % 2)[gls]
    s.img[lag & ~np.roll(lag, 1, 0)] = zo + 1; s.img[np.roll(lag, 1, 0) & ~lag] = zo; s.img[np.roll(lag, 1, 1) & ~lag & (yy > 57)] = zo
    if VER[0] == 4: poel4(s, K, lag, zo)
    # wuivend gras: elke pol heeft een vaste voet; de toppen lichten op als de wind langs komt
    if DET[0]: gr = K((252, 230, 144), (247, 222, 134), (240, 211, 121), (234, 201, 110), (240, 211, 121), (247, 222, 134)); s.kring(gr, 6, 32)
    else: gr = K((255, 236, 152), (246, 218, 124), (228, 192, 96), (206, 164, 76), (228, 192, 96), (246, 218, 124)); s.kring(gr, 6, 7)
    vo = K((170, 122, 62), (140, 150, 70), (98, 116, 62), (62, 84, 56))
    dg = K((192, 146, 72))
    vrij = buiten(3) & ~((np.abs(xx - 100) < 17) & (yy < 90)) & ~lag & ~np.roll(lag, -3, 0) & ~np.roll(lag, 1, 0)
    def hooi(X, Y, h, w, fa):                            # pol ichu: een waaier van sprieten die met de wind mee naar rechts buigt
        for q in range(-w, w + 1):
            hh = h * (1 - .62 * (abs(q) / (w + .5)) ** 1.5) * (1. if q % 2 == 0 else .74) * r.uniform(.9, 1.08)
            for i in range(int(round(hh)) + 1):
                f = i / max(h, 1); a_, b_ = int(round(X + q * (1 + .35 * f) + 1.8 * f * f * h / 8)), Y - i
                if 48 <= b_ < H: s.img[b_, a_ % W] = vo if i < 1 else dg if q > w * .45 or i < hh * .22 or (q % 2 and i < hh * .6 and w > 1) else gr + fa
    def bos(X, Y, h, w, fa):                             # detailronde: een dichte, bolle pol met losse punten, een schaduwkant en een voet
        for q in range(-w, w + 1):
            f = q / (w + .5); hh = h * (1 - .72 * f * f) * (1 if q % 2 == 0 else .80) * r.uniform(.93, 1.05)
            for i in range(int(round(hh)) + 1):
                g_ = i / h; a_, b_ = int(round(X + q * (1 + .30 * g_) + 1.4 * g_ * g_ * h / 9)), Y - i + int(round(1.2 * f * f)) - (1 if abs(q) == w else 0)
                if 48 <= b_ < H: s.img[b_, a_ % W] = vo if i < 1 else dg if f > .42 or i < h * .16 or (q % 3 == 0 and abs(q) < w and i < hh * .55) else gr + fa
    if DET[0]:
        for X, Y, h, w in sorted([(X, 51 + (i * 5) % 3, 2.4 + (i * 7) % 3 * .5, 2) for i, X in enumerate((117, 126, 131, 139, 146, 157, 163, 172, 183, 189, 197, 206, 213, 219, 228, 237))] +
                [(33, 72, 5, 3), (40, 74, 6, 4), (55, 78, 6, 4), (62, 76, 5, 3), (34, 88, 7, 5), (43, 91, 8, 5), (70, 93, 8, 5), (79, 96, 9, 6), (87, 93, 7, 5), (112, 103, 9, 6), (102, 100, 8, 5), (122, 107, 9, 6), (24, 101, 8, 5), (243, 72, 6, 4), (250, 76, 6, 4),
                 (164, 93, 8, 5), (174, 95, 9, 6), (186, 92, 8, 5), (160, 108, 10, 7), (172, 110, 10, 7), (206, 95, 8, 5), (216, 97, 9, 6), (204, 109, 10, 7), (217, 111, 10, 7), (238, 107, 9, 6)], key=lambda v: v[1]): bos(X, Y, h, w, int(X * .045 + Y * .05 + 20) % 6)
    y = 200. if DET[0] else 50.
    while y < 116:
        sch = min((y - 48) / 62, 1); stap = 6 + 9 * sch; x = r.uniform(0, stap)
        while x < W - 2:
            X, Y = int(x + r.uniform(-1, 1) * stap * .22), int(y + r.uniform(-1.2, 1.2)); h = (2 + 8 * sch) * r.uniform(.8, 1.15); w = int(round(1.4 + 3 * sch))
            dicht = fbm(160, W, 40, 71)[min(Y, 111) * 1, X % W]
            om = [(min(Y, 111), X % W), (int(np.clip(Y - h, 48, 111)), X % W), (min(Y, 111), (X - w - 1) % W), (min(Y, 111), (X + w + 3) % W), (int(np.clip(Y - h, 48, 111)), (X + w + 2) % W)]
            if dicht > .43 and all(vrij[o] for o in om): hooi(X, Y, h, w, int(X * .055 + Y * .06 + 20) % 6)
            x += stap
        y += 2.6 + 3.8 * sch
    for X, Y, l_, sd in ((4, 66, 8, 1), (84, 67, 9, 2), (116, 56, 6, 3), (18, 67, 7, 7)): pol(s, X, Y, l_, vo + 1, sd, 9, .8)
    for X, Y, w, h, sd in ((131, 92, 7, 7, 5), (146, 101, 9, 9, 6), (232, 92, 8, 8, 7), (4, 104, 8, 7, 9), (118, 90, 5, 5, 11))[int(DET[0]):5 - DET[0]]: kei(s, X, Y, w, h, rk, sd)
    pf = K((240, 212, 134), (226, 190, 110))
    ca = K((168, 200, 104), (98, 152, 84), (56, 106, 74), (28, 62, 58))
    if DET[0]:
        cactus3(s, 99, 82, 50, 4, ((-1, .46, 19, 10), (1, .33, 23, 9)), ca, vo); cactus3(s, 14, 87, 34, 3.4, ((1, .40, 15, 8),), ca, vo)
        for X, Y, l_, sd in ((93, 84, 5, 21), (105, 84, 4, 22), (9, 89, 5, 23)): pol(s, X, Y, l_, vo + 1, sd, 7, .8)
    else: cactus(s, 99, 82, 50, 4, ((-1, .46, 13, 9), (1, .34, 18, 9)), ca)
    if not DET[0]: cactus(s, 14, 88, 34, 3.4, ((1, .42, 10, 8),), ca)
    for q, sd in ((FOE, 9), (ME, 12)):
        s.img[(schijf(q, 2) < 1.03) & (yy < q[1])] = vo
        f = platform(s, q, (zo, pf, rk + 1, vo), sd)
        zij = (f >= 1) & (s.img == rk + 1) & (schijf(q, 6) < 1.4) & (yy > q[1])
        s.img[zij & ((xx + yy // 3 * 5) % 11 < 1)] = rk + 3; s.img[zij & ~np.roll(zij, 1, 0)] = rk; s.img[zij & ~np.roll(zij, -1, 0)] = rk + 2
        strk = (np.abs((yy - q[1] - 2 * np.sin(xx / 13 + sd)) % 5 - 2) < .6) & (noise((H, W), 13, sd) > .56); s.img[heel(strk & (f < .86), 5)] = pf + 1
        s.img[zij & (yy < np.roll(yy, 0) + 1) & (np.roll(f, 1, 0) < 1)] = zo; s.img[zij & (np.roll(f, 2, 0) < 1) & (xx % 5 < 2)] = zo
    s.banden = [(0, 2, 0), (30, 0, 0)]
    s.deeltjes = (18, 1, 2, 8, [(255, 240, 180), (255, 206, 130), (170, 180, 210)])
    if DET[0]: s.deeltjes = GEEN; alleen_nacht(s, st)
    return s


# ---------------------------------------------------------------- 3. Nevado Pass: een berghelling van sneeuw naar goud gras, met een rivier in watervallen
def sneeuwberg3(s, T, gs, sn):
    """besneeuwde toppen boven de bovenste rotsrand: lichte flanken links, blauwe schaduwflanken rechts van de graat, plooien die de helling volgen en sneeuw die over de rots hangt"""
    voet = np.round(T[1][0])[None]; top, dik = np.round(T[0][0]), np.round(T[0][1]); klif_ = (s.img >= gs) & (s.img < gs + 4) & (yy < voet)
    # de bovenste rotsrand zakt een paar lijnen, zodat er boven ruimte is voor de toppen en de rand toch dik blijft
    ruim = np.clip(np.round(np.convolve(np.pad(voet[0] - top - np.maximum(dik, 4) - 3, 4, mode='wrap'), np.ones(9) / 9, 'valid')), 0, 4).astype(int); steen = np.full((H, W), -1)
    for x in range(W):
        ys = np.nonzero(klif_[:, x])[0]; steen[np.minimum(ys + ruim[x], 40), x] = s.img[ys, x]
    steen[yy >= voet - 1] = -1; rots = steen >= 0; top = top + ruim
    b = np.full((H, W), -1); lucht = np.ones((H, W), bool); graat = np.array([0, 0, 1, 1, 0, 0, 1, 2, 3, 3, 2, 2, 3, 4, 5, 5, 5, 6, 7, 7, 8, 8, 9, 9, 9])
    # (top x, y, helling links, helling rechts, plooien links, plooien rechts); achterste eerst
    for X, Y, l_, r_, pl, pr in ((44, 0, .34, .30, (9, 19), (6, 15)), (191, 0, .30, .34, (8, 19), (6, 15)), (151, 1, .46, .50, (7, 15), (6, 13)), (238, 1, .42, .46, (6, 14), (6, 12)), (14, 3, .46, .44, (7,), (6, 13)),
                                 (98, 5, .34, .32, (7, 15), (6, 14)), (72, 4, .50, .48, (7,), (6,)), (169, 5, .56, .50, (), (6,)), (215, 4, .54, .50, (), (6,)), (126, 7, .36, .40, (6,), (6,))):
        dx = (xx - X + 128) % W - 128; diep = yy - Y; knik = 1. * np.interp(np.abs(dx) % 11, [0, 4, 7, 11], [0, .9, -.5, 0]); d = yy - np.round(Y + np.where(dx < 0, -dx * l_, dx * r_) + knik * (np.abs(dx) > 1)); m = d >= 0
        g = graat[np.clip(diep, 0, 24)]; re = dx > g; b[m] = np.where(re, sn + 1, sn)[m]; lucht &= ~m
        # plooien: wiggen die op de kam smal beginnen en naar beneden toe breder worden
        for o in pr: h0 = o * r_; u = dx - o - (diep - h0) * .9; b[m & re & (u >= 0) & (u < np.minimum(3.2, (diep - h0) * .55))] = gs
        for o in pl: h0 = o * l_; u = -dx - o - (diep - h0) * .7; b[m & ~re & (u >= 0) & (u < np.minimum(3.4, (diep - h0) * .6))] = sn + 1
    veld = (yy < voet) & ~lucht
    # de sneeuw hangt met tongen van ongelijke lengte over de rots
    kam = np.argmax(~lucht, 0); q = np.random.default_rng(5); hang = np.zeros(W); x = 0
    while x < W:
        w = int(q.integers(6, 13)); l_ = q.uniform(.6, 3.2); k = np.arange(w); hang[x:x + w] = (l_ * np.sqrt(np.clip(1 - ((k - (w - 1) / 2) / (w / 2 + .2)) ** 2, 0, 1)))[:max(0, W - x)]; x += w
    zoom = np.round(np.maximum(top, kam + 3.5) + hang * 1.1)[None]; open_ = rots & (yy >= zoom); n_ = open_.sum(0); open_ &= ((n_ > 2) | ((np.maximum(np.roll(n_, 1), np.roll(n_, 2)) > 2) & (np.maximum(np.roll(n_, -1), np.roll(n_, -2)) > 2)))[None]; open_ = heel(open_, 26); onder = (yy >= (top + dik)[None]) & (dik > 1)[None]
    m = veld & ~open_ & ~onder; s.img[lucht & (yy < voet)] = L; s.img[m] = b[m]; s.img[open_] = steen[open_]
    s.img[m & np.roll(open_, -1, 0)] = sn + 1; s.img[open_ & ~np.roll(open_, 1, 0)] = gs + 2
    for X, Y, br, h in ((156, 8, 4, 5), (147, 11, 3, 4), (163, 13, 4, 3), (241, 8, 4, 5), (235, 12, 3, 3), (101, 9, 3, 3)):      # rotspunten die door de sneeuw steken: licht links, donker rechts, voet schuin in de sneeuw
        dx = xx - X; d = yy - Y; p = (d >= 0) & (d < h + np.round(dx * .35)) & (dx >= -d * .8 - .5) & (dx <= d * .9 + .5) & (np.abs(dx) <= br) & ~open_; s.img[p] = np.where(dx < d * .15, gs + 1, gs + 2)[p]
    # het sneeuwveld onder de rots: lage duinen met een zachte schaduwkant
    f = veld & (onder | (yy > 15)) & ~open_ & ~((s.img > gs) & (s.img < gs + 3)); s.img[f] = sn
    for X, Y, l_, r_ in ((30, 16, 30, 26), (112, 19, 34, 18), (196, 13, 24, 26)):
        dx = (xx - X + 128) % W - 128; u = np.where(dx < 0, -dx / l_, dx / r_); d = yy - (Y + 6 * u ** 1.4); s.img[f & (u < 1) & (d >= 0)] = sn; s.img[f & (dx > 0) & (u < 1) & (d >= 0) & (d < 2.6 * np.sin(np.pi * np.clip(u, 0, 1)))] = sn + 1
    s.img[f & np.roll(open_, 1, 0)] = sn + 1


def bergroute():
    s = Scene('bergroute'); K = Sfeer(s, (1.0, .68, .60, .15, 14, 0, 20), (.44, .56, .74, .40, -6, 0, 24))
    s.schaduw = [(176, 146, 78), (150, 84, 70), (40, 56, 88)]
    s.helling = [(0, (120, 196, 240), (244, 128, 96), (14, 24, 70)), (6, (206, 234, 248), (255, 196, 130), (52, 68, 128)), (7, (246, 250, 255), (255, 216, 186), (142, 160, 214)), (24, (226, 238, 248), (246, 190, 170), (112, 132, 190)),
                 (25, (190, 204, 130), (214, 154, 98), (70, 112, 128)), (42, (178, 190, 104), (208, 140, 82), (66, 104, 120)), (54, (222, 206, 112), (230, 152, 78), (104, 118, 136)), (74, (234, 204, 106), (232, 144, 74), (98, 108, 138)), (111, (212, 168, 78), (182, 100, 66), (64, 72, 112))]
    s.img[:] = L; r = np.random.default_rng(8)
    gs = K((178, 186, 208), (140, 148, 178), (104, 112, 148), (78, 82, 118))              # grijze rots, bovenin
    rk = K((238, 158, 116), (208, 112, 82), (160, 74, 66), (104, 46, 56))                 # rode rots
    sn = K((255, 255, 255), (206, 220, 240)); go = K((250, 236, 156), (182, 148, 74))
    # elke trede: lip (y per kolom), hoogte van de wand, kleuren, grootte van de steen. De treden zakken naar de rivier toe
    T = [(lijn([(0, 9), (24, 9), (34, 4), (58, 4), (68, 9), (92, 9), (102, 12), (134, 12), (144, 8), (166, 8), (178, 3), (208, 3), (218, 8), (240, 8)], .4, 3), 6, gs, 5., sn, sn + 1),
         (lijn([(0, 18), (12, 18), (24, 23), (46, 23), (56, 19), (84, 19), (98, 24), (136, 24), (150, 18), (196, 18), (206, 22), (238, 22)], .4, 4), 8, gs, 6.4, sn, go + 1),
         (lijn([(0, 34), (18, 34), (34, 28), (66, 28), (80, 35), (92, 39), (124, 39), (138, 31), (180, 31), (210, 31), (222, 28), (242, 28)], .4, 5), np.interp(X_, [0, 60, 90, 125, 145, 240], [11, 9, 11, 11, 7, 8]), rk, 8., go, go + 1),
         (lijn([(0, 53), (8, 53), (24, 47), (58, 47), (74, 54), (92, 57), (122, 57), (134, 47), (142, 43), (212, 43), (222, 41), (240, 41)], .4, 6), np.interp(X_, [0, 60, 90, 122, 142, 240], [13, 14, 14, 14, 8, 10]), rk, 10., go, go + 1)]
    if DET[0]:                                           # ongelijke treden: hoge wanden bij de rivier, lage richels die uitlopen in gras en puin
        T = [(lijn([(0, 9), (22, 10), (36, 4), (52, 3), (66, 8), (92, 10), (104, 13), (134, 12), (146, 8), (168, 7), (182, 2), (204, 3), (220, 9), (240, 9)], .6, 3), np.interp(X_, [0, 20, 40, 60, 84, 110, 136, 150, 162, 172, 190, 214, 232, 244, 255], [5, 6, 9, 8, 4, 6, 5, 0, 0, 4, 9, 6, 0, 0, 5]), gs, 6., sn, sn + 1),
             (lijn([(0, 19), (12, 20), (26, 21), (46, 19), (58, 16), (80, 17), (96, 22), (136, 23), (152, 17), (178, 15), (196, 17), (210, 22), (238, 22)], .6, 4), np.interp(X_, [0, 26, 60, 84, 100, 130, 150, 176, 200, 220, 244, 255], [7, 6, 12, 10, 8, 9, 10, 13, 10, 5, 5, 7]), gs, 8., sn, go + 1),
             (lijn([(0, 38), (18, 37), (34, 31), (60, 31), (78, 35), (92, 39), (124, 39), (138, 34), (180, 33), (210, 33), (226, 30), (244, 33)], .6, 5), np.interp(X_, [0, 12, 26, 40, 56, 76, 92, 124, 140, 160, 176, 192, 204, 226, 246, 255], [0, 0, 5, 8, 6, 9, 12, 11, 8, 4, 0, 0, 5, 9, 5, 0]), rk, 8., go, go + 1),
             (lijn([(0, 55), (10, 53), (24, 49), (52, 47), (70, 52), (86, 56), (112, 56), (124, 53), (134, 46), (146, 43), (212, 43), (224, 40), (242, 43)], .6, 6), np.interp(X_, [0, 14, 30, 52, 62, 86, 104, 112, 118, 130, 150, 178, 200, 228, 246, 255], [7, 12, 15, 9, 9, 15, 15, 6, 3, 5, 7, 9, 5, 12, 9, 6]), rk, 11., go, go + 1)]
        for i, (top, h, c, cel, gl, sch) in enumerate(T): klif3(s, top, h, c, 20 + int(cel) + i, cel, gl, sch)
    for top, h, c, cel, gl, sch in () if DET[0] else T:
        t = np.round(top).astype(int); d = yy - t[None]; h_ = np.broadcast_to(np.round(h), (W,))[None]
        klif(s, t, h, c, 20 + int(cel), cel)
        s.img[(d >= -1) & (d < 0)] = gl; s.img[(d >= h_) & (d < h_ + 1.6)] = sch
    k_ = s.img[24:40, 104:128]; k_[k_ == go + 1] = L
    kam = lijn([(0, 5), (20, 5), (32, 1), (60, 1), (72, 5), (90, 4), (104, 8), (132, 8), (146, 4), (164, 5), (178, 0), (210, 0), (222, 4)], .5, 9); d = yy - kam[None]
    s.img[(d >= 0) & (yy < 14) & (s.img == L)] = sn; s.img[(d < 0)] = L
    if VER[0] == 3:                                      # de lucht loopt gewoon door tot achter de bergen, zodat de witte kam afsteekt
        s.helling[1:4] = [(8, (170, 218, 244), (255, 176, 116), (40, 54, 112)), (24, (196, 228, 246), (255, 190, 130), (56, 72, 130))]; sneeuwberg3(s, T, gs, sn)
    # de rivier: beek over elke trede, waterval over elke wand
    val = s.k([(250, 254, 255), (206, 234, 250), (150, 206, 240), (180, 220, 246)], [(255, 240, 214), (246, 196, 190), (186, 132, 170), (216, 162, 180)], [(190, 216, 255), (128, 164, 222), (70, 102, 172), (98, 134, 198)]); s.kring(val, 4, 9 if DET[0] else 5)
    wa = s.k([(76, 174, 224), (90, 184, 230), (166, 224, 246), (90, 184, 230)], [(142, 92, 146), (160, 104, 150), (255, 196, 160), (160, 104, 150)], [(46, 74, 140), (54, 84, 150), (116, 152, 216), (54, 84, 150)]); s.kring(wa, 4, 18 if DET[0] else 6)
    n = wn(160, W, 5, 61)[:H]
    r2 = np.random.default_rng(31); stk = np.repeat(r2.random(200), r2.integers(1, 3, 200))[:W]; rf = r2.random(W)
    def water(pts):                                      # beek: (y, midden, halve breedte)
        y_, x_, b_ = zip(*pts); yk = np.arange(H); mid = np.interp(yk, y_, x_)[:, None]; hb = np.interp(yk, y_, b_)[:, None]
        m = (np.abs(xx - mid + (n - .5) * 2) <= hb) & (yy >= y_[0]) & (yy <= y_[-1])
        u = np.floor((xx - mid) / np.maximum(hb, 1) * np.maximum(hb.max() / 3.2, 1)).astype(int); s.img[m] = wa + (np.floor(80 - yy * .30 + stk[u % 200 if False else u % W] * 9).astype(int) % 4)[m]
        s.img[m & (~np.roll(m, 1, 1) | ~np.roll(m, 1, 0))] = rk + 3 if y_[0] > 30 else gs + 3; s.img[m & ~np.roll(m, -1, 1)] = go if y_[0] > 30 else sn; return m
    def valt(x, hb, i, schuim):
        top, h = np.round(T[i][0]).astype(int), np.broadcast_to(np.round(T[i][1]), (W,))
        for X in range(int(x - hb), int(x + hb) + 1):
            y0 = int(top[int(x)]) - 1 + int(1.6 * ((X - x) / hb) ** 2); y1 = int(top[int(x)] + h[int(x)]) + 2
            for y in range(y0, y1): s.img[y, X] = val + int(60 - np.sqrt(y - y0 + 2) * 1.2 + stk[X] * 5 + rf[X] * .8) % 4 if y > y0 else val
        for X in (int(x - hb) - 1, int(x + hb) + 1): s.img[int(top[int(x)]) + 1:y1 - 1, X] = T[i][2] + 3
        q = np.random.default_rng(i); c = [(x + u * (hb + 1), y1 - .5 + q.uniform(-.6, .8), schuim * q.uniform(.7, 1.15)) for u in np.linspace(-1, 1, 5 + int(hb))]
        for a_, b_, R in sorted(c, key=lambda v: v[1]): s.img[np.hypot(xx - a_, (yy - b_) * 1.3) < R] = val + 1; s.img[np.hypot(xx - a_ + .5, (yy - b_ + .7) * 1.3) < R * .75] = sn
        return y1
    if DET[0]:                                           # de onderste val staat links, vrij van het platform
        water([(33, 117, 4), (36, 110, 5.4), (39, 104, 4.4)]); water([(50, 104, 6), (53, 99, 7), (56, 96, 6)])
        water([(69, 96, 9), (72, 96, 13), (76, 97, 14), (81, 101, 11), (87, 109, 8), (93, 118, 7.5), (99, 127, 9), (105, 138, 12), (111, 150, 16)]); valt(117, 2, 1, 1.6); valt(104, 4, 2, 2.2); valt(96, 6, 3, 3.2)
    else: water([(33, 117, 4), (36, 112, 5), (39, 108, 4.4)]); water([(50, 108, 7), (53, 107, 7.5), (57, 106, 6)])
    if not DET[0]: water([(69, 105, 9), (71, 105, 12), (76, 104, 15), (81, 107, 13), (87, 117, 9), (93, 126, 8), (100, 133, 10), (106, 143, 13), (111, 153, 16)])
    if not DET[0]: valt(117, 2, 1, 1.6); valt(108, 4, 2, 2.2); valt(106, 6, 3, 3.2)
    gn = K((70, 146, 122), (42, 108, 100), (26, 70, 80)); p = np.full((160, W), -1)
    for X, Y, h in ((8, 17, 9), (17, 17, 11), (72, 18, 9), (82, 18, 11), (90, 20, 9), (142, 19, 10), (212, 18, 11), (222, 20, 10), (246, 18, 10), (134, 22, 9), (232, 21, 12)): pine(p, X, Y, h, 0, r)
    p = p[:H]; s.img[p >= 0] = np.array([sn, sn + 1, gn, gn + 1, gn + 2])[p[p >= 0]]
    bo = K((172, 204, 96), (106, 154, 76), (62, 112, 72), (32, 70, 62)); st = rk + 2
    for X, V, R, sd in ((12, 35, 4, 1), (73, 33, 4, 2), (84, 36, 4.4, 3), (148, 31, 4, 4), (28, 46, 5, 5), (78, 53, 5.4, 7), (4, 51, 5, 8), (131, 46, 5, 9), (234, 40, 5, 10), (222, 40, 4.4, 11), (13, 86, 11, 12), (30, 76, 7.5, 13), (236, 108, 9, 14)) if not DET[0] else ((12, 37, 4, 1), (66, 35, 4, 2), (82, 36, 4.4, 3), (152, 35, 4, 4), (43, 47, 5, 5), (77, 51, 5, 7), (131, 47, 5, 9), (236, 40, 5, 10), (13, 86, 11, 12), (31, 77, 7.5, 13), (236, 108, 9, 14)): boom(s, X, V, R, bo, st, sd)
    for X, Y, w, h, sd in ((80, 74, 5, 5, 3), (140, 92, 6, 6, 5), (107, 97, 6, 5, 6), (40, 71, 5, 5, 8), (54, 41, 3, 3, 9), (196, 40, 3, 3, 9), (4, 104, 7, 6, 7), (170, 104, 8, 7, 8)) if not DET[0] else ((76, 74, 5, 5, 3), (140, 92, 6, 6, 5), (106, 101, 5, 5, 6), (44, 70, 5, 5, 8), (52, 68, 3, 3, 9), (6, 42, 4, 4, 1), (14, 43, 3, 2.6, 2), (178, 38, 4, 3.6, 3), (186, 39, 3, 2.6, 4), (170, 38, 3, 2.6, 5), (252, 38, 3, 3, 6), (4, 104, 7, 6, 7), (170, 104, 8, 7, 8), (181, 107, 4, 3.6, 9)): kei(s, X, Y, w, h, rk, sd)
    for X, Y, l_, sd in ((22, 92, 8, 1), (2, 88, 7, 2), (128, 106, 8, 3) if not DET[0] else (190, 38, 4, 3), (98, 92, 6, 4) if not DET[0] else (92, 95, 6, 4), (196, 98, 8, 5), (222, 104, 9, 6), (212, 92, 7, 7)): pol(s, X, Y, l_, bo, sd, 9, .8)
    for q, sd in ((FOE, 9), (ME, 12)):
        s.img[(schijf(q, 2) < 1.03) & (yy < q[1])] = go + 1
        f = platform(s, q, (go, L, rk + 1, go + 1), sd)
        zij = (f >= 1) & (s.img == rk + 1) & (schijf(q, 6) < 1.4) & (yy > q[1])
        s.img[zij & ((xx + yy // 3 * 5) % 11 < 1)] = rk + 3; s.img[zij & (np.roll(f, 1, 0) < 1)] = go; s.img[zij & (np.roll(f, 2, 0) < 1) & (xx % 5 < 2)] = go
    v = lambda c, n_: list(range(c, c + n_))
    s.paletten = [v(gs, 4) + v(rk, 4) + v(go, 2) + v(bo, 4), v(gs, 4) + v(sn, 2) + v(gn, 3) + v(val, 4) + [go], v(rk, 4) + v(val, 4) + v(wa, 4) + [go, sn], v(rk, 4) + v(wa, 4) + v(bo, 4) + v(go, 2)]
    s.banden = [(0, 0, 0)]
    s.deeltjes = (6, 7, 0, 8, [(255, 255, 255), (255, 232, 210), (206, 222, 255)])
    if DET[0]: s.deeltjes = GEEN
    return s


# ---------------------------------------------------------------- 4. Kleurenberg: twee gestreepte hellingen die in een V samenkomen
def kleurenberg():
    s = Scene('kleurenberg'); K = Sfeer(s, (.94, .70, .74, .0, 16, -8, 14), (.50, .56, .74, .35, -12, -6, 30))
    s.schaduw = [(196, 148, 104), (150, 78, 84), (56, 50, 92)]
    s.helling = [(0, (122, 200, 206), (112, 60, 124), (14, 12, 48)), (20, (196, 228, 212), (232, 110, 110), (42, 38, 96)), (44, (255, 238, 196), (255, 196, 116), (112, 96, 156)),
                 (50, (240, 206, 150), (246, 164, 112), (116, 104, 146)), (74, (232, 186, 126), (222, 130, 98), (92, 82, 128)), (111, (206, 148, 96), (166, 84, 84), (62, 54, 102))]
    s.img[:] = L; r = np.random.default_rng(12)
    st = s.k([(132, 204, 208), (170, 218, 210)], [(132, 72, 128), (200, 98, 116)], [(255, 246, 236), (190, 176, 226)])
    for _ in range(44):
        x, y = int(r.integers(1, 255)), int(r.integers(1, 26)); s.img[y, x] = st + (y > 12)
    n = wn(160, W, 5, 12)[:H]; n2 = fbm(160, W, 18, 13)[:H]
    # besneeuwde top in de verte, precies in de V
    vs = s.k([(255, 252, 244), (176, 194, 214)], [(255, 224, 186), (196, 112, 142)], [(176, 174, 226), (84, 82, 150)])
    m1 = vlak([(88, 46), (101, 33), (106, 31), (116, 17), (121, 22), (126, 25), (134, 33), (150, 46)]); s.img[m1] = vs
    s.img[vlak([(116, 17), (121, 22), (126, 25), (134, 33), (150, 46), (124, 46), (119, 36), (122, 30), (117, 24)])] = vs + 1
    for q in ([(112, 25), (109, 31), (112, 36), (106, 46), (100, 46), (106, 34)], [(116, 32), (113, 38), (115, 46), (112, 46), (110, 38)]): s.img[vlak(q) & m1] = vs + 1
    s.img[vlak([(121, 27), (126, 33), (132, 46), (137, 46), (131, 34), (125, 28)]) & m1] = vs
    # de gestreepte hellingen: de lagen lopen evenwijdig aan de kam en knikken bij elke geul
    ro = K((240, 138, 158), (196, 88, 122)); cr = K((255, 230, 188), (222, 178, 146)); tu = K((134, 204, 172), (82, 154, 140)); go = K((250, 196, 96), (208, 142, 70))
    if DET[0]: tu = s.k([(134, 204, 172), (82, 154, 140)], [(120, 176, 158), (70, 120, 140)], [(74, 122, 164), (44, 84, 136)])      # 's avonds blijft het blauwgroen
    wi = K((184, 84, 92), (130, 50, 74))
    if DET[0]: gg = K((250, 196, 96), (252, 206, 110), (254, 216, 126)); s.kring(gg, 3, 36)
    else: gg = K((250, 196, 96), (255, 210, 118), (255, 232, 160)); s.kring(gg, 3, 12)      # goud dat glanst
    lag = [(ro, 5), (cr, 2), (wi, 3), (go, 5), (tu, 5), (cr, 2), (ro, 4), (wi, 2), (go, 4), (cr, 2), (tu, 6), (wi, 3), (ro, 5), (cr, 2), (go, 6), (tu, 4), (ro, 6), (wi, 3), (go, 9)]
    rij = np.concatenate([np.full(d_, c) for c, d_ in lag]); isw = {ro: 0, cr: 0, tu: 0, go: 0, wi: 0}
    li = lijn([(10, 3), (22, 5), (40, 15), (56, 21), (76, 33), (92, 39), (112, 50), (180, 90), (250, 9)], .9, 41, 6); re = lijn([(60, 90), (112, 50), (126, 43), (142, 32), (158, 26), (176, 13), (196, 7), (212, 2), (222, 5), (238, 7), (250, 9)], .9, 42, 6)
    for kam, kant in ((re, 1), (li, -1)):
        d = yy - kam[None]; m = (d >= 0) & (yy < 56) & ((xx > 104) if kant > 0 else (xx < 126))
        fa = ((xx + kant * d * .55) / 17. + (n2 - .5) * .7) % 1; geul = np.abs(fa - .5) * 2                 # 1 = in de geul, 0 = op de rug
        v = d * .92 + geul ** 2 * 3.2 + (n2 - .5) * 4 + 1.2
        b = rij[np.clip(v, 0, len(rij) - 1).astype(int)]
        don = (fa > .62) if kant > 0 else (fa > .30); s.img[m] = (b + don)[m]
        glans = m & (b == go) & ~don; s.img[glans] = (gg + np.floor((xx * kant + d * .8) / 6 + (n2 - .5) * 2 + 40).astype(int) % 3)[glans]
        s.img[m & (d < 1.2)] = cr if kant > 0 else cr + 1
    s.img[(yy >= 50) & (yy > 52 + 1.6 * GOLF(5)[None] + 1.2 * GOLF(11, 1)[None])] = L
    # grond: dezelfde kleuren, uitgewaaierd vanuit de V, zacht genoeg om op te vechten
    pk = K((228, 160, 134), (198, 184, 138), (246, 210, 134), (250, 226, 176)) if not DET[0] else K((232, 166, 134), (194, 130, 98), (246, 210, 134), (250, 226, 176))
    xw = np.where(xx > 245 + 2.5 * np.sin(yy / 7.), xx - W, xx); u = (xw - 118) / np.maximum(yy - 36, 6) + (wn(160, W, 22, 62)[:H] - .5) * .22 + .10 * np.sin(yy / 9.); vl = s.img == L
    if DET[0]:                                           # gekleurde aarde die van de hellingen de vlakte op waaiert en in slierten oplost: vlak, tussentint, zand
        mt = K((229, 171, 128), (238, 196, 126)); diep = np.maximum(yy - 36, 6); zak = np.log(diep / 18.) * 22
        def veld(cu, cz, seed):                          # gladde vormen, uitgerekt langs de stroom (richting van gelijke u)
            z = noise((160, 1400), 8, seed); a = np.clip((u + 8) * cu, 0, 1398); b_ = np.clip(zak * cz + 8, 0, 158); a0, b0 = a.astype(int), b_.astype(int); fa_, fb = a - a0, b_ - b0
            return (z[b0, a0] * (1 - fa_) + z[b0, a0 + 1] * fa_) * (1 - fb) + (z[b0 + 1, a0] * (1 - fa_) + z[b0 + 1, a0 + 1] * fa_) * fb
        slier = veld(84., .7, 74) * .6 + veld(36., 1.1, 75) * .4; van = 57 + 1.6 * GOLF(7, 1)[None] + 1.2 * GOLF(13)[None]
        for uc, w, ver, c in ((-5.4, 1.1, 74, 0), (-3.9, .75, 96, 1), (-2.55, .62, 88, 0), (-1.55, .42, 104, 1), (-.75, .34, 92, 0), (.25, .42, 118, 0), (1.05, .36, 112, 1), (1.9, .42, 116, 0), (2.9, .55, 110, 1), (4.2, .7, 92, 0)):
            F = 1.12 - np.abs((u - uc) / (w * (.85 + (yy - 55) / 160.))) ** 3 + (slier - .5) * 2.9 - .95 * np.clip((yy - 56) / (ver - 56.), 0, 1.6)
            m = heel(vl & (yy > van) & (F > .10), 14); k_ = heel(vl & (yy > van + 1) & (F > .62), 14); s.img[m] = mt + c; s.img[k_] = pk + 2 * c
        for X, Y in ((44, 99), (92, 84), (146, 88), (222, 88), (166, 98)):                         # steentjes en zandribbels in kleine groepjes
            for dx, dy, l_ in ((0, 0, 6), (5, 3, 4), (-3, 5, 3)):
                x, y = X + dx, Y + dy
                if vl[y - 1:y + 2, x - 1:x + l_ + 2].all(): s.img[y, x:x + l_] = pk + 3; s.img[y + 1, x + 1:x + l_ + 1] = pk + 1
    for a_, b_, c in () if DET[0] else ((-6.2, -5.2, pk + 1), (-4.5, -3.5, pk), (-3.5, -3.3, pk + 3), (-2.75, -2.0, pk + 2), (-1.45, -.85, pk + 1), (-.85, -.72, pk + 3), (-.25, .30, pk), (.30, .42, pk + 3), (.9, 1.25, pk + 2), (1.7, 2.2, pk + 1), (2.2, 2.32, pk + 3), (2.8, 3.6, pk), (4.3, 5.4, pk + 2)):
        s.img[vl & (yy > 55) & (u >= a_) & (u < b_)] = c
    ke = K((248, 186, 160), (212, 128, 118), (160, 78, 92), (102, 44, 70))
    bo = s.k([(176, 200, 100), (112, 150, 80), (68, 108, 78), (38, 66, 66)], [(196, 170, 84), (132, 128, 72), (86, 88, 76), (52, 44, 66)], [(92, 122, 136), (56, 86, 116), (34, 58, 98), (18, 28, 68)]) if DET[0] else K((176, 200, 100), (112, 150, 80), (68, 108, 78), (38, 66, 66))
    for X, V, R_, sd in ((12, 80, 9, 12), (28, 71, 6, 13), (101, 75, 5.4, 15), (232, 104, 9, 14)): boom(s, X, V, R_, bo, ke + 2, sd)
    for X, Y, w, h, sd in ((20, 97, 8, 8, 1), (5, 104, 5, 5, 2), (118, 88, 7, 7, 3), (130, 94, 5, 4, 4), (196, 103, 8, 8, 5), (48, 66, 4, 4, 6), (88, 80, 4, 4, 9)): kei(s, X, Y, w, h, ke, sd)
    for X, Y, l_, sd in ((34, 86, 7, 1), (104, 92, 7, 2), (152, 104, 8, 3), (212, 96, 7, 4), (75, 68, 5, 5), (4, 68, 5, 6)): pol(s, X, Y, l_, bo, sd, 9, .8)
    for q, sd in ((FOE, 9), (ME, 12)):                   # de zijkant van het platform laat de lagen zien
        s.img[(schijf(q, 2) < 1.03) & (yy < q[1])] = ke + 1
        f = platform(s, q, (pk + 3, L, ke + 1, ke + 2), sd, None, 6)
        for k_, c in ((1, pk + 3), (2, ke), (3, ke + 1), (4, pk + 1 if not DET[0] else pk + 2), (5, pk + 1), (6, ke + 2)):
            ring = (f >= 1) & (np.concatenate([np.full((k_, W), 9.), f[:-k_]]) < 1) & (np.concatenate([np.full((k_ - 1, W), 9.), f[:H - k_ + 1]]) >= 1) if k_ > 1 else (f >= 1) & (np.roll(f, 1, 0) < 1)
            s.img[ring & (yy > q[1] - 3)] = c
        z = yy - q[1] - 2.2 * np.sin((xx - q[0]) / 15 + sd)
        for o in (-6, 0, 6): s.img[(f < .84) & (np.abs(z - o) < .8) & (np.sin(xx / 17 + o + sd) > -.1)] = pk + 3
    s.banden = [(0, 0, 0)]
    s.deeltjes = (16, 2, 2, 9, [(255, 232, 190), (255, 200, 150), (200, 190, 230)])
    if DET[0]: s.deeltjes = GEEN; alleen_nacht(s, st)
    return s


SCENES = [sneeuwtoppen, vrij(sneeuwtoppen), detail(sneeuwtoppen, 'sneeuwtoppen_3', True),
          detail(sneeuwtoppen, 'sneeuwtoppen_4', True, 4), detail(sneeuwtoppen, 'sneeuwtoppen_5', True, 5), hoogvlakte, vrij(hoogvlakte), detail(hoogvlakte, 'hoogvlakte_3', True), detail(hoogvlakte, 'hoogvlakte_4', True, 4),
          bergroute, detail(bergroute, 'bergroute_2'), detail(bergroute, 'bergroute_3', False, 3), kleurenberg, detail(kleurenberg, 'kleurenberg_2')]
