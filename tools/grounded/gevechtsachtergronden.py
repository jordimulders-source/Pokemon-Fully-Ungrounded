#!/usr/bin/env python3
"""Fully Ungrounded: levende gevechtsachtergronden (src/fu_battle_bg.c, uitleg docs/concept/GEVECHTSACHTERGRONDEN.md).

Elke scene tekent één beeld van 256x112 (loopt horizontaal rond) in 'betekenis-kleuren': elke kleur heeft een waarde voor dag, avond en
nacht. Beweging kost geen tegels: kleurkringen (`kring`) en banden lucht die per beeldlijn schuiven (`band`).
Uitvoer: graphics/battle_environment/fu/<naam>.png + <naam>_map.bin en src/data/fu_battle_bg.h.
Gebruik: python3 tools/grounded/gevechtsachtergronden.py [voorbeeldmap]"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamallpa_intro import noise, clean, grad, rgb15, BAYER, REPO
from realm_intro import puffs, frond
from opening import relief, tone, fbm, wn, voronoi, pine, grid
OUT = os.path.join(REPO, 'graphics/battle_environment/fu')
W, H = 256, 112
FOE, ME = (176, 66, 62, 13), (64, 116, 66, 15)          # platforms: midden x, y, halve breedte, halve hoogte
yy, xx = np.mgrid[0:H, 0:W]
DI = BAYER[yy % 4, xx % 4]


class Scene:
    def __init__(s, naam):
        s.naam, s.kleur, s.kringen, s.banden, s.vlag = naam, [], [], [], 0
        s.img = np.zeros((H, W), int)
        s.paletten = None                             # drie lijsten kleurnummers; None = zelf laten zoeken
        s.schaduw = None                               # kleur van de schaduw onder zwevers, per tijd

    def k(s, dag, avond, nacht):
        """reeks kleuren (drie even lange lijsten); geeft het eerste nummer"""
        n = len(s.kleur)
        assert len(dag) == len(avond) == len(nacht), s.naam
        s.kleur += [tuple(tuple(int(v) for v in c) for c in q) for q in zip(dag, avond, nacht)]
        return n

    def kring(s, eerste, n, tempo):
        s.kringen.append((list(range(eerste, eerste + n)), tempo))


def verloop(stops3, n):
    return [grad(q, n) for q in stops3]


def lucht(s, base, n, y0, y1):
    """banden zonder dither (anders trilt de lucht bij het schuiven); overgang met één losse lijn, zoals Gen 3"""
    h = (y1 - y0) / n
    for y in range(y0, y1):
        q = min(int((y - y0) / h), n - 1); r = (y - y0) - q * h
        if r >= h - 2 and r < h - 1 and q < n - 1:
            q += 1
        s.img[y] = base + q


def schijf(p, groei=0):
    cx, cy, a, b = p
    dx = (xx - cx + W / 2) % W - W / 2
    return np.sqrt((dx / (a + groei)) ** 2 + ((yy - cy) / (b + groei * .3)) ** 2)


def wolken(s, items, top, bot, base, seed):
    """stapelwolken met platte onderkant, helemaal binnen de band [top, bot)"""
    r = np.random.default_rng(seed)
    for cx, cy, w, h in items:
        c = []
        for u in np.linspace(-1, 1, int(5 + w / 3)):
            q = h * (.20 + .34 * (1 - u * u) ** .7) * r.uniform(.85, 1.15)
            c.append((cx + u * w, cy - q * .35, max(q, 1.8)))
        for _ in range(int(w / 5)):
            u = r.uniform(-.62, .62); q = h * r.uniform(.24, .36)
            c.append((cx + u * w, cy - h * (1 - abs(u)) * r.uniform(.45, .68), q))
        c.sort(key=lambda q: q[1])
        t = puffs(160, c, 3, 1, seed, rough=.25, light_=(-.45, -.85, .3), dark=.80)[:H]
        t[:top + 1] = 0; t[min(cy + 1, bot - 1):] = 0
        s.img[t > 0] = base + t[t > 0] - 1


def sterren(s, n, y0, y1, base, m, seed, weg=None):
    r = np.random.default_rng(seed)
    for k in range(n):
        x, y = int(r.integers(1, W - 1)), int(r.integers(y0 + 1, y1 - 1))
        if weg is not None and weg[y, x]:
            continue
        c = base + k % m
        s.img[y, x] = c
        if k % 9 == 0:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if y0 < y + dy < y1 - 1:
                    s.img[y + dy, x + dx] = c


# ================================================================ 1. Salterra: zoutvlakte
def salterra():
    s = Scene('salterra'); hor = 44
    s.schaduw = [(150, 168, 206), (150, 100, 140), (62, 76, 132)]
    sk = s.k(*verloop([[(60, 126, 214), (128, 188, 236), (216, 238, 246)], [(74, 66, 140), (206, 112, 132), (255, 204, 140)], [(10, 14, 48), (26, 36, 90), (62, 82, 144)]], 7))
    lucht(s, sk, 7, 0, hor)
    # sterren hebben overdag precies de luchtkleur van hun hoogte: ze komen vanzelf tevoorschijn
    st = s.k([s.kleur[sk + i][0] for i in (0, 1, 2)], [s.kleur[sk + i][1] for i in (0, 1, 2)], [(255, 255, 255), (206, 218, 255), (170, 186, 240)])
    r = np.random.default_rng(3)
    for k in range(56):
        x, y = int(r.integers(1, 255)), int(r.integers(1, 20))
        rij = s.img[y, 0] - sk
        if rij < 3:
            s.img[y, x] = st + rij
    w = s.k([(255, 255, 255), (232, 242, 252), (196, 216, 240)], [(255, 226, 190), (238, 170, 160), (180, 116, 150)], [(86, 100, 156), (62, 76, 132), (44, 56, 108)])
    wolken(s, [(30, 11, 24, 9), (118, 10, 30, 9), (204, 11, 20, 8)], 0, 13, w, 5)
    wolken(s, [(70, 23, 26, 9), (150, 24, 18, 7), (232, 23, 30, 9)], 13, 25, w, 9)
    s.banden = [(0, 5), (13, 3), (25, 0)]
    # vulkanen in de verte en hun spiegeling
    ro = s.k([(196, 160, 168), (164, 130, 156), (134, 108, 146)], [(196, 104, 116), (146, 74, 110), (106, 56, 104)], [(70, 74, 124), (52, 56, 104), (38, 42, 86)])
    sn = s.k([(255, 255, 255), (214, 224, 244)], [(255, 214, 180), (222, 150, 160)], [(150, 166, 214), (106, 122, 178)])
    m, sh, al, z = relief(W, 30, [(40, 14, 17, 44), (120, 16, 11, 40), (176, 14, 15, 40), (232, 14, 12, 34)], 40, hor, tilt=.04, rough=2.5)
    m, sh, al = m[:H], sh[:H], al[:H]
    m &= yy < hor
    m[:26] = False
    piek = np.where(m.any(0), m.argmax(0), hor)
    top = yy - piek[None] < np.clip(35 - piek[None], 0, 7) + (wn(160, W, 6, 44)[:H] - .5) * 5 * (piek[None] < 33)
    kant = np.sign(((xx - np.array([40, 120, 176, 232])[np.abs(xx[..., None] - np.array([40, 120, 176, 232])).argmin(-1)])) + .1)
    scheef = np.clip(xx - (kant * (yy - 28) * .8 + (wn(160, W, 5, 47)[:H] - .5) * 5), 0, 255).astype(int)
    sh = np.take_along_axis(np.repeat(sh[36:37], H, 0), scheef, 1)      # ruggen lopen schuin naar beneden
    berg = np.where(top, sn + tone(sh, 2, DI * 0 + .5, .2, .9), ro + tone(sh, 3, DI * 0 + .5, .15, .9))
    berg = clean(berg, 2)
    voet = (yy > 40 + (wn(160, W, 9, 48)[:H] - .5) * 4)
    berg = np.where(voet & (DI > .35), ro, berg)
    s.img[m] = berg[m]
    # korst van zeshoeken in perspectief; plassen spiegelen
    g = s.k([(246, 248, 252), (234, 239, 248), (221, 228, 242), (178, 192, 222), (150, 166, 204)],
            [(250, 212, 190), (238, 190, 180), (222, 168, 172), (176, 122, 152), (146, 98, 138)],
            [(112, 126, 182), (98, 112, 168), (84, 98, 154), (62, 74, 128), (50, 60, 112)])
    wa = s.k([(196, 226, 244), (160, 206, 240), (132, 188, 232), (246, 252, 255)], [(248, 186, 146), (232, 146, 140), (190, 110, 142), (255, 236, 200)],
             [(56, 74, 136), (40, 56, 114), (28, 40, 92), (196, 212, 255)])
    d = np.maximum(yy - hor + 3, 1).astype(float); Z = 640 / d
    u, v = (xx - 128) * Z / 90, Z * 1.9
    e, idn = voronoi(u + 4000, v, 7.4, 8, 7.4 * 999)
    e2, _ = voronoi(u + 4000, v - np.maximum(.7, Z / 90 * 1.5), 7.4, 8, 7.4 * 999)
    rr = (idn * 7919 % 101) / 101
    ground = g + (rr + (fbm(160, W, 32, 12)[:H] - .5) * 1.1 > .5).astype(int) + (rr > .84)
    nat = fbm(160, W, 40, 19)[:H] + (22 - (yy - hor)) * .010 > .60
    nat &= (schijf(FOE, 6) > 1) & (schijf(ME, 6) > 1)
    ground = np.where(nat, wa + np.clip((yy - hor) / 40 * 3 + (DI - .5) * .7, 0, 2).astype(int), ground)
    px = Z / 90
    rim = e < np.maximum(.42, px * 1.4)
    ground = np.where(rim & ~nat, g + 3, ground)
    ground = np.where((e2 < np.maximum(.42, px * 1.3)) & ~rim & ~nat & (d > 14), g + 4, ground)
    oever = ~nat & (np.roll(nat, 1, 0) | np.roll(nat, 2, 0)) & (yy > hor + 8)
    ground = np.where(oever, g + 4, ground)
    ground = np.where(~nat & (np.roll(nat, 1, 1) | np.roll(nat, -1, 1)) & ~oever & (yy > hor + 8), g + 3, ground)
    ground = np.where(yy < hor + 4, np.where(yy == hor, wa + 3, np.where(nat, wa, g)), ground)
    on = yy >= hor
    s.img[on] = clean(ground, 1)[on]
    for k in range(1, 13):                              # spiegeling van de bergen in de natte rand
        src = hor - 1 - int(k * 1.25)
        if src < 26: break
        sel = m[src] & nat[hor + k - 1] & (np.roll(yy[src] * 0 + k, 0) % 3 != 2)
        s.img[hor + k - 1, sel] = np.where(berg[src] >= sn, wa + 3, ro)[sel]
    glans = s.k([(255, 255, 255), (214, 236, 248), (182, 218, 242), (214, 236, 248)], [(255, 244, 214), (248, 200, 160), (236, 160, 144), (248, 200, 160)],
                [(214, 226, 255), (96, 116, 178), (48, 64, 124), (96, 116, 178)])
    r = np.random.default_rng(11)
    for k in range(70):                                 # glinstering op het water
        x, y = int(r.integers(2, 253)), int(r.integers(hor + 5, H))
        if nat[y, x - 1:x + 3].all():
            s.img[y, x:x + 1 + (y > 60) + (y > 84)] = glans + k % 4
    s.kring(glans, 4, 14)
    # platforms: opgehoogde koek van zout met een rand
    pl = s.k([(255, 255, 255), (242, 246, 253), (190, 204, 230), (140, 156, 198)], [(255, 232, 208), (252, 216, 196), (190, 134, 156), (128, 84, 130)],
             [(150, 166, 218), (130, 146, 202), (74, 88, 146), (38, 46, 96)])
    ep, _ = voronoi(xx + 4000., yy * 2.1, 17., 31, 17. * 999)        # eigen, grotere zeshoeken op de plaat
    for p in (FOE, ME):
        platform(s, p, pl, 4, 9, ep)
    return s


def platform(s, p, pl, dik, seed, e=None):
    """licht, vlak, zijkant, schaduw; rand onregelmatig, bovenvlak met structuur"""
    cx, cy, a, b = p
    ang = np.arctan2((yy - cy) / b, ((xx - cx + 128) % W - 128) / a)
    n = noise((64, 256), 14, seed, True)[20]
    rnd = 1 + (n[((ang + np.pi) / (2 * np.pi) * 255).astype(int)] - .5) * .10
    f = schijf(p) / rnd
    laag = lambda k: np.concatenate([np.full((k, W), 9.), f[:-k]]) if k else f
    s.img[laag(dik + 3) < 1.03] = pl + 3
    for k in range(dik, 0, -1):
        s.img[laag(k) < 1] = pl + 2
    s.img[f < 1] = pl + 1
    s.img[(f < 1) & (f > .93) & (yy < cy + b * .55)] = pl
    if e is not None:
        s.img[(f < .9) & (e < 1.1)] = pl + 2
        s.img[(f < .9) & (np.roll(e, 1, 0) < 1.1) & (e >= 1.1)] = pl
    return f


# ================================================================ 2. Jungle: waterval
def jungle():
    s = Scene('jungle')
    s.schaduw = [(84, 146, 74), (124, 96, 62), (26, 58, 64)]
    mist = s.k(*verloop([[(214, 240, 206), (156, 210, 178)], [(255, 206, 146), (212, 142, 120)], [(46, 72, 106), (32, 54, 88)]], 2))
    ver = s.k([(112, 178, 132), (84, 152, 118), (62, 126, 106)], [(170, 122, 100), (134, 96, 94), (102, 76, 86)], [(28, 58, 82), (22, 48, 72), (18, 38, 62)])
    kr = s.k([(150, 206, 92), (100, 168, 78), (62, 132, 72), (38, 98, 68), (24, 70, 60)], [(222, 166, 84), (168, 124, 72), (116, 96, 68), (76, 72, 64), (48, 52, 58)],
             [(48, 96, 92), (32, 74, 80), (22, 56, 68), (14, 40, 56), (10, 28, 44)])
    st = s.k([(150, 116, 84), (108, 80, 66), (72, 52, 54)], [(168, 104, 74), (112, 70, 62), (70, 46, 52)], [(48, 54, 72), (34, 38, 58), (22, 26, 44)])
    ro_ = s.k([(168, 160, 142), (118, 110, 108)], [(196, 144, 116), (136, 96, 92)], [(74, 88, 118), (50, 58, 88)])
    rots = np.array([ro_, ro_ + 1, st + 2, st + 2])
    val = s.k(*[[a, b, c, d, c, b] for a, b, c, d in ([(255, 255, 255), (222, 242, 252), (180, 220, 244), (140, 194, 232)],
                                                      [(255, 246, 224), (252, 214, 180), (232, 176, 158), (196, 138, 148)], [(178, 212, 250), (128, 168, 224), (88, 126, 192), (62, 94, 160)])])
    s.kring(val, 6, 5)
    gr = s.k([(152, 204, 98), (122, 182, 84), (92, 156, 76)], [(204, 164, 86), (172, 134, 76), (136, 108, 70)], [(50, 96, 88), (40, 80, 80), (30, 64, 70)])
    gras = np.array([gr, gr + 1, gr + 2, kr + 2])
    # nevel achteraan en verre kruinen
    lucht(s, mist, 2, 0, 40); s.img[40:60] = mist + 1
    r = np.random.default_rng(5)
    c = [(k * 19 + r.uniform(-6, 6), 34 + r.uniform(-9, 5), r.uniform(9, 15)) for k in range(14)]
    c += [(x + 8, y + 14, q * .8) for x, y, q in c] + [(x + 3, y + 25, q * .6) for x, y, q in c]
    c.sort(key=lambda q: q[1])
    t = puffs(160, c, 3, 1, 25, rough=.6)[:H]
    s.img[t > 0] = ver + t[t > 0] - 1
    s.img[46:68] = np.where(t[46:68] > 0, s.img[46:68], ver + 2)
    # rotswand met waterval
    n = fbm(160, W, 14, 31)[:H]; n2 = wn(160, W, 5.12, 32)[:H]
    lip = 13
    l = 94 + (n[:, 10] - .5) * 9 - yy[:, 0] * .10; q = 136 + (n[:, 60] - .5) * 9 + yy[:, 0] * .10
    for y in range(lip - 3, 60):
        for x in range(int(l[y] - 20 - y * .12), int(q[y] + 21 + y * .12)):
            rand = min(x - (l[y] - 20 - y * .12), (q[y] + 21 + y * .12) - x)
            if rand < 5 * n2[y, x] or (y < lip + 3 and l[y] < x < q[y]):
                continue
            f = n2[y, x] * .6 + n[y, x] * .55 + (.13 if (y + int(7 * n[y, x])) % 11 < 3 else 0) + (.12 if x < 115 else -.06)
            s.img[y, x] = rots[0 if f > .74 else 1 if f > .50 else 2]
    straal = np.repeat(r.random(256), r.integers(1, 4, 256))[:256]
    rafel = r.random(256)
    for y in range(lip, 62):
        for x in range(int(l[y]), int(q[y]) + 1):
            s.img[y, x] = val + int(60 - y * .12 + straal[x] * 6 + rafel[x] * .9) % 6
    weg = ((s.img < ver + 3) & (xx >= 80) & (xx < 152) & (yy < 16)); s.img[weg] = kr + 3   # geen doorkijk naar de lucht tussen kruin, rots en water
    bos = puffs(160, [(x + r.uniform(-2, 2), 6 + r.uniform(-4, 3) + 3 * np.cos((x - 112) / 9), r.uniform(4, 8)) for x in np.arange(84, 146, 4.5) for _ in (0, 1)], 4, 1, 39, rough=.7)[:H]
    bos[lip + 5:] = 0                                   # struiken op de rand waar het water overheen komt
    s.img[bos > 0] = np.array([gr, gr + 1, gr + 2, kr + 3])[bos[bos > 0] - 1]
    # poel
    for y in range(58, 78):
        hw = 27 + 13 * np.sin((y - 56) / 22 * np.pi)
        for x in range(int(114 - hw - 6 * n[y, 30]), int(114 + hw * .72 + 6 * n[y, 90])):
            s.img[y, x] = val + (int(60 - y * .8 + n[y, x] * 7 - abs(x - 114) * .10)) % 6
    grond = np.array([60 + 3 * np.sin(x / 40.7 * 2 * np.pi / 6.283 + 1) + 4 * (wn(160, W, 16, 35)[5, x] - .5) + 3 * (r.random() - .5) for x in range(W)])
    d = yy - grond[None]
    schuim = np.zeros((H, W), bool)
    for _ in range(46):                                 # opspattend schuim aan de voet
        a, b, q_ = r.uniform(90, 140), 60 + r.normal(0, 1.6), r.uniform(1.6, 3.4)
        schuim |= (np.hypot(xx - a, (yy - b) * 1.2) < q_) & (s.img >= val) & (s.img < val + 6)
    s.img[schuim] = (val + (wn(160, W, 2.4, 41)[:H] * 12).astype(int) % 6)[schuim]
    vorm = fbm(160, W, 18, 36)[:H] * .7 + wn(160, W, 5.12, 37)[:H] * .3
    streep = (np.sin(yy * 1.9 - yy * yy * .008 + vorm * 7) > .55)
    g = np.clip(np.floor((1 - vorm) * 5.6 - 1.4 + (d < 3) * -.8), 0, 3).astype(int)
    g = np.where(streep & (vorm > .5), np.maximum(g - 1, 0), g)
    is_w = (s.img >= val) & (s.img < val + 6) & (yy > 56)
    s.img = np.where((d >= 0) & ~is_w, gras[clean(g + 1, 2) - 1], s.img)
    rand = is_w & ~np.roll(is_w, 1, 0) & (yy > 62)
    s.img[np.roll(is_w, 1, 0) & ~is_w & (yy > 60)] = st + 2
    for x, y, q_ in ((86, 67, 5), (92, 74, 7), (103, 79, 4), (84, 60, 4), (72, 62, 4), (66, 61, 3), (78, 63, 3), (150, 62, 4)):   # keien om de poel
        m = puffs(160, [(x, y, q_)], 4, 1, 40 + x, rough=.3)[:H]; m[int(y + q_ * .6):] = 0
        s.img[m > 0] = rots[m[m > 0] - 1]
    # stammen, lianen en kruinen aan de zijkanten
    for tx, w_, voet in ((14, 13, 74), (54, 8, 65), (214, 11, 72), (246, 15, 80), (186, 6, 62)):
        for y in range(0, voet + 3):
            c_ = tx + 2.5 * np.sin(y / 17 + tx); hw = w_ / 2 + max(0, y - voet + 9) ** 1.6 * .12
            for x in range(int(c_ - hw), int(c_ + hw) + 1):
                f = (x - c_) / hw + (n2[y, x % W] - .5) * .5
                s.img[y, x % W] = st + (0 if f < -.35 else 1 if f < .4 else 2) if n2[(y * 2) % H, x % W] < .74 or f > .3 else kr + 2
    cr = []
    for tx, ty, q_ in ((14, 8, 24), (54, 6, 17), (214, 7, 20), (246, 9, 25), (186, 3, 14), (76, -3, 12), (160, -3, 14)):
        for _ in range(11):
            a = r.uniform(0, 2 * np.pi)
            cr.append((tx + np.cos(a) * q_ * .95, ty + np.sin(a) * q_ * .55, q_ * r.uniform(.30, .48)))
    cr.sort(key=lambda q: q[1])
    t = puffs(160, [(x, y + 40, z) for x, y, z in cr], 5, 1, 27, rough=.75)[40:40 + H]
    s.img[:t.shape[0]][t > 0] = kr + t[t > 0] - 1
    for x0, dx, dip in ((20, 40, 16), (56, 24, 11), (196, 46, 18), (158, 40, 11)):
        for i in range(dx * 2):
            k = i / (dx * 2); x, y = int(x0 + dx * k), int(8 + dip * 4 * k * (1 - k))
            s.img[y, x % W] = kr + 3; s.img[y + 1, x % W] = kr + 4
            if i % 11 == 0:
                for j in range(int(r.integers(3, 9))):
                    s.img[y + 2 + j, (x + j % 2) % W] = kr + 1 + j % 2
    li = s.k([(186, 226, 112)], [(238, 196, 104)], [(74, 128, 106)])
    for p, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p, 900, 5, sd)
        for a, b in ((900, li), (901, gr), (902, st + 1), (903, kr + 3)): s.img[s.img == a] = b
        rand_ = (f < 1) & (np.roll(f, -1, 0) >= 1) | (f < 1) & (np.roll(f, -2, 0) >= 1) & (xx % 3 == 0)
        s.img[rand_ & (yy > p[1])] = kr + 1             # gras hangt over de rand
        top = f < .90
        s.img[top & (vorm > .62)] = li
        s.img[top & (vorm < .38)] = gr + 1
    v = np.zeros((160, W), int)
    for x, y, l_ in ((250, 84, 20), (6, 82, 20), (232, 110, 24), (150, 114, 18), (140, 92, 12)):
        for a in (-2.7, -2.2, -1.7, -1.3, -.9, -.4):
            frond(v, x, y, int(l_ * r.uniform(.75, 1.05)), a, 1)
    v = v[:H]; v[schijf(FOE) < 1.02] = 0
    s.img[v > 0] = kr + v[v > 0]
    # lichtjes: overdag stuifmeel in de zon, 's nachts vuurvliegjes die om de beurt gloeien
    vv = s.k([(246, 252, 206), (206, 232, 150), (152, 204, 98), (206, 232, 150)], [(255, 236, 170), (246, 200, 120), (204, 164, 86), (246, 200, 120)],
             [(250, 255, 150), (160, 196, 100), (30, 64, 70), (30, 64, 70)])
    s.kring(vv, 4, 20)
    for k in range(40):
        x, y = int(r.integers(1, 31)) * 8 + int(r.integers(1, 6)), int(r.integers(7, 14)) * 8 + int(r.integers(1, 6))
        if 82 < x < 148 and y < 80 or not np.isin(s.img[y // 8 * 8:y // 8 * 8 + 8, x // 8 * 8:x // 8 * 8 + 8], [*range(gr, gr + 3), li, *range(kr, kr + 5), *range(vv, vv + 4)]).all(): continue
        s.img[y, x] = vv + k % 4
        if k % 3 == 0: s.img[y, x + 1] = s.img[y + 1, x] = s.img[y + 1, x + 1] = vv + k % 4
    for ty in range(0, H, 8):                           # stam tegen gras: de lichtste stamkleur past daar niet in het palet
        for tx in range(0, W, 8):
            c = s.img[ty:ty + 8, tx:tx + 8]
            if ((c >= gr) & (c < gr + 3) | (c == li)).any(): c[c == st] = st + 1
    R = lambda b, n: list(range(b, b + n))
    s.paletten = [R(val, 6) + [ro_, ro_ + 1] + R(gr, 3) + [li, st + 1, st + 2, kr + 3], R(mist, 2) + R(ver, 3) + R(kr, 5) + R(st, 3) + [ro_, ro_ + 1],
                  R(gr, 3) + [li] + R(kr, 5) + R(vv, 4) + [st + 1, st + 2]]
    return s


# ================================================================ 3. Helado Heights: sneeuwbergen
def helado():
    s = Scene('helado')
    s.schaduw = [(158, 188, 222), (190, 140, 176), (76, 104, 162)]
    sk = s.k(*verloop([[(70, 132, 212), (140, 194, 236), (222, 238, 248)], [(84, 78, 156), (216, 128, 150), (255, 206, 160)], [(8, 14, 44), (18, 34, 78), (44, 72, 122)]], 6))
    lucht(s, sk, 6, 0, 58); s.img[8:14] = np.where(yy[8:14] < 13, sk, s.img[8:14])
    sl = [(150, 200, 238), (168, 210, 242), (190, 222, 246), (212, 234, 250)]
    av = [(196, 124, 164), (220, 142, 160), (240, 168, 164), (252, 196, 172)]
    # noorderlicht: overdag een hoge wolkensluier die nauwelijks beweegt
    au = s.k([sl[0], sl[1], sl[2], sl[3], sl[2], sl[1]], [av[0], av[1], av[2], av[3], av[2], av[1]],
             [(20, 54, 92), (30, 116, 116), (112, 232, 156), (84, 196, 176), (72, 126, 186), (56, 66, 140)])
    s.kring(au, 6, 12)
    x = np.arange(W)
    kr = 13 + 6 * np.sin(x * 2 * np.pi / W * 2 + .6) + 3 * np.sin(x * 2 * np.pi / W * 5)
    hoog = 9 + 4 * np.sin(x * 2 * np.pi / W * 3 + 2) + 5 * wn(160, W, 8, 3)[9]
    strook = wn(160, W, 4, 21)[4]
    for X in range(W):
        for Y in range(max(0, int(kr[X] - hoog[X])), int(kr[X]) + 3):
            if strook[X] * .9 + (kr[X] - Y) / (hoog[X] * 2.2) > 1.02: continue
            s.img[Y, X] = au + int(X / W * 24 + 2.2 * np.sin(X / W * 6 * np.pi) + (kr[X] - Y) * .10) % 6
    st = s.k([s.kleur[sk][0]], [s.kleur[sk][1]], [(236, 242, 255)])
    r = np.random.default_rng(8)
    for _ in range(110):
        X, Y = int(r.integers(1, 255)), int(r.integers(1, 26))
        if s.img[Y, X] == sk: s.img[Y, X] = st
    ber = s.k([(255, 255, 255), (222, 234, 250), (184, 206, 238), (148, 176, 222)], [(255, 226, 204), (246, 188, 180), (206, 146, 172), (158, 112, 162)], [(142, 166, 214), (104, 128, 184), (74, 96, 156), (52, 72, 130)])
    rk = s.k([(116, 118, 156), (78, 82, 126)], [(132, 84, 120), (88, 56, 100)], [(44, 54, 98), (28, 36, 74)])

    def rij(peaks, seed, base, lijn, rough, D, tilt):
        m, sh, al, z = relief(W, D, peaks, seed, base, tilt=tilt, rough=rough, sun=(-.8, .42, .42))
        m, sh, al = m[:H], sh[:H], al[:H]
        steil = wn(160, W, 6.4, seed + 3)[:H]
        rots = (sh < .27 + (steil - .5) * .5 - np.clip(yy - 36, 0, 30) * .016 - (wn(160, W, 3, 150)[:H] - .5) * .16) & (al > lijn)
        s.img[m] = np.where(rots, rk + tone(sh, 2, DI * 0 + .5, -.1, .5), ber + tone(sh, 4, DI * .5 + .25, .05, .98))[m]
    rij([(24, 26, 34, 44), (92, 30, 44, 48), (156, 26, 38, 40), (214, 28, 46, 50)], 110, 58, 5, 13, 60, .06)
    s.img[56:64] = np.where(s.img[56:64] < sk + 6, ber + 2, s.img[56:64])
    g1 = s.k([(240, 246, 253)], [(252, 210, 196)], [(124, 148, 200)])
    gras = np.array([ber, g1, ber + 1, ber + 2])
    top = 56 + 3.5 * np.sin(x * 2 * np.pi / W * 2) + 1.5 * np.sin(x * 2 * np.pi / W * 5)
    d = yy - top[None]
    n = fbm(160, W, 36, 140)[:H]
    golf = np.sin(np.clip(yy - 58, 0, None) ** .72 * 2.1 + n * 9 + np.sin(xx * 2 * np.pi / W * 3) * .8)          # sneeuwduinen
    g = np.clip(np.floor(1.55 - golf * 1.25 + (DI - .5) * .5), 0, 3).astype(int)
    s.img = np.where(d >= 0, gras[np.clip(g, 0, 2)], s.img)
    gn = s.k([(250, 253, 255), (204, 224, 244), (66, 128, 122), (40, 94, 102), (24, 62, 80)], [(255, 220, 200), (222, 164, 176), (108, 84, 104), (76, 58, 90), (50, 40, 72)], [(120, 144, 196), (84, 108, 164), (28, 60, 86), (20, 44, 70), (12, 28, 52)])
    p = np.full((160, W), -1)
    bomen = [(int(r.integers(4, 236)), int(r.integers(60, 68)), int(r.integers(10, 17))) for _ in range(24)] + [(13, 84, 40), (32, 78, 28), (98, 77, 27), (110, 71, 18)]
    for X, Y, h in sorted(bomen, key=lambda q: q[1]):
        if 112 < X: Y = min(Y, 60)
        pine(p, X, Y, h, 0, r)
    p = p[:H]; s.img[p >= 0] = gn + p[p >= 0]
    pl = s.k([(214, 236, 250), (132, 184, 224)], [(240, 200, 204), (168, 122, 168)], [(150, 180, 230), (60, 96, 156)])
    for q, sd in ((FOE, 9), (ME, 12)):                 # ijsplaten met krassen
        f = platform(s, q, 900, 5, sd)
        for a, b in ((900, ber), (901, pl), (902, pl + 1), (903, ber + 3)): s.img[s.img == a] = b
        s.img[(f < 1) & (np.roll(f, 1, 0) >= 1)] = pl + 1                     # blauwe ijsrand, anders valt hij weg in de sneeuw
        kras = (np.abs(((xx - q[0]) * .5 + (yy - q[1]) * 1.7) % 23 - 11) < .6) & (noise((H, W), 17, sd) > .5)
        s.img[(f < .88) & kras] = ber
        s.img[(f < .88) & np.roll(kras, 1, 0) & ~kras] = pl + 1
    R = lambda b, n: list(range(b, b + n))
    s.paletten = [R(au, 6) + R(sk, 3) + [st] + R(ber, 3) + R(rk, 2), R(sk + 2, 4) + R(ber, 4) + R(rk, 2) + R(gn, 5), R(ber, 4) + [g1] + R(pl, 2) + R(gn, 5) + R(rk, 2)]
    s.vlag = 1                                         # losse vlokken (sprites)
    return s


# ================================================================ 4. Kosmos: arena
def kosmos():
    """dag = gewoon, avond = laatste Pokemon van de tegenstander, nacht = gelijk aan dag"""
    s = Scene('kosmos')
    s.schaduw = [(34, 34, 88), (72, 26, 62), (34, 34, 88)]
    K = lambda a, b: s.k(a, b, a)
    ru = K([(12, 10, 38), (18, 16, 54), (26, 22, 70)], [(34, 6, 28), (48, 8, 34), (66, 12, 40)])
    ne = K([(38, 34, 104), (62, 48, 140), (100, 68, 176), (150, 104, 208)], [(96, 18, 48), (142, 30, 50), (192, 58, 52), (238, 112, 66)])
    n = fbm(160, W, 32, 60, 4)
    for y0, y1, sch in ((0, 26, 0), (26, 48, 120)):     # elke band zijn eigen stuk nevel, dat aan de randen oplost
        q = np.roll(n, sch, 1)[y0:y1]
        rand = np.minimum(np.arange(y1 - y0), np.arange(y1 - y0)[::-1])[:, None]
        v = q - np.clip(6 - rand, 0, 6) * .042 + (DI[y0:y1] - .5) * .045
        s.img[y0:y1] = np.where(v > .70, ne + 3, np.where(v > .63, ne + 2, np.where(v > .57, ne + 1, np.where(v > .52, ne, np.where(v > .42, ru + 1, ru)))))
    s.img[48:] = ru
    s4 = [(255, 255, 255), (196, 208, 255), (116, 128, 206), (196, 208, 255)]
    s5 = [(255, 255, 255), (255, 214, 170), (206, 100, 90), (255, 214, 170)]
    sb = K(s4, s5)
    s.kring(sb, 4, 16)
    for (a, b), m, sd in zip(((0, 26), (26, 47)), (54, 30), (1, 2)):
        sterren(s, m, a, b, sb, 4, sd)
    s.banden = [(0, 3), (26, 7), (48, 0)]
    # planeet: de horizon, met dampkring
    dk = K([(196, 246, 255), (92, 190, 244), (48, 112, 208)], [(255, 236, 180), (255, 152, 84), (206, 70, 60)])
    pn = K([(60, 116, 190), (48, 92, 168), (38, 70, 144), (28, 46, 108)], [(178, 66, 62), (150, 48, 58), (120, 36, 54), (84, 24, 48)])
    mx = np.minimum(np.abs(xx - 120), 256 - np.abs(xx - 120))
    boog = 50.3 + mx * mx / 1900
    d = yy - boog
    b1 = fbm(160, W, 64, 66)[:H]; b2 = wn(160, W, 10, 67)[:H]
    band = d * .058 + (b1 - .5) * 3.0 + (b2 - .5) * .8 + np.sin((yy + b1 * 26) * .42) * .5
    pv = pn + np.clip(np.floor(band + (DI - .5) * .5 + .4), 0, 3).astype(int)
    s.img = np.where(d >= 0, clean(pv + 1, 1) - 1, s.img)
    s.img = np.where((d >= 0) & (d < 1), dk, s.img); s.img = np.where((d >= 1) & (d < 2.4), dk + 1, s.img); s.img = np.where((d >= 2.4) & (d < 4.4 + DI), dk + 2, s.img)
    # lichtjes van steden op de nachtkant
    sterren_x = np.random.default_rng(4)
    # zwevende schijven: metaal, glas en een ring van lampen die rondloopt
    me = K([(206, 218, 246), (132, 146, 196), (66, 74, 126)], [(255, 222, 200), (196, 134, 134), (108, 62, 88)])
    gl = K([(52, 56, 116), (72, 84, 154)], [(92, 36, 74), (130, 58, 88)])
    lam = [(255, 255, 255), (140, 244, 255), (62, 182, 236), (42, 88, 158), (42, 88, 158), (46, 118, 190)]
    la2 = [(255, 255, 230), (255, 214, 110), (244, 142, 60), (150, 56, 62), (150, 56, 62), (196, 82, 58)]
    lp = K(lam, la2)
    s.kring(lp, 6, 8)
    for cx, cy, a, b in (FOE, ME):
        p = (cx, cy, a, b); f = schijf(p)
        schuif = lambda k: np.concatenate([np.full((k, W), 9.), f[:-k]])
        s.img[schuif(12) < .86] = pn + 3
        for k in range(7, 0, -1):
            m = schuif(k) < 1
            s.img[m] = me + (1 if k <= 2 else 2)
        hoek = np.arctan2((yy - cy) / b, (xx - cx) / a)
        seg = ((hoek + np.pi) / (2 * np.pi) * 48).astype(int)
        s.img[f < 1] = me + 1
        s.img[(f < 1) & (yy < cy - b * .3)] = me
        s.img[f < .93] = lp + (seg % 6)[f < .93]
        s.img[f < .84] = me + 2
        s.img[f < .80] = gl
        s.img[(f < .80) & ((f * 5).astype(int) % 2 == 1)] = gl + 1
        glim = np.abs((xx - cx) + (yy - cy) * 2.2 + 16) < 9
        s.img[(f < .80) & glim] = gl + 1
        s.img[(f < .47) & (f > .40)] = lp + (seg[(f < .47) & (f > .40)] // 2 + 3) % 6
    R = lambda b, n: list(range(b, b + n))
    s.paletten = [R(ru, 3) + R(ne, 4) + R(sb, 4) + R(dk, 3) + [pn], R(lp, 6) + R(me, 3) + R(gl, 2) + R(pn, 4), R(pn, 4) + R(dk, 3) + R(me, 3) + R(gl, 2) + R(ru, 3)]
    s.vlag = 2                                         # 'avond' = laatste Pokemon van de trainer, geen dag en nacht
    return s


# ================================================================ inpakken: drie paletten van 15, tegels, tilemap
def inpakken(s):
    kl = np.array(s.kleur, float)                      # n x 3 tijden x rgb
    afst_ = ((kl[:, None] - kl[None]) ** 2).sum(-1).max(-1).tolist()
    afst = lambda a, b: afst_[a][b]
    img = s.img.copy()
    vast = {k for r, _ in s.kringen for k in r}
    # gelijke kleuren in alle tijden samenvoegen (nooit in een kring)
    eerst = {}
    for i in range(len(kl)):
        key = kl[i].tobytes()
        if i in vast: continue
        if key in eerst: img[img == i] = eerst[key]
        else: eerst[key] = i
    tegels = [(ty, tx) for ty in range(H // 8) for tx in range(W // 8)]
    cel = lambda t: img[t[0] * 8:t[0] * 8 + 8, t[1] * 8:t[1] * 8 + 8]
    sets = {t: frozenset(np.unique(cel(t)).tolist()) for t in tegels}
    aantal = {}
    for t in tegels:
        c = cel(t)
        for k in np.unique(c): aantal[sets[t], int(k)] = aantal.get((sets[t], int(k)), 0) + int((c == k).sum())
    uniek = set(sets.values()); maxi = sorted((q for q in uniek if not any(q < o for o in uniek)), key=lambda q: (-len(q), sorted(q)))

    def om(q, p):
        """kosten en vertaling om kleurgroep q in palet p te krijgen"""
        lut, kost = {}, 0.
        for a in q - p:
            b = min((c for c in p if c not in vast), key=lambda c: afst(a, c), default=None)
            if b is None: return 9e18, {}
            lut[a] = b; kost += afst(a, b) * aantal.get((q, a), 0) * (4 if a in vast else 1)
        return kost, lut
    best = (0, [set(p) for p in s.paletten]) if s.paletten else None
    for p in s.paletten or []: assert len(set(p)) <= 15, (s.naam, len(set(p)))
    for poging in range(0 if s.paletten else 120):                          # willekeurige volgordes; wat niet past telt als kosten
        r = np.random.default_rng(poging)
        pals = [set(), set(), set()]
        for q in sorted(maxi, key=lambda q: -len(q) + r.random() * (poging % 5) * 2.5):
            past = [(len(p | q) - len(p), -len(p), i) for i, p in enumerate(pals) if len(p | q) <= 15]
            if past: pals[min(past)[2]] |= q
        kost = sum(min(om(q, p)[0] for p in pals) for q in uniek)
        if best is None or kost < best[0]: best = (kost, [set(p) for p in pals])
        if kost == 0: break
    pals, fout = best[1], 0
    for t in tegels:
        kost, lut = min((om(sets[t], p) for p in pals), key=lambda v: v[0])
        c = cel(t); oud = c.copy()
        for a, b in lut.items(): c[oud == a] = b; fout += int((oud == a).sum())
    pals = [sorted(p) for p in pals]
    plek = [{c: i + 1 for i, c in enumerate(p)} for p in pals]
    sheet, idx, kaart = [np.zeros((8, 8), np.uint8)], {}, np.zeros((32, 64), int)
    for t in tegels:
        c = cel(t); p = next(i for i in range(3) if set(np.unique(c).tolist()) <= set(pals[i]))
        q = np.vectorize(plek[p].get)(c).astype(np.uint8)
        for hf in (0, 1):
            for vf in (0, 1):
                z = q[::-1] if vf else q; z = z[:, ::-1] if hf else z
                if (z.tobytes()) in idx: break
            else: continue
            break
        else:
            hf = vf = 0; idx[q.tobytes()] = len(sheet); sheet.append(q); z = q
        e = idx[z.tobytes()] | hf << 10 | vf << 11 | (p + 2) << 12
        kaart[t[0], t[1]] = kaart[t[0], t[1] + 32] = e
    for y in range(14, 32): kaart[y] = kaart[0] if y > 24 else kaart[13]     # schudden: randen doortrekken
    os.makedirs(OUT, exist_ok=True)
    assert len(sheet) <= 640, len(sheet)
    vel = np.zeros((-(-len(sheet) // 16) * 8, 128), np.uint8)
    for i, t in enumerate(sheet): vel[i // 16 * 8:i // 16 * 8 + 8, i % 16 * 8:i % 16 * 8 + 8] = t
    b = Image.fromarray(vel, 'P'); b.putpalette([v for i in range(16) for v in (i * 17,) * 3]); b.save(f'{OUT}/{s.naam}.png', bits=4)
    np.concatenate([kaart[:, :32], kaart[:, 32:]]).astype('<u2').tofile(f'{OUT}/{s.naam}_map.bin')
    waar = {}
    for i, p in enumerate(pals):
        for c in p: waar.setdefault(c, []).append(i * 16 + plek[i][c])
    print(f'{s.naam}: {len(sheet)} tegels, kleuren {[len(p) for p in pals]}, vervangen pixels {fout}')
    return img, pals, waar


def maak(f):
    s = f()
    return s, inpakken(s)


def main():
    prev = sys.argv[1] if len(sys.argv) > 1 else None
    o = ['// Gemaakt door tools/grounded/gevechtsachtergronden.py; niet met de hand aanpassen.']
    tab = []
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        klaar = list(ex.map(maak, SCENES))
    for s, (img, pals, waar) in klaar:
        kl = np.array(s.kleur)
        if prev:
            for t, nm in enumerate(('dag', 'avond', 'nacht')):
                Image.fromarray(kl[:, t].astype(np.uint8)[img][:, :240]).resize((720, 336), 0).save(f'{prev}/{s.naam}_{nm}.png')
        N = s.naam.capitalize()
        o.append(f'static const u32 sFuBgTiles_{N}[] = INCGFX_U32("graphics/battle_environment/fu/{s.naam}.png", ".4bpp.smol");')
        o.append(f'static const u32 sFuBgMap_{N}[] = INCGFX_U32("graphics/battle_environment/fu/{s.naam}_map.bin", ".smolTM");')
        o.append(f'static const u16 sFuBgPal_{N}[3][48] =\n{{')
        for t in range(3):
            r = []
            for p in pals: r += [0] + [rgb15(kl[c, t]) for c in p] + [0] * (15 - len(p))
            o.append('    {' + ', '.join('0x%04X' % v for v in r) + '},')
        o.append('};')
        # een kring kan in meer paletten staan: dan per palet een eigen (gelijklopende) kring
        kr = []
        for r, tempo in s.kringen:
            for p in range(3):
                q = [next((w for w in waar.get(c, []) if w // 16 == p), 0) for c in r]
                if any(q): kr.append((q, r, tempo))
        # kleuren van een kring die een palet niet nodig heeft ontbreken daar: de bron is daarom altijd de hele kring
        o.append(f'static const struct FuBgCycle sFuBgCycles_{N}[] =\n{{')
        for q, r, tempo in kr:
            f = lambda t: '{' + ', '.join('0x%04X' % rgb15(kl[c, t]) for c in r) + '}'
            o.append(f'    {{ .count = {len(r)}, .speed = {tempo}, .slot = {{{", ".join(map(str, q))}}}, .color = {{{f(0)}, {f(1)}, {f(2)}}} }},')
        o.append('    { .count = 0 },\n};')
        bd = s.banden or [(0, 0)]
        tab.append(f'    [FU_BG_{s.naam.upper()}] =\n    {{\n        .tiles = sFuBgTiles_{N}, .map = sFuBgMap_{N}, .pal = sFuBgPal_{N}, .cycles = sFuBgCycles_{N},\n'
                   f'        .bandCount = {len(bd)}, .bands = {{{", ".join("{%d, %d}" % b for b in bd)}}}, .flags = {s.vlag}, .shadow = {{{", ".join("0x%04X" % rgb15(c) for c in s.schaduw)}}},\n    }},')
    o.append('static const struct FuBgScene sFuBgScenes[FU_BG_COUNT] =\n{\n' + '\n'.join(tab) + '\n};\n')
    open(f'{REPO}/src/data/fu_battle_bg.h', 'w').write('\n'.join(o))


SCENES = (salterra, jungle, helado, kosmos)
if __name__ == '__main__':
    main()
