"""Ronde 6, groep finale_fire: de zaal van Ignacio (Fire) gaat los bij zijn laatste Pokemon (docs/concept/GYM_FINALES.md).
Alle vuren zakken weg, uit twee luiken in de vloer rijzen goudbronzen beelden van Arcanine op een stenen sokkel op, en dan spuwen ze samen een boog van vuur.
De zaal zelf (camera, oven, wanden, platforms) komt ongewijzigd uit gym.fire3; dit bestand voegt luiken, beelden en vuur toe.
Gebruik: python3 bouw.py finale_fire     daarna python3 finale_fire.py = vel_finale_fire.png"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw
import gym as G
from gym import W, H, L, FOE, ME, xx, yy, KX, naarscherm, op, schoon, schijf, podium3, vuur

SPRITE = os.path.join(HIER, '../../../../graphics/pokemon/arcanine/anim_front.png')
HOOG = 52                                                                         # hoogte van het beeld
BEELD = {-1: 82, 1: 207}                                                           # linkerrand op het scherm; -1 = links (gespiegeld, kijkt naar rechts), 1 = rechts
VOET = 51                                                                         # lijn waar de voorpoten op de plaat staan
N = 6


def vlak(*p):
    """veelhoek in de maten van de sprite; onder lijn 28 iets ingedrukt, zodat er een sokkel onder past"""
    im = Image.new('1', (64, HOOG)); ImageDraw.Draw(im).polygon([(x, y if y < 28 else round(28 + (y - 28) * .79)) for x, y in p], fill=1, outline=1); return np.array(im)


def schuif(m, dx, dy):
    r = np.zeros_like(m); h, w = m.shape; r[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = m[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]; return r


def brons(_c=[]):
    """Arcanine als gehakt beeld van goudbrons, kijkt naar links; houding en maten van de eigen sprite (bek open), maar opgebouwd uit grote vlakken.
    Elke pluk vacht heeft een lichtkant (naar het vuur), een schaduwkant en een groef eromheen.
    Geeft 0-2 vacht licht-donker, 3-5 lijf licht-donker, 6 omtrek, 7 oog, 8 keel, 9 tand, 10 streep, -1 leeg"""
    if _c: return _c[0]
    q = np.full((HOOG, 64), -1)
    def zet(m, basis, licht=2, schaduw=2, groef=5):
        rand_ = (schuif(m, 1, 0) | schuif(m, 0, 1) | schuif(m, 1, 1)) & ~m; q[rand_ & (q >= 0)] = groef; q[m] = basis + 1                  # groef alleen aan de schaduwkant
        q[m & ~schuif(m, -schaduw, -schaduw + 1)] = basis + 2; q[m & ~schuif(m, licht, licht - 1)] = basis
    pluk = lambda *p, **k: zet(vlak(*p), 0, **k); lijf = lambda *p, **k: zet(vlak(*p), 3, groef=10, **k)
    def streep(*p):
        m = vlak(*p) & (q >= 3) & (q <= 5); q[m] = 10
    # staart: drie zware plukken
    pluk((43, 14), (49, 15), (55, 20), (53, 22), (57, 26), (52, 27), (52, 31), (41, 28)); pluk((35, 28), (34, 14), (38, 7), (44, 4), (44, 10), (49, 14), (48, 23), (44, 31)); pluk((29, 27), (27, 20), (28, 13), (33, 7), (39, 2), (39, 9), (41, 14), (40, 23), (38, 30), (32, 30)), 
    # achterlijf met dij, achterpoot en strepen vanaf de rug
    lijf((34, 57), (34, 51), (38, 46), (45, 47), (45, 57)); lijf((21, 30), (25, 26), (37, 27), (43, 31), (46, 39), (46, 46), (42, 50), (35, 49), (30, 46), (21, 45), licht=3, schaduw=4)
    streep((28, 26), (30, 26), (30, 31), (25, 37), (27, 31)); streep((34, 26), (37, 27), (34, 35), (28, 42), (32, 34)); streep((41, 29), (43, 32), (39, 39), (31, 46), (37, 37)); streep((46, 38), (46, 43), (40, 46), (35, 48), (41, 42))
    pluk((42, 48), (44, 40), (50, 35), (50, 39), (55, 38), (52, 44), (53, 48), (47, 51))
    # voorpoten
    lijf((8, 38), (13, 38), (13, 46), (12, 50), (12, 57), (2, 57), (2, 53), (7, 49)); streep((13, 45), (13, 50), (7, 47))
    lijf((21, 38), (30, 38), (30, 50), (31, 58), (20, 58), (20, 54), (23, 51), licht=3); streep((31, 43), (31, 47), (22, 45)); streep((31, 50), (31, 53), (24, 51))
    # manen in lagen, de onderste eerst: borst, dan de kraag die naar achteren wijst
    pluk((15, 32), (24, 32), (25, 40), (21, 48), (17, 41)); pluk((6, 30), (20, 30), (19, 41), (15, 50), (12, 43), (8, 46), (6, 39), licht=5, schaduw=3)
    pluk((16, 25), (24, 24), (27, 30), (30, 36), (24, 36), (18, 33), licht=3); pluk((18, 14), (25, 14), (27, 20), (32, 24), (28, 25), (29, 29), (22, 27), (17, 24), licht=3, schaduw=3)
    # kop: ver oor, wang, dichtbij oor met lichte binnenkant, voorhoofd
    pluk((13, 17), (21, 18), (24, 25), (20, 25), (20, 31), (15, 28), (12, 25), licht=3)
    pluk((3, 14), (8, 13), (14, 14), (16, 20), (14, 24), (5, 24), (3, 20))
    m = vlak((9, 24), (20, 24), (20, 32), (12, 34), (9, 31)); q[m & (q < 0)] = 1; q[vlak((13, 24), (18, 24), (17, 30), (13, 32))] = 2
    # bek: kaak, keel, tanden, brede snuit met neus
    m = vlak((7, 28), (14, 28), (13, 33), (8, 33)); zet(m, 0, licht=1); q[schuif(m, 0, 1) & ~m] = 10; q[vlak((5, 25), (15, 24), (14, 27), (12, 29), (7, 29))] = 8; q[26:28, 6] = 9; q[26, 11] = 9; q[28, 9] = 9
    pluk((1, 20), (4, 17), (9, 18), (13, 21), (17, 22), (16, 25), (3, 25), (1, 23), licht=3, schaduw=1); q[25, 3:17] = 10; q[24, 15:18] = 10; q[20:22, 3:6] = 6; q[19, 2:7] = 0; q[20:23, 2] = 0
    # kuif: drie brede plukken
    pluk((13, 14), (14, 6), (21, 2), (20, 6), (28, 6), (24, 12), (16, 15)); pluk((4, 13), (3, 6), (6, 7), (7, 4), (10, 8), (9, 13), (5, 18)); pluk((6, 15), (6, 9), (10, 4), (13, 0), (15, 4), (18, 4), (16, 10), (14, 15), (12, 14), (9, 17), licht=4, schaduw=3)
    # het dichtbije oor ligt voor de kuif, met een lichte binnenkant
    lijf((15, 18), (16, 13), (19, 10), (24, 9), (25, 13), (22, 18), licht=1, schaduw=1); q[vlak((18, 16), (19, 13), (22, 12), (22, 14), (20, 16))] = 1
    lijf((0, 9), (3, 9), (5, 12), (4, 15), (1, 14), licht=1, schaduw=1)
    # donker masker om het oog, zoals op de sprite
    q[vlak((7, 19), (10, 16), (17, 14), (21, 17), (16, 20), (10, 21))] = 5; q[vlak((14, 18), (20, 18), (24, 14), (24, 16), (20, 20), (14, 20))] = 10
    for x, y in ((8, 18), (9, 17), (10, 17), (11, 16), (12, 16), (13, 15), (14, 15), (15, 14), (13, 18), (13, 17), (12, 19), (11, 19)): q[y, x] = 6
    for x, y in ((10, 18), (11, 18), (11, 17), (12, 17), (12, 18)): q[y, x] = 7
    for x in (5, 8, 24, 27, 38, 41): q[HOOG - 3:HOOG - 1, x] = np.where(q[HOOG - 3:HOOG - 1, x] >= 0, 10, -1)
    vol = q >= 0; b = np.pad(vol, 1); q[vol & ~(b[:-2, 1:-1] & b[2:, 1:-1] & b[1:-1, :-2] & b[1:-1, 2:])] = 6
    g = np.full((H, W), -1); g[:HOOG, :64] = q; m = (g >= 0) & (g < 3); schoon(g, m, 5, 3); q = np.where(m[:HOOG, :64], g[:HOOG, :64], q); _c.append(q); return q


def zaal(_c={}):
    """de zaal zonder platforms en zonder vuur, een keer doorgerekend"""
    if not _c:
        s, info, D, q = G.fire3(); br = s.k(*[[(255, 236, 164), (246, 194, 108), (200, 132, 72), (234, 146, 78), (196, 98, 56), (142, 62, 50)]] * 2, [(0, 0, 0)] * 6)                      # goudbrons: drie tinten vacht, drie tinten lijf
        _c.update(s=s, info=info, D=D, q=dict(q, br=br), img=s.img.copy(), kleur=list(s.kleur), helling=list(s.helling))
    return _c


def nieuw(naam, tijd):
    """lege scene met de kleuren van de zaal bij dag (0) of bij zijn laatste Pokemon (1), voor alle tijden gelijk"""
    z = zaal(); s = G.Scene(naam); s.kleur = [(c[tijd],) * 3 for c in z['kleur']]; s.helling = [(h[0],) + (h[1 + tijd],) * 3 for h in z['helling']]; s.schaduw = [[(206, 150, 104), (92, 34, 48)][tijd]] * 3; s.img = z['img'].copy()
    s.zacht = False; s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s, z['q'], z['info'], z['D']


def masker(info, D, q):
    """oven, ovenmond en schoorsteen, net als in gym_fire_2"""
    idn = info['idn']; X_, Y_, Z_ = info['p']; rr = np.hypot(X_ - q['cx'], Z_ - q['cz']); iov = next(i for i, d in enumerate(D) if d.groep == 620); ih = [i for i, d in enumerate(D) if d.groep == 623]; mx = q['mx']
    ovn = np.isin(idn, [i for i, d in enumerate(D) if d.groep in (620, 621, 622, 623)]); holte = np.isin(idn, [iov, 0] + ih) & (np.abs(X_ - mx) < 1.6) & (rr < 3.75) & (yy > 40) & (yy < 68)
    sx, sy = naarscherm(q['cx'], 5.8, q['cz']); rand_ = ~((idn == iov) & (yy > sy + 1) & (yy < sy + 40)); return idn, iov, ih, rr, ovn, holte, (sx, sy), rand_


# ---------------------------------------------------------------- vuur dat stroomt
zaag = lambda v: np.where(v % 1 < .72, (v % 1) / .72, (1 - v % 1) / .28)             # langzaam op, snel af: een tong die naar achteren likt
NIETS = -9.


def straal(pad_, w0, w1, lengte, f, seed=0):
    """vuurstraal langs een kromme lijn, als warmteveld: likkende tongen die met de stroom mee naar buiten schuiven"""
    P = np.array(G.glad(pad_, 24), float); seg = np.hypot(*np.diff(P, axis=0).T); s_ = np.r_[0, np.cumsum(seg)] / seg.sum(); r_ = np.gradient(P, axis=0); r_ /= np.hypot(*r_.T)[:, None]
    d2 = (xx[..., None] + .5 - P[:, 0]) ** 2 + (yy[..., None] + .5 - P[:, 1]) ** 2; i = d2.argmin(-1); dx, dy = xx + .5 - P[i, 0], yy + .5 - P[i, 1]; langs = dx * r_[i, 0] + dy * r_[i, 1]; dw = r_[i, 0] * dy - r_[i, 1] * dx; rand_ = (i == len(P) - 1) | (i == 0)
    t = s_[i] + np.where(rand_, langs, 0) / seg.sum(); d = np.where(rand_, np.abs(dw), np.sqrt(d2.min(-1))); z = dw > 0; u = f / N
    br = (w0 + (w1 - w0) * np.clip(t, 0, 1) ** .8) * (.46 + .62 * zaag(3 * t - u + seed + .31 * z + .02 * d) + .20 * zaag(6 * t - 2 * u + seed * 1.7 + .5 * z)); eind = lengte - .15 * zaag(d * .12 - u + z * .4)
    br = br * np.clip((eind - t) / .25, 0, 1) ** .6; m = (d < br) & (t > -.04) & (t < eind); warm = np.full((H, W), NIETS); q = 1 - d / np.maximum(br, .1); warm[m] = (q * 1.15 + .5 * (1 - np.clip(t / max(lengte, .1), 0, 1)) + .16 * np.sin(2 * np.pi * (3 * t - u) + seed * 6))[m]; return warm


def bal(x, y, rx, ry, f, seed=0, punten=9):
    """kolkende vuurmassa met tongen rondom, als warmteveld"""
    X_, Y_ = (xx + .5 - x) / rx, (yy + .5 - y) / ry; h = np.arctan2(Y_, X_) / (2 * np.pi); d = np.hypot(X_, Y_); u = f / N
    br = .66 + .34 * zaag(punten * h + d * .5 + u + seed) + .16 * zaag((punten + 4) * h - d * .6 - u + seed * 2); warm = np.full((H, W), NIETS); m = d < br; warm[m] = (1.35 * (1 - d / br) + .14 * np.sin(2 * np.pi * (4 * h + d * 1.2 - u) + seed))[m]; return warm


def dek(f, r=1., x0=142, x1=212):
    """vuur dat onder de bovenrand langs rolt: tongen die van beide kanten naar het midden schuiven en daar naar beneden slaan"""
    X = KX[xx] + .5; mid = 177.; a = (X - mid) / ((x1 - x0) / 2); u = f / N; v = np.abs(X - mid) / 13. + u; kr = .5 + .5 * np.sin(2 * np.pi * u)
    diep = r * (np.clip(1.25 - a * a * 1.2, 0, 1) * (7.5 + 6.5 * zaag(v + .035 * yy) + 2.5 * zaag(2 * v + .3 + .25 * (X > mid)))) ; warm = np.full((H, W), NIETS); m = yy < diep; warm[m] = (1.25 * (1 - yy / np.maximum(diep, .1)) + .16 * np.sin(2 * np.pi * v + yy * .5))[m]; return warm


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
def bouw(naam, tijd=1, luik=0, hoog=None, oog=0, vonk=(), vf=0, vuren='laag', jet=0, bol=None, gloed=0, f=0, los=True):
    """luik 0 = niets, 1 = naden, 2 = open; hoog = hoeveel lijnen het beeld nog onder de vloer zit (None = geen beeld); gloed = hoe ver het licht van de vuurboog reikt"""
    s, q, info, D = nieuw(naam, tijd); im = s.img; k_, cl, st, vu, vl, br = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'vl', 'br')); idn, iov, ih, rr, ovn, holte, (chx, chy), rand_ = masker(info, D, q); mx, cz = q['mx'], q['cz']; X_ = info['p'][0]
    if tijd:                                                                       # de vuurschalen in de roodbruine tinten van de zaal: het ijzer heeft in het donker geen eigen palet meer
        for a_, b_ in ((0, st), (1, cl + 3), (2, st + 3)): im[im == q['ij'] + a_] = b_
    mond = holte.copy(); im[holte & (im == k_) & ((yy > 60) | (yy > 51) & (X_ > mx - .5))] = st + 3; im[holte & (idn == 0)] = st + 2; vloer = (idn == 0) & ~ovn
    # licht: de wanden een stap donkerder, behalve waar de vuurboog ze raakt
    if tijd:
        def stap(m, d):
            b = im.copy()
            for k, n in ((cl, 5), (st, 4), (q['ta'], 3), (q['gr'], 3)):
                for i in range(n): im[m & (b == k + i)] = k + int(np.clip(i + d, 0, n - 1))
        g = ((KX[xx] - 177) / 74.) ** 2 + ((yy - 6) / 40.) ** 2 + .10 * np.sin(KX[xx] * .11) * np.sin(yy * .13); wand = (idn > 0) & ~ovn & (yy < 70)
        stap(wand & (g > (-1., .55, 1.)[gloed]), 1); stap(ovn & (KX[xx] > 40) & (yy < 40), 1 if gloed < 2 else 0)
        if gloed: fl = ((KX[xx] - 177) / 92.) ** 2 + ((yy - 62) / (16., 30.)[gloed - 1]) ** 2; im[vloer & (fl < 1) & (im == L)] = cl + 2; im[vloer & (fl < 1) & (im == cl + 3)] = cl + 3
    vrij = ~ovn; luiken = {}
    for kant in (-1, 1):
        mid = 119 if kant < 0 else 229; bz = 25; X = KX[xx]; sch = lambda y: 1 + (y - 57) * .012; rh = lambda y0, y1, b: (np.abs(X - mid) < b * sch(yy)) & (yy >= y0) & (yy < y1) & vrij; gat = rh(53, 62, bz); luiken[kant] = gat
        if luik: rnd = rh(52, 63, bz + 1) & ~gat; im[rnd] = k_ if luik > 1 else vu + 1
        if luik == 1:                                                              # het luik ligt nog dicht: licht perst zich door de naad
            im[rh(52, 53, bz + 1)] = vu + 2; mn = gat & (np.abs(X - mid) < 1); im[mn] = vu + 2; im[gat & (np.abs(X - mid - 1.5) < 1)] = k_; im[gat & ~mn & (yy < 55)] = cl + 1
        if luik > 1: im[gat] = st + 3; im[gat & (yy > 54)] = st + 1; im[gat & (yy > 56)] = vu + 0; im[gat & (yy > 58)] = vu + 1; im[gat & (yy > 60)] = vu + 2
    if hoog is not None:
        b = brons(); goud = np.array([br, br + 1, br + 2, br + 3, br + 4, br + 5, k_, (br, vu + 3, vu + 3)[oog], (k_, vu + 1, vu + 3)[oog], (br, vu + 2, vu + 3)[oog], cl + 4])
        vol = b >= 0; vuurkant = vol & (b < 3) & (~schuif(vol, 2, 0) | ~schuif(vol, 2, 1)); vuurkant[:, 24:] = False; vuurkant[42:] = False              # rand van kop en borst die naar het vuur kijkt
        kl = goud[b]
        if oog: kl[vuurkant] = vu + (2 if oog == 1 else 3)
        if gloed > 1: m2 = np.zeros_like(vol); m2[:40, :20] = True; kl[m2 & (b == 2)] = br + 1; kl[m2 & (b == 1) & ~vuurkant] = br
        for kant in (-1, 1):
            # sokkel: een stenen blok met een gat in de bovenkant, waar het beeld doorheen omhoogkomt
            mid = 119 if kant < 0 else 229; zak = 3 if hoog > 20 else 0; bo, vr = 45 + zak, 51 + zak; blok = (np.abs(X - mid) < 28) & (yy >= bo) & (yy < 68) & vrij; bov = blok & (yy < vr) & (np.abs(X - mid) < 25 + (yy - bo) * .5); blok &= bov | (yy >= vr)
            im[blok] = cl + 2; im[blok & (yy > vr + 7)] = cl + 3; im[bov] = br + 2; im[blok & (yy == vr)] = br + 1; im[blok & ~op(blok, 1, 0) | blok & ~op(blok, -1, 0) | blok & ~op(blok, 0, 1)] = k_
            if hoog: im[bov & (np.abs(X - mid) < 21) & (yy > bo + 1) & (yy < vr - 1)] = k_
            t, c = (b[:, ::-1], kl[:, ::-1]) if kant < 0 else (b, kl); T_ = np.full((H, W), -1); C_ = np.zeros((H, W), int); y0, x0 = VOET - HOOG + hoog, BEELD[kant]
            for y in range(HOOG):
                if 0 <= y + y0 < (vr - 1 if hoog else 53):
                    for x in range(64):
                        if 0 <= x + x0 < 240: T_[y + y0, x + x0] = t[y, x]; C_[y + y0, x + x0] = c[y, x]
            if hoog > 20: T_[KX[xx] < 112] = -1                                     # het puntje van de staart nog niet: dat leest als een lichtrand van de oven
            m = (T_ >= 0) & vrij
            if not hoog: im[bov & op(m, -kant * 2, -1) & ~m & (im == br + 2)] = cl + 3
            im[m] = C_[m]; luiken[kant] = luiken[kant] | blok
            luiken[kant] = luiken[kant] | m
    schaalk = lambda s, f_, X, Y: schaal(s, f_, X, Y, cl, st); podium3(s, FOE, schaalk, [cl + i for i in range(5)], cl + 3 if not tijd else cl + 4, 3); podium3(s, ME, schaalk, [cl + i for i in range(5)], cl + 3 if not tijd else cl + 4, 5)
    podia = np.zeros((H, W), bool)
    for p in (FOE, ME):
        a = schijf(p)
        for k in range(7): podia |= (np.concatenate([np.full((k, W), 9.), a[:-k]]) if k else a) < 1
    v4 = [vu, vu + 1, vu + 2, vu + 3]; mxs, mys = naarscherm(mx, .3, cz - 2.6); basis = im.copy(); beelden = []
    for f_ in (range(N) if los else [f]):
        im = basis.copy(); hg = dict(laag=(6, 3.5, 0), gewoon=(17.5, 11, 0), hoog=(23, 17, 10), woest=(24, 30, 14))[vuren]
        vuur(im, mxs, round(mys), 11.5 if hg[0] > 9 else 7, hg[0], v4, f_, N, mond, 0, False, .72); schoon(im, holte, 5, 2)
        if hg[2]: vuur(im, chx, round(chy) + 1, 14, hg[2], v4, (f_ + 3) % N, N, rand_, 2.2, False)
        for i, (x, y, q_) in enumerate(q['korven']):
            m = vuur(im, x, round(y) + 1, (.80 if hg[1] > 5 else .5) * q_ * (1.12 if hg[1] > 20 else 1), hg[1] * (1, .9)[i], v4, (f_ + 2 * i) % N, N, None, 1.3 * i + 1, False, (.85, 1.)[i])
            if i == 0:                                                              # een gewone kern: een rustige druppel onderin de vlam
                a_, h_ = (.80 if hg[1] > 5 else .5) * q_, hg[1]; im[m & (im == vu + 3)] = vu + 2; g = np.where(m, im - vu, -1); schoon(g, m, 9, 4); im[m] = vu + g[m]; v = np.clip((y - 1 - yy) / (h_ * .44), 0, 1); u = 2 * np.pi * f_ / N; w_ = a_ * .50 * (1 - v) ** .55 * np.minimum(1, .55 + v * 3); geel = im == vu + 2; im[geel & op(geel, 1, 0) & op(geel, -1, 0) & op(geel, 0, -1) & (yy <= y - 1) & (v < 1) & (np.abs(KX[xx] - x - v * a_ * .22 * np.sin(u - 2 * v)) < w_ * (1 + .1 * np.sin(u)))] = vu + 3
        vl_ = []; my = VOET - HOOG + 26
        if jet:
            for kant in (1, -1): sx = 212 if kant > 0 else 140; vl_.append(straal([(sx, my), (sx - kant * 6, my - 4), (sx - kant * 11, my - 10), (sx - kant * 17, my - 17), (sx - kant * 26, my - 23)], 3.4, 11., jet, f_, .13 if kant > 0 else .47))
        if bol: vl_.append(bal(177, 4, bol[0], bol[1], f_, .3))
        elif jet >= 1: vl_.append(dek(f_, 1.45))
        if vl_: stook(im, vl_, vu)
        vonken(im, vonk, vf, vu)
        beelden.append(im)
    s.img = beelden[0].copy(); return s, q, beelden, podia, luiken


def schaal(s, f, X, Y, cl, st):
    """bovenkant van het platform, precies als in gym_fire_2"""
    s.img[f < .90] = cl + 2; bin_ = f < .84; s.img[bin_] = cl + 1; diep = bin_ & op(~bin_, 0, 2); s.img[diep] = cl + 2; s.img[bin_ & op(~bin_, 0, 1)] = cl + 3
    h = np.arctan2(Y, X); rb = (f < .74) & (f >= .50); s.img[rb] = st + 1; t = (h / (2 * np.pi) * 28) % 1; m = rb & (np.abs(t - .5) * 2 < (f - .50) / .24); s.img[m] = cl; s.img[(f < .50) & (f >= .45)] = st + 2; s.img[(f < .74) & op(f >= .74, 0, 1)] = st + 2


def paletten(q, tijd):
    k_, cl, st, vu, vl, br, gr, ta, lu, ij = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'vl', 'br', 'gr', 'ta', 'lu', 'ij'))
    if not tijd: return [[k_] + [cl + i for i in range(1, 5)] + [gr, gr + 1, gr + 2] + [st + i for i in range(4)] + [lu, lu + 1], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [vu + i for i in range(4)], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [ta, ta + 1, ta + 2, vl], [k_, ij, ij + 1, ij + 2, st, st + 1, vu, vu + 1, vu + 2, vu + 3, cl + 1, cl + 3, vl, cl + 2]]
    return [[k_] + [cl + i for i in range(1, 5)] + [gr, gr + 1, gr + 2] + [st + i for i in range(4)] + [lu, lu + 1], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [vu + i for i in range(4)], [k_] + [cl + i for i in range(5)] + [st + i for i in range(4)] + [ta, ta + 1, ta + 2, vu], [k_] + [br + i for i in range(6)] + [vu + i for i in range(4)] + [cl + 2, cl + 3, cl + 4]]


def los_beeld(naam, tijd, *a, **k):
    s, q, *_ = bouw(naam, tijd, *a, los=False, **k); s.paletten = paletten(q, tijd); return s


GLOED_L = [(122, 52, 2, -20, .3), (117, 57, 3, -26, .7), (116, 50, 3, -26, .2), (140, 57, 4, -22, .5), (146, 50, 4, -22, .1), (214, 57, -4, -24, .4), (204, 57, -5, -18, .6), (232, 50, 5, -28, .2)]
ZUIG = [(158, 36, -14, -8, .1), (166, 22, -18, 2, .35), (154, 10, -10, 12, .3), (172, 40, -18, -12, .15), (194, 38, 14, -10, .2), (186, 20, 18, 3, .3), (199, 9, 10, 12, .35), (182, 32, 18, -6, .1), (106, 92, 14, -40, .3), (112, 80, 14, -40, .55), (230, 92, -10, -40, .35), (226, 84, -8, -40, .6)]
SPAT = [(177, 14, 34, 34, .5), (177, 14, -34, 36, .55), (177, 14, 14, 42, .5), (177, 14, -12, 46, .6), (177, 14, 40, 24, .62), (177, 14, -42, 26, .62), (177, 14, 50, 60, .6), (177, 14, -64, 62, .6), (177, 14, -76, 90, .64), (177, 14, -92, 92, .6), (177, 14, 4, 76, .6), (177, 14, -50, 104, .62), (177, 14, 30, 100, .64), (107, 96, -6, -30, .5), (107, 96, 8, -44, .6), (232, 96, -8, -36, .6)]


def finale_fire_b1(): return los_beeld('finale_fire_b1', 0, 1, None, vuren='hoog')
def finale_fire_b2(): return los_beeld('finale_fire_b2', 1, 2, None, vonk=GLOED_L)
def finale_fire_b3(): return los_beeld('finale_fire_b3', 1, 2, 33, vonk=GLOED_L, f=2, vf=.3)
def finale_fire_b4(): return los_beeld('finale_fire_b4', 1, 2, 15, vonk=GLOED_L, f=4, vf=.6)
def finale_fire_b5(): return los_beeld('finale_fire_b5', 1, 2, 0)
def finale_fire_b6(): return los_beeld('finale_fire_b6', 1, 2, 0, oog=1, vuren='gewoon', jet=.42, vonk=ZUIG)
def finale_fire_b7(): return los_beeld('finale_fire_b7', 1, 2, 0, oog=2, vuren='woest', jet=1.0, bol=(40, 27), gloed=2, f=0, vonk=SPAT)
def finale_fire_b8(): return los_beeld('finale_fire_b8', 1, 2, 0, oog=2, vuren='woest', jet=1.05, bol=(46, 17), gloed=2, f=3, vonk=SPAT, vf=.24)


def finale_fire_1():
    s, q, b, podia, _ = bouw('finale_fire_1', 1, 2, 0, oog=2, vuren='woest', jet=1.05, gloed=2); s.paletten = paletten(q, 1)
    s.film((136, 0, 80, 32), b, 8); s.film((64, 32, 40, 32), b, 9); s.film((88, 56, 32, 40), b, 9, fase=20); s.film((216, 56, 24, 48), b, 9, fase=37); s.film((48, 0, 48, 16), b, 9)
    s.deeltjes = (5, -11, 2, 12, [(255, 214, 84), (255, 136, 40), (226, 56, 44)]); return s


SCENES = [finale_fire_b1, finale_fire_b2, finale_fire_b3, finale_fire_b4, finale_fire_b5, finale_fire_b6, finale_fire_b7, finale_fire_b8, finale_fire_1]


def main():
    """vel: alle beelden op 2x met hun rol, daaronder de vuurfilm van de stand"""
    lab = ['b1 oven laait op, luiken kieren', 'b2 zaal donker, luiken open', 'b3 koppen komen op', 'b4 beelden rijzen', 'b5 beelden staan', 'b6 vuur in de bek', 'b7 HET MOMENT: vuur barst los', 'b8 vuur rolt onder het dak', 'stand 1 (film)']
    def rgb(s, im):
        a = np.array(s.kleur)[:, 0][im]; m = im == 0; a[m] = s.verloop(0)[np.nonzero(m)[0]]; return Image.fromarray(a[:, :240].astype(np.uint8))
    v = Image.new('RGB', (3 * 488, 3 * 246 + 2 * 170), (24, 20, 28)); d = ImageDraw.Draw(v)
    for i, f in enumerate(SCENES):
        s = f(); v.paste(rgb(s, s.img).resize((480, 224), 0), (i % 3 * 488 + 4, i // 3 * 246 + 18)); d.text((i % 3 * 488 + 6, i // 3 * 246 + 4), lab[i], fill=(255, 226, 150))
    _, _, b, _, _ = bouw('x', 1, 2, 0, oog=2, vuren='woest', jet=1.05, gloed=2)
    for i, im in enumerate(b): v.paste(rgb(s, im).crop((100, 0, 240, 48)).resize((420, 144), 0), (i % 3 * 488 + 34, 3 * 246 + 18 + i // 3 * 166)); d.text((i % 3 * 488 + 36, 3 * 246 + 4 + i // 3 * 166), 'film %d' % (i + 1), fill=(255, 226, 150))
    v.save(os.path.join(HIER, 'vel_finale_fire.png'))


if __name__ == '__main__': main()
