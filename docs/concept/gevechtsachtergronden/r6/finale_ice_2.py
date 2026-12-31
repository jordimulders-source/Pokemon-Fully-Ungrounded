"""Ronde 6, groep finale_ice_2: de hele finale van Nieves (Ice), op de goedgekeurde zaal en het goedgekeurde kernbeeld uit finale_ice.py (die blijft ongewijzigd).
finale_ice_2_b1..b10 = de ijswand barst, breekt open, de storm blaast de kachel uit; finale_ice_2_1 = daarna: noorderlicht, en kristallen en sneeuw die in vlagen
in een richting naar binnen waaien (rechtsachter in het gat -> linksvoor).
Gebruik: python3 bouw.py finale_ice_2     daarna python3 finale_ice_2.py [gif] = vel_ice_kristallen.png, vel_finale_ice_2.png en de gif"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
import finale_ice as I
from finale_ice import W, H, L, FOE, ME, xx, yy, KX, A0, G4, B1, B2, V2, WI, MID, OPEN, STRALEN, op, vlek, kristal, noorderlicht, zaal, paletten, HELLING, KLEUR
N = 16                                                                          # stappen in de film
WIEG = (0, 1, 2, 1)                                                             # het noorderlicht wiegt rustig heen en weer: drie beelden, elk vier stappen
VER = (217, 29)                                                                 # hier komt de wind het gat in; alle banen lopen hiervandaan


# ---------------------------------------------------------------- kristallen op de wind
# twee hoekige vormen, meer niet: een brede plaat en een langere punt, allebei met een gebroken achterkant (tint 0 licht .. 3 donker, zie I.VORM)
I.VORM.update(
    plaat=((0, ((2.5, .2), (.7, -1.25), (.2, .30))), (1, ((.7, -1.25), (-1.7, -.75), (-1.1, .40), (.2, .30))), (2, ((2.5, .2), (.2, .30), (-.2, 1.15))), (3, ((.2, .30), (-1.1, .40), (-1.5, .8), (-.2, 1.15))), (2, ((-1.1, .40), (-1.7, -.75), (-1.5, .8)))),
    punt=((0, ((3.4, .3), (.5, -1.0), (.1, .25))), (1, ((.5, -1.0), (-2.1, -.8), (-1.5, .30), (.1, .25))), (2, ((3.4, .3), (.1, .25), (-.3, .95))), (3, ((.1, .25), (-1.5, .30), (-1.9, .6), (-.3, .95))), (2, ((-1.5, .30), (-2.1, -.8), (-1.9, .6)))))
# (eindpunt, begin t.o.v. VER, vertrek, duur in stappen, halve dikte vooraan, vorm, scheefstand)
VLUCHT = dict(
    a=(((-18, -10), (-4, -3), 0, 27, 6.6, 'punt', .06), ((30, -26), (4, -9), 2, 25, 6.4, 'plaat', -.16), ((-16, 5), (0, 6), 4, 28, 6.0, 'plaat', .14), ((6, -20), (6, 1), 7, 26, 5.6, 'punt', -.08)),
    b=(((14, -20), (0, -6), 0, 26, 8.4, 'plaat', .10), ((-20, 2), (2, 4), 3, 27, 7.0, 'punt', -.05), ((40, -24), (-4, 0), 7, 25, 6.0, 'plaat', -.18)))


def vlucht(im, f, soort, ij, au, k_, lucht):
    """de kristallen op stap f: ze komen bij elkaar in een vlaag door het gat, klein en dof achteraan, groter en scherper naar voren"""
    lijst = []
    for i, ((ex, ey), (bx, by), t0, duur, g1, vorm, sch) in enumerate(VLUCHT[soort]):
        for m in range(3):
            u = ((f - t0) % N + m * N) / duur
            if u > 1: continue
            r = 1.7; s = 1 / (1 + r * (1 - u)); s0 = 1 / (1 + r); e = (s - s0) / (1 - s0); x0, y0 = VER[0] + bx, VER[1] + by
            lijst.append((s, x0 + (ex - x0) * e, y0 + (ey - y0) * e, g1 * s ** 1.6, np.arctan2(ey - y0, ex - x0) + sch + .10 * np.sin(u * 7 + i), vorm))
    for s, x, y, g, h, vorm in sorted(lijst):
        dof = g < 1.35; half = g < 2.2
        for c, w in (([ij + 1, au + B2, au + B2, au + B1] if dof else [ij + 1, ij + 1, au + B2, au + B1] if half else [au + WI, ij + 1, au + B2, au + B1], lucht), ([ij + 1, ij + 1, ij + 2, ij + 3] if half else [ij, ij + 1, ij + 2, ij + 3], ~lucht)):
            kristal(im, x, y, g, h, c, vorm, None if half else k_, w & (yy < 48))


# brokken op de vloer: scheve stukken uit de wand met een bovenvlak (licht), een voorvlak en een donkere zijkant
BLOK = dict(
    groot=((0, ((-12, -5), (-6, -12), (5, -14), (2, -6))), (1, ((-12, -5), (2, -6), (4, 2), (-3, 3), (-10, 1))), (3, ((2, -6), (5, -14), (10, -7), (9, -1), (4, 2)))),
    punt=((1, ((-5, 1), (-4, -7), (3, -14), (1, 2))), (3, ((3, -14), (5, -5), (6, 0), (1, 2)))),
    plat=((0, ((-9, -2), (-4, -6), (5, -5), (1, -1))), (1, ((-9, -2), (1, -1), (0, 3), (-6, 2))), (3, ((1, -1), (5, -5), (8, -1), (0, 3)))),
    klein=((0, ((-4, -1), (-1, -4), (1, -1))), (1, ((-4, -1), (1, -1), (0, 2), (-3, 1))), (3, ((1, -1), (-1, -4), (4, -2), (3, 1), (0, 2)))))
HOOP = (('punt', 96, 58, 1), ('groot', 84, 61, 1), ('plat', 98, 64, 1), ('klein', 74, 65, 1), ('klein', 87, 67, 1))


def blok(im, soort, x, y, c, k_, z=1.):
    vl = [(t, vlek([(round(x + a * z), round(y + b * z)) for a, b in v])) for t, v in BLOK[soort]]; m = np.any([v for _, v in vl], 0)
    im[(op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m] = k_
    for t, v in vl: im[v] = c[t]


def hoop(im, ij, k_, au, rg, lucht, welke=HOOP):
    """wat uit de wand viel ligt bij elkaar onder het gat, met een gezamenlijke schaduw"""
    grond_ = (im == L) | ((im >= rg) & (im < rg + 4)); sch = np.zeros((H, W), bool)
    for s, x, y, z in welke: b = {'groot': 13, 'punt': 7, 'plat': 9, 'klein': 5}[s]; sch |= np.hypot((KX[xx] - x - 4) / b, (yy - y - .5) / 3.) < 1
    im[sch & grond_] = ij + 5
    for s, x, y, z in welke: blok(im, s, x, y, [ij, ij + 1, ij + 2, ij + 3], k_, z)


def stand(naam, soort):
    """het kernbeeld met zijn film: zelfde zaal, gat en noorderlicht, andere kristallen en brokken"""
    s, z, _ = I.bouw(naam, 1, 0, 999, gl=1., f=0, kris=False, stukken=[]); c = z['c']; k_, ij = c['k_'], c['ij']; au = max(s.paletten[3]) - 11; rg = s.kringen[0][0][0]; hoop(s.img, ij, k_, au, rg, None)
    lucht = gatmasker(z); uit = []
    for f in range(N):
        im = s.img.copy(); q = hemel(au, WIEG[f // 4]); im[lucht] = q[lucht]; sneeuwstreep(im, f, au, lucht); vlucht(im, f, soort, ij, au, k_, lucht); uit.append(im)
    s.img = uit[0]; s.film((0, 0, 232, 48), uit, 6); s.zacht = True
    s.deeltjes = (-44, -2, 0, 12, [KLEUR['ij'][1][0], KLEUR['ij'][1][0], KLEUR['ij'][1][0]]); return s


def gatmasker(z, _c={}):
    if not _c: muur = z['info']['idn'] == 1; _c['m'] = I.breukrand(z['img'].copy(), OPEN, vlek(OPEN) & muur, z['c']['ij'], 4.5)
    return _c['m']


def hemel(au, i, _c={}):
    """nachtlucht, noorderlicht en heuvels; i = 0..2 is hoe ver het licht gewiegd is"""
    if (au, i) not in _c:
        q = np.zeros((H, W), int) + L; r = np.random.default_rng(5)
        for _ in range(34): x, y = r.integers(60, 240), r.integers(0, 34); q[y, x] = au + (WI if r.random() < .5 else V2)
        noorderlicht(q, au, i * .55, 8)
        bg = 41 - 7 * np.abs(((xx * .021 + .2) % 1) - .5) * 2 - 3 * np.abs(((xx * .057 + .6) % 1) - .5) * 2 - 1.2 * np.abs(((xx * .19) % 1) - .5); m = yy > bg; hel = np.gradient(bg, axis=1); q[m] = au + A0; q[m & (hel < 0) & (yy - bg < 7)] = au + B1; q[m & (hel < 0) & (yy - bg < 2.2)] = au + I.G2; _c[au, i] = q
    return _c[au, i]


def sneeuwstreep(im, f, au, lucht):
    """sneeuw in het gat, in de maat en de richting van de vlaag: korte streepjes die ook van VER komen"""
    r = np.random.default_rng(21)
    for i in range(9):
        ex, ey, t0 = r.uniform(20, 110), r.uniform(-18, 6), r.uniform(0, 7.5); u = ((f - t0) % N) / 13
        if u > 1: continue
        s = 1 / (1 + 1.6 * (1 - u)); e = (s - .385) / .615; x, y = VER[0] + 8 + (ex - VER[0]) * e, VER[1] + r.uniform(-9, 5) + (ey - VER[1]) * e; l = 1.5 + 3 * u; d = np.hypot(ex - VER[0], ey - VER[1]); a, b = (ex - VER[0]) / d, (ey - VER[1]) / d
        m = I.lijnen([[(x, y), (x - a * l, y - b * l)]]) & lucht; im[m] = au + WI


def finale_ice_2_1(): return stand('finale_ice_2_1', 'a')
def finale_ice_2_1b(): return stand('finale_ice_2_1b', 'b')


# ---------------------------------------------------------------- de wand breekt
def _stukken():
    """de scherven zijn precies de vakken tussen de barsten: steeds twee stralen en een stuk van hun lengte (hoeken in beeldpunten)"""
    uit = []; n = len(STRALEN); r = np.random.default_rng(12)
    for i, p in enumerate(STRALEN):
        q = STRALEN[(i + 1) % n]
        for a, b in ((0, 2), (2, 5), (5, 9)):
            m = (a + b) // 2; v = [p[a], p[m], p[b], q[b], q[m], q[a]] if a else [p[0], p[1], p[2], q[2], q[1]]; v = np.array(v, float); c = v.mean(0)
            if not (58 < c[0] < 240 and -14 < c[1] < 50): continue
            v = v - c; v *= min(1., 14 / np.hypot(*v.T).max()); uit.append((v, c, np.hypot((c[0] - MID[0]) / 1.2, c[1] - MID[1]), r.uniform(-1, 1), r.uniform(.8, 1.25)))
    return sorted(uit, key=lambda q: q[2])
STUK = _stukken()


def ijsstuk(im, v, x, y, z, h, c, k_, lucht, cl, kaal):
    """een hoekig stuk van de wand: voorvlak met een knik (lichte en donkere helft), lichte rand boven, en onder en rechts de dikte van het ijs"""
    C, S = np.cos(h), np.sin(h); P = np.array([(x + z * (a * C - b * S), y + z * (a * S + b * C)) for a, b in v]); m = vlek([tuple(q) for q in P]); dk = int(round(1.5 + 1.6 * z)); d = np.zeros((H, W), bool)
    if m.sum() < 5: return
    for i in range(1, dk + 1): d |= op(m, (i + 1) // 2, i)
    d &= ~m; al = m | d; rnd = (op(al, 1, 0) | op(al, -1, 0) | op(al, 0, 1) | op(al, 0, -1)) & ~al
    # de knik loopt van de scherpste hoek naar de overkant; wat daar rechtsonder van ligt is in schaduw
    af = np.hypot(*(P - P.mean(0)).T); i = int(af.argmax()); a = P[i]; b = P[(i + len(P) // 2) % len(P)] * .75 + P[(i + len(P) // 2 + 1) % len(P)] * .25; n = np.array([-(b - a)[1], (b - a)[0]]); n = n if n @ np.array([.5, .86]) > 0 else -n
    g = (KX[xx] - a[0]) * n[0] + (yy - a[1]) * n[1] > 0; rand_ = m & (op(~m, 0, 1) | (op(~m, 1, 0) & (yy < y))); knik = m & g & op(m & ~g, 0, 1)
    for q, w in ((c, ~lucht), (cl, lucht)):
        w = w & ~kaal; im[rnd & w] = k_; im[d & w] = q[3]; im[m & w & ~g] = q[1]; im[m & w & g] = q[2]; im[knik & w] = q[1]; im[rand_ & w] = q[0]


def scherven(duw, groot, draai, val=0., grens=999., z0=1.):
    """alle stukken `duw` beeldpunten van het midden af geduwd en `groot` keer zo groot; stukken buiten `grens` zitten nog in de wand. Voor de kachel langs vliegt niets"""
    def st(im, ij, k_, au, rg, lucht):
        kaal = np.zeros((H, W), bool)
        for v, c, d, w, t in STUK:
            if d > grens: continue
            e = (c - MID) / max(np.hypot(*(c - MID)), 1e-6); x, y = c[0] + e[0] * duw * t * 1.2, c[1] + e[1] * duw * t * .9 + val * (.6 + .4 * t); z = z0 * (1 + (groot - 1) * t); r_ = np.hypot(*v.T).max() * z
            if x - r_ < 54 and y + r_ > 24: continue
            ijsstuk(im, v, x, y, z, draai * w, [ij, ij + 1, ij + 2, ij + 3], k_, lucht, [au + WI, ij + 1, au + B2, au + B1], kaal)
    return st


# ---------------------------------------------------------------- de storm slaat naar binnen
# banen: hoogte in het gat, hoogte links in beeld, wanneer, lengte, dikte, golf
VLAAG = ((6, 6, .0, .26, 1.5, .4), (18, 30, .10, .34, 2.4, 2.0), (30, 52, .02, .30, 2.6, 3.6), (38, 76, .16, .34, 3.0, 5.1), (12, 16, .24, .24, 1.7, 1.2), (24, 42, .30, .28, 2.0, 2.9), (34, 64, .36, .26, 2.2, 4.4), (40, 92, .06, .28, 2.6, .9))


def storm(t, kracht=1.):
    """sneeuw die in golvende slierten uit het gat naar linksvoor slaat; t = hoe ver de kop is (1 = links het beeld uit)"""
    def st(im, ij, k_, au, rg, lucht):
        def baan(y0, y1, g, u): return 214 - 236 * u, y0 + (y1 - y0) * u ** 1.5 + (1.5 + 4.5 * u) * np.sin(u * 8.5 + g - 2.2 * t)
        for y0, y1, start, lang, dk, g in VLAAG:
            kop = t * 1.15 - start; u = np.linspace(kop - lang, kop, 90)
            if kop < .06 or kop - lang > 1.05: continue
            u = np.clip(u, 0, 1.15); x, y = baan(y0, y1, g, u); q = np.linspace(0, 1, 90); w = dk * kracht * q ** .8 * (1 - q ** 6) * (.45 + .75 * u)
            m, m2 = (vlek(list(zip(x, y - w)) + list(zip(x, y + w * e))[::-1]) for e in (.8, .05)); im[m] = ij + 1; im[m2] = np.where(lucht, au + WI, ij)[m2]
        r = np.random.default_rng(5)
        for _ in range(int(46 * kracht)):                                       # losse vlokken op dezelfde banen, van beeld tot beeld verder
            y0, g = r.uniform(0, 42), r.uniform(0, 6); u = (r.random() + t * .9) % 1.; y1 = y0 * 2.1; (a, b), (c, d) = baan(y0, y1, g, u), baan(y0, y1, g, u + .004 + .012 * u)
            m = I.lijnen([[(a, b), (c, d)]]); im[m] = np.where(lucht, au + WI, ij)[m]
            if u > .55 and r.random() < .5: m = op(m, 0, 1); im[m] = np.where(lucht, au + WI, ij)[m]
    return st


def haard(f, waai):
    """het vuur in de kachel: f = vlambeeld, waai = hoe plat de wind het slaat (0 = rechtop, 2 = uit)"""
    def st(im, ij, k_, au, rg, lucht):
        z = zaal(); ys, vu, ro = z['ys'], z['vu'], z['ro']; mond = ((z['img'] == k_) | (z['img'] == ys + 2)) & (np.abs(xx - 22) < 9) & (yy > 55) & (yy < 71) & (z['info']['idn'] == I.Z_OVEN(z)); im[mond] = k_
        if waai < 2:
            t = np.full((H, W), -1); al = np.ones((H, W), bool); I.vuur(t, 22 + 3 * waai, 71, 7 - 2 * waai, 13 * (1 - .52 * waai), [ro + 1, vu, vu + 1, vu + 2], f, 6, al, 2, False); q = np.full((H, W), -1)
            for y in range(50, 72): q[y] = np.roll(t[y], -int(round((71 - y) * 1.1 * waai)))
            m = mond & (q >= 0); im[m] = q[m]
    return st


def barst(r_, wijd=0., licht=0., ringen=(), kern=0.):
    """barsten tot straal r_ langs dezelfde stralen waarlangs de wand straks in stukken breekt: donkere spleet met een lichte snijkant rechtsonder.
    Tot straal `wijd` is de spleet breder; tot straal `licht` schijnt het licht van buiten erdoor; ringen = dwarsbreuken (nummer op de straal, welke vakken)"""
    def st(im, ij, k_, au, rg, lucht):
        muur = (zaal()['info']['idn'] == 1) & ~lucht; r = np.random.default_rng(31); n = len(STRALEN); lang = [r_ * r.uniform(.72, 1.1) for _ in range(n)]; fijn = [I.tot(p, l) for p, l in zip(STRALEN, lang)]
        for i, p in enumerate(STRALEN):                                          # een enkele korte zijtak per straal
            k = 2 + i % 3; a, b = np.array(p[k]), np.array(p[k + 1])
            if np.hypot((a[0] - MID[0]) / 1.15, a[1] - MID[1]) < lang[i] * .8: h = np.arctan2(*(b - a)[::-1]) + (.75 if i % 2 else -.7); c = a + r.uniform(7, 12) * np.array([np.cos(h), np.sin(h)]); fijn.append([tuple(a), tuple((a + c) / 2 + r.uniform(-1.2, 1.2, 2)), tuple(c)])
        for k, vakken in ringen: fijn += [[STRALEN[i][k], STRALEN[(i + 1) % n][k]] for i in vakken]
        m = I.lijnen(fijn) & muur; breed = I.lijnen([I.tot(p, wijd) for p in STRALEN], 3) & muur if wijd else m; al = m | breed
        im[(op(al, 1, 1) | op(al, 0, 1)) & ~al & muur] = ij; im[m] = ij + 5; im[breed] = ij + 5
        if licht: im[I.lijnen([I.tot(p, licht) for p in STRALEN]) & muur] = rg + 2
        if kern: q = muur & (np.hypot((KX[xx] - MID[0]) / 1.2, yy - MID[1]) < kern * (1 + .3 * np.sin(np.arctan2(yy - MID[1], KX[xx] - MID[0]) * 5))); im[q] = rg + 2
    return st


def gruis(t, n=9, seed=3):
    """kleine splinters die uit de barsten springen en naar beneden vallen; t = tijd sinds ze loskwamen"""
    def st(im, ij, k_, au, rg, lucht):
        r = np.random.default_rng(seed)
        for i in range(n):
            h, d, v = r.uniform(0, 2 * np.pi), r.uniform(14, 62), r.uniform(6, 14); x, y = MID[0] + 1.25 * d * np.cos(h) + v * np.cos(h) * t, MID[1] + .5 * d * np.sin(h) + 26 * t * t
            if 60 < x < 236 and 0 < y < 74: kristal(im, x, y, r.uniform(1.9, 2.8), r.uniform(0, 6) + t * 2, [ij, ij + 1, ij + 2, ij + 3], ('plaat', 'punt')[i % 2], k_)
    return st


VAL = (('punt', 96, 58, 34, -46), ('groot', 84, 61, 30, -40), ('plat', 98, 64, 24, -34), ('klein', 74, 65, 26, -52), ('klein', 87, 67, 14, -30))     # waar elk brok van de hoop vandaan valt


def vallen(u):
    """de brokken van de hoop onderweg van de wand naar de vloer (u = 0..1)"""
    def st(im, ij, k_, au, rg, lucht):
        for s, x, y, dx, dy in VAL: blok(im, s, x + dx * (1 - u), y + dy * (1 - u * u), [ij, ij + 1, ij + 2, ij + 3], k_, .7 + .3 * u)
    return st


def wolkje(im, ij, k_, au, rg, lucht):
    """opstuivende sneeuw waar de brokken neerkomen"""
    for x, y, a in ((66, 66, 4), (72, 68, 3), (108, 66, 4.5), (102, 69, 3), (84, 70, 3.5)): m = (np.hypot((KX[xx] - x) / 1.5, yy - y) < a) & (yy <= y + 1); im[m] = ij + 1; im[m & op(m, 1, 2)] = ij + 1; im[m & ~op(m, 1, 2)] = ij


def aanloop(f):
    """de eerste kristallen en sneeuw van de film, `f` stappen in de lus, zodat stand 1 zonder sprong begint"""
    def st(im, ij, k_, au, rg, lucht): sneeuwstreep(im, f, au, lucht); vlucht(im, f, 'a', ij, au, k_, lucht)
    return st


# beeld: (barst, gat, licht van buiten, donker, vuur (beeld, waai), extra)
def beeld(naam, barst=0, open_=0, gl=0., m=0., vuur=(0, 0), stukken=()):
    """een los beeld; m = hoe ver de zaal van lamplicht (0) naar het licht van buiten (1) is"""
    s, z, _ = I.bouw(naam, 1, barst, open_, gl=gl, f=0, kris=False, stukken=[_lucht] * bool(open_) + [haard(*vuur)] + list(stukken))
    mix = lambda a, b: tuple(int(round(p + (q - p) * m)) for p, q in zip(a, b)); n = len(z['kleur']); s.kleur = [((255, 0, 255),) * 3] + [(mix(k[0], k[1]),) * 3 for k in z['kleur'][1:]] + s.kleur[n:]
    s.helling = [(y,) + (mix(a, b),) * 3 for y, a, b in HELLING]; s.schaduw = [mix((150, 190, 226), (24, 40, 96))] * 3; s.kringen = []
    if not open_: s.paletten[3] = paletten(z['c'])[3]                              # nog geen noorderlicht: dan is er ruimte voor ijs, hout en groen samen
    return s


def _lucht(im, ij, k_, au, rg, lucht):
    q = hemel(au, 0); im[lucht] = q[lucht]


R1, R2 = (2, (0, 2, 3, 5, 6, 8, 9)), (5, (1, 4, 6, 9))
def finale_ice_2_b1(): return beeld('finale_ice_2_b1', vuur=(0, 0), stukken=[barst(17)])
def finale_ice_2_b2(): return beeld('finale_ice_2_b2', vuur=(1, 0), stukken=[barst(38, 9, 5, (), 1.6)])
def finale_ice_2_b3(): return beeld('finale_ice_2_b3', vuur=(2, 0), stukken=[barst(66, 26, 16, (R1,), 2.5), gruis(.25, 4)])
def finale_ice_2_b4(): return beeld('finale_ice_2_b4', gl=.12, m=.08, vuur=(3, .1), stukken=[barst(130, 52, 40, (R1, R2), 5), gruis(.8, 6)])
def finale_ice_2_b5(): return beeld('finale_ice_2_b5', 0, 14, .2, .18, (4, .25), [barst(240, 90, 70, (R2,)), gruis(1.3, 6), scherven(6, 1.05, .5, 2, 26)])
def finale_ice_2_b6(): return beeld('finale_ice_2_b6', 0, 999, .5, .35, (5, .7), [I.lichtstoot, scherven(13, 1.08, .35, 0), storm(.35, .8)])
def finale_ice_2_b7(): return beeld('finale_ice_2_b7', 0, 999, .8, .65, (0, 1.2), [vallen(.45), scherven(33, 1.35, .7, 2), storm(.62)])
def finale_ice_2_b8(): return beeld('finale_ice_2_b8', 0, 999, 1., .9, (0, 2), [vallen(.85), scherven(57, 1.75, 1.05, 7), storm(.85)])
def finale_ice_2_b9(): return beeld('finale_ice_2_b9', 0, 999, 1., 1., (0, 2), [hoop, wolkje, aanloop(12), scherven(88, 2.1, 1.4, 16), storm(1.08, .9)])
def finale_ice_2_b10(): return beeld('finale_ice_2_b10', 0, 999, 1., 1., (0, 2), [hoop, aanloop(14), storm(1.34, .6)])


SCENES = [finale_ice_2_1, finale_ice_2_1b, finale_ice_2_b1, finale_ice_2_b2, finale_ice_2_b3, finale_ice_2_b4, finale_ice_2_b5, finale_ice_2_b6, finale_ice_2_b7, finale_ice_2_b8, finale_ice_2_b9, finale_ice_2_b10]


# (beeld, beeldjes, schudden, flits 0-12): voorstel voor FINALES in tools/grounded/gevechtsachtergronden.py; b6 = de wand breekt open en de laatste Pokemon verschijnt
TEMPO = [('b1', 9, 1, 0), ('b2', 8, 1, 0), ('b3', 8, 2, 0), ('b4', 9, 2, 0), ('b5', 9, 3, 0), ('b6', 8, 5, 6), ('b7', 8, 4, 0), ('b8', 9, 3, 0), ('b9', 10, 2, 0), ('b10', 12, 1, 0)]


def lees(n): return Image.open(f'{HIER}/beeld/{n}_dag.png').convert('RGB')


def film(n, t, _c={}):
    """beeld n op beeldje t, met zijn films en deeltjes, uit data/ (zoals de galerij en de game)"""
    import json, base64
    if n not in _c:
        d = json.load(open(f'{HIER}/data/{n}.json')); kl = np.array(d['kleur'][0], np.uint8); g = np.array(d['verloop'][0], np.uint8)
        def k(b, y, w): a = np.frombuffer(base64.b64decode(b), np.uint8).reshape(-1, w); c = kl[a]; m = a == 0; c[m] = np.repeat(g[y:y + len(a)][:, None], w, 1)[m]; return c
        _c[n] = k(d['img'][:], 0, 256)[:112], [dict(f, b=[k(b, f['vak'][1], f['vak'][2]) for b in f['beelden']['0']]) for f in d['films']], d['deeltjes']
    im, films, (vx, vy, soort, aantal, kl) = _c[n]; im = im.copy()
    for f in films: k = f['volgorde'][(t // f['tempo']) % len(f['volgorde'])]; x, y, b, h = f['vak']; im[y:y + h, x:x + b] = f['b'][k]
    im = Image.fromarray(im[:, :240]); d = ImageDraw.Draw(im); vorm = ([(2, 1, 2, 1), (1, 2, 4, 2), (2, 4, 2, 1)], None, [(1, 2, 3, 1), (2, 1, 1, 3)])[soort] if aantal else ()
    for i in range(aantal):
        e = i % 4 * 2; s = vy + (e if vy > 0 else -e); y = (((i * 53 % 112) * 16 + t * s) % 1920 >> 4) - 8; x = ((i * 61 * 16 + t * vx) >> 4 & 255) - 12 + round(np.sin((i * 37 + t & 255) * np.pi / 128) * 6)
        for a, b, w, h in ([(2, 2, 2, 2)] if i & 1 else vorm):
            if y <= 104: d.rectangle((x + a, y + b, x + a + w - 1, y + b + h - 1), fill=tuple(kl[0]))
    return im


def main():
    from PIL import ImageFont
    from finale_fire import gevecht, sprite
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); wit = (240, 244, 250)
    # vel 1: de kristallen, huidig naast nieuw, op 4x
    v = Image.new('RGB', (3 * 968, 2 * 480 + 4 * 236), (20, 24, 40)); d = ImageDraw.Draw(v)
    for i, (n, tekst, st, tp) in enumerate((('finale_ice_1', 'HUIDIG', 8, 9), ('finale_ice_2_1', 'NIEUW A (gekozen): een vlaag van vier, van rechtsachter naar linksvoor', 16, 6), ('finale_ice_2_1b', 'NIEUW B: drie grotere', 16, 6))):
        a = lees(n); v.paste(a.resize((960, 448), 0), (i * 968, 28)); d.text((i * 968 + 4, 4), tekst, wit, ft); v.paste(gevecht(a, 'charizard', 'tyranitar').resize((960, 448), 0), (i * 968, 508)); d.text((i * 968 + 4, 484), 'in het gevechtsscherm', wit, ft)
        for k in range(8): x, y = i * 968 + k % 2 * 482, 960 + 24 + k // 2 * 226; v.paste(film(n, k * st // 8 * tp).crop((0, 0, 240, 112)).resize((478, 223), 0), (x, y))
        d.text((i * 968 + 4, 962), 'de film: acht momenten uit een lus (van links naar rechts, dan omlaag)', wit, ft)
    v.save(HIER + '/vel_ice_kristallen.png')
    # vel 2: de hele finale
    nm = ['gym_ice'] + ['finale_ice_2_' + n for n, *_ in TEMPO] + ['finale_ice_2_1']; v = Image.new('RGB', (4 * 728, 3 * 368 + 364), (20, 24, 40)); d = ImageDraw.Draw(v); t = 0
    for k, n in enumerate(nm):
        x, y = k % 4 * 728 + 4, k // 4 * 368; bd = dict((a, b) for a, b, *_ in TEMPO).get(n[13:]); lb = 'gym_ice (de zaal vooraf)' if not k else 'finale_ice_2_1 (stand met film)' if not bd else f"{n[11:]}: beeldje {t} tot {t + bd}" + (' = DE WAND BREEKT, Pokemon verschijnt' if n.endswith('b6') else ''); t += bd or 0
        d.text((x, y + 4), lb, wit, ft); v.paste(lees(n).resize((720, 336), 0), (x, y + 28))
    for k, (n, a, b) in enumerate((('finale_ice_2_b6', 'charizard', 'tyranitar'), ('finale_ice_2_b7', 'sandygast', 'growlithe'), ('finale_ice_2_1', 'charizard', 'tyranitar'), ('finale_ice_2_1', 'sandygast', 'growlithe'))): v.paste(gevecht(lees(n), a, b).resize((720, 336), 0), (k * 728 + 4, 1104 + 24)); d.text((k * 728 + 4, 1106), n + ' in het gevechtsscherm', wit, ft)
    v.save(HIER + '/vel_finale_ice_2.png')
    if len(sys.argv) < 2: return
    foe, ik = sprite('charizard', 'anim_front.png'), sprite('tyranitar', 'back.png'); voet = foe.getbbox()[3]; uit = []
    def zet(im, groei=0., schud=0, licht=0.):
        a = np.asarray(im).astype(float); a = np.roll(a, schud, 1); a = a + (255 - a) * licht; c = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(c)
        if groei > 0: w = max(4, int(64 * min(1, groei))); f = foe.resize((w, w), 0); c.paste(f, (176 - w // 2, 73 - voet * w // 64), f)
        c.paste(ik, (32, 50), ik)
        for x0, y0, x1, y1 in ((0, 15, 116, 36), (128, 77, 240, 102)): d.rectangle((x0, y0, x1, y1), (40, 44, 56), (230, 230, 230))
        uit.append(c.resize((720, 336), 0))
    for t in range(0, 60, 3): zet(film('gym_ice', t))
    b0 = 0
    for n, bd, sc, fl in TEMPO:                                                  # elk beeldje van de game telt; de gif neemt er steeds een van de drie (50 ms)
        for t in range(b0, b0 + bd):
            if t % 3 == 0: zet(lees('finale_ice_2_' + n), (t - 41) / 9, (sc if t // 3 % 2 else -sc) * 1 if sc > 1 else 0, fl / 16 * max(0, 1 - (t - b0) / 7))
        b0 += bd
    for t in range(0, 4 * 96, 3): zet(film('finale_ice_2_1', t), 1)
    uit[0].save(sys.argv[1], save_all=True, append_images=uit[1:], duration=50, loop=0)


if __name__ == '__main__': main()
