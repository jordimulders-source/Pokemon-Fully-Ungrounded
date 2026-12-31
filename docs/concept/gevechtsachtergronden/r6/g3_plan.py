"""Ronde 6, reeks 3, groep 'op de planning': Salt Cave (zoutgrot), de donderwolken van Cloud Concourse (donderwolken), de rijdende spooktrein (spooktrein) en de industriele
facility (facility). Alles wat vast staat is driedimensionaal gebouwd en per pixel doorgerekend (gereedschap uit g3_oud.py en gym.py); beweging is film, kring of band.
Gebruik: python3 g3_plan.py [scene ...] (bouwt en maakt vel_g3_plan.png)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import schijf, heel, grens, onder, voronoi, L, W, H, HOR, FOE, ME, xx, yy
from mamallpa_intro import noise
from droog import boog, vlak, lijn, dx_
from droom import ell, plaat, wolkplaat, welving
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, veel, smin, schoon
from g3_oud import start, Oog, reken, zet, richels

PALET = {}
PALET['facility'] = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16, 17, 18], [1, 2, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17], [1, 2, 4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 26, 27], [1, 2, 3, 4, 5, 9, 10, 12, 13, 16, 18, 19, 22, 27]]
PALET['spooktrein'] = [[1, 2, 3, 4, 5, 7, 8, 9, 10, 15, 17, 18, 19, 20], [1, 2, 3, 4, 5, 7, 8, 9, 11, 12, 13, 14, 15, 21], [1, 5, 8, 9, 10, 15, 16, 25, 26, 27, 28, 29, 30, 31], [1, 2, 3, 4, 5, 6, 9, 15, 16, 21, 22, 23, 24, 31]]
BU = lambda m: (np.roll(m, 1, 1) | np.roll(m, -1, 1) | np.pad(m, ((1, 0), (0, 0)))[:H] | np.pad(m, ((0, 1), (0, 0)))[1:]) & ~m
def neer(m, n=1): return np.pad(m, ((n, 0), (0, 0)))[:H]
def op_(m, n=1): return np.pad(m, ((0, n), (0, 0)))[n:]


# ================================================================ gereedschap
class Bouw:
    """verzamelt de dingen van een scene. Een ding wordt gemeten in beeldpixels op de plek waar het staat; hoek = draaiing om de verticale as, kantel = voorover, rol = opzij"""
    def __init__(o, oog): o.O, o.D = oog, []
    def plek(o, sx, sy): g = o.O.grond(sx, sy); return g, g[2] / o.O.f
    def erbij(o, c, q, f, r_, mat, groep, hoek=0., kantel=0., rol=0., hoog=0., rand=True, werp=True, tex=None):
        a, e, d = hoek, kantel, rol; R = np.array([[np.cos(d), np.sin(d), 0], [-np.sin(d), np.cos(d), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, np.cos(e), np.sin(e)], [0, -np.sin(e), np.cos(e)]]) @ np.array([[np.cos(a), 0, -np.sin(a)], [0, 1, 0], [np.sin(a), 0, np.cos(a)]])
        c = np.array(c, float) + (0, hoog * q, 0); los = lambda p: R @ (p - c[:, None]) / q
        if tex: mat = Mat(mat.k, mat.n, mat.grens, tex=lambda p, n, li: tex(los(p), R @ n, li, np.full(len(li), -1)))
        o.D.append(Ding(lambda p: f(los(p)) * q, c, r_ * q, mat, rand=rand, groep=groep, werp=werp)); return len(o.D) - 1


def glinsters(s, b, m, c, plekken):
    """golflijntjes: korte, licht gebogen streepjes in twee fasen die om de beurt oplichten. plekken = (x, y, lengte)"""
    for i, (x, y, n) in enumerate(plekken):
        for j in range(2):
            X = (np.arange(n - j * 2) + x + j * 3) % W; Y = np.full(len(X), y + j * 2); Y[:1] += 1; Y[-1:] += 1
            if m[Y, X].all(): b[Y, X] = c + (i + j) % 2


# ================================================================ 1. Salt Cave: roze en witte zoutlagen, reuzenkristallen van zout, pekel met een zoutrand op de waterlijn
def kubus(b, x, y, a, hk, wi, k_, trede=.60, plek=None):
    """zoutkristal: een kubus in vlakken met een eigen tint, een lichte ribbe langs de randen en op elk vlak een ondiepe, scheve trede (zout groeit in ramen), met schaduw linksboven en licht rechtsonder in
    de trede. hk = (draai, kantel, rol)"""
    h, e, d = hk; R = np.array([[np.cos(d), -np.sin(d), 0], [np.sin(d), np.cos(d), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, np.cos(e), np.sin(e)], [0, -np.sin(e), np.cos(e)]]) @ np.array([[np.cos(h), 0, np.sin(h)], [0, 1, 0], [-np.sin(h), 0, np.cos(h)]])
    al = np.zeros((H, W), bool); pr = lambda v: (x + v[0] * a, y - v[1] * a); lijnen = []; V = []
    for i in range(3):
        for t in (-1, 1):
            n = R[:, i] * t
            if n[2] < -.04: V.append((i, t, n))
    for i, t, n in V:
        u, w = R[:, (i + 1) % 3], R[:, (i + 2) % 3]; c = R[:, i] * t; hoek = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; l_ = n @ np.array([-.52, .70, -.49]); g = 0 if l_ > .62 else 1 if l_ > .36 else 2 if l_ > .10 else 3
        vol = vlak([pr(c + u * p + w * q) for p, q in hoek]); b[vol] = wi + g; al |= vol
        if a > 6 and (a > 10 or g > 0):
            sc = .05 * np.sin(x + i * 2); R1 = [pr(c + u * (p * trede + sc) + w * (q * trede - sc)) for p, q in hoek]; bi = vlak(R1); rnd = bi & ~(np.roll(bi, 1, 0) & np.roll(bi, -1, 0) & np.roll(bi, 1, 1) & np.roll(bi, -1, 1)); m = c + (u + w) * 0; mx, my = pr(m)
            lb = (xx - mx) * .6 + (yy - my) * .8 < 0; b[rnd & lb] = wi + min(g + 1, 4); b[rnd & ~lb & (a > 10)] = wi + max(g - 1, 0)
            if a > 10 and g > 0: R2 = vlak([pr(c + u * (p * trede * .48 + sc * 2) + w * (q * trede * .48 - sc * 2)) for p, q in hoek]); r2 = R2 & ~(np.roll(R2, 1, 0) & np.roll(R2, -1, 0) & np.roll(R2, 1, 1) & np.roll(R2, -1, 1)); b[r2 & lb] = wi + min(g + 1, 4); b[r2 & ~lb] = wi + max(g - 1, 0)
        lijnen += [((i, t), c + u * p + w * q, c + u * p2 + w * q2) for (p, q), (p2, q2) in zip(hoek, hoek[1:] + hoek[:1])]
    zien = {}
    for v, p, q in lijnen: zien.setdefault(tuple(sorted((tuple(np.round(p, 3)), tuple(np.round(q, 3))))), []).append((p, q))
    for l_ in zien.values():
        if len(l_) == 2: b[lijn([pr(l_[0][0]), pr(l_[0][1])]) & al] = wi                                # ribbe tussen twee zichtbare vlakken: vangt het licht
    o = BU(al); b[o] = k_; return al


def _zoutgrot():
    G = lambda y, c: (y, c, c, c); s = start('zoutgrot', [G(0, (60, 34, 70)), G(47, (92, 54, 92)), G(48, (142, 226, 212)), G(60, (92, 198, 196)), G(82, (52, 158, 170)), G(111, (28, 112, 138))], [(34, 110, 132)] * 3)
    b = s.img; O = Oog(4., 34., 200.); B = Bouw(O); T = lambda *k: s.k(*[list(k)] * 3)
    k_ = T((58, 32, 66)); wi = T((255, 253, 246), (252, 232, 222), (234, 200, 200), (196, 154, 176), (142, 106, 146)); ro = T((240, 176, 158), (216, 138, 138), (172, 100, 122), (120, 68, 104)); do = T((94, 54, 92), (74, 42, 80))
    WI = Mat(wi, 5, [.80, .56, .38, .24])
    # achterwand: een rij zware zuilen waar het zout langs is gelopen, met een doorgang in het midden
    Z0 = 54.; q0 = Z0 / O.f; X = lambda sx, z=Z0: (sx - O.cx) * z / O.f
    zuil = [(-24, 19, 2), (8, 14, 0), (33, 13, 4), (58, 15, 1), (86, 14, 4), (172, 20, 4), (208, 17, 1), (238, 15, 4)]
    def wand(p):
        d = Z0 - p[2]; y = p[1]
        for i, (x, r_, v) in enumerate(zuil):
            r = r_ * q0 * (1 + .10 * np.cos(y * .42 + i * 2) + .26 * np.clip(1 - y / 3.0, 0, 1) ** 2 + .16 * np.clip((y - 9) / 4, 0, 1)) + .16 * np.abs(np.sin(y * .95 + i)); c = X(x) + .35 * np.sin(y * .5 + i * 2)
            d = smin(d, np.hypot(p[0] - c, p[2] - Z0 + 1.0 - v * .4) - r, .35)
        gat = np.hypot((p[0] - X(126)) / 9.6, (np.maximum(p[1], 0) - .5) / 14.5) - 1 + .05 * np.sin(p[1] * 1.7); return np.maximum(d, -gat * 5.) * .6
    def lagen(p, n, li):
        y = p[1] + .45 * np.sin(p[0] * .27 + 1) + .25 * np.sin(p[0] * .71 + 2); v = np.full(len(li), -1); t = np.zeros(len(li), int); l_ = .52 - .62 * n[0] + .34 * n[1] + .04 * np.sin(p[1] * .8 + p[0] * .3)
        for k in (.78, .42, .08): t += l_ < k
        zo = (np.abs(y - 3.1) < .55) | (np.abs(y - 9.) < .85); onder = (np.abs(y - 2.42) < .13) | (np.abs(y - 8.0) < .15); t = np.where(onder, np.minimum(t + 1, 3), t)
        hang = 3.1 * np.clip(np.sin(p[0] * 1.05 + 1.2) + .45 * np.sin(p[0] * .43 + 2) - .35, 0, 1.1) ** .7; tong = (y < 8.4) & (y > 8.15 - hang); rnd = (y <= 8.15 - hang) & (y > 7.8 - hang) & (hang > .3); t = np.where(rnd, np.minimum(t + 1, 3), t); return li, np.where(zo | tong, wi + 1 + t, ro + t)
    B.D.append(Ding(wand, (0, 6, Z0), 60, Mat(ro, 4, [.6, .4, .2], tex=lagen), groep=1))
    # diep in de doorgang nog een rij zuilen, bijna in het donker
    def ver(p): return np.minimum(72 - p[2], np.min([np.hypot(p[0] - X(x, 70), p[2] - 70) - w_ * (1 + .18 * np.cos(p[1] * .5 + x)) for x, w_ in ((96, 2.6), (111, 2.0), (144, 1.8), (158, 2.8))], 0)) * .7
    B.D.append(Ding(ver, (0, 6, 72), 60, Mat(do, 2, tex=lambda p, n, li: (li, np.where((n[0] < .15) & (n[2] > -.985), do, do + 1))), groep=2, rand=False, werp=False))
    # druipstenen van zout: dikke, geribbelde tanden
    def druip(sx, z, l_, r_, g, sd):
        q = z / O.f
        def f(p): y = -p[1] / l_; r = r_ * (1 - np.clip(y, 0, 1)) ** .75 * (1 + .13 * np.sin(y * 13 + sd)) + .5; return np.maximum(np.hypot(p[0] - 1.4 * np.sin(y * 3 + sd), p[2]) - r, np.maximum(-p[1] - l_, p[1] - 12)) * .6
        B.erbij((X(sx, z), O.scherm(0, 0, z)[1] * q + 1, z), q, f, l_ + 14, WI, g)
    for a in ((12, 40, 20, 6, 20, 1), (24, 42, 11, 4.4, 21, 2), (72, 40, 14, 5.4, 22, 3), (99, 42, 22, 6.4, 23, 4), (152, 42, 14, 5.4, 25, 7), (205, 40, 12, 5, 27, 9), (229, 40, 23, 6.6, 28, 3), (243, 42, 12, 4.6, 29, 6)): druip(*a)
    r = reken(O, B.D, 150.); zet(b, r, B.D, k_, 9); b[(r['idn'] == -1) & (yy < 50)] = do + 1
    for x, y, a, hk in ((134, 9, 6.6, (.95, .5, .25)), (126, 27, 13., (.62, .46, -.10)), (107, 41, 7.4, (.35, .42, .22)), (147, 41, 8.4, (1.0, .44, -.16)), (118, 48, 5., (.9, .5, -.1)), (130, 48.6, 6.4, (.42, .5, .12))): kubus(b, x, y, a, hk, wi, k_)
    wd = T((30, 118, 142)); wl = T((170, 236, 222), (96, 202, 200)); s.kring(wl, 2, 32)
    # de waterlijn: een bobbelige witte zoutrand langs alles wat uit de pekel steekt, met een donkere spiegeling eronder
    land = (b != L) & (yy < 60); voet = land & ~op_(land)
    for x in range(W):
        y = np.nonzero(voet[:, x])[0]
        if not len(y): continue
        y = y.max(); d_ = 1.4 + .9 * np.sin(x * .47) + .6 * np.sin(x * .21 + 2); n = int(round(max(d_, 1)))
        b[y - n + 1:y + 1, x] = wi + (1 if np.sin(x * .47 + .8) > -.3 else 2); b[y - n + 1, x] = wi; b[y + 1, x] = wd
        if np.sin(x * .33) + np.sin(x * .11 + 1) > -.4: b[y + 2, x] = wd
    def korstvlak(m, sd, c=22.):
        _, tp = voronoi(xx + 4000. + (noise((H, W), 8, sd) - .5) * 8, yy * 2.2 + (noise((H, W), 8, sd + 1) - .5) * 9, c, 31, c * 999); rp = heel(grens(tp) & m, 7); q = onder(rp, 1) & m; b[q] = wi + 2; b[rp] = wi
    def zoutvoet(al, y0, x0): rand = al & ~op_(al) & (yy > y0); b[rand] = wi + 1; b[rand & (dx_(x0) > 0)] = wi + 3
    # zoutbanken in de pekel, met druipkegels en losse kristallen erop
    for p_, sd, dk in (((4, 84, 33, 9), 3, 7), ((233, 103, 20, 5.4), 7, 5), ((82, 63, 11, 2.8), 2, 3), ((104, 82, 8, 2.3), 6, 3), ((47, 62, 6, 1.7), 8, 2)): m, al = plaat(b, p_, (wi, wi + 1, wi + 2), (ro, ro + 1, ro + 2, ro + 3), wd, sd, dk, .05); zoutvoet(al, p_[1], p_[0] + p_[2] * .4)
    B2 = Bouw(O)
    def kegel(sx, sy, h, r_, g, sd):
        c, q = B2.plek(sx, sy)
        def f(p): y = p[1] / h; r = r_ * (1 - np.clip(y, 0, 1)) ** .62 * (1 + .10 * np.sin(y * 17 + sd)) + .35 * np.clip(1 - y * 5, 0, 1) * r_; return np.maximum(np.hypot(p[0] - h * .05 * np.sin(y * 3 + sd), p[2]) - r, np.maximum(p[1] - h, -p[1] - 1)) * .6
        B2.erbij(c, q, f, h + r_, Mat(wi, 5, [.78, .50, .34, .20]), g)
    for a_ in ((9, 82, 34, 7.5, 1, 1), (-3, 86, 20, 6, 2, 4), (21, 87, 12, 4.6, 3, 2)): kegel(*a_)
    r = reken(O, B2.D, 150.); q = (r['idn'] == -2) & (r['sch'] < .5) & (b == wi + 1); b[q] = wi + 2; zet(b, r, B2.D, k_, 5)
    for x, y, a_, hk in ((228, 95, 6.6, (.5, .5, .12)), (239, 99, 4.6, (1.0, .45, -.2)), (32, 86, 3.6, (.8, .5, .1))): kubus(b, x, y, a_, hk, wi, k_)
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (wi, wi + 1, wi + 2), (ro, ro + 1, ro + 2, ro + 3), wd, sd, 9, .04, None, (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113))
        korstvlak(m & (schijf(p_) < .86), sd); zoutvoet(al, p_[1], p_[0] + 20)
    s.kl = dict(k_=k_, wi=wi, ro=ro, do=do, wl=wl, wd=wd)
    glinsters(s, b, (b == L) & (yy > 54), wl, ((70, 60, 7), (30, 66, 7), (90, 72, 8), (52, 78, 9), (14, 84, 8), (100, 88, 9), (74, 94, 8), (136, 92, 9), (170, 97, 9), (206, 92, 9), (240, 74, 7), (150, 106, 9), (190, 107, 9), (228, 104, 9)))
    return s


def zoutgrot():
    s = _zoutgrot(); K = s.kl; b = s.img; wi, wl, k_ = K['wi'], K['wl'], K['k_']; leeg = b.copy()
    def drup(x, y0, y1):                                                                         # een druppel zwelt aan de punt van een druipsteen, valt en maakt een kring in de pekel
        F = [leeg.copy()]
        for h in (0., .02, .16, .46, .92):
            i = leeg.copy(); Y = int(y0 + (y1 - y0) * h); i[Y:Y + (2 if h < .1 else 3), x] = wi; i[Y + (1 if h < .1 else 2), x] = wl; F.append(i)
        for a, e in ((2, .8), (4.4, 1.5), (7, 2.2)):
            i = leeg.copy(); d = ell(x, y1, a, e); rg = (d < 1) & ~(np.roll(d < 1, 1, 0) & np.roll(d < 1, -1, 0) & np.roll(d < 1, 1, 1) & np.roll(d < 1, -1, 1)) & np.isin(leeg, (L, wl, wl + 1, K['wd'])); i[rg] = wl if a < 7 else wl + 1
            if a < 3: i[y1 - 3:y1 - 1, x] = wi
            F.append(i)
        return F
    s.film((64, 8, 16, 64), drup(70, 11, 57), 7, wacht=150); s.film((224, 16, 16, 48), drup(227, 25, 55), 7, wacht=210, fase=90)
    F = [leeg]                                                                                   # een schittering loopt over het grote kristal
    for n in (1, 2, 3, 2, 1):
        i = leeg.copy()
        x, y = 145, 14; i[y - n:y + n + 1, x] = wi; i[y, x - n:x + n + 1] = wi; F.append(i)
    s.film((136, 8, 16, 16), F, 6, wacht=170, fase=40)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 2. de donderwolken van Cloud Concourse: een aambeeldwolk die van binnen oplicht


def donder(b, bol, c, romp, gloed=None, plek=None, voet=None):
    """donderwolk uit ronde koppen (x, y, breed, hoog), van achter (boven) naar voren (onder). Elke kop heeft een lichte kruin linksboven, een flank en een schaduwrand rechtsonder; hoe lager en rechtser in de
    romp (x, y, breed, hoog), hoe donkerder. gloed = (x, y, straal, breed, tinten van fel naar zwak): licht binnenin, dat door de dunne randen van de koppen heen komt en het dikke hart donkerder laat.
    voet = lijn waar de wolk ophoudt, golvend"""
    al = np.zeros((H, W), bool); n = len(c) - 1; c = np.array(c)
    for i, (x, y, a, e) in enumerate(bol):
        dx, dy = dx_(x), yy - y; w = 1 + .025 * np.sin(np.arctan2(dy, dx) * 5 + i * 1.9); D = lambda ox, oy, k: np.hypot((dx + ox * a) / (a * k), (dy + oy * e) / (e * k)) / w < 1
        m = D(0, 0, 1); v = np.ones((H, W), bool) if plek is None else plek
        if voet: v = v & (yy < voet + 1.5 * np.sin(xx * .16 + 1) + 1.1 * np.sin(xx * .37 + 2))
        t0 = 1.35 + (y - romp[1]) / romp[3] * 1.1 + dx_(x)[0, int(romp[0]) % W] * -1 / romp[2] * .55; t0 = int(np.clip(round(t0), 1, n - 1)); lg = [(m, t0 + 1), (D(.09, .15, .91), t0), (D(.24, .34, .64), t0 - 1)]
        if t0 >= n - 1 and i % 2: lg = lg[:2]
        for k, (q, T) in enumerate(lg): q = q & m & v; b[q] = c[min(T, n)]
        for gx, gy, r, br, t in gloed or ():                                                     # licht van binnenuit: elke kop krijgt een ronde sikkel aan de kant van het licht, dichtbij breed en fel, verder weg smal en zwak
            ux, uy = dx_(gx)[0, int(x) % W] / br, y - gy; r_ = np.hypot(ux, uy); u = r_ / r
            if u > 1.15: continue
            ux, uy = (-ux / r_, -uy / r_) if r_ > 2 else (-.5, -.8)
            for k, o_ in ((2, .62), (1, .42), (0, .20)):                                         # van zwak en breed naar fel en smal; de rest van de kop houdt zijn gewone licht en schaduw
                T = k + (u > .38) + (u > .72); q = m & v & ~D(ux * o_, uy * o_, 1.)
                if T < 3: b[q] = t[T]
        al |= m & v
    b[al] = schoon(np.where(al, b, 0), al, 8)[al]; return al


def _donderwolken():
    s = start('donderwolken', [(0, (62, 66, 96), (54, 36, 74), (10, 12, 36)), (16, (88, 94, 124), (104, 52, 88), (20, 24, 62)), (34, (134, 138, 150), (190, 88, 84), (36, 44, 98)), (47, (186, 184, 166), (246, 152, 96), (62, 78, 140)), (60, (128, 128, 148), (164, 84, 96), (40, 48, 104)), (84, (70, 70, 102), (86, 46, 84), (20, 22, 60)), (111, (40, 38, 70), (46, 28, 64), (10, 10, 36))],
                           [(48, 46, 82), (58, 34, 72), (12, 12, 40)])
    b = s.img
    wo = s.k([(178, 188, 216), (126, 132, 174), (88, 90, 136), (60, 58, 102), (38, 36, 72)], [(240, 176, 150), (192, 118, 134), (136, 78, 118), (90, 52, 98), (54, 34, 74)], [(116, 130, 190), (80, 90, 152), (54, 60, 116), (34, 36, 82), (20, 20, 54)])
    ve = s.k([(150, 152, 168), (122, 124, 148), (98, 98, 128)], [(222, 128, 104), (172, 88, 96), (124, 62, 88)], [(56, 68, 128), (42, 50, 106), (30, 36, 84)])
    # het licht binnenin: drie kleurkringen (kern, midden, rand) die samen aanzwellen en uitdoven; de plek in de kring is de fase, dus elke wolk ademt op zijn eigen moment
    def adem(uit, aan):
        f = (0., .22, .62, 1., .70, .30); r = lambda t: [tuple(int(a + (e - a) * q) for a, e in zip(uit[t], aan[t])) for q in f]; n = s.k(r(0), r(1), r(2)); s.kring(n, 6, 26); return n
    g0 = adem([(122, 130, 174), (190, 118, 138), (78, 88, 152)], [(226, 250, 255), (238, 250, 255), (222, 248, 255)]); g1 = adem([(108, 112, 156), (168, 102, 130), (68, 76, 138)], [(124, 206, 250), (130, 196, 250), (110, 194, 250)]); g2 = adem([(94, 96, 142), (146, 86, 124), (58, 64, 122)], [(74, 134, 210), (82, 112, 196), (54, 104, 200)])
    GL = lambda f: [g0 + f, g1 + f, g2 + f]; WO = [wo + i for i in range(5)]; VE = [ve + i for i in range(3)]
    # het plafond: zware zakken die uit de bewolking hangen (deze band drijft)
    for x, y, a, e in ((30, -1, 12, 9), (76, 0, 11, 7.4), (90, -3, 14, 11), (136, -1, 12, 9), (184, 0, 11, 7), (243, 0, 11, 7), (4, -4, 23, 15), (52, -5, 21, 17), (112, -5, 18, 16), (158, -6, 22, 18), (201, -3, 14, 13), (222, -5, 17, 16)):
        d = ell(x, y, a, e); m = (d < 1) & (yy < 13); b[m] = wo + 4; b[m & (ell(x - 1.2, y - 2.2, a * .94, e * .92) < 1)] = wo + 3; b[m & (ell(x - 3, y - 4.6, a * .8, e * .85) < 1)] = wo + 2
    # verre banken: lang en laag, een paar koppen
    donder(b, [(16, 45, 15, 6), (52, 46, 13, 5), (36, 42, 12, 6), (0, 49, 18, 5), (24, 50, 22, 5), (48, 50, 20, 4.6), (70, 50, 15, 4)], VE, (30, 46, 60, 10), voet=52)
    donder(b, [(204, 42, 13, 7), (238, 41, 12, 7), (184, 47, 14, 6), (220, 45, 16, 7), (250, 46, 12, 7), (196, 50, 20, 5), (228, 50, 22, 5), (172, 51, 15, 4)], VE, (214, 46, 60, 10), voet=52)
    donder(b, [(228, 31, 9, 7), (217, 35, 9, 7), (238, 36, 10, 8), (227, 38, 11, 8), (208, 42, 10, 7), (246, 43, 11, 8), (219, 45, 11, 8), (234, 46, 12, 8), (202, 48, 9, 5), (250, 51, 12, 6), (212, 51, 11, 6), (228, 53, 12, 6)], WO[1:], (226, 42, 34, 14), ((227, 42, 16, 1.5, GL(3)),), voet=54)
    donder(b, [(115, 21, 6.5, 5.5), (127, 22, 13, 9), (140, 25, 8.5, 7), (101, 32, 6.5, 5.5), (113, 32, 14, 10.5), (156, 36, 8, 7), (143, 34, 14, 10.5), (91, 43, 8, 6.5), (128, 39, 17, 12), (167, 46, 9, 7), (103, 46, 15, 11), (153, 47, 16, 11), (82, 51, 7, 5), (177, 53, 8, 5), (120, 53, 15, 10), (93, 55, 12, 7), (166, 55, 12, 6), (138, 56, 17, 9), (109, 58, 12, 6)], WO, (124, 38, 50, 20), ((130, 42, 23, 1.5, GL(0)),), voet=55)
    # onder je: lange donkere banken, met diep binnenin nog een licht dat aanzwelt
    b[(yy > 101 + 1.5 * np.sin(xx * .1)) & (b == L)] = wo + 4
    donder(b, [(2, 66, 13, 7), (22, 68, 13, 6.5), (40, 72, 11, 5), (-8, 73, 14, 7), (12, 75, 15, 7), (32, 77, 13, 5.5)], WO[1:], (12, 70, 36, 14), ((14, 72, 12, 2., GL(2)),), voet=79)
    donder(b, [(250, 90, 15, 7), (100, 89, 14, 6), (120, 94, 16, 7), (84, 95, 15, 6), (232, 95, 17, 8), (150, 99, 20, 7), (212, 99, 19, 7), (180, 101, 22, 7), (104, 101, 20, 8), (252, 101, 20, 9), (134, 107, 22, 9), (232, 107, 22, 9), (168, 109, 24, 9), (202, 109, 24, 9), (110, 112, 18, 9), (252, 112, 18, 9)], WO[1:], (190, 104, 90, 34), ((108, 96, 13, 1.8, GL(4)),))
    donder(b, [(2, 92, 15, 7), (24, 96, 14, 6), (-10, 99, 14, 8), (12, 101, 17, 8)], WO[1:], (10, 96, 40, 12))
    FM = wolkplaat(b, FOE, WO, 9, (4.4, 6.4, 8.4, 6.6, 10, 7.6, 10.4, 7, 9, 6, 4.6), 1); MM = wolkplaat(b, ME, WO, 12, (5, 7, 6, 8, 6, 7, 5), 1)
    for x, y, a, f in ((142, 62, 9, FM), (152, 65, 7, FM), (208, 71, 10, FM), (197, 74, 6, FM), (214, 60, 6, FM), (48, 106, 9, MM), (60, 109, 7, MM), (100, 109, 8, MM)): welving(b, x, y, a, WO, f & (b == wo + 1))
    s.kl = dict(wo=wo, g=(g0, g1, g2)); return s


def donderwolken():
    s = _donderwolken(); b = s.img; leeg = b.copy(); vo = s.k([(232, 250, 255), (120, 196, 250)], [(244, 250, 255), (134, 180, 248)], [(226, 248, 255), (92, 170, 244)])
    def flits(i, pts, dik=1, deel=1., n=3):                                                      # blauwe ontlading: witte kern met een blauwe rand
        p = pts[:max(2, int(np.ceil(len(pts) * deel)))]; m = lijn(p); q = (np.roll(m, 1, 1) | (np.roll(m, -1, 1) if dik > 1 else m)) & ~m; i[q] = vo + 1; i[m] = vo if n < 3 else vo + 1
    A = [(105, 54), (103, 57), (106, 60), (99, 68), (101, 70), (100, 74), (106, 80), (104, 83), (107, 90)]; Z1 = [(106, 60), (110, 62), (111, 67), (114, 69)]; Z2 = [(100, 74), (97, 78), (98, 80), (94, 86)]
    F = [leeg]
    for deel, z, n in ((.45, 0, 2), (.8, 0, 2), (1., 1, 2), (1., 1, 2), (1., 0, 3), (.5, 0, 3)):
        i = leeg.copy(); flits(i, A, 2, deel, n)
        if z: flits(i, Z1, 1, 1., 3); flits(i, Z2, 1, 1., 3)
        F.append(i)
    s.film((88, 48, 32, 48), F, 6, wacht=250)
    def vonk(x, y, seed, n=6, stap=(5, 1.6)):                                                    # een schokje kruipt langs de rand van een wolk en dooft uit
        r = np.random.default_rng(seed); o = [leeg]
        for f in range(n):
            i = leeg.copy(); X, Y = x + f * stap[0], y + f * stap[1]; p = [(X, Y)]
            for _ in range(3 if 0 < f < n - 1 else 2): X, Y = X + r.uniform(1.5, 3.2), Y + r.uniform(1.6, 3.2) * (-1) ** len(p); p.append((X, Y))
            flits(i, p, 1, 1., 2 if 0 < f < n - 1 else 3); o.append(i)
        return o
    s.film((112, 64, 48, 24), vonk(118, 71, 4, 6, (4.6, 1.7)), 7, wacht=170, fase=60); s.film((0, 88, 40, 24), vonk(4, 97, 9, 5, (5, -.2)), 7, wacht=230, fase=130)
    s.banden = [(0, 2, 0), (14, 0, 0)]; s.paletten = PALET.get(s.naam); return s


# ================================================================ 3. de rijdende spooktrein: schrootwagons met groen spooklicht, het landschap trekt in lagen voorbij
def _spooktrein(draai_=0.):
    G = lambda y, c: (y, c, c, c); s = start('spooktrein', [G(0, (38, 22, 62)), G(11, (62, 36, 86)), G(20, (112, 82, 122)), G(24, (124, 106, 130)), G(33, (136, 170, 150)), G(36, (66, 100, 108)), G(42, (62, 92, 104)), G(54, (46, 48, 74)), G(111, (46, 48, 74))], [(28, 24, 50)] * 3)
    b = s.img; Q = 1 / 12; O = Oog(176 * Q, -90., 400.); B = Bouw(O); T = lambda *k: s.k(*[list(k)] * 3)
    k_ = T((22, 14, 36)); ro = T((232, 158, 104), (190, 110, 80), (142, 74, 70), (98, 50, 62), (62, 32, 50)); st = T((156, 164, 182), (108, 114, 142), (74, 76, 108), (48, 46, 76))
    gr = T((232, 255, 224), (142, 246, 178), (62, 190, 142), (34, 118, 112)); gd = T((62, 62, 86), (34, 34, 58))
    P = lambda sx, z, y=0.: ((sx - 120) * Q * z / 400, y * Q, z * Q)
    RO = Mat(ro, 5, [.74, .50, .32, .18]); ST = Mat(st, 4, [.62, .40, .22])
    naden = lambda u, px, lijst: np.any([np.abs(u - v) < px for v in lijst], 0)
    # --- een platte schrootwagon: een stalen onderstel, daarop aan elkaar geklonken platen in verschillende kleuren roest
    def platte(sx, z, lh, d, hoek, g, sch=1.):
        X = [-lh, -lh * .62, -lh * .20, lh * .22, lh * .66, lh]; px = .62 / sch
        def dek(p, n, li, v):
            x, y, z_ = p; boven = n[1] > .6; i = np.clip(np.searchsorted(X, x) - 1, 0, 4); half = z_ > np.array([4, -6, 7, -3, 5])[i] ; toon = np.array([[1, 1, 1, 1, 1], [1, 2, 1, 1, 1]])[half.astype(int), i]
            zn = np.array([4, -6, 7, -3, 5])[i]; e = np.min([np.abs(x - v_) for v_ in X], 0); f = np.abs(z_ - zn); t = toon + (li < .42) + (li < .24)
            naad = (e < px) | (f < px * 2.2); licht = ((x - np.array(X)[i] < px * 3.2) & (x - np.array(X)[i] > px)) | ((z_ - zn < 0) & (z_ - zn > -px * 6.5))
            t = np.where(licht & (toon == 1) & (li > .42), 0, t); t = np.where(naad, 3, t);
            for a_, c_, u_, w_ in ((-lh * .74, 12, 7, 5), (lh * .50, -13, 8, 5), (lh * .02, 20, 9, 4)): q = np.hypot((x - a_ + 2 * np.sin(z_ * .5)) / u_, (z_ - c_) / w_); t = np.where((q < 1) & (t == 1), 2, t)
            gat = np.hypot((x - lh * .84 + 1.5 * np.sin(z_ * .6)) / 7, (z_ - d * .46 + np.sin(x * .9)) / 7); t = np.where(gat < 1.35, 3, t); rand = (np.abs(np.abs(x) - lh + 1.) < 1.2) | (z_ < -d + 2.4); t = np.where(rand, np.where(li > .4, 0, 1), t)
            zij = ro + np.where(y > 18.2, 0, np.where(y > 14.2, 2, np.where(y > 13., 4, 3))) + (n[0] > .5); rib = np.abs((x + 200) % 22 - 11) < 1.5; zij = np.where(rib & (y < 18.2), np.where((x + 200) % 22 < 11, ro + 1, ro + 3), zij);
            top_ = np.where(gat < .62, gr + 1, np.where(gat < 1., gr + 2, ro + np.minimum(t, 4))); return li, np.where(boven, top_, np.minimum(zij, ro + 4))
        B.erbij(P(sx, z), Q, lambda p: doos3(p, (0, 15.5, 0), (lh, 4.5, d), .9), lh * 1.3 + d, RO, g, hoek, tex=dek)
        B.erbij(P(sx, z), Q, lambda p: doos3(p, (0, 8.5, 0), (lh * .9, 3., d * .74), .6), lh * 1.3, ST, g + 1, hoek)
        wielen(sx, z, [lh * v for v in (-.80, -.52, .52, .80)], d * .80, hoek, g + 2)
        for t in (-1, 1): B.erbij(P(sx, z), Q, lambda p, t=t: np.minimum(staaf3(p, (t * lh, 14.5, -d * .55), (t * (lh + 5), 14.5, -d * .55), 1.5), np.maximum(np.hypot(p[1] - 14.5, p[2] + d * .55) - 3.4, np.abs(p[0] - t * (lh + 5.5)) - .9)), lh * 1.4, ST, g + 3, hoek)
    def wielen(sx, z, xs, d, hoek, g):
        for x in xs:
            def tex(p, n, li, v, x=x):
                u, w = p[0] - x, p[1] - 7; r_ = np.hypot(u, w); h = np.arctan2(w, u) + draai_; sp = np.abs(((h / (2 * np.pi) * 5) % 1) - .5) > .33; v = np.where(n[2] < -.6, np.where(r_ > 5.4, st + (w < u * .6), np.where(r_ < 1.7, st + 1, np.where(sp, st + 2, k_))), v); return li, v
            B.erbij(P(sx, z), Q, lambda p, x=x: np.maximum(np.hypot(p[0] - x, p[1] - 7) - 7.2, np.abs(p[2] + d) - 1.6), 90, ST, g, hoek, tex=tex)
    # --- een rijtuig: ronde dakplaten vol lappen, stalen wanden met roest onderaan, ramen vol groen licht
    LH, D_ = 64., 25.
    def romp(p): return np.maximum(doos3(p, (0, 24, 0), (LH, 14, D_), 1.2), p[1] - 31.5)
    def dak(p): u = p[2] / (D_ + 2.5); return np.maximum(np.maximum(np.abs(p[1] - (37.5 - 6.5 * u * u) + 1.6) - 1.6, np.abs(p[2]) - D_ - 2.5), np.abs(p[0]) - LH - 2.5) * .7
    def wand(p, n, li, v):
        x, y, z_ = p; voor = n[2] < -.6; u = (x + 200) % 21 - 10.5; rij = np.abs(x) < LH - 4; raam = rij & (np.abs(u) < 6.2) & (y > 19) & (y < 30); kz = rij & (np.abs(u) < 7.4) & (y > 17.8) & (y < 31) & ~raam
        t = st + 1 + (li < .40) + (li < .2); t = np.where(np.abs(np.abs(u) - 9.6) < .6, st + 2, t); t = np.where((y < 13.6 + 2.2 * np.abs(np.sin(x * .21)) * np.abs(np.sin(x * .083 + 1))), ro + 2 + (li < .4), t); t = np.where(np.abs(y - 16.4) < .6, st, t); t = np.where(kz, np.where((u < -6.2) | (y > 30), ro + 1, ro + 3), t)
        glas = np.where(np.hypot(u, (y - 22.5) * 1.1) < 3.4, gr + 1, gr + 2); glas = np.where((y > 27.6) | (np.abs(np.abs(u) - 5.7) < .6), gr + 3, glas); glas = np.where(np.abs(u) < .6, ro + 3, glas); return li, np.where(voor, np.where(raam, glas, t), np.where(n[0] > .5, st + 3, t))
    def dakplaat(p, n, li, v):
        x, y, z_ = p; X = np.array([-90, -47, -21, 9, 33, 90.]); i = np.searchsorted(X, x) - 1; e = np.min(np.abs(x[None] - X[:, None]), 0); t = np.where(z_ < -13, 1, np.where(z_ < 4, 0, np.where(z_ < 17, 1, 2))) + np.array([0, 1, 0, 0, 1])[np.clip(i, 0, 4)]; t = np.where(li < .30, t + 1, t); t = np.where(e < .7, 3, np.where((x - X[np.clip(i, 0, 5)] < 2.0), np.maximum(t - 1, 0), t)); t = np.where((n[2] < -.5) & (z_ < -D_ + 1) & (n[1] < .5), 3, t); return li, ro + np.minimum(t, 4)
    HK = -.05; W1 = P(36, 404)
    B.erbij(W1, Q, romp, 90, ST, 10, HK, tex=wand); B.erbij(W1, Q, dak, 90, RO, 11, HK, tex=dakplaat); B.erbij(W1, Q, lambda p: doos3(p, (0, 8.6, 0), (LH * .9, 2.4, D_ * .7), .6), 80, ST, 12, HK); wielen(36, 404, [LH * v for v in (-.8, -.5, .5, .8)], D_ * .84, HK, 13)
    for x, z_ in ((-38, 2), (20, -3)): B.erbij(W1, Q, lambda p, x=x, z_=z_: np.minimum(np.maximum(np.hypot(p[0] - x, p[2] - z_) - 3., np.abs(p[1] - 38) - 3), ei3((p[0] - x, p[1] - 41, p[2] - z_), (0, 0, 0), (4.6, 1.8, 4.6))), 70, ST, 15, HK)
    platte(178, 400, 65., 32., .035, 20); platte(64, 297, 53., 25., .03, 30, 1.35)
    B.erbij(P(108.5, 402), Q, lambda p: staaf3(p, (-7, 13, -6), (9, 14, -8), 1.3), 14, ST, 24)            # de koppeling tussen rijtuig en platte wagon
    for z_ in (376, 424): B.D.append(Ding(lambda p, z_=z_: np.maximum(np.abs(p[1] - .06) - .10, np.abs(p[2] - z_ * Q) - .10), (0, 0, z_ * Q), 16., Mat(st, 4, tex=lambda p, n, li: (li, np.where(n[1] > .5, st, st + 2))), rand=False, groep=40, werp=False))
    # twee lantaarns op de hoeken van de platte wagon
    for x, z_ in ((-60, 25), (60, 27)):
        B.erbij(P(178, 400), Q, lambda p, x=x, z_=z_: np.minimum(np.minimum(np.maximum(np.hypot(p[0] - x, p[2] - z_) - 3.6, np.abs(p[1] - 21) - 1.2), np.maximum(np.hypot(p[0] - x, p[2] - z_) - 4.3 + .9 * np.clip(p[1] - 30, 0, 4), np.abs(p[1] - 31) - 1.6)), bol3(p, (x, 33.4, z_), 1.2)), 80, ST, 50, .035)
        B.erbij(P(178, 400), Q, lambda p, x=x, z_=z_: np.maximum(np.hypot(p[0] - x, p[2] - z_) - 2.7, np.abs(p[1] - 26) - 4.6), 80, ST, 50, .035, tex=lambda p, n, li, v, x=x: (li, np.where(np.abs(p[0] - x + .4) < 1.2, gr, gr + 1)))
    r = reken(O, B.D, 60.); idn, X, Z = r['idn'], r['p'][0] * 12, r['p'][2] * 12; gnd = (idn == -2) & (yy > 50); sch = r['sch'] < .5
    # het spoorbed: grind met bielzen die onder de trein door schieten (kleurkring), en strepen gras en stenen die voorbijvegen
    bi = T((98, 78, 84), *[(62, 58, 80)] * 3); s.kring(bi, 4, 3); vg = T((48, 52, 78), (66, 78, 98), (92, 116, 118), (66, 78, 98)); s.kring(vg, 4, 3)
    bed = gnd & (Z > 356) & (Z < 444); b[bed] = (bi + (-np.floor(X / 7)).astype(int) % 4)[bed]; b[bed & ((Z < 366) | (Z > 434))] = gd
    rn = np.random.default_rng(5)
    for y in (57, 61, 66, 105, 107, 110):                                                # elke lijn een paar strepen van ongelijke lengte, elk in een eigen fase
        x = int(rn.integers(0, 30))
        while x < 250:
            n = int(rn.integers(18, 40)); f = int(rn.integers(0, 6)); XX = np.arange(x, x + n) % W; v = gnd[y, XX] & ~bed[y, XX]; b[y, XX[v]] = (vg + (-(np.arange(n) // 8) + f) % 4)[v]; x += n + int(rn.integers(14, 40))
    b[gnd & sch & ~np.isin(b, [vg + i for i in range(4)]) & ~bed] = gd + 1
    zet(b, r, B.D, k_, 4)
    def punt(sx, z, hoek, x, y, z_, m):                                                          # klinknagel op een plek van een wagon: donker met een licht puntje erboven
        cs, sn = np.cos(hoek), np.sin(hoek); w = np.array(P(sx, z)) + np.array([x * cs + z_ * sn, y, -x * sn + z_ * cs]) * Q; X_, Y_ = O.scherm(*w); X_, Y_ = int(np.floor(X_)), int(np.floor(Y_))
        if 0 < Y_ < H - 1 and b[Y_, X_ % W] in m: b[Y_, X_ % W] = b[Y_, X_ % W] + (2 if y > 19 else 1)
    for sx, z, lh, d, hk in ((178, 400, 65., 32., .035), (64, 297, 53., 25., .03)):
        X_ = [-lh, -lh * .62, -lh * .20, lh * .22, lh * .66, lh]
        for i, zn in enumerate((4, -6, 7, -3, 5)):
            for x in (X_[i] + 5, X_[i + 1] - 4):
                for z_ in (-d + 7, zn - 5, zn + 6, d - 5): punt(sx, z, hk, x, 20, z_, (ro + 1, ro + 2))
        for x in np.arange(-lh + 6, lh - 4, 11): punt(sx, z, hk, x, 16, -d, (ro + 2, ro + 3))
    # het landschap: verre bergen (traag), dode bomen en telegraafpalen op een heuvelrug (snel); de rook van de locomotief stroomt bovenlangs
    be = T((132, 94, 138), (84, 56, 106)); bo = T((44, 58, 80), (30, 34, 60)); ro_ = T((118, 150, 146), (82, 104, 122), (58, 62, 100)); hu = ro_
    pk = [(-6, 13.4), (14, 18), (31, 14.6), (52, 19), (70, 13), (88, 17.6), (104, 15), (124, 19.4), (143, 13.6), (160, 17.4), (178, 14.4), (200, 19.2), (219, 13), (236, 17.8), (250, 13.4), (270, 18)]; px_, py_ = np.array(pk).T; nok = np.interp(np.arange(W), px_, py_) + .5 * np.sin(np.arange(W) * .9) + .35 * np.sin(np.arange(W) * .37 * 2)
    voet = 22.4 + .8 * np.sin(xx * 2 * np.pi / 64) + .5 * np.sin(xx * 2 * np.pi / 25.6 + 1); m = (yy >= nok[None]) & (yy < voet - .6); b[m] = be
    for x, y in pk[1:-1]:                                                                         # de schaduwkant ligt rechts van elke top en waaiert naar beneden uit; een ribbe ervoor vangt nog licht
        if y < 16.5: q = m & (dx_(x) > .5 + (yy - y) * .18 + .7 * np.sin(yy * 1.3 + x)) & (dx_(x) < 1 + (yy - y) * 1.7); b[q] = be + 1; q = m & (np.abs(dx_(x) - 1 - (yy - y) * .95) < .5 + (yy - y) * .07) & (yy > y + 3); b[q] = be
    rug = 35.2 + 1.2 * np.sin(np.arange(W) * 2 * np.pi / 128 + 1) + .7 * np.sin(np.arange(W) * 2 * np.pi / 51.2)
    band = (yy >= 24) & (yy < 41); q = band & (yy >= rug[None]); b[q & (yy < 39)] = L; b[q & ~neer(q)] = hu
    def boom(x, h, seed, dik=2.2, z=1):
        r_ = np.random.default_rng(seed); y0 = rug[int(x) % W] + 1; al = np.zeros((H, W), bool)
        def tak(x, y, hk, l_, d, n):
            nonlocal al
            P_ = [(x, y)]
            for j in range(3): hk += r_.uniform(-.28, .28); x += np.sin(hk) * l_ / 3; y -= np.cos(hk) * l_ / 3; P_.append((x, y))
            for (a, c), (e_, f_) in zip(P_, P_[1:]):
                al |= lijn([(a, c), (e_, f_)])
                if d > 1.4: al |= lijn([(a + 1, c), (e_ + (d > 1.9), f_)])
            if n:
                for t in (-1, 1): tak(*P_[-1], hk + t * r_.uniform(.45, .85), l_ * r_.uniform(.62, .80), d * .62, n - 1)
                if n > 1: tak(*P_[2], hk + z * 1.15, l_ * .5, d * .5, 0)
        tak(x, y0, .06 * z, h * .52, dik, 2); al &= band & (yy < 39); b[al] = bo + 1; li = al & ~np.roll(al, 1, 1) & np.roll(al, -1, 1) & (yy > y0 - h * .55); b[li] = bo
    def paal(x, h=10.5): y0 = int(rug[x % W]) + 1; y1 = int(y0 - h); b[y1:y0, x % W] = bo; b[y1:y0, (x + 1) % W] = bo + 1; b[y1 + 2, (np.arange(x - 3, x + 5)) % W] = bo + 1; b[y1 + 1, (x - 3) % W] = b[y1 + 1, (x + 4) % W] = bo; return y1 + 1
    PX = (24, 88, 152, 216); PY = [paal(x) for x in PX]
    for i, x in enumerate(PX):
        for t in range(1, 57): Y = PY[i] + (PY[(i + 1) % 4] - PY[i]) * t / 57 + 3.4 * (1 - (t / 28.5 - 1) ** 2); X_ = (x + 4 + t) % W; b[int(round(Y)), X_] = bo if b[int(round(Y)), X_] == L else b[int(round(Y)), X_]
    for x, a, e in ((36, 7, 2.6), (43, 5, 3.4), (102, 8, 3), (136, 6, 3.6), (145, 8, 2.4), (170, 5, 2.6), (198, 7, 3.4), (228, 6, 2.6), (252, 8, 3.2)):      # struiken op de rug
        q = (ell(x, rug[x] + 1, a, e) < 1 + .10 * np.sin(xx * 1.9)) & band & (yy < rug[None] + 1); b[q] = bo + 1; b[q & (ell(x - 1, rug[x] + 1.6, a * .8, e * .9) < 1) & (dx_(x) < a * .2)] = bo
    for x, h, sd, z in ((52, 14, 3, 1), (112, 12, 8, -1), (127, 15, 11, 1), (184, 13.5, 14, -1), (240, 14.5, 21, 1), (4, 12, 6, 1)): boom(x, h, sd, 2.8, z)
    RK = [(0, 1.5, 22, 5.4), (30, -.5, 24, 6.6), (58, 2.4, 19, 4.6), (84, -.5, 25, 6.8), (113, 2.6, 18, 4.4), (140, -.6, 27, 7), (170, 2.2, 21, 5), (196, -.4, 23, 6.6), (224, 2., 22, 5.2)]
    b[:4][b[:4] == L] = ro_ + 2
    for x, y, a, e in RK:                                                                        # uitgerekte slierten: bol vooraan (links), uitlopend naar achteren
        for t, ox, oy, k in ((2, 0, 0, 1), (1, -1.6, -.4, .84), (0, -4.5, -1., .56)):
            u = np.clip((dx_(x) - ox) / (a * k), -1, 1); h_ = e * k * np.sqrt(np.clip(1 - u * u, 0, 1)) * np.where(u > 0, 1 - .45 * u, 1) + .5 * np.sin(xx * 2 * np.pi / 12.8 + x); q = (np.abs((dx_(x) - ox) / (a * k)) < 1) & (np.abs(yy - y - oy - .8 * np.clip(u, 0, 1)) < h_) & (yy < 11); b[q] = ro_ + t
    b[:11] = schoon(b.copy(), yy < 11, 6)[:11]
    s.banden = [(0, -12, 0), (12, -4, 0), (24, -25, 0), (40, 0, 0)]; s.kl = dict(k_=k_, ro=ro, st=st, gr=gr, gd=gd); return s


def spooktrein():
    s = _spooktrein(); leeg = s.img.copy(); D = [_spooktrein(-f * 2 * np.pi / 5 / 4).img for f in range(4)]
    gr = s.kl['gr']; F = [leeg]
    for f in (1, 2, 3):                                                                         # de vlam in de lantaarns: hoger, scheef, lager
        i = leeg.copy()
        for x0 in (112, 224):
            q = (leeg == gr) & (xx >= x0) & (xx < x0 + 16) & (yy < 56); ys, xs = np.nonzero(q); i[q] = gr + 1; h = (ys - ys.min()) / max(np.ptp(ys), 1); cx = xs.mean()
            v = {1: h > .15, 2: h > .40, 3: h > .62}[f]; sch_ = {1: .8, 2: -.6, 3: 0}[f]; X = np.round(xs + sch_ * (1 - h)).astype(int); g_ = np.isin(leeg[ys, X], (gr, gr + 1)) & v; i[ys[g_], X[g_]] = gr
        F.append(i)
    s.film((112, 40, 16, 16), F, 11, (0, 1, 2, 1, 0, 3, 2, 1)); s.film((224, 40, 16, 16), F, 11, (0, 2, 3, 2, 0, 1), fase=17)
    for v in ((56, 80, 40, 16), (112, 88, 48, 16), (208, 88, 40, 16)): s.film(v, D, 4)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 4. de industriele facility: een gebarsten reactorketel, een zuurbad en kapotte machines
def podium(b, p, c, st, k_, dik=6, sch=None):
    """ronde betonnen sokkel met een stalen rand: een echt bovenvlak, een zijkant met schuine waarschuwingsstrepen die om de ronding meelopen, licht links en donker rechts"""
    x, y, a, e = p; top = schijf(p) < 1; al = top.copy(); rij = np.zeros((H, W), int)
    for k in range(1, dik + 1): n = neer(top, k); rij = np.where(n & ~al, k, rij); al |= n
    q = (np.hypot(dx_(x + a * .05) / (a * 1.03), (yy - y - dik - 1.5) / (e * 1.02)) < 1) & ~al; b[q] = sch
    u = np.clip(dx_(x) / a, -1, 1); h = np.arcsin(u) * a / 7.5 + rij * .16; geel = (h % 1) < .5; l_ = (u > -.35).astype(int) + (u > .45); zij = al & ~top; b[zij] = np.where(geel, st[0] + np.minimum(l_, 2), k_)[zij]; q = zij & (rij == 1); b[q] = (c + 1 + l_)[q]
    f = schijf(p); b[top] = c + 1; b[top & (f > .93)] = c; r2 = (f < .86) & ~((np.hypot(dx_(x) / (a * .86), (yy - y - 1) / (e * .86))) < 1); b[r2] = c + 2; r2 = (f >= .86) & (f < .93) & (yy > y); b[r2] = c + 1
    # een luik van twee stalen helften: een naad, een hijsoog aan elke kant en bouten langs de rand
    q = (np.abs((yy - y) + dx_(x) * .10) < .5) & (f < .84); b[q] = c + 2; q = neer(q) & (f < .84); b[q] = c
    for h in np.linspace(0, 2 * np.pi, 13)[:-1] + .2:
        X_, Y_ = int(round(x + np.cos(h) * a * .895)), int(round(y + np.sin(h) * e * .895))
        if 0 < Y_ < H - 1: b[Y_, [X_ % W, (X_ + 1) % W]] = c + 3
    for m_ in (-.55, .55): X_ = x + m_ * a; Y_ = y + e * (.36 if m_ < 0 else -.40); q = (np.abs(ell(X_, Y_, 5, 2) - .85) < .20) & (yy < H); b[q] = c + 3; q = neer(q) & ~q & (ell(X_, Y_, 5.5, 3) < 1); b[q] = c
    o = BU(al) & (yy > y); b[o] = k_; return top, al


def _facility(t=0.):
    G = lambda y, c: (y, c, c, c); s = start('facility', [G(0, (84, 84, 80)), G(47, (112, 108, 96)), G(48, (150, 142, 124)), G(111, (120, 112, 104))], [(76, 70, 74)] * 3)
    b = s.img; O = Oog(4., 26., 210.); B = Bouw(O); T = lambda *k: s.k(*[list(k)] * 3)
    k_ = T((28, 24, 38)); be = T((206, 196, 166), (168, 158, 136), (128, 120, 112), (90, 84, 88), (58, 52, 64)); pe = T((146, 190, 170), (92, 142, 134), (60, 98, 104), (40, 64, 80)); ac = T((236, 250, 140), (180, 214, 66), (124, 168, 54), (74, 112, 54)); oo = T((255, 196, 84), (226, 128, 54), (152, 70, 50))
    f_ = (0., .35, 1., .35); mx = lambda a, c, q: tuple(int(i + (j - i) * q) for i, j in zip(a, c))
    ko = T(*[mx((186, 240, 240), (244, 255, 255), q) for q in f_]); km = T(*[mx((84, 176, 196), (150, 236, 240), q) for q in f_]); s.kring(ko, 4, 34); s.kring(km, 4, 34)
    BE = Mat(be, 5, [.72, .52, .34, .20]); PE = Mat(pe, 4, [.64, .42, .24]); OO = Mat(oo, 3, [.58, .34])
    P = lambda sx, z, y=0.: ((sx - 120) * z / O.f, y, z); Zm = O.f * O.eh / 22.; qm = Zm / O.f
    # achterwand: betonnen platen tussen zware kolommen, onderaan een geverfde rand
    def wand(p): u = np.abs((p[0] / qm + 1000 + 8) % 58 - 29); return np.minimum(Zm - p[2], np.maximum(np.maximum(5.5 * qm - (29 - u) * 0 - 0, 0) * 0 + (np.maximum((29 - u) - 5., 0) * qm), Zm - 5 * qm - p[2])) * .8
    def muur(p, n, li):
        x, y = p[0] / qm, p[1] / qm; kol = p[2] < Zm - 2 * qm; w_ = (x + 1000 + 8) % 58 - 29; naad = ~kol & (np.abs(y - 29) < .55); t = np.where(y > 41, 3, 2); t = np.where(naad, 4, np.where(~kol & (np.abs(y - 28) < .55), 1, t)); t = np.where(~kol & (np.abs(w_ + 23.2) < 1.3 + .0 * y) & ~naad, t + 1, t)     # de kolom werpt een smalle schaduw
        bout = ~kol & (np.abs(np.abs(w_) - 19.5) < .6) & (np.min([np.abs(y - v) for v in (17., 25.5, 32., 38.5)], 0) < .6); t = np.where(bout, 4, t); t = np.where(kol, 1 + (n[0] > .5) * 2 + ((w_ > 0) & (n[0] < .5) & (np.abs(w_) < 26.)) * 0 + (y > 41), t)
        w = np.where(~kol & (y < 13), pe + np.where(y < 2.5, 3, 1 + (np.abs(w_ + 23.2) < 1.3)), be + np.minimum(t, 4)); w = np.where(~kol & (np.abs(y - 13.4) < .7), be + 1, w); return li, w
    B.D.append(Ding(wand, (0, 6, Zm), 60, Mat(be, 5, tex=muur), groep=1, rand=False))
    # leidingen langs de wand, met flenzen
    def leiding(pts, r_, m, g, z, fl=()):
        W_ = [np.array([(x - 120) * z / O.f, O.eh - (y - O.yh) * z / O.f, z]) for x, y in pts]; q = z / O.f
        for i, (a, e) in enumerate(zip(W_, W_[1:])): B.D.append(Ding(lambda p, a=a, e=e: staaf3(p, a, e, r_ * q), (a + e) / 2, np.linalg.norm(a - e) / 2 + r_ * q, m, groep=g))
        for i, u in fl:
            a, e = W_[i], W_[i + 1]; c = a + (e - a) * u; d = (e - a) / np.linalg.norm(e - a); B.D.append(Ding(lambda p, c=c, d=d: staaf3(p, c - d * 1.1 * q, c + d * 1.1 * q, r_ * q * .9) - r_ * q * .55, c, r_ * q * 3, m, groep=g + 100))
    leiding([(-20, 7), (112, 7)], 3.2, OO, 5, Zm - 1.6, ((0, .42), (0, .80))); leiding([(142, 10), (270, 10)], 3.4, PE, 6, Zm - 1.7, ((0, .20), (0, .62)))
    # de reactorketel
    c, q = B.plek(127, 53); R, HK = 17.5, 45.
    def ketel(p): r_ = np.hypot(p[0], p[2]); y = p[1]; return np.maximum(np.minimum(np.maximum(r_ - R, np.maximum(-y, y - HK + 9)), np.sqrt(p[0] ** 2 + ((y - HK + 9) * 1.75) ** 2 + p[2] ** 2) - R), -(np.hypot(p[0] + 1, y - 23) - 8.6) * 1. - 100 * (p[2] > 0)) * .6
    def huid(p, n, li, v):
        x, y, z = p; h = np.arctan2(x, -z) * R; v = np.where((np.hypot(x + 1, y - 23) < 9.2) & (np.hypot(x, z) < R - .8), km + 1, v); naad = (np.abs(np.abs(h - 1) - 17) < .6) & (y < HK - 9); t = np.zeros(len(li), int)
        for g in (.64, .42, .24): t += li < g
        t = np.where(naad, 3, t); w = np.where(v < 0, pe + np.minimum(t, 3), v)
        for pts in (((7, 31), (12, 29.5), (13.5, 26), (19, 27)), ((9, 18), (13, 19.5), (14.5, 14.5), (19, 13), (20.5, 7)), ((-10, 16), (-14, 17.5), (-15.5, 12), (-20, 10))):      # barsten waar het licht doorheen komt
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]): vx, vy = x1 - x0, y1 - y0; u = np.clip(((h - x0) * vx + (y - y0) * vy) / (vx * vx + vy * vy), 0, 1); d = np.hypot(h - x0 - u * vx, y - y0 - u * vy); w = np.where((d < 1.9) & (w < km) & (w != ko), pe + 3, w); w = np.where(d < .95, ko, w)
        return li, w
    B.erbij(c, q, ketel, 60, PE, 10, tex=huid)
    for y in (5., 35.): B.erbij(c, q, lambda p, y=y: np.maximum(np.hypot(p[0], p[2]) - R - 2.2, np.abs(p[1] - y) - 1.9), 40, OO, 11)
    B.erbij(c, q, lambda p: np.maximum(np.maximum(np.abs(np.hypot(p[0] + 1, p[1] - 23) - 10.2) - 1.9, np.abs(np.hypot(p[0], p[2]) - R) - 1.8), p[2]) * .8, 40, BE, 12)
    B.erbij(c, q, lambda p: np.maximum(np.hypot(p[0], p[2]) - 5, np.abs(p[1] - 52) - 12), 40, PE, 13); B.erbij(c, q, lambda p: np.maximum(np.hypot(p[0], p[2]) - 7, np.abs(p[1] - 46.5) - 1.6), 40, OO, 14)
    # rechts: een opengebarsten machinekast
    c2, q2 = B.plek(226, 55)
    def kast(p): return np.maximum(doos3(p, (0, 19, 0), (15, 19, 9), .8), -doos3(p, (-1, 20, -9), (10.5, 10, 5), .4))
    def kastv(p, n, li, v): x, y, z = p; bin_ = (np.abs(x + 1) < 10.8) & (np.abs(y - 20) < 10.3) & (z > -8.4) & (n[1] < .99) & (z < -3); v = np.where(bin_ & (n[2] < -.5), be + 4, v); v = np.where((n[2] < -.6) & (y < 8) & (y > 2) & (np.abs(x) < 11) & (np.floor(y) % 3 == 0), pe + 3, v); return li, v
    B.erbij(c2, q2, kast, 50, PE, 20, .30, tex=kastv); B.erbij(c2, q2, lambda p: doos3(p, (15, 24, -13), (7, 9.5, 1.), .4), 50, OO, 21, .75, tex=lambda p, n, li, v: (li, np.where((n[2] < -.6) & (np.maximum(np.abs(p[0] - 15) / 7, np.abs(p[1] - 24) / 9.5) > .80), oo, np.where(n[2] < -.6, np.where((p[1] + 1) % 4.2 < 2.4, oo + 1, oo + 2), v))))
    # het zuurbad: een betonnen bak met dikke randen
    A, E = O.grond(-14, 60), O.grond(-14, 92); z1, z0 = A[2], E[2]; q3 = z0 / O.f; xl, xr = (-125 - 120) * q3, (100 - 120) * q3; hh = 8 * q3; w_ = .55; mid = ((xl + xr) / 2, hh / 2, (z0 + z1) / 2); hf = ((xr - xl) / 2, hh / 2, (z1 - z0) / 2)
    bak = lambda p: np.maximum(doos3(p, mid, hf, .05), -doos3(p, (mid[0], hh, mid[2]), (hf[0] - w_, hh * .8, hf[2] - w_), .02))
    def bakv(p, n, li):
        v = np.full(len(li), -1); x, z = p[0] / q3, p[2] / q3; boven = (n[1] > .6) & (p[1] > hh * .9); rnd = np.minimum(np.abs(p[0] - xl), np.abs(p[0] - xr)); v = np.where(boven, be + (li < .4) * 2, v); v = np.where((n[2] < -.6) & (p[1] < hh * .97), be + 2 + (p[1] < hh * .22), v); v = np.where((n[0] > .6), be + 3, v)
        return li, v
    B.D.append(Ding(bak, mid, 14, Mat(be, 5, [.72, .52, .34, .20], tex=bakv), groep=30))
    def zuur(p, n, li):
        x, z = (p[0] - xl) / (xr - xl), (p[2] - z0) / (z1 - z0); d = np.minimum((x - .045) * 9, (.955 - x) * 9) + .12 * np.sin(x * 40); v = np.where((z > .90 + .012 * np.sin(x * 31)), ac + 3, np.where(z > .80 + .015 * np.sin(x * 23 + 1), ac + 2, ac + 1)); return li, np.where((x < .075 + .006 * np.sin(z * 9)) & (z < .92), ac + 2, v)
    B.D.append(Ding(lambda p: doos3(p, (mid[0], hh * .32, mid[2]), (hf[0] - w_ * .9, hh * .32, hf[2] - w_ * .9), .01), mid, 14, Mat(ac, 4, tex=zuur), groep=30, rand=False))
    # links: een leiding die is afgebroken; het zuur stroomt eruit in het bad
    zp = 23.; leiding([(13, -14), (13, 33)], 4.6, OO, 31, zp, ((0, .72),)); wp = [(x - 120) * zp / O.f for x in (13,)][0]; yb = O.eh - (36 - O.yh) * zp / O.f; qp = zp / O.f
    B.D.append(Ding(lambda p: np.maximum(np.maximum(np.hypot(p[0] - wp, p[2] - zp) - 6 * qp, np.abs(p[1] - yb - 2.6 * qp) - 2.6 * qp + .35 * qp * np.sin(np.arctan2(p[0] - wp, p[2] - zp) * 5)), -(np.hypot(p[0] - wp, p[2] - zp) - 4 * qp)) * .7, (wp, yb, zp), 9 * qp, OO, groep=32))
    # een kapot tandwiel, half weggezakt in het zuur
    c5, q5 = B.plek(82, 70); kn, sk = np.cos(.22), np.sin(.22)
    def tand(p):
        u, w, v = p[0], p[1] * kn - p[2] * sk, p[1] * sk + p[2] * kn; r_ = np.hypot(u, w); h = np.arctan2(w, u); t_ = np.clip(np.cos(h * 9 + .6) * 3, -1, 1); return np.maximum(np.maximum(r_ - 13. - 1.9 * t_, np.abs(v) - 2.8), 4.2 - r_) * .6
    def tandv(p, n, li, v): r_ = np.hypot(p[0], p[1] * kn - p[2] * sk); u, w = p[0], p[1] * kn - p[2] * sk; vo = (p[1] * sk + p[2] * kn) < -2.3; t = np.where(-u * .6 + w * .5 > 3.6, pe, np.where(-u * .6 + w * .5 > -3.5, pe + 1, pe + 2)); t = np.where(np.abs(r_ - 9.6) < .75, np.where(-u + w > 0, pe + 3, pe), t); t = np.where(r_ < 5.6, oo + (u - w > 0), t); return li, np.where(vo, t, v)
    B.erbij(c5, q5, tand, 20, PE, 36, .30, hoog=4., tex=tandv)
    # een omgevallen vat naast het bad
    c3, q4 = B.plek(109, 93)
    def vat(p): return np.maximum(np.maximum(np.hypot(p[1] - 7, p[2]) - 7, np.abs(p[0]) - 10), -np.maximum(np.hypot(p[1] - 7, p[2]) - 5.6, 8.6 - p[0])) * .8
    def vatv(p, n, li, v):
        kop = n[0] > .7; r_ = np.hypot(p[1] - 7, p[2]); hg = p[1] - 7 - p[2] * .5; t = np.where(hg > 3.4, 0, np.where(hg > -2.5, 1, 2)); t = np.where(~kop & (np.abs(np.abs(p[0]) - 3.4) < .7), np.maximum(t - 1, 0), t); t = np.where(~kop & (np.abs(np.abs(p[0]) - 2.0) < .7), np.minimum(t + 1, 2), t); v = oo + t; v = np.where(kop, np.where(r_ > 5.5, oo, np.where(p[1] < 5.4, ac + 1, k_)), v); return li, v
    B.erbij(c3, q4, vat, 24, OO, 35, .62, tex=vatv)
    r = reken(O, B.D, 60.); m = (r['idn'] == -2) & (r['sch'] < .5); b[m] = be + 3; 
    # vloer: betonnen platen met voegen naar het verdwijnpunt, een paar barsten en een plas gelekt zuur
    gx, gz = r['p'][0], r['p'][2]; vl = r['idn'] == -2; v_ = np.zeros((H, W), bool); vy = O.yh
    for X_ in (-118, -40, 44, 120, 196, 268, 340): v_ |= lijn([(120 + (X_ - 120) * (y - vy) / (111 - vy), y) for y in (57, 111)])
    for y in (57, 71, 96): v_ |= lijn([(0, y), (255, y)]) & (np.sin(xx * .045 + y) + .5 * np.sin(xx * .11 + y * 2) > -.75)
    v_ &= vl; b[v_] = np.where(m, be + 4, be + 3)[v_]; q = vl & neer(v_) & ~v_ & ~m & (yy > 72) & (np.sin(xx * .16 + yy) > -.2); b[q] = be + 1
    for pts in (((205, 97), (199, 95), (196, 92)), ((150, 104), (158, 106), (163, 104))): l_ = lijn(pts) & vl; b[l_] = be + 3; q = neer(l_) & vl & ~l_; b[q] = be + 1
    pl = ell(125, 97, 13, 3.4) * (1 + .12 * np.sin(np.arctan2(yy - 97, dx_(125)) * 4 + 1)); q = (pl < 1) & vl; b[q] = ac + 1; b[q & (pl > .80)] = ac + 2; b[q & (pl < .5) & (yy < 97) & (dx_(125) < -1)] = ac
    zet(b, r, B.D, k_, 6)
    # bouten op de hoeken van de wandplaten, en een barst waar het beton is afgesprongen
    for x in (48, 87, 108, 146, 167, 205):
        for y in (22, 32):
            if (b[y:y + 2, x:x + 2] == be + 2).all(): b[y, x:x + 2] = be + 1; b[y + 1, x:x + 2] = be + 4
    l_ = lijn([(202, 14), (199, 19), (201, 22), (196, 26), (197, 29)]) | lijn([(201, 22), (205, 25)]); q = l_ & (b == be + 2); b[q] = be + 4; q = np.roll(l_, 1, 1) & (b == be + 2) & ~l_; b[q] = be + 1
    # het zuur: dikke druipers over de rand, en trage golflijntjes
    for x, w, n in ((26, 7, 6), (32, 5, 3), (84, 8, 5), (91, 5, 2), (6, 5, 3)):
        for j in range(-(w // 2), w - w // 2):
            u = abs((j + .5) / w * 2); l_ = int(round(n * np.sqrt(max(0, 1 - u ** 4)))) + 4; X_ = (x + j) % W
            for y in range(80, 80 + l_): b[y, X_] = ac + (2 if j == w - w // 2 - 1 or y == 79 + l_ else 0 if j == -(w // 2) + 1 and 82 < y < 79 + l_ - 1 else 1)
    zv = np.isin(b, (ac + 1,)) & (yy > 59) & (yy < 80); gl = T((226, 244, 122), (192, 224, 78)); s.kring(gl, 2, 34); glinsters(s, b, zv, gl, ((42, 66, 7), (70, 63, 7), (60, 72, 8), (30, 76, 8), (88, 75, 6), (84, 67, 6)))
    met = BU(np.isin(b, (pe, pe + 1, pe + 2, pe + 3, oo, oo + 1, k_)) & (yy > 60) & (yy < 70) & (xx > 60) & (xx < 102)) & np.isin(b, (ac + 1, gl, gl + 1)) & (yy > 62); b[met] = ac + 2; q = neer(met) & np.isin(b, (ac + 1, gl, gl + 1)) & (xx % 11 > 3); b[q] = ac      # het zuur sluit om het tandwiel
    # in het patrijsglas: gloeiende staven in blauw koelwater
    gm = (b == km + 1) & (yy > 15) & (yy < 45); ys, xs = np.nonzero(gm); X0, Y0, RG = xs.mean(), ys.mean(), (np.ptp(xs) + 1) / 2; b[gm] = km; di = ell(X0, Y0, RG, RG); b[gm & (di > .80)] = pe + 2; b[gm & (di > .80) & ((xx - X0) + (yy - Y0) > 0)] = km
    for j, y in ((-4, 1), (0, 0), (4, 1)): q = gm & (np.abs(xx - round(X0) - j) < 1.6) & (yy > Y0 - 5 + y) & (yy < Y0 + 6 - y); b[q] = ko; b[q & (xx == round(X0) + j + 1)] = ko + 1
    q = gm & lijn([(X0 - 5, Y0 - 4), (X0 - 2, Y0 - 6)]); b[q] = be
    # in de kast: losse bedrading en twee meters
    kb = (b == be + 4) & (xx > 200) & (yy < 54) & (yy > 14)
    for pts, c in ((((214, 20), (215, 29), (219, 34), (218, 40)), oo), (((219, 20), (218, 27), (222, 32), (221, 37)), pe), (((224, 20), (223, 30), (226, 35)), oo)):
        l_ = lijn(boog(pts, 6)); q = l_ & kb; b[q] = c; q = np.roll(l_, 1, 1) & kb & ~l_; b[q] = c + 2 - (c == pe)
    s.kl = dict(k_=k_, be=be, pe=pe, ac=ac, oo=oo, ko=ko, km=km, gl=gl)
    for p_ in (FOE, ME): podium(b, p_, be, (oo,), k_, 6, be + 3)
    return s


def facility():
    s = _facility(); K = s.kl; b = s.img; leeg = b.copy(); ac, k_, oo, be, gl = K['ac'], K['k_'], K['oo'], K['be'], K['gl']; zuur = np.isin(leeg, (ac, ac + 1, ac + 2, gl, gl + 1)) & (yy > 56) & (yy < 80)
    def straal(i, f):                                                                            # het zuur stroomt uit de afgebroken leiding: strengen die zakken, en een kolkje waar het neerkomt
        for x, t in ((10, 2), (11, 1), (12, 1), (13, 0), (14, 1), (15, 2)):
            for y in range(37, 65):
                u = (y - f * 3 + (0, 5, 9, 2, 7, 3)[x - 10]) % 12; w = 1 if y > 40 or x in (11, 12, 13, 14) else 0
                if w: i[y, x] = ac + (min(t + 1, 2) if u < 4 else t)
        i[64, 9:17] = ac; d = ell(13, 65, 5.4 + f * 1.1, 1.9 + f * .35); rg = (np.abs(d - .9) < .16) & zuur; i[rg] = ac if f < 3 else ac + 2; i[65, 11:16] = ac; return i
    F = [straal(leeg.copy(), f) for f in range(4)]; b[:] = F[0]; basis = b.copy()
    s.film((0, 32, 24, 40), F, 6)
    def bel(x, y):                                                                               # een zuurbel zwelt op, wordt een glanzende koepel en knapt
        o = [basis]
        for r_ in (1.6, 2.8, 4.2, 4.6):
            i = basis.copy(); d = np.hypot(xx - x, (yy - y) * 1.05); m = (d < r_) & (yy <= y + 1); i[m] = ac + 1; i[m & (np.hypot(xx - x + r_ * .25, yy - y + r_ * .3) > r_ * .82)] = ac + 2; i[m & ~neer(m) & (xx <= x)] = ac; q = m & (np.hypot(xx - x + r_ * .4, yy - y + r_ * .5) < max(.8, r_ * .28)); i[q] = ac; i[y + 2, x - int(r_):x + int(r_) + 1] = ac + 2; o.append(i)
        for a_ in (5.4, 7.):
            i = basis.copy(); d = ell(x, y + 1, a_, a_ * .34); rg = (np.abs(d - .88) < .14) & zuur; i[rg] = ac if a_ < 6 else ac + 2; o.append(i)
        return o
    s.film((32, 56, 24, 16), bel(43, 66), 9, wacht=70); s.film((48, 72, 24, 8), bel(59, 77), 9, wacht=120, fase=60)
    o = [basis]                                                                                  # af en toe een vonk uit de losse bedrading
    for f in range(5):
        i = basis.copy(); x, y = 221, 37
        if f < 2: n = (2, 3)[f]; i[y - n:y + n + 1, x] = oo; i[y, x - n:x + n + 1] = oo; i[y - 1:y + 2, x - 1:x + 2] = ac if f else oo; i[y, x] = be
        for vx, vy in ((-1.6, -1.2), (1.5, -1.6), (-.7, 1.), (2., .4)):
            if f: X_, Y_ = int(round(x + vx * f * 1.5)), int(round(y + vy * f * 1.5 + .45 * f * f)); i[min(Y_, 50), X_] = oo if f < 4 else oo + 1
        o.append(i)
    s.film((208, 24, 24, 32), o, 5, wacht=190)
    s.paletten = PALET.get(s.naam); return s


SCENES = [zoutgrot, donderwolken, spooktrein, facility]

NAMEN = dict(zoutgrot='Salt Cave', donderwolken='Cloud Concourse, donderwolken', spooktrein='De rijdende spooktrein', facility='De industriele facility')
VECHTERS = dict(zoutgrot=(('gyarados', 'umbreon'), ('togepi', 'snorlax')), donderwolken=(('charizard', 'lapras'), ('pikachu', 'eevee')), spooktrein=(('gyarados', 'snorlax'), ('togepi', 'umbreon')), facility=(('charizard', 'umbreon'), ('pikachu', 'lapras')))      # groot tegen klein, klein tegen groot


def vel():
    """3x: dag, avond, nacht; daaronder dag in het gevechtsscherm met een grote en met een kleine tegenstander, en nacht in het gevechtsscherm"""
    from PIL import Image, ImageDraw, ImageFont
    from finale_poison import gevecht
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); v = Image.new('RGB', (3 * 728 + 8, len(SCENES) * 716 + 6), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, f in enumerate(SCENES):
        n = f.__name__; b = [Image.open(f'{HIER}/beeld/{n}_{t}.png').convert('RGB') for t in ('dag', 'avond', 'nacht')]; (a, p), (c, q) = VECHTERS[n]; d.text((8, i * 716 + 5), f'{NAMEN[n]} ({n}): dag, avond, nacht; daaronder het gevechtsscherm', (240, 240, 240), ft)
        for k, im in enumerate(b + [gevecht(b[0], a, p), gevecht(b[0], c, q), gevecht(b[2], a, p)]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, i * 716 + 30 + k // 3 * 342))
    v.save(f'{HIER}/vel_g3_plan.png')


if __name__ == '__main__':
    import bouw
    sys.argv = ['bouw.py', 'g3_plan', *sys.argv[1:]]; bouw.main(); vel()
