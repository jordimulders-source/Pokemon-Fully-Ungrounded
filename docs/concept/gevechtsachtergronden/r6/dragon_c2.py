"""Ronde 6, zaal C van Amara (Dragon, Las Ruincas, De Standbeelden), versie 2: door Jordi gekozen, alleen netter afgewerkt.
Hydreigon hangt voor een reusachtige gong; links een wand van lava, rechts een wand van water; de vloer is een spiegel.
Versie 1 (en zaal A en B) staan in dragon_keuze.py.
Gebruik: python3 dragon_c2.py = vel_dragon_c2.png plus de proef of het in vier paletten past; python3 dragon_c2.py <slaapt|wakker> uit.png = groot bekijken"""
import dragon_keuze as K
from dragon_keuze import *
from dragon_keuze import HIER
from droom import pluis
X_ = xx + .5 - HART
HZ, VLOER = 57, 70                                                               # voet van de wand; de plek op de vloer recht onder het beeld


def vervaag(m, n):
    """vloeiend masker: een paar keer middelen met de buren"""
    q = np.pad(m.astype(float), 8, mode='edge')
    for _ in range(n): q = (q * 2 + np.roll(q, 1, 0) + np.roll(q, -1, 0) + np.roll(q, 1, 1) + np.roll(q, -1, 1)) / 6
    return q[8:-8, 8:-8]


# richels: midden (afstand tot het hart), bovenkant, halve breedte, dikte, hoe ver de stroom eronder open blijft
RICHELS = {-1: ((77, 22, 11, 8, 15), (107, 36, 15, 9, 26), (126, 11, 14, 8, 24)), 1: ((74, 22, 10, 8, 20), (100, 36, 13, 9, 22), (122, 14, 9, 7, 18))}
# stromen: midden, halve breedte, helderheid
STROMEN = {-1: ((66.5, 5.5, .55), (77, 6.5, 1.), (89.5, 7., .8), (100, 4.6, .35), (110.5, 7.5, 1.), (122.5, 5.6, .5), (133, 6.5, .9)), 1: ((66, 4.2, .9), (73.5, 4.4, .5), (82, 5.2, 1.), (91, 4.2, .45), (99, 5., .95), (107, 4., .6), (115, 5., .9), (124, 5., .6))}


def wand(d, kant, c, r):
    """wand van lava of water: doorlopende stromen die om de richels heen splitsen en er weer onder samenkomen"""
    U = X_ * kant; s = U.copy(); open_ = np.zeros((H, W), bool); taai = kant < 0
    for cx, y0, b, dik, diep in RICHELS[kant]:
        dy = yy - y0; o = np.where(dy < -4, 0., np.where(dy < 0, b * np.sqrt(np.clip(1 - (dy / 5.) ** 2, 0, 1)), b * np.clip(1 - np.clip((dy - dik * .3) / diep, 0, 1) ** 1.7, 0, 1) ** .85)); R_ = b + 15.; u = s - cx; a = np.abs(u); s = np.where(a < R_, cx + np.sign(u) * np.clip(a - o, 0, None) * R_ / np.maximum(R_ - o, 1), s); open_ |= (a < o) & (dy >= 4)
    m = (yy < HZ + 3) & (U > 62); hoog = np.full((H, W), -9.); nr = np.zeros((H, W), int); mid = np.zeros((H, W))
    for i, (cx, b, _) in enumerate(STROMEN[kant]):
        ph = i * 2.4 + kant; q = 1.0 * np.sin(yy * .075 + ph) + .5 * np.sin(yy * .17 + ph * 2) if taai else .5 * np.sin(yy * .06 + ph); w = b * (1 + (.16 if taai else .10) * np.sin(yy * .11 + ph * 1.7)); u = (s - cx - q) / w; h = 1 - u * u; k = h > hoog; hoog = np.where(k, h, hoog); nr = np.where(k, i, nr); mid = np.where(k, u, mid)
    hl = np.array([q[2] for q in STROMEN[kant]])[nr]; ph = nr * 1.9 + kant; g1 = .86 - .40 * hl + .16 * np.sin(yy * (.13 if taai else .09) + ph); g0 = 1.27 - .42 * hl + .24 * np.sin(yy * (.105 if taai else .075) + ph * 1.3); h2 = 1 - (mid + .16) ** 2 * 1.15
    t = np.where(hoog < .14, 3, np.where(h2 < g1, 2, np.where(h2 < g0, 1, 0))); t[open_] = 3; d.img[m] = (c + t)[m]
    for cx, y0, b, dik, _ in RICHELS[kant]: richel(d, cx, y0, b, dik, kant, c, r)


