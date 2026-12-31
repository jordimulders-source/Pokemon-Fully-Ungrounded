"""Ronde 6, reeks 3, groep oud: Inti Trail (inkapad), Silent Ruins (verlatenruines), Las Ruincas (ruinestad) en Temple of Change (psychictempel).
Alles van steen is driedimensionaal gebouwd en per pixel doorgerekend (camera, licht van linksboven, slagschaduw) en daarna teruggebracht tot vaste tinten;
metselwerk is een laag stenen van ongelijke maat waarvan maar een deel van de voegen te zien is. Gebruik: python3 bouw.py g3_oud [scene]"""
import numpy as np
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../tools/grounded')]
from gevechtsachtergronden import Scene, schijf, heel, wn, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, top, omtrek, WEG
from droom import kls, ell, tint, trossen, plaat, boomkroon, buis2, kei2, sprietjes, wand2, pluis
from gym import Ding, Mat, doos3, ei3, bol3, staaf3, draai3, veel, smin, afstand, schoon, rustig, op


# ================================================================ gereedschap
def start(naam, helling, schaduw):
    s = Scene(naam); s.zacht = True; s.schaduw = schaduw; s.helling = helling; s.img[:] = L; s.deeltjes = WEG; s.banden = [(0, 0, 0)]; return s


SOL = np.array([-.55, .68, -.48]); SOL = SOL / np.linalg.norm(SOL)
KX = (np.arange(W) + 8) % W - 8


class Oog:
    """camera: eh = ooghoogte, yh = beeldlijn van de kim, f = brandpunt, cx = kolom recht vooruit"""
    def __init__(o, eh, yh, f, cx=120.): o.eh, o.yh, o.f, o.cx = eh, yh, f, cx
    def grond(o, sx, sy): z = o.f * o.eh / (sy - o.yh); return np.array([(sx - o.cx) * z / o.f, 0., z])
    def scherm(o, x, y, z): return o.cx + o.f * x / z, o.yh + o.f * (o.eh - y) / z


def reken(oog, dingen, verst=120., sol=SOL):
    """straal door elke pixel; de grond (y = 0) is nummer -2. Geeft nummer, punt, normaal, diepte, licht en slagschaduw"""
    sx = np.tile(KX + .5, H); sy = np.repeat(np.arange(H) + .5, W); ri = np.stack([(sx - oog.cx) / oog.f, -(sy - oog.yh) / oog.f, np.ones(len(sx))]); ri /= np.sqrt((ri ** 2).sum(0)); o = np.array([0, oog.eh, 0.])[:, None]
    tg = np.where(ri[1] < -1e-6, -oog.eh / np.minimum(ri[1], -1e-6), 1e9); grens = np.minimum(tg, verst); t = np.full(len(sx), 6.); act = np.ones(len(sx), bool); raak = np.zeros(len(sx), bool)
    for _ in range(130):
        i = np.nonzero(act)[0]
        if not len(i): break
        d = afstand(dingen, o + ri[:, i] * t[i]); hit = d < .008; raak[i[hit]] = True; t[i] += np.where(hit, 0, d * .85); act[i[hit | (t[i] > grens[i])]] = False
    gr = ~raak & (tg < verst); t = np.where(gr, tg, t); p = o + ri * t; _, idn = afstand(dingen, p, True); idn = np.where(raak, idn, np.where(gr, -2, -1)); n = np.zeros_like(p); n[1, gr] = 1
    for i, q in enumerate(dingen):
        m = idn == i
        if m.any():
            for a in range(3): u = np.zeros((3, 1)); u[a] = .03; n[a, m] = q.f(p[:, m] + u) - q.f(p[:, m] - u)
    n /= np.maximum(np.sqrt((n ** 2).sum(0)), 1e-6); dif = np.clip((n * sol[:, None]).sum(0), 0, 1); sch = np.ones(len(sx)); q0 = p + n * .06; s_ = np.full(len(sx), .05); act = (dif > 0) & (idn != -1); wd = [d for d in dingen if d.werp]
    for _ in range(60):
        i = np.nonzero(act)[0]
        if not len(i): break
        d = afstand(wd, q0[:, i] + sol[:, None] * s_[i]); sch[i] = np.minimum(sch[i], np.clip(16 * d / s_[i] + .05, 0, 1)); s_[i] += np.clip(d, .05, 1.5); act[i[(d < .004) | (s_[i] > 16)]] = False
    ao = np.ones(len(sx))
    for a, w in ((.2, .34), (.6, .30), (1.3, .2)): ao -= w * np.clip(1 - np.minimum(afstand(dingen, p + n * a), (p + n * a)[1] + 9 * gr) / a, 0, 1)
    terug = np.clip((n * np.array([.75, -.25, -.35])[:, None]).sum(0), 0, 1); li = (.26 + .16 * np.clip(n[1], 0, 1) + .10 * terug) * (.35 + .65 * np.clip(ao, 0, 1)) + .60 * dif * np.clip(sch * 1.2 - .1, 0, 1)
    return dict(idn=idn.reshape(H, W), p=p.reshape(3, H, W), n=n.reshape(3, H, W), t=t.reshape(H, W), li=li.reshape(H, W), sch=sch.reshape(H, W))


