"""Ronde 6, reeks 2, groep grot: Cueva Club (discogrot), Mirror Cave (ijsgrot), Geyser Grotto (lagunegrot) en The Stargazer (kratergrot).
Onder de grond is er geen dag en nacht: elke kleur is in alle drie de standen gelijk. Vormen zijn gezet: hoekige stenen met een lichte
bovenrand en een donkere voeg, zoals op onze kaarten. Gebruik: python3 bouw.py grot [scene]"""
import numpy as np
from gevechtsachtergronden import Scene, platform, schijf, heel, wn, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, omtrek, top, rand, lijf, WEG


# ================================================================ gereedschap
def start(naam, helling, schaduw):
    s = Scene(naam); s.zacht = True; s.schaduw = [schaduw] * 3; s.helling = [(y, c, c, c) for y, c in helling]; s.img[:] = L
    s.deeltjes = WEG; s.banden = [(0, 0, 0)]
    return s, lambda *c: s.k(list(c), list(c), list(c))


def cellen(u, v, bu, bv, seed, omloop=None, wild=.36):
    """hoekige stenen: nummer van de steen, plek binnen de steen (-1 .. 1) en een vaste gooi per steen. omloop = breedte waarna u rondloopt"""
    r = np.random.default_rng(seed); nu = max(1, int(round((omloop or 9999) / bu))); iu, iv = np.floor(u / bu).astype(int), np.floor(v / bv).astype(int)
    J = r.uniform(-wild, wild, (97, 211, 2)); G = r.random((97, 211))
    best = np.full(u.shape, 9e9); idn = np.zeros(u.shape, int); a_, b_, g_ = (np.zeros(u.shape) for _ in range(3))
    for a in (-2, -1, 0, 1, 2):
        for b in (-1, 0, 1):
            cu, cv = iu + a, iv + b; ku = cu % nu if omloop else cu; j = J[cv % 97, ku % 211]
            du, dv = u / bu - (cu + .5 + j[..., 0] + (cv % 2) * .5), v / bv - (cv + .5 + j[..., 1]); d = du * du + dv * dv; m = d < best
            best = np.where(m, d, best); idn = np.where(m, ku * 131 + cv, idn); a_ = np.where(m, du, a_); b_ = np.where(m, dv, b_); g_ = np.where(m, G[cv % 97, ku % 211], g_)
    return idn, a_, b_, g_


def voeg(idn, m):
    """voeg van een pixel tussen de stenen, binnen masker m"""
    q = np.zeros((H, W), bool); q[:-1] |= idn[:-1] != idn[1:]; q |= (idn != np.roll(idn, -1, 1)) & ~np.roll(q, 1, 1); return q & m


def facet(m, naad, a, b, g, tonen=3):
    """toon per pixel: 0 = lichte bovenrand, 1 = vlak, 2 = schuine kant rechtsonder; hele steen soms een tint donkerder"""
    li = -a * .62 - b * .95 + (g - .5) * .5
    t = np.where((li < -.42) & (g < .7), 2, 1)
    kop = m & ~naad & (np.roll(naad, 1, 0) | np.roll(naad, 1, 1) & (b < .1)) & (li > .02); t = np.where(kop, 0, t)
    return np.clip(t, 0, tonen - 1)


def ovaal(x, y, a, b): return (dx_(x) / a) ** 2 + ((yy - y) / b) ** 2


def pegel(s, x, y0, l_, br, c, tinten=3, uitloop=3.):
    """hangende pegel of druipsteen: brede aanzet, scherpe punt, licht links, donker rechts"""
    y0, l_ = int(round(y0)), int(round(l_)); m = np.zeros((H, W), bool)
    for y in range(max(y0, 0), min(y0 + l_, H)):
        t = (y - y0) / l_; w = br * (1 - t) ** .85 + uitloop * np.exp(-t * 7) + .35 * np.sin(y * 1.1 + x) * (1 - t); cx = x + .8 * np.sin(t * 2.6 + x)
        for q in range(int(np.round(cx - w)), int(np.round(cx + w)) + 1):
            u = (q - cx) / (w + .5); s.img[y, q % W] = c + (0 if u < -.30 else 1 if u < .34 or tinten < 3 else 2); m[y, q % W] = True
    return m


