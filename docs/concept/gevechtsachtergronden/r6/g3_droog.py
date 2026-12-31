"""Ronde 6, reeks 3, groep droog: Rocoto Road (laguneroute), San Picante (woestijndorp), Terrazul (kloofdorp) en Buenas Tazas (koffiedorp).
Rotswanden, huizen, trappen, ovens, karren en keien staan als driedimensionale dingen in de ruimte en worden per pixel doorgerekend (`reken` en `zet` uit g3_steen.py: camera, licht van
linksboven, slagschaduw), daarna teruggebracht tot vaste tinten per materiaal. Bladeren, water, wasgoed en vuur zijn daaroverheen getekend.
Gebruik: python3 bouw.py g3_droog [scene]; daarna python3 g3_droog.py voor het vel met het gevechtsscherm."""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import heel, schijf, L, W, H, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_
from droom import kls, ell, tint, trossen, plaat, boomkroon, buis2, sprietjes
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, veel, afstand
from g3_steen import start, norm, Oog, reken, zet, draai, hemellicht, SOL, KX
mx, mn = np.maximum, np.minimum
X_ = np.arange(W)


# ================================================================ gereedschap: alles wordt gemeten in beeldpunten op de plek waar het staat
class Bouw:
    def __init__(o, oog): o.O, o.D, o.gr = oog, [], 0
    def plek(o, sx, sy, y=0.):
        """punt op hoogte y (wereld) dat op beeldpunt (sx, sy) valt, en hoe groot een beeldpunt daar is"""
        z = o.O.f * (o.O.eh - y) / (sy - o.O.yh); return np.array([(sx - o.O.cx) * z / o.O.f, y, z]), z / o.O.f
    def groep(o): o.gr += 1; return o.gr
    def erbij(o, c, q, a, f, r_, mat, groep=None, rand=True, hoog=0., werp=True, tex=None):
        """f krijgt het punt in beeldpunten in het eigen stelsel (x breed, y omhoog, z van je af); tex(p, n, licht, vast) idem"""
        if tex is not None:
            def t(p, n, li): cs, sn = np.cos(a), np.sin(a); return tex(draai(p, c, a) / q, np.stack([n[0] * cs - n[2] * sn, n[1], n[0] * sn + n[2] * cs]), li, np.full(len(li), -1))
            mat = Mat(mat.k, mat.n, mat.grens, tex=t)
        o.D.append(Ding(lambda p: f(draai(p, c, a) / q) * q, c + (0, hoog * q, 0), r_ * q, mat, rand=rand, groep=groep if groep is not None else o.groep(), werp=werp)); return len(o.D) - 1


def rond(p, c, r, y0, y1, taps=0.):
    """staande cilinder; taps = hoeveel smaller bovenaan"""
    t = np.clip((p[1] - y0) / (y1 - y0), 0, 1); return mx(np.hypot(p[0] - c[0], p[2] - c[1]) - r * (1 - taps * t), mx(y0 - p[1], p[1] - y1))


def omwenteling(p, prof):
    """lichaam om de staande as: prof = lijst (straal, hoogte)"""
    return veel(np.hypot(p[0], p[2]), p[1], [(0, prof[0][1])] + list(prof) + [(0, prof[-1][1])])


def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def zijden(n): return n[1] > .6, (n[2] < -.6) & (n[1] <= .6), (n[0] > .6) & (n[1] <= .6), (n[0] < -.6) & (n[1] <= .6)


def raam(v, m, u, y, x0, y0, b, h, ra, kz):
    """diep raam in vlak m: donkere bovenrand en linkerrand (de dagkant), glas in twee tinten, een lichte dorpel"""
    i = m & (np.abs(u - x0) < b / 2) & (y > y0) & (y < y0 + h); v = np.where(i, np.where((u - x0) * .9 < y - y0 - h / 2, ra, ra + 1), v); v = np.where(i & ((y > y0 + h - 1.05) | (u < x0 - b / 2 + 1.05)), kz[1], v)
    d = m & (np.abs(u - x0) < b / 2 + .8) & (y <= y0) & (y > y0 - 1.05); return np.where(d, kz[0], v)


def deur(v, m, u, y, x0, b, h, c, kz, ra=None):
    """deur in een diepe neg: lijst (kz[0]), schaduw links en boven, paneel in twee tinten en een ruitje"""
    m = m & (y > -.6); i = m & (np.abs(u - x0) < b / 2 + 1) & (y < h + 1); v = np.where(i, kz[0], v); i = m & (np.abs(u - x0) < b / 2) & (y < h); v = np.where(i, np.where(u > x0 + b * .22, c + 1, c), v); v = np.where(i & ((y > h - 1.05) | (u < x0 - b / 2 + 1.05)), kz[1], v)
    if ra is not None: v = np.where(m & (np.abs(u - x0 - .5) < b * .22) & (np.abs(y - h * .62) < h * .14), ra, v)
    return v


def klif(B, plan, y0, hg, k, seed, soort='pijler', breed=(3., 9.), diep=2.2, richels=(.55,), top_=None, puin=1., achter=14., eind=1., groep=None, band=None):
    """rotswand langs een lijn in plattegrond (x, z). De tint volgt de vorm: licht van links, elke bult loopt van licht via vlak naar schaduw, en die banen lopen door van boven tot onder.
    'pijler' = ongelijke pijlers naast elkaar; 'spleet' = brede, hoge stukken met diepe, donkere spleten; 'laag' = doorlopende, licht golvende aardlagen (hard en zacht) in een bochtige, uitgesleten wand.
    richels = hoogtes (deel van hg) waar een richel doorloopt; puin = hoogte van de puinwaaiers aan de voet; band = eerste tint van een bleke laag; top_ = (rand, vlak, schaduw) van de grond bovenop"""
    r = np.random.default_rng(seed); q0 = np.array(plan, float); x0, x1 = q0[0, 0] - 4, q0[-1, 0] + 4; front = lambda x: np.interp(x, q0[:, 0], q0[:, 1]); laag = soort == 'laag'
    X = [x0 - r.uniform(0, breed[1])]
    while X[-1] < x1 + 2: v_ = breed[0] + (breed[1] - breed[0]) * r.random() ** 1.3; X.append(X[-1] + (v_ if len(X) < 2 or abs(v_ - (X[-1] - X[-2])) > .8 else v_ * 1.5))
    X = np.array(X); n = len(X) - 1; ww = np.diff(X); uit = r.uniform(.30, 1., n); uit[1::2] *= .62; fs = r.uniform(0, 6.28, 8); GL = (0, .18, .40, .72, .90, 1.)
    def xx_(x, y): h = y - y0; return x + .20 * np.sin(h * .9 + fs[0]) + .10 * np.sin(h * 2.1 + x * .2 + fs[1]) - .05 * h
    def vak(x): i = np.clip(np.searchsorted(X, x, 'right') - 1, 0, n - 1); return i, np.clip((x - X[i]) / ww[i], 0, 1)
    golf = lambda x: .62 * np.sin(x * .24 + fs[2]) + .34 * np.sin(x * .53 + fs[3]) + .13 * np.sin(x * 1.25 + fs[4])
    def bult(x, y):
        if laag: return diep * (.5 + .5 * golf(x))
        i, u = vak(xx_(x, y)); vorm = np.interp(u, GL, (0, .74, 1., .92, .55, 0)) if soort == 'pijler' else np.interp(u, (0, .05, .14, .40, .78, .93, 1.), (-1.1, 0, .80, 1., .88, .45, -1.1)); return diep * uit[i] * vorm * np.minimum(ww[i] / 4., 1)
    RH = np.array(richels) * hg; deuk = lambda x: .20 * np.sin(x * .38 + fs[5]) + .10 * np.sin(x * 1.1 + fs[6]) + .02 * x * laag
    def trede(x, y): h = y - y0 + deuk(x); return np.searchsorted(RH, h, 'right'), h
    KG = []                                                                 # puinwaaiers: onder de spleten, ongelijk van maat
    if puin:
        x = x0 + r.uniform(6, 8)
        while x < x1 - 6.5: R = r.uniform(1.4, 3.4); KG.append((x, R, puin * hg * r.uniform(.12, .30))); x += R * r.uniform(1.6, 3.4)
    def kant(y, s_): w = np.clip((y - y0) / hg, 0, 1); return (.24 * w + .10 * np.sin(w * 6.5 + seed * s_) + .05 * np.sin(w * 15 + s_)) * hg * eind
    def kegel(p, i): x, R, h = KG[i]; z = front(x) - bult(np.array([x]), np.array([y0]))[0] * .5; return (p[1] - y0 - h * (1 - np.hypot(p[0] - x, (p[2] - z) * .9) / R) - .06 * np.sin(p[0] * 3 + i)) * .7
    def f(p):
        x, y, z = p; j, h = trede(x, y); terug = .42 * j
        if laag: hard = j % 2 == 0; terug = .28 * j + .55 * ~hard
        d = front(x) - bult(x, y) + terug + .10 * h / hg - z; rand = y - y0 - hg - .16 * np.sin(x * .5 + seed) - .09 * np.sin(x * 1.3 + z * .3); w = mx(mx(d * .5, rand * .8), mx(z - front(x) - achter, mx(x0 + 4 + kant(y, 1) - x, x - x1 + 4 + kant(y, 2)) * .8))
        for i in range(len(KG)): w = mn(w, mx(mx(kegel(p, i), y0 - y), z - front(x) - 3))
        return w
    def tex(p, nn, li):
        x, y, z = p; e = z / B.O.f; j, h = trede(x, y); v = np.full(len(li), -1); bv = nn[1] > .62; hoogst = y > y0 + hg - .5
        if laag:
            xg = x + .55 * h + .50 * np.sin(h * 2.3 + x * .15) + .22 * np.sin(h * 5.1); gg = lambda x: .62 * np.sin(x * .24 + fs[2]) + .30 * np.sin(x * .53 + fs[3]); s_ = gg(xg + .5) - gg(xg - .5); hard = j % 2 == 0; T = np.where(s_ > .10, 0, np.where(s_ > -.13, 1, 2)) + ~hard
        else:
            i, u = vak(xx_(x, y)); T = np.where(u < .30, 0, np.where(u < .66, 1, np.where(u < .88, 2, 3))); vorig = uit[np.clip(i - 1, 0, n - 1)] > uit[i] + .18; T = np.where(vorig & (u < .42), np.where(u < .20, 2, 1), T); T = np.where((ww[i] < 2.6) & (T < 2), T + 1, T)
            mid = (ww[i] > 5.2) & (h > hg * (.10 + .3 * (i % 3) / 2)) & (h < hg * np.where(i % 2, .92, .50)); c_ = .47 + .016 * np.sin(h * 2.6 + i) + .012 * h; T = np.where(mid & (u > c_) & (u < c_ + 1.15 * e / ww[i]), mn(T + 2, 4), T); T = np.where(mid & (u >= c_ + 1.15 * e / ww[i]) & (u < c_ + 2.3 * e / ww[i]), 0, T)
            if soort == 'spleet': T = np.where((u < 1.0 * e / ww[i]) | (u > 1 - 1.9 * e / ww[i]), 4, T)
            else: T = np.where(u > 1 - 1.05 * e / ww[i], 4, T)
        T = np.where(li < .16, mx(T, 3), T)
        for m_, rh in enumerate(RH):                                        # richel: lichte bovenrand, schaduw eronder; hij loopt over de pijlers heen maar is hier en daar afgebroken
            g = h - rh; aan = np.sin(x * .33 + m_ * 2.4 + fs[7]) + .5 * np.sin(x * .9 + m_) > (-.55 if not laag else -9.); T = np.where(aan & (g < 0) & (g > -1.1 * e) & (T < 4), mx(T - 1, 0) if not laag else np.where(m_ % 2 == 0, T, mx(T - 1, 0)), T); T = np.where(aan & (g >= 0) & (g < 1.2 * e) & (T < 4) & ((m_ % 2 == 1) | (not laag)), mn(T + 1, 4) if laag else T, T)
            T = np.where(aan & (g < -1.1 * e) & (g > -2.4 * e) & (T < 3) & (not laag), T + 1, T); T = np.where(laag & (m_ % 2 == 1) & (g < 0) & (g > -1.9 * e), mn(T + 1, 4), T)
        if not laag: T = np.where(nn[0] < -.80, 1, np.where(nn[0] > .80, 3, T))      # de kopse kant van de wand: een rustig vlak
        T = np.where((y - y0 < 1.2 * e), mn(T + 1, 4), T); v = k + mn(T, 4)
        if band is not None: q = laag & (j == band[1]); v = np.where(q, band[0] + mn(T, 2), v)
        for i, (cx, R, hh) in enumerate(KG):
            q = (kegel(p, i) < .05) & (y < y0 + hh + .1); u = (x - cx) / R + .10 * np.sin(y * 5 + i); v = np.where(q, k + np.where(u < -.25, 0, np.where(u < .35, 1, 2)), v)
        v = np.where(bv & ~hoogst & (y > y0 + hg * .34), k, v)
        if top_ is not None: v = np.where(bv & hoogst, np.where((li < .52) & (z > front(x) + .8), top_[-1], np.where(z < front(x) - bult(x, y) + 5.5 * e, top_[0], top_[1])), v)
        return li, v
    m_ = np.array([(q0[0, 0] + q0[-1, 0]) / 2, y0 + hg / 2, q0[:, 1].mean() + achter / 2]); R_ = np.hypot(np.ptp(q0[:, 0]), achter + np.ptp(q0[:, 1])) / 2 + hg + 4
    B.D.append(Ding(f, m_, R_, Mat(k, 5, tex=tex), groep=groep if groep is not None else B.groep(), rand=False)); return len(B.D) - 1


def bankklif(B, plan, y0, hg, k, bleek, top_, neuzen, lagen, breuken, puin, achter=26.):
    """lage klif van harde en zachte banken. neuzen = (x0, x1, uit): stukken die naar voren steken, met een smalle lichte linkerkant, een vlakke voorkant en een schaduwkant rechts; ertussen liggen inhammen, donker naast de neus links ervan.
    lagen = (hoogte van de onderkant als deel van hg, soort) van onder naar boven, soort 'h' = hard, 'z' = zacht (springt terug), 'b' = bleke bank; breuken = (x, van, tot); puin = (x, straal, hoogte)"""
    q0 = np.array(plan, float); xl, xr = q0[0, 0] - 4, q0[-1, 0] + 4; front = lambda x: np.interp(x, q0[:, 0], q0[:, 1]); N = np.array(neuzen, float); LO = np.array([a for a, _ in lagen]) * hg; SO = np.array([s for _, s in lagen])
    golf = lambda x, m: .30 * np.sin(x * .17 + m * .7) + .17 * np.sin(x * .43 + m * 2.3) + .05 * np.sin(x * 1.3 + m)
    def laag(x, y):
        h = y - y0; j = np.zeros(np.shape(h), int); on = np.zeros(np.shape(h)); bo = np.full(np.shape(h), hg)
        for m in range(1, len(LO)): g = LO[m] + golf(x, m); q = h >= g; j = np.where(q, m, j); on = np.where(q, g, on); bo = np.where(~q & (bo == hg), g, bo)
        return j, h - on, bo - h
    def neus(x, y, j):                                                      # welke neus; afstand tot linker- en rechterkant (negatief = inham). De randen verspringen per laag
        r_ = .17 * (hg - y + y0) + np.array([.0, -.35, .15, -.3, .1, .2])[j] + .12 * np.sin(y * 3.1 + x * .2); i = np.clip(np.searchsorted(N[:, 0], x + r_, 'right') - 1, 0, len(N) - 1); return i, x + r_ - N[i, 0], N[i, 1] + r_ - x
    def f(p):
        x, y, z = p; j, _, _ = laag(x, y); i, a, b = neus(x, y, j); uit = N[i, 2] * np.clip(np.minimum(a / .8, b / 1.5), 0, 1) - .45 * (SO[j] == 'z')
        rand = y - y0 - hg - .16 * np.sin(x * .5 + 1) - .10 * np.sin(x * 1.3); w = mx(mx((front(x) - uit - z) * .45, rand * .8), mx(z - front(x) - achter, mx(xl - x, x - xr)))
        for i in range(len(puin)): w = mn(w, mx(mx(kegel(p, i), y0 - y), z - front(x) - 2))
        return w
    def kegel(p, i): x, R, h = puin[i]; z = front(x) - .6; return (p[1] - y0 - h * (1 - np.hypot(p[0] - x, (p[2] - z) * .8) / R) - .10 * np.sin(p[0] * 2.7 + i)) * .6
    def tex(p, nn, li):
        x, y, z = p; e = z / B.O.f; j, on, bo = laag(x, y); i, a, b = neus(x, y, j); s = SO[j]; inham = b < 0; sch = np.where(N[i, 2] > 3, 1.9, 1.2) + .25 * np.sin(j * 2.6 + i)
        T = np.where(a < 2.6 * e, 0, np.where(b < sch, 3, np.where((N[i, 2] > 3) & (b < sch + (N[i, 1] - N[i, 0]) * .30), 2, 1))); br = np.where(i + 1 < len(N), N[np.minimum(i + 1, len(N) - 1), 0], xr) - N[i, 1]; T = np.where(inham, np.where(-b < br * .30, 4, 3), T)
        T = np.where((s == 'z') & (T < 3), T + 1, T); vlak = ~inham & (b >= sch)
        T = np.where(vlak & (s != 'z') & (bo < 1.15 * e), 0, T); T = np.where(vlak & (s != 'z') & (on < 1.15 * e) & (j > 0), 2, T); T = np.where((s == 'z') & (bo < 1.3 * e), mn(T + 1, 4), T)
        for m, (xb, van, tot) in enumerate(breuken):
            h = (y - y0) / hg; d = x - xb - .22 * np.where(h > (van + tot) / 2, 1, -1); q = (h > van) & (h < tot) & vlak; T = np.where(q & (d > 0) & (d < 2. * e), 4, T); T = np.where(q & (d >= 2. * e) & (d < 3.3 * e), 0, T)
        v = k + T; v = np.where(s == 'b', bleek + np.array([0, 1, 1, 2, 2])[T], v); v = np.where((s == 'b') & (T == 4), k + 4, v)
        for n_, (cx, R, hh) in enumerate(puin): q = (kegel(p, n_) < .05) & (y < y0 + hh + .15); u = (x - cx) / R; v = np.where(q, k + np.where(u < -.15, 0, np.where(u < .40, 1, 2)), v)
        boven = (nn[1] > .62) & (y > y0 + hg - .5); return li, np.where(boven, np.where(z < front(x) - N[i, 2] * ~inham + 5. * e, top_[0], np.where((li < .5) & (z > front(x) + .8), top_[2], top_[1])), v)
    B.D.append(Ding(f, np.array([(q0[0, 0] + q0[-1, 0]) / 2, y0 + hg / 2, q0[:, 1].mean() + achter / 2]), np.hypot(np.ptp(q0[:, 0]), achter + np.ptp(q0[:, 1])) / 2 + hg + 4, Mat(k, 5, tex=tex), groep=B.groep(), rand=False))


