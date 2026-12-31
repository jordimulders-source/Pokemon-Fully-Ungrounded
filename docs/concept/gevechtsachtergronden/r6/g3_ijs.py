"""Ronde 6, reeks 3, groep ijs: Hielo Viejo (gletsjer), Meltwater Cave (gletsjergrot), Poncho Pass (hogepas) en Alto Bay (hoogmeer).
Grote massa's met een lichtkant en een schaduwkant; elk ding heeft een voet en een slagschaduw. Gebruik: python3 g3_ijs.py [scene ...] (bouwt en maakt vel_g3_ijs.png met het gevechtsscherm)"""
import os, sys; HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from gevechtsachtergronden import Scene, schijf, heel, wn, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, top, omtrek, hemel, WEG
from droom import kls, ell, tint, trossen, plaat, golfjes, pluis, boomkroon, doos, buis2, kei2, sprietjes


# ================================================================ gereedschap
def start(naam, helling, schaduw):
    s = Scene(naam); s.zacht = True; s.schaduw = schaduw; s.helling = helling; s.img[:] = L; s.deeltjes = WEG; s.banden = [(0, 0, 0)]; return s


def blok(b, m, c, om=None):
    """rand om een vlak: alleen waar niets anders van hetzelfde ding ligt"""
    b[m] = c; return m


def spar(b, x, voet, h, c, sch, seed=1, n=None):
    """besneeuwde spar zoals op de kaart: volle rokken die trapsgewijs breder worden. Per rok van boven naar beneden: schaduw van de rok erboven, een kussen
    sneeuw op de rug (links wit, rechts in de schaduw), groen dat van links naar rechts donkerder wordt, en een donkere, getande onderrand.
    c = (sneeuw, sneeuw in de schaduw, groen licht, groen, groen donker, stam)"""
    x = int(round(x)); voet = int(voet); h = int(h); br = h * .33; th = max(2, int(h * .11)); n = n or max(3, int(round(h / 6.5))); hs = h - th; C = c
    b[(ell(x + br * .5, voet, br * 1.05, max(1.2, h * .055)) < 1)] = sch
    st = 1 if h < 26 else 2; q = (dx_(x) >= -st + (st > 1)) & (dx_(x) <= st) & (yy > voet - th - 3) & (yy <= voet); b[q] = C[5]
    ond = [int(round(hs * ((k + 1) / n) ** .95)) for k in range(n)]
    for k in range(n - 1, -1, -1):                                         # rok k beslaat de rijen vo .. ond[k]; de onderste eerst
        vo = ond[k - 1] if k else 0
        a = br * ((k + 1) / n) ** .8; hk = ond[k] - vo
        for j in range(hk):
            f = (j + 1) / hk; w = a * ((.12 + .88 * f) if k == 0 else (.56 + .44 * f)); w = max(w, .4); y = voet - h + vo + j
            if not 0 <= y < H: continue
            for X in range(-int(round(w)), int(round(w)) + 1):
                u = X / (w + .5); t = 2 if u < -.38 else 3 if u < .36 else 4
                rand_ = abs(u) * .9 + .16 * np.cos(X * 2.1 + k)                     # sneeuw ligt dik in het midden en loopt dun uit naar de takpunten
                if k and j == 0: t = 4
                elif -.80 < u < .66 and f < (.78 if k == 0 else .86) - rand_ * .52: t = 0 if u < .14 else 1
                elif j == hk - 1 and hk > 3: t = min(t + 1, 4)
                Y = y + (abs(u) > .5) * (a > 3) + (abs(u) > .84) * (a > 6)              # takken hangen naar buiten toe af
                if j == 0 and Y > y: b[y:Y, (x + X) % W] = C[4 if k else t]
                if Y < H: b[Y, (x + X) % W] = C[t]
        y = voet - h + ond[k]                                              # takpunten hangen onder de rok uit
        if 0 <= y < H and a > 2.2:
            for X in range(-int(round(a)), int(round(a)) + 1):
                Y = y + (abs(X) > .5 * a) * (a > 3) + (abs(X) > .84 * a) * (a > 6)
                if Y < H and ((X + int(round(a))) % 3 != 1 or abs(X) >= round(a) - .5): b[Y, (x + X) % W] = C[4] if X > -a * .5 else C[3]


def rots(b, x, y, w, h, c, sch, straal, naden=(), kap=None, glans=False):
    """rotsblok met een eigen omtrek: straal = afstand tot de rand per richting (gelijk verdeeld, begint rechts en draait met de klok mee), 1 = w of h. naden = lijnen in (u, v), u van -1 tot 1, v van 0 (voet) tot 1
    (kop). Vijf tinten vanaf c; de ronding volgt de omtrek. kap = (sneeuw, sneeuw in de schaduw)"""
    b[(ell(x + w * .30, y, w * 1.12, max(1.6, h * .15)) < 1) & (yy >= y - 2)] = sch; dx, dy = dx_(x) / w, (yy - y + h * .46) / (h * .54); ho = np.mod(np.arctan2(dy, dx), 2 * np.pi); st = np.r_[straal, straal[0]]; f = ho / (2 * np.pi) * (len(st) - 1); i = np.clip(f.astype(int), 0, len(st) - 2); f = f - i; f = f * f * (3 - 2 * f); ra = st[i] * (1 - f) + st[i + 1] * f
    d = np.hypot(dx, dy) / ra; m = (d < 1) & (yy <= y); k = d ** 1.5 / np.maximum(np.hypot(dx, dy), .01); nx, ny = dx * k, dy * k; q = np.hypot(nx, ny).clip(0, .999); l_ = -nx * .52 - ny * .60 + np.sqrt(1 - q * q) * .61
    tint(b, m, l_, c, (.90 if glans else .84, .48, .06, -.36)); q = m & ~np.roll(m, -1, 0); b[q] = c + 4
    for nd in naden: q = lijn([(x + a_ * w, y - v_ * h) for a_, v_ in nd]) & m; b[q] = np.minimum(b + 2, c + 4)[q]; q2 = np.roll(np.roll(q, 1, 1), 1, 0) & m & ~q; b[q2] = np.maximum(b - 1, c)[q2]
    if kap:
        bo = np.array([np.nonzero(m[:, X])[0].min() if m[:, X].any() else 99 for X in range(W)])[None]; k = m & (yy < bo + 1.2 + h * .08 + .9 * np.sin(xx * .9 + x)) & (yy < y - h * .50); q = (np.roll(k, -1, 0) | np.roll(k, 1, 1) | np.roll(k, -1, 1)) & ~m & ~np.isin(b, (c, c + 1, c + 2, c + 3, c + 4)); b[q] = np.where(dx > .1, sch, kap[1])[q]; q = np.roll(k, 1, 0) & m & ~k; b[k] = np.where(dx < .25, kap[0], kap[1])[k]; b[q] = np.minimum(b + 1, c + 4)[q]
    return m


def schots(b, x, y, a, dik, c, seed=0, wat=None):
    """drijvende ijsschots: onregelmatig bovenvlak, zijkant met licht links en donker rechts, lichte streep op het water. c = (wit, licht, zij licht, zij, zij donker); wat = kleur van de waterlijn"""
    x, y, e = round(x), round(y), round(a * .37) + .45                       # op hele pixels: dan trilt de vorm niet als de schots drijft
    def plak(k):                                                            # doorsnede k lijnen onder het bovenvlak: eerst bijna even breed, onderaan rond afgesleten door het water
        f = k / max(round(dik), 1); g = 1 - .02 * k - .26 * f ** 2.6; dx, dy = dx_(x) / a / g, (yy - y - k) / e / g; ho = np.arctan2(dy, dx); return np.hypot(dx, dy) < 1 + .045 * np.sin(ho * 2 + seed) + .025 * np.sin(ho * 3 + seed * 2)
    m = plak(0); al = m.copy()
    for k in range(1, int(round(dik)) + 1): al |= plak(k)
    z = al & ~m; u = dx_(x) / a + .08 * np.sin(yy * 1.1 + seed); on = np.pad(m, ((1, 0), (0, 0)))[:H]
    if wat is not None: q = (np.roll(al, 1, 0) | np.roll(np.roll(al, 1, 0), 1, 1) | np.roll(np.roll(al, 1, 0), -1, 1)) & ~al & (yy > y); b[q] = wat
    b[z] = np.where(u < -.40, c[2], np.where(u < .20, c[3], c[4]))[z]; b[z & on & (u >= -.40) & (u < .30)] = c[2]; b[z & on & (u >= .30)] = c[3]
    b[m] = c[0]; q = m & (dx_(x) / a * .6 + (yy - y) / e * .8 > .50 + .10 * np.sin(xx * .8 + seed)); b[q] = c[1]
    return al


def prisma(b, x, voet, h, w, scheef, c, plek=None):
    """een zeskantig kristal: smal lichtvlak links, breed voorvlak, donker zijvlak rechts, en een punt met drie schuine vlakken. c = vijf tinten; w = halve breedte"""
    P = lambda u, v: (x + u * w + scheef * v * h, voet - v * h); r1, r2 = -.42, .34; k = 1 - min(.42, w * 1.9 / h)
    vl = [([(-1, 0), (r1, -.02), (r1, k - .03), (-1, k + .02)], 1), ([(r1, -.02), (r2, -.02), (r2, k - .05), (r1, k - .03)], 2), ([(r2, -.02), (1, 0), (1, k), (r2, k - .05)], 3),
          ([(-1, k + .02), (r1, k - .03), (.02, 1)], 0), ([(r1, k - .03), (r2, k - .05), (.02, 1)], 1), ([(r2, k - .05), (1, k), (.02, 1)], 3)]; al = np.zeros((H, W), bool)
    for pts, t in vl:
        m = vlak([P(*q) for q in pts]) & (yy <= voet)
        if plek is not None: m &= plek
        b[m] = c[t]; al |= m
    for u in (r1, r2):                                                        # ribben: links vangt licht, rechts is donker
        l_ = lijn([P(u, 0), P(u, k - (.03 if u == r1 else .05)), P(.02, 1)]) & al; b[l_] = c[0 if u == r1 else 2]
    q = al & ~np.roll(al, -1, 1); b[q] = c[4]; q = al & (voet - yy < h * .09) & (dx_(x) > -w * .4); b[q] = np.where(b[q] == c[1], c[2], np.where(b[q] == c[2], c[3], c[4])); return al


def ribbel(b, x, y, w, licht_, sch, plek):
    """lage sneeuwribbel: een gebogen lichte kam met daaronder een zachte schaduw die in het midden het dikst is, alleen binnen plek"""
    u = dx_(x) / w; Y = np.round(y - (1.4 + w * .06) * np.sqrt(np.clip(1 - u * u, 0, 1)) + .35 * np.sin(xx * .7 + x)); in_ = np.abs(u) <= 1
    q = in_ & (yy > Y) & (yy <= Y + np.round(.6 + (1.0 + w * .05) * (1 - np.abs(u + .1)))) & (np.abs(u) < .88) & plek; b[q] = sch
    q = in_ & (yy == Y) & (u < .8) & plek; b[q] = licht_


