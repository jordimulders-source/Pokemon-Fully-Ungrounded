"""Ronde 6, reeks 3, groep binnen 2: labanda (schuilplaats van La Banda) en kantoor (kantoor van de corporatie). Zelfde aanpak en gereedschap als g3_binnen.py.
Gebruik: python3 bouw.py g3_binnen2 [scene]; daarna python3 g3_binnen2.py voor het vel met het gevechtsscherm."""
import copy
from g3_binnen import *
from droom import boomkroon, buis2
from g3_steen import hemellicht
from g3_binnen import rand_, main as vel
PALET = {}
PALET['kantoor'] = [[1, 2, 4, 5, 6, 9, 10, 11, 12, 13, 14, 15, 16, 24], [1, 4, 6, 7, 8, 9, 11, 14, 15, 16, 19, 25, 26, 27], [1, 2, 4, 9, 10, 12, 13, 15, 17, 18, 19, 20, 21, 22], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 19, 24, 25]]
PALET['labanda'] = [[1, 2, 3, 4, 5, 8, 11, 12, 13, 15, 16, 17, 19, 20], [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 16, 17, 18], [1, 4, 5, 6, 7, 12, 18, 22, 25, 26, 27, 28, 29, 30], [1, 3, 4, 5, 6, 7, 10, 11, 17, 18, 21, 22, 23, 24]]


# ================================================================ 1. labanda: een kelder in zwart, wit en rood met een geluidsinstallatie, het embleem op een doek en een rode lamp
EMB = np.asarray(Image.open(os.path.join(HIER, '../../logos/la_banda/r3/1_32.png')).convert('RGBA')).astype(int)


def embleem(u, v):
    """het goedgekeurde logo van La Banda (32 bij 32): 0 = doek, 1 = zwart, 2 = wit, 3 = rood. u naar rechts, v omlaag, beide vanaf het midden"""
    i, j = np.floor(v + 16).astype(int), np.floor(u + 16).astype(int); goed = (i >= 0) & (i < 32) & (j >= 0) & (j < 32); q = EMB[np.clip(i, 0, 31), np.clip(j, 0, 31)]; r, g, a = q[..., 0], q[..., 1], q[..., 3]
    return np.where(~goed | (a < 128), 0, np.where((r > 150) & (g < 110), 3, np.where(r > 150, 2, 1)))


def luidspreker(K, c, w, h, d, hoek, zw, wi, rd, k_, bas, conus):
    """luidsprekerkast als echte doos: ronde uitsparingen met een conus die naar voren komt op de slag. conus = (hoogte, straal)"""
    def f(p):
        k = doos3(p, (0, h / 2, 0), (w, h / 2, d), .7)
        for y, R in conus: r = np.hypot(p[0], p[1] - y); k = mx(k, -mx(r - R, np.abs(p[2] + d) - 2.4 + .9 * np.clip(r / R, 0, 1)))
        for y, R in conus: k = mn(k, ei3((p[0], p[1], p[2]), (0, y, -d + 2.2 - bas), (R * (.42 + .05 * bas), R * (.42 + .05 * bas), 1.7)))
        return k * .8
    def tx(p, nn, li, v):
        vo = nn[2] < -.45; uit = v.copy()
        for y, R in conus:
            r = np.hypot(p[0], p[1] - y); uit = np.where((nn[2] < .2) & (p[2] < -d + 3.5) & (r < R + 1.2), np.where(r > R - .1, wi + 2, np.where(r > R * .80, zw + 3, np.where(r > R * (.385 + .05 * bas), np.where(p[0] * .7 - (p[1] - y) > R * .15 - bas * .6, zw + 1, zw + 2), np.where(-p[0] + (p[1] - y) > 0, rd, rd + 1)))), uit)
        return li, uit
    return K.zet(c, f, h + w, Mat(zw, 4, [.66, .42, .24]), tx, hoek, hoog=h / 2, vlak=6)


