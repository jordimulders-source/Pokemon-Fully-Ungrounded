"""Ronde 6, waterkant: strandroute (Marea Coast), zeeroute (Azul Strait), meerroute (Orilla Walk), waterval (Waterval).
Elke plek een eigen opbouw: schuine kustlijn, reuzenboog om de tegenstander, spiegelende plassen in goudgeel gras, halve kring van vallen."""
import numpy as np
from gevechtsachtergronden import (Scene, W, H, L, HOR, FOE, ME, yy, xx, schijf, platform, heel, onder, noise, wn, fbm, puffs, clean, vrij, bodem, VRIJ)


# ================================================================ gereedschap
def kls(s, dag, av, na):
    """kleurreeks: avond en nacht als lijst, of als (vermenigvuldiging, optelling) van de dag"""
    f = lambda q: q if isinstance(q, list) else [tuple(min(255, max(0, c[i] * q[0][i] + q[1][i])) for i in range(3)) for c in dag]
    return s.k(dag, f(av), f(na))


def flits(s, reeks, tempo):
    """een vak met een eigen filmpje: elk vak kost een kleur, de andere standen van de kring komen niet in het beeld. reeks = [(dag, avond, nacht), ...]"""
    n = s.k(*[[q[t] for q in reeks] for t in range(3)]); s.kring(n, len(reeks), tempo); return n


def rustig(s, tempo):
    """detailronde: geen deeltjes, kringen vloeien, en per kring (eerste kleur) een nieuw tempo"""
    s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.zacht = True; s.kringen = [(r, tempo.get(r[0], t_)) for r, t_ in s.kringen]


def versie(f, n, wolken=False):
    """scene f in versie n (detailronde); wolken = met de wolken zonder rechte onderkant"""
    def g():
        VRIJ[0] = wolken
        try: s = f(n)
        finally: VRIJ[0] = False
        s.naam = f'{f.__name__}_{n}'; return s
    g.__name__ = f'{f.__name__}_{n}'; return g


def lus(punten):
    """gladde, rondlopende lijn y(x) door de punten"""
    p = sorted(punten); X = np.array([a for a, _ in p], float); Y = np.array([b for _, b in p], float)
    X = np.concatenate([X - W, X, X + W]); Y = np.concatenate([Y] * 3); g = np.diff(Y) / np.diff(X); m = np.zeros(len(X))
    m[1:-1] = np.where(g[1:] * g[:-1] > 0, 2 * g[1:] * g[:-1] / np.where(g[1:] + g[:-1] == 0, 1, g[1:] + g[:-1]), 0)
    x = np.arange(W); i = np.searchsorted(X, x, 'right') - 1; h = X[i + 1] - X[i]; u = (x - X[i]) / h
    return (2 * u ** 3 - 3 * u ** 2 + 1) * Y[i] + (u ** 3 - 2 * u ** 2 + u) * h * m[i] + (3 * u ** 2 - 2 * u ** 3) * Y[i + 1] + (u ** 3 - u ** 2) * h * m[i + 1]


def zet(img, x, y, c):
    x, y = int(np.floor(x + .5)) % W, int(np.floor(y + .5))
    if 0 <= y < H: img[y, x] = c


def blad(img, x, y, len_, hoek, zwaarte, breed, c):
    """palmblad: boog met neerhangende slippen; c = licht (nerf en bovenkant), midden, donker (onderrand)"""
    vx, vy = np.cos(hoek), np.sin(hoek); n = int(len_ * 2); st = len_ / n; pad = []; m = np.zeros((H, W), bool); nerf = []
    for i in range(n):
        pad.append((x, y, vx)); x += vx * st; y += vy * st; vy += zwaarte * st; q = np.hypot(vx, vy); vx, vy = vx / q, vy / q
    for i, (a, b, d) in enumerate(pad):
        u = i / n; l_ = breed * min(1, u * 5 + .3) * (1 - u ** 2.4) ** .8; tand = (i % 7) / 6                     # elke slip loopt schuin af naar een punt
        l_ *= .62 + .38 * (1 - tand)
        for j in np.arange(0, l_ + .01, .5): zet(m, a + np.sign(d) * j * .5, b + j, True)
        nerf.append((a, b, u))
    img[m] = c + 1; img[m & ~np.roll(m, -1, 0)] = c + 2; img[m & ~np.roll(m, -2, 0) & np.roll(m, -1, 0) & (np.hypot((xx - pad[0][0] + 128) % W - 128, yy - pad[0][1]) < len_ * .45)] = c + 2
    for a, b, u in nerf: zet(img, a, b, c if u < .9 else c + 1)


def stam(img, x0, y0, x1, y1, bol, dik, c):
    """gebogen palmstam met ringen; c = licht, midden, donker"""
    n = int(abs(y1 - y0)) + 1
    for i in range(n):
        u = i / max(1, n - 1); x = x0 + (x1 - x0) * u + bol * np.sin(np.pi * u) ; y = y0 + (y1 - y0) * u
        w = dik * (1 - .38 * u) * (1.35 if u < .06 else 1.15 if u < .12 else 1)
        for j in np.arange(-w / 2, w / 2 + .01, .5):
            f = j / w * 2; ring = i % 5 == 4
            zet(img, x + j, y, c + (2 if f > .45 or ring and f > -.3 else 0 if f < -.25 and not ring else 1))


def palm(img, x0, y0, x1, y1, bol, dik, maat, st, bl, hoeken=None, breed=.27):
    stam(img, x0, y0, x1, y1, bol, dik, st)
    for h, l_ in hoeken or ((-2.75, .85), (-.45, .85), (-1.95, .7), (-1.15, .7), (3.05, 1), (.1, 1), (-2.45, 1), (-.75, 1), (2.7, .72), (.5, .72)):
        blad(img, x1, y1, maat * l_, h, .062 * 26 / maat, maat * breed, bl)


def kei(img, cx, voet, a, h, c, seed=1, boven=None):
    """zwerfkei met facetten en een vlakke voet; c = licht, midden, donker, naad"""
    r = np.random.default_rng(seed); k = [r.uniform(.86, 1.08) for _ in range(9)]
    dx = (xx - cx + 128) % W - 128; u = dx / a
    top = voet - h * np.interp(u, [-1, -.8, -.45, -.1, .3, .65, .9, 1], [0, .45, .88 * k[0], 1, .93 * k[1], .7 * k[2], .32, 0])
    m = (np.abs(u) < 1) & (yy >= top) & (yy <= voet); v = (yy - top) / h; sch = u * .9 + v * .75
    t = np.where((v < .30 + .1 * k[3]) & (u < .25 * k[4]) | (u < -.55) & (v < .45), 0, np.where(sch > .72, 2, 1))
    img[m] = c + t[m]; rand = m & (~np.roll(m, -1, 0) | ~np.roll(m, -1, 1) & (u > 0)); img[rand] = c + 2
    return m


def cumulus(s, w, bollen, voet, links=None):
    """wolk uit ronde bollen (x, y, straal), van achter naar voren; w = licht, midden, schaduw, onderrand"""
    if VRIJ[0] and voet == 12: bollen = [(a, b + 1.5 + 1.2 * np.sin(a * .13), q) for a, b, q in bollen]; voet = 17                       # losse, scheve wolk: de bollen zelf vormen de onderkant
    m = np.zeros((H, W), bool); t = np.zeros((H, W), int)
    for a, b, q in bollen:
        dx = ((xx - a + 128) % W - 128); e = np.hypot(dx, (yy - b) * 1.08) < q; l_ = np.hypot(dx + q * .26, (yy - b) * 1.08 + q * .30) < q * .80; k = np.hypot(dx + q * .12, (yy - b) * 1.08 + q * .16) < q * .93
        t[e] = 2; t[e & k] = 1; t[e & l_] = 0; m |= e
    if VRIJ[0] and voet < 60: voet = bodem(min(voet, 45), 3 + voet, 4.5 if voet > 20 else 5)
    m &= yy <= voet; t[m & (yy > voet - 2)] = np.maximum(t, 2)[m & (yy > voet - 2)]; s.img[m] = (w + t)[m]
    return m


