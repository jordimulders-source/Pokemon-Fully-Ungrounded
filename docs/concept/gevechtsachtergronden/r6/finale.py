"""Ronde 6, groep finale: de zaal gaat los bij de laatste Pokemon van de leider (docs/concept/GYM_FINALES.md).
Ground, Salvador: de zandloper barst, een stuk zoutwand breekt weg, fel daglicht valt binnen en de zaal loopt in vier standen vol met zand.
De zaal zelf (camera, muren, zandloper, goten, podiums) komt ongewijzigd uit gym.ground3; hier komen gat, zonlicht, zand en breuk erbij.
Gebruik: python3 bouw.py finale [scene]     python3 finale.py = de losse barstbeelden (beeld/finale_ground_barst_1..8.png) en vel_finale.png"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
import gym as G
from gym import (Ding, Mat, W, H, L, FOE, ME, xx, yy, KX, ZW, F0, OOG, YH, grond, naarscherm, veel, smin, bol3, ei3, doos3, staaf3, draai3, glad, kleurin, schoon, schijf, dx_, op, heel, lijn, vlak, straal2)

ZON = np.array([.66, .70, -.16]); ZON = ZON / np.linalg.norm(ZON)                # het daglicht valt van rechtsboven door het gat
GAT = [(6.4, 8.), (7.5, 5.3), (6.7, 4.4), (8.5, 3.3), (8.1, 2.3), (9.7, 1.5), (10.0, .5), (11.6, -.1), (12.8, .5), (14.2, -.2), (15.9, .8), (15.2, 2.2), (16.2, 3.6), (15.4, 8.)]
PIEK = (0., 2.15, 2.2, 2.35, 2.75)                                              # hoogte van de zandhoop onder de zandloper per stand
VLOER = (0., -.34, .02, .24, .44)                                               # zandpeil in de zaal; onder nul ligt de vloer nog bloot
KAP = (0., .04, .16, .32, .48)                                                  # zo hoog mag het zand rond de podiums komen (rand = .6)
MUUR = (0., .25, .75, 1.35, 2.5)                                                # extra hoogte tegen de achterwand


ZAAL = {2: dict(peil=.02, kegel=(2.35, .74), goot=(1.9, 1.25), links=1.25, rots=1.8, rechts=.75, mid=.25, kris=.15, rails=(2.6, 8.)),
        3: dict(peil=.24, kegel=(2.75, .62), goot=(2.35, .64), links=2.5, rots=2.6, rechts=1.35, mid=.75, kris=1.05, rails=(1.9, 4.6)),
        4: dict(peil=.46, kegel=(3.15, .54), goot=(3.05, .58), links=4.05, rots=3.6, rechts=2.1, mid=1.35, kris=1.95, rails=None)}


def vol_h(x, z, n):
    """stand 2-4: de zaal loopt vol. Kegels onder de zandloper en de goten, en hellingen die tegen de wanden oplopen"""
    k = ZAAL[n]; cx, cz = G_C; mx = lambda a, b, r_: -smin(-a, -b, r_)
    kegel = lambda a, b, h, st: h - st * (np.sqrt((x - a) ** 2 + ((z - b) * .92) ** 2 + .05) - .22)
    h = k['peil'] + .09 * np.sin(x * .42 + 1.1 + .14 * z) + .04 * np.sin(x * .9 - z * .3); lob = 1 + .03 * np.sin(x * .62 + 2.6 + .3 * z)
    h = mx(h, k['links'] * lob - .56 * (51.6 - z) - .62 * np.clip(x + 9.4 + .30 * (51.6 - z), 0, 99), .25)                                   # tegen de linker zoutwand
    h = mx(h, k['rots'] * lob - .52 * (56.4 - z) - .40 * np.clip(x - 7.4 + .55 * (56.4 - z), 0, 99) - .22 * np.clip(-1.5 - x + .3 * (56.4 - z), 0, 99) , .25)                                  # tegen de rotswand
    h = mx(h, k['rechts'] - .55 * np.clip(50.5 - z, 0, 99) - .22 * np.abs(x - 11.2), .3)                                 # wat door het gat naar binnen golft
    for a, b, h_, st in ((cx, cz - .2, *k['kegel']), (G1[0], G1[2], *k['goot']), (G2[0], G2[2], *k['goot']), (-.3, 34.3, k['mid'], .32)): h = mx(h, kegel(a, b, h_, st), .10)
    h = mx(h, k['kris'] * np.exp(-((x + 6.9) ** 2 + (z - 33.9) ** 2) / 6.6), .12)
    if n == 2:
        for g in (G1, G2): h = mx(h, kegel(g[0], g[2], 1.0, .34), .10)                                                  # zand dat over de rand van de bak op de vloer ligt
    buiten_ = np.where(x < -7.2, 51.8, 57.0); h = np.where(z > buiten_, smin(h, k['rechts'] * .75 + .1 - .6 * (z - buiten_), .1), h)            # achter de wand zakt het weg
    ka = k['rails']
    if ka: h = smin(h, -.12 + .62 * np.hypot((x + 11.2) / ka[0], (z - 42.5) / ka[1]) ** 2, .10)
    for a, b, ra, rb in ((5.84, 42., 6.7, 6.0), (-3.84, 27.2, 4.7, 3.9)): e = np.hypot((x - a) / ra, (z - b) / rb); h = smin(h, KAP[n] + np.clip(e - 1, 0, 9) * 2.6, .10)
    return h


def zand_h(x, z, n):
    if n > 1: return vol_h(x, z, n)
    """hoogte van het zand op de vloer in stand n: lage duinen, hopen onder de zandloper, de goten, het gat en in de linkerhoek"""
    cx, cz = G_C; r_ = lambda a, b: np.hypot(x - a, (z - b) * .9); kegel = lambda a, b, h, st: h - st * (np.sqrt(r_(a, b) ** 2 + .12) - .34)
    gang = 1. if n > 1 else 1 - np.clip(1.9 - np.abs(x + 11.1), 0, .5) * 2; h = VLOER[n] + (.22, .13, .12, .12)[n - 1] * np.sin(x * .42 + 1.1 + .14 * z) + .05 * np.sin(x * .9 - z * .3) + MUUR[n] * gang * np.exp(-np.clip(51 - z, 0, 30) / 1.9)
    for a, b, h_, st in ((cx, cz - .2, PIEK[n], (.80, .56, .48, .47)[n - 1]), (G1[0], G1[2], (-9, .95, 1.5, 1.62)[n - 1], .92), (G2[0], G2[2], (-9, 1.0, 1.5, 1.62)[n - 1], .92), (12.2, 51.5, (.8, 1.4, 1.9, 2.9)[n - 1], .46), (-15.6, 43.5, (.35, .9, 1.3, 1.6)[n - 1], .30), (-.3, 34.3, (-9, .30, .62, .95)[n - 1], .30), (-6.9, 34.2, (-9, .1, .75, 1.45)[n - 1], .27), (-11., 52., (-9, .4, 1.2, 2.1)[n - 1], .30)): h = -smin(-h, -kegel(a, b, h_, st), .22)
    ka = [(0, 0), (3.0, 11.), (2.6, 8.), (2.2, 5.5), (1.9, 4.2)][n]; h = smin(h, -.12 + .62 * np.hypot((x + 11.2) / ka[0], (z - 44.5) / ka[1]) ** 2, .10)            # een kuil waar de rails nog bovenkomen
    for a, b, ra, rb in ((5.84, 42., 6.7, 6.0), (-3.84, 27.2, 4.7, 3.9)): e = np.hypot((x - a) / ra, (z - b) / rb); h = smin(h, KAP[n] + .05 * np.sin(x * 1.7) + np.clip(e - 1, 0, 9) * 2.2, .10)
    return np.where(np.hypot((x + 11.2) / (ka[0] + .5), (z - 44.5) / (ka[1] + 1.5)) < 1, h, np.maximum(h, .04)) if n > 2 else h


G_C = tuple(float(v) for v in grond(118, 50.4)[[0, 2]]); G1 = grond(76, 54); G2 = grond(232, 54)


def banken(p, seed, grenzen, lang, bol, sprong, bocht):
    """zelfde banken als gym.banken3, maar het licht komt van rechts"""
    r = np.random.default_rng(seed); g = np.array(grenzen, float); n = len(g); r.uniform(0, sprong, n); lg = r.uniform(*lang, n); fs = r.random(n) * 9; br = r.uniform(-sprong, sprong, (n, 40)) * .8
    v = p[1] + bocht * np.sin(p[0] * .40 + seed); i = np.clip(np.searchsorted(g, v), 1, n - 1); f = np.clip((v - g[i - 1]) / (g[i] - g[i - 1]), 0, 1); X = (p[0] + .22 * np.sin(p[1] * 1.6 + i)) / lg[i] + fs[i]; b = np.floor(X).astype(int); q = (X - b) * lg[i]
    return .17 * np.clip((f - .74) / .1, 0, 1) - .24 * (1 - np.clip((f - .14) / .08, 0, 1)) + .12 * (q > lg[i] - .8) - .15 * (q < .75) + .06 * br[i, b % 40] / sprong
ZB = ([-2.2, 1.35, 3.35, 5.45, 8.4], (3.6, 5.6), .50, .30, .30); RB = ([-2., 1.55, 3.35, 5.9, 8.], (4.2, 7.), .60, .55, .42)


def brok(c, maat, hoek, mat, groep=None):
    """afgebroken brok zout: een scheve kist met een afgeslagen hoek"""
    a, b, d = hoek; R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]]) @ np.array([[np.cos(d), 0, np.sin(d)], [0, 1, 0], [-np.sin(d), 0, np.cos(d)]])
    def f(p): q = [p[i] - c[i] for i in range(3)]; u = [sum(R[i, k] * q[i] for i in range(3)) for k in range(3)]; return np.maximum(doos3(u, (0, 0, 0), maat, .05), (u[0] * .6 + u[1] * .75 - u[2] * .3) - .72 * max(maat))
    return Ding(f, c, float(np.linalg.norm(maat)) + .1, mat, groep=groep)


def scherf(c, rg, l_, w_, mat):
    """puntige glasscherf"""
    e = np.array(rg, float); e /= np.linalg.norm(e); a = np.cross(e, [0, 0, 1.]); a /= np.linalg.norm(a); b = np.cross(a, e)
    def f(p): q = [p[i] - c[i] for i in range(3)]; u, v, w = (sum(q[i] * k[i] for i in range(3)) for k in (a, b, e)); return np.maximum(np.maximum(np.abs(u + .25 * w_ * w / l_) - w_ * np.clip(1 - w / l_, 0, 1.2), np.abs(v) - .09), np.maximum(-w, w - .72 * l_)) * .7
    return Ding(f, np.array(c) + e * l_ / 2, l_ * .7 + w_, mat)


def zaal(n, naam, zon=True, stuk=True):
    """de zaal in stand n (0 = nog geen zand). zon = gat open en daglicht; stuk = zandloper kapot. Geeft alles terug om verder te tekenen"""
    s, _, D, M, q = G.ground3(); s.naam = naam; k_, sa, ro, ho, zd, gl, cx, cz, HG = (q[a] for a in ('k_', 'sa', 'ro', 'ho', 'zd', 'gl', 'cx', 'cz', 'HG'))
    def verf(k, lijst):
        for i, c in enumerate(lijst): s.kleur[k + i] = (c, c, c)
    if zon:
        s.schaduw = [(104, 66, 72)] * 3; s.helling = [(y, a, a, a) for y, a in ((0, (112, 76, 80)), (46, (126, 86, 84)), (70, (142, 98, 90)), (111, (118, 78, 80)))]
        verf(k_, [(52, 28, 48)]); verf(sa, [(255, 255, 246), (250, 236, 226), (206, 190, 220), (158, 140, 194), (112, 94, 156)]); verf(ro, [(240, 186, 132), (186, 126, 96), (130, 84, 80), (86, 52, 64), (52, 28, 48)])
        verf(ho, [(255, 228, 142), (214, 146, 82), (176, 106, 66), (120, 66, 58), (86, 52, 64)]); verf(zd, [(255, 252, 214), (255, 228, 142), (244, 190, 102), (214, 146, 82)]); verf(gl, [(255, 255, 246), (186, 236, 246), (126, 190, 220), (84, 134, 184)])
    else: s.kleur[:] = [(c[0], c[0], c[0]) for c in s.kleur]; s.helling = [(y, a, a, a) for y, a, *_ in s.helling]; s.schaduw = [s.schaduw[0]] * 3
    for d in D:
        if abs(d.c[0] - G2[0]) < 2 and d.c[1] > 1.6 and d.c[2] < 50: d.werp = False               # de goot voor het gat zou een los blok schaduw op het zand geven
    zs = ho + 2; lf = ro; lu = (sa, gl + 1, gl + 2)
    # ---- weg: de lantaarn, de oude zandkegels, en bij breuk de rechterstijl en het glas
    D[:] = [d for d in D if d.groep not in (500, 501, 502) and not (abs(d.c[0] - 10.2) < .6 and d.r < 1.1 and d.c[1] > 2) and not (d.mat.k == zd and d.mat.n == 4 and d.mat.tex is not None)]
    zt = lambda li: np.where(li > .86, zd, np.where(li > .62, zd + 1, np.where(li > .44, zd + 2, np.where(li > .27, zd + 3, zs))))
    voet = [d for d in D if abs(d.c[0] - cx) < .1 and d.c[1] < .9 and d.r > 2.5 and abs(d.c[2] - cz) < 1]                       # de voetplaat: donkerder, zodat het zand erop afsteekt; later ligt hij onder
    if n > 1: D[:] = [d for d in D if d not in voet]
    elif zon:
        for d in voet: d.mat = Mat(ho, 5, [1.2, .74, .52, .26])
    zm = lambda **a: Mat(zd, 4, **a) if a else Mat(zd, 4, tex=lambda p, nn, li: (li, zt(li)))
    def korrel(p, nn, li):
        ph = np.log(p[2]) * 2 * np.pi / .085 + 1.6 * np.sin(p[0] * .55 + 1) + .5 * np.sin(p[0] * 1.4); g = np.sin(p[0] * .37 + p[2] * .21 + 2) > -.05
        sch_ = li < .46; li = np.where(sch_, li - .12, np.minimum(.58 + (nn[0] * .75 + (nn[1] - 1) * .8 - nn[2] * .10) + .3 * (li - .85), .95))
        for a, b, ra, rb in ((5.84, 42., 6.7, 6.0), (-3.84, 27.2, 4.7, 3.9)): e = np.hypot((p[0] - a) / ra, (p[2] - b) / rb); li = np.where(((e < (1.35 if n < 2 else 1.12)) | (e < (2.3 if b > 40 else 1.9)) & (p[2] < b + 2)) & ~sch_, np.clip(li, .5, .6), li)
        li = (np.where(p[0] < -11.5, np.minimum(li, .61), li) if n < 2 else li) - .13 * ((np.sin(ph) > .90) & g & (nn[1] > .85) & ~sch_); return li, zt(li)
    if stuk:
        D[:] = [d for d in D if not (d.groep == 411)]; x = cx + 2.75; hm = M['hout']                         # rechterstijl: een stomp onderaan en een splinter bovenaan
        D += [Ding(lambda p: np.maximum(staaf3(p, (x, .5, cz - .6), (x + .04, 2.0, cz - .6), .34), p[1] - 1.75 - .8 * (p[0] - x) - .16 * np.sin(p[0] * 17)), (x, 1.2, cz - .6), 1.4, hm, groep=411), Ding(lambda p: np.maximum(staaf3(p, (x, 3.6, cz - .6), (x, HG - .5, cz - .6), .34), 3.75 + .9 * (p[0] - x) + .16 * np.sin(p[0] * 15) - p[1]), (x, 4.5, cz - .6), 1.4, hm, groep=412)]
        for y in (.95, HG - .95): D.append(Ding(lambda p, y=y: ei3(p, (x, y, cz - .6), (.52, .27, .52)), (x, y, cz - .6), .6, M['zand'], groep=411))
    if zon:
        gat = lambda p, m=0.: veel(p[0] - .10 * np.sin(p[1] * 5 + p[2]), p[1], GAT) + m
        f1, f2 = D[1].f, D[2].f; D[1].f = lambda p: np.maximum(f1(p), -gat(p)) * .9; D[2].f = lambda p: np.maximum(np.maximum(f2(p), p[2] - 60), -gat(p, .28)) * .9
        lt = lambda p, li, B, sd: .47 + .30 * (li - .5) + banken(p, sd, *B); rnd = lambda p: .16 * np.clip(1 - np.abs(gat(p)) / .5, 0, 1)
        D[1].mat = Mat(sa, 5, [.90, .66, .45, .27], vrij=True, tex=lambda p, nn, li: (np.where(nn[2] < -.45, lt(p, li, ZB, 11) + rnd(p) + .10 * np.clip((p[0] + 2) / 14, -.6, 1), li + .22 * (nn[0] < -.3) + .1), np.full(len(li), -1)))
        D[2].mat = Mat(ro, 5, [.84, .60, .40, .22], vrij=True, tex=lambda p, nn, li: (np.where(nn[2] < -.45, lt(p, li, RB, 5) + rnd(p) - .15 * np.clip((p[1] - 4.3) / .8, 0, 1), li + .25 * (nn[0] < -.3) + .1), np.full(len(li), -1)))
        def buitenlucht(p, nn, li):
            x_, y = p[0], p[1]; d = np.hypot(x_ - 17.4, (y - 3.7)); k = np.where(d < 1.35, lu[0], np.where(d < 3.3, lu[1], lu[2])); d1 = .75 + .55 * np.sin(x_ * .42 + 1.9); d2 = -.35 + .5 * np.sin(x_ * .5 + .2); k = np.where(y < d1, zd + 1, k); k = np.where((y < d1) & (y > d1 - .32), zd, k); k = np.where(y < d2, zd + 2, k); k = np.where((y < d2) & (y > d2 - .3), zd, k); return li, k
        D.append(Ding(lambda p: np.maximum(74 - p[2], np.abs(p[0] - 17) - 10), (17, 2, 74), 14, Mat(gl, 1, tex=buitenlucht), rand=False, werp=False, groep=901))
        D.append(Ding(lambda p: np.maximum((p[1] - .35 - .32 * np.sin(p[0] * .5 + p[2] * .35) - .10 * np.clip(p[0] - 9, 0, 9)) * .7, 58.2 - p[2]), (13, 0, 66), 16, Mat(zd, 4, vrij=True, tex=lambda p, nn, li: (li, np.where(nn[0] * .8 - nn[2] * .4 > .10, zd, np.where(nn[0] < -.10, zd + 2, zd + 1)))), rand=False, werp=False, groep=901))
    if n:
        D.append(Ding(lambda p: (p[1] - zand_h(p[0], p[2], n)) * .55, (0, -500 + 4, 45), 520, zm(tex=korrel), rand=False, groep=900))
        zb = Mat(sa, 5, [.80, .56, .38, .24])
        for a, b, o, m, h in ((206, 53, .3, (.75, .62, .6), (.5, .3, .4)), (216, 51, .55, (.95, .6, .7), (-.35, .2, .9)), (112, 88, .22, (.62, .46, .5), (.28, .25, .5)), (22, 100, .10, (.42, .32, .4), (-.3, .2, .7)))[:4 if n < 3 else 3]: c = grond(a, b); o = max(o, float(zand_h(np.array([c[0]]), np.array([c[2]]), n)[0]) + .12) if a > 200 else o; D.append(brok((c[0], o, c[2]), m, h, zb))
        ms = Mat(gl, 4, [.74, .48, .28], vrij=True)
        for a, b, rg, l_, w_ in ((-1.5, -1.6, (-.5, 1, -.1), 1.15, .30), (1.3, -1.9, (.45, 1, -.1), 1.35, .34), (3.7, -1.9, (.7, .9, -.2), .9, .26)): D.append(scherf((cx + a, max(float(zand_h(np.array([cx + a]), np.array([cz + b]), n)[0]), .5) - .15, cz + b), rg, l_, w_, ms))
    if n == 4:                                                                    # van de rails steken alleen nog twee rechte einden schuin uit het zand, in de richting waarin ze lopen
        for x_, z1, y1 in ((-11.85, 47.0, 1.42), (-10.35, 45.8, 1.12)): D.append(Ding(lambda p, x_=x_, z1=z1, y1=y1: staaf3(p, (x_, .1, 41.), (x_ + .25, y1, z1), .13), (x_, .8, 43.8), 3.2, Mat(sa, 5, tex=lambda p, nn, li: (li, np.where(nn[0] + nn[1] > .9, sa + 2, sa + 3))), groep=430))
    if n in (1,): 
        for g_ in (G1, G2): D.append(Ding(lambda p, g_=g_: (p[1] - (1.5 - .55 * np.hypot(p[0] - g_[0], p[2] - g_[2]))) * .8 if 0 else np.maximum((p[1] - (1.45 - .55 * np.hypot(p[0] - g_[0], p[2] - g_[2]))) * .8, doos3(p, (g_[0], .9, g_[2]), (1.26, .8, .93), .02)), (g_[0], 1., g_[2]), 1.8, zm(), rand=False))
    pr = q['pr']; tand = lambda p, k, m: m * (np.abs((np.arctan2(p[2] - cz, p[0] - cx) * k / np.pi + 50) % 1 - .5) * 2 - .5)
    vol = lambda p: draai3(p, (cx, 0, cz), pr)
    if stuk:
        binnenk = lambda p, nn, li: (li, np.where(np.abs(nn[1]) > .85, gl + 3, -1))
        Gl = [Ding(lambda p: np.maximum(vol(p), 3.35 + tand(p, 4, .5) - p[1]), (cx, 4.2, cz), 2.2, Mat(gl, 4, [.90, .62, .44], vrij=True, tex=binnenk), groep=420), Ding(lambda p: np.maximum(vol(p), p[1] - .72 - tand(p, 4, .7)), (cx, .9, cz), 2.2, Mat(gl, 4, [.90, .62, .44], vrij=True, tex=binnenk), groep=421)]; Gl = Gl[:2 - (n > 2)]
    else: Gl = [Ding(vol, (cx, HG / 2, cz), 3.1, Mat(gl, 4, [.90, .62, .44], vrij=True), groep=420)]
    if n > 1:                                                                     # op het zand alleen schaduw van kristallen, brokken, scherven en de mijnpoort
        for d in D:
            if d.groep != 900 and d.mat.k != gl and d.mat.k != sa or d in D[1:3] or d.groep in (411, 412): d.werp = d.c[0] < -7 and d.mat.k == ho
        if n > 2: D[:] = [d for d in D if not (d.mat.k == sa and d.r < 3 and d.c[1] < 1.6 and min(abs(d.c[0] - G1[0]), abs(d.c[0] - G2[0])) < 1.4 and abs(d.c[2] - G1[2]) < 1.3)]
    oud = G.SOL
    if zon: G.SOL = ZON
    s.img[:] = L; info = kleurin(s, D + Gl, k_)
    if n > 1:                                                                     # wat op een paar kruimels na onder ligt, helemaal weg
        tel = np.bincount(info['idn'][info['idn'] >= 0].ravel(), minlength=len(D) + len(Gl)); weg = [d for d, t in zip(D, tel) if d.mat.k == sa and d.r < 3.2 and t < 34 and d.groep != 430]
        D[:] = [d for d in D if d not in weg]; s.img[:] = L; info = kleurin(s, D + Gl, k_)
    info['glas'] = np.isin(info['idn'], range(len(D), len(D) + len(Gl))); info['D'] = D + Gl
    buit = np.array([d.groep == 901 for d in D + Gl])[np.clip(info['idn'], 0, 999)] & (info['idn'] >= 0); flard = buit & (xx > 222) & (yy > 25); s.img[flard] = ro + 1; buit &= ~flard; rand = np.isin(info['idn'], (1, 2)) & (op(buit, 0, 1) | op(buit, 0, -1) | op(buit, 1, 0) | op(buit, -1, 0)); s.img[rand] = k_
    if n > 1:                                                                     # een doorlopende rand waar zand en wand elkaar raken, en een drempel in het gat
        iz = next(i for i, d in enumerate(D) if d.groep == 900); idn = info['idn']; wand = np.isin(idn, (1, 2)); zp = idn == iz
        def opening(m, bx, by):
            e = m.copy()
            for a in range(-bx, bx + 1):
                for b in range(-by, by + 1): e &= op(m, a, b) | (yy + b < 0)
            u = np.zeros_like(m)
            for a in range(-bx, bx + 1):
                for b in range(-by, by + 1): u |= op(e, a, b)
            return u & m
        dicht = np.zeros_like(zp)
        for a in range(-7, 8):
            for b in range(-5, 6): dicht |= op(zp, a, b)
        punt = wand & ~opening(wand, 3 if n > 3 else 2, 3 if n > 3 else 2) & dicht & (yy > 14) & (xx < 214) & ((xx < 68) | (xx > 150))
        if n > 3: punt |= wand & (xx > 55) & (xx < 68) & (yy > 21)
        idn[punt] = iz; s.img[punt] = zd + 2; wand &= ~punt; zp |= punt                      # losse punten rots of zout onder de zandlijn
        richel = zp & ~opening(zp, 0, 1) & (op(wand, 0, -1) | op(wand, 0, 1) | op(wand, 0, -2)); s.img[richel] = k_; zp &= ~richel
        s.img[wand & (op(zp, 0, -1) | op(zp, 1, 0) | op(zp, -1, 0))] = k_; kam = zp & (op(wand, 0, 1) | op(buit, 0, 1)); s.img[kam] = zd; s.img[buit & op(zp, 0, -1)] = ro + 2
    q.update(zs=zs, lf=lf, lu=lu, M=M, zm=zm); G.SOL = oud; return s, info, q


def podium(s, p, q, n, zon=True):
    """het podium van de zaal, op dezelfde plek; in stand n ligt het zand tegen de zijkant op. Licht van rechts"""
    zd, sa, ro = q['zd'], q['sa'], q['ro']; voor = s.img.copy(); dik = 6; f = schijf(p); X, Y = dx_(p[0]) / p[2], (yy - p[1]) / p[3]; laag = lambda k, d=0: np.roll(np.concatenate([np.full((k, W), 9.), f[:-k]]) if k else f, d, 1)
    zk = np.where(np.abs(X) < 1, p[1] + p[3] * np.sqrt(np.clip(1 - X * X, 0, 1)), 0); d = yy - zk; vrij = (dik, 5, 4, 3, 2)[n]; lijn_ = vrij + .8 * np.sin(xx * .19 + p[0]) * (n > 0)
    sl = (laag(vrij + 2, -5) < 1.) & (f >= 1); s.img[sl] = q['zs'] if n > 1 else ro + 3
    zij = np.zeros((H, W), bool)
    for k in range(1, dik + 1): zij |= laag(k) < 1
    zij &= f >= 1; weg = zij & (d > lijn_); zij &= ~weg; r = np.random.default_rng(3); g = np.cumsum(r.uniform(.6, 1.4, 14)); g = g / g[-1] * np.pi - np.pi / 2; h = np.arcsin(np.clip(X, -1, 1)); i = np.clip(np.searchsorted(g, h), 0, 13)
    l = .62 + .34 * X - .10 * X * X - .035 * np.clip(d - 2, 0, 9); t = 1 + (l < .74).astype(int) + (l < .56) + (l < .40); t = np.clip(t, 1, 4); s.img[zij] = (sa + t)[zij]; naad = zij & (i != np.roll(i, 1, 1)) & (np.abs(X) < .93) & (d > 1); s.img[naad] = (sa + np.minimum(t + 1, 4))[naad]
    ond = zij & ~op(zij | (f < 1), 0, -1); s.img[ond] = sa + 4 if n < 2 else sa + 3
    s.img[f < 1] = sa + 1; m = (f < 1) & (op(f >= 1, 0, -1) | (f > .955)); s.img[m & (X > -.45)] = sa
    b = f < .87; s.img[b] = zd + 1; s.img[b & op(~b, 0, 1)] = zd + 3; s.img[b & op(~b, 0, 2) & ~op(~b, 0, 1) & (X < .7)] = zd + 2; h = np.arctan2(Y, X)
    for a in (.68, .44): e = (f < a) & op(f >= a, 0, 1) & (np.sin(h * 2 + a * 17) > -.55); e |= (f < a) & op(f >= a, 0, -1) & (np.sin(h * 2 + a * 17) > -.55); s.img[e] = zd + 2
    return (f < 1) | zij


def bundel(s, q, info, vrij):
    """het daglicht: een brede baan van het gat naar linksvoor. In de baan wordt elke tint een stap lichter; op de vloer ligt de zon"""
    u = (yy - 4) / 108.; X = KX[xx]; li, re = 178 - 150 * u, 246 - 92 * u; m = (X > li) & (X < re) & (yy > 2) & ~vrij & (info['idn'] >= 0); im = s.img; uit = im.copy(); idn = info['idn']; lucht = np.array([d.groep == 901 for d in info['D']])[np.clip(idn, 0, 999)]
    m &= ~lucht
    for k, n in ((q['sa'], 5), (q['ro'], 4), (q['ho'], 4), (q['zd'], 4)):
        for i in range(1, n): uit[m & (im == k + i)] = k + i - 1
    uit[m & (im == q['zs']) & (idn == [d.groep for d in info['D']].index(900))] = q['zd'] + 3; uit[m & (im == L)] = q['lf']; s.img[:] = uit; return m


def stand(n):
    s, info, q = zaal(n, 'finale_ground_%d' % n); vrij = podium(s, FOE, q, n) | podium(s, ME, q, n); bundel(s, q, info, vrij); return s, info, q, vrij


def films(n):
    N = 6; s, info, q, vrij = stand(n); sa_, ro_ = q['sa'], q['ro']; k_, zd, gl, cx, cz, HG = (q[a] for a in ('k_', 'zd', 'gl', 'cx', 'cz', 'HG')); D = info['D']; idn, p = info['idn'], info['p']
    # zand in de bovenste bol
    binnen = [(r_ - .16 if r_ > .4 else r_ * .5, y) for r_, y in q['pr']]; peil = (0, 4.45, 4.35, 4.25, 4.15)[n]
    def boven(p): r_ = np.hypot(p[0] - cx, p[2] - cz); return np.maximum(np.maximum(draai3(p, (cx, 0, cz), binnen), 3.1 - p[1]), (p[1] - (peil - .42 * np.exp(-(r_ / .6) ** 2) + .05 * r_)) * .8)
    w = np.full((H, W), -1); kleurin(s, [Ding(boven, (cx, 3.9, cz), 2.1, Mat(zd, 4, [.72, .50, .34], vrij=True), rand=False, werp=False)], k_, (96, 8, 48, 32), w, 3); m = info['glas'] & (w >= 0) & (yy < 28); s.img[m] = w[m]
    basis = s.img.copy(); iz = next(i for i, d in enumerate(D) if d.groep == 900); zand = (idn == iz) & ~vrij; x_ = int(round(naarscherm(cx, 0, cz)[0])); hopen = [(cx, cz - .2, 3.2, 90, 150)] + [(g[0], g[2], 2.4, a - 14, a + 14) for g, a in ((G1, 76), (G2, 232))]
    op_ = lambda a, z: float(naarscherm(a, float(zand_h(np.array([a]), np.array([z]), n)[0]), z)[1]); by = int(round(op_(cx, cz - .2))) + 2; bk = [int(round(min(op_(g[0], g[2]) + 1, 43))) for g in (G1, G2)]; beelden = []
    for f in range(N):
        im = basis.copy(); fa = f / N
        for a, b, R, x0, x1 in hopen:                                             # zand dat van de hopen glijdt: tongen die naar beneden schuiven
            r_ = np.hypot(p[0] - a, p[2] - b); h = np.arctan2(p[0] - a, b - p[2]); m = zand & (r_ < R) & (r_ > .7) & (xx >= x0) & (xx < x1) & (yy < 55) & (np.abs(h) < 1.7)
            for j in range(4):                                                    # vier tongen per hoop, elk een smalle boog die uitdijt en onderaan oplost
                ha = -1.25 + .83 * j; u = (fa + j * .37) % 1; rr = .8 + (R - .8) * u; b_ = m & (np.abs(h - ha) < .30 - .16 * u) & (r_ < rr) & (r_ > rr - .34); c = im[b_]; im[b_] = np.where((c >= zd) & (c <= zd + 3), np.maximum(c - 1, zd), c)
        straal2(im, x_, 24, by, (zd, zd + 1, zd + 2), f, N, 7, 0)
        for i, (vx, h_) in enumerate(((-7, 4.5), (6, 5.5), (-4, 6.5), (8, 3.5))):          # opspattend zand
            u = (fa + i * .27) % 1; X_, Y_ = x_ + vx * (.45 + u), by - 1 - 4 * h_ * u * (1 - u) * .8
            if u < .85: im[int(Y_):int(Y_) + 2, int(X_):int(X_) + 2] = zd + (i % 2)
        for i, a in enumerate((76, 232)): straal2(im, a, 14, bk[i], (zd, zd + 1, zd + 2), f, N, 4, 2 + i)
        for i, (x, y, g) in enumerate(((139, 61, 0), (128, 73, 1), (117, 62, 1), (113, 84, 1), (138, 107, 0), (104, 72, 1), (126, 100, 1), (100, 93, 1), (106, 104, 0), (121, 90, 0), (134, 88, 1), (108, 60, 0))):         # stofjes in de lichtbaan: komen op, zakken weg naar linksvoor
            u = (f + i * 5) % N; X_, Y_ = x - u, y + u // 2 + u % 2; vier = ((0, 0), (1, 0), (0, 1), (1, 1)); ster = ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2))
            for a, b in {0: ((0, 0),), 1: vier if g else ((0, 0), (1, 0)), 2: ster if g else vier, 3: ster if g else vier, 4: vier if g else ((0, 0), (1, 0)), 5: ((0, 0),) if g else ()}[u]:
                if 56 <= Y_ + b < 112 and 88 <= X_ + a < 144 and not vrij[Y_ + b, X_ + a] and im[Y_ + b, X_ + a] in (L, ro_, ro_ + 1, ro_ + 2, zd + 1, zd + 2, zd + 3): im[Y_ + b, X_ + a] = sa_
        beelden.append(im)
    s.img = beelden[0].copy(); s.film((88, 16, 64, 40), beelden, 7); s.film((88, 56, 56, 56), beelden, 11)
    for i, a in enumerate((64, 216)): s.film((a, 8, 24, 48), beelden, 7, fase=11 * i + 5)
    A = lambda k, *i: [k + j for j in i]; Z = A(zd, 0, 1, 2, 3); sa, ro, ho = q['sa'], q['ro'], q['ho']
    D4 = [zd + 1] + A(ro, 1, 2, 3) if n == 1 else Z
    s.paletten = [[k_] + A(sa, 0, 1, 2, 3, 4) + A(ro, 0, 1, 2, 3) + Z, [k_, sa] + A(ho, 2, 3) + A(ro, 0, 1, 2, 3) + A(gl, 1, 2) + Z, [k_, sa] + A(gl, 1, 2, 3) + A(ho, 2, 3) + A(ro, 1, 2, 3) + Z, [k_] + A(sa, 0, 1, 2, 3, 4) + [ho + 2, ho + 3] + A(gl, 1, 2) + D4]
    s.banden = [(0, 0, 0)]; s.deeltjes = (-6, 3, 2, 10, [(255, 250, 220)] * 3); return s
def finale_ground_1(): return films(1)
def finale_ground_2(): return films(2)
def finale_ground_3(): return films(3)
def finale_ground_4(): return films(4)


def beeld(i, _c={}):
    """barstbeeld i als scene zonder films: elke pixel krijgt de dichtstbijzijnde kleur van de zaal vooraf (1-6) of van stand 1 (7-8), met de paletten van die scene"""
    if not _c: _c['b'] = barst(); _c['s'] = (G.gym_ground_2(), finale_ground_1())
    b = _c['b'][i - 1]; bron = _c['s'][i > 6]; s = G.Scene('finale_ground_b%d' % i); s.kleur = [(c[0],) * 3 for c in bron.kleur]; s.helling = [(h[0], h[1], h[1], h[1]) for h in bron.helling]
    s.schaduw = bron.schaduw if i > 6 else [bron.schaduw[0]] * 3; s.zacht = bron.zacht; s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.paletten = [list(p) for p in bron.paletten]
    kl = np.array(s.kleur)[:, 0].astype(int); mag = sorted({k for p in s.paletten for k in p} - {L}); eerst = {}
    for k in mag: eerst.setdefault(tuple(kl[k]), k)
    ks = np.array(list(eerst.values())); uit = np.full((H, W), L, s.img.dtype); v = s.verloop(0).astype(np.uint8); t = b.astype(int)
    d = (((t[:, :, None] - kl[ks]) * np.array([1.0, 1.3, .8])) ** 2).sum(-1); uit[:, :240] = ks[d.argmin(-1)]; uit[:, :240][(b == v[:, None]).all(-1)] = L
    uit[:, 240:] = uit[:, 224:240]; s.img[:] = uit; return s


def finale_ground_b1(): return beeld(1)
def finale_ground_b2(): return beeld(2)
def finale_ground_b3(): return beeld(3)
def finale_ground_b4(): return beeld(4)
def finale_ground_b5(): return beeld(5)
def finale_ground_b6(): return beeld(6)
def finale_ground_b7(): return beeld(7)
def finale_ground_b8(): return beeld(8)


SCENES = [finale_ground_1, finale_ground_2, finale_ground_3, finale_ground_4, finale_ground_b1, finale_ground_b2, finale_ground_b3, finale_ground_b4, finale_ground_b5, finale_ground_b6, finale_ground_b7, finale_ground_b8]


# ================================================================ het moment zelf: zes losse beelden
def rgb(s):
    """scene als kleurbeeld 240x112 (dag)"""
    kl = np.array(s.kleur)[:, 0].astype(np.uint8); o = kl[s.img[:, :240]]; m = s.img[:, :240] == L; o[m] = s.verloop(0).astype(np.uint8)[np.nonzero(m)[0]]; return o


INKT = (52, 28, 48); ZOUT = [(255, 255, 246), (250, 236, 226), (206, 190, 220), (158, 140, 194), (112, 94, 156)]; ZAND = [(255, 252, 214), (255, 228, 142), (244, 190, 102), (214, 146, 82)]; GLAS = [(250, 255, 255), (186, 236, 246), (126, 190, 220), (84, 134, 184)]
Y2, X2 = np.mgrid[0:112, 0:240]


def pad(im, pts, c, d=1):
    """lijn over punten in beeldpunten"""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 2):
            x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            for e in range(d):
                if 0 <= y < 112 and 0 <= x + e < 240: im[y, x + e] = c


def veelhoek(pts):
    """masker van een (niet per se bolle) veelhoek"""
    m = np.zeros((112, 240), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1: m ^= ((y0 > Y2) != (y1 > Y2)) & (X2 < (x1 - x0) * (Y2 - y0) / (y1 - y0) + x0)
    return m


def randje(im, m, c=INKT):
    b = m.copy(); b[1:] |= m[:-1]; b[:-1] |= m[1:]; b[:, 1:] |= m[:, :-1]; b[:, :-1] |= m[:, 1:]; im[b & ~m] = c


def klomp(im, x, y, r, seed, kl, licht=(.75, -.65)):
    """vliegend brok met drie vlakken: licht, midden, schaduw"""
    g = np.random.default_rng(seed); n = 6; h = np.arange(n) * 2 * np.pi / n + g.uniform(-.3, .3, n) + seed; R = r * g.uniform(.75, 1.15, n); p = [(x + a * np.cos(b), y + a * .85 * np.sin(b)) for a, b in zip(R, h)]
    m = veelhoek(p); randje(im, m); c = (x - licht[0] * r * .15, y - licht[1] * r * .15)
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]; v = ((a[0] + b[0]) / 2 - x, (a[1] + b[1]) / 2 - y); w = (v[0] * licht[0] + v[1] * licht[1]) / (np.hypot(*v) + 1e-6); im[veelhoek([a, b, c]) & m] = kl[0 if w > .35 else 1 if w > -.35 else 2]


def splinter(im, x, y, l_, h, b_=.32):
    """vliegende glasscherf: lange driehoek met een lichte kant"""
    c, s_ = np.cos(h), np.sin(h); q = [(x + c * l_, y + s_ * l_), (x - s_ * l_ * b_ - c * l_ * .5, y + c * l_ * b_ - s_ * l_ * .5), (x + s_ * l_ * b_ - c * l_ * .3, y - c * l_ * b_ - s_ * l_ * .3)]
    m = veelhoek(q); randje(im, m); im[m] = GLAS[2]; im[veelhoek([q[0], q[2], (x - c * l_ * .3, y - s_ * l_ * .3)]) & m] = GLAS[0]


def wolk(im, bollen, kl=ZAND, onder=112):
    """stofwolk als een massa: licht langs de rechterbovenrand, schaduw onderaan links, en binnenin een paar bogen die de bollen aangeven"""
    M = np.zeros((112, 240), bool)
    for x, y, r in bollen: M |= np.hypot(X2 - x, (Y2 - y) * 1.1) < r
    schuif = lambda dx, dy: np.pad(M, 12, mode='edge')[12 + dy:124 + dy, 12 + dx:252 + dx]; Z = M & (Y2 < onder); im[Z] = kl[1]
    for i, (x, y, r) in enumerate(bollen):
        e = np.hypot(X2 - x, (Y2 - y) * 1.1) / r; w = (-(X2 - x) * .6 + (Y2 - y) * .8) / r
        if i % 2 == 0: im[Z & (e < 1) & (np.hypot(X2 - x - .28 * r, (Y2 - y + .34 * r) * 1.1) / r > .98) & (w > .2)] = kl[2]
    im[Z & (~schuif(-3, 4) | ~schuif(-1, 3))] = kl[2]; im[Z & (~schuif(-1, 1))] = kl[3]; im[Z & (~schuif(2, -3) | ~schuif(3, -1))] = kl[0]


def spuit(im, x, y, vx, vy, t0, t1, d0, d1, g=.62):
    """een straal zand langs een worpbaan: dik en vol in het midden, dun aan het eind, licht bovenop, met losse korrels voorop"""
    M = np.zeros((112, 240), bool); pt = lambda t: (x + vx * t, y + vy * t + g * t * t / 2)
    for t in np.linspace(t0, t1, 60):
        a, b = pt(t); d = d0 + (d1 - d0) * (t - t0) / (t1 - t0); M |= np.hypot(X2 - a, Y2 - b) < d / 2
    im[M] = ZAND[1]; o = np.zeros_like(M); o[:-1] = M[1:]; hoog = M.copy(); hoog[1:] &= ~M[:-1]; laag = M.copy(); laag[:-1] &= ~M[1:]; im[laag] = ZAND[3]; im[hoog] = ZAND[0]
    for k, t in enumerate((t1 + .7, t1 + 1.5, t1 + 2.5)):
        a, b = pt(t); a, b = int(round(a)), int(round(b)) + k % 2; e = 2 - (k > 1)
        if 0 <= b < 111 and 0 <= a < 239: im[b:b + e, a:a + e] = ZAND[k % 2]


SCHERVEN = [(-3.5, -2.9, 10.5), (-4.6, -1.9, 6.), (3.0, -3.3, 7.), (4.1, -2.5, 11.), (4.7, -.9, 6.5), (3.6, .6, 9.), (-4.7, -.5, 8.), (-3.6, .7, 9.5), (-2.0, 1.5, 5.), (2.0, 1.5, 6.), (-2.6, -3.4, 5.), (5.3, -1.9, 4.5)]   # richting en maat van elke scherf; dezelfde scherven in beeld 3 en 4


def scherven(im, t, spoor):
    for i, (vx, vy, l_) in enumerate(SCHERVEN):
        g = .34; x, y = 118 + vx * t, 33 + vy * t + g * t * t / 2; wy = vy + g * t; h = np.arctan2(wy, vx); n = np.hypot(vx, wy)
        if y > 53: y = 53 - i % 3; h = .2 + i; spoor_ = 0
        else: spoor_ = spoor
        if spoor_: pad(im, [(x - vx / n * l_ * .8, y - wy / n * l_ * .8), (x - vx / n * (l_ * .8 + spoor_), y - wy / n * (l_ * .8 + spoor_))], GLAS[1])                    # bewegingsstreep achter de scherf
        splinter(im, x, y, l_ * (.72 if t < 7 else .6), h, .34)


def barst():
    """1 haarscheurtjes  2 grote barsten, eerste zand  3 het glas ontploft  4 de scherven vallen, het zand komt op gang  5 het zand stort eruit, de eerste scheur in de wand
    6 de scheuren worden breed en het licht komt erdoor  7 de wand breekt weg  8 daglicht en stof; daarna finale_ground_1"""
    s0 = G.gym_ground_2(); A = rgb(s0); s1, i1, q1 = zaal(1, 'x', zon=False); K = rgb(s1); s2 = finale_ground_1(); B = rgb(s2); beelden = []
    bol = np.zeros((112, 240), bool); bol[8:26, 96:140] = (i1['glas'][:, :240] & (Y2 < 26))[8:26, 96:140]; K[bol] = B[bol]
    a = A.copy(); pad(a, [(127, 12), (122, 16), (123, 19), (118, 22), (119, 25)], GLAS[0]); pad(a, [(122, 16), (117, 14), (114, 16)], GLAS[0]); pad(a, [(123, 19), (127, 21)], GLAS[0]); beelden.append(a)
    b = A.copy()
    for p in ([(128, 11), (122, 15), (123, 19), (117, 22), (119, 26), (116, 30), (120, 34), (117, 39), (121, 43)], [(122, 15), (115, 13), (110, 16), (106, 15)], [(123, 19), (129, 21)], [(117, 22), (110, 21), (108, 24)], [(120, 34), (127, 36), (130, 34)], [(117, 39), (110, 38), (107, 41)]): pad(b, [(x + 1, y) for x, y in p], GLAS[3]); pad(b, p, GLAS[0])
    for x, y, d_, l_ in ((129, 21, 1, 7), (107, 24, -1, 6), (130, 34, 1, 5)):          # de eerste straaltjes zand
        for t in range(l_ * 2): X_, Y_ = int(x + d_ * t * .5), int(y + t * t * .07); b[Y_:Y_ + 2, X_:X_ + 1 + (t < 6)] = ZAND[t % 2]
    splinter(b, 134, 14, 3, -.6); splinter(b, 101, 12, 2.5, 3.6); beelden.append(b)
    kapot = A.copy(); vak = np.zeros((112, 240), bool); vak[0:56, 88:152] = True; vak &= Y2 < 55 - 4 * (np.abs(X2 - 118) > 30); kapot[vak] = K[vak]
    hout = np.isin(s1.img[:, :240], [q1['ho'] + i for i in range(5)] + [q1['k_']]) & np.array([k.mat.k == q1['ho'] for k in i1['D']])[np.clip(i1['idn'], 0, 999)][:, :240] & vak
    # 3: de onderste bol ontploft. Het zand spuit achter de stijlen langs, de scherven vliegen ervoor
    c = A.copy(); leeg = vak & (Y2 > 20); leeg &= i1['idn'][:, :240] >= 0; kop = A.copy(); gl0 = np.hypot((X2 - 118) / 17., (Y2 - 38) / 13.) < 1; c[gl0 & (Y2 > 24)] = K[gl0 & (Y2 > 24)]
    for p in ([(128, 11), (122, 15), (123, 19), (117, 22)], [(122, 15), (115, 13), (110, 16), (106, 15)], [(123, 19), (129, 21)], [(117, 22), (110, 21)]): pad(c, [(x + 1, y) for x, y in p], GLAS[3]); pad(c, p, GLAS[0])
    for vx, vy, t1, d in ((-3.6, -1.9, 8.5, 5), (-2.5, -3.3, 8, 4), (-4.1, -.3, 7, 4), (3.8, -1.8, 8.5, 5), (2.7, -3.2, 8, 4), (4.3, -.2, 7, 4), (-1.7, .8, 7, 5), (1.8, .8, 7, 5), (-3.1, -2.6, 9.5, 5), (3.3, -2.5, 9.5, 5)): spuit(c, 118, 35, vx, vy, 1.2, t1, d, 1.4)
    wolk(c, [(111, 48, 6), (118, 46, 7), (126, 48, 6)], onder=52); n = 11; ster = [(118 + (13 if i % 2 == 0 else 6.5) * (1 + .22 * np.sin(i * 2.3)) * 1.15 * np.cos(i * np.pi / n + .1), 36 + (12 if i % 2 == 0 else 6) * (1 + .22 * np.sin(i * 2.3)) * .8 * np.sin(i * np.pi / n + .1)) for i in range(2 * n)]; c[veelhoek(ster)] = ZAND[1]; c[veelhoek([(118 + (x - 118) * .62, 36 + (y - 36) * .62) for x, y in ster])] = ZOUT[0]
    c[hout & (X2 < 104)] = K[hout & (X2 < 104)]; pl = (X2 > 133) & (X2 < 147) & (Y2 < 48); hA = pl & (np.abs(A.astype(int) - K.astype(int)).sum(-1) > 0) & (Y2 > 9); c[hA] = A[hA]                                                               # de rechterstijl staat hier nog, met een barst
    pad(c, [(137, 26), (140, 28), (142, 26), (145, 29)], INKT); pad(c, [(137, 27), (140, 29), (142, 27), (145, 30)], ZAND[0]); scherven(c, 6.8, 7); beelden.append(c)
    # 4: de scherven vallen, de stijl knapt, het zand loopt leeg op de voet
    d = kapot.copy(); straal = np.s_[25:40, 113:123]; z_ = (B[straal][..., None, :] == np.array(ZAND[:3])).all(-1).any(-1); d[straal][z_] = B[straal][z_]; vol = d.copy()
    for i, (vx, vy, t0) in enumerate(((-3.6, -1.9, 7.6), (3.8, -1.8, 7.6), (-2.5, -3.3, 9.6), (2.7, -3.2, 9.6))):                    # de stralen breken: korte kwasten die vallen en losse korrels
        for k in range(2): spuit(d, 118 + (k - 1) * 1.5, 35, vx * (1 - .16 * k), vy, t0 + 1.7 * k, t0 + 1.7 * k + 1.1 - .3 * k, 3.6 - .8 * k, 1.4)
    klomp(d, 149, 30, 4, 3, [(214, 146, 82), (176, 106, 66), (120, 66, 58)]); wolk(d, [(104, 52, 5), (112, 50, 6), (121, 49, 7), (130, 51, 6), (137, 53, 4)], onder=56); scherven(d, 10.5, 4); beelden.append(d)
    # 5: het zand stort over de rand; de eerste scheur in de wand
    omtrek = [tuple(float(k) for k in naarscherm(x, y, 56.6)[:2]) for x, y in GAT]; omtrek = [(x, max(y, -2)) for x, y in omtrek]; mid = (203, 17); muur = np.isin(i1['idn'][:, :240], (1, 2))
    e = vol.copy(); wolk(e, [(86, 50, 6), (152, 50, 7), (97, 47, 8), (142, 46, 9), (108, 45, 9), (129, 43, 9), (118, 45, 10), (159, 53, 4), (79, 53, 4)], onder=57)
    f = e.copy(); scheur = lambda im, p, w, w2: (pad(im, [(x + (w + 1) // 2, y + 1) for x, y in p], INKT, w + 1), pad(im, p, ZOUT[0], w) if w2 else None)
    scheur(f, omtrek[:7], 1, 1); scheur(f, [omtrek[2], (188, 14), mid], 1, 1); scheur(f, [mid, (212, 24), (209, 30)], 1, 0); e[muur] = f[muur]
    for i, (x, y, r) in enumerate(((180, 36, 2.4), (191, 42, 2))): klomp(e, x, y, r, i + 3, ZOUT[1:])
    beelden.append(e)
    # 6: het hele stuk zit los; het licht perst zich erdoor en valt al op de vloer
    e = vol.copy(); u = (Y2 - 4) / 108.; baan = (X2 > 196 - 150 * u) & (X2 < 228 - 92 * u) & (Y2 > 46); podia = (schijf(FOE)[:, :240] < 1) | (schijf(ME)[:, :240] < 1)
    for k in range(1, 7): podia |= np.concatenate([np.full((k, W), 9.), schijf(FOE)[:-k]])[:, :240] < 1
    baan &= ~podia; vl = s0.img[:, :240]; kl0 = np.array(s0.kleur)[:, 0].astype(np.uint8); ro_ = q1['ro']; zd_ = q1['zd']; gelijk = (e == A).all(-1)
    for van, naar in ((L, ro_), (ro_ + 1, ro_), (ro_ + 2, ro_ + 1), (ro_ + 3, ro_ + 2)): e[baan & gelijk & (vl == van)] = kl0[naar]                          # vaste tinten: elke vloerkleur een stap lichter
    wolk(e, [(70, 53, 4), (77, 51, 5), (85, 53, 4), (97, 53, 4), (104, 52, 4), (137, 52, 4), (145, 51, 5), (153, 52, 5), (164, 51, 4), (171, 53, 3)], onder=57)
    f = e.copy(); gat = veelhoek(omtrek)
    for p, w in ((omtrek, 4), ([omtrek[2], (188, 14), mid, (212, 24), omtrek[8]], 3), ([omtrek[12], (218, 10), mid, (196, 26), omtrek[5]], 3)): pad(f, [(x + 2, y + 2) for x, y in p], INKT, w + 1); pad(f, [(x, y + 1) for x, y in p], ZOUT[0], w)
    for p, w in ((omtrek, 4), ([omtrek[2], (188, 14), mid, (212, 24), omtrek[8]], 3), ([omtrek[12], (218, 10), mid, (196, 26), omtrek[5]], 3)): pad(f, p, ZOUT[0], w)
    f[int(mid[1]) - 3:int(mid[1]) + 4, int(mid[0]) - 2:int(mid[0]) + 6] = ZOUT[0]; e[muur] = f[muur]
    for i, (x, y, r) in enumerate(((186, 44, 3.4), (199, 40, 3), (176, 30, 2.6), (208, 46, 4), (168, 44, 2.4), (221, 46, 3))): klomp(e, x, y, r, i + 3, ZOUT[1:])
    beelden.append(e)
    # 7: het gat slaat open: fel licht, brokken zout vliegen de zaal in; de twee zandhoopjes liggen er nog
    hoop = np.zeros((112, 240), bool)
    for x0, x1, y0, y1 in ((94, 130, 85, 101), (203, 240, 85, 105)): h_ = np.zeros_like(hoop); h_[y0:y1, x0:x1] = ((A[..., 0] > 228) & (A[..., 1] > 184) | (A[..., 0] > 210) & (A[..., 2] < 122))[y0:y1, x0:x1]; hoop |= h_
    r_ = hoop.copy(); r_[1:] |= hoop[:-1]; r_[:-1] |= hoop[1:]; r_[:, 1:] |= hoop[:, :-1]; r_[:, :-1] |= hoop[:, 1:]; hoop = r_ & ~podia
    f = B.copy(); f[hoop] = A[hoop]; open_ = gat & np.array([k.groep == 901 for k in i5(1)['D']])[np.clip(i5(1)['idn'], 0, 999)][:, :240]; f[open_] = (255, 255, 236)
    for p in ([(66, 53, 3), (71, 51, 3)], [(86, 50, 3), (90, 52, 2.4)], [(158, 49, 3), (163, 51, 3), (168, 52, 2)]): wolk(f, p, onder=56)          # de laatste plukken stof
    for x, y, r, sd in ((190, 12, 9, 1), (214, 30, 8, 2), (172, 30, 7, 3), (196, 42, 8, 4), (158, 14, 5, 5), (152, 44, 6, 6), (226, 48, 7, 7), (134, 62, 5, 8), (170, 60, 6, 9), (118, 78, 5, 10), (208, 66, 5, 11), (142, 90, 6, 12), (100, 58, 3, 13), (186, 84, 4, 14), (92, 88, 3, 15)): klomp(f, x, y, r, sd, ZOUT[:1] + ZOUT[2:4])
    beelden.append(f)
    # 8: het licht staat, het stof rolt over de vloer en neemt de hoopjes mee
    h = B.copy(); wolk(h, [(237, 42, 11), (222, 36, 9), (207, 42, 12), (192, 38, 7), (182, 45, 9), (170, 43, 6), (161, 48, 6), (150, 50, 4), (214, 50, 8), (196, 51, 7)])
    wolk(h, [(237, 100, 12), (220, 103, 11), (205, 105, 8), (194, 110, 7), (184, 113, 4), (107, 84, 9), (118, 88, 9), (97, 92, 7), (127, 93, 6), (110, 95, 8), (89, 95, 3), (115, 77, 4)])
    for i, (x, y, r) in enumerate(((168, 24, 3), (150, 30, 2.4), (88, 66, 2.4), (140, 72, 3))): klomp(h, x, y, r, i + 20, ZOUT[:1] + ZOUT[2:4])
    beelden.append(h); return beelden


def i5(n, _c={}):
    if n not in _c: _c[n] = zaal(n, 'x')[1]
    return _c[n]


def main():
    from PIL import Image, ImageDraw, ImageFont
    uit = HIER + '/beeld'; b = [Image.fromarray(a) for a in barst()]
    for i, a in enumerate(b): a.save(f'{uit}/finale_ground_barst_{i + 1}.png')
    b = [Image.open(f'{uit}/gym_ground_2_dag.png').convert('RGB')] + [Image.open(f'{uit}/finale_ground_b{i}_dag.png').convert('RGB') for i in range(1, 9)] + [Image.open(f'{uit}/finale_ground_{i}_dag.png').convert('RGB') for i in range(1, 5)]
    nm = ['gym_ground_2 (de zaal vooraf)'] + [f'finale_ground_b{i}' for i in range(1, 9)] + [f'finale_ground_{i}' for i in range(1, 5)]
    v = Image.new('RGB', (5 * 728 + 8, 3 * 368), (24, 24, 32)); d = ImageDraw.Draw(v); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); plek = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13]
    for a, n, k in zip(b, nm, plek): x, y = 8 + k % 5 * 728, k // 5 * 368; d.text((x, y + 4), n, (240, 240, 240), ft); v.paste(a.resize((720, 336), 0), (x, y + 28))
    v.save(HIER + '/vel_finale.png')


if __name__ == '__main__': main()
