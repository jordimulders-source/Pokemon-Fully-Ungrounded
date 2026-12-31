"""Ronde 6, reeks 3, groep steden: La Caltura (starttown), Malos Aires (havenstad), Rio de Saudade (strandstad) en Switi Moksi City (smeltkroes).
Alles wat gebouwd is staat als driedimensionaal ding in de ruimte en wordt per pixel doorgerekend (`reken` en `zet` uit g3_steen.py), daarna teruggebracht tot vaste tinten.
Gebruik: python3 bouw.py g3_steden [scene]; daarna python3 g3_steden.py voor het vel met het gevechtsscherm."""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import heel, L, W, H, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_
from droom import LB, ronding, kls, ell, tint, trossen, plaat, boomkroon, buis2, sprietjes
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, veel, afstand
from g3_steen import schoon, platenvloer, start, norm, Oog, reken, zet, draai, metsel, hemellicht, SOL, KX
mx, mn = np.maximum, np.minimum


# ================================================================ gereedschap: alles wordt gemeten in beeldpunten op de plek waar het staat
class Bouw:
    def __init__(o, oog): o.O, o.D, o.gr = oog, [], 0
    def plek(o, sx, sy, y=0.):
        """punt op hoogte y (wereld) dat op beeldpunt (sx, sy) valt, en hoe groot een beeldpunt daar is"""
        z = o.O.f * (o.O.eh - y) / (sy - o.O.yh); return np.array([(sx - o.O.cx) * z / o.O.f, y, z]), z / o.O.f
    def vrij(o, sx, sy, z): return np.array([(sx - o.O.cx) * z / o.O.f, o.O.eh - (sy - o.O.yh) * z / o.O.f, z]), z / o.O.f
    def groep(o): o.gr += 1; return o.gr
    def erbij(o, c, q, a, f, r_, mat, groep=None, rand=True, hoog=0., werp=True, tex=None):
        """f krijgt het punt in beeldpunten in het eigen stelsel (x breed, y omhoog, z van je af); tex(p, n, licht, vast) idem"""
        if tex is not None:
            def t(p, n, li): cs, sn = np.cos(a), np.sin(a); return tex(draai(p, c, a) / q, np.stack([n[0] * cs - n[2] * sn, n[1], n[0] * sn + n[2] * cs]), li, np.full(len(li), -1))
            mat = Mat(mat.k, mat.n, mat.grens, tex=t)
        o.D.append(Ding(lambda p: f(draai(p, c, a) / q) * q, c + (0, hoog * q, 0), r_ * q, mat, rand=rand, groep=groep if groep is not None else o.groep(), werp=werp)); return len(o.D) - 1


def rond(p, c, r, y0, y1, taps=0.):
    """staande cilinder; taps = hoeveel smaller bovenaan"""
    t = np.clip((p[1] - y0) / (y1 - y0), 0, 1); return mx(np.hypot(p[0] - c[0], p[2] - c[1]) - r * (1 - taps * t), mx(y0 - p[1], p[1] - y1))


def zijden(n): return n[1] > .6, (n[2] < -.6) & (n[1] <= .6), (n[0] > .6) & (n[1] <= .6), (n[0] < -.6) & (n[1] <= .6)


def raam(v, m, u, y, x0, y0, b, h, ra, kz):
    """diep raam in vlak m: donkere bovenrand en linkerrand (de dagkant), glas in twee tinten, een lichte dorpel. ra = glas (licht, donker), kz = (dorpel, schaduw)"""
    i = m & (np.abs(u - x0) < b / 2) & (y > y0) & (y < y0 + h); v = np.where(i, np.where((u - x0) * .9 < y - y0 - h / 2, ra, ra + 1), v); v = np.where(i & ((y > y0 + h - 1.05) | (u < x0 - b / 2 + 1.05)), kz[1], v)
    d = m & (np.abs(u - x0) < b / 2 + .8) & (y <= y0) & (y > y0 - 1.05); return np.where(d, kz[0], v)


def deur(v, m, u, y, x0, y0, b, h, c, kz, ra=None):
    """deur in een diepe neg: lijst (kz[0]), schaduw links en boven, paneel in twee tinten en eventueel een ruitje"""
    i = m & (np.abs(u - x0) < b / 2 + 1) & (y > y0 - .5) & (y < y0 + h + 1); v = np.where(i, kz[0], v); i = m & (np.abs(u - x0) < b / 2) & (y > y0 - .5) & (y < y0 + h); v = np.where(i, np.where(u > x0 + b * .22, c + 1, c), v); v = np.where(i & ((y > y0 + h - 1.05) | (u < x0 - b / 2 + 1.05)), kz[1], v)
    if ra is not None: v = np.where(m & (np.abs(u - x0 - .4) < b * .22) & (np.abs(y - y0 - h * .62) < h * .14), ra, v)
    return v


def beelden(s, vak, standen, *a):
    """film: standen = lijst van dezelfde scene in een andere stand naast s.kaal; alleen wat verschilt wordt overgenomen"""
    dek = {t: s.anders.get(t, s.img) for t in range(3)}; q = {t: [dek[t]] + [np.where(dek[t] == s.kaal, im.kaal, dek[t]) for im in standen] for t in range(3)}; s.film(vak, q, *a)


def golf_(g): return (0., 1., 2.)[int(g) % 3]
def ell3(p, c, r): return sum((p[i] - c[i]) ** 2 for i in range(3)) < r * r


def draai3(p, prof):
    """omwentelingslichaam om de staande as: prof = lijst (straal, hoogte)"""
    R_, y = np.hypot(p[0], p[2]), p[1]; pts = [(0, prof[0][1])] + list(prof) + [(0, prof[-1][1])]; from_ = veel(R_, y, pts); return from_


def naad(b, m, rijen, mid, seed, c, breed=1.75, kans=.8, golf=.8):
    """bestrating van platte stenen in perspectief: rijen die licht doorhangen, stenen van ongelijke lengte, een deel van de voegen is dichtgelopen. c = (licht, vlak, voeg)"""
    r = np.random.default_rng(seed); yr = [rijen[0]]
    while yr[-1] < rijen[1]: yr.append(yr[-1] + rijen[2] * (1 + (yr[-1] - rijen[0]) * rijen[3]) * r.uniform(.82, 1.2))
    vg = np.zeros((H, W), bool); X = np.arange(W)
    for j, (y0, y1) in enumerate(zip(yr, yr[1:])):
        g0, g1 = [np.round(q + golf * np.sin((X - mid) * .055 + j * .9) + .4 * np.sin(X * .16 + j)).astype(int) for q in (y0, y1)]; x = mid - 180 + r.uniform(0, 20); h = y1 - y0
        while x < mid + 180:
            l_ = h * breed * r.uniform(.8, 1.35)
            for X_ in range(int(x), int(x + l_)):
                if r_aan(seed, j, int(x)) < kans and 0 <= g0[X_ % W] < H: vg[g0[X_ % W], X_ % W] = True
            if r_aan(seed + 1, j, int(x)) < kans * .92:
                a, e = int(g0[int(x) % W]), int(g1[int(x) % W])
                for Y in range(max(a, 0), min(e, H)): vg[Y, int(round(x + (x - mid) * .012 * (Y - a))) % W] = True
            x += l_
    vg &= m; vg = heel(vg, 4); b[vg] = c[2]; q = np.roll(vg, 1, 0) & m & ~vg & (np.sin(xx * .37 + yy * 1.3) > .1); b[heel(q, 3)] = c[0]


def r_aan(a, b, c): return np.random.default_rng((a * 7919 + b * 104729 + c + 5000)).random()


PALET = {}
PALET['strandstad'] = [[1, 2, 3, 4, 10, 11, 12, 15, 16, 27, 28, 29, 30, 32], [1, 2, 3, 4, 11, 14, 15, 16, 20, 23, 24, 25, 26, 31], [1, 2, 3, 4, 5, 18, 19, 20, 21, 22, 27, 28, 29, 31], [6, 7, 8, 9, 10, 11, 12, 13, 27, 28, 29, 30, 31, 33]]
PALET['starttown'] = [[1, 2, 3, 4, 5, 6, 7, 9, 12, 13, 21, 22, 28, 29], [1, 2, 3, 4, 5, 10, 11, 12, 14, 15, 19, 20, 21, 22], [1, 2, 3, 4, 5, 8, 16, 17, 27, 28, 30, 31, 32, 33], [1, 2, 4, 9, 16, 17, 21, 22, 23, 24, 25, 26, 27, 29]]
PALET['havenstad'] = [[1, 2, 3, 4, 11, 19, 20, 23, 24, 25, 33, 34, 36, 37], [1, 2, 3, 4, 5, 6, 7, 8, 9, 19, 20, 25, 26, 27], [1, 3, 4, 11, 13, 14, 15, 16, 17, 18, 23, 25, 28, 29], [1, 2, 3, 4, 7, 8, 16, 17, 28, 29, 30, 31, 32, 35]]
PALET['smeltkroes'] = [[1, 2, 3, 6, 7, 8, 9, 11, 12, 14, 15, 17, 18, 22], [1, 7, 8, 9, 10, 11, 13, 15, 16, 17, 18, 19, 20, 22], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 15, 18, 22], [2, 3, 4, 5, 6, 17, 19, 20, 21, 22, 24, 25, 26, 27]]


def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)


def keien(B, lijst, mat, groep=900):
    """rotsblokken zoals op de kaart: een schuine kop, een licht linkervlak, een voorvlak en een donker rechtervlak, elk een eigen vorm. lijst = (x, y, halve breedte, hoogte, draaiing, zaad)"""
    for i, (sx, sy, w, h, a, sd) in enumerate(lijst):
        c, q = B.plek(sx, sy); r = np.random.default_rng(sd); j = lambda v: r.uniform(-v, v)
        V = [(-.95, .30 + j(.12), -.25, .86), (-.35 + j(.15), .30, -.9, .80), (.55 + j(.15), .22 + j(.1), -.8, .82), (.98, .26 + j(.1), .1, .84), (-.30 + j(.2), .95, -.25 + j(.15), .80 + j(.05)), (.42 + j(.15), .90, -.05, .84 + j(.06)), (-.70, .72, .1, .86 + j(.04)), (.80, .62, -.2, .86 + j(.05)), (.1, .4, 1, .9), (-.1 + j(.3), .62, -.8, .90 + j(.03))]
        V = [(np.array(v[:3]) / np.linalg.norm(v[:3]), v[3]) for v in V]
        def f(p, w=w, h=h, V=V):
            u = (p[0] / w, p[1] / h, p[2] / (w * .8)); m = None
            for v, k in V: e = v[0] * u[0] + v[1] * u[1] + v[2] * u[2] - k; m = e if m is None else -smin(-m, -e, .05)
            return mx(m, np.sqrt(u[0] ** 2 + u[1] ** 2 + u[2] ** 2) - 1.12) * min(w, h) * .65
        B.erbij(c, q, a, f, max(w, h) * 1.4, mat, groep + i)


def veerblad(b, x, y, l_, hoek, val, br, c, plek=None):
    """palmblad: een gebogen nerf met slippen die er schuin van afhangen; licht op de rug, effen flank, donkere punten. c = (nerf, licht, midden, donker)"""
    n = int(l_ * 3); st = l_ / n; vx, vy = np.cos(hoek), np.sin(hoek); P = []; m = np.zeros((H, W), bool); X, Y = float(x), float(y)
    for i in range(n): P.append((X, Y, vx, vy)); X += vx * st; Y += vy * st; vy += val * st / l_; q = np.hypot(vx, vy); vx, vy = vx / q, vy / q
    sn = np.sign(P[-1][0] - x) or 1; diep = np.full((H, W), 99.)
    for i, (a, e, ux, uy) in enumerate(P):
        u = i / n; t = (i * st / (1.9 + br * .10)) % 1; h = br * min(1, u * 4 + .25) * (1 - u ** 2.6) ** .7 * (1.02 - .55 * t)
        for j in np.arange(0, h + .01, .5):
            A, E = int(round(a + sn * j * (.42 - .3 * abs(uy)))) % W, int(round(e + j * (.95 - .25 * abs(uy))))
            if 0 <= E < H and (plek is None or plek[E, A]): m[E, A] = True; diep[E, A] = min(diep[E, A], j / max(h, 1))
        for j in np.arange(0, h * .42 * (1 - .4 * t), .5):                                       # korte slippen aan de bovenkant
            A, E = int(round(a + sn * j * .8 + uy * sn * j * .3)) % W, int(round(e - j * .55))
            if 0 <= E < H and (plek is None or plek[E, A]): m[E, A] = True; diep[E, A] = min(diep[E, A], .05)
    b[m] = c[2]; b[m & (diep < .34)] = c[1]; on = m & ~np.roll(m, -1, 0); b[on & (diep > .3)] = c[3]
    for i, (a, e, ux, uy) in enumerate(P):
        A, E = int(round(a)) % W, int(round(e))
        if 0 <= E < H and m[E, A] and i < n * .92: b[E, A] = c[0]


VEREN = ((-1.95, .62, 1), (-1.20, .62, 1), (2.75, .80, 1), (.40, .80, 1), (3.05, 1., 0), (.10, 1., 0), (-2.55, .98, 0), (-.60, .98, 0), (2.2, .62, 0), (.95, .60, 0))
VEER6 = ((-1.95, .75, 1), (-1.20, .75, 1), (2.85, 1., 0), (.25, 1., 0), (-2.6, 1., 0), (-.55, 1., 0))
def palmboom(b, x0, y0, x1, y1, bocht, dik, maat, st, gr, wind=0., breed=.30, kokos=None, plek=None, veren=VEREN):
    """palm met een gebogen, geringde stam (rond: licht links, donker rechts) en een kroon van tien bladeren, de achterste donkerder. st = vier tinten stam, gr = vier tinten blad"""
    n = int(abs(y1 - y0)) + 1; vl = np.ones((H, W), bool) if plek is None else plek
    for i in range(n * 2):
        u = i / (n * 2 - 1); X = x0 + (x1 - x0) * u + bocht * np.sin(np.pi * u) * (1 - .3 * u); Y = int(round(y0 + (y1 - y0) * u)); w = dik * (1 - .42 * u) * (1 + .55 * max(0, 1 - u / .08)); ring = int((y0 - Y) / max(3., dik * .62)) != int((y0 - Y - 1) / max(3., dik * .62))
        for X_ in range(int(np.ceil(X - w / 2)), int(np.ceil(X + w / 2))):
            f = (X_ - X) / w * 2; t = 0 if f < -.30 else 1 if f < .28 else 2; t = min(t + ring, 3)
            if 0 <= Y < H and vl[Y, X_ % W]: b[Y, X_ % W] = st[t]
    for h, l_, ach in veren:
        veerblad(b, x1 + wind * .4, y1, maat * l_, h + wind * .05 * (1 if abs(h) < 1.57 else -1) * np.sign(np.cos(h) or 1), 1.75, maat * breed, (gr[ach], gr[1 + ach], gr[1 + ach], gr[2 + ach]), plek)
    if kokos is not None:
        for dx, dy in ((-1.6, 1.6), (1.4, 2.0)): m = (ell(x1 + dx, y1 + dy, 1.7, 1.7) < 1) & vl; b[m] = kokos[1]; b[m & (ell(x1 + dx - .5, y1 + dy - .5, 1.0, 1.0) < 1)] = kokos[0]


