"""Ronde 6, reeks 3, groep legende: het gevecht met Mamallpa, Kunturay, Pumakay en Yakuray, elk op een eigen plek.
De plekken komen uit de goedgekeurde gevechtsintro's (docs/concept/intros/, docs/concept/pokemon/). Rots, poort en stammen zijn driedimensionaal gebouwd en per pixel
doorgerekend (zie g3_steen.py). Gebruik: python3 bouw.py g3_legende [scene]; daarna python3 g3_legende.py voor het vel met het gevechtsscherm."""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import Scene, schijf, heel, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, lijn, dx_
from droom import kls, ell, tint, trossen, plaat, buis2, sprietjes
from grot import massa, tapijt
from gym import Ding, Mat, doos3, staaf3
from g3_steen import SOL, start, norm, Oog, reken, zet, keien, metsel, hemellicht

X_ = np.arange(W)

# PALET-BEGIN: vier groepen kleurnummers per scene, vooraf gezocht zodat er zo min mogelijk pixels van kleur veranderen; wijzigt een scene van kleuren, dan opnieuw zoeken
PALET = {}
PALET['mamallpa'] = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 16, 27], [1, 2, 4, 9, 13, 14, 15, 16, 19, 20, 22, 23, 24, 34], [1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 16], [1, 2, 3, 4, 5, 27, 28, 31, 32, 33, 34, 35, 36, 37]]
PALET['kunturay'] = [[2, 3, 4, 7, 8, 10, 11, 13, 14, 17, 18, 19, 20, 21], [6, 7, 8, 9, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23], [1, 5, 7, 8, 9, 13, 14, 16, 18, 19, 20, 21, 22, 23], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 18, 22, 23]]
PALET['pumakay'] = [[4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 17, 26, 27, 28], [8, 9, 10, 11, 12, 13, 14, 19, 20, 21, 22, 27, 28, 29], [3, 4, 5, 6, 7, 8, 9, 10, 11, 18, 19, 20, 21, 22], [1, 2, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 17, 18]]
PALET['yakuray'] = [[1, 3, 4, 6, 8, 9, 10, 11, 12, 15, 20, 23, 34, 35], [15, 18, 20, 24, 25, 26, 27, 28, 29, 30, 31, 42, 44, 45], [3, 4, 13, 14, 15, 16, 18, 20, 21, 34, 35, 36, 37, 38], [8, 9, 10, 11, 12, 13, 20, 23, 25, 27, 28, 29, 37, 38]]
# PALET-EIND
















def zmin(a, b, k):
    """zachte vereniging van twee afstanden: vormen vloeien in elkaar over"""
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)


def vuur(b, x, y, w, h, p, fase, c, zij=((-.72, .52, .50, 2.1), (.74, .56, .62, 4.2))):
    """een volle vlam met een bolle buik en een zwaaiende punt, met links en rechts een lagere tong; p = 0..1 rond, c = kleuren van rand naar hart"""
    def tong(x_, w_, h_, fs, k, l):
        hh = h_ * (1 + .10 * np.sin(2 * np.pi * p + fs)) * l; v = (y - yy) / hh; v_ = np.clip(v, 0, 1); br = np.interp(v_, [0, .10, .26, .44, .62, .80, .92, 1], [.62, .90, 1., .80, .50, .30, .20, .08]) * w_ * k
        as_ = x_ + w_ * (.62 * v_ ** 1.2 * np.sin(2 * np.pi * p + fs - 5.2 * v_) + .20 * np.sin(fs) * v_); return (np.abs(dx_(as_)) < br) & (v >= 0) & (v < 1)
    for i, (k, l) in enumerate(((1., 1.), (.66, .72), (.36, .42))):
        m = tong(x, w, h, fase, k, l)
        if i < 2:
            for u, w2, h2, f2 in zij: m |= tong(x + u * w, w * w2, h * h2, fase + f2, k, l)
        b[heel(m, 5)] = c[i]


def rotsboog(O, pts, dik, z, sd, mat, rib=0., ruw=1.):
    """een arm van rots langs een lijn op het scherm (boog, naald, zuil): bulten, breuken en, met rib, staande ribben zoals basalt"""
    P = [((x - O.cx) * z / O.f, O.eh - (y - O.yh) * z / O.f) for x, y in boog(pts, 5)]; R_ = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(dik)), dik) * z / O.f; fs = np.random.default_rng(sd).uniform(0, 6.28, 6)
    def f(p):
        d = np.full(p.shape[1], 1e9)
        for (a, e), (c, g), q, w in zip(P, P[1:], R_, R_[1:]): d = zmin(d, staaf3(p, (a, e, z), (c, g, z), q, w), .35)
        y = p[1] + .35 * np.sin(p[0] * .9 + fs[0]) + .2 * np.sin(p[2] * 1.4 + fs[1]); g_ = np.abs((y / 1.9 + .35 * np.sin(p[1] * .5 + fs[3]) + fs[2]) % 1 - .5) * 2; h = p[0] * .8 + p[1] * .35 + p[2] * .9; k = np.abs((h / 2.7 + .3 * np.sin(p[1] * .8 + fs[3])) % 1 - .5) * 2
        return (d + ruw * (-.30 * np.minimum(g_ * 1.6, 1) * (.35 + .65 * (np.sin(p[0] * .7 + fs[1]) > -.2)) - .20 * np.cos(h * 1.5 + fs[3]) - .5 * np.clip(.16 - k, 0, .16) * -4 + .22 * np.sin(p[0] * .9 + fs[4]) * np.sin(p[1] * 1.0 + fs[5]) + rib * (np.abs(np.sin(p[0] * 1.5 + p[2] * .9 + .3 * np.sin(p[1] * .6) + fs[1])) - .5))) * .6
    c = np.mean(P, 0); return Ding(f, (c[0], c[1], z), max(np.hypot(x - c[0], y - c[1]) for x, y in P) + max(R_) + .8, mat)


def bel(b, x, y, maat, c):
    """luchtbel: holle bol met een lichte rand en een fonkeling linksboven; c = (wit, rand, vulling)"""
    V = (('ab', 'bc'), ('.bb.', 'bacb', 'bccb', '.bb.'), ('.bbb.', 'baccb', 'bcccb', 'bccab', '.bbb.'))[maat]
    for j, q in enumerate(V):
        for i, k in enumerate(q):
            if k != '.' and 0 <= int(y) + j < H: b[int(y) + j, (int(round(x)) + i) % W] = c['abc'.index(k)]


# ================================================================ Pumakay: een verlaten mijn die in een nacht weer bos is (lore en intro r3: de kale mijn waar het bos uit zijn stappen teruggroeit)
def blad(b, x0, y0, x1, y1, w, c, bocht=.25, plek=None):
    """een breed blad langs een gebogen nerf: de helft naar het licht is licht, de andere helft donker, met een nerf en een donkere rand onder. c = (glans, licht, basis, donker, kern)"""
    mx, my = (x0 + x1) / 2 + (y1 - y0) * bocht, (y0 + y1) / 2 - abs(x1 - x0) * abs(bocht) - 1; P = np.array(boog([(x0, y0), (mx, my), (x1, y1)], 16)); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]
    best, u, s_ = np.full((H, W), 99.), np.zeros((H, W)), np.zeros((H, W)); n = len(P); rx, ry = x1 - x0, y1 - y0; kant = 1 if -ry * -.5 + rx * -.8 > 0 else -1
    for i, ((x, y), (tx, ty)) in enumerate(zip(P, T)):
        a, e = dx_(x), yy - y; d = np.hypot(a, e); k = d < best; best = np.where(k, d, best); u = np.where(k, (a * -ty + e * tx) * kant, u); s_ = np.where(k, i / (n - 1), s_)
    br = w * np.interp(s_, [0, .12, .35, .6, .85, 1], [.25, .7, 1, .92, .5, .08]); m = best < br
    if plek is not None: m &= plek
    v = u / np.maximum(br, .5); t = np.where(v > .55, 1, np.where(v > .10, 0 if w > 2.4 else 1, np.where(v > -.45, 2, 3))); t = np.where((np.abs(v) < .55 / np.maximum(br, .6)) & (w > 2.2), 3, t); o = m & (~np.roll(m, -1, 0) | ~np.roll(m, -1, 1)); t = np.where(o, 4, t); b[m] = np.array(c)[t][m]; return m


def klokje(i_, x, y, m, c):
    """een klokbloem met licht links; m = maat 0-2, c = eerste van vier tinten"""
    V = ((".a.", "bbc", ".c."), ("a.b.", "bbcc", "bccd", ".cd."), (".a.b.", "abbcc", "bbccd", "bcccd", ".cdd."))[m]
    for j, q in enumerate(V):
        for z, k in enumerate(q):
            if k != '.' and 0 <= y + j < H: i_[y + j, (x + z) % W] = c + 'abcd'.index(k)


def plukjes(b, gr, extra=()):
    """platte grasplukjes op de twee strijdplekken"""
    for p_, V in ((FOE, ((-.66, .10), (-.58, .22), (-.50, .06), (.30, -.52), (.40, -.40), (.64, .16), (.74, .02), (.10, .62), (.20, .50))), (ME, ((-.50, -.62), (-.38, -.52), (.30, -.66), (.42, -.54), (-.05, -.40)))):
        for u, v in V:
            x, y = int(p_[0] + u * p_[2]), int(p_[1] + v * p_[3])
            for dx, dy, c_ in ((0, 0, 2), (1, 0, 2), (2, 0, 2), (-1, -1, 0), (1, -1, 0), (3, -1, 0), (1, -2, 0)): b[y + dy, x + dx] = gr + c_


