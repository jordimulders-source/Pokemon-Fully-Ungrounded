"""Ronde 6, reeks 3, groep binnen: woonkamer, cafe, kabelstation (cable station van La Caltura) en changetempel (Temple of Change van binnen).
Elke ruimte is een hoek van een echte kamer: twee wanden, een vloer in perspectief en meubels als volume, per pixel doorgerekend (`reken` en `zet` uit g3_steen.py)
en daarna teruggebracht tot vaste tinten. Patronen op vloer en wand liggen in de ruimte en krijgen hun naden op beeldpunten.
Gebruik: python3 bouw.py g3_binnen [scene]; daarna python3 g3_binnen.py voor het vel met het gevechtsscherm."""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import heel, L, W, H, FOE, ME, xx, yy, schijf
from droog import boog, vlak, lijn, dx_
from droom import kls, ell, tint, trossen, plaat
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, veel
from g3_steen import schoon, start, norm, Oog, reken, zet, draai, hemellicht, metsel, SOL
mx, mn = np.maximum, np.minimum
PALET = {}
PALET['changetempel'] = [[1, 2, 3, 4, 5, 6, 14, 15, 16, 20, 21, 22, 23, 25], [1, 2, 3, 4, 10, 11, 12, 14, 15, 16, 17, 22, 23, 25], [1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 22, 23, 24, 25], [2, 3, 4, 7, 14, 15, 16, 17, 18, 19, 21, 22, 24, 25]]
PALET['kabelstation'] = [[1, 2, 4, 5, 6, 7, 9, 15, 16, 17, 18, 19, 20, 22], [1, 2, 3, 4, 5, 6, 7, 8, 12, 14, 15, 20, 21, 22], [1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 13, 14, 15, 20], [1, 6, 7, 8, 9, 10, 12, 13, 14, 16, 17, 18, 19, 20]]
PALET['cafe'] = [[1, 2, 3, 4, 5, 6, 7, 8, 11, 13, 14, 15, 22, 23], [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 16, 17], [1, 2, 3, 6, 10, 11, 13, 14, 15, 18, 19, 20, 21, 23], [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 23]]
PALET['woonkamer'] = [[1, 2, 3, 4, 5, 7, 11, 15, 16, 19, 25, 26, 27, 28], [1, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20], [1, 2, 3, 4, 5, 10, 12, 13, 18, 19, 22, 24, 29, 30], [1, 2, 3, 4, 5, 7, 8, 9, 11, 14, 15, 16, 22, 29]]


# ================================================================ gereedschap: een kamer met de hoek als nulpunt, gemeten in beeldpunten zoals ze in die hoek zijn
class Kamer:
    """hoek (hx, hy) = waar de twee wanden en de vloer elkaar raken op het scherm; a = draaiing. In de kamer: x loopt langs de rechterwand naar rechts, z = 0 is de rechterwand
    en wordt naar de kijker toe negatief, x = 0 is de linkerwand, y omhoog"""
    def __init__(o, hx, hy, a, yh=-16, f=250., zc=70.):
        o.q, o.a, o.eh = zc / f, a, (hy - yh) * zc / f; o.O = Oog(o.eh, yh, f); o.C = np.array([(hx - 120) * zc / f, 0., zc]); o.D, o.gr = [], 0
    def groep(o): o.gr += 1; return o.gr
    def kamer(o, p): return draai(p, o.C, o.a) / o.q
    def wereld(o, x, y, z): cs, sn = np.cos(o.a), np.sin(o.a); return o.C + np.array([x * cs + z * sn, y, -x * sn + z * cs]) * o.q
    def scherm(o, x, y, z): return o.O.scherm(*o.wereld(x, y, z))
    def plek(o, sx, sy, y=0.):
        """kamerplek (x, z) van het punt op hoogte y dat op beeldpunt (sx, sy) valt"""
        z = o.O.f * (o.eh - y * o.q) / (sy - o.O.yh); p = np.array([[(sx - o.O.cx) * z / o.O.f], [0.], [z]]); q = o.kamer(p); return float(q[0, 0]), float(q[2, 0])
    def zet(o, c, f, r_, mat, tex=None, h=0., groep=None, rand=True, hoog=0., werp=True, vlak=5):
        """c = (x, y, z) in de kamer, h = extra draaiing; f en tex krijgen het punt in het eigen stelsel van het ding"""
        c = o.wereld(*c); a, q = o.a + h, o.q
        if tex is not None:
            def t(p, n, li): cs, sn = np.cos(a), np.sin(a); return tex(draai(p, c, a) / q, np.stack([n[0] * cs - n[2] * sn, n[1], n[0] * sn + n[2] * cs]), li, np.full(len(li), -1))
            mat = Mat(mat.k, mat.n, mat.grens, tex=t)
        o.D.append(Ding(lambda p: f(draai(p, c, a) / q) * q, c + (0, hoog * q, 0), r_ * q, mat, rand=rand, groep=groep if groep is not None else o.groep(), werp=werp)); o.D[-1].vlak = vlak; return len(o.D) - 1
    def wanden(o, mat):
        """de twee wanden; ze houden zelf geen licht tegen"""
        o.D.append(Ding(lambda p: o.kamer(p)[0] * o.q, (0, 0, 0), 1e6, mat, rand=False, groep=-10, werp=False)); o.D.append(Ding(lambda p: -o.kamer(p)[2] * o.q, (0, 0, 0), 1e6, mat, rand=False, groep=-11, werp=False)); return len(o.D) - 2


def zijden(n): return n[1] > .6, (n[2] < -.6) & (n[1] <= .6), (n[0] > .6) & (n[1] <= .6), (n[0] < -.6) & (n[1] <= .6)
def om3(p, prof): return veel(np.hypot(p[0], p[2]), p[1], [(0, prof[0][1])] + list(prof) + [(0, prof[-1][1])])
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def rand_(q, m, dx=0, dy=1):
    """waar vaknummer q verschilt van de buur (dy boven, dx links): altijd precies een pixel breed"""
    return m & np.roll(m, (dy, dx), (0, 1)) & (np.roll(q, (dy, dx), (0, 1)) != q)
def toon(li, m, grens, klein=14):
    """grote vlakken: het licht eerst uitgestreken binnen het vlak, zodat een schaduwrand een rustige lijn is"""
    a, w = np.where(m, li, 0.), m.astype(float)
    for as_ in (0, 1):
        a, w = [sum(np.roll(q, d, as_) for d in range(-2, 3)) for q in (a, w)]
    li = a / mx(w, 1e-6); t = sum((li < g).astype(int) for g in grens) + 0 * yy; return rustig(schoon(np.where(m, t, 0), m, klein, 3), m)


def rustig(T, m):
    """een grens tussen twee tinten mag niet rafelen: een punt dat hooguit een gelijke buur heeft neemt de tint van zijn buren over"""
    for _ in range(3):
        b_ = [np.where(np.roll(m, q, (0, 1)), np.roll(T, q, (0, 1)), -1) for q in ((1, 0), (-1, 0), (0, 1), (0, -1))]; gelijk = sum((q == T).astype(int) for q in b_); best, tel = T.copy(), gelijk.copy()
        for q in b_: n = sum((q == o).astype(int) for o in b_) * (q >= 0); w = n > mx(tel, 1); best = np.where(w, q, best); tel = np.where(w, n, tel)
        T = np.where(m & (gelijk <= 1), best, T)
    return T


def inkleur(b, r, dingen, k_, over=()):
    """zoals `zet` (g3_steen.py), maar elk ding bepaalt zelf hoe groot een tintvlak minstens moet zijn (Mat.vlak, gewoon 5) en de nummers in `over` slaat hij over"""
    idn = r['idn']; uit = np.full((H, W), -1)
    for i, d in enumerate(dingen):
        m = idn == i
        if i in over or not m.any(): continue
        v, vast = r['li'][m].copy(), np.full(int(m.sum()), -1)
        if d.mat.tex: v, vast = d.mat.tex(r['p'][:, m], r['n'][:, m], v)
        tn = sum((v < g_).astype(int) for g_ in d.mat.grens) + np.zeros(len(v), int); T = np.zeros((H, W), int); T[m] = np.where(vast >= 0, 1000 + vast, d.mat.k + tn); T = rustig(T, m & (T < 1000)); T = schoon(T, m, getattr(d, 'vlak', 5), 3); uit[m] = np.where(T >= 1000, T - 1000, T)[m]
    m = uit >= 0; b[m] = uit[m]; gr = np.array([d.groep for d in dingen] + [-1, -1]); rd = np.array([d.rand for d in dingen] + [False, False]); G, R_ = gr[idn], rd[idn]; diep = np.where(idn < 0, 1e9, r['t']); ra = np.zeros((H, W), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        rol = lambda a: np.roll(a, (dy, dx), (0, 1)); q = (rol(G) != G) & rol(R_) & (rol(diep) < diep - .02)
        if dy == 1: q[0] = False
        if dy == -1: q[-1] = False
        q[:, 248 if dx == 1 else 247] = False; ra |= q
    b[ra] = k_


def ontstip(b, blijf=()):
    """een los punt zonder gelijke buur (ook schuin) gaat op in wat eromheen ligt"""
    for _ in range(2):
        bu = [np.roll(b, q, (0, 1)) for q in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1))]; los = ~np.any([q == b for q in bu], 0) & ~np.isin(b, blijf); los[0] = los[-1] = False
        tel = [sum((q == o).astype(int) for o in bu) for q in bu]; k = np.argmax(tel, 0); b[los] = np.take_along_axis(np.array(bu), k[None], 0)[0][los]


def beelden(s, vak, standen, *a):
    """film: standen = lijst van dezelfde scene in een andere stand; alleen wat verschilt van s.kaal wordt overgenomen"""
    dek = {t: s.anders.get(t, s.img) for t in range(3)}; q = {t: [dek[t]] + [np.where(dek[t] == s.kaal, im.kaal, dek[t]) for im in standen] for t in range(3)}
    if not s.anders: q = {0: q[0]}
    s.film(vak, q, *a)


# ================================================================ meubels en spullen (alle maten in beeldpunten van de hoek)
def zonrichting(K, v):
    """lichtrichting in kamermaten naar de wereld"""
    v = norm(v); cs, sn = np.cos(K.a), np.sin(K.a); return np.array([v[0] * cs + v[2] * sn, v[1], -v[0] * sn + v[2] * cs])


def door_raam(P, sol, ramen):
    """waar het licht door een raam in de linkerwand valt: ramen = (z0, z1, y0, y1); een roede in het midden houdt licht tegen"""
    t = P[0] / max(-sol[0], 1e-6); y, z = P[1] + t * sol[1], P[2] + t * sol[2]; uit = np.zeros((H, W), bool)
    for z0, z1, y0, y1 in ramen: uit |= (z > z0) & (z < z1) & (y > y0) & (y < y1) & (np.abs(z - (z0 + z1) / 2) > .9)
    return uit & (P[0] > .5)


def bank(K, c, lang, kl, doek=None, h=0., kussens=()):
    """ronde bank met rugleuning tegen x = 0: rug, zitkussens, twee armen en losse kussens, elk een eigen vorm met een eigen lijn"""
    g = Mat(kl, 4, [.74, .46, .27]); n = 2
    def rt(p, nn, li, v):
        if doek is None: return li, v
        u = p[2] - doek[0]; i = np.abs(u) < doek[1]; b_ = np.floor((p[1] * .9 + p[0] * .5 + 60) / 2.6).astype(int) % len(doek[2]); return li, np.where(i, np.array(doek[2])[b_] + (li < .5), v)
    K.zet(c, lambda p: doos3(p, (4.2, 10, 0), (4.2, 10, lang), 3.8), lang + 14, g, rt, h, hoog=9, vlak=14)
    for i in range(n): m_ = (i - .5) * lang * .92; K.zet(c, lambda p, m_=m_: doos3(p, (11.5, 6.4, m_), (8.2, 3.6, lang * .45), 2.6), lang, g, None, h, hoog=6, vlak=24)
    K.zet(c, lambda p: doos3(p, (11, 2.6, 0), (7.4, 2.6, lang * .95), .8), lang + 12, g, lambda p, nn, li, v: (li - .12, v), h, hoog=3)
    for e in (-1, 1): K.zet(c, lambda p, e=e: doos3(p, (10.5, 7, e * lang), (10.2, 7., 3.6), 3.4), lang + 16, g, None, h, hoog=7, vlak=14)
    for z, kk, dr in kussens: K.zet(c, lambda p, z=z, dr=dr: ei3((p[0], p[1], p[2]), (9.6, 14, z), (3.0, 5.0, 5.4)), lang + 14, Mat(kk, 3, [.62, .36]), None, h, hoog=12)