# ================================================================ 1. La Caltura: een kom vol gestapelde huizen, hoog in de bergen, met de kabelbaan eroverheen
BOOM = ((80, 65, 53, 6.6),)
STRUIK = ((44, 84, 5), (184, 101, 5.5))
KEI = ((160, 101, 7.5, 9, .3, 3), (170, 104, 4.2, 5, -.4, 8), (20, 100, 6, 7, .2, 5), (222, 97, 5, 6, .5, 11))
POL = ((60, 70, 4), (66, 73, 5), (52, 95, 5), (146, 108, 6), (196, 107, 6), (203, 109, 5), (212, 96, 5), (74, 88, 5), (6, 95, 5), (236, 95, 5), (28, 88, 5))
def bijwerk(b, lijst):
    """vaste keuze in tegels waar het palet een kleur niet heeft: (tegelhoek x, y, breedte, kleur, wordt); voorkomt losse pixels in een vreemde tint"""
    for x, y, w, a, n in lijst: v = b[y:y + 8, x:x + w]; v[v == a] = n


def _starttown(schommel=0., water=0):
    s = start('starttown', [(0, (30, 92, 196), (60, 44, 128), (8, 10, 46)), (18, (86, 162, 232), (176, 84, 142), (20, 28, 84)), (36, (176, 222, 246), (255, 158, 122), (52, 62, 128)), (47, (232, 244, 240), (255, 214, 146), (86, 88, 152)),
                            (49, (232, 214, 148), (246, 176, 108), (92, 86, 128)), (72, (222, 200, 134), (232, 152, 100), (76, 72, 118)), (111, (200, 174, 116), (190, 112, 90), (54, 52, 98))], [(168, 142, 98), (150, 82, 80), (40, 38, 84)])
    b = s.img; O = Oog(26., -36., 250.); B = Bouw(O)
    k_ = s.k([(62, 32, 56)], [(56, 22, 56)], [(14, 12, 42)])
    wt = kls(s, [(252, 248, 238), (218, 210, 216), (172, 162, 184), (122, 110, 146)], [(255, 232, 190), (242, 178, 150), (190, 118, 132), (124, 72, 112)], [(176, 180, 222), (126, 128, 182), (88, 88, 148), (56, 54, 110)])
    br = kls(s, [(244, 164, 106), (216, 118, 78), (170, 80, 70), (120, 52, 64)], [(255, 176, 102), (232, 112, 76), (176, 66, 74), (112, 38, 66)], [(156, 118, 154), (114, 82, 132), (80, 56, 108), (48, 34, 80)])
    ro = kls(s, [(255, 178, 176), (240, 134, 148), (170, 80, 70)], [(255, 184, 160), (246, 124, 134), (176, 66, 74)], [(172, 128, 180), (128, 88, 152), (80, 56, 108)])
    ge = kls(s, [(255, 224, 124), (242, 184, 84), (216, 118, 78)], [(255, 220, 116), (250, 164, 76), (232, 112, 76)], [(172, 156, 156), (124, 108, 134), (114, 82, 132)])
    rd = kls(s, [(255, 126, 96), (224, 62, 66), (120, 52, 64)], [(255, 134, 88), (226, 54, 66), (112, 38, 66)], [(208, 86, 112), (148, 46, 92), (48, 34, 80)])
    tl = kls(s, [(112, 212, 180), (46, 142, 142)], [(196, 176, 140), (96, 104, 124)], [(74, 126, 156), (40, 78, 122)])
    ra = kls(s, [(132, 208, 240), (70, 124, 178)], [(255, 236, 160), (250, 176, 96)], [(255, 230, 142), (244, 172, 88)])
    gn = kls(s, [(170, 188, 88), (110, 142, 68), (64, 100, 62), (34, 62, 56)], [(232, 190, 88), (158, 138, 70), (92, 96, 70), (46, 52, 62)], [(86, 124, 122), (54, 86, 104), (34, 58, 86), (18, 34, 66)])
    gd = kls(s, [(248, 234, 172), (228, 208, 142), (178, 154, 102)], [(255, 206, 134), (240, 164, 102), (166, 96, 82)], [(118, 112, 152), (88, 82, 126), (52, 50, 98)])
    wa = s.k([(236, 255, 250), (110, 222, 234), (48, 158, 204)], [(255, 244, 212), (244, 180, 164), (166, 110, 156)], [(196, 226, 255), (92, 144, 214), (48, 84, 160)])
    bl = wa + 1; kb = s.k([(62, 32, 56)], [(56, 22, 56)], [(100, 100, 158)]); sg = gd + 2
    # verre bosrand in het dal
    for x, y, a in ((58, 44, 7), (70, 42, 8), (83, 44, 7), (95, 42, 8), (108, 43, 8), (121, 42, 8), (133, 44, 7), (48, 43, 7), (143, 42, 8)): boomkroon(b, x, y, a, [gn + 1, gn + 2, gn + 2, gn + 3, gn + 3])
    b[(yy > 47) & (yy < 50) & (dx_(98) > -60) & (dx_(98) < 60)] = gn + 3
    X = np.arange(W); rm = np.round(49.5 + .8 * np.sin(X * 2 * np.pi / 51.2) + .6 * np.sin(X * 2 * np.pi / 19.7 + 1))[None]; b[yy >= rm] = L; b[yy == rm] = gd
    # terrassen: de grond loopt aan beide kanten trapsgewijs omhoog; keermuren van veldkeien
    TR = ((3.2, 81., (45, 157), 21), (6.6, 88., (27, 178), 22), (10.4, 96., (12, 194), 23))
    def terras(y0, z0, gat, i):
        a, c = [(g - O.cx) * z0 / O.f for g in gat]; m_, h_ = (a + c) / 2, (c - a) / 2
        def front(x): e = np.abs(x - m_); return z0 + 60 / (1 + np.exp(np.clip((e - h_) * .62, -30, 30))) + .4 * np.sin(x * .33 + i)
        def f(p): return mx(mx(p[1] - y0, p[2] - z0 - 12), (front(p[0]) - p[2]) * .55) * .8
        def tx(p, n, li):
            q = p[2] / O.f; bv = n[1] > .6; e = (front(p[0]) - p[2]); v = np.where(bv, np.where(e > -2.4 * q, gd, gd + 1), -1); v = np.where(bv & (li < .62) & (e < -.8), gd + 2, v); u = p[0] + .8 * p[2]
            l2 = .50 + .14 * (n[0] < -.35) - .22 * (n[0] > .35) + metsel(u, p[1], q, q, 5 + i, 3.6 * z0 / O.f, 5.4 * z0 / O.f, .95, .10, .10) * .9; return np.where(bv, .9, np.where(p[1] > y0 - 1.0 * q, .95, l2)), v
        return Ding(f, (0, 0, 0), 900, Mat(br if i == 23 else wt, 4, [.66, .42, .24], tex=tx), groep=i, rand=False)
    for q in TR: B.D.append(terras(*q))
    B.gr = 40
    def huis(sx, sy, y0, w, h, d, a, mu, n=1, tank=None, sm=0):
        """huis van de kaart: baksteen of pleister, witte dakrand om een plat dak, watervat, deur en ramen met een dorpel. mu = (eerste tint, aantal)"""
        c, q = B.plek(sx, sy, y0); g = B.groep(); hh = h * n; kz = (wt, k_)
        def tx(p, nn, li, v):
            x, y, z = p; bo, vo, re, le = zijden(nn); u = np.where(vo, x, z); li = np.where(vo, .60, np.where(re, .30, .74)) - .22 * (y > hh - 1.6)
            if mu[0] == br: rij = np.floor(y / 3.); f = y / 3. - rij; li = np.where((vo | re | le) & (f < .34) & (np.sin(rij * 2.1 + np.floor(u / 9) * 1.7 + sx) > .1), li - .20, li)
            v = np.where((y < 1.9) & ~bo, np.where(vo, wt + 1, wt + 2), v)
            for e in range(n):
                yv = e * h
                if e: v = np.where((np.abs(y - yv) < .8) & ~bo, np.where(re, wt + 2, wt), v)
                if e == 0:
                    v = deur(v, vo, x, y, sm, 0, 4., 8.2, tl, kz, ra)
                    for u0 in (-w * .60, w * .62): v = raam(v, vo, x, y, u0 + sm * .3, 3.9, 4.1, 4.4, ra, kz)
                else:
                    for u0 in (-w * .52, w * .50): v = raam(v, vo, x, y, u0, yv + 3., 4.6, 4.6, ra, kz)
                v = raam(v, re | le, z, y, 0, yv + 3.4, 4.8 if w > 9.5 else 4.6, 4.6, ra, kz)
            return li, v
        B.erbij(c, q, a, lambda p: doos3(p, (0, hh / 2, 0), (w, hh / 2, d), .3), hh + w + d, Mat(mu[0], mu[1], [.70, .46, .26][:mu[1] - 1]), g, hoog=hh / 2, tex=tx)
        rh = 1.8
        def rnd(p): return mx(doos3(p, (0, hh + rh / 2 - .4, 0), (w + 1., rh / 2 + .4, d + 1.), .2), -doos3(p, (0, hh + rh + .5, 0), (w - 1.1, rh, d - 1.1), .1))
        def rt(p, nn, li, v): x, y, z = p; bo, vo, re, le = zijden(nn); inn = (np.abs(x) < w - .7) & (np.abs(z) < d - .7); return li, np.where(bo & ~inn, wt, np.where(vo & ~inn, wt + (y < hh + rh - 1.1), np.where(re & ~inn, wt + 2, np.where(bo, np.where(li < .5, wt + 3, wt + 2), np.where(inn, wt + 3, v)))))
        B.erbij(c, q, a, rnd, w + d + 6, Mat(wt, 4, [.66, .42, .24]), g + 500, hoog=hh, tex=rt)
        if tank:
            tk, tx_, tz_ = tank
            def tt(p, nn, li, v): hk = np.arctan2(p[0] - tx_, -(p[2] - tz_)); return li, np.where(nn[1] > .5, np.where(np.hypot(p[0] - tx_, p[2] - tz_) < 2.0, tk + 1, wt), np.where(hk < -.9, wt, np.where(hk < .3, tk, tk + 1)))
            B.erbij(c, q, a, lambda p: mx(rond(p, (tx_, tz_), 3., hh, hh + 6.6), np.hypot(p[0] - tx_, p[2] - tz_) * .5 + p[1] - hh - 7.) * .8, 8, Mat(tk, 2, [.5]), g + 900, hoog=hh + 3, tex=tt)
    BR, RO, GE = (br, 4), (ro, 3), (ge, 3)
    # hoe hoger op de helling, hoe kleiner
    for sx, sy, y0, w, h, mu, n, t in ((206, 8, 10.4, 7, 11, RO, 1, bl), (228, 7, 10.4, 7, 11, BR, 1, ge), (6, 9, 10.4, 7, 11, BR, 1, bl)): huis(sx, sy, y0, w, h, 7, .30 if sx < 120 else -.30, mu, n, (t, 2, 0))
    for sx, sy, y0, w, h, mu, n, t in ((184, 20, 6.6, 8, 11, GE, 1, bl), (205, 19, 6.6, 8, 11, BR, 1, bl), (227, 20, 6.6, 8, 11, RO, 1, ge), (24, 21, 6.6, 8, 12, RO, 1, bl), (3, 20, 6.6, 8, 11, GE, 1, bl)): huis(sx, sy, y0, w, h, 8, .32 if sx < 120 else -.32, mu, n, (t, 3, 0))
    for sx, sy, y0, w, h, mu, n, t in ((168, 34, 3.2, 9, 12, BR, 2, ge), (192, 35, 3.2, 9, 12, RO, 1, bl), (215, 34, 3.2, 9, 12, BR, 1, bl), (237, 35, 3.2, 8.5, 12, GE, 1, bl), (38, 36, 3.2, 9, 12, BR, 1, bl), (15, 35, 3.2, 9, 12, GE, 2, ge)): huis(sx, sy, y0, w, h, 9, .34 if sx < 120 else -.34, mu, n, (t, 3, 0))
    for sx, sy, w, h, mu, n, t, a in ((229, 53, 10.5, 13, BR, 1, bl, -.36), (150, 50, 9, 12, GE, 1, bl, -.34)): huis(sx, sy, 0., w, h, 10, a, mu, n, (t, 3.5, 0))
    # het kabelbaanstation: rood tongewelf op een witte onderbouw, met het grote wiel in een kast op het dak
    c, q = B.plek(58, 57); a = .36; w, h, d = 18., 11., 9.; g = B.groep()
    def tx(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); li = np.where(vo, .72, np.where(re, .40, .8)) - .2 * (y > h - 1.5); v = np.where((y < 2.2) & ~bo, np.where(vo, wt + 1, wt + 3), v); u = np.where(vo, x, z)
        for u0 in (-13.2, -8.4, 8.4, 13.2): v = raam(v, vo, x, y, u0, 2.8, 3.6, 6., ra, (wt, k_))
        for u0 in (-3.5, 3.5): v = raam(v, re, z, y, u0, 2.8, 4, 6., ra, (wt, k_))
        i = vo & (np.abs(x) < 5.4) & (y < 9.2); v = np.where(i, wt, v); i = vo & (np.abs(x) < 4.4) & (y < 8.2); v = np.where(i, np.where(np.abs(x) < .55, wt + 1, np.where(x * .8 % 4.4 < y * .5, ra, ra + 1)), v); return li, np.where(i & (y > 7.1), k_, v)
    B.erbij(c, q, a, lambda p: doos3(p, (0, h / 2, 0), (w, h / 2, d), .3), 26, Mat(wt, 4, [.66, .42, .24]), g, hoog=5, tex=tx)
    def dk(p, nn, li, v):
        x, y, z = p; kop = np.abs(nn[0]) > .6; hk = np.arctan2(z, y - h + 1); rib = np.abs((x / 6.2) % 1 - .5) > .41; t = np.where(hk < -1.05, 1, np.where(hk < -.15, 0, 1)) + rib; t = np.where(y < h + 1.1, 2, t); return li, np.where(kop, rd + 2, rd + np.minimum(t, 2))
    B.erbij(c, q, a, lambda p: mx(mx(np.abs(p[0]) - w - 1.6, h - .6 - p[1]), (np.hypot(p[2] / (d + 1.8), (p[1] - h + .6) / 8.) - 1) * 6) * .8, 30, Mat(rd, 3), g + 500, hoog=h, tex=dk)
    def kast(p, nn, li, v): x, y, z = p; bo, vo, re, le = zijden(nn); e = np.hypot(x, y - h - 8.2); s_ = (np.abs(x) < .6) | (np.abs(y - h - 8.2) < .6); return li, np.where(bo, wt + 1, np.where(vo, np.where((e < 4.8) & (e > 3.4) | (e < 3.6) & s_, np.where(x + h + 8.2 - y < 1, wt, wt + 2), k_), np.where(re, wt + 3, wt + 1)))
    B.erbij(c, q, a, lambda p: doos3(p, (0, h + 7.6, -3.), (6.6, 6.6, 4.4), .3), 12, Mat(wt, 4), g + 900, hoog=h + 7, tex=kast)
    # de fontein op het plein: rond bekken met een dikke rand, een zuil en een schaal bovenin
    c, q = B.plek(104, 91); FO = c; g = B.groep()
    def bek(p, nn, li, v): R_ = np.hypot(p[0], p[2]); return li, np.where((R_ < 11.4) & (p[1] < 4.6) & (nn[1] > .5), np.where((p[2] > 7.0) | (R_ > 10.6) & (p[0] < 0), wa + 2, wa + 1), v)
    B.erbij(c, q, 0, lambda p: draai3(p, [(14.6, 0), (15., 1.4), (13.8, 2.6), (14.2, 5.6), (11.6, 5.6), (11.4, 3.6)]) * .8, 17, Mat(wt, 4, [.68, .44, .24]), g, hoog=3, tex=bek)
    B.erbij(c, q, 0, lambda p: draai3(p, [(2.9, 3), (2.0, 6), (1.7, 11), (2.4, 13), (5.4, 14.6), (6.6, 17), (5.6, 17), (5., 16)]) * .8, 17, Mat(wt, 4, [.68, .44, .24]), g + 500, hoog=10, tex=lambda p, nn, li, v: (li, np.where((np.hypot(p[0], p[2]) < 5.6) & (nn[1] > .5), wa + 1, v)))
    # marktkraam: houten toonbank met fruit onder een gestreept, schuin zeil
    c, q = B.plek(15, 80); a = .42; g = B.groep(); w, d = 11.5, 6.
    B.erbij(c, q, a, lambda p: doos3(p, (0, 4., 0), (w, 4., d), .3), 15, Mat(br, 4, [.62, .42, .24]), g, hoog=4, tex=lambda p, nn, li, v: (li, np.where((nn[1] < .5) & ((p[1] > 6.6)), br, np.where((nn[1] < .5) & (np.abs(p[1] - 3.2) < .55), br + 3, v))))
    FR = [(x, i) for i, x in enumerate(np.linspace(-w + 2.4, w - 2.4, 6))]
    def fr(p, nn, li, v): i = np.clip(np.round((p[0] + w - 2.4) / ((2 * w - 4.8) / 5)), 0, 5).astype(int); return li, np.where(li > .5, np.array([rd, ge, tl, rd, ge, tl])[i], np.array([rd, ge, tl, rd, ge, tl])[i] + 1)
    B.erbij(c, q, a, lambda p: np.min([bol3(p, (x, 8.8, -d * .3), 2.2) for x, i in FR], 0), 15, Mat(rd, 3), g + 500, rand=False, hoog=8, tex=fr)
    B.erbij(c, q, a, lambda p: np.min([mx(np.hypot(p[0] - x, p[2] - z) - .75, mx(p[1] - 17.4 - .52 * p[2], -p[1])) for x in (-w + .8, w - .8) for z in (-d + .7, d - .7)], 0), 24, Mat(br, 4, [.7, .45, .25]), g + 900, hoog=9)
    def zeil(p):
        x, y, z = p; Y = 18.6 + .52 * z + .8 * np.cos(z * .3); dak = mx(mx(y - Y, Y - 1.4 - y) * .85, mx(np.abs(x) - w - 1.6, np.abs(z) - d - 2.4)); yv = 18.6 - .52 * (d + 2.4) + .3
        return mn(dak, mx(mx(np.abs(z + d + 2.) - .5, np.abs(x) - w - 1.6), mx(y - yv, yv - 3.4 - .9 * np.abs(np.sin((x + w + 1.6) * np.pi / 4.4)) - y))) * .8
    def zt(p, nn, li, v): i = np.floor((p[0] + w + 1.6) / 4.4) % 2 == 0; vo = (nn[2] < -.8); o = nn[1] < -.3; zy = np.abs(nn[0]) > .6; return li, np.where(o, br + 3, np.where(i, np.where(vo | zy, rd + 1, rd), np.where(vo | zy, wt + 1, wt)))
    B.erbij(c, q, a, zeil, 26, Mat(rd, 3), g + 1300, hoog=17, tex=zt)
    # lantaarn
    c, q = B.plek(103, 63); g = B.groep(); B.erbij(c, q, 0, lambda p: mn(rond(p, (0, 0), 1.0, 0, 21), draai3(p, [(2.4, 0), (2.0, 2.4), (1., 3.4)])), 24, Mat(wt, 3, [.62, .36]), g, hoog=11, tex=lambda p, nn, li, v: (li, np.where(li > .60, wt, wt + 2)))
    B.erbij(c, q, 0, lambda p: draai3(p, [(1.4, 20.5), (2.9, 22), (3.1, 25.5), (1.6, 27.6)]) * .8, 7, Mat(ra, 2, [.55]), g + 500, hoog=24, tex=lambda p, nn, li, v: (li, np.where((p[1] > 26) | (p[1] < 21.4), wt + 2, v)))
    # bakjes van de kabelbaan: ronde rode cabine met witte band en ramen, hangend aan een arm
    def gondel(x, y, z, sch, a, zw):
        c, q = B.vrij(x, y, z); g = B.groep(); cs, sn = np.cos(zw), np.sin(zw)
        def dr(p): return np.stack([p[0] * cs + p[1] * sn, -p[0] * sn + p[1] * cs, p[2]]) / sch
        def cab(p): u = dr(p); return (doos3(u, (0, -13.5, 0), (8. - .035 * (u[1] + 13.5) ** 2 * .6, 7.2, 5.4), 2.2)) * .8 * sch
        def tx(p, nn, li, v):
            u = dr(p); x, y, z = u; bo, vo, re, le = zijden(nn); yy_ = y + 13.5; r_ = np.abs(yy_ - .9) < 3.3; uu = np.where(re | le, z, x); br_ = np.where(re | le, 3.9, 6.3); i = r_ & (np.abs(uu) < br_) & ~bo & (np.abs(uu) > .55); v = np.where(i, np.where(uu * .8 < yy_ - .9, ra, ra + 1), v); v = np.where(i & (yy_ > 3.1), k_, v)
            v = np.where(~bo & (yy_ < -2.5) & (yy_ > -4.2), np.where(re, wt + 2, wt), v); return li, v
        B.erbij(c, q, a, cab, 20 * sch, Mat(rd, 3, [.60, .34]), g, hoog=-13 * sch, tex=tx, werp=False)
        def arm(p): u = dr(p); return mn(mx(np.abs(u[0]) - .75, mx(np.abs(u[2]) - .9, mx(u[1] - .5, -7 - u[1]))), doos3(u, (0, 0, 0), (3.6, 1.1, 1.3), .3)) * sch
        B.erbij(c, q, a, arm, 9 * sch, Mat(wt + 1, 3, [.6, .3]), g + 500, tex=None, werp=False)
    KA = [boog(q, 30) for q in ([(58, 34), (92, 24.5), (131, 12.5), (190, -6)], [(58, 37), (92, 28.5), (131, 17), (196, -4)])]
    gondel(131.5, 12.5, 40, 1., .42, schommel)
    r = reken(O, B.D, verst=160, sol=SOL); idn = r['idn']; gr = idn == -2; dal = (dx_(100) > -44) & (dx_(100) < 47); vt = gr & (yy > 37) & (yy < rm) & ~dal; b[vt] = gd + 1; sch = gr & (r['sch'] < .5) & ((yy > rm) | vt)
    # plein en straat van platte stenen
    mid = np.interp(yy, [50, 60, 76, 90, 112], [97, 98, 102, 105, 108]); hw = np.interp(yy, [50, 60, 72, 84, 95, 112], [5, 8, 14, 24, 28, 30]) + 1.1 * np.sin(yy * .27) + .5 * np.sin(yy * .6 + 1); e = np.abs(xx - mid) - hw; pad = gr & (e < 0) & (yy >= rm)
    b[pad] = wt + 1; naad(b, pad & (e < -1), (51, 112, 2.6, .030), 104, 3, (wt, wt + 1, wt + 2)); b[pad & (e > -1.2)] = wt + 2; q = np.roll(pad, 1, 0) & gr & ~pad; b[q] = gd + 2
    b[sch] = sg; b[sch & pad] = wt + 2; zet(b, r, B.D, k_, 2)
    # kabels
    for e, K in zip((1, 0), KA): l_ = lijn(K) & (np.isin(b, (L, gd, gd + 1, gd + 2, wt, wt + 1, wt + 2, wt + 3)) & (idn < 30) | (b == L)) & (yy < 36); b[l_] = kb if e else wt + 3
    # strijdplekken: ronde pleinen van platte stenen met een stoeprand
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (wt, wt + 1, wt + 2), (wt + 1, wt + 2, wt + 2, wt + 3), sg, sd, 7, .012, None, (124, 137, 151, 166, 182, 197, 211, 224) if p_ is FOE else (14, 30, 48, 82, 100, 118)); platenvloer(b, p_, m, (wt, wt + 1, wt + 2), sd, 13, (.62,))
        q = al & ~m & np.roll(~al, -1, 0); b[q] = k_
    # begroeiing en keien van de kaart
    def boom(x, voet, y, a_):
        b[(ell(x + a_ * .6, voet + .4, a_ * 1.2, a_ * .24) < 1) & np.isin(b, (L, gd, gd + 1))] = sg; buis2(b, [(x - .5, voet), (x + .2, voet - 5), (x, y)], [a_ * .22, a_ * .15, a_ * .14], [br + 1, br + 2, br + 3, k_], (.62, .10, -.4), yy <= voet); boomkroon(b, x, y, a_, [gn, gn + 1, gn + 2, gn + 3, gn + 3], a_ > 7)
    for q in BOOM: boom(*q)
    for x, y, a_ in STRUIK:
        b[(ell(x + a_ * .5, y + .4, a_ * 1.35, a_ * .34) < 1) & (b == L)] = sg; trossen(b, [(x - a_ * .55, y - a_ * .40, a_ * .62, a_ * .50), (x + a_ * .55, y - a_ * .38, a_ * .58, a_ * .48), (x, y - a_ * .72, a_ * .72, a_ * .60)], [gn, gn + 1, gn + 2, gn + 3, gn + 3], (.74, .30, -.12, -.55), (.07, 7), 1)
    KS = Bouw(O); keien(KS, KEI, Mat(br, 4, [.66, .46, .28])); r = reken(O, KS.D)
    for x, y, w, h_, *_ in KEI: b[(ell(x + w * .5, y + .5, w * 1.25, max(1.4, h_ * .18)) < 1) & (b == L)] = sg
    zet(b, r, KS.D, k_, 2)
    for x, y, h_ in POL: b[(ell(x + h_ * .3, y + .4, h_ * .8, max(1, h_ * .16)) < 1) & (b == L)] = sg; sprietjes(b, x, y, h_, (gn, gn + 1, gn + 2), 5)
    # water: stralen van de schaal in het bekken en een pluim bovenop
    for i, (dx, y0, y1) in enumerate(((-6, 75, 86), (-3, 76, 88), (3, 76, 88), (6, 75, 86))):
        for y in range(y0, y1):
            u = (y - y0) / (y1 - y0); x = int(round(104 + dx * (1 + .25 * np.sin(u * 1.6)))); f = (y - water * 1.5 + i * 2.7) % 6; b[y, x] = wa if f < 3 else wa + 1
    pl_ = [(0, 0), (0, -1), (0, -2), (-1, -2), (1, -2), (0, -3)] + ([(-2, -1), (2, -2)] if water % 2 else [(-2, -2), (2, -1)])
    for dx, dy in pl_: b[72 + dy, 104 + dx] = wa if (dx + dy + water) % 3 else wa + 1
    bijwerk(b, tuple((x_, y_, 8, a_, n_) for x_, y_ in ((72, 56), (72, 64), (80, 64)) for a_, n_ in ((7, 25), (8, 25), (9, 26))) + ((24, 88, 8, 7, 9), (24, 88, 8, 8, 9), (16, 88, 8, 9, 8), (80, 56, 8, 7, 25), (80, 56, 8, 8, 25), (80, 56, 8, 9, 26), (72, 88, 8, 3, L), (72, 88, 8, 4, L), (136, 40, 8, 25, 1), (136, 40, 8, 24, 1), (136, 40, 8, 26, 1), (24, 80, 8, 9, 1), (24, 80, 8, 8, 1)))
    s.img = b; s.kaal = b.copy(); hemellicht(s, ((96, 9, 6), (90, 31, 9), (84, 8, 7)), (wt, gd), (wt, wt + 1), 48, ((62, 5), (72, 14), (100, 4), (110, 12), (130, 3), (150, 5)))
    return s