def pumakay():
    s = start('pumakay', [(0, (196, 236, 206), (255, 206, 140), (54, 84, 134)), (26, (132, 206, 184), (240, 142, 112), (38, 64, 116)), (48, (72, 158, 148), (176, 88, 98), (26, 48, 92)),
                          (49, (96, 164, 92), (178, 132, 78), (32, 74, 84)), (74, (74, 140, 80), (146, 100, 70), (26, 60, 74)), (111, (44, 98, 68), (98, 64, 60), (16, 40, 56))], [(34, 82, 62), (78, 48, 56), (12, 30, 48)])
    b = s.img; O = Oog(6., 14., 250.)
    ho = kls(s, [(214, 178, 132), (172, 130, 98), (130, 92, 78), (92, 62, 64), (60, 40, 52), (36, 24, 40)], [(255, 194, 122), (212, 136, 88), (156, 90, 74), (106, 58, 64), (66, 34, 52), (38, 18, 38)], [(112, 122, 156), (82, 88, 128), (58, 62, 102), (40, 42, 78), (26, 28, 58), (14, 14, 36)])
    gr = kls(s, [(200, 232, 112), (136, 196, 82), (82, 152, 76), (46, 108, 74), (26, 70, 64)], [(250, 212, 104), (212, 160, 76), (152, 114, 70), (98, 80, 66), (58, 48, 58)], [(96, 158, 124), (64, 118, 108), (42, 84, 92), (26, 56, 74), (16, 34, 54)])
    ve = kls(s, [(104, 182, 160), (68, 144, 140), (44, 110, 120), (30, 82, 100), (20, 58, 80)], [(222, 128, 106), (182, 98, 98), (140, 74, 90), (104, 56, 82), (74, 40, 72)], [(40, 66, 112), (30, 52, 96), (24, 42, 82), (18, 32, 68), (12, 22, 52)])
    k_ = s.k([(24, 20, 34)], [(30, 14, 34)], [(8, 8, 26)]); sg = s.k([(38, 88, 64)], [(92, 58, 58)], [(14, 34, 50)])
    pa = s.k([(255, 226, 255), (232, 156, 246), (178, 92, 214), (112, 52, 150)], [(255, 226, 255), (244, 156, 236), (194, 88, 196), (120, 46, 128)], [(255, 236, 255), (240, 160, 255), (176, 96, 232), (92, 48, 150)])
    ij = kls(s, [(206, 160, 134), (150, 104, 98), (98, 66, 76)], [(248, 170, 112), (180, 98, 82), (110, 56, 68)], [(120, 124, 166), (78, 80, 124), (46, 46, 84)])
    # bos in de verte: drie dieptes stammen, hoe dichterbij hoe donkerder; achter de tegenstander blijft het diep en rustig
    def boomver(i_, x, y1, w, c, zw, sd):
        """een boom in de nevel: licht gebogen stam met wortelvoet en een paar takken, zonder harde rand"""
        rn = np.random.default_rng(sd); f_ = rn.uniform(0, 6); u = np.linspace(0, 1, 9); P = [(x + zw * v + 1.3 * w ** .5 * np.sin(v * 4 + f_) * v, y1 - (y1 + 5) * v) for v in u]; g = (.62, .10, -.45, -.9)
        for kant, l_, h_ in ((-1, 2.6, 4), (1, 2.3, 3.4), (.2, 1.2, 2)): buis2(i_, [(x + kant * w * .3, y1 - h_ * w ** .5 - 1), (x + kant * w * 1.1, y1 - 1.8), (x + kant * w * l_, y1 + .4)], [w * .7, w * .55, .5], c, g)
        for v, kant, l_ in ((rn.uniform(.40, .52), 1, 3.4), (rn.uniform(.60, .72), -1, 3.9), (rn.uniform(.80, .9), 1, 3.)):
            j = int(v * 8); X, Y = P[j]; k_t = kant * (1 if sd % 2 else -1); buis2(i_, [(X, Y + 1), (X + k_t * w * l_ * .5, Y - 3.2), (X + k_t * w * l_ * .85, Y - 7), (X + k_t * w * l_, Y - 12)], [w * .5, w * .42, w * .32, .5], c, g)
        buis2(i_, P, [w * q for q in (1.35, 1.05, .95, .90, .88, .86, .84, .84, .84)], c, g)
    def kroon(rij, c, g=(.72, .22, -.25, -.62)): trossen(b, rij, c, g, (.07, 6), 1)
    b[(yy > 30) & (yy < 49) & (yy > 40 + 2.5 * np.sin(xx * .16) + 1.6 * np.sin(xx * .37 + 1))] = ve
    for x, w, z, sd in ((7, 1.5, 2, 1), (52, 1.8, -3, 2), (148, 1.7, 3, 4), (225, 1.7, -3, 7)): boomver(b, x, 47, w, [ve, ve, ve + 1, ve + 1, ve + 1], z, sd)
    for x, w, z, sd in ((-1, 3.6, 5, 11), (82, 3.0, -4, 12), (167, 3.6, -5, 13), (240, 4.0, 5, 15)): boomver(b, x, 50, w, [ve + 1, ve + 2, ve + 2, ve + 3, ve + 4], z, sd)
    kroon([(x, y, a, a * .62) for x, y, a in ((12, 50, 8), (27, 49, 9), (46, 50, 7), (63, 49, 8), (150, 50, 7), (181, 49, 8), (195, 50, 9), (212, 49, 8), (225, 50, 7), (253, 50, 6))], [ve + 1, ve + 2, ve + 2, ve + 3, ve + 4])
    # de reus: een stam met plankwortels die over de mijngang heen gegroeid is
    gz = 38.5; px = gz / O.f; cx = (116 - O.cx) * px; fs = np.random.default_rng(8).uniform(0, 6.28, 6); g_ = lambda x, y: O.grond(x, y)
    WT = [((62, 63), .9, 3.4), ((36, 57), 1.0, 4.2), ((80, 72), .85, 2.9), ((142, 58), .8, 3.0), ((160, 53), .8, 3.6), ((92, 54), .7, 3.2)]; SEG = []
    for (x, y), r0, ho_ in WT:
        g = g_(x, y); a = np.array([cx, 0, gz]); v = g - a; P = [a + v * .10 + (0, ho_ * 1.45, 0), a + v * .34 + (0, ho_ * .80, 0), a + v * .58 + (0, ho_ * .34, 0) + np.array([0, 0, .3]), a + v * .82 + (0, .32, 0), a + v * 1.04 + (0, -.10, 0)]; D_ = [1.5 * r0, 1.15 * r0, .85 * r0, .6 * r0, .3 * r0]
        SEG += [(p, q, d, e) for p, q, d, e in zip(P, P[1:], D_, D_[1:])]
    MX = (121 - O.cx) * px                                     # de mijngang
    KU = ((-2.45, 5.5, .42, .9), (-1.95, 4.5, .30, .7), (-2.75, 8.6, .40, 1.0), (-2.60, 6.9, .36, 1.2), (-2.55, 10.0, .42, 1.1), (-1.35, 3.95, .55, .55), (-.75, 3.9, .40, .7))
    def mk(h, y): return np.max([1 - ((h - a) / c) ** 2 - ((y - e) / d) ** 2 + .22 * np.sin(h * 17 + e) + .16 * np.sin(y * 4.6 + a) for a, e, c, d in KU], 0)   # mos in kussens op de stam
    def boom(p):
        x, y, z = p[0] - cx - .25 * np.sin(p[1] * .32), p[1], p[2] - gz; h = np.arctan2(z, x); R = 3.0 + 1.5 * np.exp(-np.maximum(y, 0) / 1.9) + .05 * np.maximum(y - 6, 0) ** 1.5
        d = np.hypot(x, z) - R
        for a, c, q, w in SEG: d = zmin(d, staaf3(p, a, c, q, w), .55)
        schors = .34 * np.abs(np.sin(h * 3.5 + .40 * np.sin(y * .7 + fs[0]) + fs[1])) - .55 * np.exp(-((h + 2.05 + .10 * np.sin(y)) / .16) ** 2 - ((y - 7.2) / .55) ** 2) + .30 * np.exp(-((np.hypot((h + 2.05) / .30, (y - 7.2) / .95) - 1) / .28) ** 2) * -1 + .10 * np.abs(np.sin(h * 11 + .5 * np.sin(y * 1.3 + fs[2]))) + .06 * np.sin(y * 1.1 + h * 3 + fs[3])
        d = d + schors - .1 - .22 * np.clip(mk(h, y) - .15, 0, .6)
        return np.maximum(d, -(np.maximum(np.hypot(np.maximum(np.abs(p[0] - MX) - .55, 0), np.maximum(p[1] - 1.9, 0)) - 1.05, p[2] - gz - 1.5))) * .62
    def mos(p, n, li):
        h_ = np.arctan2(p[2] - gz, p[0] - cx); f_ = n[1] + .18 * np.sin(p[0] * 1.6 + fs[4]) + .14 * np.sin(p[2] * 2. + p[1] * 1.2); m = (f_ > .64) & (p[1] < 3.9) | (mk(h_, p[1]) > .30); v = np.full(len(li), -1); v[m] = (gr + np.where(li > .82, 0, np.where(li > .66, 1, np.where(li > .46, 2, 3))))[m]
        binnen = (np.abs(p[0] - MX) < 1.75) & (p[1] < 3.0) & (p[2] > gz - 3.2) & (p[2] < gz + 2.2) & (np.hypot(p[0] - cx, p[2] - gz) < 4.4); v[binnen] = np.where(p[2] < gz - 2.4, ho + 4, np.where(p[2] < gz - .8, ho + 5, k_))[binnen]; return li, v
    B_ = [Ding(boom, (cx, 5, gz), 19., Mat(ho, 6, [.76, .57, .42, .28, .16], tex=mos), groep=1)]
    hm = Mat(ij, 3, [.60, .34]); bl = lambda c, h_, a, sd: Ding(lambda p: (doos3(((p[0] - c[0]) * np.cos(a) - (p[1] - c[1]) * np.sin(a), (p[0] - c[0]) * np.sin(a) + (p[1] - c[1]) * np.cos(a), p[2] - c[2]), (0, 0, 0), h_, .07) + .03 * np.sin(p[1] * 3 + p[0] * 2 + sd)) * .8, c, max(h_) * 1.3, Mat(ho, 6, [.80, .56, .42, .28, .16]))
    zf = gz - 4.3; B_ += [bl((MX - 1.75, 1.35, zf), (.24, 1.45, .26), .05, 1), bl((MX + 1.75, 1.3, zf), (.24, 1.4, .26), -.07, 2), bl((MX, 2.85, zf - .1), (2.25, .27, .32), .04, 3)]
    # de rails komen uit de gang en verdwijnen onder het mos
    RP = [g_(x, y) for x, y in boog([(120, 54), (115, 59), (107, 66), (101, 75), (100, 85)], 5)]; RA = []
    for a, c in zip(RP, RP[1:]):
        v = c - a; q = norm([v[2], 0, -v[0]]); RA += [(a + z * q * .62 + (0, .16, 0), c + z * q * .62 + (0, .16, 0)) for z in (-1, 1)]
    B_.append(Ding(lambda p: np.min([staaf3(p, a, c, .085) for a, c in RA], 0), np.mean(RP, 0), 14., hm, groep=5))
    for i in range(2, len(RP) - 1, 3):
        v = RP[i + 1] - RP[i - 1]; q = norm([v[2], 0, -v[0]]); B_.append(Ding(lambda p, a=RP[i] - q * .95, c=RP[i] + q * .95: np.maximum(staaf3(p, a, c, .17), p[1] - .10), RP[i], 1.4, Mat(ho, 6, [.95, .56, .36, .24, .1]), groep=6))
    r = reken(O, B_, verst=130); q = (r['idn'] == -2) & (r['sch'] < .5) & (yy > 50); rand_ = (yy <= 51.5 + 1.3 * np.sin(xx * .23) + 1. * np.sin(xx * .61 + 2)); b[(yy > 50) & ~rand_] = L; b[(yy > 50) & rand_] = sg; b[q] = sg; zet(b, r, B_, k_, 10)
    z = np.isin(b, (k_, ho + 4, ho + 5)) & (xx > 84) & (xx < 110) & (yy > 26) & (yy < 42); z &= ~heel(z, 9); b[z] = gr + 1                                                    # losse zwarte stipjes in een oksel van de wortels
    for p_, sd in ((FOE, 4), (ME, 8)): plaat(b, p_, (gr, gr + 1, gr + 2), (ho + 2, ho + 3, ho + 4, ho + 5), sg, sd, 8, .04, ((gr + 1, gr + 2, gr + 3), 5), (124, 145, 170, 190, 215))
    GR = [gr + q for q in range(5)]; LF = [gr, gr + 1, gr + 2, gr + 3, gr + 4]; vloer = lambda: b == L
    plukjes(b, gr)
    # gras in pollen, in groepjes; achteraan klein, vooraan groot
    for x, y, h in ((18, 55, 4), (24, 56, 4), (48, 72, 6), (55, 74, 6), (92, 87, 7), (99, 89, 8), (106, 88, 7), (84, 86, 6), (112, 60, 4), (134, 96, 8), (142, 99, 7), (206, 97, 8), (214, 100, 8), (232, 60, 5), (238, 57, 4), (186, 106, 8), (246, 104, 9), (128, 109, 8), (72, 92, 7), (52, 97, 7)):
        b[(ell(x + h * .3, y + .3, h * .9, max(1., h * .17)) < 1) & vloer()] = sg; sprietjes(b, x, y, h, (gr, gr + 1, gr + 3), 5)
    # bloemen die gloeien; ze staan in plukjes, als stappen, van de voorgrond naar de strijdplek
    bloem = lambda i_, x, y, m: klokje(i_, x, y, m, pa)
    for x, y, m in ((20, 90, 2), (27, 93, 1), (24, 97, 1), (44, 85, 1), (50, 82, 1), (45, 80, 0), (68, 79, 1), (73, 77, 1), (69, 74, 0), (30, 68, 0), (35, 66, 1), (150, 93, 1), (155, 96, 2), (161, 94, 1), (222, 94, 2), (229, 98, 1), (222, 101, 1), (176, 102, 2), (182, 100, 1), (243, 72, 1), (247, 76, 1), (8, 62, 0), (12, 64, 0)):
        b[(ell(x + 4, y + 5.2 + m, 4, 1.2) < 1) & vloer()] = sg; sx = x + 1 + (m > 0); y -= 2; b[y + 2 + m:min(y + 7 + m, H), sx % W] = gr + 1; b[min(y + 5 + m, H - 1), (sx - 1) % W] = gr; b[min(y + 4 + m, H - 1), (sx + 1) % W] = gr + 2; bloem(b, x, y, m)
    # grote bladplanten in de hoeken
    def plant(x, y, h, w, bladen=((-1.35, .80), (1.30, .82), (-.80, .98), (.78, 1.), (-.05, .92))):
        b[(ell(x + h * .25, y + .5, h * .95, h * .14) < 1) & (vloer() | np.isin(b, (sg,)))] = sg
        for u, l_ in bladen:
            o = b.copy(); l_ *= h; m = blad(b, x + u * .8, y - .5, x + np.sin(u) * l_, y - np.cos(u) * l_ * .92 - 1, w * (.8 if abs(u) > 1 else 1), LF, .10 * np.sign(u))
            r_ = (np.roll(m, 1, 0) | np.roll(m, 1, 1)) & ~m & np.isin(o, (gr, gr + 1, gr + 2)) & (yy > y - h * 1.1) & (yy < y); b[r_] = gr + 3; o[:] = b
    plant(12, 84, 23, 4.0); plant(6, 104, 17, 3.4); plant(239, 113, 21, 4.0)
    # bladerdak: grote trossen aan de bovenrand, met lianen waar bloemen aan hangen
    KD = [(-6, 2, 16, 9), (14, -2, 15, 9), (33, 0, 13, 8), (50, -4, 14, 8), (66, -3, 10, 6), (212, -4, 13, 8), (229, -1, 14, 9), (247, 2, 15, 10), (22, 5, 9, 6), (238, 7, 9, 6), (2, 9, 10, 7)]
    def dak(i_, zw):
        for x, y, l_, n, fase in ((9, 6, 32, 2, 0.), (56, 2, 22, 2, 1.4), (150, -3, 25, 2, 2.6), (224, 3, 24, 2, 4.), (239, 10, 28, 3, 5.2)):
            P = [(x + 3.2 * np.sin(zw + fase - u * 1.6) * u * u + 1.2 * np.sin(u * 5 + fase), y + l_ * u) for u in np.linspace(0, 1, 7)]; buis2(i_, P, [1.3, 1.2, 1.1, 1., .9, .8, .7], [gr + 2, gr + 3, gr + 3, gr + 4, gr + 4], (.62, .10, -.45, -.9))
            for k in range(1, n + 2):
                X, Y = boog(P, 14)[int(k / (n + 1) * 14 * 5.9)]; z = 1 if k % 2 else -1; blad(i_, X, Y - 2, X + z * 5.5, Y + 2.5, 1.7, LF, .15 * z)
            X, Y = P[-1]; bloem(i_, int(round(X)) - 2, int(round(Y)) - 1, 2)
        trossen(i_, KD, [gr + 1, gr + 2, gr + 3, gr + 4, gr + 4], (.62, .10, -.45, -.9), (.08, 7), 1); return i_
    # licht dat schuin door de nevel valt, zonder dat je de zon of maan ziet: banen van ongelijke breedte met golvende randen, die onderweg splitsen en oplossen
    # de tinten komen uit het verloop met steeds minder licht erbij en grijpen met tongen in elkaar; ze vallen in alle standen van linksboven, net als het licht op de wortels
    NB = 4; V = [s.verloop(t) for t in range(3)]; wit = ((246, 255, 222), (255, 240, 180), (150, 184, 226)); mix = [[tuple(V[t][int((i + .5) / NB * 46)] * (1 - q) + np.array(wit[t]) * q) for i, q in enumerate(np.linspace(.46, (.14, .34, .14)[t], NB))] for t in range(3)]; lb = s.k(*mix); leeg = b.copy()
    def nevel(i_, bronnen):
        for (x0, y0), BU_ in bronnen:
            h = np.degrees(np.arctan2(xx + .5 - x0, yy - y0))
            for i, (a, w, tot) in enumerate(BU_):
                g = yy / tot; u = (h - a - .35 * w * np.sin(yy * .13 + i * 2.1) - .12 * np.sin(yy * .37 + i)) / w; br = np.clip(1.02 - .75 * g ** 1.8, 0, 1) * (1 + .12 * np.sin(yy * .24 + i * 1.7)); q = np.abs(u) < br
                q &= ~(np.abs(u - .28 * np.sin(i * 2.4 + 1) - .12 * np.sin(yy * .3)) < np.clip((g - .36) * .55, 0, .30)) & (yy < tot + 3 * np.sin(h * 2.3 + i))
                z = np.clip((yy + 6 * np.sin(h * 1.9 + i * 1.3) + 3 * np.sin(h * 4.3 + i) + 5 * np.abs(u)) / 46 * NB, 0, NB - 1).astype(int); q &= yy < 48; q = sum(np.roll(q.astype(int), (dy, dx), (0, 1)) for dy in (-1, 0, 1) for dx in (-1, 0, 1)) >= 5; q &= yy < 48; m = heel(q & (leeg == L), 14); i_[m] = (lb + z)[m]; m = heel(q & (leeg == ve + 1) & (yy < 44), 5); i_[m] = ve
        return i_
    links_ = (((-22, -90), ((21.5, 1.6, 38), (27.5, 3.0, 45), (35, 1.8, 36), (41, 2.6, 40))), ((98, -90), ((20, 1.5, 36), (26, 3.2, 46), (33.5, 1.7, 37), (39.5, 2.9, 44), (46, 1.4, 34))))
    nv = nevel(leeg.copy(), links_); F = [dak(nv.copy(), 2 * np.pi * p / 6) for p in range(6)]; s.img = F[0]
    for v_ in ((0, 0, 24, 48), (48, 0, 24, 40), (136, 0, 24, 32), (208, 0, 48, 48)): s.film(v_, F, 16)
    s.deeltjes = (2, -3, 2, 6, [(240, 176, 250), (255, 190, 236), (236, 170, 255)])                     # paarse lichtjes die langzaam opstijgen, zoals in zijn intro
    s.paletten = PALET.get(s.naam); return s


