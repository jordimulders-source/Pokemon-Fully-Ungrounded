"""Ronde 6, groep droog: Dulce Dunes (woestijnroute), Pincho Road (cactuswoestijn), Kloven (kloven) en Locro Lagoon (rodelagune).
Elke vorm is gezet: veelhoeken, buizen en een doorgerekende kloof; ruis alleen om randen te laten leven. Gebruik: python3 bouw.py droog [scene]"""
import numpy as np
from PIL import Image, ImageDraw
from gevechtsachtergronden import Scene, platform, schijf, sterren, heel, onder, noise, wn, clean, L, W, H, HOR, FOE, ME, xx, yy


# ================================================================ gereedschap
def boog(pts, n=14):
    """vloeiende lijn door de punten (Catmull-Rom)"""
    p = [pts[0]] + list(pts) + [pts[-1]]; p = [np.array(q, float) for q in p]; o = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.arange(n) / n: o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [tuple(q) for q in o] + [tuple(p[-1])]


def vlak(pts):
    """gevulde veelhoek; loopt rond"""
    b = Image.new('1', (W * 3, H)); ImageDraw.Draw(b).polygon([(x + W, y) for x, y in pts], 1, 1); b = np.asarray(b); return b[:, :W] | b[:, W:2 * W] | b[:, 2 * W:]


def lijn(pts):
    b = Image.new('1', (W * 3, H)); ImageDraw.Draw(b).line([(x + W, y) for x, y in pts], 1); b = np.asarray(b); return b[:, :W] | b[:, W:2 * W] | b[:, 2 * W:]


def top(pts):
    """hoogte van een golvende kam per x (rondlopend), door de punten"""
    p = sorted(pts); q = [(x - W, y) for x, y in p[-2:]] + p + [(x + W, y) for x, y in p[:2]]
    c = np.array(boog(q, 24)); return np.interp(np.arange(W), c[:, 0], c[:, 1])


def rand(m):
    """binnenste randpixels van een vlak"""
    return m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))


def dx_(cx): return (xx - cx + W / 2) % W - W / 2


def buis(pts, r):
    """buis langs een lijn: afstand/straal en de dwarsplek u (-1 = lichtkant linksboven, 1 = schaduwkant)"""
    best, uu = np.full((H, W), 9.), np.zeros((H, W))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        vx, vy = x1 - x0, y1 - y0; n = max(np.hypot(vx, vy), 1e-6); px, py = dx_(x0), yy - y0
        t = np.clip((px * vx + py * vy) / n / n, 0, 1); d = np.hypot(px - t * vx, py - t * vy) / r
        s = (px * -vy + py * vx) / n / r                                   # links van de looprichting
        s = s if (-vy * .9 + vx * .43) > 0 else -s
        m = d < best; best = np.where(m, d, best); uu = np.where(m, s, uu)
    return best, uu


def kei(s, x, y, w, h, c, seed, n=4, omlijnd=False):
    """rotsblok met vlakken, voet op y; c = eerste van n kleuren (licht .. contour)"""
    r = np.random.default_rng(seed); a = np.linspace(0, 2 * np.pi, 9)[:-1] + r.uniform(-.2, .2, 8)
    p = [(x + np.cos(q) * w * r.uniform(.88, 1.06), min(y, y - h * .5 + np.sin(q) * h * .56 * r.uniform(.9, 1.08))) for q in a]
    m = vlak(p) & (yy <= y); ax, ay = (x + w * r.uniform(-.1, .12), y - h * r.uniform(.5, .62)) if omlijnd else (x + w * r.uniform(.0, .25), y - h * r.uniform(.42, .55))
    hoek = np.degrees(np.arctan2(yy - ay, dx_(ax))) % 360                  # 0 = rechts, 90 = onder, 270 = boven
    t = np.where((hoek > 165) & (hoek < 292), 0, np.where((hoek >= 292) | (hoek < 12), 1, np.where(hoek < 100, 2, 1)))
    s.img[m] = c + np.minimum(t, n - 2)[m]; q = rand(m); s.img[q] = c + n - 1; s.img[q & (hoek > 165) & (hoek < 300)] = c + n - 1 if omlijnd else c; return m


def vrij(s, p, g=3):
    """alles onder en vlak om een platform leeg"""
    q = schijf(p, g); s.img[(q < 1) | (np.concatenate([np.full((6, W), 9.), q[:-6]]) < 1)] = L


def sterretjes(s, n, tot, seed, weg=()):
    """overdag onzichtbaar (kleur van de lucht), 's avonds een paar, 's nachts helder"""
    r = np.random.default_rng(seed); ys = (2, 7, 12, 17, 22, 27); bij = lambda y, t: tuple(s.verloop(t)[y])
    c = s.k([bij(y, 0) for y in ys], [tuple(int(a * .75 + b * .25) for a, b in zip(bij(y, 1), (255, 240, 220))) for y in ys], [(255, 255, 250), (214, 224, 255)] * 3)
    for _ in range(n):
        k = int(r.integers(0, len(ys))); y, x = ys[k] + int(r.integers(-1, 2)), int(r.integers(1, 255))
        if y < tot: s.img[y, x] = c + k