# ================================================================ 1. Hielo Viejo: de punt van de oude gletsjer in het smeltmeer
def serac(b, x0, x1, yt, yf, li, c, seed, al, helt=0., kleed=None):
    """een toren ijs of rots: gebroken kop, daaronder een wand van staande ronde plooien. Gebogen dwarsbreuken delen hem in blokken; per blok verspringen de plooien.
    Elke plooi is rond belicht (licht links, donker rechts, met een randje terugkaatsend licht). li = 1: zonkant, 0: schaduwkant. c = zes tinten; kleed = (sneeuw, sneeuw in de schaduw) voor rots"""
    r = np.random.default_rng(seed); C = np.array(c); w, h = x1 - x0, yf - yt; j = lambda q: r.uniform(-q, q); pu = r.uniform(.30, .66)
    P = lambda u, v: (x0 + u * w + helt * h * (1 - v), yt + v * h)
    kop = [P(j(.03), .19 + j(.06)), P(.07 + j(.03), .11 + j(.03)), P(pu * .55, .06 + j(.03)), P(pu, 0), P(pu + .16, .025 + j(.02)), P(.86, .09 + j(.04)), P(.97, .15 + j(.04)), P(1, .25 + j(.05))]
    if kleed: kop = [P(j(.03), .24 + j(.08)), P(.10, .15 + j(.04)), P(max(pu - .24, .14), .10 + j(.03)), P(pu - .08, .02), P(pu, 0), P(pu + .10, .05), P(pu + .18, .13 + j(.03)), P(.90, .17 + j(.05)), P(1, .34 + j(.08))]      # rots: een punt met een schouder
    re = [P(1 + j(.05), .42), P(1 + j(.05), .60), P(1 + j(.05), .80), P(1.02, 1)]; ln = [P(-.02, 1), P(j(.05), .80), P(j(.05), .60), P(j(.05), .40)]
    m = vlak(kop + re + ln) & (yy >= 0) & (yy <= yf); q = np.roll(np.roll(m, 1, 1), 1, 0) & ~m & al; q2 = np.roll(m, 2, 1) & ~m & al if w > 9 else q; q |= q2; b[q] = np.where(b[q] == C[5], C[5], np.where(np.isin(b[q], C[:3]), C[3], C[4]))
    v = (yy - yt) / max(h, 1); u = (xx - x0 - helt * h * (1 - v)) / w
    # dwarsbreuken: hangen in het midden iets door, zoals om een ronde zuil
    nb = max(0, int(round(h / (17 if kleed else (17 if li else 21)) + j(.4)))) if h > 13 else 0; vb = np.sort((np.arange(nb) + 1 + r.uniform(-.24, .24, nb)) / (nb + 1)); dl = np.zeros((H, W), int); br = np.zeros((H, W), bool); vs0, vs1 = np.full((H, W), -.12), np.full((H, W), 1.12)
    for i, q0 in enumerate(vb):
        yl = yt + q0 * h + w * (.03 if kleed else .13) * (1 - (2 * u - 1) ** 2) + ((.26 + j(.16)) * (1 if x0 < 110 else -1) if kleed else j(.24)) * w * (u - .5) + .8 * np.sin(u * 5 + seed + i * 2); k = yy >= np.round(yl); dl = np.where(k, i + 1, dl); vs0 = np.where(k, (yl - yt) / h, vs0); vs1 = np.where(~k & (vs1 > 1.1), (yl - yt) / h, vs1)
        a0, a1 = ((-.1, r.uniform(.40, .80)) if r.random() < .5 else (r.uniform(.25, .55), 1.1)) if kleed or not li else (-.1, r.uniform(.55, 1.1)) if r.random() < .5 else (r.uniform(-.1, .4), 1.1); br |= (yy == np.round(yl)) & (u > a0) & (u < a1)
    hs = np.clip((v - vs0) / np.maximum(vs1 - vs0, .05), 0, 1)
    # staande plooien, per blok op een andere plek; de naden slingeren
    n = max(1, int(round(w / (8.5 if kleed else 7.5)))); pl, best = np.zeros((H, W)), np.zeros((H, W), int)
    for i in range(nb + 1):
        g = (np.arange(1, n) + r.uniform(-.22, .22, n - 1)) / n; B = [np.full((H, W), -.04)] + [q0 + .055 * np.sin(yy * r.uniform(.16, .30) + r.uniform(0, 6)) + .02 * np.sin(yy * .7 + k) for k, q0 in enumerate(g)] + [np.full((H, W), 1.04)]
        for k in range(n): q = (dl == i) & (u >= B[k]) & (u < B[k + 1]); pl = np.where(q, (u - B[k]) / np.maximum(B[k + 1] - B[k], .01), pl); best = np.where(q, k, best)
    gx = 2 * u - 1; l_ = .66 - .86 * pl ** 1.4 - .42 * hs ** 2.8 - gx * .20 - np.clip(v - .74, 0, 1) * .8 + .06 * np.sin(yy * .37 + seed + pl * 2)           # rond van links naar rechts en van boven naar onder: de grens loopt altijd krom
    grens = (.56, .16, -.16, -.52) if li else (.62, .20, -.22, -.9); eerste = 0 if li else 2; k_ = [c[min(eerste + q, 5)] for q in range(5)]
    tel = np.zeros((H, W), int); tel[m] = sum((l_ < q).astype(int) for q in grens)[m]
    for _ in range(3):                                                      # losse plekjes gaan op in de tint die er het meest omheen ligt
        for q in range(5):
            k = m & (tel == q); los = k & ~heel(k, 12)
            if los.any(): bu = np.stack([sum((np.roll(m & (tel == g_) & ~los, s_, (0, 1))).astype(int) for s_ in ((0, 1), (0, -1), (1, 0), (-1, 0))) for g_ in range(5)]); tel = np.where(los & (bu.max(0) > 0), bu.argmax(0), tel)
    b[m] = np.array(k_)[tel][m]
    if n > 1 and not li: q = m & (pl > .80) & (pl < .97) & (hs > .16) & (hs < .80) & (tel >= 2) & (w > 9); q = heel(q, 6); b[q] = k_[1]                  # terugkaatsend licht langs de rand van een plooi
    q = br & m; b[q] = np.where(u < .55, C[4], C[4 if li else 5])[q]; q = np.roll(br, 1, 0) & m & ~br & (u > .08) & (u < .80); b[q] = C[0 if li and not kleed else 1 if li else 2]
    bo = np.array([np.nonzero(m[:, x])[0].min() if m[:, x].any() else 99 for x in range(W)])[None]; links = u < pu + .10 * np.sin(yy); dk = 1 + (w > 8) + (w > 13) * (np.sin(xx * .8 + seed) > 0); kap = m & (yy < bo + dk) & (v < .4)
    if kleed:                                                                 # sneeuw op de kop met ongelijke tanden, en een richel sneeuw op een enkele breuk
        kap = m & (yy < bo + (1.6 + w * .10) * np.where(links, 1, .6) + (1 + w * .07) * np.sin(xx * .9 + seed) * np.sin(xx * .37 + seed)) & (v < .5); q = np.roll(kap, 1, 0) & m & ~kap; b[q] = np.where(links, C[3], C[5])[q]
        s_ = br & m & (dl == 1 + seed % 2) & (u > .05) & (u < .80 + .1 * np.sin(seed)); q = (np.roll(s_, -1, 0) | np.roll(s_, -2, 0) & (np.sin(xx * .9 + seed) > -.5) & (w > 11)) & m & ~s_; b[q] = np.where(links, kleed[0], kleed[1])[q]
    kl_ = kleed or (C[0], C[1]); b[kap] = np.where(links, kl_[0], kl_[1])[kap]
    q = m & ~np.roll(m, -1, 1) & (v > .10) & ~kap; b[q] = C[4 if li else 5]; al |= m


def stofvrij(b, plek, kleuren, klein=5):
    """stipjes kleiner dan `klein` in een wand gaan op in de kleur die er het meest omheen ligt"""
    ks = list(kleuren)
    for _ in range(3):
        los = np.zeros((H, W), bool)
        for c in ks: k = plek & (b == c); los |= k & ~heel(k, klein)
        bu = np.stack([sum(((np.roll(b, s_, (0, 1)) == c) & np.roll(plek & ~los, s_, (0, 1))).astype(int) for s_ in ((0, 1), (0, -1), (1, 0), (-1, 0))) for c in ks]); q = los & (bu.max(0) > 0); b[q] = np.array(ks)[bu.argmax(0)][q]


