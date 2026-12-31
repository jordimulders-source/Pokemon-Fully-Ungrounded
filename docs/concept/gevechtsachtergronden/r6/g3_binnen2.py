"""Ronde 6, reeks 3, groep binnen 2: labanda (schuilplaats van La Banda) en kantoor (kantoor van de corporatie). Zelfde aanpak en gereedschap als g3_binnen.py.
Gebruik: python3 bouw.py g3_binnen2 [scene]; daarna python3 g3_binnen2.py voor het vel met het gevechtsscherm."""
from g3_binnen import *
from g3_binnen import rand_, main as vel
PALET = {}
PALET['kantoor'] = [[1, 3, 4, 5, 13, 14, 15, 16, 17, 18, 19, 20, 21, 25], [1, 2, 3, 4, 5, 9, 10, 11, 18, 19, 20, 21, 22, 26], [1, 4, 5, 6, 7, 8, 10, 11, 12, 14, 19, 23, 24, 25], [1, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 20, 24, 27]]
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
    s = start('kantoor', [(0, (84, 126, 140), (144, 106, 114), (44, 58, 96)), (111, (84, 126, 140), (144, 106, 114), (44, 58, 96))], [(48, 84, 104), (92, 62, 88), (24, 32, 66)])
    b = s.img; K = Kamer(158, 38, 1.02); D = K.D
    k_ = s.k([(18, 30, 46)], [(38, 20, 42)], [(8, 12, 34)])
    pe = kls(s, [(112, 166, 172), (62, 116, 130), (38, 80, 100), (24, 52, 74)], [(196, 146, 130), (138, 94, 108), (92, 60, 90), (58, 38, 68)], [(72, 100, 146), (46, 66, 112), (30, 44, 84), (18, 26, 58)])
    wi = kls(s, [(246, 252, 250), (206, 224, 226), (152, 180, 190)], [(255, 236, 206), (236, 190, 164), (184, 134, 134)], [(188, 206, 236), (128, 148, 196), (80, 98, 150)])
    me = kls(s, [(255, 226, 132), (222, 164, 72), (146, 98, 58)], [(255, 218, 122), (232, 144, 66), (148, 78, 58)], [(246, 206, 132), (182, 128, 92), (102, 70, 84)])
    ho = kls(s, [(148, 92, 80), (104, 58, 62), (68, 38, 50)], [(176, 92, 74), (120, 54, 58), (74, 32, 48)], [(92, 62, 92), (62, 42, 74), (38, 26, 54)])
    lu = s.k([(128, 200, 236), (196, 232, 242), (240, 250, 250)], [(238, 112, 104), (252, 168, 108), (255, 220, 150)], [(18, 26, 74), (34, 48, 108), (62, 78, 144)])                       # lucht in drie banen
    bo = s.k([(70, 132, 96), (44, 98, 84), (196, 146, 104), (158, 108, 84), (112, 74, 68)], [(130, 104, 78), (90, 70, 74), (218, 132, 88), (176, 96, 78), (118, 60, 66)], [(34, 62, 88), (24, 46, 74), (72, 66, 104), (54, 50, 88), (36, 34, 70)])      # bos, bos donker, kale grond, geul, stronk
    vl = s.k([(72, 114, 130), (56, 96, 114), (186, 216, 216)], [(126, 90, 104), (106, 74, 96), (255, 194, 138)], [(34, 46, 82), (28, 38, 72), (74, 92, 148)])            # voeg, schaduw, raamlicht
    sp = s.k([(112, 166, 172)], [(214, 158, 130)], [(118, 122, 150)])                    # muur in het licht van de spot
    dl = s.k([(246, 252, 250)], [(255, 222, 140)], [(248, 210, 140)])                     # blad in het lamplicht: overdag gewoon marmer
    zl = (-.72, .50, -.34); sol = zonrichting(K, zl); W_ = K.wanden(Mat(pe, 4, [.8, .5, .3]))
    # glazen wand: zware stijlen en een lage borstwering
    GL = (-190., -14., 5., 60.); ST = (-14, -48, -82, -116, -150)
    K.zet((0, 0, 0), lambda p: np.min([doos3(p, (0, 30, z), (3.2, 34, 1.9), .3) for z in ST], 0), 190, Mat(pe, 4, [.62, .42, .24]), None, hoog=20, werp=False, vlak=10)
    K.zet((0, 0, -100), lambda p: doos3(p, (1.6, 2.6, 0), (3.8, 2.6, 90), .4), 110, Mat(pe, 4, [.66, .40, .24]), None, hoog=2, werp=False, vlak=20)
    # bureau: zwaar blad op twee kastblokken, met messing randen
    X, Z = K.plek(74, 73); hb = -K.a + .30; BH = 14.
    def bl_(p, nn, li, v): bo_, vo, re, l_ = zijden(nn); return li, np.where((nn[1] < .5) & (np.abs(p[1] - BH) < .5), me + 1 + (li < .4), v)
    def bk(p, nn, li, v): bo_, vo, re, l_ = zijden(nn); x, y, z = p; pn = vo & (np.abs(np.abs(x) - 17) < 7.2) & (y > 2.) & (y < 11.4); rn = pn & ((np.abs(np.abs(x) - 17) > 6.2) | (y < 3.) | (y > 10.4)); return li, np.where(rn, ho + 2, np.where(vo, ho + 1, v))
    K.zet((X, 0, Z), lambda p: mn(doos3(p, (0, 6.4, 0), (25.5, 6.4, 7.6), .4), doos3(p, (0, 6.4, 0), (25.5, 6.4, 7.6), .4)), 32, Mat(ho, 3, [.60, .34]), bk, hb, hoog=6, vlak=8)
    K.zet((X, 0, Z), lambda p: doos3(p, (0, BH, 0), (28, 1.3, 10.4), .5), 34, Mat(wi, 3, [.58, .36]), bl_, hb, hoog=BH, vlak=12)
    blad = len(D) - 1; cs, sn_ = np.cos(hb), np.sin(hb); op = lambda x, z: (X + x * cs + z * sn_, BH + 1.3, Z - x * sn_ + z * cs)
    # stoel met hoge rug achter het bureau
    q = op(-4, 17); K.zet((q[0], 0, q[2]), lambda p: smin(doos3(p, (0, 23, 1.5 - .06 * p[1]), (7.6, 12, 2.6), 2.5), doos3(p, (0, 10, -3), (7.6, 2.4, 6), 2), 1.5), 34, Mat(ho, 3, [.62, .36]), lambda p, nn, li, v: (li, np.where((nn[2] < -.5) & (np.abs((p[1] - 13) % 6.6) < .55) & (p[1] > 14) & (np.abs(p[0]) < 5.6), ho + 2, v)), hb, hoog=18, vlak=12)
    # bureaulamp van messing
    q = op(-20, 2); g = K.groep(); pot(K, q, [(3.2, 0), (3.2, .8), (.9, 1.4), (.7, 9)], Mat(me, 3, [.62, .36])); pot(K, (q[0], q[1] + 8., q[2]), [(5.4, 0), (4.6, 2.4), (2.2, 4.4), (1., 5)], Mat(me, 3, [.60, .34]), werp=False, vlak=8)
    # kogelslinger: vijf ballen aan een beugel; de buitenste zwaaien om de beurt uit
    q = op(14, -1); R_ = 2.0; TOP = 13.5; gk = K.groep()
    K.zet(q, lambda p: doos3(p, (0, .8, 0), (12.2, .8, 4.), .3), 16, Mat(ho, 3, [.62, .4]), None, hb, hoog=1)
    K.zet(q, lambda p: np.min([staaf3(p, (-11.2, .8, 0), (-11.2, TOP, 0), .75), staaf3(p, (11.2, .8, 0), (11.2, TOP, 0), .75), staaf3(p, (-11.2, TOP, 0), (11.2, TOP, 0), .75)], 0), 18, Mat(me, 3, [.60, .34]), None, hb, hoog=7, vlak=3)
    for i_ in range(-2, 3):
        a_ = min(slinger, 0) if i_ == -2 else max(slinger, 0) if i_ == 2 else 0.; x0 = i_ * 2 * R_; L_ = 9.; bx, by = x0 + L_ * np.sin(a_), TOP - L_ * np.cos(a_)
        K.zet(q, lambda p, x0=x0, bx=bx, by=by: staaf3(p, (x0, TOP, 0), (bx, by, 0), .28), 18, Mat(k_, 1, []), None, hb, hoog=9, rand=False, werp=False); K.zet(q, lambda p, bx=bx, by=by: bol3(p, (bx, by, -1.4), R_), 18, Mat(wi, 3, [.62, .36]), lambda p, nn, li, v, bx=bx, by=by: (li, np.where(p[0] - bx > R_ * .62, pe + 2, np.where((p[1] - by) - (p[0] - bx) * .8 > .5, wi, np.where((p[1] - by) - (p[0] - bx) * .5 > -.9, wi + 1, wi + 2)))), hb, gk, hoog=5, vlak=1)
    # wereldbol op een voet, rechts tegen de wand
    GX, GZ = K.plek(226, 59.5)
    def bol(p, nn, li, v): y = p[1] - 23; h = np.arctan2(p[2], p[0]); f = np.sin(h * 2.0 + 2.2) + .7 * np.sin(h * 3 + y * .35) + .5 * np.sin(y * .5 + 2); return li, np.where(f > .62, np.where(li < .42, bo + 1, bo), v)
    pot(K, (GX, 0, GZ), [(3.6, 0), (3.4, 1.2), (1.4, 2.6), (1.2, 8), (2.0, 11), (1.0, 14.4)], Mat(me, 3, [.62, .36])); K.zet((GX, 0, GZ), lambda p: bol3(p, (0, 23, 0), 7.4), 32, Mat(wi, 3, [.55, .32]), bol, hoog=20, vlak=8)
    K.zet((GX, 0, GZ), lambda p: mx(np.abs(np.hypot(p[0], p[1] - 23) - 8.8) - .7, np.abs(p[2]) - 1.0), 32, Mat(me, 3, [.60, .34]), None, -K.a, hoog=20, vlak=3, werp=False)
    pot(K, (40.5, 19, -4.9), [(1.2, 0), (3.6, 3), (4.4, 6), (3.6, 6)], Mat(me, 3, [.60, .34]), werp=False)
    # koker met opgerolde kaarten rechts vooraan
    X2, Z2 = K.plek(225, 113); pot(K, (X2, 0, Z2), [(5.2, 0), (6., 7.6), (5.2, 7.6), (4.8, 4)], Mat(me, 3, [.60, .34]), lambda p, nn, li, v: (li, np.where((np.abs(p[1] - 5.6) < .6) & (nn[1] < .5), me + 2, v)), vlak=6)
    for x, z, dx, dz, hh in ((-2.4, 1, -2.4, .6, 11.), (2.2, .6, 2.6, .6, 12.5)):
        K.zet((X2, 0, Z2), lambda p, x=x, z=z, dx=dx, dz=dz, hh=hh: mx(staaf3(p, (x, 2, z), (x + dx, hh, z + dz), 1.75), p[1] - hh), 18, Mat(wi, 3, [.60, .34]), lambda p, nn, li, v: (li, np.where((nn[1] > .7) & (p[1] > 10), wi + 2, v)), hoog=8, vlak=4)
    r = reken(K.O, D, 420., sol); idn = r['idn']; P = K.kamer(r['p'].reshape(3, -1)).reshape(3, H, W); li = r['li']; RA, RB = idn == W_, idn == W_ + 1; m = idn == -2
    # rechterwand: panelen met diepe voegen en een lichtbundel van een spot
    u = P[0]; pn = np.floor(u / 27); b[RB] = pe + 2; vb = np.abs(u - (pn + .5) * 27); q_ = RB & (vb < 10.8) & (P[1] > 6) & (P[1] < 60); b[q_] = pe + 1; b[RB & (P[1] < 3.4)] = pe + 3; b[RB & (np.abs(P[1] - 3.6) < .7)] = me + 1
    b[rand_(pn, RB, 1, 0)] = pe + 3; ra_ = q_ & ~np.roll(q_, 1, 1); b[ra_] = pe + 3; ra_ = q_ & ~np.roll(q_, -1, 1); b[ra_] = pe
    g_ = q_ & (np.abs(u - 40.5) < 3 + (P[1] - 24) * .5) & (P[1] > 24) & (b == pe + 1); b[g_] = sp
    # uitzicht achter het glas
    uitzicht(b, RA, lu, bo, wi, me, k_, sol)
    # vloer: groot glanzend marmer, het raamlicht valt in banen naar binnen
    n_ = norm(zl); t_ = P[0] / -n_[0]; y_, z_ = P[1] + t_ * n_[1], P[2] + t_ * n_[2]; b[m] = L; zv = m & (y_ < 60) & (y_ > 5) & (z_ < -14) & (np.min([np.abs(z_ - a_) for a_ in ST], 0) > 2.6) & (r['sch'] > .4) & (P[0] < 44); zv = heel(zv, 16)
    px, pz = np.floor(P[0] / 38 + .3), np.floor(P[2] / 38); nd = rand_(px, m) | rand_(px, m, 1, 0) | rand_(pz, m) | rand_(pz, m, 1, 0); b[nd] = vl; b[zv] = vl + 2
    sc = heel(m & (r['sch'] < .5) & ~zv, 14); sc = m & ~heel(m & ~sc, 14); b[sc] = vl + 1
    marmerplaat(b, wi, pe, me, k_, vl + 1)
    inkleur(b, r, D, k_, (W_, W_ + 1)); b[RA & np.roll(RB, -1, 1)] = pe + 3
    lx, ly = K.scherm(*op(-20, -3)); b[(b == wi) & (idn == blad) & (np.hypot((xx - lx) / 1.9, yy - ly) < 6.5)] = dl
    ontstip(b); s.kaal = b.copy(); s.K = K; return s