# ================================================================ Yakuray: de poort in de diepte (intro r3: een poort licht op, blauwe vlammen gaan aan, alles wordt de diepte in getrokken)
def yakuray():
    G = lambda *q: [(y, c, c, c) for y, c in q]
    s = start('yakuray', G((0, (30, 74, 128)), (18, (18, 50, 100)), (47, (16, 40, 90)), (50, (33, 66, 107)), (74, (25, 49, 90)), (111, (16, 33, 66))), [(10, 18, 44)] * 3)
    K = lambda c: s.k(c, c, c); b = s.img; O = Oog(6., 14., 250.)
    gd_ = K([(178, 214, 224)]); st = K([(178, 214, 224), (122, 166, 192), (84, 124, 160), (56, 88, 130), (36, 60, 102), (22, 38, 74)])
    zs = K([(250, 236, 196), (222, 196, 152), (178, 148, 122), (130, 104, 104), (86, 68, 88), (28, 47, 88)])       # de poort is van warm zandkleurig steen, zodat de grijsblauwe Yakuray ervan loskomt
    ro = K([(92, 132, 172), (62, 96, 142), (42, 68, 114), (28, 47, 88), (18, 31, 66), (10, 19, 46)])
    k_ = K([(6, 10, 30)]); sg = K([(12, 24, 54)])
    tl = K([(206, 255, 244), (120, 232, 222)])                                   # weerschijn van de poort op steen
    vt = K([(56, 176, 184), (84, 206, 204), (132, 232, 220), (84, 206, 204), (56, 176, 184), (38, 146, 166)]); s.kring(vt, 6, 14)
    hart = K([(222, 255, 246), (180, 248, 236)]); dp = K([(26, 104, 134), (18, 70, 106)])
    fl = K([(36, 116, 214), (78, 206, 246), (232, 255, 255)])
    wi = K([(88, 172, 150), (48, 124, 126), (18, 70, 106), (28, 47, 88)])
    # links gaat de diepte verder: een natuurlijke rotsboog, daarachter open water met licht dat van heel hoog komt
    ver = K([(30, 78, 130), (22, 60, 110), (15, 44, 90)]); RO = [ro + q for q in range(6)]
    str_ = K([(44, 98, 156), (34, 82, 138), (22, 60, 110)])
    for x0, x1, w0, w1, tot in ((74, 46, 5, 13, 42), (92, 78, 3, 8, 34), (100, 99, 3.4, 9, 45)):
        u = np.clip((yy + 6) / (tot + 6), 0, 1); q = (np.abs(dx_(0) - (x0 + (x1 - x0) * u) - 1.2 * np.sin(yy * .16 + x0)) < w0 + (w1 - w0) * u) & (yy < tot + 2.5 * np.sin(xx * .5)); b[q] = (str_ + np.clip((yy + 1.5 * np.sin(xx * .4)) / tot * 3, 0, 2).astype(int))[q]
    for pts, sd in (([(52, 51), (56, 41), (63, 36), (69, 38), (76, 31), (84, 34), (90, 41), (98, 43), (104, 51)], 3),): M_, t = massa(boog(pts, 5), sd, dik=7, bol=1.5, barst=0, breuk=.5, kop=False); tapijt(s, M_, t, [ver, ver, ver + 1, ver + 1, ver + 2, ver + 2])
    b[(yy > 49)] = L
    def blok(c, h, rl, gy, sd, mat, groep=None, hap=(), rel=None, bult=.12):
        """een gehouwen blok: scherpe ribben, een afgebroken hoek, putjes en eventueel een uitgehakte figuur. rl = kantel, gy = draai, hap = hoeken (u, v, straal) die eraf zijn"""
        fs = np.random.default_rng(sd + 90).uniform(0, 6.28, 5)
        def f(p):
            x, y_, z = p[0] - c[0], p[1] - c[1], p[2] - c[2]; x, z = x * np.cos(gy) - z * np.sin(gy), x * np.sin(gy) + z * np.cos(gy); u, v = x * np.cos(rl) - y_ * np.sin(rl), x * np.sin(rl) + y_ * np.cos(rl)
            d = doos3((u, v + .045 * np.sin(u * 1.3 + fs[0]) + .02 * np.sin(u * 4 + fs[1]), z), (0, 0, 0), h, .06) + .035 * np.sin(u * 2.3 + fs[2]) * np.sin(v * 2.9 + fs[3])
            d = d - bult * np.clip(1 - (u / h[0]) ** 2, 0, 1) * np.clip(1 - (v / h[1]) ** 2, 0, 1) * (z < 0)
            for a_, b_, r_ in hap: d = np.maximum(d, r_ - np.hypot(u - a_ * h[0], (v - b_ * h[1]) * 1.15) - .16 * np.sin(np.arctan2(v - b_ * h[1], u - a_ * h[0]) * 5 + fs[4]))
            if rel: d = d + .34 * (z < 0) * rel(u / h[0], v / h[1])
            return d * .72
        return Ding(f, c, np.linalg.norm(h) + .3, mat, groep=groep)
    # links staat een tweede poort, al lang ingestort: ongelijke blokken op elkaar, een gebroken dorpel en brokstukken aan de voet
    mr_ = Mat(ro, 6, [.84, .64, .46, .30, .17]); zz = 40.; q_ = zz / O.f; wx = lambda sx: (sx - O.cx) * q_; BG = []; GY = .42
    for sx, rij in ((46, ((2.1, 1.5), (1.6, 1.0), (1.85, 1.75), (1.5, .95), (1.7, 1.3), (1.55, 1.2))), (100, ((2.0, 1.2), (1.55, 1.7), (1.75, .9), (1.45, 1.4)))):
        y_ = 0.
        for n_, (w_, h_) in enumerate(rij):
            dx = (.22, -.16, .10, .20, -.12, .05)[n_] * (1 if sx < 60 else -1); BG.append(blok((wx(sx) + dx, y_ + h_ / 2, zz + (.0 if n_ % 2 else -.15)), (w_, h_ / 2 + .02, 1.5), (.02, -.03, .015, -.02, .03, 0)[n_], GY + (.10, -.08, .05, -.12, .08, .0)[n_], n_ + sx, mr_, sx + n_, (((1, 1, .55),) if n_ in (1, 3) else ((-1, 1, .5),) if n_ == 2 else ()))); y_ += h_
        if sx < 60: top_ = y_
    BG.append(blok((wx(46) + 2.0, top_ + .62, zz), (4.3, .62, 1.6), .035, GY, 7, mr_, 200, ((1, -1, 1.05), (1, .7, .75))))                 # de dorpel steekt nog een stuk uit en is daar afgebroken
    BG.append(blok((wx(80), 1.05, zz - 2.2), (2.7, .62, 1.3), -.48, GY + .25, 9, mr_, 201, ((-1, .9, .8),)))                           # het andere stuk ligt schuin tegen de rechterpijler
    BG.append(blok((wx(62), .45, zz - 3.4), (.95, .5, .8), .12, .9, 10, mr_, 202, ((1, 1, .4),))); BG.append(blok((wx(101) - .1, 5.55, zz), (.95, .34, .9), -.16, .8, 11, mr_, 203))
    r0 = reken(O, BG, verst=120); q = (r0['idn'] == -2) & (r0['sch'] < .5) & (yy > 51); b[q] = sg; zet(b, r0, BG, k_, 5)
    # de rotswand vlakbij, links: een overhangende kop op een brede voet
    M_, t = massa(boog([(-22, -4), (24, -4), (21, 8), (13, 17), (10, 30), (13, 42), (20, 52), (30, 61), (31, 68), (-24, 70), (-20, 30)], 4), 31, dik=11, bol=2.5, barst=2, kop=False); tapijt(s, M_, t, RO); q = np.roll(M_, 2, 0) & ~M_ & (yy > 60); b[q] = sg
    # de poort
    gz = 41.; px = gz / O.f; gx = (176 - O.cx) * px
    B, Hh = 7.1, 7.0                                                            # halve breedte van de opening onderaan, hoogte
    half = lambda y: B - .19 * y                                                # schuine Inca-stijlen
    D = []; r = np.random.default_rng(5)
    def licht(p, n, li):
        q = np.array([gx, 3.2, gz + .4])[:, None] - p; q = q / np.sqrt((q ** 2).sum(0)); g = (q * n).sum(0); vast = np.where((g > .72) & (np.abs(p[0] - gx) < half(p[1]) + .55 + .25 * np.sin(p[1] * 3)), tl + 1, -1); return li + .07 * np.sin(p[0] * 1.7 + p[1] * .9) * np.sin(p[1] * 2.1 + 1) - .035 * (p[0] - gx) / 8, vast
    ms = Mat(zs, 6, [.86, .69, .56, .40, .22], tex=licht); r = np.random.default_rng(5)
    trap_ = lambda u, v: np.clip(1 - np.abs(np.maximum(np.abs(u) * 1.0 + .0, np.abs(v)) - .60) / .20, 0, 1)                             # verdiepte lijst in het blok
    chak = lambda u, v: np.clip((.62 - np.maximum(np.minimum(np.abs(u) + .30, 9) * (np.abs(v) < .34) + (np.abs(u) + .62) * (np.abs(v) >= .34), np.abs(v))) / .10, 0, 1)   # getrapt kruis
    for zij in (-1, 1):
        y = 0.; RIJ = ((1.75, 2.1, 1.5, trap_), (.8, 1.55, 1.3, None), (2.0, 1.85, 1.45, chak), (.75, 1.6, 1.3, None), (1.35, 1.75, 1.4, trap_)) if zij < 0 else ((1.15, 2.1, 1.5, None), (1.9, 1.8, 1.45, chak), (.85, 1.5, 1.25, None), (1.6, 1.9, 1.45, trap_), (1.15, 1.6, 1.35, None))
        for n, (hh, br, dp_, rel) in enumerate(RIJ):
            m = y + hh / 2; br = br / 2 * 1.5; D.append(blok((gx + zij * (half(m) + br - .15 + r.uniform(-.08, .16)), m, gz - .1), (br, hh / 2 + .015, dp_), .10 * zij + (-.03, .04, -.02, .05, 0)[n], (.20, -.10, .14, -.16, .08)[n], 10 + n + 20 * (zij + 1), ms, 10 + n + 20 * (zij + 1), (((zij, 1, .42),) if n in (1, 4) else ((zij, -1, .34),) if n == 3 else ()), rel, .26)); y += hh
        D.append(Ding(lambda p, zij=zij: (doos3((p[0] - gx - zij * (half(p[1]) - .25), p[1] - 3.0, p[2] - gz - 1.2), (0, 0, 0), (.62, 3.2, .7), .06)) * .8, (gx + zij * 6.3, 3.6, gz + 1.2), 4.3, ms, groep=60 + zij))
    ltop = half(6.1) + 2.9
    for u0, u1, sd, hp_ in ((-1., -.36, 1, ((-1, 1, .55),)), (-.345, .40, 2, ()), (.415, 1., 3, ((1, -1, .5),))):                      # de dorpel ligt uit drie stukken
        D.append(blok((gx + (u0 + u1) / 2 * ltop, 6.76 + .05 * (sd == 2), gz - .25 - .12 * (sd == 2)), ((u1 - u0) / 2 * ltop, .74, 1.55), .012 * (sd - 2), 0., 30 + sd, ms, 76 + sd, hp_, (lambda u, v: np.clip(1 - np.abs(np.abs(v) - .62) / .16, 0, 1)) if sd == 2 else None))
    D.append(blok((gx - .1, 7.95, gz), (ltop * .50, .50, 1.3), .0, 0., 41, ms, 81, ((1, 1, .6), (-1, 1, .45))))
    for zij, m in ((-1, .50), (1, .47)): D.append(blok((gx + zij * ltop * .84, 7.75, gz), (.8, .40 + .06 * zij, 1.), .06 * zij, .3 * zij, 44 + zij, ms, 90 + zij))
    # drempel voor de poort: twee lange stenen
    for x0, x1, sd in ((-1., .12, 1), (.14, 1., 2)): D.append(blok((gx + (x0 + x1) / 2 * (B + 2.9), .16, gz - 1.9), ((x1 - x0) / 2 * (B + 2.9), .27, 1.6), 0., .0, 50 + sd, ms, 95 + sd))
    r_ = reken(O, D, verst=120)
    # de draaikolk van licht in de opening
    U = (xx + .5 - 176); V = (yy + .5 - 30) * 1.12; rr = np.hypot(U, V); ho = np.arctan2(V, U); fase = (ho * 2 / (2 * np.pi) + np.log(np.maximum(rr, 2)) * 1.35 + .05 * np.sin(ho * 3 + rr * .1)) * 6 % 6
    wy = (O.yh + O.f * (O.eh - 0) / gz); hoog = (yy + .5 - wy) * -px; op = (np.abs((xx + .5 - 176) * px) < half(np.clip(hoog, 0, 9)) + .4) & (hoog > 0) & (hoog < 6.5)
    al = vt + fase.astype(int); al = np.where(rr < 5.5, hart, np.where(rr < 9 + 1.2 * np.sin(ho * 2 + 1), hart + 1, al)); rand_ = np.minimum((half(np.clip(hoog, 0, 9)) - np.abs((xx + .5 - 176) * px)) / px, 99); al = np.where(rand_ < 3 + 1.0 * np.sin(yy * .35), dp + 1, np.where(rand_ < 6 + 1.6 * np.sin(yy * .3 + 1), dp, al))
    b[op & (r_['idn'] < 0)] = al[op & (r_['idn'] < 0)]
    zet(b, r_, D, k_, 4)
    # vloer: een oude weg van grote, half verzonken platen loopt door de boog naar voren
    g1 = g2 = L; PL = []; rp = np.random.default_rng(12)
    for x, y, w, d_, a in ((68, 57, 7, 5, .1), (84, 58, 6, 5, -.2), (74, 62, 8, 5, .2), (92, 64, 7, 5, .0), (80, 68, 9, 5, -.15), (100, 74, 9, 5, .2), (70, 76, 9, 5, .1), (87, 80, 10, 5, -.1), (108, 86, 10, 5, .15), (120, 97, 11, 5, -.2), (96, 93, 9, 5, .3), (44, 88, 7, 4, .2), (150, 92, 9, 4, .1), (176, 98, 11, 5, -.1), (206, 95, 8, 4, .2), (196, 107, 9, 4, .1), (136, 108, 9, 4, .1)):
        g = O.grond(x, y); q = g[2] / O.f; w_ = w * q; dp_ = d_ * q * 1.9; ph = rp.uniform(0, 6, 3); hh = .16 * rp.uniform(.8, 1.3)
        def f(p, g=g, w_=w_, dp_=dp_, a=a, ph=ph, hh=hh):
            u, v = p[0] - g[0], p[2] - g[2]; u, v = u * np.cos(a) - v * np.sin(a), u * np.sin(a) + v * np.cos(a); u = u * (1 + .10 * np.sin(v / dp_ * 2 + ph[0])); v = v * (1 + .10 * np.sin(u / w_ * 2.4 + ph[1]))
            return doos3((u, p[1] - .02 * np.sin(u * 3 + ph[2]), v), (0, 0, 0), (w_, hh, dp_), .12) * .8
        PL.append(Ding(f, g, max(w_, dp_) * 1.6, Mat(ro, 6, [.99, .66, .50, .34, .18])))
    r1 = reken(O, PL); q = (r1['idn'] == -2) & (r1['sch'] < .5) & (yy > 52) & (b == L); b[q] = sg; vr = b.copy(); mk = zet(b, r1, PL, sg, 5); idp = np.where(r1['idn'] >= 0, r1['idn'], -1); top_ = (idp >= 0) & (r1['n'][1] > .8); ra = top_ & ((np.roll(idp, 1, 0) != idp) | (np.roll(idp, 1, 1) != idp)); b[top_] = ro + 1; b[ra] = ro; q = (vr != L) & (vr != sg); b[q] = vr[q]
    # strijdplekken
    for p_, sd in ((FOE, 4), (ME, 8)):
        m, al = plaat(b, p_, (st + 1, st + 2, st + 3), (st + 2, st + 3, st + 4, st + 5), sg, sd, 8, .04, None, (124, 145, 170, 190, 215))
    fo = (b == st + 2) & (schijf(FOE) < 1) & (yy < 73); u_ = (xx - 176) / 54.; g_ = (yy - 53) / 17. + u_ * u_ * 1.05 + .05 * np.sin(xx * .28) + .04 * np.sin(xx * .61 + 1); b[fo & (g_ < 1)] = st + 1; b[fo & (g_ < .62)] = gd_
    # vlammen tussen de stenen; elk vuur heeft een kleurtje op de keien eromheen
    KE = [(103, 63, 6, 6), (113, 65, 5, 4.6), (108, 67, 4, 3.4), (10, 84, 8, 8), (23, 87, 6, 5.5), (16, 91, 5, 4), (240, 84, 7, 7), (229, 88, 5, 4.4)]
    r2 = reken(O, KD := keien(O, KE, Mat(ro, 6, [.80, .60, .42, .28, .16]), 3)); q = (r2['idn'] == -2) & (r2['sch'] < .5) & (yy > 52) & np.isin(b, (L, ro + 1, ro + 2)); b[q] = sg
    VL = [(108.5, 61, 5.6, 23, 0.), (16.5, 82, 7.8, 32, 1.7), (235, 81, 6.4, 26, 3.1)]
    # waterplanten aan de voet van de boog en de wand: brede linten met een lichte en een donkere kant
    for x, y, h, sd in ((38, 73, 20, 1), (44, 74, 14, 2), (32, 71, 13, 3), (90, 66, 15, 4), (95, 67, 10, 5), (249, 80, 22, 6), (243, 79, 14, 7)):
        rn = np.random.default_rng(sd); f_ = rn.uniform(0, 6); P = [(x + (1.2 + 2.2 * u) * np.sin(u * 5 + f_), y - h * u) for u in np.linspace(0, 1, 7)]; buis2(b, P, [1.3, 1.7, 1.9, 1.7, 1.5, 1.1, .5], wi, (.75, .30, -.25))
    for x, y, l_, sd in ((131, 9, 15, 3), (136, 9, 9, 4), (219, 10, 17, 6), (225, 10, 10, 8)):                                                       # slierten wier over de dorpel
        P = [(x + 1.3 * np.sin(u * 4 + sd), y - 3 + l_ * u) for u in np.linspace(0, 1, 6)]; buis2(b, P, [1.6, 1.8, 1.7, 1.5, 1.1, .5], wi, (.75, .30, -.25))
    # scheuren in de strijdplekken: een paar lange, met licht op de onderlip
    for p_, L_ in ((FOE, (((-.66, .20), (-.50, .36), (-.34, .30), (-.20, .52)), ((.30, -.62), (.42, -.44), (.58, -.42), (.68, -.18)), ((.42, -.44), (.36, -.28)))), (ME, (((-.55, -.60), (-.42, -.46), (-.30, -.50), (-.18, -.34)), ((.44, -.66), (.36, -.50), (.22, -.48))))):
        for pt in L_: l_ = lijn([(p_[0] + u_ * p_[2], p_[1] + w_ * p_[3]) for u_, w_ in pt]) & (schijf(p_) < .86); b[np.roll(l_, 1, 0)] = st + 1; b[l_] = st + 4
    kaal = b.copy()
    def beeld(p):
        i_ = kaal.copy()
        for z in range(-1, 4):                                                   # bellen stijgen op door de boog: in zes beelden precies een plaats verder
            y = 46 - (z + p) * 11
            if 17 < y < 47: bel(i_, 77 + 2.2 * np.sin(y * .23), y, 0 if y > 39 else 1 if y > 26 else 2, (fl + 2, str_, ver + 1))
        for x, y, w, h, fs in VL: vuur(i_, x, y, w, h, p, fs, (fl, fl + 1, fl + 2))
        zet(i_, r2, KD, k_, 4); return i_
    F = [beeld(i / 6) for i in range(6)]; s.img = F[0]
    for v_, fs in (((72, 16, 16, 32), 1), ((96, 32, 24, 40), 0), ((0, 40, 32, 56), 3), ((224, 48, 24, 48), 5)): s.film(v_, F, 8, None, 0, fs)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ Mamallpa: de akkers in het dal onder de sneeuwbergen (intro r2: terrassen in bloei, sneeuwtoppen, de Melkweg)
