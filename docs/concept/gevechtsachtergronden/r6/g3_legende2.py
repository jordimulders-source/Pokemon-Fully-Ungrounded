"""Ronde 6, reeks 3, groep legende 2: het gevecht met Regiaqua en Regicosmo, elk op een eigen plek.
Regiaqua: de gescheurde zeebodem uit zijn Pokédex-tekst, met de draaikolk erboven. Regicosmo: de puinring rond een reuzenplaneet, buiten elke bekende wereld.
Gebruik: python3 bouw.py g3_legende2 [scene]; daarna python3 g3_legende2.py voor het vel met het gevechtsscherm."""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import schijf, heel, L, W, H, FOE, ME, xx, yy
from droog import boog, lijn, dx_
from droom import ell, tint, trossen, plaat
from grot import massa, tapijt
from gym import Ding, Mat
from g3_steen import start, norm, Oog, reken, zet, keien
from g3_legende import terrein, rotsboog

# PALET-BEGIN: vier groepen kleurnummers per scene, vooraf gezocht; wijzigt een scene van kleuren, dan opnieuw zoeken
PALET = {}
PALET['regiaqua'] = [[2, 3, 4, 5, 6, 19, 20, 21, 22, 30, 31, 32, 33, 34], [1, 2, 3, 4, 5, 7, 8, 12, 23, 25, 28, 35, 36, 37], [1, 2, 3, 5, 6, 7, 24, 25, 26, 27, 28, 29, 30, 31], [2, 3, 4, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]]
PALET['regicosmo'] = [[1, 2, 6, 7, 11, 12, 13, 14, 15, 16, 20, 21, 27, 29], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16, 20, 30], [11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 23, 25, 26, 28], [4, 5, 6, 13, 14, 15, 16, 17, 18, 19, 23, 26, 28, 30]]
# PALET-EIND


def scheuren(b, licht, donker, extra=()):
    """een paar lange scheuren in de strijdplekken, met licht op de onderlip"""
    for p_, L_ in ((FOE, (((-.70, .06), (-.56, .24), (-.40, .20), (-.28, .46)), ((.26, -.66), (.36, -.46), (.55, -.40), (.70, -.10)), ((.36, -.46), (.28, -.28)), ((.10, .70), (.22, .56), (.40, .60)))), (ME, (((-.55, -.60), (-.42, -.46), (-.30, -.50), (-.18, -.34)), ((.44, -.66), (.36, -.50), (.22, -.48))))):
        for pt in L_: l_ = lijn([(p_[0] + u_ * p_[2], p_[1] + w_ * p_[3]) for u_, w_ in pt]) & (schijf(p_) < .86); b[np.roll(l_, 1, 0)] = licht; b[l_] = donker