def starttown():
    s = _starttown(); beelden(s, (112, 0, 40, 40), [_starttown(.05), _starttown(-.05)], 22, [0, 1, 1, 0, 2, 2]); beelden(s, (96, 64, 16, 32), [_starttown(0., w) for w in (1, 2, 3)], 9); s.paletten = PALET.get(s.naam); return s


# ================================================================ 2. Malos Aires: de smerige haven, met de laadkraan boven het containerschip en de gifgroene en paarse gym aan de kade
def golfplaat(u, breed): return np.floor(u / breed) % 2 == 0


def _havenstad(last=0., rook=0):
    s = start('havenstad', [(0, (96, 134, 128), (70, 36, 84), (8, 24, 40)), (20, (164, 184, 134), (180, 74, 92), (24, 52, 66)), (38, (222, 214, 148), (248, 146, 90), (66, 96, 84)), (48, (244, 230, 170), (255, 202, 120), (110, 132, 92)),
                            (49, (206, 204, 196), (228, 158, 124), (72, 84, 104)), (72, (194, 192, 188), (210, 138, 120), (60, 72, 96)), (111, (166, 166, 172), (164, 100, 110), (42, 52, 80))], [(134, 132, 148), (126, 72, 98), (28, 36, 64)])
    b = s.img; O = Oog(20., -10., 250.); B = Bouw(O)
    k_ = s.k([(48, 34, 58)], [(48, 20, 52)], [(8, 14, 34)])
    st = kls(s, [(244, 242, 226), (206, 204, 200), (160, 158, 172), (110, 106, 134)], [(255, 226, 172), (234, 164, 128), (176, 106, 114), (110, 62, 96)], [(164, 180, 188), (108, 124, 146), (68, 80, 112), (40, 48, 82)])
    ro = kls(s, [(236, 156, 112), (198, 106, 82), (150, 74, 76), (110, 36, 64)], [(255, 168, 96), (218, 98, 70), (152, 58, 72), (102, 28, 60)], [(136, 112, 124), (98, 76, 102), (72, 54, 88), (48, 26, 62)])
    tl = kls(s, [(124, 214, 184), (74, 178, 156), (42, 112, 134)], [(232, 170, 126), (132, 146, 136), (108, 56, 98)], [(84, 144, 148), (56, 114, 128), (26, 60, 90)])
    mg = kls(s, [(255, 140, 204), (224, 78, 164), (146, 42, 124)], [(255, 146, 164), (222, 66, 128), (130, 32, 98)], [(180, 96, 168), (130, 58, 138), (80, 34, 102)])
    ge = kls(s, [(255, 222, 116), (236, 170, 66), (198, 106, 82)], [(255, 214, 104), (246, 150, 58), (218, 98, 70)], [(176, 160, 120), (128, 108, 96), (98, 76, 102)])
    rd = kls(s, [(250, 104, 82), (206, 50, 62), (110, 36, 64)], [(255, 120, 76), (214, 46, 58), (102, 28, 60)], [(186, 74, 92), (128, 40, 74), (48, 26, 62)])
    wa = s.k([(236, 248, 226), (124, 214, 184), (66, 156, 158), (42, 112, 134)], [(255, 232, 180), (232, 170, 126), (164, 90, 112), (108, 56, 98)], [(168, 214, 196), (84, 144, 148), (34, 82, 108), (26, 60, 90)])
    ra = kls(s, [(156, 220, 226), (76, 130, 166)], [(255, 236, 150), (252, 178, 86)], [(255, 236, 140), (242, 172, 78)])
    sl = kls(s, [(226, 168, 250), (164, 92, 218), (100, 54, 160)], [(250, 172, 210), (190, 86, 178), (112, 42, 130)], [(214, 158, 255), (146, 82, 214), (80, 44, 148)])
    gf = kls(s, [(198, 236, 72), (118, 176, 58)], [(238, 220, 86), (176, 150, 64)], [(190, 240, 96), (98, 164, 80)])
    ta = kls(s, [(226, 198, 148), (184, 150, 116)], [(250, 184, 116), (204, 122, 98)], [(112, 112, 116), (78, 76, 98)])
    sg = s.k([(146, 144, 158)], [(140, 82, 104)], [(34, 42, 72)])
    # verre kust in de smog
    X = np.arange(W); kam = 44.5 - 3.2 * np.sin((X - 150) * np.pi / 128) - 1.2 * np.sin(X * 2 * np.pi / 42.7) - .7 * np.sin(X * 2 * np.pi / 18.3); m = (yy >= np.round(kam)[None]) & (yy < 48); b[m] = ta; b[m & (yy >= np.round(kam + 2.2)[None])] = ta + 1
    # water en kade: de landtong met de vuurtoren links, een kade die om het water buigt
    land = vlak(boog([(5, 56), (12, 52.4), (40, 51.6), (88, 52.2), (119, 54), (124, 60), (119, 70), (116, 80), (124, 90), (150, 97), (190, 99.5), (226, 98), (250, 93), (262, 90)], 8) + [(262, 113), (-1, 113), (-1, 92), (1, 78), (3, 66)]) | (yy > 98) & (xx > 200)
    wat = (yy >= 48) & ~land; b[wat] = wa + 2; b[wat & (yy < 51)] = wa + 1; b[land] = L
    for k in range(6, 0, -1):
        q = (np.roll(land, k, 1) | np.roll(land, k, 0)) & wat & (yy > 53) & (xx > 60) & (yy < 84) & (xx < 140)
        b[q] = wa + 3 if k > 4 else ro + (3 if k == 4 else np.where(np.sin(yy * .95 + 1.3 * np.sin(yy * .37)) > .55, 3, (1, 1, 2)[k - 1] if k < 4 else 3)[q])
    for k in (3, 2, 1): q = np.roll(land, k, 0) & wat & (xx < 60) | (np.roll(land, k, 1) | np.roll(land, -k, 1)) & wat & ((xx < 6) | (xx > 240)); b[q] = wa + (3 if k > 1 else 1)
    # dingen op de kade en in het water
    def romp(p):
        x, y, z = p; bo = np.clip((-x - 22) / (25 + .45 * y), 0, 1.2); br_ = 11. * np.sqrt(np.clip(1 - bo ** 2.2, 0, 1)) * (1 - .25 * np.clip((x - 44) / 10, 0, 1)); dek_ = 13. + 5. * np.clip((-x - 20) / 30, 0, 1) ** 2; u = mx(np.abs(z) - br_, mx(y - dek_, x - 53)); return mx(u, -mx(mx(np.abs(z) - br_ + 1.2, dek_ - 1.8 - y), mx(-x - 47, x - 51.5))) * .55
    c, q = B.plek(181, 50.); SA = -.27; g = B.groep()
    def rt(p, nn, li, v):
        x, y, z = p; dek_ = 13. + 5. * np.clip((-x - 20) / 30, 0, 1) ** 2; bo = nn[1] > .7; t = np.where(nn[0] < -.55, 0, np.where(nn[0] > .3, 2, 1)) + (y < dek_ - 7.5) * (nn[0] > -.3); t = np.where(nn[2] > -.30, 2, np.minimum(t, 2)); v = np.where(y < 3.6, rd + np.where(nn[2] > -.30, 2, np.where(nn[0] < -.55, 0, 1)), tl + np.minimum(t, 2)); v = np.where((y > 3.6) & (y < 4.8), st + t, v); v = np.where((y > dek_ - 1.1), tl, v); v = np.where(bo & (y < dek_ - .9), st + 2, v); return li, v
    B.erbij(c, q, SA, romp, 60, Mat(tl, 3, [.56, .34]), g, hoog=8, tex=rt)
    def ct(kl, x0, y0, z0, w, h, d):
        """zeecontainer: geribbelde wanden, lichte bovenrand"""
        def tx(p, nn, li, v): bo, vo, re, le = zijden(nn); u = np.where(vo, p[0] - x0, p[2] - z0); r_ = golfplaat(u + 40, 1.1); tt = np.where(bo, 0, np.where(vo, r_ * 1, np.where(re, 2, 1))); tt = np.where((p[1] > y0 + h - 1) & ~bo, np.where(re, 1, 0), tt); tt = np.where((p[1] < y0 + 1) & ~bo, 2, tt); return li, kl + tt
        return lambda p: doos3(p, (x0, y0 + h / 2, z0), (w, h / 2, d), .2), tx
    for i, (x0, kls_) in enumerate(((-15, (ge,)), (-3, (rd, tl)), (9, (ge, rd)), (21, (mg,)))):
        for j, kl in enumerate(kls_): fn, tx = ct(kl, x0, 12 + j * 7, 0, 5.8, 7, 7.); B.erbij(c, q, SA, fn, 45, Mat(kl, 3), g + 100 + i * 10 + j, hoog=14, tex=tx)
    def brug(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); v = np.where(bo, st, np.where(vo, st, np.where(re, st + 2, st + 1))); u = np.where(vo, x - 38, z)
        for yv in (17, 23.5, 30):
            for u0 in (-5.2, 0, 5.2): v = raam(v, ~bo, u, y, u0, yv, 3.2, 3.6, ra, (st + 1, k_))
        return li, np.where((np.abs(y - 28.4) < .6) & ~bo, st + 2, v)
    B.erbij(c, q, SA, lambda p: doos3(p, (38, 23, 0), (8.4, 12, 6.8), .3), 60, Mat(st, 4), g + 200, hoog=14, tex=brug)
    B.erbij(c, q, SA, lambda p: rond(p, (40, 1), 3.4, 34, 43), 60, Mat(rd, 3, [.60, .36]), g + 300, hoog=14, tex=lambda p, nn, li, v: (li, np.where((p[1] > 38.4) & (p[1] < 40.4), st + (li < .5), np.where(nn[1] > .6, k_, v))))
    # de laadkraan: portaal op vier poten met kruisbalken, giek met cabine en een kat die een container laat zakken
    c, q = B.plek(103, 67); KA = .16; g = B.groep(); T = 47.
    def kraan(p):
        x, y, z = p; d = np.full(p.shape[1], 1e9)
        for X_ in (-11, 11):
            for Z_ in (-6, 6): d = mn(d, doos3(p, (X_, T / 2, Z_), (1.5, T / 2, 1.5), .2))
            for Y_ in (15, 31): d = mn(d, doos3(p, (X_, Y_, 0), (1., 1.1, 6), .2))
        for Y_ in (15, 31): d = mn(d, doos3(p, (0, Y_, -6), (11, 1.2, 1.), .2)); d = mn(d, doos3(p, (0, Y_, 6), (11, 1.2, 1.), .2))
        return mn(d, doos3(p, (0, 1.1, -6), (12.6, 1.4, 2.2), .3))
    def ktx(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); poot = np.abs(np.abs(x) - 11) < 1.7; v = np.where(bo | le, ge, np.where(re, ge + 2, np.where(z > 0, ge + 2, np.where(poot & (np.sign(x) * (np.abs(x) - 11) < .3), ge, ge + 1)))); return li, np.where(y < 2.6, np.where(bo, st, np.where(re, st + 3, st + 2)), v)
    B.erbij(c, q, KA, kraan, 34, Mat(ge, 3, [.60, .34]), g, hoog=T / 2, tex=ktx)
    def giek(p, nn, li, v): x, y, z = p; bo, vo, re, le = zijden(nn); return li, np.where(bo, ge, np.where(vo, np.where(golfplaat(x + 60, 3.) & (y < T + 3.4), ge + 2, ge + 1), ge + 2))
    B.erbij(c, q, KA, lambda p: mn(doos3(p, (13, T + 2.2, 0), (35, 2.2, 3.6), .3), doos3(p, (-21, T + 2.8, 0), (4.4, 3.4, 4.4), .3)), 52, Mat(ge, 3), g + 100, hoog=T, tex=giek)
    B.erbij(c, q, KA, lambda p: doos3(p, (6, T + 8, 0), (5.4, 4., 4.2), .4), 52, Mat(st, 4), g + 200, hoog=T, tex=lambda p, nn, li, v: (li, np.where(nn[1] > .6, st, np.where((np.abs(p[1] - T - 8) < 2.2) & (np.abs(np.where(np.abs(nn[2]) > .6, p[0] - 6, p[2])) < 3.8), np.where(p[0] - 6 < p[1] - T - 8, ra, ra + 1), np.where(nn[0] > .6, st + 2, st + 1)))))
    XK = 37.; YK = 30. - last; c2 = c + np.array([XK * np.cos(KA), 0, -XK * np.sin(KA)]) * q
    B.erbij(c, q, KA, lambda p: mn(doos3(p, (XK, T - .8, 0), (4., 1.4, 3.6), .2), doos3(p, (XK, YK + 8.8, 0), (4.2, 1., 3.), .2)), 60, Mat(st + 1, 3, [.6, .34]), g + 300, hoog=T, werp=False)
    B.erbij(c, q, KA, lambda p: mn(np.hypot(p[0] - XK + 2.6, p[2]) - .45, np.hypot(p[0] - XK - 2.6, p[2]) - .45) + 9 * ((p[1] > T) | (p[1] < YK + 8)), 60, Mat(k_, 1, [0]), g + 400, rand=False, hoog=T, werp=False)
    fn, tx = ct(mg, 0, YK, 0, 7.6, 7.6, 5.); B.erbij(c2, q, .52, fn, 60, Mat(mg, 3), g + 500, hoog=T, tex=tx, werp=False)
    # de vuurtoren: rood-witte ringen, een omloop en een glazen lantaarn onder een rode kap
    c, q = B.plek(13, 60); g = B.groep()
    def toren(p, nn, li, v):
        y = p[1]; t = (li < .60).astype(int) + (li < .40); w = np.floor(y / 8.4) % 2 == 0; v = np.where(w, rd + np.minimum(t, 2), st + np.minimum(t, 2) + (t > 1)); return li, deur(v, (nn[2] < -.5), p[0], y, 0, 0, 3.6, 6.6, ge + 1, (st, k_))
    B.erbij(c, q, 0, lambda p: rond(p, (0, 0), 8.2, 0, 42, .36) * .9, 44, Mat(rd, 3), g, hoog=21, tex=toren)
    B.erbij(c, q, 0, lambda p: draai3(p, [(6, 41), (7.6, 42), (7.6, 44), (5, 44)]) * .8, 10, Mat(st + 1, 3, [.62, .36]), g + 100, hoog=43)
    B.erbij(c, q, 0, lambda p: draai3(p, [(4.2, 44), (4.2, 51)]) * .8, 10, Mat(ra, 2, [.52]), g + 200, hoog=47, tex=lambda p, nn, li, v: (li, np.where(np.abs((np.arctan2(p[0], -p[2]) * 1.6 + .5) % 1 - .5) < .10, k_, v)))
    B.erbij(c, q, 0, lambda p: draai3(p, [(5.6, 50.6), (4.6, 53.2), (1.6, 55.4), (.7, 57.4)]) * .8, 10, Mat(rd, 3, [.60, .36]), g + 300, hoog=53)
    # de gym: lapjesdak van golfplaat, twee stenen schoorstenen en vaten vol gif
    c, q = B.plek(52, 64); GA = .34; g = B.groep(); w, h, d = 19., 11., 11.; NH = 12.
    def dakv(z): return h + NH * (1 - np.abs(z) / (d + 2.4))
    B.erbij(c, q, GA, lambda p: mx(doos3(p, (0, (h + NH) / 2, 0), (w, (h + NH) / 2, d), .3), (p[1] - dakv(p[2]) + .8) * .7), 36, Mat(ro, 4, [.70, .46, .26]), g, hoog=10, tex=lambda p, nn, li, v: (np.where(zijden(nn)[1], .60, .34) - .16 * ((p[1] % 3.) < 1.) * (np.sin(np.floor(p[1] / 3) * 2 + np.floor(p[0] / 7) * 1.9) > -.1), deur(raam(raam(np.where(p[1] < 1.6, st + 2, v), zijden(nn)[1], p[0], p[1], -12.5, 3, 5, 4.4, ra, (st, k_)), zijden(nn)[1], p[0], p[1], 12.5, 3, 5, 4.4, ra, (st, k_)), zijden(nn)[1], p[0], p[1], 0, 0, 6.4, 8., ge + 1, (st, k_))))
    LAP = np.array([[ge, mg, tl, sl, ge, tl, mg], [mg, tl, ge, mg, tl, ge, ge], [tl, ge, mg, tl, sl, mg, tl]])
    def lap(p, nn, li, v):
        x, y, z = p; i = np.clip(np.floor((x + w + 2) / 6.), 0, 6).astype(int); e = np.clip((h + NH - y) / NH, 0, .99); j = (e * 3).astype(int); kop = np.abs(nn[0]) > .6; r_ = golfplaat(x + 60, 1.5) & (e * 3 % 1 > .12); t = np.where(z > 0, 2, r_ * 1); t = np.where(e * 3 % 1 > .86, 2, t); return li, np.where(kop, st + 2, LAP[j, i] + t)
    B.erbij(c, q, GA, lambda p: mx(mx((np.abs(p[1] - dakv(p[2]) - .2) - .9) * .74, np.abs(p[0]) - w - 2), np.abs(p[2]) - d - 2.6), 36, Mat(ge, 3), g + 100, hoog=h, tex=lap)
    for i, (x0, z0, y1) in enumerate(((-9, 4, 34), (10, 3, 30))):
        B.erbij(c, q, GA, lambda p, x0=x0, z0=z0, y1=y1: rond(p, (x0, z0), 3., 10, y1), 40, Mat(ro, 4, [.64, .42, .24]), g + 200 + i, hoog=16, tex=lambda p, nn, li, v: (li - .14 * ((p[1] % 4.) < 1.1), v))
        B.erbij(c, q, GA, lambda p, x0=x0, z0=z0, y1=y1: mx(rond(p, (x0, z0), 4., y1 - .5, y1 + 3), 2.4 - np.hypot(p[0] - x0, p[2] - z0)), 44, Mat(st, 4, [.70, .5, .3]), g + 210 + i, hoog=20, tex=lambda p, nn, li, v, x0=x0, z0=z0: (li, np.where(np.hypot(p[0] - x0, p[2] - z0) < 3.3, k_, v)))
    def vat(sx, sy, r_, hh, kl, inh, i):
        c, q = B.plek(sx, sy)
        def tx(p, nn, li, v):
            hk = np.arctan2(p[0], -p[2]); y = p[1]; band = (np.abs(y - hh * .34) < .7) | (np.abs(y - hh * .70) < .7); drup = y > hh - 2.2 - 3.4 * np.clip(np.sin(hk * 4.3 + i) + .3 * np.sin(hk * 9), 0, 1.2); bo = nn[1] > .6; bin_ = np.hypot(p[0], p[2]) < r_ - 1.3; v = np.where(band & ~bo, st + 2, v); v = np.where(drup & ~bo, inh + (li < .5), v); return li, np.where(bo, np.where(bin_, inh + ((p[0] + p[2]) > r_ * .7), st + 1), v)
        B.erbij(c, q, 0, lambda p: draai3(p, [(r_ - .8, 0), (r_, 1.2), (r_ - .5, hh * .34), (r_, hh * .5), (r_ - .5, hh * .70), (r_, hh - 1), (r_, hh)]) * .8, hh + r_, Mat(kl[0], kl[1], [.62, .36][:kl[1] - 1]), 600 + i, hoog=hh / 2, tex=tx)
    vat(26, 66, 7.5, 17, (sl, 3), sl, 1); vat(75, 69, 6.6, 12, (gf, 2), sl, 2)
    # containers vooraan op de kade
    c, q = B.plek(14, 97); g = B.groep(); a = .46
    for i, (kl, x0, y0, z0, w_, h_, d_) in enumerate(((ge, 0, 0, 0, 14, 11, 6.5), (rd, -2, 11, .4, 13, 10.5, 6.2))): fn, tx = ct(kl, x0, y0, z0, w_, h_, d_); B.erbij(c, q, a, fn, 30, Mat(kl, 3), g + 100 * i, hoog=10, tex=tx)
    r = reken(O, B.D, verst=170, sol=SOL); idn = r['idn']; gr = idn == -2; sch = gr & (r['sch'] < .5) & land
    # straat van zandstenen klinkers, met een bocht naar de kraan
    mid = np.interp(yy, [52, 66, 78, 94, 112], [92, 92, 97, 108, 124]); hw = np.interp(yy, [52, 66, 78, 94, 112], [4, 6, 8, 12, 18]) + .8 * np.sin(yy * .3); e = np.abs(xx - mid) - hw; pad = land & (e < 0) & (yy > 60)
    naad(b, land & ~pad & (yy > 60), (60, 116, 8., .02), 100, 9, (st, st, sg), 2.6, .42, 1.2); b[pad] = ta; naad(b, pad & (e < -1), (60, 112, 3., .028), 100, 5, (ta, ta, ta + 1), 1.9, .8, .8); b[pad & (e > -1.2)] = ta + 1
    sch = heel(sch, 9); b[sch] = sg; b[sch & pad] = ta + 1
    ra_ = land & ~(np.roll(land, 1, 0) & np.roll(land, -1, 0) & np.roll(land, 1, 1) & np.roll(land, -1, 1)) & (yy < 111); b[ra_] = st; b[np.roll(ra_, 1, 0) & land & ~ra_ & (yy > 88)] = st + 2; b[np.roll(ra_, -1, 1) & np.roll(ra_, -1, 1) & land & ~ra_ & (yy < 88) & (xx > 100)] = st + 2
    zet(b, r, B.D, k_, 2)
    b[(b == tl + 1) & (xx > 119) & (xx < 130) & (yy > 35) & (yy < 50)] = tl + 2
    # weerspiegeling onder het schip en golfjes
    W_ = np.isin(b, (wa + 1, wa + 2, wa + 3)) & wat
    for x in range(119, 236):
        k = np.nonzero(np.isin(b[:60, x], (rd, rd + 1, rd + 2, k_)))[0]
        if len(k):
            for j in range(1, 6):
                Y = k.max() + j
                if W_[Y, x] and (j < 3 or np.sin(x * .45 + Y * 2.1) > -.1): b[Y, x] = tl + 2 if j < 3 else wa + 3
    gl = s.k([(150, 220, 196), (104, 186, 176), (80, 166, 164)], [(250, 180, 132), (206, 126, 116), (176, 100, 114)], [(92, 154, 152), (58, 112, 128), (40, 90, 114)]); s.kring(gl, 3, 30)
    for k, (x, y, v) in enumerate(((133, 62, 3), (126, 92, 4), (140, 90, 3), (160, 94, 5), (184, 95, 4), (206, 94, 5), (226, 90, 4), (238, 82, 3), (243, 58, 4), (238, 70, 3), (252, 66, 3), (252, 88, 4), (228, 55, 3), (150, 57, 2), (136, 76, 0), (174, 96, 3))):
        for dx, dy, w_ in ((0, 0, v), (v + 2, 2, v * .7)):
            for i in range(-int(w_), int(w_) + 1):
                Y, X_ = y + dy + (abs(i) > w_ * .55), (x + int(dx) + i) % W
                if np.isin(b[Y, X_], (wa + 1, wa + 2, wa + 3)): b[Y, X_] = gl + (k + dy) % 3
    # strijdplekken: een betonnen steiger op rode steen in het water, en een ronde plaat op de kade
    for p_, sd in ((FOE, 5), (ME, 9)):
        F = p_ is FOE
        if F: b[(ell(p_[0], p_[1] + 9, p_[2] + 4.5, p_[3] + 3.4) < 1) & wat & (yy > 62)] = wa + 3; 
        m, al = plaat(b, p_, (st, st + 1, st + 2), (ro, ro + 1, ro + 2, ro + 3) if F else (st + 1, st + 2, st + 2, st + 3), wa + 3 if F else sg, sd, 9 if F else 7, .012, None, (122, 131, 145, 158, 171, 186, 199, 214, 226) if F else (14, 30, 48, 82, 100, 118))
        if F: q = np.roll(al, 2, 0) & ~np.roll(al, 1, 0) & ~al & wat & (yy > 68) & (np.sin(xx * .16 + 1) > -.35); b[heel(q, 5)] = wa
        z = al & ~m; b[z & np.roll(m, 1, 0)] = st + 2; b[z & np.roll(m, 2, 0)] = st + 3 if F else st + 2
        naad(b, m & (ell(*p_) < .93), (p_[1] - p_[3], min(112, p_[1] + p_[3]), 6., .02), p_[0], sd, (st, st + 1, st + 2), 2.6, .62, 1.0); q = al & ~m & np.roll(~al, -1, 0); b[q] = k_
    # rook uit de schoorstenen: ronde pluimen die opstijgen, groter worden en wegwaaien
    for i, (x0, y0, f0, ri) in enumerate(((47, 25, 0., 1.), (62, 30, .5, 1.))):
        P = []
        for k in range(4):
            u = (k + (rook / 5. + f0) % 1) / 4.; P.append((u, x0 + 16 * u ** 1.5 * ri + 1.2 * np.sin(u * 7 + i), y0 - 28 * u, (1.8 + 4.4 * u) * min(1, (1 - u) * 5)))
        for u, x, y, a in sorted(P, reverse=True):
            if a < 1.5: continue
            m = (ell(x, y, a, a * .9) < 1) | (ell(x - a * .75, y + a * .35, a * .62, a * .55) < 1) | (ell(x + a * .80, y + a * .30, a * .58, a * .50) < 1); li_ = m & (ell(x - a * .22, y - a * .28, a * .80, a * .66) < 1); do = m & ~(np.roll(np.roll(m, -1, 0), -1, 1)) & (yy > y); b[m] = sl + 1; b[li_] = sl
            if a > 2.6: b[do] = sl + 2
    bijwerk(b, ((40, 32, 8, 8, 7), (80, 64, 8, 34, L), (80, 64, 8, 33, L), (80, 56, 8, 34, 35), (104, 72, 8, 34, 33), (88, 64, 8, 16, 7), (88, 64, 8, 17, 7), (112, 64, 8, 16, 7), (112, 64, 8, 17, 7), (112, 48, 8, 2, 23), (176, 88, 8, 8, 9)))
    s.img = b; s.kaal = b.copy(); s.wat = wat & gr
    hemellicht(s, ((132, 9, 6), (103, 40, 10), (133, 9, 6)), (st, ta), (st, st + 1), 48, ((64, 4), (96, 5), (152, 5), (190, 12), (222, 6)))
    return s