# ================================================================ 1. Dulce Dunes
def woestijnroute(naam='woestijnroute', rustig=False):
    s = Scene(naam); s.schaduw = [(196, 138, 84), (156, 80, 72), (52, 50, 92)]
    s.helling = [(0, (250, 206, 132), (120, 62, 124), (12, 14, 52)), (20, (255, 230, 170), (226, 104, 110), (34, 38, 96)), (47, (255, 250, 220), (255, 206, 128), (92, 92, 150)),
                 (48, (248, 216, 154), (246, 172, 112), (104, 100, 146)), (70, (244, 206, 138), (236, 150, 100), (88, 84, 134)), (111, (232, 178, 108), (204, 112, 86), (62, 60, 110))]
    s.img[:] = L
    sterretjes(s, 46, 28, 5)
    zo = s.k([(255, 255, 246), (255, 246, 210)], [(255, 244, 190), (255, 196, 120)], [(250, 246, 226), (62, 66, 128)])
    if not rustig: q = np.hypot(dx_(20), yy - 9.); s.img[q < 11.5] = zo + 1; s.img[q < 8] = zo
    ve = s.k([(252, 232, 186), (240, 206, 154)], [(246, 160, 116), (212, 116, 112)], [(92, 92, 148), (74, 76, 134)])
    du = s.k([(255, 236, 180), (248, 214, 146), (228, 174, 106), (204, 140, 82), (172, 106, 68)], [(255, 206, 128), (244, 160, 100), (206, 104, 88), (164, 72, 84), (120, 50, 78)],
             [(150, 146, 184), (110, 108, 156), (72, 72, 126), (52, 52, 104), (36, 38, 84)])
    zd = s.k([(255, 250, 220), (250, 226, 164), (244, 208, 138), (250, 226, 164)], [(255, 236, 176), (250, 186, 118), (238, 156, 100), (250, 186, 118)], [(206, 204, 226), (130, 128, 172), (106, 104, 152), (130, 128, 172)])
    if not rustig: s.kring(zd, 4, 7)
    if rustig: zd = None

    def duin(kam, graat, licht, schaduw, voet, rib=0):
        """kam = bovenlijn, graat = kronkelende richel van de top naar beneden; rechts daarvan ligt schaduw"""
        k = np.round(top(kam)); m = (yy >= k[None]) & (yy < voet)
        g = np.array(boog(graat, 30)); gx = np.interp(np.arange(H), g[:, 1], g[:, 0]); kant = dx_(gx[:, None]) > 0
        kant &= dx_(gx[:, None]) < 90
        s.img[m] = licht; s.img[m & kant] = schaduw
        return k, m, kant, gx
    # verre duinen in de nevel
    k, m, kant, gx = duin([(0, 42), (30, 36), (70, 43), (104, 38), (140, 44), (176, 36), (214, 43), (240, 45)], [(104, 38), (110, 44), (106, 49)], ve, ve, HOR + 2)
    for px, py in ((30, 36), (104, 38), (176, 36)):
        for y in range(py, HOR + 2):
            b = (y - py) * 2.6; a = 2 * np.sin(y * .5); s.img[y, (np.arange(int(px + a), int(px + b) + 1)) % W] = ve + 1
    # twee grote duinen
    for kam, graat, voet in (([(0, 45), (14, 39), (30, 29), (44, 19), (52, 16), (60, 19), (72, 31), (88, 44), (108, 55), (136, 63), (180, 70), (230, 60), (246, 51)], [(52, 16), (57, 23), (52, 30), (45, 38), (54, 47), (76, 55), (90, 64)], 64),
                             ([(100, 64), (118, 58), (138, 50), (158, 38), (178, 21), (190, 11), (199, 9), (208, 13), (222, 27), (240, 41), (262, 52), (290, 63), (320, 72)], [(199, 9), (205, 17), (200, 25), (192, 33), (200, 43), (226, 52), (244, 62)], 63)):
        kam = [(x % W, y) for x, y in kam]
        k, m, kant, gx = duin(kam, graat, du + 1, du + 3, voet)
        d = yy - k[None]
        li, do = m & ~kant, m & kant
        afst = -dx_(gx[:, None])                                             # afstand tot de graat aan de lichtkant
        s.img[li & (afst < 3 + (yy - graat[0][1]) * .10) & (afst >= 0)] = du       # zon op de richel
        s.img[li & (d < 1)] = du
        s.img[do & (-afst < 5 + (yy - graat[0][1]) * .28)] = du + 4                 # steilste stuk, diepste schaduw
        s.img[do & (-afst > 16 + (yy - graat[0][1]) * .9)] = du + 2
        golf_ = (d + 3 * np.sin((xx + yy * .8) / 13.)) % 9 < 1
        s.img[heel(li & golf_ & (afst > 9) & (d > 5) & (np.sin(xx / 9. + d) > -.1), 6)] = du + 2
        # stuifzand langs de kam: loopt met de wind mee over de richel
        if rustig: continue
        kr = m & (d < 1); s.img[kr] = (zd + (-(xx // 4)) % 4)[kr]
        gr_ = li & (afst >= 0) & (afst < 1); s.img[gr_] = (zd + (yy // 3) % 4)[gr_]
    # voorgrond: windribbels, dichterbij groter
    v = 260 / np.maximum(yy - 38., 4) + .42 * np.sin(xx * 2 * np.pi / 128 + yy * .05) + .26 * np.sin(xx * 2 * np.pi / 51.2 + 1 + yy * .11)
    p = np.floor(v * 2.2); lijn_ = (p != np.roll(p, 1, 0)) & (yy > 65)
    weg = np.sin(xx * 2 * np.pi / 85.3 + p * 2.4) > (.62 if rustig else .25)
    if rustig: weg &= (p.astype(int) % 2 == 0) & ~((xx < 24) & (yy > 92))
    s.img[lijn_ & weg] = du; s.img[onder(lijn_ & weg, 1) & (yy > 66)] = du + 2
    # paddenstoelrots
    ro = s.k([(255, 240, 206), (240, 208, 162), (212, 164, 122), (172, 116, 94), (118, 70, 74)], [(255, 214, 158), (236, 156, 118), (190, 104, 100), (140, 66, 86), (88, 40, 72)],
             [(172, 172, 210), (126, 126, 176), (88, 88, 144), (60, 60, 114), (34, 34, 80)])

    def padden(cx, prof, seed):
        ys = np.array([a for a, *_ in prof], float); y = np.arange(H)
        lx, rx = np.interp(y, ys, [b for _, b, _ in prof]), np.interp(y, ys, [c for *_, c in prof])
        x = dx_(cx); m = (x >= -lx[:, None]) & (x <= rx[:, None]) & (yy >= ys[0]) & (yy <= ys[-1])
        u = np.where(x < 0, x / np.maximum(lx[:, None], 1), x / np.maximum(rx[:, None], 1))
        krom = yy + 2.2 * (1 - u * u)                                        # lagen buigen om de rots heen
        u = u + .10 * np.sin(krom * .9) + .06 * np.sin(krom * 2.3); t = np.where(u < -.45, 0, np.where(u < .2, 1, np.where(u < .68, 2, 3)))
        laag = np.isin(np.round(krom).astype(int) % 7, (0,)); t = np.where(laag, np.minimum(t + 1, 3), t)
        s.img[m] = ro + t[m]; s.img[rand(m) & ((x > 0) | (np.roll(m, -1, 0) == 0) | (yy > 22) & (yy < 36))] = ro + 4
        return m, u
    s.img[((dx_(112) / 18.) ** 2 + ((yy - 61) / 3.) ** 2) < 1] = du + 3
    m, u = padden(100, [(13, 6, 5), (14, 12, 10), (16, 18, 15), (19, 21, 19), (23, 22, 21), (26, 20, 20), (28, 15, 16), (31, 10, 11), (35, 7, 8), (42, 6, 6), (48, 7, 7), (53, 9, 9), (57, 12, 12), (61, 15, 14)], 1)
    s.img[m & (yy > 27) & (yy < 32) & (u > -.75) & ~rand(m)] = ro + 3                     # schaduw onder de hoed
    # oase
    wa = s.k([(178, 236, 200), (112, 196, 164), (84, 168, 146), (112, 196, 164)], [(255, 214, 160), (150, 132, 140), (112, 104, 130), (150, 132, 140)], [(190, 220, 236), (66, 108, 140), (46, 82, 122), (66, 108, 140)]) if not rustig else \
        s.k([(124, 202, 170), (104, 186, 158), (84, 168, 146), (104, 186, 158)], [(178, 146, 144), (144, 124, 138), (112, 104, 130), (144, 124, 138)], [(88, 130, 160), (66, 106, 140), (46, 82, 122), (66, 106, 140)])
    s.kring(wa, 4, 32 if rustig else 10); do = s.k([(52, 116, 116)], [(76, 66, 104)], [(28, 48, 90)])
    o = np.sqrt((dx_(106) / 25) ** 2 + ((yy - 88) / 7.) ** 2) + .07 * np.sin(np.arctan2((yy - 88) * 3.6, dx_(106)) * 3 + 2)
    s.img[(o < 1.22) & (yy > 80)] = du + 2; s.img[o < 1.1] = du; pl = o < 1; s.img[pl] = wa + 2 if not rustig else s.k([(84, 168, 146)], [(112, 104, 130)], [(46, 82, 122)]); s.img[pl & ~np.roll(pl, 2, 0)] = do
    gl = pl & (yy % 3 == 1) & (np.sin(xx / 4. + yy * 2.1) > .25) & np.roll(pl, 3, 0); s.img[gl] = (wa + (xx // 5 + yy) % 4)[gl]
    gn = s.k([(196, 200, 110), (134, 150, 78), (82, 104, 70)], [(222, 160, 92), (150, 108, 78), (92, 66, 76)], [(100, 122, 136), (62, 82, 112), (36, 50, 84)])

    def struik(x, y, h):
        for a, l_ in ((-1.15, .7), (1.15, .7), (-.75, .9), (.75, .9), (-.35, 1), (.35, 1), (0, .95)):
            for j in np.arange(0, h * l_, .5): s.img[int(y - j * np.cos(a * .8)), int(x + np.sin(a) * j * 1.1) % W] = gn + (2 if a > .5 or j < h * .25 else 1 if a > -.4 else 0)
    for x, y, h in ((76, 86, 8), (82, 82, 8), (89, 81, 7), (136, 99, 8), (10, 66, 7), (17, 68, 6), (246, 90, 8), (143, 101, 6)): struik(x, y, h)
    for x, y, w, h, z in ((8, 92, 6, 7, 3), (18, 95, 3, 3, 4), (232, 98, 6, 7, 6)): s.img[((dx_(x + 3) / (w + 2)) ** 2 + ((yy - y) / 2.) ** 2) < 1] = du + 3; kei(s, x, y, w, h, ro + 1, z)
    for p_, sd in ((FOE, 9), (ME, 12)):
        if rustig:                                       # schaduwrand achterlangs en een lichter vlak: het platform komt los van het duin
            q = schijf(p_, 3); s.img[(q < 1) & (yy >= p_[1])] = L; 
            f = platform(s, p_, (li_ := s.k([(255, 250, 222)], [(255, 226, 158)], [(196, 192, 220)]) if p_ is FOE else li_, li_ + 1 if p_ is ME else s.k([(255, 232, 172)], [(252, 182, 114)], [(134, 130, 174)]), du + 3, du + 4), sd)
            e = (yy - p_[1]) * 1.6 + 4 * np.sin(xx / 13. + 1); s.img[heel((f < .8) & (np.floor(e / 10) != np.floor(np.roll(e, 1, 0) / 10)) & (np.sin(xx / 12. + np.floor(e / 10) * 2.3 + p_[0]) > .2), 6)] = du + 1
            s.img[(np.concatenate([f[1:], f[-1:]]) < 1) & (f >= 1) & (yy < p_[1])] = du + 3
            continue
        vrij(s, p_)
        f = platform(s, p_, (du, du + 1, du + 3, du + 4), sd)
        e = (yy - p_[1]) * 2.2 + 3 * np.sin(xx / 8.); s.img[(f < .84) & (np.floor(e / 9) != np.floor(np.roll(e, 1, 0) / 9)) & (np.sin(xx / 11. + yy) > 0)] = du + 2
    s.banden = [(0, 0, 0)]; s.deeltjes = (22, 2, 2, 12, [(255, 244, 206), (255, 214, 150), (190, 190, 220)])
    return s


# ================================================================ 2. Pincho Road
def cactuswoestijn():
    s = Scene('cactuswoestijn'); s.schaduw = [(196, 104, 66), (128, 52, 70), (40, 36, 84)]
    s.helling = [(0, (0, 134, 168), (60, 22, 84), (4, 10, 34)), (22, (62, 186, 196), (170, 46, 92), (10, 38, 72)), (47, (214, 240, 204), (255, 142, 74), (34, 98, 116)),
                 (48, (240, 160, 96), (226, 104, 72), (62, 62, 108)), (74, (236, 148, 88), (204, 84, 70), (52, 50, 98)), (111, (214, 116, 74), (156, 56, 68), (36, 34, 80))]
    s.img[:] = L
    sterretjes(s, 60, 28, 7)
    ro = s.k([(255, 186, 126), (236, 122, 82), (186, 72, 66), (112, 40, 62)], [(255, 160, 92), (206, 78, 70), (140, 42, 70), (74, 22, 60)], [(122, 116, 164), (84, 74, 130), (54, 46, 100), (26, 24, 64)])
    # bergen van gestapelde blokken, zoals de rand van de kaart
    r = np.random.default_rng(4)
    k = top([(0, 50), (16, 36), (36, 26), (56, 20), (76, 26), (94, 36), (104, 50), (170, 51), (180, 40), (200, 28), (212, 16), (232, 14), (246, 30)]); s.img[(yy > k + 3) & (yy < 50)] = ro + 3
    for x0, br, ho in ((56, 44, 36), (222, 46, 42)):
        b = []
        for rij in range(5):
            y = 51 - rij * ho / 6.; ha = br * (1 - (rij / 5.) ** 1.5)
            for x in np.arange(-ha, ha + 1, 13): b.append((x0 + x + (rij % 2) * 6 + r.uniform(-2, 2), y + r.uniform(-1, 1), r.uniform(7, 9), r.uniform(11, 14)))
        for i, (x, y, w, h) in enumerate(sorted(b, key=lambda q: q[1])): kei(s, x, y, w, h, ro, 100 + i + int(x0), 4, True)
    # stofhoos in de verte
    zs = s.k([(255, 238, 196), (250, 214, 158), (238, 184, 126), (220, 156, 108), (238, 184, 126)], [(255, 214, 150), (250, 172, 114), (228, 130, 96), (190, 96, 90), (228, 130, 96)], [(168, 190, 210), (124, 148, 182), (92, 112, 156), (68, 84, 130), (92, 112, 156)])
    s.kring(zs, 5, 4); vs = s.k([(248, 178, 112)], [(236, 128, 84)], [(76, 74, 124)])
    for y in range(0, 53):
        t = (52 - y) / 52.; hw = 1.6 + 13 * t ** 1.6 + 1.2 * np.sin(y * .9); c = 136 + 5 * np.sin(y / 8.) * (1 - t * .4) - 3 * t
        for x in range(int(c - hw), int(c + hw) + 1):
            u = (x - c) / hw; s.img[y, x % W] = zs + int(200 + u * 2.2 + y * .55 - u * u * 2.4) % 5
    for a, b, w in ((129, 51, 5), (135, 52, 6), (143, 51, 5)): s.img[((dx_(a) / w) ** 2 + ((yy - b + 1) / 2.6) ** 2 < 1)] = vs
    # cactussen
    ca = s.k([(206, 236, 142), (122, 192, 104), (62, 146, 98), (28, 98, 86), (14, 56, 66)], [(255, 196, 112), (170, 144, 84), (96, 98, 84), (54, 58, 78), (34, 26, 62)], [(140, 208, 196), (70, 142, 146), (38, 98, 118), (20, 62, 92), (8, 28, 56)])
    bl = s.k([(255, 236, 244), (244, 92, 148)], [(255, 230, 180), (250, 90, 120)], [(255, 236, 255), (240, 130, 210)])
    sch = s.k([(196, 104, 66)], [(128, 48, 66)], [(36, 34, 80)]); gd = s.k([(248, 178, 112)], [(236, 128, 84)], [(76, 74, 124)])

    def deel(pts, rr, bloem, tot=H):
        d, u = buis(boog(pts, 6) if len(pts) > 2 else pts, rr); m = (d < 1) & (yy <= tot); n = max(2, int(round(rr * .8)))
        f = ((u + 1) * n / 2 * 1.) % 1                                       # ribben: per ribbel een lichte en een donkere kant
        t = np.where(u < -.55, 0, np.where(u < .1, 1, np.where(u < .6, 2, 3)))
        if rr >= 3: t = np.where((f < .34) & (u > -.8), np.minimum(t + 1, 3), t)
        s.img[m] = ca + 1 + np.minimum(t, 2)[m] if rr < 3 else ca + t[m]
        s.img[rand(m) & (u > .3)] = ca + 4; s.img[rand(m) & (u <= .3) & (u > -.6)] = ca + 3 if rr >= 3 else ca + 2
        if bloem:
            x, y = pts[-1]; y -= rr
            for a, b, c in ((-2, 0, 1), (-1, -1, 1), (0, -1, 0), (1, -1, 1), (2, 0, 1), (0, 0, 1), (-1, 0, 0), (1, 0, 0)):
                if 0 <= y + b < H: s.img[int(y + b), int(x + a) % W] = bl + c

    def zuil(x, voet, h, rr, armen=(), bloem=True, schaduw=True):
        if schaduw:
            m = vlak([(x - rr, voet), (x + rr, voet + 1), (x + rr * 1.6 + h * .5, voet + h * .20 + 1), (x + h * .5 - rr * .4, voet + h * .20 + 3)]); s.img[m & (yy >= voet - 1)] = sch
        for kant, laag, uit, hoog, ar in armen:
            y = voet - h * laag; deel([(x, y), (x + kant * uit * .6, y + ar * .3), (x + kant * uit, y - ar), (x + kant * uit, voet - h * hoog)], ar, bloem)
        deel([(x, voet), (x, voet - h + rr)], rr, bloem, voet)
    for x, y, h in ((153, 51, 8), (163, 51, 13), (182, 51, 10), (196, 51, 14), (207, 51, 9), (46, 54, 12), (54, 53, 9), (36, 53, 10)):
        zuil(x, y, h, 1.6, ((1 if x % 2 else -1, .45, 4, .85, 1.1),) if h > 10 else (), False, False)
    zuil(236, 56, 48, 4, ((-1, .42, 11, .80, 3), (1, .56, 11, .9, 3)), True, False)
    zuil(100, 72, 68, 6, ((-1, .40, 16, .76, 4), (1, .52, 15, .90, 4)))
    zuil(14, 84, 74, 7, ((1, .46, 17, .80, 4.2), (-1, .60, 16, .9, 4)))
    zuil(68, 59, 24, 2.6, ((1, .4, 7, .85, 1.8),), True); zuil(46, 70, 28, 3.2, ((-1, .45, 8, .8, 2.2), (1, .3, 8, .7, 2.2)))
    for x, y, w, h, z in ((133, 98, 7, 8, 31), (143, 100, 4, 4, 32), (40, 92, 4, 4, 33), (246, 96, 8, 9, 34), (88, 82, 3, 3, 35)):
        s.img[((dx_(x + 4) / (w + 3)) ** 2 + ((yy - y) / 2.) ** 2) < 1] = sch; kei(s, x, y, w, h, ro, z)
    for x, y in ((36, 80), (64, 92), (116, 74), (150, 97), (166, 104), (206, 92), (222, 98), (10, 100), (86, 78), (184, 98), (30, 62)):      # kiezels: licht dak, schaduw rechtsonder
        s.img[y, x:x + 3] = gd; s.img[y + 1, x:x + 3] = ro + 1; s.img[y + 1, x + 3] = s.img[y + 2, x + 1:x + 5] = sch
    zuil(98, 91, 10, 4, (), True); zuil(24, 98, 9, 3.4, (), True); zuil(226, 99, 12, 4.2, (), True)
    pf = s.k([(255, 212, 150), (246, 178, 114)], [(255, 178, 106), (230, 124, 82)], [(126, 126, 172), (88, 86, 138)])
    for p_, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p_, (pf, pf + 1, ro + 2, ro + 3), sd)
    s.banden = [(0, 0, 0)]; s.deeltjes = (12, 3, 2, 8, [(255, 220, 160), (255, 170, 110), (180, 220, 226)])
    return s


# ================================================================ 3. Kloven
def kloven():
    s = Scene('kloven'); s.schaduw = [(176, 88, 72), (120, 48, 78), (34, 34, 84)]
    s.helling = [(0, (70, 160, 232), (84, 56, 140), (6, 10, 44)), (30, (170, 220, 244), (250, 140, 120), (28, 40, 100)), (47, (246, 246, 226), (255, 224, 150), (92, 108, 170)),
                 (48, (120, 212, 226), (250, 176, 130), (70, 104, 160)), (62, (56, 188, 216), (196, 104, 128), (38, 70, 130)), (111, (20, 112, 178), (84, 44, 110), (12, 26, 78))]
    # een doorgerekende kloof: wanden met richels, de zee op de bodem
    VX, ZEE = 112., -3.
    dd = np.geomspace(2.2, 90, 1100); nz = lambda sd, c: np.interp(np.log(dd) * c, np.arange(60), np.random.default_rng(sd).random(60))
    wand = [(-1, 1.9 + .11 * dd + 1.1 * (nz(3, 8) - .4) * np.minimum(dd / 7, 3)), (1, 1.5 + .10 * dd + 1.1 * (nz(8, 8) - .4) * np.minimum(dd / 7, 3))]
    tr = [(0., -1.9), (.55, -.75), (1.2, 1.0), (1.8, 2.6), (2.5, 4.4)]
    raak = np.zeros((H, W), int); diep = np.full((H, W), 999.); hoog = np.zeros((H, W)); soort = np.zeros((H, W), int); tred = np.zeros((H, W), int); vorige = np.full((H, W), -9.)
    for i, d in enumerate(dd):
        X, Y = (xx - VX) * d / 100, (HOR - .5 - yy) * d / 100; h = np.full((H, W), -99.); n = np.zeros((H, W), int)
        for k, xw in wand:
            for j, (u, hh) in enumerate(tr): m = X * k > xw[i] + u * (1 + .02 * d); h[m] = hh; n[m] = j + 1
        soort[(soort == 0) & (Y <= ZEE)] = 3; m = (soort == 0) & (Y < h)
        soort[m] = np.where((vorige == h) & (vorige > -90), 2, 1)[m]              # 2 = bovenkant van een richel, 1 = wand
        diep[m] = d; hoog[m] = Y[m]; tred[m] = n[m]; raak[m] = i; vorige = np.where(soort == 0, h, vorige)
    s.img[:] = L; sterretjes(s, 40, 28, 9)
    rood = s.k([(255, 190, 134), (240, 138, 96), (206, 92, 78), (160, 58, 70)], [(255, 178, 104), (232, 108, 82), (180, 62, 78), (122, 38, 78)], [(120, 120, 172), (84, 82, 142), (56, 54, 112), (34, 32, 82)])
    paars = s.k([(196, 116, 122), (150, 84, 116), (108, 58, 102), (66, 34, 76)], [(178, 84, 108), (126, 56, 104), (84, 36, 90), (48, 20, 66)], [(76, 78, 136), (52, 52, 108), (34, 34, 84), (16, 16, 54)])
    zand = s.k([(255, 226, 166), (236, 184, 128)], [(255, 206, 132), (230, 144, 104)], [(150, 152, 196), (104, 106, 158)])
    ver = s.k([(240, 178, 154), (212, 144, 146), (176, 122, 150)], [(250, 168, 124), (214, 116, 114), (166, 86, 122)], [(86, 96, 152), (66, 74, 132), (48, 56, 112)])
    # helling van de wand: kijkt een stuk naar ons toe (vangt licht) of opzij
    hel = np.zeros((H, W)); kant = np.where(xx < VX, -1, 1)
    for k, xw in wand: g = np.gradient(xw, dd); hel = np.where(kant == k, g[raak], hel)
    laag = np.floor(hoog / np.where(diep > 15, .30 * np.maximum(diep, 1) / 9, .24) + .35 * np.sin(np.log(np.maximum(diep, 1)) * 9 + kant)).astype(int)
    patroon = np.array([0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0])[laag % 17]
    voor = hel < -.02
    t = np.where(kant < 0, np.where(voor, 0, 1), np.where(voor, 1, 0)) + patroon
    w = soort == 1; b = soort == 2
    s.img[w & (kant < 0)] = paars + np.minimum(t, 3)[w & (kant < 0)]; s.img[w & (kant > 0)] = rood + np.minimum(t, 3)[w & (kant > 0)]
    s.img[b] = np.where(kant < 0, zand + 1, zand)[b]
    fv = (diep > 15) & (diep < 900); s.img[fv] = (ver + np.minimum(np.where(kant < 0, 1, 0) + ((patroon > 0) | (voor == (kant > 0))), 2))[fv]
    s.img[fv & (np.roll(diep, 1, 0) > diep * 1.15)] = ver
    # richel in het licht, schaduw eronder, contour waar iets dichtbij voor iets ver weg staat
    boven = lambda q: np.concatenate([q[:1], q[:-1]])
    s.img[w & (boven(soort) == 2) & ~fv] = np.where(kant < 0, zand + 1, zand)[w & (boven(soort) == 2) & ~fv]
    for a, as_ in ((1, 1), (-1, 1), (1, 0)):
        c = (np.roll(diep, a, as_) > diep * 1.18) & (w | b) & ~fv; s.img[c] = np.where(kant < 0, paars + 3, rood + 3)[c]
    # lichte lip op elke richel rechts en scheuren op de knikken van de wand
    lip = w & ~fv & (kant > 0) & (np.roll(s.img, 1, 0) == rood + 3) & (s.img < rood + 3); s.img[lip] = zand
    knik = w & ~fv & (voor != np.roll(voor, 1, 1)) & (np.abs(xx - VX) > 14) & (np.sin(hoog * 5.1 + raak * .7) > -.2); s.img[heel(knik, 4)] = np.where(kant < 0, paars + 3, rood + 2)[heel(knik, 4)]
    # zee: golven lopen de kloof in
    ze = s.k([(236, 255, 255), (122, 222, 232), (64, 184, 212), (40, 150, 200), (64, 184, 212)], [(255, 232, 196), (240, 164, 136), (190, 106, 130), (136, 70, 124), (190, 106, 130)], [(190, 214, 246), (92, 132, 188), (50, 86, 146), (32, 60, 120), (50, 86, 146)])
    s.kring(ze, 5, 8); zee = np.isin(soort, (0, 3)) & (yy >= HOR)
    z = 300 / np.maximum(yy - 47., 1); X = (xx - VX) * z / 100
    f = z * 1.6 + .5 * np.sin(X * 2.2 + z) + .3 * np.sin(X * 5 - z * 2); g = np.floor(f * 1.1)
    gol = zee & (g != np.concatenate([g[:1], g[:-1]])) & (np.sin(X * 3.1 + g * 2.3) > -.1); s.img[gol] = (ze + (g.astype(int) + xx // 9) % 5)[gol]
    schuim = zee & (np.roll(w, 1, 1) | np.roll(w, -1, 1) | np.roll(w, 1, 0) | np.roll(w, 2, 0) | np.roll(w, 2, 1) | np.roll(w, -2, 1)); s.img[schuim] = ze + ((yy // 2) % 2)[schuim]
    # rotszuil onder het platform van de tegenstander
    cx, cy, a, bb = FOE
    trap = [(0, 50, 50), (16, 48, 49), (22, 44, 47), (23, 46, 49), (31, 44, 46), (32, 40, 43), (40, 39, 41), (41, 43, 45), (60, 42, 44)]        # halve breedte links en rechts, met richels
    vlk = [(-60, 0), (-30, 1), (-13, 0), (8, 1), (24, 2), (34, 4)]                                          # vlakken van de zuil
    for y in range(cy, H):
        k_ = y - cy; l_, r_ = (np.interp(k_, [q[0] for q in trap], [q[n] for q in trap]) for n in (1, 2)); l_ += 1.5 * np.sin(y * .37) + .8 * np.sin(y * .9 + 1)
        for x in range(int(cx - l_), int(cx + r_) + 1):
            if k_ < bb * np.sqrt(max(0, 1 - ((x - cx) / a) ** 2)): continue
            u = (x - cx) / r_; c = [v for q, v in vlk if x - cx >= q + 1.6 * np.sin(y * .33 + q)][-1]; kr = y + 5 * (1 - u * u)
            band = int(kr) % 11 in (0, 1) or int(kr) % 11 == 6 and np.sin(x * .3) > 0
            if int(kr) in (cy + 26, cy + 44) and x < cx + 22 and np.sin(x * .21) > -.8: s.img[y, x] = zand; continue
            s.img[y, x] = paars + 2 + band if c == 4 else rood + min(c + band, 3)
        s.img[y, int(cx - l_)] = rood + 3; s.img[y, int(cx + r_)] = paars + 3
    for p_, sd in ((FOE, 9), (ME, 12)): platform(s, p_, (zand, pf := (pf if p_ is ME else s.k([(250, 208, 148)], [(246, 176, 116)], [(126, 128, 176)])), rood + 2, rood + 3), sd)
    s.banden = [(0, 0, 0)]; s.deeltjes = (10, 2, 2, 6, [(255, 236, 196), (255, 200, 150), (180, 190, 230)])
    return s



# ================================================================ 4. Locro Lagoon
def rodelagune():
    s = Scene('rodelagune'); s.schaduw = [(150, 40, 56), (112, 24, 56), (52, 14, 48)]
    s.helling = [(0, (134, 150, 206), (74, 44, 104), (14, 12, 40)), (24, (190, 184, 220), (196, 80, 104), (40, 34, 78)), (47, (252, 226, 212), (255, 186, 120), (104, 84, 124)),
                 (48, (240, 130, 112), (255, 150, 92), (150, 58, 88)), (64, (224, 88, 84), (232, 92, 70), (126, 38, 72)), (84, (204, 58, 66), (188, 48, 62), (100, 24, 60)), (111, (164, 32, 56), (128, 24, 56), (66, 14, 48))]
    s.img[:] = L; sterretjes(s, 50, 28, 13)
    # koepelrotsen en de rotswand, roodbruin zoals op de kaart
    ro = s.k([(214, 146, 124), (172, 100, 92), (126, 66, 74), (74, 36, 58)], [(246, 146, 98), (186, 84, 78), (124, 48, 70), (66, 22, 54)], [(112, 90, 134), (78, 60, 106), (52, 38, 80), (26, 18, 50)])
    za = s.k([(246, 214, 176), (226, 184, 148), (184, 134, 120)], [(255, 196, 132), (230, 144, 106), (166, 84, 88)], [(148, 124, 156), (112, 90, 130), (72, 54, 98)])
    r = np.random.default_rng(2); ko = []
    for x0, br, ho in ((52, 46, 18), (196, 52, 26), (250, 30, 14)):
        for rij in range(3):
            ha = br * (1 - rij * .30)
            for x in np.arange(-ha, ha + 1, 15): ko.append((x0 + x + (rij % 2) * 7 + r.uniform(-1.5, 1.5), 46 - rij * ho * .26, r.uniform(7.5, 12), ho * (.62 - .06 * rij) * r.uniform(.8, 1.25) + 5))
    for x, y, w, h in sorted(ko, key=lambda q: q[1]):
        if 128 < x < 154: continue
        u, v = dx_(x) / w, (y - yy) / h; m = (v >= 0) & (v < 1 - np.abs(u) ** 2.3)
        s.img[m] = (ro + np.where(u + .35 * (.5 - v) < -.25, 0, np.where(u + .3 * (.5 - v) < .35, 1, 2)))[m]; s.img[rand(m)] = ro + 3
    k = np.round(top([(0, 43), (30, 41), (60, 44), (86, 42), (120, 44), (150, 42), (190, 44), (226, 41)]))
    m = (yy >= k) & (yy < 51); s.img[m] = ro + 2; s.img[yy == k] = za; s.img[yy == k + 1] = za + 1
    for i, x in enumerate(np.arange(0, 256, 9.14)):                             # blokken in de wand
        x += 2 * np.sin(i * 2.1); b = m & (yy > k + 1) & (np.abs(dx_(x) + (yy - 47) * .3) < 3.6) & (yy < 50); s.img[b] = ro + 1; s.img[b & (dx_(x) < 0) & (yy < k + 5)] = ro; 
    # oever
    oe = np.round(top([(0, 60), (24, 58), (50, 61), (84, 58), (112, 62), (140, 58), (180, 57), (230, 58)])); m = (yy >= 50) & (yy < oe); s.img[m] = za + 1; s.img[yy == 50] = za + 2
    for x, y, w in ((40, 54, 12), (76, 55, 9), (150, 53, 10), (6, 56, 9)): s.img[(np.abs(dx_(x)) < w - 3 * np.abs(yy - y)) & (np.abs(yy - y) < 2)] = za
    # zout: een lang, grillig stelsel van oevers dat overal aan elkaar en aan de kant vastzit
    zo = s.k([(255, 255, 252), (246, 232, 228), (226, 186, 190), (122, 26, 54)], [(255, 240, 206), (254, 206, 172), (232, 136, 128), (84, 14, 50)], [(214, 206, 232), (172, 158, 200), (126, 96, 148), (38, 8, 40)])
    on = s.k([(240, 136, 124)], [(250, 132, 92)], [(148, 58, 92)])
    d = np.full((H, W), 99.); n1 = wn(160, W, 8, 21)[:H]; n2 = wn(160, W, 3.6, 22)[:H]
    for pts in ([(-20, 94, 3.6), (8, 90, 3.6), (30, 91, 3), (60, 93, 2.6), (92, 90, 3), (116, 90, 3.6), (136, 97, 4), (164, 103, 4), (200, 102, 4.6), (226, 97, 4), (236, 94, 3.6)],
                [(8, 58, 2.6), (22, 63, 2.6), (44, 67, 2.4), (70, 69, 2), (88, 74, 2), (76, 79, 1.4)], [(238, 58, 2.6), (250, 66, 2.6), (258, 75, 3), (250, 86, 3), (240, 94, 3)]):
        a = np.array(boog(pts, 10))
        for x, y, w in a: d = np.minimum(d, np.hypot(dx_(x) / 2.6, yy - y) / w)
    d = d + (n1 - .5) * 1.25 + (n2 - .5) * .75
    zout = heel((d < 1) & (yy >= 56) | (yy >= oe) & (yy < oe + 2), 30)
    dik = np.where(yy > 76, 3, 2); water = (s.img == L) & (yy > 50)
    om = np.zeros((H, W), bool)
    for a in range(-3, 8):
        for b in range(-7, 8):
            if (b / 6.5) ** 2 + ((a - 2) / 4.6) ** 2 < 1: om |= np.roll(np.roll(zout, a, 0), b, 1)
    om &= yy > 57
    s.img[om & (yy > 56) & water] = on                                            # ondiep: lichter rood langs het zout
    for a in (4, 3, 2, 1):
        q = np.concatenate([np.zeros((a, W), bool), zout[:-a]]) & ~zout & (a <= dik + 1); s.img[q] = np.where(a > dik, zo + 3, zo + 2)[q]
    s.img[zout] = zo + 1; hoogl = zout & ((d < .62) | ~np.roll(zout, 1, 0)); s.img[hoogl] = zo
    for x, y, b in ((12, 91, [(0, 0), (4, 2), (3, 4)]), (40, 91, [(0, 0), (-3, 2), (-2, 4)]), (106, 88, [(0, 0), (5, 2), (4, 5)]), (112, 89, [(0, 0), (5, 0)]), (141, 98, [(0, 0), (3, 2), (8, 2)]), (168, 101, [(0, 0), (-3, 3), (-1, 5)]),
                    (186, 101, [(0, 0), (6, 2), (12, 1)]), (207, 99, [(0, 0), (-2, 3), (2, 5)]), (228, 95, [(0, 0), (-5, 2)]), (24, 62, [(0, 0), (6, 2)]), (3, 72, [(0, 0), (-3, 3), (0, 6)])):       # barsten in de korst
        q = lijn([(x + a, y + c) for a, c in b]) & (s.img == zo); s.img[q] = zo + 2
    # rood water met lichtjes die langs de golfjes lopen
    wa = s.k([(255, 178, 150), (236, 112, 100), (214, 74, 76), (190, 48, 62)], [(255, 214, 130), (246, 130, 80), (212, 74, 68), (164, 40, 62)], [(236, 158, 180), (164, 66, 100), (122, 38, 76), (88, 22, 60)])
    s.kring(wa, 4, 9)
    z = 220 / np.maximum(yy - 44., 1); g = np.floor(z * 1.9 + .35 * np.sin(xx * 2 * np.pi / 64 + yy)); gol = (s.img == L) & (yy > 58) & (g != np.roll(g, 1, 0)) & (np.sin(xx * 2 * np.pi / np.where(yy > 78, 32, 21.33) + g * 2.6) > .35)
    gol = heel(gol, 3); s.img[gol] = (wa + (g.astype(int) + xx // 6) % 4)[gol]
    # geisers
    st = s.k([(255, 255, 255), (250, 246, 252), (240, 234, 246), (250, 246, 252)], [(255, 240, 210), (255, 226, 190), (252, 206, 172), (255, 226, 190)], [(222, 222, 246), (200, 198, 230), (178, 174, 212), (200, 198, 230)])
    s.kring(st, 4, 6); sd = s.k([(216, 206, 232), (180, 168, 208)], [(236, 164, 150), (190, 110, 132)], [(132, 124, 172), (92, 84, 136)])

    def geiser(x, voet, h, br, seed):
        q = np.random.default_rng(seed); n = int(h / 2.2)
        for i in range(n, -1, -1):
            u = i / n; cy = voet - u * h; rr = 1.6 + br * u ** .8 * (.82 + .3 * np.sin(i * 1.9)); cx = x + br * .9 * u ** 1.6 + rr * .55 * np.sin(i * 2.4) * min(1, u * 2)
            e = np.hypot(dx_(cx), (yy - cy) * 1.08) / rr; m = (e < 1) & (yy <= voet)
            l_ = (-.55 * dx_(cx) - .75 * (yy - cy)) / rr + .55 * np.sqrt(np.clip(1 - e * e, 0, 1))
            s.img[m] = np.where(l_ > .12, st + -i % 4, np.where(l_ > -.42, sd, sd + 1))[m]
        for a, w, c in ((1, br * .5 + 3, ro + 3), (0, br * .5 + 2, ro + 1)):
            m = (np.abs(dx_(x)) < w - np.abs(yy - voet - a) * 1.5) & (np.abs(yy - voet - a) < 2) & ((yy > voet - 1) | (np.abs(dx_(x)) > 2)); s.img[m] = c
    geiser(142, 52, 20, 4, 3); geiser(226, 52, 34, 6.5, 6); geiser(18, 53, 44, 8, 8); geiser(102, 56, 50, 11, 5)
    pf = s.k([(238, 202, 166)], [(242, 162, 116)], [(126, 104, 142)])
    for p_, sd_ in ((FOE, 9), (ME, 12)):
        oud = s.img.copy(); vrij(s, p_, 2); s.img[yy < p_[1]] = oud[yy < p_[1]]; platform(s, p_, (zo, pf, ro + 1, zo + 3), sd_)
    s.banden = [(0, 0, 0)]; s.deeltjes = (5, -4, 2, 7, [(255, 255, 255), (255, 226, 190), (196, 196, 232)])
    return s



# ================================================================ detailronde (30 dec): versie 2
WEG = (0, 0, 0, 0, [(0, 0, 0)] * 3)


def hemel(s, dag, avond, nacht):
    """zon en maan, elk moment op een eigen plek en altijd achter het landschap: (x, y, straal) of None"""
    c = s.k([(255, 255, 246), (255, 246, 210)], [(255, 246, 190), (255, 196, 112)], [(250, 246, 226), (190, 190, 214)]); lucht = s.img.copy()
    vrij_ = (lucht == L) & (yy < HOR)
    def zet(img, b, t):
        if b is None: return img
        x, y, r_ = b; d = np.hypot(dx_(x), yy - y); img = img.copy()
        if t < 2: img[vrij_ & (d < r_ + (3 if t == 0 else 2.5))] = c + 1; img[vrij_ & (d < r_)] = c
        else:
            img[vrij_ & (d < r_)] = c
            for a, b_, q in ((-.3, -.2, .28), (.35, .3, .24), (.1, -.6, .16)): img[vrij_ & (d < r_) & (np.hypot(dx_(x + a * r_), yy - y - b_ * r_) < q * r_)] = c + 1     # kraters
        return img
    s.img = zet(lucht, dag, 0); s.anders = {1: zet(lucht, avond, 1), 2: zet(lucht, nacht, 2)}


def omtrek(pts, seed, ruw=1.6, n=10):
    """veelhoek met een verweerde rand: hoekpunten blijven, de stukken ertussen krijgen kleine sprongen"""
    r = np.random.default_rng(seed); o = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        k = max(1, int(np.hypot(x1 - x0, y1 - y0) / n * 2)); o.append((x0, y0))
        for j in range(1, k): o.append((x0 + (x1 - x0) * j / k + r.uniform(-ruw, ruw), y0 + (y1 - y0) * j / k + r.uniform(-ruw, ruw)))
    return vlak(o)


def gelaagd(m, v, seed, dik=7., breed=15., basis=.5, bol=2.2, tonen=5, bocht=.5):
    """gelaagde rots in masker m. v = laagcoordinaat (loopt met de lagen mee); lagen zijn om en om hard (steekt uit, vangt licht) en zacht
    (ligt terug), gebroken in schuine blokken. basis = hoeveel licht de wand krijgt. Geeft toon 0 (licht) .. tonen - 1"""
    r = np.random.default_rng(seed); n1, n2, n3 = (wn(H, W, c, seed + k) - .5 for k, c in ((1, 12.8), (2, 6.4), (3, 25.6)))
    grens_ = np.cumsum(r.uniform(.55, 1.5, 80)) * dik; grens_ -= grens_[40]
    w = v + n1 * dik * bocht + n3 * dik * bocht * 1.5; i = np.searchsorted(grens_, w); i = np.clip(i, 1, 79); f = (w - grens_[i - 1]) / (grens_[i] - grens_[i - 1])
    hard = r.random(81)[i]                                                 # per laag
    X = (xx + n2 * 4 + (w * .45)) / breed + r.random(81)[i] * 3; nx = W / breed; b = np.floor(X).astype(int); g = X - b                       # blokken binnen de laag; naden schuin
    J = r.random((81, 64)); br = J[i, b % 64]
    smal = wn(H, W, 21.33, seed + 7); hel = np.roll(smal, -2, 1) - np.roll(smal, 2, 1)                                     # grote bollingen en inhammen
    l_ = basis + hel * bol + np.where(hard > .5, .12, -.12) + (br - .5) * .26 - (g - .5) * .14 + (.08 - f * .16)
    t = np.clip(((1 - l_) * tonen).astype(int), 1, tonen - 1); t = clean(np.where(m, t, 0) + 1, 3) - 1                      # het lichtst is alleen voor de randen
    for q_ in range(1, tonen):                                             # vlekjes gaan op in hun omgeving
        k_ = (t == q_) & m; los = k_ & ~heel(k_, 9); t = np.where(los, np.where(q_ > 1, q_ - 1, q_ + 1), t)
    d = lambda a, k: (a != np.roll(a, k[0], k[1]))
    sterk = r.random(81)[i] > .38; stuk = np.sin(xx * 2 * np.pi / 64 + r.random(81)[i] * 6.28) > -.72                        # randen lopen lang door, met een enkele onderbreking
    voet = heel(d(i, (-1, 0)) & m & sterk & stuk, 5); t = np.where(voet, np.minimum(t + 2, tonen - 1), t)                      # onder de uitstekende rand schaduw
    kop = heel(d(i, (1, 0)) & m & sterk & stuk, 5); t = np.where(kop, np.maximum(t - 1, 0), t)                             # bovenrand vangt licht
    naad = heel(d(b, (0, 1)) & ~d(i, (0, 1)) & m & (br > .5) & (f > .1) & (f < .85), 3); return np.where(naad & ~voet & ~kop, np.minimum(t + 1, tonen - 1), t)


def puin(s, plekken, c, seed):
    for k, (x, y, w, h) in enumerate(plekken): kei(s, x, y, w, h, c, seed + k)


def kloven_2():
    s = Scene('kloven_2'); s.zacht = True; s.schaduw = [(196, 116, 82), (140, 60, 74), (40, 38, 88)]
    s.helling = [(0, (70, 160, 232), (84, 56, 140), (6, 10, 44)), (30, (170, 220, 244), (250, 140, 120), (28, 40, 100)), (47, (246, 246, 226), (255, 224, 150), (92, 108, 170)),
                 (48, (120, 206, 222), (250, 176, 130), (70, 104, 160)), (62, (60, 178, 208), (196, 104, 128), (38, 70, 130)), (111, (24, 112, 172), (84, 44, 110), (12, 26, 78))]
    s.img[:] = L; sterretjes(s, 40, 28, 9)
    # een rotsfamilie: rechts zon (0-4), links dezelfde steen in de schaduw met strooilicht (2-6)
    ro = s.k([(255, 214, 158), (246, 168, 112), (222, 124, 86), (184, 90, 76), (146, 70, 72), (110, 54, 68), (74, 38, 58)],
             [(255, 206, 128), (244, 142, 86), (206, 92, 78), (160, 66, 78), (124, 50, 76), (90, 38, 70), (58, 24, 58)],
             [(148, 148, 194), (112, 112, 166), (82, 82, 138), (60, 60, 116), (44, 44, 98), (32, 32, 80), (20, 20, 60)])
    ver = s.k([(240, 190, 160), (222, 162, 142), (200, 140, 136)], [(250, 168, 124), (226, 130, 114), (190, 100, 116)], [(86, 96, 152), (70, 80, 136), (56, 66, 120)])
    VX, VY = 112., 48.; v = (yy - VY) / (np.abs(xx - VX) + 34.) * 100                             # lagen lopen naar het verdwijnpunt
    def wand(pts, seed, basis, eerste, tonen, dik=8., breed=15., bol=2.2, vv=None, kleur=None, lip=True):
        m = omtrek(pts, seed); op = kleur is None
        for a in ((1, 2) if op else ()): q = (np.roll(m, a, 1) | np.roll(m, -a, 1)) & ~m & (s.img >= ro) & (s.img < ro + 7); s.img[q] = np.minimum(s.img + 1, ro + 6)[q]      # wat erachter ligt, zakt weg in de schaduw
        t = gelaagd(m, v if vv is None else vv, seed, dik, breed, basis, bol, tonen); s.img[m] = ((ro if kleur is None else kleur) + eerste + t)[m]
        if lip:
            b = m & ~np.roll(m, 1, 0) & (yy > 0); b &= np.roll(b, 1, 1) | np.roll(b, -1, 1); s.img[b] = (ro if kleur is None else kleur) + max(eerste - 1, 0)
        return m
    # ver weg, in de nevel
    wand([(56, 8), (70, 18), (76, 27), (84, 31), (88, 38), (95, 41), (99, 46), (103, 50), (98, 54), (84, 60), (56, 66)], 11, .42, 0, 3, 10, 11, 1.4, kleur=ver, lip=False)
    wand([(121, 50), (127, 46), (130, 40), (137, 36), (141, 27), (150, 21), (156, 12), (176, 8), (176, 62), (140, 58), (126, 53)], 12, .62, 0, 3, 10, 11, 1.4, kleur=ver, lip=False)
    # rechts, in de zon
    wand([(133, 58), (135, 50), (142, 47), (144, 37), (152, 34), (153, 23), (163, 19), (165, 8), (173, 4), (175, -6), (262, -6), (262, 75), (150, 72)], 23, .55, 0, 5, 8, 17, 1.5)
    wand([(262, -8), (214, -8), (211, 5), (204, 10), (203, 22), (195, 27), (192, 40), (184, 46), (182, 60), (190, 112), (262, 112)], 31, .53, 0, 5, 9, 19, 1.5)
    # links, in de schaduw
    wand([(20, -6), (46, -6), (52, 4), (59, 8), (61, 18), (69, 23), (71, 33), (79, 38), (81, 47), (89, 52), (91, 59), (83, 65), (72, 69), (62, 78), (20, 80)], 45, .62, 2, 4, 8, 15, 1.4)
    wand([(-6, -6), (27, -6), (31, 7), (38, 12), (40, 25), (47, 30), (49, 43), (58, 49), (61, 58), (67, 65), (66, 74), (58, 80), (55, 91), (47, 99), (45, 113), (-6, 113)], 52, .58, 2, 5, 8, 17, 1.4)
    # begaanbare richels links, van boven gezien, met een schaduw eronder
    for bo, on in (([(-6, 75), (10, 70), (26, 67), (40, 60), (52, 57.5), (64, 60)], [(64, 60.5), (54, 62), (44, 66), (30, 73), (12, 78), (-6, 82)]), ([(-6, 106), (8, 100), (22, 97), (34, 88), (48, 80), (58, 77), (67, 73)], [(67, 73.5), (58, 81), (50, 86), (38, 95), (28, 103), (12, 108), (-6, 114)])):
        on_ = boog(on, 8); m = vlak(boog(bo, 8) + on_); s.img[m] = ro + 1; s.img[m & ~np.roll(m, 1, 0)] = ro + 3; s.img[m & ~np.roll(m, -1, 0)] = ro
        for k_ in (1, 2, 3): q = np.roll(m, k_, 0) & ~m & (s.img >= ro) & (yy > 50); s.img[q] = np.maximum(s.img, ro + (6 if k_ < 3 else 5))[q]
    # rivier: traag, lange zachte golflijnen
    ze = s.k([(150, 224, 232), (112, 204, 222), (84, 190, 214), (112, 204, 222)], [(248, 178, 144), (226, 146, 136), (204, 122, 132), (226, 146, 136)], [(108, 144, 196), (82, 118, 176), (62, 98, 158), (82, 118, 176)])
    s.kring(ze, 4, 24); wit = s.k([(232, 250, 250)], [(255, 226, 192)], [(170, 196, 234)])
    water = (s.img == L) & (yy >= HOR); z = 300 / np.maximum(yy - 46.5, 1); X = (xx - VX) * z / 100
    g = np.floor(z * 1.5 + .35 * np.sin(X * 1.7 + z) + .2 * np.sin(X * 3.7 - z)); gol = water & (g != np.concatenate([g[:1], g[:-1]])) & (np.sin(X * 2.3 + g * 2.3) > .25) & (yy > 50)
    gol = heel(gol, 4); s.img[gol] = (ze + (g.astype(int) + xx // 16) % 4)[gol]
    # zuil onder het platform: een eigen, scheve rots met een uitloper links en blokken aan de voet
    zv = yy + (xx - 150) * .16 + 5 * np.sin((xx - 128) / 34.)
    zuil = [(122, 70), (232, 70), (226, 82), (217, 87), (219, 95), (210, 99), (213, 114), (121, 114), (124, 106), (133, 102), (131, 93), (139, 89), (137, 84), (126, 80)]
    m = omtrek(zuil, 71, 1.0); t = gelaagd(m, zv, 74, 6, 16, .66, 1.6, 5); val = np.clip((xx - 178) / 17., 0, 2.4) + np.clip((92 - yy) / 7., 0, 1.2); s.img[m] = (ro + np.minimum(np.floor(t * .8 + val).astype(int), 6))[m]
    bd = m & ~np.roll(m, -1, 1); s.img[bd] = ro + 6
    puin(s, [(126, 111, 6, 7), (134, 114, 5, 6)], ro + 1, 80); puin(s, [(56, 100, 5, 6), (49, 104, 6, 8), (63, 83, 4, 5), (72, 72, 4, 4), (90, 60, 3, 3)], ro + 3, 90)
    rots_ = (s.img >= ro) & (s.img < ze); w2 = ~rots_ & (yy > HOR + 1)
    sch = w2 & (np.roll(rots_, 1, 0) | np.roll(rots_, 1, 1) | np.roll(rots_, -1, 1)); s.img[sch] = np.where(np.sin(xx * .7 + yy * .9) > -.55, wit, ze + 1)[sch]
    pf = s.k([(250, 208, 148)], [(246, 176, 116)], [(126, 128, 176)])
    for p_, sd in ((FOE, 9), (ME, 12)): platform(s, p_, (ro, pf, ro + 3, ro + 5), sd)
    hemel(s, None, (112, 41, 11), (118, 12, 6)); s.deeltjes = WEG; s.banden = [(0, 0, 0)]
    return s


# ---------------------------------------------------------------- Pincho Road
def lijf(pts, dikte, n=26):
    """organische buis: straal verandert langs de lijn. Geeft masker, dwarsplek (-1 links .. 1 rechts, ribben komen in de kop samen) en plek langs de lijn"""
    p = np.array(boog(pts, n)); t = np.linspace(0, 1, len(p)); rr = np.interp(t, np.linspace(0, 1, len(dikte)), dikte)
    lang = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; eind = np.clip(1 - (lang[-1] - lang) / (rr[-1] * 1.5), 0, 1); rr = rr * np.sqrt(1 - .62 * eind ** 2)            # ronde schouders
    best, u, tt = np.full((H, W), 9.), np.zeros((H, W)), np.zeros((H, W)); ta = np.gradient(p, axis=0); ta /= np.maximum(np.hypot(*ta.T), 1e-6)[:, None]
    for (x, y), (tx, ty), r_, q in zip(p, ta, rr, t):
        a, b = dx_(x), yy - y; d = np.hypot(a, b) / r_; m = d < best
        dw = (a * -ty + b * tx) / r_; la = (a * tx + b * ty) / r_                             # dwars en langs
        dw = dw / np.sqrt(np.maximum(1 - np.minimum(la, .96) ** 2, .08)) if q == 1 else dw
        best = np.where(m, d, best); u = np.where(m, np.clip(dw, -1, 1), u); tt = np.where(m, q, tt)
    return best < 1, u, tt


def cactuswoestijn_2():
    s = Scene('cactuswoestijn_2'); s.zacht = True; s.schaduw = [(196, 104, 66), (128, 52, 70), (40, 36, 84)]
    s.helling = [(0, (0, 134, 168), (60, 22, 84), (4, 10, 34)), (22, (62, 186, 196), (170, 46, 92), (10, 38, 72)), (47, (214, 240, 204), (255, 142, 74), (34, 98, 116)),
                 (48, (240, 160, 96), (226, 104, 72), (62, 62, 108)), (74, (236, 148, 88), (204, 84, 70), (52, 50, 98)), (111, (214, 116, 74), (156, 56, 68), (36, 34, 80))]
    s.img[:] = L; sterretjes(s, 60, 28, 7)
    ro = s.k([(255, 200, 142), (242, 146, 96), (210, 98, 76), (162, 62, 66), (108, 40, 60)], [(255, 176, 104), (226, 104, 76), (176, 62, 70), (122, 36, 66), (74, 22, 58)], [(128, 122, 168), (98, 90, 144), (70, 62, 118), (48, 42, 92), (28, 26, 66)])
    # rotsformaties: scheve lagen, een voet van puin
    for pts, sd, h in (([(2, 52), (8, 46), (17, 44), (20, 35), (24, 33), (26, 25), (33, 22), (36, 16), (46, 13), (57, 15), (61, 21), (66, 22), (69, 31), (76, 33), (79, 40), (87, 42), (92, 47), (102, 52)], 5, .17),
                       ([(170, 52), (178, 47), (186, 45), (190, 37), (196, 35), (199, 26), (205, 24), (207, 13), (214, 8), (228, 7), (236, 11), (240, 20), (246, 24), (248, 36), (256, 41), (262, 52)], 16, -.13)):
        m = omtrek(pts, sd, 1.1) & (yy < 52); x0 = (pts[0][0] + pts[-1][0]) / 2
        t = gelaagd(m, yy + h * (xx - x0) + 2 * np.sin(xx / 17.), sd, 6., 13, .62, 1.7, 5); val = np.clip((dx_(x0) - 12) / 22., 0, 1.3)
        s.img[m] = (ro + np.minimum((t + val).astype(int), 4))[m]; s.img[rand(m) & (~np.roll(m, 1, 1) | ~np.roll(m, 1, 0))] = ro; s.img[rand(m) & ~np.roll(m, -1, 1)] = ro + 4
        r = np.random.default_rng(sd)
        for x in np.arange(pts[0][0] + 4, pts[-1][0] - 2, 6.5): kei(s, x + r.uniform(-1.5, 1.5), 52 + r.integers(0, 2), r.uniform(2.2, 4.4), r.uniform(2.5, 5), ro + 1, int(x) + sd)
    zs = s.k([(252, 226, 176), (246, 208, 152), (238, 190, 132), (230, 174, 120), (238, 190, 132)], [(252, 192, 132), (244, 166, 112), (230, 140, 100), (210, 116, 94), (230, 140, 100)], [(140, 164, 194), (120, 142, 178), (100, 120, 162), (82, 100, 144), (100, 120, 162)])
    s.kring(zs, 5, 18); gd = s.k([(248, 178, 112)], [(236, 128, 84)], [(76, 74, 124)]); sch = s.k([(200, 108, 68)], [(134, 48, 66)], [(36, 34, 80)])
    for y in range(0, 53):
        t = (52 - y) / 52.; hw = 1.6 + 13 * t ** 1.6 + 1.2 * np.sin(y * .9); c = 136 + 5 * np.sin(y / 8.) * (1 - t * .4) - 3 * t
        for x in range(int(c - hw), int(c + hw) + 1):
            u = (x - c) / hw; s.img[y, x % W] = zs + int(200 + u * 2.2 + y * .55 - u * u * 2.4) % 5
    for a, b, w in ((129, 51, 5), (135, 52, 6), (143, 51, 5)): s.img[((dx_(a) / w) ** 2 + ((yy - b + 1) / 2.6) ** 2 < 1)] = gd
    ca = s.k([(212, 236, 148), (136, 198, 108), (74, 156, 98), (36, 108, 86), (16, 60, 66)], [(255, 200, 120), (184, 150, 88), (112, 108, 84), (62, 66, 78), (34, 26, 62)], [(146, 208, 198), (78, 148, 150), (44, 106, 124), (22, 68, 96), (8, 28, 56)])
    bl = s.k([(255, 236, 244), (244, 92, 148)], [(255, 230, 180), (250, 90, 120)], [(255, 236, 255), (240, 130, 210)])

    def deel(pts, dikte, bloem):
        m, u, tt = lijf(pts, dikte); r_ = max(dikte); n = max(3, int(round(r_ * .95))); phi = np.arcsin(np.clip(u, -1, 1)) / np.pi + .5          # 0 links .. 1 rechts
        t = np.where(phi < .30, 1, np.where(phi < .62, 2, 3)); rib = (phi * n) % 1
        t = np.where((rib < .34) & (phi * n > 1) & (phi < .93), t + 1, t); t = np.where((rib > .5) & (rib < .9) & (phi < .5), t - 1, t)                # groef donker, rug licht
        s.img[m] = (ca + np.clip(t, 0, 4))[m]
        e = m & (~np.roll(m, -1, 1) | ~np.roll(m, -1, 0)); s.img[e] = ca + 4; s.img[m & ~np.roll(m, 1, 1) & ~e] = ca + 2
        if bloem:
            x, y = pts[-1]; y = y - dikte[-1] * .62
            for a, b, c in ((-2, 0, 1), (-1, -1, 1), (0, -1, 0), (1, -1, 1), (2, 0, 1), (0, 0, 1), (-1, 0, 0), (1, 0, 0)):
                if 0 <= y + b < H: s.img[int(y + b), int(round(x + a)) % W] = bl + c
        return m

    def cactus(x, voet, romp, dik_, armen, voor=()):
        """romp = punten boven de voet (dx, hoogte); armen = (punten, dikte)"""
        oud = s.img.copy(); al = np.zeros((H, W), bool)
        for k, (p, d_) in enumerate(list(armen) + [(romp, dik_)] + list(voor)): al |= deel([(x + a, voet - b) for a, b in p], d_, True) 
        w = max(dik_); onder_ = yy > voet + .8 * np.sqrt(np.clip(1 - (dx_(x) / (w + 1)) ** 2, 0, 1)); s.img[onder_ & al] = oud[onder_ & al]; al &= ~onder_
        ys, xs = np.nonzero(al)                                               # slagschaduw: de echte vorm, plat op het zand
        for Y, X in zip(ys, xs):
            h = voet - Y; a, b = int(X + h * .62 + 1) % W, int(voet + h * .17 + .5)
            for q in (0, 1):
                if b < H and s.img[b, (a + q) % W] in (L, gd) and b >= voet: s.img[b, (a + q) % W] = sch
        for a, b, w_ in ((-w * .5, .6, w * .6 + 2), (w * .5, 1, w * .6 + 2.5)):                           # zand tegen de voet
            q = ((dx_(x + a) / w_) ** 2 + ((yy - voet - b) / 1.45) ** 2) < 1; s.img[q] = gd
        for a, b in ((-w - 2, 1), (w + 1, 2)):
            X, Y = int(x + a) % W, int(voet + b); s.img[Y, [X, (X + 1) % W]] = ro; s.img[Y + 1, [X, (X + 1) % W, (X + 2) % W]] = ro + 3
    # in de verte: kleine, echte cactusvormen
    vorm = [["....l....", "...lmd...", "...lmd...", ".l.lmd...", "lm.lmd.l.", "lm.lmd.md", "lm.lmd.md", "lmmlmd.md", ".mmlmdmmd", "...lmdmd.", "...lmd...", "...lmd...", "...lmd..."],
            ["...l....", "..lmd...", "..lmd.l.", "..lmd.md", "l.lmd.md", "m.lmdmmd", "mmlmdmd.", ".mlmd...", "..lmd...", "..lmd..."], ["..l..", ".lmd.", ".lmd.", ".lmdl", ".lmmd", ".lmd.", ".lmd.", ".lmd."]]
    for x, y, k in ((156, 53, 1), (166, 52, 2), (184, 52, 0), (199, 52, 2), (212, 52, 1), (88, 56, 2)):
        for j, rij in enumerate(vorm[k]):
            for i, c in enumerate(rij):
                if c != '.': s.img[y - len(vorm[k]) + j, (x + i - len(rij) // 2) % W] = ca + dict(l=1, m=2, d=4)[c]
        for i in range(5): s.img[y, (x + i) % W] = sch
    cactus(69, 60, [(0, -1), (.5, 9), (0, 17), (-.5, 23)], (2.6, 2.9, 2.8, 2.2), [([(1, 8), (6, 8), (8.5, 12), (8, 19)], (1.6, 1.9, 1.9, 1.7))])
    cactus(234, 56, [(0, -2), (1, 14), (.4, 30), (-1, 45)], (3.6, 4.3, 4.4, 3.4), [([(-2, 17), (-9, 17), (-12.5, 22), (-12, 34)], (2.2, 2.7, 2.9, 2.4)), ([(2, 26), (9, 26), (13, 31), (12, 41)], (2.2, 2.6, 2.8, 2.3))])
    cactus(44, 71, [(0, -2), (-.6, 10), (.3, 20), (1, 27)], (3, 3.6, 3.7, 2.9), [([(-1, 11), (-7, 11), (-10, 15), (-9.3, 24)], (1.8, 2.2, 2.4, 2.)), ([(1, 7), (7, 7), (10, 11), (9.6, 17)], (1.8, 2.1, 2.2, 1.9))])
    cactus(98, 72, [(0, -2), (1, 18), (1.4, 40), (-.6, 62)], (4.9, 6.1, 6.5, 4.9), [([(-3, 24), (-12, 23), (-17.5, 29), (-17, 40), (-16, 48)], (3, 3.6, 4, 4, 3.2))], [([(4, 32), (12, 31), (17, 37), (17, 48), (15.4, 58)], (2.8, 3.3, 3.7, 3.7, 3))])
    cactus(14, 85, [(0, -2), (-1, 22), (-1, 48), (1.2, 71)], (5.6, 7., 7.3, 5.4), [([(-4, 44), (-13, 43), (-18, 49), (-17, 62)], (3, 3.6, 4, 3.4))], [([(5, 29), (14, 27), (20, 33), (20.5, 44), (18.6, 56)], (3.2, 3.8, 4.2, 4.3, 3.4))])
    for x, y, h, w in ((100, 92, 9, 4.4), (27, 98, 8, 3.8), (226, 99, 11, 4.8)): cactus(x, y, [(0, 2), (0, h * .55), (0, h - 3)], (w * .85, w, w * .8), [])
    for x, y in ((36, 80), (64, 92), (118, 76), (152, 97), (168, 104), (206, 93), (10, 100), (86, 78), (186, 99), (30, 62)):
        if s.img[y, x] == L: s.img[y, x:x + 3] = gd; s.img[y + 1, x:x + 3] = ro + 2; s.img[y + 1, x + 3] = s.img[y + 2, x + 1:x + 5] = sch
    for x, y, w, h, z in ((133, 98, 7, 8, 31), (143, 100, 4, 4, 32), (42, 93, 4, 4, 33), (250, 96, 6, 7, 34)): s.img[((dx_(x + 4) / (w + 3)) ** 2 + ((yy - y) / 2.) ** 2) < 1] = sch; kei(s, x, y, w, h, ro, z, 5)
    pf = s.k([(255, 212, 150), (246, 178, 114)], [(255, 178, 106), (230, 124, 82)], [(126, 126, 172), (88, 86, 138)])
    for p_, sd in ((FOE, 9), (ME, 12)): platform(s, p_, (pf, pf + 1, ro + 3, ro + 4), sd)
    hemel(s, None, (130, 40, 13), (162, 10, 6)); s.banden = [(0, 0, 0)]; s.deeltjes = WEG
    return s


def woestijnroute_2():
    s = woestijnroute('woestijnroute_2', True); s.zacht = True; hemel(s, (20, 9, 8), (135, 39, 13), (146, 11, 6))
    s.deeltjes = (7, 1, 2, 4, [(255, 244, 206), (255, 214, 150), (190, 190, 220)]); return s


def rodelagune_2():
    s = rodelagune(); s.naam = 'rodelagune_2'; s.zacht = True; s.deeltjes = WEG
    s.kringen = [(q, 28 if n == 0 else 18) for n, (q, _) in enumerate(s.kringen)]; return s            # eerst het water, dan de stoom


SCENES = [woestijnroute, woestijnroute_2, cactuswoestijn, cactuswoestijn_2, kloven, kloven_2, rodelagune, rodelagune_2]
