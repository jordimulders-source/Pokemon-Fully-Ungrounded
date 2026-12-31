"""Ronde 6, groep gym_poison: de zaal van Siouxsie (Poison, Malos Aires). VOORSTEL: de rustige zaal en een kernbeeld van de finale.
De zaal is de oude stokerij van het gymgebouw: baksteen, een koperen ketel, open vaten met paars spul. Achterin een podium onder een spitsboog.
Finale (Jordi: "alsof je bij een goth concert bent, qua belichting op de achtergrond ... paarse mist, neonlichten, vonken"): het gordijn is open en het licht komt van het podium: bundels van achter het drumstel en uit de lampenbrug, neon langs de bogen, vonkenfonteinen en mist over de vloer.
Dezelfde vormen, maar opnieuw belicht: zaal() geeft de dingen, rustig = gewoon licht van linksboven, concert() belicht ze vanaf het podium.
Gebruik: python3 bouw.py gym_poison [scene]     daarna python3 gym_poison.py = vel_poison_voorstel.png"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
import gym as G
from gym import (Scene, Ding, Mat, W, H, L, FOE, ME, xx, yy, KX, F0, OOG, YH, grond, bol3, ei3, doos3, staaf3, draai3, veel, smin, schijf, dx_, op, podium3, schoon, afstand)

ZM, BX = 52., 1.35                                                               # achterwand, midden van de boog (beeldkolom 130)
RY = 3.62                                                                         # hoogte van het roosvenster
BB, BV, BT = 2.95, 1.35, 5.16                                                      # halve breedte, waar de boog begint te buigen, de punt


def spits(x, y, b=BB, v=BV, t=BT, y0=-1.):
    """afstand tot een spitsboog (binnen negatief): twee cirkelbogen die elkaar in de punt raken"""
    h = t - v; R = (b * b + h * h) / (2 * b); xa = np.abs(x); return np.maximum(np.where(y > v, np.hypot(xa + R - b, y - v) - R, xa - b), y0 - y)


def raam(x, y):
    """het raam achter het podium: twee lancetten en een roos. Geeft afstand tot de stenen spijlen (binnen negatief) en welk stuk glas"""
    la = np.minimum(spits(x + 1.30, y, 1.16, 1.25, 2.62), spits(x - 1.30, y, 1.16, 1.25, 2.62)); ro = np.hypot(x, y - RY) - 1.06; return np.minimum(la, ro), np.where(ro < la, 2, np.where(x < 0, 0, 1))


# ---------------------------------------------------------------- de dingen
def zaal(q, open_=0.):
    """q = kleurnummers voor de rustige stand; open_ = hoever het gordijn open is (0-1)"""
    k_, bs, st, cu, gr, sl, ko, me, vl = (q[a] for a in ('k_', 'bs', 'st', 'cu', 'gr', 'sl', 'ko', 'me', 'vl')); D = []
    def V(naam, f, c, r, mat, gr_=None, rand=True, werp=True): d = Ding(f, c, r, mat, rand=rand, groep=gr_, werp=werp); d.naam = naam; D.append(d)
    # vloer: brede versleten planken naar achteren toe, met koppen op verschillende plekken
    def vloer(p, n, li):
        x, z = p[0], p[2]; a = x / 2.35 + .5; i = np.floor(a).astype(int); u = np.abs(a - np.round(a)) * 2.35; px = z / F0; pz = z * z / F0 / OOG; k = np.full(len(x), -1); r = np.random.default_rng(5).random((64, 4)); i_ = i % 64
        kop = np.minimum(np.abs(z - (31 + 5 * r[i_, 0])), np.abs(z - (40 + 7 * r[i_, 1]))); t = np.where(r[i_, 2] > .62, vl + 1, L); k[:] = np.where(li < .56, vl + 2, t); k[(u < px * .62) | (kop < pz * .55)] = vl + 2; k[(li < .56) & ((u < px * .62) | (kop < pz * .55))] = vl + 3
        k[(u >= px * .62) & (u < px * 1.6) & (li >= .56) & (a - np.round(a) > 0) & (r[i_, 3] > .35)] = vl; zon = np.minimum(spits(x + 1.55 + (46 - z) * .16, (46 - z) * .55, .86, 2.4, 4.2, .25), spits(x - .55 + (46 - z) * .16, (46 - z) * .55, .86, 2.4, 4.2, .25)); m = (zon < 0) & (li >= .56) & (k != vl + 2); k[m] = vl
        return li, k
    V('vloer', lambda p: p[1] + 0., (0, -500, 45), 520, Mat(0, 1, tex=vloer), rand=False)
    # achterwand: pleister met plekken baksteen, twee blinde spitsbogen en de grote boog in het midden
    nis = lambda p: np.minimum(spits(p[0] + 9.6, p[1], 2.0, 2.3, 5.15, 1.5), spits(p[0] - 12.35, p[1], 1.9, 2.4, 5.2, 1.5))
    def muurtex(p, n, li):
        x, y = p[0], p[1]; k = np.full(len(li), -1); rij = np.floor(y / .62).astype(int); a = x / 1.5 + .5 * (rij % 2); st_ = np.floor(a).astype(int); h = np.sin(st_ * 12.9 + rij * 78.2) * 43758.5; h = h - np.floor(h); vv = p[2] / F0
        voeg = (np.abs(y / .62 - np.round(y / .62)) * .62 < vv * .55) | (np.abs(a - np.round(a)) * 1.5 < vv * .55); plek = np.sin(x * .55 + 1.1) * np.sin(y * 1.1 + x * .23) + .35 * np.sin(x * 1.7 + y) > -.05; f = np.abs(n[2]) > .8
        li = li + f * np.where(plek, (h > .66) * .13 - (h < .20) * .13, 0); return li - .20 * (f & plek & voeg), k
    def muur(p): return np.maximum(np.maximum(ZM - p[2] + .55 * (nis(p) < 0), p[2] - 55.), -spits(p[0] - BX, p[1])) * .8
    V('muur', muur, (0, 3, 53), 60, Mat(bs, 4, [.70, .54, .38], tex=muurtex), rand=False, werp=False)
    V('lijst', lambda p: np.maximum(np.abs(spits(p[0] - BX, p[1]) - .34) - .32, np.abs(p[2] - ZM) - .45) - .04, (BX, 3, ZM), 6, Mat(st, 4, [.74, .52, .34]), 700)
    for x, b, v, t in ((-9.6, 2.0, 2.3, 5.15), (12.35, 1.9, 2.4, 5.2)): V('nis', lambda p, x=x, b=b, v=v, t=t: np.maximum(np.abs(spits(p[0] - x, p[1], b, v, t, 1.5) - .16) - .17, np.abs(p[2] - ZM) - .26) - .03, (x, 3.2, ZM), 3.6, Mat(st, 4, [.74, .52, .34]), 701)
    V('plint', lambda p: np.maximum(doos3(p, (0, .3, ZM), (60, .42, .32), .1), -spits(p[0] - BX, p[1], BB + .4)), (0, .3, ZM), 60, Mat(st, 4, [.74, .52, .34]), 702, werp=False)
    def ruit(p, n, li):                                                            # matglas in de nissen: licht met een schuine glans
        e = np.where(p[0] < 0, p[0] + 9.6, p[0] - 12.35); k = np.where((e * .8 + p[1] + 20) % 2.4 < .9, me, me + 1); k[(np.abs(e) < .12) | (np.abs(p[1] - 2.9) < .10)] = k_; return li, k
    V('ruit', lambda p: np.maximum(np.abs(p[2] - ZM - .32) - .08, nis(p)), (0, 3, ZM), 60, Mat(me, 1, tex=ruit), rand=False, werp=False)
    # het raam: stenen spijlen, met glas erachter
    V('spijl', lambda p: np.maximum(np.maximum(.17 - raam(p[0] - BX, p[1])[0] - .17, spits(p[0] - BX, p[1], BB + .2)), np.abs(p[2] - 55.6) - .28) * .8, (BX, 3, 55.6), 6.5, Mat(st, 4, [.74, .52, .34]), 703, werp=False)
    V('glas', lambda p: np.maximum(56. - p[2], np.abs(p[0] - BX) - 5), (BX, 3, 56.2), 8, Mat(cu, 4), 703, rand=False, werp=False)
    # gordijn: twee helften met diepe plooien; open = naar de zijkant geschoven en opgebonden
    for e in (-1, 1):
        def doek(p, e=e):
            u = (p[0] - BX) * e; br = 3.3 * (1 - open_ * (.80 - .16 * np.clip((p[1] - 2.2) / 3, 0, 1) ** 2 + .10 * np.clip((1.9 - p[1]) / 1.9, 0, 1))); w = np.clip((3.3 - u) / np.maximum(br, .1), 0, 1.4); pl = .30 * np.sin(w * (11.2 + 3 * open_) + .5) + .10 * np.sin(w * 25.); return np.maximum(np.maximum(np.abs(p[2] - 53.7 - pl) - .10, (3.3 - br) - u), np.maximum(u - 3.4, spits(p[0] - BX, p[1], BB + .25))) * .42
        V('doek', doek, (BX + e * 1.8, 3, 53.7), 4.6, Mat(cu, 4, [.66, .50, .36], tex=lambda p, n, li: (li + .20, np.full(len(li), -1))), 704 + e, werp=False)
    # podium: houten bak met een metalen rand
    def bak(p, n, li): k = np.full(len(li), -1); f = np.abs(n[2]) > .7; a = np.abs((p[0] / 1.62 + 50) % 1 - .5); k[f & (a > .46) & (p[1] < .62)] = k_; return li, k
    V('podium', lambda p: doos3(p, (BX, .40, 51.5), (7.6, .42, 1.9), .07), (BX, .4, 51.5), 8, Mat(sl, 4, [.74, .52, .34], tex=bak), 710); V('podiumrand', lambda p: doos3(p, (BX, .82, 49.7), (7.7, .12, .16), .07), (BX, .8, 49.7), 7.9, Mat(me, 3, [.66, .42]), 711)
    # luidsprekers: twee kasten op elkaar, met ronde conussen
    def torens(x, z, hs, y0=.8, b=1.12):
        y = y0
        for j, h in enumerate(hs):
            c = (x, y + h / 2, z); rr = min(b, h / 2) * .74
            def tex(p, n, li, c=c, h=h, rr=rr): d = np.hypot(p[0] - c[0], p[1] - c[1]); f = n[2] < -.6; k = np.full(len(li), -1); k[f & (d < rr) & (d > rr * .84)] = me + 1; k[f & (d < rr * .84)] = k_; m = f & (d < rr * .84) & (d > rr * .36) & ((p[0] - c[0]) - (p[1] - c[1]) > rr * .25); k[m] = sl + 2; k[f & (d < rr * .36)] = sl + 1; k[f & (np.hypot(p[0] - c[0] + rr * .12, p[1] - c[1] - rr * .12) < rr * .14)] = me; return li, k
            V('kast', lambda p, c=c, h=h: doos3(p, c, (b, h / 2 - .03, .95), .10), c, 2.3, Mat(sl, 4, [.74, .52, .34], tex=tex), 720 + int(x * 3) * 4 + j); y += h
    torens(-3.55, 50.9, (2.2, 1.7)); torens(6.25, 50.9, (2.2, 1.7))
    # drumstel midden op het podium
    dz = 51.0
    def vel2(p, n, li): d = np.hypot(p[0] - BX, p[1] - 1.50); k = np.full(len(li), -1); m = (n[2] < -.8) & (d < .50); k[m] = me + (p[0][m] - BX - p[1][m] + 1.50 > .25); return li, k
    V('drum', lambda p: np.maximum(np.hypot(p[0] - BX, p[1] - 1.50) - .66, np.abs(p[2] - dz) - .5) - .04, (BX, 1.5, dz), 1.1, Mat(cu, 4, [.66, .46, .30], tex=vel2), 760)
    for e, x, y, r in ((0, -.48, 2.38, .36), (1, .48, 2.38, .36), (2, 1.28, 1.42, .48)): V('drum', lambda p, x=x, y=y, r=r: np.maximum(np.hypot(p[0] - BX - x, p[2] - dz) - r, np.abs(p[1] - y) - r * .62) - .04, (BX + x, y, dz), r * 1.4, Mat(cu, 4, [.66, .46, .30]), 761 + e)
    for x, y, r in ((-1.45, 2.72, .62), (1.50, 2.95, .62)):
        V('statief', lambda p, x=x, y=y: staaf3(p, (BX + x, .8, dz + .1), (BX + x, y, dz + .1), .06), (BX + x, 2, dz), 1.6, Mat(me + 1, 1), 765, rand=False); V('bekken', lambda p, x=x, y=y, r=r: ei3(p, (BX + x, y + (p[0] - BX - x) * .16 * np.sign(x), dz), (r, .09, r)) * .7, (BX + x, y, dz), r + .15, Mat(ko, 4, [.7, .5, .3]), 766)
    # vaten met paars spul dat over de rand loopt
    def vat(sx, sy, r, h, kl, id_, sd):
        g = grond(sx, sy); x, z = g[0], g[2]
        def tex(p, n, li):
            a = np.arctan2(p[0] - x, -(p[2] - z)); y = p[1] / h; k = np.full(len(li), -1); band = ((np.abs(y - .20) < .065) | (np.abs(y - .62) < .065)); t = np.where(li > .70, 0, np.where(li > .46, 1, 2)); k[band] = (me + t)[band]; return li, k
        V('vat', lambda p: draai3(p, (x, 0, z), [(a * r, b * h) for a, b in ((0, 0), (.95, 0), (1., .05), (1., .12), (1.04, .15), (1.04, .25), (1., .28), (1., .54), (1.04, .57), (1.04, .67), (1., .70), (1., .94), (1.07, .96), (1.07, 1.02), (.92, 1.02), (.90, .90), (0, .90))]), (x, h / 2, z), np.hypot(r, h / 2) * 1.12, Mat(kl, 4, [.74, .52, .34], tex=tex), 780 + id_)
        def slijm(p):
            a = np.arctan2(p[0] - x, -(p[2] - z)); rr = np.hypot(p[0] - x, p[2] - z); lang = h * (.07 + sum(l_ * np.exp(-((a - a0) / b_) ** 4) for a0, l_, b_ in ((-1.25 + sd * .1, .20, .20), (-.62 + sd * .1, .44, .17), (-.10 + sd * .1, .15, .15), (.38 + sd * .1, .33, .19), (.95 + sd * .1, .12, .17), (1.4, .26, .2)))); top_ = np.maximum(np.abs(p[1] - h * .985) - .17, rr - r * 1.05); loop = np.maximum(np.maximum(np.abs(rr - r * 1.07) - .13, p[1] - h * 1.03), h * 1.0 - lang - p[1]); return smin(top_, loop, .12) * .6
        def glad_(p, n, li):
            bo = (p[1] > h * .99) & (n[1] > .12); u, w = (p[0] - x) / r, (p[2] - z) / r; li = np.where(bo, .92, li)
            return np.where(bo & (np.hypot(u, w) > .93) & (u > .1), .62, li), np.full(len(li), -1)
        V('slijm', slijm, (x, h * .8, z), np.hypot(r * 1.25, h * .6), Mat(q['pa'], 4, [.72, .50, .32], tex=glad_), 790 + id_)
    vat(23, 80, 1.95, 3.5, gr, 0, .6); vat(226, 52.4, 2.0, 3.0, gr, 1, 2.2)
    # koperen ketel met een zwanenhals die de muur in gaat
    g = grond(64, 58.5); x, z = g[0], g[2]
    V('ketel', lambda p: draai3(p, (x, 0, z), [(0, 0), (1.45, 0), (1.55, .25), (1.55, 1.1), (1.72, 1.5), (1.70, 2.1), (1.30, 2.7), (.72, 3.05), (.46, 3.5), (.40, 4.1), (0, 4.1)]), (x, 2, z), 2.9, Mat(ko, 4, [.72, .50, .32], glans=.7, tex=lambda p, n, li: (li, np.where((np.abs(p[1] - 1.28) < .11), ko + 3, -1))), 800)
    V('hals', lambda p: np.minimum(staaf3(p, (x, 4.0, z), (x + .25, 4.75, z + .3), .40, .34), np.minimum(staaf3(p, (x + .25, 4.75, z + .3), (x + 1.3, 5.0, z + 1.2), .34, .30), staaf3(p, (x + 1.3, 5.0, z + 1.2), (x + 2.6, 4.1, 52.5), .30, .26))), (x + 1.2, 4.6, z + 2), 4, Mat(ko, 4, [.72, .50, .32]), 800)
    # lichtbrug met lampen, vlak boven alles
    bz, by = 47., 6.12
    def brug(p): zz = np.abs(((p[0] / 1.5 + 50) % 1) - .5) * 2; d = np.minimum(np.hypot(p[1] - by - .42, p[2] - bz) - .10, np.hypot(p[1] - by + .28, p[2] - bz) - .10); return np.minimum(d, np.maximum(np.abs(p[1] - by + .28 - zz * .70) * .72 - .055, np.abs(p[2] - bz) - .06))
    V('brug', brug, (0, by, bz), 40, Mat(me, 3, [.60, .36]), 810, werp=False)
    for i, sx in enumerate((14, 42, 72, 100, 160, 196, 222)):
        x0 = (sx - 120) * bz / F0; dr = np.array([(BX - x0) * .05 + (-.35 if sx < 120 else .35), -1., -.35]); dr /= np.linalg.norm(dr); a, b = np.array([x0, by - .55, bz - .2]), np.array([x0, by - .55, bz - .2]) + dr * 1.0
        def kap(p, a=a, dr=dr): w = [p[j] - a[j] for j in range(3)]; t = sum(w[j] * dr[j] for j in range(3)); rr = np.sqrt(np.maximum(sum(w[j] ** 2 for j in range(3)) - t * t, 0)); return np.maximum(rr - (.34 + .16 * np.clip(t, 0, 1)), np.maximum(-t, t - 1.0)) * .85
        V('lamp', kap, (a + b) / 2, 1.0, Mat(sl, 4, [.74, .52, .34]), 820 + i, werp=False); D[-1].mond = (b, dr)
    return D


GR = ((218, 216, 234), (164, 160, 190), (120, 114, 146), (86, 80, 112), (64, 44, 98), (46, 36, 62))       # een grijze reeks voor metaal, steen en luidsprekers


def kleuren(s):
    """rustige zaal: grijs daglicht, stoffige baksteen, koper en paars spul"""
    K = lambda *r: s.k(list(r), list(r), list(r)); D = (74, 44, 78)
    return dict(k_=K((38, 26, 48)), bs=K((204, 138, 126), (162, 98, 106), (114, 64, 92), D), st=K(*GR[:4]), cu=K((156, 88, 184), (114, 58, 146), GR[4], GR[5]), vl=K((214, 186, 178), (142, 112, 134), (98, 70, 104), D),
                sl=K(*GR[2:]), me=K(*GR[:3]), ko=K((255, 214, 160), (226, 150, 96), (176, 98, 74), D), gr=K((200, 228, 138), (142, 190, 102), (90, 142, 94), (60, 94, 84)), pa=K((242, 200, 255), (204, 132, 242), (156, 88, 184), (114, 58, 146)))


def gym_poison():
    s = Scene('gym_poison'); s.zacht = True; q = kleuren(s); d3 = lambda c: (c,) * 3; s.schaduw = [(82, 62, 92)] * 3
    s.helling = [(y,) + d3(c) for y, c in ((0, (124, 92, 116)), (47, (124, 92, 116)), (64, (148, 116, 140)), (111, (164, 132, 156)))]
    s.img[:] = L; D = zaal(q); G.kleurin(s, D, q['k_'], n=3)
    def top_(s, f, X, Y): riser(s, f, X, Y, (q['sl'], q['sl'] + 1, q['sl'] + 2, q['me']))
    for x, y, a in BELLEN: bel(s.img, x, y, a, q['pa'] + 2, q['pa'] + 1, q['pa'], q['me'])
    for pt in (FOE, ME): podium3(s, pt, top_, [q['me'], q['me'], q['sl'] + 1, q['sl'] + 2, q['sl'] + 3], q['vl'] + 3, 4)
    A = lambda a, *i: [q[a] + j for j in i]; k = [q['k_']]; g6 = A('me', 0, 1, 2) + A('sl', 1, 2, 3); s.img = gelijk(s)
    s.paletten = [gelijk(s, p) for p in (k + g6 + A('vl', 0, 1, 2, 3) + A('ko', 0, 1, 2), k + g6 + A('cu', 0, 1) + A('ko', 0, 1, 2) + A('bs', 1, 2), k + g6[:5] + A('bs', 0, 1, 2, 3) + A('pa', 0, 1, 2, 3), k + A('pa', 0, 1, 2, 3) + A('gr', 0, 1, 2, 3) + g6[:3] + A('vl', 1, 2))]
    s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.banden = [(0, 0, 0)]; return s


BELLEN = ((14, 40, 4), (31, 41, 3), (223, 27, 3))                                # midden, lijn van de voet, straal


def bel(im, x, y, a, donker, midden, licht, glans):
    """halfronde bel die uit het slijm opbolt: donkere omtrek, schaduwkant rechts, glansje linksboven"""
    d = np.hypot(dx_(x), yy - y); boven = yy <= y; im[(d < a + .6) & boven] = donker; b = (d < a - .4) & boven; im[b] = midden; im[b & (dx_(x) + .7 * (yy - y) < -.1 * a)] = licht
    im[int(y - a * .55), int(x - a * .4)] = glans; im[(np.abs(yy - y - 1) < .5) & (np.abs(dx_(x)) < a - .4)] = midden


def gelijk(s, p=None):
    """kleuren met dezelfde waarde krijgen het nummer van de eerste"""
    eerst = {}; lut = np.array([i if i == 0 else eerst.setdefault(tuple(c[0]), i) for i, c in enumerate(s.kleur)]); return lut[s.img] if p is None else sorted({int(lut[i]) for i in p})


def riser(s, f, X, Y, c):
    """rond podiumdeel van zwart geverfde planken in perspectief, met een metalen rand"""
    z = F0 * OOG / (yy + .5 - YH); a = (KX + .5 - 120) * z / F0 / 1.25 + .3; i = np.floor(a + 50).astype(int); u = np.abs(a - np.round(a)) * 1.25; m = f < .88; s.img[m] = np.where((i * 7) % 5 < 2, c[0], c[1])[m]
    kop = np.abs(z - (33 + (i * 5) % 7 * 1.6)) < z * z / F0 / OOG * .5; s.img[m & ((u < z / F0 * .55) | kop)] = c[2]; s.img[(f >= .88) & (f < .94)] = c[2]


# ---------------------------------------------------------------- de finale: het licht komt van het podium
def ramp(s):
    """k_ zwart, v paars (6), m roze (4), g groen (4), f vonken (3), w bijna wit"""
    K = lambda *r: s.k(list(r), list(r), list(r)); q = {}
    q['k_'] = K((10, 6, 20)); q['v'] = K((26, 13, 46), (50, 23, 82), (88, 38, 138), (138, 62, 196), (198, 116, 240), (246, 206, 255)); q['m'] = K((92, 22, 92), (166, 36, 124), (244, 84, 168), (255, 176, 220))
    q['g'] = K((18, 48, 56), (28, 100, 76), (84, 186, 86), (204, 250, 146)); q['f'] = K((255, 232, 140), (255, 150, 62), (190, 66, 72)); q['w'] = K((255, 252, 255)); return q


def vlok(u, v, seed):
    """zachte ruis (0-1) op willekeurige coordinaten"""
    r = np.random.default_rng(seed).random((64, 64)); i, j = np.floor(u).astype(int), np.floor(v).astype(int); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); g_ = lambda i, j: r[i % 64, j % 64]
    return (g_(i, j) * (1 - a) + g_(i + 1, j) * a) * (1 - b) + (g_(i, j + 1) * (1 - a) + g_(i + 1, j + 1) * a) * b


def bundel(x0, y0, x1, y1, b0, b1, seed, uit=.35):
    """brede lichtbundel van (x0, y0) naar (x1, y1), halve breedte b0 -> b1. Geeft 0-3: de rand golft en breekt, nevel trekt er in lange slierten doorheen"""
    X, Y = xx - x0, yy - y0; l_ = np.hypot(x1 - x0, y1 - y0); a, b = (x1 - x0) / l_, (y1 - y0) / l_; d = (X * a + Y * b) / l_; e = (Y * a - X * b) / (b0 + (b1 - b0) * np.clip(d, 0, 2))
    n = vlok(e * 1.9 + 9, d * l_ / 30 + 3, seed) - .5; f = 1.18 - np.abs(e + .22 * (vlok(d * l_ / 15, e * 0 + 1.5, seed + 1) - .5)) ** 1.6 + .62 * n * np.clip(d * 3, 0, 1) - uit * np.clip(d, 0, 2) ** 1.5
    return np.where((d < 0) | (np.abs(e) > 1.5), 0, (f > .22).astype(int) + (f > .56) + (f > .92))


def fontein(im, q, x, y, h, seed, n=11):
    """vonkenfontein: heldere straal uit een spuitstuk, bogen die omhoog en opzij vallen; lange strepen bij de bron, puntjes aan het eind"""
    r = np.random.default_rng(seed); g, o, d, w = q['f'], q['f'] + 1, q['f'] + 2, q['w']; vrij = np.ones((H, W), bool)
    def lijn(vx, vy, t0, t1, c):
        pts = []
        for t in np.linspace(t0, t1, 60):
            px, py = int(round(x + vx * t)), int(round(y - vy * t + h * 2.6 * t * t))
            if 0 <= py < H and (not pts or (py, px) != pts[-1]): pts.append((py, px))
        k = 1
        while k < len(pts) - 1:                                                     # geen haakjes: schuine streepjes
            if abs(pts[k - 1][0] - pts[k + 1][0]) == 1 and abs(pts[k - 1][1] - pts[k + 1][1]) == 1: pts.pop(k)
            else: k += 1
        if t0 > .25 and any(not vrij[max(a - 1, 0):a + 2, [(b + e) % W for e in (-1, 0, 1)]].all() for a, b in pts): return
        for a, b in pts: im[a, b % W] = c
        for a, b in pts: vrij[a, b % W] = False
    ban = [(i + .5) / n * 2 - 1 + r.uniform(-.04, .04) for i in range(n)]; ban = [a for a in ban if abs(a) > .16]; ban = [(a * h * .86, h * 3.1 * (1 - .30 * abs(a)) * r.uniform(.88, 1.04), r.uniform(-.05, .05), a) for a in ban]
    for vx, vy, j, a in ban[::2]: lijn(vx, vy, .12, .44 + j, g)
    for vx, vy, j, a in ban[1::2]: lijn(vx, vy, .30 + j, .52 + j, o)
    for vx, vy, j, a in ban: lijn(vx, vy, .62 + j, .74 + j, o); lijn(vx, vy, .87 + j, .885 + j, d)
    for vx, vy, j, a in ban[::2]: lijn(vx, vy, 1.0 + j, 1.0 + j, d)
    for k in range(int(h * .42)):                                                   # de straal zelf: smal, onderin het heetst
        px, py = int(x), int(y) - k; im[py, px] = w if k < h * .30 else g
        if k < h * .20: im[py, [px - 1, px + 1]] = g
        if k < h * .08: im[py, [px - 1, px + 1]] = w; im[py, [px - 2, px + 2]] = o
    im[int(y) + 1:int(y) + 3, int(x) - 2:int(x) + 3] = q['k_']; im[int(y) + 1, int(x) - 1:int(x) + 2] = q['v'] + 3


def sliert(im, q, pts, c, seed, m, krul=(), rand=1.6):
    """een lange lage mistsliert: pts = (x, bovenkant, dikte). Lichte bovenrand, brede egale kern in tint c, onderkant die in lange strepen in de vloer oplost.
    krul = (x, y, straal, kant): waar de mist tegen iets aan komt, rolt hij om"""
    v = q['v']; P = np.array(pts, float); xs = xx[0].astype(float); t = np.clip((np.searchsorted(P[:, 0], xs, 'right') - 1), 0, len(P) - 2); u = np.clip((xs - P[t, 0]) / (P[t + 1, 0] - P[t, 0]), 0, 1); u = u * u * (3 - 2 * u)
    top = P[t, 1] * (1 - u) + P[t + 1, 1] * u + 3.4 * (vlok(xs / 21., xs * 0 + 2, seed) - .5) + 1.0 * (vlok(xs / 7., xs * 0 + 6, seed + 9) - .5); dik = P[t, 2] * (1 - u) + P[t + 1, 2] * u; dik *= .72 + .75 * vlok(xs / 15., xs * 0 + 8, seed + 5); dik[(xs < P[0, 0]) | (xs > P[-1, 0])] = 0
    w = (yy + .5 - top) / np.maximum(dik, .1); n = vlok(xx / 17. + 3, yy / 1.5 + 5, seed + 1); g_ = vlok(xx / 26., yy * 0 + 4, seed + 2) - .5; binnen = (w >= 0) & (w < 1) & (dik > .8) & m
    kern = binnen & (w < .52 + .22 * g_); onder_ = binnen & ~kern & (n > .12 + (w - .50) / .62); ra = binnen & (yy + .5 - top < rand) & (dik > 2.5) & (vlok(xx / 13., yy * 0 + 7, seed + 3) > .26)
    im[onder_] = v + c - 1; im[kern] = v + c; im[ra] = v + c + 1
    for x, y, r_, k in krul:
        X, Y = dx_(x) * k, yy - y; d = np.hypot(X, Y); gat = np.hypot(X + r_ * .30, Y - r_ * .12) < r_ * .52; open_ = (X < -r_ * .05) & (Y > -r_ * .25) & (Y < r_ * .62)      # k = de kant waar het voorwerp staat; de krul slaat er vandaan om en blijft open
        s_ = (d < r_) & ~gat & ~open_ & m; im[s_] = v + c; im[s_ & (d > r_ - 1.4) & (Y < r_ * .2)] = v + c + 1
        voet = (np.abs(X - r_ * .1) < r_ * (1.15 + .9 * np.clip(Y / r_, 0, 1))) & (X > -r_ * (.2 + .7 * np.clip(Y / r_ - .55, 0, 1))) & (Y > r_ * .55) & (Y < r_ * 1.25) & m & (im < v + c); im[voet] = v + c


def roze(im, q, x, y, a, h, m):
    """roze gloed van het podium op de mist: alleen de tint verandert, de vorm blijft"""
    v = q['v']; b = m & ((dx_(x) / a) ** 2 + ((yy - y) / h) ** 2 + .5 * (vlok(xx / 9., yy / 2.4, 4) - .5) < 1) & (im >= v + 2) & (im <= v + 5); im[b] = (q['m'] + np.clip(im - v - 2, 0, 2))[b]


def concert(naam='finale_poison'):
    s = Scene(naam); s.zacht = True; q = ramp(s); d3 = lambda c: (c,) * 3; s.schaduw = [(14, 8, 28)] * 3; s.helling = [(0,) + d3((20, 10, 36)), (111,) + d3((26, 13, 46))]; s.img[:] = q['v']; v, mz, g = q['v'], q['m'], q['g']
    h_ = Scene('hulp'); q0 = kleuren(h_); D = zaal(q0, 1.); lum = np.array([np.dot(c[0], (.3, .5, .2)) / 255 for c in h_.kleur]); lum[0] = .52
    idn, p, n, t = G.reken(D, kaal=True); naam_ = np.array([d.naam for d in D] + ['niets'])[idn]; alb = np.full((H, W), .5); is_ = lambda *a: np.isin(naam_, a)
    for i, d in enumerate(D):                                                      # eigen helderheid van het materiaal, zonder schaduw
        m = idn == i
        if not m.any(): continue
        li = np.full(m.sum(), .62); k = np.full(m.sum(), -1)
        if d.mat.tex: r_ = d.mat.tex(p[:, m], n[:, m], li.copy()); li, k = r_ if isinstance(r_, tuple) else (r_, k)
        if d.naam == 'vloer': naad = np.zeros((H, W), bool); naad[m] = k == q0['vl'] + 2
        alb[m] = np.where(k >= 0, lum[np.maximum(k, 0)], lum[d.mat.k + (1 if d.mat.n > 1 else 0)] * (1 + 1.5 * (li - .62)))
    ao = np.ones((H, W)); P = p.reshape(3, -1); N = n.reshape(3, -1)
    for a, w in ((.25, .34), (.7, .30), (1.6, .22)): ao -= (w * np.clip(1 - afstand(D, P + N * a) / a, 0, 1)).reshape(H, W)
    def lamp(c, sterk, ver, wrap=.12):
        u = np.array(c, float)[:, None, None] - p; d = np.sqrt((u ** 2).sum(0)); return sterk * np.clip(((n * u).sum(0) / np.maximum(d, .01) + wrap) / (1 + wrap), 0, 1) / (1 + (d / ver) ** 2)
    vi = (lamp((BX, 2.2, 49.), 1.0, 4.2) + .07) * (.4 + .9 * alb) * np.clip(ao, .25, 1)
    im = v + (vi > .13) + (vi > .34) + (vi > .62); im[is_('muur', 'plint', 'vloer', 'ruit', 'lijst', 'nis', 'kast', 'lamp', 'brug')] = np.minimum(im, v + 1)[is_('muur', 'plint', 'vloer', 'ruit', 'lijst', 'nis', 'kast', 'lamp', 'brug')]; im = schoon(im, np.ones((H, W), bool), 6, 3)
    voeg = (alb < .40) & is_('muur'); im[voeg & (im > v)] = v; im[is_('brug')] = v + 1
    # het raam: het glas gloeit rond de lampen achter het drumstel
    X, Y = p[0] - BX, p[1]; w_, stuk = raam(X, Y); gl = is_('glas'); bron = np.hypot((xx - 130) / 1.15, yy - 36); im[gl] = (v + (bron < 26) + (bron < 20) + (bron < 16) + (bron < 12) + (bron < 8))[gl]; im[gl & (np.abs(np.abs(X) - 1.30) < .07)] = v + 1; im[is_('spijl')] = np.where(bron < 17, v + 1, v)[is_('spijl')]
    im[is_('doek')] = np.minimum(im, v + 2)[is_('doek')]
    # neon: gloed op de muur eromheen, dan de buis met een lichte kern
    fb = spits(X, Y) - .36; wand = is_('muur', 'lijst', 'doek', 'spijl', 'plint') | (is_('kast') & (n[2] < -.6)); gb = np.exp(-np.abs(fb) / .62) * (Y > .8); m = wand & (yy > 5); im[m & (gb > .20)] = mz; im[m & (gb > .46)] = mz + 1
    for x_, b, v_, tt in ((-9.6, 2.0, 2.3, 5.15), (12.35, 1.9, 2.4, 5.2)):
        f = spits(p[0] - x_, Y, b, v_, tt, 1.5) - .16; gn = np.exp(-np.abs(f) / .75); m = is_('muur', 'nis', 'plint') & (np.abs(p[0] - x_) < 5) & (yy > 5); im[m & (gn > .22)] = g; im[m & (gn > .55)] = g + 1; m = is_('nis') & (yy > 5); im[m & (np.abs(f) < .20)] = g + 2; im[m & (np.abs(f) < .085)] = g + 3
        m = is_('ruit') & (np.abs(p[0] - x_) < 4); im[m] = np.where(gn > .42, g + 1, g)[m]; im[m & (alb < .3)] = v
    m = (is_('lijst')) & (Y > .9) & (yy > 5); im[m & (np.abs(fb) < .24)] = mz + 2; im[m & (np.abs(fb) < .085)] = mz + 3
    # omtrek: alles wat ervoor staat is een zwart silhouet met een lichtrand naar het podium toe
    gp = np.array([d.groep if d.groep is not None else i for i, d in enumerate(D)] + [-1])[idn]; dingen = ('kast', 'drum', 'bekken', 'statief', 'ketel', 'hals', 'vat', 'slijm', 'lamp', 'podiumrand')
    vat_ = {0: 23, 1: 226}
    for i, d in enumerate(D):                                                      # ronde dingen: het licht loopt met de ronding mee en blijft smal
        if d.naam not in ('vat', 'slijm', 'ketel', 'hals', 'drum', 'kast'): continue
        m = idn == i; e = 1. if G.naarscherm(*d.c)[0] < 130 else -1.; c = (n * np.array([.90 * e, .16, -.30])[:, None, None]).sum(0); tg_ = np.clip(n[0] * e, 0, 1)
        if d.naam == 'kast': im[m] = np.where(n[0] * e > .5, v + 2, v)[m]; continue
        lv = (tg_ > .34).astype(int) + (tg_ > .74) + (tg_ > .91)
        if d.naam == 'vat': lv += (alb > .55) & (tg_ > .34); lv = np.minimum(lv, 3)
        if d.naam == 'slijm': lv = np.where(n[1] > .6, 3 + ((p[0] - d.c[0]) * e > .4), np.minimum(lv + 1, 4))
        if d.naam == 'drum': lv = np.minimum(lv, 1) * 0
        if d.naam in ('vat', 'slijm') and G.naarscherm(*d.c)[0] > 130: lv = np.where((d.naam == 'slijm') & (n[1] > .6), 2, 0)         # rechts: rustig silhouet achter de fontein
        im[m] = (v + lv)[m]
    im = schoon(im, is_('vat', 'slijm', 'ketel', 'hals'), 9, 3)
    for x, y, a in BELLEN[:2]: bel(im, x, y, a, v + 2, v + 3, v + 4, v + 5)
    for d in D:                                                                     # de conussen vangen een sikkel licht
        if d.naam != 'kast': continue
        c = d.c; m = (idn == D.index(d)) & (n[2] < -.6); d_ = np.hypot(p[0] - c[0], Y - c[1]); rr = .82 if c[1] < 2.5 else .63; e = (BX - c[0]) / abs(BX - c[0]); zij = (p[0] - c[0]) * e + (Y - c[1]) * .4; im[m & (np.abs(d_ - rr) < .09)] = np.where(zij > .1, v + 3, v + 1)[m & (np.abs(d_ - rr) < .09)]; im[m & (d_ < rr * .72) & (zij < -rr * .15)] = v + 1; im[m & (d_ < rr * .30)] = v + 1
    # bundels: vanachter het drumstel omhoog de zaal in, en uit de lampenbrug naar de vloer
    lampen = [d for d in D if d.naam == 'lamp']; mond = [tuple(G.naarscherm(*d.mond[0])) for d in lampen]; achter = ~is_('drum', 'bekken', 'statief', 'ketel', 'hals', 'vat', 'slijm', 'lamp', 'podiumrand'); val = achter & ~(is_('brug'))
    def schijn(b, c, m):                                                            # licht erbij: het donker wordt lichter, maar wat eronder zit blijft leesbaar
        n_ = {v: 6, mz: 4, g: 4}[c]; bas = np.where(im == q['k_'], -1, np.where(im < v + 6, im - v, np.where(im < mz + 4, im - mz + 1, im - g + 1))); nw = np.clip(np.minimum(bas, 3) + b - (1 if c != v else 0), 0, {v: 4, mz: 2, g: 2}[c]); neon = ((im == mz + 2) | (im == mz + 3) | (im == g + 2) | (im == g + 3)); m = m & (b > 0) & ~neon; im[m] = (c + nw)[m]
    BU = [(v, 128, 38, -14, -8, 2, 17, 5, .30), (v, 132, 38, 262, -10, 2, 17, 6, .30), (mz, 129, 37, 70, -20, 1.5, 9, 7, .25), (mz, 131, 37, 192, -20, 1.5, 9, 8, .25)]
    for c, x0, y0, x1, y1, b0, b1, sd, u in BU: schijn(bundel(x0, y0, x1, y1, b0, b1, sd, u), c, achter)
    VAL = [(2, g, 112, 72, 2.5, 13, 21), (6, v, 200, 74, 2.5, 13, 22), (0, v, 46, 78, 2.5, 13, 23)]
    for i, c, x1, y1, b0, b1, sd in VAL: schijn(bundel(mond[i][0], mond[i][1], x1, y1, b0, b1, sd, .16), c, val & (yy > mond[i][1]))
    t_ = t; hard = (im == mz + 2) | (im == mz + 3) | (im == g + 2) | (im == g + 3) | is_('ruit', 'glas', 'spijl', 'brug'); im = schoon(im, achter & ~hard, 7, 3)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        g2, d2 = np.roll(gp, (dy, dx), (0, 1)), np.roll(t_, (dy, dx), (0, 1)); los = np.isin(np.roll(naam_, (dy, dx), (0, 1)), dingen); e = (g2 != gp) & (d2 < t_ - .05) & los; e[0 if dy == 1 else -1] &= dy == 0; im[e] = q['k_']
    for dx, dy in ((1, 0), (-1, 0), (0, 1)):
        g2, d2 = np.roll(gp, (dy, dx), (0, 1)), np.roll(t_, (dy, dx), (0, 1)); e = (g2 != gp) & (d2 > t_ + .25) & is_(*dingen) & ~is_('podiumrand'); e[0] = False; naar = (np.sign(130 - xx) * -dx > 0) & (np.abs(xx - 130) > 3) | (dy == 1); e &= ~(is_('vat', 'slijm') & (xx > 130) & (yy > 27)); im[e & naar] = v + (4 if dy == 0 else 3)
    im[is_('podiumrand')] = np.where(np.abs(xx - 130) < 26, mz + 1, v + 2)[is_('podiumrand')]
    roos(im, q, 130, int(round(G.naarscherm(BX, RY, 56.2)[1])))
    for i, (x, y) in enumerate(mond): x, y = int(round(x)), int(round(y)); c = {2: g + 3}.get(i, v + 5); im[y - 1:y + 1, [(x + e) % W for e in range(-2, 3)]] = c; im[y, [(x + e) % W for e in range(-1, 2)]] = q['w']
    s.img = im
    # mist: van achter naar voren, om vaten en platforms heen
    plat = schijf(FOE) < 1.0; plat |= np.roll(plat, 8, 0) | np.roll(plat, 4, 0); af = np.hypot((xx - 130) / 95, (yy - 46) / 44); licht = np.clip(1.0 - af, 0, 1) ** .9 * .95; ketel = is_('ketel', 'hals'); alles = np.ones((H, W), bool); vl0 = is_('vat', 'slijm') & (xx < 60); vast = ~ketel & ~vl0
    # de vloer: donkere planken, naar het podium toe net iets lichter; de naden blijven leesbaar
    vl = is_('vloer'); gl_ = licht + .16 * (vlok(xx / 19., yy / 3.5, 12) - .5); im[vl] = np.where(gl_ > .30, v + 1, v)[vl]; im[vl & naad] = np.where(gl_ > .30, v, q['k_'])[vl & naad]
    achtr = vl & ~ketel & ~vl0; sliert(im, q, [(76, 56, 0), (88, 53.5, 5), (118, 52.5, 8), (150, 52, 6), (190, 52, 5), (222, 54, 6), (255, 53, 7)], 3, 31, achtr); roze(im, q, 131, 53, 25, 7, vl)
    for x, y, h, sd in ((101, 42, 30, 3), (159, 42, 30, 4), (222, 52, 28, 8)): fontein(im, q, x, y, h, sd)
    def top_(s, f, X, Y):
        riser(s, f, X, Y, (v + 1, v + 1, v)); m = (f < .88) & (s.img == v + 1); s.img[m & (bundel(122, 34, 196, 76, 10, 20, 31, .1) > 1)] = v + 2; rg = (f >= .88) & (f < .97); s.img[rg] = np.where(Y < -.45, v + 5, np.where(Y < .2, v + 4, v + 2))[rg]
    for pt in (FOE, ME): podium3(s, pt, top_, [v + 3, v + 2, v + 1, v, v], v, 4)
    me_ = schijf(ME) > 1.0; top_foe = schijf(FOE) < 1.0; vrij = me_ & ~top_foe
    sliert(s.img, q, [(60, 72.5, 0), (70, 69.5, 6), (80, 67.5, 9), (100, 66, 9), (116, 67, 6), (124, 72, 0)], 2, 33, vrij & ~is_('ketel', 'hals'), [(109, 62.5, 6.2, 1)])
    sliert(s.img, q, [(-9, 84, 6), (16, 81.5, 10), (40, 82, 10), (60, 86, 6), (78, 91, 0)], 2, 35, vrij, [(51, 78, 5.6, -1)])
    sliert(s.img, q, [(78, 91, 0), (100, 86, 7), (126, 79.5, 11), (165, 81.5, 11), (205, 80, 10), (236, 78, 9), (265, 80, 8)], 2, 37, vrij, ())
    sliert(s.img, q, [(112, 108, 0), (138, 102, 7), (172, 99.5, 11), (210, 101, 11), (262, 98, 12)], 1, 39, vrij, (), 1.9)
    s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.banden = [(0, 0, 0)]; return s


def roos(im, q, x, y):
    """roosvenster: acht bladen om een hart, in een stenen ring"""
    X, Y = np.abs(xx - x), np.abs(yy - y); d = np.hypot(X, Y); a = np.arctan2(Y, X); v = q['v']; b = np.abs(((a / (np.pi / 4)) + .5) % 1 - .5) * np.pi / 4 * d      # afstand tot de as van het dichtstbijzijnde blad
    im[d < 9.2] = q['k_']; im[(d < 8.4) & (d > 7.4)] = v + 2; blad = (d > 3) & (d < 7.3) & (b < .5 + .28 * d * .8); im[blad] = v + 4; im[blad & (d > 5.4)] = q['m'] + 2; im[blad & (b < .6) & (d < 6)] = v + 5; im[d < 2.3] = q['m'] + 3; im[d < 1.2] = q['w']


def finale_poison(): return concert()


SCENES = [gym_poison, finale_poison]


def main():
    """vel_poison_voorstel.png: de finale in ronde 1, 2 (mappen ronde1_poison, ronde2_poison) en 3 naast elkaar, los en in het nagebootste gevechtsscherm, uitsnedes op 6x en de lat van reeks 2"""
    from PIL import Image, ImageDraw, ImageFont
    P = HIER + '/../../../../graphics/pokemon/'; ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
    def spr(p): i = Image.open(P + p); a = np.asarray(i)[:64, :64]; pal = np.array(i.getpalette()[:48]).reshape(-1, 3); return Image.fromarray(np.dstack([pal[a % 16], np.where(a % 16, 255, 0)]).astype(np.uint8))
    def lees(n, map_='beeld'): return Image.open(f'{HIER}/{map_}/{n}_dag.png').convert('RGB')
    def scherm(n, foe, map_='beeld'):
        c = lees(n, map_); d = ImageDraw.Draw(c); f, ik = spr(foe), spr('blastoise/back.png'); c.paste(f, (144, 6), f); c.paste(ik, (32, 50), ik)
        for x0, y0, x1, y1 in ((0, 15, 116, 36), (128, 77, 240, 102)): d.rectangle((x0, y0, x1, y1), (40, 42, 56), (222, 226, 232))
        return c
    R1, R2 = 'ronde1_poison', 'ronde2_poison'; rij = []
    F = 'finale_poison'; B = 'buzzquito/anim_front.png'; rs = ((R1, 'ronde 1'), (R2, 'ronde 2'), ('beeld', 'ronde 3'))
    v = Image.new('RGB', (3 * 736 + 16, 3 * 376 + 374), (24, 24, 32)); d = ImageDraw.Draw(v); y = 0
    def zet(rij_, y):
        for i, (t, im) in enumerate(rij_): d.text((8 + i * 736, y + 6), t, (240, 240, 240), ft); v.paste(im.crop((0, 0, 240, 112)).resize((720, 336), 0), (8 + i * 736, y + 34))
    zet([('Finale: ' + t, lees(F, k)) for k, t in rs], 0); zet([('In het gevechtsscherm: ' + t, scherm(F, B, k)) for k, t in rs], 376)
    f = lees(F)
    for i, (t, x0, y0) in enumerate((('Ronde 3, 6x: mist links', 40, 50), ('Mist langs het platform', 96, 56), ('Mist vooraan', 156, 56), ('Rechtervat en fontein', 160, 4))): d.text((8 + i * 488, 752 + 6), t, (240, 240, 240), ft); v.paste(f.crop((x0, y0, x0 + 80, y0 + 56)).resize((480, 336), 0), (8 + i * 488, 752 + 34))
    zet([('Rustige zaal (ongewijzigd sinds ronde 2)', lees('gym_poison')), ('Rustige zaal in het gevechtsscherm', scherm('gym_poison', 'hoatoxin/anim_front.png')), ('De lat: The Stargazer', lees('kratergrot_2'))], 752 + 374)
    v.save(HIER + '/vel_poison_voorstel.png')


if __name__ == '__main__': main()