def uitzicht(b, plek, lu, bo, wi, me, k_, sol):
    """de streek van bovenaf: links staat het bos nog, rechts is het gekapt tot kale grond met stronken en een stapel stammen. Bomen, stronken en stammen zijn doorgerekende volumes"""
    X = xx * 1.; b[plek] = lu; b[plek & (yy > 6 + 1.0 * np.sin(X * .06))] = lu + 1; b[plek & (yy > 11 + .8 * np.sin(X * .05 + 1))] = lu + 2
    rg = 15 + 2.6 * np.sin(X * .045 + 1.2) + 1.1 * np.sin(X * .13); b[plek & (yy > rg)] = bo + 1; b[plek & (yy > rg + 5 + 1.2 * np.sin(X * .09))] = bo
    kaal = plek & (yy > 21.5 + 1.2 * np.sin(X * .08 + .5) + mx(58 - X, 0) * .32); b[kaal] = bo + 2; b[kaal & np.roll(~kaal & plek, 1, 0)] = bo + 3
    for y, a in ((29, 1.4), (38, 1.8)): q = kaal & (np.abs(yy - y - a * np.sin(X * .07 + y)) < .55 + .5 * np.sin(X * .05 + y)); b[q] = bo + 3
    O = Oog(9., 2., 250.); B = []
    def bij(x, y, f, r_, mat, tex=None):
        z = O.f * O.eh / (y - O.yh); q = z / O.f; c = np.array([(x - O.cx) * q, 0., z]); B.append(Ding(lambda p: f((p - c[:, None]) / q) * q, c + (0, r_ * q * .5, 0), r_ * q * 1.5, Mat(mat[0], mat[1], mat[2], tex=(lambda p, n, li: tex((p - c[:, None]) / q, n, li)) if tex else None), groep=len(B)))
    for x, y, R in ((8, 31, 5.5), (22, 33, 6.), (0, 40, 7.), (14, 44, 7.5), (29, 43, 6.5), (50, 27, 4.6), (62, 29, 5.)): bij(x, y, lambda p, R=R: mn(smin(ei3(p, (-R * .3, R * 1.25, 0), (R * .85, R * .8, R * .8)), ei3(p, (R * .45, R * 1.0, -.5), (R * .7, R * .65, R * .7)), 1.), staaf3(p, (0, 0, 0), (0, R, 0), R * .16)), R * 2.2, (bo, 2, [.46]), lambda p, n, li, R=R: (li, np.where(p[1] < R * .5, bo + 4, -1)))
    for x, y, R in ((92, 27, 2.6), (127, 26, 2.8), (139, 30, 3.2), (128, 36, 3.6)): bij(x, y, lambda p, R=R: om3(p, [(R * 1.25, 0), (R, R * .5), (R * .95, R * 1.15)]) * .9, R * 2, (bo + 3, 2, [.45]), lambda p, n, li: (li, np.where(n[1] > .6, me + 1, -1)))
    r = reken(O, B, 200., sol); i_ = np.where(plek, b, 0); d = i_.copy(); zet(d, r, B, k_, 3); q = plek & (d != i_); b[q] = d[q]