def havenstad():
    s = _havenstad(); beelden(s, (40, 0, 48, 32), [_havenstad(0, k) for k in (1, 2, 3, 4)], 14); beelden(s, (128, 16, 32, 32), [_havenstad(k) for k in (1.5, 3., 4.5)], 16, [0, 1, 2, 3, 3, 3, 2, 1, 0], 90); s.paletten = PALET.get(s.naam); return s


# ================================================================ 3. Rio de Saudade: de baai met de suikerbroodrots, koepelhuizen, palmen en de golvende boulevard
def rotsberg(b, links, rechts, nok, kl, groeven, seed):
    """berg van kale rots in de verte: eigen linker- en rechterflank en een kronkelende kam (punten van top naar voet); brede lichte en donkere vlakken langs de kam, met groeven van ongelijke lengte (plek -1..1, begin, eind)"""
    y = np.arange(H) + .5; pt = lambda P: np.interp(y, [p[1] for p in P], [p[0] for p in P]); y0, y1 = links[0][1], links[-1][1]; r = np.random.default_rng(seed)
    xl, xr, xm = pt(links) + .5 * np.sin(y * .9 + seed), pt(rechts) + .5 * np.sin(y * .8 + seed * 2), pt(nok); X_ = xx + .5; m = (X_ > xl[:, None]) & (X_ < xr[:, None]) & (yy + .5 > y0) & (yy + .5 < y1)
    e = X_ - xm[:, None]; sp = np.where(e < 0, e / np.maximum(xm - xl, 1)[:, None], e / np.maximum(xr - xm, 1)[:, None]); u = (yy + .5 - y0) / (y1 - y0)
    # vlakken: licht links van de kam, daarbuiten een ribbe die wegdraait; rechts eerst halfschaduw, dan diepe schaduw
    w1, w2, w3 = -.62 + .16 * np.sin(u * 9 + seed), .50 + .20 * np.sin(u * 7.3 + seed * 1.7), -.30 + .14 * np.sin(u * 11 + seed)
    tn = np.where(sp < w1, 1, np.where(sp < 0, 0, np.where(sp < w2, 1, 2))); tn = np.where((sp > w2 + .30), 3, tn); tn = np.where((sp > w3) & (sp < 0) & (u > .52 + .1 * np.sin(sp * 9)), 1, tn); tn = np.where((sp > .12) & (sp < w2 - .12) & (u > .40) & (u < .72), 2, tn); tn = np.where((u < .10) & (sp < .55), 0, tn)
    for h, a, c in groeven:
        xg = np.where(h < 0, xm + h * (xm - xl), xm + h * (xr - xm)) + .7 * np.sin(y * .45 + h * 9); g = m & (np.abs(X_ - xg[:, None]) < .55 + .35 * ((u - a) / max(c - a, .01) < .45)) & (u > a) & (u < c); tn = np.where(g, np.minimum(tn + 1, 3), tn); g2 = np.roll(g, 1, 1) & m & ~g & (u > a + .05); tn = np.where(g2 & (tn > 0) & (h < .5), tn - 1, tn)
    T = schoon(np.where(m, kl + tn, 0), m, 4); b[m] = T[m]
    rand = m & ~(np.roll(m, 1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); b[rand] = kl + 3; return m


def _strandstad(wind=0., golf=0):
    s = start('strandstad', [(0, (40, 156, 226), (104, 52, 140), (12, 16, 66)), (20, (112, 206, 240), (226, 92, 140), (30, 42, 108)), (38, (194, 240, 240), (255, 164, 130), (66, 84, 156)), (48, (236, 252, 240), (255, 218, 160), (108, 122, 184)),
                             (49, (255, 238, 188), (255, 202, 150), (112, 112, 156)), (76, (250, 224, 166), (246, 170, 126), (92, 92, 142)), (111, (234, 198, 142), (214, 124, 108), (66, 68, 120))], [(214, 176, 128), (184, 96, 98), (54, 54, 104)])
    b = s.img; O = Oog(22., -20., 250.); B = Bouw(O)
    k_ = s.k([(58, 38, 66)], [(58, 24, 62)], [(14, 14, 46)])
    wt = kls(s, [(255, 252, 240), (234, 222, 212), (186, 172, 184), (132, 116, 146)], [(255, 236, 196), (252, 190, 158), (200, 124, 134), (132, 76, 116)], [(178, 186, 226), (130, 136, 190), (88, 92, 152), (56, 58, 114)])
    rv = kls(s, [(226, 206, 190), (188, 164, 158), (146, 124, 134), (108, 90, 112)], [(255, 198, 148), (228, 138, 116), (168, 88, 104), (112, 56, 88)], [(138, 140, 188), (102, 106, 160), (72, 76, 130), (46, 48, 98)])
    gn = kls(s, [(174, 224, 82), (86, 180, 74), (40, 124, 76), (24, 74, 68)], [(244, 204, 92), (160, 150, 74), (88, 106, 76), (48, 58, 72)], [(98, 158, 132), (54, 112, 112), (30, 76, 96), (16, 44, 76)])
    bl = kls(s, [(190, 210, 255), (134, 164, 250), (90, 116, 214), (56, 68, 154)], [(244, 190, 206), (188, 132, 200), (128, 84, 166), (76, 46, 118)], [(134, 156, 228), (90, 110, 200), (58, 74, 158), (34, 42, 110)])
    og = kls(s, [(255, 208, 134), (246, 156, 84), (206, 98, 64)], [(255, 206, 120), (250, 138, 76), (196, 74, 74)], [(176, 136, 150), (128, 90, 126), (86, 56, 104)])
    rd = kls(s, [(244, 88, 82), (166, 42, 66)], [(250, 88, 76), (156, 32, 68)], [(180, 66, 106), (102, 34, 82)])
    ra = kls(s, [(150, 220, 244), (78, 140, 190)], [(255, 238, 160), (252, 178, 92)], [(255, 236, 150), (244, 176, 90)])
    gd = kls(s, [(255, 226, 88), (226, 160, 56)], [(255, 226, 110), (240, 150, 60)], [(240, 214, 120), (176, 130, 96)])
    wa = s.k([(246, 255, 250), (150, 240, 232), (62, 200, 220), (34, 154, 204)], [(255, 242, 214), (255, 196, 156), (226, 126, 138), (164, 82, 134)], [(206, 226, 255), (106, 156, 220), (52, 92, 172), (32, 60, 134)])
    sg = s.k([(216, 180, 130)], [(190, 102, 100)], [(56, 56, 108)])
    X = np.arange(W)
    # zee en strand: de baai buigt naar binnen
    kust = np.interp(X, [0, 18, 44, 70, 92, 112, 130, 150, 176, 205, 232, 256], [57, 60, 64.5, 66, 64.5, 62.5, 60.5, 56, 51.5, 51.5, 53.5, 57]) + .5 * np.sin(X * 2 * np.pi / 32); kl_ = np.round(kust + .8 * np.sin(X * 2 * np.pi / 85.3) + (golf - 1.4) * np.clip(X / 8., 0, 1) * np.clip((127 - X) / 14., 0, 1))[None]
    zee = (yy >= 48) & (yy < kl_); b[zee] = wa + 3; b[zee & (yy < 50)] = wa + 2; b[zee & (yy > kl_ - 7)] = wa + 2; b[zee & (yy >= kl_ - 3)] = wa + 1; b[zee & (yy == kl_ - 1)] = wa; b[(yy >= kl_)] = L; q = (yy >= kl_) & (yy < np.round(kust + 3.6)[None]); b[q] = sg
    B.gr = 400
    def koepel(sx, sy, r_, kl, a, i):
        """koepelhuis: witte ronde muur, een koepel van metalen banen met een witte knop, rode boogdeur en diepe ramen"""
        c, q = B.plek(sx, sy); h = r_ * .86; g = B.groep()
        def mu(p, nn, li, v):
            hk = np.arctan2(p[0], -p[2]); u = hk * r_; y = p[1]; vo = nn[1] < .6; li = li + .05; v = np.where(vo & (y < 1.6), wt + 2, v)
            for u0 in (-r_ * .72, r_ * .72): v = raam(v, vo, u, y, u0, h * .36, r_ * .36, h * .42, ra, (wt, k_))
            bo = vo & (((np.abs(u) < r_ * .26 + 1) & (y < h * .55)) | (np.hypot(u, y - h * .55) < r_ * .26 + 1)); v = np.where(bo, wt, v); bo = vo & (((np.abs(u) < r_ * .26) & (y < h * .55)) | (np.hypot(u, y - h * .55) < r_ * .26)); v = np.where(bo, np.where(u > r_ * .08, rd + 1, rd), v); return li, np.where(bo & ((u < -r_ * .26 + 1.1) | (np.hypot(u, y - h * .55) > r_ * .26 - 1.05) & (y > h * .55)), k_, v)
        B.erbij(c, q, a, lambda p: rond(p, (0, 0), r_, 0, h), r_ * 1.5, Mat(wt, 4, [.62, .42, .26]), g, hoog=h / 2, tex=mu)
        B.erbij(c, q, a, lambda p: draai3(p, [(r_ + .9, h - .6), (r_ + .9, h + 1.4), (r_ - 1, h + 1.4)]), r_ * 1.3, Mat(wt, 4, [.56, .38, .22]), g + 600, hoog=h)
        n = 3 if kl == og else 4
        def kt(p, nn, li, v): hk = np.arctan2(p[0], -p[2]); e = np.abs(((hk / (2 * np.pi) * 10 + .5) % 1) - .5); y = p[1] - h; return np.where((e < .045) & (y < r_ * .78), li - .22, li), np.where(ell3(p, (-r_ * .42, h + r_ * .62, -r_ * .62), r_ * .26), kl, v)
        B.erbij(c, q, a, lambda p: ei3(p, (0, h + .8, 0), (r_ - .3, r_ * .92, r_ - .3)), r_ * 1.4, Mat(kl, n, [.74, .44, .26][:n - 1]), g + 1200, hoog=h + r_ * .4, tex=kt)
        B.erbij(c, q, a, lambda p: bol3(p, (0, h + r_ * .98, 0), 1.7), 3, Mat(wt, 2, [.5]), g + 1200, hoog=h + r_, rand=False)
    koepel(15, 82, 13.5, og, -.20, 1); koepel(40, 72, 9.5, bl, -.12, 2)
    # de gym: een blauwe torkever als gebouw, met gele ogen, sprieten en een gevorkte hoorn
    c, q = B.plek(206, 53.); GA = .40; g = B.groep()
    def ro_(p, nn, li, v): y = p[1]; return li + .05, np.where((np.abs(y - 4) < .8) & (nn[1] < .6), ra, v)
    B.erbij(c, q, GA, lambda p: draai3(p * np.array([1, 1, .74])[:, None] - np.array([0, 0, 3.])[:, None], [(14.4, 0), (14.6, 1.2), (14.2, 6.6), (12, 7.4)]), 28, Mat(wt, 4, [.60, .42, .26]), g, hoog=4, tex=ro_)
    def lijf(p, nn, li, v):
        x, y, z = p
        for sx_ in (-1, 1):
            d = np.hypot((np.arctan2(x, -z) - sx_ * .62) * 13.5 / 3.1, (y - 13.6) / 4.); v = np.where(d < 1.32, k_, v); v = np.where(d < 1, np.where((d < .99) & (x * sx_ + 0 > 0) & (y < 13), gd + 1, gd), v); d2 = np.hypot((np.arctan2(x, -z) - sx_ * .56) * 13.5 / 1.35, (y - 13.) / 2.3); v = np.where(d2 < 1, np.where((y > 14) & (np.arctan2(x, -z) < sx_ * .56), wt, k_), v)
        nd = (np.abs(z - 3 - .02 * (y - 13) ** 2) < .75) | ((np.abs(x) < .6) & (z > 3) & (y > 16)); return np.where(nd, li - .30, li), v
    B.erbij(c, q, GA, lambda p: ei3(p, (0, 13, 5), (14.6, 10.4, 19)), 30, Mat(bl, 4, [.70, .44, .25]), g + 600, hoog=13, tex=lijf)
    def hoorn(p):
        d = smin(staaf3(p, (0, 15, -11), (0, 25, -5), 2.7, 2.1), staaf3(p, (0, 25, -5), (0, 34, -1), 2.1, 1.8), 1.); 
        for u in (-1, 1): d = smin(d, staaf3(p, (0, 33, -1), (u * 6.4, 43, 1), 1.9, 1.0), 1.); d = mn(d, staaf3(p, (0, 31, -2), (u * 5.4, 28.6, -2), 1.5, .8))
        return d
    B.erbij(c, q, GA, hoorn, 40, Mat(bl, 4, [.66, .42, .24]), g + 1200, hoog=26)
    B.erbij(c, q, GA, lambda p: np.min([mn(staaf3(p, (u * 6, 20, -6), (u * 11.5, 27, -5), 1.), bol3(p, (u * 12, 28, -5), 2.5)) for u in (-1, 1)], 0), 40, Mat(bl, 4, [.62, .40, .22]), g + 1800, hoog=20)
    def poort(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); v = np.where(bo, wt, np.where(vo, wt, np.where(le, wt + 1, wt + 2))); v = np.where(vo & (np.hypot(x, y - 9.6) < 2.2), gd, v); v = np.where(vo & (np.hypot(x, y - 9.6) < 1.2), gn + 1, v); i = vo & (np.abs(x) < 2.2) & (y < 5.8); return li, np.where(i, np.where((y > 4.9) | (x < -1.3), k_, gd + 1), v)
    B.erbij(c, q, GA, lambda p: doos3(p, (0, 6.4, -13.6), (3.8, 6.4, 2.6), .8), 24, Mat(wt, 4), g + 2400, hoog=7, tex=poort)
    # parasols met een tafeltje en krukken
    def parasol(sx, sy, r_, kl, h=17.):
        c, q = B.plek(sx, sy); g = B.groep(); D_ = r_ * .72
        def f(p): R_ = np.hypot(p[0], p[2]); hk = np.arctan2(p[0], p[2]); y = p[1] - h; bol_ = D_ * np.sqrt(np.clip(1 - (R_ / (r_ + .3)) ** 2, 0, 1)); d = mx(mx(y - bol_, bol_ - 1.8 - y), R_ - r_); return mx(d, -y - 1.6 + .9 * np.abs(np.sin(hk * 4))) * .55
        def tx(p, nn, li, v): hk = np.arctan2(p[0], p[2]); s_ = np.floor((hk + np.pi + .35) / (2 * np.pi) * 8) % 2 == 0; ond = nn[1] < -.2; return li, np.where(ond, wt + 3, np.where(s_, kl + (li < .56), wt + (li < .70).astype(int) + (li < .46)))
        B.erbij(c, q, .2, f, r_ + 10, Mat(wt, 4), g, hoog=h, tex=tx); B.erbij(c, q, 0, lambda p: mx(np.hypot(p[0], p[2]) - .7, mx(p[1] - h - 3, -p[1])), h, Mat(wt, 3, [.6, .4]), g + 600, rand=False, hoog=h / 2)
        B.erbij(c, q, 0, lambda p: mn(draai3(p, [(1.4, 0), (1.2, 5), (r_ * .62, 5.4), (r_ * .66, 6.6), (r_ * .5, 6.9)]), 99) * .8, r_ + 6, Mat(og, 3, [.62, .36]), g + 1200, hoog=5)
        for u in (-1, 1):
            c2, q2 = B.plek(sx + u * r_ * 1.05, sy + 1.5); B.erbij(c2, q2, 0, lambda p: draai3(p, [(1.3, 0), (1.2, 2), (2.6, 2.6), (2.6, 4.2)]) * .8, 7, Mat(kl, 2, [.6]), g + 1800 + u, hoog=2)
    parasol(104, 89, 8.6, rd, 16.); parasol(63, 79, 7., bl + 1, 14)
    r = reken(O, B.D, verst=170, sol=SOL); idn = r['idn']; gr = idn == -2; sch = heel(gr & (r['sch'] < .5) & (yy > kl_ + 2), 6)
    # de boulevard: wit mozaiek met donkere golven, in perspectief, tussen twee stoepranden
    bt = np.round(92 + 5 * np.cos(2 * np.pi * (X - 190) / 256))[None]; pad = yy >= bt; b[pad] = wt; b[pad & (yy < bt + 2)] = wt + 1
    al_ = plaat(b.copy(), ME, (wt, wt + 1, wt + 2), (wt + 1, wt + 2, wt + 2, wt + 3), sg, 9, 7, .008, None, ())[1] & (yy > 90); pt_ = np.where(al_.any(0), al_.argmax(0), H + 9)      # bovenrand van de eigen strijdplek: een golflijn loopt heel door of verdwijnt er in een keer achter
    bz_ = 92 + 5 * np.cos(2 * np.pi * (X - 190) / 256)
    for of, am, dk_, c_ in ((4., 1.3, 1, 0.), (7.8, 2.0, 2, .10), (13.4, 2.8, 3, .20), (21., 3.6, 4, .30)):
        h_ = 2 * np.pi * 13 / 256 * (X - c_ * 40.7 * np.sin(2 * np.pi * (X - 150) / 256)) + .4; yk = np.round(bz_ + of + am * np.sin(h_))[None]; vr_ = yk[0] + dk_ < pt_ - 1; z_ = np.zeros(W, bool)
        for x in range(W - 23):
            if vr_[x:x + 24].all(): z_[max(0, x - 5):x + 29] = True
        b[pad & z_[None] & (yy >= yk) & (yy < yk + dk_)] = wt + (2 if dk_ < 2 else 3)
    b[(yy == bt - 1)] = sg
    b[sch] = sg
    # rotsbergen in zee: de kleine is een scheve tand met een lange rug, de grote een scheve kop met een lagere schouder ervoor
    GR = [gn, gn + 1, gn + 2, gn + 3, gn + 3]
    def groen(lijst, lim=99):
        for x, y, a_ in lijst: trossen(b, [(x, y, a_, a_ * .80)], GR, (.70, .26, -.2, -.6), (.10, 5), 1)
    rotsberg(b, [(58, 27), (55, 30), (53, 35), (50, 39), (49, 45), (46, 50), (45, 55)], [(60, 27), (63, 29), (65, 34), (69, 37), (72, 42), (78, 45), (82, 50), (85, 55)], [(59, 27), (60, 32), (58, 37), (62, 43), (60, 48), (63, 55)], rv, ((.30, .30, .62), (-.45, .42, .78), (.62, .50, .95), (-.12, .62, .95)), 3)
    rotsberg(b, [(131, 5), (126, 6), (121, 9), (117, 14), (114, 21), (111, 27), (109, 34), (106, 42), (105, 57)], [(134, 5), (139, 7), (143, 11), (145, 17), (146, 26), (149, 33), (149, 43), (151, 50), (152, 57)], [(132, 5), (134, 11), (131, 18), (134, 25), (130, 33), (133, 41), (129, 49), (131, 57)], rv, ((-.72, .34, .60), (-.42, .16, .50), (-.20, .46, .80), (.22, .20, .44), (.42, .36, .86), (.70, .18, .52), (.10, .66, .92)), 1)
    rotsberg(b, [(107, 32), (103, 34), (100, 38), (98, 44), (95, 49), (94, 57)], [(110, 32), (115, 34), (119, 38), (121, 43), (126, 48), (128, 57)], [(109, 32), (111, 37), (108, 42), (112, 48), (110, 57)], rv, ((-.40, .30, .66), (.30, .28, .60), (.62, .44, .84)), 5)
    groen(((124, 35, 2.6), (121, 36.5, 2.8), (117, 34, 2.6), (113, 32.5, 2.8), (109, 32, 2.4), (127, 38, 2.2), (142, 25, 1.9), (145, 27, 1.8), (117, 20.5, 2.0), (120, 22, 2.1), (123, 23.5, 1.7), (70, 39, 2.2), (74, 43, 2.3), (78, 46, 2.4)))
    for x0, x1, y_, a0 in ((94, 151, 56.5, 2.9), (45, 84, 53.5, 2.2)):
        n = int((x1 - x0) / a0 / 1.35); r_ = np.random.default_rng(int(x0))
        for k in range(n): u = (k + .5) / n * 2 - 1; a_ = a0 * r_.uniform(.75, 1.5); groen(((x0 + (x1 - x0) * (u + 1) / 2, y_ + 1.8 * np.sqrt(1 - u * u) - a_ * .4 - (1.5 if r_.random() < .3 else 0), a_),))
        m_ = (xx > x0 - 3) & (xx < x1 + 4) & (yy > y_ - 8) & (yy < y_ + 6); groen_ = np.isin(b, GR) & m_; q = np.roll(groen_, 1, 0) & np.isin(b, (wa, wa + 1, wa + 2, wa + 3)) & m_; b[q] = wa; q2 = np.roll(q, 1, 0) & np.isin(b, (wa + 2, wa + 3)) & (np.sin(xx * .9) > -.4); b[q2] = wa + 1
    zet(b, r, B.D, k_, 3)
    # golfjes
    gl = s.k([(178, 246, 240), (100, 218, 228), (62, 188, 216)], [(255, 214, 172), (240, 158, 146), (206, 110, 138)], [(130, 176, 232), (76, 118, 194), (46, 80, 156)]); s.kring(gl, 3, 30)
    for k, (x, y, v_) in enumerate(((14, 54, 3), (32, 58, 4), (50, 54, 3), (56, 61, 4), (92, 52, 3), (99, 57, 3), (28, 51, 2), (88, 59, 3), (156, 50, 3), (180, 50, 2), (200, 50, 2), (246, 51, 3), (44, 50, 2))):
        for i in range(-v_, v_ + 1):
            Y, X_ = y + (abs(i) > v_ * .55), (x + i) % W
            if b[Y, X_] in (wa + 2, wa + 3): b[Y, X_] = gl + k % 3
    # keien, struikjes en palmen van de kaart
    KS = Bouw(O); KEI_ = ((28, 97, 5, 5.5, .3, 4), (150, 100, 6, 7, .2, 3), (27, 96, 4, 4.5, -.3, 8), (217, 96, 5.6, 7, .3, 5), (226, 98, 3.6, 4, -.3, 9)); KEI_ = KEI_[3:]; keien(KS, KEI_, Mat(rv, 4, [.66, .46, .28])); r = reken(O, KS.D)
    for x, y, w_, h_, *_ in KEI_: b[(ell(x + w_ * .5, y + .5, w_ * 1.25, max(1.4, h_ * .18)) < 1) & (b == L)] = sg
    zet(b, r, KS.D, k_, 2)
    for x, y, x1, y1, bc, dk_, mt in ((83, 84, 90, 47, -4, 4.4, 15),):
        b[(ell(x + 9, y + .6, 11, 1.9) < 1) & (b == L)] = sg; palmboom(b, x, y, x1, y1, bc, dk_, mt, [rv, rv + 1, rv + 2, rv + 3], [gn, gn + 1, gn + 2, gn + 3], wind, .34, (rv + 1, rv + 3))
    for x, y, n in ((62, 90, 8), (122, 91, 9), (28, 88, 7), (140, 93, 8), (4, 88, 6), (212, 92, 8)):
        for i in range(n):
            Y = int(round(y - 1.2 * np.sin(np.pi * i / n))); X_ = (x + i) % W
            if b[Y, X_] == L: b[Y, X_] = sg
    v_ = b.copy(); palmboom(v_, 234, 58, 231, 37, 2, 2.6, 9, [rv, rv + 1, rv + 2, rv + 3], [gn, gn + 1, gn + 2, gn + 3], 0., .36, (rv + 1, rv + 3)); b[:] = v_
    # strijdplekken: ronde pleintjes van hetzelfde mozaiek, met lichte golven en een stenen rand
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (wt, wt + 1, wt + 2), (wt + 1, wt + 2, wt + 2, wt + 3), sg, sd, 7, .008, None, (124, 137, 151, 166, 182, 197, 211, 224) if p_ is FOE else (14, 30, 48, 82, 100, 118)); U = ell(*p_); bn = m & (U < .84); q = bn & ((((yy - p_[1]) / 6.5 * (1 - .012 * (yy - p_[1])) + .24 * np.sin((xx - p_[0]) / (4.6 + .06 * (yy - p_[1])))) % 1) > .66); b[heel(q, 8)] = wt
        ri = m & (U < .90) & (U >= .845); b[ri & (yy < p_[1])] = wt + 2; b[ri & (yy >= p_[1])] = wt; q = al & ~m & np.roll(~al, -1, 0); b[q] = k_
        if p_ is ME:
            st_ = ~al & (np.roll(al, -1, 0) | np.roll(al, 1, 1) | np.roll(al, -1, 1)) & (yy > 90); b[st_] = wt + 3
    bijwerk(b, ((208, 88, 16, 1, 9), (216, 96, 16, 1, 9), (208, 96, 8, 1, 9), (32, 64, 8, 21, 22), (0, 72, 8, 19, 18)))
    s.img = b; s.kaal = b.copy(); hemellicht(s, ((86, 9, 6), (174, 34, 9), (92, 9, 7)), (wt, gd), (wt, wt + 1), 48, ((64, 4), (84, 12), (158, 6), (170, 14), (188, 4), (240, 9)))
    return s