def gletsjer():
    s = start('gletsjer', [(0, (86, 160, 226), (92, 66, 150), (10, 14, 52)), (26, (164, 212, 244), (232, 130, 144), (30, 44, 104)), (47, (232, 246, 252), (255, 212, 160), (88, 112, 176)),
                           (48, (150, 222, 230), (240, 166, 150), (70, 104, 168)), (66, (92, 200, 216), (186, 118, 156), (44, 82, 148)), (111, (30, 134, 178), (84, 62, 130), (14, 36, 92))], [(150, 176, 214), (124, 84, 142), (36, 48, 104)])
    ij = s.k([(250, 255, 255), (206, 238, 250), (146, 208, 242), (92, 162, 222), (54, 112, 186), (34, 68, 132)], [(255, 240, 214), (252, 204, 188), (216, 154, 180), (156, 106, 170), (104, 70, 146), (64, 42, 108)], [(178, 204, 244), (124, 158, 218), (86, 118, 188), (58, 84, 156), (36, 56, 122), (20, 32, 84)])
    IJ = list(range(ij, ij + 6)); b = s.img
    voet = lambda x: np.interp(x, [-30, 0, 40, 84, 126, 170, 215, 256, 286], [51, 52, 54, 57.5, 62, 58, 54.5, 52, 51]); kam = lambda x: np.interp(x, [-30, 0, 30, 60, 90, 112, 128, 146, 170, 200, 230, 256], [32, 29, 25, 20, 12, 5, 2, 7, 15, 22, 27, 29])
    sn = s.k([(244, 249, 255), (220, 232, 248), (186, 204, 234)], [(255, 226, 206), (240, 190, 194), (196, 146, 184)], [(160, 182, 230), (122, 144, 202), (84, 104, 166)])
    gr = s.k([(96, 164, 146), (48, 114, 112), (24, 66, 82), (62, 38, 58)], [(176, 124, 124), (110, 80, 104), (62, 46, 82), (52, 26, 54)], [(54, 98, 132), (32, 64, 102), (16, 34, 70), (14, 16, 44)]); SP = [sn, sn + 2, gr, gr + 1, gr + 2, gr + 3]
    ro = s.k([(206, 202, 226), (172, 168, 204), (134, 130, 174), (98, 94, 140), (62, 58, 100)], [(248, 198, 190), (214, 156, 168), (170, 116, 148), (118, 76, 122), (72, 44, 92)], [(122, 134, 190), (96, 106, 164), (74, 80, 138), (50, 56, 110), (28, 32, 78)])
    KX = np.arange(W); al = np.zeros((H, W), bool); VO, KA = voet(KX)[None], kam(KX)[None]
    achter = (yy >= np.round(VO - (VO - KA) * (.66 + .05 * np.sin(KX * .21) + .035 * np.sin(KX * .57)))) & (yy < VO); b[achter] = np.where(xx < 126, IJ[2], IJ[4])[achter]; b[achter & ~np.roll(achter, 1, 0)] = IJ[0]; b[achter & ~np.roll(achter, 2, 0) & (xx < 126)] = IJ[1]; al |= achter
    def rij(xs, li, laag, seed):
        """xs = grenzen van de torens, van ver naar dichtbij; laag = hoogte (1 = tot de kam)"""
        r = np.random.default_rng(seed)
        for i, (p, q) in enumerate(zip(xs, xs[1:])):
            x0, x1 = min(p, q), max(p, q); mx = (x0 + x1) / 2; yf = voet(mx); serac(b, x0 - .8, x1 + .8, yf - (yf - kam(mx)) * laag[i % len(laag)], yf, li, IJ, seed * 50 + i, al, r.uniform(-.05, .05))
    rij([259, 246, 234, 218, 206, 189, 174, 153, 142, 125], 0, (.90, 1.08, .84, 1.04, .86, 1.10, .84, .90, 1.02), 3)
    rij([-4, 12, 23, 40, 52, 71, 86, 103, 126], 1, (.92, .80, 1.12, .82, .96, .80, .92, 1.02), 5)
    for x0, x1, h, li in ((203, 217, .52, 0), (143, 160, .56, 0), (44, 58, .54, 1)):
        mx = (x0 + x1) / 2; yf = voet(mx) + 1.5; serac(b, x0, x1, yf - (voet(mx) - kam(mx)) * h, yf, li, IJ, int(x0) + 900, al, .02)
    stofvrij(b, al.copy(), IJ)
    # poort naar de grot: een gladgesmolten ijsboog met een diepe, donkere gang
    PX, PY = 86, 58; bo = lambda a_, h_, dx=0.: vlak(boog([(PX - a_ + dx, PY), (PX - a_ + dx, PY - h_ * .55), (PX - a_ * .62 + dx, PY - h_ * .92), (PX + dx, PY - h_), (PX + a_ * .62 + dx, PY - h_ * .92), (PX + a_ + dx, PY - h_ * .55), (PX + a_ + dx, PY)], 6)) & (yy <= PY)
    ring, gat = bo(11, 21), bo(6.4, 14.6, .5); u, v = dx_(PX) / 11, (PY - yy) / 21.; q = np.roll(ring, 2, 1) & ~ring & (yy <= PY); b[q] = IJ[4]; li = -u * .75 + (v - .55) * .9
    b[ring] = np.array(IJ)[np.where(li > .52, 0, np.where(li > .05, 1, np.where(li > -.45, 2, 3)))][ring]; dg = bo(7.6, 16.2, .2) & ~gat; b[dg] = np.where(u > 0, IJ[2], IJ[4])[dg]; b[gat] = IJ[5]; dk = bo(4.6, 11.6, 1.2) & gat; b[dk] = gr + 3
    # spiegelbeeld: twee rustige vlakken met een golvende rand, onderin losse liggende golven
    sp = s.k([(132, 216, 230), (84, 180, 212), (58, 150, 196)], [(240, 172, 164), (182, 114, 156), (134, 84, 146)], [(84, 122, 186), (56, 88, 154), (38, 62, 126)]); vt = VO.round().astype(int)
    water = yy >= vt; d = yy - vt; gx = xx + np.round(1.5 * np.sin(d * .55 + .6)).astype(int); LEN = (VO - KA)[0][gx % W] * .74 + 2 * np.sin(gx * .5) * (d > 9); m = water & (d < LEN)
    los = d > LEN * .62; m &= ~los | ((d + np.round(np.sin(xx * .09 + 1) * 2).astype(int)) % 5 < 3); b[m] = sp + 2
    for x0, x1, k in ((98, 109, 0), (113, 125, 0), (129, 133, 1), (152, 160, 1), (180, 185, 1), (206, 211, 1), (231, 236, 1)): q = m & (gx >= x0) & (gx < x1) & (d < LEN * (.8 if k else .92)); b[q] = sp + k
    q = m & (gx < 126) & (b == sp + 2); b[q] = sp + 1
    b[(yy == vt)] = IJ[4]
    # besneeuwde oever: loopt van de poort links om het meer heen naar voren
    def oever(pts, dik=3):
        m = vlak(pts); vr = np.zeros((H, W), bool)
        for k in range(1, dik + 1): vr |= np.pad(m, ((k, 0), (0, 0)))[:H]
        w = np.pad(m | vr, ((1, 0), (0, 0)))[:H] | np.roll(m | vr, 1, 1) & (xx > 0); b[w & ~m & ~vr & (yy > 56) & np.isin(b, (L, sp, sp + 1, sp + 2))] = sp + 2; b[vr & ~m] = IJ[3]; q = vr & ~m & np.pad(m, ((1, 0), (0, 0)))[:H]; b[q] = IJ[2]; b[m] = sn; return m
    lk = oever([(-1, 52)] + boog([(0, 52), (30, 54), (80, 58), (97, 60), (102, 62.5), (95, 65), (80, 65.5), (66, 68), (50, 74), (40, 82), (37, 91), (42, 100), (54, 114)], 8) + [(-1, 114)])
    rk = oever([(256, 52), (220, 53.6)] + boog([(220, 54.5), (233, 57.5), (243, 63), (246, 70), (240, 78), (229, 84), (221, 91), (206, 97), (198, 104), (195, 114)], 8) + [(256, 114)])
    pad_ = vlak(boog([(80, 58.6), (74, 61), (58, 63.4), (40, 67), (24, 74), (12, 84), (6, 98), (6, 112)], 8) + boog([(34, 112), (28, 100), (28, 90), (36, 79), (50, 71), (68, 65.4), (84, 62.6), (93, 58.6)], 8)) & lk; b[pad_] = sn + 1; q = pad_ & ~np.roll(pad_, 1, 0); b[q] = sn + 2
    v_ = (lk | rk) & (yy == vt); b[v_] = sn + 2; v_ = (lk | rk) & (yy == vt + 1) & (np.sin(xx * .3) > -.4); b[v_] = sn + 1; b[(lk | rk) & (yy == vt)] = sn + 2
    land = (lk | rk) & (b == sn)
    for x, y, w in ((52, 60, 9), (62, 62, 5), (16, 99, 9), (25, 103, 6), (240, 92, 11), (246, 97, 6)): ribbel(b, x, y, w, sn, sn + 1, land)      # lage sneeuwribbels in groepjes
    # sparren, keien en ijskristallen van de kaart
    spar(b, 9, 68, 34, SP, sn + 2, 1); spar(b, 25, 63, 21, SP, sn + 2, 2); spar(b, 246, 60, 20, SP, sn + 2, 3); spar(b, 234, 61, 15, SP, sn + 2, 5); spar(b, 251, 73, 27, SP, sn + 2, 4)
    # zwerfkeien die de gletsjer heeft meegesleept: laag en scheef, met de krassen van het ijs
    rots(b, 28, 78, 9, 11, ro, sn + 2, (1.0, .92, 1, 1, 1.02, .86, 1.0, 1.04)); rots(b, 14, 82, 4.6, 7, ro, sn + 2, (.9, 1, 1, 1, .95, 1.05, 1.02, .85))
    rots(b, 229, 103, 10, 12, ro, sn + 2, (1.02, 1, 1, 1, .98, 1.06, .9, .88)); rots(b, 212, 107, 4.4, 5, ro, sn + 2, (1, 1, 1, 1, 1, .9, 1, 1.05))
    for x, y, w, h in ((100, 79, 9, 12), (111, 81, 5, 5)): rots(b, x, y, w, h, ro, sp + 2, (.92, 1, 1, 1, 1, .90, 1.04, .96) if w > 5 else (1, 1, 1, 1, .95, .88, 1, 1.05), (), (sn, sn + 1) if w > 5 else None); q = (yy == y + 1) & (np.abs(dx_(x)) < w + 1); b[q] = sp
    gl = s.k([(214, 246, 250), (150, 224, 236), (104, 198, 220)], [(255, 208, 184), (226, 160, 168), (190, 122, 158)], [(146, 178, 230), (100, 134, 198), (66, 98, 164)]); s.kring(gl, 3, 32)
    for k, (x, y) in enumerate(((60, 74), (90, 73), (74, 95), (100, 88), (122, 86), (118, 99), (142, 93), (172, 92), (190, 90), (186, 103), (208, 87), (48, 88), (166, 104))):      # golfjes in groepjes, vooraan groter
        n = 1 + (y > 84)
        for a, d_, w in ((0, 0, 2 + 2 * n), (3 + n, 2, 1 + n), (-3 - n, 3, 1 + n)):
            X = np.arange(x + a - w, x + a + w + 1) % W; q = np.isin(b[y + d_, X], (L, sp, sp + 1, sp + 2)); b[y + d_, X[q]] = gl + (k + d_) % 3
    VS = (sn, sn + 1, ij + 2, ij + 3, ij + 4)
    for x, y, a, k in ((66, 82, 9, 3), (82, 90, 6, 2), (55, 95, 6, 2), (150, 102, 12, 4), (180, 97, 6, 2)): schots(b, x, y, a, k, VS, x + 1, sp + 2)
    pf = s.k([(230, 239, 250)], [(246, 206, 200)], [(140, 162, 216)])
    for p_, sd in ((FOE, 5), (ME, 8)):
        m, al = plaat(b, p_, (sn, pf, sn + 1), (ij + 1, ij + 2, ij + 3, ij + 4), sp + 2, sd, 8 if p_ is FOE else 7, .05, None, (128, 148, 163, 189, 209, 222) if p_ is FOE else (20, 44, 90, 110))
        for dx, dy, w in ((-40, -1, 9), (-30, 3, 6), (18, -7, 8), (26, -4, 5), (30, 6, 10), (42, 2, 6), (-8, 8, 7)) if p_ is FOE else ((-44, -3, 8), (-31, -9, 9), (-20, -3, 6), (-6, -11, 9), (8, -5, 7), (22, -11, 8), (33, -5, 9), (46, -4, 6)): ribbel(b, p_[0] + dx, p_[1] + dy, w, sn, sn + 1, m & (b == pf))
    # smeltwater dat uit een spleet in het front loopt, en een ijsschots die op en neer deint
    def stand(k):
        i = b.copy(); X0, Y0, Y1 = 108, 33, 62
        for y in range(Y0, Y1):                                             # brede strengen die naar beneden schuiven
            w = 2 + (y > 44); c_ = X0 + int(round(.7 * np.sin(y * .16)))
            for q in range(-w, w + 1):
                f = (y - 2 * k + (q * 5 + 40) % 12) % 12; i[y, c_ + q] = ij + 3 if q == w else ij + 2 if q == -w else sn if f < 5 else ij + 1 if f < 8 else ij + 2
        i[Y0 - 1, X0 - 2:X0 + 3] = i[Y0 - 2, X0 - 1:X0 + 2] = ij + 5; i[Y0 - 3, X0 - 1:X0 + 1] = i[Y0 - 4, X0] = ij + 4; i[Y0, [X0 - 2, X0 + 2]] = ij + 4
        for j, (dx, r_) in enumerate(((-4, 1.6), (0, 2.2), (4, 1.6))): i[(np.hypot(dx_(X0 + dx), (yy - Y1 - .5) * 1.5) < r_ + .5 * np.sin(k * np.pi / 3 + j * 2)) & (yy <= Y1 + 1)] = sn
        for j in range(2): e = (k / 6 + j / 2) % 1; q = np.abs(np.hypot(dx_(X0) / (4 + 8 * e), (yy - Y1 - 1) / (1.2 + 2.6 * e)) - 1) < .16; q &= (yy > Y1 + 1) & np.isin(b, (L, sp, sp + 1, sp + 2)) ; i[q] = sp if e < .7 else sp + 1
        dy = int(round(1.0 * np.sin(k * np.pi / 3))); schots(i, 111, 86 + dy, 9, 3, VS, 9, None)
        q = (ell(111, 89.6, 11.5 + (k % 6 in (3, 4, 5)), 4.4) < 1) & (ell(111, 89.0, 10.4 + (k % 6 in (3, 4, 5)), 4.0) >= 1) & (yy > 88) & np.isin(i, (L, sp, sp + 1, sp + 2, *range(gl, gl + 3))); i[q] = sp
        return i
    b2 = [stand(k) for k in range(6)]; s.img = b = b2[0]
    s.film((96, 32, 32, 40), [np.where(yy < 72, q, b) for q in b2], 9); s.film((96, 80, 32, 16), [np.where(yy >= 80, q, b) for q in b2], 24)
    hemel(s, None, (216, 23, 9), (30, 13, 6))
    n = s.anders[2]; rs = np.random.default_rng(8)
    for _ in range(46):
        x, y = int(rs.integers(1, 255)), int(rs.integers(1, 30))
        if (n[max(y - 2, 0):y + 3, np.arange(x - 2, x + 3) % W] == L).all(): n[y, x] = sn if rs.random() < .5 else ij + 1
    s.paletten = [[3, 4, 7, 8, 9, 14, 15, 16, 17, 18, 19, 20, 21, 23], [1, 2, 3, 4, 5, 7, 15, 16, 19, 20, 21, 25, 26, 27], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 21], [3, 4, 5, 6, 7, 8, 11, 19, 20, 21, 22, 23, 24, 25]]      # gezocht: minste vervangen pixels
    return s