def marmerplaat(b, wi, pe, me, k_, sch):
    """ronde plaat van licht marmer met een messing bies, op een donkere zijkant"""
    for p in (FOE, ME):
        f = schijf(p); m = f < 1; la = lambda k: np.concatenate([np.zeros((k, W), bool), m[:H - k]]); al = m.copy()
        for k in range(1, 7): al |= la(k)
        q = la(9) | la(8) | np.roll(la(7), 2, 1); b[q & ~al] = sch; z = al & ~m; u = dx_(p[0]) / p[2]; b[z] = np.where(u < -.1, pe + 1, np.where(u < .5, pe + 2, pe + 3))[z]; b[z & (la(1) | la(2)) & ~np.zeros((H, W), bool)] = np.where(u < .2, me, me + 1)[z & (la(1) | la(2))]; b[z & ~np.any([la(k) for k in range(1, 6)], 0)] = k_
        b[m] = wi + 1; b[m & ~la(1)] = wi; b[m & (f < .84) & (f > .77)] = me + 1; b[m & (f < .77) & (f > .73)] = wi + 2


def kantoor():
    s = _kantoor(); beelden(s, (64, 16, 56, 40), [_kantoor(v) for v in (.46, .26, -.46, -.26)], 5, [0, 2, 1, 2, 0, 4, 3, 4]); s.paletten = PALET.get(s.naam); return s


SCENES = [labanda, kantoor]
if __name__ == '__main__': vel(SCENES, 'vel_g3_binnen2.png')