def zet(b, r, dingen, k_, n=4, kies=None):
    """zet doorgerekende dingen om in vaste tinten met een omtrek van 1 pixel; kies = welke nummers (None = alle)"""
    idn = r['idn']; uit = np.full((H, W), -1)
    for i, d in enumerate(dingen):
        m = idn == i
        if kies is not None and i not in kies or not m.any(): continue
        v, vast = r['li'][m].copy(), np.full(int(m.sum()), -1)
        if d.mat.tex: v, vast = d.mat.tex(r['p'][:, m], r['n'][:, m], v)
        tn = np.zeros(len(v), int)
        for g_ in d.mat.grens: tn += v < g_
        T = np.zeros((H, W), int); T[m] = np.where(vast >= 0, 1000 + vast, d.mat.k + tn); T = schoon(T, m, n); uit[m] = np.where(T >= 1000, T - 1000, T)[m]
    m = uit >= 0; b[m] = uit[m]; gr = np.array([d.groep if d.groep is not None else i for i, d in enumerate(dingen)] + [-1, -1]); rd = np.array([d.rand for d in dingen] + [False, False]); G, R_ = gr[idn], rd[idn]; diep = np.where(idn < 0, 1e9, r['t']); mg = np.isin(idn, kies) if kies is not None else idn >= 0
    rand = np.zeros((H, W), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        rol = lambda a: np.roll(a, (dy, dx), (0, 1)); q = (rol(G) != G) & rol(R_) & rol(mg) & (rol(diep) < diep - .02)
        if dy == 1: q[0] = False
        if dy == -1: q[-1] = False
        q[:, 248 if dx == 1 else 247] = False; rand |= q
    b[rand] = k_; return rand


def metsel(u, v, pu, pv, seed, hoog, lang, zicht=.85, golf=.10, tril=.09):
    """muur van ongelijke stenen: rijen van wisselende hoogte die niet waterpas lopen en stenen van wisselende lengte. Geeft de correctie op het licht: elke steen heeft een lichte
    boven- en linkerrand en een donkere voeg onder en rechts; een deel van de voegen is dichtgelopen. pu, pv = pixelmaat ter plekke langs en dwars"""
    r = np.random.default_rng(seed); n = 60; g = np.r_[-99, np.cumsum(r.uniform(.62, 1.5, n)) * hoog - 2 * hoog]; lg = r.uniform(.75, 1.35, n + 2) * lang; fs = r.random(n + 2) * 7; br = np.cumsum(r.uniform(.5, 1.6, (n + 2, 90)), 1); toon = r.random((n + 2, 90)); weg = r.random((n + 2, 90)); zij = r.random((n + 2, 90))
    w = v + golf * hoog * (np.sin(u / lang * 1.1 + seed) + .6 * np.sin(u / lang * 2.7 + seed * 2)); i = np.clip(np.searchsorted(g, w) - 1, 0, n - 1)
    X = u / lg[i] + 40 + fs[i] + .16 * np.sin(v / hoog * 2.3 + i * 1.7); k = np.zeros(len(u), int); li_, re_ = np.zeros(len(u)), np.zeros(len(u))
    for j in np.unique(i): m = i == j; q = np.clip(np.searchsorted(br[j], X[m]), 1, 88); k[m] = q; li_[m] = (X[m] - br[j][q - 1]) * lg[j]; re_[m] = (br[j][q] - X[m]) * lg[j]
    on, bo = (w - g[i]) / pv, (g[i + 1] - w) / pv; h_px = (g[i + 1] - g[i]) / pv; T = toon[i, k]; uit = np.where(T < .20, -tril, np.where(T > .82, tril, 0)); grote = h_px > 4.2
    uit = np.where((bo < 1.05) & grote & (T > .30), uit + .14, uit); uit = np.where((li_ / pu < 1.05) & grote & (T > .55), uit + .10, uit); uit = np.where((on < 2.1) & (h_px > 6) & (T < .75), uit - .08, uit)
    return np.where((on < 1) & (weg[i, k] < zicht) | (re_ / pu < 1) & (zij[i, k] < zicht), -.26, uit)


def booglengte(u, v, pts):
    """afgelegde weg langs een lijn bij het dichtstbijzijnde punt: zo lopen de stenen van een gebogen muur met de bocht mee"""
    best, uit, tot = np.full(np.shape(u), 1e9), np.zeros(np.shape(u)), 0.
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        ex, ey = bx - ax, by - ay; l_ = np.hypot(ex, ey); t = np.clip(((u - ax) * ex + (v - ay) * ey) / max(l_ * l_, 1e-9), 0, 1); d = np.hypot(u - ax - t * ex, v - ay - t * ey); m = d < best; best = np.where(m, d, best); uit = np.where(m, tot + t * l_, uit); tot += l_
    return uit


def draai(p, c, h):
    """punt in het eigen assenstelsel van een ding dat om c gedraaid staat"""
    x, z = p[0] - c[0], p[2] - c[2]; cs, sn = np.cos(h), np.sin(h); return np.stack([x * cs - z * sn, p[1] - c[1], x * sn + z * cs])


def gevel(q, n_, h):
    """u-richting van het vlak waar je op kijkt: voorkant of zijkant, uit de normaal in het eigen stelsel"""
    cs, sn = np.cos(h), np.sin(h); nx, nz = n_[0] * cs - n_[2] * sn, n_[0] * sn + n_[2] * cs; voor = np.abs(nz) >= np.abs(nx); return np.where(voor, q[0], q[2] + 31.7), nx, nz


def steenmat(oog, st, c, h, seed, hoog, lang, grens, mos=None, zicht=.85, licht=0, n=5):
    """materiaal voor een gemetseld ding op plek c, gedraaid over h. mos = (kleuren licht, midden, donker): groeit op bovenvlakken en hangt in lobben over de rand"""
    def tex(p, nn, li):
        q = draai(p, c, h); u, nx, nz = gevel(q, nn, h); px = p[2] / oog.f; plat = nn[1] > .6; ri = np.stack([p[0], p[1] - oog.eh, p[2]]); schuin = np.clip(np.abs((ri * nn).sum(0)) / np.sqrt((ri ** 2).sum(0)), .12, 1); li = np.where(plat, li, np.maximum(li, licht) - .24 * ((schuin < .5) & (((q[1] + .12 * np.sin(u * 2 + seed)) / hoog) % 1 * hoog < px * 1.05) & (np.sin(u * 3.1 + np.floor(q[1] / hoog) * 2.3 + seed) > -.5)) + metsel(u, q[1], px / schuin, px, seed, hoog, lang, zicht)); vast = np.full(len(li), -1)
        if mos:
            g = np.sin(q[0] * 1.9 + seed) + np.sin(q[2] * 2.3 + q[0] + seed * 2); m = plat & (g > -.5) & (q[1] > .6); vast = np.where(m, np.where(li > .74, mos[0], mos[1]), vast)
        return li, vast
    return Mat(st, n, grens, tex=tex)


def mosrand(b, pts, C, seed=0, diep=3):
    """mos dat van een rand afhangt: pts = (x0, x1, y(x)); een doorlopend kussen met ongelijke lobben, lichte kop, effen buik en een donkere onderrand"""
    x0, x1, y = pts; r = np.random.default_rng(seed); X = np.arange(x0, x1 + 1); h = np.zeros(len(X)); q = x0 - 1.
    while q < x1: w = r.uniform(3.5, 9); d = r.uniform(.3, 1.) * diep; h = np.maximum(h, d * np.sqrt(np.clip(1 - ((X - q - w / 2) / (w * .62)) ** 2, 0, 1))); q += w
    h *= np.clip(np.minimum(X - x0 + .6, x1 - X + .6) / 2.5, 0, 1); kop = np.round(.5 + .5 * np.sin(X * .7 + seed)).astype(int)
    for x, h_, kp in zip(X, h, kop):
        y0 = int(round(y(x))); n = int(round(h_))
        for j in range(-kp, n + 1):
            if 0 <= y0 + j < H: b[y0 + j, x % W] = C[2] if j == n and n > 0 else C[0] if j <= (0 if n < 3 else 1) - (x % 5 == 0) else C[1]


def rondvloer(b, p, m, c, seed, n=11, kern=.60):
    """bovenkant van een strijdplek: een oude ronde vloer, een kring van ongelijke wigvormige platen om een rustig midden. c = (licht, vlak, tweede vlak, voeg)"""
    r = np.random.default_rng(seed); U, V = dx_(p[0]) / p[2], (yy - p[1]) / p[3]; f = np.hypot(U, V); h = np.arctan2(V, U); g = np.sort(np.linspace(-np.pi, np.pi, n + 1)[:-1] + r.uniform(-.17, .17, n)); k = np.searchsorted(g, h) % n; ri = kern + r.uniform(-.045, .045, n)[k]; bn = m & (f < .97); ring = bn & (f > ri)
    b[bn] = c[1]; b[ring & (r.random(n) < .36)[k]] = c[2]; id_ = np.where(ring, k + 1, 0); id_ = np.where(~ring & bn, np.where(U + .25 * np.sin(V * 2.4 + seed) < .10, 0, 50), id_)
    nd = bn & (np.roll(id_, 1, 0) != id_) & np.roll(bn, 1, 0) | bn & (np.roll(id_, 1, 1) != id_) & np.roll(bn, 1, 1); gat = np.sin(h * 5 + seed * 2) + np.sin(h * 11 + f * 5) > 1.15; nd &= ~gat; nd = heel(nd, 5); b[nd] = c[3]; q = np.roll(nd, 1, 0) & bn & ~nd; b[q] = c[0]


def bosvoet(b, bo, y0, struiken, C, stam):
    """onderkant van een bosrand: korte stammen in het donker, lage struiken ervoor en een golvende rand van gras in plaats van een rechte streep"""
    k = np.arange(W); g = np.round(y0 + 1. + 1.1 * np.sin(k * 2 * np.pi / 256 * 9) + .8 * np.sin(k * 2 * np.pi / 256 * 23 + 1)).astype(int)[None]; g = np.maximum(g, y0); b[(yy >= y0) & (yy < g) & (b == L)] = stam
    for x, y, a in struiken: boomkroon(b, x, y, a, C); q = (ell(x + a * .3, y + a * .95, a * .9, 1.3) < 1) & (b == L); b[q] = bo + 2


def hemel(s, dag, avond, nacht):
    """zon en maan, elk moment op een eigen plek en achter het landschap: (x, y, straal) of None. De straal is een heel getal plus .4: dan is de pixelcirkel rond, zonder platte kanten"""
    c = s.k([(255, 255, 246), (255, 246, 210)], [(255, 246, 190), (255, 196, 112)], [(250, 246, 226), (190, 190, 214)]); lucht = s.img.copy(); vr = (lucht == L) & (yy < HOR)
    def teken(p, t):
        i = lucht.copy()
        if p is None: return i
        x, y, r_ = p; d = np.hypot(dx_(x), yy - y)
        if t < 2: i[vr & (d < r_ + 2.4)] = c + 1
        i[vr & (d < r_ + .4)] = c
        if t == 2:
            for a, e, q in ((-2, -1, 1.5), (2, 2, 1.5), (1, -4, 1.1)): i[vr & (d < r_ - .6) & (np.hypot(dx_(x + a), yy - y - e) < q)] = c + 1
        return i
    s.img = teken(dag, 0); s.anders = {1: teken(avond, 1), 2: teken(nacht, 2)}


def loof(b, x, y, a, e, c, seed, n=9, stam=None):
    """een herkenbare losse kroon: een donkere romp met grote en kleine bladtrossen, met donkere kieren ertussen. c = vijf tinten van licht naar donker"""
    r = np.random.default_rng(seed); w_ = 1 + .06 * np.sin(np.arctan2((yy - y) / e, dx_(x) / a) * 9 + seed); b[(ell(x, y, a * 1.10, e * 1.16) / w_ < 1) & np.isin(b, c)] = c[4]; b[(ell(x, y, a * .74, e * .74) / w_) < 1] = c[4]; bol = []
    for _ in range(400):
        if len(bol) >= n: break
        q = a * r.choice([.32, .40, .50, .60], p=[.25, .3, .25, .2]); h, t = r.uniform(0, 2 * np.pi), np.sqrt(r.random()) * .74; u, v = np.cos(h) * t * a, np.sin(h) * t * e
        if all(np.hypot(u - u2, (v - v2) * 1.3) > (q + q2) * .66 for u2, v2, q2 in bol): bol.append((u, v, q))
    bol += [(np.cos(h) * a * .80, np.sin(h) * e * .80, a * r.uniform(.26, .40)) for h in np.linspace(0, 2 * np.pi, 7, endpoint=False) + r.uniform(-.25, .25, 7)]
    for k, (u, v, q) in enumerate(sorted(bol, key=lambda k: k[1] + k[2] * .3)):
        dx, dy = dx_(x + u) / q, (yy - y - v) / (q * .76); g = 1 + .09 * np.sin(np.arctan2(dy, dx) * 5 + k * 2.1 + seed) + .06 * np.sin(np.arctan2(dy, dx) * 11 + k); d = np.hypot(dx, dy) / g; m = d < 1; z = (np.hypot(dx, dy) / g < 1 + 1.5 / q) & ~m & (dx * .5 + dy < .75); oud_ = b.copy()
        for i in range(5): b[z & (oud_ == c[i])] = c[min(i + 2, 4)]
        
        l_ = -dx * .42 - dy * .74 + .5 * np.sqrt(np.clip(1 - d * d, 0, 1)) - .30 * u / a - .48 * v / e + .06 * np.sin(np.arctan2(dy, dx) * 7 + k); t = (l_ < .78).astype(int) + (l_ < .22) + (l_ < -.38); t = np.where((q < 4) & (t == 0), 1, t); b[m] = np.array(c)[t][m]


def plavuis(b, pad, c, seed, y0, mx=(4., 11.), ruim=1.):
    """losse platte stenen in een aarden pad: ongelijke ronde vormen, naar voren toe groter, met aarde ertussen; geen rijen, dus ook geen treden. c = (licht, vlak, onderrand)"""
    r = np.random.default_rng(seed); ligt = []
    for _ in range(4000):
        y = r.uniform(y0, H + 2); t = (y - y0) / (H - y0); a = (mx[0] + (mx[1] - mx[0]) * t) * r.choice([.6, .8, 1., 1.15]); e = a * (.34 + .14 * t); X = np.nonzero(pad[min(int(y), H - 1)])[0]
        if not len(X): continue
        x = r.uniform(X[0], X[-1])
        if any(((x - u) / (a + p + 1.4 * ruim)) ** 2 + ((y - v) / (e + q + 1.2 * ruim)) ** 2 < 1 for u, v, p, q in ligt): continue
        ligt.append((x, y, a, e)); h = np.arctan2((yy - y) / e, dx_(x) / a); g = 1 + .10 * np.sin(h * 3 + r.uniform(0, 6)) + .07 * np.sin(h * 5 + r.uniform(0, 6)); m = (np.hypot(dx_(x) / a, (yy - y) / e) / g < 1) & pad
        if m.sum() < 7: continue
        b[m] = c[1]; b[m & ~np.roll(m, 1, 0)] = c[0]; b[m & ~np.roll(m, -1, 0)] = c[2]; b[m & ~np.roll(m, -1, 1)] = c[2]
        if a > 7 and r.random() < .6: q = m & (np.abs((yy - y) - .5 * dx_(x) * r.choice([-1, 1]) - 1.2 * np.sin(dx_(x) * .9)) < .5) & (dx_(x) > -a * .1); b[q] = c[2]


def richels(b, al, c, seed):
    """brokkelige richels in het donkere deel van een rotsrand, zodat er geen effen driehoek overblijft. c = (licht, vlak)"""
    r = np.random.default_rng(seed); v = al & (b == c[1]); q = v & np.roll(v, 1, 1) & np.roll(v, -1, 1) & np.roll(v, 1, 0) & np.roll(v, -1, 0); P = np.argwhere(q); bezet = np.zeros((H, W), bool)
    for _ in range(300):
        if not len(P): return
        y, x = P[r.integers(len(P))]; n = int(r.integers(3, 7)); X = (np.arange(n) + x) % W; Y = np.clip(y - (np.arange(n) * r.uniform(.1, .45)).round().astype(int), 0, H - 1)
        if q[Y, X].all() and not bezet[max(y - 3, 0):y + 3, max(x - 3, 0):x + n + 2].any(): b[Y, X] = c[0]; bezet[Y, X] = True; b[np.minimum(Y[:2] + 1, H - 1), X[:2]] = c[0]


def begroei(b, pollen, m, vlak, C, steen, seed):
    """een grasplek is geen effen vlak: polletjes en hier en daar een steentje. C = graskleuren, steen = (licht, donker)"""
    r = np.random.default_rng(seed); v = m & (b == vlak)
    for x, y, h in pollen: graspol(b, x, y, h, C, 0, v, x)
    for _ in range(70):
        x, y = int(r.integers(4, 244)), int(r.integers(54, 110))
        if (b[y - 2:y + 3, x - 3:x + 6] == vlak).all() and v[y, x] and r.random() < .5: b[y, x:x + 2] = steen[0]; b[y, x + 2] = steen[1]; b[y + 1, x:x + 3] = C[0]


POL = {3: (("..a..", "b.a.b", ".bbb.", ".ccc."), (".a...", ".b.a.", "bbab.", ".ccb.")),
       5: (("...a....", ".a..a..b", "..b.ab.b", "b.ab.bb.", ".bbabbc.", "..cbcc.."), ("....a...", "b...a.b.", ".b.a.bb.", ".bbab..c", "..babbc.", "..ccbc..")),
       7: ((".....a.....", ".a...ab..b.", "..a..ab.b..", "..ab.ab.b.b", "b..abab.bb.", ".bb.abbabc.", "..bbabbcc..", "...ccbcc..."), ("....a......", ".b..ab...a.", "..b..ab.a..", "b.b..ab.ab.", ".b.ab.bab.c", ".bbabbabbc.", "..cbabbcc..", "...ccbcc..."))}


def graspol(b, x, y, h, C, zw=0., plek=None, seed=0):
    """pol gras uit een getekend stempel: sprieten die uit een voet naar buiten vallen, lichte toppen, donkere voet. C = (licht, basis, donker), zw = hoe ver de toppen opzij buigen"""
    v = POL[3 if h < 4.5 else 5 if h < 6.5 else 7][(int(x) + seed) % 2]; n = len(v)
    for j, q in enumerate(v):
        dx = int(round(zw * ((n - 1 - j) / (n - 1)) ** 1.5)); Y = y - n + 1 + j
        for i, k in enumerate(q):
            X = (x - len(q) // 2 + i + dx) % W
            if k != '.' and 0 <= Y < H and (plek is None or plek[Y, X]): b[Y, X] = C['abc'.index(k)]


def struikje(b, x, y, a, C, sch, plek):
    """bolle struik van een paar leesbare trossen, met een donkere voet en een slagschaduw. C = vier tinten"""
    b[(ell(x + a * .5, y + .2, a * 1.15, max(1.4, a * .24)) < 1) & plek] = sch
    for k, (u, w, p, q, d) in enumerate(((-.50, .34, .52, .44, 1), (.52, .36, .50, .42, 1), (.04, .44, .50, .40, 1), (-.22, .74, .52, .44, 0), (.38, .72, .42, .36, 0))):
        dx, dy = dx_(x + u * a) / (p * a), (yy - y + w * a) / (q * a); d_ = np.hypot(dx, dy); m = (d_ < 1) & (yy <= y); l_ = -dx * .42 - dy * .72 + .55 * np.sqrt(np.clip(1 - d_ * d_, 0, 1)); z = np.roll(m, 1, 0) & ~m & np.isin(b, C[:3]); b[z] = C[3]; tint(b, m, l_, [C[min(i + d, 3)] for i in range(4)], (.78, .22, -.30), 3)


def keienring(b, p, c, seed, dik, n):
    """strijdplek van aangestampte aarde in een ring van ronde keien: elke kei heeft een lichte kop, een flank en een donkere kant. c = vijf tinten steen"""
    r = np.random.default_rng(seed); x, y, a, e = p; n = int(n * .86); w = r.choice([.5, .72, 1., 1.35, 1.75], n); g = np.cumsum(w) / w.sum() * 2 * np.pi; z = np.linspace(0, 2 * np.pi, 720); lg = np.r_[0, np.cumsum(np.hypot(np.diff(np.cos(z) * a), np.diff(np.sin(z) * e)))]; h = np.interp(g * lg[-1] / (2 * np.pi), lg, z) + r.uniform(0, .1); br = lg[-1] / n * .60
    for i in np.argsort(np.sin(h)):
        s_ = np.sin(h[i]); X, Y = x + np.cos(h[i]) * a, y + s_ * e; m_ = w[i] / w.mean(); la = br * m_ * (.62 + .38 * abs(s_)) * (1 if s_ > 0 else .80); ho = (dik * .62 if s_ > 0 else dik * .27) * r.uniform(.8, 1.25) * (.72 + .28 * m_); vm, sf = r.uniform(1.9, 3.4), r.uniform(-.28, .28)
        dy = (yy - Y - (dik * .30 if s_ > 0 else 0)) / ho; dx = dx_(X) / la + sf * dy; d = (np.abs(dx) ** vm + np.abs(dy) ** vm) ** (1 / vm) / (1 + .06 * np.sin(np.arctan2(dy, dx) * 3 + i)); m = d < 1; l_ = -dx * .45 - dy * .62 + .45 * np.sqrt(np.clip(1 - d * d, 0, 1)) - .22 * np.cos(h[i]); tint(b, m, l_, c, (.86, .30, -.22, -.62))


def polletjes(b, plekken, c, plek):
    """textuur van kort gras: groepjes van drie tot vijf kleine v-tjes bij elkaar, met rust ertussen"""
    for k, (x, y) in enumerate(plekken):
        for dx, dy in ((0, 0), (5, 1), (-4, 2), (9, -1), (3, 4))[:3 + k % 3]:
            X, Y = x + dx + (y > 90) * dx // 3, y + dy
            for a, e in ((-1, -1), (0, 0), (1, -1)) if (k + dx) % 2 else ((-1, 0), (0, -1), (1, 0)):
                if Y + e < H and plek[Y + e, (X + a) % W]: b[Y + e, (X + a) % W] = c


PALET = {}
PALET['inkapad'] = [[1, 4, 6, 7, 8, 9, 10, 11, 12, 21, 23, 25, 26, 27], [1, 2, 3, 4, 5, 10, 11, 12, 13, 20, 21, 22, 23, 25], [1, 3, 4, 10, 11, 12, 14, 15, 16, 20, 21, 22, 23, 24], [1, 3, 5, 6, 7, 8, 9, 17, 18, 19, 20, 21, 22, 24]]
PALET['psychictempel'] = [[1, 2, 3, 4, 5, 7, 8, 9, 10, 15, 23, 24, 27, 28], [1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 27], [1, 2, 4, 10, 11, 12, 13, 18, 19, 20, 21, 22, 28, 29], [1, 2, 3, 4, 5, 14, 15, 17, 18, 19, 20, 21, 22, 25]]
PALET['ruinestad'] = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 18, 20, 21, 27], [1, 2, 3, 4, 5, 6, 15, 16, 17, 21, 28, 29, 30, 31], [1, 2, 3, 4, 5, 11, 12, 13, 14, 15, 16, 19, 32, 33], [1, 2, 3, 4, 5, 6, 20, 21, 22, 23, 24, 25, 26, 28]]
PALET['verlatenruines'] = [[1, 2, 3, 4, 5, 6, 9, 10, 14, 15, 17, 18, 33, 34], [7, 12, 13, 14, 17, 18, 19, 20, 25, 26, 27, 28, 29, 30], [1, 3, 4, 7, 8, 9, 10, 11, 12, 14, 15, 16, 23, 24], [1, 2, 3, 4, 5, 6, 7, 12, 13, 21, 22, 23, 24, 32]]