# ================================================================ 2. Meltwater Cave: een smeltwaterrivier onder de gletsjer
def gletsjergrot():
    K_ = lambda *c: s.k(list(c), list(c), list(c))
    s = start('gletsjergrot', [(y, c, c, c) for y, c in ((0, (20, 32, 92)), (48, (176, 240, 240)), (62, (110, 216, 228)), (84, (56, 176, 208)), (111, (28, 124, 178)))], [(104, 136, 196)] * 3); b = s.img
    nv = K_((14, 20, 62), (22, 38, 100), (32, 62, 142), (46, 96, 184), (74, 144, 216), (124, 194, 238), (188, 232, 249), (250, 255, 255)); CX = 128
    # gewelf: gladgespoelde ribben achter elkaar, van ver (licht) naar dichtbij (donker); elke rib is hol uitgesleten in schelpen
    r = np.random.default_rng(5); foot = 52 + np.maximum(np.abs(dx_(CX)) - 40, 0) * .14 + .8 * np.sin(xx * .11) + .5 * np.sin(xx * .29)
    b[yy < 60] = nv + 5
    ribben = [(40, 38, 0), (54, 43, 3), (69, 49, -3), (88, 56, 4), (106, 64, -3), (126, 76, 1), (150, 96, 0)]
    def afstand(k):
        a, h, ox = ribben[k]; X = dx_(CX + ox); th = np.arctan2(np.maximum(54. - yy, 0), X); w = 1 + .030 * np.sin(th * 3 + k * 2.1) + .022 * np.sin(th * 6 + k * 1.3) + .012 * np.sin(th * 11 + k * 3)
        rho = (np.abs(X / a) ** 2.5 + np.abs(np.maximum(54. - yy, -20) / h) ** 2.5) ** .4 / w; return (rho - 1) * (a * np.abs(np.cos(th)) + h * np.abs(np.sin(th))), th
    vlakken = np.full((H, W), -1)
    for k in range(6):
        d, th = afstand(k); d2, _ = afstand(k + 1); m = (d >= 0) & (yy < 82); q = np.clip(d / np.maximum(d - d2, 1), 0, 1.2); a, h, _ = ribben[k]
        # hol uitgesleten: de tint loopt met de rib mee (licht op de binnenrand, donker in de holte, weer iets lichter naar de volgende rib); lange golven in het ijs maken de banden breder en smaller
        s_ = np.where(np.cos(th) < 0, th, np.pi - th); gf = .30 * np.sin(s_ * 3.1 + k * 1.9 + .8 * np.where(np.cos(th) < 0, 0, 1)) + .16 * np.sin(s_ * 7.3 + k * 2.7 + 1.7 * np.where(np.cos(th) < 0, 0, 1)); gf = gf * np.clip(np.abs(np.cos(th)) * 3, .25, 1)
        li = np.where(q < .55, .75 - 2.3 * q, -.515 + 1.1 * (q - .55)) + gf * np.sin(np.clip(q, 0, 1) * np.pi) ** .6 + .18 * (np.sin(s_) - .5)
        t = np.where(li > .50, 1, np.where(li > .02, 2, np.where(li > -.42, 3, 4))); t = np.where(d < 1.15, 0, t)
        for c in range(4, 0, -1): g_ = m & (t == c); t = np.where(g_ & ~heel(g_, 22), c - 1 if c > 1 else 2, t)
        boven = (7, 6, 6, 5, 4, 4)[k]; b[m] = (nv + np.clip(boven - t, 0 if k > 2 else 1, 7))[m]
    WZ = yy >= foot
    # achterwand met de ijspoort waar het smeltwater uit komt
    d0, _ = afstand(0); aw = (d0 < 0) & ~WZ; b[aw] = nv + 5
    for y0, sl, x0, x1 in ((22, .10, 90, 112), (33, -.08, 86, 114), (43, .06, 90, 116), (24, -.12, 144, 164), (35, .08, 140, 170), (44, -.05, 142, 168)):
        yl = np.round(y0 + sl * (xx - x0) + 1.1 * np.sin(xx * .35 + y0)); q = aw & (xx >= x0) & (xx < x1); b[q & (yy == yl)] = nv + 6; b[q & (yy == yl + 1)] = nv + 4; b[q & (yy == yl + 2) & (np.sin(xx * .4 + y0) > .1)] = nv + 4
    def poort(a_, h_, v_=53): return vlak(boog([(CX - a_ * 1.06, v_), (CX - a_, v_ - h_ * .52), (CX - a_ * .66, v_ - h_ * .90), (CX, v_ - h_), (CX + a_ * .66, v_ - h_ * .92), (CX + a_, v_ - h_ * .52), (CX + a_ * 1.08, v_)], 6))
    ring, gat = poort(18, 38), poort(11, 31); u, v = dx_(CX) / 18, (53 - yy) / 38.; q = np.roll(ring, 2, 1) & ~ring & aw; b[q] = nv + 4; li = -u * .7 + (v - .5) * 1.0
    b[ring] = (nv + np.where(li > .70, 7, np.where(li > .02, 6, np.where(li > -.38, 5, 4))))[ring]; q = ring & ~np.roll(ring, -1, 1); b[q] = nv + 3; dg = poort(13, 33) & ~gat; b[dg] = np.where(u > .1, nv + 4, nv + 3)[dg]; b[gat] = nv + 1
    kap = ring & (v > .80 + .05 * np.sin(xx * 1.1) + .16 * u * u); b[kap] = nv + 7; q = kap & ~(np.roll(kap, -1, 0) & np.roll(kap, -2, 0)) | kap & (u > .42 - .12 * np.sin(xx * .9)); b[q] = nv + 6; q = np.roll(kap, 1, 0) & ring & ~kap; b[q] = nv + 4
    b[WZ] = L
    # besneeuwde oevers met een ijsrand; de rivier slingert van de poort naar voren
    sn = K_((236, 244, 254), (204, 220, 244), (156, 180, 226)); sch = nv + 4
    def oever(m, dik):
        vr = np.zeros((H, W), bool); D = np.round(np.interp(yy[:, 0], [50, 62, 80, 111], dik)).astype(int)
        for k in range(1, 9): vr |= np.pad(m & (D[:, None] >= k), ((k, 0), (0, 0)))[:H]
        vr &= ~m; q = np.pad(m | vr, ((1, 0), (0, 0)))[:H] & ~m & ~vr; b[q] = nv + 3
        X = np.arange(W); lp = np.zeros(W, int); u_ = (xx - 40) / 200.; hd = np.zeros((H, W), int)
        for y in range(H): lp = np.where(vr[y], lp + 1, 0); hd[y] = lp
        b[vr] = np.where(hd == 1, nv + 6, np.where(hd <= 2 + (np.sin(xx * .35) > 0), nv + 5, nv + 4))[vr]; b[m] = sn; return m
    lk = vlak([(0, 50), (112, 50)] + boog([(113, 54), (106, 57), (94, 61), (84, 66), (80, 73), (84, 81), (95, 90), (106, 99), (112, 112)], 8) + [(0, 112)]) & WZ
    rk = vlak([(144, 50), (255, 50), (255, 112)] + boog([(214, 112), (206, 105), (188, 99), (160, 93), (134, 86), (118, 78), (112, 70), (118, 63), (134, 58), (146, 54)], 8)) & WZ
    oever(lk, (1, 2, 4, 6)); oever(rk, (1, 2, 4, 6)); land = lk | rk
    b[land & np.roll(~WZ, 1, 0)] = sn + 2; b[land & np.roll(~WZ, 2, 0) & (np.sin(xx * .23) > -.5)] = sn + 1; b[land & np.roll(~WZ, 3, 0) & (np.sin(xx * .23 + 1) > .4)] = sn + 1
    pf = K_((222, 234, 250)); plek = land & (b == sn)
    for x, y, w in ((62, 78, 11), (70, 83, 6), (12, 95, 10), (22, 99, 6), (196, 93, 12), (208, 97, 7), (246, 74, 5)): ribbel(b, x, y, w, nv + 7, sn + 1, plek)
    ro = K_((178, 180, 214), (136, 138, 184), (100, 102, 152), (70, 72, 122), (42, 44, 88)); pa = K_((252, 240, 255), (222, 190, 250), (176, 138, 232), (122, 90, 194), (74, 52, 142)); PA = list(range(pa, pa + 5))
    def tros(x, y, delen, gl_=True):
        b[(ell(x + 5, y, max(abs(q[0]) for q in delen) + 11, 3.2) < 1) & land] = sn + 2
        if gl_: q = (ell(x - 3, y + .5, max(abs(q[0]) for q in delen) + 6, 3) < 1) & land; b[q & (b == sn)] = sn + 1
        for dx, dy, h, w, sc in delen: q = prisma(b, x + dx, y + dy, h, w, sc, PA); 
        for dx, dy, a_ in ((-8, 1.4, 4), (-1, 2.4, 5), (8, 1.6, 4)): q = (ell(x + dx, y + dy, a_, 2) < 1) & (yy >= y + dy - 1.6); b[q] = sn; b[q & ~np.roll(q, 1, 0)] = nv + 7
    tros(18, 80, ((-1, -2, 40, 5, .04), (-9, -1, 24, 4, -.16), (8, -1, 28, 4.2, .20), (2, 0, 15, 3.4, .06), (-5, 0, 10, 2.6, -.1)))
    tros(70, 63, ((0, -1, 17, 2.8, .05), (-4, 0, 10, 2, -.16), (5, 0, 11, 2.2, .2)), False)
    # rivierstenen: platte, gladgesleten schijven die op elkaar liggen
    for x, y, w, h, sr in ((43, 66, 9, 6, (1, 1, 1, 1, 1, .97, 1, .98)), (54, 69, 5, 4, (1,) * 8), (41, 61, 6, 5, (1, 1, 1, 1, .98, 1, 1.02, .96)), (235, 102, 11, 7, (1, 1, 1, 1, 1, .98, .97, .98)), (221, 106, 5, 4, (1,) * 8), (238, 96, 7, 6, (1, 1, 1, 1, 1, 1.02, .98, 1))): rots(b, x, y, w, h, ro, ro + 4 if (x, y) in ((41, 61), (238, 96)) else sn + 2, sr, (), None, True)
    # strijdplekken: aangevroren sneeuw op blauw ijs
    for p_, sd in ((FOE, 15), (ME, 18)):
        m, al = plaat(b, p_, (nv + 7, pf, sn + 1), (nv + 6, nv + 5, nv + 4, nv + 3), sn + 2, sd, 8 if p_ is FOE else 7, .06, None, (131, 152, 171, 186, 205, 221) if p_ is FOE else (24, 47, 86, 108))
        for dx, dy, w in ((-38, -2, 9), (-28, 2, 6), (14, -8, 8), (24, -5, 5), (32, 5, 10), (44, 1, 6), (-10, 8, 7)) if p_ is FOE else ((-44, -3, 8), (-31, -9, 9), (-20, -3, 6), (-6, -11, 9), (8, -5, 7), (22, -11, 8), (33, -5, 9), (46, -4, 6)): ribbel(b, p_[0] + dx, p_[1] + dy, w, nv + 7, sn + 1, m & (b == pf))
        if p_ is FOE: q = land & ~al & (xx > 105) & (xx < 146) & (yy > 58) & (yy < 90) & np.isin(b, (sn, sn + 1)); b[q] = sn + 2                       # smalle strook tussen de schol en het water: helemaal in de schaduw
    # golfjes op de rivier
    wt = (b == L) & WZ; gl = K_((226, 252, 252), (150, 230, 240), (92, 196, 222)); s.kring(gl, 3, 26)
    for k, (x, y) in enumerate(((112, 59), (98, 65), (92, 74), (104, 76), (108, 88), (124, 94), (118, 105), (140, 100), (158, 106), (176, 104), (196, 109), (136, 109))):
        n = 1 + (y > 84)
        for a_, d_, w in ((0, 0, 1 + 2 * n), (2 + n, 2, 1 + n), (-2 - n, 3, 1 + n)):
            if y + d_ < H: X = np.arange(x + a_ - w, x + a_ + w + 1) % W; q = wt[y + d_, X]; b[y + d_, X[q]] = gl + (k + d_) % 3
    # het vallende water en de ijsblokken die met de stroom mee drijven
    baan = np.array(boog([(125, 55), (110, 61), (100, 70), (106, 82), (120, 92), (140, 101), (166, 109), (196, 118), (216, 124)], 30)); ln = np.r_[0, np.cumsum(np.hypot(*np.diff(baan, axis=0).T) / (.5 + (baan[1:, 1] - 48) / 46))]; ln /= ln[-1]; st = np.random.default_rng(3).integers(0, 12, 40); VS = (sn, sn + 1, nv + 6, nv + 5, nv + 3); STRENG = ((-7.2, 2.0, 3), (7.4, 2.0, 17), (-2.4, 2.8, 11), (3.2, 2.5, 0))
    def stand(k):
        i = b.copy(); N = 8
        for j in range(4, -1, -1):
            f = (j + k / N) / 5; x, y = (np.interp(f, ln, baan[:, q]) for q in (0, 1)); a_ = 2.2 + 9.5 * f ** .8
            if y > 58:
                vorm = i.copy(); schots(vorm, x, y - 1, a_, 1 + a_ * .34, VS, 11 + (j == 2) * 0, None); q = (vorm != i) & wt; i[q] = vorm[q]
                q = (ell(x + .5, y + a_ * .30 + 1, a_ * 1.12, a_ * .34) < 1) & (yy > y) & np.isin(i, (L, *range(gl, gl + 3))) & (np.roll(np.isin(i, VS), 1, 0) | np.roll(np.isin(i, VS), 2, 0)) & wt; i[q] = gl + 2
        # strengen: elke streng is een ronde waterbaan (wit op de lichtkant, blauw rechts), met een donkere kloof ertussen waar je de rots ziet
        for c_, br, s0 in STRENG:
            for y in range(22 + (br < 3), 55):
                f = (y - 22) / 33; mx = CX + c_ * (1 + .10 * f) + .6 * np.sin(y * .17 + c_); w_ = br * (.80 + .30 * f)
                for X in range(int(round(mx - w_)), int(round(mx + w_)) + 1):
                    e = (X - mx) / w_; g_ = (y - 3 * k + s0 + int(2 * e)) % 24; to = 7 if e < -.25 else 6 if e < .45 else 5 if e < .85 else 4
                    if e < -.8: to = 6
                    if g_ < 5 and -.8 < e < .7: to = max(to - 1, 5)
                    if g_ in (12, 13, 14, 15) and .1 < e < .7: to = 7
                    i[y, X] = nv + to
        for j, (dx, r_) in enumerate(((-11, 2.0), (9.5, 2.2), (-6.5, 2.9), (4.5, 2.9), (-1, 3.3), (12.5, 1.6))):                 # schuimrand: bollen met een lichte kop en een blauwe onderkant
            r2 = r_ + .5 * np.sin(k * np.pi / 4 + j * 2.2); X_, Y_ = dx_(CX + dx) / r2, (yy - 54.6) / (r2 * .85); q = (np.hypot(X_, Y_) < 1) & (yy <= 57); i[q] = np.where(X_ * .5 + Y_ > .42, nv + 5, np.where(X_ * .6 + Y_ > -.15, nv + 6, nv + 7))[q]
        for X in range(CX - 13, CX + 16):                                    # voet van het schuim op het water
            y = 57 + ((X * 5 + k) % 7 < 3)
            if i[y, X] == L or i[y, X] in range(gl, gl + 3): i[y, X] = nv + 6
        return i
    B_ = [stand(k) for k in range(8)]; s.img = B_[0]
    s.film((112, 16, 32, 40), [np.where(yy < 56, q, B_[0]) for q in B_], 7); s.film((80, 56, 128, 56), [np.where(yy >= 56, q, B_[0]) for q in B_], 12)
    s.paletten = [[1, 2, 4, 5, 7, 8, 9, 10, 11, 18, 19, 20, 21, 22], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 23, 24, 25], [1, 2, 3, 4, 5, 8, 11, 12, 13, 18, 19, 20, 21, 22], [3, 4, 5, 7, 9, 10, 11, 13, 14, 15, 16, 17, 21, 22]]      # gezocht: minste vervangen pixels
    return s