def pot(K, c, prof, mat, tex=None, werp=True, vlak=5): R = max(q[0] for q in prof); hh = prof[-1][1]; return K.zet(c, lambda p: om3(p, prof) * .9, np.hypot(R, hh / 2) + 1, mat, tex, hoog=hh / 2, werp=werp, vlak=vlak)


def bladplant(K, c, bladen, kl, y0):
    """grote bladeren die uit een pot buigen: elk blad een platte, gebogen schijf met een lichte bovenkant en een nerf. bladen = (hoek, lengte, steilte, breedte)"""
    for hk, l_, st, br in bladen:
        def f(p, hk=hk, l_=l_, st=st, br=br):
            cs, sn = np.cos(hk), np.sin(hk); u = p[0] * cs + p[2] * sn; w = -p[0] * sn + p[2] * cs; t = np.clip(u / l_, 0, 1); Y = y0 + st * u - (st * .62) * u * u / l_; b_ = br * np.sin(np.pi * np.clip(t * .88 + .10, 0, 1)) ** .8; return mx(mx(np.abs(p[1] - Y - np.abs(w) * .25) - .55, np.abs(w) - b_), mx(-u, u - l_)) * .55
        def tx(p, nn, li, v, hk=hk): w = -p[0] * np.sin(hk) + p[2] * np.cos(hk); return np.where(np.abs(w) < .42, li - .22, li + .05 * (w < 0)), v
        K.zet(c, f, l_ + y0, Mat(kl, 4, [.72, .48, .28]), tx, hoog=y0 * .6)


# ================================================================ 1. woonkamer: een gewoon huis met een lemen oven in de hoek, een bank onder het raam en een geweven vloerkleed
def vloerkleed(b, p, c, sch, k_):
    """rond gevlochten kleed: dikke rand van gevlochten strengen, een zijkant met franje, daarbinnen banen die met de ronding meelopen en een rustig midden.
    c = (creme, creme schaduw, rood, rood donker, teal, geel, rood diep)"""
    f = schijf(p); m = f < 1; h = np.arctan2((yy - p[1]) / p[3], dx_(p[0]) / p[2]); la = lambda k: np.concatenate([np.zeros((k, W), bool), m[:H - k]])
    q = la(6) | np.roll(la(5), 2, 1) | la(5); b[q & ~m] = sch; dik = la(1) | la(2) | la(3); z = dik & ~m; b[z] = np.where(dx_(p[0]) > p[2] * .35, c[6], c[3])[z]; fr = la(5) & ~dik; b[fr & ((xx + (dx_(p[0]) * (yy - p[1]) * .012).astype(int)) % 4 < 2)] = c[1]
    st = np.floor((h + np.pi) / (2 * np.pi) * 44 + f * 5).astype(int) % 2; b[m] = np.where(st == 0, c[2], c[3])[m]; b[m & ~la(1)] = c[2]
    b[m & (f < .875)] = c[0]; b[m & (f < .83)] = c[4]; b[m & (f < .74)] = c[0]; b[m & (f < .66)] = c[5]; b[m & (f < .575)] = c[0]
    return m


