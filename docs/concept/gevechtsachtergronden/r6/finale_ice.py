"""Ronde 6, groep finale_ice: de zaal van Nieves (Ice, Helado Heights) en haar finale (docs/concept/GYM_FINALES.md).
gym_ice = de rustige zaal: berghut van boomstammen, zoals de kaart (kaarten/gyms/zalen/ontdooiers), waarvan de achterwand een muur van ijs is.
finale_ice_b* = het ijs barst en valt open; finale_ice_1 = daarachter het noorderlicht, dat op het ijs, de vloer en de platforms valt.
Gebruik: python3 bouw.py finale_ice     daarna python3 finale_ice.py = vel_ice_voorstel.png (de zaal en het kernbeeld)"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
import gym as G
from gym import (Scene, Ding, Mat, W, H, L, FOE, ME, xx, yy, KX, F0, grond, naarscherm, smin, ei3, bol3, doos3, staaf3, draai3, veel, glad, kleurin, schoon, schijf, op, heel, podium3, vuur, dx_)
ZW = 51.; N = 8
KLEUR = dict(                                                                  # (dag, donker)
    k_=([(34, 38, 92)], [(14, 16, 50)]),
    ij=([(255, 255, 255), (218, 243, 255), (168, 219, 249), (116, 180, 236), (74, 130, 210), (44, 84, 168)], [(206, 250, 244), (138, 214, 226), (84, 156, 200), (52, 104, 166), (34, 66, 128), (22, 38, 92)]),
    ho=([(250, 208, 144), (226, 164, 100), (186, 116, 74), (136, 78, 62), (90, 50, 64)], [(118, 176, 182), (92, 112, 156), (72, 76, 128), (54, 48, 96), (34, 28, 70)]),
    ro=([(246, 112, 84), (200, 54, 66), (128, 32, 64)], [(196, 92, 122), (132, 44, 96), (74, 24, 74)]),
    ys=([(156, 160, 196), (96, 98, 146), (56, 54, 102)], [(98, 122, 170), (58, 66, 122), (32, 32, 82)]),
    vu=([(250, 104, 52), (255, 200, 76), (255, 250, 206)], [(236, 92, 60), (255, 186, 84), (255, 244, 206)]),
    gr=([(122, 196, 122), (54, 134, 106), (28, 82, 90)], [(84, 176, 150), (36, 98, 116), (18, 52, 84)]))
HELLING = [(0, (150, 208, 246), (30, 52, 112)), (47, (128, 190, 240), (36, 74, 136)), (48, (206, 238, 254), (74, 142, 180)), (62, (176, 222, 250), (48, 98, 158)), (84, (150, 204, 244), (34, 64, 126)), (111, (140, 196, 240), (24, 42, 100))]


# de stromen van de bevroren waterval: midden, breedte, dikte, [(hoogte van de rand, overstek)]
STROOM = ((-7.6, 1.7, .9, ((3.6, .8),)), (-4.3, 2.5, 1.7, ((2.5, 1.0),)), (-.6, 1.9, .8, ((4.7, .9),)), (2.9, 2.7, 1.8, ((3.3, 1.1),)), (6.6, 1.8, .7, ((4.9, .8), (1.7, .5))), (10.0, 2.6, 1.7, ((3.0, 1.0),)), (13.2, 1.7, .8, ((4.5, .9),)), (15.9, 1.9, 1.5, ((2.7, .9),)))


def rand3(x, c, y0): return y0 + .22 * np.sin(x * .9 + c)


def ijswand(x, y):
    """hoe ver het ijs naar voren komt: brede bolle stromen met diepe spleten ertussen en hier en daar een overstek"""
    d = np.full(np.shape(x), .1)
    for c, b, dk, lg in STROOM:
        u = (x - c - .22 * np.sin(y * .8 + c)) / b; bol = np.sqrt(np.clip(1 - u * u, 0, 1)); h = dk * bol + .14 * np.sin(x * 2.9 + .5 * np.sin(y * .7 + c)) * bol
        for y0, e in lg: v = y - rand3(x, c, y0); h = h + e * bol ** .5 * np.sqrt(np.clip(v / .35, 0, 1)) * (1 - .16 * np.clip(v, 0, 3))
        d = np.maximum(d, np.where(np.abs(u) < 1, h, 0))
    return d


def onder(x, y):
    """slagschaduw vlak onder elke overstek"""
    q = np.zeros(np.shape(x))
    for c, b, dk, lg in STROOM:
        u = (x - c - .22 * np.sin(y * .8 + c)) / b
        for y0, e in lg: v = rand3(x, c, y0) - y; q = np.maximum(q, np.where((np.abs(u) < .97) & (v > 0), np.clip(1.25 - v / (.9 + .35 * np.sin(x * 1.7 + c)), 0, 1), 0))
    return q


def pegels(im, ij, waar, seed=11):
    """rijen ijspegels aan elke overstek: in groepjes, lang en kort, met een lichte linkerkant en een donkere rechterkant"""
    r = np.random.default_rng(seed)
    for c, b, dk, lg in STROOM:
        for y0, e in lg:
            q = c - b * .72
            while q < c + b * .74:
                w = r.uniform(.26, .42); ln = r.choice([5, 7, 9, 13]) * (1.15 - .5 * ((q - c) / b) ** 2); X, Y = naarscherm(q + w, rand3(q + w, c, y0), ZW - dk - e * .6); hw = w * 7.4
                for y in range(int(Y) - 2, int(Y + ln) + 1):
                    v = (y - Y) / ln; h_ = hw * np.clip(1 - v, 0, 1) ** .75
                    for x in range(int(round(X - h_)), int(round(X + h_)) + 1):
                        if 0 <= y < H and 0 <= x < W and waar[y, x]: k = (x - X) / max(h_, .8); im[y, x] = ij + (0 if -.75 < k < -.1 and h_ > 1.3 else 1 if k < .35 else 3); 
                    x = int(round(X + h_)) + 1
                    if 0 <= y < H and x < W and waar[y, x] and v > -.1: im[y, x] = ij + 4
                q += 2 * w + (r.random() < .25) * r.uniform(.3, .8)


PLANK = np.cumsum(np.random.default_rng(4).uniform(1.9, 2.5, 40)) - 42


def zaal(_c={}):
    """de berghut, een keer doorgerekend"""
    if _c: return _c
    s = Scene('x'); c = {n: s.k(a, b, a) for n, (a, b) in KLEUR.items()}; k_, ij, ho, ro, ys, vu, gr = (c[n] for n in ('k_', 'ij', 'ho', 'ro', 'ys', 'vu', 'gr'))
    stam = Mat(ho, 5, [.80, .56, .36, .20]); sneeuw = Mat(ij, 4, [.62, .42, .26], vrij=True); D = []
    # vloer: planken die naar de kijker lopen, met een plas ijs die onder de muur vandaan komt
    r = np.random.default_rng(4); br = PLANK; r.uniform(0, 1, 40); kop = r.uniform(24, 34, 40)
    def ijsrand(x): return 37.6 + 1.7 * np.sin(x * .33 + 1.2) + .8 * np.sin(x * .9 + .4) + .3 * np.sin(x * 2.3)
    def vloer(p, n, li):
        x, z = p[0], p[2]; px = z / F0; i = np.searchsorted(br, x); q = np.full(len(x), ho + 1); q[(i * 5) % 7 < 2] = ho + 2; lk = (x - br[np.clip(i - 1, 0, 39)] < px * 1.5) & (z < 33); q[lk] -= 1
        nd = (np.abs(x - br[np.clip(i, 0, 39)]) < px * .55) | (np.abs(x - br[np.clip(i - 1, 0, 39)]) < px * .45); kp = np.abs((z - kop[np.clip(i, 0, 39)]) % 13.) < px * 2.2
        q[nd | kp] = ho + 3; d = z - ijsrand(x); q[d > 0] = L; q[(d > 0) & (d < .9)] = ij + 1; q[(d > 0) & (d < .38)] = ij; q[(d <= 0) & (d > -.35)] = ho + 3; return li, q
    D.append(Ding(lambda p: p[1] + 0., (0, -500, 45), 520, Mat(0, 1, tex=vloer), rand=False))
    # muur van ijs: dun ijs (pegels, randen) laat licht door, de spleten zijn diepblauw; achter het ijs schijnt het iets lichter
    def diep(p, n, li): d = ijswand(p[0], p[1]); return li - .17 * onder(p[0], p[1]) + .09 * np.clip(d - 1.6, -1, .8) + .05 * np.exp(-((p[0] - 3) / 6) ** 2 - ((p[1] - 4) / 3) ** 2)
    D.append(Ding(lambda p: (ZW + 1.2 - ijswand(p[0], p[1]) - p[2]) * .42, (4, 3, ZW), 24, Mat(ij, 6, [.84, .66, .46, .31, .19], tex=diep), groep=100, werp=False))
    # wand van boomstammen links, met een staander
    for i in range(8): D.append(Ding(lambda p, i=i: staaf3(p, (-30, .55 + i * 1.02, ZW - .4), (-8.9, .55 + i * 1.02, ZW - .4), .58), (-19, .55 + i * 1.02, ZW), 12, stam, groep=200 + i, werp=False))
    def paal(p): return staaf3(p, (-8.7, -.5, ZW - 1.6), (-8.5, 8, ZW - 1.6), .92, .84) - .03 * np.sin(p[1] * 2.1)
    def nerf(p, n, li): a = np.arctan2(p[0] + 8.6, -(p[2] - ZW + 1.6)); return li - .13 * (np.abs(np.sin(a * 3.1 + .25 * np.sin(p[1] * 1.1))) < .16)
    D.append(Ding(paal, (-8.6, 3.5, ZW - 1.6), 5.8, Mat(ho, 5, [.78, .54, .34, .20], tex=nerf), groep=210))
    # sneeuw langs de voet van de muur
    for x, b, h in ((-5.5, 2.4, .62), (-1.2, 2.9, .50), (3.6, 2.8, .72), (8.6, 3.2, .55), (13.4, 3.0, .85)): D.append(Ding(lambda p, x=x, b=b, h=h: ei3(p, (x, -.05, ZW - 1.9), (b, h, 1.3)), (x, 0, ZW - 1.9), b + .1, Mat(ij, 5, [.74, .52, .36, .2]), groep=110, werp=False))
    # kachel met ketels
    a = grond(27, 71); cx, cz = a[0], a[2]; q = 1.0
    D.append(Ding(lambda p: np.maximum(doos3(p, (cx, 1.35, cz), (2.15, 1.35, 1.35), .10), -np.maximum(veel(p[0] - cx, p[1], [(-.72, .35), (-.72, 1.15), (-.5, 1.55), (0, 1.75), (.5, 1.55), (.72, 1.15), (.72, .35)]), p[2] - cz + .4)), (cx, 1.35, cz), 3.0, Mat(ys, 3, [.60, .34]), groep=300))
    D.append(Ding(lambda p: doos3(p, (cx, 2.78, cz), (2.45, .16, 1.6), .08), (cx, 2.78, cz), 3.0, Mat(ys, 3, [.62, .36]), groep=301))
    D.append(Ding(lambda p: np.maximum(np.abs(veel(p[0] - cx, p[1], [(-.85, .25), (-.85, 1.2), (-.58, 1.68), (0, 1.92), (.58, 1.68), (.85, 1.2), (.85, .25)])) - .13, np.abs(p[2] - cz + 1.38) - .16), (cx, 1.1, cz - 1.4), 1.4, Mat(ro, 3, [.62, .36]), groep=302))
    D.append(Ding(lambda p: staaf3(p, (cx - .2, 2.8, cz + .8), (cx - .2, 12, cz + .8), .42), (cx - .2, 7, cz + .8), 5.0, Mat(ys, 3, [.62, .34]), groep=303))
    ketels = []
    for x, z, m in ((-1.25, -.4, 1.), (1.2, -.5, 1.08)):
        X, Z = cx + x, cz + z; pr = [(a_ * m, b_ * m) for a_, b_ in glad([(0, 0), (.62, 0), (.86, .30), (.84, .66), (.55, .98), (.34, 1.06), (.12, 1.10), (.16, 1.30), (0, 1.36)], 3)]
        D.append(Ding(lambda p, X=X, Z=Z, pr=pr: draai3(p, (X, 2.95, Z), pr), (X, 3.6, Z), 1.1 * m, Mat(ro, 3, [.60, .32], glans=.55), groep=310 + len(ketels)))
        D.append(Ding(lambda p, X=X, Z=Z, m=m: staaf3(p, (X + .72 * m, 3.35, Z), (X + 1.22 * m, 3.92, Z), .17 * m, .11 * m), (X + 1. * m, 3.6, Z), .6, Mat(ro, 3, [.60, .32]), groep=310 + len(ketels))); ketels.append(naarscherm(X + 1.24 * m, 3.98, Z))
    # sparretje in een kuip
    a = grond(110, 101); tx, tz = a[0], a[2]
    D.append(Ding(lambda p: draai3(p, (tx, 0, tz), [(0, 0), (.46, 0), (.60, .62), (.0, .62)]), (tx, .3, tz), .8, Mat(ho, 5, [.80, .58, .36, .2]), groep=400))
    for y0, b, h in ((.62, .98, .95), (1.12, .80, .90), (1.62, .58, .92)):
        def tak(p, y0=y0, b=b, h=h):
            an = np.arctan2(p[0] - tx, p[2] - tz); w = 1 + .13 * np.cos(an * 7 + y0 * 9); return draai3((tx + (p[0] - tx) / w, p[1], tz + (p[2] - tz) / w), (tx, y0, tz), [(0, .10), (b * .5, .04), (b, -.10), (b * .42, h * .45), (0, h)]) * .7
        D.append(Ding(tak, (tx, y0 + .4, tz), 1.3, Mat(gr, 3, [.52, .30]), groep=401 + int(y0 * 10)))
    s.img[:] = L; info = kleurin(s, D, k_); idn = info['idn']; im = s.img; pegels(im, ij, idn == 1)
    voet = (idn == 1) | np.isin(idn, [i for i, d in enumerate(D) if d.groep == 110]) | (idn == 0); im[voet & (im == k_) & (yy > 48) & (yy < 60)] = ij + 3
    for x_, y_, a_, b_ in ((118, 101, 13, 2.6), (54, 72.5, 9, 2.6)): sh = (idn == 0) & (np.hypot((KX[xx] - x_) / a_, (yy - y_) / b_) < 1); im[sh & (im == ho + 1)] = ho + 2; im[sh & (im == L)] = ij + 2           # sneeuw zonder zwarte streep eronder
    for n_, (sx_, b_) in enumerate(((-5.5, 2.4), (-1.2, 2.9), (3.6, 2.8), (8.6, 3.2), (13.4, 3.0))): m = idn == next(i for i, d in enumerate(D) if d.groep == 110) + n_; q = (info['p'][0] - sx_) / b_; im[m & (im == ij) & (q > .42 + .1 * np.sin(yy * 2.))] = ij + 1; im[m & (im <= ij + 1) & op(~m, 0, -2) & (yy > 50)] = ij + 1; im[m & (q > .72) & (yy > 49)] = ij + 2
    den = np.isin(idn, [i for i, d in enumerate(D) if d.groep and 401 <= d.groep < 430]); kap = den & (im == gr) & (op(im == k_, 0, 1) | op(im == k_, 0, 2)) & (np.sin(xx * .9 + yy) > -.2); im[kap] = ij + 1
    _c.update(c, s=s, c=c, info=info, D=D, img=s.img.copy(), kleur=list(s.kleur), oven=(cx, cz), ketels=ketels); return _c


def nieuw(naam, tijd=None):
    z = zaal(); s = Scene(naam); f = (lambda t: t) if tijd is None else (lambda t: (t[tijd],) * 3); s.kleur = [f(k) for k in z['kleur']]; s.kleur[0] = ((255, 0, 255),) * 3
    s.helling = [(y, a, b, a) if tijd is None else (y,) + ((a, b)[tijd],) * 3 for y, a, b in HELLING]; q = [(150, 190, 226), (24, 40, 96)]; s.schaduw = [q[0], q[1], q[0]] if tijd is None else [q[tijd]] * 3
    s.img = z['img'].copy(); s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s, z


def plaat(s, f, X, Y, ij, ro):
    """bovenkant van een platform: een schijf glad ijs met een geweven band, zoals om het podium op de kaart"""
    s.img[f < .95] = ij + 1; h = np.arctan2(Y, X); m = (f < .92) & (f > .70); s.img[m] = ro + 1; v = np.abs((h / (2 * np.pi) * 24) % 1 - .5) * 2; s.img[m & (v < (f - .70) / .22)] = ij; s.img[(f <= .70) & (f > .655)] = ij + 3; b = f <= .655; s.img[b] = ij + 2
    g = X * 1.0 + Y * .55; s.img[b & (np.abs(g + .22) < .13)] = ij + 1; s.img[b & (np.abs(g - .06) < .045)] = ij + 1; s.img[b & op(f > .655, 0, 1)] = ij + 4


def podia(s, z, vier=0):
    ij = z['ij']; pl = lambda s, f, X, Y: plaat(s, f, X, Y, ij, z['ro']); zij = [ij, ij + 1, ij + 2, ij + 3, ij + 4]
    podium3(s, FOE, pl, zij, ij + 3, 3); podium3(s, ME, pl, zij, z['ho'] + 3, 5)


# ---------------------------------------------------------------- het noorderlicht
AU = [(18, 44, 92), (14, 92, 108), (24, 164, 128), (88, 232, 146), (206, 255, 196), (36, 76, 160), (56, 136, 214), (66, 46, 134), (124, 72, 194), (200, 112, 226), (244, 116, 176), (255, 255, 255)]
A0, G1, G2, G3, G4, B1, B2, V1, V2, V3, P1, WI = range(12)
# lijn = onderrand van het gordijn over het scherm, van ver naar dichtbij; h = lengte van de stralen; golf = lengte van een plooi; kl = kleuren van onder naar boven, voor de lichte en de donkere kant van een plooi
GORDIJN = (dict(lijn=[(40, 11), (74, 17), (104, 13), (132, 7), (168, 8), (204, 15), (240, 12), (264, 8)], h=24, golf=33, kl=((P1, V3, V3, V2, V1), (V3, V3, V2, V1, V1), (V2, V2, V1, V1, A0))),
           dict(lijn=[(262, 27), (232, 22), (204, 23), (182, 29), (160, 31)], h=26, golf=27, kl=((G4, G3, B2, B1, V1), (G3, B2, B2, B1, V1), (B2, B1, B1, V1, A0))),
           dict(lijn=[(66, 25), (92, 24), (112, 29), (134, 38), (160, 41), (188, 37), (214, 36), (244, 41), (268, 38)], h=37, golf=31, kl=((WI, G4, G3, G2, B1), (G4, G3, G3, G2, B1), (G3, G2, G2, G1, V1))))


def noorderlicht(im, au, f, n=N, kracht=1.):
    """gordijnen van licht. Elk gordijn hangt aan een bochtige onderrand; de verste slagen eerst, de dichtste eroverheen. Plooien lopen langs de rand (een plooi per n beelden),
    de rand zelf wiegt. Elke straal is onderaan fel en dooft naar boven uit in blauw en paars"""
    th = 2 * np.pi * f / n; kl = np.full((H, W), -1)
    for i, g in enumerate(GORDIJN):
        P = np.array(glad([(x + 2.2 * np.sin(th + k * 1.1 + i), y + 1.2 * np.sin(th + k * 1.7 + 2 * i)) for k, (x, y) in enumerate(g['lijn'])], 40), float); sg = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s_ = np.arange(0, sg[-1], .25); x, y = np.interp(s_, sg, P[:, 0]), np.interp(s_, sg, P[:, 1])
        r_ = np.gradient(np.stack([x, y], 1), axis=0); r_ /= np.hypot(*r_.T)[:, None]; pl = 2 * np.pi * s_ / g['golf'] - th + 1.3 * np.sin(2 * np.pi * s_ / 83 + i); ui = 2.2 * np.sin(pl); x2, y2 = x - r_[:, 1] * ui + 1.6 * np.cos(pl) * r_[:, 0], y + np.abs(r_[:, 0]) * ui
        c_ = np.cos(pl + .5); licht = np.where(c_ > .25, 0, np.where(c_ > -.55, 1, 2)); lang = g['h'] * kracht * (.76 + .20 * np.sin(2 * np.pi * s_ / 61 + 2 * i) + .14 * np.sin(pl + 1) + .08 * np.sin(np.pi * 2 * s_ / 9.3 + th)); eind = np.clip(np.minimum(s_, sg[-1] - s_) / 30, 0, 1) ** .6; lang = lang * eind
        for k in np.argsort(y2 * 4 // 1, kind='stable'):
            X = int(np.floor(x2[k]))
            if not 0 <= X < W or lang[k] < 3: continue
            yb = int(round(y2[k])); a, b = max(0, int(yb - lang[k])), min(H, yb + 1)
            if b <= a: continue
            q = (yb - np.arange(a, b)) / lang[k]; w_ = q + .10 * np.sin(s_[k] * 1.05 + 2 * np.sin(s_[k] * .21)); z = (q > .055).astype(int) + (w_ > .27) + (w_ > .52) + (w_ > .76); t = np.array(g['kl'][licht[k]])[z]; oud = kl[a:b, X]; kl[a:b, X] = np.where((w_ < .74) | (oud < 0), t, oud)
    m = kl >= 0; schoon(kl, m, 5, 3); im[m] = au + kl[m]; return m


# ---------------------------------------------------------------- ijs dat breekt
MID = (150, 17)                                                                 # hier slaat de eerste barst in
def _stralen():
    """hoofdbarsten vanuit MID: elke straal is een geknikte lijn tot voorbij de rand van de muur"""
    r = np.random.default_rng(7); uit = []
    for h in (2.95, 3.55, 4.25, 4.95, 5.6, 6.2, 6.75, 7.35, 7.95, 8.6):          # rondom, ongelijk verdeeld
        p, q = [(float(MID[0]), float(MID[1]))], h
        for k in range(14): st = r.uniform(7, 13); q = h + r.uniform(-.34, .34); p.append((p[-1][0] + st * np.cos(q) * 1.15, p[-1][1] + st * np.sin(q)))
        uit.append(p)
    return uit
STRALEN = _stralen()


def tot(p, r_):
    """het deel van een straal binnen r_ pixels van het midden"""
    uit = [p[0]]
    for a, b in zip(p, p[1:]):
        da, db = [np.hypot((c[0] - MID[0]) / 1.15, c[1] - MID[1]) for c in (a, b)]
        if db > r_: v = max(0., (r_ - da) / max(db - da, 1e-6)); uit.append((a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v)); break
        uit.append(b)
    return uit


def lijnen(lijst, dik=1):
    b = Image.new('1', (W, H)); d = ImageDraw.Draw(b)
    for p in lijst: d.line(p, 1, dik)
    return np.array(b)


def vlek(p):
    b = Image.new('1', (W + 60, H + 60)); ImageDraw.Draw(b).polygon([(x + 30, y + 30) for x, y in p], 1, 1); return np.array(b)[30:30 + H, 30:30 + W]


def barsten(r_, seed=3):
    """barsten tot straal r_: hoofdlijnen, zijtakken en hier en daar een dwarsbreuk (geen net)"""
    r = np.random.default_rng(seed); hoofd, zij = [], []
    for i, p in enumerate(STRALEN):
        hoofd.append(tot(p, r_)); q = STRALEN[(i + 1) % len(STRALEN)]
        for k in (1, 3, 5, 8):
            kans, z, l, w = r.random(), r.choice([-1, 1]), r.uniform(8, 17), r.uniform(.45, .8); a, b = np.array(p[k]), np.array(p[k + 1]); da = np.hypot(*(a - MID)); e = b - a; h = np.arctan2(e[1], e[0]) + z * w; c = a + l * np.array([np.cos(h), np.sin(h)]); m = (a + c) / 2 + r.uniform(-2, 2, 2)
            if kans < .8 and da < r_ - 6: zij.append([tuple(a), tuple(m), tuple(c)])
        for k in (2, 6):
            if (i + k // 2) % 3 != 1 and np.hypot(*(np.array(p[k]) - MID)) < r_ - 8: a, b = np.array(p[k]), np.array(q[k]); zij.append([tuple(a), tuple((a + b) / 2 + r.uniform(-4, 4, 2)), tuple(b)])
    return hoofd, zij


def gat(r_, seed=5):
    """veelhoek van het gat bij straal r_ (per richting iets anders)"""
    r = np.random.default_rng(seed); p = []
    for i, s_ in enumerate(STRALEN):
        a = tot(s_, r_ * r.uniform(.78, 1.12))[-1]; b = tot(STRALEN[(i + 1) % len(STRALEN)], r_ * .9)[-1]; p.append(a); m = (np.array(a) + b) / 2; u = r.uniform(-.16, .10); p.append(tuple(m + (m - MID) * u))
    return p


OPEN = [(62, -30), (71, 3), (66, 11), (76, 19), (70, 28), (81, 34), (86, 41), (99, 40), (110, 45), (127, 42), (143, 46), (160, 43), (177, 46), (195, 42), (212, 46), (222, 41), (229, 33), (224, 26), (233, 18), (227, 9), (234, 2), (231, -30)]


def breukrand(im, p, waar, ij, dik=4.5):
    """de dikte van het gebroken ijs langs het gat: per stuk rand een vlak dat het licht anders vangt, met een dunne lichte snijrand"""
    P = np.array(p, float); c = P.mean(0); n = len(P); opp = sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(n)); 
    e = np.roll(P, -1, 0) - P; nr = np.stack([-e[:, 1], e[:, 0]], 1) * (1 if opp > 0 else -1); nr /= np.maximum(np.hypot(*nr.T), 1e-6)[:, None]; pn = nr + np.roll(nr, 1, 0); pn /= np.maximum(np.hypot(*pn.T), .4)[:, None]
    Q = P + pn * dik * (1 + .5 * np.sin(np.arange(n) * 2.4))[:, None]; m0 = vlek([tuple(v) for v in P])
    for i in range(n):
        k = (i + 1) % n; l = nr[i] @ np.array([.55, -.83]); t = 1 if l > .55 else 2 if l > .1 else 3 if l > -.5 else 4; m = vlek([tuple(P[i]), tuple(P[k]), tuple(Q[k]), tuple(Q[i])]) & waar & m0; im[m] = ij + t
    b = vlek([tuple(v) for v in Q]) & waar; rnd = waar & ~b & (op(b, 1, 0) | op(b, -1, 0) | op(b, 0, 1) | op(b, 0, -1)); im[rnd & m0] = ij; return b


# ijs als veelvlak: per vorm de vlakken met hun tint (0 licht .. 3 donkerst); u = langs, v = dwars, de kant v < 0 kijkt altijd naar het licht
VORM = dict(
    zuil=((0, ((-2.3, -1), (1.2, -1), (1.7, -.40), (-2.0, -.40))), (1, ((-2.0, -.40), (1.7, -.40), (1.7, .40), (-2.0, .40))), (2, ((-2.0, .40), (1.7, .40), (1.2, 1), (-2.3, 1))), (1, ((1.2, -1), (3.3, 0), (1.7, -.40))), (0, ((1.7, -.40), (3.3, 0), (1.7, .40))), (3, ((1.7, .40), (3.3, 0), (1.2, 1))), (3, ((-2.3, -1), (-2.0, -.4), (-2.0, .4), (-2.3, 1), (-2.7, .4), (-2.7, -.4)))),
    stomp=((0, ((-1.7, -1.1), (1.2, -1.1), (1.2, -.45), (-1.7, -.45))), (1, ((-1.7, -.45), (1.2, -.45), (1.2, .45), (-1.7, .45))), (2, ((-1.7, .45), (1.2, .45), (1.2, 1.1), (-1.7, 1.1))), (0, ((1.2, -1.1), (1.9, -.5), (1.9, .5), (1.2, 1.1), (.85, .5), (.85, -.5))), (3, ((-1.7, -1.1), (-1.5, 0), (-1.7, 1.1), (-2.2, .3)))),
    dolk=((0, ((3.9, .1), (-.3, .10), (-.7, -1.1))), (1, ((-.7, -1.1), (-.3, .10), (-2.0, .25), (-2.2, -.5))), (2, ((3.9, .1), (.2, .95), (-.3, .10))), (3, ((.2, .95), (-1.5, .9), (-2.0, .25), (-.3, .10)))),
    splinter=((0, ((3.6, -.3), (.3, -.05), (-.5, -.85), (-2.6, -.3))), (1, ((.3, -.05), (-2.6, -.3), (-1.4, .55))), (2, ((3.6, -.3), (.6, .75), (.3, -.05))), (3, ((.6, .75), (-1.4, .55), (.3, -.05)))),
    brok=((0, ((2.2, -.5), (.1, -.05), (.2, -1.2))), (1, ((.2, -1.2), (.1, -.05), (-1.3, .1), (-1.5, -.8))), (2, ((2.2, -.5), (.9, .95), (.1, -.05))), (3, ((.9, .95), (-.7, 1.1), (-1.3, .1), (.1, -.05)))))


def kristal(im, x, y, g, h, c, soort='dolk', k_=None, waar=None, glans=False):
    """een scherf of zeshoekig zuiltje van ijs met rechte ribben, g = halve dikte in pixels, h = richting van de punt; c = vier tinten van licht naar donker"""
    C, S = np.cos(h), np.sin(h); w = np.ones((H, W), bool) if waar is None else waar; vl = VORM[soort]; n = 5; z = 1 if (-S * -.50 + C * -.87) < 0 else -1; tel = np.zeros((len(vl), H, W)); P = lambda u, q: (x + (u * C - z * q * S) * g, y + (u * S + z * q * C) * g)
    for i, (_, v) in enumerate(vl):                                              # fijn getekend, daarna wint per pixel het grootste vlak: rechte ribben zonder rafels
        b = Image.new('1', ((W + 40) * n, (H + 60) * n)); ImageDraw.Draw(b).polygon([((a + 20) * n, (d + 40) * n) for a, d in (P(*q) for q in v)], 1); tel[i] = np.array(b)[40 * n:(40 + H) * n, 20 * n:(20 + W) * n].reshape(H, n, W, n).sum((1, 3))
    m = tel.sum(0) > n * n * .36; lg = tel.argmax(0)
    if k_ is not None: im[(op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m & w] = k_
    for i, (k, _) in enumerate(vl): im[m & (lg == i) & w] = c[k]
    if glans:                                                                    # een glanspuntje op het middenvlak
        a, b = P(-.7, .0); a, b = int(a), int(b)
        for dx in (0, 1):
            if 0 <= b - dx < H and 0 <= a + dx < W and w[b - dx, a + dx] and m[b - dx, a + dx]: im[b - dx, a + dx] = c[0]
    return m


def scherf(im, x, y, l, h, c, k_, seed=0, waar=None):
    """brok uit de muur: een lange, puntige scherf met een breukrug; links van de rug licht, rechts in schaduw, en aan de onderkant de dikte van het ijs. c = vier tinten"""
    r = np.random.default_rng(seed); w = l * r.uniform(.34, .52); j_ = lambda v: v * r.uniform(.8, 1.2); C, S = np.cos(h), np.sin(h); P = lambda u, v: (x + u * C - v * S, y + u * S + v * C)
    ln = [(l, 0), (j_(.25) * l, j_(w)), (-j_(.45) * l, j_(.75) * w), (-j_(.85) * l, .15 * w)]; rn = [(-j_(.60) * l, -j_(.55) * w), (j_(.05) * l, -j_(w))]; rug = [(l, 0), (.2 * l, .12 * w), (-.55 * l, -.05 * w), ln[-1]]
    a, b = vlek([P(*q) for q in ln + rug[2:0:-1]]), vlek([P(*q) for q in rug + rn]); m = a | b; dk = max(1, int(round(l * .14))); d = np.zeros((H, W), bool)
    for i in range(1, dk + 1): d |= op(m, 0, i)
    d &= ~m; al = m | d; r_ = (op(al, 1, 0) | op(al, -1, 0) | op(al, 0, 1) | op(al, 0, -1)) & ~al; w_ = waar if waar is not None else np.ones((H, W), bool); la = (S * .55 + C * .83) < 0     # welke helft naar het licht links-boven kijkt
    im[r_ & w_] = k_; im[d & w_] = c[3]; im[a & w_] = c[1] if la else c[2]; im[b & w_] = c[2] if la else c[1]; hoog = m & (op(~m, 0, 1) | (op(~m, 1, 0) & (S * C <= 0))); im[hoog & w_] = c[0]
    if l > 9: g = lijnen([[P(*q) for q in rug]]) & m; im[g & w_] = c[0]
    return al


BROK = [(  # hoek, afstand, lengte bij het openbreken
    -2.9, 46, 14), (-2.45, 30, 9), (-2.1, 22, 7), (-1.2, 18, 7), (-.75, 34, 10), (-.25, 52, 15), (.12, 34, 9), (.42, 66, 19), (.85, 38, 12), (1.25, 24, 8), (1.6, 42, 14), (2.0, 27, 8), (2.35, 48, 17), (2.62, 74, 20), (2.95, 27, 8), (3.35, 66, 12)]


def brokken(ver, groei, k0=1.):
    """alle brokken op `ver` keer hun afstand, steeds groter omdat ze naar de kijker toe komen"""
    def st(im, ij, k_, au, rg, lucht):
        for i, (h, r_, l) in enumerate(BROK):
            x, y = MID[0] + 1.25 * r_ * ver * np.cos(h), MID[1] + 6 * (ver - 1) + .85 * r_ * ver * np.sin(h); L_ = l * (1 + (groei - 1) * r_ / 50) * k0
            for c, w in (([ij, ij + 1, ij + 2, ij + 3], ~lucht), ([au + WI, ij + 1, au + B2, au + B1], lucht)): scherf(im, x, y, L_, h + .5 * (ver - 1) * (-1) ** i + .15 * (i % 3 - 1), c, k_, i, w)
        r = np.random.default_rng(9)
        for i in range(22):                                                     # gruis: kleine splinters met een richting
            h, d = r.uniform(0, 2 * np.pi), r.uniform(18, 78) * ver; x, y = MID[0] + 1.3 * d * np.cos(h), MID[1] + .8 * d * np.sin(h); l = r.uniform(1.8, 3.4)
            if 0 < x < 240 and 0 < y < 108: m = lijnen([[(x, y), (x - l * np.cos(h), y - l * np.sin(h))]]); im[m] = np.where(lucht, au + WI, ij)[m]
    return st


def lichtstoot(im, ij, k_, au, rg, lucht):
    """het licht dat door het gat naar binnen slaat: stralen van ongelijke breedte uit het midden"""
    r = np.random.default_rng(4); h = np.arctan2((yy - MID[1]) * 1.1, KX[xx] - MID[0]); d = np.hypot((KX[xx] - MID[0]) / 1.4, yy - MID[1])
    for i in range(13):
        a, b, l = i * 2 * np.pi / 13 + r.uniform(-.2, .2), r.uniform(.05, .15), r.uniform(34, 90); q = np.abs((h - a + np.pi) % (2 * np.pi) - np.pi); im[lucht & (q < b) & (d < l)] = au + G4; im[lucht & (q < b * .45) & (d < l * .8)] = au + WI
    st = 11 + 4 * np.abs(np.sin(h * 5.5 + .6)) ** 3 + 2 * np.sin(h * 3); im[lucht & (d < st + 4)] = au + G4; im[lucht & (d < st)] = au + WI


def vlieg(im, f, c, k_, waar):
    """kristallen die door het gat naar binnen waaien: ver weg klein, dichterbij groter; een kristal schuift per lus op naar de plek van het volgende"""
    for nr, (baan, (n, fs)) in enumerate(((((186, 28), (152, 16), (118, 12), (92, -16)), (5, 0.)), (((190, 14), (210, 14), (221, 4), (222, -16)), (4, .4)), (((166, 36), (140, 34), (118, 28), (103, 10), (100, -18)), (4, .7)))):     # ze waaien omhoog en verdwijnen boven uit beeld
        P = np.array(glad(list(baan), 30))
        for j in range(n): u = ((f / N + j + fs) % n) / n; x, y = P[min(int(u * (len(P) - 1)), len(P) - 1)]; g = 1.0 + 4.4 * u ** 1.4; kristal(im, x, y, g, .9 + nr * 2.3 + u * (1.1 if nr % 2 else -1.2), c, ('dolk', 'zuil', 'brok', 'splinter')[nr % 4], k_ if g > 1.7 else None, waar, g > 3.4 and nr != 2)


# ---------------------------------------------------------------- opbouw van een beeld
def bouw(naam, tijd, barst=0, open_=0, gl=0., f=0, kracht=1., films=False, stukken=(), kris=True, vuurf=None):
    s, z = nieuw(naam, tijd); c = z['c']; k_, ij, ho, ro, ys, vu, gr = (c[n] for n in ('k_', 'ij', 'ho', 'ro', 'ys', 'vu', 'gr')); im = s.img; idn = z['info']['idn']; muur = idn == 1; X = KX[xx]
    drie = lambda l: s.k(*[l] * 3); au = drie(AU); rg = drie([(40, 150, 150), (84, 220, 160), (190, 255, 204), (110, 160, 226)]); s.zacht = True
    if barst:
        hoofd, zij = barsten(barst); a = lijnen(hoofd, 2 if barst > 60 else 1) & muur; b = lijnen(zij) & muur; al = a | b
        im[op(al, 1, 1) & muur] = ij + (4 if tijd == 0 else 5); im[b] = ij if tijd == 0 else rg + 1; im[a] = ij if tijd == 0 else rg + 2
        q = np.hypot((X - MID[0]) / 1.15, yy - MID[1]) < 5; im[al & q] = ij
        if tijd: hl = muur & ~al & (op(al, 0, 1) | op(al, 1, 0) | op(al, -1, 0) | op(al, 0, -1)); im[hl & (im > ij + 1)] = ij + 1
    lucht = np.zeros((H, W), bool); basis = None
    if open_:
        p = OPEN if open_ > 900 else gat(open_); lucht = vlek(p) & muur; hol = breukrand(im, p, lucht, ij, 4.5 if open_ > 900 else 3); lucht = hol
    # licht op de vloer, het hout en de platforms
    if gl:
        ijsv = (im == L) & (yy > 48); r = np.random.default_rng(2)
        for x, y, b, k in ((92, 57, 15, 1), (100, 60, 9, 2), (120, 66, 14, 0), (88, 69, 10, 1), (130, 56, 13, 3), (232, 76, 12, 1), (94, 64, 8, 0)):
            if r.random() > gl * 1.2: continue
            m = ijsv & (np.abs(X - x + 1.5 * np.sin(yy * 1.7 + x)) < b * np.sqrt(np.clip(1 - ((yy - y) / 1.7) ** 2, 0, 1))); im[m] = rg + k
        pz, px_ = z['info']['p'][2], z['info']['p'][0]; h_ = idn == 0; pk = np.searchsorted(PLANK, px_); w = (pz > 37.5 - (7.5 + 3.2 * np.sin(pk * 2.3) + 2.0 * np.sin(pk * 5.1)) * gl) & (np.abs(px_ - 2.5 - .12 * (37 - pz)) < 5 + 5.5 * gl)
        for i in (1, 2, 3): im[h_ & w & (z['img'] == ho + i)] = ho + i - 1
        im[np.isin(idn, [i for i, d in enumerate(z['D']) if d.groep == 110]) & (im == ij + 1) & (yy > 48)] = rg + 1
    podia(s, z); im = s.img
    if vuurf is not None: im[:] = oven(s, z)[vuurf]
    if gl:
        for p in (FOE, ME):
            q = schijf(p); m = (q < 1) & (q > .94) & (im == ij) & (yy < p[1]) & (p is FOE); im[m] = rg + (np.floor((np.arctan2(yy - p[1], dx_(p[0])) + 7) * 5).astype(int) % 4)[m]; u = dx_(p[0]) / p[2] + (yy - p[1]) / p[3] * .55; b = q <= .655; im[b & (np.abs(u + .22) < .13)] = rg + 1; im[b & (np.abs(u + .22) < .07)] = rg + 2; im[b & (np.abs(u - .06) < .045)] = rg
        s.kring(rg, 4, 14)
    beelden = []; vast = im.copy()
    for g_ in (range(N) if films else [f]):
        im = vast.copy()
        if open_:
            q = np.zeros((H, W), int) + L; r = np.random.default_rng(5)
            for _ in range(34): x, y = r.integers(60, 240), r.integers(0, 34); q[y, x] = au + (WI if r.random() < .5 else V2)
            noorderlicht(q, au, g_, N, kracht)
            bg = 41 - 7 * np.abs(((xx * .021 + .2) % 1) - .5) * 2 - 3 * np.abs(((xx * .057 + .6) % 1) - .5) * 2 - 1.2 * np.abs(((xx * .19) % 1) - .5); m = yy > bg; hel = np.gradient(bg, axis=1); q[m] = au + A0; q[m & (hel < 0) & (yy - bg < 7)] = au + B1; q[m & (hel < 0) & (yy - bg < 2.2)] = au + G2
            im[lucht] = q[lucht]
        if open_ > 900 and kris: vlieg(im, g_, [au + WI, ij + 1, au + B2, au + B1], k_, (yy < 48) & (X >= 80) & (X < 232))
        beelden.append(im)
    s.img = beelden[0]
    for b_ in (beelden if films else [s.img]):
        for st in stukken: st(b_, ij, k_, au, rg, lucht)
    s.paletten = paletten(z, au, rg); return s, z, beelden


def paletten(z, au=None, rg=None):
    k_, ij, ho, ro, ys, vu, gr = (z[n] for n in ('k_', 'ij', 'ho', 'ro', 'ys', 'vu', 'gr')); R = lambda a, n: list(range(a, a + n))
    return [[k_] + R(ij, 6) + R(ro, 3) + (R(rg, 4) if rg else R(ho, 4)), [k_] + R(ho, 5) + R(ij, 4) + R(gr, 3) + [ro + 1], [k_] + R(ys, 3) + R(ro, 3) + R(vu, 3) + R(ho + 1, 4), [k_] + R(au, 12) + [ij + 1] if au else [k_] + R(ij, 6) + R(gr, 3) + R(ho + 1, 4)]


def b_beeld(naam, *a, **k): return bouw(naam, *a, **k)[0]


OVEN = (22, 73, 6.5, 13)                                                       # vuurhaard van de kachel: midden, voet, breedte, hoogte
def oven(s, z, films=True):
    """vuur in de kachel; de mond is donker, het vuur likt omhoog"""
    im0 = s.img; k_, ys, vu, ro = (z[n] for n in ('k_', 'ys', 'vu', 'ro')); mond = ((im0 == k_) | (im0 == ys + 2)) & (np.abs(xx - OVEN[0]) < 9) & (yy > 55) & (yy < 71) & (z['info']['idn'] == Z_OVEN(z)); uit = []
    for f in range(6): im = im0.copy(); im[mond] = k_; vuur(im, OVEN[0], 71, 7, 13, [ro + 1, vu, vu + 1, vu + 2], f, 6, mond, 2, False); uit.append(im)
    return uit
def Z_OVEN(z): return next(i for i, d in enumerate(z['D']) if d.groep == 300)


def gym_ice():
    s, z = nieuw('gym_ice'); s.vlag = 1; podia(s, z); ij = z['ij']; b = oven(s, z); s.img = b[0]
    # druppels die van een pegel vallen
    def drup(im, f, x, y0, y1):
        if f < 2: im[y0:y0 + 1 + f, x] = ij; im[y0 + f, x] = ij + 1
        elif f < 5: y = int(y0 + (y1 - y0) * ((f - 1) / 4) ** 1.6); im[y - 2:y, x] = ij; im[y, x] = ij + 3
        elif f == 5: im[y1, x - 1:x + 2] = ij + 3; im[y1 - 2, x - 2] = im[y1 - 2, x + 2] = ij + 3
        elif f == 6: im[y1, x - 2:x + 3] = ij + 2
    basis = s.img.copy()
    dr = [basis.copy() for _ in range(8)]
    for f in range(8): drup(dr[f], f, 132, 29, 49); drup(dr[(f + 4) % 8], f, 220, 30, 49)
    vk = [(128, 24, 8, 32), (216, 24, 8, 32)]; im = basis.copy()
    for k, bl in zip(vk, (dr, dr)): q = np.s_[k[1]:k[1] + k[3], k[0]:k[0] + k[2]]; im[q] = bl[0][q]
    s.img = im; s.film((8, 48, 32, 24), [np.where((yy >= 48) & (yy < 72) & (xx < 40), a, im) for a in b], 7); s.film(vk[0], dr, 9, wacht=70); s.film(vk[1], dr, 9, wacht=104, fase=40)
    s.paletten = paletten(z); return s


def finale_ice_b1(): return b_beeld('finale_ice_b1', 0, 34, vuurf=1)
def finale_ice_b2(): return b_beeld('finale_ice_b2', 0, 84, vuurf=3)
def finale_ice_b3(): return b_beeld('finale_ice_b3', 1, 240, gl=.35, vuurf=5)
def finale_ice_b4(): return b_beeld('finale_ice_b4', 1, 240, 20, gl=.5, stukken=[splinters(12, .8)])
def finale_ice_b5(): return b_beeld('finale_ice_b5', 1, 240, 34, gl=.6, stukken=[splinters(24, 1.)])
def finale_ice_b6(): return b_beeld('finale_ice_b6', 1, 240, 54, gl=.75, f=2, stukken=[splinters(44, 1.3)])
def finale_ice_b7(): return b_beeld('finale_ice_b7', 1, 0, 999, gl=1., f=4, kris=False, stukken=[lichtstoot, brokken(1., 1.)])
def finale_ice_b8(): return b_beeld('finale_ice_b8', 1, 0, 999, gl=1., f=6, kris=False, stukken=[brokken(1.55, 1.7)])


def gevallen(im, ij, k_, au, rg, lucht):
    """brokken van de wand die op het ijs en in de sneeuw zijn beland, met schaduw"""
    for x, y, g, h, soort in ((66, 58, 3.3, -.42, 'dolk'), (79, 65, 2.4, 2.75, 'brok'), (99, 56, 3.0, -.62, 'zuil'), (93, 67, 2.6, .12, 'stomp')):
        m = (np.hypot((KX[xx] - x - 2) / (g * 2.5), (yy - y - g * .95) / (g * .55)) < 1) & ((im == L) | (im >= rg) & (im < rg + 4)); im[m] = ij + 5; kristal(im, x, y, g, h, [ij, ij + 1, ij + 2, ij + 3], soort, k_, None, soort in ('dolk', 'zuil'))


def splinters(r_, g):
    """stukken die van de rand van het gat losraken en vallen"""
    def st(im, ij, k_, au, rg, lucht):
        r = np.random.default_rng(int(r_))
        for i in range(6): h = i * 1.05 + r.uniform(-.2, .2); q = r_ * r.uniform(1.0, 1.35); scherf(im, MID[0] + q * 1.2 * np.cos(h), min(MID[1] + q * np.sin(h) + 4, 50), g * r.uniform(3.5, 6.5), h + r.uniform(-.6, .6), [ij, ij + 1, ij + 2, ij + 3], k_, i)
    return st


def finale_ice_1():
    s, z, b = bouw('finale_ice_1', 1, 0, 999, gl=1., films=True, stukken=[gevallen]); s.film((64, 0, 168, 48), b, 9); s.deeltjes = (-14, 5, 2, 10, [KLEUR['ij'][1][0], KLEUR['ij'][1][1], KLEUR['ij'][1][2]]); return s


SCENES = [gym_ice, finale_ice_b1, finale_ice_b2, finale_ice_b3, finale_ice_b4, finale_ice_b5, finale_ice_b6, finale_ice_b7, finale_ice_b8, finale_ice_1]


def main():
    """voorstel: de rustige zaal en het kernbeeld, elk los en in het gevechtsscherm met een grote en een kleine Pokemon"""
    from finale_fire import gevecht
    v = Image.new('RGB', (1456, 4 * 358 + 454), (20, 24, 40)); d = ImageDraw.Draw(v); kl = (190, 230, 255); im = [Image.open(f'{HIER}/beeld/{n}_dag.png').convert('RGB') for n in ('gym_ice', 'finale_ice_1')]
    for i, (naam, a) in enumerate(zip(('ZAAL (rustig, gewone stand)', 'KERNBEELD (laatste Pokemon): wand open, noorderlicht, kristallen'), im)):
        for j, (tekst, b) in enumerate(((naam, a), ('in het gevecht, groot', gevecht(a, 'charizard', 'tyranitar')), ('in het gevecht, klein', gevecht(a, 'sandygast', 'growlithe')))):
            x, y = (4 + i * 728, 0) if j == 0 else (4 + i * 728, 358 * j); v.paste(b.resize((720, 336), 0), (x, y + 18)); d.text((x + 2, y + 4), tekst, fill=kl)
    for i, a in enumerate(im): v.paste(a.crop((112, 0, 232, 56)).resize((720, 336), 0), (4 + i * 728, 3 * 358 + 18)); d.text((6 + i * 728, 3 * 358 + 4), 'uitsnede 6x', fill=kl)
    oud = Image.open(HIER + '/beeld/finale_ice_1_oude_kristallen.png').convert('RGB'); y = 4 * 358
    for i, (n, a) in enumerate((('KRISTALLEN: oud, 6x', oud), ('KRISTALLEN: nieuw, 6x', im[1]))): v.paste(a.crop((56, 0, 176, 72)).resize((720, 432), 0), (4 + i * 728, y + 18)); d.text((6 + i * 728, y + 4), n, fill=kl)
    v.save(HIER + '/vel_ice_voorstel.png')


if __name__ == '__main__': main()