def terrein(O, h_, z0=16., z1=140., sol=SOL):
    """berekent een landschap uit een hoogtefunctie h_(x, z): per pixel het punt, de normaal, het licht en de slagschaduw"""
    sx = np.tile((X_ + 8) % W - 8 + .5, H); sy = np.repeat(np.arange(H) + .5, W); a, e = (sx - O.cx) / O.f, -(sy - O.yh) / O.f; zs = z0 * (z1 / z0) ** np.linspace(0, 1, 620); hit = np.full(W * H, -1)
    for i, z in enumerate(zs): q = (hit < 0) & (O.eh + e * z <= h_(a * z, np.full(W * H, z))); hit[q] = i
    m = hit > 0; lo, hi = zs[np.maximum(hit - 1, 0)], zs[np.maximum(hit, 0)]
    for _ in range(12): md = (lo + hi) / 2; q = O.eh + e * md <= h_(a * md, md); hi = np.where(q, md, hi); lo = np.where(q, lo, md)
    x, z = a * hi, hi; y = h_(x, z); d = .05; gx, gz = (h_(x + d, z) - h_(x - d, z)) / (2 * d), (h_(x, z + d) - h_(x, z - d)) / (2 * d); n = np.stack([-gx, np.ones_like(gx), -gz]); n /= np.sqrt((n ** 2).sum(0)); dif = np.clip((n * sol[:, None]).sum(0), 0, 1); sch = np.ones(W * H)
    y0 = np.maximum(O.eh + e * hi, y) + .04
    for s_ in np.linspace(.12, 7, 50): sch = np.minimum(sch, np.clip(((y0 + sol[1] * s_) - h_(x + sol[0] * s_, z + sol[2] * s_)) * 6 / s_ + .6, 0, 1))
    li = .30 + .14 * n[1] + .10 * np.clip(-n[2], 0, 1) + .56 * dif * sch; R = lambda v: v.reshape(H, W)
    return dict(m=R(m), x=R(x), y=R(y0), z=R(z), n=n.reshape(3, H, W), li=R(li), sch=R(sch))


