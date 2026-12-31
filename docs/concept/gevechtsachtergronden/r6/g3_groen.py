"""Ronde 6, reeks 3, groep groen: Yerba Road (watervalroute), Malbeca (wijnvallei), Chocolago (meren) en Copa Cabaña (oerwouddorp).
Gebouwen, schoorstenen, vaten, kramen, bruggen en hekken staan als driedimensionale dingen in de ruimte (reken en zet uit g3_oud.py): elk ding heeft een zijkant, een dak of bovenvlak en
een slagschaduw. Bomen, struiken en grond zijn daaromheen getekend. Gebruik: python3 g3_groen.py [scene]   (bouwt de beelden en daarna het vel met het gevechtsscherm)"""
import numpy as np
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../tools/grounded')]
from gevechtsachtergronden import Scene, schijf, heel, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, WEG
from droom import kls, ell, tint, trossen, plaat, boomkroon, buis2
from gym import Ding, Mat, doos3, ei3, staaf3, draai3, veel, smin
from g3_oud import SOL, start, Oog, reken, zet, draai, loof, hemel, struikje, graspol, polletjes

KOL = np.arange(W)


# ================================================================ gereedschap
def neer(m, k=1): return np.pad(m, ((k, 0), (0, 0)))[:H]
def op(m, k=1): return np.pad(m, ((0, k), (0, 0)))[k:]


class Plek:
    """eigen assenstelsel van een ding: c = plek, a = draaiing; q(p) = punt daarin, zijde(n) = normaal daarin"""
    def __init__(o, c, a): o.c, o.a = np.array(c, float), a
    def q(o, p): return draai(p, o.c, o.a)
    def zijde(o, n): cs, sn = np.cos(o.a), np.sin(o.a); return n[0] * cs - n[2] * sn, n[1], n[0] * sn + n[2] * cs
    def uit(o, x, y, z): cs, sn = np.cos(o.a), np.sin(o.a); return o.c + (x * cs + z * sn, y, -x * sn + z * cs)
    def ding(o, f, r, mat, groep, rand=True, hoog=0., werp=True): return Ding(lambda p: f(o.q(p)), o.c + (0, hoog, 0), r, mat, rand=rand, groep=groep, werp=werp)


def rotsblok(q, w, h, d, i, zacht=.0):
    """een brok rots: een bol met een handvol schuine breukvlakken; elk vlak vangt het licht anders"""
    x, y, z = q[0] / w, q[1] / h, q[2] / d
    v = np.array([(.75, .45, -.5), (-.75, .60, -.35), (.05, .42, -.95), (-.35, .95, .25), (.98, .05, .1), (-1., .05, -.15), (.45, .95, -.1), (-.55, .12, -.88), (.62, -.05, -.80), (.1, .3, .95), (.0, 1., -.25)])
    v = v / np.sqrt((v ** 2).sum(1))[:, None]; e = np.array([.88, .82, .92, .86, .97, .95, .82, .90, .97, .95, .88]) * (1 + .11 * np.sin(np.arange(11) * 2.7 + i * 1.9))
    return (np.maximum(np.max([a * x + b * y + c * z - k + zacht for (a, b, c), k in zip(v, e)], 0), np.sqrt(x * x + y * y + z * z) - 1.05)) * min(w, h, d) * .75


def breuken(P, seed, stap, eigen=False):
    """tekening op rots: doorlopende, licht golvende richels met licht op de bovenrand en donker eronder, en stukken zonder"""
    def tex(p, n, li):
        q = P.q(p) if P else p; u = q[0] * .8 + q[2] * .5; g = q[1] / stap + .34 * np.sin(u * .9 + seed) + .16 * np.sin(u * 2.3 + seed * 2); f = g - np.floor(g); rij = np.floor(g); aan = np.sin(u * 1.1 + rij * 2.4 + seed) > -.25
        li = .30 + .16 * np.clip(n[1], 0, 1) + .56 * np.clip((n * SOL[:, None]).sum(0), 0, 1) - .10 * np.clip(n[0], 0, 1) if eigen else li
        return li + np.where(aan & (n[1] < .7), np.where(f < .16, -.17, np.where(f > .82, .09, 0)), 0), np.full(len(li), -1)
    return tex


def steen(oog, x, y, w, h, mat, i, groep):
    """losse kei op schermplek (x, y = voet), w en h in pixels"""
    g = oog.grond(x, y); q = g[2] / oog.f; w, h = w * q / 2, h * q; return Ding(lambda p: rotsblok(draai(p, g, .3 * np.sin(i * 2.1)), w * 1.08, h * 1.1, w * .9, i, .10), g + (0, h * .4, 0), max(w, h) * 1.25, mat, groep=groep)


def wandrots(oog, lijn_, y0, h, mat, seed, groep, stap=(2.2, 3.6)):
    """rotswand langs een lijn in plattegrond (x, z): grote brokken van verschillende maat, half in elkaar, met de terrasgrond erachter"""
    r = np.random.default_rng(seed); p = np.array(lijn_, float); l_ = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; uit = []; t = 0.
    while t < l_[-1]:
        w = r.uniform(*stap); X, Z = np.interp(t + w / 2, l_, p[:, 0]), np.interp(t + w / 2, l_, p[:, 1]); hh = h * r.uniform(.86, 1.08); d = r.uniform(1.0, 1.5); c = np.array([X, y0, Z + r.uniform(-.25, .35)]); i = seed * 10 + len(uit); a = r.uniform(-.35, .35)
        uit.append(Ding(lambda p, c=c, w=w, hh=hh, d=d, i=i, a=a: rotsblok(draai(p, c, a), w * .74, hh * 1.12, d * 1.25, i), c + (0, hh / 2, 0), max(w, hh, d) * 1.35, mat, groep=groep + len(uit))); t += w * .84
    return uit


def zand_(b, m, c, seed, y0=50):
    """aangestampt pad: een lichte kruin en een paar platte ribbeltjes in groepjes, naar voren groter"""
    r = np.random.default_rng(seed); n = 0
    for _ in range(900):
        y = int(r.uniform(y0, H - 2)); X = np.nonzero(m[y])[0]
        if len(X) < 6: continue
        x = int(r.choice(X)); w = 1 + int((y - y0) / 22)
        if m[max(y - 2, 0):y + 3, np.arange(x - w - 3, x + w + 4) % W].all() and (b[max(y - 3, 0):y + 4, np.arange(x - w - 4, x + w + 5) % W] == c[1]).all():
            b[y, np.arange(x - w, x + w + 1) % W] = c[2]; b[y - 1, np.arange(x - w + 1, x + w) % W] = c[0] if r.random() < .6 else c[1]; n += 1
        if n > 26: break


def kroon(b, x, y, a, e, c, seed, n=8):
    """boomkroon van echte trossen: grote en kleine door elkaar, de onderste eerst; elke hogere tros hangt eroverheen met een geschulpte rand en een schaduw eronder. c = vijf tinten van licht naar donker"""
    r = np.random.default_rng(seed); al = ell(x, y + e * .08, a * .82, e * .80) < 1; b[al] = c[4]; bol = []; m_ = [.50, .46, .42, .40, .36, .33, .30, .28, .26, .25, .25, .24][:n]; volg = {c[0]: c[2], c[1]: c[3], c[2]: c[3], c[3]: c[4]}
    for q in m_:
        best, wie = -9, None
        for _ in range(40):
            h, d = r.uniform(0, 2 * np.pi), np.sqrt(r.random()) * (1.08 - q); u, v = np.cos(h) * d, np.sin(h) * d
            s_ = min([np.hypot(u - i, v - j) - (q + k) * .84 for i, j, k in bol] + [.5]) + r.uniform(0, .08) + .16 * (q > .45) * -v
            if s_ > best: best, wie = s_, (u, v, q)
        bol.append(wie)
    for k, (u, v, q) in enumerate(sorted(bol, key=lambda i: -i[1] - i[2] * .35)):
        dx, dy = dx_(x + u * a) / (q * a), (yy - y - v * e) / (q * e * .86); h = np.arctan2(dy, dx); lob = max(5, round(q * a * 1.7)); g = 1 + .085 * np.abs(np.sin(h * lob / 2 + k * 1.7 + seed)) * 1.6 - .07; d = np.hypot(dx, dy) / g; m = d < 1
        z = (neer(m) | neer(np.roll(m, 1, 1))) & ~m & al; oud = b.copy()
        for i, j in volg.items(): b[z & (oud == i)] = j
        f = np.clip(d, 0, 1); l_ = -dx * .46 - dy * .70 + .42 * np.sqrt(1 - f * f) - .26 * u - .34 * v + .07 * np.sin(h * lob + k)
        tint(b, m, l_, c[:4] if q * a > 2.6 else (c[1], c[1], c[2], c[3]), (.74, .10, -.42), 4); al |= m
    return al


def struik(b, x, y, a, C, sch, plek, seed=0):
    """ronde struik uit een paar trossen, met een donkere voet en een slagschaduw naar rechts"""
    q = (ell(x + a * .55, y, a * 1.05, max(1.3, a * .26)) < 1) & plek; b[q] = sch
    if a < 6: struikje(b, x, y, a, C[:4], sch, np.zeros((H, W), bool))
    else: kroon(b, x, y - a * .52, a, a * .66, C, seed + int(x), 7)


def bomenrij(b, bomen, C, st, sch=None, plek=None, n=0):
    """bomen van achter naar voren: (x, voet, straal, seed); stam met een lichte en een donkere kant, kroon van losse trossen van verschillende maat"""
    for x, v, a, sd in bomen:
        if sch is not None: q = (ell(x + a * .5, v + .3, a * .9, max(1.2, a * .2)) < 1) & (plek if plek is not None else True); b[q] = sch
        w = max(1, int(round(a * .17))); y0 = int(v - a * .95); X = int(round(x)); q = (xx >= X - w) & (xx <= X + w) & (yy >= y0) & (yy <= v); q |= (np.abs(dx_(X)) <= w + 1) & (yy == int(v)); b[q] = st[1]; b[q & (xx <= X - max(w - 1, 1) * (w > 1))] = st[0]; b[q & (xx == X + w)] = st[2]
        kroon(b, x, v - a * 1.55, a, a * .92, C, sd, n or (7 if a < 8 else 10))


def naden(b, idn, wie, k_, donker):
    """binnen een rotswand zijn de lijnen tussen de brokken donkere steen, geen zwarte omtrek; stukjes naad vallen weg"""
    m = np.isin(idn, wie) & (b == k_); b[m] = donker


def zoom(b, idn, wie, C, seed, donker, sch, diep=3, zwart=None):
    """bovenrand van een wand krijgt overhangend gras in ongelijke lobben, de voet een donkere aanraaklijn en een zachte schaduw op de grond"""
    r = np.random.default_rng(seed); m = np.isin(idn, wie); X = 0; hh = np.zeros(W)
    while X < W: w = int(r.integers(4, 10)); u = (np.arange(w) + .5) / w * 2 - 1; hh[X:X + w] = (r.uniform(.35, 1.) * diep * np.sqrt(1 - u * u))[:max(0, W - X)]; X += w
    for x in range(W):
        y = np.nonzero(m[:, x])[0]
        if not len(y): continue
        n = int(round(hh[x]))
        if idn[y[0] - 1, x] == 0: b[y[0] - 1, x] = C[0]
        for j in range(n + 1 if idn[y[0] - 1, x] == 0 else 0): b[y[0] + j, x] = C[2] if j == n else C[1]
        e = y[-1]; b[e, x] = donker; b[e + 1, x] = L if zwart is not None and b[e + 1, x] == zwart else b[e + 1, x]
        for j in (1, 2): b[y[-1] + j, x] = np.where(b[y[-1] + j, x] == L, sch, b[y[-1] + j, x])


def kiezels(b, plekken, c, plek):
    """hier en daar een plat steentje in een groepje: lichte kop, donkere onderkant"""
    for x, y, w in plekken:
        X = np.arange(x, x + w) % W
        if plek[y, X].all() and plek[y + 1, X].all(): b[y, X] = c[0]; b[y + 1, X] = c[1]; b[y, X[-1]] = c[1]


def rotsband(b, r, wand, C, gras, sch, seed, maat=1., golf=2.2, wie=0):
    """doorlopende rotswand op het verticale vlak van een terras (nummer wie): lagen die uitlopen en weer opduiken, bulten van heel ongelijke breedte met een ronde lichte linkerkant en een schaduwkant,
    scheuren alleen hier en daar, een golvende bovenrand met overhangend gras en puin aan de voet. C = vier tinten, gras = drie tinten. Geeft het masker"""
    R = np.random.default_rng(seed); idn = r['idn']; vl = wand
    ruis = lambda per, s_: sum(a * np.sin(KOL * 2 * np.pi / 256 * k + s_ * (j + 1.7) * 2.3) for j, (k, a) in enumerate(((per, 1.), (per * 2 + 1, .6), (per * 3 + 2, .4)))) / 1.5
    kol = vl.any(0); top = np.where(kol, vl.argmax(0), 0).astype(float); bot = np.where(kol, H - 1 - vl[::-1].argmax(0), 0); ok = np.nonzero(kol)[0]
    if len(ok) < W: top = np.interp(KOL, ok, top[ok]); bot = np.interp(KOL, ok, bot[ok])
    glad = lambda a, n: np.convolve(np.pad(a, n, 'wrap'), np.ones(2 * n + 1) / (2 * n + 1), 'valid')
    top = np.round(glad(top, 4) - .6 - golf * (.5 + .5 * ruis(5, seed))).astype(int); bot = np.round(glad(bot, 3) + .8 * ruis(9, seed + 2)).astype(int)
    m = (yy >= top[None]) & (yy <= bot[None]) & np.isin(idn, (wie, -1, -2)); hg = np.maximum(bot - top, 1)[None]; v = (yy - top[None]) / hg
    # lagen: twee grenzen die zwerven; waar ze elkaar of de rand raken loopt een laag uit
    g1 = .36 + .26 * ruis(4, seed + 5); g2 = .70 + .24 * ruis(6, seed + 9); g1 = np.clip(g1, 0, 1); g2 = np.clip(np.maximum(g2, g1), 0, 1.05); laag = (v > g1[None]).astype(int) + (v > g2[None]); li = np.zeros((H, W)); barst = np.zeros((H, W), bool)
    for q in range(3):
        x = -R.uniform(0, 10); rand_ = []
        while x < W: rand_.append(x); x += np.clip(R.lognormal(2.35, .62), 4, 34) * maat
        rand_ = np.array(rand_ + [W + 5.]); hel = R.uniform(-.75, .75, len(rand_)); krom = R.uniform(-1.6, 1.6, len(rand_)); n = len(rand_) - 1
        pos = np.stack([rand_[i] + hel[i] * (yy - bot[None]) + krom[i] * np.sin(yy * .55 + i) for i in range(n + 1)]); i_ = np.clip((pos <= xx[None]).sum(0) - 1, 0, n - 1); a, z = np.take_along_axis(pos, i_[None], 0)[0], np.take_along_axis(pos, i_[None] + 1, 0)[0]; br = np.maximum(z - a, 2); u = np.clip((xx - a) / br, 0, 1)
        kan = R.uniform(.38, .72, n)[i_]; diep = R.uniform(-.13, .10, n)[i_]; l_ = .60 + diep - np.where(u < kan, .16 * (u / kan) ** 2 - .06, .16 + .30 * (np.clip(u - kan, 0, 1) / (1 - kan)) ** .8); mq = laag == q; li[mq] = l_[mq]; s_ = (z - xx < 1.1) & (R.random(n)[i_] < .45); barst |= s_ & mq
    og = np.where(v < g1[None], 0, np.where(v < g2[None], g1[None], g2[None])); dv = (v - og) * hg; li += np.where((dv < 1.6) & (og > 0), .15, 0); dn = np.where(v < g1[None], g1[None], np.where(v < g2[None], g2[None], 9)); li -= np.where(((dn - v) * hg < 1.2) & (dn < 1) & (ruis(13, seed + 3)[None] > -.35), .20, 0); li -= .10 * np.clip((v - .72) / .28, 0, 1)
    tint(b, m, li, C, (.61, .40, .22), 5); b[barst & m & heel(barst & m, 3)] = C[3]; b[m & (yy == bot[None])] = C[3]
    voet = m[bot, KOL]
    # puin aan de voet, in een paar hoopjes van ongelijke maat
    for X in R.choice(256, 9, replace=False):
        for dx in range(int(R.integers(1, 4))):
            w, h_ = R.uniform(1.6, 4.2), R.uniform(1.4, 3.2); x = X + dx * 4 + R.uniform(-1, 1); y = bot[int(x) % W] + R.uniform(0, 1.2); q = (np.abs(dx_(x)) / w + np.clip(y - yy, 0, 9) / h_ * .75 < 1) & (yy <= y) & np.isin(idn, (wie, -2)); 
            if q.sum() < 5: continue
            b[neer(np.roll(q, 1, 1)) & ~q & (b == L)] = sch; b[q] = np.where(dx_(x) < -.1 * w, C[0], C[1])[q]; b[q & (dx_(x) > .35 * w)] = C[2]; b[q & ~op(q)] = C[3]
    for k in (1, 2): Y = np.minimum(bot + k, H - 1); q = voet & (b[Y, KOL] == L) & (idn[Y, KOL] == -2); b[Y[q], KOL[q]] = sch
    # overhangend gras in ongelijke lobben
    X = 0; hh = np.zeros(W)
    while X < W: w = int(R.integers(3, 13)); u = (np.arange(w) + .5) / w * 2 - 1; hh[X:X + w] = (R.choice([.25, .6, 1.], p=[.35, .4, .25]) * (2.4 + golf) * np.sqrt(1 - u * u))[:max(0, W - X)]; X += w
    for x in range(W):
        y = top[x]; n = int(round(hh[x]))
        for j in range(-1, n + 1):
            if m[y + max(j, 0), x]: b[y + j, x] = gras[0] if j < 0 else gras[2] if j == n else gras[1]
    return m