def rots(m, seed, cel=9., plat=.75, tonen=4, zacht=5, spreiding=.55):
    """rots uit vlakke facetten binnen masker m, licht van linksboven; geeft toon 0 (licht) .. tonen - 1"""
    b = np.pad(m.astype(float), ((8, 8), (0, 0)), 'edge')
    for _ in range(zacht):
        b = (b + np.roll(b, 1, 0) + np.roll(b, -1, 0)) / 3; b = (b + np.roll(b, 1, 1) + np.roll(b, -1, 1)) / 3
    b = b[8:8 + H]; gy, gx = np.gradient(b); gx = (np.roll(b, -1, 1) - np.roll(b, 1, 1)) / 2
    n1, n2 = wn(H, W, cel, seed + 1) - .5, wn(H, W, cel, seed + 2) - .5
    nx = round(W / cel); r = np.random.default_rng(seed); J = r.random((64, nx, 3)); X = xx / W * nx + n1 * .9; Y = yy / (cel * plat) + n2 * .9
    bx, by = np.floor(X).astype(int), np.floor(Y).astype(int); d1 = np.full((H, W), 9e9); idn = np.zeros((H, W), int); fx = np.zeros((H, W)); fy = fx.copy()
    for a in (-1, 0, 1):
        for c in (-1, 0, 1):
            q = J[(by + c) % 64, (bx + a) % nx]; ux = X - (bx + a + .15 + .7 * q[..., 0]); uy = Y - (by + c + .15 + .7 * q[..., 1]); d = np.hypot(ux, uy)
            k = d < d1; d1 = np.where(k, d, d1); idn = np.where(k, ((by + c) % 64) * nx + (bx + a) % nx, idn); fx = np.where(k, ux, fx); fy = np.where(k, uy, fy)
    l_ = .5 + (gx + gy * 1.2) * 4.2 + (J.reshape(-1, 3)[idn, 2] - .5) * spreiding - (fx + fy) * .28
    t = np.clip(((1 - l_) * tonen).astype(int), 0, tonen - 1)
    naad = (idn != np.roll(idn, -1, 0)) | (idn != np.roll(idn, -1, 1)); t = np.where(naad & (t < tonen - 1) & (n1 + n2 > -.25), t + 1, t)
    return t


def steiger(s, dek, ho, licht, strook):
    """steiger met losse planken, een zijbalk met dikte en ronde palen; ho = vier houtkleuren, licht = bovenkant in de zon"""
    u, v = dek(.16); de = (u > 0) & (u < 41) & (np.abs(v) < 2.1) & (yy > 48)
    rnd = [0.]
    while rnd[-1] < 44: rnd.append(rnd[-1] + max(3.5, 4.4 / (484 / (17.6 + .64 * rnd[-1]) ** 2)))        # verder weg bredere planken: zo blijft elke kier een hele lijn
    nr = np.searchsorted(rnd, u, 'right'); r = np.random.default_rng(3)
    kier = de & (nr != np.roll(nr, -1, 0)) & np.roll(de, -1, 0); rug = de & np.roll(kier, 1, 0) & ~kier
    nerf = wn(H, W, 6.4, 88)[(nr * 7) % H, ((v + 3) * 12).astype(int) % W]
    s.img[de] = ho + (r.random(60)[np.minimum(nr, 59)][de] < .25)
    s.img[heel(de & (nerf > .70) & ~rug & np.roll(~kier, -1, 0) & (yy > 70), 3)] = ho + 1; s.img[rug & (yy > 62)] = licht; s.img[kier] = ho + 2
    for i in range(3):                                  # spijkers, alleen op de voorste planken
        for v_ in (-1.45, 1.6):
            q = np.where(de, np.hypot((u - (rnd[i] + rnd[i + 1]) / 2) * 1.2, (v - v_) * 4), 99); s.img[np.unravel_index(q.argmin(), q.shape)] = ho + 3
    onderkant = [max(np.nonzero(de[:, x])[0], default=-1) for x in range(W)]
    for x, Y in enumerate(onderkant):                   # zijkant: koppen van de planken, dan een doorlopende balk
        if Y < 0: continue
        T = 2 + int((Y - 46.5) * .085); s.img[Y, x] = licht if Y > 58 and not kier[Y, x] else ho + 1
        for q in range(1, T + 1): zet(s.img, x, Y + q, ho + (3 if q == T else 1 if q == 1 and nr[Y, x] % 2 else 2))
    for a in (36.5, 26.5, 17.5, 9.5, 2.6):                       # palen, van ver naar dichtbij: kop boven het dek, voet in het water
        for kant in (1.9, -1.9):
            q = np.where(de, np.hypot((u - a) * .7, v - kant), 99); Y, X = np.unravel_index(q.argmin(), q.shape); g_ = (Y - 46.5) / 43
            br = max(2, round(4.4 * g_)); top = int(Y - 1 - 5 * g_); voet = int(Y + ((8 if a < 3 else 11) * g_ if kant < 0 else 0)); X -= br // 2
            if kant < 0 and a > 3:                          # schuim om de voet
                for x in range(X - 2, X + br + 2):
                    i = min(x - X + 2, X + br + 1 - x); zet(s.img, x, voet + (i > 0), strook[4]); zet(s.img, x, voet, strook[3])
            for x in range(br):
                for y in range(top, voet + 1): zet(s.img, X + x, y, ho + (1 if x == 0 else 3 if x == br - 1 and br > 2 else 2))
                zet(s.img, X + x, top, licht if x < br - 1 or br < 3 else ho)


