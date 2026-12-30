"""Ronde 6, groep duister: Midnight Line (spooktunnel), Blackout Bog (onweersmoeras), Outer Sielo (ruimte) en Station Unknown (schroothoop).
Alles is getekend uit gezette vormen (balken, stenen, bollen, platen); de voorbeelden staan op onze eigen kaarten in kaart/. Gebruik: python3 bouw.py duister [scene]"""
import numpy as np
from gevechtsachtergronden import wolk_vrij, _S, _K, _P, Scene, platform, schijf, heel, noise, L, W, H, HOR, FOE, ME, xx, yy
from opening import voronoi
from droog import vlak, boog, lijn, dx_, kei, rand, gelaagd
from bos import bollen, kruin, tak, schors, stam, pol, randje, blaadjes
WEG = (0, 0, 0, 0, [(0, 0, 0)] * 3)
VOET = (schijf(FOE, 2) < 1.03) | (np.roll(schijf(FOE, 2), 8, 0) < 1.03) & (yy > 60) | (schijf(ME, 2) < 1.03)      # hier hoort alleen een platform


# ================================================================ gereedschap
def K(s, *kl): return s.k(list(kl), list(kl), list(kl))                     # onder de grond en in de ruimte: altijd hetzelfde licht


def stenen(s, m, u, v, maat, rondom, seed, c, basis=0., voeg=.11, tonen=3):
    """stapelstenen zoals op onze kaarten: veelhoeken met een donkere voeg, een lichte kant linksboven en per steen een eigen tint.
    u, v = plek op de wand; c = licht .. donker (tonen + 1, de laatste is de voeg)"""
    e, idn = voronoi(u + 40 * rondom, v + 4000 * maat, maat, seed, rondom); r = np.random.default_rng(seed).random(99999)
    t = np.clip(np.round(basis + (r[idn % 99999] - .5) * 1.5 + 1), 1, tonen - 1).astype(int); e = e / maat
    lucht = (np.roll(idn, 1, 0) != idn) | (np.roll(idn, 1, 1) != idn); lucht = np.roll(lucht, 1, 0) | np.roll(lucht, 1, 1)
    t = np.where(lucht & (e < .32), np.maximum(t - 1, 0), t); g = (np.roll(idn, 1, 0) != idn) | (np.roll(idn, 1, 1) != idn); t = np.where((e < voeg) & g | g, tonen, t)
    s.img[m] = (c[t] if isinstance(c, np.ndarray) else c + t)[m]; return idn


def balk(s, a, b, dik, c, waar=None):
    """houten balk van a naar b: lichte kant linksboven, donkere kant rechtsonder. c = licht, midden, donker"""
    (x0, y0), (x1, y1) = a, b; n = max(np.hypot(x1 - x0, y1 - y0), 1e-6); vx, vy = (x1 - x0) / n, (y1 - y0) / n
    px, py = dx_(x0), yy - y0; la = px * vx + py * vy; dw = px * -vy + py * vx
    if (-vy * .6 + vx * .8) < 0: dw = -dw
    m = (la > -.5) & (la < n + .5) & (np.abs(dw) <= dik / 2)
    if dik < 1.6: m = lijn([a, b]); t = np.ones((H, W), int)
    else: t = np.where(dw < -dik / 2 + 1, 0, np.where(dw > dik / 2 - max(1, dik * .28), 2, 1))
    if waar is not None: m &= waar
    s.img[m] = (np.array(c)[t] if np.ndim(c) else c + t)[m]; return m


