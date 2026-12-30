"""Ronde 6, groep finale_bug: de finale van Joaninha (Bug), docs/concept/GYM_FINALES.md. BEWEGENDE PROEF.
De poort knalt open, de achterwand gaat weg en in de avond rijdt de stoet achterlangs: drie grote praalwagens van papier-mache (Ledinaut, Lanymph, Volcarona).
De stoet is een band (s.banden): alle beeldlijnen BAND schuiven samen, dus daar staat niets stil. Boven de band hangt de lampenslinger, eronder begint de zaal.
Vloer, trommels en podiums komen ongewijzigd uit gym.bug3 (avondkleuren). gym_bug_2 zelf blijft zoals hij is.
Gebruik: python3 bouw.py finale_bug [scene]     daarna python3 finale_bug.py [uit.gif] = vel_finale_bug.png (en de gif)"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
import gym as G
from gym import (Ding, Mat, W, H, L, FOE, ME, xx, yy, KX, F0, OOG, YH, grond, bol3, ei3, doos3, staaf3, draai3, schijf, dx_, op, podium3)

BAND = (10, 52)                                                                   # eerste lijn die schuift, eerste lijn die weer stilstaat (podium begint op 53)
TEMPO_BAND = 5                                                                    # zestiende pixel per beeldje: een ronde duurt 13,7 seconden
PLEK = (40, 128, 216)                                                             # midden van de drie wagens in de band
N = 6                                                                             # filmbeelden per wagen


def basis(avond=True):
    """gym.bug3 zonder te rekenen: scene, dingen en kleurnummers; avond = de kleurstelling van de laatste Pokemon, drie keer gelijk"""
    oud, G.kleurin = G.kleurin, lambda *a, **k: {}
    try: s, _, D, q = G.bug3()
    finally: G.kleurin = oud
    s.kleur = [((c[1] if avond else c[0]),) * 3 for c in s.kleur]; s.vlag = 0; return s, D, q


def eigen(s, q):
    K = lambda *r: s.k(list(r), list(r), list(r))
    q.update(rd=K((255, 132, 100), (236, 56, 58), (170, 28, 62)), wt=K((255, 252, 242), (228, 212, 238), (174, 148, 212)), wd=K((112, 84, 160)), br=K((150, 106, 116), (78, 50, 84)), oo=K((96, 200, 250)), lp=K((255, 250, 190), (236, 140, 60)))
    s.helling = [(y,) + (c,) * 3 for y, c in ((0, (36, 24, 88)), (14, (60, 32, 110)), (28, (132, 52, 136)), (38, (226, 104, 132)), (43, (255, 168, 118)), (44, (92, 54, 120)), (51, (118, 62, 132)), (52, (196, 92, 148)), (66, (142, 54, 140)), (111, (72, 30, 104)))]
    s.schaduw = [(58, 24, 88)] * 3; s.zacht = True; return q


# ---------------------------------------------------------------- de praalwagens
def scheef(p, c, h):
    """plaats ten opzichte van c, gedraaid over h in het beeldvlak"""
    x, y = p[0] - c[0], p[1] - c[1]; return x * np.cos(h) + y * np.sin(h), y * np.cos(h) - x * np.sin(h), p[2] - c[2]


def wagen(welk, f, q):
    """een praalwagen op x 120, staand op beeldlijn 51. f = 0..1 = plek in de beweging. Geeft de dingen en de plekken van de lampjes"""
    k_, rd, wt, wd, br, ge, ro, oo = (q[a] for a in ('k_', 'rd', 'wt', 'wd', 'br', 'ge', 'ro', 'oo')); g = grond(120, 49.5); cz = g[2]; D = []; u_ = 2 * np.pi * f; P = lambda x, y, z=0.: np.array([x, y, cz + z])
    def V(f_, c, r, mat, gr, rand=True): D.append(Ding(f_, np.array(c, float), r, mat, rand=rand, groep=gr))
    RD, GE, WT, RO = Mat(rd, 3, [.62, .36]), Mat(ge, 4, [.78, .52, .30]), Mat(wt, 4, [.62, .42, .24]) if welk == 1 else Mat(wt, 3, [.60, .36]), Mat(ro + 1, 2, [.5]); KK = Mat(k_, 1)
    def rok(p, n, li):                                                             # geschilderde rok met punten
        e = np.abs((p[0] / .98 + 50) % 1 - .5) * 2; punt = (1 - e) > (1.42 - p[1]) / .72; b = ro + 1 if welk == 1 else rd + 1; return li, np.where(punt, np.where(li > .45, wt, wt + 1), np.where(li > .45, b, b + 1))
    V(lambda p: doos3(p, P(0, 1.02), (3.75, .48, 1.25), .22), P(0, 1.0), 4.1, Mat(wt, 3, [.6, .36], tex=rok), 'bak')
    V(lambda p: doos3(p, P(0, 1.50), (4.0, .17, 1.42), .15), P(0, 1.5), 4.4, GE, 'rand')
    for x in (-2.45, 2.45):
        def wiel(p, x=x): r_ = np.hypot(p[0] - x, p[1] - .62); return np.maximum(r_ - .62, np.abs(p[2] - cz + 1.42) - .14) - .03
        def wtex(p, n, li, x=x): r_ = np.hypot(p[0] - x, p[1] - .62); h = np.arctan2(p[1] - .62, p[0] - x) - u_ / 2; k = np.full(len(li), -1); k[(r_ > .20) & (r_ < .44) & (np.abs(np.sin(h * 2)) > .55)] = k_; return li, k
        V(wiel, P(x, .62, -1.42), .9, Mat(ge, 4, [.70, .46, .28], tex=wtex), 'wiel%d' % x)
    if welk == 0:                                                                  # Ledinaut: boksende held; de voorste twee handschoenen stoten om en om
        a, b = np.sin(u_), -np.cos(u_); kn = .07 * np.cos(u_)
        for j, (c, h, l_) in enumerate((((2.05, 3.30 + .10 * a, .7), .62, 2.0), ((1.95, 2.35, .55), .10, 1.8))):
            V(lambda p, c=c, h=h, l_=l_: ei3(scheef(p, P(*c), h), (0, 0, 0), (l_, .62, .26)), P(*c), l_ + .1, Mat(rd, 3, [.62, .36], tex=lambda p, n, li, c=c, h=h: (li, np.where((lambda w: ((w[0] - .5) ** 2 + (w[1] - .1) ** 2 < .07) | ((w[0] + .35) ** 2 + (w[1] + .05) ** 2 < .07) | (w[1] < -.34))(scheef(p, P(*c), h)), k_, -1))), 'schild%d' % j)
        V(lambda p: ei3(p, P(.15, 2.25), (.85, .95, .70)), P(.15, 2.25), 1.1, Mat(rd, 3, [.62, .36], tex=lambda p, n, li: (li, np.where((np.hypot(p[0] - .35, p[1] - 2.0) < .2) | (np.hypot(p[0] + .35, p[1] - 2.35) < .16), k_, -1))), 'lijf')
        hx, hy = -.75 + .10 * a, 3.18 + kn
        def kop(p): d = ei3(p, P(hx, hy, -.3), (1.18, .92, .90)); return np.minimum(d, np.minimum(np.minimum(staaf3(p, P(hx - .55, hy + .25, -.3), P(hx - 1.75, hy + .85, -.2), .52, .06), staaf3(p, P(hx + .55, hy + .25, -.3), P(hx + 1.75, hy + .90, -.2), .52, .06)), staaf3(p, P(hx, hy + .5, -.3), P(hx + .15, hy + 1.35, -.2), .55, .07)))
        def gez(p, n, li):
            x, y = p[0] - hx, p[1] - hy; k = np.full(len(li), -1); k[(y < -.42) & (np.abs(x) < .75)] = rd
            for e in (-.50, .50): o = ((x - e) / .30) ** 2 + ((y + .10) / .42) ** 2; k[o < 1] = k_; k[(np.hypot(x - e + .08, y - .08) < .14)] = wt
            k[(np.abs(x) / .20 + np.abs(y - .62) / .30) < 1] = k_; return li, k
        V(kop, P(hx, hy + .2, -.3), 2.1, Mat(rd, 3, [.62, .36], tex=gez), 'kop')
        for j, (x0, x1) in enumerate(((-.45, -1.25), (.45, .95))):
            t = P(hx + x1 + .08 * a, 4.72, -.2); m = P(hx + x0 * 1.2, hy + 1.15, -.2); V(lambda p, t=t, m=m, x0=x0: np.minimum(staaf3(p, P(hx + x0, hy + .55, -.2), m, .10), staaf3(p, m, t, .10)), m, 1.3, KK, 'spriet%d' % j, False); V(lambda p, t=t: bol3(p, t, .19), t, .25, Mat(ge, 2, [.5]), 'spriet%d' % j)
        for j, (x, y, z, s0, y0) in enumerate(((-3.0 - .45 * a, 2.95, -.6, -.5, 2.5), (-2.35 - .55 * b, 2.02, -1.0, -.3, 2.1), (1.45, 2.92 + .12 * b, -.8, .6, 2.6), (1.35 + .15 * a, 1.98, -1.1, .5, 2.0))):
            c = P(x, y, z); V(lambda p, c=c, s0=s0, y0=y0: staaf3(p, P(s0, y0, -.4), c, .20), (c + P(s0, y0, -.4)) / 2, 1.7, RD, 'arm%d' % j); V(lambda p, c=c: bol3(p, c, .56), c, .6, WT, 'hand%d' % j)
    if welk == 1:                                                                  # Lanymph: witte krullenmot; de vleugels slaan
        a = np.sin(u_); BR = Mat(br, 2, [.40])
        vt = lambda c, h, r_: (lambda p, n, li: (li + .05 - .22 * (lambda w: (np.abs((w[0] / r_[0]) ** 2 + (w[1] / r_[1]) ** 2 - .42) < .13).astype(float))(scheef(p, P(*c), h)), np.full(len(li), -1)))
        for j, (c, h, r_) in enumerate((((2.15, 3.35 + .22 * a, .5), .52 + .24 * a, (1.75, .86, .20)), ((2.10, 2.42, .3), -.06 + .12 * a, (1.45, .66, .20)), ((-2.35, 3.05 + .14 * a, .7), np.pi - .40 - .24 * a, (1.15, .66, .20)))): V(lambda p, c=c, h=h, r_=r_: ei3(scheef(p, P(*c), h), (0, 0, 0), r_), P(*c), max(r_) + .1, Mat(wt, 4, [.62, .42, .24], tex=vt(c, h, r_)), 'vl%d' % j)
        def krul(p, bl): d = np.array([bol3(p, P(*b_[:3]), b_[3]) for b_ in bl]); return d
        lijf = [(.55, 2.35, 0, .85), (1.15, 2.0, -.2, .62), (-.1, 2.0, -.5, .70), (.6, 1.95, -.8, .50)]; pot = [(-1.75, 1.98, -.7, .42), (-.95, 1.88, -1.0, .44), (.05, 1.86, -1.1, .42), (1.3, 1.90, -.9, .42)]; hy = 3.05 + .07 * np.cos(u_); kp = [(-.65, hy, -.4, .98), (-1.25, hy + .42, -.4, .46), (-.65, hy + .72, -.5, .48), (-.05, hy + .48, -.4, .48), (-1.55, hy - .30, -.4, .42), (.25, hy - .25, -.4, .45)]
        for nm, bl in (('lijf', lijf), ('poot', pot)): V(lambda p, bl=bl: krul(p, bl).min(0), P(0, 2.1, -.4), 2.4, Mat(wt, 4, [.62, .42, .24], tex=lambda p, n, li, bl=bl: (li - .22 * (lambda d: d[1] - d[0] < .09)(np.sort(krul(p, bl), 0)), np.full(len(li), -1))), nm)
        def gez(p, n, li):
            x, y = p[0] + .65, p[1] - hy; d = np.sort(krul(p, kp), 0); k = np.full(len(li), -1)
            for e in (-.48, .40): o = ((x - e) / .27) ** 2 + ((y + .12) / .36) ** 2; k[o < 1] = k_; k[np.hypot(x - e + .06, y - .02) < .16] = wt
            k[(np.abs(x + .04) < .16) & (np.abs(y + .50) < .08)] = br; return li + .06 - .20 * ((d[1] - d[0] < .08) & (y > .25)), k
        V(lambda p: krul(p, kp).min(0), P(-.65, hy, -.4), 1.7, Mat(wt, 4, [.62, .42, .24], tex=gez), 'kop')
        for j, (c, h) in enumerate((((-2.05, 4.12 + .06 * a, -.5), np.pi - .52 - .08 * a), ((.65, 4.20 + .06 * a, -.5), .46 + .08 * a))):
            def veer(p, n, li, c=c, h=h): u, v_, w = scheef(p, P(*c), h); return li, np.where(np.abs(v_) < .07, br, np.where((u * 3.2 + np.abs(v_) * 2.) % 1 < .34, br, br + 1))
            V(lambda p, c=c, h=h: ei3(scheef(p, P(*c), h), (0, 0, 0), (1.25, .50, .18)), P(*c), 1.35, Mat(br, 2, [.4], tex=veer), 'veer%d' % j)
    if welk == 2:                                                                  # Volcarona: zes vleugels als een zon, die open en dicht waaieren
        a = np.sin(u_); C = (0., 2.85, .3)
        for j, (h, l_, br_, z) in enumerate(((1.12 + .08 * a, 1.95, .58, .6), (np.pi - 1.12 - .08 * a, 1.95, .58, .6), (.50 + .13 * a, 3.35, .86, .4), (np.pi - .50 - .13 * a, 3.35, .86, .4), (-.06 + .10 * a, 3.35, .62, .1), (np.pi + .06 - .10 * a, 3.35, .62, .1))):
            def vl(p, h=h, l_=l_, br_=br_, z=z): u, v_, w = scheef(p, P(C[0], C[1], z), h); t = np.clip(u / l_, 0, 1); b_ = br_ * 2.1 * t ** .7 * (1 - t) ** .72 + .02; return np.maximum(np.maximum(np.abs(v_ - .26 * t * t * np.sign(np.cos(h))) - b_, np.abs(w) - .12), np.maximum(-u, u - l_)) * .55
            def vk(p, n, li, h=h, l_=l_, br_=br_, z=z, j=j): u, v_, w = scheef(p, P(C[0], C[1], z), h); t = u / l_; k = np.where(t > (.52 if j < 2 else .74), rd + 1, np.where(t > (.38 if j < 2 else .60), ge + 2, ge + 1)); k = np.where(li < .42, np.where(k == ge + 1, ge + 2, rd + 2), k); k[((t - .50) / .09) ** 2 + ((v_ - .10) / .20) ** 2 < 1] = ge + 3; k[(np.abs(v_) < .06) & (t < .42)] = ge + 2; return li, k
            V(vl, P(C[0] + np.cos(h) * l_ / 2, C[1] + np.sin(h) * l_ / 2, z), l_ / 2 + .5, Mat(ge, 4, [.7, .5, .3], tex=vk), 'zon%d' % j)
        kr = [(-.62, 2.30, -.5, .55), (.62, 2.30, -.5, .55), (0, 2.12, -.8, .68), (-.40, 2.70, -.4, .45), (.40, 2.70, -.4, .45)]; kd = lambda p: np.array([bol3(p, P(*b_[:3]), b_[3]) for b_ in kr])
        V(lambda p: kd(p).min(0), P(0, 2.4, -.5), 1.4, Mat(wt, 3, [.60, .36], tex=lambda p, n, li: (li - .22 * (lambda d: d[1] - d[0] < .08)(np.sort(kd(p), 0)), np.full(len(li), -1))), 'kraag')
        hy = 3.28 + .07 * np.cos(u_)
        for e in (-1, 1): V(lambda p, e=e: staaf3(p, P(e * .30, hy + .35, -.6), P(e * .72, hy + 1.15, -.5), .22, .05), P(e * .5, hy + .7, -.5), .7, RD, 'hoorn%d' % e)
        def gz(p, n, li):
            x, y = p[0], p[1] - hy; k = np.full(len(li), -1); k[np.abs(np.abs(x) - .27) / .20 + np.abs(y - .02 + .35 * (.27 - np.abs(x))) / .17 < 1] = oo; return li, k
        V(lambda p: ei3(p, P(0, hy, -.75), (.56, .62, .50)), P(0, hy, -.75), .7, Mat(k_, 1, tex=gz), 'kop')
    for x, y, R, sd in {0: ((2.95, 2.05, .52, .3),), 1: ((-3.05, 2.0, .50, .2),), 2: ((-2.75, 2.12, .60, .3), (2.75, 2.12, .60, .9))}[welk]:   # dezelfde papieren bloemen als op de wagens in de zaal
        D += G.bloem3(P(x, y, -.95), (0, .45, -1), R, 5, ro + 1 if welk == 1 else wt, Mat(ge, 3, [.7, .45]), sd, 'rond', 0, 2 if welk == 1 else 3)
    n0 = [(120 + F0 * x / (cz - 1.42), YH + F0 * (OOG - 1.22) / (cz - 1.42)) for x in np.linspace(-3.45, 3.45, 9) if abs(abs(x) - 2.45) > .7]
    return D, n0


def laag(s, D, k_, vak=(64, 0, 112, 56)):
    d = np.full((H, W), -1); G.kleurin(s, D, k_, vak, d, 3); m = d >= 0; d[(op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m] = k_; d[:BAND[0]] = -1; return d


def wagenbeeld(s, q, welk, f, _c={}):
    if (welk, f) in _c: return _c[welk, f]
    D, lampen = wagen(welk, f, q); d = laag(s, D, q['k_']); lp, k_ = q['lp'], q['k_']
    for i, (x, y) in enumerate(lampen): x, y = int(x), int(round(y)); d[y - 1:y + 2, x - 1:x + 3] = k_; d[y - 1:y + 1, x:x + 2] = lp + i % 2
    _c[welk, f] = d; return d


# ---------------------------------------------------------------- de zaal met de open achterkant
def slinger(im, q, vast=True):
    """lampenslinger boven de band: een touw met bolle lampjes, loopt rond"""
    lp, k_, mi, ge, ro = (q[a] for a in ('lp', 'k_', 'mi', 'ge', 'ro')); hg = lambda x: 1.2 + 3.2 * 4 * (((x + 20) % 64) / 64) * (1 - ((x + 20) % 64) / 64)
    for x in range(W): im[int(round(hg(x))), x] = k_
    for i, x in enumerate(range(4, W, 8)): y = int(round(hg(x))) + 1; im[y, x - 1:x + 1] = k_; im[y + 1:y + 4, x - 2:x + 2] = k_; im[y + 1:y + 3, x - 1:x + 1] = lp + i % 2; im[y + 3, [x - 2, x + 1]] = L; im[y + 3, x - 1:x + 1] = ge + 2


def touw(im, q):
    """vlaggetjes tussen de wagens; rijden mee"""
    k_, ge, ro, wt = (q[a] for a in ('k_', 'ge', 'ro', 'wt'))
    for a, b in ((PLEK[0] + 32, PLEK[1] - 34), (PLEK[1] + 32, PLEK[2] - 34), (PLEK[2] + 32, PLEK[0] + W - 34)):
        n = b - a
        for x in range(a, b + 1): t = (x - a) / n; y = 38 + int(round(4 * 4 * t * (1 - t))); im[y, x % W] = k_
        for j, m in enumerate((a + n * .30, a + n * .72)):
            m = int(round(m)); t = (m - a) / n; y = 39 + int(round(16 * t * (1 - t)))
            for d, w in enumerate((2, 2, 1, 1, 0)):
                for x in range(m - w, m + w + 1): im[y + d, x % W] = (ge if j else wt) + (x > m)


def vloer(s, D, q):
    """vloer en trommels uit gym.bug3, vanaf de onderkant van de band; plus de podiums van gym_bug_2"""
    cr, ro, ge = (q[a] for a in ('cr', 'ro', 'ge')); d = np.full((H, W), -1); D2 = [D[0]] + [e for e in D if isinstance(e.groep, (int, np.integer)) and 890 <= e.groep < 1100]
    G.kleurin(s, D2, q['k_'], None, d, 3); m = d >= 0; m[:BAND[1]] = False; s.img[m] = d[m]
    def toneel(s, f, X, Y):                                                        # zelfde tekening als in gym_bug_2
        s.img[f < .90] = cr; bin_ = f < .86; s.img[bin_] = ro + 1; s.img[bin_ & op(~bin_, 0, 1)] = ro + 2; b2 = f < .70; s.img[b2] = cr; s.img[b2 & op(~b2, 0, 1)] = cr + 2; s.img[bin_ & ~b2 & op(b2, 0, 1)] = ro
        h = np.arctan2(Y, X); b3 = f < .34 + .15 * np.abs(np.cos(h * 4)); s.img[b3] = cr + 1; s.img[b3 & op(~b3, 0, 1)] = cr + 2; s.img[f < .13] = ge + 1; s.img[(f < .13) & op(f >= .13, 0, -1)] = ge + 2
    vrij = np.zeros((H, W), bool)
    for pt in (FOE, ME):
        zij = podium3(s, pt, toneel, [cr, cr, cr + 1, cr + 2, cr + 3], cr + 3, 3); X = dx_(pt[0]) / pt[2]; h = np.arcsin(np.clip(X, -1, 1)); zk = np.where(np.abs(X) < 1, pt[1] + pt[3] * np.sqrt(np.clip(1 - X * X, 0, 1)), 0); d = yy - zk
        e = np.abs((h * 24 / np.pi + 50) % 1 - .5) * 2; m = zij & (1 - e > (d - 1) / 5.4) & (d > 0); rij_ = np.floor(h * 24 / np.pi + 50).astype(int) % 2 == 0; l = (X > -.1).astype(int) + (X > .62); s.img[m] = np.where(rij_, ro + 1 + np.minimum(l, 2), ge + 1 + np.minimum(l, 2))[m]; vrij |= zij | (schijf(pt) < 1)
    return vrij


def paletten(q):
    A = lambda a, *i: [q[a] + j for j in i]; k = [q['k_']]; lp = A('lp', 0, 1); ge = A('ge', 0, 1, 2, 3)
    return [k + A('rd', 0, 1, 2) + ge + A('wt', 0, 1, 2) + lp + A('oo', 0), k + A('wt', 0, 1, 2) + A('wd', 0) + A('br', 0, 1) + ge[:3] + lp + A('ro', 1, 2), k + A('cr', 0, 1, 2, 3) + A('ro', 0, 1, 2, 3) + ge[:3], k + A('mi', 0, 1, 2) + ge + lp + A('cr', 0, 1, 3) + A('wt', 0)]


def zaal(naam, f=0.):
    s, D, q = basis(); s.naam = naam; eigen(s, q); s.img[:] = L; q['podium'] = vloer(s, D, q); slinger(s.img, q); touw(s.img, q); s.basis = s.img.copy()
    for x in PLEK: s.basis[51, [i % W for i in range(x - 30, x + 31)]] = q['k_']                      # aanraaklijn op straat
    s.img = s.basis.copy()
    for w, x in enumerate(PLEK): zet(s.img, wagenbeeld(s, q, w, f), x - 120)
    s.paletten = paletten(q); s.banden = [(0, 0, 0), (BAND[0], TEMPO_BAND, 0), (BAND[1], 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.kring(q['lp'], 2, 32); return s, q


def zet(im, d, dx): d = np.roll(d, dx, 1); m = d >= 0; im[m] = d[m]


def finale_bug_1():
    s, q = zaal('finale_bug_1'); uit = []
    for i in range(N):
        im = s.basis.copy()
        for w, x in enumerate(PLEK): zet(im, wagenbeeld(s, q, w, i / N), x - 120)
        uit.append(im)
    s.img = uit[0].copy()
    for w, x in enumerate(PLEK): s.film((x - 40, 8, 80, 48), uit, 10, fase=w * 20)
    return s


# ---------------------------------------------------------------- het moment: zes losse beelden
def snipper(im, x, y, soort, kl, vrij=None):
    """een stukje confetti: plat, op zijn kant of schuin, met een schaduwpixel"""
    vorm = (((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)), ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (1, 3)), ((0, 1), (1, 0), (1, 1), (2, 0)), ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2)))[soort % 4]
    if vrij is not None and any(0 <= int(y) + b < H and vrij[int(y) + b, (int(x) + a) % W] for a, b in vorm): return
    for i, (a, b) in enumerate(vorm):
        u, v = (int(x) + a) % W, int(y) + b
        if 0 <= v < H and (vrij is None or not vrij[v, u]): im[v, u] = kl[1] if i >= len(vorm) - 1 - (soort % 4 == 0) else kl[0]


def serpentine(im, x0, y0, x1, y1, n, kl, golf=3.):
    """krullend lint van twee tinten: de voorkant licht, de binnenkant van de krul donker"""
    lg = np.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / lg, (y1 - y0) / lg; stap = np.linspace(0, 1, int(lg * 8)); laatst = []
    for t in stap:                                                                 # lussen: het lint draait om de lijn heen
        a = t * n * 2 * np.pi; g_ = golf * (.55 + .45 * t); o, l_ = g_ * np.sin(a), g_ * .95 * np.cos(a); laatst.append((x0 + (x1 - x0) * t + ux * l_ - uy * o, y0 + (y1 - y0) * t + uy * l_ + ux * o, np.sin(a) > -.2))
    for voor in (False, True):
        for x, y, v in laatst:
            if v == voor:
                for dy in (0, 1):
                    if 0 <= int(y) + dy < H: im[int(y) + dy, int(x) % W] = kl[0] if v else kl[1]


def wolk_confetti(im, n, seed, cx, cy, rx, ry, kls, vrij=None):
    r = np.random.default_rng(seed); gezet = []
    while len(gezet) < n:
        h, d = r.uniform(0, 2 * np.pi), r.uniform(.12, 1) ** .7; x, y = cx + rx * d * np.cos(h), cy + ry * d * np.sin(h)
        if not (0 <= y < H - 4) or any(abs(x - a) < 8 and abs(y - b) < 6 for a, b in gezet): 
            if r.random() < .02: gezet.append((-99, -99))
            continue
        gezet.append((x, y)); snipper(im, x, y, int(r.integers(4)), kls[int(r.integers(len(kls)))], vrij)


def dag(i):
    """1 licht door de kier, de deuren rammelen  2 de poort knalt open  3 de achterwand gaat omhoog, fel licht; allemaal nog in de dagkleuren van gym_bug_2"""
    s0 = G.gym_bug_2(); s = G.Scene('finale_bug_b%d' % i); s.kleur = [(c[0],) * 3 for c in s0.kleur]; s.helling = [(h[0],) + (h[1],) * 3 for h in s0.helling]; s.schaduw = [s0.schaduw[0]] * 3; s.zacht = True; s.paletten = s0.paletten; s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3)
    _, D, q = basis(False); cr, ro, ge, bl, mi, k_ = (q[a] for a in ('cr', 'ro', 'ge', 'bl', 'mi', 'k_')); im = s0.img.copy(); kls = ((ro + 1, ro + 2), (ge + 1, ge + 2), (mi + 1, mi + 2), (bl + 1, bl + 2), (cr, cr + 2)); dx = 171
    podia = (schijf(FOE) < 1) | (schijf(ME) < 1); wit, geel = cr, ge
    if i < 3:                                                                      # poort: binnen de gouden boog
        X = dx_(dx) + .0; b_ = 11.6; boog_ = (np.abs(X) < b_) & (yy < 48) & (yy > 48 - 26 * np.sqrt(np.clip(1 - (X / 12.6) ** 2, 0, 1)) ** .8)
        if i == 1: kier = boog_ & (np.abs(X) < 3.2); im[kier] = geel; im[kier & (np.abs(X) < 1.8)] = wit; lb = (yy > 47) & (yy < 53) & (np.abs(X) < 3 + (yy - 47) * 1.6); im[lb & ~podia] = geel
        else:
            im[boog_] = geel; im[boog_ & (np.hypot(X / 9.5, (yy - 40) / 18.) < 1)] = wit
            for e in (-1, 1): d = boog_ & (X * e > 7.4); im[d] = mi + 1; im[d & (X * e < 8.4)] = k_; im[d & (X * e > 10.4)] = mi + 2
            lb = (yy > 47) & (yy < 53) & (np.abs(X) < 12 + (yy - 47) * 3); im[lb & ~podia] = geel
    if i == 1: wolk_confetti(im, 12, 3, dx, 30, 26, 20, kls, podia)
    if i == 2:
        for a, b, c, n, kl in ((164, 26, 128, 8, kls[0]), (178, 26, 218, 6, kls[3]), (162, 38, 122, 40, kls[2]), (180, 38, 226, 32, kls[1])): serpentine(im, a, b, c, n, 2, kl, 4.)
        wolk_confetti(im, 40, 5, dx, 28, 74, 34, kls, podia)
    if i == 3:
        wag = [d for d in D if isinstance(d.groep, (int, np.integer)) and 720 <= d.groep < 790]; j0, j1 = next(j for j, d in enumerate(D) if d.groep == 720), max(j for j, d in enumerate(D) if d.groep is not None and isinstance(d.groep, (int, np.integer)) and 720 <= d.groep < 790) + 1
        wand = np.full((H, W), -1); G.kleurin(s, D[:j0], k_, None, wand, 3); vl_ = np.full((H, W), -1); G.kleurin(s, [D[0]] + D[j1:], k_, None, vl_, 3); wg = np.full((H, W), -1); G.kleurin(s, D[j0:j1], k_, None, wg, 3); m = wg >= 0; wg[(op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m] = k_
        X = dx_(dx); boog_ = (np.abs(X) < 11.6) & (yy < 48) & (yy > 48 - 26 * np.sqrt(np.clip(1 - (X / 12.6) ** 2, 0, 1)) ** .8); wand[boog_] = wit       # de poort staat al open
        op_ = 27; om_ = yy < 49 - op_; st = np.arctan2(yy - 50, dx_(dx)); licht = np.where(np.sin(st * 15 + .6) > .1, geel, wit); r_ = np.hypot(dx_(dx) / 60., (yy - 46) / 16.); licht[r_ < 1] = wit
        g_ = s0.img; im = np.where(yy < 48, licht, np.where(vl_ >= 0, vl_, g_)); im[om_] = np.roll(wand, -op_, 0)[om_]; im[49 - op_] = k_; im[50 - op_] = ge + 2                      # de wand als decorstuk omhoog
        lb = (yy >= 48) & (yy < 60) & ((im == L) | (im == q['vl'])); im[lb & (yy < 54)] = geel; m = wg >= 0; im[m] = wg[m]; pod = np.zeros_like(podia)
        for k in range(10): pod |= np.concatenate([np.zeros((k, W), bool), podia[:H - k]])
        im[pod] = g_[pod]; tr = (dx_(107) > -14) & (dx_(107) < 27) & (yy > 76) & (yy < 103); im[tr] = g_[tr]
        wolk_confetti(im, 52, 8, 128, 34, 128, 40, kls, podia)
        for a, b, c, n, kl in ((156, 40, 122, 28, kls[0]), (186, 38, 206, 26, kls[3]), (150, 44, 130, 42, kls[2])): serpentine(im, a, b, c, n, 2, kl, 4.)
    s.img = im; return s


def avond(i):
    """4 HET MOMENT: avond, de stoet is er, confetti barst los  5 de confetti dwarrelt  6 de laatste snippers; daarna finale_bug_1. De band schuift al mee"""
    s, q = zaal('finale_bug_b%d' % i, (i - 4) / N); wt, ge, ro, mi = (q[a] for a in ('wt', 'ge', 'ro', 'mi')); kls = ((wt, wt + 1), (ge, ge + 1), (ge + 1, ge + 2), (ro + 1, ro + 2)); dicht = q['podium'] | (yy < 13) | ((yy > 48) & (yy < 55))   # niets over de grens van de band heen
    dicht |= np.isin(s.img, [q['wt'], q['oo']]) & (yy < 48)                          # en niet over de gezichten
    if i == 4:
        for a, b, c, n, kl in ((78, 12, 88, 34, kls[2]), (166, 12, 176, 33, kls[3]), (253, 12, 262, 34, kls[1])): serpentine(s.img, a, b, c, n, 2.5, kl, 3.)       # in de band, tussen de wagens
        for a, b, c, n, kl in ((20, 58, 46, 72, kls[3]), (76, 60, 98, 74, kls[2])): serpentine(s.img, a, b, c, n, 2, kl, 2.6)                                    # op de vloer
        wolk_confetti(s.img, 80, 21, 128, 40, 140, 66, kls, dicht)
    if i == 5: wolk_confetti(s.img, 44, 22, 128, 62, 140, 60, kls, dicht)
    if i == 6: wolk_confetti(s.img, 22, 23, 128, 82, 140, 34, kls, dicht)
    return s


def finale_bug_b1(): return dag(1)
def finale_bug_b2(): return dag(2)
def finale_bug_b3(): return dag(3)
def finale_bug_b4(): return avond(4)
def finale_bug_b5(): return avond(5)
def finale_bug_b6(): return avond(6)


SCENES = [finale_bug_1, finale_bug_b1, finale_bug_b2, finale_bug_b3, finale_bug_b4, finale_bug_b5, finale_bug_b6]
# (beeld, beeldjes, schudden, flits 0-12): voorstel voor FINALES; b4 = de laatste Pokemon verschijnt (bal open na 20 beeldjes)
TEMPO = [('b1', 7, 1, 0), ('b2', 7, 3, 0), ('b3', 7, 2, 0), ('b4', 14, 3, 6), ('b5', 12, 0, 0), ('b6', 12, 0, 0)]


def main():
    """vel_finale_bug.png (alle beelden, en de stand op vier momenten), en met een pad erachter de gif in het nagebootste gevechtsscherm op echt tempo"""
    import json, base64
    from PIL import Image, ImageDraw, ImageFont
    cache = {}
    def lees(n):
        if n in cache: return cache[n]
        d = json.load(open(f'{HIER}/data/{n}.json')); k = lambda b, w: np.frombuffer(base64.b64decode(b), np.uint8).reshape(-1, w); cache[n] = dict(img=k(d['img'], 256)[:112], kl=np.array(d['kleur'][0], np.uint8), g=np.array(d['verloop'][0], np.uint8), banden=d['banden'], kring=d['kring'], films=[dict(f, b=[k(b, f['vak'][2]) for b in f['beelden']['0']]) for f in d['films']]); return cache[n]
    def toon(n, t):
        """een beeldje zoals de game het maakt: films wisselen tegels, daarna schuift elke lijn van de band"""
        d = lees(n); im = d['img'].copy(); kl = d['kl'].copy()
        for f in d['films']: at = (t + f['fase']) % (f['tempo'] * len(f['volgorde'])); x, y, b, h = f['vak']; im[y:y + h, x:x + b] = f['b'][f['volgorde'][at // f['tempo']]]
        for r_, tp in d['kring']: st = t / tp; k = int(st) % len(r_); m = st % 1; kl[r_] = [(d['kl'][r_[(j + k) % len(r_)]] * (1 - m) + d['kl'][r_[(j + k + 1) % len(r_)]] * m).astype(np.uint8) for j in range(len(r_))]
        for (y0, v, _), y1 in zip(d['banden'], [b[0] for b in d['banden'][1:]] + [H]): im[y0:y1] = np.roll(im[y0:y1], -((t * v) >> 4), 1)
        c = kl[im]; m = im == 0; c[m] = np.repeat(d['g'][:, None], 256, 1)[m]; return c[:, :240]
    nm = [('gym_bug_2', 0, ' (de zaal vooraf)')] + [('finale_bug_b%d' % i, 0, ' = hier verschijnt de laatste Pokemon' if i == 4 else '') for i in range(1, 7)] + [('finale_bug_1', t, ' na %.1f s' % (t / 60)) for t in (0, 200, 400, 600, 760)]
    v = Image.new('RGB', (4 * 728 + 8, 3 * 368), (24, 24, 32)); d = ImageDraw.Draw(v); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    for k, (n, t, bij) in enumerate(nm): x, y = 8 + k % 4 * 728, k // 4 * 368; d.text((x, y + 4), n + bij, (240, 240, 240), ft); v.paste(Image.fromarray(toon(n, t)).resize((720, 336), 0), (x, y + 28))
    v.save(HIER + '/vel_finale_bug.png')
    if len(sys.argv) < 2: return
    P = HIER + '/../../../../graphics/pokemon/'
    def spr(p): i = Image.open(P + p); a = np.asarray(i)[:64, :64]; pal = np.array(i.getpalette()[:48]).reshape(-1, 3); return Image.fromarray(np.dstack([pal[a % 16], np.where(a % 16, 255, 0)]).astype(np.uint8))
    foe, ik = spr('ledinaut/anim_front.png'), spr('blastoise/back.png'); uit, duur = [], []
    def scherm(a, met, schud=0, licht=0., groei=1.):
        a = np.roll(a, schud, 1).astype(float); a = a + (255 - a) * licht; c = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(c)
        if met: w = max(2, int(64 * groei)); f = foe.resize((w, w), 0); c.paste(f, (176 - w // 2, 68 - w), f)
        c.paste(ik, (32, 50), ik)
        for x0, y0, x1, y1 in ((0, 15, 116, 36), (128, 77, 240, 102)): d.rectangle((x0, y0, x1, y1), (40, 42, 56), (222, 226, 232))
        uit.append(c.resize((720, 336), 0))
    t = 0
    for _ in range(12): scherm(toon('gym_bug_2', t), False); duur.append(70); t += 4
    for n, bd, sc, fl in TEMPO:
        for i in range(0, bd, 4 if bd > 7 else 3): scherm(toon('finale_bug_' + n, t), n in ('b4', 'b5', 'b6'), (sc if i // 3 % 2 else -sc), fl / 16 * max(0, 1 - i / 9) if fl else 0, min(1, .3 + i / 14) if n == 'b4' else 1); duur.append(60); t += 4
    for _ in range(205): scherm(toon('finale_bug_1', t), True); duur.append(70 if _ % 3 else 60); t += 4
    uit[0].save(sys.argv[1], save_all=True, append_images=uit[1:], duration=duur, loop=0)


if __name__ == '__main__': main()