# ================================================================ 1. Marea Coast: schuine kustlijn, golven lopen op en af
def strandroute(versie_=1):
    s = Scene('strandroute'); r = np.random.default_rng(4)
    s.schaduw = [(214, 180, 128), (190, 112, 96), (54, 64, 104)]
    s.helling = [(0, (30, 142, 222), (92, 58, 148), (6, 14, 48)), (18, (86, 190, 240), (214, 92, 138), (14, 34, 84)), (36, (164, 226, 246), (255, 158, 112), (34, 72, 124)), (47, (222, 246, 240), (255, 222, 140), (72, 122, 158)),
                 (48, (252, 238, 200), (255, 206, 150), (98, 112, 140)), (70, (252, 232, 186), (250, 186, 136), (78, 96, 128)), (111, (242, 208, 150), (218, 138, 112), (52, 66, 106))]
    av, na = ((.95, .70, .62), (12, 2, 10)), ((.30, .40, .56), (2, 8, 26))
    s.img[:] = L
    wo = s.k([(255, 255, 255), (226, 244, 252), (178, 220, 244)], [(255, 226, 178), (255, 178, 142), (216, 112, 136)], [(92, 122, 178), (56, 84, 140), (32, 56, 108)])
    cumulus(s, wo, [(12, 40, 8), (80, 41, 8), (24, 33, 9), (68, 35, 9), (36, 25, 10), (56, 28, 9), (46, 19, 8), (34, 36, 11), (56, 38, 11), (22, 43, 9), (46, 43, 9), (68, 44, 8), (34, 46, 7), (88, 45, 6), (4, 45, 6)], 47)
    cumulus(s, wo, [(214, 24, 6), (244, 25, 6), (222, 17, 7), (236, 18, 8), (229, 11, 7), (226, 24, 8), (238, 25, 7)], 27)
    # zee: dieper water verder van de kust, de grenzen volgen de kustlijn
    kust = lus([(0, 97), (22, 93), (44, 85), (64, 75), (84, 63), (102, 54.5), (124, 50), (150, 48), (246, 48)])
    wz = 1000 / np.maximum(yy - 42., 5.5); wx = (((xx - 128)) * wz) / 128
    xl = np.where(xx > 245, xx - W, xx); wx = (xl - 128) * wz / 128                    # de naad ligt rechts buiten beeld
    kx = np.linspace(-24, 246, 800); ky = np.where(kx < 0, kust[0] - kx * .12, kust[np.clip(kx, 0, 245).astype(int)]); kz = 1000 / np.maximum(ky - 42, 5.5); kX = (kx - 128) * kz / 128
    d = np.sqrt(((wx[..., None] - kX) ** 2 + (wz[..., None] - kz) ** 2).min(-1)); zee = (yy < np.where(xl < 0, kust[0] - xl * .12, kust[xx])) & (yy >= HOR); d = np.where(zee, d, -d)
    golf = d + (wn(H, W, 12.8, 5) - .5) * 1.5 * np.clip(wz / 30, .6, 4) 
    ze = s.k([(120, 226, 216), (58, 196, 212), (26, 158, 204), (18, 118, 184)], [(250, 170, 150), (216, 118, 146), (156, 84, 146), (108, 62, 134)], [(40, 116, 146), (24, 82, 126), (16, 58, 106), (10, 40, 86)])
    zv = np.where(golf < 14, 0, np.where(golf < 34, 1, np.where(golf < 78, 2, 3)))
    # branding: een roller die naar het strand loopt
    kl_ = lambda *c: [tuple(q) for q in c]
    rol = s.k(kl_((255, 255, 255), (150, 236, 224), (120, 226, 216), (96, 214, 214), (84, 206, 212), (40, 170, 204)),
              kl_((255, 246, 216), (255, 190, 160), (250, 170, 150), (236, 146, 148), (226, 130, 146), (180, 96, 146)),
              kl_((150, 255, 238), (62, 150, 170), (40, 116, 146), (34, 104, 138), (28, 92, 132), (18, 64, 112)))
    s.kring(rol, 6, 14)
    s.img[zee] = (ze + zv)[zee]
    rz = zee & (golf >= 2.6) & (golf < 14) & (yy > 52); s.img[rz] = (rol + np.clip(((golf - 2.6) / 1.9).astype(int), 0, 5) % 6)[rz]
    # oploop: zes stroken, elk met een eigen filmpje (water komt op, trekt weg, laat nat zand achter)
    sch, wat, kant = ((255, 255, 255), (255, 246, 222), (168, 255, 240)), ((168, 238, 226), (255, 192, 166), (64, 150, 168)), ((214, 248, 238), (255, 220, 190), (104, 206, 206))
    nat, half, droog = ((206, 172, 128), (196, 120, 110), (54, 64, 104)), ((226, 194, 146), (218, 144, 120), (68, 78, 114)), ((244, 216, 164), (238, 166, 126), (80, 90, 126))
    front = [2, 1, 0, 1, 2.5, 4, 5, 4]                  # waar de waterrand staat (0 = hoogst op het strand)
    strook = []
    for z in range(6):
        q = []
        for t, p in enumerate(front):
            weg = 3 <= t <= 6
            if z < p - .4: q.append((half if z == 0 and t in (0, 1, 7) else nat) if z > 0 or t > 2 else droog if t == 0 else half)
            elif z < p + .7: q.append(kant if weg else sch)
            elif z < p + 1.7 and not weg: q.append(kant)
            else: q.append(wat)
        strook.append(flits(s, q, 14))
    lob = golf + .55 * np.sin(xx * .33 + 2 * np.sin(xx * .11))
    for z, (a, b) in enumerate(((-3.4, -2.4), (-2.4, -1.4), (-1.4, -.4), (-.4, .6), (.6, 1.6), (1.6, 2.9))):
        m = (lob >= a) & (lob < b) & (yy > 52) & (xx < 107 + 200 * (xx > 245)) & ((d > 2.6) == False); s.img[m] = strook[z]
    m = zee & (yy <= 52) & (golf < 4); s.img[m] = rol + 2
    if versie_ > 2: s.img[zee & (yy > 52) & (golf < 5) & (s.img == ze)] = strook[5]    # geen losse puntjes tussen roller en oploop
    # platforms
    zd = kls(s, [(255, 250, 226), (250, 228, 178), (222, 178, 122), (196, 146, 100)], av, na)
    for p, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p, (zd, zd + 1, zd + 2, zd + 3), sd)
    # steiger: in perspectief schuin de zee in
    ho = kls(s, [(226, 160, 106), (186, 116, 78), (132, 76, 62), (82, 48, 54)], av, na)
    def dek(h):
        Z = 900 * (1 - h) / np.maximum(yy - 46.5, 2); X = (xl - 128) * Z / 128; p0 = (-11.2, 17.6); ri = np.array((-.77, .64))
        return (X - p0[0]) * ri[0] + (Z - p0[1]) * ri[1], (X - p0[0]) * ri[1] - (Z - p0[1]) * ri[0]
    if versie_ < 3:
        u, v = dek(.16); de = (u > 0) & (u < 41) & (np.abs(v) < 2.1) & (yy > 48)
        for a in range(7, 42, 8):                           # palen aan de kant van de kijker
            q = de & (np.abs(u - a) < .5) & ~np.roll(de, -1, 0)
            if q.any():
                Y, X = [int(np.median(k_)) for k_ in np.nonzero(q)]; l_ = int((Y - 46.5) * .24) + 2; br = 2 if Y < 74 else 3
                s.img[Y:Y + l_ + 1, X:X + br] = ho + 3; s.img[Y:Y + l_, X] = ho + 2; s.img[Y + l_, max(0, X - 1):X + br + 1] = strook[3]
        for k_ in (3, 2, 1): s.img[np.roll(de, k_, 0) & ~de & ((yy > 66) | (k_ < 3))] = ho + 3 if k_ == 1 else ho + 2
        s.img[de] = np.where((u[de] % 3.4) < .5, ho + 2, np.where((u[de] // 3.4).astype(int) % 3 == 1, ho + 1, ho))
    else: steiger(s, dek, ho, kls(s, [(246, 192, 134)], av, na), strook)
    # palm
    st = ro = ho
    bl = kls(s, [(156, 214, 86), (62, 160, 84), (22, 98, 80)], av, na)
    for x, v_, h, b_ in () if versie_ > 2 else ((156, 49, 9, 1), (166, 50, 12, -1), (178, 49, 10, 1), (187, 50, 13, 1), (198, 50, 11, -1), (207, 51, 15, 1), (218, 50, 12, -1), (227, 52, 17, 1), (238, 52, 14, -1), (247, 52, 16, 1)):
        palm(s.img, x, v_, x + 2 * b_, v_ - h, b_, 1.6, h * .62, st, bl, ((-2.6, 1), (-.5, 1), (-1.9, .8), (-1.2, .8), (2.9, 1), (.2, 1)))
    if versie_ > 2:                                     # vier palmen, elk met een eigen hoogte en buiging
        for x, v_, tx, ty, b_, mt in ((161, 50, 165, 34, -2, 11), (184, 50, 179, 27, 3, 13), (204, 51, 208, 33, -3, 12), (231, 53, 226, 24, 4, 15)):
            s.img[(np.hypot((xx - x - 4) / 8, (yy - v_ - .3) / 1.5) < 1) & (yy >= HOR + 1)] = zd + 2
            palm(s.img, x, v_, tx, ty, b_, 3.6, mt, st, bl, ((2.5, .75), (.65, .75), (-1.9, .8), (-1.2, .8), (3.05, 1), (.1, 1), (-2.55, 1), (-.6, 1)), .46)
    for x, y, a, h, sd in ((143, 93, 9, 8, 5), (133, 97, 5, 4, 7), (238, 93, 8, 8, 8), (133, 52, 5, 4, 2)):
        s.img[(np.hypot(((xx - x - 2 + 128) % W - 128) / a, (yy - y) / 2.2) < 1.1) & (yy >= y - 1)] = zd + 2
        kei(s.img, x, y, a, h, ro, sd)
    for x0, y, n_ in ((86, 82, 15), (72, 92, 11), (100, 90, 12), (168, 95, 18), (196, 101, 22), (150, 105, 15), (214, 90, 10)):       # windribbels in het zand
        for i in range(n_):
            Y = y - 1.6 * np.sin(np.pi * i / n_) + .8 * np.sin(i * .9 + x0); zet(s.img, x0 + i, Y, zd); zet(s.img, x0 + i, Y + 1, zd + 2) if 1 < i < n_ - 2 else None
    s.img[(np.hypot((xx - 116) / 13, (yy - 63.5) / 2) < 1) & ~(schijf(FOE, 1) < 1.02)] = zd + 2
    palm(s.img, 108, 63, 122, 13, -9, 6, 32, st, bl)
    ho_, zd_, ro_ = range(ho, ho + 4), range(zd, zd + 4), range(rol, rol + 6)
    s.paletten = [[*range(wo, wo + 3), *range(bl, bl + 3), *ho_, *zd_], [*ro_, ze + 1, ze + 2, ze + 3, *strook[1:]], [*strook, *zd_, *ho_], [*ro_, *ho_, *strook[2:]]]
    s.img[s.img == ze] = rol + 2; s.paletten = None
    s.deeltjes = (10, 2, 2, 5, [(255, 250, 230), (255, 226, 180), (170, 240, 236)])
    s.banden = [(0, 0, 0)]
    if versie_ > 2:
        rustig(s, {rol: 22, **{q: 20 for q in strook}})
        s.paletten = [[1, 2, 3, 5, 14, 22, 62, 63, 66, 67, 68, 71, 72, 73], [5, 6, 7, 10, 11, 62, 63, 64, 65, 66, 67, 68, 69, 70], [5, 6, 8, 9, 10, 11, 12, 13, 38, 46, 54, 64, 67, 68], [8, 9, 10, 14, 22, 30, 38, 46, 54, 66, 67, 68, 69, 70]]   # gezocht: minste vervangen pixels
    return s


# ================================================================ 2. Azul Strait: open zee, een reusachtige rotsboog om de tegenstander heen
def zeeroute(versie_=1):
    s = Scene('zeeroute')
    s.schaduw = [(196, 160, 116), (170, 96, 96), (50, 60, 104)]
    s.helling = [(0, (22, 74, 184), (44, 34, 104), (4, 8, 34)), (20, (62, 136, 222), (142, 58, 122), (10, 24, 70)), (38, (146, 204, 240), (244, 122, 92), (28, 56, 116)), (47, (226, 240, 236), (255, 212, 112), (70, 108, 164)),
                 (48, (20, 96, 176), (150, 70, 118), (14, 40, 92)), (111, (12, 66, 150), (66, 34, 96), (6, 18, 58))]
    av, na = ((.92, .62, .62), (14, 4, 22)), ((.30, .38, .58), (2, 8, 30))
    s.img[:] = L
    wo = s.k([(255, 255, 255), (220, 236, 248), (176, 208, 236)], [(255, 214, 160), (252, 154, 124), (196, 92, 124)], [(80, 108, 168), (50, 76, 134), (30, 50, 104)])
    # deining: rollen die naar je toe komen
    f_ = lambda d_, a_, n_: (d_, a_, n_)
    ver = s.k(*f_([(104, 188, 226), (56, 148, 212), (34, 122, 198), (26, 108, 186), (22, 98, 176), (34, 122, 198)], [(255, 176, 122), (222, 122, 122), (178, 88, 122), (154, 74, 120), (134, 62, 116), (178, 88, 122)],
                  [(74, 128, 186), (36, 80, 142), (22, 58, 116), (16, 46, 100), (12, 38, 88), (22, 58, 116)]))
    dicht = s.k(*f_([(92, 190, 226), (36, 134, 204), (22, 108, 186), (16, 90, 172), (12, 74, 156), (18, 96, 178)], [(246, 146, 122), (178, 84, 124), (138, 62, 116), (108, 48, 108), (84, 38, 100), (118, 54, 112)],
                    [(66, 128, 186), (24, 70, 134), (14, 48, 106), (10, 36, 88), (6, 26, 70), (12, 42, 96)]))
    s.kring(ver, 6, 10); s.kring(dicht, 6, 10)
    r = np.random.default_rng(6); y0, rij = 48., 0; kop = np.zeros((H, W), bool)
    while y0 < 124:                                     # elke rij golven staat voor de vorige
        af = 1.7 + (y0 - 48) * .155; gl = max(3, round(W / (af * 6.2 + 7)))
        fase = xx[0] / W * gl + r.random() + .28 * np.sin(xx[0] * 2 * np.pi / W * int(r.integers(1, 4)) + r.random() * 6)
        i_ = np.floor(fase).astype(int) % gl; q = fase % 1; hg = r.uniform(.25, 1, gl); wit = (hg > .55) & (r.random(gl) < .6)
        hg = hg[i_] * (1 - q) + hg[(i_ + 1) % gl] * q; sp = 1 - np.abs(q * 2 - 1); vorm = sp ** 1.35
        lijn = y0 - vorm * af * .95 * hg; d_ = yy - lijn[None]; m = (d_ >= 0) & (yy >= HOR)
        stap = np.floor(d_ / af * 3.6 + .9 * (1 - vorm)[None]).astype(int)
        s.img[m] = (np.where(yy < 64, ver, dicht) + (600 - stap + rij * 2) % 6)[m]
        kop[m] = False; kop |= m & (d_ < 1 + (af > 4) * 1.2 * (vorm > .55)[None] + (af > 7) * (vorm > .7)[None]) & (vorm * hg > (.30 if af > 3 else .50))[None] & wit[i_][None]
        y0 += af; rij += 1
    # boog
    ro = kls(s, [(236, 206, 170), (190, 150, 128), (136, 100, 98), (84, 60, 76)], av, na)
    gr = kls(s, [(150, 206, 92), (74, 156, 90), (34, 104, 84)], av, na)
    bu = lus([(100, 54), (111, 52), (114, 40), (118, 30), (121, 18), (130, 9), (146, 5), (160, 3), (176, 5), (192, 4), (208, 9), (224, 14), (232, 24), (236, 36), (242, 46), (246, 53), (252, 54)])
    bi = lus([(130, 54), (134, 50), (136, 40), (141, 31), (150, 22), (162, 17), (176, 15), (190, 17), (203, 23), (210, 31), (214, 42), (217, 50), (220, 54)])
    ruw = (wn(H, W, 6.4, 21) - .5)[:, :]
    m = (yy > bu[None] + ruw[30] * 4) & (yy < 53) & ~((yy > bi[None] + ruw[60] * 3) & (xx > 129) & (xx < 221))
    t = rots(m, 31, 10, 1.1); s.img[m] = (ro + t)[m]
    top = m & ~np.roll(m, 1, 0) & (yy < 30); dek = 1.5 + 5 * wn(H, W, 5.12, 40)[9] * np.clip((34 - bu) / 20, 0, 1)
    for k_ in range(6): s.img[np.roll(top, k_, 0) & m & (k_ < dek)[None] & (bu < 24)[None]] = gr + (0 if k_ < 2 else 1)
    s.img[onder(np.isin(s.img, (gr, gr + 1)), 1) & m] = gr + 2
    sc = s.k(*[[a, b, c] for a, b, c in (((255, 255, 255), (206, 238, 246), (150, 214, 236)), ((255, 238, 206), (252, 196, 168), (222, 142, 150)), ((178, 226, 250), (120, 178, 224), (72, 128, 186)))])
    s.kring(sc, 3, 16)
    def schuim(cx, y, a):                                # branding om een voet: een rafelige rand van een paar pixels
        for x in range(int(cx - a), int(cx + a) + 1):
            u = (x - cx) / a; k_ = 2 + int(1.2 * (1 - u * u) + .9 * np.sin(x * .8 + cx)); b_ = int(abs(u) < .85) + int(abs(u) < .85 and np.sin(x * 1.1) > .3)
            for j in range(-b_, max(1, k_ - 1)): zet(s.img, x, y + j, sc if j <= 0 else sc + 1 + (x // 4) % 2)
    for x, v_, a, b, sd in ((102, 53, 7, 12, 3), (92, 52, 4, 6, 9), (246, 53, 6, 12, 4)):
        kei(s.img, x, v_, a, b, ro, sd); schuim(x, v_, a + 1)
    schuim(125, 52, 14); schuim(230, 52, 15)
    s.banden = [(0, 0, 0)]
    zd = kls(s, [(255, 246, 216), (246, 222, 168), (214, 172, 118), (166, 122, 96)], av, na)
    # eilandjes op de horizon, met de vuurtoren; de lamp flitst
    for x0, x1, h_ in ((48, 88, 6), (8, 34, 3)):
        x = np.arange(x0, x1); u = (x - x0) / (x1 - x0 - 1) * 2 - 1; top_ = 47 - np.round(h_ * (1 - np.abs(u) ** 3) ** .7 * (.85 + .15 * np.sin(x * .9)))
        for X, T, U in zip(x, top_, u):
            for Y in range(int(T), 48):
                q = Y - T; s.img[Y, X] = zd + (0 if U < .2 else 1) if Y == 47 or abs(U) > .86 else gr + (0 if q < 1 else 1 if U < .3 else 2) if q < h_ * .5 else ro + (1 if (X * 5 // 7 + Y) % 5 and U < .35 else 2)
    for Y in range(32, 43):
        b_ = 1 if Y < 39 else 2
        for X in range(65 - b_, 66 + b_): s.img[Y, X] = ro + 3 if Y in (32, 35) or Y in (38, 39) else wo + (2 if X > 65 else 0)
    lp = flits(s, [((236, 214, 150), (255, 236, 170), (255, 244, 176))] * 2 + [((236, 214, 150), (190, 110, 110), (62, 66, 110))] * 4, 14); s.img[33:35, 64:67] = lp
    cumulus(s, wo, [(8, 9, 5), (52, 10, 4), (16, 7, 6), (43, 8, 6), (25, 6, 6), (34, 5, 6), (30, 10, 6), (18, 11, 4), (42, 11, 4)], 12)
    cumulus(s, wo, [(78, 11, 3), (100, 11, 3), (84, 9, 4), (92, 8, 5), (88, 11, 4)], 12)
    for x, v_, h_ in ((16, 45, 8), (23, 44, 9)): palm(s.img, x, v_, x + 1, v_ - h_, 1, 1.4, 6, ro + 1, gr, ((-2.6, 1), (-.5, 1), (-1.9, .8), (-1.2, .8), (2.9, 1), (.2, 1)))
    rif = s.k([(120, 220, 222)], [(250, 172, 142)], [(48, 116, 160)])
    for p, sd in ((FOE, 9), (ME, 12)):
        hoek = np.arctan2((yy - p[1] - 4) / p[3], ((xx - p[0] + 128) % W - 128) / p[2]); f2 = schijf((p[0], p[1] + 4, p[2] + 12, p[3] + 7)) - .025 * np.sin(hoek * 9 + sd) - .02 * np.sin(hoek * 17)
        s.img[(f2 < 1) & (yy >= HOR + 4)] = rif; rnd = (f2 < 1) & (f2 > .95) & (yy >= HOR + 4) & (np.sin(hoek * 23 + sd) > -.55); s.img[rnd] = (sc + (hoek * 7).astype(int) % 3)[rnd]
        f = platform(s, p, (zd, zd + 1, zd + 2, zd + 3), sd)
    kop = heel(kop, 4) & (s.img >= ver) & (s.img < dicht + 6); s.img[kop] = sc; s.img[kop & ~np.roll(kop, -1, 0) & np.roll(kop, 1, 0)] = sc + 1
    v = (yy < 56) & (s.img == rif) & ((xx < 136) & (xx > 87) | (xx > 215)); s.img[v] = sc + 2
    s.paletten = [[*range(ro, ro + 4), *range(gr, gr + 3), *range(wo, wo + 3), zd, zd + 1, lp], [*range(ro, ro + 4), *range(ver, ver + 6), *range(sc, sc + 3)],
                  [*range(ver, ver + 6), *range(sc, sc + 3), *range(zd, zd + 4), rif], [*range(dicht, dicht + 6), *range(sc, sc + 3), *range(zd, zd + 4), rif]]
    s.deeltjes = (18, -2, 2, 6, [(255, 255, 255), (255, 226, 190), (180, 220, 255)])
    if versie_ > 2: rustig(s, {ver: 16, dicht: 16, sc: 20})
    return s


# ================================================================ 3. Orilla Walk: besloten, goudgeel gras om een stil meer, bos op een stenen richel
def kroon(img, bollen, c, tonen, seed, ruw=.45, dark=.82):
    """bladerkroon uit bollen (x, y, straal) van boven naar beneden"""
    t = puffs(160, [(x, y + 40, q) for x, y, q in bollen], tonen, 1, seed, rough=ruw, dark=dark)[40:40 + H]; img[t > 0] = c + t[t > 0] - 1


def meerroute(versie_=1):
    s = Scene('meerroute'); r = np.random.default_rng(12)
    s.schaduw = [(176, 134, 66), (146, 78, 60), (34, 50, 84)]
    s.helling = [(0, (150, 206, 226), (186, 96, 110), (12, 22, 56)), (20, (246, 240, 204), (255, 190, 112), (44, 74, 118)), (47, (250, 226, 160), (255, 214, 130), (60, 92, 126)),
                 (48, (246, 222, 134), (246, 176, 92), (86, 106, 118)), (75, (232, 196, 100), (224, 138, 76), (62, 82, 104)), (111, (208, 160, 74), (176, 92, 66), (38, 54, 84))]
    av, na = ((.98, .64, .54), (14, 2, 8)), ((.30, .42, .54), (0, 6, 24))
    s.img[:] = L
    bo = kls(s, [(186, 200, 92), (116, 156, 72), (66, 112, 66), (36, 70, 58)], av, na)
    ve = s.k([(176, 202, 150), (138, 176, 134), (104, 146, 122)], [(232, 140, 100), (188, 104, 92), (142, 78, 84)], [(44, 78, 104), (34, 62, 90), (24, 48, 76)])
    ro = kls(s, [(238, 186, 130), (196, 126, 88), (146, 84, 70), (86, 50, 56)], av, na); ho = ro + 1
    pl = kls(s, [(255, 238, 158), (242, 210, 112), (184, 126, 72), (142, 90, 62)], av, na)
    # bos: verre rij, dan een rij ronde bomen op de richel
    c = [(k * 17 + r.uniform(-4, 4), 17 + r.uniform(-4, 4), r.uniform(9, 12)) for k in range(16)]; kroon(s.img, sorted(c, key=lambda q: q[1]) + [(k * 16, 30, 11) for k in range(17)], ve, 3, 3, .3)
    rand = lus([(0, 41), (40, 40), (52, 36), (96, 36), (108, 42), (150, 41), (190, 43), (206, 39), (240, 39)])
    for k in range(13):
        x = k * 20 + 6 + r.uniform(-4, 4); v_ = rand[int(x) % W] + 1; q = r.uniform(8.5, 11); y = v_ - 9 - q * .6
        for X in range(-1, 2): s.img[int(y):int(v_) + 1, int(x + X) % W] = ho + X + 1
        kroon(s.img, [(x, y - q * .2, q * .85), (x - q * .55, y + q * .15, q * .62), (x + q * .55, y + q * .2, q * .62), (x, y + q * .3, q * .7), (x - q * .3, y - q * .25, q * .42), (x + q * .3, y + q * .05, q * .4)], bo, 4, 50 + k, .45, 1.02)
    m = (yy >= rand[None]) & (yy < 52); t = rots(m, 71, 9, .62, 3, 2, .8); s.img[m] = (ro + t)[m]
    lip = m & (yy < rand[None] + 2.2 + 1.6 * (wn(H, W, 3.2, 72)[4] > .55)[None]); s.img[lip] = pl + 1; s.img[lip & ~np.roll(lip, 1, 0)] = pl; s.img[onder(lip, 1) & m] = ro + 2
    voet = 50 + 2 * wn(H, W, 9.1, 73)[8]; s.img[(yy >= voet[None])] = L
    # meer
    wa = s.k([(206, 234, 226), (124, 190, 212), (82, 150, 186), (58, 112, 134), (44, 82, 92)], [(255, 214, 150), (240, 150, 116), (190, 102, 112), (134, 70, 94), (92, 50, 72)], [(108, 146, 188), (50, 88, 138), (34, 64, 112), (22, 46, 86), (12, 30, 62)])
    def water(cx, cy, a, b, sd):
        hoek = np.arctan2((yy - cy) / b, ((xx - cx + 128) % W - 128) / a)
        g_ = 1 + .07 * np.sin(hoek * 3 + sd) + .05 * np.sin(hoek * 5 + sd * 2) + .03 * np.sin(hoek * 9 + sd); f = schijf((cx, cy, a, b)) / g_
        return f, f < 1
    zd = pl; alle = np.zeros((H, W), bool)
    for q in ((38, 75, 62, 18, 1.), (196, 105, 58, 12, 2.6)):
        f, m = water(*q); alle |= m
        s.img[(np.roll(m, 2, 0) | np.roll(m, 1, 1) & np.roll(m, 1, 0) | np.roll(m, -1, 1) & np.roll(m, 1, 0)) & ~m & (yy > q[1] - 4)] = zd
        d = np.zeros((H, W)); a_ = m.copy()
        for k in range(1, 30): a_ &= np.roll(m, k, 0); d += a_                          # diepte onder de achteroever
        n = wn(H, W, 5.12, 80)[(yy * 3) % H, xx]                                          # elke lijn een eigen verschuiving: rustige spiegeling
        kr = 7 + 6 * np.abs(np.sin(xx * np.pi / 21 + 1)) + 4 * (n - .5)
        s.img[m] = np.where(d < 2, wa + 4, np.where(d < 4 + (n > .5), wa + 3, np.where(d < kr + 2, wa + 2, wa + 1)))[m]
        s.img[m & (d > 15 + 5 * n)] = wa
    vrij = np.minimum(np.minimum(schijf(FOE, 4), np.roll(schijf(FOE, 4), 7, 0)), schijf(ME, 4)) > 1.02
    # kringen op het water, lopen langzaam uit
    ri = s.k([(196, 232, 232), (124, 190, 212), (106, 174, 204)], [(255, 220, 160), (240, 150, 116), (220, 130, 114)], [(150, 190, 220), (50, 88, 138), (42, 76, 126)]); s.kring(ri, 3, 18)
    for x, y, a in ((66, 76, 19), (22, 82, 14), (178, 107, 15)):
        q = np.hypot(((xx - x + 128) % W - 128) / a, (yy - y) / (a * .30)); k_ = (q < 1) & np.isin(s.img, (wa, wa + 1, wa + 2)) & alle; s.img[k_] = (ri + (np.floor(99 - q * a / 2.6) % 3).astype(int))[k_]
    # gras: pollen in rijen; een windvlaag loopt als een lichte baan over het veld
    gk = s.k([(255, 244, 170), (240, 208, 110), (206, 158, 72), (224, 184, 90)], [(255, 214, 130), (240, 156, 84), (184, 96, 62), (214, 126, 72)], [(140, 160, 150), (92, 114, 120), (54, 72, 92), (74, 94, 106)]); s.kring(gk, 4, 11)
    y = 56.
    while y < 112:
        st_ = 4 + (y - 50) * .07; hg = 1 + (y - 50) / 17
        for k in range(int(W / st_)):
            x = int(k * st_ + r.uniform(0, st_ * .8)); Y = int(y + r.uniform(-1.6, 1.6)); h_ = int(hg + r.uniform(0, 1.6)); f_ = int((900 - x - y * 1.6) / 21) % 4
            if r.random() < .10 or Y >= H: continue
            b0, b1, X0, X1 = max(0, Y - h_ - 1), min(H, Y + 2), max(0, x - 3), min(W, x + 4)
            if not vrij[b0:b1, X0:X1].all() or alle[b0:b1, X0:X1].any() or not np.isin(s.img[Y - 1:b1, X0:X1], (L, *range(gk, gk + 4))).all() or s.img[Y, x] != L: continue
            for d_, l_ in ((-2, h_ - 2), (-1, h_ - 1), (0, h_), (1, h_ - 2), (2, h_ - 1)):
                for q in range(max(0, l_) + 1): zet(s.img, x + d_ + (d_ > 0 and q > 1) - (d_ < 0 and q > 1), Y - q, gk + (f_ + (d_ > 0)) % 4 if q or h_ < 2 else pl + 2)
        y += 2.2 + (y - 50) * .06
    for p, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p, (pl, pl + 1, pl + 2, pl + 3), sd)
        rand = (f < 1) & (np.roll(f, -1, 0) >= 1) & (yy > p[1]) & (np.sin(xx * 1.9) + np.sin(xx * .7) > 0); s.img[np.roll(rand, 1, 0)] = pl + 1      # gras hangt over de rand
    # keien en struiken van de kaart
    for x, y, a, h_, sd in ((102, 92, 6, 6, 3), (111, 95, 4, 3, 5), (98, 55, 5, 4, 2)): kei(s.img, x, y, a, h_, ro, sd)
    for x, y, q in ((126, 95, 5), (109, 53, 4)):
        kroon(s.img, [(x - q * .7, y - q * .5, q * .8), (x + q * .7, y - q * .5, q * .8), (x, y - q * .9, q * .9)], bo, 4, 90 + x, .3, 1.02)
    # de grote boom rechts
    for Y in range(18, 56):
        c_ = 233 + 1.5 * np.sin(Y / 9); w_ = 3.2 + max(0, Y - 49) ** 1.5 * .28 + max(0, 26 - Y) * .15
        for X in range(int(c_ - w_), int(c_ + w_) + 1): u = (X - c_) / w_; s.img[Y, X % W] = ho + (0 if u < -.35 else 1 if u < .35 else 2)
    c = [(233 + np.cos(a) * 15 + r.uniform(-2, 2), 13 + np.sin(a) * 9 + r.uniform(-2, 2), r.uniform(6, 9)) for a in np.linspace(0, 6.3, 15)] + [(233, 14, 13), (226, 8, 8), (240, 10, 7), (231, 18, 7)]
    kroon(s.img, sorted(c, key=lambda q: q[1] - q[2] * .3), bo, 4, 7, .6, 1.02)
    # riet met lisdodden
    def riet(cx, voet_, br, hg, n, sd):
        r_ = np.random.default_rng(sd)
        for k in range(n):
            x = cx + (k / (n - 1) * 2 - 1) * br + r_.uniform(-1, 1); h_ = hg * r_.uniform(.55, 1) * (1 - .3 * abs(k / (n - 1) * 2 - 1)); bg = (x - cx) / br * hg * .16 + r_.uniform(-2, 2); y_ = voet_ + int(r_.integers(0, 3))
            for q in range(int(h_)):
                u = q / h_; X = x + bg * u * u; zet(s.img, X, y_ - q, bo + (0 if k % 3 == 0 else 1 if k % 3 == 1 else 2))
                if u < .55 and k % 2 == 0: zet(s.img, X + 1, y_ - q, bo + 2)
            if k % 3 == 1:
                for q in range(5 if hg > 24 else 4):
                    for X in (0, 1): zet(s.img, x + bg + X, y_ - h_ + q, ho + (1 if X == 0 else 2))
                zet(s.img, x + bg, y_ - h_ - 1, bo)
    riet(6, 93, 13, 40, 19, 3); riet(91, 80, 8, 25, 13, 4); riet(228, 111, 10, 34, 15, 5); riet(48, 62, 5, 11, 8, 8)
    # vuurvliegjes in het donker onder de bomen: overdag onzichtbaar
    vl = flits(s, [((36, 70, 58), (255, 214, 120), (232, 255, 140)), ((36, 70, 58), (186, 110, 60), (120, 160, 100)), ((36, 70, 58), s.kleur[bo + 3][1], s.kleur[bo + 3][2]), ((36, 70, 58), s.kleur[bo + 3][1], s.kleur[bo + 3][2]),
                   ((36, 70, 58), s.kleur[bo + 3][1], s.kleur[bo + 3][2]), ((36, 70, 58), (186, 110, 60), (120, 160, 100))], 18)
    for k in range(160):
        x, y = int(r.integers(2, 252)), int(r.integers(8, 40))
        if (s.img[y, x - 1:x + 2] == bo + 3).all() and not (s.img[max(0, y - 5):y + 6, max(0, x - 7):x + 8] == vl).any(): s.img[y, x] = vl
    s.paletten = [[*range(bo, bo + 4), *range(ve, ve + 3), *range(ro, ro + 4), pl, pl + 1, vl], [*range(wa, wa + 5), *range(ri, ri + 3), bo, bo + 1, bo + 2, ro + 2, ro + 3, pl],
                  [*range(gk, gk + 4), *range(pl, pl + 4), ro, ro + 1, ro + 2, bo, bo + 1, bo + 2], [*range(pl, pl + 4), *range(wa, wa + 5), *range(gk, gk + 4), bo + 1]]
    s.deeltjes = (5, 2, 2, 8, [(255, 246, 190), (255, 220, 140), (226, 255, 130)])
    if versie_ > 1:                                     # gras: bijna stil, standen vlak bij elkaar; 's nachts blijven alleen de vuurvliegjes
        rustig(s, {gk: 40, ri: 30, vl: 40})
        s.kleur[gk:gk + 4] = [((255, 240, 162), (255, 200, 118), (124, 144, 138)), ((250, 230, 146), (250, 186, 106), (112, 132, 130)), ((244, 220, 132), (244, 172, 96), (100, 120, 122)), ((250, 230, 146), (250, 186, 106), (112, 132, 130))]
    s.banden = [(0, 0, 0)]
    return s


# ================================================================ 4. Waterval: een halve kring van vallen in twee trappen
def schuimrand(s, voet):
    """kolkend schuim aan de voet van de vallen: onregelmatige pluimen waarvan de ringen naar buiten lopen, met slierten over het water. Geeft de kleurkring"""
    sk = s.k([(255, 255, 255), (238, 250, 253), (176, 224, 240), (222, 244, 250)], [(255, 244, 218), (255, 228, 198), (232, 168, 162), (250, 208, 182)], [(210, 230, 255), (176, 206, 244), (92, 138, 202), (146, 182, 230)]); s.kring(sk, 4, 10)
    r = np.random.default_rng(21); G = np.interp(np.arange(W), [0, 60, 96, 126, 156, 230, 244, 255], [10, 6.5, 5, 9, 4.6, 4.4, 7, 10]); pl = []; x = 0.
    while x < W - 2:
        g_ = G[int(x)]; q = g_ * r.uniform(.45, 1.2); pl.append((x, voet[int(x)] - q * .35 + r.uniform(-.25, .25) * g_, q * (1.35 if g_ > 5 else 2.1), q)); x += g_ * r.uniform(.45, 1.25)
    pl += [(117, 42, 9, 8), (127, 45, 10, 6), (108, 47, 8, 5), (138, 47, 9, 5), (15, 81, 11, 6.5)]
    n = (wn(H, W, 5.12, 23) - .5) * .7 + (wn(H, W, 2.56, 24) - .5) * .24
    for i, (a, b, rx, ry) in enumerate(sorted(pl, key=lambda q: q[1] + q[3] * .3)):
        dx = (xx - a + 128) % W - 128; e = np.hypot(dx / rx, (yy - b) / ry) + n; m = (e < 1) & ((yy >= 40) | (xx < 128))
        s.img[m] = (sk + (400 - np.floor(np.hypot(dx / rx + .25, (yy - b) / ry + .35) * 2.1 + n * 2.6 + i * 1.7)).astype(int) % 4)[m]
    af = yy - voet[None]; sl = wn(H * 2, W, 5.12, 25)[(yy * .7).astype(int), (xx + af * .5).astype(int) % W] * .7 + wn(H, W, 10.67, 26) * .3; g_ = G[None] * 2.4                   # slierten die voor de pluimen uitlopen
    m = heel((af >= 0) & (af < g_) & (sl > .33 + .36 * af / g_) & (s.img == L), 14); gat = (af >= 0) & (s.img == L) & ~m; m |= gat & ~heel(gat, 12); s.img[m] = (sk + (400 - np.floor(np.sqrt(np.maximum(af, 0) + 1) * 2.4 + n * 2)).astype(int) % 4)[m]
    return sk


def waterval(versie_=1):
    s = Scene('waterval'); r = np.random.default_rng(9)
    s.schaduw = [(60, 128, 110), (120, 76, 92), (22, 48, 90)]
    s.helling = [(0, (96, 186, 240), (142, 80, 150), (10, 18, 58)), (14, (214, 242, 246), (255, 196, 150), (54, 84, 146)), (47, (196, 240, 244), (255, 206, 166), (64, 100, 160)),
                 (48, (150, 232, 232), (248, 176, 156), (62, 124, 172)), (72, (74, 206, 214), (206, 120, 146), (34, 88, 146)), (111, (26, 146, 178), (120, 66, 120), (14, 44, 100))]
    av, na = ((.95, .66, .64), (14, 2, 14)), ((.30, .40, .58), (2, 8, 30))
    s.img[:] = L
    gr = kls(s, [(164, 222, 92), (84, 176, 84), (34, 118, 88), (18, 76, 78)], av, na)
    ro = kls(s, [(216, 148, 118), (158, 96, 90), (106, 62, 76), (50, 42, 62)], av, na)
    val = s.k([(255, 255, 255), (222, 246, 252), (174, 226, 244), (112, 194, 228)], [(255, 246, 220), (255, 216, 180), (238, 168, 156), (196, 122, 146)], [(214, 236, 255), (156, 196, 240), (98, 144, 210), (56, 96, 170)])
    s.kring(val, 4, 6)
    vat = s.k([(228, 248, 250), (194, 234, 244), (156, 214, 234)], [(255, 220, 186), (248, 190, 166), (224, 156, 156)], [(140, 180, 230), (102, 144, 208), (72, 112, 182)])
    s.kring(vat, 3, 8)
    mi = s.k([(255, 255, 255), (222, 246, 250), (172, 226, 238)], [(255, 240, 214), (252, 206, 178), (226, 156, 158)], [(188, 216, 250), (128, 168, 222), (80, 120, 186)])
    top = lus([(0, -9), (30, -4), (60, 3), (90, 10), (110, 13), (160, 14), (200, 11), (230, 2), (246, -6)])
    voet = lus([(0, 84), (18, 80), (40, 70), (66, 59), (92, 53), (112, 50), (232, 50), (244, 60), (250, 76)])
    m2 = lus([(0, 37), (26, 35), (52, 27), (92, 24), (104, 30), (150, 30), (166, 27), (200, 28), (224, 25), (240, 28)])
    # rotswand eerst, het water valt erover
    m = (yy >= top[None]) & (yy < voet[None] + 2); t = rots(m, 15, 11, 1.5, 4, 3, .7); s.img[m] = (ro + t)[m]; rand = m & (yy >= voet[None] - 2)
    breed = np.interp(np.arange(W), [0, 60, 120, 225, 255], [3.6, 2.4, 1.5, 1.8, 3.6]); sid = np.cumsum(1 / breed).astype(int); st = r.random(400); fijn = r.random(256)
    def gordijn(x0, x1, boven, onder_, c, n, snel):
        rf = wn(H, W, 9.1, 60 + x0 % 50); ruw = wn(H, W, 3.2, 62)[5]
        for x in range(x0, x1):
            X = x % W; a, b = boven[X] + 1.6 * ruw[X], onder_[X]; ry = min(x - x0, x1 - 1 - x)
            for y in range(max(0, int(a + max(0, 3 - ry) * .8)), int(b) + 1):
                if ry < .5 + 3 * rf[y, 7 if ry == x - x0 else 99]: continue
                s.img[y, X] = c + int(400 - np.sqrt(max(0, y - a) + 2) * snel + st[sid[X]] * n * 2 + fijn[X] * .7) % n
    for a, b in ((-20, 33), (45, 87), (164, 221)): gordijn(a, b, top, m2, vat, 3, 1.05)
    gordijn(100, 150, top, voet, val, 4, 1.05)                                          # de keel in het midden: een enkele, ononderbroken val
    for a, b in ((-24, 24), (28, 38), (43, 72), (76, 90), (160, 186), (190, 226)): gordijn(a, b, m2, voet, val, 4, 1.05)
    rs = (s.img >= ro) & (s.img < ro + 4); los = rs & ~heel(rs & (yy < voet[None] - 2), 40); s.img[los] = np.where(yy < top[None] + 3, L, np.where(yy < m2[None] + 6, val, L))[los]
    # bemoste richels tussen de twee trappen
    for x, a, h_ in ((26, 5, 4), (74, 5, 3), (188, 5, 3), (40, 4, 3), (92, 4, 3), (155, 7, 3), (228, 6, 4)):
        for X in range(x - a, x + a + 1):
            u = (X - x) / a; Y = m2[X % W]; b_ = int(h_ * (1 - u * u) ** .5 + 1.4 * np.sin(X * 1.3) * (1 - abs(u))); o_ = int(2 + 2.5 * (X * 7 % 5) / 5 * (1 - u * u))
            for q in range(-b_, o_): zet(s.img, X, Y + q, gr + (0 if q == -b_ else 1 if q < 0 else 2))
    # oerwoud op de rand, tussen de vallen
    for x, q in ((39, 7), (92, 6), (157, 7), (227, 7)):
        y = top[x] + 1; kroon(s.img, [(x - q * .8, y, q * .8), (x + q * .8, y + 1, q * .8), (x, y - q * .5, q), (x - q * .3, y + 2, q * .7)], gr, 4, x, .5, .95)
    # nevel aan de voet: bollen, groot vooraan en in de keel
    bol = []
    x = 0.
    while x < W - 2:
        g_ = np.interp(x, [0, 60, 96, 126, 156, 230, 244, 255], [9, 5.5, 4, 7, 4, 3.6, 6, 9]); bol.append((x, voet[int(x)] - g_ * .3 + r.uniform(-1, 1) * g_ * .3, g_ * r.uniform(.75, 1.05))); x += g_ * r.uniform(.7, 1.05)
    bol += [(109, 47, 5), (117, 43, 6), (125, 40, 7), (134, 42, 6.5), (142, 46, 5)]
    bol.sort(key=lambda q: q[1] + q[2] * .3)
    if versie_ < 2: nev = cumulus(s, mi, bol, 111)
    else: sk = schuimrand(s, voet)
    # bekken: kringen die van de voet weglopen, en schuimvlokken
    be = s.k([(196, 246, 242), (112, 222, 226), (84, 206, 216)], [(255, 214, 186), (232, 148, 150), (214, 130, 148)], [(150, 200, 236), (56, 116, 172), (44, 100, 160)]); s.kring(be, 3, 13)
    af = np.maximum(yy - voet[None], 0); n = wn(H * 3, W, 25.6, 33)[(yy * 2.6).astype(int), xx] - .5; n2 = wn(H * 3, W, 12.8, 34)[(yy * 3) % 330, xx]
    q = np.sqrt(af + 1) * 1.9 + n * .9; lijn = (q % 1 < np.interp(yy, [50, 80, 111], [.5, .4, .28])) & (n2 > .36 + af * .004) & (yy > voet[None]) & (s.img == L)
    lijn = heel(lijn, 5); s.img[lijn] = (be + (400 - np.floor(q)).astype(int) % 3)[lijn]
    zonder = None
    # regenboog
    rg = s.k([(250, 142, 138), (255, 214, 120), (150, 224, 140), (150, 170, 240)], [(255, 120, 110), (255, 220, 130), (206, 214, 130), (190, 140, 210)], [(150, 150, 214), (176, 190, 224), (120, 190, 206), (100, 126, 214)])
    a_ = np.hypot(xx - 104, yy - 82); k_ = np.floor((62 - a_) / 1.5).astype(int); m = (k_ >= 0) & (k_ < 4) & (yy < 76) & ((xx < 104) | (yy < 47))
    if versie_ > 1:                                     # zachter, en de uiteinden lossen op in de nevel; 's nachts is er geen regenboog
        s.kleur[rg:rg + 4] = [((255, 198, 196), (255, 188, 160), (0, 0, 0)), ((255, 234, 190), (255, 230, 180), (0, 0, 0)), ((206, 242, 214), (250, 226, 190), (0, 0, 0)), ((190, 212, 250), (232, 186, 204), (0, 0, 0))]
        eind = np.where(xx < 104, 47 - yy, 39 - yy) - np.array([5, 2, 0, 3, 0])[np.clip(k_, 0, 4)]; m &= (eind > 9) | (eind > 0) & ((yy + k_ * 2) % 5 < 3); zonder = s.img.copy()   # de vier banen houden om de beurt op
    s.img[m] = (rg + k_)[m]
    sc_ = lambda f, a, b: (f < a) & (f >= b)
    def eilanden():
        for p, sd in ((FOE, 9), (ME, 12)):
            hoek = np.arctan2((yy - p[1] - 4) / p[3], ((xx - p[0] + 128) % W - 128) / p[2]); f2 = schijf((p[0], p[1] + 4, p[2] + 8, p[3] + 6)) - .02 * np.sin(hoek * 11 + sd) - .02 * np.sin(hoek * 19)
            if versie_ < 2: s.img[(f2 < 1) & (yy > 50)] = mi + 1; s.img[sc_(f2, 1, .97) & (yy > 50)] = mi
            else: m = (f2 < 1.03) & (yy > 50); s.img[m] = (sk + (400 - np.floor(f2 * 26 + 1.2 * np.sin(hoek * 13 + sd))).astype(int) % 4)[m]
            f = platform(s, p, (gr, gr + 1, ro + 1, ro + 3), sd)
            rand = (f < 1) & (np.roll(f, -1, 0) >= 1) & (yy > p[1]) & (np.sin(xx * 1.9) + np.sin(xx * .7) > 0); s.img[np.roll(rand, 1, 0)] = gr + 1
        s.img[s.img == gr + 3] = ro + 3
    eilanden(); rs = range(ro, ro + 4)
    if zonder is not None: s.img, zonder = zonder, s.img; eilanden(); s.anders = {2: s.img}; s.img = zonder
    s.paletten = [[gr, gr + 1, gr + 2, *rs, *range(vat, vat + 3), *range(val, val + 4)], [*range(rg, rg + 4), *range(val, val + 4), *range(vat, vat + 3), mi, ro + 1, ro + 2],
                  [*range(mi, mi + 3), *range(val, val + 4), *rs, *range(be, be + 3)], [*range(rg, rg + 4), *range(mi, mi + 3), *range(be, be + 3), gr, gr + 1, ro + 1, ro + 3]]
    s.banden = [(0, 0, 0)]
    s.deeltjes = (3, -7, 2, 12, [(255, 255, 255), (255, 232, 200), (190, 220, 255)])
    if versie_ > 1:
        rustig(s, {val: 9, vat: 11, be: 18}); s.deeltjes = (3, -5, 2, 4, [(255, 255, 255), (255, 232, 200), (190, 220, 255)])
        s.paletten = [[1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], [3, 5, 6, 9, 10, 11, 12, 13, 14, 15, 26, 27, 28, 29], [5, 6, 7, 8, 9, 10, 11, 12, 19, 20, 21, 22, 27, 29], [1, 2, 5, 6, 7, 8, 19, 20, 21, 22, 23, 24, 25, 26]]   # gezocht: minste vervangen pixels
    return s


SCENES = [strandroute, vrij(strandroute), versie(strandroute, 3, True), zeeroute, vrij(zeeroute), versie(zeeroute, 3, True), meerroute, versie(meerroute, 2), waterval, versie(waterval, 2)]