def strandstad():
    s = _strandstad(); beelden(s, (0, 32, 128, 40), [_strandstad(w_, g_) for w_, g_ in ((.8, 1.2), (1.6, 2.4), (2.2, 3.6))], 15, [0, 1, 2, 3, 3, 2, 1, 0], 24); s.paletten = PALET.get(s.naam); return s


# ================================================================ 4. Switi Moksi City: een warm dorp in het bos, met de reuzenboom die een heel huis omhelst
def tros(b, x, y, a, e, c, d=0, golf=6, k=0, klein=5):
    """een bladtros: lichte kop, effen flank, geschulpte schaduwrand; d = hoeveel tinten donkerder"""
    dx, dy = dx_(x) / a, (yy - y) / e; g_ = 1 + .07 * np.sin(np.arctan2(dy, dx) * golf + k * 1.9); f, l_ = ronding(dx / g_, dy / g_, LB); m = f < 1; tint(b, m, l_, [c[min(i + d, 4)] for i in (0, 1, 2, 3)], (.80, .16, -.34) if klein < 7 else (.70, .10, -.40), klein); return m


def reuzenkroon(b, x, y, a, e, c, bloem, wind=0.):
    """brede kroon uit veel grote trossen, van achter en onder naar voren en boven"""
    T = ((-.80, .42, .24, .42, 2), (.80, .46, .24, .40, 3), (-.48, .66, .26, .42, 1), (.52, .70, .26, .40, 2), (0., .72, .28, .40, 2), (-.92, .02, .20, .42, 1), (.90, .04, .22, .44, 2), (-.62, .14, .27, .46, 0), (.60, .18, .28, .46, 1), (-.22, .24, .28, .48, 0), (.22, .28, .28, .46, 1), (-.68, -.34, .27, .44, 0), (.66, -.30, .28, .44, 1), (-.36, -.46, .30, .48, 0), (.36, -.44, .30, .46, 0), (0., -.30, .30, .46, 0), (.02, -.70, .32, .42, 0))
    al = np.zeros((H, W), bool); T = [(u + wind * (.5 + .5 * np.sin(k * 1.9)) * (1 - w) / a, w, p, q, d) for k, (u, w, p, q, d) in enumerate(T)]
    for k, (u, w, p, q, d) in enumerate(T):
        dx, dy = dx_(x + u * a) / (p * a), (yy - y - w * e) / (q * e); m0 = np.hypot(dx, dy) < 1.05; z = np.roll(m0, 1, 0) & al & ~m0; b[z] = c[4]; al |= tros(b, x + u * a, y + w * e, p * a, q * e, c, d, 8, k, 7)
    r = np.random.default_rng(3)
    for k, (u, w, p, q, d) in enumerate(T):
        for _ in range(2):
            X_, Y = int(x + (u + r.uniform(-.6, .4) * p) * a), int(y + (w + r.uniform(-.5, .3) * q) * e)
            if 1 <= Y < H - 1 and al[Y, X_] and al[Y, X_ + 1]: b[Y, X_:X_ + 2] = bloem[k % 2]; b[Y + 1, X_ + 1] = c[3]
    return al


