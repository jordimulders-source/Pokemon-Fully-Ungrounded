"""Ronde 6, groep finale_fire: de zaal van Ignacio (Fire) gaat los bij zijn laatste Pokemon (docs/concept/GYM_FINALES.md).
Alle vuren zakken weg, aan de twee randen van het scherm zakken stenen schijven met een Arcanine-kop aan kettingen omlaag, en dan spuwen de koppen in stoten vlammen: vlammen, pauze, weer vlammen, korte pauze.
De koppen zijn van Jordi (bron/arcanine_kop_*.png). De zaal zelf komt uit gym.fire3; dit bestand voegt koppen en vuur toe. De versie met hele beelden staat in finale_fire_oud.py.
Gebruik: python3 bouw.py finale_fire     daarna python3 finale_fire.py = vel_finale_fire.png"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
import gym as G
from gym import W, H, L, FOE, ME, xx, yy, KX, naarscherm, op, schoon, schijf, podium3, vuur

N = 6
PLEK = (-12, 18)                                                                  # linkerbovenhoek van de linkerkop (55x58); de rechterkop is het spiegelbeeld
TINT = [(76, 59, 40), (145, 103, 57), (194, 145, 78), (230, 183, 105), (246, 211, 139), (243, 122, 33), (159, 66, 26)]      # donkere lijn, vier keer goud, oranje, keel: de kleuren van de bron, bijna gelijke tinten samen


def groepen(q):
    """samenhangende vlakken van een tint"""
    h, w = q.shape; zien = q < 0; uit = []
    for y in range(h):
        for x in range(w):
            if zien[y, x]: continue
            st, g = [(y, x)], []; zien[y, x] = True
            while st:
                a, b = st.pop(); g.append((a, b))
                for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)) + (((a + 1, b + 1), (a - 1, b - 1), (a + 1, b - 1), (a - 1, b + 1)) if q[y, x] == 0 else ()):
                    if 0 <= c < h and 0 <= d < w and not zien[c, d] and q[c, d] == q[y, x]: zien[c, d] = True; st.append((c, d))
            uit.append(g)
    return uit


def kop(soort='dicht', rust=True, _c={}):
    """de Arcanine-kop van Jordi (bron/), kijkt naar rechts, op zijn eigen raster. rust = kleine streepjes en losse pixels in de vacht gaan op in het vlak eromheen; omtrek, oor, oog, neus en bek blijven precies gelijk"""
    if (soort, rust) in _c: return _c[soort, rust]
    a = np.array(Image.open(os.path.join(HIER, 'bron/arcanine_kop_%s.png' % soort)).convert('RGBA')).astype(int); q = ((a[..., None, :3] - np.array(TINT)) ** 2).sum(-1).argmin(-1); q[a[..., 3] == 0] = -1
    if rust:
        h, w = q.shape; y, x = np.mgrid[0:h, 0:w]; vast = (x > 12) & (x < 29) & (y > 11) & (y < 27) | (x > 31) & (x < 43) & (y > 19) & (y < 30) | (x > 42) & (y > 25) & (y < 42) | (x > 30) & (y > 32) & (y < 51); buiten = np.pad(q, 1, constant_values=-1); buiten = np.minimum.reduce([buiten[:-2, 1:-1], buiten[2:, 1:-1], buiten[1:-1, :-2], buiten[1:-1, 2:]]) < 0
        for grens in (3, 6, 10, 14):
            for g in groepen(q):
                k = q[g[0]]
                if len(g) > (grens if k else min(grens, 7)) or k > 4 or any(vast[c] or (k == 0 and buiten[c]) for c in g): continue
                r = [q[c, d] for a_, b in g for c, d in ((a_ + 1, b), (a_ - 1, b), (a_, b + 1), (a_, b - 1)) if 0 <= c < h and 0 <= d < w and q[c, d] not in (-1, k, 5, 6)]
                goud = [v for v in r if v > 0] or r
                if goud:
                    n = max(sorted(set(goud)), key=goud.count)
                    for c in g: q[c] = n
    _c[soort, rust] = q; return q


def koppen(im, q, zak=0, soort='dicht', oog=0, gloed=0, vuurkeel=0, rust=True, plek=None):
    """twee stenen schijven aan kettingen, met op elke schijf een kop; zak = hoeveel lijnen ze nog te hoog hangen. Geeft het masker en de plek van de bek per kant.
    oog 0 = donker, 1 = gloeit, 2 = fel; vuurkeel 1 = gloed in de keel, 2 = vol vuur; gloed 1-2 = vuurlicht op de kant van de bek"""
    k_, cl, st, vu, ar = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'ar')); b = kop(soort, rust); h, w = b.shape; y, x = np.mgrid[0:h, 0:w]; vol = np.zeros((H, W), bool); bek = {}
    kl = b + ar; oogvak = (x > 32) & (x < 42) & (y > 19) & (y < 29); keel = (x > 34) & (x < 47) & (y > 32) & (y < 47)
    if soort == 'dicht':
        binnen = (x > 33) & (x < 40) & (y > 20) & (y < 28) & (y > (x - 33) * .55 + 20.5) & (y < 27 + (x > 35)); d = binnen & np.isin(b, (2, 3, 4)); kl[d] = ar + 1 if not oog else vu + 1
        if oog: kl[d & (x > 36)] = vu + 2
    else:
        kl[oogvak & (b >= 5)] = vu + 1 if oog < 2 else vu + 2; kl[oogvak & (b == 3) & (x > 35) & (y > 21) & (y < 28)] = vu + 3
        if vuurkeel: kl[keel & (b == 5)] = vu + (2 if vuurkeel < 2 else 3); kl[keel & (b == 6)] = vu + (1 if vuurkeel < 2 else 2)
    if gloed:                                                                     # vuurlicht: rond de bek een tint lichter, en een warme rand waar het hoofd naar het vuur kijkt
        af = np.hypot((x - 45) / .7, y - 41); vak = (x > 28) & (y > 13) & (y < 54); g = (b >= 1) & (b <= 3) & (af < (15, 22)[gloed - 1]) & ~oogvak & vak; kl[g] += 1; leeg = np.pad(b < 0, 2, constant_values=True); naar = leeg[2:-2, 4:] | leeg[4:, 3:-1] & (x > 30)
        rnd = (b >= 1) & (b <= 4) & naar & vak; kl[rnd] = vu + 2; kl[rnd & (af < 20) & (gloed > 1)] = vu + 3
    for kant in (-1, 1):
        px, py = PLEK if plek is None else plek[kant]; y0 = py - zak; X = KX[xx] if kant < 0 else 239 - KX[xx]; cx, cy = px + 21, y0 + 31; vrij = X < 120
        f = lambda r, ddx=0, ddy=0: np.hypot(X + .5 - cx - ddx, (yy + .5 - cy - ddy)) < r
        sch = vrij & f(33, 5, 5) & ~f(33); sch &= (yy < 56); im[sch & (im == L)] = cl + 4                                                    # slagschaduw op wand en vloer
        for a, n in ((cl, 5), (st, 4)): im[sch & (im >= a) & (im < a + n)] = np.minimum(im + 2, a + n - 1)[sch & (im >= a) & (im < a + n)]
        ch = vrij & (np.abs(X - cx - 6) < 3) & (yy < cy - 30); fz = (yy - (cy - 30)) % 7; sm = np.abs(X - cx - 6); im[ch] = np.where((fz < 5) & (sm < 3), k_, im)[ch]; s_ = ch & (fz < 4) & (sm < 2); im[s_] = cl + 2; im[s_ & (sm < 1) & (fz > 0) & (fz < 3)] = k_; tus = ch & (fz >= 4) & (sm < 1); im[tus] = cl + 3
        sf = vrij & f(33); im[sf] = k_; im[vrij & f(32)] = cl + 2; im[vrij & f(32) & ~f(32, .9, 1.4)] = cl + 1; im[vrij & f(32) & ~f(32, -1., -1.4)] = cl + 3; im[vrij & f(28)] = cl + 4; im[vrij & f(27)] = cl + 3
        hk = np.arctan2(yy + .5 - cy, X + .5 - cx); rd = np.hypot(X + .5 - cx, yy + .5 - cy); im[vrij & (rd > 28) & (rd < 32) & (np.abs((hk * 9 / np.pi) % 1 - .5) < .055)] = cl + 4                       # voegen: de rand bestaat uit stenen
        X0 = X - px; Y0 = yy - y0; in_ = vrij & (X0 >= 0) & (X0 < w) & (Y0 >= 0) & (Y0 < h); T_ = np.full((H, W), -1); C_ = np.zeros((H, W), int); T_[in_] = b[Y0[in_], X0[in_]]; C_[in_] = kl[Y0[in_], X0[in_]]; m = T_ >= 0
        sk = np.zeros_like(m); sk[3:, :] |= m[:-3, :]; sk &= vrij & f(31.5) & ~m; im[sk] = cl + 4                                              # schaduw van de kop op de schijf
        im[m] = C_[m]; vol |= sf | m | ch; bek[kant] = (px + 42 if kant < 0 else 239 - px - 42, y0 + 41)
    return vol, bek


def zaal(tijd=0, _c={}):
    """de zaal zonder platforms en zonder vuur, een keer doorgerekend; in de donkere zaal (tijd 1) staat de cactus links vooraan er niet, want daar hangt de linkerkop"""
    if tijd not in _c:
        echt = G.kleurin
        def zonder(s, D, *a, **k): D[:] = [d for d in D if d.groep not in (656, 666)]; return echt(s, D, *a, **k)
        try:
            if tijd: G.kleurin = zonder
            s, info, D, q = G.fire3()
        finally: G.kleurin = echt
        ar = s.k(*[TINT] * 2, [(0, 0, 0)] * 7); _c[tijd] = dict(s=s, info=info, D=D, q=dict(q, ar=ar), img=s.img.copy(), kleur=list(s.kleur), helling=list(s.helling))
    return _c[tijd]


def nieuw(naam, tijd):
    """lege scene met de kleuren van de zaal bij dag (0) of bij zijn laatste Pokemon (1), voor alle tijden gelijk"""
    z = zaal(tijd); s = G.Scene(naam); s.kleur = [(c[tijd],) * 3 for c in z['kleur']]; s.helling = [(h[0],) + (h[1 + tijd],) * 3 for h in z['helling']]; s.schaduw = [[(206, 150, 104), (92, 34, 48)][tijd]] * 3; s.img = z['img'].copy()
    s.zacht = False; s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s, z['q'], z['info'], z['D']


def masker(info, D, q):
    """oven, ovenmond en schoorsteen, net als in gym_fire_2"""
    idn = info['idn']; X_, Y_, Z_ = info['p']; rr = np.hypot(X_ - q['cx'], Z_ - q['cz']); iov = next(i for i, d in enumerate(D) if d.groep == 620); ih = [i for i, d in enumerate(D) if d.groep == 623]; mx = q['mx']
    ovn = np.isin(idn, [i for i, d in enumerate(D) if d.groep in (620, 621, 622, 623)]); holte = np.isin(idn, [iov, 0] + ih) & (np.abs(X_ - mx) < 1.6) & (rr < 3.75) & (yy > 40) & (yy < 68)
    sx, sy = naarscherm(q['cx'], 5.8, q['cz']); rand_ = ~((idn == iov) & (yy > sy + 1) & (yy < sy + 40)); return idn, iov, ih, rr, ovn, holte, (sx, sy), rand_


# ---------------------------------------------------------------- vuur dat stroomt
NIETS = -9.


def tong(P, t0, t1, zij, w, fase, los=False):
    """een likkende vlam langs de lijn P (pixels vanaf de bek): van t0 tot de punt t1; zij = hoe ver hij van de lijn afdrijft; los = losgekomen, dus ook van achteren rond"""
    s_ = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(max(t0, 0), t1, 26); v = np.linspace(0, 1, 26); r_ = np.gradient(P, axis=0); r_ /= np.hypot(*r_.T)[:, None]
    kr = zij * (q / 62.) ** 1.25 + (3.4 if los else 2.6) * v ** 1.2 * np.sin((5.6 if los else 4.4) * v - fase); x, y, nx, ny = (np.interp(q, s_, a) for a in (P[:, 0], P[:, 1], -r_[:, 1], r_[:, 0])); x, y = x + nx * kr, y + ny * kr
    br = w * (np.clip((v + .02) / .22, 0, 1) ** .5 if los else np.clip(.42 + v * 2.2, 0, 1)) * np.clip((1 - v) / (.78 if los else .62), 0, 1) ** (1.05 if los else .85)
    d2 = np.sqrt((xx[..., None] + .5 - x) ** 2 + (yy[..., None] + .5 - y) ** 2); u = d2 / np.maximum(br, .05); i = u.argmin(-1); u = u.min(-1); warm = np.full((H, W), NIETS); m = (u < 1) & (d2.min(-1) < br[i]); koel = np.interp(q, [0, 40, 95], [.55, .22, -.18])[i] - .22 * v[i]; warm[m] = ((1 - u) * 1.2 + koel)[m]; return warm


def vlammen(bek, stand, groot=1.):
    """een stoot vuur uit beide bekken, in negen standen: 0-1 smeulen, 2 vat vlam, 3 groeit, 4-6 volle vlammen, 7 laat los, 8 dooft. Geeft warmtevelden"""
    if not stand: return []
    uit = []; g = groot
    for kant in (-1, 1):
        x, y = bek[kant]; k = -kant; lijn = [(-4, -1), (8, -1), (26, -3), (48, -9), (70, -15), (96, -19), (130, -24)] if kant < 0 else [(-4, -1), (8, -2), (20, -8), (33, -20), (44, -34), (56, -46), (76, -62)]
        P = np.array(G.glad([(x + k * a, y + b) for a, b in lijn], 16), float); T_ = lambda *a, **b: uit.append(tong(P, *a, **b)); z = 1 if kant < 0 else -1; f = {4: 0, 5: 1, 6: 2}.get(stand, 0) * 2 * np.pi / 3 + (0 if kant < 0 else 1.6)
        if stand in (1, 8): T_(0, 13, (-6 if stand == 1 else 5) * z, 2.6, stand)      # nasmeulen: een klein vlammetje in de bek
        if stand == 2: T_(0, 26 * g, -5 * z, 4.2, .4); T_(0, 18 * g, 14 * z, 3.4, 1.5)
        elif stand == 3: T_(0, 54 * g, -7 * z, 6.4, .8); T_(0, 42 * g, 9 * z, 5.2, 2.); T_(0, 34 * g, -17 * z, 4.4, 3.)
        elif 4 <= stand < 7:
            for n, (l, zij, w) in enumerate(((78, -2, 7.4), (66, -14, 6.4), (62, 10, 6.2), (44, -23, 5.), (40, 18, 4.6))): T_(0, l * g * (1 + .15 * np.sin(f + n * 2.4)), zij * z, w * (1 + .10 * np.sin(f + n * 1.9 + 1)) * (.55 + .45 * g), f + n * 1.3)
            for n, (l, zij, w) in enumerate(((84, -11, 2.8), (76, 5, 2.4))): a = ((f / (2 * np.pi) + n * .5) % 1); T_((l - 6 + 22 * a) * g, (l + 9 + 24 * a) * g, zij * z, w * (1.15 - .75 * a) * g, n + f, los=True)
        elif stand == 7:
            for l0, l1, zij, w in ((40, 80, -3, 8.4), (24, 50, -15, 6.2), (30, 56, 13, 5.8), (58, 78, -20, 4.0), (88, 104, -8, 3.4)): 
                T_(l0 * g, l1 * g, zij * z, w * (.6 + .4 * g), l0 * .3, los=True)
                if w > 4: d = (l1 - l0) * g; T_(l0 * g + 1, l0 * g + d * .74, (zij + 1.15 * w) * z, w * .74, l0 * .3 + 1.4, los=True); T_(l0 * g + 2, l0 * g + d * .60, (zij - 1.15 * w) * z, w * .70, l0 * .3 + 2.6, los=True)   # een gerafelde pluk, geen druppel
        elif stand == 8:
            for l0, l1, zij, w in ((66, 86, -5, 4.4), (50, 64, -19, 3.2), (50, 62, 13, 3.0)): T_(l0 * g, l1 * g, zij * z, w, l0 * .3 + 1, los=True)
    return uit


def smeul(im, bek, stand, q):
    """in de pauze: vonken met een staartje die uit de bek opstijgen"""
    if stand not in (0, 1, 8): return
    h = {8: 0, 1: 1, 0: 2}[stand]; l = []
    for kant in (-1, 1):
        x, y = bek[kant]; k = -kant; l += [(x + k * a, y + b, k * dx, dy, fs) for a, b, dx, dy, fs in ((10, -1, 12, -16, 0.), (14, 1, 18, -9, .35), (12, 0, 7, -22, .65))]
    vonken(im, l, h / 3, q['vu'])


def stook(im, velden, vu, waar=None):
    """zet samengevoegde warmtevelden om in vier vlakke tinten van rood naar bijna wit"""
    w = np.max(velden, 0); a = np.sort(np.array(velden), 0); w = np.where((len(velden) > 1) and (a[-2] > NIETS), w + .22, w) if len(velden) > 1 else w; m = w > NIETS
    if waar is not None: m &= waar
    lg = np.full((H, W), -1); lg[m] = ((w > .26).astype(int) + (w > .64) + (w > 1.12))[m]; schoon(lg, m, 6, 3); im[m] = vu + lg[m]


def vonken(im, lijst, u, vu):
    """vonken met een staart in de richting waarin ze vliegen; ze doven onderweg: (x, y, dx, dy, fase)"""
    for x, y, dx, dy, fs in lijst:
        v = (u + fs) % 1; l = np.hypot(dx, dy); n = 5 if v < .7 else 3; X_, Y_ = x + dx * v, y + dy * v
        for i in range(n - 1, -1, -1):
            a, b = int(round(X_ - dx / l * i)), int(round(Y_ - dy / l * i)); k = (3 if v < .7 else 2) if i < 2 else 2 if i < 3 else 1
            for c in ((0, 1) if i < 2 and v < .7 else (0,)):
                a_, b_ = (a + c, b) if abs(dy) > abs(dx) else (a, b + c)
                if 0 <= b_ < H and 0 <= a_ < 240: im[b_, a_] = vu + k


# ---------------------------------------------------------------- opbouw van een beeld
def bouw(naam, tijd=1, zak=None, soort='dicht', oog=0, keel=0, vonk=(), vf=0, vuren='laag', vlam=None, groot=1., gloed=0, f=0, los=True, rust=True, plek=None):
    """zak = hoeveel lijnen de koppen nog te hoog hangen (None = geen koppen); vlam = stand van de stoot vuur (zie vlammen), of een lijst voor de film; groot = maat van de vlammen; gloed = hoe ver het licht van de vuurboog reikt"""
    s, q, info, D = nieuw(naam, tijd); im = s.img; k_, cl, st, vu, vl = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'vl')); idn, iov, ih, rr, ovn, holte, (chx, chy), rand_ = masker(info, D, q); mx, cz = q['mx'], q['cz']; X_ = info['p'][0]
    if tijd:                                                                       # de vuurschalen in de roodbruine tinten van de zaal: het ijzer heeft in het donker geen eigen palet meer
        for a_, b_ in ((0, st), (1, cl + 3), (2, st + 3)): im[im == q['ij'] + a_] = b_
    mond = holte.copy(); im[holte & (im == k_) & ((yy > 60) | (yy > 51) & (X_ > mx - .5))] = st + 3; im[holte & (idn == 0)] = st + 2; vloer = (idn == 0) & ~ovn
    # licht: de wanden een stap donkerder, behalve waar de vuurboog ze raakt
    if tijd:
        def stap(m, d):
            b = im.copy()
            for k, n in ((cl, 5), (st, 4), (q['ta'], 3), (q['gr'], 3)):
                for i in range(n): im[m & (b == k + i)] = k + int(np.clip(i + d, 0, n - 1))
        g = ((KX[xx] - 150) / 88.) ** 2 + ((yy - 6) / 40.) ** 2 + .10 * np.sin(KX[xx] * .11) * np.sin(yy * .13); wand = (idn > 0) & ~ovn & (yy < 70)
        stap(wand & (g > (-1., .55, 1.)[gloed]), 1); stap(ovn & (KX[xx] > 40) & (yy < 40), 1 if gloed < 2 else 0)
        if gloed: fl = ((KX[xx] - 150) / 100.) ** 2 + ((yy - 62) / (16., 30.)[gloed - 1]) ** 2; im[vloer & (fl < 1) & (im == L)] = cl + 2; im[vloer & (fl < 1) & (im == cl + 3)] = cl + 3
    schaalk = lambda s, f_, X, Y: schaal(s, f_, X, Y, cl, st); podium3(s, FOE, schaalk, [cl + i for i in range(5)], cl + 3 if not tijd else cl + 4, 3); podium3(s, ME, schaalk, [cl + i for i in range(5)], cl + 3 if not tijd else cl + 4, 5)
    podia = np.zeros((H, W), bool)
    for p in (FOE, ME):
        a = schijf(p)
        for k in range(7): podia |= (np.concatenate([np.full((k, W), 9.), a[:-k]]) if k else a) < 1
    vol = np.zeros((H, W), bool); bek = {}
    v4 = [vu, vu + 1, vu + 2, vu + 3]; mxs, mys = naarscherm(mx, .3, cz - 2.6); basis = im.copy(); beelden = []
    for f_, v_ in ([(n % N, a) for n, a in enumerate(vlam)] if los else [(f, vlam)]):
        im = basis.copy(); hg = dict(laag=(6, 3.5, 0), gewoon=(17.5, 11, 0), hoog=(23, 17, 10), woest=(24, 30, 14))[vuren]
        vuur(im, mxs, round(mys), 11.5 if hg[0] > 9 else 7, hg[0], v4, f_, N, mond, 0, False, .72); schoon(im, holte, 5, 2)
        if hg[2]: vuur(im, chx, round(chy) + 1, 14, hg[2], v4, (f_ + 3) % N, N, rand_, 2.2, False)
        for i, (x, y, q_) in enumerate(q['korven']):
            m = vuur(im, x, round(y) + 1, (.80 if hg[1] > 5 else .5) * q_ * (1.12 if hg[1] > 20 else 1), hg[1] * (1, .9)[i], v4, (f_ + 2 * i) % N, N, None, 1.3 * i + 1, False, (.85, 1.)[i])
            if i == 0:                                                              # een gewone kern: een rustige druppel onderin de vlam
                a_, h_ = (.80 if hg[1] > 5 else .5) * q_, hg[1]; im[m & (im == vu + 3)] = vu + 2; g = np.where(m, im - vu, -1); schoon(g, m, 9, 4); im[m] = vu + g[m]; v = np.clip((y - 1 - yy) / (h_ * .44), 0, 1); u = 2 * np.pi * f_ / N; w_ = a_ * .50 * (1 - v) ** .55 * np.minimum(1, .55 + v * 3); geel = im == vu + 2; im[geel & op(geel, 1, 0) & op(geel, -1, 0) & op(geel, 0, -1) & (yy <= y - 1) & (v < 1) & (np.abs(KX[xx] - x - v * a_ * .22 * np.sin(u - 2 * v)) < w_ * (1 + .1 * np.sin(u)))] = vu + 3
        aan = v_ is not None and 2 <= v_ < 8                                        # spuwen: oog en keel fel, vuurlicht op de kop; in de pauze gloeien ze na
        if zak is not None:                                                        # de koppen hangen voor de zaal: het vuur van oven en schalen blijft erachter
            voor = basis.copy(); vol, bek = koppen(voor, q, zak, soort, 2 if aan else oog, 0 if v_ is None else 2 if 2 < v_ < 7 else 1 if v_ in (2, 7) else 0, 2 if aan else keel, rust, plek); im[vol] = voor[vol]; sch = ~vol & (voor != basis) & (im == basis); im[sch] = voor[sch]; basis2 = im.copy()
        vl_ = vlammen(bek, v_, groot) if v_ is not None else []
        if vl_:
            stook(im, vl_, vu)
            for kant in (-1, 1):                                                     # het vuur komt uit de keel: bovenkaak, tanden en onderkaak blijven ervoor
                b = kop(soort, rust); X = (KX[xx] if kant < 0 else 239 - KX[xx]) - (bek[-1][0] - 42); Y = yy - (bek[-1][1] - 41); in_ = (X >= 0) & (X < 55) & (Y >= 0) & (Y < 58); m = np.zeros((H, W), bool); m[in_] = b[Y[in_], X[in_]] >= 0; mondv = (X > 34) & (X < 46) & (Y > 33) & (Y < 46) & in_; kl_ = np.zeros((H, W), int); kl_[in_] = b[Y[in_], X[in_]]; m &= ~(mondv & np.isin(kl_, (5, 6))); im[m] = basis2[m]
        if v_ is not None: smeul(im, bek, v_, q)
        vonken(im, vonk, vf, vu)
        beelden.append(im)
    s.img = beelden[0].copy(); return s, q, beelden, podia, vol


def schaal(s, f, X, Y, cl, st):
    """bovenkant van het platform, precies als in gym_fire_2"""
    s.img[f < .90] = cl + 2; bin_ = f < .84; s.img[bin_] = cl + 1; diep = bin_ & op(~bin_, 0, 2); s.img[diep] = cl + 2; s.img[bin_ & op(~bin_, 0, 1)] = cl + 3
    h = np.arctan2(Y, X); rb = (f < .74) & (f >= .50); s.img[rb] = st + 1; t = (h / (2 * np.pi) * 28) % 1; m = rb & (np.abs(t - .5) * 2 < (f - .50) / .24); s.img[m] = cl; s.img[(f < .50) & (f >= .45)] = st + 2; s.img[(f < .74) & op(f >= .74, 0, 1)] = st + 2


def paletten(q, tijd):
    k_, cl, st, vu, vl, ar, gr, ta, lu, ij = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'vl', 'ar', 'gr', 'ta', 'lu', 'ij'))
    if not tijd: return [[k_] + [cl + i for i in range(1, 5)] + [gr, gr + 1, gr + 2] + [st + i for i in range(4)] + [lu, lu + 1], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [vu + i for i in range(4)], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [ta, ta + 1, ta + 2, vl], [k_, ij, ij + 1, ij + 2, st, st + 1, vu, vu + 1, vu + 2, vu + 3, cl + 1, cl + 3, vl, cl + 2]]
    return [[k_] + [cl + i for i in range(1, 5)] + [gr, gr + 1, gr + 2] + [st + i for i in range(4)] + [lu, lu + 1], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [vu + i for i in range(4)], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [ta, ta + 1, ta + 2, vu], [k_] + [ar + i for i in range(5)] + [ar + 6] + [vu + i for i in range(4)] + [cl + 2, cl + 3, cl + 4]]


def los_beeld(naam, tijd, *a, **k):
    s, q, *_ = bouw(naam, tijd, *a, los=False, **k); s.paletten = paletten(q, tijd); return s


STIL = [(108, 88, 4, -34, .3), (104, 86, -3, -30, .7), (232, 88, -6, -30, .5)]
ZUIG = [(62, 44, -22, 11, .2), (56, 66, -18, -4, .5), (74, 52, -26, 6, .55), (50, 40, -12, 14, .75), (190, 38, 14, 16, .2), (182, 60, 20, 0, .5), (170, 46, 26, 9, .55), (196, 70, 8, -8, .75), (106, 92, 6, -40, .3), (230, 92, -10, -40, .35)]
SPAT = [(70, 46, 40, -20, .3), (96, 44, 34, 26, .5), (84, 50, 44, 8, .7), (60, 58, 30, 24, .5), (112, 38, 24, -26, .4), (174, 32, -26, -22, .3), (160, 20, -30, 8, .5), (186, 48, -30, 14, .6), (168, 40, -36, 24, .4), (150, 12, -18, 22, .6), (107, 96, -6, -30, .5), (107, 96, 8, -44, .6), (232, 96, -8, -36, .6)]


# In het gevecht: b3 (7), b5 (7), b6 (6), b7 (12), b8 (14 beeldjes), dan valt b7 op beeldje 20, als de bal opengaat. b1, b2 en b4 zijn reserve voor een langere aanloop
def finale_fire_b1(): return los_beeld('finale_fire_b1', 0, vuren='hoog')
def finale_fire_b2(): return los_beeld('finale_fire_b2', 1, 42, vonk=STIL)
def finale_fire_b3(): return los_beeld('finale_fire_b3', 1, 18, vonk=STIL, f=2, vf=.3)
def finale_fire_b4(): return los_beeld('finale_fire_b4', 1, 0, f=4)
def finale_fire_b5(): return los_beeld('finale_fire_b5', 1, 0, oog=1, f=1)
def finale_fire_b6(): return los_beeld('finale_fire_b6', 1, 0, 'open', 1, 1, vuren='gewoon', vlam=2, groot=.8, gloed=1, vonk=ZUIG)
def finale_fire_b7(): return los_beeld('finale_fire_b7', 1, 0, 'open', 1, 1, vuren='woest', vlam=5, groot=1.4, gloed=2, f=0, vonk=SPAT)
def finale_fire_b8(): return los_beeld('finale_fire_b8', 1, 0, 'open', 1, 1, vuren='woest', vlam=7, groot=1.35, gloed=2, f=3, vonk=SPAT, vf=.24)


# ritme van de stand: vlammen, pauze, weer vlammen, korte pauze. De getallen zijn de standen van vlammen(); 16 stappen van MAAT beeldjes
MAAT = 9
RITME = [2, 3, 4, 5, 6, 7, 8, 1, 0, 1, 2, 4, 6, 7, 8, 0]
START = 7 * MAAT                                                                   # na de barst begint de stand in de pauze


def finale_fire_1():
    s, q, b, podia, _ = bouw('finale_fire_1', 1, 0, 'open', 1, 1, vuren='woest', vlam=range(9), gloed=1); s.paletten = paletten(q, 1)
    for v in VAKKEN: s.film(v, b, MAAT, RITME, fase=START)
    for v in ((88, 72, 32, 24), (216, 72, 24, 32), (48, 0, 56, 16)): s.film(v, b[:N], 8)                       # schalen en schoorsteen branden gewoon door
    s.deeltjes = (5, -11, 2, 12, [(255, 214, 84), (255, 136, 40), (226, 56, 44)]); return s
VAKKEN = ((16, 32, 56, 40), (72, 16, 56, 56), (128, 0, 48, 72), (176, 0, 48, 72))


SCENES = [finale_fire_b1, finale_fire_b2, finale_fire_b3, finale_fire_b4, finale_fire_b5, finale_fire_b6, finale_fire_b7, finale_fire_b8, finale_fire_1]


def sprite(naam, bestand):
    m = os.path.join(HIER, '../../../../graphics/pokemon', naam); a = np.array(Image.open(os.path.join(m, bestand)))[:64, :64]; p = np.array([[int(v) for v in l.split()] for l in open(os.path.join(m, 'normal.pal')).read().split('\n')[3:19]], np.uint8)
    return Image.fromarray(np.dstack([p[a], ((a != 0) * 255).astype(np.uint8)]))


def gevecht(im, voor, rug):
    """het gevechtsscherm: tegenstander, eigen Pokemon en de twee balken"""
    a, b = sprite(voor, 'anim_front.png'), sprite(rug, 'back.png'); im = im.copy(); im.paste(a, (144, 73 - a.getbbox()[3]), a); im.paste(b, (32, 50), b); d = ImageDraw.Draw(im)
    for v in ((0, 15, 116, 36), (128, 77, 240, 102)): d.rectangle(v, fill=(40, 44, 56), outline=(230, 230, 230))
    return im


def main():
    """vel: alle beelden met hun rol, het gevechtsscherm in vuur en pauze, en de negen standen van de vuurfilm"""
    lab = ['b1 oven laait op (reserve)', 'b2 koppen zakken in beeld (reserve)', 'b3 zaal donker, koppen zakken: 7 beeldjes', 'b4 koppen hangen, ogen donker (reserve)', 'b5 ogen gaan gloeien: 7 beeldjes', 'b6 bek open, vat vlam: 6 beeldjes', 'b7 HET MOMENT (beeldje 20): grote stoot, 12 beeldjes', 'b8 vlammen laten los: 14 beeldjes', 'stand 1 (film), begint in de pauze']
    def rgb(s, im):
        a = np.array(s.kleur)[:, 0][im]; m = im == 0; a[m] = s.verloop(0)[np.nonzero(m)[0]]; return Image.fromarray(a[:, :240].astype(np.uint8))
    y1 = 3 * 246; y2 = y1 + 2 * 356; v = Image.new('RGB', (1464, y2 + 20 + 3 * 186), (24, 20, 28)); d = ImageDraw.Draw(v); kl = (255, 226, 150)
    for i, f in enumerate(SCENES):
        s = f(); v.paste(rgb(s, s.img).resize((480, 224), 0), (i % 3 * 488 + 4, i // 3 * 246 + 18)); d.text((i % 3 * 488 + 6, i // 3 * 246 + 4), lab[i], fill=kl)
    s, _, b, _, _ = bouw('x', 1, 0, 'open', 1, 1, vuren='woest', vlam=range(9), gloed=1); b7 = finale_fire_b7()
    for i, (n, im, wie) in enumerate((('b7, grote Pokemon', b7.img, ('charizard', 'tyranitar')), ('pauze', b[0], ('charizard', 'tyranitar')), ('vlammen, kleine Pokemon', b[4], ('sandygast', 'growlithe')), ('vlammen laten los', b[7], ('sandygast', 'growlithe')))):
        v.paste(gevecht(rgb(s, im), *wie).resize((720, 336), 0), (i % 2 * 732 + 6, y1 + 18 + i // 2 * 356)); d.text((i % 2 * 732 + 8, y1 + 4 + i // 2 * 356), n, fill=kl)
    d.text((6, y2 + 4), 'FILM: standen 0-8. Ritme per stap van %d beeldjes: %s  (vlammen, pauze, weer vlammen, korte pauze)' % (MAAT, ' '.join(map(str, RITME))), fill=(255, 255, 255))
    for i, im in enumerate(b): v.paste(rgb(s, im).crop((0, 0, 240, 82)).resize((480, 164), 0), (i % 3 * 488 + 4, y2 + 36 + i // 3 * 184)); d.text((i % 3 * 488 + 6, y2 + 22 + i // 3 * 184), 'stand %d' % i, fill=kl)
    v.save(os.path.join(HIER, 'vel_finale_fire.png'))


if __name__ == '__main__': main()