# ================================================================ 3. Poncho Pass: een apacheta met wapperende vlaggen op de pas
def bergrug(b, px, py, x0, x1, voet, c, sn, seed, ribbe=.45, kap=.34, n=5, banden=True):
    """berg met een geknikte graat: links vlakken in het licht, rechts in de schaduw. Zijribben delen elke flank in driehoekige vlakken; sneeuw ligt op de top en in
    lange, schuine tongen langs de ribben. c = vijf tinten rots, sn = (licht, schaduw). Geeft het masker"""
    r = np.random.default_rng(seed); h = voet - py; j = lambda q: r.uniform(-q, q)
    def flank(xe, k):                                                      # trapsgewijze helling: steil stuk, richel, steil stuk
        o = [(px, py)]; f = 0
        for i in range(1, k + 1): f = i / k; g_ = f ** 1.12; X = px + (xe - px) * g_; o += [(X - (xe - px) / k * (.42 + j(.1)), py + h * (f - .5 / k + j(.02))), (X, py + h * (f - .22 / k + j(.03)))]
        o[-1] = (xe, voet); return o
    li, re = flank(x0, n), flank(x1, n); m = vlak(li + re[::-1]) & (yy >= 0) & (yy < voet); br = x1 - x0; xg = x0 + br * ribbe
    gr = [(px, py)] + [(px + (xg - px) * f + j(.05) * br, py + h * f) for f in (.16, .33, .52, .74)] + [(xg, voet)]; gx = np.interp(np.arange(H), [q[1] for q in gr], [q[0] for q in gr])[:, None]; X = xx.astype(float)
    if x1 > W: X = np.where(xx < x1 - W + 1, xx + W, xx)
    if x0 < 0: X = np.where(xx > W + x0 - 1, xx - W, X)
    v = (yy - py) / h; licht = X < np.round(gx); t = np.where(licht, 1, 3)
    gl = np.interp(np.arange(H), [q[1] for q in li], [q[0] for q in li])[:, None]; gr_ = np.interp(np.arange(H), [q[1] for q in re], [q[0] for q in re])[:, None]
    for k in range(n):                                                     # driehoekige vlakken: links een schaduwzijde, rechts een lichtzijde van een zijrib
        f0 = .10 + .80 * k / n + j(.05); y0 = py + h * f0; L_ = h * r.uniform(.30, .46); w_ = r.uniform(.30, .52)
        a = gl + (gx - gl) * (.25 + .55 * ((k * .618) % 1)); s_ = (yy - y0) / L_; q = licht & (s_ > 0) & (s_ < 1.0 + .12 * np.sin(X * .5)) & (X > a - (gx - gl) * .02 * s_) & (X < a + (gx - gl) * w_ * np.clip(s_, 0, 1)); t = np.where(q, 2, t)
        a = gx + (gr_ - gx) * (.15 + .6 * ((k * .618 + .3) % 1)); q = ~licht & (s_ > .05) & (s_ < 1.0 + .12 * np.sin(X * .5 + 1)) & (X > a) & (X < a + (gr_ - gx) * w_ * .8 * np.clip(s_, 0, 1)); t = np.where(q, 2, t)
    t = np.where(~licht & (X > gr_ - (gr_ - gx) * .16 - 1) & (v > .1), 4, t); b[m] = np.array(c)[t][m]
    q = m & (X == np.round(gx)) & (v > .05); b[q] = c[0]
    # sneeuw: kap met lange tanden, en tongen langs de linkerkant van elke richel
    kan = kap + .13 * np.sin(X * .55 + seed) * np.sin(X * .23 + 1) + .10 * np.abs(((X - px) * .11 + .5) % 1 - .5) * 2; k_ = m & (v < kan); b[k_] = np.where(licht, sn[0], sn[1])[k_]; q = np.roll(k_, 1, 0) & m & ~k_ & (yy > 0); b[q] = np.where(licht, c[3], c[4])[q]
    for i, (pt, zij) in enumerate(((li, 1), (re, 0)) if banden else ()):
        for (xa, ya), (xb, yb) in zip(pt[1::2], pt[2::2]):                     # sneeuw op de richels van het silhouet
            dx = (1 if zij else -1); q = vlak([(xa, ya - 1), (xb, yb), (xb + dx * br * .10, yb + 1.5), (xa + dx * br * .05, ya + 2)]) & m; b[q] = sn[0] if zij else sn[1]
    for k in range(n + 1) if banden else ():                                 # schuine sneeuwbanden midden op de flanken
        y0 = py + h * (kap + .06 + (.88 - kap) * (k + .5) / (n + 1)); zij = k % 2 == 0; a, e = (gl, gx) if zij else (gx, gr_); f0 = r.uniform(.12, .40); f1 = f0 + r.uniform(.22, .42); u = (X - a) / np.maximum(e - a, 1)
        yl = y0 + (1 if zij else -1) * (u - .5) * -h * .10 + .8 * np.sin(X * .45 + k); dk = (h * .035 + .6) * np.sqrt(np.clip(1 - ((u - (f0 + f1) / 2) / ((f1 - f0) / 2)) ** 2, 0, 1)); q = m & ((licht) == zij) & (yy >= yl - dk) & (yy < yl + dk * .5); b[q] = sn[0] if zij else sn[1]
        q2 = np.roll(q, 1, 0) & m & ~q & ~k_; b[q2] = c[3] if zij else c[4]
    return m


ZAAD = 1086
def hogepas():
    s = start('hogepas', [(0, (108, 146, 196), (70, 52, 122), (8, 14, 46)), (24, (164, 194, 224), (206, 108, 126), (22, 38, 86)), (47, (222, 234, 244), (255, 198, 142), (64, 86, 142)),
                          (48, (231, 236, 252), (247, 204, 197), (138, 156, 213)), (111, (231, 236, 252), (247, 204, 197), (138, 156, 213))], [(170, 186, 222), (168, 118, 164), (66, 80, 142)]); b = s.img
    sn = s.k([(252, 254, 255), (222, 231, 248), (182, 198, 232)], [(255, 232, 212), (238, 184, 188), (190, 138, 182)], [(184, 202, 240), (134, 154, 210), (92, 110, 172)])
    ro = s.k([(196, 190, 216), (150, 146, 184), (112, 108, 152), (78, 74, 120), (50, 46, 86)], [(246, 186, 170), (202, 132, 148), (150, 96, 132), (102, 62, 112), (64, 36, 82)], [(108, 120, 178), (80, 92, 150), (58, 68, 126), (38, 46, 100), (20, 26, 68)]); RO = [ro + k for k in range(5)]
    vb = s.k([(206, 218, 238), (176, 192, 222), (146, 164, 204)], [(250, 190, 164), (222, 150, 156), (178, 114, 150)], [(82, 102, 160), (62, 80, 138), (46, 62, 118)])
    # verre toppen in de kou, achter de pas
    for q in ((74, 30, 40, 110, 52, 3), (144, 27, 104, 180, 52, 5), (110, 35, 84, 138, 52, 4)): bergrug(b, *q[:5], [vb, vb, vb + 1, vb + 2, vb + 2], (sn + 1, vb), q[5], .44, .42, 2, False)
    # rotswanden aan weerszijden van de pas: gebroken naalden, van ver naar dichtbij
    al = np.zeros((H, W), bool); R6 = [ro, ro + 1, ro + 2, ro + 3, ro + 4, ro + 4]
    for i, (x0, x1, yt, yf, li) in enumerate(((140, 152, 36, 52, 1), (148, 163, 27, 53, 0), (160, 176, 14, 54, 1), (190, 207, 3, 55, 0), (172, 193, 8, 55, 1), (222, 243, -9, 57, 0), (203, 226, -4, 57, 1), (240, 262, -14, 60, 0),
                                             (80, 91, 40, 53, 0), (69, 83, 31, 54, 1), (57, 72, 22, 55, 0), (40, 60, 11, 56, 1), (24, 43, 3, 57, 0), (4, 28, -8, 58, 1), (-8, 8, -12, 60, 0),
                                             (164, 178, 36, 57, 1), (192, 208, 30, 58, 0), (228, 246, 24, 61, 0), (12, 28, 28, 61, 1), (45, 58, 36, 58, 0))):
        serac(b, x0, x1, yt, yf, li, R6, ZAAD + i * 7, al, .03 * (1 if x0 < 110 else -1), (sn, sn + 1))
    stofvrij(b, al.copy(), RO + [sn, sn + 1])
    KX = np.arange(W); wand = al.copy(); voetl = np.array([np.nonzero(wand[:, x])[0].max() if wand[:, x].any() else 51 for x in range(W)]); lijn_ = np.convolve(np.pad(voetl, 4, 'wrap'), np.ones(9) / 9, 'valid') - .6 + 1.0 * np.sin(KX * .33) + .7 * np.sin(KX * .71)
    grond = yy >= np.round(lijn_); b[grond] = L; b[grond & ~np.roll(grond, 1, 0)] = sn; sd_ = grond & np.roll(~grond, 2, 0) & ~np.roll(~grond, 1, 0) & ((xx < 100) | (xx > 138)); b[sd_] = sn + 2; q = grond & np.roll(~grond, 3, 0) & (b == L) & (np.sin(xx * .19) > -.3) & ((xx < 98) | (xx > 140)); b[q] = sn + 2
    c = b[40:48, 88:96]; c[c == ro + 4] = ro + 3                               # deze tegel deelt zijn kleuren met een spar
    # pad: uitgesleten in de sneeuw, van vooraan naar de apacheta en verder over de pas
    pd = s.k([(208, 206, 236), (184, 180, 220)], [(214, 150, 176), (186, 122, 164)], [(98, 108, 174), (78, 88, 154)])
    pad_ = vlak(boog([(99, 53), (92, 58), (86, 64), (86, 72), (94, 81), (102, 91), (104, 101), (100, 113)], 8) + boog([(142, 113), (140, 100), (130, 90), (116, 80), (106, 71), (103, 64), (106, 58), (111, 53)], 8)) & grond
    b[pad_] = pd; q = pad_ & ~np.roll(pad_, 1, 1); b[q] = pd + 1; q = pad_ & ~np.roll(pad_, 2, 1) & ~q & (yy > 72); b[q] = pd + 1; q = np.roll(pad_, 1, 1) & ~pad_ & grond; b[q] = sn; q = np.roll(pad_, -1, 1) & ~pad_ & grond; b[q] = sn
    for x, y, w in ((114, 91, 8), (120, 96, 5)): ribbel(b, x, y, w, sn + 1, pd + 1, pad_ & (b == pd))
    # apacheta: een kegel van gestapelde stenen met een paal, touwen en vlaggen
    ap = s.k([(234, 224, 228), (204, 190, 206)], [(252, 206, 178), (222, 158, 160)], [(164, 172, 216), (122, 130, 184)]); AP = [sn, ap, ap + 1, ro + 1, ro + 3]; hk = s.k([(74, 44, 60), (142, 92, 84)], [(74, 34, 60), (160, 84, 82)], [(74, 68, 122), (136, 134, 184)])
    AX, AY = 123, 55; b[(ell(AX + 13, AY - .5, 27, 4.2) < 1) & grond] = sn + 2
    b[(np.abs(xx - AX) <= 1) & (yy >= 3) & (yy < 30)] = hk; b[(xx == AX - 1) & (yy >= 3) & (yy < 16)] = hk + 1
    for j, (n, dy, w, h, st_) in enumerate(((1, -25, 4.4, 8, 0), (2, -19, 5.0, 8.6, 9), (3, -12.6, 5.2, 9, 8.8), (3, -6.2, 7.0, 9.6, 12.2), (4, 0, 6.9, 10, 11.6))):
        rr = np.random.default_rng(j + 3)
        for i in sorted(range(n), key=lambda q: -abs(q - (n - 1) / 2)):
            x = AX + (i - (n - 1) / 2) * st_ + rr.uniform(-.8, .8); w_ = w * rr.uniform(.94, 1.10); y = AY + dy + rr.uniform(-.5, .5) + (abs(i - (n - 1) / 2) < 1) * .8; h_ = h * rr.uniform(.92, 1.08)
            dx, dyy = dx_(x) / w_, (yy - y + h_ * .5) / (h_ * .55); d = (np.abs(dx) ** 2.7 + np.abs(dyy) ** 2.7) ** (1 / 2.7) / (1 + .05 * np.sin(np.arctan2(dyy, dx) * 3 + i * 2 + j)); m = d < 1; k = d ** 1.4 / np.maximum(np.hypot(dx, dyy), .01); nx, ny = dx * k, dyy * k; e = np.hypot(nx, ny).clip(0, .999)
            om = (np.hypot(dx * w_ / (w_ + 1), dyy * h_ / (h_ + 1.6)) < 1.02) & ~m & np.isin(b, AP); b[om] = AP[4]; tint(b, m, nx * -.52 + ny * -.62 + np.sqrt(1 - e * e) * .58, AP, (.86, .40, -.06, -.50)); q = m & (~np.roll(m, -1, 0) | ~np.roll(m, -1, 1) & (dyy > -.3)); b[q] = AP[4]
    vlg = s.k([(244, 96, 92), (182, 50, 82), (255, 214, 104), (214, 148, 62), (112, 220, 190), (50, 146, 150), (104, 172, 246), (56, 104, 196)], [(255, 104, 84), (176, 42, 72), (255, 206, 96), (214, 122, 62), (176, 194, 160), (112, 110, 132), (156, 136, 200), (96, 70, 156)], [(176, 84, 126), (104, 42, 92), (190, 172, 142), (128, 104, 110), (84, 152, 174), (40, 88, 128), (82, 118, 200), (44, 66, 146)])
    touwen = [[(AX, 5), (103, 11), (82, 9.5), (62, 3), (52, -3)], [(AX, 5), (143, 11.5), (166, 11), (188, 4), (198, -2)], [(AX - 1, 6), (112, 30), (97, 54)], [(AX + 1, 6), (134, 30), (149, 53)]]
    def vlag(i, x0, y0, x1, y1, kl, k, fase, ho=8):
        """een doekje aan het touw: de wind loopt er als een golf doorheen, naar onderen steeds sterker. Bovenrand vast aan (x0, y0)-(x1, y1)"""
        br = x1 - x0; g = 2 * np.pi * k / 6 + fase; P = lambda u, v: (x0 + u * br + v * 2.2 + 1.3 * v * np.sin(g - v * 2.2), y0 + (y1 - y0) * u + v * ho + 1.1 * v * np.sin(g + 1.4 - u * 3.2))
        m = vlak([P(u, 0) for u in (0, .5, 1)] + [P(1, v) for v in (.35, .7, 1)] + [P(u, 1) for u in (.75, .5, .25, 0)] + [P(0, v) for v in (.7, .35)]) & (yy >= 0) & (yy < y0 + ho + 6)
        v = np.clip((yy - y0 - (y1 - y0) * .5) / ho, 0, 1); u = (xx - x0 - v * 2.2 - 1.3 * v * np.sin(g - v * 2.2)) / max(br, 1); plooi = np.sin(g + 1.4 - u * 3.6 - .5 * v) + .35 * (u - .5); don = plooi > .45; i[m] = np.where(don, kl + 1, kl)[m]

    def stand(k, onder_):
        i = onder_.copy()
        for j, tw in enumerate(touwen):
            p_ = np.array(boog(tw, 30)); lg = np.r_[0, np.cumsum(np.hypot(*np.diff(p_, axis=0).T))]; z_ = .7 * np.sin(2 * np.pi * k / 6 + j) if j < 2 else 0; p_ = p_ + np.c_[np.zeros(len(p_)), z_ * np.sin(lg / lg[-1] * np.pi)]
            i[lijn([tuple(q) for q in p_]) & (yy >= 0)] = hk
            br, ho = (7, 8) if j < 2 else (5, 6)
            for m_, d in enumerate(np.arange(8, lg[-1] - 3, 12.5) if j < 2 else np.arange(12, lg[-1] - 18, 13.)):
                x, y, x2, y2 = (np.interp(d + q, lg, p_[:, c]) for q in (0, br) for c in (0, 1))
                if x > x2: x, y, x2, y2 = x2, y2, x, y
                if x2 - x < br - 1: x2 = x + br - 1; y2 = y + (1 if j == 3 else -1) * 2
                if y > -5: vlag(i, x, y + 1, x2, y2 + 1, vlg + 2 * ((m_ + j * 2) % 4), k, m_ * 1.9 + j, ho)
        i[1:4, AX - 1:AX + 2] = hk; i[2, AX - 1] = hk + 1
        for x, y in ((97, 54), (149, 53)): i[y - 1:y + 2, x:x + 2] = hk; i[y - 1:y + 1, x] = hk + (x < 120)
        return i
    # sparren en keien langs de pas
    SP = s.k([(96, 156, 148), (50, 108, 114), (26, 62, 84)], [(170, 118, 124), (108, 78, 106), (62, 44, 84)], [(52, 92, 128), (30, 60, 100), (14, 32, 68)]); SP = [sn, sn + 2, SP, SP + 1, SP + 2, hk]; land = grond & (b == L)
    for x, y, w in ((38, 74, 9), (47, 79, 5), (16, 96, 8), (70, 86, 9), (226, 92, 10), (236, 97, 6), (160, 100, 10), (170, 105, 6)): ribbel(b, x, y, w, sn, sn + 1, land)
    spar(b, 77, 64, 20, SP, sn + 2); spar(b, 9, 73, 37, SP, sn + 2); spar(b, 25, 68, 25, SP, sn + 2)
    # brokken die van de naalden zijn gevallen: hoog en gespleten, met sneeuw op de kop
    rots(b, 40, 69, 7, 13, ro, sn + 2, (.92, 1, 1, 1, .95, .86, 1.04, .80), [[(-.05, .95), (.05, .62), (-.08, .34), (.04, 0)]], (sn, sn + 1)); rots(b, 50, 71, 4, 6, ro, sn + 2, (1, 1, 1, 1, 1.02, .86, .96, .90))
    rots(b, 18, 88, 6, 11, ro, sn + 2, (1, 1, 1, 1, .92, 1.02, .98, .80), [[(.18, .92), (.10, .56), (.28, .26)]], (sn, sn + 1)); rots(b, 28, 90, 5, 5, ro, sn + 2, (1.04, 1, 1, 1, .96, .9, .9, 1))
    rots(b, 228, 104, 8, 13, ro, sn + 2, (.96, 1, 1, 1, 1, .80, 1.0, .94), [[(-.28, .86), (-.14, .52), (-.30, .20)]], (sn, sn + 1)); rots(b, 214, 107, 5, 5, ro, sn + 2, (1, 1, 1, 1, 1, .95, .86, 1.0)); rots(b, 151, 109, 7, 8, ro, sn + 2, (1, 1, 1, 1, .96, .98, .84, .90), (), (sn, sn + 1))
    # strijdplekken: aangestampte sneeuw op een rand van rots
    pf = s.k([(232, 238, 252)], [(248, 206, 200)], [(146, 166, 220)])
    for p_, sd in ((FOE, 25), (ME, 28)):
        m, al = plaat(b, p_, (sn, pf, sn + 1), (ro + 1, ro + 2, ro + 3, ro + 4), sn + 2, sd, 9 if p_ is FOE else 8, .06, None, (126, 146, 169, 181, 199, 224) if p_ is FOE else (18, 41, 84, 112))
        lip = np.round(2.1 + 1.3 * np.sin(xx * .41 + sd) * np.sin(xx * .163 + sd * 2) + .7 * np.sin(xx * .83)).astype(int); z_ = al & ~m & (yy > p_[1] - 4); dl = np.zeros((H, W), int); lp = np.zeros(W, int)      # sneeuw die in een dikke, ongelijke rand over de rots hangt
        for y in range(H): lp = np.where(z_[y], lp + 1, 0); dl[y] = lp
        q = z_ & (dl <= lip); b[q] = np.where(dx_(p_[0]) < p_[2] * .45, sn, sn + 1)[q]; q2 = z_ & (dl == lip); b[q2] = np.where(dx_(p_[0]) < p_[2] * .45, sn + 1, sn + 2)[q2]; q = z_ & (dl == lip + 1); b[q] = ro + 4
        for dx, dy, w in ((-36, -2, 10), (-26, 3, 6), (22, -7, 9), (33, -3, 6), (20, 7, 10)) if p_ is FOE else ((-44, -3, 8), (-31, -9, 9), (-20, -3, 6), (-6, -11, 9), (8, -5, 7), (22, -11, 8), (33, -5, 9), (46, -4, 6)): ribbel(b, p_[0] + dx, p_[1] + dy, w, sn, sn + 1, m & (b == pf))
    hemel(s, None, (147, 32, 8), (88, 27, 6)); basis = {0: b, 1: s.anders[1], 2: s.anders[2]}; n = basis[2]; rs = np.random.default_rng(8)
    for _ in range(40):
        x, y = int(rs.integers(40, 200)), int(rs.integers(1, 34))
        if (n[max(y - 2, 0):y + 3, np.arange(x - 2, x + 3) % W] == L).all(): n[y, x] = sn if rs.random() < .5 else vb
    B_ = {t: [stand(k, i) for k in range(6)] for t, i in basis.items()}; s.img = B_[0][0]; s.anders = {t: B_[t][0] for t in (1, 2)}
    for vak in ((48, 0, 152, 24), (96, 24, 56, 32)): X, Y, br, ho = vak; s.film(vak, {t: [np.where((yy >= Y) & (yy < Y + ho) & (xx >= X) & (xx < X + br), q, l_[0]) for q in l_] for t, l_ in B_.items()}, 9)
    s.paletten = [[1, 2, 3, 4, 5, 6, 7, 8, 12, 13, 26, 27, 28, 29], [1, 2, 7, 9, 10, 11, 12, 14, 16, 17, 24, 25, 30, 31], [1, 2, 5, 6, 7, 8, 9, 14, 15, 16, 22, 23, 24, 25], [1, 2, 3, 4, 5, 6, 7, 14, 15, 16, 18, 19, 20, 21]]      # gezocht: minste vervangen pixels
    return s