# ================================================================ Regiaqua: "When the continents were pulled apart, the sea rushed into the torn seafloor. The whirlpool that formed there never stopped turning"
def regiaqua():
    G = lambda *q: [(y, c, c, c) for y, c in q]
    s = start('regiaqua', G((0, (24, 96, 128)), (26, (56, 148, 166)), (44, (112, 196, 196)), (49, (104, 176, 178)), (50, (112, 98, 110)), (72, (92, 76, 98)), (111, (60, 48, 78))), [(44, 34, 62)] * 3)
    K = lambda c: s.k(c, c, c); b = s.img; O = Oog(6., 14., 250.)
    ba = K([(226, 190, 170), (182, 140, 136), (138, 102, 116), (100, 72, 98), (68, 48, 78), (42, 30, 58)])     # basalt, warm tegen het water
    k_ = K([(24, 16, 40)]); sg = K([(44, 34, 62)])
    vt = K([(28, 116, 146), (48, 146, 168), (84, 184, 192), (48, 146, 168), (28, 116, 146), (18, 88, 122)]); s.kring(vt, 6, 16)
    oog = K([(240, 255, 246), (186, 244, 232), (136, 222, 216)]); st = K([(84, 176, 184), (108, 196, 198), (142, 216, 210)])
    ver = K([(74, 160, 172), (54, 134, 154), (38, 108, 136)])
    lv = K([(255, 244, 168), (255, 196, 80), (250, 134, 50), (255, 196, 80)]); s.kring(lv, 4, 26); lr = K([(206, 74, 52), (138, 44, 58)])
    ro = K([(206, 226, 220), (146, 176, 186), (98, 128, 152), (66, 90, 122)])
    # het plafond is de draaikolk zelf, van onderaf gezien: een schuin vlak water dat rond een open oog draait
    CX, YH, F_, Hc, Z0 = 128., 46., 92., 10., 26.5
    zc = F_ * Hc / np.maximum(YH - yy - .5, .5); xc = (xx + .5 - CX) * zc / F_; rr = np.hypot(xc, zc - Z0); ho = np.arctan2(zc - Z0, xc); arm = ho * 3 / (2 * np.pi) + np.log(np.maximum(rr, 1.)) * 1.25 + .06 * np.sin(ho * 4 + rr * .35)
    al = vt + (arm * 6 % 6).astype(int); grens = 36.5 + 1.8 * np.sin(xx * .11) + 1.1 * np.sin(xx * .27 + 1); m = yy < grens; b[m] = al[m]
    sp_ = (arm % 1); re = 4.0 + 2.2 * (1 - sp_) ** 1.5; bin_ = 2.9 + .9 * (1 - sp_); b[((rr < re + 2.6) | (rr < 6.6)) & m] = oog + 2; b[(rr < re + .9) & m] = oog + 1; b[(rr < bin_) & m] = oog
    # het licht dat door het oog naar beneden valt, precies op de strijdplek
    u = np.clip((yy - 13) / 40., 0, 1); bm = (yy > 13) & (yy < 50) & (rr > np.maximum(re + 2.6, 6.6)); Q_ = (xx + .5 - CX - 48 * u) / (11 + 30 * u)
    som = lambda m: sum(np.roll(m.astype(int), (dy, dx), (0, 1)) for dy in (-1, 0, 1) for dx in (-1, 0, 1)); TN = np.full((H, W), 9)
    for i, (a, w, tot) in enumerate(((-.90, .12, 40), (-.52, .21, 56), (-.10, .26, 62), (.34, .23, 62), (.72, .15, 50), (1.0, .10, 36))):    # losse banen van ongelijke breedte die onderweg splitsen en oplossen
        g = yy / tot; v = (Q_ - a - .35 * w * np.sin(yy * .17 + i * 2.1)) / w; br_ = np.clip(1.12 - .60 * g ** 3, 0, 2) * (1 + .16 * np.sin(yy * .27 + i * 1.7)); q = (np.abs(v) < br_) & (yy < tot + 3 * np.sin(v * 2 + i))
        q &= ~(np.abs(v - .35 * np.sin(i * 2.4 + 1) - .15 * np.sin(yy * .25)) < np.clip((g - .55) * .6, 0, .26))
        for j, d in enumerate((1.04, 1.22)): q |= ((v - (.42 if (i + j) % 2 else -.3)) / .50) ** 2 + ((yy - tot * d) / 2.4) ** 2 < 1
        kern = .98 - .55 * np.abs(v) - .34 * np.abs(a) + .20 * np.sin(yy * .24 + i * 2); TN = np.where(q & bm, np.minimum(TN, np.where(kern > .62, 0, np.where(kern > .34, 1, 2))), TN)
    lm = bm & (som(TN < 9) >= 5); k0, k1 = lm & (som(TN == 0) >= 4), lm & (som(TN <= 1) >= 4); lm, k0, k1 = heel(lm, 12), heel(k0, 10), heel(k1, 10); b[lm] = st; b[k1 & lm] = st + 1; b[k0 & lm] = st + 2
    # de scheur loopt in de verte door: twee dieptes rots in de waas
    for pts, sd, c in (([(-6, 50), (-6, 24), (12, 21), (26, 27), (38, 25), (50, 34), (62, 37), (74, 44), (86, 50)], 3, 1), ([(262, 50), (262, 20), (246, 18), (232, 24), (222, 23), (212, 33), (203, 37), (196, 45), (188, 50)], 7, 1), ([(70, 50), (78, 42), (88, 40), (97, 44), (108, 46), (116, 50)], 5, 0)):
        M_, t = massa(boog(pts, 5), sd, dik=8, bol=2., barst=1, kop=False); tapijt(s, M_, t, [ver + max(c - 1, 0), ver + c - 1 if c else ver, ver + c, ver + c, ver + c + 1, ver + c + 1])
    kim = 49 - 1.6 * np.sin(xx * .07 + 1) - 1.0 * np.sin(xx * .19) - .6 * np.sin(xx * .43 + 2); b[yy > 49] = L; q = (yy <= 49) & (yy > kim); b[q] = ba + 3; b[(yy <= 50) & (yy > kim) & (yy <= kim + 1)] = ba + 2
    # de scheurwanden: hoge basaltkoppen met richels en pijlers, links dichtbij en rechts iets verder
    zst = lambda v, a, e: (lambda q: q * q * (3 - 2 * q))(np.clip((v - a) / (e - a), 0, 1))
    def hoogte(x, z):
        k = .8 * np.sin(z * .45 + 1) + .45 * np.sin(z * 1.1 + 2) + .25 * np.sin(z * 2.3)
        def wand(a, tot, f0): v = np.clip(a, 0, None); r = v * 2.3; tr = np.floor(r / f0) * f0 + f0 * zst(r / f0 % 1, .0, .55); return np.minimum(tr, tot + .5 * np.sin(x * .8 + z * .5)) + .10 * np.sin(z * 3.1 + r) * (v > .1)
        li_ = wand(-x - 13.2 - .10 * (z - 40) + 1.5 * k * .6, 9.6 * zst(-z, -62, -40) + 2.5, 1.9); re_ = wand(x - 17.6 + .02 * z + 1.2 * k, 8.2 * zst(-z, -64, -48) + 1.2, 1.6); return np.maximum(li_, re_)
    ZO = norm([-.20, .80, -.56]); T = terrein(O, hoogte, sol=ZO, z0=15., z1=64.); m = T['m'] & (T['y'] > .22); lg = .10 + .85 * T['li'] + .06 * np.sin(T['z'] * 1.3); tint(b, m, lg, [ba + j for j in range(6)], (.94, .76, .58, .43, .31), 7)
    for d in ((0, 1), (0, -1), (1, 0)): q = np.roll(m, d[::1], (0, 1)) & ~m; b[q & (yy > 49)] = sg
    rand_ = m & ~np.roll(m, 1, 0); b[rand_ & (yy > 1)] = ba + 1
    # de breuk in de bodem: gloeiend gesteente diep in een spleet met opstaande zwarte lippen; hij loopt van links voor naar de verte
    P = np.array(boog([(-10, 100), (12, 96), (24, 88), (44, 85), (58, 76), (80, 74), (92, 65), (108, 62), (116, 55), (128, 51)], 6)); best, sp = np.full((H, W), 99.), np.zeros((H, W))
    for i, (x, y) in enumerate(P): d = np.hypot(xx - x, (yy - y) * 2.1); w_ = np.interp(y, [50, 62, 80, 100], [1.6, 4.2, 8., 12.]) * (1 + .20 * np.sin(i * .9) + .12 * np.sin(i * 2.1)); d = d / w_; k = d < best; best = np.where(k, d, best); sp = np.where(k, i, sp)
    vl = (b == L) | (b == sg)
    b[vl & (best < 1.62)] = ba + 4; bov = np.roll(best < 1.42, 1, 0) & ~(best < 1.42); b[vl & (best < 1.42) & ~np.roll(best < 1.42, 1, 0)] = ba + 2; b[vl & (best < 1.02)] = ba + 5
    b[vl & (best < .86)] = lr; gl = vl & (best < .60); b[gl] = (lv + (sp * .55).astype(int) % 4)[gl]; onder = vl & (best >= .60) & (best < .95) & (np.roll(best, 2, 0) < .60); b[onder] = lr + 1
    for pt in ([(60, 78), (68, 84), (66, 90), (74, 96)], [(26, 90), (32, 97), (42, 99)], [(92, 68), (100, 72), (99, 77), (110, 82)], [(118, 82), (128, 88), (140, 90), (146, 96)], [(180, 92), (190, 97), (204, 98)]):
        l_ = lijn(pt) & (b == L); b[np.roll(l_, 1, 0) & (b == L)] = ba + 3; b[l_] = sg
    # kussenlava en brokken langs de breuk; de kanten naar de gloed toe zijn warm
    KE = [(36, 97, 9, 8), (48, 100, 7, 6), (22, 106, 9, 7), (70, 88, 7, 6), (80, 86, 5, 4.4), (103, 76, 6, 5.5), (112, 72, 4.4, 4), (62, 66, 5, 4.6), (53, 68, 4, 3.4), (152, 99, 9, 7.5), (165, 102, 6, 5), (228, 98, 10, 9), (213, 102, 6, 5), (244, 104, 8, 8), (120, 92, 5, 4), (92, 57, 4, 3.6)]
    ks = keien(O, KE, Mat(ba, 6, [.84, .64, .48, .34, .22]), 6); r = reken(O, ks); q = (r['idn'] == -2) & (r['sch'] < .5) & (yy > 52) & (b == L); b[q] = sg; zet(b, r, ks, k_, 5)
    # strijdplekken: platen zeebodem in de lichtkegel
    for p_, sd in ((FOE, 4), (ME, 8)): plaat(b, p_, (ro, ro + 1, ro + 2), (ba + 1, ba + 2, ba + 3, ba + 4), sg, sd, 10, .05, None, (124, 145, 170, 190, 215))
    pl = np.isin(b, (ro + 1,)) & (schijf(FOE) < 1); q = np.zeros((H, W), bool)
    for x, y, a, c in ((168, 60, 30, 4.6), (190, 62, 28, 5.2), (176, 67, 26, 3.4), (150, 64, 13, 2.2), (214, 67, 11, 2.0), (204, 71, 12, 1.6), (156, 70, 9, 1.4), (138, 61, 6, 1.1), (226, 61, 5, 1.1)): q |= ell(x + 1.5 * np.sin(yy * 1.1 + x), y, a * (1 + .08 * np.sin(yy * 1.7 + x)), c) < 1       # de banen waaieren uit in vlekken licht
    q &= pl; lp_ = K([(176, 206, 206)]); b[q] = lp_
    scheuren(b, ro, ro + 3)
    # schoorstenen van de zeebodem, met pluimen die opstijgen en naar het oog toe buigen
    def schoorsteen(x, y, w, h, sd):
        """een ruwe mineraalschoorsteen: brede puinvoet, hoekige geledingen die naar boven smaller worden, afgebroken top"""
        g = O.grond(x, y); q = g[2] / O.f; w, h = w * q, h * q; fs = np.random.default_rng(sd).uniform(0, 6.28, 6); lg = [0, .20, .43, .60, .82, 1.02]; br = [1.0, .66, .60, .44, .42, .30]
        def fn(p):
            v = p[1] / h; X, Z = p[0] - g[0] - .30 * w * np.sin(v * 3.2 + fs[0]), p[2] - g[2]; hh = np.arctan2(Z, X); R = np.interp(v, np.sort(np.r_[lg, np.array(lg[1:-1]) + .03]), [br[0], br[0] * .82, br[1] * 1.22, br[1], br[2] * 1.28, br[2], br[3] * 1.30, br[3], br[4] * 1.25, br[5]]) * w
            R = R * (1 + .13 * np.sign(np.sin(hh * 4 + fs[1] + v * 2)) * np.abs(np.sin(hh * 4 + fs[1] + v * 2)) ** .6 + .10 * np.sin(hh * 9 + fs[2] + v * 11)) + .10 * w * np.sin(v * 17 + hh * 2 + fs[3]); return np.maximum(np.hypot(X, Z) - R, p[1] - h * (1 + .05 * np.sin(hh * 3 + fs[4]))) * .5
        return Ding(fn, (g[0], h * .5, g[2]), max(h * .62, w) * 1.25, Mat(ba, 6, [.80, .62, .47, .34, .22]), groep=300 + sd)
    PIJP = [(19, 78, 10, 35, 1), (35, 81, 7.5, 20, 2), (229, 58, 7.5, 24, 3)]; TB = [schoorsteen(*q) for q in PIJP]; rt = reken(O, TB, verst=60); q = (rt['idn'] == -2) & (rt['sch'] < .5) & (yy > 52) & (b == L); b[q] = sg; b2 = b.copy(); zet(b, rt, TB, k_, 4); pv = (schijf(FOE) < 1.02); b[pv] = b2[pv]; tops = []
    for i in range(3):
        m = rt['idn'] == i; y = np.nonzero(m)[0].min(); x = float(np.nonzero(m[y + 1])[0].mean()); tops.append((x, y)); w = 3.4 if i != 1 else 2.6; b[m & (ell(x, y + .5, w, 1.6) < 1)] = lr; b[m & (ell(x, y + .3, w - 1, .9) < 1)] = lv + 1
        q = m & (yy > y + 2) & (yy < y + 5 + 2 * np.sin(xx * 1.9)) & (np.abs(xx - x) < 2.2); b[q] = lr
    rk = K([(166, 226, 222), (104, 182, 190), (62, 136, 158), (40, 104, 134)]); kaal = b.copy()
    def beeld(p):
        i_ = kaal.copy()
        for (x, y), tot, w, kant, fs in ((tops[0], 38, 6.4, 1, 0.), (tops[1], 26, 4.6, 1, .5), (tops[2], 38, 6., -1, .3)):
            n = 10; Zt = np.full((H, W), -1.); lt = np.zeros((H, W)); hart = lambda v: x + kant * 8 * v ** 1.6 + 2.4 * v * np.sin(2 * np.pi * (v * 1.6 - p - fs))
            for j in range(-2, n + 2):                                          # een doorlopende kolom van overlappende bollen, om en om links en rechts; bovenaan worden ze kleiner en drijven uit elkaar
                v = (j + 2 * ((p + fs) % 1)) / n; zij = 1 if j % 2 else -1
                if not 0 <= v <= 1: continue
                R = (1.0 + w * .80 * v ** .7) * np.interp(v, [0, .55, .75, .90, 1], [1, 1, .80, .48, 0]) * (1.14 if j % 2 else .90); X, Y = hart(v) + zij * w * (.10 + 1.05 * v) * v ** .4 * .8, y + 1 - tot * v
                a_, e_ = (xx + .5 - X) / max(R * 1.05, .1), (yy + .5 - Y) / max(R * 1.12, .1); r2_ = a_ * a_ + e_ * e_; Z_ = np.where(r2_ < 1, np.sqrt(np.clip(1 - r2_, 0, 1)) * R + .02 * j, -1.); m = Z_ > Zt; Zt = np.where(m, Z_, Zt)
                u_ = np.clip((xx + .5 - hart(v)) / (w * (.5 + 1.1 * v)), -1, 1); lt = np.where(m, -.42 * a_ - .30 * e_ - .40 * u_ + .10, lt)
            m = heel(Zt > 0, 4); tint(i_, m, lt, [rk, rk + 1, rk + 2, rk + 3], (.34, -.08, -.46), 6)
        return i_
    FM = [beeld(i / 6) for i in range(6)]; s.img = FM[0]
    for v_ in ((0, 0, 48, 48), (24, 48, 24, 16), (208, 0, 40, 48)): s.film(v_, FM, 11)
    s.deeltjes = (3, 5, 2, 8, [(206, 250, 240)] * 3)                             # zeesneeuw die langzaam omlaag dwarrelt
    s.paletten = PALET.get(s.naam); return s


