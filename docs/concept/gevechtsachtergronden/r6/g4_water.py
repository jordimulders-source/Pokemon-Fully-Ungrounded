"""Ronde 6, reeks 4, groep water: onderwater_2 = onderwater (g3_water.py) met dezelfde compositie, kleuren en beweging, maar opnieuw getekend: scherpe omtrek, duidelijke
constructie en tinten met strakke grenzen die de vorm volgen. Koraal met dikke ronde takken, wier als brede linten met een nerf, een schip met leesbare gangen (planken), rotsen uit
grote ronde pijlers. Gebruik: python3 g4_water.py (bouwt en maakt vel_g4_water.png)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import heel, L, W, H, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_
from droom import kls, ell, tint, kei2, LI
from g3_oud import start
from g3_water import BU, films

NEER = lambda m, n=1: np.pad(m, ((n, 0), (0, 0)))[:H]
OP = lambda m, n=1: np.pad(m, ((0, n), (0, 0)))[n:]
RE = lambda m, n=1: np.roll(m, n, 1)
VW = np.arange(W)


def rein(q, m, n=5):
    """tintvlekjes van minder dan n pixels (aaneengesloten, zonder diagonalen) gaan op in de tint waar ze het meest aan grenzen"""
    q = q.copy()
    for _ in range(3):
        gezien = ~m; weg = False
        for y, x in zip(*np.nonzero(m)):
            if gezien[y, x]: continue
            st, D, bu = [(y, x)], [(y, x)], []; gezien = gezien.copy() if gezien is m else gezien; gezien[y, x] = True
            while st:
                a, e = st.pop()
                for da, de in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                    c, g = a + da, (e + de) % W
                    if not (0 <= c < H and m[c, g]): continue
                    if q[c, g] != q[y, x]: bu.append(int(q[c, g]))
                    elif not gezien[c, g]: gezien[c, g] = True; st.append((c, g)); D.append((c, g))
            if len(D) < n and bu:
                v = max(set(bu), key=bu.count); weg = True
                for a, e in D: q[a, e] = v
        if not weg: break
    return q


# ================================================================ koraal
def tak(pts, dikte):
    """een tak met ronde top: (masker, licht). Het licht loopt als banen langs de tak en buigt aan de top mee over de ronding"""
    p = np.array(boog(pts, 20)); rr = np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(dikte)), dikte)
    d = np.stack([np.hypot(dx_(x), yy - y) / r for (x, y), r in zip(p, rr)]); i = d.argmin(0); a, e = dx_(0) * 0, yy * 0.
    a = (xx - p[i, 0] + W / 2) % W - W / 2; a, e, d = a / rr[i], (yy - p[i, 1]) / rr[i], d.min(0)
    return d < 1, a * LI[0] + e * LI[1] + np.sqrt(np.clip(1 - d * d, 0, 1)) * LI[2]


def bos(b, takken, c, k_, g=(.86, .40, -.12), naad=None):
    """takken van achter naar voren; waar een tak voor een andere langs gaat komt een donkere naad, en om het geheel een omtrek. c = vier tinten, licht naar donker"""
    lg = np.full((H, W), -1); al = np.zeros((H, W), bool); c = np.array(c)
    for pts, dik, erbij in takken:
        m, l_ = tak(pts, dik); t = np.full((H, W), -1); tint(t, m, l_ - .30 * erbij, 0, g); r_ = BU(m) & al; lg[r_] = c[-1] if naad is None else naad; lg[m] = c[t[m]]; al |= m
    b[al] = lg[al]; o = BU(al); b[o] = k_; return al


def grondschaduw(b, x, y, a, c, e=1.8):
    q = ell(x + a * .45, y + .4, a * 1.15, e) < 1; b[q] = c


def vingers(b, x, y, a, c, k_, sch, V):
    """vingerkoraal: een paar dikke knotsen uit een gezamenlijke voet. V = (waar de top staat, hoogte, dikte, achteraan)"""
    if sch is not None: grondschaduw(b, x, y, a, sch)
    D = [([(x + u * a * .30, y - a * .06), (x + u * a * .82, y - h * a * .48), (x + u * a, y - h * a)], [d * a * .92, d * a * .84, d * a * 1.10], e) for u, h, d, e in V]
    return bos(b, [([(x - a * .36, y - a * .10), (x + a * .36, y - a * .10)], [a * .22, a * .22], 1), *D], c, k_)


def gewei(b, x, y, a, c, k_, sch, V, naad=None):
    """vertakt koraal: een stam die zich splitst; elke tak heeft een knop. V = (vanaf waar op de stam, richting x, hoogte, dikte, achteraan) in delen van a"""
    if sch is not None: grondschaduw(b, x, y, a * .8, sch)
    D = []
    for x0, y0, x1, y1, d, e in V: D.append(([(x + x0 * a, y - y0 * a), (x + (x0 * .35 + x1 * .65) * a, y - (y0 * .62 + y1 * .38) * a), (x + x1 * a, y - y1 * a)], [d * a, d * a * .88, d * a * 1.06], e))
    return bos(b, [([(x - a * .24, y - a * .06), (x + a * .24, y - a * .06)], [a * .15, a * .15], 1), *D], c, k_, naad=naad)


def pijpen(b, x, y, a, c, k_, sch, V):
    """buisjeskoraal: een paar wijde pijpen met een dikke lip en een donkere opening"""
    grondschaduw(b, x, y, a, sch, 2.2)
    for u, h, r_ in V:
        X0, X1, Y = x + u * a * .55, round(x + u * a), round(y - h * a); p = np.array(boog([(X0, y - r_ * .5), ((X0 + X1) / 2 + u * .8, (y + Y) / 2), (X1, Y)], 16)); m = np.zeros((H, W), bool); uu = np.zeros((H, W))
        for i in range(H):
            if p[-1, 1] <= i <= p[0, 1]: q = np.interp(i, p[::-1, 1], p[::-1, 0]); w_ = r_ * (.86 + .14 * abs(i - (y + Y) / 2) / max((y - Y) / 2, 1)); e = dx_(q)[i] / w_; m[i] = np.abs(e) < 1; uu[i] = e
        m |= ell(X0, y - r_ * .5, r_, r_ * .5) < 1; uu = np.where(yy > p[0, 1], dx_(X0) / r_, uu); t = np.select([uu < -.62, uu < .12, uu < .62], [0, 1, 2], 3); t = np.where((uu < -.62) & (yy > Y + (y - Y) * .72), 1, t)
        lip = ell(X1, Y, r_ + .8, r_ * .72) < 1; gat = ell(X1, Y, r_ - .6, 1.5) < 1; al = m | lip; b[BU(al)] = k_; b[m] = np.array(c)[t][m]; b[NEER(lip) & m & ~lip] = c[2]; b[lip] = c[0]; b[lip & (dx_(X1) > r_ * .45)] = c[1]; b[gat] = c[3]


def waaier(b, x, y, a, c, k_, sch):
    """zeewaaier: een opstaand geplooid blad op een korte steel. Vijf brede plooien met elk een licht en een donker vlak, een geschulpte rand en een lichte boord"""
    grondschaduw(b, x, y, a * .75, sch, 2.); X, Y = dx_(x), y - 2.5 - yy; h = np.arctan2(X, np.maximum(Y, .01)); d = np.hypot(X, Y) / a; n = 5; S = 1.22; f = (h + S) / (2 * S) * n; i = np.floor(f); g = f - i
    rand_ = 1.10 - .13 * np.abs(h) ** 2 + .11 * np.sqrt(np.clip(1 - (2 * g - 1) ** 2, 0, 1)); m = (np.abs(h) < S) & (d < rand_) & (Y > 0); t = np.where(g < .52, 0, 1) + (h > .42); t = np.where((g > .86) & (d > .22), 2 + (h > .42), t)
    t = np.where((d > rand_ - .15) & (g < .86), np.maximum(t - 1, 0), t); t = np.where((d < .30), np.maximum(t, 1) + (X > 0), t); t = np.clip(t, 0, 3); st = (np.abs(X) < 1.8 + .5 * (yy > y - 2)) & (yy >= y - 4) & (yy <= y); al = m | st
    b[BU(al)] = k_; b[m] = np.array(c)[t][m]; b[st] = np.array(c)[np.where(X < -.6, 1, 2)][st]; return al


# ================================================================ wier
def lint(b, x, y, h, br, buiging, seed, zw, c, k_):
    """een breed wierlint: smalle voet, breed blad, spitse top; de golf loopt van voet naar top. In het midden een doorlopende nerf, links het licht en rechts de schaduw; waar het lint van je
    weg draait wordt de hele breedte donkerder, waar het naar het licht draait lichter"""
    n = 110; t = np.linspace(0, 1, n); fs = seed * 1.7; amp = min(3.6, h * .085); golf = lambda t: np.sin(t * h * .17 + fs - .9 * np.sin(zw - t * 2.4)); cx = x + buiging * t ** 1.5 + amp * (golf(t) - golf(0 * t)) * np.minimum(1, t * 2.2) + 1.6 * t * np.sin(zw - t * 2.8 + seed * .5); cy = y - h * t
    w_ = br * np.minimum(1, .36 + t * 3.) * np.clip((1 - t) * 2.6, 0, 1) ** .7; w_ = np.maximum(w_, .5); tx, ty = np.gradient(cx), np.gradient(cy); s_ = np.hypot(tx, ty); nx, ny = -ty / s_, tx / s_
    A = xx[..., None] - cx; E = yy[..., None] - cy; A = (A + W / 2) % W - W / 2; i = np.hypot(A, E).argmin(-1); pak = lambda q: np.take_along_axis(q, i[..., None], -1)[..., 0]; A, E = pak(A), pak(E); u = A * nx[i] + E * ny[i]; m = (np.hypot(A, E) <= w_[i] + .05) & (yy <= y)
    hel = (tx / s_)[i]; T = t[i]; hu = hel + .07 * u; q = np.where(u < -.6, np.where(hu < .10, 0, 1), 1); q = np.where((u > .6), np.where(hu < -.10, 1, 2), q); nerf = (np.abs(u) <= .6) & (w_[i] > 1.7) & (T < .88) & (T > .06); q = np.where(nerf, np.where(hu > .20, 3, 2), q); q = np.where((u > .6) & ~nerf & (u > w_[i] - 1.1) & (hu > .24), 3, q); q = np.where(T < .07, 2, q)
    b[BU(m)] = k_; tt = np.zeros((H, W), int); tt[m] = q[m] + 1; b[m] = np.array(c)[q][m]; return m


# ================================================================ rots
US = np.where(xx < 128, xx + 256, xx)                       # de twee riffen zijn een massief dat achter de beeldrand om doorloopt


def terras(b, u0, u1, yt, yv, br, bank, ro, za, k_, seed, diep=4., krom=4.):
    """een terras van rifrots: een rij zware, ronde pijlers van ongelijke breedte en hoogte (br = grenzen), het licht volgt elke pijler. De onderste helft steekt als een bank uit, op een
    andere hoogte per pijler (bank, 0-1). Bovenop ligt zand dat over de rand hangt. yt, yv = hoogte van rand en voet. Geeft het masker"""
    r = np.random.default_rng(seed); n = len(br) - 1; dh, dv = r.uniform(-2.4, 2.2, n), r.uniform(-.8, 1.2, n); U = US.astype(float); f0 = (yy - yt) / (yv - yt); u = U + 1.1 * np.sin(yy * .23 + seed) + .5 * np.sin(yy * .51 + U * .05)
    mi = (u0 + u1) / 2; br = np.array(br, float); i = np.clip(np.searchsorted(br, u, 'right') - 1, 0, n - 1); lo = f0 > np.array(bank)[i]; uit = np.where(lo, 1.6, 0) * np.sign(U - mi); e = np.clip((u - uit - mi) / ((u1 - u0) / 2), -1.2, 1.2)
    ko = np.sqrt(np.clip(1 - np.abs(e) ** 4, 0, 1)); g = np.clip((u - br[i]) / (br[i + 1] - br[i]), 0, 1); bol = np.sqrt(np.clip(1 - (2 * g - 1) ** 2, 0, 1)); T = np.round(yt - krom * (1 - ko) + 1.5 * bol - .8 + dh[i] * bol).astype(int); V = np.round(yv - krom * .8 * (1 - ko) + 2. * bol - 1.2 + dv[i] * bol).astype(int)
    A = np.minimum(np.round(yt - krom * .5 - diep * ko - .6 + .9 * np.sin(U * .13 + seed) + .5 * np.sin(U * .31 + seed)).astype(int), T - 1); in_ = np.abs(e) < 1; wand = in_ & (yy >= T) & (yy <= V); top = in_ & (yy >= A) & (yy < T); al = wand | top
    for _ in range(2): al &= ~(~np.roll(al, 1, 1) & ~np.roll(al, -1, 1)); al &= OP(al) | NEER(al)
    wand &= al; top &= al; nx = 2 * g - 1; bl = np.round(T + np.array(bank)[i] * (V - T) + 1.8 * bol).astype(int); f = (yy - T) / np.maximum(V - T, 1)
    l_ = -.60 * nx + .60 * np.sqrt(np.clip(1 - nx * nx, 0, 1)) - .36 * e * np.abs(e) - .10 * f - .10 * (yy > bl); q = np.zeros((H, W), int); tint(q, wand, l_, 1, (.70, .34, -.04, -.42), 5); q = rein(np.clip(q - 1, 0, 4), wand)
    q = np.where(yy == bl, np.maximum(q - 1, 0), q); q = np.where((yy == bl + 1) & (g > .12), np.minimum(q + 2, 4), q); q = np.where(yy >= V - 1, np.minimum(q + 1, 4), q)
    naad = (np.roll(i, 1, 1) != i) & (e > -.94); q = np.where(naad, 4, q); q = np.clip(q, 0, 4); R = np.array(ro)
    b[al] = R[q][al]; hang = np.round(1.1 + 1.9 * bol * (.6 + .4 * np.sin(i * 2.7 + seed))).astype(int); lip = wand & (yy < T + hang); b[lip] = za[1]; b[lip & (e > .62)] = za[2]; o = wand & (yy == T + hang); b[o] = R[np.minimum(q + 1, 4)][o]
    b[top] = za[1]; b[al & (yy == T)] = za[0]; b[top & (e - .035 * (yy - A) > .70)] = za[2]; b[al & (yy == T) & (e > .74)] = za[1]; b[BU(al)] = k_; return al


def strijdplek(b, p, br, ro, za, seed, dik=9, golf=.04):
    """strijdplek van hetzelfde gesteente als het rif: zand bovenop, een rand van brede ronde koppen met een richel, zand dat over de rand hangt en een slagschaduw. Geeft het bovenvlak"""
    x, y, a, e = p; h = np.arctan2((yy - y) / e, dx_(x) / a); m = np.hypot(dx_(x) / a, (yy - y) / e) / (1 + golf * (.5 * np.sin(h * 3 + seed) + .4 * np.sin(h * 7 + seed * 2) + .2 * np.sin(h * 13 + seed * 3))) < 1
    br = np.array(br, float); n = len(br) - 1; r = np.random.default_rng(seed); i = np.clip(np.searchsorted(br, VW, 'right') - 1, 0, n - 1); g = np.clip((VW + .5 - br[i]) / (br[i + 1] - br[i]), 0, 1); nx = 2 * g - 1; bol = np.sqrt(np.clip(1 - nx * nx, 0, 1)); u = dx_(x)[0] / a
    kol = m.any(0); yb = np.where(kol, H - 1 - m[::-1].argmax(0), -99); D = np.round(dik * (1 - .55 * np.abs(u) ** 4) * (.72 + .28 * bol) + r.uniform(-.6, 1., n)[i]).astype(int); lo = yy - yb; z = kol & (lo > 0) & (lo <= D); al = m | z
    q = np.zeros((H, W), bool)
    for k in (1, 2, 3): q |= np.roll(NEER(al, k), min(k, 2), 1)
    b[heel(q & ~al & (yy > y), 4)] = za[3]
    l_ = np.broadcast_to(-.55 * nx + .58 * bol - .50 * u, (H, W)); q = np.zeros((H, W), int); tint(q, z, l_, 1, (.76, .38, .02, -.38), 5); q = rein(np.clip(q - 1, 0, 4), z); ri = np.round(D * .58 + 1.2 * bol).astype(int)
    q = np.where((lo == ri) & (D > 5), np.maximum(q - 1, 0), q); q = np.where((lo == ri + 1) & (D > 5) & (g > .1), np.minimum(q + 1, 4), q); q = np.where((np.roll(i, 1) != i) & (lo > 1), 4, q); q = np.where(z & (D > 2) & (~OP(al) | ~np.roll(al, 1, 1) | ~np.roll(al, -1, 1)), 4, q); b[z] = np.array(ro)[np.clip(q, 0, 4)][z]
    hang = np.round(1. + 1.6 * bol * (.62 + .38 * np.sin(i * 2.3 + seed))).astype(int); li = z & (lo <= hang); b[li] = za[1]; b[li & (u > .62)] = za[2]; b[m] = za[1]; b[m & ~NEER(m) & (yy < y)] = za[0]; b[m & ~RE(m) & (yy < y + e * .5)] = za[0]; o = m & (lo == 0) & (yy > y); b[o] = za[0]; b[o & (u > .8)] = za[2]; return m


# ================================================================ het schip
def schip(b, ho, k_, ro5):
    """het gezonken schip van de kaart in driekwart: links de spiegel (achterkant) in het licht, dan de opgebouwde achterplecht, een open dek waar je de binnenkant van het verre boord ziet, en
    een opzwaaiende boeg. De gangen (planken) lopen mee met de zeeg. Een gat in de zij met spanten, en een mast met een mars en een ra"""
    c = np.array([ho, ho + 1, ho + 2, ho + 3, k_]); f = lambda pts: (lambda p: np.interp(VW, p[:, 0], p[:, 1]))(np.array(boog(pts, 14)))
    N = f([(71, 42.), (84, 44.5), (98, 45.), (112, 42.5), (124, 37.5), (134, 30.5)]); V = f([(71, 38.), (86, 39.5), (100, 39.5), (113, 37.), (125, 33.), (134, 30.)])
    st = lambda y: np.interp(y, [30, 36, 44, 52, 60], [135, 133.6, 130.6, 126.6, 121.])                        # voorsteven
    al = np.zeros((H, W), bool); X = np.arange(W)
    # binnenkant van het verre boord, met spanten
    bi = (xx >= 86) & (xx < 133) & (yy >= np.round(V)) & (yy < np.round(N)); b[bi] = ho + 2; b[bi & (yy >= np.round(N) - 2)] = ho + 3
    for x in (94, 112, 119): b[bi & (np.abs(xx - x) < 1)] = ho + 3; b[bi & (xx == x - 1)] = ho + 1
    b[bi & (yy == np.round(V))] = ho; b[bi & (yy == np.round(V) + 1)] = ho + 1; al |= bi
    # mast: voet op het dek, van achter het nabije boord
    m1, l1 = tak([(105, 45), (103.6, 32), (101.5, 14)], [2.9, 2.5, 2.0]); m1 &= yy >= 13 + (xx % 3 == 0) * 2 - (xx == 101); mast = m1 & ~((yy > 40) & (yy >= np.round(N))); b[BU(mast) & ~(yy >= np.round(N))] = k_; u = xx - np.interp(yy, [14, 32, 45], [101.5, 103.6, 105]); w_ = np.interp(yy, [14, 45], [2.0, 2.9])
    b[mast] = c[np.select([u < -w_ * .45, u < w_ * .15, u < w_ * .62], [0, 1, 2], 3)][mast]
    # romp
    s_ = yy - np.round(N); romp = (xx >= 71) & (xx <= st(yy)) & (s_ >= 0) & (yy < 60); dik = np.interp(xx, [71, 100, 134], [4.6, 4.6, 3.]); r_ = np.floor(np.maximum(s_ - 2, 0) / dik).astype(int); fr = np.maximum(s_ - 2, 0) - np.round(r_ * dik)
    t = np.where(xx < 108, 1, np.where(xx < 123 - r_ * 1.5, 1, 2)) + (r_ >= 2) ; t = np.where((xx > 128 - r_ * 2.4), np.maximum(t, 2) , t); eerst = np.floor(np.maximum(s_ - 1 - 2, 0) / dik).astype(int) != r_; q = t.copy()
    q = np.where(np.roll(r_, -1, 0) != r_, np.minimum(t + 2, 3), q); q = np.where(eerst & (r_ == 0) & (xx < 118), 0, q)
    for x, r1 in ((82, 1), (93, 0), (113, 1), (104, 3), (120, 2), (88, 2)): q = np.where((np.abs(xx - x) < .5) & (r_ == r1) & (s_ > 1), 3, q)
    q = np.where(s_ == 0, 0, np.where(s_ == 1, 1 + (xx > 118), np.where(s_ == 2, 3, q))); romp_ = romp.copy(); b[romp] = c[np.clip(q, 0, 3)][romp]; al |= romp
    b[romp & ~np.roll(romp, -1, 1)] = ho + 3; b[romp & ~np.roll(romp, -2, 1) & np.roll(romp, -1, 1)] = ho + 1                                                    # steven
    # gat in de zij: afgebroken gangen met daarachter het donker en twee spanten
    gat = vlak([(96, 49), (99, 48), (103, 49), (108, 48), (112, 49), (110, 51), (112, 53), (108, 55), (109, 58), (99, 58), (97, 55), (94, 53), (96, 51)]) & romp; b[gat] = k_
    for x in (100, 106): q = gat & (np.abs(xx - x - (yy - 50) * .15) < 1.1); b[q] = ho + 3; b[q & ~np.roll(q, 1, 1)] = ho + 2
    b[NEER(gat) & romp & ~gat] = ho; b[RE(gat, -1) & romp & ~gat] = ho + 3; b[RE(gat) & romp & ~gat] = ho
    # achterplecht: dak, zijkant, spiegel
    zij = vlak([(72, 30), (91, 33), (90, 45), (72, 43)]); b[zij] = ho + 1; rel = np.round(yy - np.interp(xx, [72, 91], [30, 33])).astype(int); b[zij & (rel == 7)] = ho + 3; b[zij & (rel == 2)] = ho + 3; b[zij & (rel < 2)] = ho
    b[zij & (xx >= 89)] = ho + 2; ra = zij & (xx >= 79) & (xx <= 84) & (rel >= 4) & (rel <= 6); b[ra] = k_; b[ra & (rel == 6)] = ho + 3
    dak = vlak([(63, 28), (72, 30), (91, 33), (84, 30), (75, 28)]) & ~zij; b[dak] = ho + 1; b[dak & ~NEER(dak)] = ho
    sp = vlak([(63, 28), (72, 30), (74, 59), (67, 59)]); b[sp] = ho; rs = np.round(yy - np.interp(xx, [63, 72], [28, 30])).astype(int); b[sp & np.isin(rs, (8, 13, 18, 23))] = ho + 1; b[sp & (rs == 2)] = ho + 2; b[sp & ~np.roll(sp, -1, 1)] = ho + 2; b[sp & (rs > 23)] = ho + 1; rm = sp & (xx >= 66) & (xx <= 69) & (rs >= 4) & (rs <= 6); b[rm] = k_; b[rm & (rs == 6)] = ho + 3
    al |= zij | dak | sp; b[BU(al) & ~mast & (yy < 57)] = k_
    # ra met touwwoeling, en een afgeknapt want dat door hangt
    m2, l2 = tak([(90, 26), (102, 22.5), (115, 20.5)], [1.4, 1.7, 1.3]); b[BU(m2)] = k_; b[m2] = np.where(~NEER(m2), ho, np.where(~OP(m2), ho + 2, ho + 1))[m2]; q = m2 & (np.abs(xx - 102.4) < 2.6); b[q] = np.where((xx % 2) == 0, ho + 3, ho)[q]
    return al | mast | m2


def zandhoop(b, x0, x1, y, c, seed, hoog):
    """opgewaaid zand tegen een voet: een lage golvende rug met een doorlopende lichte kam"""
    X = np.arange(x0, x1 + 1); u = (X - x0) / (x1 - x0); h = hoog * np.sqrt(np.clip(4 * u * (1 - u), 0, 1)) * (.62 + .28 * np.sin(X * .15 + seed) + .10 * np.sin(X * .33 + seed * 2))
    for x, h_ in zip(X, h):
        t = int(round(y - h_)); b[t:int(round(y)) + 2, x % W] = L
        if h_ > hoog * .42: b[t, x % W] = c


def rug(b, x, y, n, licht, sch, plek, bol=.085):
    """zandrug: een vlakke, gebogen lichte kam die naar de punten uitloopt, met een smalle doorlopende schaduw eronder"""
    f = np.arange(n) / (n - 1); Y = np.round(y - n * bol * np.sin(np.pi * f) ** .8 + 1.2 * f).astype(int); X = np.round(x + np.arange(n)).astype(int) % W
    if not (Y.max() < H - 1 and plek[Y, X].all()): Y = np.minimum(Y, H - 2); ok_ = plek[Y, X]; X, Y, f = X[ok_], Y[ok_], f[ok_]
    if len(X) < min(n * .6, 9): return
    s_ = (f > .22) & (f < .90); b[Y[s_] + 1, X[s_]] = sch; b[Y, X] = licht


def stralen(s, bron, bundels, m, onder, wit, n=6, sterk=(.40, .04)):
    """lichtbundels door het water: lange, gladde banen die onderaan schuin uitlopen; de tinten gaan met schuine sneden in elkaar over"""
    x0, y0 = bron; h = np.degrees(np.arctan2(dx_(x0), yy - y0)); V = [s.verloop(t) for t in range(3)]; mid = [(i + .5) / n * onder for i in range(n)]; st = np.linspace(*sterk, n); mix = lambda t: [tuple(V[t][int(y)] * (1 - a) + np.array(wit[t]) * a) for y, a in zip(mid, st)]; k = s.k(mix(0), mix(1), mix(2))
    for a, w, tot in bundels:
        u = (h - a) / w; br = np.clip((tot - yy) / (tot * .5), 0, 1) ** .55; q = m & (np.abs(u + (1 - br) * .5) < br) & (yy < tot); z = np.clip((yy + 2 * u + 1.6 * u * u) / onder * n, 0, n - 1).astype(int); s.img[q] = (k + z)[q]
    return k


def tempel(b, ve):
    """de gezonken trappiramide van de kaart, ver weg in het blauw: vier treden in driekwart met elk een lichte lijst, links het voorvlak in het licht, rechts de zijkant in de schaduw"""
    lt, vo, zi, do = ve, ve + 1, ve + 2, ve + 3
    def trede(x0, xh, x1, y0, y1, d):
        """x0..xh voorvlak, xh..x1 zijkant; y0 = bovenrand op de hoek, d = hoeveel de zijkant naar achter oploopt"""
        v = vlak([(x0, y0 - 1), (xh, y0), (xh, y1), (x0, y1)]); z = vlak([(xh, y0), (x1, y0 - d), (x1, y1 - d), (xh, y1)]); t = vlak([(x0, y0 - 1), (xh, y0), (x1, y0 - d), (x1 - 5, y0 - d - 1), (x0 + 5, y0 - d - 1)]); b[t] = lt; b[v] = vo; b[z] = zi
        q = (v | z) & NEER(~(v | z)); b[q] = lt; q = NEER(q) & (v | z); b[q & v] = zi; b[q & z] = do; b[z & (xx == xh)] = zi
    trede(151, 188, 199, 37, 48, 2); trede(159, 186, 197, 27, 36, 2); trede(166, 183, 192, 17.5, 26, 1)
    trap = vlak([(171, 17), (179, 17), (182, 48), (168, 48)]); b[trap] = vo
    for y in range(18, 48, 3): b[trap & (yy == y)] = zi
    for a, c in ((-1, lt), (1, zi)):
        w_ = vlak([(175 + a * 4, 17), (175 + a * 6.4, 17), (175 + a * 10.5, 48), (175 + a * 7.4, 48)]); b[w_] = lt; b[w_ & ~np.roll(w_, -1, 1)] = zi
    h_ = vlak([(168, 9), (182, 9), (182, 17), (168, 17)]); z = vlak([(182, 9), (189, 8), (189, 16), (182, 17)]); b[h_] = vo; b[z] = zi; b[vlak([(173, 11), (178, 11), (178, 17), (173, 17)])] = do
    d1 = vlak([(165, 5), (184, 5), (184, 9), (165, 9)]); d2 = vlak([(184, 5), (192, 4), (192, 8), (184, 9)]); b[d1] = vo; b[d2] = zi; b[vlak([(165, 5), (184, 5), (192, 4), (187, 3), (170, 3)])] = lt; b[(yy == 9) & (xx >= 165) & (xx <= 183)] = zi
    b[(yy == 9) & (xx >= 184) & (xx <= 189)] = do


SCHELP = ('....kkkkk....', '..kkbabbckk..', '.kabdabbdbck.', 'kaabdabbdbcck', 'kaabdabbdbcdk', '.kabbdabdbck.', '..kabdabdck..', '...kkbabkk...', '....kkkkk....')
PAREL = ('.kkkk.', 'kaaabk', 'kaabck', 'kabcdk', 'kbccdk', '.kkkk.')
def stempel(b, x, y, V, c, k_, sch):
    w_ = len(V[0]); b[ell(x + w_ * .45, y, w_ * .5, 1.4) < 1] = sch
    for j, q in enumerate(V):
        for i, t in enumerate(q):
            if t != '.': b[y - len(V) + 1 + j, x - w_ // 2 + i] = k_ if t == 'k' else c['abcd'.index(t)]


BEL = {2: ('.aa.', 'aCCa', 'aCCa', '.aa.'), 3: ('.aaa.', 'aabCa', 'abCCa', 'aCCCa', '.aaa.')}
def bellen(b, pluimen, fase, n, c, plek):
    """bellen op vaste afstand die in n beelden precies een afstand stijgen, slingeren en onderweg groter worden"""
    for x, y0, y1, st, sd in pluimen:
        i = 0
        while (Y := y0 - (i + fase / n) * st) >= y1:
            u = (y0 - Y) / (y0 - y1); V = BEL[2 if u < .5 else 3]; w_ = len(V) // 2; X = int(round(x + 1.8 * np.sin(Y * .22 + sd) * min(1, u * 4)))
            P = [(int(round(Y)) + j - w_, X + k - w_, t) for j, q in enumerate(V) for k, t in enumerate(q) if t != '.' and 0 <= int(round(Y)) + j - w_ < H]
            if all(plek[a, e] for a, e, _ in P):                                         # een bel is er helemaal of niet: nooit een afgeknipt randje
                for a, e, t in P: b[a, e] = c['abC'.index(t)]
            i += 1


# ================================================================ de scene
def _onderwater_2():
    s = start('onderwater_2', [(0, (178, 240, 232), (238, 168, 184), (58, 104, 156)), (5, (152, 228, 228), (200, 140, 180), (49, 92, 147)), (12, (112, 210, 222), (142, 116, 176), (36, 74, 134)), (32, (64, 164, 206), (92, 94, 164), (22, 48, 104)), (41, (54, 146, 196), (80, 86, 156), (19, 41, 94)),
                               (47, (82, 172, 200), (108, 104, 164), (30, 57, 112)), (70, (120, 206, 208), (140, 130, 180), (46, 82, 134)), (111, (138, 218, 212), (162, 146, 188), (54, 94, 144))], [(76, 158, 182), (98, 92, 150), (28, 52, 104)])
    b = s.img; k_ = s.k([(26, 40, 86)], [(38, 28, 76)], [(8, 14, 46)])
    zr = s.k(*([(208, 246, 232), (136, 212, 212), (98, 180, 196), (72, 146, 184), (46, 96, 158), (30, 58, 116)], [(255, 216, 192), (172, 154, 192), (134, 122, 176), (102, 98, 160), (68, 66, 128), (42, 40, 92)], [(126, 172, 206), (66, 106, 156), (46, 80, 134), (32, 60, 112), (22, 44, 92), (14, 28, 70)]))
    za = [zr, zr + 1, zr + 2, zr + 3]; ro = [zr + 1, zr + 2, zr + 3, zr + 4, zr + 5]
    ho = kls(s, [(222, 160, 104), (176, 110, 78), (122, 74, 70), (76, 46, 64)], [(255, 178, 112), (214, 114, 84), (148, 68, 78), (90, 38, 68)], [(118, 112, 146), (84, 78, 120), (56, 52, 96), (32, 30, 68)])
    w_ = kls(s, [(170, 222, 104), (84, 174, 96), (38, 116, 104)], [(222, 200, 104), (118, 150, 106), (62, 98, 112)], [(84, 146, 142), (46, 102, 122), (26, 68, 102)]); wi = [w_, w_ + 1, w_ + 2, zr + 5]
    dk = s.k([(128, 50, 84)], [(120, 40, 80)], [(48, 32, 82)])
    ok = kls(s, [(255, 226, 138), (246, 172, 82), (208, 112, 72)], [(255, 220, 130), (250, 154, 78), (206, 92, 78)], [(170, 158, 158), (128, 108, 138), (88, 70, 116)]); rk = kls(s, [(255, 184, 190), (240, 108, 138), (190, 66, 114)], [(255, 180, 170), (240, 100, 120), (184, 54, 104)], [(158, 122, 172), (120, 76, 142), (82, 46, 112)]); pk = kls(s, [(226, 206, 255), (166, 138, 232), (110, 90, 186)], [(250, 200, 224), (190, 122, 188), (130, 76, 154)], [(146, 146, 208), (104, 100, 174), (68, 64, 134)])
    or_, rd, pa = [ok, ok + 1, ok + 2, dk], [rk, rk + 1, rk + 2, dk], [pk, pk + 1, pk + 2, zr + 5]
    ve = kls(s, [(134, 210, 222), (98, 184, 210), (70, 156, 196), (52, 128, 178)], [(164, 138, 184), (130, 112, 172), (100, 92, 160), (74, 72, 142)], [(62, 102, 158), (44, 78, 134), (30, 58, 112), (20, 42, 92)])
    st = stralen(s, (46, -70), ((-3, 1.5, 30), (4.5, 3.4, 37), (13.5, 2.0, 36), (22, 4.2, 47), (31, 1.7, 33), (37, 2.8, 41)), yy < 48, 48, ((236, 255, 246), (255, 214, 214), (150, 200, 232)))
    tempel(b, ve)
    # het rif: drie terrassen, achter de beeldrand om een geheel
    terras(b, 219, 285, 24, 42, (219, 233, 247, 262, 274, 286), (.5, .45, .5, .55, .45), ro, za, k_, 1, 4)
    for x, y, w, h, sd in ((262, 21, 11, 13, 7), (244, 22, 21, 22, 3)):                    # de top: twee grote ronde blokken
        v = np.zeros((H, W), int); kei2(v, x % W, y, w, h, 1, 0, sd, False); q = v > 0; b[q] = np.array(ro)[np.clip(v - 1, 0, 4)][q]; b[BU(q) & (yy < 24)] = k_
    for x, y, n in ((225, 20, 7), (20, 20, 8)): rug(b, x, y, n, za[0], za[2], b == za[1], .05)
    b[(US >= 202) & (US <= 313) & (yy > 52) & (yy < 60) & (np.abs(US - 258) < 57 - (yy - 56) ** 2)] = za[3]
    terras(b, 203, 311, 41, 56, (203, 217, 232, 246, 260, 275, 288, 301, 312), (.5, .55, .5, .5, .5, .45, .55, .5), ro, za, k_, 4, 5)
    for x, y, n in ((3, 37, 14), (40, 38, 10), (218, 38, 9)): rug(b, x, y, n, za[0], za[2], b == za[1], .05)
    schip(b, ho, k_, zr + 5); b[(ell(129, 57.6, 9, 1.5) < 1) & (b == L)] = za[3]
    zandhoop(b, 58, 134, 58, za[0], 2, 3.6); zandhoop(b, -8, 60, 58, za[0], 5, 3.); zandhoop(b, 199, 264, 58, za[0], 1, 3.)
    s.kl = dict(k_=k_, ro=ro, za=za, wi=wi, st=st)
    for p_, sd, br in ((FOE, 5, (112, 126, 142, 160, 176, 194, 210, 224, 240)), (ME, 9, (0, 24, 48, 72, 96, 130))):
        m = strijdplek(b, p_, br, ro, za, sd)
        for x, y, n in (((130, 65, 26), (142, 70, 20), (180, 60, 24), (194, 64, 26), (172, 75, 22)) if p_ is FOE else ((30, 109, 24), (70, 107, 28))): rug(b, x, y, n, za[0], za[2], m)
    # zandruggen in groepjes, vooraan groter
    pl = (b == L) & (yy > 60)
    for x, y, n in ((58, 73, 20), (68, 77, 18), (40, 92, 26), (54, 97, 22), (100, 71, 14), (168, 94, 22), (180, 98, 14), (206, 108, 24), (140, 108, 18)): rug(b, x, y, n, za[0], za[2], pl)
    # keien
    for x, y, w, h, sd in ((66, 65, 9, 10, 1), (79, 67, 5, 5.4, 3), (99, 83, 7, 7.6, 5), (216, 102, 10, 11, 2), (212, 108, 5, 5.4, 4)):
        kei2(b, x, y, w, h, zr, za[3], sd, False)
        v = np.zeros((H, W), int); kei2(v, x, y, w, h, 1, 0, sd, False); b[BU(v > 0)] = k_
        if w > 8:                                                                        # een breuk die van de schaduwkant naar binnen loopt
            p = lijn(boog([(x + w, y - h * .34), (x + w * .66, y - h * .46), (x + w * .40, y - h * .40), (x + w * .16, y - h * .52)], 8)) & (v > 0); b[p] = zr + 5
    # koraal
    vingers(b, 21, 38, 8, or_, k_, None, ((-.72, .78, .26, 1), (.74, .84, .26, 1), (.02, 1.22, .28, 0)))
    gewei(b, 41, 61, 12, rd, k_, za[3], ((.0, .55, .82, .78, .17, 1), (-.05, .42, -.86, .84, .17, 1), (0, .02, -.10, 1.38, .21, 0), (-.05, .70, -.50, 1.32, .15, 0), (.0, .62, .42, 1.18, .16, 0)))
    vingers(b, 49, 77, 7.6, pa, k_, za[3], ((-.80, .70, .27, 1), (.82, .74, .27, 1), (-.08, 1.05, .30, 0)))
    gewei(b, 112, 101, 14, or_, k_, za[3], ((.0, .45, .80, .92, .16, 1), (-.04, .35, -.82, .80, .16, 1), (0, .02, .06, 1.46, .20, 0), (0, .62, -.46, 1.24, .15, 0), (.02, .80, .52, 1.36, .14, 0)))
    vingers(b, 133, 105, 9, rd, k_, za[3], ((-.86, .62, .25, 1), (.92, .70, .25, 1), (-.32, 1.10, .27, 0), (.42, .94, .27, 0)))
    waaier(b, 159.5, 107, 13.6, pa, k_, za[3]); pijpen(b, 192, 108, 11, or_, k_, za[3], ((-1.10, .56, 2.8), (-.50, 1.08, 3.2), (.80, .84, 3.2), (.14, 1.40, 3.4)))
    gewei(b, 233, 100, 13, pa, k_, za[3], ((.0, .45, .80, .92, .17, 1), (-.04, .28, -.72, .92, .18, 1), (0, .02, .02, 1.40, .21, 0)), pk + 2)
    vingers(b, 212, 39, 6.6, or_, k_, None, ((-.72, .72, .28, 1), (.76, .80, .28, 1), (.0, 1.12, .30, 0)))
    for x, y, v, kl_ in ((66, 86, 0, or_), (54, 88, 1, 0), (91, 97, 0, rd), (92, 72, 0, rd)): stempel(b, x, y, PAREL if v else SCHELP, kl_ or (za[0], za[0], rk, rk + 1), k_, za[3])
    return s


PALET = [[1, 2, 3, 4, 8, 9, 10, 11, 26, 29, 30, 31, 32, 33], [1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15, 19, 20, 21], [1, 5, 7, 8, 9, 10, 11, 12, 13, 14, 25, 26, 27, 28], [1, 2, 3, 4, 5, 6, 7, 15, 16, 17, 18, 22, 23, 24]]       # gezocht: minste vervangen pixels
WIER = (((12, 95, 47, 3.6, -2, 2), (28, 96, 37, 3.4, 4, 5), (20, 100, 24, 3.6, 0, 9)), ((138.5, 54, 37, 3., 0, 4), (144.6, 55, 25, 2.8, -3, 7)), ((237, 40, 44, 3.4, -3, 4), (228, 40, 15, 2.8, -2, 7)))
def onderwater_2():
    s = _onderwater_2(); b = s.img; z, st = s.kl['za'], s.kl['st']; N = 6; leeg = b.copy(); k_ = s.kl['k_']
    def maak(f):
        i = leeg.copy(); zw = 2 * np.pi * f / N
        for g_ in WIER:
            for x, y, *_ in g_: i[(ell(x + 3, y, 7, 1.7) < 1) & np.isin(i, (L, *z))] = z[3]
            for x, y, h, br, bu, sd in g_: lint(i, x, y, h, br, bu, sd, zw, s.kl['wi'], k_)
        bellen(i, ((123, 34, 1, 14, 1), (207, 26, 1, 14, 4)), f, N, (st, st + 1, st + 3), leeg == i); bellen(i, ((79, 99, 74, 14, 2),), f, N, (z[0], z[0], z[1]), np.isin(i, (L, z[0], z[2]))); return i
    films(s, [maak(f) for f in range(N)], ((0, 40, 14), (128, 152, 14), (216, 248, 14), (112, 128, 9), (200, 216, 9), (72, 88, 9)), [(0, 112)] * 2 + [(0, 48)] * 2 + [(0, 40), (56, 112)])
    s.paletten = PALET; return s


SCENES = [onderwater_2]



def vel():
    """dag, avond, nacht op 3x; het gevechtsscherm (dag groot tegen klein, dag klein tegen groot, nacht); daaronder oud naast nieuw op 4x, per dagdeel"""
    from PIL import Image, ImageDraw, ImageFont
    from finale_poison import gevecht
    T = ('dag', 'avond', 'nacht'); laad = lambda n: [Image.open(f'{HIER}/beeld/{n}_{t}.png').convert('RGB') for t in T]; b, o = laad('onderwater_2'), laad('onderwater')
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); v = Image.new('RGB', (3 * 728 + 8, 720 + 3 * 482), (24, 24, 32)); d = ImageDraw.Draw(v); d.text((8, 5), 'Onder water (Azul Strait), onderwater_2: dag, avond, nacht; daaronder het gevechtsscherm', (240, 240, 240), ft)
    for k, im in enumerate(b + [gevecht(b[0], 'wailord', 'umbreon'), gevecht(b[0], 'togepi', 'lapras'), gevecht(b[2], 'wailord', 'umbreon')]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, 30 + k // 3 * 342))
    for i, t in enumerate(T):
        for j, (q, nm) in enumerate(((o, 'oud'), (b, 'nieuw'))): d.text((124 + j * 980, 722 + i * 482), f'{nm}, {t}', (240, 240, 240), ft); v.paste(q[i].resize((960, 448), 0), (124 + j * 980, 748 + i * 482))
    v.save(f'{HIER}/vel_g4_water.png')


if __name__ == '__main__':
    import bouw
    sys.argv = ['bouw.py', 'g4_water', *sys.argv[1:]]; bouw.main(); vel()