def trap3(B, sx, sy, y0, HK, br, lp, a, ho, groep, n=6, steen=0, leun=True):
    """trap in driekwart: treden, een dichte zijkant die de hoogte laat zien, en leuningen op palen. (sx, sy) = midden van de bovenste tree, recht onder op de grond; maten in beeldpunten, a = draaiing"""
    c, q = B.plek(sx, sy, y0); hoogte = lambda z: np.clip(np.floor((z / lp + 1) * n) + 1, 1, n) * HK / n
    def tex(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); f = np.abs((y * n / HK + .5) % 1 - .5); zij = (re | le) & (np.abs(x) > br - .6); v = np.where(f < .17, ho, ho + 2); v = np.where(zij, np.where(hoogte(z) - y < 1.5, ho + 1, np.where(le, ho + 2, ho + 3)), v)
        if steen: v = np.where(zij & (hoogte(z) - y >= 1.5), np.where((np.floor(y / 3.2) % 2 * 2.5 + z) % 5 < 1., ho + 4, ho + 2 + re), v)
        return li, v
    B.erbij(c, q, a, lambda p: mx(mx(p[1] - hoogte(p[2]), -p[1]), mx(np.abs(p[0]) - br, mx(-lp - p[2], p[2] - 7))) * .5, HK + lp + br, Mat(ho, 4), groep, hoog=HK / 2, tex=tex)
    if leun:
        def lat(p):
            d = np.full(p[0].shape, 99.)
            for s_ in (-1, 1):
                X = s_ * (br - .2)
                for z in (-lp + .8, -.6): y = 0 if z < -2 else HK; d = mn(d, staaf3(p, (X, y, z), (X, y + (HK / n if z < -2 else 0) + 7.4, z), 1.05))
                d = mn(d, staaf3(p, (X, HK / n + 5.6, -lp + .8), (X, HK + 5.6, -.6), .75))
            return d
        B.erbij(c, q, a, lat, HK + lp + br + 8, Mat(ho, 4, [.60, .40, .2]), groep + 1, hoog=HK / 2, tex=lambda p, nn, li, v: (li, np.where((-nn[0] * .6 + nn[1] * .6 - nn[2] * .3) > .30, ho, ho + 1)))


def keien(B, lijst, mat, groep=900):
    """rotsblokken zoals op de kaart: een schuine kop, een licht linkervlak, een voorvlak en een donker rechtervlak, elk een eigen vorm. lijst = (x, y, halve breedte, hoogte, draaiing, zaad)"""
    for i, (sx, sy, w, h, a, sd, *yh) in enumerate(lijst):
        c, q = B.plek(sx, sy, yh[0] if yh else 0.); r = np.random.default_rng(sd); j = lambda v: r.uniform(-v, v)
        V = [(-.95, .30 + j(.12), -.25, .86), (-.35 + j(.15), .30, -.9, .80), (.55 + j(.15), .22 + j(.1), -.8, .82), (.98, .26 + j(.1), .1, .84), (-.30 + j(.2), .95, -.25 + j(.15), .80 + j(.05)), (.42 + j(.15), .90, -.05, .84 + j(.06)), (-.70, .72, .1, .86 + j(.04)), (.80, .62, -.2, .86 + j(.05)), (.1, .4, 1, .9), (-.1 + j(.3), .62, -.8, .90 + j(.03))]
        V = [(np.array(v[:3]) / np.linalg.norm(v[:3]), v[3]) for v in V]
        def f(p, w=w, h=h, V=V):
            u = (p[0] / w, p[1] / h, p[2] / (w * .8)); m = None
            for v, k in V: e = v[0] * u[0] + v[1] * u[1] + v[2] * u[2] - k; m = e if m is None else -smin(-m, -e, .05)
            return mx(m, np.sqrt(u[0] ** 2 + u[1] ** 2 + u[2] ** 2) - 1.12) * min(w, h) * .65
        B.erbij(c, q, a, f, max(w, h) * 1.4, mat, groep + i)


def huis(B, sx, sy, y0, w, h, d, a, mu, C, dr, n=1, tank=None, hok=None, dak=True, bloem=None):
    """plat huis van de kaart: pleisterwerk op een voet van natuursteen, een witte dakrand om een verzonken dak, een watervat of een hokje erop, deur en ramen met een dorpel en bloembak.
    mu = vier tinten muur; C = (wit (4), glas (2), omtrek, groen of None); dr = deur (2)"""
    wt, ra, k_, gn = C; c, q = B.plek(sx, sy, y0); g = B.groep(); hh = h * n; kz = (wt, k_)
    def tx(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); u = np.where(vo, x, z); li = np.where(vo, .60, np.where(re, .30, .78)) - .22 * (y > hh - 1.7) * ~bo
        pl = (y < 3.2) & ~bo; v = np.where(pl, np.where(vo, wt + 1, np.where(re, wt + 2, wt)), v); v = np.where(pl & ((np.abs(((u + 40) % 5.2) - 1.) < .55) | (y < .6)), np.where(re, wt + 3, wt + 2), v); v = np.where((np.abs(y - 3.2) < .55) & ~bo, np.where(re, wt + 1, wt), v)
        for e in range(n):
            yv = e * h
            if e: v = np.where((np.abs(y - yv) < .85) & ~bo, np.where(re, wt + 2, wt), v); li = np.where((y < yv - .85) & (y > yv - 2.) & ~bo, li - .2, li)
            if e == 0: v = deur(v, vo, x, y, 0 if h > 9.8 else -w * .3, 4.4 if h > 9.8 else 3.6, min(9.4, h - 2.6), dr, kz, ra if h > 9.8 else None)
            else: v = deur(v, vo, x, y - yv, 0, 3.6, min(8., h - 3.4), dr, kz)
            for u0 in ((-w * .62, w * .62) if h > 9.8 else (w * .58,)):
                v = raam(v, vo, x, y, u0, yv + 4.4, 4.4, 4.6, ra, kz)
                if bloem is not None: i = vo & (np.abs(x - u0) < 3.) & (y <= yv + 4.6) & (y > yv + 2.5); v = np.where(i, np.where(y > yv + 3.5, np.where((np.abs(x - u0) < .9) | (np.abs(x - u0) > 2.1), bloem, gn), gn + 1), v)
            v = raam(v, re | le, z, y, 0, yv + 4.4, 4.8, 4.6, ra, kz)
        return li, v
    B.erbij(c, q, a, lambda p: doos3(p, (0, hh / 2, 0), (w, hh / 2, d), .3), hh + w + d, Mat(mu, 4, [.70, .46, .26]), g, hoog=hh / 2, tex=tx)
    if dak:
        rh = 2.4
        def rnd(p): return mx(doos3(p, (0, hh + rh / 2 - .4, 0), (w + 1., rh / 2 + .4, d + 1.), .2), -doos3(p, (0, hh + rh + .6, 0), (w - 1.1, rh, d - 1.1), .1))
        def rt(p, nn, li, v):
            x, y, z = p; bo, vo, re, le = zijden(nn); inn = (np.abs(x) < w - .7) & (np.abs(z) < d - .7)
            return li, np.where(bo & ~inn, wt, np.where(vo & ~inn, wt + (y < hh + rh - 1.3), np.where(re & ~inn, wt + 2, np.where(bo, np.where(li < .5, wt + 3, wt + 2), np.where(inn, wt + 3, v)))))
        B.erbij(c, q, a, rnd, w + d + 6, Mat(wt, 4, [.66, .42, .24]), g + 500, hoog=hh, tex=rt)
    if h > 9.8: B.erbij(c, q, a, lambda p: doos3(p, (0, .7, -d - 1.4), (3.6, .8, 1.6), .2), w + d, Mat(wt, 4, [.66, .42, .24]), g + 1100)
    if tank:
        tk, tx_, tz_ = tank
        def tt(p, nn, li, v): hk = np.arctan2(p[0] - tx_, -(p[2] - tz_)); bd = np.abs(p[1] - hh - 3.6) < .5; return li, np.where(nn[1] > .5, np.where(np.hypot(p[0] - tx_, p[2] - tz_) < 1.9, tk + 1, tk), np.where(hk < -.8, tk, np.where(hk < .45, tk + 1, tk + 2)) + 0 * bd)
        B.erbij(c, q, a, lambda p: mx(rond(p, (tx_, tz_), 3.1, hh, hh + 7.), np.hypot(p[0] - tx_, p[2] - tz_) * .5 + p[1] - hh - 7.4) * .8, 8, Mat(tk, 3), g + 900, hoog=hh + 3, tex=tt)
    if hok:
        hx, hz = hok
        def ht(p, nn, li, v): x, y, z = p; bo, vo, re, le = zijden(nn); i = vo & (np.abs(x - hx) < 1.3) & (y < hh + 5.); return li, np.where(bo, wt, np.where(i, dr + 1, np.where(vo, wt + 1, np.where(re, wt + 2, wt))))
        B.erbij(c, q, a, lambda p: doos3(p, (hx, hh + 3.6, hz), (3.4, 3.6, 3.), .2), 9, Mat(wt, 4), g + 900, hoog=hh + 3, tex=ht)
    return c, q, hh


def ton(B, sx, sy, w, h, ho, st, groep, y0=0., op=0., dx=0.):
    """houten ton: bolle duigen met twee ijzeren banden en een deksel. ho = vier tinten hout, st = twee tinten ijzer"""
    c, q = B.plek(sx, sy, y0)
    def tx(p, n, li, v):
        x = p[0] - dx; y = (p[1] - op) / h; s_ = np.sin(np.arctan2(x, -p[2])); t = np.where(s_ < -.70, 1, np.where(s_ < -.10, 0, np.where(s_ < .48, 1, 2))); t = np.where(np.min([np.abs(s_ - k) for k in (-.45, .10, .62)], 0) < .5 / w, mn(t + 1, 3), t); bd = (np.abs(y - .24) < .75 / h) | (np.abs(y - .76) < .75 / h); v = ho + t; v = np.where(bd, np.where(s_ < .2, st, st + 1), v); r_ = np.hypot(x, p[2]); return li, np.where((n[1] > .6) & (y > .9), np.where(r_ < w * .62, ho + 2, ho), v)
    B.erbij(c, q, 0, lambda p: omwenteling((p[0] - dx, p[1] - op, p[2]), [(w * .80, 0), (w * .97, h * .28), (w, h * .5), (w * .97, h * .72), (w * .82, h)]) * .85, h + w + op + abs(dx), Mat(ho, 4, [.66, .44, .26]), groep, hoog=op + h / 2, tex=tx)


def kar(B, sx, sy, a, ho, vr, groep, w=15., y0=0.):
    """fruitkar van de kaart: houten bak op twee wielen met spaken, twee trekstangen, een berg vruchten in drie kleuren. vr = lijst van (licht, donker)"""
    c, q = B.plek(sx, sy, y0); d, h0, h1 = 6.2, 5.2, 10.4
    def bk(p, n, li, v): bo, vo, re, le = zijden(n); return li, np.where((np.abs(p[1] - 7.8) < .5) & ~bo, ho + 3, np.where((p[1] > h1 - 1.1) & ~bo, np.where(re, ho + 1, ho), v))
    B.erbij(c, q, a, lambda p: mx(doos3(p, (0, (h0 + h1) / 2, 0), (w, (h1 - h0) / 2, d), .3), -doos3(p, (0, h1, 0), (w - 1.1, 1.6, d - 1.1), .1)), w + d + 4, Mat(ho, 4, [.62, .42, .24]), groep, hoog=8, tex=bk)
    P = [(x, h1 + 1.4, z, 0) for z in (-1.6, 2.4) for x in np.linspace(-w + 4.2, w - 4.2, 4)] + [(x, h1 + 5.6, .8, 1) for x in np.linspace(-w * .38, w * .38, 2)]
    def ft(p, n, li, v):
        i = np.argmin([(p[0] - e[0]) ** 2 + (p[2] - e[2]) ** 2 + (p[1] - e[1]) ** 2 for e in P], 0); kl = np.array([vr[e[3]] for e in P])[i]; f = -n[0] * .55 + n[1] * .65 - n[2] * .52
        return li, np.where((n[2] > -.30) | (n[1] < -.62), ho + 3, np.where(f > .62, kl[:, 0], kl[:, 1]))
    B.erbij(c, q, a, lambda p: np.min([bol3(p, e[:3], 3.7) for e in P], 0), w + d + 10, Mat(ho, 4), groep + 1, hoog=12, tex=ft)
    # twee wielen aan de zijkant: brede velg, donkere gaten, vier spaken en een naaf
    WX = (-w * .52, w * .52); wr = 5.4; wy = 5.2; dicht_ = lambda x: np.where(np.abs(x - WX[0]) < np.abs(x - WX[1]), x - WX[0], x - WX[1])
    def wiel(p): return mx(np.abs(np.abs(p[2]) - d - 1.4) - .8, np.hypot(dicht_(p[0]), p[1] - wy) - wr) * .9
    def wt_(p, n, li, v): x, y = dicht_(p[0]), p[1] - wy; R = np.hypot(x, y); sp = np.minimum(np.abs(x), np.abs(y)) < .62; return li, np.where(R > wr - 1.5, np.where(x - y < 0, ho, ho + 1), np.where((R < 1.5) | sp, ho + 1, ho + 3))
    B.erbij(c, q, a, wiel, w + 8, Mat(ho, 4), groep + 2, hoog=5, tex=wt_)
    B.erbij(c, q, a, lambda p: np.min([staaf3(p, (w - .5, 7.4, z), (w + 11, 1.4, z), .95) for z in (-4.2, 4.2)], 0), w + 14, Mat(ho, 4, [.62, .42, .24]), groep + 3, hoog=5)


