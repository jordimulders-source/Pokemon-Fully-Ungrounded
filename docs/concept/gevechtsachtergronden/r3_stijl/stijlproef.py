#!/usr/bin/env python3
"""Stijlproef gevechtsachtergronden (27-28 dec): dezelfde jungle en sneeuwberg in drie tekenstijlen uit echte Pokémon-games.
A = silhouetten (landschap in de intro van Emerald), B = omlijnde bladtrossen (bomen op de kaart), C = blad voor blad (jungle in de intro).
Alleen beelden, niet in de ROM. Geen ruis: elke vorm is een gezette vorm. Gebruik: python3 stijlproef.py"""
import os, math
import numpy as np
from PIL import Image, ImageDraw
HIER = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HIER, '../../../..'))
W, H = 240, 112
FOE, ME = (176, 66, 62, 13), (64, 116, 66, 15)
yy, xx = np.mgrid[0:H, 0:W]


def hx(s): return [tuple(int(q[i:i + 2], 16) for i in (0, 2, 4)) for q in s.split()]


class Doek:
    def __init__(s, kleur): s.a = np.zeros((H, W, 3), np.uint8); s.a[:] = kleur
    def zet(s, m, c): s.a[m] = c
    def px(s, x, y, c):
        if 0 <= x < W and 0 <= y < H: s.a[int(y), int(x)] = c


def poly(pts):
    im = Image.new('1', (W, H)); ImageDraw.Draw(im).polygon([(round(x), round(y)) for x, y in pts], fill=1); return np.array(im)


def rand(m):
    """omlijning: buitenste pixels van een vorm"""
    q = np.pad(m, 1, mode='edge'); return m & ~(q[:-2, 1:-1] & q[2:, 1:-1] & q[1:-1, :-2] & q[1:-1, 2:])


def schuif(m, dx, dy):
    o = np.zeros_like(m); o[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)] = m[max(0, -dy):H + min(0, -dy), max(0, -dx):W + min(0, -dx)]; return o


def ell(x, y, a, b): return ((xx - x) / a) ** 2 + ((yy - y) / b) ** 2 < 1


def golf(basis, *g):
    x = np.arange(W); return basis + sum(a * np.sin(x * f + p) for a, f, p in g)


def lucht(d, kl, ys):
    """geen rechte banen: elke overgang is een eigen, lome golf"""
    d.a[:] = kl[0]
    for i, (c, y) in enumerate(zip(kl[1:], ys)): d.zet(yy >= golf(y, (3.2, .027 + .004 * i, i * 2.1), (1.3, .071, i * 1.3 + 1))[None], c)


# ---------------------------------------------------------------- bouwstenen
def blad(d, x, y, l, b, hoek, k, lijn=True):
    """een getekend blad: spitse vorm, nerf, lichte en donkere helft. k = licht, midden, donker, lijn"""
    ca, sa = math.cos(hoek), math.sin(hoek); u = (xx - x) * ca + (yy - y) * sa; v = -(xx - x) * sa + (yy - y) * ca
    t = u / l; br = np.where((t >= 0) & (t <= 1), b * np.sin(np.pi * np.clip(t, 0, 1) ** .72) ** .8, -1); v2 = v + b * .35 * np.sin(np.pi * np.clip(t, 0, 1))
    m = np.abs(v2) <= br
    if lijn: d.zet(m | schuif(m, 0, 1) | schuif(m, 1, 0), k[3])
    boven = v2 < 0 if ca >= 0 else v2 > 0
    d.zet(m, k[1]); d.zet(m & boven, k[0]); d.zet(m & ~boven & (np.abs(v2) > br * .55), k[2])
    if l > 9: d.zet(m & (np.abs(v2) < .5) & (t > .08) & (t < .8), k[2])


TROS = ['....oooooo....', '..oohhhlllo...', '.ohhhhlllllmo.', '.ohhlhhlllmlo.', 'ohhhlllhlllmmo', 'olhllmllllmlmo', 'ollllllmllmmdo', 'omllmllllmmddo', '.ommlmmlmmddo.', '..oodmmdddoo..', '....oooooo....']
KLEIN = ['...oooo...', '.oohhllo..', '.ohhllllo.', 'ohhllhllmo', 'olllmllmmo', 'omllllmmdo', '.ommlmddo.', '..oooooo..']