def _woonkamer(vuur=0, tocht=0.):
    s = start('woonkamer', [(0, (218, 154, 98), (214, 126, 78), (112, 80, 104)), (111, (214, 150, 96), (210, 122, 76), (108, 76, 102))], [(140, 84, 70), (118, 58, 60), (50, 34, 68)])
    b = s.img; K = Kamer(112, 36, .44); D = K.D
    k_ = s.k([(66, 38, 54)], [(58, 26, 50)], [(24, 18, 44)])
    ho = kls(s, [(240, 184, 116), (196, 126, 78), (166, 98, 70), (112, 58, 58)], [(248, 170, 100), (204, 110, 72), (154, 76, 62), (102, 40, 56)], [(164, 122, 124), (114, 80, 104), (80, 54, 86), (50, 34, 64)])
    wa = kls(s, [(255, 248, 226), (248, 232, 196), (228, 202, 168), (196, 162, 144)], [(255, 226, 166), (246, 196, 142), (218, 154, 122), (172, 112, 106)], [(255, 214, 146), (160, 132, 148), (120, 98, 130), (84, 68, 106)])
    te = kls(s, [(150, 220, 170), (82, 172, 142), (44, 120, 118), (32, 78, 92)], [(184, 206, 142), (108, 150, 116), (60, 98, 100), (44, 58, 80)], [(108, 154, 160), (62, 106, 132), (38, 70, 102), (26, 42, 74)])
    kl = kls(s, [(255, 186, 128), (236, 136, 88), (194, 88, 70), (112, 58, 58)], [(255, 180, 112), (238, 122, 76), (186, 72, 64), (102, 40, 56)], [(214, 136, 122), (146, 84, 108), (102, 54, 88), (50, 34, 64)])
    ge = kls(s, [(255, 230, 126), (248, 176, 68)], [(255, 238, 150), (252, 180, 74)], [(255, 242, 170), (252, 180, 82)])
    vu = s.k([(224, 78, 48)], [(224, 78, 48)], [(214, 70, 56)])                                             # buitenste vlam
    vl = s.k([(166, 98, 70), (150, 90, 70), (250, 200, 128), (232, 170, 104)], [(154, 76, 62), (132, 62, 60), (255, 178, 96), (248, 158, 84)], [(80, 54, 86), (60, 40, 74), (140, 116, 146), (206, 124, 100)])      # naad, schaduw, zonvlek, vuurgloed
    lu = s.k([(118, 194, 240), (206, 236, 246), (140, 142, 190), (92, 100, 160)], [(236, 118, 118), (255, 196, 128), (150, 88, 136), (108, 58, 116)], [(22, 26, 78), (52, 60, 128), (62, 66, 122), (36, 38, 88)])
    gw = s.k([(248, 232, 196)], [(255, 218, 156)], [(248, 196, 138)])                # muur in het lamplicht: overdag gewoon muur
    zg = s.k([(250, 200, 128)], [(255, 178, 96)], [(206, 124, 100)])                # zonvlek en vuurgloed over elkaar
    zw = (-.66, .62, -.36); sol = zonrichting(K, zw); RM = (-72., -34., 15., 38.)
    W_ = K.wanden(Mat(wa, 4, [.8, .5, .3]))
    # lemen oven in de hoek, met de mond naar de kamer
    OV = (18., 0., -19.); dr = -.30
    def oven(p):
        x, y, z = p; koep = ei3(p, (0, 9.5, 0), (15.5, 15.5, 14.5)); koep = mx(koep, 8 - y); pijp = mx(np.hypot(x, z - 3) - 4.4 + .02 * mn(y, 40), 12 - y); lijf = smin(koep, pijp, 5.); mond = mx(np.hypot(x, mx(y - 12.5, 0)) - 5.4, mx(8.6 - y, z + 3)); return mx(lijf, -mond) * .9
    def ot(p, nn, li, v):
        x, y, z = p; R_ = np.hypot(x, mx(y - 12.5, 0)); mo = (R_ < 5.2) & (y > 8.4) & (z < 0) & (y < 19) & (np.hypot(x / 15.5, z / 14.5) < .93 * np.sqrt(np.clip(1 - ((y - 9.5) / 15.5) ** 2, 0, 1))); boog_ = (z < -3) & (R_ < 7.0) & (y > 7) & (y < 20) & ~mo; bnd = (np.abs(y - 31) < 1.4)
        return li, np.where(mo, k_, np.where(boog_, np.where(x < 0, wa, wa + 2), np.where(bnd, np.where(x < 0, ge, ge + 1), v)))
    go = K.groep(); K.zet(OV, lambda p: mx(oven(p), p[1] - 24.) , 30, Mat(kl, 4, [.68, .46, .27]), ot, dr, go, hoog=12, vlak=16); K.zet(OV, lambda p: mx(oven(p), 24. - p[1]), 80, Mat(kl, 4, [.68, .46, .27]), ot, dr, go, hoog=50, vlak=16, werp=False)
    def voet(p, nn, li, v): x, y, z = p; bo, vo, re, l_ = zijden(nn); nis = vo & (np.abs(x) < 8) & (y > 1.2) & (y < 6.2); hout = nis & (np.hypot((x + 40) % 4.4 - 2.2, y - 3.4) < 1.9); return li, np.where(hout, np.where(np.hypot((x + 40) % 4.4 - 2.2, y - 3.4) < 1.0, ho, ho + 1), np.where(nis, k_, v))
    K.zet(OV, lambda p: doos3(p, (0, 4.2, 0), (17, 4.2, 15.5), .8), 26, Mat(wa, 4, [.72, .46, .28]), voet, dr, hoog=4, vlak=8)
    # raam in de linkerwand: diep kozijn, uitzicht op de bergen, een vensterbank
    z0, z1, y0, y1 = RM; zm = (z0 + z1) / 2; ym = (y0 + y1) / 2
    K.zet((0, 0, zm), lambda p: mx(doos3(p, (0, ym, 0), (2.4, (y1 - y0) / 2 + 2.4, (z1 - z0) / 2 + 2.4), .3), -doos3(p, (0, ym, 0), (9, (y1 - y0) / 2, (z1 - z0) / 2), .1)), 30, Mat(ho, 4, [.7, .5, .30]), lambda p, nn, li, v: (li + .22, v), hoog=ym, werp=False)
    K.zet((0, 0, zm), lambda p: mn(doos3(p, (.9, ym, 0), (.7, (y1 - y0) / 2, .8), .1), doos3(p, (.9, ym + 2, 0), (.7, .8, (z1 - z0) / 2), .1)), 30, Mat(ho, 4, [.7, .5, .30]), lambda p, nn, li, v: (li + .22, v), hoog=ym, rand=False, werp=False)
    K.zet((0, 0, zm), lambda p: doos3(p, (3.2, y0 - 2.6, 0), (3.6, 1.1, (z1 - z0) / 2 + 4), .3), 26, Mat(ho, 4, [.7, .5, .30]), None, hoog=y0, werp=False)
    # gordijnen aan een roede, opzij geschoven
    K.zet((0, 0, zm), lambda p: staaf3(p, (4.4, y1 + 5, -25), (4.4, y1 + 5, 25), .9), 30, Mat(ho, 4), None, hoog=y1 + 5, werp=False)
    for e in (-1, 1):
        def gm(p, e=e): t = np.clip((y1 + 5 - p[1]) / 29, 0, 1); return t, 6.6 - 1.8 * np.sin(np.pi * t) * (t < .5) - 1.8 * (t >= .5), p[2] - e * 18.8 - tocht * t * t * 2.2
        def gord(p, gm=gm): t, br, u = gm(p); return mx(np.abs(p[0] - 4.6 - tocht * t - 1.0 * np.sin(u * 1.45)) - .8, mx(np.abs(u) - br, mx(p[1] - y1 - 5.5, y0 - .9 - p[1]))) * .5
        def gt(p, nn, li, v, gm=gm): t, br, u = gm(p); f = np.sin(u * 1.45 + .5); return li, np.where(np.abs(p[1] - y0 - 2.6) < .8, ge + 1, np.where(f > .55, kl + 1, np.where(f < -.45, kl + 3, kl + 2)))
        K.zet((0, 0, zm), gord, 40, Mat(kl, 4), gt, hoog=ym, werp=False, vlak=6)
    bank(K, (1.5, 0, -100), 21, te, (8, 6, (wa, kl + 1, wa, ge)), 0., ((-12, kl, 0), ))
    # wandkleed aan de rechterwand
    def wk(p): x, y, z = p; return mx(np.abs(z + 1.1 + .22 * np.sin(x * .9)) - .7, mx(np.abs(x) - 15, mx(y - 32, 12.5 - y))) * .7
    def wt(p, nn, li, v):
        x, y, z = p; w = y - 12.5; vo = np.sin(x * .9) > .75; rd = np.where(vo, kl + 2, kl + 1); ru = np.where((w < 3.2) | (w > 16.6), rd, np.where((w < 5.2) | (w > 14.6), ge + 1, np.where(vo, te + 2, te + 1))); d = np.abs((x + 45) % 10 - 5) + np.abs(w - 9.9); return li, np.where(d < 4.8, np.where(d < 2.2, kl + 1, wa + 1), ru)
    K.zet((66, 0, 0), wk, 26, Mat(wa, 4), wt, hoog=22, vlak=3); K.zet((66, 0, 0), lambda p: staaf3(p, (-17.5, 33, -1.6), (17.5, 33, -1.6), 1.15), 22, Mat(ho, 4), None, hoog=33)
    # kast met lamp en kan
    KA = (104., 0., -9.)
    def kt(p, nn, li, v):
        x, y, z = p; bo, vo, re, l_ = zijden(nn); lx = np.abs(np.abs(x) - 6.6); la = vo & (y > 3) & (y < 18.6); vak = la & (np.minimum(lx, 9) < 5.2) & (np.abs((y - 3) % 7.8 - 3.9) < 3.2); kn = la & (lx < .9) & (np.abs((y - 3) % 7.8 - 3.9) < .9); return li + .08 * vak, np.where(kn, ge, np.where(la & ~vak, ho + 3, np.where(bo & (z < -8.2), ho, v)))
    K.zet(KA, lambda p: mn(doos3(p, (0, 10.6, 0), (13.4, 9., 7.6), .5), doos3(p, (0, 20.4, 0), (14.6, 1.2, 8.6), .4)), 30, Mat(ho, 4, [.76, .50, .28]), kt, hoog=10)
    LA = (100., 0., -10.)
    pot(K, (LA[0], 21.6, LA[2]), [(3.2, 0), (4.0, 2.4), (3.0, 5.4), (1.3, 7), (1.1, 10)], Mat(te, 4, [.66, .42, .25]))
    pot(K, (LA[0], 29, LA[2]), [(7.0, 0), (4.2, 9.6), (3.4, 9.6)], Mat(ge, 2, [.42]), None, werp=False)
    pot(K, (111.5, 21.6, -9), [(2.6, 0), (4.4, 3.4), (4.0, 6.2), (2.0, 8.2), (2.6, 10.6)], Mat(kl, 4, [.66, .42, .25]), lambda p, nn, li, v: (li, np.where(np.abs(p[1] - 4.6) < .8, wa + (nn[0] > .2), v)))
    # tafeltje met een kom fruit en een kan
    X, Z = K.plek(93, 91); TA = (X, 0, Z)
    K.zet(TA, lambda p: np.min([staaf3(p, (np.cos(q) * 7, 0, np.sin(q) * 7), (np.cos(q) * 5, 9, np.sin(q) * 5), 1.1, 1.4) for q in (-2.45, -.55, 1.5)], 0), 14, Mat(ho + 1, 3, [.6, .34]), None, hoog=5)
    pot(K, (X, 9, Z), [(9.2, 0), (10.2, .8), (10.2, 2.2), (9.6, 2.8)], Mat(ho, 4, [.70, .46, .28]), lambda p, nn, li, v: (li - .24 * (np.hypot(p[0], p[2]) > 10.2) * (nn[1] > .6) * 0, np.where((nn[1] < .6), ho + 2 + (nn[0] > .3), v)))
    pot(K, (X + 3.0, 11.8, Z - 2.0), [(2.4, 0), (5.4, 2.6), (5.8, 3.8), (4.8, 3.8), (3, 2)], Mat(te, 4, [.62, .40, .24]))
    for x, y, z, kk in ((1.6, 4.4, .4, kl), (5.4, 4.4, -.6, ge), (3.4, 4.6, -4.2, kl)): K.zet((X + x - .6, 11.8 + y, Z + z), lambda p: bol3(p, (0, 0, 0), 2.2), 3, Mat(kk, 2 if kk == ge else 3, [.5] if kk == ge else [.64, .36]), None, werp=False)
    pot(K, (X - 5.6, 11.8, Z + 1.), [(2.4, 0), (3.4, 2.4), (2.9, 5.0), (1.7, 7), (2.3, 9)], Mat(wa, 4, [.7, .46, .28]), lambda p, nn, li, v: (li, np.where(np.abs(p[1] - 3) < .9, te + 1 + (nn[0] > .2), v)))
    # plant links vooraan, wolmand rechts vooraan
    X, Z = K.plek(224, 107)
    def mt(p, nn, li, v): rij = np.floor(p[1] / 1.3); return li - .20 * (rij % 2 == 1) * (nn[1] < .6), np.where((p[1] > 4.3) & (nn[1] < .8), ho + (nn[0] > .3), v)
    pot(K, (X, 0, Z), [(4.4, 0), (5.8, 2.4), (6.0, 4.4), (6.3, 5.2), (5.4, 5.4), (5, 4)], Mat(ho, 4, [.62, .40, .22]), mt, vlak=6)
    for x, y, z, kk in ((-2.4, 6.2, .6, kl), (2.6, 6.0, 1.4, te), (.5, 6.7, -2.2, wa)): K.zet((X + x, y, Z + z), lambda p: bol3(p, (0, 0, 0), 2.9), 5, Mat(kk, 4, [.68, .46, .28]), None, werp=False, vlak=8)
    # plank boven de bank met potten
    K.zet((0, 0, -100), lambda p: mn(doos3(p, (4.4, 32, 0), (4.4, 1.1, 21), .3), np.min([doos3(p, (2.2, 29, z), (2.2, 2.4, .9), .3) for z in (-15, 15)], 0)), 24, Mat(ho, 4, [.7, .46, .28]), None, hoog=32)
    pot(K, (4.6, 33.2, -112), [(2.6, 0), (4.0, 3.0), (3.6, 5.6), (1.8, 7.4), (2.4, 9.6)], Mat(te, 4, [.62, .40, .24])); pot(K, (4.6, 33.2, -101), [(2.2, 0), (3.6, 2.0), (3.8, 5), (3, 5)], Mat(kl, 4, [.62, .40, .24])); pot(K, (4.6, 33.2, -89), [(2.2, 0), (3.4, 2.4), (3.2, 6), (1.6, 8), (2, 10)], Mat(wa, 4, [.66, .42, .26]))
    r = reken(K.O, D, 400., sol); idn = r['idn']; P = K.kamer(r['p'].reshape(3, -1)).reshape(3, H, W); li = r['li']
    # wanden: licht pleisterwerk, een geschilderde lambrisering met trapjesrand
    RA, RB = idn == W_, idn == W_ + 1; ink = P[1] < 13
    for m, u in ((RA, -P[2]), (RB, P[0])):
        t = toon(li + (.24 if m is RA else .20), m, (.62, .40) if m is RA else (.60, .34), 60); b[m] = (wa + 1 + t)[m] if m is RB else (wa + 1 + mx(t, 1))[m]
        q = m & (P[1] < 12); t2 = toon(li + .20, q, (.60, .34), 60); b[q] = (kl + 1 + (t2 > 0) if m is RB else kl + 2 + 0 * t2)[q]
        for y_, h_, c in ((14.2, .9, kl + 1 if m is RB else kl + 2), (12, .8, te + 1 if m is RB else te + 2), (.9, .9, ho + 2)): b[m & (np.abs(P[1] - y_) < h_)] = c
    lp = K.scherm(LA[0], 33, 0); gl = RB & (np.hypot(xx - lp[0], (yy - lp[1]) * 1.05) < 25) & (P[1] > 13.6) & (b == wa + 1); b[gl] = gw
    # uitzicht door het raam
    gz = RA & (P[2] > z0) & (P[2] < z1) & (P[1] > y0) & (P[1] < y1); u = -P[2]; berg = 22 + 7 * np.abs(((u - 26) / 13) % 1 - .5) * 2 + .8 * np.sin(u * 1.1); b[gz] = lu; b[gz & (P[1] < 30 + .9 * np.sin(u * .5))] = lu + 1; bg = gz & (P[1] < berg); b[bg] = lu + 2; b[bg & (P[1] < berg - 2.5) & (((u - 26) / 13) % 1 > .5)] = lu + 3; b[bg & (P[1] > 26.5)] = wa + 1; b[gz & (P[1] < 20 + 1.2 * np.sin(u * .45 + 1))] = lu + 3
    # vloer: brede planken met verspringende koppen, licht door het raam, gloed voor de oven
    m = idn == -2; pl = np.floor(P[2] / 10.5); b[m] = L; zl = door_raam(P, norm(zw), [RM]) & m & (r['sch'] > .4); b[heel(zl, 20)] = vl + 2
    ov = np.array(K.scherm(OV[0] + 6, 0, OV[2] - 24)); gl = m & (np.hypot((xx - ov[0]) / 1.9, yy - ov[1]) < 9); b[gl] = vl + 3; b[gl & zl] = zg
    koppen = np.floor((P[0] + (pl * 37.7) % 61) / 61); kn = rand_(koppen, m, 1, 0) & (np.roll(pl, 1, 1) == pl) | rand_(koppen, m) & (np.roll(pl, 1, 0) == pl); b[rand_(pl, m) | heel(kn, 4)] = vl
    sc = m & (r['sch'] < .5); b[heel(sc, 10)] = vl + 1
    for p_ in (FOE, ME): vloerkleed(b, p_, (wa + 1, wa + 2, kl + 1, kl + 2, te + 1, ge + 1, kl + 3), vl + 1, k_)
    inkleur(b, r, D, k_, (W_, W_ + 1))
    # vuur in de oven
    vm = K.scherm(OV[0] + 1.2, 9, OV[2] - 11); X_, Y_ = int(round(vm[0])), int(round(vm[1])); mo = (np.abs(xx - X_) < 8) & (np.abs(yy - Y_ + 5) < 9) & (b == k_) & heel(b == k_, 25)
    hoog_ = (10.5, 9.2, 11., 9.6)[vuur]; hel = (.9, -.3, -1.1, .3)[vuur]; zy = (-3.4, 3.2, 3.4, -3.2)[vuur]
    for c, w, hh in ((vu, 4.4, 1.), (ge + 1, 3.3, .74), (ge, 2.0, .42)):
        y = Y_ - yy; sl = np.clip(y / (hoog_ * hh), 0, 1); b[mo & (y >= -1) & (sl < 1) & (np.abs(xx - X_ - hel * sl * 1.6) < w * np.sqrt(1 - sl) * (1 - .25 * sl) + .1)] = c
        if c != ge: h2 = hoog_ * hh * .66; s2 = np.clip(y / h2, 0, 1); b[mo & (y >= -1) & (s2 < 1) & (np.abs(xx - X_ - zy) < (1.7 if c == vu else .8) * (1 - s2) ** .6 + .1)] = c
    # hoeklijn van de kamer
    q = RA & np.roll(RB, -1, 1); b[q & (P[1] > 12)] = wa + 3
    ontstip(b); s.kaal = b.copy(); s.K = K; return s


def woonkamer():
    s = _woonkamer(); beelden(s, (104, 8, 24, 32), [_woonkamer(v) for v in (1, 2, 3)], 9); beelden(s, (64, 0, 40, 32), [_woonkamer(0, v) for v in (.5, 1., -.5)], 16, [0, 1, 2, 2, 1, 0, 3, 3]); s.paletten = PALET.get(s.naam); return s

