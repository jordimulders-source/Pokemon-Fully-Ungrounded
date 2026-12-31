"""Ronde 6, groep duister: Midnight Line (spooktunnel), Blackout Bog (onweersmoeras), Outer Sielo (ruimte) en Station Unknown (schroothoop).
Alles is getekend uit gezette vormen (balken, stenen, bollen, platen); de voorbeelden staan op onze eigen kaarten in kaart/. Gebruik: python3 bouw.py duister [scene]"""
import numpy as np
from gevechtsachtergronden import wolk_vrij, _S, _K, _P, Scene, platform, schijf, heel, noise, L, W, H, HOR, FOE, ME, xx, yy
from opening import voronoi
from droog import vlak, boog, lijn, dx_, kei, rand, gelaagd, omtrek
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
    for f in s.films:                                                       # ook wat in de filmpjes voorkomt, moet passen
        x, y, b_, h = f['vak']
        for l in f['beelden'].values():
            for i in l: z = np.zeros((H, W), int); z[y:y + h, x:x + b_] = i[y:y + h, x:x + b_]; b = np.concatenate([b, z])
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


# ================================================================ versie 2 (30 dec): volume in plaats van platte vormen, rots als massa's met richels
def tint(c, *grenzen):
    """keuze uit tinten: grenzen = (voorwaarde, tint) van voor naar achter; de laatste is de rest"""
    return np.select([g for g, _ in grenzen[:-1]], [c[t] for _, t in grenzen[:-1]], c[grenzen[-1]])


def massief(s, pts, ro, eerste, seed, dik=10., helling=.12, onder=None, ruw=1.2, zakt=True, k1=.30, k2=.68, krom=0., kant=True):
    """leesbare rotsmassa: lichte linkerkant, voorvlak en schaduwkant over de hele hoogte, gebroken op doorlopende richels (licht boven, donker eronder)"""
    m = omtrek(pts, seed, ruw) if isinstance(pts, list) else pts.copy(); n = len(ro) - 1; m = m if onder is None else m & (yy < onder)
    if zakt:
        for a in (1, 2, 3):
            q = (np.roll(m, -a, 1) | np.roll(m, a, 1) & (a < 2)) & ~m; oud = s.img.copy()
            for k in range(n): s.img[q & (oud == ro[k])] = ro[k + 1]
    br = np.maximum(m.sum(1), 1)[:, None]; li = np.where(m.any(1), np.argmax(m, 1), 0)[:, None]; r = np.random.default_rng(seed); glad_ = lambda v: np.convolve(np.pad(v[:, 0].astype(float), 5, mode='edge'), np.ones(11) / 11, 'valid')[:, None]; f = (xx - glad_(li)) / glad_(br)
    g = np.cumsum(r.uniform(.6, 1.5, 60)) * dik - 40; w = yy + helling * xx + 1.6 * np.sin(xx / 9. + seed) + .8 * np.sin(xx / 4.1 + seed) + krom * (f - .5) ** 2; i = np.clip(np.searchsorted(g, w) - 1, 0, 58); d = w - g[i]; h = g[i + 1] - g[i]; R = r.random((60, 4)); vs = (R[i, 0] - .5) * .22; sch = d / h * .10
    t = np.select([f < k1 + vs - sch, f < k2 + vs - sch, f < .93 + vs * .3], [0, 1, 2], 3) + eerste; lang = np.sin(xx / 11. + R[i, 1] * 6.3) > -.55; ster = R[i, 2] > .15
    t = np.where((d < 1.1) & lang & ster, t - 1, t); t = np.where((d > h - 1.1) & lang & (R[np.minimum(i + 1, 59), 2] > .15), t + 1, t); s.img[m] = ro[np.clip(t, 0, n)][m]
    b = m & ~np.roll(m, 1, 1) & (xx > 0) & kant; s.img[b] = ro[max(eerste - 1, 0)]; b = m & ~np.roll(m, 1, 0) & (yy > 0); s.img[b] = ro[max(eerste - 1, 0)]; b = m & ~np.roll(m, -1, 1) & (xx < W - 1); s.img[b] = ro[n]; return m


def steen(s, pts, ro, eerste, tonen, seed, basis, v, dik=8., breed=16., bol=1.5, onder=None, ruw=1.6, lip=True, zakt=True):
    """rotsmassa zoals in kloven_2 (gelaagde richels langs v). ro = array licht .. donker; wat erachter ligt zakt weg in de schaduw"""
    m = omtrek(pts, seed, ruw) if isinstance(pts, list) else pts.copy(); n = len(ro) - 1
    if onder is not None: m &= yy < onder
    if zakt:
        for a in (1, 2):
            q = (np.roll(m, a, 1) | np.roll(m, -a, 1) | np.roll(m, a, 0)) & ~m; oud = s.img.copy()
            for k in range(n): s.img[q & (oud == ro[k])] = ro[k + 1]
    t = gelaagd(m, v, seed, dik, breed, basis, bol, tonen) if m.any() else np.zeros((H, W), int); s.img[m] = ro[np.clip(eerste + t, 0, n)][m]
    if lip:
        b = m & ~np.roll(m, 1, 0) & (yy > 0); b &= np.roll(b, 1, 1) | np.roll(b, -1, 1); s.img[b] = ro[max(eerste - 1, 0)]
    return m


def achter(s, m, naar, diep=3):
    """wat vlak achter de rand van een massa ligt, valt in haar schaduw: naar = {kleur: donkerder kleur}"""
    q = np.zeros((H, W), bool)
    for k in range(1, diep + 1): q |= np.roll(m, k, 1) | np.roll(m, -k, 1) | np.roll(m, k, 0)
    q &= ~m; oud = s.img.copy()
    for a, b in naar.items(): s.img[q & (oud == a)] = b


def rotsblok(s, top_, hoog, c, seed, taps=.35, grillig=.4, kant=2.1):
    """zijkant van een plateau: een stuk rots met een ongelijke onderkant, richels die de bocht volgen, licht links en donker rechts. Geeft het masker"""
    xs = np.nonzero(top_.any(0))[0]; x0, x1 = xs.min(), xs.max(); u = np.clip((xx - x0) / max(x1 - x0, 1), 0, 1); ran = np.where(top_.any(0), H - 1 - np.argmax(top_[::-1], 0), -99)[None]
    d = yy - ran; r = np.random.default_rng(seed); X = np.arange(W); lob = np.zeros(W)
    for a, b in ((37., .16), (17., .11), (8.3, .05)): lob += b * grillig * np.sin(X * 2 * np.pi / a + r.uniform(0, 6.3))
    diep = hoog * (1 + lob[None]) * np.clip(np.sin(np.pi * u) * 3.2, .25, 1) ** .6; m = (d > 0) & (d <= diep) & (ran > 0) & ~top_
    m &= (xx - x0 >= taps * d) & (x1 - xx >= taps * d)
    # grote facetten met schuine breuken: elk facet heeft een kant naar het licht en een kant ervan af
    br = []; x = x0 - 3.
    while x < x1 + 20: br.append(x); x += r.uniform(9, 21)
    br = np.array(br); X_ = xx + d * r.uniform(.25, .5) + 1.4 * np.sin(d * .9 + xx * .15); i = np.clip(np.searchsorted(br, X_) - 1, 0, len(br) - 2); f = (X_ - br[i]) / (br[i + 1] - br[i])
    t = .9 + u * kant + np.where(f < .42, -.45, .35) + (r.random(60)[i % 60] - .5) * .7 + np.where(d > diep * .58, .75, 0)
    ric = hoog * (.36 + .10 * np.sin(xx / 9. + seed) + .12 * (r.random(60)[i % 60] - .5)); breuk = r.random(60)[i % 60] > .22
    n = len(c) - 1; t = np.clip(np.floor(t + .5), 0, n - 1).astype(int); t = np.where((np.abs(d - ric) < .6) & breuk & (hoog > 7), np.maximum(t - 1, 0), t); t = np.where((np.abs(d - ric - 1) < .6) & breuk & (hoog > 7), np.minimum(t + 1, n), t)
    s.img[m] = c[t][m]; s.img[m & (~np.roll(m, -1, 0) | ~np.roll(m | top_, 1, 1)) & (d > 1)] = c[n]; s.img[m & ~np.roll(m | top_, -1, 1)] = c[n]; s.img[m & (d == 1)] = c[np.minimum(t + 1, n)][m & (d == 1)]
    return m


def blad(s, p, seed, licht, vlak_, donker):
    """bovenvlak van een platform met een grillige rand, een lichte bovenrand en een schaduwzoom rechtsonder"""
    cx, cy, a, b = p; an = np.arctan2((yy - cy) / b, dx_(cx) / a); r = np.random.default_rng(seed); f = schijf(p); g_ = 1 + sum(k * np.sin(an * q + r.uniform(0, 6.3)) for q, k in ((5, .010), (9, .010), (14, .008)))
    f = f / g_; m = f < 1; s.img[m] = vlak_; s.img[m & (f > .93) & ((yy < cy + b * .35) | (xx < cx - a * .5))] = licht; s.img[m & (f > .90) & (xx > cx + a * .25) & (yy > cy + b * .1)] = donker; return m


def barsten(s, m, lijst, donker, licht):
    """scheuren die iets voorstellen: korte geknikte lijnen met een lichte rand eronder. lijst = [(x, y, [(dx, dy), ...]), ...]"""
    for x, y, st in lijst:
        q = [(x, y)]
        for a, b in st: q.append((q[-1][0] + a, q[-1][1] + b))
        l_ = lijn(q) & m; o = np.roll(l_, 1, 0) & m & ~l_; s.img[o] = licht; s.img[l_] = donker


def keien(s, lijst, c, sch, seed):
    """groepje keien: (x, voet, halve breedte, hoogte); vier tinten met slagschaduw"""
    for i, (x, y, w_, h) in enumerate(lijst):
        s.img[(((xx - x - w_ * .55) / (w_ * 1.25)) ** 2 + ((yy - y - .3) / max(1.4, h * .22)) ** 2 < 1) & ((s.img == L) | (sch < 0))] = abs(sch)
        d = np.hypot((xx - x) / (w_ + .3), (yy - y + h * .48) / (h * .56)) * (1 + .07 * np.sin(np.arctan2(yy - y + h * .42, xx - x) * 5 + seed + i)); m = (d < 1) & (yy <= y)
        a = (xx - x) / w_ * .75 + (yy - y + h * .5) / h * 1.15 + .12 * np.sin(yy * 1.3 + i); s.img[m] = c[np.select([a < -.45, a < .02, a < .55], [0, 1, 2], 3)][m]; s.img[m & (yy == y)] = c[3]


def lantaarn(s, x, voet, h, g, st, gls, zw):
    """seinlantaarn: ronde paal met dikte, voetplaat, metalen huis met zijkant en puntkap, en een bolle lens onder een luifel.
    g = straal van de lens; st = staal (licht .. donker), gls = glas (kern, licht, midden, donker)"""
    x, voet, h = int(x), int(voet), int(h); I = s.img; y = voet - h; b = max(1, int(round(g * .36)))
    I[(((xx - x - 1) / (g * 1.5 + 1)) ** 2 + ((yy - voet - .5) / max(1., g * .38)) ** 2) < 1] = zw; e = ((xx - x) / (g * 1.0 + .5)) ** 2 + ((yy - voet + .5) / max(1., g * .34)) ** 2 < 1; I[e] = st[1]; I[e & (xx < x)] = st[0]; I[e & (yy >= voet)] = st[3]
    m = (np.abs(xx - x) <= b) & (yy >= y + g) & (yy < voet); I[m] = tint(st, ((xx - x) < -b * .3, 0), ((xx - x) < b * .5, 1), 2)[m] if b > 1 else tint(st, (xx < x, 0), (xx == x, 1), 2)[m]
    if g < 2.6:                                                              # in de verte: kap, licht, paal
        I[y - 2:y + 3, x - 2:x + 3] = st[3]; I[y - 1:y + 2, x - 1:x + 2] = gls[1]; I[y - 1, x - 1] = gls[0]; I[y + 1, x + 1] = gls[2]; I[y - 3, x - 2:x + 3] = st[1]; I[y - 4, x - 1:x + 2] = st[0]; I[y + 3:voet, x - 1] = st[0]; I[y + 3:voet, x] = st[2]; I[y + 3:voet, x + 1] = L if False else I[y + 3:voet, x + 1]; return
    d1 = max(1, int(g * .5)); m = (np.abs(xx - x) <= g + 1) & (yy >= y - g) & (yy <= y + g + 1); hoek = (np.abs(xx - x) == g + 1) & (yy == y + g + 1); I[m & ~hoek] = st[2]
    z = (xx > x + g + 1) & (xx <= x + g + 1 + d1) & (yy >= y - g - (xx - x - g - 1) * .5) & (yy <= y + g + 1 - (xx - x - g - 1) * .6); I[z] = st[3]; I[(xx == x - int(g) - 1) & m] = st[1]
    k = vlak([(x - g - 2.4, y - g), (x + g + 2, y - g), (x + g + 2 + d1, y - g - 1.2), (x + d1 * .5 + 1.4, y - g * 1.9 - 1), (x + d1 * .5 - .6, y - g * 1.9 - 1)]); I[k] = tint(st, (xx - x < -g * .35 + (yy - y + g) * -.1, 0), (xx - x < g * .5, 1), (xx - x < g + 1, 2), 3)[k]; I[int(y - g * 1.9 - 2), int(x + d1 * .5)] = st[1]
    dx, dy = xx - x, yy - y - .5; d = np.hypot(dx, dy); I[d < g + .35] = st[3]; m = d < g - .4; a = np.hypot(dx - g * .28, dy - g * .28) / g; I[m] = tint(gls, (a > 1.02 + .0 * dx, 1), (a > .72, 1), (a > .34, 2), 2)[m]
    I[m] = gls[1]; I[m & (np.hypot(dx + g * .30, dy + g * .30) > g * .86)] = gls[2]; I[m & (np.hypot(dx + g * .42, dy + g * .42) > g * 1.22)] = gls[3]; I[np.hypot(dx + g * .32, dy + g * .30) < g * .34] = gls[0]
    I[m & (dy < -g * .62)] = st[3]                                            # luifel werpt schaduw op het glas


def rustig(s, leden, tot=12, naar=L):
    """golflijntjes weg uit tegels die al vol kleuren zitten: daar zou anders iets anders van kleur verschieten"""
    leden = [int(k) for q in leden for k in np.ravel(q)]
    for b in [s.img, *s.anders.values()]:
        for y in range(0, H, 8):
            for x in range(0, W, 8):
                q = b[y:y + 8, x:x + 8]
                if len(np.unique(q)) > tot: q[np.isin(q, leden)] = naar


def gloed(s, x, y, stralen, c, waar=None):
    """zacht lamplicht op steen: per ring een stap lichter; stralen van groot naar klein"""
    for a in stralen:
        m = np.hypot(dx_(x), (yy - y) * 1.1) < a + 1.2 * np.sin(np.arctan2(yy - y, dx_(x)) * 5); m = m if waar is None else m & waar; oud = s.img.copy()
        for k in range(1, len(c)): s.img[m & (oud == c[k])] = c[k - 1]


def treden(s, p, lijst, vlk, ro):
    """verhoogde platen steen op een platform: een grillig vlak met een lichte bovenrand en een lage, donkere voorkant. lijst = (x, y, a, b, seed)"""
    for x, y, a, b, sd in lijst:
        ho = np.arctan2((yy - y) / b, dx_(x) / a); e = np.hypot(dx_(x) / a, (yy - y) / b) * (1 + .10 * np.sin(ho * 3 + sd) + .06 * np.sin(ho * 7 + sd * 2)); m = (e < 1) & p; v = np.roll(m, 1, 0) & ~m & p; s.img[np.roll(m, 2, 0) & ~m & ~v & p] = vlk[2]; s.img[v] = ro[2]; s.img[m & ~np.roll(m, 1, 0)] = vlk[0]; s.img[m & ~np.roll(m, 1, 1) & (yy < y + b * .3)] = vlk[0]