def wasgoed(i, f, x0, x1, y0, voet, touw, c, ho):
    """waslijn tussen twee palen: elk stuk hangt aan de lijn, met plooien (licht, vlak, schaduw), en waait onderaan verder uit dan bovenaan. c = kleuren per stuk"""
    for x in (x0, x1): q = (xx >= x) & (xx <= x + 1) & (yy >= y0 - 2) & (yy <= voet); i[q] = ho; i[q & (xx == x + 1)] = ho + 2; i[(yy >= y0 - 2) & (yy <= voet) & (xx == x + 2)] = touw; i[(yy == y0 - 3) & (xx >= x) & (xx <= x + 1)] = touw
    zak = lambda x: y0 + 1.8 * (1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
    for x in range(x0 + 2, x1): i[int(round(zak(x))), x] = touw
    for k, (x, w, h, soort) in enumerate(((x0 + 4, 7, 10, 0), (x0 + 13, 6, 11, 1), (x0 + 21, 6, 8, 3))):
        fa = 2 * np.pi * (f / 8 - k * .17)
        for j in range(h + 1):
            g = j / h; dx = (1.5 * np.sin(fa) + .8) * g ** 1.4 + .5 * np.sin(fa - g * 4) * g
            for u in range(w):
                if soort == 0 and (j > 3 and u in (0, w - 1) or j == 0 and u in (2, 3, 4)) or j == h and u % 3 == 1 and soort: continue
                X = int(round(x + u + dx)); Y = int(round(zak(x + u) + 1 + j * (1 - .05 * np.sin(fa)))); pl = np.sin(u / w * 2 * np.pi * 1.3 + g * 1.4 - fa); t = 0 if pl > .45 else 1 if pl > -.55 else 2; kl = c[k][t]
                if soort == 2 and j in (3, 4): kl = c[0][min(t + 1, 2)]
                if 0 <= X < W: i[Y:Y + (2 if j < h - 1 else 1), X] = kl
    return i


def panhuis(B, sx, sy, y0, w, h, d, rh, a, mu, dk, C, dr, punt=False):
    """huis met een zadeldak van gebakken pannen: nok, rijen met geschulpte schaduw, een topgevel opzij, een stenen voet, deur en ramen. punt = de topgevel staat naar voren.
    mu = muur (4 tinten), dk = dak (4), C = (wit (4), glas (2), omtrek)"""
    wt, ra, k_ = C[:3]; c, q = B.plek(sx, sy, y0); g = B.groep(); o = 2.; klein = w < 9.5
    if punt: a = a + np.pi / 2; w, d = d, w
    V = [(-d - o, h - .4), (-d - o, h - 1.8), (d + o, h - 1.8), (d + o, h - .4), (0, h + rh)]; sl = np.hypot(d + o, rh + .4)
    def mt(p, nn, li, v):
        x, y, z = p; nx, nz = nn[0], nn[2]; f1, f2 = nz < -.6, np.abs(nx) > .6
        if punt: f1, f2 = nx > .6, nz < -.6                                       # na de draai staat de korte kant (x) naar voren
        u = np.where(f1, z if punt else x, x if punt else z); br = d if punt else w; li = np.where(f1, .60, .34 if a < np.pi / 4 or punt else .78); pl = y < 2.8; v = np.where((f1 | f2) & pl, np.where(f1, wt + 1, wt + 2), v); v = np.where(f1 & (np.abs(y - 2.8) < .5), wt + 2, v)
        li = np.where((y > h - 1.7) & ~(punt & f1), li - .2, li); v = deur(v, f1, u, y, 0, 4.2 if not klein else 3.4, min(8.6, h - 2.2), dr, (wt, k_), None if klein else ra)
        for u0 in (-br * .62, br * .62): v = raam(v, f1, u, y, u0, 3.8, 4. if not klein else 3., 4. if not klein else 3.2, ra, (wt, k_))
        if punt: v = np.where(f1 & (np.hypot(u, y - h - rh * .25) < 1.9), ra + 1, v)
        return li, raam(v, f2, u, y, 0, 3.8, 4., 4., ra, (wt, k_))
    B.erbij(c, q, a, lambda p: mx(doos3(p, (0, (h + rh) / 2, 0), (w, (h + rh) / 2, d), .2), ((p[1] - h) * (d + o) + np.abs(p[2]) * (rh + .4)) / sl - (d + o) * (rh - 1.) / sl), w + h + d + rh, Mat(mu, 4, [.70, .46, .26]), g, hoog=h / 2, tex=mt)
    def dt(p, nn, li, v):
        x, y, z = p; s_ = np.abs(z) / (d + o) * sl; vl = nn[1] > .25; kol = (x / 3.6 + 50) % 1; gg = (s_ + .5 * np.cos(kol * 2 * np.pi)) / 4.2; f = gg % 1; t = np.where(kol < .30, 0, 1); t = np.where((f < .25) & (gg > .9), 2, t); t = np.where(s_ < 1.4, 0, np.where(s_ < 2.3, 2, t)); t = np.where((li < .52) & vl, t + 1, t); v = np.where(vl, dk + mn(t, 3), dk + 3); rnd_ = np.abs(nn[0]) > .7; return li, np.where(rnd_, dk + 2, v)
    B.erbij(c, q, a, lambda p: mx(mx(veel(p[2], p[1], V), np.abs(p[0]) - w - o), -mx(mx(np.abs(p[0]) - 0, 0) * 0 - 1 + (p[1] - 0) * 0, veel(p[2], p[1], [(-d - o, h - 3), (d + o, h - 3), (0, h + rh - 2.6)]) + 9 * (np.abs(p[0]) < w - .3))) * .85, w + h + d + rh, Mat(dk, 4), g + 500, hoog=h + rh / 2, tex=dt)
    ex, ez = (0, -d - 1.4) if not punt else (w + 1.4, 0)
    if not klein: B.erbij(c, q, a, lambda p: doos3(p, (ex, .7, ez), (3.6, .8, 1.6) if not punt else (1.6, .8, 3.6), .2), w + d, Mat(wt, 4, [.66, .42, .24]), g + 1100)


def haag(B, pts, r_, c, bes, groep, lob=2.6, seed=0):
    """koffiehaag langs een lijn in de ruimte (x, y, z): bolle trossen van ongelijke maat naast elkaar, met een lichte kop, een donkere voet en rode bessen. c = 4 tinten"""
    P = np.array(pts, float); ln = np.r_[0, np.cumsum(np.sqrt((np.diff(P, axis=0) ** 2).sum(1)))]; r = np.random.default_rng(seed); K = np.r_[-9, np.cumsum(r.uniform(.75, 1.3, int(ln[-1] / (r_ * lob * .7)) + 8)) * r_ * lob]; hg = r.uniform(-.16, .16, len(K) + 1)
    def meet(p):
        best, u = np.full(p.shape[1], 1e9), np.zeros(p.shape[1]); by = np.zeros(p.shape[1])
        for a, e, l0 in zip(P, P[1:], ln): v = e - a; t_ = np.clip(((p[0] - a[0]) * v[0] + (p[2] - a[2]) * v[2]) / (v[0] ** 2 + v[2] ** 2), 0, 1); dd = np.hypot(p[0] - a[0] - t_ * v[0], p[2] - a[2] - t_ * v[2]); m = dd < best; best = np.where(m, dd, best); u = np.where(m, l0 + t_ * np.sqrt((v ** 2).sum()), u); by = np.where(m, a[1] + t_ * v[1], by)
        i = np.clip(np.searchsorted(K, u, 'right') - 1, 0, len(K) - 2); f = (u - K[i]) / (K[i + 1] - K[i]); return best, u, p[1] - by, i, np.clip(f, 0, 1)
    def f(p): dd, u, y, i, g = meet(p); bol = np.sqrt(np.clip(1 - (2 * g - 1) ** 2, 0, 1)); R = r_ * (.70 + .32 * bol + hg[i]); return (np.sqrt(dd ** 2 + (np.clip(y - r_ * .95, -9, 9) * .92) ** 2) - R) * .6
    def tex(p, n, li):
        dd, u, y, i, g = meet(p); e = p[2] / B.O.f; l_ = -(2 * g - 1) * .34 + n[1] * .72 - n[2] * .10 + hg[i] * .8; t = (l_ < .66).astype(int) + (l_ < .22) + (l_ < -.22); t = np.where(np.minimum(g, 1 - g) * (K[i + 1] - K[i]) < e * .6, mn(t + 1, 3), t); v = c + t
        bx = K[i] + (K[i + 1] - K[i]) * (.36 + .3 * ((i * 7) % 3) / 2); by = r_ * (.85 + .5 * ((i * 5) % 4) / 3); b_ = (np.abs(u - bx) < e * .75) & (np.abs(y - by) < e * .75) & (n[2] < .2); return li, np.where(b_, bes, v)
    m = P.mean(0); B.D.append(Ding(f, m + (0, r_, 0), np.sqrt(((P - m) ** 2).sum(1)).max() + r_ * 3, Mat(c, 4, tex=tex), groep=groep, rand=False)); return len(B.D) - 1


def haag2(b, x0, y0, x1, y1, h, c, bes, aarde, sch, plek, seed=0):
    """koffiehaag dichtbij: een strook aarde, daarboven struiken van losse bladtrossen, de achterste rij donkerder, met hier en daar twee of drie bessen bij elkaar. c = 4 tinten"""
    r = np.random.default_rng(seed); yv = lambda x: y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    q = (xx >= x0 + 1) & (xx <= x1 + 1) & (yy > yv(xx) - 2) & (yy <= yv(xx) + 1.6 + .6 * np.sin(xx * .5) - 3.5 * np.clip((xx - x1 + 4) / 5, 0, 1) - 3 * np.clip((x0 + 4 - xx) / 3, 0, 1)); b[heel(q & plek, 8)] = aarde; q2 = (xx >= x0 + 3) & (xx <= x1 + h * .7) & (yy > yv(xx) + 1) & (yy <= yv(xx) + h * .24 + .7 * np.sin(xx * .4)) & ~q; b[q2 & plek] = sch
    a = h * .52; X = np.arange(x0 + a * .7, x1 - a * .5, a * 1.12)
    for i, x in enumerate(X): boomkroon(b, x + a * .55, yv(x) - h * .66 + r.uniform(-.8, .8), a * .86, [c + 1, c + 2, c + 2, c + 3, c + 3])
    for i, x in enumerate(X): boomkroon(b, x + r.uniform(-.8, .8), yv(x) - h * .42 + r.uniform(-.7, .7), a * r.uniform(.92, 1.08), [c, c + 1, c + 2, c + 3, c + 3], a > 6)
    for i, x in enumerate(X):
        for u, w in ((-.42, -.30), (.30, .12), (.02, -.72))[(i % 3):(i % 3) + 1]:
            A, Y = int(round(x + u * a)), int(round(yv(x) - h * .42 + w * a))
            for dx, dy, k in ((0, 0, 0), (1, 0, 0), (0, 1, 1), (1, 1, 1), (2, 1, 0), (2, 2, 1), (3, 1, 1), (1, 2, 1)): 
                if x0 <= A + dx <= x1 and 0 <= Y + dy < H: b[Y + dy, (A + dx) % W] = bes + k


def riethuis(B, sx, sy, y0, w, h, d, a, C, dr, g_=None, bord=None):
    """stenen huisje met een dik strodak in drie lagen dat ver over de muur hangt. C = (steen (4), stro (4), glas (2), omtrek); bord = kleuren van een rood wandkleed"""
    st, ri, ra, k_ = C; c, q = B.plek(sx, sy, y0); g = B.groep(); dh = h * 1.25; ov = 3.4
    def mt(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); u = np.where(vo, x, z + 31); li = np.where(vo, .60, np.where(re, .30, .76)); rij = np.floor(y / 3.4); f = y / 3.4 - rij; k = (u / 6.2 + .5 * (rij % 2) + .2 * np.sin(rij * 5 + sx)) % 1; vg = (y < 7.) & ((f < .28) | (k < .15)); v = np.where((y < 7.) & ~bo, np.where(vo, st + 1, st + 2) + vg, v); v = np.where((y >= 7.) & ~bo, np.where(vo, st, np.where(re, st + 1, st)), v)
        v = deur(v, vo, x, y, 0, 6.2, min(8.6, h - 1.6), dr, (st, k_), ra)
        for u0 in (-w * .66, w * .66): v = raam(v, vo, x, y, u0, 3.8, 4., 4., ra, (st, k_))
        return li, raam(v, re | le, z, y, 0, 3.8, 4., 4., ra, (st, k_))
    B.erbij(c, q, a, lambda p: doos3(p, (0, h / 2, 0), (w, h / 2, d), .3), w + h + d, Mat(st, 4), g, hoog=h / 2, tex=mt)
    def dak(p):
        x, y, z = p[0], p[1] - h + 2.2, p[2]; t = np.clip(y / dh, 0, 1); lg = t * 3 % 1; uit = ov - (w * .52 + ov) * t ** 1.5 + 1.0 * (1 - lg) * (t < .97); return doos3((x, y, z), (0, dh / 2, 0), (w + uit, dh / 2, mx(d + uit * .85, 1.)), 1.3) * .62
    def dt(p, nn, li, v):
        x, y, z = p[0], p[1] - h + 2.2, p[2]; bo, vo, re, le = zijden(nn); u = np.where(np.abs(nn[0]) > .6, z, x); t = np.clip(y / dh, 0, 1); lg = (t * 3 + .10 * np.sin(u * .9 + 1)) % 1; hm = np.sin(u * 1.5 + 2.2 * np.sin(np.floor(t * 3) * 2 + u * .2)); k = np.where(lg < .20, 2, np.where(lg < .62, 1, 0)); k = np.where((hm > .72) & (k < 2), k + 1, k); k = np.where(nn[1] > .85, 0, k); k = np.where(nn[0] > .45, mn(k + 1, 3), k); k = np.where(nn[1] < -.3, 3, k); v = ri + k
        if bord is not None: i = (nn[2] < -.3) & (np.abs(x) < 5.) & (y > 1.) & (y < 11.); R = np.hypot(x, y - 6.); v = np.where(i, np.where((np.abs(x) > 4.) | (y < 2.) | (y > 10.), bord[0] + 1, bord[0]), v); v = np.where(i & (R < 3.2), np.where((np.abs(y - 6.) < .55), k_, np.where(x + y < 6.4, bord[1], bord[2])), v)
        return li, v
    B.erbij(c, q, a, dak, w + h + d + dh, Mat(ri, 4), g + 500, hoog=h + dh / 2, tex=dt); B.erbij(c, q, a, lambda p: doos3(p, (0, .7, -d - 1.6), (4.4, .8, 1.8), .2), w + d, Mat(st, 4, [.66, .42, .24]), g + 1100)


def kraam(B, sx, sy, a, w, d, ho, wt, st, waar, groep, y0=0.):
    """marktkraam: toonbank van planken met waar erop, vier stijlen en een schuin gestreept zeil met een geschulpte rand. st = streep (3)"""
    c, q = B.plek(sx, sy, y0)
    B.erbij(c, q, a, lambda p: doos3(p, (0, 4., 0), (w, 4., d), .3), 15, Mat(ho, 4, [.62, .42, .24]), groep, hoog=4, tex=lambda p, nn, li, v: (li, np.where((nn[1] < .5) & (p[1] > 6.8), ho, np.where((nn[1] < .5) & (np.abs(p[1] - 3.2) < .55), ho + 3, np.where(nn[1] > .5, ho + 1, np.where(nn[0] > .6, ho + 2, ho + 1))))))
    FR = np.linspace(-w + 3.4, w - 3.4, 4)
    def fr(p, nn, li, v): i = np.argmin([np.abs(p[0] - x) for x in FR], 0); kl = np.array([waar[j % len(waar)] for j in range(len(FR))])[i]; f = -nn[0] * .55 + nn[1] * .65 - nn[2] * .52; return li, np.where(f > .66, kl[:, 0], kl[:, 1])
    B.erbij(c, q, a, lambda p: np.min([bol3(p, (x, 10.2, -d * .45), 3.1) for x in FR], 0), 15, Mat(ho, 3), groep + 1, hoog=8, tex=fr)
    B.erbij(c, q, a, lambda p: np.min([mx(np.hypot(p[0] - x, p[2] - z) - .75, mx(p[1] - 23.2 - .52 * p[2], -p[1])) for x in (-w + .8, w - .8) for z in (-d + .7, d - .7)], 0), 24, Mat(ho, 4, [.7, .45, .25]), groep + 2, hoog=9)
    def zeil(p):
        x, y, z = p; Y = 24.4 + .52 * z + .8 * np.cos(z * .3); dak = mx(mx(y - Y, Y - 1.4 - y) * .85, mx(np.abs(x) - w - 1.6, np.abs(z) - d - 2.4)); yv = 24.4 - .52 * (d + 2.4) + .3
        return mn(dak, mx(mx(np.abs(z + d + 2.) - .5, np.abs(x) - w - 1.6), mx(y - yv, yv - 3.4 - .9 * np.abs(np.sin((x + w + 1.6) * np.pi / 4.4)) - y))) * .8
    def zt(p, nn, li, v): i = np.floor((p[0] + w + 1.6) / 4.4) % 2 == 0; vo = (nn[2] < -.8); o = nn[1] < -.3; zy = np.abs(nn[0]) > .6; return li, np.where(o, ho + 3, np.where(i, np.where(vo | zy, st + 1, st), np.where(vo | zy, wt + 1, wt)))
    B.erbij(c, q, a, zeil, 26, Mat(st, 3), groep + 3, hoog=17, tex=zt)


def trap(B, X, z, y0, HK, br, ho, groep, n=6, loop=3., steen=0):
    """houten trap tegen een wand: lichte loopvlakken, donkere stootborden, aan weerskanten een dikke schuine wang die boven en onder uitsteekt. (X, z) = plek van de bovenste tree op de wand"""
    c = np.array([X, y0, z])
    def f(p): x, y, w_ = p[0] - X, p[1] - y0, p[2] - z; i = np.clip(np.floor((w_ / loop + 1) * n) + 1, 1, n); return mx(mx(y - i * HK / n, np.abs(x) - br), mx(-loop - w_, w_ - .8)) * .5
    B.D.append(Ding(f, c + (0, HK / 2, 0), HK + loop + br, Mat(ho, 4, tex=lambda p, n_, li: (li, np.where(np.abs(((p[1] - y0) * n / HK + .5) % 1 - .5) < .16, ho, np.where((steen > 0) & (((p[1] - y0) * n / HK) % 1 > .55), ho + 1, ho + 2 + (steen > 0))))), groep=groep))
    for s_ in (-1, 1): B.D.append(Ding(lambda p, s_=s_: doos3((p[0], p[1] - y0 - np.clip((p[2] - z + loop) / loop, -.05, 1.1) * HK, p[2]), (X + s_ * (br + .16), .28, z - loop / 2 + .1), (.20, .50, loop / 2 + .35), .05) * .55, c + (0, HK / 2, 0), HK + loop + br, Mat(ho, 4, [.66, .42, .24]), groep=groep + 1 + (s_ > 0)))


def cactus(b, x, voet, h, w, c, armen, bl=None, sch=None, plek=None, om=None):
    """zuilcactus: ronde stam met ribben (lichte baan links, donkere rechts), armen die eerst opzij en dan omhoog gaan, bloem op de top. c = vier tinten"""
    if sch is not None: q = (ell(x + h * .22, voet + .3, h * .30, max(1.4, w * .45)) < 1) & plek; b[q] = sch
    M = np.zeros((H, W), bool)
    def zuil(pts, r_): M[buis2(b, pts, [r_ * .92, r_, r_, r_ * .78], c, (.80, .22, -.40))] = True
    for u, l_, hh in armen: s_ = np.sign(l_); zuil([(x, voet - h * u), (x + l_ * .72, voet - h * u + .8), (x + l_, voet - h * u - 2.6), (x + l_, voet - h * u - hh)], w * .62)
    zuil([(x, voet), (x + .3, voet - h * .5), (x, voet - h)], w)
    for X, Y in [(x, voet - h)] + [(x + l_, voet - h * u - hh) for u, l_, hh in armen]:
        if bl is not None: X, Y = int(round(X)), int(round(Y)); b[max(Y, 0), X - 1:X + 2] = bl; b[max(Y - 1, 0), X] = bl; M[max(Y - 1, 0), X] = True; M[max(Y, 0), X - 1:X + 2] = True
    if om is not None: rn = (np.roll(M, 1, 0) | np.roll(M, -1, 0) | np.roll(M, 1, 1) | np.roll(M, -1, 1)) & ~M; rn[0] = rn[-1] = False; b[rn] = om


def zandlijntjes(b, plekken, licht, sch, plek):
    """windribbels: korte gebogen rug met een schaduwlijn eronder, in groepjes"""
    for x, y, n in plekken:
        for dx, dy, v in ((0, 0, 1.), (n * .55, 3, .7)):
            m = int(n * v)
            for i in range(m if m > 5 else 0):
                Y = int(round(y + dy - 1.25 * np.sin(np.pi * i / m) + .35 * np.sin(i * .5 + x))); X = int(x + dx + i) % W
                if 0 <= Y < H - 1 and plek[Y, X] and plek[Y + 1, X]:
                    b[Y, X] = licht
                    if m * .25 < i < m * .8: b[Y + 1, X] = sch


def wand_op(b, r, D, wie, k, klein=12):
    """rotswanden apart op het doek: grotere vlakken, geen spikkels; hun rand is een pixel donkere steen"""
    zet(b, r, D, k, klein, kies=wie, rand=False); return np.isin(r['idn'], wie)


def dicht(b, klein=14, tot=48):
    """losse stukjes lucht in een bergrand of rotstop worden steen"""
    m = (b == L) & (yy < tot); los = m & ~heel(m, klein)
    for _ in range(6): b[los] = np.roll(b, 1, 0)[los]; los &= b == L


def polletjes(b, lijst, c, sch, plek):
    for x, y, h in lijst: b[(ell(x + h * .3, y + .4, h * .8, max(1, h * .16)) < 1) & plek] = sch; sprietjes(b, x, y, h, c, 5)


def vijver(b, x, y, a, e, wa, zoom, sch, seed):
    """waterplas in de grond: lichte oever, een donkere, steile achterrand en een lichtere voorkant; wa = (licht, water, diep)"""
    h = np.arctan2((yy - y) / e, dx_(x) / a); g = 1 + .07 * np.sin(h * 3 + seed) + .04 * np.sin(h * 5 + seed * 2); f = ell(x, y, a, e) / g; m = f < 1; o = ell(x, y, a + 2.4, e + 1.7) / g < 1; b[o] = zoom[0]; q = o & ~np.roll(o, -1, 0); b[q] = zoom[1]
    b[m] = wa + 1; b[m & ~np.roll(m, 2, 0)] = wa + 2; q = m & ~np.roll(m, 1, 0); b[q] = zoom[1]; return m


def golfjes(b, m, water, gl, plekken):
    """korte, licht gebogen golflijntjes die om de beurt oplichten"""
    for k, (x, y, w) in enumerate(plekken):
        for j in range(-w, w + 1):
            Y = y + (abs(j) > w * .55); X = (x + j) % W
            if 0 <= Y < H and m[Y, X] and b[Y, X] == water: b[Y, X] = gl + k % 3


def vlag(i, pts, kl, touw, f, stap, seed=0):
    """slinger: vlaggetjes aan een doorhangend touw; elk vlaggetje heeft een lichte en een donkere plooi die met de wind verschuift, en een onderrand die meegolft"""
    p = np.array(pts); X0, X1 = p[0, 0], p[-1, 0]; ty = lambda x: np.interp(x, p[:, 0], p[:, 1])
    for x in range(max(0, int(X0)), min(W, int(X1) + 1)): Y = int(ty(x)); i[max(Y, 0), x] = touw
    x, k = X0 + 3, seed
    while x < X1 - 5:
        c = kl[k % len(kl)]; fa = f - k * .9
        for j in range(1, 7):
            dx = int(round(.9 * np.sin(fa) * (j / 6) ** 1.5 + .25))
            for u in range(5):
                Xx = int(round(x)) + u + dx; Y = int(ty(x + 2)) + j
                if 0 <= Xx < W and 0 <= Y < H and not (j == 6 and u in ((0, 4) if np.sin(fa) > 0 else (0,))): i[Y, Xx] = c[1] if u >= (3 if np.sin(fa - 1) > 0 else 4) else c[0]
        x += stap; k += 1


def vlammen(i, x, y, br, vu, f):
    """vuur uit een ovenmond: drie tongen die om de beurt oplaaien; gele kern, oranje flank, rode punt"""
    for u, h, w, d in ((-.66, 6.4, 2.1, 0.), (.66, 7.0, 2.1, 2.2), (0., 10.4, 3.4, 4.2)):
        hh = h * (.90 + .18 * np.sin(f + d))
        for j in range(int(hh) + 1):
            g = j / hh; y = int(y); X = x + u * br + .9 * g * np.sin(f + d + g * 2.4); b_ = w * (1 - g) ** .75
            for q in range(int(round(X - b_)), int(round(X + b_)) + 1):
                Y = int(round(y - j))
                if 0 <= Y < H: e = abs(q - X) / max(b_, .6) * .6 + g * .75; i[Y, q] = vu if e < .38 else vu + 1 if e < .72 else vu + 2


def films(s, vakken, standen, tempo, volgorde=None, wacht=0):
    """standen = lijst van tekenfuncties g(beeld); beeld 0 wordt meteen het gewone beeld. Elk vak wordt een film"""
    dek = {t: s.anders.get(t, s.img) for t in range(3)}; B_ = {t: [g(i.copy()) for g in standen] for t, i in dek.items()}; s.img = B_[0][0]; s.anders = {t: B_[t][0] for t in (1, 2)}
    for (X, Y, br, ho) in vakken:
        m = (xx >= X) & (xx < X + br) & (yy >= Y) & (yy < Y + ho); s.film((X, Y, br, ho), {t: [np.where(m, i, B_[t][0]) for i in l] for t, l in B_.items()}, tempo, volgorde, wacht)


SAMEN, PALET = {}, {}                                  # bijna gelijke kleuren die samenvallen; de vier paletten per scene
#P0
SAMEN['laguneroute'] = {6: 1, 8: 12}
PALET['laguneroute'] = [[1, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 35, 36, 38], [1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17, 24, 25, 26], [1, 12, 13, 14, 15, 16, 17, 18, 27, 28, 29, 32, 33, 34], [1, 2, 3, 4, 5, 7, 9, 10, 12, 13, 17, 18, 31, 32]]
SAMEN['woestijndorp'] = {37: 1, 34: 2, 32: 33, 6: 1, 8: 2, 10: 5, 9: 3, 36: 5, 35: 3, 12: 30}
PALET['woestijndorp'] = [[1, 2, 3, 4, 5, 18, 19, 21, 22, 23, 28, 29, 31, 33], [1, 2, 3, 5, 7, 11, 17, 18, 19, 20, 26, 27, 28, 29], [1, 2, 3, 4, 5, 11, 13, 14, 25, 26, 27, 30, 31, 33], [1, 2, 3, 4, 11, 13, 15, 16, 22, 25, 26, 28, 29, 30]]
SAMEN['kloofdorp'] = {10: 7, 11: 7, 12: 9, 23: 7, 25: 9, 26: 5}
PALET['kloofdorp'] = [[1, 2, 3, 4, 7, 8, 9, 13, 14, 15, 16, 22, 34, 35], [1, 2, 3, 4, 5, 9, 13, 14, 15, 21, 22, 31, 32, 33], [1, 2, 3, 4, 5, 7, 8, 9, 24, 27, 28, 29, 30, 32], [7, 8, 9, 13, 15, 16, 28, 37, 38, 39, 40, 41, 42, 43]]
SAMEN['koffiedorp'] = {10: 1, 18: 2, 19: 3, 20: 7, 21: 8, 29: 9, 31: 24}
PALET['koffiedorp'] = [[2, 3, 4, 5, 11, 12, 14, 15, 16, 17, 24, 30, 35, 36], [1, 2, 3, 4, 7, 11, 12, 13, 16, 22, 23, 24, 25, 33], [1, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 30, 38], [1, 2, 3, 7, 9, 15, 16, 25, 26, 27, 28, 32, 33, 41]]
#P1


def deel(s, *w):
    """reeks tinten waarvan een deel van een ander materiaal is geleend: w = kleurnummer of (dag, avond, nacht)"""
    w = [s.kleur[q] if isinstance(q, (int, np.integer)) else q for q in w]; return kls(s, *[[q[i] for q in w] for i in range(3)])


def klaar(s):
    """voegt bijna gelijke kleuren samen (beeld, avond, nacht en films) en legt de paletten vast"""
    lut = np.arange(len(s.kleur))
    for a, c in SAMEN.get(s.naam, {}).items(): lut[a] = c
    s.img = lut[s.img]; s.anders = {t: lut[i] for t, i in s.anders.items()}
    for f in s.films: f['beelden'] = {t: [lut[i] for i in l] for t, l in f['beelden'].items()}
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 1. Rocoto Road: de hoogvlakte met de rode lagune; op de bruine richel staan de stenen paddenstoel en de stapel van de reizigers
def paddenstoelrots(B, sx, sy, y0, h, R, k, groep):
    """rots die door de wind is uitgesleten: een smalle hals en een brede kop, opgebouwd uit lagen die elk iets anders uitsteken. h, R in beeldpunten"""
    c, q = B.plek(sx, sy, y0); G = np.array([(.0, .66), (.05, .60), (.14, .44), (.30, .35), (.44, .32), (.52, .40), (.58, .62), (.64, .86), (.72, 1.0), (.80, .97), (.88, .78), (.95, .48), (1.0, .10)])
    LG = np.array([0, .10, .21, .31, .42, .53, .62, .70, .79, .87, .94, 1.01]); uit = np.array([.02, -.03, .03, -.02, .03, -.02, .03, -.03, .05, -.03, .03, 0.])
    def laag(p): x, y, z = p; hk = np.arctan2(x, -z); w = y / h + .016 * np.sin(hk * 2 + 1) + .010 * np.sin(hk * 5); j = np.clip(np.searchsorted(LG, w, 'right') - 1, 0, len(LG) - 2); return hk, w, j, w - LG[j], LG[j + 1] - w
    def f(p):
        hk, w, j, on, bo = laag(p); r_ = np.hypot(p[0], p[2]); Rr = R * (np.interp(p[1] / h, G[:, 0], G[:, 1]) + uit[j] * (np.interp(p[1] / h, G[:, 0], G[:, 1]) + .3) - .05 * np.clip(1 - on / .018, 0, 1)) * (1 + .05 * np.sin(hk * 2 + 2) + .035 * np.sin(hk * 5 + j)); return mx((r_ - Rr) * .55, mx(-p[1], p[1] - h))
    def tex(p, n, li, v):
        hk, w, j, on, bo = laag(p); s_ = np.sin(hk) * np.sign(np.cos(hk) + 1.2); t = np.where(s_ < -.70, 1, np.where(s_ < -.28, 0, np.where(s_ < .12, 1, np.where(s_ < .52, 2, 3)))) + (np.sin(j * 2.6 + 1) > .45) * (s_ > -.3)
        t = np.where(n[1] > .55, 0, np.where(n[1] < -.42, mn(t + 1, 3), t)); t = np.where((on * h < 1.05) & (np.sin(hk * 2.2 + j * 1.9) > -.55), mn(t + 1, 4), t); t = np.where((bo * h < 1.05) & (s_ < .5), mx(t - 1, 0), t); return li, k + mn(t, 4)
    B.erbij(c, q, 0, f, h * .62 + R, Mat(k, 5), groep, hoog=h * .5, tex=tex); return c, q


def verweerd(B, sx, sy, y0, h, R, k, groep, G, seed, plat=.7, scheef=0.):
    """verweerde rots: een lichaam van ongelijke lagen (profiel G = hoogte, straal) dat naar een kant leunt; licht links, schaduw rechts, onder elke uitstekende laag een donkere lijn"""
    c, q = B.plek(sx, sy, y0); g = np.array(G); r = np.random.default_rng(seed); fs = r.uniform(0, 6.28, 5); LG = np.cumsum(np.r_[0, r.uniform(.10, .26, 9)]); LG = LG[LG < .95]
    def maat(p): x, y, z = p; w = y / h; xs = x - scheef * y; hk = np.arctan2(xs, -z / plat); b_ = 1 + .10 * np.sin(hk * 2 + fs[0] + w) + .06 * np.sin(hk * 3 + fs[1]) + .035 * np.sin(hk * 7 + fs[2]); return xs, w, hk, R * np.interp(w + .02 * np.sin(hk * 3 + fs[3]), g[:, 0], g[:, 1]) * b_
    def f(p): xs, w, hk, m = maat(p); return mx((np.hypot(xs, p[2] / plat) - m) * .45, mx(-p[1], p[1] - h * (1 - .05 * np.sin(xs / R * 4 + fs[4]))) * .8)
    def tex(p, n, li, v):
        xs, w, hk, m = maat(p); s_ = np.clip(xs / mx(m, 1), -1, 1) + .05 * np.sin(w * 11 + fs[1]); t = np.where(s_ < -.28, 0, np.where(s_ < .22, 1, np.where(s_ < .64, 2, 3))); t = np.where(n[1] > .55, 0, np.where(n[1] < -.35, mn(t + 1, 4), t)); l_ = w * h + .5 * np.sin(hk * 2 + fs[0]) + .25 * np.sin(hk * 5)
        for i, q_ in enumerate(LG[1:]): d = l_ - q_ * h; aan = np.sin(hk * 1.7 + i * 2.2 + fs[2]) > -.5; t = np.where(aan & (np.abs(d) < .55) & (n[1] < .55), mn(t + 1, 4), t); t = np.where(aan & (d < -.55) & (d > -1.6) & (n[1] < .55), mx(t - 1, 0), t)
        return li, k + np.where(li < .13, mx(t, 3), t)
    B.erbij(c, q, 0, f, h * .7 + R * 1.2, Mat(k, 5), groep, hoog=h * .5, tex=tex)


def apacheta(B, sx, sy, y0, h, R, k, groep):
    """steenstapel van reizigers: een kegel van losse, ronde stenen, elke rij kleiner; elke steen heeft een lichte kop en een donkere voet"""
    c, q = B.plek(sx, sy, y0); P = []; n = 4
    for i in range(n):
        y = h * (i + .5) / n; rr = R * (1 - i / (n - .1)); m = max(1, int(round(rr * 2 * np.pi / (R * .74)))); rs = R * (.40 - .035 * i)
        for j in range(m): a = 2 * np.pi * (j + .5 * (i % 2)) / m + .15 * np.sin(j * 3 + i); P.append((np.sin(a) * (rr - rs * .7) * (m > 1), y, -np.cos(a) * (rr - rs * .7) * (m > 1), rs * (1 + .14 * np.sin(j * 5 + i * 2)), rs * .80))
    E_ = lambda p: np.array([ei3(p, e[:3], (e[3], e[4], e[3])) for e in P if True])
    def tex(p, n, li, v): d = np.sort(E_(p), 0); vg = d[1] - d[0] < .75; f_ = -n[0] * .50 + n[1] * .72 - n[2] * .30; t = np.where(f_ > .66, 0, np.where(f_ > .22, 1, np.where(f_ > -.14, 2, 3))); return li, k + np.where(vg, 3, t)
    B.erbij(c, q, 0, lambda p: mn(E_(p).min(0), mx(np.hypot(p[0], p[2]) - R * .82 * (1 - p[1] / h), -p[1])) * .8, h + R, Mat(k, 4), groep, hoog=h / 2, tex=tex); return c, q


def laguneroute():
    s = start('laguneroute', [(0, (112, 164, 188), (120, 40, 92), (6, 18, 48)), (16, (176, 204, 200), (232, 84, 78), (20, 50, 84)), (30, (250, 232, 198), (255, 180, 88), (70, 110, 130)), (47, (255, 240, 208), (255, 214, 120), (96, 132, 142)),
                              (49, (238, 208, 166), (244, 160, 100), (74, 94, 112)), (74, (232, 198, 154), (230, 138, 92), (62, 80, 102)), (111, (212, 172, 130), (180, 94, 82), (38, 52, 82))], [(190, 148, 118), (160, 74, 74), (30, 42, 72)])
    b = s.img; O = Oog(14., -9., 250.); B = Bouw(O); G5 = [.66, .47, .33, .20]
    k_ = s.k([(60, 28, 44)], [(60, 14, 42)], [(6, 14, 38)])
    ro = kls(s, [(226, 156, 132), (186, 110, 100), (146, 76, 84), (108, 52, 72), (76, 36, 60)], [(255, 150, 98), (222, 94, 76), (170, 54, 70), (114, 34, 64), (78, 22, 56)], [(116, 132, 152), (82, 98, 126), (56, 72, 104), (36, 48, 82), (20, 30, 60)])
    ze = kls(s, [(255, 240, 210), (242, 214, 178), (214, 176, 144), (172, 130, 116), (128, 92, 96)], [(255, 226, 150), (255, 184, 112), (226, 126, 90), (172, 78, 80), (118, 48, 70)], [(186, 206, 206), (146, 168, 178), (108, 130, 150), (74, 94, 122), (46, 62, 94)])
    za = kls(s, [(255, 234, 198), (238, 208, 166), (194, 152, 120)], [(255, 206, 130), (248, 166, 104), (166, 78, 76)], [(136, 156, 160), (80, 100, 118), (34, 46, 76)])
    zt = kls(s, [(255, 255, 250), (242, 232, 226), (218, 200, 200), (184, 158, 168)], [(255, 240, 200), (255, 208, 168), (236, 160, 142), (188, 102, 116)], [(204, 224, 230), (158, 182, 200), (116, 140, 168), (76, 98, 134)])
    la = kls(s, [(250, 190, 176), (240, 146, 136), (222, 102, 110), (194, 70, 92)], [(255, 196, 136), (252, 142, 104), (230, 92, 92), (186, 54, 82)], [(158, 134, 170), (138, 96, 146), (112, 66, 122), (82, 42, 98)])
    re = s.k([(206, 214, 222)], [(255, 196, 132)], [(96, 116, 158)])
    gr = kls(s, [(236, 220, 114), (190, 168, 72), (134, 112, 58)], [(255, 206, 96), (212, 132, 62), (134, 68, 58)], [(142, 160, 134), (92, 116, 114), (54, 76, 94)])
    ho = kls(s, [(226, 158, 88), (184, 108, 58), (134, 70, 48), (92, 44, 44)], [(255, 176, 88), (208, 104, 56), (140, 54, 50), (88, 28, 48)], [(128, 124, 128), (92, 86, 104), (60, 58, 84), (34, 36, 64)])
    wt = zt; sg = za + 2
    kl = [s.k([a], [e], [c]) for a, e, c in (((232, 66, 70), (236, 58, 62), (180, 72, 104)), ((58, 144, 210), (120, 100, 176), (64, 120, 190)), ((250, 200, 70), (255, 206, 84), (206, 184, 118)), ((56, 158, 110), (120, 128, 84), (56, 132, 128)))]
    # de richel: een lange, bochtige wand van bruine platen met een trap; erachter ligt de hoogvlakte
    bankklif(B, [(-42, 60), (-31, 61), (-22, 63), (-12, 61), (-4, 62), (6, 64), (16, 62), (26, 64), (36, 62), (46, 60)], 0, 5.0, ro, ze + 1, (za, za + 1, za + 2),
             [(-50, -37.5, 2.6), (-35, -28.5, 1.2), (-26.5, -14.5, 4.6), (-11.5, -1.8, .5), (-.6, 8.2, 3.2), (9.9, 13.3, .8), (15.5, 26.5, 5.0), (28.4, 33, 1.4), (35, 50, 3.2)],
             [(0, 'h'), (.36, 'z'), (.46, 'b'), (.66, 'z'), (.74, 'h')], [(-31, .05, .46), (-23.2, .5, .98), (3.6, .5, .98), (18.6, .0, .30), (30.5, .5, .97)],
             [(-36.3, 2.8, 1.4), (-27, 2.2, .9), (-13, 2.6, 1.2), (9.2, 2.8, 1.4), (14.6, 1.7, .8), (27.6, 2.9, 1.4), (34.4, 1.9, .9)], achter=26); nw = len(B.D)
    trap3(B, 104, 48, 0, 20, 7.5, 19, -.55, ho, 1500, 6)
    paddenstoelrots(B, 131, 25, 5.0, 22, 14, ze, 1520)
    AP = apacheta(B, 224, 25.5, 5.0, 17, 7.5, zt, 1530)
    # de bruine koppen van de kaart, in rijen op de hoogvlakte
    KOP = ((25, 23, 21, 17), (59, 22, 6.5, 11), (187, 22, 13, 15))
    verweerd(B, 25, 23, 5.0, 17, 21, ro, 1600, [(0, 1.), (.10, .92), (.22, .80), (.50, .70), (.58, .80), (.74, .76), (.80, .62), (.95, .56), (1., .3)], 3, .55, .10)
    verweerd(B, 59, 22, 5.0, 11, 6.5, ro, 1610, [(0, 1.), (.14, .84), (.40, .56), (.55, .64), (.72, .95), (.86, .86), (1., .35)], 8, .9, -.06)
    verweerd(B, 187, 22, 5.0, 15, 13, ro, 1620, [(0, 1.), (.12, .86), (.34, .62), (.46, .56), (.58, .76), (.70, .82), (.84, .60), (1., .25)], 14, .7, .16)
    KEI = ((14, 62, 9.5, 12, .3, 31), (30, 64, 5, 6, -.3, 33), (82, 60, 5, 6, .2, 35), (150, 101, 7, 8.5, .3, 37), (161, 104, 4, 4.6, -.4, 38), (226, 95, 7, 9, .4, 41)); keien(B, KEI, Mat(ro, 5, [.72, .52, .36, .22]), 1650)
    r = reken(O, B.D, verst=190); idn = r['idn']; gnd = idn == -2; land = gnd & (yy > 40)
    # zoutvlakte: korsten in ringen, als opgedroogde plassen: elke ring heeft een lichte opstaande rand met schaduw eronder
    def vlek(x, y, a, e, sd): h_ = np.arctan2((yy - y) / e, dx_(x) / a); return ell(x, y, a, e) / (1 + .05 * np.sin(h_ * 2 + sd) + .06 * np.sin(h_ * 3 + sd * 2) + .04 * np.sin(h_ * 7 + sd))
    def rand_(m): return m & ~np.roll(m, 1, 0), m & ~np.roll(m, -1, 0)
    zv = np.minimum(vlek(192, 103, 74, 12, 1), vlek(124, 100, 30, 9.5, 2)); zm = land & (zv < 1); b[zm] = zt + 1; bo_, on_ = rand_(zm); b[bo_] = zt; b[on_] = zt + 2; q = np.roll(zm, 1, 0) & ~zm & land; b[q] = sg
    # opstaande korstranden: gebroken platen, geen ringen. Elke rand is een lichte lijn met schaduw eronder en takt af
    for pt in ([(132, 103), (141, 101), (147, 98)], [(158, 97), (165, 100), (176, 99), (183, 103), (195, 102), (201, 98), (212, 97)], [(183, 103), (180, 107), (186, 111)], [(195, 102), (205, 106), (216, 104), (222, 100)], [(205, 106), (203, 111)], [(216, 104), (226, 108), (239, 107)], [(165, 100), (162, 105), (168, 109)]):
        q = lijn([(x + .8 * np.sin(x), y) for x, y in pt]) & zm; b[np.roll(q, 1, 0) & zm] = zt + 2; b[q] = zt
    # het pad van lichter zand vanaf de trap
    yk = [50, 58, 68, 80, 96, 112]; mid = np.interp(yy, yk, [117, 113, 113, 119, 123, 129]); hw = np.interp(yy, yk, [6, 6, 7, 9, 12, 15]); e = np.abs(xx - mid + 1.8 * np.sin(yy * .40) + .8 * np.sin(yy * .9)) - hw; pad = land & (e < 0) & (yy > 49); b[pad] = za; b[pad & ~(np.roll(pad, 1, 1) & np.roll(pad, -1, 1))] = za + 2
    sch = heel(land & (r['sch'] < .5), 12); b[sch & ~zm] = sg; b[sch & zm] = zt + 2
    kaal = land & (b == L)
    # de lagune: een groot, ondiep zoutmeer. Van buiten naar binnen: ringen van opgedroogd zout, een roze ondiepte, algen van roze naar rood, en een baan waarin de lucht spiegelt
    LX, LY, LA, LE = 44, 84, 57, 12.6
    # de oever: straal per hoek (graden, 0 = rechts, 90 = onder); rechtsboven bijt een zandtong een inham uit
    OEV = np.array([(-180, 1.02), (-150, .98), (-128, 1.10), (-108, .97), (-88, 1.04), (-72, .98), (-58, .74), (-46, .62), (-35, .72), (-24, .98), (-12, 1.10), (2, 1.06), (16, .92), (32, .99), (50, 1.08), (72, .95), (95, 1.03), (118, .93), (140, 1.06), (160, .95), (180, 1.02)]).T
    def meer(dx, dy, f_, sd): X, Y = dx_(LX + dx) / LA / f_, (yy - LY - dy) / LE / f_; h_ = np.degrees(np.arctan2(Y, X)); return np.hypot(X, Y) / (np.interp(h_, *OEV) + .05 * np.sin(np.radians(h_) * 3 + sd) + .03 * np.sin(np.radians(h_) * 5 + sd * 2))
    vm = meer(0, 0., 1., 5.); bin = lambda f_, dx=0, dy=0., sd=5.: land & (meer(dx, dy, f_, sd) < 1)
    om = bin(1.0); q = np.roll(om, 2, 0) & ~om & land; b[q] = sg; b[om] = zt + 1; bo_, on_ = rand_(om); b[bo_] = zt; b[on_] = zt + 2; m = bin(.94); bo_, on_ = rand_(m); lk = (np.sin(xx * .19 + 1) > -.6) & (dx_(LX) < 12); b[bo_ & lk] = zt + 2; b[np.roll(on_, 1, 0) & om & lk] = zt + 2; b[on_ & lk] = zt
    wm = bin(.88); b[wm] = la; bo_, _ = rand_(wm); b[bo_] = zt + 3; m = bin(.76, 1, .3, 6); b[m & wm] = la + 1; m = bin(.58, 3, .9, 8); b[m & wm] = la + 2; m = bin(.34, 6, 1.8, 3); b[m & wm] = la + 3
    lucht = np.zeros((H, W), bool)                                          # spiegeling van de lucht: liggende vegen, breed in het midden, los aan de randen
    for y, x, w in ((75, 40, 13), (76, 34, 22), (78, 44, 20), (79, 38, 9), (81, 30, 13), (83, 50, 10), (84, 48, 4)): lucht |= (yy == y) & (np.abs(dx_(x + 2 * np.sin(y * 2.1))) < w)
    b[lucht & wm] = re
    s.img = b; wand_op(b, r, B.D, list(range(nw)), k_); dicht(b)
    b[land & (b == L) & (yy < 50)] = za + 1
    # verre, flauwe heuvels breken de rand van de hoogvlakte; onder elke kop ligt schaduw
    hv = 14.2 + 1.5 * np.sin(X_ * 2 * np.pi / 256 * 3 + 1) + 1.1 * np.sin(X_ * 2 * np.pi / 256 * 7) + .5 * np.sin(X_ * 2 * np.pi / 256 * 17); q = (b == L) & (yy < 22) & (yy > hv[None]); b[q] = zt + 2; b[q & (yy > np.roll(hv, 9)[None] + 1.6)] = zt + 3
    for x, y, w, h, *_ in KOP: b[(ell(x + w * .5, y + .6, w * 1.2, 1.9) < 1) & np.isin(b, (za, za + 1, za + 2))] = sg
    zet(b, r, B.D, k_, 3, kies=list(range(nw, len(B.D))))
    gl = kls(s, [(255, 226, 214), (240, 152, 142), (222, 104, 112)], [(255, 226, 170), (252, 148, 110), (230, 94, 94)], [(206, 184, 214), (138, 98, 148), (112, 68, 124)]); s.kring(gl, 3, 32)
    golfjes(b, wm, la + 2, gl, ((30, 86, 5), (48, 88, 6), (66, 87, 5), (40, 91, 5), (24, 90, 4))); golfjes(b, wm, la + 1, gl, ((74, 82, 4), (14, 85, 4), (60, 80, 5), (76, 89, 4))); golfjes(b, wm, la + 3, gl, ((52, 86, 4), (42, 85, 3)))
    zandlijntjes(b, ((48, 65, 8), (134, 92, 7), (238, 62, 8), (242, 80, 8)), za, sg, kaal); zandlijntjes(b, ((146, 107, 9), (208, 97, 8)), zt, zt + 2, zm & (b == zt + 1))
    # geel graan van de hoogvlakte in pollen bij elkaar
    def pollen(l_, plek):
        for x, y, h in l_: b[(ell(x + h * .3, y + .4, h * .9, max(1, h * .18)) < 1) & plek] = sg; sprietjes(b, x, y, h, (gr, gr + 1, gr + 2), 5)
    pollen(((60, 58, 5), (67, 60, 6), (74, 62, 6), (54, 62, 6), (62, 65, 7), (138, 52, 4), (145, 50, 4), (152, 52, 4), (98, 70, 5), (232, 53, 5), (239, 55, 5), (226, 51, 4), (238, 100, 6), (245, 102, 6)), kaal | pad)
    pollen(((85, 26, 5), (160, 27, 5), (167, 26, 5), (174, 28, 5)), idn >= 0)
    # strijdplekken: aangestampt zand met een korst van zout langs de rand
    for p_, sd in ((FOE, 4), (ME, 7)):
        m, al = plaat(b, p_, (zt, za + 1, zt + 2), (ro, ro + 1, ro + 2, ro + 3), sg, sd, 9, .045, None, (128, 146, 164, 183, 217) if p_ is FOE else (14, 40, 88, 110)); h_ = np.arctan2((yy - p_[1]) / p_[3], dx_(p_[0]) / p_[2]); f = schijf(p_) / (1 + .03 * np.sin(h_ * 4 + sd) + .02 * np.sin(h_ * 9 + sd)); kr = m & (f > .93 - .05 * np.sin(h_ * 3 + sd)); b[kr] = zt + 1; b[kr & ~np.roll(m, 1, 0)] = zt; q = kr & ~np.roll(kr, -1, 0) & (yy < p_[1]); b[q] = zt + 2
        zandlijntjes(b, [(p_[0] + dx, p_[1] + dy, n) for dx, dy, n in (((-40, -1, 9), (-22, 5, 11), (8, -7, 10), (28, 3, 11)) if p_ is FOE else ((-34, -6, 10), (18, -8, 11)))], za, za + 2, m & (b == za + 1))
    zo = s.k([(255, 246, 216)], [(255, 200, 100)], [(186, 206, 206)]); hemellicht(s, ((94, 8, 5.6), (152, 21, 9), (100, 9, 7)), (zt, zo), (zt, zt + 1), 40, ((62, 4), (76, 8), (112, 4), (150, 6), (158, 14), (176, 5), (200, 4), (212, 9), (238, 6), (86, 13)))
    X, Y = O.scherm(*(AP[0] + (0, 18 * AP[1], 0)))
    def slierten(i, f):
        """touwtjes met wimpeltjes van de top van de stapel naar de grond"""
        for n_, (dx, dy) in enumerate(((-14, 19), (13, 18.5))):
            P = boog([(X, Y), (X + dx * .55, Y + dy * .42 + 1.2 + .5 * np.sin(f + n_)), (X + dx, Y + dy)], 14)
            for u, w in P: i[int(round(w)), int(round(u)) % W] = k_
            for k in range(1, 5):
                u, w = P[int(k / 5 * (len(P) - 1))]; A, E = int(round(u)), int(round(w)) + 1; sw = np.sin(f + k * 1.3 + n_) > 0; c_ = kl[(k + n_) % 4]
                for ax, ay in ((0, 0), (1, 0), (0, 1), (1, 1), (1 if sw else 0, 2)): i[E + ay, (A + ax) % W] = c_
        return i
    films(s, [(208, 0, 32, 32)], [lambda i, f=f: slierten(i, f * 2 * np.pi / 6) for f in range(6)], 12); return klaar(s)


# ================================================================ 2. San Picante: de gym met zijn drie flessenovens onder in de rode kloof, met de feestslinger over de weg
def woestijndorp():
    s = start('woestijndorp', [(0, (74, 178, 210), (88, 40, 104), (14, 12, 52)), (20, (156, 214, 212), (214, 76, 92), (44, 32, 92)), (38, (252, 232, 176), (255, 172, 96), (108, 66, 124)), (47, (255, 236, 184), (255, 196, 112), (124, 76, 130)),
                               (49, (252, 222, 160), (250, 170, 100), (96, 70, 120)), (74, (246, 208, 144), (236, 146, 92), (80, 58, 110)), (111, (228, 178, 118), (190, 100, 82), (54, 40, 88))], [(214, 160, 108), (176, 84, 78), (44, 32, 78)])
    b = s.img; O = Oog(16., -16., 250.); B = Bouw(O)
    k_ = s.k([(74, 30, 54)], [(64, 20, 54)], [(16, 10, 42)])
    ro = kls(s, [(255, 172, 118), (232, 122, 82), (194, 82, 70), (142, 52, 66), (96, 36, 60)], [(255, 156, 92), (236, 96, 68), (184, 56, 68), (124, 36, 66), (84, 24, 60)], [(158, 108, 146), (118, 72, 126), (84, 48, 104), (56, 32, 82), (34, 20, 62)])
    ov = kls(s, [(255, 226, 184), (240, 188, 138), (214, 142, 104), (166, 96, 84)], [(255, 214, 150), (250, 164, 104), (210, 108, 84), (146, 62, 76)], [(196, 154, 172), (148, 110, 150), (106, 74, 124), (68, 46, 94)])
    wt = kls(s, [(255, 250, 238), (228, 218, 220), (184, 170, 190), (134, 116, 150)], [(255, 236, 196), (246, 184, 154), (194, 122, 134), (128, 74, 114)], [(180, 178, 220), (130, 126, 182), (92, 86, 148), (60, 52, 110)])
    ra = kls(s, [(132, 212, 240), (70, 128, 184)], [(255, 238, 164), (252, 180, 98)], [(255, 232, 146), (246, 176, 90)])
    vu = kls(s, [(255, 250, 176), (255, 204, 70), (248, 130, 48), (210, 66, 50)], [(255, 250, 180), (255, 206, 72), (250, 126, 48), (206, 56, 54)], [(255, 250, 180), (255, 204, 74), (246, 122, 54), (186, 54, 70)])
    gn = kls(s, [(158, 220, 110), (82, 172, 84), (40, 122, 82), (28, 78, 74)], [(222, 198, 92), (140, 142, 76), (84, 98, 76), (52, 58, 72)], [(94, 156, 142), (52, 108, 120), (32, 74, 98), (20, 46, 76)])
    bl = kls(s, [(118, 208, 250), (62, 150, 226), (40, 98, 178)], [(206, 176, 206), (132, 114, 182), (88, 72, 144)], [(104, 146, 220), (66, 98, 180), (42, 64, 138)])
    rd = kls(s, [(255, 104, 88), (214, 50, 66)], [(255, 104, 82), (200, 42, 64)], [(196, 82, 118), (134, 46, 92)])
    pa = kls(s, [(255, 242, 206), (250, 228, 178), (218, 172, 120)], [(255, 216, 146), (252, 184, 114), (200, 110, 84)], [(136, 116, 160), (110, 88, 138), (62, 46, 96)])
    sg = s.k([(218, 164, 112)], [(182, 90, 80)], [(48, 34, 82)])
    # de kloof: links en rechts hoge wanden in twee trappen, in het midden open
    G5 = [.66, .47, .33, .20]
    def wx(sx, z): return (sx - O.cx) * z / O.f
    klif(B, [(-44, 57), (-34, 60), (-24, 62), (-16, 64), (-10, 68)], 0, 4.7, ro, 4, 'pijler', (1.9, 5.2), 2.4, (.62,), (pa, pa + 1, ro), 1., achter=20)
    klif(B, [(-50, 64), (-34, 66), (-24, 68), (-18, 72)], 4.3, 4.6, ro, 9, 'pijler', (2.2, 6.), 2.4, (.40,), (ro, ro + 1, ro + 2), .6, achter=20)
    klif(B, [(11, 66), (16, 63.5), (24, 62.5), (32, 62), (44, 62)], 0, 4.4, ro, 16, 'pijler', (1.9, 5.2), 2.6, (.55,), (pa, pa + 1, ro), 1., achter=20)
    klif(B, [(17, 67), (22, 66), (32, 66), (50, 65)], 4.0, 4.6, ro, 23, 'pijler', (2.2, 6.), 2.8, (.66,), (ro, ro + 1, ro + 2), .6, achter=20)
    nw = len(B.D)
    # de gym: een lang lemen gebouw met een dikke rand, drie ovens van gestapelde steen met een vurige mond, en een ronde poort met het vuurteken
    c, q = B.plek(127, 49); a = .20; w, h, d = 29., 12.5, 11.; g = B.groep(); C_ = (wt, ra, k_, gn)
    def tx(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); li = np.where(vo, .62, np.where(re, .34, .8)) - .20 * (y > h - 1.6) * ~bo; v = np.where((y < 1.8) & ~bo, np.where(re, ov + 3, ov + 2), v)
        for u0 in (-24., -16.5, 16.5, 24.): v = raam(v, vo, x, y, u0, 4., 4., 5., vu + 1, (ov, k_))
        for u0 in (-4., 4.): v = raam(v, re, z, y, u0, 4., 3.6, 5., vu + 1, (ov, k_))
        bk = vo & (np.abs(y - 10.3) < .8) & (np.abs(x) > 9) & ((x + 60) % 4.2 < 2.); return li, np.where(bk, ov + 3, v)
    B.erbij(c, q, a, lambda p: doos3(p, (0, h / 2, 0), (w, h / 2, d), .4), 36, Mat(ov, 4, [.70, .48, .28]), g, hoog=6, tex=tx)
    B.erbij(c, q, a, lambda p: mx(doos3(p, (0, h + .9, 0), (w + 1.2, 1.6, d + 1.2), .3), -doos3(p, (0, h + 3.2, 0), (w - 1.4, 2.4, d - 1.4), .1)), 40, Mat(ov, 4, [.66, .42, .26]), g + 500, hoog=h)
    def oven(dx, dz, R, r_, y1, zaad, ra_=1.5):
        kt = .60
        def f(p):
            x, y, z = p[0] - dx, p[1], p[2] - dz; t = np.clip((y - h) / (y1 - h), 0, 1); rr = np.hypot(x, z); st = r_ + (R - r_) * (1 - t) ** 1.35 - .10 * R * (1 - np.clip(t * 7, 0, 1)) ** 2; m = y - z * kt * t ** 3; rand = np.hypot(mx(np.abs(rr - r_) - .6, 0), m - y1) - ra_
            return mn(mx(mx(rr - st, m - y1), -mx(rr - st + 1.7, y1 - 5. - m)) * .72, rand * .8)
        def tex(p, nn, li, v):
            x, y, z = p[0] - dx, p[1], p[2] - dz; t = np.clip((y - h) / (y1 - h), 0, 1); rr = np.hypot(x, z); st = r_ + (R - r_) * (1 - t) ** 1.35; m = y - z * kt * t ** 3; hk = np.arctan2(x, -z); binnen = (rr < st - .7) & (nn[1] < .8) & (m < y1 + .6); s_ = np.clip(x / mx(st, 1), -1, 1)
            li = np.where(m > y1 - 1.6, li + .05, .64 - .36 * s_ + .16 * np.exp(-((s_ + .42) / .22) ** 2) - .10 * (s_ > .8)); rij = np.floor(m / 3.6 + zaad); fy = m / 3.6 + zaad - rij; nst = max(7, round(R * .75)); u = hk / (2 * np.pi) * nst + .5 * (rij % 2) + .21 * np.sin(rij * 2.3); fu = u - np.floor(u); toon = np.sin(np.floor(u) * 12.9 + rij * 78.2) ; aan = toon > -.25
            vg = (m < y1 - 1.8) & ((fy < .27) & aan | (fu * st * 2 * np.pi / nst < .95) & (toon > -.05) & (np.abs(s_) < .9)); li = np.where(vg, li - .17, li)
            v = np.where(binnen, np.where(z > 0, vu + 1, vu), v)
            if R > 10: hx, hy, bw = .52, h + 8.4, 2.6
            else: hx, hy, bw = .0, h + 6.4, 1.9
            for s2 in ((-1, 1) if R > 10 else (1,)):
                e = (hk - hx * s2) * st; i = (np.abs(e) < bw) & (y > hy) & (y < hy + 6.4) & (z < 0); i2 = (np.abs(e) < bw + 1.1) & (y > hy - 1.1) & (y < hy + 7.4) & (z < 0) & ~i; v = np.where(i2, ov + 3, v); v = np.where(i, np.where(y < hy + 1.8, vu, np.where(y < hy + 4.2, vu + 1, vu + 2)), v); v = np.where(i & (e < -bw + 1.05), vu + 3, v)
            return li, v
        B.erbij(c, q, a, f, y1, Mat(ov, 4, [.80, .56, .34]), B.groep() + 100, hoog=y1 / 2, tex=tex)
    oven(-18.5, 1.5, 8.4, 3.2, h + 16, 1., 1.1); oven(18.5, 1.5, 8.4, 3.2, h + 16, 2., 1.1); oven(0, 3.5, 15., 5.4, h + 24.5, 0.)
    # poort
    def pf(p): x, y, z = p; bg = mx(np.where(y > 10, np.hypot(x, y - 10), np.abs(x)) - 7.4, -y); return mx(bg, np.abs(z + d + 1.6) - 3.)
    def pt(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); R = np.hypot(x, y - 12.2); v = np.where(vo & (R < 4.7), vu + 3, v); v = np.where(vo & (R < 3.7), k_, v); fl = np.hypot(x / .85, y - 11.5 - .0); vlam = (np.abs(x - .5 * np.sin(y * .9)) < 2.5 * np.sqrt(np.clip(1 - ((y - 11.2) / 2.7) ** 2, 0, 1)) * np.where(y > 11.2, np.clip(1 - (y - 11.2) / 4.2, 0, 1), 1)) & (R < 3.7); v = np.where(vo & vlam, vu + 1, v); v = np.where(vo & vlam & (y < 11.4) & (np.abs(x) < 1.1), vu, v)
        v = np.where(vo & (np.abs(y - 6.9) < .8) & (np.abs(x) < 6.), np.where(np.floor(x + 20) % 3 == 0, wt, rd), v); i = vo & (np.abs(x) < 3.6) & (y < 6.1); v = np.where(i, np.where(np.abs(x) < .5, k_, np.where(x < 0, ov + 2, ov + 3)), v); v = np.where(i & ((y > 5.1) | (x < -2.6)), k_, v); v = np.where(i & (np.abs(y - 3.) < .5) & (x > -2.6) & (np.abs(x) > .5), ov + 1, v)
        tp = ~vo & (y > 9.5); return li, np.where(tp, np.where(li > .6, ro, np.where(li > .4, ro + 1, ro + 2)), v)
    B.erbij(c, q, a, pf, 32, Mat(ov, 4, [.60, .42, .26]), g + 900, hoog=6, tex=pt)
    for x in (-9.6, 9.6): B.erbij(c, q, a, lambda p, x=x: mn(doos3(p, (x, 3.2, -d - 5.4), (1.9, 3.2, 1.9), .2), bol3(p, (x, 7.6, -d - 5.4), 2.1)), 32, Mat(wt, 4, [.64, .44, .26]), g + 1300 + int(x > 0), hoog=3)
    # huizen
    HO = (wt, ra, k_, gn)
    huis(B, 24, 65, 0, 13, 15, 10, .42, ov, HO, bl, 2, (bl, 6, 2), (-6, 2), bloem=rd)
    huis(B, 222, 49.5, 0, 10.5, 13, 9, -.40, wt, HO, bl, 1, (bl, 4, 2), None)
    # tonnen, fruitkar, kisten
    ho = kls(s, [(238, 178, 112), (196, 124, 78), (146, 82, 62), (96, 48, 56)], [(255, 178, 100), (210, 112, 74), (146, 64, 66), (90, 34, 60)], [(140, 112, 146), (100, 74, 120), (68, 48, 94), (40, 26, 68)])
    for i, (dx, op) in enumerate(((-6.4, 0), (6.4, 0), (0, 11.4))): ton(B, 58, 62, 5.8, 11, ho, wt + 2, 1500 + i, op=op, dx=dx)
    kar(B, 20, 97, .30, ho, [(rd, rd + 1), (vu + 1, vu + 2)], 1510)
    KEI = ((148, 98, 7.5, 9, .3, 3), (159, 101, 4.2, 5, -.4, 8), (222, 96, 6, 7, .5, 11), (82, 70, 4.5, 5.5, .2, 5)); keien(B, KEI, Mat(ro, 5, [.70, .50, .34, .20]), 1600)
    r = reken(O, B.D, verst=190); idn = r['idn']; gnd = idn == -2
    # de weg van lichter zand, van de gympoort naar voren
    yk = [54, 60, 70, 84, 98, 112]; mid = np.interp(yy, yk, [122, 112, 101, 103, 112, 124]); hw = np.interp(yy, yk, [8, 9, 12, 15, 20, 27]); e = np.abs(xx - mid + 1.3 * np.sin(yy * .33) + .6 * np.sin(yy * .8)) - hw; pad = gnd & (yy > 52) & (e < 0) & (yy < 112)
    b[pad] = pa + 1; b[pad & ~(np.roll(pad, 1, 1) & np.roll(pad, -1, 1) & np.roll(pad, 1, 0))] = pa + 2
    sch = heel(gnd & (r['sch'] < .5) & (yy > 40), 14); b[sch] = sg; b[sch & pad] = pa + 2; wand_op(b, r, B.D, list(range(nw)), k_); dicht(b); zet(b, r, B.D, k_, 3, kies=list(range(nw, len(B.D))))
    kaal = gnd & (b == L)
    zandlijntjes(b, ((44, 78, 9), (70, 84, 8), (8, 74, 8), (52, 92, 9), (134, 92, 9), (176, 95, 10), (196, 106, 10), (204, 92, 8), (140, 108, 8)), pa + 1, sg, kaal); zandlijntjes(b, ((96, 66, 6), (92, 76, 8), (104, 88, 8), (98, 98, 9), (118, 100, 8)), pa, pa + 2, pad & (b == pa + 1))
    wm = vijver(b, 66, 85, 18, 5.4, bl, (pa, pa + 2), sg, 3)
    gl = kls(s, [(214, 244, 255), (130, 206, 248), (84, 170, 234)], [(255, 224, 200), (190, 152, 196), (150, 126, 188)], [(190, 212, 250), (112, 146, 214), (76, 108, 188)]); s.kring(gl, 3, 30); golfjes(b, wm, bl + 1, gl, ((56, 84, 3), (70, 86, 4), (62, 88, 3), (78, 84, 3), (52, 87, 2)))
    # twee palen op de rotsrand waar de slingers aan eindigen
    for x, y0, y1 in ((84, 2, 19), (164, 2, 19)): b[y0:y1, x] = ho; b[y0:y1, x + 1] = ho + 2; b[y0:y1, x - 1] = k_; b[y0:y1, x + 2] = k_; b[y0 - 1, x - 1:x + 3] = k_; b[y0, x:x + 2] = ho
    # cactussen
    vr = gnd | (idn < nw); cactus(b, 78, 63, 22, 2.5, gn, ((.40, -6, 8), (.55, 5.5, 7)), rd, sg, gnd, k_); cactus(b, 235, 100, 15, 2.4, gn, ((.40, -5, 5),), rd, sg, gnd, k_)
    for x, y, h_, ar in ((190, 28, 11, ((.40, -3.6, 4),)), (212, 27, 6, ())): cactus(b, x, y, h_, 1.8, gn, ar, rd, ro + 1, idn >= 0)
    polletjes(b, ((68, 74, 4), (74, 77, 4), (168, 100, 5), (236, 108, 5), (44, 99, 4)), (gn, gn + 1, gn + 2), sg, kaal)
    # strijdplekken: aangestampte aarde op een dikke plaat rode rots
    for p_, sd in ((FOE, 4), (ME, 7)):
        m, al = plaat(b, p_, (pa, pa + 1, pa + 2), (ro, ro + 1, ro + 2, ro + 3), sg, sd, 9, .045, None, (128, 146, 158, 183, 217) if p_ is FOE else (14, 40, 88, 110)); f = schijf(p_)
        zandlijntjes(b, [(p_[0] + dx, p_[1] + dy, n) for dx, dy, n in (((-44, -1, 9), (-22, 6, 11), (8, -8, 10), (30, 3, 11), (-8, -3, 7)) if p_ is FOE else ((-34, -7, 10), (18, -9, 11), (-6, -11, 8)))], pa, pa + 2, m & (b == pa + 1))
    s.img = b; hemellicht(s, ((99, 9, 6), (98, 34, 9), (101, 10, 7)), (wt, vu), (wt, wt + 1), 48, ((92, 20), (112, 4), (112, 22), (140, 5), (152, 12), (147, 24), (104, 27)))
    s.slinger = (ho, k_, (rd, wt, vu + 1, bl + 1, gn + 1), (rd + 1, wt + 2, vu + 2, bl + 2, gn + 2)); s.vuur = (O, c, q, a, h, vu)
    rij = lambda x0, y0, x1, y1, zak: [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + zak * 4 * u * (1 - u)) for u in np.linspace(0, 1, 60)]
    LA, RE = rij(-14, -1, 83, 3, 9.), rij(166, 3, 258, -1, 9.); KL = [(q, q + (1 if q != wt else 2)) for q in (rd, wt, bl + 1, vu + 1, gn + 1)]
    def stand(f):
        def g(i): vlag(i, LA, KL, k_, f, 7.4, 1); vlag(i, RE, KL, k_, f + 1.4, 7.4, 3); vlammen(i, 127, 9, 5, vu, f + 2.6); return i
        return g
    films(s, [(0, 0, 88, 24), (112, 0, 32, 16), (160, 0, 80, 24)], [stand(k * 2 * np.pi / 6) for k in range(6)], 10); return klaar(s)