# ================================================================ 2. cafe: een lange houten bar met een koperen espressomachine, hanglampen en ronde tafeltjes op een tegelvloer
def stoel(K, c, h, kl, zit, vlak=5):
    """gebogen cafestoel: vier dunne poten, een ronde zitting en een rugleuning van een boog met een dwarsplank; de rug staat aan de kant van -z"""
    hout = Mat(kl, 4, [.62, .42, .24]); g = K.groep()
    K.zet(c, lambda p: np.min([staaf3(p, (a * 4.6, 0, e * 4.6), (a * 3.4, 9, e * 3.4), .75, .9) for a in (-1, 1) for e in (-1, 1)], 0), 14, hout, None, h, g, hoog=5)
    def rug(p): y = p[1] - 9; w = p[2] + 4.4 + y * .14; R = np.hypot(p[0], mx(y - 9.5, 0)); return mx(mn(np.hypot(R - 4.9, w) - .85, mx(mx(np.abs(p[0]) - 4.9, np.abs(w) - .6), np.abs(y - 6.4) - 1.5)), -y) * .85
    K.zet(c, rug, 26, hout, None, h, g, hoog=14, vlak=8)
    K.zet(c, lambda p: om3(p, [(4.6, 8.6), (5.6, 9.4), (5.6, 10.6), (4.8, 11.4)]) * .9, 12, Mat(zit, 3, [.66, .38]), None, h, g + 5000, hoog=10)


def rondetafel(K, c, voet, blad, r_=9.5, hh=13.5):
    pot(K, c, [(5.0, 0), (4.6, 1.2), (1.6, 2.4), (1.1, 4), (1.1, hh)], Mat(voet, 4, [.62, .42, .26])); pot(K, (c[0], hh, c[2]), [(r_ - .6, 0), (r_, .7), (r_, 1.7), (r_ - .7, 2.3)], Mat(blad, 4, [.70, .46, .28]), lambda p, nn, li, v: (li, np.where(nn[1] < .5, blad + 2, v)))


def kopje(K, c, kl, koffie, q=1.):
    pot(K, c, [(3.6 * q, 0), (3.9 * q, .6), (3.4 * q, .9)], Mat(kl, 2, [.4]), vlak=12)
    pot(K, (c[0], c[1] + .8, c[2]), [(1.4 * q, 0), (2.3 * q, 1.2 * q), (2.4 * q, 2.9 * q), (2.2 * q, 3.1 * q)], Mat(kl, 3, [.56, .34]), lambda p, nn, li, v: (li, np.where((np.hypot(p[0], p[2]) < 1.9 * q) & (nn[1] > .6), koffie, np.where(nn[1] > .6, kl, v))), vlak=8)


def _cafe(damp=0):
    s = start('cafe', [(0, (238, 222, 190), (240, 186, 124), (146, 112, 116)), (111, (236, 220, 188), (238, 182, 122), (143, 110, 115))], [(182, 160, 142), (172, 108, 84), (84, 60, 86)])
    b = s.img; K = Kamer(200, 38, 1.18); D = K.D
    k_ = s.k([(44, 26, 44)], [(44, 18, 42)], [(20, 14, 36)])
    ma = kls(s, [(226, 134, 84), (174, 84, 60), (120, 52, 54), (78, 34, 48)], [(242, 134, 70), (186, 78, 54), (122, 44, 50), (74, 26, 44)], [(178, 98, 84), (124, 60, 72), (82, 38, 60), (48, 22, 46)])
    gr = kls(s, [(88, 158, 122), (58, 122, 104), (40, 88, 88)], [(108, 138, 86), (72, 104, 82), (46, 72, 74)], [(48, 84, 98), (34, 60, 84), (24, 40, 66)])
    cr = kls(s, [(255, 252, 238), (240, 226, 200), (208, 186, 168), (158, 134, 140)], [(255, 236, 190), (250, 204, 150), (212, 148, 116), (150, 92, 98)], [(236, 208, 186), (178, 146, 148), (124, 98, 120), (80, 60, 92)])
    ko = kls(s, [(255, 226, 140), (240, 164, 76), (186, 98, 56)], [(255, 230, 140), (246, 160, 68), (188, 86, 50)], [(255, 226, 146), (222, 142, 82), (142, 76, 74)])
    gd = s.k([(88, 158, 122), (88, 158, 122)], [(148, 154, 88), (200, 176, 94)], [(96, 104, 100), (166, 142, 100)])                                    # muur in het lamplicht: overdag gewoon lichte muur
    lu = s.k([(126, 200, 240), (214, 238, 244), (232, 196, 150), (190, 128, 104)], [(240, 122, 110), (255, 200, 126), (186, 104, 112), (122, 64, 98)], [(20, 24, 72), (44, 50, 112), (72, 62, 112), (46, 38, 82)])
    vl = s.k([(214, 194, 164), (182, 160, 142)], [(214, 146, 98), (172, 108, 84)], [(112, 84, 102), (84, 60, 86)])     # voeg, schaduw
    zon = np.array([-.42, .66, -.62]); zon /= np.linalg.norm(zon); W_ = K.wanden(Mat(gr, 3, [.6, .3]))
    # bar
    Z0, Z1 = -30., -215.; zm, hz = (Z0 + Z1) / 2, (Z0 - Z1) / 2; BX = 21.
    HB = 15.5
    def bt(p, nn, li, v):
        x, y, z = p; vo = nn[0] > .6; u = (z + 400) % 17 - 8.5; yv = y - 8.2; vak = vo & (np.abs(u) < 6.0) & (np.abs(yv) < 4.4); lijst = vo & ~vak & (np.abs(u) < 7.) & (np.abs(yv) < 5.4)
        return li, np.where(vak, np.where(-u * .5 + yv > 3.0, ma, ma + 1), np.where(lijst, np.where((u > 6.) | (yv < -4.4), ma + 1, ma + 3), np.where(vo, np.where(y < 2.2, ma + 3, ma + 2), v)))
    K.zet((BX, 0, zm), lambda p: doos3(p, (0, HB / 2 - .5, 0), (7, HB / 2 - .5, hz), .4), hz + 12, Mat(ma, 4, [.66, .42, .24]), bt, hoog=8, vlak=4)
    K.zet((BX, 0, zm), lambda p: doos3(p, (0.6, HB, 0), (9.4, 1.4, hz + 1.5), .9), hz + 14, Mat(cr, 2, [.55]), lambda p, nn, li, v: (li, np.where(nn[1] < .5, cr + 2, v)), hoog=HB, vlak=24)
    K.zet((BX, 0, zm), lambda p: staaf3(p, (10.4, 3.6, -hz), (10.4, 3.6, hz), .8), hz + 14, Mat(ko, 3, [.6, .4]), lambda p, nn, li, v: (li, np.where(nn[1] > .3, ko + 1, ko + 2)), hoog=4)
    # twee planken met flessen, potten en kopjes
    for y, a_, e_ in ((25., -40, -98), (25., -146, -230)): K.zet((0, 0, (a_ + e_) / 2), lambda p, y=y, hz=(a_ - e_) / 2: doos3(p, (4, y, 0), (4, .9, hz), .3), 60, Mat(ma, 4, [.66, .42, .24]), None, hoog=y)
    fles = lambda q, h_: [(2.0 * q, 0), (2.2 * q, 1), (2.2 * q, h_ * .55), (.9 * q, h_ * .74), (.9 * q, h_), (1.1 * q, h_)]; blik = lambda q, h_: [(2.6 * q, 0), (2.8 * q, .6), (2.8 * q, h_ - 1.4), (2.2 * q, h_)]
    rij = ((-46, fles, 1.1, 10., gr), (-53, fles, 1.1, 9.2, ko), (-63, blik, 1.2, 7.4, cr), (-72, blik, 1.2, 6.4, ma), (-82, fles, 1.1, 9.8, ma), (-152, fles, 1.1, 9.4, ko), (-159, fles, 1.1, 10., gr), (-170, blik, 1.2, 7.4, cr), (-179, blik, 1.2, 6.6, ko), (-190, fles, 1.1, 9.8, ma))
    for z, vorm, q, h_, kk in rij: pot(K, (4, 25.9, z), vorm(q, h_), Mat(kk, 4 if kk in (ma, cr) else 3, [.62, .42, .26] if kk in (ma, cr) else [.56, .34]), (lambda p, nn, li, v, kk=kk: (li, np.where(np.abs(p[1] - 3.4) < 1.1, cr + 1 + (nn[2] > .2), v))) if kk != cr else (lambda p, nn, li, v: (li, np.where(np.abs(p[1] - 3.4) < 1.1, ma + 1 + (nn[2] > .2), v))))
    # espressomachine: liggende koperen ketel met messing banden op een chromen onderstel, een tapkraan en een kop eronder
    EX = K.plek(128, 41, HB + 1)[1]; E_ = (BX + .4, HB + 1.4, EX); g = K.groep(); EL = 10.5
    K.zet(E_, lambda p: doos3(p, (0, 1.2, 0), (7.4, 1.2, EL + 1), .5), 18, Mat(cr, 4, [.68, .46, .3]), None, 0, g, hoog=1, vlak=8)
    K.zet(E_, lambda p: doos3(p, (-2.4, 4.4, 0), (3.6, 2.6, EL - .6), .3), 18, Mat(ma, 4, [.9, .66, .4]), lambda p, nn, li, v: (li, np.where(nn[0] > .6, ma + 3, v)), 0, g, hoog=5, vlak=8)
    def ketel(p): R = np.hypot(p[0], p[1] - 11.); u = np.abs(p[2]); return np.minimum(mx(R - 5.2, mx(u - EL, (R + (u - EL) * 1.6) - 5.2)), mx(R - 5.8, np.abs(u - 6.2) - .9)) * .9
    K.zet(E_, ketel, 20, Mat(ma, 3, [.56, .34]), lambda p, nn, li, v: (li + .02, np.where((np.hypot(p[0], p[1] - 11.) > 5.3) & (np.abs(np.abs(p[2]) - 6.2) < 1.), ko + (li < .7) + (li < .4), v)), 0, None, hoog=12, vlak=10)
    K.zet(E_, lambda p: staaf3(p, (4.4, 7.6, 2.5), (4.4, 5.2, 2.5), 1.2), 14, Mat(cr, 4, [.62, .42, .3]), None, hoog=7); pot(K, (E_[0] + 4.6, HB + 3.8, E_[2] + 2.5), [(1.3, 0), (2.0, 1.2), (2.1, 2.4)], Mat(gr, 3, [.6, .4]))
    pot(K, (E_[0], HB + 1.4 + 15.8, E_[2] - 2.5), [(1.6, 0), (1.6, 1.4), (.9, 2.2), (.9, 3.2)], Mat(cr, 4, [.66, .44, .3]))
    # stolp met gebak en een stapel schoteltjes
    CX = K.plek(92, 44, HB + 1)[1]
    pot(K, (BX, HB + 1.4, CX), [(3, 0), (1.4, 1), (1.4, 3), (7.0, 4), (7.0, 5)], Mat(cr, 4, [.68, .46, .3]))
    pot(K, (BX, HB + 6.4, CX), [(5.4, 0), (5.6, 3.6), (4.8, 4.6)], Mat(ma, 4, [.72, .5, .3]), lambda p, nn, li, v: (li, np.where((nn[1] > .5) | (p[1] > 3.4 + .8 * np.sin(np.arctan2(p[2], p[0]) * 7)), cr + (li < .5), v)))
    K.zet((BX, HB + 11.6, CX), lambda p: bol3(p, (0, .6, 0), 1.3), 3, Mat(ma, 4), lambda p, nn, li, v: (li, np.full(len(li), ma + 1)))
    # hanglampen boven de bar
    LP = []
    for x, y_ in ((64, 12), (178, 11)):
        z = K.plek(x, 50, 0)[1]
        for _ in range(8): h_ = K.eh / K.q - (y_ - K.O.yh) * K.wereld(BX + 3, 0, z)[2] / K.O.f / K.q; z = K.plek(x, y_, h_)[1]
        LP.append((x, y_, z, h_)); g = K.groep()
        K.zet((BX + 3, h_, z), lambda p: staaf3(p, (0, 6, 0), (0, 40, 0), .5), 60, Mat(k_, 1, []), None, werp=False, rand=False)
        pot(K, (BX + 3, h_, z), [(6.4, 0), (5.6, 2.8), (2.2, 5.4), (1.4, 7.0)], Mat(gr, 3, [.62, .40]), lambda p, nn, li, v: (li, np.where(p[1] < 1.1, ko + 1, v)), werp=False); K.zet((BX + 3, h_ - .8, z), lambda p: bol3(p, (0, 0, 0), 2.8), 4, Mat(ko, 1, []), None, werp=False, rand=False)
    # raam in de rechterwand met uitzicht op straat
    RM = (12., 46., 14., 40.); x0, x1, y0, y1 = RM; xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    K.zet((xm, 0, 0), lambda p: mx(doos3(p, (0, ym, 0), ((x1 - x0) / 2 + 2.6, (y1 - y0) / 2 + 2.4, 2.2), .3), -doos3(p, (0, ym, 0), ((x1 - x0) / 2, (y1 - y0) / 2, 9), .1)), 32, Mat(ma, 4, [.66, .42, .24]), lambda p, nn, li, v: (li + .16, v), hoog=ym, werp=False)
    K.zet((xm, 0, 0), lambda p: mn(doos3(p, (0, ym, -.7), (.9, (y1 - y0) / 2, .7), .1), doos3(p, (0, ym + 5, -.7), ((x1 - x0) / 2, .8, .7), .1)), 32, Mat(ma, 4, [.66, .42, .24]), lambda p, nn, li, v: (li + .16, v), hoog=ym, rand=False, werp=False)
    K.zet((xm, 0, 0), lambda p: doos3(p, (0, y0 - 3, -2.6), ((x1 - x0) / 2 + 4, 1., 3), .3), 30, Mat(ma, 4, [.66, .42, .24]), None, hoog=y0, werp=False)
    # tafeltjes met stoelen
    def zitje(sx, sy, hs):
        X, Z = K.plek(sx, sy); rondetafel(K, (X, 0, Z), ma, cr)
        for h_, d in hs: h = h_ - K.a; q = np.array([np.sin(h_), np.cos(h_)]); w = K.wereld(X, 0, Z); cs, sn = np.cos(K.a), np.sin(K.a); dx, dz = -q[0] * d, -q[1] * d; stoel(K, (X + dx * cs - dz * sn, 0, Z + dx * sn + dz * cs), h, ma, gr)
        return X, Z
    X, Z = zitje(16, 88, ((-2.75, 15.), )); kopje(K, (X - 2, 15.8, Z + 1), gr, ma + 3, 1.3)
    # krukken met een ronde zitting: twee aan de bar, een vooraan
    for x, y in ((84, 72), (108, 69), (226, 111)):
        X, Z = K.plek(x, y); pot(K, (X, 0, Z), [(4.2, 0), (4.0, .7), (1.6, 1.5), (1.1, 2.6), (1.1, 8)], Mat(ko, 3, [.80, .50])); pot(K, (X, 8.4, Z), [(4.0, 0), (4.8, .9), (4.8, 2.4), (3.8, 3.2)], Mat(gr, 3, [.66, .40]), vlak=8)
    r = reken(K.O, D, 400., zon); idn = r['idn']; P = K.kamer(r['p'].reshape(3, -1)).reshape(3, H, W); li = r['li']; RA, RB = idn == W_, idn == W_ + 1
    # wanden
    for m, u, d_ in ((RA, -P[2], .26), (RB, P[0], .10)):
        t = toon(li + d_, m, (.56,), 60) + (m is RB); b[m] = (gr + mn(t, 2))[m]
        q = m & (P[1] < 16); b[q] = ma + 2; b[q & (np.abs(u % 12 - 6) < 4.2) & (P[1] < 13) & (P[1] > 3)] = ma + 1 + (m is RB); b[m & (np.abs(P[1] - 16) < 1.)] = ko + 1 + (m is RB)
    for a_, h0, e_, c in ((1.0, 6, 25, gd), (.55, 3, 18, gd + 1)):
        for x, y, *_ in LP: b[RA & (np.abs(xx - x + 1) < h0 + (yy - y + 1) * a_) & (yy > y - 2) & (np.hypot((xx - x + 1) / (h0 + e_ * a_), (yy - y) / e_) < 1) & np.isin(b, (gr, gr + 1, gd))] = c
    # straat achter het raam: lucht en twee huizen in licht en schaduw
    gz = RB & (P[0] > x0) & (P[0] < x1) & (P[1] > y0) & (P[1] < y1); u = P[0]; b[gz] = lu; b[gz & (P[1] < 33)] = lu + 1; dk = np.where(u < 24, 29 + .2 * (u - 12), np.where(u < 36, 34, 26)); h = gz & (P[1] < dk); b[h] = lu + 2; b[h & ((u > 32) & (u < 36) | (u > 20) & (u < 24) | (u > 43))] = lu + 3; b[h & (P[1] > dk - 1.6)] = lu + 3
    for a_, c_ in ((15.5, 22), (28, 27), (28, 19), (39.5, 19)): b[h & (np.abs(u - a_) < 1.9) & (np.abs(P[1] - c_) < 1.9)] = ko
    # tegelvloer: grote lichte tegels met kleine groene ruitjes op de hoeken
    m = idn == -2; b[m] = L; tx, tz = P[0] / 17, P[2] / 17; b[rand_(np.floor(tx), m) | rand_(np.floor(tz), m, 1, 0) | rand_(np.floor(tz), m)] = vl
    ru = m & (np.abs((tx + .5) % 1 - .5) + np.abs((tz + .5) % 1 - .5) < .20); sc = heel(m & (r['sch'] < .5), 12); sc = m & ~heel(m & ~sc, 14); b[sc] = vl + 1; b[ru] = gr; b[ru & sc] = gr + 1
    podium_hout(b, (ma, ma + 1, ma + 2, ma + 3), ko, vl + 1)
    inkleur(b, r, D, k_, (W_, W_ + 1))
    b[RA & np.roll(RB, -1, 1)] = gr + 2
    # stoom uit het pijpje van de machine
    sx, sy = K.scherm(E_[0], E_[1] + 19.2, E_[2] - 2.5); stoom(b, int(sx), int(sy) - 1, damp, (cr, cr + 1), np.isin(b, (gr, gr + 1, gr + 2, gd, gd + 1)), 6, 16)
    ontstip(b); s.kaal = b.copy(); s.K = K; return s


