"""Ronde 6, reeks 3, groep water: onder water (onderwater), Aguarriba (watervalstad) en het dode koraal in de diepzee (doodkoraal).
Wrak, kliffen, keien, huizen, bruggen en het dode koraal zijn driedimensionaal gebouwd en per pixel doorgerekend (gereedschap uit g3_oud.py; Bouw, klif, huisdelen en palm zijn
overgenomen uit g3_kust.py, zodat dit bestand los staat). Wier, bellen en watervallen bewegen echt (film). Gebruik: python3 g3_water.py [scene ...] (bouwt en maakt vel_g3_water.png)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import Scene, schijf, heel, wn, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, omtrek, WEG
from droom import kls, ell, tint, trossen, plaat, buis2, LI
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, draai3, veel, smin, afstand, schoon
from g3_oud import start, Oog, reken, zet, draai, gevel, loof, bosvoet, struikje, graspol, polletjes, richels, hemel


# ================================================================ gereedschap
class Bouw:
    """verzamelt de dingen van een scene; alles wordt gemeten in beeldpixels op de plek waar het staat"""
    def __init__(o, oog): o.O, o.D = oog, []
    def plek(o, sx, sy): g = o.O.grond(sx, sy); return g, g[2] / o.O.f
    def erbij(o, c, q, a, f, r_, mat, groep, rand=True, hoog=0, werp=True):
        """f krijgt het punt in pixels, in het eigen assenstelsel van het ding (x = breed, y = omhoog, z = van je af)"""
        o.D.append(Ding(lambda p: f(draai(p, c, a) / q) * q, c + (0, hoog * q, 0), r_ * q, mat, rand=rand, groep=groep, werp=werp)); return len(o.D) - 1
    def tex(o, c, q, a, f):
        """textuur: f(punt in pixels, normaal in het eigen stelsel, licht, vaste kleur) geeft licht en vaste kleur (-1 = tint volgt het licht)"""
        def t(p, n, li): cs, sn = np.cos(a), np.sin(a); return f(draai(p, c, a) / q, np.stack([n[0] * cs - n[2] * sn, n[1], n[0] * sn + n[2] * cs]), li, np.full(len(li), -1))
        return t


def zadel(q, w, h, d, dh, ov, dik=2.6, zak=.8):
    """zadeldak als een echte kap: nok langs x op hoogte h + dh, halve breedte w, halve diepte d, overstek ov, dikte dik; van opzij kijk je eronder"""
    x, y, z = q; y = y + zak * (1 - (x / w) ** 2); s_ = np.hypot(dh, d + ov); sch = ((np.abs(z) - d - ov) * dh + (y - h) * (d + ov)) / s_
    return np.maximum(np.maximum(np.maximum(sch, np.abs(x) - w - ov * .9), h - 2.4 - y), -np.maximum(sch + dik, w - .6 - np.abs(x)))


def gevelmuur(q, w, h, d, dh):
    """romp van een huis: muren met een puntgevel aan de korte kant"""
    x, y, z = q; return np.minimum(doos3(q, (0, h / 2, 0), (w, h / 2 + 1, d), .8), np.maximum(((np.abs(z) - d) * dh + (y - h) * d) / np.hypot(dh, d) + 1.6, np.maximum(np.abs(x) - w, h - 2 - y)))


def pannen(q, n, li, v, k, d, ov, h, dh, w, rij=5., br=6.5, rand=None, seed=1):
    """rijen dakpannen: elke rij een geschulpte schaduwrand, om en om verspringende naden, een paar lichtere pannen; de kopse kant is een houten windveer. k = eerste van vier tinten"""
    x, y, z = q; vlk = np.abs(n[0]) < .72; hel = np.hypot(dh, d + ov); y0 = y + .8 * (1 - (x / w) ** 2); s_ = np.clip((h + dh - y0) / dh, 0, 1.3) * hel; r_ = np.floor(s_ / rij); u = x / br + .5 * (r_ % 2) + .13 * r_; i = np.floor(u); g_ = u - i
    f = (s_ / rij - r_) + .22 * (np.abs(g_ - .5) * 2) ** 2; toon = np.random.default_rng(seed).random((60, 60))[r_.astype(int) % 60, i.astype(int) % 60]
    t = np.where(toon > .74, 0, 1); t = np.where((f > .82), 2, t); t = np.where((g_ < .17) & (f > .35) & (t < 2), 2, t); t = np.where((li < .46) & vlk, t + 1, t); nok = s_ < 2.6; t = np.where(nok, np.where((x / 7.) % 1 < .17, 2, 0), t); v = np.where(vlk, k + np.minimum(t, 3), v)
    if rand is not None: v = np.where(~vlk, np.where(li > .5, rand, rand + 1), v)
    return li, v


def keien(B, lijst, mat, groep=900):
    """rotsblokken zoals op de kaart: een breed blok met een schuine kop, een licht linkervlak, een voorvlak en een donker rechtervlak, elk een eigen vorm. lijst = (x, y, halve breedte, hoogte, draaiing, zaad)"""
    for i, (sx, sy, w, h, a, sd) in enumerate(lijst):
        c, q = B.plek(sx, sy); r = np.random.default_rng(sd); j = lambda v: r.uniform(-v, v)
        V = [(-.95, .16 + j(.10), -.25, .88), (-.35 + j(.15), .12, -.9, .82), (.55 + j(.15), .10 + j(.08), -.8, .84), (.98, .16 + j(.1), .1, .86), (-.22 + j(.15), .95, -.22, .74 + j(.06)), (.40 + j(.12), .90, -.05, .80 + j(.05)), (-.75, .62, -.1, .92 + j(.04)), (.80, .55, -.2, .92 + j(.04)), (.1, .4, 1, .9), (-.1 + j(.3), .55, -.85, .93 + j(.03))]
        V = [(np.array(v[:3]) / np.linalg.norm(v[:3]), v[3]) for v in V]
        def f(p, w=w, h=h, V=V):
            u = (p[0] / w, p[1] / h, p[2] / (w * .8)); bb = .03 * np.sin(u[0] * 5 + sd) + .03 * np.sin(u[1] * 6 + u[2] * 4); m = None
            for v, k in V: e = v[0] * u[0] + v[1] * u[1] + v[2] * u[2] - k; m = e if m is None else -smin(-m, -e, .05)
            return np.maximum(m + bb, np.sqrt(u[0] ** 2 + u[1] ** 2 + u[2] ** 2) - 1.12) * min(w, h) * .65
        B.erbij(c, q, a, f, max(w, h) * 1.4, mat, groep + i)


def klif(B, V, HK, c_, groep, seed=1, lob=.75, golfl=3.6, hg=None):
    """klif met een grasdek: V = plattegrond (x, z), HK = hoogte. De wand bestaat uit een rij zware, ronde pijlers van ongelijke breedte met diepe kloven ertussen, elk met een uitstekende
    middenbank, en gras dat in kwasten over de rand hangt. c_ = (rots (4), gras (4))"""
    ro, gr = c_; hg = hg or gr + 1; m_ = np.array([np.mean([v[0] for v in V]), HK / 2, np.mean([v[1] for v in V])]); R = max(np.hypot(v[0] - m_[0], v[1] - m_[2]) for v in V) + HK
    r = np.random.default_rng(seed); br = np.cumsum(r.uniform(.65, 1.45, 80)) * golfl; br -= br[40]; uit = r.uniform(-.5, .5, 81); bank = r.uniform(.40, .62, 81)
    def pijler(p): u = p[0] + p[2] * .8 + .35 * np.sin(p[1] * 1.1 + seed); i = np.clip(np.searchsorted(br, u), 1, 79); f = (u - br[i - 1]) / (br[i] - br[i - 1]); return u, i, f
    def f(p):
        u, i, g_ = pijler(p); bol = np.sqrt(np.clip(1 - (2 * g_ - 1) ** 2, 0, 1)); y = p[1] / HK; d = veel(p[0], p[2], V) + lob * (1 - bol) - uit[i] * .5 * bol - .30 * bol * np.clip((bank[i] - y) * 9, 0, 1) + .25 * y
        v = p[1] - HK; r_ = .3; return (np.hypot(np.maximum(d + r_, 0), np.maximum(v + r_, 0)) + np.minimum(np.maximum(d + r_, v + r_), 0) - r_) * .40
    def tex(p, n, li):
        u, i, g_ = pijler(p); px = p[2] / B.O.f; y = p[1] / HK; top_ = (n[1] > .6) & (p[1] > HK - .5); v = np.full(len(li), -1)
        t = np.where(g_ < .16, 1, np.where(g_ < .46, 0, np.where(g_ < .74, 1, 2))); voeg = np.minimum(g_, 1 - g_) * (br[i] - br[i - 1]) < px * .75; dy = (bank[i] + .05 * np.sin(u * 2.2) - y) * HK / px
        t = np.where((dy > 0) & (dy < 1.05), 0, np.where((dy <= 0) & (dy > -1.6), t + 1, t)); breuk = (np.abs(g_ - .55 - .12 * np.sin(p[1] * 2.4 + i)) * (br[i] - br[i - 1]) < px * .5) & (dy > 1.) & (i % 2 == 0); t = np.where(breuk, t + 1, t); t = np.where(y < .10, t + 1, t); t = np.where(voeg, 3, t); t = np.where((li < .20) & (g_ > .30), np.maximum(t, 2), t); t = np.where((li < .30) & (t == 0), 1, t); v = ro + np.minimum(t, 3)
        hang = p[1] > HK - .30 - .75 * np.abs(np.sin(u * 1.7 + seed)) * (.35 + .65 * np.abs(np.sin(u * .53 + 1))) - px; v = np.where(~top_ & hang, np.where((g_ < .5) & (p[1] > HK - .3 - 2 * px), hg, hg + 1), v); return li, np.where(top_, np.where(li > .60, gr, gr + 1), v)
    B.D.append(Ding(f, m_, R, Mat(ro, 4, [.62, .42, .25], tex=tex), groep=groep)); return len(B.D) - 1


def veerblad(b, x, y, l_, hoek, val, br, c, plek=None):
    """palmblad: een gebogen nerf met slippen die er schuin van afhangen; licht op de rug, effen flank, donkere punten. c = (nerf, licht, midden, donker)"""
    n = int(l_ * 3); st = l_ / n; vx, vy = np.cos(hoek), np.sin(hoek); P = []; m = np.zeros((H, W), bool); X, Y = float(x), float(y)
    for i in range(n): P.append((X, Y, vx, vy)); X += vx * st; Y += vy * st; vy += val * st / l_; q = np.hypot(vx, vy); vx, vy = vx / q, vy / q
    sn = np.sign(P[-1][0] - x) or 1; diep = np.full((H, W), 99.)
    for i, (a, e, ux, uy) in enumerate(P):
        u = i / n; t = (i * st / (1.9 + br * .10)) % 1; h = br * min(1, u * 4 + .25) * (1 - u ** 2.6) ** .7 * (1.02 - .55 * t)
        for j in np.arange(0, h + .01, .5):
            A, E = int(round(a + sn * j * (.42 - .3 * abs(uy)))) % W, int(round(e + j * (.95 - .25 * abs(uy))))
            if 0 <= E < H and (plek is None or plek[E, A]): m[E, A] = True; diep[E, A] = min(diep[E, A], j / max(h, 1))
        for j in np.arange(0, h * .42 * (1 - .4 * t), .5):                                       # korte slippen aan de bovenkant
            A, E = int(round(a + sn * j * .8 + uy * sn * j * .3)) % W, int(round(e - j * .55))
            if 0 <= E < H and (plek is None or plek[E, A]): m[E, A] = True; diep[E, A] = min(diep[E, A], .05)
    b[m] = c[2]; b[m & (diep < .34)] = c[1]; on = m & ~np.roll(m, -1, 0); b[on & (diep > .3)] = c[3]
    for i, (a, e, ux, uy) in enumerate(P):
        A, E = int(round(a)) % W, int(round(e))
        if 0 <= E < H and m[E, A] and i < n * .92: b[E, A] = c[0]


VEREN = ((-1.95, .62, 1), (-1.20, .62, 1), (2.75, .80, 1), (.40, .80, 1), (3.05, 1., 0), (.10, 1., 0), (-2.55, .98, 0), (-.60, .98, 0), (2.2, .62, 0), (.95, .60, 0))
def palmboom(b, x0, y0, x1, y1, bocht, dik, maat, st, gr, wind=0., breed=.30, kokos=None, plek=None, veren=VEREN):
    """palm met een gebogen, geringde stam (rond: licht links, donker rechts) en een kroon van tien bladeren, de achterste donkerder. st = vier tinten stam, gr = vier tinten blad"""
    n = int(abs(y1 - y0)) + 1; vl = np.ones((H, W), bool) if plek is None else plek
    for i in range(n * 2):
        u = i / (n * 2 - 1); X = x0 + (x1 - x0) * u + bocht * np.sin(np.pi * u) * (1 - .3 * u); Y = int(round(y0 + (y1 - y0) * u)); w = dik * (1 - .42 * u) * (1 + .55 * max(0, 1 - u / .08)); ring = int((y0 - Y) / max(3., dik * .62)) != int((y0 - Y - 1) / max(3., dik * .62))
        for X_ in range(int(np.ceil(X - w / 2)), int(np.ceil(X + w / 2))):
            f = (X_ - X) / w * 2; t = 0 if f < -.30 else 1 if f < .28 else 2; t = min(t + ring, 3)
            if 0 <= Y < H and vl[Y, X_ % W]: b[Y, X_ % W] = st[t]
    for h, l_, ach in veren:
        veerblad(b, x1 + wind * .4, y1, maat * l_, h + wind * .05 * (1 if abs(h) < 1.57 else -1) * np.sign(np.cos(h) or 1), 1.75, maat * breed, (gr[ach], gr[1 + ach], gr[1 + ach], gr[2 + ach]), plek)
    if kokos is not None:
        for dx, dy in ((-1.6, 1.6), (1.4, 2.0)): m = (ell(x1 + dx, y1 + dy, 1.7, 1.7) < 1) & vl; b[m] = kokos[1]; b[m & (ell(x1 + dx - .5, y1 + dy - .5, 1.0, 1.0) < 1)] = kokos[0]


def buis(b, pts, dikte, c, g=(.80, .40, -.10), n=10, plek=None):
    """snelle ronde buis met ronde koppen: het licht volgt de ronding, ook aan het uiteinde. c = tinten van licht naar donker. Geeft het masker"""
    p = np.array(boog(pts, n)); rr = np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(dikte)), dikte); q = max(dikte) + 1.5
    x0, x1 = int(np.floor(p[:, 0].min() - q)), int(np.ceil(p[:, 0].max() + q)); y0, y1 = max(int(np.floor(p[:, 1].min() - q)), 0), min(int(np.ceil(p[:, 1].max() + q)), H - 1); m = np.zeros((H, W), bool)
    if y1 < y0: return m
    Y, X = np.mgrid[y0:y1 + 1, x0:x1 + 1]; a = (X[..., None] - p[:, 0]) / rr; e = (Y[..., None] - p[:, 1]) / rr; d = np.hypot(a, e); i = d.argmin(-1)[..., None]; pak = lambda v: np.take_along_axis(v, i, -1)[..., 0]; d, a, e = pak(d), pak(a), pak(e); in_ = d < 1
    l_ = a * LI[0] + e * LI[1] + np.sqrt(np.clip(1 - d * d, 0, 1)) * LI[2]; t = sum((l_ < k).astype(int) for k in g); m[Y[in_], X[in_] % W] = True; T = np.zeros((H, W), int); T[Y[in_], X[in_] % W] = np.array(c)[t[in_]]
    if plek is not None: m &= plek
    b[m] = T[m]; return m


PALET = {}
PALET['watervalstad'] = [[*range(1, 14), 22], [1, *range(6, 18), 23], [1, 7, 8, 9, *range(14, 21), 23, 24, 25], [*range(1, 9), 21, 22, 13, 11, 12, 16]]
PALET['onderwater'] = [[1, *range(25, 34), *range(8, 12)], [*range(1, 8), *range(15, 22)], [*range(1, 8), 12, 13, 14, 22, 23, 24, 28], [*range(1, 8), *range(8, 15)]]


ALLES = np.ones((H, W), bool)
BU = lambda m: (np.roll(m, 1, 1) | np.roll(m, -1, 1) | np.pad(m, ((1, 0), (0, 0)))[:H] | np.pad(m, ((0, 1), (0, 0)))[1:]) & ~m
def neer(m, n=1): return np.pad(m, ((n, 0), (0, 0)))[:H]


def groep_(b, delen, c, k_, plek=None, g=(.80, .40, -.10)):
    """een ding uit losse buizen, van achter naar voren: elke buis legt een donkere rand op wat erachter ligt, en het geheel krijgt een omtrek. delen = (punten, diktes, tint erbij)"""
    lg = np.full((H, W), -1); al = np.zeros((H, W), bool); C = [*c, *[c[-1]] * 3]
    for pts, dik, erbij in delen:
        t = np.full((H, W), -1); m = buis(t, pts, dik, [C[i + erbij] for i in range(4)], g); r_ = BU(m) & al; r_ &= np.roll(m, 1, 1) | neer(m) | np.roll(m, -1, 1); lg[r_] = c[-1]; lg[m] = t[m]; al |= m
    if plek is not None: al &= plek
    b[al] = lg[al]; o = BU(al) & (plek if plek is not None else True); b[o] = k_; return al


def koraal(b, x, y, a, c, k_, sch, plek, soort=0, om=None):
    """vingerkoraal zoals op de kaart: dikke, ronde vingers uit een voet, de buitenste laag en opzij, de middelste hoog; elke vinger is een buis met een ronde lichte top"""
    q = (ell(x + a * .45, y + .6, a * 1.05, max(1.4, a * .20)) < 1) & plek; b[q] = sch
    V = (((-.30, .92, -.10), (.34, .84, .16), (-.92, .52, -.34), (.96, .46, .36), (-.58, .72, .10), (.66, .66, -.04), (.02, .74, .06)),
         ((.22, .98, .22), (-.26, .80, -.22), (.86, .62, .24), (-.86, .40, -.42), (-.55, .62, -.06), (.52, .56, -.10)),
         ((-.10, .86, -.20), (.42, .78, .24), (-.80, .62, -.18), (.90, .34, .40), (-.40, .52, .16), (.16, .50, .10)),
         ((-.18, 1.55, -.25), (.30, 1.22, .30), (-.62, 1.10, -.45), (.74, .88, .40), (-.94, .56, -.30), (.98, .48, .30), (.06, .80, .10), (-.42, .62, -.05)))[soort]
    D = []
    for i, (u, h, bo) in enumerate(V):
        d = a * (.155 if a > 7 else .19); X, Y = x + u * a, y - h * a; D.append(([(x + u * a * .22, y - a * .05), (x + u * a * .72 + bo * a * .10, y - h * a * .42), (X, Y)], [d * 1.15, d * .92, d * 1.02], 1 if i < 2 else 0))
    D.append(([(x - a * .26, y - a * .10), (x + a * .26, y - a * .08)], [a * .20, a * .20], 0)); m = groep_(b, D, c, k_, plek if om is None else om); return m


def wierplant(x, y, h, zw, seed, maat=1., n=None):
    """de buizen van een wierplant: een golvende steel met om en om lange bladeren die naar boven krullen. zw = stand van de stroming (radialen); een golf loopt van de voet naar de top"""
    r = np.random.default_rng(seed); A = r.uniform(1.5, 2.6) * maat; f = r.uniform(.055, .075); fs = r.uniform(0, 6); lijn_ = lambda t: x + (A * np.sin(t * h * f + fs) + 2.4 * maat * t * np.sin(zw - t * 2.6 + fs * .2)) * min(1, t * 3); n = n or int(h / (5.2 * maat)); D = []
    for i in range(n):
        t = .10 + .84 * i / n; z = -1 if i % 2 else 1; X, Y = lijn_(t), y - t * h; l_ = (5.4 + 3.4 * np.sin(np.pi * min(t * 1.05, 1)) ) * maat * r.uniform(.88, 1.12); s_ = .22 * np.sin(zw - t * 2.6 - .7 + fs * .2)
        D.append(([(X, Y), (X + z * l_ * (.42 + s_ * z * .5), Y - l_ * .28), (X + z * l_ * (.74 + s_ * z), Y - l_ * .84)], [.6 * maat, 1.7 * maat, .5], 0 if z < 0 else 1))
    D.append(([(lijn_(t), y - t * h) for t in np.linspace(0, 1, 8)], [1.15 * maat, .95 * maat, .8 * maat, .6], 1)); X = lijn_(1.); D.append(([(X, y - h), (X - 1.2 + 1.5 * np.sin(zw - 2.6), y - h - 4 * maat), (X + .4 + 3 * np.sin(zw - 3), y - h - 7.5 * maat)], [.7, 1.4 * maat, .4], 0)); return D


def bel(b, x, y, r_, c, plek):
    """luchtbel: een holle bol met een lichte rand, een fonkeling linksboven en een zachte weerschijn rechtsonder. c = (wit, rand, vulling)"""
    x, y = int(round(x)), int(round(y)); V = {1: ('ab', 'bc'), 2: ('.bb.', 'bacb', 'bccb', '.bb.'), 3: ('.bbb.', 'baccb', 'bcccb', 'bccab', '.bbb.')}[r_]
    for j, q in enumerate(V):
        for i, k in enumerate(q):
            Y, X = y + j - r_, (x + i - r_) % W
            if k != '.' and 0 <= Y < H and plek[Y, X]: b[Y, X] = c['abc'.index(k)]


def bellen(b, pluimen, fase, n, c, plek):
    """pluimen (x, van, tot, afstand, zaad): bellen op vaste afstand die in n beelden precies een afstand stijgen, slingeren en onderweg groter worden"""
    for x, y0, y1, st, sd in pluimen:
        i = 0
        while True:
            Y = y0 - (i + fase / n) * st
            if Y < y1: break
            u = (y0 - Y) / (y0 - y1); bel(b, x + 1.8 * np.sin(Y * .22 + sd) * min(1, u * 4), Y, 1 if u < .30 else 2 if u < .72 or sd % 2 else 3, c, plek); i += 1


def schelp(b, x, y, c, k_, sch, parel):
    """schelp (waaier met ribben) of parel van de kaart: een paar pixels, met lichtkant, schaduwkant, omtrek en slagschaduw"""
    V = ('.kkk.', 'kaabk', 'kabck', 'kbcck', '.kkk.') if parel else ('..kkkkk..', '.kabacbk.', 'kabacbcdk', 'kbabcbcdk', '.kkbcbkk.', '...kkk...')
    b[(ell(x + 3, y, 3.4, 1.2) < 1)] = sch
    for j, q in enumerate(V):
        for i, t in enumerate(q):
            if t != '.': b[y - len(V) + 1 + j, x - len(q) // 2 + i] = k_ if t == 'k' else c['abcd'.index(t)]


def zandribbels(b, plekken, licht, sch, plek):
    """windribbels: korte gebogen rug met een schaduwlijn eronder, in groepjes van twee"""
    for x, y, n in plekken:
        for dx, dy, v in ((0, 0, 1.), (n * .55, 3, .7)):
            m = int(n * v)
            for i in range(m):
                Y = int(round(y + dy - (1.2 + n * .05) * np.sin(np.pi * i / m))); X = int(x + dx + i) % W
                if 0 <= Y < H - 1 and plek[Y, X] and plek[Y + 1, X]:
                    b[Y, X] = licht
                    if 0 < i < m - 1: b[Y + 1, X] = sch


def wrak(B, sx, sy, a, c_, L_=36., stamp=.10, rol=-.16, zink=3.):
    """gezonken houten schip van de kaart: een bolle romp van planken met een boeg en een hoge spiegel, half in het zand en schuin weggezakt, met een gat in de zij, een open dek en een
    mast met een ra. c_ = (hout, donker). De boeg wijst naar +x"""
    c, q = B.plek(sx, sy); ho, k_ = c_; bm = 12.; cs, sn = np.cos(stamp), np.sin(stamp); cr, sr = np.cos(rol), np.sin(rol)
    def eigen(p): x, y, z = p[0], p[1] + zink, p[2]; x, y = x * cs + y * sn, y * cs - x * sn; y, z = y * cr + z * sr, z * cr - y * sr; return x, y, z
    rnd = lambda x: 14. + 8.5 * np.clip(x / L_, 0, 1.2) ** 2.4 + 7. * np.clip((-x / L_ - .45) / .1, 0, 1)
    def half(x, y): v = np.clip(y / rnd(x), 0, 1); u = x / L_; lu = np.where(u > 0, u / (.78 + .24 * v), -u / (.88 + .12 * v)); return bm * np.sqrt(np.clip(1 - np.clip(lu, 0, 1) ** np.where(u > 0, 2.2, 5.), 0, 1)) * np.clip(.30 + .78 * v ** .55, 0, 1.02) - 26 * np.clip(lu - 1, 0, 1)
    gat = lambda x, y: np.hypot((x + 11) / 7.2, (y - 8.) / 4.6) - 1 - .16 * np.sin(np.arctan2(y - 8, x + 11) * 5 + 1)
    def romp(p):
        x, y, z = eigen(p); h_ = half(x, y); R = rnd(x); bu = np.maximum(np.maximum(np.abs(z) - h_, y - R), -y - 3); bi = np.maximum(np.maximum(np.abs(z) - h_ + 1.9, R - 6.5 - y), np.abs(x) - L_ + 3); g_ = np.maximum(gat(x, y) * 4.6, z + 3)
        rib = np.maximum(np.maximum(np.abs((np.abs(x) + 2.) % 8 - 4) - .7, np.abs(z) - h_ + .6), np.maximum(y - R - 2.2 * (np.sin(x * 1.7) > -.2) + .5, R - 7 - y)); return np.minimum(np.maximum(np.maximum(bu, -bi), -g_), np.where(np.abs(x) < L_ - 6, rib, 9)) * .5
    def rt(p, n, li, v):
        x, y, z = eigen(p); R = rnd(x); o = R - y; buiten = np.abs(z) > half(x, y) - 1.3; pl = o / 3.2; f = pl - np.floor(pl); r_ = np.floor(pl); nd = np.abs((x / 15. + .37 * r_) % 1 - .5) < .035; li = li + .07 - .20 * ((f < .27) & buiten & (o > 2)) - .20 * (nd & buiten & (o > 2)) + .10 * (np.sin(r_ * 2.4 + np.floor(x / 15. + .37 * r_ + .5) * 1.7) > .62)
        v = np.where(~buiten & (o > 5.6), np.where(np.abs((z / 3.2) % 1) < .28, ho + 3, ho + 2), v); e = gat(x, y); v = np.where((e < .10) & (z < 0) & (z > -half(x, y) + 1.2), k_, v); v = np.where(buiten & (z < 0) & (e < .30) & (e > .02) & (v != k_), np.where((x + 11) + (y - 8) < 0, ho + 3, ho), v); li = np.where(o < 1.7, li + .14, li); return li, v
    B.erbij(c, q, a, romp, 46, Mat(ho, 4, [.62, .42, .25], tex=B.tex(c, q, a, rt)), 600, hoog=10)
    mast = lambda p: (lambda e: np.min([staaf3(e, (4, 6, 0), (6.5, 45, 0), 1.9, 1.25), staaf3(e, (6.2, 35, -11), (5.6, 37.5, 12), 1.15, .9)], 0))(np.stack(eigen(p)))
    B.erbij(c, q, a, mast, 40, Mat(ho, 4, [.66, .44, .26]), 601, hoog=28); return c, q


ROTS = 900; SOL_ = np.array([-.55, .68, -.48]); SOL_ /= np.linalg.norm(SOL_)
def zet2(b, r, D, k_, n=5, **kaart):
    """zet() voor materialen waarvan de tinten niet naast elkaar staan: Mat(ROTS, ...) wordt de lijst rots=[...]"""
    zet(b, r, D, k_, n)
    for i, v in enumerate(kaart.get('rots', ())): b[b == ROTS + i] = v


def zonketempel(B, sx, sy, a, kl):
    """de gezonken trappiramide van de kaart, ver weg: vier treden in driekwart (bovenvlak, lichte en donkere kant), een trap tussen twee wangen en een huisje met een zwaar dak"""
    c, q = B.plek(sx, sy); T = ((22.5, 0, 7), (17, 7, 7), (11.5, 14, 6))
    def vlk(p, n, li, v): zij = np.abs(n[0]) > np.abs(n[2]); return np.where(n[1] > .6, 0, np.where(zij, 3 if a > 0 else 1, 1 if a > 0 else 3))
    for w, y0, h in T:
        def tx(p, n, li, v, w=w, y0=y0, h=h): t = vlk(p, n, li, v); y = p[1] - y0; t = np.where((n[1] < .6) & (y > h - 1.7), np.maximum(t - 1, 0), t); u = np.where(np.abs(n[0]) > np.abs(n[2]), p[2], p[0]); t = np.where((n[1] < .6) & (np.abs(y - h * .42) < .5) & (np.sin(u * .55 + y0) > -.1), np.minimum(t + 1, 3), t); return li, kl + t
        B.erbij(c, q, a, lambda p, w=w, y0=y0, h=h: doos3(p, (0, y0 + h / 2, 0), (w, h / 2, w * .8), .5), 40, Mat(kl, 4, tex=B.tex(c, q, a, tx)), 1, rand=False, hoog=12)
    def trap(p): z = -p[2] - 8.4; hz = 20 - (z) * 1.85; return np.maximum(np.maximum(np.abs(p[0]) - 5.6, p[1] - np.minimum(hz + 8, 20.6)), np.abs(p[2] + 10) - 10.) * .45
    B.erbij(c, q, a, trap, 40, Mat(kl, 4, tex=B.tex(c, q, a, lambda p, n, li, v: (li, kl + np.where(np.abs(n[0]) > .7, 3, np.where(np.abs(p[0]) > 3.9, 0, np.where((p[1] / 2.9) % 1 < .45, 2, 1)))))), 1, rand=False, hoog=10)
    B.erbij(c, q, a, lambda p: doos3(p, (0, 24, 1), (7.4, 5, 6.4), .4), 40, Mat(kl, 4, tex=B.tex(c, q, a, lambda p, n, li, v: (li, kl + np.where((n[2] < -.7) & (np.abs(p[0]) < 2.4) & (p[1] < 27), 3, vlk(p, n, li, v))))), 1, rand=False, hoog=24)
    B.erbij(c, q, a, lambda p: doos3(p, (0, 30.6, 1), (9.8 - .12 * (p[1] - 28), 2.8, 8.6 - .12 * (p[1] - 28)), .8), 40, Mat(kl, 4, tex=B.tex(c, q, a, lambda p, n, li, v: (li, kl + np.where(np.abs(p[1] - 30.4) < .5, 3, vlk(p, n, li, v))))), 1, rand=False, hoog=30)


def barsten(b, r, lijst_, k_, kl):
    """een gebogen breuk over elke kei. kl = tinten van licht naar donker"""
    kl = list(kl)
    for i, (x, y, w, h, *_) in enumerate(lijst_):
        if w < 6: continue
        v = 1 if i % 2 else -1; m = (r['idn'] == i) & (b != k_); p = lijn(boog([(x + v * w * .10, y - h * .98), (x + v * w * .02, y - h * .74), (x + v * w * .26, y - h * .62)], 8)) & m
        o = b.copy()
        for a, c in enumerate(kl): b[p & (o == c)] = kl[min(a + 2, len(kl) - 1)]


def rif(B, sx, sy, terrassen, ro, za, groep, seed=1, breed=11., diep=2.6):
    """rifrots in terrassen zoals op de kaart: elke wand is een rij zware, ronde koppen van ongelijke breedte met diepe kloven ertussen en een uitstekende bank op wisselende hoogte;
    het licht volgt elke kop. Op elk terras ligt zand dat als een lichte lip over de rand hangt. terrassen = (dx, dz, halve breedte, halve diepte, hoogte) in beeldpixels, van laag naar hoog"""
    c, q = B.plek(sx, sy); R = max(abs(t[0]) + t[2] for t in terrassen) + max(t[4] for t in terrassen); r = np.random.default_rng(seed)
    for j, (dx, dz, w, d, h) in enumerate(terrassen):
        V = [(dx + w * np.cos(t) * (1 + .10 * np.sin(3 * t + seed + j) + .06 * np.sin(5 * t + j * 2)), dz + d * np.sin(t) * (1 + .10 * np.sin(2 * t + seed * 2 + j))) for t in np.linspace(0, 2 * np.pi, 14, endpoint=False)]
        br = np.cumsum(r.uniform(.62, 1.5, 60)) * breed; br -= br[30] + r.uniform(0, breed); uit = r.uniform(-1.3, 1.3, 61); bank = r.uniform(.34, .66, 61); h0 = terrassen[j - 1][4] if j else 0
        def kop(p, br=br, j=j): u = p[0] + .55 * p[2] + 1.6 * np.sin(p[1] * .17 + seed + j); i = np.clip(np.searchsorted(br, u), 1, 59); return i, (u - br[i - 1]) / (br[i] - br[i - 1]), br[i] - br[i - 1]
        def rand_(p, h=h, j=j): return h + .9 * np.sin(p[0] * .16 + seed + j) + .7 * np.sin(p[2] * .21 + p[0] * .07)
        def f(p, V=V, h=h, uit=uit, bank=bank, h0=h0, kop=kop, rand_=rand_):
            i, g_, _ = kop(p); bol = np.sqrt(np.clip(1 - (2 * g_ - 1) ** 2, 0, 1)); y = (p[1] - h0) / (h - h0); e = veel(p[0], p[2], V) + diep * (1 - bol) - uit[i] * bol - 1.2 * bol * np.clip((bank[i] - y) * 6, 0, 1) + 1.2 * y; v = p[1] - rand_(p); r_ = 1.6
            return (np.hypot(np.maximum(e + r_, 0), np.maximum(v + r_, 0)) + np.minimum(np.maximum(e + r_, v + r_), 0) - r_) * .42
        def tex(p, n, li, v, h=h, j=j, dx=dx, w=w, bank=bank, h0=h0, kop=kop, rand_=rand_):
            i, g_, b_ = kop(p); y = (p[1] - h0) / (h - h0); hh = rand_(p); op_ = (n[1] > .60) & (p[1] > hh - 2.4); lip = (p[1] > hh - 1.8 - 2.2 * np.abs(np.sin((p[0] + .55 * p[2]) * .19 + seed + j))) & ~op_
            t = np.where(g_ < .14, 1, np.where(g_ < .44, 0, np.where(g_ < .74, 1, 2))) + ((p[0] - dx) / w > .42) + (n[0] > .62); dy = (bank[i] + .05 * np.sin(p[0] * .3) - y) * (h - h0); t = np.where((dy > 0) & (dy < 1.1), np.maximum(t - 1, 0), np.where((dy <= 0) & (dy > -1.6), t + 1, t)); t = np.where(y < .12, t + 1, t); t = np.where(np.minimum(g_, 1 - g_) * b_ < .8, 3, t); t = np.where(li < .24, np.maximum(t, 2), t)
            return li, np.where(op_, np.where(li > .5, za[1], za[2]), np.where(lip, np.where(p[1] > hh - 1.5, za[0], np.where(t < 3, za[1], za[2])), ro + np.minimum(t, 3)))
        B.erbij(c, q, 0., f, R + 4, Mat(ro, 4, tex=B.tex(c, q, 0., tex)), groep, hoog=h * .4)


# ================================================================ 1. onder water: het rif bij Azul Strait, met het gezonken schip in een lichtbundel
def zandvoet(b, x0, x1, y, c, seed, hoog=2.6):
    """opgewaaid zand tegen de voet van een ding: een lage, golvende rug met een lichte kam, zodat er geen rechte onderkant overblijft"""
    X = np.arange(x0, x1 + 1); u = (X - x0) / (x1 - x0); h = hoog * np.sqrt(np.clip(4 * u * (1 - u), 0, 1)) * (.55 + .30 * np.sin(X * .21 + seed) + .20 * np.sin(X * .47 + seed * 2)); y = np.interp(X, *zip(*y)) if isinstance(y, (list, tuple)) else np.full(len(X), float(y))
    for x, h_, v in zip(X, h, y):
        t = int(round(v - max(h_, 0))); e = int(round(v)) + 2; b[t:e, x % W] = L
        if h_ > .8 and np.sin(x * .33 + seed) > -.5: b[t, x % W] = c


def stralen(s, bron, bundels, m, onder, wit, n=8, sterk=(.46, .05)):
    """lichtbundels die schuin door het water vallen: elke bundel heeft een eigen breedte, golvende randen en wordt naar onder smaller; onderweg splitst hij in flarden en losse lichtvlekken.
    bundels = (richting, halve breedte, tot welke lijn). De tinten komen uit het verloop met steeds minder wit erbij en grijpen met lange tongen in elkaar, zodat er geen trappen zijn"""
    x0, y0 = bron; h = np.degrees(np.arctan2(dx_(x0), yy - y0)); V = [s.verloop(t) for t in range(3)]; mid = [(i + .5) / n * onder for i in range(n)]; st = np.linspace(*sterk, n); mix = lambda t: [tuple(V[t][int(y)] * (1 - a) + np.array(wit[t]) * a) for y, a in zip(mid, st)]; k = s.k(mix(0), mix(1), mix(2))
    for i, (a, w, tot) in enumerate(bundels):
        f = yy / tot; u = (h - a - .35 * w * np.sin(yy * .13 + i * 2.1) - .12 * np.sin(yy * .37 + i)) / w; br = np.clip(1.02 - .80 * f ** 1.7, 0, 1) * (1 + .10 * np.sin(yy * .24 + i * 1.7)); q = np.abs(u) < br
        spleet = np.abs(u - .28 * np.sin(i * 2.4 + 1) - .10 * np.sin(yy * .3)) < np.clip((f - .42) * .55, 0, .30); q &= ~spleet & (yy < tot + 3 * np.sin(h * 2.3 + i))
        for j, d in enumerate((.94, 1.10)): q |= ((u - (.42 if (i + j) % 2 else -.30)) / .34) ** 2 + ((yy - tot * d) / 2.6) ** 2 < 1      # losse vlekken aan het eind
        z = np.clip((yy + 7 * np.sin(h * 1.9 + i * 1.3) + 3 * np.sin(h * 4.3 + i) + 5 * np.abs(u)) / onder * n, 0, n - 1).astype(int); q &= m; q = heel(q, 4); s.img[q] = (k + z)[q]
    return k


def buiskoraal(b, x, y, a, c, k_, sch, plek):
    """buisjeskoraal: een bosje rechte pijpen van ongelijke hoogte, elk met een lichte rand en een donkere opening"""
    q = (ell(x + a * .4, y + .6, a * .95, 1.8) < 1) & plek; b[q] = sch; V = ((-.24, 1.18), (.42, .98), (-.74, .74), (.10, .60), (.80, .50), (-.40, .40)); D = [([(x + u * a * .72, y), (x + u * a, y - h * a)], [a * .15, a * .18], int(i < 2)) for i, (u, h) in enumerate(V)]
    lg = groep_(b, D, c, k_)
    for u, h in V:
        X, Y = x + u * a, y - h * a; b[ell(X, Y, a * .21, a * .15) < 1] = c[0]; b[ell(X, Y, a * .12 + .3, .75) < 1] = c[3]
    return lg


def waaierkoraal(b, x, y, a, c, k_, sch, plek):
    """zeewaaier: een opstaand, gegolfd blad op een korte steel, met nerven die vanuit de steel vertakken; elke plooi heeft een lichte en een donkere kant"""
    q = (ell(x + a * .5, y + .6, a * .8, 1.6) < 1) & plek; b[q] = sch; X, Y = dx_(x), y - 1.5 - yy; h = np.arctan2(X, Y + .01); d = np.hypot(X, Y) / a; m = (np.abs(h) < 1.32) & (d < 1.12 + .07 * np.sin(h * 7 + 1) - .12 * h * h) & (Y > 0); pl = np.sin(h * 6.6 + .5); t = np.where(pl > .35, 0, np.where(pl > -.45, 1, 2)); t = np.where((np.abs(np.sin(h * 6.6 + 1.2 + .9 * np.sin(d * 6))) < .22) & (d > .24), np.minimum(t + 1, 3), t); t = np.where(d > 1.0 + .07 * np.sin(h * 7 + 1) - .12 * h * h, np.maximum(t - 1, 0), t); al = m | (np.abs(X) < 1.2) & (Y <= 1.5) & (Y > -2); t = np.where(m, t, 2)
    b[al] = np.array(c)[t][al]; o = BU(al); b[o] = k_; return al


def _onderwater():
    s = start('onderwater', [(0, (178, 240, 232), (238, 168, 184), (58, 104, 156)), (5, (152, 228, 228), (200, 140, 180), (49, 92, 147)), (12, (112, 210, 222), (142, 116, 176), (36, 74, 134)), (32, (64, 164, 206), (92, 94, 164), (22, 48, 104)), (41, (54, 146, 196), (80, 86, 156), (19, 41, 94)),
                             (47, (82, 172, 200), (108, 104, 164), (30, 57, 112)), (70, (120, 206, 208), (140, 130, 180), (46, 82, 134)), (111, (138, 218, 212), (162, 146, 188), (54, 94, 144))], [(76, 158, 182), (98, 92, 150), (28, 52, 104)])
    b = s.img; O = Oog(5., 30., 200.); B = Bouw(O)
    k_ = s.k([(26, 40, 86)], [(38, 28, 76)], [(8, 14, 46)])
    zr = s.k(*([(208, 246, 232), (136, 212, 212), (98, 180, 196), (72, 146, 184), (46, 96, 158), (30, 58, 116)], [(255, 216, 192), (172, 154, 192), (134, 122, 176), (102, 98, 160), (68, 66, 128), (42, 40, 92)], [(126, 172, 206), (66, 106, 156), (46, 80, 134), (32, 60, 112), (22, 44, 92), (14, 28, 70)]))
    za = [zr, zr + 1, zr + 2, zr + 3]; ro = [zr + 1, zr + 3, zr + 4, zr + 5]                    # zand en rots delen hun tinten: het zand kleurt de rots
    ho = kls(s, [(222, 160, 104), (176, 110, 78), (122, 74, 70), (76, 46, 64)], [(255, 178, 112), (214, 114, 84), (148, 68, 78), (90, 38, 68)], [(118, 112, 146), (84, 78, 120), (56, 52, 96), (32, 30, 68)])
    w_ = kls(s, [(170, 222, 104), (84, 174, 96), (38, 116, 104)], [(222, 200, 104), (118, 150, 106), (62, 98, 112)], [(84, 146, 142), (46, 102, 122), (26, 68, 102)]); wi = [w_, w_ + 1, w_ + 2, zr + 5]
    dk = s.k([(128, 50, 84)], [(120, 40, 80)], [(48, 32, 82)])
    ok = kls(s, [(255, 226, 138), (246, 172, 82), (208, 112, 72)], [(255, 220, 130), (250, 154, 78), (206, 92, 78)], [(170, 158, 158), (128, 108, 138), (88, 70, 116)]); rk = kls(s, [(255, 184, 190), (240, 108, 138), (190, 66, 114)], [(255, 180, 170), (240, 100, 120), (184, 54, 104)], [(158, 122, 172), (120, 76, 142), (82, 46, 112)]); pk = kls(s, [(226, 206, 255), (166, 138, 232), (110, 90, 186)], [(250, 200, 224), (190, 122, 188), (130, 76, 154)], [(146, 146, 208), (104, 100, 174), (68, 64, 134)])
    ko = [[ok, ok + 1, ok + 2, dk], [rk, rk + 1, rk + 2, dk], [pk, pk + 1, pk + 2, zr + 5]]
    ve = kls(s, [(134, 210, 222), (98, 184, 210), (70, 156, 196), (52, 128, 178)], [(164, 138, 184), (130, 112, 172), (100, 92, 160), (74, 72, 142)], [(62, 102, 158), (44, 78, 134), (30, 58, 112), (20, 42, 92)])
    # de tempel van de kaart ver weg in het blauw, dan de twee grote riffen en het wrak
    zonketempel(B, 180, 45.4, .62, ve)
    rif(B, 6, 55, [(0, 0, 46, 16, 15), (-10, 5, 27, 12, 31), (-16, 9, 15, 8, 42)], ROTS, za, 2, 1)
    rif(B, 236, 53, [(0, 0, 32, 15, 13), (6, 6, 22, 11, 29), (12, 10, 14, 8, 45)], ROTS, za, 3, 9)
    wrak(B, 104, 57, .36, (ho, k_))
    r = reken(O, B.D, 300.); gd = r['idn'] == -2; m = gd & (r['sch'] < .5) & (yy > 49); b[m] = za[3]
    st = stralen(s, (46, -70), ((-3, 1.5, 30), (4.5, 3.4, 43), (13.5, 2.0, 36), (22, 4.2, 47), (31, 1.7, 33), (37, 2.8, 41)), (b == L) & (yy < 48), 48, ((236, 255, 246), (255, 214, 214), (150, 200, 232)), 5)
    zet2(b, r, B.D, k_, 9, rots=ro)
    zandvoet(b, 66, 136, [(66, 57), (92, 57.5), (136, 59)], za[0], 2, 3.4); zandvoet(b, -6, 58, 57.4, za[0], 5, 3.2); zandvoet(b, 201, 250, 55.4, za[0], 1, 3.2)
    s.kl = dict(k_=k_, ro=ro, za=za, ho=ho, wi=wi, ko=ko, ve=ve, st=st)
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, za[:3], ro, za[2], sd, 9, .04, (za[:3], 3), (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113)); richels(b, al & ~m, (ro[2], ro[3]), sd)
        zandribbels(b, ((144, 64, 14), (190, 70, 16), (166, 73, 11), (204, 61, 12)) if p_ is FOE else ((34, 109, 14), (74, 107, 16)), za[0], za[2], m)
    # keien, koraal, schelpen en parels op de bodem
    vr = np.isin(b, (L, za[3])) & (yy > 47)
    K = [(66, 63, 7, 8), (77, 65, 4, 4.5), (94, 80, 6, 6.5), (219, 97, 9, 10), (206, 103, 5, 5)]; B2 = Bouw(O); keien(B2, [(x, y, w, h, .3 * (-1) ** i, i + 3) for i, (x, y, w, h) in enumerate(K)], Mat(ROTS, 5, [.84, .62, .42, .26])); r2 = reken(O, B2.D, 200.); m = (r2['idn'] == -2) & (r2['sch'] < .5) & vr; b[m] = za[3]; zet2(b, r2, B2.D, k_, rots=[za[0], *ro]); barsten(b, r2, K, k_, [za[0], *ro])
    for x, y, a, c, so in ((36, 60, 9, 1, 3), (50, 57, 6, 0, 1), (22, 38.5, 7, 0, 0), (40, 72, 8, 2, 0), (115, 99, 10, 0, 3), (128, 103, 9, 1, 1), (238, 97, 9, 2, 3), (212, 40.5, 6, 0, 1)):
        koraal(b, x, y, a, ko[c], k_, za[3], ALLES, so)
    waaierkoraal(b, 156, 103, 12, ko[2], k_, za[3], ALLES); buiskoraal(b, 183, 106, 11, ko[0], k_, za[3], ALLES)
    for x, y, v, kl_ in ((60, 82, 0, ok), (55, 86, 1, 0), (94, 92, 0, rk), (92, 65, 0, rk), (86, 68, 1, 0), (198, 98, 1, 0), (199, 91, 0, ok)): schelp(b, x, y, (kl_, kl_ + 1, kl_ + 2, dk) if kl_ else (za[0], za[0], rk, rk + 1), k_, za[3], v)
    zandribbels(b, ((62, 74, 14), (70, 86, 16), (104, 66, 12), (40, 92, 15), (170, 95, 14), (150, 110, 16), (214, 88, 10), (160, 106, 13)), za[0], za[2], (b == L) & (yy > 60))
    return s


def films(s, F, stroken, hoogtes):
    """maakt van losse beelden films: per strook (x0, x1, tempo) het kleinste vak van hele tegels waarin iets verandert; waarschuwt als een beweging buiten de stroken valt"""
    s.img = F[0]; weg = np.any([f != F[0] for f in F], 0); al = np.zeros((H, W), bool)
    for (x0, x1, tempo), (h0, h1) in zip(stroken, hoogtes):
        y = np.nonzero(weg[h0:h1, x0:x1].any(1))[0] + h0; y0, y1 = y.min() // 8 * 8, y.max() // 8 * 8 + 8; al[y0:y1, x0:x1] = True; s.film((x0, int(y0), x1 - x0, int(y1 - y0)), F, tempo)
    if (weg & ~al).any(): print('beweging buiten een film:', sorted({(int(x) // 8 * 8, int(y) // 8 * 8) for y, x in zip(*np.nonzero(weg & ~al))}))


def onderwater():
    s = _onderwater(); b = s.img; z, st = s.kl['za'], s.kl['st']; N = 6; leeg = b.copy(); k_ = s.kl['k_']; vrij = lambda m: m
    WIER = (((13, 98, 40, 2, 1.2), (20, 102, 34, 5, 1.2), (29, 96, 24, 9, 1.0)), ((137, 53, 33, 4, .9), (143.5, 52, 22, 7, .8)), ((224, 25, 22, 3, .85), (232, 38, 30, 8, .95), (237, 39, 22, 6, .85)))
    def maak(f):
        i = leeg.copy(); zw = 2 * np.pi * f / N
        for g_ in WIER:
            for x, y, h, sd, mt in g_:
                q = (ell(x + 3, y, 7 * mt, 1.6) < 1) & np.isin(i, (L, *z)); i[q] = z[3]; groep_(i, wierplant(x, y, h, zw, sd, mt), s.kl['wi'], z[3] + 2, None, (.80, .22, -.52))
        bellen(i, ((124, 34, 1, 13, 1), (206, 30, 1, 14, 4)), f, N, (st, st + 1, st + 3), leeg == i); bellen(i, ((104, 100, 62, 13, 2),), f, N, (z[0], z[0], z[1]), i == L); return i
    films(s, [maak(f) for f in range(N)], ((0, 40, 14), (128, 152, 14), (216, 248, 14), (112, 128, 9), (200, 216, 9), (96, 112, 9)), [(0, 112)] * 2 + [(0, 48)] * 2 + [(0, 40), (56, 112)])
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 2. Aguarriba: de stad op terrassen aan weerszijden van drie watervallen
def kroon(b, x, y, a, e, c, seed, n=4):
    """rustige kroon: enkele grote, ronde bladtrossen over elkaar, elk met een lichte kop linksboven, een effen buik en een schaduwrand; de onderste vallen in het donker. Restjes van een
    paar pixels gaan op in hun buur. c = vijf tinten"""
    r = np.random.default_rng(seed); T = np.full((H, W), -1); T[ell(x, y, a * .84, e * .82) < 1] = 3; j = lambda v: r.uniform(-v, v)
    bol = [(.52 + j(.06), -.10 + j(.08), .50, 1), (-.58 + j(.06), .02 + j(.08), .48, 1), (.02 + j(.10), -.40 + j(.06), .60, 0), (.34 + j(.08), .40 + j(.06), .50, 1), (-.26 + j(.08), .36 + j(.06), .56, 0)][:max(n, 3) + 1]
    for k, (u, v, q, dof) in enumerate(bol):
        q *= a; u, v = u * a, v * e; dx, dy = dx_(x + u) / q, (yy - y - v) / (q * .84); h = np.arctan2(dy, dx); g = 1 + .05 * np.sin(h * 5 + k * 2.1 + seed); d = np.hypot(dx, dy) / g; m = d < 1; z = (d < 1 + 1.1 / q) & ~m & (dy < .1) & (T >= 0) & (dof == 1); T[z] = np.minimum(T[z] + 1, 3)
        l_ = -dx * .50 - dy * .70 + .55 * np.sqrt(np.clip(1 - d * d, 0, 1)); T[m] = np.maximum((l_ < .80).astype(int) + (l_ < -.02) + (l_ < -.62), dof)[m]
    m = T >= 0; T = schoon(T, m, 8, 3); b[m] = np.array(c)[np.clip(T, 0, 4)][m]


def bolstruik(b, x, y, a, c, sch):
    """bolle struik van vier koepels: lichte kop, effen flank, donkere voet en slagschaduw op het gras. c = vier tinten; (x, y) = voet"""
    q = (ell(x + a * .5, y + .3, a * 1.2, 1.7) < 1) & np.isin(b, c); b[q] = sch; T = np.full((H, W), -1)
    for u, w, p, e in ((.05, .92, .60, .56), (-.52, .48, .54, .52), (.56, .46, .52, .50), (.04, .34, .50, .42)):
        dx, dy = dx_(x + u * a) / (p * a), (yy - y + w * a) / (e * a); d = np.hypot(dx, dy); m = (d < 1) & (yy <= y); z = (d < 1 + 1.1 / (p * a)) & ~m & (T >= 0) & (dy < .3); T[z] = np.minimum(T[z] + 2, 3); l_ = -dx * .5 - dy * .7 + .55 * np.sqrt(np.clip(1 - d * d, 0, 1)); T[m] = ((l_ < .72).astype(int) + (l_ < .06) + (l_ < -.42))[m]
    m = T >= 0; T = schoon(T, m, 3, 2); T[m & ~neer_op(m)] = 3; b[m] = np.array(c)[T][m]


def terras(B, V, h0, h, ro, gr, groep, seed, q=.30, breed=34., diep=3.6):
    """een laag van de stad: een doorlopende rotswand met brede neuzen en smalle inhammen ertussen. Elke neus heeft links een schuine lichte kant, een groot rustig voorvlak en rechts een
    schaduwkant; gras hangt in kwasten over de rand. V = plattegrond (x, z) in eenheden, h0 en h = onder- en bovenkant"""
    r = np.random.default_rng(seed); P = [(x / q, z / q) for x, z in V]; m_ = np.mean(P, 0); R = max(np.hypot(x - m_[0], z - m_[1]) for x, z in P) + h / q; h0, h = h0 / q, h / q
    br = np.cumsum(r.uniform(.55, 1.6, 80)) * breed; br -= br[40]; in_ = r.uniform(3.5, 7., 81); uit = r.uniform(0, 1.8, 81); bk = r.random(81); sg = np.where(r.random(81) < .5, -1, 1)
    def neus(p):
        """welke neus, afstand tot zijn linkerkant en (na aftrek van de inham) zijn rechterkant; de randen lopen schuin en zijn wat gebroken"""
        y = p[1] - h0; u = p[0] + .25 * p[2]; w_ = u + 1.1 * np.sin(y * .23 + seed) + .7 * np.sin(y * .61 + seed * 2); i = np.clip(np.searchsorted(br, w_), 1, 79); a = w_ - br[i - 1] - .22 * y; return u, i, a, br[i] - in_[i] - w_ - .10 * y * sg[i], br[i] - br[i - 1] - in_[i]
    def f(p):
        u, i, a, c_, b_ = neus(p); y = (p[1] - h0) / (h - h0); vorm = np.clip(np.minimum(a / 3.5, c_ / 2.) + .5, 0, 1); e = veel(p[0], p[2], P) + diep * (1 - vorm) - uit[i] * vorm + 1.6 * y; v = p[1] - h; r_ = 1.4
        return (np.hypot(np.maximum(e + r_, 0), np.maximum(v + r_, 0)) + np.minimum(np.maximum(e + r_, v + r_), 0) - r_) * np.where(v > e + 2, 1.05, .40)
    def tex(p, n, li, v):
        u, i, a, c_, b_ = neus(p); px = (p[2] * q) / B.O.f / q; y = (p[1] - h0) / (h - h0); op_ = (n[1] > .6) & (p[1] > h - 2.4); hang = (p[1] > h - (1.2 + 3.2 * np.abs(np.sin(u * .30 + seed)) * (.4 + .6 * np.abs(np.sin(u * .11 + 1)))) * px) & ~op_
        t = np.where(a < 0, 2, np.where(a < (3.2 + 1.5 * bk[i]) * px, 0, np.where(c_ < 0, 3, np.where(c_ < (3.6 + 2.5 * bk[i]) * px, 2, 1)))); vl = (t == 1)
        dy = (y - .30 - .34 * bk[i] - .05 * np.sin(u * .22)) * (h - h0) / px; ln = vl & (bk[i] > .35) & (np.abs(u - br[i - 1] - b_ * (.30 + .4 * bk[i])) < b_ * .30); t = np.where(ln & (np.abs(dy) < .55), 2, np.where(ln & (dy >= .55) & (dy < 1.6), 0, t))     # een richel over een deel van het voorvlak
        s_ = u - br[i - 1] - b_ * (.70 - .35 * bk[i]) - 1.2 * np.sin(p[1] * .5 + i); t = np.where((t == 1) & (bk[i] < .6) & (np.abs(s_) < .55 * px) & (y > .25) & (y < .80), 3, t); t = np.where((y < .16) & (t < 3), t + 1, t)
        return li, np.where(op_, np.where(li > .5, gr + 1, gr + 2), np.where(hang, np.where((t < 2) & (p[1] > h - 1.3 * px), gr, gr + 1), ro + np.minimum(t, 3)))
    B.D.append(Ding(lambda p: f(p / q) * q, (m_[0] * q, h * q / 2, m_[1] * q), R * q, Mat(ro, 4, tex=lambda p, n, li: tex(p / q, n, li, None)), groep=groep))


def plekop(O, sx, sy, h):
    """punt op een terras van hoogte h dat op het scherm op (sx, sy) ligt, met de maat van een pixel daar"""
    z = O.f * (O.eh - h) / (sy - O.yh); return np.array([(sx - O.cx) * z / O.f, h, z]), z / O.f


def stadshuis(B, c, q, w, a, pan, c_, gid):
    """huis van de kaart in driekwart: natuurstenen plint, bepleisterde muur met deur en diepe ramen, een zadeldak met rijen pannen en een overstek dat schaduw geeft. c_ = (muur (4), rots, raam (2), deur (2), omtrek)"""
    wi, ro, ra, de, k_ = c_; h = w * 1.22; d = w * .74; dh = w * .74; ov = w * .17; G = B.tex; grof = w < 11
    ramen = [(-.55 * w, 0), (.55 * w, 0)]; g_ = max(w * .135, 1.5)
    def muur(p):
        x, y, z = p; m = gevelmuur(p, w, h, d, dh); gt = np.min([doos3(p, (U, h * .54, -d), (g_, g_, 1.5), .1) for U, _ in ramen] + [doos3(p, (w, h * .54, 0), (1.5, g_, g_), .1), doos3(p, (-w, h * .54, 0), (1.5, g_, g_), .1), doos3(p, (0, h * .34, -d), (w * .17, h * .36, 1.4), .1)], 0); return np.maximum(m, -gt) * .9
    def mt(p, n, li, v):
        x, y, z = p; voor = n[2] < -.7; zij = np.abs(n[0]) > .7; u = np.where(voor, x, z); plint = (y < h * .24 + (0 if grof else .9 * np.sin(np.floor(u / 4.) * 2.4))) & ((np.abs(z) > d - .7) | (np.abs(x) > w - .7)); li = li + .10
        t = (li < .60).astype(int) + (li < .40); v = np.where(plint, wi + 1 + (zij & (a > 0) | voor & (a < 0)) + (a > 0), v); diepv = voor & (z > -d + .9); diepz = zij & (np.abs(x) < w - .9) & (np.abs(x) > w - 2.4) & (np.abs(z) < g_ + .3); wang = zij & (np.abs(x) < w - .9) & ~diepz | (np.abs(n[1]) > .7) & (y < h * .85) & (y > 1)
        ru = u - np.where(voor, np.sign(u) * .55 * w, 0); r1 = np.where((y - h * .54 > g_ - 1.15) | (ru < -g_ + 1.15) & ~voor, wi + 3, ra); v = np.where(voor & ~plint & (v == -1), wi + (a < 0) + (y > h - 2.4), np.where(zij & ~plint & (v == -1), wi + 2 * (a > 0) + ((np.abs(z) - d) * dh + (y - h) * d > -2.6 * np.hypot(dh, d)), v)); v = np.where(diepv & (np.abs(x) > w * .3), r1, v); v = np.where(diepz, r1, v); v = np.where(wang, wi + 3, v); v = np.where(diepv & (np.abs(x) < w * .2), np.where(x > w * .07, de + 1, de), v)
        for U, _ in ramen: e = np.maximum(np.abs(x - U) - g_, np.abs(y - h * .54) - g_); v = np.where(voor & (z < -d + .9) & (e < 1.25) & ~plint, np.where(y < h * .54 - g_, wi, wi + 3 if grof else wi + 2), v)
        e = np.maximum(np.abs(z) - g_, np.abs(y - h * .54) - g_); v = np.where(zij & (np.abs(x) > w - .9) & (e < 1.25) & ~plint, np.where(y < h * .54 - g_, wi + 1, wi + 3), v); e = np.maximum(np.abs(x) - w * .17, y - h * .70); v = np.where(voor & (z < -d + .9) & (e < 1.25), np.where(x < 0, wi, wi + 2), v)
        uit_ = {2: 0, 4: 1}.get(gid, 9)                                                            # welk raam donker blijft (de bewoners zijn weg)
        for j, (U, _) in enumerate(ramen): e = np.maximum(np.abs(x - U) - g_, np.abs(y - h * .54) - g_); v = np.where((z < -d + 1.8) & (e < .15), np.where((j == uit_) | (not grof) & (y > h * .54 + g_ - 1.1), wi + 3, ra), v)
        e = np.maximum(np.abs(z) - g_, np.abs(y - h * .54) - g_); v = np.where((np.abs(x) > w - 1.8) & (np.abs(x) < w - .2) & (e < .15), np.where((not grof) & (y > h * .54 + g_ - 1.1), wi + 3, ra), v); return li, v
    B.erbij(c, q, a, muur, w * 3, Mat(wi, 4, [.62, .44, .28], tex=G(c, q, a, mt)), 100 + gid, hoog=h / 2)
    B.erbij(c, q, a, lambda p: zadel(p, w, h, d, dh, ov, max(w * .16, 2.)) * .9, w * 3, Mat(pan, 4, tex=G(c, q, a, lambda p, n, li, v: pannen(p, n, li, v, pan, d, ov, h, dh, w, max(w * .26, 3.2), max(w * .34, 3.6), rand=wi + 1, seed=gid + 1))), 200 + gid, hoog=h + dh / 2)
    B.erbij(c, q, a, lambda p: doos3(p, (0, .6, -d - 1.8), (w * .30, 1., 2.), .3), w * 2, Mat(wi, 4, tex=lambda p, n, li: (li, np.where(n[1] > .6, wi, wi + 2))), 300 + gid, rand=False)


def brug(B, c, q, L_, a, c_, gid, br=12., rh=4.6):
    """houten brug van de kaart: een licht gebogen dek van losse planken op dwarsbalken, aan beide kanten een leuning met stijlen en zware palen op de hoeken"""
    ho, k_ = c_; h_ = np.array(ho); bo = lambda x, z: 2.6 * (1 - (x / L_) ** 2) + .30 * (z + br)                               # naar de kijker toe gekanteld, zodat het loopvlak te zien is
    def dek(p): return doos3((p[0], p[1] - bo(p[0], p[2]), p[2]), (0, 0, 0), (L_, 1.5, br), .2) * .8
    def dt(p, n, li, v): u = (p[0] / 3.3) % 1; return li, h_[np.where(n[1] > .4, np.where(u < .28, 2, np.where(np.sin(np.floor(p[0] / 3.3) * 2.3) > -.2, 0, 1)), np.where(p[1] - bo(p[0], p[2]) > .2, 1, 2))]
    B.erbij(c, q, a, dek, L_ + 6, Mat(0, 3, tex=B.tex(c, q, a, dt)), 700 + gid)
    def leun(z0):
        def f(p):
            x, y, z = p[0], p[1] - bo(p[0], z0), p[2] - z0; reg = np.maximum(np.maximum(np.abs(y - rh) - .9, np.abs(z) - .8), np.abs(x) - L_); s_ = np.maximum(np.maximum(np.abs((x + 5) % 11 - 5) - .8, np.abs(z) - .6), np.maximum(np.abs(y - rh / 2) - rh / 2, np.abs(x) - L_)); pa = np.maximum(np.hypot(np.abs(x) - L_, z) - 1.7, np.abs(y - 3) - 6.6); return np.min([reg, s_, pa], 0) * .8
        return f
    for i, z0 in enumerate((br - .6, -br + .6)): B.erbij(c, q, a, leun(z0), L_ + 10, Mat(0, 3, tex=lambda p, n, li: (li, h_[(li < .60).astype(int) + (li < .34)])), 710 + gid * 3 + i, rand=i == 1)


def waterval(b, x0, x1, y0, y1, u0, u1, wa, fase, seed, plek):
    """waterval als een gebogen gordijn van strengen: elke streng is een plooi met een lichte linkerkant en een donkere rechterkant, waarin witte slierten naar beneden trekken; bovenaan een
    gladde rand waar het water over de drempel rolt, onderaan bruisend schuim. x0, x1 = bovenkant; u0, u1 = onderkant; wa = (wit, licht, midden, diep); fase in pixels (rondgang 12)"""
    r = np.random.default_rng(seed); w = np.cumsum(r.uniform(.7, 1.5, 60)) * 3.9; off = r.uniform(0, 12, 61); lang = r.uniform(3.5, 7.5, 61); toon = r.random(61)
    for y in range(int(y0), int(y1) + 1):
        f = (y - y0) / (y1 - y0); a, e = x0 + (u0 - x0) * f ** .7 + .7 * np.sin(y * .9 + seed), x1 + (u1 - x1) * f ** .7 + .7 * np.sin(y * .8 + seed * 2)
        for x in range(int(round(a)), int(round(e)) + 1):
            if not (0 <= y < H and plek[y, x % W]): continue
            U = (x - a) / max(e - a, 1) * (x1 - x0) + .9 * np.sin(y * .24 + x * .13 + seed) * min(1, (y - y0) / 4); i = int(np.searchsorted(w, U)); v0 = w[i - 1] if i else 0; g_ = (U - v0) / (w[i] - v0); t = 1 if g_ < .42 else 2; t = 3 if g_ > .78 and np.sin(y * .42 + off[i] * 2) > -.45 else t
            s_ = (y - fase - off[i]) % 12
            if s_ < lang[i] and .10 < g_ < .72: t -= 1
            if y <= y0 + 1: t = min(t, 1) if y == y0 else t
            if x >= e - 1 or x <= a: t = max(t, 2)
            b[y, x % W] = wa[max(t, 0)]


def schuimrand(b, x0, x1, y, wa, stand, seed, plek, maat=3.4):
    """bruisend schuim onder een waterval: ronde koppen van ongelijke maat die om de beurt opbollen, wit met een blauwe onderkant, en een uitlopende rand op het water"""
    r = np.random.default_rng(seed); X = x0
    q = (ell((x0 + x1) / 2, y + 1.6, (x1 - x0) / 2 + 4 + np.sin(stand), 2.6) < 1) & plek; b[q] = wa[1]; B_ = []
    while X < x1 + 1: m = maat * r.uniform(.62, 1.25); B_.append((X, y - r.uniform(-.6, 1.), m, r.uniform(0, 6.28))); X += m * 1.15
    for X, Y, m, f in sorted(B_, key=lambda k: k[1]):
        m_ = m * (1 + .20 * np.sin(stand + f)); dx, dy = dx_(X) / m_, (yy - Y + .8 * np.sin(stand + f)) / (m_ * .74); d = np.hypot(dx, dy); q = (d < 1) & plek; l_ = -dx * .4 - dy * .8; b[q] = np.where(l_ > .05, wa[0], wa[1])[q]; k = q & ~neer_op(q); b[k] = wa[2]


def neer_op(m): return np.pad(m, ((0, 1), (0, 0)))[1:]


def bootje(B, c, q, a, c_, gid):
    """het motorbootje van de kaart, op eigen maat getekend: een bolle witte romp met een rode band en een houten bodem, een kajuit met ruiten rondom en een rood dak. De boeg wijst naar -x"""
    wi, ro, ra, k_ = c_; Lx, bm = 17., 6.6; rnd = lambda x: 6. + 3.2 * np.clip(-x / Lx, 0, 1.2) ** 2
    def half(x, y): u = x / Lx; v = np.clip((y + 2) / (rnd(x) + 2), 0, 1); lu = np.where(u < 0, -u / (.76 + .26 * v), u / (.90 + .10 * v)); return bm * np.sqrt(np.clip(1 - np.clip(lu, 0, 1) ** np.where(u < 0, 2., 4.), 0, 1)) * (.66 + .34 * v) - 20 * np.clip(lu - 1, 0, 1)
    def romp(p): x, y, z = p; h_ = half(x, y); bu = np.maximum(np.abs(z) - h_, y - rnd(x)); bi = np.maximum(np.maximum(np.abs(z) - h_ + 1.3, rnd(x) - 2.2 - y), np.abs(x) - Lx + 3); return np.maximum(np.maximum(bu, -bi), -y - 3) * .55
    def rt(p, n, li, v): x, y, z = p; o = rnd(x) - y; d = (li < .56).astype(int); bk = (n[1] > .7) & (o > 1); return li, np.where(bk, wi + 2, np.where(o < 1.1, wi, np.where(o < 2.9, ro + 1 + d, np.where(o < 5.4, wi + d + (li < .36), ro + 3))))
    B.erbij(c, q, a, romp, 24, Mat(wi, 4, tex=B.tex(c, q, a, rt)), gid, hoog=3)
    def ht(p, n, li, v): voor = np.abs(n[2]) > .7; u = np.where(voor, p[0] - 3, p[2]); y = p[1] - 5; return li, np.where((y > 2.6) & (y < 5.4) & (np.abs(u) < np.where(voor, 5.2, 3.)) & (np.abs(u) > .5), np.where(u + y > 4.4, wi + 3, ra), wi + (~voor & (n[0] > 0)) + (li < .5))
    B.erbij(c, q, a, lambda p: doos3(p, (3, 8, 0), (6.2, 3.6, 4.), .4), 16, Mat(wi, 4, tex=B.tex(c, q, a, ht)), gid + 1, hoog=8); B.erbij(c, q, a, lambda p: doos3(p, (3, 12.4, 0), (7.6, 1.2, 5.2), .6), 16, Mat(ro, 4, [.9, .56, .34]), gid + 2, hoog=12)


def golfparen(s, m, gl, plekken):
    """golfjes op rustig water: telkens twee boogjes boven elkaar die om de beurt oplichten (kring van twee), zodat elke golf twee pixels op en neer gaat"""
    vrij = np.repeat(np.repeat(np.array([[m[j:j + 8, i:i + 8].all() for i in range(0, W, 8)] for j in range(0, H, 8)]), 8, 0), 8, 1); m = m & vrij          # alleen in tegels met niets dan water
    for k, (x, y, w) in enumerate(plekken):
        for a, d, v in ((0, 0, w), (w + 2, 3, w * .7), (-w - 1, 5, w * .55)):
            v = int(round(v))
            P = [(y + d + (abs(i) > v * .55), int(x + a + i) % W) for i in range(-v, v + 1)]
            if all(Y + 2 < H and m[Y, X] and m[Y + 2, X] for Y, X in P):                       # een golf staat er heel of niet
                for Y, X in P: s.img[Y, X] = gl + (k + d) % 2; s.img[Y + 2, X] = gl + 1 - (k + d) % 2


def _watervalstad():
    s = start('watervalstad', [(0, (126, 204, 240), (255, 186, 120), (16, 24, 70)), (12, (206, 240, 246), (255, 220, 160), (44, 62, 124)), (30, (206, 240, 246), (255, 220, 160), (44, 62, 124)), (44, (82, 196, 226), (232, 146, 138), (34, 66, 136)), (62, (74, 192, 224), (214, 128, 140), (30, 60, 130)), (111, (52, 164, 210), (150, 92, 140), (20, 42, 104))], [(44, 146, 192), (140, 82, 132), (18, 36, 92)])
    b = s.img; O = Oog(20., -7., 270.); B = Bouw(O)
    k_ = s.k([(48, 34, 56)], [(62, 26, 58)], [(12, 14, 42)])
    wa = s.k([(255, 255, 255), (176, 234, 246), (104, 206, 234), (50, 156, 208)], [(255, 246, 220), (255, 206, 168), (240, 160, 146), (182, 104, 140)], [(196, 220, 248), (116, 160, 212), (68, 108, 176), (36, 66, 134)])
    gr = kls(s, [(190, 226, 96), (118, 190, 84), (56, 138, 80), (26, 84, 74)], [(236, 208, 102), (164, 162, 82), (102, 114, 82), (54, 62, 78)], [(92, 150, 146), (54, 106, 124), (32, 72, 100), (18, 42, 72)])
    ro = kls(s, [(255, 180, 128), (232, 126, 90), (184, 82, 74), (118, 50, 64)], [(255, 178, 114), (238, 112, 80), (176, 64, 76), (106, 36, 66)], [(146, 116, 160), (106, 78, 134), (70, 50, 104), (40, 28, 72)])
    wi = kls(s, [(255, 246, 220), (242, 222, 190), (206, 178, 170), (148, 122, 142)], [(255, 226, 178), (250, 186, 146), (208, 130, 136), (140, 78, 112)], [(162, 168, 204), (122, 130, 178), (84, 90, 142), (52, 54, 102)])
    bl = kls(s, [(116, 190, 246), (62, 136, 220), (42, 88, 172)], [(188, 158, 208), (124, 104, 180), (82, 64, 142)], [(92, 126, 202), (58, 86, 168), (36, 54, 124)])
    ho = kls(s, [(204, 140, 86), (154, 92, 64)], [(250, 162, 98), (190, 98, 74)], [(112, 102, 142), (76, 68, 114)])
    ra = s.k([(112, 206, 240)], [(255, 236, 150)], [(255, 232, 142)])
    s.kl = dict(k_=k_, wa=wa, gr=gr, ro=ro, wi=wi, bl=bl, ho=ho, ra=ra)
    h0, h1, h2, h3 = .9, 4.6, 9., 12.8; z1, z2, z3 = 75., 95., 106.; X = lambda sx, z: (sx - O.cx) * z / O.f
    R1, R2, R3 = (65, 108), (104, 134), (123, 142)                                              # de rivier: linker- en rechterkant van elke waterval op het scherm
    terras(B, [(-70, 68), (-36, 69), (-24, 71), (-17, 74), (X(R1[0], z1), z1 + .6), (X(R1[1], z1), z1 + .6), (4, 75.5), (16, 77.5), (26, 79), (34, 77), (70, 74), (70, 150), (-70, 150)], 0, h1, ro, gr, 1, 3)
    terras(B, [(-70, 80), (-34, 84), (-22, 90), (-12, 92.5), (X(R2[0], z2), z2 + .6), (X(R2[1], z2), z2 + .6), (12, 92), (24, 91), (32, 84), (70, 82), (70, 150), (-70, 150)], h1, h2, ro, gr, 2, 8)
    terras(B, [(-70, 90), (-38, 95), (-26, 102), (-8, 104.5), (X(R3[0], z3), z3 + .6), (X(R3[1], z3), z3 + .6), (14, 104), (30, 101), (40, 95), (70, 92), (70, 160), (-70, 160)], h2, h3, ro, gr, 3, 5)
    terras(B, [(-60, 50), (-26, 50), (-22.5, 54), (-20.5, 60), (-19, 68), (-24, 80), (-60, 80)], 0, h0, ro, gr, 4, 2, diep=1.2)
    M = (wi, ro, ra, ro + 1, k_)
    for sx, sy, h, w, a, pan, g_ in ((23, 75, h0, 16, .5, ro, 0), (223, 44.4, h1, 14, -.5, bl, 1), (40, 45, h1, 11, .5, ro, 2), (80, 25.4, h2, 10, .5, ro, 3), (172, 25.4, h2, 10, -.45, ro, 4)):
        c, q = plekop(O, sx, sy, h); stadshuis(B, c, q, w, a, pan, M, g_)
    c, q = plekop(O, 96, 45.5, h1 + .35); brug(B, c, q, 33, .08, ((ho, ho + 1, ro + 3), k_), 0)
    for i, (sx, sy, h) in enumerate(((147, 45, h1),)):                           # lantaarns van de kaart
        c, q = plekop(O, sx, sy, h); B.erbij(c, q, 0., lambda p: np.min([draai3(p, (0, 0, 0), [(1.5, 0), (1.5, 1.4), (.65, 2), (.65, 12.5)]), draai3(p, (0, 12, 0), [(1., 0), (2.1, 1.2), (2.1, 4.4), (2.9, 4.6), (.8, 6.4)])], 0) * .8, 20, Mat(wi, 4, tex=B.tex(c, q, 0., lambda p, n, li, v: (li, np.where((p[1] > 13.2) & (p[1] < 16.4), ra, np.where(p[1] > 16, wi + 1, np.where(p[0] < 0, wi + 1, wi + 3)))))), 800 + i, hoog=8)
    c, q = plekop(O, 104, 96, 0); bootje(B, c, q, .32, (wi, ro, ra, k_), 850)
    r = reken(O, B.D, 300.); s.r = r; zet(b, r, B.D, k_, 5); idn, P, Nn = r['idn'], r['p'], r['n']; gid = np.array([d.groep for d in B.D] + [-1, -1])[idn]; plat = Nn[1] > .6
    b[(b == k_) & (idn == -2)] = ro + 3; b[(idn == -2) & (yy < 70) & (r['sch'] < .5) & (b == L)] = wa + 3
    # de rivier op de terrassen, met een donkere oever aan de bovenkant en golflijntjes
    lip = lambda R, z, h: (O.scherm(0, h, z)[1], O.scherm(0, h, z)[1])
    y1b, y1o = O.scherm(0, h1, z1)[1], O.scherm(0, 0, z1)[1]; y2b, y2o = O.scherm(0, h2, z2)[1], O.scherm(0, h1, z2)[1]; y3b, y3o = O.scherm(0, h3, z3)[1], O.scherm(0, h2, z3)[1]
    v3 = vlak(boog([(R3[0], y3b + 1), (126, y3b - 3), (131, y3b - 6)], 6) + boog([(140, y3b - 6), (140, y3b - 3), (R3[1], y3b + 1)], 6)); v2 = vlak(boog([(R2[0], y2b + 1), (108, y2b - 2), (118, y2b - 5)], 6) + boog([(146, y2b - 5), (142, y2b - 2), (R2[1], y2b + 1)], 6)); v1 = vlak(boog([(R1[0], y1b + 1), (68, y1b - 3), (78, y1b - 7), (98, y1b - 12.5)], 6) + boog([(140, y1b - 12.5), (138, y1b - 7), (124, y1b - 3), (R1[1], y1b + 1)], 6))
    for v, g_ in ((v3, 3), (v2, 2), (v1, 1)):
        m = v & (gid == g_) & (plat | (yy < {3: y3b, 2: y2b, 1: y1b}[g_] + 1)); b[m] = wa + 2; q = m & ~neer(m); b[q] = wa + 3; q = m & neer(q); b[q] = wa + 3; o = BU(m) & (gid == g_) & plat; b[o] = gr
    # paden van platgetreden aarde tussen de huizen en de brug
    for g_, pts in ((1, [(149, 42.6), (170, 41.6), (194, 42.4), (214, 45)]), (4, [(20, 80), (24, 77), (34, 74)])):
        pd = np.any([ell(x, y, 5, 1.7) < 1 for x, y in boog(pts, 12)], 0) & (gid == g_) & plat; b[pd] = wi + 1; o = pd & ~neer_op(pd); b[o] = wi + 2; o = BU(pd) & (gid == g_) & plat & neer_op(pd); b[o] = gr + 2
    # het bos bovenop, met een open plek waar de rivier vandaan komt; bomen en struiken op de terrassen
    voor = gid >= 100; oud = b.copy(); LF = [gr, gr + 1, gr + 2, gr + 3, gr + 3]; ST = [ro + 2, ro + 2, ro + 3, ro + 3]; rug = O.scherm(0, h3, 145)[1]
    b[(yy > 3 + 2 * np.sin(xx * .19)) & (yy < 13) & np.isin(b, (L, k_)) & (gid < 0) & ((xx < 121) | (xx > 145))] = gr + 3
    for i, x in enumerate(range(3, 256, 11)):
        if not 116 < x < 150: kroon(b, x, 5 + 1.6 * np.sin(i * 1.9), 7.5, 6., [gr + 2, gr + 2, gr + 3, gr + 3, gr + 3], i, 3)
    def boom(x, v, h, w_, sd, n=4): buis2(b, [(x + .4, v + 1), (x, v - h * .4), (x - .4, v - h * .7)], [w_ * .22, w_ * .15, w_ * .13], ST, (.62, .10, -.30)); kroon(b, x, v - h, w_, w_ * .82, LF, sd, n)
    for x, v, h, w_, sd in ((6, 13, 9, 9, 1), (24, 12, 9, 9.5, 2), (42, 12, 9, 8.5, 3), (59, 11, 8, 9, 4), (102, 11, 8, 8.5, 6), (114, 11, 6, 6.5, 7), (150, 11, 6, 6.5, 8), (163, 11, 8, 9, 9), (196, 12, 9, 9.5, 10), (213, 12, 9, 8.5, 11), (231, 12, 9, 9.5, 12), (249, 13, 9, 8.5, 13)): boom(x, v, h, w_, sd)
    b[voor] = oud[voor]
    for x, v, h, w_, sd in ((152, 28, 12, 8, 21), (203, 29, 12, 8.5, 22), (14, 34, 13, 9, 23)): boom(x, v, h, w_, sd)
    for x, v, h, w_, sd in ((160, 44, 11, 9, 24), (186, 44.6, 11, 9.5, 25)): boom(x, v, h, w_, sd)
    G4 = [gr, gr + 1, gr + 2, gr + 3]
    for x, y, a in ((138, 49, 4.6), (205, 48, 5), (173, 46.4, 4.4), (47, 71, 5.6), (4, 83, 6.4), (99, 25, 4)): bolstruik(b, x, y, a, G4, gr + 2)
    # het meer: twee eilanden met een grasdek en een rand van rode rots, zoals op de kaart
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (gr, gr + 1, gr + 2), (ro, ro + 1, ro + 2, ro + 3), wa + 3, sd, 9, .04, ((gr, gr + 1, gr + 2), 4), (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113)); richels(b, al & ~m, (ro + 2, ro + 3), sd)
        o = BU(al) & (b != k_) & (yy > p_[1]); b[o] = wa; o = neer(o) & (b == wa + 3) & (np.sin(xx * .45) > -.3); b[o] = wa + 1
        polletjes(b, ((150, 62), (196, 70), (168, 74), (212, 63)) if p_ is FOE else ((40, 106), (80, 108)), gr + 2, m & (b == gr + 1))
        for q in (((132, 69, 5), (219, 70, 5), (188, 58, 3)) if p_ is FOE else ((22, 109, 5), (60, 107, 3), (106, 109, 5))): graspol(b, *q, (gr, gr + 2, gr + 3), 0, m, q[0])
    q = (b == k_) & (yy < 11) & (gid < 0); b[q] = np.where((xx > R3[0]) & (xx < R3[1]), wa + 1, gr + 3)[q]
    q = (b == k_) & neer_op(np.isin(b, [gr + i for i in range(4)])) & neer(np.isin(b, [ro + i for i in range(4)])) & (gid < 300); b[q] = np.where(np.sin(xx * .7 + yy) + .6 * np.sin(xx * .31) > .35, gr + 2, ro + 3)[q]
    q = (b == k_) & (gid < 100) & (yy < 60); q &= np.roll(q, 1, 1) & np.roll(q, -1, 1) | np.roll(q, 1, 1) & np.roll(q, 2, 1) | np.roll(q, -1, 1) & np.roll(q, -2, 1); q &= neer(np.isin(b, [ro + i for i in range(4)])) | neer(np.isin(b, [ro + i for i in range(4)]), 2); b[q] = ro + 3
    for ty in range(0, H, 8):                                                                    # tegels met brughout: de lichtste rotstint wordt de tint ernaast (vier paletten)
        for tx in range(0, W, 8): t = b[ty:ty + 8, tx:tx + 8]; h_ = np.isin(t, (ho, ho + 1)).any(); t[(t == ro) & h_] = ro + 1; t[(t == gr + 3) & h_] = gr + 2; t[(t == wi + 3) & h_ & (ty == 24) & (64 <= tx < 96)] = wi + 2
    s.val = ((R1, y1b, y1o, 1), (R2, y2b, y2o, 2), (R3, y3b, y3o, 3)); s.gid = gid
    gl = s.k([(162, 232, 246), (74, 188, 222)], [(255, 200, 164), (190, 118, 142)], [(104, 150, 208), (34, 66, 136)]); s.kring(gl, 2, 30); s.kl['gl'] = gl
    golfparen(s, (b == L) & (yy > 62), gl, ((64, 76, 6), (84, 84, 6), (50, 90, 6), (74, 95, 6), (146, 97, 7), (184, 98, 7), (222, 97, 7), (236, 106, 5), (168, 106, 7), (138, 105, 5), (12, 97, 5), (228, 86, 5), (30, 98, 4)))
    return s


def watervalstad():
    s = _watervalstad(); b = s.img; K = s.kl; wa = [K['wa'] + i for i in range(4)]; N = 6; leeg = b.copy()
    plek = np.isin(s.gid, (-1, -2, 1, 2, 3)) & ~np.isin(leeg, [K['gr'] + i for i in range(4)] if False else [])
    def maak(f):
        i = leeg.copy()
        for (x0, x1), y0, y1, sd in s.val[::-1]:
            waterval(i, x0, x1, round(y0), round(y1), x0 - 1.5, x1 + 1.5, wa, f * 12 / N, sd, plek); schuimrand(i, x0, x1, round(y1) + .5, wa, 2 * np.pi * f / N, sd, plek, {1: 4.4, 2: 3.2, 3: 2.4}[sd])
        return i
    films(s, [maak(f) for f in range(N)], ((56, 120, 8), (96, 152, 8), (120, 152, 8), (120, 144, 8)), ((40, 80), (16, 40), (0, 16), (40, 56)))
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 3. het dode koraal in de diepzee: een verbleekt reuzenkoraal in het laatste beetje licht
def geweikoraal(x, y, h, seed, dik, hoek=0., n=3, spreid=.62, breuk=.22, dun=.78, erbij=0):
    """de takken van een groot geweikoraal: een stam die zich steeds in tweeen of drieen splitst, elke tak dunner en naar boven krullend; sommige uiteinden zijn afgebroken. Geeft de buizen,
    van achter naar voren, en de plekken van de breuken"""
    r = np.random.default_rng(seed); D, br = [], []
    def tak(x, y, a, l_, d, k):
        e = a * .74 + r.uniform(-.10, .10); mx, my = x + np.sin(a) * l_ * .5, y - np.cos(a) * l_ * .5; X, Y = mx + np.sin(e) * l_ * .5, my - np.cos(e) * l_ * .5; af = k == 0 and r.random() < breuk
        D.append((k, ([(x, y), (mx, my), (X, Y)], [d, d * .86, d * (.86 if af or k else .80)], erbij)))
        if af: br.append((X, Y, d * .8))
        if k:
            v = (-1, 1) if r.random() < .70 else (-1, .1, 1)
            for i, u in enumerate(v): tak(X, Y, e + u * spreid * r.uniform(.80, 1.15), l_ * r.uniform(.66, .84) * (1.08 if abs(u) < .5 else 1), d * dun, k - 1)
    tak(x, y, hoek, h * .34, dik, n); return [d for k, d in sorted(D, key=lambda q: q[0])], br


def doolhof(maat, n=128, seed=4):
    """kronkelpatroon van hersenkoraal: ruis waar alleen een golflengte van overblijft, een paar keer aangescherpt, geeft slingerende richels en groeven van gelijke dikte die zich splitsen en doodlopen"""
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n); q = np.hypot(*np.meshgrid(f, f)); z = r.normal(size=(n, n))
    for _ in range(4): z = np.fft.ifft2(np.fft.fft2(z) * np.exp(-((q - 1 / maat) / .060) ** 2)).real; z = np.tanh(z / z.std() * 2)
    return z


def hersenkoraal(b, x, y, w, h, kl, seed, k_, sch, maat=5., breuk=.87):
    """dode hersenkoraal: een zware bol, half in het stof, met kronkelende richels en groeven die de ronding volgen; rechtsboven is een stuk afgebrokkeld en zie je een ruw, getrapt breukvlak.
    kl = zes tinten van licht naar donker; (x, y) = midden van de voet"""
    q = (ell(x + w * .35, y + .5, w * 1.05, max(2., h * .16)) < 1) & np.isin(b, (L, sch)); b[q] = sch; kl = np.array(kl); G = doolhof(maat, 128, seed); X, Y = dx_(x) / w, (y - yy) / h; o_ = .035 * np.sin(np.arctan2(Y, X) * 7 + seed); d = np.hypot(X, Y) - o_; voet = y + 2.2 * np.sqrt(np.clip(1 - X * X, 0, 1))
    m = (np.abs(X) < 1) & (yy <= voet) & ((d < 1) | (Y < 0)); nz = np.sqrt(np.clip(1 - np.minimum(d, 1) ** 2, 0, 1)); lon, lat = np.arctan2(X, nz + .25) * w * 1.15, np.arcsin(np.clip(Y, -.3, 1)) * h * 1.05; lon, lat = lon + 1.5 * np.sin(lat * .55 + seed), lat + 1.3 * np.sin(lon * .50 + seed * 2); i, j = np.floor(lat).astype(int), np.floor(lon).astype(int); fy, fx = lat - i, lon - j; g_ = sum(G[(i + a) % 128, (j + c) % 128] * np.abs(1 - a - fy) * np.abs(1 - c - fx) for a in (0, 1) for c in (0, 1))
    l_ = -X * .52 + Y * .62 + nz * .50; t = (l_ < .84).astype(int) + (l_ < .22) + (l_ < -.22); t = np.where((g_ < -.05) & (Y > -.10), t + np.where(t < 2, 2, 1), t); t = np.where(Y < -.02, np.maximum(t, 3), t)
    s_ = X * .72 + Y * .70 + .035 * np.sign(np.sin(yy * 1.3 + seed)) + .05 * np.sin(yy * .55 + xx * .2 + seed); weg = m & (s_ > breuk + .22); vl = m & (s_ > breuk) & ~weg; al = m & ~weg; t = np.where(vl, np.where(np.sin(yy * 1.05 + .35 * xx + .8 * np.sin(xx * .7)) > .1, 3, 4), t)
    rand = al & ~vl & (np.roll(vl, -1, 1) | np.pad(vl, ((1, 0), (0, 0)))[:H]); t = np.where(rand, 0 if w > 14 else 1, t); b[al] = kl[np.clip(t, 0, 5)][al]; o = BU(al); b[o] = k_; return al


def tafelkoraal(b, p_, c, k_, sch, seed, voet, plek=None):
    """dood tafelkoraal als platform: een vlakke schijf met een dikke, afgebrokkelde lip, daaronder een kelk met steunribben die naar een korte steel toe lopen. c = zes tinten van licht naar
    donker; voet = (halve breedte van de steel, hoogte van de kelk)"""
    x0, y0, a, e = p_; X = dx_(x0); u = X / a; hk = np.arctan2((yy - y0) / e, u); gr_ = 1 + .016 * np.sin(hk * 7 + seed) + .012 * np.sin(hk * 13 + seed * 2); R = np.hypot(u, (yy - y0) / e) / gr_; top = R < 1
    sb, kh = voet; oy = np.full(W, -1); 
    for x in range(W):
        k = np.nonzero(top[:, x])[0]; oy[x] = k.max() if len(k) else -1
    oy = oy[None]; d = yy - oy; lip = (oy >= 0) & (d > 0) & (d <= 3 + (np.sin(xx * .55 + seed) > .5))
    v = np.clip((d - 3) / kh, 0, 1); br = sb / a + (1 - sb / a) * (1 - v) ** 1.25 * .93; onder = (oy >= 0) & (d > 0) & ~lip & (d < kh + 4) & (np.abs(u) < br)
    q = (ell(x0 + a * .10, y0 + e + kh + 1.5, a * .80, 4.6) < 1) & np.isin(b, (L, sch)); b[q] = sch
    r_ = u / br; rib = (np.sign(r_) * np.abs(r_) ** .8 * 4.5 + .5) % 1; t = np.where(rib < .34, 3, np.where(rib < .80, 4, 5)) + (r_ > .45); t = np.where(d < 6, 5, t); b[onder] = np.array([*c, c[5]])[np.minimum(t, 5)][onder]
    lt = np.where(u < -.42, 1, np.where(u < .40, 2, 3)); lt = np.where(d == 1, lt - 1, np.where(d >= 3, lt + 1, lt)); b[lip] = np.array(c)[lt][lip]
    b[top] = c[2]; w_ = R + .020 * np.sin(hk * 9 + seed); z = np.sin(hk * 3 + seed)
    for m, s0 in ((.74, -.5), (.42, -.25)):
        w2 = R + .045 * np.sin(hk * 5 + seed + m * 8) + .02 * np.sin(hk * 11 + seed); g_ = top & (w2 < m) & ~(neer(w2 < m) & np.pad(w2 < m, ((0, 1), (0, 0)))[1:] & np.roll(w2 < m, 1, 1) & np.roll(w2 < m, -1, 1)) & (np.sin(hk * 3 + m * 9 + seed) > s0); b[g_] = c[3]
    r = np.random.default_rng(seed)
    for _ in range(22):                                                                         # lege poliepen: een donker gaatje met een lichte rand eronder
        h, m = r.uniform(0, 2 * np.pi), np.sqrt(r.uniform(.02, .80)); X_, Y_ = int(x0 + np.cos(h) * m * a), int(y0 + np.sin(h) * m * e)
        if Y_ + 2 < H and (b[Y_ - 1:Y_ + 3, X_ - 2:X_ + 4] == c[2]).all(): b[Y_, X_:X_ + 2] = c[4]; b[Y_ + 1, X_:X_ + 2] = c[1]
    rnd = top & ~neer(top) | top & ((R > .955) & (u < .2)); b[rnd & (z > -2)] = c[1]; al = top | lip | onder; o = BU(al); b[o] = k_; return top, al


def _doodkoraal():
    V = lambda y, *v: (y, *[tuple(k * 8.23 for k in v)] * 3)                                     # in stappen van het GBA-scherm; de drie kanalen verspringen om de beurt, dus elke stap is zo klein als kan
    s = start('doodkoraal', [V(0, 6.93, 10.6, 17.27), V(9, 6.03, 9.7, 16.37), V(18, 5.03, 8.7, 15.37), V(28, 3.93, 7.6, 14.27), V(38, 2.93, 6.6, 13.27), V(47, 2.13, 5.8, 12.47), V(48, 7, 7, 12), V(56, 7.4, 7.4, 12.4), V(82, 8.4, 8.4, 13.4), V(111, 9, 9, 14)], [(46, 46, 86)] * 3)
    b = s.img; O = Oog(3., 34., 190.); B = Bouw(O); T3 = lambda *k: s.k(*[list(k)] * 3)
    k_ = T3((12, 12, 34)); bt = T3((246, 236, 218), (212, 198, 192), (164, 150, 166), (116, 104, 136), (74, 66, 104), (44, 40, 76)); BT = [bt + i for i in range(6)]
    ro = T3((92, 96, 136), (64, 66, 108), (42, 44, 82), (26, 28, 60)); za = T3((134, 126, 160), (110, 104, 142)); sc = T3((54, 50, 90)); ve = T3((50, 72, 120), (36, 54, 100), (28, 42, 84))
    hv = 45 + 1.8 * np.sin(xx * .049 + 1) + 1.1 * np.sin(xx * .123); b[(yy > hv) & (yy < 50 + np.sin(xx * .098))] = ve + 2      # lage ruggen in de verte: geen kaarsrechte horizon
    # ver weg: dode koraalbossen in waastinten, elk een waaier van stompe takken uit een voet
    def bos(x, y, h, seed, dik, hk, c, kr, n=2, breuk=0., vm=None, hs=None):
        D, br = [], []
        for i, a in enumerate(hk): e, f = geweikoraal(x + 1.5 * a * dik, y, h * (1 - .16 * abs(a)) * (hs[i] if hs else 1), seed + i * 7, dik * (1 - .12 * abs(a)), a, n, .52, breuk, .80, vm[i] if vm else 0); D += e; br += f
        al = groep_(b, D, c, kr); return al, br
    for x, y, h, sd, dk, hk in ((76, 50, 40, 5, 2.2, (-.9, .8, -.3, .3)), (176, 50, 46, 8, 2.6, (.95, -.8, .35, -.2)), (24, 50, 44, 21, 2.4, (-.6, .8, .1))): bos(x, y, h, sd, dk, hk, [ve, ve + 1, ve + 2], ve + 2)
    # dode rifwanden links en rechts, met stof op de banken
    rif(B, 4, 55, [(0, 0, 44, 15, 13), (-8, 5, 30, 12, 27), (-14, 9, 17, 8, 40)], ro, [za, za + 1, sc, sc], 2, 4); rif(B, 240, 54, [(0, 0, 40, 15, 14), (6, 6, 25, 11, 31), (12, 10, 14, 8, 47)], ro, [za, za + 1, sc, sc], 3, 13)
    keien(B, [(35, 87, 4, 4, .2, 3), (41, 90, 2.6, 2.6, -.3, 5), (80, 64, 2.8, 2.8, .2, 4)], Mat(bt + 1, 4, [.80, .55, .32]), 20)              # brokken die van de bollen zijn gevallen
    r = reken(O, B.D, 300.); m = (r['idn'] == -2) & (r['sch'] < .5) & (yy > 49); b[m] = sc; zet(b, r, B.D, k_, 6)
    hersenkoraal(b, 64, 61, 12, 12, BT[1:] + [bt + 5], 5, k_, sc, 4.4); hersenkoraal(b, 12, 87, 18, 21, BT, 7, k_, sc, 4.8)
    zandvoet(b, -6, 50, 57.6, za, 5, 3.); zandvoet(b, 196, 262, 56.4, za, 1, 3.)
    # het reuzenkoraal
    q = (ell(140, 55.5, 36, 3.6) < 1) & (b == L); b[q] = sc
    _, br = bos(126, 55, 84, 3, 5.4, (-.95, .92, -.48, .46, -.02), BT[:4], k_, 2, .25, (1, 1, 0, 1, 0), (1, 1, .92, .92, .72))
    for x, y, d in br: b[ell(x, y - .5, d * .9, d * .6) < 1] = bt + 3
    zandvoet(b, 108, 146, 57, za, 3, 3.)
    for p_, sd, v in ((FOE, 5, (15, 9)), (ME, 9, (18, 9))): tafelkoraal(b, p_, BT, k_, sc, sd, v)
    # kleiner dood koraal, afgebroken takken en stof
    for x, y, h, sd, dk, hk, c in ((38, 68, 17, 2, 1.7, (-.9, .8, -.2), 1), (229, 98, 26, 4, 2.2, (.85, -.8, .2), 0), (127, 103, 21, 6, 2.0, (-.95, .75, -.15), 0), (99, 71, 13, 9, 1.4, (.8, -.6), 1), (207, 109, 14, 11, 1.7, (-.7, .7), 0)):
        q = (ell(x + h * .22, y + .8, h * .50, 1.8) < 1) & (b == L); b[q] = sc; _, br = bos(x, y, h, sd, dk, hk, BT[c:c + 4], k_, 1, .3)
    # afgebroken takken: drie flinke, vertakte stukken en een los eindje
    for x, y, z, m_ in ((72, 81, 1, 1.), (116, 88, -1, .84), (192, 108, -1, 1.)):
        P = lambda *q: [(x + z * u * m_, y + v * m_) for u, v in q]; q = (ell(x + z * 9 * m_, y + 2.6, 11 * m_, 1.8) < 1) & (b == L); b[q] = sc
        D = [(P((5, -.6), (7, -4.5), (6, -8)), [1.5, 1.3, 1.2], 1), (P((6.5, -4), (9, -5.6), (10.4, -8.4)), [1.2, 1.1, 1.], 1), (P((11, -.4), (14, -4), (17, -5.4)), [1.4, 1.2, 1.1], 1), (P((0, 0), (6, -.8), (12, 0), (18, 1.4)), [2.1, 1.9, 1.6, 1.2], 0), (P((7.5, 0), (10.5, 2.6), (14, 3.4)), [1.4, 1.2, 1.1], 0)]; groep_(b, D, BT[1:5], k_); b[ell(x - z * .8, y, 1.1, 1.4) < 1] = bt + 4
    q = (ell(163, 100, 6, 1.3) < 1) & (b == L); b[q] = sc; groep_(b, [([(162, 97.5), (163.5, 94.6), (165.6, 93.4)], [1.2, 1.1, 1.], 1), ([(157, 98), (162, 97.6), (167.5, 99)], [1.6, 1.4, 1.1], 0)], BT[1:5], k_)
    zandribbels(b, ((60, 74, 14), (92, 84, 13), (176, 92, 16), (146, 108, 14), (36, 78, 10), (204, 96, 12)), za + 1, sc, (b == L) & (yy > 60))
    s.kl = dict(k_=k_, bt=bt, ro=ro, za=za, sc=sc, ve=ve); return s


def doodkoraal():
    s = _doodkoraal(); K = s.kl; leeg = s.img.copy(); vrij = (yy < 47) & np.isin(leeg, (L, K['ve'], K['ve'] + 1, K['ve'] + 2)); F = [leeg]
    for f in range(1, 16):                                                                      # drie bellen stijgen op en worden groter; daarna blijft het lang stil
        i = leeg.copy()
        for j in range(3):
            Y = 44 - (f - 1 - j * 2) * 4.6 - j
            if -3 < Y <= 44: bel(i, 188 + 2 * np.sin(Y * .2 + j), Y, 1 if Y > 34 else 2 if Y > 12 or j else 3, (K['bt'] + 1, K['ro'], K['ve']), vrij)
        F.append(i)
    s.film((184, 0, 8, 48), F, 9, wacht=200); s.deeltjes = (2, 4, 0, 9, [(176, 180, 210)] * 3); s.paletten = PALET.get(s.naam); return s


SCENES = [onderwater, watervalstad, doodkoraal]


NAMEN = dict(onderwater='Onder water (Azul Strait)', watervalstad='Aguarriba', doodkoraal='Het dode koraal in de diepzee')
VECHTERS = dict(onderwater=(('wailord', 'umbreon'), ('togepi', 'lapras')), watervalstad=(('gyarados', 'umbreon'), ('togepi', 'snorlax')), doodkoraal=(('gyarados', 'eevee'), ('corsola', 'snorlax')))      # groot tegen klein, klein tegen groot


def vel():
    """3x: dag, avond, nacht; daaronder dag in het gevechtsscherm met een grote en met een kleine tegenstander, en nacht in het gevechtsscherm"""
    from PIL import Image, ImageDraw, ImageFont
    from finale_poison import gevecht
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); v = Image.new('RGB', (3 * 728 + 8, len(SCENES) * 716 + 6), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, f in enumerate(SCENES):
        n = f.__name__; b = [Image.open(f'{HIER}/beeld/{n}_{t}.png').convert('RGB') for t in ('dag', 'avond', 'nacht')]; (a, p), (c, q) = VECHTERS[n]; d.text((8, i * 716 + 5), f'{NAMEN[n]} ({n}): dag, avond, nacht; daaronder het gevechtsscherm', (240, 240, 240), ft)
        for k, im in enumerate(b + [gevecht(b[0], a, p), gevecht(b[0], c, q), gevecht(b[2], a, p)]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, i * 716 + 30 + k // 3 * 342))
    v.save(f'{HIER}/vel_g3_water.png')


if __name__ == '__main__':
    import bouw
    sys.argv = ['bouw.py', 'g3_water', *sys.argv[1:]]; bouw.main(); vel()