# ================================================================ 3. Terrazul: het dorp op de trappen van de kloof, gezien vanaf het water
def kloofdorp():
    s = start('kloofdorp', [(0, (60, 132, 222), (86, 52, 136), (10, 14, 56)), (12, (150, 206, 244), (250, 132, 116), (40, 50, 112)), (24, (210, 236, 246), (255, 196, 136), (72, 80, 144)), (48, (210, 236, 246), (255, 196, 136), (72, 80, 144)),
                            (50, (232, 208, 128), (244, 172, 98), (82, 80, 122)), (111, (222, 192, 112), (222, 140, 88), (64, 62, 108))], [(178, 146, 84), (168, 88, 78), (40, 40, 84)])
    b = s.img; O = Oog(16., -16., 250.); B = Bouw(O); G5 = [.66, .47, .33, .20]
    k_ = s.k([(64, 34, 60)], [(62, 22, 60)], [(14, 12, 44)])
    ro = kls(s, [(244, 162, 132), (214, 112, 92), (172, 74, 80), (124, 48, 72), (84, 34, 64)], [(255, 158, 108), (228, 96, 82), (176, 58, 78), (120, 40, 74), (80, 26, 64)], [(142, 114, 160), (104, 78, 138), (74, 54, 114), (50, 36, 90), (30, 22, 66)])
    gd = kls(s, [(255, 240, 178), (232, 208, 128), (188, 154, 88)], [(255, 218, 142), (246, 172, 98), (178, 96, 80)], [(134, 130, 162), (92, 90, 132), (48, 46, 92)])
    pa = deel(s, gd, gd, gd + 2)
    wt = kls(s, [(255, 250, 240), (226, 220, 228), (180, 170, 196), (130, 116, 154)], [(255, 236, 200), (244, 184, 160), (192, 122, 142), (126, 74, 120)], [(180, 182, 224), (130, 130, 188), (92, 88, 152), (58, 54, 112)])
    ov = deel(s, ((240, 172, 118), (248, 152, 98), (134, 104, 150)), ((240, 172, 118), (248, 152, 98), (134, 104, 150)), ro + 1, ro + 2)
    ra = kls(s, [(132, 212, 240), (70, 128, 184)], [(255, 238, 164), (252, 180, 98)], [(255, 232, 146), (246, 176, 90)])
    ri = deel(s, gd, ((232, 182, 90), (246, 166, 82), (120, 108, 142)), gd + 2, ((124, 80, 62), (120, 58, 66), (50, 40, 86)))
    gn = kls(s, [(174, 210, 98), (92, 158, 80), (44, 112, 80), (24, 74, 72)], [(236, 184, 90), (152, 130, 74), (90, 88, 78), (54, 52, 72)], [(92, 142, 138), (52, 100, 118), (32, 70, 98), (18, 42, 74)])
    bl = kls(s, [(118, 208, 250), (62, 150, 226), (40, 98, 178)], [(206, 176, 206), (132, 114, 182), (88, 72, 144)], [(104, 146, 220), (66, 98, 180), (42, 64, 138)])
    rd = kls(s, [(244, 84, 76), (186, 40, 66)], [(255, 96, 76), (184, 40, 64)], [(186, 78, 114), (120, 42, 88)])
    ho = ri
    wa = kls(s, [(246, 254, 250), (150, 220, 238), (92, 184, 228), (62, 146, 208), (38, 92, 156)], [(255, 240, 206), (250, 194, 172), (222, 138, 156), (172, 100, 154), (104, 58, 118)], [(196, 214, 244), (96, 136, 204), (64, 100, 176), (44, 72, 148), (22, 36, 94)])
    sg = gd + 2
    # drie treden van de kloof; de bovenkant van elke wand is de vloer van de volgende
    W1 = [(-42, 57), (-26, 58), (-14, 61), (-5, 60), (3, 58.5), (12, 60), (22, 60.5), (30, 58), (44, 57)]; W2 = [(-48, 68), (-28, 70), (-18, 73), (-6, 74), (4, 72), (12, 71)]
    klif(B, W1, 0, 5.0, ro, 5, 'spleet', (4., 10.), 2.6, (.70,), (gd, gd + 1, gd + 2), .8, achter=30); klif(B, W2, 5.0, 4.5, ro, 12, 'spleet', (4., 9.), 2.6, (.36,), (gd, gd + 1, gd + 2), .7, achter=13); nw = len(B.D)
    trap3(B, 127, 54.5, 0, 24, 7.5, 18, .55, ho, 1500, 7); trap3(B, 118, 24.5, 5.0, 17.5, 6., 13, .55, ho, 1510, 5)
    HO = (wt, ra, k_, gn)
    # op het terras: een smal, hoog wit huis, een laag okergeel huis en het grote rieten huis; beneden een breed wit huis
    huis(B, 33, 30, 5.0, 8.5, 10.6, 7.5, .42, wt, HO, bl, 2, None, None); huis(B, 82, 30, 5.0, 11.5, 13.5, 7.5, .34, ri, HO, bl, 1, (bl, 5, 1), None)
    riethuis(B, 182, 30.5, 5.0, 13, 11, 9, -.30, (wt, ri, ra, k_), bl, None)
    huis(B, 80, 62, 0, 14, 14, 9, .36, wt, HO, bl, 1, (bl, 7, 2), (-6, 2), bloem=rd)
    kraam(B, 21, 73, .40, 13.5, 7, ho, wt, bl + 1, [(rd, rd + 1), (gn, gn + 1), (wt, ri + 1)], 1520)
    KEI = ((246, 63, 5, 6, .5, 11), (50, 58, 5, 6, .2, 5)); keien(B, KEI, Mat(ro, 5, [.70, .50, .34, .20]), 1600)
    r = reken(O, B.D, verst=190); idn = r['idn']; gnd = idn == -2
    # het water ligt vooraan, de oever maakt een paar bochten
    kust = np.round(83 + 3.2 * np.sin(X_ * 2 * np.pi / 256 * 2 + .4) + 1.6 * np.sin(X_ * 2 * np.pi / 256 * 5 + 1) + .8 * np.sin(X_ * 2 * np.pi / 256 * 11) + 11 / (1 + np.exp(-(X_ - 112) / 5.)) * (1 - 1 / (1 + np.exp(-(X_ - 250) / 2.))))[None]
    wt_ = gnd & (yy >= kust); land = gnd & ~wt_
    # pad: van de trap naar beneden en langs het water
    yk = [48, 56, 66, 78, 90]; mid = np.interp(yy, yk, [122, 118, 108, 92, 84]); hw = np.interp(yy, yk, [7, 9, 12, 17, 20]); e = np.abs(xx - mid + 2.4 * np.sin(yy * .42) + 1.0 * np.sin(yy * .95)) - hw; pad = land & (yy > 47) & (e < 0) & (yy < kust - 2)
    b[pad] = pa + 1; b[pad & ~(np.roll(pad, 1, 1) & np.roll(pad, -1, 1) & np.roll(pad, 1, 0) & np.roll(pad, -1, 0))] = pa + 2
    sch = heel(land & (r['sch'] < .5) & (yy > 40), 12); b[sch] = sg; b[sch & pad] = pa + 2
    b[wt_] = wa + 3; d1 = kust + 5 + 1.3 * np.sin(xx * .16 + 2) + .8 * np.sin(xx * .37); b[wt_ & (yy < d1)] = wa + 2; b[wt_ & (yy < kust + 2)] = wa + 4; q = land & (yy >= kust - 2); b[q] = pa; q = land & (yy == kust - 3); b[q] = gd
    s.img = b; wand_op(b, r, B.D, list(range(nw)), k_); dicht(b)
    hv = 11.5 + 1.6 * np.sin(X_ * 2 * np.pi / 256 * 4 + 1) + 1.2 * np.sin(X_ * 2 * np.pi / 256 * 9) + .5 * np.sin(X_ * 2 * np.pi / 256 * 21); q = (b == L) & (yy < 24) & (yy > hv[None]) & (xx > 150); b[q] = wt + 2; b[q & (yy > np.roll(hv, 8)[None] + 2.)] = wt + 3      # verre wanden in de nevel
    zet(b, r, B.D, k_, 3, kies=list(range(nw, len(B.D))))
    kaal = land & (b == L)
    zandlijntjes(b, ((40, 66, 9), (54, 74, 9), (6, 78, 8), (100, 60, 8), (238, 72, 8)), gd, sg, kaal)
    def boom(x, voet, y, a_, y_ok=None):
        q = (ell(x + a_ * .6, voet + .4, a_ * 1.2, a_ * .24) < 1) & (np.isin(b, (L, gd, gd + 1))); b[q] = sg; buis2(b, [(x - .5, voet), (x + .2, voet - 5), (x, y)], [a_ * .20, a_ * .15, a_ * .14], ho, (.62, .10, -.4), yy <= voet); boomkroon(b, x, y, a_, [gn, gn + 1, gn + 2, gn + 3, gn + 3], a_ > 7)
    for q in ((2, 58, 45, 9.5), (142, 26, 16, 6.5), (228, 28, 17, 7.5), (4, 28, 18, 6)): boom(*q)
    # strijdplekken: grasgele grond op rode rots; de voorste steekt uit het water
    for p_, sd in ((FOE, 4), (ME, 7)):
        if p_ is ME:
            h_ = np.arctan2((yy - p_[1] - 4) / p_[3], dx_(p_[0]) / p_[2])
            for g_, c_ in ((9., wa + 2), (5.5, wa + 1), (3.2, wa)): q = (np.hypot(dx_(p_[0]) / (p_[2] + g_), (yy - p_[1] - 3) / (p_[3] + g_ * .55)) / (1 + .014 * np.sin(h_ * 9 + g_) + .012 * np.sin(h_ * 17)) < 1) & wt_; b[q] = c_
        m, al = plaat(b, p_, (gd, gd + 1, gd + 2), (ro, ro + 1, ro + 2, ro + 3), sg, sd, 8, .045, ((gn + 1, gn + 1, gn + 2), 3) if 0 else None, (128, 146, 164, 183, 217) if p_ is FOE else (14, 40, 88, 110))
        zandlijntjes(b, [(p_[0] + dx, p_[1] + dy, n) for dx, dy, n in (((-44, -1, 9), (-22, 6, 11), (8, -8, 10), (30, 3, 11)) if p_ is FOE else ((-34, -7, 10), (18, -9, 11)))], gd, gd + 2, m & (b == gd + 1))
    polletjes(b, ((112, 80, 5), (118, 82, 4), (30, 78, 4), (236, 80, 5), (228, 84, 5), (138, 52, 3)), (gn, gn + 1, gn + 2), sg, land & (b == L))
    gl = kls(s, [(214, 246, 255), (140, 208, 240), (92, 172, 222)], [(255, 226, 200), (236, 166, 168), (200, 122, 160)], [(170, 198, 240), (92, 126, 196), (62, 92, 166)]); s.kring(gl, 3, 28)
    golfjes(b, wt_, wa + 3, gl, ((104, 95, 4), (116, 102, 5), (6, 95, 4), (136, 104, 6), (152, 108, 6), (168, 103, 5), (186, 108, 6), (204, 104, 6), (222, 108, 6), (234, 102, 5), (120, 109, 5), (108, 99, 3), (160, 111, 4), (212, 111, 4)))
    b[(ell(222, 54.5, 15, 1.4) < 1) & np.isin(b, (L, gd, ro + 3, ro + 4)) & (yy > 50)] = sg
    hemellicht(s, ((214, 8, 5.4), (222, 12, 7.5), (210, 9, 6.4)), (wt, ri), (wt, wt + 1), 30, ((176, 4), (184, 9), (192, 3), (200, 12), (228, 5), (236, 11), (222, 2)))
    WC = ([bl, bl + 1, bl + 2], [wt, wt, wt + 2], [rd, rd, rd + 1]); films(s, [(208, 32, 32, 24)], [lambda i, f=f: wasgoed(i, f, 206, 233, 40, 54, k_, WC, ho) for f in range(8)], 11)
    return klaar(s)