def kei(oog, x, y, br, vorm, zij, mat, groep, a=0.):
    """losse steen met een eigen omtrek: vorm = veelhoek van voren (x, y in delen van de breedte), zij = veelhoek van opzij (z, y); een schuin vlak links en rechts geeft de kop en de schaduwkant"""
    g = oog.grond(x, y); q = br * g[2] / oog.f; F = [(i * q, j * q) for i, j in vorm]; Z = [(i * q, j * q) for i, j in zij]; h = max(j for _, j in F)
    def f(p): p = draai(p, g, a); return np.maximum(np.maximum(veel(p[0], p[1], F), veel(p[2], p[1], Z)), np.maximum(.80 * p[0] - .60 * p[2] - .40 * q, -.62 * p[0] - .55 * p[2] + .25 * p[1] - .42 * q)) * .8
    return Ding(f, g + (0, h / 2, 0), max(q, h) * 1.1, mat, groep=groep)
KEI = {'plaat': ([(-.52, 0), (-.46, .20), (-.22, .33), (.20, .40), (.46, .26), (.54, 0)], [(-.34, 0), (-.26, .22), (.0, .42), (.30, .36), (.34, 0)]), 'tand': ([(-.40, 0), (-.36, .34), (-.16, .78), (.02, .86), (.20, .55), (.34, .42), (.44, 0)], [(-.34, 0), (-.20, .55), (.02, .88), (.30, .5), (.34, 0)]),
       'schuin': ([(-.50, 0), (-.53, .16), (-.30, .30), (.08, .62), (.34, .58), (.46, .22), (.42, 0)], [(-.36, 0), (-.30, .30), (-.04, .62), (.28, .5), (.34, 0)]), 'brok': ([(-.46, 0), (-.50, .30), (-.30, .52), (.02, .46), (.12, .56), (.42, .44), (.52, .14), (.48, 0)], [(-.38, 0), (-.34, .28), (-.10, .56), (.30, .46), (.36, 0)])}


def vul(punten):
    """gevulde veelhoek op pixels"""
    from PIL import Image, ImageDraw
    i = Image.new('1', (W, H)); ImageDraw.Draw(i).polygon([(float(x), float(y)) for x, y in punten], fill=1); return np.array(i, bool)


def touw(pts):
    """lijn van 1 pixel door de punten"""
    from PIL import Image, ImageDraw
    i = Image.new('1', (W, H)); ImageDraw.Draw(i).line([(float(x), float(y)) for x, y in pts], fill=1); return np.array(i, bool)


# ================================================================ 1. Yerba Road: de fabriek met zijn twee roodgestreepte schoorstenen aan de voet van de rode rots
def watervalroute():
    s = start('watervalroute', [(0, (92, 176, 236), (96, 74, 158), (10, 14, 52)), (17, (200, 234, 244), (252, 164, 122), (40, 58, 116)), (18, (178, 214, 116), (226, 168, 96), (56, 96, 110)), (60, (172, 210, 110), (214, 152, 88), (48, 84, 104)), (111, (134, 184, 88), (164, 106, 78), (28, 54, 80))],
              [(108, 156, 78), (136, 84, 72), (22, 42, 70)]); b = s.img; O = Oog(8., 0., 250.)
    k_ = s.k([(26, 40, 64)], [(54, 30, 58)], [(12, 20, 48)])
    gr = kls(s, [(222, 228, 240), (170, 178, 200), (128, 136, 166), (92, 96, 132), (62, 62, 98)], [(255, 222, 196), (226, 164, 158), (172, 116, 142), (118, 78, 120), (76, 50, 92)], [(146, 160, 206), (102, 114, 168), (70, 80, 134), (48, 54, 104), (30, 34, 76)])
    ro = kls(s, [(253, 178, 140), (238, 92, 80), (192, 78, 74), (142, 50, 68)], [(255, 184, 126), (238, 92, 82), (186, 70, 78), (126, 43, 71)], [(146, 124, 162), (154, 66, 110), (88, 54, 104), (62, 34, 80)])
    gl = kls(s, [(200, 244, 252), (112, 190, 232), (48, 114, 178)], [(255, 244, 176), (255, 208, 112), (140, 86, 124)], [(255, 240, 160), (255, 200, 100), (48, 60, 120)])
    ge = s.k([(252, 214, 74)], [(255, 196, 78)], [(176, 150, 112)])
    bo = kls(s, [(158, 214, 92), (84, 164, 78), (42, 116, 78), (26, 78, 74), (26, 40, 64)], [(244, 188, 92), (188, 126, 72), (130, 82, 74), (84, 52, 72), (54, 30, 58)], [(74, 132, 126), (44, 94, 108), (28, 66, 90), (18, 44, 72), (12, 20, 48)]); BC = [bo + i for i in range(5)]
    gs = kls(s, [(214, 238, 142), (146, 192, 92), (112, 162, 80)], [(250, 206, 124), (180, 122, 80), (144, 92, 74)], [(86, 128, 130), (40, 72, 96), (30, 56, 84)])
    tc = kls(s, [(253, 178, 140), (220, 152, 106), (192, 78, 74), (142, 50, 68), (86, 40, 58)], [(255, 184, 126), (224, 132, 94), (186, 70, 78), (126, 43, 71), (76, 30, 58)], [(146, 124, 162), (94, 86, 134), (88, 54, 104), (62, 34, 80), (30, 24, 62)])
    za = kls(s, [(250, 228, 180), (240, 214, 164), (220, 152, 106)], [(255, 214, 152), (246, 184, 122), (224, 132, 94)], [(132, 140, 176), (110, 116, 158), (94, 86, 134)])
    wa = kls(s, [(208, 246, 252), (110, 210, 232), (62, 178, 214), (48, 114, 178)], [(255, 226, 180), (238, 172, 150), (196, 124, 146), (140, 86, 124)], [(150, 184, 234), (86, 124, 192), (52, 86, 158), (48, 60, 120)])
    G = [.70, .50, .36, .22]; TM = Mat(tc, 5, [.80, .60, .44, .26], tex=breuken(None, 3, .80, True)); D = []
    # rode rotswand met een terras erachter
    LA = [(-36, 40), (-22, 41), (-14, 45), (-7, 47), (1, 45), (8, 48), (14, 46.5), (20, 43), (38, 41)]; HT = 2.5
    D.append(Ding(lambda p: np.maximum(p[1] - HT, veel(p[0], p[2], [*LA, (80, 45), (80, 200), (-80, 200), (-80, 45)]) + .5) * .8, (0, 0, 100), 130, Mat(L, 1), rand=False))
    nw = len(D)
    # schoorstenen: taps, met een rand bovenaan, twee rode banden en een open, naar ons toe gekantelde mond
    def schoorsteen(x, y, q, id_):
        g = O.grond(x, y); h = 6.1 * q; vx, vz = g[0] / np.hypot(g[0], g[2]), g[2] / np.hypot(g[0], g[2]); diep = lambda p: (p[0] - g[0]) * vx + (p[2] - g[2]) * vz; R = lambda t: (.98 + .72 * (1 - t) ** 1.9) * q
        def f(p):
            t = np.clip((p[1]) / h, 0, 1); r_ = np.hypot(p[0] - g[0], p[2] - g[2]); rd = R(t) + .10 * q * (t > .90); kap = p[1] - h - diep(p) * .22; return np.maximum(np.maximum(r_ - rd, kap), -np.maximum(r_ - rd + .20 * q, -(kap + .9 * q))) * .7
        def tex(p, n, li):
            t = p[1] / h - diep(p) * .02; bn = (t > .69) & (t < .855) | (t > .50) & (t < .60); r_ = np.hypot(p[0] - g[0], p[2] - g[2]); a = np.clip(((p[0] - g[0]) * vz - (p[2] - g[2]) * vx) / R(np.clip(t, 0, 1)), -1, 1); li = np.where(n[1] < .5, .60 - .42 * a + .28 * np.exp(-((a + .42) / .22) ** 2) - .10 * (a > .72) - .12 * (a < -.86), li)
            tn = (li < .80).astype(int) + (li < .56) + (li < .34); v = np.where(bn, ro + tn, -1); bin_ = (r_ < R(np.clip(t, 0, 1)) - .06 * q) & (n[1] < .6); v = np.where(bin_, np.where(a > .25, gr + 4, k_), v); return li, v
        D.append(Ding(f, g + (0, h / 2, 0), h * .62, Mat(gr, 5, [.84, .60, .38, .22], tex=tex), groep=800 + id_)); return O.scherm(g[0], h, g[2])
    sA = schoorsteen(127, 52, 1.03, 0); sB = schoorsteen(214, 50, .96, 1)
    # fabriek: onderbouw met waarschuwingsband en glazen deur, daarop een teruggezette verdieping met grote ramen
    P = Plek(O.grond(52, 57), .36); w, h, d = 3.7, 1.95, 1.9; px = P.c[2] / O.f
    def onderbouw(p, n, li):
        q = P.q(p); nx, ny, nz = P.zijde(n); v = np.full(len(li), -1); voor, zij = nz < -.7, nx > .7; li = np.where(voor, .56, np.where(zij, .30, li)); y = q[1]; u = np.where(voor, q[0], q[2])
        v[(voor | zij) & (y < .20)] = np.where(voor, gr + 2, gr + 4)[(voor | zij) & (y < .20)]; bd = (voor | zij) & (y >= .20) & (y < .50); v[bd] = np.where((u / .74) % 1 < .5, np.where(voor, ge, gr + 1), k_)[bd]
        for X in (-2.75, -1.60, 1.60, 2.75):
            r_ = np.maximum(np.abs(q[0] - X) - .34, np.abs(y - 1.22) - .34); v[voor & (r_ < px * .9)] = gr + 4; m = voor & (r_ < 0); v[m] = np.where(q[0] - X + (y - 1.2) * .5 < -.05, gl + 1, gl + 2)[m]
        m = zij & (np.abs(q[2]) < .55) & (np.abs(y - 1.22) < .32); v[m] = gl + 2
        v[(voor | zij) & (v == -1) & (y > h - .26)] = gr + 1; v[zij & (v == gr + 1)] = gr + 3; return li, v
    D.append(P.ding(lambda q: doos3(q, (0, h / 2, 0), (w, h / 2, d), .10), 4.5, Mat(gr, 5, G, tex=onderbouw), 810, hoog=1.))
    def deur(p, n, li):
        q = P.q(p); nx, ny, nz = P.zijde(n); v = np.full(len(li), -1); m = (nz < -.7) & (np.abs(q[0]) < .52) & (q[1] < 1.20); v[m] = np.where(q[1] > 1.02, k_, np.where((q[0] * 1.0 + q[1]) % .72 < .24, gl, gl + 1))[m]; return li + .12, v
    D.append(P.ding(lambda q: doos3(q, (0, .66, -d - .10), (.74, .70, .20), .04), 3., Mat(gr, 5, G, tex=deur), 811, hoog=.6)); D.append(P.ding(lambda q: doos3(q, (0, .06, -d - .45), (.92, .09, .42), .03), 3.4, Mat(gr, 5, G), 811))
    def boven(p, n, li):
        q = P.q(p); nx, ny, nz = P.zijde(n); y = q[1] - h; v = np.full(len(li), -1); voor, zij = nz < -.6, nx > .7; li = np.where(voor, .58, np.where(zij, .30, li)); vak_ = (q[0] / 1.62 + 2) % 1; m = voor & (y > 1.20) & (y < 1.48); v[m] = ro + 1; m = zij & (y > 1.20) & (y < 1.48); v[m] = ro + 3
        r_ = np.maximum(np.abs(vak_ - .5) * 1.62 - .52, np.abs(y - .68) - .32); v[voor & (r_ < px * .9)] = gr + 4; m = voor & (r_ < 0); v[m] = np.where((vak_ - .5) * 1.62 + (y - .68) * .8 < -.12, gl, gl + 1)[m]
        v[voor & (np.abs(vak_ - .5) > .5 - .5 * px / 1.62)] = gr + 3; return li, v
    D.append(P.ding(lambda q: doos3((q[0], q[1], q[2] - .10 * (q[1] - h)), (0, h + .80, .30), (w - .42, .82, d - .55), .08), 4.6, Mat(gr, 5, G, tex=boven), 812, hoog=h + .8))
    # keien van de kaart
    KM = Mat(tc, 5, [.70, .50, .33, .18])
    for i, (x, y, br, v_, a) in enumerate(((98, 60, 15, 'schuin', .25), (106, 62, 7, 'plaat', -.2), (222, 94, 17, 'brok', .2), (234, 97, 10, 'plaat', -.3), (13, 69, 12, 'tand', .3), (22, 71, 8, 'plaat', .1))): D.append(kei(O, x, y, br, *KEI[v_], KM, 900 + i, a))
    r = reken(O, D, 200.); idn = r['idn']; gnd = (idn == -2) & (yy > 34)
    # pad: van de fabrieksdeur naar voren, met een aftakking tussen de schoorsteen en de strijdplek door
    sch = gnd & (r['sch'] < .5); yk = [57, 60, 64, 70, 80, 92, 112]; mid = np.interp(yy, yk, [42, 50, 72, 88, 95, 104, 118]); hw = np.interp(yy, yk, [6, 14, 21, 17, 17, 20, 27]); golf_ = 1.2 * np.sin(yy * .5) + 1.0 * np.sin(yy * .23)
    e = np.abs(xx - mid + golf_) - hw; pad = gnd & (yy > 60) & (e < 0); pad |= gnd & (np.abs(yy - 61.5 - .7 * np.sin(xx * .19)) < 2.6) & (xx > 38) & (xx < 60); pad = heel(pad, 9)
    rand = pad & ~(np.roll(pad, 1, 1) & np.roll(pad, -1, 1) & neer(pad) & op(pad)); b[pad] = za + 1; b[rand] = za + 2; zand_(b, pad & ~rand, (za, za + 1, za + 2), 4, 58)
    b[sch & ~pad] = gs + 2; b[sch & pad] = za + 2
    q = pad & (yy < 64) & ((xx < 48) | (xx > 71)); b[q] = np.where(xx < 48, gs + 2, L)[q]
    # vijver met een zandrand, een diepe achterkant en waterplanten
    vp = (24, 86, 25, 8.5); h_ = np.arctan2((yy - vp[1]) / vp[3], dx_(vp[0]) / vp[2]); vf = np.hypot(dx_(vp[0]) / vp[2], (yy - vp[1]) / vp[3]) / (1 + .06 * np.sin(h_ * 3 + 1) + .04 * np.sin(h_ * 5)); wt = vf < 1; oe = (vf < 1.13) & ~wt
    b[oe] = za + 1; b[oe & ~neer(vf < 1.13)] = za; b[oe & ~op(vf < 1.13)] = za + 2; b[wt] = wa + 2; b[wt & ~neer(wt, 3)] = wa + 3; b[wt & neer(wt, 3) & ~neer(wt, 4) & (np.sin(xx * .7) > -.3)] = wa + 1
    q = np.roll(gnd, 0) & (vf < 1.25) & ~(vf < 1.13) & (yy > vp[1]) & (b == L); b[q] = gs + 2
    # begroeiing
    vrij = gnd & (b == L) & (yy > 40) & (schijf(FOE, 6) > 1)
    for x, y, a in ((108, 52, 4), (156, 52, 4.4), (190, 52, 4), (6, 55, 5), (54, 75, 5), (212, 95, 6), (246, 60, 5)): struik(b, x, y, a, BC, gs + 2, gnd)
    for j, (x, y, h_) in enumerate(((165, 52, 3), (171, 54, 3), (177, 52, 3), (183, 54, 3), (141, 94, 5), (150, 95, 5), (161, 96, 5), (145, 102, 7), (156, 103, 7), (171, 98, 7), (181, 100, 7), (166, 107, 7), (178, 109, 7), (192, 107, 7), (12, 100, 5), (52, 97, 5), (60, 99, 5))): b[(ell(x + 1, y + .5, h_ * .8, 1.4) < 1) & vrij] = gs + 2; graspol(b, x, y, h_, (bo, bo + 1, bo + 2), 0, vrij, j)
    polletjes(b, ((72, 58), (100, 50), (208, 54), (20, 72), (206, 98), (232, 104), (134, 84), (112, 58), (30, 62)), gs + 1, vrij & (b == L))
    # lucht en bos: twee rijen, achteraan laag en donker, vooraan hoog op het terras
    b[(idn == 0) | (yy < 24) & np.isin(idn, (-1, -2))] = L; b[(yy > 15 + 1.5 * np.sin(KOL * 2 * np.pi / 256 * 5)[None]) & (yy < 21.5 + 1.6 * np.sin(KOL * 2 * np.pi / 256 * 9)[None] + 1.1 * np.sin(KOL * 2 * np.pi / 256 * 22 + 1)[None]) & np.isin(idn, (0, -1, -2))] = bo + 4
    for x, y, a in ((15, 14, 8), (36, 15, 9), (55, 13, 8), (75, 14, 9), (95, 15, 8), (112, 13, 7), (138, 13, 8), (156, 14, 9), (177, 13, 8.5), (198, 15, 9), (218, 14, 8), (238, 13, 9), (253, 15, 8)): boomkroon(b, x, y, a, [bo + 2, bo + 2, bo + 3, bo + 4, bo + 4], True)
    # bomen in groepjes: een grote met kleine ernaast en erachter, open plekken ertussen
    ST = (tc + 2, tc + 3, k_); GR = [bo + 1, bo + 2, bo + 2, bo + 3, bo + 4]
    bomenrij(b, [(x, v, a, i + 40) for i, (x, v, a) in enumerate(((41, 23, 5.5), (60, 24, 6.5), (99, 23, 5), (107, 24, 6), (150, 23, 5.5), (190, 24, 6), (240, 23, 5.5)))], GR, ST, gs + 2, idn == 0)
    bomenrij(b, [(x, v, a, i + 1) for i, (x, v, a) in enumerate(((22, 26, 8), (8, 28, 11), (52, 27, 7), (70, 29, 11.5), (84, 28, 7.5), (163, 29, 11.5), (177, 27, 8), (150, 29, 6.5), (234, 27, 8), (247, 29, 11)))], BC, ST, gs + 2, idn == 0)
    wand = (idn == 0) & (r['n'][1] < .5); rotsband(b, r, wand, (tc, tc + 1, tc + 2, tc + 3), (gs, bo + 1, bo + 2), gs + 2, 5, 1.15, 3.6)
    zet(b, r, D, k_, kies=list(range(1, len(D))))
    # strijdplekken: aangestampt zand op rode rots, met gras langs de rand
    for p_, sd in ((FOE, 5), (ME, 8)):
        m, al = plaat(b, p_, (za, za + 1, za + 2), (tc + 1, tc + 2, tc + 3, tc + 4), gs + 2, sd, 9, .05, (BC[:3], 3.6)); f = schijf(p_)
        for dx, dy, w_ in ((-36, -2, 5), (-28, 0, 3), (-20, 6, 6), (12, -8, 6), (20, -7, 3), (34, 3, 6), (42, 1, 3), (8, 8, 4)) if p_ is FOE else ((-26, -8, 6), (-16, -6, 4), (22, -9, 6), (32, -6, 4), (0, -11, 4)):
            X = np.arange(-w_, w_ + 1); Y = np.round(p_[1] + dy + 1.3 * np.cos(X / w_ * 1.5)).astype(int); b[Y, p_[0] + dx + X] = za + 2; b[Y - 1, p_[0] + dx + X] = za
        kiezels(b, [(p_[0] + a, p_[1] + c, n) for a, c, n in (((-44, 1, 3), (-40, 3, 2), (28, -5, 3), (46, 4, 2), (4, 4, 2)) if p_ is FOE else ((-40, -7, 3), (8, -8, 3), (12, -6, 2)))], (tc + 1, tc + 2), m)
    # waterplanten en golflijntjes in de vijver
    for x, y in ((14, 90), (18, 91), (33, 84)): q = (ell(x, y, 3.2, 1.3) < 1) & wt; b[q] = bo + 1; b[q & ~op(q)] = bo + 3; b[y - 1, x - 1:x + 1] = bo
    gf = kls(s, [(150, 226, 240), (98, 202, 228), (74, 186, 218)], [(250, 200, 162), (224, 156, 150), (206, 134, 148)], [(120, 156, 214), (74, 110, 180), (58, 92, 164)]); s.kring(gf, 3, 30)
    for k, (x, y, w_) in enumerate(((8, 85, 3), (22, 82, 3), (27, 88, 4), (38, 88, 3), (9, 88, 2), (41, 84, 2), (24, 92, 3))): X = np.arange(x - w_, x + w_ + 1); q = wt[y, X] & (b[y, X] == wa + 2); b[y, X[q]] = gf + k % 3
    hemel(s, (194, 8, 4.4), (100, 8, 4.4), (108, 6, 4.4))
    # stoom: wolkjes die uit de schoorstenen opbollen, met de wind naar rechts drijven en oplossen
    def damp(i, f, x0, y0, len_, seed, q=1.):
        for k in range(4):
            t_ = (k + f / 8) / 4; h = np.sin(np.pi * min(t_ * 1.25 + .16, 1)) ** .7; x, y = x0 + len_ * t_ ** 1.2, y0 - 6 * q * np.sin(t_ * 1.7) + .8 * np.sin(k * 0 + t_ * 9 + seed)
            for u, v, r_ in ((0, 0, 3.7), (3.0, .8, 2.7), (-2.7, 1., 2.5)):
                g_ = r_ * h * q
                if g_ < 1.: continue
                dx, dy = dx_(x + u * h * q), yy - y - v * h; d = np.hypot(dx, dy * 1.15) / g_; m = d < 1; l_ = -dx / g_ * .4 - dy / g_ * .8; i[m] = np.where(l_ > -.15, st_, np.where(l_ > -.62, gr, gr + 1))[m]
        return i
    st_ = s.k([(255, 255, 255)], [(255, 240, 218)], [(176, 190, 226)])
    def stand(o, f):
        i = o.copy(); kop = np.isin(idn, (nw, nw + 1)) | (o == k_) & (yy < 40)                               # de wolkjes komen achter de voorrand van de mond vandaan
        damp(i, f, 128, 5.5, 34, 0); damp(i, f + 0, 215, 8., 28, 2, .8); voor = kop & (yy > np.where(xx < 180, 9, 12)); i[voor] = o[voor]; return i
    basis = {0: b, 1: s.anders[1], 2: s.anders[2]}; B_ = {t: [stand(i, f) for f in range(8)] for t, i in basis.items()}; s.img = B_[0][0]; s.anders = {t: B_[t][0] for t in (1, 2)}
    for X, Y, br, ho in ((120, 0, 48, 16), (208, 0, 48, 16)):
        v = (xx >= X) & (xx < X + br) & (yy >= Y) & (yy < Y + ho)
        for t in basis: B_[t] = [np.where(v, i, B_[t][0]) if 0 else i for i in B_[t]]
        s.film((X, Y, br, ho), {t: [np.where(v, i, (s.anders.get(t, s.img))) for i in B_[t]] for t in basis}, 12)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 2. Malbeca: wijnranken in rijen op de terrassen boven de rivier, met het huis, de waslijn en de brug
