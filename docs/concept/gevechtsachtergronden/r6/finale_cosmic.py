"""Ronde 6, groep finale_cosmic: de finale van Cosmo (docs/concept/GYM_FINALES.md). De zaal stijgt op als een raket, schiet door de wolken en komt aan in de ruimte;
daarna komt elke beurt het zwarte gat dichterbij. De ringplatforms zijn die van scene kosmos, met een onderkant en straalpijpen.
Gebruik: python3 bouw.py finale_cosmic [scene]     daarna python3 finale_cosmic.py = vel_finale_cosmic.png (en [map]/finale_cosmic.gif als je een map meegeeft)"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__': sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import Scene, W, H, L, FOE, ME, xx, yy, schijf, clean, heel, fbm, wn, noise

ANG = np.arctan2


def K(s, *kl): return s.k(list(kl), list(kl), list(kl))
def dx_(x): return (xx - x + W / 2) % W - W / 2
def verloop(s, *q): s.helling = [(y, c, c, c) for y, c in q]
def trap(v, *gr): return np.searchsorted(np.array(gr), v)              # 0 onder de eerste grens, len(gr) boven de laatste


# ---------------------------------------------------------------- vormen
def bol(x, y, r, licht, plat=1.):
    """masker en belichting (-1..1) van een bol; licht = richting waar het licht vandaan komt (x, y, naar ons toe)"""
    a, b = dx_(x) / r, (yy - y) / (r * plat); d = a * a + b * b; m = d < 1; z = np.sqrt(np.clip(1 - d, 0, 1)); l_ = np.array(licht, float); l_ /= np.linalg.norm(l_)
    return m, a * l_[0] + b * l_[1] + z * l_[2]


def massa(bollen_, licht=(-.5, -.75, .45), krul=0., seed=1, zacht=2, diep=0.):
    """wolk of rook als een massa van bollen die in elkaar overvloeien (hoogtekaart, dan verzacht, dan belicht). diep = extra licht naar de lichtkant van het geheel"""
    m = np.zeros((H, W), bool); z = np.full((H, W), -99.); e = np.zeros((H, W)); l_ = np.array(licht, float); l_ /= np.linalg.norm(l_)
    n = (noise((H, W), 9, seed) - .5) * krul if krul else 0.
    for x, y, r in bollen_:
        a, b = (xx - x) / r, (yy - y) / (r * .88); d = np.sqrt(a * a + b * b) * (1 + n); k = d < 1; h = np.sqrt(np.clip(1 - d * d, 0, 1)) * r; w = k & (h + y * .5 > z); z[w] = (h + y * .5)[w]; e[w] = h[w]; m |= k
    g_ = m.astype(float); t = e * g_
    for _ in range(zacht):
        som = lambda q: sum(np.roll(np.roll(q, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)); t, g_ = som(t) / 9, som(g_) / 9
    t = np.where(m, t / np.maximum(g_, .01), 0); gy, gx = np.gradient(t); li = (-gx * l_[0] - gy * l_[1] + l_[2]) / np.sqrt(gx * gx + gy * gy + 1)
    if diep and m.any(): y0, y1 = np.nonzero(m)[0].min(), np.nonzero(m)[0].max(); li = li + diep * ((yy - y0) / max(y1 - y0, 1) - .5) * np.sign(l_[1])
    return m, li


def tros(x, y, b, h, seed, n=3):
    """bollen voor een stapelwolk: brede voet, hoge koppen in het midden"""
    r = np.random.default_rng(seed); q = []
    for i in range(int(4 + b / 7)):
        u = -1 + 2 * (i + .5) / int(4 + b / 7); top = (1 - abs(u) ** 1.7) * h
        for k in range(n):
            f = (k + .3) / n; q.append((x + u * b * (1 - .28 * f) + r.uniform(-2, 2), y - top * f * .86 + r.uniform(-1.5, 1.5), max(3.2, h * r.uniform(.24, .34) * (1.12 - .35 * f) * (1.05 - .45 * abs(u)))))
    return q


def wolkje(s, bollen_, c, tonen=4, seed=1, grenzen=(-.12, .32, .68), licht=(-.5, -.75, .45), op=None, zacht=2, diep=.35):
    m, li = massa(bollen_, licht, .10, seed, zacht, diep); t = tonen - 1 - trap(li, *grenzen); t = clean(t + 1, 3) - 1
    if op is not None: m &= op
    s.img[m] = (c + t)[m]; return m


# ---------------------------------------------------------------- de platforms van de Cosmic-zaal, met onderkant
def verf_plat(s, warm=False):
    """kleuren van de ringplatforms uit scene kosmos; warm = de rand vangt het licht van het zwarte gat"""
    q = {}
    q['me'] = K(s, (214, 226, 250), (134, 150, 204), (64, 74, 132), (38, 42, 88)); q['gl'] = K(s, (46, 50, 116), (72, 86, 164))
    q['lp'] = K(s, (255, 255, 255), (140, 244, 255), (62, 182, 236), (40, 84, 156), (40, 84, 156), (46, 118, 190)); s.kring(q['lp'], 6, 8)
    if warm: q['wa'] = K(s, (255, 226, 160), (222, 140, 92))
    return q


def platform_(s, p, q, rand=None):
    cx, cy, a, b = p; me, gl, lp = q['me'], q['gl'], q['lp']; f = schijf(p); zak = lambda k, kr=1.: np.hypot(dx_(cx) / (a * kr), (yy - cy - k) / (b * kr))
    # romp: een schotel onder de schijf, in vier banen met de glans links van het midden
    for k in range(11, 0, -1):
        kr = 1 - max(0, k - 5) ** 1.5 * .017; m = zak(k, kr) < 1; u = dx_(cx) / a
        s.img[m] = np.where(k > 5, np.where(u < -.55, me + 2, np.where(u < -.2, me + 1, np.where(u < .35, me + 2, me + 3))), np.where(u < -.35, me + 1, np.where(u < .5, me + 2, me + 3)))[m]
    s.img[(zak(5) < 1) & ~(zak(4) < 1)] = me + 3
    s.img[f < 1] = me; s.img[(f < 1) & (f > .93) & (yy > cy + b * .5)] = me + 1
    hoek = ANG((yy - cy) / b, dx_(cx) / a); seg = ((hoek + np.pi) / (2 * np.pi) * 48).astype(int)
    s.img[f < .93] = lp + (seg % 6)[f < .93]; s.img[f < .85] = me + 2; s.img[f < .81] = gl
    s.img[(f < .81) & (np.abs(dx_(cx) + (yy - cy) * 2.2 + 16) < 10)] = gl + 1
    ring = (f < .48) & (f > .40); s.img[ring] = lp + (seg[ring] // 2 + 3) % 6
    if rand is not None:                                        # licht van het zwarte gat op de verre rand
        r_ = (f < 1) & (f > .93) & (yy < cy - b * .1); s.img[r_ & rand] = q['wa']


# ---------------------------------------------------------------- het zwarte gat
def gat(s, x, y, R, q, scheef=-.19, uit=4.7):
    """zwart gat met volume: een bol, de achterkant van de schijf als boog eroverheen gebogen, en de schijf die ervoor langs draait.
    Draaien = strepen per baan in een kleurkring: binnen snel en witheet, buiten trager en rood"""
    c, sn = np.cos(scheef), np.sin(scheef); X, Y = dx_(x), yy - y; u, v = X * c + Y * sn, -X * sn + Y * c; r_ = np.hypot(u, v) / R; k = .20
    rho = np.hypot(u, v / k) / R; th = ANG(v / k, u); hw, hb, zw = q['heet'], q['buiten'], q['zwart']; rnd = np.random.default_rng(5)
    def baan(rho_, th_, breed, grens):
        l_ = np.clip((rho_ / breed).astype(int), 0, 39); fs = rnd.integers(0, 60, 40)[l_]; h_ = (th_ + np.pi) / (2 * np.pi)
        return np.where(rho_ < grens, hw + (-(h_ * 16 + l_ * .9 + fs * .35).astype(int)) % 4, hb + (-(h_ * 15 + l_ * .7 + fs * .35).astype(int)) % 5)
    gr = 2.55 - .45 * np.cos(th)                                # de kant die op ons afkomt (links) is verder witheet
    dsk = (rho > 1.12) & (rho < uit * (.96 + .035 * np.sin(th * 5 + 1) + .15 * np.exp(-(np.sin(th) / .16) ** 2))); D = baan(rho, th, .46, gr)
    s.img[dsk & (v <= 0)] = D[dsk & (v <= 0)]
    ph = ANG(v, u); hoog = np.clip(-np.sin(ph), 0, 1); dikte = 1.20 + .42 * hoog ** .7            # boog: boven dik, onder een smalle rand
    b = (r_ >= 1.0) & (r_ < dikte); f_ = (r_ - 1) / (dikte - 1); s.img[b] = baan(np.where(f_ < .5, 1., 3.4), ph + f_ * .5, .5, 2.)[b]
    s.img[(r_ >= 1.0) & (r_ < 1.0 + 1.25 / R)] = q['ring']; s.img[r_ < 1.0] = zw
    voor = dsk & (v > 0); s.img[voor] = D[voor]
    return (r_ < 1.7) | dsk


def draaikolk(s, x, y, R, c, weg, scheef=-.19):
    """gas dat naar het gat toe draait: drie donkerblauwe tinten in brede, spits toelopende armen; weg = afstand (in pixels) tot dingen waar het niet achter mag"""
    cs, sn = np.cos(scheef), np.sin(scheef); X, Y = dx_(x), yy - y; u, v = X * cs + Y * sn, (-X * sn + Y * cs) / .62; r_ = np.hypot(u, v) / R; th = ANG(v, u)
    n = (noise((H, W), 26, 8) - .5); g = np.sin(2 * th + 3.1 * np.log(r_ + .2) + n * 2.2); g2 = np.sin(3 * th + 4.2 * np.log(r_ + .2) + 1.3 - n * 2)
    w = g * .8 + g2 * .35 - np.clip(r_ - 5.5, 0, 9) * .16 - np.clip(10 - weg, 0, 10) * .09 - np.clip(yy - y - 3, 0, 20) * .12; t = trap(w, .22, .58, .88); m = heel((t > 0) & (r_ > 1.5), 400)
    s.img[m] = (c + t - 1)[m]


def sterren(s, st, n, seed, vrij_, groot=5, lang=0):
    """losse sterren, een paar als kruisje; lang = strepen (we vliegen nog)"""
    r = np.random.default_rng(seed); plek = []
    for _ in range(4000):
        x, y = int(r.integers(3, 252)), int(r.integers(2, 109)); l_ = lang and int(r.integers(lang // 2, lang + 1))
        if len(plek) == n: break
        if any(abs(x - a) + abs(y - b) < 11 for a, b in plek) or not vrij_[max(y - 2, 0):y + 3 + l_, x - 2:x + 3].all(): continue
        k = len(plek); plek.append((x, y)); c = st + k % 4; s.img[y, x] = c
        if lang: s.img[y:y + l_, x] = c
        elif k < groot: s.img[y, x - 1:x + 2] = c; s.img[y - 1:y + 2, x] = c
        elif k % 3 == 0: s.img[y, x:x + 2] = c


def planeet(s, x, y, r, c, licht, banden_=.12, tonen=5, gr=(-.42, -.05, .34, .74), sleur=None, kraters=()):
    """bol in vijf tonen (c = glans .. donker), met banden die de ronding volgen; sleur = (richting, kracht): uitgerekt naar het gat toe"""
    a, b = dx_(x) / r, (yy - y) / r
    if sleur: h, k = sleur; u, v = a * np.cos(h) + b * np.sin(h), -a * np.sin(h) + b * np.cos(h); v = v * (1 + k * np.clip(u, 0, 3)); u = np.where(u > 0, u / (1 + k), u); d = u * u + v * v
    else: d = a * a + b * b
    l_ = np.array(licht, float); l_ /= np.linalg.norm(l_); m = d < 1; li = a * l_[0] + b * l_[1] + np.sqrt(np.clip(1 - d, 0, 1)) * l_[2]
    if kraters:                                                  # gladde sikkel, met putten: donkere bodem aan de lichtkant, lichte rand ertegenover
        for a0, b0, k in kraters:
            e = np.hypot((a - a0) / k, (b - b0) / (k * .86)); e2 = np.hypot((a - a0 + l_[0] * .15) / k, (b - b0 + l_[1] * .15) / (k * .86)); li = np.where(e < 1, np.where(e2 < .95, li - .36, li + .34), li)
    w = b + a * .32 + .16 * a * a; t = tonen - 1 - trap(li + banden_ * np.sin(w * 7.5 + 1.2 * np.sin(a * 2.4 + 1)), *gr); s.img[m] = (c + t)[m]; return m


def aarde(s, cx, cy, r, bl, wi, hel=False):
    """de rand van onze blauwe planeet: dampkring, licht van rechtsboven met een schaduwkant links, en wolkenbanken die de bolling volgen"""
    q = np.hypot(xx - cx - .5, yy - cy); d = r - .5 - q; nx, ny = (xx - cx) / r, (yy - cy) / r; nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)); li = nx * .66 - ny * .60 + nz * .45; op = d >= 0
    s.img[op] = (bl + 1 + trap(-li, -.95, -.74, -.59))[op]; ph = (ANG(yy - cy * 1., xx - cx * 1.) + np.pi / 2) * r; zon = trap(ph / r + .10 * np.sin(d * .3), -.22, .02)          # 0 = schaduwkant  2 = volle zon
    # wolkenvelden: ruis in de maat van het oppervlak (langs de rand plat gedrukt), dus ze buigen mee met de bol en waaieren uit
    diep = np.sqrt(np.clip(d, 0, None) * 11.); a, b = (ph + 150) * .62 + diep * .8, diep * 4.6 + 7 * np.sin(ph / 21.) + 12; T = noise((160, 320), 12, 77) * .6 + noise((160, 320), 6, 78) * .4
    v_ = T[np.clip(b, 0, 159).astype(int), a.astype(int) % 320]; m = heel(clean((v_ > .560).astype(int), 3).astype(bool) & (d > 7), 14); kern = heel(clean((v_ > .600).astype(int), 3).astype(bool) & m & (zon > 0), 8); s.img[m] = (bl + 2 - (zon > 0))[m]; s.img[kern] = wi
    rand = (d >= 0) & (d < 1.3); s.img[rand] = (bl + 2 - zon)[rand]; r2 = (d >= 1.3) & (d < 3.4); s.img[r2] = (bl + 3 - zon)[r2]
    if not hel: h_ = (d < 0) & (d > -1.6); s.img[h_] = (bl + 4 - zon)[h_]; h_ = (d <= -1.6) & (d > -3.4) & (zon > 0); s.img[h_] = bl + 4
    return d > -3


KNOL = [((-.34, .08, .0), .66), ((.36, -.06, .10), .60), ((.02, .30, -.30), .52), ((.10, -.32, .22), .46), ((-.62, -.10, .20), .36)]
KRATER = [((.60, -.35, .72), .27), ((-.75, .1, .65), .30), ((-.2, .5, -.84), .30), ((.3, -.8, -.52), .24), ((.9, .3, -.3), .22)]
def kei(x, y, r, hoek, licht, c):
    """tuimelend rotsblok: een knol van een paar bollen met kraters die meedraaien. Geeft masker en kleur"""
    ca, sa = np.cos(hoek), np.sin(hoek); R = np.array([[.90, -.44, 0], [.44, .90, 0], [0, 0, 1]]) @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]) @ np.array([[.8, .6, 0], [-.6, .8, 0], [0, 0, 1]])
    X, Y = dx_(x) / r, (yy - y) / r; z = np.full((H, W), -9.); N = np.zeros((H, W, 3)); l_ = np.array(licht, float); l_ /= np.linalg.norm(l_)
    for p, q in KNOL:
        a, b, d = R @ np.array(p); e = q * q - (X - a) ** 2 - (Y - b) ** 2; k = e > 0; h = d + np.sqrt(np.clip(e, 0, 9)); w = k & (h > z); z[w] = h[w]; N[w] = (np.stack([X - a, Y - b, h - d], -1) / q)[w]
    m = z > -5; li = N @ l_; P = np.stack([X, Y, z], -1)
    for n, q in KRATER:
        n = R @ (np.array(n) / np.linalg.norm(n)); u = P / np.maximum(np.linalg.norm(P, axis=-1), .01)[..., None]; h = np.arccos(np.clip(u @ n, -1, 1)); k = m & (h < q) & (n[2] > .15); zij = ((u - n) @ l_); li[k] = np.where(zij > 0, li + .1, -.6)[k]; li[m & (h >= q) & (h < q + .16) & (zij < 0) & (n[2] > .15)] += .35
    return m, c + 3 - trap(li, -.05, .36, .74)


# ---------------------------------------------------------------- de standen: elke beurt dichter bij het gat
def ruimte_verf(s):
    q = dict(heet=K(s, (255, 255, 246), (255, 236, 150), (255, 196, 78), (255, 236, 150)), buiten=K(s, (255, 172, 70), (228, 108, 50), (152, 50, 56), (186, 70, 50), (238, 134, 56)), zwart=K(s, (2, 2, 8)), ring=K(s, (255, 255, 255)))
    s.kring(q['heet'], 4, 8); s.kring(q['buiten'], 5, 11)
    q['ko'] = K(s, (20, 30, 84), (30, 48, 116), (48, 76, 152)); q['st'] = K(s, (255, 255, 255), (184, 204, 255), (104, 126, 206), (184, 204, 255)); s.kring(q['st'], 4, 22); return q


def stand(n):
    """1 = aankomst, het gat ver weg boven onze blauwe planeet   2 = dichterbij   3 = vlakbij: het gat trekt een planeet leeg"""
    s = Scene('finale_cosmic_%d' % n); s.zacht = True; GX, GY = 128, (30, 32, 32)[n - 1]; R = (7.5, 12.5, 18.)[n - 1]
    verloop(s, (0, (5, 6, 26)), (40, (12, 16, 52)), (76, (16, 24, 70)), (111, (10, 14, 48))); s.schaduw = [(12, 14, 46)] * 3; s.img[:] = L
    q = ruimte_verf(s); ko, st = q['ko'], q['st']; pq = verf_plat(s, n > 1)
    planeten = {1: [('ring', 224, 40, 7)], 2: [('ring', 224, 39, 8), ('rood', 15, 76, 11)], 3: [('ring', 225, 38, 8), ('rood', 15, 82, 14)]}[n]
    af = lambda f, r: (np.sqrt(f) - 1) * r                       # grofweg de afstand in pixels
    weg = np.minimum(np.hypot(dx_(FOE[0]) * .22, (yy - 74.)) - 20, 99); weg = np.minimum(weg, np.hypot(dx_(ME[0]) * .23, yy - 116.) - 17)
    for _, x, y, r in planeten: weg = np.minimum(weg, np.hypot(dx_(x), (yy - y) * 1.3) - r * 2.1)
    if n == 1: weg = np.minimum(weg, np.hypot(xx - 44, yy - 232) - 160)
    weg = np.minimum(weg, np.hypot(dx_(104), yy - (61 if n == 1 else 85)) - 12)
    draaikolk(s, GX, GY, R * (1.9, 1.35, 1.)[n - 1], ko, weg)
    v0 = s.img.copy(); wg = gat(s, GX, GY, R, q); wg2 = wg.copy()
    for k in range(3): wg2 |= np.roll(wg2, 2, 0) | np.roll(wg2, -2, 0) | np.roll(wg2, 2, 1) | np.roll(wg2, -2, 1)
    sterren(s, st, 44, 4 + n, (weg > 2) & ~wg2)
    if n == 1: bl, wi = K(s, (222, 250, 255), (120, 206, 246), (62, 150, 224), (38, 96, 182), (24, 56, 132)), None; aarde(s, 44, 232, 156, bl, bl)
    if n == 3: stroom(s, (15, 82), 14, (GX - 72, GY + 15), q['buiten'])
    for soort, x, y, r in planeten:
        licht = (GX - x, GY - y, 14 + r)
        if soort == 'ring':
            c = K(s, (214, 255, 236), (128, 226, 206), (66, 170, 178), (40, 104, 142), (28, 56, 104)); rg = K(s, (206, 214, 250), (120, 130, 196)); a, b = dx_(x), yy - y; u, v = a * .95 + b * .31, -a * .31 + b * .95
            e = np.hypot(u, v / .26) / r; ring = (e > 1.35) & (e < 1.95); s.img[ring & (v < 0)] = rg + 1; planeet(s, x, y, r, c, licht, .10); s.img[ring & (v >= 0)] = np.where(e < 1.6, rg + 1, rg)[ring & (v >= 0)]
        else: planeet(s, x, y, r, K(s, (255, 206, 166), (232, 126, 106), (170, 66, 92), (92, 36, 78)), (GX - x, GY - y, 95), 0, 4, (.02, .50, .84), sleur=(ANG(GY + 15. - y, GX - 72. - x), .30) if n == 3 else None, kraters=((.30, .02, .25), (-.22, .42, .20), (-.28, -.32, .17), (.28, .60, .14)))
    platform_(s, FOE, pq, dx_(FOE[0]) < 20 if n > 1 else None); platform_(s, ME, pq, dx_(ME[0]) > -10 if n > 1 else None)
    # een rotsblok dat langs tuimelt
    kz = K(s, (246, 206, 172), (176, 132, 146), (112, 82, 124), (62, 46, 92)); basis = s.img.copy(); f = []; ky = 61 if n == 1 else 84
    for i in range(8):
        b = basis.copy(); m, k = kei(103.5, ky + 1.3 * np.sin(i * np.pi / 4), 7.9, i * np.pi / 4, (GX - 104, GY - ky, 26), kz); m &= (xx >= 96) & (xx < 112); b[m] = k[m]; f.append(b)
    s.img = f[0].copy(); s.film((96, ky // 24 * 24, 16, 24), f, 13)
    s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


def stroom(s, van, r, naar, c):
    """gas dat van de planeet af naar de schijf stroomt: een spits toelopend lint, de kleurkring laat het stromen"""
    (x0, y0), (x1, y1) = van, naar; P = [(x0, y0), (x0 + 6, y0 - 26), (x1 - 22, y1 + 8), (x1, y1)]; best = np.full((H, W), 99.); tt = np.zeros((H, W)); zij = np.zeros((H, W)); lp = None; lengte = 0.
    for t in np.linspace(0, 1, 120):
        x, y = (sum(b * p[i] for b, p in zip(((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3), P)) for i in (0, 1)); lengte += 0 if lp is None else np.hypot(x - lp[0], y - lp[1]); lp = (x, y)
        d = np.hypot(xx - x, yy - y); k = d < best; best[k] = d[k]; tt[k] = lengte; zij[k] = t
    br = r * .62 * (1 - zij) ** 1.5 + 2.2; m = best < br; s.img[m] = (c + ((tt / 5.5 + best / br * 1.1).astype(int) * -1) % 5)[m]


# ---------------------------------------------------------------- de lancering
def vlamverf(s):
    v = K(s, (255, 255, 246), (255, 236, 134)); s.kring(v, 2, 3); return v, K(s, (250, 156, 52), (206, 72, 46))


def vlam(s, x, y, b, lang, v, seed, kant=0.):
    """uitlaatvlam: witte kern, dan geel, oranje en rood; de rand golft en krult en het geheel loopt uit in een punt. kant = hoeveel hij schuin wegwaait"""
    r = np.random.default_rng(seed); f = r.uniform(0, 6.3, 6); n = np.hypot(1, kant); X, Y = xx - x, yy - y; u, w = (Y + X * kant) / n, (X - Y * kant) / n; t = u / lang; tc = np.clip(t, 0, 1)
    w = w - b * .38 * tc ** 1.6 * np.sin(tc * 4. + f[0]); links = w < 0
    rand = np.where(links, .20 * np.sin(u * .34 + f[1]) + .09 * np.sin(u * .66 + f[2]), .20 * np.sin(u * .31 + f[3]) + .09 * np.sin(u * .7 + f[4])) * np.clip(tc * 3.2, 0, 1)
    for k, (br, l_, g) in enumerate(((1., 1., 1.), (.76, .87, .9), (.52, .70, .7), (.28, .48, .3))):
        q = tc / l_; hw = b * br * (.62 + .38 * np.sin(np.clip(q * 3.4, 0, np.pi / 2))) * np.clip(1 - q, 0, 1) ** .75 * (1 + rand * g * 1.2); m = (u >= 0) & (q < 1) & (np.abs(w) < hw); s.img[m] = (v[1] + 1, v[1], v[0] + 1, v[0])[k]
    for k in range(2):                                           # een losse lik die van de punt afbreekt
        a = lang * (1.02 + .15 * k); c = b * (.35 if k else -.3) * r.uniform(.5, 1.2); m = np.hypot((w - c) / (1.6 - .4 * k), (u - a) / (3. - k)) < 1; s.img[m] = v[1] + k


def motoren(s, v, lang, w, seed):
    """drie straalpijpen onder de voorste schijf (de buitenste waaieren uit) en de gloed van onze eigen motoren, die onder de rand uit slaat"""
    for k, (x, y, kant) in enumerate(((127, 77, -.34), (176, 86, .05), (222, 78, .34))): vlam(s, x, y, 9.4 * w, lang * (1., 1.12, .94)[k], v, seed * 7 + k, kant)
    randvuur(s, v, min(w, lang / 26), seed)


def damp(s, bollen_, c, seed, gloed=.5, tonen=3, waas=False):
    """grote wolk of rookmassa: c = tonen koel (licht .. donker), dan twee tinten gloed. Het licht volgt eerst de hele massa en dan pas de koppen; van onderen gloeien de motoren"""
    m, fijn = massa(bollen_, (-.45, -.75, .45), .16, seed, 2); _, grof = massa(bollen_, (-.45, -.75, .45), .0, seed, 14); _, o1 = massa(bollen_, (.12, .85, .25), .16, seed, 3); _, o2 = massa(bollen_, (.12, .85, .25), 0., seed, 14)
    if not m.any(): return m
    li = .42 * fijn + .58 * grof; g_ = .56 * o1 + .44 * o2; t = tonen - 1 - trap(li, *((.22, .56) if tonen == 3 else (.02, .34, .62))); t = np.where(g_ > 1.02 - gloed, tonen + 1, t); t = np.where(g_ > 1.22 - gloed, tonen, t)
    y0, y1 = min(y - r_ for _, y, r_ in bollen_), max(y + r_ * .8 for _, y, r_ in bollen_); hoog = yy < y0 + .70 * (y1 - y0); t = np.where(hoog & (t >= tonen), tonen - 1, t)          # gloed alleen op de onderkant van de massa
    if waas: t = np.where(t >= tonen, tonen + 1, np.minimum(t + 1, tonen - 1))
    t = clean(t + 1, 5) - 1; m = heel(clean(m.astype(int), 3).astype(bool), 70); t = np.clip(t, 0, tonen + 1); s.img[m] = (c + t)[m]; return m


def stapel(x, y, b, h, seed):
    """een grote stapelwolk uit een stuk: brede platte voet, twee of drie torens en kleinere koppen langs de bovenrand"""
    r = np.random.default_rng(seed); q = []; torens = [(r.uniform(-.25, .2), 1., .42)] + [(k * r.uniform(.42, .62), r.uniform(.5, .74), .34) for k in (-1, 1)]
    prof = lambda u: h * max(max(z * np.exp(-((u - m) / w) ** 2) for m, z, w in torens), .26 * (1 - abs(u) ** 3))
    n = int(5 + b / 5)
    for i in range(n):
        u = -1 + 2 * (i + .5) / n; top = prof(u) * r.uniform(.92, 1.05); R = max(3., min(h * .30, top * .55))
        y0 = y - R * r.uniform(.45, .75)
        while y0 > y - top + R * .7: q.append((x + u * b + r.uniform(-1.5, 1.5), y0, R)); y0 -= R * r.uniform(.65, 1.)
        q.append((x + u * b, y - top + R * .72, R * r.uniform(.72, .95)))
    return q


def randvuur(s, v, w, seed):
    """het vuur van onze eigen motoren slaat onder de rand van de voorste schijf uit: likken langs de ronding, rechts en links"""
    f = np.random.default_rng(seed).uniform(0, 6.3, 4); cx, cy, a, b = ME; h = ANG((yy - cy) / b, (xx - cx) / a); d = (np.hypot((xx - cx) / a, (yy - cy) / b) - 1) * 34
    k = np.clip(1 - np.abs(h + .34) / .50, 0, 1) ** .6 + np.clip(1 - np.abs(np.abs(h) - 2.86) / .34, 0, 1) ** .6 * (h < 0); g = w * k * (10.5 + 4.4 * np.sin(h * 17 + f[0] + d * .12) + 2.4 * np.sin(h * 31 + f[1] - d * .15))
    for deel, c in ((1., v[1] + 1), (.72, v[1]), (.42, v[0] + 1), (.18, v[0])): s.img[(d > -3) & (d < g * deel)] = c


def rook(s, bollen_, c, seed, tonen=4, diep=.6): return wolkje(s, bollen_, c, tonen, seed, (-.22, .06, .56) if tonen == 4 else (-.02, .54), diep=diep, zacht=4)


def zaal(naam, zak):
    """de zaal uit scene kosmos in zijn gewone kleuren; zak = zoveel lijnen is de planeet al weggezakt"""
    import gevechtsachtergronden as g
    s = g.kosmos(); s.naam = naam; s.kleur = [(c[0],) * 3 for c in s.kleur]; s.helling = [(h[0], h[1], h[1], h[1]) for h in s.helling]; s.schaduw = [s.schaduw[0]] * 3; s.vlag = 0; s.spiegel = (0, 0, 0, 0); s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); s.anders = {}; s.banden = []
    P = lambda a: s.kleur.index((a,) * 3); q = dict(me=P((214, 226, 250)), gl=P((46, 50, 116)), lp=P((140, 244, 255)) - 1); s.kleur.insert(q['me'] + 3, ((38, 42, 88),) * 3)
    s.img[s.img >= q['me'] + 3] += 1; s.kringen = [([k + (k >= q['me'] + 3) for k in r_], t) for r_, t in s.kringen]; q['gl'] += 1; q['lp'] += 1
    # de platforms uit het beeld halen: daar loopt de planeet door
    pl = np.zeros((H, W), bool)
    for p_ in (FOE, ME):
        for k in range(9): pl |= np.roll(schijf(p_), k, 0) < 1.04
    s.img[pl & (yy > 52)] = L; pn = P((70, 136, 208)); s.img[(yy > 71) & (s.img >= pn) & (s.img < pn + 5)] = L          # onder de schijf ruimte in het palet voor vuur en rook
    if zak:
        s.img = np.roll(s.img, zak, 0); s.img[:zak] = L; k = np.array([h[0] for h in s.helling]); s.helling = [(0 if h[0] == 0 else min(h[0] + zak, 111 - (len(s.helling) - 1 - i)),) + h[1:] for i, h in enumerate(s.helling)]
    return s, q


def lancering(n):
    """b1 de motoren slaan aan  b2 vol vermogen, rook kolkt weg  b3 los van de grond, de rook slokt de zaal op"""
    s, pq = zaal('finale_cosmic_b%d' % n, (0, 2, 9)[n - 1]); v = vlamverf(s); ro = K(s, *((255, 236, 204), (240, 186, 156), (176, 130, 156), (112, 88, 140))[:3])
    if n == 1: motoren(s, v, 17, .75, 1)
    if n == 1:
        rook(s, [(120, 90, 6), (128, 94, 7), (113, 94, 5), (138, 96, 7), (107, 97, 3.5)], ro, 3, 3); rook(s, [(4, 100, 6), (12, 104, 7), (-3, 106, 7), (20, 108, 5)], ro, 4, 3); rook(s, [(124, 106, 5), (132, 108, 6), (117, 110, 4)], ro, 5, 3); rook(s, [(234, 92, 7), (226, 95, 7), (241, 96, 7)], ro, 6, 3)
    if n == 2:
        rook(s, [(104, 92, 8), (114, 86, 8), (124, 92, 10), (95, 99, 9), (108, 101, 11), (125, 104, 11), (88, 107, 7), (140, 106, 11)], ro, 3, 3); rook(s, [(4, 88, 9), (-6, 96, 12), (15, 95, 10), (25, 103, 9), (8, 106, 12), (34, 110, 6)], ro, 4, 3)
        rook(s, [(236, 86, 9), (244, 94, 11), (228, 96, 10), (214, 101, 9), (238, 106, 12), (222, 109, 9)], ro, 6, 3)
    if n == 3:
        rook(s, [(6, 62, 12), (-6, 72, 14), (20, 71, 13), (33, 78, 12), (12, 84, 16), (46, 85, 12), (32, 95, 15), (60, 92, 12), (4, 102, 16), (54, 106, 14)], ro, 4, 3)
        rook(s, [(72, 88, 11), (84, 80, 12), (97, 72, 12), (108, 80, 13), (92, 92, 14), (114, 94, 14), (76, 102, 14), (100, 108, 14), (126, 108, 13), (142, 102, 12)], ro, 3, 3)
        rook(s, [(240, 66, 11), (248, 78, 13), (233, 82, 12), (222, 92, 12), (240, 96, 15), (206, 101, 11), (224, 108, 13), (190, 109, 9)], ro, 6, 3)
    s.img[s.img == ro + 2] = pq['me'] + 1                         # schaduw van de rook in het blauwgrijs van het platform: koel nachtlicht, en het spaart paletruimte
    if n > 1: motoren(s, v, (0, 33, 40)[n - 1], (0, 1., 1.1)[n - 1], n)
    platform_(s, FOE, pq); platform_(s, ME, pq); return s


def b_door():
    """b4: een paar grote rookmassa's, licht van boven, oranje gloed van onderen, met doorkijkjes naar de nacht"""
    s = Scene('finale_cosmic_b4'); verloop(s, (0, (22, 18, 64)), (60, (40, 30, 88)), (111, (70, 44, 100))); s.img[:] = L; ro = K(s, (240, 214, 206), (194, 152, 176), (132, 100, 150), (84, 62, 118), (255, 176, 88), (222, 108, 72)); pq = verf_plat(s); v = vlamverf(s)
    for k, (x, y, b, h) in enumerate(((190, 30, 50, 44), (46, 50, 54, 50), (128, 78, 40, 40), (238, 88, 44, 44), (24, 116, 56, 46), (160, 122, 60, 38))): damp(s, stapel(x, y, b, h, 70 + k), ro, 70 + k, .36 + .07 * (y > 70), 4)
    motoren(s, v, 36, 1.1, 4); platform_(s, FOE, pq); platform_(s, ME, pq); s.schaduw = [(70, 50, 104)] * 3; return s


