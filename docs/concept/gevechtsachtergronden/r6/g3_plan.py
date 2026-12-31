"""Ronde 6, reeks 3, groep 'op de planning': Salt Cave (zoutgrot), de donderwolken van Cloud Concourse (donderwolken), de rijdende spooktrein (spooktrein) en de industriele
facility (facility). Alles wat vast staat is driedimensionaal gebouwd en per pixel doorgerekend (gereedschap uit g3_oud.py en gym.py); beweging is film, kring of band.
Gebruik: python3 g3_plan.py [scene ...] (bouwt en maakt vel_g3_plan.png)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import schijf, heel, grens, onder, voronoi, L, W, H, HOR, FOE, ME, xx, yy
from mamallpa_intro import noise
from droog import boog, vlak, lijn, dx_
from droom import ell, plaat, tint
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, veel, smin, schoon
from g3_oud import start, Oog, reken, zet, richels

PALET = {}
PALET['spooktrein'] = [[1, 3, 4, 5, 6, 7, 8, 9, 10, 16, 17, 18, 19, 22], [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15], [1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 16, 17, 18, 19], [12, 13, 15, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]]
PALET['facility'] = [[1, 2, 3, 4, 5, 6, 8, 14, 15, 16, 17, 18, 31, 32], [1, 2, 3, 4, 5, 6, 9, 11, 12, 13, 15, 21, 22, 25], [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 18, 19], [1, 2, 7, 8, 9, 10, 11, 14, 15, 16, 17, 21, 29, 30]]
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


# ================================================================ 2. de donderwolken van Cloud Concourse: links een opening naar lichte lucht, rechts een wand van wolken die in het donkere plafond opgaat
def bollen(b, lijst, c, g, voet=None, seed=0, gloed=(), glob=None, sterk=.36, plek=None, klein=12, schuin=.46):
    """wolk uit bollen (x, y, breed, hoog). Het licht is van de hele wolk (glob; anders kruin licht, voet donker) en elke bol legt daar een gebogen lichtkant linksboven en een schaduwkant rechtsonder overheen.
    gloed = lijst van (x, y, straal, tinten van fel naar zwak, grilligheid): licht binnenin, dat de ronding van de bollen volgt en naar buiten toe dooft"""
    y1 = min(q[1] - q[3] for q in lijst); y2 = voet or max(q[1] + q[3] for q in lijst); al = np.zeros((H, W), bool); loc = np.zeros((H, W)); glob = np.clip((y2 - yy) / (y2 - y1), 0, 1) if glob is None else glob
    for X, Y, a, e in lijst:
        dx, dy = dx_(X) / a, (yy - Y) / e; h = np.arctan2(dy, dx); d = np.hypot(dx, dy) / (1 + .04 * np.sin(h * 5 + X) + .025 * np.sin(h * 9 + Y)); m = d < 1; loc = np.where(m, -schuin * dx - .70 * dy + (.80 - schuin) * np.sqrt(np.clip(1 - d * d, 0, 1)) - .5 * (.46 - schuin), loc); al |= m
    if voet: al &= yy <= voet - 1.2 - 1.5 * np.sin(xx * 2 * np.pi / 32 + seed) - .8 * np.sin(xx * 2 * np.pi / 12.8 + seed * 2)
    if plek is not None: al &= plek
    tint(b, al, sterk * loc + .21 + .52 * glob, c, g, klein)
    for gx, gy, r_, t, gr_ in gloed:
        q = 1 - np.hypot(dx_(gx) * .92 + .25 * (yy - gy), (yy - gy) * 1.2) / r_ - .34 * loc + gr_ * (noise((H, W), 9 if gr_ > 1 else 10, int(gx)) - .5) + gr_ * .4 * (noise((H, W), 5, int(gx) + 1) - .5); T_ = np.zeros((H, W), int) + len(t)
        for i, v in enumerate(np.linspace(.74, .22, len(t))): T_ = np.where((T_ == len(t)) & (q > v), i, T_)
        m = al & (T_ < len(t)); keus = schoon(np.where(m, np.array(list(t) + [0])[T_], b), al, 9); b[al] = keus[al]
    return al


def tros(x, voet, br, ho, seed):
    """een grote tros: een paar brede bollen onderin en ongelijke koppen erbovenop"""
    r = np.random.default_rng(seed); o = []
    for y, w, q, n in ((.95, .58, .42, 2), (.62, .40, .38, 2), (.34, .16, .34, 1)):
        for u in (np.linspace(-1, 1, n) if n > 1 else np.zeros(1)) + r.uniform(-.24, .24, n): a = q * br * r.uniform(.80, 1.25); o.append((x + u * w * br, voet - ho * (1 - y) + r.uniform(-.06, .06) * ho, a, min(a * .86, ho * .66)))
    return sorted(o, key=lambda q: q[1])


def stapelwolk(b, x, voet, br, ho, c, seed, g=(.78, .57, .40, .23), om=False, nv=None, plek=None):
    """de stapelwolk van kunturay (g3_legende.py): grote bollen onderin, kleinere koppen erbovenop; het licht hoort bij de hele wolk en elke bol draagt daar zijn eigen ronding aan bij.
    Extra: om = ondersteboven (voor het plafond), nv = lijst waarin per pixel de richting van het oppervlak komt (voor het licht binnenin), plek = waar hij mag staan"""
    r = np.random.default_rng(seed); bol = []; Y_ = 2 * voet - yy if om else yy
    for laag, (y, w, q, n) in enumerate(((.98, .55, .30, 3), (.70, .52, .27, 4), (.42, .36, .25, 3), (.22, .16, .20, 2))):
        for u in np.linspace(-1, 1, n) + r.uniform(-.14, .14, n): a = q * br * r.uniform(.82, 1.22); bol.append((x + u * w * br + (r.uniform(-.1, .1) + laag * .03) * br, voet - ho * (1 - y) * (1 - .16 * abs(u)) + r.uniform(-.05, .05) * ho, a, min(a * .86, ho * .5)))
    al = np.zeros((H, W), bool); li = np.zeros((H, W)); nx = np.zeros((H, W)); ny = np.zeros((H, W))
    for X, Y, a, e in sorted(bol, key=lambda q: q[1]):
        dx, dy = dx_(X) / a, (Y_ - Y) / e; d = np.hypot(dx, dy) / (1 + .03 * np.sin(np.arctan2(dy, dx) * 5 + X)); m = d < 1
        rond = -.42 * dx - .72 * dy + .30 * np.sqrt(np.clip(1 - d * d, 0, 1)); hoog = np.clip((voet - Y_) / ho, 0, 1); li = np.where(m, .34 * rond + .20 + .52 * hoog, li); al |= m; nx = np.where(m, dx, nx); ny = np.where(m, dy, ny)
    al &= Y_ <= voet - 1.2 - 1.6 * np.sin(xx * .31 + seed) - .8 * np.sin(xx * .73 + seed * 2)
    if plek is not None: al &= plek
    tint(b, al, li, c, g, 9)
    if nv is not None: nv[0][al] = nx[al]; nv[1][al] = ny[al]
    return al


PLAF = ((8, -6, 24, 17, 1), (40, -8, 20, 20, 2), (68, -5, 24, 14, 13), (100, -8, 22, 21, 4), (130, -5, 22, 16, 5), (160, -8, 24, 22, 8), (190, -5, 26, 19, 6), (222, -7, 24, 20, 9), (250, -6, 22, 16, 7))


def _donderwolken():
    s = start('donderwolken', [(0, (62, 60, 106), (90, 50, 98), (34, 36, 84)), (12, (70, 70, 114), (102, 54, 98), (34, 38, 88)), (22, (92, 98, 140), (148, 70, 98), (40, 48, 104)), (34, (150, 162, 184), (220, 120, 96), (62, 82, 144)), (46, (212, 214, 206), (255, 190, 118), (98, 124, 182)), (56, (170, 172, 184), (218, 124, 106), (66, 82, 144)), (74, (92, 94, 134), (120, 62, 96), (32, 36, 86)), (111, (56, 54, 94), (66, 38, 78), (16, 16, 50))],
                           [(44, 42, 78), (54, 30, 68), (10, 10, 36)])
    b = s.img
    wo = s.k([(206, 212, 230), (160, 166, 200), (120, 124, 168), (88, 90, 136), (62, 60, 106), (40, 38, 76)], [(255, 206, 166), (232, 150, 138), (184, 104, 128), (132, 72, 114), (90, 50, 98), (56, 34, 76)], [(136, 150, 206), (98, 110, 172), (70, 80, 142), (50, 56, 112), (34, 36, 84), (20, 20, 56)])
    ve = s.k([(188, 192, 198), (160, 166, 182), (132, 138, 162)], [(255, 178, 124), (232, 136, 108), (188, 98, 102)], [(90, 108, 168), (72, 86, 148), (54, 64, 124)])
    # koud licht binnenin: drie kringen die in rust precies de drie lichtste tinten van de wand zijn. Elke plek begint op een ander punt in de kring, zodat ze om de beurt aanzwellen
    def adem(uit, aan):
        f = (1., .60, .20, 0., .20, .60); r = lambda t: [tuple(int(a + (e - a) * q) for a, e in zip(uit[t], aan[t])) for q in f]; n = s.k(r(0), r(1), r(2)); s.kring(n, 6, 30); return n
    g0 = adem([(206, 212, 230), (255, 206, 166), (136, 150, 206)], [(214, 234, 252), (236, 226, 250), (186, 216, 250)]); g1 = adem([(160, 166, 200), (232, 150, 138), (98, 110, 172)], [(158, 186, 236), (200, 166, 214), (112, 148, 226)]); g2 = adem([(120, 124, 168), (184, 104, 128), (70, 80, 142)], [(128, 126, 196), (162, 104, 164), (80, 86, 172)])
    GL = lambda f: (g0 + f, g1 + f, g2 + f); D6 = [wo + i for i in range(6)]
    # verre buien in de opening, met regen die schuin wegzakt en oplost
    rg = s.k([(178, 182, 190), (166, 171, 184), (154, 160, 178)], [(238, 150, 112), (224, 136, 108), (210, 122, 106)], [(82, 100, 160), (74, 90, 150), (66, 80, 141)]); s.kring(rg, 3, 9)
    u = dx_(20) + (yy - 40) * .42; m = (np.abs(u) < 44) & (np.sin(u * .19 + 2) + .6 * np.sin(u * .43) > -1.12) & (yy >= 40) & (yy < 59 - 7 * np.abs(np.sin(u * .13 + 1)) - 4 * np.abs(np.sin(u * .47))); b[m] = (rg + (np.floor(u / 2.3 + .7 * np.sin(u * .5)).astype(int)) % 3)[m]
    bollen(b, [(2, 38, 20, 5.5), (56, 41, 16, 4), (14, 35, 14, 5), (34, 39, 20, 5), (74, 43, 14, 2.6), (-14, 41, 16, 5), (46, 37.5, 10, 3.6)], ve, (.60, .40), 45, 3)
    # de wolkenwand: gestapelde bloemkool uit de stapelwolk van kunturay; achteraan en bovenin licht en wazig, vooraan dieper van kleur. De voet van elke tros lost op in de tint van de tros eronder
    nv = [np.zeros((H, W)), np.zeros((H, W))]; wand = np.zeros((H, W), bool); vak = (xx > 60) & (xx < 254)
    for tin, rij in (((1, 1, 2, 2, 2), ((240, 30, 30, 30), (204, 27, 27, 24), (176, 31, 20, 20))),
                     ((0, 1, 2, 2, 3), ((156, 42, 22, 21), (222, 42, 25, 20), (190, 45, 27, 22), (246, 47, 18, 16))),
                     ((0, 1, 2, 3, 3), ((128, 53, 21, 17), (170, 56, 25, 19), (232, 57, 26, 17), (206, 59, 20, 13), (146, 60, 18, 12), (106, 60, 15, 9)))):
        for x, y, w, h in rij:
            c = [wo + t for t in tin]; m = (np.abs(dx_(x)) < w * .72) & (yy > y - h * .3) & (yy < 64) & vak; b[m] = c[-1]; wand |= m; wand |= stapelwolk(b, x, y, w, h, c, int(x * 3 + y), nv=nv, plek=vak)
    # licht binnenin: het kleurt de randen van de trossen die naar de lichtplek toe staan
    for gx, gy, r_, t in ((150, 43, 24, GL(0)), (196, 25, 23, GL(2)), (234, 44, 24, GL(5))):
        X, Y = dx_(gx), yy - gy; D = np.hypot(X, Y * 1.2); q = 1 - D / r_ + .5 * (noise((H, W), 9, gx) - .5) - .24 * (nv[0] * X + nv[1] * Y) / np.maximum(D, 4)
        for j, lim in enumerate((.10, .22, .42)): m = wand & (b == wo + j) & (q > lim); b[m & heel(m, 6)] = t[j]
    # het plafond in twee dieptes: achteraan een wazige laag met een rafelige rand, vooraan donkere trossen (dezelfde wolk, ondersteboven) met flarden eronder
    ruw = noise((H, W), 30, 5)[0] * 8 + noise((H, W), 11, 6)[0] * 8 + noise((H, W), 5, 7)[0] * 5; d = (7 + ruw)[None] - yy + 8 * (noise((H, W), 6, 11) - .5)
    m = (d > 0) & heel(d > 0, 40); b[m] = np.where(d + 17 * (noise((H, W), 13, 9) - .5) > 1.6, wo + 3, wo + 2)[m]
    for x, y, lg_, sch in ((22, 21, 13, .10), (47, 19, 8, -.12), (70, 17, 11, .14), (104, 20, 14, .08), (131, 18, 9, -.10), (152, 21, 7, .16)):      # losse flarden die onder de laag hangen
        X = dx_(x); k = (np.abs(X) < lg_) & (np.abs(yy - y - sch * X - .9 * np.sin(X * .5 + x)) < 1.7 * (1 - (X / lg_) ** 2) * (.7 + .4 * np.sin(X * .9 + x))) & (b == L); b[k] = wo + 3
    for x, v, w, h, sd in PLAF: stapelwolk(b, x, v, w, h, [wo + 3, wo + 4, wo + 4, wo + 5, wo + 5], sd, (.76, .64, .54, .24), om=True)
    pm = np.isin(b, D6) & (yy < 24); b[pm] = schoon(b.copy(), pm, 7)[pm]
    # de wolkenzee: weinig, grote trossen met rustige vlakken; van ver en klein naar dichtbij en groot
    for y, dn, rij in ((62, 1, ((0, 54, 12), (62, 44, 10), (98, 50, 11), (238, 40, 12))), (78, 1, ((26, 74, 19), (-14, 52, 15), (92, 66, 17), (216, 60, 14))), (97, 2, ((-4, 78, 24), (74, 84, 26), (150, 74, 20), (228, 80, 25))), (118, 2, ((20, 80, 26), (118, 88, 30), (196, 84, 27), (262, 70, 30)))):
        for i in sorted(range(len(rij)), key=lambda q: (q * 3) % 4): x, w, h = rij[i]; bollen(b, tros(x, y, w * .56, h, int(y * 7 + x + 60)), [wo + min(5, j + dn) for j in range(5)], (.72, .52, .36, .22), y, x, klein=22, schuin=.16)
    # de strijdplekken: dichte wolk met een zacht bovenvlak; de voorrand bestaat uit koppen van ongelijke maat met een lichte kruin en een zware onderkant
    for (x, y, a, e), maten, sd in ((FOE, (6, 10, 8, 13, 9, 12, 7, 9, 5), 3), (ME, (8, 12, 9, 13, 10, 8), 5)):
        z = np.linspace(np.pi * 1.04, -np.pi * .04, 300); q = np.array(maten); som = np.r_[0, np.cumsum(q)] / q.sum(); lg = np.r_[0, np.cumsum(np.hypot(np.diff(np.cos(z) * a), np.diff(np.sin(z) * e)))]; h = np.interp((som[1:] + som[:-1]) / 2 * lg[-1], lg, z)
        ond = [(x + np.cos(v) * (a - 9) + 3, y + np.sin(v) * e + 5 + .26 * m, m * 1.25, m * .80) for v, m in zip(h, q)]; bollen(b, sorted(ond, key=lambda v: v[2]), D6[2:], (.60, .42, .24), None, sd, schuin=.20)
        ach = [(x + np.cos(v) * (a - 6), y + np.sin(v) * (e - 1.8), m * 1.3, m * .36) for v, m in zip(np.linspace(np.pi + .15, 2 * np.pi - .15, 8), np.r_[q, q][1:9])]; bollen(b, ach, D6[:4], (.62, .30, .16), None, sd, schuin=.20)
        vo = [(x + np.cos(v) * (a - 4), y + np.sin(v) * (e - 2.5) + .20 * m, m * 1.28, m * .66) for v, m in zip(h, q)]; bollen(b, sorted(vo, key=lambda v: -v[2]), D6, (.70, .52, .36, .22, .08), None, sd, sterk=.44, schuin=.20)
        ho = np.arctan2((yy - y) / e, dx_(x) / a); m = ell(x, y - .6, a - 3, e - 1.8) / (1 + .035 * np.sin(ho * 5 + sd) + .025 * np.sin(ho * 11 + sd)) < 1; b[m] = wo + 1
        for u, v, lg_, f in (((-.62, -.20, 19, 1), (-.30, .22, 11, 2), (.02, -.42, 24, 3), (.40, .06, 15, 4), (.58, -.34, 9, 5), (-.08, .50, 17, 6)) if a < 63 else ((-.55, -.40, 16, 1), (.10, -.62, 23, 2), (.50, -.36, 12, 3))):
            X = dx_(x + u * a); kr = y + v * e + 1.1 * np.sin(X * .13 + f * 2); p = np.clip(1 - (X / lg_) ** 2, 0, 1); k = (np.abs(X) < lg_) & m; b[k & (yy - kr >= 0) & (yy - kr < .3 + 2.3 * p * (.65 + .35 * np.sin(X * .3 + f)))] = wo + 2; b[k & (yy - kr < 0) & (yy - kr >= -1.4 * p) & (X < lg_ * .1)] = wo
    wm = np.isin(b, D6); b[wm] = schoon(b.copy(), wm, 6)[wm]                         # losse puntjes op de wolken opruimen
    s.kl = dict(wo=wo, ve=ve); return s


def donderwolken():
    s = _donderwolken(); leeg = s.img.copy(); vo = s.k([(255, 255, 255), (112, 142, 214)], [(255, 250, 240), (150, 110, 190)], [(232, 244, 255), (120, 164, 240)])
    # een dunne vertakte bliksem in de verte: een lijn van 1 pixel met zwakkere takken; hij dooft uit, blijft een tijd weg en komt dan zacht terug
    stam = [(76, 26), (78, 30), (75, 34), (79, 38), (77, 42), (81, 46), (79, 50), (82, 55)]; takken = [[(79, 38), (84, 41), (85, 45), (89, 48)], [(77, 42), (72, 45), (71, 49)], [(81, 46), (85, 50), (85, 53)], [(75, 34), (70, 36), (68, 40)]]; plek = (leeg == L) | np.isin(leeg, [s.kl['ve'] + i for i in range(3)])
    def schicht(st, tk):
        i = leeg.copy()
        for q in tk: i[lijn(q) & plek] = vo + 1
        i[lijn(stam) & plek] = st; return i
    F = [schicht(vo, takken), schicht(vo + 1, takken[:2])]; F += [schicht(vo + 1, []), leeg]
    s.img = F[0].copy(); s.film((64, 24, 32, 32), F, 14, (0, 1, 2) + (3,) * 11 + (2, 1))
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 3. de rijdende spooktrein, in driekwart gezien: de wagons lopen schuin naar achteren weg, het landschap trekt in lagen voorbij
def heuvels(b, voet, ho, kl, seed, n=10, plek=None, grof=1., ruw=.35, licht=(-.62, .62, -.48), g=(.66, .44, .24), nevel=None, piek=0.):
    """bergketen uit een hoogteveld: van achter naar voren getekend, het licht volgt de helling, zodat elke rug een eigen licht- en schaduwkant heeft. Loopt rond over 256 pixels"""
    r = np.random.default_rng(seed); X = np.arange(W) * 2 * np.pi / W; Z = 26; h = np.zeros((Z, W)); zz = np.arange(Z)[:, None]
    for k in range(n): a, x0, z0, b_ = r.uniform(.45, 1.), r.uniform(0, W), r.uniform(3, Z - 5), r.uniform(15, 34) * grof; d = np.hypot((np.arange(W) - x0 + W / 2) % W - W / 2 + 2.2 * np.sin(zz * .6 + k), (zz - z0) * 2.6); h = np.maximum(h, a * np.clip(1 - d / b_, 0, 1) ** (.92 + piek))
    for f, q in ((9, .10), (17, .07), (31, .05)): h += ruw * q * np.sin(X * f + r.uniform(0, 6) + zz * .55 * r.uniform(-1, 1)) * (h > .05)
    h *= ho; gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2; gz = np.gradient(h, axis=0) / 1.6; nn = np.sqrt(gx ** 2 + gz ** 2 + 1); li = (-gx * licht[0] + licht[1] + gz * -licht[2]) / nn / np.linalg.norm(licht); al = np.zeros((H, W), bool); L_ = np.zeros((H, W))
    for z in range(Z - 1, -1, -1):
        y1 = voet - z * .22 - h[z]; m = (yy >= np.round(y1)[None]) & (yy < voet); L_ = np.where(m, np.tile(li[z], (H, 1)), L_); al |= m
    if plek is not None: al &= plek
    tint(b, al, L_, kl, g, 6); return al


def _spooktrein(draai_=0., nevel=0.):
    G = lambda y, c: (y, c, c, c); s = start('spooktrein', [G(0, (22, 18, 48)), G(12, (50, 38, 84)), G(15, (84, 76, 122)), G(19, (108, 122, 146)), G(25, (108, 142, 142)), G(35, (70, 100, 110)), G(56, (38, 44, 68)), G(111, (32, 32, 54))], [(20, 18, 40)] * 3)
    b = s.img; Q = 1 / 12; O = Oog(176 * Q, -90., 400.); B = Bouw(O); T = lambda *k: s.k(*[list(k)] * 3)
    k_ = T((18, 12, 32)); ro = T((226, 154, 108), (178, 104, 82), (130, 70, 72), (90, 48, 62), (56, 30, 50)); st = T((160, 170, 188), (108, 116, 144), (72, 76, 108), (46, 46, 76))
    gr = T((236, 255, 226), (148, 248, 184), (64, 190, 146)); rg = T((188, 194, 130), (160, 134, 98)); gd = st + 3
    HK = -np.radians(25); AS = np.array([np.cos(-HK), 0, np.sin(-HK)]); A0 = np.array([54., 0, 400.]); P = lambda u, v=0., y=0.: (A0 + AS * u + np.array([AS[2], 0, -AS[0]]) * v + (0, y, 0)) * Q      # u langs de trein (naar achteren), v dwars naar ons toe
    RO = Mat(ro, 5, [.74, .50, .32, .18]); ST = Mat(st, 4, [.62, .40, .22]); LA = [(-50, 25), (52, 25)]
    def schijnsel(x, z_, lijst):                                                                 # hoe dicht een plek bij een lantaarn of bij het licht van het rijtuig ligt (0 = eronder)
        return np.min([np.hypot((x - a) / w, (z_ - c) / (w * .8)) * (1 + .06 * np.sin(np.arctan2(z_ - c, x - a) * 5)) for a, c, w in lijst], 0)
    # --- een platte schrootwagon: stalen onderstel, dek van geklonken platen in verschillende kleuren roest, kopse kant met een stootbalk
    def platte(u0, lh, d, g, gloed, seed):
        X = np.array([-lh, -lh * .60, -lh * .16, lh * .24, lh * .64, lh]); ZN = np.array([5, -7, 8, -4, 6]) * d / 32
        def dek(p, n, li, v):
            x, y, z_ = p; boven = n[1] > .6; i = np.clip(np.searchsorted(X, x) - 1, 0, 4); zn = ZN[i]; half = (z_ > zn).astype(int); toon = np.array([[1, 1, 1, 1, 1], [1, 2, 1, 1, 1]])[half, (i + seed) % 5]
            e = np.min(np.abs(x[None] - X[:, None]), 0); f = np.abs(z_ - zn); px = .8; t = toon + (li < .42) + (li < .24); naad = (e < px) | (f < px * 1.4)
            li_ = ((x - X[i] < px * 3.4) & (x - X[i] > px)) | ((zn - z_ < px * 4) & (zn - z_ > px)); t = np.where(li_ & (toon == 1) & (li > .42), 0, t)
            for a_, c_, u_, w_ in ((-lh * .74, 10, 8, 5), (lh * .44, -13, 9, 5), (lh * .04, 19, 10, 4)): q = np.hypot((x - a_ + 2 * np.sin(z_ * .5)) / u_, (z_ - c_) / w_); t = np.where((q < 1) & (t == 1), 2, t)
            t = np.where(naad, 3, t); sc = schijnsel(x, z_, gloed) if gloed else np.full(len(x), 9.); kl = ro + np.minimum(t, 4); kl = np.where((sc < 1) & (t < 3), np.where(sc < .55, rg, rg + 1), kl)
            u = (x + 200) % 20 - 10; zij = np.where(y > 18.4, 1, np.where(y > 13.2, 2, 3)); zij = np.where((np.abs(u) < 1.5) & (y < 18.4), np.where(u < 0, 1, 3), zij); zij = np.where(y < 12., 4, zij)
            kop = np.where(y > 18.4, 0, np.where(y > 13., 1, 2)); kop = np.where((np.abs(np.abs(z_) - d * .5) < 1.) | (np.abs(np.abs(z_) - d + 1.2) < .8), 3, kop); return li, np.where(boven, kl, np.where(n[0] < -.5, ro + kop, ro + zij))
        B.erbij(P(u0), Q, lambda p: doos3(p, (0, 15.5, 0), (lh, 4.5, d), .7), lh * 1.3 + d, RO, g, HK, tex=dek)
        B.erbij(P(u0), Q, lambda p: doos3(p, (0, 8.5, 0), (lh * .9, 3., d * .74), .6), lh * 1.3, ST, g + 1, HK)
        wielen(u0, [lh * v for v in (-.82, -.50, .50, .82)], d * .80, g + 2)
        for z_ in (-d * .52, d * .52): B.erbij(P(u0), Q, lambda p, z_=z_: np.minimum(np.maximum(np.hypot(p[1] - 14.5, p[2] - z_) - 1.5, np.abs(p[0] + lh + 2.6) - 2.6), np.maximum(np.hypot(p[1] - 14.5, p[2] - z_) - 3.6, np.abs(p[0] + lh + 5.6) - .8)), lh * 1.4, ST, g + 3, HK)      # buffers
    def wielen(u0, xs, d, g):
        for x in xs:
            def tex(p, n, li, v, x=x):
                u, w = p[0] - x, p[1] - 7; r_ = np.hypot(u, w); h = np.arctan2(w, u) + draai_; sp = np.abs(((h / (2 * np.pi) * 5) % 1) - .5) > .33; return li, np.where(n[2] < -.6, np.where(r_ > 5.4, st + (w < u * .6), np.where(r_ < 1.7, st + 1, np.where(sp, st + 2, k_))), v)
            B.erbij(P(u0), Q, lambda p, x=x: np.maximum(np.hypot(p[0] - x, p[1] - 7) - 7.2, np.abs(p[2] + d) - 1.6), 90, ST, g, HK, tex=tex)
    # --- het rijtuig achter de platte wagon: je kijkt op de kopse kant met een deur, langs de zij en op het bolle dak
    LH, D_ = 64., 26.; UR = 133.
    def romp(p): return np.maximum(doos3(p, (0, 24, 0), (LH, 14, D_), .8), p[1] - 34)
    def dak(p): u = p[2] / (D_ + 2.5); return np.maximum(np.maximum(np.abs(p[1] - (39.5 - 7.5 * u * u) + 1.6) - 1.6, np.abs(p[2]) - D_ - 2.5), np.abs(p[0]) - LH - 3.) * .7
    def wand(p, n, li, v):
        x, y, z_ = p; kop = n[0] < -.5; u = (x + 201) % 21 - 10.5; rij = np.abs(x) < LH - 3; raam = rij & (np.abs(u) < 6.2) & (y > 19) & (y < 30); kz = rij & (np.abs(u) < 7.6) & (y > 17.6) & (y < 31.4) & ~raam
        t = st + 2 + (li < .2); t = np.where(y < 13.6 + 2.2 * np.abs(np.sin(x * .21)) * np.abs(np.sin(x * .083 + 1)), ro + 3, t); t = np.where(np.abs(y - 16.4) < .6, st + 1, t); t = np.where(kz, ro + 2, t); glas = np.where(np.hypot(u, (y - 22.5) * 1.1) < 3.6, gr + 1, gr + 2); glas = np.where((y > 27.6) | (np.abs(np.abs(u) - 5.7) < .6), gr + 2, glas)
        # kopse kant: deur met een groen raam, aan elke kant een smal raam, een rand van roest
        a = np.abs(z_ + 1); deur = (a < 7.4) & (y < 33); lijst_ = (a < 9) & (y < 34.5) & ~deur; ruit = (a < 4.6) & (y > 22) & (y < 30.5); zr = (np.abs(np.abs(z_ + 1) - 16.5) < 4) & (y > 20.5) & (y < 30.5); zl = (np.abs(np.abs(z_ + 1) - 16.5) < 5.4) & (y > 19) & (y < 32) & ~zr
        c = np.where(li < .30, st + 2, st + 1); c = np.where(np.abs(z_) > D_ - 1.8, st, c); c = np.where(y < 14 + 1.4 * np.sin(z_ * .5), ro + 2, c); c = np.where(lijst_, ro + 1, np.where(deur, ro + 2, c)); c = np.where(zl, ro + 2, c); c = np.where(ruit | zr, gr + 1, c); c = np.where(ruit & (np.hypot(z_ + 1.6, y - 26) < 2.6), gr, c); c = np.where((ruit & (y > 29.2)) | (zr & (y > 29.2)), gr + 2, c); c = np.where(deur & (np.abs(z_ - 4.8) < .9) & (np.abs(y - 19) < 1), st, c)
        return li, np.where(kop, c, np.where(raam, glas, t))
    def dakplaat(p, n, li, v):
        x, y, z_ = p; X = np.array([-90, -45, -21, 9, 33, 90.]); i = np.searchsorted(X, x) - 1; e = np.min(np.abs(x[None] - X[:, None]), 0); q = z_ / D_; t = np.where(q < -.62, 3, np.where(q < -.18, 2, np.where(q < .42, 1, 2))) + np.array([0, 1, 0, 0, 1])[np.clip(i, 0, 4)]; t = np.where(e < .7, 4, np.where(x - X[np.clip(i, 0, 5)] < 2.4, np.maximum(t - 1, 0), t)); t = np.where((n[0] < -.5), 0, t); return li, ro + np.minimum(t, 4)
    la = lambda p: np.stack([p[0], (p[1] - 10) / .84 + 10, p[2]]); B.erbij(P(UR), Q, lambda p: romp(la(p)) * .84, 90, ST, 10, HK, tex=lambda p, n, li, v: wand(la(p), n, li, v)); B.erbij(P(UR), Q, lambda p: dak(la(p)) * .84, 90, RO, 11, HK, tex=lambda p, n, li, v: dakplaat(la(p), n, li, v)); B.erbij(P(UR), Q, lambda p: doos3(p, (0, 8.6, 0), (LH * .9, 2.4, D_ * .7), .6), 80, ST, 12, HK); wielen(UR, [LH * v for v in (-.8, -.5)], D_ * .84, 13)
    platte(0, 58., 32., 20, [(-50, 25, 19), (52, 25, 19), (60, -4, 17)], 0); platte(-134, 58., 32., 30, None, 2)
    # --- lading en losse dingen op de strijdwagon: lantaarns op de achterste hoeken, rongen met doorhangende kettingen, een hoop schroot en een neergelaten laadklep
    for x, z_ in LA:
        B.erbij(P(0), Q, lambda p, x=x, z_=z_: np.minimum(np.minimum(np.maximum(np.hypot(p[0] - x, p[2] - z_) - 3.8, np.abs(p[1] - 21) - 1.2), np.maximum(np.hypot(p[0] - x, p[2] - z_) - 4.6 + .9 * np.clip(p[1] - 31, 0, 4), np.abs(p[1] - 32) - 1.6)), bol3(p, (x, 34.6, z_), 1.3)), 80, ST, 50, HK)
        B.erbij(P(0), Q, lambda p, x=x, z_=z_: np.maximum(np.hypot(p[0] - x, p[2] - z_) - 3.0, np.abs(p[1] - 26.4) - 4.8), 80, ST, 50, HK, tex=lambda p, n, li, v, x=x: (li, np.where(np.abs(p[0] - x + .5) < 1.4, gr, gr + 1)))
    RX = (-27, -3, 21)
    for x in RX: B.erbij(P(0), Q, lambda p, x=x: np.minimum(doos3(p, (x, 25.5, 30), (1.5, 6.5, 1.5), .4), doos3(p, (x, 32, 30), (2.3, 1., 2.3), .4)), 80, ST, 51, HK)
    # schroot tegen de achterrand: een tandwiel, een bocht van een pijp en een gedeukte ton
    def tand(p): u, w, v = p[0] - 34, p[1] - 28.5, p[2] - 26 + (p[1] - 28) * .35; r_ = np.hypot(u, w); return np.maximum(np.maximum(r_ - 7.4 - 1.2 * np.clip(np.cos(np.arctan2(w, u) * 8) * 3, -1, 1), np.abs(v) - 1.6), 2.6 - r_) * .7
    def tandv(p, n, li, v): u, w = p[0] - 34, p[1] - 28.5; r_ = np.hypot(u, w); return li, np.where(n[2] < -.4, np.where(np.abs(r_ - 5.4) < .7, st + 3, st + 1 + (u - w > 2)), np.where(n[1] > .2, st, st + 2))
    B.erbij(P(0), Q, tand, 80, ST, 52, HK, tex=tandv)
    B.erbij(P(0), Q, lambda p: np.maximum(np.hypot(p[1] - 24.6, p[2] - 17) - 4.8 - .6 * (np.abs(np.abs(p[0] - 44) - 3) < .8), np.abs(p[0] - 44) - 7) * .8, 80, RO, 53, HK)
    B.erbij(P(0), Q, lambda p: np.minimum(staaf3(p, (22, 21.8, 21), (36, 21.8, 14), 1.9), staaf3(p, (22, 21.8, 21), (19, 27, 24), 1.9)), 80, ST, 54, HK)
    B.erbij(P(-68), Q, lambda p: staaf3(p, (-9, 13, 0), (12, 13, 0), 1.6), 20, ST, 24, HK)
    # de rails lopen schuin mee onder de trein
    for v in (24, -24): B.D.append(Ding(lambda p, v=v: np.maximum(np.abs(p[1] - .06) - .10, np.abs((p[0] - A0[0] * Q) * AS[2] - (p[2] - A0[2] * Q) * AS[0] - v * Q) - .10), (4, 0, 33), 60., Mat(st, 4, tex=lambda p, n, li: (li, np.where(n[1] > .5, st, st + 2))), rand=False, groep=40, werp=False))
    r = reken(O, B.D, 60.); idn, X, Z = r['idn'], r['p'][0] * 12, r['p'][2] * 12; gnd = (idn == -2) & (yy > 46); sch = r['sch'] < .5; ua = (X - A0[0]) * AS[0] + (Z - A0[2]) * AS[2]; va = (X - A0[0]) * AS[2] - (Z - A0[2]) * AS[0]
    # het spoorbed: grind met bielzen die onder de trein door schieten (kleurkring over de lengte van het spoor), daarbuiten strepen gras en stenen die mee naar achteren vegen
    bi = T((94, 82, 92), *[(54, 54, 80)] * 3); s.kring(bi, 4, 3); vg = bi
    bed = gnd & (np.abs(va) < 44); b[bed] = (bi + (-np.floor(ua / 7)).astype(int) % 4)[bed]; b[bed & (np.abs(va) > 36)] = gd; b[bed & (np.abs(va) > 41)] = gd
    rn = np.random.default_rng(5)
    for v0 in (52, 63, 78, 96, 120, 146, 175, -56, -70, -92):
        u_ = rn.uniform(-330, -280)
        while u_ < 330: n = rn.uniform(26, 60); m = gnd & ~bed & (np.abs(va - v0) < 1.2 + .4 * abs(v0) / 60) & (ua > u_) & (ua < u_ + n); b[m] = (vg + (-np.floor(ua / 9)).astype(int) % 4)[m]; u_ += n + rn.uniform(24, 70)
    b[gnd & sch & (b == L)] = gd; b[bed & sch & (np.abs(va) > 36)] = gd
    vrij = idn < 0; zet(b, r, B.D, k_, 4)
    # kettingen: schakels om en om van plat en van opzij, doorhangend tussen de rongen
    for a, e in ((-27, -3), (-3, 21), (-50, -27)):
        ya, ye = (31 if a > -40 else 29), 31
        for j in range(1, 40):
            t = j / 40; w = np.array(P(0)) + (AS * (a + (e - a) * t) + np.array([-AS[2], 0, AS[0]]) * 30 + (0, ya + (ye - ya) * t - 6.5 * (1 - (2 * t - 1) ** 2), 0)) * Q; X_, Y_ = O.scherm(*w); X_, Y_ = int(X_), int(Y_); b[Y_, X_] = st if (X_ // 2) % 2 else st + 2
            if b[Y_ + 1, X_] not in (st, st + 2): b[Y_ + 1, X_] = k_
    # --- het landschap: een maan achter flarden, een bergketen, heuvels met dennen (langzaam) en dichterbij kale bomen (snel)
    ma = T((240, 250, 224), (206, 228, 208), (150, 176, 176)); be = T((112, 110, 150), (82, 76, 124), (58, 50, 98)); fl = be; wd = T((86, 122, 122), (56, 88, 100), (36, 58, 80), (24, 36, 60)); BO = [wd + 1, wd + 1, wd + 2, wd + 3]
    lucht = (b == L) & (yy < 14)
    d = ell(122, 9, 9.6, 9.6); b[lucht & (np.hypot(dx_(122), yy - 9) < 13)] = be + 1; b[lucht & (d < 1)] = ma; b[lucht & (d < 1) & (ell(119.6, 7, 10, 10) >= 1)] = ma + 1
    for x, y, a in ((118, 5, 2.4), (125.5, 10.5, 2.8), (118.6, 12, 1.6), (127, 4, 1.4)): q = lucht & (ell(x, y, a, a * .86) < 1) & (d < .94); b[q] = ma + 1; b[q & (ell(x + .9, y + .9, a, a * .86) >= 1)] = ma + 2
    rnd = lambda y, f, v: y + v * np.sin(xx * 2 * np.pi * f / W + f) + v * .6 * np.sin(xx * 2 * np.pi * (f * 2 + 1) / W)      # onderkant die in de nevel oplost
    berg = heuvels(b, 18, 11, be, 7, 11, (yy < rnd(14.4, 7, .8)), 1., .55, piek=.25, g=(.66, .40)); q = lucht & ~berg & (np.cumsum(berg, 0) > 0); b[q] = L
    heuvels(b, 25, 6, wd, 12, 9, (yy >= 15) & (yy < rnd(20.6, 6, .8)) & vrij, 1.5, .25, g=(.72, .56, .36))
    def den(x, voet, h, m):                                                                      # den: takkenkransen die naar beneden breder worden, links maanlicht, rechts donker
        for j in range(int(h)): w = .5 + (j % 3.2) * .55 + j * .24; Y = int(voet - h + j); t = np.arange(int(np.ceil(x - w)), int(x + w) + 1); q = m[Y, t % W]; b[Y, t[q] % W] = np.where(t[q] < x - w * .35, wd + 1, np.where(t[q] < x + w * .3, wd + 2, wd + 3))
    band = (yy >= 15) & (yy < rnd(21, 6, .8)) & (yy < 22) & vrij; rn = np.random.default_rng(31)
    for x0, n in ((14, 5), (44, 3), (70, 6), (108, 4), (150, 3), (178, 6), (222, 4), (246, 3)):
        for j in range(n): x = x0 + j * rn.uniform(3.4, 5.2) + rn.uniform(-1, 1); den(x, rn.uniform(20, 22.4), rn.uniform(4.4, 7), band)
    nb = (yy >= 22) & (yy < 32) & vrij; rug = 30.2 + 1.0 * np.sin(np.arange(W) * 2 * np.pi / 128 + 1) + .5 * np.sin(np.arange(W) * 2 * np.pi / 51.2)
    q = nb & (yy >= rug[None]) & (yy < rug[None] + 1.4 + .8 * np.sin(xx * .5)); b[q] = BO[2]
    def boom(x, h, seed, dik, z):                                                                # kale boom: een stam met een lichte en een donkere kant, wortels, en takken die dunner worden
        r_ = np.random.default_rng(seed); y0 = rug[int(x) % W] + 1.5; al = np.zeros((H, W)); R_ = lambda a: np.clip(a, 0, 9)
        def tak(x, y, hk, l_, d, n):
            for j in range(9): hk += r_.uniform(-.13, .13); x += np.sin(hk) * l_ / 9; y -= np.cos(hk) * l_ / 9; dd = d * (1 - .45 * j / 9); q = np.hypot(dx_(x), yy - y) < max(.55, dd); al[q] = np.where(dx_(x) < -dd * .15, 1, 2)[q]
            if n:
                for t in (-1, 1): tak(x, y, hk + t * r_.uniform(.40, .85), l_ * r_.uniform(.55, .85), d * .5, n - 1)
        tak(x, y0, .10 * z, h * .52, dik, 2)
        for t in (-1, 1): q = np.abs(yy - y0 + 2.4 - np.abs(dx_(x + t * 1.2)) * .9) < .9; q &= (np.abs(dx_(x + t * 1.6)) < dik + 1.6) & (yy < y0 + .5); al[q & (al == 0)] = 2
        b[nb & (al == 1)] = BO[0]; b[nb & (al == 2)] = BO[2]; q = nb & (al == 2) & (np.roll(al, -1, 1) == 0) & (dik > 1.2); b[q] = BO[3]
    for x, a, e in ((22, 8, 3.4), (31, 5, 2.4), (88, 9, 4), (143, 6, 3), (152, 9, 3.8), (204, 7, 3), (236, 9, 3.6)):       # struiken, elk met een lichte kruin
        d = ell(x, rug[x], a, e) / (1 + .12 * np.sin(xx * 1.7 + x)); q = nb & (d < 1) & (yy < rug[None] + 1); b[q] = BO[2]; b[q & (ell(x - a * .2, rug[x] - e * .25, a * .62, e * .6) < 1)] = BO[1]; b[q & (ell(x - a * .16, rug[x] - e * .1, a * .92, e) >= 1) & (dx_(x) > 0)] = BO[3]
    for x, h, sd, dk, z in ((56, 12.5, 3, 1.9, 1), (72, 8, 8, 1.1, -1), (128, 10, 11, 1.4, 1), (170, 12, 14, 1.8, -1), (222, 11, 21, 1.5, 1), (250, 7, 6, 1.0, 1)): boom(x, h, sd, dk, z)
    for x, h, sc in ((104, 10, .10), (194, 9, -.16)):                                            # twee scheefgezakte telegraafpalen, ver uit elkaar en zonder draad
        y0 = int(rug[x]) + 1
        for j in range(h): X_ = int(round(x + sc * j)); q = nb[y0 - j, [X_, X_ + 1]]; b[y0 - j, X_] = BO[0] if q[0] else b[y0 - j, X_]; b[y0 - j, X_ + 1] = BO[3] if q[1] else b[y0 - j, X_ + 1]
        xt = x + sc * (h - 2)
        for j in range(-3, 5): Y = int(round(y0 - h + 2 + j * sc)); b[Y, int(xt + j)] = BO[1]
    # wolkenflarden voor de maan en verder langs de hemel
    def flard(i, x, y, a, e, m):
        for t, ox, oy, k in ((2, 0, 0, 1), (1, -a * .06, -e * .24, .84), (0, -a * .16, -e * .55, .52)): u = np.clip((dx_(x) - ox) / (a * k), -1, 1); h_ = e * k * np.sqrt(1 - u * u) * np.where(u > 0, 1 - .5 * u, 1) * (1 + .22 * np.sin(xx * .42 + x)); q = (np.abs((dx_(x) - ox) / (a * k)) < 1) & (np.abs(yy - y - oy - .10 * dx_(x) * 0) < h_) & m; i[q] = fl + t
    lv = (yy < 13) & lucht & ~berg
    for x, y, a, e in ((20, 3, 30, 3.0), (60, 8, 20, 2.0), (176, 2.4, 34, 3.2), (214, 8, 22, 2.2), (246, 1.5, 18, 2)): flard(b, x, y, a, e, lv)
    assert not (idn[:33] >= 0).any(); s.banden = [(0, 0, 0), (15, -5, 0), (22, -16, 0), (32, 0, 0)]; s.kl = dict(k_=k_, ro=ro, st=st, gr=gr, gd=gd, fl=fl, ma=ma, flard=flard, lv=lv, r=r, D=B.D, bi=bi, vg=vg, rg=rg); return s


def spooktrein():
    s = _spooktrein(); K = s.kl; gr, ma, st = K['gr'], K['ma'], K['st']; mi = [ma + 2, st + 1, st + 2]; D = [s.img] + [_spooktrein(-f * 2 * np.pi / 5 / 4).img for f in (1, 2, 3)]
    def sliert(i, x, y, a, e, m):                                                                # een pluk mist: bolle kopjes die naar achteren kleiner worden en schuin met de trein mee trekken
        P_ = [(x + a * u, y - a * u * .27 + e * v, a * w, e * h) for u, v, w, h in ((.78, .1, .26, .34), (.44, -.05, .36, .60), (-.62, .15, .36, .62), (-.12, -.15, .52, 1.))]
        for t, k, ox, oy in ((2, 1., 0, 0), (1, .80, -.08, -.20), (0, .50, -.16, -.38)):
            q = np.any([ell(X + ox * A, Y + oy * E, A * k, max(E * k, .3)) < 1 + .08 * np.sin(xx * 1.1 + X) for X, Y, A, E in P_], 0) & (yy < y - .27 * dx_(x) + e * .55) & m; i[q] = mi[t]
        return i
    veld = (K['r']['idn'] < 0) & (yy >= 33)
    leeg = D[0].copy()
    def mistwiel(vak, rij, plek=True, hel=.30):                                                                      # wielen die draaien met mist die eronderdoor naar achteren trekt; aan de randen van het vak is de sliert dun
        X, Y, B_, HH = vak; o = []
        for f in range(8):
            i = D[f % 4].copy()
            for x0, y0, ps, a, e in rij: t = (f / 8 + ps) % 1; x = X - 2 + t * (B_ + 4); k = np.sin(np.pi * t) ** .7; sliert(i, x, y0 - (x - x0) * hel, 1 + a * k, .4 + e * k, (xx >= X + 1) & (xx < X + B_ - 1) & (yy > Y) & (yy < Y + HH - 1) & plek)
            o.append(i)
        return o
    V1, V2 = (136, 88, 48, 24), (200, 72, 40, 24); F1 = mistwiel(V1, ((136, 111, 0., 9, 4.4), (136, 109, .5, 8, 3.8))); F2 = mistwiel(V2, ((200, 94, .2, 8, 4.0), (200, 92.5, .7, 7, 3.4)))
    V3 = (0, 32, 80, 16); F3 = mistwiel(V3, ((0, 43.5, .30, 16, 3.4), (0, 45, .80, 13, 2.8)), veld, .07); F3 = [np.where((xx < 80) & (yy >= 32) & (yy < 48), i, leeg) for i in F3]
    basis = leeg.copy()
    for (X, Y, B_, HH), F in ((V1, F1), (V2, F2), (V3, F3)): basis[Y:Y + HH, X:X + B_] = F[0][Y:Y + HH, X:X + B_]
    # dwaallichten: een zweeft boven het veld, een draalt bij de koppeling
    def licht(i, x, y, g):
        m = veld | (yy > 90); i[(np.hypot(xx - x, (yy - y) / np.where(yy < y, 1.45, 1)) < 3.2 * g) & m] = gr + 2; i[(np.hypot(xx - x, (yy - y) / np.where(yy < y, 1.25, 1)) < 2.3 * g) & m] = gr + 1; i[(np.hypot(xx - x, yy - y - .2) < 1.25 * g) & m] = gr; return i
    pad = lambda x, y, ax, ay, n: [(x + ax * np.sin(2 * np.pi * f / n), y + ay * np.sin(4 * np.pi * f / n + .6), 1 + .16 * np.cos(2 * np.pi * f / n)) for f in range(n)]
    L1, L2 = (0, 48, 24, 24), (88, 40, 24, 24); G1 = [licht(basis.copy(), *q) for q in pad(11.5, 60, 5.5, 3.5, 8)]; G2 = [licht(basis.copy(), *q) for q in pad(99.5, 52, 5.5, 3.2, 8)]
    # de vlammen in de lantaarns en de flarden voor de maan
    def vlam(vak):
        X, Y, B_, HH = vak; o = [basis]; q0 = np.isin(basis, (gr, gr + 1)) & (xx >= X) & (xx < X + B_) & (yy >= Y) & (yy < Y + HH) & (np.abs(dx_(vak[4] if len(vak) > 4 else X + B_ / 2)) < 9)
        for f in (1, 2, 3):
            i = basis.copy(); ys, xs = np.nonzero(q0 & (basis == gr)); i[q0] = gr + 1; h = (ys - ys.min()) / max(np.ptp(ys), 1); v = {1: h > .15, 2: h > .40, 3: h > .62}[f]; X_ = np.round(xs + {1: .8, 2: -.6, 3: 0}[f] * (1 - h)).astype(int); g_ = q0[ys, X_] & v; i[ys[g_], X_[g_]] = gr; o.append(i)
        return o
    VL = (112, 48, 16, 24)
    def flarden():
        o = []
        for f in range(8):
            i = basis.copy()
            for ps, y, a, e in ((0., 4.6, 13, 1.7), (.52, 9.4, 11, 1.4)): t = (f / 8 + ps) % 1; k = np.sin(np.pi * t) ** .6; K['flard'](i, 103 + t * 38, y, 2 + a * k, .3 + e * k, K['lv'] & (xx > 104) & (xx < 143) & (yy < 15))
            o.append(i)
        return o
    M = flarden(); VM = (104, 0, 40, 16)
    for (X, Y, B_, HH), F in ((L1, G1), (L2, G2), (VM, M)): basis[Y:Y + HH, X:X + B_] = F[0][Y:Y + HH, X:X + B_]
    s.img[:] = basis
    s.film(V1, F1, 4); s.film(V2, F2, 4); s.film(V3, F3, 9); s.film(L1, G1, 11); s.film(L2, G2, 13, fase=30); s.film(VL, vlam(VL), 11, (0, 1, 2, 1, 0, 3, 2, 1)); s.film(VM, M, 26)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 4. de industriele facility: een lange hal die in de nevel verdwijnt, een gebarsten reactorketel, een diep zuurbad en kapotte machines
def podium(b, p, c, st, k_, dik=6, sch=None):
    """ronde betonnen sokkel met een stalen rand: een echt bovenvlak en een zijkant met schuine waarschuwingsstrepen die om de ronding meelopen, licht links en donker rechts"""
    x, y, a, e = p; top = schijf(p) < 1; al = top.copy(); rij = np.zeros((H, W), int)
    for k in range(1, dik + 1): n = neer(top, k); rij = np.where(n & ~al, k, rij); al |= n
    q = (np.hypot(dx_(x + a * .05) / (a * 1.03), (yy - y - dik - 1.5) / (e * 1.02)) < 1) & ~al; b[q] = sch
    u = np.clip(dx_(x) / a, -1, 1); h = np.arcsin(u) * a / 9 + rij * .15; geel = (h % 1) < .46; l_ = (u > -.35).astype(int) + (u > .45); zij = al & ~top; b[zij] = np.where(geel, st[0] + np.minimum(l_ + 1, 2), c + 4)[zij]; q = zij & (rij == 1); b[q] = (c + 1 + l_)[q]
    f = schijf(p); b[top] = c + 1; b[top & (f > .93)] = c; r2 = (f < .86) & ~((np.hypot(dx_(x) / (a * .86), (yy - y - 1) / (e * .86))) < 1); b[r2] = c + 2
    q = (np.abs((yy - y) + dx_(x) * .10) < .5) & (f < .84); b[q] = c + 2; q = neer(q) & (f < .84); b[q] = c                       # een luik van twee helften: naad, hijsogen en bouten
    for h in np.linspace(0, 2 * np.pi, 13)[:-1] + .2:
        X_, Y_ = int(round(x + np.cos(h) * a * .895)), int(round(y + np.sin(h) * e * .895))
        if 0 < Y_ < H - 1: b[Y_, [X_ % W, (X_ + 1) % W]] = c + 3
    for m_ in (-.55, .55): X_ = x + m_ * a; Y_ = y + e * (.36 if m_ < 0 else -.40); q = (np.abs(ell(X_, Y_, 5, 2) - .85) < .20) & (yy < H); b[q] = c + 3; q = neer(q) & ~q & (ell(X_, Y_, 5.5, 3) < 1); b[q] = c
    o = BU(al) & (yy > y); b[o] = k_; return top, al


def _facility():
    G = lambda y, c: (y, c, c, c); s = start('facility', [G(0, (150, 176, 164)), G(24, (174, 194, 174)), G(47, (150, 156, 138)), G(56, (136, 132, 116)), G(111, (118, 110, 102))], [(76, 70, 74)] * 3)
    b = s.img; O = Oog(4., 27., 210., 178.); B = Bouw(O); T = lambda *k: s.k(*[list(k)] * 3)
    k_ = T((28, 24, 38)); be = T((208, 198, 168), (170, 160, 138), (130, 122, 114), (92, 86, 90), (58, 52, 64)); pe = T((146, 190, 170), (98, 138, 133), (60, 98, 104), (40, 64, 80)); oo = T((255, 196, 84), (226, 128, 54), (152, 70, 50))
    ac = T((226, 236, 150), (178, 200, 92), (128, 160, 76), (82, 112, 66)); ne = T((160, 178, 162), (134, 156, 148), (106, 130, 132))      # ne = tinten van wat in de nevel staat
    f_ = (0., .35, 1., .35); mx = lambda a, c, q: tuple(int(i + (j - i) * q) for i, j in zip(a, c)); ko = T(*[mx((186, 240, 240), (244, 255, 255), q) for q in f_]); km = T(*[mx((84, 176, 196), (150, 236, 240), q) for q in f_]); s.kring(ko, 4, 34); s.kring(km, 4, 34)
    gl = T((210, 224, 130), (186, 206, 100)); s.kring(gl, 2, 34)
    BE = Mat(be, 5, [.72, .52, .34, .20]); PE = Mat(pe, 4, [.64, .42, .24]); OO = Mat(oo, 3, [.58, .34])
    def ver(kl, z1=52., z2=84.):                                                                 # hoe verder weg, hoe meer een ding in de nevel oplost: eerst zachtere, dan bijna effen tinten
        def f(p, n, li):
            t = (li < .60).astype(int) + (li < .36); z = p[2]; v = kl(p, n, li, t); d = (v != be + 1).astype(int); return li, np.where(z > z2, ne + d, np.where(z > z1, ne + 1 + d, v))
        return f
    # --- de linkerwand loopt de diepte in: betonplaten tussen zware kolommen, onderin geverfd
    XL = -26.; ST_ = 9.
    def lwand(p): u = np.abs((p[2] + 1.) % ST_ - ST_ / 2); return np.minimum(p[0] - XL, np.maximum(p[0] - XL - 1.3, u - .85))
    def lkl(p, n, li, t):
        y, z = p[1], p[2]; kol = p[0] > XL + .3; px = z / O.f; u = (z + 1.) % ST_; v = be + np.where(kol, np.where(n[2] < -.5, 1, 2), 2 + (np.abs(y - 5.2) < px * .7)); v = np.where(~kol & (np.abs(y - 5.2 + px * 1.3) < px * .6), be + 1, v); v = np.where(~kol & (u > 5.3) & (u < 6.4), be + 3, v)
        ond = ~kol & (y < 2.1); v = np.where(ond, pe + 1 + ((u > 5.3) & (u < 6.4)), v); v = np.where(~kol & (np.abs(y - 2.1 - px * .3) < px * .7), be + 1, v); return np.where(y > 9., np.minimum(v + 1, be + 4), v)
    B.D.append(Ding(lwand, (XL, 8, 70), 90, Mat(be, 5, tex=ver(lkl)), groep=1, rand=False, werp=False))
    # leidingen langs die wand, met beugels; ze volgen het verdwijnpunt
    def buis(y, r_, dx, kl, g, m): B.D.append(Ding(lambda p: np.minimum(np.minimum(staaf3(p, (XL + dx, y, 10.), (XL + dx, y, 51.), r_), staaf3(p, (XL + dx, y, 51.), (XL + dx * .3, y, 53.), r_)), np.maximum(np.maximum(np.hypot(p[0] - XL - dx, p[1] - y) - r_ * 1.4, np.abs((p[2] + 5.5) % ST_ - ST_ / 2) - .45), p[2] - 50)), (XL, y, 70), 90, Mat(kl, m, tex=ver(lambda p, n, li, t: kl + t, 99., 99.)), groep=g, rand=False, werp=False))
    buis(7.6, .75, 2.1, oo, 2, 3); buis(5.9, .42, 1.8, pe, 3, 4)
    # --- rechterwand, verder naar achteren, met een opening naar een zijgang
    XR = 15.5
    def rwand(p): u = np.abs((p[2] + 3.) % ST_ - ST_ / 2); return np.maximum(np.minimum(XR - p[0], np.maximum(XR - p[0] - 1.2, u - .8)), 46 - p[2])
    def rkl(p, n, li, t): kol = p[0] < XR - .3; return np.where(kol, be + 1 + (n[2] > -.5) * 2, np.where(p[1] < 2.1, pe + 2, be + 3))
    B.D.append(Ding(rwand, (XR, 8, 80), 70, Mat(be, 5, tex=ver(rkl)), groep=4, rand=False, werp=False))
    # --- de tweede hal in de nevel: ketels en een schoorsteen, alleen als zachte vormen
    for x, z, r_, h in ((-10, 104, 5.4, 8), (4.5, 112, 6., 6.4), (-20, 96, 4., 10.5)): B.D.append(Ding(lambda p, x=x, z=z, r_=r_, h=h: np.minimum(np.maximum(np.hypot(p[0] - x, p[2] - z) - r_, p[1] - h), ei3(p, (x, h, z), (r_, r_ * .5, r_))) * .8, (x, h / 2, z), 14, Mat(ne, 3, tex=lambda p, n, li: (li, ne + (li < .56))), groep=5, rand=False, werp=False))
    # --- een loopbrug dwars door de hal, met een leuning, en een trap die rechts naar beneden komt
    ZB = 58.; YB = 7.6
    lb = lambda p, n, li, t: np.where(n[1] < -.5, be + 4, np.where(n[2] < -.4, np.where(p[1] > YB + .05, oo + 1, be + 3), be + 2))
    B.D.append(Ding(lambda p: np.minimum(doos3(p, (-5, YB, ZB), (22, .32, 1.7), .02), np.minimum(np.minimum(np.maximum(np.hypot(p[1] - YB - 2.5, p[2] - ZB + 1.6) - .17, np.abs(p[0] + 5) - 22), np.maximum(np.hypot(p[1] - YB - 1.4, p[2] - ZB + 1.6) - .12, np.abs(p[0] + 5) - 22)), np.maximum(np.maximum(np.hypot((p[0] + 100) % 4.4 - 2.2, p[2] - ZB + 1.6) - .16, np.abs(p[1] - YB - 1.3) - 1.3), np.abs(p[0] + 5) - 22))), (-5, YB + 1, ZB), 24, Mat(be, 5, tex=lambda p, n, li: (li, np.where(n[1] < -.5, be + 4, np.where(p[1] > YB + .4, be + 3, np.where(n[2] < -.4, be + 2, be + 1))))), groep=6, rand=False, werp=False))
    for x in (-19, -2.5): B.D.append(Ding(lambda p, x=x: np.maximum(np.maximum(np.abs(p[0] - x) - .55, np.abs(p[2] - ZB) - .55), p[1] - YB), (x, 4, ZB), 6, Mat(be, 5, tex=lambda p, n, li: (li, be + 2 + (n[0] > .5))), groep=6, rand=False, werp=False))
    # trap: treden van (12, 7.6) naar beneden, naar ons toe
    def trap(p): u = (ZB - 2 - p[2]) / 1.5; i = np.clip(np.round(u), 0, 9); y = YB - .2 - i * .78; z = ZB - 2 - i * 1.5; tr = doos3(p, (10.6, y, z), (2.4, .16, .62), .02); w = (ZB - 2 - p[2]) * .52; wang = np.maximum(np.maximum(np.abs(p[1] - (YB - .1 - w)) - .42, np.abs(np.abs(p[0] - 10.6) - 2.5) - .14), np.maximum(p[2] - ZB + 1.4, 41.6 - p[2])); leun = np.maximum(np.maximum(np.abs(p[1] - (YB + 2.3 - w)) - .15, np.abs(np.abs(p[0] - 10.6) - 2.5) - .13), np.maximum(p[2] - ZB + 1.4, 41.6 - p[2])); st_ = np.maximum(np.maximum(np.abs((p[2] + .4) % 3.6 - 1.8) - .13, np.abs(np.abs(p[0] - 10.6) - 2.5) - .13), np.maximum(np.abs(p[1] - (YB + 1.1 - w)) - 1.2, np.maximum(p[2] - ZB + 1.4, 41.6 - p[2]))); return np.minimum(np.minimum(tr, wang), np.minimum(leun, st_)) * .7
    B.D.append(Ding(trap, (10.6, 4.5, 50), 12, Mat(be, 5, tex=lambda p, n, li: (li, np.where(n[1] > .6, be + 1, np.where(n[0] > .5, be + 4, be + 3)))), groep=7, rand=False, werp=False))
    # --- de reactorketel
    c, q = B.plek(127, 54); R, HK = 17.5, 43.
    def ketel(p): r_ = np.hypot(p[0], p[2]); y = p[1]; return np.maximum(np.maximum(r_ - R, np.maximum(-y, y - HK + 9)) * (y < HK - 9) + (y >= HK - 9) * (np.sqrt(p[0] ** 2 + ((y - HK + 9) * 1.75) ** 2 + p[2] ** 2) - R), -(np.hypot(p[0] + 1, y - 22) - 8.6) - 100 * (p[2] > 0)) * .55
    def huid(p, n, li, v):
        x, y, z = p; h = np.arctan2(x, -z) * R; v = np.where((np.hypot(x + 1, y - 22) < 9.2) & (np.hypot(x, z) < R - .8), km + 1, v); naad = (np.abs(np.abs(h - 1) - 17) < .6) & (y < HK - 9); t = np.zeros(len(li), int)
        for g in (.64, .42, .24): t += li < g
        t = np.where(naad, 3, t); w = np.where(v < 0, pe + np.minimum(t, 3), v)
        for pts in (((7, 31), (12, 29.5), (13.5, 26), (19, 27)), ((9, 17), (13, 18.5), (14.5, 13.5), (19, 12), (20.5, 7)), ((-10, 15), (-14, 16.5), (-15.5, 11), (-20, 9))):      # barsten waar het licht doorheen komt
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]): vx, vy = x1 - x0, y1 - y0; u = np.clip(((h - x0) * vx + (y - y0) * vy) / (vx * vx + vy * vy), 0, 1); d = np.hypot(h - x0 - u * vx, y - y0 - u * vy); w = np.where((d < 1.9) & (w < km) & (w != ko), pe + 3, w); w = np.where(d < .95, ko, w)
        return li, w
    B.erbij(c, q, ketel, 60, PE, 10, tex=huid)
    for y in (5., 34.): B.erbij(c, q, lambda p, y=y: np.maximum(np.hypot(p[0], p[2]) - R - 2.2, np.abs(p[1] - y) - 1.9), 40, OO, 11)
    B.erbij(c, q, lambda p: np.maximum(np.maximum(np.abs(np.hypot(p[0] + 1, p[1] - 22) - 10.2) - 1.9, np.abs(np.hypot(p[0], p[2]) - R) - 1.8), p[2]) * .8, 40, BE, 12)
    B.erbij(c, q, lambda p: np.minimum(np.maximum(np.hypot(p[0], p[2]) - 5, np.abs(p[1] - 52) - 16), np.maximum(np.hypot(p[0], p[2]) - 7, np.abs(p[1] - 45.5) - 1.6)), 40, PE, 13)
    # van de ketel loopt een dikke leiding met een bocht de diepte in, naar de tweede hal
    pt = [np.array(v, float) for v in ((c[0] + 2.2, 4.6, c[2] + 1), (c[0] + 5.6, 4.6, c[2] + 5), (c[0] + 5.6, 4.6, 54), (c[0] + 5.6, -.5, 54))]
    B.D.append(Ding(lambda p: np.minimum(np.minimum(staaf3(p, pt[0], pt[1], .62), np.minimum(staaf3(p, pt[1], pt[2], .62), staaf3(p, pt[2], pt[3], .62))), np.maximum(np.hypot(p[0] - pt[1][0], p[1] - 4.6) - .92, np.maximum(np.abs((p[2] + 2) % 10 - 5) - .4, np.maximum(pt[1][2] + 1 - p[2], p[2] - 53)))), (pt[1] + pt[2]) / 2, 40, Mat(oo, 3, tex=ver(lambda p, n, li, t: oo + t, 99., 99.)), groep=8, werp=False, rand=False))
    # --- rechts vooraan een opengebarsten machinekast
    c2, q2 = B.plek(227, 58)
    def kast(p): return np.maximum(doos3(p, (0, 19, 0), (15, 19, 9), .8), -doos3(p, (-1, 20, -9), (10.5, 10, 5), .4))
    def kastv(p, n, li, v): x, y, z = p; bin_ = (np.abs(x + 1) < 10.8) & (np.abs(y - 20) < 10.3) & (z > -8.4) & (n[1] < .99) & (z < -3); v = np.where(bin_ & (n[2] < -.5), be + 4, np.where(bin_, pe + 3, np.where(n[1] > .6, pe, np.where(n[2] < -.6, pe + 1 - (np.abs(x + 1) > 13.4) * (x < 0), pe + 2)))); return li, np.where((n[2] < -.6) & (y < 8) & (y > 2) & (np.abs(x) < 11) & (np.floor(y) % 3 == 0), pe + 3, v)
    B.erbij(c2, q2, kast, 50, PE, 20, .42, tex=kastv); B.erbij(c2, q2, lambda p: doos3(p, (15, 24, -13), (7, 9.5, 1.), .4), 50, OO, 21, .86, tex=lambda p, n, li, v: (li, np.where((n[2] < -.6) & (np.maximum(np.abs(p[0] - 15) / 7, np.abs(p[1] - 24) / 9.5) > .80), oo, np.where(n[2] < -.6, np.where((p[1] + 1) % 4.2 < 2.4, oo + 1, oo + 2), v))))
    # --- het zuurbad: een diepe betonnen bak met een dikke rand; het zuur staat een flink stuk onder de rand en heeft de binnenkant aangevreten
    A, E = O.grond(-14, 57), O.grond(-14, 90); z1, z0 = A[2], E[2]; q3 = z0 / O.f; xl, xr = (-125 - 178) * q3, (100 - 178) * q3; hh = 9.5 * q3; w_ = .62; mid = ((xl + xr) / 2, hh / 2, (z0 + z1) / 2); hf = ((xr - xl) / 2, hh / 2, (z1 - z0) / 2); zp_ = hh * .30
    bak = lambda p: np.maximum(doos3(p, mid, hf, .05), -doos3(p, (mid[0], hh, mid[2]), (hf[0] - w_, hh * .97, hf[2] - w_), .02))
    def bakv(p, n, li):
        x, y, z = p; bin_ = (x < xr - w_ * .7) & (z < z1 - w_ * .7) & (z > z0 + w_ * .7) & (n[1] < .6); boven = (n[1] > .6) & (y > hh * .9); v = np.full(len(li), -1); v = np.where(boven, be + (li < .4) * 2, v); v = np.where((n[2] < -.6) & ~bin_, be + 2 + (y < hh * .25), v); v = np.where((n[0] > .6) & ~bin_, be + 3, v)
        s_ = x / q3; nat = zp_ + q3 * (2.4 + 1.3 * np.sin(s_ * .33) + .9 * np.sin(s_ * .71 + 1)); return li, np.where(bin_ & ~boven, np.where(y < nat - q3 * 1.1, ac + 2, np.where(y < nat, ac + 3, np.where(y > hh * .9, be + 4, be + 3))), v)
    B.D.append(Ding(bak, mid, 16, Mat(be, 5, [.72, .52, .34, .20], tex=bakv), groep=30))
    def zuur(p, n, li):
        x, z = p[0] / q3, (p[2] - z0) / (z1 - z0); v = np.where(z > .86 + .02 * np.sin(x * .28), ac + 3, np.where(z > .70 + .035 * np.sin(x * .17 + 1), ac + 2, ac + 1)); return li, v
    B.D.append(Ding(lambda p: doos3(p, (mid[0], zp_ / 2, mid[2]), (hf[0] - w_ * .8, zp_ / 2, hf[2] - w_ * .8), .01), mid, 14, Mat(ac, 4, tex=zuur), groep=30, rand=False))
    # links: een leiding die is afgebroken; het zuur stroomt eruit in het bad
    zp = 23.; W_ = [np.array([(x - 178) * zp / O.f, O.eh - (y - O.yh) * zp / O.f, zp]) for x, y in ((13, -14), (13, 34))]; qp = zp / O.f; B.D.append(Ding(lambda p: staaf3(p, W_[0], W_[1], 4.6 * qp), (W_[0] + W_[1]) / 2, 8, OO, groep=31)); cf = W_[0] + (W_[1] - W_[0]) * .72; B.D.append(Ding(lambda p: np.maximum(np.hypot(p[0] - cf[0], p[2] - zp) - 7.4 * qp, np.abs(p[1] - cf[1]) - 3 * qp), cf, 12 * qp, OO, groep=131))
    wp, yb = W_[1][0], O.eh - (37 - O.yh) * zp / O.f; B.D.append(Ding(lambda p: np.maximum(np.maximum(np.hypot(p[0] - wp, p[2] - zp) - 6 * qp, np.abs(p[1] - yb - 2.6 * qp) - 2.6 * qp + .35 * qp * np.sin(np.arctan2(p[0] - wp, p[2] - zp) * 5)), -(np.hypot(p[0] - wp, p[2] - zp) - 4 * qp)) * .7, (wp, yb, zp), 9 * qp, OO, groep=32))
    # een kapot tandwiel, half weggezakt in het zuur, en een omgevallen vat naast het bad
    c5, q5 = B.plek(80, 72); kn, sk = np.cos(.22), np.sin(.22)
    def tand(p): u, w, v = p[0], p[1] * kn - p[2] * sk, p[1] * sk + p[2] * kn; r_ = np.hypot(u, w); return np.maximum(np.maximum(r_ - 12. - 1.8 * np.clip(np.cos(np.arctan2(w, u) * 9 + .6) * 3, -1, 1), np.abs(v) - 2.8), 4 - r_) * .6
    def tandv(p, n, li, v):
        u, w = p[0], p[1] * kn - p[2] * sk; r_ = np.hypot(u, w); vo = (p[1] * sk + p[2] * kn) < -2.3; t = np.where(-u * .6 + w * .5 > 3.6, pe, np.where(-u * .6 + w * .5 > -3.5, pe + 1, pe + 2)); t = np.where(np.abs(r_ - 9.) < .75, np.where(-u + w > 0, pe + 3, pe), t); return li, np.where(vo, np.where(r_ < 5.4, oo + (u - w > 0), t), v)
    B.erbij(c5, q5, tand, 20, PE, 36, .40, hoog=3.4, tex=tandv); c3, q4 = B.plek(110, 93)
    def vat(p): return np.maximum(np.maximum(np.hypot(p[1] - 7, p[2]) - 7, np.abs(p[0]) - 10), -np.maximum(np.hypot(p[1] - 7, p[2]) - 5.6, 8.6 - p[0])) * .8
    def vatv(p, n, li, v):
        kop = n[0] > .7; r_ = np.hypot(p[1] - 7, p[2]); hg = p[1] - 7 - p[2] * .5; t = np.where(hg > 3.4, 0, np.where(hg > -2.5, 1, 2)); t = np.where(~kop & (np.abs(np.abs(p[0]) - 3.4) < .7), np.maximum(t - 1, 0), t); t = np.where(~kop & (np.abs(np.abs(p[0]) - 2.0) < .7), np.minimum(t + 1, 2), t); return li, np.where(kop, np.where(r_ > 5.5, oo, np.where(p[1] < 5.4, ac + 1, k_)), oo + t)
    B.erbij(c3, q4, vat, 24, OO, 35, .75, tex=vatv)
    r = reken(O, B.D, 125.); vl = r['idn'] == -2; m = vl & (r['sch'] < .5)
    # vloer: grote platen met voegen naar het verdwijnpunt, een goot met een rooster en een paar barsten; heel in de verte lost de vloer op in de nevel
    X, Z = r['p'][0], r['p'][2]; b[vl & (Z > 84)] = ne; b[vl & (Z > 52) & (Z <= 84)] = ne + 1; b[m & (Z <= 52)] = be + 3
    v_ = np.zeros((H, W), bool); na = lambda x: [(178 + (x - 178) * (y - 27) / 84, y) for y in (44, 111)]
    for x in (-420, -250, -110, 20, 330, 470, 640): v_ |= lijn(na(x))
    for y in (51, 59, 72, 95): v_ |= lijn([(0, y), (255, y)])
    v_ &= vl; b[v_] = np.where(m, be + 4, be + 3)[v_]; q_ = vl & neer(v_) & ~v_ & ~m & (yy > 58); b[q_] = be + 1
    g0, g1 = [178 + (x - 178) * (yy - 27) / 84 for x in (132, 176)]; go = vl & (xx + .5 > g0) & (xx + .5 < g1) & (yy > 80); dz = 210 * 4 / np.maximum(yy + .5 - 27, 1); st_ = (dz * 2.2) % 1 < .42; b[go] = np.where(st_, be + 4, be + 2)[go]; rd = vl & (yy > 80) & ((np.abs(xx + .5 - g0) < .9) | (np.abs(xx + .5 - g1) < .9)); b[rd] = be + 1
    for pts in (((205, 98), (199, 96), (196, 93)), ((214, 105), (222, 107), (227, 105))): l_ = lijn(pts) & vl; b[l_] = be + 3; q_ = neer(l_) & vl & ~l_; b[q_] = be + 1
    zet(b, r, B.D, k_, 6)
    # weerschijn van het zuur op de wand erboven: zachte groene golven, onderin het sterkst
    for g_ in (8,):                                                                              # gaatjes in de bocht van de leiding dichten
        m_ = np.isin(r['idn'], [i for i, d_ in enumerate(B.D) if d_.groep == g_]); d2 = m_ | BU(m_); c_ = d2 & ~BU(~d2) & ~m_ & (r['idn'] < 0); b[c_] = oo + 2
    wm = r['idn'] == 0; b[wm] = schoon(b.copy(), wm, 5)[wm]
    dm = [T((198, 212, 170)), ne]; gw = T((146, 154, 112)); wn = (r['idn'] == 0) & (xx < 58) & (yy > 24)
    for y0, d_ in ((49.5, 3.2),): u = yy - y0 + xx * (.12 if y0 > 45 else .06) + 1.5 * np.sin(xx * .24 + y0) + .8 * np.sin(xx * .55 + y0 * 2); q_ = wn & (np.abs(u) < d_ * (1 + .35 * np.sin(xx * .31 + y0)) * np.clip((62 - xx) / 40, .2, 1)); q1 = q_ & (b == be + 1); q2 = q_ & (b == be + 2); b[q1] = dm[0]; b[q2] = gw
    # het zuur: dikke druipers aan de binnenrand, een donkere rand om het tandwiel, golflijntjes
    zv = (r['idn'] >= 0) & np.isin(b, (ac + 1, ac + 2)) & (yy > 54) & (yy < 78) & (xx < 118)
    met = BU((r['idn'] >= 0) & np.isin(b, (pe, pe + 1, pe + 2, pe + 3, oo, oo + 1, k_)) & (yy > 60) & (yy < 73) & (xx > 60) & (xx < 100)) & zv & (yy > 64); b[met] = ac + 2; q_ = neer(met) & zv & (xx % 11 > 3); b[q_] = ac
    glinsters(s, b, zv, gl, ((34, 66, 7), (66, 74, 7), (98, 66, 7), (24, 74, 8), (52, 63, 6), (90, 74, 6)))
    # in het patrijsglas: gloeiende staven in blauw koelwater
    gm = (b == km + 1) & (yy > 14) & (yy < 46) & (xx > 100) & (xx < 145); ys, xs = np.nonzero(gm); X0, Y0, RG = xs.mean(), ys.mean(), (np.ptp(xs) + 1) / 2; b[gm] = km; di = ell(X0, Y0, RG, RG * 1.1); b[gm & (di > .80)] = pe + 2; b[gm & (di > .80) & ((xx - X0) + (yy - Y0) > 0)] = km
    for j, y in ((-4, 1), (0, 0), (4, 1)): q_ = gm & (np.abs(xx - round(X0) - j) < 1.6) & (yy > Y0 - 5 + y) & (yy < Y0 + 6 - y); b[q_] = ko; b[q_ & (xx == round(X0) + j + 1)] = ko + 1
    q_ = gm & lijn([(X0 - 5, Y0 - 4), (X0 - 2, Y0 - 6)]); b[q_] = be
    # in de kast: losse bedrading
    kb = (b == be + 4) & (xx > 208) & (yy < 52) & (yy > 24)
    for pts, c_ in ((((215, 25), (216, 33), (220, 38), (218, 45)), oo), (((219, 25), (219, 32), (223, 36), (222, 42)), pe)):
        l_ = lijn(boog(pts, 6)); q_ = l_ & kb; b[q_] = c_; q_ = np.roll(l_, 1, 1) & kb & ~l_; b[q_] = c_ + 2 - (c_ == pe)
    s.kl = dict(dm=dm, zv=zv, k_=k_, be=be, pe=pe, ac=ac, oo=oo, ko=ko, km=km, gl=gl, ne=ne, gw=gw, r=r, vl=vl)
    for p_ in (FOE, ME): podium(b, p_, be, (oo,), k_, 6, be + 3)
    # plas gelekt zuur: een donkere natte rand, een bolle zuurrand, een lichter hart en een glans van het licht
    for x, y, a, e, sd in ((131, 98, 15, 4., 1), (148, 103.5, 5, 1.6, 2)):
        ho = np.arctan2((yy - y) / e, dx_(x) / a); f = ell(x, y, a, e) / (1 + .10 * np.sin(ho * 3 + sd) + .07 * np.sin(ho * 5 + 2)); vv = vl | (yy > 90) & np.isin(b, (be + 1, be + 2, be + 3, be + 4))
        b[(f < 1.16) & vv & (b != k_)] = be + 4; q_ = (f < 1) & vv; b[q_] = ac + 3; b[q_ & neer(f < .97)] = ac + 2; k2 = np.hypot(dx_(x) / a, (yy - y - .4) / e); b[(f < .78) & vv] = ac + 1; b[(k2 < .62) & (k2 > .40) & (dx_(x) < -a * .12) & (yy < y) & vv & (a > 8)] = ac
        if a > 8: q_ = (np.hypot(dx_(x - a * .55) / 1.7, yy - y + 1) < 1) & vv; b[q_] = ac
    b[b == ne + 2] = pe + 1; return s                                                             # de donkerste neveltint is dezelfde als de verf


def facility():
    s = _facility(); K = s.kl; b = s.img; leeg = b.copy(); ac, k_, oo, be, gl, r = K['ac'], K['k_'], K['oo'], K['be'], K['gl'], K['r']; zuur = K['zv'] & np.isin(leeg, (ac, ac + 1, ac + 2, gl, gl + 1))
    wo_ = 39                                                                                     # het zuur stroomt uit de afgebroken leiding: strengen die zakken, en een kolkje waar het neerkomt
    def straal(i, f):
        for x, t in ((10, 2), (11, 1), (12, 1), (13, 0), (14, 1), (15, 2)):
            for y in range(wo_, 66):
                u = (y - f * 3 + (0, 5, 9, 2, 7, 3)[x - 10]) % 12
                if y > wo_ + 3 or x in (11, 12, 13, 14): i[y, x] = ac + (min(t + 1, 2) if u < 4 else t)
        i[65, 9:17] = ac; d = ell(13, 66, 5.4 + f * 1.1, 1.9 + f * .35); rg = (np.abs(d - .9) < .16) & zuur; i[rg] = ac if f < 3 else ac + 2; i[66, 11:16] = ac; return i
    F = [straal(leeg.copy(), f) for f in range(4)]; b[:] = F[0]; basis = b.copy()
    def damp(vak, rij):                                                                          # damp: bolle wolkjes die opstijgen, uitdijen en oplossen; boven de rand van het vak zijn ze weg
        X, Y, B_, HH = vak; o = []; dm = s.kl['dm']
        for f in range(8):
            i = basis.copy()
            for x0, ps, sc in rij:
                t = (f / 8 + ps) % 1; y = Y + HH - 4 - t * (HH - 8); x = x0 + 2.4 * np.sin(t * 5 + x0); g = np.sin(np.pi * min(1, t * 1.15 + .08)) ** .8 * sc; plek = (xx > X) & (xx < X + B_ - 1) & (yy > Y) & (yy < Y + HH - 1) & ~((xx > 5) & (xx < 20)) & (r['idn'] != 36)
                for T_, k, o_ in ((1, 1., 0), (0, .62, -.28)): q = ((ell(x + o_ * 3 * g, y + o_ * 3 * g, 4.2 * g * k + .2, 3.4 * g * k + .2) < 1) | (ell(x + 3.4 * g + o_ * 2, y + 1.6 * g + o_ * 2, 2.9 * g * k + .2, 2.3 * g * k + .2) < 1)) & plek; i[q] = dm[1 if T_ else 0]
            o.append(i)
        return o
    V1, V2 = (24, 32, 24, 32), (48, 24, 24, 32); D1 = damp(V1, ((34, .1, .9), (38, .6, 1.05))); D2 = damp(V2, ((58, .35, 1.), (62, .85, .85)))
    for (X, Y, B_, HH), G in ((V1, D1), (V2, D2)): b[Y:Y + HH, X:X + B_] = G[0][Y:Y + HH, X:X + B_]
    basis2 = b.copy()
    def bel(x, y):                                                                               # een zuurbel zwelt op, wordt een glanzende koepel en knapt
        o = [basis2]
        for r_ in (1.6, 2.8, 4.2, 4.6):
            i = basis2.copy(); m = (np.hypot(xx - x, (yy - y) * 1.05) < r_) & (yy <= y + 1); i[m] = ac + 1; i[m & (np.hypot(xx - x + r_ * .25, yy - y + r_ * .3) > r_ * .82)] = ac + 2; i[m & ~neer(m) & (xx <= x)] = ac; i[m & (np.hypot(xx - x + r_ * .4, yy - y + r_ * .5) < max(.8, r_ * .28))] = ac; i[y + 2, x - int(r_):x + int(r_) + 1] = ac + 2; o.append(i)
        for a_ in (5.4, 7.): i = basis2.copy(); rg = (np.abs(ell(x, y + 1, a_, a_ * .34) - .88) < .14) & zuur; i[rg] = ac if a_ < 6 else ac + 2; o.append(i)
        return o
    s.film((0, 32, 24, 40), F, 6); s.film(V1, D1, 16); s.film(V2, D2, 19, fase=50)
    s.film((40, 64, 24, 16), bel(51, 72), 9, wacht=90); s.film((88, 56, 24, 16), bel(103, 63), 9, wacht=150, fase=80)
    o = [basis2]                                                                                 # af en toe een vonk uit de losse bedrading
    for f in range(5):
        i = basis2.copy(); x, y = 219, 43
        if f < 2: n = (2, 3)[f]; i[y - n:y + n + 1, x] = oo; i[y, x - n:x + n + 1] = oo; i[y - 1:y + 2, x - 1:x + 2] = oo; i[y, x] = be
        for vx, vy in ((-1.2, -1.2), (1.2, -1.6), (-.7, 1.), (1.4, .4)):
            if f: X_, Y_ = int(round(x + vx * f * 1.3)), int(round(y + vy * f * 1.4 + .45 * f * f)); X_, Y_ = max(209, min(230, X_)), min(Y_, 54); i[Y_, X_] = (oo if f < 4 else oo + 1) if leeg[Y_, X_] != k_ else k_
        o.append(i)
    s.film((208, 32, 24, 24), o, 5, wacht=190)
    s.paletten = PALET.get(s.naam); return s



SCENES = [zoutgrot, donderwolken, spooktrein, facility]


NAMEN = dict(zoutgrot='Salt Cave', donderwolken='Cloud Concourse, donderwolken', spooktrein='De rijdende spooktrein', facility='De industriële facility')
VECHTERS = dict(zoutgrot=(('gyarados', 'umbreon'), ('togepi', 'snorlax')), donderwolken=(('charizard', 'lapras'), ('pikachu', 'eevee')), spooktrein=(('gyarados', 'snorlax'), ('togepi', 'umbreon')), facility=(('charizard', 'umbreon'), ('pikachu', 'lapras')))      # groot tegen klein, klein tegen groot
MOMENT = dict(zoutgrot=(40, 90, 150), donderwolken=(30, 70, 125), spooktrein=(20, 45, 110), facility=(40, 70, 200))      # beeldjes (60 per seconde) voor de rij met beweging


def moment(n, F, t=0):
    """het beeld van een scene op beeldje F, zoals de game het toont: banden, kringen en films"""
    import json, base64; from PIL import Image
    d = json.load(open(f'{HIER}/data/{n}.json')); los = lambda q: np.frombuffer(base64.b64decode(q), np.uint8); a = los(d['img']).reshape(-1, W); a = a[t * H if len(a) > H else 0:][:H].copy(); k = np.array(d['kleur'], float)[t]; k0 = k.copy()
    for f in d['films']:
        m = len(f['volgorde']) * f['tempo']; q = (F + f['fase']) % (m + f['wacht']); i = f['volgorde'][q // f['tempo']] if q < m else f['volgorde'][0]; x, y, b, h = f['vak']; a[y:y + h, x:x + b] = los(f['beelden'].get(str(t), f['beelden']['0'])[i]).reshape(h, b)
    for r, te in d['kring']:
        for i, c in enumerate(r): u = (F % te) / te if d['zacht'] and te >= 8 else 0; k[c] = k0[r[(i + F // te) % len(r)]] * (1 - u) + k0[r[(i + F // te + 1) % len(r)]] * u
    im = k[a]; m = a == 0; im[m] = np.array(d['verloop'][t], float)[np.nonzero(m)[0]]; bd = d['banden'] + [[H, 0, 0]]
    for (l, sp, _), (e, _, _) in zip(bd, bd[1:]): im[l:e] = np.roll(im[l:e], -((F * sp) >> 4), 1)
    return Image.fromarray(im[:, :240].astype(np.uint8))


def vel():
    """per scene drie rijen op 3x: dag, avond, nacht; drie momenten van de beweging; het gevechtsscherm met een grote en een kleine tegenstander en 's nachts"""
    from PIL import Image, ImageDraw, ImageFont
    from finale_poison import gevecht
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); hg = 30 + 3 * 342 + 2; v = Image.new('RGB', (3 * 728 + 8, len(SCENES) * hg + 6), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, f in enumerate(SCENES):
        n = f.__name__; b = [Image.open(f'{HIER}/beeld/{n}_{t}.png').convert('RGB') for t in ('dag', 'avond', 'nacht')]; (a, p), (c, q) = VECHTERS[n]; d.text((8, i * hg + 5), f'{NAMEN[n]} ({n}): dag, avond, nacht; drie momenten van de beweging; het gevechtsscherm', (240, 240, 240), ft)
        for k, im in enumerate(b + [moment(n, F) for F in MOMENT[n]] + [gevecht(b[0], a, p), gevecht(b[0], c, q), gevecht(b[2], a, p)]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, i * hg + 30 + k // 3 * 342))
    v.save(f'{HIER}/vel_g3_plan.png')


if __name__ == '__main__':
    import bouw
    sys.argv = ['bouw.py', 'g3_plan', *sys.argv[1:]]; bouw.main(); vel()
