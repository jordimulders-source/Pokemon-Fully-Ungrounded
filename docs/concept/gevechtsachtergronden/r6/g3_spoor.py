"""Ronde 6, reeks 3, groep spoor: Riel Road (spoorroute), Rusty Rails (spoortunnel), Corriente Walk (rivierroute) en Mercanoa (rivierdorp).
Toren, schraagbrug, kar, brug, paalhuizen en kano's zijn driedimensionaal gebouwd en doorgerekend (gereedschap uit g3_oud.py); rails en bielzen volgen een
bocht op de grond en worden met dezelfde camera getekend. Gebruik: python3 bouw.py g3_spoor [scene]; daarna python3 g3_spoor.py voor het vel met gevechtsscherm"""
import numpy as np
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../tools/grounded')]
from gevechtsachtergronden import Scene, schijf, heel, wn, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, omtrek, WEG
from droom import golfjes, kls, ell, tint, trossen, plaat, boomkroon, buis2, kei2, wand2
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, draai3, veel, smin, schoon, op
from g3_oud import (start, Oog, reken, zet, metsel, draai, gevel, mosrand, bosvoet, hemel, loof, richels, begroei, graspol, struikje, polletjes, blokvoet, blokken)

PALET = {}
PALET['rivierdorp'] = [[1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15], [1, 21, 22, 23, 24, 25, 26, 27, 28, 33, 35, 36, 41, 42], [1, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 29, 30], [1, 8, 9, 10, 11, 18, 19, 22, 24, 33, 37, 38, 39, 40]]
PALET['rivierroute'] = [[1, 2, 3, 4, 10, 11, 12, 13, 27, 28, 31, 32, 33, 34], [1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 17, 22, 24], [1, 3, 5, 6, 7, 8, 9, 14, 15, 16, 17, 26, 35, 36], [1, 2, 12, 18, 19, 20, 21, 27, 28, 29, 30, 31, 32, 33]]
PALET['spoortunnel'] = [[1, 3, 4, 5, 6, 7, 11, 12, 13, 14, 15, 16, 17, 18], [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 30], [1, 3, 5, 6, 7, 13, 14, 15, 16, 17, 18, 19, 20, 21], [1, 4, 5, 12, 13, 14, 15, 16, 23, 24, 26, 27, 28, 30]]
PALET['spoorroute'] = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 19, 26, 34, 35], [12, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 29], [1, 2, 8, 9, 10, 11, 12, 13, 14, 29, 30, 31, 32, 33], [1, 6, 7, 8, 9, 10, 11, 15, 16, 17, 18, 29, 30, 33]]


# ================================================================ gereedschap
def spoorlijn(O, scherm, n=16):
    """bocht op de grond door schermpunten (x, y): punten op vaste afstand met de richting dwars op het spoor. Geeft (punten, dwars, afgelegde weg)"""
    q = np.array(boog([O.grond(x, y)[[0, 2]] for x, y in scherm], n)); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; s_ = np.arange(0, d[-1], .06); p = np.stack([np.interp(s_, d, q[:, i]) for i in (0, 1)], 1); t = np.gradient(p, axis=0); t /= np.hypot(*t.T)[:, None]; return p, np.stack([t[:, 1], -t[:, 0]], 1), s_