def blokvoet(b, plekken, sch, plek):
    """schaduw op de grond, rechts tegen de voet van losse blokken"""
    for x, y, w, h, *_ in plekken: b[(ell(x + w * .42, y + .3, w * .72, max(1.3, h * .20)) < 1) & plek] = sch


def blokken(oog, st, plekken, grens, seed=0, mos=None, soort=0):
    """losse gevallen steenblokken: (x, y op het scherm, breed, hoog, diep in pixels, draaiing, kanteling)"""
    uit = []
    for i, (sx, sy, w, h, d, a, kn) in enumerate(plekken):
        g = oog.grond(sx, sy); q = g[2] / oog.f; w, h, d = w * q / 2, h * q / 2, d * q / 2
        def f(p, g=g, w=w, h=h, d=d, a=a, kn=kn, i=i):
            if soort:
                x, y, z = draai(p, g, a); x, y, z = x / w, y / h, z / d; y = y / 1.7; hk = np.arctan2(x, z); bobbel = .09 * np.sin(hk * 3 + i) + .06 * np.sin(y * 5 + i * 2 + hk)
                if soort == 1: return (np.sqrt(x * x + (y * 1.02) ** 2 + z * z) - 1 - bobbel) * min(w, h, d) * .75
                v_ = np.array([(.8, .5, -.4), (-.7, .75, -.3), (.1, .55, -.9), (-.3, .9, .4), (.95, .2, -.1), (-1., .1, -.2), (.5, .9, .2), (-.5, .3, -.85), (.6, .1, -.8), (.2, .4, .9), (0, -1, 0)]); v_ = v_ / np.sqrt((v_ ** 2).sum(1))[:, None]; e_ = np.array([.92, .80, .95, .88, 1., .96, .84, .92, 1., .95, .2]) * (1 + .10 * np.sin(np.arange(11) * 2.7 + i * 1.9))
                return (np.maximum(np.max([(q0 * x + q1 * y + q2 * z) - e for (q0, q1, q2), e in zip(v_, e_)], 0), np.sqrt(x * x + y * y + z * z) - 1.06) - .3 * bobbel) * min(w, h, d) * .75
            x, y, z = draai(p, g, a); y = y - h * .92; x, y = x * np.cos(kn) + y * np.sin(kn), y * np.cos(kn) - x * np.sin(kn); return doos3((x + .10 * h * np.sin(y / h * 2 + i), y + .12 * h * np.sin(x / w * 2.4 + i * 2), z), (0, 0, 0), (w, h, d), min(w, h, d) * .34) * .9
        uit.append(Ding(f, g + (0, h, 0), (w * w + h * h + d * d) ** .5 * 1.15, Mat(st, 5, grens), groep=900 + seed * 50 + i))
    return uit


def bos(b, bomen, C, stam=None, grond=None):
    """rij kronen van achter naar voren: (x, y, straal, groot)"""
    for x, y, a, gr in bomen:
        if stam: v = y + a * 1.75; buis2(b, [(x + .5, v), (x, y + a * .4)], [a * .17 + .5, a * .13 + .5], stam, (.55, .0))
        boomkroon(b, x, y, a, C, gr)


