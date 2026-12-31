"""Ronde 6, reeks 3, groep bleb: twee voorstellen voor gevechten met Bleb Florp (docs/concept/sprites/dada_team/SPEC.md).
bleb_1 = alles is ingepakt: een landschap waarin alles in ringenpapier zit, behalve een doodgewone steen. bleb_2 = we vechten op het plafond van een kamer.
Alle voorwerpen zijn driedimensionaal gebouwd en per pixel doorgerekend (camera, licht van linksboven, slagschaduw) en daarna teruggebracht tot vaste tinten.
Hun ringenpatroon beweegt met kleurkringen: `Pap` geeft elke pixel een tint (volume) en een fase (plek in de ring).
Gebruik: python3 bouw.py g3_bleb [scene]; python3 g3_bleb.py = vel met gevechtsscherm en filmstrips."""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import Scene, schijf, heel, L, W, H, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, WEG
from gym import Ding, doos3, ei3, bol3, staaf3, draai3, veel, smin, afstand, schoon


# ================================================================ gereedschap
def norm(v): v = np.array(v, float); return v / np.linalg.norm(v)
KX = (np.arange(W) + 8) % W - 8


class Oog:
    def __init__(o, eh, yh, f, cx=120.): o.eh, o.yh, o.f, o.cx = eh, yh, f, cx
    def x(o, sx, z): return (sx - o.cx) * z / o.f
    def y(o, sy, z): return o.eh - (sy - o.yh) * z / o.f
    def z(o, sy): return o.f * o.eh / (sy - o.yh)
    def scherm(o, x, y, z): return o.cx + o.f * x / z, o.yh + o.f * (o.eh - y) / z


class Pap:
    """materiaal: k = eerste kleur, grens = lichtwaarden tussen de tinten (lichtst eerst). tex(p, n, licht) -> (licht, soort): kleur = k + soort * (len(grens) + 1) + tint,
    een derde uitvoer (vaste kleurnummers, -1 = geen) gaat daar overheen;
    of met ring=F: kleur = k + tint * F + soort (soort = fase in de kleurkring)"""
    def __init__(m, k, grens, tex=None, ring=0): m.k, m.grens, m.tex, m.ring = k, grens, tex, ring


def reken(oog, dingen, sol, grond=True, verst=200., vak=None):
    """straal door elke pixel van vak (x, y, b, h). De grond y = 0 is nummer -2, lucht -1"""
    x0, y0, bb, hh = vak or (0, 0, W, H); Y, X = np.mgrid[y0:y0 + hh, x0:x0 + bb]; Y, X = Y.ravel(), X.ravel()
    sx, sy = KX[X] + .5, Y + .5; ri = np.stack([(sx - oog.cx) / oog.f, -(sy - oog.yh) / oog.f, np.ones(len(sx))]); ri /= np.sqrt((ri ** 2).sum(0)); o = np.array([0, oog.eh, 0.])[:, None]
    tg = np.where(ri[1] < -1e-6, -oog.eh / np.minimum(ri[1], -1e-6), 1e9) if grond else np.full(len(sx), 1e9)
    grens = np.minimum(tg, verst); t = np.full(len(sx), 3.); act = np.ones(len(sx), bool); raak = np.zeros(len(sx), bool)
    for _ in range(300):
        i = np.nonzero(act)[0]
        if not len(i): break
        d = afstand(dingen, o + ri[:, i] * t[i]); hit = d < .006; raak[i[hit]] = True; t[i] += np.where(hit, 0, d * .8); act[i[hit | (t[i] > grens[i])]] = False
    gr = ~raak & (tg < verst); t = np.where(gr, tg, t); p = o + ri * t; _, idn = afstand(dingen, p, True); idn = np.where(raak, idn, np.where(gr, -2, -1)); n = np.zeros_like(p); n[1, gr] = 1
    for i, q in enumerate(dingen):
        m = idn == i
        if m.any():
            for a in range(3): u = np.zeros((3, 1)); u[a] = .02; n[a, m] = q.f(p[:, m] + u) - q.f(p[:, m] - u)
    n /= np.maximum(np.sqrt((n ** 2).sum(0)), 1e-6); dif = np.clip((n * sol[:, None]).sum(0), 0, 1); sch = np.ones(len(sx)); q0 = p + n * .06; s_ = np.full(len(sx), .05); act = (dif > 0) & (idn != -1); wd = [d for d in dingen if d.werp]
    for _ in range(80):
        i = np.nonzero(act)[0]
        if not len(i) or not wd: break
        d = afstand(wd, q0[:, i] + sol[:, None] * s_[i]); sch[i] = np.minimum(sch[i], np.clip(16 * d / s_[i] + .05, 0, 1)); s_[i] += np.clip(d, .05, 1.5); act[i[(d < .004) | (s_[i] > 30)]] = False
    ao = np.ones(len(sx))
    for a, w in ((.2, .34), (.6, .30), (1.3, .2)): ao -= w * np.clip(1 - np.minimum(afstand(dingen, p + n * a), (p + n * a)[1] + 9 * gr + (0 if grond else 999)) / a, 0, 1)
    terug = np.clip((n * np.array([.75, -.25, -.35])[:, None]).sum(0), 0, 1); li = (.26 + .16 * np.clip(n[1], 0, 1) + .10 * terug) * (.35 + .65 * np.clip(ao, 0, 1)) + .60 * dif * np.clip(sch * 1.2 - .1, 0, 1)
    def vol(a, leeg):
        u = np.full(a.shape[:-1] + (H, W), leeg, float); u[..., Y, X] = a; return u
    return dict(idn=vol(idn, -1).astype(int), p=vol(p, 0), n=vol(n, 0), t=vol(t, 1e9), li=vol(li, 0), sch=vol(sch, 1), ao=vol(ao, 1), vak=(x0, y0, bb, hh))