def spoor(b, O, baan, hout, staal, sch, y=0., breed=1.22, spoor_=.72, stap=.78, dik=.13, plek=None, glans=None, tot=99.):
    """bielzen en rails in perspectief. hout = (kop, vlak, zijkant, kern), staal = (glans, vlak, zijkant, voet). Elke biels heeft een bovenvlak met een lichte achterrand, een
    voorkant en een slagschaduw; elke rail een blinkende kop, een flank en een schaduw op de bielzen. Ver weg gaan de bielzen op in een doorlopende bruine baan"""
    p, d, s_ = baan; plek = np.ones((H, W), bool) if plek is None else plek; P = lambda i, u, h: O.scherm(p[i, 0] + d[i, 0] * u, y + h, p[i, 1] + d[i, 1] * u); n = len(p); r = np.random.default_rng(4); st = int(round(stap / .06))
    for i in range(n - 1 - (n - 1) % st, 0, -st):
        if p[i, 1] > tot or p[i, 1] < 2: continue
        m_ = O.f / p[i, 1]; j = max(i - int(round(stap * .52 / .06)), 0); a, c = breed * r.uniform(.94, 1.05), breed * r.uniform(.94, 1.05); T = [P(i, -a, dik), P(i, c, dik), P(j, c, dik), P(j, -a, dik)]; V = [T[3], T[2], P(j, c, 0), P(j, -a, 0)]
        if not y and m_ * stap * O.eh / p[i, 1] < 1.9: q = vlak([P(i, -a, dik), P(i, c, dik), P(j, c, 0), P(j, -a, 0)]) & plek; b[q] = hout[2] if (i // st) % 2 else hout[1]; continue
        q = vlak([(x + m_ * .10, y_ + m_ * .03) for x, y_ in V[:2]] + [(x + m_ * .16, y_ + m_ * .07) for x, y_ in V[2:]]) & plek; b[q] = sch
        q = vlak(V) & plek; b[q] = hout[3] if m_ > 9 else hout[2]; t = vlak(T) & plek; b[t] = hout[1]; k = t & ~np.roll(t, 1, 0); b[k] = hout[0]; k = t & (dx_(T[1][0]) > -max(1.2, m_ * .10)); b[k] = hout[2]
        if m_ > 11:                                                                            # nerf: een enkele gebogen lijn in de lengte
            u0, u1 = sorted(r.uniform(-.9, .9, 2) * a); q = lijn([P((i + j) // 2, u, dik) for u in np.linspace(u0, u1 + .3, 5)]) & t & ~k; b[q] = hout[2]
    for z in (-1, 1):
        L_ = lambda u, h: [P(i, z * spoor_ + u, h) for i in range(n - 1, -1, -2) if 2 < p[i, 1] < tot]; h1 = dik + .20
        band = lambda u0, h0, u1, h1: vlak(L_(u0, h0) + L_(u1, h1)[::-1]) | lijn(L_(u0, h0))
        dichtbij = np.interp(xx, *zip(*sorted((P(i, 0, 0)[0], O.f / p[i, 1]) for i in range(0, n, 4)))) if y else (yy - O.yh) / O.eh
        q = band(-.02, dik, .17, dik) & plek & (dichtbij > 6); b[q & np.isin(b, hout[:3])] = hout[3]
        q = band(-.055, h1, -.055, dik) & plek & (dichtbij > 7); b[q] = staal[2]; q = band(.055, h1, .055, dik) & plek; b[q] = staal[3] if z else staal[2]
        q = band(-.055, h1, .055, h1) & plek; b[q] = staal[1]; k = lijn(L_(-.03, h1)) & plek; b[k] = staal[0]
        if glans is not None:                                                                  # een lichtje dat langzaam over de railkop loopt
            for i in range(0, n, 1):
                if 2 < p[i, 1] < tot: X, Y = P(i, z * spoor_ - .03, h1); X, Y = int(round(X)), int(round(Y)); f = int(s_[i] / .9) % 14; 
                else: continue
                if f < 6 and 0 <= Y < H and k[Y, X % W]: b[Y, X % W] = glans + f


def dekspoor(b, O, a, e, y, hout, staal, k_, w=1.15, sp=.50, rw=.66):
    """bovenkant van een brug op hoogte y van a naar e: bielzen met kieren, hun kopse kanten langs de rand, en twee rails met een blinkende kop en een donkere voet. Alles per kolom, dus
    zonder haperingen in de lijnen"""
    a, e = np.array(a, float), np.array(e, float); L_ = np.hypot(*(e - a)); r_ = (e - a) / L_; n_ = np.array([r_[1], -r_[0]]); n_ = n_ if n_[1] < 0 else -n_
    X = (np.arange(W) + 8) % W - 8 + .5; k = (X - O.cx) / O.f; lijn_ = {}
    def rij(u):                                                                                  # waar de lijn op dwarsplek u (naar de kijker toe positief) een kolom snijdt
        q = a + n_ * u; s_ = (k * q[1] - q[0]) / (r_[0] - k * r_[1]); z = q[1] + s_ * r_[1]; return O.yh + O.f * (O.eh - y) / z, s_, O.f / z
    ya, sa, ma = rij(-w); yv, sv, mv = rij(w); ok = (sv > 0) & (sa < L_) & (sv < L_ + .3)
    for x in np.nonzero(ok)[0]:
        A, V = int(round(ya[x])), int(round(yv[x]))
        for Y in range(A, V + 1):
            t_ = (Y - ya[x]) / max(yv[x] - ya[x], .1); s_ = sa[x] + (sv[x] - sa[x]) * np.clip(t_, 0, 1); f = s_ / sp % 1; px = 1 / (mv[x] * sp); b[Y, x] = k_ if f > .74 else hout[0] if f < px * 1.02 else hout[2] if int(s_ / sp) % 3 == 1 else hout[1]
        f = sv[x] / sp % 1; px = 1 / (mv[x] * sp)
        for q in range(1, 3): b[V + q, x] = hout[3] if f > .74 or q == 2 and f > .74 - px else hout[1] if f < px * 1.02 and q == 1 else hout[2]
    for u in (-rw, rw):
        yr, sr, mr = rij(u)
        for x in np.nonzero(ok)[0]: Y = int(round(yr[x])); b[Y - 1, x] = staal[0] if int(sr[x] / 1.7) % 4 else staal[1]; b[Y, x] = staal[2]; b[Y + 1, x] = np.where(b[Y + 1, x] == k_, k_, hout[3]) if u > 0 else b[Y + 1, x]


def rond3(c, r_, h, taps=0.): return lambda p: np.maximum(np.hypot(p[0] - c[0], p[2] - c[2]) - r_ * (1 - taps * (p[1] - c[1]) / h), np.abs(p[1] - c[1] - h / 2) - h / 2)


def grasveld(b, rijen, h, c, seed, zw=0., plek=None):
    """veld hoog gras: rijen spitse bladen van achter naar voren, elk blad met een lichte linkerkant en een donkere rechterkant, en donker tussen de voeten. c = (licht, basis, donker);
    zw = hoe ver de wind de punten opzij duwt; elke rij wiegt iets later"""
    r = np.random.default_rng(seed); plek = np.ones((H, W), bool) if plek is None else plek
    for j, (x0, x1, y) in enumerate(rijen):
        X = np.arange(x0, x1 + .1, 3.4) + r.uniform(-.6, .6, len(np.arange(x0, x1 + .1, 3.4))); L_ = h * r.uniform(.72, 1.15, len(X)); B_ = r.uniform(-1.8, 1.8, len(X)); Y_ = y + 1.2 * np.sin(X * .35 + j * 2)
        for k in r.permutation(len(X)):
            l_ = L_[k] * (1 - .30 * abs(2 * k / max(len(X) - 1, 1) - 1) ** 3); bo_ = B_[k] + zw * (1 + .3 * np.sin(j * 1.7 + X[k] * .15)); n = int(round(l_)); v = int(round(Y_[k]))
            for q in range(n + 1):
                f = q / n; u = X[k] + bo_ * f ** 1.7; w = 2.5 * (1 - f) ** .75; Y = v - q
                if not 0 <= Y < H: continue
                li, re_ = int(round(u - w * .5)), int(round(u + w * .5))
                for x in range(li, re_ + 1):
                    if plek[Y, x % W]: b[Y, x % W] = c[2] if (x == re_ and re_ - li > 1) or q < 1 else c[0] if x == li and q > 1 else c[1] if re_ - li > 0 else c[0]


def kiezels(b, plekken, c, sch, vrij):
    """kleine keien met een lichte kop, een donkere rechterkant en een schaduw: (x, y, breed)"""
    V = {2: ("ab", "bc"), 3: (".a.", "abc"), 4: (".aa.", "abbc"), 5: (".aab.", "aabbc", "bbbcc")}
    for x, y, w in plekken:
        v = V[w]; q = (yy == y + 1) & (dx_(x) >= 1) & (dx_(x) <= w) | (yy == y) & (dx_(x) == w); b[q & vrij] = sch
        for j, s_ in enumerate(v):
            for i, k in enumerate(s_):
                Y = y - len(v) + 1 + j
                if k != '.' and 0 <= Y < H and vrij[Y, (x + i) % W]: b[Y, (x + i) % W] = c['abc'.index(k)]


def breuken(b, r, D, BL, c, k_, steil=False):
    """een schuine breuk met een lichte onderlip over elke kei, na het zetten getekend zodat de lijn heel blijft"""
    for i, d in D:
        m = (r['idn'] == i) & (b != k_); x, y, w, h = BL[i - D[0][0]][:4]
        if w < 10: continue
        v = 1 if i % 2 else -1; p = [(x - v * w * .48, y - h * .50), (x - v * w * .20, y - h * .60), (x + v * w * .02, y - h * .38), (x + v * w * .24, y - h * .42)]
        if steil: p = [(x - v * w * .10, y - h * 1.05), (x - v * w * .02, y - h * .76), (x - v * w * .14, y - h * .54), (x - v * w * .06, y - h * .30)]
        L_ = lijn(boog(p, 8)) & m; o = np.roll(L_, 1, 0) & m & ~L_; b[o] = np.where((b[o] > c) & (b[o] < c + 4), b[o] - 1, b[o]); b[L_] = np.minimum(b[L_] + 2, c + 3)
        if w > 14 and not steil: L_ = lijn(boog([(x + w * .06, y - h * .10), (x + w * .16, y - h * .22), (x + w * .34, y - h * .20)], 6)) & m; b[L_] = np.minimum(b[L_] + 1, c + 3)


# ================================================================ 1. Riel Road: het spoor zwaait langs de oude ronde toren het bos in
def spoorroute():
    s = start('spoorroute', [(0, (104, 178, 220), (118, 92, 160), (12, 20, 62)), (26, (190, 224, 224), (248, 160, 122), (38, 54, 108)), (44, (244, 238, 200), (255, 220, 150), (84, 100, 148)),
                             (46, (228, 206, 132), (240, 178, 102), (74, 82, 132)), (76, (222, 196, 114), (222, 150, 88), (58, 66, 115)), (111, (200, 168, 90), (170, 100, 76), (38, 44, 84))], [(170, 138, 78), (134, 78, 70), (28, 34, 72)])
    b = s.img; O = Oog(3., 37., 170.)
    k_ = s.k([(52, 40, 50)], [(62, 32, 52)], [(12, 14, 40)])
    st = kls(s, [(246, 240, 238), (206, 200, 212), (164, 158, 182), (118, 112, 146), (82, 76, 112)], [(255, 224, 190), (238, 176, 158), (186, 124, 142), (128, 80, 120), (84, 50, 90)], [(174, 182, 222), (124, 134, 188), (84, 94, 152), (56, 62, 118), (34, 40, 86)])
    bo = kls(s, [(172, 180, 84), (112, 138, 70), (70, 102, 66), (42, 70, 60)], [(242, 172, 82), (172, 112, 66), (112, 72, 64), (66, 44, 58)], [(70, 104, 124), (46, 74, 102), (30, 50, 80), (18, 30, 60)])
    ro = kls(s, [(250, 202, 166), (234, 156, 122), (200, 112, 96), (146, 76, 80)], [(255, 196, 140), (244, 142, 100), (194, 90, 88), (126, 54, 78)], [(140, 130, 180), (104, 94, 150), (72, 64, 118), (44, 40, 86)])
    ho = kls(s, [(208, 146, 96), (168, 108, 72), (124, 74, 60), (80, 48, 52)], [(246, 164, 100), (196, 108, 76), (136, 66, 68), (84, 40, 58)], [(106, 108, 150), (76, 76, 122), (52, 52, 94), (32, 32, 68)])
    sl = kls(s, [(240, 246, 250), (160, 174, 200), (100, 108, 144), (60, 58, 90)], [(255, 232, 190), (206, 158, 162), (132, 92, 128), (74, 46, 80)], [(176, 194, 236), (108, 124, 180), (64, 76, 132), (34, 38, 82)])
    gl = s.k([(240, 246, 250)] * 3 + [(255, 255, 255), (206, 226, 246), (240, 246, 250)], [(255, 232, 190)] * 3 + [(255, 255, 236), (255, 206, 150), (255, 232, 190)], [(176, 194, 236)] * 3 + [(232, 242, 255), (140, 158, 212), (176, 194, 236)]); s.kring(gl, 6, 26)
    sg = s.k([(188, 156, 88)], [(152, 92, 74)], [(36, 44, 84)]); zl = s.k([(244, 224, 154)], [(255, 196, 118)], [(92, 102, 144)])
    gs = kls(s, [(206, 206, 98), (158, 158, 74)], [(250, 190, 88), (188, 122, 70)], [(94, 118, 138), (62, 82, 114)])
    # het bos: eerst de rij in de verte, dan de losse kronen aan weerszijden van de open plek waar het spoor verdwijnt
    LF = [bo, bo + 1, bo + 2, bo + 3, k_]
    b[(yy > 36 + 2.4 * np.sin(xx * 2 * np.pi / 64) + 1.5 * np.sin(xx * 2 * np.pi / 36.6 + 1)) & (yy < 46)] = bo + 3
    for x, y, a in ((98, 35, 6.5), (121, 36, 7), (109, 37, 6.5), (148, 35, 7.5), (161, 37, 6.5), (84, 36, 7), (103, 42, 4.5), (116, 43, 4), (155, 43, 4.5)): boomkroon(b, x, y, a, LF)
    b[(yy > 22) & (yy < 46) & ((dx_(30) > -60) & (dx_(30) < 52) | (dx_(210) > -34) & (dx_(210) < 60))] = k_
    for x, y, a, e, sd, n in ((52, 11, 15, 11, 1, 9), (22, 9, 16, 12, 2, 9), (248, 12, 17, 13, 3, 9), (219, 9, 15, 11, 4, 9), (194, 15, 14, 11, 5, 8), (76, 21, 12, 10, 6, 8), (172, 22, 12, 10, 7, 8)): loof(b, x, y, a, e, LF, sd, n)
    ST = [(66, 47), (40, 48), (14, 47), (246, 48), (223, 47), (203, 49), (180, 47), (84, 46)]
    for x, v in ST: buis2(b, [(x + .6, v + 2), (x + .2, v - 3), (x - .4, 30)], [3.6, 2.2, 1.9, 1.8], [ho, ho + 1, ho + 2, ho + 3, k_], (.70, .30, -.10, -.45), yy <= v)
    for x, y, a, e, sd, n in ((66, 32, 13, 9.5, 11, 8), (85, 34, 9, 7, 18, 6), (41, 29, 15, 11, 13, 9), (14, 30, 16, 12, 15, 10), (246, 30, 16, 12, 17, 10), (223, 28, 14, 10.5, 16, 9), (203, 32, 13, 10, 14, 8), (180, 34, 11, 8.5, 12, 7)): loof(b, x, y, a, e, LF, sd, n)
    bosvoet(b, bo, 46, [(28, 44, 4), (54, 44.5, 3.4), (76, 44, 3.6), (100, 44.6, 2.8), (156, 44.6, 3), (170, 44, 4), (192, 44.5, 3.6), (213, 44, 4.4), (234, 44.6, 3.8), (2, 44, 4.4)], [bo, bo + 1, bo + 2, bo + 3, bo + 3], bo + 3)
    # de toren: rond, taps, met een zware kraag en een donkere deur
    G = [.76, .56, .39, .24]; g = O.grond(134, 52); q_ = g[2] / O.f; R, HT = 10.6 * q_, 39 * q_; g[1] = .24 * R
    def tor(p, n, li):
        q = kant(p) - g[:, None]; h = np.arctan2(q[0], -q[2]); px = q_; v = np.full(len(li), -1); u = h * R; de = np.maximum(np.abs(u + 3.4 * px) - 3.0 * px, q[1] - 12 * px); lat = np.maximum(np.abs(u + 3.4 * px) - 5 * px, np.abs(q[1] - 13.6 * px) - 1.5 * px)
        li = .10 + .80 * li + .14 * np.clip(-h - .5, 0, .6) + 1.05 * metsel(u, q[1], px / np.clip(np.cos(h), .35, 1), px, 71, 5.2 * px, 8.4 * px, .94, .10, .10); li = np.where(lat < 0, .7 + .15 * (q[1] > 14 * px), li); v[de < 0] = k_; v[(de < 0) & (u < -5.2 * px)] = st + 4; return li, v
    def mos_(p, n, li):
        q = kant(p) - g[:, None]; h = np.arctan2(q[0], -q[2]); rr = np.hypot(q[0], q[2]) / R; bo_ = q[1] > HT + 3.9 * q_; v = np.full(len(li), -1); gm = bo_ & (rr < .84); v[gm] = np.where((rr > .70) & (q[2] < 0), gs, np.where((rr > .66) & (q[2] > 0), bo + 1, gs + 1))[gm]; vg = ((h * 2.1 + .3) % 1 < .10) & ~bo_ & (np.abs(q[1] - HT - 1.5 * q_) < 1.7 * q_)
        return np.where(bo_, .95, li + .06 - .22 * vg), v
    kant = lambda p: np.stack([p[0], p[1] - .34 * (p[2] - g[2]), p[2]])                         # een tikje van bovenaf gezien, zoals op de kaart: je kijkt op het begroeide dak
    D = [Ding(lambda p: (rond3(g, R * 1.12, HT, .22)(kant(p))) * .8, g + (0, HT / 2, 0), HT * .62, Mat(st, 5, G, tex=tor), groep=1),
         Ding(lambda p: rond3(g + (0, HT - 2 * q_, 0), R * 1.10, 6.4 * q_, -.06)(kant(p)) * .8 - .02, g + (0, HT + 1 * q_, 0), R * 1.5, Mat(st, 5, [.70, .50, .35, .22], tex=mos_), groep=2)]
    BL = [(53, 57, 15, 13, 12, .4, 0), (65, 60, 8, 6, 7, -.3, 0), (222, 56, 17, 14, 13, .3, 0), (238, 60, 9, 7, 7, .5, 0), (12, 76, 23, 19, 18, .35, 0), (31, 80, 11, 9, 9, -.2, 0), (222, 99, 14, 11, 11, .4, 0), (58, 83, 13, 10, 10, .2, 0)]
    D += blokken(O, ro, BL, [.68, .46, .28], 1, soort=2)
    for d in D[2:]: d.mat = Mat(ro, 4, [.66, .44, .26])
    r = reken(O, D, 200.); gr = (r['idn'] == -2) & (yy >= 46)
    # grindbed en spoor
    baan = spoorlijn(O, [(206, 128), (161, 111), (137, 102), (110, 88.5), (94, 76), (87, 66), (88, 57), (97, 51), (111, 47.2), (122, 45.8)])
    p, d, s_ = baan; X, Z = r['p'][0], r['p'][2]; af = np.full((H, W), 9.)
    for i in range(0, len(p), 3): af = np.minimum(af, np.hypot(X - p[i, 0], Z - p[i, 1]))
    bed = gr & (af < 1.62 + .10 * np.sin(Z * 2.3) + .08 * np.sin(Z * 5.1 + X * 3)); b[bed] = sg
    rg = np.random.default_rng(2)
    for _ in range(150):                                                                       # losse kiezels in groepjes langs het bed
        i = int(rg.integers(0, len(p))); z_ = rg.choice([-1, 1]); u = z_ * rg.uniform(1.42, 1.9); x, y = O.scherm(p[i, 0] + d[i, 0] * u, 0, p[i, 1] + d[i, 1] * u); w = 1 + (y > 66) + (y > 90)
        if 54 < y < 109 and np.sin(s_[i] * 1.5 + z_) > -.1: X_ = np.arange(int(x), int(x) + w); b[int(y), X_] = zl if rg.random() < .6 else ro; b[int(y) + 1, X_] = ho + 1
    sch = gr & (r['sch'] < .5); b[sch] = sg; blokvoet(b, BL, sg, gr)
    spoor(b, O, baan, (ho, ho + 1, ho + 2, ho + 3), (sl, sl + 1, sl + 2, sl + 3), ho + 3, plek=yy > 45, glans=gl)
    zet(b, r, D, k_, 7); breuken(b, r, list(enumerate(D))[2:], BL, ro, k_)
    # gras op de toren
    for x, y, h in ((129, 7, 3), (138, 8, 3)): graspol(b, x, y, h, (gs, gs + 1, bo + 1), 0, yy < 9)
    vrij = (b == L) & (yy > 47)
    for x, y, a in ((35, 58, 4.4), (120, 56, 3.4), (150, 52, 3.2), (208, 54, 4), (236, 88, 5)): struikje(b, x, y, a, [bo, bo + 1, bo + 2, bo + 3], sg, vrij)
    GR = (gs, gs + 1, bo + 1); vrij = (b == L) & (yy > 50)
    polletjes(b, ((20, 56), (40, 68), (74, 72), (112, 62), (150, 88), (182, 90), (206, 100), (244, 74), (60, 92), (232, 104), (4, 62), (166, 104)), sg, vrij)
    VELD = [(3, 22, 83), (-3, 33, 87), (-5, 40, 91.5), (-4, 36, 96), (0, 28, 100)]
    pf = s.k([(236, 212, 134)], [(246, 178, 106)], [(80, 88, 130)])
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (zl, pf, sg), (ro, ro + 1, ro + 2, ro + 3), sg, sd, 9, .04, ((gs, gs + 1, bo + 1), 3), (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113)); richels(b, al & ~m, (ro + 2, ro + 3), sd)
        polletjes(b, ((150, 62), (196, 70), (168, 74), (212, 63)) if p_ is FOE else ((40, 106), (80, 108)), sg, m & (b == pf)); [graspol(b, *q, GR, 0, m, q[0]) for q in (((132, 69, 3), (219, 70, 3), (188, 58, 3)) if p_ is FOE else ((22, 109, 3), (60, 107, 3), (106, 109, 5)))]; kiezels(b, ((162, 60, 3), (166, 61, 2), (206, 74, 3), (148, 72, 2)) if p_ is FOE else ((84, 104, 3), (88, 105, 2), (34, 110, 3)), (ro, ro + 1, ro + 2), sg, m)
    leeg = b.copy(); vrij = (leeg == L) | (leeg == sg); fr = []
    for z in (-1.6, 0, 1.6, 3.2):
        i = leeg.copy()
        i[(ell(18, 97, 27, 4.4) < 1) & vrij & (yy > 90)] = sg; grasveld(i, VELD, 10, (gs, gs + 1, bo + 1), 4, z, (yy > 60) & (leeg != ho + 3))
        fr.append(i)
    s.img = b = fr[1]; s.film((0, 72, 48, 32), [fr[1], fr[2], fr[3], fr[0]], 13, [0, 1, 2, 1, 0, 3], 50)
    s.kl = dict(k_=k_, st=st, bo=bo, ro=ro, ho=ho, sl=sl, gl=gl, sg=sg, zl=zl, gs=gs, pf=pf); s.paletten = PALET.get(s.naam); hemel(s, (98, 9, 5), (108, 35, 9), (156, 9, 6)); return s


def doosding(c, a, h, mat, groep, r_=.04, rand=True, laag=0.):
    """blok met middelpunt c (onderkant op c.y), gedraaid over a; h = halve maten"""
    c = np.array(c, float); return Ding(lambda p: doos3(draai(p, c, a), (0, h[1], 0), h, r_), c + (0, h[1], 0), np.sqrt(sum(v * v for v in h)) * 1.1, mat, rand=rand, groep=groep)


def kistmat(ho, c, a, h, px_, grens=(.72, .50, .32)):
    """houten kist: een lijst van latten om een verdiept vak, op elk vlak"""
    c = np.array(c, float)
    def tex(p, n, li):
        q = draai(p, c, a); u, nx, nz = gevel(q, n, a); zij = np.abs(nz) < np.abs(nx); u = np.where(zij, q[2], q[0]); b_ = np.where(zij, h[2], h[0]); top_ = n[1] > .6; v_ = np.where(top_, q[2], q[1] - h[1]); w_ = np.where(top_, h[2], h[1]); b_ = np.where(top_, h[0], b_); u = np.where(top_, q[0], u)
        e = np.minimum(b_ - np.abs(u), w_ - np.abs(v_)) / px_; li = li + .16 * (zij & ~top_); li = np.where((e > 1.5) & (e < 2.5), li - .20, np.where(e >= 2.5, li - .06, li)); return li, np.full(len(li), -1)
    return Mat(ho, 4, list(grens), tex=tex)


def kar(c, a, q, sl, ho, zo, groep, vol=True):
    """mijnkar in een driekwart stand: een taps toelopende bak met een dikke lichte rand, donker van binnen of met een berg zout, een onderstel en vier wielen. q = maat"""
    c = np.array(c, float); LX, LY, LZ = 1.15 * q, .52 * q, .74 * q; y0 = .42 * q; D = []; loc = lambda p: draai(p, c, a)
    def bak(p): x, y, z = loc(p); y = y - y0; t = np.clip(y / (2 * LY), 0, 1); uit = np.maximum(np.maximum(np.abs(x) - LX * (.80 + .20 * t), np.abs(z) - LZ * (.80 + .20 * t)), np.maximum(-y, y - 2 * LY)); bin_ = np.maximum(np.maximum(np.abs(x) - LX * (.80 + .20 * t) + .13 * q, np.abs(z) - LZ * (.80 + .20 * t) + .13 * q), .25 * q - y); return np.maximum(uit, -bin_) * .8 - .01
    def rnd(p): x, y, z = loc(p); d = np.maximum(np.maximum(np.abs(x) - LX - .07 * q, np.abs(z) - LZ - .07 * q), np.abs(y - y0 - 2 * LY) - .08 * q); return np.maximum(d, -np.maximum(np.abs(x) - LX + .10 * q, np.abs(z) - LZ + .10 * q)) - .01
    def tex(p, n, li):
        x, y, z = loc(p); y = (y - y0) / (2 * LY); u, nx, nz = gevel((x, y, z), n, a); zij = np.abs(nz) < np.abs(nx); uu = np.where(zij, z / LZ, x / LX); v = np.full(len(li), -1); band = (np.abs(np.abs(uu) - .62) < .075); bui = np.maximum(np.abs(x) / LX, np.abs(z) / LZ) > .72 + .2 * y - .04
        li = np.where(bui & band, li + .16, li); li = np.where(bui & (np.abs(np.abs(uu) - .62 + .02) >= .075) & (np.abs(uu) - .62 > .055) & (np.abs(uu) < .78), li - .14, li); return np.where(bui, li, .05), v
    m = Mat(sl, 4, [.66, .44, .26], tex=tex); D.append(Ding(bak, c + (0, y0 + LY, 0), 1.6 * q, m, groep=groep)); D.append(Ding(rnd, c + (0, y0 + 2 * LY, 0), 1.6 * q, Mat(sl, 4, [.50, .34, .2]), groep=groep))
    D.append(Ding(lambda p: doos3(loc(p), (0, y0 - .06 * q, 0), (LX * .92, .09 * q, LZ * .62), .02), c + (0, y0, 0), 1.4 * q, Mat(sl, 4, [.95, .75, .40]), groep=groep))
    for x in (-.58, .58):
        for z in (-.62, .62):
            w = (x * LX, .27 * q, z * LZ); D.append(Ding(lambda p, w=w: (lambda e: np.maximum(np.hypot(e[0] - w[0], e[1] - w[1]) - .29 * q, np.abs(e[2] - w[2]) - .09 * q))(loc(p)), c + (0, .3 * q, 0), 1.5 * q, Mat(ho, 4, [.72, .46, .26], tex=lambda p, n, li, w=w: (lambda e: (np.where(np.hypot(e[0] - w[0], e[1] - w[1]) < .10 * q, .95, li), np.full(len(li), -1)))(loc(p))), groep=groep + 1))
    if vol: D.append(Ding(lambda p: (lambda e: ei3((e[0] - .12 * q, e[1] + .10 * np.abs(e[0]), e[2]), (0, y0 + 1.75 * LY, 0), (LX * .92, .62 * q, LZ * .92)))(loc(p)) * .8, c + (0, y0 + 2 * LY, 0), 1.6 * q, Mat(zo, 3, [.62, .40]), groep=groep + 2))
    return D


def vat(c, r_, h, ho, sl, groep):
    c = np.array(c, float); pr = [(r_ * .84, 0), (r_ * .97, h * .25), (r_ * 1.02, h * .5), (r_ * .97, h * .75), (r_ * .84, h), (r_ * .70, h), (r_ * .70, h * .93)]
    def tex(p, n, li): y = (p[1] - c[1]) / h; v = np.full(len(li), -1); ho_ = (np.abs(y - .24) < .07) | (np.abs(y - .74) < .07); az = np.arctan2(p[0] - c[0], c[2] - p[2]); v = np.where(ho_ & (n[1] < .7), sl + np.where(li > .60, 1, np.where(li > .36, 2, 3)), v); return li - .16 * ((np.sin(az * 9 + .6) > .86) & (n[1] < .7)), v
    return Ding(lambda p: draai3(p, c, pr) * .9, c + (0, h / 2, 0), h * .8 + r_, Mat(ho, 4, [.70, .48, .28], tex=tex), groep=groep)


LAMP = ("...kkk...", "..k...k..", "..kaabk..", ".kaabbck.", "kaaabbcck", "kkkkkkkkk", ".kwxxyyk.", ".kwwxxyk.", ".kwwxxyk.", ".kxxxyyk.", "kaabbbcck", "kkkkkkkkk")


def kristal(c, h, r_, a, sch, mat, groep):
    """zoutkristal: een zeskantige zuil met een schuine punt; sch = hoe ver hij opzij leunt"""
    c = np.array(c, float); hk = [np.pi / 3 * i + a for i in range(6)]
    def f(p):
        y = p[1] - c[1]; x, z = p[0] - c[0] - sch * y, p[2] - c[2]; u = np.max([x * np.cos(k) + z * np.sin(k) for k in hk], 0); top_ = np.max([(x * np.cos(k) + z * np.sin(k)) * .86 + (y - h) * .50 for k in hk], 0); return np.maximum(np.maximum(u - r_, top_), -y) * .85
    return Ding(f, c + (sch * h / 2, h / 2, 0), h * .62 + r_ + abs(sch) * h, mat, groep=groep)


def lamp(b, x, y, sl, vu, k_, klein=False):
    """mijnlamp: een ronde stalen kap met beugel, daaronder het glas met het licht. Voet op (x, y)"""
    v = LAMP if not klein else (".kkk.", "kaabk", "kkkkk", "kwxyk", "kwxyk", "kkkkk"); kl = dict(k=k_, a=sl, b=sl + 1, c=sl + 2, w=vu, x=vu + 1, y=vu + 2)
    for j, q in enumerate(v):
        for i, c in enumerate(q):
            if c != '.' and 0 <= y - len(v) + 1 + j < H: b[y - len(v) + 1 + j, (x - len(q) // 2 + i) % W] = kl[c]


# ================================================================ 2. Rusty Rails: een schraagbrug over de diepe put, waar de lege kar van tunnel naar tunnel rijdt
def spoortunnel(proef=False):
    drie = lambda *q: (list(q),) * 3
    s = start('spoortunnel', [(y, c, c, c) for y, c in ((0, (62, 44, 50)), (30, (50, 38, 54)), (60, (34, 28, 52)), (90, (20, 18, 40)), (111, (12, 12, 30)))], [(24, 20, 40)] * 3)
    b = s.img; O = Oog(20., -6., 170.); k_ = s.k(*drie((26, 18, 32)))
    ro = kls(s, *drie((214, 168, 130), (170, 124, 98), (130, 90, 78), (96, 66, 64), (68, 48, 56), (46, 34, 50)))
    zn = kls(s, *drie((236, 204, 160), (206, 168, 128), (178, 138, 106)))
    ho = kls(s, *drie((244, 178, 108), (200, 128, 76), (146, 84, 62), (92, 52, 52)))
    sl = kls(s, *drie((226, 236, 246), (160, 172, 200), (104, 112, 148), (62, 62, 96)))
    zo = kls(s, *drie((255, 255, 255), (214, 224, 244), (156, 168, 212)))
    ri = kls(s, *drie((250, 222, 150), (224, 180, 104), (174, 128, 76), (116, 80, 60)))
    vu = s.k(*drie((255, 250, 200), (255, 220, 110), (240, 160, 60))); rd = s.k(*drie((206, 58, 64)))
    # de put: verre wand met banken, naar beneden toe in het donker; warm licht rond de lampen
    ZL, ZR = 10., 17.5; EL, ER = (-8.4, ZL), (12.2, ZR); yd = O.eh - 3.35; dekp = lambda u, w=0., y=0.: O.scherm(EL[0] + (ER[0] - EL[0]) * u, yd + y, EL[1] + (ER[1] - EL[1]) * u + w)
    LP = [(u, dekp(u, -1.2, -.35)) for u in (.12, .375, .63, .885)]
    warm = sum(q * np.exp(-((xx - x) / 30.) ** 2 - ((yy - y - 4) / 24.) ** 2) for (u, (x, y)), q in zip(LP, (.26, .30, .30, .26))); warm = warm + .22 * np.exp(-((xx - 130) / 24.) ** 2 - ((yy - 16) / 16.) ** 2)
    ver = vlak([(-10, -2), (266, -2), (266, 60), (236, 66), (200, 63), (170, 70), (140, 62), (110, 70), (84, 62), (60, 72), (30, 66), (-10, 70)])
    wand2(b, None, 21, [ro + 2, ro + 3, ro + 4, ro + 5, ro + 5], .30 + warm - .42 * np.clip((yy - 30) / 30., 0, 1), 11., 26., 1.8, vorm=ver)
    D = []
    def brug(a, e, y0, w, sp, maat, HK, SK, g0, diep, K, ver_=False):
        """schraagbrug van a naar e (plattegrond): dek met bielzen en rails, en om de paar meter een schraag van twee poten met een dwarshout, voor en achter"""
        a, e = np.array(a, float), np.array(e, float); L_ = np.hypot(*(e - a)); h = np.arctan2((e - a)[1], (e - a)[0]); c = np.array([(a[0] + e[0]) / 2, y0, (a[1] + e[1]) / 2]); loc = lambda p: draai(p, c, -h)
        def dek(p): x, y, z = loc(p); m = (x + L_ / 2) % sp - sp / 2; return np.maximum(np.maximum(np.maximum(np.abs(m) - sp * .30, np.abs(z) - w), np.abs(y + .09 * maat) - .09 * maat), np.abs(x) - L_ / 2) * .9
        def ligger(p): x, y, z = loc(p); return np.maximum(np.maximum(np.abs(np.abs(z) - w * .74) - .11 * maat, np.abs(y + .34 * maat) - .17 * maat), np.abs(x) - L_ / 2) - .01
        def rail(p): x, y, z = loc(p); return np.maximum(np.maximum(np.abs(np.abs(z) - w * .52) - .065 * maat, np.abs(y - .08 * maat) - .09 * maat), np.abs(x) - L_ / 2)
        def poot(p):
            x, y, z = loc(p); m = (x + L_ / 2 + K / 2) % K - K / 2; zz = np.abs(np.abs(z) - w * .74); u = np.abs(m) - (.46 + .06 * -y / maat) * maat; d = np.maximum(np.maximum(np.abs(u) - .13 * maat, zz - .13 * maat), y + .4 * maat)
            for q in ((1.7, 4.1) if not ver_ else (2.2,)): d = np.minimum(d, np.maximum(np.maximum(np.abs(m) - (.44 + .06 * q) * maat, zz - .09 * maat), np.abs(y + q * maat) - .13 * maat))
            return np.maximum(np.maximum(d, -y - diep), np.abs(x) - L_ / 2) * .85
        def pt(p, n, li): x, y, z = loc(p); d = np.clip((-y - 1.0 * maat) / (diep * (.8 if ver_ else .62)), 0, 1); li = li * (1 - .8 * d) - .14 * (z > 0) - .06 * d; return li, np.where(d > .96, ro + 5, -1)
        R_ = L_ / 2 + diep; n = 2 if ver_ else 4; gz = lambda *q: list(q[:n - 1]) if not ver_ else [.42]; rd_ = not ver_
        D.extend([Ding(poot, c, R_, Mat(HK, n, gz(.60, .40, .20), tex=pt), groep=g0, rand=rd_), Ding(ligger, c, R_, Mat(HK, n, gz(.62, .40, .22)), groep=g0 + 1, rand=rd_), Ding(dek, c, R_, Mat(HK, n, gz(.66, .46, .2)), groep=g0 + 1, rand=rd_), Ding(rail, c, R_, Mat(SK, n, gz(.55, .36, .2)), groep=g0 + 1, rand=False)]); return c, h
    # de verre brug: dezelfde bouw, kleiner en in het halfdonker
    brug((-22., 24.), (34., 50.), O.eh - 3.9, 1.0, 1.3, 1.5, ho + 2, sl + 2, 20, 9., 7.6, True)
    zet(b, reken(O, D, 90.), D, k_)
    # rotsmassa's links en rechts met een tunnelmond op de hoogte van het spoor, en een plafond dat in brokken naar beneden komt
    LI_ = [(-20, -4), (24, -4), (35, 6), (33, 17), (39, 27), (41, 38), (37, 52), (43, 62), (36, 74), (39, 90), (30, 114), (-20, 114)]
    RE_ = [(206, -4), (276, -4), (276, 114), (196, 114), (203, 96), (199, 80), (206, 64), (196, 50), (194, 38), (202, 26), (198, 12)]
    for p_, sd in ((LI_, 9), (RE_, 12)): wand2(b, p_, sd, [ro + 1, ro + 2, ro + 3, ro + 4, ro + 5], .42 + 1.1 * warm - .34 * np.clip((yy - 62) / 40., 0, 1), 10., 21., 1.9)
    pl = [(-6, -3), (262, -3), (262, 5), (236, 8), (218, 14), (206, 9), (190, 7), (178, 5), (166, 4), (146, 3), (128, 5), (117, 4), (98, 4), (84, 9), (72, 13), (62, 9), (44, 12), (20, 8), (-6, 9)]
    wand2(b, pl, 31, [ro + 2, ro + 3, ro + 4, ro + 5, ro + 5], .30, 7., 17., 1.6)
    s.belang = {vu: 6, vu + 1: 6, vu + 2: 6}; s.kl = dict(k_=k_, ro=ro, zn=zn, ho=ho, sl=sl, zo=zo, ri=ri, vu=vu, rd=rd)
    def mond(x, v, a, h, z):
        """tunnelmond: onregelmatige boog, de binnenwand vangt aan een kant nog licht"""
        m = omtrek([(x - a, v), (x - a * 1.06, v - h * .5), (x - a * .72, v - h * .86), (x - a * .05, v - h), (x + a * .62, v - h * .86), (x + a, v - h * .5), (x + a * .94, v)], x, .7); q = (op(m, 1, 0) | op(m, -1, 0) | op(m, 0, -1)) & ~m & (yy < v); b[q] = ro + 1; b[m] = ro + 5; b[m & op(m, 4 * z, 0)] = k_; q = m & ~op(m, 3 * z, 0); b[q] = ro + 4; q = m & ~op(m, z, 0); b[q] = ro + 3
    xr, yr = dekp(.90); mond(int(xr) + 5, int(yr) + 3, 13, 27, -1); UE = .93
    D.clear(); a_, e_ = (np.array(EL) + (np.array(ER) - np.array(EL)) * u for u in (-.12, UE)); midden, hk = brug(a_, e_, yd, 1.15, .50, 1., ho, sl, 40, 8.6, 3.05); D.pop(); D.pop(); voor = b.copy()
    r2 = reken(O, D, 60.); zet(b, r2, D, k_)
    dekspoor(b, O, a_, e_, yd, (ho, ho + 1, ho + 2, ho + 3), (sl, sl + 1, sl + 2, sl + 3), k_)
    weg = (xx >= int(xr) + 6) & (xx < 248); b[weg] = voor[weg]; q = (xx >= int(xr) + 2) & (xx < int(xr) + 7) & ~weg & np.isin(b, range(ho, ho + 3)) & (yy < yr + 7); b[q] = np.minimum(b + 1, ho + 3)[q]
    for u, (x, y) in LP: lamp(b, int(x), int(y) + 7, sl, vu, k_, True)
    # strijdplekken
    pf = s.k(*drie((222, 186, 144)))
    wand2(b, [(132, 72), (150, 76), (200, 77), (228, 71), (222, 88), (226, 100), (218, 114), (142, 114), (146, 98), (138, 88)], 18, [ro + 1, ro + 2, ro + 3, ro + 4, ro + 5], .42 - .34 * np.clip((yy - 78) / 30., 0, 1), 9., 26., 1.2)
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (zn, pf, zn + 1), (ro + 1, ro + 2, ro + 3, ro + 4), ro + 5, sd, 9, .04, None, (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113)); richels(b, al & ~m, (ro + 3, ro + 4), sd)
    # richel links met spullen van de mijnwerkers, rechtsonder een hoek vol zoutkristallen
    Q = Oog(3., 37., 170.); wand2(b, [(-6, 88), (10, 90), (26, 88), (32, 93), (28, 102), (31, 114), (-6, 114)], 8, [ro + 1, ro + 2, ro + 3, ro + 4, ro + 5], .42, 7., 13.); plaat(b, (12, 87, 22, 7), (zn, pf, zn + 1), (ro + 1, ro + 2, ro + 3, ro + 4), ro + 5, 3, 6, .05)
    wand2(b, [(214, 108), (222, 101), (240, 99), (262, 100), (262, 114), (212, 114)], 9, [ro + 1, ro + 2, ro + 3, ro + 4, ro + 5], .40, 7., 13.)
    m, al = plaat(b, ME, (zn, pf, zn + 1), (ro + 1, ro + 2, ro + 3, ro + 4), ro + 5, 9, 9, .04)
    T = []; q_ = lambda x, y: (Q.grond(x, y), Q.grond(x, y)[2] / Q.f); KG = [.70, .48, .30]
    g, q = q_(9, 87); h = (6.2 * q, 5.4 * q, 5.6 * q); T.append(doosding(g, .38, h, kistmat(ri, g, .38, h, q), 60)); g2 = g + (.6 * q, 10.8 * q, 0); h = (4.8 * q, 4.2 * q, 4.4 * q); T.append(doosding(g2, .16, h, kistmat(ri, g2, .16, h, q), 61))
    g, q = q_(25, 88); T.append(vat(g, 5.0 * q, 13 * q, ho, sl, 62))
    for x, y, h, w, a, lee in ((232, 104, 19, 3.6, .2, .10), (225, 106, 12, 2.8, .5, -.22), (240, 107, 13, 3., .0, .24), (233, 109, 8, 2.6, .3, -.05), (247, 104, 9, 2.4, .4, .3)): g, q = q_(x, y); T.append(kristal(g, h * q, w * q, a, lee, Mat(zo, 3, [.62, .40]), 70 + x))
    r3 = reken(Q, T, 60.); plek = (r3['idn'] == -2) & (r3['sch'] < .5) & np.isin(b, (zn, pf, zn + 1)) & (yy > 80) & (xx < 60); b[plek] = zn + 2; zet(b, r3, T, k_); lamp(b, 249, 90, sl, vu, k_, True); lamp(b, 15, 94, sl, vu, k_)
    # tekening op de vloer: karrensporen en losse stukken steen
    for p_, L_ in ((FOE, ((-24, -4, 9), (-14, 1, 5), (20, 5, 9), (31, 2, 5), (4, -7, 6))), (ME, ((-20, -8, 8), (16, -10, 7), (27, -7, 5)))):
        for dx, dy, w in L_: X = np.arange(-w, w + 1); Y = np.round(p_[1] + dy + 1.6 * np.cos(X / w * 1.5)).astype(int); b[Y, p_[0] + dx + X] = zn + 1
    kiezels(b, ((140, 68, 4), (146, 69, 2), (204, 59, 3), (160, 74, 3), (222, 68, 3), (227, 69, 2), (22, 108, 4), (96, 104, 3), (101, 105, 2)), (ro, ro + 1, ro + 2), zn + 2, (b == pf) | (b == zn + 1))
    # de kar: rijdt van links naar de tunnel rechts
    basis = b.copy(); N = 42; UU = np.linspace(-.06, 1.0, N); KP = []
    for u in UU:
        i = basis.copy(); c = (EL[0] + (ER[0] - EL[0]) * u, yd + .04, EL[1] + (ER[1] - EL[1]) * u); K = kar(c, -np.arctan2(*(np.array(ER) - EL)[::-1]), .68, sl, ho, zo, 80); rk = reken(O, K, 60.); m = np.isin(rk['idn'], range(len(K)))
        sc = np.roll(np.roll(m, 2, 0), 1, 1) & ~m & (basis >= ho) & (basis < ho + 8); i[sc] = ho + 3; zet(i, rk, K, k_); kr = i != basis; dp = xx - xr - 1.2 + 1.5 * np.cos((yy - yr + 11) / 7.)
        for z_ in (0, 2.4): q = kr & (dp > z_) & (u > .5); q2 = q & np.isin(i, [*range(ho, ho + 3), *range(sl, sl + 3), zo, zo + 1]); i[q & (i == zo + 2)] = sl + 2; i[q2] += 1
        weg = (dp > 5) & (u > .5); i[weg] = basis[weg]; KP.append(i)
    if proef: return KP
    VK = ((0, 16, 56, 40), (56, 8, 56, 40), (112, 8, 56, 40), (168, 8, 48, 32), (216, 8, 16, 32)); T_ = 4; tot = N * T_ + 260; s.img = b
    for x, y, w, h in VK:
        vk = np.s_[y:y + h, x:x + w]; ja = [n for n in range(N) if (KP[n][vk] != basis[vk]).any()]; ja = list(range(ja[0], ja[-1] + 1)); assert len(ja) <= 16, (x, len(ja)); s.film((x, y, w, h), [basis] + [KP[n] for n in ja], T_, list(range(1, len(ja) + 1)), tot - len(ja) * T_, tot - ja[0] * T_)
    mis = np.zeros((H, W), bool)
    for x, y, w, h in VK: mis[y:y + h, x:x + w] = True
    buiten_ = sum(int(((i != basis) & ~mis & (xx < 240)).sum()) for i in KP); assert proef is None or not buiten_, (buiten_, [(lambda q: (q[:, 1].min(), q[:, 1].max(), q[:, 0].min(), q[:, 0].max()))(np.argwhere((i != basis) & (xx < 240))) for i in KP[4:-1:6]])
    s.paletten = PALET.get(s.naam); return s


def paalhut(oog, c, a, q, kl, id_, paal=.9, zicht=1, luifel=None, trap=True):
    """rieten hut op palen in driekwart: voorgevel en zijmuur, een dik rieten dak in drie lagen met een lichte en een donkere kant, schaduw onder het overstek, verzonken deur en ramen,
    een vlonder met een open leuning. zicht = 1: je ziet de rechter zijmuur (donker), -1: de linker (in het licht)."""
    c = np.array(c, float); ho, ri, k_, ra, dk = kl['ho'], kl['ri'], kl['k_'], kl['ra'], kl['deur']; W_, D_, H_ = 1.62 * q, 1.30 * q, 1.85 * q; P0 = paal * q; hd = 1.55 * q; D = []; loc = lambda p: draai(p, c, a); mid = c + (0, P0 + H_, 0); px = c[2] / oog.f; hf, zf = (0, 1) if zicht > 0 else (1, 0); rb = kl.get('boven', ra + 1)
    ding = lambda f, mat, g, rand=True: D.append(Ding(f, mid, 4.6 * q, mat, rand=rand, groep=g + id_ * 20)); vlak = lambda p, n: gevel(loc(p), n, a)
    def vloer(p, n, li): x, y, z = loc(p); u, nx, nz = vlak(p, n); op_ = n[1] > .6; return li, np.where(op_, np.where((x / (.62 * q) + 20) % 1 * .62 * q < px * .8, ho + 1, ho), np.where(np.abs(nx) > .6, ho + 1 + 2 * zf, ho + 2))
    ding(lambda p: doos3(loc(p), (0, P0 - .12 * q, -.28 * q), (2.0 * q, .12 * q, 1.62 * q), .02), Mat(ho, 4, tex=vloer), 500)
    def palen(p): x, y, z = loc(p); return np.maximum(np.maximum(np.abs(np.abs(x) - 1.80 * q) - .13 * q, np.abs(np.abs(z + .28 * q) - 1.42 * q) - .13 * q), np.abs(y - P0 / 2 + .1 * q) - P0 / 2)
    ding(palen, Mat(ho, 4, [.80, .56, .34], tex=lambda p, n, li: (li - .22 * (loc(p)[2] > 0), np.full(len(li), -1))), 501)
    ramen = [(-1.02 * q, 0), (1.02 * q, 0)]
    def muur(p):
        x, y, z = loc(p); y = y - P0; g = np.min([doos3((x, y, z), (0, .62 * q, -D_), (.33 * q, .66 * q, .20 * q), .01)] + [doos3((x, y, z), (X, .90 * q, -D_), (.27 * q, .28 * q, .16 * q), .01) for X, _ in ramen] + [doos3((x, y, z), (zicht * W_, .90 * q, .05 * q), (.16 * q, .28 * q, .32 * q), .01)], 0)
        return np.maximum(doos3((x, y, z), (0, H_ / 2, 0), (W_, H_ / 2 + .05 * q, D_), .02), -g)
    def mt(p, n, li):
        x, y, z = loc(p); y = y - P0; u, nx, nz = vlak(p, n); voor = np.abs(nz) >= np.abs(nx); b_ = np.where(voor, 1 + hf, 0 + 2 * zf); lat = (y / (.40 * q)) % 1 * .40 * q < px * .9; T = b_ + lat; T = np.where(y > H_ - .34 * q, 3, T)
        rnd = np.where(voor, W_ - np.abs(x), D_ - np.abs(z)) < 1.1 * px; T = np.where(rnd & (y < H_ - .34 * q), np.maximum(b_ - 1, 0), T); v = ho + np.clip(T, 0, 3)
        m = voor & (z > -D_ + .08 * q) & (np.abs(x) < .36 * q) & (y < 1.30 * q); v = np.where(m, np.where(x > .33 * q - 1.1 * px, dk + 1, np.where(y > 1.28 * q - 1.1 * px, dk + 1, dk)), v)
        kz = voor & (z < -D_ + .06 * q) & (np.maximum(np.abs(x) - .33 * q, y - 1.28 * q) < 1.15 * px) & (y < H_ - .2 * q); v = np.where(kz, np.where(x < 0, ho, ho + 1), v)
        for X, _ in ramen: m = voor & (z > -D_ + .06 * q) & (np.abs(x - X) < .30 * q) & (y > .58 * q) & (y < 1.22 * q); v = np.where(m, np.where(y > 1.18 * q - 1.1 * px, rb, ra), v); kz = voor & (z < -D_ + .05 * q) & (np.abs(x - X) < .27 * q + 1.1 * px) & (y < .62 * q) & (y > .62 * q - 1.1 * px); v = np.where(kz, ho, v)
        m = ~voor & (np.abs(x) < W_ - .06 * q) & (np.abs(z - .05 * q) < .34 * q) & (y > .58 * q) & (y < 1.22 * q); v = np.where(m, np.where(y > 1.18 * q - 1.1 * px, rb, ra), v); return li, v
    ding(muur, Mat(ho, 4, tex=mt), 502)
    # leuning: alleen een ligger op staanders, open eronder
    hh = .50 * q; r_ = max(.045 * q, .45 * px)
    def leuning(p):
        x, y, z = loc(p); y = y - P0; zv, zi = z + 1.80 * q, np.abs(x) - 1.90 * q
        a1 = np.maximum(np.abs(np.abs(x) - 1.36 * q) - .54 * q, np.abs(zv)); a2 = np.maximum(np.abs(z + .30 * q) - 1.5 * q, np.abs(zi)); lig = np.maximum(np.minimum(a1, a2) - r_, np.abs(y - hh) - r_)
        s1 = np.maximum(np.abs(np.abs(np.abs(x) - 1.36 * q) - .54 * q), np.abs(zv)); s2 = np.maximum(np.min([np.abs(z - Z * q) for Z in (-.55, .55, 1.2)], 0), np.abs(zi)); return np.minimum(lig, np.maximum(np.minimum(s1, s2) - r_, np.abs(y - hh / 2) - hh / 2))
    ding(leuning, Mat(ho, 4, tex=lambda p, n, li: (li, np.where(loc(p)[1] - P0 > hh - r_ * 1.2, ho, ho + 1))), 503, False)
    if trap: ding(lambda p: (lambda e: np.min([doos3(e, (0, P0 * (1 - (i + 1) / 3.) - .5 * P0, (-1.98 - .26 * i) * q), (.42 * q, .5 * P0, .20 * q), .01) for i in range(3)], 0))(loc(p)) * .9, Mat(ho, 4, tex=lambda p, n, li: (li, np.where(n[1] > .6, ho, np.where(np.abs(vlak(p, n)[1]) > .6, ho + 3 - 2 * hf, ho + 2)))), 504)
    # dak: drie lagen riet die elk iets over de volgende hangen
    yd = P0 + H_ - .26 * q
    def dak(p):
        x, y, z = loc(p); y = y - yd; t = np.clip(y / hd, 0, 1); laag = t * 3 % 1; uit = (.40 - .10 * t - .62 * t ** 1.7) * q + .11 * q * (1 - laag) * (t < .97); kr = .05 * q * np.sin((x + z) / q * 7 + np.floor(t * 3) * 2); return doos3((x, y + kr * (laag < .3), z), (0, hd / 2, 0), (W_ + uit * .85, hd / 2, D_ + uit), .16 * q) * .72
    def dt(p, n, li):
        x, y, z = loc(p); u, nx, nz = vlak(p, n); y = y - yd; t = np.clip(y / hd, 0, 1); laag = (t * 3 + .10 * np.sin(u / q * 7 + 1)) % 1; zij_ = np.abs(nx) > np.abs(nz); hal = np.sin(u / q * min(10., .9 * q / px) * np.where(zij_, .62, 1) + 2.2 * np.sin(np.floor(t * 3) * 2 + u / q)); op_ = n[1] > .80
        k = np.where((laag < .24) | (hal > .74) & (laag < .66), 1, 0); K = np.where(zij_, zf, hf); k = np.where((K > 0) & (laag > .70) & (hal < .1), -1, k); k = np.where((laag < .24) & (hal < -.1) & (K == 0), 2, k); k = np.where(op_, 0, k + np.where(zij_, 2 * zf, hf)); k = np.where((y < 1.1 * px + .04 * q) & ~op_, np.where(zij_ & (zf > 0) | ~zij_ & (hf > 0), 3, 2), k); return li, ri + np.clip(k, 0, 3)
    ding(dak, Mat(ri, 4, tex=dt), 505)
    if luifel is not None:
        def lf(p): x, y, z = loc(p); y = y - P0; d = -(z + D_); return np.maximum(np.maximum(np.abs(x) - 1.5 * q, np.maximum(np.abs(y - 1.50 * q + .42 * d) - .06 * q, np.abs(d - .42 * q) - .42 * q)), -9)
        def lz(p): x, y, z = loc(p); y = y - P0; return np.maximum(np.maximum(np.abs(x) - 1.5 * q, np.abs(y - 1.06 * q) - .11 * q), np.abs(z + D_ + .82 * q) - .05 * q)
        st_ = lambda p: np.floor((loc(p)[0] + 1.5 * q) / (.375 * q)).astype(int) % 2
        ding(lf, Mat(luifel, 1, tex=lambda p, n, li: (li, luifel + st_(p))), 506); ding(lz, Mat(luifel, 1, tex=lambda p, n, li: (li, luifel + st_(p))), 506)
    return D


def kroon(b, x, y, a, e, c, seed, n=6):
    """rustige kroon: enkele grote, ronde bladtrossen over elkaar, elk met een brede lichte kop, een effen buik en een zachte schaduwrand; onderin donker. c = vijf tinten"""
    r = np.random.default_rng(seed); b[ell(x, y, a * .86, e * .84) < 1] = c[4]; bol = []
    for _ in range(600):
        if len(bol) >= n: break
        q = a * r.choice([.46, .54, .62]); h, t = r.uniform(0, 2 * np.pi), np.sqrt(r.random()) * .66; u, v = np.cos(h) * t * a, np.sin(h) * t * e
        if all(np.hypot(u - u2, (v - v2) * 1.25) > (q + q2) * .62 for u2, v2, q2 in bol): bol.append((u, v, q))
    m0 = 6; bol += [(np.cos(h) * a * .70, np.sin(h) * e * .72, a * r.uniform(.36, .46)) for h in np.linspace(0, 2 * np.pi, m0, endpoint=False) + r.uniform(-.25, .25, m0)]
    for k, (u, v, q) in enumerate(sorted(bol, key=lambda k: k[1] + k[2] * .3)):
        dx, dy = dx_(x + u) / q, (yy - y - v) / (q * .80); h = np.arctan2(dy, dx); g = 1 + .05 * np.sin(h * 6 + k * 2.1 + seed) + .025 * np.sin(h * 13 + k); d = np.hypot(dx, dy) / g; m = d < 1; z = (d < 1 + 1.1 / q) & ~m & (dx * .5 + dy < .6); oud_ = b.copy()
        for i in range(5): b[z & (oud_ == c[i])] = c[min(i + 1, 4)]
        l_ = -dx * .46 - dy * .72 + .55 * np.sqrt(np.clip(1 - d * d, 0, 1)) - .26 * u / a - .50 * v / e; t = (l_ < .74 + .05 * np.sin(h * 6)).astype(int) + (l_ < .04) + (l_ < -.52); b[m] = np.array(c)[t][m]


def boomstam(b, x, y0, y1, hw, voet, c, seed=0):
    """zware stam die onderaan uitloopt in wortels: ribbels lopen als banen mee naar de wortels toe, elke rib met een lichte linkerkant en een donkere rechterkant. c = vijf tinten"""
    t = np.clip((yy - y0) / (y1 - y0), 0, 1); h = hw * (1 + .10 * np.cos(t * 5)) + voet * np.clip((t - .45) / .55, 0, 1) ** 2.2; u = dx_(x + 1.2 * np.sin(t * 3 + seed)) / h
    onder = y1 + 1.8 * np.cos(u * 7.4 + seed) * (1 - .3 * u * u) - 1.2 * u * u; m = (np.abs(u) < 1) & (yy >= y0) & (yy <= onder)
    rib = u * 3.4 + .35 * np.sin(t * 4 + seed); f = rib - np.floor(rib); l_ = .62 - .62 * u + .30 * (np.sqrt(np.clip(1 - u * u, 0, 1)) - .5) - .34 * (f - .45) * (.4 + .9 * t); tint(b, m, l_, c, (.92, .58, .30, .02), 4)
    n = m & (np.floor(rib) != np.floor(np.roll(rib, 1, 1))) & (t > .18) & (np.abs(u) < .92) & (np.sin(yy * .35 + np.floor(rib) * 2) > -.75); b[n] = c[3]; r_ = m & ~np.roll(m, -1, 0) & (yy > y0 + 3); b[r_] = c[4]; return m


# ================================================================ 3. Corriente Walk: stroomopwaarts kijken over een snelle rivier, met de houten brug, het paalhuis en de oude lianenboom
def rivierroute():
    s = start('rivierroute', [(0, (110, 192, 226), (112, 90, 164), (10, 20, 62)), (22, (196, 232, 226), (250, 164, 130), (34, 56, 112)), (38, (236, 246, 214), (255, 222, 156), (74, 104, 152)),
                              (46, (112, 190, 168), (240, 180, 132), (58, 94, 142)), (70, (74, 164, 150), (196, 126, 124), (40, 74, 126)), (111, (42, 124, 126), (120, 76, 106), (20, 44, 92))], [(38, 110, 116), (104, 66, 98), (16, 36, 80)])
    b = s.img; O = Oog(6., 10., 170.); k_ = s.k([(40, 34, 50)], [(56, 28, 50)], [(10, 14, 40)])
    gr = kls(s, [(182, 224, 104), (124, 194, 82), (80, 154, 76)], [(252, 200, 98), (208, 146, 80), (150, 98, 74)], [(82, 136, 128), (50, 98, 110), (32, 70, 94)])
    bo = kls(s, [(124, 194, 82), (64, 148, 78), (36, 106, 78), (22, 70, 68), (16, 46, 56)], [(224, 162, 78), (162, 104, 68), (112, 70, 66), (74, 46, 62), (46, 28, 50)], [(50, 98, 110), (34, 76, 96), (22, 54, 80), (14, 38, 62), (8, 22, 44)])
    ho = kls(s, [(246, 200, 138), (208, 148, 92), (158, 100, 70), (98, 58, 56)], [(255, 206, 134), (236, 144, 90), (168, 86, 74), (98, 46, 62)], [(136, 142, 172), (98, 100, 142), (66, 68, 112), (40, 42, 80)])
    ri = kls(s, [(255, 236, 146), (238, 200, 96), (196, 146, 66), (138, 94, 54)], [(248, 208, 96), (204, 148, 74), (142, 98, 68), (90, 60, 64)], [(156, 146, 150), (118, 108, 130), (80, 72, 106), (46, 44, 80)])
    ro = kls(s, [(252, 204, 166), (236, 156, 118), (196, 106, 92), (132, 68, 78)], [(255, 198, 142), (246, 142, 100), (190, 86, 86), (118, 50, 76)], [(146, 140, 184), (106, 100, 154), (72, 68, 120), (42, 40, 84)])
    ra = kls(s, [(170, 226, 244), (74, 120, 170)], [(128, 100, 160), (90, 66, 124)], [(255, 220, 130), (214, 146, 96)]); de = kls(s, [(214, 74, 68), (156, 46, 60)], [(222, 78, 66), (146, 40, 58)], [(136, 66, 104), (84, 40, 80)])
    fl = s.k([(246, 96, 140)], [(255, 104, 128)], [(176, 100, 170)])
    st = s.k([(92, 174, 160), (122, 200, 180), (206, 244, 226), (122, 200, 180), (92, 174, 160)], [(202, 136, 130), (232, 170, 142), (255, 232, 188), (232, 170, 142), (202, 136, 130)], [(48, 88, 138), (74, 122, 166), (156, 200, 226), (74, 122, 166), (48, 88, 138)]); s.kring(st, 5, 12)
    wi = s.k([(240, 255, 246)], [(255, 244, 214)], [(196, 226, 244)]); wd = s.k([(48, 122, 128)], [(150, 92, 112)], [(26, 54, 102)])
    # verte: de bossen aan weerszijden wijken uiteen boven de rivier
    BC = [bo, bo + 1, bo + 2, bo + 3, bo + 4]; b[(yy > 32 + 2.2 * np.sin(xx * 2 * np.pi / 64) + 1.4 * np.sin(xx * 2 * np.pi / 28.4)) & (yy < 47)] = bo + 3
    for x, y, a in ((104, 35, 5.5), (116, 37, 4.5), (126, 35, 5.5), (94, 34, 6), (137, 33, 6.5)): boomkroon(b, x, y, a, BC)
    b[(yy > 20) & (yy < 46) & ((dx_(36) > -60) & (dx_(36) < 48) | (dx_(196) > -48) & (dx_(196) < 70))] = bo + 4
    for x, y, a, e, sd, n in ((74, 22, 13, 10, 2, 8), (54, 14, 14, 11, 3, 8), (160, 20, 13, 10, 4, 8), (182, 12, 15, 11, 5, 9), (206, 8, 15, 11, 6, 9), (232, 6, 15, 11, 7, 9), (252, 10, 14, 11, 8, 8), (84, 33, 9, 7, 9, 6), (150, 33, 9, 7, 10, 6), (66, 35, 11, 8, 11, 7), (170, 32, 12, 9, 12, 7), (222, 21, 13, 9, 17, 8), (192, 30, 13, 10, 13, 8), (213, 29, 12, 9, 14, 8), (240, 28, 13, 10, 16, 8)): kroon(b, x, y, a, e, BC, sd, max(4, n - 3))
    # oevers
    kant = lambda P: np.interp(yy, [q[1] for q in P], [q[0] for q in P])
    Lk = kant([(105, 46), (99, 48), (88, 50.5), (70, 54), (52, 58), (30, 63), (4, 68), (-30, 74)]) + 1.6 * np.sin(yy * 1.3); Rk = kant([(121, 46), (128, 48), (141, 50.5), (166, 53), (200, 57), (240, 62), (262, 65), (300, 70)]) + 1.6 * np.sin(yy * 1.1 + 1)
    x_ = np.where(xx > 247, xx - 256, xx); water = (yy >= 46) & (x_ > Lk) & (x_ < Rk); land = (yy >= 45) & ~water & (yy < 76); b[land] = gr + 1
    rnd = land & np.roll(water, -1, 0); b[land & (yy < 48)] = gr + 1
    bosvoet(b, bo, 45, [(60, 43, 4), (78, 43.5, 3.4), (92, 44.4, 2.6), (134, 44.4, 2.6), (150, 43.6, 3.4), (168, 43, 4), (188, 43.4, 3.6), (46, 43, 4), (34, 43.6, 3.6), (2, 43.4, 4), (-12, 43.8, 3.4)], BC, bo + 4)
    vrij = land & (yy > 47)
    b[(ell(30, 61.5, 22, 3.6) < 1) & land] = gr + 2
    boomstam(b, 20, 24, 62, 7.2, 11, [ho, ho + 1, ho + 2, ho + 3, k_], 1)
    b[(ell(20, 24, 30, 9) < 1)] = bo + 4
    for x, y, a, e, sd, n in ((-8, 4, 15, 12, 41, 9), (20, -2, 17, 12, 42, 9), (47, 5, 14, 11, 43, 9), (-10, 20, 14, 10, 44, 8), (50, 17, 13, 9.5, 45, 8), (32, 12, 15, 11, 46, 9), (5, 14, 15, 11, 47, 9), (20, 24, 14, 9, 48, 8)): kroon(b, x, y, a, e, BC, sd, max(4, n - 3))
    dk_ = np.isin(b, [*range(bo, bo + 5), gr + 1]) & (yy > 24) & (yy < 45) & (dx_(41) > -13) & (dx_(41) < 13); b[dk_ & (yy > 27 + 1.5 * np.sin(xx * .8))] = bo + 4
    for x, y0, n, f0 in ((0, 29, 13, 0), (6, 30, 7, 2), (34, 29, 11, 1), (37, 27, 7, 3), (44, 27, 14, 0), (50, 26, 10, 2)):      # lianen: een lichte slinger met blaadjes om en om, een bloem aan het eind, tegen het donker
        for q in range(n):
            X = int(round(x + .9 * np.sin(q * .42 + f0))); b[y0 + q, X % W] = bo + 1
            if q % 4 == f0 % 4: b[y0 + q, (X + 1) % W] = b[y0 + q - 1, (X + 1) % W] = bo
            if q % 4 == (f0 + 2) % 4: b[y0 + q, (X - 1) % W] = b[y0 + q - 1, (X - 1) % W] = bo
        X = int(round(x + .9 * np.sin(n * .42 + f0))); b[y0 + n, [(X - 1) % W, X % W, (X + 1) % W]] = fl; b[[y0 + n - 1, y0 + n + 1], X % W] = fl; b[y0 + n, X % W] = wi
    # brug, huis en keien
    KL = dict(ho=ho, ri=ri, ra=ra, deur=de, gr=gr, k_=k_); D = []
    a, e = O.grond(40, 61)[[0, 2]], O.grond(182, 57)[[0, 2]]; L_ = np.hypot(*(e - a)); hk = np.arctan2((e - a)[1], (e - a)[0]); cb = np.array([(a[0] + e[0]) / 2, 0, (a[1] + e[1]) / 2]); loc = lambda p: draai(p, cb, -hk); BW, HB = 1.95, 1.25
    rug = lambda x: HB + .75 * (1 - (2 * x / L_) ** 2)
    def dek(p): x, y, z = loc(p); return np.maximum(np.maximum((np.abs(z) - BW), np.abs(y - rug(x)) - .09), np.abs(x) - L_ / 2) * .8
    def balk(p): x, y, z = loc(p); return np.maximum(np.maximum(np.abs(np.abs(z) - BW) - .13, np.abs(y - rug(x) + .10) - .20), np.abs(x) - L_ / 2 - .1) * .8
    def poten(p): x, y, z = loc(p); m = (x + L_ / 2 + 1.55) % 3.1 - 1.55; return np.maximum(np.minimum(np.maximum(np.maximum(np.abs(m) - .16, np.abs(np.abs(z) - BW * .92) - .16), y - rug(x)), np.maximum(np.maximum(np.abs(m) - .10, np.abs(z) - BW), np.abs(y - rug(x) + .55) - .12)), np.maximum(np.abs(x) - L_ / 2 + .4, -y - .3)) * .85
    G = [.72, .48, .28]; R_ = L_ / 2 + 2
    D += [Ding(poten, cb, R_, Mat(ho, 4, [.74, .50, .30], tex=lambda p, n, li: (li - .16 * (loc(p)[2] > 0), np.full(len(li), -1))), groep=1), Ding(dek, cb, R_, Mat(ho, 4, [.62, .42, .26], tex=lambda p, n, li: (lambda f, px, k: (li, np.where(np.minimum(f, 1 - f) * .8 < px * (.62 + .9 * np.clip(loc(p)[0] / L_ * 2 - .15, 0, 1)), ho + 2, np.where(np.minimum(f, 1 - f) * .8 < px * 1.5, ho + 1, np.where(np.sin(k * k * 1.7) > .5, ho + 1, ho)))))((loc(p)[0] + 50) / .8 % 1, p[2] / O.f, np.floor((loc(p)[0] + 50) / .8))), groep=2, rand=False), Ding(balk, cb, R_, Mat(ho, 4, G, tex=lambda p, n, li: (li, np.where(n[1] > .55, ho, np.where(loc(p)[1] - rug(loc(p)[0]) + .10 < -.08, ho + 3, ho + 2)))), groep=2)]
    h = O.grond(209, 57); D += paalhut(O, h, -.16, h[2] / O.f * 9.0, KL, 1, .5, -1)
    BL = [(98, 77, 19, 9, 13, .25, 0), (15, 87, 13, 18, 12, .5, 0), (28, 90, 12, 7, 8, 2.3, 0), (140, 99, 17, 8, 12, 0, 0), (223, 101, 13, 14, 12, -.9, 0), (208, 104, 10, 6, 8, 2.2, 0)]; n0 = len(D)
    for k_n, (q_, st_) in enumerate(zip(BL, (2, 2, 1, 1, 2, 2))): D += blokken(O, ro, [q_], [.66, .44, .26], 1 + k_n, soort=st_)
    r = reken(O, D, 90.); gn = r['idn'] == -2; sch = gn & (r['sch'] < .5); b[sch & land & (yy > 47)] = gr + 2; b[sch & water] = wd
    # waterkant: aarden rand onder het gras, schuimlijntje erlangs
    for m_, z in ((water & np.roll(land, 1, 0), 1),):
        b[m_] = ho + 2; b[np.roll(m_, 1, 0) & water] = ho + 3; b[np.roll(m_, 2, 0) & water] = wd; q = np.roll(land, 0, 0) & np.roll(water, -1, 0); b[q] = gr
    # stroming: strepen die in perspectief naar je toe lopen, met een lichtpuntje dat stroomafwaarts trekt
    rg = np.random.default_rng(12); bezet = np.zeros((H, W), bool); dichtbij = np.zeros((H, W), bool)
    for x, y, w, h_, *_ in BL: dichtbij |= (ell(x, y, w * .9, w * .34) < 1) | (ell(x, y + w * .6, w * .7, w * .55) < 1)
    dichtbij |= (ell(FOE[0], FOE[1] + 6, FOE[2] + 4, FOE[3] + 5) < 1) | (ell(ME[0], ME[1], ME[2] + 6, ME[3] + 4) < 1); vrij = water & (b == L) & ~dichtbij
    def stroom(X, z0, ln, fs, dik=False, streng=True):
        """een lange golvende lijn die met de stroom meeloopt; het nummer in de kring loopt stroomafwaarts terug, dus de lichte plek trekt naar je toe"""
        P = []
        for z in np.arange(z0, z0 + ln, .01 + z0 * .0006): x, y = O.scherm(X + (.30 * np.sin(z * .55 + X) + .12 * np.sin(z * 1.3 + X * 2)), 0, z); P.append((int(round(x)), int(round(y)), int(z * 3.6 / (1 + z0 / 14)) + fs))
        P = [q for q in P if 47 <= q[1] < H and 0 <= q[0] < W]
        if len({q[1] for q in P}) < 4 or streng and (not all(vrij[y, x] for x, y, _ in P) or any(bezet[y, x] for x, y, _ in P)): return
        n = len(P)
        for k_n, (x, y, i) in enumerate(P):
            b[y, x] = st + i % 5
            if dik and .2 < k_n / n < .8 and vrij[y, (x + 1) % W]: b[y, (x + 1) % W] = st + i % 5
        for x, y, _ in P: bezet[max(y - 2, 0):y + 3, max(x - 5, 0):x + 6] = True
    for k in range(1800): z0 = rg.uniform(9.8, 26); stroom(rg.uniform(-9, 9), z0, rg.uniform(1.6, 3.4) * (.6 + z0 / 22), int(rg.integers(0, 5)), z0 < 15)
    # schuim: een kraag om de voet van elke kei en een staart die stroomafwaarts uitwaaiert
    for x, y, w, h_, *_ in BL:
        e_ = ell(x, y - 1, w * .62, w * .20 + 1.2); q = (e_ < 1) & (yy > y - w * .22) & water; b[q] = wi; q = (e_ >= 1) & (ell(x, y + 1, w * .74, w * .30 + 1.4) < 1) & (yy > y - 1) & water; b[q] = (st + (xx // 2 + yy) % 5)[q]
        g = O.grond(x, y + w * .32); q_ = g[2] / O.f
        for k, u in enumerate((-.55, .02, .60) if x < 50 else (-.62, -.30, .05, .36, .66)): stroom(g[0] + u * w * q_, g[2] - (2.0 + .5 * (k % 2)) , 2.0 + .5 * (k % 2), k * 2, w > 12, False)
    HT = [i for i, d in enumerate(D) if 500 <= d.groep < 650]; zet(b, r, D, k_, 7, [i for i in range(len(D)) if i not in HT]); zet(b, r, D, k_, 1, HT); breuken(b, r, [(i, D[i]) for i in (n0,)], BL, ro, k_); breuken(b, r, [(n0 + 1, D[n0 + 1])], BL[1:], ro, k_, True)
    struikje(b, 43, 46, 5, [bo + 1, bo + 2, bo + 3, bo + 4], gr + 2, (yy < 48) & (xx > 30) & (xx < 56))      # struik voor het brughoofd
    s.belang = {ri + 3: 2, ra: 3, fl: 3}
    pf = s.k([(150, 210, 92)], [(232, 172, 90)], [(64, 116, 120)])
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (gr, pf, gr + 1), (ho + 1, ho + 2, ho + 2, ho + 3), wd, sd, 9, .04, ((gr, gr + 1, gr + 2), 4), (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113))
        ring = np.zeros((H, W), bool); dik = al | np.roll(al, 1, 0) | np.roll(al, 2, 0)                      # schuim waar de stroom om het eiland breekt
        rl = (np.roll(dik, 1, 0) | np.roll(dik, 1, 1) | np.roll(dik, -1, 1)) & ~dik & water & (yy > p_[1] + 3); b[rl] = np.where(np.sin(xx * .8 + 1.5 * np.sin(xx * .23)) > -.35, wi, st + 1)[rl]; q = (np.roll(rl, 1, 0) | np.roll(rl, 2, 0)) & ~dik & ~rl & water & (np.sin(xx * .5 + yy) > -.1) & (yy > p_[1]); b[q] = (st + (xx // 3 + yy) % 5)[q]
        richels(b, al & ~m, (ho + 2, ho + 3), sd); polletjes(b, ((150, 62), (196, 70), (168, 74), (212, 63), (180, 58)) if p_ is FOE else ((40, 106), (80, 107)), gr + 1, m & (b == pf)); [graspol(b, *q, (gr, gr + 1, gr + 2), 0, m, q[0]) for q in (((134, 69, 3), (218, 70, 3), (188, 60, 3), (160, 73, 3)) if p_ is FOE else ((22, 109, 3), (60, 106, 3), (106, 109, 5)))]
    vrij = land & np.isin(b, (gr + 1,)) & (yy > 47)
    polletjes(b, ((50, 51), (60, 49), (8, 65), (182, 50), (236, 55), (180, 53)), gr + 2, vrij)
    for x, y, a in ((8, 53, 3), (193, 52, 3), (240, 60, 4)): struikje(b, x, y, a, [bo + 1, bo + 2, bo + 3, bo + 4], gr + 2, vrij | (b == gr + 2))
    s.paletten = PALET.get(s.naam); hemel(s, (118, 9, 6), (112, 32, 8), (136, 9, 6)); return s


# ================================================================ 4. Mercanoa: tussen de reuzenlelies op het water, met het dorp op palen en de kano's vol waar
def steiger(oog, a, e, w, hg, ho, g, om=3.4):
    """vlakke steiger op palen tussen twee grondpunten: dwarse planken, een zijbalk in de schaduw en palen het water in"""
    a, e = np.array(a, float), np.array(e, float); d = e - a; L_ = np.hypot(d[0], d[2]); hk = np.arctan2(d[2], d[0]); c = (a + e) / 2; loc = lambda p: draai(p, c, -hk); R_ = L_ / 2 + w + 1
    def dt(p, n, li): x, y, z = loc(p); f = (x + 60) / 1.5 % 1; px = p[2] / oog.f; m = np.minimum(f, 1 - f) * 1.5; v = np.where(n[1] > .6, np.where(m < px * .7, ho + 2, np.where(z < -w + 1.6 * px * 5, ho, ho + 1)), np.where(y < hg - .22, ho + 3, ho + 2)); return li, v
    return [Ding(lambda p: (lambda q: np.maximum(np.maximum(np.abs(q[2]) - w, np.abs(q[1] - hg + .2) - .2), np.abs(q[0]) - L_ / 2) * .9)(loc(p)), c, R_, Mat(ho, 4, [.62, .42, .26], tex=dt), groep=g),
            Ding(lambda p: (lambda q: np.maximum(np.maximum(np.abs((q[0] + L_ / 2 - .5) % om - .0 - om * ((q[0] + L_ / 2 - .5) % om > om / 2)) - .17, np.abs(np.abs(q[2]) - w * .86) - .17), np.maximum(np.abs(q[0]) - L_ / 2, np.abs(q[1] - hg / 2 + .3) - hg / 2)) * .85)(loc(p)), c, R_, Mat(ho, 4, [.80, .56, .34], tex=lambda p, n, li: (li - .2 * (loc(p)[2] > 0), np.full(len(li), -1))), groep=g + 1)]


def kano(oog, c, a, q, ho, g):
    """uitgeholde kano met opgetrokken punten: lichte boorden, donkere holte en een bolle romp"""
    c = np.array(c, float); L_ = 2.75 * q; loc = lambda p: draai(p, c, a)
    def maat(p): x, y, z = loc(p); t = np.clip(np.abs(x) / L_, 0, 1); top = (.50 + .62 * t ** 3.2) * q; w = .66 * q * np.sqrt(np.clip(1 - t ** 2.4, 0, 1)) * (.60 + .40 * np.clip(y / (.5 * q), 0, 1)); return x, y, z, t, top, w
    def f(p): x, y, z, t, top, w = maat(p); return np.maximum(np.maximum(np.maximum(np.abs(z) - w, y - top), np.abs(x) - L_), -np.maximum(np.abs(z) - w + .11 * q, (.14 + .9 * t ** 5) * q - y)) * .55
    def tex(p, n, li): x, y, z, t, top, w = maat(p); rand = y > top - .09 * q; hol = (np.abs(z) < w - .05 * q) & ~rand; v = np.where(rand & (n[1] > .4), ho, np.where(hol, np.where(z > 0, ho + 2, ho + 3), -1)); return li + .30 * (y / (.55 * q) - .55) * (n[1] < .5) - .14 * (np.abs(y - .26 * q - .3 * q * t ** 3) < p[2] / oog.f * .5), v
    return Ding(f, c + (0, .4 * q, 0), L_ + .3, Mat(ho, 4, [.66, .44, .26], tex=tex), groep=g)


def mand(c, q, ho, g):
    """lage gevlochten mand; de vruchten komen er met `vruchten` bovenop"""
    c = np.array(c, float); pr = [(.46 * q, 0), (.62 * q, .30 * q), (.68 * q, .55 * q), (.62 * q, .58 * q), (.0, .52 * q)]
    return [Ding(lambda p: draai3(p, c, pr) * .9, c + (0, .3 * q, 0), q, Mat(ho, 4, [.66, .46, .28]), groep=g)]


def vruchten(la, x, y, c, k_, om=None):
    """drie ronde vruchten van vijf pixels in een mand: twee voor en een er bovenop, elk met een lichte kop, een donkere onderkant en een eigen omtrek. c = (licht, vlak, donker)"""
    V = (".hhb.", "hwhbb", "hhbbd", "hbbbd", ".bdd."); x, y = int(round(x)), int(round(y)); C = dict(h=c[0], b=c[1], d=c[2], w=c[3])
    for X, Y in ((x, y - 5), (x - 3, y - 1), (x + 3, y - 1)):
        for j in range(-1, 6):
            for i in range(-1, 6):
                vol = 0 <= j < 5 and 0 <= i < 5 and V[j][i] != '.'; rn = not vol and any(0 <= j + p < 5 and 0 <= i + q < 5 and V[j + p][i + q] != '.' for p, q in ((0, 1), (1, 0), (0, -1), (-1, 0)))
                if vol or rn: la[Y - 2 + j, (X - 2 + i) % W] = C[V[j][i]] if vol else k_


def kegelhuis(oog, c, q, a, kl, g):
    """het grote ronde huis: lage houten wand, hoge rieten kegel in lagen, rood met lichte top en een uitgebouwd portaal met rode deuren. q = straal van het dak"""
    c = np.array(c, float); ho, ri, de, k_ = kl['ho'], kl['ri'], kl['deur'], kl['k_']; hw = .34 * q; hd = 1.02 * q; mid = c + (0, .7 * q, 0); R_ = 1.4 * q; loc = lambda p: draai(p, c, a); px = c[2] / oog.f
    def wt(p, n, li): az = np.arctan2(p[0] - c[0], c[2] - p[2]); return li - .24 * ((az * .84 * q) % (.17 * q) < px), np.full(len(li), -1)
    pr = [(.96 * q, hw * .72), (1.03 * q, hw * .90), (.74 * q, hw + hd * .30), (.47 * q, hw + hd * .58), (.22 * q, hw + hd * .84), (.13 * q, hw + hd), (0, hw + hd), (0, hw * .72)]
    def kt(p, n, li):
        az = np.arctan2(p[0] - c[0], c[2] - p[2]); Y = (p[1] - c[1] - hw * .72) / px; rij = 7.; o = Y + 1.3 * np.sin(az * 5 + 1) + .8 * np.sin(az * 11); k = np.floor(o / rij); f = o - k * rij; r_ = np.hypot(p[0] - c[0], p[2] - c[2]) / px; s_ = (az * np.maximum(r_, 4) + 1.7 * k + f * .55) % 5
        T = np.digitize(-(li - .20 * np.clip(az + .15, 0, 1.2)), [-.74, -.56, -.36]); T = np.where(f < 1.1, T + 1, np.where((f > rij * .70) & (s_ < 3.4), T - 1, np.where((s_ < 1.1) & (f < rij * .7), T + 1, T))); return li, ri + np.clip(T, 0, 3)
    D = [Ding(lambda p: np.maximum(np.hypot(p[0] - c[0], p[2] - c[2]) - .84 * q, np.abs(p[1] - c[1] - hw / 2) - hw / 2), mid, R_, Mat(ho, 4, [.66, .46, .28], tex=wt), groep=g),
         Ding(lambda p: draai3(p, c, pr) * .85, mid, R_, Mat(ri, 4, tex=kt), groep=g + 1),
         Ding(lambda p: np.maximum(np.hypot(p[0] - c[0], p[2] - c[2]) - .19 * q, np.abs(p[1] - c[1] - hw - hd - .02 * q) - .05 * q), mid, R_, Mat(de, 2, [.5]), groep=g + 2),
         Ding(lambda p: np.maximum(np.hypot(p[0] - c[0], p[2] - c[2]) - .12 * q, np.abs(p[1] - c[1] - hw - hd - .12 * q) - .06 * q), mid, R_, Mat(ri, 2, [.5]), groep=g + 3)]
    pw, ph, pz = .27 * q, .46 * q, -.94 * q
    def pt(p, n, li):
        x, y, z = loc(p); u, nx, nz = gevel((x, y, z), n, a); v = np.full(len(li), -1); m = (nz < -.7) & (np.abs(x) < .18 * q) & (y < .34 * q); v[m] = np.where(np.abs(x) < px * .5, k_, np.where(x < 0, de, de + 1))[m]; return li + .04, v
    D.append(Ding(lambda p: doos3(loc(p), (0, ph / 2, pz + .3 * q), (pw, ph / 2, .3 * q), .01), mid, R_, Mat(ho, 4, [.66, .46, .28], tex=pt), groep=g + 4))
    def pd(p): x, y, z = loc(p); return np.maximum(np.maximum(np.abs(y - ph - .24 * q + np.abs(x) * .75) - .05 * q, np.abs(x) - .36 * q), np.abs(z - pz - .24 * q) - .36 * q) * .75
    D.append(Ding(pd, mid, R_, Mat(ri, 4, [.72, .50, .32], tex=lambda p, n, li: (li + .06, np.full(len(li), -1))), groep=g + 5)); D.append(Ding(lambda p: (lambda e: np.maximum(np.maximum(np.abs(e[0]) - pw + e[1] * 0 + np.clip(e[1] - ph, 0, 9) * 1.3, np.abs(e[1] - ph - .08 * q) - .12 * q), np.abs(e[2] - pz - .3 * q) - .3 * q) * .7)(loc(p)), mid, R_, Mat(ho + 1, 3, [.5, .3]), groep=g + 4, rand=False)); return D


def lelieblad(b, p, bl, rz, k_, wd, rand=5, inkeep=.6, nerf=9, seed=0):
    """reuzenlelie: een drijvend blad met een opstaande rand. Achter kijk je tegen de binnenkant van de rand aan, voor tegen de roze buitenkant met ribben; nerven waaieren uit vanaf het hart.
    bl = (licht, blad, nerf, diepe schaduw), rz = drie rozen. Geeft het vlak waar je op staat"""
    x, y, a, e = p; h = np.arctan2((yy - y) / e, dx_(x) / a); g = 1 + .022 * np.sin(h * 3 + seed) + .014 * np.sin(h * 8 + seed * 2); el = lambda dy, m=1.: np.hypot(dx_(x) / (a * m), (yy - y - dy) / (e * m)) / g < 1
    top_ = el(-rand * .45); al = top_.copy()
    for k in range(rand + 1): al |= el(-rand * .45 + k, 1 - .035 * (k / max(rand, 1)) ** 2)
    sc = np.zeros((H, W), bool)
    for k in (1, 2, 3)[:max(1, rand - 2)]: sc |= np.roll(al, (k, k), (0, 1)) | np.roll(al, k, 0)
    b[sc & ~al & (yy > y)] = wd; u = dx_(x) / a; w_ = al & ~top_; rib = (h * a * .5) % 5.2
    b[w_] = np.where(u < -.30, rz, np.where(u < .42, rz + 1, rz + 2))[w_]
    if rand > 3: b[w_ & (rib < 1)] = np.minimum(b[w_ & (rib < 1)] + 1, rz + 2); b[w_ & (rib > 1) & (rib < 2.1) & (u < .5)] = np.maximum(b[w_ & (rib > 1) & (rib < 2.1) & (u < .5)] - 1, rz)
    vl = top_ & el(rand * .30, .955) if rand > 2 else top_; b[top_] = np.where(u + .035 * (yy - y) + .05 * np.sin(xx * .7) < .42, bl + 2, bl + 3)[top_] if rand > 2 else bl + 1; b[vl] = bl + 1
    r_ = top_ & ~(np.roll(top_, 1, 0) & np.roll(top_, -1, 0) & np.roll(top_, 1, 1) & np.roll(top_, -1, 1)) & (yy < H - 1); b[r_] = bl
    if nerf:
        cx, cy = x - a * .06, y + rand * .3 - e * .08; h2 = np.arctan2((yy - cy) / e, dx_(cx) / a); f2 = np.hypot(dx_(cx) / a, (yy - cy) / e); N = np.zeros((H, W), bool)
        for k in range(nerf):
            q = 2 * np.pi * (k + .3 * np.sin(k * 2.1 + seed)) / nerf + .25; pt = lambda f, d=0.: (cx + a * f * np.cos(q + d), cy + e * f * np.sin(q + d)); N |= lijn(boog([pt(.16), pt(.36, .03), pt(.58, -.02)], 8)) | lijn(boog([pt(.58, -.02), pt(.74, .09), pt(.90, .13)], 8)) | lijn(boog([pt(.58, -.02), pt(.74, -.10), pt(.90, -.15)], 8))
        b[N & vl & (b == bl + 1)] = bl + 2
    if inkeep is not None: q = vl & (np.abs((np.arctan2((yy - y - rand * .3) / e, dx_(x) / a) - inkeep + np.pi) % (2 * np.pi) - np.pi) < .055) & (np.hypot(dx_(x) / a, (yy - y) / e) > .5); b[q] = bl + 3
    om_ = (np.roll(al, 1, 0) | np.roll(al, 1, 1) | np.roll(al, -1, 1) | np.roll(al, -1, 0)) & ~al
    if rand <= 3: b[om_ & (yy > y)] = wd
    return vl


def lelie(b, x, y, wi, rz, ge):
    """bloem met puntige bladen om een geel hart"""
    for j, r_ in enumerate(("...a...", ".a.a.a.", ".aaaaa.", "aabaaba", ".bbabb.", "..bbb..")):
        for i, c in enumerate(r_):
            if c != '.': b[y - 5 + j, (x - 3 + i) % W] = {'a': wi, 'b': rz, 'g': ge}[c]


def rivierdorp():
    s = start('rivierdorp', [(0, (122, 200, 232), (124, 88, 160), (12, 20, 64)), (24, (206, 238, 226), (252, 164, 122), (38, 58, 116)), (42, (244, 246, 208), (255, 224, 150), (80, 106, 156)),
                             (46, (150, 214, 176), (250, 190, 132), (60, 104, 142)), (72, (92, 186, 156), (216, 134, 118), (38, 82, 124)), (111, (48, 146, 132), (142, 78, 108), (18, 48, 92))], [(44, 122, 122), (128, 70, 100), (14, 40, 82)])
    b = s.img; O = Oog(5., 27., 170.); k_ = s.k([(48, 34, 48)], [(60, 28, 50)], [(12, 14, 42)])
    gr = kls(s, [(190, 230, 106), (130, 200, 84), (76, 158, 80), (42, 114, 80), (24, 76, 72), (18, 50, 60)], [(254, 206, 100), (214, 152, 80), (156, 102, 70), (110, 70, 66), (74, 46, 62), (48, 30, 52)], [(88, 146, 128), (56, 106, 112), (36, 78, 98), (24, 58, 84), (15, 40, 66), (9, 24, 48)]); bo = gr + 1
    ho = kls(s, [(248, 206, 144), (214, 152, 94), (160, 100, 70), (98, 58, 58)], [(255, 210, 136), (238, 148, 90), (168, 86, 74), (98, 46, 62)], [(140, 142, 170), (102, 100, 140), (68, 68, 110), (40, 42, 80)])
    ri = kls(s, [(255, 238, 154), (238, 200, 100), (196, 146, 70), (138, 92, 58)], [(255, 222, 124), (240, 168, 82), (180, 108, 70), (112, 62, 64)], [(166, 158, 158), (122, 114, 136), (82, 76, 110), (48, 46, 82)])
    ra = kls(s, [(170, 226, 244), (74, 120, 170)], [(128, 100, 160), (90, 66, 124)], [(255, 224, 136), (222, 154, 98)]); de = kls(s, [(222, 72, 72), (158, 42, 62)], [(228, 74, 66), (146, 38, 58)], [(150, 66, 100), (88, 40, 78)])
    lu = kls(s, [(74, 156, 224), (250, 254, 250)], [(110, 128, 190), (255, 246, 222)], [(60, 98, 168), (184, 196, 230)])
    bl = kls(s, [(238, 248, 158), (200, 236, 114), (164, 214, 92), (96, 166, 82)], [(255, 236, 142), (246, 200, 104), (222, 164, 86), (160, 104, 76)], [(136, 188, 150), (96, 152, 132), (76, 128, 122), (44, 88, 102)])
    rz = kls(s, [(255, 172, 182), (232, 112, 142), (166, 66, 112)], [(255, 160, 140), (222, 94, 110), (142, 50, 88)], [(168, 122, 180), (120, 78, 148), (74, 46, 108)])
    vr = kls(s, [(255, 190, 76), (240, 132, 52), (178, 78, 48)], [(255, 194, 84), (238, 120, 60), (166, 62, 58)], [(180, 134, 120), (136, 90, 108), (86, 56, 90)])
    wi = s.k([(250, 254, 250)], [(255, 246, 222)], [(184, 196, 230)]); wd = s.k([(48, 130, 128)], [(152, 84, 106)], [(22, 50, 96)]); go = s.k([(186, 236, 204)], [(255, 216, 160)], [(110, 164, 196)])
    BC = [bo, bo + 1, bo + 2, bo + 3, bo + 4]; b[(yy > 36 + 2 * np.sin(xx * 2 * np.pi / 51.2) + 1.3 * np.sin(xx * 2 * np.pi / 28.4)) & (yy < 47)] = bo + 3
    for x, y, a, e, sd in ((4, 30, 15, 11, 1), (26, 24, 15, 11, 2), (50, 29, 14, 10, 3), (72, 33, 13, 9, 4), (92, 36, 11, 7.5, 5), (110, 38, 9, 6, 6), (150, 37, 10, 7, 7), (168, 32, 13, 9, 8), (190, 28, 14, 10, 9), (212, 24, 14, 10.5, 10), (234, 28, 14, 10, 11), (15, 39, 11, 7, 12), (60, 40, 10, 6, 13), (180, 39, 10, 6, 14), (226, 39, 11, 6, 15)): loof(b, x, y, a, e, BC, sd, 7)
    ov = 46.5 + 1.2 * np.sin(xx * .09) + .8 * np.sin(xx * .21); eil = (ell(128, 49.5, 44, 5.2) < 1) & (yy > 44); land = (yy > 43) & (yy < ov) & (b != L) | eil; water = (yy >= 44) & ~land; b[water] = L; b[land & (yy >= 45)] = gr + 1
    bosvoet(b, bo, 45, [(8, 43.4, 3.6), (24, 43.4, 3.2), (40, 43.6, 3.4), (62, 43.6, 3.2), (80, 43.8, 3), (170, 43.6, 3.2), (188, 43.6, 3.4), (206, 43.6, 3.2), (238, 43.4, 3.6)], BC, bo + 4)
    KL = dict(ho=ho, ri=ri, ra=ra, deur=de, gr=gr, k_=k_); D = []; G = O.grond
    c = G(128, 50); D += kegelhuis(O, c, 27 * c[2] / O.f, .22, KL, 100)
    h = G(30, 60); D += paalhut(O, h, .16, 9.4 * h[2] / O.f, KL, 2, .95)
    h = G(172, 53); D += paalhut(O, h, .85, 6.6 * h[2] / O.f, dict(KL, ri=gr), 3, .8, trap=False)
    h = G(210, 57); D += paalhut(O, h, -.16, 8.2 * h[2] / O.f, dict(KL, deur=lu, boven=ra), 4, .85, -1, luifel=lu)
    D += steiger(O, G(44, 54), G(97, 52.8), 2.9, 1.05, ho, 200) + steiger(O, G(158, 51.5), G(256, 53), 1.6, 1.05, ho, 210)
    r = reken(O, D, 110.); gn = r['idn'] == -2; sch = gn & (r['sch'] < .5); b[sch & land] = gr + 2; b[sch & water] = wd
    # waterkant
    q = land & np.roll(water, -1, 0); b[q] = ho + 1; q2 = np.roll(q, 1, 0) & water; b[q2] = ho + 2
    HT = [i for i, d in enumerate(D) if 500 <= d.groep < 650]; zet(b, r, D, k_, 6, [i for i in range(len(D)) if i not in HT]); zet(b, r, D, k_, 1, HT)
    q = b[32:48, 232:240]; q[(q >= bo) & (q < bo + 3)] = bo + 3; q = b[40:56, 232:240]; q[q == wd] = bo + 4
    # kano's op hun eigen laag, zodat ze kunnen deinen
    lagen = []; Z = b.copy()
    for (sx, sy, a, q, soort) in ((102, 86, .62, 8.6, 0), (14, 81, .20, 8.2, 1), (214, 102, -.30, 9.5, 2)):
        c = G(sx, sy); q = q * c[2] / O.f; E_ = [kano(O, c, a, q, ho, 1)]; m2 = lambda u, v=0., y=.2: c + np.array([u * q * np.cos(a) + v * q * np.sin(a), y * q, -u * q * np.sin(a) + v * q * np.cos(a)])
        px = c[2] / O.f; kist = lambda u, y, s_, g: doosding(tuple(m2(u, 0, y)), a + .15, (s_ * q, s_ * q * .8, s_ * q), kistmat(ri, m2(u, 0, y), a + .15, (s_ * q, s_ * q * .8, s_ * q), px), g)
        if soort == 0: E_ += mand(m2(-1.10, 0, .20), .74 * q, ho, 10) + mand(m2(.36, 0, .20), .74 * q, ho, 20); VR = [(m2(-1.10, 0, .72), (vr, vr + 1, vr + 2, ho)), (m2(.36, 0, .72), (de, de, de + 1, ho))]
        if soort == 1: E_ += [kist(-.7, .15, .44, 30)] + mand(m2(.75, 0, .20), .74 * q, ho, 10); VR = [(m2(.75, 0, .72), (vr, vr + 1, vr + 2, ho))]
        if soort == 2: E_ += mand(m2(-.9, 0, .20), .74 * q, ho, 10); VR = [(m2(-.9, 0, .72), (de, de, de + 1, ho))]
        r2 = reken(O, E_, 60.); la = np.full((H, W), -1); zet(la, r2, E_, k_, 5); [vruchten(la, *O.scherm(*w), c_, k_) for w, c_ in VR]; q = la[63:72, 96:104]; q[q == vr + 1] = ho + 1; sh = (r2['idn'] == -2) & (r2['sch'] < .5) & (la < 0); lagen.append((la, sh))
    zones = [p for p in ((66, 61, 11, 3.4, 0), (4, 100, 15, 4.5, 1), (118, 104, 14, 4, 0), (150, 94, 13, 3.6, 1), (190, 95, 12, 3.4, 0), (236, 84, 10, 3, 0), (105, 62, 8, 2.4, 0), (69, 73, 9, 2.6, 0))]
    for la, sh in lagen: q = sh & water; b[q] = wd
    for j, (x, y, a, e, bm) in enumerate(zones):
        lelieblad(b, (x, y, a, e), bl, rz, k_, wd, 2 if a < 14 else 3, .5 + j * 1.1, 0, j)
        if bm: lelie(b, x - 1, y, wi, rz, vr)
    for p_, sd in ((FOE, 1), (ME, 4)): lelieblad(b, p_, bl, rz, k_, wd, 6, (-.5 if p_ is FOE else -2.4), 10, sd)
    lelie(b, 226, 70, wi, rz, vr)
    for vk in (np.s_[48:52, 152:160], np.s_[56:57, 224:232], np.s_[56:61, 232:240]): q = b[vk]; q[(q >= ho) & (q < ho + 4)] = k_               # een paar pixels achter het blad: in de schaduw van de vlonder
    vrij = water & (b == L)
    for la, sh in lagen: v = la >= 0; vrij &= ~(v | np.roll(v, 1, 0) | np.roll(v, -1, 0) | np.roll(v, 2, 0))
    golfjes(s, vrij, go, 22, 8, (9, 10, 14), ((52, 66), (66, 86), (86, 112)), (6, 12), .7, (wd,)); s.kl = dict(k_=k_); s.belang = {ra: 4, ra + 1: 2, vr + 1: 3, vr: 3, de: 2, de + 1: 2, lu: 3, ri: 2, ri + 1: 2}
    basis = s.img.copy(); vast = basis.copy()
    def leg(doel, la, d):
        v = la >= 0; w = np.roll(v, d, 0); lw = np.roll(la, d, 0)
        if d: onder = np.where(v.any(0), H - 1 - np.argmax(v[::-1], 0), 0); w &= yy <= onder[None]
        doel[w] = lw[w]
        if d: q = v & w & (yy == onder[None]); doel[q] = la[q]
    for la, sh in lagen: leg(basis, la, 0)
    s.img = basis
    for (la, sh), tm, vk in zip(lagen, (38, 46, 52), ((72, 56, 64, 48), (0, 56, 40, 40), (184, 80, 64, 32))):
        k1 = vast.copy()
        for l2, _ in lagen: leg(k1, l2, 1 if l2 is la else 0)
        s.film(vk, [basis, k1], tm)
    s.paletten = PALET.get(s.naam); hemel(s, (84, 9, 6), (100, 34, 8), (84, 9, 6)); return s


SCENES = [spoorroute, spoortunnel, rivierroute, rivierdorp]


if __name__ == '__main__':  # na bouw.py: het vel met ook het gevechtsscherm (grote en kleine Pokemon)
    from PIL import Image, ImageDraw, ImageFont
    H = os.path.dirname(os.path.abspath(__file__)) + '/'; GP = H + '../../../../graphics/pokemon/'
    def mon(naam,kant):
        a=np.array(Image.open(f'{GP}{naam}/{kant}.png'))[:64,:64]; P=np.array([[int(q) for q in l.split()] for l in open(f'{GP}{naam}/normal.pal').read().split('\n')[3:19]],np.uint8); o=np.zeros((64,64,4),np.uint8); o[...,:3]=P[a%16]; o[...,3]=(a%16>0)*255; return Image.fromarray(o)
    def gevecht(im,foe,ik):
        im=im.crop((0,0,240,112)).convert('RGBA'); f=mon(foe,'anim_front'); im.paste(f,(144,5),f); r=mon(ik,'back'); im.paste(r,(32,50),r); q=ImageDraw.Draw(im)
        for k in ((0,15,120,36),(125,77,239,108)): q.rectangle(k,fill=(40,44,56),outline=(230,230,230))
        return im.convert('RGB')
    S=(('spoorroute','Riel Road'),('spoortunnel','Rusty Rails'),('rivierroute','Corriente Walk'),('rivierdorp','Mercanoa'))
    w,h=720,336; v=Image.new('RGB',(5*(w+8),4*(h+38)),(24,24,32)); d=ImageDraw.Draw(v); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    for i,(n,t) in enumerate(S):
        y=i*(h+38); ims=[Image.open(H+f'beeld/{n}_{x}.png').convert('RGB').crop((0,0,240,112)) for x in ('dag','avond','nacht')]; ims+=[gevecht(ims[0],'charizard','tyranitar'),gevecht(ims[0],'pikachu','growlithe')]
        for j,(im,k) in enumerate(zip(ims,('dag','avond','nacht','gevecht, groot','gevecht, klein'))): v.paste(im.resize((w,h),0),(j*(w+8),y+30)); d.text((j*(w+8)+4,y+4),f'{t}: {k}',(255,255,255),ft)
    v.save(H+'vel_g3_spoor.png')