def stoom(b, x, y, fase, c, plek, n=4, hoog=20):
    """een sliert stoom die kronkelend opstijgt, onderin smal, in het midden breed en bovenin in losse pluimen oplost; een ronde duurt n standen"""
    ph = fase / n * 2 * np.pi; u = np.clip((y - yy) / hoog, 0, 1); X = x + (.5 + 2.6 * u) * np.sin(u * 8.5 - ph); br = .7 + 1.7 * np.sin(np.pi * np.clip(u * 1.02, 0, 1)) ** .8; gat = np.sin(u * 8.5 * 1.0 - ph + 1.2) < 2.4 - 2.9 * u
    m = (yy <= y) & (yy > y - hoog) & (np.abs(xx - X) < br) & gat & plek; b[m] = c[0]; b[m & (xx - X > br * .25)] = c[1]


def podium_hout(b, ho, ko, sch):
    """laag rond podium van planken met een koperen rand"""
    for i, p in enumerate((FOE, ME)):
        f = schijf(p); m = f < 1; la = lambda k: np.concatenate([np.zeros((k, W), bool), m[:H - k]]); al = m.copy()
        for k in range(1, 6): al |= la(k)
        q = la(8) | la(7) | np.roll(la(6), 2, 1); b[q & ~al] = sch; z = al & ~m; u = dx_(p[0]) / p[2]; b[z] = np.where(u < -.25, ho[1], np.where(u < .5, ho[2], ho[3]))[z]; b[z & (la(1) | la(2))] = np.where(u < .3, ko + 1, ko + 2)[z & (la(1) | la(2))]
        b[m] = ho[1]; v_ = yy - p[1] + dx_(p[0]) * .085 + 90; pl = np.floor((v_ + (v_ - 90) ** 2 * .012) / 5.2); mm = m & (f < .93); b[rand_(pl, mm)] = ho[2]; g = m & (f > .92); b[g] = ko + 1; b[g & (dx_(p[0]) < 0) & (yy < p[1])] = ko; b[m & (f <= .92) & (f > .87) & (yy < p[1])] = ho[2]


def cafe():
    s = _cafe(); beelden(s, (88, 0, 32, 32), [_cafe(v) for v in range(1, 6)], 9); s.paletten = PALET.get(s.naam); return s