def pannendak(P, px, w, h, d, rh, o, c, muur, dik=.0):
    """zadeldak met rijen gebakken pannen: nok langs de lange kant, een lichte nokbalk, een topgevel aan de zijkant. Geeft (afstandsfunctie, tex)"""
    V = [(-d - o, h - .10), (-d - o, h - .10 - o * .30), (d + o, h - .10 - o * .30), (d + o, h - .10), (0, h + rh)]; sch_ = np.hypot(d + o, rh + .1)
    def f(q): return np.maximum(veel(q[2], q[1], V), np.abs(q[0]) - w - o) * .9
    def tex(p, n, li):
        q = P.q(p); nx, ny, nz = P.zijde(n); v = np.full(len(li), -1); s_ = np.abs(q[2]) / (d + o) * sch_; vlk = ny > .25; k = 3.9 * px; rij = 4.4 * px; kol = (q[0] / k) % 1; g = (s_ + .5 * px * np.cos(kol * 2 * np.pi)) / rij; f_ = g % 1
        t = np.where(nz < 0, np.where(kol < .30, 0, np.where(kol < .72, 1, 2)), 2); t = np.where((f_ < .24) & (g > .9), np.minimum(t + 1, 3), t); t = np.where(s_ < 1.2 * px, 0, np.where(s_ < 2.2 * px, 2, t)); v[vlk] = (c + t)[vlk]
        rand = (np.abs(nx) > .7); z_ = (h + rh) - q[1] - np.abs(q[2]) / (d + o) * (rh + .1); v[rand] = np.where(z_ < 2.2 * px, c + 2, muur)[rand]; v[(~vlk) & ~rand] = c + 3; return li, v
    return f, tex


