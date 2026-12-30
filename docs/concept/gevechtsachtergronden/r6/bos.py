"""Ronde 6, groep bos: Kruinwoud, Astrazonas, Nevelwoud en Verdronken woud. Elke vorm is gezet (bladbollen, takken, planken), niet uit ruis."""
import numpy as np
from gevechtsachtergronden import Scene, L, W, H, HOR, FOE, ME, yy, xx, schijf, platform, wolk, vrij, heel, clean, noise, wn
PLAT = (schijf(FOE, 2) < 1.04) | (np.roll(schijf(FOE, 2), 8, 0) < 1.04) & (yy > 60) | (schijf(ME, 2) < 1.04)      # hier hoort alleen het platform


def dxw(cx): return (xx - cx + W / 2) % W - W / 2


def bollen(items, tinten, seed, begin=.80, licht=(-.5, -.78, .38), blad=.09, img=None, grof=3.1, rand=True):
    """bladbollen (x, y, rx, ry) van achter naar voren: geschulpte rand, lichtkap linksboven, donkere onderrand. Geeft 0 of tint 1..n (1 = lichtst)"""
    r = np.random.default_rng(seed); t = np.zeros((H, W), int) if img is None else img
    l = np.array(licht) / np.linalg.norm(licht)
    for cx, cy, a, b in items:
        dx, dy = dxw(cx) / a, (yy - cy) / b; hoek = np.arctan2(dy, dx)
        n = max(5, int(round((a + b) * np.pi / grof / 2)))                              # aantal bladpunten langs de rand
        d = np.hypot(dx, dy) / (1 + blad * (np.abs(np.sin(hoek * n / 2 + r.uniform(0, 6))) - .5) * 2)
        m = d < 1; nz = np.sqrt(np.clip(1 - d * d, 0, 1))
        s = dx * l[0] + dy * l[1] + nz * l[2]
        s = s + .12 * np.sin(hoek * n + d * 9)                                          # de overgang tussen twee tinten volgt de bladeren
        q = np.clip(np.floor((begin - s) / 1.35 * tinten), 0, tinten - 1).astype(int)
        if rand: q[(d > 1 - 1.3 / b) & (dx * l[0] + dy * l[1] < .1)] = tinten - 1
        t[m] = 1 + q[m]
    return t


def kruin(cx, cy, rx, ry, seed, maat=.36, plat=0.):
    """bollen die samen een boomkruin vormen; plat = hoeveel de onderkant wordt afgevlakt"""
    r = np.random.default_rng(seed); q = []
    for ring, n in ((.78, max(7, int(rx / ry * 6))), (.42, 5), (0, 1)):
        for k in range(n):
            a = 2 * np.pi * (k + r.uniform(-.2, .2)) / n; x, y = cx + np.cos(a) * rx * ring, cy + np.sin(a) * ry * ring * (1 - plat * (np.sin(a) > 0))
            z = r.uniform(.85, 1.15) * maat; q.append((x, y, z * (rx * .45 + ry * .55), z * ry * 1.05))
    return sorted(q, key=lambda v: v[1])[::1]


def tak(punten, w0, w1, voet=0.):
    """gebogen tak of stam langs punten; geeft masker, dwarspositie (-1 licht, 1 schaduw) en plek langs de tak"""
    p = np.array(punten, float); n = len(p); u = np.linspace(0, n - 1, 26 * (n - 1)); i = np.clip(u.astype(int), 0, n - 2); f = (u - i)[:, None]
    g = lambda k: p[np.clip(k, 0, n - 1)]
    c = .5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * f + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * f ** 2 + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * f ** 3)
    t = u / (n - 1); hw = (w0 + (w1 - w0) * t) / 2 + voet * np.clip(1 - t * 5, 0, 1) ** 2
    best = np.full((H, W), 9.); fx = np.zeros((H, W)); wa = np.zeros((H, W))
    for (x, y), h, k in zip(c, hw, t):
        dx, dy = dxw(x), yy - y; d = np.hypot(dx, dy) / h; m = d < best
        best = np.where(m, d, best); fx = np.where(m, (dx * .85 + dy * .5) / h, fx); wa = np.where(m, k, wa)
    return best < 1, fx, wa


def schors(s, m, fx, st, wa=None, nerf=0):
    """stam in drie tinten (licht, midden, donker) met een paar nerven"""
    s.img[m] = (st + np.where(fx < -.38, 0, np.where(fx < .34, 1, 2)))[m]
    if nerf:
        q = m & (np.abs(fx - .05 - .22 * np.sin(wa * nerf)) < .10) & (np.sin(wa * nerf * 1.7 + 1) > -.2); s.img[q] = st + 2


def stam(s, x, top, voet, w, st, buig=2., fase=0., uit=.55, nerf=True, lobben=5):
    """rechtopstaande stam met uitlopende wortelvoet op de grond"""
    y0 = np.arange(H); c = x + buig * np.sin(y0 / 21 + fase); u = np.clip((y0 - (voet - w * 1.9)) / (w * 1.9), 0, 1); hw = w / 2 + w * uit * u ** 2.6
    dx = dxw(0) * 0 + (xx - c[:, None] + W / 2) % W - W / 2; f = dx / hw[:, None]
    onderrand = voet + w * .13 * np.cos(f * np.pi * lobben / 2) - w * .22 * np.abs(f) ** 2
    m = (np.abs(f) < 1) & (yy >= top) & (yy <= onderrand); g = f + .16 * np.sin(yy * .55 + fase) * (np.abs(f) < .6)
    s.img[m] = (st + np.where(g < -.42, 0, np.where(g < .30, 1, 2)))[m]
    if nerf:
        for a, b, k in ((-.62, .3, 1), (-.05, 1.4, 2), (.12, 3., 2)):                    # groeven volgen de stam en waaieren uit in de wortels
            q = m & (np.abs(dx - (a + .10 * np.sin(yy / 7 + b)) * hw[:, None]) < .55) & (np.sin(yy / 5. + b * 2) > -.35); s.img[q] = st + k


def pol(s, x, y, h, a, b):
    """graspol: vijf sprieten die uitwaaieren, a = licht, b = donker"""
    if h < 4:
        for dx, dy, c in ((0, 0, b), (0, -1, a), (-1, -2, a), (2, -1, b), (1, 0, b), (0, -2, a), (2, -2, a)): s.img[y + dy, (x + dx) % W] = c
        return
    for e, (dx, kort) in enumerate(((-2, 2), (-1, 1), (0, 0), (1, 1), (2, 2))):
        for k in range(max(1, h - kort)):
            X = x + dx + int(np.sign(dx) * (k / max(h, 1)) ** 2 * 2 + .5 * np.sign(dx)); s.img[y - k, X % W] = a if e in (0, 2) or k == h - kort - 1 else b


def groot_blad(s, x, y, l, hoek, br, t, krom=.5, weg=None):
    """breed blad met middennerf; bovenhelft in het licht"""
    p = [(x + np.cos(hoek) * l * u, y + np.sin(hoek) * l * u + krom * l * u * u) for u in np.linspace(0, 1, 40)]
    best = np.full((H, W), 9e9); wa = np.zeros((H, W)); zij = np.zeros((H, W))
    for i, (a, b) in enumerate(p):
        dx, dy = dxw(a), yy - b; d = np.hypot(dx, dy); q = d < best; j = min(i, 38); tx, ty = p[j + 1][0] - p[j][0], p[j + 1][1] - p[j][1]; L_ = np.hypot(tx, ty)
        best = np.where(q, d, best); wa = np.where(q, i / 39, wa); zij = np.where(q, (tx * dy - ty * dx) / L_ * (1 if tx >= 0 else -1), zij)
    br_ = br * np.sin(np.pi * wa ** .75) ** .8 + .3; m = (best < br_) & (wa < .995)
    if weg is not None: m &= ~weg
    s.img[m] = np.where(zij < 0, t, t + 1)[m]; s.img[m & (best > br_ - 1) & (zij > 0)] = t + 2; s.img[m & (best < .6)] = t + 2


def randje(s, p, rand, donker, n=44, diep=2.4, van=0):
    """bladeren of mos hangen geschulpt over de voorrand van een platform"""
    dx = (xx - p[0]) / p[2]; zijk = np.where(np.abs(dx) < .995, p[1] + p[3] * np.sqrt(np.clip(1 - dx * dx, 0, 1)), -99)
    h = np.arcsin(np.clip(dx, -1, 1)) * n / np.pi; lob = diep * np.abs(np.cos(h * np.pi)) ** .6
    d = yy - zijk; s.img[(d >= -1 + van) & (d < lob)] = rand; s.img[(d >= lob) & (d < lob + 1) & (d >= 0)] = donker