# de wolken op hun plek in b5: (x, voet, halve breedte, hoogte, zakt per beeld, soort) ; 0 = ver, 1 = gewoon, 2 = vlakbij en vaag
WOLKEN = [(136, 22, 17, 11, 15, 0), (226, 2, 15, 10, 15, 0), (30, -14, 18, 11, 15, 0), (112, -30, 16, 10, 15, 0),
          (58, 40, 44, 32, 37, 1), (198, -1, 44, 32, 37, 1), (84, -44, 46, 34, 37, 1), (206, -72, 42, 32, 37, 1),
          (2, 122, 46, 46, 66, 2), (238, 116, 40, 42, 66, 2), (246, -6, 44, 46, 66, 2), (-6, -76, 48, 48, 66, 2)]


def klim(n):
    """b5-b8: recht omhoog door de nachtwolken; elke wolk zakt per beeld een vast stuk, de lucht wordt donkerder en er komen sterren bij"""
    i = n - 5; s = Scene('finale_cosmic_b%d' % n); lucht = [((30, 26, 84), (104, 78, 148)), ((22, 22, 74), (84, 70, 144)), ((15, 18, 64), (60, 64, 138)), ((10, 14, 56), (38, 60, 134))][i]; mix = lambda c, k: tuple(int(a * (1 - k) + b * k) for a, b in zip(c, lucht[0]))
    verloop(s, (0, lucht[0]), (60, mix(lucht[1], .55)), (111, lucht[1])); s.schaduw = [lucht[0]] * 3; s.img[:] = L; pq = verf_plat(s); v = vlamverf(s)
    st = K(s, (255, 255, 255), (184, 204, 255), (104, 126, 206), (184, 204, 255)); sterren(s, st, (9, 16, 25, 34)[i], 21, (np.hypot(dx_(FOE[0]) * .22, yy - 74.) > 21) & (yy < 84), 3)
    for k in range(4): s.img[s.img == st + k] = pq['me'] + k % 2                      # de kleuren van het platform, dat spaart paletruimte
    kl = [mix(c, i * .07) for c in ((190, 176, 226), (134, 122, 192), (86, 78, 154), (250, 158, 84), (196, 98, 96))]; w = K(s, *kl)
    for soort in (0, 1, 2):
        for k, (x, y, b, h, zak, so) in enumerate(WOLKEN):
            if so == soort: damp(s, stapel(x, y + zak * i, b, h, 40 + k) if so else tros(x, y + zak * i, b, h, 40 + k, 3), w, 40 + k, (.10, .34, .30)[so] - .03 * i, 3, so != 1)
    motoren(s, v, 36, 1., n); platform_(s, FOE, pq); platform_(s, ME, pq); return s


