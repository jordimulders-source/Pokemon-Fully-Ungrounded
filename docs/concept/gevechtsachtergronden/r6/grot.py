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


# ================================================================ RONDE 2 (Jordi: "te 2d", "netter"): rots uit grote massa's, echte beweging
from droog import gelaagd


def zijde(m):
    """plek dwars over een massa, per beeldlijn: -1 = linkerrand, 1 = rechterrand (loopt rond over de naad)"""
    u = np.zeros((H, W)); br = np.zeros(H); mid = np.zeros(H)
    ys = np.nonzero(m.any(1))[0]
    for y in ys:
        x = np.nonzero(m[y])[0]; gat = np.diff(np.r_[x, x[0] + W]); k = int(np.argmax(gat)); a = x[(k + 1) % len(x)]; b = (x[k] - a) % W + 1; mid[y], br[y] = a + (b - 1) / 2, max(b / 2, 1)
    if len(ys):
        base = mid[ys[0]]; md = np.array([base + (mid[y] - base + W / 2) % W - W / 2 for y in ys]); n = min(9, len(ys)); kern = np.ones(n) / n
        gl_ = lambda q: np.convolve(np.pad(q, (n // 2, n - 1 - n // 2), 'edge'), kern, 'valid'); mid[ys], br[ys] = gl_(md), gl_(br[ys])
        u[ys] = ((xx[ys] - mid[ys, None] + W / 2) % W - W / 2) / br[ys, None]
    return np.clip(u, -1.2, 1.2)


def massa(pts, seed, dik=10., bol=3., helling=0., draai=0., barst=2, m=None, glad=False, kop=True, breuk=1.):
    """een rotsmassa in lagen: masker en toon 0 (glans) .. 5 (kern). Elke laag is een brok met een lichte bovenrand, een vlak in het licht,
    een vlak in de schaduw en een donkere naad eronder; de lagen bollen mee met de ronding. bol = doorbuiging in pixels, draai = verschuift het licht"""
    r = np.random.default_rng(seed); m = vlak(boog(pts + pts[:1], 5) if glad else pts) if m is None else m
    ys = np.nonzero(m.any(1))[0]; u = zijde(m); v = yy - bol * (1 - np.minimum(u * u, 1.2)) + helling * (xx - np.mean([q[0] for q in pts])) + .7 * np.sin(xx * .19 + seed) + .5 * np.sin(xx * .43 + seed * 2)
    g = [ys[0] - 12.]
    while g[-1] < ys[-1] + 14: g.append(g[-1] + dik * r.uniform(.65, 1.45))
    g = np.array(g); la = np.clip(np.searchsorted(g, v, 'right') - 1, 0, len(g) - 2); f = v - g[la]; d_ = (g[la + 1] - g[la]); n = len(g)
    mid = np.array([la[y][m[y]].astype(float).mean() if m[y].any() else 0 for y in range(H)]).round().astype(int); sprong = np.round(r.uniform(-1.6, 1.6, n)).astype(int)     # elke laag steekt iets anders uit
    for y in ys: m[y] = np.roll(m[y], sprong[min(mid[y], n - 1)])
    u = zijde(m) + draai; j = r.uniform(-.16, .16, n)[la]; q = u + j + .05 * np.sin(yy * .7 + la * 2.)
    t = np.where(q < -.02, 1, np.where(q < .42, 2, np.where(q < .80, 3, 4)))
    for k in range(2):                                                     # per laag een schuine breuk: rechts daarvan een vlak dat van het licht af staat
        c, w, sl = r.uniform(-.85, .55, n)[la], r.uniform(.22, .42, n)[la], r.uniform(-.03, .03, n)[la]; e = u - c - sl * (f - d_ / 2); aan = (r.random(n) < .62 * breuk)[la]
        t = np.where(aan & (e > 0) & (e < w) & (t < 4), t + 1, t)
    l0, l1 = r.uniform(-1.1, -.5, n)[la], r.uniform(.15, 1.1, n)[la]; stuk = (u > l0) & (u < l1)
    t = np.where((f < 1) & stuk, np.maximum(t - 1, 0), t); t = np.where((f >= d_ - 1) & stuk, np.minimum(t + 2, 5), t)
    for k in range(barst):                                                 # lange breuk van boven naar beneden: donker met licht aan de rechterkant
        c = r.uniform(-.45, .5); y0, y1 = sorted(r.choice(ys, 2)); x = None
        if y1 - y0 < 8: y1 = min(y0 + 14, ys[-1])
        for y in range(y0, y1):
            if x is None: x = np.argmin(np.where(m[y], np.abs(u[y] - draai - c), 9))
            x = int(x + (r.random() < .4) * (1 if (y // 5 + seed) % 3 else -1)) % W
            if m[y, x] and m[y, (x + 2) % W] and m[y, x - 2]: t[y, (x + 1) % W] = max(t[y, (x + 1) % W] - 1, 0); t[y, x] = 5 if t[y, x] > 1 else 4
    for s_ in range(1, 5):
        k = (t == s_) & m; los = k & ~heel(k, 6); t = np.where(los, s_ + 1 if s_ < 3 else s_ - 1, t)
    re = m & (~np.roll(m, -1, 1) | ~np.roll(m, 1, 0) & (yy > 0) & (u - draai > .30)); t = np.where(re, 4, t); t = np.where(m & ~np.roll(m, 1, 1) & (t > 0), t - 1, t)
    if kop: t = np.where(m & ~np.roll(m, 1, 0) & (yy > 0) & ~re, 0, t)
    return m, np.clip(t, 0, 5)


def tapijt(s, m, t, kaart):
    """toon naar kleur. kaart = lijst van zes kleurnummers of zes beelden"""
    for q in range(6): c = kaart[q]; w = m & (t == q); s.img[w] = c[w] if isinstance(c, np.ndarray) else c


def kegel(x, voet, h, b, hang=False, scheef=0., seed=0, ribbel=.10):
    """druipsteen of pegel, staand of hangend: brede voet, stompe punt, ringen; masker en toon 0 .. 5 die de ronding volgt"""
    m = np.zeros((H, W), bool); t = np.zeros((H, W), int); y0, y1 = (voet, voet + h) if hang else (voet - h, voet)
    for y in range(max(0, int(y0)), min(H, int(y1) + 1)):
        q = np.clip((y - voet) / h if hang else (voet - y) / h, 0, 1); w = b * (1 - q) ** .85 + b * .55 * np.exp(-q * 9) + .35; w *= 1 + ribbel * np.sin(q * h * .9 + seed); cx = x + scheef * q * h + .6 * np.sin(q * 3 + seed)
        a, c = int(np.round(cx - w)), int(np.round(cx + w))
        for X in range(a, c + 1):
            u = (X - cx) / (w + .4); m[y, X % W] = True; t[y, X % W] = 2 if u < -.72 else 0 if u < -.30 else 1 if u < .06 else 2 if u < .42 else 3 if u < .74 else 4
    return m, t


def podium(s, p, c, seed, dik=6, plek=()):
    """platform als echte steenplaat: c = (rand, vlak, vlak donker, zij licht, zij, zij donker, schaduw). plek = groepjes barsten (dx, dy, vorm)"""
    cx, cy, a, b = p; ang = np.arctan2((yy - cy) / b, dx_(cx) / a); n = np.random.default_rng(seed).uniform(0, 6.28, 5)
    f = np.sqrt(ovaal(cx, cy, a, b)) / (1 + .022 * np.sin(ang * 5 + n[0]) + .018 * np.sin(ang * 9 + n[1]) + .012 * np.sin(ang * 14 + n[2])); q = f < 1; col = dx_(cx) / a
    diep = dik + (np.abs(col) < .82) * np.round(.9 * np.sin(xx * .13 + n[3]) + .5 * np.sin(xx * .24 + n[4]))
    onder_ = np.array([np.nonzero(q[:, x])[0].max() if q[:, x].any() else -99 for x in range(W)]); d = yy - onder_[None]; q8 = f < 1
    laag = lambda n_: np.logical_or.reduce([np.pad(q8, ((k, 0), (0, 0)))[:H] & (k <= n_) for k in range(1, dik + 5)]) & ~q8
    zij = laag(diep); sch = laag(diep + 2) & ~zij; s.img[sch] = c[6]
    knik = col + .10 * np.sin(yy * 1.1 + n[0]); t = np.where(knik < -.55, c[3], np.where(knik < .38, c[4], c[5])); s.img[zij] = t[zij]
    r = np.random.default_rng(seed + 5); x = int(cx - a * .92)                                      # breuken in de zijkant: donkere naad, licht op de linkerkant van de volgende brok
    while x < cx + a * .92:
        h_ = int(r.integers(4, dik + 1)); sl = r.uniform(-.5, .5)
        for k in range(1, h_ + 1):
            X = int(round(x + sl * k)) % W; Y = int(onder_[X % W] + k)
            if 0 <= Y < H and zij[Y, X]: s.img[Y, X] = c[6]; X2 = (X + 1) % W; s.img[Y, X2] = c[3] if zij[Y, X2] and col[Y, X2] < .4 else s.img[Y, X2]
        x += int(r.integers(9, 21))
    s.img[zij & (d == 1) & (col < .75)] = c[4]; s.img[q] = c[1]
    s.img[q & ((f > .955) & (yy < cy + b * .2) | ~np.roll(q, -1, 0) | ~np.roll(q, 1, 1) & (col < 0))] = c[0]; s.img[q & ~np.roll(q, -1, 1) & (yy > cy)] = c[1]
    vormen = ([(0, 0), (5, 1), (8, 3), (13, 3)], [(0, 2), (4, 1), (7, 2), (10, 0)], [(0, 0), (3, 2), (8, 2)], [(0, 0), (4, 0), (6, 1)])
    for dx, dy, k in plek:
        l_ = lijn([(cx + dx + u, cy + dy + w) for u, w in vormen[k]]) & (f < .9); s.img[np.roll(l_, 1, 0) & (f < .9)] = c[0]; s.img[l_] = c[2]
    return f


def kei2(s, x, y, w, h, c, sch, seed=0):
    """rond rotsblok: bovenvlak, voorvlak, schaduwkant, donkere voet en slagschaduw rechts; c = zes tinten"""
    s.img[(ovaal(x + w * .45, y + .4, w * 1.25, h * .16 + 1) < 1) & (yy >= y - 1)] = sch
    m = vlak([(x - w, y), (x - w * 1.02, y - h * .36), (x - w * .72, y - h * .74), (x - w * .15, y - h), (x + w * .42, y - h * .90), (x + w * .86, y - h * .50), (x + w, y - h * .10), (x + w * .9, y)])
    a, b = dx_(x) / w, (y - yy) / h; t = np.where(b > .62 - .16 * a, 1, np.where(a < -.15 + .15 * np.sin(b * 4 + seed), 2, np.where(a < .48, 3, 4))); t = np.where((b > .74 - .1 * a) & (a < .15), 0, t); t = np.where((b < .10) | (a > .78), np.minimum(t + 1, 5), t)
    if w > 5: l_ = lijn([(x + w * .1, y - h * .60), (x + w * .02, y - h * .34), (x + w * .16, y - h * .12)]); t = np.where(l_, 5, t); t = np.where(np.roll(l_, 1, 1), 2, t)
    tapijt(s, m, t, c); return m


def plaatvorm(p, soort, seed):
    """omtrek van een platform: f < 1 is het bovenvlak. Elke plek heeft zijn eigen soort rand"""
    cx, cy, a, b = p; ang = np.arctan2((yy - cy) / b, dx_(cx) / a); n = np.random.default_rng(seed).uniform(0, 6.28, 6); f = np.sqrt(ovaal(cx, cy, a, b))
    if soort == 'ijs':                                                      # afgebroken schots: lange rechte stukken met knikken
        r = np.random.default_rng(seed); k = np.sort(np.linspace(-np.pi, np.pi, 12)[:-1] + r.uniform(-.16, .16, 11)); w = r.uniform(.965, 1.045, 11); X, Y = w * np.cos(k), w * np.sin(k); q = np.full((H, W), 9.); U, V = dx_(cx) / a, (yy - cy) / b
        g = np.zeros((H, W))
        for m in range(11):
            o = (m + 1) % 11; ex, ey = X[o] - X[m], Y[o] - Y[m]; nx, ny = ey, -ex; c = nx * X[m] + ny * Y[m]; g = np.maximum(g, (nx * U + ny * V) / c)
        return g
    if soort == 'sinter': return f / (1 + .030 * np.sin(ang * 4 + n[0]) + .026 * np.sin(ang * 7 + n[1]) + .012 * np.sin(ang * 11 + n[2]))         # ronde lobben
    if soort == 'krater': return f / (1 + .020 * np.sin(ang * 3 + n[0]) + .022 * np.clip(3 * np.sin(ang * 6 + n[1]), -1, 1) + .010 * np.sin(ang * 10 + n[2]))   # brokken uit de rand
    return f / (1 + .012 * np.sin(ang * 3 + n[0]) + .012 * np.sin(ang * 5 + n[1]))                                                                   # podium: bijna glad gesleten


def podium3(s, p, soort, c, seed, dik=6):
    """platform met een eigen bovenvlak per plek. c = (rand, licht, vlak, donker, naad, zij 0 .. 3 van licht naar donker, contact)"""
    RA, LI, VL, DO, NA, Z0, Z1, Z2, Z3, CO = c; cx, cy, a, b = p; r = np.random.default_rng(seed); f = plaatvorm(p, soort, seed); q = f < 1; U, V = dx_(cx) / a, (yy - cy) / b; ang = np.arctan2(V, U)
    # zijkant: brokken met elk een eigen vlak, licht links, donker rechts
    onder_ = np.array([np.nonzero(q[:, x])[0].max() if q[:, x].any() else -99 for x in range(W)]); d = yy - onder_[None]; diep = np.full(W, float(dik)); grens = []; x = -a * 1.02; k = 0
    toon = np.zeros(W, int); maat = dict(ijs=(9, 19), sinter=(13, 26), krater=(11, 24), podium=(15, 27))[soort]
    while x < a * 1.02:
        w = r.integers(*maat); X = np.arange(int(np.ceil(x)), int(np.ceil(x + w))); m = (x + w / 2) / a; basis = 0 if m < -.52 else 1 if m < .12 else 2 if m < .62 else 3
        ex = r.choice([-1, 0, 1]) if k % 3 else 1; zz = (X - x) / w; bult = {'ijs': np.round(2.5 * (1 - np.abs(zz * 2 - 1)) ** 1.4 * (k % 2)), 'sinter': np.round(1.8 * np.sin(zz * np.pi)), 'krater': np.round(1.2 * np.sin(zz * np.pi)), 'podium': np.zeros(len(X))}[soort]
        ii = (int(cx) + X) % W; diep[ii] = dik + (ex if soort != 'podium' else 0) + bult; toon[ii] = np.clip(basis + (1 if k % 3 == 2 else 0), 0, 3); grens.append(int(cx + X[0])); x += w; k += 1
    q8 = lambda k_: np.pad(q, ((k_, 0), (0, 0)))[:H]; zij = np.logical_or.reduce([q8(k_) & (k_ <= diep[None]) for k_ in range(1, dik + 6)]) & ~q; sch = np.logical_or.reduce([q8(k_) & (k_ <= diep[None] + 2) for k_ in range(1, dik + 8)]) & ~q & ~zij
    s.img[sch] = CO; Z = np.array([Z0, Z1, Z2, Z3]); tt = np.broadcast_to(toon[None], (H, W)).copy(); tt = np.where(d >= diep[None] - 1, np.minimum(tt + 1, 3), tt)
    if soort == 'sinter': tt = np.where((d >= 3) & (d < 5), np.minimum(tt + 1, 3), tt)                                                            # laagjes afzetting
    s.img[zij] = Z[tt][zij]
    for x in grens[1:]:
        X = x % W; k_ = zij[:, X]; s.img[k_, X] = CO; X2 = (x + 1) % W; k_ = zij[:, X2] & (d[:, X2] < diep[X2]); s.img[k_, X2] = Z[max(toon[X2] - 1, 0)]
    # bovenvlak: linksboven in het licht, rechtsonder in de schaduw, grens golft mee
    g = -(U * .62 + V * .74) + .10 * np.sin(U * 7 + seed) + .07 * np.sin(U * 13 + V * 5 + seed); top_ = np.where(g > .50, LI, np.where(g < -.58, DO, VL)); s.img[q] = top_[q]; bn = f < .93
    def streep(pt, licht=True, kl=NA, RA=RA if soort != 'podium' else LI):                                       # scheur in het vlak: donkere lijn, licht op de rand eronder
        l_ = lijn([(int(round(cx + u * a)), int(round(cy + v * b))) for u, v in pt]) & bn
        if licht: s.img[np.roll(l_, 1, 0) & bn] = RA
        s.img[l_] = kl
    if soort == 'podium':                                                  # uitgesleten dansplek: een ondiepe kom met treden, aders in de steen
        fk = np.hypot(U - .03, V - .04) / (1 + .05 * np.sin(ang * 3 + seed) + .035 * np.sin(ang * 5 + 1) + .02 * np.sin(ang * 8)); i_ = fk < .76; r_ = i_ & ~np.roll(i_, 1, 0); r2 = i_ & ~np.roll(i_, -1, 0); s.img[i_] = np.where(g > .34, LI, VL)[i_]
        kom = i_ & (np.hypot(U - .10, V - .16) < .42 + .05 * np.sin(ang * 3)); s.img[r_ & (g > -.45)] = NA; s.img[r2] = RA
        for pt in ([(-.93, -.12), (-.86, -.02), (-.74, 0), (-.68, .10), (-.50, .14), (-.40, .30)], [(-.50, .14), (-.36, .02)], [(.62, -.74), (.60, -.52), (.46, -.36), (.44, -.18)], [(.60, -.52), (.76, -.40)], [(-.14, -.84), (-.20, -.66), (-.34, -.58)]): streep(pt)
    elif soort == 'ijs':                                                     # schots: vlakken ijs tussen lange barsten met zijtakken
        lijnen = [[(-.80, -.52), (-.52, -.26), (-.34, -.20), (-.10, .16), (.08, .28), (.22, .88)], [(-.34, -.20), (-.14, -.52), (-.10, -.92)], [(.08, .28), (.42, .10), (.58, .16), (.92, -.10)], [(.42, .10), (.50, -.30), (.66, -.62)], [(-.34, -.20), (-.52, .22), (-.60, .72)]]
        if p is ME: lijnen = [[(u * .9 - .1, v * .8 - .30) for u, v in l_] for l_ in lijnen[:4]]
        vl_ = (V < -.55 * U - .30 + .1 * np.sin(U * 9)) ; k1 = q & (U > -.30 + .1 * np.sin(V * 5)) & (U < .42 + (.10 - V) * .33) & (V < .10 + .3 * U) & (V > -.9); s.img[k1] = np.where(s.img == DO, VL, LI)[k1]; k2 = q & (U < -.28) & (V > .9 * U + .52); s.img[k2] = VL; k3 = q & (U > .14) & (V > .24); s.img[k3] = DO
        for l_ in lijnen: streep(l_)
        s.img[bn & (np.abs((U + V * .35) + .62) < .035) & (V > -.4) & (V < .2)] = RA
    elif soort == 'sinter':                                                  # afgezette laagjes: elk trapje heeft een lichte lip en een schaduw eronder
        for e, dx, dy, n1 in ((.80, -.05, -.05, 5), (.55, -.12, -.12, 4), (.27, -.20, -.20, 3)):
            dy = dy - (.62 if p is ME else 0); hk = np.arctan2(V - dy, U - dx); fk = np.hypot(U - dx, V - dy) / (1 + .07 * np.sin(hk * n1 + seed + e * 9) + .05 * np.sin(hk * (n1 + 4) + e * 5)); i_ = (fk < e) & bn; lip = i_ & (~np.roll(i_, -1, 0)); lb = i_ & ~np.roll(i_, 1, 0); s.img[i_ & (g > .30 - (.8 - e) * .7)] = LI
            s.img[lb] = LI; s.img[lip] = RA; ond = np.roll(i_, 1, 0) & ~i_ & bn; s.img[ond] = NA; o2 = np.roll(i_, 2, 0) & ~i_ & ~ond & bn & (U > -.2); s.img[o2] = DO
    else:                                                                   # maansteen: kuilen van verschillende grootte in groepjes
        kr = [(-.66, -.18, .15), (-.46, .22, .085), (-.78, .16, .06), (.60, -.38, .12), (.76, -.10, .06), (.50, .48, .17), (.72, .36, .07), (-.22, .70, .075), (-.24, -.66, .09)] if p is FOE else [(-.52, -.44, .12), (-.30, -.62, .06), (.30, -.62, .13), (.54, -.44, .06), (0, -.76, .05)]
        for u, v, w in kr:
            e = np.sqrt((U - u) ** 2 + ((V - v) * .92) ** 2) / w; h_ = (-(U - u) * .5 - (V - v) * .85) / w; s.img[(e < 1.22) & (h_ < .15) & bn] = RA; s.img[(e < 1) & bn] = np.where(h_ > .28, NA, np.where(h_ > -.35, DO, VL))[(e < 1) & bn]
        if p is FOE: streep([(.18, -.86), (.24, -.66), (.36, -.58), (.40, -.40)])
    s.img[q & (((f > .955) & (V < .15)) | ~np.roll(q, -1, 0))] = RA; s.img[q & ~np.roll(q, -1, 1) & (V > 0)] = VL
    s.img[zij & (d == 1)] = np.where(U < -.5, Z1, np.where(U < .5, Z2, Z3))[zij & (d == 1)]
    return f


def rotsblok(s, x, y, w, h, c, sch, seed=0):
    """hoekig rotsblok met drie vlakken: bovenvlak, voorkant links, zijkant rechts. c = (glans, boven, voor, zij, donker, contact)"""
    r = np.random.default_rng(seed); j = lambda q: r.uniform(-q, q); kn = x + w * (.22 + j(.10)); yk = y - h * (.56 + j(.06)); l0, l1 = (x - w, y - h * .50), (x - w * .92, y - .5); t0, t1 = (x - w * (.52 + j(.1)), y - h * (.92 + j(.05))), (x + w * .40, y - h); r0, r1 = (x + w, y - h * (.62 + j(.05))), (x + w * .94, y - h * .10); v0 = (kn - w * .04, y + .4)
    s.img[(ovaal(x + w * .5, y + .3, w * 1.2, max(h * .16, 1.2)) < 1) & (yy >= y - 1)] = sch; al = vlak([l0, t0, t1, r0, r1, v0, l1]); zk = vlak([(kn, yk), r0, r1, v0]) & al; bo = vlak([l0, t0, t1, r0, (kn, yk)]) & al
    s.img[al] = c[2]; s.img[zk] = c[3]; s.img[bo] = c[1]; dk = zk & (yy > y - h * .24) ; s.img[dk] = c[4]; ra = bo & ~np.roll(bo, -1, 0); s.img[ra & (xx < kn)] = c[0]; lk = al & ~zk & ~bo & ~np.roll(al, 1, 1); s.img[lk] = c[1];
    s.img[np.roll(al, 1, 0) & ~al & (yy >= y)] = c[5]; return al


# ---------------------------------------------------------------- Cueva Club, versie 2
def discobol(bx, by, R, fr, n, delen=False):
    """zilveren bol van spiegeltjes die om zijn as draait, van iets onderaf gezien: de voegen buigen als meridianen en breedtecirkels mee.
    Geeft masker en code: 0-4 zilver van glans naar diep, 5-9 gekleurde glinstering"""
    u, v = (dx_(bx) + .5) / R, (yy - by + .5) / R; e = u * u + v * v; m = e < 1; nz = np.sqrt(np.clip(1 - e, 0, 1)); k = np.radians(24)
    Y, Z = v * np.cos(k) + nz * np.sin(k), nz * np.cos(k) - v * np.sin(k); lat = np.arcsin(np.clip(Y, -1, 1)); lon = np.arctan2(u, Z)
    ri = np.floor(lat / np.radians(17.) + .5).astype(int); per = np.where(np.abs(ri) >= 4, 6, np.where(np.abs(ri) == 3, 12, 18)); q = lon / (2 * np.pi) * per + (3 * fr / n) * per / 18.; ko = np.floor(q).astype(int)
    la_, lo_ = np.radians(17.) * ri, ((ko + .5) - (3 * fr / n) * per / 18.) / per * 2 * np.pi; Xc, Yc, Zc = np.cos(la_) * np.sin(lo_), np.sin(la_), np.cos(la_) * np.cos(lo_)
    li = -.50 * Xc - .58 * (Yc * np.cos(k) - Zc * np.sin(k)) + .58 * (Yc * np.sin(k) + Zc * np.cos(k)); c = np.where(li > .88, 0, np.where(li > .50, 1, np.where(li > .16, 2, np.where(li > -.16, 3, 4))))
    wissel = (ko + ri) % 3; c = np.where((wissel == 0) & (c > 0) & (c < 4), c - 1, c); c = np.where((wissel == 1) & (c == 0), 1, c); c = np.where((wissel == 1) & (c == 4) & (li > -.62), 3, c)
    kl = (ko + 2 * ri) % 3 == 0; c = np.where(kl & (li > .10) & (li < .97), 5 + (ri + 20) % 5, c)
    vo = (ri != np.roll(ri, 1, 0)) | (np.where(ri == np.roll(ri, 1, 1), ko, 0) != np.where(ri == np.roll(ri, 1, 1), np.roll(ko, 1, 1), 0)); breed = np.cos(np.arcsin(np.clip(u, -1, 1))); vo &= (e < .93)
    if delen: return m, c, ri, ko, li, vo
    c = np.where(vo, np.where(li > .50, 2, np.where(li > .16, 3, 4)), c); return m, c


def discogrot_2():
    s, K = start('discogrot_2', [(0, (22, 14, 44)), (30, (30, 20, 62)), (47, (40, 30, 84)), (48, (62, 50, 116)), (62, (74, 62, 134)), (86, (84, 72, 148)), (111, (66, 54, 126))], (44, 34, 90))
    dk = K((80, 66, 134), (50, 38, 96), (28, 18, 56)); D0, D1, CT = range(dk, dk + 3)
    k3 = lambda a, b, c: K(a, b, c)
    hu = [k3((156, 236, 158), (74, 172, 112), (50, 112, 110)), k3((150, 236, 232), (56, 162, 182), (50, 100, 150)), k3((162, 188, 255), (84, 108, 222), (68, 72, 172)),
          k3((226, 180, 255), (154, 92, 218), (108, 66, 172)), k3((255, 170, 232), (214, 76, 182), (142, 48, 142)), k3((255, 188, 160), (226, 88, 98), (148, 48, 100)), k3((255, 236, 160), (222, 164, 80), (150, 96, 88))]
    # elke steunbeer vangt een eigen kleur licht; de spleten en de voet blijven donkerpaars
    def zet(m, t, h, dof=0):
        for a in (1, 2):                                                    # wat erachter ligt zakt weg in de schaduw
            q = (np.roll(m, a, 1)) & ~m & (s.img > 0); s.img[q] = np.where(s.img == D1, CT, D1)[q]
        t = np.clip(t + dof, 0, 5); tapijt(s, m, t, [h, h + 1, h + 2, D0, D1, CT])
    s.img[yy < 54] = CT
    m, t = massa([(84, -4), (188, -4), (186, 30), (190, 54), (82, 54), (88, 26)], 7, 13, 2, breuk=.5, draai=.1, barst=0); tapijt(s, m, t, [D0, D0, D1, D1, CT, CT])
    zet(*massa([(120, -5), (150, -5), (147, 5), (152, 14), (153, 24), (149, 36), (150, 45), (152, 58), (112, 58), (117, 47), (121, 38), (115, 26), (114, 16), (119, 7)], 29, 11, barst=0), hu[3])
    zet(*massa([(28, -5), (68, -5), (66, 20), (70, 40), (72, 55), (28, 55), (32, 30)], 12, 13, breuk=.7, barst=0), hu[1])
    zet(*massa([(192, -5), (230, -5), (228, 24), (233, 55), (194, 55), (198, 30)], 14, 13, breuk=.7, barst=0), hu[5])
    zet(*massa([(227, -5), (264, -5), (262, 20), (266, 55), (222, 56), (229, 42), (224, 26), (230, 12)], 27, 12, barst=0), hu[6])
    zet(*massa([(2, -5), (32, -5), (35, 12), (30, 26), (34, 42), (41, 56), (-1, 56), (4, 40), (1, 24), (5, 10)], 18, 13, barst=1), hu[0])
    zet(*massa([(66, -5), (107, -5), (103, 12), (106, 26), (102, 40), (108, 55), (60, 56), (66, 38), (62, 18)], 23, 12, barst=1), hu[2])
    zet(*massa([(160, -5), (198, -5), (201, 16), (196, 30), (201, 44), (208, 56), (155, 55), (161, 40), (157, 18)], 26, 13, barst=1), hu[4])
    welk = np.where(xx < 36, 0, np.where(xx < 66, 1, np.where(xx < 110, 2, np.where(xx < 152, 3, np.where(xx < 192, 4, np.where(xx < 226, 5, 6)))))); h3 = np.array(hu)[welk]; kaart = [h3, h3 + 1, h3 + 2, np.full((H, W), D0), np.full((H, W), D1), np.full((H, W), CT)]
    # gewelf met druipstenen
    gw = np.round(top([(0, 8), (22, 6), (44, 9), (70, 5), (100, 4), (133, 3), (166, 5), (196, 8), (222, 6), (242, 9)])); m = yy < gw; s.img[m] = L; s.img[m & ~np.roll(m, -2, 0)] = CT; s.img[m & ~np.roll(m, -1, 0)] = D1
    for x, h, b in ((37, 13, 2.8), (46, 22, 4.2), (53, 10, 2.4), (72, 9, 2.2), (103, 15, 3.4), (164, 12, 2.8), (199, 21, 4.2), (207, 12, 2.8)):
        m, t = kegel(x, int(gw[x]) - 2, h, b, True, 0, x, .05); om = np.roll(m, 1, 1) & ~m & (yy > gw[None]); s.img[om] = CT; tapijt(s, m, t, kaart)
    # lampjesslinger: peertjes aan een draad
    la = K((255, 246, 190), (244, 160, 196)); s.kring(la, 2, 32)
    for x0, x1, y0, y1, d in ((2, 46, 21, 19, 5), (46, 103, 19, 15, 6), (163, 199, 15, 18, 5), (199, 258, 18, 21, 6)):
        X = np.arange(x0, x1); f = (X - x0) / (x1 - x0); Y = np.round(y0 + (y1 - y0) * f + d * 4 * f * (1 - f)).astype(int); s.img[Y, X % W] = CT; n = (x1 - x0) // 10
        for q in range(n):
            k = int((q + .5) * (x1 - x0) / n); x, y = X[k] % W, Y[k]
            if x > 252: continue
            s.img[y + 1:y + 5, x - 1:x + 3] = CT; s.img[y + 2:y + 4, x:x + 2] = la + q % 2; s.img[y + 1, [x - 1, x + 2]] = s.img[y + 1, [x - 2, x + 3]]
    # vloer
    rd = [(40, 80), (47, 69), (62, 64), (82, 60), (106, 60), (126, 57), (170, 57), (236, 60), (247, 72), (246, 87), (232, 97), (206, 104), (168, 107), (136, 104), (112, 99), (86, 97), (62, 95), (46, 89)]; rn = vlak(boog(rd + rd[:1], 8))
    dik = np.roll(rn, -3, 0) | np.roll(rn, -2, 0) | rn; ring = (np.roll(rn, 2, 1) | np.roll(rn, -2, 1) | np.roll(rn, 2, 0) | np.roll(rn, -2, 0) | rn)
    sr = K((170, 154, 222), (126, 110, 186), (104, 88, 164)); s.img[ring & ~rn] = sr + 2; s.img[ring & ~rn & ~np.roll(ring, 1, 0)] = sr + 1; s.img[np.roll(ring, 1, 0) & ~ring] = D1; s.img[np.roll(ring, 2, 0) & ~ring & ~np.roll(ring, 1, 0)] = D0
    vl = K((224, 96, 128), (158, 74, 176), (92, 80, 190), (74, 150, 150)); hl = K((255, 168, 176), (206, 132, 224), (146, 138, 238), (138, 214, 196)); s.kring(vl, 4, 40); s.kring(hl, 4, 40)
    dp = np.maximum(yy - 4., 8); z = 600. / dp; X = (xx - 122) / dp * 5.2 + 40; rij, kol = np.floor(z).astype(int), np.floor(X).astype(int); fx, fz = X - kol, z - rij
    aan = (rij + kol) % 2 == 0; fase = (rij + kol) // 2 % 4; bl = fz > .80; bl |= fz > 1 - 1.3 * 600 / dp ** 2; li_ = fx < 6.2 / dp; re = fx > 1 - 7. / dp; vo = fz < 700 / dp ** 2 * 1.0
    fl = np.where(aan, vl + fase, D1); fl = np.where(bl | li_, np.where(aan, hl + fase, D0), fl); fl = np.where(re | vo, CT, fl); fl = np.where(rn & ~heel(rn & (yy < 66) & (fl != CT) & ~np.isin(fl, (D0, D1)), 16) & (yy < 66) & ~np.isin(fl, (D0, D1)), CT, fl); s.img[rn] = fl[rn]
    binnen = rn & ~np.roll(rn, 3, 0); s.img[binnen] = CT; s.img[rn & ~np.roll(rn, 2, 0)] = D1
    ts = [sr, sr, sr + 1, sr + 2, D0, D1]
    # voet van de wand: scherpe onderrand op de vloer, en achter het podium een donkere richel
    vt = 55 + np.round(1.2 * np.sin(xx * .11) + .7 * np.sin(xx * .27 + 1)); s.img[(yy >= vt) & (yy < vt + 2) & ~ring] = CT; s.img[(yy >= vt + 2) & (yy < 60) & ~ring & (s.img != L)] = L
    m, t = massa([(140, 58), (144, 52), (150, 48), (159, 45), (174, 46), (187, 44), (203, 46), (214, 47), (221, 52), (228, 58)], 6, 6, 2, barst=0, breuk=1.); m &= yy < 57; tapijt(s, m, t, [D0, D0, D1, D1, CT, CT])
    s.img[ring & (yy >= 48)] = np.where(ring & ~rn, sr + 2, CT)[ring & (yy >= 48)]; s.img[rn] = fl[rn]; s.img[binnen] = CT; s.img[rn & ~np.roll(rn, 2, 0)] = D1; s.img[ring & ~rn & ~np.roll(ring, 1, 0)] = sr + 1
    wand = (s.img > 0) & (yy < 63) & ~ring & (s.img < la); on = np.roll(wand, 1, 0) & ~wand & (yy > 48); s.img[on] = D1; on2 = np.roll(wand, 2, 0) & ~wand & ~on & (yy > 48); s.img[on2] = D0
    # druipstenen in de kleur van de wand
    def groep(x, voet, delen, h):
        s.img[(ovaal(x + 5, voet + .5, 13, 2.4) < 1) & np.isin(s.img, (L, D0, D1))] = D1
        for dx, dy, hg, b in delen:
            m, t = kegel(x + dx, voet + dy, hg, b, False, .03 * np.sign(dx), x + dx, .05); t = np.where(m & ~np.roll(m, -1, 1), 5, t); tapijt(s, m, t, [h, h + 1, h + 2, D0, D1, CT])
    groep(30, 65, [(6, -1, 11, 3.2), (-5, 0, 9, 3), (0, 1, 21, 4.6)], hu[1])
    # schijnwerper op een driepoot: een ronde lamp met lens
    s.img[(ovaal(14, 93, 11, 2.2) < 1)] = D1
    for a, y in ((-8, 92), (8, 92), (1, 94)):
        for k in (0, 1): s.img[lijn([(13 + k, 82), (13 + a + k, y)])] = CT if k else sr + 1
    m, u, tt = lijf([(5, 71), (17, 79)], (5.4, 6.2, 6.4), 20); s.img[(np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m] = CT; s.img[m] = np.where(u < -.62, sr + 1, np.where(u < -.22, sr, np.where(u < .15, sr + 1, np.where(u < .55, sr + 2, D0))))[m]
    k_ = m & (np.abs(tt - .30) < .06); s.img[k_] = D1; ax, ay = dx_(19.5) * .83 + (yy - 80.5) * .55, -dx_(19.5) * .55 + (yy - 80.5) * .83; e = (ax / 3) ** 2 + (ay / 6.4) ** 2; s.img[e < 1.35] = CT; s.img[e < 1] = vl + 1; s.img[(e < .5)] = hl + 1
    # vloer: groepjes barsten, keien en lichtvlekken van de bol
    for x, y, v_ in ((226, 108, 0), (18, 104, 1), (30, 101, 0), (3, 63, 2)):
        l_ = lijn([(x + a, y + b) for a, b in ([(0, 0), (5, 1), (8, 3), (13, 3)], [(0, 2), (4, 1), (7, 2), (10, 0)], [(0, 0), (3, 1), (8, 1)])[v_]]) & (s.img == L); s.img[np.roll(l_, 1, 0) & (s.img == L)] = sr + 2; s.img[l_] = D1
    for q in ((48, 62, 5, 7), (243, 109, 9, 11), (228, 110, 5, 6)): rotsblok(s, *q, (sr, sr + 1, sr + 2, D0, D1, CT), D1, q[0])
    # draaiende discobol aan een stang
    zi = K((255, 255, 255), (208, 214, 238), (150, 156, 202)); gk = K((255, 112, 196), (92, 222, 255), (255, 222, 84), (118, 240, 140), (255, 150, 92)); BX, BY, R = 132, 27, 18.5; schoon = s.img.copy()
    schoon[:9, 130:134] = CT; schoon[:9, 131] = zi + 2; schoon[:9, 132] = D0; q = (np.abs(dx_(131.5)) < 5) & (yy >= 7) & (yy < 10); schoon[q] = CT; schoon[q & (yy == 8) & (np.abs(dx_(131.5)) < 4)] = zi + 1
    beelden = []
    for fr in range(6):
        b = schoon.copy(); m, c = discobol(BX, BY, R, fr, 6); om = (np.roll(m, 1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m; b[om] = CT
        for q, k in enumerate((zi, zi + 1, zi + 2, D0, D1, gk, gk + 1, gk + 2, gk + 3, gk + 4)): b[m & (c == q)] = k
        beelden.append(b)
    s.img = beelden[0]
    for p_, sd in ((FOE, 9), (ME, 12)): podium3(s, p_, 'podium', (sr, sr + 1, sr + 2, sr + 2, D0, sr + 1, sr + 2, D0, D1, CT), sd, 7)
    s.img[:2][(s.img[:2] >= sr) & (s.img[:2] < sr + 3)] = L
    for x in range(0, W, 8):                                               # achter de platformrand ligt de voet van de wand in de schaduw
        q = s.img[48:56, x:x + 8]
        if ((q >= sr) & (q < sr + 3)).any(): q[(q >= hu[0]) & (q < hu[6] + 3)] = D0
    for b in beelden: b[48:] = s.img[48:]
    dn = [D0, D1, CT]; s.paletten = [[*range(hu[0], hu[0] + 9)] + dn + [la, la + 1], [*range(hu[4], hu[4] + 9)] + dn + [la, la + 1], [*range(hu[3], hu[3] + 3), *range(zi, zi + 3), *range(gk, gk + 5)] + dn, [*range(vl, vl + 4), *range(hl, hl + 4), *range(sr, sr + 3)] + dn]
    s.film((112, 8, 40, 40), [np.where((xx >= 112) & (xx < 152) & (yy >= 8) & (yy < 48), b, s.img) for b in beelden], 12)
    s.delen = dict(schoon=schoon, hu=hu, welk=welk, zi=zi, gk=gk, vl=vl, hl=hl, sr=sr, la=la, dn=dn, rn=rn, bol=(BX, BY, R))                    # voor versie 3
    return s


def ster(b, x, y, a, wit, zij):
    """glinsterkruis met armen van a pixels: wit hart, zachtere punten"""
    for k in range(-a, a + 1):
        c = wit if abs(k) <= a * .6 else zij; b[y + k, x] = c; b[y, x + k] = c
    if a > 2: b[y - 1:y + 2, x - 1:x + 2] = np.where(b[y - 1:y + 2, x - 1:x + 2] == wit, wit, zij)


def discogrot_3():
    """zelfde zaal als versie 2; alleen het licht is anders: een bol die flitst, lichtvlekken die over wand en vloer schuiven, en alle lampen sneller"""
    s = discogrot_2(); s.naam = 'discogrot_3'; q = s.delen; schoon, hu, welk, zi, gk, vl, hl, sr, la, (D0, D1, CT), (BX, BY, R) = (q[k] for k in ('schoon', 'hu', 'welk', 'zi', 'gk', 'vl', 'hl', 'sr', 'la', 'dn', 'bol')); N = 5; T = 7
    s.kringen = []; s.films = []; s.kring(la, 2, 14); s.kring(vl, 4, 18); s.kring(hl, 4, 18); s.kring(gk, 5, 7)
    los = lambda *a: np.random.default_rng([int(v) + 40 for v in a]).random()
    # de bol: elk spiegeltje is of donker, of fel. Welke wit flitsen verschilt per beeld, de gekleurde verspringen via de kring van gk
    e_ = ((dx_(BX) + .5) / R) ** 2 + ((yy - BY + .5) / R) ** 2
    glans = [(124, 18), (141, 30), (131, 13), (121, 31), (137, 36)]; bol = []
    for fr in range(N):
        b = schoon.copy(); m, c, ri, ko, li, vo = discobol(BX, BY, R, fr, N, True); om = (np.roll(m, 1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m; b[om] = CT
        for r_, k_ in {(int(a), int(z)) for a, z in zip(ri[m], ko[m])}:
            f = m & (ri == r_) & (ko == k_); l_ = float(li[f].mean()); per = 3 if abs(r_) < 3 else 2 if abs(r_) == 3 else 1; vast, flits = los(r_, k_ % per, 5), los(r_, k_, fr)
            if flits < .10 + .22 * np.clip(l_, 0, 1): k = zi
            elif vast < .42: k = gk + (r_ * 2 + k_ % per * 3 + 20) % 5 if l_ > -.45 or flits > .6 else D0
            elif vast < .66: k = zi + (1 if l_ > .45 else 2) if l_ > -.05 else D1
            else: k = D0 if l_ > .30 else D1
            if (f & ~vo & (e_ < .90)).sum() < 6: k = zi + 2 if l_ > .55 else D0 if l_ > .1 else D1                    # de smalle spiegeltjes op de rand blijven rustig: zo houdt de bol zijn ronding
            b[f] = k
        b[m & vo] = CT; b[m & (e_ > .93)] = CT
        for d, a in ((0, 4), (1, 2), (4, 1)): x, y = glans[(fr - d) % N]; ster(b, x, y, a, zi, zi + 1)
        bol.append(b)
    # lichtvlekken van de bol: rijen gelijke spiegelvlekjes. Op de wand schuiven ze naar rechts, op de vloer ervoor naar links, want de bol draait
    basis = s.img.copy(); sn = np.s_[8:48, 112:152]; vrij = (basis != 0) & (yy < 56); hue = np.array(hu)[welk]; dans = ((basis == L) | (basis >= vl) & (basis < hl + 4) | np.isin(basis, (D0, D1, CT))) & (yy >= 56); schijf_ = schijf(FOE) < 1.12
    def vlek(b, x, y, a, h, i, vloer):
        u, v = (dx_(x + .5) - (0 if vloer else .45 * (yy - y))) / a, (yy - y + .5) / h; e = np.abs(u) ** 3.6 + np.abs(v) ** 3.6; kern = e < 1; rand = (np.abs(u * a / (a + 1)) ** 3.6 + np.abs(v * h / (h + 1)) ** 3.6 < 1) & ~kern
        if vloer: b[kern & dans] = hl + i; b[rand & dans & (basis != CT)] = vl + i
        else:
            b[kern & vrij] = la + i % 2
            for van, naar in ((hue + 1, hue), (hue + 2, hue + 1), (D0, hue + 1), (D1, hue + 2)): w = rand & vrij & (basis == van); b[w] = np.broadcast_to(naar, (H, W))[w]
    banen = ((0, 110, 44, 35, 2.6, 2.1, False), (14, 110, 52, 35, 2.6, 2.1, False), (196, 256, 12, 35, 2.6, 2.1, False), (204, 256, 44, 35, 2.6, 2.1, False), (20, 126, 84, 35, 4.4, 1.7, True))
    M = 5; licht = []
    for fr in range(M):
        b = basis.copy()
        for x0, x1, y, stap, a, h, vloer in banen:
            for k in range(-1, int((x1 - x0) / stap) + 2):
                g = (k + (1 - fr / M if vloer else fr / M)) * stap; r = min(g, x1 - x0 - g) / (a + 2)
                if r > .35: vlek(b, x0 + round(g), y, a * min(r, 1), h * min(1, .5 + r / 2), k % 4, vloer)
        licht.append(b)
    s.img = licht[0].copy(); s.img[sn] = bol[0][sn]
    s.film((112, 8, 40, 40), [np.where((xx >= 112) & (xx < 152) & (yy >= 8) & (yy < 48), b, s.img) for b in bol], T)
    for x, y, br, ho in ((0, 40, 112, 16), (192, 8, 64, 8), (192, 40, 64, 16), (0, 64, 128, 32)): s.film((x, y, br, ho), [np.where((xx >= x) & (xx < x + br) & (yy >= y) & (yy < y + ho), b, s.img) for b in licht], T + 1)
    return s


# ---------------------------------------------------------------- Mirror Cave, versie 2
def ijsgrot_2():
    s, K = start('ijsgrot_2', [(0, (16, 26, 82)), (14, (70, 128, 200)), (34, (150, 212, 244)), (50, (226, 249, 255)), (52, (206, 243, 254)), (72, (160, 220, 246)), (96, (106, 180, 230)), (111, (78, 146, 212))], (118, 158, 206))
    ij = K((250, 255, 255), (206, 240, 253), (152, 212, 246), (102, 168, 228), (66, 118, 196), (40, 70, 148)); W0, W1, W2, W3, W4, W5 = range(ij, ij + 6); IJ = [W0, W1, W2, W3, W4, W5]; CT = K((22, 32, 90))
    fr = K((232, 250, 255), (178, 224, 247), (120, 182, 232)); F0, F1, F2 = fr, fr + 1, fr + 2; VD = K((92, 156, 220))
    sn = K((234, 243, 251), (202, 219, 241), (160, 186, 226)); S0, S1, S2 = range(sn, sn + 3); PX, PV = 112, 52
    # de verre zaal: achterwand met richels, een lichte doorgang, een vloer die naar voren loopt en ijszuilen in twee rijen
    s.img[(yy < PV) & (np.abs(dx_(PX)) < 44)] = F2
    for y0, d_ in ((21, 3.0), (30, -2.4), (39, 2.0)):
        yl = np.round(y0 + d_ * np.sin(xx * .06 + y0) + .8 * np.sin(xx * .31)); s.img[(yy == yl) & (np.abs(dx_(PX)) < 44)] = F1; s.img[(yy == yl + 1) & (np.abs(dx_(PX)) < 44) & (np.sin(xx * .17 + y0) > -.4)] = VD
    for x0, w in ((99, 5), (126, 5)): s.img[(yy > 12) & (yy < 46) & (np.abs(dx_(x0 + 1.5 * np.sin(yy * .2))) < w * (.6 + .4 * np.sin(yy * .13 + x0)))] = VD                                  # diepe plooien
    dg_ = vlak([(106, 46), (106, 38), (108, 33), (112, 31), (116, 33), (119, 38), (119, 46)]); s.img[np.roll(dg_, 1, 1) | np.roll(dg_, -1, 1) | np.roll(dg_, -1, 0)] = VD; s.img[dg_] = F0; s.img[dg_ & (xx > 115)] = F1
    vl_ = (yy >= 45) & (yy < PV) & (np.abs(dx_(PX)) < 44); s.img[vl_] = F1; s.img[vl_ & (yy == 45)] = F0; pad = vl_ & (np.abs(dx_(PX)) < 6 + (yy - 45) * 2.2); s.img[pad] = F0
    for x, bo, on, a, sd in ((101, 6, 46, 2.6, 2), (125, 6, 46, 2.6, 6), (89, 5, 49, 4.6, 3), (137, 5, 49, 4.8, 5)):
        y = np.arange(H); w = a * (.72 + .8 * np.exp(-np.clip(y - bo - 8, 0, 99) / 6.) + .7 * np.exp(-np.clip(on - y, 0, 99) / 4.)) + .35 * np.sin(y * .6 + sd); u = dx_(x + .7 * np.sin(yy / 9. + sd)) / w[:, None]; m = (np.abs(u) < 1) & (yy >= bo) & (yy <= on)
        sc = (yy > on) & (yy <= on + 1) & (np.abs(dx_(x + a)) < a * 2.2); s.img[sc] = F2; t = np.where(u < -.55, F1, np.where(u < -.05, F0, np.where(u < .45, F2, VD))); s.img[m] = t[m]
        pass
    for x, h, b in ((95, 15, 2.6), (113, 11, 2.2), (118, 17, 2.6), (131, 10, 2)):
        m, t = kegel(x, 12, h, b, True, 0, x, .04); tapijt(s, m, t, [F0, F0, F1, F2, VD, VD])
    # wanden: zware ijsmassa's
    boven_ = yy < 46; hk = np.arctan2(yy - 46., dx_(PX) + .01); hk = np.where(boven_, hk, np.where(dx_(PX) < 0, -np.pi - (yy - 46) / 34., (yy - 46) / 34.)); rad = np.where(boven_, np.hypot(dx_(PX), (yy - 46) * 1.12), np.abs(dx_(PX)))
    kn_ = [-4.4, -3.55, -3.02, -2.62, -2.20, -1.74, -1.30, -.88, -.42, 1.4, 1.5]; dik_ = [8, 9.5, 7, 10.5, 7.5, 9, 7, 10, 7.5, 7.5]; stuk = np.clip(np.searchsorted(kn_, hk + .05 * np.sin(rad * .8), 'right') - 1, 0, 9); bin_ = 33.5 + 1.8 * np.sin(hk * 3 + 1) + 1.1 * np.sin(hk * 7.3); buit = bin_ + np.array(dik_)[stuk]
    buiten, open_ = (rad < buit) & (yy < 72), (rad < bin_) & (yy < 72); muur = np.zeros((H, W), bool); tm = np.full((H, W), 9)
    def ijs(*a, **k):
        m, t = massa(*a, **k); m &= ~buiten & (yy < PV); q = np.roll(m, 1, 1) & ~m & muur; s.img[q] = W5; tm[q] = 4; tapijt(s, m, t, IJ); muur[m] = True; tm[m] = t[m]
    ijs([(20, -4), (210, -4), (206, 20), (212, 58), (16, 58), (24, 24)], 5, 14, 3, barst=0, draai=-.1)
    ijs([(196, -5), (232, -5), (230, 18), (236, 36), (238, 58), (190, 58), (198, 34), (192, 16)], 8, 13, barst=1)
    ijs([(24, -5), (62, -5), (58, 16), (64, 32), (70, 44), (72, 58), (22, 58), (30, 38), (24, 18)], 19, 13, barst=1)
    ijs([(150, -5), (184, -5), (188, 14), (184, 28), (192, 44), (196, 58), (148, 58), (156, 42), (152, 24), (144, 10)], 31, 12, barst=1)
    ijs([(-28, -5), (28, -5), (24, 14), (30, 30), (28, 44), (34, 58), (-26, 58), (-18, 40), (-24, 16)], 44, 13, barst=1)
    # poort: een ijsboog van ongelijke brokken; elk brok heeft een lichte bovenkant, een voorvlak en een donkere binnenkant
    dg = buiten & ~open_ & (yy < PV); q_ = (rad - bin_) / (buit - bin_); li = -.62 * np.cos(hk) - .70 * np.sin(hk); jt = np.array([0, .2, -.15, .1, -.2, .15, 0, -.25, .1, -.1])[stuk]
    basis = np.where(li + jt > .55, 0, np.where(li + jt > .05, 1, np.where(li + jt > -.45, 2, 3))); ta = np.where(q_ > .74, basis, np.where(q_ > .30 + .08 * np.sin(hk * 6), np.minimum(basis + 1, 4), np.minimum(basis + 2, 4)))
    s.img[dg] = np.array([W1, W2, W3, W4, W4])[ta][dg]; boven2 = np.abs(np.sin(hk)) > .62; nd = dg & np.where(boven2 & boven_, stuk != np.roll(stuk, 1, 1), stuk != np.roll(stuk, -1, 0)); s.img[np.roll(nd, 1, 1) & dg & boven2] = W1; s.img[np.roll(nd, 1, 0) & dg & ~boven2] = W1; s.img[nd] = W5
    om = (np.roll(buiten, -1, 0) | np.roll(buiten, 1, 1) | np.roll(buiten, -1, 1)) & ~buiten & (yy < PV); s.img[om] = np.where(dx_(PX) < 0, W3, W5)[om]; s.img[dg & ~np.roll(buiten, 1, 0) & boven2] = W0; s.img[dg & (np.roll(open_, -1, 0) | np.roll(open_, 1, 1) | np.roll(open_, -1, 1))] = W4
    tm[dg] = np.clip(ta, 1, 4)[dg]
    # gewelf met pegels in groepjes
    pl = np.round(top([(0, 5), (24, 3), (52, 5), (84, 3), (112, 2), (140, 3), (172, 5), (204, 3), (232, 6)])); s.img[yy < pl] = CT; s.img[yy == pl] = W5
    for x, h, b in ((27, 24, 4.2), (34, 13, 2.6), (20, 11, 2.4), (62, 17, 3.4), (69, 9, 2), (150, 11, 2.4), (143, 7, 1.8), (187, 25, 4.4), (195, 13, 2.8), (180, 9, 2), (233, 19, 3.6), (240, 10, 2.2)):
        m, t = kegel(x, int(pl[x]) - 1, h, b, True, 0, x, .05); om = np.roll(m, 1, 1) & ~m; s.img[om & (yy > pl)] = W5; tapijt(s, m, t, [W0, W0, W1, W2, W3, W4]); tm[m] = 0; tm[om] = 4
    # spiegelvloer: het hele beeld erboven op zijn kop, in donkerder tinten; dunne lijntjes vallen weg, massa's en pegels blijven
    def modus(a, n):
        for _ in range(n): tel = np.stack([sum(np.roll(np.roll(a == q, u, 0), w, 1).astype(int) for u in (-1, 0, 1) for w in (-1, 0, 1)) + .5 * (a == q) for q in range(int(a.max()) + 1)]); a = tel.argmax(0)
        return a
    t3 = np.where(tm == 0, 0, np.where(tm <= 1, 1, np.where(tm <= 3, 2, 3))); t3 = np.where((tm == 9) | (yy < pl + 1), 3, t3); t3 = modus(t3, 2); peg = tm == 0; t3 = np.where(peg & (heel(peg, 25)), 0, np.where((t3 == 0), 1, t3))
    for _ in range(3):
        los = np.zeros((H, W), bool)
        for c in range(4): k_ = (t3 == c) & (yy < PV); los |= k_ & ~heel(k_, 60 if c else 12)
        bu = np.stack([sum(np.roll(np.roll((t3 == c) & ~los & (yy < PV), u, 0), w, 1).astype(int) for u in range(-4, 5) for w in range(-4, 5)) for c in range(4)]).argmax(0); t3 = np.where(los, bu, t3)
    zaal = np.where(np.isin(s.img, (F0,)), 0, np.where(s.img == F1, 1, np.where(s.img == F2, 2, 3))); zaal = modus(zaal, 2)
    k4 = K((78, 138, 208), (54, 104, 182)); sp = np.array([W2, W3, k4, k4 + 1]); SZ = np.array([F1, F2, sp[0], sp[1]])
    for y in range(PV, H):
        b = int(PV - 1 - (y - PV) * .88); s.img[y] = np.where(open_[b], SZ[zaal[b]], sp[t3[b]])
    # rijprand waar de wand het ijs raakt
    s.img[(yy == PV) & ~open_] = S1; s.img[(yy == PV) & open_] = F0; s.img[(yy == PV + 1) & ~open_ & (np.sin(xx * .21) > -.3)] = W2
    # glans: een soort, korte liggende lichtstreepjes in groepjes, klein achteraan en groter vooraan
    gl = K((255, 255, 255), (214, 243, 254), (166, 216, 244), (214, 243, 254)); s.kring(gl, 4, 28)
    for k, (x, y) in enumerate([(100, 57), (92, 67), (50, 64), (104, 78), (34, 83), (136, 90), (72, 93), (202, 92), (246, 86), (120, 103), (6, 97)]):
        n = 1 + (y > 62) + (y > 80)
        for a, b, w in ((0, 0, 3 + 2 * n), (3 + n, 2, 2 + 2 * n), (-2 - n, 3 + (n > 1), 1 + 2 * n)): s.img[y + b, np.arange(x + a - w, x + a + w + 1) % W] = gl + (k + abs(b)) % 4
    # sneeuwvloer met een dikke rand
    v = np.round(top([(0, 74), (14, 70), (28, 63), (40, 57), (52, 53), (62, 50), (72, 48), (128, 48), (150, 50), (180, 57), (214, 64), (236, 74)])); v2 = np.round(top([(0, 125), (120, 125), (150, 118), (174, 109), (200, 106), (226, 102), (240, 105), (250, 113)]))
    vl_ = (yy >= PV - 1) & (yy < v) | (yy >= v2); dk_ = np.zeros((H, W), bool)
    for q, c in ((5, W4), (4, S2), (3, S2), (2, S2), (1, S1)): w = (yy == v + q - 1) & (v > PV) & (q <= v - PV + 1); s.img[w] = c
    s.img[vl_] = S0; s.img[vl_ & (yy >= v - 1) & (yy < 100) | (yy == v2)] = W0; g2 = np.round(1.2 * np.sin(xx * .21) + .8 * np.sin(xx * .47 + 2)); s.img[vl_ & (yy < PV + 1 + g2) & (yy < 60)] = S1
    for x, y, w in ((8, 63, 9), (20, 60, 5), (216, 58, 8), (236, 66, 9), (190, 110, 8), (238, 110, 6)):          # sneeuwduintjes: een zachte schaduw onder een lichte kam
        X = np.arange(x - w, x + w + 1); Y = np.round(y - 1.6 * np.cos((X - x) / w * 1.5)).astype(int)
        for a, b in zip(X % W, Y):
            if b + 1 < H and s.img[b, a] == S0: s.img[b, a] = W0; s.img[b + 1, a] = S1 if s.img[b + 1, a] == S0 else s.img[b + 1, a]
    blok = [W0, W1, W2, W3, W4, W5]
    for q in ((11, 61, 8, 11), (24, 63, 5, 7), (37, 55, 5, 6), (228, 110, 9, 11), (211, 111, 5, 6)): rotsblok(s, *q, (W0, W1, W2, W3, W4, W4), S2, int(q[0]))
    pf = K((218, 238, 250))
    for p_, sd in ((FOE, 21), (ME, 24)): podium3(s, p_, 'ijs', (W0, S0, pf, S1, W3, W1, W2, W3, W4, W5), sd, 7)
    s.spiegel = (0, 72, 78, 7)
    # af en toe valt een druppel van een pegel en maakt een kring op het ijs
    beelden = [s.img]
    for k in range(1, 9):
        b = s.img.copy()
        if k == 1: b[27:29, 97:99] = W0; b[29, 97:99] = W3
        elif k < 5: y = (0, 0, 33, 43, 55)[k]; b[y:y + 3, 97:99] = W0; b[y + 3, 97:99] = W3; b[y - 1, 97] = W1
        else:
            w, h, c = ((3, 1, W0), (6, 2, W0), (9, 3, W1), (12, 4, F1))[k - 5]; q = ovaal(97.5, 67.5, w + .5, h + .3); e = (q < 1) & (ovaal(97.5, 67.5, w - 1, max(h - .8, .3)) >= 1); b[e] = c; b[e & (yy > 67)] = W3 if k < 7 else W2
            if k == 5: b[63:66, 97:99] = W0; b[64, [95, 100]] = W0
        beelden.append(b)
    s.film((80, 24, 32, 48), beelden, 7, wacht=200, fase=60)
    return s


# ---------------------------------------------------------------- Geyser Grotto, versie 2
def stoompluim(img, x, voet, h, br, fr, n, slots, st):
    """stoom op beeld fr van n. Onderaan een smalle, gerafelde, doorschijnende straal; daarboven ronde bollen van ongelijke maat die links en rechts
    uitwaaieren, groter worden, loslaten en als plukken oplossen. Elke bol schuift in n beelden naar de plek van zijn opvolger. st = vier tinten van licht naar schaduw"""
    o = img.copy(); al = np.zeros((H, W), bool); per = 12
    for y in range(int(voet - h * .34), int(voet) + 1):
        d = voet - y; fz = (d - fr / n * per) * 2 * np.pi / per; c = x + .8 * np.sin(fz); w = 1.2 + d * br * .011
        for X in range(int(x - 6), int(x + 7)):
            u = (X - c) / w
            if abs(u) > 1 + .35 * np.sin(fz * 2 + X * 2.1): continue
            if np.sin(fz + 1.4 * X) > .72 and d > 2: continue                    # rafels en gaten: de achtergrond schijnt erdoor
            o[y, X % W] = st + 1 if u < .15 else st + 2; al[y, X % W] = True
    vorm = ((.00, -.62, .98, 1.0), (.13, -.95, .46, 1.4), (.22, .06, .56, 1.5), (.45, .72, .84, 1.05), (.58, 1.05, .44, 1.5), (.80, -.10, .62, 1.3))      # (plek in de rij, kant, maat, hoe snel hij oplost)
    b = []
    for k in range(slots):
        for a, kant, maat, kr in vorm:
            p = (k + a + fr / n) / slots
            if p >= 1: p -= 1
            q = np.clip((p - .55) / .45, 0, 1); rr = br * maat * (.23 + .41 * p ** .8) * np.sqrt(max(1 - q * kr, 0)); b.append((p, x + br * kant * (.10 + 1.04 * p ** 1.1) + br * .10 * np.sin(p * 7), voet - h * .22 - (h * .78 - br * .3) * p ** .92, rr))
    for p, X, Y, rr in sorted(b, reverse=True):
        if rr < 1.1: continue
        X, Y, rr = round(X), round(Y), round(rr - .3) + .45                             # hele pixels: dan is elke bol echt rond
        u, v = dx_(X) / rr, (yy - Y) / rr; e = u * u + v * v; m = e < 1; li = -.50 * u - .62 * v + .46 * np.sqrt(np.clip(1 - e, 0, 1)) - .10 * p
        t = np.where(li > .56, 0, np.where(li > .16, 1, np.where(li > -.26, 2, 3))); o[m] = st + t[m]; al |= m
    los = al & ~heel(al, 5); o[los] = img[los]; return o


def bel(img, x, y, r, fase, c):
    """rode bel op het water rond (x, y): opkomen, bol staan, knappen, kring. c = (glans, licht, midden, donker, rand)"""
    o = img.copy(); g = lambda w, h, dy=0.: ovaal(x, y + dy, w, h) < 1
    if fase in (1, 2, 3, 4):
        w = (0, .42, .72, 1., 1.06)[fase] * r; h = (0, .34, .78, 1.1, 1.22)[fase] * r; k = ((np.abs(dx_(x) / w) ** 2.4 + np.abs((yy - y) / h) ** 2.4 < 1) & (yy < y)) | g(w, max(w * .36, 1.1)); u, v = dx_(x) / w, (yy - y) / h; li = -.62 * u - .58 * v + .30 * np.sqrt(np.clip(1 - u * u - v * v, 0, 1)) - .10
        o[g(w + 1.6, w * .36 + 1.4) & ~k] = c[4]; o[k] = np.where(li > .42, c[1], np.where(li > -.12, c[2], c[3]))[k]; o[k & rand(k) & (li < -.1)] = c[4]; o[k & rand(k) & (li > .2)] = c[1]
        if fase > 1: o[int(y - h * .62):int(y - h * .62) + (2 if fase > 2 else 1), int(x - w * .45):int(x - w * .45) + 2] = c[0]
    elif fase == 5:                                                        # knappen: een open krans met druppels
        k = g(r * 1.05, r * .42) & ~g(r * .62, r * .2); o[g(r * 1.05, r * .42)] = c[4]; o[k] = np.where(yy < y, c[2], c[1])[k]
        for a, b in ((-1., -.9), (-.45, -1.35), (.2, -1.1), (.85, -.95)): X, Y = int(x + a * r), int(y + b * r); o[Y:Y + 2, X] = c[1]; o[Y, X] = c[0]
        for a in (-.7, 0, .7): X = int(x + a * r); o[int(y - r * .62):int(y - r * .1), X] = c[2]
    elif fase in (6, 7):
        w = r * (1.25 if fase == 6 else 1.5); q = g(w, w * .40) & ~g(w - 1.3, w * .40 - .9); o[q] = (c[1] if fase == 6 else c[2]); o[q & (yy > y)] = c[3] if fase == 6 else c[2]
        if fase == 7: o[q & (np.abs(dx_(x)) < w * .35)] = img[q & (np.abs(dx_(x)) < w * .35)]
    return o


def lagunegrot_2():
    s, K = start('lagunegrot_2', [(0, (74, 32, 52)), (16, (128, 56, 66)), (34, (214, 122, 104)), (47, (255, 196, 158)), (48, (248, 150, 124)), (58, (232, 106, 98)), (84, (212, 76, 82)), (111, (170, 48, 70))], (124, 34, 62))
    ro = K((255, 206, 164), (226, 152, 124), (186, 108, 94), (142, 76, 80), (98, 48, 64), (56, 26, 46)); RO = list(range(ro, ro + 6)); pl = K((214, 164, 142), (182, 128, 116)); PL1, PL2 = pl, pl + 1
    ve = K((240, 162, 134), (218, 134, 114)); V = [ve, ve, ve + 1, ro + 2, ro + 3, ro + 3]; KR = K((116, 34, 66))
    # de verte: zuilen en wanden in de gloed, elk met een eigen voet in het water
    m, t = massa([(64, -4), (196, -4), (190, 18), (178, 12), (160, 20), (146, 14), (134, 24), (120, 17), (104, 22), (92, 13), (76, 20)], 3, 9, -2, barst=0, kop=False); tapijt(s, m, np.maximum(t, 3), V)
    for pts, sd in (([(56, -4), (92, -4), (86, 14), (84, 30), (90, 44), (97, 50), (92, 53), (54, 53)], 4), ([(150, -4), (186, -4), (178, 12), (176, 28), (184, 42), (194, 51), (188, 54), (144, 52), (154, 42), (158, 20)], 9), ([(102, -4), (120, -4), (114, 10), (113, 30), (119, 44), (124, 50), (98, 50), (104, 38), (107, 16)], 12)):
        m, t = massa(pts, sd, 11, 2, barst=0, breuk=.7); tapijt(s, m, t, V); q = np.roll(m, 1, 0) & ~m & (yy > 46); s.img[q] = ro + 3; q = np.roll(m, 2, 0) & ~m & ~q & (yy > 46); s.img[q] = ve + 1
    # rotswanden links en rechts, zwaar en dichtbij: samen een massa over de naad heen
    for pts, sd in (([(20, -4), (58, -4), (52, 12), (55, 26), (50, 40), (56, 54), (18, 58)], 21), ([(186, -4), (226, -4), (232, 58), (192, 56), (198, 42), (192, 28), (196, 12)], 29), ([(216, -4), (290, -4), (284, 14), (289, 30), (284, 44), (292, 64), (214, 62), (221, 44), (215, 28), (221, 12)], 33)):
        m, t = massa(pts, sd, 13, 3, barst=1, draai=.30 if sd == 33 else .16 if sd == 29 else 0); q = np.roll(m, 1, 1) & ~m & np.isin(s.img, RO); s.img[q] = ro + 5; q = (np.roll(m, -1, 1) | np.roll(m, -2, 1)) & ~m & np.isin(s.img, RO); s.img[q] = ro + 4; tapijt(s, m, np.clip(t + (t < 1), 0, 5), RO)
        q = np.roll(m, 1, 0) & ~m & (yy > 48); s.img[q] = ro + 5; q2 = (np.roll(m, 2, 0) | np.roll(m, 3, 0)) & ~m & ~q & (yy > 48); s.img[q2] = KR
    gw = np.round(top([(0, 12), (18, 9), (40, 7), (64, 5), (96, 4), (126, 3), (156, 4), (186, 6), (214, 9), (238, 11)])); m = yy < gw; s.img[m] = ro + 5; s.img[yy == gw] = ro + 4
    for x, h, b in ((8, 14, 3.4), (16, 8, 2.2), (60, 18, 3.8), (68, 9, 2.2), (92, 11, 2.6), (166, 12, 2.8), (190, 18, 3.8), (198, 9, 2.2), (232, 14, 3.4), (240, 8, 2)):
        m, t = kegel(x, int(gw[x]) - 1, h, b, True, 0, x, .05); q = np.roll(m, 1, 1) & ~m & (yy > gw); s.img[q] = ro + 5; tapijt(s, m, t, RO[1:] + [ro + 5])
    # plateaus met grillige rand, zoals op de kaart
    def plateau(pts, hoog, sd):
        v = vlak(pts); mu = np.logical_or.reduce([np.roll(v, k, 0) for k in range(1, hoog + 1)]) & ~v; m, t = massa(pts, sd, 7, 1.5, m=mu, kop=False, barst=0)
        for k, c in ((2, KR), (1, ro + 5)): q = np.roll(m | v, k, 0) & ~m & ~v; s.img[q] = c
        tapijt(s, m, np.clip(t, 1, 4), RO); s.img[v] = PL1; r_ = v & rand(v); s.img[r_] = ro; s.img[np.roll(v, 1, 0) & m & ~v] = ro + 2; return v
    def krater(x, y, w):
        for a, b, c in ((0, 0, ro + 3), (-.4, -.5, ro), (.2, .3, ro + 2), (0, -.2, ro + 5)): q = ovaal(x + a, y + b, w * (1 if c == ro + 3 else .92 if c != ro + 5 else .55), 2.3 * (1 if c == ro + 3 else .85 if c != ro + 5 else .5)) < 1; s.img[q] = c
    plateau([(98, 54), (101, 51), (108, 51), (112, 48), (132, 48), (136, 50), (146, 50), (150, 53), (142, 56), (134, 56), (130, 58), (112, 58), (108, 56), (101, 56)], 5, 43)
    plateau([(34, 59), (38, 56), (46, 56), (50, 53), (68, 53), (72, 56), (82, 57), (84, 60), (76, 63), (68, 63), (63, 66), (46, 66), (42, 63), (35, 62)], 10, 47)
    plateau([(-30, 78), (-26, 74), (-14, 74), (-10, 71), (10, 71), (14, 74), (24, 75), (27, 79), (18, 83), (10, 83), (5, 86), (-16, 86), (-20, 83), (-28, 82)], 12, 52)
    GEI = [(126, 52, 4.6), (59, 59, 4), (8, 77, 4.4)]
    for q in GEI: krater(*q)
    for x, y, w, h, sd in ((108, 56, 6, 8, 3), (75, 61, 6, 8, 6), (46, 62, 8, 11, 9), (239, 82, 9, 13, 12), (19, 81, 6, 8, 15)):      # rotsblokken: rond en gelaagd zoals de wand
        s.img[(ovaal(x + w * .5, y + .5, w * 1.1, 1.8) < 1) & np.isin(s.img, (PL1, ro)) & (yy >= y - 1)] = PL2
        m = vlak(boog([(x - w, y), (x - w * .98, y - h * .45), (x - w * .6, y - h * .92), (x + w * .1, y - h), (x + w * .72, y - h * .74), (x + w, y - h * .25), (x + w * .96, y)], 4)) & (yy <= y); u = dx_(x) / w; v = (y - yy) / h; q = u - .35 * v + .05 * np.sin(yy * 1.1 + sd)
        t = np.where(q < -.62, ro + 1, np.where(q < .10, ro + 2, np.where(q < .52, ro + 3, ro + 4))); t = np.where((v > .66 - .12 * u) & (u < .45), ro + 1, t); ri_ = np.round((y - yy) - h * .42 - 1.2 * u * u) == 0; t = np.where(ri_ & (u > -.8) & (u < .5), ro + 4, t); t = np.where(np.roll(ri_, 1, 0) & (u > -.8) & (u < .2), ro + 1, t); s.img[m] = t[m]
        s.img[m & ~np.roll(m, 1, 0) & (u < .3)] = ro; s.img[np.roll(m, 1, 0) & ~m & (yy > y - 1)] = ro + 4
    for x, y, a, b_, sd in ((70, 82, 7, 2, 1), (127, 100, 7, 2.4, 4), (218, 103, 12, 3.2, 8), (52, 88, 0, 0, 5)):   # kleine eilandjes
        if not a: continue
        hk = np.linspace(0, 6.28, 13)[:-1]; r = np.random.default_rng(sd); plateau([(x + a * np.cos(h) * r.uniform(.8, 1.1), y + b_ * np.sin(h) * r.uniform(.92, 1.02)) for h in hk + .26], 3, sd)
    vz = K((226, 178, 154))
    for p_, sd in ((FOE, 5), (ME, 8)): podium3(s, p_, 'sinter', (ro, vz, PL1, PL2, ro + 2, ro + 1, ro + 2, ro + 3, ro + 4, KR), sd, 7)
    # golfjes in groepjes: klein achteraan, groter vooraan
    wa = K((255, 178, 154), (244, 138, 122), (232, 108, 102), (244, 138, 122)); s.kring(wa, 4, 30); BB = [(104, 80, 6), (88, 64, 5), (24, 88, 6), (136, 96, 6)]; vrij = np.zeros((H, W), bool)
    for x, y, r in BB: vrij[y:y + 16, x:x + 16] = True
    for k, (x, y) in enumerate(((20, 60), (90, 66), (104, 63), (44, 78), (76, 74), (62, 84), (104, 78), (8, 98), (20, 103), (78, 92), (60, 96), (150, 92), (166, 106), (204, 94), (236, 93), (244, 104), (154, 106), (240, 66), (118, 90))):
        w = 3 if y < 72 else 4 if y < 90 else 5
        for a, b in ((0, 0), (w * 2 + 1, 2), (-w - 1, 3)):
            q = [(0, 1)] + [(j, 0) for j in range(1, w + 1)] + [(w + 1, 1)]
            if all(s.img[y + b + v, (x + a + j) % W] == L and not vrij[y + b + v, (x + a + j) % W] for j, v in q):
                for j, v in q: s.img[y + b + v, (x + a + j) % W] = wa + (k + b) % 4
    # bellen: opkomen, bol staan, knappen, kring; op vier plekken na elkaar
    cb = (ro, ro, wa, wa + 2, KR); cb = K((255, 232, 206), (255, 164, 140), (236, 104, 100), (186, 54, 78)); cb = (cb, cb + 1, cb + 2, cb + 3, KR)
    for n, (x, y, r) in enumerate(BB):
        s.film((x, y, 16, 16), [bel(s.img, x + 7.5, y + 10.5, r * .92, f, cb) for f in range(8)], 11, volgorde=[0, 1, 2, 3, 4, 3, 4, 5, 6, 7], wacht=(50, 90, 70, 110)[n], fase=(0, 60, 110, 170)[n])
    # stoom stijgt op uit de geisers
    st = K((255, 253, 250), (252, 232, 224), (236, 198, 190), (206, 154, 154)); N = 6; vol = s.img.copy()
    bron = [[], [], []]; VK = [(104, 0, 40, 56), (48, 32, 24, 32), (0, 48, 24, 32)]; PL_ = [(124.5, 52, 49, 11.5, 4), (59.5, 59, 27, 7.4, 3), (9.5, 77, 29, 7.8, 3)]
    for q, (vk, (x, v, h, br, sl)) in enumerate(zip(VK, PL_)):
        NN = N if q == 0 else 5
        for f in range(NN):
            o = stoompluim(vol, x, v, h, br, f, NN, sl, st); m = (xx >= vk[0]) & (xx < vk[0] + vk[2]) & (yy >= vk[1]) & (yy < vk[1] + vk[3]); bron[q].append(np.where(m, o, vol))
        m = bron[q][0] != vol; s.img[m] = bron[q][0][m]
    for q, vk in enumerate(VK):
        m = (xx >= vk[0]) & (xx < vk[0] + vk[2]) & (yy >= vk[1]) & (yy < vk[1] + vk[3]); s.film(vk, [np.where(m, o, s.img) for o in bron[q]], 9)
    s.paletten = [[*RO, PL1, PL2, KR, vz, *range(ve, ve + 2)], [*RO, PL1, PL2, KR, vz, *range(wa, wa + 4)], [*RO, *range(st, st + 4), *range(ve, ve + 2), PL1, KR], [*range(cb[0], cb[0] + 4), KR, *range(wa, wa + 4), ro, ro + 2, ro + 4, PL1, PL2]]
    return s


# ---------------------------------------------------------------- The Stargazer, versie 2
def kristal(s, x, y, h, b, scheef, c, sch=None):
    """zeskantig kristal: licht linkervlak, middenvlak, donker rechtervlak en een schuin geslepen punt. c = (glans, licht, midden, donker, diep)"""
    f = np.clip((y - yy) / h, 0, 1.3); u = dx_(x + scheef * (y - yy)) / b; punt = .30; k = np.clip((f - (1 - punt)) / punt, 0, 1); m = (yy <= y) & (f <= 1) & (np.abs(u - .10 * k) < (1 - k) + .12)
    if sch is not None: s.img[(ovaal(x + b * 1.1, y + .3, b * 1.9, 1.5) < 1) & (yy >= y - 1) & ~m] = sch
    t = np.where(u < -.34, 1, np.where(u < .40, 2, 3)); t = np.where((k > 0) & (u < .10 + .2 * (1 - k)), 0, np.where((k > 0), 3, t)); t = np.where(m & ~np.roll(m, -1, 1), 4, t); t = np.where(m & (np.abs(u + .34) < .5 / b) & (k == 0), 0, t); t = np.where((yy == y) & m, 4, t); tapijt(s, m, t, list(c) + [c[-1]])


def kratergrot_2():
    s, K = start('kratergrot_2', [(0, (14, 10, 46)), (30, (22, 16, 64)), (60, (34, 22, 84)), (90, (28, 18, 74)), (111, (18, 12, 54))], (40, 28, 74))
    ro = K((206, 192, 232), (170, 154, 206), (132, 116, 176), (96, 80, 144), (66, 52, 110), (38, 28, 74)); RO = list(range(ro, ro + 6)); PL = K((152, 136, 192))
    ne = K((232, 138, 184), (202, 96, 166), (164, 70, 150), (124, 52, 134), (88, 40, 116), (56, 30, 98)); ga = ne
    # nevel: slierten die met de baan meestromen, van linksonder naar rechtsboven. Elke sliert is aan de bovenkant scherp en loopt naar onderen zacht uit
    as_ = lambda x: 97 - 88 * (x / W) + 6 * np.sin(x * .045); X_ = xx.astype(float); eind = np.clip(np.minimum(X_ + 2, 254 - X_) / 40, 0, 1) ** .8
    kern_ = np.exp(-((X_ - 112) / 34) ** 2) + .55 * np.exp(-((X_ - 40) / 26) ** 2) + .50 * np.exp(-((X_ - 232) / 20) ** 2); dof = 1 - .5 * np.exp(-((X_ - 176) / 34) ** 4)
    wijd = 15 + 5 * np.sin(X_ * .035 + .6); v = (yy - as_(X_)) / wijd                    # v = plaats dwars op de stroom
    lv = (1.0 + .9 * kern_) * np.exp(-np.abs(v / .9) ** 2.4); lv = lv * (1 + .35 * np.sin(v * 7 + 1.2 * np.sin(X_ * .045)))
    for v0, am, fq, fa, lang, l0, st_ in ((-.95, .22, .040, .4, 34, 150, 1.5), (-.62, .20, .052, 2.1, 46, 96, 2.4), (-.34, .16, .046, 3.6, 30, 62, 2.0), (-.12, .20, .057, 5.2, 40, 122, 3.0), (.16, .18, .043, .9, 52, 88, 2.6), (.42, .20, .050, 2.7, 34, 34, 2.4), (.50, .16, .061, 4.4, 30, 134, 2.0), (.82, .22, .038, 5.9, 40, 74, 1.7), (-.40, .14, .05, 1.5, 44, 206, 2.0), (.10, .16, .06, 3.1, 50, 196, 2.0), (.45, .14, .05, 4.4, 40, 184, 1.6), (-.10, .18, .05, 0., 26, 26, 2.4), (.95, .2, .05, 2., 26, 110, 1.4)):
        g = np.clip(1 - ((X_ - l0) / lang) ** 2, 0, 1) ** .7; d = (v - v0 - am * np.sin(X_ * fq + fa)) * wijd; dik = .5 + 1.0 * g      # sliert: dun aan de einden, dik in het midden
        lv = np.maximum(lv, (1.0 + 1.35 * st_ * (.6 + .4 * kern_)) * g ** .6 * np.where(d < 0, np.exp(-(d / dik) ** 2), np.exp(-(d / (dik * 1.9)) ** 2)))
    lv = np.clip(lv * eind * dof, 0, 5.4)
    for _ in range(3): lv = np.minimum(lv, np.minimum.reduce([np.roll(lv, a, k) for a in (-1, 1) for k in (0, 1)]) + 1.4)
    ti = np.where(lv < .55, 9, np.clip(6 - np.round(lv), 0, 5)).astype(int)
    wolk = ti < 9; ti9 = np.where(wolk, ti, 6)
    for _ in range(2): ti9 = np.stack([sum(np.roll(np.roll(ti9 == c, u, 0), v, 1).astype(int) for u in (-1, 0, 1) for v in (-1, 0, 1)) + .5 * (ti9 == c) for c in range(7)]).argmax(0)
    for _ in range(3):
        los = np.zeros((H, W), bool)
        for c in range(7): los |= (ti9 == c) & ~heel(ti9 == c, 9 if c == 0 else 20)
        bu_ = np.stack([sum(np.roll(np.roll((ti9 == c) & ~los, u, 0), v, 1).astype(int) for u in (-2, -1, 0, 1, 2) for v in (-2, -1, 0, 1, 2)) for c in range(7)]).argmax(0); ti9 = np.where(los, bu_, ti9)
    wolk = ti9 < 6; s.img[wolk] = (ne + ti9)[wolk]
    # sterren
    st = K((255, 255, 255), (176, 226, 255), (112, 156, 236)); s.kring(st, 3, 34); kl = K((150, 160, 224)); ln = K((88, 120, 214), (88, 120, 215), (88, 121, 214), (190, 238, 255)); s.kring(ln, 4, 14)
    def ster(x, y, g, f=0):
        for a, b in ([(0, 0)] + ([(j, 0) for j in (-1, 1)] + [(0, j) for j in (-1, 1)] if g else []) + ([(j, 0) for j in (-2, 2)] + [(0, j) for j in (-2, 2)] if g > 1 else [])): 
            if 0 <= y + b < H: s.img[y + b, (x + a) % W] = st + (0 if g > 1 and abs(a) + abs(b) < 2 else (f + abs(a) + abs(b)) % 3)
    def beeld(pt, lijnen, groot=()):
        for a, b in lijnen:
            (x0, y0), (x1, y1) = pt[a], pt[b]; n = int(max(abs(x1 - x0), abs(y1 - y0)))
            for j in range(4, n - 3): X, Y = int(round(x0 + (x1 - x0) * j / n)), int(round(y0 + (y1 - y0) * j / n)); s.img[Y, X % W] = ln + (j // 3) % 4
        for k, (x, y) in enumerate(pt): ster(x, y, 2 if k in groot else 1, k)
    # Orion in het midden, het Zuiderkruis links, de Schorpioen langs de bovenrand
    beeld([(108, 9), (132, 12), (115, 25), (121, 24), (127, 23), (112, 43), (137, 40), (121, 3)], [(0, 2), (1, 4), (2, 5), (4, 6), (0, 7), (7, 1), (2, 3), (3, 4)], (0, 6))
    beeld([(17, 38), (15, 62), (6, 49), (26, 47)], [(0, 1), (2, 3)], (1,))
    beeld([(92, 5), (83, 8), (90, 14), (72, 11), (60, 12), (50, 9), (40, 4), (30, 3), (23, 7), (27, 12)], [(0, 1), (1, 2), (1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9)], (3,))
    for k, (x, y) in enumerate([(118, 29), (182, 31), (84, 51), (206, 25), (64, 82), (226, 22), (100, 30), (146, 14), (152, 6), (160, 22), (70, 30), (54, 40), (42, 28), (74, 48), (36, 52), (96, 44), (176, 8), (186, 16), (202, 6), (236, 48), (250, 56), (244, 72), (4, 74), (248, 92), (222, 104), (232, 98), (64, 104), (6, 26), (146, 28), (88, 36)]):
        if s.img[y, x] in (L, ne + 5, ne + 4): s.img[y, x] = kl
        if k % 5 == 0 and (s.img[y - 1:y + 2, x - 1:x + 2] == L).sum() > 6: ster(x, y, 1, k)
    # eilanden: rotsklompen met een vlak bovenvlak en daaronder drie duidelijke vlakken die spits toelopen
    def eiland(x, y, w, h, diep, sd):
        rr = np.random.default_rng(sd); j = lambda q: rr.uniform(-q, q); hk = np.arctan2((yy - y) / h, dx_(x) / w); f = np.sqrt(ovaal(x, y, w, h)) / (1 + .035 * np.sin(hk * 3 + sd) + .03 * np.sin(hk * 5 + sd * 2)); v = f < 1; ox = [np.nonzero(v[:, X % W])[0] for X in range(int(x - w - 2), int(x + w + 3))]
        punt = (x + w * j(.12), y + h * .6 + diep); k1, k2 = x - w * (.34 + j(.06)), x + w * (.36 + j(.06)); yo = y + h * .75
        L0, R0 = (x - w * .97, y + 1), (x + w * .97, y + 1); onder_ = vlak([L0, (x - w * .80, y + h + diep * .30), (x - w * .46, y + h + diep * .52), (x - w * .26, y + h * .6 + diep * .86), punt, (x + w * .24, y + h * .6 + diep * .74), (x + w * .52, y + h + diep * .44), (x + w * .82, y + h + diep * .20), R0]) & (yy > y)
        xa = k1 + (punt[0] - w * .10 - k1) * np.clip((yy - yo) / diep, 0, 1) ** .8 + .6 * np.sin(yy * .9 + sd); xb = k2 + (punt[0] + w * .06 - k2) * np.clip((yy - yo) / diep, 0, 1) ** .9 + .6 * np.sin(yy * .8 + sd + 2); X = dx_(x) + x
        t = np.where(X < xa, ro + 1, np.where(X < xb, ro + 2, ro + 4)); rl = y + h + diep * .34 + np.round(1.2 * np.sin(xx * .35 + sd))                               # een richel: onder de lijn springt de rots terug
        if diep > 11: t = np.where((yy == rl) & (np.abs(X - xa) > 1), np.where(X < xb, ro + 4, ro + 5), np.where((yy > rl) & (X >= xa) & (X < xb), ro + 3, t)); t = np.where((yy == rl + 1) & (X < xb - 1) & (X > x - w * .8), np.where(X < xa, ro, ro + 2), t)
        t = np.where(np.abs(X - xa) < .5, ro + 5 if diep > 18 else ro + 4, t); s.img[onder_] = t[onder_]
        s.img[v] = np.where(-(dx_(x) / w * .62 + (yy - y) / h * .74) > .15, ro + 1, PL)[v]; sch = np.roll(v, 1, 0) & ~v & onder_; s.img[sch] = ro + 5; q = np.roll(v, 2, 0) & ~v & onder_ & ~sch; s.img[q] = np.where(X < xb, ro + 3, ro + 5)[q]
        s.img[v & (~np.roll(v, -1, 0) | ~np.roll(v, 1, 0) & (dx_(x) < w * .4))] = ro; return v
    def plaat(x, y, w):
        h = w * .36
        for a, b, g, c in ((0, .8, 1.12, ro), (0, 0, 1.10, ro + 4), (0, .5, .88, ro + 5)): s.img[ovaal(x + a, y + b, w * g, h * g) < 1] = c
        for j in range(-int(w * .5), int(w * .5) + 1): s.img[int(y), int(x) + j] = st + min(abs(j) // 2, 2)
        for j in range(-int(h * .62), int(h * .62) + 1): s.img[int(y) + j, int(x)] = st + min(abs(j), 2)
        s.img[int(y), int(x)] = st
    cr = K((250, 240, 255), (214, 176, 255), (162, 112, 234), (104, 66, 184), (62, 38, 128)); CR = tuple(range(cr, cr + 5))
    eiland(238, 41, 14, 4, 15, 6); plaat(233, 41, 4.5); kristal(s, 243, 42, 13, 2.6, .05, CR, ro + 2); kristal(s, 248, 42, 8, 2, .2, CR, ro + 2)
    eiland(62, 58, 11, 3.2, 13, 9); plaat(62, 58, 4.6)
    eiland(20, 79, 23, 6, 24, 14); plaat(27, 80, 6); kristal(s, 9, 79, 19, 3.6, -.04, CR, ro + 2); kristal(s, 15, 81, 12, 3, .12, CR, ro + 2); kristal(s, 4, 81, 9, 2.4, -.22, CR, ro + 2)
    schoon = s.img.copy(); zweef = []                                       # dit eilandje deint heel rustig op en neer
    eiland(101, 78, 10, 3.2, 14, 21); plaat(101, 78, 4.6); klomp = s.img != schoon
    for d in (0, 1, 2): zweef.append(np.where(np.roll(klomp, d, 0), np.roll(s.img, d, 0), schoon))
    # de rots onder het platform: drie grote brokken met richels, elk met een eigen onderkant
    for pts, sd, dr in (([(116, 70), (160, 70), (158, 88), (152, 97), (146, 100), (139, 95), (130, 93), (122, 86)], 41, 0), ([(192, 70), (239, 70), (236, 82), (229, 90), (222, 92), (214, 101), (205, 104), (196, 98)], 44, .22), ([(144, 70), (208, 70), (210, 84), (203, 91), (199, 99), (189, 102), (183, 109), (177, 111), (171, 105), (161, 102), (157, 95), (148, 90)], 53, .05)):
        m, t = massa(pts, sd, 11, 3, barst=0, draai=dr, breuk=.8, kop=False); q = (np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m & (s.img >= ro) & (s.img < ro + 6); s.img[q] = ro + 5; tapijt(s, m, np.clip(t, 1, 5), RO); s.img[m & ~np.roll(m, 1, 1)] = ro
    voor = s.img.copy()
    for p_, sd in ((FOE, 5), (ME, 9)): podium3(s, p_, 'krater', (ro, ro + 1, PL, ro + 2, ro + 4, ro + 1, ro + 2, ro + 3, ro + 4, ro + 5), sd, 7)
    vk = (xx >= 88) & (xx < 112) & (yy >= 72) & (yy < 104); s.film((88, 72, 24, 32), [np.where(vk & (voor == zweef[0]) & (s.img == voor), b, s.img) for b in zweef], 24, volgorde=[0, 1, 2, 1])
    pod = s.img != voor; q = np.logical_or.reduce([np.roll(pod, k, 0) for k in (1, 2, 3, 4)]) & m & ~pod & (yy > 70) & (s.img != ro + 5); s.img[q] = ro + 4
    plaat(176, 66, 11)
    return s


SCENES = [discogrot, ijsgrot, lagunegrot, kratergrot, discogrot_2, discogrot_3, ijsgrot_2, lagunegrot_2, kratergrot_2]