def druipsteen(s, x, voet, delen, c, contour, seed=0):
    """staande druipsteen uit gestapelde ronde knobbels; c = licht, donker; delen = (dx, hoogte, breedte onderaan)"""
    for dx, h, b in delen:
        n = max(3, int(h / 3.2)); m = np.zeros((H, W), bool); t = np.ones((H, W), int); uit = m.copy()
        for i in range(n):
            f = i / (n - 1); w = b * (1 - f * .78); y = voet - f * (h - b * .3) - 1; hh = max(2.2, h / n * .95); cx = x + dx + .7 * np.sin(i * 2.1 + seed)
            q = ovaal(cx, y - hh * .3, w, hh) < 1; li = -dx_(cx) / w * .8 - (yy - y + hh * .3) / hh * .55
            t[q] = np.where(li > .05, 0, 1)[q]; m |= q
        m &= yy <= voet; gr = (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m & (yy <= voet + 1)
        s.img[gr] = contour; s.img[m] = (c + t)[m]


# ================================================================ 1. Cueva Club
def discogrot():
    s, K = start('discogrot', [(0, (24, 14, 46)), (16, (44, 28, 80)), (47, (56, 46, 108)), (48, (54, 46, 108)), (60, (70, 62, 132)), (84, (76, 68, 142)), (111, (66, 56, 126))], (44, 36, 92))
    st = K((146, 132, 200), (104, 92, 164), (72, 60, 126), (28, 18, 56)); ct = st + 3                               # grotsteen: rand, vlak, zij, contour
    t2 = lambda a, b: K(a, b)
    gn, te, bl, pa = t2((104, 214, 122), (52, 140, 90)), t2((94, 214, 206), (44, 132, 150)), t2((110, 128, 240), (64, 70, 182)), t2((184, 120, 236), (118, 62, 178))
    ma, ro, ge = t2((238, 112, 220), (164, 50, 156)), t2((250, 124, 112), (176, 56, 86)), t2((240, 218, 112), (172, 142, 66))
    dk, dw = K((40, 40, 104)), K((84, 26, 78))
    la = K((255, 244, 176), (236, 150, 190)); s.kring(la, 2, 30)
    # achterwand: staande, gekleurde stenen
    boven = np.round(top([(0, 6), (20, 13), (44, 9), (72, 6), (100, 4), (128, 3), (158, 5), (186, 8), (214, 12), (238, 9)])); voet = np.round(top([(0, 60), (18, 57), (40, 53), (70, 51), (104, 50), (128, 50), (160, 50), (200, 51), (226, 54), (242, 58)]))
    m = (yy >= boven) & (yy < voet)
    idn, a, b, g = cellen(xx + 1.5 * np.sin(yy / 5.), yy + 57., 256 / 26, 17., 9, 256, .42)
    n = voeg(idn, m); t = facet(m, n, a, b, g)
    cx = (xx + 1.5 * np.sin(yy / 5.) - a * 256 / 26) % W                                                                                     # kleur hoort bij de steen, niet bij de pixel
    hue = np.array([gn, gn, te, te, bl, bl, pa, pa, ma, ma, ro, ro, ge, ge, ge]); i = np.clip((cx / W * 14 + (g - .5) * 1.9), 0, 14).astype(int); k_ = hue[i]
    k_ = np.where((xx >= 160) & (cx < 60), ge, np.where((xx < 60) & (cx > 200), gn, k_))
    bij = (idn[..., None] == np.unique(idn[:, 112:152])).any(-1); k_ = np.where(bij & ~np.isin(k_, (gn, ge)), pa, k_)      # rond de discobol alleen paars
    k_ = np.where((xx < 112) & np.isin(k_, (ma, ro)), bl, np.where((xx >= 152) & np.isin(k_, (bl, te)), ma, k_)); k_ = np.where((xx >= 112) & (xx < 152), pa, k_)
    dn = np.where(xx < 152, dk, dw)
    s.img[m] = np.where(t == 2, dn, np.where((t == 0) & (k_ == pa) & (xx < 112), bl, np.where((t == 0) & (k_ == pa) & (xx >= 152), ma, k_ + t)))[m]; s.img[n] = ct
    # plafond met druipstenen, een lichte rand langs de rots
    s.img[(yy >= boven - 2) & (yy < boven)] = st + 2; s.img[yy == boven] = ct
    peg = np.zeros((H, W), bool)
    for x, l_, br in ((22, 19, 3.2), (31, 9, 1.8), (51, 13, 2.4), (59, 8, 1.4), (79, 20, 3.2), (87, 10, 1.8), (101, 8, 1.6), (153, 10, 1.8), (161, 20, 3), (170, 9, 1.6), (188, 14, 2.6), (206, 9, 1.6), (217, 22, 3.4), (227, 12, 2.2), (247, 18, 3.4)):
        peg |= pegel(s, x, boven[x] - 2, l_, br, st)
    om = (np.roll(peg, 1, 1) | np.roll(peg, -1, 1) | np.roll(peg, 1, 0) | np.roll(peg, 2, 1)) & ~peg & (yy > boven); s.img[om] = ct
    # slinger met lampjes
    for x0, x1, y0, y1, d in ((14, 51, 27, 23, 6), (51, 78, 23, 21, 5), (78, 114, 21, 18, 6), (151, 172, 20, 21, 5), (172, 206, 21, 23, 7), (206, 246, 23, 27, 7)):
        X = np.arange(x0, x1 + 1); f = (X - x0) / (x1 - x0); Y = np.round(y0 + (y1 - y0) * f + d * 4 * f * (1 - f)).astype(int); s.img[Y, X] = ct
        for q in range(4, x1 - x0 - 1, 6):
            x, y = X[q], Y[q] + 1; s.img[y:y + 3, x - 1:x + 3] = ct; s.img[y:y + 2, x:x + 2] = la + (q // 6) % 2
    # vloer: schaduw onder de wand, putjes
    sch = (yy >= voet) & (yy < voet + 2); s.img[sch] = st + 2
    # dansvloer in perspectief
    vl = K((255, 122, 130), (198, 76, 196), (98, 66, 186), (84, 192, 118)); hl = K((255, 194, 190), (238, 150, 240), (150, 124, 232), (170, 238, 164)); s.kring(vl, 4, 32); s.kring(hl, 4, 32)
    bm = K((150, 60, 170), (206, 84, 200))
    rnd = omtrek([(41, 80), (46, 70), (60, 65), (76, 60), (100, 61), (120, 58), (160, 57), (240, 60), (252, 72), (250, 88), (236, 98), (210, 104), (170, 107), (134, 104), (112, 98), (84, 96), (62, 96), (47, 90)], 7, 1.0)
    rnd &= (np.roll(rnd, 1, 1) & np.roll(rnd, -1, 1)) | (np.roll(rnd, 1, 0) & np.roll(rnd, -1, 0))
    rnd &= np.roll(rnd, 1, 1) | np.roll(rnd, -1, 1); rnd &= ~(rnd & ~np.roll(rnd, -1, 0) & ~(np.roll(rnd, 1, 1) & np.roll(rnd, 2, 1)) & ~(np.roll(rnd, -1, 1) & np.roll(rnd, -2, 1)))
    om = np.roll(rnd, -1, 0) | np.roll(rnd, 1, 1) | np.roll(rnd, -1, 1) | np.roll(rnd, 1, 0) | np.roll(rnd, 2, 1) | np.roll(rnd, -2, 1); om = om & ~heel(np.zeros_like(om), 1); s.img[(np.roll(om, 1, 0) | om) & ~rnd] = st; s.img[om & ~rnd] = st + 1
    dp = np.maximum(yy - 4., 8); z = 1000. / dp; X = (xx - 122) / dp * 5.2 + 40; rij, kol = np.floor(z * .60).astype(int), np.floor(X).astype(int)
    nd = (rij != np.roll(rij, 1, 0)) | (kol != np.roll(kol, 1, 1)); fx = X - kol
    aan = (rij + kol) % 2 == 0; fase = (rij * 3 + kol * 5) // 2 % 4
    fl = np.where(aan, vl + fase, st + 2); gl = np.roll(nd & (rij != np.roll(rij, 1, 0)), 1, 0) & (fx > .2) & (fx < .7); fl = np.where(gl & aan, hl + fase, np.where(gl, st + 1, fl))
    s.img[rnd] = np.where(nd, ct, fl)[rnd]; s.img[rnd & ~np.roll(rnd, 1, 0)] = s.img[rnd & ~np.roll(rnd, 2, 0) & (fl != 0) & ~nd & (yy < 70)] = ct; s.img[rnd & (~np.roll(rnd, 1, 1) | ~np.roll(rnd, -1, 1) | ~np.roll(rnd, -1, 0))] = ct
    # lichtvlekjes: bogen om de discobol heen
    BX, BY, R = 133, 25, 17
    def vlek(x, y, j, w):                                                  # lichtvlek op de vloer, plat ovaal met een heldere kern
        q = np.zeros((H, W), bool); q[y, x - w:x + w + 1] = True; q[y - 1, x - w + 2:x + w - 1] = True
        if y < 111: q[y + 1, x - w + 2:x + w - 1] = True
        s.img[q] = vl + j % 4; s.img[y, x - w + 2:x + w - 1] = hl + j % 4
    for j, (x, y) in enumerate([(8, 66), (54, 57), (72, 56), (24, 95), (6, 98), (249, 92), (142, 109), (190, 110), (168, 109), (212, 109), (246, 104)]): vlek(x, y, (0, 2, 3, 2, 0, 1, 2, 3, 0, 2, 1)[j], 3 if y < 60 else 4)
    # schijnwerper met lichtbundel op de vloer
    # stenen en druipstenen
    def bol_(x, y, w, h):                                                 # ronde grotsteen, zoals op de kaart
        q = (ovaal(x, y - h * .42, w, h * .62) < 1) & (yy <= y); li = -dx_(x) / w * .7 - (yy - y + h * .45) / h * 1.1
        s.img[(ovaal(x + w * .5, y, w * 1.25, 1.7) < 1) & (s.img == L)] = st + 2; s.img[q] = np.where(li > .42, st, np.where(li > -.2, st + 1, st + 2))[q]; s.img[q & rand(q) & (li < .3)] = ct
    druipsteen(s, 25, 64, [(-4, 9, 3.2), (6, 7, 2.8), (1, 17, 4)], bl, ct, 1); bol_(38, 61, 5, 6)
    druipsteen(s, 92, 57, [(4, 6, 2.6), (0, 11, 3.2)], te, ct, 2); bol_(236, 109, 8, 8); bol_(226, 111, 5, 5)
    # schijnwerper op een driepoot; de bundel ligt over de vloer tot aan de dansvloer
    bu = vlak([(15, 77), (60, 60), (44, 98)]) & (s.img == L); s.img[bu] = bm; s.img[vlak([(15, 77), (56, 68), (46, 88)]) & bu] = bm + 1
    for a, b_ in ((-4, 88), (0, 89), (4, 88)): s.img[lijn([(10, 79), (10 + a, b_)])] = ct
    kop = vlak([(6, 74), (13, 72), (16, 79), (9, 82)]); s.img[(np.roll(kop, 1, 0) | np.roll(kop, -1, 0) | np.roll(kop, 1, 1) | np.roll(kop, -1, 1))] = ct; s.img[kop] = st + 1; s.img[kop & (yy + xx * .3 < 78.5)] = st; s.img[lijn([(15, 74), (17, 80)])] = bm + 1
    # discobol
    d = np.hypot(dx_(BX), yy - BY); bol = d < R
    db = K((255, 255, 255), (120, 232, 240), (112, 226, 134), (250, 236, 132), (240, 134, 230)); s.kring(db, 5, 16)
    lat = np.arcsin(np.clip((yy - BY + .5) / R, -1, 1)); lon = np.arcsin(np.clip(dx_(BX - .5) / np.maximum(R * np.cos(lat), .5), -1, 1))
    ri, ko = np.floor(lat / np.pi * 7.4 + 3.5).astype(int), np.floor(lon / np.pi * 9 + 4.5 + .0).astype(int)
    nb = (ri != np.roll(ri, 1, 0)) | (ko != np.roll(ko, 1, 1)); li = -.6 * dx_(BX) / R - .7 * (yy - BY) / R
    gooi = np.random.default_rng(8).random((12, 12))[np.clip(ri, 0, 11), np.clip(ko, 0, 11)]
    vast = np.where(gooi < .5, st, pa); vk = np.where((gooi > .30) & (li > -.38), db + (ko * 2 + ri * 3) % 5, np.where((li < -.58) | (d > R * .80) & (li < -.35), dk, np.where(li < -.2, pa + 1, vast)))
    s.img[(d < R + 1.2)] = ct; s.img[bol] = np.where(nb & (np.abs(yy - BY + .5) < R * .86) & ~((li < -.40) & (d > R * .80)), np.where(li > .1, st + 1, st + 2), vk)[bol]
    s.img[0:BY - R - 1, BX - 1:BX + 2] = ct; s.img[0:BY - R - 1:2, BX] = st; s.img[BY - R - 3:BY - R, BX - 3:BX + 4] = ct; s.img[BY - R - 2, BX - 2:BX + 3] = st + 1
    A = [*range(gn, gn + 6), pa + 1, dk, ct, la, la + 1, st, st + 1, st + 2]; B = [*range(ma, ma + 6), pa + 1, dw, ct, la, la + 1, st, st + 1, st + 2]
    s.paletten = [A, B, [*range(db, db + 5), pa, pa + 1, dk, ct, la, la + 1, st, st + 1, st + 2], [*range(vl, vl + 8), bm, bm + 1, ct, st, st + 1, st + 2]]
    for p_, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p_, (st, st + 1, st + 2, ct), sd)
        for a, b_, j in ((-.62, -.30, 0), (-.40, .52, 1), (.05, .72, 2), (.50, .42, 3), (.70, -.12, 0), (.28, -.66, 1), (-.22, -.62, 3)):
            x, y = p_[0] + a * p_[2], p_[1] + b_ * p_[3]
            if y < 110: vlek(int(x), int(y), j, 3 if p_ is FOE else 4)
    r = np.random.default_rng(6)                                          # putjes in de vloer, twee pixels met een lichtje
    for _ in range(150):
        x, y = int(r.integers(1, 251)), int(r.integers(54, 111)); op = s.img[y, x]
        if op in (L, st + 1) and (s.img[y - 1:y + 2, x - 1:x + 5] == op).all(): s.img[y, x:x + 3] = st + 2 if op != L else st + 2
    for y in range(48, 72, 8):                                             # waar een gekleurde steen in een tegel met de dansvloer komt: geen los lichtje
        for x in range(0, W, 8):
            q = s.img[y:y + 8, x:x + 8]
            if ((q >= gn) & (q < dk)).any(): q[(q >= vl) & (q < bm)] = st + 2; q[(q >= bm) & (q < bm + 2)] = L
    return s


# ================================================================ 2. Mirror Cave
def ijsgrot():
    s, K = start('ijsgrot', [(0, (18, 30, 88)), (12, (36, 80, 160)), (28, (92, 168, 226)), (46, (214, 246, 255)), (51, (216, 247, 255)), (70, (164, 222, 246)), (92, (104, 178, 228)), (111, (74, 142, 208))], (120, 160, 206))
    ij = K((252, 255, 255), (208, 241, 253), (150, 212, 246), (100, 166, 227), (64, 114, 192), (38, 66, 142), (22, 32, 90)); W0, W1, W2, W3, W4, W5, CT = range(ij, ij + 7)
    q_ = K((130, 186, 231), (84, 142, 206), (50, 94, 168)); SP = [W2, q_, W3, q_ + 1, W4, q_ + 2]; fr = K((186, 230, 250), (150, 212, 246))      # SP = tinten van het spiegelbeeld
    sn = K((232, 241, 250), (200, 217, 240), (158, 184, 224)); S0, S1, S2 = range(sn, sn + 3)
    PX, PV = 112, 51
    # verre zaal achter de poort: bleke zuilen en pegels
    ds = np.clip(PV - yy, 0, 99); heuvel = PV - np.interp(np.arange(W), [70, 82, 92, 100, 108, 118, 126, 136, 146, 154], [13, 11, 6, 3, 1, 2, 5, 7, 12, 14])
    heuvel += 1.2 * np.sin(np.arange(W) * .9) * (heuvel < 48); q = (yy >= np.round(heuvel)) & (yy < PV); s.img[q] = fr + 1; s.img[q & ~np.roll(q, 1, 0)] = fr
    for x, br, sm in ((86, 5, 1.6), (137, 6, 2.2), (98, 3, 1.)):                      # zuilen: breed onder en boven, slank in het midden
        w = sm + br * np.exp(-ds / 5.) + br * 1.3 * np.exp(-np.clip(yy - 9, 0, 99) / 5.); u = dx_(x + .8 * np.sin(yy / 6.)) / w; q = (np.abs(u) < 1) & (yy < PV); s.img[q] = np.where(u < .1, fr, fr + 1)[q]
    for x, l_, br in ((108, 12, 1.6), (116, 18, 2.2), (124, 10, 1.4)): pegel(s, x, 8, l_, br, fr, 2)
    # achterwand: grote ijsvlakken met een poort
    pt = lambda k: vlak(boog([(PX - 42 + k, 70), (PX - 41 + k, 44), (PX - 35 + k, 28), (PX - 21 + k * .7, 15 + k * .5), (PX, 10 + k * .8), (PX + 21 - k * .7, 14 + k * .5), (PX + 36 - k, 27), (PX + 41 - k, 44), (PX + 42 - k, 70)]))
    buiten, open_ = pt(0), pt(6); m = (yy < PV) & ~buiten
    idn, a, b, g = cellen(xx + 4 * np.sin(yy / 9.), yy + .25 * np.abs(dx_(PX)) + 40., 256 / 15, 19., 21, 256, .42); n = voeg(idn, m)
    li = -a * .8 - b * .9 + (g - .5) * .7; t = np.where(li > .42, W1, np.where(li > -.05, W2, np.where(li > -.50, W3, W4)))
    s.img[m] = t[m]; s.img[n] = W5; hl = m & ~n & (np.roll(n, 1, 0) | np.roll(n, 1, 1)) & (li > -.05); s.img[hl] = W0
    # dikte van de poort: het licht van de zaal valt op de rechterkant en onder de boog
    dg = buiten & ~open_ & (yy < PV); hoek = np.arctan2(yy - 48, dx_(PX)); vk = np.floor((hoek + 3.3) * 5.2).astype(int); rn = np.random.default_rng(5).random(40)[np.clip(vk, 0, 39)]
    s.img[dg] = np.where(dx_(PX) > 6, np.where(rn > .5, W1, W2), np.where(rn > .5, W3, W4))[dg]
    s.img[dg & rand(buiten)] = W5; bi = dg & (np.roll(open_, -1, 0) | np.roll(open_, 1, 1) | np.roll(open_, -1, 1)); s.img[bi] = np.where(dx_(PX) > 6, W0, W2)[bi]
    # plafond: donker ijs met een sneeuwrand en pegels
    pl = np.round(top([(0, 6), (24, 3), (52, 5), (84, 2), (112, 1), (140, 2), (172, 5), (204, 3), (232, 6)]))
    for x, l_, br in ((6, 15, 2.6), (15, 24, 3.6), (25, 11, 2), (40, 8, 1.6), (49, 17, 3), (59, 26, 4), (69, 12, 2.2), (86, 9, 1.8), (98, 13, 2.2), (113, 8, 1.6), (126, 15, 2.4), (138, 8, 1.6), (155, 12, 2.2), (166, 22, 3.4), (176, 10, 1.8), (193, 9, 1.8), (204, 16, 2.8), (222, 13, 2.2), (233, 28, 4.2), (244, 13, 2.2)):
        q = pegel(s, x, pl[x] - 1, l_, br, W0, 3); om = (np.roll(q, 1, 1) | np.roll(q, 1, 0)) & ~q & (s.img != L) & m; s.img[om] = W5
    s.img[yy < pl - 1] = CT; s.img[yy == pl - 1] = W0
    # spiegelvloer: de hele wand op zijn kop, donkerder en iets golvend
    bron = s.img; naar = np.full(256, L); naar[[W0, W1, W2, W3, W4, W5, CT]] = SP + [W4]; naar[[fr, fr + 1]] = [W2, q_]
    for y in range(PV, H): s.img[y] = np.roll(naar[bron[int(PV - 1 - (y - PV) * .80)]], int(np.round((y - PV) / 60. * 2.2 * np.sin(y * .36))))
    ijsr = (yy == PV) & ~(open_) | (yy == PV + 1) & ~buiten & (np.sin(xx * .55) + np.sin(xx * .23) > .1); s.img[ijsr] = S1          # rijprand waar de wand het ijs raakt
    # glansstrepen schuin over het ijs, een brede en een smalle, zoals op de kaart
    gl = K((255, 255, 255), (206, 238, 252), (160, 210, 240), (206, 238, 252)); s.kring(gl, 4, 28)
    for x0, y0, y1, br in ((74, 57, 71, 5), (40, 80, 95, 6), (108, 86, 102, 7), (158, 92, 109, 7), (212, 86, 100, 5)):
        for y in range(y0, y1):
            for a_, w in ((0, br), (br + 2, 2)):
                x = x0 - (y - y0) + a_; s.img[y, x:x + w] = gl + (y - y0) // 5 % 4
    # sneeuwvloer langs de wand, met een lip
    v = top([(0, 72), (14, 68), (28, 61), (40, 55), (52, 52), (62, 49), (72, 47), (128, 47), (150, 49), (180, 55), (214, 62), (236, 72)]); vloer = (yy >= PV - 1) & (yy < np.round(v))
    v2 = top([(0, 125), (120, 125), (150, 118), (174, 108), (200, 105), (226, 101), (240, 104), (250, 113)]); vloer |= yy >= np.round(v2)
    for q, c in ((4, SP[4]), (3, S2), (2, S2), (1, S1)): s.img[np.roll(vloer, q, 0) & ~vloer & (yy > PV) & (yy < 100)] = c
    s.img[vloer] = S0; s.img[vloer & ~np.roll(vloer, -1, 0) | vloer & (yy == np.round(v2))] = W0; s.img[vloer & (yy < PV + 1 + np.round(.8 * np.sin(xx * .31) + .6))] = S1

    def brok(x, y, w, h):                                                 # ijsblok met sneeuwkap, zoals op de kaart
        om = vlak([(x - w, y), (x - w, y - h * .45), (x - w * .5, y - h * .9), (x + w * .2, y - h), (x + w * .7, y - h * .75), (x + w, y - h * .35), (x + w, y)])
        s.img[(ovaal(x + 2, y + .5, w * 1.2, 1.6) < 1) & np.isin(s.img, (S0, W0))] = S1; s.img[om] = W1; s.img[om & (dx_(x) + (yy - y + h * .5) * .5 > w * .25)] = W2; s.img[om & (dx_(x) + (yy - y + h * .5) * .3 > w * .62)] = W3
        s.img[om & (yy < y - h * .45 + .8 * np.sin(xx * 1.3)) & (dx_(x) < w * .55)] = W0; s.img[rand(om)] = W4
    for q in ((12, 62, 6, 9), (30, 56, 4.5, 6), (21, 65, 3.5, 5), (228, 109, 7, 9), (206, 111, 5, 6)): brok(*q)
    for x, y in ((40, 52), (6, 67), (3, 57), (16, 53), (220, 105), (194, 109), (240, 110), (186, 110), (232, 60), (238, 65), (222, 56)):
        if (s.img[y, x:x + 4] == S0).all(): s.img[y, x:x + 4] = S1
    for k_, (x, y) in enumerate([(12, 41), (35, 45), (57, 33), (152, 22), (178, 12), (187, 38), (213, 24), (228, 44), (143, 41), (22, 29), (46, 7), (92, 61), (84, 76), (120, 93), (54, 70), (178, 100)]):     # flonkeringen, om de beurt
        for a_, b_ in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)) + (((2, 0), (-2, 0), (0, 2), (0, -2)) if k_ % 3 == 0 else ()): s.img[y + b_, x + a_] = gl + k_ % 4
    pf = K((214, 236, 249))
    for p_, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p_, (W0, pf, S2, SP[5]), sd)
        for x0, y0, y1, br in ((-18, -8, 3, 4), (22, -3, 7, 5), (40, -6, 0, 2)):
            for y in range(y0, y1):
                for a_, w in ((0, br), (br + 2, 2)):
                    q = (yy == p_[1] + y) & (xx >= p_[0] + x0 - (y - y0) * 1.6 + a_) & (xx < p_[0] + x0 - (y - y0) * 1.6 + a_ + w) & (f < .88); s.img[q] = W0
    s.spiegel = (0, 72, 80, 7)
    return s