def richel(d, cx, y0, b, dik, kant, c, r):
    """rotsblok dat uit de wand steekt: bovenvlak waar de stroom op valt, gebroken voorkant, schaduw eronder"""
    U = X_ * kant; u = (U - cx) / b; w = U - cx; bov = y0 + 1.3 * np.sin(w * .33 + cx) * (np.abs(u) < 1); voor = bov + 3 + .5 * np.sin(w * .5); sch_ = np.clip(u * (.35 if cx % 2 else -.35) + .85, 0, 1); ond = y0 + 3 + (dik - .5) * np.sqrt(np.clip(1 - np.abs(u) ** 2.4, 0, 1)) * sch_ + .8 * np.sin(w * .45 + cx)
    m = (np.abs(u) < 1) & (yy >= bov) & (yy < ond); sch = (np.abs(u) < .92) & (yy >= ond) & (yy < ond + 3); d.img[sch] = r + 4; top = m & (yy < voor); d.img[m] = r + 3; f = m & ~top; knik = cx % 7 - 3 + (yy - y0) * (.35 if cx % 2 else -.35) + .7 * np.sin(yy * .9); d.img[f & (w < knik)] = r + 2; d.img[f & (w < knik) & (yy > ond - 3)] = r + 3; d.img[f & (w >= knik) & (yy > ond - 2.6)] = r + 4; d.img[f & (np.abs(w - knik - b * .52) < .6) & (yy > voor + 1)] = r + 4
    d.img[top] = r + 1; d.img[top & (yy < bov + 1)] = r + 0; k = top & (np.abs(u + .05) < .62 + .08 * np.sin(yy * 2)); d.img[k] = c + 1; d.img[k & (yy < bov + 1.6) & (np.abs(u + .1) < .46)] = c + 0                   # hier komt de stroom neer
    for a, l_, br in (((.34 if cx % 2 else -.30), dik + 9, 3.2 if b > 11 else 2.6),):          # en loopt aan een kant in een tong over de voorkant, tot onder de richel
        k = (np.abs(w - a * b) < br * np.sqrt(np.clip(1 - np.clip((yy - y0 - 2) / l_, 0, 1) ** 3, 0, 1))) & (yy >= y0 + 2) & (yy < y0 + 2 + l_); d.img[k] = c + 1; d.img[k & (w - a * b > br * .3)] = c + 2; d.img[k & (np.abs(w - a * b + .6) < .6) & (yy < y0 + 2 + l_ * .6)] = c + 0
    d.img[om(m) & (np.abs(u) >= .9) & (yy > y0 + 1)] = c + 3


def ketting(d, x, y1, c, lijn):
    """echte schakels: om en om van voren (ovaal met een gat) en van opzij"""
    y = -3
    while y < y1:
        a, b = np.abs(xx - x), yy - y
        ring = ((a == 2) & (b >= 1) & (b <= 5)) | ((a <= 1) & ((b == 0) | (b == 6))); gat = (a <= 1) & (b >= 1) & (b <= 5); d.img[gat] = lijn; d.img[ring] = c + 1; d.img[ring & (xx < x) & (b < 4)] = c + 0; d.img[ring & (xx > x)] = c + 2
        z = (a == 0) & (b >= 5) & (b <= 9); d.img[(a == 1) & (b >= 6) & (b <= 8)] = lijn; d.img[z] = c + 2; d.img[z & (b < 7)] = c + 1; y += 8