# ================================================================ 3. kabelstation: de rode cabine hangt in de open poort boven de stad, het grote kabelwiel zit in een nis in de muur
def _kabelstation(zwaai=0.):
    s = start('kabelstation', [(0, (70, 150, 220), (92, 58, 138), (10, 14, 52)), (18, (134, 200, 238), (216, 96, 124), (24, 34, 92)), (34, (206, 234, 244), (255, 176, 120), (50, 62, 132)), (60, (232, 240, 238), (255, 216, 150), (70, 80, 150)), (111, (232, 240, 238), (255, 216, 150), (70, 80, 150))], [(120, 128, 152), (122, 82, 112), (40, 42, 84)])
    b = s.img; K = Kamer(178, 36, .92); D = K.D
    k_ = s.k([(38, 34, 62)], [(44, 24, 54)], [(14, 14, 40)])
    st = kls(s, [(252, 252, 250), (216, 222, 232), (166, 176, 202), (112, 118, 158)], [(255, 232, 198), (236, 184, 164), (182, 130, 142), (118, 82, 118)], [(176, 188, 226), (122, 132, 182), (82, 90, 142), (50, 54, 102)])
    rd = kls(s, [(255, 132, 104), (222, 58, 66), (138, 36, 66)], [(255, 136, 88), (220, 50, 62), (126, 26, 62)], [(206, 88, 110), (142, 44, 88), (78, 24, 70)])
    ge = kls(s, [(255, 226, 104), (236, 168, 60), (176, 106, 62)], [(255, 222, 108), (240, 150, 58), (172, 84, 66)], [(214, 176, 120), (152, 108, 104), (92, 62, 90)])
    bt = kls(s, [(200, 206, 214), (178, 186, 200), (140, 150, 176)], [(232, 172, 146), (206, 144, 134), (158, 104, 122)], [(96, 104, 148), (80, 88, 134), (56, 62, 108)])       # beton: vlak, voeg, schaduw
    zl = s.k([(232, 230, 216)], [(255, 206, 142)], [(128, 142, 190)])                                 # zonvlek op het beton
    or_ = kls(s, [(244, 160, 104), (206, 106, 76), (142, 68, 72)], [(255, 150, 92), (208, 84, 76), (132, 48, 76)], [(122, 92, 138), (82, 62, 116), (50, 40, 88)])
    gn = kls(s, [(150, 180, 92), (92, 134, 80)], [(206, 152, 84), (142, 100, 76)], [(62, 92, 112), (40, 62, 92)])
    gl = kls(s, [(150, 216, 242), (82, 142, 192)], [(255, 226, 150), (236, 142, 104)], [(255, 232, 150), (226, 160, 96)])
    zw = (-.74, .52, -.36); sol = zonrichting(K, (-.50, .66, -.56)); PO = (-260., -16., 0., 47.); PI = (-107., -97.)
    # muren: de linkerwand is dik en heeft een grote poort
    def muur(p): x, y, z = K.kamer(p) if p.ndim == 2 else p; return mx(doos3((x, y, z), (-4, 60, -120), (4, 80, 160), .2), -doos3((x, y, z), (-4, (PO[3] - 30) / 2, (PO[0] + PO[1]) / 2), (20, (PO[3] + 30) / 2, (PO[1] - PO[0]) / 2), 6.)) * K.q
    def pijler(p): x, y, z = K.kamer(p); return doos3((x, y, z), (-3.5, 60, (PI[0] + PI[1]) / 2), (4, 80, (PI[1] - PI[0]) / 2), .4) * K.q
    D.append(Ding(muur, (0, 0, 0), 1e6, Mat(st, 4, [.70, .46, .26]), rand=False, groep=-10, werp=False)); D[-1].vlak = 40; D.append(Ding(lambda p: mx(-K.kamer(p)[2], -K.kamer(p)[0] - 8) * K.q, (0, 0, 0), 1e6, Mat(st, 4), rand=False, groep=-11, werp=False)); D[-1].vlak = 40
    D.append(Ding(pijler, (0, 0, 0), 1e6, Mat(st, 4, [.62, .44, .28]), rand=True, groep=-12, werp=False)); D[-1].vlak = 30
    # cabine aan de kabel
    zc = -58.; CB = (17., 0., zc); hk = 37.; cs, sn = np.cos(zwaai), np.sin(zwaai)
    def dr(p): y = p[1] - hk; return np.stack([p[0], hk + p[2] * sn + y * cs, p[2] * cs - y * sn])
    def cab(p): x, y, z = dr(p); return doos3((x, y, z), (0, 15, 0), (9.6 - .012 * (y - 14) ** 2, 12, 13.2 - .012 * (y - 14) ** 2), 4.2) * .9
    def ct(p, nn, li, v):
        x, y, z = dr(p); bo = nn[1] > .6; vo = nn[0] > .6; li_ = nn[2] < -.6; u = np.where(vo, z, x); br = np.where(vo, 10.4, 6.6); ru = (y > 14.5) & (y < 23.4) & (np.abs(u) < br) & ~bo & (np.abs(u) > .8 * vo); v = np.where(ru, np.where(u * np.where(vo, -.7, .7) + 1 < y - 19, gl, gl + 1), v); v = np.where(ru & ((y > 22.3) | (np.abs(np.abs(u) - .8 * vo) < .0)), k_, v)
        v = np.where(~ru & ~bo & (y > 10.4) & (y < 12.8), np.where(vo | li_, st, st + 2), v); v = np.where(vo & (np.abs(np.abs(z) - 0) < .55) & (y > 4), rd + 2, v); return li + .05, v
    g = K.groep(); K.zet(CB, cab, 22, Mat(rd, 3, [.50, .30]), ct, 0, g, hoog=15, vlak=6)
    K.zet(CB, lambda p: doos3(dr(p), (0, 2.4, 0), (8.0, 1.6, 11.4), .8), 18, Mat(st + 1, 3, [.6, .4]), None, hoog=3)
    K.zet(CB, lambda p: doos3(dr(p), (0, 27.4, 0), (5.4, 1.2, 8.2), .8), 18, Mat(st, 4, [.7, .46, .28]), None, hoog=28)
    K.zet(CB, lambda p: mn(staaf3(dr(p), (0, 28, 0), (0, 36, 0), 1.5), doos3(dr(p), (0, 36.6, 0), (3.6, 1.3, 1.5), .4)), 40, Mat(st, 4, [.66, .44, .28]), None, hoog=40, werp=False)
    # kabelwiel in een nis van de rechterwand
    WX, WY, WR = 43., 23.5, 14.
    K.zet((WX, 0, 0), lambda p: mx(doos3(p, (0, WY, -2.5), (WR + 5.5, WR + 5.5, 3), .8), -doos3(p, (0, WY, -5), (WR + 2.6, WR + 2.6, 4.4), .6)), 40, Mat(bt, 3, [.60, .40]), lambda p, nn, li, v: (li + .12, np.where((np.abs(p[0]) < WR + 2.6) & (np.abs(p[1] - WY) < WR + 2.6) & (p[2] > -1.2), st + 3, v)), hoog=WY, werp=False, vlak=10)
    def wiel(p): x, y, z = p; y = y - WY; R = np.hypot(x, y); w = z + 5.5; rim = np.hypot(R - WR + 1.6, w) - 2.0; groef = np.hypot(R - WR - .6, w) - 1.0; h = np.arctan2(y, x); q = (h + .3 + np.pi / 6) % (np.pi / 3) - np.pi / 6; sp = mx(np.hypot(R * np.sin(q), w) - 1.35, R - WR + 1); return mn(mx(rim, -groef), sp) * .85
    K.zet((WX, 0, 0), wiel, 40, Mat(rd, 3, [.52, .30]), lambda p, nn, li, v: (li, v), hoog=WY, vlak=4)
    K.zet((WX, 0, 0), lambda p: mn(mx(np.hypot(p[0], p[1] - WY) - 4.2, np.abs(p[2] + 6) - 2.8), mx(np.hypot(p[0], p[1] - WY) - 2., np.abs(p[2] + 8) - 2.8)) * .9, 40, Mat(st, 4, [.62, .42, .28]), None, hoog=WY)
    r0 = None; D0 = len(D)
    # hek langs de open rand: rode stijlen met een ronde leuning
    def hek(z0, z1, n):
        g = K.groep(); zs = np.linspace(z0, z1, n)
        K.zet((4, 0, 0), lambda p: np.min([staaf3(p, (0, 0, z), (0, 13.5, z), 1.0) for z in zs] + [staaf3(p, (0, 13.6, z0), (0, 13.6, z1), 1.2)], 0), 160, Mat(rd, 3, [.52, .30]), None, 0, g, hoog=7, vlak=3)
        for z in zs: pot(K, (4, 0, z), [(2.0, 0), (2.0, 1), (1.2, 1.6)], Mat(st, 4, [.6, .42, .28]))
    hek(-79, -94, 2); hek(-111, -156, 4)
    # bank links vooraan, met de rug naar de rand
    X, Z = K.plek(13, 99); bh = -np.pi / 2 + .22; g = K.groep(); hout = Mat(or_, 3, [.60, .40]); bl = 12.
    for x in (-bl + 3, bl - 3): K.zet((X, 0, Z), lambda p, x=x: mn(doos3(p, (x, 3., 0), (.9, 3., 3.6), .4), doos3(p, (x, 7, 3.4), (.9, 7., .9), .4)), 20, Mat(st + 1, 3, [.6, .4]), None, bh, g, hoog=6)
    K.zet((X, 0, Z), lambda p: np.min([doos3(p, (0, 6.4, w), (bl, .9, 1.45), .4) for w in (-3, .2)], 0), 18, hout, None, bh, hoog=6); K.zet((X, 0, Z), lambda p: np.min([doos3(p, (0, y, 2.6), (bl, 1.4, .8), .4) for y in (10, 13.8)], 0), 20, hout, None, bh, hoog=12)
    # bagage rechts vooraan: een koffer en een geweven draagdoek met een knoop
    X, Z = K.plek(228, 108); bh = -K.a + .34
    def kf(p, nn, li, v): bo, vo, re, l_ = zijden(nn); rm = np.abs(np.abs(p[0]) - 3.4) < .75; return li, np.where(rm, ge + (li < .5), np.where((np.abs(p[1] - 5.2) < .4) & ~bo, or_ + 2, v))
    g = K.groep(); K.zet((X, 0, Z), lambda p: doos3(p, (0, 3.8, 0), (6., 3.8, 3.1), .9), 14, Mat(or_, 3, [.60, .34]), kf, bh, g, hoog=4, vlak=6); K.zet((X, 0, Z), lambda p: mx(np.abs(np.hypot(p[0], (p[1] - 7.4) * 1.2) - 1.7), np.abs(p[2]) - .5) - .45, 12, Mat(st + 2, 2, [.5]), None, bh, g + 5000, hoog=7)
    X, Z = K.plek(203, 107)
    def dk(p, nn, li, v): u = p[1] * 1.25 + .3 * p[0] + .3 * np.sin(p[0] * .8); b_ = np.floor((u + 20) / 2.1).astype(int) % 5; return li, np.where(p[1] > 7.2, v, np.array([rd + 1, ge, gn + 1, ge, rd + 1])[b_] + np.array([1, 1, 0, 1, 1])[b_] * (li < .46))
    def dv(p): return smin(smin(ei3(p, (0, 3.6, 0), (5.8, 4.1, 4.6)), staaf3(p, (0, 7.2, 0), (-3.2, 9.8, 0), 1.0, .7), 1.4), staaf3(p, (0, 7.2, 0), (3.2, 9.6, -.4), 1.0, .7), 1.4)
    K.zet((X, 0, Z), dv, 12, Mat(rd, 3, [.60, .36]), dk, bh, hoog=5, vlak=4)
    # bedieningskast met drie hendels tegen de achterwand
    KA = (13.5, 0, -8.)
    def ks(p, nn, li, v): bo, vo, re, l_ = zijden(nn); return li, np.where(vo & (np.abs(p[0]) < 4.2) & (p[1] > 3.) & (p[1] < 9.6), ge + 1 + ((p[1] > 8.6) | (p[0] < -3.2)), np.where(vo, ge, v))
    K.zet(KA, lambda p: doos3(p, (0, 6.2, 0), (6.8, 6.2, 5.0), .5), 16, Mat(ge, 3, [.60, .36]), ks, 0, hoog=7, vlak=8)
    K.zet(KA, lambda p: doos3(p, (0, 13.4, 0), (7.6, 1.2, 5.8), .4), 18, Mat(st, 4, [.70, .46, .28]), None, 0, hoog=13, vlak=8)
    for x, a_ in ((-3.6, -2.4), (3.6, 2.2)): g = K.groep(); K.zet(KA, lambda p, x=x, a_=a_: staaf3(p, (x, 14, 0), (x + a_, 22.5, 0), 1.0), 24, Mat(st + 2, 2, [.4]), None, 0, g, hoog=18, vlak=2); K.zet(KA, lambda p, x=x, a_=a_: bol3(p, (x + a_, 23.4, 0), 2.1), 24, Mat(rd, 3, [.6, .3]), None, 0, g, hoog=20, vlak=2)
    r = reken(K.O, D, 500., sol); idn = r['idn']; P = K.kamer(r['p'].reshape(3, -1)).reshape(3, H, W); li = r['li']; buiten = (idn < 0) & (P[0] < -.2) | (idn == 1) & (P[0] < 0) | (idn == -1)
    LW_, RW_ = idn == 0, (idn == 1) & ~buiten; buiten = buiten & (idn != 0) & (idn != 2); m = (idn == -2) & ~buiten
    # vloer: grote betonplaten, zon door de poort, gele strepen langs de rand
    t_ = P[0] / -norm(zw)[0]; y_, z_ = P[1] + t_ * norm(zw)[1], P[2] + t_ * norm(zw)[2]; zn = heel(m & (y_ < PO[3]) & (z_ > PO[0]) & (z_ < PO[1]) & ((z_ < PI[0]) | (z_ > PI[1])) & (r['sch'] > .4), 20); sc = heel(m & (r['sch'] < .5), 14); sc = m & ~heel(m & ~sc, 14)
    b[m] = bt; b[zn & ~sc] = zl; px, pz = np.floor(P[0] / 34 + .25), np.floor(P[2] / 34); nd = rand_(px, m) | rand_(px, m, 1, 0) | rand_(pz, m) | rand_(pz, m, 1, 0); b[nd] = bt + 1; b[sc] = bt + 2
    gs = m & (P[0] > 8.5) & (P[0] < 11.5); b[gs] = np.where(sc, ge + 1, ge)[gs]
    # muren
    f = LW_; t2 = toon(li + .16, f, (.60, .40), 40); b[f] = (st + t2)[f]; fr = f & (r['n'][0] * np.cos(K.a) - r['n'][2] * np.sin(K.a) < .5); b[fr] = np.where(P[2] < -100, st + 1, st + 2)[fr]
    f = RW_; t2 = toon(li + .10, f, (.50, .30), 60); b[f] = (st + 1 + mn(t2, 1))[f]; q = f & (P[1] < 13) & (P[1] > 4.4); b[q] = np.where(t2 > 0, rd + 2, rd + 1)[q]; b[f & (np.abs(P[1] - 13.5) < .9)] = st; b[f & (P[1] <= 4.4)] = st + 3
    vg = np.floor((P[0] + 10) / 30); b[rand_(vg, f & (P[1] > 14.4), 1, 0)] = st + 2; b[rand_(np.floor((P[1] + 4) / 22), f & (P[1] > 16))] = st + 2
    dal(s, b, buiten, (st, rd, ge, or_, gn, gl, k_), sol)
    # de kabel: van het wiel over de cabine en omhoog naar buiten
    c0, c1 = K.scherm(17, 37.6, zc), K.scherm(-260, 128, zc); c2 = K.scherm(WX - 6, WY + WR - .5, -7)
    for a_, z_ in ((c1, c0), (c0, c2)): q = lijn(boog([a_, ((a_[0] + z_[0]) / 2, (a_[1] + z_[1]) / 2 + .8), z_], 20)); b[q] = k_; q2 = np.roll(q, -1, 0) & ~q; q2[-1] = False; b[q2] = st + 1
    betonplaat(b, (st, st + 1, bt, bt + 1, bt + 2), ge, k_, bt + 2)
    inkleur(b, r, D, k_, (0, 1))
    b[LW_ & np.roll(RW_, -1, 1)] = st + 3; q = buiten & (np.roll(LW_, 1, 1) | np.roll(LW_, -1, 1) | np.roll(LW_, 1, 0)); q[0] = False; b[q] = k_
    ontstip(b); hemellicht(s, ((112, 10, 6), (111, 14, 7), (110, 11, 6)), (st, ge), (st, st + 1), 40, ((66, 4), (74, 11), (88, 6), (116, 3), (20, 7), (36, 4), (44, 12), (8, 12)))
    s.kaal = b.copy(); s.K = K; s.bui = buiten; return s