# ================================================================ 1. Silent Ruins: door de oude poort zie je de tempel in de nevel liggen
def verlatenruines(vel=False):
    s = start('verlatenruines', [(0, (150, 196, 178), (222, 150, 116), (14, 34, 58)), (30, (206, 230, 190), (252, 204, 140), (44, 84, 104)), (46, (222, 240, 200), (255, 224, 160), (66, 112, 122)),
                                 (47, (134, 180, 98), (186, 148, 82), (34, 74, 82)), (70, (118, 166, 84), (166, 122, 72), (28, 62, 74)), (111, (84, 134, 72), (118, 78, 64), (16, 40, 58))], [(74, 116, 72), (104, 66, 62), (14, 34, 52)])
    b = s.img; O = Oog(6., 14., 250.)
    k_ = s.k([(48, 54, 52)], [(58, 36, 50)], [(8, 16, 32)])
    st = kls(s, [(226, 226, 204), (186, 188, 168), (146, 150, 138), (106, 112, 110), (74, 80, 84)], [(255, 226, 176), (226, 176, 136), (178, 128, 116), (124, 84, 96), (84, 54, 74)], [(150, 184, 190), (108, 142, 156), (74, 104, 124), (46, 70, 94), (28, 44, 68)])
    bo = kls(s, [(116, 178, 96), (66, 134, 84), (38, 98, 76), (24, 66, 62), (16, 44, 48)], [(214, 166, 80), (156, 112, 70), (104, 72, 66), (68, 46, 58), (42, 28, 46)], [(48, 110, 112), (28, 76, 90), (18, 52, 70), (12, 34, 52), (8, 22, 38)])
    mo = kls(s, [(184, 216, 98)], [(236, 196, 92)], [(92, 160, 132)]); sg = s.k([(84, 134, 76)], [(128, 86, 66)], [(18, 44, 62)]); MOS = (mo, bo, sg)
    ve = kls(s, [(172, 212, 160), (142, 190, 148), (112, 164, 134)], [(248, 192, 128), (226, 160, 116), (190, 126, 104)], [(54, 100, 114), (42, 82, 100), (32, 66, 86)])
    tp = kls(s, [(226, 236, 206), (192, 208, 184), (156, 178, 164), (118, 144, 140)], [(255, 222, 160), (240, 188, 138), (204, 146, 122), (156, 104, 106)], [(110, 156, 164), (82, 124, 138), (60, 96, 114), (40, 68, 90)])
    pa = kls(s, [(224, 200, 156), (196, 168, 128), (158, 130, 104), (120, 96, 84)], [(255, 206, 140), (228, 160, 112), (180, 116, 92), (128, 78, 76)], [(108, 132, 148), (82, 104, 126), (58, 78, 104), (40, 56, 82)])
    # verre bomen, daarvoor de tempel, en links en rechts het dichte bos
    b[(yy >= 38) & (yy < 47)] = ve + 2
    for i, x in enumerate(range(-6, 252, 13)): z = 7 * np.exp(-((x - 124) / 26.) ** 2); trossen(b, [(x, 28 + z + 4 * np.sin(i * 1.7), 10, 9), (x + 6, 38 + 2 * np.sin(i * 2.3), 10, 8)], ve, (.42, -.10))
    pt = O.grond(125, 48.5); q_ = pt[2] / O.f; U = lambda v: v * q_                                                            # maten van de tempel in pixels
    def tempel(p):
        x, y, z = p[0] - pt[0], p[1], p[2] - pt[2]; d = 9.
        for w, h0, h1, dp in ((13.5, -1, 6, 0), (11, 6, 11, 3), (8.6, 11, 15, 6)): d = np.minimum(d, doos3((x, y, z), (0, U((h0 + h1) / 2), U(14)), (U(w), U((h1 - h0) / 2), U(14 - dp)), .10))
        for X, h in ((-4.6, 28), (4.4, 29.5)): d = np.minimum(d, draai3((x, y, z), (U(X), U(14), U(11)), [(U(a), U(v)) for a, v in ((4.2, 0), (4.3, 3), (3.6, 4), (3.7, 7), (2.7, 8.5), (2.6, 11), (1.4, 13), (0, h - 14))]))
        d = np.minimum(d, doos3((x, y, z), (0, U(5), U(-1)), (U(4.6), U(5.6), U(4)), .08)); return np.maximum(d, -doos3((x, y, z), (0, U(3), U(-6)), (U(2.2), U(5.2), U(8)), .05)) * .85
    def tt(p, n, li):
        x, y, z = p[0] - pt[0], p[1], p[2] - pt[2]; k = np.full(len(li), -1); k[(np.abs(x) < U(2.6)) & (z > U(-5)) & (y < U(8.4)) & (z < U(4))] = tp + 3; return li, k
    T_ = [Ding(tempel, pt + (0, U(14), U(12)), U(34), Mat(tp, 4, [.70, .50, .34], tex=tt), rand=False)]
    zet(b, reken(O, T_), T_, tp + 3, 3)
    BC = [bo + i for i in range(5)]
    b[(yy < 46) & (np.abs(dx_(122)) > 72 - 8 * np.sin(yy / 15.))] = bo + 3
    LF = [bo, bo + 1, bo + 2, bo + 3, bo + 4]; b[(yy > 24) & (yy < 47) & ((xx < 72) | (xx > 176))] = bo + 4
    for x, y, a, e, sd, n in ((58, 13, 16, 13, 1, 9), (196, 12, 17, 13, 2, 9), (34, 5, 17, 12, 3, 8), (222, 4, 17, 12, 4, 8), (4, 9, 19, 14, 5, 10), (248, 12, 15, 13, 6, 8)): loof(b, x, y, a, e, LF, sd, n)
    for x, v in ((76, 48), (171, 48), (58, 50), (42, 49), (20, 51), (248, 51), (192, 49), (208, 50)): buis2(b, [(x + .6, v + 3), (x + .2, v - 3), (x - .4, 32)], [4.4, 2.4, 2.1, 2.0], [pa + 2, pa + 3, k_], (.45, -.25), yy <= v)
    for x, y, a, e, sd, n in ((66, 34, 12, 10, 11, 7), (184, 35, 12, 10, 12, 7), (45, 29, 16, 13, 13, 10), (206, 30, 17, 13, 14, 10), (19, 32, 18, 13, 15, 11), (232, 33, 17, 13, 16, 11), (252, 30, 14, 14, 17, 8)): loof(b, x, y, a, e, LF, sd, n)
    bosvoet(b, bo, 47, [(30, 45, 4), (64, 44, 4.4), (92, 45, 3.6), (183, 44, 4), (200, 45, 4), (242, 45, 4.6), (4, 45, 5)], BC, bo + 3)
    # de poort en wat eromheen ligt
    pg = O.grond(124, 53); hg = .30; G = [.80, .60, .40, .24]
    def poort(p):
        q = draai(p, pg, hg); x, y, z = q; hw = 5.05 - .10 * y; op_ = 2.75 - .08 * y; ruw = .10 * np.sin(y * 2.1 + np.sign(x)) + .06 * np.sin(y * 4.3 + 2)
        pijl = np.maximum(np.maximum(np.abs(x) - hw - ruw, op_ - np.abs(x)), np.maximum(np.abs(z) - 1.05, np.maximum(y - 5.75, -y))); lat = doos3(q, (0, 6.35, 0), (5.35 + .12 * np.sin(y * 3), .62, 1.25), .14); lat = np.maximum(lat, -doos3(q, (5.2, 7.0, 0), (.75, .42, 2), .1))
        return np.minimum(pijl, lat) * .8
    def muurtje(sx, sy, w, h, d, a, seed, trap):
        g = O.grond(sx, sy); q_ = g[2] / O.f; w, h, d = w * q_ / 2, h * q_, d * q_ / 2
        def f(p): x, y, z = draai(p, g, a); i = np.clip(np.floor((x / w + 1) / 2 * len(trap)).astype(int), 0, len(trap) - 1); return np.maximum(doos3((x, y, z), (0, h / 2, 0), (w, h / 2 + .1, d), .1), y - h * np.array(trap)[i] - .06 * np.sin(x * 5)) * .75
        return Ding(f, g + (0, h / 2, 0), (w * w + h * h + d * d) ** .5, steenmat(O, st, g, a, seed, .74, 1.25, G, MOS, .85))
    def stele(sx, sy, w, h, a, kn):
        g = O.grond(sx, sy); q_ = g[2] / O.f; w, h, d = w * q_ / 2, h * q_, w * q_ * .36
        def f(p): x, y, z = draai(p, g, a); x = x - kn * y; return np.maximum(doos3((x, y, z), (0, h / 2, 0), (w * (1 - .10 * y / h), h / 2 + .1, d), .10), (y - h + .5 * w * np.abs(x / w) ** 2.2)) * .9
        def tex(p, n, li):
            x, y, z = draai(p, g, a); x = x - kn * y; px = p[2] / O.f; v = np.abs(n[1]) < .5; voor = v & (z < -d * .8); X, Y = x / px, (y - h * .60) / px; vak = np.maximum(np.abs(X) - w / px * .45, np.abs(Y) - h / px * .22); li = np.where(voor & (np.abs(vak) < .55), li - .22, li); li = np.where(voor & (np.hypot(X, Y) < 1.2), li - .22, li); li = np.where(voor & (np.abs(y - h * .16) < px * .5), li - .2, li); return li, np.full(len(li), -1)
        return Ding(f, g + (0, h / 2, 0), h * .62 + w, Mat(st, 5, G, tex=tex))
    D = [Ding(poort, pg + (0, 3.5, 0), 6.9, steenmat(O, st, pg, hg, 5, .86, 1.5, G, MOS)), muurtje(38, 62, 40, 15, 9, -.12, 3, (1., 1., .72, .72, .44, .30)), muurtje(224, 51.5, 34, 13, 8, .16, 7, (.35, .7, .7, 1., 1.)), stele(86, 64, 9, 25, .35, .02), stele(173, 51.5, 7.5, 18, .3, -.03)]
    BL = [(66, 66, 9, 6, 7, .5, 0), (76, 69, 6, 4, 5, -.4, .1), (8, 61, 8, 6, 6, .3, 0), (221, 92, 8, 6, 6, .4, 0)]; D += blokken(O, st, BL, G)
    r = reken(O, D); gr = (r['idn'] == -2) & (yy >= 47)
    # pad van platte stenen, van de poort naar voren
    X, Z = r['p'][0], r['p'][2]; yk = np.array([49, 53, 58, 64, 72, 82, 94, 112.]); mid = np.interp(yy, yk, [122, 122.5, 118, 108, 98, 94, 98, 108]); hw = np.interp(yy, yk, [8, 10, 12, 14, 17, 21, 26, 34]); e = np.abs(xx - mid + 1.6 * np.sin(yy * .55) + 1.2 * np.sin(yy * .23 + 2)) - hw; pad = gr & (e < 0) & (yy > 47)
    b[pad] = pa + 1; b[pad & (e > -1.4)] = pa + 2; plavuis(b, pad & (e < -1), (pa, pa, pa + 2), 21, 48, (3.5, 11.))
    sch = gr & (r['sch'] < .5); b[sch & ~pad] = sg; b[sch & pad] = np.minimum(b + 1, pa + 3)[sch & pad]
    blokvoet(b, BL, sg, gr & ~pad); zet(b, r, D, k_)
    # mos op de koppen
    for x0, x1, y0, y1, d, sd in ((97, 124, 7.4, 7, 3, 3), (133, 146, 7, 7.4, 2, 8), (16, 36, 46.6, 46.6, 3, 4), (41, 48, 49.6, 50.4, 2, 5), (218, 236, 40, 38.6, 3, 6)): mosrand(b, (x0, x1, lambda x: y0 + (y1 - y0) * (x - x0) / (x1 - x0)), MOS, sd, d)
    # vijver links
    wa = kls(s, [(150, 222, 196), (92, 184, 170), (58, 148, 148), (36, 104, 116)], [(250, 200, 140), (208, 144, 116), (158, 100, 106), (98, 62, 86)], [(104, 164, 180), (56, 108, 136), (34, 78, 108), (18, 46, 74)])
    ho = np.arctan2((yy - 84) / 10., dx_(21) / 29.); vr = (np.abs(dx_(21) / 29.) ** 2.5 + np.abs((yy - 84) / 9.6) ** 2.5) ** .4 / (1 + .05 * np.sin(ho * 3 + 1) + .04 * np.sin(ho * 5)); m = vr < 1; ra = (np.roll(m, -1, 0) | np.roll(m, 1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m; wal = m & ~np.roll(m, 3, 0); b[m] = wa + 1; b[m & (vr > .86) & (yy > 84)] = wa; b[wal] = wa + 3; b[np.roll(wal, 1, 0) & m & ~wal | np.roll(wal, 2, 0) & m & ~wal] = wa + 2; b[ra] = mo; b[ra & (yy > 84)] = bo
    gl = s.k([(214, 246, 226), (150, 222, 196), (92, 184, 170)], [(255, 232, 176), (240, 186, 134), (208, 144, 116)], [(160, 206, 212), (90, 146, 166), (56, 108, 136)]); s.kring(gl, 3, 34)
    for k, (x, y, w) in enumerate(((4, 81, 3), (10, 83, 2), (30, 84, 3), (24, 86, 4), (6, 89, 4), (14, 78, 3), (38, 87, 2))): b[y, np.arange(x - w, x + w + 1) % W] = gl + k % 3
    # gras in groepjes en losse blokjes
    GR = (mo, bo, bo + 1); vrij = (b == L) & (yy > 48)
    for x, y, h in ((52, 74, 5), (57, 76, 4), (60, 90, 6), (66, 92, 5), (92, 92, 0), (8, 70, 4), (14, 71, 5), (168, 97, 6), (175, 99, 5), (196, 90, 5), (206, 104, 6), (214, 106, 5), (244, 98, 6), (92, 58, 4), (96, 60, 3), (160, 57, 0), (52, 60, 3), (72, 84, 4), (228, 74, 4), (246, 62, 4), (54, 104, 6)):
        if h: graspol(b, x, y, h, GR, 0, vrij)
    polletjes(b, ((24, 68), (44, 80), (68, 80), (108, 84), (190, 104), (222, 82), (246, 104), (12, 100), (232, 68), (64, 58), (104, 100), (170, 108)), bo, vrij & (b == L))
    pf = kls(s, [(206, 208, 188)], [(242, 202, 158)], [(130, 164, 174)])
    # strijdplekken: een oude, rond gelegde vloer met mos langs de rand
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (st, pf, st + 1), (st + 1, st + 2, st + 3, st + 4), sg, sd, 7, .035, None, (126, 141, 158, 180, 197, 214) if p_ is FOE else (14, 36, 92, 113)); richels(b, al & ~m, (st + 3, st + 4), sd); rondvloer(b, p_, m, (st, pf, st + 1, st + 2), sd)
        u = lambda x, p_=p_: p_[1] + p_[3] * np.sqrt(max(1 - ((x - p_[0]) / p_[2]) ** 2, 0)) - .5
        for x0, x1 in (((122, 139), (186, 204), (222, 232)) if p_ is FOE else ((8, 22), (100, 118))): mosrand(b, (x0, x1, u if p_ is FOE else (lambda x: p_[1] - p_[3] * np.sqrt(max(1 - ((x - p_[0]) / p_[2]) ** 2, 0)))), MOS, x0, 3)
    # films: een druppel maakt een kring in de vijver, en drie pollen gras vooraan wiegen
    leeg = b.copy(); WP = ((136, 90, 7), (143, 93, 6), (150, 105, 7))
    def stand(z):
        i = leeg.copy()
        for x, y, h in WP: graspol(i, x, y, h, GR, z, leeg == L, 3)
        return i
    ws = [stand(z) for z in (0, 1.1, 2.1)]; s.img = b = ws[0]; q = [b]
    for k in range(1, 7):
        i = b.copy(); e = ell(29, 85, 1.6 + 2.1 * k, .5 + .72 * k); m = (e < 1) & (ell(29, 85, .4 + 2.1 * k, max(.72 * k - .45, .1)) >= 1) & np.isin(b, (wa + 1, wa + 2, gl, gl + 1, gl + 2)); i[m] = wa if k < 6 else wa + 1; q.append(i)
    s.film((8, 72, 40, 24), q, 11, None, 170); s.film((128, 80, 32, 32), ws, 16, [0, 1, 2, 2, 1, 0], 60)
    s.kl = dict(k_=k_, st=st, mo=mo, bo=bo, ve=ve, tp=tp, pa=pa, wa=wa, gl=gl, sg=sg, pf=pf); s.paletten = PALET.get(s.naam); hemel(s, None, (124, 26, 8), (81, 8, 5)); return s


# ================================================================ 2. Las Ruincas: het dorp op de oude terrassen, met de gym boven en water dat trap voor trap naar beneden loopt
def ruinestad():
    s = start('ruinestad', [(0, (96, 190, 226), (150, 92, 156), (16, 22, 74)), (12, (206, 238, 232), (255, 176, 126), (44, 58, 120)), (16, (206, 238, 232), (255, 176, 126), (44, 58, 120)),
                            (22, (206, 206, 112), (222, 152, 92), (62, 78, 116)), (60, (214, 204, 114), (218, 142, 88), (56, 68, 108)), (111, (190, 178, 92), (170, 96, 76), (36, 44, 86))], [(158, 146, 80), (136, 76, 70), (28, 36, 74)])
    b = s.img; O = Oog(8., 0., 314.); PA = PALET.get(s.naam)
    k_ = s.k([(46, 54, 56)], [(66, 36, 54)], [(15, 20, 48)])
    st = kls(s, [(244, 232, 214), (208, 194, 184), (164, 150, 152), (122, 110, 122), (86, 74, 92)], [(255, 220, 172), (232, 168, 138), (184, 118, 120), (130, 78, 102), (88, 48, 80)], [(168, 178, 214), (122, 132, 178), (84, 92, 142), (56, 62, 110), (34, 38, 80)])
    ri = kls(s, [(255, 230, 138), (232, 184, 88), (190, 134, 66), (138, 90, 58)], [(255, 214, 122), (240, 152, 76), (188, 98, 66), (126, 58, 62)], [(150, 144, 164), (108, 102, 138), (74, 70, 112), (46, 44, 84)])
    tq = kls(s, [(172, 246, 224), (92, 208, 194), (48, 156, 160), (32, 104, 120)], [(236, 232, 190), (140, 184, 172), (84, 130, 148), (62, 82, 116)], [(110, 190, 214), (62, 130, 172), (38, 88, 136), (24, 54, 98)])
    g_ = s.k([(250, 196, 62)], [(255, 180, 70)], [(170, 136, 120)]); gd = g_ - 1; ro = kls(s, [(226, 74, 66), (156, 40, 56)], [(224, 72, 66), (142, 36, 58)], [(142, 62, 100), (84, 36, 76)]); bl = kls(s, [(74, 134, 220), (46, 84, 164)], [(120, 110, 180), (78, 62, 134)], [(66, 92, 176), (38, 54, 124)])
    bo = kls(s, [(166, 178, 82), (112, 138, 66), (74, 100, 62)], [(214, 146, 72), (152, 94, 62), (100, 60, 60)], [(66, 96, 118), (44, 68, 98), (28, 46, 76)])
    wa = kls(s, [(236, 254, 255), (142, 230, 244), (64, 186, 222), (36, 128, 184)], [(255, 236, 200), (240, 186, 166), (164, 128, 170), (104, 82, 144)], [(190, 214, 250), (108, 150, 218), (62, 100, 180), (34, 60, 132)])
    ra = s.k([(74, 78, 104)], [(255, 226, 130)], [(255, 214, 120)]); sg = s.k([(172, 160, 84)], [(150, 84, 72)], [(32, 42, 82)])
    G = [.74, .52, .36, .22]
    # de twee terrasranden als vloeiende lijnen in plattegrond: (x, z), van links naar rechts om de strijdplek heen
    lijnA = [(-60, 41), (-14, 41), (-7.8, 41.6), (-4.4, 43.6), (-1.0, 47.6), (2.8, 50.8), (6.8, 51.9), (10.8, 51.2), (14.6, 48.4), (17.6, 44.2), (19.4, 38.5), (20.6, 33), (21.6, 20)]; lijnB = [(-60, 45.4), (-14, 45.4), (-9.2, 46), (-5.4, 48.4), (-1.8, 52.4), (2.4, 55.4), (6.8, 56.4), (11.4, 55.6), (16., 52.4), (20., 47.6), (22.6, 41), (24.4, 34), (26, 20)]
    vA, vB = ([*boog(q, 5), (q[-1][0], 4), (-60, 4)] for q in (lijnA, lijnB)); HA, HB = 1.25, 2.3
    def terras(V, h): return lambda p: np.maximum(p[1] - h, -veel(p[0], p[2], V) - .05 * np.sin(p[1] * 3.4 + p[0] * 1.3)) * .85
    def tertex(V, h, seed):
        def tex(p, n, li):
            u = booglengte(p[0], p[2], V[:-2]) - 66; px = p[2] / O.f; plat = n[1] > .6; vast = np.full(len(li), -1); d = -veel(p[0], p[2], V); vast = np.where(plat, np.where(li < .62, sg, L), vast); rand_ = plat & (d > -.34); vast = np.where(rand_, np.where(li < .62, st + 2, st), vast)
            return np.where(plat, li, li + metsel(u, p[1], px * (1 + .9 * np.clip(np.abs(n[0]), 0, .8)), px, seed, .58, 1.05, .92, .06, .07)), vast
        return Mat(st, 5, G, tex=tex)
    D = [Ding(terras(vA, HA), (0, 0, 60), 90, tertex(vA, HA, 4), rand=False), Ding(terras(vB, HB), (0, 0, 60), 90, tertex(vB, HB, 9), rand=False)]
    def hut(x, y0, z, q, a, deur, id_, br=1.):
        """stenen huis met een dik rieten dak in drie lagen, deur, ramen met een houten kozijn en gekleurde balkkoppen"""
        c = np.array([x, y0, z]); w, h, d = 2.0 * br * q, 1.75 * q, 1.45 * q; dh = 1.75 * q
        def muur(p): x, y, z = draai(p, c, a); gat = np.min([doos3((x, y, z), (0, .58 * q, -d), (.42 * q, .62 * q, .26 * q), .02)] + [doos3((x, y, z), (X0 * q, .86 * q, -d), (.32 * q, .30 * q, .24 * q), .02) for X0 in (-1.25 * br, 1.25 * br)], 0); return np.maximum(doos3((x, y, z), (0, h / 2, 0), (w - .06 * y, h / 2 + .1, d), .12), -gat)
        def mt(p, n, li):
            X, y, z = draai(p, c, a); u, nx, nz = gevel((X, y, z), n, a); px = p[2] / O.f; v = np.full(len(li), -1); voor = nz < -.7; li = np.where(np.abs(n[1]) > .6, li, li * .8 + .20 + metsel(u, y, px, px, id_ * 7, .52 * q, .95 * q, .9, .10, .07)); de = np.maximum(np.abs(X) - .40 * q, y - 1.18 * q); v[voor & (de < .16 * q)] = st + 3; dm = voor & (de < 0); v[dm] = np.where((X < .30 * q) & (y > .10 * q) & (y < 1.18 * q - px) & (np.abs(X + .02 * q) > px * (.5 if q > 1.1 else 0)), deur, deur + 1)[dm]; v[voor & (de >= 0) & (de < .16 * q) & (X < 0)] = ri + 2; v[voor & (de >= 0) & (de < .16 * q) & (X >= 0)] = ri + 3; v[voor & (de >= 0) & (de < .16 * q) & (y > 1.18 * q)] = ri + 1; v[voor & (np.hypot(X - .17 * q, y - .55 * q) < px * .8)] = gd + 1
            for X0 in (-1.25 * br, 1.25 * br):
                U, V = (X - X0 * q), (y - .86 * q); r_ = np.maximum(np.abs(U) - .30 * q, np.abs(V) - .28 * q); ko = voor & (r_ < .15 * q); v[ko] = np.where((V > .28 * q) | (U < -.30 * q), ri + 1, ri + 3)[ko]; gl_ = voor & (r_ < 0); v[gl_] = ra; v[gl_ & (V > .28 * q - px)] = st + 4
                if q > 1.1: v[gl_ & (np.abs(U - .01) < px * .5)] = ri + 2; v[gl_ & (np.abs(V) < px * .5)] = ri + 2
            v[(v == -1) & (np.abs(n[1]) < .5) & (y > h - .20 * q)] = st + 4; return li, v
        D.append(Ding(lambda p: doos3(draai(p, c, a), (0, .06 * q, -d - .22 * q), (.62 * q, .11 * q, .30 * q), .04), c + (0, .5, 0), 3. * q, Mat(st, 5, G), groep=400 + id_))
        def dak(p):
            X, y, z = draai(p, c, a); y = y - h + .20 * q; t = np.clip(y / dh, 0, 1); laag = t * 3 % 1; uit = .46 * q - .62 * q * t ** 1.5 + .12 * q * (1 - laag) * (t < .97) - .10 * q * (y < .06 * q); kr = .05 * q * np.sin(X / q * 7 + np.floor(t * 3) * 2); return np.maximum(doos3((X, y + kr * (laag < .3), z), (0, dh / 2, 0), (w + uit, dh / 2, d + uit), .16 * q), -9) * .75
        def dt(p, n, li):
            X, y, z = draai(p, c, a); u, nx, nz = gevel((X, y, z), n, a); y = y - h + .20 * q; t = np.clip(y / dh, 0, 1); laag = (t * 3 + .10 * np.sin(u / q * 9 + 1)) % 1; hal = np.sin(u / q * 13 + 2.2 * np.sin(np.floor(t * 3) * 2 + u / q)) ; li = np.where(n[1] > .75, li + .06, li + .06 + np.where(laag < .20, -.20, np.where(laag > .72, .10, 0)) - .13 * ((hal > .72) & (laag < .72)))
            if id_ == 1: return li, np.full(len(li), -1)
            k = np.where(laag < .24, 2, np.where(laag < .60, 1, 0)); k = np.where((X > .62 * w) & (k < 2), k + 1, k); k = np.where((hal > .80) & (k == 0), 1, k); k = np.where(nx > .6, np.minimum(k + 1, 3), k); return li, ri + k
        r_ = 3.4 * q * br; D.append(Ding(muur, c + (0, h / 2, 0), 2.9 * q * br, Mat(st, 5, G, tex=mt), groep=100 + id_)); D.append(Ding(dak, c + (0, h + dh / 2, 0), r_, Mat(ri, 4, [.78, .54, .34], tex=dt), groep=200 + id_))
        for X, k in ((-1.5 * br, bl), (1.5 * br, bl)): D.append(Ding(lambda p, X=X: (lambda e: staaf3(e, (X * q, h + dh * .80, -d * .75), (X * q, h + dh * .82, -d - .02 * q), .13 * q))(draai(p, c, a)), c + (0, h + dh * .8, 0), 2.4 * q * br, Mat(k, 2, [.45]), groep=300 + id_))
    def vast(c, a, f, r_, mat, groep, rand=True): D.append(Ding(lambda p: f(draai(p, c, a)), np.array(c, float), r_, mat, rand=rand, groep=groep))
    SM = lambda c, a, seed, hg=.40, lg=.75, z=.75: Mat(st, 5, G, tex=lambda p, n, li: (lambda q: (np.where(n[1] > .6, li, li + metsel(gevel(q, n, a)[0], q[1], p[2] / O.f, p[2] / O.f, seed, hg, lg, z)), np.full(len(li), -1)))(draai(p, c, a)))
    # trappen in de twee terrasmuren
    def trap(X, z, y0, h, a, br, id_, n=5):
        c = np.array([X, y0, z])
        def f(q): return np.min([doos3(q, (0, h * (i + 1) / n / 2, -.7 * (n - i - 1) / 2 + .5), (br, h * (i + 1) / n / 2, .7 * (n - i - 1) / 2 + .7), .02) for i in range(n)], 0) * .9
        def tex(p, nn, li): q = draai(p, c, a); u = q[1] / h * n % 1 * h / n * O.f / p[2]; return np.where(nn[1] > .6, .9, np.where(u > h / n * O.f / p[2] - 1.02, .9, .45)), np.full(len(li), -1)
        vast(c, a, f, 4., Mat(st, 5, G, tex=tex), 400 + id_)
        for x in (-br - .20, br + .20): vast(c, a, lambda q, x=x: doos3(q, (x, h * .28, -2.0), (.26, h * .28 + .06, .42), .05), 4., Mat(st, 5, G), 400 + id_)
    trap(.55, 49.3, 0, HA, -.30, 1.0, 0, 4); trap(-2.2, 52.5, HA, HB - HA, -.30, .95, 1, 4)
    # gym: lichte muren, hoektorens met rode banieren, een rond groen pannendak met een gouden kam en een portaal
    GA = .36; gx, gz = -1.45, 62.; g = np.array([gx, HB, gz]); WT = Mat(st, 5, [.60, .44, .30, .18]); q_ = lambda v: v * gz / O.f
    vast(g, GA, lambda q: doos3(q, (0, .75, 0), (3.5, .95, 1.8), .06), 4.2, SM(g, GA, 31, .5, .9, .6), 500)
    def toren(p, n, li):
        q = draai(p, g, GA); v = np.full(len(li), -1); m = (np.abs(np.abs(q[0]) - 3.02) < q_(2.4)) & (q[1] < 2.0) & (q[1] > .62) & (n[2] < -.5); v[m] = np.where((q[1] > 1.86) | (q[1] < .76), gd + 1, np.where(np.abs(q[0]) - 3.02 < .1, ro, ro + 1))[m]; return li, v
    for x in (-3.02, 3.02): vast(g, GA, lambda q, x=x: np.minimum(doos3(q, (x, 1.25, -1.2), (.72, 1.35, .85), .06), doos3(q, (x, 2.66, -1.2), (.84, .14, .97), .05)), 4.4, Mat(st, 5, [.60, .44, .30, .18], tex=toren), 501 + (x > 0))
    def pannen(p, n, li): q = draai(p, g, GA); y = q[1] / q_(1); r_ = np.floor((y + .8 * np.cos(q[0] / q_(1) * 1.57)) / 3.6); u = (y + .8 * np.cos(q[0] / q_(1) * 1.57)) / 3.6 - r_; return li + .10 - .22 * (u < .27) + .04 * (u > .7), np.full(len(li), -1)
    vast(g, GA, lambda q: np.maximum((np.hypot(q[2] / 1.75, (q[1] - 1.5) / 2.35) - 1) * 1.5, np.abs(q[0]) - 2.65 + .16 * np.clip(q[1] - 1.5, 0, 3)) * .8, 4.6, Mat(tq, 4, [.78, .56, .36], tex=pannen), 510)
    kam = [(-2.35, 0), (-2.5, .55), (-1.95, .28), (-1.75, .85), (-1.2, .34), (-.95, 1.05), (-.45, .4), (0, 1.25), (.45, .4), (.95, 1.05), (1.2, .34), (1.75, .85), (1.95, .28), (2.5, .55), (2.35, 0)]
    vast(g, GA, lambda q: np.maximum(veel(q[0], q[1] - 3.72, kam), np.abs(q[2]) - .16), 5.4, Mat(g_, 1, tex=lambda p, n, li: (li, np.where(li > .55, ri, g_))), 511)
    def pt(p, n, li):
        q = draai(p, g, GA); v = np.full(len(li), -1); vr = q[2] < -2.2; de = np.maximum(np.abs(q[0]) - .42, q[1] - 1.08); v[vr & (de < .12)] = st + 3; v[vr & (de < 0)] = np.where(q[0] < 0, ri + 2, ri + 3)[vr & (de < 0)]; sc = np.hypot(q[0], q[1] - 1.72); v[vr & (sc < .46)] = bl + 1; v[vr & (sc < .30)] = gd + 1; return li, v
    vast(g, GA, lambda q: np.maximum(np.maximum(np.abs(q[0]) - .92, np.hypot(q[0], np.maximum(q[1] - 1.55, 0)) - .92), np.maximum(np.abs(q[2] + 1.5) - 1.0, -q[1])) - .04, 3.6, Mat(tq, 4, [.78, .56, .36], tex=lambda p, n, li: (lambda q, w: (li, np.where((w[1] < 0) & (q[2] < -2.35), st + np.clip(3 - (li / .2).astype(int), 0, 3), w[1])))(draai(p, g, GA), pt(p, n, li))), 512)
    vast(g, GA, lambda q: np.min([doos3(q, (0, .02 + .05 * i, -2.8 + .30 * i), (.95, .05 + .05 * i, .40), .02) for i in range(2)], 0), 3.6, Mat(st, 5, [.66, .50, .30, .18]), 513)
    HK = .40
    # waterloop: een stenen goot vanaf het bos, twee keer over de rand, onderaan een bak
    wx = 4.1; goten = []; recht = lambda p: np.stack([p[0] - wx * (p[2] / 51.35 - 1), p[1], p[2]])
    def rand2(z0, z1, y0): return lambda p: np.minimum(*[doos3(recht(p), (x, y0 + .06, (z0 + z1) / 2), (.17, .18, (z1 - z0) / 2), .05) for x in (wx - .78, wx + .78)])
    zB, zA = 55.9, 51.35
    for z0, z1, y0 in ((zB - .1, 84, HB), (zA - .1, zB, HA)):
        D.append(Ding(rand2(z0, z1, y0), (wx * (z0 + z1) / 102.7, y0, (z0 + z1) / 2), (z1 - z0) / 2 + 2, Mat(st, 5, [.98, .74, .5, .3]), groep=600, rand=False)); D.append(Ding(lambda p, z0=z0, z1=z1, y0=y0: doos3(recht(p), (wx, y0 - .05, (z0 + z1) / 2), (.66, .10, (z1 - z0) / 2 + .1), .01), (wx * (z0 + z1) / 102.7, y0, (z0 + z1) / 2), (z1 - z0) / 2 + 2, Mat(wa + 1, 1), rand=False)); goten.append(len(D) - 1)
    val = []
    for z, y0, y1 in ((zB, HA, HB), (zA, 0, HA)):
        D.append(Ding(lambda p, z=z, y0=y0, y1=y1: doos3(recht(p), (wx, (y0 + y1) / 2, z - .12), (.60, (y1 - y0) / 2 + .04, .20), .10), (wx * z / 51.35, y0, z), 2.6, Mat(wa + 1, 1), rand=False)); val.append(len(D) - 1)
        for x in (wx - .80, wx + .80): D.append(Ding(lambda p, x=x, z=z, y0=y0, y1=y1: doos3(recht(p), (x, (y0 + y1) / 2, z - .05), (.19, (y1 - y0) / 2 + .1, .34), .05), (x + wx * (z / 51.35 - 1), y0 + .7, z), 1.8, Mat(st, 5, G), groep=600, rand=False))
    hut(*(lambda g: (g[0], 0, g[2]))(O.grond(34, 83)), 1.18, HK, bl, 1, .86)
    hut(-14.8, HB, 59.5, 1.05, HK * .9, tq + 1, 3, .9)
    # lucht en bos achter het dorp
    BC = [bo, bo + 1, bo + 2, k_, k_]; b[((xx < 100) | (xx > 206)) & (yy > 5) & (yy < 20)] = k_; b[(yy > 12 + 4 * np.sin(xx * 2 * np.pi / 256 * 3)) & (yy < 28)] = k_
    for x, y, a in ((60, 5, 9), (78, 3, 9), (4, 4, 9), (24, 2, 9), (42, 3, 9), (145, 8, 8.5), (160, 17, 6), (177, 10, 10), (195, 10, 8), (212, 5, 9), (230, 3, 9), (249, 3, 9), (92, 6, 8), (14, 13, 9), (34, 13, 9), (52, 14, 9), (70, 14, 9), (88, 14, 9), (152, 17, 8), (167, 18, 9), (137, 13, 7.5), (190, 20, 6), (203, 15, 9.5), (221, 14, 9), (239, 14, 9)): boomkroon(b, x, y, a, BC, True)
    for x in (147, 163, 180, 196, 213, 78, 5): buis2(b, [(x + .5, 28), (x, 20)], [1.7, 1.4], [ri + 3, k_], (.2,)); 
    for x, y, a in ((139, 19, 5.5), (149, 18, 7.5), (159, 20, 5), (178, 19, 8.5), (194, 20, 5.5), (209, 17, 7.5), (76, 17, 8), (4, 17, 8)): boomkroon(b, x, y, a, BC)
    bosvoet(b, bo, 20, [(20, 19, 4), (60, 19, 4), (88, 19, 3.6), (154, 20, 3.4), (170, 20, 3.6), (186, 20, 3.4), (201, 20, 3.6), (216, 19, 4)], BC, k_)
    r = reken(O, D, 170.); idn = r['idn']; gr = (idn == -2) & (yy > 30)
    pk = kls(s, [(244, 226, 188), (222, 198, 162)], [(255, 214, 160), (238, 176, 134)], [(138, 146, 184), (110, 116, 160)])
    # het pad van platte stenen
    X, Z = r['p'][0], r['p'][2]; yk = np.array([50, 55, 62, 72, 84, 98, 112.]); mid = np.interp(yy, yk, [122, 117, 108, 98, 92, 96, 108]); hw = np.interp(yy, yk, [8, 9, 11, 13, 16, 20, 25]); e = np.abs(xx - mid + 1.5 * np.sin(yy * .5) + 1.1 * np.sin(yy * .21 + 2)) - hw; pad = gr & (e < 0) & (yy > 50)
    b[pad] = pk + 1; b[pad & (e > -1.3)] = st + 2; plavuis(b, pad & (e < -1), (pk, pk, st + 2), 23, 50, (3.5, 9.), .8)
    sch = gr & (r['sch'] < .5); b[sch] = np.where(pad, np.where(b == st + 2, st + 3, st + 2), sg)[sch]
    zet(b, r, D, k_)
    im = np.isin(idn, (0, 1)) & (b != k_) & (yy > 26); GR = (bo, bo + 1, bo + 2); vrij = (b == L) & (yy > 27)
    for x, y, a in ((138, 23, 3.6), (150, 23.5, 3), (64, 29, 3.6), (89, 30, 3), (172, 28, 4), (181, 29.5, 3), (204, 29, 3.4), (240, 32, 3)): struikje(b, x, y, a, [bo, bo + 1, bo + 2, k_], sg, vrij)
    polletjes(b, ((14, 30), (76, 31), (158, 28), (192, 27)), sg, (b == L) & (yy > 25))
    q = b[24:32, 48:56]; q[q == sg] = L; q = b[8:24, 96:104]; q[np.isin(q, [bo + 1, bo + 2])] = k_
    # moestuin op het onderste terras: rijtjes jonge planten langs de muur
    for i, x in enumerate(np.linspace(-13.5, 17.6, 40)):
        zz = np.interp(x, [q[0] for q in vB[:-2]], [q[1] for q in vB[:-2]]); zy = np.interp(x, [q[0] for q in vA[:-2]], [q[1] for q in vA[:-2]]); X_, Y_ = O.scherm(x, HA, zz * .42 + zy * .58); 
        if i % 7 < 5 and not 99 < X_ < 153: graspol(b, int(round(X_)), int(round(Y_)) + 1, 3, GR, 0, vrij, i)
    vrij = (b == L) & (yy > 50)
    for x, y, a in ((100, 65, 5), (72, 92, 6), (228, 56, 5), (243, 66, 7), (62, 95, 4.4), (126, 90, 5)): struikje(b, x, y, a, [bo, bo + 1, bo + 2, k_], sg, vrij)
    vrij = (b == L) & (yy > 50)
    for j, (y, xs, h) in enumerate(((93, (152, 161, 170, 188, 197, 206, 215), 5), (101, (148, 158, 168, 178, 199, 210, 221), 6), (110, (155, 166, 177, 188, 211, 223, 235), 7))):
        for x in xs: b[(ell(x + 1, y + .5, h * .75, 1.4) < 1) & vrij] = sg; graspol(b, x, y, h, GR, 0, vrij, j)
    polletjes(b, ((112, 60), (150, 85), (134, 100), (244, 86), (8, 96), (30, 98), (232, 98), (226, 78)), sg, vrij & (b == L))
    pf = kls(s, [(236, 216, 152)], [(248, 188, 124)], [(98, 106, 148)])
    for p_, sd in ((FOE, 5), (ME, 9)):
        q = ell(p_[0] + 4, p_[1] + 7, p_[2] + 4, p_[3] + 2) < 1; b[q & (yy > p_[1])] = sg; b[schijf(p_) < 1] = pf; keienring(b, p_, st, sd, 9, 34)
        for dx, dy, w in ((-20, -3, 7), (-12, 0, 4), (16, 4, 8), (26, 2, 4), (6, -6, 5), (-30, 3, 4)) if p_ is FOE else ((-18, -7, 7), (14, -9, 6), (22, -6, 4)):
            X_ = np.arange(-w, w + 1); Y_ = np.round(p_[1] + dy + 1.4 * np.cos(X_ / w * 1.5)).astype(int); b[Y_, p_[0] + dx + X_] = pk + 1
        for dx, dy in ((-34, -1), (-31, 1), (33, -4), (10, 8), (13, 9), (-6, -8)) if p_ is FOE else ((-34, -8), (30, -10), (33, -9)): X_, Y_ = p_[0] + dx, p_[1] + dy; b[Y_, X_:X_ + 2] = st + 1; b[Y_ + 1, X_:X_ + 3] = pk + 1; b[Y_, X_ + 2] = st + 2
    bx, by = int(round(O.scherm(wx, 0, 51)[0])), 49
    def bak(i, f):
        """stenen bak onder de val: rand met een lichte bovenkant, een voorkant met voegen, water met schuim dat opbolt en uitloopt"""
        for y, (u, v) in enumerate(((9, st), (11, st + 3), (12, None), (13, None), (13, None), (13, None), (13, None), (13, st), (13, st + 1), (13, st + 2), (12, st + 3))):
            X = np.arange(bx - u, bx + u + 1); Y = by - 3 + y
            if y < 2: vr = np.abs(X - bx) > 5; X = X[vr]                                             # de achterrand: licht erop, donkere binnenkant eronder
            i[Y, X] = v if v else wa + 3 if y == 2 else wa + 2
            if v is None: i[Y, X[:2]] = st; i[Y, X[-2:]] = st + 2; i[Y, X[2]] = wa + 3
            if y in (8, 9): i[Y, [bx - 7, bx + 1, bx + 8]] = st + 3
        i[by - 1, bx - 9:bx - 3] = wa + 3; i[by - 1, bx + 4:bx + 10] = wa + 3
        for a, d in ((-3, 0), (0, 2), (3, 4)): h = ((f + d) % 6) / 6; w = 1 + (h > .3) + (h > .6); i[by - 1, bx + a - 1:bx + a + 2] = wa; i[by, bx + a - w:bx + a + w + 1] = wa if h < .6 else wa + 1
        i[by + 1, bx - 5 + f % 3:bx - 2 + f % 3] = wa + 1; i[by + 1, bx + 3 - f % 2:bx + 6 - f % 2] = wa + 1
    # het water: strepen die langs de val zakken, schuim waar het neerkomt, glansjes in de goot
    basis = b.copy(); beelden = []
    for f in range(6):
        i = basis.copy()
        for n_, m in ((0, idn == val[0]), (1, idn == val[1])):
            m &= basis != k_; xs = np.nonzero(m.any(0))[0]
            for x in xs:
                ys = np.nonzero(m[:, x])[0]; j = x - xs[0]
                for y in ys: h = (y - 2 * f + (0, 7, 3, 10, 5, 1, 8, 4)[j % 8]) % 12; i[y, x] = wa if h < 4 else wa + 1 if h < 8 or j in (0, 1) else wa + 2
                if len(ys): i[ys[0], x] = wa
        for m in (idn == goten[0], idn == goten[1]): m &= basis != k_; i[m] = wa + 2; u = (yy - f + (xx // 4) * 4) % 6; i[m & (u == 0)] = wa + 1; i[m & np.roll(basis == st + 1, 1, 1)] = wa + 3
        bak(i, f)
        beelden.append(i)
    s.img = b = beelden[0]; s.film((136, 16, 24, 40), beelden, 8); hemel(s, None, (133, 8, 5), (160, 5, 4))
    s.kl = dict(k_=k_, st=st, ri=ri, tq=tq, gd=gd, ro=ro, bl=bl, bo=bo, wa=wa, ra=ra, sg=sg); s.paletten = PA; return s


# ================================================================ 3. Temple of Change: aan de voet van de trappiramide; licht klimt tree voor tree omhoog
def psychictempel():
    s = start('psychictempel', [(0, (120, 108, 206), (88, 40, 122), (16, 8, 58)), (24, (182, 166, 236), (206, 84, 150), (54, 26, 112)), (46, (226, 226, 246), (255, 180, 170), (112, 64, 164)),
                                (47, (174, 222, 190), (206, 136, 158), (52, 60, 124)), (70, (156, 210, 180), (178, 108, 146), (42, 48, 112)), (111, (118, 178, 162), (112, 62, 118), (24, 26, 78))], [(100, 152, 150), (108, 58, 112), (26, 24, 72)])
    b = s.img; O = Oog(2.0, 40., 150.)
    k_ = s.k([(48, 38, 72)], [(52, 22, 62)], [(14, 8, 40)])
    st = kls(s, [(230, 222, 240), (194, 182, 214), (154, 140, 184), (114, 100, 150), (78, 66, 114)], [(255, 214, 200), (222, 150, 172), (170, 100, 146), (118, 62, 118), (78, 36, 90)], [(150, 144, 214), (110, 100, 178), (78, 68, 144), (52, 42, 110), (32, 24, 78)])
    tq = kls(s, [(170, 240, 222), (84, 196, 190), (42, 136, 150)], [(236, 206, 200), (150, 132, 172), (90, 78, 134)], [(104, 196, 220), (56, 126, 180), (32, 76, 134)])
    bo = kls(s, [(112, 190, 158), (60, 142, 134), (34, 98, 112), (24, 66, 90)], [(216, 124, 136), (150, 76, 122), (100, 48, 102), (66, 28, 80)], [(66, 92, 160), (42, 60, 126), (28, 38, 96), (18, 22, 68)])
    pa = kls(s, [(232, 212, 212), (206, 182, 192)], [(250, 184, 172), (220, 142, 156)], [(104, 88, 156), (82, 66, 134)])
    sg = s.k([(118, 176, 160)], [(132, 74, 126)], [(32, 32, 88)])
    lt = s.k([(200, 188, 220), (200, 188, 220), (200, 188, 220), (236, 196, 250), (255, 236, 255), (236, 196, 250)], [(232, 164, 178), (232, 164, 178), (232, 164, 178), (255, 170, 220), (255, 228, 236), (255, 170, 220)], [(116, 106, 184), (116, 106, 184), (116, 106, 184), (190, 130, 240), (250, 214, 255), (190, 130, 240)]); s.kring(lt, 6, 18)
    gd = s.k([(226, 150, 246), (196, 112, 232), (160, 84, 208), (196, 112, 232)], [(255, 150, 216), (238, 104, 194), (196, 70, 170), (238, 104, 194)], [(246, 170, 255), (206, 112, 246), (150, 72, 210), (206, 112, 246)]); s.kring(gd, 4, 34)
    G = [.78, .56, .38, .10]; hg = .17
    pt = np.array([(112 - 120) * 25.5 / 150, 0, 25.5 + 7.5]); LG = ((8.8, 0, 2.2), (6.7, 2.2, 4.3), (4.6, 4.3, 6.3)); D = []
    def vast(c, a, f, r_, mat, groep, rand=True): D.append(Ding(lambda p: f(draai(p, c, a)), np.array(c, float), r_, mat, rand=rand, groep=groep))
    def tier(q, w, y0, y1): x, y, z = q; u = np.maximum(np.abs(x), np.abs(z)) - w + .10 * (y - y0); return np.maximum(u, np.maximum(y0 - .1 - y, y - y1)) * .8
    for i, (w, y0, y1) in enumerate(LG):
        vast(pt, hg, lambda q, w=w, y0=y0, y1=y1: tier(q, w, y0, y1 - .32), 14, steenmat(O, st, pt, hg, 11 + i, .62, 1.05, G, None, .9, licht=.15), 100 + i)
        vast(pt, hg, lambda q, w=w, y0=y0, y1=y1: np.maximum(np.maximum(np.abs(q[0]), np.abs(q[2])) - w - .02, np.abs(q[1] - y1 + .16) - .17) - .03, 14, steenmat(O, st, pt, hg, 21 + i, 3., 2.3, [.62, .40, .30, .18], None, .8), 100 + i)
    # trap met treden en zijwangen
    z0, z1, HT, N, BR = -11.4, -4.4, 6.3, 18, 1.7
    def trede(q): t = np.clip((q[2] - z0) / (z1 - z0), 0, 1); return np.maximum(np.maximum(np.abs(q[0]) - BR, (q[1] - HT * np.ceil(t * N) / N)), np.maximum(z0 - q[2], q[2] - z1 - 1)) * .5
    def trt(p, n, li):
        q = draai(p, pt, hg); i = np.clip(np.round(q[1] / HT * N).astype(int), 0, 60); u = q[1] / HT * N; f = u - np.floor(u); px = p[2] / O.f; kop = (n[1] > .5) | ((1 - f) * HT / N < px * 1.05); k = np.where(np.floor(u - .2) % 6 >= 0, np.floor(u - .2).astype(int) % 6, 0); return li, np.where(kop, lt + (5 - k) % 6, st + 2)
    vast(pt, hg, trede, 14, Mat(st, 5, G, tex=trt), 110)
    def wang(q): t = np.clip((q[2] - z0) / (z1 - z0), 0, 1); return np.maximum(np.maximum(np.abs(np.abs(q[0]) - BR - .32) - .32, q[1] - HT * t - .52), np.maximum(z0 - .25 - q[2], q[2] - z1 - .6)) * .6 - .02
    vast(pt, hg, wang, 14, Mat(st, 5, [.62, .44, .30, .18]), 111)
    # cel met een dubbel groen dak en een gloeiende deur
    def celt(p, n, li): q = draai(p, pt, hg); u, nx, nz = gevel(q, n, hg); d = np.maximum(np.abs(q[0]) - .62, q[1] - 7.75); v = np.full(len(li), -1); m = nz < -.6; v[m & (d < .16)] = st + 3; v[m & (d < 0)] = gd + np.clip(((np.abs(q[0]) / .62) * 2).astype(int), 0, 1)[m & (d < 0)]; return li, v
    vast(pt, hg, lambda q: doos3(q, (0, 7.2, 0), (2.6, 1.0, 2.6), .05), 14, Mat(st, 5, [.66, .46, .32, .2], tex=celt), 120)
    def dakt(p, n, li):
        q = draai(p, pt, hg); u, nx, nz = gevel(q, n, hg); boven = q[1] > 8.80; y = q[1] - np.where(boven, 8.77, 8.02); h = np.where(boven, .76, .80); px = p[2] / O.f; voor = np.abs(nz) > np.abs(nx); a = (u / 1.02 + .25 * boven) % 1 * 1.02 / px
        t = np.where(a < 1, 1, 0); t = np.where((y > h - px * 1.3) & (a >= 1), 0, t); t = np.where(y < px * 1.4, 1, t); t = np.where((y < px * 1.2) & (a > 2), 2, t); t = np.where((y >= px * 1.4) & (y < h * .55) & (a >= 3.2) & (a >= 1), 1, t); t = np.where(voor, t, np.minimum(t + 1, 2)); return li, np.where(n[1] > .8, tq, np.where(n[1] < -.5, tq + 2, tq + t))
    for j, (w, y, h) in enumerate(((3.15, 8.42, .40), (2.35, 9.15, .38))): vast(pt, hg, lambda q, w=w, y=y, h=h: doos3((q[0], q[1], q[2]), (0, y, 0), (w - .22 * (q[1] - y), h, w - .22 * (q[1] - y)), .06) * .9, 14, Mat(tq, 3, [.58, .34], tex=dakt), 121 + j)
    # obelisken: slank, in stukken gebouwd, met een punt
    def obelisk(sx, sy, h, w, a, id_):
        g = O.grond(sx, sy); q_ = g[2] / O.f; h, w = h * q_, w * q_ / 2; sg_ = [0, .16, .34, .52, .70, .86]
        def f(q): t = np.clip(q[1] / h, 0, 1); i = np.clip(np.searchsorted(sg_, t, 'right'), 1, 6); u = np.maximum(np.abs(q[0]), np.abs(q[2])); lijf = np.maximum(u - w * (1.05 - .085 * i), q[1] - h * .90); punt = np.maximum((u - w * .56 * np.clip((1 - t) / .12, 0, 1)) * .7, np.maximum(h * .88 - q[1], q[1] - h)); return np.maximum(np.minimum(lijf, punt), -.1 - q[1]) * .85
        def tex(p, n, li):
            q = draai(p, g, a); t = q[1] / h; px = p[2] / O.f / h; d = np.min([np.abs(t - v) for v in sg_[1:]], 0); on = np.min([np.where(t < v, v - t, 9) for v in sg_[1:]], 0); v = np.full(len(li), -1); u, nx, nz = gevel(q, n, a); W_ = w * (1.05 - .085 * np.clip(np.searchsorted(sg_, np.clip(t, 0, 1), 'right'), 1, 6)); li = li + .75 * metsel(u, q[1], p[2] / O.f, p[2] / O.f, 61 + id_, h * .08, w * 1.0, .6, .12, .12); li = np.where(d < px * .5, li - .25, np.where(on < px * 1.6, li + .10, li))
            hoek = (np.maximum(np.abs(q[0]), np.abs(q[2])) - np.minimum(np.abs(q[0]), np.abs(q[2])) < W_ * .10) & (np.sin(t * 60 + id_) > -.5); li = np.where(hoek, li + .3, li)
            ink = np.maximum(np.abs(u % 31.7 - 31.7 * (u % 31.7 > 15)) - w * .30, np.abs((t - .43) * h) - h * .055); v[(np.abs(ink) < px * h * .5) & (np.abs(n[1]) < .5)] = st + 3
            mo = t * h - h * (.030 + .022 * np.sin(u / w * 5) + .02 * np.sin(u / w * 11 + 1)); v[mo < 0] = bo + 1; v[(mo < 0) & (mo > -px * h * 1.1)] = bo; return li, v
        vast(g, a, f, h * 1.05, Mat(st, 5, G, tex=tex), 200 + id_)
    obelisk(17, 86, 74, 15, .5, 0); obelisk(229, 57, 50, 10, .12, 1)
    def stele(sx, sy, w, h, a, kn, id_):
        g = O.grond(sx, sy); q_ = g[2] / O.f; w, h, d = w * q_ / 2, h * q_, w * q_ * .36
        def f(q): x, y, z = q; x = x - kn * y; return np.maximum(doos3((x, y, z), (0, h / 2, 0), (w * (1 - .10 * y / h), h / 2 + .1, d), .05), (y - h + .5 * w * np.abs(x / w) ** 2.2)) * .9
        def tex(p, n, li):
            x, y, z = draai(p, g, a); x = x - kn * y; px = p[2] / O.f; voor = (np.abs(n[1]) < .5) & (z < -d * .8); X, Y = x / px, (y - h * .60) / px; vak = np.maximum(np.abs(X) - w / px * .45, np.abs(Y) - h / px * .22); v = np.full(len(li), -1); li = np.where(voor & (np.abs(vak) < .55), li - .22, li); v[voor & (np.hypot(X, Y) < 1.3)] = gd + 2; return li, v
        vast(g, a, f, h * .62 + w, Mat(st, 5, G, tex=tex), 210 + id_)
    stele(60, 63, 8, 20, .35, .02, 0)
    BL = [(44, 69, 10, 9, 8, .5, 0), (72, 74, 7, 6, 6, .35, 0), (216, 100, 9, 8, 8, .4, 0), (228, 103, 6, 4, 5, -.3, 0)]; D += blokken(O, st, BL, G, soort=1)
    # bos rondom, wijkend achter de tempel
    BC = [bo, bo + 1, bo + 2, bo + 3, bo + 3]; b[(yy > 36 + 3 * np.sin(xx * 2 * np.pi / 64)) & (yy < 47)] = bo + 3
    for x, y, a in ((40, 26, 9), (52, 30, 8), (182, 29, 8), (196, 25, 9), (6, 18, 11), (24, 21, 11), (212, 20, 10), (247, 14, 11), (232, 17, 11), (62, 36, 7), (74, 38, 6), (150, 38, 6), (162, 37, 6.5), (174, 36, 7), (188, 35, 8), (202, 34, 9), (218, 32, 10), (236, 31, 10), (252, 31, 10), (14, 33, 10), (32, 34, 9), (48, 37, 8)): boomkroon(b, x, y, a, BC, a > 8.5)
    bosvoet(b, bo, 47, [(6, 38, 8.5), (38, 40, 7), (52, 44, 3.4), (66, 43, 4.6), (164, 43, 4.6), (181, 40, 7.5), (194, 44, 3.2), (207, 41, 6), (241, 39, 8), (28, 44, 4)], BC, bo + 3)
    r = reken(O, D); gr = (r['idn'] == -2) & (yy >= 47)
    X, Z = r['p'][0], r['p'][2]; c = O.scherm(*(pt[[0]] + 11.8 * np.sin(-hg)), 0, pt[2] - 11.8 * np.cos(hg)); yk = np.array([50, 54, 60, 68, 78, 92, 112.]); mid = np.interp(yy, yk, [c[0], c[0], 91, 96, 104, 110, 112]); hw = np.interp(yy, yk, [10, 11, 12, 14, 17, 22, 30]); e = np.abs(xx - mid + 1.2 * np.sin(yy * .27) + 1.0 * np.sin(yy * .13 + 2)) - hw; pad = gr & (e < 0) & (yy > 48); b[pad] = pa; b[pad & (e > -1.6)] = pa + 1
    sch = gr & (r['sch'] < .5); b[sch] = np.where(pad, pa + 1, sg)[sch]; blokvoet(b, BL, sg, gr & ~pad)
    zet(b, r, D, k_); tr = next(i for i, d in enumerate(D) if d.groep == 110)
    m = (r['idn'] == tr) & (b != k_); ys = np.nonzero(m.any(1))[0]
    for y in ys: j = ys[-1] - y; b[y][m[y]] = st + 2 if j % 2 == 0 else lt + (60 - j // 2) % 6            # om en om een stootkant en een lichte trede
    vrij = (b == L) & (yy > 48); GR = (bo, bo + 1, bo + 2)
    for x, y, a in ((36, 56, 4), (166, 51, 3.4), (72, 96, 5), (240, 102, 6), (47, 54, 3), (213, 50, 4), (244, 58, 4)): struikje(b, x, y, a, [bo, bo + 1, bo + 2, bo + 3], sg, vrij)
    vrij = (b == L) & (yy > 48)
    for x, y, h in ((48, 82, 6), (54, 84, 5), (152, 96, 6), (159, 99, 7), (166, 97, 5), (190, 104, 7), (198, 106, 6), (36, 92, 6), (226, 86, 5), (124, 72, 4), (10, 96, 6), (74, 62, 3)): graspol(b, x, y, h, GR, 0, vrij)
    polletjes(b, ((26, 74), (56, 92), (134, 84), (178, 94), (216, 100), (240, 92), (140, 106), (66, 68)), sg, (b == L) & (yy > 48))
    for x, y, w in ((98, 66, 3), (106, 80, 4), (97, 88, 3), (118, 98, 4), (104, 60, 2), (112, 106, 3)): X_ = np.arange(-w, w + 1); Y_ = np.round(y + 1.2 * np.cos(X_ / w * 1.5)).astype(int); q = b[Y_, x + X_] == pa; b[Y_[q], x + X_[q]] = pa + 1
    for x, y, w in ((84, 63, 2), (87, 65, 1.6), (87, 82, 2.6), (91, 85, 2), (127, 88, 2.6), (92, 101, 2.4), (111, 64, 2), (137, 100, 3), (83, 60, 1.5)): b[ell(x + 1, y + .4, w * 1.3, 1.2) < 1] = np.where(b == L, sg, pa + 1)[ell(x + 1, y + .4, w * 1.3, 1.2) < 1]; q = ell(x, y - w * .35, w, w * .72); b[q < 1] = np.where(dx_(x) / w + (yy - y + w * .35) / w < -.35, st, np.where(dx_(x) / w + (yy - y + w * .35) / w < .55, st + 1, st + 2))[q < 1]
    q = b[43:46, 55:65]; kop_ = (yy[43:46, :1] - 43); m = (q >= st) & (q <= st + 2); q[m & (kop_ < 2)] = bo; q[m & (kop_ == 2) & (np.sin(xx[43:46, 55:65] * 1.7) > -.2)] = bo + 1
    # strijdplekken: grasheuvels op paarse rots
    pf = s.k([(186, 230, 200)], [(222, 154, 166)], [(66, 74, 138)])
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (bo, pf, bo), (st + 1, st + 2, st + 3, st + 4), sg, sd, 9, .04, ((bo, bo + 1, bo + 2), 4), (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113))
        polletjes(b, ((150, 62), (196, 70), (168, 74), (212, 63)) if p_ is FOE else ((40, 106), (80, 108)), bo, m & (b == pf)); richels(b, al & ~m, (st + 3, st + 4), sd); begroei(b, ((133, 68, 3), (218, 71, 3), (190, 58, 3)) if p_ is FOE else ((24, 109, 5), (62, 107, 3), (104, 109, 5)), m, pf, (bo, bo + 1, bo + 2), (st, st + 2), sd + 2)
    hemel(s, (196, 10, 6), (176, 30, 10), (150, 11, 7))
    n = s.anders[2]; rs = np.random.default_rng(8)
    for _ in range(70):
        x, y = int(rs.integers(1, 255)), int(rs.integers(1, 34))
        if (n[max(y - 2, 0):y + 3, np.arange(x - 2, x + 3) % W] == L).all(): n[y, x] = st if rs.random() < .5 else st + 1
    s.kl = dict(k_=k_, st=st, tq=tq, bo=bo, pa=pa, sg=sg, lt=lt, gd=gd); s.paletten = PALET.get(s.naam); return s


# ================================================================ 4. Inti Trail: het pad klimt tree voor tree de berg op, hoog boven de wolken
def inkapad():
    s = start('inkapad', [(0, (54, 132, 226), (74, 64, 150), (8, 12, 52)), (26, (128, 196, 250), (232, 116, 134), (24, 40, 100)), (47, (224, 242, 255), (255, 212, 146), (70, 90, 160)),
                          (48, (190, 222, 120), (244, 184, 104), (66, 102, 138)), (78, (160, 206, 98), (216, 144, 88), (48, 78, 122)), (111, (124, 178, 84), (164, 96, 80), (32, 52, 96))], [(112, 158, 88), (142, 82, 76), (26, 40, 82)])
    b = s.img; k_ = s.k([(62, 34, 52)], [(66, 22, 46)], [(14, 10, 38)])
    ora = kls(s, [(252, 184, 132), (236, 136, 88), (196, 90, 64), (136, 56, 58)], [(255, 180, 108), (238, 118, 74), (184, 66, 66), (118, 38, 62)], [(140, 118, 172), (106, 80, 146), (74, 50, 116), (44, 28, 82)])
    pa = kls(s, [(222, 174, 214), (180, 124, 182), (132, 80, 146), (88, 50, 106)], [(255, 174, 170), (214, 112, 150), (150, 62, 126), (96, 36, 92)], [(128, 116, 190), (92, 78, 158), (62, 48, 122), (36, 26, 84)])
    gl = kls(s, [(198, 226, 112), (142, 194, 82), (82, 146, 76), (46, 96, 74)], [(255, 206, 106), (214, 150, 78), (152, 94, 74), (94, 50, 68)], [(74, 116, 144), (50, 84, 124), (34, 58, 100), (20, 34, 76)])
    pd = kls(s, [(252, 230, 188), (224, 188, 146), (166, 120, 110)], [(255, 220, 164), (240, 164, 122), (164, 86, 98)], [(156, 150, 196), (112, 106, 162), (68, 62, 118)])
    sg = gl + 1
    gd = kls(s, [(255, 224, 108), (232, 164, 60), (164, 98, 56)], [(255, 220, 112), (244, 144, 62), (158, 70, 64)], [(196, 178, 170), (138, 114, 140), (80, 60, 106)])
    wo = kls(s, [(255, 255, 255), (238, 244, 255), (200, 206, 240), (146, 142, 192), (96, 88, 140)], [(255, 238, 208), (255, 208, 176), (238, 162, 162), (174, 104, 146), (110, 58, 112)], [(154, 170, 226), (118, 130, 198), (84, 92, 166), (62, 66, 136), (42, 40, 98)]); gr = wo + 1
    O = Oog(9., 48., 220., 128.); D = []; hart = np.array([0, 0, 108.])
    def straal(h, i): return 1 + .13 * np.sin(3 * h + i * 1.9) + .06 * np.sin(7 * h + i * 3.1) + .025 * np.sin(13 * h + i)
    LG = ((33, -3, 6.2, ora, gl), (26.5, 4, 12.0, pa, gl), (20.5, 10.5, 16.8, ora, gl), (14.3, 15, 21.2, gr, wo), (8.2, 20, 24.4, gr, wo)); MID = (0, 2.5, -2.5, 1.5, .5)
    ST = (-.70, .34, -.36, .30, -.05)
    for i, (R, y0, y1, c, tp) in enumerate(LG):
        def f(p, R=R, y0=y0, y1=y1, i=i):
            x, z = p[0] - MID[i], p[2] - hart[2]; h = np.arctan2(x, -z); q = np.hypot(x, z); u = q - R * straal(h, i) + .22 * (p[1] - y0) + .8 * np.sin(h * 9 + i * 2 + .10 * p[1]) + .22 * np.sin(p[1] * 2.1 + np.sin(h * 5 + i)); v = np.maximum(p[1] - y1 + .20 * (q - R * .72), y0 - 2 - p[1]); rr = 1.1
            return (np.hypot(np.maximum(u + rr, 0), np.maximum(v + rr, 0)) + np.minimum(np.maximum(u + rr, v + rr), 0) - rr) * .7
        def tex(p, n, li, R=R, y0=y0, y1=y1, i=i, c=c, tp=tp):
            x, z = p[0] - MID[i], p[2] - hart[2]; h = np.arctan2(x, -z); q = np.hypot(x, z); px = p[2] / O.f; top_ = (n[1] > .62) & (p[1] > y1 + .20 * (R * .72 - q) - 1.1); v = np.full(len(li), -1); rand_ = p[1] > y1 + .20 * (R * .72 - q) - px * 1.4
            y_ = p[1] + .55 * np.sin(h * 5 + i * 1.3) + .25 * np.sin(h * 13 + i); lg = np.array([-9, .9, 2.0, 3.9, 5.0, 6.9, 8.2, 30]) + y0; k_l = np.searchsorted(lg, y_); vo = np.min(np.abs(y_[None] - lg[:, None]), 0)
            li = np.clip(li, .14, 1) + .07 * np.where(k_l % 2, 1, -1) - .22 * ((vo < px * .55) & (np.sin(h * 11 + k_l * 2.4 + i) > -.45)); bn = np.hypot(q / R - .84, 0) < .035
            v[top_] = np.where(li > .62, tp, tp + 1)[top_]; v[~top_ & rand_] = tp + (2 if tp == gl else 1); return li, v
        D.append(Ding(f, hart + (0, (y0 + y1) / 2, 0), R * 1.25, Mat(c, 4, [.66, .45, .25], tex=tex), rand=True, groep=100 + i))
    trd = []
    for i, (R, y0, y1, c, tp) in enumerate(LG):
        h = ST[i]; rr = R * straal(np.float64(h), i) - .5; m_ = hart + (MID[i] + np.sin(h) * rr, 0, -np.cos(h) * rr); br = (2.0, 1.8, 1.6, 1.4, 1.2)[i]; a0 = 0 if i == 0 else y0 + 1.; a1 = y1 + .2; L_ = (a1 - a0) * .55
        def st_(q, a0=a0, a1=a1, L_=L_, br=br): t = np.clip((q[2] + L_) / (L_ + .8), 0, 1); return np.maximum(np.maximum(np.abs(q[0]) - br, q[1] - a0 - (a1 - a0) * t), np.maximum(-L_ - q[2], q[2] - 2.5)) * .6
        D.append(Ding(lambda p, st_=st_, m_=m_, h=h: st_(draai(p, m_, h * .6)), m_ + (0, (a0 + a1) / 2, 0), 7, Mat(pd, 2, [.4]), groep=200 + i)); trd.append((len(D) - 1, gr if i != 2 else pd))
    # de tempel op de top
    T0 = hart + (.5, 23.2, -1.5)
    for w, y, hh, k, n_ in ((5.4, .5, 1.2, pd, 3), (3.9, 2.5, .95, pd, 3), (2.4, 4.4, 1.1, pd, 3), (3.2, 6.2, .85, gd, 3)): D.append(Ding(lambda p, w=w, y=y, hh=hh: doos3(draai(p, T0, .2), (0, y, 0), (w, hh, w), .1), T0 + (0, y, 0), w * 1.8 + hh, Mat(k, n_, [.60, .36], tex=lambda p, n, li, y=y, hh=hh: (np.where(n[1] > .6, 1, li - .30 * (p[1] < T0[1] + y - hh + .55)), np.where((y == 4.4) & (np.abs(p[0] - T0[0] + .4) < .7) & (p[1] < T0[1] + 5.1) & (n[2] < -.5), k_, -1))), groep=300 + int(y * 10)))
    # zee van wolken: rijen koppen, verder weg kleiner
    def kop(i, x, Y, q, vlak=True):
        m = (ell(x, Y, q, q * .62) < 1) & vlak; i[m] = wo + 1; i[m & (ell(x + q * .16, Y + q * .20, q * .98, q * .62) >= 1)] = wo; i[m & (ell(x - q * .13, Y - q * .16, q * 1.02, q * .66) >= 1)] = wo + 2
    def bank(i, rijen, sd):
        """rijen ronde wolkenkoppen: elke kop heeft een lichte rand linksboven, een effen buik en een schaduw waar hij in de volgende rij zakt"""
        rg = np.random.default_rng(sd)
        for y, a in rijen:
            n_ = max(3, int(round(256 / (a * 1.75)))); X = (np.arange(n_) + rg.uniform(0, 1)) * 256 / n_ + rg.uniform(-.25, .25, n_) * a; A = a * rg.choice([.72, .9, 1.1, 1.35], n_)
            for x, q in sorted(zip(X, A), key=lambda v: v[1]):
                kop(i, x, y + (a - q) * .35 + rg.uniform(-.1, .1) * a, q)
    b[yy > 47] = wo + 2; bank(b, ((52, 5), (57, 7), (63, 9)), 3)
    r = reken(O, D, 170.); idn = r['idn']; zet(b, r, D, k_, 7)
    for i, c in trd:
        m = (idn == i) & (b != k_); ys = np.nonzero(m.any(1))[0]
        for y in ys: X = np.nonzero(m[y])[0]; b[y, X] = c if (ys[-1] - y) % 2 else c + 1; b[y, X[-1]] = ora + 2 if c == pd else gr + 2
    b[yy > 80] = wo + 2; bank(b, ((74, 10), (83, 13), (95, 17), (109, 21)), 8)
    # de rand waar je staat: een graswei met een pad, een bleke ronde toren en een steenstapel met koorden
    Q = Oog(4., 48., 220., 150.); rnd = [(-48, 60), (-38, 56), (-24, 54.5), (-10, 55.5), (12, 58), (32, 61), (46, 65), (55, 71), (61, 79), (76, 87), (98, 93), (114, 101), (121, 113), (-26, 113), (-22, 98), (-34, 84), (-46, 74)]
    wei = omtrek(rnd, 7, 1.); wei[:, 128:200] = False; b[wei] = L; D2 = []
    def vast(c, f, r_, mat, groep, rand=True): D2.append(Ding(lambda p: f(p - c[:, None]), c, r_, mat, rand=rand, groep=groep))
    g = Q.grond(230, 57); RT, HT = 3.9, 14.6; g = np.array([g[0], 0, g[2]])
    def tor(p, n, li):
        q = p - g[:, None]; h = np.arctan2(q[0], -q[2]); px = p[2] / Q.f; v = np.full(len(li), -1); de = np.maximum(np.abs(h * RT + .7) - 1.15, q[1] - 4.2); v[de < .4] = gr + 2; v[(de < 0)] = k_; li = li + metsel(h * RT, q[1], px / np.clip(np.cos(h), .3, 1), px, 71, 1.6, 3.0, .9, .10, .10) + .10; return li, v
    vast(g, lambda q: np.maximum(np.hypot(q[0], q[2]) - RT - .6 * np.clip(1 - q[1] / 5, 0, 1) ** 2, np.abs(q[1] - HT / 2) - HT / 2) * .85, 20, Mat(gr, 4, [.66, .42, .22], tex=tor), 1)
    vast(g, lambda q: np.maximum(np.hypot(q[0], q[2]) - RT - .8, np.abs(q[1] - HT) - .85) - .15, 24, Mat(gr, 4, [.62, .40, .22]), 2)
    vast(g, lambda q: np.maximum(np.hypot(q[0], q[2]) - RT * (1 - np.clip((q[1] - HT - .8) / 4.6, 0, 1) ** 1.6) , np.maximum(HT - q[1], q[1] - HT - 5.2)) * .7, 26, Mat(gd, 3, [.70, .44], tex=lambda p, n, li: (li - .10 * (p[1] < HT + 1.9) - .24 * (np.sin(np.arctan2(p[0] - g[0], g[2] - p[2]) * 9 + p[1] * .8) > .25), np.full(len(li), -1))), 3)
    # steenstapel met gekleurde koorden, rotsblokken
    BL = [(250, 70, 11, 9, 8, -.4, 0), (9, 103, 11, 8, 8, .4, 0), (239, 92, 9, 7, 7, .3, 0)]; D2 += blokken(Q, ora, BL, [.70, .46, .22], soort=2)
    r2 = reken(Q, D2, 150.); gr2 = (r2['idn'] == -2) & wei; b[gr2 & (r2['sch'] < .5)] = sg
    r2['idn'] = np.where((r2['idn'] >= 0), r2['idn'], -1); zet(b, r2, D2, k_)
    plekje = (b == L) & (yy > 50)
    # het pad naar de rand
    yk = np.array([60, 66, 74, 84, 96, 112.]); mid = np.interp(yy, yk, [2, 8, 22, 38, 52, 66]); hw = np.interp(yy, yk, [4, 5, 7, 9, 12, 16]); e = np.abs(dx_(0) - mid + 1.2 * np.sin(yy * .3)) - hw; pad = plekje & (e < 0); b[pad] = pd; b[pad & (e > -1.4)] = pd + 1
    bin_ = wei & np.roll(wei, 1, 0) & np.roll(wei, -1, 0) & np.roll(wei, 1, 1) & np.roll(wei, -1, 1); b[wei & ~bin_ & ((b == L) | (b == sg)) & (yy < 111)] = gl + 2
    vrij = (b == L) & (yy > 52); GR = (gl + 1, gl + 2, gl + 3)
    for x, y, h in ((8, 82, 5), (100, 104, 6), (246, 80, 5), (20, 98, 6), (112, 109, 6), (252, 100, 6)): graspol(b, x, y, h, GR, 0, vrij, x)
    # paarse boom
    PB = [pa, pa + 1, pa + 2, pa + 3, pa + 3]; b[(ell(48, 66, 10, 2) < 1) & vrij] = sg; buis2(b, [(44.5, 66), (44, 52)], [1.9, 1.5], [ora + 2, ora + 3], (.45,))
    loof(b, 44, 43, 14, 10, [pa, pa + 1, pa + 2, pa + 3, pa + 3], 8, 6)
    # strijdplekken: een uitstekende rots boven de wolken en de wei zelf
    wand2(b, [(134, 72), (150, 76), (200, 77), (226, 71), (224, 84), (216, 92), (212, 104), (204, 113), (150, 113), (146, 100), (138, 90)], 5, [ora, ora + 1, ora + 2, ora + 3], .60, 7., 14.)
    for x, y, a in ((146, 101, 9), (222, 98, 9), (137, 108, 12), (228, 107, 10), (154, 112, 11), (208, 112, 12), (180, 116, 15)): kop(b, x, y, a, ~wei)
    pf = s.k([(206, 232, 134)], [(255, 206, 124)], [(82, 122, 152)])
    for p_, sd in ((FOE, 5), (ME, 9)):
        m, al = plaat(b, p_, (gl + 1, pf, gl + 1), (ora, ora + 1, ora + 2, ora + 3), ora + 3 if p_ is FOE else sg, sd, 9, .04, ((gl + 1, gl + 2, gl + 3), 4), (128, 142, 160, 182, 199, 216) if p_ is FOE else (14, 36, 92, 113))
        polletjes(b, ((150, 62), (196, 70), (168, 74), (212, 63)) if p_ is FOE else ((40, 106), (80, 108)), gl + 1, m & (b == pf)); richels(b, al & ~m, (ora + 2, ora + 3), sd); begroei(b, ((134, 69, 3), (216, 70, 3), (188, 58, 3)) if p_ is FOE else ((22, 109, 3), (58, 107, 5), (98, 108, 5), (108, 110, 3)), m, pf, (gl + 1, gl + 2, gl + 3), (wo + 1, wo + 3), sd + 4)
    polletjes(b, ((6, 74), (26, 90), (46, 88), (60, 95), (14, 88), (88, 101), (243, 84), (36, 80)), sg, (b == L) & (yy > 54))
    for x, y, w in ((12, 71, 2), (24, 80, 3), (34, 88, 3), (47, 97, 4), (31, 77, 2)): X_ = np.arange(-w, w + 1); Y_ = np.round(y + 1.2 * np.cos(X_ / w * 1.5)).astype(int); q = b[Y_, x + X_] == pd; b[Y_[q], x + X_[q]] = pd + 1
    buis2(b, [(21, 55), (21, 42)], [1.4, 1.1], [ora + 3, k_], (.0,))
    b[(ell(25, 67, 15, 2.2) < 1) & (b == L)] = sg
    for x, y, u, v in ((22, 53, 3.6, 3), (17, 57, 4.4, 3.4), (26, 57, 4.6, 3.4), (13, 62, 4.4, 3.6), (30.5, 62, 4.6, 3.6), (21.5, 61.5, 5, 3.8), (17, 65, 4.4, 3.2), (26.5, 65.5, 5, 3.2)):
        e = ell(x, y, u, v); b[ell(x, y, u + 1, v + 1) < 1] = k_; q = e < 1; w = dx_(x) / u * .55 + (yy - y) / v; b[q] = np.where(w < -.35, gr, np.where(w < .40, gr + 1, gr + 2))[q]
    # koorden met wimpels die wapperen in de wind; de wolken ademen langzaam
    q = b[56:72, 96:112]; q[(q >= ora) & (q <= ora + 2)] = pa + 3
    basis = b.copy(); beelden = []; zee = (basis >= wo) & (basis <= wo + 2) & (yy > 70) & (yy < 96) & (xx > 58) & (xx < 126)
    for f in range(6):
        i = basis.copy()
        for (x1, y1), ks in (((3, 66), (ora + 1, gd, pa + 1)), ((40, 67), (gd, pa + 1, ora + 1))):
            pt = boog([(21, 43), ((21 + x1) / 2 - (.6 if x1 < 21 else -.6), 57), (x1, y1)], 26)
            for j, (x, y) in enumerate(pt): i[int(round(y)), int(round(x))] = gr + 3
            for j, n_ in enumerate((4, 10, 16)):
                x, y = pt[n_]; w = np.sin((f - j * 1.6) * np.pi / 3); X, Y = int(round(x)), int(round(y)) + 1
                for dy, br in ((0, 3), (1, 3), (2, 2), (3, 1)):
                    for dx in range(br):
                        x_ = X + dx + int(round(w * dy * .45 + .3)); i[Y + dy, x_] = ks[j % 3] + (dx == br - 1 and dy > 0)
        for j, (x, y, a) in enumerate(((74, 79, 9), (108, 80, 11), (90, 84, 11), (124, 90, 10), (106, 93, 13))): w = np.sin((f - j * 1.3) * np.pi / 3); kop(i, x + .8 * np.cos((f - j * 1.3) * np.pi / 3), y - .9 * w, a * (1 + .05 * w), zee)
        beelden.append(i)
    s.img = b = beelden[0]; s.film((0, 40, 40, 40), beelden, 9); s.film((56, 64, 72, 32), beelden, 14)
    hemel(s, (206, 10, 6), (176, 38, 9), (214, 11, 7))
    s.kl = dict(k_=k_, ora=ora, pa=pa, gr=gr, gl=gl, pd=pd, gd=gd, wo=wo); s.paletten = PALET.get(s.naam); return s


SCENES = [verlatenruines, ruinestad, psychictempel, inkapad]


if __name__ == '__main__':  # na bouw.py: het vel met ook het gevechtsscherm (grote en kleine Pokemon)
    from PIL import Image, ImageDraw, ImageFont
    H = os.path.dirname(os.path.abspath(__file__)) + '/'; GP = H + '../../../../graphics/pokemon/'
    def mon(naam,kant):
        a=np.array(Image.open(f'{GP}{naam}/{kant}.png'))[:64,:64]; P=np.array([[int(q) for q in l.split()] for l in open(f'{GP}{naam}/normal.pal').read().split('\n')[3:19]],np.uint8); o=np.zeros((64,64,4),np.uint8); o[...,:3]=P[a%16]; o[...,3]=(a%16>0)*255; return Image.fromarray(o)
    def gevecht(im,foe,ik):
        im=im.crop((0,0,240,112)).convert('RGBA'); f=mon(foe,'anim_front'); im.paste(f,(144,5),f); r=mon(ik,'back'); im.paste(r,(32,50),r); q=ImageDraw.Draw(im)
        for k in ((0,15,120,36),(125,77,239,108)): q.rectangle(k,fill=(40,44,56),outline=(230,230,230))
        return im.convert('RGB')
    S=(('verlatenruines','Silent Ruins'),('ruinestad','Las Ruincas'),('psychictempel','Temple of Change'),('inkapad','Inti Trail'))
    w,h=720,336; v=Image.new('RGB',(5*(w+8),4*(h+38)),(24,24,32)); d=ImageDraw.Draw(v); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    for i,(n,t) in enumerate(S):
        y=i*(h+38); ims=[Image.open(H+f'beeld/{n}_{x}.png').convert('RGB').crop((0,0,240,112)) for x in ('dag','avond','nacht')]; ims+=[gevecht(ims[0],'charizard','tyranitar'),gevecht(ims[0],'pikachu','growlithe')]
        for j,(im,k) in enumerate(zip(ims,('dag','avond','nacht','gevecht, groot','gevecht, klein'))): v.paste(im.resize((w,h),0),(j*(w+8),y+30)); d.text((j*(w+8)+4,y+4),f'{t}: {k}',(255,255,255),ft)
    v.save(H+'vel_g3_oud.png')