def dragon_c2(stand='slaapt'):
    d = Doek([(0, (16, 12, 44)), (56, (40, 26, 74)), (111, (14, 10, 40))]); st = d.k(*BT); r = d.k((150, 130, 178), (104, 86, 140), (72, 56, 108), (46, 34, 78), (18, 12, 42)); la = d.k((255, 240, 150), (255, 150, 56), (206, 62, 50), (124, 30, 62)); wt = d.k((222, 250, 255), (96, 196, 236), (44, 114, 196), (32, 58, 138)); go = d.k((255, 226, 138), (214, 146, 70), (150, 86, 62), (98, 52, 62), (62, 32, 58)); X, Y = X_, yy + .5 - 31
    wand(d, -1, la, r); wand(d, 1, wt, r)
    # rotspijlers tussen de wanden en de gong
    for kant, c in ((-1, la), (1, wt)):
        U = X * kant; bi = 57.5 + 1.2 * np.sin(yy * .19 + kant) + .7 * np.sin(yy * .47); bu = 66 + 2. * np.sin(yy * .13 + kant * 2) + .9 * np.sin(yy * .41); m = (U > bi) & (U < bu) & (yy < HZ + 2); f = (U - bi) / (bu - bi); knik = np.sin(yy * .23 + kant * 2 + f * 2); d.img[m] = r + 3; d.img[m & (f < .30)] = r + 4; d.img[m & (f > .56 + .16 * knik)] = r + 2; d.img[m & (f > .84)] = c + 3; d.img[m & (f > .84) & (knik > -.2)] = c + 2; d.img[(U >= bu) & (U < bu + 1) & (yy < HZ)] = c + 3
    # gong: dikke ronde rand, een verhoogde ring en een glans die als wig over het metaal ligt
    R = np.hypot(X, Y); A = np.arctan2(Y, X); m = R < 54; lin, re = -(X * .80 + Y * .60) / np.maximum(R, 1), (X * .92 - Y * .38) / np.maximum(R, 1)
    d.img[om(m)] = r + 4; d.img[m] = go + 3; glans = np.cos(2 * (A - np.radians(218))) ** 1; d.img[m & (glans > .52)] = go + 2
    ro = (R - 50) / 4.; k = m & (R > 45.5); n = lin * ro + .55 * np.sqrt(np.clip(1 - ro * ro, 0, 1)); d.img[k] = go + trap(-n, -.86, -.50, -.10, .52)[k]; d.img[k & (lin < -.1) & (R > 52.6) & (re > .35)] = wt + 2; d.img[k & (R > 52.6) & (re > .86)] = wt + 1
    d.img[m & (R > 44.3) & (R <= 45.5)] = go + 4
    ro = (R - 38.5) / 2.6; k = np.abs(ro) < 1; n = lin * ro + .35; d.img[k] = go + trap(-n, -.92, -.35, .25)[k]; d.img[(R > 34.6) & (R <= 35.9)] = go + 4
    k = R < 34.6; d.img[k] = go + 4; ro = R / 34.6; d.img[k & (glans > .72) & (ro > .52 + .10 * np.sin(A * 3))] = go + 3
    for dx in (-15, 15): ketting(d, HART + dx, 26, go, go + 4)
    spiegel(d, stand, st, r, la, wt, go); oever(d, r, la, wt)
    b_ = zet_beeld(d, stand, st); T = d.img - st; rand = b_ & ~np.roll(b_, 1, 1) & (T == 5); d.img[rand & (X < 20)] = st + 4                          # warm licht van links: alleen de randlijn een steentint lichter
    for p, sd in ((VOOR, 3), (ME, 5)): plat(d, p, 8 if p is VOOR else 9, r, la, wt, go, sd)
    return d


