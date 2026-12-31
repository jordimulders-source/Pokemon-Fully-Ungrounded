"""Ronde 6, groep finale_grass: de zaal van Ray (Grass) gaat los bij zijn laatste Pokemon (docs/concept/GYM_FINALES.md).
De reuzenboom schiet door het dak, de achterwand breekt af, zon en jungle komen binnen en een enorme stoofpot met groentensoep komt uit de vloer omhoog.
De zaal (camera, beek, stam, kweekbakken, podiums) komt ongewijzigd uit gym.grass3; hier komen gat, zon, jungle, kroon en pot erbij.
Gebruik: python3 bouw.py finale_grass [scene]     daarna python3 finale_grass.py = vel_finale_grass.png en de gif"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
import gym as G
from gym import (Ding, Mat, W, H, L, FOE, ME, xx, yy, KX, ZW, F0, OOG, YH, grond, naarscherm, veel, smin, bol3, ei3, doos3, staaf3, draai3, glad, bloem3, blad3, schijf, dx_, op, lijn, rustig, podium3)

ZON = np.array([-.40, .78, -.48]); ZON = ZON / np.linalg.norm(ZON)
ZONPLEK = (153, 11)
# bovenrand van wat er van de achterwand overblijft, in beeldpunten
BREUK = [(100, -9), (101, 11), (107, 14), (109, 21), (117, 23), (120, 31), (128, 33), (133, 29), (139, 36), (148, 35), (152, 38), (162, 32), (169, 37), (179, 34), (186, 38), (194, 33), (201, 36), (207, 29), (214, 32), (219, 25), (227, 27), (231, 17), (238, 14), (243, 5), (256, 4), (256, -9)]
BREUKL = [(24, -9), (27, 4), (35, 11), (46, 8), (56, 12), (70, 9), (70, -9)]


def wereld(sx, sy, z): return (sx - 120) * z / F0, OOG - (sy - YH) * z / F0


def kleuren(s):
    K = lambda *r: s.k(list(r), list(r), list(r))
    # dezelfde volgorde en aantallen als gym.grass3 (de materialen verwijzen naar de nummers), in zonlicht
    rij = [(30, 32, 48), (184, 200, 174), (134, 158, 144), (92, 118, 116), (60, 80, 92), (248, 242, 188), (212, 214, 156), (166, 182, 144),
           (244, 206, 142), (202, 152, 100), (150, 102, 74), (102, 68, 58), (66, 46, 54), (208, 236, 104), (118, 192, 80), (54, 138, 80), (28, 86, 72),
           (248, 254, 250), (156, 220, 238), (84, 158, 206), (48, 104, 162), (238, 120, 166), (164, 62, 118)]
    vast = len(s.kleur) - len(rij)
    for i, c in enumerate(rij): s.kleur[vast + i] = (c,) * 3
    q = dict(so=K((255, 222, 116), (246, 170, 64), (216, 114, 46), (158, 70, 46)), to=K((248, 116, 78), (200, 54, 56), (128, 34, 54)), ij=K((158, 170, 198), (98, 108, 142), (62, 68, 100), (42, 44, 68)), ve=K((158, 212, 172), (134, 158, 144)), dm=K((210, 222, 238)))
    s.helling = [(y,) + (c,) * 3 for y, c in ((0, (120, 148, 140)), (48, (112, 142, 134)), (75, (130, 160, 142)), (111, (98, 128, 124)))]; s.schaduw = [(56, 78, 84)] * 3; return q


def loof(bl, mat, groep, kr=.25):
    """tros grote overlappende bladeren: bl = (x, y, z, straal, hoek); elk blad heeft een nerf en een punt"""
    bl = np.array(bl, float); c = bl[:, :3].mean(0); r = np.sqrt(((bl[:, :3] - c) ** 2).sum(1)).max() + bl[:, 3].max() * 1.15
    def vorm(p, wie=False):
        ds = []
        for a, b, z, R, h in bl:
            dx, dy = p[0] - a, p[1] - b; u = dx * np.cos(h) + dy * np.sin(h); v = dy * np.cos(h) - dx * np.sin(h); br = .60 * R * (1 - .22 * u / R); ds.append(ei3((u, v, p[2] - z - kr * np.abs(v)), (0, 0, 0), (R, .60 * R, .20 * R)) + .10 * np.clip(np.abs(v) / (.6 * R) + u / R - 1., 0, 1) * R)
        return np.array(ds) if wie else np.min(ds, 0) * .75
    def tex(p, n, li):
        d = vorm(p, True); o = np.argsort(d, 0); rij = np.arange(d.shape[1]); d1, d2 = d[o[0], rij], d[o[1], rij] if len(bl) > 1 else d1 + 9; w = bl[o[0]]; dx, dy = p[0] - w[:, 0], p[1] - w[:, 1]; v = dy * np.cos(w[:, 4]) - dx * np.sin(w[:, 4]); u = dx * np.cos(w[:, 4]) + dy * np.sin(w[:, 4])
        return li - .30 * (d2 - d1 < .07 * w[:, 3]) - .17 * ((np.abs(v) < .06) & (np.abs(u) < .7 * w[:, 3])) + .07 * (v * np.cos(w[:, 4]) > .08), np.full(len(li), -1)
    return Ding(vorm, c, r, Mat(mat.k, mat.n, mat.grens, tex=tex), groep=groep)


def tros(sx, sy, z, breed, hoog, R, n, seed):
    """bladeren over een ovaal in beeldpunten verdeeld, van achter (boven) naar voren (onder), naar buiten hangend"""
    r = np.random.default_rng(seed); uit = []
    for i in range(n):
        h = i * 2.399 + seed; d = np.sqrt((i + .5) / n); x, y = wereld(sx + breed * d * np.cos(h), sy + hoog * d * np.sin(h), z); hk = np.arctan2(-np.sin(h) * .8 - .45, np.cos(h)) + r.uniform(-.25, .25); uit.append((x, y, z - .5 * (1 - d) - .25 * np.sin(h), R * r.uniform(.85, 1.15), hk))
    return uit


def kroon(sx, sy, z, breed, hoog, mat, groep, seed):
    """ronde boomkroon in de verte: bollen met een lichte bovenkant"""
    r = np.random.default_rng(seed); b = []
    for i in range(9): h = i * 2.399; d = np.sqrt((i + .5) / 9); x, y = wereld(sx + breed * d * np.cos(h), sy + hoog * d * np.sin(h), z); b.append((x, y, z + r.uniform(-.4, .4), (.42 + .1 * r.random()) * hoog * z / F0 + .3))
    b = np.array(b); c = b[:, :3].mean(0); R = np.sqrt(((b[:, :3] - c) ** 2).sum(1)).max() + b[:, 3].max()
    return Ding(lambda p: np.min([bol3(p, k[:3], k[3]) for k in b], 0), c, R, mat, rand=False, groep=groep, werp=False)


POT = (97, 68.5)
def pot(q, dy=0.):
    """de stoofpot met alles erin; geeft dingen, plus de plek van het soepvlak"""
    ij, so, to, gr, st, bu, k_ = (q[a] for a in ('ij', 'so', 'to', 'gr', 'st', 'bu', 'k_')); g = grond(*POT); cx, cz = g[0], g[2]; D = []; y0 = .55
    wand = glad([(0, y0), (1.7, y0 + .05), (2.75, y0 + .42), (3.42, y0 + 1.05), (3.50, y0 + 1.55), (3.28, y0 + 2.05), (3.18, y0 + 2.25)], 4)
    def metaal(p, n, li):
        a = np.arctan2(p[0] - cx, -(p[2] - cz)); h = p[1] - y0; l = .80 - .42 * np.abs(a + .62) - .10 * (h < .7) + .10 * ((h > 1.5) & (a < .3)); l = np.where((np.abs(a + .72) < .16) & (h > .75) & (h < 1.85), 1., l); l = np.where(a > 1.15, l + .20, l)                      # glansbaan links, teruggekaatst licht rechts
        return np.where(li < .30, l - .06, l), np.full(len(li), -1)
    D.append(Ding(lambda p: np.maximum(draai3(p, (cx, 0, cz), wand), -draai3(p, (cx, 0, cz), [(0, y0 + 1.75), (2.9, y0 + 1.75), (2.9, 6.), (0, 6.)])), (cx, 1.8, cz), 3.9, Mat(ij, 3, [.86, .52], tex=metaal), groep='pot'))
    rnd = [(2.92, y0 + 2.2), (3.45, y0 + 2.2), (3.62, y0 + 2.32), (3.62, y0 + 2.5), (3.48, y0 + 2.62), (2.92, y0 + 2.62)]
    def ring(p): r = np.hypot(p[0] - cx, p[2] - cz); return veel(r, p[1], rnd) - .02
    D.append(Ding(ring, (cx, y0 + 2.4, cz), 3.9, Mat(ij, 3, [.72, .42], tex=lambda p, n, li: (li + .10 - .16 * (p[0] > cx + 2.), np.full(len(li), -1))), groep='rand'))
    for e in (-1, 1):                                                               # zware oren
        o = np.array([cx + e * 3.55, y0 + 1.9, cz - .4]); D.append(Ding(lambda p, o=o, e=e: np.sqrt((np.hypot(p[0] - o[0] - e * .12, (p[1] - o[1] + .28) * .95) - .52) ** 2 + (p[2] - o[2]) ** 2) - .17, o + np.array([0, -.28, 0]), .95, Mat(ij, 3, [.70, .42]), groep='oor%d' % e))
    for a in (-2.2, 0., 2.2): b = (cx + a, cz - np.sqrt(max(0, 2.35 ** 2 - a * a))); D.append(Ding(lambda p, b=b, a=a: staaf3(p, (b[0], y0 + .5, b[1]), (b[0] + a * .12, -.05, b[1] - .15), .34, .26), (b[0], .5, b[1]), .9, Mat(ij, 3, [.70, .42]), groep='poot%d' % int(a)))
    top = y0 + 2.58; D.append(Ding(lambda p: np.maximum(np.hypot(p[0] - cx, p[2] - cz) - 2.95, np.abs(p[1] - top + .1) - .1), (cx, top, cz), 3.1, Mat(so + 1, 2, [.40]), rand=False, groep='soep'))
    def P(a, b, h=0.): return np.array([cx + a, top + h, cz + b + .15])
    def wortel(a, b, rg, l_, r_, gn):                                                # peen: spitse kegel met ringen en een pluk loof
        e = np.array(rg, float); e /= np.linalg.norm(e); c = P(a, b); t0 = c - e * .3; t1 = c + e * l_
        def tex(p, n, li): w = sum((p[i] - c[i]) * e[i] for i in range(3)); return li + .05 - .22 * (np.abs(w % .52 - .26) < .045), np.full(len(li), -1)
        D.append(Ding(lambda p: staaf3(p, t0, t1, r_ * .72, r_), c + e * l_ / 2, l_ / 2 + r_ + .4, Mat(so + 1, 2, [.44], tex=tex), groep=gn))
        for i, dh in enumerate((-.55, 0., .55)): v = e + np.array([dh, .35, 0]); v /= np.linalg.norm(v); D.append(Ding(lambda p, v=v: staaf3(p, t1 + e * r_ * .5, t1 + e * r_ * .5 + v * .85, .13, .24), t1 + e * r_ * .5 + v * .45, .8, Mat(gr + 1, 2, [.52]), groep=gn + 'l'))
    def tomaat(a, b, r_, h, gn):
        c = P(a, b, h); D.append(Ding(lambda p: ei3(p, c, (r_ * 1.08, r_ * .92, r_)), c, r_ * 1.15, Mat(to, 3, [.60, .32], glans=.55), groep=gn))
        k = c + np.array([0, r_ * .86, -r_ * .22]); D.append(Ding(lambda p: np.min([staaf3(p, k, k + np.array([np.sin(h_) * r_ * .62, -.10, -np.cos(h_) * r_ * .62]), .10, .05) for h_ in np.arange(5) * 1.2566], 0), k, r_ * .8, Mat(gr + 1, 2, [.4]), rand=False, groep=gn))
    def mais(a, b, rg, l_, r_, gn):
        e = np.array(rg, float); e /= np.linalg.norm(e); c = P(a, b); u_ = np.cross(e, [0, 0, 1.]); u_ /= np.linalg.norm(u_); v_ = np.cross(e, u_)
        def tex(p, n, li):
            d = [p[i] - c[i] for i in range(3)]; w = sum(d[i] * e[i] for i in range(3)); h = np.arctan2(sum(d[i] * v_[i] for i in range(3)), sum(d[i] * u_[i] for i in range(3))); rij = np.floor(h / .62); return li + .10 - .24 * ((np.abs((h / .62) % 1 - .5) > .40) | (((w / .34 + .5 * (rij % 2)) % 1) < .2)), np.full(len(li), -1)
        D.append(Ding(lambda p: staaf3(p, c - e * .3, c + e * l_, r_, r_ * .72), c + e * l_ / 2, l_ / 2 + r_ + .3, Mat(so, 3, [.62, .34], tex=tex), groep=gn))
    def brocc(a, b, r_, h, gn):
        c = P(a, b, h); bl = [(np.cos(i * 1.257) * .62, .1 + .12 * (i % 2), np.sin(i * 1.257) * .5, .50) for i in range(5)] + [(0, .48, 0, .58)]
        D.append(Ding(lambda p: staaf3(p, c + np.array([-.75, -.62, -.95]) * r_ * 1.25, c, r_ * .40, r_ * .34), c, r_ * 2.2, Mat(gr + 1, 2, [.22]), groep=gn))
        def f(p, wie=False): d = np.array([bol3([(p[i] - c[i]) / r_ for i in range(3)], k[:3], k[3]) for k in bl]); return d if wie else d.min(0) * r_
        def tex(p, n, li): d = np.sort(f(p, True), 0); return li - .30 * (d[1] - d[0] < .10), np.full(len(li), -1)
        D.append(Ding(f, c, r_ * 1.4, Mat(gr + 1, 2, [.60], tex=tex), groep=gn))
    def schijfje(a, b, h, r_, gn, soort='peen'):                                     # dikke plak in de soep: peen met een ring, een brok aardappel of een ring prei
        c = P(a, b, h); mt = dict(peen=Mat(so + 1, 3, [.93, .30]), aardappel=Mat(so, 2, [.45]), prei=Mat(gr + 1, 2, [.40]))[soort]; ringen = dict(peen=-.35, aardappel=0, prei=.40)[soort]
        def f(p):
            if soort == 'aardappel': return doos3((p[0] - c[0] + .25 * (p[2] - c[2]), p[1] - c[1], p[2] - c[2]), (0, 0, 0), (r_ * .95, .24, r_ * .80), .16)
            return draai3(p, c, [(0, -.16), (r_ * .9, -.16), (r_, -.06), (r_, .08), (r_ * .9, .16), (0, .16)])
        D.append(Ding(f, c, r_ * 1.5, Mat(mt.k, mt.n, mt.grens, tex=lambda p, n, li: (li + .10 - ringen * (np.abs(np.hypot(p[0] - c[0], p[2] - c[2]) / r_ - .55) < .13), np.where((soort == 'prei') & (np.hypot(p[0] - c[0], p[2] - c[2]) < r_ * .58) & (n[1] > .5), so, -1))), groep=gn))
    # achteraan hoog, vooraan laag; elk stuk groot genoeg om te herkennen
    mais(-1.75, 1.1, (-.42, .85, .1), 1.05, .52, 'mais'); wortel(.10, 1.6, (.10, 1, .1), 1.05, .42, 'peen1'); tomaat(1.35, 1.7, .60, .30, 'tom2')
    tomaat(-1.75, -.55, .74, .12, 'tom1'); brocc(1.75, -1.0, .80, .30, 'broc'); wortel(-.72, -1.75, (.86, .50, -.05), 1.15, .42, 'peen2'); schijfje(-.45, 1.2, .02, .50, 'plak1', 'aardappel'); schijfje(-2.5, .7, .02, .42, 'plak2'); schijfje(-1.75, -2.0, .02, .42, 'plak3', 'prei')
    # de pot helt een beetje naar de kijker, zodat je erin kijkt
    def helt(f):
        def g_(p, *a): w = np.clip((p[1] - .9) / 1.4, 0, 1); return f(np.array([p[0], p[1] - dy - .25 * w * (p[2] - cz), p[2]]), *a)
        return g_
    for d in D:
        d.f = helt(d.f); d.r += .7; d.c = d.c + np.array([0, dy, 0])
        if d.mat.tex: d.mat = Mat(d.mat.k, d.mat.n, d.mat.grens, tex=helt(d.mat.tex), glans=d.mat.glans)
    return D, dict(cx=cx, cz=cz, top=top)


def lepel(q, c):
    st = q['st']; a = np.array([c['cx'] + 1.05, c['top'] - .3, c['cz'] + .4]); b = np.array([c['cx'] + 3.05, 6.05, c['cz'] + .9])
    def nerf(p, n, li): return li + .04 - .14 * (np.sin(p[1] * 1.6 + (p[0] - .55 * p[1]) * 9) > .80), np.full(len(li), -1)
    return [Ding(lambda p: np.minimum(staaf3(p, a, b, .22, .27), ei3(p, b + np.array([.05, .1, 0]), (.36, .36, .30))), (a + b) / 2, 2.8, Mat(st, 5, [.80, .56, .38, .22], tex=nerf), groep='lepel')]


def zaal(n, naam, met=('pot',), kaal=()):
    """de zaal van Ray na de klap; n = stand. met: wat erin staat"""
    oud, G.kleurin = G.kleurin, lambda *a, **k: {}
    try: s, _, D, q = G.grass3(1)
    finally: G.kleurin = oud
    s.naam = naam; s.vlag = 0; s.film_s = None; kl = kleuren(s); q.update(kl); k_, mu, bu, st, gr, wa, pi_, ve, so, to = (q[a] for a in ('k_', 'mu', 'bu', 'st', 'gr', 'wa', 'pi_', 've', 'so', 'to'))
    D = [d for d in D if d.groep not in (805, 806) and not (d.mat.k == wa and d.mat.n == 1)][:-2]                              # raam en klimop zijn meegegaan met de muur
    if n > 0: D = [d for d in D if not (d.mat.n == 1 and d.mat.k == mu and d.c[2] == 60)]           # het glas is weg
    px = lambda pts, z: [wereld(x, y, z) for x, y in pts]; b1, b2 = px(BREUK, ZW), px(BREUKL, ZW)
    def gat(p): return np.minimum(veel(p[0], p[1], b1), veel(p[0], p[1], b2)) + .10 * np.sin(p[0] * 4.1 + p[1] * 2.3)
    for d in D:
        if d.groep in (801, 803) or (d.mat.k == mu and d.groep is None and d.c[2] == 52): f = d.f; d.f = lambda p, f=f: np.maximum(f(p), -gat(p)) * .9
    wandtex = lambda p, n_, li: (li + np.where(gat(p) < .22, .5, 0) - .20 * ((np.abs(np.sin(p[0] * .9 + 1.3 * np.sin(p[1] * 1.5))) < .05) & (gat(p) < 1.3)), np.full(len(li), -1))
    for d in D:
        if d.mat.k == mu and d.groep is None and d.c[2] == 52: d.mat = Mat(mu, 4, [.74, .46, .28], tex=wandtex); wandi = d; d.rand = True; d.groep = 'wand'
    groen, licht = Mat(gr, 4, [.86, .62, .36]), Mat(gr, 4, [.64, .38, .20])
    D.append(Ding(lambda p: 78 - p[2], (0, 5, 78), 60, Mat(wa + 1, 1), rand=False, groep='lucht', werp=False))
    # jungle buiten: verre kronen, daarvoor een rij grote bladeren
    vm = Mat(ve, 2, [.52])
    for i, (x, y, b, h) in enumerate(((112, 22, 13, 9), (133, 27, 11, 8), (171, 23, 14, 8), (194, 15, 12, 10), (215, 21, 11, 9), (240, 8, 14, 9))): D.append(kroon(x, y, 66., b, h, vm, 'ver', i))
    for i, (x, y, b, h, R, m) in enumerate(((115, 22, 7, 6, 1.0, 5), (130, 27, 8, 6, 1.1, 6), (148, 31, 8, 5, 1.05, 5), (166, 29, 9, 6, 1.15, 6), (186, 28, 9, 7, 1.2, 6), (204, 24, 9, 7, 1.2, 6), (222, 20, 8, 8, 1.15, 6))): D.append(loof(tros(x, y, 56., b, h, R, m, i + 3), groen, 'struik%d' % i))
    # de kroon van de reuzenboom: twee zware takken met trossen blad
    c = grond(79, 60); cz = c[2]; T = lambda x, y, z=cz: np.array([*wereld(x, y, z), z]); takken = [([T(88, 12), T(104, 3), T(124, 0), T(146, -3)], (.95, .62, .40, .3)), ([T(66, 14), T(48, 5), T(24, 3), T(-4, 2)], (.95, .62, .42, .3))]
    for i, (pt, rr) in enumerate(takken):
        def f(p, pt=pt, rr=rr):
            d = np.full(p.shape[1], 1e9)
            for a, b, r0, r1 in zip(pt, pt[1:], rr, rr[1:]): d = np.minimum(d, staaf3(p, a, b, r0, r1))
            return d
        D.append(Ding(f, sum(pt) / len(pt), 5., Mat(st, 5, [.76, .54, .36, .22], tex=lambda p, n_, li: (li + .06 - .15 * (np.sin(p[0] * 1.6 + p[1] * 7 + np.sin(p[0] * 3)) > .8), np.full(len(li), -1))), groep=810, werp=False))
    for i, (x, y, b, h, R, m) in enumerate(((112, 3, 7, 5, .85, 5), (130, 3, 7, 4, .80, 5), (52, 4, 8, 6, .95, 6), (30, 6, 9, 5, .95, 6), (8, 5, 9, 6, .95, 6))): D.append(loof(tros(x, y, cz - 1.2, b, h, R, m, i + 20), licht, 'kroon%d' % i))
    # lianen: een kromme stengel met bladeren om en om
    def liaan(sx, y0, y1, z, seed, R=.52, stap=5.2, mat=licht):
        w = lambda y: sx + 2.2 * np.sin(y * .16 + seed); ys = np.arange(y0, y1, 3.); ps = [np.array([*wereld(w(y), y, z), z]) for y in ys]
        D.append(Ding(lambda p: np.min([staaf3(p, a, b, .10) for a, b in zip(ps, ps[1:])], 0), (ps[0] + ps[-1]) / 2, np.linalg.norm(ps[0] - ps[-1]) / 2 + .6, Mat(gr + 2, 2, [.45]), groep='l%d' % seed)); bl = []
        for i, y in enumerate(np.arange(y0 + 3, y1 + 1, stap)): e = 1 if i % 2 else -1; x_, y_ = wereld(w(y) + e * R * 5.2, y, z); bl.append((x_, y_, z - .15, R * (1.05 - .03 * i), -.55 if e > 0 else np.pi + .55))
        x_, y_ = wereld(w(y1), y1 + 3, z); bl.append((x_, y_, z - .15, R * .9, -np.pi / 2)); D.append(loof(bl, mat, 'l%d' % seed))
    liaan(232, 14, 41 + 6 * (n > 1), ZW - 1.2, 1); liaan(219, 25, 38 + 9 * (n > 1), ZW - .8, 4, .46)
    if n > 1: liaan(141, 27, 40, ZW - .9, 2, .46); liaan(10, 9, 26, ZW - 1., 6)
    # rechts achter: een bladplant met een grote bloem
    def plant(sx, sy, L_, hoeken, br, gn):
        g = grond(sx, sy); base = np.array([g[0], .1, g[2]])
        for i, (a, l_) in enumerate(hoeken): D.append(blad3(base, (np.sin(a), np.cos(a), -.25 - .1 * (i % 2)), L_ * l_, br, licht, groep=gn + str(i), kr=.16))
        return base
    b = plant(228, 54, 2.7 + .5 * (n > 1), ((-1.15, .85), (1.1, .8), (-.55, 1.05), (.55, 1.), (0., 1.12)), .62, 'pl')
    if n > 1: D.extend(bloem3((b[0] - .2, 2.1, b[2] - 1.2), (-.25, .25, -1), 1.05, 6, pi_, Mat(so, 2, [.5]), kn=2)); [setattr(d, 'groep', 'bl') for d in D[-2:]]; D[-2].mat.grens = [.42]
    if n > 1: b2_ = grond(17, 95); D.extend(bloem3((b2_[0], .75, b2_[2]), (.15, .5, -1), .62, 6, pi_, Mat(so, 2, [.5]), kn=2)); [setattr(d, 'groep', 'bl2') for d in D[-2:]]; D[-2].mat.grens = [.42]
    plant(3, 107, 2.0 + .25 * (n > 1), ((-.2, 1.), (.55, 1.05), (1.15, .85)), .50, 'pv')
    if n > 1:                                                                      # pompoen die uit de vloer groeit, op de vrije plek midden vooraan
        g = grond(118, 99); R = .76
        def pf(p): a = np.arctan2(p[0] - g[0], -(p[2] - g[2])); r_ = R * (1 + .07 * np.abs(np.cos(a * 4))); return ei3(p, (g[0], .55, g[2]), (R, .60, R)) - .06 * np.abs(np.cos(a * 4))
        D.append(Ding(pf, (g[0], .55, g[2]), 1., Mat(so, 4, [.82, .52, .30], tex=lambda p, n_, li: (li - .20 * (np.abs(np.cos(np.arctan2(p[0] - g[0], -(p[2] - g[2])) * 4)) < .22), np.full(len(li), -1))), groep='pomp')); D.append(Ding(lambda p: staaf3(p, (g[0], 1.0, g[2]), (g[0] + .18, 1.5, g[2]), .13, .10), (g[0], 1.2, g[2]), .5, Mat(gr + 1, 3, [.6, .35]), groep='pomps')); D.append(loof([(g[0] + 1.0, .32, g[2] - .3, .55, -.3), (g[0] - 1.0, .30, g[2] - .3, .52, np.pi + .3)], licht, 'pompb'))
    info = {}; c_ = None
    if 'pot' in met:
        P_, c_ = pot(q); P_ = [d for d in P_ if not d.groep.startswith(tuple(kaal) or ('?',))]; D += P_ + lepel(q, c_)
        def blok(a, b, r_, gn):                                                        # rond houtblok: gloeiende bast met nerven, lichte kopse kant met een jaarring
            a, b = np.array(a, float), np.array(b, float); e = (b - a) / np.linalg.norm(b - a); lg = np.linalg.norm(b - a)
            def as_(p): w = sum((p[i] - a[i]) * e[i] for i in range(3)); return w, np.sqrt(np.maximum(sum((p[i] - a[i] - w * e[i]) ** 2 for i in range(3)), 0))
            def f(p): w, d = as_(p); return np.maximum(d - r_, np.maximum(-w, w - lg))
            def tex(p, n, li):
                w, d = as_(p); kop = (w < .06) | (w > lg - .06); uit_ = np.where(li > .62, st + 1, np.where(li > .34, st + 2, k_)); uit_ = np.where((np.abs(np.sin(p[1] * 13 + p[2] * 9 + np.sin(w * 3))) < .22), k_, uit_); return li, np.where(kop, np.where(np.abs(d / r_ - .5) < .16, st + 2, st + 1), uit_)
            D.append(Ding(f, (a + b) / 2, lg / 2 + r_, Mat(st + 1, 2, [.5], tex=tex), groep=gn))
        cx_, cz_ = c_['cx'], c_['cz']
        for i, (a, b, r_) in enumerate((((-2.3, .30, -2.5), (-.2, .34, -1.6), .30), ((2.0, .32, -3.0), (-.1, .30, -2.0), .33), ((.1, .75, -2.9), (1.3, .62, -1.5), .26))): blok((cx_ + a[0], a[1], cz_ + a[2]), (cx_ + b[0], b[1], cz_ + b[2]), r_, 'blok%d' % i)
    for d in D:                                                                   # de zon valt nu vol op de stam
        if d.groep == 810 and d.r > 6: t_ = d.mat.tex; d.mat = Mat(st, 5, [.74, .52, .36, .22], tex=lambda p, n_, li, t_=t_: (t_(p, n_, li)[0] + .10, np.full(len(li), -1)))
    s.img[:] = L; X = KX[xx] + .5; q['X'] = X; sol, G.SOL = G.SOL, ZON
    try: info = G.kleurin(s, D, k_, n=4)
    finally: G.SOL = sol
    info['D'] = D; info['gr'] = np.array([d.groep if isinstance(d.groep, str) else '' for d in D] + [''])[info['idn']]; info['pot'] = c_; im = s.img; g_ = grond(86, 93); kr_ = [i for i, d in enumerate(D) if d.groep == 906 or (d.groep is None and np.hypot(d.c[0] - g_[0], d.c[2] - g_[2]) < 2.6 and d.r < 2)]; info['krat'] = np.isin(info['idn'], kr_); p = info['p']; idn = info['idn']
    # lucht: heldere hemel, de zon met een krans
    im[(idn == 0) & (p[2] > 57)] = q['ve'] + 1; lucht = info['gr'] == 'lucht'; lucht &= im != k_; dz = np.hypot(X - ZONPLEK[0], yy - ZONPLEK[1] + .5); im[lucht] = wa + 1; im[lucht & (dz < 11.4)] = bu; im[lucht & (dz < 8)] = wa
    # zonbanen op de wand en een lichtplas op de vloer
    iw = D.index(wandi); m = (idn == iw) & (im != k_); rustig(im, m); vl = (idn == 0) & (im != k_)
    fx, fz = p[0] + .30 * (p[2] - 36.) - 1.2, p[2] - 35.; r_ = np.hypot(fx / 6.8, fz / 5.6); sch = np.isin(im, [mu + 3]) & vl; im[vl & ~sch & (r_ < 1)] = bu + 1; im[vl & ~sch & (r_ < .88)] = bu
    return s, info, q


def lelie(s, info, q):
    """de podiums: dezelfde reuzenwaterlelies als in gym_grass_2"""
    mu, gr, pi_ = q['mu'], q['gr'], q['pi_']; vrij = np.zeros((H, W), bool)
    def lel_(s, f, X, Y, pt):
        s.img[f < 1] = gr + 1; s.img[(f < 1) & (f > .93)] = gr; b_ = f < .88; s.img[b_ & op(~b_, 0, 1)] = gr + 3; s.img[b_ & op(~b_, 0, 2) & ~op(~b_, 0, 1)] = gr + 2; hk = np.arctan2(Y, X); ink = -2.0
        for i in range(10):
            a = ink + (i + .5) * 2 * np.pi / 10; bo = .20 * (1 if i < 5 else -1); pt_ = lambda k, d=0.: (pt[0] + np.cos(a + bo * k * k + d) * k * pt[2], pt[1] + np.sin(a + bo * k * k + d) * k * pt[3]); s.img[lijn([pt_(k) for k in np.linspace(.05, .80, 24)]) & (f < .72)] = gr + 2
            if np.sin(a + bo * .5) > .55:
                for e in (-1, 1): s.img[lijn([pt_(k, e * .20 * ((k - .50) / .34) ** .8) for k in np.linspace(.50, .84, 14)]) & (f < .74)] = gr + 2
        d_ = np.abs((hk - ink + np.pi) % (2 * np.pi) - np.pi); r_ = np.sqrt(f); w = .045 + .07 * r_; ks = (d_ < w) & (r_ > .16) & (f < 1); rd = (d_ < w + .05) & ~ks & (f < 1) & (r_ > .13); s.img[rd] = gr; s.img[ks] = mu + 3
    for pt in (FOE, ME):
        zij = podium3(s, pt, (lambda s, f, X_, Y_, pt=pt: lel_(s, f, X_, Y_, pt)), [gr, gr + 1, gr + 2, gr + 3, gr + 3], mu + 3, 3, 7); X_ = dx_(pt[0]) / pt[2]; zo = zij & (op(~zij & (schijf(pt) >= 1), 0, -1) | op(~zij & (schijf(pt) >= 1), 0, -2)); s.img[zo] = np.where(X_ < .35, pi_, pi_ + 1)[zo]; vrij |= zij | (schijf(pt) < 1)
    return vrij


def bollen(lijst, H_=H, X=None, Y=None):
    """hoogtekaart van een klomp bollen (x, y, r): masker en belichting van linksboven, zodat stoom en soep echt rond worden"""
    X = X_ if X is None else X; Y = yy if Y is None else Y; z = np.full(X.shape, -1.)
    for x, y, r_ in lijst:
        if r_ > .4: z = np.maximum(z, np.sqrt(np.clip(r_ * r_ - (X - x) ** 2 - (Y - y) ** 2, 0, None)) + np.where((X - x) ** 2 + (Y - y) ** 2 < r_ * r_, 0, -9))
    m = z > 0; z = np.where(m, z, 0); gy, gx = np.gradient(z); li = (-gx * -.55 - gy * -.70 + .46) / np.sqrt(gx ** 2 + gy ** 2 + 1); return m, li


def damp(im, f, n, q, x0=122, y0=42, seed=0, hoog=46, vrij=None, R=5.6, breed=6., tinten=None, k=3):
    """stoom: pluimen die opstijgen, zwellen, uitwaaieren en in losse slierten oplossen; sluit na n beelden"""
    a_, b_, c_ = tinten or (q['wa'], q['dm'], q['ij'])
    for i in range(k):
        u = (f / n + i) / k; x = x0 + breed * (1.3 * u + .5 * np.sin(u * 6.3 + seed)); y = y0 - hoog * u; w = .55 + 1.15 * u; g = R * min(1, .42 + 1.5 * u) * (1 if u < .5 else 1 - .62 * (u - .5) / .5); b = []
        for j, (dx, dy, s_) in enumerate(((-.70, .20, .62), (.02, -.30, .86), (.78, .05, .64), (.22, .55, .58), (-.45, -.75, .46), (.85, -.72, .42))):
            h = u * 1.1 + .2 * i; dx, dy = dx * np.cos(h) - dy * np.sin(h), dy * np.cos(h) + dx * np.sin(h); weg = max(0, u - .55 - .05 * j) * 2.1; b.append((x + dx * R * w, y + dy * R * w * .85, g * s_ * (1 - weg)))
        M, li = bollen(b)
        if vrij is not None: M &= ~vrij
        im[M] = a_; im[M & (li < .34)] = b_; im[M & (li < .02)] = c_
    return im


def paletten(q):
    A = lambda a, *i: [q[a] + j for j in i]; k = [q['k_']]; g4 = A('gr', 0, 1, 2, 3)
    return [k + A('mu', 0, 1, 2, 3) + g4 + A('wa', 0, 1, 2, 3) + A('ij', 1), k + A('mu', 3) + A('st', 0, 1, 2, 3) + g4 + A('bu', 0, 1) + A('pi_', 0, 1),
            k + A('ij', 0, 1, 2) + A('so', 0, 1, 2) + A('st', 1, 2) + A('to', 0, 1) + A('gr', 1, 2) + A('dm', 0), k + A('wa', 0, 1) + A('bu', 0) + A('ve', 0) + g4[:3] + A('mu', 0, 1) + A('dm', 0) + A('ij', 0) + A('st', 1, 2)]


X_ = KX[xx]
def tegelruim(im, q, vuur=False):
    """tegels met de pot, soep of vuur gebruiken het warme palet: tinten die daar niet in zitten gaan bewust naar de tint ernaast, dus geen toevalsvlekjes"""
    st, gr, bu, so, ij = (q[a] for a in ('st', 'gr', 'bu', 'so', 'ij'))
    for y in range(0, 80, 8):
        for x in range(0, W, 8):
            t = im[y:y + 8, x:x + 8]; w = ((t >= so) & (t < so + 4)) | ((t >= q['to']) & (t < q['to'] + 3))
            if (w.sum() >= 4 or (((t >= ij) & (t < ij + 3)).sum() >= 1 and ((t >= st) & (t < st + 4)).any())) and not ((t >= q['pi_']) & (t < q['pi_'] + 2)).any():
                for a, b in ((st, st + 1), (st + 3, st + 2), (gr, gr + 1), (gr + 3, gr + 2), (so + 3, so + 2)) + (((bu, so), (bu + 1, so + 1)) if vuur and 56 <= y < 80 and 72 <= x < 120 else ()): t[t == a] = b
            m1 = t == q['mu'] + 1; stam = ((t >= st) & (t < st + 5)).sum() >= 10
            if stam and y < 40 and m1.sum() <= 6: t[m1] = q['mu'] + 3                                    # een randje muur naast de stam
            if not stam and not w.any() and ((t >= q['mu']) & (t < q['mu'] + 4)).sum() >= 6 and not (t == q['dm']).any(): t[(t == ij) | (t == ij + 2)] = ij + 1   # potrand voor de muur: een tint
    return im


BEL = [(73, 42, 2.6, 0), (91, 47, 3.0, 2), (122, 44, 2.6, 4), (99, 40, 2.6, 1), (112, 48, 2.2, 3)]
def stand(n):
    N = 6; s, info, q = zaal(n, 'finale_grass_%d' % n); vrij = lelie(s, info, q); basis = s.img.copy(); wa, so, k_, to = (q[a] for a in ('wa', 'so', 'k_', 'to')); idn, p, D = info['idn'], info['p'], info['D']
    iz = next(i for i, d in enumerate(D) if d.mat.k == k_ and d.mat.n == 1); ach = (idn == iz) & ~vrij; wat = (idn == 1) & ~vrij; dd, tk, weg = q['langs'](p); lat = tk * dd; soep = info['gr'] == 'soep'; ov = info['gr']
    onder_pot = np.isin(ov, ['blok0', 'blok1', 'blok2']) | (idn == 0) | (idn == next(i for i, d in enumerate(D) if d.groep == 810)); uit = []
    for f in range(N):
        im = basis.copy(); im[wat] = wa + 2; im[wat & (dd > 1.45)] = wa + 3; im[wat & (tk < 0) & (dd > 1.0)] = wa + 3; g = f % 3
        for i, (l0, br, fs, ln) in enumerate(((-.85, .16, .0, .34), (-.30, .13, .55, .24), (.25, .17, .25, .40), (.85, .14, .75, .28))): u = (weg / 5.2 - g / 3 + fs) % 1; m = wat & (np.abs(lat - l0 - .14 * np.sin(weg * 1.1 + i)) < br) & (u < ln); im[m] = wa + 1; im[m & (u > ln - .07)] = wa
        im[ach] = k_; xs = np.nonzero(ach.any(0))[0]; x0, x1 = xs.min(), xs.max(); banen = [3, 2, 2, 1, 2, 2, 3, 2, 1, 1, 2, 2, 3, 2, 2, 1, 2, 3, 3, 3]; dl = [0, 0, 0, 5, 5, 5, 9, 9, 2, 2, 2, 7, 7, 7, 4, 4, 4, 10, 10, 10]
        for j, x in enumerate(range(x0 + 1, x1)):
            k = min(j, 19); y_ = np.nonzero(ach[:, x])[0]; rand_ = min(j, x1 - 1 - x)
            if not len(y_): continue
            y0 = y_.min() + (3 if rand_ > 1 else 4)
            for y in y_[y_ >= y0]: h = (y - 3 * g - dl[k] + (0, 2, 1)[j % 3]) % 9; tn = banen[k]; tn = max(tn - 1, 0) if h < 4 and tn < 3 else tn; im[y, x] = wa + (3 if rand_ == 0 else tn)
            im[y0, x] = wa + 1 if rand_ else wa + 3
        onder_r = int(np.nonzero(ach.any(1))[0].max()); mid = (x0 + x1) / 2
        for i in range(5): a = mid - 7 + i * 3.5; h = 2.3 + .7 * np.sin(2 * np.pi * (g / 3 + i * .37)); e = (((X_ - a) / 2.9) ** 2 + ((yy - onder_r - .5) / h) ** 2 < 1) & (wat | ach); im[e] = wa + 1; im[e & (((X_ - a + .6) / 2.2) ** 2 + ((yy - onder_r + .4) / (h * .7)) ** 2 < 1)] = wa
        # soep: rimpels, en bellen die opzwellen en springen
        for x, y, r_, fs in BEL:
            u = (f + fs) % N; r2 = r_ * (0, .5, .8, 1., 1.15, 0)[u]; e = soep & (((X_ - x) / max(r2, .1)) ** 2 + ((yy - y + r2 * .3) / max(r2 * .85, .1)) ** 2 < 1)
            if u == 5: rg = soep & (np.abs(np.hypot((X_ - x) / (r_ + 1), (yy - y) / (r_ * .6)) - 1) < .28); im[rg] = so
            elif u: im[soep & ~e & (op(e, 0, 1) | op(e, 1, 0) | op(e, -1, 0))] = so + 2; im[e] = so; im[e & ((X_ - x) + (yy - y) > r2 * .35)] = so + 2; im[e & (np.hypot(X_ - x + r2 * .4, yy - y + r2 * .7) < .8)] = so
        as_ = (((X_ - 97) / 23) ** 2 + ((yy - 75.5) / 4.6) ** 2 < 1) & (idn == 0) & ~vrij & ~info['krat']; im[as_] = q['st'] + 2                 # verkoolde plek onder het vuur
        # vuur tussen en voor de blokken, met een warme gloed op de onderkant van de pot
        gl = 3.4 + .8 * np.sin(2 * np.pi * f / N); ptm = np.isin(ov, ['pot', 'poot0', 'poot-2', 'poot2']) & (im != k_) & ~vrij
        for x, br in ((104, 15), (84, 13)):
            m = ptm & (((X_ - x) / br) ** 2 + ((yy - 70) / (gl * 2.9)) ** 2 < 1); im[m & (im == q['ij'] + 2)] = q['ij'] + 1; m = ptm & (((X_ - x) / (br * .86)) ** 2 + ((yy - 70) / (gl * 1.75)) ** 2 < 1); im[m] = so + 2
        vm_ = ~vrij & ~np.char.startswith(ov.astype(str), 'krat') & ~info['krat']
        G.vuur(im, 94, 77, 5, 12, (to, so + 2, so + 1, so), f, N, voet=vm_, seed=5, los=False); G.vuur(im, 104, 78, 6.5, 18, (to, so + 2, so + 1, so), f, N, voet=vm_, seed=1, los=False); G.vuur(im, 85, 75, 7, 12, (to, so + 2, so + 1, so), f, N, voet=vm_, seed=3, los=False)
        damp(im, f, N, q, 122, 34, 0., 38, vrij | np.isin(ov, ['rand', 'pot', 'soep', 'broc', 'tom2', 'oor1', 'lepel', 'peen1', 'peen1l']))
        damp(im, f, N, q, 121, 45, 1.5, 15, vrij | np.isin(ov, ['lepel', 'broc']) | (yy < 32), 3.9, 2.4, (q['dm'], q['dm'], q['ij']), 2); uit.append(tegelruim(im, q, True))
    s.img = uit[0].copy(); s.film((112, 0, 40, 32), uit, 10); s.film((64, 32, 88, 24), uit, 10); s.film((72, 56, 48, 24), uit, 7); s.film((0, 24, 40, 48), uit[:3], 10)
    s.paletten = paletten(q); s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s
def finale_grass_1(): return stand(1)
def finale_grass_2(): return stand(2)


def rgb(im, s):
    kl = np.array(s.kleur)[:, 0].astype(np.uint8); o = kl[im]; m = im == L; o[m] = s.verloop(0).astype(np.uint8)[np.nonzero(m)[0]]; return o[:, :240]


# ================================================================ het moment zelf: zeven losse beelden
from finale import klomp, veelhoek, pad, randje, X2, Y2
INKT = (30, 32, 48)
def kleurbeeld(ix, kl, ond=None):
    o = np.zeros((H, W, 3), np.uint8) if ond is None else ond.copy(); m = ix >= 0; o[m] = kl[ix[m]]; return o


def laag(s, q, dingen):
    """een paar dingen los doorgerekend: beeld met nummers en een omtrek, -1 waar niets is"""
    d = np.full((H, W), -1); sol, G.SOL = G.SOL, ZON
    try: G.kleurin(s, dingen, q['k_'], None, d, 4)
    finally: G.SOL = sol
    d[:, 240:] = -1; m = d >= 0; d[(op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m] = q['k_']; return d


def plak(im, ix, kl, dx=0, dy=0, mask=None):
    """zet een laag verschoven in het beeld"""
    ys, xs = np.nonzero(ix[:, :240] >= 0); y, x = ys + dy, xs + dx; ok = (y >= 0) & (y < 112) & (x >= 0) & (x < 240)
    if mask is not None: ok[ok] = mask[y[ok], x[ok]]
    im[y[ok], x[ok]] = kl[ix[ys[ok], xs[ok]]]


def blad(im, x, y, l_, h, kl):
    """dwarrelend blad: spitse ruit met een nerf en een donkere helft"""
    c, s_ = np.cos(h), np.sin(h); f = lambda a, b: (x + c * a * l_ - s_ * b * l_, y + s_ * a * l_ + c * b * l_); m = veelhoek([f(-1, 0), f(-.3, -.42), f(.4, -.32), f(1, 0), f(.4, .32), f(-.3, .42)]); randje(im, m, INKT); im[m] = kl[1]; im[veelhoek([f(-1, 0), f(-.3, -.42), f(.4, -.32), f(1, 0)]) & m] = kl[0]
    if l_ > 4: pad(im, [f(-.8, 0), f(.7, 0)], kl[2])


def ruit(im, x, y, l_, h, kl):
    """glasscherf"""
    c, s_ = np.cos(h), np.sin(h); p = [(x + c * l_, y + s_ * l_), (x - s_ * l_ * .42 - c * l_ * .3, y + c * l_ * .42 - s_ * l_ * .3), (x - c * l_ * .7, y - s_ * l_ * .7), (x + s_ * l_ * .30, y - c * l_ * .30)]; m = veelhoek(p); randje(im, m, INKT); im[m] = kl[1]; im[veelhoek([p[0], p[2], p[3]]) & m] = kl[0]


def stof(im, bollen, kl, vrij=None):
    """stofwolk als een massa: licht boven, schaduw onder"""
    M = np.zeros((112, 240), bool)
    for x, y, r in bollen: M |= np.hypot(X2 - x, (Y2 - y) * 1.15) < r
    if vrij is not None: M &= ~vrij
    z = lambda dx, dy: np.pad(M, 6, mode='edge')[6 + dy:118 + dy, 6 + dx:246 + dx]; im[M] = kl[1]; im[M & (~z(1, 3) | ~z(3, 2))] = kl[2]; im[M & (~z(-1, -2) | ~z(-2, -1))] = kl[0]


def _bron(_c={}):
    if _c: return _c
    s0 = G.gym_grass_2(); s0.kleur = list(s0.kleur); vast0 = len(s0.kleur) - 23; s1 = finale_grass_1(); si, info, q = zaal(1, 'x'); kl = np.array(si.kleur)[:, 0].astype(np.uint8); D = info['D']
    k0 = kl.copy(); v1 = q['k_']; k0[v1:v1 + 23] = np.array(s0.kleur)[vast0:, 0]                    # nummers van de finalezaal met de kleuren van de zaal vooraf
    im0 = s0.img.copy(); im0[im0 != L] += v1 - vast0; naam = lambda *n: [d for d in D if isinstance(d.groep, str) and d.groep.startswith(n)]
    c = grond(86, 93); krat = [d for d in D if d.groep == 906 or (d.groep is None and np.hypot(d.c[0] - c[0], d.c[2] - c[2]) < 2.6 and d.r < 2)]
    potje = naam('pot', 'rand', 'oor', 'poot', 'soep'); eten = {g: naam(g) for g in ('mais', 'peen1', 'broc', 'tom1', 'tom2', 'peen2')}; vol = potje + naam('mais', 'peen', 'broc', 'tom', 'plak')
    podia = np.zeros((H, W), bool)
    for pt in (FOE, ME):
        f = schijf(pt)
        for k in range(8): podia |= (np.concatenate([np.full((k, W), 9.), f[:-k]]) if k else f) < 1
    vb = G.Scene('x'); vb.kleur = [(c,) * 3 for c in map(tuple, k0.tolist())]; vb.helling = [(h[0], h[1], h[1], h[1]) for h in s0.helling]; na = s1
    _c.update(q=q, kl=kl, k0=k0, vb=vb, na=na, A=rgb(im0, vb), B=rgb(s1.img, s1), info=info, leeg=laag(si, q, potje), pot=laag(si, q, vol), eten={g: laag(si, q, d) for g, d in eten.items()}, krat=laag(si, q, krat)[:, :240] >= 0, podia=podia[:, :240], im0=im0); return _c


ROTS0 = [(168, 190, 182), (108, 138, 140), (78, 106, 116)]
def barst():
    """1 alles trilt, de eerste scheuren  2 vloer en wand breken, de ramen springen  3 de pot komt uit de vloer, de boom groeit  4 de pot is er bijna, licht door de scheuren
    5 HET MOMENT: de kroon schiet door het dak, de wand klapt weg, zon, groenten in de lucht  6 blauwe lucht, groenten vallen in de soep  7 stoom en de laatste blaadjes; daarna finale_grass_1"""
    c_ = _bron(); q, kl, k0, A, B, info = (c_[a] for a in ('q', 'kl', 'k0', 'A', 'B', 'info')); T = lambda n, *i, k=kl: [tuple(int(v) for v in k[q[n] + j]) for j in i]; gr0, gr1 = T('gr', 0, 1, 2, k=k0), T('gr', 0, 1, 2); mu1 = T('mu', 0, 1, 2); glas = [T('wa', 1, k=k0)[0], T('mu', 0, k=k0)[0]]; so = T('so', 0, 1, 2, 3); bu1 = T('bu', 0, 1, 2); st0 = T('st', 1, 2, 3, k=k0); wit = T('wa', 0)[0]
    voor = c_['krat'] | c_['podia']; uit = []; muur = (Y2 < 48) & (X2 > 98) & ~np.isin(c_['im0'][:, :240], [q['st'] + i for i in range(5)] + [q['gr'] + i for i in range(4)])
    def scheur(im, p, w=1, licht=None, masker=None):
        t = im.copy(); pad(t, [(x + 1, y + 1) for x, y in p], mu0l, w); pad(t, p, INKT, w)
        if licht: pad(t, [(x, y) for x, y in p], licht, max(w - 1, 1))
        m = np.ones((112, 240), bool) if masker is None else masker; im[m] = t[m]
    mu0l = ROTS0[0]; vloer = ~voor & (Y2 > 48)
    S1 = [[(104, 12), (112, 17), (118, 15), (126, 22), (133, 20)], [(118, 15), (121, 9)], [(233, 10), (227, 15), (229, 21), (221, 25)], [(150, 9), (147, 15), (152, 20)]]
    S2 = [[(100, 12), (112, 17), (118, 15), (126, 24), (136, 22), (143, 29), (155, 25), (166, 33), (180, 29), (193, 35), (206, 28), (216, 32), (222, 24), (232, 20), (239, 9)], [(118, 15), (121, 9)], [(126, 24), (124, 33), (128, 40)], [(166, 33), (163, 42)], [(180, 29), (177, 18), (181, 10)], [(216, 32), (219, 41), (214, 46)], [(143, 29), (147, 18), (143, 9)]]
    V1 = [[(97, 73), (106, 71), (113, 74), (121, 88), (117, 95)], [(113, 74), (108, 80), (110, 88)], [(60, 74), (52, 79), (40, 78), (33, 84)]]
    def rand(im, d, licht=False):                                                    # brokken vloer om het gat heen, van achter naar voren
        for i, (x, y, r) in enumerate(((60, 71, 4), (69, 75, 5), (80, 78, 5), (93, 79, 5), (105, 78, 6), (117, 74, 5), (126, 68, 4))): klomp(im, x + d * (x - 95) * .06, y, r, i + 5, mu1 if licht else ROTS0, (-.65, -.75))
    # 1
    a = A.copy()
    for p in S1: scheur(a, p, 1, None, muur)
    for p in V1[:2]: scheur(a, p[:3], 1, None, vloer)
    stof(a, [(36, 69, 3), (42, 70, 4), (49, 71, 3)], ROTS0, voor); stof(a, [(107, 68, 4), (113, 67, 3), (101, 69, 3)], ROTS0, voor)
    for x, y, l_, h in ((104, 22, 4, .6), (125, 33, 4.5, 2.2), (30, 14, 4, 1.), (140, 12, 4, -.4), (212, 40, 4, .3), (118, 54, 4, 1.4)): blad(a, x, y, l_, h, gr0)
    uit.append(a)
    # 2
    b = A.copy()
    for p in S2: scheur(b, p, 2, None, muur)
    for p in V1: scheur(b, p, 2, None, vloer)
    for x0, x1 in ((102, 122), (128, 146), (150, 168), (186, 204), (208, 226)): m = (Y2 < 9) & (X2 > x0 + 2.6 * np.sin(Y2 * .9 + x0)) & (X2 < x1 - 5 + 3.4 * np.sin(Y2 * .7 + x1)) & (Y2 < 8 - 2.5 * np.abs(np.sin(X2 * .21 + x0))) & muur; b[m] = T('bu', 0, k=k0)[0]; e = np.zeros_like(m); e[:, 1:] = m[:, 1:] & ~m[:, :-1]; e[:, :-1] |= m[:, :-1] & ~m[:, 1:]; b[e] = INKT
    for i, (x, y, l_, h) in enumerate(((112, 14, 6, 1.4), (124, 20, 4.5, .7), (137, 13, 6, 2.0), (148, 23, 4, 1.1), (158, 12, 5.5, 1.7), (193, 14, 6, .9), (214, 13, 5.5, 2.2), (228, 27, 4.5, 1.3), (120, 37, 4, .4), (132, 34, 5, 1.8))): ruit(b, x, y, l_, h, glas)
    stof(b, [(70, 72, 5), (80, 74, 5), (90, 72, 6), (102, 73, 7), (113, 71, 6), (122, 68, 4)], ROTS0, voor); m = np.hypot((X2 - 97) / 24., (Y2 - 72) / 5.) < 1
    for i, (x, y, r) in enumerate(((84, 64, 5), (97, 59, 6), (110, 62, 5), (120, 58, 3), (104, 50, 3))): klomp(b, x, y, r, i + 2, ROTS0, (-.65, -.75))
    for x, y, l_, h in ((106, 34, 4.5, 1.6), (22, 18, 4.5, .6), (228, 42, 4.5, 2.), (142, 44, 4.5, .2)): blad(b, x, y, l_, h, gr0)
    uit.append(b)
    # 3 en 4: de pot duwt de vloer open
    for d, licht in ((22, False), (7, True)):
        e = A.copy()
        for p in S2: scheur(e, p, 3 if licht else 2, (T('bu', 0)[0] if licht else None), muur)
        for p in V1[2:]: scheur(e, p, 2, None, vloer)
        gat = (Y2 < 74 + 6 * np.sqrt(np.clip(1 - ((X2 - 95) / 40.) ** 2, 0, 1))) & ~voor; hol = (np.hypot((X2 - 95) / 38., (Y2 - 71) / 8.5) < 1) & ~voor; e[hol] = INKT
        plak(e, c_['pot'], kl, 0, d, gat); t = e.copy(); rand(t, 1 + (not licht)); m = ~voor; e[m] = t[m]
        if licht:
            for x0, x1 in ((98, 122), (126, 171), (184, 230)): m = (Y2 < 9) & (X2 > x0) & (X2 < x1) & muur; e[m] = T('bu', 0)[0]
        # takken die alvast door het dak duwen
        bl = ((108, 4, 6, .9), (116, 7, 6, .3), (102, 9, 5, 1.5), (52, 5, 6, 2.3), (44, 8, 6, 2.8)) + (((124, 4, 7, .2), (120, 12, 6, 1.0), (133, 6, 6, .5), (34, 6, 7, 2.9), (25, 9, 6, 2.4)) if licht else ())
        for x, y, l_, h in bl: blad(e, x, y, l_, h, gr0)
        for i, (x, y, l_, h) in enumerate(((139, 30, 5, 1.8), (152, 26, 4, .9), (126, 42, 4.5, .5), (199, 25, 5, 1.2), (224, 40, 5, 2.)) if not licht else ((147, 42, 3.5, .2), (229, 47, 4, 2.6))): ruit(e, x, y, l_, h, glas)
        for i, (x, y, r) in enumerate(((60, 56, 4), (124, 50, 5), (134, 60, 3.4), (52, 64, 3)) if not licht else ((134, 14, 5), (149, 31, 6), (172, 16, 6), (196, 22, 7), (220, 14, 6), (231, 33, 5), (124, 27, 4))): klomp(e, x, y, r, i + 11, ROTS0, (-.65, -.75))
        t = e.copy(); stof(t, [(50, 72, 4), (58, 74, 5), (124, 74, 5), (116, 78, 5)] + ([(66, 78, 5)] if licht else []), ROTS0, voor); e = t; uit.append(e)
    # 5: het moment
    grp = info['gr'][:, :240]; luchtig = np.isin(grp, ['lucht', 'ver']) ; BL = B.copy()
    zonder = lambda im: plak(im, c_['leeg'], kl, 0, 0, ~voor)
    spull = np.isin(grp, ['mais', 'peen1', 'peen2', 'broc', 'tom1', 'tom2', 'peen1l', 'peen2l', 'lepel'])
    def kaal(im):                                                                      # pot zonder groenten: wat erachter stond, terug uit de zaal zonder pot
        im[:] = np.where((c_['pot'][:, :240, None] >= 0) & ~voor[..., None], leegB, im); zonder(im)
    sk, ik, qk = zaal(1, 'x', met=()); leegB = rgb(sk.img, sk); lelie(sk, ik, qk); LB = rgb(sk.img, sk); LB[:, :40][24:72] = B[:, :40][24:72]
    f = LB.copy(); lucht = np.isin(ik['gr'][:, :240], ['lucht', 'ver']) & (LB != np.array(INKT)).any(-1); f[lucht] = wit; stralen = np.arctan2(Y2 - 11, X2 - 153); f[lucht & (np.sin(stralen * 9 + .4) > .55) & (np.hypot(X2 - 153, Y2 - 11) > 13)] = bu1[0]
    struik = np.char.startswith(ik['gr'][:, :240].astype(str), 'struik'); zonder(f)
    def golf(im, bogen, druppels, bult=5.):
        """opspattende soep: ongelijke golven en bogen die uit het soepvlak komen, met koppen die omslaan en druppels die loskomen; rond belicht"""
        b = [(97 + 27 * t, 46.5 - 2.2 * np.cos(t * 1.5) - bult * .35 * (1 + np.sin(t * 7 + 1)), 3.4 + bult * .30 * (1 + np.sin(t * 7 + 1))) for t in np.linspace(-1, 1, 23)]
        for x, vx, h, r0, r1, t1 in bogen:
            for t in np.linspace(0, t1, 34): b.append((x + vx * t, 45 - h * 4 * t * (1 - t), r0 + (r1 - r0) * min(1, t / t1 * 1.35)))
        zone = np.hypot((X2 - 97) / 31., (Y2 - 43) / 8.6) < 1; M, li = bollen(b, X=X2, Y=Y2); M &= (Y2 < 44) | zone; randje(im, M, INKT); im[M] = so[1]; im[M & (li > .84)] = so[0]; im[M & (li < .30)] = so[2]
        for x, y, r_ in druppels: m, l2 = bollen([(x, y, r_), (x, y - r_ * .5, r_ * .7)], X=X2, Y=Y2); randje(im, m, INKT); im[m] = so[1]; im[m & (l2 > .82)] = so[0]; im[m & (l2 < .28)] = so[2]
    golf(f, ((80, -32, 13, 4.4, 1.6, .74), (90, -17, 23, 5.6, 1.1, .60), (99, 9, 11, 5.6, 2.0, .60), (106, 21, 31, 6.4, 1.0, .62), (114, 34, 12, 4.6, 1.5, .76)), ((60, 26, 2.4), (74, 15, 1.8), (97, 14, 2.6), (103, 22, 1.6), (127, 7, 2.2), (134, 36, 2.0), (56, 47, 1.8), (139, 27, 2.6), (143, 41, 1.6)))
    zonder_rand = c_['leeg'].copy(); zonder_rand[:46] = -1; zonder_rand[(zonder_rand >= q['so']) & (zonder_rand < q['so'] + 4)] = -1; plak(f, zonder_rand, kl, 0, 0, ~voor)
    def zet(im, ix, x, y): ys, xs = np.nonzero(ix[:, :240] >= 0); plak(im, ix, kl, x - int(xs.mean()), y - int(ys.mean()))
    E = c_['eten']
    for g, x, y in (('mais', 52, 27), ('peen1', 67, 13), ('peen2', 58, 43), ('broc', 135, 48), ('tom2', 106, 9), ('tom1', 130, 19)): zet(f, E[g], x, y)
    for i, (x, y, r) in enumerate(((143, 20, 7), (166, 13, 8), (186, 25, 7), (205, 11, 8), (226, 20, 7), (234, 41, 5), (150, 40, 5), (214, 38, 5), (138, 58, 3.4), (222, 58, 4), (108, 66, 3), (20, 84, 4), (110, 94, 4.4))): klomp(f, x, y, r, i + 31, mu1, (-.65, -.75))
    for i, (x, y, l_, h) in enumerate(((133, 7, 6, .4), (154, 27, 5.5, 2.4), (176, 5, 6, 1.1), (196, 41, 5, .2), (218, 28, 5.5, 2.8), (128, 78, 5, .8), (104, 82, 4.5, 2.2), (26, 62, 5, .5), (9, 88, 5, 1.8), (233, 9, 6, 2.))): blad(f, x, y, l_, h, gr1)
    uit.append(f)
    # 6
    h = LB.copy(); zonder(h)
    golf(h, ((76, -20, 6, 3.4, 2.2, .7), (102, 10, 10, 4., 2.2, .55), (116, 20, 6, 3.4, 2., .7)), ((66, 32, 2.2), (92, 30, 1.8), (131, 40, 2.2), (138, 50, 1.6)), 2.5)
    for g, dx, dy in (('mais', -2, -3), ('peen1', 0, -3), ('tom2', 3, -8), ('tom1', -1, -5), ('peen2', 0, -2), ('broc', 4, -7)): plak(h, E[g], kl, dx, dy)
    vr = c_['leeg'].copy(); vr[:44] = -1; vr[(vr >= q['so']) & (vr < q['so'] + 4)] = -1; vr[:46] = -1; plak(h, vr, kl, 0, 0, ~voor); pass
    stof(h, [(140, 47, 5), (148, 42, 8), (159, 45, 7), (172, 46, 6), (184, 44, 7), (196, 40, 9), (208, 45, 7), (218, 47, 5), (152, 35, 5), (200, 33, 5)], bu1, voor | (c_['pot'][:, :240] >= 0))
    for i, (x, y, r) in enumerate(((231, 52, 5), (216, 55, 4), (152, 53, 3.4), (106, 95, 4), (24, 88, 3.4))): klomp(h, x, y, r, i + 51, mu1, (-.65, -.75))
    for i, (x, y, l_, a_) in enumerate(((130, 17, 5.5, 1.), (170, 14, 5, 2.6), (202, 20, 5.5, .3), (232, 30, 5, 1.9), (122, 92, 5, 2.4), (100, 100, 4.5, .4), (18, 72, 5, 1.2), (142, 8, 4.5, .2))): blad(h, x, y, l_, a_, gr1)
    uit.append(h)
    # 7
    j = B.copy()
    stof(j, [(144, 47, 3.4), (150, 45, 4), (157, 47, 3), (201, 46, 3.4), (208, 44, 4.4), (215, 47, 3)], bu1, voor | np.isin(grp, ['rand', 'oor1', 'pot']) | np.char.startswith(grp.astype(str), 'pl'))
    for i, (x, y, l_, a_) in enumerate(((138, 38, 5, 1.7), (207, 17, 5, .6), (118, 88, 5, .2), (24, 80, 5, 2.), (170, 12, 4.5, 1.2))): blad(j, x, y, l_, a_, gr1)
    uit.append(j); return uit


def paletten0(q, pot=True):
    A = lambda a, *i: [q[a] + j for j in i]; k = [q['k_']]; g4 = A('gr', 0, 1, 2, 3)
    return [k + A('mu', 0, 1, 2, 3) + g4[:3] + A('wa', 0, 1, 2, 3) + A('bu', 1) + (A('ij', 0) if pot else g4[3:]), k + A('mu', 0, 1, 2, 3) + A('st', 0, 1, 2, 3) + A('bu', 0, 1) + A('gr', 1, 2) + A('wa', 1),
            k + A('ij', 0, 1) + A('mu', 2) + A('so', 0, 1, 2) + A('st', 1, 2) + A('to', 0, 1) + A('gr', 1, 2) + A('mu', 3), k + A('mu', 0, 2, 3) + g4 + (A('bu', 1) + A('st', 2, 3) if pot else A('bu', 0, 1) + A('st', 3)) + A('pi_', 0, 1) + A('st', 1)]


def beeld(i, _c={}):
    """barstbeeld i als scene zonder films: 1-4 in de kleuren van de zaal vooraf, 5-7 in de kleuren van stand 1"""
    if not _c: _c['b'] = barst()
    b, q, src = _c['b'][i - 1], _bron()['q'], _bron()['vb' if i < 5 else 'na']; s = G.Scene('finale_grass_b%d' % i); s.kleur = [(tuple(c[0]),) * 3 for c in src.kleur]; s.helling = [(h[0], h[1], h[1], h[1]) for h in src.helling]
    s.schaduw = [(48, 70, 84) if i < 5 else (56, 78, 84)] * 3; s.zacht = True; s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.paletten = paletten0(q, i > 2) if i < 5 else paletten(q)
    if i == 5: s.paletten[2] = [{q['ij'] + 2: q['mu'] + 3, q['dm']: q['mu'] + 1}.get(k, k) for k in s.paletten[2]]          # muur achter de pot blijft muurkleur
    kl = np.array(s.kleur)[:, 0].astype(int); ks = np.array(sorted({k for p in s.paletten for k in p} - {L})); uit = np.full((H, W), L, s.img.dtype); v = s.verloop(0).astype(np.uint8); t = b.astype(int)
    d = (((t[:, :, None] - kl[ks]) * np.array([1.0, 1.3, .8])) ** 2).sum(-1); uit[:, :240] = ks[d.argmin(-1)]; uit[:, :240][(b == v[:, None]).all(-1)] = L; uit[:, 240:] = uit[:, 224:240]; uit = tegelruim(uit, q); gr, st = q['gr'], q['st']
    if i < 5:                                                                       # blaadjes voor hout en scheuren: hun lichtste groen zit niet in dat palet
        for y in range(0, 40, 8):
            for x in range(0, W, 8): t = uit[y:y + 8, x:x + 8]; t[(t == gr) & (((t >= st) & (t < st + 4)) | ((t >= q['bu']) & (t < q['bu'] + 2))).any()] = gr + 1
    if 3 <= i <= 5:                                                                 # elke tegel met pot of groente kiest bewust: muur blijft muurkleur, potrand blijft potkleur
        mu, ij, warm = q['mu'], q['ij'], set(s.paletten[2]) | {L}
        for y in range(0, 80, 8):
            for x in range(0, W, 8):
                t = uit[y:y + 8, x:x + 8]; ks_ = set(np.unique(t).tolist())
                if any(ks_ <= set(p) | {L} for p in s.paletten): continue
                if ((t >= q['so']) & (t < q['so'] + 3)).sum() + ((t >= q['to']) & (t < q['to'] + 2)).sum() >= 4:
                    for a, b in ((mu, mu + 1), (mu + 1, mu + 2), (mu + 2, mu + 3), (q['wa'], q['gr'] + 1)):
                        if a not in warm and b in warm: t[t == a] = b
                elif i < 5 and (t == ij + 1).sum() >= 4:
                    if ks_ - {mu, mu + 1} <= warm: t[(t == mu) | (t == mu + 1)] = mu + 3
                    else: t[t == ij + 1] = ij; t[t == q['bu']] = q['bu'] + 1
    s.img[:] = uit; return s


def finale_grass_b1(): return beeld(1)
def finale_grass_b2(): return beeld(2)
def finale_grass_b3(): return beeld(3)
def finale_grass_b4(): return beeld(4)
def finale_grass_b5(): return beeld(5)
def finale_grass_b6(): return beeld(6)
def finale_grass_b7(): return beeld(7)


SCENES = [finale_grass_1, finale_grass_2, finale_grass_b1, finale_grass_b2, finale_grass_b3, finale_grass_b4, finale_grass_b5, finale_grass_b6, finale_grass_b7]


# (beeld, beeldjes, schudden, flits 0-12): voorstel voor FINALES in tools/grounded/gevechtsachtergronden.py; b5 = de laatste Pokemon verschijnt
TEMPO = [('b1', 12, 1, 0), ('b2', 10, 2, 0), ('b3', 11, 3, 0), ('b4', 11, 3, 0), ('b5', 14, 4, 6), ('b6', 12, 2, 0), ('b7', 14, 0, 0)]


def main():
    """vel_finale_grass.png, en met een pad erachter ook de gif in het nagebootste gevechtsscherm"""
    from PIL import Image, ImageDraw, ImageFont
    lees = lambda n: Image.open(f'{HIER}/beeld/{n}_dag.png').convert('RGB'); nm = ['gym_grass_2'] + ['finale_grass_b%d' % i for i in range(1, 8)] + ['finale_grass_1', 'finale_grass_2']
    v = Image.new('RGB', (4 * 728 + 8, 3 * 368), (24, 24, 32)); d = ImageDraw.Draw(v); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    for k, n in enumerate(nm): x, y = 8 + k % 4 * 728, k // 4 * 368; d.text((x, y + 4), n + {'gym_grass_2': ' (de zaal vooraf)', 'finale_grass_b5': ' = hier verschijnt de laatste Pokemon'}.get(n, ''), (240, 240, 240), ft); v.paste(lees(n).resize((720, 336), 0), (x, y + 28))
    v.save(HIER + '/vel_finale_grass.png')
    if len(sys.argv) < 2: return
    P = HIER + '/../../../../graphics/pokemon/'
    def spr(p):
        i = Image.open(P + p); a = np.asarray(i)[:64, :64]; pal = np.array(i.getpalette()[:48]).reshape(-1, 3); return np.dstack([pal[a % 16], np.where(a % 16, 255, 0)]).astype(np.uint8)
    foe, ik = Image.fromarray(spr('pitarex/anim_front.png')), Image.fromarray(spr('blastoise/back.png'))
    def film(n, t):
        s = film.c.setdefault(n, None) or film.c.__setitem__(n, (json_(n))) or film.c[n]; im = s[0].copy()
        for f in s[1]: k = f['volgorde'][(t // f['tempo']) % len(f['volgorde'])]; x, y, b, h = f['vak']; im[y:y + h, x:x + b] = f['b'][k]
        return Image.fromarray(im[:, :240])
    film.c = {}
    def json_(n):
        import json, base64
        d = json.load(open(f'{HIER}/data/{n}.json')); kl = np.array(d['kleur'][0], np.uint8); g = np.array(d['verloop'][0], np.uint8)
        def k(b, y, h, w): a = np.frombuffer(base64.b64decode(b), np.uint8).reshape(-1, w)[:h]; c = kl[a]; m = a == 0; c[m] = np.repeat(g[y:y + h][:, None], w, 1)[m]; return c
        return k(d['img'], 0, 112, 256), [dict(f, b=[k(b, f['vak'][1], f['vak'][3], f['vak'][2]) for b in f['beelden']['0']]) for f in d['films']]
    uit, duur = [], []
    def zet(im, met, ms, schud=0, licht=0., groei=1.):
        a = np.asarray(im).astype(float); a = np.roll(a, schud, 1); a = a + (255 - a) * licht; c = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(c)
        if met: w = max(2, int(64 * groei)); f = foe.resize((w, w), 0); c.paste(f, (176 - w // 2, 68 - w), f)
        c.paste(ik, (32, 50), ik)
        for x0, y0, x1, y1 in ((0, 15, 116, 36), (128, 77, 240, 102)): d.rectangle((x0, y0, x1, y1), (40, 42, 56), (222, 226, 232))
        uit.append(c.resize((720, 336), 0)); duur.append(ms)
    for t in range(0, 60, 6): zet(film('gym_grass_2', t), False, 100)
    for n, bd, sc, fl in TEMPO:
        im = lees('finale_grass_' + n)
        for i in range(0, bd, 3): zet(im, n in ('b5', 'b6', 'b7'), 50, (sc if i // 3 % 2 else -sc), fl / 16 * max(0, 1 - i / 7) if fl else 0, min(1, .35 + i / 8) if n == 'b5' else 1)
    for n, T_ in (('finale_grass_1', 240), ('finale_grass_2', 240)):
        for t in range(0, T_, 5): zet(film(n, t), True, 80)
    uit[0].save(sys.argv[1], save_all=True, append_images=uit[1:], duration=duur, loop=0)


if __name__ == '__main__': main()