# ================================================================ 3. Geyser Grotto
def lagunegrot():
    s, K = start('lagunegrot', [(0, (74, 32, 52)), (16, (128, 56, 66)), (34, (214, 122, 104)), (47, (255, 196, 158)), (48, (248, 150, 124)), (58, (232, 106, 98)), (84, (212, 76, 82)), (111, (170, 48, 70))], (124, 34, 62))
    ro = K((255, 206, 164), (226, 152, 124), (186, 108, 94), (142, 76, 80), (98, 48, 64), (56, 26, 46)); pl = K((214, 164, 142), (182, 128, 116)); PL0, PL1, PL2 = ro, pl, pl + 1
    ve = K((224, 140, 118), (198, 114, 104), (168, 88, 90))
    # ver weg, in de gloed: zuilen die van het gewelf tot in het water lopen, breed onder en boven
    def ver(x, w, br, c, y0, voet, sd):
        o = np.clip(voet - yy, 0, 99); b = np.clip(yy - y0, 0, 99); knob = .5 * np.sin(yy * .8 + sd) + .7 * np.sin(yy * .33 + sd * 2)
        ww = w + br * np.exp(-o / 6.) + br * 1.5 * np.exp(-b / 7.) + knob; u = dx_(x + 1.2 * np.sin(yy / 8. + sd)) / ww; m = (np.abs(u) < 1) & (yy < voet)
        s.img[m] = np.where(u < -.25 + .15 * np.sin(yy * .7 + sd), c, c + 1)[m]
    for q in ((66, 6, 7, ve + 1, 14, 51, 7), (184, 5, 7, ve + 1, 12, 51, 8), (92, 3.5, 6, ve, 8, 52, 5), (150, 5, 8, ve, 8, 52, 4), (208, 9, 10, ve, 14, 52, 6), (136, 2, 4, ve + 1, 6, 51, 10), (234, 4, 6, ve + 1, 20, 51, 11), (30, 6, 8, ve, 18, 52, 12)): ver(*q)

    def rots(m, sd, bu, bv, eerste, licht=np.zeros((H, W))):
        """rotswand van hoekige stenen; eerste = lichtste tint"""
        idn, a, b, g = cellen(xx + 40. + 2 * np.sin(yy / 4.), yy + 30. + 2 * np.sin(xx * 2 * np.pi / 64), 256 / round(256 / bu), bv, sd, 256, .44); n = voeg(idn, m); t = facet(m, n, a, b, g)
        s.img[m] = np.minimum(ro + eerste + t + (g > .72) + np.round(licht).astype(int), ro + 5)[m]; s.img[n] = ro + 5

    def terras(boven, onder_, hoog, sd, eerste=1, bu=12, bv=8):
        """plateau: bovenvlak tussen twee lijnen (links naar rechts), lichte lip, wand van stenen tot in het water"""
        o = boog(onder_, 8); vl_ = vlak(boog(boven, 8) + o[::-1]); mu = vl_.copy()
        for q in range(1, hoog + 1): mu |= np.roll(vl_, q, 0)
        mu &= ~vl_; kr_ = np.round(.8 * np.sin(np.arange(H) * .9 + sd) + .5 * np.sin(np.arange(H) * .37)).astype(int)
        for y in range(H): mu[y] = mu[y] & np.roll(mu[y], kr_[y])                                                 # verweerde zijkanten
        mu &= ~vl_; x0, x1 = o[0][0], o[-1][0]; u = dx_((x0 + x1) / 2) / ((x1 - x0) / 2); rots(mu, sd, bu, bv, eerste, np.clip(u * 2.2 - .9, 0, 1.4))
        nat = (np.roll(mu, 1, 0) | np.roll(mu, 2, 0)) & ~mu & ~vl_; s.img[nat] = kr
        s.img[mu & ~np.roll(mu, -2, 0)] = ro + 4
        s.img[vl_] = PL1; s.img[vl_ & ~np.roll(vl_, 1, 0)] = PL0; lip = vl_ & (~np.roll(vl_, -1, 0) | ~np.roll(vl_, -1, 1) | ~np.roll(vl_, 1, 1)); s.img[lip] = ro; s.img[np.roll(lip, 1, 0) & mu] = ro + 4; return vl_
    kr = K((116, 34, 66))
    # geisers
    st = K((255, 253, 250), (255, 240, 232), (250, 222, 214), (255, 240, 232)); s.kring(st, 4, 14); sd_ = K((236, 192, 186), (206, 150, 152))
    def bollen(b, fase=0):                                                # ronde stoombollen die in elkaar overlopen: per pixel telt de bol die het verst naar voren steekt
        zb = np.full((H, W), -9.); ti = np.zeros((H, W), int); al = np.zeros((H, W), bool)
        for k, (cx, cy, rr) in enumerate(b):
            u, v = dx_(cx) / rr, (yy - cy) * 1.1 / rr; e = u * u + v * v; q = e < 1; z = rr * np.sqrt(np.clip(1 - e, 0, 1)) + k * .12; q &= z > zb; li = -.62 * u - .62 * v + .30 * np.sqrt(np.clip(1 - e, 0, 1))
            ti[q] = np.where(li > -.08, st + (int(cy // 3) + fase) % 4, np.where(li > -.50, sd_, sd_ + 1))[q]; zb[q] = z[q]; al |= q
        for c in (sd_, sd_ + 1): los = (ti == c) & al & ~heel((ti == c) & al, 18 if c == sd_ else 7); ti[los] = np.where(c == sd_, st + 1, sd_)
        s.img[al] = ti[al]
    def pluim(x, voet, h, br, sd, dak=()):
        r = np.random.default_rng(sd); b = []; y = voet
        while y > voet - h:
            u = (voet - y) / h; rr = 1.3 + br * u ** .75; b.append((x + rr * .62 * np.sin((voet - y) * .42 + sd) * min(1, 3 * u) + br * .3 * u, y, rr * r.uniform(.86, 1.14))); y -= max(1.6, rr * .55)
        bollen(list(dak) + b[::-1])
        for a, w, c in ((1, 5, ro + 4), (0, 4, ro + 1)): q = ovaal(x, voet + a, w + br * .15, 1.6) < 1; s.img[q] = c
        s.img[ovaal(x, voet, 2.6, .8) < 1] = sd_ + 1; s.img[(np.abs(dx_(x)) < 1.6) & (yy <= voet) & (yy > voet - 7)] = st
    # kleine terrassen links en rechts, in stappen omlaag naar het water
    terras([(226, 40), (240, 37), (256, 36), (276, 37), (290, 41)], [(226, 41), (238, 44), (256, 45), (276, 44), (290, 42)], 24, 41)
    terras([(24, 54), (40, 51), (58, 51), (74, 54)], [(24, 55), (38, 59), (58, 60), (74, 56)], 12, 42)
    terras([(100, 51), (112, 48), (128, 48), (140, 50)], [(100, 52), (112, 54), (128, 54), (140, 51)], 5, 43)
    terras([(-24, 68), (-4, 64), (16, 64), (34, 68)], [(-24, 70), (-6, 74), (18, 74), (34, 70)], 15, 44)
    # gewelf: donkere rots met druipstenen; de stoom van de grote geiser spreidt zich eronder uit
    gw = np.round(top([(0, 27), (16, 21), (32, 13), (54, 9), (84, 6), (112, 4), (142, 6), (172, 8), (200, 10), (222, 17), (240, 25)])); m = yy < gw
    for x, l_, br in ((8, 15, 3.6), (22, 12, 3), (38, 20, 3.6), (47, 9, 2), (62, 11, 2.4), (172, 9, 2.2), (190, 17, 3.2), (199, 9, 2), (214, 13, 2.8), (226, 18, 3.6), (238, 10, 2.4), (250, 13, 3)): pegel(s, x, gw[x] - 1, l_, br, ro + 2, 3, 4)
    rots(m, 61, 18, 9, 3); s.img[m & ~np.roll(m, -1, 0)] = ro + 3; s.img[m & ~np.roll(m, -2, 0) & np.roll(m, -1, 0)] = ro + 4
    pluim(126, 51, 46, 8, 3, dak=[(56, 10, 5), (65, 7, 7), (196, 9, 5), (187, 6, 7), (76, 11, 7), (86, 4, 10), (175, 10, 8), (165, 3, 10), (100, 10, 9), (153, 10, 10), (111, 3, 12), (143, 4, 13), (118, 12, 9), (134, 12, 11), (128, 2, 13)])
    pluim(50, 55, 20, 4, 5); pluim(9, 68, 26, 5, 8); pluim(244, 40, 24, 4.5, 9)
    def kei_(x, y, w, h):                                                 # rond rotsblok met een vlakke lichte kop
        om = vlak([(x - w, y), (x - w, y - h * .45), (x - w * .45, y - h * .92), (x + w * .3, y - h), (x + w * .85, y - h * .62), (x + w, y)]); s.img[(ovaal(x + 2, y + .5, w * 1.25, 1.5) < 1) & np.isin(s.img, (PL1, PL0))] = PL2
        s.img[om] = ro + 2; s.img[om & (dx_(x) * .5 + (yy - y + h * .62) < 0)] = ro + 1; s.img[om & (dx_(x) > w * .35 + (yy - y + h) * .1)] = ro + 3; s.img[rand(om)] = ro + 5
    for q in ((24, 71, 4, 6), (30, 73, 2.5, 3.5), (64, 57, 3, 4.5), (232, 42, 3, 5), (108, 52, 2.4, 3.5)): kei_(*q)
    # kleine eilandjes en golfjes: korte boogjes die rustig oplichten
    for x, y, a, b_ in ((60, 82, 9, 2.6), (150, 95, 11, 3), (214, 100, 13, 3.4), (90, 74, 6, 1.8), (24, 97, 8, 2.4)):
        q = ovaal(x, y, a, b_) * (1 + .16 * np.sin(np.arctan2((yy - y) / b_, dx_(x) / a) * 3 + x)) < 1
        for k_ in (5, 4): s.img[np.roll(q, k_, 0) & (yy > y)] = kr
        for k_ in (3, 2, 1): s.img[np.roll(q, k_, 0) & (yy > y)] = ro + 3
        s.img[q] = PL1; s.img[q & rand(q)] = ro; 
    def vloer_(f, p_):                                                    # putjes en streepjes in de grond, zoals op de kaart
        r = np.random.default_rng(int(p_[0]))
        for _ in range(60):
            x, y = int(p_[0] + r.uniform(-1, 1) * p_[2]), int(p_[1] + r.uniform(-1, 1) * p_[3])
            if 2 < x < 250 and y < 109 and (f[y - 1:y + 3, x - 2:x + 6] < .86).all() and (s.img[y - 1:y + 3, x - 2:x + 6] == PL1).all():
                c = PL2 if r.random() < .7 else PL0; s.img[y, x + 1:x + 3] = c; s.img[y + 1, x] = c
                if r.random() < .5: s.img[y + 1, x + 3] = c
    wa = K((255, 178, 154), (244, 138, 122), (232, 108, 102), (244, 138, 122)); s.kring(wa, 4, 28); r = np.random.default_rng(12)
    for y in range(57, 111, 3):
        w = 3 if y < 66 else 4 if y < 84 else 5; x = int(r.integers(0, 12))
        while x < 250:
            q = [(0, 1)] + [(k_, 0) for k_ in range(1, w + 1)] + [(w + 1, 1)]
            if y < 110 and (s.img[y - 1:y + 3, max(x - 2, 0):x + w + 4] == L).all():
                for a, b_ in q: s.img[y + b_, x + a] = wa + (x // 9 + y) % 4
            x += int(r.integers(12, 26)) + w
    for p_, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p_, (ro, PL1, ro + 3, kr), sd); vloer_(f, p_)
    return s


# ================================================================ 4. The Stargazer
def kratergrot():
    s, K = start('kratergrot', [(0, (18, 12, 48)), (40, (34, 24, 84)), (76, (44, 28, 96)), (111, (22, 14, 56))], (34, 24, 66))
    RO = K((192, 176, 222), (148, 132, 184), (114, 98, 158), (78, 66, 122), (34, 26, 62)); ne = K((52, 28, 104), (92, 32, 126), (146, 42, 124), (198, 66, 136), (240, 132, 170))
    li = K((244, 255, 255), (150, 238, 250), (86, 164, 226), (74, 124, 204), (86, 164, 226)); s.kring(li, 5, 12)
    sr = K((255, 255, 255), (214, 220, 255), (160, 164, 236), (214, 220, 255)); s.kring(sr, 4, 34); kris = K((232, 214, 255), (176, 134, 236), (112, 74, 186))
    # nevel: een stroom die schuin door de grot trekt, in heldere lagen
    v = np.zeros((H, W)); pad = np.array(boog([(-30, 104), (4, 92), (34, 78), (62, 74), (92, 60), (112, 44), (134, 30), (164, 26), (196, 10), (226, 4), (256, -8)], 10))
    for k, (x, y) in enumerate(pad): rr = 15 + 6 * np.sin(k * .31) + 3 * np.sin(k * .83); v = np.maximum(v, np.exp(-((dx_(x) / 1.35) ** 2 + (yy - y) ** 2) / rr ** 2))
    v += (wn(H, W, 21.33, 71) - .5) * .42 + (wn(H, W, 8, 72) - .5) * .20
    for q, c in ((.36, 0), (.50, 1), (.66, 2), (.86, 3), (1.06, 4)): s.img[heel(v > q, 24)] = ne + c
    kaal = s.img.copy()
    # sterren
    r = np.random.default_rng(3)
    for k in range(150):
        x, y = int(r.integers(2, 253)), int(r.integers(1, 110)); s.img[y, x] = sr + k % 4
        if k % 11 == 0: s.img[[y - 1, y + 1, y, y], [x, x, x - 1, x + 1]] = sr + (k + 1) % 4

    def onderkant(cx, cy, a, b, diep, sd, scheef=0.):
        """rotspunt onder een zwevend eiland, van hoekige stenen; smaller naar beneden"""
        d = yy - cy; u = np.clip(d / diep, 0, 1); w = a * (1 - u ** 1.25) ** .8 + 1.2 * np.sin(yy * .7 + sd) + .8 * np.sin(yy * .31 + sd); m = (d >= 0) & (np.abs(dx_(cx + scheef * d)) < w) & (yy < cy + diep)
        idn, p, q, g = cellen(xx + 40. + sd * 7, yy + 30. + .10 * np.abs(dx_(cx)) * np.sign(1), max(9., a / 4.6), max(6., a / 8.), sd, None, .42); n = voeg(idn, m); t = facet(m, n, p, q, g)
        val = np.clip(dx_(cx) / a * 1.5 - .1, 0, 1) + np.clip(u * 1.5 - .7, 0, 1); s.img[m] = np.minimum(RO + t + 1 + np.floor(val + g * .5).astype(int), RO + 3)[m]; s.img[n | m & rand(m)] = RO + 4; return m

    def eiland(cx, cy, a, b, diep, sd, scheef=0.):
        m = onderkant(cx, cy + 1, a * .97, b, diep, sd, scheef); hk = np.arctan2((yy - cy) / b, dx_(cx) / a); f = np.sqrt(ovaal(cx, cy, a, b)) / (1 + (.07 * np.sin(hk * 3 + sd) + .05 * np.sin(hk * 7 + sd * 2)) * (a > 20)); q = f < 1
        s.img[np.roll(q, 1, 0) & ~q] = RO + 3; s.img[np.roll(q, 2, 0) & ~q & ~np.roll(q, 1, 0) & m] = RO + 4; s.img[q] = RO + 1; s.img[q & rand(q)] = RO; return q
    eiland(30, 62, 27, 6, 28, 3, -.1); eiland(88, 48, 10, 2.8, 14, 6); eiland(225, 24, 13, 3.6, 17, 8, .1); eiland(102, 88, 12, 3.2, 15, 5); eiland(6, 9, 14, 3, 11, 9)
    onderkant(FOE[0], FOE[1] + 3, 64, 13, 46, 4, .10)
    pf = [RO, RO + 1, RO + 3, RO + 4]; f1 = platform(s, FOE, pf, 9); f2 = platform(s, ME, pf, 12)
    rots_ = (s.img >= RO) & (s.img < RO + 5)

    def kristal(x, y, delen):                                             # staande kristallen met een lichte linkerkant en een punt
        for dx, h, w in delen:
            for q in range(h + 1):
                b = min(w, (h - q) * .45 + .2); X0, X1 = int(round(x + dx - b)), int(round(x + dx + b))
                for X in range(X0 - 1, X1 + 2): 
                    if 0 <= y - q < H: s.img[y - q, X % W] = RO + 4 if X in (X0 - 1, X1 + 1) or q == h else kris + (0 if X < x + dx - b * .25 else 1 if X < x + dx + b * .4 else 2)
        s.img[y + 1, int(x - 5):int(x + 7)] = RO + 2
    kristal(18, 62, [(5, 9, 1.6), (0, 16, 2.4), (-4, 7, 1.4)]); kristal(230, 23, [(3, 5, 1), (0, 9, 1.5)]); kristal(107, 88, [(3, 4, 1), (0, 7, 1.2)])

    def kei_(x, y, w, h):
        om = vlak([(x - w, y), (x - w, y - h * .45), (x - w * .45, y - h * .92), (x + w * .3, y - h), (x + w * .85, y - h * .62), (x + w, y)]); s.img[om] = RO + 2; s.img[om & (dx_(x) * .5 + (yy - y + h * .62) < 0)] = RO; s.img[om & (dx_(x) > w * .35)] = RO + 3; s.img[rand(om)] = RO + 4
    kei_(46, 63, 3, 5); kei_(95, 88, 2, 3)

    def plaat(x, y):                                                      # sterrenplaat: donkere schijf met een lichtgevende ster
        s.img[ovaal(x, y, 5.4, 2.2) < 1] = RO + 4; s.img[y, x - 3:x + 4] = li + 2; s.img[y, x - 1:x + 2] = li; s.img[[y - 1, y + 1], [x, x]] = li + 1
    P = dict(A=(32, 62), B=(87, 48), C=(101, 88), D=(222, 24), E=(8, 9))
    # sterrenbeelden: lijnen van licht waar een heldere puls langs loopt
    N = dict(a=(61, 81), b=(73, 64), c=(107, 31), d=(127, 40), e=(141, 17), f=(119, 9), g=(166, 7), h=(188, 13), i=(207, 5), j=(30, 13), k=(48, 4), l=(70, 11), m=(92, 5), n=(121, 97))
    N.update(P); lang = {}
    def trek(rij, weg=0.):
        for u, w in zip(rij, rij[1:]):
            (x0, y0), (x1, y1) = N[u], N[w]; n = max(abs(x1 - x0), abs(y1 - y0))
            for q in range(n + 1):
                x, y = int(round(x0 + (x1 - x0) * q / n)), int(round(y0 + (y1 - y0) * q / n))
                if min(q, n - q) > 3 and not rots_[y, x]: s.img[y, x] = li + int(-(weg + q) // 5) % 5
            weg += n
    for q in ("Aab", "aC", "bBc", "cdefc", "eghiD", "Ejklmf", "Cn"): trek(q)
    for u, (x, y) in N.items():
        if u in P: plaat(x, y); continue
        s.img[y - 1:y + 2, x - 1:x + 2] = sr; s.img[[y - 2, y + 2, y, y], [x, x, x - 2, x + 2]] = sr; s.img[[y - 1, y - 1, y + 1, y + 1], [x - 1, x + 1, x - 1, x + 1]] = li + 2
    r = np.random.default_rng(14)
    for f, p_, n in ((f1, FOE, 60), (f2, ME, 60)):                        # putjes in de grond
        for _ in range(n):
            x, y = int(p_[0] + r.uniform(-1, 1) * p_[2]), int(p_[1] + r.uniform(-1, 1) * p_[3])
            if 2 < x < 250 and y < 109 and (f[y - 1:y + 3, x - 2:x + 6] < .86).all() and (s.img[y - 1:y + 3, x - 2:x + 6] == RO + 1).all():
                c = RO + 2 if r.random() < .75 else RO; s.img[y, x + 1:x + 3] = c; s.img[y + 1, x] = c
    plaat(176, 66)
    R5 = [*range(RO, RO + 5)]; L5 = [*range(li, li + 5)]; N5 = [*range(ne, ne + 5)]; KR = [*range(kris, kris + 3)]; SR = [*range(sr, sr + 4)]
    s.paletten = [N5 + L5 + SR, R5 + N5 + KR, R5 + L5 + KR + [ne], R5 + L5 + N5[:4]]
    for y in range(0, H, 8):                                               # geen sterren tegen de rotsen aan, dan passen de kleuren
        for x in range(0, W, 8):
            q = s.img[y:y + 8, x:x + 8]
            if (q >= RO).any() and ((q >= RO) & (q < RO + 5)).any():
                for Y, X in zip(*np.nonzero((q >= sr) & (q < sr + 4))): q[Y, X] = kaal[y + Y, x + X]
    return s


SCENES = [discogrot, ijsgrot, lagunegrot, kratergrot]