def plat(d, p, dik, r, la, wt, go, seed):
    """het podium van versie 1, met een schaduwlijn achterlangs en licht van beide wanden"""
    f0 = schijf(p); achter = om(f0 < 1) & (yy <= p[1]); d.img[achter] = r + 4; f = podium(d, p, dik, r, r + 4, seed, -.5 if p is VOOR else .5, wt if p is VOOR else la)
    u = (xx - p[0]) / p[2]; v = (yy - p[1]) / p[3]; top = f < 1; d.img[top & (f > .84) & (d.img == r + 0)] = r + 1; e = top & om(~top) & (v > -.75); d.img[e & (u < -.25)] = go + 1; d.img[e & (u < -.62)] = go + 0; d.img[e & (np.abs(u) <= .25)] = r + 0; d.img[e & (u > .25)] = r + 0; d.img[e & (u > .55)] = wt + 1


def oever(d, r, la, wt):
    """waar de wanden de vloer raken: een stenen kade in het midden, lava die zich ophoopt, water dat verstuift"""
    x = xx + .5; top = 56 + .9 * np.sin(x * .13) + .6 * np.sin(x * .31 + 1); ond = 60.5 + 1.1 * np.sin(x * .17 + 2) + .7 * np.sin(x * .43); m = (np.abs(X_) < 72) & (yy >= top) & (yy < ond); d.img[m] = r + 3; d.img[m & (yy < top + 1.8)] = r + 2; d.img[m & (yy < top + .9)] = r + 1; g = np.floor((x + 1.5 * np.sin(yy)) / 11.5); d.img[m & (g != np.roll(g, 1, 1))] = r + 4; d.img[m & (yy >= ond - 1)] = r + 4
    m = (X_ < -62) & (yy >= 55 + 1.6 * np.sin(x * .19)) & (yy < 60 + 1.5 * np.sin(x * .23 + 1)); d.img[m] = la + 2
    for bx, by, a, e in ((60, 58.6, 8, 4.2), (24, 58, 12, 5.4), (43, 60.4, 13, 6.4), (6, 61, 14, 7.)):          # taaie bulten die over elkaar de vloer op kruipen, van achter naar voren
        u, v = (x - bx) / a, (yy + .5 - by) / e; q = u * u + v * v + .09 * np.sin(np.arctan2(v, u) * 3 + bx); l_ = -.45 * u - .80 * v + .35 * np.sqrt(np.clip(1 - q, 0, 1)); k = q < 1; d.img[k] = (la + trap(-l_, -.78, -.20, .50))[k]; d.img[(q >= 1) & (q < 1.22) & (v > .15) & (x < 68)] = la + 3
    oud = d.img.copy(); pluis(d.img, [(196, 57.6, 8, 4.6), (210, 56.6, 9, 5.6), (224, 57.4, 9, 5.), (238, 56.4, 9, 5.8), (252, 57.4, 9, 5.), (203, 60, 8, 3.4), (217, 60.4, 9, 3.6), (231, 60.2, 9, 3.6), (246, 60.4, 9, 3.6), (190, 60.2, 6, 2.6)], [wt, wt + 1, wt + 2, wt + 3], (.62, .20, -.35), 1); d.img[:, :170] = oud[:, :170]


# dezelfde stromen als in de wand, voor de spiegeling samengenomen tot enkele brede
BREED = {-1: ((69, 8), (89, 9.5), (111, 10), (131, 9)), 1: ((66, 5.5), (81, 8), (99, 8), (117, 9))}