# ================================================================ Regicosmo: tussen de brokken van een planeetring ("it is the oldest of its kind"; losse hemellichamen; signature Alignment: hemellichamen op een lijn)
def regicosmo():
    G = lambda *q: [(y, c, c, c) for y, c in q]
    s = start('regicosmo', G((0, (6, 10, 30)), (48, (10, 26, 50)), (49, (10, 26, 50)), (111, (8, 14, 36))), [(14, 16, 38)] * 3)
    K = lambda c: s.k(c, c, c); b = s.img
    pl = K([(206, 255, 232), (128, 226, 200), (62, 176, 166), (32, 124, 134), (20, 80, 102), (12, 46, 72)]); pw = K([(255, 250, 220), (210, 236, 196), (140, 196, 170), (76, 142, 140)])
    ri = K([(255, 240, 196), (240, 204, 140), (204, 156, 106), (150, 108, 88), (98, 70, 76), (56, 42, 62)])
    ro = K([(222, 214, 226), (170, 160, 188), (122, 112, 150), (82, 74, 114), (52, 46, 82), (30, 26, 54)]); k_ = K([(12, 10, 28)]); sg = K([(24, 20, 44)])
    gl = K([(255, 252, 232), (240, 204, 140), (204, 156, 106), (240, 204, 140)]); s.kring(gl, 4, 30); wit = K([(255, 255, 255), (150, 196, 220)]); ZO = norm([-.70, .52, -.48])
    # sterren: weinig, en ook een baan van ver stof
    rs = np.random.default_rng(9)
    for i in range(60): b[int(rs.integers(0, 100)), int(rs.integers(0, 240))] = wit + (i % 3 > 0)
    # de reuzenplaneet: een bol met windbanden die in elkaar kolken, licht van linksboven, een schaduwkant met teruggekaatst licht
    PX, PY, PR, KA = 158., 24., 57., -.20; U, V = (xx + .5 - PX) / PR, (yy + .5 - PY) / PR; r2 = U * U + V * V; bol = r2 < 1; Z = np.sqrt(np.clip(1 - r2, 0, 1)); lic = U * ZO[0] - V * ZO[1] - Z * ZO[2]
    a, e = U * np.cos(KA) - V * np.sin(KA), U * np.sin(KA) + V * np.cos(KA); br_ = e * np.cos(.42) + Z * np.sin(.42); ln_ = np.arctan2(a, Z * np.cos(.42) - e * np.sin(.42))
    st_ = np.exp(-((ln_ + .50 + (br_ - .27) * 1.2) / .42) ** 2 - ((br_ - .27) / .085) ** 2); w = br_ + .10 * st_ * np.sin((ln_ + .5) * 6) + .018 * np.sin(ln_ * 7 + br_ * 9) + .012 * np.sin(ln_ * 15 + br_ * 21); B_ = np.interp(w, [-1, -.62, -.60, -.34, -.32, -.10, -.08, .10, .12, .40, .42, .66, .68, 1], [0, 0, 1, 1, 0, 0, 2, 2, 0, 0, 1, 1, 0, 0]); 
    lp = .20 + .86 * np.clip(lic, 0, 1) + .05 * np.sin(w * 26); tint(b, bol, lp - .13 * (B_ > .5) * (B_ < 1.5), [pl + j for j in range(6)], (1.00, .80, .58, .38, .25), 8); q = bol & (B_ > 1.5) & (lp > .34); tint(b, q, lp, [pw, pw + 1, pw + 2, pw + 3], (.98, .80, .56), 6)
    wv = np.hypot((ln_ + .50) / .42, (br_ - .27) / .10); sl = np.sin(np.arctan2((br_ - .27) / .10, (ln_ + .50) / .42) * 1. + wv * 7.5); q = bol & (wv < 1 + .12 * np.sin(ln_ * 9)); tint(b, q & (sl > -.15), lp, [pw, pw + 1, pw + 2, pw + 3], (.98, .80, .56), 4); b[q & (sl <= -.15)] = np.where(lp > .7, pl + 2, pl + 3)[q & (sl <= -.15)]; b[bol & (r2 > .955) & (lic > .30)] = pl
    # de ring: een schijf puin om de planeet, van dichtbij gezien, met kieren waar de ruimte doorheen schijnt
    f, eh, zp, yh = 170., 44., 170., PY - 44.; hk = .13; X_, Y_ = (xx + .5 - PX) * np.cos(hk) - (yy + .5 - PY) * np.sin(hk), (xx + .5 - PX) * np.sin(hk) + (yy + .5 - PY) * np.cos(hk)
    zg = f * eh / np.maximum(Y_ + 44., .5); xg = X_ * zg / f; R = np.hypot(xg, zg - zp); RP = PR * zp / f; k = R / RP; h = np.arctan2(zg - zp, xg); k = k + .006 * np.sin(h * 9) + .004 * np.sin(h * 23 + 1)
    kn = [1.22, 1.30, 1.42, 1.47, 1.60, 1.72, 1.80, 1.86, 1.98, 2.10, 2.16, 2.30, 2.44, 2.52, 2.70, 2.86, 2.95, 3.2]; kl = [4, 3, 2, 1, 2, 0, 1, -1, 2, 1, 3, 1, 2, 4, 2, 3, 5]
    voor = (Y_ > -2) | ~bol; ring = voor & (Y_ > -30)
    zp3 = np.stack([xg, np.zeros_like(xg), zg - zp]) / RP; t_ = -(zp3 * ZO[:, None, None]).sum(0); dl = np.sqrt(np.clip((zp3 ** 2).sum(0) - t_ ** 2, 0, None)); sch = (t_ > 0) & (dl < 1.0)   # schaduw van de planeet op de ring
    for a, e, c in zip(kn, kn[1:], kl):
        m = ring & (k >= a) & (k < e)
        if c < 0: b[m & bol] = np.where(b == pl, pl + 3, pl + 5)[m & bol]; continue
        b[m] = np.where(sch, ri + 5, ri + c)[m]
        q = m & (k > e - .02 * (e - a) * 4) & ~sch & (Y_ > 14); b[q] = ri + min(c + 1, 5)
    # glinsterend gruis dat met de banen meeloopt
    for i in range(150):
        kk, hh = rs.uniform(1.25, 2.9), rs.uniform(-3.1, -.05); x3, z3 = kk * RP * np.cos(hh), kk * RP * np.sin(hh) + zp
        if z3 < 20: continue
        X3, Y3 = x3 * f / z3, f * eh / z3 - 44.; sx, sy = PX + X3 * np.cos(hk) + Y3 * np.sin(hk), PY - X3 * np.sin(hk) + Y3 * np.cos(hk); xi, yi = int(sx), int(sy)
        if 0 <= xi < 240 and 30 < yi < 110 and b[yi, xi] in range(ri, ri + 5): b[yi, xi] = gl + i % 4; b[yi, min(xi + 1, 239)] = gl + i % 4 if yi > 60 else b[yi, min(xi + 1, 239)]
    # drie manen op een lijn, van klein en ver naar groot en dichtbij (Alignment)
    O = Oog(0., 40., 200., 120.)
    def maan(x, y, a, z, sd):
        c = np.array([(x - 120) * z / 200, (40 - y) * z / 200, z]); R0 = a * z / 200; rn = np.random.default_rng(sd); pt = [(norm([rn.uniform(-.8, .6), rn.uniform(-.7, .8), -rn.uniform(.5, .9)]), rn.uniform(.10, .30)) for _ in range(9)]
        def fn(p, c=c, R0=R0):
            q = (p - c[:, None]) / R0; d = np.sqrt((q ** 2).sum(0)) - 1
            for n, e in pt: j = np.sqrt(((q - n[:, None]) ** 2).sum(0)); d = np.maximum(d, .10 * np.clip(1 - (j / e) ** 2, 0, 1) - .10 * 0 + d) - .035 * np.exp(-((j - e) / .07) ** 2)
            return d * R0 * .7
        return Ding(fn, c, R0 * 1.15, Mat(ro, 6, [.82, .62, .44, .29, .18]), rand=False)
    MN = [maan(24, 14, 15.5, 30., 14), maan(62, 7, 7., 36., 5), maan(85, 3, 3.6, 40., 8)]; r = reken(O, MN, verst=80, grond=False, sol=ZO); zet(b, r, MN, k_, 4, rand=False)
    # de brokken: hoekig puin dat vrij zweeft, groot vooraan en klein in de verte; elk brok draait en deint langzaam
    BR = [(14, 62, 13, 10), (29, 54, 4, 3.2), (36, 60, 2.6, 2), (5, 91, 15, 12), (25, 97, 6, 4.6), (52, 80, 4, 3), (58, 84, 2.6, 2), (71, 96, 12, 9), (88, 89, 4, 3.2), (106, 72, 5.4, 4.2), (98, 67, 2.6, 2), (113, 99, 8, 6), (76, 62, 3, 2.4), (83, 59, 2.2, 1.8), (232, 47, 7, 5.6), (221, 42, 2.8, 2.2), (236, 94, 13, 10), (216, 101, 5, 4), (186, 103, 11, 8), (170, 98, 4, 3), (152, 104, 7, 5), (142, 97, 2.8, 2.2)]
    def brok(x, y, w, h, i):
        z = 24. - (y - 40) * .08; c = np.array([(x - 120) * z / 200, (40 - y) * z / 200, z]); rn = np.random.default_rng(40 + i); vl = [norm(rn.normal(0, 1, 3)) for _ in range(11)] + [norm([-.5, .7, -.6]), norm([.8, -.1, -.6]), norm([-.7, -.4, -.6])]; af = rn.uniform(.62, .86, 14); big = w > 6.5; w, h = w * z / 200, h * z / 200
        def fn(p, c=c):
            q = np.stack([(p[0] - c[0]) / w, (p[1] - c[1]) / h, (p[2] - c[2]) / w]); d = np.sqrt((q ** 2).sum(0)) - 1
            for n, a_ in zip(vl, af): d = np.maximum(d, (q * n[:, None]).sum(0) - a_)
            if big: d = d + .055 * np.sin(q[0] * 5 + i) * np.sin(q[1] * 6 + i * 2) + .035 * np.sin(q[0] * 11 + q[1] * 7 + i); j = np.sqrt((q[0] + .30) ** 2 + (q[1] - .02 * i % .3) ** 2) / .26; d = d + .10 * np.clip(1 - j ** 2, 0, 1)
            return d * min(w, h) * .8
        return Ding(fn, c, max(w, h) * 1.05, Mat(ro, 6, [.84, .62, .44, .30, .18]), groep=100 + i)
    # strijdplekken: twee grote platgeslagen brokken; onder de rand hangt ruw gesteente
    b1 = b.copy()
    for p_, sd in ((FOE, 4), (ME, 8)):
        m, al = plaat(b, p_, (ro, ro + 1, ro + 2), (ro + 1, ro + 2, ro + 3, ro + 4), sg, sd, 14, .07, None, (124, 145, 170, 190, 215)); weg = (b == sg); b[weg] = b1[weg]
    for x, y, a in ((132, 60, 5), (212, 57, 6), (188, 69, 4), (152, 53, 3), (40, 108, 5)):                                # inslagputjes
        q = (schijf(FOE) < .97) | (schijf(ME) < .97); e1 = ell(x, y, a, a * .40); b[q & (e1 < 1)] = ro + 2; b[q & (ell(x, y + .8, a * .8, a * .26) < 1)] = ro + 1; b[q & (e1 >= 1) & (ell(x, y + .7, a + .9, a * .40 + .7) < 1) & (yy > y)] = ro
    scheuren(b, ro, ro + 3); kaal = b.copy(); pv = (schijf(FOE) < 1) | (schijf(ME) < 1); vak = np.zeros((H, W), bool); vak[40:, :] = 1
    VK = ((0, 40, 48, 72), (88, 56, 32, 24), (40, 72, 24, 16), (56, 80, 32, 32))
    los = [any((x - w - 2 >= a or a == 0) and x + w + 2 <= a + c and y - h - 3 >= e and y + h + 3 <= e + g for a, e, c, g in VK) for x, y, w, h in BR]      # alleen brokken die heel in een filmvak passen, deinen
    def beeld(p):
        D = [brok(x, y + los[i] * 1.6 * np.sin(2 * np.pi * p + i * 1.7), w, h, i) for i, (x, y, w, h) in enumerate(BR)]; r = reken(O, D, verst=60, grond=False, sol=ZO); i_ = kaal.copy(); zet(i_, r, D, k_, 5); i_[pv] = kaal[pv]; return i_
    FM = [beeld(i / 6) for i in range(6)]; s.img = FM[0]
    for v_ in VK: s.film(v_, FM, 16)
    s.paletten = PALET.get(s.naam); return s


SCENES = [regiaqua, regicosmo]


def main():
    """vel: per scene het beeld op 3x (drie standen gelijk) en het gevechtsscherm met de eigen Pokemon als tegenstander"""
    from finale_fire import gevecht
    n = [f.__name__ for f in SCENES]; B, Hh = 960, 448; v = Image.new('RGB', (2 * (B + 8) + 8, len(n) * (Hh + 26) + 8), (24, 20, 28)); d = ImageDraw.Draw(v)
    for i, q in enumerate(n):
        y = 8 + i * (Hh + 26); a = Image.open(f'{HIER}/beeld/{q}_dag.png').convert('RGB').crop((0, 0, 240, 112))
        for j, (a_, lab) in enumerate(((a, 'dag, avond en nacht gelijk'), (gevecht(a, q, 'growlithe').crop((0, 0, 240, 112)), 'gevecht'))): d.text((8 + j * (B + 8), y), f'{q}: {lab}', fill=(255, 226, 150)); v.paste(a_.resize((B, Hh), 0), (8 + j * (B + 8), y + 14))
    v.save(f'{HIER}/vel_g3_legende2.png'); print('vel_g3_legende2.png', v.size)


if __name__ == '__main__': main()