def spooktunnel_2():
    s = Scene('spooktunnel_2'); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(74, 70, 96)] * 3; A = np.array
    s.helling = [(y, a, a, a) for y, a in ((0, (14, 14, 28)), (24, (30, 40, 60)), (40, (92, 130, 140)), (47, (150, 184, 176)), (48, (104, 146, 152)), (56, (56, 90, 110)), (72, (38, 62, 86)), (111, (20, 32, 54)))]
    s.img[:] = L; VX, VY = 62., 46.; px = lambda X, Y, q: (VX + X * q, VY + Y * q)
    ro = A([K(s, (158, 150, 178), (124, 116, 148), (96, 88, 122), (74, 66, 100), (54, 48, 78), (38, 34, 58), (26, 24, 42)) + i for i in range(7)]); ve = A([K(s, (118, 146, 156), (92, 118, 136), (72, 96, 116), (56, 76, 98)) + i for i in range(4)])
    warm = A([K(s, (236, 194, 134), (190, 146, 122), (142, 106, 108), (98, 74, 92)) + i for i in range(4)])
    v = np.where(yy < VY, (yy - VY) / (np.abs(xx - VX) + 40.), (yy - VY) / (np.abs(xx - VX) + 40.) * .8) * 100
    # de gang: rotspoorten achter elkaar, met richels die naar het verdwijnpunt lopen; hoe dichterbij, hoe groter
    ri = lambda d: (yy - VY) / (np.sqrt((xx - VX) ** 2 + 34. ** 2) + d - 14) * 100;
    poort = lambda op, c, e, n, sd, ba, d, dik, br, voet, ruw: steen(s, ~omtrek([(op[0][0], voet + 30)] + op + [(op[-1][0], voet + 30)], sd, ruw) & (yy < voet), c, e, n, sd, ba, ri(d), dik, br, .45)
    poort([(82, 54), (81, 48), (77, 41), (71, 36), (62, 34), (53, 36), (48, 42), (46, 49), (45, 54)], ve, 0, 4, 3, .56, 34, 8, 9, 54, .6)
    # de middelste poort: een boogstuk op twee pijlers, elk met een lichte linkerkant en een schaduwkant
    boog_ = ~omtrek([(97, 90), (97, 60), (95, 53), (97, 47), (91, 41), (89, 34), (81, 29), (71, 27), (64, 24), (55, 27), (45, 28), (39, 34), (37, 41), (31, 46), (33, 53), (29, 60), (29, 90)], 14, .9) & (yy < 60) & (xx > 8) & (xx < 126); kr = 1.5 * np.sin(yy / 3.1)
    massief(s, boog_ & (yy < 44), ro, 2, 14, 8, -.10, 60, k1=.42, k2=.66, kant=False)
    massief(s, boog_ & (xx < 45 + kr) & (yy > 27 + (xx - 24) * .22 + kr), ro, 1, 15, 8, .14, 60, k1=.50, k2=.80, kant=False)
    massief(s, boog_ & (xx > 84 + kr) & (yy > 33 - (xx - 84) * .20 + kr), ro, 1, 18, 8, -.12, 60, k1=.34, k2=.62)
    poort([(126, 70), (121, 62), (123, 54), (115, 49), (116, 39), (108, 33), (106, 24), (96, 20), (86, 13), (74, 14), (69, 21), (66, 13), (52, 11), (42, 16), (31, 17), (25, 26), (17, 30), (19, 40), (12, 46), (14, 56), (8, 62), (6, 70)], ro, 2, 5, 25, .60, 34, 9, 17, 70, 1.2)
    # plafond: grote overhangende rotsbanken achter elkaar; elk stuk heeft een lichtkant, een schaduwkant en een lichte onderrand, met een donkere spleet eronder
    def bank(pts, knik, eerste, sd):
        m = omtrek([(pts[0][0], -40)] + pts + [(pts[-1][0], -40)], sd, .45) & (xx > 3); on = np.where(m.any(0), H - 1 - np.argmax(m[::-1], 0), -1)[None]
        for a, b, k in ((1, 2, 6), (3, 4, 5)): z = (yy >= on + a) & (yy <= on + b) & (on >= 0) & (xx > 4) & (xx < 125); s.img[z] = ro[k]
        sch = 1.4 * np.sin(yy / 3.3 + sd) + yy * .22; g = np.array(knik)[:, None, None] + sch; i = (xx >= g).sum(0) - 1; i = np.clip(i, 0, len(knik) - 2); g0, g1 = np.take_along_axis(g, i[None], 0)[0], np.take_along_axis(g, i[None] + 1, 0)[0]; f = (xx - g0) / (g1 - g0)
        t = np.select([f < .34, f < .72], [0, 1], 2) + eerste; s.img[m] = ro[np.clip(t, 0, 6)][m]; lip = m & (on - yy < 1); s.img[lip] = ro[np.clip(t - 1, 0, 6)][lip]
    bank([(0, 29), (12, 28), (20, 29), (27, 34), (31, 27), (40, 22), (52, 16), (63, 15), (70, 21), (75, 15), (88, 16), (98, 21), (110, 27), (128, 33)], (-6, 32, 74, 130), 2, 3)
    bank([(0, 14), (12, 15), (24, 15), (36, 12), (50, 8), (66, 9), (80, 9), (92, 14), (104, 21), (116, 26), (128, 29)], (-10, 48, 90, 150), 1, 7)
    bank([(0, 10), (10, 11), (20, 7), (30, 1), (42, -3), (76, -3), (88, 1), (100, 4), (112, 10), (128, 12)], (-12, 24, 84, 124), 2, 9)
    # rechterwand: een achterwand in de schaduw, een grote schuine rots, een lagere schouder ervoor en een diepe spleet ernaast
    massief(s, [(130, -6), (262, -6), (262, 88), (124, 60), (126, 46), (120, 36), (124, 22), (121, 10)], ro, 3, 23, 12, .16, 86, k1=.16, k2=.40, kant=False, zakt=False)
    massief(s, [(150, -6), (199, -6), (205, 8), (203, 20), (210, 32), (208, 60), (146, 60), (149, 48), (143, 36), (147, 24), (143, 12)], ro, 1, 33, 14, .16, 86, k1=.34, k2=.66)
    massief(s, [(127, 60), (129, 47), (134, 40), (139, 33), (147, 30), (156, 32), (161, 38), (168, 42), (172, 52), (174, 60)], ro, 1, 12, 9, .20, 86, k1=.32, k2=.62)
    massief(s, [(262, -6), (262, 88), (211, 88), (213, 66), (208, 54), (214, 42), (212, 30), (219, 20), (217, 8), (222, -6)], ro, 1, 41, 13, -.14, 86, k1=.20, k2=.46)
    steen(s, [(243, -6), (247, 10), (241, 22), (246, 38), (240, 54), (244, 70), (238, 88), (262, 88), (263, 74), (260, 60), (262, 44), (259, 30), (263, 14), (260, -6)], ro, 2, 5, 61, .56, yy + 2 * np.sin(xx * np.pi * 6 / 256), 9, 18, 1.5, 86)      # rotsrug over de naad heen
    # water: lange, trage golflijnen zoals in Goran Canyon; onder de uitgang ligt een baan licht
    wa = A([K(s, (118, 146, 156), (92, 118, 136), (62, 98, 118), (46, 78, 100)) + i for i in range(4)]); gk = K(s, (74, 118, 134), (58, 98, 118), (46, 82, 104), (58, 98, 118)); s.kring(gk, 4, 30)
    water = (s.img == L) & (yy > 54); z = 300 / np.maximum(yy - 44.5, 1); X = (xx - VX) * z / 100; g = np.floor(z * 1.5 + .35 * np.sin(X * 1.7 + z) + .2 * np.sin(X * 3.7 - z)); gol = water & (g != np.concatenate([g[:1], g[:-1]])) & (np.sin(X * 2.1 + g * 2.3) > .35)
    gol = heel(gol, 5); s.img[gol] = (gk + (g.astype(int) + xx // 20) % 4)[gol]; bn = water & (np.abs(xx - VX + 2 * np.sin(yy * .9)) < 15 - (yy - 54) * .28) & (yy < 82); q = heel(bn & (np.sin(yy * 2.1 + .3 * np.sin(xx / 4.)) > .1), 5); s.img[q] = wa[np.clip((yy - 54) // 8, 0, 3)][q]
    rt = np.isin(s.img, [*ro, *ve]); vt = ~rt & np.roll(rt, 1, 0) & (yy > 50); s.img[np.roll(vt, -1, 0) & rt] = ro[5]; s.img[vt & (np.sin(xx * .33 + yy) > -.35)] = wa[1]; s.img[(np.roll(rt, 1, 1) | np.roll(rt, -1, 1)) & (s.img == L) & (yy > 58) & (np.sin(yy * 1.2) > .4)] = wa[2]      # waterlijn langs de voet van de wanden
    # platform van de tegenstander: een stuk rots uit het water, met een waterlijn
    vlk = A([K(s, (158, 150, 178), (132, 124, 156), (112, 104, 136)) + i for i in range(3)]); f1 = blad(s, FOE, 9, *vlk); f2 = blad(s, ME, 12, *vlk); rb = zij_blokken(s, f1, ro, wa[[1, 2]], 5)
    gloed(s, 17, 60, (24, 15), ro[1:]); ez = (19, 85, 17, 4.6); f3 = blad(s, ez, 5, *vlk); rc = rotsblok(s, f3, 9, ro[1:], 8, .5)
    # het spoor, van bovenaf en van dichtbij: losse bielzen op twee langsbalken, rails met een bovenkant en een flank, en drie jukken in het water
    ho = A([K(s, (240, 178, 112), (206, 138, 84), (160, 98, 70), (112, 68, 62), (54, 48, 78)) + i for i in range(5)]); pa = A([K(s, (214, 220, 232), (158, 150, 178), (112, 104, 136), (54, 48, 78)) + i for i in range(4)])
    vk = lambda pts, kl, waar=True: s.img.__setitem__(vlak(pts) & waar, kl); q_ = lambda z: 1 / z
    def juk(z):
        q = 1 / z; b = 5.2 * q + .6
        for X_ in (106, 80):
            (x, y), (x1, y1) = px(X_, 66, q), px(X_ + (4 if X_ > 90 else -4), 101, q); m = vlak([(x - b, y), (x + b, y), (x1 + b, y1), (x1 - b, y1)]); f = ((xx - x) - (x1 - x) * (yy - y) / max(y1 - y, 1) + b) / (2 * b)
            s.img[m] = tint(ho, (f < .2, 1), (f < .45, 0), (f < .68, 1), (f < .86, 2), 3)[m]; s.img[m & (yy < y + 9 * q)] = np.minimum(s.img + 1, ho[4])[m & (yy < y + 9 * q)]
            for k in range(1, int(16 * q) + 2):                                      # spiegelbeeld: gebroken banen
                o = 1.6 * np.sin(k * 1.4 + z); r_ = (np.abs(xx - x1 - o) < b * (1 - k / (18 * q + 3))) & (yy == int(y1) + k) & ((s.img == L) | np.isin(s.img, range(gk, gk + 4)))
                if k % 4: s.img[r_] = ho[4]
            e = np.hypot((xx - x1) / (b * 2.1), (yy - y1) / max(1.2, b * .7)); s.img[(e < 1.15) & (e > .72) & (yy > y1) & ((s.img == L) | (s.img == ho[4]))] = wa[1]
        for k, X_ in enumerate((0,)):
            (x0, y0), (x1, y1) = px(72, 70, q), px(114, 70, q); h = 7 * q; m = (xx >= x0) & (xx <= x1) & (yy >= y0) & (yy <= y0 + h); s.img[m] = tint(ho, (yy < y0 + h * .3, 1), (yy < y0 + h * .75, 2), 3)[m]
    jk = [3.2, 2.1]; zs = [.6 + k * .2 for k in range(18)]; ver = 8.
    (x0, y0), (x1, y1) = px(70, 66, 1 / ver), px(110, 66, 1 / ver); m = vlak([(x0, y0), (x1, y1), px(110, 66, 1 / 3.6), px(70, 66, 1 / 3.6)]); s.img[m] = ho[2]; s.img[m & ((yy % 3) == 0)] = ho[3]
    for a, z in enumerate(sorted(zs + jk, reverse=True)):
        if z in jk: juk(z); continue
        q = 1 / z; qn = 1 / (z - .2) if z > .7 else 3
        for X_ in (83, 105):                                                    # langsbalk onder de rail
            m = vlak([px(X_ - 4, 72, q), px(X_ + 5, 72, q), px(X_ + 5, 72, min(qn, 1.6)), px(X_ - 5, 72, min(qn, 1.6))]); s.img[m] = ho[3]; s.img[m & (np.roll(~m, 1, 1))] = ho[2]
        qa = 1 / (z + .115); h = 4.5 * q; wi = np.random.default_rng(int(z * 100)).uniform(-1.6, 1.6, 2); (xl, yb), (xr, _) = px(72 + wi[0], 66, q), px(118 + wi[1], 66, q); (xa, ya), (xc, _) = px(72 + wi[0], 66, qa), px(118 + wi[1], 66, qa)
        m = vlak([(xa, ya), (xc, ya), (xr, yb), (xl, yb)]) if yb - ya > 1 else (yy == int(yb)) & (xx >= xl) & (xx <= xr); s.img[m] = ho[1]; s.img[m & ~np.roll(m, 1, 0)] = ho[0]
        if q > .55: s.img[m & (np.abs(yy - (ya + (yb - ya) * .6) - .8 * np.sin(xx / 9 + z * 9)) < .5) & (np.sin(xx / 5. + z * 20) > -.2)] = ho[2]
        m = (yy > yb - .01) & (yy <= yb + h) & (xx >= xl) & (xx <= xr); s.img[m] = ho[3]; s.img[m & (yy <= yb + max(1, h * .4))] = ho[2]
    for X_ in (81, 105):
        a, b = 1 / ver, 1.6; t0, h = 1.7, 3.6
        s.img[vlak([px(X_ + t0 + 3, 66, a), px(X_ + t0 + 3, 66, b), px(X_ - t0 - 1, 66, b), px(X_ - t0 - 1, 66, a)]) & (yy > 76)] = ho[4]                         # voet en schaduw
        s.img[vlak([px(X_ - t0, 66 - h, a), px(X_ - t0, 66 - h, b), px(X_ - t0, 66, b), px(X_ - t0, 66, a)])] = pa[2]
        m = vlak([px(X_ - t0, 66 - h, a), px(X_ + t0, 66 - h, a), px(X_ + t0, 66 - h, b), px(X_ - t0, 66 - h, b)]) | lijn([px(X_, 66 - h, a), px(X_, 66 - h, .5)]); s.img[m] = pa[1]; s.img[lijn([px(X_ - .4, 66 - h, a), px(X_ - .4, 66 - h, b)])] = pa[0]
    # seinlantaarns
    gls = A([K(s, (255, 250, 214), (252, 216, 118), (228, 162, 74), (170, 104, 66)) + i for i in range(4)])
    for z, g_ in ((3.6, 1.5), (2.25, 2.6)): x, y = px(67, 66, 1 / z); lantaarn(s, x, y, 46 / z, g_, pa, gls, ho[4])
    lantaarn(s, 17, 86, 26, 4.6, pa, gls, ro[4])
    # rust op de platforms: een paar keien en een scheur in een groepje, zoals op de kaart
    keien(s, [(212, 59, 5, 6), (219, 62, 3.4, 4)], ro[1:5], int(vlk[2]), 3)
    treden(s, f1, ((134, 60, 20, 5.2, 1), (206, 68, 20, 4.2, 2)), vlk, ro); treden(s, f2, ((88, 109, 18, 4, 3), (36, 108, 14, 3.4, 4)), vlk, ro); keien(s, [(141, 62, 4, 4.6), (134, 63, 2.6, 3)], ro[1:5], int(vlk[2]), 8)
    barsten(s, f1, [(162, 56, [(8, 1), (5, 2), (9, 0)]), (171, 57, [(-3, 3), (-5, 1)])], int(vlk[2]), int(vlk[0]))
    for y, x0, x1, k in ((99, 11, 25, 2), (101, 14, 22, 1), (103, 12, 19, 2)): q = (yy == y) & (xx >= x0) & (xx <= x1) & np.isin(s.img, [L, *wa, *range(gk, gk + 4)]); s.img[q] = gls[k]
    rustig(s, [range(gk, gk + 4), wa[2], wa[3]], 11)
    # een druppel van het gewelf: valt steeds sneller en maakt een kring in het water
    B = [s.img.copy() for _ in range(8)]
    for k, y, h_ in ((1, 35, 2), (2, 37, 3), (3, 43, 3), (4, 54, 3)): B[k][y:y + h_, 27] = pa[0]; B[k][y + 1:y + h_, 28] = pa[1]      # hangt aan de punt van de onderste rotsbank en laat dan los
    for k, a in ((5, 2.6), (6, 5.5), (7, 9)): e = np.hypot((xx - 27.5) / a, (yy - 71) / (a * .32)); B[k][(np.abs(e - 1) < (.42 if k == 5 else .27 if k == 6 else .17)) & (np.isin(s.img, [L, *wa, *range(gk, gk + 4)]))] = pa[1] if k < 7 else wa[0]
    B[5][67:70, 27] = pa[0]; s.film((16, 32, 24, 48), B, 6, wacht=170)
    s.banden = [(0, 0, 0)]; q = np.isin(s.img, ro[5:]) & (xx >= 144) & (xx < 152) & (yy >= 88) & (yy < 96); s.img[q] = ro[4]; paletten(s); return s


def heelt(t, m, n, minst=11):
    """losse spikkels in een kroon gaan op in hun omgeving"""
    for k in range(n): q = (t == k) & m; los = q & ~heel(q, minst); t = np.where(los, np.maximum(np.maximum(np.where(los, -1, np.roll(t, 1, 1)), np.where(los, -1, np.roll(t, -1, 1))), 0) if k == 0 else k - 1, t)
    return t


def kroon(s, x, y, a, b, c, seed, lobben=7, plat=.25):
    """ronde boomkroon: een grote bol met bladlobben erop; licht en schaduw volgen eerst de hele kroon en dan elke lob. c = licht .. donker"""
    r = np.random.default_rng(seed); n = len(c); q = [(0, 0, .62, .66)]
    for k in range(lobben): h = 2 * np.pi * (k + r.uniform(-.18, .18)) / lobben + .3; q.append((np.cos(h) * .62, np.sin(h) * .60 * (1 - plat * (np.sin(h) > 0)), r.uniform(.36, .44), r.uniform(.36, .44)))
    for u, v in ((-.24, -.30), (.28, -.12), (-.10, .22)): q.append((u, v, .36, .36))
    X, Y = dx_(x) / a, (yy - y) / b; t = np.full((H, W), -1)
    for i, (u, v, p, w_) in enumerate(q):
        e = np.hypot((X - u) / p, (Y - v) / w_); h = np.arctan2(Y - v, X - u); e = e * (1 + (.05 if a > 7 else 0) * np.sin(h * max(5, int(p * a * 1.6)) + i * 2)); m = e < 1; z = np.sqrt(np.clip(1 - e * e, 0, 1))
        li = 1 - np.hypot((X - u) / p + .42, (Y - v) / w_ + .55) / 1.05; gr = 1 - np.hypot(X + .34, Y + .46) / .92; w = li * .42 + gr * .80; q_ = np.clip(np.floor((.70 - w) / 1.12 * n), 0, n - 1).astype(int); q_ = np.where((e > 1 - 1.3 / (w_ * b)) & (Y - v > (X - u) * -.4), np.minimum(q_ + 1, n - 1), q_)
        t = np.where(m, q_, t)
    m = t >= 0; onder = m & ~np.roll(m, -1, 0); t = np.where(m, heelt(t, m, n), t); t = np.where(onder, n - 1, t); s.img[m] = np.array(c)[t][m]; return m


def kroon_2(s, x, y, a, b, c, seed, bollen_, blad=2.6):
    """boomkroon uit volle bladgroepen zonder gaten: elke groep is een bol met een geschulpte onderrand, licht linksboven en een donkergroene schaduw;
    de groepen onderaan liggen dieper in de schaduw. bollen_ = (dx, dy, straal) in delen van a en b, van achter naar voren; c = licht .. donker (4)"""
    m = np.zeros((H, W), bool); t = np.zeros((H, W), int); r = np.random.default_rng(seed)
    for u, v, p in bollen_:
        ra, rb = p * a, p * (a + b) / 2; X, Y = (dx_(x + u * a)) / ra, (yy - y - v * b) / rb; ho = np.arctan2(Y, X); n = max(5, int(ra * 2 * np.pi / blad / 1.5)); e = np.hypot(X, Y) * (1 + .055 * np.abs(np.sin(ho * n / 2 + seed + u * 5)) * 2 - .05); q = e < 1
        w = np.hypot(X + .38, Y + .50) + .05 * np.sin(ho * n) + max(0, u * .80 + v * .42) + .12; t = np.where(q, np.select([w < .62, w < 1.02, w < 1.40], [0, 1, 2], 3), t); m |= q
    t = np.where(m & ~np.roll(m, -1, 0), 3, t); t = heelt(t, m, 4, 9); s.img[m] = np.array(c)[t][m]; return m


BOMEN = {'rond': [(-.45, -.10, .52), (.45, -.05, .52), (0, -.45, .55), (-.55, .28, .42), (.48, .30, .46), (0, .22, .55), (-.15, -.18, .5)],
         'hoog': [(0, -.72, .46), (-.32, -.30, .50), (.36, -.24, .50), (-.42, .28, .52), (.44, .34, .50), (0, .10, .56), (0, .48, .46)],
         'breed': [(-.68, .12, .36), (.70, .02, .36), (-.34, -.18, .42), (.36, -.24, .42), (0, .02, .44), (-.36, .26, .34), (.40, .28, .34)],
         'scheef': [(.42, .20, .46), (.10, .28, .46), (-.42, -.22, .54), (.18, -.32, .46), (-.62, .24, .36), (-.12, .04, .5)]}


def boom_2(s, x, voet, a, b, hoog, soort, c, st, seed, dik, gras):
    """halfgrote moerasboom: gebogen stam met een tak die in de kroon verdwijnt, wortelvoet, slagschaduw en een kroon uit bladgroepen"""
    e = np.hypot((dx_(x) - a * .4) / a, (yy - voet - .3) / max(1.2, b * .18)); s.img[(e < 1) & (s.img == L) & (yy >= HOR)] = gras; kl = {'scheef': -.35, 'breed': .15}.get(soort, 0) * a
    m, fx, wa = tak([(x, voet), (x + kl * .1, voet - hoog * .5), (x + kl * .6, voet - hoog), (x + kl, voet - hoog - b * .6)], dik, dik * .7, dik * .28); m &= yy <= voet; s.img[m] = tint(np.array(st), (fx < -.25, 0), (fx < .4, 1), 2)[m]
    sch = m & (yy < voet - hoog * .62); s.img[sch] = st[2]; m, fx, wa = tak([(x + kl * .4, voet - hoog * .7), (x + a * .35, voet - hoog - b * .4)], dik * .55, 1.4, 0); s.img[m] = st[2]
    kroon_2(s, x + kl, voet - hoog - b * .55, a, b, c, seed, BOMEN[soort])


def boompje(s, x, voet, a, b, c, st, seed, dik=2., hoog=None, gras=None):
    """boom van de kaart: ronde kroon op een korte stam met een wortelvoet en een slagschaduw"""
    h = hoog or b * .9; y = voet - h - b * .72; e = np.hypot((dx_(x) - a * .35) / (a * .95), (yy - voet - .4) / max(1., b * .2))
    if gras is not None: s.img[(e < 1) & (s.img == L)] = gras
    for Y in range(int(voet - h - b * .5), int(voet) + 1):
        u = max(0., (Y - voet + dik * 1.2) / (dik * 1.2 + .01)); w = dik / 2 * (1 + .9 * u * u); X = x + .5 * np.sin(Y / 5 + seed); m = (np.abs(dx_(X)) <= w) & (yy == Y); f = dx_(X) / max(w, .5); s.img[m] = tint(np.array(st), (f < -.3, 0), (f < .4, 1), 2)[m]
        if Y < voet - h + b * .22: s.img[m] = st[2]
    return kroon(s, x, y, a, b, c, seed)


def glad(m, keer=2):
    """rand van een masker gladstrijken: bobbels van een enkele pixel verdwijnen"""
    for _ in range(keer): m = sum(np.roll(np.roll(m.astype(int), a, 0), b, 1) for a in (-1, 0, 1) for b in (-2, -1, 0, 1, 2)) >= 8
    return m


def golfjes(s, op, licht, seed, tempo=30, kans=4000):
    """golflijntjes op stil water die rustig twee beeldlijnen op en neer gaan; alleen waar het water kleur op heeft en met rust ertussen"""
    r = np.random.default_rng(seed); uit = [np.array(s.kleur[op][t], float) + (0, 0, 1) for t in range(3)]; aan = [np.array(s.kleur[op][t], float) * .15 + np.array(s.kleur[licht][t], float) * .85 + (0, 0, 2) for t in range(3)]; a = s.k(*[[aan[t], uit[t], uit[t], uit[t]] for t in range(3)]); b = s.k(*[[uit[t], aan[t]] for t in range(3)]); s.kring(a, 4, tempo); s.kring(b, 2, tempo); al = []
    for _ in range(kans):
        y = int(r.integers(HOR + 4, H - 4)); l = int(5 + (y - 50) * .085 + r.uniform(0, 3)); x = int(r.integers(0, W)); X = np.arange(x - 1, x + l + 1) % W
        if not (s.img[y:y + 4, X] == op).all() or any(abs(y - q) < 4 and abs(dx_(p)[0, x]) < 13 or abs(y - q) < 7 and abs(dx_(p)[0, x]) < 7 for p, q in al): continue
        f = len(al) % 2; al.append((x, y))
        for i in range(l): Y, q = y + (i < l * .25 or i >= l * .75), (x + i) % W; s.img[Y, q] = a + 2 * f; s.img[Y + 1, q] = b; s.img[Y + 2, q] = a + 2 - 2 * f
    return len(al)


def poel_2(s, pts, wa, aa, gr, seed, hoog=1.):
    """poel met een echte oever: aan de overkant een schuine aarden wand onder een graslip, daaronder zijn spiegelbeeld, dan water dat naar voren toe
    de lucht weerspiegelt, en aan onze kant een natte moddrand. wa = licht .. donker water, aa = aarde licht .. donker, gr = (graslip, natte grond)"""
    m = vlak(boog(pts + pts[:1], 8)) & ~VOET; m = glad(m, 5) & ~VOET; top_ = np.where(m.any(0), np.argmax(m, 0), 999)[None]; bod = np.where(m.any(0), H - 1 - np.argmax(m[::-1], 0), -1)[None]; d = yy - top_; diep = np.maximum(bod - top_, 1)
    dk = np.clip((1.2 + (yy - 50) * .09) * hoog, 1, 6) + .7 * np.sin(xx * np.pi * 14 / 256 + seed) + .4 * np.sin(xx * np.pi * 32 / 256 + seed); x0 = xx[m].min(); x1 = xx[m].max()
    om = np.zeros_like(m)
    for k in (1, 2): om |= np.roll(m, k, 0) | np.roll(m, k if k < 2 else 1, 1) | np.roll(m, -k if k < 2 else -1, 1)
    om &= ~m & ~VOET & (yy > HOR) & (yy > top_ + diep * .2); s.img[om & (s.img == L)] = gr[1]; ov = om & np.roll(m, 1, 0); s.img[ov] = aa[0]
    w = d / dk; spie = d - dk; gl = 1.0 * np.sin(xx * np.pi * 8 / 256 + seed) + .7 * np.sin(xx * np.pi * 18 / 256 + seed * 2)
    s.img[m] = wa[1]; s.img[m & (spie > diep * .66 + gl)] = wa[0]; s.img[m & (spie < dk * .55 + gl * .6)] = wa[2]; s.img[m & (spie < dk * .2 + gl * .3)] = wa[3]
    fx = np.sin(xx * np.pi * 22 / 256 + seed + d * .3); a_ = m & (d < dk); s.img[a_] = np.where(w > .72, aa[2], np.where(fx > .15, aa[1], np.where(fx > -.7, aa[2], aa[2])))[a_]; s.img[a_ & (d < dk * .4) & (fx > -.2)] = aa[0]; s.img[m & (d < 1)] = gr[0]
    return m


def riet(s, img, x, y, n, h, c, kop, seed, wind=0.):
    """bos riet: sprieten met een buiging, breed onderaan, spits boven; elke derde draagt een bruine sigaar. wind schuift de toppen opzij"""
    r = np.random.default_rng(seed)
    for k in sorted(range(n), key=lambda k: k % 2):
        q = k - (n - 1) / 2; x0 = x + q * 3.; l = h * (1 - .07 * abs(q)) * r.uniform(.8, 1.02); bu = q * .9; y0 = y + (k % 2); siga = k % 2 == 1
        for j in range(int(l) + 1):
            u = j / l; X = int(round(x0 + (bu + wind) * u ** 1.7)); Y = int(y0 - j)
            if not 0 <= Y < H: continue
            img[Y, X % W] = c[0 if u > .45 else 1]
            if u < .6: img[Y, (X + 1) % W] = c[2 if u < .35 else 1]
            if siga and .62 < u < .92: img[Y, X % W] = kop[0]; img[Y, (X + 1) % W] = kop[2]


def mos(img, x, y, b, l, c, wind=0., seed=0):
    """sliert baardmos: een volle bos die smaller wordt en in twee punten eindigt; licht links, donker rechts"""
    for j in range(l):
        u = j / l; w = b * (1 - u) ** .7 * .5 + .5; o = wind * u ** 1.6 + .6 * np.sin(j * .7 + seed)
        for X in range(int(round(x + o - w)), int(round(x + o + w)) + 1):
            f = (X - x - o) / w
            if u > .62 and abs(f) < .3 and b > 3: continue
            if y + j < H: img[y + j, X % W] = c[0 if f < -.25 and j % 4 else 1 if f < .45 else 2]


POLLEN = (("....#.....", "#...#...#.", ".#..##..#.", ".##.##.#.o", "..####.#oo", "..o###oo..", "...oooo..."),
          ("...#...", "#..#.#.", ".#.##.o", ".o##oo.", "..ooo.."), (".#.....", ".#..#.#", "..#.##.", "o.###o.", ".oooo.."), ("..#..", "#.#.#", ".###o", "..oo."))


def bosje(s, x, y, soort, c, om=False):
    """graspol: een waaier van sprieten van ongelijke lengte uit een smalle voet, met de schaduw rechtsonder. x, y = de voet"""
    p = POLLEN[soort]
    for j, rij in enumerate(p):
        for i, t in enumerate(rij[::-1] if om else rij):
            if t != '.': s.img[y - len(p) + 1 + j, (x - len(rij) // 2 + i) % W] = c[0 if t == '#' else 2]


def paddenstoel(s, x, y, a, rood, wit, sch):
    """vliegenzwam van de kaart: bolle hoed met glans en schaduwkant, dikke steel, slagschaduw"""
    s.img[np.hypot((dx_(x) - a * .5) / (a * 1.1), (yy - y) / max(1, a * .32)) < 1] = sch; m = (np.abs(dx_(x)) <= max(.6, a * .28)) & (yy > y - a * 1.0) & (yy <= y); s.img[m] = wit[0]; s.img[m & (dx_(x) > 0)] = wit[1]
    e = np.hypot(dx_(x) / a, (yy - y + a * .8) / (a * .95)); m = (e < 1) & (yy <= y - a * .7); li = -dx_(x) / a * .6 - (yy - y + a * .8) / a * .8; s.img[m] = tint(np.array(rood), (li > .72, 0), (li > .12, 1), 2)[m]
    for u, v in ((-.45, 1.15), (.25, 1.35), (.5, .95)): s.img[int(round(y - a * v)), int(round(x + a * u)) % W] = wit[0]


def rand_(top_):
    """onderrand van een platform per kolom en de diepte daaronder"""
    xs = np.nonzero(top_.any(0))[0]; ran = np.where(top_.any(0), H - 1 - np.argmax(top_[::-1], 0), -99); return xs.min(), xs.max(), ran, yy - ran[None]


def brok(s, x, y, a, b, c, seed, weg=None, hoekig=2.6):
    """groot los rotsblok: schuin bovenvlak in het licht, voorvlak, donkere rechterkant en een donkere onderrand. c = licht .. donker (5)"""
    X, Y = dx_(x) / a, (yy - y) / b; ho = np.arctan2(Y, X); e = (np.abs(X) ** hoekig + np.abs(Y) ** hoekig) ** (1 / hoekig) * (1 + .05 * np.sin(ho * 3 + seed) + .035 * np.sin(ho * 5 + seed * 2)); m = e < 1; m = m if weg is None else m & ~weg
    k = .10 * np.sin(yy * .9 + seed) + .06 * np.sin(xx * .8 + seed); bov = Y < -.38 + .22 * X + k; t = np.select([bov & (X < .30 + k), bov, X < -.52 + k, X < .34 + k + .15 * Y, X < .74], [0, 1, 1, 2, 3], 4); t = np.where((Y > .60 + k) & (t < 4), t + 1, t); s.img[m] = c[t][m]
    r_ = m & ~(np.roll(e < 1, -1, 0) & np.roll(e < 1, -1, 1)); s.img[r_] = c[4]; return m


def zij_blokken(s, top_, ro, nat, seed):
    """Midnight Line: onder het platform liggen grote rotsblokken op elkaar; de onderste staan met een natte, donkere voet in het water"""
    x0, x1, ran, d = rand_(top_); r = np.random.default_rng(seed); al = np.zeros((H, W), bool)
    for rij, (y_, b_, in_, br) in enumerate(((14., 5.2, 43, 22.), (5.6, 6.6, 25, 25.))):
        x = x0 + in_; k = 0
        while x < x1 - (9, 5)[rij] - 4:
            a = min(br * r.uniform(.72, 1.18) / 2 * 1.25, (x1 - x) + 1); cx = x + a * .82; f = min(cx - x0, x1 - cx) / (x1 - x0) * 2; kl = min(1., .45 + f * 1.6); X = int(np.clip(cx, x0, x1)); al |= brok(s, cx, ran[X] + y_ * kl + r.uniform(-.5, .5), a, b_ * kl * r.uniform(.92, 1.1), np.array([ro[0], ro[1], ro[2], ro[4], ro[6]]) if cx < x0 + (x1 - x0) * .72 else ro[[1, 2, 3, 4, 6]], seed + k + 9 * rij, top_); x += a * 1.70; k += 1
    ov_ = (d > 0) & (d <= np.clip(np.minimum(xx - x0, x1 - xx) * .22 + 1, 0, 6)) & ~al & ~top_ & (xx >= x0) & (xx <= x1); s.img[ov_] = ro[4]; s.img[ov_ & ~np.roll(ov_, -1, 0)] = ro[6]; al |= ov_
    al &= ~top_; bod = np.where(al.any(0), H - 1 - np.argmax(al[::-1], 0), -99)[None]; v = al & (d > 8) & (yy > bod - 3 - .8 * np.sin(xx * .5)); oud = s.img.copy()
    for k in range(1, 6): s.img[v & (oud == ro[k])] = ro[min(k + 2, 6)]
    gat = (d > 0) & (yy < bod) & ~al & ~top_ & (xx > x0 + 25) & (xx < x1 - 12); s.img[gat] = ro[6]; al |= gat; s.img[al & (d == 1)] = ro[5]; l_ = (yy == bod + 1) & (bod > 0) & (d > 8) & (np.sin(xx * .42 + seed) > -.55); s.img[l_ & ~top_] = nat[0]; l_ = (yy == bod + 3) & (bod > 0) & (d > 8) & (np.sin(xx * .21 + seed * 2) > .25); s.img[l_] = nat[1]; return al


def zij_brokken(s, top_, c, seed):
    """Outer Sielo: afgebroken maanrots, een handvol grote schuine brokken met scherpe vlakken en een puntige onderkant"""
    x0, x1, ran, d = rand_(top_); r = np.random.default_rng(seed); u_ = (xx - x0) / (x1 - x0); al = (d > 0) & (d <= 9 * np.clip(np.sin(np.pi * np.clip(u_, 0, 1)) * 2.4, 0, 1) + .8 * np.sin(xx / 4.)) & ~top_ & (xx >= x0) & (xx <= x1); s.img[al] = np.where(u_ < .5, c[3], c[4])[al]; st_ = [x0, x0 + 22, x0 + 43, x0 + 71, x0 + 92, x0 + 108, x1]
    n = len(st_) - 1; Y = lambda x: float(ran[int(np.clip(round(x), x0, x1))])
    for i in sorted(range(n), key=lambda i: (i * 2) % 3):
        a, b = st_[i] - 1.5 * (i > 0), st_[i + 1] + 1.5 * (i < n - 1); m_ = (a + b) / 2; f = min(m_ - x0, x1 - m_) / (x1 - x0) * 2; h = (7 + 8 * min(1, f * 1.5)) * r.uniform(.86, 1.12); nk = a + (b - a) * r.uniform(.36, .52); tp = a + (b - a) * r.uniform(.38, .62); do = int(i > n * .55)
        v1, v2, v3, v4 = (nk, Y(nk) - 1), (nk + r.uniform(-1, 3), Y(nk) + h * .48), (tp, Y(tp) + h * .92), None; v5 = (tp + (b - a) * .26, Y(tp) + h * .98); la = (a + (b - a) * .12, Y(a) + h * .52); lb = (b - (b - a) * .10, Y(b) + h * .55)
        if i == 0: la = (a + 6, Y(a) + h * .7)
        if i == n - 1: lb = (b - 6, Y(b) + h * .7)
        for p, t in (([(a, Y(a) - 2), v1, v2, la], 0 + do), ([la, v2, v3], 1 + do), ([v1, (b, Y(b) - 2), lb, v2], 1 + do), ([v2, v5, v3], 2 + do), ([v2, lb, v5], 3 + do)):
            m = vlak(p) & ~top_ & (d > 0); s.img[m] = c[min(t, 5)]; al |= m
        s.img[lijn([v1, v2]) & ~top_ & (d > 0)] = c[do]; s.img[lijn([la, v2]) & ~top_ & (d > 0)] = c[do]; s.img[lijn([(b, Y(b)), lb]) & ~top_ & (d > 0)] = c[5]
    al &= ~top_; gat = (d > 0) & (d < 4) & ~al & ~top_ & (xx > x0 + 1) & (xx < x1 - 1); s.img[gat] = c[4]; al |= gat; s.img[al & (d == 1)] = c[4]; s.img[al & ~np.roll(al, -1, 0)] = c[5]; return al


def zij_zand(s, top_, za, ma, ho, seed):
    """Station Unknown: aangestampt zand in zachte lagen, tegengehouden door oude bielzen met paaltjes ervoor. za, ma, ho = licht .. donker"""
    x0, x1, ran, d = rand_(top_); u = (xx - x0) / (x1 - x0); vorm = np.clip(1 - np.abs(u * 2 - 1) ** 3.2, 0, 1); h = np.minimum((3 + 5.4 * vorm) + .6 * np.sin(xx / 7. + seed) + .3 * np.sin(xx / 3.1), 87 - ran[None]); m = (d > 0) & (d <= h) & (ran[None] > 0) & ~top_ & (xx - x0 >= .55 * d) & (x1 - xx >= .55 * d)
    g = d + .8 * np.sin(xx / 13. + seed) + .5 * np.sin(xx / 5.7); t = np.select([g < 3.4, g < 6.0], [0, 1], 2) + (u > .66); c = np.array([za[2], ma[0], ma[1], ma[2], ma[3]]); s.img[m] = c[t][m]
    for k, ph in ((3.4, 0), (6.0, 2)): q = m & (np.abs(g - k) < .5) & (np.sin(xx / 6.3 + ph) > -.45); s.img[q] = np.where(u < .6, za[1], ma[0])[q]
    s.img[m & (d <= 1)] = ma[2]; o = m & ~np.roll(m, -1, 0) & (d > 2); s.img[o] = ma[3]
    for a, b, d0, d1 in ((148, 205, 1, 3), (155, 197, 5, 7)):               # twee bielzen die de bocht van het platform volgen
        q = (xx >= a) & (xx <= b) & (d >= d0) & (d <= d1); f = (d - d0) / (d1 - d0); s.img[q] = tint(ho, (f < .2, 0), (f < .6, 1), (f < .9, 2), 3)[q]; s.img[q & (np.abs(d - d0 - 2 - .8 * np.sin(xx / 7. + a)) < .5) & (np.sin(xx / 4.6 + a) > 0)] = ho[2]; s.img[(xx >= b - 1) & (xx <= b) & (d >= d0) & (d <= d1)] = ho[3]; s.img[(xx == a) & (d >= d0) & (d <= d1)] = ho[0]; q = (xx > a + 1) & (xx <= b) & (d == d1 + 1); s.img[q] = ma[4]
    for x in (161, 190): q = (xx >= x) & (xx <= x + 4) & (d >= 1) & (yy <= 87); s.img[q] = tint(ho, (xx <= x, 1), (xx <= x + 1, 0), (xx <= x + 2, 1), (xx <= x + 3, 2), 3)[q]; s.img[q & (d <= 1)] = ho[0]; s.img[(xx == x + 5) & (d >= 3) & (yy <= 86)] = ma[4]
    return m


def wortels(s, top_, st, don, lijst):
    """wortels die uit de aarde onder het platform komen: dik bij het gras, dun en omgekruld onderaan. lijst = (x, dikte, [(dx, d), ...])"""
    x0, x1, ran, d = rand_(top_)
    for x, w, pt in lijst:
        y0 = ran[int(x)]; p = [(x, y0 - 2)] + [(x + a, y0 + b) for a, b in pt]; m, fx, wa = tak(p, w, 1.3, 0); m &= ~top_ & (d > 0); sch = np.roll(np.roll(m, 1, 1), 1, 0) & ~m & (d > 0); s.img[sch & (s.img != L)] = don; s.img[m] = tint(np.array(st), (fx < -.25, 0), (fx < .45, 1), 2)[m]


WORT = [(124, 3.2, [(3, 5), (1, 9)]), (137, 4.2, [(-3, 5), (1, 10), (7, 13)]), (151, 3, [(4, 5), (3, 11), (-1, 14)]), (163, 5, [(-3, 4), (-8, 7), (-14, 10)]), (168, 3.6, [(5, 5), (8, 10), (14, 12)]), (188, 4.6, [(2, 5), (-3, 10), (-1, 15), (4, 17)]), (203, 3.2, [(4, 5), (2, 10), (5, 13)]), (217, 3.8, [(-4, 4), (-6, 9), (-12, 11)])]


def aarde_gras(s, top_, gr, seed):
    """gras dat over de rand hangt, in plukken van ongelijke lengte; ook over de bovenkant van de wortels"""
    x0, x1, ran, d = rand_(top_); h = 1.9 + 1.5 * np.abs(np.sin(xx / 4.1 + seed)) * (np.sin(xx / 17. + seed) > -.4) + .8 * np.sin(xx / 9.7); q = (d > 0) & (d <= h) & (xx > x0 + 1) & (xx < x1 - 1) & ~top_; s.img[q] = gr[1]; s.img[q & (xx > x0 + (x1 - x0) * .7)] = gr[2]; s.img[q & (d > h - 1)] = gr[2]


def aarde(s, top_, hoog, gr, aa, seed):
    """zijkant van een graseiland: aarde met een grillige onderkant, licht links en donker rechts, en gras dat over de rand hangt"""
    m = rotsblok(s, top_, hoog, aa, seed, .3, .35, 1.3); ran = np.where(top_.any(0), H - 1 - np.argmax(top_[::-1], 0), -99)[None]; d = yy - ran; h = 1.6 + 1.1 * np.sin(xx / 2.3 + seed) + .9 * np.sin(xx / 5.1 + seed * 2); q = (d > 0) & (d <= h) & (m | np.roll(m, -1, 0)); s.img[q] = gr[1]; s.img[q & (d > h - 1)] = gr[2]; return m


def moeras_2(zon):
    s = Scene('onweersmoeras_2'); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(70, 88, 58), (84, 56, 58), (18, 34, 44)]; r = np.random.default_rng(12); A = np.array
    s.helling = [(0, (52, 62, 76), (44, 30, 62), (6, 9, 24)), (24, (104, 120, 116), (124, 62, 82), (22, 34, 56)), (38, (178, 188, 146), (232, 124, 82), (50, 78, 94)), (47, (228, 226, 164), (255, 196, 116), (92, 128, 126)),
                 (48, (146, 158, 96), (184, 126, 80), (46, 76, 80)), (66, (116, 136, 80), (142, 92, 72), (34, 60, 70)), (111, (78, 102, 66), (88, 56, 64), (20, 40, 52))]
    s.img[:] = L; zo = s.k([(252, 248, 206), (236, 234, 180)], [(255, 244, 186), (255, 214, 128)], [(240, 244, 226), (150, 176, 170)])
    if zon: x, y, a = zon; d = np.hypot(dx_(x), yy - y); s.img[(d < a + (2.4 if a > 6 else 1.3)) & (yy < HOR)] = zo + 1; s.img[(d < a) & (yy < HOR)] = zo
    wo = s.k([(138, 150, 142), (108, 120, 122), (82, 93, 102), (60, 70, 83), (36, 44, 54)], [(214, 122, 100), (164, 82, 94), (118, 58, 86), (82, 42, 76), (48, 26, 54)], [(64, 84, 104), (44, 60, 84), (30, 42, 66), (20, 28, 50), (10, 16, 34)])
    wt = [(236, 238, 212), (255, 224, 170), (186, 204, 226)]; fl = []                 # verre bliksem: een wolk licht langzaam van binnen op, eens per tien seconden
    for k in range(4):
        rust = [np.array(s.kleur[wo + k][t], float) + (0, 0, 1) for t in range(3)]; aan = [rust[t] * (1 - f) + np.array(wt[t]) * f for t, f in ((0, (.62, .5, .38, .25)[k]), (1, (.55, .45, .34, .22)[k]), (2, (.5, .4, .3, .2)[k]))]
        half = [rust[t] * .72 + aan[t] * .28 for t in range(3)]; fl.append(s.k(*[[aan[t], half[t]] + [rust[t]] * 6 for t in range(3)])); s.kring(fl[-1], 8, 76)
    don = wo + 4
    def wolk_(x, y, a, b, tint_, seed, bliksem=None):
        q = np.random.default_rng(seed); bl = []
        for u in np.linspace(-1, 1, 6): bl.append((x + u * a * .8, y + q.uniform(-.1, .34) * b, a * q.uniform(.24, .34), b * q.uniform(.42, .62) * (1.15 - .4 * abs(u))))
        for u in (-.5, .45, -.05): bl.append((x + (u + q.uniform(-.1, .1)) * a, y - b * q.uniform(.35, .6), a * q.uniform(.26, .36), b * q.uniform(.5, .66)))
        bl = [bl[i] for i in np.argsort([e[1] for e in bl])]; t_ = bollen(bl, 3, seed, begin=.74, blad=.02, grof=8); m = (t_ > 0) & (yy < 40)
        for k in range(3): s.img[m & (t_ == k + 1)] = wo + tint_ + k if bliksem is None else fl[tint_ + k] + bliksem
    for x, y, a, b, t_, sd in ((30, 31, 24, 5, 0, 1), (84, 28, 20, 5, 0, 2), (178, 32, 22, 4.5, 0, 3), (222, 29, 24, 6, 0, 4)): wolk_(x, y, a, b, t_, sd)
    for x, y, a, b, t_, sd, bk in ((44, 17, 40, 10, 1, 5, None), (190, 20, 36, 9, 1, 7, None), (243, 14, 26, 11, 1, 8, None), (122, 19, 36, 13, 1, 26, 3)): wolk_(x, y, a, b, t_, sd, bk)
    for x, y, a, b, t_, sd in ((8, 7, 40, 14, 2, 9), (74, 2, 34, 11, 2, 10), (172, 5, 40, 13, 2, 11), (226, 1, 34, 11, 2, 12), (124, -5, 34, 11, 2, 22)): wolk_(x, y, a, b, t_, sd)
    g = A([s.k([c], [d], [e]) for c, d, e in (((164, 178, 94), (236, 160, 86), (96, 140, 122)), ((112, 144, 78), (182, 114, 74), (64, 106, 104)), ((74, 112, 68), (128, 80, 72), (40, 74, 86)), ((44, 78, 60), (80, 48, 66), (22, 46, 64)))])
    st = A([s.k([c], [d], [e]) for c, d, e in (((186, 142, 104), (224, 142, 96), (92, 102, 126)), ((132, 94, 76), (156, 86, 76), (58, 66, 92)), ((84, 58, 60), (98, 52, 64), (34, 40, 66)))]); aa = A([*st, don])
    # bosrand in de verte: rijen ronde bomen zoals op de kaart, in de nevel; de voorste rij heeft stammen
    v1 = A([s.k([c], [d], [e]) for c, d, e in (((170, 180, 138), (222, 124, 88), (72, 104, 112)), ((138, 156, 112), (186, 100, 80), (56, 86, 98)), ((104, 130, 92), (152, 80, 76), (44, 70, 84)))])
    for i in range(20): x = i * 12.8 + r.uniform(-1.5, 1.5); kroon(s, x, 41 + 1.6 * np.sin(i * 1.9) + 2 * np.exp(-(dx_(118)[0, int(x) % W] / 26) ** 2), 8.4, 6.6, v1[[0, 0, 1]], 40 + i, 5)
    s.img[(yy > 42) & (yy < HOR) & np.isin(s.img, [L, zo, zo + 1])] = v1[0]
    for i in range(18): x = i * 14.2 + 5 + r.uniform(-2, 2); boompje(s, x, 48 + (i % 2), 7, 5.4, [v1[1], v1[2], g[2]], [st[1], st[1], st[2]], 70 + i, 1.4, 3)
    # poelen
    wa = A([s.k([c], [d], [e]) for c, d, e in (((150, 168, 146), (244, 156, 106), (92, 124, 138)), ((106, 132, 124), (196, 108, 94), (56, 86, 106)), ((72, 98, 98), (138, 74, 86), (34, 58, 80)), ((46, 66, 74), (88, 46, 72), (20, 36, 58)))])
    pm = [poel_2(s, pts, wa, aa, (g[2], g[2]), k, h) for k, (pts, h) in enumerate((([(76, 56), (90, 53.5), (108, 54), (117, 57), (108, 60), (94, 61), (82, 60)], 1.5), ([(-28, 60), (-8, 56.5), (14, 57), (34, 59), (42, 63), (28, 67), (6, 69), (-18, 67)], 1.3),
                             ([(47, 80), (54, 75), (66, 73), (82, 71), (98, 72), (110, 76), (114, 82), (110, 88), (111, 93), (104, 98), (90, 99), (74, 98), (60, 95), (50, 88)], 1.2), ([(148, 98), (160, 94), (182, 93), (206, 92), (230, 92), (248, 96), (251, 101), (242, 106), (222, 108), (196, 107), (168, 106), (153, 103)], .75)))]
    # middelgrote bomen
    for x, v, a, b, ho, so, sd, dk in ((206, 48, 8, 5.4, 4, 'breed', 3, 2.4), (156, 48, 7, 7.6, 3.6, 'hoog', 4, 2.8), (133, 50, 8, 5.6, 4.5, 'scheef', 6, 2.6), (96, 53, 11, 8.6, 8, 'rond', 9, 4), (231, 52, 14, 9.6, 9, 'breed', 7, 4.6)): boom_2(s, x, v, a, b, ho, so, g, st, sd, dk, g[2])
    # de oude knoestige boom
    e = np.hypot((dx_(34)) / 36, (yy - 97) / 6.5); s.img[(e < 1) & (s.img == L)] = g[2]
    for p_, a, b, vt in (([(26, 92), (24, 76), (33, 60), (27, 44), (34, 28), (31, 8), (36, -8)], 17, 9, 0), ([(30, 56), (42, 44), (58, 41), (70, 32), (74, 22)], 8, 3, 0), ([(28, 46), (14, 36), (6, 22), (9, 6), (4, -8)], 8, 4, 0), ([(58, 41), (72, 43), (84, 38)], 4, 1.6, 0),
                         ([(24, 86), (12, 91), (2, 98), (-8, 100)], 10, 2.4, 0), ([(27, 88), (38, 93), (46, 97), (54, 98)], 9, 2.2, 0), ([(25, 88), (24, 97), (17, 103)], 9, 2.4, 0), ([(29, 88), (32, 96), (39, 102)], 7, 2, 0), ([(22, 84), (10, 86), (-2, 88)], 6, 1.8, 0)):
        m, fx, wa_ = tak(p_, a, b, vt); schors(s, m, fx, int(st[0]), wa_, 17 if a > 10 else 11 if a > 7 else 0); s.img[rand(m) & (fx > .5)] = don
    for x, y, a, b in ((179, 77, 60, 13), (62, 63.5, 13, 2.6), (128, 100, 24, 5), (208, 53, 30, 2)): f = np.hypot(dx_(x) / a, (yy - y) / b) * (1 + .07 * np.sin(np.arctan2((yy - y) / b, dx_(x) / a) * 7 + x)); s.img[(f < 1) & (s.img == L)] = g[2]      # schaduw en dieper gras
    # platforms: graseilanden met een aarden zijkant
    f1 = blad(s, FOE, 9, g[0], g[1], g[2]); aarde(s, f1, 11, g, aa, 5); wortels(s, f1, st, don, WORT); aarde_gras(s, f1, g, 5); f2 = blad(s, ME, 12, g[0], g[1], g[2])
    # gras in groepjes: groot vooraan, klein achteraan
    for x, y, k, om in ((125, 104, 0, 0), (116, 102, 2, 0), (249, 88, 0, 1), (241, 90, 3, 0), (61, 67, 1, 0)): bosje(s, x, y, k, g[[0, 2, 3]], om)
    for x, y, k, om in ((136, 64, 0, 0), (145, 63, 3, 0), (170, 56, 1, 0), (178, 55, 3, 0), (213, 67, 0, 1), (204, 68, 2, 0), (184, 72, 1, 1), (192, 73, 3, 0), (201, 58, 2, 1), (20, 110, 1, 0), (28, 109, 3, 0), (63, 108, 0, 0), (73, 109, 1, 1), (101, 109, 2, 0), (110, 110, 3, 0)): bosje(s, x, y, k, g[[0, 2, 2]], om)
    pa = A([s.k([c], [d], [e]) for c, d, e in (((246, 132, 96), (255, 140, 96), (184, 104, 132)), ((214, 66, 58), (206, 58, 58), (130, 56, 94)), ((142, 40, 54), (134, 36, 60), (78, 36, 74)))]); wi = A([zo, zo + 1])
    for x, y, a in ((139, 98, 4.2), (131, 94, 3), (68, 65, 2.6)): paddenstoel(s, x, y, a, pa, wi, g[3])
    # lelieblad
    for x, y, a in ((70, 88, 7), (82, 92, 5), (210, 101, 7), (221, 103, 4.5), (100, 58, 3)):
        e = np.hypot(dx_(x) / a, (yy - y) / (a * .36)); ho = np.arctan2((yy - y) * 2.6, dx_(x)); m = (e < 1) & (np.abs(ho + .6) > .32) & np.isin(s.img, wa); s.img[np.roll(m, 1, 0) & ~m] = wa[3]; s.img[m] = g[1]; s.img[m & (e > .62) & (ho < -.2)] = g[0]; s.img[m & (e > .6) & (ho > .2)] = g[2]
    golfjes(s, int(wa[1]), int(wa[0]), 7)
    # baardmos en riet wiegen
    basis = s.img.copy(); kader = []
    for w in (0, 1, 2, -1, -2):
        b = basis.copy()
        for x, y, br, l, sd in ((44, 45, 5, 13, 1), (52, 43, 4, 9, 2), (61, 43, 6, 15, 3), (70, 43, 4, 10, 4), (78, 42, 4, 8, 5)): mos(b, x, y, br, l, g[[0, 1, 3]], w, sd)
        riet(s, b, 104, 91, 5, 18, g[[0, 1, 3]], st, 5, w); riet(s, b, 157, 102, 5, 14, g[[0, 1, 3]], st, 8, w); riet(s, b, 241, 104, 5, 15, g[[0, 1, 3]], st, 11, w * .99); kader.append(b)
    s.img[:] = kader[0]; s.kader = kader; s.banden = [(0, 0, 0)]; return s


def onweersmoeras_2():
    s = moeras_2(None); s.anders = {1: moeras_2((114, 40, 9)).img, 2: moeras_2((113, 33, 5)).img}
    for v, f in (((40, 40, 48, 24), 0), ((88, 64, 32, 32), 20), ((144, 80, 24, 24), 40), ((224, 80, 32, 32), 60)): s.film(v, s.kader, 13, [0, 1, 2, 1, 0, 3, 4, 3], 0, f)
    paletten(s); return s


def planeet(s, x, y, R, pl, helling_=.27, kijk=.19, vlek=None, zee=None, stroom=None):
    """gasplaneet als echte bol: de banden liggen op de breedtegraden en buigen dus mee, het licht komt van linksboven en loopt in sikkels weg.
    vlek = plaats van een ovale storm langs zijn band, -1 .. 1 (None = achterlangs). Geeft het masker"""
    dx, dy = (xx - x + .5) / R, (yy - y + .5) / R; q = dx * dx + dy * dy; m = q < 1; nz = np.sqrt(np.clip(1 - q, 0, 1)); ax = np.array([np.sin(helling_) * np.cos(kijk), -np.cos(helling_) * np.cos(kijk), np.sin(kijk)])
    br = dx * ax[0] + dy * ax[1] + nz * ax[2]; e1 = np.array([np.cos(helling_), np.sin(helling_), 0]); e2 = np.cross(ax, e1); lo = np.arctan2(dx * e1[0] + dy * e1[1], np.abs(dx * e2[0] + dy * e2[1] + nz * e2[2]))
    b = br + .020 * np.sin(lo * 5 + br * 7) + .010 * np.sin(lo * 11 + 2); grens = np.array([-.84, -.66, -.46, -.20, -.04, .22, .36, .60, .74, .90]); soort = np.array([1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1])[np.searchsorted(grens, b)]
    if stroom is not None:                                                  # stroom = 0 .. 1: de golven en wolkenslierten schuiven een golflengte op langs hun band, buurbanden tegen elkaar in
        i = np.abs(br[..., None] - grens).argmin(-1); n = np.array([5, 5, 5, 6, 6, 5, 5, 6, 5, 5])[i]; g = n * lo + 2 * np.pi * stroom * np.where(i // 2 % 2, 1, -1) + i * 1.9
        b = br + np.array([0, .04, .05, .06, .06, .06, .06, .045, .035, 0])[i] * (np.sin(g) + .35 * np.sin(2 * g + 1)); soort = np.array([1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1])[np.searchsorted(grens, b)]
        for c_, n, ri, o in ((-.33, 4, 1, 2.6), (.09, 4, -1, 1.2)):         # lange wolkenslierten midden in de twee breedste banden
            g = (n * lo + 2 * np.pi * stroom * ri + o) % (2 * np.pi) - np.pi; soort = np.where((g / 1.5) ** 2 + ((br - c_ - .02 * np.sin(g)) / .05) ** 2 < 1, 1 - soort, soort)
        for _ in range(3): soort = (sum(np.roll(np.roll(soort, v, 0), h, 1) for v in (-1, 0, 1) for h in (-1, 0, 1)) > 4).astype(int)      # geen losse spikkels
    w = np.hypot(dx + .36, dy + .34) + .012 * np.sin(np.arctan2(dy, dx) * 9); t = np.select([w < .84, w < 1.12, w < 1.32], [1, 2, 3], 5) + 5 * soort; t = np.where(np.hypot(((dx + .38) * np.cos(helling_) + (dy + .36) * np.sin(helling_)) / .30, (-(dx + .38) * np.sin(helling_) + (dy + .36) * np.cos(helling_)) / .13) < 1, 0, t); t = np.where((w > 1.38) & (q > .87), 4 + 5 * soort, t)      # teruggekaatst licht langs de donkere rand
    if vlek is not None:
        e = np.hypot((dx * e1[0] + dy * e1[1] - vlek) / .175, (br - .47) / .115); sc = np.select([w < .84, w < 1.12, w < 1.32], [0, 1, 2], 3); t = np.where(e < 1, np.array([2, 3, 4, 5])[sc], t); t = np.where(e < .5, np.array([7, 8, 9, 10])[sc], t)      # storm: een tint donkerder dan de wolken, met een dieper hart
    if zee is None: zee = s.img
    zee[m] = pl[np.clip(np.floor(t).astype(int), 0, len(pl) - 1)][m]; return m


def nevel(s, pts, ne, seed, dik):
    """sterrennevel met vorm: een sliert van stapelbollen, licht van linksboven, met een donkere waas eromheen"""
    r = np.random.default_rng(seed); al = []
    for i in range(len(pts) - 1):
        for u in np.linspace(0, 1, 5)[:-1]: x, y = np.array(pts[i]) * (1 - u) + np.array(pts[i + 1]) * u; a = dik * (.65 + .5 * np.sin(np.pi * (i + u) / (len(pts) - 1))) * r.uniform(.85, 1.15); al.append((x + r.uniform(-2, 2), y + r.uniform(-.5, .5) * dik, a * 1.15, a * .72))
    w = np.zeros((H, W), bool)
    for x, y, a, b in al: w |= np.hypot(dx_(x) / (a + 6), (yy - y) / (b + 5)) < 1
    s.img[w & (yy < HOR)] = ne[-1]; al.sort(key=lambda q: q[1]); t = bollen(al, 3, seed, begin=.86, blad=.03, grof=9, rand=False); m = (t > 0) & (yy < HOR); s.img[m] = ne[np.clip(t - 1, 0, 2)][m]


def gasnevel(s, slierten, ne, seed, tot=44):
    """ijle, lichtgevende nevel: slierten gas met een heldere kern die naar buiten in treden uitdooft; draden lopen mee met de stroom.
    slierten = (punten, dikte, sterkte); ne = van buiten (bijna zwart) naar kern (helder)"""
    r = np.random.default_rng(seed); golf = lambda k, a: sum(np.sin(xx * 2 * np.pi * n / 256 * k + yy * q + p) / (i + 1) for i, (n, q, p) in enumerate(zip((2, 5, 9), r.uniform(-.16, .16, 3) * k, r.uniform(0, 6.3, 3)))) * a
    X, Y = xx + golf(1, 3.2), yy + golf(1, 2.0) + golf(2, .8); veld = np.zeros((H, W))
    for pts, dik, st in slierten:
        p = np.array(boog(pts, 12), float); u = np.linspace(0, 1, len(p)); D = np.stack([np.hypot(((X - a + W / 2) % W - W / 2) * .62, Y - b) / (dik * (.35 + .75 * np.sin(np.pi * t) ** .8)) for (a, b), t in zip(p, u)]); veld = np.maximum(veld, st * np.exp(-D.min(0) ** 1.5)) + .22 * np.minimum(veld, st * np.exp(-D.min(0) ** 1.5))
    draad = .5 + .5 * np.sin(Y * .95 + xx * .10 + golf(1, 1.6)); veld = veld * (.62 + .50 * draad); veld = sum(np.roll(np.roll(veld, a, 0), b, 1) for a in (-1, 0, 1) for b in (-2, -1, 0, 1, 2)) / 15
    t = np.digitize(veld, [.14, .27, .43, .62, .82][:len(ne)]); t = heelt(t, np.ones((H, W), bool), 6, 9); m = (t > 0) & (yy < tot); s.img[m] = ne[np.clip(t - 1, 0, len(ne) - 1)][m]


def kristal_2(s, x, voet, delen, c, sch, gl):
    """cluster kristallen als zeskantige zuilen: linkervlak in het licht, voorvlak, rechtervlak in de schaduw, en een punt met drie eigen vlakken.
    delen = (dx, hoogte, halve breedte, scheef), van achter naar voren; c = wit .. donker (5); gl = gekleurde gloed op de grond"""
    br = max(abs(d[0]) + d[2] for d in delen); s.img[(np.hypot(dx_(x) / (br * 1.7), (yy - voet) / (br * .42)) < 1) & ~VOET] = gl; s.img[(np.hypot(dx_(x + br * .8) / (br * 1.3), (yy - voet - .3) / (br * .24)) < 1)] = sch
    for dx, h, b, k in delen:
        X, tx = x + dx, x + dx + k; sch_ = voet - h + b * 1.8; v = voet + (1 if abs(dx) < 3 else 0); L1, L2 = -.42, .34; P = lambda f, t: (X + f * b + (tx - X) * t, v - (v - sch_) * t); top_ = (tx + b * .1, voet - h)
        for f0, f1, kl in ((-1, L1, 1), (L1, L2, 2), (L2, 1, 3)): s.img[vlak([P(f0, 0), P(f0, 1), P(f1, 1), P(f1, 0)])] = c[kl]
        z = lambda f: (P(f, 1)[0], P(f, 1)[1] + (b * .5 if abs(f) < .9 else 0))
        for f0, f1, kl in ((-1, L1, 0), (L1, L2, 1), (L2, 1, 3)): s.img[vlak([z(f0), top_, z(f1)])] = c[kl]
        if b > 2: s.img[lijn([P(L1, .06), P(L1, .94)])] = c[0]; s.img[lijn([P(L2, .0), P(L2, .5)])] = c[4]
        m = vlak([P(-1, 0), P(-1, .16), P(L1, .10), P(L2, .20), P(1, .13), P(1, 0)]); s.img[m] = np.where(xx < X + L1 * b, c[2], np.where(xx < X + L2 * b, c[3], c[4]))[m]


def krater_2(s, x, y, a, b, c):
    """kuil met een opgeworpen wal: buitenkant links licht en rechts donker, een lichte kam, binnenin schaduw onder de linkerrand en licht op de overkant. c = licht .. donker (4)"""
    ho = np.arctan2((yy - y) / b, dx_(x) / a); w = 1 + .05 * np.sin(ho * 5 + x) + .03 * np.sin(ho * 9 + y); e = np.hypot(dx_(x) / a, (yy - y) / b) / w; zon = -np.cos(ho) * .75 - np.sin(ho) * .66; d = max(1.6, a * .24); u = np.hypot(dx_(x) / (a + d), (yy - y) / (b + d * .42)) / w; vr_ = ~VOET
    s.img[(u < 1) & (zon > -.05) & vr_] = c[1]; s.img[(u < 1) & (zon <= -.05) & vr_ & (b > 2.3)] = c[3]; n = (e < 1) & vr_; s.img[n] = c[2]
    s.img[n & (np.hypot((dx_(x) - a * .20) / a, (yy - y - b * .42) / b) / w >= .92)] = c[4]; s.img[n & (np.hypot((dx_(x) + a * .16) / a, (yy - y + b * .34) / b) / w >= .98)] = c[1]
    k = vr_ & ~n & (np.roll(n, 1, 0) | np.roll(n, -1, 0) | np.roll(n, 1, 1) | np.roll(n, -1, 1)); s.img[k] = c[0]


def koepel_2(s, x, voet, a, h, gl, gr, ro, me, rood, seed=3, groot=True):
    """glazen halve bol met een tuin erin: ring in perspectief, vloer, planten met volume, gebogen spanten en een glans die de ronding volgt"""
    b = a * .24; rg = max(2, int(round(a * .17))); X = dx_(x); F = lambda k=0., d=0.: np.hypot(X / (a + d), (yy - voet - k) / (b + d * .3)); schaal = a / 33
    s.img[np.hypot((X - a * .30) / (a * 1.12), (yy - voet - rg - 1) / (b * 1.02)) < 1] = ro[3]
    for k in range(rg, -1, -1):                                             # ring: een lage cilinder, licht links en donker rechts
        m = F(k, 2.2) < 1; f = X / a; s.img[m] = tint(me, (f < -.72, 1), (f < -.30, 0), (f < .25, 1), (f < .72, 2), 3)[m]
    if groot:
        m = (F(rg * .5, 2.2) < 1) & ~(F(rg * .5 - 1.2, 2.2) < 1) & (yy > voet); s.img[m] = tint(gl, (X < 0, 1), (X < a * .6, 2), 3)[m]
    s.img[F(0, 2.2) < 1] = me[0]; s.img[(F(.6, .9) < 1) & groot] = me[2]
    d2 = (X / a) ** 2 + ((voet - yy) / h) ** 2; bol = ((d2 < 1) & (yy <= voet)) | (F() < 1); nx, ny = X / a, np.clip((voet - yy) / h, 0, 1); nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1)); li = -nx * .62 + ny * .48 + nz * .40
    s.img[bol] = tint(gl, (li > .78, 1), (li > .30, 2), (li > -.22, 3), 4)[bol]; vl = F(0, -1.) < 1; s.img[vl] = gr[2]; s.img[vl & (np.hypot((X + a * .15) / (a * .75), (yy - voet - b * .1) / (b * .62)) < 1)] = gr[1]
    if groot:
        for u, v, p, q, sd in ((-.62, -.10, .20, .24, 1), (.60, -.12, .21, .27, 2), (.08, -.42, .25, .34, 3)): kroon(s, x + u * a, voet + v * b - q * h * .95, p * a, q * h, gr, seed + sd, 6)
        for Y in range(int(voet - .30 * h), int(voet + b * .1)):              # een boompje met stam midden in de tuin
            for j, kl in ((-1, me[1]), (0, me[2]), (1, me[3])): s.img[Y, int(x - .22 * a) + j] = kl
        kroon(s, x - .22 * a, voet - .46 * h, .27 * a, .25 * h, gr, seed + 9, 7)
        for u, v, p, q, sd in ((-.45, .42, .16, .15, 5), (.36, .45, .20, .19, 6), (-.02, .62, .13, .12, 7)): kroon(s, x + u * a, voet + v * b - q * h * .7, p * a, q * h, gr, seed + sd, 5)
    else:
        for u, v, p, q, sd in ((-.42, .1, .40, .34, 1), (.40, .1, .42, .36, 2), (0, .5, .36, .26, 3)): kroon(s, x + u * a, voet + v * b - q * h * .6, p * a, q * h, gr, seed + sd, 5)
    # spanten: meridianen die naar de top buigen en een ring op een derde
    for q in (-.62, .10, .70) if groot else (-.45, .45):
        lo = np.arcsin(q); X_ = a * np.sin(lo) * np.sqrt(np.clip(1 - ny ** 2, 0, 1)); onder = voet + b * np.cos(lo); hg = np.clip((onder - yy) / (onder - voet + h), 0, 1); X_ = a * np.sin(lo) * np.sqrt(np.clip(1 - hg ** 2, 0, 1)); m = bol & (yy <= onder); w = .9 if groot else .55
        s.img[m & (np.abs(X - X_) < w)] = gl[1]; s.img[m & (np.abs(X - X_ - 1.4 * (w > .6)) < .5) & groot] = gl[4]
    if groot:
        k = .52; ra = np.sqrt(1 - k * k); e = np.hypot(X / (a * ra), (yy - (voet - h * k)) / (b * ra)); m = bol & (np.abs(e - 1) < .5 / (b * ra) + .03) & (yy >= voet - h * k); s.img[m] = gl[1]; s.img[np.roll(m, 1, 0) & bol & ~m] = gl[4]
    rand_ = bol & ~(np.roll(bol, 1, 0) & np.roll(bol, 1, 1) & np.roll(bol, -1, 1) & np.roll(bol, -1, 0)); s.img[rand_] = tint(gl, (li > .45, 0), (li > -.05, 1), 3)[rand_]
    ho = np.arctan2(ny, -nx); r_ = np.sqrt(d2)                                # glans: een gebogen baan langs de lichte rand, met een los stukje erachteraan
    if groot: m = bol & (r_ > .74) & (r_ < .86 ) & (ho > .55) & (ho < 1.12); s.img[m] = gl[0]; m = bol & (r_ > .74) & (r_ < .84) & (ho > 1.22) & (ho < 1.36); s.img[m] = gl[0]; m = bol & (r_ > .62) & (r_ < .665) & (ho > .62) & (ho < 1.0); s.img[m] = gl[0]
    else: s.img[bol & (r_ > .62) & (r_ < .84) & (ho > .6) & (ho < 1.1)] = gl[0]
    # sluis: een half ronde uitbouw met een deur, en de mast van de kaart
    w = a * .17; hs = h * .30; y1 = voet + b + rg * .8; m = (np.abs(X - a * .10) <= w) & (yy <= y1) & (yy > y1 - hs - w * .7 * np.sqrt(np.clip(1 - ((X - a * .1) / w) ** 2, 0, 1))); f = (X - a * .1) / w
    s.img[m] = tint(me, (f < -.7, 1), (f < -.35, 0), (f < .45, 1), (f < .8, 2), 3)[m]; q = m & (np.abs(f) < .62) & (yy > y1 - hs - w * .2); s.img[q] = tint(gl, (f < -.2, 3), (f < .15, 2), 4)[q]; s.img[m & ~np.roll(m, 1, 0)] = me[0]
    t = int(voet - h); X0 = int(x); hm = int(8 * schaal) + 2; s.img[max(0, t - hm):t, X0] = me[2]; s.img[t - 1:t + 1, X0 - 1:X0 + 2] = me[1]; s.img[t - hm - 1:t - hm + 1, X0] = rood


def maanlandschap(naam, drie=False):
    s = Scene(naam); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(104, 92, 154)] * 3; r = np.random.default_rng(21); A = np.array
    s.helling = [(y, a, a, a) for y, a in ((0, (14, 10, 36)), (24, (28, 18, 62)), (47, (62, 38, 110)), (48, (176, 164, 218)), (60, (160, 146, 206)), (111, (122, 108, 172)))]
    s.img[:] = L; D = lambda *q: A([K(s, c) + 0 for c in q])
    ne = D((36, 20, 72), (62, 28, 98), (106, 40, 124), (168, 66, 148), (232, 136, 184))
    gasnevel(s, [([(150, 22), (170, 12), (190, 15), (210, 9), (232, 14), (256, 8)], 7.5, 1.0), ([(176, 27), (196, 22), (214, 25), (240, 20)], 5.5, .62), ([(188, 4), (204, 2), (226, 4)], 4, .5), ([(-20, 8), (2, 11), (22, 6), (44, 10), (66, 4)], 6.5, .95), ([(6, 20), (24, 17), (46, 20)], 4, .5)], ne, 5)
    st = K(s, (255, 255, 255), (206, 208, 255), (128, 122, 204), (206, 208, 255)); s.kring(st, 4, 34); vol = []
    for k in range(400):
        x, y = int(r.integers(2, 254)), int(r.integers(2, 40))
        if len(vol) > 40 or (y > 27 and (x > 160 or x < 70)) or np.hypot((x - 112) / 62, (y - 24) / 34) < 1 or (np.isin(s.img[y, x], ne[3:]) | False) or any(abs(x - a) + abs(y - b) < 9 for a, b in vol): continue
        s.img[y, x] = st + len(vol) % 4
        if len(vol) % 9 == 0 and s.img[y, x - 1] == L and s.img[y - 1, x] == L: s.img[[y, y, y - 1, y + 1], [x - 1, x + 1, x, x]] = st + 2
        vol.append((x, y))
    # de geringde planeet
    pl = D((255, 238, 170), (250, 206, 114), (226, 150, 76), (172, 92, 66), (124, 58, 66), (92, 40, 70), (238, 178, 92), (208, 128, 68), (152, 76, 64), (124, 58, 66), (92, 40, 70)); PX, PY, R = 112, 24, 28; lucht = s.img.copy()
    def hemellichaam(vlek, stroom=None):
        z = lucht.copy(); hk = .27; bol = planeet(s, PX, PY, R, pl, hk, .30, vlek, z, stroom); dx, dy = xx - PX + .5, yy - PY + .5; u, v = dx * np.cos(hk) + dy * np.sin(hk), -dx * np.sin(hk) + dy * np.cos(hk); e = np.hypot(u / 56., v / 10.6)
        sr = np.hypot(u / 56., (v - 4.6) / 10.6); q = bol & (sr < 1) & (e >= 1) & (v > 0); z[q] = pl[np.array([3, 3, 4, 5, 5, 10, 8, 9, 10, 10, 10])[np.clip(np.searchsorted(pl, z), 0, 10)]][q]                                     # schaduw van de ring op de bol
        ring = (e < 1) & (e > .58) & ~((v < 0) & bol); dof = (v < 0) & (u > 16) & (u < 44)                                                                                   # achter de bol valt de ring in de schaduw
        t = np.select([e > .88, e > .70], [0, 2], 3) + (e < .80) * (e > .70) * -1 + dof * 2; z[ring] = pl[np.array([0, 1, 7, 8, 9, 5])[np.clip(t, 0, 5)]][ring]; spleet = ring & (e > .84) & (e < .90) & (np.abs(u) > 34); z[spleet] = lucht[spleet]; return z
    s.img[:] = hemellichaam(None, 0. if drie else None); s.img[HOR:] = L
    ro = D((214, 204, 242), (180, 168, 222), (146, 132, 196), (110, 98, 164), (78, 66, 130), (50, 40, 92))
    # maanbergen in de verte: grote massa's met een lichte en een donkere kant
    for pts, sd, e_ in (([(60, 49), (68, 45), (78, 43), (86, 40), (94, 43), (104, 45), (118, 44), (130, 41), (140, 44), (152, 47), (160, 49)], 3, 1), ([(148, 49), (156, 45), (166, 42), (176, 36), (184, 33), (192, 37), (202, 36), (212, 31), (222, 34), (238, 33), (250, 38), (262, 40), (262, 49)], 5, 1), ([(-6, 49), (-6, 40), (6, 37), (16, 39), (30, 36), (44, 41), (56, 45), (66, 49)], 7, 1)):
        m = omtrek(pts, sd, .7) & (yy < HOR); steen(s, m, ro, e_, 4, sd, .56, yy + 2.5 * np.sin(xx / 9.), 6, 13, 2.2, zakt=False)
    gl = D((236, 252, 255), (150, 224, 248), (84, 178, 232), (52, 124, 200), (40, 78, 154)); gr = D((168, 224, 104), (90, 176, 88), (42, 120, 88), (30, 78, 86)); me = A([K(s, (232, 236, 248)), ro[1], ro[3], ro[4]]); rood = K(s, (238, 84, 104))
    koepel_2(s, 229, 49, 11, 12, gl, gr, ro, me, rood, 4, False)
    # vloer: lage golvingen in de grond, dan kraters met een wal, groot vooraan en klein achteraan
    for x, y, a, b in ((150, 100, 70, 7), (60, 70, 40, 3.4), (230, 88, 40, 4.5), (100, 56, 34, 1.8)): f = np.hypot(dx_(x) / a, (yy - y) / b) * (1 + .08 * np.sin(np.arctan2((yy - y) / b, dx_(x) / a) * 6 + x)); m = (f < 1) & (s.img == L); s.img[m] = ro[2]; s.img[m & ~np.roll(f < 1, 1, 0)] = ro[1]
    for x, y, a, b in ((86, 57, 6, 1.7), (76, 71, 10, 3.2), (190, 99, 17, 5), (222, 105, 9, 2.8), (158, 106, 7, 2.2), (247, 78, 7, 2)): krater_2(s, x, y, a, b, ro[[0, 1, 2, 3, 4]])
    m = (ov(182, 84, 56, 8) < 1) & (s.img == L); s.img[m] = ro[3]; f1 = blad(s, FOE, 9, *ro[:3]); zij_brokken(s, f1, ro, 5); f2 = blad(s, ME, 12, *ro[:3])
    for m_, p in ((f1, (214, 66, 7, 2)), (f1, (142, 60, 5, 1.4)), (f2, (88, 109, 7, 2))): V = VOET.copy(); VOET[:] = False; krater_2(s, *p, ro[[0, 1, 2, 3, 4]]); VOET[:] = V
    koepel_2(s, 27, 78, 32, 36, gl, gr, ro, me, rood)
    cy = gl; rd = D((255, 232, 228), (255, 166, 168), (238, 104, 128), (178, 60, 108), (110, 40, 92))
    kristal_2(s, 98, 87, [(-1, 28, 4.6, 1.2), (-8, 15, 3.4, -2.4), (7, 17, 3.6, 2.6), (-3, 9, 2.6, -1)], cy, ro[4], ro[1]); kristal_2(s, 70, 57, [(3, 7, 2, 1.2), (0, 12, 2.4, -.4)], cy, ro[4], ro[1]); kristal_2(s, 121, 103, [(-4, 10, 2.8, -1.8), (2, 17, 3.6, .8), (6, 8, 2.4, 1.6)], rd, ro[4], ro[1])
    keien(s, [(74, 96, 6, 7), (82, 98, 4, 4.5), (244, 100, 6, 7), (236, 102, 3.6, 4)], ro[[0, 2, 3, 5]], -int(ro[4]), 5)
    # een ovale storm trekt over de planeet
    if drie: leven(s, hemellichaam, pl, cy, rd, st, ne); s.banden = [(0, 0, 0)]; paletten(s); return s
    B = [s.img.copy() for _ in range(8)]
    for k in range(1, 8): z = hemellichaam(-.74 + 1.44 * (k - 1) / 6); q = lucht_ = (yy < HOR) & np.isin(s.img, pl) & np.isin(z, pl); B[k][q] = z[q]
    s.film((80, 0, 64, 32), B, 40, wacht=200)
    s.banden = [(0, 0, 0)]; paletten(s); return s


def ruimte_2(): return maanlandschap('ruimte_2')


def glinster(s, pad, c, punt=True):
    """een glinstering die langs een kristalrand omhoog loopt en op de punt even opvlamt: 4 beelden (3 zonder grote punt). pad = (x, y) van onder naar boven"""
    p = np.array(boog(pad, 40), float); uit = []
    for u in (.22, .66):
        b = s.img.copy()
        for d in sorted(np.linspace(-.17, .17, 15), key=lambda d: -abs(d)):
            X, Y = p[int(np.clip(u + d, 0, 1) * (len(p) - 1))]; b[int(round(Y)), int(round(X))] = c[0 if abs(d) < .08 else 1]
        uit.append(b)
    X, Y = (int(round(v)) for v in p[-1])
    for a in ((1, 2) if punt else (1,)):
        b = s.img.copy(); b[max(0, Y - a):Y + a + 1, X] = c[1]; b[Y, X - a:X + a + 1] = c[1]; b[Y - a + 1:Y + a, X] = c[0]; b[Y, X - a + 1:X + a] = c[0]; uit.append(b)
    return uit


def leven(s, hemel, pl, cy, rd, st, ne):
    """de beweging van ruimte_3: stromende wolkenbanden met de storm eroverheen, kristallen die om de beurt glinsteren en af en toe een vallende ster"""
    B = [s.img.copy()]
    for k in range(1, 12):
        z = hemel(-.74 + 1.44 * (k - 1) / 6 if k < 8 else None, k % 6 / 6); b = s.img.copy(); q = (yy < HOR) & np.isin(s.img, pl) & np.isin(z, pl); b[q] = z[q]; B.append(b)
    s.film((80, 0, 64, 48), B, 40)
    # kristallen: elke groep zijn eigen tempo en rust, zodat ze nooit tegelijk opvlammen
    O = s.img.copy()
    a = glinster(s, [(100.4, 79), (101, 68), (98.4, 59)], cy); b = glinster(s, [(107.6, 84), (110, 77), (107.8, 70)], cy)
    s.film((80, 56, 32, 32), [O] + a + b, 18, [1, 2, 3, 4, 3, 0, 0, 0, 5, 6, 7, 8, 7], 330)
    s.film((112, 80, 24, 24), [O] + glinster(s, [(126, 99), (126.4, 93), (124, 86)], rd) + glinster(s, [(119, 100), (117.6, 97), (115.4, 93)], rd, False), 18, [1, 2, 3, 4, 3, 0, 0, 5, 6, 7], 390, 260)
    s.film((64, 40, 16, 24), [O] + glinster(s, [(71.4, 55), (71.4, 50), (69.8, 45)], cy, False), 18, [1, 2, 3], 470, 470)
    # vallende ster: rechtsboven, vrij van de tekstvakken en de Pokemon
    B = [O]; x0, y0, x1, y1 = 243, 0, 211, 25; l = np.hypot(x1 - x0, y1 - y0)
    for kop, lengte, zwak in ((.16, 9, 0), (.40, 14, 0), (.64, 17, 0), (.86, 16, 0), (1., 12, 1), (1., 6, 2)):
        b = O.copy()
        for d in np.arange(0, lengte, .5):
            u = kop - d / l; X, Y = int(round(x0 + (x1 - x0) * u)), int(round(y0 + (y1 - y0) * u))
            if u < 0 or X > 247: continue
            f = d / lengte; b[Y, X] = [st, st + 1, ne[4], ne[3]][min(3, int(f * 4) + zwak)]
        if not zwak: X, Y = int(round(x0 + (x1 - x0) * kop)), int(round(y0 + (y1 - y0) * kop)); b[Y, X:X + 2] = st; b[max(Y - 1, 0), X:X + 2] = st
        B.append(b)
    s.film((208, 0, 40, 32), B, 6, [1, 2, 3, 4, 5, 6], 1100, 500)


def ruimte_3():
    """Outer Sielo, derde versie: gelijk aan ruimte_2, met meer leven in de planeet, de kristallen en de lucht"""
    return maanlandschap('ruimte_3', True)


def rond(d, n=5):
    """tint op een cilinder; d = -1 (lichtkant) .. 1: licht, glans op een derde, basis, schaduw, kern, en een randje teruggekaatst licht"""
    return np.select([d < -.72, d < -.34, d < .14, d < .56, d < .88], [1, 0, 1, 2, 3], 2 if n == 4 else 3)


def ov(x, y, a, b): return np.hypot(dx_(x) / a, (yy - y) / b)


_vlak = vlak
def stoomloc_2(s, X, V, ro, zw):
    """de roestige locomotief van de kaart, schuin van voren en van boven gezien, neus naar links. ro = vijf roesttinten; V = bovenkant van de voorste rail"""
    x, y = (xx - X + 60) % W - 60, yy - V; I = s.img; vlak = lambda p: _vlak(p) | _vlak([(a + W, b) for a, b in p])      # neus loopt over de naad door
    def zet(m, t): I[m] = ro[np.clip(t, 0, 4)][m] if isinstance(t, np.ndarray) else ro[t]
    vk = lambda a, b, c, d: (x >= a) & (x <= b) & (y >= c) & (y <= d); P = lambda *p: vlak([(X + a, V + b) for a, b in p]); cirk = lambda cx, cy, a, b: np.hypot((x - cx) / a, (y - cy) / b)
    # onderstel en verre wielen in de schaduw
    zet(P((8, -20), (108, -20), (106, -9), (16, -9)), 4)
    for cx, r_ in ((14, 6), (47, 9), (68, 9), (89, 9)): m = cirk(cx, -r_ - 3, r_ * .8, r_) < 1; zet(m, 4)
    # wielen: loopvlak met dikte, velg met licht linksboven, spaken en een bolle naaf
    for cx, r_, n in ((22, 6.6, 6), (37, 6.6, 6), (56, 9.4, 8), (77, 9.4, 8), (98, 9.4, 8)):
        cy = -r_; q = cirk(cx - 3.2, cy - .8, r_ * .94, r_); zet(q < 1, 4); zet((q < 1) & (q > .80) & (x < cx - r_ * .5) & (y < cy + r_ * .5), 3); d = cirk(cx, cy, r_ * .94, r_); a = np.arctan2(y - cy, x - cx); li = -(x - cx) * .6 - (y - cy) * .8
        zet(d < 1, 4); f = li / r_; groot = r_ > 8; dik = 2.5 if groot else 1.9; zet((d < 1) & (d > 1 - dik / r_), np.select([f > .50, f > -.05, f > -.60], [0, 1, 2], 3))
        for k in range(3):                                    # rechte spaken door de naaf, licht aan de bovenkant
            h = k * np.pi / 3 + (.52 if groot else 0); dw = np.abs((x - cx) * np.sin(h) - (y - cy) * np.cos(h)); q = (d < 1 - dik / r_) & (dw < .55); zet(q, np.where(f > 0, 1, 2))
        rn = 2.3 if groot else 1.5; h = cirk(cx, cy, rn, rn); zet(h < 1, np.where(li > -.5, 1, 2)); zet((h < .7) & (li > .4), 0)
    zet(vk(54, 100, -5, -2), 4); zet(vk(54, 100, -4, -3), 1); zet(vk(54, 100, -4, -4), 0)      # koppelstang, laag voor de wielen langs
    for cx in (56, 77, 98): h = cirk(cx, -3.5, 2.4, 2.4); zet(h < 1.35, 4); zet(h < 1, 1); zet((h < 1) & (x - cx + y + 3.5 < -.5), 0); zet((h < 1) & (x - cx + y + 3.5 > 1.6), 2)
    # baanschuiver: een wig van dikke latten onder een bufferbalk
    zet(P((-9, -1), (1, -14), (14, -14), (16, -1)), 4)
    for i in range(5):
        u = i / 4; a, b = -10 + 26 * u, 1.5 + 12 * u; m = P((b, -14), (b + 2., -14), (a + 3.4, 0), (a, 0)); zet(m, 2 if u > .65 else 1); zet(P((b - .3, -14), (b + .7, -14), (a + 1.2, 0), (a - .3, 0)), 1 if u > .65 else 0)
    zet(P((-11, -2), (16, -2), (17, 0), (-11, 0)), 2); zet(P((-11, -2), (16, -2), (16, -1.4), (-11, -1.4)), 1); zet(P((-4, -20), (15, -17), (15, -12), (-4, -15)), 1); zet(P((-4, -20), (15, -17), (15, -16), (-4, -19)), 0); zet(P((15, -17), (19, -18), (19, -13), (15, -12)), 3); zet(P((-4, -15.6), (15, -12.6), (15, -12), (-4, -15)), 3)
    # loopplank: bovenvlak en zijkant
    zet(P((14, -24), (108, -24), (110, -19), (18, -19)), 1); zet(vk(18, 110, -19, -16), 2); zet(vk(18, 110, -19, -19), 0); zet(vk(18, 110, -15, -15), 4)
    for bx in range(24, 108, 9): zet(vk(bx, bx, -17, -17), 3)
    # ketel: een liggende cilinder; banden en naden buigen om de ronding heen
    R, cy, rx = 14., -36., 7.; d = (y - cy) / R; bol = np.sqrt(np.clip(1 - d * d, 0, 1)); romp = (np.abs(d) <= 1) & (x >= 24 - rx * bol) & (x <= 82); zet(romp, rond(d + .03 * np.sin(x / 6.)))
    for bx in (40, 56, 72):
        q = romp & (np.abs(x - (bx - rx * bol)) < 1.1); zet(q, np.maximum(rond(d) - 1, 0)); zet(romp & (np.abs(x - (bx + 2 - rx * bol)) < .55), rond(d) + 1)
        for nd in (-.62, -.1, .42): zet(romp & (np.hypot(x - (bx + 6 - rx * np.sqrt(1 - nd * nd)), y - cy - nd * R) < .6), 3 if nd < 0 else 4)
    for bx, by, w_, h_ in ((48, -.18, 4.2, 4.6), (65, .30, 3.2, 3.2)):                 # doorgeroeste gaten met een omgekrulde rand
        k = cirk(bx, cy + by * R, w_, h_) * (1 + .14 * np.sin(np.arctan2(y - cy - by * R, x - bx) * 3 + bx)); zet((k < 1.28) & (y > cy + by * R), 0 if by < 0 else 1); zet((k < 1.28) & (y <= cy + by * R), 3); zet(k < 1, 4); zet((k < 1) & (x > bx + w_ * .25) & (y < cy + by * R + h_ * .3) & (k > .55), 3)
        for q, l_ in ((-2, 5), (1, 8)): m = vk(bx + q, bx + q, cy + by * R + h_ + 1, cy + by * R + h_ + l_) & romp; zet(m, np.minimum(rond(d) + 1, 4))
    R2 = 15.6; d2 = (y - cy) / R2; b2 = np.sqrt(np.clip(1 - d2 * d2, 0, 1)); rk = (np.abs(d2) <= 1) & (x >= 10 - 8 * b2) & (x <= 27 - 8 * b2 + 1); zet(rk, rond(d2)); q = (np.abs(d2) <= 1) & (np.abs(x - (28.4 - 8 * b2)) < .8); zet(q, np.minimum(rond(d2) + 2, 4))
    # voorkant van de rookkast: rand, bolle deur, scharnieren en een handwiel
    e = cirk(9, cy, 8.2, R2); li = -(x - 9) / 8.2 * .5 - d2 * .75; zet(e < 1, np.select([li > .45, li > -.2], [0, 1], 2)); zet((e < 1) & (e > .84) & (li < -.45), 3); e2 = cirk(8.4, cy, 6.2, R2 * .77); zet(e2 < 1.1, 3); li2 = 1 - np.hypot((x - 6.4) / 7., (y - cy + 4.6) / 12.5); zet(e2 < 1, np.select([li2 > .62, li2 > .22, li2 > -.18], [0, 1, 2], 3))
    for o in (-5, 5): zet((e2 < .97) & (np.abs(y - cy - o - (x - 8) * .06) < .9) & (x > 7), 3); zet((e2 < .97) & (np.abs(y - cy - o + 1.2 - (x - 8) * .06) < .5) & (x > 7), 0)
    h = np.hypot(x - 8, y - cy); zet(h < 3.3, 4); zet(h < 2.4, 1); zet((h < 2.4) & (x + y - cy < 7.6), 0); zet(h < .8, 4)
    # schoorsteen: taps, met een opening waar je in kijkt
    st = lambda c, w, y0, y1, w1: (np.abs(x - c) <= w + (w1 - w) * (y - y0) / (y1 - y0)) & (y >= y0) & (y <= y1)
    sh = lambda c, w: rond((x - c) / w)
    c = 19; z = cirk(c, -49.5, 7.6, 2.6) < 1; zet(z, sh(c, 7.6) + 1); w_ = 4.8 + (y + 66) / 17 * 1.2; m = (np.abs(x - c) <= w_) & (y >= -66) & (y <= -50 + 1.6 * np.sqrt(np.clip(1 - ((x - c) / 6.2) ** 2, 0, 1))); zet(m, sh(c, w_)); zet(m & (y > -52 + 1.6 * np.sqrt(np.clip(1 - ((x - c) / 6.2) ** 2, 0, 1))), np.minimum(sh(c, w_) + 1, 4))
    bo = lambda w, k: k * np.sqrt(np.clip(1 - ((x - c) / w) ** 2, 0, 1)); m = (np.abs(x - c) <= 8.4) & (y >= -71) & (y <= -66.5 + bo(8.4, 2.6)); zet(m, sh(c, 8.4)); zet(m & (y > -67.6 + bo(8.4, 2.6)), np.minimum(sh(c, 8.4) + 2, 4)); e = cirk(c, -71, 8.4, 2.9); zet(e < 1, np.where(x < c + 2, 0, 1)); e = cirk(c, -70.8, 6.4, 1.9); zet(e < 1, 4); zet((e < 1) & (y > -70.6), 3)
    # twee koepels: bol boven, cilinder onder
    for c, w, tp in ((45, 7, -61), (64, 5.6, -58)):
        z = (cirk(c, -49, w + 1.8, 2.6) < 1); zet(z, np.minimum(sh(c, w + 1.8) + 1, 4)); kap = tp + w; m = ((np.abs(x - c) <= w) & (y >= kap) & (y <= -50 + 1.8 * np.sqrt(np.clip(1 - ((x - c) / w) ** 2, 0, 1)))) | (cirk(c, kap, w, w) < 1) & (y < kap)
        g = np.hypot((x - c + w * .38) / w, np.minimum(y - kap + w * .42, 0 * y + w * .42) / w); t = np.select([g < .30, g < .72, g < 1.10, g < 1.36], [0, 1, 2, 3], 3); zet(m, t); q = m & (np.abs(y - kap - 1.5 * np.sqrt(np.clip(1 - ((x - c) / w) ** 2, 0, 1))) < .6); zet(q, np.minimum(t + 1, 4)); zet(np.roll(q, -1, 0) & m, np.maximum(t - 1, 0))
    # cabine: voorwand, zijwand en een gebogen dak
    zet(P((74, -62), (83, -57), (83, -18), (74, -24)) & ~romp, 1); zet(P((74, -62), (83, -57), (83, -55), (74, -60)), 3); zet(P((75.5, -57), (80.5, -54.4), (80.5, -48.5), (75.5, -50.5)), 4); zet(P((75.5, -50.5), (80.5, -48.5), (80.5, -47.6), (75.5, -49.6)), 0)
    m = vk(83, 108, -57, -15); zet(m, 2); zet(m & (x <= 84), 0); zet(m & (x >= 107), 3); zet(m & (y < -53.5), 3); zet(m & (y > -18), 3)
    for a, b in ((87, 94), (97, 104)):
        zet(vk(a - 1, b + 1, -51, -34), 1); zet(vk(a, b, -50, -35), 4); zet(vk(a, b, -50, -49), 3); zet(vk(a, a, -50, -35), 3)
    zet(vk(85, 107, -34, -33), 0); zet(vk(85, 107, -32, -32), 2); zet(vk(85, 107, -31, -31), 4)                       # een vensterbank over de hele breedte
    zet(P((88, -35), (91, -42), (94, -35)), 2); zet(P((88, -35), (91, -42), (91.6, -42), (89.4, -35)), 1)
    zet(vk(87, 104, -29, -18), 3); zet(vk(88, 103, -28, -18), 2); zet(vk(88, 103, -28, -28), 1); zet(vk(88, 88, -28, -18), 1); zet(vk(103, 103, -27, -18), 3)      # deur: een verdiept paneel met een kruk
    zet(vk(90, 98, -26, -20), 3); zet(vk(91, 98, -25, -20), 2); zet(vk(91, 98, -20, -20), 1); zet(vk(98, 98, -25, -20), 1); zet(vk(100, 101, -24, -23), 0); zet(vk(100, 101, -22, -22), 4)
    dl, dr = 70, 113; k = np.clip((y + 56 + 0.) / -12., 0, 1); sch = -9 * k ** 1.1; m = (y <= -56) & (y >= -68) & (x >= dl + 7 + sch) & (x <= dr + sch + 1.2 * np.sqrt(k)); f = -(y + 56) / 12.; zet(m, np.select([f < .10, f < .30, f < .55, f < .82], [3, 2, 1, 0], 1)); zet(m & (y == -56), 4)
    for bx in (88, 101): zet(m & (np.abs(x - bx - sch) < .6), np.select([f < .3, f < .55], [3, 2], 1))
    zet(P((68, -68), (77, -56), (77, -54), (74, -58), (66.5, -66)), 1); zet(P((92, -63), (100, -63.4), (98, -59), (91, -59.6)), 4); zet(P((91, -59.6), (98, -59), (98, -58.2), (91, -58.8)), 0)


def losse_wielen(s, x, y, r_, c, spaak=6):
    """los wiel dat schuin tegen de hoop leunt: velg met dikte, spaken en naaf. c = licht .. donker (4)"""
    e = ov(x + 1.8, y + .4, r_ * .82, r_); s.img[e < 1] = c[3]; e = ov(x, y, r_ * .82, r_); a = np.arctan2(yy - y, dx_(x)); li = -dx_(x) * .6 - (yy - y) * .8; s.img[e < 1] = c[3]; v = (e < 1) & (e > 1 - 1.9 / r_); s.img[v] = np.where(li > r_ * .1, c[0], np.where(li > -r_ * .5, c[1], c[2]))[v]
    sp = np.abs(((a / np.pi * spaak / 2 + .2) % 1) - .5) * 2 * np.pi / spaak * e * r_; s.img[(e < 1 - 1.9 / r_) & (sp < .5)] = c[1]; s.img[ov(x, y, 1.3, 1.4) < 1] = c[0]


def pijp(s, x0, y0, x1, y1, r_, c):
    """buis: glans in de lengte en een open uiteinde waar je in kijkt (bij x0, y0)"""
    n = np.hypot(x1 - x0, y1 - y0); vx, vy = (x1 - x0) / n, (y1 - y0) / n; px, py = xx - x0, yy - y0; la = px * vx + py * vy; dw = (-px * vy + py * vx) * (1 if vx >= 0 else -1) / r_; m = (la >= 0) & (la <= n) & (np.abs(dw) <= 1); s.img[m] = tint(c, (dw < -.5, 1), (dw < -.05, 0), (dw < .45, 1), (dw < .8, 2), 3)[m]
    e = np.hypot(la / (r_ * .55), dw); s.img[e < 1] = c[0]; s.img[e < .72] = c[3]


def blikplaat(s, p, d, c, golf=0):
    """plaat met dikte: p = vier hoeken (linksboven, rechtsboven, rechtsonder, linksonder), d = verschuiving van de zijkant naar onder; golf = ribbels"""
    a = np.array(p, float); s.img[vlak([tuple(a[3]), tuple(a[2]), (a[2][0], a[2][1] + d), (a[3][0], a[3][1] + d)])] = c[3]; s.img[vlak([tuple(a[1]), tuple(a[2]), (a[2][0], a[2][1] + d), (a[1][0], a[1][1] + d)])] = c[3]; m = vlak([tuple(q) for q in a]); s.img[m] = c[1]
    if golf:
        for u in np.linspace(0, 1, golf + 1)[:-1]:
            q = lambda t, v: tuple((a[0] * (1 - t) + a[1] * t) * (1 - v) + (a[3] * (1 - t) + a[2] * t) * v); w = 1 / golf; s.img[vlak([q(u, 0), q(u + w * .34, 0), q(u + w * .34, 1), q(u, 1)]) & m] = c[0]; s.img[vlak([q(u + w * .68, 0), q(u + w, 0), q(u + w, 1), q(u + w * .68, 1)]) & m] = c[2]
    b = m & ~np.roll(m, 1, 0); s.img[b] = c[0]


def kist(s, x, y, w, h, dx, dy, c):
    """blok met drie vlakken: voorkant, bovenkant en rechterzijkant; x, y = linksonder"""
    s.img[vlak([(x + w, y), (x + w + dx, y - dy), (x + w + dx, y - dy - h), (x + w, y - h)])] = c[3]; s.img[vlak([(x, y - h), (x + w, y - h), (x + w + dx, y - h - dy), (x + dx, y - h - dy)])] = c[0]; m = (xx >= x) & (xx <= x + w) & (yy > y - h) & (yy <= y); s.img[m] = c[1]; s.img[m & (yy > y - h * .3)] = c[2]


def autoband(s, x, y, a, h, c):
    """liggende autoband: loopvlak met noppen, bolle bovenkant met glans linksboven, en een gat met diepte. c = licht .. donker (4)"""
    b = a * .42
    for k in range(int(h), -1, -1): m = ov(x, y - k, a, b) < 1; s.img[m] = c[3] if k else c[4]; q = m & (((np.arctan2((yy - y + k) / b, dx_(x) / a) * a / 1.9).astype(int) % 2) == 0) & (yy > y - k) & (k > 0) & (k < h - 1); s.img[q] = np.where(dx_(x) < 0, c[1], c[2])[q]
    t = y - h; m = ov(x, t, a, b) < 1; ho = np.arctan2((yy - t) / b, dx_(x) / a); r_ = ov(x, t, a, b); li = -np.cos(ho) * .7 - np.sin(ho) * .7; s.img[m] = np.where(li > .25, c[1], c[2])[m]; s.img[m & (r_ > .62) & (r_ < .84) & (li > .45)] = c[0]; s.img[m & (r_ > .9)] = np.where(li > .2, c[2], c[3])[m & (r_ > .9)]; s.img[ov(x, t + .3, a * .52, b * .55) < 1] = c[4]; s.img[(ov(x, t + .3, a * .52, b * .55) < 1) & (yy > t + b * .25)] = c[3]


def wagon_2(s, x, voet, l, h, dak, wand, raam, streep, don, wiel, dx=6, dy=2.5):
    """afgedankte wagon, schuin van voren: kopse kant links in het licht, lange wand met ramen, en een bol dak met een glansbaan in de lengte"""
    x1 = x + l; d0 = voet - 4; d1 = voet - h * .66; I = s.img; V = lambda a, b, c, d: (xx >= a) & (xx <= b) & (yy >= c) & (yy <= d)
    I[V(x - dx * .5, x1 - 1, d0, d0 + 1.5)] = don
    for i in (3, 9, l - 10, l - 4): I[ov(x + i - 1.2, voet - 2.3, 2.7, 2.9) < 1] = don; e = ov(x + i, voet - 2.2, 2.4, 2.7); I[e < 1] = don; I[(e < .82) & (e > .4)] = wiel[1]; I[(e < .82) & (e > .4) & (xx - x - i + yy - voet + 2 < 0)] = wiel[0]
    I[vlak([(x - dx, d0 - dy), (x, d0), (x, d1), (x - dx, d1 - dy)])] = wand[0]; I[vlak([(x - dx + 1.4, d0 - dy + .4), (x - 1.6, d0 - .6), (x - 1.6, d1 + 2.4), (x - dx + 1.4, d1 - dy + 2.8)])] = don
    m = V(x, x1, d1, d0); I[m] = wand[1]; I[V(x, x1, d0 - 2, d0)] = wand[2]; I[V(x1 - 1, x1, d1, d0)] = wand[2]; I[V(x, x1, d1, d1)] = wand[2]; I[V(x, x1, d0 - 3, d0 - 3)] = streep; n = int((l - 3) // 7)
    for i in range(n):
        X = x + 3 + i * 7
        if i == n // 2: I[V(X, X + 4, d1 + 1, d0)] = wand[2]; I[V(X + 1, X + 3, d1 + 2, d1 + 4)] = raam; I[V(X, X, d1 + 1, d0)] = wand[0]; continue
        I[V(X, X + 4, d1 + 1.6, d0 - 5)] = don; I[V(X + 1, X + 4, d1 + 2.6, d0 - 5)] = raam; I[V(X, X + 4, d0 - 4, d0 - 4)] = wand[0]
    hd = h * .34; f = (d1 - yy) / hd; sch = -(dx - .5) * np.clip(f, 0, 1) ** 1.6; m = (f >= -.12) & (f <= 1) & (xx >= x - 1 + sch) & (xx <= x1 + 1.5 + sch * .55); I[m] = tint(dak, (f < .08, 3), (f < .30, 2), (f < .52, 1), (f < .80, 0), 1)[m]
    for i in range(8, int(l) - 2, 9): q = m & (np.abs(xx - x - i - sch * .8) < .55) & (f > .1); I[q] = np.where(f > .5, dak[1], dak[2])[q]
    I[vlak([(x - dx - 1.5, d1 - dy + .4), (x - 1, d1 + .6), (x - 1 - dx * .25, d1 - hd * .45), (x - dx * .8, d1 - hd * .9 + .4)])] = dak[1]; I[lijn([(x - dx - 1, d1 - dy + .6), (x - 1, d1 + .8)])] = don


def droog_gras(img, x, y, h, c, seed, wind=0., n=7):
    """pol droog gras die in de wind buigt"""
    r = np.random.default_rng(seed)
    for k in sorted(range(n), key=lambda k: -abs(k - n // 2)):
        q = (k - n // 2) / (n // 2); l = h * (1 - .45 * abs(q)) * r.uniform(.82, 1.08)
        for j in range(int(l) + 1):
            u = j / l; X = int(round(x + q * h * .46 + (q * h * .26 + wind) * u ** 1.7)); Y = int(y - j)
            if 0 <= Y < H: img[Y, X % W] = c[0 if u > .4 and q < .4 else 1 if u > .2 else 2]
            if u < .7 and 0 <= Y < H: img[Y, (X + 1) % W] = c[1 if u > .3 else 2]


def kerkhof_2(licht_):
    s = Scene('schroothoop_2'); s.zacht = True; s.deeltjes = WEG; s.schaduw = [(168, 130, 102), (140, 84, 82), (56, 54, 84)]; A = np.array
    s.helling = [(0, (92, 156, 204), (74, 46, 104), (8, 10, 36)), (18, (150, 196, 214), (178, 78, 104), (22, 28, 70)), (36, (214, 222, 204), (248, 146, 96), (50, 62, 108)), (47, (246, 232, 192), (255, 214, 134), (92, 98, 138)),
                 (48, (222, 190, 150), (232, 146, 98), (78, 80, 116)), (70, (208, 174, 136), (206, 120, 88), (66, 68, 104)), (111, (184, 148, 116), (156, 86, 80), (48, 50, 86))]
    s.img[:] = L; r = np.random.default_rng(31); bij = lambda y, t: tuple(s.verloop(t)[y])
    stl = s.k([bij(y, 0) for y in (20, 28)], [bij(y, 1) for y in (20, 28)], [(236, 240, 255), (168, 180, 226)])
    for _ in range(30 if licht_ and licht_[3] == 2 else 0): x, y = int(r.integers(1, 255)), int(r.integers(17, 31)); s.img[y, x] = stl + (y > 24)
    zo = s.k([(255, 255, 240), (255, 244, 200)], [(255, 248, 200), (255, 206, 118)], [(246, 244, 228), (188, 190, 214)])
    if licht_:
        x, y, a, t = licht_; d = np.hypot(dx_(x), yy - y) + 99 * (yy >= HOR)
        if t == 1: s.img[d < a + 2.5] = zo + 1; s.img[d < a] = zo
        else:
            s.img[d < a] = zo
            for p, q, e in ((-.3, -.2, .28), (.35, .3, .24), (.1, -.6, .16)): s.img[(d < a) & (np.hypot(dx_(x + p * a), yy - y - q * a) < e * a)] = zo + 1
    w = s.k([(255, 255, 250), (236, 240, 240), (200, 214, 226)], [(255, 206, 160), (238, 140, 128), (176, 84, 118)], [(92, 104, 156), (62, 74, 126), (40, 50, 98)])
    for x, y, v_ in ((28, 8, _S), (84, 6, _K), (128, 8, _P), (196, 7, _S), (240, 8, _K)): wolk_vrij(s, w, x, y, v_)
    ro = dagkleur(s, (248, 192, 144), (212, 130, 80), (164, 90, 64), (112, 56, 62), (54, 32, 52)); ro = A([ro + i for i in range(5)]); don = int(ro[4]); sl = dagkleur(s, (212, 220, 234), (154, 162, 186), (104, 112, 144), (72, 74, 106)); sl = A([sl + i for i in range(4)]); st = A([*sl[:3], don])
    ge = dagkleur(s, (250, 208, 116), (222, 158, 74)); ge = A([ge, ge + 1, ro[2], ro[3]]); bl = dagkleur(s, (92, 184, 236), (58, 130, 208), (48, 88, 158)); bl = A([bl, bl + 1, bl + 2, sl[3]]); rd = dagkleur(s, (240, 98, 82)); rm = s.k([(168, 226, 246)], [(255, 226, 150)], [(255, 214, 124)])
    ma = dagkleur(s, (216, 150, 126), (178, 112, 104), (140, 82, 88)); ma = A([ma, ma + 1, ma + 2, ro[3], don]); za = dagkleur(s, (244, 216, 170), (222, 182, 136), (182, 140, 106), nacht=[(128, 124, 164), (92, 90, 134), (62, 60, 102)]); za = A([za, za + 1, za + 2]); rr = A([*ro[:4], don]); r4 = A([ro[0], ro[1], ro[2], ro[4]])
    # fabrieksschoorsteen: een tapse cilinder met gebogen rode banden en een opening
    f = np.clip((yy - 15) / 36., 0, 1); hw = 5.2 + 3.6 * f ** 1.5; u = (xx - 200) / hw; bo = 1.6 * np.sqrt(np.clip(1 - u * u, 0, 1)); m = (np.abs(u) < 1) & (yy >= 15) & (yy < 51); s.img[m] = tint(st, (u < -.70, 1), (u < -.30, 0), (u < .20, 1), (u < .62, 2), 2)[m]; s.img[m & (u > .62)] = sl[3]
    for a, b in ((19, 23), (27, 29)): q = m & (yy - bo >= a) & (yy - bo <= b); s.img[q] = np.where(u < .62, rd, np.where(u < .62, ro[2], ro[3]))[q]
    e = np.hypot((xx - 200) / 6.4, (yy - 15) / 2.2); s.img[e < 1] = sl[0]; s.img[(e < 1) & (xx > 202)] = sl[1]; e = np.hypot((xx - 200) / 4.6, (yy - 15) / 1.3); s.img[e < 1] = don
    # rotswand met de tunnel
    rw = [(206, 52), (210, 45), (216, 41), (222, 36), (232, 33), (242, 34), (249, 34), (256, 40), (264, 46), (270, 52)]; m = omtrek(rw, 4, .8); steen(s, m, ma, 1, 4, 14, .56, yy + 2 * np.sin(xx / 11.), 6, 13, 2., zakt=False); s.img[m & (yy > 50)] = ma[3]
    bg = lambda k, o=0.: (((np.abs(xx - 232 - o) <= k) & (yy >= 44)) | (np.hypot(xx - 232 - o, (yy - 44) * 1.05) <= k + .3)) & (yy <= 51); q = bg(9.4); s.img[q] = ma[1]; s.img[q & (xx + yy < 270)] = ma[0]; s.img[q & (xx > 236)] = ma[2]
    for a in np.linspace(.25, np.pi - .25, 6): s.img[lijn([(232 + np.cos(a) * 7, 44 - np.sin(a) * 7), (232 + np.cos(a) * 9.2, 44 - np.sin(a) * 9.2)])] = ma[3]
    s.img[bg(6.6)] = ma[3]; s.img[bg(6.6) & (xx > 235)] = ma[2]; s.img[bg(5.8, -.8) & bg(6.6)] = don
    # schroothopen: platen, buizen en wielen, op een donkere hoop gestapeld
    def hoop(x, voet, b, h, sd): m = omtrek([(x - b, voet), (x - b * .66, voet - h * .52), (x - b * .28, voet - h * .84), (x + b * .08, voet - h), (x + b * .42, voet - h * .70), (x + b * .74, voet - h * .40), (x + b, voet)], sd, .8) & (yy <= voet); s.img[m] = ro[3]; s.img[m & (xx > x + b * .15)] = don
    hoop(166, 51, 32, 25, 3); hoop(124, 51, 17, 11, 4)
    pijp(s, 149, 25, 172, 34, 2.8, st); blikplaat(s, [(161, 24), (177, 20), (181, 32), (164, 36)], 2, ge, 4); blikplaat(s, [(178, 36), (190, 31), (195, 41), (183, 46)], 2, bl, 3); losse_wielen(s, 184, 45, 6.4, r4); pijp(s, 197, 49, 176, 47, 2.4, st); losse_wielen(s, 143, 38, 6, r4)
    blikplaat(s, [(113, 43), (124, 39), (127, 47), (116, 51)], 2, r4, 3); losse_wielen(s, 130, 45, 6.2, st, 4)
    wagon_2(s, 147, 53, 30, 23, st, bl, rm, ge[0], don, sl); 
    def duin(pts):
        """ronde zandhoop: licht linksboven, de schaduw is een sikkel die de bolling volgt, met twee windribbels"""
        x0, x1 = pts[0][0], pts[-1][0]; v = max(pts[0][1], pts[-1][1]); h = v - min(p[1] for p in pts); cx, a = (x0 + x1) / 2, (x1 - x0) / 2; u = dx_(cx) / a; k = v - h * np.clip(np.cos(np.clip(u + .06 * np.sin(u * 5), -1, 1) * np.pi / 2), 0, 1) ** 1.15; m = (np.abs(u) < 1) & (yy >= k) & (yy <= v)
        s.img[m] = za[1]; w = np.hypot(u + .42, (yy - v + h * .95) / (h * 1.5)); s.img[m & (w > 1.02)] = za[2]; s.img[m & (yy < k + 1.3) & (u < .5)] = za[0]
    for q in ([(134, 54), (142, 52), (150, 52), (156, 54)], [(174, 54), (186, 51.5), (198, 50), (208, 51.5), (218, 54)], [(94, 53), (106, 49.5), (120, 50), (134, 53)]): duin(q)
    # grond: lage zandruggen met windribbels in groepjes, en een schaduw onder de locomotief
    for x, y, a, b in ((222, 105, 28, 4.5), (240, 72, 18, 3)):
        e = ov(x, y, a, b) * (1 + .06 * np.sin(np.arctan2((yy - y) / b, dx_(x) / a) * 5 + x)); m = (e < 1) & (s.img == L) & ~VOET; s.img[m] = za[1]; s.img[m & ~np.roll(e < 1, 1, 0)] = za[0]
        for k in range(3): q = m & (np.abs(yy - y - (k - 1) * b * .45 - 1.1 * np.sin(xx / 6. + k)) < .5) & (np.abs(dx_(x) + k * 4) < a * (.5 - .1 * k)); s.img[q] = za[2]; s.img[np.roll(q, 1, 0) & m & ~q] = za[0]
    s.img[(ov(64, 95, 62, 5) < 1) & (yy > 88) & ~VOET] = za[2]
    # het oude spoor: bielzen met een bovenkant en een kopse kant, twee rails met een glimmende kop
    for x in range(0, 256, 16):
        if x in (128, 208): continue
        w1 = x % 3 - 1; m = vlak([(x, 98 + w1 * .3), (x + 8, 98 + w1 * .3), (x + 2, 88), (x - 6, 88)]); s.img[m & ~VOET] = ro[2]; s.img[m & ~np.roll(m, 1, 1) & ~VOET] = ro[1]; q = (xx >= x) & (xx <= x + 8) & (yy > 98) & (yy <= 100) & ~VOET; s.img[q] = ro[3]
    for y in (90, 95):
        for Y, c in ((y - 1, sl[1]), (y, sl[0] if y > 92 else sl[1]), (y + 1, ro[3])): q = (yy == Y + (0 if y > 92 else 0)) & ~VOET; s.img[q] = c
        if y > 92: s.img[(yy == 94) & ~VOET] = sl[0]; s.img[(yy == 95) & ~VOET] = sl[1]; s.img[(yy == 96) & ~VOET] = ro[3]
    stoomloc_2(s, 2, 94, rr, za[2])
    for q in ([(10, 101), (34, 94), (56, 101)], [(50, 101), (76, 95), (98, 101)], [(210, 100), (216, 96), (224, 93), (232, 95.5), (244, 100)]): duin(q)
    # los schroot vooraan, zoals op de kaart: autobanden, een stapel platen en een paar keien
    s.img[ov(150, 107, 15, 3) < 1] = za[2]; autoband(s, 143, 107, 7.5, 3, [*sl, don]); autoband(s, 144, 103, 7.5, 3, [*sl, don]); autoband(s, 158, 108, 6.8, 3, [*sl, don])
    s.img[vlak([(180, 109), (200, 109), (210, 105), (206, 103), (184, 106)])] = za[2]; kist(s, 178, 108, 18, 4, 5, 3, ro[:4]); kist(s, 179, 104, 17, 4, 5, 3, sl); kist(s, 178, 100, 16, 4, 5, 3, ro[:4])
    keien(s, [(222, 107, 7, 8), (232, 109, 4, 4.5)], ro[:4], -int(za[2]), 4)
    f1 = blad(s, FOE, 9, *za); zij_zand(s, f1, za, ma, ro, 5); f2 = blad(s, ME, 12, *za)
    for p, x, y, l_ in ((f1, 140, 60, 16), (f1, 205, 67, 20), (f2, 86, 108, 16)):      # windribbels in twee groepjes
        for k in range(3): q = p & (np.abs(yy - y - k * 2.6 - .9 * np.sin(xx / 5. + k)) < .5) & (np.abs(xx - x - k * 3) < l_ * (.5 - .09 * k)); s.img[q] = za[2]; s.img[np.roll(q, 1, 0) & p & ~q] = za[0]
    gr = A([s.k([c], [d], [e]) for c, d, e in (((206, 198, 104), (246, 166, 92), (118, 134, 140)), ((160, 154, 74), (190, 110, 70), (80, 96, 116)), ((112, 108, 62), (126, 68, 64), (50, 62, 92)))])
    s.img[(ov(116, 99.5, 14, 2) < 1) & ~VOET] = za[2]; basis = s.img.copy(); s.kader = []
    for wi in (0, 1.2, 2.4, -1.):
        b = basis.copy(); droog_gras(b, 247, 98, 11, gr, 2, wi); droog_gras(b, 240, 99, 7, gr, 3, wi * .7, 5); droog_gras(b, 117, 99, 13, gr, 5, wi, 7); droog_gras(b, 108, 100, 8, gr, 6, wi * .7, 5); s.kader.append(b)
    s.img[:] = s.kader[0]; s.banden = [(0, 4, 0), (15, 0, 0)]; sterren_vrij(s, (stl, stl + 1), 4); s.kader[0] = s.img
    return s


def schroothoop_2():
    s = kerkhof_2(None); s.anders = {1: kerkhof_2((130, 43, 9, 1)).img, 2: kerkhof_2((131, 24, 6, 2)).img}
    s.film((232, 80, 24, 24), s.kader, 11, [0, 1, 2, 1, 0, 3], 40); s.film((96, 80, 32, 24), s.kader, 11, [0, 1, 2, 1, 0, 3], 40, 20)
    za = [next(k for k, c in enumerate(s.kleur) if k and tuple(c[0]) == w) for w in ((244, 216, 170), (222, 182, 136), (182, 140, 106))]
    for b in (s.img, *s.anders.values()):                                   # drie tegels waar een veegje schaduwzand niet in het palet past
        for x, y in ((120, 48), (200, 48), (200, 96)): q = b[y:y + 8, x:x + 8]; q[q == za[2]] = za[1]
    paletten(s); return s


SCENES = [spooktunnel, spooktunnel_2, onweersmoeras, onweersmoeras_2, ruimte, ruimte_2, ruimte_3, schroothoop, schroothoop_2]
