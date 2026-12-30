"""Ronde 6, reeks 2, groep droom: Gnometopia (feewereld), Hormiga Fields (krimpwereld), Shroomville (zwammenrijk) en Cloud Concourse (wolken).
Elke vorm is gezet: paddenstoelen als halve bol met stippen in perspectief, bloemen met bladeren die als een molentje over elkaar vallen.
Gebruik: python3 bouw.py droom [scene]"""
import numpy as np
import gevechtsachtergronden as WT
from gevechtsachtergronden import Scene, platform, schijf, heel, wn, BAYER, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, hemel, lijf, rand, omtrek, gelaagd, WEG
from bos import bollen, kruin, stam, pol, PLAT


# ================================================================ gereedschap
def kls(s, dag, av, na):
    """kleurreeks; avond en nacht als lijst, of als (vermenigvuldiging, optelling) van de dag"""
    f = lambda q: q if isinstance(q, list) else [tuple(min(255, max(0, c[i] * q[0][i] + q[1][i])) for i in range(3)) for c in dag]
    return s.k(dag, f(av), f(na))


def PAL(*q):
    """palet uit losse nummers en [eerste, aantal]"""
    return sorted({c for v in q for c in (range(v[0], v[0] + v[1]) if isinstance(v, list) else (v,))})


def RING(s): return [c for r, _ in s.kringen for c in r]


DI = BAYER[yy % 4, xx % 4]


def ell(x, y, a, b): return np.hypot(dx_(x) / a, (yy - y) / b)


def buitenrand(m):
    """binnenste randpixels, zonder diagonale verdikking; aan de boven- en onderkant van het scherm geen rand"""
    bo, on = np.roll(m, 1, 0), np.roll(m, -1, 0); bo[0], on[-1] = m[0], m[-1]
    return m & ~(bo & on & np.roll(m, 1, 1) & np.roll(m, -1, 1))


def steel(b, x0, y0, x1, y1, d0, d1, st, n, bocht=0., voet=0.):
    """steel van (x0, y0) beneden naar (x1, y1) boven, met lichtkant links; st = licht .. contour (n kleuren)"""
    y = np.arange(H); u = np.clip((y0 - y) / max(y0 - y1, 1), 0, 1); c = x0 + (x1 - x0) * u + bocht * np.sin(np.pi * u); hw = (d0 + (d1 - d0) * u) / 2 + voet * (1 - u) ** 3.5
    f = ((xx - c[:, None] + W / 2) % W - W / 2) / hw[:, None]; m = (np.abs(f) <= 1) & (yy >= y1) & (yy <= y0 + 1.2 * np.sqrt(np.clip(1 - f * f, 0, 1)) * (d0 > 5))
    t = np.clip(np.floor((f + 1) / 2 * (n - 1)), 0, n - 2).astype(int); b[m] = (st + t)[m]
    q = m & (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1)); b[q] = st + n - 1; return m, f


def paddo(b, x, voet, hoogte, br, hoed, st, stip, c, seed=1, lam=None, onder_=.20, bol=.62, om=None, scheef=0., stippen=14, maat=.25, ring=True, schaduw=True):
    """paddenstoel. hoed = 4 kleuren (licht .. contour), st = 4 (steel), stip = 2, lam = (licht, donker) van de lamellen. br = halve breedte"""
    hh = br * bol; yb = voet - hoogte + hh; cx = x + scheef; e = max(br * onder_, 1.4); lam = lam or (st + 1, st + 2)
    sb = br * .30; steel(b, x, voet, cx, int(yb), sb * 2.1, sb * 1.5, st, 4, scheef * -.25, sb * .5)
    u = dx_(cx) / br; v = (yb - yy) / hh
    onder = (np.hypot(u / .97, (yy - yb) / e) < 1) & (yy >= yb)                          # onderkant met lamellen die naar de steel lopen
    hoek = np.arctan2((yy - yb + e * .55) / e, u); b[onder] = np.where(np.sin(hoek * br * 1.05) > .1, lam[0], lam[1])[onder]
    b[onder & (np.abs(u) < .36) & (yy < yb + e * .62)] = lam[1]
    kr = onder & (np.abs(u) < .235); f = u / .235; b[kr] = (st + np.clip(np.floor((f + 1) * 1.5), 0, 2).astype(int))[kr]
    d = np.hypot(u, np.maximum(v, 0)); hoed_m = (d < .985) & (yy <= yb + e * .42 * (1 - u * u)) & (v > -.5); nz = np.sqrt(np.clip(1 - d * d, 0, 1))
    l_ = -u * .52 + np.maximum(v, 0) * .62 + nz * .42; t = np.where(l_ > .74, 0, np.where(l_ > .22, 1, 2)); b[hoed_m] = (hoed + t)[hoed_m]
    r = np.random.default_rng(seed); gezet = []
    for _ in range(900):                                                                   # stippen liggen op de bol: naar de rand toe worden ze smal
        a, h = r.uniform(-1.45, 1.45), r.uniform(.12, 1.35); p = np.array([np.sin(a) * np.cos(h), np.sin(h), np.cos(a) * np.cos(h)]); q = maat * r.uniform(.62, 1.15)
        if any(np.arccos(np.clip(p @ o, -1, 1)) < q + w + .13 for o, w in gezet): continue
        gezet.append((p, q)); m = hoed_m & (u * p[0] + np.maximum(v, 0) * p[1] + nz * p[2] > np.cos(q))
        if m.sum() > 2: b[m] = np.where((t == 2) & schaduw, stip + 1, stip)[m]
        if len(gezet) >= stippen: break
    al = hoed_m | onder; q = buitenrand(hoed_m) & (~np.roll(hoed_m, 1, 1) | ~np.roll(hoed_m, -1, 1) | ~np.roll(hoed_m, 1, 0)); om = om or hoed + 3; b[q] = om
    q = hoed_m & ~np.roll(hoed_m, -1, 0); b[q] = om; q = onder & ~hoed_m & ~np.roll(al, -1, 0) & (np.abs(u) > .3); b[q] = st + 3
    if ring and br > 13:                                                                    # manchet om de steel
        y_ = yb + e + (voet - yb - e) * .26; q = np.hypot(dx_(cx - scheef * .2) / (sb * 1.35), (yy - y_) / (sb * .55 + .6)) < 1; b[q & (yy >= y_ - 1)] = st + 1; b[q & (yy >= y_ - 1) & (dx_(cx) > sb * .3)] = st + 2; b[q & (yy < y_ - 1) & (yy > y_ - 2.2)] = st
        q2 = q & ~np.roll(q, -1, 0); b[q2] = st + 3
    return al


def bloem(b, x, y, r_, c, hart, om=None, n=8, kantel=.94, draai=.2, onderkant=None):
    """bloem van de kaart: ronde bladen die als een molentje over elkaar liggen. c = 4 (licht .. contour), hart = 3 kleuren"""
    dx, dy = dx_(x) / r_, (yy - y) / r_ / kantel; best = np.full((H, W), -9.); idn = np.full((H, W), -1); ton = np.zeros((H, W), int); ho = np.arctan2(dy, dx)
    for k in range(n):
        a = draai + 2 * np.pi * k / n; ca, sa = np.cos(a), np.sin(a); la, dw = dx * ca + dy * sa, -dx * sa + dy * ca
        m = np.hypot((la - .60) / .40, dw / .365) < 1; m |= (la > 0) & (la < .6) & (np.abs(dw) < .365 * la / .6)
        z = (ho - a + np.pi) % (2 * np.pi) - np.pi; k_ = m & (-z > best)                      # wie het verst met de klok mee ligt, ligt bovenop
        px, py = dx - ca * .60, dy - sa * .60; l_ = -px * .62 - py * .78
        t = np.where(l_ > .10, 0, np.where(l_ > -.13, 1, 2)); t = np.where((la < .42) & (np.abs(dw) < .10), 2, t)
        best = np.where(k_, -z, best); idn = np.where(k_, k, idn); ton = np.where(k_, t, ton)
    m = idn >= 0; b[m] = (c + ton)[m]
    naad = m & ((idn != np.roll(idn, 1, 1)) | (idn != np.roll(idn, 1, 0))) ; buit = buitenrand(m); om = om or c + 3; b[naad | buit] = om
    q = np.hypot(dx, dy); h_ = q < .27; b[h_] = hart + 1; b[h_ & (dx + dy < -.10)] = hart; b[(q >= .27) & (q < .27 + 1.15 / r_)] = om
    return m


def bladeren(b, x, y, l, c, hoeken, br=.30):
    """bladeren aan een steel: (hoek, zij) ; c = 4 kleuren"""
    for h, f in hoeken:
        l_ = l * f; p = np.array(boog([(x, y), (x + np.cos(h) * l_ * .5, y + np.sin(h) * l_ * .5 - l_ * .10), (x + np.cos(h) * l_, y + np.sin(h) * l_)], 14)); best = np.full((H, W), 9.); zij = np.zeros((H, W))
        for i, (a, q) in enumerate(p):
            u = i / (len(p) - 1); r_ = l_ * br * np.sin(np.pi * u ** .8) ** .8 + .4; dx, dy = dx_(a), yy - q; d = np.hypot(dx, dy) / r_; k = d < best; best = np.where(k, d, best); zij = np.where(k, dy + dx * .15, zij)
        m = best < 1; b[m] = np.where(zij < 0, c, c + 1)[m]; b[buitenrand(m) & (zij > 0)] = c + 2
        for a, q in p[2:-2]: b[int(round(q)), int(round(a)) % W] = c + 2


STRUIK = (("....abbb.....", "..aaabbab....", ".aabbabbbcb..", "aabbbbcabbcc.", "abbabbbbcbbcc", "bbcbbcbbbccdc", "bccbcccbccdcd", ".dccdccdcddd."),
          ("...abb...", ".aabbab..", "aabbabbc.", "abbbcbbcc", "bcbbccbcd", ".dccdcdd."))


