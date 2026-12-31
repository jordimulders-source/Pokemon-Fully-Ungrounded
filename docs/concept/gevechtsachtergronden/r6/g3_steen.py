"""Ronde 6, reeks 3, groep steen: Luna Seca (kratervallei), Mesa Perdida (tafelberg), Machu Pikachu (league) en Placeholder Town (glitchcity).
Gebouwen, schotel, meteoriet, trappen en blokken zijn driedimensionaal gebouwd en per pixel doorgerekend (camera, licht van linksboven, slagschaduw) en
daarna teruggebracht tot vaste tinten per materiaal. Gebruik: python3 bouw.py g3_steen [scene]; daarna python3 g3_steen.py voor het vel met het gevechtsscherm."""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from gevechtsachtergronden import Scene, schijf, heel, wn, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, omtrek, gelaagd, hemel, WEG
from droom import kls, ell, tint, trossen, plaat, boomkroon, buis2, kei2, sprietjes, pluis, ronding, LW
from grot import rotsblok, massa, tapijt
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, veel, afstand, schoon


# ================================================================ gereedschap
def start(naam, helling, schaduw):
    s = Scene(naam); s.zacht = True; s.schaduw = schaduw; s.helling = helling; s.img[:] = L; s.deeltjes = WEG; s.banden = [(0, 0, 0)]
    return s


def norm(v): v = np.array(v, float); return v / np.linalg.norm(v)
SOL = norm([-.55, .68, -.48])
KX = (np.arange(W) + 8) % W - 8                                             # kolom 248-255 ligt links van 0


class Oog:
    """camera: eh = ooghoogte, yh = beeldlijn van de kim, f = brandpunt, cx = kolom recht vooruit"""
    def __init__(o, eh, yh, f, cx=120.): o.eh, o.yh, o.f, o.cx = eh, yh, f, cx
    def grond(o, sx, sy): z = o.f * o.eh / (sy - o.yh); return np.array([(sx - o.cx) * z / o.f, 0., z])
    def scherm(o, x, y, z): return o.cx + o.f * x / z, o.yh + o.f * (o.eh - y) / z


def reken(oog, dingen, verst=160., sol=SOL, grond=True, naad=0):
    """straal door elke pixel (sphere tracing, zelfde aanpak als g3_oud.py). De grond y = 0 is nummer -2. Geeft nummer, punt, normaal, diepte, licht en slagschaduw.
    naad = kolom waar links en rechts van het beeld elkaar raken"""
    kx = (np.arange(W) + naad) % W - naad if naad else KX
    sx = np.tile(kx + .5, H); sy = np.repeat(np.arange(H) + .5, W); ri = np.stack([(sx - oog.cx) / oog.f, -(sy - oog.yh) / oog.f, np.ones(len(sx))]); ri /= np.sqrt((ri ** 2).sum(0)); o = np.array([0, oog.eh, 0.])[:, None]
    tg = np.where(ri[1] < -1e-6, -oog.eh / np.minimum(ri[1], -1e-6), 1e9) if grond else np.full(len(sx), 1e9)
    grens = np.minimum(tg, verst); t = np.full(len(sx), 3.); act = np.ones(len(sx), bool); raak = np.zeros(len(sx), bool)
    for _ in range(150):
        i = np.nonzero(act)[0]
        if not len(i): break
        d = afstand(dingen, o + ri[:, i] * t[i]); hit = d < .008; raak[i[hit]] = True; t[i] += np.where(hit, 0, d * .8); act[i[hit | (t[i] > grens[i])]] = False
    gr = ~raak & (tg < verst); t = np.where(gr, tg, t); p = o + ri * t; _, idn = afstand(dingen, p, True); idn = np.where(raak, idn, np.where(gr, -2, -1)); n = np.zeros_like(p); n[1, gr] = 1
    for i, q in enumerate(dingen):
        m = idn == i
        if m.any():
            for a in range(3): u = np.zeros((3, 1)); u[a] = .03; n[a, m] = q.f(p[:, m] + u) - q.f(p[:, m] - u)
    n /= np.maximum(np.sqrt((n ** 2).sum(0)), 1e-6); dif = np.clip((n * sol[:, None]).sum(0), 0, 1); sch = np.ones(len(sx)); q0 = p + n * .06; s_ = np.full(len(sx), .05); act = (dif > 0) & (idn != -1); wd = [d for d in dingen if d.werp]
    for _ in range(70):
        i = np.nonzero(act)[0]
        if not len(i) or not wd: break
        d = afstand(wd, q0[:, i] + sol[:, None] * s_[i]); sch[i] = np.minimum(sch[i], np.clip(16 * d / s_[i] + .05, 0, 1)); s_[i] += np.clip(d, .05, 1.5); act[i[(d < .004) | (s_[i] > 24)]] = False
    ao = np.ones(len(sx))
    for a, w in ((.2, .34), (.6, .30), (1.3, .2)): ao -= w * np.clip(1 - np.minimum(afstand(dingen, p + n * a), (p + n * a)[1] + 9 * gr + (0 if grond else 999)) / a, 0, 1)
    terug = np.clip((n * np.array([.75, -.25, -.35])[:, None]).sum(0), 0, 1); li = (.26 + .16 * np.clip(n[1], 0, 1) + .10 * terug) * (.35 + .65 * np.clip(ao, 0, 1)) + .60 * dif * np.clip(sch * 1.2 - .1, 0, 1)
    return dict(idn=idn.reshape(H, W), p=p.reshape(3, H, W), n=n.reshape(3, H, W), t=t.reshape(H, W), li=li.reshape(H, W), sch=sch.reshape(H, W))


def zet(b, r, dingen, k_, n=4, kies=None, rand=True):
    """doorgerekende dingen naar vaste tinten, met een omtrek van 1 pixel (k_); kies = welke nummers. Geeft het masker"""
    idn = r['idn']; uit = np.full((H, W), -1)
    for i, d in enumerate(dingen):
        m = idn == i
        if kies is not None and i not in kies or not m.any(): continue
        v, vast = r['li'][m].copy(), np.full(int(m.sum()), -1)
        if d.mat.tex: v, vast = d.mat.tex(r['p'][:, m], r['n'][:, m], v)
        tn = np.zeros(len(v), int)
        for g_ in d.mat.grens: tn += v < g_
        T = np.zeros((H, W), int); T[m] = np.where(vast >= 0, 1000 + vast, d.mat.k + tn); T = schoon(T, m, n); uit[m] = np.where(T >= 1000, T - 1000, T)[m]
    m = uit >= 0; b[m] = uit[m]
    if not rand: return m
    gr = np.array([d.groep if d.groep is not None else i for i, d in enumerate(dingen)] + [-1, -1]); rd = np.array([d.rand for d in dingen] + [False, False]); G, R_ = gr[idn], rd[idn]; diep = np.where(idn < 0, 1e9, r['t']); mg = np.isin(idn, kies) if kies is not None else idn >= 0; ra = np.zeros((H, W), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        rol = lambda a: np.roll(a, (dy, dx), (0, 1)); q = (rol(G) != G) & rol(R_) & rol(mg) & (rol(diep) < diep - .02)
        if dy == 1: q[0] = False
        if dy == -1: q[-1] = False
        q[:, 248 if dx == 1 else 247] = False; ra |= q
    b[ra] = k_; return m | ra


def draai(p, c, h):
    """punt in het eigen assenstelsel van een ding dat om c gedraaid staat"""
    x, z = p[0] - c[0], p[2] - c[2]; cs, sn = np.cos(h), np.sin(h); return np.stack([x * cs - z * sn, p[1] - c[1], x * sn + z * cs])


def metsel(u, v, pu, pv, seed, hoog, lang, zicht=.85, golf=.10, tril=.09):
    """muur van ongelijke stenen: rijen van wisselende hoogte die niet waterpas lopen en stenen van wisselende lengte. Geeft de correctie op het licht: elke steen heeft een lichte
    boven- en linkerrand en een donkere voeg onder en rechts; een deel van de voegen is dichtgelopen. pu, pv = pixelmaat ter plekke langs en dwars"""
    r = np.random.default_rng(seed); n = 60; g = np.r_[-99, np.cumsum(r.uniform(.62, 1.5, n)) * hoog - 2 * hoog]; lg = r.uniform(.75, 1.35, n + 2) * lang; fs = r.random(n + 2) * 7; br = np.cumsum(r.uniform(.5, 1.6, (n + 2, 90)), 1); toon = r.random((n + 2, 90)); weg = r.random((n + 2, 90)); zij = r.random((n + 2, 90))
    w = v + golf * hoog * (np.sin(u / lang * 1.1 + seed) + .6 * np.sin(u / lang * 2.7 + seed * 2)); i = np.clip(np.searchsorted(g, w) - 1, 0, n - 1)
    X = u / lg[i] + 40 + fs[i] + .16 * np.sin(v / hoog * 2.3 + i * 1.7); k = np.zeros(len(u), int); li_, re_ = np.zeros(len(u)), np.zeros(len(u))
    for j in np.unique(i): m = i == j; q = np.clip(np.searchsorted(br[j], X[m]), 1, 88); k[m] = q; li_[m] = (X[m] - br[j][q - 1]) * lg[j]; re_[m] = (br[j][q] - X[m]) * lg[j]
    on, bo = (w - g[i]) / pv, (g[i + 1] - w) / pv; h_px = (g[i + 1] - g[i]) / pv; T = toon[i, k]; uit = np.where(T < .20, -tril, np.where(T > .82, tril, 0)); grote = h_px > 4.2
    uit = np.where((bo < 1.05) & grote & (T > .30), uit + .14, uit); uit = np.where((li_ / pu < 1.05) & grote & (T > .55), uit + .10, uit); uit = np.where((on < 2.1) & (h_px > 6) & (T < .75), uit - .08, uit)
    return np.where((on < 1) & (weg[i, k] < zicht) | (re_ / pu < 1) & (zij[i, k] < zicht), -.26, uit)


def booglengte(u, v, pts):
    """afgelegde weg langs een lijn bij het dichtstbijzijnde punt: zo lopen de stenen van een gebogen muur met de bocht mee"""
    best, uit, tot = np.full(np.shape(u), 1e9), np.zeros(np.shape(u)), 0.
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        ex, ey = bx - ax, by - ay; l_ = np.hypot(ex, ey); t = np.clip(((u - ax) * ex + (v - ay) * ey) / max(l_ * l_, 1e-9), 0, 1); d = np.hypot(u - ax - t * ex, v - ay - t * ey); m = d < best; best = np.where(m, d, best); uit = np.where(m, tot + t * l_, uit); tot += l_
    return uit


def keien(oog, plekken, mat, seed=0):
    """losse rotsblokken: een ronde brok waar vlakken vanaf geslagen zijn. plekken = (x, y van de voet op het scherm, halve breedte, hoogte in pixels)"""
    uit = []
    for i, (sx, sy, w, h) in enumerate(plekken):
        g = oog.grond(sx, sy); q = g[2] / oog.f; w, h = w * q, h * q; r = np.random.default_rng(seed + i * 7 + int(sx)); vl = [norm([np.cos(a), r.uniform(.05, .40), np.sin(a)]) for a in (-2.35 + r.uniform(-.25, .25), -.75 + r.uniform(-.25, .2), 3.0, .35, 1.6)] + [norm([r.uniform(-.30, .0), 1, r.uniform(-.45, -.1)])]; af = r.uniform(.64, .80, 6)
        def f(p, g=g, w=w, h=h, vl=vl, af=af):
            x, y, z = (p[0] - g[0]) / w, (p[1] - h * .42) / (h * .62), (p[2] - g[2]) / w; k = np.sqrt(x * x + y * y + z * z) - 1
            for n, a in zip(vl, af): k = np.maximum(k, x * n[0] + y * n[1] + z * n[2] - a)
            return k * min(w, h * .62) * .85
        uit.append(Ding(f, g + (0, h * .42, 0), max(w, h) * 1.05, mat, groep=700 + seed * 40 + i))
    return uit


def maanstenen(oog, plekken, mat, seed=0):
    """ronde, bultige brokken vol inslagputjes, voor de krater"""
    uit = []
    for i, (sx, sy, w, h) in enumerate(plekken):
        g = oog.grond(sx, sy); q = g[2] / oog.f; w, h = w * q, h * q; r = np.random.default_rng(seed + i * 5); hk = r.uniform(-.5, .5); fs = r.uniform(0, 6.28, 3); pt = [(norm([a + r.uniform(-.1, .1), b_, -.75]), e) for a, b_, e in ((-.42, .30, .30), (.34, -.02, .22), (.10, .74, .24))]
        def f(p, g=g, w=w, h=h, hk=hk, fs=fs, pt=pt):
            x, y, z = (p[0] - g[0]) / w, (p[1] - h * .40) / (h * .60), (p[2] - g[2]) / w; x, y = x * np.cos(hk * .4) - y * np.sin(hk * .4), x * np.sin(hk * .4) + y * np.cos(hk * .4); k = np.sqrt(x * x * 1.0 + y * y + z * z) - .92 - .06 * np.sin(x * 3.1 + fs[0]) * np.sin(y * 3.4 + fs[1]) - .05 * np.sin(z * 3.7 + x * 2 + fs[2])
            for n, e in pt: k = np.maximum(k, e - np.sqrt((x - n[0]) ** 2 + (y - n[1]) ** 2 + (z - n[2]) ** 2))
            return k * min(w, h * .6) * .7
        uit.append(Ding(f, g + (0, h * .42, 0), max(w, h) * 1.15, mat, groep=700 + seed * 40 + i))
    return uit


def laagstenen(oog, plekken, mat, seed=0):
    """platgesleten lagen zandsteen op elkaar, zoals de tafelbergen zelf"""
    uit = []
    for i, (sx, sy, w, h) in enumerate(plekken):
        g = oog.grond(sx, sy); q = g[2] / oog.f; w, h = w * q, h * q; r = np.random.default_rng(seed + i * 9); n = 3 if h / q > 6 else 2; lg = [(r.uniform(-.14, .14), (k + .5) / n, (1. - .20 * k) * r.uniform(.88, 1.), r.uniform(0, 6.28)) for k in range(n)]
        def f(p, g=g, w=w, h=h, lg=lg, n=n):
            d = np.full(p.shape[1], 1e9)
            for dx, y0, a, o in lg:
                x, y, z = p[0] - g[0] - dx * w, p[1] - y0 * h, p[2] - g[2]; hh = np.arctan2(z, x); R = a * w * (1 + .07 * np.sin(hh * 3 + o) + .04 * np.sin(hh * 5 + o * 2)); u, v = np.hypot(x, z) - R + .12 * w, np.abs(y) - h / n * .54 + .10 * h; d = np.minimum(d, np.hypot(np.maximum(u, 0), np.maximum(v, 0)) + np.minimum(np.maximum(u, v), 0) - .10 * min(w, h))
            return d * .75
        uit.append(Ding(f, g + (0, h * .5, 0), max(w, h) * 1.25, mat, groep=700 + seed * 40 + i))
    return uit


def bouwstenen(oog, plekken, mat, seed=0):
    """gehouwen blokken die van een muur zijn gerold: afgesleten ribben, elk anders gedraaid. plekken = (x, y, halve breedte, hoogte, draai, kantel)"""
    uit = []
    for i, (sx, sy, w, h, hk, ka) in enumerate(plekken):
        g = oog.grond(sx, sy); q = g[2] / oog.f; w, h = w * q, h * q
        def lok(p, g=g, h=h, hk=hk, ka=ka): x, y, z = draai(p, g + (0, h * .46, 0), hk); return x * np.cos(ka) - y * np.sin(ka), x * np.sin(ka) + y * np.cos(ka), z
        rn = np.random.default_rng(seed + i * 11); hap = [(sx_ * w * rn.uniform(.75, 1.), h * rn.uniform(.38, .55), sz_ * w * .58 * rn.uniform(.8, 1.), rn.uniform(.18, .32) * h) for sx_, sz_ in ((-1, -1), (1, -1), (1, 1))] + [(rn.uniform(-.4, .4) * w, h * .56, -w * .6, .20 * h)]
        def f(p, w=w, h=h, lok=lok, hap=hap, i=i):
            x, y, z = lok(p); d = doos3((x, y, z), (0, 0, 0), (w * .92, h * .5, w * .58), .13 * h) + .035 * h * np.sin(x / w * 5 + i) * np.sin(y / h * 6 + z / w * 4)
            for a, c_, e, o in hap: d = np.maximum(d, o - np.sqrt((x - a) ** 2 + (y - c_) ** 2 + (z - e) ** 2))
            return d * .7
        uit.append(Ding(f, g + (0, h * .5, 0), max(w, h) * 1.4, mat, groep=700 + seed * 40 + i))
    return uit


def hemellicht(s, plek, zon, maan, tot=48, ster=None):
    """zon overdag en 's avonds, maan 's nachts, elk op een eigen plek en altijd achter het landschap. plek = drie keer (x, y, straal); zon = (kern, gloed), maan = (licht, kraters) uit bestaande kleuren"""
    b = s.img; vr = (b == L) & (yy < tot); s.anders = {}
    for t, (x, y, a) in enumerate(plek):
        i_ = b.copy(); d = np.hypot(dx_(x) - .5, yy - y - .5)
        if t < 2: i_[vr & (d < a + 2.6)] = zon[1]; i_[vr & (d < a)] = zon[0]
        else:
            i_[vr & (d < a)] = maan[0]
            for p_, q_, w_ in ((-.34, -.22, .30), (.36, .34, .26), (.16, -.60, .15), (-.28, .50, .15)): i_[vr & (d < a) & (np.hypot(dx_(x + p_ * a) - .5, yy - y - q_ * a - .5) < w_ * a)] = maan[1]
            for X_, Y in ster or (): i_[Y, X_] = maan[X_ % 3 == 0] if vr[Y, X_] and d[Y, X_] > a + 2 else i_[Y, X_]
        if t: s.anders[t] = i_
        else: s.img = i_


def platenvloer(b, p, m, c, seed, n=11, ringen=(.66,)):
    """ronde vloer van gehouwen platen: twee kringen om een glad midden, met uitgesleten voegen. c = (licht, vlak, voeg)"""
    r = np.random.default_rng(seed); U, V = dx_(p[0]) / p[2], (yy - p[1]) / p[3]; h = np.arctan2(V, U); f = np.hypot(U, V) / (1 + .012 * np.sin(h * 5 + seed)); bn = m & (f < .955); vg = np.zeros((H, W), bool); gat = np.sin(h * 4 + seed * 2) + .8 * np.sin(h * 9 + f * 6 + seed)
    for i, g in enumerate(ringen): k = bn & (f < g); vg |= k & ~np.roll(k, 1, 0) & (gat < 1.0) & (yy < p[1]) | np.roll(k, 1, 0) & ~k & bn & (gat < 1.0) & (yy >= p[1])
    for i, (a, e, aantal) in enumerate(((ringen[0], .955, n),)):
        g = np.linspace(-np.pi, np.pi, aantal + 1)[:-1] + r.uniform(-.13, .13, aantal) + i * .3
        for z in g: vg |= lijn([(p[0] + np.cos(z) * a * p[2], p[1] + np.sin(z) * a * p[3]), (p[0] + np.cos(z + .03) * e * p[2], p[1] + np.sin(z + .03) * e * p[3])]) & bn
    b[vg] = c[2]; q = np.roll(vg, 1, 0) & bn & ~vg; b[q] = c[0]


PALET = {}
PALET['glitchcity'] = [[1, 2, 3, 4, 5, 10, 11, 12, 13, 15, 16, 17, 19, 20], [3, 6, 7, 8, 9, 10, 11, 12, 15, 16, 17, 18, 19, 20], [1, 2, 3, 4, 7, 8, 9, 12, 17, 25, 26, 28, 29, 30], [1, 2, 9, 10, 11, 13, 15, 16, 17, 20, 21, 28, 31, 32]]
PALET['league'] = [[7, 8, 9, 10, 11, 12, 13, 20, 21, 22, 23, 24, 25, 26], [1, 2, 3, 4, 5, 16, 17, 18, 19, 20, 24, 25, 30, 32], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 24, 27, 28, 31], [1, 2, 3, 4, 5, 10, 11, 12, 13, 14, 27, 28, 29, 31]]
PALET['kratervallei'] = [[7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 22, 23], [1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20, 21, 24, 25], [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 15, 33, 34], [1, 2, 3, 7, 8, 24, 25, 26, 27, 28, 29, 30, 35, 36]]
PALET['tafelberg'] = [[1, 2, 3, 4, 7, 10, 11, 12, 15, 16, 17, 18, 19, 20], [10, 15, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 32], [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 23], [5, 10, 11, 12, 13, 14, 15, 16, 17, 23, 24, 25, 26, 32]]