# ================================================================ 4. Alto Bay: paalwoning met rieten dak aan het hoge meer
class Kijk:
    """eenvoudige camera: vlakken in de ruimte met per pixel de plek (u, v) op het vlak; Y = hoogte boven ooghoogte, ooghoogte = lijn 48"""
    def __init__(q, cx, F=200.): q.cx, q.F = cx, F
    def punt(q, P): return q.cx + P[0] * q.F / P[2], HOR - P[1] * q.F / P[2]
    def vlak(q, P0, U, V, hoeken=((0, 0), (1, 0), (1, 1), (0, 1))):
        P0, U, V = (np.array(k, float) for k in (P0, U, V)); m = vlak([q.punt(P0 + U * a + V * b_) for a, b_ in hoeken]); D = np.stack([dx_(q.cx) / q.F, -(yy - HOR + .0) / q.F, np.ones((H, W))], -1); N = np.cross(U, V)
        t = (P0 @ N) / np.where(np.abs(D @ N) < 1e-6, 1e-6, D @ N); R = D * t[..., None] - P0; return m, R @ U / (U @ U), R @ V / (V @ V)


def paalhuis(b, cx, X, Z, br, dp, c_h, c_r, c_w, water, schaal=1., hoek=.5, deur=True, palen=9.):
    """paalwoning zoals op de kaart: rieten schilddak in lagen, houten wanden met raam en deur, een vlonder met hek rondom, ronde palen in het water.
    c_h = vijf tinten hout, c_r = vijf tinten riet, c_w = (raam, raam donker, deur)"""
    K = Kijk(cx); e1 = np.array([-np.cos(hoek), 0, np.sin(hoek)]); e2 = np.array([np.sin(hoek), 0, np.cos(hoek)]); up = np.array([0, 1., 0]); s_ = schaal; C = np.array([X, 0, Z], float); YW, YD = -palen * s_, 1.5 * s_; br, dp = br * s_, dp * s_
    P = lambda a, d, y: C + e1 * a + e2 * d + up * y; hw, rh, ov = 14.5 * s_, 23 * s_, 5.5 * s_; vl = 3.5 * s_
    def paal(a, d):
        x, y0 = K.punt(P(a, d, YD)); _, y1 = K.punt(P(a, d, YW)); w = max(1., 1.7 * s_)
        for k in range(int(round(x - w)), int(round(x + w)) + 1): q = (xx == k % W) & (yy >= y0) & (yy <= y1); b[q] = c_h[1 if k < x - w * .3 else 2 if k < x + w * .5 else 4]
    for a, d in ((-vl, dp + vl), (-vl, dp * .5), (br * .5, dp + vl)): paal(a, d)
    o, u, v = K.vlak(P(-vl, -vl, YD - 2.4 * s_), e1 * (br + 2 * vl), e2 * (dp + 2 * vl)); b[o & (yy < HOR + 2)] = c_h[4]
    for a in (br + vl - .5, br * .5, -vl + .5): paal(a, -vl)
    # vlonder: voorkant en zijkant met plankkoppen
    for P0, U, li in ((P(-vl, -vl, YD - 2.6 * s_), e1 * (br + 2 * vl), 1), (P(-vl, -vl, YD - 2.6 * s_), e2 * (dp + 2 * vl), 0)):
        m, u, v = K.vlak(P0, U, up * 2.9 * s_); b[m] = np.where(v > .55, c_h[0 if li else 2], c_h[2 if li else 3])[m]
    # wanden: liggende planken, raam met luik, deur
    for P0, U, L_, li in ((P(0, 0, YD), e1 * br, br, 1), (P(0, 0, YD), e2 * dp, dp, 0)):
        m, u, v = K.vlak(P0, U, up * hw); rij = np.floor(v * hw / s_ / 2.6).astype(int); f = v * hw / s_ / 2.6 - rij; t = np.where(f < .34, 2 if li else 3, 1 if li else 2); t = np.where((np.abs(u * L_ - .8 * s_) < 1.0 * s_) | (np.abs(u * L_ - L_ + .8 * s_) < 1.0 * s_), (0 if li else 2), t)
        t = np.where(v > .80, np.minimum(t + 1, 4), t); b[m] = np.array(c_h)[t][m]
        def raam(a, w, y0, y1, kl, dk):
            q = m & (np.abs(u * L_ - a) < (w + 1.1) * s_) & (v * hw > (y0 - 1) * s_) & (v * hw < (y1 + 1) * s_); b[q] = c_h[4]; q = m & (np.abs(u * L_ - a) < w * s_) & (v * hw > y0 * s_) & (v * hw < y1 * s_); b[q] = np.where((u * L_ - a > -w * .2 * s_) ^ (v * hw > (y0 + y1) / 2 * s_), kl, dk)[q]
        if li and deur: raam(br / s_ * .50, 2.6, 0, 9.4, c_w[2], c_w[2]); raam(br / s_ * .21, 2.9, 5.2, 9.6, c_w[0], c_w[1]); raam(br / s_ * .79, 2.9, 5.2, 9.6, c_w[0], c_w[1])
        else: raam(L_ / s_ * .5, 4.2, 5.2, 9.6, c_w[0], c_w[1])
    # hek op de vlonder
    if schaal > .6:
        for P0, U, L_, li, open_ in ((P(-vl, -vl, YD), e1 * (br + 2 * vl), br + 2 * vl, 1, .5), (P(-vl, -vl, YD), e2 * (dp + 2 * vl), dp + 2 * vl, 0, 9)):
            for h_, kl in ((4.0, 0 if li else 2),):
                for a0, a1 in (((0, .37), (.63, 1)) if li else ((0, 1),)): l_ = lijn([K.punt(P0 + U * a0 + up * h_), K.punt(P0 + U * a1 + up * h_)]); b[l_] = c_h[kl]
            for a in np.linspace(0, 1, 11 if li else 7):
                if li and .38 < a < .62: continue
                (x0, y0), (_, y1) = K.punt(P0 + U * a), K.punt(P0 + U * a + up * 4.4); q = (xx == int(round(x0)) % W) & (yy >= y1) & (yy <= y0); b[q] = c_h[1 if li else 3]
    # dak: twee vlakken riet in drie lagen, elke laag met een gerafelde, donkere onderrand
    ye = YD + hw - 3.0 * s_; n1 = P(br * .27, dp * .5, YD + hw + rh); n2 = P(br * .73, dp * .5, YD + hw + rh); h0, h1, h2 = P(-ov, -ov, ye), P(br + ov, -ov, ye), P(-ov, dp + ov, ye)
    for A, B, T0, T1, li in ((h0, h2, n1, n1, 0), (h0, h1, n1, n2, 1)):
        U = B - A; M = (T0 + T1) / 2 - (A + B) / 2; bu = .05                                                    # het dak buikt iets uit
        pA, pB, q0, q1 = (np.array(K.punt(k)) for k in (A, B, T0, T1)); mid = (pA + pB) / 2; uit = lambda a_, c_: [tuple(a_ + (c_ - a_) * f + np.array([(a_[0] - mid[0]) * .10, -1.5 * s_]) * np.sin(f * np.pi)) for f in (0, .25, .5, .75, 1)]
        m = vlak(uit(pA, q0) + uit(pB, q1)[::-1]); _, u, v = K.vlak(A, U, M); L_ = np.linalg.norm(U); st = u * L_ / s_ / 1.7; ist = np.floor(st).astype(int); R_ = np.random.default_rng(4 + li).random((6, 200)); lg = v * 3.4 + (R_[0][np.clip(ist + 60, 0, 199)] - .5) * .30
        i = np.clip(np.floor(lg).astype(int), 0, 3); f = lg - i; ra = R_[i, np.clip(ist + 60, 0, 199)] if s_ > .6 else .5; t = np.where(f < .20, 3, np.where(f < .42, 2 - (ra < .25), np.where(f < .86, 1 + (ra > .72), 0)))
        t = t if li else np.minimum(t + 1 + (t < 2), 4); m2 = m; b[m2] = np.array(c_r)[t][m2]
        on = m & ~np.roll(m, -1, 0); b[on] = c_r[4]; q = np.roll(on, -1, 0) & m & ((xx * 7 + 3) % 5 < 3); b[q] = c_r[3 if li else 4]
        if li: q = m & ~np.roll(m, 1, 1); b[q] = c_r[0]
        else: q = m & ~np.roll(m, -1, 1); b[q] = c_r[4]
        dk = np.zeros((H, W), bool)
        for k in range(1, max(2, int(3 * s_)) + 1): dk |= np.pad(m, ((k, 0), (0, 0)))[:H]
        q = dk & ~m & np.isin(b, c_h[:4]) & (yy > np.array([np.nonzero(m[:, x])[0].max() if m[:, x].any() else 999 for x in range(W)])[None]); b[q] = np.array([*c_h[1:], c_h[4]])[np.searchsorted(c_h, b[q])]          # het dak legt schaduw op de wand
    nok = lijn([K.punt(n1 + up * .4 * s_ + e1 * -1.5 * s_), K.punt(n2 + up * .4 * s_ + e1 * 1.5 * s_)]); 
    for k in range(max(1, int(round(2.6 * s_)))): q = np.roll(nok, k - 1, 0); b[q] = c_h[(1, 2, 3)[min(k, 2)]] if s_ > .6 else c_h[2]
    if s_ > .6: q = (nok | np.roll(nok, -1, 0) | np.roll(nok, 1, 0)) & (xx % 6 == 1); b[q] = c_h[4]