def pieken(b, lijst, O, kl, kr, seed=3):
    """sneeuwbergen met ribben en geulen; lijst = (x van de top, lijn van de top, diepte, breedte, sneeuw tot zoveel onder de top). kl = vier tinten rots, kr = twee tinten sneeuw"""
    D = []
    for i, (x, y, z, br, sn) in enumerate(lijst):
        x0, top_ = (x - O.cx) * z / O.f, O.eh + (O.yh - y) * z / O.f; fs = np.random.default_rng(seed + i).uniform(0, 6.28, 8)
        def rib(h, v, fs=fs): return .60 * np.sin(h * 4 + fs[0] + .5 * np.sin(v * .5)) + .42 * np.sin(h * 9 + fs[1] + .5 * np.sin(v * .8 + 1)) + .20 * np.sin(h * 17 + fs[2] + v * .3)
        def f(p, x0=x0, top_=top_, z=z, br=br, rib=rib, fs=fs):
            X, v, Z = p[0] - x0 - .5 * np.sin(p[1] * .5 + fs[3]), np.maximum(top_ - p[1], 0), p[2] - z; rr = np.hypot(X, Z); h = np.arctan2(Z, X); R = .15 + v * br * (.80 + .10 * np.sin(h * 2 + fs[4])) + .03 * v ** 2 + rib(h, v) * (.05 + .20 * np.minimum(v, 6)); return np.maximum((rr - R) * .42, p[1] - top_)
        def tex(p, n, li, x0=x0, top_=top_, z=z, sn=sn, fs=fs):
            v = top_ - p[1]; h = np.arctan2(p[2] - z, p[0] - x0); m = v < sn + .55 * np.sin(h * 9 + fs[1] + .5 * np.sin(v * .8 + 1)) * sn * .7 + .25 * np.sin(h * 23 + fs[5]) * sn; return li, np.where(m, np.where(li > .66, kr, np.where(li > .46, kr + 1, np.where(li > .32, kl, kl + 1))), -1)
        D.append(Ding(f, (x0, top_ - 6, z), 60., Mat(kl, 4, [.66, .46, .30], tex=tex), rand=False))
    r = reken(O, D, verst=260, grond=False, sol=norm([-.78, .48, -.34])); oud = b.copy(); zet(b, r, D, 0, 6, rand=False); return b != oud