# ================================================================ 4. Buenas Tazas: de ronde koffieheuvel boven de wolken
def bank(b, y0, golf, maat, c, seed, f=0., x0=-20, x1=276, plek=None):
    """een doorlopende wolkenbank met een paar grote, ronde koppen: het licht volgt de hele bank (kruin, flank, zachte schaduw aan de voet). f = stand van de film: de koppen deinen om de beurt"""
    rn = np.random.default_rng(seed); x = x0; top = np.full(W, 200.); al = np.ones((H, W), bool) if plek is None else plek; i = 0
    while x < x1:
        a = maat * rn.uniform(.62, 1.3); y = y0 + golf * np.sin(x * .05 + seed) + (maat * 1.1 - a) * .32 + .9 * np.sin(f + i * 1.9); t = 1 - ((X_ - x - .8 * np.sin(f + i * 1.9 + 1.3)) / a) ** 2; g_ = t > 0; top[g_] = np.minimum(top[g_], (y - a * .62 * np.sqrt(np.maximum(t, 0)))[g_]); x += a * rn.uniform(1.05, 1.45); i += 1
    voet = y0 + maat * .55; top = np.minimum(top, voet); m = (yy >= np.round(top)[None]) & (yy <= voet + 3) & al; zacht_ = lambda k: np.convolve(np.r_[top[-k:], top, top[:k]], np.ones(2 * k + 1) / (2 * k + 1), 'same')[k:-k]
    t1 = np.roll(top, 2) + maat * .24; t2 = .5 * np.roll(top, 3) + .5 * zacht_(5) + maat * .52; t3 = .25 * top + .75 * zacht_(9) + maat * .86; b[m] = c[0]
    for t_, k in ((t1, c[1]), (t2, c[2]), (t3, c[3])): b[m & (yy > t_[None])] = k