def dal(s, b, plek, kl, sol):
    """uitzicht vanaf de rand van de kloof: besneeuwde bergen, een rustige groene helling en twee grote huizen, als volume doorgerekend"""
    st, rd, ge, or_, gn, gl, k_ = kl; O = Oog(9., 8., 250.); B = []; b[plek] = L; X = KOL
    top = 24 + 9 * np.abs(((X - 8) / 52) % 1 - .5) * 2 + 1.6 * np.sin(X * .19) + .6 * np.sin(X * .43 + 1); fl = ((X - 8 + 3 * np.sin(yy * .5)) / 52) % 1 > .5; m = plek & (yy > top); b[m] = np.where(fl, st + 2, st + 3)[m]; sn = m & (yy < 28.5 + 2.2 * np.sin(X * .30)); b[sn] = np.where(fl, st, st + 1)[sn]
    b[plek & (yy > 37 + 2.4 * np.sin(X * .055 + 2.2))] = gn; b[plek & (yy > 53 - .10 * X + 1.6 * np.sin(X * .09))] = gn + 1
    for i, (x, y, w, h, kk) in enumerate(HUIZEN):
        z = O.f * O.eh / (y - O.yh); q = z / O.f; c = np.array([(x - O.cx) * q, 0., z]); a = .62
        def f(p, c=c, q=q, w=w, h=h): u = draai(p, c, a) / q; return mn(doos3(u, (0, h / 2, 0), (w, h / 2, w * .8), .2), mx(mx(np.abs(u[2]) * .62 + (u[1] - h) - 5.2, -(np.abs(u[2]) * .62 + (u[1] - h) - 3.4)) * .8, mx(np.abs(u[0]) - w - 1., h - 2 - u[1]))) * q
        def tx(p, n, li, c=c, q=q, w=w, h=h, kk=kk):
            u = draai(p, c, a) / q; cs, sn_ = np.cos(a), np.sin(a); nx, nz = n[0] * cs - n[2] * sn_, n[0] * sn_ + n[2] * cs; vo = (nz < -.6) & (n[1] < .4); re = np.abs(nx) > .6; dak = np.abs(u[2]) * .62 + (u[1] - h) > 3.2; k0, k1 = {'g': (ge, ge + 1), 'w': (st, st + 2)}[kk]; v = np.where(dak, np.where((n[1] > .4) & (nz < 0), or_ + 1, or_ + 2), np.where(vo, k0, k1))
            i = vo & ~dak & (np.abs(u[0] + w * .1) < 1.9) & (np.abs(u[1] - h * .66) < 2.1); return li, np.where(i, gl + 1, v)
        B.append(Ding(f, c + (0, h * q / 2, 0), (w + h) * q * 1.4, Mat(st, 4, tex=tx), groep=i))
    r = reken(O, B, 200., sol); i_ = np.where(plek, b, 0); d = i_.copy(); zet(d, r, B, k_, 3); q = plek & (d != i_); b[q] = d[q]


KOL = np.tile((np.arange(W) + 8) % W - 8, (H, 1)) * 1.
HUIZEN = [(17, 54, 9.5, 15.5, 'w'), (58, 48, 8.5, 14.5, 'g')]


def betonplaat(b, c, ge, k_, sch):
    """ronde betonnen plaat met een stootrand van gele en donkere vakken"""
    for p in (FOE, ME):
        f = schijf(p); m = f < 1; la = lambda k: np.concatenate([np.zeros((k, W), bool), m[:H - k]]); al = m.copy()
        for k in range(1, 7): al |= la(k)
        q = la(9) | la(8) | np.roll(la(7), 2, 1); b[q & ~al] = sch; z = al & ~m; u = dx_(p[0]) / p[2]; h = np.arcsin(np.clip(u, -1, 1)); vk = np.floor((h * 9 + 40) + (yy - p[1]) * 0) % 2 == 0; b[z] = np.where(vk, np.where(u < .45, ge, ge + 1), k_)[z]; b[z & ~(la(1) | la(2) | la(3) | la(4) | la(5))] = k_
        b[m] = c[1]; b[m & (f < .93)] = c[2]; b[m & ~la(1)] = c[0]; ri = m & (f < .70) & (f > .63); b[ri] = c[3]
        for hk in (.5, 1.35, 2.3, 3.5, 4.4, 5.5): b[lijn([(p[0] + np.cos(hk) * p[2] * .70, p[1] + np.sin(hk) * p[3] * .70), (p[0] + np.cos(hk) * p[2] * .93, p[1] + np.sin(hk) * p[3] * .93)]) & m] = c[3]


def kabelstation():
    s = _kabelstation(); beelden(s, (120, 0, 56, 56), [_kabelstation(.035), _kabelstation(-.035)], 26, [0, 1, 1, 0, 2, 2]); s.paletten = PALET.get(s.naam); return s

# ================================================================ 4. changetempel: een zaal van violette steen die zichzelf verbouwt: een stuk muur dat opzij schuift voor een trap, zwevende blokken en een lichtgevende poort
def trapkruis(u, v, r_):
    """getrapt kruis uit de Andes: een ingehakte omtrek met een open hart. Geeft (lijn, hart)"""
    a, b = np.abs(u), np.abs(v); f = lambda s: ((a < 3 * s) & (b < s)) | ((a < 2 * s) & (b < 2 * s)) | ((a < s) & (b < 3 * s)); s = r_ / 3; return f(s) & ~((mx(a, b) < s * 1.25)), mx(a, b) < s * .55


def steenlagen(b, f, P, u, c, seed, hoog=9.6, lang=25.):
    """muur van rechte, waterpas gelegde steenlagen: elke laag even hoog, de stootvoegen om en om, met een paar afgeslagen hoeken. c = (licht, voeg, diepe schade)"""
    r = np.random.default_rng(seed); v = P[1]; i = np.floor(v / hoog); w = u + (i % 2) * lang * .5 + np.sin(i * 2.4 + seed) * 3; j = np.floor(w / lang); nd = rand_(i, f) | rand_(j, f, 1, 0) & (np.roll(i, 1, 1) == i) | rand_(j, f) & (np.roll(i, 1, 0) == i); b[np.roll(rand_(i, f), 1, 0) & f & (((i * 7 + j * 5) % 4) < 2)] = c[0]; b[nd] = c[1]
    du, dv = np.abs(w - np.round(w / lang) * lang), np.abs(v - np.round(v / hoog) * hoog); hk = np.round(w / lang) * 3 + np.round(v / hoog) * 5; kap = f & (hk % 7 == 0) & (du * .8 + dv < 3.0); b[kap] = c[1]; b[kap & (du * .8 + dv < 1.7)] = c[2]