def blaadjes(s, p, licht, donker, seed, n=34, bin=.84):
    """kleine bladboogjes, verspreid over een platform; de helft met een donker lijntje eronder"""
    r = np.random.default_rng(seed); al = []
    for _ in range(900):
        x, y = int(p[0] + r.uniform(-1, 1) * p[2]), int(p[1] + r.uniform(-1, 1) * p[3])
        if y > H - 3 or schijf(p)[y, x % W] > bin or any(abs(x - a) < 11 and abs(y - b) < 4 for a, b in al): continue
        al.append((x, y)); b = 2 + (y > p[1] - 4)
        for d in range(-b, b + 1):
            q = y + (abs(d) == b); s.img[q, (x + d) % W] = licht
            if len(al) % 2 and abs(d) < b: s.img[q + 1, (x + d) % W] = donker
        if len(al) >= n: break


# ================================================================ 1. Kruinwoud: boven op de kruinen
def kruinwoud():
    s = Scene('kruinwoud'); s.schaduw = [(70, 138, 62), (128, 98, 56), (24, 62, 62)]
    s.helling = [(0, (58, 140, 222), (78, 62, 146), (8, 12, 46)), (20, (128, 200, 242), (206, 108, 142), (22, 36, 88)), (36, (214, 238, 236), (255, 186, 128), (54, 78, 132)), (47, (246, 250, 222), (255, 226, 164), (90, 118, 160)),
                 (48, (70, 134, 122), (150, 98, 104), (24, 50, 82)), (62, (38, 92, 88), (96, 62, 86), (14, 34, 62)), (84, (18, 56, 60), (52, 36, 66), (8, 20, 44)), (111, (12, 40, 48), (36, 24, 54), (6, 12, 32))]
    s.img[:] = L
    w = s.k([(255, 255, 255), (226, 242, 250), (180, 214, 238)], [(255, 226, 190), (244, 168, 156), (184, 104, 146)], [(94, 112, 170), (62, 80, 138), (40, 54, 108)])
    st = s.k([(110, 178, 236), (150, 208, 242)], [(112, 78, 148), (188, 104, 146)], [(255, 255, 255), (190, 206, 250)])
    r = np.random.default_rng(4)
    for k in range(44):
        x, y = int(r.integers(1, 255)), int(r.integers(16, 30)) if k % 2 else int(r.integers(0, 4))
        if y < 4 or not 120 < x < 170: s.img[y, x] = st + (y > 12)
    for q in ((34, 10, w, 1), (98, 10, w, 0), (150, 9, w, 2), (208, 10, w, 1, -1)): wolk(s, *q)
    # de zee van kruinen: ver weg klein en licht, dichterbij en dieper groter en donkerder
    z = s.k([(122, 184, 150), (84, 150, 132), (54, 116, 112), (34, 86, 88), (22, 64, 68), (15, 48, 54)], [(226, 150, 120), (186, 112, 110), (138, 82, 100), (96, 58, 86), (66, 42, 72), (44, 30, 60)],
            [(56, 86, 128), (40, 66, 108), (28, 50, 88), (18, 36, 70), (12, 26, 54), (8, 16, 40)])
    rij = [(48, 5.5, 3.4, 0), (52.5, 7.5, 4.8, 0), (58.5, 10, 6.6, 1), (66.5, 13, 8.6, 1), (76.5, 16, 10.6, 2), (88.5, 19.5, 13, 2), (103, 23, 16, 3), (118, 27, 17, 3)]
    def zee(x, y, a, b, t0):
        """verre kruin: het vlak is het verloop zelf, met een geschulpte rand, een lichte kap linksboven, een donkere onderkant en een paar bladboogjes"""
        dx, dy = dxw(x) / a, (yy - y) / b; h = np.arctan2(dy, dx); n = max(7, int((a + b) * .52)); d = np.hypot(dx, dy) / (.97 + .055 * np.abs(np.sin(h * n / 2 + x)))
        m = d < 1; s.img[m] = L; s.img[m & (yy < HOR)] = z + t0; li = -dx * .38 - dy * .92
        s.img[m & (d > 1 - 1.5 / b)] = z + t0 + 2; s.img[m & (d > 1 - 1.5 / b) & (li > .0)] = z + t0 + 1
        s.img[m & (li < -.52) & (d > .62)] = z + t0 + 2; s.img[m & (li > .56 + .05 * np.cos(h * n)) & (d > .55)] = z + t0
        if b > 6:
            for k in range(int(a / 2.6)):
                u, v = r.uniform(-.6, .55), r.uniform(-.35, .5); X, Y = int(x + u * a), int(y + v * b)
                for e in (-2, -1, 0, 1, 2):
                    if 0 <= Y + (abs(e) == 2) < H and m[Y + (abs(e) == 2), (X + e) % W]: s.img[Y + (abs(e) == 2), (X + e) % W] = z + t0 + (1 if v < .1 else 2)
    def zeerij(i):
        y, a, b, t0 = rij[i]; n = int(round(W / (a * 1.72)))
        for k in r.permutation(n): zee((k + .5 * (i % 2)) * W / n + r.uniform(-.1, .1) * a, y + r.uniform(-.12, .12) * b, a * r.uniform(.95, 1.1), b * r.uniform(.95, 1.08), t0)
    for i in range(4): zeerij(i)
    br = s.k([(214, 160, 104), (156, 104, 74), (96, 62, 60)], [(240, 164, 96), (166, 94, 72), (92, 52, 62)], [(88, 88, 112), (56, 56, 84), (30, 32, 58)])
    K = dict(roze=[(255, 206, 190), (240, 154, 150), (200, 104, 122), (134, 66, 98)], teal=[(140, 218, 166), (76, 172, 142), (42, 124, 118), (24, 82, 90)],
             goud=[(250, 226, 112), (220, 178, 66), (170, 126, 54), (112, 80, 50)], groen=[(190, 236, 96), (118, 194, 70), (66, 142, 68), (34, 94, 66)])
    av = dict(roze=[(255, 206, 160), (246, 142, 130), (190, 86, 114), (112, 50, 90)], teal=[(176, 204, 150), (100, 156, 142), (66, 108, 124), (48, 62, 98)],
              goud=[(255, 226, 116), (248, 170, 70), (188, 106, 62), (110, 62, 60)], groen=[(244, 214, 98), (176, 172, 78), (106, 118, 78), (58, 72, 76)])
    na = dict(roze=[(150, 130, 178), (108, 90, 148), (72, 60, 114), (42, 38, 82)], teal=[(82, 140, 162), (48, 100, 130), (28, 68, 100), (16, 42, 72)],
              goud=[(176, 162, 116), (126, 114, 100), (82, 76, 90), (44, 44, 72)], groen=[(98, 154, 128), (58, 110, 106), (32, 74, 86), (18, 46, 66)])
    c = {n: s.k(K[n], av[n], na[n]) for n in K}
    def boom(naam, x, y, a, b, sd, voet, dik):
        m, fx, wa = tak([(x + 1, voet), (x, y + b + 4), (x, y)], dik, dik * .8)
        for m_ in (m,): schors(s, m_ & (yy < voet), fx, br)
        s.img[m & (yy > voet - 5) & (yy < voet)] = br + 2
        for g_ in (-1, 1):
            m, fx, wa = tak([(x, y + b + 5), (x + g_ * a * .28, y + b * .75), (x + g_ * a * .5, y + b * .3)], dik * .5, dik * .3); schors(s, m, fx, br)
        t = bollen(kruin(x, y, a, b, sd, .40, .35), 4, sd, .98); m = t > 0; s.img[m] = (c[naam] + t - 1)[m]
    def brug(x0, y0, x1, y1, zak):
        """houten bruggetje met touwleuning, zoals op de kaart"""
        n = abs(x1 - x0) + 1
        for k in range(n):
            u = k / (n - 1); x = (x0 + k) % W; y = int(round(y0 + (y1 - y0) * u + zak * 4 * u * (1 - u)))
            s.img[y, x] = br + 2 if k % 4 == 3 else br; s.img[y + 1, x] = br + 2 if k % 4 == 3 else br + 1; s.img[y + 2, x] = br + 2
            s.img[y - 4 + int(round(1.0 * 4 * u * (1 - u))), x] = br + 1
            if k % 8 == 3: s.img[y - 4:y, x] = br + 1
    boom('goud', 228, 33, 21, 11, 7, 62, 5); boom('groen', 142, 38, 15, 8, 11, 57, 4)
    brug(155, 37, 209, 33, 5)
    boom('teal', 20, 36, 27, 14, 3, 74, 8); boom('roze', 91, 39, 27, 15, 5, 82, 9)
    for i in range(4, len(rij)): zeerij(i)
    zee(141, 60, 10, 6, 1); zee(229, 63, 12, 7, 1)
    brug(44, 38, 67, 40, 3); brug(115, 41, 130, 39, 2)
    g = c['groen']
    for p, sd in ((FOE, 9), (ME, 12)):
        rok = [(p[0] + p[2] * .97 * np.sin(h), p[1] + p[3] * np.cos(h) * .97 + 1.5, 5.6, 5.2) for h in np.linspace(-1.5, 1.5, 21)]       # de rand van de kruin hangt als bladtrossen omlaag
        t = bollen(sorted(rok, key=lambda q: q[1]), 4, sd, licht=(-.4, -.7, .3)); m = t > 0
        s.img[np.roll(m, 2, 0) & (yy > p[1])] = z + 5; s.img[m] = (g + np.maximum(t - 1, 1))[m]
        f = schijf(p); s.img[f < 1] = g + 1; s.img[(f < 1) & (f > .93)] = g
        blaadjes(s, p, g, g + 2, sd)
    s.banden = [(0, 3, 0), (16, 0, 0)]
    s.deeltjes = (9, 5, 1, 7, [(250, 170, 164), (255, 190, 130), (150, 134, 190)])
    return s