def rand_(n):
    """b9: boven de dampkring, de aarde wordt rond   b10: sterren trekken strepen, het gat gloort   daarna stand 1"""
    i = n - 9; s = Scene('finale_cosmic_b%d' % n); s.img[:] = L; pq = verf_plat(s); v = vlamverf(s); q_st = K(s, (255, 255, 255), (184, 204, 255), (104, 126, 206), (184, 204, 255)); s.kring(q_st, 4, 5)
    if i == 0: verloop(s, (0, (8, 12, 52)), (30, (18, 38, 110)), (52, (52, 106, 200)), (62, (150, 214, 250)), (111, (30, 80, 170)))
    else: verloop(s, (0, (5, 6, 30)), (40, (11, 16, 58)), (66, (22, 42, 112)), (111, (12, 18, 60)))
    cx, cy, r = ((84, 400, 340), (62, 292, 220))[i]; bl, wi = K(s, (222, 250, 255), (120, 206, 246), (62, 150, 224), (38, 96, 182), (24, 56, 132)), None; wi = bl
    vrij_ = (np.hypot(xx - cx, yy - cy) > r + 5) & (np.hypot(dx_(FOE[0]) * .22, yy - 74.) > 21); 
    if i == 0: sterren(s, q_st, 18, 60 + n, vrij_, 0, 6)
    else:                                                        # we schieten op het gat af: de sterren trekken strepen ervandaan
        rn = np.random.default_rng(5)
        for k in range(34):
            h, d0 = k * 2 * np.pi / 34 + rn.uniform(-.06, .06), rn.uniform(22, 84)
            for t in np.linspace(0, 1, 40):
                x, y = int(round(128 + np.cos(h) * (d0 + t * d0 * .34))), int(round(30 + np.sin(h) * (d0 + t * d0 * .34)))
                if 0 <= x < W and 0 <= y < 72 and vrij_[y, x]: s.img[y, x] = q_st + k % 4
    aarde(s, cx, cy, r, bl, wi, hel=i == 0)
    if i:                                                        # het zwarte gat als klein, fel oog in de verte
        he, bu = v[0], v[1]; u, w_ = dx_(128) * .98 - (yy - 30) * .19, dx_(128) * .19 + (yy - 30) * .98; e = np.hypot(u / 13, w_ / 2.6); s.img[e < 1] = bu; s.img[e < .62] = he + 1; b = np.hypot(dx_(128), yy - 30.); s.img[(b < 4.7)] = he; s.img[(b < 3.4)] = L
    motoren(s, v, (28, 16)[i], (.95, .75)[i], n); platform_(s, FOE, pq); platform_(s, ME, pq); s.schaduw = [(14, 20, 62)] * 3; return s


