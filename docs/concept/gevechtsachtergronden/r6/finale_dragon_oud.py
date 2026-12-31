"""Ronde 6, groep finale_dragon: de zaal van Amara (Dragon, Las Ruincas) en haar finale (docs/concept/GYM_FINALES.md).
gym_dragon = de rustige zaal: een slapend stenen beeld van Hydreigon op een sokkel, lava links, water rechts.
finale_dragon_b1.. = het beeld ontwaakt   finale_dragon_1 = de koppen vuren om de beurt Dragon Pulse, lava en water spatten op.
Het beeld volgt onze eigen sprite (graphics/pokemon/hydreigon), overgetrokken in vlakken; elk vlak is een gehakte plaat met eigen licht- en schaduwkant.
Gebruik: python3 bouw.py finale_dragon [scene]     daarna python3 finale_dragon.py [map] = vel_finale_dragon.png (en [map]/finale_dragon.gif)"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import Scene, W, H, L, FOE, ME, xx, yy, schijf, clean, heel, noise

ANG = np.arctan2
LICHT = np.array([-.52, -.66, .54]); LICHT /= np.linalg.norm(LICHT)
def K(s, *kl): return s.k(list(kl), list(kl), list(kl))
def dx_(x): return (xx - x + W / 2) % W - W / 2
def trap(v, *gr): return np.searchsorted(np.array(gr), v)


# ---------------------------------------------------------------- beeldhouwen: vlakken met een schuine kant
def binnen(P):
    """afstand tot de rand van een veelhoek (binnen > 0)"""
    P = np.array(P, float); X, Y = xx + .5, yy + .5; d = np.full((H, W), 1e9); s = np.zeros((H, W), bool)
    for (ax, ay), (bx, by) in zip(P, np.roll(P, -1, 0)):
        ex, ey = bx - ax, by - ay; t = np.clip(((X - ax) * ex + (Y - ay) * ey) / (ex * ex + ey * ey + 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - ax - t * ex, Y - ay - t * ey))
        s ^= ((ay > Y) != (by > Y)) & (X < (bx - ax) * (Y - ay) / (by - ay + 1e-12) + ax)
    return np.where(s, d, -d)


class Beeld:
    """toon 0 = glans .. 4 = schaduw, 5 = groef en omtrek; vacht (manen, vleugels) is een tint donkerder dan huid"""
    def __init__(b): b.t = np.full((H, W), -1)

    def leg(b, m, li, donker=0., groef=True):
        t = trap(-li - (0 if not donker else 0), -.86, -.66, -.36, -.02) if not donker else trap(-li + donker, -.86, -.66, -.36, -.02); t = np.minimum(t, 4)
        if groef:                                                # groef in wat eronder ligt, aan de schaduwkant
            r_ = (np.roll(m, 1, 0) | np.roll(m, 1, 1) | np.roll(np.roll(m, 1, 0), 1, 1)) & ~m & (b.t >= 0); b.t[r_] = 5
            r_ = (np.roll(m, -1, 0) | np.roll(m, -1, 1)) & ~m & (b.t >= 0) & (b.t < 4); b.t[r_] += 1
        b.t[m] = t[m]

    def plaat(b, P, schuin=2.2, steil=.9, donker=0., kantel=(0, 0)):
        """gehakte plaat: vlak bovenop, de randen schuin afgewerkt; een smalle punt krijgt zo vanzelf een nerf in het midden"""
        d = binnen(P); m = d > 0; z = np.minimum(d, schuin) * steil; z = np.where(m, z, 0); gy, gx = np.gradient(z); gx, gy = gx - kantel[0], gy - kantel[1]
        b.leg(m, (-gx * LICHT[0] - gy * LICHT[1] + LICHT[2]) / np.sqrt(gx * gx + gy * gy + 1), donker)

    def buis(b, P, R, donker=0., ringen=0):
        """dik, rond deel langs een kromme (nek, staart, arm); ringen = gehakte vachtkragen als punten die naar het eind wijzen"""
        P = np.array(P, float); n = len(P); u = np.linspace(0, n - 1, 40); i = np.clip(u.astype(int), 0, n - 2); f = u - i
        q = lambda k: P[np.clip(k, 0, n - 1)]; a0, a1, a2, a3 = q(i - 1), q(i), q(i + 1), q(i + 2); f_ = f[:, None]
        C = .5 * (2 * a1 + (a2 - a0) * f_ + (2 * a0 - 5 * a1 + 4 * a2 - a3) * f_ ** 2 + (3 * a1 - a0 - 3 * a2 + a3) * f_ ** 3); r = np.interp(u, np.arange(n), R)
        z = np.full((H, W), -9.); li = np.zeros((H, W)); w = np.zeros((H, W)); zij = np.zeros((H, W))
        lp = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; T = np.gradient(C, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9
        for (x, y), k, s, (tx, ty) in zip(C, r, lp, T):
            a, c = (xx + .5 - x) / k, (yy + .5 - y) / k; e = 1 - a * a - c * c; h = np.sqrt(np.clip(e, 0, 1)) * k; g = (e > 0) & (h > z); z[g] = h[g]; li[g] = (a * LICHT[0] + c * LICHT[1] + h / k * LICHT[2])[g]; w[g] = s; zij[g] = (-a * ty + c * tx)[g]
        m = z > -5
        b.leg(m, li, donker)
        # vacht als gehakte kragen: elke kraag eindigt in drie punten naar het eind toe en ligt over de volgende heen
        for g in range(ringen - 1, -1, -1):
            a = int(g / ringen * 32); e = min(39, a + int(32 / ringen)); t = min(39, e + 7); wd = np.stack([-T[:, 1], T[:, 0]], -1)
            pt = lambda k, o: tuple(C[k] + wd[k] * r[k] * o); b.plaat([pt(a, -1.04), pt((a + e) // 2, -1.12), pt(e, -1.22), pt(e - 2, -.45), pt(t, -.05), pt(e - 2, .30), pt(e + 1, 1.16), pt((a + e) // 2, 1.08), pt(a, 1.04)], 2.4, .85, donker)
        return m


def zet(P, pivot, pos, hoek, schaal, spiegel=1):
    """punten uit de sprite naar het scherm"""
    P = np.array(P, float) - pivot; c, s = np.cos(hoek), np.sin(hoek); P = P * schaal; x, y = P[:, 0] * c - P[:, 1] * s, P[:, 0] * s + P[:, 1] * c; return np.stack([pos[0] + x * spiegel, pos[1] + y], -1)


def grote_kop(b, pos, hoek=0., schaal=1.22, bek=0., spiegel=1):
    """de middelste kop met zijn kuif, kijkt naar links (spiegel -1 = rechts). Geeft oog en bek terug"""
    z = lambda *P: zet(P, (23, 25), pos, hoek, schaal, spiegel)
    b.plaat(z((18, 22), (31, 16.5), (28.5, 21.5), (24.5, 25), (19, 25)), donker=.16); b.plaat(z((19, 24), (24, 26), (26.5, 31), (20, 30.5), (17, 28)), donker=.16)
    b.plaat(z((3, 16.5), (8.5, 18), (10, 21), (7, 24), (4, 20.5)), donker=.16); b.plaat(z((18, 21), (18.6, 13), (20.6, 7), (23.4, 14), (23, 20), (20, 23)), donker=.16)
    b.plaat(z((8, 20), (6, 15.6), (1, 11.5), (8, 12.6), (12.5, 16), (14, 21)), donker=.16); b.plaat(z((12, 21), (11.6, 12), (10, 3.5), (14.4, 8), (17.4, 15), (18, 21)), donker=.16)
    pv = np.array((17.5, 27.)); c, s = np.cos(-bek), np.sin(-bek); J = np.array([(8.5, 30.5), (13, 29), (18.5, 26), (18, 30), (14, 32.8), (10, 32.8)]) - pv; J = np.stack([J[:, 0] * c - J[:, 1] * s, J[:, 0] * s + J[:, 1] * c], -1) + pv
    keel = None
    if bek: keel = binnen(z((8, 30), (17, 26), tuple(J[2]), tuple(J[1]), tuple(J[0]))) > 0; b.t[keel] = 5
    b.plaat(z(*J), 1.6)
    b.plaat(z((7, 24), (9, 20.4), (14, 19.4), (18, 20.6), (19.6, 24), (18.6, 27), (13, 29.4), (8.6, 31), (5.4, 30.4), (5, 28), (6.6, 26)), 2.6, kantel=(.10, .12))
    # neusrug en jukboog
    b.plaat(z((8.6, 24), (10.4, 21.4), (12, 21.6), (10.6, 25), (8.4, 28.6), (6.4, 28.8)), 1.4, .8)
    if bek:                                                      # twee tanden boven, een onder
        for t in ((9, 30.4), (13, 28.8)): b.plaat(z((t[0] - .9, t[1] - .4), (t[0] + .9, t[1] - .7), (t[0] + .2, t[1] + 2.2)), .8)
    n = z((7, 29.2))[0].astype(int); b.t[n[1], n[0]] = 5
    return dict(oog=z((12.2, 23.4), (16.6, 22.6), (15.4, 25.2), (13.2, 25.4)), bek=z((8.6, 31))[0] if not bek else z(((8 + J[0][0]) / 2, (30 + J[0][1]) / 2))[0], keel=keel, schaal=schaal)


def kleine_kop(b, pos, hoek=0., schaal=1.5, bek=0., spiegel=1):
    """de kop aan het eind van een arm, kijkt naar links (spiegel -1 = rechts)"""
    z = lambda *P: zet(P, (48, 31), pos, hoek, schaal, spiegel)
    b.plaat(z((43, 28), (50, 24.5), (52, 30), (51, 37), (44, 36.6)), donker=.16)
    for P in (((39, 28.4), (40, 21.5), (44, 26), (47, 28)), ((37, 30), (33.4, 24.4), (39, 25.4), (42.6, 28)), ((44, 28), (47, 21.8), (49, 27), (48, 30))): b.plaat(z(*P), donker=.16)
    pv = np.array((46.5, 32.5)); c, s = np.cos(-bek), np.sin(-bek); J = np.array([(38.6, 34.6), (43, 33.4), (47.6, 31.5), (47.6, 35), (44, 37), (40, 37)]) - pv; J = np.stack([J[:, 0] * c - J[:, 1] * s, J[:, 0] * s + J[:, 1] * c], -1) + pv
    keel = None
    if bek: keel = binnen(z((37, 33.6), (46, 31), tuple(J[2]), tuple(J[1]), tuple(J[0]))) > 0; b.t[keel] = 5
    b.plaat(z(*J), 1.5); b.plaat(z((35.4, 31.4), (38, 28.4), (42.4, 27), (47.6, 28.4), (48, 32), (43, 34), (38, 35), (35.4, 34)), 2.4, kantel=(.10, .12))
    n = z((37, 32.4))[0].astype(int); b.t[n[1], n[0]] = 5
    return dict(oog=z((40.4, 30.6), (44.8, 29.6), (44, 32), (41.6, 32.4)), bek=z((36.6, 34.6))[0] if not bek else z(((37 + J[0][0]) / 2, (33.6 + J[0][1]) / 2))[0], keel=keel, schaal=schaal)


# houding: (positie van de kop, hoek) voor de drie koppen; 0 = slaapt, 1 = wakker en gericht
SLAAP = dict(m=((148, 25), -.58), l=((127, 49), -.36), r=((217, 42), -.50), v=0.)
WAKKER = dict(m=((143, 22), .22), l=((125, 44), .06), r=((210, 27), .74), v=1.)


def tussen(f): return {k: (tuple(a + (b - a) * f for a, b in zip(SLAAP[k][0], WAKKER[k][0])), SLAAP[k][1] + (WAKKER[k][1] - SLAAP[k][1]) * f) if k != 'v' else f for k in SLAAP}


def hydreigon(h, bek=(0., 0., 0.)):
    """het hele beeld; h = houding, bek = opening van linker, middelste en rechter kop. Geeft Beeld en gegevens van de koppen"""
    b = Beeld(); v = h['v']; k = {}
    # vleugels: zes gehakte linten met een gespleten punt; wakker staan ze hoger
    for sp in (-1, 1):
        for (x0, y0), (x1, y1), (x2, y2), br in (((184, 30), (204, 25 - 3 * v), (226 + 2 * v, 28 - 12 * v), 6.), ((182, 25), (202, 15 - 3 * v), (222 + 2 * v, 15 - 7 * v), 6.2), ((180, 22), (190, 8 - 2 * v), (206, 5 - 2 * v), 6.)):
            f = lambda x: 176 + (x - 176) * sp; r_ = np.array([x2 - x1, y2 - y1], float); r_ /= np.hypot(*r_); n = np.array([-r_[1], r_[0]])
            pt = lambda a, c: (x2 + r_[0] * a + n[0] * c, y2 + r_[1] * a + n[1] * c); q = [(x0 - 2, y0 - br * .55), (x1 - 3, y1 - br * .62), pt(-3, -br * .62), pt(8, -br * .52), pt(2, -br * .02), pt(6, br * .55), pt(-4, br * .52), (x1 + 2, y1 + br * .62), (x0 + 3, y0 + br * .55)]
            b.plaat([(f(x), y) for x, y in q], 2.6, .8, donker=.24)
    # staart, poten, romp; alles op de sokkel (bovenkant op lijn 48)
    V = lambda P: [(x, 22 + (y - 22) * .84) for x, y in P]
    b.buis(V([(184, 48), (198, 52), (209, 49), (213, 41)]), [5.4, 4.6, 3.4, 1.2])
    for sp in (-1, 1): f = lambda x: 176 + (x - 176) * sp; b.plaat(V([(f(x), y) for x, y in ((182, 38), (192, 37), (197, 46), (196, 53), (191, 51), (189, 54), (186, 51), (183, 53), (181, 47))]), 3)
    b.plaat(V([(160, 24), (168, 17), (184, 17), (192, 24), (190, 38), (184, 50), (176, 53), (168, 50), (162, 38)]), 7, .55)
    for y in (37, 42, 47): b.plaat(V([(168 + (y - 37) * .3, y - 2), (184 - (y - 37) * .3, y - 2), (183 - (y - 37) * .4, y + 2.4), (176, y + 3.6), (169 + (y - 37) * .4, y + 2.4)]), 1.4, .7)
    # nek en armen met vachtkragen
    (mx, my), mh = h['m']; (lx, ly), lh = h['l']; (rx, ry), rh = h['r']
    b.buis([(190, 28), (201, 34 + 2 * (1 - v)), (rx - 7, ry + 4), (rx, ry)], [6.4, 5.6, 4.8, 5], .12, 2); k['r'] = kleine_kop(b, (rx, ry), rh, bek=bek[2], spiegel=-1)
    b.buis([(162, 28), (151, 38 + 2 * (1 - v)), (lx + 8, ly + 2), (lx, ly)], [6.4, 5.6, 4.8, 5], .12, 2); k['l'] = kleine_kop(b, (lx, ly), lh, bek=bek[0])
    b.buis([(172, 28), (166, 22 - v), (mx + 7, my + 1), (mx, my)], [6.6, 6.6, 6, 5.6], .12, 2)
    b.plaat([(159, 24), (165, 17), (176, 15), (187, 17), (193, 24), (190, 30), (186, 28), (183, 35), (178, 30), (174, 37), (170, 30), (165, 34), (162, 28)], 3.4, .8, donker=.14); k['m'] = grote_kop(b, (mx, my), mh, bek=bek[1])
    return b, k



# ---------------------------------------------------------------- de zaal
class Reeks:
    """tinten van licht naar donker die niet naast elkaar hoeven te staan: reeks + tint (getal of vlak) = kleurnummer"""
    def __init__(r, *a): r.a = np.array(a)
    def __add__(r, t): return r.a[np.clip(t, 0, len(r.a) - 1)]


WAND = (108, 216)                                                                 # nis achter het beeld
mixk = lambda a, b, f: tuple(int(round(u * (1 - f) + v * f)) for u, v in zip(a, b))


def nieuw(naam, donker=0., rust=True):
    """kleuren; donker 0..1 = hoe ver de zaal verduistert (het beeld, de lava en het water blijven helder)"""
    s = Scene(naam); s.zacht = True; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); d = donker; nacht = (22, 14, 50); W_ = lambda *kl: K(s, *[mixk(c, nacht, d * .52) for c in kl])
    s.helling = [(y, c, c, c) for y, c in ((0, mixk((34, 32, 66), (16, 8, 40), d)), (30, mixk((58, 54, 98), (44, 20, 88), d)), (52, mixk((86, 78, 124), (78, 34, 124), d)), (111, mixk((86, 78, 124), (78, 34, 124), d)))]; s.schaduw = [mixk((70, 62, 96), (40, 24, 70), d)] * 3
    st = K(s, *[mixk(c, (150, 120, 220), d * .10) for c in ((255, 248, 226) if rust else (242, 248, 248), (226, 214, 194), (184, 170, 164), (138, 124, 136), (80, 70, 100), (36, 28, 54))]); w = W_((134, 130, 150), (108, 104, 130), (88, 84, 112)); ri = lambda k, n=4: Reeks(*range(k, k + n))
    q = dict(st=ri(st, 6), wa=Reeks(w, w + 1, w + 2, st + 4, st + 5), vl=ri(W_((232, 216, 180), (200, 182, 150), (162, 144, 128), (118, 102, 106))), go=ri(W_((255, 216, 100), (204, 144, 56)), 2),
             la=ri(K(s, (255, 238, 132), (248, 150, 46), (214, 74, 34), (130, 32, 44))), wt=ri(K(s, (208, 246, 255), (86, 182, 224), (38, 114, 184), (26, 68, 132))))
    if rust:                                                     # de rustige zaal: golflijntjes en stralen lopen in een kleurkring
        for n, kl in (('lg', ((255, 208, 84), (250, 164, 52), (240, 122, 40), (250, 164, 52))), ('wg', ((150, 226, 244), (100, 194, 230), (62, 156, 212), (100, 194, 230)))): k = K(s, *kl); s.kring(k, 4, 16); q[n] = ri(k)
    else: k = K(s, (214, 150, 255), (142, 84, 240), (76, 36, 158)); q['wt'].a[0] = st; q['dp'] = Reeks(st, k, k + 1, k + 2); q['lg'], q['wg'] = Reeks(*(q['la'].a[[0, 1, 1, 1]])), Reeks(*(q['wt'].a[[0, 1, 1, 1]]))
    return s, q


def steenblok(s, m, x0, y0, x1, y1, w):
    """een groot gehouwen blok met een bolle voorkant: licht langs boven en links, schaduw langs onder en rechts, afgeronde hoeken"""
    a, b, c, e = xx - x0, yy - y0, x1 - 1 - xx, y1 - 1 - yy; k = m & (a >= 0) & (b >= 0) & (c >= 0) & (e >= 0); t = np.full((H, W), 2); t[(b == 1) | (a == 1)] = 1; t[(b == 1) & (a > 2) & (a < (x1 - x0) * .55)] = 0; t[(e == 1) | (c == 1)] = 3; t[(e <= 0) | (c <= 0)] = 4; t[(b == 0) | (a == 0)] = 3
    t[(np.minimum(a, c) + np.minimum(b, e) < 2)] = 4; s.img[k] = (w + t)[k]


def muur(s, q):
    """achterwand van grote passende blokken, een fries van drakenschubben met een gouden band, en een hoge nis achter het beeld"""
    w = q['wa']; s.img[:52] = w + 2; r = np.random.default_rng(12); alle = yy < 52; s.img[:52] = w + 4
    for y0, y1 in ((9, 23), (23, 36), (36, 52)):
        x = -int(r.integers(4, 16))
        while x < W: b = int(r.integers(19, 33)); steenblok(s, alle, x, y0, min(x + b, 262), y1, w); x += b
    # schubben: twee rijen, elk een boogje met lichte bovenkant
    for rij, y0 in ((0, -3), (1, 1)):
        for x0 in range(-4 + 4 * rij, W + 8, 8): d = np.hypot(xx - x0, (yy - y0) * 1.15); m = (d < 4.6) & (yy >= y0); s.img[m] = (w + trap(d + (xx - x0) * .22, 1.6, 3.0, 4.0))[m]
    s.img[6:9] = q['go'] + 1; s.img[6] = q['go'] + 0; s.img[9] = w + 4; s.img[8, ::1] = w + 3
    # nis: schuine zijkanten, dikke lijst, diepe donkere binnenkant met een zijwand
    a, b = WAND; li = a + 5 - (yy - 9) * .10; re = b - 5 + (yy - 9) * .10; lijst = (xx > li - 6) & (xx < re + 6) & (yy >= 9) & (yy < 52); s.img[lijst] = w + 1; s.img[lijst & ((xx < li - 5) | (yy == 9))] = w + 0; s.img[lijst & (xx > re + 4)] = w + 3; s.img[(xx > re + 6) & (xx < re + 8) & (yy > 9) & (yy < 52)] = w + 4
    for y in (22, 37): s.img[y][lijst[y] & ((xx[y] < li[y]) | (xx[y] > re[y]))] = w + 3
    binnen_ = (xx > li) & (xx < re) & (yy > 13) & (yy < 52); s.img[binnen_] = L; s.img[binnen_ & (xx < li + 4 - (yy - 13) * .02)] = w + 4; s.img[(yy == 13) & (xx > li) & (xx < re)] = w + 4; s.img[(yy == 12) & (xx > li) & (xx < re)] = w + 3


def rand_x(y): return 107 + (y - 56) * .10                                       # de stenen dam tussen lava (links) en water (rechts)


def vloeistof(s, m, c, g, seed, n=42):
    """rustig oppervlak: grondtint met brede, zachte banen en golven die naar voren groter worden; de kruinen lopen in een kleurkring"""
    r = np.random.default_rng(seed); s.img[m] = c + 2; ys = np.sort(r.uniform(60, 113, n))
    for y in ys:
        f = (y - 50) / 62; x, l_, d = r.uniform(0, 256), r.uniform(6, 13) * (.45 + 1.4 * f), .7 + 1.7 * f; u = dx_(x) / l_; v = (yy - y - 1.3 * f * np.sin(u * 2.6 + x)) / d; e = u * u + v * v
        s.img[m & (np.abs(u) < .85) & (v > .9) & (v < 1 + 1.2 / d)] = c + 3; s.img[m & (e < 1)] = c + 1; k = m & (e < 1) & (v < -.1) & (np.abs(u) < .75); s.img[k] = (g + ((u * 2 + 9).astype(int) % 4))[k]


def eiland(s, p, q, c, dik=7):
    """rond stenen podium dat uit de lava of het water steekt: vlak bovenblad, gouden band, blokken in de zijkant, natte rand"""
    cx, cy, a, b = p; vl, go = q['vl'], q['go']; f = schijf(p); u = dx_(cx) / a
    zij = np.zeros((H, W), bool)
    for k in range(dik + 1): zij |= schijf((cx, cy + k, a, b)) < 1
    nat = np.zeros((H, W), bool)
    for k in range(dik + 3): nat |= schijf((cx, cy + k, a + 2.4, b + 1)) < 1
    s.img[nat & ~zij] = c + 3; n2 = np.roll(zij, 1, 0); n2[0] = False; s.img[n2 & ~zij] = c + 0
    s.img[zij] = (vl + 1 + trap(u, -.45, .55))[zij]; h = ((ANG(np.sqrt(np.clip(1 - u * u, 0, 1)), u)) / np.pi * 17); s.img[zij & (h % 1 < .10) & (f > 1)] = vl + 3
    s.img[f < 1] = vl + 0; s.img[(f < 1) & (f > .955) & (yy > cy)] = vl + 1; s.img[(f < .90) & (f > .80)] = go + 1; s.img[(f < .90) & (f > .85) & (yy < cy)] = go + 0; s.img[(f < .80)] = vl + 1; s.img[(f < .80) & (f > .775)] = vl + 2
    # getrapte ruit in het midden, zoals de Andesmotieven op haar harnas
    X, Y = np.abs(dx_(cx)) / a, np.abs(yy - cy) / b; t = (np.floor(X * 14) + np.floor(Y * 5 + .5) * 2.6); r_ = (t < 6.2) & (f < .75); s.img[r_] = vl + 0; s.img[r_ & (t < 3.2)] = vl + 2


def val(s, x0, x1, y0, y1, c, g, q, warm=None):
    """een straal uit een goot tussen twee pijlers van zandsteen (vak x0..x1, veelvoud van 8); banen lopen in de kleurkring naar beneden"""
    vl = warm or q['vl']; m = (xx >= x0) & (xx < x1) & (yy >= 10) & (yy < y1); u = xx - x0; b = x1 - x0; s.img[m] = vl + 1
    for a in (0, b - 8):                                         # pijler, rond gehakt, met drie banden
        k = m & (u >= a) & (u < a + 8); s.img[k] = (vl + np.array([2, 0, 0, 1, 1, 2, 2, 3])[np.clip(u - a, 0, 7)])[k]
        for y in (22, 36): s.img[k & (yy == y)] = vl + 3; s.img[k & (yy == y + 1) & (u < a + 5)] = vl + 0
    k = m & (u >= 8) & (u < b - 8); s.img[k] = c + 3; t = (u - 8 - (b - 16) / 2 + .5) / ((b - 16) / 2); f = k & (yy >= y0) & (np.abs(t) < .80 + .2 * np.clip((yy - y0) / 30, 0, 1)); baan = ((u - 8) // 3)
    s.img[f] = (g + (-((yy + baan * 7) // 6)) % 4)[f]; s.img[f & (t > .60)] = c + 2; s.img[f & (t < -.88)] = c + 2
    k = m & (yy < y0 + 2); s.img[k & (u > 5) & (u < b - 5)] = vl + 1; s.img[k & (yy == y0 + 1) & (u > 5) & (u < b - 5)] = vl + 3; s.img[k & (yy < 12)] = vl + 0; s.img[k & (yy == 13)] = vl + 2
    o = m & (yy == 10); s.img[o] = vl + 0


def schuim(s, q, i):
    """stap i (0..3) van het schuim waar de stralen neerkomen, met een trage bel in de lava"""
    for x, c in ((20, q['la']), (228, q['wt'])):
        d = np.hypot(dx_(x) / 17, (yy - 60.5) / 3.2) + .10 * np.sin(xx * 1.1 + i * np.pi / 2); m = (d < 1) & (yy >= 58); s.img[m] = (c + trap(d, .45 + .08 * (i % 2), .82))[m]
    if i:
        k = (0, 2.6, 4.2, 5.4)[i]; a, b = dx_(84) + .5, (yy + .5 - 73) * (1.25 if i < 3 else 2.4); d = np.hypot(a, b); m = (d < k) if i < 3 else (d < k) & (d > k - 1.9); s.img[m] = (q['la'] + np.where(d > k - 1.1, 3 if i < 3 else 1, np.where(a + b < -k * .5, 0, 1)))[m]


def zaal(naam, h=SLAAP, bek=(0, 0, 0), donker=0., rust=True, achter=None):
    s, q = nieuw(naam, donker, rust); muur(s, q); la, wt, vl, w, st = q['la'], q['wt'], q['vl'], q['wa'], q['st']
    val(s, 0, 40, 15, 60, la, q['lg'], q); val(s, 208, 248, 15, 60, wt, q['wg'], q, Reeks(*q['vl'].a[[1, 1, 2, 2]])); vl0 = s.img.copy()
    dam = rand_x(yy); links = (yy >= 57) & ((xx < dam) | (xx > 246)); rechts = (yy >= 57) & (xx >= dam) & (xx <= 246); vloeistof(s, links, la, q['lg'], 3, 50); vloeistof(s, rechts, wt, q['wg'], 8, 28)
    # richel langs de muur, met een schaduwkant boven de vloeistof
    ri = (yy >= 50) & (yy < 58); s.img[ri] = vl + 1; s.img[50] = vl + 2; s.img[51] = vl + 0; s.img[(yy >= 55) & ri] = vl + 2; s.img[57] = vl + 3
    for x in (44, 71, 92, 131, 206, 247): s.img[51:55, x] = vl + 2; s.img[55:57, x] = vl + 3
    for x0, x1, c in ((8, 32, la), (216, 240, wt)): m = (yy >= 50) & (yy < 60) & (xx >= x0) & (xx < x1); s.img[m] = vl0[m]
    schuim(s, q, 0)
    # dam
    m = (yy >= 57) & (np.abs(xx - dam) < 4 + (yy - 56) * .05); s.img[m] = vl + 1; s.img[m & (xx < dam - 2)] = vl + 0; s.img[m & (xx > dam + 2.4)] = vl + 2; e = (yy >= 57) & (np.abs(xx - dam) >= 4 + (yy - 56) * .05) & (np.abs(xx - dam) < 6 + (yy - 56) * .05); s.img[e & (xx < dam)] = la + 3; s.img[e & (xx > dam)] = wt + 3
    for y in (64, 74, 87): s.img[y][m[y]] = vl + 3
    # sokkel in twee treden
    for x0, x1, y0, y1 in ((146, 208, 49, 60), (152, 202, 45, 52)):
        m = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1); s.img[m] = vl + 2; s.img[m & (yy < y0 + 3)] = vl + 0; s.img[m & (yy == y0 + 3)] = vl + 3; s.img[m & (xx >= x1 - 4) & (yy >= y0 + 3)] = vl + 3; s.img[m & (yy >= y0 + 4) & (xx < x0 + 3)] = vl + 1
    if achter: achter(s, q)
    b, k = hydreigon(h, bek); m = b.t >= 0
    om = np.zeros((H, W), bool)
    for a, c in ((0, 1), (0, -1), (1, 1), (1, -1)): om |= np.roll(m, c, a)
    s.img[om & ~m & (yy < 60)] = st + 5; s.img[m] = (st + b.t)[m]; q['b'], q['k'], q['m'] = b, k, m; return s, q


def podiums(s, q): eiland(s, FOE, q, q['wt']); eiland(s, ME, q, q['la'])


def ogen_dicht(s, q):
    for k in 'lmr':
        o = q['k'][k]['oog']; a, b = o[0], o[1]
        for t in np.linspace(0, 1, 14): x, y = a + (b - a) * t; y += 1.5 * np.sin(np.pi * t); s.img[int(y), int(x)] = q['st'] + 5; s.img[int(y) - 1, int(x)] = q['st'] + 1


def gym_dragon():
    s, q = zaal('gym_dragon'); ogen_dicht(s, q); podiums(s, q); b = []
    for i in range(4):
        t = Scene.__new__(Scene); t.img = s.img.copy(); schuim(t, q, i) if i else None; b.append(t.img)
    s.film((0, 56, 40, 8), b, 12); s.film((216, 56, 32, 8), [np.where(q['m'] | (schijf(FOE, 3) < 1.06), s.img, x) for x in b], 12); s.film((72, 64, 24, 16), b, 14, [0, 1, 2, 2, 3], 90); return s


# ---------------------------------------------------------------- de finale
def spat(s, c, x0, y0, hoog, breed, ph, seed, n=6, lava=True):
    """opspattend lava of water: een kroon van volle tongen die om de beurt omhoog schieten en omkrullen. ph 0..1 loopt rond.
    Elke tong is een massa met een eigen rand; achterste (middelste) eerst, zodat de voorste er duidelijk voor staan"""
    r = np.random.default_rng(seed); pl = np.array([j / (n - 1) * 2 - 1 for j in range(n)]); pl = pl + .10 * np.where(np.arange(n) % 2, 1, -1) * (np.abs(pl) < .9); eig = r.uniform(.72, 1.08, n); zijde = (xx < 122) if lava else (xx >= 208)
    for j in sorted(range(n), key=lambda j: abs(pl[j])):
        a = pl[j]; g = .5 + .5 * np.sin(2 * np.pi * (ph + j * .4)); hh = hoog * (1 - .50 * a * a) * eig[j] * (.62 + .38 * g); uit = a * breed * (.72 + .28 * g); z = np.full((H, W), 9.); li = np.zeros((H, W)); B = breed / n * 1.25 + 1.5
        for t in np.linspace(0, 1, 34):
            k = B * (1 - t) ** 1.15 + .9 + 1.0 * np.exp(-((t - .92) / .08) ** 2); x = x0 + a * breed * .42 + uit * t ** 1.7; y = y0 - hh * (1.12 * t - .12 * t ** 6) + (3.5 * abs(a) * t ** 8)
            k = k if lava else k * 1.12 + 1.3 * t; d = np.hypot(xx + .5 - x, yy + .5 - y); e = d - k; m = e < z; z[m] = e[m]; li[m] = (((xx + .5 - x) * LICHT[0] + (yy + .5 - y) * LICHT[1]) / k)[m]
        m = (z < 0) & zijde & (yy < y0 + 4); rand = z > -1.15
        if lava: t = np.where(rand, 2, np.where((z < -2.7) | (li > .45), 0, 1)); t = np.where((li < -.62) & ~rand, 2, t)
        else: t = np.where((z > -1.9) & (yy < y0 - hh * .72), 0, np.where(rand, np.where(li > .1, 0, 2), np.where(li > .62, 0, np.where(li > -.55, 1, 2))))
        s.img[m] = (c + t)[m]
        q = (ph + j * .4 + .15) % 1; x = x0 + a * breed * (.42 + 1.05 * (.75 + .35 * q)); y = y0 - hh * 1.0 - 9 * np.sin(np.pi * q) - 1; k = 2.5 - 1.3 * q                    # een druppel die van de top loslaat
        d = np.hypot(xx + .5 - x, (yy + .5 - y) * .86); m = (d < k) & zijde; m &= (np.abs(a) > .5) | (hoog < 30); s.img[m] = (c + np.where(d < k - 1.1, 0, 2 if lava else 1))[m]
    # kolkende voet
    d = np.hypot((xx + .5 - x0) / (breed * .80), (yy + .5 - y0 - 1) / 3.6) + .10 * np.sin(xx * .9 + 2 * np.pi * ph); m = (d < 1) & zijde; s.img[m] = (c + np.where(d > .84, 0, np.where(d > .5, 1, 0)))[m]


def puls(s, c, P, w0, w1, ph, eind=1.):
    """Dragon Pulse: een golvende baan met schokgolven die van de bek weg lopen"""
    P = np.array(P, float); t = np.linspace(0, 1, 70)[:, None]; C = (1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2]; lp = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; T = np.gradient(C, axis=0); T /= np.hypot(*T.T)[:, None]
    X, Y = xx + .5 if P[2][0] > 128 or P[0][0] < 200 else xx + .5, yy + .5; d = (X[..., None] - C[:, 0]) ** 2 + (Y[..., None] - C[:, 1]) ** 2; i = d.argmin(-1); o = (X - C[i, 0]) * -T[i, 1] + (Y - C[i, 1]) * T[i, 0]; l = lp[i] + (X - C[i, 0]) * T[i, 0] + (Y - C[i, 1]) * T[i, 1]
    f = np.clip(l / lp[-1], 0, 1); g = 2 * np.pi * (l / 17 - ph); w = (w0 + (w1 - w0) * f ** .8) * (1 + .16 * np.sin(g)); v = np.abs(o) / w; ring = (l / 17 - ph + .42 * v * v) % 1
    m = (v < 1) & (l > -1) & (l < lp[-1] * eind); k = np.where(v < .34, 0, np.where(v < .70, 1, 2)); k = np.where((ring < .22) & (v > .20), np.maximum(k - 1, 0), k); k = np.where((ring > .72) & (v > .30), k + 1, k); s.img[m] = (c + np.minimum(k, 3))[m]


def gloed(s, c, p, k):
    """bol van licht in de bek"""
    d = np.hypot(xx + .5 - p[0], (yy + .5 - p[1])); a = ANG(yy + .5 - p[1], xx + .5 - p[0]); d = d + k * .04 * np.sin(5 * a + p[0]); m = d < k; s.img[m] = (c + trap(d / k, .45, .72, .90))[m]


def ogen(s, q, k):
    """0 = dicht, 1 = een gloeiende spleet, 2 = open"""
    for n in 'lmr':
        P = q['k'][n]['oog']; m = binnen(P) > -.05
        if k == 1: ogen_dicht(s, q); a, b = P[0], P[1]; [s.img.__setitem__((int(a[1] + (b[1] - a[1]) * t + 1.5 * np.sin(np.pi * t)), int(a[0] + (b[0] - a[0]) * t)), q['dp'] + 1) for t in np.linspace(.1, .9, 10)]
        elif k == 2: rand = np.zeros((H, W), bool); [rand.__ior__(np.roll(m, c, a)) for a, c in ((0, 1), (0, -1), (1, 1), (1, -1))]; s.img[rand & ~m & q['m']] = q['dp'] + 2; s.img[m] = q['dp'] + 0


BARST = [[(166, 20), (170, 25), (168, 29), (174, 33), (172, 38), (177, 43), (175, 48)], [(170, 25), (178, 23), (183, 26), (190, 24)], [(174, 33), (182, 35), (186, 40), (192, 42)], [(172, 38), (166, 41), (161, 45)],
         [(192, 14), (199, 17), (206, 15), (213, 18)], [(186, 26), (196, 30), (203, 35)], [(160, 33), (152, 37), (146, 41)], [(148, 8), (154, 11), (160, 9), (166, 13)]]


def barsten(s, q, n, breed=False):
    from PIL import Image, ImageDraw
    k = Image.new('L', (W, H)); d = ImageDraw.Draw(k); [d.line(P, fill=1, width=1) for P in BARST[:n]]; m = (np.array(k) > 0) & q['m']; o = (np.roll(m, 1, 0) | np.roll(m, 1, 1)) & q['m'] & ~m
    s.img[o] = q['st'] + 5 if not breed else q['dp'] + 2; s.img[m] = q['dp'] + (1 if not breed else 0)


def brokken(s, q, items):
    """stukken steen die loslaten: kleine gehakte veelhoeken"""
    for x, y, k, a in items:
        b = Beeld(); u = np.arange(5) * 1.257 + a; b.plaat(np.stack([x + k * np.cos(u) * (1, .8, 1.1, .85, 1)[int(a) % 5], y + k * .85 * np.sin(u)], -1), 1.2); m = b.t >= 0; r_ = np.zeros((H, W), bool)
        for c in ((1, 0), (-1, 0), (0, 1), (0, -1)): r_ |= np.roll(m, c, (0, 1))
        s.img[r_ & ~m] = q['st'] + 5; s.img[m] = (q['st'] + b.t)[m]


def fonteinen(hoog, ph):
    """lava alleen links, water alleen rechts"""
    def f(s, q):
        if hoog: spat(s, q['la'], 74, 61, 38 * hoog, 17, ph + .5, 9, 4); spat(s, q['la'], 22, 61, 54 * hoog, 23, ph, 5); spat(s, q['wt'], 231, 61, 57 * hoog, 19, ph, 6, lava=False)
    return f


def beeld(i, donker, f=0., bek=(0, 0, 0), oog=0, barst=0, breed=False, brok=(), hoog=0., ph=0., gl=0., vuur='', naam=None, eind=1.):
    s, q = zaal(naam or 'finale_dragon_b%d' % i, tussen(f), bek, donker, rust=False, achter=fonteinen(hoog, ph)); barsten(s, q, barst, breed)
    if oog: ogen(s, q, oog)
    else: ogen_dicht(s, q)
    schoten(s, q, vuur, ph, gl, eind); brokken(s, q, brok); podiums(s, q); s.finale = True; return s


def schoten(s, q, vuur, ph, gl, eind=1.):
    k, c = q['k'], q['dp']
    for n, doel, w in (('m', ((104, 6), (40, -8)), (3.2, 9)), ('l', ((64, 42), (-12, 40)), (3, 6.5)), ('r', ((236, 14), (238, -16)), (3, 8))):
        b = k[n]['bek']
        if n in vuur: puls(s, c, [b, *doel], *w, ph * 2, eind); gloed(s, c, b, 5.4)
        elif gl: gloed(s, c, b, gl)


OPEN = (.55, .55, .55)
def finale_dragon_b1(): return beeld(1, .15, barst=2, brok=((150, 56, 2.4, 1), (171, 6, 2, 3)))
def finale_dragon_b2(): return beeld(2, .30, oog=1, barst=6, brok=((140, 12, 2.8, 2), (212, 8, 2.6, 4), (120, 60, 2.6, 1), (204, 47, 2.2, 3)))
def finale_dragon_b3(): return beeld(3, .45, .35, oog=2, barst=8, breed=True, brok=((132, 8, 3, 2), (218, 14, 2.8, 4), (112, 30, 2.6, 1), (212, 52, 3, 3)), hoog=.25, ph=.1)
def finale_dragon_b4(): return beeld(4, .60, .75, (.25, .25, .25), 2, 8, True, hoog=.45, ph=.3)
def finale_dragon_b5(): return beeld(5, .80, 1., OPEN, 2, 8, False, gl=3.6, hoog=.35, ph=.55)
def finale_dragon_b6(): return beeld(6, 1., 1., OPEN, 2, 8, False, gl=7., hoog=.2, ph=.8)
def finale_dragon_b7(): return beeld(7, .75, 1., OPEN, 2, 8, False, hoog=1.05, ph=.42, vuur='mlr')
def finale_dragon_b8(): return beeld(8, .70, 1., OPEN, 2, 8, False, hoog=.9, ph=.72, vuur='mlr')


def finale_dragon_1():
    """de koppen vuren om de beurt; lava en water blijven opspatten"""
    maak = lambda i: beeld(0, .62, 1., OPEN, 2, 8, False, hoog=.8, ph=i / 6, gl=3.4, vuur='mmllrr'[i], naam='finale_dragon_1')
    a = [maak(i) for i in range(6)]; s = a[0]; b = [x.img for x in a]
    for vak in ((0, 0, 136, 64), (208, 0, 48, 64)): s.film(vak, b, 14)
    s.finale = False; return s


SCENES = [gym_dragon] + [globals()['finale_dragon_b%d' % i] for i in range(1, 9)] + [finale_dragon_1]


# ---------------------------------------------------------------- vel en filmpje
TEMPO = dict(zip(['b%d' % i for i in range(1, 9)], ((26, 1), (24, 2), (20, 3), (16, 3), (18, 2), (20, 1), (14, 5), (14, 3))))          # (beeldjes, schudden)


def laad(naam):
    import json, base64
    d = json.load(open(f'{HIER}/data/{naam}.json')); b = lambda q, h, w: np.frombuffer(base64.b64decode(q), np.uint8).reshape(h, w)
    d['img'] = b(d['img'], -1, W)[:H]; d['k'] = np.array(d['kleur'][0], float); d['v'] = np.array(d['verloop'][0], np.uint8)
    d.setdefault('films', []); d.setdefault('zacht', False)
    for f in d['films']: f['b'] = [b(q, f['vak'][3], f['vak'][2]) for q in f['beelden']['0']]
    return d


def beeldje(d, t):
    """het landschap op beeldje t, zoals de game het toont: kleurkringen (vloeiend vanaf tempo 8) en films"""
    k = d['k'].copy()
    for r_, tempo in d['kring']:
        n = len(r_); st = t // tempo; e = (t % tempo) / tempo if d['zacht'] and tempo >= 8 else 0
        for i, c in enumerate(r_): k[c] = d['k'][r_[(i + st) % n]] * (1 - e) + d['k'][r_[(i + st + 1) % n]] * e
    im = d['img'].copy()
    for f in d['films']: x, y, b, h = f['vak']; im[y:y + h, x:x + b] = f['b'][f['volgorde'][(t + f['fase']) // f['tempo'] % len(f['volgorde'])]]
    u = k.astype(np.uint8)[im]; m = im == 0; u[m] = d['v'][np.nonzero(m)[0]]; return u


def main():
    from PIL import Image, ImageDraw, ImageFont
    n = ['finale_dragon_b%d' % i for i in range(1, 9)] + ['finale_dragon_1']; G = os.path.join(HIER, '../../../../graphics/pokemon/')
    def spr(naam, bestand):
        im = Image.open(G + naam + '/' + bestand); a = np.array(im)[:64, :64]; P = np.array([[int(q) for q in l.split()] for l in open(G + naam + '/normal.pal').read().split('\n')[3:19]], np.uint8); return Image.fromarray(np.dstack([P[a], (a != 0) * 255]).astype(np.uint8))
    voor, rug = spr('dragonite', 'anim_front.png'), spr('blastoise', 'back.png')
    def scherm(a, foe=True, kast=True):
        im = Image.fromarray(a[:, :240]); q = ImageDraw.Draw(im)
        if foe: im.paste(voor, (144, 5), voor)
        im.paste(rug, (32, 50), rug)
        for x0, y0, x1, y1 in ([(0, 15, 116, 36)] if foe and kast else []) + [(128, 77, 239, 102)]: q.rectangle((x0, y0, x1, y1), fill=(40, 44, 56), outline=(230, 230, 230))
        return im
    D = {a: laad(a) for a in n}; D['gym_dragon'] = laad('gym_dragon'); lijst = ['gym_dragon'] + n; v = Image.new('RGB', (4 * 728 + 8, 7 * 368 + 28), (24, 24, 32)); d = ImageDraw.Draw(v); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    for i, a in enumerate(lijst + ['gevecht ' + a for a in ('gym_dragon', 'finale_dragon_b7', 'finale_dragon_1')]):
        x, y = 8 + i % 4 * 728, i // 4 * 368; b = a.split()[-1]; u = beeldje(D[b], 0); im = scherm(u) if ' ' in a else Image.fromarray(u[:, :240]); d.text((x, y + 4), a + (' (de zaal vooraf)' if a == 'gym_dragon' else ''), (240, 240, 240), ft); v.paste(im.resize((720, 336), 0), (x, y + 28))
    v.crop((0, 0, 2920, 4 * 368)).save(HIER + '/vel_finale_dragon.png')
    if len(sys.argv) < 2: return
    fr = [scherm(beeldje(D['gym_dragon'], t), False) for t in range(0, 90, 3)]
    for a, (duur, schud) in TEMPO.items():
        for t in range(0, duur, 3):
            u = beeldje(D['finale_dragon_' + a], t)
            if schud: u = np.roll(np.roll(u, (-1) ** (t // 3) * schud, 1), (t // 3 % 3 - 1) * (schud + 1) // 2, 0)
            fr.append(scherm(u, a in ('b7', 'b8'), False))
    fr += [scherm(beeldje(D['finale_dragon_1'], t), True, t > 40) for t in range(0, 252, 3)]
    fr = [f.resize((480, 224), 0) for f in fr]; pal = Image.new('RGB', (480, 224 * 7))
    for i, k in enumerate((0, 40, 56, 66, 76, 82, len(fr) - 1)): pal.paste(fr[k], (0, 224 * i))
    pal = pal.quantize(255, dither=0); q = [f.quantize(palette=pal, dither=0) for f in fr]; q[0].save(sys.argv[1] + '/finale_dragon.gif', save_all=True, append_images=q[1:], duration=50, loop=0, optimize=False); print(len(q), 'beeldjes', len(q) * .05, 's')


if __name__ == '__main__': main()