# ================================================================ 2. Astrazonas: een open plek in het diepste woud, met de sterrenkijker
def astrazonas():
    s = Scene('astrazonas'); s.schaduw = [(34, 78, 70), (52, 40, 70), (14, 30, 52)]
    s.helling = [(0, (14, 30, 92), (40, 18, 84), (4, 4, 28)), (20, (26, 74, 142), (112, 40, 116), (10, 14, 60)), (38, (62, 150, 182), (214, 92, 116), (24, 40, 104)), (47, (146, 220, 200), (255, 168, 116), (52, 84, 148)),
                 (48, (70, 140, 96), (128, 92, 92), (28, 66, 88)), (66, (46, 108, 82), (92, 68, 84), (18, 48, 72)), (111, (18, 60, 60), (44, 34, 62), (8, 22, 44))]
    s.img[:] = L; r = np.random.default_rng(21)
    # sterren en melkweg: overdag al zichtbaar, zo donker is het hier
    sr = s.k([(236, 250, 255), (150, 206, 236), (84, 140, 200)], [(255, 240, 220), (238, 170, 180), (150, 84, 144)], [(255, 255, 255), (178, 200, 255), (74, 88, 160)])
    s.kring(sr, 3, 22)
    mw = s.k([(24, 58, 128), (40, 92, 160), (76, 142, 194)], [(74, 30, 104), (122, 50, 126), (190, 92, 142)], [(20, 24, 78), (42, 42, 116), (88, 82, 170)])
    q = []
    for k in range(26):                                                   # melkweg: een schuine baan van bollen, steeds smaller
        u = k / 25; q.append((60 + u * 150, 36 - u * 34 + 3 * np.sin(k * 1.3), 8 + 4 * np.sin(k * .9) + 3 * np.sin(u * np.pi), 4.5 + 2 * np.sin(k * 1.7)))
    for i, gr in enumerate((1.35, .85, .42)):
        for x, y, a, b in q: s.img[((dxw(x) / (a * gr)) ** 2 + ((yy - y) / (b * gr)) ** 2 < 1) & (yy < 44)] = mw + i
    for k in range(120):
        x, y = int(r.integers(1, 255)), int(r.integers(1, 42)); s.img[y, x] = sr + k % 3
        if k % 12 == 0:
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)): s.img[y + b, (x + a) % W] = sr + k // 12 % 3
    # bosrand rond de open plek: losse ronde bomen met struiken ervoor
    v = s.k([(66, 142, 130), (40, 108, 110), (22, 76, 88)], [(176, 90, 108), (124, 60, 94), (78, 40, 76)], [(42, 78, 124), (26, 54, 96), (14, 34, 70)])
    n = s.k([(110, 188, 92), (50, 128, 76), (24, 88, 68), (14, 58, 56), (8, 38, 44)], [(222, 164, 92), (132, 112, 80), (84, 74, 78), (52, 44, 66), (30, 24, 48)], [(74, 128, 138), (38, 84, 104), (20, 54, 78), (12, 34, 58), (6, 18, 38)])
    s.img[38:HOR + 2] = v + 2
    for i in r.permutation(11):
        x = i * 256 / 11 + r.uniform(-3, 3); u = np.abs(((x - 126 + 128) % 256 - 128) / 128); y = 39 - 9 * u
        t = bollen([(x - 7, y + 3, 8, 7), (x + 7, y + 4, 8, 7), (x, y - 2, 9.5, 7.5), (x - 4, y + 7, 9, 6), (x + 6, y + 8, 8, 6)], 3, 70 + i, grof=4.2); m = (t > 0) & (yy < HOR + 1); s.img[m] = (v + t - 1)[m]
    t = bollen([(k * 256 / 21 + r.uniform(-2, 2), 49 + r.uniform(-1, .6), r.uniform(7, 10), r.uniform(4, 6)) for k in r.permutation(21)], 4, 5, grof=4.2); m = (t > 0) & (yy < HOR + 4); s.img[m] = (v + np.clip(t - 1, 1, 2))[m]
    st = s.k([(134, 116, 92), (86, 74, 74), (48, 44, 58)], [(176, 100, 92), (112, 62, 80), (62, 36, 62)], [(72, 84, 118), (44, 52, 86), (22, 26, 54)])
    # zandpad van de deur naar voren, dan gras met plukken
    pd = s.k([(152, 140, 100), (108, 104, 80)], [(190, 124, 104), (130, 84, 88)], [(72, 84, 116), (48, 60, 92)])
    py = np.arange(H); pc = np.interp(py, [53, 57, 62, 70, 80, 92, 102, 111], [126, 118, 108, 99, 99, 111, 134, 160]); pc = np.convolve(np.pad(pc, 2, 'edge'), np.ones(5) / 5, 'valid'); pw = np.interp(py, [56, 111], [3.5, 15])
    f = (xx - pc[:, None] + .9 * np.sin(yy * .9) + .6 * np.sin(yy * .37)) / pw[:, None]; m = (np.abs(f) < 1) & (yy > 52) & ~PLAT; s.img[m] = pd; s.img[m & (f > .55)] = pd + 1; s.img[m & (np.abs(f) > 1 - 1 / pw[:, None])] = pd + 1
    paden = m
    for k in range(230):
        x, y = int(r.integers(0, 256)), int(r.integers(HOR + 7, 110)); h = 3 + (y > 72) + (y > 90)
        if (PLAT | paden)[max(0, y - 6):y + 2, max(0, x - 5):x + 6].any() or (s.img[max(0, y - 5):y + 3, max(0, x - 6):x + 7] != L).any(): continue
        pol(s, x, y, h, n + 1 if y < 80 else n + 2, n + 2 if y < 80 else n + 3)
    # de sterrenkijker van Astrazonas
    kx, ky = 126, 28
    bl = s.k([(150, 214, 232), (62, 146, 178), (34, 98, 144), (20, 60, 104)], [(246, 176, 170), (150, 104, 150), (92, 64, 126), (54, 38, 92)], [(150, 190, 240), (76, 116, 190), (44, 70, 140), (24, 38, 92)])
    go = s.k([(250, 238, 180), (214, 180, 112), (150, 112, 78)], [(255, 226, 166), (236, 158, 104), (164, 94, 82)], [(196, 196, 208), (134, 132, 164), (82, 80, 118)])
    licht = s.k([(255, 240, 160)], [(255, 236, 150)], [(255, 226, 130)])
    d = np.hypot(xx - kx, yy - ky) / 15.5
    m = (np.abs(xx - kx) <= 15) & (yy >= ky + 4) & (yy <= 51 + 2 * np.sqrt(np.clip(1 - ((xx - kx) / 15.5) ** 2, 0, 1)))      # houten trommel
    s.img[m] = go + 2; s.img[m & (xx < kx - 7)] = go + 1; s.img[m & (xx > kx + 9)] = st + 1; s.img[m & ((xx - kx) % 5 == 0)] = st + 1
    m = (np.abs(xx - kx) < 3.5) & (yy > 42) & (yy < 54) & ((yy > 44) | (np.abs(xx - kx) < 2.5)); s.img[m] = st + 1; s.img[m & (np.abs(xx - kx) < 2.5) & (yy > 44)] = licht
    m = (d < 1) & (yy <= ky + 5); li = -(xx - kx) / 15.5 * .55 - (yy - ky) / 15.5 * .7 + .5 * np.sqrt(np.clip(1 - d * d, 0, 1)) - .22
    s.img[m] = np.where(li > .62, bl, np.where(li > .05, bl + 1, np.where(li > -.45, bl + 2, bl + 3)))[m]
    s.img[(d < 1) & (d > .93) & (li < .3) & (yy <= ky + 5)] = bl + 3
    sp = m & (np.abs((xx - kx - 3) - .12 * (yy - ky) ** 2 * .12) < 3) & (yy < ky + 3); s.img[sp] = bl + 3; s.img[sp & np.roll(~sp, 1, 1)] = go + 1; s.img[sp & np.roll(~sp, -1, 1)] = go + 1
    m, fx, wa = tak([(kx + 3, ky - 6), (kx + 8, ky - 14), (kx + 12, ky - 21)], 5, 7); s.img[m] = (go + np.where(fx < -.3, 0, np.where(fx < .35, 1, 2)))[m]
    s.img[m & (np.abs(wa - .62) < .07)] = st + 1
    rg = np.hypot((xx - kx) / 20., (yy - ky - 5) / 5.); rg2 = np.hypot((xx - kx) / 20., (yy - ky - 7.5) / 5.); bin_ = np.hypot((xx - kx) / 15., (yy - ky - 3.6) / 3.2)      # de gouden ring
    s.img[(rg2 < 1) & (yy > ky + 5)] = go + 2; m = (rg < 1) & ((bin_ > 1) | (yy > ky + 6)) & (yy > ky + 1); s.img[m] = go + 1; s.img[m & ((rg > .86) & (yy > ky + 5) | (xx < kx - 8))] = go
    # reuzenstammen en bladerdak als lijst
    for q in ((212, -1, 52, 6, st, 1.5, 1., .5, False, 3), (40, -1, 61, 9, st, 2., 4., .55, True, 4), (6, -1, 84, 19, st, 2., 2., .42, True, 5)): stam(s, *q)
    q = []
    for k in range(28):
        x = k * 256 / 28; u = np.abs(((x - 126 + 128) % 256 - 128) / 128); y = -5 + 23 * u ** 2.4
        for h in (0, 1, 2) if u > .5 else (0,): q.append((x + r.uniform(-3, 3), y - 7 * h + r.uniform(-2, 2), r.uniform(10, 13), r.uniform(7, 8.5)))
    q = [q[i] for i in r.permutation(len(q))]; q.sort(key=lambda a: -a[1]); t = bollen(q, 5, 6, licht=(-.45, -.7, .3), grof=4.4); m = t > 0; s.img[m] = (n + np.array([0, 1, 2, 2, 3, 4])[t])[m]
    for x, l in ((58, 11), (66, 6), (186, 9), (193, 14), (222, 7), (24, 13)):           # lianen met blaadjes
        y = np.nonzero(m[:, x])[0].max()
        for k in range(1, l): s.img[y + k, x + int(1.2 * np.sin(k / 3))] = n + 3; s.img[y + k, x + int(1.2 * np.sin(k / 3)) + (1 if k % 4 == 1 else -1 if k % 4 == 3 else 0)] = n + 2
    for q in ((28, 98, 15, -.5, 3.4), (27, 98, 18, -1.15, 3.6), (26, 98, 17, -1.8, 3.4), (24, 98, 15, -2.5, 3.4)): groot_blad(s, *q, n + 1, .45, PLAT)
    # lichtjes in het gras: dezelfde fonkelkring als de sterren
    for k in range(60):
        x, y = int(r.integers(2, 250)), int(r.integers(HOR + 8, 108))
        if (s.img[y - 1:y + 2, x - 1:x + 3] == L).all() and np.isin(s.img[y // 8 * 8:y // 8 * 8 + 8, x // 8 * 8:(x + 1) // 8 * 8 + 8], [L, *range(n + 1, n + 4), *range(sr, sr + 3)]).all(): s.img[y, x:x + 1 + (y > 70)] = sr + k % 3
    for p, sd in ((FOE, 9), (ME, 12)):
        platform(s, p, (n, n + 1, st + 1, n + 4), sd); randje(s, p, n + 1, n + 3, 46, 2.6); blaadjes(s, p, n, n + 2, sd, 26)
    s.banden = [(0, 0, 0)]
    s.deeltjes = (2, -4, 2, 9, [(190, 240, 255), (255, 214, 190), (190, 214, 255)])
    return s



# ================================================================ 3. Nevelwoud: een kromme oude boom boven stromende mist
def nevelwoud(zon=((221, 13, 12.5, 7.5),), warm=((255, 246, 216), (254, 220, 196))):
    """zon = midden x, y, halo en schijf"""
    s = Scene('nevelwoud'); s.schaduw = [(116, 168, 148), (150, 118, 130), (42, 74, 98)]
    s.helling = [(0, (176, 218, 220), (196, 152, 176), (34, 58, 96)), (24, (214, 240, 232), (240, 196, 186), (62, 96, 136)), (47, (238, 250, 242), (255, 226, 200), (108, 146, 176)),
                 (48, (226, 246, 232), (250, 216, 194), (100, 138, 168)), (62, (178, 222, 194), (212, 172, 168), (66, 106, 136)), (86, (136, 194, 168), (170, 132, 146), (44, 82, 112)), (111, (96, 160, 146), (126, 96, 122), (28, 60, 90))]
    bij = lambda y, t: np.array([np.interp(y, [h[0] for h in s.helling], [h[1 + t][i] for h in s.helling]) for i in range(3)])
    s.img[:] = L; r = np.random.default_rng(33)
    # bleke zon (of maan) in de nevel
    zo = s.k([(255, 255, 246), (242, 252, 240)], [*warm], [(236, 246, 252), (110, 148, 180)])
    for zx, zy, r1, r0, *_ in zon: d = np.hypot(xx - zx, yy - zy); s.img[d < r1] = zo + 1; s.img[d < r0] = zo
    # drie diepten bomen: hoe verder, hoe meer de nevel ze opslokt
    diep = [(np.array(a), np.array(b), np.array(c)) for a, b, c in (((40, 96, 112), (104, 66, 104), (10, 30, 58)),)][0]
    meng = lambda f: [tuple(diep[t] * f + bij(34, t) * (1 - f)) for t in range(3)]
    ver = [meng(f) for f in (.14, .24, .36, .50, .64)]; v = s.k(*[[c[t] for c in ver] for t in range(3)])
    def nevelboom(x, voet, hoog, br, lagen, i, dik):
        """hoge boom met platte bladschermen op verspringende takken; de voet lost op in de mist"""
        top = voet - hoog; m, fx, wa = tak([(x, voet), (x + r.uniform(-2, 2), voet - hoog * .5), (x, top)], dik, dik * .5); s.img[m & (yy <= voet)] = v + i + 1
        for k in range(lagen):
            u = k / max(lagen - 1, 1); y = top + 3 + (1 - u) * hoog * .42; b = br * (.62 + .38 * u) ; o = (0 if k == lagen - 1 else (-1) ** k * br * .55)
            if o:
                m, fx, wa = tak([(x, y + 7), (x + o * .6, y + 3), (x + o, y + 1)], dik * .6, 1.4); s.img[m] = v + i + 1
            t = bollen([(x + o - b * .55, y + 1, b * .5, b * .30), (x + o + b * .55, y + 1, b * .5, b * .30), (x + o, y - .5, b * .66, b * .44)], 2, int(r.integers(999)), blad=.07, rand=False); q = t > 0; s.img[q] = (v + i + t - 1)[q]
    for k in range(13):
        x = k * 256 / 13 + r.uniform(-4, 4)
        if abs(x - 221) > 19: nevelboom(x, 46, r.uniform(30, 42), r.uniform(8, 11), 3, 0, 2.4)
    for x, h, b in ((18, 44, 15), (46, 36, 12), (157, 38, 13), (188, 45, 15), (250, 40, 13)): nevelboom(x, 47, h, b, 3, 2, 4)
    # stromende mist: slierten in vijf tinten die van opzij doorlopen (kleurkring), voor de voeten van de bomen langs
    mk = [np.array([bij(47, t) * f + bij(30, t) * (1 - f) if t < 2 else bij(47, t) * f + bij(26, t) * (1 - f) for f in (1., .72, .45, .2, .45, .72)]) for t in range(3)]
    mi = s.k(*[[tuple(c) for c in mk[t]] for t in range(3)]); s.kring(mi, 6, 14)
    x = np.arange(W); w1 = 2 * np.pi * x / W
    for yc, dik, f, ph in ((36, 3.0, 3, .4), (41, 4.2, 2, 2.2), (47, 5.4, 3, 4.1)):
        mid = yc + 1.6 * np.sin(w1 * f + ph) + .8 * np.sin(w1 * (f + 4) + ph * 2); d_ = dik * np.clip(.35 + .9 * np.sin(w1 * (f + 1) + ph * 3) + .5 * np.sin(w1 * (f * 2 + 3)), 0, 1.25)
        m = np.abs(yy - mid) < d_
        s.img[m] = (mi + np.floor(xx * 24 / W + (yy - mid) * .45 + .5 * np.sin(w1 * 5)).astype(int) % 6)[m]
    m = (yy >= 47) & (s.img != L) & ~((s.img >= mi) & (yy < 53)); s.img[m] = L
    for zx, zy, r1, r0, *laag in zon:                                        # lage avondzon: heel boven de mist, onderaan verdwijnt hij in de slierten
        if laag:
            d = np.hypot(xx - zx, yy - zy); vrij_ = ((s.img == L) | (s.img >= mi) | (s.img >= v) & (s.img < v + 2) | (s.img >= zo) & (s.img < zo + 2)) & (yy < laag[0] + 1.1 * np.sin(xx * .3))
            s.img[vrij_ & (d < r1)] = zo + 1; s.img[vrij_ & (d < r0)] = zo; s.img[~vrij_ & (yy > laag[0] - 4) & (s.img >= zo) & (s.img < zo + 2)] = L
    m = (s.img >= v) & (s.img < v + 5); s.img[m & ~heel(m, 60)] = L          # geen losse stukjes stam tussen de slierten
    ro = s.k([(200, 212, 210), (146, 162, 168), (100, 116, 130), (64, 78, 98)], [(232, 196, 190), (178, 138, 152), (124, 92, 120), (80, 58, 90)], [(116, 138, 170), (76, 98, 134), (48, 66, 102), (28, 42, 74)])
    g = s.k([(206, 242, 200), (150, 210, 172), (92, 166, 146), (50, 118, 122), (28, 80, 98)], [(250, 220, 184), (212, 164, 160), (156, 112, 136), (104, 70, 108), (68, 46, 86)], [(104, 150, 164), (66, 110, 136), (42, 80, 110), (24, 54, 84), (12, 32, 60)])
    # kromme oude boom
    st = s.k([(150, 142, 128), (104, 96, 100), (66, 60, 76), (40, 38, 56)], [(210, 150, 140), (150, 98, 112), (96, 60, 86), (58, 36, 64)], [(84, 100, 130), (54, 68, 98), (32, 42, 70), (18, 26, 48)])
    for p_, a, b, vt in (([(97, 75), (97, 60), (108, 48), (104, 34), (88, 24), (80, 12)], 14, 6, 0), ([(106, 40), (118, 30), (132, 25), (142, 16)], 6, 3, 0), ([(92, 27), (104, 18), (110, 8)], 5, 3, 0), ([(84, 20), (70, 20), (58, 14)], 4, 2.5, 0),
                         ([(96, 70), (87, 73), (79, 78), (72, 78)], 8, 2, 0), ([(100, 70), (106, 76), (109, 80), (111, 84)], 7, 2, 0), ([(95, 73), (91, 79), (84, 84)], 7, 2, 0), ([(99, 73), (100, 80), (97, 86)], 7, 2, 0)):
        m, fx, wa = tak(p_, a, b, vt); schors(s, m, fx, st, wa, 23 if a > 10 else 0)
    k_ = s.k([(120, 196, 172), (66, 148, 146), (36, 104, 120), (20, 70, 92)], [(236, 172, 148), (176, 108, 130), (118, 70, 110), (74, 44, 84)], [(72, 122, 154), (44, 86, 124), (26, 58, 94), (14, 36, 66)])
    for x_, y_, a, b, sd in ((56, 13, 18, 6.5, 1), (112, 5, 21, 7.5, 3), (81, 8, 23, 8, 2), (143, 13, 18, 6.5, 4)):
        bl = [(x_ + u * a * .74, y_ + 1.5, a * .34, b * .72) for u in (-1, 1, -.5, .5, 0)] + [(x_ + u * a * .5, y_ - b * .28, a * .36, b * .70) for u in (1, -1, .1)]
        t = bollen(bl, 4, 90 + sd, blad=.08, grof=3.6, rand=False); m = t > 0; t[m & ~np.roll(m, -1, 0)] = 4; s.img[m] = (k_ + t - 1)[m]
        for h in range(5):                                                 # baardmos hangt onder de kruin
            X = int(x_ + (h - 2) * a * .36 + r.uniform(-1.5, 1.5)); on = np.nonzero(m[:, X % W])[0]
            if len(on):
                for j in range(1, int(r.integers(3, 9))): s.img[on.max() + j, (X + (j // 3) % 2) % W] = k_ + 1 + (j % 3 == 2)
    # bemoste keien van de kaart
    for x_, y_, a, b in ((24, 71, 11, 8), (37, 75, 6, 4.5), (62, 61, 6, 4.5), (242, 97, 0, 0)):
        if a:
            for q in ((x_, y_, a, b),): 
                t = bollen([q], 4, 3, blad=.03, rand=False); m = (t > 0) & (yy < y_ + b * .62); s.img[m] = (ro + t - 1)[m]
                s.img[m & (yy < y_ - b * .52 + 1.2 * np.cos((xx - x_) * 1.1))] = g + 1; s.img[m & (yy < y_ - b * .78)] = g; v_ = np.roll(m, 1, 0) & ~m & (yy > y_); s.img[v_] = g + 3
    # gras en varens
    for k in range(260):
        x_, y_ = int(r.integers(0, 256)), int(r.integers(HOR + 8, 111)); h = 3 + (y_ > 70) + (y_ > 90)
        if PLAT[max(0, y_ - 6):y_ + 2, max(0, x_ - 5):x_ + 6].any() or 86 < y_ < 107 or (s.img[max(0, y_ - 5):y_ + 3, max(0, x_ - 6):x_ + 7] != L).any(): continue
        pol(s, x_, y_, h, g + 1 + (y_ < 66), g + 2 + (y_ > 74))
    # grondmist tussen de platforms, eigen band
    gm = s.k([(224, 246, 232), (190, 228, 208), (156, 206, 184)], [(244, 206, 188), (218, 176, 172), (188, 146, 156)], [(112, 154, 178), (78, 118, 148), (56, 94, 126)])
    for x_, y_, a in ((6, 95, 24), (54, 98, 30), (104, 95, 26), (152, 98, 28), (206, 95, 30)):
        n_ = 9; m = np.zeros((H, W), bool); li = m.copy()
        for k in range(n_):
            u = 2 * k / (n_ - 1) - 1; h = (1 - u * u) ** .7 * (4.6 if k % 2 else 3.) + 1; e = np.hypot(dxw(x_ + u * a) / (a * .24), (yy - y_ + h * .25) / h); m |= e < 1
            e2 = np.hypot((dxw(x_ + u * a) + 1.) / (a * .22), (yy - y_ + h * .55) / (h * .72)); li |= e2 < 1
        m &= (yy <= y_ + 1) & (yy >= 89) & (yy < 100); s.img[m] = gm + 1; s.img[m & li] = gm; s.img[m & (yy >= y_)] = gm + 2
    for p, sd in ((FOE, 9), (ME, 12)):
        platform(s, p, (g, g + 1, ro + 2, g + 3), sd); randje(s, p, g + 1, g + 2, 34, 2.6); blaadjes(s, p, g, g + 2, sd, 26)
    s.banden = [(0, 0, 0), (89, 3, 0), (100, 0, 0)]
    s.deeltjes = (5, 1, 2, 9, [(255, 255, 255), (255, 236, 220), (190, 216, 240)])
    return s


def nevelwoud_2():
    """zelfde beeld, met de zon 's avonds laag in de mist en 's nachts de maan links boven; rustiger mist, geen deeltjes"""
    kl = ((255, 232, 148), (255, 198, 142)); s = nevelwoud(warm=kl); s.naam = 'nevelwoud_2'
    s.anders = {1: nevelwoud(((131, 34, 15.5, 10.5, 43),), kl).img, 2: nevelwoud(((41, 6, 8.5, 5.2),), kl).img}
    s.kringen = [(q, 28) for q, _ in s.kringen]; s.zacht = True; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3)
    return s


# ================================================================ 4. Verdronken woud: vlonders over het water tussen bomen die in het water staan
def steiger(s, ho, sp, gl, g):
    """vlonder (ronde 3): loopt recht naar het verdwijnpunt (76, 48) op de horizon en komt aan op een grasveldje in het water.
    Alles hangt aan d = y - 48: breedte, dikte, paalhoogte en tussenruimte worden naar achteren evenredig kleiner"""
    vx, lk, rk, eind = 76, .9, 1.2, 62
    li = lambda d: int(round(vx + lk * d)); re_ = lambda d: int(round(vx + rk * d))
    # grasveldje met zandrand, zoals de eilandjes op de kaart
    ex, ey, ea, eb = 89, 59.5, 16, 3.3; e = lambda k=0, u=0: ((xx - ex) / (ea + u)) ** 2 + ((yy - ey - k) / (eb + u * .3)) ** 2 < 1
    s.img[e(3, 1)] = sp + 2; s.img[e(2)] = ho + 3; s.img[e(1)] = ho + 1; s.img[e()] = g + 1
    s.img[e() & ~np.roll(e(), 1, 0)] = g; s.img[e() & ~np.roll(e(), -1, 0) & (xx > ex)] = g + 2
    # palen links: staan zichtbaar in het water; achter het dek, dus eerst
    palen = [40, 28.7, 22.4, 18.3]                                          # vaste afstand in de diepte: 1/d loopt met gelijke stappen op
    for d in palen:
        b = max(1, int(round(d * .075))); x0 = li(d) - b + 1; y0 = int(round(48 + d)); wl = int(round(y0 + d * .30))
        rg = ((xx - x0 - (b - 1) / 2) / (b * .5 + 2 + d * .05)) ** 2 + ((yy - wl) / (.8 + d * .028)) ** 2
        s.img[(rg < 1.25) & (yy >= wl - 1) & ~PLAT] = gl + 1; s.img[(rg < .45) & ~PLAT] = sp + 2
        for y in range(wl + 1, wl + 1 + int(d * .22)):
            if (y - wl) % 3: s.img[y, x0:x0 + b] = sp + 2
        s.img[y0:wl + 1, x0:x0 + b] = ho + 2; s.img[y0:wl + 1, x0] = ho + 1 if b > 1 else ho + 2
        if b > 2: s.img[y0:wl + 1, x0 + b - 1] = ho + 3
    # zijkant van de linkerbalk, dan het dek
    for x in range(li(eind - 48), li(66)):
        d = (x - vx) / lk; y0 = int(round(48 + d)); t = max(1, int(round(d * .085)))
        for k in range(1, t + 2):
            if y0 + k < H: s.img[y0 + k, x] = ho + 3 if k == t + 1 else ho + 2
    naden, y = set(), 112
    for st_ in (6, 6, 5, 5, 4, 4, 3, 3, 3, 3, 2, 2, 2, 2, 2): y -= st_; naden.add(y)
    for y in range(eind, H):
        a, b = li(y - 48), re_(y - 48); s.img[y, a:b + 1] = ho + 2 if y in naden else ho if y - 1 in naden and y > 80 else ho + 1
        rand = 2 if y > 84 else 1
        s.img[y, a:a + rand] = ho; s.img[y, b - rand + 1:b + 1] = ho + 2; s.img[y, b] = ho + 3 if y > 70 else ho + 2       # lichte balk links, donkere balk rechts
        if y > 84: s.img[y, a + rand] = ho + 2                                                                              # schaduwlijntje langs de balk
    # paalkoppen boven het dek, links en rechts tegenover elkaar
    for d in palen:
        b = max(1, int(round(d * .075))); y0 = int(round(48 + d)); h = max(2, int(round(d * .13)))
        for x0 in (li(d) - b + 1, re_(d)):
            s.img[y0 - h:y0 + 1, x0:x0 + b] = ho + 2; s.img[y0 - h:y0 + 1, x0] = ho + 1; s.img[y0 - h, x0:x0 + b] = ho


def loopbrug(s, ho, g):
    """loopbrug (ronde 4): ligt recht in beeld, op gelijke hoogte met het verre platform en in precies hetzelfde hout: licht randje, voegen om de
    zeven beeldpunten die doorlopen in de zijkant (5 dik), schaduw eronder (3) en dezelfde poten. Komt aan op een grasveldje"""
    x0, voor, achter = 80, 70, 62; ex, ey, ea, eb = 71, 65, 18, 6; e = lambda k=0, u=0: ((xx - ex) / (ea + u)) ** 2 + ((yy - ey - k) / (eb + u * .3)) ** 2 < 1
    s.img[e(4, 1)] = g + 4; s.img[e(3)] = ho + 3; s.img[e(2)] = ho + 2; s.img[e(1)] = ho + 1                       # zandrand van de kaart, met schaduw op het water
    s.img[e()] = g + 1; s.img[e() & ~np.roll(e(), 1, 0)] = g; s.img[e() & ~np.roll(e(), -1, 0) & (xx > ex - 8)] = g + 2
    for x, y in ((59, 66), (66, 68), (73, 66)):                              # drie graspolletjes
        for dx, dy, c in ((-1, -1, g), (0, 0, g + 2), (1, -2, g), (1, -1, g + 2), (2, 0, g + 2), (3, -1, g)): s.img[y + dy, x + dx] = c
    for p in (87, 106): s.img[voor + 9:voor + 12, p:p + 4] = [ho + 2, ho + 2, ho + 3, ho + 3]
    X = slice(x0, 122); naad = (xx % 7 == 0) & (xx > x0 + 2); na = np.roll(naad, 1, 1)
    vak = np.zeros((H, W), bool); vak[achter:voor + 1, X] = True; zij = np.zeros((H, W), bool); zij[voor + 1:voor + 6, X] = True
    s.img[voor + 6:voor + 9, X] = g + 4; s.img[zij] = ho + 2; s.img[zij & naad] = ho + 3
    s.img[vak] = ho + 1; s.img[vak & na] = ho; s.img[vak & naad] = ho + 2; s.img[achter, X] = s.img[voor, X] = ho; s.img[achter:voor + 1, x0] = ho


def golven(s, gl, seed=74):
    """bewegend water (ronde 4): het vlak zelf staat stil. Gebogen golflijntjes gaan twee beeldlijnen op en neer (rij 0, 1, 2, 1, om en om in tegenfase),
    in drie zones omdat het water naar voren donkerder wordt; onder het licht liggen streepjes die glinsteren"""
    r = np.random.default_rng(seed); zone = []
    bij = lambda y, t: np.array([np.interp(y, [h[0] for h in s.helling], [h[1 + t][i] for h in s.helling]) for i in range(3)])
    for y0, y1 in ((56, 72), (72, 88), (88, 112)):
        uit = [bij((y0 + y1) / 2, t) * .97 for t in range(3)]; aan = [bij((y0 + y1) / 2, t) * .46 + np.array(s.kleur[gl + 1][t]) * .54 for t in range(3)]
        a = s.k(*[[aan[t], uit[t], uit[t], uit[t]] for t in range(3)]); b = s.k(*[[uit[t], aan[t]] for t in range(3)]); s.kring(a, 4, TEMPO4); s.kring(b, 2, TEMPO4); zone.append((y0, y1, a, b))
    vol = lambda y, x, n: len(set(np.unique(s.img[y // 8 * 8:y // 8 * 8 + 8, x // 8 * 8:x // 8 * 8 + 8])) | set(n)) <= 14
    vrij_ = lambda y0, y1, x0, x1: y1 <= H and (s.img[y0:y1, np.arange(x0, x1) % W] == L).all() and not PLAT[y0:y1, np.arange(x0, x1) % W].any()
    n = 0
    for y0, y1, a, b in zone:
        for k in range(1500):
            y = int(r.integers(y0 + (y0 == 56) * 3, min(y1, 110) - 3)); u = (y - 56) / 55; l = int(r.integers(6, 9) + 5 * u); x = int(r.integers(0, W)); m = 1
            if not vrij_(y - m, min(y + 4 + m, H), x - 2, x + l + 2): continue
            if not all(vol(y + j, (x + i) % W, (a, a + 1, a + 2, a + 3, b, b + 1)) for i in (0, l) for j in (0, 3)): continue
            fase = n % 2; n += 1
            for i in range(l):
                Y, X = y + (i < l * .25 or i >= l * .75), (x + i) % W; s.img[Y, X] = a + 2 * fase; s.img[Y + 1, X] = b; s.img[Y + 2, X] = a + 2 - 2 * fase
    for k in range(150):                                                                   # glinstering in de lichtbaan
        y = int(56 + r.random() * 52); l = 3 + (y > 70) + 2 * (y > 88); x = int(80 + r.normal() * (9 + (y - 56) * .2))
        if vrij_(y - 1, y + 2, x - 2, x + l + 2) and all(vol(y, q % W, range(gl, gl + 4)) for q in (x, x + l)): s.img[y, x:x + l] = gl + k % 4
    return n


TEMPO4 = 26


def verdronkenwoud(ronde=1):
    s = Scene('verdronkenwoud'); s.schaduw = [(118, 80, 62), (118, 66, 66), (40, 40, 68)]
    s.helling = [(0, (120, 196, 226), (110, 86, 164), (12, 22, 62)), (26, (212, 238, 214), (246, 160, 130), (36, 62, 112)), (47, (255, 250, 202), (255, 224, 142), (84, 122, 156)),
                 (48, (206, 236, 178), (255, 206, 134), (78, 118, 148)), (56, (108, 190, 158), (222, 134, 118), (42, 84, 120)), (76, (62, 158, 138), (140, 86, 112), (24, 60, 98)), (111, (28, 108, 112), (72, 50, 92), (10, 32, 68))]
    s.img[:] = L; r = np.random.default_rng(44)
    w = s.k([(255, 255, 255), (232, 246, 244), (196, 226, 230)], [(255, 222, 190), (242, 168, 160), (182, 114, 154)], [(84, 106, 158), (56, 76, 130), (36, 52, 100)])
    for q in ((112, 10, w, 1), (160, 9, w, 2)): wolk(s, *q)
    g = s.k([(176, 220, 92), (102, 172, 76), (50, 124, 72), (24, 86, 70), (14, 58, 62)], [(250, 200, 92), (186, 134, 78), (122, 88, 80), (78, 56, 76), (48, 36, 62)], [(84, 142, 126), (48, 100, 108), (26, 68, 88), (14, 44, 68), (8, 26, 48)])
    st = s.k([(182, 134, 96), (128, 86, 72), (82, 54, 60)], [(228, 142, 92), (156, 86, 78), (92, 50, 66)], [(84, 92, 122), (52, 58, 90), (28, 32, 62)])
    ho = s.k([(226, 170, 116), (190, 130, 88), (142, 90, 70), (92, 56, 56)], [(255, 186, 116), (222, 134, 88), (152, 84, 76), (90, 48, 64)], [(120, 128, 158), (88, 94, 128), (56, 60, 96), (30, 34, 66)])
    # verre oever, open in het midden: daar staat het licht laag boven het water
    vr = s.k([(150, 202, 128), (102, 168, 118), (66, 134, 108)], [(240, 164, 104), (194, 114, 100), (138, 78, 96)], [(66, 108, 138), (42, 80, 116), (26, 56, 92)])
    s.img[39:HOR][:, (np.abs(dxw(84)) > 20)[0]] = vr + 2
    for i in r.permutation(12):                                            # losse ronde bomen, naar het licht toe lager
        x = i * 256 / 12 + r.uniform(-3, 3); u = np.exp(-((((x - 84 + 128) % 256 - 128) / 27) ** 2)); y = 31 + 13 * u + r.uniform(-2, 2); k = 1 - .35 * u
        t = bollen([(x - 8 * k, y + 5, 8 * k, 7 * k), (x + 8 * k, y + 6, 8 * k, 7 * k), (x, y, 11 * k, 8 * k), (x - 5, y + 10, 9, 6), (x + 6, y + 11, 8, 6)], 3, 70 + i, grof=4.2); m = (t > 0) & (yy < HOR); s.img[m] = (vr + t - 1)[m]
    t = bollen([(k * 256 / 23 + r.uniform(-2, 2), 47, r.uniform(7, 9), r.uniform(3, 5)) for k in r.permutation(23)], 3, 5, grof=4.2); m = (t > 0) & (yy < HOR); s.img[m] = (vr + np.clip(t, 1, 2))[m]
    s.img[HOR - 1] = vr + 2
    # weerspiegeling van de oever: effen, met een golvende onderrand die in liggende streepjes uiteenvalt
    sp = s.k([(92, 164, 128), (62, 138, 122), (40, 114, 112)], [(200, 116, 104), (150, 86, 100), (104, 62, 92)], [(48, 88, 120), (32, 68, 102), (20, 48, 82)])
    X = np.arange(W); di = 9 - 6 * np.exp(-(((X - 84 + 128) % 256 - 128) / 24) ** 2) + 1.2 * np.sin(X * 2 * np.pi / W * 9) + .8 * np.sin(X * 2 * np.pi / W * 23)
    for y in range(HOR, 64):
        k = y - HOR; e = np.roll(di, int(5 * np.sin(k * 2.1))) + 2.6 * np.sin(X * 2 * np.pi / W * 11 + k // 2 * 2.4)
        s.img[y] = np.where((k < di * .7) | (k % 2 == 0) & (k < e * 1.25), sp + min(k // 5, 2), L)
    if ronde == 3: gl = s.k([(244, 252, 222), (206, 240, 208), (166, 224, 194), (206, 240, 208)], [(255, 240, 190), (255, 210, 146), (236, 172, 132), (255, 210, 146)], [(200, 222, 248), (140, 178, 218), (92, 134, 180), (140, 178, 218)])
    else: gl = s.k([(255, 255, 236), (204, 240, 206), (130, 206, 180), (204, 240, 206)], [(255, 250, 206), (255, 206, 140), (214, 134, 118), (255, 206, 140)], [(222, 238, 255), (120, 160, 206), (56, 96, 142), (120, 160, 206)])
    s.kring(gl, 4, 11 if ronde < 3 else 26 if ronde == 3 else TEMPO4)
    # bomen die in het water staan, met spiegelbeeld
    def boom(x, voet, w_, top, a, b, sd, kl=0):
        for y in range(voet, min(H, voet + int((voet - top) * .55))):                       # spiegelbeeld van de stam
            hw = w_ * .5 * (1 + .5 * max(0, 1 - (y - voet) / 6)); o = 1.4 * np.sin(y * 1.25) * min(1, (y - voet) / 5)
            for X in range(int(x + o - hw), int(x + o + hw) + 1):
                if not PLAT[y, X % W] and (y - voet) % 4 != 3: s.img[y, X % W] = sp + 2
        stam(s, x, top, voet, w_, st, 1.5, sd, .8, w_ > 6, 4)
        for g_ in (-1, 1):
            m_, fx, wa = tak([(x, top + b * 1.7), (x + g_ * a * .35, top + b), (x + g_ * a * .55, top + b * .4)], w_ * .5, w_ * .3); schors(s, m_, fx, st)
        if ronde > 3:                                                                       # kringen die vanaf de stam uitdijen: de lichte ring loopt door drie banen
            for k in range(2 + (w_ > 9)):
                if w_ < 9:                                                                  # verre stammen: korte liggende streepjes die naar buiten lopen
                    for g_ in (-1, 1):
                        for i in range(4):
                            X = int(round(x + g_ * (w_ * 1.05 + 1 + k * 3.4 + i))) % W
                            if not PLAT[voet + k, X]: s.img[voet + k, X] = gl + (4 - k) % 4
                    continue
                a_, b_ = w_ * 1.35 + k * 4.5, w_ * .26 + .8 + k * 1.9
                e = (dxw(x) / a_) ** 2 + ((yy - voet) / b_) ** 2; e2 = (dxw(x) / (a_ - 1.6)) ** 2 + ((yy - voet) / (b_ - .95)) ** 2
                s.img[(e < 1) & (e2 >= 1) & (yy >= voet) & (np.abs(dxw(x)) > w_ * .75) & ~PLAT] = gl + (4 - k) % 4
        ra = (ronde < 4) & (np.abs((dxw(x) / (w_ * 1.55)) ** 2 + ((yy - voet) / (w_ * .28 + .8)) ** 2 - 1) < .30) & (yy >= voet) & ~PLAT; s.img[ra] = gl + 1       # kring in het water rond de stam
        t = bollen(kruin(x, top, a, b, sd, .40, .4), 5, 30 + sd, .95); m_ = t > 0; s.img[m_] = (g + t - 1)[m_]
    boom(128, 51, 4, 30, 13, 7, 3); boom(220, 52, 5, 22, 19, 10, 5); boom(166, 50, 3.4, 33, 11, 6, 8); boom(50, 57, 6, 17, 21, 11, 6); boom(6, 84, 15, 6, 33, 14, 4)
    # vlonder in perspectief: planken, balk, palen met spiegelbeeld
    vx = lambda y: 82 + (y - 48) * .92; hb = lambda y: .3 + (y - 48) * .205
    lx = np.array([vx(y) - hb(y) for y in range(H)]); rx = np.array([vx(y) + hb(y) for y in range(H)])
    y = 111.
    voegen = []; z_ = 63.
    while z_ > 3.2: voegen.append(48 + z_); z_ *= .925
    if ronde == 3: steiger(s, ho, sp, gl, g)
    if ronde > 3: loopbrug(s, ho, g)
    for y in range(49, H if ronde < 3 else 0):
        dik = max(1, round((y - 48) * .085))
        X = np.arange(int(round(lx[y])), int(round(rx[y])) + 1)
        for x_ in X:
            for k in range(dik + 1):
                if y + k < H and not PLAT[y + k, x_]: s.img[y + k, x_] = ho + 3
    plank = np.array([sum(v_ > y for v_ in voegen) for y in range(H)]); toon = r.integers(0, 3, 99)
    for y in range(49, H if ronde < 3 else 0):
        X = np.arange(int(round(lx[y])), int(round(rx[y])) + 1); naad = y > 58 and y + 1 < H and plank[y + 1] != plank[y]
        if y <= 58: kl = ho + (y % 2)
        else: kl = ho + 2 if naad else ho if plank[y - 1] != plank[y] else ho + 1
        s.img[y, X] = np.where(PLAT[y, X], s.img[y, X], kl)
        if y > 62 and not naad and toon[plank[y]] == 0: s.img[y, X[len(X) // 2 + int(toon[plank[y] + 1]):-2]] = ho + 2 if plank[y - 1] == plank[y] and y > 80 else ho + 1
        s.img[y, X[-1]] = ho + 2
    for yp in (59, 66, 76, 91) if ronde < 3 else ():                                                              # palen aan weerskanten
        b = max(1, round((yp - 48) * .075)); h = (yp - 48) * .30
        for zij, e in ((-1, lx), (1, rx)):
            x0 = int(round(e[yp])) - (b if zij < 0 else -1)
            for j in range(-int(h), int(h * .9) + 2 if zij < 0 else 1):
                for i in range(b):
                    if 0 <= yp + j < H and not PLAT[yp + j, x0 + i]: s.img[yp + j, x0 + i] = ho if j == -int(h) else ho + (1 if i == 0 and b > 1 else 2 if i < b - 1 or b == 1 else 3)
            for j in range(2, int(h * 1.1) if zij < 0 else 0):
                Y = yp + int(h * .9) + j
                if Y < H and j % 3 and not PLAT[Y, x0:x0 + b].any() and s.img[Y, x0] == L: s.img[Y, x0:x0 + b] = sp + 2
    # schittering: liggende streepjes, dicht onder het licht en verder verspreid
    for k in range(420 if ronde < 4 else 0):
        y = int(HOR + 1 + r.random() ** 1.5 * 60); br = 7 + (y - HOR) * .35; x_ = int(80 + r.normal() * br) if k % 3 else int(r.integers(2, 250)); l = 2 + (y > 58) * 2 + (y > 78) * 3
        if y > 109 or not 2 < x_ < 244 or PLAT[max(0, y - 1):y + 2, x_ - 2:x_ + l + 2].any() or not (s.img[y - 1:y + 2, x_ - 1:x_ + l + 1] == L).all(): continue
        s.img[y, x_:x_ + l] = gl + k % 4
    # plukken lelieblad, zoals op de kaart
    for x_, y, a in ((30, 73, 6), (60, 90, 8), (30, 97, 9), (170, 97, 9), (222, 103, 11), (196, 108, 8), (74, 66, 4) if ronde < 3 else (62, 68, 5) if ronde == 3 else (107, 91, 8)):
        for o, p_, q_ in ((-.8, 0, .55), (.75, .3, .6), (0, -.35, .6), (.1, .9, .5)):
            e = np.hypot(dxw(x_ + o * a) / (a * q_), (yy - y - p_ * a * .3) / (a * q_ * .36)); hoek = np.arctan2((yy - y - p_ * a * .3) * 2.6, dxw(x_ + o * a)); m = (e < 1) & (np.abs(hoek + .7) > .28) & ~PLAT
            s.img[np.roll(m, 1, 0) & ~PLAT & ~m & (yy > 60)] = g + 4; s.img[m] = g + 1; s.img[m & (e > .62) & (yy < y + p_ * a * .3)] = g; s.img[m & (e > .72) & (yy > y + p_ * a * .3)] = g + 2
    if ronde > 3: golven(s, gl)
    # platforms: ronde vlonders van planken op palen
    for p, sd in ((FOE, 9), (ME, 12)):
        for dx in (-50, -32, -11, 11, 32, 50)[ronde > 2 and p is FOE:]:               # ronde 3: geen poot vlak achter de vlonder
            x0 = p[0] + dx; y0 = int(p[1] + p[3] * np.sqrt(1 - (dx / p[2]) ** 2)) + 3
            for j in range(9):
                if y0 + j < H: s.img[y0 + j, x0:x0 + 4] = [ho + 2, ho + 2, ho + 3, ho + 3]
        f = platform(s, p, (ho, ho + 1, ho + 2, g + 4), None, None, 5)
        vo = ((yy - p[1]) * 1.0 + 40.5) % 4.0; rij_ = ((yy - p[1] + 40.5) // 4).astype(int); s.img[(f < .93) & (vo < 1)] = ho + 2; s.img[(f < .93) & (vo >= 1) & (vo < 2) & (rij_ % 3 != 1)] = ho
        kop = (xx - p[0] + rij_ * 37) % 58 < 1; s.img[(f < .93) & kop] = ho + 2
        s.img[(f >= 1) & (np.roll(f, 5, 0) < 1) & (xx % 7 == 0) & (yy > p[1])] = ho + 3
    if ronde > 3: m = (s.img == g + 4) & (yy > 70) & (yy < 76) & (xx > 80) & (xx < 119) & (schijf(FOE) > 1); s.img[m] = np.where(xx % 7 == 0, ho + 3, ho + 2)[m]      # zijkant loopt door tot aan het platform
    s.banden = [(0, 0, 0)]                                                                   # de wolken staan stil: op dezelfde lijnen staan boomkruinen
    s.deeltjes = (5, 2, 1, 4, [(170, 210, 90), (250, 180, 84), (90, 140, 130)])
    return s


def verdronkenwoud_3():
    """versie 2 (vrije wolken) met een nieuwe vlonder, rustiger water en geen deeltjes"""
    s = vrij(lambda: verdronkenwoud(3))(); s.naam = 'verdronkenwoud_3'; s.zacht = True; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3)
    return s


def verdronkenwoud_4():
    """versie 3 met een nieuwe loopbrug in het hout van de platforms en water dat zichtbaar golft"""
    s = vrij(lambda: verdronkenwoud(4))(); s.naam = 'verdronkenwoud_4'; s.zacht = True; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3)
    return s


SCENES = [kruinwoud, vrij(kruinwoud, 20), astrazonas, nevelwoud, nevelwoud_2, verdronkenwoud, vrij(verdronkenwoud), verdronkenwoud_3, verdronkenwoud_4]