def wandspiegel(kant, c, r):
    """de wand zoals de vloer hem terugkaatst: dezelfde richels en stromen in grote vormen, gedempt. Geeft een beeld dat nog rechtop staat"""
    U = X_ * kant; s = U.copy(); open_ = np.zeros((H, W), bool); b_ = np.full((H, W), c + 3)
    for cx, y0, b, dik, diep in RICHELS[kant]:
        dy = yy - y0; o = np.where(dy < -4, 0., np.where(dy < 0, b * np.sqrt(np.clip(1 - (dy / 5.) ** 2, 0, 1)), b * np.sqrt(np.clip(1 - (dy / (dik + diep * .55)) ** 2, 0, 1)))); R_ = b + 15.; u = s - cx; a = np.abs(u); s = np.where(a < R_, cx + np.sign(u) * np.clip(a - o, 0, None) * R_ / np.maximum(R_ - o, 1), s); open_ |= (a < o) & (dy >= 0)
    for i, (cx, b) in enumerate(BREED[kant]): b_[np.abs(s - cx - .9 * np.sin(yy * .08 + i * 2)) < b * (.74 + .12 * np.sin(yy * .11 + i * 1.7))] = c + 2
    b_[open_] = c + 3; b_[yy > HZ - 5 + 1.5 * np.sin(xx * .24)] = c + 2
    g = b_ == c + 3; h = g & np.roll(g, 1, 1) & np.roll(g, 2, 1); b_[g & ~(h | np.roll(h, -1, 1) | np.roll(h, -2, 1))] = c + 2             # spleten smaller dan drie pixels vallen weg
    for cx, y0, b, dik, _ in RICHELS[kant]:
        w = U - cx; u = w / b; sch = np.clip(u * (.35 if cx % 2 else -.35) + .85, 0, 1); bov = y0 + .9 * np.sin(w * .2 + cx); m = (np.abs(u) < 1) & (yy >= bov) & (yy < y0 + 3 + dik * np.sqrt(np.clip(1 - np.abs(u) ** 2.4, 0, 1)) * sch); b_[m] = r + 4; b_[m & (yy < bov + 3.4)] = r + 3; a = .34 if cx % 2 else -.30; b_[(np.abs(w - a * b) < 3.) & (yy >= bov) & (yy < y0 + dik + 12)] = c + 2
    return b_


def spiegel(d, stand, st, r, la, wt, go):
    """de vloer: donkere, vereenvoudigde spiegeling in grote vormen, met enkele brede rimpels rond de podia"""
    n = yy - HZ; rim = lambda p, l_, f: np.exp(-np.abs(np.sqrt(schijf(p)) * 0 + np.hypot((xx - p[0]) / p[2], (yy - p[1] - 6) / (p[3] * 1.15)) - f) / l_)
    golf = (1. + n * .05) * np.sin(n * .21 + 1.3 * np.sin(n * .08) + X_ * .012); x = X_ + golf; Y = (HZ + 1 - n) - 31.; R = np.hypot(x, Y); v = yy >= HZ; d.img[v] = r + 4
    # de wanden op hun kop, met rimpels die naar voren breder en langer worden
    t = np.clip(yy - 61, 0, None); g2 = (.5 + t * .06) * np.sin(8.5 * np.log(t + 16) + X_ * .02); sy, sx = np.clip(np.round(58 - t * 1.02).astype(int), 0, H - 1), np.clip(np.round(xx + g2).astype(int), 0, W - 1)
    for kant, c in ((-1, la), (1, wt)): m = v & (x * kant > 66 + 1.5 * np.sin(n * .16)); d.img[m] = wandspiegel(kant, c, r)[sy, sx][m]
    m = v & (R < 54); d.img[m] = go + 4; k = m & (R > 45); d.img[k] = go + 3; d.img[k & (x < 8) & (R > 47.5) & (R < 52)] = go + 2; k = m & (np.abs(R - 38.5) < 2.6); d.img[k] = go + 3
    # het beeld: een donkere vorm, gespiegeld rond de plek waar hij boven de vloer hangt
    e = Doek([(0, (0, 0, 0)), (111, (0, 0, 0))]); s_ = e.k(*BT); dicht = zet_beeld(e, stand, s_); dicht = vervaag(vervaag(dicht, 5) > .44, 5) if stand == 'slaapt' else vervaag(vervaag(dicht, 16) > .37, 9); vol = dicht; sy = np.clip(np.round(VLOER - (yy - VLOER) / .66).astype(int), 0, H - 1); sx = np.clip((xx + np.round(golf)).astype(int), 0, W - 1); q = vol[sy, sx]; m = v & (yy > VLOER - 1) & (q > .5); d.img[m] = r + 3; d.img[om(m) & (yy > VLOER + 3)] = r + 4
    m = v & (np.hypot((xx - HART) / 34, (yy - VLOER) / 3.6) < 1); d.img[m] = r + 4
    # brede rimpels: delen van ellipsen rond de podia, in het midden dikker dan aan de punten
    for p, fac, a0, a1, dk in ((ME, 1.28, -150, -62, 2.4), (ME, 1.58, -128, -50, 2.0), (VOOR, 1.32, 98, 172, 2.4), (VOOR, 1.62, 112, 160, 1.8), (VOOR, 1.30, 28, 70, 2.2)):
        u, w = (xx - p[0]) / p[2], (yy - p[1] - 7) / (p[3] * 1.12); f = np.hypot(u, w); a = np.degrees(np.arctan2(w, u)); t = np.clip((a - a0) / (a1 - a0), 0, 1); dik = dk * np.sin(np.pi * t) ** .7; k = v & (yy > HZ + 5) & (a > a0) & (a < a1) & (np.abs(f - fac) * p[3] < dik * .5) & (dik > 1.1); o = d.img.copy()
        for van, naar in ((r + 4, r + 3), (r + 3, r + 2), (go + 4, go + 3), (go + 3, go + 2), (la + 3, la + 2), (wt + 3, wt + 2)): d.img[k & (o == van)] = naar