# ================================================================ 1. Luna Seca: op de bodem van een droge krater, met de meteoriet in het midden en de schotel aan de rand
def kratervallei():
    s = start('kratervallei', [(0, (118, 142, 206), (70, 44, 112), (10, 10, 44)), (20, (190, 188, 222), (206, 92, 122), (34, 30, 84)), (40, (250, 222, 212), (255, 186, 132), (84, 68, 132)), (48, (252, 230, 216), (255, 206, 144), (98, 80, 144)),
                               (49, (232, 208, 212), (240, 160, 138), (104, 90, 148)), (72, (220, 196, 206), (222, 140, 136), (88, 76, 136)), (111, (202, 174, 192), (182, 104, 126), (62, 54, 112))], [(158, 124, 152), (128, 66, 104), (40, 34, 84)])
    b = s.img; O = Oog(6., 14., 250.)
    ro = kls(s, [(244, 212, 212), (216, 170, 184), (180, 132, 156), (142, 98, 130), (106, 72, 110), (70, 46, 84)], [(255, 214, 168), (244, 158, 136), (206, 112, 122), (158, 76, 108), (112, 50, 92), (68, 30, 70)], [(170, 160, 212), (124, 114, 176), (92, 82, 146), (66, 58, 118), (46, 40, 94), (26, 22, 64)])
    k_ = s.k([(52, 34, 66)], [(50, 22, 56)], [(16, 14, 46)])
    sg = s.k([(170, 138, 164)], [(150, 80, 112)], [(50, 44, 98)]); li_ = ro
    # kraterwand rondom: in het midden ver weg en laag, naar de zijkanten hoog en dichtbij. Twee trappen met een richel ertussen; uitlopers hebben een zonkant (links) en een schaduwkant (rechts)
    X = np.arange(W); e = (1 - np.cos(2 * np.pi * (X - 124) / W)) / 2; r = np.random.default_rng(4)
    knik = np.interp(X, np.arange(0, W + 1, 8), np.r_[(q := r.uniform(-1.9, 1.9, 32)), q[0]])
    kam = np.round(25 - 34 * e ** 1.1 + 1.6 * np.sin(X * 2 * np.pi / 64 + 1) + knik); voet = np.round(48.5 + 5.5 * e ** 1.3 + .8 * np.sin(X * 2 * np.pi / 51.2))
    richel = np.round(kam + (voet - kam) * (.47 + .04 * np.sin(X * 2 * np.pi / 85.3 + 1)) + np.roll(knik, 11) * .4)
    v = (yy - kam[None]) / (voet - kam)[None] * 60
    RO = [ro + q for q in range(6)]; W2 = lambda a, x: np.interp(x % W, X, a)
    def rij(gr, y0, y1, uit, dik, seed, kaart, plat=3.):
        """rij rotsmassa's naast elkaar; gr = grenzen, de verste (midden) eerst. Elke massa loopt naar onderen iets breder uit"""
        n = len(gr) - 1; volg = sorted(range(n), key=lambda q: abs(((gr[q] + gr[q + 1]) / 2 - 124 + 128) % 256 - 128))
        for q in volg:
            a, c = gr[q], gr[q + 1]; m = (a + c) / 2; w = c - a; rn = np.random.default_rng(seed + q); ex = np.linspace(a - .5, c + .5, 7)
            kop = [(x, W2(y0, x) + (plat if z in (0, 6) else 0) + rn.uniform(-.8, .8)) for z, x in enumerate(ex)]; ho = W2(y1, m) - W2(y0, m)
            vt = [(x + np.sign(x - m) * uit * w * .1, W2(y1, x) + 1) for x in ex[::-1]]; zijr = [(c + uit * w * .05 + rn.uniform(-1, 1), W2(y0, c) + ho * .55)]; zijl = [(a - uit * w * .05 + rn.uniform(-1, 1), W2(y0, a) + ho * .55)]
            M, t = massa(kop + zijr + vt + zijl, seed + q * 3, dik=dik(m), bol=1.5, barst=1 if w > 22 else 0, draai=.30 * np.sin(2 * np.pi * (m - 124) / W) * -1); tapijt(s, M, t, kaart)
    dk = lambda m: 5.5 + 6 * (1 - np.cos(2 * np.pi * (m - 124) / W)) / 2
    b[(yy > kam[None] + 5) & (yy < voet[None])] = ro + 4                                             # wat achter de spleten ligt
    rij([19, 36, 57, 79, 101, 114, 134, 146, 171, 190, 226, 252, 275], kam, richel + 2, 0, dk, 60, RO)
    b[(np.abs(yy - richel[None] - 1.) < 1.6)] = ro + 4
    rij([33, 50, 68, 90, 106, 121, 129, 147, 160, 183, 207, 243, 264, 289], richel + 1, voet, 1, dk, 90, RO, 1.5)
    b[(yy > voet[None]) & (yy < voet[None] + 2.5 + .8 * np.sin(xx * .21))] = sg; b[yy > voet[None] + 2.5 + .8 * np.sin(xx * .21)] = L
    # de meteoriet in zijn kuil: een ronde, pokdalige bol met een opgeworpen rand van puin eromheen
    mt = O.grond(125, 50.5); KU = [(-1.0, 1.5, -1.0, .62), (.75, 1.1, -1.65, .55), (-.55, .1, -2.0, .50), (1.55, 1.75, -.6, .42), (.1, 2.05, -.6, .40), (-1.75, .3, -1.05, .42), (1.7, .1, -1.3, .40)]
    def steen_(p):
        q = [p[k] - mt[k] - (0, 1.75, 0)[k] for k in range(3)]; d = np.sqrt(q[0] ** 2 * .92 + q[1] ** 2 * 1.08 + q[2] ** 2) - 2.25 - .07 * np.sin(q[0] * 2.3 + 1) * np.sin(q[1] * 2.6) - .05 * np.sin(q[2] * 3 + q[0] * 2)
        for x, y, z, w in KU: d = np.maximum(d, -(np.sqrt((q[0] - x * 1.12) ** 2 + (q[1] - y * 1.12) ** 2 + (q[2] - z * 1.12) ** 2) - w))
        return d * .8
    mc = kls(s, [(196, 148, 164), (148, 100, 128), (106, 68, 104), (72, 44, 82), (44, 26, 60)], [(240, 150, 132), (186, 92, 112), (130, 58, 96), (84, 36, 76), (48, 20, 54)], [(128, 112, 172), (90, 74, 138), (62, 48, 110), (40, 30, 82), (20, 16, 50)])
    gl = s.k([(255, 226, 248), (255, 142, 222), (240, 82, 188), (255, 142, 222)], [(255, 226, 214), (255, 176, 190), (240, 118, 160), (255, 176, 190)], [(255, 226, 255), (255, 160, 244), (206, 96, 218), (255, 160, 244)]); s.kring(gl, 4, 32)
    def barst(p, n, li):
        q = p - mt[:, None]; y, x = q[1], q[0]; px = p[2] / O.f; g = np.minimum(np.abs(y - 1.15 - .42 * np.sin(x * 2.4 + .6) - .16 * np.sin(x * 6.1)) + 9 * (np.abs(x - .15) > 1.35), np.abs(x - .55 - .30 * np.sin(y * 3.1)) + 9 * ((y > 1.05) | (y < .2)))
        g = np.minimum(g, np.abs(x + .75 + .25 * np.sin(y * 3.7 + 1)) + 9 * ((y > 2.0) | (y < 1.0))); rand = (g < px * 1.75) & (n[2] < 0); return li, np.where((g < px * .72) & (n[2] < 0), gl + ((x * 1.6 + 40).astype(int) % 4), np.where(rand, mc + 4, -1))
    ME_ = [Ding(steen_, mt + (0, 1.75, 0), 3., Mat(mc, 5, [.70, .50, .34, .20], tex=barst))]
    # de schotel: holle schaal van platen op een voet, met een ontvanger aan drie stangen; hij draait langzaam
    cr = kls(s, [(255, 250, 232), (238, 224, 196), (208, 184, 168), (160, 132, 146)], [(255, 236, 188), (255, 196, 146), (220, 136, 126), (150, 80, 108)], [(196, 202, 238), (146, 150, 204), (104, 104, 166), (66, 62, 122)])
    rd = kls(s, [(240, 88, 80), (164, 44, 72)], [(248, 92, 72), (150, 34, 70)], [(255, 92, 92), (150, 40, 84)])
    sv = O.grond(221, 53.5)
    def schotel(az):
        a = norm([np.sin(az) * .82, .58, -np.cos(az) * .82]); m = sv + (0, 4.0, 0); R = 3.3; c = m + a * R; op_ = norm(np.cross(a, [0, 1, 0])); om = np.cross(op_, a)
        def schaal(p):
            q = p - c[:, None]; l_ = np.sqrt((q ** 2).sum(0)); return np.maximum(np.abs(l_ - R) - .11, (q * a[:, None]).sum(0) + R * .42) * .9
        def tx(p, n, li):
            q = p - c[:, None]; u, w, z = (q * op_[:, None]).sum(0), (q * om[:, None]).sum(0), (q * a[:, None]).sum(0); ho = np.arctan2(w, u); rr = np.hypot(u, w); px = p[2] / O.f; binnen = (n * a[:, None]).sum(0) > .1; rm = R * .9075
            nd = np.abs(((ho / (np.pi / 4) + .5) % 1) - .5) * (np.pi / 4) * rr < px * .62; d = p - m[:, None]; ln = (d[0] * .62 - d[1] * .72) / rm                    # holle schaal: linksboven in de schaduw van de rand, rechtsonder vol in het licht
            tn = np.where(ln > .36, 0, np.where(ln > -.30, 1, 2)); tn = np.where(nd & (rr > .5) & (rr < rm * .93), tn + 1, tn); tn = np.where(rr > rm * .94, 0, tn); return li - .05, np.where(binnen, cr + tn, -1)
        f0 = m + a * 2.5
        def stang(p):
            d = np.full(p.shape[1], 9.)
            for h in (.5, 2.6, 4.7): e = c - a * R * .42 + (op_ * np.cos(h) + om * np.sin(h)) * R * .86; d = np.minimum(d, staaf3(p, e, f0, .07))
            return d
        def voet_(p):
            q = (p[0] - sv[0], p[1], p[2] - sv[2]); return np.minimum(np.minimum(staaf3(p, sv, m - a * .75, .62, .46), doos3(q, (0, .25, 0), (1.35, .3, 1.0), .1)), staaf3(p, m - a * 1.0, m - a * .72, .55))
        return [Ding(voet_, sv + (0, 2, 0), 3.4, Mat(cr, 4, [.60, .40, .26])), Ding(schaal, c, R + .4, Mat(cr, 4, [.72, .50, .32], tex=tx)), Ding(stang, m + a * 1.4, 3.6, Mat(k_, 1), rand=False), Ding(lambda p: doos3(p, f0, (.26, .26, .26), .08), f0, .6, Mat(rd, 2, [.45]))]
    hk = np.arctan2((yy - 51) * 3.6, dx_(125)); wl = ell(125, 51.4, 27, 6.0) / (1 + .05 * np.sin(hk * 5 + 1) + .04 * np.sin(hk * 9)); kl_ = ell(125, 50.4, 19, 3.4) / (1 + .04 * np.sin(hk * 7))
    def kuil(d):
        """opgeworpen krater om de meteoriet: buitenhelling met licht links en schaduw rechts, een lichte rand en een donkere kuil"""
        u = dx_(125) / 27; m = wl < 1; q = np.roll(np.roll(m, 1, 0), 3, 1) & ~m & (yy > 49); d[q] = sg; d[m] = np.where(u + .12 * np.sin(yy * 1.3) < -.10, ro + 1, np.where(u < .55, ro + 2, ro + 3))[m]; d[m & (kl_ < 1.22)] = ro; d[m & (kl_ < 1.22) & (u > .45)] = ro + 1; k = kl_ < 1; d[k] = ro + 5; d[k & (yy < 50) & (u > .1)] = ro + 4
        for x, l_ in ((108, 3), (118, 4), (131, 3), (139, 3)): q = lijn([(x, 53.5), (x + (x - 125) * .08, 53.5 + l_)]) & m & (kl_ > 1.22); d[q] = ro + 3; d[np.roll(q, -1, 1) & m & (kl_ > 1.22) & ~q] = ro
    def ding3(az, doel):
        D = ME_ + schotel(az); r = reken(O, D, naad=0); g_ = r['idn'] == -2; q = g_ & (r['sch'] < .5) & (yy > voet[None]) & (doel == L); doel[q] = sg; kuil(doel); oud = doel.copy(); zet(doel, r, D, k_, 3); lip = (wl < 1) & (yy > 50.6) & (kl_ >= 1); doel[lip] = oud[lip]
    # bodem: een lichter pad van voren naar de meteoriet, kuilen in groepjes, en kiezels
    c = np.array(boog([(124, 56), (117, 61), (106, 68), (101, 78), (107, 90), (118, 101), (124, 114)], 40)); br = lambda y: 2.4 + (y - 54) * .125; best = np.full((H, W), 9.)
    for x, y in c: best = np.minimum(best, np.hypot(dx_(x) / (br(y) * 1.35), (yy - y) / (br(y) * .7)))
    pad = (best + .05 * np.sin(xx * .31 + yy * .2) + .05 * np.sin(xx * .17 - yy * .5) < 1) & (yy >= 56) & (b == L); pa = s.k([(238, 220, 222)], [(252, 184, 150)], [(124, 110, 170)])
    b[pad] = pa; q = pad & ~np.roll(pad, 1, 0); b[q] = sg; q = np.roll(pad, 1, 0) & ~pad & (b == L) & (yy > 50); b[q] = li_
    def krater(x, y, a, d=.34):
        """kuil: de wand linksboven ligt in de schaduw, de wand rechtsonder vangt licht, met een opgeworpen rand"""
        e = a * d; h = np.arctan2((yy - y) / e, dx_(x) / a); g = 1 + .05 * np.sin(h * 4 + x) + .03 * np.sin(h * 7 + y); f = ell(x, y, a, e) / g; vr = np.isin(b, (L, pa, sg, li_)); ra = (f < 1.28) & vr; u = -(dx_(x) / a * .55 + (yy - y) / e * .75)
        b[(ell(x + a * .20, y + e * .30, a * 1.25, e * 1.25) < 1) & vr & (f > 1)] = sg; b[ra] = np.where(u > -.35, li_, ro + 1)[ra]; k = (f < 1) & vr; f2 = ell(x + a * .20, y + e * .28, a * .86, e * .80) / g; b[k] = ro + 3; b[k & (f2 < 1)] = ro + 2; b[k & (f2 < 1) & (u < -.52)] = ro + 1; b[k & ~np.roll(k, 1, 0)] = ro + 4
    for q in ((42, 61, 11), (62, 58.6, 5), (80, 62, 7), (12, 104, 12), (149, 96, 10), (168, 105, 7), (208, 94, 13), (186, 99, 5), (236, 103, 8), (84, 90, 5)): krater(*q)
    # kristalpluimen van de kaart: waaiers van spitse kristallen, de buitenste achteraan
    kc = kls(s, [(248, 254, 255), (194, 222, 240), (134, 170, 208), (86, 112, 164), (56, 66, 116)], [(255, 236, 214), (246, 184, 178), (190, 126, 164), (124, 78, 140), (72, 42, 98)], [(220, 246, 255), (134, 190, 246), (82, 130, 208), (50, 80, 156), (26, 36, 94)])
    fo = s.k([(248, 254, 255), (194, 222, 240), (194, 222, 240)], [(255, 236, 214), (246, 184, 178), (246, 184, 178)], [(240, 252, 255), (134, 190, 246), (134, 190, 246)]); s.kring(fo, 3, 38)
    def pluim(x, y, h, n=5):
        """waaier van kristallen: elk kristal is een zuil met een licht linkervlak, een donker rechtervlak en een schuin geslepen punt"""
        b[(ell(x + h * .45, y + .3, h * .95, max(1.5, h * .16)) < 1) & (b != k_)] = sg
        for i, u in enumerate(sorted(np.linspace(-1, 1, n), key=lambda q: (-abs(q), q))):
            l_ = h * (1 - .46 * abs(u) ** 1.2) * (1 if i % 2 else .94); a = u * .92; w = max(1.3, h * (.17 if abs(u) < .3 else .14)); bx, by = x + u * h * .34, y - .5 - h * .06 * (1 - abs(u)); as_ = (np.sin(a), -np.cos(a)); dw = (np.cos(a), np.sin(a)); P = lambda f, z: (bx + as_[0] * l_ * f + dw[0] * w * z, by + as_[1] * l_ * f + dw[1] * w * z)
            m = vlak([P(-.05, -.8), P(.68, -1), P(1, -.1), P(.74, 1), P(-.05, .8)]) & (yy <= y); z = ((xx - bx) * dw[0] + (yy - by) * dw[1]) / w; f = ((xx - bx) * as_[0] + (yy - by) * as_[1]) / l_; d = 0 if u < .4 else 1
            t = np.where(z < -.15, 1, 2) + d; t = np.where((f > .70) & (z < .1), 0, t); t = np.where((f > .74) & (z >= .1), 1 + d, t); t = np.where(f < .16, np.minimum(t + 1, 4), t); b[m] = (kc + np.clip(t, 0, 4))[m]
            q = np.roll(m, 1, 1) & ~m & (yy <= y); b[q] = kc + 4 if h > 9 else kc + 3
            if h > 9 and abs(u) < .6: X, Y = P(.80, -.35); q = m & (np.abs(z + .15) < .6 / w) & (f > .16) & (f < .70); b[q] = fo + i % 3
    for x, y, h, n in ((23, 78, 17, 5), (7, 87, 14, 5), (104, 96, 11, 5), (243, 91, 12, 5)): pluim(x, y, h, n)
    # de ingang van de grot, onder aan de wand
    for a, h, c_ in ((6.5, 12, ro), (5, 10.4, ro + 4), (4, 9.4, k_)): m = (np.abs(dx_(87)) < a) & (yy > 49.6 - h + a) & (yy < 50) | (np.hypot(dx_(87), yy - 49.6 + h - a) < a); b[m] = c_
    b[(np.abs(dx_(87)) < 6.5) & (yy == 49)] = sg; m = (np.abs(dx_(92.4)) < 1.2) & (yy > 41) & (yy < 49); b[m] = ro + 2
    # keien van de kaart
    KE = maanstenen(O, KP := ((10, 58, 8, 9), (190, 52.6, 6, 6.5), (51, 74, 7, 7), (126, 104, 9.5, 11), (141, 107, 4, 4), (32, 97, 5, 5.5), (231, 91, 5, 5)), Mat(ro, 6, [.84, .62, .44, .32, .18]), 3); r = reken(O, KE)
    for x, y, w, h in KP: b[(ell(x + w * .55, y + .6, w * 1.25, max(1.4, h * .17)) < 1) & np.isin(b, (L, pa, ro, li_))] = sg
    q = (r['idn'] == -2) & (r['sch'] < .5) & np.isin(b, (L, pa, ro)) & (yy > 52); b[q] = sg; zet(b, r, KE, k_, 3)
    zonder = b.copy(); ding3(-.75, b)
    # strijdplekken: zelf een lage, ingestorte krater met een opstaande rand
    for p_, sd in ((FOE, 4), (ME, 8)):
        m, al = plaat(b, p_, (ro, li_, ro + 1), (ro + 1, ro + 2, ro + 3, ro + 4), sg, sd, 8, .05, None, (124, 139, 156, 181, 199, 220) if p_ is FOE else (16, 40, 92, 112))
        h_ = np.arctan2((yy - p_[1]) / p_[3], dx_(p_[0]) / p_[2]); f = schijf(p_) / (1 + .03 * np.sin(h_ * 4 + sd) + .02 * np.sin(h_ * 9 + sd)); u = -(dx_(p_[0]) / p_[2] * .5 + (yy - p_[1]) / p_[3] * .8); kom = f < .84; b[m & kom] = pa; b[m & kom & (f > .76) & (u > .12)] = sg; b[m & (f > .84) & (f < .90) & (u < -.30)] = ro + 1
        for pt in (([(-.70, .24), (-.58, .34), (-.46, .32), (-.34, .52), (-.30, .74)], [(-.46, .32), (-.30, .24)], [(.78, -.30), (.68, -.14), (.58, -.20), (.47, -.04)], [(.58, -.20), (.54, -.38)]) if p_ is FOE else ([(-.52, -.62), (-.40, -.50), (-.30, -.52), (-.20, -.36)], [(.50, -.60), (.42, -.46), (.30, -.42)])):
            l_ = lijn([(p_[0] + u_ * p_[2], p_[1] + w_ * p_[3]) for u_, w_ in pt]) & (f < .82) & m; b[np.roll(l_, 1, 0) & kom & m] = ro; b[l_] = sg
    # films: de schotel zoekt langzaam de hemel af
    rust = b.copy(); vk = (192, 0, 56, 56); q = [rust]
    for az in (-.52, -.28, -.04, .20):
        i_ = zonder.copy(); ding3(az, i_); d = rust.copy(); m = np.zeros((H, W), bool); m[0:56, 192:248] = True; m &= (rust != i_); d[m] = i_[m]; q.append(d)
    s.img = b
    # dag: een bleke maan; avond: de zon zakt achter de kraterrand; nacht: een grote volle maan
    zo = s.k([(255, 246, 226), (255, 240, 214)], [(255, 246, 196), (255, 204, 122)], [(250, 246, 226), (250, 246, 226)]); ma = s.k([(222, 222, 242), (184, 190, 226)], [(255, 246, 196), (255, 204, 122)], [(248, 244, 228), (196, 192, 218)]); vr = (b == L) & (yy < 40); s.anders = {}
    for t, (x, y, a) in enumerate(((133, 9, 7.4), (107, 27, 9.4), (150, 11, 9.4))):
        i_ = b.copy(); d = np.hypot(dx_(x) - .5, yy - y - .5)
        if t == 1: i_[vr & (d < a + 3)] = zo + 1; i_[vr & (d < a)] = zo
        else:
            i_[vr & (d < a)] = ma
            for p_, q_, w_ in ((-.34, -.22, .30), (.36, .34, .26), (.16, -.60, .15), (-.28, .50, .15)): i_[vr & (d < a) & (np.hypot(dx_(x + p_ * a) - .5, yy - y - q_ * a - .5) < w_ * a)] = ma + 1
        if t == 2:                                                       # een paar sterren, in een los sterrenbeeld en alleen
            for x, y in ((70, 3), (78, 8), (87, 6), (97, 11), (108, 5), (121, 14), (129, 4), (173, 5), (181, 11), (190, 3), (115, 20), (60, 6), (102, 19), (184, 6)):
                if vr[y, x] and np.hypot(x - 150, y - 11) > 12: i_[y, x] = ma + (x % 3 == 0)
        if t: s.anders[t] = i_
        else: s.img = i_
    s.film(vk, q, 14, [0, 1, 2, 3, 4, 4, 4, 4, 4, 3, 2, 1], 420)
    s.paletten = PALET.get(s.naam)
    return s