def finale_cosmic_b1(): return lancering(1)
def finale_cosmic_b2(): return lancering(2)
def finale_cosmic_b3(): return lancering(3)
def finale_cosmic_b4(): return b_door()
def finale_cosmic_b5(): return klim(5)
def finale_cosmic_b6(): return klim(6)
def finale_cosmic_b7(): return klim(7)
def finale_cosmic_b8(): return klim(8)
def finale_cosmic_b9(): return rand_(9)
def finale_cosmic_b10(): return rand_(10)
def finale_cosmic_1(): return stand(1)
def finale_cosmic_2(): return stand(2)
def finale_cosmic_3(): return stand(3)


SCENES = [finale_cosmic_b1, finale_cosmic_b2, finale_cosmic_b3, finale_cosmic_b4, finale_cosmic_b5, finale_cosmic_b6, finale_cosmic_b7, finale_cosmic_b8, finale_cosmic_b9, finale_cosmic_b10,
          finale_cosmic_1, finale_cosmic_2, finale_cosmic_3]


# ---------------------------------------------------------------- vel en filmpje
TEMPO = dict(zip(['b%d' % i for i in range(1, 11)], ((16, 2), (13, 4), (12, 5), (11, 4), (12, 3), (12, 3), (12, 2), (12, 2), (15, 1), (20, 0))))          # (beeldjes, schudden)


