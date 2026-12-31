"""Ronde 6, groep finale_fire_a: versie A van de zaal van Ignacio (Fire), door Jordi gekozen (31 dec: "ik neig naar A"), nu bewegend, met de finale als vuurzee.
Jordi: "de koppen mogen gelijkwaardig vuur afschieten, eigenlijk moet de hele arena veranderen in een soort vuurzee"; "het vuur spuwen mag vlammen zijn, en dan een pauze en dan weer vlammen en dan een korte pauze".
gym_fire_a = de rustige zaal; finale_fire_a_b1..b9 = de overgang (lava stroomt uit de oven over de vloer, de koppen zakken en worden wakker); finale_fire_a_1 = de stand.
Opbouw, platforms en koppen komen ongewijzigd uit gym_fire_3.py en finale_fire.py.
Gebruik: python3 bouw.py finale_fire_a     daarna python3 finale_fire_a.py [uit.gif] = vel_finale_fire_a.png en de film op echt tempo"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import finale_fire as F, gym_fire_3 as A
from gym_fire_3 import W, H, L, FOE, ME, xx, yy, KX, X, Y, op, schoon, podium3, tong, brand, boogvorm, draai, kr, omlijn, KOM, KRUIK, noise

PI2 = 2 * np.pi
R_ = lambda a, n: [*range(a, a + n)]
def glad01(v): v = np.clip(v, 0, 1); return v * v * (3 - 2 * v)
def rand_dicht(im):
    """de zestien kolommen naast het beeld zie je alleen bij schudden: spiegelbeeld van de rand, dan is er geen naad"""
    im[:, 240:248] = im[:, 239:231:-1]; im[:, 248:256] = im[:, 7::-1]; return im


# ---------------------------------------------------------------- een volle vlam
def vlam(x, y, w, h, p, fase=0., zij=(), slank=False):
    """een vlam als een volle druppel met een zwaaiende punt; p = 0..1 rond. zij = kleine tongen ernaast: (dx, breedte, hoogte, fase). Geeft per laag een masker, van rand naar hart"""
    lagen = []
    def druppel(x_, w_, h_, fs, b, l, zw):                                        # hoge vlammen lopen slanker en meer gebogen uit
        hh = h_ * (1 + .09 * np.sin(PI2 * p + fs)) * l; v = (y - Y) / hh; v_ = np.clip(v, 0, 1); br = np.interp(v_, [0, .12, .30, .5, .70, .87, 1], [.66, .92, 1., .88, .55, .24, .0] if not slank else [.80, .98, .96, .70, .42, .20, .0]) * w_ * b
        as_ = x_ + zw * (1.5 if slank else 1) * v_ ** 1.5 * np.sin(PI2 * p + fs - (4.4 if slank else 3.2) * v_); return (np.abs(X - as_) < br) & (v >= 0) & (v < 1)
    for b, l in ((1., 1.), (.70, .74), (.40, .46)):
        m = druppel(x, w, h, fase, b, l, w * .55)
        if b > .5:
            for dx, w2, h2, f2 in zij: m |= druppel(x + dx, w2, h2, fase + f2, b, l, w2 * .5)
        lagen.append(m)
    return lagen
def schilder(im, lagen, kleuren, waar=None):
    vol = lagen[0] if waar is None else lagen[0] & waar; lg = np.where(vol, 0, -1)
    for i, m in enumerate(lagen[1:], 1): lg[m & vol] = i
    schoon(lg, vol, 5, 3)
    for i, c in enumerate(kleuren):
        if c is not None: im[vol & (lg >= i)] = c


# ---------------------------------------------------------------- de rustige zaal
OVEN = (91, 62.4); SCHALEN = ((103, 101, .9, 1.), (233, 112, 1., .7))              # plek, maat en vlamhoogte zoals in versie A
def vuurschaal(im, q, x, y, g=1., vlam=1.):
    """dezelfde schaal op drie poten, nu rond: vier tinten die met de bolling meelopen, een dikke rand, een binnenkant en een slagschaduw"""
    k_, cl, st = q['k_'], q['cl'], q['st']; A.schaduw_op(im, (yy > 48) & (((X - x - 5 * g) / (12.5 * g)) ** 2 + ((Y - y + .8 * g) / (2.9 * g)) ** 2 < 1), q)
    for a, b in ((-1, 0), (1, 0), (.12, 2.2)):
        P = kr([(x + a * 5.2 * g, y - 8 * g), (x + a * 6.6 * g, y - 4 * g), (x + a * 8 * g, y + b * g)]); m = A.dichtbij(P) < 1.35 * g; omlijn(im, m, k_); im[m] = st + 3; im[m & (A.dichtbij(P + [-.5, 0]) < .8)] = cl + 4
    m, h, a, li, r = draai(x, y - 6.4 * g, [(2.4 * g, -.6 * g), (6.6 * g, .8 * g), (9.4 * g, 4.2 * g), (10.0 * g, 5.8 * g), (10.8 * g, 6. * g), (10.8 * g, 7.8 * g), (9 * g, 7.8 * g), (7 * g, 5.6 * g), (0, 5 * g)]); omlijn(im, m, k_)
    im[m] = np.array([cl + 3, cl + 4, st + 3, k_])[A.trap(li, (.78, .38, -.12))][m]; rnd = m & (h > 6 * g) & (r > 9.4 * g); im[rnd] = np.array([cl + 2, cl + 3, cl + 4])[A.trap(li, (.62, .15))][rnd]; im[m & (r < 9 * g) & (h > 4.9 * g)] = st + 2


def zaal_zonder_vuur(_c=[]):
    """gym_fire_3a met lege vuurmond en lege schalen; de losse krasjes op de kalk van de oven zijn weg"""
    if not _c:
        echt = {n: getattr(A, n) for n in ('brand', 'vuurschaal')}
        try: A.brand = lambda *a, **k: None; A.vuurschaal = vuurschaal; s = A.gym_fire_3a()
        finally:
            for n in echt: setattr(A, n, echt[n])
        q = kleurnummers(); cl = q['cl']; (m, h, a, li, r), cx, y0 = A.oven_a(); t = A.trap(li, (.90, .66, .34, .02)); vlak = m & (h > 1.4) & (h < 31) & ~boogvorm(cx + 15, y0 + 9, 17.5, 28); glad = cl + t; glad[(li < .10) & (a > 1.25)] = cl + 3; im = s.img; rand_ = im == q['k_']; im[vlak & ~rand_] = glad[vlak & ~rand_]; _c.append(s)
    return _c[0]
def kleurnummers():
    return A.rustig('x')[1]


def vuren(im, vu, p, groot=1.):
    x, y = OVEN; mond = boogvorm(91, 63, 10.5, 21) & (yy < 62)
    k = [vu, vu + 1, vu + 2]
    schilder(im, vlam(x, y, 6.2, 15.5 * min(groot, 1.25), p, 0., ((-5.2, 3.2, 8.5, 2.2), (4.6, 3.4, 9.5, 4.0))), k, mond)
    for i, (x, y, g, l) in enumerate(SCHALEN):
        v = y - 11.0 * g; schilder(im, vlam(x + .5, v, 5.8 * g, 18 * g * l * groot, p, 1.7 + 2 * i, ((-5.6 * g, 2.9 * g, 7.5 * g * l * groot, 2.4), (5.6 * g, 2.9 * g, 9 * g * l * groot, 4.2))), k, yy < v)


def gym_fire_a():
    b = zaal_zonder_vuur(); s = A.G.Scene('gym_fire_a'); s.kleur, s.helling, s.schaduw, s.zacht, s.banden, s.deeltjes, s.paletten = b.kleur, b.helling, b.schaduw, False, b.banden, b.deeltjes, b.paletten; q = kleurnummers(); l = []
    for i in range(8): im = b.img.copy(); vuren(im, q['vu'], i / 8); l.append(im)
    s.img = l[0].copy(); s.film((80, 40, 24, 24), l, 9)
    s.film((88, 64, 32, 32), l, 9, fase=22); s.film((216, 80, 24, 32), l, 9, fase=48); return s


# ---------------------------------------------------------------- de lavazee
# per rij: grondlijn, maat, en de golven met de hand geplaatst: (midden, halve breedte, hoogte, fase, omloop 1 of 2, zwaai opzij)
ZEE = [(52, 1.2, [(81, 14, 2.7, 2, 0, 0), (136, 13, 2.8, 1, 0, 0)]),
       (58, 1.9, [(117, 16, 5.0, 1.2, 0, 0)]),
       (63.5, 2.4, [(80, 21, 5.4, 4, 0, 0)]),
       (75, 3.3, [(52, 15, 6.0, 5.2, 0, 0), (106, 16, 8.4, .4, 1, 3)]),
       (86, 4.0, [(6, 14, 8.4, 1.2, 1, 2), (70, 27, 9.0, 2.6, 0, 0), (118, 14, 8.4, 5.6, 1, 3)]),
       (97, 4.7, [(18, 18, 11.4, 3.4, 1, 2), (100, 17, 11.0, 4.6, 1, 3), (180, 21, 8.0, 0, 0, 0)]),
       (110, 5.6, [(-3, 15, 9.4, 5, 1, 2), (72, 15, 6.4, 1, 0, 0), (123, 22, 11.4, 3.2, 1, 4), (166, 11, 6.0, .4, 0, 0), (206, 20, 9.4, 2.4, 1, 3), (243, 12, 6.0, 4.8, 1, 2)]),
       (119, 6, [(142, 14, 7.4, .4, 0, 0), (174, 15, 10.6, 5, 0, 0), (226, 18, 9.6, 3, 0, 0)])]
KOLX = KX + .5
def rust():
    """0 = volle gloed, 1 = rustig: achter de tegenstander en achter de eigen Pokemon"""
    v = lambda cx, cy, a, b: glad01((1.35 - np.sqrt(((X - cx) / a) ** 2 + ((Y - cy) / b) ** 2)) / .5); return np.maximum(v(176, 34, 40, 40), v(64, 86, 38, 42))
RUST = rust()


def zee(im, q, p_ver, p_voor, waar=None, zwel=1., vul=L, donker=None):
    """rijen golven van achter naar voor. Elke golf heeft een eigen breedte en hoogte en deint in zijn eigen maat; licht zit op de hoge kammen en dooft uit in de dalen, dus geen doorlopende strepen"""
    vu = q['vu']; dr = q['dr'] if donker is None else donker; waar = (yy >= 48) if waar is None else waar & (yy >= 48)
    for n, (y0, a, gv) in enumerate(ZEE):
        p = p_ver if y0 < 64 else p_voor; som = np.zeros(W)
        for c, w, h, fs, om_, zw in gv:
            hh = h * zwel * (1 + .20 * np.sin(PI2 * p * om_ + fs)); c_ = c + zw * np.cos(PI2 * p * om_ + fs); u = (KOLX - c_) / w; u = np.where(u > 0, u * 1.25, u * .86); som += (hh * np.exp(-np.abs(u) ** 1.9 * 1.1)) ** 2.4
        hoog = som ** (1 / 2.4); top_ = (y0 - hoog)[None]; d = Y - top_; m = (d >= 0) & waar; hg = np.clip(hoog / (a * 2.4), 0, 1.15)[None]; k = 1 - .50 * RUST; naar = np.tanh(-np.gradient(np.convolve(np.r_[hoog[-2:], hoog, hoog[:2]], np.ones(5) / 5, 'valid')) * 3.2)[None]; k = k * (1 - .32 * naar)      # naar < 0: flank naar het licht links
        im[m] = vul
        for c, gr in ((vu, a * (1.95 * hg - .12)), (vu + 1, a * (1.30 * hg - .24)), (vu + 2, a * (.88 * hg - .28) - .5 * RUST), (vu + 3, a * (.42 * hg - .27) - 2 * RUST)):
            if c == vul: continue
            im[m & (d < gr * k)] = c
        if a > 3:                                                                 # de flank van het licht af: rond aflopend, in twee tinten
            f = d / np.maximum(hoog, 1)[None]; lij = m & (im == vul) & (hg > .20) & (f < 1); im[lij & (naar > .10 + .62 * np.abs(f - .45))] = dr
            if a > 3.8 and vul == L: im[lij & (naar > .30 + .80 * np.abs(f - .50))] = q['lij']


# ---------------------------------------------------------------- de zaal als silhouet voor de vlammen
def zaalvuur(im, q, p):
    """de muur van versie A in het donker, met vlammen die achterlangs bewegen; achter de tegenstander blijven die laag en donker"""
    k_, st, vu, dr = (q[a] for a in ('k_', 'st', 'vu', 'dr'))
    for x in (24.5, 121, 162.5, 222): im[(np.abs(X - x - .4 * np.sin(Y / 9 + x)) < 3.6) & (yy < 50)] = dr + 1; im[(np.abs(X - x + 3.1 - .4 * np.sin(Y / 9 + x)) < .6) & (yy < 50) & (yy > 14)] = dr
    for cx, voet, b, h in ((141.5, 38, 13, 28), (192, 44, 23, 38)):
        m = boogvorm(cx, voet, b + 4, h + 4); bi = boogvorm(cx, voet, b, h); im[m] = dr + 1; im[bi] = dr if b > 20 else vu + 1; g = Y > voet - 12 + 2 * np.sin(X * .5)
        if b < 20: im[bi & g] = vu + 2
        im[m & ~bi & op(bi, 0, -1)] = vu if b < 20 else dr
    im[boogvorm(141.5, 38, 13, 28) & ((np.abs(X - 141.5) < 1.2) | (np.abs(Y - 24) < 1.2))] = dr + 1
    for x, y, v in ((179.5, 26, KOM(6.2, 6.5)), (193, 26, KRUIK(6., 12)), (206, 26, KOM(6, 6.5)), (179.5, 42, KRUIK(6.6, 12)), (193, 42, KRUIK(6.2, 13)), (206, 42, KRUIK(6.4, 12))): pm, ph, pa, pli, _ = draai(x, y, kr(v, 8)); on = -np.sin(pa) * .55 + (1 - ph / v[-1 if v[-1][1] > 9 else 3][1]) * .8; im[pm] = np.where(on > .72, st + 1, np.where(on > .34, st + 2, dr + 1))[pm]
    pl = boogvorm(192, 44, 23, 38) & (np.abs(Y - 27) < 1.6); im[pl] = dr + 1; im[pl & (Y > 27.6)] = st + 2; vb = (np.abs(X - 141.5) < 19.5) & (Y > 38) & (Y < 43); im[vb] = dr + 1; im[vb & (Y > 41)] = st + 1; im[vb & (Y < 39)] = st + 2
    for x, w, h, fs, zij, hel in ((127, 8, 32, 0., ((-8, 5, 17, 2.),), 1), (145, 7, 23, 2.2, ((8, 5, 13, 1.5),), 0), (171, 7, 21, 4., ((-9, 5, 12, 2.4),), 0), (190, 6, 18, 1.2, (), 0), (209, 8, 27, 3.1, ((-9, 5, 15, 1.),), 0)):
        l = vlam(x, 56, w, h, p if hel else 0, fs, zij, True); schilder(im, l, (vu, vu + 1, vu + 2) if hel else (dr, vu, None), yy < 57)


def oven_donker(im, q, p):
    k_, st, vu, dr = q['k_'], q['st'], q['vu'], q['dr']; (m, hh, a, li, r), cx, y0 = A.oven_a(); lig, sta, i, j = A.metsel(hh, a, r, 5.2, 9.); mx, my, b, h = cx + 15, y0 + 9, 10.5, 21
    n = np.sin(a) * .80 - .34 * np.cos(a) + .30 * (1 - hh / 30.); g = np.clip((n + .62) / 1.3, 0, 1) + .55 * np.clip((np.abs(np.sin(a)) - .80) / .2, 0, 1) * (np.sin(a) < 0)          # licht van de vlammen rechts en van de lava eronder; links een smalle weerschijn
    toon = np.array([st + 3, st + 2, dr, st + 1])[np.digitize(g, (.34, .62, .90))]; im[m] = toon[m]
    band = m & (hh > 31.2) & (hh < 41.6); im[band & (lig | sta)] = np.where(toon == st + 3, k_, np.where(toon == st + 2, st + 3, st + 2))[band & (lig | sta)]                               # de band baksteen op de schouder
    rnd = m & (op(~m, 1, 0) | op(~m, -1, 0)); im[rnd] = np.where(X > cx, vu, dr)[rnd]; im[rnd & (hh < 30) & (X > cx)] = vu + 1
    bu, bi = boogvorm(mx, my, b + 5, h + 5), boogvorm(mx, my, b, h); im[bu] = st + 3; rg = bu & ~bi; im[rg & boogvorm(mx, my, b + 2.6, h + 2.6)] = st + 1; vg = np.abs(((np.arctan2(my - h + b - Y, X - mx) / np.pi * 9) + .5) % 1 - .5) < .07; im[rg & vg & (Y < my - h + b)] = k_; im[rg & op(bi, 0, -1)] = vu + 1; im[bi] = vu; schilder(im, vlam(mx, my + 2, 8, 21, p, .5), (vu + 1, vu + 2, vu + 3), bi); omlijn(im, bu, k_, Y < my)
    kl = m & (r < 12.6) & (hh > 48); im[kl] = vu + 1; im[kl & (np.abs(X - cx) < 8)] = vu + 2


def platforms(s, q, gloei=True):
    cl, st, vu, k_ = q['cl'], q['st'], q['vu'], q['k_']; im = s.img; f = lambda s_, f_, X_, Y_: F.schaal(s_, f_, X_, Y_, cl, st); c = [cl + i for i in range(5)]
    for p_, sd in ((FOE, 3), (ME, 5)):
        voor = im.copy(); podium3(s, p_, f, c, k_, sd); sch = (im == k_) & (voor != k_); blok = (im != voor) & ~sch
        im[sch] = np.where(op(blok, 0, 1) | op(blok, 0, 2) | op(blok, 1, 0), vu + 2, vu + 1)[sch] if gloei else k_


# ---------------------------------------------------------------- het vuur uit de koppen
BEK = (30, 59)                                                                    # F.PLEK + de bek; de rechterkop is het spiegelbeeld (239 - x)
BAAN = [(-3, -1), (11, -3), (25, -6), (41, -11), (58, -16), (73, -20), (84, -29), (90, -40), (92, -52)]
# tongen van de straal: (plek op de baan, breedte, lijn vanaf die plek)
TONGEN = [(.17, 4.4, [(0, 0), (12, -9), (20, -16), (24, -27)], 0.), (.24, 5.8, [(0, 0), (15, -10), (26, -18), (30, -28), (27, -36)], 2.1), (.40, 6.6, [(0, 0), (14, -7), (25, -16), (29, -26), (26, -35)], 4.2), (.56, 5.6, [(0, 0), (12, -4), (20, -12), (24, -24)], .9),
          (.16, 4.8, [(0, 0), (14, -3), (25, -4), (34, -8)], 3.1), (.34, 5.0, [(0, 0), (13, -2), (25, -3), (34, -8)], 5.2), (.55, 4.8, [(0, 0), (12, -1), (21, -5), (27, -12)], 1.4)]
def straal(fase, lang=1., van=0., dik=1.):
    """een straal vlammen langs BAAN voor de linkerkop: een golvend lijf waar tongen uit slaan die met het vuur meebewegen; fase 0..1 stroomt door. van/lang = begin en eind als deel van de baan"""
    P = kr([(BEK[0] + a, BEK[1] + b) for a, b in BAAN], 12); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; T = s[-1]; r = np.gradient(P, axis=0); r /= np.hypot(*r.T)[:, None]
    def op_baan(t):
        t = np.asarray(t, float); x, y = np.interp(t * T, s, P[:, 0]), np.interp(t * T, s, P[:, 1]); nx, ny = np.interp(t * T, s, r[:, 1]), -np.interp(t * T, s, r[:, 0]); z = 2.2 * t * np.sin(PI2 * (1.6 * t - fase)); return np.stack([x + nx * z, y + ny * z], -1)
    uit = [tong(op_baan(np.linspace(van, lang, 9)), (9.2 if van < .02 else 8.) * dik * (.55 + .45 * lang), 'straal' if van < .02 else 'krul')]
    for b, w, lijn, fs in TONGEN:
        g = glad01((lang - b) / .30) * glad01((b + .22 - van) / .22) * dik
        if g < .25: continue
        t = PI2 * fase + fs; b_ = b + .05 * np.sin(t); o = op_baan([max(b_, van)])[0]; m = g * (1 + .16 * np.sin(t)); n = len(lijn) - 1
        uit.append(tong([(o[0] + x * m + 3.4 * (i / n) ** 1.4 * np.sin(t - 2.4 * i / n), o[1] + y * m + 2.2 * (i / n) * np.cos(t - 2.4 * i / n)) for i, (x, y) in enumerate(lijn)], w * g * (1 + .10 * np.cos(t)), 'krul'))
    return uit


def plukken(fase):
    """wat er na een stoot overblijft: losse vlammetjes die omhoog drijven en doven"""
    u = np.sin(PI2 * fase); return [tong([(120, 33 - u), (120, 26 - u), (120, 18 - u), (120, 9 - 2 * u)], 5.4 + .4 * u, 'vlam')]


def spuw(im, q, stand, fase, koppen=True):
    """beide koppen met een exact gespiegelde straal. stand: None = rust, 0 = smeulen, 1-2 = groeien, 3 = vol, 4 = laat los, 5 = laatste pluk"""
    vu = q['vu']; aan = stand in (1, 2, 3, 4, 6)
    zonder = im.copy(); vol, bek = F.koppen(im, q, 0, 'open', 2 if aan else 1, 2 if stand == 6 else 1, 2 if aan else 1); im[~vol] = zonder[~vol]; zonder = im.copy()
    if stand in (None, 0): return vol, None
    T = {1: lambda: straal(fase, .40, 0, .72), 2: lambda: straal(fase, .74, 0, .92), 3: lambda: straal(fase, 1.), 4: lambda: straal(fase, 1., .34, .92), 5: lambda: plukken(fase), 6: lambda: straal(fase, 1., 0, 1.22)}[stand]()
    if stand == 4: T.append(tong([(BEK[0] - 3, BEK[1] - 1), (BEK[0] + 7, BEK[1] - 3), (BEK[0] + 15, BEK[1] - 9)], 3.6, 'krul'))
    beeld = np.full((H, W), -1); brand(beeld, T, [0, 1, 2, 3], X < 120, ((1., 1.), (.70, .86), (.43, .66), (.18, .42)), .8); lg = beeld.copy(); schoon(lg, beeld >= 0, 7, 3); beeld = np.where(beeld >= 0, np.minimum(lg, 2) if stand == 5 else lg, -1)
    sp = np.full((H, W), -1); k = (KX[xx] >= 0) & (KX[xx] < 240); sp[k] = beeld[yy[k], 239 - KX[xx][k]]; al = np.maximum(beeld, sp); im[al >= 0] = vu + al[al >= 0]
    b = F.kop('open', True)
    for kant in (-1, 1):                                                           # het vuur komt uit de keel: kaken en tanden blijven ervoor
        X0 = (KX[xx] if kant < 0 else 239 - KX[xx]) - (BEK[0] - 42); Y0 = yy - (BEK[1] - 41); in_ = (X0 >= 0) & (X0 < 55) & (Y0 >= 0) & (Y0 < 58); t = np.full((H, W), -1); t[in_] = b[Y0[in_], X0[in_]]; m = (t >= 0) & ~((X0 > 34) & (X0 < 46) & (Y0 > 33) & (Y0 < 46) & np.isin(t, (5, 6))); im[m] = zonder[m]
    return vol, al >= 0


# ---------------------------------------------------------------- de vuurzee, een beeld
VOOR = ((134, 9, 30, 0., ((12, 6, 17, 2.),)), (235, 9, 27, 2.6, ((-12, 5, 14, 2.4),)), (1, 7, 22, 4.4, ()))
def heet(naam):
    s, q = A.heet(naam); A.hel(s, [(0, (40, 10, 38)), (24, (90, 18, 44)), (47, (140, 32, 42)), (48, (196, 56, 38)), (66, (184, 42, 38)), (88, (156, 28, 42)), (111, (128, 18, 44))]); q['lij'] = s.k(*[[(112, 20, 46)]] * 3); return s, q
def pal_heet(q):
    k_, cl, st, vu, dr, ar = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'dr', 'ar'))
    return [[k_, *R_(cl, 5), *R_(st, 4), *R_(vu, 4)], [k_, *R_(ar, 5), ar + 6, *R_(vu, 4), cl + 2, cl + 3, cl + 4], [k_, *R_(dr, 2), *R_(vu, 4), cl + 2, cl + 3, cl + 4, st + 1, st + 2, st + 3, q['lij']], [k_, *R_(dr, 2), *R_(vu, 4), *R_(cl, 5), st + 1, st + 3]]


def vuurzee(naam, p_ver=0., p_voor=0., stand=None, fase=0., zwel=1., voor=1.):
    s, q = heet(naam); im = s.img; vu = q['vu']; zaalvuur(im, q, p_ver); oven_donker(im, q, p_ver); zee(im, q, p_ver, p_voor, zwel=zwel); schoon(im, yy >= 48, 6, 2); platforms(s, q); vol, st_ = spuw(im, q, stand, fase)
    for x, w, h, fs, zij in VOOR: schilder(im, vlam(x, 113, w, h * voor, p_voor, fs, [(a, b, c * voor, d) for a, b, c, d in zij], True), (vu, vu + 1, vu + 2))
    rand_dicht(im); s.paletten = pal_heet(q); s.q = q; s.straal = st_; return s


# ---------------------------------------------------------------- de overgang
def kale_zaal(_c=[]):
    """de zaal zonder vuur, en welke pixels bij cactus, schalen en platforms horen"""
    if not _c:
        vol = zaal_zonder_vuur().img; echt = {n: getattr(A, n) for n in ('brand', 'cactus', 'vuurschaal', 'platforms')}
        try:
            for n in echt: setattr(A, n, lambda *a, **k: None)
            kaal = A.gym_fire_3a().img
        finally:
            for n in echt: setattr(A, n, echt[n])
        (m, *_), cx, y0 = A.oven_a(); _c.append((vol, kaal, vol != kaal, (m | boogvorm(cx + 15, y0 + 9, 16.5, 27)) | (np.abs(X - cx - 15) < 21) & (Y > 60) & (Y < 70) & (kaal != L) & (Y < 69.5)))
    return _c[0]


def lavafront(R, waar, boven=57):
    """hoe ver de lava uit de oven over de vloer is gelopen: een onregelmatige tong, en de vlammetjes op de rand (van achter naar voor)"""
    n = (noise((H, W), 24, 9) - .5) * 1.1 + (noise((H, W), 11, 10) - .5) * .35; dy = Y - 67; af = np.hypot((X - 91) / 1.55, np.where(dy < 0, -dy * 2.9, dy / .74)) * (1 + n * .55); g = ((af < R) & (yy >= boven) & waar).astype(int); schoon(g, yy >= 0, 16, 5); return (g > 0) & waar
def zoom(im, m, q, vloer):
    """gloeiende rand waar de lava de vloer raakt, met een donkere korst ervoor"""
    vu = q['vu']; b = m & (op(~m, 1, 0) | op(~m, -1, 0) | op(~m, 0, 1) | op(~m, 0, -1)); im[b & (yy > 52)] = vu + 2; im[op(m, 0, -1) & ~m & vloer & (yy > 52)] = q['st'] + 3; im[b & op(~m, 0, -1)] = vu + 1


def half(naam, t, zak, R, oog, vlammen, p):
    """b1-b3: de zaal van dag naar vuurlicht; t = hoe donker en rood, zak = hoe ver de koppen nog omhoog hangen, R = hoe ver de lava is"""
    b = zaal_zonder_vuur(); q = dict(kleurnummers()); vol, kaal, ding, oven = kale_zaal(); s = A.G.Scene(naam); s.zacht = False; s.banden = [(0, 0, 0)]; s.deeltjes = b.deeltjes; s.schaduw = [tuple(int(a + (c - a) * t) for a, c in zip((166, 110, 100), (120, 24, 40)))] * 3
    gloei = lambda c: tuple(int(np.clip(v * (1 - t) + t * w, 0, 255)) for v, w in zip(c, (c[0] * .66 + 22, c[1] * .36, c[2] * .36 + 14))); warm = A.heet('x'); warm = warm[0].kleur[warm[1]['vu']:warm[1]['vu'] + 4]; s.kleur = [((tuple(int(a + (c - a) * t) for a, c in zip(g, warm[i - q['vu']][0])) if q['vu'] <= i < q['vu'] + 4 else gloei(g)),) * 3 for i, (g, _, _) in enumerate(b.kleur)]; s.helling = [(h[0],) + (gloei(h[1]),) * 3 for h in b.helling]
    q['ar'] = s.k(*[F.TINT] * 3); cl, st, vu, wa, k_ = (q[a] for a in ('cl', 'st', 'vu', 'wa', 'k_')); lut = np.arange(256); f = q['fl'][1]
    for a, c in ((q['gr'], st + 1), (q['gr'] + 1, st + 2), (q['gr'] + 2, st + 3), (q['ta'], cl + 2), (q['ta'] + 1, cl + 3), (q['ta'] + 2, cl + 4), (q['lu'], st), (q['lu'] + 1, cl + 1), (f, cl + 3)): lut[a] = c
    im = lut[vol]; s.img = im; vloer = (yy >= 49) & ~ding & ~oven; m = lavafront(R, vloer)
    if m.any(): l = im.copy(); zee(l, q, p, p, zwel=.9, vul=vu, donker=st + 1); im[m] = l[m]; zoom(im, m, q, vloer)
    vuren(im, vu, p, vlammen); lekken(im, m, vu, p, R, vloer)
    F.koppen(im, q, zak, 'dicht', oog, 0, 0); rand_dicht(im)
    s.paletten = [[k_, *R_(cl, 5), *R_(st, 4), *R_(vu, 4)], [k_, *R_(cl, 5), *R_(wa, 4), st, st + 1, st + 2, st + 3], [k_, *R_(q['ar'], 5), q['ar'] + 6, *R_(vu, 4), cl + 2, cl + 3, cl + 4], [k_, *R_(cl + 1, 4), *R_(wa + 1, 3), *R_(st, 4), vu, vu + 1]]; return s


def lekken(im, m, vu, p, R, vloer):
    """vlammen op de rand van de lava"""
    rand_ = m & op(~m, 0, -1) | m & (op(~m, 1, 0) | op(~m, -1, 0)); pl = []
    for i, x in enumerate((22, 41, 58, 75, 92, 109, 126, 143, 160, 178, 200, 222)):
        y = np.nonzero(m[:, x] & rand_[:, x])[0]
        if len(y): pl.append((y[-1] + 1, x, i))
    for y, x, i in sorted(pl): h = (8 + 3.5 * np.sin(i * 2.4)) * (.6 + (y - 50) / 60); schilder(im, vlam(x, y, h * .36, h, p, i * 1.9), (vu, vu + 1, vu + 2), vloer | (yy < y - 3) & vloer)


def smelt(naam, R, p):
    """b4: de zaal is donker, de voegen gloeien, de lava heeft de vloer bijna op; de bekken gaan open"""
    s, q = heet(naam); im = s.img; vu, st, dr = q['vu'], q['st'], q['dr']; vol, kaal, ding, oven = kale_zaal(); r = kleurnummers(); zaalvuur(im, q, p); oven_donker(im, q, p); vloer = yy >= 49
    vl = np.full((H, W), st + 2); vl[(kaal == r['fl'][1]) | (kaal == r['fl'][2])] = vu; vl[op(vl == vu, 0, 1) & (vl != vu) & (yy > 70)] = st + 1; im[vloer] = vl[vloer]
    m = lavafront(R, vloer, 49); l = im.copy(); zee(l, q, p, p, zwel=.7); im[m] = l[m]; zoom(im, m, q, vloer); lekken(im, m, vu, p, R, vloer); platforms(s, q); spuw(im, q, None, 0); rand_dicht(im); s.paletten = pal_heet(q); return s


# (beeld, beeldjes, schudden, flits): voorstel voor FINALES; b7 valt op beeldje 42, als de Pokemon verschijnt
TEMPO = [('finale_fire_a_b1', 7, 1, 0), ('finale_fire_a_b2', 7, 1, 0), ('finale_fire_a_b3', 7, 2, 0), ('finale_fire_a_b4', 7, 2, 0), ('finale_fire_a_b5', 7, 2, 0), ('finale_fire_a_b6', 7, 3, 0), ('finale_fire_a_b7', 12, 4, 6), ('finale_fire_a_b8', 12, 2, 0), ('finale_fire_a_b9', 12, 1, 0)]
LANDING = (20, 0, 0)
MAAT, DEIN = 10, 14                                                               # beeldjes per stap: vuur, lavazee
VAK_VUUR, VAK_ZEE = (0, 0, 240, 64), (0, 64, 240, 48)
START = sum(t[1] for t in TEMPO)


def paar(naam, i, *beelden):
    """een beeld van de overgang met twee standen, zodat vuur en lava ook binnen het beeld doorlopen"""
    s = [vuurzee(naam, **b) for b in beelden]; d = -(-TEMPO[i][1] // 2); l = [x.img for x in s]
    l[1][64:] = l[0][64:]; s[0].film(VAK_VUUR, l, d)                               # de zee deint per beeld, het vuur twee keer zo vaak
    return s[0]
def fz(i, half_=0): return ((sum(t[1] for t in TEMPO[:i]) + half_ * TEMPO[i][1] / 2) / (8 * DEIN)) % 1


def finale_fire_a_b1(): return half('finale_fire_a_b1', .22, 40, 26, 0, 1.45, fz(0))
def finale_fire_a_b2(): return half('finale_fire_a_b2', .50, 15, 44, 0, 1.7, fz(1))
def finale_fire_a_b3(): return half('finale_fire_a_b3', .78, 0, 64, 1, 1.9, fz(2))
def finale_fire_a_b4(): return smelt('finale_fire_a_b4', 92, fz(3))
def finale_fire_a_b5(): return paar('finale_fire_a_b5', 4, dict(p_ver=fz(4), p_voor=fz(4), stand=0, zwel=.75, voor=.5), dict(p_ver=fz(4, 1), p_voor=fz(4, 1), stand=1, fase=.0, zwel=.85, voor=.7))
def finale_fire_a_b6(): return paar('finale_fire_a_b6', 5, dict(p_ver=fz(5), p_voor=fz(5), stand=1, fase=.2, zwel=.95, voor=.85), dict(p_ver=fz(5, 1), p_voor=fz(5, 1), stand=2, fase=.4, zwel=1.05, voor=1.))
def finale_fire_a_b7(): return paar('finale_fire_a_b7', 6, dict(p_ver=fz(6), p_voor=fz(6), stand=6, fase=.6, zwel=1.3, voor=1.5), dict(p_ver=fz(6, 1), p_voor=fz(6, 1), stand=6, fase=.85, zwel=1.3, voor=1.4))
def finale_fire_a_b8(): return paar('finale_fire_a_b8', 7, dict(p_ver=fz(7), p_voor=fz(7), stand=3, fase=.1, zwel=1.2, voor=1.2), dict(p_ver=fz(7, 1), p_voor=fz(7, 1), stand=3, fase=.35, zwel=1.1, voor=1.1))
def finale_fire_a_b9(): return paar('finale_fire_a_b9', 8, dict(p_ver=fz(8), p_voor=fz(8), stand=4, fase=.6, zwel=1.05), dict(p_ver=fz(8, 1), p_voor=fz(8, 1), stand=5, fase=.8))


# ---------------------------------------------------------------- de stand: vlammen, pauze, weer vlammen, korte pauze. Begint waar b9 ophoudt
RITME = [(0, 0), (0, 0), (0, 0), (1, .0), (2, .25), (3, .5), (3, .75), (3, 0.), (3, .25), (4, .5), (5, .75), (0, 0), (2, .25), (3, .5), (4, .75), (5, 0.)]
def finale_fire_a_1():
    ver0 = fz(8, 1) + .1; b = [vuurzee('finale_fire_a_1', (ver0 + i / 8) % 1, 0, st, fs) for i, (st, fs) in enumerate(RITME)]; z = [vuurzee('x', ver0 % 1, i / 8, *RITME[0]) for i in range(8)]
    s = b[0]; s.film(VAK_VUUR, [x.img for x in b], MAAT); s.film(VAK_ZEE, [x.img for x in z], DEIN, fase=START); return s


SCENES = [gym_fire_a] + [globals()['finale_fire_a_b%d' % i] for i in range(1, 10)] + [finale_fire_a_1]


# ---------------------------------------------------------------- vel en film
WIE = (('charizard', 'groudon'), ('groudon', 'charizard'), ('blaziken', 'typhlosion'))
def beeld_op(s, t):
    """het beeld van een ingepakte scene na t beeldjes, met de films op hun plek (zoals UpdateFilms)"""
    im = s.klaar.copy()
    for f in s.films: n = len(f['volgorde']) * f['tempo']; a = (t + f['fase']) % (n + f['wacht']); x, y, b, h = f['vak']; im[y:y + h, x:x + b] = f['uit'][0][f['volgorde'][a // f['tempo']] if a < n else 0]
    return im
def ingepakt(_c={}):
    if not _c:
        import gevechtsachtergronden as g; g.OUT = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'finale_fire_a_tegels')
        for f in SCENES: s = f(); s.klaar = np.asarray(g.inpakken(s)[0])[:H]; _c[s.naam] = s
    return _c
def in_gevecht(im, voor, rug, balk=True):
    a, b = F.sprite(voor, 'anim_front.png') if voor else None, F.sprite(rug, 'back.png'); im = im.copy(); d = ImageDraw.Draw(im)
    if a: im.paste(a, (144, 73 - a.getbbox()[3]), a)
    im.paste(b, (32, 50), b)
    for v in ((0, 15, 116, 36),) * bool(voor and balk) + ((128, 77, 240, 102),): d.rectangle(v, fill=(40, 44, 56), outline=(230, 230, 230))
    return im


def film(uit, wie=WIE[0]):
    """rustige zaal, de overgang en ruim twee rondes van de stand, op echt tempo (dertig beelden per seconde)"""
    S = ingepakt(); rij = [('gym_fire_a', 80, 0, 0)] + TEMPO + [('finale_fire_a_1', 2 * 16 * MAAT + 20, 0, 0)]; fr = []; T = -80
    for n, duur, schud, licht in rij:
        for t in range(duur):
            if T % 2 == 0:
                im = np.array(A.rgb(S[n], beeld_op(S[n], t))).astype(int); sch = max(schud - t // 4, 0) * (1 if T // 2 % 2 else -1); im = np.roll(im, sch, 1); w = max(licht - t // 2, 0); im = np.clip(im + (np.array([255, 236, 190]) - im) * w / 16, 0, 255).astype(np.uint8)
                p = Image.new('RGB', (240, 160), (40, 44, 56)); p.paste(in_gevecht(Image.fromarray(im), wie[0] if T >= 42 else None, wie[1], T >= 78), (0, 0)); ImageDraw.Draw(p).rectangle((2, 114, 237, 157), fill=(56, 72, 92), outline=(230, 230, 230)); fr.append(p.resize((720, 480), 0))
            T += 1
    pal = Image.new('RGB', (720, 480 * 4))
    for i, k in enumerate((5, 52, 64, len(fr) - 60)): pal.paste(fr[k], (0, 480 * i))
    pal = pal.quantize(255, dither=0); q = [f.quantize(palette=pal, dither=0) for f in fr]; q[0].save(uit, save_all=True, append_images=q[1:], duration=[(30, 30, 40)[i % 3] for i in range(len(q))], loop=0, optimize=False); print(uit, len(q), 'beelden')


def main():
    S = ingepakt(); ft, kp = (ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % b, n) for b, n in (('', 16), ('-Bold', 21))); B = 3 * 732 + 12; v = Image.new('RGB', (B, 12000), (24, 20, 28)); d = ImageDraw.Draw(v); y = 8
    def rij(titel, vakken, n=3):
        nonlocal y
        if titel: d.text((12, y), titel, (255, 226, 150), kp); y += 32
        br = (B - 12) // n
        for i, (l, im) in enumerate(vakken): j = i % n; d.text((12 + j * br, y), l, (235, 235, 235), ft); v.paste(im, (12 + j * br, y + 22)); y += (22 + im.height + 10) if j == n - 1 or i == len(vakken) - 1 else 0
    x3 = lambda im: im.resize((im.width * 3, im.height * 3), 0); beeld = lambda n, t=0: A.rgb(S[n], beeld_op(S[n], t)); st = 'finale_fire_a_1'; oud = lambda n: Image.open(os.path.join(HIER, 'beeld', n + '_dag.png')).convert('RGB')
    rij('Rustige zaal: gym_fire_a', [('versie A zoals je hem zag', x3(oud('gym_fire_3a'))), ('nu, met volle vlammen (film)', x3(beeld('gym_fire_a', 30))), ('in gevecht', x3(in_gevecht(beeld('gym_fire_a', 50), *WIE[0])))])
    lab = ('b1 lava loopt uit de oven, koppen zakken', 'b2 de lava loopt over de vloer', 'b3 koppen hangen, ogen gaan gloeien', 'b4 zaal donker, voegen gloeien, bekken open', 'b5 eerste vlammen', 'b6 beide stralen groeien', 'b7 HET MOMENT', 'b8 volle stralen', 'b9 vlammen laten los'); T = 0; l = []
    for (n, duur, *_), t in zip(TEMPO, lab): l.append(('%s: beeldje %d-%d' % (t, T, T + duur - 1), x3(beeld(n, duur - 2)))); T += duur
    rij('De overgang: %d beeldjes, met de landing van %d erbij %d' % (T, LANDING[0], T + LANDING[0]), l)
    rij('De stand in gevecht, met rode en oranje Pokémon', [('%s, %s' % (a, ' en '.join(w).title()), x3(in_gevecht(beeld(st, t), *w))) for w in WIE for a, t in (('vlammen', 65), ('laat los', 95), ('pauze', 5))])
    rij('De stand: zestien stappen van %d beeldjes (vlammen, pauze, weer vlammen, korte pauze); de zee deint apart, acht stappen van %d' % (MAAT, DEIN), [('stap %d' % i, beeld(st, i * MAAT).resize((480, 224), 0)) for i in range(16)], 4)
    for t, vak in (('8x: straal en kop', (30, 14, 120, 70)), ('8x: lavazee', (90, 60, 180, 112))): rij(t, [(n, im.crop(vak).resize((720, (vak[3] - vak[1]) * 8), 0)) for n, im in (('versie A', oud('finale_fire_3a')), ('nu', beeld(st, 65)), ('nu, later', beeld(st, 85)))])
    rij('Ernaast: goedgekeurde plekken', [(n, x3(oud(n))) for n in ('wolken_2', 'ijsgrot_2', 'spooktunnel_2')]); v.crop((0, 0, B, y)).save(os.path.join(HIER, 'vel_finale_fire_a.png'))
    if len(sys.argv) > 1: film(sys.argv[1])


if __name__ == '__main__': main()