def tros(d, x, y, k, vorm=TROS):
    for j, r in enumerate(vorm):
        for i, c in enumerate(r):
            if c != '.': d.px(x + i - len(r) // 2, y + j - len(vorm) // 2, k['hlmdo'.index(c)])


def stam(d, x, w, voet, k, bocht=2, lijn=None, schors=True):
    """k = licht, midden, donker"""
    rij = {}
    for y in range(0, voet + 1):
        q = max(0, y - voet + w * .8); uit = q * q / (w * 1.5); c = x + bocht * math.sin(y / 19 + x)
        rij[y] = (round(c - w / 2 - uit), round(c + w / 2 + uit))
        a, b = rij[y]; br = b - a
        for i in range(a, b + 1): d.px(i, y, k[0] if i < a + br * .26 else k[1] if i < a + br * .68 else k[2])
        if lijn: d.px(a, y, lijn); d.px(b, y, lijn)
    if schors:                                         # schorsgroeven: korte lijnen die de stam volgen
        for n, (y0, l, p) in enumerate([(4, 9, .45), (12, 12, .62), (20, 8, .30), (27, 13, .50), (34, 9, .70), (43, 12, .38), (50, 9, .60), (58, 11, .46), (66, 9, .28), (67, 8, .66)]):
            for y in range(y0, min(y0 + l, voet)):
                a, b = rij[y]; d.px(round(a + (b - a) * p), y, k[2] if p < .66 else (lijn or k[2]))
    return rij


def kei(d, pts, k, lijn=None, dx=-9):
    """rotsblok met een licht bovenvlak, een voorvlak en een schaduwkant"""
    m = poly([(x + dx, y) for x, y in pts]); ys, xs = np.where(m)
    if not len(ys): return
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); h_, b_ = max(1, y1 - y0), max(1, x1 - x0)
    d.zet(m, k[1]); d.zet(m & ((xx - x0) / b_ > .66 + .18 * (yy - y0) / h_ * -1 + .12 * ((yy // 3) % 2)), k[2])
    d.zet(m & ((yy - y0) / h_ < .34 - .22 * (xx - x0) / b_), k[0]); d.zet(m & (xx <= x0 + 1) & (yy < y1 - 1), k[0])
    if lijn: d.zet(rand(m), lijn)


def klif(d, ro, gr, water, lijn=None):
    """rotswand uit gestapelde blokken, het water valt over de rand; gr = gras licht, donker"""
    vorm = poly([(58, 63), (57, 52), (60, 44), (59, 36), (64, 29), (71, 27), (78, 24), (90, 23), (99, 25), (107, 28), (112, 34), (111, 42), (111, 50), (109, 60), (105, 64), (70, 65)]); d.zet(vorm, ro[2])
    for p in ([(59, 37), (64, 29), (72, 27), (76, 30), (76, 39), (66, 41), (60, 41)], [(99, 27), (107, 28), (112, 34), (111, 40), (103, 41), (99, 38)], [(57, 52), (60, 43), (68, 41), (76, 40), (76, 52), (67, 54), (58, 55)], [(99, 40), (105, 42), (109, 41), (111, 50), (109, 53), (103, 54), (99, 52)],
              [(56, 64), (57, 55), (66, 54), (70, 57), (69, 66), (60, 66)], [(69, 65), (70, 55), (77, 53), (77, 65)], [(99, 64), (99, 54), (106, 54), (108, 58), (107, 65)]): kei(d, p, ro, lijn, 0)
    d.zet(poly([(76, 26), (80, 24), (91, 23), (99, 25), (100, 30), (76, 30)]), ro[1]); waterval(d, 77, 98, 28, 66, water)
    for i, x in enumerate(range(77, 99)): d.px(x, 28 - (0, 1, 1, 2, 1, 1, 0)[i % 7], water[0])      # het water bolt over de rand
    top = [(58, 37), (62, 30), (67, 27), (77, 24), (90, 23), (100, 25), (108, 28), (113, 35)]          # begroeide rand
    for (x0, y0), (x1, y1) in zip(top, top[1:]):
        for x in range(x0, x1):
            y = round(y0 + (y1 - y0) * (x - x0) / (x1 - x0)); l = (1, 2, 1, 3, 2)[x % 5]
            d.px(x, y - 2, gr[0]); d.px(x, y - 1, gr[0])
            if not 77 <= x <= 98:
                for q in range(l): d.px(x, y + q, gr[1])


def pluk(d, x, y, c, n=0):
    for dx, dy in [((0, 0), (0, -1), (-2, -1), (-2, -2), (2, -1), (2, -2), (1, 0), (-1, 0)), ((0, 0), (0, -1), (0, -2), (-2, -1), (2, -1), (2, -2), (3, -3))][n % 2]: d.px(x + dx, y + dy, c)


def waterval(d, l, r, top, voet, k, lijn=None):
    """k = wit, licht, midden, diep; vaste stralen met een begin en een eind"""
    m = (xx >= l) & (xx <= r) & (yy >= top) & (yy < voet); d.zet(m, k[1])
    for x, a, b, w, c in [(0, 0, 1, 2, 2), (4, .05, .55, 1, 0), (5, .3, .95, 2, 0), (8, 0, .4, 2, 2), (9, .5, 1, 1, 2), (11, .1, .8, 2, 0), (14, 0, .7, 1, 2), (15, .45, 1, 2, 0), (17, .05, .5, 1, 0), (19, 0, 1, 1, 2), (20, 0, 1, 3, 3), (12, .85, 1, 2, 2), (3, .7, 1, 1, 2)]:
        d.zet(m & (xx >= l + x) & (xx < l + x + w) & (yy >= top + (voet - top) * a) & (yy < top + (voet - top) * b), k[c])
    d.zet(m & (yy < top + 2), k[0])


def platform(d, p, k, dik=5, lijn=None, franje=None):
    """k = rand, vlak, zijkant, schaduw"""
    cx, cy, a, b = p
    d.zet(ell(cx + 1, cy + dik + 3, a + 1, b), k[3]); m = np.zeros((H, W), bool)
    for q in range(dik, -1, -1): m |= ell(cx, cy + q, a, b)
    d.zet(m, k[2]); t = ell(cx, cy, a, b); d.zet(t, k[0]); d.zet(ell(cx, cy + .6, a - 2.5, b - 1.6), k[1])
    if franje is not None:
        for i, x in enumerate(range(int(cx - a) + 4, int(cx + a) - 3, 3)):
            y = cy + b * math.sqrt(max(0, 1 - ((x - cx) / a) ** 2)); l = (2, 4, 3, 1, 3)[i % 5]
            for j in range(l): d.px(x, y + j - 1, franje); d.px(x + 1, y + j - 2, franje)
    if lijn: d.zet(rand(m), lijn)


PLUK = [(30, 90), (52, 96), (92, 88), (142, 92), (168, 97), (196, 91), (209, 95), (232, 84), (150, 106), (184, 107), (200, 109), (118, 98)]


# ---------------------------------------------------------------- jungle
def jungle(st):
    KLGR, KLLI = {'A': (hx('a8dc58 68b048'), None), 'B': (hx('a0e868 50a850'), hx('584840')[0]), 'C': (hx('8ccc40 3c8c2c'), hx('3c4038')[0])}[st]
    if st == 'A':       # silhouetten: 2 tinten per vorm, licht langs de linkerkant, verte in luchtkleur
        d = Doek((0, 0, 0)); lucht(d, hx('d8f0f0 e4f6e8 f0fae0'), (12, 26))
        v1, v2 = hx('d4ecd0 bfe0c8'), hx('b0dca4 8cc49c')
        def bos(basis, top, stap, k, seed):
            for i, x in enumerate(range(-8, W + 14, stap)):
                h = top + (0, 5, -3, 3, -5, 2)[(i + seed) % 6]; b = stap * .66
                for lx, c in ((0, k[0]), (2.5, k[1])):
                    pts = [(x + lx + (b - lx * .6) * math.cos(a) * (1.07 if q % 2 else .93), h + b * 1.15 + b * 1.15 * math.sin(a) * (1.06 if q % 2 else .94)) for q, a in enumerate(np.linspace(math.pi, 2 * math.pi, 15))]
                    d.zet(poly([(x + lx - b * .9, basis)] + pts + [(x + b, basis)]) & (yy < basis), c)
        bos(52, 16, 17, v1, 0); bos(52, 27, 22, v2, 2)
        d.zet(yy >= golf(48, (1, .05, 0))[None], hx('a8dc78')[0]); d.zet(yy >= golf(57, (2, .031, 1), (1, .09, 0))[None], hx('90cc60')[0]); d.zet(yy >= golf(86, (3, .027, 2.4), (1, .08, 0))[None], hx('78b850')[0])
        ro = hx('d0c8a8 a09880 787868')
        d.zet(ell(87, 66, 25, 8), hx('c8ecf8')[0]); d.zet(ell(87, 67, 23, 6.4), hx('88c8f0')[0]); klif(d, ro, KLGR, hx('ffffff c8ecf8 88c8f0 68a8e0'), KLLI)
        for x, y, r in ((77, 64, 4), (83, 66, 4), (89, 65, 5), (95, 66, 4), (99, 64, 3)): d.zet(ell(x, y, r, r * .7), (255, 255, 255))
        for pts in ([(68, 66), (72, 62), (78, 63), (80, 70), (69, 71)], [(112, 70), (116, 66), (121, 68), (122, 74), (111, 74)][:0] or [(84, 73), (88, 70), (95, 71), (96, 76), (84, 76)]): kei(d, pts, ro, None, -9)
        k = hx('b88858 885838 684030'); stam(d, 14, 14, 78, k, schors=False); stam(d, 45, 7, 62, k, schors=False)
        # bladerdak: puntige bladtoppen, licht aan de linkerkant van elke punt
        d.zet(yy < golf(14, (4, .026, 1), (1, .2, 0))[None], hx('306848')[0])
        for (c, li), y0, sd in ((hx('306848 3c7c50'), 16, 0), (hx('489048 78b850'), 9, 1), (hx('60a848 a8dc58'), 1, 2)):
            for i, x in enumerate(range(-4 + sd * 9, W + 16, 26)):
                y = y0 + (0, -2, 2, -1, 1)[(i * 2 + sd) % 5] + 4 * math.cos((x - 20) / 38.); b = 16 + (0, 3, -2)[(i + sd) % 3]
                q = poly([(x + b * math.cos(a) * (1.1 if n % 2 else .92), y + 9 * math.sin(a) * (1.2 if n % 2 else .88)) for n, a in enumerate(np.linspace(0, 2 * math.pi, 23))])
                d.zet(q, c); d.zet(q & ~schuif(q, 2, 3) & (yy < y) & (xx < x + b * .5), li)
        for i, (x, y) in enumerate(PLUK): pluk(d, x, y, hx('b8e880 5c9c40')[i % 2], i)
        for p in (FOE, ME): platform(d, p, hx('c0ec80 a0dc68 886040 5c9440'), franje=hx('78b850')[0])
        for i, (x, y) in enumerate([(140, 66), (160, 59), (176, 71), (198, 62), (214, 69), (30, 108), (64, 108), (92, 109)]): pluk(d, x, y, hx('c8f090')[0], i)
    if st == 'B':       # bladtrossen met omlijning, zoals de bomen op de kaart
        d = Doek((0, 0, 0)); lucht(d, hx('a0dcc8 b4e8cc c8f0d0'), (14, 28))
        v = hx('a8e0b0 90d0a4 78bc98 68ac90 5c9c88')
        d.zet(yy < 52, v[3]); d.zet(yy < golf(27, (4, .05, 1), (2, .13, 0))[None], hx('b4e8cc')[0])
        for i, (x, y) in enumerate([(4, 28), (18, 33), (36, 26), (52, 31), (68, 25), (108, 27), (121, 33), (136, 27), (149, 34), (164, 29), (178, 25), (189, 33), (205, 28), (219, 34), (234, 27)]):
            for dx, dy, kl_ in ((-6, 9, 0), (7, 8, 1), (0, 14, 0), (-3, 2, 0), (5, 1, 1), (0, -4, 1 - i % 2)): tros(d, x + dx, y + dy, v, KLEIN if kl_ else TROS)
        for tx, w_, vt in ((130, 4, 47), (170, 6, 50), (197, 4, 46), (227, 5, 49)): stam(d, tx, w_, vt, hx('88b498 70a08c 5c8c80'), 3, hx('508078')[0], False)
        for i, x in enumerate(range(-2, W + 8, 11)):
            if i % 4 != 3: tros(d, x, 47 + (0, 2, -1, 1, 3)[i % 5], v, KLEIN if i % 3 else TROS)
        d.zet(yy >= golf(51, (1.6, .06, 2), (1, .17, 0))[None], hx('78cc80')[0]); d.zet(yy >= golf(58, (1.6, .05, 0))[None], hx('70c078')[0]); d.zet(yy >= golf(88, (2, .04, 1))[None], hx('5cac68')[0])
        ro, li = hx('d8c8a0 b09c78 887458'), hx('584840')[0]
        d.zet(ell(86, 66, 26, 10), li); d.zet(ell(86, 66, 25, 9), hx('c8f0f8')[0]); d.zet(ell(86, 67, 22, 7), hx('70b8f0')[0]); d.zet(ell(87, 69, 16, 3), hx('58a0e0')[0]); klif(d, ro, KLGR, hx('ffffff b8e4f8 80c4f0 58a0e0'), KLLI)
        for x, y, r in ((78, 65, 5), (85, 67, 5), (92, 67, 5), (98, 65, 4)): m = ell(x, y, r, r * .75); d.zet(m, hx('a8dcf4')[0]); d.zet(ell(x - .6, y - .8, r - 1, r * .6), (255, 255, 255))
        for pts in ([(63, 68), (66, 63), (73, 62), (77, 66), (77, 72), (64, 73)], [(80, 76), (83, 71), (91, 70), (95, 74), (95, 79), (81, 79)]): kei(d, pts, ro, li, -9)
        k = hx('c89868 a07048 785038'); stam(d, 14, 15, 78, k, 2, hx('483028')[0]); stam(d, 44, 9, 62, k, 2, hx('483028')[0])
        kd, km, kl = hx('58a858 489450 388048 2c6c44 18483c'), hx('88d868 68c058 50a850 389048 20583c'), hx('c8f888 a0e868 78d058 58b050 286840')
        for y, k_, off in ((15, kd, 0), (10, km, 7), (5, km, 0), (0, kl, 7), (-4, kl, 0)):
            for i, x in enumerate(range(-6 + off, W + 8, 13)): tros(d, x, y + round(5 * math.cos((x - 20) / 38.)) + (0, 2, -1, 1, 3)[(i + off) % 5], k_)
        for x, y in ((226, 105), (237, 100)): tros(d, x, y, kl); tros(d, x + 5, y + 5, km, KLEIN)
        for i, (x, y) in enumerate(PLUK): pluk(d, x, y, hx('a8e890 409058')[i % 2], i)
        for p in (FOE, ME): platform(d, p, hx('c8f888 98e078 a07048 489458'), lijn=hx('286840')[0], franje=hx('58b050')[0])
        for i, (x, y) in enumerate([(140, 66), (160, 59), (176, 71), (198, 62), (214, 69), (30, 108), (64, 108), (92, 109)]): pluk(d, x, y, hx('60bc58')[0], i)
    if st == 'C':       # blad voor blad: scherpe voorgrond, zachte verte
        d = Doek((0, 0, 0)); lucht(d, hx('b8dca8 ccecb0 e0f4bc'), (10, 24))
        v = [hx('a4d09c 94c490 84b888 7cb084'), hx('80b880 70aa78 60a070 58986c')]
        for q, (kv, y0, n_) in enumerate(((v[0], 18, 0), (v[1], 30, 0))):
            # verre struiken: bladwaaiers op een gesloten vorm
            for i, x in enumerate(range(-4 + q * 9, W + 12, 19)):
                h_ = (0, 4, -3, 2)[(i + q) % 4]; d.zet(ell(x, y0 + 12 + h_, 13, 14) & (yy < 52), kv[2])
                for a_ in (-2.75, -.4, -2.3, -.85, -1.85, -1.3): blad(d, x, y0 + 14 + h_, 16, 3, a_, kv)
        d.zet(yy >= golf(47, (1, .05, 0))[None], hx('88c468')[0]); d.zet(yy >= golf(60, (2, .04, 1), (.8, .1, 0))[None], hx('78b85c')[0]); d.zet(yy >= golf(84, (3, .03, 2), (1, .09, 0))[None], hx('64a44c')[0])
        ro, li = hx('c0b894 948c74 686458'), hx('3c4038')[0]
        d.zet(ell(86, 66, 25, 9), hx('d8f4f8')[0]); d.zet(ell(86, 67, 23, 7.4), hx('80c4e0')[0]); d.zet(ell(88, 69, 17, 3.4), hx('5ca4cc')[0]); klif(d, ro, KLGR, hx('ffffff cceef4 94d0e8 6cb0d4'), KLLI)
        for x, y, r in ((77, 65, 4), (82, 67, 4), (88, 66, 5), (94, 67, 4), (99, 65, 3)): d.zet(ell(x, y, r, r * .7), hx('b8e4f0')[0]); d.zet(ell(x - .5, y - 1, r - .6, r * .55), (255, 255, 255))
        for pts in ([(62, 69), (65, 63), (72, 61), (77, 66), (76, 72), (64, 73)], [(80, 77), (83, 71), (90, 70), (96, 74), (95, 79), (82, 80)]): kei(d, pts, ro, li, -9)
        k = hx('a88458 785840 503c30'); stam(d, 14, 15, 78, k, 2.5, hx('302820')[0]); stam(d, 44, 9, 62, k, 2.5, hx('302820')[0])
        dk, md, lt = hx('2c7434 206028 185020 0c3018'), hx('4c9c34 388428 246c24 104018'), hx('8ccc40 5cb034 3c8c2c 144c1c')
        d.zet(yy < golf(16, (4, .026, 1), (1, .16, 0))[None], hx('0c3018')[0])
        for k_, n_, y0, l, b in ((dk, 40, 6, 13, 4), (md, 30, 2, 15, 4.6), (lt, 20, -3, 16, 5)):
            for i in range(n_): blad(d, i * (W + 10) / n_ - 3, y0 + (0, 2, -2, 1, -1)[i % 5] + 4 * math.cos((i * W / n_ - 20) / 38.), l + (0, 3, -2)[i % 3], b, (1.1, 1.9, .5, 1.5, 2.5, .8, 2.2)[i % 7], k_)
        for x, y in ((228, 109),):
            for h_ in (-2.9, -2.4, -.3, -.8, -1.9, -1.35): blad(d, x, y, 17, 4.6, h_, md if h_ in (-2.9, -.3) else lt)
        for i, (x, y) in enumerate(PLUK): pluk(d, x, y, hx('a4d868 4c8c40')[i % 2], i)
        for p in (FOE, ME): platform(d, p, hx('b8e470 90cc58 785840 3c7c3c'), lijn=hx('246c24')[0], franje=hx('5cb034')[0])
        for i, (x, y) in enumerate([(140, 66), (160, 59), (176, 71), (198, 62), (214, 69), (30, 108), (64, 108), (92, 109)]): pluk(d, x, y, hx('5cb034')[0], i)
    return d.a


# ---------------------------------------------------------------- sneeuwbergen
def wolk(d, x, y, k, lijn=None, s_=1.):  # drie vormen, gekozen op plek
    """k = wit, schaduw; bolle bovenkant, golvende onderkant"""
    b = ([(-15, 1, 6, 4), (-8, -2, 7, 6), (1, -4, 8, 7), (10, -1, 7, 5), (17, 2, 6, 3.5), (5, 2, 9, 4), (-6, 2, 8, 4)], [(-14, 2, 7, 3.4), (-5, 0, 6, 4.5), (4, -3, 8, 7), (12, 1, 7, 4), (0, 3, 9, 3)],
         [(-20, 2, 6, 3), (-13, -1, 6, 5), (-6, -4, 6, 6), (2, -1, 6, 5), (9, -5, 7, 7), (17, 0, 7, 4.5), (24, 3, 5, 2.6), (0, 3, 14, 3.4), (12, 3, 9, 3.6)])[x // 60 % 3]
    m = np.zeros((H, W), bool); t = m.copy()
    for a, c, e, f in b: m |= ell(x + a * s_, y + c * s_, e * s_, f * s_); t |= ell(x + a * s_ - 1, y + c * s_ - 1.6, e * s_ - .6, f * s_ - .6)
    d.zet(m, k[1]); d.zet(m & t, k[0])
    if lijn: d.zet(rand(m), lijn)


BERG = [  # linkerflank en rechterflank van top naar voet, kamlijn, rotspartijen (veelhoeken): elke berg zijn eigen vorm
    ([(38, 19), (33, 22), (30, 27), (24, 28), (19, 33), (15, 32), (9, 38), (2, 40), (-6, 46), (-14, 52)], [(38, 19), (43, 21), (46, 27), (52, 29), (55, 35), (62, 36), (68, 43), (76, 46), (84, 52)],
     [(38, 19), (40, 25), (36, 29), (42, 34), (39, 40), (47, 45), (44, 52)], [(-1, [(24, 29), (27, 33), (25, 36), (28, 42), (23, 39), (20, 43), (20, 35)]), (1, [(47, 29), (52, 32), (52, 37), (57, 43), (50, 41), (47, 36)])]),
    ([(114, 12), (109, 14), (106, 20), (99, 23), (96, 29), (88, 30), (84, 36), (77, 41), (68, 44), (56, 52)], [(114, 12), (118, 15), (121, 21), (128, 24), (130, 31), (138, 33), (143, 40), (152, 43), (166, 52)],
     [(114, 12), (117, 19), (112, 24), (120, 30), (116, 37), (126, 44), (123, 52)], [(-1, [(104, 22), (108, 25), (105, 30), (108, 37), (103, 34), (99, 38), (101, 28)]), (-1, [(88, 32), (92, 36), (89, 40), (91, 47), (86, 43), (81, 46), (84, 38)]), (1, [(122, 23), (127, 27), (127, 33), (133, 41), (126, 37), (121, 30)])]),
    ([(204, 17), (199, 18), (195, 24), (187, 25), (184, 31), (176, 34), (170, 41), (160, 44), (146, 52)], [(204, 17), (210, 23), (218, 24), (222, 31), (230, 33), (236, 41), (252, 52)],
     [(204, 17), (206, 23), (201, 28), (209, 33), (205, 40), (213, 46), (210, 52)], [(-1, [(190, 26), (195, 29), (193, 34), (197, 40), (190, 37), (187, 41), (187, 31)]), (1, [(213, 25), (218, 29), (219, 35), (225, 42), (217, 40), (212, 33)])])]
VER = [([(74, 27), (67, 33), (58, 34), (48, 42), (30, 52)], [(74, 27), (82, 33), (92, 35), (104, 43), (124, 52)], [(74, 27), (77, 34), (74, 40), (82, 52)], []),
       ([(158, 26), (150, 30), (142, 36), (130, 39), (110, 52)], [(158, 26), (165, 31), (176, 34), (186, 42), (200, 52)], [(158, 26), (161, 34), (157, 42), (165, 52)], [])]


def berg(d, B, k, lijn=None, detail=0):
    """k = sneeuw licht, sneeuw schaduw, rots licht, rots donker"""
    li, re, kam, rots = B; m = poly(li + re[::-1]); sch = poly(kam + re[::-1]) & m; d.zet(m, k[0]); d.zet(sch, k[1])
    for kant, p in rots:
        q = poly(p) & m
        if detail: d.zet(schuif(q, 2 * kant, 2) & m, k[1])
        d.zet(q, k[3 if kant > 0 else 2])
        if detail: d.zet(q & schuif(~q, 1, 0), k[2])       # licht randje links op de rots
    if lijn: d.zet(rand(m) & (yy < 51), lijn)


def den(d, x, voet, h_, k, lijn=None, sneeuw=None, lagen=None):
    """spar met takken in lagen; k = licht, donker"""
    n = lagen or max(3, round(h_ / 6)); b = h_ * .34
    d.zet((np.abs(xx - x) < max(1, h_ * .06)) & (yy <= voet) & (yy > voet - h_ * .16), hx('705048')[0])
    m = np.zeros((H, W), bool); li = m.copy(); sn = m.copy(); y0 = voet - h_
    for i in range(n - 1, -1, -1):
        t0, t1 = y0 + h_ * .86 * max(0, i - .55) / n, y0 + h_ * .86 * (i + 1) / n; w_ = b * (i + 1.1) / (n + .1)
        laag = poly([(x, t0), (x + w_ * .5, t0 + (t1 - t0) * .55), (x + w_ * .42, t0 + (t1 - t0) * .62), (x + w_ * .96, t1 - .4), (x + w_ * .45, t1), (x + w_ * .2, t1 + 1), (x - w_ * .2, t1 - .5), (x - w_ * .5, t1 + 1), (x - w_, t1), (x - w_ * .42, t0 + (t1 - t0) * .62), (x - w_ * .5, t0 + (t1 - t0) * .55)])
        d.zet(laag, k[1]); lk = laag & (xx < x - w_ * .12 - (yy - t0) * .12); d.zet(lk, k[0])
        if sneeuw:
            kap = laag & ~schuif(laag, 0, 2) & (yy < t1 - 1.5) & (np.abs(xx - x) < w_ * .8) & (np.abs(xx - x) > w_ * .22); d.zet(kap, sneeuw[0])
        if lijn: d.zet(rand(laag) & (yy > t1 - 2), lijn)
        m |= laag
    if lijn: d.zet(rand(m), lijn)


DENNEN = [(9, 57, 15), (21, 55, 12), (62, 57, 14), (74, 55, 11), (142, 52, 12), (153, 51, 10), (166, 51, 13), (222, 52, 13), (232, 53, 10)]
GROOT = [(36, 78, 36), (92, 74, 26), (14, 88, 30)][:2]


def duin(d, k, lijn=None):
    """sneeuwvlakte: elk duin een lichte kam en een schaduwkant die spits uitloopt"""
    for x, b in ((-4, 20), (30, 26), (66, 20), (100, 24), (134, 28), (170, 22), (206, 30), (240, 18)): d.zet(ell(x, 53, b, 5 + x % 3), k[0])      # sneeuw loopt tegen de bergvoet op
    d.zet(yy >= golf(51, (1.4, .05, 1))[None], k[0])
    for x0, x1, y, h_, dik in [(-30, 84, 63, 3, 3), (-40, 106, 89, 5, 4), (134, 270, 100, 4, 5)]:
        t = np.clip((np.arange(W) - x0) / (x1 - x0), 0, 1); t = np.clip(t, 0, 1); on = (np.arange(W) > x0) & (np.arange(W) < x1); kam = y - h_ * np.sin(t * np.pi) + 1.5 * np.sin(t * 9)
        s_ = dik * np.sin(t * np.pi) ** .8 * (.5 + .5 * t); dy = yy - kam[None]
        d.zet(on[None] & (dy >= 0) & (dy < s_[None]), k[1]); d.zet(on[None] & (dy >= 0) & (dy < s_[None] * .35), k[2]); d.zet(on[None] & (dy >= -1) & (dy < 0) & (s_[None] > 1.2), lijn or k[3])


def sneeuw(st):
    if st == 'A':
        d = Doek((0, 0, 0)); lucht(d, hx('88c8f8 a8d8f8 c8e8f8 e4f4f8'), (12, 24, 36))
        for q in ((42, 11, 1.), (152, 9, .8), (228, 7, .9)): wolk(d, q[0], q[1], hx('ffffff e0f0fc'), None, q[2])
        for B in VER: berg(d, B, hx('d8e8f4 c0d8ec c0d8ec b4cce4'))
        for B in BERG: berg(d, B, hx('f8f8f8 c8d0e8 b8b0b0 9098b8'))
        duin(d, hx('f0f4fc d4e0f4 c4d4ec ffffff'))
        for q in DENNEN: den(d, *q, hx('98c898 709888'))
        for q in GROOT: den(d, *q, hx('78b860 487858'))
        for p in (FOE, ME): platform(d, p, hx('f4fcff c4e4f8 90bce4 b4c8e8'))
    if st == 'B':
        d = Doek((0, 0, 0)); lucht(d, hx('68b8f8 88c8f8 a8dcf8 c8ecf8'), (12, 24, 36)); lj = hx('485078')[0]
        for q in ((42, 11, 1.), (152, 9, .8), (228, 7, .9)): wolk(d, q[0], q[1], hx('ffffff c8e0f8'), hx('88b8e8')[0], q[2])
        for B in (BERG[0], BERG[2], BERG[1]): berg(d, B, hx('ffffff b8d0f0 a89cb0 706c98'), lj)
        duin(d, hx('f8fcff c8dcf4 a8c4e8 ffffff'), hx('a8c4e8')[0])
        for q in DENNEN: den(d, *q, hx('58a878 388068'), hx('205048')[0], hx('d4e6fa'), 3)
        for q in GROOT: den(d, *q, hx('58b070 308058'), hx('184840')[0], hx('d4e6fa'), 4)
        for p in (FOE, ME): platform(d, p, hx('ffffff b8e4f8 78b0e8 98b8e4'), lijn=hx('5080c0')[0])
    if st == 'C':
        d = Doek((0, 0, 0)); lucht(d, hx('70a8d8 8cc0e4 acd4ec cce8f0 e8f4f0'), (8, 17, 27, 37))
        for q in ((42, 11, 1.), (68, 15, .6), (152, 9, .8), (228, 7, .9)): wolk(d, q[0], q[1], hx('ffffff d0e4f0'), None, q[2])
        for B in VER: berg(d, B, hx('d4e4ec b8d0e0 b8d0e0 a8c0d4'))
        for B in BERG: berg(d, B, hx('ffffff bcd0e8 8c8c9c 585c78'), None, 1); m = 0
        duin(d, hx('f4f8fc d0e0f0 b0c8e4 ffffff'))
        for q in DENNEN: den(d, *q, hx('588c7c 3c6c68'), None, hx('cfe0f0'), 3)
        for q in GROOT: den(d, *q, hx('4c8c64 28584c'), hx('18403c')[0], hx('cfe0f0'), 4)
        for p in (FOE, ME): platform(d, p, hx('ffffff bce0f0 80acd4 a4bcdc'), lijn=hx('6890c0')[0])
    for p in (FOE, ME):                                 # glans op het ijs: gebogen vegen, geen rechte strepen
        for dx, dy, l in ((-34, -2, 14), (-14, 5, 10), (16, -5, 15), (30, 3, 9)):
            for i in range(l):
                y = p[1] + dy - round(2.2 * math.sin(i / l * 1.6)); d.px(p[0] + dx + i, y, (255, 255, 255))
                if 2 < i < l - 2: d.px(p[0] + dx + i, y + 1, hx('e0f4fc')[0])
    return d.a


def met_mon(a):
    """in een gevecht: Glyptitan tegenover Moonkey"""
    im = Image.fromarray(a).convert('RGBA'); g = os.path.join(REPO, 'graphics/pokemon')
    for f, x, y in (('glyptitan/anim_front.png', 144, 12), ('moonkey/back.png', 32, 48)):
        p = os.path.join(g, f)
        if not os.path.exists(p): continue
        s = Image.open(p); al = np.array(s) != 0 if s.mode == 'P' else None; s = np.array(s.convert('RGBA')); s[..., 3] = al * 255 if al is not None else s[..., 3]
        s = Image.fromarray(s[:64, :64]); im.alpha_composite(s, (x, y))
    return np.array(im.convert('RGB'))


if __name__ == '__main__':
    r2 = np.array(Image.open(os.path.join(HIER, '../r2/achtergronden_r2.png')).convert('RGB'))[1::3, 1::3]
    for naam, f, i in (('jungle', jungle, 1), ('sneeuw', sneeuw, 2)):
        b = [r2[i * 112:i * 112 + 112, :240]] + [f(s) for s in 'ABC']
        for s, q in zip('ABC', b[1:]): Image.fromarray(q).save(os.path.join(HIER, f'{naam}_{s}.png')); print(naam, s, len(np.unique(q.reshape(-1, 3), axis=0)), 'kleuren')
        o = Image.new('RGB', (1448, 2 * 366), (24, 24, 32)); t = ImageDraw.Draw(o)
        for n, (q, lab) in enumerate(zip(b, ('NU (ronde 2)', 'A  silhouetten', 'B  omlijnde trossen', 'C  blad voor blad'))):
            o.paste(Image.fromarray(met_mon(q)).resize((720, 336), 0), (n % 2 * 728, n // 2 * 366 + 26)); t.text((n % 2 * 728 + 6, n // 2 * 366 + 5), lab, fill=(255, 255, 255), font_size=16)
        o.save(os.path.join(HIER, f'vel_{naam}.png'))