def laad(naam):
    import json, base64
    d = json.load(open(f'{HIER}/data/{naam}.json')); b = lambda q, h, w: np.frombuffer(base64.b64decode(q), np.uint8).reshape(h, w)
    d['img'] = b(d['img'], -1, W)[:H]; d['k'] = np.array(d['kleur'][0], float); d['v'] = np.array(d['verloop'][0], np.uint8)
    d.setdefault('films', []); d.setdefault('zacht', False)
    for f in d['films']: f['b'] = [b(q, f['vak'][3], f['vak'][2]) for q in f['beelden']['0']]
    return d


def beeldje(d, t):
    """het landschap op beeldje t, zoals de game het toont: kleurkringen (vloeiend vanaf tempo 8) en films"""
    k = d['k'].copy()
    for r_, tempo in d['kring']:
        n = len(r_); st = t // tempo; e = (t % tempo) / tempo if d['zacht'] and tempo >= 8 else 0
        for i, c in enumerate(r_): k[c] = d['k'][r_[(i + st) % n]] * (1 - e) + d['k'][r_[(i + st + 1) % n]] * e
    im = d['img'].copy()
    for f in d['films']: x, y, b, h = f['vak']; im[y:y + h, x:x + b] = f['b'][f['volgorde'][(t + f['fase']) // f['tempo'] % len(f['volgorde'])]]
    u = k.astype(np.uint8)[im]; m = im == 0; u[m] = d['v'][np.nonzero(m)[0]]; return u


def main():
    from PIL import Image, ImageDraw, ImageFont
    n = ['finale_cosmic_b%d' % i for i in range(1, 11)] + ['finale_cosmic_%d' % i for i in range(1, 4)]; G = os.path.join(HIER, '../../../../graphics/pokemon/')
    def spr(naam, bestand):
        im = Image.open(G + naam + '/' + bestand); a = np.array(im)[:64, :64]; P = np.array([[int(q) for q in l.split()] for l in open(G + naam + '/normal.pal').read().split('\n')[3:19]], np.uint8); return Image.fromarray(np.dstack([P[a], (a != 0) * 255]).astype(np.uint8))
    voor, rug = spr('metagross', 'anim_front.png'), spr('blastoise', 'back.png')
    def scherm(a, foe=True, kast=True):
        im = Image.fromarray(a[:, :240]); q = ImageDraw.Draw(im)
        if foe: im.paste(voor, (144, 5), voor)
        im.paste(rug, (32, 50), rug)
        for x0, y0, x1, y1 in ([(0, 15, 116, 36)] if foe and kast else []) + [(128, 77, 239, 102)]: q.rectangle((x0, y0, x1, y1), fill=(40, 44, 56), outline=(230, 230, 230))
        return im
    D = {a: laad(a) for a in n}; D['kosmos'] = laad('kosmos'); lijst = ['kosmos'] + n; v = Image.new('RGB', (4 * 728 + 8, 7 * 368 + 28), (24, 24, 32)); d = ImageDraw.Draw(v); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    for i, a in enumerate(lijst + ['gevecht ' + a for a in ('finale_cosmic_b3', 'finale_cosmic_b6', 'finale_cosmic_b10', 'finale_cosmic_1', 'finale_cosmic_2', 'finale_cosmic_3')]):
        i += 2 * (i >= len(lijst)); x, y = 8 + i % 4 * 728, i // 4 * 368; b = a.split()[-1]; u = beeldje(D[b], 0); im = scherm(u, b[-2] == '_') if ' ' in a else Image.fromarray(u[:, :240]); d.text((x, y + 4), a + (' (de zaal vooraf)' if a == 'kosmos' else ''), (240, 240, 240), ft); v.paste(im.resize((720, 336), 0), (x, y + 28))
    v.crop((0, 0, 2920, 6 * 368)).save(HIER + '/vel_finale_cosmic.png')
    if len(sys.argv) < 2: return
    fr = [scherm(beeldje(D['kosmos'], t), False) for t in range(0, 60, 3)]
    for a, (duur, schud) in TEMPO.items():
        for t in range(0, duur, 3):
            u = beeldje(D['finale_cosmic_' + a], t)
            if schud: u = np.roll(np.roll(u, (-1) ** (t // 3) * schud, 1), (t // 3 % 3 - 1) * (schud + 1) // 2, 0)
            fr.append(scherm(u, False))
    fr += [scherm(beeldje(D['finale_cosmic_1'], t), t > 24, t > 48) for t in range(0, 150, 3)]
    for a in ('2', '3'): fr += [scherm(beeldje(D['finale_cosmic_' + a], t)) for t in range(0, 180, 3)]
    fr = [f.resize((480, 224), 0) for f in fr]; pal = Image.new('RGB', (480, 224 * 7))
    for i, k in enumerate((0, 27, 36, 42, 50, 85, len(fr) - 1)): pal.paste(fr[k], (0, 224 * i))
    pal = pal.quantize(255, dither=0); q = [f.quantize(palette=pal, dither=0) for f in fr]; q[0].save(sys.argv[1] + '/finale_cosmic.gif', save_all=True, append_images=q[1:], duration=50, loop=0, optimize=False); print(len(q), 'beeldjes', len(q) * .05, 's')


if __name__ == '__main__': main()