def zet(b, r, dingen, k_, n=4):
    """doorgerekende dingen naar vaste tinten, met een omtrek van 1 pixel (k_). De tint wordt eerst opgeschoond, dan komt het patroon erover. Geeft het masker"""
    idn = r['idn']; uit = np.full((H, W), -1)
    for i, d in enumerate(dingen):
        m = idn == i
        if not m.any(): continue
        v, so, mt, vast = r['li'][m].copy(), 0, d.mat, None
        if mt.tex: v, so, *vast = mt.tex(r['p'][:, m], r['n'][:, m], v)
        tn = np.zeros(int(m.sum()), int)
        for g_ in mt.grens: tn += v < g_
        T = np.zeros((H, W), int); T[m] = tn; T = schoon(T, m, n)[m]; uit[m] = mt.k + (T * mt.ring + so if mt.ring else T + so * (len(mt.grens) + 1))
        if vast: q = uit[m]; uit[m] = np.where(vast[0] >= 0, vast[0], q)
    x0, y0, bb, hh = r['vak']; ok = np.zeros((H, W), bool); ok[y0:y0 + hh, x0:x0 + bb] = True
    m = uit >= 0; b[m] = uit[m]; gr = np.array([d.groep if d.groep is not None else 1000 + i for i, d in enumerate(dingen)] + [-1, -1]); rd = np.array([d.rand for d in dingen] + [False, False]); G, R_ = gr[idn], rd[idn]; diep = np.where(idn < 0, 1e9, r['t']); ra = np.zeros((H, W), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        rol = lambda a: np.roll(a, (dy, dx), (0, 1)); q = (rol(G) != G) & rol(R_) & (rol(diep) < diep - .02) & ok
        if dy == 1: q[0] = False
        if dy == -1: q[-1] = False
        q[:, 248 if dx == 1 else 247] = False; ra |= q
    b[ra] = k_; return m | ra


def start(naam, rij, schaduw):
    s = Scene(naam); s.zacht = True; s.schaduw = [schaduw] * 3; s.helling = [(y, c, c, c) for y, c in rij]; s.img[:] = L; s.deeltjes = WEG; s.banden = [(0, 0, 0)]; return s
def K(s, *c): return s.k(list(c), list(c), list(c))
def draai2(a, b, h): return a * np.cos(h) - b * np.sin(h), a * np.sin(h) + b * np.cos(h)
def ring3(u, v, w, a, e, br, dk):
    """lint dat een lus maakt: ellips in het vlak (u, v), breedte br in de diepte w"""
    k0 = np.hypot(u / a, v / e); k1 = np.hypot(u / a ** 2, v / e ** 2); d = np.abs(k0 * (k0 - 1) / np.maximum(k1, 1e-6)) - dk; return np.maximum(d, np.abs(w) - br)


# ================================================================ bleb_2: op het plafond
RH, Y0 = 6.47, 13                                                             # hoogte van de kamer (hun vloer); beeldlijn waar hun vloer de wand raakt
SOLK = norm([-.52, .42, -.74])
def kamer(k, wieg_=0., dobber=0., wind=0., kies=None):
    """alles wat in de kamer staat. Hun vloer is boven, dus v = RH - y is de hoogte in de kamer. wieg_ = uitslag van de lamp, dobber = pixels dat de theepot stijgt, wind = stand van de gordijnen"""
    O = Oog(3., 32., 150.); D = []; V = lambda sy, z: RH - O.y(sy, z)
    def ding(deel, f, c, r, mat, **kw):
        if kies is None or deel in kies: D.append(Ding(f, (c[0], RH - c[1], c[2]), r, mat, **kw))
    om = lambda f: (lambda p: f(np.stack([p[0], RH - p[1], p[2]])))
    hout, goud, rood = Pap(k['ho'], (.66, .50, .36)), Pap(k['ge'], (.66, .48, .34)), Pap(k['ro'], (.72, .50, .34))
    # ronde tafel op een poot met drie voeten
    Z = 18.; tx = O.x(126, Z); th = V(20.5, Z)
    ding('tafel', om(lambda p: draai3(p, (tx, 0, Z), [(2.2, th - .26), (2.3, th - .13), (2.2, th)])), (tx, th, Z), 2.6, hout, groep=1)
    ding('tafel', om(lambda p: draai3(p, (tx, 0, Z), [(.34, .3), (.24, .6), (.40, .95), (.20, 1.25), (.62, th - .2)])), (tx, th / 2, Z), 1.6, hout, groep=1)
    for h in (.5, 2.6, 4.7): ding('tafel', om(lambda p, h=h: staaf3(p, (tx, .5, Z), (tx + 1.25 * np.cos(h), .10, Z + 1.0 * np.sin(h)), .20, .13)), (tx + .6 * np.cos(h), .3, Z + .5 * np.sin(h)), 1.2, hout, groep=1)
    # stoel: vier poten, zitting, rug met spijlen
    def stoel(x, z, hk, nr):
        def lok(p): u, w = draai2(p[0] - x, p[2] - z, hk); return np.stack([u, p[1], w])
        q = lambda f: om(lambda p: f(lok(p))); c = (x, 1.6, z)
        for a in (-.52, .52):
            for e in (-.5, .5): ding('stoel', q(lambda p, a=a, e=e: staaf3(p, (a * 1.08, 0, e * 1.08), (a, 1.2, e), .08, .10)), c, 2.2, hout, groep=nr)
            ding('stoel', q(lambda p, a=a: staaf3(p, (a, 1.2, .5), (a * 1.05, 2.75, .72), .10, .09)), c, 2.2, hout, groep=nr)
        ding('stoel', q(lambda p: doos3(p, (0, 1.28, 0), (.66, .13, .62), .06)), c, 2.2, Pap(k['bl'], (.70, .52, .36)), groep=nr)
        for v_ in (1.95, 2.55): ding('stoel', q(lambda p, v_=v_: doos3(p, (0, v_, .5 + (v_ - 1.2) * .14), (.56, .17, .06), .04)), c, 2.2, hout, groep=nr)
    stoel(O.x(95, 21.), 21., -.62, 8)
    # kopje op een schotel
    cx, cz, mk = O.x(119, Z), Z - 1.2, 1.62; blauw = Pap(k['bl'], (.60, .44, .32)); t2 = th - .10
    ding('kop', om(lambda p: draai3(p, (cx, t2, cz), [(.40, .02), (1.02, .14), (1.02, .24), (.30, .20)])), (cx, t2 + .1, cz), 1.1, blauw, groep=2)
    ding('kop', om(lambda p: draai3(p, (cx, t2 + .16, cz), [(.20 * mk, 0.), (.36 * mk, .10 * mk), (.50 * mk, .45 * mk), (.53 * mk, .64 * mk)])), (cx, t2 + .6, cz), 1.2, Pap(k['bl'], (.60, .44, .32), lambda p, n, li: (li, 0, np.where(np.abs(RH - p[1] - t2 - .80) < .075, k['bl'] + 2, -1))), groep=2)
    ding('kop', om(lambda p: ring3(p[0] - cx + .98, p[1] - t2 - .72, p[2] - cz, .42, .36, .07, .08)), (cx - .9, t2 + .7, cz), .6, blauw, groep=2)
    # theepot die uit zichzelf schenkt: gekanteld om zijn midden
    px_, pv, pz = O.x(142, 15.), V(41.5 - dobber, 15.), 14.1; h = .50; c = (px_, pv, pz)
    def P(f):
        def g(p): u, v = draai2(p[0] - px_, p[1] - pv, -h); return f(np.stack([u, v, p[2] - pz]))
        return om(g)
    ding('pot', P(lambda q: ei3(q, (0, 0, 0), (.92, .76, .92))), c, 1., Pap(k['ro'], (.80, .52, .35), lambda p, n, li: (li, 0, np.where(li > .905, k['ge'], -1))), groep=3)
    ding('pot', P(lambda q: draai3(q, (0, 0, 0), [(.50, .56), (.56, .68), (.34, .86), (.10, .94)])), c, 1.1, goud, groep=3)
    ding('pot', P(lambda q: bol3(q, (0, 1.05, 0), .15)), c, 1.3, goud, groep=3)
    ding('pot', P(lambda q: draai3(q, (0, 0, 0), [(.40, -.86), (.54, -.82), (.46, -.66)])), c, 1.1, goud, groep=3)
    ding('pot', P(lambda q: np.minimum(staaf3(q, (-.70, -.22, 0), (-1.16, .10, 0), .25, .17), staaf3(q, (-1.16, .10, 0), (-1.46, .56, 0), .17, .12))), c, 1.9, rood, groep=3)
    ding('pot', P(lambda q: ring3(q[0] - .98, q[1] - .04, q[2], .46, .46, .10, .08)), c, 1.8, rood, groep=4)
    # leunstoel, blauw en roze
    ax, az, ah = O.x(65, 20.5), 20.5, -.32; bl = Pap(k['bl'], (.84, .56, .36))
    def A(f): return om(lambda p: f(np.stack([*draai2(p[0] - ax, p[2] - az, ah)])[[0, 0, 1]] * np.array([1., 0, 1.])[:, None] + np.stack([p[0] * 0, p[1], p[0] * 0])))
    c = (ax, 1.6, az)
    ding('fauteuil', A(lambda q: doos3(q, (0, .85, .05), (1.25, .45, 1.0), .16)), c, 2.8, bl, groep=9)
    ding('fauteuil', A(lambda q: doos3(q, (0, 1.42, -.12), (.86, .22, .88), .18)), c, 2.8, Pap(k['ho'], (.62, .44, .30)), groep=10)
    ding('fauteuil', A(lambda q: doos3(q, (0, 2.1, .92), (1.2, 1.15, .30), .28)), c, 2.8, bl, groep=9)
    for a in (-1, 1): ding('fauteuil', A(lambda q, a=a: staaf3(q, (a * 1.14, 1.72, -.95), (a * 1.14, 1.72, .75), .30)), c, 2.8, bl, groep=11)
    for a in (-1, 1): ding('fauteuil', A(lambda q, a=a: staaf3(q, (a * .95, 0, -.8), (a * .95, .45, -.7), .12, .17)), c, 2.8, hout, groep=12)
    # raam met gordijnen: de roede zit onder, de gordijnen vallen omhoog
    zw = 150 * 3 / 16. - .15; rx = O.x(223, zw); vb, vt = V(18.5, zw), V(38.5, zw); m_ = (vb + vt) / 2; hx = 2.75; wit = Pap(k['st'], (.62, .44, .33, .22))
    for a in (-1, 1): ding('raam', om(lambda p, a=a: doos3(p, (rx + a * hx, m_, zw), (.24, (vt - vb) / 2 + .2, .22), .06)), (rx, m_, zw), 4.2, wit, groep=30)
    ding('raam', om(lambda p: doos3(p, (rx, vt, zw), (hx + .2, .24, .22), .06)), (rx, m_, zw), 4.2, wit, groep=30)
    ding('raam', om(lambda p: doos3(p, (rx, vb, zw - .3), (hx + .6, .22, .55), .08)), (rx, m_, zw), 4.4, wit, groep=31)
    ding('raam', om(lambda p: staaf3(p, (rx - hx - 1.1, vt + .55, zw - .7), (rx + hx + 1.1, vt + .55, zw - .7), .12)), (rx, m_, zw), 5., goud, groep=32)
    for a in (-1, 1):
        ding('raam', om(lambda p, a=a: bol3(p, (rx + a * (hx + 1.2), vt + .55, zw - .7), .26)), (rx, m_, zw), 5.6, goud, groep=32)
        def doek(p, a=a):
            t = np.clip((vt + .5 - p[1]) / (vt - vb + .3), 0, 1); br = .74 + .30 * np.sin(t * np.pi * .9 + .2) * (1 - .5 * t) + .30 * t; cx_ = rx + a * (hx + .35); u = (p[0] - cx_) / br
            return np.maximum(np.maximum(np.abs(p[2] - (zw - .7) - .20 * np.sin(u * 7.5 + t * 1.2 + wind)) - .16, (np.abs(u) - 1) * br), np.maximum(p[1] - vt - .5, vb + .1 - p[1])) * .6
        ding('raam', om(doek), (rx + a * hx, m_, zw), 3.6, rood, groep=33 + (a > 0))
    # het peertje aan zijn snoer: dat staat voor ons rechtop
    if kies is None or 'lamp' in kies:
        lgoud = Pap(k['ge'], (.66, .48, .34), lambda p, n, li: (li, 0, np.where(li > .66, k['st'], -1))); lz = O.z(92.); lx = O.x(103, lz); tp = O.y(64, lz); top_ = lambda y: wieg_ * np.clip(y / tp, 0, 3) ** 1.7
        def lamp(f): return lambda p: f(np.stack([p[0] - lx - top_(p[1]) - .035 * np.sin(p[1] * 4.), p[1], p[2] - lz]))
        D.append(Ding(lambda p: draai3(np.stack([p[0] - lx, p[1], p[2] - lz]), (0, 0, 0), [(.46, 0.), (.44, .08), (.28, .15), (.10, .28)]), (lx, .1, lz), .6, lgoud, groep=5))
        D.append(Ding(lamp(lambda q: staaf3(q, (0, .1, 0), (0, tp, 0), .042)), (lx, tp / 2, lz), tp / 2 + .4, Pap(k['kn'], ()), groep=5, rand=False))
        D.append(Ding(lamp(lambda q: draai3(q, (0, tp, 0), [(.08, -.05), (.17, .02), (.19, .30), (.15, .34)])), (lx + wieg_, tp + .15, lz), .8, lgoud, groep=6))
        D.append(Ding(lamp(lambda q: smin(bol3(q, (.013, tp + .82, 0), .385), staaf3(q, (0, tp + .32, 0), (0, tp + .5, 0), .15, .2), .16)), (lx + wieg_, tp + .7, lz), 1., Pap(k['ge'], (.72, .50, .33), lambda p, n, li: (li, 0, np.where(li > .72, k['st'], -1))), groep=7))
    # een halve schoen: het enige dat de goede kant op valt
    if kies is None or 'schoen' in kies:
        sz = O.z(90.); sx = O.x(18, sz); g = .34; c = (sx, .6, sz)
        def S(f): return lambda p: f(np.stack([*draai2(p[0] - sx, p[2] - sz, g)])[[0, 0, 1]] * np.array([1., 0, 1.])[:, None] + np.stack([p[0] * 0, p[1], p[0] * 0]))
        snee = lambda q: q[0] - .52
        def zool(q, d=0.): return np.maximum(np.maximum(np.minimum(ei3(q, (-.36, .1, 0), (.66, .9, .42 + d)), np.maximum(np.abs(q[2]) - .34 - d, np.abs(q[0] - .3) - .6)), np.abs(q[1] - .10) - .10), snee(q))
        def leer(q): return smin(smin(ei3(q, (-.42, .30, 0), (.52, .34, .37)), staaf3(q, (-.2, .36, 0), (.45, .52, 0), .30, .34), .15), np.maximum(np.hypot(q[0] - .52, q[2]) - .40, np.abs(q[1] - .8) - .55), .16)
        hol = lambda q: np.maximum(leer(q) + .09, .24 - q[1])
        D.append(Ding(S(zool), c, 1.7, Pap(k['ge'], (.66, .48, .34)), groep=20))
        def leertex(p, n, li): u, _ = draai2(p[0] - sx, p[2] - sz, g); nu, _ = draai2(n[0], n[2], g); return np.where((nu > .8) & (u > .49), .60, li), 0
        D.append(Ding(S(lambda q: np.maximum(np.maximum(np.maximum(leer(q), .19 - q[1]), snee(q)), np.maximum(-hol(q), q[1] - 1.22))), c, 1.7, Pap(k['ro'], (.72, .50, .34), leertex), groep=21))
        for j in range(3): D.append(Ding(S(lambda q, j=j: staaf3(q, (-.02 + j * .12, .66 + j * .20, -.10), (.10 + j * .12, .58 + j * .20, -.40), .04)), c, 1.7, Pap(k['ro'] + 3, ()), groep=21, rand=False))
    return O, D


def rozet(b, p, c, go, sch):
    """stucrozet in drie treden: een geschulpte onderrand en twee ronde platen erop, elk met een lichte bovenrand en een zijkant die van links naar rechts donkerder wordt"""
    cx, cy, a, e = p; el = lambda r, dy, r2=None: np.hypot(dx_(cx) / (a * r), (yy - cy - dy) / (e * (r2 or r))) < 1
    b[np.hypot(dx_(cx + 6) / a, (yy - cy - 10) / e) < 1] = sch
    def trede(r, dy, dik, schulp=0):
        top = el(r, dy); zij = np.zeros((H, W), bool)
        for k in range(1, dik + 1): zij |= el(r, dy + k)
        zij &= ~top; X = np.clip(dx_(cx) / (a * r), -1, 1); ho = np.arcsin(X)
        if schulp:                                                              # ronde lobben langs de rand, elk met een lichte linkerkant en een donkere naad
            u = (ho / np.pi + .5) * schulp; j = u % 1; T = np.where(j < .34, 1, 2) + (X > .25) + ((j > .82) & (X > -.4)); d = yy - (cy + dy + e * r * np.sqrt(1 - X * X)); weg = zij & (d > dik - 1.2) & ((j < .16) | (j > .84)); zij &= ~weg; b[zij] = (c + np.clip(T, 1, 4))[zij]
        else: b[zij] = np.where(X < -.35, c + 2, c + 3)[zij]
        b[top] = c + 1; b[top & ~np.roll(top, 1, 0) & (X < .7)] = c; b[top & ~np.roll(top, -1, 0)] = c
        if schulp: v = zij & ~np.roll(zij | top, -1, 0); b[v] = np.where(X < -.6, c + 3, c + 4)[v]
        return X
    trede(1., 3, 6, 24); X = trede(.87, 1.5, 2); g = el(.835, 1.2, .80) & ~el(.775, 1.1, .665); b[g] = np.where(X < -.35, go, np.where(X < .45, go + 1, go + 2))[g]; trede(.66, 0, 1)


def uitzicht(b, x0, y0, x1, y1, lu, be, st):
    """wat je door het raam ziet, voor ons ondersteboven: besneeuwde toppen wijzen omlaag, de lucht is onder"""
    q = np.s_[y0:y1 + 1, x0:x1 + 1]; Y, X = yy[q], xx[q]; g = np.where(Y > y0 + 15, lu, lu) + 0
    for mx, l_, h_ in ((x0 + 20, 10., .85), (x0 + 11, 16., .62)):
        d = X - mx; m = Y - y0 < l_ - np.abs(d) / h_; g[m] = np.where(d < 0, be, be + 1)[m]; to = m & (Y - y0 > l_ * .52 + (np.abs(d) % 3 < 1.2)); g[to] = np.where(d < 0, st, st + 1)[to]
    b[q] = g


def verf_2():
    s = start('bleb_2', [(0, (150, 88, 66)), (9, (134, 72, 62)), (13, (112, 56, 60)), (14, (36, 106, 118)), (33, (56, 138, 142)), (47, (84, 166, 156)), (48, (196, 156, 186)), (111, (240, 210, 216))], (172, 132, 170))
    kl = dict(ho=K(s, (240, 170, 100), (198, 116, 72), (144, 76, 62), (92, 46, 58)), ge=K(s, (255, 250, 204), (252, 214, 96), (222, 150, 58), (160, 92, 56)), ro=K(s, (255, 166, 134), (236, 84, 76), (190, 46, 68), (118, 28, 60)),
              bl=K(s, (240, 248, 255), (156, 198, 250), (88, 130, 220), (54, 68, 150)), wd=K(s, (34, 88, 106)), kn=K(s, (38, 22, 44)))
    k_ = kl['kn']; st = K(s, (255, 253, 246), (244, 232, 232), (218, 198, 214), (178, 142, 180), (130, 102, 144)); sch = st + 3; kl.update(st=st)
    r8 = K(s, (250, 246, 236), (250, 246, 236), (44, 34, 58), (44, 34, 58)); s.kring(r8, 4, 26); pk = K(s, (242, 214, 224), (234, 202, 217), (225, 190, 210), (234, 202, 217)); s.kring(pk, 4, 38); s.kl = kl; kl.update(r8=r8, pk=pk); return s


def teken_2(s, wieg_=0., dobber=0, wind=0., stroom=0):
    """een stand van de kamer; de schaduwen op het plafond blijven die van de ruststand"""
    kl = s.kl; b = np.zeros((H, W), int); ho, ge, k_, st, r8, pk = [kl[q] for q in ('ho', 'ge', 'kn', 'st', 'r8', 'pk')]; sch = st + 3; O, D0 = kamer(kl); O, D = kamer(kl, wieg_, dobber, wind)
    # de kamer: achterwand recht voor ons, linkerwand die naar ons toe loopt; de hoek zit op kolom HK. m_ = hoeveel groter de linkerwand daar is
    HK = 42; X0 = np.tile(KX, (H, 1)) + .5; ZA = 150 * 3 / 16.; XL = (HK - 120) * ZA / 150; zl = np.where(X0 < HK, XL * 150 / (X0 - 120), ZA); m_ = ZA / zl; m_ = np.where(X0 > 240, 1 + (m_.max() - 1) * (X0 - 240) / 8, m_); yb, yt = 32 + 16 * m_, 32 - 19 * m_; Yp = yy + .5; li_ = (X0 < HK) | (X0 > 240)       # net buiten beeld (x 240-247) komt de rechterwand naar voren, zodat het beeld rond aansluit op de linkerwand
    up, pla = Yp < yt, Yp > yb; z = np.where(up, 150 * (RH - 3) / np.maximum(32 - yy - .5, 1), 0); X = (X0 - 120) * z / 150
    # hun vloer: planken die naar achteren lopen, met korte dwarsnaden; daarop het vloerkleed met de ringen
    pn = np.zeros((H, W), bool)
    for i in range(-5, 6):
        x_ = i * 4.6 + 1.1; a_, e_ = O.scherm(x_, RH, ZA), O.scherm(x_, RH, 15.6); pn |= lijn([(a_[0], a_[1]), (e_[0], e_[1])]); zn = 18. + (i * 5 + 25) % 9; q0, q1 = O.scherm(x_, RH, zn), O.scherm(x_ + 4.6, RH, zn); pn |= (yy == int(q0[1])) & (xx >= q0[0]) & (xx <= q1[0])
    b[pn & up] = ho + 3
    tx = O.x(126, 18.); rho = np.hypot((X - tx) / 8.6, (z - 21.) / 6.2); kd = up & (rho < 1); rn = np.roll(kd, 1, 0) & ~kd & up; b[rn] = k_; fa = (-np.floor(rho * 7.2).astype(int)) % 4; b[kd] = r8 + fa[kd]; b[kd & (rho > .97)] = k_
    # wanden: links in de schaduw; de lambrisering zit boven, de kroonlijst onder
    wand = ~up & ~pla; b[wand & li_] = kl['wd']; t = (Yp - yt) / m_; la = wand & (t < 10.5); U = np.where(li_, zl * 1.02 + 1.2, (X0 - 120) * ZA / 150); pu = (U / 1.9) % 1; dpu = np.where(li_, 10., 9.9)
    b[la] = ho + 2; b[la & (t < 1)] = k_; b[la & (t >= 1) & (t < 2.2)] = ho + 1; vak_ = la & (t > 3.3) & (t < 8.2) & (pu > .16) & (pu < .86); b[vak_] = ho + 1; b[vak_ & (np.roll(vak_, 1, 0) == 0)] = ho + 3; b[vak_ & ((pu < .26) & ~li_ | li_ & (pu > .76))] = ho + 3
    b[la & (t >= 9.3)] = ho + 1; b[la & (t >= 8.4) & (t < 9.3)] = ho + 3; b[la & li_ & (b == ho + 1)] = ho + 2; b[la & li_ & (t >= 1) & (t < 2.2)] = ho + 1
    v = (yb - Yp) / m_; kr = wand & (v < 7)
    for lo, hi, c in ((0, 1, 2), (1, 2, 0), (2, 3, 3), (3, 4, 2), (4, 5, 1), (5, 6, 0), (6, 7, 4)): q = kr & (v >= lo) & (v < hi); b[q] = st + c; b[q & li_] = st + min(4, c + 1)
    b[wand & (xx == HK) & (b == L)] = kl['wd']
    # een schilderijtje: de spijker zit onder, het touwtje staat strak naar beneden
    def op_wand(x, h_): m0 = ZA / (XL * 150 / (x - 120)); return x, 32 + h_ * m0
    ra = lambda x0, x1, h0, h1: vlak([op_wand(x0, h0), op_wand(x1, h0), op_wand(x1, h1), op_wand(x0, h1)])
    for q in (lijn([op_wand(10, 6), op_wand(19, 9.2)]), lijn([op_wand(28, 6), op_wand(19, 9.2)])): b[q & wand] = k_
    b[ra(7, 31, -5.5, 6)] = k_; b[ra(8, 30, -4.8, 5.2)] = ge + 2; q = ra(8, 30, -4.8, 5.2); b[q & (~np.roll(q, -1, 0))] = ge + 3; b[q & ~np.roll(q, 1, 0)] = ge + 1; b[q & ~np.roll(q, 1, 1)] = ge + 1; b[q & ~np.roll(q, -1, 1)] = ge + 3
    q = ra(11, 27, -2.8, 3.3); b[q] = st + 1; b[q & (yy < 31.5 + 1.6 * np.sin(xx * .33))] = st + 3; b[q & (np.hypot(xx - 22, yy - 34) < 1.9)] = ge + 1; b[q & ~np.roll(q, 1, 0)] = ge + 3; b[q & ~np.roll(q, 1, 1)] = ge + 3
    # raam: een kozijn vanaf de vloer
    q = (yy >= 16) & (yy < 24) & (xx >= 200) & (xx < 248); b[q] = L; q &= (yy == 16) | (xx < 201); b[q] = k_
    uitzicht(b, 209, 19, 237, 39, ge, st + 2, st)
    # zacht stucwerk: onregelmatige kringen van licht rond het peertje, over het hele plafond
    dy = (yy - 93) / .30
    def golf(dx): ho_ = np.arctan2(dy, dx); rh = np.hypot(dx, dy) * (1 + .055 * np.sin(ho_ * 3 + .8) + .035 * np.sin(ho_ * 5 + 2.) + .018 * np.sin(ho_ * 9)); return np.maximum(rh - 14, 0) ** .86 / 5.4 + .16 * np.sin(ho_ * 7 + rh * .05)
    r_ = np.clip((X0 - 240) / 8, 0, 1); wb = golf(X0 - 103.5) * (1 - r_) + golf(X0 - 359.5) * r_; ph = (-np.floor(wb).astype(int)) % 4; b[pla] = (pk + ph)[pla]
    # ornament: een krans van acanthusblad om de voet van de lamp
    ox, oy = xx - 103, (yy - 93) / .33; oa = np.arctan2(oy, ox); of = np.hypot(ox, oy); lob = (oa / (2 * np.pi) * 16 + .3) % 1; rand_ = 33 * (1 - .16 * (2 * np.abs(lob - .5)) ** 2.2); bl_ = of < rand_
    for q in (3, 2, 1): on = np.roll(bl_, q, 0) & ~bl_; b[on] = sch if q == 3 else st + 2
    b[bl_] = st + 1; rib = bl_ & (of > 19); b[rib & (lob > .60)] = st + 2; b[rib & ((lob < .09) | (lob > .93)) & (of < rand_ - 1)] = sch; b[bl_ & ~np.roll(bl_, 1, 0)] = st
    kr_ = (of < 20) & (of > 16); b[kr_] = st; b[np.roll(kr_, 1, 0) & ~kr_ & bl_ & (oy > 0)] = sch; b[np.roll(kr_, 1, 0) & ~kr_ & bl_ & (oy <= 0)] = st + 2
    rozet(b, FOE, st, ge + 1, sch); rozet(b, ME, st, ge + 1, sch)
    if s.schaduwvak is None: r = reken(O, D0, SOLK); s.schaduwvak = (r['idn'] == -2) & (r['sch'] < .5)
    b[s.schaduwvak & (yy >= 48) & ((b >= pk) & (b < pk + 4))] = sch
    # thee: een straal met glanzende klontjes die omhoog kruipen naar het kopje
    X0, Y1, Y2 = 122, 32, 40 - dobber
    for y in range(Y1, Y2):
        x = X0 + (y > Y1 + 4) + (y > Y1 + 6); f_ = (y + stroom) % 4; b[y, x - 2:x + 3] = k_; b[y, x - 1:x + 2] = ge + 2; b[y, x - 1] = ge + 1; b[y, x] = ge + (0 if f_ == 0 else 1 if f_ == 1 else 2)
    r = reken(O, D, SOLK, vak=s.vakje); zet(b, r, D, k_)
    q = b[40:48, 240:248]; q[q == kl['wd']] = L; q = b[80:88, 96:104]; q[q == ge] = st                  # twee tegels zonder plek voor die tint
    return b


def bleb_2():
    s = verf_2(); s.schaduwvak = None; s.vakje = None; kl = s.kl; k_, pk, st, ge, ro, r8, ho, bl = [kl[q] for q in ('kn', 'pk', 'st', 'ge', 'ro', 'r8', 'ho', 'bl')]; s.img = teken_2(s)
    s.film((120, 24, 40, 32), [s.img] + [teken_2(s, dobber=i // 4, stroom=i) for i in range(1, 8)], 9)
    s.film((88, 32, 32, 56), [s.img] + [teken_2(s, wieg_=w) for w in (.05, .10, -.05, -.10)], 14, [0, 1, 2, 1, 0, 3, 4, 3])
    s.film((200, 16, 40, 32), [s.img] + [teken_2(s, wind=i * np.pi / 3) for i in range(1, 6)], 13)
    R4 = lambda a: list(range(a, a + 4)); s.paletten = [[k_, *R4(pk), *R4(st), st + 4, *R4(ge)[1:], kl['wd']], [k_, *R4(pk), st + 3, *R4(ge), *R4(ro)], [k_, *R4(st), st + 4, *R4(ge), *R4(ro)], [k_, *R4(r8), *R4(ho), *R4(bl), kl['wd']]]
    return s


# ================================================================ bleb_1: alles is ingepakt
SOLB = norm([-.58, .62, -.52])
def strik(D, c, m, mat, groep, h=0., slip=1., wapper=0., lang=1.):
    """een strik van lint op punt c, m = maat: twee lussen, een knoop en twee slippen. h = draaiing om de staande as"""
    def lok(f): return lambda p: f(np.stack([*draai2(p[0] - c[0], p[2] - c[2], h)])[[0, 0, 1]] * np.array([1., 0, 1.])[:, None] / m + np.stack([p[0] * 0, (p[1] - c[1]) / m, p[0] * 0])) * m
    for a in (-1, 1):
        def lus(q, a=a): u, v = draai2(q[0] * a, q[1], -.50); return ring3(u - .56, v, q[2], .56, .30, .26 * np.clip(.45 + u, .4, 1), .07) * .8
        D.append(Ding(lok(lus), c, 1.5 * m, mat, groep=groep))
        if slip:
            def sl(q, a=a): t = np.clip(-q[1] / lang, 0, 1); x_ = a * (.16 + .62 * t) + .12 * np.sin(t * 5 + wapper + a) * t; return np.maximum(np.maximum(np.abs(q[0] - x_) - .15 - .05 * t, np.abs(q[2] + .16 + .10 * np.sin(t * 6 + wapper) * t) - .05), np.maximum(q[1], -lang - q[1] + .16 * np.abs(q[0] - x_) / .2)) * .7
            D.append(Ding(lok(sl), c, 1.6 * m * max(lang, 1), mat, groep=groep + 1))
    D.append(Ding(lok(lambda q: ei3(q, (0, 0, -.04), (.20, .22, .26))), c, .6 * m, mat, groep=groep + 2))


def tri(a): return 2 * np.abs((a / (2 * np.pi)) % 1 - .5)                    # zaagtand 0-1 met scherpe knik: een papiervouw
def bergvorm(O, sx, top, hw, zb, seed, schouder, plooi=.10, n=9, lint_=None, scherp=.92):
    """berg waar papier overheen is getrokken: een hoofdtop met een bult ernaast (schouder = (dx, hoogte, breedte) in delen van de berg), ribben die van de top aflopen en onderaan in vouwen
    liggen; waar het lint zit is het papier ingesnoerd. Geeft de afstandsfunctie, de hoogtefunctie en de maten"""
    q = zb / 150; cx, Hb, Rb = O.x(sx, zb), O.y(top, zb), hw * q; bx_, bh, bw = schouder
    def h(x, z):
        u, w = (x - cx) / Rb, (z - zb) / Rb; a = np.arctan2(u, -w); r = np.hypot(u, w); rib = tri(a * 2.5 + seed) * .16 + tri(a * 4 + seed * 2.3) * .07
        k = r * (1 + rib); y1 = 1 - k ** scherp + .035 * np.sin(k * 9 + seed); r2 = np.hypot(u - bx_, (w + .30)) / bw; k2 = r2 * (1 + .12 * tri(a * 6 + seed)); y2 = bh * (1 - k2 ** 1.25); y_ = -smin(-y1, -y2, .05)
        voet = np.clip(1 - y_, 0, 1) ** 2.2; y_ = y_ + plooi * voet * (tri(a * n + seed * 3) - .5)
        if lint_: y_ = y_ - .035 * np.exp(-((y_ - lint_) / .035) ** 2)
        return y_ * Hb
    return (lambda p: np.maximum(p[1] - h(p[0], p[2]), -p[1] - .5) * .42), h, (cx, Hb, Rb)


def pakjes(k, wapper=0., dobber=0., wolk=0., steen=0., sprong=0., kies=None):
    O = Oog(3., 42., 150.); D = []; lint, licht_ = Pap(k['rd'], (.47, .30)), Pap(k['rd'], (.34, .20)); kn = k['kn']; R8, B9, ro, ge, bl, gr, hz, ke = [k[q] for q in ('r8', 'b9', 'rd', 'ge', 'bl', 'gr', 'hz', 'ke')]
    ja = lambda n: kies is None or n in kies
    fase = lambda d, n: (-np.floor(d).astype(int)) % n
    roodvast = lambda li: ro + (li < .56) + (li < .36)
    # de berg: zwart-wit papier dat over een echte bergvorm is getrokken; de ringen volgen het papier, lint om zijn middel en een strik op de top
    zb = 104.; mt = zb / 44; pir, hoogte_, (bx, top_, half) = bergvorm(O, 131, 7.5, 44, zb, 1.1, (-.44, .60, .50), .15, 13, .72); c = (bx, top_ * .4, zb)
    def pirtex(p, n, li):
        u, w = (p[0] - bx) / half, (p[2] - zb) / half; y_ = p[1] / top_; d = np.sqrt(((p[0] - O.x(130, zb)) * .90) ** 2 + ((p[1] - top_ * .40) * 1.0) ** 2 + ((p[2] - zb + half * .5) * .5) ** 2)
        l_ = (np.abs(y_ - .72 - .05 * u) < .030) | (np.abs(p[0] - O.x(123, zb) + (1 - y_) * half * .12) < .95) & (y_ < .72); lk = n[0] * -.58 + n[1] * .45 - n[2] * .40
        return np.where(lk > .50, .9, .1), fase(d / .80 / mt, 4), np.where(l_, ro + (lk < .60) + (lk < .36), -1)
    if ja('berg'): D.append(Ding(pir, c, 45., Pap(R8, (.5,), pirtex, 4), groep=1)); strik(D, (bx, top_ * .985, zb - .3 * mt), 2.5 * mt, lint, 40, 0., 1., wapper, 1.1)
    # de bol: een planeet die is ingepakt en aan een touwtje zweeft
    zo = 26.; rb = 10.5 * zo / 150; ox, oy = O.x(222, zo), O.y(20 - dobber, zo); as_ = norm([-.44, .46, -.77])
    def boltex(p, n, li):
        h_ = np.arccos(np.clip((n * as_[:, None]).sum(0), -1, 1)); u = n[0] * .92 + n[1] * .39; v = n[1] * .92 - n[0] * .39; l_ = np.abs(v + .30) < .10; return li, fase(h_ * rb / .50, 3), np.where(l_, roodvast(li + .06), -1)
    if ja('bol'): D.append(Ding(lambda p: bol3(p, (ox, oy, zo), rb), (ox, oy, zo), rb + .1, Pap(B9, (.62, .38), boltex, 3), groep=3, werp=False)); strik(D, (ox + .12, oy + rb - .02, zo - .2), 1.05, lint, 43, 0., 0)
    if ja('bol'): D.append(Ding(lambda p: staaf3(p, (ox - .1, oy - rb, zo), (O.x(224.5, zo), O.y(32.6, zo), zo), .05), (ox, oy - rb, zo), 2.5, Pap(kn, ()), rand=False, groep=99))
    for q in D[-9:]:
        if ja('bol') and q.c[2] < 27 and q.c[1] > 4: q.werp = False                  # de bol dobbert; een schaduw op de cactus zou verspringen
    # cactus in groen papier, met het touwtje van de bol om zijn arm
    za = 34.; ax = O.x(226, za); K_ = lambda sy: O.y(sy, za); xa = lambda sx: O.x(sx, za); a = 150 / za
    def cac(p):
        d = staaf3(p, (ax, 0, za), (ax, K_(36.5), za), 1.0, .92)
        for pts in (((ax, K_(50), za), (xa(217.5), K_(49), za), (xa(216.5), K_(42), za)), ((ax, K_(47.5), za), (xa(234.5), K_(46.5), za), (xa(235.5), K_(39.5), za))): d = smin(d, np.minimum(staaf3(p, pts[0], pts[1], .50), staaf3(p, pts[1], pts[2], .52, .50)), .16)
        return d
    def cactex(p, n, li): y = p[1]; l_ = (np.abs(y - K_(43)) < .34) & (np.abs(p[0] - ax) < 1.2); r_ = np.sin(np.arctan2(p[0] - ax, za - p[2]) * 6.) if False else 0; return li, 0, np.where(l_, roodvast(li), -1)
    if ja('cactus'): D.append(Ding(cac, (ax, 2.2, za), 5., Pap(gr, (.68, .48, .32), cactex), groep=5)); strik(D, (ax - .1, K_(43), za - 1.0), .92, licht_, 46, .1, .0)
    # verder weg: de rest van het gebergte, ook ingepakt; het lint loopt mee over de ribben
    for sx, sy, hw, sd, sch_, nr in ((53, 29.5, 31, 2.6, (.50, .62, .48), 60), (187, 30.5, 30, .6, (.46, .58, .50), 62)):
        ver, _, (vx, vt, vr) = bergvorm(O, sx, sy, hw, 140. + nr % 4, sd, sch_, .16, 8, .62)
        def vertex(p, n, li, vx=vx, vt=vt, vr=vr):
            y_ = p[1] / vt; u = (p[0] - vx) / vr; lk = .55 - n[0] * .95 - (n[2] + .45) * .25; l_ = (np.abs(y_ - .62 - .06 * u) < .05) | (np.abs(p[0] - vx + (1 - y_) * vr * .20) < 1.5) & (y_ < .95)
            return np.where(lk > .70, .9, np.where(lk > .42, .5, .1)), 0, np.where(l_, ro + (lk < .60) + (lk < .36), -1)
        if ja('ver'): D.append(Ding(ver, (vx, vt * .4, 140. + nr % 4), 34., Pap(k['vb'], (.7, .3), vertex), groep=nr, rand=False, werp=False)); strik(D, (vx, vt + .2, 139 + nr % 4), 5.2, licht_, 80 + 3 * (nr % 4), 0., 0)
    # een wolk, met lint eromheen
    zw = 26.; wx, wy = O.x(46 , zw), O.y(8 - wolk, zw); qw = zw / 150
    def wo(p):
        d = np.full(p.shape[1], 9.)
        for a, c_, r_ in ((-17, 2.5, 4.), (-9, 0, 6.), (1, -1.2, 7.), (10, .8, 6.), (18, 2.8, 3.8)): d = smin(d, ei3(p, (wx + a * qw, wy - c_ * qw, zw), (r_ * qw * 1.15, r_ * qw * .92, r_ * qw)), .12)
        return d * .9
    def wotex(p, n, li): return li + .06, 0, np.where(np.abs(p[0] - wx + .1 + .1 * p[1] - .1 * wy) < .19, roodvast(li + .05), -1)
    if ja('wolk'): D.append(Ding(wo, (wx, wy, zw), 4.5, Pap(ke, (.56, .34, .20), wotex), groep=64)); strik(D, (wx, wy - .1, zw - 1.45), .85, licht_, 65, 0., 1., wapper, 1.15)
    # een doodgewone steen, zwevend boven een kussen met kwastjes op een voetstukje; zijn schaduw ligt op het kussen
    zs = 9.7; sx = O.x(99, zs); hv = .66
    vl = [norm(v) for v in ((-.6, .7, -.5), (.5, .9, -.3), (.8, .1, -.7), (-.8, -.1, -.6), (0, -1, 0), (.1, .35, -1), (1, .3, .4), (-1, .4, .3), (0, .8, .7), (.1, 1, -.1), (-.1, -.55, -.8))]; af = (.44, .45, .50, .50, .36, .46, .50, .53, .5, .42, .47)
    def kei_(p, y):
        q = np.stack([(p[0] - sx) / 1.12, p[1] - y, p[2] - zs]); d = np.sqrt((q ** 2).sum(0)) - .535
        for v, a_ in zip(vl, af): d = np.maximum(d, (q * v[:, None]).sum(0) - a_)
        return d * .8
    def lok_(p): u, w = draai2(p[0] - sx, p[2] - zs, .42); return np.stack([u, p[1] - hv - .20, w])
    def kussen(p):
        q = lok_(p); u, w = q[0] / .68, q[2] / .58; b_ = .20 * np.sqrt(np.clip(1.03 - np.abs(u) ** 3, .02, 1) * np.clip(1.03 - np.abs(w) ** 3, .02, 1)) + .02; return np.maximum(np.maximum(np.abs(q[1]) - b_, np.abs(q[0]) - .55 - .11 * w ** 2), np.abs(q[2]) - .46 - .09 * u ** 2) * .55
    if ja('steen'):
        D.append(Ding(lambda p: draai3(p, (sx, 0, zs), [(.66, 0.), (.66, .10), (.52, .17), (.40, .24), (.40, hv - .14), (.56, hv - .08), (.56, hv)]) * .9, (sx, .3, zs), 1., Pap(ke, (.62, .42, .28)), groep=70)); sy_ = 1.72 + .064 * steen
        def kustex(p, n, li): d = np.hypot((p[0] - sx - .04) / 1.1, (p[2] - zs) / .9); return np.where((n[1] > .1) & (d < .43 - .02 * steen), .30, li), 0
        D.append(Ding(kussen, (sx, hv + .2, zs), 1.2, Pap(gr, (.72, .50, .32), kustex), groep=71))
        for a in (-1, 1):
            for e_ in (-1, 1):
                u_, w_ = draai2(a * .66, e_ * .55, -.42)
                D.append(Ding(lambda p, u_=u_, w_=w_: np.minimum(bol3(p, (sx + u_, hv + .16, zs + w_), .065), staaf3(p, (sx + u_ * 1.04, hv + .12, zs + w_ * 1.04), (sx + u_ * 1.05, hv + .01, zs + w_ * 1.04), .04, .08)), (sx + u_, hv, zs + w_), .5, lint, groep=73))
        D.append(Ding(lambda p: kei_(p, sy_), (sx, sy_, zs), .8, Pap(ke, (.70, .46, .30), lambda p, n, li: (np.where((np.abs(p[0] - sx + .16 - .5 * (p[1] - sy_)) < .034) & (p[1] > sy_ - .06) & (n[1] < .85), 0, li), 0)), groep=72, werp=False))
    # hoedendoos, rood en geel
    zc = 24.; cx = O.x(74, zc); rc, hc = 2.05, O.y(46.5, zc)
    def doostex(p, n, li, kap=False):
        boven = n[1] > .6; h_ = np.arctan2(p[0] - cx, zc - p[2]); d = np.where(boven, np.hypot(p[0] - cx, (p[2] - zc)) * .9, np.hypot((h_ + .35) * rc, p[1] - hc * .42)); rood = fase(d / .56, 2) == 1; l_ = np.where(boven, (np.abs(p[0] - cx) < .26) | (np.abs(p[2] - zc) < .3), np.abs(h_ + .02) < .15); tn = np.where(boven, 0, (h_ > -.05).astype(int) + (h_ > .72)) if not kap else np.where(boven, 0, (h_ > .15).astype(int) + (h_ > .85))
        return li, 0, np.where(l_, bl + tn, np.where(rood, ro + tn, ge + tn))
    if ja('hoed'):
        D.append(Ding(lambda p: np.maximum(np.hypot(p[0] - cx, p[2] - zc) - rc, np.abs(p[1] - hc / 2) - hc / 2) * .9, (cx, hc / 2, zc), 3., Pap(ge, (.62, .38), doostex), groep=6))
        D.append(Ding(lambda p: np.maximum(np.hypot(p[0] - cx, p[2] - zc) - rc - .16, np.abs(p[1] - hc + .22) - .26) * .9, (cx, hc, zc), 3., Pap(ge, (.62, .38), lambda p, n, li: doostex(p, n, li, True)), groep=7)); strik(D, (cx, hc + .22, zc - .2), 1.35, Pap(bl, (.50, .32)), 49, .15, .0)
    # kubus, wit op zwart
    zk = 14.; kx = O.x(20, zk); hk = .93; kh = -.06; sp_ = sprong * zk / 150; kc = (kx, hk + sp_, zk)
    def kloc(p): u, w = draai2(p[0] - kx, p[2] - zk, kh); return np.stack([u, p[1] - hk - sp_, w])
    def kubtex(p, n, li):
        q = kloc(p); nu, nw = draai2(n[0], n[2], kh); boven = n[1] > .6; voor = np.abs(nw) > np.abs(nu); u = np.where(boven | voor, q[0], q[2]); v = np.where(boven, q[2], q[1]); d = np.hypot(u, v)
        l_ = (np.abs(u) < .17) | boven & (np.abs(v) < .17); t = np.where(boven | voor, .9, .1); tn = np.where(boven, 0, np.where(voor, 1, 2)); return t, (fase(d / .20, 4) + 2) % 4, np.where(l_, ro + tn, -1)
    if ja('kubus'): D.append(Ding(lambda p: doos3(kloc(p), (0, 0, 0), (hk, hk, hk), .05), kc, 2.1, Pap(R8, (.5,), kubtex, 4), groep=8)); strik(D, (kx, 2 * hk + .16 + sp_, zk - .1), .95, lint, 52, .2, .0)
    return O, D


def verf_1():
    s = start('bleb_1', [(0, (246, 168, 120)), (20, (252, 206, 142)), (38, (255, 232, 176)), (45, (255, 246, 214)), (46, (120, 204, 184)), (60, (142, 216, 190)), (111, (176, 232, 198))], (92, 168, 164))
    kl = dict(kn=K(s, (38, 22, 44)), rd=K(s, (255, 108, 96), (218, 46, 72), (142, 26, 66)), ge=K(s, (255, 240, 164), (250, 204, 92), (212, 142, 62)), bl=K(s, (150, 196, 255), (84, 128, 226), (54, 74, 164)), gr=K(s, (176, 236, 132), (98, 196, 112), (48, 142, 104), (32, 92, 92)),
              hz=K(s, (112, 190, 176), (82, 156, 160)), ke=K(s, (244, 240, 240), (188, 180, 192), (124, 116, 136), (80, 72, 98)), gx=K(s, (255, 226, 138)))
    kl['vb'] = K(s, (206, 250, 222), (112, 190, 176), (82, 156, 160)); kl['gl'] = kl['vb']
    w, b_ = (252, 250, 244), (46, 38, 60); w2, b2 = (184, 178, 204), (24, 18, 36); kl['r8'] = K(s, w, w, b_, b_, w2, w2, b2, b2); s.kring(kl['r8'], 4, 26); s.kring(kl['r8'] + 4, 4, 26)
    kl['b9'] = K(s, (255, 190, 214), (255, 190, 214), (120, 176, 250), (242, 134, 182), (242, 134, 182), (70, 114, 218), (184, 78, 144), (184, 78, 144), (44, 66, 156))
    for i in range(3): s.kring(kl['b9'] + 3 * i, 3, 34)
    s.kl = kl; return s


def baan(pts, n=14):
    """vloeiende middenlijn met breedte: pts = (x, y, halve breedte). Geeft twee randen"""
    p = np.array(boog([(a, b_) for a, b_, _ in pts], n), float); t = np.linspace(0, 1, len(p)); w = np.interp(t, np.linspace(0, 1, len(pts)), [c for *_, c in pts]); d = np.gradient(p, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]
    n_ = np.stack([-d[:, 1], d[:, 0] * .55], 1); return p, n_, w


def papier(b, vl, li, hz, ro, ge, gx, k_):
    """de grond is inpakpapier: lange vouwen met een lichtkant boven en een schaduwkant onder een scherpe rug, een overslag met plakband en een brede loper"""
    def vouw(pts, hl, hs):
        p = np.array(boog(list(pts), 12), float); t = np.linspace(0, 1, len(p)); q = np.sin(np.pi * np.clip(t, 0, 1)) ** .7; a = list(map(tuple, p))
        boven = [(x, y - hl * v) for (x, y), v in zip(p, q)]; onder = [(x, y + hs * v) for (x, y), v in zip(p, q)]; kern = [(x, y + hs * .42 * v) for (x, y), v in zip(p, q)]
        o = vlak(a + onder[::-1]); m = vlak(a + boven[::-1]) & ~o; b[m & (yy >= 47)] = li; b[o] = hz
        if hs > 3.5: b[vlak(a + kern[::-1])] = hz + 1
    for pts, hl, hs in (((( 0, 53), (14, 51), (30, 52)), 1.2, 1.2), (((56, 54), (74, 51), (96, 53)), 1.2, 1.4), (((92, 60), (102, 55), (113, 52)), 1.6, 1.8), (((60, 70), (74, 65), (92, 66)), 2.4, 2.6), (((66, 76), (76, 80), (86, 86)), 2.4, 2.4),
                        (((2, 100), (14, 94), (28, 90)), 3.2, 3.6), ((( 14, 94), (20, 98), (22, 104)), 2.0, 2.0),
                        (((118, 95), (134, 88), (152, 91)), 2.4, 3.0), (((136, 111), (152, 103), (176, 105), (190, 111)), 4.2, 4.4), (((206, 111), (216, 100), (232, 95), (250, 97)), 4.0, 4.4), (((216, 100), (210, 95), (208, 92)), 1.8, 2.0), (((214, 51), (232, 50), (247, 51)), 1.0, 1.2)): vouw(pts, hl, hs)
    # overslag: een vel over het andere, met een opstaande rand en plakband
    ov = boog([(116, 101), (150, 98), (190, 98), (224, 90), (247, 86)], 14); ln = lijn(ov) | lijn(boog([(-9, 86), (8, 87), (30, 84), (56, 80)], 14))
    for q in (4, 3, 2): b[np.roll(ln, q, 0)] = hz
    b[np.roll(ln, 1, 0)] = hz + 1; b[ln] = li; b[np.roll(ln, -1, 0)] = li
    for x, y, h_, w_ in ((168, 98, .10, 8.), (229, 89, -.35, 7.)):
        q = [(x + dx * np.cos(h_) - dy * np.sin(h_), y + (dx * np.sin(h_) + dy * np.cos(h_)) * .8) for dx, dy in ((-w_ * .55, -6.5), (0, -5.6), (w_ * .55, -6.5), (w_ * .55, 6.5), (0, 5.6), (-w_ * .55, 6.5))]; m = vlak(q)
        b[np.roll(m, 1, 0) & ~m] = hz + 1; b[m] = ge; b[m & np.roll(ln, 1, 0)] = ge + 1; b[m & np.roll(ln, 2, 0)] = gx; b[m & ~np.roll(m, -1, 1)] = gx
    # de loper: plat op de grond, van de horizon naar het voetstuk
    p, n_, w = baan(((45, 46, 1.3), (46, 53, 2.6), (52, 62, 4.4), (50, 73, 6.6), (58, 83, 8.6), (74, 89, 9.0), (94, 91, 8.0))); rd = lambda f: [tuple(v) for v in p + n_ * (w * f)[:, None]]; m = vlak(rd(1) + rd(-1)[::-1])
    b[np.roll(m, 1, 0) & ~m & (yy > 60)] = hz + 1; b[m] = ro + 1
    for a in (-1, 1): z = vlak(rd(a * .84) + rd(a * .62)[::-1]) & m; b[z] = ro
    for x, y in ((58, 82),):                                                    # een golf dwars over het lint
        i = np.argmin(np.hypot(p[:, 0] - x, p[:, 1] - y)); q = np.zeros((H, W), bool); q |= vlak([tuple(p[i] + n_[i] * w[i]), tuple(p[i] - n_[i] * w[i]), tuple(p[min(i + 3, len(p) - 1)] - n_[i] * w[i] * .9), tuple(p[min(i + 2, len(p) - 1)] + n_[i] * w[i] * .2)]) & m; b[q] = ro + 2


def teken_1(s, **kw):
    kl = s.kl; b = np.zeros((H, W), int); k_, ro, ge, bl, hz, ke, gx = [kl[q] for q in ('kn', 'rd', 'ge', 'bl', 'hz', 'ke', 'gx')]; O, D0 = pakjes(kl); O, D = pakjes(kl, **kw)
    if s.schaduwvak is None: r = reken(O, D0, SOLB); s.schaduwvak = (r['idn'] == -2) & (r['sch'] < .5) & (yy >= 46); s.schaduwvak = heel(s.schaduwvak, 14) & ~((yy < 53) & (xx > 160) & (xx < 210))
    papier(b, L, kl['gl'], hz, ro, ge, gx, k_)
    m = s.schaduwvak & (b >= ro) & (b < ro + 3); b[s.schaduwvak] = hz + 1; b[m] = ro + 2
    for p in (FOE, ME):
        cx, cy, a, e = p; el = lambda r, dy: np.hypot(dx_(cx) / (a * r), (yy - cy - dy) / (e * r)) < 1; X = np.clip(dx_(cx) / a, -1, 1)
        b[np.hypot(dx_(cx + 6) / a, (yy - cy - 11) / e) < 1] = hz + 1
        vol_ = np.zeros((H, W), bool)
        for r, dy, dk, c in ((.96, 5, 6, ro), (1., 0, 5, ge)):
            zij = np.zeros((H, W), bool); t = el(r, dy)
            for q in range(1, dk + 1): zij |= el(r, dy + q)
            zij &= ~t; ho = np.arcsin(X) + .06 * (yy - cy - e * np.sqrt(1 - X * X)); b[zij] = np.where(ho < -.62, c, np.where(ho < .55, c + 1, c + 2))[zij]; vol_ |= zij | t
            onder_ = zij & ~np.roll(zij, -1, 0); b[onder_] = np.where(ho < -.62, c + 1, c + 2)[onder_]
            if c == ge: b[zij & np.roll(t, 1, 0) & (ho < .75)] = ge
            else: b[zij & (yy <= cy + 5 + 2 + e * np.sqrt(1 - X * X)) & np.roll(zij, -3, 0)] = ro + 2
        t = el(1., 0); f = np.hypot(dx_(cx) / a, (yy - cy) / e); b[t] = np.where(np.floor(f / .155 + .5).astype(int) % 2 == 0, ge, gx)[t]
        b[~vol_ & (np.roll(vol_, 1, 0) | np.roll(vol_, -1, 0) | np.roll(vol_, 1, 1) | np.roll(vol_, -1, 1)) & (yy > 40)] = k_
    m = (yy < 56) & (xx > 207) & (b == ge); b[m] = k_
    r = reken(O, D, SOLB); zet(b, r, D, k_); m = (b >= ro) & (b < ro + 3); los = m & ~heel(m, 3) & (yy > 30) & (yy < 46); b[los] = hz
    m = b == kl['gl']; b[m & ~heel(m, 5) & (yy > 45)] = L
    # tegels met de berg, de kubus, de cactus of de steen hebben geen plek voor de lichte papiertint
    vast = {(ty, tx) for ty in range(14) for tx in range(32) if any(((b[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] >= lo) & (b[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] < hi)).any() for lo, hi in ((kl['r8'], kl['r8'] + 8), (kl['gr'], kl['gr'] + 4), (ke, ke + 4)))}
    s.vaste = getattr(s, 'vaste', vast)                                         # de tegels van de ruststand tellen in elk filmbeeld mee, anders knippert het papier
    for ty, tx in vast | s.vaste: c = b[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; c[c == kl['gl']] = L if ty > 5 else hz
    return b


def bleb_1():
    s = verf_1(); s.schaduwvak = None; kl = s.kl; s.img = teken_1(s); T_ = lambda **kw: teken_1(s, **kw); R_ = lambda a, n: list(range(a, a + n))
    s.film((112, 0, 40, 24), [s.img] + [T_(wapper=i * np.pi / 3) for i in range(1, 6)], 12)
    s.film((200, 0, 48, 40), [s.img] + [T_(dobber=i) for i in (1, 2)], 22, [0, 1, 2, 1])
    s.film((16, 0, 56, 24), [s.img] + [T_(wolk=-i // 2, wapper=i * np.pi / 2) for i in (1, 2, 3)], 18)
    s.film((80, 48, 32, 32), [s.img] + [T_(steen=i) for i in (1, 2, 3)], 14, [0, 1, 2, 3, 2, 1])
    s.film((0, 32, 40, 48), [s.img] + [T_(sprong=i) for i in (2, 4)], 5, [0, 1, 2, 2, 1, 0, 1, 1], 230)
    k_, r8, b9, ro, ge, gx, bl, gr, hz, ke = [kl[q] for q in ('kn', 'r8', 'b9', 'rd', 'ge', 'gx', 'bl', 'gr', 'hz', 'ke')]
    s.paletten = [[k_, *R_(r8, 8), *R_(ro, 3), *R_(hz, 2)], [k_, *R_(b9, 9), *R_(ro, 3)], [k_, *R_(ro, 3), *R_(ge, 3), gx, *R_(bl, 3), *R_(hz, 2), kl['gl']], [k_, *R_(gr, 4), *R_(ro, 3), *R_(hz, 2), *R_(ke, 4)]]; return s


SCENES = [bleb_1, bleb_2]


def strook(naam):
    """de films van een scene als stroken onder elkaar, met de kleurkringen erbij op het moment dat elk beeld te zien is"""
    d = json.load(open(f'{HIER}/data/{naam}.json')); B = lambda q, h, w: np.frombuffer(base64.b64decode(q), np.uint8).reshape(h, w); im0 = B(d['img'], -1, W)[:H]; kl = np.array(d['kleur'][0], float); vl = np.array(d['verloop'][0], float); rijen = []
    def beeld(t, film=None, i=0):
        im = im0.copy()
        if film: x, y, b, h = film['vak']; im[y:y + h, x:x + b] = B(film['beelden']['0'][film['volgorde'][i]], h, b)
        k = kl.copy()
        for r, tp in d['kring']:
            for j, c in enumerate(r): u = (t % tp) / tp; k[c] = kl[r[(j + t // tp) % len(r)]] * (1 - u) + kl[r[(j + t // tp + 1) % len(r)]] * u
        o = k[im]; m = im == 0; o[m] = vl[np.nonzero(m)[0]]; return Image.fromarray(o.astype(np.uint8))
    for f in d['films']:
        x, y, b, h = f['vak']; n = len(f['volgorde']); r = Image.new('RGB', (n * (b * 4 + 6), h * 4 + 8), (24, 24, 32))
        for i in range(n): r.paste(beeld(i * f['tempo'], f, i).crop((x, y, x + b, y + h)).resize((b * 4, h * 4), 0), (i * (b * 4 + 6), 0))
        rijen.append(r)
    r = Image.new('RGB', (4 * 366, 172), (24, 24, 32))
    for i in range(4): r.paste(beeld(i * 26).crop((0, 0, 240, 112)).resize((360, 168), 0), (i * 366, 0))
    rijen.append(r); v = Image.new('RGB', (max(r.width for r in rijen), sum(r.height for r in rijen)), (24, 24, 32)); y = 0
    for r in rijen: v.paste(r, (0, y)); y += r.height
    v.save(f'{HIER}/films_g3_{naam}.png')


if __name__ == '__main__':  # na bouw.py: het vel met ook het gevechtsscherm (grote en kleine Pokemon) en de filmstroken
    import json, base64
    from PIL import Image, ImageDraw, ImageFont
    GP = HIER + '/../../../../graphics/pokemon/'
    def mon(naam, kant):
        a = np.array(Image.open(f'{GP}{naam}/{kant}.png'))[:64, :64]; P = np.array([[int(q) for q in l.split()] for l in open(f'{GP}{naam}/normal.pal').read().split('\n')[3:19]], np.uint8); o = np.zeros((64, 64, 4), np.uint8); o[..., :3] = P[a % 16]; o[..., 3] = (a % 16 > 0) * 255; return Image.fromarray(o)
    def gevecht(im, foe, ik):
        im = im.crop((0, 0, 240, 112)).convert('RGBA'); f = mon(foe, 'anim_front'); im.paste(f, (144, 5), f); r = mon(ik, 'back'); im.paste(r, (32, 50), r); q = ImageDraw.Draw(im)
        for k in ((0, 15, 120, 36), (125, 77, 239, 108)): q.rectangle(k, fill=(40, 44, 56), outline=(230, 230, 230))
        return im.convert('RGB')
    S = (('bleb_1', 'Bleb Florp 1, alles is ingepakt'), ('bleb_2', 'Bleb Florp 2, op het plafond')); w, h = 720, 336; v = Image.new('RGB', (5 * (w + 8), 2 * (h + 38)), (24, 24, 32)); d = ImageDraw.Draw(v); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
    for i, (n, t) in enumerate(S):
        y = i * (h + 38); ims = [Image.open(f'{HIER}/beeld/{n}_{x}.png').convert('RGB') for x in ('dag', 'avond', 'nacht')]; ims += [gevecht(ims[0], 'charizard', 'tyranitar'), gevecht(ims[0], 'sigilyph', 'growlithe')]
        for j, (im, k) in enumerate(zip(ims, ('dag', 'avond (gelijk)', 'nacht (gelijk)', 'gevecht, groot', 'gevecht, klein'))): v.paste(im.resize((w, h), 0), (j * (w + 8), y + 30)); d.text((j * (w + 8) + 4, y + 4), f'{t}: {k}', (255, 255, 255), ft)
        strook(n)
    v.save(HIER + '/vel_g3_bleb.png')