def hoogmeer():
    s = start('hoogmeer', [(0, (54, 128, 214), (74, 56, 142), (8, 12, 48)), (24, (134, 192, 240), (226, 118, 128), (26, 42, 100)), (47, (222, 240, 246), (255, 214, 146), (84, 108, 170)),
                           (48, (142, 212, 236), (250, 180, 142), (74, 104, 168)), (64, (96, 184, 226), (206, 122, 142), (48, 82, 148)), (111, (38, 116, 190), (92, 60, 128), (14, 32, 88))], [(170, 146, 84), (150, 84, 84), (40, 52, 92)]); b = s.img
    sn = s.k([(248, 252, 255), (214, 226, 244)], [(255, 226, 202), (240, 178, 172)], [(166, 186, 232), (118, 140, 200)])
    vb = s.k([(178, 198, 226), (148, 170, 208), (118, 142, 188)], [(226, 146, 150), (188, 112, 146), (148, 84, 134)], [(82, 102, 164), (62, 80, 142), (44, 60, 118)])
    ho = s.k([(240, 188, 124), (208, 148, 92), (168, 108, 70), (116, 68, 58), (68, 40, 50)], [(255, 190, 116), (222, 136, 84), (176, 90, 74), (114, 56, 66), (62, 28, 54)], [(120, 122, 158), (92, 92, 134), (66, 64, 108), (42, 40, 80), (22, 20, 52)]); HO = [ho + k for k in range(5)]
    rt = s.k([(255, 236, 158), (232, 200, 108), (200, 158, 80), (150, 108, 62), (92, 62, 50)], [(255, 224, 140), (246, 178, 96), (206, 124, 80), (146, 78, 74), (84, 40, 60)], [(148, 154, 180), (112, 116, 154), (80, 82, 126), (52, 54, 96), (28, 28, 62)]); RT = [rt + k for k in range(5)]
    rw = s.k([(188, 240, 240), (96, 178, 200), (78, 160, 146)], [(255, 240, 150), (255, 196, 92), (176, 92, 88)], [(255, 236, 150), (250, 184, 92), (54, 78, 116)])
    # bergen achter het meer
    for q in ((42, 12, -30, 104, 47, 3), (212, 9, 150, 286, 47, 9)): bergrug(b, *q[:5], [vb, vb, vb + 1, vb + 2, vb + 2], (sn, sn + 1), q[5], .46, .36, 3, False)
    KX = np.arange(W)
    bo = s.k([(150, 192, 92), (92, 146, 74), (56, 104, 68), (32, 66, 58)], [(232, 166, 88), (168, 108, 74), (108, 70, 72), (60, 38, 58)], [(66, 108, 118), (40, 76, 98), (24, 50, 80), (12, 26, 54)]); BO = [bo, bo + 1, bo + 2, bo + 3, bo + 3]
    ga = s.k([(246, 230, 158), (226, 202, 122), (200, 170, 94), (156, 122, 72)], [(255, 214, 142), (238, 168, 106), (202, 124, 90), (142, 78, 78)], [(150, 160, 180), (108, 122, 156), (78, 92, 134), (48, 58, 100)]); GA = [ga + k for k in range(4)]
    # overkant: een bosrand in trossen op een strook geel gras
    kust = 51 + np.round(.9 * np.sin(KX * .10) + .6 * np.sin(KX * .27)); ks = kust[None]
    # van achter naar voren: een paar hoge kronen op een stam, het bos in groepen van verschillende hoogte, en lage struiken aan de waterkant
    def stam(x, y0, y1, w=1): q = (xx >= x) & (xx < x + w + 1) & (yy >= y0) & (yy < y1); b[q] = ho + 3; b[q & (xx == x)] = ho + 2
    plek = yy < 50; g_ = (.72, .30, -.12, -.5); trossen(b, [(4, 45, 11, 5), (60, 45.5, 9, 4), (76, 46, 12, 3.4), (92, 45.5, 8, 4), (164, 46, 10, 3.6), (178, 45, 9, 5), (206, 46, 12, 3.4), (222, 45, 9, 5), (244, 45, 11, 4.6)], [bo + 1, bo + 2, bo + 2, bo + 3, bo + 3], g_, (.10, 6), 1, plek)
    for x, y0, kr in ((71, 38, [(68, 37, 4.4, 3.4), (75, 36.4, 4.6, 3.6), (71, 33.6, 5.0, 3.6)]), (172, 36, [(168, 35.4, 5, 3.8), (176, 35.8, 5, 3.6), (172, 31.6, 5.6, 4.2)]), (229, 38, [(225.4, 37, 4.4, 3.2), (232.6, 36.6, 4.6, 3.4), (229, 33.6, 5, 3.6)]), (22, 38, [(18.6, 37.2, 4.2, 3.2), (25.4, 36.6, 4.6, 3.4), (22, 34, 4.8, 3.4)])): stam(x, y0, 48); trossen(b, kr, BO, g_, (.09, 6), 1, plek)
    trossen(b, [(8, 45, 8, 6), (28, 46, 6, 4), (80, 46.4, 7, 4), (87, 45, 6.6, 6.6), (100, 46.6, 6, 3.4), (152, 46.5, 6, 3.6), (159, 45, 6.4, 6.4), (184, 44.6, 8, 6.4), (194, 46.6, 5.6, 3.6), (213, 45, 7.6, 5.6), (238, 46.4, 6, 4), (249, 44.6, 7.6, 7)], BO, g_, (.09, 6), 1, plek)
    trossen(b, [(17, 48, 5, 2.6), (66, 48, 6, 2.8), (94, 48.2, 4.4, 2.4), (167, 48, 6.4, 2.8), (176, 48.4, 4, 2.2), (202, 48, 6.6, 3), (222, 48.4, 5, 2.4), (231, 48, 5.6, 2.8)], BO, g_, (.10, 5), 1, plek)
    m = (yy >= 46) & (yy < 48) & np.isin(b, (L, sn, sn + 1, vb, vb + 1, vb + 2)); b[m] = bo + 3; m = (yy >= 48) & (yy <= ks); b[m] = ga + 1; b[m & (yy == 48)] = bo + 3; q = m & (yy == 49) & (np.sin(xx * .5) + np.sin(xx * .23) > .3); b[q] = bo + 3; b[(yy == ks)] = ga + 3; b[(yy == ks + 1) & (np.sin(xx * .31) > -.6)] = sn + 1
    # klein huis aan de overkant: zelfde bouw, maar met grote rustige vlakken
    def huisje(X, V):
        """X = midden, V = lijn van de vlonder"""
        for x in (X - 11, X - 4, X + 4, X + 10): q = (xx >= x) & (xx <= x + 1) & (yy > V) & (yy <= V + 5); b[q] = ho + 4; b[q & (xx == x)] = ho + 2
        w1, w2 = (xx >= X - 9) & (xx < X + 3), (xx >= X + 3) & (xx <= X + 9); wd = (yy >= V - 7) & (yy < V); b[w1 & wd] = ho + 1; b[w2 & wd] = ho + 2; b[wd & ((xx == X - 9) | (xx == X + 3))] = ho; b[(w1 | w2) & (yy <= V - 6) & wd] = ho + 3
        q = (xx >= X - 4) & (xx <= X - 2) & (yy >= V - 5) & (yy < V); b[q] = ho + 4; q = (xx >= X + 5) & (xx <= X + 7) & (yy >= V - 4) & (yy <= V - 3); b[q] = rw
        q = (yy == V) & (xx >= X - 12) & (xx <= X + 12); b[q] = np.where(xx < X + 3, ho, ho + 2)[q]; q = (yy == V + 1) & (xx >= X - 12) & (xx <= X + 12); b[q] = ho + 3
        dak = vlak([(X - 12.6, V - 7), (X - 9.5, V - 10.5), (X - 5.6, V - 14.5), (X - 3, V - 17), (X + 2.4, V - 17), (X + 5.4, V - 14.5), (X + 9.4, V - 10.5), (X + 12.6, V - 7)]); kn = X + 2.4 + (yy - (V - 17)) * .22; li = xx < kn
        b[dak] = np.where(li, ga + 1, ga + 2)[dak]; q = dak & li & (xx < X - 3 - (yy - V + 17) * .55 + 1.4); b[q] = ga
        for y in (V - 13, V - 10): q = dak & (yy == y + (np.abs(xx - X) > 7)); b[q] = np.where(li, ga + 2, ga + 3)[q]
        q = dak & ~np.roll(dak, -1, 0); b[q] = np.where(li, ga + 2, ga + 3)[q]; q = (yy >= V - 18) & (yy <= V - 17) & (xx >= X - 3) & (xx <= X + 2); b[q] = np.where(yy == V - 18, ga + 2, ga + 3)[q]
    huisje(48, 46)
    # spiegelbeeld van huis en bosrand
    sp = s.k([(86, 168, 190), (70, 130, 150)], [(206, 118, 122), (142, 80, 112)], [(46, 82, 132), (30, 54, 104)]); wt = (yy > ks + 1)
    q = wt & (yy < ks + 6 + 2 * np.sin(xx * .35) + 1.5 * np.sin(xx * .13)) & ((yy - ks).astype(int) % 3 != 0); b[q] = sp
    paalhuis(b, 128, 8.2, 190, 36, 25.5, HO, RT, (rw, rw + 1, rw + 2), None)
    huis = np.isin(b, HO + RT) & (xx > 90) & (xx < 165)
    for x, y0, h in ((99.5, 58, 7), (118, 59, 8), (138, 59, 8), (152, 58, 6)):
        for y in range(y0, y0 + h): X = int(round(x + .9 * np.sin(y * 1.1))); b[y, X:X + 3] = sp + 1
    # steiger: een plat dek laag boven het water, in zuiver perspectief naar een verdwijnpunt op de horizon. Het vooreinde is open: daar zie je de palen onder beide kanten
    VX, YA, YV = 121., 56, 91; hl = lambda y, k: VX + (y - 48.) * k; KL, KR = -1.14, -.46                                                            # KL, KR = helling van de linker- en de rechterrand
    dek = (yy >= YA) & (yy <= YV) & (xx >= hl(yy, KL)) & (xx <= hl(yy, KR)); u = (xx - hl(yy, KL)) / np.maximum((yy - 48) * (KR - KL), 1); wt = np.isin(b, (L, sp, sp + 1))
    def paal(x, y, w, h, licht_=True):
        q = (xx >= x) & (xx < x + w) & (yy >= y) & (yy <= y + h); b[q] = ho + 2; b[q & (xx == x + w - 1)] = ho + 4; b[q & (xx == x) & licht_] = ho + 1
        r_ = (yy == y + h + 1) & (xx >= x - 2) & (xx < x + w + 2) & np.isin(b, (L, sp, sp + 1)); b[r_] = sn + 1
        for j in range(2, 3 + h // 2): Y = y + h + j; X = int(round(x + .9 * np.sin(j * 1.3))); q = (yy == Y) & (xx >= X) & (xx < X + w) & np.isin(b, (L, sp, sp + 1)); b[q] = sp + 1
    # schaduw van het dek op het water, rechts en onder het vooreinde
    q = wt & (yy >= YA + 3) & (yy <= YV + 10) & (xx > hl(np.minimum(yy, YV), KL) + 3) & (xx < hl(np.minimum(yy - 2, YV), KR) + (yy - 48) * .20 + 1.2 * np.sin(yy * .9)) & ((yy <= YV + 5) | (yy % 3 != 0)); b[q] = sp + 1
    for y in (60, 65, 72, 81): x = int(round(hl(y, KR))); paal(x - (y > 70), y, 2 + (y > 70), int(3 + (y - 48) * .20))
    paal(int(round(hl(YV, KL))) + 1, YV, 4, 12); paal(int(round(hl(YV, KR))) - 3, YV, 4, 12)
    # zijkant en voorkant: een doorlopende balk
    for k in range(4, 0, -1): q = np.pad(dek, ((k, 0), (0, 0)))[:H] & ~dek & (yy <= YV + 4) & (k <= np.round(1 + (np.minimum(yy, YV) - 56) * .09)); b[q] = np.where(yy > YV, ho + 2 if k < 3 else ho + 3 if k < 4 else ho + 4, ho + 3)[q]
    q = dek & ~np.roll(dek, -1, 1); zij = np.roll(q, 1, 1) & ~dek; b[zij] = ho + 3; zij2 = np.roll(zij, 1, 1) & (yy > 70) & (yy <= YV + 1); b[zij2] = ho + 4
    b[dek] = ho + 1; R = np.random.default_rng(12).random(60); y_ = np.array([48 + 43.6 / (1 + k * .085) for k in range(60)]); nr = np.searchsorted(-y_, -(yy + 0.), 'right')          # planken van gelijke breedte: naar achteren steeds smaller
    b[dek & (R[np.clip(nr, 0, 59)] > .70)] = ho; kier = dek & (nr != np.roll(nr, -1, 0)) & (yy < YV) & ((yy > 72) | (nr % 2 == 0) & (yy > 62) | (nr % 4 == 0)); b[kier] = ho + 2
    b[dek & (yy == YV)] = ho; q = dek & (xx <= hl(yy, KL) + 1); b[q] = ho; b[dek & (yy <= YA + 1)] = ho + 3
    # landtong links met een boom van de kaart
    ld = vlak([(-1, 80)] + boog([(0, 80), (12, 80.5), (25, 83), (33, 88), (32, 94), (26, 100), (22, 114)], 8) + [(-1, 114)]) & (xx < 60); ld |= vlak(boog([(243, 114), (243.5, 104), (246, 94), (250, 85), (257, 80.5)], 8) + [(257, 114)]) & (xx > 230); bu_ = (xx < 60) | (xx > 230); vr = np.zeros((H, W), bool)
    for k in range(1, 4): vr |= np.pad(ld, ((k, 0), (0, 0)))[:H]
    vr |= np.roll(ld, 1, 1); vr &= ~ld & bu_; b[vr] = ga + 3; q = vr & np.pad(ld, ((1, 0), (0, 0)))[:H]; b[q] = ga + 2; q = (np.roll(vr | ld, 1, 1) | np.roll(vr | ld, -1, 1) | np.pad(vr | ld, ((1, 0), (0, 0)))[:H]) & ~vr & ~ld & bu_; q = heel(q, 6); b[q] = sn + 1; b[ld] = ga + 1; b[ld & ~np.roll(ld, 1, 0)] = ga
    def gras(x, y, h, plek): b[(ell(x + 1, y, h * .8, 1.3) < 1) & plek] = ga + 2; sprietjes(b, x, y, h, (ga, ga + 2, ga + 3))      # polletje geel gras met een schaduwtje
    tr = (10, 88); b[(ell(tr[0] + 9, tr[1], 15, 2.8) < 1) & ld] = ga + 2
    buis2(b, [(tr[0], tr[1]), (tr[0] + .6, tr[1] - 8), (tr[0] - .3, tr[1] - 18)], [3.0, 2.0, 2.1], HO, (.80, .42, -.02, -.40)); boomkroon(b, tr[0], 59, 15, [bo, bo + 1, bo + 2, bo + 3, bo + 3], True)
    rots(b, 25, 94, 7, 8, ho, ga + 2, (1.0, .98, 1, 1, 1.0, .92, 1.06, .88), [[(.10, .98), (.22, .66), (.10, .40)]])
    for x, y, h in ((5, 98, 8), (13, 101, 6), (20, 86, 5)): gras(x, y, h, ld)
    # strijdplekken: eilandjes geel gras op een aardrand
    for p_, sd in ((FOE, 35), (ME, 38)):
        q = (ell(p_[0], p_[1] + 8, p_[2] + 5, p_[3] + 4) < 1) & np.isin(b, (L, sp, sp + 1)) & ((yy + (2 * np.sin(xx * .17)).astype(int)) % 3 != 1); b[q] = sp
        m, al = plaat(b, p_, (ga, ga + 1, ga + 2), (ho + 1, ho + 2, ho + 3, ho + 4), sp + 1, sd, 9 if p_ is FOE else 8, .06, ((ga, ga + 1, ga + 2), 4.4), (126, 146, 169, 181, 199, 224) if p_ is FOE else (18, 41, 84, 112))
        q = np.pad(al, ((1, 0), (0, 0)))[:H] & ~al & np.isin(b, (L, sp, sp + 1)) ; b[q] = sn + 1
        for dx, dy, w in ((-34, -3, 9), (-25, 1, 5), (24, -6, 9), (33, -2, 6), (12, 7, 9)) if p_ is FOE else ((-30, -6, 9), (28, -8, 9), (37, -4, 5)):               # lage bultjes in het gras
            ribbel(b, p_[0] + dx, p_[1] + dy, w, ga, ga + 2, m & (b == ga + 1))
        for dx, dy, h in ((-46, 3, 5), (45, 4, 5), (-6, -9, 4), (-1, -8, 3)) if p_ is FOE else ((-44, -6, 6), (48, -7, 6)): gras(p_[0] + dx, p_[1] + dy, h, m)
    # golfjes in groepjes
    wt = (b == L) & (yy > ks + 3)
    for x, y in ((232, 72), (32, 80), (64, 96), (72, 96), (80, 96), (16, 48)): wt[y:y + 8, x:x + 8] = False      # hier delen al genoeg kleuren een tegel: geen golfjes
    gl = s.k([(200, 238, 250), (134, 206, 238), (92, 176, 222)], [(255, 210, 170), (230, 156, 154), (190, 112, 142)], [(136, 166, 220), (92, 122, 186), (58, 88, 152)]); s.kring(gl, 3, 30)
    for k, (x, y) in enumerate(((40, 60), (76, 63), (58, 70), (88, 74), (44, 80), (72, 84), (50, 94), (78, 96), (136, 90), (160, 93), (192, 91), (222, 90), (148, 104), (180, 103), (212, 104), (240, 99), (246, 76))):
        n = 1 + (y > 74) + (y > 96)
        for a_, d_, w in ((0, 0, 2 + n), (3 + n, 2, 1 + n), (-3 - n, 3, 1 + n)):
            if y + d_ < H: X = np.arange(x + a_ - w, x + a_ + w + 1) % W; q = wt[y + d_, X]; b[y + d_, X[q]] = gl + (k + d_) % 3
    for x, y in ((96, 32), (144, 32), (152, 32)): c = b[y:y + 8, x:x + 8]; c[np.isin(c, BO)] = L                         # bij de dakpunten geen boomtoppen, dan houdt het riet zijn eigen tinten
    c = b[64:72, 8:16]; c[c == bo + 1] = bo + 2; c = b[40:48, 96:104]; c[c == bo + 3] = bo + 2
    # riet dat wiegt in de wind
    hemel(s, None, (76, 40, 9), (171, 12, 6)); basis = {0: b, 1: s.anders[1], 2: s.anders[2]}
    n = basis[2]; rs = np.random.default_rng(9)
    for _ in range(46):
        x, y = int(rs.integers(1, 255)), int(rs.integers(1, 26))
        if (n[max(y - 2, 0):y + 3, np.arange(x - 2, x + 3) % W] == L).all(): n[y, x] = sn if rs.random() < .5 else vb
    def riet(i, x, y, h, k, seed):
        r = np.random.default_rng(seed); q = (ell(x + 2, y + .5, h * .62, 1.8) < 1) & np.isin(i, (L, sp, sp + 1, *range(gl, gl + 3))); i[q] = sp + 1; zw = 1.7 * np.sin(2 * np.pi * k / 8) + .5
        st = [(u, r.uniform(.72, 1.0) * (1 - .22 * abs(u)), j) for j, u in enumerate((-1, .95, -.62, .60, -.25, .28, 0))]
        for u, l_, j in st:
            aar = j in (3, 4, 6); n_ = int(h * l_ * 3)
            for a in range(n_ + 1):
                f = a / n_; X = x + u * h * .17 + u * h * .30 * f ** 1.6 + (zw + .5 * np.sin(2 * np.pi * k / 8 + j)) * (h / 20) * f * f; Y = int(round(y - h * l_ * f)); X = int(round(X)); d = 1 if f < .55 and not aar else 0
                i[Y, X % W] = bo if u < .1 and f > .2 else bo + 1 if f > .2 else bo + 2
                if d: i[Y, (X + 1) % W] = bo + 2
                if aar and .70 < f < .95: i[Y, X % W] = ho + 2; i[Y, (X + 1) % W] = ho + 4
        for dx in (-.5, .5): i[y, int(x + dx * h * .3) % W] = bo + 2
    def stand(k, o):
        i = o.copy(); riet(i, 40, 76, 17, k, 3); riet(i, 118, 97, 20, k + 1, 5); riet(i, 47, 96, 21, k + 2, 7); return i
    B_ = {t: [stand(k, i) for k in range(8)] for t, i in basis.items()}; s.img = B_[0][0]; s.anders = {t: B_[t][0] for t in (1, 2)}
    for vak in ((24, 56, 40, 48), (104, 72, 40, 32)): X, Y, br, ho_ = vak; s.film(vak, [np.where((yy >= Y) & (yy < Y + ho_) & (xx >= X) & (xx < X + br), q, B_[0][0]) for q in B_[0]], 12)
    s.paletten = [[2, 6, 7, 8, 9, 10, 19, 20, 21, 27, 28, 29, 30, 31], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 32], [1, 2, 3, 4, 5, 8, 9, 19, 20, 21, 22, 24, 25, 29], [2, 6, 7, 8, 9, 10, 21, 22, 23, 24, 25, 26, 27, 28]]      # gezocht: minste vervangen pixels
    return s