def plateau(s, m, hoog, seed, taps, c, wl=None):
    """rotswand onder een plateau m (bovenvlak): stapelstenen van de kaart, naar beneden iets naar binnen; wl = kleur van een waterlijn langs de voet"""
    wand = np.zeros((H, W), bool); mx = (np.nonzero(m.any(0))[0].min() + np.nonzero(m.any(0))[0].max()) / 2
    for k in range(1, hoog + 1):
        q = np.zeros_like(m); q[k:] = m[:-k]; wand |= q & (np.roll(q, int(taps * k), 1) | (xx > mx)) & (np.roll(q, -int(taps * k), 1) | (xx < mx))
    wand &= ~m; ran = np.where(m.any(0), H - 1 - np.argmax(m[::-1], 0), 0)[None]
    stenen(s, wand, xx * 1., (yy - ran) * 1.15, 256 / 28, 256., seed, c, .4, .10); s.img[wand & (yy - ran > hoog - max(1, hoog // 5))] = c + 3
    s.img[wand & ~np.roll(wand, -1, 1) | wand & ~np.roll(wand, 1, 1)] = c + 3; s.img[wand & (yy - ran == 1)] = c + 2
    if wl is not None:
        o = ~wand & ~m & (s.img == L); r1 = o & np.roll(wand | m, 1, 0); s.img[r1 & (np.sin(xx * .35 + seed) > -.5)] = wl
        r2 = o & np.roll(wand | m, 3, 0) & ~np.roll(wand | m, 2, 0); s.img[r2 & (np.sin(xx * .22 + seed * 2) > .1)] = wl
    return wand


def merkjes(s, p, licht, donker, seed, n=26, bin=.84):
    """kleine putjes en richeltjes in het plateau, zoals de grondtegel van de kaart; rustig verdeeld"""
    r = np.random.default_rng(seed); al = []
    for _ in range(900):
        x, y = int(p[0] + r.uniform(-1, 1) * p[2]), int(p[1] + r.uniform(-1, 1) * p[3])
        if y > H - 3 or schijf(p)[y, x % W] > bin or any(abs(x - a) < 11 and abs(y - b) < 4 for a, b in al): continue
        al.append((x, y)); k = len(al) % 3
        if k == 0: s.img[y, x:x + 3] = donker; s.img[y + 1, x + 1:x + 4] = licht
        elif k == 1: s.img[y, x:x + 2] = donker; s.img[y - 1, x + 2] = donker
        else: s.img[y, x:x + 2] = donker; s.img[y + 1, x:x + 2] = licht
        if len(al) >= n: break


def deining(s, zones, vrij_, seed, tempo, lang=(5, 9), tot=1200, op=L):
    """golflijntjes die twee beeldlijnen op en neer gaan (zoals in Igapó Forest). zones = (y0, y1, uit, aan): kleuren per tijd"""
    r = np.random.default_rng(seed); n = 0
    for y0, y1, uit, aan in zones:
        uit = [np.array(c, float) + (0, 0, 1) for c in uit]                       # net een ander getal: anders vindt inpakken stilstaand water even goed
        a = s.k(*[[aan[t], uit[t], uit[t], uit[t]] for t in range(3)]); b = s.k(*[[uit[t], aan[t]] for t in range(3)]); s.kring(a, 4, tempo); s.kring(b, 2, tempo)
        for _ in range(tot):
            y = int(r.integers(y0, y1 - 3)); u = (y - 50) / 60; l = int(r.integers(*lang) * (.55 + .6 * u)) + 1; x = int(r.integers(0, W)); X = np.arange(x - 3, x + l + 3) % W
            if y + 4 > H or not (s.img[y - 1:min(y + 4, H), X] == op).all() or not vrij_[y - 1:min(y + 4, H), X].all(): continue
            if any(len(np.unique(s.img[a_ // 8 * 8:a_ // 8 * 8 + 8, b_ // 8 * 8:b_ // 8 * 8 + 8])) > 9 for a_ in (y, min(y + 3, H - 1)) for b_ in (X[2], X[-3])): continue
            f = n % 2; n += 1
            for i in range(l):
                Y, q = y + (i < l * .25 or i >= l * .75), (x + i) % W; s.img[Y, q] = a + 2 * f; s.img[Y + 1, q] = b; s.img[Y + 2, q] = a + 2 - 2 * f


def paletten(s, rondes=220, starts=12):
    """verdeelt de kleuren over vier paletten van veertien: eerst hele tegels inpakken in veel volgordes, daarna kleur voor kleur ruilen tot niets
    meer beter wordt. Lampen en ander bewegend werk tellen het zwaarst"""
    b = np.concatenate([s.img] + [s.anders.get(t, s.img) for t in (1, 2)]) if s.anders else s.img.copy(); vast = {k for q, _ in s.kringen for k in q}; kl = np.array(s.kleur, float); eerst = {}
    for i in range(1, len(kl)):                                             # dezelfde kleur telt maar een keer
        if i in vast: continue
        z = kl[i].tobytes()
        if z in eerst: b[b == i] = eerst[z]
        else: eerst[z] = i
    al = [int(c) for c in np.unique(b) if c]; plek = {c: i for i, c in enumerate(al)}; C = len(al)
    N = np.array([np.bincount([plek[int(v)] for v in b[y:y + 8, x:x + 8].ravel() if v], minlength=C) for y in range(0, len(b), 8) for x in range(0, W, 8)], float)
    d = np.sqrt(((kl[al][:, None] - kl[al][None]) ** 2).sum(-1)).max(-1) + np.eye(C) * 999; w = np.where([c in vast for c in al], 360., np.clip(np.sort(d, 1)[:, 0], 12, 60)); N, tel = np.unique(N * w, axis=0, return_counts=True); N = N * tel[:, None]
    kost = lambda P: (N @ (~P).T.astype(float)).min(1).sum(); kampioen = (9e18, None)
    sets = [N[i] > 0 for i in range(len(N))]; sets = [q for q in sets if not any((q <= o).all() and (q != o).any() for o in sets)]; zw = np.array([N[(N > 0) @ ~q == 0].sum() for q in sets]); extra = np.zeros(len(sets))
    for start in range(starts):
        r = np.random.default_rng(start + 1); best = (9e18, None); extra[:] = 0
        for _ in range(rondes):
            P = np.zeros((4, C), bool)
            for i in np.argsort([-q.sum() - extra[j] - r.random() * 3 for j, q in enumerate(sets)]):
                past = [((P[k] | sets[i]).sum() - P[k].sum() - P[k].sum() * .05 + r.random() * .4, k) for k in range(4) if (P[k] | sets[i]).sum() <= 14]
                if past: P[min(past)[1]] |= sets[i]
                else: extra[i] += .5
            n = kost(P)
            if n < best[0]: best = (n, P)
            if not n: break
        P = best[1]; nu = best[0]
        while nu > 0:                                                           # de beste ruil, telkens opnieuw
            K_ = N @ (~P).T.astype(float); keus = (nu, None)
            for k in range(4):
                rest = np.delete(K_, k, 1).min(1); uit = [None] if P[k].sum() < 14 else np.nonzero(P[k])[0]; er = np.nonzero(~P[k])[0]
                for a in uit:
                    basis = K_[:, k] + (0 if a is None else N[:, a]); n = np.minimum(rest[:, None], basis[:, None] - N[:, er]).sum(0); j = n.argmin()
                    if n[j] < keus[0] - 1e-6: keus = (n[j], (k, a, er[j]))
            if keus[1] is None: break
            k, a, c = keus[1]; P[k, c] = True; nu = keus[0]
            if a is not None: P[k, a] = False
        if nu < kampioen[0]: kampioen = (nu, P.copy())
        if not nu: break
    nu, P = kampioen
    s.paletten = [[al[i] for i in np.nonzero(p)[0]] for p in P]; return nu


# ================================================================ 1. Midnight Line: de verlaten spoorlijn onder de grond
def spooktunnel():
    s = Scene('spooktunnel'); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(74, 70, 96)] * 3
    B = [(0, (12, 14, 28)), (33, (96, 138, 150)), (42, (158, 200, 194)), (47, (212, 234, 210)), (48, (118, 162, 170)), (54, (62, 98, 120)), (66, (42, 68, 94)), (88, (30, 48, 74)), (111, (20, 32, 54))]
    s.helling = [(y, a, a, a) for y, a in B]; s.img[:] = L; bij = lambda y: s.verloop(0)[y]
    VX, VY = 124., 48.; px = lambda X, Y, q: (VX + X * q, VY + Y * q)                    # alles hangt aan een verdwijnpunt; q = 1 is vooraan
    # vijf rotspoorten achter elkaar: elke poort heeft een grillige binnenrand met druipstenen en een eigen voet in het water
    near = K(s, (120, 114, 144), (82, 76, 106), (60, 54, 82), (42, 38, 62), (28, 26, 44)); mid = K(s, (120, 138, 156), (88, 104, 126), (66, 80, 104), (48, 60, 84), (34, 44, 66)); ver = K(s, (146, 180, 184), (118, 154, 164), (96, 130, 146), (76, 108, 128))
    for k, (q, c, n, ba) in enumerate(((.155, ver, 1, 0), (.24, ver + 1, 2, .7), (.36, mid + 1, 2, .78), (.53, near + 1, 3, .62), (.77, near + 1, 4, .50))):
        r = np.random.default_rng(60 + k); d = max(1.2, 9 * q); pts = []; ax, ay = 150 * q, 62 * q
        for a in np.linspace(0, np.pi, 15 + 2 * k):                                    # van rechts over het gewelf naar links
            e = (abs(np.cos(a)) ** 2.4 + abs(np.sin(a)) ** 2.4) ** (-1 / 2.4); j = 1 + r.uniform(-.07, .05)
            pts.append((VX + np.cos(a) * ax * e * j, VY + 6 * q - np.sin(a) * (ay + 6 * q) * e * j))
        o = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            o += [(x0, y0), (x0 + (x1 - x0) * r.uniform(.3, .6), y0 + (y1 - y0) * r.uniform(.4, .8))]
            if q > .2 and abs((x0 + x1) / 2 - VX) < ax * (.8 if k < 4 else .55) and r.random() < .5:                   # druipsteen: spits, met een schuine schouder
                x = (x0 + x1) / 2; b = d * r.uniform(.35, .6); h = d * r.uniform(1.1, 2.4); y = min(y0, y1); o = o[:-1] + [(x + b * 1.5, y - 1), (x + b * .5, y + h * .45), (x, y + h), (x - b * .6, y + h * .4), (x - b * 1.4, y - 1)]
        voet = VY + 36 * q; op = vlak([(VX + ax * 1.02, voet + 9)] + o + [(x1, y1), (VX - ax * 1.02, voet + 9)])
        m = ~op & (yy < voet + q * 3 * np.sin(xx / 5. + k) * (np.abs(dx_(VX)) > ax)); w = np.hypot(dx_(VX) * .42, yy - VY)
        t_ = gelaagd(m, yy * .8 + w * .35, 20 + k, max(3, 11 * q), max(5, 26 * q), ba, 1.5, n + 1) - 1 if n > 1 else np.zeros((H, W), int)
        s.img[m] = (c + np.clip(t_, 0, n - 1))[m]
        ri = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)) & (yy < voet - 1) & (yy > 0) & (xx > 0) & (xx < 255); s.img[heel(ri & (np.sin(xx * .31 + yy * .23 + k) > -.75), 3)] = c - (k > 0)
        s.img[m & (yy > voet - max(1, 3 * q))] = c + n - 1
    pa = K(s, (184, 190, 208), (120, 138, 156)); zw = near + 4
    # houten spoorbrug: hoge jukken die in het donker verdwijnen, met schoren, dwarsliggers en een rail
    ho = K(s, (232, 166, 104), (184, 118, 76), (124, 76, 64), (72, 46, 58)); hv = K(s, (172, 154, 138), (122, 116, 122)); hv = [hv, hv + 1, hv + 1, mid + 2]
    BX, DY, WY = -97., -35., 37.; juk = [1 / v for v in (1., 1.42, 1.92, 2.5, 3.2, 4.1, 5.4, 7.4)]
    pt = lambda dx, y, q: px(BX + dx, y, q); br = lambda y: 15 + 10 * (y - DY) / (WY - DY)               # halve breedte: de poten staan naar buiten
    for i in range(len(juk) - 1, -1, -1):
        q = juk[i]; c = [ho, ho + 1, ho + 2, ho + 3] if q > .42 else hv; d = max(1, 5.6 * q); lagen = [DY + 3, DY + 26, DY + 49, WY]
        if i < len(juk) - 1:                                                   # langsbalken naar het volgende juk
            q2 = juk[i + 1]
            for y in lagen[1:3]:
                for g in (-1, 1): balk(s, pt(g * br(y), y, q2), pt(g * br(y), y, q), max(1, 2.6 * q), c[g < 0 and q > .42:])
            for y0, y1 in ((lagen[0], lagen[1]), (lagen[2], lagen[1])) if q > .38 else (): balk(s, pt(br(y0), y0, q2), pt(br(y1), y1, q), max(1, 2 * q), c[q > .42:])
        for y0, y1 in zip(lagen, lagen[1:]):                                   # kruisschoren
            if q > .30:
                for g in (-1, 1): balk(s, pt(-g * br(y0), y0, q), pt(g * br(y1), y1, q), max(1, 2.4 * q), c[q > .42:])
        for y in lagen[1:3]: balk(s, pt(-br(y) - 3, y, q), pt(br(y) + 3, y, q), max(1, 4 * q), c)
        for u in (-1, 1): balk(s, pt(u * br(DY), DY, q), pt(u * br(WY), WY, q), d, c)
        balk(s, pt(-19, DY + 2, q), pt(19, DY + 2, q), max(1, 5 * q), c)
    ver_, voor = .075, 1.62; ho_ = lambda k, m: np.where(xx < 101, ho + k, hv[k])[m]
    for k, d in ((3, [(-17, DY), (17, DY)]), (1, [(17, DY), (17, DY - 5)])):                                # onderkant en zijkant van het dek
        m = vlak([pt(*d[0], ver_), pt(*d[1], ver_), pt(*d[1], voor), pt(*d[0], voor)]) & ((xx < 200) | (xx > 243)); s.img[m] = ho_(k, m)
    v = 1 / voor
    while v < 6:                                                              # dwarsliggers
        q = 1 / v; x0, y0 = pt(-17, DY, q); x1, y1 = pt(20, DY - 5, q); h = max(1, int(round(3.4 * q))); b = max(1, int(round(3 * q)))
        if q > .25 and y1 > -6:
            for j in range(h):
                if y1 - h + 1 + j >= 0: s.img[int(y1 - h + 1 + j), np.arange(int(x1), int(x1) + b + 1) % W] = ho + (0 if j == 0 else 2)
            balk(s, (x0, y0), (x1 - 3 * q, y0), 1, ho + 1)
        v += .115
    s.img[lijn([pt(17, DY - 9, .13), pt(17, DY - 9, voor)]) & (xx < 200)] = pa
    pk = K(s, (152, 146, 172), (128, 122, 150))
    # seinlampen: het licht springt van lamp naar lamp de diepte in, alsof de trein van toen nog langskomt
    la = K(s, (255, 250, 206), (255, 226, 132), (240, 186, 84), (224, 160, 70), (214, 146, 66), (214, 146, 66), (224, 160, 70), (250, 208, 108)); s.kring(la, 8, 40)
    def lamp(x, voet, h, g, k):
        """seinlamp van de kaart: paal op een voetje, donkere kast met een rond licht. g = halve maat van de kast"""
        x, voet = int(x), int(voet); b = max(1, g // 2)
        s.img[voet - h:voet, x - b // 2:x - b // 2 + b] = pa + 1; s.img[voet - h:voet, x - b // 2] = pa if g > 3 else pa + 1
        if g > 2: s.img[voet - 1:voet + 1, x - g + 1:x + g] = pa + 1; s.img[voet - 1, x - g + 1:x + g] = pa; s.img[voet + 1, x - g + 1:x + g] = zw
        d = np.maximum(np.abs(xx - x), np.abs(yy - voet + h)); s.img[(d <= g) & ~((np.abs(xx - x) == g) & (np.abs(yy - voet + h) == g))] = zw
        d = np.hypot(xx - x, yy - voet + h); s.img[d < g - .4] = la + k
        if g > 3: s.img[(d < g - .4) & (np.hypot(xx - x + 1, yy - voet + h + 1) > g - 1.2)] = la + k - 1
    for i, g in ((1, 3), (2, 2), (3, 2)): x, y = pt(17, DY - 5, juk[i] * .93); lamp(x, y + 1, int(17 * juk[i]) + 1, g, (6, 4, 4)[i - 1])
    kop = vlak([(239, -2), (258, -2), (257.5, 15), (254, 25), (249, 19), (246, 10), (241, 5)]) & ((xx > 200) | (xx < 2)); s.img[kop] = np.where((dx_(249) + yy * .3) < 0, near + 1, near + 2)[kop]; s.img[kop & rand(kop)] = near + 3      # de brug komt links uit de rots
    # rotsplateaus: vlak bovenop, stapelstenen aan de zijkant, een rustige waterlijn langs de voet
    wl = mid + 1
    ei = vlak(boog([(92, 84), (97, 80.5), (105, 79.5), (112, 81), (116, 84), (114, 87.5), (106, 89.5), (97, 88.5), (92, 84)], 6)); s.img[ei] = pk + 1; s.img[ei & rand(ei)] = pk
    plateau(s, ei, 7, 5, .3, near, wl)
    for p, sd in ((FOE, 9), (ME, 12)):
        oud = s.img.copy(); f = platform(s, p, (pk, pk + 1, near + 1, near + 3), sd); s.img[f >= 1] = oud[f >= 1]
        if p is FOE: plateau(s, f < 1, 17, 8, .35, near, wl)
    merkjes(s, FOE, pk, near, 3); merkjes(s, ME, pk, near, 4)
    lamp(105, 85, 27, 5, 7)
    for q in juk[:4]:                                                         # de poten staan in het water: een ring en een gebroken spiegelbeeld
        for g in (-1, 1):
            x, y = pt(g * br(WY), WY, q); a = 7 * q; e = np.hypot(dx_(x) / a, (yy - y) / (a * .32)); m = (e < 1.25) & (e > .8) & (yy >= y) & (s.img == L); s.img[m] = wl
            for j in range(2, int(13 * q)):
                if j % 3: 
                    o = int(round(1.3 * np.sin(j * 1.3))); X = np.arange(int(x - g * j * .15 + o - 2 * q), int(x - g * j * .15 + o + 2 * q) + 1) % W; Y = int(y + 1 + j); s.img[Y, X] = np.where(s.img[Y, X] == L, ho + 3, s.img[Y, X])
    # gloed van de grote lamp: warm licht op het rotsje en een schittering in het water eronder
    gl = K(s, (246, 204, 116), (176, 146, 104), (92, 104, 110), (176, 146, 104)); s.kring(gl, 4, 30)
    for k, (y, l, o) in enumerate(((98, 11, 0), (100, 7, 2), (102, 9, -2), (104, 4, 3))): 
        for x in range(105 + o - l // 2, 105 + o + l // 2 + 1):
            if s.img[y, x] == L: s.img[y, x] = gl + k % 3
    bij_ = lambda y: tuple(int(v) for v in bij(y))
    deining(s, [(y0, y1, [tuple(int(a * .97) for a in bij_((y0 + y1) // 2))] * 3, [tuple(int(a * .4 + b * .6) for a, b in zip(bij_((y0 + y1) // 2), (92, 138, 152)))] * 3) for y0, y1 in ((56, 80), (80, 112))], ~VOET, 7, 28, (5, 10), 330)
    s.banden = [(0, 0, 0)]; paletten(s)
    return s


# ================================================================ 2. Blackout Bog: donkere poelen onder een onweerslucht
def poel(s, pts, c, oever, seed):
    """poel zoals op de kaart: donkere oever bovenaan, water, lichte zandrand onderaan. c = water, diep, oever, zand"""
    m = vlak(boog(pts + pts[:1], 8)); m = m & ~VOET; z = (np.roll(m, 1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m & ~VOET & (yy > HOR); s.img[z] = c + 2
    dik = 1 + (yy > 62) + (yy > 78); s.img[m] = c
    top_ = np.where(m.any(0), np.argmax(m, 0), 999)[None]; d = yy - top_; s.img[m & (d <= dik)] = oever; s.img[m & (d > dik) & (d <= dik * 2.2 + np.sin(xx * .7 + seed))] = c + 1; return m


def moeras(zon):
    """zon = None, ('zon', x, y, r) of ('maan', x, y, r)"""
    s = Scene('onweersmoeras'); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(78, 96, 62), (84, 56, 58), (18, 34, 44)]; r = np.random.default_rng(12)
    s.helling = [(0, (52, 62, 76), (44, 30, 62), (6, 9, 24)), (24, (104, 120, 116), (124, 62, 82), (22, 34, 56)), (38, (178, 188, 146), (232, 124, 82), (50, 78, 94)), (47, (228, 226, 164), (255, 196, 116), (92, 128, 126)),
                 (48, (138, 152, 92), (176, 122, 80), (44, 72, 76)), (66, (112, 130, 78), (136, 88, 72), (32, 56, 66)), (111, (70, 92, 62), (76, 48, 62), (16, 32, 46))]
    s.img[:] = L
    zo = s.k([(252, 248, 206), (236, 234, 180)], [(255, 244, 186), (255, 214, 128)], [(240, 244, 226), (150, 176, 170)])
    if zon:
        x, y, a = zon; d = np.hypot(dx_(x), yy - y); s.img[(d < a + (2.4 if a > 6 else 1.3)) & (yy < HOR)] = zo + 1; s.img[(d < a) & (yy < HOR)] = zo
    # wolkendek: stapels bollen, vooraan (boven) groot en donker, naar de horizon toe kleiner en lichter
    wo = s.k([(138, 150, 142), (108, 120, 122), (82, 93, 102), (60, 70, 83), (36, 44, 54)], [(214, 122, 100), (164, 82, 94), (118, 58, 86), (82, 42, 76), (48, 26, 54)], [(64, 84, 104), (44, 60, 84), (30, 42, 66), (20, 28, 50), (10, 16, 34)])
    wt = [(236, 238, 212), (255, 224, 170), (186, 204, 226)]; fl = []                                                  # verre bliksem: een wolk licht langzaam van binnen op, eens per tien seconden
    for k in range(4):
        rust = [np.array(s.kleur[wo + k][t], float) + (0, 0, 1) for t in range(3)]; aan = [rust[t] * (1 - f) + np.array(wt[t]) * f for t, f in ((0, (.62, .5, .38, .25)[k]), (1, (.55, .45, .34, .22)[k]), (2, (.5, .4, .3, .2)[k]))]
        half = [rust[t] * .72 + aan[t] * .28 for t in range(3)]; fl.append(s.k(*[[aan[t], half[t]] + [rust[t]] * 6 for t in range(3)])); s.kring(fl[-1], 8, 76)
    don = wo + 4                                                           # een donkerste kleur voor alles: wolk, boom, oever
    def wolk_(x, y, a, b, tint, seed, bliksem=None):
        """een stapelwolk: brede onderste bollen met ongelijke onderkant, daarboven kleinere"""
        q = np.random.default_rng(seed); bl = []
        for u in np.linspace(-1, 1, 6): bl.append((x + u * a * .8, y + q.uniform(-.1, .34) * b, a * q.uniform(.24, .34), b * q.uniform(.42, .62) * (1.15 - .4 * abs(u))))
        for u in (-.5, .45, -.05): bl.append((x + (u + q.uniform(-.1, .1)) * a, y - b * q.uniform(.35, .6), a * q.uniform(.26, .36), b * q.uniform(.5, .66)))
        bl = [bl[i] for i in np.argsort([e[1] for e in bl])]; t_ = bollen(bl, 3, seed, begin=.74, blad=.035, grof=5.5); m = (t_ > 0) & (yy < 40)
        for k in range(3): s.img[m & (t_ == k + 1)] = wo + tint + k if bliksem is None else fl[tint + k] + bliksem
    for x, y, a, b, t_, sd in ((30, 31, 24, 5, 0, 1), (84, 28, 20, 5, 0, 2), (178, 32, 22, 4.5, 0, 3), (222, 29, 24, 6, 0, 4)): wolk_(x, y, a, b, t_, sd)
    for x, y, a, b, t_, sd, bk in ((44, 17, 40, 10, 1, 5, None), (190, 20, 36, 9, 1, 7, None), (243, 14, 26, 11, 1, 8, None), (122, 19, 36, 13, 1, 26, 3)): wolk_(x, y, a, b, t_, sd, bk)
    for x, y, a, b, t_, sd in ((8, 7, 40, 14, 2, 9), (74, 2, 34, 11, 2, 10), (172, 5, 40, 13, 2, 11), (226, 1, 34, 11, 2, 12), (124, -5, 34, 11, 2, 22)): wolk_(x, y, a, b, t_, sd)
    g = s.k([(150, 166, 88), (92, 126, 72), (58, 94, 64), (38, 68, 58)], [(228, 150, 82), (156, 100, 72), (106, 70, 70), (70, 44, 64)], [(88, 130, 116), (52, 90, 94), (32, 62, 76), (18, 40, 58)])
    st = s.k([(178, 134, 98), (124, 88, 72), (78, 54, 56)], [(214, 132, 92), (146, 80, 74), (90, 48, 62)], [(82, 92, 116), (52, 60, 86), (30, 36, 60)])
    # bosrand in de verte: dichte rij donkere kronen
    vr = s.k([(118, 136, 100), (84, 106, 86)], [(168, 88, 78), (118, 58, 74)], [(48, 74, 88), (32, 54, 72)]); vk = np.array([vr, vr + 1, g + 3])
    al = []
    for i in range(24): 
        x = i * 256 / 24 + r.uniform(-3, 3); u = np.exp(-(dx_(118)[0, int(x) % W] / 30) ** 2); al.append((x, 43 + 3 * u + r.uniform(-2.5, 1.5), r.uniform(6, 8.5), r.uniform(4.5, 6.5) * (1 - .3 * u)))
    al += [(x + 5, y + 5, a, b * .8) for x, y, a, b in al]; al.sort(key=lambda q: q[1])
    t_ = bollen(al, 3, 9, grof=3.4); m = (t_ > 0) & (yy < HOR + 1); s.img[m] = vk[np.clip(t_ - 1, 0, 2)][m]
    # poelen
    wa = s.k([(84, 112, 104), (62, 88, 88), (178, 164, 106)], [(186, 104, 90), (120, 66, 82), (220, 154, 96)], [(38, 66, 86), (26, 48, 70), (70, 96, 98)])
    for k, pts in enumerate(([(80, 55), (92, 53.5), (110, 54), (116, 56), (110, 58.5), (94, 59), (84, 58)], [(-26, 60), (-8, 57.5), (14, 58), (34, 60), (40, 63), (28, 66), (6, 67), (-18, 65.5)],
                             [(46, 79), (54, 75), (62, 76), (70, 73), (84, 71), (96, 72), (102, 75), (109, 77), (112, 82), (106, 86), (111, 91), (107, 97), (96, 96), (88, 99), (74, 98), (68, 94), (56, 93), (50, 87)], [(150, 97), (160, 93), (178, 95), (188, 91), (206, 92), (222, 91), (238, 94), (250, 99), (244, 104), (228, 103), (214, 107), (196, 105), (182, 107), (164, 103), (152, 102)])): poel(s, pts, wa, don, k)
    glans = s.k([(152, 172, 142)], [(252, 170, 112)], [(92, 128, 136)])
    def boom(x, voet, w_, top, a, b, sd):
        stam(s, x, top, voet, w_, st, 1.2, sd, .7, w_ > 5, 4); t_ = bollen(kruin(x, top, a, b, sd, .42, .3), 4, 30 + sd, 1.06, blad=.10, grof=2.6); m_ = t_ > 0; s.img[m_] = np.array([g, g, g + 1, g + 2, don])[t_][m_]
    boom(165, 51, 3.4, 37, 10, 7, 3); boom(94, 52, 3.4, 38, 9, 7, 5); boom(226, 52, 4, 36, 11, 8.5, 7); boom(133, 51, 3, 40, 7.5, 6, 9)
    # de oude knoestige boom
    for p_, a, b, vt in (([(26, 92), (24, 76), (33, 60), (27, 44), (34, 28), (31, 8), (36, -8)], 17, 9, 0), ([(30, 56), (42, 44), (58, 41), (70, 32), (74, 22)], 8, 3, 0), ([(28, 46), (14, 36), (6, 22), (9, 6), (4, -8)], 8, 4, 0), ([(58, 41), (72, 43), (84, 38)], 4, 1.6, 0),
                         ([(24, 86), (12, 91), (2, 98), (-8, 100)], 10, 2.4, 0), ([(27, 88), (38, 93), (46, 97), (54, 98)], 9, 2.2, 0), ([(25, 88), (24, 97), (17, 103)], 9, 2.4, 0), ([(29, 88), (32, 96), (39, 102)], 7, 2, 0), ([(22, 84), (10, 86), (-2, 88)], 6, 1.8, 0)):
        m, fx, wa_ = tak(p_, a, b, vt); schors(s, m, fx, st, wa_, 17 if a > 10 else 11 if a > 7 else 0); s.img[rand(m) & (fx > .5)] = don
    # baardmos aan de takken, zoals bij de oude bomen op de kaart
    for x, y, l in ((8, 26, 9), (20, 37, 12), (45, 45, 13), (52, 43, 9), (63, 41, 14), (69, 33, 8), (78, 41, 8), (40, 50, 7)):
        while y < 60 and s.img[y, x] >= st and s.img[y, x] < st + 3: y += 1
        for j in range(l): X = x + (j // 4) % 2; s.img[y + j, X] = g + (1 if j % 3 else 0); s.img[y + j, X + 1] = g + 2 if j < l * .6 else s.img[y + j, X + 1]
    # moeras: gras, riet langs de poelen, lelieblad
    ps = [(999, 999)]
    for k in range(1500):
        x, y = int(r.integers(0, 256)), int(r.integers(HOR + 3, 110)); h = 2 + (y > 58) + (y > 74) + (y > 92)
        if VOET[max(0, y - 7):y + 3, np.arange(x - 5, x + 6) % W].any() or (s.img[max(0, y - h - 1):y + 2, np.arange(x - 4, x + 5) % W] != L).any(): continue
        if ((np.array(ps) - (x, y)) ** 2 @ (1, 5) < 190 + y).any(): continue
        ps.append((x, y))
        pol(s, x, y, h, g + (y > 80), g + 1 + (y > 66))
    for x, y, a in ((64, 85, 6), (92, 90, 7), (76, 79, 4), (100, 57, 3), (208, 99, 6)):
        for o, p_, q_ in ((-.7, 0, .55), (.7, .3, .6), (0, -.6, .5)):
            X, Y = x + o * a, y + p_ * a * .4; e = np.hypot(dx_(X) / (a * q_), (yy - Y) / (a * q_ * .4)); ho = np.arctan2((yy - Y) * 2.4, dx_(X)); m = (e < 1) & (np.abs(ho + .7) > .3)
            s.img[np.roll(m, 1, 0) & ~m] = wa + 1; s.img[m] = g + 1; s.img[m & (yy < Y)] = g
    deining(s, [(54, 110, [s.kleur[wa][t] for t in range(3)], [s.kleur[glans][t] for t in range(3)])], ~VOET, 5, 30, (5, 10), 2600, wa)
    for p, sd in ((FOE, 9), (ME, 12)): platform(s, p, (g, g + 1, st + 1, don), sd); randje(s, p, g + 1, g + 2, 40, 2.2); blaadjes(s, p, g, g + 2, sd, 24)
    pa = s.k([(222, 74, 62)], [(214, 62, 58)], [(140, 60, 96)])                           # rood met witte stippen, van de kaart
    for x, y in ((128, 93), (133, 96), (90, 66), (61, 70)):
        s.img[y - 1:y + 1, x - 2:x + 3] = pa; s.img[y - 2, x - 1:x + 2] = pa; s.img[y - 1, x - 1] = s.img[y, x + 1] = zo + 1; s.img[y + 1:y + 3, x] = zo + 1; s.img[y + 3, x - 1:x + 3] = g + 2
    s.banden = [(0, 0, 0)]
    return s


def onweersmoeras():
    s = moeras(None); s.anders = {1: moeras((114, 44, 9)).img, 2: moeras((149, 36, 5)).img}; paletten(s); return s


# ================================================================ 3. Outer Sielo: maanrots, kristallen en een koepel vol groen onder een geringde planeet
def kristal(s, x, voet, delen, c, glans, grond):
    """cluster van spitse kristallen; delen = (dx, hoogte, halve breedte, scheef). c = -, licht, midden, donker; glans = kleurkring die langzaam van kristal naar kristal loopt"""
    br = max(abs(d[0]) + d[2] for d in delen); s.img[(np.hypot(dx_(x + br * .5) / (br * 1.35), (yy - voet - .5) / 2.2) < 1)] = grond
    for i, (dx, h, b, k) in enumerate(delen):
        X, tx = x + dx, x + dx + k; sch = voet - h + b * 1.7; onder_ = voet + (1 if abs(dx) < 3 else 0)
        m = vlak([(X - b, onder_), (tx - b, sch), (tx - b * .1, voet - h), (tx + b, sch + 1), (X + b, onder_)]); nerf = X + (tx - X) * (voet - yy) / h - b * .15
        s.img[m] = np.where(xx < nerf, c + 1, c + 2)[m]; s.img[m & (np.abs(xx - nerf) < .6)] = glans + i % 4; e = m & ~np.roll(m, -1, 1); s.img[e] = c + 3; s.img[m & (yy > voet - 2 - (xx % 3 == 0)) & (xx > nerf)] = c + 3


def krater(s, x, y, a, b, c):
    """kuil: schaduw onder de bovenrand, licht op de onderrand, een zachte wal eromheen. c = licht, bodem, donker"""
    e = np.hypot(dx_(x) / a, (yy - y) / b); w = np.hypot(dx_(x) / (a + 2), (yy - y) / (b + 1.1)) < 1; s.img[w & (yy < y + b * .2)] = c[1]; s.img[w & (yy >= y + b * .2)] = c[0]
    s.img[e < 1] = c[1]; s.img[(e < 1) & (np.hypot(dx_(x + 1) / a, (yy - y - b * .8) / b) >= 1)] = c[2]


def ruimte():
    s = Scene('ruimte'); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(112, 98, 160)] * 3; r = np.random.default_rng(21)
    s.helling = [(y, a, a, a) for y, a in ((0, (14, 10, 36)), (24, (28, 18, 62)), (47, (58, 34, 104)), (48, (182, 170, 222)), (64, (166, 152, 210)), (111, (128, 114, 178)))]
    s.img[:] = L
    ne = K(s, (48, 26, 88), (92, 28, 100), (150, 36, 108), (196, 64, 124))
    # nevel in lagen, zoals op de kaart: elke laag een eigen rand
    for pts in ([(150, 8), (166, 3), (184, 7), (200, 4), (222, 8), (246, 6), (262, 12), (276, 20), (262, 28), (246, 26), (232, 33), (214, 30), (200, 37), (184, 31), (170, 27), (158, 20)],
                [(-12, 2), (10, -4), (34, -3), (58, 2), (66, 8), (54, 14), (38, 13), (24, 19), (6, 17), (-8, 11)]):
        p = np.array(pts, float); mi = p.mean(0)
        for k, f in enumerate((1.0, .80, .56, .28)): m = vlak(boog([tuple(q) for q in mi + (p - mi) * (f + .05 * np.sin(np.arange(len(p)) * 2.1 + k * 1.7))[:, None]] + [tuple((mi + (p - mi) * (f + .05 * np.sin(k * 1.7)))[0])], 8)) & (yy < 46); s.img[m] = ne + k
    st = K(s, (255, 255, 255), (206, 208, 255), (128, 122, 204), (206, 208, 255)); s.kring(st, 4, 34)
    for k in range(80):
        x, y = int(r.integers(1, 255)), int(r.integers(1, 46)); 
        if s.img[y, x] < ne + 2: 
            s.img[y, x] = st + k % 4
            if k % 11 == 0: s.img[[y, y, y - 1, y + 1], [x - 1, x + 1, x, x]] = st + 2
    # de geringde planeet: licht linksboven, banden die scheef om de bol lopen
    pl = K(s, (252, 236, 164), (248, 178, 82), (218, 118, 58), (150, 62, 66), (98, 38, 66)); rg = K(s, (255, 238, 156), (252, 222, 118), (244, 202, 92), (252, 222, 118)); s.kring(rg, 4, 38)
    PX, PY, R = 112, 25, 29; dx, dy = xx - PX + .5, yy - PY + .5; hk = .27; u, v = dx * np.cos(hk) + dy * np.sin(hk), -dx * np.sin(hk) + dy * np.cos(hk); bol = np.hypot(dx, dy) < R
    nz = np.sqrt(np.clip(1 - (dx * dx + dy * dy) / R / R, 0, 1)); li = -dx / R * .58 - dy / R * .52 + nz * .58; bv = v / (.55 + .45 * nz) + 2.2 * np.sin(u / 8. + 1) + .7 * np.sin(u / 4.3 + v * .15)
    t = np.digitize(-li, [-.80, -.42, .06, .42]) ; bn = np.sin(bv * .40 + .6) + .45 * np.sin(bv * .17 + 2); t = np.clip(np.where(bn > .62, t + 1, np.where(bn < -.95, t - 1, t)), 0, 4); s.img[bol] = (pl + t)[bol]
    ri = np.hypot(u / 55., v / 10.5); ring = (ri < 1) & (ri > .66) & ~((ri > .80) & (ri < .855) & (np.abs(u) > 33)); achter = (v < 0) & bol; ho = np.arctan2(v / 10.5, u / 55.); seg = np.floor((ho + np.pi) / (2 * np.pi) * 20).astype(int) % 4
    r2 = np.hypot(u / 55., (v - 4.5) / 10.5); s.img[bol & (r2 < 1) & (r2 > .72) & (v > 0)] = pl + 3                    # schaduw van de ring op de bol
    q = ring & ~achter; s.img[q] = (rg + seg)[q]; s.img[q & (ri < .72)] = pl + 2
    # maanrots
    ro = K(s, (208, 198, 240), (150, 138, 200), (112, 100, 168), (78, 66, 132), (46, 36, 88)); s.img[HOR:] = L
    kam = 47.5 - 2.2 * np.sin(xx[0] * 2 * np.pi / 128 + 1) - 1.3 * np.sin(xx[0] * 2 * np.pi / 51.2 + 2)
    m = (yy >= kam) & (yy < HOR); s.img[m] = ro + 0
    s.banden = [(0, 0, 0)]
    # terras in de verte: hoger gelegen rots met een wand van stapelstenen
    tr = vlak([(178, 44), (186, 42), (199, 42.5), (208, 40), (226, 39), (246, 40), (262, 41), (280, 43), (274, 47), (262, 49), (250, 48.5), (236, 50), (216, 49), (204, 50.5), (190, 48.5), (182, 47)]); s.img[tr] = ro + 1; s.img[tr & (~np.roll(tr, 1, 0) | ~np.roll(tr, -1, 0))] = ro
    plateau(s, tr, 8, 11, .2, ro + 1)
    # koepel met een tuin erin
    gl = K(s, (214, 246, 255), (72, 196, 240), (44, 132, 208), (40, 82, 164)); gr = K(s, (142, 214, 92), (62, 156, 84), (28, 92, 84)); 
    def koepel(x, voet, a, h, b):
        d = np.hypot((xx - x) / a, (yy - voet) / h); m = (d < 1) & (yy <= voet); hoek = np.arctan2(voet - yy, xx - x)
        s.img[m] = gl + 1; s.img[m & (hoek < .95)] = gl + 2; s.img[m & (hoek < .5)] = gl + 3
        z = max(3.2, a * .17)
        for laag, (lh, dt) in enumerate(((h * .40, 1), (h * .20, 0))):                                                  # tuin: achter donkere kruinen, vooraan lichte struiken
            for q in range(int(2 * a / z / 1.25) + 1):
                X = x - a + (q + .5 * laag) * z * 1.25; t_ = bollen([(X, voet - lh + z * .55 + (q * 5 % 3) * .8, z, z * .95)], 3, q, blad=.08, grof=3.2, rand=False); k = ((t_ > 0) | (np.abs(xx - X) < z * .7) & (yy > voet - lh + z * .5)) & m & (d < .95)
                s.img[k] = (gr + np.clip(np.where(t_ > 0, t_ - 1, 2) + dt, 0, 2))[k]
        for q, w_ in ((-.62, .05), (-.50, .025)): s.img[m & (np.abs((xx - x) / a - q - (yy - voet) / h * -.0 - .28 * (1 + (yy - voet) / h)) < w_ * 1.3) & (d < .9) & (yy < voet - h * .28)] = gl
        e = m & (np.hypot((xx - x) / (a - 1.5), (yy - voet) / (h - 1.5)) >= 1); s.img[e] = gl + 3; s.img[e & (hoek > 1.4)] = gl
        for q in (-.42, .42): s.img[m & (np.abs((xx - x) - q * a * np.sqrt(np.clip(1 - ((yy - voet) / h) ** 2, 0, 1))) < .6) & (d < .97)] = gl + 3
        vk = (np.abs(xx - x) <= a + 2) & (yy > voet) & (yy <= voet + b); s.img[vk] = ro + 1; s.img[vk & (yy == voet + 1)] = ro; s.img[vk & (yy > voet + b - 2)] = ro + 3; s.img[vk & (yy == voet + b // 2 + 1)] = gl + 1
        dr = (np.abs(xx - x) <= b * .6) & (yy > voet - b * .9) & (yy <= voet + b); s.img[dr] = gl + 3; s.img[dr & (np.abs(xx - x) < b * .6 - 1.5)] = gl + 2; s.img[dr & (xx == x)] = gl
    s.img[(np.hypot(dx_(34) / 35, (yy - 86) / 3.4) < 1) & (yy > 82)] = ro + 2
    koepel(27, 78, 33, 35, 7)
    koepel(228, 47, 12, 11, 3)
    cy = K(s, (236, 255, 255), (150, 238, 250), (74, 186, 232), (42, 104, 188)); rd = K(s, (255, 226, 226), (255, 148, 158), (226, 84, 116), (142, 44, 100))
    kg = K(s, (255, 255, 255), (232, 240, 255), (200, 214, 252), (232, 240, 255)); s.kring(kg, 4, 36)
    kristal(s, 102, 82, [(-6, 15, 3, -1.5), (6, 18, 3.2, 1.5), (0, 29, 4.2, .4)], cy, kg, ro + 2); kristal(s, 82, 60, [(3, 7, 1.6, 1), (0, 12, 2, 0)], cy, kg, ro + 2)
    kristal(s, 118, 97, [(-4, 9, 2.2, -1.2), (1, 16, 3, .5)], rd, kg, ro + 2)
    for x, y, w_, h, sd in ((70, 95, 6, 7, 3), (78, 97, 3.5, 4, 4), (69, 63, 3.5, 4, 6), (247, 104, 6, 7, 7), (108, 49, 4, 4, 8)): s.img[np.hypot(dx_(x + 3) / (w_ + 1.5), (yy - y) / 1.8) < 1] = ro + 2; kei(s, x, y, w_, h, ro, sd)
    for x, y in ((90, 66), (8, 94), (44, 95), (86, 82), (134, 90), (162, 104), (212, 96), (128, 107), (60, 60), (222, 106)): s.img[y, x:x + 3] = ro + 1; s.img[y + 1, x + 1:x + 4] = ro
    for x, y, a, b in ((74, 72, 10, 3.2), (92, 93, 8, 2.6), (62, 56, 6, 1.6), (108, 56, 5, 1.4), (150, 96, 11, 3.4), (200, 103, 9, 3), (238, 92, 7, 2.2)): krater(s, x, y, a, b, (ro, ro + 1, ro + 2))
    for p, sd in ((FOE, 9), (ME, 12)):
        oud = s.img.copy(); f = platform(s, p, (ro, ro + 1, ro + 2, ro + 4), sd); s.img[f >= 1] = oud[f >= 1]
        if p is FOE: plateau(s, f < 1, 10, 8, .3, ro + 1)
        merkjes(s, p, ro, ro + 2, sd)
    sterren_vrij(s, range(st, st + 4), 6); paletten(s); return s


# ================================================================ 4. Station Unknown: het treinkerkhof
def dagkleur(s, *kl, avond=None, nacht=None):
    """kleuren van de kaart; avond (lage zon) en nacht volgen uit de dagkleur, tenzij ze apart zijn opgegeven"""
    a = avond or [tuple(min(255, v) for v in (c[0] * .92 + 26, c[1] * .66 + 14, c[2] * .56 + 26)) for c in kl]
    n = nacht or [tuple(min(255, v) for v in (c[0] * .38 + 12, c[1] * .45 + 12, c[2] * .56 + 40)) for c in kl]
    return s.k(list(kl), a, n)


def cil(d):
    """tint op een liggende cilinder, d = -1 (boven) .. 1 (onder): glans vlak onder de bovenrand, donkere buik"""
    return np.select([d < -.80, d < -.42, d < .05, d < .50, d < .86], [1, 0, 1, 2, 3], 4)


def stoomloc(s, X, V, ro, sch):
    """roestige stoomlocomotief van de kaart, neus naar links; X = neus, V = lijn van de rails. ro = vijf roesttinten, licht .. contour"""
    x, y = xx - X, yy - V; I = s.img; zet = lambda m, c: I.__setitem__(m, c[m] if isinstance(c, np.ndarray) else c); vak = lambda a, b, c, d: (x >= a) & (x <= b) & (y >= c) & (y <= d)
    kn = lambda t: ro + np.clip(t, 0, 4)
    # onderstel, wielen en drijfstang
    zet(vak(14, 106, -20, -11), ro + 4)
    for cx, r_ in ((21, 6.5), (36, 6.5), (54, 10.5), (75, 10.5), (96, 10.5)):
        d = np.hypot(x - cx, y + r_ - 1); a = np.arctan2(y + r_ - 1, x - cx); m = d < r_ + .4; zet(m, ro + 4); zet((d < r_ - .5) & (d > r_ - 2.6), kn(np.where(x - cx + (y + r_ - 1) * 1.6 < -r_ * .5, 1, 2)))
        n = 8 if r_ > 8 else 6; sp = np.abs(((a / np.pi * n / 2 + .25) % 1) - .5) * 2 * np.pi / n * d; zet((d < r_ - 2.6) & (sp < .8), ro + 2); zet(d < r_ * .28, ro + 1); zet(d < 1, ro + 3)
        if r_ > 8: e = vlak([(X + cx - 6, V - 3), (X + cx + 6, V - 3), (X + cx + 5, V), (X + cx - 5, V)]) & (d < r_ - 1); zet(e, ro + 3)
    zet(vak(50, 100, -8, -6), ro + 1); zet(vak(50, 100, -8, -8), ro); zet(vak(50, 100, -5, -5), ro + 4)
    for cx in (54, 75, 96): zet(np.hypot(x - cx, y + 7) < 2.6, ro + 1); zet(np.hypot(x - cx, y + 7) < 1.1, ro + 4)
    # baanschuiver: schuine latten
    m = vlak([(X + 1, V - 12), (X + 13, V - 15), (X + 13, V - 1), (X - 5, V - 1)]); zet(m, kn(np.where((x * 1. + y * .42).astype(int) % 4 == 0, 4, np.where((x + y * .42).astype(int) % 4 == 1, 1, 2)))); zet(vak(1, 14, -16, -14), ro + 1); zet(vak(1, 14, -13, -13), ro + 4)
    # ketel: rookkast vooraan, daarachter de romp met banden en klinknagels
    as_, R = -33, 14.5; d = (y - as_) / R; golf = .06 * np.sin(x / 5.) + .05 * np.sin(x / 2.3 + 1); m = vak(16, 80, -48, -18) & (np.abs(d) <= 1); zet(m, kn(cil(d + golf)))
    m = vak(8, 25, -49, -17) & (np.abs(d) <= 1.07); zet(m, kn(cil(d / 1.07 + golf) + 1)); zet(m & ((x == 25) | (x == 8)), ro + 4); zet(m & (x == 9) & (np.abs(d) < .9), ro + 1)
    e = np.hypot((x - 7) / 3.4, d); zet((e < 1.02) & (x <= 8), ro + 3); zet((e < .86) & (x <= 8), ro + 2); zet((np.hypot((x - 6) / 2., d + .1) < .5) & (x <= 7), ro + 1)
    for bx in (39, 53, 67):
        q = vak(bx, bx + 1, -48, -18) & (np.abs(d) <= 1); zet(q & (x == bx), kn(cil(d) - 1)); zet(q & (x == bx + 1), kn(cil(d) + 2))
    for bx in (12, 22, 36, 42, 50, 56, 64, 70, 77):
        for yy_ in (-41, -35, -29, -23): I[V + yy_, X + bx] = ro + (1 if yy_ == -41 else 2 if yy_ == -35 else 3 if yy_ < -25 else 4)
    for bx, by, w_, h_ in ((46, -39, 5, 4), (61, -27, 4, 3), (18, -30, 3, 4), (73, -37, 3, 3)):         # doorgeroeste plekken met een lichte onderrand
        k = vlak(boog([(X + bx + w_ * np.cos(a) * (1 + .22 * np.sin(a * 3 + bx)), V + by + h_ * np.sin(a) * (1 + .2 * np.cos(a * 2 + bx))) for a in np.linspace(0, 2 * np.pi, 9)], 4)); zet(np.roll(k, 1, 0), ro + 1); zet(k, ro + 4)
        for q, l_ in ((-2, 5), (1, 8), (3, 4)): 
            for j in range(l_): I[V + by + h_ + 1 + j, X + bx + q] = min(I[V + by + h_ + 1 + j, X + bx + q] + 1, ro + 4) if I[V + by + h_ + 1 + j, X + bx + q] >= ro else ro + 3
    # leuning en leiding op de ketel
    zet(vak(28, 78, -45, -45), ro + 3)
    for bx in (30, 46, 60, 74): zet(vak(bx, bx, -46, -44), ro + 4)
    # schoorsteen en de twee koepels
    st_ = lambda a, b: kn(np.select([(x - a) / (b - a) < .16, (x - a) / (b - a) < .40, (x - a) / (b - a) < .62, (x - a) / (b - a) < .86], [1, 0, 1, 2], 3))
    m = vlak([(X + 12, V - 46), (X + 13, V - 63), (X + 21, V - 63), (X + 23, V - 46)]); zet(m, st_(12, 23)); zet(m & (y > -49), ro + 3); m = vak(9, 25, -69, -64); zet(m, st_(9, 25)); zet(m & (y == -64), ro + 4); zet(m & (y == -69), ro + 1); zet(vak(12, 22, -69, -68), ro + 4); zet(m & ((x == 9) | (x == 25)), ro + 3)
    for a, b, tp in ((40, 54, -61), (61, 72, -57)):
        c = (a + b) / 2; w_ = (b - a) / 2; kap = tp + w_ * .9; m = vak(a, b, kap, -46) | (np.hypot((x - c) / w_, (y - kap) / (w_ * .95)) < 1) & (y < kap); zet(m, st_(a, b)); zet(m & (y > -49), ro + 3); zet(m & (np.abs(y - kap - 1) < .6), kn(I - ro + 1)); zet(m & ~np.roll(m, -1, 1), ro + 4); zet(vak(a - 1, b + 1, -47, -46), ro + 3)
    # cabine
    m = vak(80, 107, -58, -14); zet(m, ro + 1); zet(m & (x >= 101), ro + 2); zet(m & (x >= 105), ro + 3); zet(m & (x == 80), ro); zet(m & (y > -20), ro + 2)
    for bx in (82, 103):
        for yy_ in range(-54, -16, 6): I[V + yy_, X + bx] = ro + 3; I[V + yy_ - 1, X + bx] = ro
    for a, b in ((85, 92), (94, 100)): zet(vak(a - 1, b + 1, -52, -36), ro + 3); zet(vak(a, b, -51, -37), ro + 4); zet(vak(a - 1, b + 1, -36, -36), ro)
    zet(vlak([(X + 86, V - 37), (X + 89, V - 45), (X + 92, V - 37)]), ro + 3)                             # gebroken plaat in het raam
    zet(vak(84, 101, -33, -33), ro + 2); zet(vak(84, 101, -32, -32), ro)
    for bx, by, l_ in ((87, -35, 9), (90, -35, 5), (98, -35, 12), (104, -50, 14), (83, -28, 7)): zet(vak(bx, bx, by, by + l_), ro + 2 + (bx > 100)); 
    dk = -62 + ((x - 93.) / 18) ** 2 * 3.4; m = (x >= 75) & (x <= 111) & (y >= dk) & (y <= dk + 6); zet(m, kn(np.select([y - dk < 1, y - dk < 3, y - dk < 5], [1, 0, 1], 3))); zet(m & (y - dk >= 5), ro + 4); zet(m & (x > 104) & (y - dk < 5), kn(I - ro + 1))
    k = vlak([(X + 97, V - 63), (X + 102, V - 62), (X + 101, V - 59), (X + 98, V - 60)]); zet(k, ro + 4)
    # loopplank
    zet(vak(20, 109, -19, -17), ro + 2); zet(vak(20, 109, -19, -19), ro); zet(vak(20, 109, -16, -16), ro + 4)


def sterren_vrij(s, st, meest):
    """geen sterren in tegels waar al een voorwerp staat: dan past het palet en blijft de omtrek schoon"""
    for y in range(0, 48, 8):
        for x in range(0, W, 8):
            c = s.img[y:y + 8, x:x + 8]
            if len(np.unique(c)) > meest: c[np.isin(c, st)] = L


def bergje(s, pts, za, grond=None):
    """opgewaaid zand tegen de voet: lichte kam, zachte schaduwkant. pts = kam van links naar rechts, laatste twee punten sluiten de voet"""
    k = np.interp(np.arange(W), [p[0] for p in boog(pts, 8)], [p[1] for p in boog(pts, 8)], left=999, right=999)[None]; v = max(pts[0][1], pts[-1][1]); m = (yy >= k) & (yy <= v)
    s.img[m] = za + 1; s.img[m & (yy < k + 1.5)] = za; s.img[m & (yy > v - (v - k) * .34 + .8 * np.sin(xx * .5))] = za + 2


def schroot(s, x, voet, b, h, seed, kl, don, n=None):
    """berg schroot: een donkere hoop met platen, balken en banden erop, van achter naar voren. kl = lijst (licht, midden) per materiaal"""
    r = np.random.default_rng(seed); u = np.linspace(-1, 1, 11); kam = [(x + q * b, voet - h * (1 - abs(q) ** 1.35) * r.uniform(.84, 1.06) * (abs(q) < 1)) for q in u]; m = vlak([(x - b, voet)] + kam + [(x + b, voet)]); s.img[m] = don
    al = []
    for _ in range(n or int(b * h / 9)):
        q = r.uniform(-.95, .95); top_ = h * (1 - abs(q) ** 1.35); z = r.uniform(0, 1) ** .8; al.append((x + q * b * (1 - .1 * z), voet - top_ * (1 - z * .92) , q))
    for X, Y, q in sorted(al, key=lambda c: c[1]):
        l_, d_ = r.uniform(2.6, 4.8) * (.8 + h / 60), r.uniform(1.1, 2.0) * (.8 + h / 60); a = r.uniform(-.9, .9) + q * .5; c, e = np.cos(a), np.sin(a); li, mi = kl[int(r.integers(len(kl)))]
        hk = [(X + c * l_ * i - e * d_ * j, min(voet, Y + e * l_ * i + c * d_ * j)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; p = vlak(hk); s.img[np.roll(p, 1, 0) & (yy <= voet)] = don; s.img[p] = mi; s.img[p & ~np.roll(p, 1, 0)] = li
    return m


def wagon(s, x, voet, l, h, dak, wand, raam, streep, don, wiel):
    """kleine wagon in de verte: rond dak met platen, wand met ramen, onderstel op wielen. dak/wand = drie tinten"""
    v = lambda a, b, c, d: (xx >= x + a) & (xx <= x + b) & (yy >= voet - c) & (yy <= voet - d); b1 = h * .30
    s.img[v(1, l - 1, h * .66, b1 * .72)] = wand[1]; s.img[v(l - 3, l - 1, h * .66, b1 * .72)] = wand[2]; s.img[v(1, 1, h * .66, b1 * .72)] = wand[0]; s.img[v(1, l - 1, h * .66, h * .62)] = wand[2]
    s.img[v(1, l - 1, h * .40, h * .37)] = streep; n = int((l - 6) // 7)
    for i in range(n):
        X = 4 + i * 7; 
        if i == n // 2: s.img[v(X, X + 4, h * .60, b1 * .7)] = don; s.img[v(X + 1, X + 3, h * .56, h * .42)] = raam; s.img[v(X + 1, X + 3, h * .38, b1 * .7)] = wand[2]; continue
        s.img[v(X, X + 4, h * .60, h * .43)] = don; s.img[v(X + 1, X + 3, h * .57, h * .45)] = raam
    r_ = voet - h * .66; dk = r_ - h * .30 * np.sqrt(np.clip(1 - ((xx - x - l / 2) / (l / 2 + 2.5)) ** 6, 0, 1)); m = (yy >= dk) & (yy <= r_) & (xx >= x - 1) & (xx <= x + l + 1); f = (yy - dk) / np.maximum(r_ - dk, 1)
    s.img[m] = np.where(f < .22, dak[1], np.where(f < .5, dak[0], np.where(f < .78, dak[1], dak[2])))[m]; s.img[m & ((xx - x) % 8 == 3) & (f > .1)] = dak[2]; s.img[m & (yy >= r_ - .5)] = don
    s.img[v(0, l, b1 * .72, b1 * .5)] = don
    for i in (4, 9, l - 9, l - 4): d = np.hypot(xx - x - i, yy - voet + 2); s.img[d < 2.9] = don; s.img[d < 1.4] = wiel


def kerkhof(licht_):
    """licht_ = None, (x, y, r, tijd): zon of maan"""
    s = Scene('schroothoop'); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(168, 130, 102), (140, 84, 82), (56, 54, 84)]
    s.helling = [(0, (92, 156, 204), (74, 46, 104), (8, 10, 36)), (18, (150, 196, 214), (178, 78, 104), (22, 28, 70)), (36, (214, 222, 204), (248, 146, 96), (50, 62, 108)), (47, (246, 232, 192), (255, 214, 134), (92, 98, 138)),
                 (48, (220, 188, 150), (232, 146, 98), (78, 80, 116)), (70, (206, 172, 136), (206, 120, 88), (66, 68, 104)), (111, (178, 142, 112), (150, 82, 80), (46, 48, 84))]
    s.img[:] = L; r = np.random.default_rng(31); bij = lambda y, t: tuple(s.verloop(t)[y])
    stl = s.k([bij(y, 0) for y in (20, 28)], [bij(y, 1) for y in (20, 28)], [(236, 240, 255), (168, 180, 226)])
    for _ in range(34): x, y = int(r.integers(1, 255)), int(r.integers(17, 31)); s.img[y, x] = stl + (y > 24)
    zo = s.k([(255, 255, 240), (255, 244, 200)], [(255, 248, 200), (255, 206, 118)], [(246, 244, 228), (188, 190, 214)])
    if licht_:
        x, y, a, t = licht_; d = np.hypot(dx_(x), yy - y) + 99 * (yy >= HOR)
        if t == 1: s.img[d < a + 2.5] = zo + 1; s.img[d < a] = zo
        else:
            s.img[d < a] = zo
            for p, q, e in ((-.3, -.2, .28), (.35, .3, .24), (.1, -.6, .16)): s.img[(d < a) & (np.hypot(dx_(x + p * a), yy - y - q * a) < e * a)] = zo + 1
    w = s.k([(255, 255, 250), (236, 240, 240), (200, 214, 226)], [(255, 206, 160), (238, 140, 128), (176, 84, 118)], [(92, 104, 156), (62, 74, 126), (40, 50, 98)])
    for x, y, v_ in ((28, 8, _S), (84, 6, _K), (128, 8, _P), (196, 7, _S), (240, 8, _K)): wolk_vrij(s, w, x, y, v_)
    ro = dagkleur(s, (248, 192, 144), (212, 130, 80), (164, 90, 64), (112, 56, 62), (54, 32, 52)); don = ro + 4
    sl = dagkleur(s, (212, 220, 234), (154, 162, 186), (104, 112, 144), (72, 74, 106)); ge = dagkleur(s, (250, 208, 116), (222, 158, 74))
    bl = dagkleur(s, (92, 184, 236), (58, 130, 208), (48, 88, 158)); rd = dagkleur(s, (240, 98, 82))
    rm = s.k([(168, 226, 246)], [(255, 226, 150)], [(255, 214, 124)]); ma = dagkleur(s, (192, 122, 112), (148, 84, 90)); za = dagkleur(s, (242, 214, 168), (218, 176, 130), (176, 132, 98), nacht=[(128, 124, 164), (92, 90, 134), (62, 60, 102)]); pa = dagkleur(s, (190, 180, 172), (164, 152, 146))
    mat = [(ro, ro + 1), (ro + 1, ro + 2), (sl, sl + 1), (sl + 1, sl + 2), (ge, ge + 1), (ro + 1, ro + 3), (sl + 1, sl + 3)]
    # achtergrond: bergen schroot, rotswand met tunnel, schoorsteen, wagons
    for x, b, h, sd in ((113, 22, 10, 6), (168, 36, 26, 7), (240, 30, 24, 9)): schroot(s, x, 50, b, h, sd, mat, don)
    f = np.clip((yy - 16) / 36., 0, 1); hw = 5 + 3.4 * f ** 1.6; u = (xx - 213) / hw; m = (np.abs(u) < 1) & (yy >= 16) & (yy < 50); t = np.select([u < -.55, u < .02, u < .55], [0, 1, 2], 3); rod = ((yy > 18) & (yy < 23)) | ((yy > 27) & (yy < 30))
    s.img[m] = (sl + t)[m]; s.img[m & rod] = np.where(u < .1, rd, ro + 3)[m & rod]; s.img[(np.hypot((xx - 213) / 6.2, (yy - 16) / 1.7) < 1)] = don; s.img[m & (yy == 24)] = don
    # rotswand met de tunnel, zoals boven op de kaart
    wt = np.array([39 + 1.4 * np.sin(x / 7.) + (x < 206) * (206 - x) * 1.2 for x in range(W)])[None]; m = (yy >= wt) & (yy <= 51) & ((xx > 194) | (xx < 0)); stenen(s, m, xx * 1., yy * 1.1, 256 / 36, 256., 17, np.array([ma, ma, ma + 1, ro + 3]), .5, .12)
    s.img[m & (yy < wt + 1.2)] = za; s.img[m & (yy >= wt + 1.2) & (yy < wt + 2.4)] = za + 2; s.img[m & (yy >= 50.5)] = ro + 3
    bg = lambda k: (((np.abs(xx - 230) <= k) & (yy >= 43)) | (np.hypot(xx - 230, (yy - 43) * 1.05) <= k + .3)) & (yy <= 51)
    s.img[bg(9)] = ma + 1; s.img[bg(9) & ~bg(8) & (xx < 233)] = ma; s.img[bg(9) & ((np.arctan2(yy - 44, xx - 230) * 4.2).astype(int) != (np.arctan2(yy - 44, xx - 229) * 4.2).astype(int)) & ~bg(6)] = ro + 3; s.img[bg(6)] = don; s.img[bg(6) & (yy > 49)] = ro + 3
    # afgedankte wagons
    wagon(s, 139, 52, 37, 20, (sl, sl + 1, sl + 2), (bl, bl + 1, bl + 2), rm, za, don, sl + 1); wagon(s, 179, 52, 22, 18, (sl + 1, sl + 2, sl + 3), (sl, sl + 1, sl + 2), rm, za, don, sl + 1)
    for q in ([(130, 53), (138, 50.5), (146, 50), (156, 52), (164, 53)], [(166, 53), (174, 50), (182, 50.5), (190, 53)], [(194, 53), (202, 50), (212, 50), (220, 53)], [(100, 52), (110, 49), (122, 50), (132, 52)]): bergje(s, q, za)
    s.banden = [(0, 4, 0), (15, 0, 0)]
    # locomotief op de voorgrond
    s.img[(np.hypot((xx - 62) / 60, (yy - 94) / 4.) < 1) & (yy > 91) & ~VOET] = za + 2
    for x in range(0, W, 8):                                                   # oud spoor: dwarsliggers en een roestige rail, hier en daar onder het zand
        if np.sin(x * .11 + 1) > -.86: s.img[94:98, x:x + 5] = ro + 3; s.img[94, x:x + 5] = ro + 2; s.img[98, x + 1:x + 6] = za + 2
    sp = np.sin(xx * .049 + 1.5) > -.9; s.img[(yy == 93) & sp] = sl + 1; s.img[(yy == 94) & sp] = ro + 2
    stoomloc(s, 2, 94, ro, za + 2)
    for q in ([(-6, 97), (4, 93.5), (14, 92), (26, 94), (34, 97)], [(42, 98), (54, 93), (68, 90.5), (80, 92), (92, 97)], [(94, 98), (104, 92), (114, 90.5), (122, 94), (130, 98)]): bergje(s, q, za)
    # los schroot op de voorgrond, van de kaart: autobanden, een stapel bakstenen, stukken roest
    for x, y, n in ((139, 106, 3), (150, 107, 2)):
        for i in range(n):
            Y = y - 3 * i; X = x + (i % 2); s.img[(np.hypot((xx - X) / 6.4, (yy - Y) / 3.) < 1)] = don; s.img[(np.hypot((xx - X) / 5.6, (yy - Y + .8) / 2.2) < 1)] = sl + 2; s.img[(np.hypot((xx - X + .5) / 5., (yy - Y + 1.3) / 1.5) < 1)] = sl + 1 if i == n - 1 else sl + 2; s.img[(np.hypot((xx - X) / 2.8, (yy - Y + .8) / 1.1) < 1)] = don
    for i, (x, y, l_, c) in enumerate(((172, 108, 17, ro), (173, 104, 15, sl), (175, 100, 13, ro))):
        s.img[y - 3:y + 1, x:x + l_] = c + 1; s.img[y - 3, x:x + l_] = c; s.img[y, x:x + l_] = don; s.img[y - 3:y + 1, x + 4 + i:x + l_:5] = c + 2; s.img[y - 3:y + 1, [x, x + l_ - 1]] = c + 2
    for x, y, w_, h, sd in ((120, 90, 4.5, 5, 3), (128, 88, 3, 3, 4), (206, 104, 7, 8, 5), (217, 106, 4, 4, 6), (243, 101, 6, 6, 7)): s.img[np.hypot(dx_(x + 2) / (w_ + 2), (yy - y) / 1.8) < 1] = za + 2; kei(s, x, y, w_, h, ro, sd, 5)
    gz = dagkleur(s, (154, 162, 186), (188, 196, 214), (255, 255, 255), (188, 196, 214), avond=[(168, 122, 130), (206, 156, 144), (255, 236, 190), (206, 156, 144)], nacht=[(54, 70, 127), (92, 108, 160), (188, 204, 240), (92, 108, 160)]); s.kring(gz, 4, 34)
    for i, (x, y, l_) in enumerate(((131, 93, 5), (170, 93, 7), (206, 93, 6), (236, 93, 5), (152, 93, 4), (190, 93, 4))): s.img[y, x:x + l_] = np.where(s.img[y, x:x + l_] == sl + 1, gz + i % 4, s.img[y, x:x + l_])      # zon op de rail
    n = 0
    for y in range(26, 48):                                                    # en op losse platen in de schroothopen
        for x in range(100, 256):
            if s.img[y, x] == sl and s.img[y, x - 1] == sl and s.img[y, (x + 1) % W] == sl and not 138 < x < 230 and (x * 7 + y * 13) % 5 == 0: s.img[y, x - 1:x + 1] = gz + n % 4; n += 1
    for x, y in ((8, 62), (118, 58), (226, 90), (196, 99), (132, 100), (246, 88), (160, 91), (124, 72), (235, 108), (190, 90)):
        if s.img[y, x] == L: s.img[y, x:x + 2] = za + 2; s.img[y - 1, x + 2] = za + 2; s.img[y + 1, x + 1:x + 4] = za
    pf = za
    for p, sd in ((FOE, 9), (ME, 12)): platform(s, p, (za, za + 1, ma + 1, ro + 3), sd); merkjes(s, p, za, za + 2, sd + 3)
    sterren_vrij(s, (stl, stl + 1), 4); return s


def schroothoop():
    s = kerkhof(None); s.anders = {1: kerkhof((128, 43, 10, 1)).img, 2: kerkhof((131, 24, 6, 2)).img}; paletten(s); return s


SCENES = [spooktunnel, onweersmoeras, ruimte, schroothoop]