def koffiedorp():
    s = start('koffiedorp', [(0, (150, 188, 238), (122, 74, 148), (12, 22, 62)), (20, (206, 222, 248), (240, 138, 150), (34, 62, 108)), (40, (246, 240, 244), (255, 206, 176), (72, 112, 146)), (47, (246, 240, 244), (255, 206, 176), (72, 112, 146)),
                             (49, (172, 222, 180), (210, 178, 122), (54, 104, 112)), (74, (168, 220, 178), (202, 164, 118), (50, 98, 110)), (111, (138, 196, 158), (156, 116, 106), (32, 70, 90))], [(116, 178, 150), (150, 92, 116), (28, 62, 84)])
    b = s.img; O = Oog(13., -2., 250., 128.); B = Bouw(O)
    k_ = s.k([(44, 40, 72)], [(58, 28, 66)], [(10, 16, 44)])
    wo = kls(s, [(255, 255, 255), (232, 238, 252), (204, 216, 242), (176, 190, 228)], [(255, 238, 214), (255, 208, 184), (240, 168, 168), (206, 130, 156)], [(168, 200, 222), (112, 152, 188), (78, 114, 160), (52, 82, 130)])
    vi = kls(s, [(202, 196, 226), (158, 150, 194), (116, 108, 160), (80, 72, 124), (44, 40, 72)], [(246, 186, 180), (204, 134, 156), (154, 94, 134), (108, 62, 110), (58, 28, 66)], [(120, 146, 190), (86, 106, 158), (60, 76, 128), (40, 50, 98), (10, 16, 44)])
    mi = kls(s, [(222, 248, 212), (172, 222, 180), (124, 186, 154)], [(255, 228, 156), (210, 178, 122), (148, 116, 104)], [(112, 172, 162), (54, 104, 112), (32, 68, 90)])
    gn = kls(s, [(150, 214, 92), (74, 164, 76), (34, 116, 76), (22, 76, 72)], [(240, 186, 90), (166, 130, 72), (100, 88, 80), (62, 52, 78)], [(84, 156, 126), (44, 110, 112), (24, 76, 92), (14, 48, 72)])
    tl = gn
    wt = deel(s, wo, wo + 1, vi + 1, vi + 2)
    ok = kls(s, [(255, 190, 116), (238, 134, 74), (206, 70, 66), (136, 48, 66)], [(255, 184, 108), (238, 116, 74), (192, 54, 72), (120, 42, 72)], [(156, 128, 152), (118, 86, 130), (112, 50, 98), (50, 36, 80)])
    bw = deel(s, ((150, 210, 250), (214, 176, 206), (110, 158, 220)), ((86, 152, 230), (146, 116, 186), (72, 110, 188)), ((58, 104, 190), (102, 76, 152), (46, 74, 148)), vi + 3)
    rd = deel(s, ((255, 112, 100), (255, 108, 90), (196, 92, 126)), ok + 2)
    ra = kls(s, [(140, 214, 240), (76, 132, 186)], [(255, 238, 164), (252, 180, 98)], [(255, 232, 146), (246, 176, 90)])
    pa = kls(s, [(244, 228, 208), (222, 202, 186), (180, 152, 150)], [(255, 216, 170), (246, 178, 146), (188, 112, 122)], [(118, 128, 160), (90, 98, 136), (56, 62, 104)])
    ho = deel(s, ok, ((188, 122, 86), (206, 110, 82), (92, 80, 122)), ok + 2, ok + 3)
    sg = mi + 2; HG = [gn + i for i in range(4)]
    # de heuvel: drie ronde treden met een muur van paarse steen; elke trede loopt licht op en draagt twee hagen koffie
    CX, CZ = 0., 95.; TR = ((27., 0., 2.0, .075), (18.5, 2.6, 1.7, .085), (12.0, 4.85, .9, .06))
    straal = lambda h, i: 1 + .045 * np.sin(h * 3 + i * 1.7) + .03 * np.sin(h * 5 + i)
    def trede(i, R0, y0, hw, hl):
        def f(p): x, z = p[0] - CX, p[2] - CZ; r_ = np.hypot(x, z); R = R0 * straal(np.arctan2(x, -z), i); return mx((r_ - R) * .8, (p[1] - y0 - hw - hl * mx(R - r_, 0)) * .9)
        def tex(p, n, li):
            x, z = p[0] - CX, p[2] - CZ; r_ = np.hypot(x, z); hk = np.arctan2(x, -z); R = R0 * straal(hk, i); e = p[2] / O.f; bv = n[1] > .6; u = hk * R0; y = p[1] - y0 + (2.6 if i else 0) - (0 if i else 0); y = p[1] - y0 + .10 * np.sin(u * .9 + i); y = y if not i else y + .1
            # stenen: twee lagen van ongelijke brokken, elk met een licht bovenvlak en een donkere voeg
            rij = np.where(y < hw * .5 + .16 * np.sin(u * .5 + i), 0, 1); k = u / 2.1 + .5 * rij + .30 * np.sin(u * .7 + rij * 2 + i); kf = k - np.floor(k); toon = np.sin(np.floor(k) * 12.9 + rij * 7.7 + i) ; yo = np.where(rij == 0, y, y - hw * .5 - .16 * np.sin(u * .5 + i)); ht = hw * .5
            t = np.where(kf < .34, 0, np.where(kf < .74, 1, 2)) + (toon > .35) + (hk > .55); t = np.where(yo > ht - e * 1.3, mx(t - 1, 0), t); t = np.where((yo < e * .9) | (kf > 1 - e / 2.1 * .9), 4, t); v = np.where(bv, np.where(R - r_ < e * 3.0, mi, np.where(li < .5, sg, mi + 1)), vi + mn(t, 4)); return li, v
        B.D.append(Ding(f, (CX, y0, CZ), 60., Mat(vi, 5, tex=tex), groep=10 + i, rand=False))
    for i, q in enumerate(TR): trede(i, *q)
    nh = len(B.D)
    def ring(i, af, h0, h1, r_, sd):
        R0, y0, hw, hl = TR[i]; H_ = np.linspace(h0, h1, max(4, int(abs(h1 - h0) * 7))); R = R0 * straal(H_, i) - af; haag(B, np.stack([CX + R * np.sin(H_), y0 + hw + hl * af - .15 + 0 * H_, CZ - R * np.cos(H_)], 1), r_, gn, rd, 300 + sd, 2.4, sd)
    for i, af, h0, h1, sd in ((0, 2.0, -1.5, -.62, 1), (0, 2.0, -.52, -.17, 2), (0, 2.0, .10, .62, 3), (0, 2.0, 1.16, 1.5, 4), (0, 5.6, -1.5, -.75, 5), (0, 5.6, -.64, .0, 6), (0, 5.6, .30, .52, 7), (1, 2.0, -1.5, -.50, 8), (1, 2.0, -.38, .12, 9), (1, 2.0, .46, 1.45, 10), (1, 5.2, -1.4, -.3, 11), (1, 5.2, -.15, .30, 12), (1, 5.2, .60, 1.4, 13)): ring(i, af, h0, h1, .84, sd)
    nw = len(B.D)
    def trapje(i, h, br=1.5):
        R0, y0, hw, hl = TR[i]; R = R0 * straal(np.array(h), i); trap(B, CX + R * np.sin(h), CZ - R * np.cos(h) + .2, y0 + (.0 if i == 0 else -.25), hw + (.05 if i == 0 else .3), br, vi, 1500 + i * 10, 3, 1.8, 1)
    X_t, Y_t, _ = O.scherm(CX + 27. * np.sin(-.03), 0, CZ - 27. * np.cos(-.03)) + (0,); trap3(B, X_t, Y_t + 2, 0, 9, 6., 10, .55, vi, 1500, 4, 1, False); trapje(1, .22)
    HO = (wt, ra, k_)
    # huizen: op de top, op de tweede trede en beneden
    def opring(i, af, h): R0, y0, hw, hl = TR[i]; R = R0 * straal(np.array(h), i) - af; x, y, z = CX + R * np.sin(h), y0 + hw + hl * af, CZ - R * np.cos(h); X, Y = O.scherm(x, y, z); return X, Y, y
    panhuis(B, *opring(2, 4.5, -.80), 11., 8.6, 6.5, 6., .34, wt, ok, HO, ok + 2); panhuis(B, *opring(2, 4.5, .80), 11., 8.6, 6.5, 6., -.36, wt, bw, HO, bw + 1)
    panhuis(B, *opring(0, 4.6, .86), 10., 8.5, 7., 6.5, -.40, bw, ok, HO, ok + 2)
    panhuis(B, 24, 66, 0, 14, 14, 9.5, 8.5, .40, wt, ok, HO, ok + 1)
    # hagen vooraan
    n0 = n1 = len(B.D)
    r = reken(O, B.D, verst=190); idn = r['idn']; gnd = (idn == -2) & (yy > 32); rm = np.round(np.interp(X_, [0, 36, 48, 56, 200, 208, 220, 256], [46.5, 45.5, 41, 34, 34, 41, 45.5, 46.5]) + .9 * np.sin(X_ * 2 * np.pi / 51.2) + .6 * np.sin(X_ * 2 * np.pi / 19.7 + 1))[None]
    # wolkenzee achter en naast de heuvel
    lucht = b.copy(); vr = (idn == -2) | (idn == -1)
    def wolken(i, f):
        m = vr & (yy < rm); i[m & (yy > 34)] = wo + 3
        for y0, g_, mt, c, sd in ((29, .8, 9, (wo + 1, wo + 1, wo + 2, wo + 2), 3), (35, 1., 13, (wo, wo + 1, wo + 2, wo + 3), 5), (43, 1., 14, (wo, wo + 1, wo + 2, wo + 3), 8)): bank(i, y0, g_, mt, c, sd, f, plek=m)
        return i
    vl = gnd & (yy >= rm); b[vl & (yy < 50)] = mi + 1; b[vl & (yy == rm)] = mi; lg = vr & ~heel(vr, 40); lg |= vr & (xx > 56) & (xx < 70) & (yy > 23) & (yy < 31); b[lg] = gn + 2; vr &= ~lg
    yk = [46, 52, 60, 72, 86, 100, 112]; mid = np.interp(yy, yk, [127, 119, 104, 94, 97, 108, 120]); hw_ = np.interp(yy, yk, [6, 7, 9, 12, 15, 19, 24]); e = np.abs(xx - mid + 1.4 * np.sin(yy * .36) + .7 * np.sin(yy * .85)) - hw_; pad = vl & (e < 0)
    b[pad] = pa + 1; b[pad & ~(np.roll(pad, 1, 1) & np.roll(pad, -1, 1))] = pa + 2; sch = heel(vl & (r['sch'] < .5), 12); b[sch] = sg; b[sch & pad] = pa + 2
    basis = b.copy(); wand_op(b, r, B.D, list(range(nw)), k_, 5); wand_op(b, r, B.D, list(range(n0, n1)), k_, 4); zet(b, r, B.D, k_, 2, kies=list(range(nw, n0)))
    kaal = vl & np.isin(b, (L, mi + 1)); lich = np.isin(b, (gn, gn + 1)) & (idn >= nh) & (idn < nw); rr = np.random.default_rng(5); ps = []
    for Y, X in rr.permutation(np.argwhere(lich)):
        if lich[Y, X:X + 2].all() and lich[min(Y + 1, H - 1), X:X + 2].all() and all(abs(X - u) > 15 or abs(Y - w) > 4 for u, w in ps): b[Y, X:X + 2] = rd, rd; b[Y + 1, X:X + 2] = rd, rd + 1; ps.append((X, Y))
    for q in ((207, 51, 247, 53, 11, 3), (49, 62, 76, 60, 12, 5), (-12, 87, 37, 83, 14, 1), (-12, 104, 27, 101, 16, 2)): haag2(b, *q[:5], gn, rd, ho + 1, sg, vl & np.isin(b, (L, sg)), q[5])
    zandlijntjes(b, ((40, 74, 9), (66, 80, 9), (56, 94, 8), (236, 74, 7), (134, 95, 8), (150, 101, 9), (176, 97, 9), (200, 103, 10), (222, 96, 8)), mi, sg, kaal); zandlijntjes(b, ((101, 62, 6), (90, 76, 8), (95, 90, 8), (108, 100, 9)), pa, pa + 2, pad & (b == pa + 1))
    # strijdplekken: muntgroen gras op paarse steen
    for p_, sd in ((FOE, 4), (ME, 7)):
        m, al = plaat(b, p_, (mi, mi + 1, mi + 2), (vi + 1, vi + 2, vi + 3, vi + 4), sg, sd, 9, .045, ((gn, gn + 1, gn + 2), 3.4), (128, 143, 158, 174, 190, 206, 221) if p_ is FOE else (14, 40, 88, 110))
        zandlijntjes(b, [(p_[0] + dx, p_[1] + dy, n) for dx, dy, n in (((-44, -1, 9), (-22, 6, 11), (8, -8, 10), (30, 3, 11)) if p_ is FOE else ((-34, -7, 10), (18, -9, 11)))], mi, sg, m & (b == mi + 1))
    KEI = ((148, 104, 6.5, 8, .3, 3), (158, 106, 3.6, 4.4, -.4, 8), (232, 88, 5, 6, .5, 11)); KS = Bouw(O); keien(KS, KEI, Mat(vi, 5, [.70, .50, .34, .20])); r2 = reken(O, KS.D)
    for x, y, w, h_, *_ in KEI: b[(ell(x + w * .5, y + .5, w * 1.25, max(1.4, h_ * .18)) < 1) & (b == L)] = sg
    zet(b, r2, KS.D, k_, 2); polletjes(b, ((70, 74, 5), (76, 77, 4), (174, 104, 5), (208, 98, 5), (216, 100, 5), (238, 96, 5), (48, 88, 5)), (gn, gn + 1, gn + 2), sg, vl & (b == L))
    def boom(x, voet, y, a_): buis2(b, [(x - .5, voet), (x + .2, voet - 4), (x, y)], [a_ * .20, a_ * .15, a_ * .14], vi, (.62, .10, -.4), yy <= voet); boomkroon(b, x, y, a_, [tl, tl + 1, tl + 2, tl + 3, tl + 3], a_ > 7)
    for X, Y, a_ in ((93, 17, 5.), (163, 17, 5.4)): boom(X, Y, Y - 8, a_)
    zo = s.k([(255, 244, 206)], [(255, 196, 124)], [(178, 194, 226)]); s.img = b; hemellicht(s, ((66, 8, 5.6), (52, 25, 9), (78, 9, 7)), (wt, zo), (wt, wt + 1), 40, ((60, 4), (92, 5), (100, 16), (160, 4), (170, 11), (186, 5), (206, 9), (224, 4), (232, 14), (40, 6)))
    films(s, [(0, 16, 88, 32), (176, 16, 64, 32)], [lambda i, f=f: wolken(i, f * 2 * np.pi / 6) for f in range(6)], 16); return klaar(s)