SCENES = [gletsjer, gletsjergrot, hogepas, hoogmeer]


# ================================================================ bouwen en het vel: per scene dag, avond, nacht en dag in het gevechtsscherm
NAMEN = dict(gletsjer='Hielo Viejo', gletsjergrot='Meltwater Cave', hogepas='Poncho Pass', hoogmeer='Alto Bay')
VECHTERS = dict(gletsjer=(('wailord', 'umbreon'), ('togepi', 'lapras')), gletsjergrot=(('steelix', 'eevee'), ('abra', 'snorlax')), hogepas=(('steelix', 'eevee'), ('abra', 'snorlax')), hoogmeer=(('wailord', 'umbreon'), ('togepi', 'lapras')))      # groot tegen klein, klein tegen groot


def vel():
    """3x: dag, avond, nacht; daaronder dag in het gevechtsscherm met een grote en met een kleine tegenstander, en nacht in het gevechtsscherm"""
    import os
    from PIL import Image, ImageDraw, ImageFont
    from finale_poison import gevecht
    hier = os.path.dirname(os.path.abspath(__file__)); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); v = Image.new('RGB', (3 * 728 + 8, len(SCENES) * 716 + 6), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, f in enumerate(SCENES):
        n = f.__name__; b = [Image.open(f'{hier}/beeld/{n}_{t}.png').convert('RGB') for t in ('dag', 'avond', 'nacht')]; (a, p), (c, q) = VECHTERS[n]; d.text((8, i * 716 + 5), f'{NAMEN[n]} ({n}): dag, avond, nacht; daaronder het gevechtsscherm', (240, 240, 240), ft)
        for k, im in enumerate(b + [gevecht(b[0], a, p), gevecht(b[0], c, q), gevecht(b[2], a, p)]): v.paste(im.resize((720, 336), 0), (8 + k % 3 * 728, i * 716 + 30 + k // 3 * 342))
    v.save(f'{hier}/vel_g3_ijs.png')


if __name__ == '__main__':
    import sys, bouw
    sys.argv = ['bouw.py', 'g3_ijs', *sys.argv[1:]]; bouw.main(); vel()