def _labanda(bas=0.):
    s = start('labanda', [(0, (132, 112, 116), (142, 104, 100), (84, 62, 86)), (111, (132, 112, 116), (142, 104, 100), (84, 62, 86))], [(74, 58, 72), (78, 50, 62), (42, 30, 52)])
    b = s.img; K = Kamer(88, 41, .24); D = K.D
    k_ = s.k([(20, 14, 24)], [(22, 12, 20)], [(12, 8, 20)])
    zw = kls(s, [(128, 118, 130), (82, 74, 90), (54, 48, 64), (34, 30, 44)], [(148, 116, 116), (92, 70, 80), (58, 44, 58), (36, 26, 40)], [(98, 82, 116), (62, 50, 80), (42, 32, 58), (26, 20, 40)])
    rd = kls(s, [(248, 84, 66), (200, 36, 46), (122, 22, 42)], [(255, 88, 60), (206, 38, 42), (124, 20, 38)], [(250, 70, 66), (184, 28, 50), (100, 14, 42)])
    wi = kls(s, [(255, 246, 228), (224, 208, 192), (166, 148, 148)], [(255, 236, 204), (232, 196, 166), (170, 130, 124)], [(238, 206, 200), (184, 146, 158), (116, 90, 118)])
    mu = kls(s, [(116, 100, 110), (96, 82, 96), (76, 64, 80), (58, 48, 64)], [(126, 96, 98), (104, 78, 86), (82, 60, 72), (62, 44, 58)], [(74, 56, 82), (60, 44, 70), (46, 34, 58), (34, 24, 46)])
    ho = kls(s, [(206, 150, 104), (156, 102, 78), (104, 64, 60)], [(220, 146, 92), (164, 96, 70), (106, 58, 54)], [(142, 94, 98), (100, 62, 80), (64, 38, 60)])
    lu = s.k([(150, 212, 240), (226, 240, 244)], [(246, 132, 104), (255, 206, 128)], [(40, 50, 116), (96, 112, 176)])
    vl = s.k([(110, 92, 100), (84, 68, 82), (214, 196, 178), (164, 98, 98)], [(116, 84, 86), (88, 62, 74), (250, 174, 112), (176, 86, 80)], [(68, 50, 74), (50, 36, 60), (104, 96, 150), (142, 52, 74)])      # voeg, schaduw, raamlicht, rood lamplicht
    mg = s.k([(142, 92, 100)], [(154, 86, 86)], [(124, 44, 70)])                          # rood licht op de muur
    ll = s.k([(255, 244, 206)], [(255, 240, 190)], [(255, 236, 196)])                     # gloeilamp
    ri = s.k([(255, 110, 84), (232, 62, 58), (176, 30, 46), (232, 62, 58)], [(255, 116, 78), (236, 64, 54), (176, 28, 42), (236, 64, 54)], [(255, 104, 88), (232, 48, 62), (156, 20, 48), (232, 48, 62)])       # lichtrand van de dansvloer
    zl = (-.62, .66, -.42); sol = zonrichting(K, zl); W_ = K.wanden(Mat(mu, 4, [.8, .5, .3]))
    # keldervenster hoog in de linkerwand
    RM = (-67., -33., 24., 38.); z0, z1, y0, y1 = RM; zm, ym = (z0 + z1) / 2, (y0 + y1) / 2
    K.zet((0, 0, zm), lambda p: mx(doos3(p, (0, ym, 0), (2.4, (y1 - y0) / 2 + 2.2, (z1 - z0) / 2 + 2.4), .3), -doos3(p, (0, ym, 0), (9, (y1 - y0) / 2, (z1 - z0) / 2), .1)), 30, Mat(ho, 3, [.52, .30]), lambda p, nn, li, v: (li + .1, v), hoog=ym, werp=False, vlak=8)
    K.zet((0, 0, zm), lambda p: np.min([staaf3(p, (1., y0, z), (1., y1, z), .8) for z in (-5.6, 5.6)], 0), 30, Mat(zw + 1, 3, [.5, .3]), None, hoog=ym, werp=False, rand=False)
    # doek met het embleem, aan een stok aan de rechterwand
    DX, DY = 35., 23.
    plooi = lambda x: .8 * np.sin(x * .42 + .6)
    def dk(p): x, y, z = p; return mx(np.abs(z + 2. + plooi(x)) - .7, mx(np.abs(x) - 16.5, np.abs(y - DY) - 17.5 + .5 * np.cos(x * .42))) * .7
    def dt(p, nn, li, v): x, y, z = p; sch = np.cos(x * .42 + .6) > .62; return li, np.where(y < DY - 15.2, rd + 1 + sch, wi + sch)
    dkn = len(D)
    K.zet((DX, 0, 0), dk, 34, Mat(wi, 3), dt, hoog=DY, vlak=2); K.zet((DX, 0, 0), lambda p: staaf3(p, (-19, DY + 18, -2.2), (19, DY + 18, -2.2), 1.2), 34, Mat(ho, 3, [.6, .3]), None, hoog=DY + 18)
    # buizen langs de rechterwand
    for y, rr in ((44., 1.9),): K.zet((90, 0, 0), lambda p, y=y, rr=rr: mn(staaf3(p, (-36, y, -4), (90, y, -4), rr), np.min([mx(np.hypot(p[1] - y, p[2] + 4) - rr - .8, np.abs(p[0] - x) - 1.2) for x in (-20, 14, 48)], 0)), 130, Mat(zw, 4, [.66, .44, .28]), None, hoog=y, werp=False, vlak=8)
    # geluidsinstallatie: een toren rechts, een kast links vooraan
    luidspreker(K, (133., 0, -12.), 11.5, 25., 8.5, .30, zw, wi, rd, k_, bas, ((11.6, 9.0),)); luidspreker(K, (133., 25.2, -12.), 9.5, 15., 7.5, .36, zw, wi, rd, k_, bas * .7, ((7.6, 5.4),))
    X, Z = K.plek(12, 93); luidspreker(K, (X, 0, Z), 10., 26., 8., -K.a - .52, zw, wi, rd, k_, bas, ((10., 7.6), (22.4, 2.9)))
    # bank langs de linkerwand
    bank(K, (1.5, 0, -62), 20, zw, None, 0., ((-11, rd, 0), (10, wi, 0)))
    # platenspeler op een kist
    X, Z = K.plek(106, 80); hk = .22
    def kist(p, nn, li, v): bo, vo, re, l_ = zijden(nn); u = np.where(vo, p[0], p[2]); w_ = np.where(vo, 9., 7.); return li, np.where(bo | (np.abs(p[1] - 5.5) > 4.1) | (np.abs(u) > w_ - 1.7), v, np.where(np.abs(p[1] - 5.5) < .5, ho + 2, np.where(vo, ho + 1, ho + 2)))
    K.zet((X, 0, Z), lambda p: doos3(p, (0, 5.5, 0), (9, 5.5, 7), .4), 16, Mat(ho, 3, [.62, .36]), kist, hk, hoog=5, vlak=6)
    def sp(p, nn, li, v): x, y, z = p; r = np.hypot(x + 1.6, z); return li, np.where((nn[1] > .6) & (y > 13.9), np.where(r < 1.6, rd, np.where((r < 5.2) & (np.abs(r - 3.6) < .5) & (x + 1.6 < 0), zw + 1, k_)), v)
    g = K.groep(); K.zet((X, 0, Z), lambda p: doos3(p, (0, 12.4, 0), (8.2, 1.3, 6.4), .4), 20, Mat(wi, 3, [.62, .38]), None, hk, g, hoog=12, vlak=6); K.zet((X, 0, Z), lambda p: mx(np.hypot(p[0] + 1.6, p[2]) - 5.3, np.abs(p[1] - 13.9) - .5) * .9, 20, Mat(zw, 3), sp, hk, g, hoog=14, vlak=2)
    K.zet((X, 0, Z), lambda p: staaf3(p, (6.6, 14.6, 4.0), (3.0, 14.8, -3.4), .55), 20, Mat(zw, 3, [.5, .2]), lambda p, nn, li, v: (li, np.full(len(li), rd + 1)), hk, g + 900, hoog=15, rand=False)
    # krat met platenhoezen rechts vooraan
    X, Z = K.plek(221, 110); hk = -.62; g = K.groep()
    def kr(p, nn, li, v): bo, vo, re, l_ = zijden(nn); return li, np.where((vo | re) & (np.abs(p[1] - 2.8) < .5), ho + 2, v)
    K.zet((X, 0, Z), lambda p: mx(doos3(p, (0, 2.8, 0), (6.4, 2.8, 5.4), .4), -doos3(p, (0, 6, 0), (5.4, 4.4, 4.4), .2)), 14, Mat(ho, 3, [.62, .36]), kr, hk, g, hoog=3, vlak=6)
    for i_, (kk, hh) in enumerate(((rd, 6.6), (wi, 7.4), (zw, 6.8), (rd, 7.6))): K.zet((X, 0, Z), lambda p, i_=i_, hh=hh: doos3(np.stack([p[0], p[1], p[2] + (p[1] - 4) * .16]), (.4 - i_ * .3, hh / 2 + .6, -3.2 + i_ * 2.0), (4.8, hh / 2, .5), .2) * .9, 16, Mat(kk, 3, [.60, .30]), None, hk, hoog=5, vlak=4)
    # hanglamp met een rode kap
    LX, LY = 170, 11; z = -46.
    lh = K.eh / K.q - (LY - K.O.yh) * K.wereld(84, 0, z)[2] / K.O.f / K.q; LP = (84., lh, z)
    K.zet(LP, lambda p: staaf3(p, (0, 6, 0), (0, 40, 0), .5), 60, Mat(k_, 1, []), None, werp=False, rand=False); pot(K, LP, [(7.4, 0), (6.4, 2.6), (2.6, 6.2), (1.5, 8)], Mat(rd, 3, [.62, .36]), None, werp=False, vlak=8); K.zet((LP[0], LP[1] - .9, LP[2]), lambda p: bol3(p, (0, 0, 0), 3.0), 4, Mat(ll, 1, []), None, werp=False, rand=False)
    r = reken(K.O, D, 400., sol); idn = r['idn']; P = K.kamer(r['p'].reshape(3, -1)).reshape(3, H, W); li = r['li']; RA, RB = idn == W_, idn == W_ + 1; m = idn == -2
    # muren: donker pleister met een zwarte plint; rood licht rond de lamp
    for f, d_ in ((RA, 0), (RB, 0)): t2 = toon(np.where((f is RB) & (P[0] > DX + 14) & (P[0] < DX + 24) & (P[1] > 4), 0., .9), f, (.50,), 60); b[f] = (mu + (1 if f is RA else 0) + t2)[f]; b[f & (P[1] < 9)] = zw + 3 if f is RA else zw + 2; b[f & (np.abs(P[1] - 9.4) < .9)] = rd + 1 + (f is RA)
    lx, ly = K.scherm(LP[0], LP[1] - 4, 0); gl = RB & (np.hypot((xx - lx) / 1.25, yy - ly) < 19) & (P[1] > 10.4); b[gl & (b == mu) & (yy > ly - 5 + np.abs(xx - lx) * .42)] = mg
    gz = RA & (P[2] > z0) & (P[2] < z1) & (P[1] > y0) & (P[1] < y1); b[gz] = lu; b[gz & (P[1] < y0 + 5.5 + 1.2 * np.sin(P[2] * .4))] = lu + 1
    # vloer
    b[m] = L; zv = heel(door_raam(P, norm(zl), [RM]) & m & (r['sch'] > .4), 16); b[zv] = vl + 2; fx, fy = K.scherm(LP[0], 0, LP[2]); gl = m & (np.hypot((xx - fx) / 2.3, yy - fy) < 27) & ~zv; b[gl] = vl + 3
    px, pz = np.floor(P[0] / 40 + .4), np.floor(P[2] / 40 + .2); b[rand_(px, m) | rand_(px, m, 1, 0) | rand_(pz, m) | rand_(pz, m, 1, 0)] = vl; sc = heel(m & (r['sch'] < .5), 14); sc = m & ~heel(m & ~sc, 14); b[sc] = vl + 1
    dansvloer(b, zw, wi, rd, ri, k_, vl + 1)
    inkleur(b, r, D, k_, (W_, W_ + 1)); cx, cy = K.scherm(DX, DY, -2); hel = (K.scherm(DX + 14, DY, -2)[1] - K.scherm(DX - 14, DY, -2)[1]) / (K.scherm(DX + 14, DY, -2)[0] - K.scherm(DX - 14, DY, -2)[0])
    e = embleem(xx - round(float(cx)) + .5, yy - round(float(cy)) - np.round(hel * (xx - cx)) + .5); dm = (idn == dkn) & (b != k_); b[dm & (e == 1)] = k_; b[dm & (e == 2)] = wi; b[dm & (e == 3)] = rd
    b[RA & np.roll(RB, -1, 1)] = mu + 3
    s.kring(ri, 4, 12); ontstip(b); s.kaal = b.copy(); s.K = K; return s


