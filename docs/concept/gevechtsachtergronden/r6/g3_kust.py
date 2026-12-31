"""Ronde 6, reeks 3, groep kust: Tango Coast (kustpad), Puerto Siesta (haven), Ultimo Puerto (vissersdorp) en Islas Curiosas (galapagos).
Huizen, boot, steigers, rots en keien zijn driedimensionaal gebouwd en per pixel doorgerekend (gereedschap uit g3_oud.py), altijd in driekwart met dak, zijkant en slagschaduw.
Gebruik: python3 g3_kust.py [scene ...] (bouwt en maakt vel_g3_kust.png met het gevechtsscherm)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import Scene, schijf, heel, wn, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, WEG
from droom import kls, ell, tint, trossen, plaat, buis2, pluis, sprietjes
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, draai3, veel, smin, afstand, schoon, rustig
from g3_oud import KX, start, Oog, reken, zet, draai, gevel, hemel, struikje, graspol, richels


# ================================================================ gereedschap
class Bouw:
    """verzamelt de dingen van een scene; alles wordt gemeten in beeldpixels op de plek waar het staat"""
    def __init__(o, oog): o.O, o.D = oog, []
    def plek(o, sx, sy): g = o.O.grond(sx, sy); return g, g[2] / o.O.f
    def erbij(o, c, q, a, f, r_, mat, groep, rand=True, hoog=0, werp=True):
        """f krijgt het punt in pixels, in het eigen assenstelsel van het ding (x = breed, y = omhoog, z = van je af)"""
        o.D.append(Ding(lambda p: f(draai(p, c, a) / q) * q, c + (0, hoog * q, 0), r_ * q, mat, rand=rand, groep=groep, werp=werp)); return len(o.D) - 1
    def tex(o, c, q, a, f):
        """textuur: f(punt in pixels, normaal in het eigen stelsel, licht, vaste kleur) geeft licht en vaste kleur (-1 = tint volgt het licht)"""
        def t(p, n, li): cs, sn = np.cos(a), np.sin(a); return f(draai(p, c, a) / q, np.stack([n[0] * cs - n[2] * sn, n[1], n[0] * sn + n[2] * cs]), li, np.full(len(li), -1))
        return t


def zadel(q, w, h, d, dh, ov, dik=2.6, zak=.8):
    """zadeldak als een echte kap: nok langs x op hoogte h + dh, halve breedte w, halve diepte d, overstek ov, dikte dik; van opzij kijk je eronder"""
    x, y, z = q; y = y + zak * (1 - (x / w) ** 2); s_ = np.hypot(dh, d + ov); sch = ((np.abs(z) - d - ov) * dh + (y - h) * (d + ov)) / s_
    return np.maximum(np.maximum(np.maximum(sch, np.abs(x) - w - ov * .9), h - 2.4 - y), -np.maximum(sch + dik, w - .6 - np.abs(x)))


def gevelmuur(q, w, h, d, dh):
    """romp van een huis: muren met een puntgevel aan de korte kant"""
    x, y, z = q; return np.minimum(doos3(q, (0, h / 2, 0), (w, h / 2 + 1, d), .8), np.maximum(((np.abs(z) - d) * dh + (y - h) * d) / np.hypot(dh, d) + 1.6, np.maximum(np.abs(x) - w, h - 2 - y)))


def pannen(q, n, li, v, k, d, ov, h, dh, w, rij=5., br=6.5, rand=None, seed=1):
    """rijen dakpannen: elke rij een geschulpte schaduwrand, om en om verspringende naden, een paar lichtere pannen; de kopse kant is een houten windveer. k = eerste van vier tinten"""
    x, y, z = q; vlk = np.abs(n[0]) < .72; hel = np.hypot(dh, d + ov); y0 = y + .8 * (1 - (x / w) ** 2); s_ = np.clip((h + dh - y0) / dh, 0, 1.3) * hel; r_ = np.floor(s_ / rij); u = x / br + .5 * (r_ % 2) + .13 * r_; i = np.floor(u); g_ = u - i
    f = (s_ / rij - r_) + .22 * (np.abs(g_ - .5) * 2) ** 2; toon = np.random.default_rng(seed).random((60, 60))[r_.astype(int) % 60, i.astype(int) % 60]
    t = np.where(toon > .74, 0, 1); t = np.where((f > .82), 2, t); t = np.where((g_ < .17) & (f > .35) & (t < 2), 2, t); t = np.where((li < .46) & vlk, t + 1, t); nok = s_ < 2.6; t = np.where(nok, np.where((x / 7.) % 1 < .17, 2, 0), t); v = np.where(vlk, k + np.minimum(t, 3), v)
    if rand is not None: v = np.where(~vlk, np.where(li > .5, rand, rand + 1), v)
    return li, v


def kustlijn(O, land, verst=400.):
    """afstand tot de waterlijn in eenheden op de grond (positief = water). land = masker op het scherm, per kolom vanaf de lijn naar beneden"""
    ys, xs = np.nonzero(land & ~(np.roll(land, 1, 0) & (np.roll(land, -1, 0) | (yy == H - 1)) & np.roll(land, 1, 1) & np.roll(land, -1, 1))); q = O.f * O.eh / np.maximum(yy + .5 - O.yh, 1.); wx, wz = (((xx + 8) % W - 8) - O.cx) * q / O.f, q
    d = np.full((H, W), 1e9); px, pz = wx[ys, xs], wz[ys, xs]
    for i in range(0, len(px), 200): d = np.minimum(d, np.sqrt((wx[..., None] - px[i:i + 200]) ** 2 + (wz[..., None] - pz[i:i + 200]) ** 2).min(-1))
    return np.where(land, -d, d)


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


def keien(B, lijst, mat, groep=900):
    """rotsblokken zoals op de kaart: een breed blok met een schuine kop, een licht linkervlak, een voorvlak en een donker rechtervlak, elk een eigen vorm. lijst = (x, y, halve breedte, hoogte, draaiing, zaad)"""
    for i, (sx, sy, w, h, a, sd) in enumerate(lijst):
        c, q = B.plek(sx, sy); r = np.random.default_rng(sd); j = lambda v: r.uniform(-v, v)
        V = [(-.95, .16 + j(.10), -.25, .88), (-.35 + j(.15), .12, -.9, .82), (.55 + j(.15), .10 + j(.08), -.8, .84), (.98, .16 + j(.1), .1, .86), (-.22 + j(.15), .95, -.22, .74 + j(.06)), (.40 + j(.12), .90, -.05, .80 + j(.05)), (-.75, .62, -.1, .92 + j(.04)), (.80, .55, -.2, .92 + j(.04)), (.1, .4, 1, .9), (-.1 + j(.3), .55, -.85, .93 + j(.03))]
        V = [(np.array(v[:3]) / np.linalg.norm(v[:3]), v[3]) for v in V]
        def f(p, w=w, h=h, V=V):
            u = (p[0] / w, p[1] / h, p[2] / (w * .8)); bb = .03 * np.sin(u[0] * 5 + sd) + .03 * np.sin(u[1] * 6 + u[2] * 4); m = None
            for v, k in V: e = v[0] * u[0] + v[1] * u[1] + v[2] * u[2] - k; m = e if m is None else -smin(-m, -e, .05)
            return np.maximum(m + bb, np.sqrt(u[0] ** 2 + u[1] ** 2 + u[2] ** 2) - 1.12) * min(w, h) * .65
        B.erbij(c, q, a, f, max(w, h) * 1.4, mat, groep + i)


def schuim(b, plekken, sc, water):
    """branding om de voet van een ding in het water: een onderbroken ring met een dikkere kant naar de kijker. sc = (wit, licht)"""
    for x, y, a in plekken:
        e = max(1.6, a * .26); m = (ell(x, y, a + 2.2, e + 1.3) < 1) & np.isin(b, water); b[m] = sc[1]; m2 = (ell(x, y + .2, a + 1.2, e + .5) < 1) & np.isin(b, (*water, sc[1])) & (yy >= y - .5); b[m2] = sc[0]


def golven(s, m, gl, plekken, k0=0):
    """groepjes golflijnen, elk een ondiepe boog, die om de beurt oplichten (kring)"""
    for k, (x, y, w) in enumerate(plekken):
        for a, d, v in ((0, 0, w), (w + 2, 2, w * .7), (-w - 1, 3, w * .6)):
            v = int(round(v))
            for i in range(-v, v + 1):
                Y = y + d + (abs(i) > v * .55); X = (x + a + i) % W if True else 0; X = int(X)
                if 0 <= Y < H and m[Y, X]: s.img[Y, X] = gl + (k + d + k0) % 3


def boot(B, sx, sy, a, c_, schaal=1., til=0.):
    """bolle houten boot: romp met boeg en zeeg, wit boord, rode band, hut met plat rood dak en ramen, schoorsteen. c_ = (hout, wit, rood, raam, omtrek); de boeg wijst naar -x"""
    c, q = B.plek(sx, sy); q = q * schaal; ho, wi, ro, ra, k_ = c_; Lx, bm = 34., 11.
    rnd = lambda x: 9.5 + 6.5 * np.clip(-x / Lx, 0, 1.2) ** 2.2 + 2.5 * np.clip(x / Lx, 0, 1.2) ** 2
    def half(x, y): u = x / Lx; v = np.clip((y + 3) / (rnd(x) + 3), 0, 1); lu = np.where(u < 0, -u / (.80 + .22 * v), u / (.90 + .10 * v)); return bm * np.sqrt(np.clip(1 - np.clip(lu, 0, 1) ** np.where(u < 0, 2.3, 3.6), 0, 1)) * (.62 + .38 * v ** .6) - 30. * np.clip(lu - 1, 0, 1)
    def romp(p):
        x, y, z = p[0], p[1] - til, p[2]; h_ = half(x, y); bu = np.maximum(np.abs(z) - h_, y - rnd(x)); bi = np.maximum(np.maximum(np.abs(z) - h_ + 1.8, rnd(x) - 3.6 - y), np.abs(x) - Lx + 5); return np.maximum(np.maximum(bu, -bi), -y - 4) * .55
    def rt(p, n, li, v):
        x, y, z = p[0], p[1] - til, p[2]; o = rnd(x) - y; bk = n[1] > .7; buiten = np.abs(z) > half(x, y) - 1.2; d = (li < .62).astype(int) + (li < .40) + (li < .25)
        v = np.where(bk & (o < 1.2), wi, np.where(o < 1.9, wi + np.minimum(d, 2), np.where(o < 5., ro + np.minimum(d, 1), v))); v = np.where(~buiten & ~bk, ho + 3, v); v = np.where(~buiten & bk & (o > 1.2), ho + 1, v)
        pl = o / 3.1; li = li + .06 - .20 * ((pl - np.floor(pl) < .24) & (o > 5)); return li, v
    B.erbij(c, q, a, romp, 44, Mat(ho, 4, [.62, .40, .24], tex=B.tex(c, q, a, rt)), 600, hoog=6)
    dk = 6.4 + til
    def ht(p, n, li, v):
        x, y, z = p; voor = n[2] < -.7; zijk = np.abs(n[0]) > .7; u = np.where(voor, x - 4, z); y = y - dk
        for U in (-7.2, 0, 7.2):
            e = np.maximum(np.abs(u - U) - 2.2, np.abs(y - 7.2) - 2.2); m = voor & (U != 0); v = np.where(m & (e < 1.1), wi + 2, v); v = np.where(m & (e < 0), np.where(u - U + y - 7.2 > 1.4, wi, ra), v)
        e = np.maximum(np.abs(u) - 2.6, y - 10); v = np.where(voor & (e < 1.), wi + 2, v); v = np.where(voor & (e < 0), np.where(u < .8, ra + 1, ra + 2), v); e = np.maximum(np.abs(z) - 2.6, np.abs(y - 7.2) - 2.2); v = np.where(zijk & (e < 1.1), wi + 2, v); v = np.where(zijk & (e < 0), ra, v); return li + .08, v
    B.erbij(c, q, a, lambda p: doos3(p, (4, dk + 5, 0), (11.5, 7.5, 6.5), .7), 24, Mat(wi, 4, [.64, .44, .26], tex=B.tex(c, q, a, ht)), 601, hoog=dk + 5)
    B.erbij(c, q, a, lambda p: doos3(p, (4, dk + 13.4, 0), (13.6, 1.5, 8.4), .9), 28, Mat(ro, 2, [.55]), 602, hoog=dk + 13)
    def st(p, n, li, v): y = p[1] - dk; return li, np.where((y > 23.5) & (y < 26.5), ro + (li < .5), np.where(y > 29.2, k_, v))
    B.erbij(c, q, a, lambda p: draai3(p, (9.5, dk + 14, 1.), [(3.4, 0), (3.2, 12), (3.9, 12.6), (3.9, 15.2)]), 32, Mat(wi + 1, 3, [.60, .38], tex=B.tex(c, q, a, st)), 603, hoog=dk + 15)


def steiger(B, A, E, br, hg, c_, palen=(0, .5, 1), dik=1.5, seed=2, diep=3.):
    """steiger van losse planken op ronde palen, tussen twee plekken op het scherm (A dichtbij, E ver); br en hg in eenheden"""
    ho, k_ = c_; g0, g1 = B.O.grond(*A), B.O.grond(*E); v = g1 - g0; lg = np.hypot(v[0], v[2]); a = np.arctan2(v[0], v[2]); mid = (g0 + g1) / 2; toon = np.random.default_rng(seed).random(200)
    def dek(p): return doos3(draai(p, mid, a), (0, hg - dik * .1, 0), (br, dik * .1, lg / 2), .04)
    def tx(p, n_, li):
        x, y, z = draai(p, mid, a); ys = B.O.f * (B.O.eh - p[1]) / p[2]; u = np.log(ys) * 14 + .3; i = np.floor(u).astype(int); vl = np.full(len(li), -1); px = p[2] / B.O.f; bo = n_[1] > .6; kier = (u - i) * ys / 14 < 1.02; t = np.where(toon[i] > .72, 0, np.where(toon[i] < .16, 2, 1)); t = np.where(li < .55, np.minimum(t + 1, 3), t)
        vl = np.where(bo, np.where(kier, ho + 2 + (li < .55), ho + t), vl); rnd_ = bo & (np.abs(x) > br - px * 1.1); vl = np.where(rnd_ & ~kier, ho + (x > 0) * 1, vl); return li, vl
    B.D.append(Ding(dek, mid + (0, hg, 0), lg / 2 + br + 1, Mat(ho, 4, [.7, .46, .24], tex=tx), rand=True, groep=700))
    B.D.append(Ding(lambda p: doos3(draai(p, mid, a), (0, hg - dik * .34, 0), (br * .92, dik * .16, lg / 2 - .05), .02), mid + (0, hg, 0), lg / 2 + br + 1, Mat(ho + 2, 2, [.42]), rand=True, groep=701))
    for f in palen:
        for zx in (-1, 1):
            q = g0 + v * f; e = np.array([np.cos(a), 0, -np.sin(a)]) * zx * (br + .02); w = q + e; B.D.append(Ding(lambda p, w=w: np.maximum(np.hypot(p[0] - w[0], p[2] - w[2]) - .20 * dik, np.maximum(p[1] - hg - .42 * dik, -diep - p[1])) - .02, w + (0, hg / 2, 0), hg + diep + 1, Mat(ho, 4, [.66, .42, .22], tex=lambda p, n_, li, w=w: (li, np.where(n_[1] > .7, ho, -1))), rand=True, groep=710 + int(f * 20) + 100 * (zx > 0)))


def paalring(b, p, c, k_, sch, seed, hg=9, br=6.2):
    """strijdplek van zand binnen een kring van ingegraven paaltjes: elk paaltje rond, met een lichte kop en een eigen hoogte. c = vier tinten hout"""
    x, y, a, e = p; r = np.random.default_rng(seed); z = np.linspace(0, 2 * np.pi, 1440); lg = np.r_[0, np.cumsum(np.hypot(np.diff(np.cos(z) * a), np.diff(np.sin(z) * e * 1.6)))]; n = int(lg[-1] / br); w = r.uniform(.82, 1.2, n); g = np.interp(np.r_[0, np.cumsum(w)][:-1] / w.sum() * lg[-1], lg, z)
    b[(ell(x + 4, y + hg + 1.5, a + 3, e + 1.5) < 1) & (yy > y)] = sch
    ach = np.round(y - e * np.sqrt(np.clip(1 - (dx_(x) / a) ** 2, 0, 1))); nr = np.searchsorted(np.sort(np.cos(g[np.sin(g) < 0])), dx_(x) / a)
    for k_y, kl in ((-1, c[0]), (0, c[1]), (1, c[2])): q = (yy == ach + k_y + (nr % 3 == 0) * (k_y < 1)) & (np.abs(dx_(x)) < a * .985); b[q] = kl
    q = (nr != np.roll(nr, 1, 1)) & (yy >= ach - 1) & (yy <= ach + 1) & (np.abs(dx_(x)) < a * .97); b[q] = c[2]
    for i in np.argsort(np.sin(g)):
        s_ = np.sin(g[i])
        if s_ < -.12: continue
        X, Y = x + np.cos(g[i]) * a, y + s_ * e; h_ = (hg if s_ > 0 else 2.2 + 1.2 * abs(np.cos(g[i]))) + r.uniform(-1.1, 1.1); half = br * w[i] * (.30 + .24 * abs(s_)); top_ = Y - (1.2 if s_ > 0 else 2.0) + r.uniform(-.5, .5); bot = Y + h_ if s_ > 0 else Y + 1.5
        X0, X1 = int(round(X - half)), int(round(X + half)); kan = np.cos(g[i])
        for X_ in range(X0, X1 + 1):
            f = (X_ - X) / max(half, 1); t = (1 if f < .30 else 2) + (kan > .45); y0 = int(round(top_ + .9 * f * f)); y1 = int(round(bot - .8 * f * f))
            for Y_ in range(y0, y1 + 1):
                if 0 <= Y_ < H: b[Y_, X_ % W] = k_ if X_ == X1 or Y_ == y1 else c[0] if Y_ <= y0 + (s_ > .2) else c[min(0 if f < -.45 and kan < .3 else t, 3)]
    m = ell(x, y - .2, a - 1.5, e - .9) < 1; return m


def ton(B, sx, sy, w, h, c_, groep, a=0., lig=0):
    """houten ton: bolle duigen met twee ijzeren banden en een deksel"""
    c, q = B.plek(sx, sy); ho, k_ = c_
    def tx(p, n, li, v):
        y = p[1] / h; hk = np.arctan2(p[0], -p[2]); s_ = np.sin(hk + .0); t = np.where(s_ < -.72, 1, np.where(s_ < -.05, 0, np.where(s_ < .55, 1, 2))); t = np.where(np.min([np.abs(s_ - k) for k in (-.45, .10, .60)], 0) < .55 / w, np.minimum(t + 1, 3), t); bd = (np.abs(y - .22) < .6 / h) | (np.abs(y - .78) < .6 / h); t = np.where(bd, 3, t); r_ = np.hypot(p[0], p[2])
        return li, np.where((n[1] > .6) & (y > .9), np.where(r_ < w * .62, ho + 1, ho), ho + t)
    B.erbij(c, q, a, lambda p: draai3(p, (0, lig, 0), [(w * .80, 0), (w * .97, h * .28), (w, h * .5), (w * .97, h * .72), (w * .82, h), (w * .80, h + .1)]), h + w + lig, Mat(ho, 4, [.66, .44, .26], tex=B.tex(c, q, a, lambda p, n, li, v: tx(p - np.array([0, lig, 0])[:, None], n, li, v))), groep, hoog=lig + h / 2)


def kist(B, sx, sy, w, h, d, a, c_, vrucht, groep, op=0.):
    """kist van latten, tot de rand gevuld met fruit. vrucht = (licht, donker)"""
    c, q = B.plek(sx, sy); ho, k_ = c_
    def tx(p, n, li, v): y = (p[1] - op) / h; return li, np.where((np.abs(y - .5) < .10) & (n[1] < .5), ho + 3, v)
    B.erbij(c, q, a, lambda p: np.maximum(doos3(p, (0, op + h / 2, 0), (w, h / 2, d), .3), -doos3(p, (0, op + h, 0), (w - 1.1, 2.2, d - 1.1), .1)), w + h + op, Mat(ho, 4, [.62, .42, .24], tex=B.tex(c, q, a, tx)), groep, hoog=op + h / 2)
    r = np.random.default_rng(groep); P = [(x, op + h + .2 + r.uniform(0, .6), z) for x in np.linspace(-w + 3.0, w - 3.0, 4) for z in (-d * .42, d * .42)]
    B.erbij(c, q, a, lambda p: np.min([bol3(p, e, 2.3) for e in P], 0), w + d + h + op, Mat(vrucht, 2, [.66], tex=B.tex(c, q, a, lambda p, n, li, v: (li, np.where(n[1] < .45, ho + 3, np.where((li > .60) & (n[0] < .25), vrucht, vrucht + 1))))), groep + 1, rand=False, hoog=op + h)


def parasol(B, sx, sy, r_, h, c_, groep):
    """ronde tafel onder een rood-wit gestreepte parasol: acht banen die elk hun eigen licht vangen, met een geschulpte rand"""
    c, q = B.plek(sx, sy); ho, wi, ro, k_ = c_; dak = 7.
    def f(p): R = np.hypot(p[0], p[2]); hk = np.arctan2(p[0], p[2]); y = p[1] - h; bol = dak * np.sqrt(np.clip(1 - (R / (r_ + .3)) ** 2, 0, 1)); d = np.maximum(np.maximum(y - bol, bol - 1.8 - y - .0), R - r_); return np.maximum(d, -y - 1.6 + .9 * np.abs(np.sin(hk * 4))) * .55
    def tx(p, n, li, v): hk = np.arctan2(p[0], p[2]); s_ = np.floor((hk + np.pi + .35) / (2 * np.pi) * 8) % 2 == 0; ond = n[1] < -.2; return li, np.where(ond, ro + 1, np.where(s_, ro + (li < .56), wi + (li < .66).astype(int) + (li < .44)))
    B.erbij(c, q, .2, f, r_ + 10, Mat(wi, 4, tex=B.tex(c, q, .2, tx)), groep, hoog=h)
    B.erbij(c, q, 0, lambda p: np.hypot(p[0], p[2]) - .8 + 9 * (p[1] > h + 6) + 9 * (p[1] < 0), h, Mat(wi + 1, 3, [.6, .4]), groep + 1, rand=False, hoog=h / 2)
    B.erbij(c, q, 0, lambda p: np.minimum(draai3(p, (0, 0, 0), [(r_ * .72, 7), (r_ * .76, 8), (r_ * .72, 9.4)]), draai3(p, (0, 0, 0), [(3.4, 0), (1.4, 1.6), (1.3, 7)])), r_ + 6, Mat(ho, 4, [.66, .42, .24]), groep + 2, hoog=5)


def kruk(B, sx, sy, r_, h, kl, c_, groep):
    """ronde kruk met een gekleurde zitting"""
    c, q = B.plek(sx, sy); ho = c_; B.erbij(c, q, 0, lambda p: draai3(p, (0, 0, 0), [(r_ * .55, 0), (r_ * .5, h * .6), (r_, h * .62), (r_, h)]), r_ + h, Mat(ho, 4, [.66, .42, .24], tex=B.tex(c, q, 0, lambda p, n, li, v: (li, np.where(p[1] > h * .58, kl + ((li < .55) | (n[1] < .5)), v)))), groep, hoog=h / 2)


def kraam(B, sx, sy, w, a, c_, streep, waar, groep):
    """marktkraam: toonbank van planken met waar erop, vier stijlen en een schuin, gestreept zeil met een geschulpte rand"""
    c, q = B.plek(sx, sy); ho, wi, k_ = c_; d = w * .62; h = w * .85; H1 = h + w * 1.05
    B.erbij(c, q, a, lambda p: doos3(p, (0, h / 2, 0), (w, h / 2, d), .5), w * 2, Mat(ho, 4, [.62, .42, .24], tex=B.tex(c, q, a, lambda p, n, li, v: (li, np.where((n[1] < .5) & ((np.abs(p[1] - h * .5) < .6) | (p[1] > h - 1.6)), ho + 3 - 3 * (p[1] > h - 1.6), v)))), groep, hoog=h / 2)
    B.erbij(c, q, a, lambda p: np.min([bol3(p, (x, h + 1.2, -d * .45), 2.1) for x in np.arange(-w + 3, w - 1.5, 4.1)], 0), w * 2, Mat(waar, 2, [.6]), groep + 1, rand=False, hoog=h)
    B.erbij(c, q, a, lambda p: np.min([np.maximum(np.hypot(p[0] - x, p[2] - z) - .8, np.maximum(p[1] - H1 + 1.2 - .5 * z, -p[1])) for x in (-w + .8, w - .8) for z in (-d + .6, d - .6)], 0), w * 3, Mat(ho + 1, 3, [.5, .3]), groep + 2, hoog=H1 / 2)
    def zeil(p): x, y, z = p; Y = H1 + 1.5 - (z - 0) * -.42 - .03 * z * z * 0; Y = H1 + 1. + .55 * z + 1.2 * np.sin((z / d + 1) * 1.57); br = np.maximum(np.abs(x) - w - 1.8, np.abs(z + 1) - d - 3.); fl = np.maximum(np.maximum(np.abs(z + d + 3.6) - .7, np.abs(x) - w - 1.8), np.maximum(y - Y, Y - 5. - 1.1 * np.abs(np.sin(x * np.pi / 4.4)) - y)); return np.minimum(np.maximum(np.maximum(y - Y, Y - 1.5 - y) * .8, br), fl) * .8
    def tx(p, n, li, v): s_ = np.floor((p[0] + 100 * 4.4 + 2.2) / 4.4) % 2 == 0; ond = n[1] < -.3; dn = (li < .60).astype(int); vr = (p[2] < -d - 2.6) & (n[1] < .5); return li, np.where(ond, ho + 3, np.where(s_, streep + np.minimum(dn + vr, 1), wi + dn + vr))
    B.erbij(c, q, a, zeil, w * 2.2, Mat(wi, 4, tex=B.tex(c, q, a, tx)), groep + 3, hoog=H1)


def hemel2(s, tot, dag, avond, nacht, vrij=None):
    """zon en maan boven de kim op lijn `tot`, elk moment op een eigen plek: (x, y, straal) of None. Geeft de kleuren"""
    c = s.k([(255, 255, 246), (255, 246, 210)], [(255, 246, 190), (255, 196, 112)], [(250, 246, 226), (190, 190, 214)]); lucht = s.img.copy(); vr = (lucht == L) & (yy < tot)
    if vrij is not None: vr &= vrij
    def teken(p, t):
        i = lucht.copy()
        if p is None: return i
        x, y, r_ = p; d = np.hypot(dx_(x), yy - y)
        if t < 2: i[vr & (d < r_ + 2.4)] = c + 1
        i[vr & (d < r_ + .4)] = c
        if t == 2:
            for a, e, q in ((-2, -1, 1.5), (2, 2, 1.5), (1, -4, 1.1)): i[vr & (d < r_ - .6) & (np.hypot(dx_(x + a), yy - y - e) < q)] = c + 1
        return i
    s.img = teken(dag, 0); s.anders = {1: teken(avond, 1), 2: teken(nacht, 2)}; return c


def lichtbaan(i, x, y0, y1, m, kl, seed, wijd=.35):
    """weerschijn van een lage zon of maan: korte golflijnen onder elkaar, naar voren toe breder uit elkaar"""
    r = np.random.default_rng(seed); y = y0
    while y < y1:
        h = 2.5 + (y - y0) * wijd; X = x + r.uniform(-.35, .35) * h; v = max(1, int(h * r.uniform(.5, 1.)))
        for a in range(-v, v + 1):
            q = int(X + a) % W
            if m[y, q]: i[y, q] = kl
        y += 1 if y < y0 + 3 else 2


def spiegel(b, m, diep, kl, y0, seed=1):
    """weerspiegeling onder een ding: het masker loopt met golvende onderbrekingen door in het water"""
    for x in range(W):
        k = np.nonzero(m[:, x])[0]
        if not len(k): continue
        Y = k.max()
        for j in range(1, diep + 1):
            yq = Y + j
            if yq < H and b[yq, x] in y0 and (j < 3 or (yq + int(1.6 * np.sin(x * .32 + yq))) % 3 != 0): b[yq, x] = kl


def kei3(b, x, y, w, c, sch):
    """steentje van een paar pixels: lichte kop, donkere voet, schaduw rechts"""
    b[y + 1, x - w + 1:x + w + 3] = sch; b[y, x - w:x + w + 1] = c + 3; b[y - 1, x - w:x + w + 1] = c + 1; b[y - 1, x + w - 1:x + w + 1] = c + 2
    if w > 1: b[y - 2, x - w:x + w] = c; b[y - 2, x + w - 1] = c + 1
    if w > 2: b[y - 3, x - w + 1:x + w - 1] = c


def struik3(b, x, y, a, C, k_, sch, plek):
    """bolle struik met een omtrek: vijf bladtrossen, elk met een lichte kop en een donkere voet, de achterste donkerder. C = vier tinten"""
    b[(ell(x + a * .45, y + .3, a * 1.15, max(1.3, a * .20)) < 1) & plek] = sch; T = ((0, .62, .50, .40, 1), (-.56, .34, .46, .38, 1), (.58, .32, .44, .36, 1), (-.16, .30, .46, .36, 0), (.34, .16, .36, .26, 1), (-.62, .12, .34, .24, 0))
    al = np.any([(ell(x + u * a, y - w * a, p * a, q * a) < 1) for u, w, p, q, _ in T], 0) & (yy <= y); om = (np.roll(al, 1, 0) | np.roll(al, -1, 0) | np.roll(al, 1, 1) | np.roll(al, -1, 1)) & ~al; b[om] = k_
    for u, w, p, q, d in T:
        dx, dy = dx_(x + u * a) / (p * a), (yy - y + w * a) / (q * a); d_ = np.hypot(dx, dy); m = (d_ < 1) & (yy <= y); z = np.roll(m, 1, 0) & ~m & al; b[z & np.isin(b, C[:3])] = C[3]; tint(b, m, -dx * .42 - dy * .72 + .5 * np.sqrt(np.clip(1 - d_ * d_, 0, 1)), [C[min(i + d, 3)] for i in range(4)], (.74, .10, -.42), 3)


def zandlijntjes(b, plekken, licht, sch, plek):
    """windribbels in het zand: korte gebogen rug met een schaduwlijn eronder, in groepjes"""
    for x, y, n in plekken:
        for dx, dy, v in ((0, 0, 1.), (n * .55, 3, .7)):
            m = int(n * v)
            for i in range(m):
                Y = int(round(y + dy - 1.5 * np.sin(np.pi * i / m) + .5 * np.sin(i * .8 + x))); X = int(x + dx + i) % W
                if 0 <= Y < H - 1 and plek[Y, X] and plek[Y + 1, X]:
                    b[Y, X] = licht
                    if 0 < i < m - 1: b[Y + 1, X] = sch


# ================================================================ 2. Puerto Siesta: de slaperige haven, gezien vanaf het plein, met de boot aan het eind van de steiger
def _haven(til=0., wind=0.):
    s = start('haven', [(0, (120, 206, 236), (120, 78, 150), (12, 18, 62)), (11, (222, 246, 236), (255, 196, 126), (52, 74, 134)),
                        (12, (54, 168, 206), (196, 106, 130), (30, 54, 116)), (30, (62, 192, 214), (228, 138, 134), (34, 66, 130)), (52, (110, 220, 218), (250, 180, 146), (52, 98, 156)),
                        (111, (120, 224, 220), (250, 186, 150), (58, 104, 160))], [(214, 184, 134), (184, 112, 104), (52, 58, 104)])
    b = s.img; O = Oog(6., 11.5, 250.); B = Bouw(O); D = B.D
    k_ = s.k([(62, 38, 52)], [(66, 28, 56)], [(16, 14, 42)])
    wi = kls(s, [(255, 249, 226), (238, 226, 212), (202, 188, 190), (150, 138, 156)], [(255, 230, 184), (250, 196, 164), (206, 136, 142), (142, 84, 116)], [(162, 170, 206), (126, 136, 184), (86, 94, 146), (54, 58, 106)])
    ora = kls(s, [(255, 178, 104), (238, 132, 72), (198, 86, 58), (138, 52, 54)], [(255, 178, 96), (240, 116, 66), (186, 66, 64), (118, 38, 62)], [(142, 116, 162), (106, 78, 138), (74, 50, 110), (44, 28, 76)])
    gb = kls(s, [(255, 224, 132), (240, 192, 96), (202, 146, 80), (142, 82, 62)], [(255, 214, 120), (250, 168, 92), (206, 116, 86), (152, 76, 74)], [(150, 144, 164), (112, 104, 140), (78, 70, 114), (58, 52, 98)])
    bl = kls(s, [(120, 200, 246), (64, 142, 222), (42, 94, 178), (34, 58, 122)], [(190, 164, 206), (124, 108, 182), (84, 68, 146), (54, 38, 104)], [(92, 128, 204), (58, 88, 170), (38, 58, 130), (22, 32, 86)])
    ho = kls(s, [(232, 172, 112), (190, 122, 78), (142, 82, 62), (92, 50, 52)], [(255, 180, 112), (216, 122, 82), (152, 76, 74), (92, 42, 62)], [(118, 112, 150), (86, 80, 124), (58, 52, 98), (34, 28, 68)])
    gr = kls(s, [(178, 222, 88), (98, 178, 78), (44, 126, 78), (24, 78, 70)], [(236, 188, 84), (164, 134, 74), (100, 92, 76), (56, 54, 70)], [(74, 134, 138), (46, 98, 118), (28, 66, 94), (16, 40, 68)])
    ro = kls(s, [(238, 84, 78), (176, 44, 66)], [(238, 80, 72), (160, 38, 68)], [(150, 66, 108), (92, 36, 84)])
    za = kls(s, [(255, 249, 226), (250, 228, 180), (230, 198, 144), (196, 154, 112)], [(255, 230, 184), (250, 192, 140), (222, 148, 120), (172, 98, 104)], [(162, 170, 206), (116, 122, 164), (84, 88, 138), (54, 56, 104)])
    ra = s.k([(70, 96, 140), (64, 142, 222), (42, 94, 178)], [(255, 232, 140), (124, 108, 182), (84, 68, 146)], [(255, 222, 128), (58, 88, 170), (38, 58, 130)])
    G4 = [.68, .46, .27]
    # land en water
    kst = np.interp(np.arange(W), *zip(*boog([(-1, 47), (14, 47.5), (34, 49), (52, 52), (66, 57), (80, 63), (96, 66), (110, 63), (122, 56), (136, 51), (156, 49), (180, 47.5), (204, 45.5), (222, 45), (257, 46.5)], 8))); land = yy > kst[None]
    b[land] = za + 1; d = kustlijn(O, land); s.kust = d
    r = np.random.default_rng(3); lob = d + .10 * np.sin(xx * .31 + 2 * np.sin(xx * .09)); 
    sc = s.k([(255, 255, 255), (168, 240, 232), (126, 226, 222), (190, 246, 238)], [(255, 244, 214), (255, 206, 168), (252, 184, 150), (255, 220, 184)], [(190, 220, 246), (92, 146, 192), (62, 112, 168), (120, 172, 210)]); s.kring(sc, 4, 26)
    for lo, hi, k in ((0, .34, 0), (.34, .75, 1), (.75, 1.25, 2)): b[~land & (lob >= lo) & (lob < hi) & (yy > 40)] = sc + k
    b[land & (lob > -.40)] = za + 2; b[land & (lob > -.18)] = za + 3
    # huizen
    def huis(sx, sy, w, h, d, dh, a, pan, wand, deur, gid, ov=3.4):
        c, q = B.plek(sx, sy)
        def mt(p, n, li, v):
            x, y, z = p; voor = n[2] < -.7; zijk = np.abs(n[0]) > .7; u = np.where(voor, x, z); B_ = np.where(voor, w, d)
            pl = (y < h * .30 + 1.2 * np.sin(np.floor(u / 5.) * 2.4)) | (np.abs(np.abs(u) - B_) < 2.6 + 1.2 * (np.floor(y / 4.) % 2)); rij = np.floor(y / 4.); vg = (np.abs(y / 4. - rij) < .22) | (np.abs((u / 6.4 + .5 * (rij % 2)) % 1) < .14); li = li + .10
            v = np.where(pl, wi + np.clip((li < .62).astype(int) + (li < .42) + vg, 0, 3), v)
            def raam(U, Y, hw, hh, m):
                nonlocal v
                e = np.maximum(np.abs(u - U) - hw, np.abs(y - Y) - hh); v = np.where(m & (e < 1.3), np.where((y > Y + hh) | (u < U - hw), wi, wi + 1), v); v = np.where(m & (e < 0), np.where(y > Y + hh - 1.1, bl + 3, ra), v); v = np.where(m & (e < 0) & (np.abs(u - U) < .55), wi + 1, v)
                bk = m & (np.abs(u - U) < hw + 1.4) & (y < Y - hh - .2) & (y > Y - hh - 2.6); v = np.where(bk, np.where(y > Y - hh - 1.3, np.where(np.floor(u / 1.6) % 2 == 0, ro, gr + 1), ho + 2), v)
            raam(-w * .56, h * .56, 2.9, 2.6, voor); raam(w * .56, h * .56, 2.9, 2.6, voor); raam(0, h * .56, 2.9, 2.6, zijk)
            de = np.maximum(np.abs(u) - 3.3, y - h * .74); v = np.where(voor & (de < 1.5), ho + 2, v); v = np.where(voor & (de < 1.5) & (u < -3), ho + 1, v); v = np.where(voor & (de < 0), np.where(u < 1.6, deur, deur + 1), v); v = np.where(voor & (de < 0) & (np.hypot(u - 1.6, y - h * .34) < .8), gb, v)
            v = np.where(voor & (y > h - 3.4) & (v == -1), wand + 3, v); return li, v
        B.erbij(c, q, a, lambda p: gevelmuur(p, w, h, d, dh) * .95, w + d + h + dh, Mat(wand, 4, G4, tex=B.tex(c, q, a, mt)), 100 + gid, hoog=h / 2)
        B.erbij(c, q, a, lambda p: zadel(p, w, h, d, dh, ov) * .9, w + d + dh, Mat(pan, 4, [.66, .44, .26], tex=B.tex(c, q, a, lambda p, n, li, v: pannen(p, n, li, v, pan, d, ov, h, dh, w, rand=ho + 1, seed=gid + 1))), 200 + gid, hoog=h + dh / 2)
        B.erbij(c, q, a, lambda p: doos3(p, (0, .8, -d - 2.4), (6, 1.2, 2.6), .4), 12 + d, Mat(wi, 4, G4), 300 + gid)
    huis(20, 70, 19, 20, 15, 17, .45, ora, gb, bl + 1, 0)
    huis(226, 50, 18, 17, 13, 14, -.45, bl, wi, ro, 1)
    boot(B, 124, 44, .22, (ho, wi, ro, ra, k_), .98, til)
    steiger(B, (97, 70), (111, 48.5), .95, .55, (ho, k_), (0, .5, 1), 1.0, 5, .55)
    kraam(B, 66, 62, 11, .30, (ho, wi, k_), ro, gb, 800)
    parasol(B, 104.5, 99, 9.4, 18, (ho, wi, ro, k_), 820)
    kruk(B, 93, 98.5, 3.6, 6, ro, ho, 825); kruk(B, 115, 101.5, 3.6, 6, ro, ho, 826)
    ton(B, 172, 51, 5.2, 12.5, (ho, k_), 830); ton(B, 184, 51.4, 5.2, 12.5, (ho, k_), 831); ton(B, 178, 51, 5.2, 12.5, (ho, k_), 832, lig=12.8)
    kist(B, 8, 84, 7.5, 7, 5, .4, (ho, k_), ro, 840); kist(B, 24, 86, 7.5, 7, 5, .3, (ho, k_), gr + 1, 842)
    r_ = reken(O, D, 200.); gd = r_['idn'] == -2
    # het lichte pad: van het plein naar de steiger
    pd = vlak(boog([(82, 68), (80, 74), (66, 80), (46, 84), (20, 87), (-9, 89)], 8) + boog([(-9, 103), (24, 101), (56, 98), (84, 92), (102, 84), (110, 76), (110, 69)], 8)) & land & (yy > 66) & ((xx < 130) | (xx > 247)); b[pd] = za; q = pd & ~(np.roll(pd, 1, 0) & np.roll(pd, -1, 0) & np.roll(pd, 1, 1) & np.roll(pd, -1, 1)); b[q] = za + 2
    m = gd & (r_['sch'] < .5) & land; b[m] = za + 2
    wt = ~land & (yy > 11); bt = np.isin(r_['idn'], [i for i, d_ in enumerate(D) if d_.groep == 600]); zet(b, r_, D, k_); wk = (L, sc, sc + 1, sc + 2)
    # spiegeling en schuim langs boot en keien, dan golfjes
    dk = s.k([(40, 150, 182)], [(176, 96, 128)], [(26, 52, 108)]); spiegel(b, bt | (b == k_) & (np.roll(bt, 1, 0)), 5, dk, wk)
    q = np.pad(bt, ((1, 0), (0, 0)))[:H] & ~bt; q |= np.roll(q, 1, 0) & (np.sin(xx * .5) > .2); b[q & np.isin(b, (*wk, dk, k_)) & (yy > 40)] = sc
    gl = s.k([(196, 242, 240), (118, 216, 224), (70, 188, 212)], [(255, 214, 170), (246, 170, 146), (222, 134, 136)], [(130, 168, 218), (76, 112, 176), (44, 76, 142)]); s.kring(gl, 3, 30)
    golven(s, wt & (b == L), gl, ((30, 16, 5), (50, 32, 6), (8, 26, 5), (108, 25, 5), (74, 34, 6), (86, 50, 5), (152, 19, 5), (194, 22, 5), (174, 41, 7), (204, 33, 5), (146, 45, 5), (120, 55, 5), (240, 17, 4), (72, 45, 5), (40, 41, 5), (118, 16, 4)))
    roeiboot(b, 66, 21, 9, 1., (ho, k_), sc, wk, dk); roeiboot(b, 159, 19, 9, -1., (ho, k_), sc, wk, dk); dobber(b, 87, 50, wi, ro, k_, sc, wk); nopunt(b, k_)
    palmboom(b, 197, 50, 203, 13, -3, 4.2, 17, [ho, ho + 1, ho + 2, ho + 3], [gr, gr + 1, gr + 2, gr + 3], wind, .36, (ho + 1, ho + 3))
    for p_, sd in ((FOE, 5), (ME, 9)):
        m = paalring(b, p_, [ho, ho + 1, ho + 2, ho + 3], k_, za + 3, sd); b[m] = za + 1; zandlijntjes(b, ((144, 64, 14), (190, 70, 16), (166, 73, 11), (204, 61, 12)) if p_ is FOE else ((34, 109, 14), (74, 107, 16)), za, za + 2, m)
    plek = (b == za + 1) & (yy > 76); zandlijntjes(b, ((142, 98, 15), (196, 101, 17), (222, 95, 12), (232, 107, 12), (160, 108, 14), (118, 108, 10)), za, za + 2, plek)
    for x, y, w in ((134, 95, 2), (137, 97, 1), (212, 105, 3), (207, 107, 2), (180, 96, 2)): kei3(b, x, y, w, ho, za + 2)
    pluis(b, [(30, 10, 6, 3.4), (40, 7.6, 8, 5), (51, 8.6, 8, 5), (61, 10.4, 6, 3)], [wi, wi, wi + 1, wi + 2, wi + 2]); b[(yy == 12) & np.isin(b, (wi, wi + 1, wi + 2)) & (xx > 20) & (xx < 70)] = L; m = (yy >= 12) & (yy < 15) & np.isin(b, (wi, wi + 1, wi + 2)) & (xx > 20) & (xx < 70); b[m] = L
    zon = hemel2(s, 12, None, (92, 9, 6), (222, 5, 4)); lichtbaan(s.anders[1], 92, 13, 22, (b == L) | (b == gl) | (b == gl + 1) | (b == gl + 2), zon, 4)
    s.klr = dict(wk=wk, k_=k_, wi=wi, ora=ora, gb=gb, bl=bl, ho=ho, gr=gr, ro=ro, za=za, ra=ra, sc=sc)
    return s


def beelden(s, vak, standen, tempo, volgorde=None, wacht=0, fase=0, eigen=True):
    """film uit losse scenes: alleen het vak verandert, de rest blijft het gewone beeld"""
    X, Y, br, ho_ = vak; m = (yy >= Y) & (yy < Y + ho_) & (xx >= X) & (xx < X + br); q = {}
    for t in range(3): o = s.anders.get(t, s.img); q[t] = [o] + [np.where(m, z.anders.get(t, z.img), o) for z in standen]
    s.film(vak, q if eigen else {0: q[0]}, tempo, volgorde, wacht, fase)


def haven():
    s = _haven(); beelden(s, (88, 8, 72, 48), [_haven(.75), _haven(1.5)], 26, [0, 0, 1, 2, 2, 1]); beelden(s, (184, 0, 40, 32), [_haven(0, 1.), _haven(0, 2.)], 18, [0, 1, 2, 2, 1, 0], 70)
    s.paletten = PALET.get('haven'); return s


# ================================================================ 3. Ultimo Puerto: de smalle landtong, gezien vanaf het water: klif met trap, witte koepelhuizen op het strand en bovenop
def koepelhuis(B, sx, sy, w, a, kap, c_, gid, y0=0.):
    """rond wit huis: een muur die naar boven iets smaller wordt, een kraag, een glanzende koepel van gebogen banen met een knop, een deur in een ronde omlijsting en ramen die de ronding volgen. y0 = hoogte van de grond (eenheden)"""
    if y0: z_ = B.O.f * (B.O.eh - y0) / (sy - B.O.yh); c, q = np.array([(sx - B.O.cx) * z_ / B.O.f, y0, z_]), z_ / B.O.f
    else: c, q = B.plek(sx, sy)
    wi, ro, ra, k_ = c_; h = w * .72; dh = w * .98; grof = w < 14
    def muur(p): R = np.hypot(p[0], p[2]); return np.maximum(R - w * (1.02 - .06 * p[1] / h) - .8 * (p[1] < 2.6), np.abs(p[1] - h / 2) - h / 2 - 1) * .9
    def mt(p, n, li, v):
        x, y, z = p; hk = np.arctan2(x, -z); u = hk * w; li = li + .06
        if not grof: vg = ((np.abs(y - h * .20) < .55) & (np.sin(u * .35 + gid) > .1)) | ((np.abs(y - h * .62) < .55) & (np.sin(u * .30 + gid * 2) > .45)); li = li - .16 * vg
        for U in ((-.62, .62) if not grof else (-.56, .56)):
            U = U * w; g_ = max(w * .15, 1.6); e = np.maximum(np.abs(u - U) - g_, np.abs(y - h * .46) - g_); v = np.where((e < 1.2) & (not grof), np.where((y > h * .46 + g_) | (u < U - g_), wi, wi + 2), v); v = np.where(e < 0, np.where((u - U) + (y - h * .46) > g_ * 1.05, ra + 1, ra), v); v = np.where((e < 1.2) & (y < h * .46 - g_), wi + 3, v)
        return li, v
    B.erbij(c, q, a, muur, w * 1.6, Mat(wi, 4, [.66, .46, .30], tex=B.tex(c, q, a, mt)), 100 + gid, hoog=h / 2)
    B.erbij(c, q, a, lambda p: np.hypot(np.maximum(np.abs(np.hypot(p[0], p[2]) - w * .93) - 1.0, 0), p[1] - h) - (2.1 if not grof else 1.5), w * 1.4, Mat(wi, 4, [.62, .42, .27]), 100 + gid, hoog=h)
    def kt(p, n, li, v):
        hk = np.arctan2(p[0], -p[2]); y = (p[1] - h) / dh; m = np.abs((hk / (np.pi / 4) + .5) % 1 - .5) * np.pi / 4 * np.sqrt(np.clip(1 - y * y, .02, 1)) * w; hl = np.hypot((hk + .75) * 1.1, (y - .52) * 1.6); t = (li < .82).astype(int) + (li < .52) + (li < .33); t = np.where((hl < .34) & (hl > .06), 0, np.maximum(t, 1)); t = np.where((m < .55) & (not grof), np.minimum(t + 1, 3), t); return li, kap + t
    B.erbij(c, q, a, lambda p: ei3(p, (0, h, 0), (w * .95, dh, w * .95)), w * 1.5, Mat(kap, 4, tex=B.tex(c, q, a, kt)), 200 + gid, hoog=h + dh / 3)
    B.erbij(c, q, a, lambda p: np.minimum(bol3(p, (0, h + dh + 1.0, 0), 2.2 if not grof else 1.5), bol3(p, (0, h + dh + 3.6, 0), 1.2 if not grof else .5)), 6, Mat(wi, 4, [.62, .42, .27]), 300 + gid, hoog=h + dh + 1)
    # portaal: een ronde boog die uit de muur steekt, met een stoepje
    b_, hd = w * .21, h * .74
    boogje = lambda p, r_: np.maximum(np.where(p[1] > hd - b_, np.hypot(p[0], p[1] - hd + b_), np.abs(p[0])) - r_, -p[1])
    def dt(p, n, li, v): e = boogje(p, b_); voor = n[2] < -.6; v = np.where(voor & (e < 0), ro + ((p[0] > b_ * .45) | (np.abs(p[0]) < .5) & (not grof)), v); v = np.where(voor & (np.hypot(p[0] - b_ * .3, p[1] - hd * .45) < .8) & (not grof), wi, v); return li, v
    B.erbij(c, q, a, lambda p: np.maximum(boogje(p, b_ + (2.2 if not grof else 1.2)), np.abs(p[2] + w * .9) - w * .20) - .2, w * 1.5, Mat(wi, 4, [.60, .42, .27], tex=B.tex(c, q, a, dt)), 400 + gid, rand=not grof, hoog=hd / 2)
    if not grof: B.erbij(c, q, a, lambda p: doos3(p, (0, .7, -w * 1.12), (b_ + 3.4, 1., w * .14), .4), w * 1.7, Mat(wi, 4, [.62, .42, .27]), 500 + gid)


def klif(B, V, HK, c_, groep, seed=1, lob=.75, golfl=3.6, hg=None):
    """klif met een grasdek: V = plattegrond (x, z), HK = hoogte. De wand bestaat uit een rij zware, ronde pijlers van ongelijke breedte met diepe kloven ertussen, elk met een uitstekende
    middenbank, en gras dat in kwasten over de rand hangt. c_ = (rots (4), gras (4))"""
    ro, gr = c_; hg = hg or gr + 1; m_ = np.array([np.mean([v[0] for v in V]), HK / 2, np.mean([v[1] for v in V])]); R = max(np.hypot(v[0] - m_[0], v[1] - m_[2]) for v in V) + HK
    r = np.random.default_rng(seed); br = np.cumsum(r.uniform(.65, 1.45, 80)) * golfl; br -= br[40]; uit = r.uniform(-.5, .5, 81); bank = r.uniform(.40, .62, 81)
    def pijler(p): u = p[0] + p[2] * .8 + .35 * np.sin(p[1] * 1.1 + seed); i = np.clip(np.searchsorted(br, u), 1, 79); f = (u - br[i - 1]) / (br[i] - br[i - 1]); return u, i, f
    def f(p):
        u, i, g_ = pijler(p); bol = np.sqrt(np.clip(1 - (2 * g_ - 1) ** 2, 0, 1)); y = p[1] / HK; d = veel(p[0], p[2], V) + lob * (1 - bol) - uit[i] * .5 * bol - .30 * bol * np.clip((bank[i] - y) * 9, 0, 1) + .25 * y
        v = p[1] - HK; r_ = .3; return (np.hypot(np.maximum(d + r_, 0), np.maximum(v + r_, 0)) + np.minimum(np.maximum(d + r_, v + r_), 0) - r_) * .40
    def tex(p, n, li):
        u, i, g_ = pijler(p); px = p[2] / B.O.f; y = p[1] / HK; top_ = (n[1] > .6) & (p[1] > HK - .5); v = np.full(len(li), -1)
        t = np.where(g_ < .16, 1, np.where(g_ < .46, 0, np.where(g_ < .74, 1, 2))); voeg = np.minimum(g_, 1 - g_) * (br[i] - br[i - 1]) < px * .75; dy = (bank[i] + .05 * np.sin(u * 2.2) - y) * HK / px
        t = np.where((dy > 0) & (dy < 1.05), 0, np.where((dy <= 0) & (dy > -1.6), t + 1, t)); breuk = (np.abs(g_ - .55 - .12 * np.sin(p[1] * 2.4 + i)) * (br[i] - br[i - 1]) < px * .5) & (dy > 1.) & (i % 2 == 0); t = np.where(breuk, t + 1, t); t = np.where(y < .10, t + 1, t); t = np.where(voeg, 3, t); t = np.where((li < .20) & (g_ > .30), np.maximum(t, 2), t); t = np.where((li < .30) & (t == 0), 1, t); v = ro + np.minimum(t, 3)
        hang = p[1] > HK - .30 - .75 * np.abs(np.sin(u * 1.7 + seed)) * (.35 + .65 * np.abs(np.sin(u * .53 + 1))) - px; v = np.where(~top_ & hang, np.where((g_ < .5) & (p[1] > HK - .3 - 2 * px), hg, hg + 1), v); return li, np.where(top_, np.where(li > .60, gr, gr + 1), v)
    B.D.append(Ding(f, m_, R, Mat(ro, 4, [.62, .42, .25], tex=tex), groep=groep)); return len(B.D) - 1


def traptreden(B, X, z, HK, br, c_, groep, n=7, loop=3.4):
    """houten trap tegen een klif: treden met een licht loopvlak en een donker stootbord, en aan weerskanten een schuine wang met een leuning"""
    ho, k_ = c_; c = np.array([X, 0., z])
    def f(p): x, y, w_ = p[0] - X, p[1], p[2] - z; i = np.clip(np.floor((w_ / loop + 1) * n) + 1, 1, n); return np.maximum(np.maximum(y - i * HK / n, np.abs(x) - br), np.maximum(-loop - w_, w_ - .6)) * .5
    def tx(p, n_, li): return li, np.where(n_[1] > .6, ho, ho + 2)
    B.D.append(Ding(f, c + (0, HK / 2, 0), HK + loop + br, Mat(ho, 4, [.6, .4, .2], tex=tx), groep=groep))
    for s_ in (-1, 1): B.D.append(Ding(lambda p, s_=s_: np.minimum(staaf3(p, (X + s_ * (br + .12), .75, z - loop), (X + s_ * (br + .12), HK + .75, z), .17), np.min([staaf3(p, (X + s_ * (br + .12), HK * k, z - loop * (1 - k)), (X + s_ * (br + .12), HK * k + 1.0, z - loop * (1 - k)), .15) for k in (0, .5, 1.)], 0)), c + (0, HK / 2, 0), HK + loop + br, Mat(ho, 4, [.66, .42, .2]), groep=groep + 1 + (s_ > 0)))


def roeiboot(b, x, y, Lx, helt, c_, sc, wk, dk):
    """open roeibootje, schuin van boven gezien: een puntige rand rondom, de donkere binnenkant met twee bankjes en een bolle flank die naar rechts donkerder wordt. helt = hoeveel de rechterkant hoger ligt"""
    ho, k_ = c_; T = np.linspace(-1, 1, 41); bw, dp = Lx * .26, Lx * .34
    X = x + T * Lx; as_ = y - T * helt - Lx * .20 * np.abs(T) ** 2.6; w = bw * np.sqrt(np.clip(1 - np.abs(T) ** 2.3, 0, 1)); voor = as_ + w; ach = as_ - w * .75; bod = as_ + w + dp * (1 - .55 * np.abs(T) ** 4) + Lx * .04
    bx = x + T * Lx * (1 - .10 * ((bod - as_) > 0)); P = lambda u, v: list(zip(u, v))
    romp = vlak(P(X, as_) + P(bx, bod)[::-1]) | vlak(P(X, voor) + P(bx, bod)[::-1]); rnd = vlak(P(X, voor) + P(X, ach)[::-1]); al = romp | rnd
    schuim(b, ((x, y + dp + bw * .8, Lx * .95),), (sc, sc + 1), wk); spiegel(b, al, 2, dk, wk)
    om = (np.roll(al, 1, 1) | np.roll(al, -1, 1) | np.roll(al, 1, 0) | np.roll(al, -1, 0)) & ~al; b[om] = k_
    u = dx_(x) / Lx; b[al] = np.where(u < -.35, ho + 1, np.where(u < .45, ho + 1, ho + 2))[al]; vk = np.interp(xx, X, voor); q = al & (yy > vk + dp * .62); b[q] = np.where(u < .1, ho + 2, ho + 3)[q]; q = al & (np.abs(yy - vk - dp * .42) < .5); b[q] = np.where(u < .3, ho + 2, ho + 3)[q]
    bi = rnd & np.roll(rnd, 1, 0) & np.roll(rnd, -1, 0) & np.roll(rnd, 1, 1) & np.roll(rnd, -1, 1); b[rnd] = ho; b[bi] = ho + 3; q = bi & ~np.roll(bi, 1, 0); b[q] = ho + 2
    for t_ in (-.36, .30): q = bi & (np.abs(u - t_) < 1.3 / Lx + .03); b[q] = ho + 1; b[q & ~np.roll(q, -1, 1)] = ho + 2


def nopunt(b, k_):
    """haalt losse omtrekpixels weg die onder een ding uitsteken"""
    m = b == k_; r = lambda dy, dx: np.roll(m, (dy, dx), (0, 1)); q = m & r(1, 0) & ~r(-1, 0) & ~r(0, 1) & ~r(0, -1) & ~r(-1, 1) & ~r(-1, -1) & (r(1, 1) & r(1, -1)); q[:1] = q[-1:] = False; b[q] = np.roll(b, 1, 1)[q]
    m = b == k_; q = m & ~np.any([r(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], 0); b[q] = np.roll(b, 1, 1)[q]


def dobber(b, x, y, wi, ro, k_, sc, wk):
    """rood-witte dobber: een bolletje met een lichtkant, een witte band en een pen"""
    schuim(b, ((x, y + 3, 3.4),), (sc, sc + 1), wk); m = ell(x, y, 3.4, 3.4) < 1; o = ell(x, y, 4.3, 4.3) < 1; b[o & ~m] = k_; b[m] = ro; b[m & (dx_(x) > 1)] = ro + 1; b[m & (yy < y - .5)] = wi; b[m & (yy < y - .5) & (dx_(x) > .8)] = wi + 2; b[m & (dx_(x) < -1) & (yy == y - 2)] = wi
    b[y - 6:y - 3, x] = ro; b[y - 6:y - 3, x + 1] = k_


def waslijn(b, x0, y0, x1, y1, h, c_, fase, sch, plek):
    """waslijn schuin de diepte in: twee palen, een doorhangend touw en drie stukken wasgoed met plooien die in de wind bewegen"""
    ho, wi, ro, ora, k_ = c_
    for x, y, hh in ((x1, y1, h * .92), (x0, y0, h)):
        q = (ell(x + 4, y + .4, 6, 1.4) < 1) & plek; b[q] = sch
        for Y in range(int(y - hh), y + 1): b[Y, x] = ho; b[Y, x + 1] = ho + 2; b[Y, x + 2] = k_
        b[int(y - hh) - 1, x:x + 2] = k_; b[y + 1, x:x + 3] = k_
    n = x1 - x0; top_ = lambda x: (y0 - h + 1.5) + (y1 - y0 + h * .08) * (x - x0) / n + 2.6 * (1 - (2 * (x - x0) / n - 1) ** 2)
    for x in range(x0 + 2, x1): b[int(round(top_(x))), x] = k_
    lap = (((.08, .32), .52, (ro, ro, ro + 1), 1), ((.34, .64), .58, (wi, wi + 1, wi + 2), 1), ((.68, .95), .48, (ora, ora + 1, ora + 2), 0))
    for k, ((a, e), l_, c, hemd) in enumerate(lap):
        X0, X1 = x0 + a * n, x0 + e * n; br = X1 - X0; m = np.zeros((H, W), bool); P = {}
        for j in range(int(h * l_) + 2):
            f = j / (h * l_); dx = np.sin(fase - k * 1.1 - f * 2.2) * 1.7 * f ** 1.3
            for x in range(int(np.floor(X0)) - 3, int(np.ceil(X1)) + 4):
                u = (x + .5 - dx - X0) / br; rand_ = 0 if hemd and f < .34 else .20 if hemd else 0
                if hemd and f < .10 and abs(u - .5) < .16 or not (-.02 + rand_ <= u <= 1.02 - rand_) or f > 1 + .10 * np.sin(u * 6 + fase - k): continue
                Y = int(round(top_(np.clip(x, x0, x1)) + 1 + j)); m[Y, x] = True; P[Y, x] = (u, f)
        for (Y, x), (u, f) in P.items():
            pl = np.sin(u * 9.5 + fase - k * 1.1 + f * 1.4); t = 0 if pl > .15 else 1 if pl > -.62 else 2
            if not hemd and int(f * 5.2) % 2 == 1: t = min(t + 1, 2)
            b[Y, x] = c[t]
        r = (np.roll(m, 1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m & (yy > np.array([top_(np.clip(v, x0, x1)) for v in range(W)])[None] + .6); b[r] = k_


def eilandje(s, p, za, wt, sc, seed, dik=7):
    """strijdplek als een zandplaat in ondiep water: een afgeronde, natte zandrand en branding eromheen"""
    b = s.img; x, y, a, e = p; h = np.arctan2((yy - y - 3) / e, dx_(x) / a)
    for g_, k in ((10, sc + 2), (6.0, sc + 1), (3.0, sc)):
        f = np.hypot(dx_(x) / (a + g_), (yy - y - 4) / (e + dik * .5 + g_ * .42)) / (1 + .016 * np.sin(h * 9 + seed + g_) + .012 * np.sin(h * 17 + seed * 2)); q = (f < 1) & wt; b[q] = k
    m, al = plaat(b, p, (za, za + 1, za), (za + 1, za + 2, za + 2, za + 3), sc, seed, dik, .035)
    q = al & ~m; on = q & ~np.roll(al, -1, 0); b[on] = za + 3; bo = q & np.roll(m, 1, 0); b[bo & (dx_(x) < a * .3)] = za + 1; return m, al


def trapdrie(B, sx, sy, HK, br, lp, a, ho, groep, n=6):
    """houten trap in driekwart (naar trap3 uit g3_droog.py): treden met een licht bovenvlak, een dichte zijwang die de hoogte laat zien en aan weerskanten een leuning op palen.
    (sx, sy) = midden van de bovenste tree, recht eronder op de grond; maten in beeldpunten, a = draaiing"""
    c, q = B.plek(sx, sy); hoogte = lambda z: np.clip(np.floor((z / lp + 1) * n) + 1, 1, n) * HK / n
    def tx(p, nn, li, v):
        x, y, z = p; f = np.abs((y * n / HK + .5) % 1 - .5); zij = (np.abs(nn[0]) > .7) & (np.abs(x) > br - .6); v = np.where(f < .17, ho, ho + 2); o = hoogte(z) - y; naad = (np.abs((y + .3 * z) / 5.2 % 1 - .5) < .10) & (o > 3)
        return li, np.where(zij, np.where(o < 1.5, ho + 1, np.where(naad, ho + 3, ho + 2)), v)
    B.erbij(c, q, a, lambda p: np.maximum(np.maximum(p[1] - hoogte(p[2]), -p[1]), np.maximum(np.abs(p[0]) - br, np.maximum(-lp - p[2], p[2] - 7))) * .5, HK + lp + br, Mat(ho, 4, tex=B.tex(c, q, a, tx)), groep, hoog=HK / 2)
    def lat(p):
        d = np.full(p[0].shape, 99.)
        for s_ in (-1, 1):
            X = s_ * (br - .2)
            for z in (-lp + .8, -.6): y = 0 if z < -2 else HK; d = np.minimum(d, staaf3(p, (X, y, z), (X, y + (HK / n if z < -2 else 0) + 7.4, z), 1.05))
            d = np.minimum(d, staaf3(p, (X, HK / n + 5.6, -lp + .8), (X, HK + 5.6, -.6), .75))
        return d
    B.erbij(c, q, a, lat, HK + lp + br + 8, Mat(ho, 4, [.60, .40, .2], tex=B.tex(c, q, a, lambda p, nn, li, v: (li, np.where((-nn[0] * .6 + nn[1] * .6 - nn[2] * .3) > .30, ho, ho + 1)))), groep + 1, hoog=HK / 2)


def neuzenklif(B, V, NZ, HK, c_, groep, seed):
    """klif met gras erop: een wand (V) met neuzen (NZ, elk een eigen veelhoek van links achter naar rechts achter) die ongelijk breed en ongelijk ver naar voren steken. Drie lagen lopen over
    alles door: een uitstekende kap, een teruggeweken zachte band en een bredere voet; de linkerflank vangt licht, de rechterflank ligt in de schaduw"""
    ro, gr = c_; A_ = [v for P in (V, *NZ) for v in P]; m_ = np.array([np.mean([v[0] for v in V]), HK / 2, np.mean([v[1] for v in V])]); R = max(np.hypot(v[0] - m_[0], v[1] - m_[2]) for v in A_) + HK
    def lagen(p): u = p[0] + .4 * p[2]; g_ = .11 * np.sin(u * .31 + seed) + .05 * np.sin(u * .83 + 1); return u, HK * (.66 + g_), HK * (.37 + g_)
    def f(p):
        u, l1, l2 = lagen(p); y = p[1]; d = np.min([veel(p[0], p[2], P) for P in (V, *NZ)], 0) + .10 * np.sin(u * 1.7 + seed + .6 * y) + .07 * np.sin(u * 3.9 + 2) + .36 * np.clip((l1 - y) * 6, 0, 1) - .62 * np.clip((l2 - y) * 2.4, 0, 1); v = y - HK; r_ = .22
        return (np.hypot(np.maximum(d + r_, 0), np.maximum(v + r_, 0)) + np.minimum(np.maximum(d + r_, v + r_), 0) - r_) * .55
    k_ = np.random.default_rng(seed); br = np.cumsum(k_.choice([3.2, 4.8, 7.0], 60)) - 80; tint_ = k_.integers(0, 3, 61)
    def tex(p, n, li):
        u, l1, l2 = lagen(p); px = p[2] / B.O.f; y = p[1]; top_ = (n[1] > .6) & (y > HK - .5); w_ = u + .35 * np.sin(y * 1.6 + 1); i = np.searchsorted(br, w_); af = np.min(np.abs(w_[None] - br[:, None]), 0)
        t = np.where(n[0] < -.42, 0, np.where(n[0] > .40, 2, np.where(tint_[np.clip(i, 0, 60)] == 0, 0, 1))); band = (y < l1) & (y > l2); t = np.where(band, np.minimum(t + 1, 3), t); t = np.where((y <= l1) & (y > l1 - 1.1 * px), np.minimum(t + 1, 3), t); t = np.where((y <= l2) & (y > l2 - 1.1 * px), 0, t)
        t = np.where((af < px * .55) & (n[0] < .4) & ~band, np.minimum(t + 1, 3), t); t = np.where((li < .22) & (n[0] > -.4), np.maximum(t, 2), t); v = ro + np.minimum(t, 3)
        hang = y > HK - .24 - .62 * np.abs(np.sin(u * 1.3 + seed)) * (.3 + .7 * np.abs(np.sin(u * .41 + 1))) - px; v = np.where(~top_ & hang, np.where(y > HK - .24 - 1.4 * px, gr + 1, gr + 2), v); return li, np.where(top_, np.where(li > .60, gr, gr + 1), v)
    B.D.append(Ding(f, m_, R, Mat(ro, 4, [.62, .42, .25], tex=tex), groep=groep)); return len(B.D) - 1


RIBBELS = {'lang': ((0, 0), (5, -1), (11, -2), (17, -1.2), (24, 0)), 'flauw': ((0, 0), (6, .6), (13, .2), (19, -1)), 'kort': ((0, 0), (4, -1), (8, -.6)), 'zwaai': ((0, 0), (5, -1.6), (10, -1), (15, .6), (21, .4)), 'dal': ((0, -1), (4, .4), (9, .8), (14, 0)), 'streek': ((0, 0), (3, .4), (6, .2)), 'boog': ((0, .6), (4, -.8), (9, -1.4), (12, -.6))}


def ribbels(b, plekken, licht, sch, plek):
    """rustige windribbels in het zand, elk een eigen getekende lijn; alleen het middenstuk heeft een schaduwlijn eronder. plekken = (x, y, naam in RIBBELS)"""
    for x, y, nm in plekken:
        P = np.array(RIBBELS[nm]); n = int(P[-1, 0]); v0, v1 = n * .22, n * .74
        for i in range(n + 1):
            Y = int(round(y + np.interp(i, P[:, 0], P[:, 1]))); X = (x + i) % W
            if 0 <= Y < H - 1 and plek[Y, X] and plek[Y + 1, X]:
                b[Y, X] = licht
                if v0 <= i <= v1: b[Y + 1, X] = sch


BLADEREN = {'breed': ((-1.0, .42, 1), (1.0, .36, 1), (-.62, .95, 1), (.55, 1.0, 1), (0, 1.15, 1), (-.85, .12, 0), (.85, .10, 0), (-.42, .62, 0), (.36, .60, 0)),
            'hoog': ((-.60, 1.0, 1), (.30, 1.55, 1), (.80, .9, 1), (-.85, .4, 1), (-.20, 1.25, 0), (.50, .80, 0), (.80, .2, 0), (-.55, .45, 0)),
            'schuin': ((1.25, .62, 1), (.75, 1.1, 1), (.1, 1.0, 1), (-.75, .35, 1), (1.0, .15, 0), (.55, .55, 0), (-.15, .55, 0)),
            'klein': ((-.95, .5, 1), (.9, .65, 1), (.05, 1.1, 1), (-.45, .55, 0), (.45, .35, 0)),
            'plat': ((-1.35, .30, 1), (1.3, .35, 1), (-.75, .72, 1), (.25, .85, 1), (.85, .66, 1), (-.9, .08, 0), (.9, .08, 0), (-.25, .42, 0), (.40, .32, 0))}


def bladstruik(b, x, y, a, vorm, C, k_, sch, plek):
    """struik van losse, puntige bladeren die uit een voet waaieren en overhangen: achterste bladeren donker, voorste met een lichte rug. vorm = naam in BLADEREN, a = halve breedte"""
    b[(ell(x + a * .4, y + .6, a * 1.15, max(1.3, a * .20)) < 1) & plek] = sch; al = (ell(x, y, a * .42, a * .34) < 1) & (yy <= y); voet = al.copy(); L_ = []
    for u, w, ach in BLADEREN[vorm]:
        m = np.zeros((H, W), bool); P = [(x + u * a * s_, y - 1 - w * a * (1.7 * s_ - .7 * s_ ** 2.4), a * .20 * min(1, .55 + s_ * 1.6) * (1 - s_) ** .55 + .30) for s_ in np.linspace(.08, 1, 22)]
        for X, Y, d_ in P: m |= ((xx + .0 - X) ** 2 + (yy - Y) ** 2 <= d_ ** 2) & (yy <= y)
        for X, Y, _ in P: m[min(int(round(Y)), y), int(round(X)) % W] = True
        L_.append((m, ach)); al |= m
    om = (np.roll(al, 1, 0) | np.roll(al, -1, 0) | np.roll(al, 1, 1) | np.roll(al, -1, 1)) & ~al; b[om] = k_; b[voet] = C[3]
    for m, ach in L_:
        o = np.roll(m, 1, 0) & ~m & al; b[o] = C[3] if not ach else C[2]; b[m] = C[1 + ach]
        if not ach: b[m & ~np.roll(m, 1, 0)] = C[0]
        else: b[m & ~np.roll(m, 1, 0) & (xx < x)] = C[1]


def huisrand(r_, D):
    """pixels direct naast een huis: daar blijft de omtrek staan"""
    h = np.isin(r_['idn'], [i for i, d_ in enumerate(D) if 60 <= (d_.groep or 0) < 600]); return h | np.roll(h, 1, 0) | np.roll(h, -1, 0) | np.roll(h, 1, 1) | np.roll(h, -1, 1)


def _vissersdorp(fase=0., wind=0.):
    s = start('vissersdorp', [(0, (150, 156, 226), (92, 62, 142), (12, 16, 56)), (9, (222, 186, 226), (214, 96, 130), (28, 40, 96)), (17, (255, 226, 208), (255, 186, 122), (66, 88, 148)),
                              (18, (84, 160, 208), (190, 106, 136), (32, 62, 122)), (50, (120, 208, 224), (244, 172, 154), (56, 100, 156)), (68, (92, 186, 218), (222, 134, 146), (42, 80, 142)), (111, (62, 128, 198), (132, 78, 138), (18, 38, 96))], [(214, 172, 148), (178, 106, 110), (48, 54, 104)])
    b = s.img; O = Oog(7., 17.5, 250.); B = Bouw(O); D = B.D
    k_ = s.k([(66, 40, 66)], [(70, 28, 62)], [(16, 14, 44)])
    wi = kls(s, [(255, 250, 238), (242, 226, 228), (206, 188, 212), (156, 140, 180)], [(255, 230, 190), (252, 194, 168), (208, 134, 148), (146, 84, 124)], [(172, 182, 220), (130, 140, 192), (90, 98, 154), (58, 62, 114)])
    ora = kls(s, [(255, 206, 148), (240, 150, 96), (200, 100, 78), (144, 86, 80)], [(255, 204, 124), (246, 130, 78), (194, 74, 74), (154, 76, 80)], [(156, 130, 170), (112, 86, 142), (78, 56, 114), (60, 54, 102)])
    bl = kls(s, [(200, 212, 255), (136, 154, 244), (96, 108, 208), (66, 70, 152)], [(236, 184, 202), (166, 124, 186), (116, 80, 158), (74, 46, 116)], [(140, 164, 232), (80, 104, 192), (52, 70, 148), (32, 42, 104)])
    ho = kls(s, [(236, 180, 134), (194, 128, 98), (144, 86, 80), (98, 54, 66)], [(255, 180, 116), (218, 122, 86), (154, 76, 80), (96, 42, 66)], [(124, 118, 156), (90, 84, 130), (60, 54, 102), (36, 30, 72)])
    gr = kls(s, [(186, 220, 112), (116, 184, 96), (56, 134, 94), (30, 84, 84)], [(238, 186, 88), (180, 138, 78), (112, 92, 80), (62, 52, 72)], [(80, 142, 142), (50, 102, 122), (30, 70, 98), (18, 42, 72)])
    ro = kls(s, [(236, 92, 92), (178, 52, 78)], [(238, 82, 76), (160, 40, 70)], [(152, 70, 112), (94, 40, 88)])
    za = kls(s, [(255, 250, 238), (250, 222, 184), (228, 188, 156), (194, 128, 98)], [(255, 230, 190), (250, 188, 140), (220, 144, 122), (218, 122, 86)], [(172, 182, 220), (112, 120, 168), (80, 86, 140), (90, 84, 130)])
    ra = s.k([(70, 88, 156), (176, 214, 244)], [(255, 222, 124), (255, 244, 186)], [(255, 214, 116), (255, 240, 170)])
    sc = s.k([(255, 255, 255), (188, 242, 236), (140, 222, 224), (206, 248, 240)], [(255, 244, 216), (255, 210, 172), (246, 178, 154), (255, 224, 188)], [(196, 224, 248), (98, 150, 196), (68, 116, 172), (126, 178, 214)]); s.kring(sc, 4, 26)
    GR = [gr, gr + 1, gr + 2, gr + 3]; HO = [ho, ho + 1, ho + 2, ho + 3]
    # het strand voor de klif
    land = vlak(boog([(14, 45), (18, 49), (30, 53.5), (54, 57), (84, 59), (112, 58), (136, 55), (156, 51), (180, 49.6), (210, 51), (230, 50), (238, 46)], 8) + [(238, 43), (14, 43)])
    b[land] = za + 1; d = kustlijn(O, land); wt = ~land & (yy > 17); lob = d + .10 * np.sin(xx * .27 + 2 * np.sin(xx * .08))
    for lo, hi, k in ((0, .34, 0), (.34, .85, 1), (.85, 1.5, 2)): b[wt & (lob >= lo) & (lob < hi) & (yy > 42)] = sc + k
    b[land & (lob > -.44) & (yy > 46)] = za + 2; b[land & (lob > -.20) & (yy > 46)] = za + 3
    gx = lambda sx, z: (sx - O.cx) * z / O.f; zk = O.grond(0, 45.5)[2]; HK = 3.7
    V = [(gx(20, zk), zk + 3), (gx(40, zk), zk), (gx(210, zk), zk), (gx(228, zk), zk + 3), (gx(238, zk + 26), zk + 26), (gx(214, zk + 60), zk + 60), (gx(30, zk + 60), zk + 60), (gx(12, zk + 22), zk + 22)]
    NZ = [[(gx(x0 - s0, zk), zk + 6), (gx(x0, zk), z_), (gx(x1, zk), z_ + dz), (gx(x1 + s1, zk), zk + 6)] for x0, x1, z_, dz, s0, s1 in ((33, 46, 56., 1.5, 7, 5), (52, 60, 59.5, .5, 4, 5), (92, 122, 54., -1., 6, 8), (150, 160, 60., .8, 6, 4), (172, 197, 57.5, 1.6, 7, 8))]
    neuzenklif(B, V, NZ, HK, (ora, gr), 50, 3)
    trapdrie(B, 74, 46, 15.5, 5.2, 12, -.55, ho, 60, 5)
    KL = (wi, ro, ra, k_); vy = lambda z: O.yh + O.f * (O.eh - HK) / z
    koepelhuis(B, 131, 54, 19, .14, ora, KL, 1); koepelhuis(B, 223, 49.5, 15, -.35, bl, KL, 2)
    koepelhuis(B, 48, vy(zk + 9), 11.5, .3, bl, KL, 3, HK); koepelhuis(B, 186, vy(zk + 12), 11, -.2, ora, KL, 4, HK)
    ton(B, 102, 56, 5, 12, (ho, k_), 830)
    steiger(B, (27, 93), (82, 58), 1.0, .62, (ho, k_), (0, .36, .72), 1.0, 5, .9)
    ST = Mat(ora, 4, [.76, .56, .36]); KEI = ((8, 40, 5, 7, .3, 3), (247, 58, 6, 8, .6, 9), (214, 99, 8, 9, .5, 8), (238, 33, 4, 5, .2, 12), (160, 104, 6, 7, .1, 5)); keien(B, KEI, ST)
    r_ = reken(O, D, 200.); gd = r_['idn'] == -2; b[gd & (r_['sch'] < .5) & land & (b == za + 1)] = za + 2
    dk = s.k([(58, 140, 190)], [(178, 100, 136)], [(30, 60, 118)]); q = gd & (r_['sch'] < .5) & wt; b[q & (b == L)] = dk
    # het grasdek loopt door naar achteren (de straal mist dat scherend bekeken vlak): direct uitgerekend
    zt = O.f * (O.eh - HK) / np.maximum(yy + .5 - O.yh, .01); xt = (KX + .5 - O.cx) * zt / O.f; dek = (yy + .5 > O.yh) & (np.min([veel(xt.ravel(), zt.ravel(), P) for P in (V, *NZ)], 0).reshape(H, W) < 0) & (r_['idn'] < 0); b[dek] = gr
    zet(b, r_, D, k_); b[dek & (b == k_) & ~huisrand(r_, D)] = gr; q = np.roll(dek, -1, 0) & ~dek & (r_['idn'] < 0); b[q] = k_
    for x_, y_, a_ in ((62, 30, 9), (196, 29.4, 8)): q = (ell(x_, y_, a_, 1.6) < 1) & dek & (b == gr); b[q] = gr + 1
    wk = (L, sc, sc + 1, sc + 2, dk)
    for x, y, a in [(k[0], k[1], k[2]) for k in KEI]: spiegel(b, ell(x, y - 2, a, 3) < 1, 3, dk, wk); schuim(b, ((x, y, a),), (sc, sc + 1), wk)
    for x, z_, h_, m_, dx, bo_, dik_ in ((26, 26, 8, 7, -2, -.6, 2.4), (63, 20, 18, 9, 4, 2, 2.8), (97, 18, 15, 9, 3, 1.6, 2.8), (105, 30, 7, 6.5, 2, .5, 2.2), (157, 14, 20, 10.5, 4, 2.6, 3), (163, 26, 11, 8, 4, 1.4, 2.4), (152, 32, 7, 6.5, -2, -.6, 2), (206, 20, 13, 8.5, 3, 1.2, 2.6)):
        y = int(round(vy(zk + z_))); b[(ell(x + 3, y + .3, 5, 1.2) < 1) & np.isin(b, (gr, gr + 1))] = gr + 2; palmboom(b, x, y, x + dx, y - h_, bo_, dik_, m_, HO, GR, 0, .46, veren=VEER6)
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = eilandje(s, p_, za, wt & (yy > 46) & (np.isin(b, wk)), sc, sd, 7)
        ribbels(b, ((141, 63, 'zwaai'), (186, 72, 'lang'), (205, 61, 'kort')) if p_ is FOE else ((30, 109, 'flauw'), (84, 107, 'boog')), za, za + 2, m)
    waslijn(b, 24, 51, 54, 53, 15, (ho, wi, ro, bl, k_), fase, za + 2, land)
    roeiboot(b, 107, 88, 13, 2.2, (ho, k_), sc, wk, dk); roeiboot(b, 13, 70, 10, -1.2, (ho, k_), sc, wk, dk); nopunt(b, k_)
    dobber(b, 121, 103, wi, ro, k_, sc, wk)
    gl = s.k([(206, 242, 246), (126, 206, 226), (84, 172, 212)], [(255, 214, 176), (244, 166, 152), (206, 120, 142)], [(140, 178, 224), (82, 120, 182), (50, 84, 148)]); s.kring(gl, 3, 30)
    golven(s, wt & (b == L), gl, ((66, 74, 6), (92, 72, 6), (8, 88, 6), (62, 88, 7), (84, 84, 7), (134, 98, 8), (164, 95, 7), (188, 101, 9), (232, 106, 8), (150, 107, 8), (246, 80, 5), (12, 60, 5), (12, 99, 6), (38, 78, 5), (212, 108, 8), (120, 86, 5), (246, 42, 4), (240, 92, 6)))
    zon = hemel2(s, 18, None, (83, 11, 6), (214, 6, 5)); lichtbaan(s.anders[1], 83, 19, 30, np.isin(b, (L, gl, gl + 1, gl + 2)), zon, 4)
    # tegels waar een paar pixels een vreemde kleur zouden krijgen: daar een buurtint die wel in het palet zit
    for x_, y_, van, naar in ((32, 40, ora + 2, ora + 1), (32, 40, ora + 3, ora + 1), (144, 40, ora, ora + 1), (216, 48, ra, wi + 3), (224, 48, sc + 2, L), (232, 32, ora + 2, ora + 1), (176, 16, ora, ora + 1), (184, 16, ora, ora + 1)):
        for i_ in (s.img, *s.anders.values()): q = i_[y_:y_ + 8, x_:x_ + 8]; q[q == van] = naar
    s.klr = dict(k_=k_, wi=wi, ora=ora, bl=bl, ho=ho, gr=gr, ro=ro, za=za, ra=ra, sc=sc, dk=dk, gl=gl, zon=zon); return s


def vissersdorp():
    s = _vissersdorp(); beelden(s, (16, 32, 48, 24), [_vissersdorp(k * np.pi / 3) for k in range(1, 6)], 12, [0, 1, 2, 3, 4, 5]); s.paletten = PALET.get('vissersdorp'); return s


# ================================================================ 1. Tango Coast: het kustpad onder het koraalrode klif, met de houten trap naar het palmbos en de zee aan twee kanten
def _kustpad(wind=0.):
    s = start('kustpad', [(0, (64, 170, 190), (112, 34, 92), (8, 20, 48)), (14, (150, 214, 196), (222, 70, 84), (18, 48, 78)), (27, (255, 240, 190), (255, 166, 84), (52, 104, 118)),
                          (28, (44, 158, 160), (176, 62, 92), (14, 56, 86)), (52, (92, 206, 184), (246, 136, 104), (36, 94, 116)), (84, (92, 206, 184), (246, 136, 104), (36, 94, 116)), (111, (34, 140, 156), (150, 48, 88), (10, 44, 76))], [(220, 174, 108), (176, 82, 70), (38, 62, 86)])
    b = s.img; O = Oog(6.5, 27.5, 250.); B = Bouw(O); D = B.D
    k_ = s.k([(74, 32, 46)], [(64, 16, 42)], [(8, 18, 36)])
    ora = kls(s, [(255, 178, 138), (234, 118, 92), (190, 72, 74), (122, 42, 60)], [(255, 156, 96), (232, 84, 66), (170, 40, 62), (100, 22, 52)], [(112, 120, 146), (78, 82, 120), (50, 52, 94), (26, 30, 64)])
    za = kls(s, [(255, 246, 206), (250, 220, 150), (228, 182, 112), (186, 132, 86)], [(255, 214, 138), (250, 164, 96), (214, 110, 80), (152, 62, 70)], [(142, 172, 178), (98, 130, 146), (66, 94, 120), (40, 62, 92)])
    ho = kls(s, [(226, 160, 100), (180, 106, 68), (130, 68, 56), (88, 40, 50)], [(255, 160, 92), (204, 92, 68), (138, 52, 62), (84, 26, 50)], [(100, 112, 134), (70, 80, 110), (44, 54, 86), (24, 32, 62)])
    gr = kls(s, [(206, 226, 82), (112, 176, 62), (42, 126, 74), (18, 78, 70)], [(244, 172, 66), (166, 108, 60), (100, 62, 66), (54, 32, 60)], [(82, 152, 128), (46, 110, 112), (24, 76, 92), (12, 46, 68)])
    ra = 0
    sc = s.k([(255, 255, 255), (196, 244, 220), (142, 226, 202), (212, 248, 232)], [(255, 236, 196), (255, 190, 142), (250, 160, 120), (255, 208, 164)], [(196, 232, 236), (96, 160, 168), (62, 124, 140), (124, 186, 190)]); s.kring(sc, 4, 26)
    GR = [gr, gr + 1, gr + 2, gr + 3]; HO = [ho, ho + 1, ho + 2, ho + 3]
    # strand met zee aan de overkant en rechts vooraan, en links een poel
    lij = boog([(-10, 40), (120, 41), (150, 47), (172, 49.5), (206, 49), (236, 51), (262, 50)], 8); land = vlak(lij + [(262, 80), (247, 83), (226, 91), (200, 95), (176, 97), (158, 101), (148, 107), (143, 116), (-10, 116)]) & ((xx < 252) | True)
    poel = ell(16, 86, 21, 7.4) / (1 + .10 * np.sin(np.arctan2((yy - 86) / 7.4, dx_(16) / 21) * 3 + 1) + .05 * np.sin(np.arctan2((yy - 86) / 7.4, dx_(16) / 21) * 5)) < 1; land &= ~poel
    b[land] = za + 1; d = kustlijn(O, land); wt = ~land & (yy > 27); lob = d + .10 * np.sin(xx * .29 + 2 * np.sin(xx * .09))
    for lo, hi, k in ((0, .30, 0), (.30, .72, 1), (.72, 1.25, 2)): b[wt & (lob >= lo * (1 - .4 * (yy > 78))) & (lob < hi * (1 - .4 * (yy > 78))) & (yy > 42)] = sc + k
    b[land & (lob > -.36) & (yy > 44)] = za + 2; b[land & (lob > -.16) & (yy > 44)] = za + 3
    gx = lambda sx, z: (sx - O.cx) * z / O.f; G = lambda sx, sy: (gx(sx, O.grond(0, sy)[2]), O.grond(0, sy)[2]); HK = 5.3
    V = [G(-60, 67), G(-12, 66), G(22, 65), G(46, 60), G(70, 58.5), G(92, 56), (gx(128, O.grond(0, 54)[2]), O.grond(0, 54)[2]), G(140, 53), G(152, 51.5), G(158, 48), (gx(158, 120), 120), (gx(-90, 120), 120)]
    klif(B, V, HK, (ora, za), 50, 4, .9, 4.2, ho + 1)
    trapdrie(B, 113, 55, 22.5, 7, 17, .55, ho, 60, 7)
    KEI = ((58, 86, 8, 9, .3, 3), (69, 88, 4.5, 5, .6, 9), (226, 44, 6, 7, .2, 5), (168, 41, 4.5, 6, .5, 8), (6, 105, 7, 7, .3, 12), (200, 106, 9, 10, .5, 7), (240, 103, 6, 6, .2, 15)); ST = Mat(ora, 4, [.76, .56, .36]); keien(B, KEI, ST)
    r_ = reken(O, D, 200.); gd = r_['idn'] == -2
    # het pad: van links naar de voet van de trap, met een uitloper die al slingerend smaller wordt en in het zand verdwijnt
    pd = vlak(boog([(99, 55), (97, 61), (91, 66), (79, 69), (62, 70), (44, 71.6), (28, 73), (10, 74), (-12, 77)], 8) + boog([(-12, 82), (10, 81), (30, 80), (46, 78), (62, 77.6), (75, 79), (83, 82.6), (87, 88), (90, 93), (96, 97.5), (104, 101), (113, 104)], 8) + boog([(119, 104.6), (114, 99), (110.5, 93), (111.5, 87), (109, 80), (105, 74), (106, 68), (109, 62), (110, 55)], 8)) & land
    pd |= ((ell(121, 107.6, 5.5, 1.1) < 1) | (ell(129, 109.6, 3.5, .8) < 1)); ru = np.round(.9 * np.sin(xx * .17 + yy * .23) + .5 * np.sin(xx * .41 + 2)).astype(int); pd = np.take_along_axis(pd, np.clip(yy + ru, 0, H - 1), 0) & land
    b[pd & (b == za + 1)] = za; q = pd & ~(np.roll(pd, 1, 0) & np.roll(pd, -1, 0) & np.roll(pd, 1, 1) & np.roll(pd, -1, 1)); b[q & (b == za) & (np.sin(xx * .37 + yy * .5) > -.55)] = za + 2
    b[gd & (r_['sch'] < .5) & land & np.isin(b, (za, za + 1))] = za + 2; oud = b.copy(); zet(b, r_, D, k_)
    m = (xx >= 158) & (xx < 163) & (yy < 48); b[m] = oud[m]; b[33:47, 158] = k_; b[29:32, 150:163] = oud[29:32, 150:163]; b[32, 150:158] = k_; nopunt(b, k_)
    dk = s.k([(36, 132, 146)], [(146, 48, 88)], [(12, 46, 78)]); wk = (L, sc, sc + 1, sc + 2, dk)
    for x, y, a, *_ in KEI:
        if not land[min(int(y), 111), x]: spiegel(b, ell(x, y - 2, a, 3) < 1, 3, dk, wk); schuim(b, ((x, y, a),), (sc, sc + 1), wk)
    # palmbos op het klif: achteraan donker en dicht, vooraan losse palmen in het licht
    vy = lambda z: O.yh + O.f * (O.eh - HK) / z
    for x, tx, ty, m_ in ((-3, -3, 17, 9), (4, 7, 12, 12), (29, 33, 19, 11), (35, 32, 13, 12), (56, 58, 21, 10), (79, 83, 15, 12), (86, 84, 20, 10), (125, 121, 15, 9), (127, 129, 20, 10), (144, 148, 21, 10)): palmboom(b, x, 32, tx, ty, (tx - x) * .5, 3, m_, [ho + 2, ho + 3, ho + 3, ho + 3], [gr + 1, gr + 2, gr + 3, gr + 3], 0, .46, veren=VEER6)
    for x, y, tx, ty, m_, bo_, dik_, w_ in ((23, 34, 29, 17, 11, 1.5, 3.2, 0), (13, 35, 6, 7, 16, -3, 4.2, 0), (43, 34, 42, 20, 9, -.4, 2.8, 0), (62, 34, 71, 8, 15, 3.4, 4, 0), (69, 34.6, 63, 18, 11, -1.5, 3.2, 0), (93, 33.4, 92, 13, 13, -1, 3.4, 0), (139, 32.6, 146, 15, 11, 2, 3, 1), (133, 33, 130, 6, 15, -2.4, 4, 1)):
        b[(ell(x + 4, y, 7, 1.2) < 1) & np.isin(b, (za, za + 1))] = za + 2; palmboom(b, x, int(y), tx, ty, bo_, dik_, m_, HO, GR, wind * w_, .38, (ho + 1, ho + 3))
    # het eilandje met een palm
    e_ = (ell(212, 37, 17, 2.6) < 1); b[(ell(212, 37.6, 20, 3.6) < 1) & wt] = sc + 1; b[e_] = za + 1; b[e_ & ~np.roll(e_, -1, 0)] = za + 3; b[e_ & ~np.roll(e_, 1, 0)] = za; palmboom(b, 214, 37, 218, 17, -1.5, 3, 11, HO, GR, 0, .46, veren=VEER6); bladstruik(b, 203, 37, 5.5, 'klein', GR, k_, za + 2, e_)
    vr = (b == za + 1)
    for x, y, a, vm in ((41, 70, 8, 'breed'), (147, 97, 8, 'schuin'), (77, 101, 8.5, 'hoog'), (229, 87, 8, 'plat'), (131, 57, 6, 'klein')): bladstruik(b, x, y, a, vm, GR if vm != 'klein' else [gr + 1, gr + 1, gr + 2, gr + 2], k_, za + 2, land)
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (za, za + 1, za + 2), (ora, ora + 1, ora + 2, ora + 3), za + 3 if p_ is ME else za + 2, sd, 9, .04, ((ho, ho + 1, ho + 2), 3.4), (126, 141, 158, 180, 197, 214) if p_ is FOE else (14, 36, 92, 113)); richels(b, al & ~m, (ora + 1, ora + 2), sd)
        ribbels(b, ((186, 63, 'lang'), (140, 68, 'boog'), (171, 74, 'flauw')) if p_ is FOE else ((26, 109, 'dal'), (72, 106, 'zwaai')), za, za + 2, m)
    ribbels(b, ((31, 95, 'lang'), (6, 69, 'kort'), (166, 92, 'dal'), (106, 105, 'streek')), za, za + 2, vr & (b == za + 1))
    gl = s.k([(204, 246, 222), (124, 214, 194), (70, 182, 174)], [(255, 196, 142), (240, 134, 108), (206, 88, 98)], [(130, 190, 194), (66, 132, 146), (30, 86, 108)]); s.kring(gl, 3, 30)
    golven(s, wt & (b == L), gl, ((170, 32, 5), (190, 31, 4), (236, 32, 6), (184, 40, 6), (196, 45, 5), (242, 41, 5), (160, 37, 4), (16, 86, 6), (6, 89, 4), (26, 83, 4), (176, 104, 8), (222, 100, 7), (164, 108, 6), (226, 109, 8), (246, 94, 5), (250, 45, 4)))
    zon = hemel2(s, 28, None, (186, 25, 9), (160, 8, 5)); lichtbaan(s.anders[1], 186, 29, 45, np.isin(b, (L, gl, gl + 1, gl + 2)), zon, 4)
    s.klr = dict(k_=k_, ora=ora, ho=ho, gr=gr, za=za, sc=sc, dk=dk, gl=gl, zon=zon); return s


def kustpad():
    s = _kustpad(); beelden(s, (112, 0, 48, 32), [_kustpad(1.), _kustpad(2.)], 18, [0, 1, 2, 2, 1, 0], 60); s.paletten = PALET.get('kustpad'); return s


# ================================================================ 4. Islas Curiosas: paalhuizen met rieten daken op donkere lavagrond, bruine rotsen in een petrolgroene zee onder een mintgroene lucht
def paalhuis(B, sx, sy, w, a, dak, c_, gid, trap=0.):
    """huis op palen: een vloer op ronde palen met donkere ruimte eronder, een balustrade, plankenwanden met deur en ramen, een dik rieten dak in drie lagen en een trap naar beneden. dak = eerste van vier tinten"""
    ho, ra, de, k_ = c_; c, q = B.plek(sx, sy); h0 = w * .44; hw = w * .80; d = w * .58; dh = w * .58; vz = d + w * .34; bw = w * 1.16; grof = w < 16; y1 = h0 + hw; ov = w * .12; tb = w * .26; G = B.tex
    # palen en vloer
    pl = [(x_, z_) for x_ in (-bw * .92, -bw * .34, bw * .34, bw * .92) for z_ in (-vz * .92, d * .8)]
    for j, (px_, pz_) in enumerate(pl): B.erbij(c, q, a, lambda p, px_=px_, pz_=pz_: np.maximum(np.hypot(p[0] - px_, p[2] - pz_) - max(w * .075, 1.1), np.abs(p[1] - h0 / 2) - h0 / 2 - .5), w * 1.8, Mat(ho + 1, 3, [.60, .30]), 100 + gid + (pz_ > 0) * 5, hoog=h0 / 2)
    mz = (d - vz) / 2; hz = (d + vz) / 2
    def vt(p, n, li, v): return li, np.where(n[1] > .6, np.where((np.abs((p[0] / (w * .20)) % 1) < .22) & (not grof), ho + 2, ho + 1), np.where(p[1] > h0 - .9, ho, v))
    B.erbij(c, q, a, lambda p: doos3(p, (0, h0, mz), (bw, w * .055 + .5, hz), .3), w * 2, Mat(ho + 1, 3, [.60, .34], tex=G(c, q, a, vt)), 200 + gid, hoog=h0)
    # wanden van liggende planken, met deur en ramen
    def mt(p, n, li, v):
        x, y, z = p; y = y - h0; voor = n[2] < -.7; zijk = np.abs(n[0]) > .7; u = np.where(voor, x, z); r_ = y / max(w * .13, 2.2); li = li + .10 - .20 * ((r_ - np.floor(r_)) < (.30 if not grof else .0))
        g_ = max(w * .13, 1.6)
        for U in (-.58, .58):
            U = U * w; e = np.maximum(np.abs(u - U) - g_, np.abs(y - hw * .50) - g_); v = np.where(voor & (e < 1.2), ho, v); v = np.where(voor & (e < 0), np.where(u - U + y - hw * .5 > g_ * .7, ra + 1, ra), v)
        e = np.maximum(np.abs(u) - g_, np.abs(y - hw * .50) - g_); v = np.where(zijk & (e < 1.2), ho + 1, v); v = np.where(zijk & (e < 0), ra, v)
        e = np.maximum(np.abs(u) - w * .17, y - hw * .74); v = np.where(voor & (e < 1.3), ho, v); v = np.where(voor & (e < 0), np.where(u < w * .07, de, de + 1), v); return li, v
    B.erbij(c, q, a, lambda p: gevelmuur((p[0], p[1] - h0, p[2]), w * .92, hw - 2.2, d, dh * .8) * .95, w * 2, Mat(ho, 4, [.80, .46, .26], tex=G(c, q, a, mt)), 300 + gid, hoog=h0 + hw / 2)
    # rieten dak: drie overlappende lagen met een rafelige onderkant
    hel = np.hypot(dh, d + ov)
    def laag(p): return np.clip((y1 + dh + 1.4 * (1 - (p[0] / w) ** 2) * -1 - p[1]) / dh, 0, 1.4)
    def dakvorm(p):
        x, y, z = p; s_ = laag(p); u = x / (w * .13); rf = .035 * np.sin(u * 2.1) + .025 * np.sin(u * 4.7 + 1); f_ = (s_ * 3 + rf * 3) % 1; return zadel((x, y, z), w * .98, y1, d, dh, ov, max(w * .20, 3.), 1.4) * .85 - w * .035 * f_
    def rt(p, n, li, v):
        x, y, z = p; s_ = laag(p); u = x / (w * .13) if not grof else x / 2.4; rf = .035 * np.sin(u * 2.1) + .025 * np.sin(u * 4.7 + 1); f_ = (s_ * 3 + rf * 3); i = np.floor(f_); f_ = f_ - i; vlk = np.abs(n[0]) < .75
        t = np.where(f_ < .34, 0, 1); px = 1.2 if not grof else 1.6; hoogte_ = hel / 3; onder = (1 - f_) * hoogte_; tand = (np.floor(x / (w * .15)).astype(int) + i.astype(int)) % 2 == 0; t = np.where(onder < px * (1.0 + tand * (not grof)), 2, t); t = np.where((f_ > .34) & (f_ < .62) & (np.abs((x / (w * .30) + .5 * (i % 2)) % 1 - .5) < .5 * px / (w * .30)), 2, t); t = np.where(s_ < .10, 0, t); t = np.where((n[2] > .2) | (li < .26), t + 1, t)
        v = np.where(vlk, dak + np.minimum(t, 3), dak + 2); return li, v
    B.erbij(c, q, a, dakvorm, w * 2, Mat(dak, 4, [.66, .44, .26], tex=G(c, q, a, rt)), 400 + gid, hoog=y1 + dh / 2)
    # balustrade: een bovenregel en stijlen, open bij de trap
    hr = h0 + w * .25; dun = max(w * .035, .7)
    def rail(p):
        x, y, z = p; o = np.maximum(tb - np.abs(x), 0); reg = np.maximum(np.maximum(np.abs(y - hr) - dun, np.abs(z + vz * .95) - dun), np.maximum(np.abs(x) - bw * .97, tb - np.abs(x)))
        st_ = max(w * .20, 4.2); s0 = (np.abs(x) - tb) ; dx = np.abs((s0 + st_ / 2) % st_ - st_ / 2); st = np.maximum(np.maximum(dx - dun, np.abs(z + vz * .95) - dun), np.maximum(np.abs(y - (h0 + hr) / 2) - (hr - h0) / 2 - .6, np.maximum(np.abs(x) - bw * .97, tb - .6 - np.abs(x))))
        zij = np.min([np.maximum(np.maximum(np.abs(y - hr) - dun, np.abs(np.abs(x) - bw * .95) - dun), np.abs(z + (vz + d) / 2) - (vz - d) / 2)], 0); return np.minimum(np.minimum(reg, st), zij) * .8
    B.erbij(c, q, a, rail, w * 1.8, Mat(ho, 3, [.55, .3]), 500 + gid, rand=not grof, hoog=hr)
    # trap: losse treden tussen twee wangen
    n_ = 4 if not grof else 3; lp = w * .50
    def tr(p): x, y, z = p; s_ = (-vz - z) / lp; i = np.clip(np.floor(s_ * n_), 0, n_ - 1); th = h0 * (1 - (i + .6) / n_); return np.maximum(np.maximum(np.abs(x) - tb, np.abs(y - th / 2) - th / 2), np.maximum(-lp - vz - z, z + vz)) * .55
    B.erbij(c, q, a, tr, w * 1.9, Mat(ho, 4, tex=G(c, q, a, lambda p, n, li, v: (li, np.where(np.abs(n[0]) > .75, ho + 3, np.where((p[1] / h0 * n_ + .4) % 1 > .52, ho, ho + 2))))), 600 + gid, hoog=h0 / 2)


def lavarichels(b, plekken, k0, k1, plek):
    """gestold lava: een paar in elkaar liggende bogen, als een plooi die is blijven staan"""
    for x, y, r_, n, sp in plekken:
        for j in range(n):
            R_ = r_ * (1 - .26 * j)
            for X in range(-int(R_), int(R_) + 1):
                Y = int(round(y - j * 3.2 + (1 - (X / R_) ** 2) * R_ * .26)); q = x + X + j * 2 * sp
                if 0 <= q < W and Y + 1 < H and plek[Y, q]: b[Y, q] = k1; b[Y + 1, q] = k0 if abs(X) < R_ * .7 else b[Y + 1, q]


def _galapagos(wind=0., fase=0.):
    s = start('galapagos', [(0, (124, 196, 178), (74, 46, 98), (10, 10, 34)), (14, (206, 236, 196), (206, 108, 116), (32, 30, 78)), (24, (244, 248, 214), (252, 204, 128), (74, 66, 128)),
                            (25, (38, 118, 124), (120, 72, 112), (18, 28, 70)), (46, (62, 160, 152), (206, 130, 122), (40, 62, 116)), (111, (74, 172, 160), (216, 140, 124), (44, 70, 124))], [(122, 100, 116), (108, 62, 88), (28, 26, 60)])
    b = s.img; O = Oog(6.2, 24.5, 250.); B = Bouw(O); D = B.D
    k_ = s.k([(48, 32, 50)], [(48, 22, 48)], [(12, 10, 32)])
    la = kls(s, [(176, 154, 160), (148, 126, 138), (116, 94, 112), (78, 60, 82)], [(222, 146, 126), (182, 110, 114), (138, 76, 98), (88, 46, 76)], [(98, 94, 146), (74, 70, 122), (52, 48, 96), (32, 28, 66)])
    za = kls(s, [(244, 226, 196), (214, 188, 164), (182, 152, 138)], [(255, 214, 158), (244, 172, 128), (206, 126, 112)], [(156, 152, 194), (112, 108, 162), (84, 80, 134)])
    ho = kls(s, [(228, 172, 110), (184, 122, 76), (130, 80, 62), (84, 48, 54)], [(255, 180, 108), (214, 118, 80), (146, 72, 74), (88, 40, 60)], [(116, 106, 156), (84, 74, 128), (56, 48, 100), (32, 26, 68)])
    st = kls(s, [(250, 224, 130), (222, 180, 86), (184, 122, 76), (130, 80, 62)], [(255, 214, 118), (244, 158, 78), (214, 118, 80), (146, 72, 74)], [(142, 134, 172), (104, 94, 146), (84, 74, 128), (56, 48, 100)])
    gr = kls(s, [(172, 218, 104), (92, 172, 84), (40, 120, 84), (24, 74, 72)], [(236, 186, 88), (168, 132, 78), (104, 88, 80), (58, 48, 70)], [(84, 138, 146), (52, 98, 124), (32, 66, 100), (18, 38, 74)])
    ke = kls(s, [(226, 162, 138), (184, 118, 106), (130, 80, 62), (84, 48, 54)], [(255, 160, 116), (214, 104, 92), (146, 72, 74), (88, 40, 60)], [(116, 100, 150), (84, 68, 122), (56, 48, 100), (32, 26, 68)])
    ra = s.k([(54, 88, 120), (168, 220, 226)], [(255, 218, 120), (255, 244, 190)], [(255, 208, 112), (255, 240, 176)]); de = s.k([(76, 178, 154), (44, 126, 122)], [(150, 138, 124), (100, 90, 104)], [(62, 104, 138), (40, 70, 110)])
    sc = s.k([(250, 255, 240), (160, 226, 204), (110, 200, 184), (194, 240, 222)], [(255, 238, 200), (250, 190, 150), (234, 158, 136), (255, 214, 176)], [(188, 204, 240), (88, 118, 176), (60, 88, 148), (120, 152, 204)]); s.kring(sc, 4, 26)
    G_ = [gr, gr + 1, gr + 2, gr + 3]
    kst = np.interp(np.arange(W), *zip(*boog([(-1, 44), (18, 45), (40, 42.5), (66, 41), (92, 42.5), (112, 40), (138, 38.5), (164, 41.5), (186, 40), (210, 42), (232, 45), (257, 44)], 8))); land = yy > kst[None]
    b[land] = la + 1; d = kustlijn(O, land); lob = d + .12 * np.sin(xx * .31 + 2 * np.sin(xx * .09)); wt = ~land & (yy > 24)
    for lo, hi, k in ((0, .5, 0), (.5, 1.3, 1), (1.3, 2.3, 2)): b[wt & (lob >= lo) & (lob < hi) & (yy > 32)] = sc + k
    rnd = land & (lob > -.62); b[rnd] = za + 1; b[land & (lob > -.24)] = za
    C_ = (ho, ra, de, k_)
    paalhuis(B, 46, 72, 23, .42, gr, C_, 1); paalhuis(B, 126, 50, 16, .24, st, C_, 2); paalhuis(B, 226, 53, 17, -.42, st, C_, 3)
    ST = Mat(ke, 4, [.76, .54, .34]); KEI = ((92, 35, 6, 8, .3, 3), (172, 34.5, 7, 9, .5, 8), (184, 33.5, 3.5, 4.5, .2, 5), (12, 35, 6, 8, .7, 9), (143, 100, 8, 9, .5, 7), (246, 101, 7, 8, .3, 15)); keien(B, KEI, ST)
    ton(B, 87, 66, 5, 12.5, (ho, k_), 830); ton(B, 98.5, 65.5, 5, 12.5, (ho, k_), 831)
    r_ = reken(O, D, 200.); gd = r_['idn'] == -2
    pd = vlak(boog([(120, 52), (112, 60), (106, 68), (90, 78), (62, 82), (30, 88), (-10, 92)], 8) + boog([(-10, 104), (30, 101), (64, 95), (96, 92), (116, 96), (126, 104), (130, 116)], 8) + boog([(168, 116), (152, 100), (136, 88), (125, 78), (124, 68), (132, 58), (140, 52)], 8)) & land; b[pd & (b == la + 1)] = za + 1; q = pd & ~(np.roll(pd, 1, 0) & (np.roll(pd, -1, 0) | (yy == 111)) & np.roll(pd, 1, 1) & np.roll(pd, -1, 1)); b[q & (b == za + 1)] = za + 2
    m = gd & (r_['sch'] < .5) & land; b[m & np.isin(b, (za, za + 1))] = za + 2; b[m & (b == la + 1)] = la + 2; zet(b, r_, D, k_)
    dk = s.k([(30, 98, 108)], [(98, 56, 100)], [(14, 22, 58)]); wk = (L, sc, sc + 1, sc + 2, dk)
    for x, y, a, *_ in KEI:
        if not land[min(int(y), 111), x]: spiegel(b, ell(x, y - 2, a, 3) < 1, 3, dk, wk); schuim(b, ((x, y, a),), (sc, sc + 1), wk)
    grond = np.isin(b, (la + 1, za + 1, za + 2, la + 2))
    for x, y, a in ((160, 47, 6), (170, 48, 7), (6, 78, 7), (84, 100, 7), (222, 94, 7.5), (232, 95.5, 5), (196, 104, 6)): struik3(b, x, y, a, G_, k_, la + 2, grond)
    palmboom(b, 189, 49, 194, 13, -2.5, 4, 16, [ho, ho + 1, ho + 2, ho + 3], G_, wind, .38, (ho + 1, ho + 3))
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (za, la + 1, za + 1), (la, la + 2, la + 3, la + 3), la + 3 if p_ is ME else la + 2, sd, 9, .045, None, (124, 139, 160, 178, 199, 215) if p_ is FOE else (14, 36, 92, 113))
        lavarichels(b, ((146, 64, 11, 3, 1), (200, 70, 12, 3, -1), (171, 73, 8, 2, 1)) if p_ is FOE else ((36, 109, 11, 3, 1), (86, 108, 11, 2, -1)), la, la + 2, m & (b == la + 1))
    lavarichels(b, ((20, 66, 9, 2, 1), (176, 100, 11, 3, 1), (212, 106, 11, 3, -1), (180, 109, 8, 2, 1), (74, 74, 9, 2, 1)), la, la + 2, b == la + 1)
    for x, y, w_ in ((18, 97, 2), (72, 88, 2), (150, 107, 2), (120, 86, 1)): kei3(b, x, y, w_, ke, la + 2)
    nopunt(b, k_)
    gl = s.k([(200, 242, 220), (112, 194, 182), (54, 144, 144)], [(255, 206, 154), (226, 146, 126), (168, 100, 116)], [(132, 152, 208), (66, 92, 156), (32, 48, 100)]); s.kring(gl, 3, 30)
    golven(s, wt & (b == L), gl, ((40, 30, 5), (60, 34, 6), (74, 29, 5), (106, 31, 5), (118, 35, 5), (150, 30, 6), (164, 36, 5), (210, 35, 6), (236, 30, 6), (248, 38, 5), (30, 38, 5), (142, 35, 5), (170, 28, 4), (220, 28, 4), (4, 28, 4)))
    zon = hemel2(s, 25, None, (152, 23, 7), (218, 9, 6)); lichtbaan(s.anders[1], 152, 26, 37, np.isin(b, (L, gl, gl + 1, gl + 2)), zon, 4)
    s.klr = dict(k_=k_, la=la, za=za, ho=ho, st=st, gr=gr, ke=ke, ra=ra, de=de, sc=sc, dk=dk, gl=gl, zon=zon); return s


def galapagos():
    s = _galapagos(); beelden(s, (176, 0, 40, 32), [_galapagos(1.), _galapagos(2.)], 20, [0, 1, 2, 2, 1, 0], 50); s.paletten = PALET.get('galapagos'); return s


PALET = {}
PALET['vissersdorp'] = [[1, 2, 6, 7, 8, 9, 10, 11, 12, 14, 18, 19, 20, 25], [1, 2, 3, 4, 5, 7, 11, 12, 18, 19, 22, 23, 28, 38], [1, 7, 8, 9, 14, 15, 17, 30, 31, 32, 34, 35, 36, 37], [1, 2, 4, 9, 14, 15, 22, 23, 25, 26, 30, 31, 32, 34]]
PALET['kustpad'] = [[1, 6, 7, 8, 9, 15, 18, 19, 20, 23, 24, 25, 26, 27], [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16], [1, 2, 3, 4, 5, 9, 11, 18, 19, 20, 22, 23, 24, 25], [1, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19]]
PALET['galapagos'] = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 21, 22], [1, 3, 4, 6, 7, 9, 17, 18, 19, 20, 29, 30, 31, 36], [1, 9, 11, 12, 22, 29, 30, 31, 33, 34, 35, 36, 37, 38], [1, 9, 10, 11, 12, 13, 14, 17, 18, 19, 25, 26, 27, 34]]
PALET['haven'] = [[1, 2, 4, 14, 15, 16, 19, 22, 23, 24, 40, 41, 43, 44], [1, 2, 3, 4, 5, 12, 13, 15, 16, 26, 27, 29, 30, 32], [1, 2, 4, 6, 7, 8, 13, 26, 32, 35, 36, 40, 41, 42], [1, 2, 13, 18, 19, 21, 29, 30, 31, 35, 36, 37, 39, 40]]
SCENES = [kustpad, haven, vissersdorp, galapagos]


NAMEN = dict(kustpad='Tango Coast', haven='Puerto Siesta', vissersdorp='Último Puerto', galapagos='Islas Curiosas')
VECHTERS = dict(kustpad=(('gyarados', 'umbreon'), ('togepi', 'snorlax')), haven=(('wailord', 'umbreon'), ('togepi', 'lapras')), vissersdorp=(('gyarados', 'eevee'), ('abra', 'lapras')), galapagos=(('wailord', 'umbreon'), ('togepi', 'snorlax')))      # groot tegen klein, klein tegen groot


def vel():
    """3x: dag, avond, nacht; daaronder dag in het gevechtsscherm met een grote en met een kleine tegenstander, en nacht in het gevechtsscherm"""
    from PIL import Image, ImageDraw, ImageFont
    from finale_poison import gevecht
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); v = Image.new('RGB', (3 * 728 + 8, len(SCENES) * 716 + 6), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, f in enumerate(SCENES):
        n = f.__name__; b = [Image.open(f'{HIER}/beeld/{n}_{t}.png').convert('RGB') for t in ('dag', 'avond', 'nacht')]; (a, p), (c, q) = VECHTERS[n]; d.text((8, i * 716 + 5), f'{NAMEN[n]} ({n}): dag, avond, nacht; daaronder het gevechtsscherm', (240, 240, 240), ft)
        for k, im in enumerate(b + [gevecht(b[0], a, p), gevecht(b[0], c, q), gevecht(b[2], a, p)]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, i * 716 + 30 + k // 3 * 342))
    v.save(f'{HIER}/vel_g3_kust.png')


if __name__ == '__main__':
    import bouw
    sys.argv = ['bouw.py', 'g3_kust', *sys.argv[1:]]; bouw.main(); vel()