def mamallpa():
    s = start('mamallpa', [(0, (58, 132, 214), (74, 52, 134), (8, 10, 44)), (20, (126, 192, 236), (216, 104, 132), (26, 34, 92)), (36, (214, 236, 236), (255, 196, 138), (70, 82, 144)), (48, (232, 242, 226), (255, 214, 156), (84, 98, 154)),
                           (49, (150, 200, 100), (206, 154, 88), (48, 88, 100)), (76, (122, 182, 86), (178, 122, 80), (38, 72, 90)), (111, (84, 142, 74), (124, 82, 72), (24, 50, 72))], [(74, 128, 72), (112, 72, 68), (20, 44, 66)])
    b = s.img; O = Oog(8., 13., 250.)
    gr = kls(s, [(206, 232, 122), (150, 204, 94), (98, 164, 82), (62, 122, 78), (38, 82, 70)], [(255, 220, 122), (222, 172, 90), (166, 124, 78), (114, 86, 74), (70, 52, 64)], [(108, 162, 134), (72, 122, 116), (48, 88, 100), (32, 62, 82), (20, 40, 62)])
    gd = kls(s, [(255, 236, 142), (240, 196, 86), (198, 142, 66), (114, 100, 114)], [(255, 226, 122), (250, 178, 82), (206, 118, 68), (124, 76, 98)], [(204, 186, 140), (160, 136, 122), (110, 90, 112), (54, 56, 104)])
    rz = kls(s, [(255, 214, 232), (246, 142, 184), (208, 84, 142), (74, 62, 86)], [(255, 200, 196), (250, 130, 152), (208, 78, 124), (78, 46, 78)], [(208, 176, 226), (150, 116, 196), (104, 74, 158), (32, 32, 74)])
    st = kls(s, [(238, 226, 206), (202, 186, 170), (158, 142, 140), (114, 100, 114), (74, 62, 86)], [(255, 214, 164), (230, 160, 130), (180, 114, 112), (124, 76, 98), (78, 46, 78)], [(150, 158, 194), (112, 118, 164), (80, 84, 134), (54, 56, 104), (32, 32, 74)])
    wa = s.k([(250, 255, 255), (184, 230, 246), (108, 184, 226), (184, 230, 246)], [(255, 250, 232), (255, 214, 190), (222, 148, 166), (255, 214, 190)], [(214, 232, 255), (138, 170, 232), (74, 100, 178), (138, 170, 232)]); s.kring(wa, 4, 12)
    wb = s.k([(92, 180, 220), (60, 138, 192)], [(214, 140, 160), (168, 96, 140)], [(66, 98, 172), (42, 66, 136)]); wg = wa
    k_ = s.k([(40, 44, 60)], [(52, 26, 54)], [(12, 14, 42)]); sg = s.k([(62, 122, 78)], [(114, 86, 74)], [(32, 62, 82)])
    mr = kls(s, [(166, 182, 214), (134, 148, 186), (104, 118, 162), (104, 118, 162)], [(238, 158, 140), (198, 116, 128), (154, 84, 118), (154, 84, 118)], [(98, 110, 164), (74, 84, 140), (54, 62, 116), (54, 62, 116)])
    sw = kls(s, [(255, 255, 255), (218, 232, 248)], [(255, 240, 206), (250, 194, 162)], [(206, 216, 248), (150, 164, 216)])
    mw = s.k([(255, 255, 255)] * 3, [(255, 240, 206)] * 3, [(34, 38, 98), (72, 68, 144), (140, 128, 200)])     # alleen 's nachts in beeld: de Melkweg
    pieken(b, [(62, 9, 170, 1.05, 7), (125, 2, 150, 1.5, 9), (196, 12, 185, 1.1, 5)], Oog(6., 44., 250.), mr, sw)
    # het amfitheater: een kom van terrassen rond het dal, met trappen van ongelijke hoogte en ronde bochten; open naar voren
    TR = np.array([0, .75, 1.35, 2.7, 3.35, 4.9, 5.6, 7.6, 8.5, 10.5, 12.]); zst = lambda v, a, e: (lambda q: q * q * (3 - 2 * q))(np.clip((v - a) / (e - a), 0, 1))
    def basis(x, z):
        """het gladde landschap: links en achter hoog, rechts lager, met uitstulpingen en inhammen"""
        u, w = np.where(x < 0, x / .84, x / 1.10), (z - 34) / 1.75; h = np.arctan2(u, np.maximum(w, -30)); R = np.hypot(u, np.maximum(w, 0) + .35 * np.minimum(w, 0)); R = R + 1.35 * np.sin(h * 5.2 + 1.1) + .6 * np.sin(h * 11 + z * .10)
        steil = np.where(x < 0, .62, .46) * (1 - .62 * zst(-np.abs(h), -.95, -.1)); return np.clip((R - 9.2) * steil * (.45 + .55 * zst(z, 20, 34)), -.2, np.where(x < 0, 6.5, 5.1) - 2.6 * zst(-np.abs(h), -.75, -.1)) + .22 * np.sin(x * .35 + z * .2)
    beek = lambda z: -.6 + 1.5 * np.sin((z - 40) * .17) * zst(z, 34, 46) - 3.0 * zst(36 - z, 0, 14) + 2.6 * zst(z, 58, 74); BW = lambda z: .95 + .28 * np.sin(z * .55 + 1) + .35 * zst(-z, -34, -20)
    LX = lambda z: -11.6 - .30 * (z - 40) + .5 * np.sin(z * .5); RX = lambda z: 13.2 + .10 * (z - 50) + 1.5 * np.sin(z * .23 + 1)                    # twee trapjes
    def delen(x, z):
        q = basis(x, z); k = np.clip(np.searchsorted(TR, q, side='right') - 1, 0, len(TR) - 2); f = (q - TR[k]); d = .1; g = np.hypot(basis(x + d, z) - basis(x - d, z), basis(x, z + d) - basis(x, z - d)) / (2 * d); g = np.maximum(g, .04)
        return q, k, f / g, (TR[k + 1] - TR[k]) / g, np.abs(x - beek(z)) - BW(z)
    def hoogte(x, z):
        q, k, u, br, w = delen(x, z); vor = TR[np.maximum(k - 1, 0)]; m = np.where(k > 0, vor + (TR[k] - vor) * np.clip(u / .20, 0, 1), 0)
        n_ = np.maximum(np.round(br / 1.9), 1); rij = np.abs(np.sin(np.clip((u - .45) / np.maximum(br - .55, .1), 0, 1) * np.pi * n_)); struik = np.abs(np.sin(x * 1.25 + z * .75 + k * 1.7 + .5 * np.sin(z * .9)))
        gew = np.where((k > 0) & (w > .5) & (u > .45), .85, 0) * np.sqrt(rij) * (.30 + .70 * np.sqrt(struik)); tr = (np.abs(x - LX(z)) < .75) | (np.abs(x - RX(z)) < .62); y = np.where(tr & (k > 0), np.floor(np.maximum(q, 0) / .27) * .27, m + gew)
        return np.where(w < 0, m - .55, y + .16 * np.clip(1 - np.abs(w - .3) / .35, 0, 1))
    ZO = norm([-.46, .70, -.42]); T = terrein(O, hoogte, sol=ZO, z0=17., z1=84.); q_, k, u, br, w = delen(T['x'], T['z']); land = T['m']; nat = land & (w < 0) & (T['y'] < TR[np.maximum(k - 1, 0)] + .9 * 0 - .30 + np.where(u > .2, TR[k] - TR[np.maximum(k - 1, 0)], 0) * (k > 0)); li = T['li']; tr = land & ((np.abs(T['x'] - LX(T['z'])) < .75) | (np.abs(T['x'] - RX(T['z'])) < .62)) & (k > 0) & (w > 0)
    val = land & (w < 0) & (k > 0) & (u < .24); nat = land & (w < 0) & ~val; muur = land & (k > 0) & (u < .24) & (w >= 0) & ~tr; weide = land & (k == 0) & (w >= 0); veld = land & (k > 0) & ~muur & ~tr & (w >= 0)
    # gewassen: bladerbollen in rijen; waar het veld bloeit is alleen de kruin roze of goud
    KL = [None, rz, None, gd, None, rz, None, gd, rz, None, None]; rel = np.clip((T['y'] - TR[k]) / .85, 0, 1); bol = np.clip((T['n'] * norm([-.62, .50, -.60])[:, None, None]).sum(0), 0, 1); lg = .42 * li + .40 * bol + .36 * rel - .17 * zst(T['x'], 0, 9) + .03 * (T['x'] < 0) - .16 * zst(T['z'], 62, 74) * (T['x'] < 0); tint(b, veld, lg, [gr, gr + 1, gr + 2, gr + 3, gr + 4], (1.02, .76, .54, .34), 5)
    for i, c in enumerate(KL):
        if c is not None: tint(b, veld & (k == i) & ((i < 5) & (T['z'] > 36) | (T['x'] < 0)) & (rel > .46 + .12 * np.sin(T['x'] * 4.1 + T['z'] * 2)) & (u > .5) & (T['z'] > 27), lg + .13 * (T['x'] < 0), [c, c + 1, c + 2, c + 3], (1.0, .80, .60), 4)
    b[weide] = np.where(yy > 49, L, gr + 1)[weide]
    een = np.ones(muur.sum()); px_ = (T['z'] / O.f)[muur]; on = TR[np.maximum(k - 1, 0)][muur]; vp = np.clip(T['y'][muur] - on, 0, 3) / px_; hp = (TR[k][muur] - on) / px_; dif_ = np.clip((T['n'] * ZO[:, None, None]).sum(0), 0, 1)[muur]; LM = np.zeros((H, W))
    LM[muur] = .50 + .36 * dif_ * T['sch'][muur] - .10 * T['n'][0][muur] + 1.0 * metsel(xx[muur] * 1. - 124 + 5 * k[muur], vp + .4, een, een, 7, 3.2, 6.6, .70, .10, .10) + np.where(vp > hp - 1.4, .12, 0) - np.where(vp < 1.1, .20, 0); tint(b, muur, LM, [st + j for j in range(5)], (.88, .68, .47, .28), 4)
    trd = np.maximum(q_, 0) / .27 % 1; tint(b, tr, .66 + .14 * T['sch'] - .24 * (trd < .36) + .10 * (trd > .72) + np.where(T['x'] < 0, -.02, .06), [st + j for j in range(5)], (.90, .70, .52, .32), 2)
    # de beek ligt verzonken: een oever met een lichte bovenrand en een donkere binnenkant
    dr = land & (w >= 0) & (w < .34) & ~muur; tint(b, dr & (T['n'][1] < .75), li, [st + 2, st + 3, st + 4], (.62, .40), 3); b[nat] = wb; bi = np.where(T['x'] < beek(T['z']), w, -9); b[nat & (bi > -.42)] = wb + 1
    gl = nat & (np.sin(T['x'] * 4.6 + np.sin(T['z'] * .9) * 2) > .25) & (np.sin(T['z'] * 1.7 + np.floor(T['x'] * 1.5) * 2.4) > .35); b[gl] = (wg + (T['z'] * 1.4 + np.floor(T['x'] * 1.5)).astype(int) % 4)[gl]
    b[val] = (wa + (-yy + (xx // 2 * 3) % 4) % 4)[val]
    for d in (1, 2): q = np.roll(val, d, 0) & nat; b[q] = wa
    for _ in range(2):                                                          # losse stipjes in de terrassen gaan op in hun buur
        los = land & ~nat & ~val & ~tr & (b != L) & np.all([np.roll(b, d, a_) != b for d, a_ in ((1, 0), (-1, 0), (1, 1), (-1, 1))], 0) & (yy > 8) & (yy < 80); b[los] = np.roll(b, 1, 1)[los]
    # strijdplekken: ronde akkers met een gestapelde rand
    vloer = lambda: b == L
    for p_, sd in ((FOE, 4), (ME, 8)):
        b[(schijf(p_) < 1)] = L
        m, al = plaat(b, p_, (gr, gr + 1, gr + 2), (st + 1, st + 2, st + 3, st + 4), sg, sd, 9, .03, None); z = al & ~m; ho_ = np.zeros((H, W), int); lp = np.zeros(W, int)
        for y in range(H): lp = np.where(z[y], lp + 1, 0); ho_[y] = lp
        u_ = dx_(p_[0]) / p_[2]; A = np.arcsin(np.clip(u_, -.999, .999)) * p_[2]; q = z & (ho_ > 1); V_ = .76 - .36 * u_ + .05 * np.sin(u_ * 9) + np.where(q, 0, .1); LM = np.zeros((H, W)); LM[z] = V_[z] + 1.2 * metsel(A[z], (12 - ho_[z]) * 1., np.ones(z.sum()), np.ones(z.sum()), 5 + sd, 4.3, 8., .95, .08, .10)
        tint(b, z, LM, [st + j for j in range(5)], (.98, .74, .52, .32), 3); b[z & (ho_ == 1) & (u_ > .3)] = gr + 3; b[z & (ho_ == 1) & (u_ <= .3)] = gr + 2
    plukjes(b, gr)
    # stenen in en langs de beek, met schuim erachter
    KE = keien(O, [(94, 72, 5, 5.5), (88, 80, 3.4, 3.4), (112, 60, 3.6, 3.8), (108, 95, 6.5, 6.5), (116, 101, 4, 4), (95, 96, 3.4, 3.4), (101, 78, 3, 3)], Mat(st, 5, [.80, .58, .40, .24]), 4); r = reken(O, KE); q = (r['idn'] == -2) & (r['sch'] < .5) & (yy > 52) & vloer(); b[q] = sg; n0 = np.isin(b, (wb, wb + 1, wa, wa + 1, wa + 2, wa + 3)); zet(b, r, KE, st + 4, 4)
    kei = r['idn'] >= 0; q = n0 & (b != st + 4) & ~kei & (np.roll(kei, 2, 0) | np.roll(kei, 2, 1) | np.roll(kei, -2, 1)); b[q] = (wa + (xx + yy) % 4)[q]
    def pol_(x, y, h): b[(ell(x + h * .3, y + .3, h * .9, max(1., h * .17)) < 1) & vloer()] = sg; sprietjes(b, x, y, h, (gr, gr + 1, gr + 3), 5)
    for x, y, h in ((60, 62, 5), (67, 63, 4), (118, 90, 6), (150, 94, 7), (157, 96, 6), (80, 70, 5), (74, 84, 6)): pol_(x, y, h)
    for x, y, m, c in ((66, 74, 0, rz), (71, 76, 1, rz), (69, 80, 0, rz), (48, 88, 1, gd), (54, 91, 1, gd), (50, 94, 0, gd), (100, 57, 0, gd), (96, 59, 0, gd), (56, 58, 0, rz), (51, 60, 0, rz)):
        q = (ell(x + 2, y + 5 + m, 3.5, 1.1) < 1) & vloer(); b[q] = sg; b[y + 2 + m:y + 5 + m, x + 1] = gr + 3; klokje(b, x, y, m, c)
    ma = s.k([(255, 255, 236), (255, 246, 200)], [(255, 246, 190), (255, 214, 130)], [(250, 246, 232), (190, 196, 226)])
    # 's nachts loopt de Melkweg als een brede, geknoopte baan over de hele lucht, met een donkere geul in het hart
    s.anders = {}; hemel_ = (b == L) & (yy < 49)
    hemellicht(s, ((160, 8, 8), (150, 17, 10), (92, 6, 6)), (ma, ma + 1), (ma, ma + 1), 40, [(52, 4), (60, 17), (99, 3), (150, 3), (196, 2), (236, 20), (84, 6), (176, 24), (222, 5), (108, 12), (158, 11), (140, 14), (210, 9), (189, 15)])
    nb = s.anders[2]; X = xx.astype(float); as_ = 24 - .105 * X + 1.5 * np.sin(X * .035 + 1); d_ = yy - as_; q = hemel_ & (nb == L); z_ = np.random.default_rng(12)
    def wolk(n, sp, w, h_): return np.min([((dx_(x) + (yy - y) * .9) / (w * c_)) ** 2 + ((yy - y + dx_(x) * .10) / (h_ * c_)) ** 2 for x, y, c_ in [(x, 24 - .105 * x + 1.5 * np.sin(x * .035 + 1) + z_.normal(0, sp), z_.uniform(.7, 1.2)) for x in np.linspace(-6, 246, n) + z_.uniform(-5, 5, n)]], 0) < 1
    nb[heel(q & wolk(24, 1.4, 14, 9.5), 12)] = mw; nb[heel(q & wolk(22, .9, 12, 5.4), 8)] = mw + 1; nb[heel(q & wolk(17, .8, 9, 2.6), 5)] = mw + 2
    gl_ = q & (np.abs(d_ - 1.4 - .8 * np.sin(X * .10)) < .5 + .7 * np.sin(X * .13 + 2)); nb[heel(gl_, 5)] = mw
    rs = np.random.default_rng(6)
    for i in range(30):
        x = int(rs.integers(0, 240)); y = int(round(24 - .105 * x + 1.5 * np.sin(x * .035 + 1) + rs.normal(0, 4)))
        if 1 < y < 40 and hemel_[y, x] and nb[y, x] not in (ma, ma + 1): nb[y, x] = ma if i % 3 else ma + 1
    s.anders[2] = nb
    # planten op de voorgrond, elk met een eigen vorm: lupines met aren, wuivende graanpluimen en lage kussens vol bloemen
    PL = [(7, 96, 21, 'l'), (15, 99, 17, 'l'), (1, 101, 18, 'l'), (24, 101, 13, 'k'), (36, 104, 11, 'k'), (12, 107, 13, 'k'), (12, 75, 13, 'g'), (17, 77, 11, 'g'), (6, 77, 12, 'g'), (223, 105, 18, 'g'), (231, 107, 20, 'g'), (239, 105, 17, 'g'), (247, 107, 18, 'g'), (205, 106, 11, 'k'), (188, 109, 10, 'k'), (172, 107, 14, 'l'), (178, 109, 12, 'l'), (127, 87, 8, 'k')]
    def bloei(i_, zw):
        for x, y, h, so in PL:
            vl = np.isin(i_, (L, sg, gr, gr + 1, gr + 2)); i_[(ell(x + 2, y + .5, h * .55, 1.9) < 1) & vl] = sg; wd = lambda u: 1.7 * np.sin(zw - x * .09) * u * u
            if so == 'l':
                for dx in (-5, 5, -2.5, 2.5): blad(i_, x + dx * .2, y - 1, x + dx * 1.35, y - 4 - 2 * (abs(dx) < 4), 1.9, [gr, gr + 1, gr + 2, gr + 3, gr + 4], .15 * np.sign(dx))
                c = rz; i_[lijn([(x, y - 1), (x + wd(.5), y - h * .5), (x + wd(1), y - h + 3)])] = gr + 3; n = 6 if h > 15 else 5
                for j in range(n):
                    v = .36 + .64 * j / (n - 1); X_c, Y = x + wd(v), y - h * v; rb = 3.3 * (1 - .80 * (j / (n - 1)) ** 1.3); E = ell(X_c, Y, rb + .4, 1.9); lx = (dx_(X_c)) / (rb + .4); m = E < 1; i_[m] = np.where(yy > Y + .8, c + 3, np.where(lx < -.25, c, np.where(lx < .40, c + 1, c + 2)))[m]
            elif so == 'g':
                for dx, l_ in ((-3, .82), (3, .88), (0, 1.)):
                    P = [(x + dx * u * 1.3 + wd(u) * 1.2 + 2.6 * max(u - .55, 0) ** 1.5 * np.sign(dx + .5), y - h * l_ * u) for u in np.linspace(0, 1, 9)]; buis2(i_, P[:6], [.8, .8, .7, .7, .7, .7], [gr + 1, gr + 2, gr + 2, gr + 3], (.4, -.1, -.6)); buis2(i_, P[4:], [.9, 1.5, 1.7, 1.3, .5], [gd, gd + 1, gd + 2, gd + 3], (.45, -.05, -.60)); blad(i_, x + dx * .3, y - 1, x + dx * 1.7 + 1, y - h * .42, 1.4, [gr, gr + 1, gr + 2, gr + 3, gr + 4], .2)
            else:
                trossen(i_, [(x - 4, y - 3.2, 5, 3.6), (x + 4, y - 3., 5, 3.4), (x, y - 5, 5.6, 4.2)], [gr + 1, gr + 2, gr + 3, gr + 4, gr + 4], (.70, .28, -.25, -.62), (.08, 5), 1); c = gd if x % 3 == 0 else rz
                for dx, dy, m_ in ((-6, -5, 0), (-2, -8.5, 1), (3, -7, 1), (6, -4.5, 0), (-3, -4, 0), (1.5, -3.5, 0)): klokje(i_, int(round(x + dx - 1 + .55 * wd(.8))), int(round(y + dy - 1)), m_, c)
        return i_
    B0 = {t: s.anders.get(t, s.img) for t in range(3)}; F = {t: [bloei(B0[t].copy(), 2 * np.pi * p / 6) for p in range(6)] for t in range(3)}
    s.img = F[0][0]; s.anders = {t: F[t][0] for t in (1, 2)}; s.film((0, 56, 56, 56), F, 14); s.film((248, 56, 8, 56), F, 14); s.film((200, 80, 48, 32), F, 14); s.film((160, 88, 40, 24), F, 14); s.film((112, 72, 32, 16), F, 14)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ Kunturay: boven de wolken, bij de zon en de rook (intro r3 en Pokédex: "It glides above the clouds [...] When smoke hides the sun, it dives down in flames")
def stapelwolk(b, x, voet, br, ho, c, seed, g=(.78, .57, .40, .23)):
    """een stapelwolk: grote bollen onderin, kleinere koppen erbovenop. Het licht hoort bij de hele wolk (kruin wit, voet in de schaduw) en elke bol draagt daar zijn eigen ronding aan bij"""
    r = np.random.default_rng(seed); bol = []
    for laag, (y, w, q, n) in enumerate(((.98, .55, .30, 3), (.70, .52, .27, 4), (.42, .36, .25, 3), (.22, .16, .20, 2))):
        for u in np.linspace(-1, 1, n) + r.uniform(-.14, .14, n): a = q * br * r.uniform(.82, 1.22); bol.append((x + u * w * br + (r.uniform(-.1, .1) + laag * .03) * br, voet - ho * (1 - y) * (1 - .16 * abs(u)) + r.uniform(-.05, .05) * ho, a, min(a * .86, ho * .5)))
    al = np.zeros((H, W), bool); li = np.zeros((H, W))
    for X, Y, a, e in sorted(bol, key=lambda q: q[1]):
        dx, dy = dx_(X) / a, (yy - Y) / e; d = np.hypot(dx, dy) / (1 + .03 * np.sin(np.arctan2(dy, dx) * 5 + X)); m = d < 1
        rond = -.42 * dx - .72 * dy + .30 * np.sqrt(np.clip(1 - d * d, 0, 1)); hoog = np.clip((voet - yy) / ho, 0, 1); li = np.where(m, .34 * rond + .20 + .52 * hoog, li); al |= m
    al &= yy <= voet - 1.2 - 1.6 * np.sin(xx * .31 + seed) - .8 * np.sin(xx * .73 + seed * 2); tint(b, al, li, c, g, 9); return al


def kunturay():
    s = start('kunturay', [(0, (24, 82, 180), (58, 32, 104), (8, 10, 44)), (20, (66, 140, 214), (156, 56, 104), (20, 28, 82)), (38, (156, 202, 230), (236, 116, 84), (52, 58, 122)), (48, (250, 230, 190), (255, 186, 112), (92, 84, 146)),
                           (60, (214, 186, 200), (196, 96, 110), (58, 56, 110)), (111, (160, 146, 194), (124, 58, 104), (32, 32, 82))], [(120, 78, 84), (104, 42, 66), (28, 22, 58)])
    b = s.img; O = Oog(6., 44., 250.)
    wo = kls(s, [(255, 255, 248), (255, 238, 208), (238, 206, 200), (200, 176, 206), (160, 146, 194)], [(255, 226, 164), (255, 178, 120), (228, 122, 112), (174, 80, 112), (124, 58, 104)], [(168, 172, 222), (118, 120, 184), (82, 82, 148), (54, 54, 114), (32, 32, 82)])
    ro = kls(s, [(236, 188, 148), (196, 136, 112), (148, 94, 92), (102, 62, 78), (64, 38, 60), (38, 22, 44)], [(255, 182, 112), (222, 118, 86), (160, 70, 78), (106, 42, 68), (64, 24, 54), (34, 12, 38)], [(128, 120, 170), (92, 84, 140), (66, 58, 112), (46, 38, 86), (28, 22, 60), (14, 10, 36)])
    k_ = s.k([(42, 22, 42)], [(40, 12, 40)], [(8, 6, 26)])
    rk = kls(s, [(196, 176, 188), (150, 128, 152), (108, 88, 122), (74, 58, 94)], [(236, 138, 104), (164, 78, 92), (106, 48, 82), (66, 28, 66)], [(98, 92, 144), (66, 60, 112), (44, 38, 84), (28, 22, 60)])
    lv = s.k([(255, 252, 196), (255, 206, 88), (255, 138, 48), (255, 206, 88)], [(255, 252, 196), (255, 214, 96), (255, 146, 50), (255, 214, 96)], [(255, 244, 176), (255, 180, 72), (240, 100, 40), (255, 180, 72)]); s.kring(lv, 4, 26); rg = s.k([(206, 66, 44)], [(214, 62, 44)], [(170, 44, 48)])
    # de vulkaan: een kegel met ribben en geulen die van de krater naar beneden waaieren
    vz = 100.; vx = (127 - O.cx) * vz / O.f; px = vz / O.f; top_ = O.eh + (44 - 17) * px; fs = np.random.default_rng(3).uniform(0, 6.28, 6)
    def rib(h, y): return .55 * np.sin(h * 5 + fs[0] + .5 * np.sin(y * .5)) + .40 * np.sin(h * 9 + fs[1] + .4 * np.sin(y * .8 + 1)) + .22 * np.sin(h * 17 + fs[2])
    def kegel(p):
        x, y, z = p[0] - vx, top_ - p[1], p[2] - vz; rr = np.hypot(x, z); h = np.arctan2(z, x); yk = np.maximum(y, 0)
        R = 2.4 + yk * .66 + .06 * yk ** 2 + rib(h, yk) * (.25 + .17 * yk); buiten = (rr - R) * .55; dek = (-y + .22 * np.sin(h * 3 + 1) + .15 * np.sin(h * 7)) * .8; krater = np.sqrt(x * x + z * z + (y * 1.4) ** 2) - 1.9
        return np.maximum(np.maximum(buiten, dek), -krater)
    def lava(p, n, li):
        x, y, z = p[0] - vx, top_ - p[1], p[2] - vz; h = np.arctan2(z, x); v = np.full(len(li), -1); q = p[2] / O.f
        for h0, a, len_, br in ((-1.75, .13, 8.5, .42), (-1.12, .16, 3.4, .24), (-2.35, .10, 2.6, .2)):
            R = 2.4 + y * .75; d = np.abs((h - h0 - a * np.sin(y * 1.1 + h0 * 3)) * R); w = br + .10 * np.sin(y * 2.3); k = (d < w) & (y < len_) & (y > .1); v[(d < w + q * .9) & (y < len_ + q) & (y > .1)] = rg; v[k] = lv + ((y * 1.1).astype(int) % 4)[k]
        v[(np.hypot(x, z) < 2.0) & (y < 1.4) & (n[1] > -.2) & (y > .15)] = lv + 1; return li, v
    V = [Ding(kegel, (vx, top_ - 6, vz), 24., Mat(ro, 6, [.80, .60, .43, .28, .16], tex=lava), rand=False)]
    r = reken(O, V, verst=160, grond=False, sol=norm([-.80, .42, -.30])); zet(b, r, V, k_, 5, rand=False)
    # wolkenzee: banken van stapelwolken, van ver en klein naar dichtbij en groot; tussen de banken hangt heiig licht
    b[yy > 51] = L; b[(yy >= 49)] = L
    for y, rij in ((53, ((-4, 26, 9), (24, 20, 8), (47, 28, 11), (74, 22, 8), (98, 26, 9), (124, 26, 8), (150, 24, 7), (176, 30, 10), (206, 26, 10), (232, 24, 8))),
                   (66, ((8, 40, 17), (44, 34, 13), (76, 42, 18), (112, 38, 14), (146, 40, 16), (190, 44, 15), (236, 42, 18))),
                   (86, ((-10, 60, 25), (36, 52, 21), (84, 58, 26), (130, 50, 20), (178, 60, 24), (226, 56, 24))),
                   (113, ((14, 74, 30), (72, 66, 26), (124, 72, 33), (184, 76, 30), (240, 70, 32)))):
        for i in sorted(range(len(rij)), key=lambda q: (q * 5) % 7): x, w, h = rij[i]; stapelwolk(b, x, y, w * .62, h, wo, int(y * 10 + x + 50))
    # rotsnaalden die door de wolken steken, en de dikke zuil onder de strijdplek; hun voet staat in de wolken
    rm = Mat(ro, 6, [.78, .60, .43, .28, .16]); RN = [rotsboog(O, [(10, 40), (9, 52), (8, 68), (5, 90), (2, 112)], [3.4, 6.5, 10, 15, 21], 40., 7, rm, .9, .55), rotsboog(O, [(233, 25), (232, 36), (232, 54), (232, 84)], [2.4, 4.6, 7., 11], 40., 12, rm, .9, .55), rotsboog(O, [(172, 78), (172, 90), (172, 116)], [40, 45, 50], 44., 9, rm, .9)]
    r = reken(O, RN, verst=120, grond=False); r['idn'][:72][r['idn'][:72] == 2] = -1; zet(b, r, RN, k_, 6, rand=False)
    for x, y, w, h, z in ((-3, 101, 20, 17, 21), (14, 102, 20, 16, 22), (32, 105, 26, 18, 2), (6, 112, 26, 16, 3), (228, 80, 18, 12, 4), (250, 82, 18, 13, 5), (116, 113, 30, 17, 6), (236, 114, 28, 18, 7), (158, 119, 30, 14, 8), (200, 119, 30, 13, 9)): stapelwolk(b, x, y, w, h, wo, z)
    for p_, sd in ((FOE, 4), (ME, 8)): plaat(b, p_, (ro, ro + 1, ro + 2), (ro + 1, ro + 2, ro + 3, ro + 4), ro + 5, sd, 8, .05, None, (124, 145, 170, 190, 215))
    for p_, L_ in ((FOE, (((-.70, .10), (-.54, .30), (-.40, .24), (-.24, .48)), ((-.40, .24), (-.30, .02)), ((.34, -.66), (.44, -.44), (.60, -.46), (.74, -.16)))), (ME, (((-.50, -.62), (-.38, -.46), (-.24, -.52), (-.12, -.36)), ((.46, -.64), (.36, -.50), (.20, -.52))))):
        for pt in L_: l_ = lijn([(p_[0] + u_ * p_[2], p_[1] + w_ * p_[3]) for u_, w_ in pt]) & (schijf(p_) < .86); b[np.roll(l_, 1, 0)] = ro; b[l_] = ro + 3
    ma = s.k([(255, 253, 226), (255, 236, 158)], [(255, 226, 140), (255, 150, 78)], [(250, 246, 232), (196, 192, 220)])
    hemellicht(s, ((127, 19, 25), (106, 32, 22), (222, 12, 9)), (ma, ma + 1), (ma, ma + 1), 50, ((8, 4), (30, 10), (51, 5), (70, 12), (95, 7), (110, 3), (146, 9), (161, 3), (176, 12), (190, 5), (238, 5)))
    # de rook uit de krater trekt schuin over de zon weg; de pluim rolt in vijf beelden precies een wolk verder
    pad = np.array(boog([(127, 19), (124, 13), (115, 9), (102, 6), (86, 1), (66, -8)], 30)); vrij = (b == L) & (yy < 40)
    def pluim(i_, p):
        for k in range(6, -1, -1):
            u = (k + p) / 7; x, y = pad[int(u * (len(pad) - 1))]; a = 2.6 + 11 * u ** .9
            stuk = np.zeros((H, W), bool)
            for du, dv, q in ((-.45, -.30, .66), (.40, -.36, .62), (0, .16, .80)):
                dx, dy = dx_(x + du * a) / (q * a), (yy - y - dv * a) / (q * a * .84); d = np.hypot(dx, dy); m = (d < 1) & (vrij | (yy < 22) & (np.abs(dx_(127)) < 5) & (yy < 18)); li = -.55 * dx - .62 * dy + .56 * np.sqrt(np.clip(1 - d * d, 0, 1)); tint(i_, m, li, rk, (.72, .22, -.30), 5)
        return i_
    B0 = {t: s.anders.get(t, s.img) for t in range(3)}; F = {t: [pluim(B0[t].copy(), p / 5) for p in range(5)] for t in range(3)}
    s.img = F[0][0]; s.anders = {t: F[t][0] for t in (1, 2)}; s.film((56, 0, 80, 24), F, 14)
    s.paletten = PALET.get(s.naam); return s


SCENES = [mamallpa, kunturay, pumakay, yakuray]


def main():
    """vel: per scene dag, avond en nacht op 3x, en alle drie in het gevechtsscherm met de eigen Pokemon als tegenstander"""
    from finale_fire import gevecht
    n = [f.__name__ for f in SCENES]; B, Hh = 720, 336; v = Image.new('RGB', (6 * (B + 8) + 8, len(n) * (Hh + 26) + 8), (24, 20, 28)); d = ImageDraw.Draw(v); st = ('dag', 'avond', 'nacht')
    for i, q in enumerate(n):
        y = 8 + i * (Hh + 26); im = [Image.open(f'{HIER}/beeld/{q}_{t}.png').convert('RGB').crop((0, 0, 240, 112)) for t in st]; im += [gevecht(a, q, 'growlithe') for a in im]
        for j, (a, lab) in enumerate(zip(im, st + tuple('gevecht, ' + t for t in st))): d.text((8 + j * (B + 8), y), f'{q}: {lab}', fill=(255, 226, 150)); v.paste(a.crop((0, 0, 240, 112)).resize((B, Hh), 0), (8 + j * (B + 8), y + 14))
    v.save(f'{HIER}/vel_g3_legende.png'); print('vel_g3_legende.png', v.size)


if __name__ == '__main__': main()