def dansvloer(b, zw, wi, rd, ri, k_, sch):
    """ronde, lage dansvloer: zwart blad met een witte en rode ring, een zijkant met een rode lichtrand die op de maat meeloopt"""
    for p in (FOE, ME):
        f = schijf(p); m = f < 1; la = lambda k: np.concatenate([np.zeros((k, W), bool), m[:H - k]]); al = m.copy()
        for k in range(1, 8): al |= la(k)
        q = la(10) | la(9) | np.roll(la(8), 2, 1); b[q & ~al] = sch; z = al & ~m; u = dx_(p[0]) / p[2]; b[z] = np.where(u < .3, zw + 2, zw + 3)[z]; lr = z & (la(3) | la(4)) & ~(la(1) | la(2)); b[lr] = (ri + (np.floor((np.arcsin(np.clip(u, -1, 1)) / np.pi + .5) * 16).astype(int) % 4))[lr]; b[z & ~np.any([la(k) for k in range(1, 7)], 0)] = k_
        b[m] = zw + 2; b[m & ~la(1)] = wi + 1; b[m & (f < .80) & (f > .70)] = rd + 1; b[m & (f < .66) & (f > .60)] = wi + 2; b[m & (f < .56)] = zw + 1


def labanda():
    s = _labanda(); st = [_labanda(1.6), _labanda(.7)]
    for vak in ((216, 0, 24, 64), (0, 40, 40, 64)): beelden(s, vak, st, 7, [1, 2, 0, 0, 0, 1, 2, 0, 1, 2, 0, 0])
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 2. kantoor: hoog kantoor van de corporatie in petrol, wit marmer en messing, met een glazen wand die uitkijkt op gekapt bos
def _kantoor(slinger=0.):
    s = start('kantoor', [(0, (72, 156, 220), (104, 62, 128), (8, 12, 48)), (6, (128, 196, 232), (200, 88, 116), (18, 26, 74)), (12, (196, 230, 236), (252, 156, 98), (36, 50, 104)), (18, (240, 246, 224), (255, 222, 140), (62, 84, 134)), (111, (240, 246, 224), (255, 222, 140), (62, 84, 134))], [(48, 84, 104), (92, 62, 88), (24, 32, 66)])
    b = s.img; K = Kamer(158, 38, 1.02); D = K.D
    k_ = s.k([(18, 30, 46)], [(38, 20, 42)], [(8, 10, 28)])
    pe = kls(s, [(112, 166, 172), (62, 116, 130), (38, 80, 100), (24, 52, 74)], [(188, 138, 132), (118, 80, 104), (78, 52, 84), (48, 32, 62)], [(66, 92, 130), (36, 54, 92), (24, 36, 70), (14, 22, 48)])
    wi = kls(s, [(246, 252, 250), (206, 224, 226), (152, 180, 190)], [(255, 232, 200), (232, 180, 158), (200, 142, 132)], [(178, 196, 222), (112, 132, 176), (68, 84, 132)])
    me = kls(s, [(255, 226, 132), (222, 164, 72), (146, 98, 58)], [(255, 224, 122), (236, 152, 66), (148, 78, 58)], [(255, 214, 122), (196, 134, 78), (106, 68, 72)])
    aa = kls(s, [(228, 178, 124), (196, 140, 98), (152, 100, 80), (108, 62, 62), (68, 38, 50)], [(248, 168, 104), (206, 116, 82), (154, 76, 70), (110, 48, 58), (70, 30, 48)], [(108, 96, 130), (80, 68, 104), (62, 46, 80), (46, 28, 56), (28, 16, 40)]); ho = aa + 2              # kale grond en, met dezelfde drie donkere tinten, het hout en leer
    bo = kls(s, [(154, 204, 104), (92, 166, 92), (52, 124, 84), (30, 88, 78), (18, 58, 66)], [(226, 186, 92), (138, 142, 82), (88, 104, 82), (58, 70, 80), (38, 44, 66)], [(76, 128, 132), (44, 90, 108), (28, 64, 90), (18, 44, 72), (10, 26, 52)])

    zw = s.k([(240, 88, 72), (150, 48, 56)], [(255, 112, 80), (146, 40, 58)], [(255, 104, 88), (112, 34, 62)]); wa = s.k([(246, 200, 130)], [(255, 206, 140)], [(232, 176, 120)])                 # zwaailicht buiten (aan, uit) en lamplicht
    vl = kls(s, [(86, 130, 144), (106, 152, 164), (92, 104, 118)], [(146, 102, 116), (166, 118, 122), (124, 66, 82)], [(40, 54, 92), (50, 68, 106), (42, 36, 68)]); vo_, sc_, ra2 = pe + 2, pe + 2, wi + 2      # vloer: marmer, ader, spiegeling van het bureau; voeg, schaduw en spiegeling van het raam uit de wandtinten


    zl = (-.72, .50, -.34); sol = zonrichting(K, zl); W_ = K.wanden(Mat(pe, 4, [.8, .5, .3]))
    # glazen wand: zware stijlen en een lage borstwering
    ST = (-12, -58, -104, -150)
    K.zet((0, 0, 0), lambda p: np.min([doos3(p, (0, 30, z), (3.2, 34, 1.8), .3) for z in ST], 0), 190, Mat(pe, 4, [.62, .42, .24]), None, hoog=20, werp=False, vlak=10)
    K.zet((0, 0, -100), lambda p: doos3(p, (1.6, 2., 0), (3.8, 2., 90), .4), 110, Mat(pe, 4, [.66, .40, .24]), None, hoog=2, werp=False, vlak=20)
    # bureau: zwaar blad op twee kastblokken, met messing randen
    X, Z = K.plek(80, 66); hb = -K.a + .30; BH = 12.5; BL = 23.
    def bl_(p, nn, li, v): return li, np.where(nn[1] < .5, me + 1 + (li < .4), v)
    def bk(p, nn, li, v): bo_, vo, re, l_ = zijden(nn); x, y, z = p; a_ = np.abs(np.abs(x) - 13.6); pn = vo & (a_ < 6.) & (y > 1.8) & (y < 10.2); rn = pn & ((a_ > 5.1) | (y < 2.7) | (y > 9.3)); kn = pn & (a_ < .95) & (np.abs(y - 7.) < .75); return li, np.where(kn, me, np.where(rn, ho + 2, np.where(vo, np.where(np.abs(x) < 6.4, ho + 2, ho + 1), v)))
    K.zet((X, 0, Z), lambda p: doos3(p, (0, 5.7, 0), (BL - 2.4, 5.7, 6.6), .4), 32, Mat(ho, 3, [.60, .34]), bk, hb, hoog=6, vlak=6)
    K.zet((X, 0, Z), lambda p: doos3(p, (0, BH, 0), (BL, 1.2, 9.), .5), 34, Mat(wi, 3, [.58, .36]), bl_, hb, hoog=BH, vlak=12)
    blad = len(D) - 1; cs, sn_ = np.cos(hb), np.sin(hb); op = lambda x, z: (X + x * cs + z * sn_, BH + 1.2, Z - x * sn_ + z * cs)
    # stoel met hoge rug achter het bureau: gewelfde rug met oren, drie gestikte banen en armleuningen
    q = op(-1.5, 13); g = K.groep()
    def rug(p): x, y, z = p; w = 7.0 + .9 * np.sin((y - 10) * .16); return smin(doos3((x, y, z), (0, 23, 1.6), (6.6, 12.4, 1.6), 1.8), mn(doos3(p, (-6.8, 27, -.6), (1.3, 6.4, 2.4), 1.2), doos3(p, (6.8, 27, -.6), (1.3, 6.4, 2.4), 1.2)), 1.2)
    def leer(p, nn, li, v): x, y, z = p; vo = nn[2] < -.45; nd = vo & (np.abs(x) < 5.6) & (np.abs((y - 12.4) % 5.6) < .62) & (y > 13) & (y < 34); return li, np.where(nd, ho + 2, np.where(vo & (np.abs(x) < 5.6) & (np.abs((y - 12.4) % 5.6 - 1.2) < .6) & (y > 13) & (y < 34), ho, v))
    K.zet((q[0], 0, q[2]), rug, 34, Mat(ho, 3, [.56, .20]), leer, hb, g, hoog=20, vlak=6); stoel = len(D) - 1
    # bureaulamp van messing: ronde voet, dunne steel, wijde kap
    q = op(-15, 1.5); LP = (q[0], q[1] + 8.6, q[2]); pot(K, q, [(3., 0), (3., .7), (.9, 1.4), (.7, 9)], Mat(me, 3, [.62, .36])); pot(K, LP, [(5.6, 0), (4.9, 1.6), (2.6, 4.2), (1., 5)], Mat(me, 3, [.60, .34]), werp=False, vlak=8); kap = len(D) - 1
    # kogelslinger: vijf ballen aan een beugel; de buitenste zwaaien om de beurt uit
    q = op(13.5, -1); R_ = 1.45; TOP = 10.4; gk = K.groep()
    K.zet(q, lambda p: doos3(p, (0, .7, 0), (8.6, .7, 3.), .3), 13, Mat(ho, 3, [.62, .4]), None, hb, hoog=1)
    K.zet(q, lambda p: np.min([staaf3(p, (-8.1, .7, 0), (-8.1, TOP, 0), .6), staaf3(p, (8.1, .7, 0), (8.1, TOP, 0), .6), staaf3(p, (-8.1, TOP, 0), (8.1, TOP, 0), .6)], 0), 15, Mat(me, 3, [.60, .34]), None, hb, hoog=6, vlak=3)
    for i_ in range(-2, 3):
        a_ = min(slinger, 0) if i_ == -2 else max(slinger, 0) if i_ == 2 else 0.; x0 = i_ * 2 * R_; L_ = 7.; bx, by = x0 + L_ * np.sin(a_), TOP - L_ * np.cos(a_)
        K.zet(q, lambda p, x0=x0, bx=bx, by=by: staaf3(p, (x0, TOP, 0), (bx, by, 0), .22), 15, Mat(k_, 1, []), None, hb, hoog=7, rand=False, werp=False); K.zet(q, lambda p, bx=bx, by=by: bol3(p, (bx, by, -1.2), R_), 15, Mat(wi, 3, [.62, .36]), lambda p, nn, li, v, bx=bx, by=by: (li, np.where(p[0] - bx > R_ * .60, pe + 2, np.where((p[1] - by) - (p[0] - bx) * .8 > .35, wi, np.where((p[1] - by) - (p[0] - bx) * .5 > -.7, wi + 1, wi + 2)))), hb, gk, hoog=4, vlak=1)
    # wereldbol op een marmeren wandtafel met messing schoren: niets raakt de vloer bij het platform
    GX, GY = 74., 15.
    K.zet((GX, 0, -5.4), lambda p: doos3(p, (0, GY - 1., 0), (10., 1.1, 5.4), .4), 16, Mat(wi, 3, [.58, .36]), None, hoog=GY, vlak=6)
    K.zet((GX, 0, -5.4), lambda p: np.min([mx(doos3(p, (e_, GY - 5., 1.6), (.9, 3.4, 3.6), .2), (-(p[1] - GY + 8.6) - (p[2] - 5.4) * .9) * .7) for e_ in (-6.6, 6.6)], 0), 16, Mat(me, 3, [.60, .34]), None, hoog=GY - 5, vlak=3)
    def bol(p, nn, li, v): y = p[1] - GY - 9.8; h = np.arctan2(p[2], p[0]); f = np.sin(h * 3. + .55 * y + 1.) + .8 * np.sin(h * 2. - .5 * y + .6) + .3 * np.sin(y * 1.1 + h * 2); return li, np.where(f > .45, np.where(li < .42, pe + 2, pe + 1), v)
    pot(K, (GX, GY, -5.4), [(3.4, 0), (3.2, .9), (1.1, 1.8), (1., 3.)], Mat(me, 3, [.62, .36])); K.zet((GX, 0, -5.4), lambda p: bol3(p, (0, GY + 9.8, 0), 6.2), 32, Mat(wi, 3, [.55, .32]), bol, hoog=GY + 9, vlak=8)
    K.zet((GX, 0, -5.4), lambda p: mx(np.abs(np.hypot(p[0], p[1] - GY - 9.8) - 7.4) - .65, np.abs(p[2]) - .9), 32, Mat(me, 3, [.60, .34]), None, -K.a, hoog=GY + 9, vlak=3, werp=False)
    LX, LY = 40.5, 23.; pot(K, (LX + 1.5, LY - 4.5, -3.4), [(2.4, 0), (2.6, 3.4), (3.4, 3.8), (3.4, 5.2), (2.6, 5.6), (2.4, 9), (1.8, 9)], Mat(me, 3, [.60, .34]), werp=False)
    # koker met opgerolde kaarten rechts vooraan
    X2, Z2 = K.plek(225, 113); pot(K, (X2, 0, Z2), [(5.2, 0), (6., 7.6), (5.2, 7.6), (4.8, 4)], Mat(me, 3, [.60, .34]), lambda p, nn, li, v: (li, np.where((np.abs(p[1] - 5.6) < .6) & (nn[1] < .5), me + 2, v)), vlak=6)
    for x, z, dx, dz, hh in ((-2.4, 1, -2.4, .6, 11.), (2.2, .6, 2.6, .6, 12.5)):
        K.zet((X2, 0, Z2), lambda p, x=x, z=z, dx=dx, dz=dz, hh=hh: mx(staaf3(p, (x, 2, z), (x + dx, hh, z + dz), 1.75), p[1] - hh), 18, Mat(wi, 3, [.60, .34]), lambda p, nn, li, v: (li, np.where((nn[1] > .7) & (p[1] > 10), wi + 2, v)), hoog=8, vlak=4)
    r = reken(K.O, D, 420., sol); idn = r['idn']; P = K.kamer(r['p'].reshape(3, -1)).reshape(3, H, W); li = r['li']; RA, RB = idn == W_, idn == W_ + 1; m = idn == -2
    # rechterwand: panelen met diepe voegen, en het licht van de wandlamp naar boven en naar beneden
    u = P[0]; pn = np.floor(u / 27); b[RB] = pe + 2; vb = np.abs(u - (pn + .5) * 27); q_ = RB & (vb < 10.8) & (P[1] > 6) & (P[1] < 60); b[q_] = pe + 1; b[RB & (P[1] < 3.4)] = pe + 3; b[RB & (np.abs(P[1] - 3.6) < .7)] = me + 1
    b[rand_(pn, RB, 1, 0)] = pe + 3; ra_ = q_ & ~np.roll(q_, 1, 1); b[ra_] = pe + 3; ra_ = q_ & ~np.roll(q_, -1, 1); b[ra_] = pe
    schijn = lambda u, y: np.hypot((u - LX) / (1. + np.abs(y - LY) * .62), 1) * 0 + np.where(np.abs(y - LY) < 2.6, 9., np.abs(u - LX) / (2.2 + np.abs(y - LY) * .46)) + np.clip(np.abs(y - LY) - 15, 0, 99) * .5 * (y < LY)
    lw = schijn(P[0], P[1]); g_ = RB & (b == pe + 1); LA = [(g_ & (lw < 1.35), me + 2, me + 2), (g_ & (lw < .8), wa, wa)]
    la, zaag = uitzicht(b, RA, bo, aa, me, zw, pe, wa); LA += la
    # vloer: donker gepolijst marmer. De spiegeling is echt doorgerekend: dezelfde kamer nog eens, op zijn kop onder de vloer
    b[m] = vl; px, pz = np.floor(P[0] / 38 + .3), np.floor(P[2] / 38); tg_ = (px * 7 + pz * 13) % 5
    nd = rand_(px, m) | rand_(px, m, 1, 0) | rand_(pz, m) | rand_(pz, m, 1, 0); b[nd] = vo_
    SD = []
    for d in D: e = copy.copy(d); e.f = lambda p, d=d: d.f(p * np.array([1, -1, 1])[:, None]); e.c = np.array(d.c, float) * (1, -1, 1); e.mat = d.mat; e.werp = False; SD.append(e)
    r2 = reken(K.O, SD, 420., sol, False); i2 = np.where(m, r2['idn'], -9); Q = K.kamer(r2['p'].reshape(3, -1)).reshape(3, H, W); y2 = -Q[1]
    ruit = heel((i2 == W_) & (y2 < 60), 24); b[ruit & ~nd] = ra2; b[(i2 >= W_ + 4) & (i2 <= stoel) & ~nd] = vl + 2
    lw = np.where(i2 == W_ + 1, schijn(Q[0], y2), 9.); weer = heel((lw < 1.) & m & (y2 < LY) & (y2 > 5), 6) | ((i2 == W_ + 1) & (np.abs(y2 - 3.6) < .9) & (np.abs(Q[0] - LX) < 24))
    ad = np.zeros((H, W), bool)                                             # rustige aders: een paar lange, vertakte lijnen die door de spiegeling heen te zien zijn
    for w_ in (((-2, 95), (9, 88), (17, 89), (27, 80), (38, 78), (45, 73)), ((17, 89), (24, 95), (27, 101)), ((118, 104), (128, 97), (139, 98), (151, 90), (168, 92), (182, 87), (196, 88)), ((139, 98), (149, 104), (166, 106), (178, 112)), ((121, 88), (127, 93), (128, 97)), ((128, 50), (138, 46), (147, 47), (158, 43))):
        for (x0, y0), (x1, y1) in zip(w_, w_[1:]):
            n_ = int(max(abs(x1 - x0), abs(y1 - y0)) * 2); t = np.linspace(0, 1, n_); ad[np.clip(np.round(y0 + (y1 - y0) * t + .8 * np.sin(t * 6 + x0)), 0, H - 1).astype(int), np.round(x0 + (x1 - x0) * t).astype(int) % W] = True
    ad &= m & ((b == vl) | (b == ra2)); b[ad] = vl + 1
    # nette schaduw: alleen vlak langs de voet van het bureau en de borstwering
    v_ = draai(r['p'].reshape(3, -1), K.wereld(X, 0, Z), K.a + hb).reshape(3, H, W) / K.q; sc = m & (v_[0] > -BL + 2) & (v_[0] < BL + 7) & (v_[2] > -11) & (v_[2] < 8); b[sc] = sc_
    voor = b.copy(); marmerplaat(b, wi, pe, me, k_, sc_); LA.append((weer & (b == voor), wa, me + 2))
    inkleur(b, r, D, k_, (W_, W_ + 1)); b[RA & np.roll(RB, -1, 1)] = pe + 3
    st_ = (idn == W_ + 2) & (b != k_); b[st_] = pe + 2                            # stijlen: vlakke voorkant met een donkere zijkant rechts
    b[st_ & ~(np.roll(st_, -1, 1) & np.roll(st_, -2, 1))] = pe + 3
    # lamplicht: op het blad, op de stoel, op de messing rand en op de achterrand van het platform
    lx, ly = K.scherm(*op(-15, .5)); al_ = np.hypot((xx - lx) / 1.9, yy - ly); LA.append(((b == wi) & (idn == blad) & (al_ < 7.6), wa, wa)); LA.append(((b == wi) & (idn == blad) & (al_ < 5.2), me, me)); LA.append(((b == ho + 1) & (idn == stoel) & (xx < lx + 20) & (yy > ly - 14), me + 2, me + 2))
    px_, py_ = K.scherm(LX, 0, -14); f = schijf(FOE); LA.append(((b == wi + 1) & (f < 1) & (np.hypot((xx - px_) / 24, (yy - 54) / 5.) < 1), wa, wa))
    ontstip(b); LA.append((zaag & (b == me), me, aa)); LA.append((zaag & (b == me + 1), me + 1, aa + 1))
    hemellicht(s, ((60, -40, 1), (133, 13, 4), (132, 7, 4)), (wi, me), (wi, wi + 1), 30, ((6, 3), (24, 8), (51, 4), (70, 9), (93, 2), (108, 8), (122, 2), (150, 5)))
    gl = ((idn == W_ + 1) & (np.abs(P[0] - LX) < 11) & (s.img == me + 1)) | ((idn == blad) & (s.img == me + 1) & (np.abs(xx - lx - 1) < 12)) | ((f < 1) & (s.img == me + 1) & (np.abs(xx - px_) < 20) & (yy < 60))      # messing vangt het lamplicht
    for t in (1, 2):
        for q in LA: k = q[0] & (s.img == b); s.anders[t][k & ~((s.anders[t] != s.img) & (yy < 30) & (b == L))] = np.broadcast_to(q[t], (H, W))[k & ~((s.anders[t] != s.img) & (yy < 30) & (b == L))]
        s.anders[t][gl] = me
    # lichtkegel onder de kap: alleen 's avonds en 's nachts, in twee tinten, achter de steel langs
    kx, ky = K.scherm(LP[0], LP[1], LP[2]); vrij = (idn != kap) & (idn != kap - 1) & (idn != blad)
    for t in (1, 2):
        w_ = 8.5 + (yy - ky) * .42; kg = (yy >= ky) & (yy < ly + 3) & (np.abs(xx - kx + .5) < w_) & vrij & (idn != -2) & (xx < 88); kg &= ~(s.anders[t] == k_) | (np.abs(xx - kx) < w_ - 1)
        s.anders[t][kg] = wa; s.anders[t][kg & (np.abs(xx - kx + .5) < w_ * .62)] = me
    s.kring(zw, 2, 28)
    s.kaal = s.img.copy(); s.kalen = {t: s.anders[t].copy() for t in s.anders}; s.K = K; return s