def _smeltkroes(wind=0., rook=0):
    s = start('smeltkroes', [(0, (104, 190, 222), (120, 62, 92), (6, 18, 46)), (16, (176, 228, 214), (232, 124, 84), (18, 48, 84)), (34, (226, 246, 206), (255, 204, 112), (48, 96, 116)), (48, (238, 250, 210), (255, 224, 140), (64, 116, 124)),
                             (49, (178, 220, 112), (214, 188, 88), (44, 92, 92)), (74, (150, 204, 98), (186, 160, 80), (34, 76, 84)), (111, (112, 172, 82), (124, 112, 72), (22, 54, 70))], [(98, 154, 82), (118, 100, 66), (20, 48, 64)])
    b = s.img; O = Oog(23., -22., 250.); B = Bouw(O)
    k_ = s.k([(50, 30, 48)], [(50, 22, 44)], [(8, 14, 34)])
    gn = kls(s, [(200, 236, 104), (122, 196, 82), (60, 148, 80), (30, 100, 78), (18, 62, 66)], [(244, 214, 98), (170, 160, 70), (104, 118, 72), (62, 80, 72), (36, 46, 60)], [(108, 176, 124), (58, 124, 108), (34, 86, 96), (20, 56, 78), (10, 32, 56)])
    st = kls(s, [(250, 208, 136), (224, 164, 98), (174, 114, 74), (118, 72, 62)], [(255, 204, 112), (238, 146, 74), (180, 86, 60), (112, 48, 54)], [(150, 138, 132), (110, 98, 112), (74, 66, 92), (44, 38, 68)])
    wt = kls(s, [(255, 250, 232), (230, 220, 208), (182, 168, 176)], [(255, 236, 184), (252, 192, 138), (194, 124, 114)], [(176, 194, 214), (122, 138, 172), (80, 92, 134)])
    rd = kls(s, [(244, 104, 84), (190, 62, 66), (118, 44, 60)], [(255, 116, 72), (204, 58, 58), (112, 34, 52)], [(180, 82, 100), (118, 50, 84), (64, 30, 66)])
    ra = kls(s, [(255, 234, 140), (240, 184, 86)], [(255, 240, 150), (255, 186, 80)], [(255, 236, 136), (242, 172, 76)])
    pa = kls(s, [(246, 218, 164), (214, 174, 122)], [(255, 206, 128), (216, 138, 88)], [(130, 144, 158), (86, 98, 126)])
    bz = kls(s, [(255, 170, 190)], [(255, 160, 150)], [(196, 130, 190)]); sg = s.k([(104, 160, 82)], [(122, 104, 66)], [(22, 52, 68)]); C = [gn, gn + 1, gn + 2, gn + 3, gn + 4]
    X = np.arange(W)
    # het bos rondom: verre kruinen in de nevel, daarvoor een rij donkere stammen en kruinen, elk met een eigen hoogte
    CV = [gn + 1, gn + 2, gn + 2, gn + 3, gn + 3]; b[(yy > 27) & (yy < 50)] = gn + 4
    for x, y, a in ((8, 27, 13), (30, 22, 11), (52, 28, 12), (74, 23, 12), (168, 24, 13), (190, 29, 11), (210, 22, 13), (234, 27, 12), (252, 24, 9), (150, 30, 10), (92, 29, 10)): boomkroon(b, x, y, a, CV, True)
    for x in (4, 17, 33, 47, 60, 77, 162, 178, 193, 208, 246): buis2(b, [(x, 50), (x + .5, 46), (x + .2, 41)], [1.5, 1.1, 1.1], [st + 2, st + 2, st + 3, k_], (.6, .1, -.4))
    for x, y, a in ((17, 36, 10), (42, 35, 9), (63, 37, 9), (180, 36, 10), (202, 37, 9), (243, 37, 10), (0, 39, 7), (160, 39, 7), (81, 39, 7), (222, 35, 8)): boomkroon(b, x, y, a, [gn + 1, gn + 2, gn + 3, gn + 3, gn + 4], a > 8)
    rm = np.round(50 + .9 * np.sin(X * 2 * np.pi / 51.2) + .6 * np.sin(X * 2 * np.pi / 19.7 + 1))[None]; b[yy >= rm] = L; b[yy == rm] = gn; b[(yy == rm - 1) & (np.sin(xx * 1.3) + np.sin(xx * .47) > .4)] = gn + 1
    # huizen
    def strodak(p, h, NH, w, d, sc=9.):
        x, y, z = p; y = y + .8 * np.cos(x / w * 1.4); Ho = NH * mn((d - np.abs(z)) / d, (w - np.abs(x)) / sc); return mx(mx((y - h - Ho) * .62, h - 1.6 - y - .0 * x), mx(np.abs(x) - w, np.abs(z) - d))
    def stro(kl, h, NH, w, d, seed, n=4):
        """dakbedekking van riet in overlappende lagen: elke laag een lichte rug, losse halmen en een schaduwrand eronder"""
        def tx(p, nn, li, v):
            x, y, z = p; e = (h + NH - y) / 3.7 + .10 * np.sin(x * .5) + .07 * np.sin(x * 1.3 + seed); la = np.floor(e); fr = e - la; re = (nn[0] > .45); le = nn[0] < -.45; u = np.where(re | le, z, x); hl = (np.floor(u / 1.6 + la * .5) + la * 3) % 5; tn = np.where(re, 2, np.where(le, 0, 1)); tn = np.where((fr > .74), tn + 1, tn); tn = np.where((fr < .26) & ~re & (hl != 1), tn - 1, tn); tn = np.where((hl == 0) & (fr > .3), tn + 1, tn)
            nk = y > h + NH - 1.7; tn = np.where(nk, 0, np.where(y < h - .5, 3, tn)); return li, kl + np.clip(tn, 0, n - 1)
        return tx
    def hut(sx, sy, w, h, d, NH, a, i):
        """huis van de kaart: bakstenen voet, witte muur, groene boogdeur, verlichte ramen en een schilddak van stro"""
        c, q = B.plek(sx, sy); g = B.groep(); hv = h * .26
        def mu(p, nn, li, v):
            x, y, z = p; bo, vo, re, le = zijden(nn); u = np.where(vo, x, z); st_ = np.floor(y / 1.9); vg = ((u / 4.2 + .5 * (st_ % 2)) % 1 < .2) & (y < hv - .5); v = np.where(y < hv, rd + np.where(re, 2, np.where(vg, 2, 1)), np.where(re, wt + 2, np.where(le, wt, wt + (y > h - 2.4)))); v = np.where((np.abs(y - hv) < .55), np.where(re, wt + 1, wt), v)
            for u0 in (-w * .60, w * .60): v = raam(v, vo, x, y, u0, hv + .6, w * .34, h * .40, ra, (st + 1, k_))
            v = raam(v, re | le, z, y, 0, hv + .6, d * .7, h * .40, ra, (st + 1, k_)); r_ = w * .20
            for rr, kl in ((r_ + 1.1, wt), (r_, gn + 1)): m = vo & (((np.abs(x) < rr) & (y < h * .55)) | (np.hypot(x, y - h * .55) < rr)); v = np.where(m, np.where((kl == gn + 1) & (x > r_ * .3), gn + 2, kl), v)
            v = np.where(m & (x < -r_ + 1.05), gn + 4, v); return li, v
        B.erbij(c, q, a, lambda p: doos3(p, (0, h / 2, 0), (w, h / 2, d), .3), w + d + h, Mat(wt, 3), g, hoog=h / 2, tex=mu)
        B.erbij(c, q, a, lambda p: strodak(p, h, NH, w + 2.6, d + 2.8, w * .5), w + d + NH, Mat(st, 4), g + 500, hoog=h, tex=stro(st, h, NH, w, d, i)); return c, q
    B.gr = 10; hut(222, 51.5, 13, 13.5, 7.5, 11, -.06, 1)
    # paalwoning met een dak van groen blad, een veranda en een trap
    c, q = B.plek(24, 84); a = .02; g = B.groep(); w, d, P = 15., 9., 7.; h = P + 13.; NH = 13.
    B.erbij(c, q, a, lambda p, w=w, d=d: np.min([rond(p, (x, z), 1.7, 0, P + 1, -.1) for x in (-w + 1, w - 1) for z in (-d - 2.5, d - 1)], 0), 26, Mat(st + 1, 3, [.56, .32]), g, hoog=4)
    def vl(p, nn, li, v): bo, vo, re, le = zijden(nn); u = np.where(re | le, p[2], p[0]); return li, np.where(bo, st + ((p[2] / 2.4) % 1 < .25), np.where(re, st + 3, np.where((u / 5.) % 1 < .16, st + 3, st + 2)))
    B.erbij(c, q, a, lambda p, w=w, d=d: doos3(p, (0, P + .6, -1.6), (w + 2.2, 1.4, d + 3.4), .2), 26, Mat(st, 4), g + 500, hoog=P, tex=vl)
    def wand(p, nn, li, v, w=w, d=d, h=h):
        x, y, z = p; bo, vo, re, le = zijden(nn); pl = (y / 2.8) % 1 < .30; v = np.where(vo, st + 1 + pl, np.where(re, st + 2 + pl, st + pl)); v = np.where(y > h - 2.6, np.where(re, st + 3, st + 2), v)
        for u0 in (-w * .58, w * .58): v = raam(v, vo, x, y, u0, P + 5.2, 5., 4.8, ra, (wt, k_))
        v = raam(v, re | le, z, y, 0, P + 5.2, 5., 4.8, ra, (wt, k_)); return li, deur(v, vo, x, y, 0, P + 1.8, 5., 8.6, rd, (st, k_), ra)
    B.erbij(c, q, a, lambda p, w=w, d=d, h=h: doos3(p, (0, (P + h) / 2, 0), (w - 1, (h - P) / 2, d - 1), .2), 26, Mat(st, 4), g + 1000, hoog=P + 6, tex=wand)
    B.erbij(c, q, a, lambda p, h=h, NH=NH, w=w, d=d: strodak(p, h, NH, w + 1.6, d + 3, 5.5), 34, Mat(gn, 5), g + 1500, hoog=h, tex=stro(gn, h, NH, w, d, 4, 5))
    def hek(p, w=w, d=d):
        x, y, z = p; Z = -d - 4.2; e = 1e9
        for sx_ in (-1, 1): e = mn(e, doos3(p, (sx_ * (w * .5 + 3.4), P + 6.2, Z), (w * .5 - 1.6, .7, .6), .1)); e = mn(e, np.min([doos3(p, (sx_ * u, P + 4, Z), (.75, 2.6, .6), .1) for u in (5.4, 8.8, 12.2, 15.8)], 0))
        return e
    B.erbij(c, q, a, hek, 28, Mat(st, 4, [.5, .3, .1]), g + 2000, hoog=P + 4)
    def tr(p, d=d): return np.min([doos3(p, (0, P * (3 - k) / 3 - 1.1, -d - 6.4 - k * 2.6), (4.4, 1.2, 1.5), .2) for k in range(3)], 0)
    B.erbij(c, q, a, tr, 28, Mat(st, 4), g + 2500, hoog=3, tex=lambda p, nn, li, v: (li, np.where(nn[1] > .6, st, np.where(nn[0] > .6, st + 3, st + 2))))
    # de gym: een breed huis met strodak, omarmd door de wortels van de reuzenboom, met een witte portiek
    c, q = B.plek(118, 48.5); a = .12; g = B.groep(); w, h, d, NH = 32., 10., 11., 15.
    def gm(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); u = np.where(vo, x, z); st_ = np.floor(y / 1.9); vg = ((u / 4.2 + .5 * (st_ % 2)) % 1 < .2) & (y < 4); v = np.where(y < 4.4, rd + np.where(re, 2, np.where(vg, 2, 1)), np.where(re, wt + 2, wt + (y > h - 2.4)))
        for u0 in (-23.5, -13, 13, 23.5): v = raam(v, vo, x, y, u0, 5., 5., 4.2, ra, (st + 3, k_))
        return li, v
    B.erbij(c, q, a, lambda p: doos3(p, (0, h / 2, 0), (w, h / 2, d), .3), 44, Mat(wt, 3), g, hoog=5, tex=gm)
    B.erbij(c, q, a, lambda p: strodak(p, h, NH, w + 3, d + 3, 12.), 48, Mat(st, 4), g + 500, hoog=h, tex=lambda p, nn, li, v, F=stro(st, h, NH, w, d, 7): (li, np.minimum(F(p, nn, li, v)[1] + 1, st + 3)))
    TK = [[(0, 44, 0), (3, 30, -4), (9, 23, -10), (13, 12, -16), (12, 0, -18.5)], [(2, 40, 0), (11, 28, -6), (21, 20, -13), (25, 10, -16.5), (30.5, 0, -18)], [(-1, 44, 0), (-3, 30, -4), (-9, 23, -10), (-13, 12, -16), (-11.5, 0, -18.5)], [(-2, 40, 0), (-11, 28, -6), (-21, 20, -13), (-25, 10, -16.5), (-30.5, 0, -18)], [(24, 13, -15.5), (22, 6, -17), (20.5, 0, -18)], [(-24, 13, -15.5), (-22, 6, -17), (-20.5, 0, -18)]]
    def wortel(p):
        e = staaf3(p, (0, 24, 0), (0, 52, 0), 8., 6.5)
        for k, K in enumerate(TK):
            n = len(K) - 1; dk = np.linspace(4.6, 2.0, n + 1) if k < 4 else np.linspace(1.9, 1.5, n + 1)
            for i in range(n): e = smin(e, staaf3(p, K[i], K[i + 1], dk[i], dk[i + 1]), 1.6)
        return e * .85
    def wx(p, nn, li, v): x, y, z = p; e = np.sin(x * 1.1 + y * .22 * np.sign(x)) ; return np.clip(.5 - .62 * nn[0] + .12 * nn[1] + .06, 0, 1) - .10 * ((e > .86) & (y > 8)), v
    B.erbij(c, q, a, wortel, 60, Mat(st, 4, [.62, .30, .10]), g + 1000, hoog=24, tex=wx)
    def pt(p, nn, li, v):
        x, y, z = p; bo, vo, re, le = zijden(nn); v = np.where(vo, wt, np.where(re, wt + 2, wt + 1)); e = np.hypot(x, y - 12.6); v = np.where(vo & (e < 3.9), ra + 1, v); v = np.where(vo & (e < 2.9), np.where(x < y - 12.6, gn + 1, gn + 2), v); v = np.where(vo & (np.abs(y - 8.) < .55), rd + 1, v); m = vo & (np.abs(x) < 3.3) & (y < 7.); v = np.where(m, np.where(np.abs(x) < .5, st + 3, st + 1), v); return li, np.where(m & ((y > 6) | (x < -2.3)), k_, v)
    B.erbij(c, q, a, lambda p: doos3(p, (0, 8.4, -d - 5), (5.6, 8.4, 4), .4), 28, Mat(wt, 3), g + 1500, hoog=8, tex=pt)
    B.erbij(c, q, a, lambda p: mx(np.hypot(p[0], (p[1] - 16.) * 1.15) - 6.6, mx(np.abs(p[2] + d + 5) - 4.9, 15.4 - p[1])) * .8, 28, Mat(gn, 5), g + 2000, hoog=17, tex=lambda p, nn, li, v: (li, np.where(nn[2] < -.6, gn + 3, gn + np.where((p[2] / 2.2) % 1 < .3, 2, np.where(nn[0] > .4, 2, np.where(nn[0] < -.3, 0, 1))))))
    r = reken(O, B.D, verst=170, sol=SOL); idn = r['idn']; gr = idn == -2; sch = heel(gr & (r['sch'] < .5) & (yy > rm), 6)
    # zandpaden: van de gym naar voren, met een zijtak naar de paalwoning
    mid = np.interp(yy, [50, 58, 72, 90, 112], [118, 114, 103, 101, 108]); hw = np.interp(yy, [50, 56, 72, 90, 112], [5, 6, 8.5, 13, 19]) + 1. * np.sin(yy * .3) + .5 * np.sin(yy * .8); e = np.abs(xx - mid) - hw; y2 = 93 + 1.6 * np.sin(xx * .07); e2 = np.where((xx > 18) & (xx < 104), np.abs(yy - y2) - 4.6 - .6 * np.sin(xx * .3), 9.); e3 = (np.hypot((xx - 22) / 12., (yy - 94) / 5.) - 1) * 5; e = mn(mn(e, e2), e3); pad = gr & (e < 0) & (yy > rm); b[pad] = pa; b[pad & (e > -1.5)] = pa + 1; q = ~pad & (np.roll(pad, -1, 1) | np.roll(pad, 1, 1)) & gr & (yy > 54); b[q & (np.sin(yy * 1.7) > -.3)] = gn + 1
    for x, y in ((108, 65), (99, 72), (106, 79), (95, 86), (108, 92), (98, 99), (116, 104), (60, 93), (78, 95), (40, 95)): q = (yy == y) & (xx >= x) & (xx < x + 3) & pad; b[q] = pa + 1; b[(yy == y + 1) & (xx == x + 1) & pad] = pa + 1
    b[sch & ~pad] = sg; b[sch & pad] = pa + 1; zet(b, r, B.D, k_, 2)
    # vijver met een oever van zand
    vy = lambda gr_: ell(180, 104.5, 40 + gr_, 6.4 + gr_ * .7) / (1 + .05 * np.sin(3 * np.arctan2((yy - 104.5) / 6.4, dx_(180) / 40.) + 1) + .03 * np.sin(5 * np.arctan2((yy - 104.5) / 6.4, dx_(180) / 40.))) < 1
    b[vy(2.4)] = pa + 1; b[vy(1.4)] = pa; v_ = vy(0); wa = s.k([(130, 222, 228), (64, 178, 208), (38, 128, 170)], [(255, 214, 140), (216, 132, 98), (150, 80, 88)], [(110, 170, 210), (46, 98, 150), (28, 64, 114)]); b[v_] = wa + 1; b[v_ & ~np.roll(v_, 2, 0)] = wa + 2
    gl = s.k([(178, 240, 236), (104, 204, 220), (64, 178, 208)], [(255, 232, 164), (240, 170, 112), (216, 132, 98)], [(150, 200, 230), (76, 132, 184), (46, 98, 150)]); s.kring(gl, 3, 28)
    for k, (x, y, n) in enumerate(((152, 104, 4), (170, 108, 5), (182, 102, 4), (198, 106, 5), (210, 103, 3), (164, 101, 3))):
        for i in range(-n, n + 1):
            Y = y + (abs(i) > n * .55)
            if v_[Y, x + i] and b[Y, x + i] == wa + 1: b[Y, x + i] = gl + k % 3
    # tonnen, waslijn, bomen, struiken en keien van de kaart
    M = Bouw(O); M.gr = 700
    def ton(sx, sy, y0):
        c, q = M.plek(sx, sy); w, h_ = 4.6, 9.4
        def tx(p, nn, li, v): y = (p[1] - y0) / h_; hk = np.arctan2(p[0], -p[2]); return li + .04 - .15 * (np.abs((hk * 1.9 + .3) % 1 - .5) > .41), np.where(nn[1] > .7, np.where(np.hypot(p[0], p[2]) < w * .60, st + 1, st), np.where((np.abs(y - .25) < .07) | (np.abs(y - .75) < .07), wt + 2, v))
        M.erbij(c, q, 0, lambda p: draai3(p - np.array([0, y0, 0])[:, None], [(w * .74, 0), (w * .95, h_ * .25), (w, h_ * .5), (w * .95, h_ * .75), (w * .74, h_), (w * .62, h_ + .4)]) * .9, 10 + y0, Mat(st, 4, [.64, .44, .26]), hoog=y0 + 5, tex=tx)
    ton(50, 84, 0); ton(59.5, 85, 0); ton(54.8, 84.5, 9.4)
    c, q = M.plek(66, 68); LA = .10
    M.erbij(c, q, LA, lambda p: np.min([mx(np.hypot(p[0] - u, p[2]) - .95, mx(p[1] - 19, -p[1])) for u in (-14, 14)] + [doos3(p, (u, 1, 0), (1.8, 1.2, 1.8), .3) for u in (-14, 14)], 0), 26, Mat(st, 4, [.6, .4, .2]), 800, hoog=10, tex=lambda p, nn, li, v: (li, np.where(p[1] < 2.3, wt + (li < .5), v)))
    M.erbij(c, q, LA, lambda p: mx(np.hypot(p[1] - 17.6 + 1.3 * (1 - (p[0] / 14) ** 2), p[2]) - .5, np.abs(p[0]) - 14), 26, Mat(k_, 1, [0]), 801, rand=False, hoog=17, werp=False)
    for i, (u, kl, br_, lg) in enumerate(((-8.6, rd, 3.2, 8.), (0., wt, 2.7, 9.5), (8.4, st, 3.6, 8.5))):
        bol_ = lambda y, u=u, i=i: wind * 1.5 * np.clip((16.2 - y) / 9., 0, 1.2) ** 1.5 * (1 + .3 * np.sin(i * 2)); 
        def doek(p, u=u, br_=br_, lg=lg, i=i, bol_=bol_):
            x, y, z = p; zb = .9 * np.sin((x - u) * 1.3 + i + (16 - y) * .15) * np.clip((16.4 - y) / 6, .2, 1); x2 = x - bol_(y) * .8; lf = mx(np.abs(x2 - u) - br_, mx(y - 16.4, 16.4 - lg + .6 * np.sin(x * 1.5 + i) - y)); 
            if i == 0: lf = mn(lf, mx(np.abs(x2 - u) - br_ - 1.9, mx(y - 16.4, 13.2 + .3 * np.abs(x2 - u) - 1. - y)))
            return mx(np.abs(z - zb + bol_(y)) - .7, lf) * .6
        def dt(p, nn, li, v, u=u, kl=kl, i=i, bol_=bol_):
            x, y, z = p; pl = np.cos((x - bol_(y) * .8 - u) * 1.3 + i); t = (pl > .35).astype(int); v = kl + t
            if i == 2: v = np.where(np.abs((y - 8) % 4 - 2) < .9, rd + t, ra + t)
            return li, v
        M.erbij(c, q, LA, doek, 26, Mat(kl, 3), 802 + i, hoog=12, tex=dt)
    KEI_ = ((139, 95, 5.5, 7, .3, 3), (147, 97, 3.4, 4, -.4, 8), (232, 95, 5, 6.5, .4, 5), (81, 88, 3.6, 4, .2, 12)); keien(M, KEI_[:3], Mat(st, 4, [.66, .46, .28])); r = reken(O, M.D); sch = heel((r['idn'] == -2) & (r['sch'] < .5) & (yy > 56), 5); b[sch & np.isin(b, (L, gn, gn + 1))] = sg; b[sch & (b == pa)] = pa + 1; zet(b, r, M.D, k_, 2)
    def boom(x, voet, y, a_): b[(ell(x + a_ * .6, voet + .4, a_ * 1.2, a_ * .24) < 1) & np.isin(b, (L, gn + 1))] = sg; buis2(b, [(x - .5, voet), (x + .2, voet - 5), (x, y)], [a_ * .20, a_ * .14, a_ * .13], [st + 1, st + 2, st + 3, st + 3], (.62, .10, -.4), yy <= voet); boomkroon(b, x, y, a_, C, a_ > 6)
    boom(178, 53, 41, 7.5); boom(196, 52, 42, 6.)
    for x, y, a_ in ((6, 104, 5.5), (131, 110, 4.5)):
        b[(ell(x + a_ * .5, y + .4, a_ * 1.35, a_ * .34) < 1) & (b == L)] = sg; trossen(b, [(x - a_ * .55, y - a_ * .40, a_ * .62, a_ * .50), (x + a_ * .55, y - a_ * .38, a_ * .58, a_ * .48), (x, y - a_ * .72, a_ * .72, a_ * .60)], [gn, gn + 1, gn + 2, gn + 3, gn + 4], (.74, .30, -.12, -.55), (.07, 7), 1)
        for u, w_ in ((-.5, -.5), (.1, -1.), (.55, -.45)): b[int(y + w_ * a_), int(x + u * a_):int(x + u * a_) + 2] = bz
    for x, y, h_ in ((76, 80, 5), (68, 99, 5), (126, 95, 5), (222, 92, 5), (16, 60, 4), (30, 105, 5), (242, 108, 5), (85, 60, 4), (240, 88, 4)): b[(ell(x + h_ * .3, y + .4, h_ * .8, max(1, h_ * .16)) < 1) & (b == L)] = sg; sprietjes(b, x, y, h_, (gn, gn + 1, gn + 3), 5)
    # strijdplekken: graszoden op donkere bosgrond, met klaver en witte bloemetjes
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (gn, gn + 1, gn + 2), (st + 1, st + 2, st + 2, st + 3), sg, sd, 8, .018, ((gn + 1, gn + 2, gn + 3), 4)); q = al & ~m & np.roll(~al, -1, 0); b[q] = st + 3
        for u, v, c_ in ((-.62, .30, 0), (-.30, -.45, 1), (.02, .42, 0), (.34, -.10, 1), (.68, .18, 0), (-.10, -.05, 1), (.55, -.55, 0), (-.72, -.20, 1), (.80, -.22, 1)):
            x, y = int(p_[0] + u * p_[2]), int(p_[1] + v * p_[3])
            for dx, dy in ((0, 0), (1, 0), (2, -1), (3, -1), (5, 0), (6, 0)):
                if y + dy < H and m[y + dy, x + dx]: b[y + dy, x + dx] = gn + 2 if c_ == 0 else gn
        for u, v in ((-.45, .10), (.22, -.55), (.50, .45), (-.12, .62)):
            x, y = int(p_[0] + u * p_[2]), int(p_[1] + v * p_[3])
            if y < H - 1 and m[y + 1, x]: b[y, x:x + 2] = wt; b[y + 1, x:x + 2] = gn + 2
    reuzenkroon(b, 119, 11, 45, 16, C, (bz, ra), wind)
    s.img = b; s.kaal = b.copy(); hemellicht(s, ((196, 8, 6), (182, 17, 9), (56, 8, 7)), (wt, ra), (wt, wt + 1), 48, ((30, 4), (44, 9), (66, 4), (172, 5), (196, 6), (216, 3), (232, 9)))
    return s