def struik(b, x, y, soort, c, sch, bes=None):
    """rond struikje van de kaart met bloemetjes; x = midden, y = voet"""
    v = STRUIK[soort]; h, w_ = len(v), len(v[0]); b[(ell(x + 2, y, w_ * .62, 1.9) < 1)] = sch
    for j, q in enumerate(v):
        for i, k in enumerate(q):
            if k != '.': b[y - h + 1 + j, (x - w_ // 2 + i) % W] = c + 'abcd'.index(k)
    if bes is not None:
        for i, j in (((3, 2), (8, 3), (5, 5), (10, 5), (1, 4)), ((2, 2), (5, 1), (5, 4)))[soort]: b[y - h + 1 + j, (x - w_ // 2 + i) % W] = bes


def zon(s, avond, nacht, c, maan=None, gloed=True):
    """zon 's avonds en maan 's nachts in bestaande kleuren c (kern) en c + 1 (gloed, kraters); altijd achter het landschap"""
    q = s.img.copy(); vr = (q == L) & (yy < HOR); a, n = q.copy(), q.copy(); g, m = c if isinstance(c, tuple) else (c, c + 1)
    x, y, r_ = avond; d = np.hypot(dx_(x), yy - y); a[vr & (d < r_ + 2.5)] = m if gloed else L; a[vr & (d < r_)] = g; x, y, r_ = nacht; d = np.hypot(dx_(x), yy - y); n[vr & (d < r_)] = g
    for u, v, k in ((-.3, -.2, .28), (.35, .3, .24), (.1, -.6, .16)): n[vr & (d < r_) & (np.hypot(dx_(x + u * r_), yy - y - v * r_) < k * r_)] = (maan or c + 1) if not isinstance(c, tuple) else maan
    s.anders = {1: a, 2: n}


def gras(b, x, y, h, c, n=9, wijd=.72):
    """pol hoog gras van de kaart: een waaier van brede sprieten, punt licht, voet donker. c = 3 kleuren (+ contour)"""
    for k in sorted(range(n), key=lambda k: abs(k - (n - 1) / 2), reverse=True):
        u = k / (n - 1) * 2 - 1; l_ = h * (1 - .38 * abs(u) ** 1.5)
        for i in range(int(l_ * 2)):
            f = i / (l_ * 2); X, Y = x + u * h * .16 + u * h * wijd * f ** 1.5, y - l_ * f; d = 1.15 * (1 - f) ** .6 + .25
            for a in range(int(np.floor(X - d)), int(np.ceil(X + d)) + 1):
                if abs(a - X) <= d and 0 <= int(round(Y)) < H: b[int(round(Y)), a % W] = c + (0 if f > .60 or f > .3 and a < X - .2 and u < .4 else 1 if f > .22 else 2)


def halm(b, pts, br, c, om=None, nerf=True):
    """grasspriet als een lint: linkerhelft licht (c), rechterhelft c + 1, nerf en schaduwrand c + 2. br = halve breedte langs de lengte"""
    m, u, t = lijf(pts, br, 16); b[m] = np.where(u < .05, c, c + 1)[m]
    if nerf: b[m & (np.abs(u - .05) < .5 / np.interp(t, np.linspace(0, 1, len(br)), br).clip(1))] = c + 2
    r_ = m & ~np.roll(m, -1, 1); b[r_] = c + 2 if om is None else om
    if om is not None: b[m & ~np.roll(m, 1, 1)] = om
    return m


def paddo_onder(b, x, voet, y0, a, e, hh, sb0, sb1, hoed, st, seed, scheef=0., stippen=9, maat=.3, lam=34):
    """paddenstoel van onderaf gezien: je kijkt tegen de lamellen aan. (x + scheef, y0) = midden van de hoed, a x e = onderkant, hh = hoogte van de bol"""
    cx = x + scheef; u = dx_(cx) / a; v = (y0 - yy) / hh; d = np.hypot(u, np.maximum(v, 0)); m = (d < 1) & (yy <= y0); o = np.hypot(u, (yy - y0) / e); on = o < 1
    nz = np.sqrt(np.clip(1 - d * d, 0, 1)); l_ = -u * .60 + np.maximum(v, 0) * .55 + nz * .30; b[m] = (hoed + np.where(l_ > .58, 0, np.where(l_ > .05, 1, 2)))[m]; r = np.random.default_rng(seed); gezet = []
    for _ in range(900):
        h_, w_ = r.uniform(-1.3, 1.3), r.uniform(.35, 1.4); p = np.array([np.sin(h_) * np.cos(w_), np.sin(w_), np.cos(h_) * np.cos(w_)]); q = maat * r.uniform(.6, 1.1)
        if any(np.arccos(np.clip(p @ k, -1, 1)) < q + z + .14 for k, z in gezet): continue
        gezet.append((p, q)); k = m & (u * p[0] + np.maximum(v, 0) * p[1] + nz * p[2] > np.cos(q)); b[k] = np.where(l_ > .05, st, st + 1)[k]
        if len(gezet) >= stippen: break
    b[buitenrand(m)] = hoed + 3
    hoek = np.arctan2((yy - y0 + e * .12) / e, u); g_ = np.sin(hoek * lam); b[on] = np.where(g_ > np.where(o < .5, .55, -.1), st + 1, st + 2)[on]          # lamellen lopen naar de steel
    b[on & (o > .90)] = hoed + 1; b[on & (o > .90) & (yy > y0) & (u > 0)] = hoed + 2; b[on & (o < .34)] = st + 2; b[on & ~np.roll(on, -1, 0)] = hoed + 3
    steel(b, x, voet, cx, int(y0), sb0 * 2, sb1 * 2, st, 4, scheef * -.15, sb0 * .35); k = np.hypot(dx_(cx) / sb1, (yy - y0) / (sb1 * .5)) < 1; b[k & (yy < y0 + 1)] = st + 2
    k = np.abs(dx_(cx)) < sb1; b[k & (yy >= y0) & (yy < y0 + e * .55) & (b >= st) & (b < st + 3)] = st + 2


def druppel(b, x, y, r_, c, hang=False, fonkel=None):
    """dauwdruppel: donkere rand, lichte binnenboog rechtsonder (het licht valt erdoorheen), glans linksboven. c = 5 kleuren: glans, licht, water, diep, rand"""
    dx, dy = dx_(x) / r_, (yy - y) / r_; k = np.where(dy < 0, 1 - .55 * np.clip(-dy - .1, 0, 1.6) ** 1.3 / 1.0, 1) if hang else 1.
    d = np.hypot(dx / np.maximum(k, .08), np.where(dy < 0, dy * (.62 if hang else 1.08), dy * (1 if hang else 1.12))); m = d < 1
    b[m] = c + 2; b[m & (np.hypot(dx - .30, dy - .34) > .98)] = c + 3; b[m & (np.hypot(dx - .10, dy - .12) > .62) & (dx + dy > .45) & (d < .86)] = c if fonkel is None else c + 2; b[buitenrand(m)] = c + 4
    if fonkel is not None: q = m & (d < .84) & (d > .62) & (dx + dy > .25); b[q] = (fonkel + (np.floor((np.arctan2(dy, dx) + 1.2) * r_ / 3.2) % 4).astype(int))[q]
    b[np.hypot(dx + .38, (dy + .38) * 1.1) < .24] = c; b[m & (np.hypot(dx + .02, dy + .62) < .11)] = c
    return m


def kei(b, x, y, w_, h, c):
    """kei van de kaart: gladde kop in het licht, vlak voorkant, schuine schaduwkant. c = 4 kleuren"""
    v = vlak([(x - w_, y - h * .30), (x - w_ * .82, y - h * .62), (x - w_ * .35, y - h * .95), (x + w_ * .12, y - h), (x + w_ * .62, y - h * .70), (x + w_ * .95, y - h * .28), (x + w_ * .86, y - .6), (x + w_ * .45, y + .6), (x - w_ * .3, y + .8), (x - w_ * .88, y - .8)])
    b[v] = c + 1; b[vlak([(x - w_ * .82, y - h * .62), (x - w_ * .35, y - h * .95), (x + w_ * .12, y - h), (x + w_ * .05, y - h * .55), (x - w_ * .5, y - h * .38)]) & v] = c
    b[vlak([(x + w_ * .12, y - h), (x + w_ * .62, y - h * .70), (x + w_ * .95, y - h * .28), (x + w_ * .86, y), (x + w_ * .30, y + 1), (x + w_ * .05, y - h * .55)]) & v] = c + 2; b[buitenrand(v)] = c + 3
    return v


def kringel(s, m, licht_, tempo, seed, n=60, y0=0, lengte=(5, 9), kleur=None, vloer=None):
    """golfjes in water: gebogen lijntjes die twee beeldlijnen op en neer gaan, om en om in tegenfase; het vlak zelf staat stil.
    licht_ = kleurnummer van het golfje, vloer = kleurnummer van het water"""
    r = np.random.default_rng(seed); u, a_ = [s.kleur[vloer][t] for t in range(3)], [s.kleur[licht_][t] for t in range(3)]
    a = s.k(*[[a_[t], u[t], u[t], u[t]] for t in range(3)]); b = s.k(*[[u[t], a_[t]] for t in range(3)]); s.kring(a, 4, tempo); s.kring(b, 2, tempo); k = 0
    for _ in range(4000):
        y = int(r.integers(max(y0, 1), H - 4)); x = int(r.integers(0, W)); l_ = int(r.integers(*lengte) * (.7 + .6 * (y - 48) / 60)); X = np.arange(x - 1, x + l_ + 1) % W
        if not (s.img[y - 1:y + 4, X] == vloer).all() or not m[y - 1:y + 4, X].all(): continue
        f = k % 2; k += 1
        for i in range(l_):
            Y = y + (i < l_ * .25 or i >= l_ * .75); q = (x + i) % W; s.img[Y, q] = a + 2 * f; s.img[Y + 1, q] = b; s.img[Y + 2, q] = a + 2 - 2 * f
        if k >= n: break
    return a, b


# ================================================================ 1. Gnometopia: sprookjesbos met reuzenbloemen, een vijver en een kronkelpad
def feewereld():
    s = Scene('feewereld'); s.zacht = True; s.schaduw = [(214, 158, 214), (186, 96, 148), (62, 44, 112)]
    s.helling = [(0, (128, 168, 246), (92, 66, 162), (14, 14, 60)), (20, (190, 194, 252), (206, 108, 172), (40, 36, 110)), (40, (250, 220, 240), (255, 186, 146), (104, 82, 160)), (47, (255, 236, 232), (255, 222, 160), (134, 104, 172)),
                 (48, (252, 224, 244), (255, 196, 186), (120, 94, 164)), (74, (248, 212, 238), (240, 162, 180), (98, 76, 150)), (111, (238, 188, 226), (206, 116, 162), (72, 54, 122))]
    s.img[:] = L; b = s.img
    AV, NA = ((.96, .72, .70), (14, 0, 10)), ((.44, .42, .58), (0, 4, 30))
    kr = kls(s, [(244, 176, 226), (208, 118, 200), (146, 82, 170), (84, 46, 122)], [(250, 148, 172), (200, 88, 154), (128, 56, 136), (66, 30, 96)], [(142, 104, 178), (96, 66, 146), (62, 42, 114), (32, 22, 76)])
    ve = kls(s, [(228, 202, 246), (216, 168, 224)], [(236, 146, 178), (206, 114, 166)], [(82, 68, 140), (68, 52, 122)]); sch = ve + 1
    st = kls(s, [(190, 128, 88), (136, 84, 72), (82, 44, 58)], AV, NA)
    gr = kls(s, [(255, 244, 252)], [(255, 222, 204)], [(152, 126, 192)])
    pa = kls(s, [(255, 248, 226), (246, 232, 202), (222, 192, 180)], [(255, 232, 182), (252, 208, 164), (216, 150, 148)], [(172, 160, 196), (142, 128, 178), (96, 80, 142)])
    wa = kls(s, [(236, 250, 255), (168, 208, 250), (118, 160, 226), (72, 84, 166)], [(255, 224, 200), (214, 146, 192), (160, 104, 176), (92, 56, 134)], [(180, 200, 246), (74, 90, 170), (50, 62, 140), (28, 30, 92)])
    rz = kls(s, [(255, 190, 224), (244, 128, 186), (202, 72, 146), (94, 28, 84)], [(255, 158, 170), (238, 94, 140), (178, 48, 116), (84, 20, 72)], [(236, 160, 226), (182, 96, 186), (120, 54, 144), (44, 20, 72)])
    zl = kls(s, [(255, 216, 196), (252, 166, 146), (224, 106, 116)], AV, [(248, 196, 206), (200, 128, 170), (138, 76, 140)])
    cr = kls(s, [(255, 255, 250), (246, 236, 214), (208, 188, 192), (108, 74, 112)], [(255, 246, 212), (252, 204, 170), (200, 134, 148), (92, 44, 90)], [(232, 232, 252), (180, 172, 214), (122, 110, 168), (46, 32, 86)])
    go = kls(s, [(255, 240, 160), (248, 194, 92)], AV, [(255, 246, 170), (240, 184, 120)])
    gn = kls(s, [(176, 230, 104), (92, 178, 88), (46, 120, 88), (24, 62, 68)], AV, [(104, 150, 146), (56, 100, 120), (34, 66, 98), (14, 28, 62)])
    r = np.random.default_rng(6)
    # verre kruinen, laag in het midden waar het pad het bos uit komt
    midden = 92; ver = lambda x: abs((x - midden + 128) % 256 - 128) / 128
    q = [(x + r.uniform(-3, 3), 36 - 21 * min(1, ver(x) * 2.1) + r.uniform(-3, 3), r.uniform(10, 14), r.uniform(8, 11)) for x in range(0, 256, 14) if not 76 < x < 112]
    q += [(x, y + 13, a * 1.05, c_) for x, y, a, c_ in q]; t = bollen(sorted(q, key=lambda v: v[1]), 3, 3, 1.0, grof=3.4); voet = 47 + np.round(1.6 * np.sin(np.arange(W) * 2 * np.pi / 32) + 1.2 * np.sin(np.arange(W) * 2 * np.pi / 18.3))
    m = (t > 0) & (yy < voet[None]); b[m] = (ve + (t > 1))[m]
    # bosrand: ronde paarse bomen
    for x, y, a, sd in ((154, 31, 10, 2), (193, 31, 10, 4), (173, 26, 13, 3), (253, 27, 11, 6), (51, 32, 9, 7)):
        voet = int(min(y + a * 1.8, 50)); b[(ell(x + a * .3, voet, a * .75, 1.8) < 1) & (yy >= HOR)] = sch
        stam(s, x, y, voet, a * .36, st, .4, sd, .35, False, 3); t = bollen(kruin(x, y, a, a * .88, sd, .44), 4, sd, 1.0, grof=2.8); m = t > 0; b[m] = (kr + t - 1)[m]
    # pad: kronkelt uit het bos om de vijver heen naar voren
    c = np.array(boog([(97, 46), (90, 52), (68, 59), (43, 66), (37, 78), (61, 91), (112, 98), (160, 105), (200, 120)], 40)); br = lambda y: .9 + (y - 47) * .155
    best = np.full((H, W), 9.)
    for x, y in c: best = np.minimum(best, np.hypot(dx_(x) / (br(y) * 1.5), (yy - y) / (br(y) * .72)))
    rnd = (wn(H, W, 5.12, 9) - .5) * .16; m = (best + rnd < 1) & (yy >= HOR - 1); b[m] = pa + 1; b[m & ~np.roll(m, -1, 0)] = pa + 2; b[m & ~np.roll(m, 1, 0) & (yy > 56)] = pa; pad = m
    # vijver
    ho = np.arctan2((yy - 72) * 3.2, dx_(78)); g_ = 1 + .06 * np.sin(ho * 3 + 1) + .04 * np.sin(ho * 5); m = ell(78, 72, 27, 9.4) / g_ < 1; oev = ell(78, 72.6, 30, 11.2) / g_ < 1
    b[oev] = pa; b[m] = wa + 1; b[m & ~np.roll(m, 3, 0)] = wa + 2; b[m & ~np.roll(m, 2, 0)] = wa + 3
    kringel(s, m, wa, 30, 4, 9, 60, (6, 10), vloer=wa + 1)
    # reuzenbloemen
    for x, voet, y, r_, c_, dr, bl in ((123, 54, 21, 17, rz, .2, ((-2.6, .8), (-.5, .7))), (227, 51, 24, 12, zl, .5, ((-2.6, .9), (-.5, .8))), (74, 52, 40, 7.5, zl, .1, ((-2.6, .9), (-.4, .9)))):
        b[(ell(x + r_ * .3, voet, r_ * .8, r_ * .12 + 1) < 1) & (yy >= HOR) & ~pad] = sch
        steel(b, x, voet, x, int(y), max(2.4, r_ * .22), max(2., r_ * .18), gn, 4, 1.2); bladeren(b, x, voet - r_ * .14, r_ * .75, gn, bl); bloem(b, x, y, r_, c_, go, rz + 3, draai=dr)
    # platforms
    for p_, sd in ((FOE, 9), (ME, 12)): platform(s, p_, (gr, L, kr + 2, sch), sd)
    # grond: tekentjes van de kaart
    for _ in range(260):
        x, y = int(r.integers(0, W)), int(r.integers(HOR + 5, H - 3)); k = int(r.integers(0, 3)); g2 = 1 + (y > 78)
        if (b[y - 2:y + 4, np.arange(x - 7, x + 11) % W] != L).any(): continue
        for dx, dy in (((0, 0), (1, 1), (2, 1), (3, 0), (4, -1)), ((0, 0), (1, 1), (2, 0)), ((0, 0), (1, 0), (4, 1)))[k][:3 + g2]: b[y + dy, (x + dx) % W] = sch if k < 2 else gr
    # paddenstoelen, struiken en hoog gras
    b[ell(34, 85, 24, 4) < 1] = sch; paddo(b, 21, 85, 49, 22, rz, cr, cr, c=0, seed=5, bol=.78, ring=False, stippen=11, maat=.27)
    b[ell(50, 97, 9, 2) < 1] = sch; paddo(b, 47, 97, 15, 7, rz, cr, cr, c=0, seed=8, bol=.8, ring=False, stippen=5, maat=.36)
    for x, y, a in ((172, 95, 0), (205, 93, 1), (156, 52, 1), (242, 58, 1), (133, 87, 1), (9, 98, 1)): struik(b, x, y, a, gn, sch, gr)
    b[(ell(236, 112, 24, 7) < 1)] = sch
    for x, y, h in ((226, 106, 14), (240, 104, 16), (252, 107, 14), (216, 112, 13), (233, 114, 15), (247, 115, 15)):
        for u in (-1, 1, -.5, .54, 0): halm(b, [(x + u * 2, y + 2), (x + u * 5, y - h * .5), (x + u * 10 + .6, y - h * (1 - .40 * abs(u)))], [2.2, 2.6, .5], kr, kr + 2, nerf=False)
    zon(s, (99, 40, 8.5), (95, 7, 6), (cr, pa + 1), cr + 1)
    s.paletten = PAL([kr, 4], [ve, 2], [st, 3], gr, [gn, 4]), PAL([rz, 4], [zl, 3], [go, 2], [gn, 3], [ve, 2]), PAL([wa + 1, 3], *RING(s), [pa, 3], sch, gr), PAL([cr, 4], [rz, 4], [pa, 3], gr, [ve, 2])
    s.banden = [(0, 0, 0)]; s.deeltjes = WEG
    return s


# ================================================================ 2. Hormiga Fields: zo klein als een mier, kijkend omhoog langs het gras
def krimpwereld():
    s = Scene('krimpwereld'); s.zacht = True; s.schaduw = [(150, 104, 72), (124, 62, 66), (34, 40, 76)]
    s.helling = [(0, (150, 214, 226), (128, 72, 140), (12, 18, 58)), (18, (206, 240, 206), (236, 128, 122), (24, 44, 94)), (38, (250, 252, 200), (255, 208, 126), (56, 92, 132)), (47, (244, 246, 176), (255, 226, 146), (74, 114, 144)),
                 (48, (226, 184, 126), (240, 160, 104), (86, 90, 126)), (72, (212, 164, 110), (216, 128, 92), (68, 72, 112)), (111, (178, 124, 86), (166, 86, 78), (44, 48, 90))]
    s.img[:] = L; b = s.img; r = np.random.default_rng(4); AV, NA = ((.94, .70, .62), (16, 0, 6)), ((.36, .44, .56), (0, 6, 28))
    ve = kls(s, [(198, 230, 140), (166, 212, 126), (134, 188, 116)], [(250, 188, 112), (228, 150, 102), (190, 118, 96)], [(60, 98, 130), (46, 80, 118), (36, 64, 102)])
    gn = kls(s, [(164, 220, 84), (96, 178, 78), (50, 130, 76), (24, 78, 66), (14, 48, 54)], [(228, 200, 84), (142, 154, 74), (76, 108, 78), (42, 66, 70), (24, 36, 54)], [(82, 140, 130), (48, 98, 112), (30, 66, 92), (16, 38, 68), (8, 20, 46)])
    ro = kls(s, [(255, 150, 122), (238, 84, 74), (188, 44, 66), (88, 20, 48)], [(255, 138, 100), (226, 66, 72), (164, 34, 68), (76, 14, 50)], [(170, 86, 128), (122, 48, 98), (80, 28, 78), (32, 12, 48)])
    cr = kls(s, [(255, 254, 240), (244, 228, 198), (208, 176, 156), (104, 68, 78)], [(255, 236, 190), (248, 194, 148), (196, 128, 122), (88, 42, 72)], [(222, 228, 246), (156, 160, 194), (104, 104, 150), (38, 34, 80)])
    rz = kls(s, [(255, 206, 222), (248, 146, 188), (212, 86, 146), (100, 30, 84)], AV, [(176, 142, 192), (128, 92, 160), (84, 54, 126), (34, 18, 70)])
    ks = kls(s, [(255, 214, 178), (236, 158, 122), (184, 102, 88), (96, 50, 62)], AV, [(134, 136, 172), (98, 98, 142), (66, 64, 110), (28, 28, 66)])
    aa = kls(s, [(246, 212, 156), (170, 118, 82)], [(255, 194, 128), (152, 78, 76)], [(108, 112, 146), (42, 46, 88)])
    dr = kls(s, [(255, 255, 255), (212, 250, 238), (134, 212, 206), (74, 160, 178), (30, 88, 112)], [(255, 250, 226), (255, 214, 176), (222, 148, 146), (162, 98, 134), (82, 44, 92)], [(232, 244, 255), (150, 196, 232), (84, 134, 188), (50, 88, 150), (18, 34, 82)])
    # alles wijkt naar een punt hoog boven je: sprieten staan onder breed en komen boven samen
    vx, vy = 140, -70
    fo = s.k(*[[s.kleur[dr + i][t] for i in (1, 2, 2, 1)] for t in range(3)]); s.kleur[fo] = s.kleur[dr]; s.kring(fo, 4, 24)
    bv = kls(s, [(122, 198, 82)], [(182, 174, 78)], [(62, 116, 120)])
    def spriet(x, voet, tot, br, c, krul=0., **k):
        u = (voet - tot) / (voet - vy); X = x + (vx - x) * u * .62; halm(b, [(x, voet), (x + (X - x) * .4 - krul * .5, voet + (tot - voet) * .4), (x + (X - x) * .78 + krul * .2, voet + (tot - voet) * .78), (X + krul, tot)], [br * .8, br, br * .72, .7], c, **k)
    for i, x in enumerate(np.arange(0, 256, 8.)):
        if x in (8, 48, 56, 120, 128): r.uniform(size=5); continue
        spriet(x + r.uniform(-3, 3), 53, r.uniform(-34, 20), r.uniform(2.4, 4.2), ve, r.uniform(-9, 9), nerf=False)
    for x, tot, br, kr in ((44, -10, 5.2, -6), (72, 14, 4, 9), (146, -8, 5, 6), (166, 12, 3.6, -8), (186, -16, 5.4, -8), (246, -4, 5, 8), (12, 4, 5, -9), (28, 22, 3.6, 10), (232, 20, 3.4, 9)): spriet(x, 53, tot, br, gn, kr)
    # bloem van onderaf: kelkbladen en steel aan deze kant
    halm(b, [(208, 53), (205, 40), (208, 26), (216, 13)], [2.8, 2.4, 2.2, 2.2], gn); bladeren(b, 207, 48, 15, gn, ((-2.5, 1), (-.55, .9))); bloem(b, 216, 13, 20, rz, gn, rz + 3, kantel=.60, draai=.35)
    for k in range(5): a = .5 + k * 2 * np.pi / 5; halm(b, [(216, 13), (216 + np.cos(a) * 4, 13 + np.sin(a) * 2.4), (216 + np.cos(a) * 8.5, 13 + np.sin(a) * 5)], [2.2, 1.8, .5], gn, nerf=False)
    halm(b, [(207, 30), (209, 23), (216, 13)], [2.2, 2.2, 2.], gn)
    # de grond: een golvende aardrand waar alles achter wortelt
    g = 49 + 1.5 * np.sin(np.arange(W) * 2 * np.pi / 64 + 1) + 1.1 * np.sin(np.arange(W) * 2 * np.pi / 25.6); m = yy >= np.round(g)[None]; b[m] = L; b[m & ~np.roll(m, 1, 0)] = aa
    b[(ell(112, 59, 26, 3.4) < 1) & m] = aa + 1; paddo_onder(b, 98, 60, 15, 44, 8.5, 25, 7.5, 4.8, ro, cr, 4, 6)
    def kluit(x, y, k):
        v = (("...aab...", ".aa..bbb.", "aa....bbb", ".bbbbbbb."), ("..ab..", "aa..bb", ".bbbb."), (".ab.", "bbbb"), ("a..", ".bb"))[k]
        if any(b[y + j, (x + i) % W] != L for j in range(-1, len(v) + 1) for i in range(-1, len(v[0]) + 1)): return
        for j, q in enumerate(v):
            for i, c in enumerate(q):
                if c != '.': b[y + j, (x + i) % W] = aa + (c == 'b')
    # platforms: afgevallen bladeren, met nerf
    for p_, sd in ((FOE, 9), (ME, 12)):
        platform(s, p_, (gn, gn + 1, gn + 2, aa + 1), sd); X, Y, a, e = p_; vl = schijf(p_) < .90; q = np.zeros((H, W), bool)
        for u in np.linspace(-.92, .9, 400): q[min(int(round(Y + e * .10 * np.sin(u * 2.4))), H - 1), int(X + u * a) % W] = True
        for u in (-.62, -.30, .02, .34, .64):
            for zij in (-1, 1): q |= lijn(boog([(X + u * a, Y + e * .10 * np.sin(u * 2.4)), (X + (u + .13) * a, Y + zij * e * .42), (X + (u + .30) * a, Y + zij * e * .86)], 8))
        b[q & vl] = bv
    # kei, dauwdruppels, kiempjes
    b[ell(30, 79, 30, 4.5) < 1] = aa + 1; kei(b, 24, 79, 23, 28, ks); b[ell(57, 84, 11, 2) < 1] = aa + 1; kei(b, 54, 84, 9, 9, ks); b[ell(222, 104, 19, 3.4) < 1] = aa + 1; kei(b, 218, 104, 15, 15, ks)
    b[ell(116, 97, 13, 2.6) < 1] = aa + 1; b[ell(118, 97, 6, 1.4) < 1] = aa; druppel(b, 113, 88, 9.5, dr, fonkel=fo)
    for x, y, h in ((152, 106, 12), (178, 101, 8), (90, 78, 8)): b[ell(x + 3, y, 6, 1.4) < 1] = aa + 1; steel(b, x, y, x + 1, y - h, 2, 1.6, gn, 3); bladeren(b, x + 1, y - h, h * .85, gn, ((-2.6, 1), (-.45, 1.1)), .34)
    halm(b, [(2, 114), (-4, 74), (10, 38), (36, 30), (55, 41)], [6, 8, 7, 4.4, .8], gn); druppel(b, 56, 47, 5.4, dr, True)
    for i, (x, y) in enumerate(((147, 95), (181, 94), (93, 70), (5, 92), (132, 62), (224, 69), (200, 76), (32, 107))):            # dauw: kleine druppels die om de beurt glinsteren
        b[y:y + 3, x:x + 3] = [[dr, fo + i % 4, dr + 3], [fo + i % 4, dr + 2, dr + 3], [dr + 3, dr + 3, dr + 4]]
    for _ in range(300): kluit(int(r.integers(0, W)), int(r.integers(54, 107)), int(r.integers(0, 4)))
    for y in (32, 40, 48):
        q = b[y:y + 8, 48:64]; q[np.isin(q, range(ve, ve + 3))] = L                                   # bij de hangende druppel alleen lucht
    zon(s, (131, 39, 8), (18, 8, 6), (cr, aa), cr + 1, False)
    s.paletten = PAL([ve, 3], [gn, 4], aa, aa + 1, [rz, 4], cr), PAL([ro, 4], [cr, 4], [ve, 3], [gn, 3]), PAL([ks, 4], [aa, 2], [cr, 4], [gn, 3], bv), PAL(dr, [dr + 2, 3], [fo, 4], [aa, 2], [gn, 3], bv)
    s.banden = [(0, 0, 0)]; s.deeltjes = WEG
    return s


def golfjes(s, m, licht_, tempo, seed, n, zones, lengte=(6, 11), oog=.55, mag=()):
    """golfjes op water met verloop: om en om licht op, twee beeldlijnen uit elkaar; per zone twee kleuren. m = waar het mag"""
    r = np.random.default_rng(seed); bij = lambda y, t: np.array([np.interp(y, [h[0] for h in s.helling], [h[1 + t][i] for h in s.helling]) for i in range(3)]); k = 0
    for (y0, y1), aantal in zip(zones, n):
        uit = [bij((y0 + y1) / 2, t) for t in range(3)]; aan = [uit[t] * (1 - oog) + np.array(s.kleur[licht_][t]) * oog for t in range(3)]; a = s.k(*[[aan[t], uit[t]] for t in range(3)]); s.kring(a, 2, tempo); q = 0
        for _ in range(3000):
            y = int(r.integers(y0, y1 - 3)); x = int(r.integers(0, W)); l_ = int(r.integers(*lengte) * (.62 + .8 * (y - 48) / 60)); X = np.arange(x - 2, x + l_ + 2) % W
            if not (s.img[y - 1:y + 5, X] == L).all() or not m[y - 1:y + 5, X].all(): continue
            if any(not np.isin(s.img[ty // 8 * 8:ty // 8 * 8 + 8, tx // 8 * 8:tx // 8 * 8 + 8], (L, *mag, *range(s.kringen[-1][0][0] - 2 * len(zones), len(s.kleur)))).all() for ty in (y, y + 3) for tx in (X[2], X[-3])): continue
            f = k % 2; k += 1; q += 1
            for i in range(l_):
                Y = y + (i < l_ * .25 or i >= l_ * .75); s.img[Y, (x + i) % W] = a + f; s.img[Y + 2, (x + i) % W] = a + 1 - f
            if q >= aantal: break


def stempel(b, x, y, v, c, sch=None):
    """klein getekend ding; letters a.. = kleurnummers uit lijst c; x = midden, y = voet"""
    h, w_ = len(v), len(v[0])
    if sch is not None: b[y, np.arange(x - w_ // 2 + 1, x + w_ // 2 + 3) % W] = sch
    for j, q in enumerate(v):
        for i, k in enumerate(q):
            if k != '.' and 0 <= y - h + 1 + j < H: b[y - h + 1 + j, (x - w_ // 2 + i) % W] = c['abcdefgh'.index(k)]


MINI = ("...aab...", ".aabbbbc.", "aabeebbcc", "abbbbeebc", "ddddddddd", "..fggh...", "..fggh...", "..fggh...", "..fggh...")
KRIS = ("...a....", "..ab....", "..abb...", "..abb.a.", "a.abbab.", "ababbabb", "ababbabb", ".babbabb")


# ================================================================ 3. Shroomville: een meer van licht onder de grond
def zuil(b, x, y0, y1, w0, w1, wm, c, fase=0.):
    """druipsteenzuil van plafond tot bodem: breed boven en onder, smal in het midden; licht links. c = licht, midden, donker"""
    y = np.arange(H); u = np.clip((y - y0) / (y1 - y0), 0, 1); w_ = wm + (w0 - wm) * (1 - u) ** 3.2 + (w1 - wm) * u ** 4 + .5 * np.sin(y * .55 + fase); cx = x + 1.3 * np.sin(y * .13 + fase)
    f = ((xx - cx[:, None] + W / 2) % W - W / 2) / np.maximum(w_, .3)[:, None]; m = (np.abs(f) < 1) & (yy >= y0) & (yy <= y1) & (w_[:, None] > .4)
    g = f + .13 * np.sin(yy * .5 + fase * 3); t = np.where(g < -.42, 0, np.where(g < .30, 1, 2)); b[m] = (c + t)[m]
    q = m & (np.abs(f - .02 - .18 * np.sin(yy * .11 + fase)) < .7 / np.maximum(w_, 1)[:, None]) & (np.sin(yy * .33 + fase * 2) > -.3); b[q] = c + 2
    return m


def tand(b, x, l, w_, c, op=False, voet=0):
    """druipsteen aan het plafond (of op de bodem: op=True, met voet = de lijn waar hij staat)"""
    v = (voet - yy) / l if op else yy / l; f = dx_(x + 0) / (w_ * np.clip(1 - v, 0, 1) ** .8 + .25); m = (np.abs(f) < 1) & (v >= 0) & (v < 1); b[m] = (c + np.where(f < -.3, 0, np.where(f < .35, 1, 2)))[m]; return m


def eiland(b, x, y, a, e, c, oever, seed, dik=3):
    """rotseilandje van de kaart: vlak bovenop, donkere rand, blauwgroene schaduw en een lichte waterlijn. c = licht, vlak, rand; oever = lichtlijn, schaduw"""
    h = np.arctan2((yy - y) / e, dx_(x) / a); g_ = 1 + .07 * np.sin(h * 3 + seed) + .05 * np.sin(h * 5 + seed * 2) + .025 * np.sin(h * 11 + seed); f = ell(x, y, a, e) / g_; m = f < 1; la = lambda k: np.concatenate([np.ones((k, W), bool) & False, m[:-k]])
    ring = np.zeros((H, W), bool)
    for k in range(0, dik + 2): q = la(k) if k else m; ring |= q | np.roll(q, 1, 1) | np.roll(q, -1, 1)
    b[ring] = oever
    for k in range(dik, 0, -1): b[la(k)] = c + 2
    b[m] = c + 1; b[m & ~np.roll(m, 1, 0)] = c; b[m & ~np.roll(m, 1, 1) & (yy < y + e * .3)] = c
    return m


def zwammenrijk():
    s = Scene('zwammenrijk'); s.zacht = True; s.schaduw = [(30, 128, 136)] * 3; D3 = lambda q: s.k(q, q, q)
    s.helling = [(y, c, c, c) for y, c in ((0, (26, 14, 58)), (20, (48, 28, 96)), (38, (86, 58, 156)), (47, (120, 92, 192)), (48, (104, 242, 178)), (66, (84, 228, 166)), (86, (58, 200, 158)), (111, (34, 148, 146)))]
    s.img[:] = L; b = s.img; r = np.random.default_rng(3)
    wd = D3([(98, 70, 170), (72, 48, 138), (50, 32, 104)])
    ro = D3([(142, 114, 214), (98, 76, 176), (58, 40, 122), (36, 22, 82), (20, 10, 48)])
    hal = D3([(118, 86, 190)])
    cr = D3([(246, 240, 255), (206, 190, 240), (148, 126, 204), (48, 26, 88)])
    rd = D3([(255, 172, 156), (250, 100, 122), (194, 44, 112)])
    bl = D3([(176, 248, 255), (78, 204, 244), (36, 128, 212)])
    pa = D3([(226, 194, 255), (176, 134, 246), (120, 82, 206)])
    st = D3([(240, 255, 184), (184, 238, 146)]); s.kring(st, 2, 48)
    kg = D3([(78, 214, 160)]); oe = D3([(214, 255, 190), (24, 100, 128)])
    wa = D3([(200, 255, 206)])
    val = D3([(240, 255, 232), (176, 255, 212), (112, 238, 184), (74, 208, 172), (128, 244, 194)]); s.kring(val, 5, 9)
    sc = D3([(242, 255, 234)])
    # achterwand: gloed achter de paddenstoelen, druipstenen en zuilen
    for x, y, a in ((220, 28, 36), (88, 46, 30)):
        d = ell(x, y, a, a * .84) + (DI - .5) * .22; b[(d < 1) & (yy < HOR)] = wd; d = ell(x, y, a * .66, a * .55) + (DI - .5) * .30; b[(d < 1) & (yy < HOR)] = hal
    for x, w0, w1, wm, fa in ((66, 15, 10, 5, 0), (160, 17, 9, 5.5, 2), (186, 12, 8, 3.6, 4), (14, 16, 12, 6, 1)): zuil(b, x, 0, 50, w0, w1, wm, wd, fa)
    for x, l, w_ in ((40, 17, 6), (90, 13, 5), (104, 21, 6), (146, 12, 4), (172, 20, 5), (204, 12, 5), (234, 14, 5), (220, 7, 4), (246, 16, 6), (80, 8, 4), (28, 9, 4)): tand(b, x, l, w_, wd)
    m = (np.abs(dx_(126)) < 7 + .035 * yy) & (yy < 52); sr = np.repeat(r.random(256), r.integers(1, 4, 256))[:256]; rf = r.random(256)
    for y in range(0, 52):
        for x in range(116, 137):
            if m[y, x]: b[y, x] = val + int(60 - np.sqrt(y + 6) * 1.1 + sr[x] * 5 + rf[x] * 1.6) % 5
    for g_ in (-1, 1): q = np.abs(dx_(126 + g_ * 11.5) - 1. * np.sin(yy * .3 + g_)) < 3.6 + yy * .035; q &= yy < 50; f = dx_(126 + g_ * 11.5) + .8 * np.sin(yy * .45); b[q] = (wd + np.where(f < -1.4, 0, np.where(f < 1.2, 1, 2)))[q]
    s.banden = [(0, 0, 0)]; s.deeltjes = (2, -3, 2, 6, [(210, 255, 170)] * 3)
    # oever achteraan
    g = 47 + 1.4 * np.sin(np.arange(W) * 2 * np.pi / 51.2 + 1) + 1.0 * np.sin(np.arange(W) * 2 * np.pi / 23.3); o = np.maximum(50 + 1.2 * np.sin(np.arange(W) * 2 * np.pi / 36.6), g + 2)
    g = np.minimum(g, 47.4); m = (yy >= np.round(g)) & (yy <= np.round(o)) & (np.abs(dx_(126)) > 9); b[m] = ro + 2; b[m & ~np.roll(m, 1, 0)] = ro + 1; q = np.roll(m, 1, 0) & ~m & (yy > 48); b[q] = oe
    # eilanden, platforms
    sch = oe + 1
    q = (ell(126, 52, 17, 3.4) < 1) & (yy > 48); b[q] = oe; q = (ell(126, 51.4, 12.5, 2.2) < 1) & (yy > 47); b[q] = sc                                  # schuim waar de val het meer raakt: staat stil van kleur, alleen spatjes bewegen
    for x in range(116, 137, 3): b[ell(x, 51 + (x % 2), 2.2, 1.7) < 1] = sc; b[52 + x % 2, x:x + 2] = val + x % 5
    for x, y, a, e, sd in ((86, 64, 17, 4.4, 1), (14, 91, 40, 10, 2), (206, 101, 25, 5.4, 4)): eiland(b, x, y, a, e, ro, oe, sd)
    for p_, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p_, (ro, ro + 1, ro + 2, sch), sd); la = lambda k: np.concatenate([np.zeros((k, W), bool), (f < 1)[:H - k]]); al = f < 1
        for k in range(1, 6): al |= la(k)
        q = (np.roll(al, 1, 0) | np.roll(al, 1, 1) | np.roll(al, -1, 1) | np.roll(al, -1, 0)) & ~al & (yy > 0); b[q] = oe
    # tekentjes in de rots
    k = 0
    for _ in range(900):
        x, y = int(r.integers(0, W)), int(r.integers(54, H - 3))
        if (b[y - 2:y + 4, np.arange(x - 6, x + 9) % W] != ro + 1).any(): continue
        k += 1
        for dx, dy in ((0, 0), (1, -1), (2, 0)) if k % 2 else ((0, 0), (1, 0), (3, 1), (4, 1)): b[y + dy, (x + dx) % W] = ro + 2 if k % 3 else ro
    c_ = lambda h: (h, h + 1, h + 2, cr + 3, st, cr, cr + 1, cr + 2)
    b[ell(30, 91, 19, 3.6) < 1] = ro + 2; paddo(b, 20, 90, 52, 26, rd, cr, st, om=cr + 3, schaduw=False, c=0, seed=5, bol=.72, onder_=.26, stippen=12, maat=.25, ring=False)
    b[ell(94, 63, 9, 1.8) < 1] = ro + 2; paddo(b, 88, 63, 27, 14, pa, cr, st, om=cr + 3, schaduw=False, c=0, seed=3, bol=.74, onder_=.26, stippen=7, maat=.30, ring=False)
    q = (ell(221, 48, 24, 3.2) < 1) & (yy < 51); b[q] = ro + 2; b[q & ~np.roll(q, 1, 0)] = ro + 1; paddo(b, 220, 46, 34, 18, bl, cr, st, om=cr + 3, schaduw=False, c=0, seed=9, bol=.74, onder_=.26, stippen=8, maat=.28, ring=False)
    for x, y, h in ((45, 93, rd), (3, 96, rd), (216, 103, rd)): stempel(b, x, y, MINI, c_(h), ro + 2 if y > 60 else None)
    for x, y in ((35, 98), (196, 103), (75, 66), (190, 50), (108, 50)): stempel(b, x, y, KRIS, (wa, kg), ro + 2 if y > 60 else None)
    vr = ~PLAT; golfjes(s, vr, wa, 32, 4, (16, 12, 12), ((54, 70), (70, 90), (90, 112)), oog=.75, mag=(ro, ro + 1, ro + 2, oe, oe + 1, kg, wa))
    s.paletten = PAL([wd, 3], hal, [val, 5], ro + 1, ro + 2, oe, kg, sc), PAL([bl, 3], [pa, 3], [cr, 4], st, wd, hal, wd + 1), PAL([rd, 3], [cr, 4], [wd, 3], st, ro + 1, ro + 2, oe), PAL([ro, 3], [oe, 2], *[q for r_, _ in s.kringen[2:] for q in r_], kg, wa)
    return s


# ================================================================ 4. Cloud Concourse: wolkeneilanden hoog in de lucht, een regenboogbrug naar de tempel
def wolkeiland(b, x, y, a, e, rijen, c, seed, lob=5., tekening=0, stap=.72, diep=.24):
    """wolkeneiland van de kaart: bovenop vlak, eromheen ronde wolkenbollen; eronder rijen hangende bollen die naar het midden toe dieper zakken.
    c = top, wit randje, roze, paars, diep. rijen = aantal hangende rijen, lob = straal van een bol, diep = hoeveel smaller elke rij wordt"""
    r = np.random.default_rng(seed)
    def bol(X, Y, q, t, rnd):
        d = np.hypot(dx_(X) / q, (yy - Y) / (q * .84)); m = d < 1; b[m] = t; b[m & (d > 1 - 1.15 / q) & (dx_(X) * .35 + (yy - Y) > q * .22)] = rnd
    for k in range(rijen, -1, -1):
        A = a * (1 - diep * max(0, k - 1)) - lob * .4; n = max(3, int(round(np.pi * A / (lob * 2.05)))); h = np.linspace(0, np.pi, n + 1) + r.uniform(-.25, .25, n + 1) * np.pi / n; t, rnd = ((c + 1, c + 2), (c + 2, c + 3), (c + 3, c + 4), (c + 3, c + 4), (c + 3, c + 4))[k]
        for g in sorted(h, key=lambda g: np.sin(g)): bol(x + np.cos(g) * A, y + max(np.sin(g), 0) * (e - lob * .25) + k * lob * stap - (k > 0) * lob * .1, lob * r.uniform(.84, 1.16) * (1 - .06 * k), t, rnd)
    n = max(3, int(round(np.pi * a / (lob * 2.6))))
    for g in np.linspace(.12, np.pi - .12, n + 1) + r.uniform(-.2, .2, n + 1) * np.pi / n: q = lob * r.uniform(.6, .85); m = ell(x + np.cos(g) * (a - lob * .4), y - np.sin(g) * (e - q * .4), q, q * .8) < 1; b[m] = c + 1
    m = ell(x, y, a - 1.5, e - .3) < 1; b[m] = c; gez = []
    for _ in range(tekening * 40):                                                                       # tekening van de kaart: kleine boogjes
        if len(gez) >= tekening: break
        X, Y = int(x + r.uniform(-.82, .82) * a), int(y + r.uniform(-.72, .72) * e); l_ = int(r.integers(3, 6))
        if Y > H - 4 or any(abs(X - p) < 11 and abs(Y - q) < 3 for p, q in gez) or not (b[Y - 1:Y + 3, np.arange(X - 2, X + l_ + 3) % W] == c).all(): continue
        gez.append((X, Y))
        for i in range(l_): b[Y + (i in (0, l_ - 1) and len(gez) % 2), (X + i) % W] = c + 2


def ladder(b, x, y0, y1, c, br=5):
    """trapje van de kaart: twee stijlen en treden; c = licht, donker"""
    for y in range(y0, y1 + 1):
        b[y, x:x + br + 2] = c[0] if (y - y0) % 3 else c[1]; b[y, [x, x + br + 1]] = c[1]
    b[y0, x + 1:x + br + 1] = c[0]


def tempel(b, x, voet, wo, gd, deur):
    """trappiramide van de kaart: vier lagen steen, trap in het midden, heiligdom met een gouden dak"""
    y = voet
    for w_, h in ((17, 4), (14, 4), (11, 3), (8, 3)):
        v = (np.abs(xx - x) <= w_) & (yy <= y) & (yy > y - h); b[v] = wo; b[v & (xx > x + w_ * .55)] = wo + 2; b[v & (np.abs(xx - x) == w_)] = wo + 4; b[v & (yy == y - h + 1)] = wo + 1; b[v & (yy == y) & (np.abs(xx - x) > 3)] = wo + 3
        for q in ((-w_ + 3, -1), (w_ - 5, -1), (-w_ + 6, -2))[:h - 1]: b[y + q[1], x + q[0]:x + q[0] + 2] = wo + 3
        y -= h
    tr = (np.abs(xx - x) <= 2) & (yy > y) & (yy <= voet); b[tr] = np.where(yy % 2 == voet % 2, wo + 3, wo + 1)[tr]; b[(np.abs(xx - x) == 3) & (yy > y) & (yy <= voet)] = wo + 4
    v = (np.abs(xx - x) <= 5) & (yy <= y) & (yy > y - 4); b[v] = wo; b[v & (xx > x + 2)] = wo + 2; b[v & (np.abs(xx - x) == 5)] = wo + 4; b[(np.abs(xx - x) <= 1) & (yy <= y) & (yy > y - 3)] = deur; y -= 4
    for k, w_ in enumerate((8, 8, 7)): v = (np.abs(xx - x) <= w_) & (yy == y - k); b[v] = gd + 2 if k == 0 else gd; b[v & ((xx - x) % 3 == 1)] = gd + 1 if k else gd + 2


def wolken():
    s = Scene('wolken'); s.zacht = True; s.schaduw = [(206, 168, 224), (196, 112, 158), (66, 58, 122)]
    s.helling = [(0, (74, 146, 236), (74, 58, 150), (10, 12, 56)), (24, (136, 190, 250), (190, 96, 168), (28, 32, 96)), (40, (190, 214, 254), (255, 168, 142), (62, 60, 138)), (52, (212, 212, 254), (255, 206, 156), (92, 80, 158)),
                 (76, (214, 196, 248), (244, 146, 164), (74, 62, 144)), (111, (250, 206, 224), (176, 92, 158), (42, 36, 104))]
    s.img[:] = L; b = s.img; r = np.random.default_rng(5)
    wo = kls(s, [(250, 244, 254), (255, 255, 255), (248, 212, 238), (208, 172, 230), (160, 130, 206)], [(255, 226, 204), (255, 246, 220), (252, 176, 176), (206, 114, 160), (138, 72, 142)], [(166, 164, 214), (208, 210, 244), (126, 120, 182), (86, 78, 148), (52, 44, 110)])
    vw = kls(s, [(232, 236, 255), (244, 248, 255), (220, 214, 250), (194, 188, 240), (166, 160, 226)], [(255, 200, 184), (255, 220, 196), (240, 158, 170), (208, 122, 166), (170, 92, 156)], [(126, 126, 186), (152, 154, 208), (102, 98, 164), (80, 74, 144), (58, 52, 120)])
    zee = kls(s, [(246, 226, 248), (228, 202, 240), (198, 168, 226)], [(255, 186, 172), (228, 130, 164), (178, 92, 158)], [(94, 84, 160), (72, 62, 138), (52, 44, 114)])
    rb = kls(s, [(250, 110, 112), (255, 176, 92), (255, 232, 110), (134, 222, 122), (150, 224, 252), (186, 156, 246)], ((.98, .82, .80), (6, 0, 6)), ((.66, .66, .78), (10, 10, 40)))
    gd = kls(s, [(255, 226, 110), (236, 164, 56), (134, 78, 56)], [(255, 214, 104), (238, 140, 58), (118, 56, 64)], [(240, 206, 130), (176, 124, 100), (72, 46, 86)])
    dr = kls(s, [(88, 56, 116)], [(84, 36, 92)], [(255, 214, 120)])
    lw = kls(s, [(226, 240, 255), (200, 224, 254), (174, 206, 250)], [(178, 108, 176), (152, 90, 170), (128, 76, 160)], [(50, 54, 122), (40, 44, 108), (30, 34, 94)])
    # losse wolkjes van de kaart bovenin: deze band drijft
    for x, y, v, f in ((26, 6, WT._S, 1), (84, 6, WT._P, 1), (152, 6, WT._S, -1), (206, 6, WT._P, -1), (236, 7, WT._K, 1)): WT.wolk_vrij(s, lw, x, y, [(p * f, *q) for p, *q in v])
    # verre wolken rond de einder
    for x, y, v, f in ((68, 40, WT._B, -1), (192, 45, WT._B, 1)): WT.wolk_vrij(s, zee, x, y, [(p * f, *q) for p, *q in v])
    # wolkenzee diep onder je
    q = [(k * 256 / 11 + r.uniform(-5, 5), 100 + r.uniform(-3, 3), r.uniform(13, 18), r.uniform(6, 9)) for k in range(11)] + [(k * 256 / 9 + r.uniform(-6, 6), 111 + r.uniform(-2, 3), r.uniform(17, 23), r.uniform(8, 11)) for k in range(9)]
    t = bollen(q, 3, 5, .95, blad=.035, grof=6.); m = t > 0; b[m] = (zee + t - 1)[m]; b[(yy > 101) & ~m] = zee + 2
    # voorgrond links: twee verdiepingen met een trapje
    wolkeiland(b, 22, 70, 33, 8, 3, wo, 3, 6.6, 5); wolkeiland(b, 9, 53, 21, 4.6, 2, wo, 6, 5.4, 2); ladder(b, 10, 58, 69, (wo + 1, wo + 4))
    # regenboogbrug: loopt van het eiland links naar de tempelberg, wordt smaller in de verte; het licht loopt langs de witte rand
    gl = s.k(*[[s.kleur[wo + i][t] for i in (1, 1, 3)] for t in range(3)]); s.kring(gl, 3, 30)
    p = np.array(boog([(38, 74), (49, 66), (61, 58), (75, 51), (90, 46.5)], 60)); br = np.linspace(7, 1.7, len(p))
    for i, ((x, y), w_) in enumerate(zip(p, br)):
        X = int(round(x)) % W; y0, y1 = int(round(y - w_)), int(round(y + w_)); b[y0:y1, X] = rb + np.minimum(5, np.arange(y1 - y0) * 6 // (y1 - y0))
        z = gl + int(i / len(p) * 15) % 3; b[y0 - 1, X] = z; b[y1, X] = z
        if i < len(p) * .75: b[y1 + 1, X] = wo + 4
    # tempelberg
    wolkeiland(b, 122, 47, 41, 4.4, 2, vw, 2, 4.4); wolkeiland(b, 122, 40, 30, 3.6, 1, vw, 5, 4.); wolkeiland(b, 122, 33.5, 21, 3., 1, vw, 7, 3.6)
    tempel(b, 122, 34, wo, gd, dr)
    wolkeiland(b, 230, 42, 20, 3.4, 2, vw, 4, 4.4); wolkeiland(b, 232, 35, 11, 2.4, 1, vw, 8, 3.4)
    for x, y, q in ((38, 67.5, 3), (36.5, 72, 3.8), (39, 77, 4.2), (45, 80, 3.4)): d = ell(x, y, q, q * .84); m = d < 1; b[m] = wo + 1; k = m & (d > .66) & (dx_(x) * .5 + yy - y > .5); b[k] = wo + 2; b[m & (d > .8) & (dx_(x) * .5 + yy - y > q * .5)] = wo + 3
    for p_, sd in ((FOE, 9), (ME, 12)): wolkeiland(b, p_[0], p_[1], p_[2], p_[3], 2, wo, sd, 6., 7)
    zon(s, (35, 38, 6.5), (212, 23, 6), (wo + 1, zee), wo)
    n = s.anders[2]; rs = np.random.default_rng(8)
    for _ in range(90):
        x, y = int(rs.integers(1, 255)), int(rs.integers(14, 58))
        if (n[y - 2:y + 3, np.arange(x - 2, x + 3) % W] == L).all(): n[y, x] = wo + 1 if rs.random() < .4 else zee
    s.paletten = PAL([wo, 5], [vw, 5], [gd, 3], dr), PAL([rb, 6], [gl, 3], [wo, 5]), PAL([wo, 5], [vw, 5], [zee, 3]), PAL([lw, 3], [gd, 3], [wo, 5], [zee, 3])
    assert all((q[12:14] == L).all() for q in (s.img, s.anders[1], s.anders[2]))                 # grens van de drijvende band: alleen lucht
    s.banden = [(0, 3, 0), (13, 0, 0)]; s.deeltjes = WEG
    return s


# ================================================================ versie 2: alles rond gemaakt met licht van linksboven, geen randen eromheen, en wat beweegt verandert van vorm
LI = np.array([-.52, -.60, .61])


def tint(b, m, l_, c, g, klein=0):
    """kleur c, c + 1, ... naarmate het licht l_ onder de grenzen g zakt; losse restjes gaan op in hun buur"""
    t = sum((l_ < k).astype(int) for k in g)
    for _ in range(2):
        for q in range(len(g) + 1):
            k = m & (t == q); los = k & ~(np.roll(k, 1, 0) | np.roll(k, -1, 0) | np.roll(k, 1, 1) | np.roll(k, -1, 1)); t = np.where(los, np.where(q > 0, q - 1, 1), t)
    if klein:                                                                 # plekjes kleiner dan `klein` gaan op in de tint ernaast
        for q in range(len(g), 0, -1): k = m & (t == q); t = np.where(k & ~heel(k, klein), q - 1, t)
        for q in range(len(g)): k = m & (t == q); t = np.where(k & ~heel(k, klein), q + 1, t)
    b[m] = (c + t if np.isscalar(c) else np.array(c)[t])[m]
    return t


def ronding(dx, dy, li=LI):
    d = np.hypot(dx, dy); return d, dx * li[0] + dy * li[1] + np.sqrt(np.clip(1 - d * d, 0, 1)) * li[2]


def buis2(b, pts, dikte, c, g=(.86, .48, .02, -.42), plek=None):
    """ronde buis langs een lijn met de dikte (halve breedte) langs de lengte; de tinten lopen als banen mee"""
    p = np.array(boog(pts, 24)); t = np.linspace(0, 1, len(p)); rr = np.interp(t, np.linspace(0, 1, len(dikte)), dikte); ta = np.gradient(p, axis=0); ta /= np.maximum(np.hypot(*ta.T), 1e-6)[:, None]
    best, l_ = np.full((H, W), 9.), np.zeros((H, W))
    for (x, y), (tx, ty), r_ in zip(p, ta, rr):
        a, e = dx_(x), yy - y; d = np.hypot(a, e) / r_; k = d < best; u = np.clip((a * -ty + e * tx) / r_, -1, 1)
        l_ = np.where(k, u * (-ty * LI[0] + tx * LI[1]) * 1.25 + np.sqrt(1 - u * u) * LI[2], l_); best = np.where(k, d, best)
    m = best < 1
    if plek is not None: m &= plek
    tint(b, m, l_, c, g); return m


def trossen(b, bol, c, g=(.80, .42, -.02, -.45), golf=(.05, 7), sch=1, plek=None, blad=0., li=LI):
    """bladerkroon, struik of wolk van bollen (x, y, a, e), van achter naar voren; elke bol legt schaduw op wat erachter ligt"""
    al = np.zeros((H, W), bool); c = [c + k for k in range(len(g) + 1)] if np.isscalar(c) else c; volg = np.arange(256)
    for p_, q_ in zip(c, c[1:]):
        if p_ != q_: volg[p_] = q_
    for k, (x, y, a, e) in enumerate(bol):
        dx, dy = dx_(x) / a, (yy - y) / e; w_ = 1 + golf[0] * np.sin(np.arctan2(dy, dx) * golf[1] + k * 1.7); d, l_ = ronding(dx / w_, dy / w_, li); m = d < 1
        if plek is not None: m &= plek
        for i in range(sch): q = np.roll(np.roll(m, 1 + i, 0), 1, 1) & al & ~m; b[q] = volg[b][q]
        if blad: l_ = l_ + blad * np.sin(dx_(x) * 1.15 + yy * .55 + k) * np.sin(yy * 1.25 - dx_(x) * .35 + k * 2)
        tint(b, m, l_, c, g, 0 if li is LI else 7); al |= m
    return al


LB = np.array([-.42, -.72, .55])


def boomkroon(b, x, y, a, c, groot=False):
    """kroon van vijf tot zeven leesbare bladtrossen: de onderste eerst, elke hogere valt eroverheen; elke tros heeft een lichte kop, een effen flank en een geschulpte schaduwrand. c = 5 tinten"""
    v = ((-.42, .50, .44, .36, 1), (.44, .52, .46, .36, 2), (-.66, .10, .42, .38, 0), (.68, .12, .40, .38, 1), (.06, .16, .50, .40, 0), (-.30, -.38, .50, .42, 0), (.36, -.34, .48, .42, 0)) if groot else ((-.36, .50, .48, .38, 1), (.46, .46, .46, .38, 2), (-.56, .0, .48, .44, 0), (.56, -.04, .46, .44, 1), (.0, -.42, .60, .48, 0))
    al = ell(x, y + a * .16, a * .55, a * .50) < 1; b[al] = c[3]
    for k, (u, w, p, q, d) in enumerate(v):
        dx, dy = dx_(x + u * a) / (p * a), (yy - y - w * a) / (q * a); g_ = 1 + .07 * np.sin(np.arctan2(dy, dx) * 6 + k * 1.9); f, l_ = ronding(dx / g_, dy / g_, LB); m = f < 1
        z = np.roll(m, 1, 0) & al & ~m; b[z] = c[4 if groot else 3]; tint(b, m, l_, [c[min(i + d, 4)] for i in (0, 1, 2, 3)], (.80, .16, -.34), 5); al |= m
    return al


def paddo2(b, x, voet, hoogte, br, hoed, st, stip, lam, scheef=0., bocht=2., bol=.66, onder_=.24, seed=1, stippen=12, maat=.25, dik=.27, kraag=True, stukken=None, kantel=0.):
    """paddenstoel met een gebogen steel (dikke voet, slanke hals, wijd uit onder de hoed), een kraag, duidelijke lamellen en een ronde hoed.
    hoed = 5 tinten, st = 5, stip = 3 (licht, basis, schaduw), lam = (licht, donker)"""
    hh = br * bol; yb = voet - hoogte + hh; cx = x + scheef; e = max(br * onder_, 1.5); sb = br * dik; w_ = yy - kantel * dx_(cx)
    u = dx_(cx) / br; onder = (np.hypot(u / .97, (w_ - yb) / e) < 1) & (w_ >= yb - 1)
    ho = np.arctan2((w_ - yb + e * .7) / e, u); n = max(6, int(br * .95)); f = (ho / np.pi * n) % 1; b[onder] = np.where(f < .5, lam[0], lam[1])[onder]                       # lamellen: om en om een plooi licht en donker
    b[onder & ((np.hypot(u / .97, (w_ - yb) / e) > .86) & (w_ > yb + e * .35))] = lam[0]; b[onder & (np.hypot(u / .42, (w_ - yb) / (e * .62)) < 1)] = lam[1]
    p = [(x, voet - sb * .4), (x - bocht * .3, voet - (voet - yb) * .25), (x + bocht + scheef * .4, voet - (voet - yb) * .62), (cx, yb + e * .3)]
    s_ = buis2(b, p, [sb * 1.30, sb * 1.12, sb * .86, sb * .76, sb * .84, sb * 1.0], st, (.84, .52, .10, -.28))
    q = s_ & (yy < yb + e + 1.6); b[q] = np.minimum(b + 1, st + 4)[q]                                          # de hoed legt schaduw op de hals
    if kraag:
        yk = voet - (voet - yb) * .60; xk = x + bocht * .9 + scheef * .35
        for i, (a, h_) in enumerate(((1.22, .62), (1.52, .55))):
            d, l_ = ronding(dx_(xk) / (sb * a), (yy - yk - i * sb * .42) / (sb * h_)); m = (d < 1) & (yy >= yk + (i - .6) * sb * .4); tint(b, m, l_, st, (.62, .25, -.1, -.45))
        q = np.roll(m, 1, 0) & ~m & s_; b[q] = st + 3; q = np.roll(q, 1, 0) & ~m & s_; b[q] = np.minimum(b + 1, st + 3)[q]
    stip = [stip + k for k in range(3)] if np.isscalar(stip) else stip; v = (yb - w_) / hh; d = np.hypot(u, np.where(v > 0, v, v * hh / (e * .55) * 1.0)); m = (d < 1) & (yy >= 0)                                                          # de onderrand krult iets om
    nz = np.sqrt(np.clip(1 - d * d, 0, 1)); l_ = u * LI[0] + np.maximum(v, -.5) * -LI[1] + nz * LI[2] * .85; t = tint(b, m, l_, hoed, (.90, .55, .10, -.28)); r = np.random.default_rng(seed); gez = []
    for i in range(900):
        if stukken is not None:
            if i >= len(stukken): break
            a, h, q = stukken[i]
        else: a, h, q = r.uniform(-1.45, 1.45), r.uniform(.12, 1.35), maat * r.uniform(.62, 1.15)
        p = np.array([np.sin(a) * np.cos(h), np.sin(h), np.cos(a) * np.cos(h)])
        if stukken is None and any(np.arccos(np.clip(p @ o, -1, 1)) < q + z + .13 for o, z in gez): continue
        gez.append((p, q)); w = u * p[0] + np.maximum(v, 0) * p[1] + nz * p[2]; k = m & (w > np.cos(q))
        if k.sum() < 3: continue
        b[k] = np.array(stip)[np.where(l_ > .62, 0, np.where(l_ > .08, 1, 2))][k]; on = np.roll(k, 1, 0) & m & ~k; b[on] = np.minimum(b + 1, hoed + 4)[on]                                   # de stip ligt erbovenop: schaduwlijn eronder
        if len(gez) >= stippen: break
    q = m & ~np.roll(m, -1, 0) & (yy > yb - 1); b[q] = hoed + np.where(u < -.55, 2, np.where(u < .4, 3, 4))[q]
    return m | onder | s_


def bloem2(b, x, y, r_, c, hart, n=8, kantel=.94, draai=.2):
    """bloem met bolle bladen die als een molentje over elkaar liggen. c = 5 tinten, hart = 3"""
    dx, dy = dx_(x) / r_, (yy - y) / r_ / kantel; best = np.full((H, W), -9.); idn = np.full((H, W), -1); li = np.zeros((H, W)); ho = np.arctan2(dy, dx)
    for k in range(n):
        a = draai + 2 * np.pi * k / n; ca, sa = np.cos(a), np.sin(a); la, dw = dx * ca + dy * sa, -dx * sa + dy * ca; m = np.hypot((la - .60) / .40, dw / .37) < 1; m |= (la > 0) & (la < .6) & (np.abs(dw) < .37 * la / .6)
        z = (ho - a + np.pi) % (2 * np.pi) - np.pi; k_ = m & (-z > best); px, py = (dx - ca * .62) / .42, (dy - sa * .62) / .42; d, l_ = ronding(px * .9, py * .9)
        l_ = l_ - .55 * np.clip((.46 - la) / .3, 0, 1) - .16 * (ca * .6 + sa * .8) - .25 * (z > .10)                                                    # diep bij het hart, en donkerder waar het volgende blad eroverheen valt
        best = np.where(k_, -z, best); idn = np.where(k_, k, idn); li = np.where(k_, l_, li)
    m = idn >= 0; tint(b, m, li, c, (.74, .36, -.06, -.46)); naad = m & (idn != np.roll(idn, 1, 1)) & np.roll(m, 1, 1) | m & (idn != np.roll(idn, 1, 0)) & np.roll(m, 1, 0); c = [c + k for k in range(5)] if np.isscalar(c) else c; b[naad] = np.where(dx + dy < -.2, c[3], c[4])[naad]
    q = m & ~(np.roll(m, -1, 0) & np.roll(m, -1, 1)) & (dx + dy > .3); b[q] = c[4]
    d, l_ = ronding(dx / .28, dy / .28); q = (np.hypot(dx - .05, dy - .07) < .33) & m; b[q] = c[4]; tint(b, d < 1, l_, hart, (.62, -.02))
    return m


def blad2(b, pts, br, c, nerf=True):
    """los blad: bovenkant in het licht, onderkant donker, met een nerf; pts van steel naar punt"""
    p = np.array(boog(pts, 20)); t = np.linspace(0, 1, len(p)); rr = br * np.sin(np.pi * np.clip(t * .93 + .04, 0, 1) ** .8) + .35; ta = np.gradient(p, axis=0); ta /= np.maximum(np.hypot(*ta.T), 1e-6)[:, None]; best, u, tt = np.full((H, W), 9.), np.zeros((H, W)), np.zeros((H, W))
    for (x, y), (tx, ty), r_, q in zip(p, ta, rr, t):
        a, e = dx_(x), yy - y; d = np.hypot(a, e) / r_; k = d < best; z = (a * -ty + e * tx) * (1 if tx > 0 else -1) / r_; best = np.where(k, d, best); u = np.where(k, z, u); tt = np.where(k, q, tt)
    m = best < 1; w = np.where(u < -.55, 0, np.where(u < 0, 1, np.where(u < .62, 2, 3))); w = np.where((tt < .22) & (w < 2), w + 1, w); b[m] = (c + w)[m]
    if nerf:
        q = m & (np.abs(u) < .55 / np.interp(tt, t, rr)) & (tt > .08) & (tt < .86); b[q] = c + 3
    return m


def plaat(b, p, top, zij, sch, seed, dik=8, golf=.05, frans=None, rots=None):
    """strijdplek als een echt stuk grond: onregelmatige rand, dikke zijkant met licht links en donker rechts. top = (rand in het licht, vlak, rand in de schaduw), zij = tinten.
    frans = (kleuren, diepte): gras dat over de rand hangt. Geeft (bovenvlak, alles)"""
    x, y, a, e = p; h = np.arctan2((yy - y) / e, dx_(x) / a); f = schijf(p) / (1 + golf * (.5 * np.sin(h * 3 + seed) + .4 * np.sin(h * 7 + seed * 2) + .25 * np.sin(h * 13 + seed * 3))); m = f < 1
    la = lambda k: np.concatenate([np.zeros((k, W), bool), m[:H - k]]) if k else m; al = m.copy()
    u = dx_(x) / a; k_ = np.arange(W); D = np.round(dik * (1 - .30 * np.abs(u[0]) ** 3) + 1.0 * np.sin(k_ * .19 + seed) + .7 * np.sin(k_ * .43 + seed * 2)).astype(int)
    for k in range(1, dik + 3): al |= la(k) & (D[None] >= k)
    for k in (1, 2, 3): q = np.concatenate([np.zeros((k, W), bool), al[:H - k]]) | np.roll(al, k, 1) | (np.roll(al, -1, 1) if k == 1 else al); b[q & ~al & (yy > y)] = sch
    for _ in range(2): al &= m | np.roll(al, 1, 1) & np.roll(al, -1, 1) | np.roll(al, 1, 1) & np.roll(al, 2, 1) | np.roll(al, -1, 1) & np.roll(al, -2, 1)      # geen losse tandjes
    z = al & ~m; l_ = -u * .78 + .10 + .10 * np.sin(k_ * .23 + seed)[None] + .08 * np.sin(k_ * .61 + seed * 3)[None]; n = len(zij)
    diep = np.zeros((H, W), int)
    for k in range(1, dik + 3): diep += ~la(k) if k > 1 else 0                                   # hoe dicht bij de onderkant van de rand
    onder = np.zeros((H, W), int); ho_ = np.zeros((H, W), int)
    for k in range(1, dik + 3): ho_ = np.where(la(k) & ~la(k - 1) & ~m & (ho_ == 0), k, ho_)
    ho_ = np.zeros((H, W), int); loop = np.zeros(W, int)
    for q in range(H): loop = np.where(z[q], loop + 1, 0); ho_[q] = loop
    t = np.clip(((.80 - l_) * n / 1.5).astype(int), 0, n - 1); t = np.where(ho_ > D[None] * .68, np.minimum(t + 1, n - 1), t); b[z] = np.array(zij)[t][z]
    if rots is not None:                                                                          # richel halverwege en een paar schuine breuken
        R = np.round(dik * .42 + .9 * np.sin(k_ * .09 + seed)).astype(int)[None]; q = z & (ho_ == R) & (np.sin(k_ * .11 + seed)[None] > -.2) & (D[None] > R + 1); q = heel(q, 7); b[q] = np.array(zij)[np.minimum(t + 1, n - 1)][q]; q = np.roll(q, 1, 0) & z & (u < .5); b[q] = np.array(zij)[np.maximum(t - 1, 0)][q]
        for X in rots: q = z & (np.abs(dx_(X) - (ho_ - D[None] / 2) * .35) < .6) & (ho_ > 1); b[q] = zij[-1]
    b[m] = top[1]; b[m & ~np.roll(m, 1, 0) & (yy < y)] = top[0]; b[m & ~np.roll(m, 1, 1) & (yy < y + e * .5)] = top[0]; r_ = m & ~np.roll(m, -1, 0) & (yy > y); b[r_] = top[0]; b[r_ & (u > .55)] = top[2]
    if frans is not None:
        c, L_ = frans; r = np.random.default_rng(seed); x0 = int(x - a); X = x0
        while X < x + a + 1:
            w_ = int(r.integers(4, 8)); d_ = r.uniform(.55, 1.) * L_
            for i in range(w_):
                q = z[:, (X + i) % W]; h_ = d_ * (1 - abs((i + .5) / w_ * 2 - 1) ** 1.6) + .6; j = q & (ho_[:, (X + i) % W] <= h_); ton = 0 if i < w_ * .4 else 1 if i < w_ - 1 else 2; ton = min(ton + (1 if (X + i - x) / a > .35 else 0), 2); b[j, (X + i) % W] = c[ton]
                e_ = q & (ho_[:, (X + i) % W] == int(h_) + 1) & ~j; b[e_, (X + i) % W] = zij[-1]
            X += w_
    return m, al


def sprietjes(b, x, y, h, c, n=5, plek=None):
    """polletje gras: brede, gebogen sprieten uit een punt, de buitenste achteraan; c = (licht, basis, donker)"""
    n = 3 if h < 5 else 5
    for u in ((-1, 1, 0) if n == 3 else (-1, 1, -.5, .5, 0)):
        l_ = h * (1 - .34 * abs(u)); ton = c[0] if u in (0, -.5) else c[1]
        for i in range(int(l_ * 3) + 1):
            f = i / (l_ * 3); X, Y = x + u * h * .18 + u * h * .62 * f ** 1.7, y - l_ * f; d = min(.12 * h + .1, 1.1) * (1 - f) ** .6
            for q in range(int(round(X - d)), int(round(X + d)) + 1):
                if 0 <= int(round(Y)) < H and (plek is None or plek[int(round(Y)), q % W]): b[int(round(Y)), q % W] = c[2] if f < .22 else ton if q <= X + .2 or f > .8 else c[1] if ton == c[0] else c[2]


def kei2(b, x, y, w_, h, c, sch, seed=1, barst=True):
    """gladde rivierkei: ronde bult met een afgevlakte kop, schaduw op de grond en een gebogen breuk met licht op de onderlip. c = 5 tinten; x = midden, y = voet"""
    b[(ell(x + w_ * .32, y, w_ * 1.12, max(1.6, h * .15)) < 1)] = sch; dx, dy = dx_(x) / w_, (yy - y + h * .46) / (h * .54); ho = np.arctan2(dy, dx); g_ = 1 + .05 * np.sin(ho * 2 + seed) + .035 * np.sin(ho * 3 + seed * 2.3)
    d = (np.abs(dx) ** 2.35 + np.abs(dy) ** 2.35) ** (1 / 2.35) / g_; m = (d < 1) & (yy <= y); k = d ** 1.5 / np.maximum(np.hypot(dx, dy), .01); nx, ny = dx * k, dy * k; q = np.hypot(nx, ny).clip(0, .999); l_ = nx * LI[0] + ny * LI[1] + np.sqrt(1 - q * q) * LI[2]
    t = tint(b, m, l_, c, (.86, .50, .08, -.34)); q = m & ~np.roll(m, -1, 0); b[q] = c + 4
    if barst:
        p = lijn(boog([(x + w_ * .02, y - h * .34), (x + w_ * .30, y - h * .42), (x + w_ * .52, y - h * .30), (x + w_ * .84, y - h * .40)], 10)) & m; b[p] = c + 4; q = np.roll(p, 1, 0) & m & ~p; b[q] = np.maximum(b - 1, c)[q]
    return m


def spriet2(b, pts, br, c, nerf=True):
    """grasblad als een gootje: links een lichte rand en een licht vlak, in het midden de nerf, rechts het vlak in de schaduw. c = lijst van 4 of 5 tinten"""
    p = np.array(boog(pts, 26)); t = np.linspace(0, 1, len(p)); rr = np.interp(t, np.linspace(0, 1, len(br)), br); ta = np.gradient(p, axis=0); ta /= np.maximum(np.hypot(*ta.T), 1e-6)[:, None]; best, u, tt, vl = np.full((H, W), 9.), np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W))
    for (x, y), (tx, ty), r_, q in zip(p, ta, rr, t):
        a, e = dx_(x), yy - y; d = np.hypot(a, e) / r_; k = d < best; best = np.where(k, d, best); u = np.where(k, (a * -ty + e * tx) / r_, u); tt = np.where(k, r_, tt); vl = np.where(k, -ty * LI[0] + tx * LI[1], vl)
    m = best < 1; s_ = np.where(vl < 0, 1, -1); u = u * s_; w = np.where(u < -.62, 0, np.where(u < -.02, 1, np.where(u < .62, 2, 3))); b[m] = np.array(c)[np.minimum(w, len(c) - 1)][m]                       # welke kant licht vangt, volgt de richting van het blad
    if nerf: q = m & (np.abs(u - .02) * tt < .5) & (tt > 2.4); b[q] = c[min(3, len(c) - 1)]
    return m


def paddo_onder2(b, x, voet, y0, a, e, hh, sb, hoed, st, stip, scheef, stippen):
    """paddenstoel van onderaf: duidelijke lamellen die naar de steel lopen, een dikke rand en een ronde hoed erboven"""
    cx = x + scheef; u = dx_(cx) / a; v = (y0 - yy) / hh; d = np.hypot(u, np.maximum(v, 0)); m = (d < 1) & (yy <= y0); nz = np.sqrt(np.clip(1 - d * d, 0, 1)); l_ = u * LI[0] - np.maximum(v, 0) * LI[1] + nz * .45; tint(b, m, l_, hoed, (.74, .44, .04, -.30))
    for h, w_, q in stippen: p = np.array([np.sin(h) * np.cos(w_), np.sin(w_), np.cos(h) * np.cos(w_)]); k = m & (u * p[0] + np.maximum(v, 0) * p[1] + nz * p[2] > np.cos(q)); b[k] = np.array(stip)[np.where(l_ > .5, 0, np.where(l_ > .05, 1, 2))][k]; q = np.roll(k, 1, 0) & m & ~k; b[q] = np.minimum(b + 1, hoed + 4)[q]
    o = np.hypot(u, (yy - y0) / e); on = o < 1; b[on] = hoed + 3; b[on & (yy > y0) & (u < .1)] = hoed + 2; b[on & (yy > y0) & (u < -.45)] = hoed + 1; b[on & ~np.roll(on, -1, 0)] = hoed + 4                                                 # de omgekrulde rand
    o = np.hypot(u / .93, (yy - y0 + .3) / (e * .84)); on = o < 1; ln = np.zeros((H, W), bool)
    for X, r0 in ((0, .32), (.21, .32), (.42, .34), (.64, .38), (.86, .46)):                     # lamellen: doorlopende stralen; aan de zijkant minder en korter, daar kijk je er langs
        for zx in (-1, 1):
            for zy in (-1, 1): Y = np.sqrt(1 - X * X); ln |= lijn([(cx + zx * X * a * .93 * r0, y0 - .3 + zy * Y * e * .84 * r0), (cx + zx * X * a * .93, y0 - .3 + zy * Y * e * .84)])
    b[on] = st + 1; b[on & ln] = st + 2; b[on & (o > .93) & (yy > y0)] = st; b[on & (o < .34)] = st + 2; b[on & (o < .34) & (yy < y0 + 1)] = st + 3; b[on & ~np.roll(on, 1, 0)] = st + 3
    buis2(b, [(x, voet - sb * .5), (x - 1.5, voet - (voet - y0) * .28), (x + scheef * .30 + 1, voet - (voet - y0) * .62), (cx, y0 + e * .16)], [sb * 1.30, sb * 1.08, sb * .84, sb * .74, sb * .86], st, (.84, .46, .04, -.36)); k = (np.abs(dx_(cx)) < sb * 1.1) & (yy < y0 + e * .8) & (yy > y0 - e * .4) & (b >= st) & (b <= st + 4) & (np.hypot(dx_(cx) / (sb * .9), (yy - y0 - 2) / 9) < 1); b[k] = np.minimum(b + 1, st + 4)[k]


def wieg(s, vak, maak, standen, volgorde, tempo, wacht, fase=0):
    """filmpje van een ding dat wiegt: maak(stand) geeft het hele beeld per tijd {0: .., 1: .., 2: ..}"""
    q = [maak(k) for k in standen]; s.film(vak, {t: [i[t] for i in q] for t in range(3)}, tempo, volgorde, wacht, fase)



# ---------------------------------------------------------------- Gnometopia, versie 2
def bult(b, x, y, a, e, licht_, sch, plek):
    """lage glooiing in de grond: lichte rug linksboven, zachte schaduw aan de voet rechtsonder"""
    m = ell(x, y, a, e) < 1; q = m & (ell(x - a * .10, y - 1.6, a * .98, e) >= 1) & (yy > y - e * .2) & plek; b[q] = sch
    u = dx_(x) / a; t = np.round(y - e * np.sqrt(np.clip(1 - u * u, 0, 1)) + 1.1 * np.sin(xx * .33 + x) * np.sin(xx * .11 + y)); q = (yy == t) & (u > -.86) & (u < -.02 + .2 * np.sin(x)) & plek; b[heel(q, 5)] = licht_      # een gebogen, onregelmatige rug


def bloemetje(b, x, y, c, hart, st, maat=1):
    """klein bloemetje op een steeltje; c = (licht, donker)"""
    v = (("....a....", "...aab...", ".aaabbaa.", "aabhhabbb", ".abhhbbb.", "...abb...", "..ab.bb..", "....s....", ".s..s..s.", "..ssss...", "....s....") if maat == 2 else (".aa.", "ahab", ".bb.", ".s..", ".ss.") if maat else ("aa", "ab", "s."))
    for j, q in enumerate(v):
        for i, k in enumerate(q):
            if k != '.' and 0 <= y - len(v) + 1 + j < H: b[y - len(v) + 1 + j, (x - len(q) // 2 + i) % W] = {'a': c[0], 'b': c[1], 'h': hart, 's': st}[k]


def feewereld_2():
    s = Scene('feewereld_2'); s.zacht = True; s.schaduw = [(214, 158, 214), (186, 96, 148), (62, 44, 112)]
    s.helling = [(0, (128, 168, 246), (92, 66, 162), (14, 14, 60)), (20, (190, 194, 252), (206, 108, 172), (40, 36, 110)), (40, (250, 220, 240), (255, 186, 146), (104, 82, 160)), (47, (255, 236, 232), (255, 222, 160), (134, 104, 172)),
                 (48, (240, 192, 234), (240, 152, 172), (100, 76, 152)), (74, (248, 208, 238), (244, 166, 180), (98, 76, 150)), (111, (232, 172, 220), (200, 104, 158), (68, 50, 118))]
    AV, NA = ((.96, .72, .70), (14, 0, 10)), ((.44, .42, .58), (0, 4, 30))
    kr = kls(s, [(255, 200, 236), (232, 146, 214), (192, 102, 194), (140, 72, 168), (90, 46, 126)], [(255, 178, 176), (232, 118, 162), (184, 78, 152), (126, 52, 136), (72, 30, 98)], [(164, 124, 196), (120, 84, 164), (88, 60, 138), (58, 40, 110), (32, 22, 76)])
    ve = kls(s, [(238, 212, 250), (228, 182, 236), (200, 154, 224), (176, 128, 210)], [(250, 178, 184), (232, 144, 176), (204, 112, 166), (170, 84, 154)], [(98, 82, 156), (80, 66, 138), (64, 50, 118), (50, 38, 102)])
    st = kls(s, [(232, 172, 122), (190, 124, 92), (136, 82, 78), (84, 46, 62)], AV, NA)
    gr = kls(s, [(255, 238, 250)], [(255, 206, 196)], [(148, 122, 188)]); vl = ve + 1; sch = ve + 2
    wa = kls(s, [(168, 210, 252), (122, 168, 232), (70, 86, 168)], [(238, 168, 192), (186, 118, 180), (94, 56, 134)], [(80, 98, 178), (56, 70, 150), (28, 30, 92)])
    rz = kls(s, [(255, 212, 234), (252, 154, 202), (232, 102, 170), (188, 60, 138), (122, 34, 102)], [(255, 186, 184), (248, 118, 152), (216, 74, 132), (164, 42, 112), (104, 24, 82)], [(238, 172, 230), (194, 112, 196), (150, 76, 166), (108, 48, 136), (62, 26, 92)])
    zl = kls(s, [(255, 226, 204), (254, 184, 158), (240, 136, 128)], AV, [(250, 204, 210), (214, 146, 180), (166, 98, 152)]); ZL = [zl, zl + 1, zl + 2, rz + 3, rz + 4]
    cr = kls(s, [(255, 254, 244), (248, 234, 206), (226, 200, 188), (182, 146, 164), (122, 90, 132)], [(255, 246, 208), (254, 212, 170), (224, 156, 150), (170, 102, 130), (112, 60, 106)], [(226, 226, 248), (172, 162, 208), (130, 118, 174), (86, 74, 138), (52, 40, 98)]); pa = cr
    go = kls(s, [(252, 206, 98)], AV, [(244, 198, 130)]); HA = [zl, go, zl + 2]
    gn = kls(s, [(206, 244, 128), (142, 212, 96), (82, 168, 88), (42, 116, 86), (24, 68, 70)], AV, [(126, 172, 156), (82, 132, 136), (52, 96, 118), (32, 64, 96), (14, 30, 62)])
    zg = s.k([(236, 250, 255), s.kleur[wa][0], s.kleur[wa][0]], [(255, 224, 200), s.kleur[wa][1], s.kleur[wa][1]], [(180, 200, 246), s.kleur[wa][2], s.kleur[wa][2]]); s.kring(zg, 3, 34)
    GR = (gn + 1, gn + 2, gn + 3); PG = (kr + 1, kr + 2, ve + 3)

    def teken(w1=0., w2=0., w3=0.):
        b = np.full((H, W), L); s.img = b; r = np.random.default_rng(6); nat = np.zeros((H, W), bool)
        # de bosrand in de verte: twee rijen ronde bomen, met een opening waar het pad het bos uit komt
        open_ = lambda x: abs((x - 94 + 128) % 256 - 128)
        for rij, (y0, a) in enumerate(((24, 10.5), (33, 9.))):
            for k in range(17):
                x = k * 15.06 + 7.5 * rij + r.uniform(-1.5, 1.5); o = open_(x)
                if o < 17 + 2 * (1 - rij): continue
                y = y0 + 11 * max(0, 1 - o / 62) + r.uniform(-2, 2); y = min(y, 38); q = a * r.uniform(.88, 1.1) * (.72 if o < 30 else 1)
                X = int(round(x)); 
                if rij == 0: trossen(b, [(x, y, q * .98, q * .92)], [ve, ve + 1], (.10,), (.045, 8), 0); b[(yy > y) & (yy < 48) & (np.abs(dx_(x)) < q * .9) & (b == L)] = ve + 1; continue
                y -= 1; b[int(y):48, np.arange(X - 1, X + 1) % W] = ve + 3; trossen(b, [(x, y, q * .84, q * .82)], [ve + 1, ve + 2, ve + 3], (.34, -.24), (.05, 7), 0)
        m = (yy >= 44 + np.round(1.2 * np.sin(xx * 2 * np.pi / 51.2))) & (yy < 48) & (np.abs(dx_(94)) > 15); b[m] = ve + 3; b[(yy >= 38) & (yy < 48) & ((b == L) | (b == ve + 1)) & (np.abs(dx_(94)) > 21) & (yy > 42)] = ve + 2                                    # donkere voet van het bos
        # de grond: lage heuvels met een lichte rand en schaduw aan de voet
        g = 48 + np.round(.9 * np.sin(np.arange(W) * 2 * np.pi / 42.7 + 1) + .8); m = (yy >= g[None]) & (yy < 52); b[(yy >= 46) & (yy < g[None]) & (b == L)] = ve + 3; b[m] = L; b[yy == g[None]] = gr
        for x, y, a, e in ((22, 60, 30, 6), (150, 53.5, 34, 4), (228, 58, 24, 5), (86, 92, 26, 5), (30, 106, 34, 9), (152, 100, 40, 9), (218, 92, 28, 6), (196, 112, 34, 8)): bult(b, x, y, a, e, gr, vl, b == L)
        # paarse bomen
        for x, y, a, sd, voet in ((154, 32, 10, 2, 50), (193, 32, 10, 4, 50), (173, 27, 13, 3, 51), (253, 28, 11, 6, 50), (51, 31.2, 9.5, 7, 50)):
            b[(ell(x + a * .6, voet + .4, a * 1.05, 2.0) < 1) & (yy >= HOR)] = sch; q = a * .17
            buis2(b, [(x - .5, voet), (x + .4, voet - 6), (x, y)], [q * 1.75, q * 1.05, q], st, (.70, .20, -.35), yy <= voet)
            boomkroon(b, x, y, a, [kr + k for k in range(5)], a > 12)
        # pad: kronkelt uit het bos om de vijver heen naar voren; een ondiepe geul met een lichte rand voor en schaduw achter
        c = np.array(boog([(97, 46), (90, 52), (68, 59), (43, 66), (37, 78), (61, 91), (112, 98), (160, 105), (200, 120)], 40)); br = lambda y: .9 + (y - 47) * .155; best = np.full((H, W), 9.)
        for x, y in c: best = np.minimum(best, np.hypot(dx_(x) / (br(y) * 1.5), (yy - y) / (br(y) * .72)))
        pad = (best + .06 * np.sin(xx * .31 + yy * .2) + .05 * np.sin(xx * .17 - yy * .5) < 1) & (yy >= HOR - 1) | (ell(55, 75, 13, 9) < 1); b[pad] = pa + 1; q = pad & ~np.roll(pad, 1, 0); b[q] = pa + 3; b[np.roll(q, 1, 0) & pad & (yy > 58)] = pa + 2; q = np.roll(pad, 1, 0) & ~pad & (yy > 52); b[q] = gr
        for x, y, a in ((66, 92, 3.4), (76, 95, 4.4), (72, 90, 2.4), (109, 99, 4.6), (120, 97, 3.2), (118, 103, 3.8), (161, 106, 4.6), (150, 103, 3), (41, 73, 2.6), (43, 78, 3.2), (60, 62, 2.)):
            q = np.roll(ell(x, y, a, a * .46) < 1, 1, 0) & pad; b[q] = pa + 3; q = (ell(x, y, a, a * .46) < 1) & pad; b[q] = pa + 2; q &= ell(x - .8, y - .7, a, a * .46) < 1; b[q] = pa                    # platte stenen in het pad, in groepjes
        # vijver: de achterwal geeft schaduw, vooraan een lichte zoom; keitjes langs de rand
        ho = np.arctan2((yy - 72) * 3.2, dx_(78)); g_ = 1 + .06 * np.sin(ho * 3 + 1) + .04 * np.sin(ho * 5); f = ell(78, 72, 27, 9.4) / g_; m = f < 1; oev = ell(78, 73, 30, 11.4) / g_ < 1; nat |= oev
        b[oev] = pa + 1; q = oev & ~np.roll(oev, -1, 0); b[q] = pa + 3; b[np.roll(q, -1, 0) & oev] = pa + 2; b[m] = wa; b[m & (ell(76, 75.2, 25.5, 9.4) / g_ >= 1)] = wa + 1; b[m & ~np.roll(m, 2, 0)] = wa + 2
        for x, y, l_ in ((62, 73, 6), (70, 69, 5), (80, 76, 8), (94, 72, 6), (86, 68, 4), (72, 78, 5)):
            for k in range(3):                                                           # golfje dat in drie stappen naar rechtsonder schuift
                for i in range(l_):
                    Y, X = y - 1 + k + (0 < i < l_ - 1), x + k + i
                    if b[Y, X] in (wa, wa + 1): b[Y, X] = zg + (k + x // 8) % 3
        for x, y, a in ((50, 69, 3.), (48, 73.5, 3.6), (53, 78.5, 3.8), (105, 77, 3.4), (109, 73, 3.0), (100, 80, 3.0), (60, 82, 3.0)):
            b[(ell(x + 1.4, y + 1.6, a * 1.05, a * .5) < 1) & ~m] = pa + 3; q, l_ = ronding(dx_(x) / a, (yy - y) / (a * .74)); tint(b, q < 1, l_, cr, (.80, .45, .0, -.42))
        # paars gras van de kaart in velden, met pollen; van achter naar voren
        def veld(x, y, a, e, h, n, sd):
            q = np.random.default_rng(sd); p = [(X, Y) for X, Y in zip(q.uniform(-1, 1, n * 6), q.uniform(-1, 1, n * 6)) if X * X + Y * Y < 1]; k_ = []
            for X, Y in p:
                if all(abs(X - u) * a > h * .95 or abs(Y - v) * e > 2.2 for u, v in k_): k_.append((X, Y))
                if len(k_) >= n: break
            for X, Y in sorted(k_, key=lambda v: v[1]):
                X, Y = x + X * a, int(y + Y * e)
                if not (pad | nat)[min(Y, H - 1), int(X) % W]: b[(ell(X + 1, Y, h * .62, 1.1) < 1) & ~pad & ~nat] = sch; sprietjes(b, X, Y, h * q.uniform(.85, 1.1), PG, 5)
        veld(28, 56, 17, 2.8, 4.9, 9, 1); veld(104, 59, 9, 2.2, 4.9, 4, 3); veld(118, 88, 12, 3., 9, 4, 4); veld(25, 97, 6, 2.5, 7, 2, 5)
        # reuzenbloemen
        for x, voet, y, r_, c_, dr, bl, w_ in ((123, 54, 21, 17, rz, .2, ((-1, -.55), (1, -.62)), w1), (227, 51, 24, 12, ZL, .5, ((-1, -.6), (1, -.5)), w2), (74, 53, 40, 7.5, ZL, .1, ((-1, -.5), (1, -.6)), w3)):
            b[(ell(x + r_ * .35, voet, r_ * .85, r_ * .11 + 1) < 1) & (yy >= HOR) & ~pad] = sch; k = r_ * .125 + .35
            buis2(b, [(x, voet), (x + 1.4 + w_ * .10, voet - (voet - y) * .4), (x + w_, y)], [k * 1.35, k, k * .9], gn, (.84, .40, -.05, -.5) if r_ > 14 else (.84, .30, -9, -9))
            for z, d in bl: l_ = r_ * .88; blad2(b, [(x, voet - 1), (x + z * l_ * .5, voet - 1 + d * l_ * .75), (x + z * l_ + w_ * .3, voet + d * l_ * .50)], r_ * .20, gn, r_ > 9)
            bloem2(b, x + w_, y + abs(w_) * .12, r_, c_, HA, draai=dr + w_ * .035, n=8 if r_ > 9 else 6)
        # strijdplekken: dikke graszoden, het paarse gras hangt over de rand
        for p_, sd in ((FOE, 9), (ME, 12)):
            m, al = plaat(b, p_, (gr, L, kr + 1), (st, st + 1, st + 2, st + 3), sch, sd, 8, .045, ((kr + 1, kr + 2, kr + 3), 5)); q = m & (b == L) & (ell(p_[0] - 5, p_[1] - 1.8, p_[2] - 3, p_[3] - 1.5) >= 1) & (yy > p_[1] - 6); b[q] = vl
        for x, y, n in ((136, 61, 3), (142, 63, 2), (214, 74, 3), (207, 76, 3), (220, 71, 2), (134, 71, 2), (100, 108, 3), (94, 110, 2), (30, 110, 3)): sprietjes(b, x, y, 3.6 + (y > 90), PG, n + 1)
        for x, y in ((226, 63), (221, 61)): bloemetje(b, x, y, (cr, vl), rz + 2, gn + 3)
        # grote paddenstoel en zijn kleintje
        b[(ell(36, 85.5, 25, 4) < 1)] = np.where(pad, pa + 2, sch)[ell(36, 85.5, 25, 4) < 1]; paddo2(b, 21, 86, 51, 22, rz, cr, [cr, zl, rz], (cr + 1, cr + 3), 1., 2.2, .78, .24, 5, stukken=[(-.72, .62, .25), (.02, .98, .26), (.62, .42, .27), (-.12, .22, .19), (1.12, .86, .22), (-1.28, .30, .2), (1.32, .22, .2), (.32, 1.45, .14)])
        b[ell(13, 104, 9, 1.9) < 1] = sch; paddo2(b, 8, 104, 17, 8.5, rz, cr, [cr, zl, rz], (cr + 1, cr + 3), 1., .8, .8, .26, 8, kraag=False, dik=.25, stukken=[(-.55, .62, .33), (.55, .5, .33), (.1, 1.25, .26)])
        # ronde struiken met bloesem
        for x, y, a in ((172, 99, 6.5), (204, 97, 4.6), (242, 59, 5), (138, 96, 4.6)):
            b[(ell(x + a * .5, y + .3, a * 1.35, a * .32) < 1)] = sch; trossen(b, [(x + a * .55, y - a * .36, a * .55, a * .44), (x - a * .55, y - a * .38, a * .6, a * .48), (x, y - a * .66, a * .72, a * .62)], gn, (.80, .42, .0, -.40), (.07, 7), 1, blad=.12)
            for u, v in ((-.7, -.55), (.05, -1.0), (.55, -.45), (-.1, -.35))[:4 if a > 5 else 3]: X, Y = int(x + u * a), int(y + v * a); b[Y, X:X + 2] = cr; b[Y + 1, X] = cr; b[Y + 1, X + 1] = vl
        # bloemperkjes in groepjes, vooraan groot
        for x, y, c_, k in ((186, 101, cr, 1), (193, 103, zl, 1), (218, 101, cr, 1)):
            if not pad[y, x]: b[y, (x + 1) % W] = sch; bloemetje(b, x, y, ((cr, vl) if c_ == cr else (rz + 1, rz + 3)), rz + 2 if c_ == cr else cr, gn + 3, k)
        # hoog paars gras rechts vooraan
        b[(ell(238, 113, 27, 7) < 1)] = sch
        for x, y, h, u in ((207, 109, 12, -.9), (216, 106, 17, -.5), (225, 104, 21, .35), (235, 105, 24, -.35), (246, 104, 22, .5), (255, 106, 19, -.3), (211, 112, 13, .5), (221, 110, 16, -.8), (230, 111, 18, .7), (241, 111, 19, -.7), (251, 112, 18, .8), (3, 112, 14, -.4), (217, 115, 12, .9), (237, 116, 14, .5), (246, 117, 13, -.6)):
            buis2(b, [(x, y + 2), (x + u * h * .10, y - h * .5), (x + u * h * .55, y - h * (1 - .18 * abs(u)))], [2.3, 2.5, 1.7, .4], [kr + 1, kr + 2, kr + 3, kr + 4], (.55, -.02, -.5))
        b[b == cr + 4] = ve + 3; s.anders = {}; zon(s, (92, 40, 8.5), (95, 7, 6), (cr, pa + 1), cr + 1)
        z = s.anders[1][40:48, 80:88]; z[z == 22] = 29                                                  # bloemrand voor de zon
        z = np.zeros((H, W), bool); z[32:40, 120:128] = True
        for v in (b, *s.anders.values()): v[z & (v == 35)] = 34                                            # onder de bloem past de donkerste steeltint niet in het palet
        return {0: b, **s.anders}
    q = [teken(k, k * .8, k * .6) for k in (0, 1, 2, 2.6, -1)]; s.img = q[0][0]; s.anders = {1: q[0][1], 2: q[0][2]}
    s.paletten = [[6, 7, 8, 9, 18, 19, 20, 21, 22, 23, 24, 25, 31, 33], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], [14, 15, 16, 17, 19, 20, 21, 26, 27, 28, 29, 37, 38, 39], [2, 3, 7, 8, 9, 14, 26, 27, 28, 29, 32, 33, 34, 35]]
    s.banden = [(0, 0, 0)]; s.deeltjes = WEG
    for vak, fase in (((104, 0, 40, 56), 0), ((208, 8, 40, 48), 40), ((64, 32, 24, 24), 90)):                     # de wind: af en toe wiegen de bloemen heen en terug
        s.film(vak, {t: [k[t] for k in q] for t in range(3)}, 10, [0, 1, 2, 3, 3, 2, 1, 0, 4, 4], 150, fase)
    return s



# ---------------------------------------------------------------- Hormiga Fields, versie 2
def druppelval(b, stap, x, y0, y1, dr, nat, grond):
    """een druppel die aan een bladpunt zwelt, valt en opspat; stap 0 = niets, dan 1 .. 12. dr = 4 tinten water, nat = donkere natte plek; grond = waar het nat mag worden"""
    def bol(X, Y, r_, punt=0.):
        dy = (yy - Y) / r_; k = np.where(dy < 0, np.clip(1 + dy / (1 + punt) * .9, .12, 1), 1) if punt else 1.; m = np.hypot(dx_(X) / r_ / k, np.where(dy < 0, dy / (1 + punt), dy)) < 1
        b[m] = dr + 1; b[m & (np.hypot(dx_(X + .5) / r_, (yy - Y + .6) / r_) > .78) & (dx_(X) + yy - Y > 0)] = dr + 2; b[m & ~np.roll(m, -1, 0)] = dr + 3; b[m & ~np.roll(m, -1, 1) & (yy > Y - r_ * .5)] = dr + 3; b[int(round(Y - r_ * .3)), int(round(X - r_ * .4))] = dr
        if r_ > 2: b[int(round(Y - r_ * .3)) - 1, int(round(X - r_ * .4))] = dr
    v = lambda a, e, c: b.__setitem__((ell(x, y1, a, e) < 1) & grond, c)
    if stap == 1: bol(x, y0 + 1, 1.3)
    elif stap == 2: bol(x, y0 + 2, 2.)
    elif stap == 3: bol(x, y0 + 3.4, 2.7, .7)
    elif stap in (4, 5, 6): bol(x, (y0 + 8, y0 + 20, y0 + 36)[stap - 4], 2.7, (.8, 1.1, 1.3)[stap - 4])
    elif stap == 7:
        v(5, 1.5, nat); q = (ell(x, y1 - 1, 3.6, 1.6) < 1); b[q] = dr + 1; b[q & ~np.roll(q, -1, 0)] = dr + 3; b[y1 - 2, x - 1:x + 1] = dr
    elif stap in (8, 9, 10):
        v((6, 7, 7)[stap - 8], (1.7, 2, 2)[stap - 8], nat); k = stap - 8
        if k < 2:
            for u in (-1, 1): buis2(b, [(x + u * 2, y1), (x + u * (3.4 + k), y1 - 2), (x + u * (4.4 + k * 1.6), y1 - 4 + k)], [1.2, 1., .6], [dr, dr + 1, dr + 2, dr + 3], (.8, .25, -.4))
        for u, h in (((-4, 7), (4, 8), (0, 6)), ((-6, 9), (6, 10), (1, 9)), ((-6, 4), (6, 5), (1, 3)))[k]: b[y1 - h:y1 - h + 2, x + u] = [dr, dr + 2]; b[y1 - h:y1 - h + 2, x + u + 1] = [dr + 1, dr + 3]
    elif stap == 11: v(7, 2, nat)
    elif stap == 12: v(4.4, 1.2, nat)


def krimpwereld_2():
    s = Scene('krimpwereld_2'); s.zacht = True; s.schaduw = [(150, 104, 72), (124, 62, 66), (34, 40, 76)]
    s.helling = [(0, (150, 214, 226), (128, 72, 140), (12, 18, 58)), (18, (206, 240, 206), (236, 128, 122), (24, 44, 94)), (38, (250, 252, 200), (255, 208, 126), (56, 92, 132)), (47, (244, 246, 176), (255, 226, 146), (74, 114, 144)),
                 (48, (206, 158, 106), (222, 136, 96), (74, 78, 116)), (72, (208, 158, 106), (212, 122, 90), (66, 70, 110)), (111, (172, 118, 82), (160, 82, 76), (42, 46, 88))]
    AV, NA = ((.94, .70, .62), (16, 0, 6)), ((.36, .44, .56), (0, 6, 28))
    ve = kls(s, [(216, 240, 158), (186, 224, 138), (156, 204, 126)], [(255, 206, 128), (240, 170, 110), (214, 138, 102)], [(72, 112, 140), (56, 92, 126), (44, 74, 110)])
    gn = kls(s, [(190, 236, 104), (126, 202, 84), (72, 160, 80), (36, 108, 76), (18, 66, 62)], [(246, 220, 104), (188, 180, 80), (120, 136, 78), (68, 94, 76), (34, 52, 64)], [(104, 164, 144), (64, 120, 124), (42, 86, 106), (24, 54, 82), (12, 30, 56)])
    ro = kls(s, [(255, 178, 144), (248, 106, 86), (218, 62, 68), (168, 36, 64), (98, 22, 50)], [(255, 164, 118), (240, 88, 78), (200, 48, 68), (144, 28, 64), (82, 16, 50)], [(190, 108, 142), (144, 62, 108), (108, 42, 90), (74, 26, 74), (38, 14, 52)])
    cr = kls(s, [(255, 254, 240), (246, 230, 202), (222, 194, 172), (176, 138, 134), (112, 78, 90)], [(255, 238, 196), (250, 200, 154), (214, 146, 130), (158, 92, 106), (92, 48, 76)], [(222, 228, 246), (166, 170, 204), (122, 122, 166), (80, 78, 128), (42, 40, 88)])
    rz = kls(s, [(255, 218, 230), (252, 168, 202), (232, 116, 168), (186, 70, 132), (112, 36, 90)], AV, [(192, 158, 206), (146, 108, 174), (106, 72, 144), (70, 44, 110), (36, 20, 72)])
    ks = kls(s, [(240, 236, 226), (204, 192, 184), (160, 146, 150), (112, 98, 116), (66, 56, 80)], AV, [(158, 168, 200), (114, 122, 162), (80, 84, 130), (52, 54, 98), (26, 28, 64)])
    aa = kls(s, [(244, 206, 148), (164, 112, 78), (112, 70, 60)], [(255, 186, 122), (156, 82, 74), (102, 48, 60)], [(104, 108, 144), (44, 48, 88), (26, 28, 62)])
    dr = kls(s, [(255, 255, 255), (186, 240, 246), (104, 196, 224), (46, 122, 168)], [(255, 250, 226), (255, 216, 186), (228, 148, 150), (146, 80, 126)], [(232, 244, 255), (150, 196, 232), (84, 134, 188), (30, 60, 120)])
    VE = [ve, ve + 1, ve + 2]; GN = [gn, gn + 1, gn + 2, gn + 3]; vx, vy = 140, -70

    def teken(stap=0):
        b = np.full((H, W), L); s.img = b
        # alles wijkt naar een punt hoog boven je: ver weg brede, lichte bladen met lucht ertussen
        def blad(x, voet, tot, br, c, krul, **k):
            u = (voet - tot) / (voet - vy); X = x + (vx - x) * u * .62; spriet2(b, [(x, voet), (x + (X - x) * .4 - krul * .5, voet + (tot - voet) * .4), (x + (X - x) * .78 + krul * .2, voet + (tot - voet) * .78), (X + krul, tot)], [br * .85, br, br * .74, .8], c, **k)
        for x, tot, br, kr in ((36, 6, 4.4, -7), (62, 20, 3.6, 6), (84, 12, 4, -6), (142, 14, 4.2, 7), (156, -20, 4.6, -5), (177, 4, 4.4, 8), (201, 10, 4, 7), (222, -10, 4.6, 6), (240, 8, 4.2, -8), (20, -12, 4.6, 8)): blad(x, 53, tot, br, VE, kr, nerf=False)
        for x, tot, br, kr in ((48, -12, 5.6, -7), (72, 26, 4.2, 9), (168, 16, 4.8, -9), (189, -18, 5.8, -8), (249, -8, 5.8, 8), (234, 24, 4.2, 8)): blad(x, 53, tot, br, GN, kr)
        # reuzenbloem van onderaf
        spriet2(b, [(208, 53), (205, 40), (208, 26), (216, 13)], [3, 2.6, 2.4, 2.4], GN, nerf=False); blad2(b, [(207, 50), (198, 40), (190, 43)], 3.4, gn); blad2(b, [(207, 50), (217, 40), (226, 44)], 3.4, gn)
        bloem2(b, 216, 13, 20, rz, [gn, gn + 1, gn + 2], kantel=.62, draai=.35)
        for k in range(5): a = .5 + k * 2 * np.pi / 5; buis2(b, [(216, 13), (216 + np.cos(a) * 5, 13 + np.sin(a) * 3), (216 + np.cos(a) * 9.5, 13 + np.sin(a) * 5.6)], [2.4, 2., .5], [gn, gn + 1, gn + 2, gn + 3], (.7, .15, -.4))
        buis2(b, [(207, 30), (210, 21), (216, 13)], [2.4, 2.4, 2.4], gn)
        # de grond: een opgeworpen randje aarde waar alles achter wortelt, daarna lage glooiingen
        k_ = np.arange(W); g = np.round(49 + 1.3 * np.sin(k_ * 2 * np.pi / 64 + 1) + 1.0 * np.sin(k_ * 2 * np.pi / 25.6))[None]; m = yy >= g; b[m] = L; b[yy == g] = aa; q = (yy > g + 2) & (yy <= g + 3 + np.round(np.sin(k_ * 2 * np.pi / 42.7))[None]); b[heel(q & (np.sin(k_ * 2 * np.pi / 85.3 + 1)[None] > -.4), 7)] = aa + 1
        vrij = lambda: (b == L) & (yy > 50)
        for x, y, a, e in ((52, 62, 40, 6), (128, 60, 26, 5), (232, 61, 30, 5), (92, 84, 34, 8), (30, 98, 40, 9), (170, 101, 44, 8), (236, 98, 34, 9)): bult(b, x, y, a, e, aa, aa + 1, vrij())
        b[(ell(114, 60, 27, 3.8) < 1) & m] = aa + 1
        # reuzenpaddenstoel van onderaf
        paddo_onder2(b, 98, 61, 14, 44, 10.2, 25, 7.4, ro, cr, [cr, cr + 1, cr + 2], 4, [(-.95, .50, .24), (-.05, .62, .30), (.80, .46, .26)])
        b[(ell(133, 57, 6, 1.4) < 1)] = aa + 1; spriet2(b, [(130, 56.5), (131.5, 45), (128, 33.5), (119, 33), (112, 42)], [2.8, 2.8, 2.6, 2., .7], GN, nerf=False)                       # wortelt achter het blad in de aarde
        # strijdplekken: een aardkluit met een groot afgevallen blad erop; de nerven liggen als ribbels op het blad
        for p_, sd in ((FOE, 9), (ME, 12)):
            vl, al = plaat(b, p_, (gn, gn + 1, gn + 1), (gn + 2, gn + 2, gn + 3, gn + 4), aa + 1, sd, 6, .055); X, Y, a, e = p_; q = np.zeros((H, W), bool); mid = lambda u: Y + e * .10 * np.sin(u * 2.4); bi = vl & (schijf(p_) < .93)
            for u in np.linspace(-.92, .9, 400): q[min(int(round(mid(u))), H - 1), int(X + u * a) % W] = True
            for u in (-.66, -.34, -.02, .30, .60):
                for zij in (-1, 1): q |= lijn(boog([(X + u * a, mid(u)), (X + (u + .13) * a, Y + zij * e * .42), (X + (u + .30) * a, Y + zij * e * .86)], 8))
            for i in (2, 1): z = np.roll(q, i, 0) & bi & ~q; b[z] = gn + 2
            b[q & bi] = gn; z = vl & (ell(X - 3, Y - 1.6, a - 2, e - 1) >= 1) & (yy > Y) & ~q; b[z] = gn + 2; b[vl & ~np.roll(vl, -1, 0) & (yy > Y)] = gn
        # keien
        for x, y, w_, h, sd in ((27, 80, 22, 27, 1), (54, 86, 9, 9.5, 3), (218, 105, 14, 15, 5), (196, 107, 6, 6, 2), (72, 64, 5.4, 5, 4)): kei2(b, x, y, w_, h, ks, aa + 1, sd, w_ > 10)
        # aardkorrels in hoopjes bij de keien en de steel, vooraan groter
        for x, y, r_ in ((84, 63, 2.2), (88, 65, 1.7), (80, 66, 1.6), (64, 88, 2.6), (69, 86, 1.8), (70, 90, 2.), (236, 106, 3.), (242, 104, 2.2), (231, 109, 2.2), (138, 98, 3.), (145, 101, 2.4), (139, 103, 2.), (182, 92, 2.4), (187, 94, 1.8)):
            b[ell(x + 1.2, y + r_ * .7, r_ * 1.2, r_ * .55) < 1] = aa + 2; q, l_ = ronding(dx_(x) / r_, (yy - y) / (r_ * .85)); tint(b, q < 1, l_, [aa, aa + 1, aa + 2], (.52, -.25))
        # kiemplantjes
        for x, y, h in ((160, 107, 12), (174, 104, 8), (84, 84, 9)):
            b[ell(x + 3, y, 6, 1.4) < 1] = aa + 1; buis2(b, [(x, y), (x + .8, y - h * .5), (x + .4, y - h)], [1.5, 1.1, .9], GN, (.7, .1, -.4))
            for z, d in ((-1, -.50), (1, -.42)): blad2(b, [(x + .4, y - h), (x + z * h * .42, y - h + d * h), (x + z * h * .92, y - h + d * h * .5)], h * .23, gn, h > 10)
        # grasblad vooraan dat overbuigt
        spriet2(b, [(2, 116), (-4, 76), (8, 40), (32, 30), (52, 42)], [6, 7.6, 7, 4.6, .8], GN + [gn + 4])
        druppelval(b, stap, 112, 42, 92, dr, aa + 1, vrij() | (b == aa + 1))
        s.anders = {}; zon(s, (131, 39, 8), (18, 8, 6), (cr, aa), cr + 1, False)
        for v in (b, *s.anders.values()): z = v[16:24, 56:72]; z[(z == 4) | (z == 5)] = 6                    # slagschaduw van de hoed op de spriet (en zo past de rode hoedrand in het palet)
        return {0: b, **s.anders}
    q = [teken(k) for k in range(13)]; s.img = q[0][0]; s.anders = {1: q[0][1], 2: q[0][2]}
    s.paletten = [[1, 2, 3, 4, 5, 6, 7, 14, 19, 20, 21, 22, 23, 29], [4, 5, 6, 15, 16, 17, 18, 29, 30, 31, 32, 33, 34, 35], [1, 2, 3, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18], [1, 2, 4, 5, 6, 7, 8, 24, 25, 26, 27, 28, 29, 30]]    # gezocht: minste vervangen pixels
    s.banden = [(0, 0, 0)]; s.deeltjes = WEG
    s.film((104, 40, 16, 56), {t: [k[t] for k in q] for t in range(3)}, 6, [1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 12], 200)                    # eens in de vijf seconden valt er een druppel van de bladpunt
    return s



# ---------------------------------------------------------------- Shroomville, versie 2
def wand2(b, pts, seed, c, basis=.55, dik=8., breed=15., bol=1.6, vv=None, ruw=1.3, vorm=None):
    """rotsmassa met doorlopende richels en breuken (zoals de wanden van kloven_2); c = lijst tinten, licht .. donker. Randen linksboven vangen licht, rechtsonder schaduw"""
    m = omtrek(pts, seed, ruw) if vorm is None else vorm; n = len(c); t = gelaagd(m, yy + xx * .12 if vv is None else vv, seed, dik, breed, basis, bol, n); b[m] = np.array(c)[t][m]
    q = m & ~np.roll(m, 1, 1); q &= np.roll(q, 1, 0) | np.roll(q, -1, 0); b[q] = np.array(c)[np.maximum(t - 1, 0)][q]; q = m & ~np.roll(m, -1, 1); b[q] = np.array(c)[np.minimum(t + 1, n - 1)][q]
    q = m & ~np.roll(m, -1, 0) & (yy < H - 1); b[q] = c[-1]
    return m


def kegel(b, x, y, l_, w_, c, bocht=0., op=False):
    """druipsteen: taps toelopend, met ringen waar het water langs liep; hangt van y naar beneden (of staat: op)"""
    z = -1 if op else 1; pts = [(x, y), (x + bocht * .4, y + z * l_ * .45), (x + bocht, y + z * l_)]; m = buis2(b, pts if op else pts, [w_, w_ * .66, w_ * .40, .5], c, (.62, .18, -.32))
    return m


def zwammenrijk_2():
    s = Scene('zwammenrijk_2'); s.zacht = True; s.schaduw = [(30, 128, 136)] * 3; D3 = lambda q: s.k(q, q, q)
    s.helling = [(y, c, c, c) for y, c in ((0, (34, 20, 74)), (20, (62, 40, 122)), (38, (110, 82, 186)), (47, (150, 124, 222)), (48, (108, 244, 184)), (66, (84, 228, 170)), (86, (56, 196, 160)), (111, (30, 140, 146)))]
    ro = D3([(172, 142, 230), (124, 98, 198), (86, 64, 160), (56, 40, 118), (30, 18, 72)])
    vr = D3([(122, 98, 196), (96, 74, 170), (74, 54, 142)])
    cr = D3([(250, 246, 255), (220, 208, 246), (178, 160, 224), (128, 108, 188), (78, 58, 138)])
    rd = D3([(255, 190, 170), (252, 124, 128), (226, 72, 112), (172, 38, 102), (100, 20, 82)])
    bl = D3([(196, 252, 255), (108, 220, 250), (56, 164, 232), (36, 104, 196), (32, 54, 134)])
    pa = D3([(236, 208, 255), (192, 152, 250), (146, 104, 224), (104, 68, 178), (62, 38, 122)])
    st = D3([(248, 255, 200), (206, 242, 150), (140, 196, 122)])
    val = D3([(240, 255, 240), (176, 250, 220), (112, 226, 194), (64, 180, 174)])
    kg = D3([(150, 250, 190), (62, 186, 146)]); oe = D3([(214, 255, 196), (24, 96, 126)]); sch = oe + 1
    RO = [ro + k for k in range(5)]; VR = [vr, vr + 1, vr + 2]
    fall = lambda q: 118 + 2. * np.sin(q * .05 + 1) - q * .035; rech = lambda q: 133.5 + 1.6 * np.sin(q * .07) + q * .045

    def teken(fase=0.):
        b = np.full((H, W), L); s.img = b; k_ = np.arange(W)
        # ver weg, in de nevel boven het meer: zuilen en de achterkant van de grot
        wand2(b, [(-8, -6), (262, -6), (262, 14), (236, 18), (214, 13), (192, 20), (172, 13), (158, 19), (112, 22), (98, 13), (80, 20), (60, 14), (40, 22), (-8, 18)], 5, VR, .50, 7, 14, 1.2)
        for x, w0, w1, wm, sd in ((62, 11, 8, 4.6, 3), (92, 7, 6, 2.8, 4), (170, 11, 9, 5, 6), (190, 7, 6, 3, 8)):
            y = np.arange(H); u = np.clip((y - 10) / 38, 0, 1); hw = wm + (w0 - wm) * (1 - u) ** 2.4 + (w1 - wm) * u ** 3 + .5 * np.sin(y * .5 + sd); cx = x + 1.8 * np.sin(y * .09 + sd); f = ((xx - cx[:, None] + W / 2) % W - W / 2) / hw[:, None]; m = (np.abs(f) < 1) & (yy >= 6) & (yy < 49)
            wand2(b, None, sd + 60, VR, .62, 10, 12, .9, vorm=m); q = m & (f > .30); b[q] = np.minimum(b + 1, vr + 2)[q]; q = m & (f > .78); b[q] = vr + 2; q = m & (f < -.45); b[q] = np.maximum(b - 1, vr)[q]
        # dichtbij: het plafond en de rotsmassa's links, om de waterval en rechts
        wand2(b, [(-8, -8), (262, -8), (262, 8), (246, 9), (232, 6), (216, 10), (202, 7), (186, 11), (164, 6), (150, 9), (108, 9), (88, 5), (70, 9), (50, 6), (30, 10), (-8, 8)], 21, RO, .30, 6, 17, 1.2)
        wand2(b, [(-8, -8), (30, -8), (34, 6), (30, 16), (35, 24), (31, 34), (38, 42), (42, 51), (-8, 52)], 45, RO, .50, 9, 17, 1.5)
        wand2(b, [(208, 14), (214, -8), (262, -8), (262, 52), (196, 52), (199, 44), (208, 40), (206, 30), (212, 23)], 31, RO, .46, 9, 16, 1.5)
        wand2(b, [(104, -8), (150, -8), (147, 8), (150, 18), (145, 28), (149, 38), (154, 51), (100, 51), (106, 40), (103, 28), (108, 16)], 12, RO, .55, 8, 13, 1.5)
        for x, l_, w_, z in ((43, 18, 4.8, 1), (53, 10, 3.4, -1), (79, 15, 4.2, 1), (88, 8, 2.8, 0), (162, 13, 3.8, 1), (178, 19, 4.6, -1), (170, 8, 2.8, 0)): kegel(b, x, 6, l_, w_, RO[1:], z)
        # oever achteraan: een richel van boven gezien, met een lichte rand
        g = np.round(46.4 + .9 * np.sin(k_ * 2 * np.pi / 51.2 + 1) + .7 * np.sin(k_ * 2 * np.pi / 23.3))[None]; o = np.round(50.2 + .9 * np.sin(k_ * 2 * np.pi / 36.6) + .6 * np.sin(k_ * 2 * np.pi / 17.1))[None]
        m = (yy >= g) & (yy <= o); b[m] = ro + 2; b[m & (yy == g)] = ro + 1; b[m & (yy >= o - 1)] = ro + 4; b[(yy == o + 1)] = oe; q = (yy > o + 1) & (yy <= o + 3) & (np.sin(k_ * .19)[None] > -.3); b[q] = sch
        # waterval: water dat uit een donkere spleet over de rotsrand buigt; lange banen lopen van boven naar beneden door en schuiven in zes beelden omlaag
        gat = (np.hypot(dx_(126.5) / 14.5, (yy - 12.5) / 7.5) < 1 + .05 * np.sin(xx * .7 + 1)); z = (np.roll(gat, -1, 0) | np.roll(gat, -1, 1)) & ~gat; b[z] = ro + 1; b[gat] = ro + 4; z = np.roll(gat, 1, 1) & ~gat; b[z] = ro + 3
        Y = np.arange(H, dtype=float)[:, None]; v = np.clip(Y - 11, 0, 60); li = 119 - 4.6 * (1 - np.exp(-v / 9)) + 1.3 * np.sin(Y * .17) + .7 * np.sin(Y * .41 + 1) - v * .03; re = 133 + 4.4 * (1 - np.exp(-v / 7)) + 1.2 * np.sin(Y * .13 + 2) + .8 * np.sin(Y * .36) + v * .035
        lip = 11 + np.round(3.2 * np.abs((xx - 126) / 9.) ** 2.2); m = (xx >= li) & (xx <= re) & (yy >= lip) & (yy < 53); u = (xx - li) / (re - li)
        for q, d in ((np.roll(m, -1, 1) | np.roll(m, -2, 1), 3), (np.roll(m, 1, 1) | np.roll(m, 2, 1) | np.roll(m, 3, 1), 4)): z = q & ~m & (yy < 48) & (yy > 14); b[z] = ro + d
        w = np.sqrt(np.maximum(Y - 6, 0)) * .26; uu = u + .016 * np.sin(2 * np.pi * (w * 2 - fase)) * np.clip(v / 12, 0, 1); t = np.full((H, W), 1)
        for rand_, kl in ((.09, 0), (.24, 1), (.30, 2), (.37, 1), (.55, 0), (.61, 2), (.76, 1), (.82, 0), (.90, 2)): t = np.where(uu >= rand_, kl, t)                                # vaste banen over de hele hoogte
        t = np.where(uu >= .955, 3, t)
        for x0, br, f0, dl, kl in ((.14, .055, .0, .62, 1), (.46, .06, .35, .60, 1), (.33, .05, .60, .55, 0), (.69, .06, .15, .62, 0), (.27, .04, .85, .5, 1), (.86, .045, .5, .55, 1)):
            a_ = (w - fase - f0) % 1; dik_ = br * (re - li) * np.sqrt(np.clip(np.sin(np.pi * np.clip(a_ / dl, 0, 1)), 0, 1)); t = np.where((np.abs(uu - x0) * (re - li) < dik_) & (a_ < dl), kl, t)                       # lange, spitse golven die door de banen zakken
        
        for _ in range(2):                                                                               # geen losse spikkels in het water
            for q in range(4): z = m & (t == q); los = z & ~heel(z, 9); t = np.where(los, np.where(q < 3, q + 1, 2) if q == 0 else 1, t)
        t = np.where(yy == lip, 0, np.where(yy < lip + 3, np.maximum(t, 1), t)); b[m] = (val + t)[m]; z = (yy == lip - 1) & (np.abs(dx_(126)) < 7); b[z] = val + 2; z = (yy == lip - 2) & (np.abs(dx_(126)) < 5); b[z] = val + 3
        # schuim: bollen die opzwellen en wegzakken
        sb_ = lambda i: np.sin(2 * np.pi * (fase + i * .382)); trossen(b, [(x, y - .8 * sb_(i), a * (1 + .10 * sb_(i)), a * .66 * (1 + .10 * sb_(i))) for i, (x, y, a) in enumerate(((118, 51, 5), (137, 51, 5), (127, 50, 6), (122, 52, 5), (132, 52, 5), (117, 53.4, 3.6), (139, 53.4, 3.6), (127, 53.4, 4.4)))], val, (.60, .16, -.40), (.03, 5), 1)
        # eilandjes en strijdplekken: afgebroken rotsplaten in het lichtgevende water
        def rotsplaat(p, sd, dik, br):
            vl, al = plaat(b, p, (ro, ro + 1, ro + 1), (ro + 1, ro + 2, ro + 3, ro + 4), sch, sd, dik, .055, None, br); x, y, a, e = p
            q = vl & (ell(x - a * .10, y - e * .20, a * .92, e * .88) >= 1) & (yy > y - e * .5) & (b == ro + 1); b[q] = ro + 2
            q = np.zeros((H, W), bool)
            for i in (1, 2): z = np.concatenate([np.zeros((i, W), bool), al[:H - i]]); q |= z | np.roll(z, 1, 1) | np.roll(z, -1, 1)
            q &= ~al & (yy > y); b[np.roll(q, 2, 0) & ~al & (yy > y) & (b == L)] = sch; b[q] = sch; z = np.concatenate([np.zeros((1, W), bool), al[:H - 1]]) & ~al & (yy > y); b[z & (np.sin(xx * .45 + sd) > -.75)] = oe
            return vl
        A = rotsplaat((86, 63, 18, 4.6), 1, 5, (76, 95)); B_ = rotsplaat((12, 90, 40, 9.4), 2, 7, (34, 44)); C_ = rotsplaat((206, 101, 25, 5.4), 4, 5, (194, 214))
        F_ = rotsplaat(FOE, 9, 8, (128, 150, 171, 205, 224)); M_ = rotsplaat(ME, 12, 8, ())
        # rots bovenop: een paar platte treden en losse stenen in groepjes
        for x, y, a, e, vl in ((146, 60, 15, 3), (212, 70, 14, 3.2), (182, 75, 12, 1.8)) and ((146, 61, 14, 2.6, F_), (211, 70, 13, 3., F_), (52, 107, 15, 2.6, M_), (92, 110, 12, 2.4, M_)):
            z = (ell(x, y + 1.2, a, e) / (1 + .10 * np.sin(np.arctan2(yy - y, dx_(x)) * 5 + x)) < 1) & vl; b[z] = ro + 3; z = (ell(x, y, a, e) / (1 + .10 * np.sin(np.arctan2(yy - y, dx_(x)) * 5 + x)) < 1) & vl; b[z] = ro + 1; b[z & ~np.roll(z, 1, 0)] = ro
        for x, y, w_ in ((140, 72, 3.4), (145, 74, 2.4), (224, 62, 3.2), (219, 60, 2.2), (30, 108, 3.4), (36, 109, 2.4), (224, 101, 3), (2, 86, 3.)): kei2(b, x, y, w_, w_ * 1.5, ro, ro + 3, x, False)
        # paddenstoelen: elk met een eigen bocht
        lam = (cr + 1, cr + 3)
        b[ell(33, 91, 20, 3.4) < 1] = np.where(B_, ro + 3, b)[ell(33, 91, 20, 3.4) < 1]; paddo2(b, 16, 92, 55, 26, rd, cr, st, lam, 5, -3.4, .72, .26, 5, stukken=[(-.80, .55, .23), (-.02, .92, .25), (.55, .38, .26), (-.20, .20, .17), (1.05, .80, .22), (-1.30, .26, .2), (1.25, .18, .2), (.2, 1.45, .13)], dik=.25)
        b[(ell(96, 63.4, 10, 1.8) < 1) & A] = ro + 3; paddo2(b, 85, 64, 28, 14, pa, cr, st, lam, 3, -2.4, .76, .26, 3, kraag=False, stukken=[(-.75, .55, .27), (.10, .85, .30), (.75, .35, .30), (-.12, .15, .20), (1.3, .7, .22)], dik=.24)
        q = (ell(222, 48, 24, 3) < 1) & (yy < 50); b[q] = ro + 3; paddo2(b, 224, 48, 36, 18, bl, cr, st, lam, -4, 2.6, .74, .26, 9, stukken=[(-.85, .50, .25), (-.10, .90, .27), (.55, .36, .28), (-.22, .16, .18), (1.15, .70, .22)], dik=.24)
        for x, y, h, br, c_, sf in ((45, 92, 9, 4.6, rd, 1), (52, 94, 6, 3.2, rd, .5), (196, 103, 8, 4.2, rd, -1), (99, 65, 6, 3.4, pa, .8), (241, 49, 9, 4.6, bl, 1), (205, 49, 7, 3.6, bl, -1)):
            b[(ell(x + 2, y, br, 1.1) < 1) & (b != L)] = ro + 3; paddo2(b, x, y, h, br, c_, cr, st, lam, sf, .4, .85, .28, 1, kraag=False, dik=.30, stukken=[(-.55, .6, .38), (.55, .5, .36)])
        # lichtgevend gras in groepjes
        for x, y, h in ((75, 63, 5), (71, 62, 4), (36, 97, 8), (30, 96, 6), (213, 103, 6), (218, 104, 5), (156, 50, 6), (162, 50, 5), (62, 50, 5), (232, 68, 5), (120, 66, 4.6), (105, 110, 6)): sprietjes(b, x, y, h, (oe, kg, kg + 1))
        for y in range(1, H - 1):                                                                # geen losse donkere stipjes
            for x in np.nonzero((b[y] >= ro + 3) & (b[y] <= ro + 4))[0]:
                if not (b[y - 1:y + 2, np.arange(x - 1, x + 2) % W] == b[y, x]).sum() > 1: b[y, x] = b[y + 1, x]
        return b
    q = [teken(k / 6) for k in range(6)]; s.img = q[0]; b = s.img
    golfjes(s, ~PLAT, oe, 32, 4, (16, 14), ((56, 80), (80, 112)), oog=.75, mag=(*RO, oe, oe + 1, kg, kg + 1))
    s.paletten = [[2, 3, 4, 5, 9, 10, 11, 12, 19, 20, 21, 22, 29, 30], [2, 3, 4, 5, 10, 14, 15, 16, 17, 25, 26, 29, 30, 31], [1, 2, 3, 4, 5, 6, 7, 8, 36, 37, 38, 39, 40, 41], [1, 2, 3, 4, 5, 10, 32, 33, 34, 35, 38, 39, 42, 43]]    # gezocht: minste vervangen pixels
    s.film((112, 0, 32, 56), q, 8)                                      # de val stroomt echt: zes beelden, daarna sluit het patroon weer aan
    s.banden = [(0, 0, 0)]; s.deeltjes = (2, -3, 2, 6, [(210, 255, 170)] * 3)
    return s



# ---------------------------------------------------------------- Cloud Concourse, versie 2
WG = (.52, .12, -.28, -.60)


LW = np.array([-.30, -.80, .52])                                            # wolken krijgen het licht meer van boven: witte koppen, schaduw onderin


def pluis(b, bol, c, g=WG, sch=1):
    return trossen(b, bol, c, g, (.02, 5), sch, li=LW)


def koppenrij(b, koppen, c, diep):
    """rij bolle wolkenkoppen (x, y, straal): de lichte kop volgt de bolling van elke kop, daaronder een effen flank en een schaduw die tot de onderrand doorloopt"""
    def rij(dy, k, op=0): return np.any([(np.hypot(dx_(x + op), (yy - y - dy) * 1.12) < r * k) | ((np.abs(dx_(x + op)) < r * k) & (yy > y + dy)) for x, y, r in koppen], 0)
    b[rij(0, 1)] = c[0]; b[rij(diep, .97, .8)] = c[1]; b[rij(diep * 1.75, .93, 1.6)] = c[2]


def wolkplaat(b, p, c, seed, maten, diep=2, golf=.05, zak=1.):
    """wolkeneiland: een zacht bovenvlak met daaronder dikke, ongelijke wolkenkoppen; elke rij lager ligt verder in de schaduw. c = 5 tinten (wit .. diep), maten = stralen van de koppen langs de voorrand"""
    x, y, a, e = p; n = len(maten); q_ = np.array(maten, float); z = np.linspace(np.pi, 0, 400); lg = np.r_[0, np.cumsum(np.hypot(np.diff(np.cos(z) * (a - 4)), np.diff(np.sin(z) * e)))]; som = np.r_[0, np.cumsum(q_)] / q_.sum()
    h = np.interp((som[1:] + som[:-1]) / 2 * lg[-1], lg, z); br = lg[-1] / (2 * q_.sum()) * 1.16                                    # koppen staan langs de rand op gelijke booglengte en overlappen elkaar net
    for k in range(diep, 0, -1):                                                  # lagere koppen hangen tussen de voorste in, in de schaduw
        bol = [(x + np.cos((h[i] + h[i + 1]) / 2) * (a - 4 - 7 * k), y + np.sin((h[i] + h[i + 1]) / 2) * e + (3.4 + 3.0 * k) * zak, (q_[i] + q_[i + 1]) * .5 * br * 1.05, (q_[i] + q_[i + 1]) * .5 * .95) for i in range(n - 1) if k == 1 or 0 < i < n - 2]
        pluis(b, bol, [c[3], c[3], c[4]], (.50, -.02), 0)
    bol = [(x + np.cos(h[i]) * (a - 3), y + np.sin(h[i]) * (e - 1) + q_[i] * .26 * np.sin(h[i]), q_[i] * br, q_[i] * .92) for i in range(n)]
    ach = []
    for i, z in enumerate(np.linspace(np.pi + .22, 2 * np.pi - .22, max(5, n // 2 + 2))): q = q_[(i * 2) % n] * .62; ach.append((x + np.cos(z) * (a - q), y + np.sin(z) * (e - q * .25), q * 1.5, q * .66))
    pluis(b, ach, c); pluis(b, sorted(bol, key=lambda v: -v[3]), [c[0], c[0], c[2], c[3], c[3]], (.40, .08, -.36, -.9), 0); ho = np.arctan2((yy - y) / e, dx_(x) / a); f = ell(x, y, a - 2, e - .6) / (1 + golf * (.5 * np.sin(ho * 3 + seed) + .5 * np.sin(ho * 7 + seed)))
    m = f < 1; b[m] = c[1]; b[m & (ell(x, y - 1.4, a - 2, e - .6) >= 1) & (yy > y)] = c[0]
    return m


def welving(b, x, y, a, c, plek):
    """lage bult in een wolkenvlak: witte rug, zachte schaduw eronder"""
    e = a * .34; m = ell(x, y, a, e) < 1; q = m & (ell(x - a * .12, y - 1.3, a, e) >= 1) & (yy >= y) & plek; b[q] = c[2]; q = m & (ell(x + a * .10, y + 1.2, a, e) >= 1) & (yy < y) & plek; b[q] = c[0]


def doos(b, cx, by, X0, X1, Y0, Y1, Z0, Z1, boven, voor, zij, kx=.42, ky=.30):
    """blok in schuin perspectief: bovenvlak, voorkant en rechterzijkant elk een eigen tint. Geeft de maskers"""
    P = lambda X, Y, Z: (cx + X + kx * Z, by - Y - ky * Z)
    t = vlak([P(X0, Y1, Z0), P(X1, Y1, Z0), P(X1, Y1, Z1), P(X0, Y1, Z1)]); z = vlak([P(X1, Y0, Z0), P(X1, Y1, Z0), P(X1, Y1, Z1), P(X1, Y0, Z1)]); v = vlak([P(X0, Y0, Z0), P(X1, Y0, Z0), P(X1, Y1, Z0), P(X0, Y1, Z0)])
    b[t] = boven; b[z] = zij; b[v] = voor; return t, v, z


def tempel2(b, cx, by, c, gd, deur):
    """trappiramide in schuin perspectief: elke laag met een bovenvlak, een voorkant en een zijkant in de schaduw, een uitstekende trap met treden en een heiligdom met gouden dak.
    c = 5 tinten steen (licht .. contour), gd = 3 tinten goud"""
    lagen = ((24, 6), (19.5, 6), (15, 5), (10.5, 5)); Y = 0
    for i, (w_, h) in enumerate(lagen):
        t, v, z = doos(b, cx, by, -w_, w_, Y, Y + h, -w_ * .62, w_ * .62, c[0], c[1], c[3]); yt = by - Y - h + .30 * w_ * .62; xl = cx - w_ - .42 * w_ * .62
        k = v & ~np.roll(v, 1, 0); b[k] = c[0]; k = v & ~np.roll(v, -1, 0); b[k] = c[3]; r_ = int(round(yt + h / 2)); b[v & (yy == r_)] = c[2]                               # lichte bovenrand, donkere voet, een voeg
        for j, x in enumerate(np.arange(xl + 4 + (i % 2) * 2, xl + 2 * w_ - 1, 7)): b[v & (xx == int(x)) & (yy > yt) & (yy < r_)] = c[2]; b[v & (xx == int(x + 3.5)) & (yy > r_) & (yy < r_ + h / 2 - .6)] = c[2]
        b[z & (np.roll(z, 1, 0) == 0)] = c[2]; b[z & ~np.roll(z, -1, 0)] = c[4]; Y += h
        if i < 3:
            n = lagen[i + 1][0]; P = lambda X, Z: (cx + X + .42 * Z, by - Y - .30 * Z); s_ = vlak([P(n, -n * .62), P(n + 4, -n * .62), P(n + 4, n * .5), P(n, n * .62)]) & t; b[s_] = c[2]                                          # slagschaduw van de laag erboven
    # trap: steekt naar voren uit; per trede een licht bovenvlak en een donkere stootkant
    hoog = Y; x0 = cx - .42 * 24 * .62; onder = int(by + .30 * 24 * .62 + 3); boven = int(by - hoog + .30 * 10.5 * .62); x1 = cx - .42 * 10.5 * .62
    for y in range(boven, onder + 1):
        f = (y - boven) / (onder - boven); m_ = x1 + (x0 - x1) * f - .5; hw = 3.2 + 1.5 * f; a_, b_ = int(round(m_ - hw)), int(round(m_ + hw)); b[y, a_:b_ + 1] = c[0] if (y - boven) % 2 == 0 else c[2]
        b[y, a_ - 2] = c[0]; b[y, a_ - 1] = c[1]; b[y, b_ + 1] = c[1]; b[y, b_ + 2] = c[3]; b[y, b_ + 3] = c[4]; q = b[y, b_ + 4:b_ + 6]; q[q != L] = c[3]
    # heiligdom
    t, v, z = doos(b, cx, by - hoog, -6.4, 6.4, 0, 6, -4, 4, c[0], c[1], c[3]); yt = by - hoog + 1; xm = int(round(cx - 2)); d = (np.abs(xx - xm) <= 2) & (yy <= yt) & (yy > yt - 4); b[d] = deur; b[(xx == xm - 3) & (yy <= yt) & (yy > yt - 5)] = c[0]; b[(xx == xm + 3) & (yy <= yt) & (yy > yt - 5)] = c[3]; b[(np.abs(xx - xm) <= 3) & (yy == yt - 4)] = c[3]
    t, v, z = doos(b, cx, by - hoog - 6, -8.5, 8.5, 0, 2, -5.4, 5.4, gd, gd + 1, gd + 2); b[v & (xx % 3 == 0) & (np.roll(v, 1, 0))] = gd + 2; doos(b, cx + .5, by - hoog - 8, -3, 3, 0, 2, -1.6, 1.6, gd, gd + 1, gd + 2)


def trap2(b, x, y, n, br, h, dp, c):
    """stenen trap die van je af omhoog loopt, elke trede een blok met bovenvlak, stootkant en zijkant"""
    for i in range(n - 1, -1, -1):
        t, v, z = doos(b, x, y, 0, br, 0, (i + 1) * h, i * dp, (i + 1) * dp, c[0], c[2], c[3]); q = v & ~np.roll(v, 1, 0); b[q] = c[1]; q = z & ~np.roll(z, -1, 0); b[q] = c[4]
    q = v & ~np.roll(v, -1, 0); b[q] = c[3]


def wolken_2():
    s = Scene('wolken_2'); s.zacht = True; s.schaduw = [(206, 168, 224), (196, 112, 158), (66, 58, 122)]
    s.helling = [(0, (74, 146, 236), (74, 58, 150), (10, 12, 56)), (24, (136, 190, 250), (190, 96, 168), (28, 32, 96)), (40, (190, 214, 254), (255, 168, 142), (62, 60, 138)), (52, (206, 212, 254), (255, 206, 156), (92, 80, 158)),
                 (76, (196, 186, 246), (244, 146, 164), (74, 62, 144)), (111, (226, 184, 226), (176, 92, 158), (42, 36, 104))]
    wo = kls(s, [(255, 255, 255), (246, 238, 254), (236, 206, 240), (200, 168, 228), (150, 126, 202)], [(255, 248, 222), (255, 224, 198), (250, 174, 174), (204, 112, 160), (136, 72, 142)], [(212, 214, 246), (170, 168, 216), (126, 120, 182), (86, 78, 148), (52, 44, 110)])
    vw = kls(s, [(244, 248, 255), (222, 226, 254), (194, 194, 244), (164, 162, 226)], [(255, 226, 200), (255, 196, 176), (236, 144, 164), (186, 100, 156)], [(152, 154, 208), (122, 122, 184), (92, 88, 156), (62, 56, 124)])
    tp = kls(s, [(255, 252, 236), (242, 226, 214), (212, 188, 196), (164, 138, 172), (106, 84, 134)], [(255, 240, 200), (255, 206, 162), (230, 152, 142), (170, 94, 126), (102, 48, 100)], [(206, 206, 238), (156, 156, 204), (114, 110, 168), (74, 68, 128), (38, 32, 84)])
    zee = kls(s, [(250, 236, 250), (232, 206, 242), (200, 170, 228)], [(255, 196, 176), (232, 134, 164), (180, 94, 158)], [(104, 94, 168), (76, 66, 142), (52, 44, 114)])
    rb = kls(s, [(250, 110, 112), (255, 176, 92), (255, 232, 110), (134, 222, 122), (134, 210, 250), (176, 144, 244)], ((.98, .82, .80), (6, 0, 6)), ((.66, .66, .78), (10, 10, 40)))
    gd = kls(s, [(255, 236, 130), (242, 178, 64), (164, 98, 60)], [(255, 222, 116), (240, 148, 62), (150, 72, 66)], [(244, 214, 140), (184, 134, 104), (96, 64, 90)])
    dr = kls(s, [(88, 56, 116)], [(84, 36, 92)], [(255, 214, 120)])
    lw = kls(s, [(236, 246, 255), (206, 228, 255), (176, 208, 250)], [(192, 118, 180), (158, 94, 172), (128, 76, 160)], [(58, 62, 132), (44, 48, 114), (32, 36, 98)])
    WO, VW, ZE, TP = ([a + k for k in range(n)] for a, n in ((wo, 5), (vw, 4), (zee, 3), (tp, 5))); b = np.full((H, W), L); s.img = b
    # losse wolkjes bovenin: deze band drijft
    for x, f in ((26, 1.1), (84, -.74), (142, .9), (206, -1.2)): pluis(b, [(x + f * p, 11 - (11 - y) * min(1, .45 + .5 * abs(f)), a * abs(f), e * min(1, .45 + .5 * abs(f))) for p, y, a, e in ((-3, 5.6, 6, 3.6), (4, 4.8, 6.4, 3.9), (-12, 8, 6.4, 2.4), (-6, 7.6, 7, 3.1), (2, 7.9, 7.4, 3.0), (10, 7.7, 6.4, 2.8), (16, 8.7, 4.6, 1.8))], [lw, lw + 1, lw + 2], (.34, -.12))
    # verre wolkenbanken bij de einder
    pluis(b, [(x, y, a, e) for x, y, a, e in ((60, 38, 9, 6.5), (72, 40, 8, 6), (48, 43, 9, 5.4), (64, 43.5, 11, 6), (80, 44, 9, 5), (186, 41, 9, 6.6), (176, 44.5, 9, 5.4), (198, 43.6, 9.4, 5.8), (188, 46, 11, 5.4), (210, 47, 8, 4))], ZE, (.44, -.10))
    # wolkenzee diep onder je: grote koppen, achteraan klein en licht, vooraan groot
    b[(yy >= 98 + np.round(1.2 * np.sin(xx * 2 * np.pi / 64) + .8 * np.sin(xx * 2 * np.pi / 28.4))) & (b == L)] = zee + 2
    koppenrij(b, [(-6, 104, 9), (9, 102, 8), (24, 104, 9.5), (40, 105, 8), (56, 103, 10), (73, 105, 8.5), (89, 103, 9.4), (104, 105, 8), (120, 103, 10), (137, 105, 8.4), (153, 103, 9.4), (169, 105, 8.4), (185, 103, 10), (202, 105, 8.6), (218, 103, 9.6), (235, 104.6, 9)], ZE, 4.4)
    koppenrij(b, [(2, 113, 9.6), (18, 114, 9), (35, 112, 11), (54, 114, 9.6), (72, 112.4, 10.6), (91, 114, 9.6), (110, 112, 11), (129, 114, 9.8), (148, 112.4, 11), (167, 114, 9.6), (186, 112, 11), (205, 114, 9.8), (224, 112.4, 10.6), (242, 114, 9.4)], ZE, 5)
    b[(yy > 100) & (b == L)] = zee + 2
    # tempelberg: een grote stapelwolk in lagen
    pluis(b, [(94, 47, 10, 6), (152, 47.5, 10, 6), (106, 44, 12, 7), (140, 44, 12, 7)], VW[1:] + [vw + 3], (.45, .0, -.45))
    # rechts een kleiner eiland in de lucht
    pluis(b, [(222, 45, 8, 4), (234, 46, 9, 4), (244, 44.6, 7, 3.6), (214, 42.4, 6.4, 3.6)], VW[1:] + [vw + 3], (.45, .0, -.45)); pluis(b, [(230, 35, 7, 5), (239, 36.5, 6.4, 4.6), (218, 40, 8, 4.4), (228, 39.6, 9.4, 5.2), (241, 40.4, 8.6, 4.4), (250, 42, 6, 3)], VW, WG[:3])
    # eilanden links, met een stenen trap ertussen
    wolkplaat(b, (22, 70, 33, 8), WO, 3, (4.6, 7, 9, 6.6, 8.6, 5.6), 1); wolkplaat(b, (9, 50, 29, 6), WO, 6, (4.4, 6, 7, 5.4, 7, 5), 1)
    b[(ell(20, 73, 12, 1.8) < 1) & ((b == wo) | (b == wo + 1))] = wo + 2; trap2(b, 5, 73, 4, 12, 3, 6, TP); pluis(b, [(31, 54.6, 5, 3.2), (12.4, 53.4, 4, 2.6)], WO)
    # regenboogbrug: loopt van het eiland links naar de tempelberg en wordt smaller in de verte; met een dikke, witte onderkant
    gl = s.k(*[[s.kleur[wo + i][t] for i in (0, 0, 2)] for t in range(3)]); s.kring(gl, 3, 30)
    p = np.array(boog([(40, 73), (49, 63), (61, 54.5), (76, 48.5), (96, 45)], 40)); t = np.linspace(0, 1, len(p)); rr = np.interp(t, [0, 1], [7.4, 2.2]); ta = np.gradient(p, axis=0); ta /= np.hypot(*ta.T)[:, None]; best = np.full((H, W), 9.); u, tt = np.zeros((H, W)), np.zeros((H, W))
    for (x, y), (tx, ty), r_, q in zip(p, ta, rr, t): a, e = dx_(x), yy - y; d = np.abs(a * tx + e * ty); w_ = (a * -ty + e * tx) / r_; k = (d < 1.2) & (d + np.abs(w_) * .01 < best) & (np.abs(w_) < 1.6); best = np.where(k, d + np.abs(w_) * .01, best); u = np.where(k, w_, u); tt = np.where(k, q, tt)
    m = (best < 9) & (np.abs(u) <= 1); q = (best < 9) & (u > 1) & (u < 1.24); b[q] = wo; q = (best < 9) & (u >= 1.24) & (u < 1.56); b[q] = wo + 3; b[m] = (rb + np.clip(((u + 1) * 3).astype(int), 0, 5))[m]; q = np.roll(m, -1, 0) & ~m & (u < 0); b[q] = (gl + (xx // 5) % 3)[q]
    # de tempel staat op de berg; wolken voor zijn voet
    tempel2(b, 122, 48, TP, gd, dr)
    pluis(b, [(84, 54, 8, 5), (81.4, 50.8, 4.6, 3.8), (96, 50, 11, 7.4), (85.4, 47.2, 4.8, 4.2), (89, 44.2, 6, 4.2), (103, 54, 8, 4.4), (152, 49, 9, 5.4), (162, 51, 8, 4.4), (108, 55.4, 7, 3.6), (142, 53.4, 9, 4.6), (130, 56, 8, 3.6)], VW, WG[:3])
    pluis(b, [(33, 73, 5.6, 4.6), (44, 78, 6.4, 5), (37, 78.4, 7, 5.4)], WO, WG)                      # de brug begint in een wolkje
    # strijdplekken
    q = (ell(64, 116, 71, 19) < 1) & np.isin(b, (zee, zee + 1)); b[q] += 1
    F_ = wolkplaat(b, FOE, WO, 9, (4.4, 6.4, 8.4, 6.6, 10, 7.6, 10.4, 7, 9, 6, 4.6), 1); M_ = wolkplaat(b, ME, WO, 12, (5, 7, 6, 8, 6, 7, 5), 1)
    for x, y, a, f in ((142, 62, 9, F_), (152, 65, 7, F_), (208, 71, 10, F_), (197, 74, 6, F_), (214, 60, 6, F_), (48, 106, 9, M_), (60, 109, 7, M_), (100, 109, 8, M_), (30, 68, 5, b == wo + 1)): welving(b, x, y, a, WO, f & (b == wo + 1))
    zon(s, (35, 38, 6.5), (212, 23, 6), (wo, zee), wo + 1)
    n = s.anders[2]; rs = np.random.default_rng(8)
    for _ in range(90):
        x, y = int(rs.integers(1, 255)), int(rs.integers(14, 58))
        if (n[y - 2:y + 3, np.arange(x - 2, x + 3) % W] == L).all(): n[y, x] = wo if rs.random() < .4 else zee
    s.paletten = [[1, 2, 3, 4, 17, 18, 19, 20, 21, 22, 23, 31, 32, 33], [1, 2, 6, 7, 8, 9, 11, 15, 16, 18, 19, 31, 32, 33], [1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14, 15, 16, 17], [6, 7, 10, 11, 12, 13, 14, 24, 25, 26, 27, 28, 29, 30]]    # gezocht: minste vervangen pixels
    assert all((q[12:14] == L).all() for q in (s.img, s.anders[1], s.anders[2]))                 # grens van de drijvende band: alleen lucht
    s.banden = [(0, 3, 0), (13, 0, 0)]; s.deeltjes = WEG
    return s



SCENES = [feewereld, feewereld_2, krimpwereld, krimpwereld_2, zwammenrijk, zwammenrijk_2, wolken, wolken_2]