MACHINE = '''
.......OO...............
......OMMO......RR......
.....OMOOMO...OOOOOO....
....OMO..OMO..OmGGmO....
...OMO....OMO.OmGGmOOO..
...OM......OMOOmGGmMMMO.
..OMO.......OMMMMMMMMmO.
..OO.........OmmmmmmmmO.
.OMMO.......OOOOOOOOOOO.
.OO.O......OTtTtTtTtTtTO
.O..O......OTTTTTTTTTTTO
............OOOOOOOOOOO.'''.split()


def uitzicht(b, plek, bo, aa, me, zw, pe, wa):
    """de streek van bovenaf. Links staat het bos nog, kruin boven kruin; de kap houdt op langs een harde rand met kale stammen. Rechts de leeggekapte helling met rijsporen, stronken, stammen en een kapmachine"""
    X = xx * 1.; B = b.copy(); gl_, ll_ = np.zeros((H, W), bool), np.zeros((H, W), bool); C = [bo + k for k in range(5)]
    # verre heuvels: een rij kleine kruinen in de nevel, rechts al deels kaal
    rg = 17 - 2.6 * np.sin(X * .035 + .6); B[yy > rg] = aa + 1
    for k, x in enumerate(range(-4, 166, 6)): y = 18.4 - 2.6 * np.sin(x * .035 + .6) + (k * 7 % 3) * .6; boomkroon(B, x, y, 4.6 + (k * 5 % 3) * .7, [bo + 1, bo + 2, bo + 2, bo + 3, bo + 3])
    # kale helling: glooiingen met een verlichte rug en een schaduwkant
    kaal = yy > 22 + 1.1 * np.sin(X * .06 + 1); B[kaal] = aa + 1; B[kaal & ~np.roll(kaal, 1, 0)] = aa + 3
    for y, a, f, k in ((26.5, 1.4, .055, 0.), (33, 2., .045, 1.4), (42, 2.4, .036, 2.6)):
        rug = y + a * np.sin(X * f + k) + .5 * np.sin(X * .21 + k); B[kaal & (yy >= rug) & (yy < rug + 1.4 + .8 * np.sin(X * .05 + k))] = aa; B[kaal & (yy < rug) & (yy > rug - 1.5 - 1. * np.sin(X * .04 + k * 2))] = aa + 2
    # rijsporen van de machine, twee banen die in de diepte samenkomen
    for e in (-1, 1):
        t = np.clip((yy - 27) / 30., 0, 2); cx = 129 - 26 * t ** .8 + 3 * np.sin(t * 5); br = 1.6 + 5.5 * t; B[(yy > 28) & (np.abs(X - cx - e * br) < .7 + .8 * t)] = aa + 2
    # schuin in de rand: donkere binnenkant van het bos, met kale stammen ervoor
    rand = lambda y: 50 - (y - 20) * .95; bin_ = (yy > 20) & (X < rand(yy) + 1.5 * np.sin(yy * .9)); B[bin_] = bo + 4
    B[(yy > 21) & (yy < 56) & ~bin_ & (X < rand(yy) + 5 + yy * .06)] = aa + 3
    for x, y, a in ((38, 19, 6), (26, 17, 7), (11, 15, 7.5), (-3, 17, 7), (31, 26, 7), (16, 25, 8.5), (0, 27, 8.5), (22, 34, 8.5), (6, 37, 9.5), (13, 46, 9), (-3, 49, 9)): boomkroon(B, x, y, a, C, a > 6.8)
    for x, y, h, d in ((48.5, 25, 6, 1.), (43.5, 30, 7, 1.1), (38, 35.5, 8, 1.2), (31.5, 42, 9, 1.4), (24, 50, 10, 1.6)): B[ell(x + d * 3, y + .3, d * 3.4, d) < 1] = aa + 2; buis2(B, [(x, y), (x + .3, y - h * .5), (x - .3, y - h)], [d * 1.25, d, d], [aa, aa + 1, aa + 3, aa + 3], (-.6, -.1, .4)); boomkroon(B, x - 1.5, y - h - d * 2.6, d * 4.4, C, d > 1.3)
    def stronk(x, y, r_):
        """stronk met een gezaagd vlak vol jaarringen, een bast met uitlopende voet en een schaduw naar rechts"""
        h = r_ * .95; B[(ell(x + r_ * .9, y + .4, r_ * 1.5, r_ * .45) < 1)] = aa + 2; u = dx_(x); w = r_ * (1 + .30 * np.clip((yy - y + h * .5) / h, 0, 1) ** 2); lijf = (np.abs(u) < w) & (yy > y - h) & (yy < y + r_ * .42 * np.sqrt(np.clip(1 - (u / w) ** 2, 0, 1)) + .4); B[lijf] = aa + 3; B[lijf & (u < -r_ * .35)] = aa + 2
        d = ell(x, y - h, r_, r_ * .5); B[d < 1] = me + 1; B[d < .82] = me
        if r_ > 2.6: B[(d < .60) & (d > .36)] = me + 1
        if r_ > 2.6: B[(np.abs(u) < .6) & (np.abs(yy - y + h) < .6)] = me + 2
    def stam(x0, y0, x1, y1, r_):
        """gevelde stam: ronde romp met lichtkant, bast en schaduw, en een gezaagde kop"""
        B[(ell((x0 + x1) / 2 + 1, (y0 + y1) / 2 + r_ * .9, abs(x1 - x0) * .55, r_ * .8) < 1)] = aa + 2; buis2(B, [(x0, y0), (x1, y1)], [r_, r_ * .8], [aa + 2, aa + 3, aa + 3, aa + 3], (.55, .0, -.3)); d = ell(x0, y0, r_ * .75, r_ * 1.1); B[d < 1] = me + 1; B[d < .6] = me
    for q in ((70, 29.5, 2.4), (100.5, 26, 1.7), (113, 27, 1.7), (46.5, 32.5, 2.3), (67, 37.5, 3.4), (46, 42.5, 3.4), (117, 35.5, 3.4)): stronk(*q)
    stam(125, 33.8, 138, 32.2, 1.8)
    hout = np.isin(B, (me, me + 1, me + 2, aa + 3))
    # werklamp op een paal, met licht op de grond; de machine zelf heeft een lamp in de cabine
    for x, y, h, br in ((101.5, 30.5, 9, 9),): gl_ |= (ell(x + 1, y + .5, br, 2.8) < 1); B[(np.abs(X - x) < .6) & (yy > y - h) & (yy < y + 1)] = pe + 3; B[(np.abs(X - x - .5) < 1.1) & (np.abs(yy - y + h) < 1.1)] = pe
    ox, oy = 121, 18; kl = {'O': aa + 3, 'M': me, 'm': me + 1, 'G': pe, 'R': zw, 'T': pe + 3, 't': pe + 1}; gl_ |= (ell(ox + 5, oy + 12, 9, 2.2) < 1); B[(ell(ox + 20, oy + 12, 10, 2.) < 1) & (B >= aa) & (B < aa + 3)] = aa + 2
    for j, rij in enumerate(MACHINE):
        for i, c in enumerate(rij):
            if c != '.': B[oy + j, ox + i] = kl[c]
    b[plek] = B[plek]; return [(plek & gl_ & ~hout & (B >= aa) & (B < aa + 3), wa, wa), (plek & (B == pe), me, me)], plek & hout & (B != aa + 3)