def smeltkroes():
    s = _smeltkroes(); st_ = [_smeltkroes(k) for k in (1., 2.)]; beelden(s, (64, 0, 104, 32), st_, 24, [0, 1, 2, 2, 1, 0], 50); beelden(s, (48, 48, 40, 24), st_, 12, [0, 1, 2, 1], 20); s.paletten = PALET.get(s.naam); return s


SCENES = [starttown, havenstad, strandstad, smeltkroes]


def main():
    """vel: per scene dag, avond en nacht op 3x, en de dag in het gevechtsscherm met een grote en een kleine Pokemon"""
    from finale_fire import gevecht
    n = [f.__name__ for f in SCENES]; B, Hh = 720, 336; v = Image.new('RGB', (5 * (B + 8) + 8, len(n) * (Hh + 26) + 8), (24, 20, 28)); d = ImageDraw.Draw(v)
    for i, q in enumerate(n):
        y = 8 + i * (Hh + 26); im = [Image.open(f'{HIER}/beeld/{q}_{t}.png').convert('RGB').crop((0, 0, 240, 112)) for t in ('dag', 'avond', 'nacht')]; im += [gevecht(im[0], 'charizard', 'tyranitar'), gevecht(im[0], 'sandygast', 'growlithe')]
        for j, (a, lab) in enumerate(zip(im, ('dag', 'avond', 'nacht', 'gevecht, groot', 'gevecht, klein'))): d.text((8 + j * (B + 8), y), f'{q}: {lab}', fill=(255, 226, 150)); v.paste(a.resize((B, Hh), 0), (8 + j * (B + 8), y + 14))
    v.save(f'{HIER}/vel_g3_steden.png'); print('vel_g3_steden.png', v.size)


if __name__ == '__main__': main()