# ================================================================ 2. Mesa Perdida: op het grasplateau van een tafelberg; aan de overkant van de wolken staat de volgende, en de rivier stort zich over de rand
def tafelberg():
    s = start('tafelberg', [(0, (58, 148, 214), (66, 50, 128), (8, 12, 46)), (22, (132, 202, 234), (206, 96, 120), (26, 40, 92)), (42, (222, 242, 240), (255, 192, 128), (76, 92, 146)), (49, (222, 242, 240), (255, 192, 128), (76, 92, 146)),
                            (50, (168, 212, 108), (206, 158, 84), (46, 92, 92)), (76, (150, 200, 96), (184, 136, 78), (38, 80, 86)), (111, (116, 172, 82), (142, 98, 70), (24, 58, 70))], [(92, 148, 78), (122, 82, 66), (20, 50, 64)])
    b = s.img; O = Oog(9., 2., 250.)
    ro = kls(s, [(255, 200, 152), (238, 154, 112), (208, 108, 88), (164, 74, 78), (112, 48, 66)], [(255, 194, 118), (246, 136, 82), (206, 86, 74), (150, 54, 72), (94, 34, 62)], [(140, 134, 178), (104, 94, 148), (76, 64, 122), (54, 44, 98), (32, 26, 70)])
    vr = kls(s, [(250, 208, 180), (236, 172, 150), (212, 138, 132), (178, 112, 122)], [(255, 202, 140), (246, 156, 112), (212, 112, 104), (160, 76, 98)], [(120, 124, 176), (92, 92, 150), (70, 68, 128), (52, 50, 106)])      # dezelfde rots in de verte
    gn = kls(s, [(186, 226, 104), (120, 188, 78), (66, 144, 74), (34, 100, 72), (20, 62, 62)], [(246, 194, 88), (190, 136, 66), (124, 94, 64), (74, 64, 62), (40, 36, 54)], [(98, 158, 120), (56, 114, 104), (32, 80, 90), (18, 52, 74), (10, 30, 52)])
    wo = kls(s, [(255, 255, 255), (224, 240, 250), (188, 216, 238), (148, 184, 220)], [(255, 240, 206), (255, 212, 170), (240, 164, 146), (196, 116, 136)], [(196, 204, 236), (142, 154, 204), (102, 114, 172), (72, 82, 140)])
    wa = kls(s, [(154, 232, 236), (82, 200, 222), (52, 164, 204), (36, 116, 168)], [(255, 210, 160), (232, 148, 128), (182, 102, 120), (116, 62, 104)], [(122, 180, 212), (62, 116, 168), (42, 86, 142), (24, 54, 104)])
    sg = s.k([(98, 154, 82)], [(130, 90, 68)], [(22, 54, 66)])
    ho = kls(s, [(232, 176, 116), (196, 134, 88), (148, 92, 72), (98, 58, 58)], [(255, 186, 110), (212, 126, 80), (154, 80, 68), (92, 46, 58)], [(128, 124, 160), (92, 86, 128), (64, 58, 100), (40, 34, 72)])
    # de tafelbergen: steile wanden met pijlers en richels, een vlak dak met bos, en een puinhelling die in de wolken verdwijnt
    def berg(cx, z0, R, top_, seed, kl, grens, plat=1.):
        x0 = (cx - O.cx) * z0 / O.f; r = np.random.default_rng(seed); fs = r.uniform(0, 6.28, 6)
        def plan(h): return R * (1 + .07 * np.sin(h * 2 + fs[0]) + .06 * np.sin(h * 3 + fs[1]) + .035 * np.sin(h * 7 + fs[2])) + R * .055 * (np.abs(np.sin(h * 8 + fs[3] + .8 * np.sin(h * 3))) + .55 * np.abs(np.sin(h * 14.5 + fs[4])))
        def f(p):
            x, y, z = p[0] - x0, p[1] - top_, (p[2] - z0) / plat; rr = np.hypot(x, z); h = np.arctan2(z, x); d = -y; lg = d + .35 * np.sin(h * 9 + fs[5]) + .14 * np.sin(h * 17)
            uit = np.interp(lg, [0, .5, 3.4, 3.7, 7.6, 7.9, 11.4, 19], [-.5, 0, .1, .9, 1.0, 2.0, 2.4, 9.5]); return np.maximum((rr - plan(h) - uit) * .55, y + .25 * np.sin(x * .9) * np.sin(z * .7))
        def tex(p, n, li):
            d = top_ - p[1]; dak = n[1] > .72; vast = np.full(len(li), -1); g = dak & (d < 1.2); return li, np.where(g, np.where(np.sin(p[0] * .8) + np.sin(p[2] * .5) > .5, gn + 1, gn + 2), vast)
        return Ding(f, (x0, top_ - 8, z0), R * 1.7 + 12, Mat(kl, grens[0], grens[1], tex=tex), rand=False)
    D = [berg(112, 118, 20, 4.0, 3, ro, (5, [.74, .54, .37, .20])), berg(214, 150, 17, 3.6, 8, vr, (4, [.70, .48, .28])), berg(20, 190, 22, 3.4, 5, vr, (4, [.70, .48, .28]))]
    r = reken(O, D, verst=230, grond=False); zet(b, r, D, 0, 6, rand=False); b[b == vr] = ro
    # bosrand op het dak: ronde struikjes die net over de rand hangen
    r_ = np.random.default_rng(2)
    for x0, x1, y0, c, a in ((68, 160, 12.6, [gn, gn + 1, gn + 2, gn + 3, gn + 3], 3.2), (184, 262, 10.6, [gn + 1, gn + 1, gn + 2, gn + 2, gn + 2], 2.2), (-10, 51, 9.2, [gn + 1, gn + 1, gn + 2, gn + 2, gn + 2], 1.9)):
        x = x0 + 1.
        while x < x1: q = a * r_.uniform(.7, 1.25); trossen(b, [(x, y0 - q * .35 + r_.uniform(-.5, .8), q, q * .82)], c, (.62, .10, -.30, -.8), (.06, 5), 0); x += q * r_.uniform(1.2, 2.1)
    # wolkenzee in het ravijn: achteraan kleine koppen, vooraan grote
    b[(yy > 41) & (yy < 60)] = np.where((b < wo) | (b > wo + 3), wo + 3, b)[(yy > 41) & (yy < 60)]
    def bank(y0, golf, maat, c, seed, x0=-20, x1=276, stap=1.):
        """een doorlopende wolkenbank met een paar grote, ronde koppen: het licht volgt de hele bank (kruin, flank, zachte schaduw aan de voet), niet elke bobbel"""
        rn = np.random.default_rng(seed); x = x0; bol = []
        while x < x1:
            a = maat * rn.uniform(.62, 1.3); bol.append((x, y0 + golf * np.sin(x * .05 + seed) + (maat * 1.1 - a) * .32, a, a * .62)); x += a * stap * rn.uniform(1.05, 1.45)
        top = np.full(W, 200.)
        for u, v, p, q in bol:
            t = 1 - ((np.arange(W) - u) / p) ** 2; g_ = t > 0; top[g_] = np.minimum(top[g_], (v - q * np.sqrt(np.maximum(t, 0)))[g_])
        voet = y0 + maat * .55; top = np.minimum(top, voet); al = (yy >= np.round(top)[None]) & (yy <= voet + 3)
        zacht_ = lambda k: np.convolve(np.r_[top[-k:], top, top[:k]], np.ones(2 * k + 1) / (2 * k + 1), 'same')[k:-k]
        t1 = np.roll(top, 2) + maat * .24; t2 = .5 * np.roll(top, 3) + .5 * zacht_(5) + maat * .52; t3 = .25 * top + .75 * zacht_(9) + maat * .86
        b[al] = c[0]; b[al & (yy > t1[None])] = c[1]; b[al & (yy > t2[None])] = c[2]; b[al & (yy > t3[None])] = c[3]
    bank(43.5, .8, 9, (wo, wo + 1, wo + 2, wo + 2), 3); bank(49.5, 1.0, 13, (wo, wo + 1, wo + 2, wo + 3), 5); bank(56.5, 1.0, 14, (wo, wo + 1, wo + 2, wo + 3), 8, 30, 126)
    # links steekt een punt van ons eigen plateau uit boven een inham vol wolken: daar zie je hoe steil de wand is
    N = [berg(4, 60, 11.5, 0., 12, ro, (5, [.74, .54, .37, .20]), .82)]; r = reken(O, N, verst=120, grond=False); kaap = zet(b, r, N, 0, 5, rand=False); kaap &= r['idn'] == 0; dak = kaap & (r['n'][1] > .72) & (r['p'][1] > -1.3); b[dak] = gn + 1
    q = dak & ~np.roll(dak, -1, 0); b[q] = gn + 3; b[np.roll(q, -1, 0) & dak] = gn; b[np.roll(q, 1, 0) & kaap & ~dak & (np.sin(xx * 1.3) + np.sin(xx * .55) > -.2)] = gn + 3; b[np.roll(q, 2, 0) & kaap & ~dak & (np.sin(xx * 1.3) + np.sin(xx * .55) > .9)] = gn + 3
    for x, y, a in ((9, 34, 6), (27, 35.5, 5), (249, 35, 6), (43, 37.5, 3.6)): buis2(b, [(x + .3, y + a * 1.5), (x, y)], [a * .24, a * .2], ho, (.6, .3, -.2)); boomkroon(b, x, y, a, [gn, gn + 1, gn + 2, gn + 3, gn + 4])
    bank(62.5, 1.0, 12, (wo, wo + 1, wo + 2, wo + 3), 13, 40, 112)
    # ons eigen plateau: een golvende grasrand, met een lichte zoom en een hap waar de rivier over de rand gaat
    X = np.arange(W); rd_ = 52 + 1.5 * np.sin(X * 2 * np.pi / 128 + 2) + 1.0 * np.sin(X * 2 * np.pi / 51.2) + .6 * np.sin(X * 2 * np.pi / 19.7) + 10.5 / (1 + np.exp((X - 101) / 4.5)) * (1 - .55 * np.exp(-((X + 6) / 12.) ** 2)); rd_ = np.round(rd_)[None]
    land = yy >= rd_; b[land] = L; b[yy == rd_] = gn; b[(yy == rd_ - 1) & (np.sin(xx * 1.9) + np.sin(xx * .7) > .6)] = gn + 1
    # de rivier: van voren tussen de strijdplekken door naar de rand
    c = np.array(boog([(128, 120), (120, 108), (106, 98), (97, 88), (94, 79), (92, 72), (90, 66), (89, 60)], 40)); br = lambda y: 4.2 + (y - 52) * .17
    def baan(k, dy=0.):
        best = np.full((H, W), 9.)
        for x, y in c: best = np.minimum(best, np.hypot(dx_(x) / (br(y) * k * 1.12), (yy - y - dy) / (br(y) * k * .62)))
        return best + .045 * np.sin(xx * .31 + yy * .2) + .04 * np.sin(xx * .17 - yy * .5) < 1
    oe = kls(s, [(244, 222, 170)], [(255, 206, 132)], [(132, 144, 170)]); oever = baan(1.22) & land; rivier = baan(1.0) & land
    b[oever] = oe; q = oever & ~np.roll(oever, 1, 0) & (yy > 55); b[q] = ho + 1; q = np.roll(oever, 1, 0) & ~oever & land; b[q] = gn; b[rivier] = wa + 1; q = rivier & ~np.roll(rivier, 2, 0) & (yy > 56); b[q] = wa + 3; q = rivier & ~baan(.90, 1.5) & (yy > 56) & ~q & (np.roll(rivier, 3, 0)); b[q] = wa + 2
    # watervallen van de overkant: smalle linten die over de richels springen en in de wolken verstuiven
    def vallen(b, fase):
        for x, y0, y1, w in ((131, 12, 42, 2.6), (87, 13, 41, 1.6)):
            for y in range(y0, y1 + 1):
                br_ = w * (1 + .20 * np.sin(y * .23 + x) + .5 * (y - y0) / (y1 - y0)); mid = x + .7 * np.sin(y * .16 + 1) + (y > 21) * .6 - (y > 31) * .4
                for X_ in range(int(round(mid - br_)), int(round(mid + br_)) + 1):
                    u = (X_ - mid) / br_; k = X_ - int(round(mid - br_)); n_ = (y - fase * 4 + (k * 5 + 3) % 12) % 12       # strengen: om en om een witte en een blauwe, met openingen die naar beneden schuiven
                    b[y, X_] = wa + 1 if u > .78 else (wo if n_ > 3 else wo + 1) if k % 2 == 0 else (wa if n_ > 5 else wa + 1 if n_ > 2 else wo + 1)
                X_ = int(round(mid + br_)) + 1; b[y, X_] = ro + 3 if y > y0 + 1 else b[y, X_]
            q = 1 + .12 * np.sin(fase * np.pi / 1.5); pluis(b, [(x - w * 1.9, y1 + 1.6, 3.4 * q, 2.4), (x + w * 2.1, y1 + 1.4, 3.6 / q, 2.6), (x, y1 + 1, 3.6, 3.0 * q)], [wo, wo + 1, wo + 2], (.40, -.10))
    # golfjes in de rivier: korte boogjes die om de beurt oplichten en met de stroom meegaan
    gl = s.k([(232, 252, 252), (154, 232, 236), (82, 200, 222)], [(255, 236, 196), (255, 210, 160), (232, 148, 128)], [(186, 222, 238), (122, 180, 212), (62, 116, 168)]); s.kring(gl, 3, 24); wt = wa + 1
    for i, (x, y, l_) in enumerate(((93, 68, 4), (99, 72, 3), (94, 77, 5), (103, 80, 4), (98, 85, 6), (108, 88, 5), (100, 93, 5), (113, 94, 6), (108, 100, 7), (121, 103, 6), (113, 107, 6), (126, 109, 6))):
        for d in range(3):
            for j in range(-l_, l_ + 1):
                Y, X_ = y + d * 2 - 2 + (abs(j) > l_ * .55), x + j + d
                if Y < H and b[Y, X_ % W] == wt and rivier[min(Y + 1, H - 1), X_ % W] and abs(j) <= l_ - (d == 1): b[Y, X_ % W] = gl + (d + i) % 3
    # de lip: het water breekt wit over de rand
    lip = rivier & (yy < 63) & (yy <= rd_ + 1); b[lip] = wo; q = np.roll(lip, 1, 0) & rivier & ~lip; b[q] = wa
    def tuftjes(plekken):
        for x, y, h in plekken: b[(ell(x + h * .3, y + .4, h * .8, max(1, h * .16)) < 1) & (b == L)] = sg; sprietjes(b, x, y, h, (gn, gn + 1, gn + 3), 5)
    def struik(x, y, a):
        b[(ell(x + a * .5, y + .4, a * 1.35, a * .34) < 1) & np.isin(b, (L, oe))] = sg; trossen(b, [(x - a * .55, y - a * .40, a * .62, a * .50), (x + a * .55, y - a * .38, a * .58, a * .48), (x, y - a * .72, a * .72, a * .60)], gn, (.74, .30, -.12, -.55), (.07, 7), 1)
        for u, v in ((-.5, -.55), (.1, -.95), (.55, -.45)): X_, Y = int(x + u * a), int(y + v * a); b[Y, X_:X_ + 2] = wo; b[Y + 1, X_:X_ + 2] = (wo + 2, gn + 3)
    def boom(x, voet, y, a, groot=True):
        b[(ell(x + a * .55, voet + .3, a * 1.15, a * .22) < 1) & np.isin(b, (L, oe))] = sg; buis2(b, [(x - .6, voet), (x + .3, voet - 5), (x, y)], [a * .24, a * .16, a * .15], ho, (.62, .15, -.35), yy <= voet); boomkroon(b, x, y, a, [gn, gn + 1, gn + 2, gn + 3, gn + 4], groot)
    boom(228, 58, 38, 11); boom(246, 62, 40, 11.5); boom(12, 84, 62, 14); boom(27, 76, 62, 8.5, False)
    for q in ((44, 71, 4.6), (208, 97, 5.5), (78, 68, 3.6), (240, 78, 5), (32, 92, 5)): struik(*q)
    KP = ((50, 80, 6.5, 8), (59, 82, 3, 3.6), (146, 97, 7, 9), (155, 99.5, 3, 3.6), (239, 108, 6.5, 8), (9, 100, 5, 6))
    KE = laagstenen(O, KP, Mat(ro, 5, [.72, .50, .34, .20]), 5); r = reken(O, KE)
    for x, y, w, h in KP: b[(ell(x + w * .55, y + .6, w * 1.25, max(1.4, h * .17)) < 1) & (b == L)] = sg
    zet(b, r, KE, ro + 4, 3)
    tuftjes(((66, 74, 5), (71, 76, 4), (60, 91, 6), (67, 93, 5), (76, 90, 5), (26, 104, 6), (18, 106, 5), (130, 60, 4), (125, 59, 3), (140, 57, 3), (186, 55, 3), (214, 60, 4), (166, 92, 6), (173, 94, 5), (190, 104, 7), (182, 106, 6), (225, 96, 6), (232, 98, 5), (80, 80, 4), (150, 108, 6)))
    # de houten brug van de kaart: planken met een zijkant, een balk eronder, palen en een leuning
    bc = O.grond(98.5, 90); hb = .12
    def deel(f): return lambda p: f(draai(p, bc, hb))
    bo_ = lambda x: .50 + .20 * (1 - (x / 2.1) ** 2)
    def dek(q): x, y, z = q; return doos3((x, y - bo_(x), z), (0, 0, 0), (1.8, .13, 1.12), .03) * .85
    def nerf(p, n, li):
        x, y, z = draai(p, bc, hb); px = p[2] / O.f; k = np.floor(x / .46 + .5); e = np.abs(x / .46 + .5 - k - .5) * .46; top_ = n[1] > .6; vast = np.full(len(li), -1); li = np.where(top_, .58 + .10 * ((k * 7) % 3 - 1) , li); return li, np.where(top_ & (.23 - e < px * .55), ho + 2, vast)
    def balk(q): x, y, z = q; return np.minimum(doos3((x, y - bo_(x) - .03, z), (0, 0, -1.14), (1.85, .17, .09), .04), doos3((x, y - bo_(x) - .12, z), (0, 0, 1.14), (1.85, .13, .09), .04)) * .85
    def paal(q): x, y, z = q; return np.min([doos3((x, y, z), (X_, .40, zz), (.14, .62, .14), .05) for X_ in (-1.8, 1.8) for zz in (-1.16, 1.16)], 0) * .9
    BR = [Ding(deel(dek), bc + (0, .5, 0), 2.5, Mat(ho, 4, [.62, .44, .28], tex=nerf), groep=1), Ding(deel(balk), bc + (0, .5, 0), 2.5, Mat(ho, 4, [.66, .48, .26]), groep=2), Ding(deel(paal), bc + (0, .6, 0), 2.8, Mat(ho, 4, [.70, .46, .26]), groep=3)]
    r = reken(O, BR); q = (r['idn'] == -2) & (r['sch'] < .5); b[q & rivier] = wa + 3; b[q & ~rivier & np.isin(b, (L, oe, ho + 1))] = sg; zet(b, r, BR, ho + 3, 2)
    # strijdplekken: een graszode op rode rots
    pf = s.k([(140, 200, 92)], [(208, 152, 84)], [(48, 98, 96)])
    for p_, sd in ((FOE, 9), (ME, 12)):
        m, al = plaat(b, p_, (gn, pf, gn + 2), (ro + 1, ro + 2, ro + 3, ro + 4), sg, sd, 9, .045, ((gn + 1, gn + 2, gn + 3), 4.4), (126, 141, 158, 180, 197, 214) if p_ is FOE else (14, 36, 92, 113))
        for x, y in (((140, 63), (149, 72), (206, 60), (213, 69), (186, 74)) if p_ is FOE else ((28, 106), (50, 108), (92, 107), (74, 104))):
            for u, v in ((0, 0), (4, 1), (-3, 2)): b[y + v, x + u] = gn + 1; b[y + v - 1, x + u - 1] = gn; b[y + v - 1, x + u + 1] = gn + 1
    rust = b.copy(); q = []
    for k in range(3): i_ = rust.copy(); vallen(i_, k); q.append(i_)
    s.img = b = q[0]; hemellicht(s, ((172, 7, 6), (171, 31, 8.5), (180, 9, 8)), (wo, oe), (wo, wo + 1), 48, ((62, 4), (70, 9), (112, 5), (124, 3), (143, 6), (152, 2), (163, 12), (199, 5), (208, 2), (222, 6), (235, 3), (20, 3), (33, 5), (100, 2)))
    for v_ in ((112, 8, 40, 40), (72, 8, 32, 40)): s.film(v_, q, 9)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 3. Machu Pikachu: de tempel van de League, hoog op zijn terrassen tussen de spitse bergen
