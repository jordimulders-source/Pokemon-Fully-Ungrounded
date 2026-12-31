"""Ronde 6, groep gym_fire_3: de zaal van Ignacio (Fire, San Picante, De Lont) opnieuw getekend, na Jordi (31 dec): "heel erg vlekkerig nog vergeleken met andere maps. de platformen zijn erg nice, de rest... niet bepaald".
Twee versies van de rustige zaal (gym_fire_3a = zelfde inhoud, gym_fire_3b = sterkere opbouw met diepte) en van elk een kernbeeld van de finale als vuurzee (finale_fire_3a, finale_fire_3b); *_pauze = dezelfde stand terwijl de koppen even niet spuwen.
De platforms (podium3 + schaal) en de Arcanine-koppen (finale_fire.koppen) zijn ongewijzigd overgenomen.
Gebruik: python3 bouw.py gym_fire_3     daarna python3 gym_fire_3.py = vel_fire_3.png"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import gym as G, finale_fire as F
from gevechtsachtergronden import noise
from gym import W, H, L, FOE, ME, xx, yy, KX, op, schoon, schijf, podium3

X, Y = KX[xx] + .5, yy + .5                                                      # kolom 248-255 ligt net links van het beeld
VX, VY = 120., -30.                                                               # verdwijnpunt, gelijk aan de camera waar de platforms bij horen
KANTEL = .24
ZON = np.array([-.56, .60, .57]); ZON = ZON / np.linalg.norm(ZON)                 # naar links, naar boven, naar de kijker


# ================================================================ gereedschap
def kr(pts, n=14):
    """vloeiende lijn door de punten (Catmull-Rom)"""
    p = np.array(pts, float); p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; uit = []
    for a, b, c, d in zip(p[:-3], p[1:-2], p[2:-1], p[3:]): uit.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(uit + [p[-2:-1]])


def veelh(pts): return G.veel(X, Y, [tuple(p) for p in pts]) < 0
def dichtbij(P): P = np.asarray(P); return np.sqrt(((X[..., None] - P[:, 0]) ** 2 + (Y[..., None] - P[:, 1]) ** 2)).min(-1)
def omlijn(im, m, k, waar=None):
    q = (op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m
    im[q if waar is None else q & waar] = k
def trap(v, gr):
    """tint uit licht: hoeveel grenzen (aflopend) het licht niet haalt"""
    t = np.zeros(np.shape(v), int)
    for g in gr: t += v < g
    return t
def zet(im, m, t): im[m] = t[m] if isinstance(t, np.ndarray) else t


def draai(cx, y0, prof, e=KANTEL):
    """rond voorwerp (oven, pot, schaal): prof = (straal, hoogte) in pixels langs de buitenkant. Geeft per pixel masker, hoogte, hoek (0 = naar ons toe, + = rechts) en licht uit de echte bolling"""
    P = np.array(prof, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, s[-1], int(s[-1] * 4) + 2); r, h = np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1]); dr, dh = np.gradient(r), np.gradient(h); l_ = np.hypot(dr, dh) + 1e-9
    a = np.linspace(-np.pi, np.pi, 720); R, A = np.meshgrid(r, a, indexing='ij'); HH = h[:, None] + 0 * A; c = np.sqrt(1 - e * e); sx = cx + R * np.sin(A); sy = y0 - HH * c + R * np.cos(A) * e; diep = R * np.cos(A) * c + HH * e
    nr, nh = (dh / l_)[:, None], (-dr / l_)[:, None]; li = nr * np.sin(A) * ZON[0] + nh * ZON[1] + nr * np.cos(A) * ZON[2]
    ix = np.floor(sx).astype(int); iy = np.floor(sy).astype(int); ok = (ix >= -8) & (ix < 248) & (iy >= 0) & (iy < H); o = np.argsort(diep[ok]); ii, jj = iy[ok][o], (ix[ok][o]) % W
    m = np.zeros((H, W), bool); hh, aa, ll, rr = (np.zeros((H, W)) for _ in range(4)); m[ii, jj] = True; hh[ii, jj] = HH[ok][o]; aa[ii, jj] = A[ok][o]; ll[ii, jj] = li[ok][o]; rr[ii, jj] = R[ok][o]
    return m, hh, aa, ll, rr


def metsel(hh, aa, rr, laag, lang, y0=0.):
    """voegen van metselwerk dat om een rond lijf loopt: liggend en staand, met verspringende stenen"""
    i = np.floor((hh - y0) / laag).astype(int); lig = (hh - y0) - i * laag < .95; st = (aa * 30 / lang + .5 * (i % 2) + .13 * np.sin(i * 2.7)); j = np.floor(st).astype(int); px = np.maximum(rr * np.cos(aa), 3) / 30 * lang; return lig, (st - j) * px < .95, i, j


def boogvorm(cx, voet, b, h, rond=1.): return (np.abs(X - cx) < b) & (Y < voet) & ((Y > voet - h + b * rond) | (((X - cx) / b) ** 2 + ((Y - (voet - h + b * rond)) / (b * rond)) ** 2 < 1))


# ---- vuur: tongen langs een vloeiende lijn, samengevoegd per laag, dus elke tint heeft een eigen gladde vorm binnen de vorige
LAAG = ((1., 1.), (.70, .88), (.44, .70), (.19, .46))                             # (deel van de breedte, deel van de lengte) voor rand, midden, kern, hart
def tong(P, w, vorm='vlam'):
    """P = lijn van voet naar punt, w = halve breedte op het dikst"""
    return dict(P=kr(P), w=w, vorm=vorm)
def veld(tongen, br, ln, zacht=.9):
    som = np.zeros((H, W))
    for t in tongen:
        P = t['P']; s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; v = np.linspace(0, 1, max(int(s[-1] / 1.1), 8)); x, y = np.interp(v * ln * s[-1], s, P[:, 0]), np.interp(v * ln * s[-1], s, P[:, 1])
        r = {'vlam': lambda: np.interp(v, [0, .22, .5, .78, 1], [.80, 1., .74, .34, .02]), 'straal': lambda: np.interp(v, [0, .12, .45, .72, .9, 1], [.30, .46, .84, 1., .66, .03]), 'lik': lambda: np.interp(v, [0, .3, .65, 1], [.75, 1., .55, .02]), 'krul': lambda: np.interp(v, [0, .25, .5, .75, 1], [.5, .9, 1., .6, .02])}[t['vorm']]() * t['w'] * br
        x0, x1, y0, y1 = int(max(x.min() - t['w'] - 4, -8)), int(min(x.max() + t['w'] + 5, 248)), int(max(y.min() - t['w'] - 4, 0)), int(min(y.max() + t['w'] + 5, H))
        if x1 <= x0 or y1 <= y0: continue
        kol = np.arange(x0, x1) % W; gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); d = (r - np.sqrt((gx[..., None] - x) ** 2 + (gy[..., None] - y) ** 2)).max(-1); som[np.ix_(range(y0, y1), kol)] += np.exp(np.clip(d, -12, 6) / zacht)
    return som > 1
def brand(im, tongen, kleuren, waar=None, lagen=LAAG, zacht=.9):
    """schildert de tongen in lagen; kleuren van rand naar hart (minder kleuren = minder lagen)"""
    eerste = None
    for c, (b, l) in zip(kleuren, lagen):
        m = veld(tongen, b, l, zacht)
        if waar is not None: m &= waar
        if eerste is None: eerste = m
        im[m & eerste] = c
    return eerste
def staand(x, y, w, h, hel=0., s=0.): return tong([(x, y), (x + hel * .15 + s * w * .35, y - h * .35), (x + hel * .55 - s * w * .25, y - h * .70), (x + hel, y - h)], w)


# ================================================================ kleuren
def basis(naam):
    s = G.Scene(naam); s.zacht = True; s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); K = lambda c: s.k(c, c, c); s.img[:] = L; return s, K
def hel(s, rij): s.helling = [(y, a, a, a) for y, a in rij]


def rustig(naam):
    s, K = basis(naam); s.schaduw = [(166, 110, 100)] * 3
    hel(s, [(0, (104, 50, 72)), (20, (134, 68, 78)), (47, (170, 94, 84)), (48, (186, 124, 102)), (70, (204, 144, 112)), (111, (222, 164, 122))])
    q = dict(k_=K([(74, 32, 50)]), cl=K([(255, 242, 212), (250, 216, 164), (236, 176, 118), (206, 132, 88), (158, 88, 72)]), st=K([(244, 156, 104), (218, 108, 74), (170, 72, 62), (118, 48, 56)]),
             vu=K([(236, 84, 52), (255, 154, 46), (255, 216, 92), (255, 252, 206)]), wa=K([(200, 122, 96), (150, 80, 80), (122, 60, 74), (92, 42, 62)]), fl=K([(186, 120, 104)]),
             gr=K([(150, 212, 98), (76, 164, 84), (36, 104, 80)]), ta=K([(150, 232, 204), (76, 182, 164), (42, 118, 126)]), lu=K([(142, 212, 248), (238, 248, 255)]))
    cl, st, wa, k_ = q['cl'], q['st'], q['wa'], q['k_']; q['ho'] = np.array([cl + 3, cl + 4, wa + 3]); q['ij'] = np.array([cl + 4, st + 3, k_]); q['fl'] = np.array([cl + 2, q['fl'], cl + 4]); return s, q


# ================================================================ onderdelen
def tegelvloer(im, q, breed, rijen, seed, y0=48, licht=(), donker=()):
    """vierkante plavuizen die naar het verdwijnpunt lopen, met de hand gelegd: naden buigen licht, zijn hier en daar dichtgelopen; vooraan breder dan achteraan"""
    fl = q['fl']; vloer = yy >= y0; z = 1 / (Y - VY); n1 = (noise((H, W), 26, seed) - .5); n2 = (noise((H, W), 22, seed + 1) - .5); u = (X - VX) * z * 78 / breed + n1 * .22; zz = (Y + n2 * 2.6 * (Y - VY) / 100)
    r = np.array(rijen, float); j = np.searchsorted(r, zz); i = np.floor(u + .5 * 0).astype(int); px = (Y - VY) / 78 * breed; dx = (u - i) * px; dy = zz - np.r_[-99, r][np.clip(j, 0, len(r))]
    h = lambda a, b, c=0: np.modf(np.abs(np.sin(a * 12.9898 + b * 78.233 + c * 3.7 + seed) * 43758.5453))[0]
    for a, b in licht: im[vloer & (i == a) & (j == b)] = fl[0]
    for a, b in donker: im[vloer & (i == a) & (j == b)] = fl[1]
    dik = 1.05 + (Y > 88) * .0; open_ = h(i, j, 1) > .22; open2 = h(i, j, 2) > .12
    naad = vloer & (((dx < dik) & open_) | ((dy < 1.05) & open2 & (j > 0))); hoek = vloer & (dx < 2.2) & (dy < 2.2) & (Y > 70) & open_ & open2
    lk = vloer & (Y > 80) & (((dx >= dik) & (dx < dik + 1) & open_ & (dy > 2) & (Y > 78)) | ((dy >= 1.05) & (dy < 2.05) & open2 & (dx > 2) & (dx < px * .62)))
    im[lk] = fl[0]; im[naad | hoek] = fl[1]; return i, j


RIJEN = [52.6, 58.2, 64.8, 72.8, 82.4, 94.2, 108.6]
def zonvlek(im, q, h4):
    """licht uit een venster links buiten beeld: vier ruiten op de vloer"""
    a, b, c, d = np.array(h4, float); fl, cl = q['fl'], q['cl']
    for u0, u1 in ((.0, .46), (.54, 1.)):
        for v0, v1 in ((.0, .44), (.54, 1.)):
            p = [(1 - v) * ((1 - u) * a + u * b) + v * ((1 - u) * d + u * c) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; m = veelh(p); im[m & ((im == L) | (im == fl[0]))] = cl + 1; im[m & (im == fl[1])] = cl + 2


def schaduw_op(im, m, q):
    """slagschaduw op de vloer: een rustig vlak, naden blijven zichtbaar"""
    fl = q['fl']; n = m & (im == fl[1]); im[m & ((im == L) | (im == fl[0]))] = fl[1]; im[n] = fl[2]


def vuurmond(im, q, mx, my, b, h, stenen=9, dik=6, k=None, vlammen=True, scheef=2.):
    """stookgat: gemetselde boog van losse stenen, een diepe holte met een lichte dagkant, een drempel en vuur op houtblokken"""
    st, cl, vu, k_ = q['st'], q['cl'], q['vu'], q['k_']; buit = boogvorm(mx, my, b + dik, h + dik); bin_ = boogvorm(mx, my, b, h); cy = my - h + b
    a = np.arctan2(cy - Y, X - mx); recht = Y > cy; lang = np.pi * (b + dik / 2); p = np.where(recht, np.where(X > mx, -(Y - cy) / lang * stenen, stenen + (Y - cy) / lang * stenen), a / np.pi * stenen)
    j = np.floor(p + .5); vg = np.abs(p + .5 - np.round(p + .5)) * lang / stenen < .55; rand_ = np.where(recht, np.abs(X - mx) - b, np.hypot(X - mx, Y - cy) - b)
    t = np.where((X - mx) * .5 + (Y - cy) * .55 < -b * .30, 0, np.where(X > mx + b * .55, 2, 1)); t = np.where((j % 3 == 1) & (t == 0), 1, t); m = buit & ~bin_; im[m] = (st + t)[m]; im[m & (rand_ < 1.1)] = st + 2; im[m & vg] = np.minimum(st + t + 1, st + 3)[m & vg]
    omlijn(im, buit, k_, Y < my); im[bin_] = k_
    dag = bin_ & ~boogvorm(mx - scheef, my, b, h) if scheef > 0 else bin_ & ~boogvorm(mx - scheef, my, b, h); im[dag] = st + 2; im[bin_ & (Y > my - 2.2)] = st + 3
    achter = boogvorm(mx - scheef * .7, my, b - 2.5, h - 5); im[bin_ & achter] = st + 3; im[bin_ & boogvorm(mx - scheef * .7, my, b - 4.5, h - 9)] = st + 2
    dr = (np.abs(X - mx) < b + dik + 2.5 + (Y - my) * .3) & (Y > my) & (Y < my + 6); im[dr] = st + 1; im[dr & (Y < my + 2.6)] = st; im[dr & (Y > my + 5)] = st + 2; omlijn(im, dr, k_, Y > my - .5)
    for u in (-.42, .08, .55): im[dr & (Y > my + 2.6) & (np.abs(X - mx - u * b * 1.6) < .6)] = st + 2
    if vlammen:
        for x0, x1, y_ in ((-.74, .5, 1.6), (-.4, .78, 2.6)):
            blk = (X > mx + x0 * b) & (X < mx + x1 * b) & (np.abs(Y - (my - y_ - .5 + (X - mx) * .05 * (1 if x0 < -.5 else -1))) < 1.5); im[blk & bin_] = st + 3
        g = [staand(mx - b * .05 - 1, my - 1, b * .50, h * .74, 1.5, .8), staand(mx - b * .52, my - 1, b * .34, h * .46, -1., -.7), staand(mx + b * .42, my - 1, b * .36, h * .55, 2., .6)]
        brand(im, g, [vu, vu + 1, vu + 2, vu + 3], bin_ & (Y < my))
    return buit, bin_


def pot(im, q, cx, y0, prof, c, n=3, sch=None, band=None):
    m, h, a, li, r = draai(cx, y0, kr(prof, 8)); omlijn(im, m, q['k_']); t = trap(li, (.80, .30) if n == 3 else (.86, .56, .16)); im[m] = (c + t)[m]
    if band: im[m & (h > band[0]) & (h < band[1])] = band[2] + trap(li, (.45,))[m & (h > band[0]) & (h < band[1])]
    return m
KRUIK = lambda b, h: [(b * .50, 0), (b * .92, h * .22), (b, h * .42), (b * .78, h * .66), (b * .42, h * .80), (b * .46, h * .92), (b * .62, h), (b * .40, h), (0, h * .9)]
KOM = lambda b, h: [(b * .40, 0), (b * .78, h * .30), (b, h * .85), (b, h), (b * .84, h), (b * .5, h * .6), (0, h * .5)]


def cactus(im, q, x, y, g=1.):
    """zuilcactus in een terracotta pot; ribben lopen met de ronding mee"""
    gr, st, k_ = q['gr'], q['st'], q['k_']; ring = lambda P: dichtbij(kr(P))
    for P, w in (([(x - 1, y - 25 * g), (x - 9 * g, y - 26 * g), (x - 11.5 * g, y - 30 * g), (x - 11 * g, y - 38 * g)], 3.3 * g), ([(x + 2, y - 21 * g), (x + 9 * g, y - 22 * g), (x + 11.5 * g, y - 26 * g), (x + 11 * g, y - 33 * g)], 3.1 * g), ([(x - .5, y - 9 * g), (x, y - 26 * g), (x + .5, y - 45 * g)], 5.4 * g)):
        d = ring(P); m = d < w; omlijn(im, m, k_); P2 = kr(P); lk = dichtbij(P2 + np.array([-w * .30, -w * .35])); im[m] = gr + 1; im[m & (dichtbij(P2 + np.array([-w * .55, -.6])) < w * .52)] = gr; im[m & (dichtbij(P2 + np.array([-w * .42, -w * .25])) > w * 1.02)] = gr + 2
        for u in ((-.18, .42) if w > 4 else (.15,)): im[m & (dichtbij(P2 + np.array([u * w, .8])) < .5) & (d < w - 1.1)] = gr + 2
    for dx, dy in ((-3, -34), (-3, -24), (4, -29), (4, -18), (-12, -34), (10, -29)): im[int(y + dy * g), int(x + dx * g)] = gr
    m, h, a, li, r = draai(x, y, [(5.6 * g, 0), (8.0 * g, 9 * g), (9.4 * g, 9.2 * g), (9.4 * g, 12.5 * g), (7.6 * g, 12.5 * g), (7.2 * g, 11 * g), (0, 11 * g)]); omlijn(im, m, k_); cl = q['cl']; im[m] = (cl + 2 + trap(li, (.72, .20)))[m]; im[m & (h < 9.2 * g) & (h > 7.4 * g)] = cl + 4; im[m & (r < 7.3 * g) & (h > 10.5 * g)] = q['wa'] + 3


def vuurschaal(im, q, x, y, g=1., vlam=1.):
    """ijzeren schaal op drie poten met vuur, zoals de vuren op de kaart"""
    k_, wa, vu = q['k_'], q['wa'], q['vu']; ij = q['ij']
    for a, b in ((-1, 0), (1, 0), (.12, 2.2)):
        P = kr([(x + a * 5.2 * g, y - 8 * g), (x + a * 6.6 * g, y - 4 * g), (x + a * 8 * g, y + b * g)]); d = dichtbij(P); m = d < 1.35 * g; omlijn(im, m, k_); im[m] = ij[1]; im[m & (dichtbij(P + [-.5, 0]) < .7)] = ij[0]
    m, h, a, li, r = draai(x, y - 6 * g, [(2 * g, 0), (6.4 * g, 1.6 * g), (9.6 * g, 5.4 * g), (10.6 * g, 6 * g), (10.6 * g, 7.8 * g), (9 * g, 7.8 * g), (7 * g, 5.6 * g), (0, 5 * g)]); omlijn(im, m, k_); im[m] = ij[trap(li, (.72, .20))][m]; im[m & (r < 9 * g) & (h > 4.9 * g) & (li > .3) & (np.abs(a) > .0) & (h < 7.7 * g) & (Y < y - 11.6 * g + 2)] = q['st'] + 2; im[m & (h > 6 * g) & (h < 7.8 * g) & (r > 9.5 * g)] = ij[trap(li, (.35,))][m & (h > 6 * g) & (h < 7.8 * g) & (r > 9.5 * g)]
    v = y - 11.6 * g; brand(im, [staand(x - .5, v, 4.6 * g, 17 * g * vlam, 1.6, .9), staand(x - 4.6 * g, v, 3.0 * g, 10 * g * vlam, -1.4, -.6), staand(x + 4.6 * g, v, 3.2 * g, 12 * g * vlam, 2.2, .5)], [vu, vu + 1, vu + 2, vu + 3])


def platforms(s, q, sch):
    """beide platforms precies zoals ze zijn"""
    cl, st = q['cl'], q['st']; f = lambda s_, f_, X_, Y_: F.schaal(s_, f_, X_, Y_, cl, st); c = [cl + i for i in range(5)]
    podium3(s, FOE, f, c, sch, 3); podium3(s, ME, f, c, sch, 5)


def plank(im, m, q, c, nerf=True):
    """houten balk: licht op de bovenrand, donkere onderrand, een paar nerven die met de balk meelopen"""
    ho = q['ho']; im[m] = ho[1]; im[m & ~op(m, 0, 1)] = ho[0]; im[m & ~op(m, 0, -1)] = ho[2]; omlijn(im, m, q['k_'])


def pal_rustig(q):
    k_, cl, st, vu, wa, gr, ta, lu = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'wa', 'gr', 'ta', 'lu')); f = q['fl'][1]; R = lambda a, n: [*range(a, a + n)]
    return [[k_, *R(cl, 5), *R(st, 4), *R(vu, 4)], [k_, *R(cl, 5), *R(wa, 4), f, st + 1, st + 2, st + 3], [k_, *R(cl + 1, 4), *R(st, 4), *R(ta, 3), wa + 2, wa + 3], [k_, *R(cl + 1, 4), *R(wa + 1, 3), f, *R(gr, 3), *R(lu, 2)]]


# ================================================================ versie A: dezelfde inhoud, opnieuw getekend
def oven_a(cx=76, y0=54):
    prof = kr([(39, 0), (39.6, 5), (38, 13), (33, 23), (25, 32), (17.5, 38), (14, 43), (13.2, 47)], 10).tolist() + [(16.5, 48), (17.5, 49.5), (17.5, 52.5), (16.5, 53.5), (12.5, 53.5), (11.5, 50)]; return draai(cx, y0, prof), cx, y0


def wand_a(im, q):
    """bakstenen muur in de schaduw: rustig vlak, met alleen hier en daar een groepje stenen, houten balk en plint"""
    wa, k_ = q['wa'], q['k_']; m = yy < 48; n = (noise((H, W), 30, 5) - .5) * 1.2; i = np.floor((Y + n) / 6).astype(int); lig = (Y + n) - i * 6 < 1.; st = (X + n) / 13 + .5 * (i % 2) + .1 * np.sin(i * 3.); staand_ = (st - np.floor(st)) * 13 < 1.; j = np.floor(st)
    vlek = np.zeros((H, W), bool)
    for cx, cy, a, b in ((14, 13, 20, 11), (112, 38, 16, 9), (227, 30, 18, 14), (158, 8, 14, 9), (208, 5, 12, 7)): vlek |= ((j * 13 + 6 - 6.5 * (i % 2) - cx) / a) ** 2 + ((i * 6 + 3 - cy) / b) ** 2 < 1
    im[m & vlek & (lig | staand_)] = wa + 2; im[m & vlek & op(lig, 0, 1) & ~staand_ & ~lig] = wa + 1


def gym_fire_3a(vuur=True):
    s, q = rustig('gym_fire_3a'); im = s.img; k_, cl, st, vu, wa, fl, ho, gr, ta, lu = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'wa', 'fl', 'ho', 'gr', 'ta', 'lu'))
    wand_a(im, q)
    # houten balk bovenlangs en staanders
    for x in (24.5, 121, 162.5, 222): m = (np.abs(X - x - .4 * np.sin(Y / 9 + x)) < 3.4) & (yy < 46); zij = X - x; im[m] = ho[1]; im[m & (zij < -1.8)] = ho[0]; im[m & (zij > 1.8)] = ho[2]; omlijn(im, m, k_)
    # raam: diepe gemetselde nis, kozijn, luchtig uitzicht
    def nis(cx, voet, b, h, dik):
        m = boogvorm(cx, voet, b + dik, h + dik); bin_ = boogvorm(cx, voet, b, h); r = m & ~bin_; t = np.where((X - cx) * .6 + (Y - voet + h * .6) * .5 < -b * .25, 1, np.where((X - cx) > b * .3, 3, 2)); im[r] = (cl + t)[r]; im[r & op(~m, 0, 1)] = cl + 1; omlijn(im, m, k_); omlijn(im, bin_, k_); return m, bin_
    m, b = nis(141.5, 38, 13, 28, 4); hv = 26 + 2.4 * np.sin(X / 6. + 1); hv2 = 30.5 + 1.6 * np.sin(X / 5. + 4); im[b] = lu; w = b & ((((X - 137) / 6) ** 2 + ((Y - 19) / 2.2) ** 2 < 1) | (((X - 140) / 3.5) ** 2 + ((Y - 17.4) / 2.2) ** 2 < 1)); im[w] = lu + 1; im[b & (Y > hv)] = gr + 2; im[b & (Y > hv2)] = gr + 1
    koz = b & ((np.abs(X - 141.5) < 1.1) | (np.abs(Y - 24) < 1.1) | ~boogvorm(141.5, 38, 11.4, 26.4)); im[koz] = ho[1]; im[b & (np.abs(X - 140.9) < .6)] = ho[0]; im[b & op(koz, 0, 1) & ~koz & (Y < 28)] = lu
    vb = (np.abs(X - 141.5) < 19.5) & (Y > 38) & (Y < 43); im[vb] = ho[1]; im[vb & (Y < 40)] = ho[0]; im[vb & (Y > 42)] = ho[2]; omlijn(im, vb, k_)
    m, b = nis(192, 44, 23, 38, 4); im[b] = wa + 3; im[b & (X < 192 - 23 + 3)] = k_; im[b & (Y < 44) & (Y > 8) & boogvorm(194, 44, 20, 34)] = wa + 2
    for y in (25, 43.5): pl = b & (np.abs(Y - y) < 1.5); im[pl] = ho[1]; im[pl & (Y < y - .5)] = ho[0]; im[b & (Y > y + 1.5) & (Y < y + 3.5) & (Y < 44)] = wa + 3; im[b & (np.abs(Y - y - 2) < .5) & (Y < 44)] = k_
    for x, y, v, c, n in ((179.5, 23, KOM(6.2, 6.5), st, 3), (193, 23, KRUIK(6., 12), cl + 1, 4), (206, 23, KOM(6, 6.5), ta, 3), (179.5, 41.5, KRUIK(6.6, 12.5), ta, 3), (193, 41.5, KRUIK(6.2, 14), st, 3), (206, 41.5, KRUIK(6.4, 12), cl + 1, 4)): pot(im, q, x, y, v, c, n)
    # plint
    pl = (yy >= 44) & (yy < 49); im[pl] = wa + 2; im[yy == 44] = wa; im[yy == 45] = wa + 1; im[yy == 48] = wa + 3
    # vloer
    tegelvloer(im, q, 24, RIJEN, 3, 49); zonvlek(im, q, ((38, 73), (72, 73), (98, 97), (56, 97)))
    # schaduwen van de oven en de cactus
    schaduw_op(im, (yy > 48) & (((X - 92) / 50) ** 2 + ((Y - 57) / 11.5) ** 2 < 1), q); schaduw_op(im, (yy > 48) & (((X - 24) / 17) ** 2 + ((Y - 87) / 3.6) ** 2 < 1), q)
    (m, h, a, li, r), cx, y0 = oven_a(); t = trap(li, (.90, .66, .34, .02)); im[m] = (cl + t)[m]; im[m & (li < .10) & (a > 1.25)] = cl + 3
    lig, sta, i, j = metsel(h, a, r, 5.2, 9.)
    for h0, h1 in ((31.2, 41.6),):                                                   # een band baksteen op de schouder
        b = m & (h > h0) & (h < h1) & (h < 47); im[b] = (st + np.clip(t - 1, 0, 2))[b]; v = b & (lig | sta); im[v] = (st + np.clip(t, 1, 3))[v]
    groep = m & (h < 31) & (np.abs(a) < 1.5) & (((i == 1) & np.isin(j, (-6, -5, -4))) | ((i == 2) & np.isin(j, (-5, -4))) | ((i == 4) & np.isin(j, (-2, -1, 0))) | ((i == 3) & np.isin(j, (-1,)))); v = groep & (lig | sta); im[v] = np.minimum(cl + t + 1, cl + 4)[v]
    im[m & (h < 1.4)] = cl + 4; keel = m & (r < 12.6) & (h > 48); im[keel] = k_; im[keel & (a < 0) & (np.abs(a) > 1.6)] = st + 3; omlijn(im, m, k_)
    vuurmond(im, q, cx + 15, y0 + 9, 10.5, 21, 9, 5.5, vlammen=vuur, scheef=2.)
    cactus(im, q, 13, 87, .92)
    platforms(s, q, fl[1])
    vuurschaal(im, q, 103, 101, .9); vuurschaal(im, q, 233, 112, 1., .7)
    s.paletten = pal_rustig(q); return s



# ================================================================ versie B: de grote oven als hart van een diepe zaal
HL, HR = 36., 231.                                                                # hoeken van de achterwand
def zijwand(kant):
    """zijwand in perspectief: masker, diepte (1 = achterwand, groter = dichterbij) en hoogte boven de vloer in pixels van de achterwand"""
    hoek = HL if kant < 0 else HR; d = (X - VX) / (hoek - VX); m = d > 1; h = 78 - (Y - VY) / np.maximum(d, .01); return m & (h > 0), d, h


def oven_b(cx=88, y0=51):
    prof = kr([(43, 0), (43.4, 5), (41.5, 12), (37, 21), (31, 29), (25.4, 36), (21, 43), (18.6, 50), (18, 62)], 10); return draai(cx, y0, prof), cx, y0


def gym_fire_3b(vuur=True):
    s, q = rustig('gym_fire_3b'); im = s.img; k_, cl, st, vu, wa, fl, ho, gr, ta, lu = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'wa', 'fl', 'ho', 'gr', 'ta', 'lu'))
    vloer = tegelvloer(im, q, 24, RIJEN, 7, 48); im[yy < 48] = L
    # achterwand: rustig vlak met een ondiepe boog waar de oven in staat
    bg = boogvorm(88, 48, 58, 60, .8); im[bg] = wa + 3; bi = boogvorm(97, 48, 54, 53, .8) & bg; im[bi] = wa + 2; n = (noise((H, W), 30, 5) - .5) * 1.2; i = np.floor((Y + n) / 6).astype(int); u = (X + n) / 13 + .5 * (i % 2); im[bi & (((Y + n) - i * 6 < 1) | ((u - np.floor(u)) * 13 < 1)) & (np.abs((X - 141) / 9) < 1.3) & (np.sin(np.floor(u) * 2 + i) > -.2)] = wa + 3
    rand_ = boogvorm(88, 48, 62.5, 66, .8) & ~bg & (yy < 48); im[rand_] = wa + 1; a_ = np.arctan2(48 - Y, X - 88) * 13; im[rand_ & (np.abs(a_ - np.round(a_)) < .10)] = wa + 2; im[rand_ & op(~boogvorm(88, 48, 62.5, 66, .8), 1, 0)] = wa
    # kast met aardewerk tegen de achterwand
    x0, x1, y0, y1 = 170, 212, 7, 48
    m = (X > x0) & (X < x1) & (yy >= y0) & (yy < y1 + 2); im[m] = wa + 3; rk = m & ((X < x0 + 3) | (X > x1 - 3) | (yy < y0 + 4)); im[rk] = ho[1]; im[m & (X < x0 + 1)] = ho[0]; im[m & (yy < y0 + 2)] = ho[0]; omlijn(im, m, k_)
    zk = (X >= x1 + 1) & (X < x1 + 5) & (yy >= y0) & (yy < y1 + 1); im[zk & (im == L)] = wa + 2
    for y in (22, 35, 48.5): pl = m & (np.abs(Y - y) < 1.6); im[pl] = ho[1]; im[pl & (Y < y - .5)] = ho[0]; im[m & (np.abs(Y - y - 2.2) < .6) & ~rk] = k_
    for x, y, v, c, n in ((179, 20.5, KOM(5, 6), ta, 3), (191, 20.5, KRUIK(5., 8.6), st, 3), (203, 20.5, KOM(5, 6), cl + 1, 4), (179, 33.5, KRUIK(5.2, 9), cl + 1, 4), (191, 33.5, KOM(5.4, 6.4), ta, 3), (203, 33.5, KRUIK(5., 9), st, 3), (179, 46.5, KRUIK(5.4, 9.4), st, 3), (191, 46.5, KRUIK(5., 9), cl + 1, 4), (203, 46.5, KRUIK(5.4, 9), ta, 3)): pot(im, q, x, y, v, c, n)
    # zijwanden
    for kant in (-1, 1):
        w, d, h = zijwand(kant); im[w] = wa + (3 if kant < 0 else 1); 
        i = np.floor(h / 7).astype(int); u = np.log(np.maximum(d, 1)) * 14 + .5 * (i % 2); vg = (h - i * 7 < 1 / np.maximum(d, 1)) | ((u - np.floor(u)) < .10)
        grp = np.sin(np.floor(u) * 2.1 + i * 1.3 + kant) > .15; im[w & vg & grp] = wa + 2 if kant < 0 else wa + 2; pl = w & (h < 4); im[pl] = wa + (2 if kant < 0 else 1); im[w & (h >= 3.2) & (h < 4)] = wa + (1 if kant < 0 else 0); im[w & (np.abs(X - (HL if kant < 0 else HR)) < 1.2)] = k_ if kant > 0 else wa + 2
    pl = (yy >= 44) & (yy < 48) & (X > HL) & (X < HR) & (im == L); im[pl] = wa + 2; im[pl & (yy == 44)] = wa; im[(yy == 48) & (X > HL) & (X < HR)] = wa + 3
    # venster in de linkerwand: hier komt de zon binnen
    w, d, h = zijwand(-1); v = w & (d > 1.09) & (d < 1.40); boog_ = 50 - 10 * ((d - 1.245) / .155) ** 2; r_ = v & (h > 13) & (h < boog_ + 3); b_ = v & (d > 1.13) & (d < 1.36) & (h > 16) & (h < boog_ - 2); im[r_] = cl + 3; im[r_ & (d < 1.13)] = cl + 1; im[r_ & (h < 16)] = cl + 1; omlijn(im, r_, k_); im[b_] = lu; im[b_ & (h < 25 + 2 * np.sin(X * .5))] = gr + 1; im[b_ & (h > 25 + 2 * np.sin(X * .5)) & (h < 29 + 2 * np.sin(X * .4 + 2))] = gr + 2; im[b_ & ((np.abs(d - 1.245) < .013) | (np.abs(h - 33) < .8))] = ho[1]; omlijn(im, b_, k_)
    # oven
    schaduw_op(im, (yy > 48) & (((X - 102) / 50) ** 2 + ((Y - 54) / 11.) ** 2 < 1), q)
    (m, hh, a, li, r), cx, y0 = oven_b(); t = trap(li, (.90, .68, .34, .0)); lig, sta, i, j = metsel(hh, a, r, 5.4, 8.5); im[m] = (cl + t)[m]
    vg = m & (lig | sta & (t < 3)); im[vg] = np.minimum(cl + t + 1, cl + 4)[vg]
    for h0, h1 in ((26.6, 32.),):
        b = m & (hh > h0) & (hh < h1 + 5); im[b] = (st + np.clip(t - 1, 0, 2))[b]; v = b & (lig | sta); im[v] = (st + np.clip(t, 1, 3))[v]
    im[m & (hh < 1.4)] = cl + 4; omlijn(im, m, k_)
    vuurmond(im, q, cx + 11, y0 + 9, 10.5, 22, 9, 5, vlammen=vuur, scheef=2.)
    # balk vlak voor ons, bovenlangs
    b = Y < 4.2 + .5 * np.sin(X / 19.); im[b] = ho[1]; im[b & (Y < 1)] = ho[0]; im[b & (Y > 3.2 + .5 * np.sin(X / 19.))] = ho[2]; omlijn(im, b, k_)
    zonvlek(im, q, ((50, 72), (80, 72), (104, 96), (66, 96)))
    # lont naar de oven, gevlochten touw zoals in de zalen op de kaart
    def touw(P, d0, d1):
        P = kr(P, 24); s_ = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; S = np.linspace(d0, d1, len(P)); D_ = np.sqrt((X[..., None] - P[:, 0]) ** 2 + (Y[..., None] - P[:, 1]) ** 2) - S; D = D_.min(-1); n = D_.argmin(-1); m = D < 0; schaduw_op(im, op(D < .9, 1, 1) & ~m, q)
        omlijn(im, m, st + 3); im[m] = np.where(((s_[n] + (X - P[n, 0]) * .9) / (2.4 + 1.6 * n / len(P))) % 1 < .40, cl + 3, cl + 1)[m]
    touw([(99, 66), (104, 71), (113, 76), (118, 82), (116, 88), (112, 91)], .9, 1.5)
    for k in range(3): u = np.linspace(.2, 6.4, 16); touw(np.c_[107 + (7.2 - k * .4) * np.cos(u), 96 - 2.4 * k + 3.0 * np.sin(u)], 1.5, 1.5)          # de rest ligt opgerold
    platforms(s, q, fl[1])
    vuurschaal(im, q, 15, 98, 1.05); cactus(im, q, 223.5, 53, .72)
    s.paletten = pal_rustig(q); return s


# ================================================================ de finale: een vuurzee
def heet(naam):
    s, K = basis(naam); s.schaduw = [(120, 24, 40)] * 3
    hel(s, [(0, (40, 10, 38)), (24, (104, 20, 44)), (47, (178, 40, 40)), (48, (222, 76, 36)), (70, (196, 46, 38)), (111, (136, 20, 44))])
    q = dict(k_=K([(28, 8, 32)]), cl=K([(255, 206, 122), (196, 104, 78), (156, 70, 66), (112, 42, 58), (72, 20, 46)]), st=K([(214, 90, 60), (134, 44, 56), (96, 26, 50), (58, 12, 40)]),
             vu=K([(226, 50, 38), (255, 132, 32), (255, 212, 80), (255, 252, 212)]), dr=K([(146, 22, 42), (54, 14, 42)]), ar=K(F.TINT)); return s, q


def golven(im, q, rijen, seed, waar, vlammen={}):
    """zee van lava: rijen golven met een scherpe, omkrullende kam; achteraan klein, vooraan groot. Elke golf: gloeiende kam, oranje flank, donker dal voor de volgende"""
    vu, dr = q['vu'], q['dr']
    for n, (y, a, l_, fs) in enumerate(rijen):
        if n in vlammen: brand(im, [staand(*v) for v in vlammen[n]], [vu, vu + 1, vu + 2, vu + 3])
        t = np.arange(-60, 320, .1); fase = 2 * np.pi * t / l_ + fs + .9 * np.sin(2 * np.pi * t / (l_ * 2.7) + fs * 1.7); amp = a * (.66 + .40 * np.sin(2 * np.pi * t / (l_ * 3.1) + fs * 2.3) + .16 * np.sin(2 * np.pi * t / (l_ * 1.37) + fs)); px = t + amp * .85 * np.sin(fase) + amp * .5 * np.maximum(np.cos(fase), 0) ** 2; py = y - amp * np.cos(fase)
        kam = np.full(W, 1e9); ix = np.floor(px).astype(int); ok = (ix >= -8) & (ix < 248); np.minimum.at(kam, ix[ok] % W, py[ok]); top_ = kam[None]; d = Y - top_; m = (d >= 0) & waar; hg = np.clip((y + a - top_) / (2 * a), 0, 1)         # hoe hoog de kam hier is
        g = max(a * .55, 1.); im[m] = L; im[m & (d < g * (.9 + 1.9 * hg))] = vu; im[m & (d < g * (.25 + 1.25 * hg))] = vu + 1; im[m & (d < g * (.85 * hg ** 2) + .35)] = vu + 2
        if a > 2.2: im[m & (d < g * (.75 * hg - .42))] = vu + 3
        if a > 1.6:
            d2 = d - a * (2.0 + .5 * hg); dik = a * .62 * np.clip(hg * 1.7 - .35, 0, 1); im[m & (d2 > 0) & (d2 < dik)] = dr                                       # een donker dal onder elke kam, dat met de golf meeloopt
            im[m & (d2 >= dik) & (d2 < dik + 1.) & (dik > .9)] = vu


def bekken(im, q, spuwen, voorbeeld=None):
    """de twee koppen zoals ze zijn, en gelijkwaardig vuur: de rechterstraal is exact het spiegelbeeld van de linker"""
    vu = q['vu']; vol, bek = F.koppen(im, q, 0, 'open', 2, 2 if spuwen else 1, 2 if spuwen else 1); zonder = im.copy(); links = np.zeros((H, W), bool); rechts = links.copy()
    if spuwen:
        x, y = bek[-1]; g = lambda w, v, *P: tong([(x + a, y + b) for a, b in P], w, v)
        T = [g(9.6, 'straal', (-3, -1), (12, -3), (30, -11), (48, -17), (64, -19), (76, -25), (83, -38), (81, -54)), g(6.4, 'krul', (40, -14), (56, -14), (70, -15), (80, -22), (87, -30), (88, -41)), g(5.6, 'krul', (30, -10), (46, -20), (57, -29), (62, -41), (58, -53)), g(4.6, 'krul', (14, -4), (28, -14), (37, -22), (41, -34)),
             g(4.8, 'krul', (22, -6), (38, -8), (52, -7), (62, -10), (70, -8)), g(5., 'krul', (44, -10), (60, -10), (74, -9), (84, -13), (91, -21)), g(3.6, 'krul', (50, -17), (62, -27), (69, -36), (70, -47))]
        beeld = np.full((H, W), -1); brand(beeld, T, [0, 1, 2, 3], X < 120); sp = np.full((H, W), -1); k = (KX[xx] >= 0) & (KX[xx] < 240); sp[k] = beeld[yy[k], 239 - KX[xx][k]]; links, rechts = beeld >= 0, sp >= 0; al = np.maximum(beeld, sp); im[al >= 0] = vu + al[al >= 0]
        b = F.kop('open', True)
        for kant in (-1, 1):                                                       # het vuur komt uit de keel: kaken en tanden blijven ervoor
            X0 = (KX[xx] if kant < 0 else 239 - KX[xx]) - (bek[-1][0] - 42); Y0 = yy - (bek[-1][1] - 41); in_ = (X0 >= 0) & (X0 < 55) & (Y0 >= 0) & (Y0 < 58); t = np.full((H, W), -1); t[in_] = b[Y0[in_], X0[in_]]; m = (t >= 0) & ~((X0 > 34) & (X0 < 46) & (Y0 > 33) & (Y0 < 46) & np.isin(t, (5, 6))); im[m] = zonder[m]; links &= ~m; rechts &= ~m
    return vol, links, rechts


def silhouet(im, q, m, hh, a, li, r, seed, stenen):
    """de oven tegen het vuur: donker lijf, gloeiende voegen in groepen en een rand die van onderen wordt aangelicht"""
    k_, vu, dr = q['k_'], q['vu'], q['dr']; im[m] = dr + 1; im[m & (np.abs(a) > .95)] = dr; lig, sta, i, j = stenen; v = m & (lig | sta) & (hh > 1) & (np.abs(a) < .95); im[v] = dr; gl = hh + 3 * np.sin(a * 3 + seed); w = m & lig & (hh > 1) & (np.abs(a) < 1.2); im[w & (gl < 27)] = vu; im[w & (gl < 15)] = vu + 1                  # gloeiende voegen, onderaan het heetst
    rnd = m & (op(~m, 1, 0) | op(~m, -1, 0)); im[rnd] = vu; im[rnd & (hh < 30)] = vu + 1


VONK = [(100, 20, 1), (136, 9, 1), (95, 76, 1), (62, 7, 1), (180, 6, 1), (212, 11, 0), (30, 9, 0), (116, 84, 1), (152, 88, 0), (46, 90, 0), (224, 9, 1)]
ZEE = [(50, 1.4, 13, .4), (54, 2.0, 18, 2.1), (59, 2.7, 24, 4.4), (65.5, 3.4, 31, 1.2), (74, 4.4, 40, 3.4), (84.5, 5.4, 50, 5.6), (97, 6.6, 62, 2.2), (110, 5.6, 88, 5.5)]
def vuurzee(naam, versie, spuwen=True):
    s, q = heet(naam); im = s.img; k_, cl, st, vu, dr = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'dr')); T = staand
    # muur als silhouet: balken en openingen, met vuur erachter
    if versie == 'a':
        for x in (24.5, 121, 162.5, 222): im[(np.abs(X - x - .4 * np.sin(Y / 9 + x)) < 3.6) & (yy < 50)] = dr + 1; im[(np.abs(X - x + 3.1 - .4 * np.sin(Y / 9 + x)) < .6) & (yy < 50) & (yy > 14)] = vu
        for cx, voet, b, h in ((141.5, 38, 13, 28), (192, 44, 23, 38)):
            m = boogvorm(cx, voet, b + 4, h + 4); bi = boogvorm(cx, voet, b, h); im[m] = dr + 1; im[bi] = dr if b > 20 else vu + 1; im[bi & (Y > voet - 12 + 2 * np.sin(X * .5))] = vu if b > 20 else vu + 2; im[m & ~bi & op(bi, 0, -1)] = vu
        b = boogvorm(141.5, 38, 13, 28) & ((np.abs(X - 141.5) < 1.2) | (np.abs(Y - 24) < 1.2)); im[b] = dr + 1
        for x, y, v in ((179.5, 26, KOM(6.2, 6.5)), (193, 26, KRUIK(6., 12)), (206, 26, KOM(6, 6.5)), (179.5, 42, KRUIK(6.6, 12)), (193, 42, KRUIK(6.2, 13)), (206, 42, KRUIK(6.4, 12))): m = draai(x, y, kr(v, 8))[0]; im[m] = dr + 1
        im[boogvorm(192, 44, 23, 38) & (np.abs(Y - 26.5) < 1.2)] = dr + 1; O = oven_a()
    else:
        bg = boogvorm(88, 50, 58, 62, .8); r_ = boogvorm(88, 50, 62.5, 68, .8) & ~bg & (yy < 50); im[r_] = dr + 1; a_ = np.arctan2(48 - Y, X - 88) * 13; im[r_ & (np.abs(a_ - np.round(a_)) < .10)] = vu; im[bg] = k_; brand(im, [T(x, 60, w, h, l_, z) for x, w, h, l_, z in ((38, 10, 50, 5, .6), (52, 9, 58, 4, -.6), (124, 9, 60, -5, .6), (139, 10, 48, -4, -.6))], [dr, vu, vu + 1], bg, ((1, 1), (.62, .74), (.30, .5)))
        m = (X > 170) & (X < 212) & (yy >= 7) & (yy < 50); im[m] = dr; im[m & (Y > 36 + 3 * np.sin(X * .35))] = vu; im[m & ((X < 173) | (X > 209) | (yy < 11) | (np.abs(Y - 22) < 1.6) | (np.abs(Y - 35) < 1.6))] = dr + 1
        for x, y, v in ((179, 21, KOM(5, 6)), (191, 21, KRUIK(5., 8.6)), (203, 21, KOM(5, 6)), (179, 34, KRUIK(5.2, 9)), (191, 34, KOM(5.4, 6.4)), (203, 34, KRUIK(5., 9)), (179, 47, KRUIK(5.4, 9.4)), (191, 47, KRUIK(5., 9)), (203, 47, KRUIK(5.4, 9))): im[draai(x, y, kr(v, 8))[0]] = dr + 1
        for kant in (-1, 1): w, d, h = zijwand(kant); im[w] = dr + 1
        im[Y < 4.2 + .5 * np.sin(X / 19.)] = k_; im[op(Y < 4.2 + .5 * np.sin(X / 19.), 0, 1) & (im != k_)] = dr; O = oven_b()
    # achterste vuur langs de hele muur, dan de oven, dan het vuur ervoor
    brand(im, [T(x, 56, w, h, l_, z) for x, w, h, l_, z in ((-4, 10, 44, 4, .7), (14, 9, 34, -3, -.6), (31, 9, 42, 6, .5), (124, 8, 32, -4, -.7), (138, 8, 24, 4, .6), (153, 10, 40, -5, -.6), (170, 8, 26, 4, .7), (187, 10, 42, -5, -.6), (205, 9, 30, 4, .6), (220, 9, 44, -4, -.6), (240, 10, 42, -4, -.7))], [dr, vu, vu + 1], yy < 60, ((1, 1), (.66, .74), (.32, .5)))
    (m, hh, a, li, r), cx, y0 = O; silhouet(im, q, m, hh, a, li, r, 1, metsel(hh, a, r, 5.3, 9.)); mx, b, h = (cx + 15, 10.5, 21) if versie == 'a' else (cx + 11, 10.5, 22); my = y0 + 9
    bu, bi = boogvorm(mx, my, b + 5, h + 5), boogvorm(mx, my, b, h); im[bu] = st + 3; im[bu & ~bi & op(bi, 0, -1)] = vu + 1; im[bi] = vu; brand(im, [T(mx - 3, my + 2, 6, 19, 3, .6), T(mx + 5, my + 2, 5, 15, 2, -.6)], [vu + 1, vu + 2, vu + 3], bi); omlijn(im, bu, k_, Y < my)
    if versie == 'a': kl_ = m & (r < 12.6) & (hh > 48); im[kl_] = vu + 1; im[kl_ & (Y > 1.6) & (np.abs(X - cx) < 8)] = vu + 2
    brand(im, [T(119, 55, 9, 27, -3, .6), T(109, 55, 6, 15, -3, -.6)], [vu, vu + 1, vu + 2])
    golven(im, q, ZEE, 3, yy >= 47, {2: ((112, 63, 5, 17, 3, .6), (52, 62, 6, 17, -3, -.6), (228, 62, 7, 20, -4, -.6)), 3: ((64, 72, 7, 20, 4, .6),), 4: ((106, 84, 6, 18, -3, -.6), (48, 82, 7, 18, -4, .6)), 5: ((132, 96, 7, 17, 4, .6),)}); schoon(im, yy >= 48, 7, 2)
    f = lambda s_, f_, X_, Y_: F.schaal(s_, f_, X_, Y_, cl, st); c = [cl + i for i in range(5)]
    for p_, sd in ((FOE, 3), (ME, 5)):
        voor = im.copy(); podium3(s, p_, f, c, k_, sd); sch = im == k_; sch &= voor != k_; blok_ = (im != voor) & ~sch; im[sch] = np.where(op(blok_, 0, 1) | op(blok_, 0, 2) | op(blok_, 1, 0), vu + 2, vu + 1)[sch]
    vol, li_, re_ = bekken(im, q, spuwen)
    brand(im, [T(x, y, w, h, l_, z) for x, y, w, h, l_, z in ((133, 114, 9, 34, -5, -.7), (147, 114, 7, 21, 5, .7), (236, 114, 9, 30, -5, -.6), (222, 114, 6, 16, 4, .6), (-4, 114, 8, 32, 4, .6))], [vu, vu + 1, vu + 2, vu + 3])
    for x, y, g in VONK:
        if im[y, x] not in range(vu + 1, vu + 4): im[y, x] = im[y + 1, x] = vu + 2; im[y + 2, x - 1] = vu + 1; im[y, x + 1] = vu + 2 if g else im[y, x + 1]
    ar = q['ar']; R = lambda a, n: [*range(a, a + n)]
    s.paletten = [[k_, *R(cl, 5), *R(st, 4), *R(vu, 4)], [k_, *R(ar, 5), ar + 6, *R(vu, 4), cl + 2, cl + 3, cl + 4], [k_, *R(dr, 2), *R(vu, 4), cl + 2, cl + 3, cl + 4, st + 1, st + 2, st + 3], [k_, *R(dr, 2), *R(vu, 4), *R(cl, 5), st + 1, st + 3]]; s.straal = (li_, re_); return s


def finale_fire_3a(): return vuurzee('finale_fire_3a', 'a')
def finale_fire_3b(): return vuurzee('finale_fire_3b', 'b')
def finale_fire_3a_pauze(): return vuurzee('finale_fire_3a_pauze', 'a', False)
def finale_fire_3b_pauze(): return vuurzee('finale_fire_3b_pauze', 'b', False)


SCENES = [gym_fire_3a, gym_fire_3b, finale_fire_3a, finale_fire_3b, finale_fire_3a_pauze, finale_fire_3b_pauze]


# ================================================================ meten en vel
GROOT, KLEIN = ('charizard', 'tyranitar'), ('sandygast', 'growlithe')
def rgb(s, im=None):
    im = s.img if im is None else im; a = np.array(s.kleur)[:, 0][im]; m = im == 0; a[m] = s.verloop(0)[np.nonzero(m)[0]]; return Image.fromarray(a[:, :240].astype(np.uint8))
def zichtbaar(s, wie):
    """hoeveel pixels van de linker- en de rechterstraal in het gevechtsscherm te zien zijn"""
    b = np.array(F.gevecht(Image.fromarray(np.full((H, 240, 3), (255, 0, 255), np.uint8)), *wie)); vrij = (b == (255, 0, 255)).all(-1); return [int((m[:, :240] & vrij).sum()) for m in s.straal] + [int(m[:, :240].sum()) for m in s.straal]


def main():
    """vel: huidig naast A en B, los en in het gevechtsscherm, uitsnedes op 6x en twee goedgekeurde beelden"""
    ft, kop = (ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % b, n) for b, n in (('', 17), ('-Bold', 22))); beeld = lambda n: Image.open(os.path.join(HIER, 'beeld', n + '_dag.png')).convert('RGB'); BX, B = 972, 3 * 972 + 12; v = Image.new('RGB', (B, 9000), (24, 20, 28)); d = ImageDraw.Draw(v); y = 8
    def rij(titel, vakken):
        nonlocal y
        if titel: d.text((12, y), titel, (255, 226, 150), kop); y += 34
        for i, (l, im) in enumerate(vakken): d.text((12 + i * BX, y), l, (235, 235, 235), ft); v.paste(im, (12 + i * BX, y + 24))
        y += 24 + max(im.height for _, im in vakken) + 12
    x4 = lambda im: im.resize((im.width * 4, im.height * 4), 0); x6 = lambda n, vak: beeld(n).crop(vak).resize(((vak[2] - vak[0]) * 6, (vak[3] - vak[1]) * 6), 0)
    R = ('gym_fire_2', 'gym_fire_3a', 'gym_fire_3b'); V = ('finale_fire_b7', 'finale_fire_3a', 'finale_fire_3b'); P = ('finale_fire_1', 'finale_fire_3a_pauze', 'finale_fire_3b_pauze'); N = ('Huidig', 'A: dezelfde inhoud', 'B: sterkere opbouw')
    rij('Rustige zaal', [(n, x4(beeld(f))) for n, f in zip(N, R)]); rij('', [(n + ', in gevecht, grote Pokémon', x4(F.gevecht(beeld(f), *GROOT))) for n, f in zip(N, R)]); rij('', [(n + ', in gevecht, kleine Pokémon', x4(F.gevecht(beeld(f), *KLEIN))) for n, f in zip(N, R)])
    rij('Finale: de koppen spuwen', [(n, x4(beeld(f))) for n, f in zip(N, V)]); rij('', [(n + ', in gevecht, grote Pokémon', x4(F.gevecht(beeld(f), *GROOT))) for n, f in zip(N, V)]); rij('', [(n + ', in gevecht, kleine Pokémon', x4(F.gevecht(beeld(f), *KLEIN))) for n, f in zip(N, V)])
    rij('Finale: pauze tussen twee stoten', [(n, x4(beeld(f))) for n, f in zip(N, P)])
    for t, vak, L_ in (('Uitsnede 6x: oven en wand', (40, 0, 200, 70), R), ('Uitsnede 6x: vloer', (0, 56, 160, 112), R), ('Uitsnede 6x: vuur', (28, 0, 188, 70), V), ('Uitsnede 6x: zee en voorste vlammen', (40, 50, 200, 112), V)): rij(t, [(n, x6(f, vak)) for n, f in zip(N, L_)])
    rij('Ter vergelijking: goedgekeurd', [(n, x4(beeld(n))) for n in ('ijsgrot_2', 'spooktunnel_2')]); v.crop((0, 0, B, y)).save(os.path.join(HIER, 'vel_fire_3.png'))


if __name__ == '__main__': main()