def vel(uit):
    from PIL import ImageFont
    f = ImageFont.load_default(24); B, R = 720, 336; v = Image.new('RGB', (B * 2 + 60, 4000), (24, 24, 32)); q = ImageDraw.Draw(v); y = 20; oud, nw = [K.dragon_c(s).rgb() for s in ('slaapt', 'wakker')], [dragon_c2(s).rgb() for s in ('slaapt', 'wakker')]
    P = lambda a, x, y: v.paste((Image.fromarray(a[:, :240]) if isinstance(a, np.ndarray) else a).resize((B, R), 0), (x, y)); T = lambda s, x, y: q.text((x, y), s, fill=(255, 255, 255), font=f)
    T('Vorige C', 20, y); T('Nieuwe C', B + 40, y); y += 36
    for a, b in zip(oud, nw): P(a, 20, y); P(b, B + 40, y); y += R + 12
    T('In gevecht: grote en kleine tegenstander', 20, y); y += 36
    for foe in ('dragonite', 'pikachu'):
        for i, a in enumerate(nw): P(gevecht(a, foe), 20 + i * (B + 20), y)
        y += R + 12
    T('Uitsnedes op 6x: lava, water, gong, spiegeling links en rechts', 20, y); y += 36
    for i, (a, x0, y0) in enumerate(((nw[0], 0, 0), (nw[0], 180, 0), (nw[0], 72, 0), (nw[0], 0, 52), (nw[0], 122, 52))): b, h = (60, 64) if i < 2 else (110, 60) if i == 2 else (118, 60); im = Image.fromarray(a[y0:y0 + h, x0:x0 + b]).resize((b * 6, h * 6), 0); v.paste(im, (20 + (i % 2) * (B + 20), y)); y += (h * 6 + 12) * (i % 2 or i == 4)
    v.crop((0, 0, v.width, y + 10)).save(uit)


if __name__ == '__main__':
    if len(sys.argv) > 2: Image.fromarray(dragon_c2(sys.argv[1]).rgb()[:, :240]).resize((1920, 896), 0).save(sys.argv[2]); sys.exit()
    vel(HIER + '/vel_dragon_c2.png'); import gevechtsachtergronden as G, tempfile; G.OUT = tempfile.mkdtemp()
    for st_ in ('slaapt', 'wakker'):
        d = dragon_c2(st_); s = Scene('dragon_c2'); s.kleur = [((255, 0, 255),) * 3] + [(c,) * 3 for c in d.kl[1:]]; s.helling = [(y, c, c, c) for y, c in d.helling]; s.img = d.img.copy(); s.schaduw = [(40, 30, 60)] * 3; print(st_, len(np.unique(d.img)), 'kleuren'); G.inpakken(s)
