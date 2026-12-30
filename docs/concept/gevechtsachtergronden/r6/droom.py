"""Ronde 6, reeks 2, groep droom: Gnometopia (feewereld), Hormiga Fields (krimpwereld), Shroomville (zwammenrijk) en Cloud Concourse (wolken).
Elke vorm is gezet: paddenstoelen als halve bol met stippen in perspectief, bloemen met bladeren die als een molentje over elkaar vallen.
Gebruik: python3 bouw.py droom [scene]"""
import numpy as np
import gevechtsachtergronden as WT
from gevechtsachtergronden import Scene, platform, schijf, heel, wn, BAYER, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, hemel, lijf, rand, WEG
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


SCENES = [feewereld, krimpwereld, zwammenrijk, wolken]