def wasgoed(i, f, x0, x1, y0, voet, lijn_, c, ho, sch=None):
    """waslijn tussen twee palen: elk stuk hangt aan de lijn, met plooien (licht, vlak, schaduw), en waait onderaan verder uit dan bovenaan. c = kleuren per stuk"""
    for x in (x0, x1): q = (xx >= x) & (xx <= x + 1) & (yy >= y0 - 2) & (yy <= voet); i[q] = ho + 1; i[q & (xx == x + 1)] = ho + 3; i[(yy == y0 - 3) & (xx >= x) & (xx <= x + 1)] = ho + 3
    zak = lambda x: y0 + 1.8 * (1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
    for x in range(x0 + 2, x1): i[int(round(zak(x))), x] = lijn_
    for k, (x, w, h, soort) in enumerate(((x0 + 4, 7, 10, 0), (x0 + 13, 6, 11, 1), (x0 + 21, 8, 8, 2))):
        fa = 2 * np.pi * (f / 8 - k * .17)
        for j in range(h + 1):
            g = j / h; dx = (1.7 * np.sin(fa) + .9) * g ** 1.4 + .5 * np.sin(fa * 1 - g * 4) * g
            for u in range(w):
                if soort == 0 and (j > 3 and u in (0, w - 1) or j == 0 and u in (2, 3, 4)): continue
                X = int(round(x + u + dx)); Y = int(round(zak(x + u) + j * (1 - .05 * np.sin(fa)))); pl = np.sin(u / w * 2 * np.pi * 1.3 + g * 1.4 - fa); t = 0 if pl > .45 else 1 if pl > -.55 else 2
                kl = c[k][t]
                if soort == 2 and j in (3, 4): kl = c[0][min(t + 1, 2)]
                if j == h and u % 3 == 1 and soort: continue
                if 0 <= X < W: i[Y, X] = kl
    return i


def ranken(b, x0, x1, y0, y1, h, C, dr, ho, grd, seed, plek=None, druif=1.):
    """een rij wijnranken: paaltjes en kromme stammetjes in een strook aarde, daarop een heg van bladtrossen van ongelijke maat met trossen druiven eronder. Loopt van (x0, y0) naar (x1, y1); h = hoogte"""
    r = np.random.default_rng(seed); al = np.ones((H, W), bool) if plek is None else plek; yv = lambda x: y0 + (y1 - y0) * (x - x0) / max(x1 - x0, 1) + .5 * np.sin(x * .21 + seed); m = al & (xx >= x0) & (xx <= x1); v = yv(xx.astype(float))
    q = m & (yy >= v - 1 + .4 * np.sin(xx * .5)) & (yy <= v + h * .20 + .6 * np.sin(xx * .34 + seed)); b[q] = grd[0]; q2 = q & (yy > v + .2) & (np.sin(xx * .9 + seed) > .2); b[q2] = grd[1]
    q = m & (yy > v - h * .5) & (yy < v); b[q] = C[4]
    x = x0 + r.uniform(2, 5)
    while x < x1 - 1: X = int(x); Y = int(round(yv(x))); q = (xx == X) & (yy <= Y) & (yy > Y - h * .5) & al; b[q] = ho + 2; q = (xx == X + 1) & (yy <= Y) & (yy > Y - h * .5) & al; b[q] = ho + 3; x += r.uniform(1.1, 1.6) * h
    x = x0 + h * .3; L_ = []
    while x < x1 - h * .15: a = h * r.uniform(.36, .58); L_.append((x, a, r.uniform(-.10, .10) * h)); x += a * 1.15
    vol = np.zeros((H, W), bool)
    for k in r.permutation(len(L_)):
        x, a, dy = L_[k]; e = a * .82; y = yv(x) - h * .66 + dy; dx, dy_ = dx_(x) / a, (yy - y) / e; hk = np.arctan2(dy_, dx); lob = max(5, round(a * 1.9)); g = 1 + .16 * np.abs(np.sin(hk * lob / 2 + k)) - .08; d = np.hypot(dx, dy_) / g; q = (d < 1) & al
        z = (neer(q) | np.roll(q, 1, 1)) & ~q & vol; o = b.copy()
        for i, j in ((0, 2), (1, 3), (2, 3), (3, 4)): b[z & (o == C[i])] = C[j]
        l_ = -dx * .40 - dy_ * .78 + .36 * np.sqrt(np.clip(1 - d * d, 0, 1)) + .08 * np.sin(hk * lob + k); tint(b, q, l_, C[:4], (.62, .02, -.52), 3); vol |= q
    x = x0 + h * r.uniform(.5, .8)
    while x < x1 - h * .4:
        X, Y = int(round(x)), int(round(yv(x) - h * r.uniform(.34, .46))); g = ("abc", "bbc", ".b.") if h * druif < 11 else (".ab.", "abbc", "abbc", ".bc.", ".c..")
        for j, s_ in enumerate(g):
            for i, k in enumerate(s_):
                if k != '.' and x0 <= X + i <= x1 and al[Y + j, (X + i) % W]: b[Y + j, (X + i) % W] = dr + 'abc'.index(k)
        x += h * r.uniform(.65, 1.05)


def wijnrij(b, O, hoog, A, B, C, dr, ho, grd, seed, plek, dik=1.15, top=2.0, paal=3.4):
    """een rij wijnranken in de ruimte, van A (dichtbij) naar B (ver weg), punten (x, z) op grondhoogte hoog: palen met twee draden, kromme stammetjes en een smalle bladwand met gaten waar de draden te zien zijn;
    alles krimpt met de afstand"""
    R = np.random.default_rng(seed); A, B = np.array(A, float), np.array(B, float); lg = np.hypot(*(B - A)); pt = lambda s_, y: (lambda q: O.scherm(q[0], hoog + y, q[1]))(A + (B - A) * s_ / lg); sc = lambda s_: O.f / (A + (B - A) * s_ / lg)[1]; al = plek
    s0 = np.arange(0, lg, .25); P0 = [pt(s_, 0) for s_ in s0]; br = [max(.8, .42 * sc(s_)) for s_ in s0]
    str_ = vul([(x - w * .9, y + w * .28) for (x, y), w in zip(P0, br)] + [(x + w * 1.1, y - w * .1) for (x, y), w in zip(P0[::-1], br[::-1])]) & al; b[str_] = grd[0]; b[str_ & ~op(str_)] = grd[1]
    for h_ in (.95, top - .12): q = touw([pt(0, h_), pt(lg * .6, h_)]) & al; b[q] = ho + 3
    for s_ in np.arange(paal * .5, lg, 1.6)[::-1]:                                                                                     # stammetjes
        w = sc(s_); x, y = pt(s_, 0); x1, y1 = pt(s_ + .15 * np.sin(s_ * 5), 1.0); q = touw([(x, y), (x + .1 * w * np.sin(s_ * 3), (y + y1) / 2), (x1, y1)]) & al; b[q] = ho + 3
    gat = lambda s_: np.sin(s_ * 1.13 + seed) + .7 * np.sin(s_ * 2.31 + seed * 2) < -1.05
    for s_ in np.arange(0, lg, .42)[::-1]:                                                                                             # blad: losse plukken van ongelijke maat, samen een wand; licht op de bovenkant
        if gat(s_): continue
        w = sc(s_)
        for h_, k in sorted(((R.uniform(.72, 1.0), 2), (R.uniform(1.15, 1.45), 1), (R.uniform(1.6, 1.95), 0)), key=lambda q: q[0]):
            if k == 2 and R.random() < .35: continue
            q_ = R.uniform(.26, .52) * w; x, y = pt(s_ + R.uniform(-.2, .2), h_); x += R.uniform(-.10, .10) * w; dx, dy = dx_(x) / (q_ * 1.1), (yy - y) / (q_ * .82); g_ = 1 + .16 * np.sin(np.arctan2(dy, dx) * 5 + s_ * 7); m = (np.hypot(dx, dy) < g_) & al; l_ = -dx * .40 - dy * .75 + (.42, 0, -.42)[k] + R.uniform(-.14, .14); tint(b, m, l_, C[:4], (.72, .05, -.62), 2)
        if R.random() < .36 and w > 3.4:                                                                                               # druiven onder het blad
            x, y = pt(s_, R.uniform(.62, .85)); x, y = int(round(x)), int(round(y)); T = ("ab", "bc") if w < 4.6 else ("ab.", "bbc", ".c.")
            for j, r_ in enumerate(T):
                for i, c in enumerate(r_):
                    if c != '.' and 0 <= y + j < H and al[y + j, (x + i) % W]: b[y + j, (x + i) % W] = dr + 'abc'.index(c)
    for s_ in [*np.arange(0, lg * .75, paal)][::-1]:                                                                                         # palen steken boven het blad uit
        w = sc(s_); x, y = pt(s_, 0); y1 = pt(s_, top + .28)[1]; X = int(round(x)); n = 2 if w > 5.2 else 1; bl = np.isin(b, C[:4]) & (yy > y1 + .45 * w) & (yy < pt(s_, .8)[1]) & (s_ > 0)
        for i in range(n): q = (xx == X + i) & (yy >= round(y1)) & (yy <= round(y)) & al & ~bl; b[q] = ho + (1 if i == 0 else 3) if n > 1 else ho + 2


def wijnvallei():
    s = start('wijnvallei', [(0, (250, 214, 148), (98, 44, 108), (16, 16, 58)), (13, (255, 242, 200), (250, 142, 110), (62, 62, 124)), (14, (214, 214, 118), (214, 130, 92), (70, 92, 116)), (50, (196, 206, 98), (196, 108, 82), (56, 80, 110)), (111, (150, 172, 74), (134, 66, 76), (32, 50, 86))],
              [(138, 150, 70), (112, 52, 72), (26, 40, 78)]); b = s.img; YH = 4.; O = Oog(8., YH, 250.)
    k_ = s.k([(46, 38, 56)], [(52, 22, 52)], [(16, 16, 46)])
    oc = kls(s, [(244, 180, 122), (240, 142, 78), (204, 106, 82), (156, 78, 68)], [(253, 172, 109), (238, 116, 74), (202, 86, 77), (142, 58, 70)], [(137, 119, 156), (114, 82, 130), (92, 70, 122), (66, 56, 104)])
    mu = kls(s, [(190, 240, 214), (128, 210, 190), (82, 156, 156), (54, 106, 122)], [(252, 206, 160), (214, 150, 136), (152, 96, 122), (98, 56, 96)], [(136, 164, 206), (92, 122, 176), (62, 86, 144), (40, 54, 106)])
    st = kls(s, [(250, 226, 178), (214, 198, 190), (164, 146, 154)], [(252, 190, 138), (226, 158, 146), (162, 98, 120)], [(134, 138, 180), (116, 124, 174), (74, 80, 134)])
    tc = kls(s, [(244, 180, 122), (204, 106, 82), (156, 78, 68), (104, 52, 60)], [(253, 172, 109), (202, 86, 77), (142, 58, 70), (94, 34, 62)], [(137, 119, 156), (92, 70, 122), (66, 56, 104), (42, 32, 76)])
    ho = kls(s, [(244, 180, 122), (208, 152, 98), (156, 78, 68), (104, 52, 60)], [(253, 172, 109), (206, 116, 84), (142, 58, 70), (94, 34, 62)], [(137, 119, 156), (88, 84, 130), (66, 56, 104), (42, 32, 76)])
    bo = kls(s, [(214, 224, 92), (136, 178, 68), (78, 134, 66), (42, 94, 68), (46, 38, 56)], [(252, 184, 88), (196, 112, 70), (138, 70, 74), (90, 40, 70), (52, 22, 52)], [(102, 144, 128), (62, 104, 112), (40, 74, 96), (26, 50, 80), (16, 16, 46)]); BC = [bo + i for i in range(5)]
    gs = kls(s, [(236, 232, 146), (166, 184, 92), (134, 158, 82)], [(252, 182, 112), (168, 85, 86), (132, 60, 82)], [(98, 126, 138), (47, 68, 108), (34, 53, 95)])
    za = kls(s, [(250, 226, 178), (250, 226, 178), (208, 152, 98)], [(252, 190, 138), (252, 190, 138), (206, 116, 84)], [(134, 138, 180), (134, 138, 180), (88, 84, 130)])
    dr = kls(s, [(206, 140, 226), (142, 74, 184), (84, 40, 122)], [(236, 126, 176), (164, 58, 136), (96, 28, 92)], [(150, 122, 206), (98, 76, 170), (54, 40, 112)])
    wa = kls(s, [(214, 246, 244), (120, 208, 226), (64, 170, 208), (38, 108, 168)], [(255, 220, 170), (236, 150, 140), (178, 88, 128), (106, 48, 110)], [(156, 186, 232), (90, 124, 192), (54, 84, 158), (30, 48, 112)])
    rd = kls(s, [(236, 92, 80), (156, 78, 68)], [(236, 84, 76), (142, 58, 70)], [(150, 68, 114), (66, 56, 104)])
    G = [.72, .52, .36, .22]; D = []; HT = 2.4
    # bovenste terras achter een roodbruine rotsrand
    LA = [(-46, 47), (-24, 47.5), (-15, 51), (-6, 49.5), (3, 52), (12, 53.5), (20, 49.5), (31, 50), (46, 47)]
    D.append(Ding(lambda p: np.maximum(p[1] - HT, veel(p[0], p[2], [*LA, (90, 48), (90, 200), (-90, 200), (-90, 50)]) + .5) * .8, (0, 0, 100), 130, Mat(L, 1), rand=False))
    nw = len(D)
    # huis met pannendak op het terras
    z = 60.; P = Plek(((137 - O.cx) * z / O.f, HT, z), .68); px = z / O.f; w, h, d, rh = 3.8, 2.6, 2.3, 2.5
    def muur(p, n, li):
        q = P.q(p); nx, ny, nz = P.zijde(n); y = q[1]; v = np.full(len(li), -1); voor, zij = nz < -.6, nx > .6; v[voor] = np.where(y < .55, st + 1, np.where(y > h - .55, mu + 2, mu + 1))[voor]; v[zij] = mu + 2; v[voor & (y < .55) & (y > .55 - px)] = st; v[voor & (q[0] < -w + 1.4 * px) & (y > .55)] = mu + 1
        for X in (-2.25, 2.25): r_ = np.maximum(np.abs(q[0] - X) - .62, np.abs(y - 1.45) - .46); v[voor & (r_ < px)] = ho + 3; m = voor & (r_ < 0); v[m] = np.where(q[0] - X + (y - 1.45) < .1, ra, ra + 1)[m]
        m = voor & (np.abs(q[0]) < .72) & (y < 1.95); v[m] = ho; m = voor & (np.abs(q[0]) < .48) & (y < 1.75); v[m] = np.where(q[0] < .14, ho + 2, ho + 3)[m]; m = voor & (np.abs(q[0] + .06) < .2) & (np.abs(y - 1.3) < .2); v[m] = ra
        m = zij & (np.maximum(np.abs(q[2]) - .55, np.abs(y - 1.4) - .42) < px * .95); v[m] = ho + 3; m = zij & (np.maximum(np.abs(q[2]) - .55, np.abs(y - 1.4) - .42) < 0); v[m] = ra + 1; return li, v
    ra = s.k([(186, 238, 240), (90, 172, 204)], [(255, 238, 160), (255, 196, 96)], [(255, 236, 150), (246, 184, 96)])
    D.append(P.ding(lambda q: doos3(q, (0, h / 2, 0), (w, h / 2 + .05, d), .06), 5, Mat(mu, 4, tex=muur), 810, hoog=1.2)); f_, tx = pannendak(P, px, w, h, d, rh, .55, oc, mu + 2); D.append(P.ding(f_, 6, Mat(oc, 4, tex=tx), 811, hoog=h + 1)); D.append(P.ding(lambda q: doos3(q, (0, .12, -d - .45), (1.0, .14, .5), .04), 4, Mat(st, 3, [.7, .4]), 812))
    # trap door de rotsrand, in het verlengde van het pad
    T = Plek((-1.2, 0, 47.0), -.10); nt = 5
    def trede(q): return np.min([doos3(q, (0, HT * (i + 1) / nt / 2, .4 + i * .62 + 2), (1.35, HT * (i + 1) / nt / 2, 2.0), .03) for i in range(nt)], 0) * .9
    def ttx(p, n, li): return li, np.where(n[1] > .6, ho, np.where(T.q(p)[1] % (HT / nt) > HT / nt - .16, ho + 1, ho + 2))
    D.append(T.ding(trede, 6, Mat(st, 3, tex=ttx), 820, hoog=1.)); 
    for x in (-1.62, 1.62): D.append(T.ding(lambda q, x=x: doos3((q[0], q[1] - np.clip(q[2] - .3, 0, 3.2) * HT / 3.4, q[2]), (x, .15, 1.9), (.26, .5, 1.9), .06), 6, Mat(ho, 4, [.7, .45, .3]), 821 + (x > 0), hoog=1.))
    # lage gebogen brug schuin over de rivier: planken dwars op de boog, een zware zijbalk met de boog eronder, palen en leuningen
    pa, pb = O.f * O.eh / (94. - YH), O.f * O.eh / (77. - YH); PA, PB = np.array([(60. - O.cx) * pa / O.f, 0, pa]), np.array([(107. - O.cx) * pb / O.f, 0, pb]); v_ = PB - PA; BL = np.hypot(v_[0], v_[2]) / 2; B = Plek((PA + PB) / 2, np.arctan2(v_[0], v_[2])); bh = 1.25; bg = lambda z: .16 + bh * (1 - (z / BL) ** 2); BW = 1.05
    def dek(q): return np.maximum(np.maximum(np.abs(q[0]) - BW, np.abs(q[1] - bg(q[2])) - .11), np.abs(q[2]) - BL) * .75
    def dtx(p, n, li):
        q = B.q(p); g = (q[2] + BL) / .66; i = np.floor(g).astype(int); pp = p[2] / O.f; R_ = np.random.default_rng(3).random(60)[np.clip(i, 0, 59)]; v = np.where(R_ < .22, ho, np.where(R_ > .80, ho + 2, ho + 1)); v = np.where((g % 1) * .66 < pp * 1.2, ho + 2, v); v = np.where(n[1] < .4, ho + 3, v); return li, v
    D.append(B.ding(dek, BL + 2, Mat(ho, 4, tex=dtx), 830))
    def balk(q, x): return np.maximum(np.maximum(np.abs(q[0] - x) - .12, np.maximum(q[1] - bg(q[2]) - .16, bg(q[2]) - .42 - q[1])), np.abs(q[2]) - BL - .15) * .75
    def leun(q, x): return np.minimum(np.maximum(np.maximum(np.abs(q[0] - x) - .09, np.abs(q[1] - bg(q[2]) - 1.0) - .09), np.abs(q[2]) - BL + .02) * .75, np.min([doos3(q, (x, bg(zz) + .40, zz), (.13, .76, .13), .04) for zz in np.linspace(-BL + .12, BL - .12, 5)], 0))
    btx = lambda p, n, li: (li, np.where(n[1] > .6, ho, np.where(B.zijde(n)[0] > .5, ho + 2, ho + 1)))
    for x in (-BW - .1, BW + .1): D.append(B.ding(lambda q, x=x: balk(q, x), BL + 2, Mat(ho, 4, tex=btx), 831 + (x > 0))); D.append(B.ding(lambda q, x=x: leun(q, x), BL + 2, Mat(ho, 4, tex=btx), 833 + (x > 0)))
    # vaten bij de oever: twee liggend tegen elkaar, een erbovenop, een rechtop
    def vat(c, a, r_, l_, id_, staand=False):
        V = Plek(c, a)
        def as_(q): return (q[1], np.hypot(q[0], q[2])) if staand else (q[2], np.hypot(q[0], q[1]))
        def f(q): t, r0 = as_(q); return np.maximum(r0 - r_ * (1.0 - .20 * (t / l_) ** 2) - .035 * (np.abs(np.abs(t) - l_ * .55) < .11), np.abs(t) - l_) * .8
        def tex(p, n, li):
            q = V.q(p); t, r0 = as_(q); kop = np.abs(t) > l_ - .04; h_ = np.arctan2(q[1] if not staand else q[2], q[0]); v = np.full(len(li), -1); hoep = ~kop & (np.abs(np.abs(t) - l_ * .55) < .13); v[hoep] = np.where(li > .55, st + 1, st + 2)[hoep]; v[kop & (r0 > r_ * .66)] = ho + 1; m = kop & (r0 <= r_ * .66); v[m] = np.where(np.abs((q[0] + 9 * r_) % (.52 * r_) - .1 * r_) < .06, ho + 3, ho + 2)[m]; return li - .10 * (np.sin(h_ * 9) > .8), v
        D.append(V.ding(f, max(r_, l_) * 1.5, Mat(ho, 4, [.72, .48, .30], tex=tex), id_))
    g = O.grond(12, 99); vr = .80
    vat(g + (-.80, vr * .96, .3), .42, vr, 1.0, 840); vat(g + (.80, vr * .96, 0), .42, vr, 1.0, 841); vat(g + (.02, vr * 2.68, .2), .42, vr * .98, 1.0, 842)
    r = reken(O, D, 200.); idn = r['idn']; gnd = (idn == -2) & (yy > 24)
    # rivier: van links achter naar rechtsvoor, met een diepe schaduwrand onder de achterste oever
    oA = np.interp(KOL, [0, 30, 62, 92, 122, 150, 190, 240, 256], [62, 63, 66, 72, 84, 95, 98, 99, 98]) + 1.3 * np.sin(KOL * .11) + .8 * np.sin(KOL * .23 + 1); oB = np.interp(KOL, [0, 30, 62, 92, 122, 150, 190, 240, 256], [77, 80, 86, 96, 109, 116, 119, 119, 119]) + 1.4 * np.sin(KOL * .09 + 2) + .8 * np.sin(KOL * .2)
    A, B_ = np.round(oA)[None], np.round(oB)[None]; riv = gnd | (idn >= 0) & (yy > 58); wt = riv & (yy >= A) & (yy <= B_); sch = gnd & (r['sch'] < .5)
    b[riv & (yy >= A - 2) & (yy < A)] = za + 1; b[riv & (yy == A - 2)] = za; b[wt] = wa + 2; b[wt & (yy < A + 3)] = wa + 3; b[riv & (yy > B_) & (yy <= B_ + 2)] = za + 1; b[riv & (yy == B_ + 3)] = za + 2
    # pad: huis, trap, brug, voorste oever
    yk = [45, 50, 58, 69, 78]; mid = np.interp(yy, yk, [113, 111, 104, 103, 107]); hw = np.interp(yy, yk, [7, 7, 8, 8, 9]); e = np.abs(xx - mid + np.sin(yy * .6)) - hw; pad = gnd & (yy > 43) & (yy < A - 1) & (e < 0); pad2 = gnd & (yy > B_ + 1) & (np.abs(xx - 57 - (yy - 94) * .15 + np.sin(yy * .7)) < 9 + (yy - 92) * .5)
    pad |= pad2; rand = pad & ~(np.roll(pad, 1, 1) & np.roll(pad, -1, 1) & neer(pad)); b[pad] = za + 1; b[rand & (b == za + 1)] = za + 2; zand_(b, pad & ~rand, (za, za + 1, za + 2), 4, 46)
    b[sch & (b == L)] = gs + 2; b[sch & pad] = za + 2; b[sch & wt] = wa + 3
    # verre heuvelrug, bos en de ranken op het terras
    te = (idn == 0) | (yy < 26) & np.isin(idn, (-1, -2)); b[te] = L
    ve = kls(s, [(214, 214, 125), (166, 184, 92), (134, 158, 82)], [(226, 140, 100), (168, 85, 86), (132, 60, 82)], [(78, 104, 134), (47, 68, 108), (34, 53, 95)]); kam = 9 + 2.2 * np.sin(KOL * 2 * np.pi / 256 * 2 + .6) + 1.2 * np.sin(KOL * 2 * np.pi / 256 * 5)
    b[te & (yy > kam[None] + 2) & (yy < 16.5 + 1.0 * np.sin(KOL * 2 * np.pi / 256 * 11)[None])] = ve + 2; r_ = np.random.default_rng(12); x = 0.
    while x < 256: a_ = r_.uniform(4.5, 8.5); kroon(b, x, kam[int(x) % W] + a_ * .55 + r_.uniform(0, 1.5), a_, a_ * .86, [ve, ve + 1, ve + 1, ve + 2, ve + 2], int(x) + 5, 6); x += a_ * 1.35
    ph = lambda x, y: (lambda z_: ((x - O.cx) * z_ / O.f, z_))(O.f * (O.eh - HT) / (y - YH))
    vlucht = lambda x0, y0, y1, vx: (vx + (x0 - vx) * (y1 - YH) / (y0 - YH), y1)
    for j_, (x0, vx, y1) in enumerate(((-94, 118, 19), (-62, 118, 18.5), (-30, 118, 18), (2, 118, 18), (34, 118, 18), (66, 118, 18), (160, 238, 18), (184, 238, 18))): wijnrij(b, O, HT, ph(x0, 32), ph(*vlucht(x0, 32, y1, vx)), BC, dr, ho, (tc + 1, tc + 2), 30 + j_, (te & (r['n'][1] > .5) | (idn < 0) & (yy < 30)) & ((xx < 120) if x0 < 120 else (xx < 206) & (xx > 150)), top=1.7)
    wand = (idn == 0) & (r['n'][1] < .5); rotsband(b, r, wand, (tc, tc + 1, tc + 2, tc + 3), (gs, bo + 1, bo + 2), gs + 2, 26, 1.8, 2.8)
    zet(b, r, D, k_, kies=list(range(1, len(D))))
    rl = b[56:72, 112:120]; rl[rl == k_] = ho + 3
    vrij = gnd & (b == L)
    for j, (x0, y0, x1, y1) in enumerate(((-34, 54, 14, 46.5), (-20, 58.5, 44, 47), (26, 58.5, 74, 47), (66, 57, 92, 48))): g0, g1 = O.grond(x0, y0), O.grond(x1, y1); wijnrij(b, O, 0, (g0[0], g0[2]), (g1[0], g1[2]), BC, dr, ho, (tc + 1, tc + 2), 60 + j, ((idn == -2) | (idn == 0) & (yy > 30)) & (xx < 100), top=1.7, paal=2.8)
    # keien, struiken en gras
    for x, y, a_ in ((120, 53, 4.6), (150, 51, 5), (226, 53, 5), (240, 62, 4.6)): struik(b, x, y, a_, BC, gs + 2, gnd)
    vrij = gnd & (b == L) & (schijf(FOE, 6) > 1)
    for j, (x, y, h_) in enumerate(((172, 50, 3), (178, 52, 3), (186, 50, 3), (240, 78, 5), (233, 86, 5), (128, 84, 3), (238, 90, 5), (36, 100, 5), (62, 103, 5), (222, 90, 5))): b[(ell(x + 1, y + .5, h_ * .8, 1.4) < 1) & vrij] = gs + 2; graspol(b, x, y, h_, (bo, bo + 1, bo + 2), 0, vrij, j)
    polletjes(b, ((205, 50), (134, 49), (92, 57), (240, 70), (48, 98)), gs + 1, vrij & (b == L))
    # golflijntjes die met de stroom mee oplichten
    gf = kls(s, [(170, 228, 238), (104, 194, 220), (76, 178, 212)], [(252, 194, 154), (212, 122, 132), (188, 98, 130)], [(130, 164, 218), (76, 108, 178), (60, 90, 164)]); s.kring(gf, 3, 28); mid_ = lambda x, f: oA[x] + 4 + (oB[x] - oA[x] - 6) * f
    for k, (x, f, w_) in enumerate(((34, .2, 3), (45, .55, 4), (58, .25, 3), (66, .7, 4), (72, .4, 3), (38, .85, 3), (52, .9, 3), (118, .3, 3), (126, .6, 5), (138, .3, 4), (120, .85, 3), (150, .55, 5), (166, .3, 5), (140, .8, 5), (190, .5, 6), (214, .4, 6), (232, .7, 5), (176, .8, 5))):
        X = np.arange(x - w_, x + w_ + 1); Y = np.minimum(np.round([mid_(q % W, f) for q in X]).astype(int), H - 1); q = b[Y, X % W] == wa + 2; b[Y[q], X[q] % W] = gf + k % 3
    # strijdplekken: gras op de rode aarde van het dal, met lage plukjes in groepjes en een enkel steentje
    gv = s.k([(214, 214, 125)], [(226, 140, 100)], [(78, 104, 134)])
    for p_, sd in ((FOE, 15), (ME, 18)):
        m, al = plaat(b, p_, (gs, gv, gs + 1), (tc, tc + 1, tc + 2, tc + 3), gs + 2, sd, 9, .05, (BC[:3], 4.2)); m2 = m & (b == gv)
        for dx, dy, w_ in ((-36, -2, 6), (-27, 1, 4), (-18, 6, 6), (12, -8, 6), (21, -7, 4), (34, 3, 6), (10, 8, 5)) if p_ is FOE else ((-26, -8, 6), (-16, -6, 4), (22, -9, 6), (32, -6, 4), (0, -11, 4)):
            X = np.arange(-w_, w_ + 1); Y = np.round(p_[1] + dy + 1.3 * np.cos(X / w_ * 1.5)).astype(int); b[Y, p_[0] + dx + X] = gs + 1; b[Y - 1, p_[0] + dx + X[1:-1].mean().astype(int) + X] = gs
        for j, (dx, dy) in enumerate(((-48, 2), (46, -2), (-6, -9), (28, 9)) if p_ is FOE else ((-44, -6), (48, -7))): graspol(b, p_[0] + dx, p_[1] + dy, 3, (gs + 1, gs + 1, gs + 2), 0, m, j)
        kiezels(b, [(p_[0] + a_, p_[1] + c, n) for a_, c, n in (((-30, 5, 3), (30, -4, 3), (2, 3, 2)) if p_ is FOE else ((-40, -7, 3), (10, -7, 3)))], (tc, tc + 1), m)
    WC = ([rd, rd, rd + 1], [st, st, st + 1], [oc, oc + 1, oc + 2])
    b[(ell(224, 28, 15, 1.2) < 1) & np.isin(b, (L,))] = gs + 2
    rl = s.img[14:19, 152] if s.img is not None else b[14:19, 152]; rl[np.isin(rl, (mu, mu + 1, mu + 2))] = k_
    hemel(s, None, (184, 8, 4.4), (56, 6, 4.4)); basis = {0: b, 1: s.anders[1], 2: s.anders[2]}
    B_ = {t: [wasgoed(i.copy(), f, 209, 237, 15, 29, k_, WC, ho) for f in range(8)] for t, i in basis.items()}; s.img = B_[0][0]; s.anders = {t: B_[t][0] for t in (1, 2)}; s.film((208, 8, 32, 24), B_, 11)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 3. Chocolago: herfstbos dat in het meer spiegelt, met kano's, een steiger en huisjes met rieten dak
def riethuis(O, D, X, Z, q, a, C, deur, id_, y0=0.):
    """stenen huisje met een dik, rond rieten dak in lagen. C = (steen 4, riet 4, hout 4, raam 2, omtrek); q = maat"""
    st, ri, ho, ra, k_ = C; P = Plek((X, y0, Z), a); w, h, d = 2.1 * q, 1.7 * q, 1.5 * q; dh = 1.75 * q; px = Z / O.f
    def muur(p, n, li):
        Q = P.q(p); nx, ny, nz = P.zijde(n); y = Q[1]; v = np.full(len(li), -1); voor, zij = nz < -.6, nx > .6; u = np.where(voor, Q[0], Q[2] + 5); rij = np.floor(y / (.50 * q)); f = y / (.50 * q) - rij; vk = (u / (.95 * q) + .5 * (rij % 2) + .23 * np.sin(rij * 5 + id_)) % 1
        naad = (f * .5 * q < px * .9) & (np.sin(u * 3 / q + rij * 2) > -.4) | (vk * .95 * q < px * .9); b_ = np.where(voor, st, st + 2); v[voor | zij] = (b_ + np.where(naad, 1 + voor, np.where((f > .62) & voor, 0, voor * (vk > .55)))) [voor | zij]
        for x_ in (-1.35 * q, 1.35 * q):
            r_ = np.maximum(np.abs(Q[0] - x_) - .36 * q, np.abs(y - .92 * q) - .30 * q); v[voor & (r_ < px)] = ho + 3; m = voor & (r_ < 0); v[m] = np.where(Q[0] - x_ + y - .92 * q < 0, ra, ra + 1)[m]
        m = voor & (np.abs(Q[0]) < .58 * q) & (y < 1.36 * q); v[m] = ho + 1; m = voor & (np.abs(Q[0]) < .38 * q) & (y < 1.20 * q); v[m] = np.where(Q[0] < .10 * q, deur, deur + 1)[m]; return li, v
    D.append(P.ding(lambda Q: doos3(Q, (0, h / 2, 0), (w, h / 2 + .1, d), .14 * q), 3.2 * q, Mat(st, 4, tex=muur), 400 + id_, hoog=h / 2))
    def dak(Q):
        x, y, z = Q[0], Q[1] - h + .28 * q, Q[2]; t = np.clip(y / dh, 0, 1); laag = t * 3 % 1; uit = .50 * q - .86 * q * t ** 1.7 + .13 * q * (1 - laag) * (t < .97); kr = .05 * q * np.sin(x / q * 7 + np.floor(t * 3) * 2); return doos3((x, y + kr * (laag < .3), z), (0, dh / 2, 0), (w + uit, dh / 2, d + uit), .22 * q) * .72
    def dtx(p, n, li):
        Q = P.q(p); nx, ny, nz = P.zijde(n); y = Q[1] - h + .28 * q; u = np.where(np.abs(nx) > .7, Q[2], Q[0]); t = np.clip(y / dh, 0, 1); laag = (t * 3 + .10 * np.sin(u / q * 9 + 1)) % 1; hal = np.sin(u / q * 12 + 2.2 * np.sin(np.floor(t * 3) * 2 + u / q)); k = np.where(laag < .22, 2, np.where(laag < .60, 1, 0)); k = np.where((hal > .78) & (k == 0), 1, k); k = np.where(ny > .8, 0, k); k = np.where((Q[0] > .55 * w) & (k < 2), k + 1, k); k = np.where(nx > .55, np.minimum(k + 1, 3), k); k = np.where(ny < -.3, 3, k); return li, ri + k
    D.append(P.ding(dak, 3.8 * q, Mat(ri, 4, tex=dtx), 500 + id_, hoog=h + dh / 2)); D.append(P.ding(lambda Q: doos3(Q, (0, .08 * q, -d - .25 * q), (.62 * q, .10 * q, .30 * q), .04), 3 * q, Mat(st, 4, [.7, .5, .3]), 600 + id_))
    return P


def kano(O, x, y, a, L_, ho, id_, q=1.):
    """uitgeholde kano: opgetrokken punten, een dikke rand, een donkere binnenkant en twee bankjes. (x, y) = midden op de waterlijn, L_ = halve lengte"""
    P = Plek(O.grond(x, y), a); W_ = .95 * q
    def f(Q):
        u = np.clip(np.abs(Q[0]) / L_, 0, 1); boven = (.62 + .85 * u ** 3.2) * q; onder_ = (-.35 + .75 * u ** 3) * q; br = W_ * np.sqrt(np.clip(1 - u ** 2.4, 0, 1)); v = np.clip((boven - Q[1]) / (boven - onder_), 0, 1); half = br * np.sqrt(np.clip(1 - v ** 2.4, 0, 1)) + .02
        romp = np.maximum(np.maximum(np.abs(Q[2]) - half, Q[1] - boven), np.abs(Q[0]) - L_); hol = np.maximum(np.maximum(np.abs(Q[2]) - half + .20 * q, -(Q[1] - onder_ - .22 * q)), np.abs(Q[0]) - L_ * .86); bank = np.min([doos3(Q, (s_ * L_ * .38, .36 * q, 0), (.20 * q, .07 * q, br * .92), .03) for s_ in (-1, 1)], 0) if 0 else 9.
        return np.maximum(romp, -hol) * .55
    def tex(p, n, li):
        Q = P.q(p); u = np.clip(np.abs(Q[0]) / L_, 0, 1); boven = (.62 + .85 * u ** 3.2) * q; br = W_ * np.sqrt(np.clip(1 - u ** 2.4, 0, 1)); rand = (n[1] > .55) & (Q[1] > boven - .16 * q); binnen = (Q[2] * P.zijde(n)[2] < 0) & ~rand; v = np.full(len(li), -1); v[rand] = ho; v[binnen] = ho + 3; naad = ~rand & ~binnen & (np.abs(Q[1] - boven + .42 * q) < p[2] / O.f * .5); v[naad] = ho + 2; return li, v
    uit = [P.ding(f, L_ + 1.2, Mat(ho, 4, [.80, .50, .30], tex=tex), 850 + id_)]
    for s_ in (-.42, .36): br = W_ * np.sqrt(1 - abs(s_) ** 2.4); uit.append(P.ding(lambda Q, s_=s_, br=br: doos3(Q, (s_ * L_, .50 * q, 0), (.24 * q, .07 * q, br * .90), .03), L_, Mat(ho, 4, [.6, .4, .2]), 850 + id_, rand=False))
    return uit


def meren():
    s = start('meren', [(0, (170, 204, 232), (110, 60, 130), (12, 14, 54)), (12, (232, 236, 226), (255, 156, 104), (44, 54, 114)), (13, (222, 202, 124), (226, 142, 84), (72, 84, 118)), (50, (212, 196, 112), (206, 118, 76), (58, 70, 110)), (111, (176, 162, 84), (146, 76, 72), (32, 42, 84))],
              [(156, 140, 74), (124, 62, 70), (28, 34, 76)]); b = s.img; YH = 2.; O = Oog(8., YH, 250.)
    k_ = s.k([(60, 30, 44)], [(54, 20, 50)], [(16, 14, 46)])
    he = kls(s, [(255, 186, 94), (238, 134, 66), (208, 92, 58), (150, 66, 56), (60, 30, 44)], [(255, 178, 84), (232, 98, 62), (178, 52, 64), (128, 44, 66), (54, 20, 50)], [(150, 104, 136), (108, 68, 120), (74, 46, 100), (56, 40, 90), (16, 14, 46)]); HE = [he + i for i in range(5)]
    st = kls(s, [(238, 232, 232), (198, 190, 206), (154, 146, 174), (106, 98, 136)], [(255, 216, 186), (222, 158, 158), (164, 106, 134), (106, 64, 106)], [(160, 168, 212), (116, 122, 176), (78, 84, 138), (48, 52, 102)])
    ri = kls(s, [(248, 230, 150), (228, 202, 114), (172, 142, 74), (124, 86, 58)], [(255, 208, 130), (238, 162, 96), (164, 86, 74), (112, 54, 66)], [(126, 134, 168), (92, 102, 144), (52, 58, 108), (36, 38, 82)])
    ho = kls(s, [(244, 184, 124), (206, 134, 86), (150, 66, 56), (96, 48, 50)], [(255, 180, 112), (216, 114, 78), (128, 44, 66), (86, 32, 56)], [(136, 122, 160), (98, 84, 132), (56, 40, 90), (38, 28, 72)])
    ra = s.k([(170, 230, 238), (78, 150, 186)], [(255, 240, 160), (255, 196, 96)], [(255, 236, 150), (246, 184, 96)])
    gs = kls(s, [(248, 230, 150), (194, 176, 92), (172, 142, 74)], [(255, 208, 130), (184, 98, 74), (164, 86, 74)], [(126, 134, 168), (50, 60, 104), (52, 58, 108)])
    za = kls(s, [(250, 220, 184), (234, 196, 156), (200, 152, 116)], [(255, 204, 152), (240, 158, 120), (190, 104, 98)], [(134, 132, 172), (106, 104, 152), (76, 74, 124)])
    wa = kls(s, [(220, 242, 250), (134, 196, 232), (86, 162, 214), (44, 100, 164)], [(255, 214, 170), (228, 142, 142), (170, 84, 130), (96, 46, 112)], [(156, 184, 234), (92, 122, 192), (54, 82, 160), (28, 44, 112)])
    sp = s.k([(176, 122, 128), (112, 96, 138)], [(196, 90, 104), (128, 54, 102)], [(72, 66, 138), (44, 50, 120)])
    rd = kls(s, [(232, 82, 72), (170, 44, 62)], [(236, 78, 72), (160, 36, 64)], [(150, 64, 112), (92, 38, 88)])
    gn = kls(s, [(150, 168, 72), (102, 128, 62), (62, 84, 58)], [(214, 144, 74), (150, 86, 68), (92, 48, 66)], [(76, 104, 126), (48, 70, 106), (30, 44, 82)])
    G = [.72, .52, .36, .22]; D = []; WC = (st, ri, ho, ra, k_)
    g = O.grond(134, 42); riethuis(O, D, g[0], g[2], 1.72, .40, WC, gn, 1); g = O.grond(22, 43); riethuis(O, D, g[0], g[2], 1.72, .40, WC, rd, 2)
    # kraam met een gestreept zeil, manden met fruit op de toonbank
    K = Plek(O.grond(225, 47), .42); px = K.c[2] / O.f; kw, kd, kh = 1.55, .95, 2.3
    D.append(K.ding(lambda q: doos3(q, (0, .52, -.15), (kw, .54, kd - .15), .05), 4, Mat(ho, 4, tex=lambda p, n, li: (lambda q, z: (li, np.where(n[1] > .6, ho, np.where(z[2] < -.6, np.where((q[1] > .84), ri, np.where(q[1] % .36 < .09, ho + 2, ho + 1)), ho + 2))))(K.q(p), K.zijde(n))), 860, hoog=1.))
    for x, z in ((-kw, -kd), (kw, -kd), (kw, kd), (-kw, kd)): D.append(K.ding(lambda q, x=x, z=z: doos3(q, (x, kh / 2, z), (.11, kh / 2, .11), .03), 4, Mat(ho, 4, [.7, .45, .3]), 861 + (x > 0) * 2 + (z > 0), hoog=1.))
    ZV = [(-kd - .50, kh - .30), (-kd - .50, kh - .55), (kd + .30, kh - .55), (kd + .30, kh - .30), (.35, kh + .95), (-.10, kh + .95)]
    def zeil(p, n, li):
        q = K.q(p); nx, ny, nz = K.zijde(n); u = np.where(np.abs(nx) > .55, q[2] + .2, q[0]); str_ = np.floor((u + 9) / .56) % 2 == 0; donker = (nx > .5) | (nz > .3); v = np.where(str_, np.where(donker, rd + 1, rd), np.where(donker, st + 1, st)); schulp = q[1] < kh - .34 - .10 * np.cos((u + 9) / .56 * 2 * np.pi); v = np.where(schulp & (np.abs(nz) + np.abs(nx) > .5) & (ny < .3), np.where(str_, rd + 1, st + 1), v); return li, v
    D.append(K.ding(lambda q: np.maximum(veel(q[2], q[1], ZV), np.abs(q[0]) - kw - .34 + .42 * np.clip(q[1] - kh + .3, 0, 2)) * .8, 4.4, Mat(st, 3, tex=zeil), 866, hoog=kh))
    for x, kl in ((-.72, he + 2), (.60, ri)): D.append(K.ding(lambda q, x=x: ei3((q[0], q[1], q[2]), (x, 1.18, -.62), (.50, .30, .34)), 3, Mat(kl, 3, [.66, .42], tex=lambda p, n, li, kl=kl: (li, np.where(li > .5, kl, np.where(kl == ri, ri + 1, he + 3)))), 867 + (x > 0), hoog=1.2))
    # steiger van de verre oever het meer in
    zb = lambda y: O.f * O.eh / (y - YH); z0, z1 = zb(76.), zb(50.5); SL = (z1 - z0) / 2; S = Plek(((67 - O.cx) * (z0 + z1) / 2 / O.f, 0, (z0 + z1) / 2), -.06); SH = .50
    def stex(p, n, li): q = S.q(p); gg = (q[2] + SL) / .72; i = np.clip(np.floor(gg).astype(int), 0, 59); R = np.random.default_rng(8).random(60)[i]; v = np.where(R < .3, ho, ho + 1); v = np.where((gg % 1) * .72 < p[2] / O.f / .24 * .34, ho + 2, v); v = np.where(np.abs(q[0]) > .90, ho + 2, v); v = np.where(n[1] < .5, np.where(q[2] < -SL + .1, ho + 2, ho + 3), v); return li, v
    D.append(S.ding(lambda q: doos3(q, (0, SH, 0), (1.02, .15, SL), .03), SL + 2, Mat(ho, 4, tex=stex), 870)); 
    for x in (-.84, .84):
        for z in (-SL + .25, -SL * .3, SL * .3): D.append(S.ding(lambda q, x=x, z=z: staaf3(q, (x, -.5, z), (x, .42, z), .15), SL + 2, Mat(ho, 4, [.7, .45, .3]), 871, werp=False))
    vast = len(D); D += kano(O, 38, 60, .10, 2.1, ho, 1, .86); KN = kano(O, 96, 89, -.20, 1.75, ho, 2, .88)
    # keien
    for i, (x, y, a_, e) in enumerate(((104, 50, 10, 7), (237, 60, 9, 6), (112, 53, 6, 4))): D.append(steen(O, x, y, a_, e, Mat(st, 4, [.84, .62, .42]), i + 6, 900 + i))
    r = reken(O, D, 200.); idn = r['idn']; gnd = (idn == -2) | (idn == -1); sch = (idn == -2) & (r['sch'] < .5) & (yy > 24)
    oA = np.interp(KOL, [0, 40, 80, 99, 107, 113, 124, 150, 200, 256], [52, 50, 52, 55, 63, 76, 86, 93, 97, 97]) + .9 * np.sin(KOL * .12) + .5 * np.sin(KOL * .27); A = np.round(oA)[None]; wt = gnd & (yy >= A)
    vf = np.hypot(dx_(182) / 34, (yy - 41.5) / 4.6) / (1 + .05 * np.sin(np.arctan2((yy - 41.5) / 4.6, dx_(182) / 34) * 3)); w2 = gnd & (vf < 1); o2 = gnd & (vf < 1.16) & ~w2
    # pad langs het water
    pad = gnd & (np.abs(yy - (47.6 - .035 * np.abs(xx - 90) + .8 * np.sin(xx * .13))) < 1.7) & (xx > 26) & (xx < 214) & (yy < A - 1); b[pad] = za + 1; b[pad & ~op(pad)] = gs + 1
    b[sch & ~wt] = gs + 2; b[sch & wt] = wa + 3
    b[o2] = za + 1; b[o2 & ~op(vf < 1.16)] = gs + 1; b[w2] = wa + 2; b[w2 & ~neer(w2, 1)] = wa + 3; [b.__setitem__((y_, slice(x_ - 3, x_ + 4)), wa + 1) for x_, y_ in ((172, 41), (186, 43), (199, 41))]
    # herfstbos in drie lagen
    b[(yy > 11) & (yy < 24 + 1.4 * np.sin(KOL * 2 * np.pi / 256 * 9)[None]) & gnd] = he + 4; R = np.random.default_rng(21)
    for y_, a0, a1, C, st_ in ((12, 6.5, 8.5, [he + 2, he + 2, he + 3, he + 3, he + 3], 1.25), (18, 7.5, 9.5, [he + 1, he + 2, he + 3, he + 3, he + 4], 1.35)):
        x = 0.
        while x < 250: a_ = R.uniform(a0, a1); kroon(b, x, y_ + R.uniform(-2.5, 2), a_, a_ * .88, C, int(x * 7) + 1, 6); x += a_ * st_
    bomenrij(b, [(x, v, a_, i + 40) for i, (x, v, a_) in enumerate(((52, 29, 9.5), (6, 28, 9), (92, 28, 8.6), (112, 30, 9.2), (166, 29, 9.4), (184, 28, 8), (240, 30, 9.2), (204, 31, 10.4), (73, 32, 8.4)))], HE, (ho + 2, ho + 3, k_), gs + 2, gnd & (yy > 24), 7)
    zet(b, r, D, k_)
    # weerspiegeling van oever, bos en huizen, met trillende randen
    o = b.copy(); licht = np.isin(o, [he, he + 1, ri, ri + 1, st, za + 1, ho])
    for x in (*range(101), *range(248, 256)):
        a_ = int(A[0, x])
        for j in range(6, 27):
            y = a_ + j; X = (x + int(round(1.3 * np.sin(y * 1.15)))) % W; Y = a_ - 1 - int(j * 2.1)
            if y < H and wt[y, x] and Y > 0 and np.isin(o[Y, X], [he, he + 1, he + 2, he + 3, he + 4, ri, ri + 1, ri + 2, st, st + 1, rd]) and (j < 14 or y % 2 == 0 and np.sin(x * .15 + y * 2.3) + .5 * np.sin(x * .37 + y) > (j - 17) * .16): b[y, x] = sp if licht[Y, X] or o[Y, X] == he + 2 else sp + 1
    b[wt & (b == L)] = wa + 2; b[wt & (yy < A + 3)] = wa + 3; q = gnd & (yy < A) & (yy >= A - 1); b[q] = za + 1; b[gnd & (yy == A - 2) & ~pad] = gs
    # gras op de oever
    vrij = gnd & (b == L) & (yy < A - 3) & (schijf(FOE, 6) > 1)
    for j, (x, y, h_) in enumerate(((64, 41, 5), (71, 42, 3), (96, 44, 3), (156, 51, 3), (170, 52, 3), (177, 53, 3), (184, 51, 3), (110, 60, 3), (118, 78, 3), (234, 80, 5), (228, 87, 5), (239, 88, 5), (196, 90, 3), (188, 91, 3))): b[(ell(x + 1, y + .5, h_ * .8, 1.4) < 1) & vrij] = gs + 2; graspol(b, x, y, h_, (gs, gs + 1, gs + 2), 0, vrij, j)
    polletjes(b, ((62, 36), (196, 36), (130, 53), (214, 53), (150, 34)), gs + 1, vrij & (b == L))
    # golflijntjes
    gf = kls(s, [(176, 220, 244), (118, 184, 226), (98, 170, 218)], [(248, 180, 152), (208, 116, 140), (184, 96, 134)], [(128, 158, 220), (76, 106, 180), (62, 90, 168)]); s.kring(gf, 3, 30)
    for k, (x, y, w_) in enumerate(((16, 84, 3), (30, 90, 4), (52, 86, 4), (44, 95, 3), (70, 92, 4), (62, 80, 3), (92, 96, 4), (84, 88, 2), (120, 96, 4), (134, 101, 5), (152, 105, 5), (172, 103, 5), (190, 108, 6), (214, 104, 5), (232, 109, 6), (240, 102, 4), (204, 110, 5), (112, 101, 3))):
        for a_, d_, n_ in ((0, 0, w_), (w_ + 2, 2, w_ - 1)): X = np.arange(x + a_ - n_, x + a_ + n_ + 1); Y = min(y + d_, H - 1); q = b[Y, X % W] == wa + 2; b[Y, X[q] % W] = gf + (k + d_) % 3
    # strijdplekken: okergroen gras op chocoladebruine aarde, met een paar gevallen bladeren
    gv = s.k([(228, 202, 114)], [(238, 162, 96)], [(92, 102, 144)])
    for p_, sd in ((FOE, 23), (ME, 28)):
        m, al = plaat(b, p_, (gs, gv, gs + 1), (ho, ho + 1, ho + 2, ho + 3), gs + 2 if p_ is FOE else wa + 3, sd, 9, .05, ((gs, gs + 1, gs + 2), 4.4), (128, 143, 162, 183, 201, 219) if p_ is FOE else ())
        for dx, dy, w_ in ((-38, 0, 6), (-28, -4, 4), (-14, 7, 6), (10, -8, 6), (19, -6, 4), (36, 4, 6), (14, 6, 5)) if p_ is FOE else ((-28, -8, 6), (-16, -6, 4), (20, -9, 6), (31, -6, 4), (0, -11, 4)):
            X = np.arange(-w_, w_ + 1); Y = np.round(p_[1] + dy + 1.3 * np.cos(X / w_ * 1.5)).astype(int); b[Y, p_[0] + dx + X] = gs + 1; b[Y - 1, p_[0] + dx + X] = gs
        for j, (dx, dy) in enumerate(((-47, -1), (44, -3), (30, -7), (-22, 2), (-2, 9)) if p_ is FOE else ((-38, -6), (10, -9), (40, -6))):
            for u, v, c_ in ((0, 0, he + 2), (1, 0, he + 1), (2, 0, he + 2), (1, -1, he + 1), (3, 1, he + 3), (0, 1, gs + 1), (1, 1, gs + 1), (2, 1, gs + 1)): X = (p_[0] + dx + (u if j % 2 else 2 - u)) % W; b[p_[1] + dy + v, X] = c_
    hemel(s, None, (84, 6, 7.4), (152, 5, 4.4)); basis = {0: b, 1: s.anders[1], 2: s.anders[2]}
    # de kano dobbert aan de oever, met een kringetje dat uitloopt; riet wiegt
    r2 = reken(O, KN, 200.); kb = np.full((H, W), -1); zet(kb, r2, KN, k_); km = kb >= 0; kv = np.nonzero(km.any(1))[0][-1]; kx = np.nonzero(km.any(0))[0]; x0, x1 = kx[0], kx[-1]
    def riet(i, x, y, h, f, seed):
        R = np.random.default_rng(seed); q = (ell(x + 1.5, y + .4, h * .55, 1.6) < 1) & (np.isin(i, (wa + 2, sp, sp + 1, gf, gf + 1, gf + 2))); i[q] = wa + 3; zw = 1.6 * np.sin(2 * np.pi * f / 8 + seed)
        for j, u in enumerate((-1, 1, -.7, .72, -.42, .40, -.15, .14)):
            l_ = h * R.uniform(.70, 1.) * (1 - .30 * abs(u)); n_ = int(l_ * 3); aar = j in (4, 5, 7)
            for a_ in range(n_ + 1):
                g_ = a_ / n_; X = int(round(x + u * h * .26 + u * h * .24 * g_ ** 1.5 + zw * (h / 20) * g_ * g_ * 1.3)); Y = int(round(y - 2.2 * u * u - l_ * g_)); i[Y, X % W] = gn if g_ > .45 and u < .2 else gn + 1 if g_ > .16 else gn + 2
                if g_ < .5: i[Y, (X + 1) % W] = gn + 2
                if aar and .72 < g_ < .97: i[Y, X % W] = ho + 2; i[Y, (X + 1) % W] = ho + 3
    def stand(o, f):
        i = o.copy(); w = 2 * np.pi * f / 8; dy = int(round(.9 * np.sin(w))); g_ = int(round(1.2 * np.sin(w))); nat = (wa + 2, gf, gf + 1, gf + 2, sp, sp + 1)
        q = (np.abs(dx_((x0 + x1) / 2 + 2)) < (x1 - x0) / 2 + 1 - (yy - kv) * 1.5) & (yy > kv - 4) & (yy <= kv + 3) & np.isin(i, nat); i[q] = wa + 3
        M = np.roll(km, dy, 0); i[M] = np.roll(kb, dy, 0)[M]
        for x in range(x0 + 1, x1):
            y = np.nonzero(km[:, x])[0][-1] + 1; i[y, x] = wa if np.sin((x + 2 * g_) * .42) > -.35 else wa + 1
        riet(i, 12, 82, 19, f, 3); riet(i, 22, 92, 15, f, 5); return i
    B_ = {t: [stand(i, f) for f in range(8)] for t, i in basis.items()}; s.img = B_[0][0]; s.anders = {t: B_[t][0] for t in (1, 2)}
    for v_ in ((80, 72, 48, 24), (0, 56, 32, 40)): v = (xx >= v_[0]) & (xx < v_[0] + v_[2]) & (yy >= v_[1]) & (yy < v_[1] + v_[3]); s.film(v_, {t: [np.where(v, i, B_[t][0]) for i in B_[t]] for t in basis}, 13)
    if '-v' in sys.argv: print('kano', x0, x1, np.nonzero(km.any(1))[0][0], kv)
    s.paletten = PALET.get(s.naam); return s


# ================================================================ 4. Copa Cabaña: een dorp op boomkruinen, met plankenbruggen hoog boven het donkere woud
def kruinrand(b, x, y, a, e, dik, C, seed, r0=(3.5, 7.5), plek=None, achter=True):
    """zijkant van een kruin als eiland: hangende bladlobben van ongelijke maat in drie lagen, naar onderen steeds donkerder. C = vijf tinten"""
    r = np.random.default_rng(seed); al = np.ones((H, W), bool) if plek is None else plek
    for laag, (dy, kl, k_) in enumerate(((dik, (C[3], C[3], C[4], C[4]), .90), (dik * .50, (C[2], C[3], C[3], C[4]), .97), (dik * .04, (C[0], C[1], C[2], C[2]), 1.0))):
        L_ = []; h = -.10 * np.pi
        while h < 1.10 * np.pi: q = r.uniform(*r0) * (1. if laag < 2 else .85); L_.append((h, q, r.uniform(-1.2, 1.2))); h += q * 1.45 / np.hypot(np.sin(h) * a, np.cos(h) * e).clip(4)
        for i in r.permutation(len(L_)):
            h, q, dd = L_[i]; X, Y = x + np.cos(h) * a * k_, y + np.sin(h) * e * k_ + dy + dd; dx, dy_ = dx_(X) / q, (yy - Y) / (q * .80); hk = np.arctan2(dy_, dx); lob = max(4, round(q * 1.3)); d = np.hypot(dx, dy_) / (1 + .12 * np.abs(np.sin(hk * lob / 2 + i)) - .05); m = (d < 1) & al
            z = neer(m) & ~m & al & np.isin(b, C[:4]); o = b.copy()
            for u, v in ((0, 2), (1, 2), (2, 3), (3, 4)): b[z & (o == C[u])] = C[v]
            l_ = -dx * .40 - dy_ * .74 + .36 * np.sqrt(np.clip(1 - d * d, 0, 1)) - .20 * np.cos(h); tint(b, m, l_, kl, (.72, .02, -.50), 5)


def kruintop(b, x, y, a, e, C, seed, n, plek=None, rust=False):
    """bovenkant van een kruin: rustig vlak, met rondom een krans van bladtrossen van ongelijke maat; achteraan klein, opzij en vooraan groter, elk met een lichte kop en een schaduwkant op het vlak"""
    f = schijf((x, y, a, e)); m = f < 1; b[m] = C[1]; r = np.random.default_rng(seed); L_ = []; h = -np.pi
    while h < np.pi - .05:
        q = r.choice([.7, 1., 1.4, 1.9], p=[.25, .30, .27, .18]) * (3.5 + 1.5 * np.sin(h)) * (a / 62) ** .5; L_.append((h, q, r.uniform(-.05, .05))); h += q * r.uniform(1.35, 2.3) / np.hypot(np.sin(h) * a, np.cos(h) * e * 1.6).clip(4)
    # zacht schaduwvlak rechts achter in de kruin, licht links: brede vlekken met een bladrand, geen losse krullen
    hk = np.arctan2((yy - y) / e, dx_(x) / a); g_ = f + .05 * np.sin(hk * 9 + seed) + .035 * np.sin(hk * 23 + seed * 3); b[m & (g_ > .84) & (dx_(x) / a * .7 + (yy - y) / e * .7 > .42)] = C[2]
    for h, q, d_ in sorted(L_, key=lambda i: np.sin(i[0])):
        rr = .97 + d_ - .05 * (np.sin(h) > 0); X, Y = x + np.cos(h) * a * rr, y + np.sin(h) * e * rr - q * .10; dx, dy = dx_(X) / (q * 1.15), (yy - Y) / (q * .74); an = np.arctan2(dy, dx); lob = max(4, round(q * 1.4)); g = 1 + .20 * np.abs(np.sin(an * lob / 2 + h * 5)) - .10; k = np.hypot(dx, dy) < g
        s_ = (neer(k) | np.roll(k, 1, 1)) & ~k & np.isin(b, C[:2]); b[s_] = C[2]; d = np.clip(np.hypot(dx, dy) / g, 0, 1); l_ = -dx * .42 - dy * .74 + .36 * np.sqrt(1 - d * d) - .16 * np.cos(h); tint(b, k, l_, C[:3], (.62, -.10), 6)
    return m


def hangbrug(b, P0, P1, bocht, zak, rol, w0, w1, n, ho, k_, seed=0, palen=4.2):
    """touwbrug van P0 (ver) naar P1 (dichtbij) op het scherm: loopt in een bocht, hangt door en kantelt; losse planken in perspectief, twee touwen met hangers en palen aan de uiteinden. w = halve breedte"""
    R = np.random.default_rng(seed); z0, z1 = 1 / w0, 1 / w1
    def mid(t): w = 1 / (z0 + (z1 - z0) * t); return w, (w - w0) / (w1 - w0)
    def punt(t, kant, h):
        w, u = mid(t); x = P0[0] + (P1[0] - P0[0]) * u + bocht * np.sin(np.pi * u) + 1.0 * np.sin(2 * np.pi * u) ; y = P0[1] + (P1[1] - P0[1]) * u + zak * max(np.sin(np.pi * u), 0) ** 1.2; d = .012; u0, u1 = max(u - d, 0), min(u + d, 1); X = lambda v: P0[0] + (P1[0] - P0[0]) * v + bocht * np.sin(np.pi * v) + 1.0 * np.sin(2 * np.pi * v); hel = (X(u1) - X(u0)) / ((P1[1] - P0[1]) * (u1 - u0))
        return x + kant * w, y - kant * w * hel * .30 + kant * w * rol * np.sin(2 * np.pi * u) - (0 if 0 < u < 1 else -kant * w * hel * .30) - h * w
    al = np.zeros((H, W), bool); T = np.linspace(0, 1, n + 1); vlk = []
    for i in range(n):
        g = .16 * R.uniform(.6, 1.5); a, z = T[i], T[i + 1] - g / n; sl, sr = R.uniform(.94, 1.06, 2); q = vul([punt(a, -sl, 0), punt(a, sr, 0), punt(z, sr, 0), punt(z, -sl, 0)]); dik = max(1, round(mid(z)[0] * .12)); on = np.zeros((H, W), bool); xs = q.any(0); ys = H - 1 - q[::-1].argmax(0)
        for k in range(1, dik + 1): on[np.minimum(ys + k, H - 1)[xs], KOL[xs]] = True
        vlk.append((q, on, R.choice([0, 1, 1, 1, 2], p=[.18, .3, .2, .14, .18]))); al |= q | on
    b[(neer(al) | op(al) | np.roll(al, 1, 1) | np.roll(al, -1, 1)) & ~al] = k_
    for q, on, c in vlk: b[on] = ho + 3; b[q] = ho + c; kop = q & ~neer(q); b[kop & (c > 0)] = ho + c - 1 if c > 1 else ho; X = np.nonzero(q.any(0))[0]; re = q & (xx >= X[-1] - max(1, len(X) // 7)); b[re] = ho + min(c + 1, 3)
    for kant in (-1, 1):
        S_ = np.linspace(0, 1, 60); top = lambda t: 1.15 - .50 * np.sin(np.pi * t); lijn_ = touw([punt(t, kant * 1.34, top(t)) for t in S_]); b[neer(lijn_) & ~lijn_] = k_; b[lijn_] = ho
        for t in np.linspace(0, 1, 9)[1:-1]: q = touw([punt(t, kant * 1.34, top(t)), punt(t, kant * 1.0, 0)]) & ~lijn_; b[q] = ho + 1
        for t in (1, 0) if kant else ():
            x, y = punt(t, kant * 1.34, 0); w = mid(t)[0]; r_ = max(1.0, w * .15); y1 = y - 1.45 * w; q = (xx >= round(x - r_)) & (xx <= round(x + r_)) & (yy >= round(y1)) & (yy <= round(y + .25 * w)); b[(neer(q) | op(q) | np.roll(q, 1, 1) | np.roll(q, -1, 1)) & ~q] = k_; b[q] = ho + 1; b[q & (xx == round(x + r_))] = ho + 3; b[q & ~neer(q)] = ho


def paalhut(O, D, X, Z, q, a, K, id_, soort):
    """hut op palen: vlonder met hek en trap, plankenwanden, dik rieten dak. K = (hout 4, dak 4, raam 2, deur 2, steen 2, rood 2, omtrek); soort 'center' heeft een puntgevel met bal en luifel"""
    ho, dk, ra, de, st, rd, k_ = K; P = Plek((X, 0, Z), a); w, h, d = 2.0 * q, 1.5 * q, 1.35 * q; vl = (.95 if soort == 'center' else .55) * q; dh = 1.55 * q; px = Z / O.f; vw, vd = w + .55 * q, d + .55 * q
    for x in (-vw + .25 * q, -vw * .36, vw * .36, vw - .25 * q):
        for z in (-vd + .25 * q, vd - .25 * q): D.append(P.ding(lambda Q, x=x, z=z: staaf3(Q, (x, -.1, z), (x, vl, z), .17 * q), 4 * q, Mat(ho, 4, [.72, .48, .28]), 1000 + id_ * 40 + int(x * 3 + 20), rand=abs(z) > 0 and z < 0))
    D.append(P.ding(lambda Q: doos3(Q, (0, vl, 0), (vw, .15 * q, vd), .04), 4.4 * q, Mat(ho, 4, tex=lambda p, n, li: (li, np.where(n[1] > .6, ho, np.where(P.zijde(n)[2] < -.5, ho + 1, ho + 2)))), 1100 + id_, hoog=vl))
    def muur(p, n, li):
        Q = P.q(p); nx, ny, nz = P.zijde(n); y = Q[1] - vl; v = np.full(len(li), -1); voor, zij = nz < -.6, nx > .6; f = y / (.36 * q) % 1; v[voor] = np.where(f < px / (.36 * q), ho + 2, ho + 1)[voor]; v[zij] = np.where(f < px / (.36 * q), ho + 3, ho + 2)[zij]
        for x_ in (-1.32 * q, 1.32 * q):
            r_ = np.maximum(np.abs(Q[0] - x_) - .34 * q, np.abs(y - .82 * q) - .27 * q); v[voor & (r_ < px)] = ho + 3; m = voor & (r_ < 0); v[m] = np.where(Q[0] - x_ + y - .82 * q < 0, ra, ra + 1)[m]
        if soort != 'center': m = voor & (np.abs(Q[0]) < .52 * q) & (y < 1.24 * q); v[m] = ho; m = voor & (np.abs(Q[0]) < .35 * q) & (y < 1.1 * q); v[m] = np.where(Q[0] < .1 * q, de, de + 1)[m]
        m = zij & (np.maximum(np.abs(Q[2]) - .4 * q, np.abs(y - .82 * q) - .27 * q) < 0); v[m] = ra + 1; return li, v
    D.append(P.ding(lambda Q: doos3(Q, (0, vl + h / 2, 0), (w, h / 2 + .1, d), .05), 3.2 * q, Mat(ho, 4, tex=muur), 1200 + id_, hoog=vl + h / 2))
    # hek: links en rechts van de trap en langs de zijkant
    def hek(Q):
        y = Q[1] - vl; uit = []
        for x0, x1 in ((-vw, -.72 * q), (.72 * q, vw)):
            uit.append(doos3((Q[0], y, Q[2]), ((x0 + x1) / 2, .72 * q, -vd + .06), ((x1 - x0) / 2, .075 * q, .08 * q), .02))
            for x in np.linspace(x0 + .08 * q, x1 - .08 * q, 4): uit.append(doos3((Q[0], y, Q[2]), (x, .38 * q, -vd + .06), (.085 * q, .40 * q, .07 * q), .02))
        uit.append(doos3((Q[0], y, Q[2]), (vw - .06, .72 * q, 0), (.08 * q, .075 * q, vd), .02))
        for z in np.linspace(-vd + .1, vd - .1, 5): uit.append(doos3((Q[0], y, Q[2]), (vw - .06, .38 * q, z), (.07 * q, .40 * q, .085 * q), .02))
        return np.min(uit, 0)
    if soort == 'center': D.append(P.ding(hek, 4.4 * q, Mat(ho, 4, tex=lambda p, n, li: (li, np.where((P.zijde(n)[0] > .6) , ho + 1, ho))), 1300 + id_, hoog=vl))
    nt = 4
    if soort == 'center': D.append(P.ding(lambda Q: np.min([doos3(Q, (0, vl * (i + .5) / nt, -vd - .30 * q * (nt - i) + .1 * q), (.64 * q, .09 * q, .19 * q), .02) for i in range(nt)], 0), 5 * q, Mat(ho, 4, tex=lambda p, n, li: (li, np.where(n[1] > .6, ho, ho + 2))), 1400 + id_))
    H0 = vl + h
    def dak(Q):
        x, y, z = Q[0], Q[1] - H0 + .26 * q, Q[2]; t = np.clip(y / dh, 0, 1); laag = t * 4 % 1; uit = .46 * q - (d + .30 * q) * t ** 1.25; ux = .42 * q - .55 * q * t ** 1.6; b_ = .11 * q * (1 - laag) * (t < .97); kr = .05 * q * np.sin(x / q * 7 + np.floor(t * 4) * 2); return doos3((x, y + kr * (laag < .3), z), (0, dh / 2, 0), (w + ux + b_, dh / 2, d + uit + b_), .16 * q) * .62
    def dtx(p, n, li):
        Q = P.q(p); nx, ny, nz = P.zijde(n); y = Q[1] - H0 + .26 * q; u = np.where(np.abs(nx) > .75, Q[2], Q[0]); t = np.clip(y / dh, 0, 1); laag = (t * 4 + .12 * np.sin(u / q * 9 + 1)) % 1; hal = np.sin(u / q * 12 + 2.2 * np.sin(np.floor(t * 4) * 2 + u / q)); k = np.where(laag < .24, 2, np.where(laag < .62, 1, 0)); k = np.where((hal > .74) & (k == 0), 1, k); k = np.where((nx > .6), np.minimum(k + 1, 3), k); k = np.where(ny < -.3, 3, k); return li, dk + k
    D.append(P.ding(dak, 4 * q, Mat(dk, 4, tex=dtx), 1500 + id_, hoog=H0 + dh / 2)); D.append(P.ding(lambda Q: staaf3(Q, (-w - .1 * q, H0 + dh * .87, 0), (w + .1 * q, H0 + dh * .87, 0), .20 * q), 5 * q, Mat(dk, 4, [.66, .44, .28], tex=lambda p, n, li: (li - .3 * (P.q(p)[0] / q % .8 < .10), np.full(len(li), -1))), 1550 + id_, hoog=H0))
    if soort == 'center':
        gv = .92 * q; zg = -d - .32 * q; GV = [(-gv, vl), (gv, vl), (gv, H0 + .10 * q), (0, H0 + 1.0 * q), (-gv, H0 + .10 * q)]
        def gt(p, n, li):
            Q = P.q(p); nx, ny, nz = P.zijde(n); y = Q[1] - vl; voor = nz < -.6; v = np.where(voor, ho + 1, ho + 2); m = voor & (np.abs(Q[0]) < .66 * q) & (y < 1.12 * q); v[m] = st; m = voor & (np.abs(Q[0]) < .50 * q) & (y < .98 * q); v[m] = np.where(((Q[0] + y) / q + 9) % .62 < .2, ra, ra + 1)[m]
            c = np.hypot(Q[0], y - 1.98 * q) / q; m = voor & (c < .37); v[m] = k_; m = voor & (c < .37 - px / q); v[m] = np.where(y > 2.02 * q, rd, st)[m]; m = voor & (c < .10); v[m] = st; return li, v
        D.append(P.ding(lambda Q: np.maximum(veel(Q[0], Q[1], GV), np.abs(Q[2] - zg / 2) + zg / 2), 5 * q, Mat(ho, 4, tex=gt), 1600 + id_, hoog=vl))
        KP = [(-gv - .30 * q, H0 - .16 * q), (-gv - .30 * q, H0 + .10 * q), (0, H0 + 1.28 * q), (gv + .30 * q, H0 + .10 * q), (gv + .30 * q, H0 - .16 * q), (0, H0 + 1.0 * q)]
        D.append(P.ding(lambda Q: np.maximum(veel(Q[0], Q[1], KP), np.abs(Q[2] - (zg - .22 * q) / 2) + (zg - .22 * q) / 2) * .9, 5.5 * q, Mat(dk, 4, tex=lambda p, n, li: (lambda Q, z_: (li, np.where(z_[2] < -.6, dk + 2, np.where(z_[0] < 0, np.where(Q[2] / q % .5 < .12, dk + 1, dk), np.where(Q[2] / q % .5 < .12, dk + 3, dk + 2)))))(P.q(p), P.zijde(n))), 1650 + id_, hoog=H0))
        D.append(P.ding(lambda Q: np.maximum(veel(Q[2], Q[1] - vl, [(zg - .62 * q, 1.12 * q), (zg - .62 * q, 1.24 * q), (zg, 1.56 * q), (zg, 1.12 * q)]), np.abs(Q[0]) - .84 * q), 5 * q, Mat(st, 2, tex=lambda p, n, li: (li, np.where((P.q(p)[0] / q + 9.12) % .48 < .24, rd, st) + (n[1] < .2))), 1700 + id_, hoog=vl + 1.3 * q))
    return P


def boshuis(O, D, X, Z, q, a, K, id_):
    """huisje met een groot schilddak van houten spanen, witte wanden op een bakstenen voet en een ronde groene deur"""
    ho, st, rd, ra, gn, k_ = K; P = Plek((X, 0, Z), a); w, h, d = 1.9 * q, 1.15 * q, 1.4 * q; dh = 1.75 * q; px = Z / O.f; ov = .42 * q
    def muur(p, n, li):
        Q = P.q(p); nx, ny, nz = P.zijde(n); y = Q[1]; voor, zij = nz < -.6, nx > .6; v = np.where(voor, np.where(y < .36 * q, rd, st), np.where(y < .36 * q, rd + 1, st + 1))
        for x_ in (-1.2 * q, 1.2 * q):
            r_ = np.maximum(np.abs(Q[0] - x_) - .33 * q, np.abs(y - .72 * q) - .24 * q); v[voor & (r_ < px)] = ho + 2; m = voor & (r_ < 0); v[m] = np.where(Q[0] - x_ + y - .72 * q < 0, ra, ra + 1)[m]
        bg = np.hypot(Q[0], np.maximum(y - .62 * q, 0)); m = voor & (bg < .56 * q); v[m] = st + 1; m = voor & (bg < .40 * q); v[m] = np.where(Q[0] < .08 * q, gn, gn + 1)[m]; return li, v
    D.append(P.ding(lambda Q: doos3(Q, (0, h / 2, 0), (w, h / 2 + .1, d), .05), 3 * q, Mat(st, 2, tex=muur), 1800 + id_, hoog=h / 2))
    VZ = [(-d - ov, h - .16 * q), (-d - ov, h), (-.16 * q, h + dh), (.16 * q, h + dh), (d + ov, h), (d + ov, h - .16 * q)]; VX = [(-w - ov, h - .16 * q), (-w - ov, h), (-w + .75 * q, h + dh), (w - .75 * q, h + dh), (w + ov, h), (w + ov, h - .16 * q)]
    def dtx(p, n, li):
        Q = P.q(p); nx, ny, nz = P.zijde(n); y = Q[1] - h; zij = nx > np.abs(nz); u = np.where(np.abs(nx) > np.abs(nz), Q[2], Q[0]); rij = y / (.40 * q) + .06 * np.sin(u / q * 5); i = np.floor(rij); f = rij - i; vk = (u / (.52 * q) + .5 * (i % 2) + .2 * np.sin(i * 3)) % 1; T = np.random.default_rng(id_ + 5).random((12, 40))[np.clip(i, 0, 11).astype(int), np.clip(np.floor(u / (.52 * q) + .5 * (i % 2)) + 20, 0, 39).astype(int)]
        k = np.where(zij, 2, np.where(T > .76, 0, 1)); k = np.where((f < .22) | (vk * .52 * q < px * .8) & (T < .6), k + 1, k); k = np.where(ny > .9, 0, k); k = np.where(ny < .1, 3, k); return li, ho + np.minimum(k, 3)
    D.append(P.ding(lambda Q: np.maximum(veel(Q[2], Q[1], VZ), veel(Q[0], Q[1], VX)) * .9, 3.6 * q, Mat(ho, 4, tex=dtx), 1850 + id_, hoog=h + dh / 2)); return P


def loopbrug(O, D, van, naar, br, ho, id_, zak=.5):
    """plankenbrug tussen twee kruinen: planken dwars, een donkere balk aan weerskanten, licht doorgezakt. van, naar = schermplekken"""
    A, B = O.grond(*van), O.grond(*naar); M = (A + B) / 2; v = B - A; L_ = np.hypot(v[0], v[2]) / 2; P = Plek(M, np.arctan2(v[0], v[2])); y0 = lambda Q: .24 + zak * (Q[2] / L_) ** 2
    def tex(p, n, li):
        Q = P.q(p); g = (Q[2] + L_) / .62; i = np.clip(np.floor(g).astype(int), 0, 99); R = np.random.default_rng(id_ + 2).random(100)[i]; dw = np.abs(v[2]) > np.abs(v[0]); pp = p[2] / O.f / (.30 if dw else 1.); c = np.where(R < .28, ho, np.where(R > .85, ho + 2, ho + 1)); c = np.where((g % 1) * .62 < np.minimum(pp * (.36 if dw else 1.), .30), ho + 2 + (R > .5), c); c = np.where(np.abs(Q[0]) > br - .16, ho + 2, c); c = np.where(n[1] < .5, ho + 3, c); return li, c
    D.append(P.ding(lambda Q: np.maximum(np.maximum(np.abs(Q[0]) - br, np.abs(Q[1] - y0(Q)) - .17), np.abs(Q[2]) - L_) * .8, L_ + 1.5, Mat(ho, 4, tex=tex), 1900 + id_)); return P


def oerwouddorp():
    s = start('oerwouddorp', [(0, (150, 214, 206), (104, 54, 120), (10, 16, 52)), (14, (222, 244, 208), (255, 154, 116), (40, 70, 118)), (15, (96, 164, 140), (170, 86, 104), (28, 58, 98)), (34, (50, 112, 98), (112, 56, 92), (18, 42, 78)), (70, (30, 78, 78), (74, 38, 78), (12, 28, 62)), (111, (20, 56, 64), (50, 26, 64), (8, 18, 48))],
              [(18, 48, 58), (44, 22, 58), (6, 14, 42)]); b = s.img; O = Oog(8., 0., 250.)
    k_ = s.k([(26, 34, 54)], [(46, 18, 50)], [(8, 12, 38)])
    di = kls(s, [(58, 122, 102), (36, 94, 98), (22, 60, 68)], [(124, 62, 92), (94, 47, 85), (52, 26, 64)], [(26, 54, 90), (20, 46, 84), (10, 22, 52)])
    te = kls(s, [(196, 234, 148), (108, 206, 148), (62, 156, 134), (36, 94, 98), (26, 34, 54)], [(255, 214, 122), (226, 148, 104), (168, 92, 100), (94, 47, 85), (46, 18, 50)], [(134, 196, 164), (68, 136, 160), (44, 94, 134), (20, 46, 84), (8, 12, 38)]); TE = [te + i for i in range(5)]
    li_ = kls(s, [(196, 234, 148), (126, 180, 84), (74, 136, 72), (40, 94, 70)], [(255, 214, 122), (218, 138, 78), (164, 84, 68), (104, 46, 68)], [(134, 196, 164), (84, 138, 118), (50, 94, 104), (30, 58, 84)]); LI_ = [li_, li_ + 1, li_ + 2, li_ + 3, te + 4]
    go = kls(s, [(255, 240, 146), (236, 196, 78), (188, 136, 56), (108, 64, 54)], [(255, 226, 130), (250, 166, 78), (196, 100, 64), (104, 44, 61)], [(176, 172, 166), (126, 124, 146), (84, 82, 120), (45, 40, 82)]); GO = [go, go + 1, go + 2, go + 3, te + 4]
    ho = kls(s, [(246, 200, 136), (212, 146, 92), (158, 96, 68), (108, 64, 54)], [(255, 198, 122), (226, 130, 82), (158, 74, 70), (104, 44, 61)], [(146, 132, 164), (104, 92, 138), (70, 60, 108), (45, 40, 82)])
    ra = s.k([(188, 244, 246), (92, 180, 220)], [(255, 244, 166), (255, 200, 100)], [(255, 240, 158), (252, 192, 98)]); st = kls(s, [(255, 250, 236), (208, 204, 214)], [(255, 230, 196), (226, 164, 156)], [(178, 188, 226), (116, 126, 178)]); rd = kls(s, [(236, 90, 76), (168, 50, 66)], [(238, 82, 74), (156, 38, 64)], [(152, 66, 112), (92, 38, 86)])
    D = []; KC = (ho, li_, ra, ra, st, rd, k_); KH = (ho, go, ra, te + 1, st, rd, k_); KB = (ho, st, rd, ra, li_ + 1, k_)
    g = O.grond(129, 40); paalhut(O, D, g[0], g[2], 1.62, .38, KC, 0, 'center'); g = O.grond(222, 35); paalhut(O, D, g[0], g[2], 1.36, .80, KH, 1, 'hut'); g = O.grond(20, 57); boshuis(O, D, g[0], g[2], 1.62, .40, KB, 0)
    n0 = len(D); loopbrug(O, D, (94, 43), (48, 56), 1.1, ho, 0, .4); loopbrug(O, D, (160, 40), (194, 37), 1.1, ho, 1, .4)
    r = reken(O, D, 400.); idn = r['idn']
    # het woud diep beneden: bol na bol, naar voren groter, bijna in dezelfde tint
    # losse boomkruinen van trossen, in groepen van ongelijke maat; tussen de groepen hangt nevel, naar achteren lichter en kleiner
    mi = kls(s, [(134, 186, 160), (92, 152, 134)], [(196, 112, 112), (158, 82, 102)], [(48, 82, 122), (36, 66, 106)])
    R = np.random.default_rng(6); b[yy > 12.5 + 1.2 * np.sin(KOL * 2 * np.pi / 256 * 7)[None] + .8 * np.sin(KOL * 2 * np.pi / 256 * 17)[None]] = mi; b[yy > 24] = mi + 1; b[yy > 38] = di + 1; b[yy > 54] = di + 2
    RIJ = ((13, 5, 1.45, (mi, mi, mi + 1, mi + 1, mi + 1)), (20, 6.5, 1.6, (mi, mi + 1, mi + 1, di, di)), (29, 9, 1.7, (mi + 1, di, di, di + 1, di + 2)), (42, 12.5, 1.75, (mi + 1, di, di, di + 1, di + 2)), (59, 16, 1.75, (di, di, di + 1, di + 2, k_)), (80, 20, 1.75, (di, di + 1, di + 1, di + 2, k_)), (104, 24, 1.75, (di, di + 1, di + 1, di + 2, k_)))
    for j_, (y, q0, st_, C) in enumerate(RIJ):
        x = R.uniform(-8, 0); L_ = []
        while x < 248: q = q0 * R.choice([.5, .75, 1.05, 1.4], p=[.25, .3, .28, .17]); L_.append((x, y + R.uniform(-.30, .30) * q0 - q * .15, q)); x += q * st_ * R.uniform(.85, 1.15)
        for x, Y, q in sorted(L_, key=lambda i: i[1] + i[2] * .5):
            v = ell(x + q * .12, Y + q * .22, q * 1.02, q * .84) < 1; b[v] = C[4]; kroon(b, x, Y, q, q * .84, C, int(x * 7) + 99 + j_, 5 if q < 7 else 6 if q < 14 else 8)
        if j_ < 4:                                                                                                                     # nevelslierten in de laagtes achter de volgende rij
            for _ in range(5):
                x, w = R.uniform(0, 256), R.uniform(12, 26); q = np.hypot(dx_(x) / w, (yy - y - q0 * .85 - .9 * np.sin(xx * .16 + x)) / (1.0 + .22 * q0)) < 1; b[q] = mi if j_ < 2 else mi + 1
    # slagschaduw van de kruinen op het woud
    ME_ = (64, 116, 66, 15); EI = [((222, 36, 34, 6.5), GO, 9, 7, 11), ((126, 39.5, 37, 8), TE, 8, 3, 13), ((16, 59, 39, 8), LI_, 13, 5, 12)]
    for (x, y, a, e), _, dik, *_r in EI + [((*FOE,), TE, 13, 0, 0)]: q = (ell(x + a * .14, y + dik * 1.9 + 4, a * .98, e * 1.25) < 1) & np.isin(b, (mi, mi + 1, di, di + 1, di + 2, L, k_)) & (yy > y); b[q] = di + 2
    for (x, y, a, e), C, dik, sd, n in EI: kruinrand(b, x, y, a, e, dik, C, sd, (3.2, 6.8)); kruintop(b, x, y, a, e, C, sd, n)
    sch = (idn == -2) & (r['sch'] < .5)
    for (x, y, a, e), C, *_r in EI: q = sch & (ell(x, y, a, e) < 1) & np.isin(b, C[:2]); b[q] = C[2]
    zet(b, r, D, k_, kies=list(range(n0))); zet(b, r, D, k_, kies=list(range(n0, len(D))))
    hangbrug(b, (101, 48), (102, 106), -5, 5, .20, 3.6, 9, 17, ho, k_, 4)
    # strijdplekken: twee kruinen dichtbij
    kruinrand(b, *FOE[:2], FOE[2], FOE[3], 10, TE, 31, (4.5, 9)); kruintop(b, *FOE, TE, 14, 15, None, True); kruinrand(b, *ME_, 8, LI_, 33, (5, 9)); kruintop(b, *ME_, LI_, 18, 14, None, True)
    rl = b[54:57, 194:204]; rl[rl == te] = te + 1
    # struikjes en paarse bloemen van de kaart op de kruinen
    bl = kls(s, [(196, 150, 240)], [(232, 130, 176)], [(140, 120, 204)])
    for x, y, a_, C in ((37, 60, 4, LI_),): struik(b, x, y, a_, C, C[2], ell(x, y, 9, 5) < 1)
    for x, y, c_ in ((126, 62, 3), (228, 63, 3), (222, 72, 3), (40, 105, 3), (92, 107, 3), (22, 110, 3)): b[y, x] = b[y - 1, x - 1] = b[y - 1, x + 1] = b[y - 2, x] = bl; b[y - 1, x] = go; b[y + 1, x] = te + 3; b[y + 1, x + 1] = te + 3
    # meertje op de bodem van het woud
    wa = kls(s, [(56, 132, 140)], [(134, 72, 112)], [(30, 66, 122)]); gf = kls(s, [(128, 206, 200), (76, 154, 158), (62, 138, 146)], [(232, 150, 140), (164, 92, 122), (142, 78, 114)], [(112, 156, 210), (50, 92, 152), (36, 74, 130)]); s.kring(gf, 3, 30)
    vp = (28, 91); h_ = np.arctan2((yy - vp[1]) / 6.5, dx_(vp[0]) / 26); vf = np.hypot(dx_(vp[0]) / 26, (yy - vp[1]) / 6.5) / (1 + .07 * np.sin(h_ * 3 + 1) + .05 * np.sin(h_ * 5)); q = (vf < 1) & np.isin(b, (mi + 1, di, di + 1, di + 2)); b[q] = wa; b[q & ~neer(q)] = di + 2; q2 = (vf < 1.14) & (vf >= 1) & (yy > vp[1]) & np.isin(b, (di + 1, di + 2)); b[q2] = di + 1
    for k, (x, y, w_) in enumerate(((14, 89, 3), (28, 88, 3), (40, 91, 3), (22, 93, 4), (34, 95, 3), (9, 92, 2))): X = np.arange(x - w_, x + w_ + 1); g_ = b[y, X] == wa; b[y, X[g_]] = gf + k % 3
    hemel(s, None, (76, 8, 4.4), (187, 6, 4.4)); basis = {0: b, 1: s.anders[1], 2: s.anders[2]}
    # lianen met bloemen hangen van de dakrand en van de onderkant van de kruinen en wiegen in de wind
    LN = [(8, 76, 9, LI_, 0), (19, 79, 12, LI_, 1), (30, 78, 8, LI_, 2), (40, 75, 10, LI_, 3), (206, 48, 5, GO, 4), (216, 49, 5, GO, 5), (226, 49, 6, GO, 6), (235, 48, 7, GO, 7)]
    def stand(o, f):
        i = o.copy()
        for x, y, len_, C, k in LN:
            w = 2 * np.pi * (f / 8 + k * .13)
            for j in range(len_):
                g_ = j / len_; X = int(round(x + 2.1 * g_ ** 1.5 * np.sin(w - g_ * .9))); Y = y + j; i[Y, X] = C[2] if j % 3 else C[1]
                if j % 3 == 1: i[Y, X + (1 if j % 2 else -1)] = C[1]
                if j == len_ - 1: i[Y, X] = bl; i[Y - 1, X] = bl; i[Y, X + 1] = rd; i[Y - 1, X + 1] = bl; i[Y - 1, X - 1] = C[2]
        return i
    B_ = {t: [stand(i, f) for f in range(8)] for t, i in basis.items()}; s.img = B_[0][0]; s.anders = {t: B_[t][0] for t in (1, 2)}
    for v_ in ((0, 72, 48, 24), (200, 48, 40, 16)): v = (xx >= v_[0]) & (xx < v_[0] + v_[2]) & (yy >= v_[1]) & (yy < v_[1] + v_[3]); s.film(v_, {t: [np.where(v, i, B_[t][0]) for i in B_[t]] for t in basis}, 13)
    s.paletten = PALET.get(s.naam); return s


PALET = {}
PALET['watervalroute'] = [[1, 2, 3, 4, 5, 6, 12, 13, 14, 17, 18, 21, 29, 40], [1, 2, 7, 9, 10, 15, 16, 17, 18, 20, 22, 24, 27, 38], [9, 13, 15, 16, 17, 18, 22, 24, 27, 28, 29, 32, 33, 35], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 22, 24]]
PALET['wijnvallei'] = [[1, 2, 3, 4, 5, 7, 8, 16, 27, 28, 42, 43, 50, 51], [1, 2, 5, 7, 10, 11, 16, 18, 22, 23, 26, 27, 28, 39], [2, 4, 5, 16, 21, 22, 23, 24, 26, 27, 28, 33, 34, 43], [1, 2, 5, 10, 12, 16, 18, 26, 28, 37, 38, 43, 46, 47]]
PALET['oerwouddorp'] = [[1, 2, 3, 4, 5, 6, 7, 11, 17, 18, 19, 20, 28, 29], [1, 2, 4, 6, 14, 15, 16, 17, 19, 26, 28, 29, 30, 35], [1, 3, 4, 5, 6, 7, 11, 12, 13, 26, 30, 31, 32, 33], [1, 11, 12, 13, 17, 18, 19, 20, 22, 23, 24, 25, 26, 27]]
PALET['meren'] = [[1, 2, 3, 4, 5, 7, 8, 11, 12, 13, 14, 33, 42, 43], [1, 7, 8, 9, 10, 13, 14, 16, 18, 19, 20, 22, 25, 35], [1, 5, 11, 12, 13, 15, 16, 18, 22, 25, 27, 28, 29, 30], [1, 5, 15, 16, 18, 29, 30, 31, 32, 35, 36, 37, 38, 39]]
SCENES = [watervalroute, wijnvallei, meren, oerwouddorp]
NAMEN = dict(watervalroute='Yerba Road', wijnvallei='Malbeca', meren='Chocolago', oerwouddorp='Copa Cabaña')
VECHTERS = dict(watervalroute=(('steelix', 'eevee'), ('abra', 'snorlax')), wijnvallei=(('charizard', 'tyranitar'), ('pikachu', 'growlithe')), meren=(('wailord', 'umbreon'), ('togepi', 'lapras')), oerwouddorp=(('charizard', 'snorlax'), ('pikachu', 'eevee')))


def vel():
    """3x: dag, avond, nacht; daaronder dag in het gevechtsscherm met een grote en met een kleine tegenstander, en nacht in het gevechtsscherm"""
    from PIL import Image, ImageDraw, ImageFont
    from finale_poison import gevecht
    hier = os.path.dirname(os.path.abspath(__file__)); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); v = Image.new('RGB', (3 * 728 + 8, len(SCENES) * 716 + 6), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, f in enumerate(SCENES):
        n = f.__name__; b = [Image.open(f'{hier}/beeld/{n}_{t}.png').convert('RGB') for t in ('dag', 'avond', 'nacht')]; (a, p), (c, q) = VECHTERS[n]; d.text((8, i * 716 + 5), f'{NAMEN[n]} ({n}): dag, avond, nacht; daaronder het gevechtsscherm', (240, 240, 240), ft)
        for k, im in enumerate(b + [gevecht(b[0], a, p), gevecht(b[0], c, q), gevecht(b[2], a, p)]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, i * 716 + 30 + k // 3 * 342))
    v.save(f'{hier}/vel_g3_groen.png')


if __name__ == '__main__':
    import bouw
    sys.argv = ['bouw.py', 'g3_groen', *sys.argv[1:]]; bouw.main(); vel()