SCENES = [laguneroute, woestijndorp, kloofdorp, koffiedorp]


def main():
    """vel: per scene dag, avond en nacht op 3x, en de dag in het gevechtsscherm met een grote en een kleine Pokemon"""
    from finale_fire import gevecht
    n = [f.__name__ for f in SCENES]; B, Hh = 720, 336; v = Image.new('RGB', (5 * (B + 8) + 8, len(n) * (Hh + 26) + 8), (24, 20, 28)); d = ImageDraw.Draw(v)
    for i, q in enumerate(n):
        y = 8 + i * (Hh + 26); im = [Image.open(f'{HIER}/beeld/{q}_{t}.png').convert('RGB').crop((0, 0, 240, 112)) for t in ('dag', 'avond', 'nacht')]; im += [gevecht(im[0], 'charizard', 'tyranitar'), gevecht(im[0], 'sandygast', 'growlithe')]
        for j, (a, lab) in enumerate(zip(im, ('dag', 'avond', 'nacht', 'gevecht, groot', 'gevecht, klein'))): d.text((8 + j * (B + 8), y), f'{q}: {lab}', fill=(255, 226, 150)); v.paste(a.crop((0, 0, 240, 112)).resize((B, Hh), 0), (8 + j * (B + 8), y + 14))
    v.save(f'{HIER}/vel_g3_droog.png'); print('vel_g3_droog.png', v.size)


if __name__ == '__main__': main()