def marmerplaat(b, wi, pe, me, k_, sch):
    """ronde plaat van licht marmer met een messing bies, op een donkere zijkant"""
    for p in (FOE, ME):
        f = schijf(p); m = f < 1; la = lambda k: np.concatenate([np.zeros((k, W), bool), m[:H - k]]); al = m.copy()
        for k in range(1, 7): al |= la(k)
        q = la(9) | la(8) | np.roll(la(7), 2, 1); b[q & ~al] = sch; z = al & ~m; u = dx_(p[0]) / p[2]; b[z] = np.where(u < -.1, pe + 1, np.where(u < .5, pe + 2, pe + 3))[z]; b[z & (la(1) | la(2)) & ~np.zeros((H, W), bool)] = np.where(u < .2, me, me + 1)[z & (la(1) | la(2))]; b[z & ~np.any([la(k) for k in range(1, 6)], 0)] = k_
        b[m] = wi + 1; b[m & ~la(1)] = wi; b[m & (f < .84) & (f > .77)] = me + 1; b[m & (f < .77) & (f > .73)] = wi + 2


def kantoor():
    st = [_kantoor(v) for v in (0., .42, .24, -.42, -.24)]; s = st[0]
    dek = {t: [np.where(s.anders.get(t, s.img) == (s.kalen.get(t, s.kaal)), q.kalen.get(t, q.kaal), s.anders.get(t, s.img)) for q in st] for t in range(3)}
    s.film((80, 24, 48, 32), dek, 5, [0, 2, 1, 2, 0, 4, 3, 4]); s.paletten = PALET.get(s.naam); return s


SCENES = [labanda, kantoor]
if __name__ == '__main__': vel(SCENES, 'vel_g3_binnen2.png')