def _changetempel(zweef=0., schuif=0.):
    s = start('changetempel', [(0, (176, 162, 206), (188, 134, 162), (74, 62, 130)), (111, (172, 158, 202), (184, 130, 158), (70, 58, 126))], [(112, 96, 150), (110, 66, 114), (34, 26, 78)])
    b = s.img; K = Kamer(66, 35, .30); D = K.D
    k_ = s.k([(42, 28, 68)], [(46, 20, 58)], [(16, 10, 44)])
    sn = kls(s, [(240, 230, 246), (206, 192, 228), (164, 148, 196), (122, 106, 160), (84, 70, 124)], [(255, 218, 200), (232, 170, 176), (182, 124, 154), (132, 82, 126), (90, 50, 98)], [(150, 144, 214), (108, 98, 174), (78, 66, 138), (54, 44, 106), (34, 26, 78)])
    te = kls(s, [(158, 236, 212), (84, 184, 176), (46, 118, 138)], [(206, 220, 176), (126, 158, 152), (74, 94, 124)], [(104, 190, 206), (52, 126, 168), (30, 74, 124)])
    vi = s.k([(255, 244, 255), (244, 196, 255), (212, 140, 250), (164, 92, 224)], [(255, 244, 236), (255, 188, 232), (236, 124, 224), (180, 78, 196)], [(255, 240, 255), (240, 170, 255), (196, 110, 250), (134, 66, 214)])
    po = s.k([(236, 180, 255), (212, 140, 250), (180, 108, 234), (212, 140, 250)], [(255, 172, 226), (236, 124, 224), (202, 94, 208), (236, 124, 224)], [(232, 156, 255), (196, 110, 250), (156, 80, 228), (196, 110, 250)])      # licht in de poort, trekt traag naar buiten
    ge = kls(s, [(255, 226, 144), (222, 158, 94)], [(255, 220, 134), (232, 142, 82)], [(196, 172, 170), (134, 104, 140)])
    lu = s.k([(150, 214, 246), (222, 242, 250)], [(246, 128, 112), (255, 206, 132)], [(24, 30, 88), (60, 70, 142)])
    vl = s.k([(140, 124, 176), (118, 102, 156), (226, 218, 230), (214, 172, 236)], [(148, 98, 138), (120, 72, 118), (255, 196, 148), (232, 146, 200)], [(52, 42, 104), (38, 30, 84), (112, 120, 200), (134, 84, 200)])       # voeg, schaduw, zonvlek, poortgloed
    zw = (-.70, .56, -.30); sol = zonrichting(K, (-.62, .64, -.46))
    RM = ((-46., -28., 16., 34.), (-86., -68., 16., 34.)); W_ = K.wanden(Mat(sn, 5, [.8, .6, .4, .2]))
    # doorgang achter een schuivend stuk muur: een echte gang met een trap naar het licht
    DX, DB, DH, DZ = 141., 12.5, 28., 26.; D[W_ + 1].f = lambda p: (lambda q: mx(-q[2], -doos3(q, (DX, DH / 2 - 10, DZ / 2 - 5), (DB, DH / 2 + 10, DZ / 2 + 5), .1)) * K.q)(K.kamer(p))
    tr = K.groep(); TX, TH = -8.5, 4.6
    def trap(p): return np.min([doos3(p, (TX + i_ * 5.6 + 13, TH * (i_ + 1) / 2 - 1, 17), (13, TH * (i_ + 1) / 2 + 1, 8.5), .1) for i_ in range(4)], 0)
    K.zet((DX, 0, 0), trap, 50, Mat(sn, 5, [.8, .6, .4, .2]), lambda p, nn, li, v: (li, np.where(nn[1] > .5, sn, np.where(nn[0] < -.5, sn + 1, sn + 2))), 0, tr, hoog=8, werp=False, vlak=3)
    K.zet((DX, 0, 0), lambda p: mx(doos3(p, (0, DH / 2 - 8, 0), (DB + 4.4, DH / 2 + 12.4, 2.6), .4), -doos3(p, (0, DH / 2 - 10, 0), (DB, DH / 2 + 10, 9), .1)), 40, Mat(sn, 5, [.62, .46, .3, .2]), lambda p, nn, li, v: (li, np.where(nn[0] < -.6, sn + 3, v)), hoog=14, werp=False, vlak=8)
    # poort: schuine stijlen, een zware latei en drie treden
    GX = 62.; PH, PB, PT = 29., 12.5, 9.5
    def gat(p, e=0.): x, y = p[0], p[1]; return mx(np.abs(x) - (PB + (PT - PB) * (y - 5) / (PH - 5)) - e, y - PH - e)
    def lijst(p): x, y, z = p; return mx(mx(gat((x, y), 6.5), -gat((x, y))), mx(np.abs(z + 1.8) - 3.6, -y)) * .9
    def lt(p, nn, li, v): x, y, z = p; q = gat((x, y)); vo = nn[2] < -.6; return li, np.where(vo & (np.abs(q - 3.4) < .62), vi + 2, np.where((q < 2.6) & (y > PH - 1.2) & (np.abs(x) < 11), sn + 1 + 2 * (~vo), np.where(~vo & (q < .3) & (nn[1] < .6), np.where(nn[0] > .5, vi + 2, vi + 3), v)))
    K.zet((GX, 0, 0), lijst, 42, Mat(sn, 5, [.70, .52, .36, .22]), lt, hoog=18, vlak=8)
    K.zet((GX, 0, 0), lambda p: doos3(p, (0, PH + 9, -3.4), (19.5, 2.6, 5.4), .5), 26, Mat(sn, 5, [.70, .52, .36, .22]), lambda p, nn, li, v: (li, np.where((nn[2] < -.6) & (np.abs(p[1] - PH - 8.6) < .8), te + 1, v)), hoog=PH + 9, vlak=8)
    for i in range(3): K.zet((GX, 0, 0), lambda p, i=i: doos3(p, (0, (5 - i * 1.7) / 2, -4 - i * 3.6), (15 + i * 2.4, (5 - i * 1.7) / 2, 4 + i * .1), .3), 28, Mat(sn, 5, [.74, .52, .36, .22]), lambda p, nn, li, v: (li, np.where((nn[1] > .6) & (np.abs(p[0]) < 8.5 + i), vl + 3, v)), hoog=2, vlak=8)
    # ramen in de linkerwand: ook naar boven smaller
    for z0, z1, y0, y1 in RM:
        zm = (z0 + z1) / 2; sm = lambda p, e, z0=z0, z1=z1, y0=y0, y1=y1: mx(np.abs(p[2]) - ((z1 - z0) / 2 - 2.6 * (p[1] - y0) / (y1 - y0)) - e, mx(y0 - p[1], p[1] - y1) - e)
        K.zet((0, 0, zm), lambda p, sm=sm: mx(mx(sm(p, 3.4), -sm(p, 0)), np.abs(p[0]) - 2.6) * .9, 36, Mat(sn, 5, [.62, .46, .30, .2]), lambda p, nn, li, v: (li + .10, v), hoog=27, werp=False, vlak=8)
    # pijlers die uit de vloer komen, elk in een sleuf
    def pijler(x, z, h, w=7.2, dr=0.):
        def tx(p, nn, li, v): bo, vo, re, l_ = zijden(nn); u = np.where(vo, p[0], p[2]); y = p[1] - h; ln = ~bo & (np.abs(y + 5.2) < .8); kr = vo & trapkruis(u, y + 10.6, 3.9)[0]; return li, np.where(ln, te + 1 + (~vo), np.where(kr, vi + 2, v))
        K.zet((x, 0, z), lambda p: doos3(p, (0, h / 2 - 4, 0), (w, h / 2 + 4, w), .5), h + 12, Mat(sn, 5, [.70, .52, .36, .22]), tx, dr, hoog=h / 2, vlak=8)
        K.zet((x, 0, z), lambda p: mx(doos3(p, (0, .5, 0), (w + 2.2, .6, w + 2.2), .2), -doos3(p, (0, .5, 0), (w + .6, 3, w + .6), .1)), 16, Mat(sn + 1, 4, [.6, .4, .25]), None, dr)
    # het stuk muur dat opzij schuift, met een spoor in de vloer
    SX = 111. + schuif; SH = 30.5
    def sm_(p, nn, li, v): bo, vo, re, l_ = zijden(nn); x, y = p[0], p[1]; ln = ~bo & (np.abs(y - 26.) < 1.0); ra = vo & (mx(np.abs(x) - 10.6, np.abs(y - 13) - 8.8) > 0) & (mx(np.abs(x) - 11.6, np.abs(y - 13) - 9.8) < 0); return li, np.where(ln, te + 1 + (~vo), np.where(vo & trapkruis(x, y - 13., 6.4)[0], vi + 2, np.where(ra, sn + 2, np.where(vo, sn + 1, v))))
    K.zet((SX, 0, 0), lambda p: doos3(p, (0, SH / 2, -8.), (13.6, SH / 2, 4.8), .6), 40, Mat(sn, 5, [.70, .52, .36, .22]), sm_, hoog=18, vlak=8)
    X, Z = K.plek(13, 92); pijler(X, Z, 21., 7.)
    # zwevende blokken
    def blok(sx, sy, y0, w, h, fs):
        X, Z = K.plek(sx, sy); y = y0 + 2.2 * np.sin(zweef * np.pi / 3 + fs)
        def tx(p, nn, li, v): bo, vo, re, l_ = zijden(nn); u = np.where(vo, p[0], p[2]); return li, np.where((vo | re) & trapkruis(u, p[1], w * .74)[0], np.where(vo, vi + 1, vi + 2), v)
        K.zet((X, y + w, Z), lambda p: doos3(p, (0, 0, 0), (w, w, w), .7), w * 1.8, Mat(sn, 5, [.70, .50, .36, .20]), tx, h, vlak=8)
    blok(97, 88, 7.5, 6.0, .38, 0.); blok(224, 113, 2.0, 3.7, .30, 2.)
    r = reken(K.O, D, 500., sol); idn = r['idn']; P = K.kamer(r['p'].reshape(3, -1)).reshape(3, H, W); li = r['li']; RA, RB = idn == W_, idn == W_ + 1; m = idn == -2; pu = r['p'][2] / K.O.f / K.q
    # muren van rechte steenlagen
    gang = RB & (P[2] > .7); RF = RB & ~gang
    for f, u, d_, gr_, sd in ((RA, -P[2], .20, (.62, .44), 5), (RF, P[0], .02, (.55, .36), 9)):
        t2 = toon(li + d_, f, gr_, 60) if f is RA else toon(np.where((P[0] > GX + 18) & (P[0] < 104) & (P[1] < 38), 0., .9), f, (.45,), 60); b[f] = (sn + 1 + (f is RA) + t2)[f]; b_ = b.copy(); steenlagen(b_, f, P, u, (sn, sn + 2, sn + 3) if f is RF else (sn + 2, sn + 4, sn + 4), sd); b[f] = b_[f]; q = f & (t2 > 0) & (b == sn + 2) & (b_ == sn + 2) & (f is RF); b[f & (P[1] < 2.2)] = sn + 3
    # de gang: zijwand donker, achterin het licht van buiten
    nx = r['n'][0] * np.cos(K.a) - r['n'][2] * np.sin(K.a); b[gang] = np.where(np.abs(nx) > .6, np.where(P[2] < 9, sn + 2, sn + 3), sn + 4)[gang]
    for z0, z1, y0, y1 in RM: q = RA & (P[1] > y0) & (P[1] < y1) & (np.abs(P[2] - (z0 + z1) / 2) < (z1 - z0) / 2 - 2.6 * (P[1] - y0) / (y1 - y0)); b[q] = lu; b[q & (P[1] < y0 + 8 + 1.5 * np.sin(P[2] * .4))] = lu + 1
    # licht in de poort
    q = RB & (gat((P[0] - GX, P[1])) < 1); e_ = np.hypot((P[0] - GX) / 1.0, (P[1] - 14) * .72); b[q] = np.where(e_ < 3.8, vi, np.where(e_ < 5.2, vi + 1, po + mn((e_ - 5.2) / 2.1, 3).astype(int)))[q]
    # vloer: grote platen, zonvlekken van de ramen, gloed voor de poort
    b[m] = L; zv = heel(door_raam(P, norm(zw), RM) & m & (r['sch'] > .4), 20); b[zv] = vl + 2; gp = K.scherm(GX + 1, 0, -17); gl = m & (np.hypot((xx - gp[0]) / 2.4, yy - gp[1]) < 9) & ~zv; b[gl] = vl + 3
    rij = np.floor(P[2] / 21 + .3); ko = np.floor((P[0] + (rij * 17.3) % 34) / 34); nd = rand_(rij, m) | rand_(ko, m, 1, 0) & (np.roll(rij, 1, 1) == rij) | rand_(ko, m) & (np.roll(rij, 1, 0) == rij); b[nd] = vl; sp = m & (P[0] > 84) & (P[2] > -14.) & (P[2] < 1); b[sp] = sn + 3; b[sp & (P[2] < -11.5)] = sn + 1; sc = heel(m & (r['sch'] < .5), 14); sc = m & ~heel(m & ~sc, 14); b[sc] = vl + 1
    tempelplaat(b, sn, te, vi, vl + 1)
    inkleur(b, r, D, k_, (W_, W_ + 1))
    q = RA & np.roll(RB, -1, 1) & (P[1] < 38); b[q] = sn + 4
    s.kring(po, 4, 30)
    ontstip(b); s.kaal = b.copy(); s.K = K; return s


def tempelplaat(b, sn, te, vi, sch):
    """ronde stenen schijf uit gehouwen stukken, met een ingelegde teal ring"""
    for i, p in enumerate((FOE, ME)):
        m, al = plaat(b, p, (sn, sn + 1, sn + 1), (sn + 1, sn + 2, sn + 3, sn + 4), sch, 5 + i * 4, 8, .008, None, (126, 142, 160, 178, 196, 214, 228) if i == 0 else (14, 34, 56, 78, 100, 118)); f = schijf(p)
        b[m & (f < .84) & (f > .74)] = te + 1; b[m & (f < .84) & (f > .74) & (yy < p[1]) & (np.abs(dx_(p[0])) < p[2] * .5)] = te + 1; b[m & (f < .89) & (f >= .84)] = sn + 2; b[m & (f <= .74) & (f > .70)] = sn + 2
        for hk in np.linspace(0, 2 * np.pi, 9)[:-1] + .3: b[lijn([(p[0] + np.cos(hk) * p[2] * .89, p[1] + np.sin(hk) * p[3] * .89), (p[0] + np.cos(hk) * p[2] * .99, p[1] + np.sin(hk) * p[3] * .99)]) & m] = sn + 2


VAK_S = (160, 0, 56, 48)


def changetempel():
    s = _changetempel(); beelden(s, (80, 40, 40, 48), [_changetempel(.9), _changetempel(-.9)], 20, [0, 1, 1, 0, 2, 2]); beelden(s, VAK_S, [_changetempel(0., v) for v in (2., 5., 8.)], 10, [0, 1, 2, 3, 3, 3, 3, 3, 2, 1, 0], 90); s.paletten = PALET.get(s.naam); return s


SCENES = [woonkamer, cafe, kabelstation, changetempel]


def main(SCENES=None, uit='vel_g3_binnen.png'):
    """vel: per scene dag, avond en nacht op 3x, en de dag in het gevechtsscherm met een grote en een kleine Pokemon"""
    from finale_fire import gevecht
    n = [f.__name__ for f in SCENES or globals()['SCENES']]; B, Hh = 720, 336; v = Image.new('RGB', (5 * (B + 8) + 8, len(n) * (Hh + 26) + 8), (24, 20, 28)); d = ImageDraw.Draw(v)
    for i, q in enumerate(n):
        y = 8 + i * (Hh + 26); im = [Image.open(f'{HIER}/beeld/{q}_{t}.png').convert('RGB').crop((0, 0, 240, 112)) for t in ('dag', 'avond', 'nacht')]; im += [gevecht(im[0], 'charizard', 'tyranitar'), gevecht(im[0], 'sandygast', 'growlithe')]
        for j, (a, lab) in enumerate(zip(im, ('dag', 'avond', 'nacht', 'gevecht, groot', 'gevecht, klein'))): d.text((8 + j * (B + 8), y), f'{q}: {lab}', fill=(255, 226, 150)); v.paste(a.resize((B, Hh), 0), (8 + j * (B + 8), y + 14))
    v.save(f'{HIER}/{uit}'); print(uit, v.size)


if __name__ == '__main__': main()