def league():
    s = start('league', [(0, (88, 158, 224), (58, 38, 116), (8, 10, 44)), (20, (164, 210, 240), (214, 88, 104), (28, 34, 92)), (40, (255, 240, 206), (255, 190, 104), (88, 84, 146)), (49, (255, 240, 206), (255, 190, 104), (88, 84, 146)),
                         (50, (160, 200, 98), (214, 146, 74), (50, 88, 92)), (76, (140, 186, 84), (186, 120, 68), (38, 74, 84)), (111, (104, 156, 72), (136, 82, 62), (24, 54, 68))], [(84, 134, 68), (116, 68, 58), (18, 44, 60)])
    b = s.img; O = Oog(14., 0., 250., 126.)
    cr = kls(s, [(255, 250, 234), (236, 222, 200), (208, 188, 178), (164, 142, 152), (104, 84, 112)], [(255, 236, 176), (252, 194, 126), (218, 138, 108), (160, 88, 96), (92, 46, 78)], [(188, 194, 232), (140, 144, 194), (102, 102, 156), (68, 66, 118), (36, 34, 78)])
    st = kls(s, [(232, 228, 226), (190, 186, 192), (146, 142, 158), (102, 96, 122), (60, 52, 80)], [(255, 206, 144), (214, 146, 114), (166, 98, 98), (112, 62, 84), (62, 32, 62)], [(130, 144, 186), (94, 106, 152), (66, 74, 120), (44, 48, 92), (24, 26, 60)])
    gn = kls(s, [(190, 224, 100), (122, 184, 76), (66, 142, 74), (34, 98, 72), (20, 62, 62)], [(252, 194, 84), (200, 130, 62), (132, 88, 62), (78, 58, 62), (42, 32, 54)], [(98, 152, 118), (56, 108, 102), (32, 76, 88), (18, 50, 72), (10, 28, 50)])
    gd = kls(s, [(255, 236, 132), (248, 190, 72), (204, 132, 56), (134, 76, 54)], [(255, 232, 118), (255, 168, 58), (204, 96, 52), (118, 46, 56)], [(226, 206, 148), (166, 136, 118), (112, 86, 102), (62, 44, 74)])
    ve = kls(s, [(196, 214, 176), (152, 184, 160), (112, 150, 144), (82, 118, 130)], [(255, 178, 116), (222, 126, 104), (166, 84, 102), (114, 56, 94)], [(96, 116, 160), (70, 88, 136), (50, 66, 114), (34, 46, 90)])
    wo = kls(s, [(255, 255, 250), (244, 240, 226), (220, 224, 220)], [(255, 236, 190), (255, 208, 144), (244, 160, 118)], [(176, 184, 224), (130, 138, 190), (94, 102, 158)])
    pa = kls(s, [(226, 200, 156), (196, 164, 124), (152, 120, 98)], [(255, 200, 126), (222, 150, 94), (160, 94, 78)], [(120, 128, 160), (88, 94, 132), (58, 62, 100)])
    dr = s.k([(48, 28, 48)], [(58, 18, 48)], [(255, 196, 104)]); sg = s.k([(98, 146, 74)], [(140, 86, 62)], [(24, 52, 66)])
    # spitse bergen in de verte: kammen lopen van de top naar beneden
    def piek(cx, z0, y_, bol, ruim, seed, schouders=((0, 0, 0, 1.),)):
        """berg van grote vlakken: elke kam slingert van de top naar beneden, met lagere schouders ernaast. schouders = (dx, dz, lager, maat)"""
        x0 = (cx - O.cx) * z0 / O.f; r = np.random.default_rng(seed); V = []
        for dx, dz, dy, mt in schouders: n = 7; V.append((dx, dz, dy, mt, np.linspace(0, 2 * np.pi, n + 1)[:-1] + r.uniform(-.28, .28, n) - 1.05, r.uniform(.82, 1.12, n), r.uniform(0, 6.28, n)))
        def f(p):
            uit = np.full(p.shape[1], 1e9)
            for dx, dz, dy, mt, hk, w, fs in V:
                x, y, z = p[0] - x0 - dx, p[1], p[2] - z0 - dz; d = np.maximum(y_ - dy - y, 0); R = mt * (bol * np.sqrt(d + .02) + ruim * d); g = np.full(len(x), -1e9)
                for a, q, o in zip(hk, w, fs): a_ = a + .16 * np.sin(d * .30 + o) + .035 * np.sin(d * 1.1 + o * 2); g = np.maximum(g, x * np.cos(a_) + z * np.sin(a_) - R * q)
                uit = np.minimum(uit, np.maximum(g, y - y_ + dy))
            return uit * .5
        return Ding(f, (x0, y_ - 14, z0), 40, Mat(ve, 4, [.73, .50, .29]), rand=False)
    B = [piek(200, 170, 12.8, 1.7, .22, 4, ((0, 0, 0, 1.), (-6, 3, 6.5, .9), (7.5, 2, 5, 1.))), piek(50, 180, 12.4, 1.6, .24, 9, ((0, 0, 0, 1.), (7, 3, 5, .9), (-7, 4, 6.5, 1.))), piek(243, 215, 9., 1.9, .3, 25, ((0, 0, 0, 1.), (-7, 0, 5, .9))), piek(8, 220, 9.2, 1.9, .3, 14)]
    r = reken(O, B, verst=260, grond=False); zet(b, r, B, 0, 6, rand=False)
    # nevel aan de voet van de bergen
    NV = ((-6, 41, 12, 5), (12, 39, 13, 6), (31, 41, 12, 5.4), (50, 38.5, 12, 5.6), (67, 41, 11, 5), (84, 44, 12, 5), (176, 40, 12, 5), (194, 38, 13, 6), (212, 41, 12, 5), (232, 39, 13, 6), (246, 41, 10, 5), (2, 46.5, 15, 5), (26, 47, 15, 5.4), (50, 47, 14, 5), (206, 47, 14, 5), (232, 46.5, 15, 5.4))
    kaal = b.copy()
    def nevel(b, f):
        """twee rijen nevelbanken; de achterste rij schuift, de voorste ligt stil en dekt de onderkant"""
        pluis(b, [(x + 2 * f, y + .4 * np.sin(f + i * 2), a, e) for i, (x, y, a, e) in enumerate(NV[:11])], [wo, wo + 1, wo + 2, wo + 2], (.50, .06, -.4)); pluis(b, NV[11:], [wo, wo + 1, wo + 2, wo + 2], (.46, .0, -.4)); q = (yy > 47) & (yy < 60); b[q] = wo + 1; b[(yy > 42) & (yy < 60) & (np.abs(dx_(130)) < 78) | (yy > 45) & (yy < 60) & (np.abs(dx_(130)) < 83)] = gn + 2; return b
    nevels = [nevel(kaal.copy(), f) for f in range(7)]; b[:] = nevels[0]
    # het heiligdom: terrassen met keermuren, een brede trap, de piramide en het huis met het strodak
    HZ, HX = 84., 1.6; hv = 2.2; TR = [(0, 32., 14.0), (hv, 23.5, 9.8)]; px_ = lambda p: p[2] / O.f
    def ovl(x, z, a, c): h = np.arctan2(z / c, x / a); return ((np.abs(x / a) ** 2.6 + np.abs(z / c) ** 2.6) ** (1 / 2.6) - 1 - .012 * np.sin(h * 7 + a)) * min(a, c)
    def terras(p):
        x, y, z = p[0] - HX, p[1], p[2] - HZ - 4; d = np.full(len(x), 1e9)
        for y0, a, c in TR: d = np.minimum(d, np.maximum(ovl(x, z, a, c) + .10 * (y - y0), y - y0 - hv))
        return d * .7
    def tmuur(p, n, li):
        top_ = n[1] > .6; vast = np.full(len(li), -1); x = p[0]; li2 = li + metsel(np.where(np.abs(n[2]) > np.abs(n[0]), x, p[2] + 40), p[1], px_(p), px_(p), 3, .80, 2.0, .70, .06)
        h = (p[1] % hv) / px_(p); rand = ~top_ & (h > hv / px_(p) - 1.3); vast = np.where(top_, np.where(li > .52, gn + 1, gn + 2), vast); vast = np.where(rand, gn, vast); return li2, vast
    TY = 2 * hv; TH, TX = .36, 6.0; TZ = HZ + 5.; TC = np.array([TX, TY, TZ]); PL = [(9.6, 1.7), (7.5, 1.55), (5.6, 1.4)]; G_ = np.r_[0, np.cumsum([h for _, h in PL])]; HT = G_[-1]; lk = lambda p: draai(p, TC, TH)      # de tempel staat gedraaid: links de zonkant met de trap, rechts de schaduwkant
    def vlakken(n): cs, sn = np.cos(TH), np.sin(TH); nx, nz = n[0] * cs - n[2] * sn, n[0] * sn + n[2] * cs; return n[1] > .6, (n[1] <= .6) & (np.abs(nx) > np.abs(nz))
    def pir(p):
        x, y, z = lk(p); d = np.full(len(x), 1e9)
        for k, (w, h) in enumerate(PL):                                                     # elke laag is afgesleten: happen uit de bovenrand en de hoeken
            y_ = y - G_[k]; hap = .34 * np.clip(np.sin(x * 1.13 + k * 2 + 1) * np.sin(z * .9 + k * 1.7) * 1.8 - .7, 0, 1) * np.clip(y_ / h * 2 - .7, 0, 1) + .10 * np.sin(x * .7 + y * 1.3 + k) * np.sin(z * .8 + k)
            onder = -1.6 if k == 0 else 0.; d = np.minimum(d, doos3((x, y_, z), (0, (h + onder) / 2, 0), (w - .12 * y_ - hap, (h - onder) / 2, w * .70 - .12 * y_ - hap), .06))
        return d * .7
    def pmuur(p, n, li):
        x, y, z = lk(p); top_, zij = vlakken(n); i = np.clip(np.searchsorted(G_, y - .02) - 1, 0, 2); boven, voet_ = (G_[i + 1] - y) / px_(p), (y - G_[i]) / px_(p); schaduw = li < .33
        li2 = np.where(zij, .16, .60) - .17 * (schaduw & ~zij) - np.where(zij, .10, .22) * (voet_ < 1.1) + metsel(np.where(zij, z + 40, x), y, px_(p), px_(p), 9, .82, 1.9, .80, .0, .13) * np.where(zij, .75, .85)
        return li2, np.where(top_, np.where(li > .5, cr, cr + 2), np.where((boven < 1.) & (np.sin(x * 1.9 + z * 2.3 + i) > -.75), np.where(zij, cr + 2, cr), -1))
    def huis(p): x, y, z = lk(p); return doos3((x, y - HT, z), (0, 1.25, 0), (3.5, 1.3, 2.5), .05) * .9
    def deur(p, n, li):
        x, y, z = lk(p); y = y - HT; top_, zij = vlakken(n); voor = ~top_ & ~zij; px = px_(p); li2 = np.where(zij, .16, .60) + metsel(np.where(zij, z + 40, x), y, px, px, 5, .80, 1.7, .55, .0, .12) * .7; li2 = np.where(y > 2.55 - 2.1 * px, np.where(zij, .0, .20), li2)             # slagschaduw van het dak
        vast = np.where(voor & (np.abs(x) < 1.0) & (y < 1.75), dr, -1); vast = np.where(voor & (vast < 0) & (np.abs(x) < 1.0 + 1.2 * px) & (y < 1.75 + px), np.where(x < 0, cr, cr + 2), vast); return li2, vast
    def dak(p):
        x, y, z = lk(p); x, y, z = np.abs(x), y - HT - 2.2, np.abs(z); n1, n2 = norm([1, 1.35, 0]), norm([0, .95, 1]); fr = .10 * np.sin(x * 5.1) * np.sin(z * 4.3); g = np.maximum(np.maximum(x * n1[0] + y * n1[1] - 4.5 * n1[0], y * n2[1] + z * n2[2] - 3.6 * n2[2]), np.maximum(-y - .05 + fr, y - 2.35)); return np.maximum(g, np.maximum(x - 4.5, z - 3.6)) * .8
    def stro(p, n, li):
        x, y, z = lk(p); y = y - HT - 2.2; cs, sn = np.cos(TH), np.sin(TH); nx = n[0] * cs - n[2] * sn; zij = np.abs(nx) > np.abs(n[0] * sn + n[2] * cs); u = np.where(zij, z, x); px = px_(p); laag = np.floor(y / .78); f = y / .78 - laag; q = np.abs(((u / .95 + .5 * (laag % 2) + .2 * np.sin(y * 2)) % 1) - .5) * .95
        l2 = np.where(n[1] > .93, .9, np.where(zij, .36, .72)); l2 = np.where((f < 1.1 * px / .78) & (laag > 0), l2 - .26, l2); return np.where((q < px * .5) & (f < .75), l2 - .20, l2), np.full(len(li), -1)
    # trap: een helling met treden, wangen opzij; van het plein tot aan de deur
    P0, P1 = np.array([-TY, -22.4]), np.array([HT, -2.6]); dP = P1 - P0; lh = np.hypot(*dP)
    def helling(y, z): return ((y - P0[0]) * dP[1] - (z - P0[1]) * dP[0]) / lh
    def trap_(p): x, y, z = lk(p); w = 2.7 - .07 * (y + TY); return np.maximum(np.maximum(np.abs(x) - w, helling(y, z)), np.maximum(y - P1[0], z - P1[1] - 1)) * .8
    def wang(p): x, y, z = lk(p); w = 2.7 - .07 * (y + TY); return np.maximum(np.maximum(np.abs(np.abs(x) - w - .42) - .44, helling(y, z) - .62 + .10 * np.sin(y * 2.2 + x)), np.maximum(y - P1[0] - .3, z - P1[1] - 1)) * .75
    def wtex(p, n, li):
        x, y, z = lk(p); top_, zij = vlakken(n); cs, sn = np.cos(TH), np.sin(TH); zij = np.abs(n[0] * cs - n[2] * sn) > .6; px = px_(p); vg = ((y / 1.9 + .3 * (x > 0)) % 1) < px * .9 / 1.9; l2 = np.where(zij, .14, .80) - .26 * vg; return l2, np.full(len(li), -1)
    def treden(p, n, li):
        x, y, z = lk(p); h = .80; k = np.floor((y + TY) / h); f = (y + TY) / h - k; w = 2.7 - .07 * (y + TY); sch = x < -w + 1.0; slijt = np.sin(x * 2.3 + k * 2.9) > .72; tr = np.where(f > .52, np.where(slijt, cr + 1, cr), np.where(slijt, cr + 3, cr + 2)); return li, np.where(sch, np.minimum(tr + 1 + (f <= .52), cr + 3), tr)
    obs = [(92, 55, 3.4, 27), (177, 49.6, 3.2, 24), (13, 77, 6.4, 58), (229, 53, 4.6, 46)]
    def obelisk(sx, sy, w, h, i):
        g = O.grond(sx, sy); q = g[2] / O.f; w, h = w * q, h * q
        def f(p):
            x, y, z = draai(p, g, .62); hp = .10 * w * np.clip(np.sin(y / w * 1.7 + i * 2) * np.sin(x / w * 2.1 + z / w * 1.6 + i) * 2 - .7, 0, 1); x, z = x * (1 + hp / w), z * (1 + hp / w); t = np.floor(np.clip(y / h / .9, 0, .999) * 5) / 5; m = np.maximum(np.abs(x), np.abs(z)); a = w * (1 - .46 * t - .10 * y / h); vp = np.maximum(m - a, y - h * .90); pt = np.maximum(m * .90 + (y - h) * .42 * w / (h * .1), h * .88 - y) / 2; vt = doos3((x, y, z), (0, 0, 0), (w * 1.25, h * .045, w * 1.25), .02); return np.minimum(np.minimum(vp, pt), vt) * .55
        def tex(p, n, li):
            x, y, z = draai(p, g, .62); q_ = p[2] / O.f; seg = np.floor(np.clip(y / h / .9, 0, .999) * 5); f = (p[1] / h / .9 * 5) % 1; px = q_ / (h * .18); zij = n[0] > .25; top_ = n[1] > .6; vrij = p[1] < h * .9
            l2 = np.where(top_, .9, np.where(zij, .37, .62)) + metsel(np.where(zij, z + 30 * q_, x) + seg * 3.7 * q_, y, q_, q_, 7 + i * 3, 4.6 * q, 7.5 * q, .78, .06, .13) * .62
            l2 = np.where(~top_ & (np.abs(np.abs(x) - np.abs(z)) < .75 * q_) & (np.sin(y / q_ * .55 + i) > -.55), .93, l2); l2 = np.where(vrij & (f > 1 - 1.1 * px) & (np.sin(x / q_ * .9 + seg * 2) > -.5), l2 + .16, l2)          # glans op de hoek en op de bovenrand, met onderbrekingen
            return np.where(vrij & (f < 1.1 * px) & (p[1] > h * .1), l2 - .22, l2), np.full(len(li), -1)
        return Ding(f, g + (0, h / 2, 0), h * .62 + w, Mat(st, 5, [.70, .50, .33, .20], tex=tex), groep=50 + i)
    D = [Ding(terras, (HX, 2, HZ + 4), 36, Mat(st, 5, [.62, .44, .27, .14], tex=tmuur), groep=1, rand=False), Ding(pir, TC + (0, 1.5, 0), 16, Mat(cr, 5, [.72, .48, .26, .03], tex=pmuur), groep=2), Ding(huis, TC + (0, HT + 1, 0), 5.4, Mat(cr, 5, [.72, .48, .26, .06], tex=deur), groep=3), Ding(dak, TC + (0, HT + 3, 0), 7., Mat(gd, 4, [.66, .42, .25], tex=stro), groep=4),
         Ding(trap_, TC + (-4, 1, -11), 19, Mat(cr, 5, tex=treden), groep=5, rand=False), Ding(wang, TC + (-4, 1, -11), 19, Mat(cr, 5, [.70, .50, .30, .04], tex=wtex), groep=5)] + [obelisk(*q, i) for i, q in enumerate(obs)]
    r = reken(O, D, verst=160); X = np.arange(W); rm = np.round(50 + 1.0 * np.sin(X * 2 * np.pi / 64 + 2) + .8 * np.sin(X * 2 * np.pi / 36.6) + .5 * np.sin(X * 2 * np.pi / 17))[None]; gr = r['idn'] == -2; gr &= yy >= rm; b[gr] = L; q = gr & (yy == rm); b[q] = gn; q = (r['idn'] < 0) & (yy == rm - 1) & (np.sin(xx * 1.9) + np.sin(xx * .7) > .5); b[q] = gn + 1; sch = gr & (r['sch'] < .5)
    # het pad van grote platen: breed vooraan, smal bij de trap, met een ronde kop voor de treden
    X_, Z_ = r['p'][0], r['p'][2]; mid = np.interp(yy, [50, 60, 80, 112], [121, 121, 117, 112]); hw = np.interp(yy, [50, 53, 57, 70, 90, 112], [30, 27, 9.5, 11, 15, 22]) + 1.0 * np.sin(yy * .5) + .7 * np.sin(yy * .23 + 1); e = np.abs(xx - mid) - hw; pad = gr & (e < 0)
    b[pad] = pa + 1; rp = np.random.default_rng(4)
    for y, k in ((54, (-.70,)), (55.5, (.42,)), (60, (-.30,)), (64.5, (.36,)), (70, (-.42,)), (77, (.34,)), (85, (-.40,)), (92, (.46,)), (101, (-.28,)), (109, (.56,))):
        for u in k:
            h_ = np.interp(y, [50, 53, 57, 70, 90, 112], [30, 27, 9.5, 11, 15, 22]); cx_ = np.interp(y, [50, 60, 80, 112], [121, 121, 117, 112]) + u * h_; a = (4.6 if y < 57 else h_ * .44) * rp.uniform(.9, 1.08); e2 = a * .46; an = np.arctan2((yy - y) / e2, dx_(cx_) / a); g_ = 1 + .10 * np.sin(an * 3 + u * 9 + y) + .05 * np.sin(an * 5 + y); st1 = (ell(cx_, y, a, e2) / g_ < 1) & pad & (e < -1.3); od = np.roll(st1, 1, 0) & pad & ~st1; b[od] = pa + 2; b[st1] = pa
    b[pad & (e > -1.3)] = pa + 2; q = np.roll(pad, 1, 0) & gr & ~pad; b[q] = gn
    b[sch & ~pad] = sg; b[sch & pad] = pa + 2; zet(b, r, D, cr + 4, 2, [0, 1, 2, 3, 4, 5]); zet(b, r, D, st + 4, 6, [6, 7, 8, 9])
    # bomen en keien van de kaart
    def boom(x, voet, y, a, groot=True):
        b[(ell(x + a * .55, voet + .3, a * 1.15, a * .22) < 1) & np.isin(b, (L, pa, pa + 1, gn + 1))] = sg; buis2(b, [(x - .6, voet), (x + .3, voet - 5), (x, y)], [a * .24, a * .16, a * .15], pa, (.62, .10), yy <= voet); boomkroon(b, x, y, a, [gn, gn + 1, gn + 2, gn + 3, gn + 4], groot)
    for q in ((52, 38, 30, 5, False), (68, 33, 26, 4.4, False), (207, 40, 31, 5.4, False), (190, 33, 26, 4.4, False), (43, 62, 45, 9.5), (30, 58, 44, 7.5, False), (244, 63, 47, 9), (24, 98, 0, 0)):
        if q[3]: boom(*q)
    KP = ((70, 61, 5.5, 6, .5, 0), (30, 94, 9.5, 8, .48, .0), (45, 97, 4.6, 5.5, .7, .24), (152, 104, 8, 11, .5, 0), (166, 106, 4, 4.5, -.4, .15), (211, 101, 9.5, 6, -.35, -.06), (236, 96, 5.5, 8.5, .45, .10)); KE = bouwstenen(O, KP, Mat(st, 5, [.70, .50, .34, .20]), 6); r = reken(O, KE)
    for x, y, w, h, *_ in KP: b[(ell(x + w * .55, y + .6, w * 1.25, max(1.4, h * .17)) < 1) & (b == L)] = sg
    zet(b, r, KE, st + 4, 3)
    for x, y, h in ((66, 66, 4), (60, 68, 5), (72, 88, 6), (79, 90, 5), (8, 88, 6), (15, 90, 5), (48, 78, 5), (184, 98, 6), (191, 100, 5), (222, 94, 5), (228, 106, 7), (176, 108, 6)): b[(ell(x + h * .3, y + .4, h * .8, max(1, h * .16)) < 1) & (b == L)] = sg; sprietjes(b, x, y, h, (gn, gn + 1, gn + 3), 5)
    # strijdplekken: ronde vloeren van gehouwen steen, zoals het pleintje voor de tempel
    pf = cr + 1
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (cr, pf, cr + 2), (cr + 1, cr + 2, cr + 3, cr + 4), sg, sd, 8, .02, None, (122, 134, 148, 163, 179, 194, 208, 221) if p_ is FOE else (12, 26, 44, 84, 100, 116)); platenvloer(b, p_, m, (cr, pf, cr + 2), sd)
    # films: de nevel schuift traag voor de bergen langs; het strodak glinstert
    gt = s.k([(255, 252, 214), (255, 236, 132), (255, 236, 132)], [(255, 250, 206), (255, 232, 118), (255, 232, 118)], [(255, 246, 206), (226, 206, 148), (226, 206, 148)]); s.kring(gt, 3, 36)
    q = b == gd; b[q & ((xx + yy * 2) % 7 < 2)] = (gt + (xx // 6) % 3)[q & ((xx + yy * 2) % 7 < 2)]
    s.img = b; hemellicht(s, ((181, 7, 6), (143, 17, 17), (178, 11, 8.5)), (wo, gd), (wo, wo + 1), 48, ((62, 5), (74, 11), (84, 3), (91, 16), (101, 7), (109, 13), (143, 4), (172, 5), (179, 14), (187, 3), (219, 4), (99, 18), (76, 2), (66, 16)))
    dek = {t: s.anders.get(t, s.img) for t in range(3)}
    for v_ in ((0, 32, 48, 24), (176, 32, 48, 24)): s.film(v_, {t: [np.where(dek[t] == nevels[0], np.where(nevels[f] == L, dek[t], nevels[f]), dek[t]) for f in range(7)] for t in range(3)}, 22, [0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1], 0, 40 * (v_[0] > 0))
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 4. Placeholder Town: een gewoon stadje waarvan de wereld kapot is; elke fout is een getekend ding
def glitchcity():
    s = start('glitchcity', [(0, (84, 168, 236), (70, 48, 132), (10, 12, 50)), (22, (150, 212, 248), (222, 100, 132), (28, 38, 96)), (42, (226, 246, 246), (255, 198, 136), (72, 86, 148)), (49, (226, 246, 246), (255, 198, 136), (72, 86, 148)),
                             (50, (178, 218, 112), (218, 164, 88), (48, 94, 96)), (76, (158, 206, 98), (194, 140, 80), (38, 80, 88)), (111, (122, 178, 84), (150, 102, 72), (24, 58, 72))], [(98, 154, 82), (130, 88, 68), (20, 48, 64)])
    b = s.img; O = Oog(9., 2., 250.)
    gn = kls(s, [(190, 228, 106), (122, 190, 80), (66, 146, 76), (34, 100, 74), (20, 60, 64)], [(248, 198, 92), (194, 140, 68), (126, 96, 66), (76, 64, 64), (40, 34, 56)], [(100, 160, 122), (56, 114, 104), (32, 80, 92), (18, 52, 76), (10, 30, 54)])
    dk = kls(s, [(255, 184, 112), (236, 128, 76), (188, 76, 66), (96, 40, 66)], [(255, 178, 96), (232, 104, 70), (172, 56, 68), (90, 32, 62)], [(170, 116, 146), (122, 74, 118), (82, 46, 92), (36, 24, 62)])
    wt = kls(s, [(255, 252, 238), (238, 226, 204), (204, 186, 180), (152, 134, 152)], [(255, 238, 188), (255, 202, 146), (218, 146, 128), (150, 88, 110)], [(188, 196, 232), (138, 144, 194), (98, 100, 156), (60, 58, 112)])
    bl = kls(s, [(140, 216, 250), (72, 152, 232), (48, 100, 188), (30, 20, 52)], [(222, 178, 196), (142, 122, 190), (96, 80, 156), (30, 14, 48)], [(96, 152, 220), (58, 104, 182), (38, 68, 142), (6, 4, 24)])
    ra = kls(s, [(92, 178, 222), (52, 96, 156)], [(255, 226, 150), (246, 152, 96)], [(255, 226, 138), (238, 158, 92)])                   # ramen: 's avonds en 's nachts brandt er licht
    ma = kls(s, [(250, 130, 206), (204, 52, 148), (96, 40, 66)], [(255, 134, 196), (216, 54, 142), (90, 32, 62)], [(255, 128, 222), (200, 56, 176), (36, 24, 62)])
    zw = s.k([(30, 20, 52)], [(30, 14, 48)], [(6, 4, 24)]); er = kls(s, [(255, 184, 112), (190, 126, 88), (140, 84, 74), (96, 40, 66)], [(255, 178, 96), (198, 114, 80), (140, 72, 70), (90, 32, 62)], [(170, 116, 146), (88, 76, 120), (58, 50, 92), (36, 24, 62)]); sg = s.k([(104, 160, 86)], [(140, 96, 72)], [(22, 52, 68)]); pa = kls(s, [(244, 218, 166), (208, 168, 120)], [(255, 208, 136), (212, 138, 98)], [(136, 146, 172), (92, 100, 140)])
    lijn_ = s.k([(110, 240, 232), (44, 150, 184)], [(140, 236, 226), (72, 142, 176)], [(140, 250, 242), (40, 144, 188)]); s.kring(lijn_, 2, 40)

    def huis(sx, sy, br, hk, muur, groep, sn=None, dy=0):
        """huisje van de kaart: muur met plint, deur en ramen, en een pannendak met een nok. sn = (grenzen in hoogte, verschuiving per plak): zo ligt het huis in plakken uit elkaar"""
        g = O.grond(sx, sy); q = g[2] / O.f; w = br * q; g = g + (0, dy * q, 0); D = []
        def lok(p):
            x, y, z = draai(p, g, hk) / w
            if sn is not None: i = np.searchsorted(np.array(sn[0]), y); x = x - np.array(sn[1])[i]
            return x, y, z
        kier = (lambda y: np.min([np.abs(y - v) for v in sn[0]], 0)) if sn is not None else (lambda y: np.full(np.shape(y), 9.))
        def m_(p): x, y, z = lok(p); return np.maximum(doos3((x, y, z), (0, .46, 0), (.90, .48, .66), .02), .018 - kier(y)) * w * .8
        def d_(p):
            x, y, z = lok(p); h = y - .86; n = norm([0, 1, .92]); g_ = h * n[1] + np.abs(z) * n[2] - .86 * n[2]; return np.maximum(np.maximum(np.maximum(g_, -h - .02), np.abs(x) - 1.06), np.maximum(.018 - kier(y), -(h * n[1] + np.abs(z) * n[2] - .86 * n[2] + .9))) * w * .8
        def mt(p, n, li):
            x, y, z = lok(p); cs, sn_ = np.cos(hk), np.sin(hk); nx, nz = n[0] * cs - n[2] * sn_, n[0] * sn_ + n[2] * cs; voor = nz < -.6; px = p[2] / O.f / w; vast = np.full(len(li), -1); li = np.where(n[1] > .6, .9, np.where(voor, .62, .28)) - .22 * (y > .80); u = np.where(voor, x, z)
            pl = y < .20; vast = np.where(pl & (n[1] < .6), np.where(voor, wt + 2, wt + 3), vast); vast = np.where((np.abs(y - .20) < px * .6) & (n[1] < .6), wt, vast)
            for c in ((-.55, .55) if True else ()):
                k = voor & (np.abs(x - c) < .22) & (y > .32) & (y < .70); vast = np.where(k, wt, vast); k &= (np.abs(x - c) < .22 - px) & (y > .32 + px) & (y < .70 - px); vast = np.where(k, np.where((x - c) - (y - .5) < 0, ra, ra + 1), vast); vast = np.where(k & ((y > .70 - 1.4 * px) | (x - c < -.22 + 1.6 * px)), dk + 3, vast); k = voor & (np.abs(x - c) < .25) & (y > .24) & (y < .33); vast = np.where(k, np.where(np.sin(x * 60) > .2, ma, gn + 2), vast)
            k = voor & (np.abs(x) < .215) & (y < .70); vast = np.where(k, dk, vast); k &= (np.abs(x) < .215 - px) & (y < .70 - px); dc = (dk + 1, dk + 2) if muur == bl else (ra, ra + 1); vast = np.where(k, np.where(x < .05, dc[0], dc[1]), vast); vast = np.where(k & ((y > .70 - 1.4 * px) | (x < -.215 + 1.6 * px)), dk + 3, vast); k = voor & (np.abs(x - .09) < px * .6) & (np.abs(y - .32) < px * .6); vast = np.where(k, wt, vast)
            k = ~voor & (nx > .5) & (np.abs(z + .02) < .22) & (y > .34) & (y < .68); vast = np.where(k, ra + 1, vast); vast = np.where(n[1] > .6, wt, vast); return li, vast
        def dt(p, n, li):
            x, y, z = lok(p); px = p[2] / O.f / w; h = y - .86; cs, sn_ = np.cos(hk), np.sin(hk); nx = n[0] * cs - n[2] * sn_; gevel_ = np.abs(nx) > .6; vast = np.full(len(li), -1); li = np.where(gevel_, .30, .66 - .30 * (z > 0)); rij = np.floor(h / .31); f = h / .31 - rij; X = (x + .5 * .22 * (rij % 2)) / .22; e = np.abs(X - np.floor(X) - .5) * .22; li = np.where(~gevel_ & (f < 1.3 * px / .31) & (rij > 0), li - .26, li); li = np.where(~gevel_ & (.11 - e < px * .55), li - .18, li); li = np.where(~gevel_ & (f > 1 - 1.2 * px / .31), li + .2, li)
            vast = np.where(gevel_ & (h * .736 + np.abs(z) * .677 < .582 - .09), muur + 2, vast); vast = np.where((h < px) & ~gevel_, dk + 2, vast); return np.where((n[1] > .8), .95, li), np.where((n[1] > .92) & (kier(y) < .06), dk, vast)
        def stoep(p): x, y, z = lok(p); return doos3((x, y, z), (0, .03, -.74), (.30, .055, .12), .01) * w * .8
        c = g + (0, .8 * w, 0); return [Ding(stoep, c, 1.9 * w, Mat(wt, 4, [.70, .40, .20]), groep=groep), Ding(m_, c, 1.9 * w, Mat(muur, 4, [.70, .48, .20], tex=mt), groep=groep), Ding(d_, c, 1.9 * w, Mat(dk, 4, [.80, .56, .34], tex=dt), groep=groep + 1)]
    # bosrand rond het stadje
    b[(yy > 36) & (yy < 50)] = gn + 3
    for x, y, a in ((4, 27, 11), (22, 32, 7), (37, 28, 9), (62, 31, 8), (78, 25, 12), (99, 32, 7), (118, 30, 8), (150, 33, 7), (166, 27, 10), (187, 32, 7), (203, 24, 12), (226, 31, 8), (243, 30, 9)): boomkroon(b, x, y, a, [gn + 1, gn + 2, gn + 2, gn + 3, gn + 3], a > 9)
    for x, y, a in ((14, 40, 7), (30, 36, 11), (52, 41, 6), (66, 38, 9), (88, 37, 10), (107, 41, 6.5), (140, 41, 7), (153, 36, 11), (174, 41, 6), (184, 38, 9), (200, 41, 7), (213, 36, 11), (234, 40, 7), (249, 37, 10)): boomkroon(b, x, y, a, [gn, gn + 1, gn + 2, gn + 3, gn + 4], a > 6.5)
    for x, y, a in ((2, 46, 5), (24, 47, 4), (74, 46, 5.5), (92, 47, 4), (104, 46, 4.6), (143, 46, 5), (158, 47, 4), (170, 46, 5.6), (190, 47, 4.4), (202, 46, 5), (244, 47, 4)): boomkroon(b, x, y, a, [gn + 1, gn + 2, gn + 3, gn + 3, gn + 4])
    b[(yy > 48) & (yy < 51)] = gn + 4; b[(yy > 50) & (yy < 60)] = L; X = np.arange(W); rm = np.round(50 + .8 * np.sin(X * 2 * np.pi / 51.2) + .6 * np.sin(X * 2 * np.pi / 19.7 + 1))[None]; b[(yy >= rm) & (yy < 60)] = L; b[yy == rm] = gn
    # een gat in de lucht: de hemel is een schil met dikte, erachter ligt een leeg raster dat naar een punt loopt
    trap = [(126, 3), (134, 3), (134, 1), (154, 1), (154, 4), (164, 4), (164, 9), (168, 9), (168, 14), (160, 14), (160, 18), (148, 18), (148, 15), (138, 15), (138, 11), (130, 11), (130, 7), (126, 7)]
    gt_ = vlak(trap); b[gt_] = zw; vx, vy = 147., 9.; ax_, ay_ = np.abs(xx + .5 - vx) / 24, np.abs(yy + .5 - vy) / 10; rr = np.maximum(ax_, ay_); bn = gt_
    ring = (rr > .20).astype(int) + (rr > .42) + (rr > .78); k = bn & (ring != np.roll(ring, 1, 1)) & (ax_ > ay_) | bn & (ring != np.roll(ring, 1, 0)) & (ay_ >= ax_)
    for sx_, sy_ in ((1, 1), (1, -1), (-1, 1), (-1, -1)): k |= lijn([(vx + 4.8 * sx_, vy + 2 * sy_), (vx + 26 * sx_, vy + 10.8 * sy_)]) & bn & (rr > .2)
    b[k] = (lijn_ + (ring % 2))[k]
    ri_ = gt_ & (~np.roll(gt_, 1, 0) | ~np.roll(gt_, 1, 1)); b[ri_] = bl + 2; q = np.roll(ri_, 1, 0) & np.roll(gt_, 1, 0) & gt_ & ~ri_; b[q] = bl + 3; b[~gt_ & (np.roll(gt_, 1, 0) | np.roll(gt_, 1, 1))] = wt
    # het zandpad van de kaart
    mid = np.interp(yy, [50, 58, 75, 112], [119, 120, 118, 116]); hw = np.interp(yy, [50, 54, 70, 90, 112], [5, 6.5, 10, 14, 20]) + 1.1 * np.sin(yy * .34) + .5 * np.sin(yy * .9); e_ = np.abs(xx - mid) - hw; pad = (yy > 53) & (e_ < 0); b[pad] = pa; b[pad & (e_ > -1.6)] = pa + 1; q = ~pad & (np.roll(pad, -1, 1) | np.roll(pad, 1, 1)) & (yy > 54); b[q & (np.sin(yy * 1.7) > -.3)] = gn + 1
    for x, y in ((113, 63), (121, 68), (112, 74), (124, 60), (110, 92), (121, 97), (112, 105), (126, 106)): b[(yy == y) & (xx >= x) & (xx < x + 3)] = pa + 1; b[(yy == y + 1) & (xx == x + 1)] = pa + 1
    # een vierkant stuk wereld is losgeraakt en zweeft boven zijn eigen gat
    G0 = O.grond(24, 88); GQ = G0[2] / O.f; GH = .50; GA, GB, GD = 17 * GQ, 1.75, .80; dsx, dsy = (KX + .5 - O.cx) / O.f, (yy[:, :1] + .5 - O.yh) / O.f; ZG = O.eh / np.maximum(dsy, 1e-3); DX = np.broadcast_to(dsx[None], (H, W)); DY = np.broadcast_to(-dsy, (H, W)); XG = DX * ZG; ZG = np.broadcast_to(ZG, (H, W))
    c_, s_ = np.cos(GH), np.sin(GH); lx, lz = (XG - G0[0]) * c_ - (ZG - G0[2]) * s_, (XG - G0[0]) * s_ + (ZG - G0[2]) * c_; gat_ = (np.abs(lx) < GA) & (np.abs(lz) < GB) & (yy > 60); rx, rz = DX * c_ - s_, DX * s_ + c_
    with np.errstate(divide='ignore'): tz, tx, tb = (GB - lz) / rz, np.where(rx > 0, (GA - lx) / rx, (-GA - lx) / rx), GD / np.maximum(-DY, 1e-6)
    tt = np.minimum(np.minimum(tz, tx), tb); diep_ = -DY * tt; kl = np.where(tt == tb, zw, np.where(tt == tz, er + 1, er + 2)); kl = np.where((tt != tb) & (diep_ < .30), np.where(tt == tz, gn + 2, gn + 3), kl); kl = np.where((tt != tb) & (diep_ > GD * .72), er + 3, kl)
    kx_, kz_ = lx + rx * tt, lz + rz * tt; ras = np.maximum(np.abs(kx_) - GA, np.abs(kz_) - GB) > -.55; q = ~ras & (np.roll(ras, 1, 0) | np.roll(ras, 1, 1) | np.roll(ras, -1, 1) | np.roll(ras, -1, 0)) & (tt == tb); kl = np.where(q, lijn_ + 1, kl); b[gat_] = kl[gat_]; lip = ~gat_ & (np.roll(gat_, -1, 0) | np.roll(gat_, 1, 0) | np.roll(gat_, 1, 1) | np.roll(gat_, -1, 1)) & (yy > 60); b[lip] = gn
    kaal = b.copy()

    # blokken: de kapotte tegels van de kaart als echte dozen, met op elk vlak een patroon (strepen, dambord, tweedeling)
    def blok(c, a, hk, fam, pat, groep):
        """c = midden in de wereld, a = halve ribbe, fam = kleurfamilie, pat = patroon"""
        c = np.array(c, float); lo = lambda p: draai(p, c, hk)
        def f(p): return doos3(lo(p) - 0 * p if False else np.array(draai(p, c, hk)), (0, 0, 0), (a, a, a), a * .04) * .9
        def tex(p, n, li):
            x, y, z = [q / a for q in lo(p)]; cs, sn_ = np.cos(hk), np.sin(hk); nz = n[0] * sn_ + n[2] * cs; top_ = n[1] > .6; voor = ~top_ & (nz < -.6); ton = np.where(top_, 0, np.where(voor, 1, 2)); u = np.where(top_ | voor, x, z); v = np.where(top_, z, y); a1, a2 = fam
            if pat == 0: w_ = np.floor((v + 1) * 2.0) % 2 == 1
            elif pat == 1: w_ = (np.floor((u + 1) * 1.5) + np.floor((v + 1) * 1.5)) % 2 == 1
            else: w_ = u > 0
            return li, np.where(w_, np.array(a2)[ton], np.array(a1)[ton])
        return Ding(f, c, a * 1.8, Mat(ma, 3, tex=tex), groep=groep)
    FM = {'m': ((ma, ma + 1, ma + 2), (wt, wt + 1, wt + 3)), 'b': ((bl, bl + 1, bl + 2), (wt, wt + 1, wt + 3)), 'o': ((dk, dk + 1, dk + 2), (pa, pa, pa + 1)), 'p': ((bl, bl + 1, bl + 3), (ma, ma + 1, ma + 2))}
    def op(sx, sy, px, laag, a_=None):
        """plek boven de grond: sx, sy = voet, px = halve ribbe in beeldpunten, laag = hoeveel blokken hoog"""
        g = O.grond(sx, sy); q = g[2] / O.f; return (g[0], (px * (2 * laag + 1)) * q, g[2]), px * q
    def brok(sx, sy, rij, px, hk, groep): return [blok((lambda c: (c[0] + dx * 2 * q * np.cos(hk), c[1], c[2] - dx * 2 * q * np.sin(hk)))(op(sx, sy, px, l)[0]), q, hk, FM[f], p, groep + i) for i, (dx, l, f, p) in enumerate(rij) for q in (op(sx, sy, px, l)[1],)]
    def losblok(sx, sy, z, px, hk, fam, pat, groep): return blok(((sx - O.cx) * z / O.f, O.eh - (sy - O.yh) * z / O.f, z), px * z / O.f, hk, FM[fam], pat, groep)
    def eiland(op_):
        c = G0 + (0, op_ - .75, 0)
        def f(p): x, y, z = draai(p, c, GH + .10); return doos3((x, y, z), (0, 0, 0), (GA * .92, .75, GB * .92), .04) * .85
        def tex(p, n, li):
            x, y, z = draai(p, c, GH + .10); u = np.where(np.abs(n[2]) > np.abs(n[0]), x, z); top_ = n[1] > .6; voor = n[2] < -.6; fr = .75 - y < .38 + .16 * np.sin(u * 5) + .10 * np.sin(u * 11); vast = np.where(voor, er + 1, er + 2); vast = np.where((y < -.42 + .10 * np.sin(u * 4)) & ~top_, vast + 1, vast); vast = np.where(fr, np.where(voor, gn + 1, gn + 2), vast); rnd = np.minimum(GA * .92 - np.abs(x), GB * .92 - np.abs(z)) < .26; return li, np.where(top_, np.where(rnd, gn, gn + 1), vast)
        return Ding(f, c, 7., Mat(er, 4, tex=tex), groep=90)
    def boompje(sx, voet, h, hk, groep):
        """een boom van de kaart die in blokken is uitgevallen: stam en trossen als dobbelstenen, elk met een licht bovenvlak"""
        g = O.grond(sx, voet); q = g[2] / O.f; U = []
        for dx, dy, dz, a in ((0, 1.62, 0, 1.0), (-.95, 1.35, -.2, .62), (.95, 1.45, .1, .66), (.25, 2.62, .1, .60), (-.35, 2.30, -.7, .45), (.55, .95, -.75, .42)): U.append((dx, dy, dz, a))
        w = h * q / 3.3
        def f(p): x, y, z = [k / w for k in draai(p, g, hk)]; return np.min([doos3((x, y, z), (dx, dy, dz), (a * .62, a * .62, a * .62), .02) for dx, dy, dz, a in U], 0) * w * .9
        def st_(p): x, y, z = [k / w for k in draai(p, g, hk)]; return doos3((x, y, z), (0, .5, 0), (.22, .56, .22), .02) * w * .9
        def tex(p, n, li): cs, sn_ = np.cos(hk), np.sin(hk); nz = n[0] * sn_ + n[2] * cs; return li, np.where(n[1] > .6, gn, np.where(nz < -.6, gn + 1, gn + 3))
        def ts(p, n, li): cs, sn_ = np.cos(hk), np.sin(hk); nz = n[0] * sn_ + n[2] * cs; return li, np.where(nz < -.6, er + 1, er + 2)
        c = g + (0, 1.6 * w, 0); return [Ding(st_, c, 3 * w, Mat(er, 4, tex=ts), groep=groep), Ding(f, c, 3 * w, Mat(gn, 4, tex=tex), groep=groep + 1)]
    # bloemstruikjes van de kaart, elk met een eigen maat en bloemkleur
    def struik(b, x, y, a, bloem):
        b[(ell(x + a * .5, y + .4, a * 1.35, a * .34) < 1) & (b == L)] = sg; trossen(b, [(x - a * .55, y - a * .40, a * .62, a * .50), (x + a * .55, y - a * .38, a * .58, a * .48), (x, y - a * .72, a * .72, a * .60)], gn, (.74, .30, -.12, -.55), (.07, 7), 1)
        for u, v in ((-.6, -.5), (.05, -1.0), (.5, -.45)): X_, Y = int(x + u * a), int(y + v * a); b[Y, X_:X_ + 2] = bloem; b[Y + 1, X_:X_ + 2] = (bloem + 1, gn + 3)
    ST = ((66, 82, 5.6, wt), (57, 92, 4, wt), (146, 102, 6.5, wt), (237, 100, 6.5, wt), (217, 92, 3.8, wt))

    VAST = huis(215, 51, 15, -.34, wt, 20) + huis(44, 56, 18, .30, wt, 30) + boompje(77, 63, 30, .5, 40) + brok(186, 105, [(0, 0, 'm', 1), (1, 0, 'b', 0)], 4.6, .42, 50) + brok(97, 74, [(0, 0, 'b', 1), (1, 0, 'o', 0), (0, 1, 'm', 0)], 4., .42, 60)

    def beeld(sn, hoog, zw_):
        """een heel beeld: sn = verschuiving van de plakken van het blauwe huis, hoog = hoogte van het losse stuk wereld, zw_ = stand van de zwevende blokken"""
        b = kaal.copy(); D = huis(115, 52.5, 18.5, .34, bl, 10, ((.44, .98), sn)) + VAST + [eiland(hoog)] + [losblok(156, 12 + zw_, 60, 3.6, .5 + .10 * zw_, 'm', 1, 80), losblok(176, 13 - zw_, 60, 3.2, .4 - .10 * zw_, 'o', 0, 81), losblok(147, 24 + 1.4 * zw_, 60, 3.2, .6 + .12 * zw_, 'b', 2, 82)]
        r = reken(O, D); q = (r['idn'] == -2) & (r['sch'] < .5) & (yy > 50); b[q & (b == L)] = sg; b[q & (b == pa)] = pa + 1; b[q & np.isin(b, (er + 1, er + 2))] += 1; zet(b, r, D, zw, 2)
        for q in ST: struik(b, *q)
        for x, y, h in ((62, 72, 5), (68, 74, 5), (166, 98, 5), (212, 99, 6), (218, 101, 5), (228, 88, 5), (206, 108, 6), (8, 104, 5)): b[(ell(x + h * .3, y + .4, h * .8, max(1, h * .16)) < 1) & (b == L)] = sg; sprietjes(b, x, y, h, (gn, gn + 1, gn + 3), 5)
        # strijdplekken: graszoden op aarde; bij een paar stukken van de rand laadde de verkeerde tegel
        for p_, sd, kap in ((FOE, 5, ((136, 'm'), (160, 'b'), (200, 'o'))), (ME, 9, ((16, 'b'), (104, 'm')))):
            m, al = plaat(b, p_, (gn, gn + 1, gn + 2), (er + 1, er + 1, er + 2, er + 3), sg, sd, 8, .02, ((gn + 1, gn + 2, gn + 3), 4)); z = al & ~m; ho = np.zeros((H, W), int); lp = np.zeros(W, int)
            for y in range(H): lp = np.where(z[y], lp + 1, 0); ho[y] = lp
            for x, f in kap:
                (a0, a1, a2), (c0, c1, c2) = FM[f]; sch_ = dx_(p_[0]) / p_[2] > .35; k = z & (xx >= x) & (xx < x + 8); w_ = ((xx - x) // 4 + (ho - 1) // 4) % 2 == 1; b[k] = np.where(w_, np.where(sch_, c2, c1), np.where(sch_, a2, a1))[k]; q = k & (ho == 1); b[q] = np.where(w_, c0, a0)[q]; b[k & ((xx == x) | (xx == x + 7))] = zw
            for u, v, c in ((-.62, .30, 0), (-.30, -.45, 1), (.02, .42, 0), (.34, -.10, 1), (.68, .18, 0), (-.10, -.05, 1), (.55, -.55, 0), (-.72, -.20, 1), (.80, -.22, 1)):
                x, y = int(p_[0] + u * p_[2]), int(p_[1] + v * p_[3])
                for dx, dy in ((0, 0), (1, 0), (2, -1), (3, -1), (5, 0), (6, 0)):
                    if y + dy < H and m[y + dy, x + dx]: b[y + dy, x + dx] = gn + 2 if c == 0 else gn
            for x, y in ((p_[0] - p_[2] * .55, p_[1] - 3), (p_[0] + p_[2] * .5, p_[1] + 4), (p_[0] + p_[2] * .2, p_[1] - 7)): sprietjes(b, int(x), int(y), 4, (gn, gn, gn + 2), 3)
        return b
    b = beeld((0., .30, -.18), 2.5, 0.); s.img = b; hemellicht(s, ((96, 7, 5.5), (78, 16, 9), (212, 11, 8)), (wt, pa), (wt, wt + 1), 48, ((12, 6), (30, 12), (52, 4), (70, 9), (88, 5), (104, 12), (116, 3), (180, 6), (192, 14), (232, 5), (244, 12), (176, 17)))
    # films: het blauwe huis verspringt af en toe per plak, het stuk wereld deint, de blokken tuimelen langzaam
    dek = {t: s.anders.get(t, s.img) for t in range(3)}; over = lambda im: {t: np.where(dek[t] == b, im, dek[t]) for t in range(3)}
    def film(vak, beelden, *a): Q = [over(im) for im in beelden]; s.film(vak, {t: [q[t] for q in Q] for t in range(3)}, *a)
    recht, anders_ = beeld((0., 0., 0.), 2.5, 0.), beeld((.22, -.24, .26), 2.5, 0.)
    for v_ in ((88, 16, 64, 24), (88, 40, 64, 24)): film(v_, [b, recht, anders_], 6, [0, 1, 2, 1, 0], 260, 0)
    film((0, 48, 56, 56), [b, beeld((0., .30, -.18), 2.62, 0.), beeld((0., .30, -.18), 2.74, 0.)], 16, [0, 1, 2, 1], 0, 0)
    film((152, 0, 32, 24), [b, beeld((0., .30, -.18), 2.5, 1.), beeld((0., .30, -.18), 2.5, 2.)], 14, [0, 1, 2, 1], 0, 0)
    s.paletten = PALET.get(s.naam); return s


SCENES = [kratervallei, tafelberg, league, glitchcity]


def main():
    """vel: per scene dag, avond en nacht op 3x, en de dag in het gevechtsscherm met een grote en een kleine Pokemon"""
    from finale_fire import gevecht
    n = [f.__name__ for f in SCENES]; B, Hh = 720, 336; v = Image.new('RGB', (5 * (B + 8) + 8, len(n) * (Hh + 26) + 8), (24, 20, 28)); d = ImageDraw.Draw(v)
    for i, q in enumerate(n):
        y = 8 + i * (Hh + 26); im = [Image.open(f'{HIER}/beeld/{q}_{t}.png').convert('RGB').crop((0, 0, 240, 112)) for t in ('dag', 'avond', 'nacht')]; im += [gevecht(im[0], 'charizard', 'tyranitar'), gevecht(im[0], 'sandygast', 'growlithe')]
        for j, (a, lab) in enumerate(zip(im, ('dag', 'avond', 'nacht', 'gevecht, groot', 'gevecht, klein'))): d.text((8 + j * (B + 8), y), f'{q}: {lab}', fill=(255, 226, 150)); v.paste(a.crop((0, 0, 240, 112)).resize((B, Hh), 0), (8 + j * (B + 8), y + 14))
    v.save(f'{HIER}/vel_g3_steen.png'); print('vel_g3_steen.png', v.size)


if __name__ == '__main__': main()
