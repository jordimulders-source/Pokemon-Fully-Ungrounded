#!/usr/bin/env python3
"""Fully Ungrounded: levende gevechtsachtergronden (src/fu_battle_bg.c, uitleg docs/concept/GEVECHTSACHTERGRONDEN.md).

Elke scene tekent één beeld van 256x112 (loopt horizontaal rond) in 'betekenis-kleuren': elke kleur heeft een waarde voor dag, avond en
nacht. Beweging kost geen tegels: kleurkringen (`kring`) en banden die per beeldlijn schuiven of rimpelen (`banden`).
Kleur 0 (`L`) krijgt per beeldlijn een eigen tint uit `helling`: echte verlopen in lucht, water en grond.
Vaste regels voor elke scene: horizon op lijn 48, licht van linksboven, platforms met dezelfde vorm, dikte en schaduw, en niets staat
half achter of voor een platform.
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
L = 0                                                   # kleurnummer van het verloop
HOR = 48
FOE, ME = (176, 66, 62, 13), (64, 116, 66, 15)          # platforms: midden x, y, halve breedte, halve hoogte
yy, xx = np.mgrid[0:H, 0:W]
DI = BAYER[yy % 4, xx % 4]


class Scene:
    def __init__(s, naam):
        s.naam, s.kleur, s.kringen, s.banden, s.vlag = naam, [((255, 0, 255),) * 3], [], [], 0
        s.helling = []                                 # (lijn, dag, avond, nacht); twee op dezelfde lijn kan niet: neem lijn en lijn + 1
        s.spiegel = (0, 0, 0, 0)                       # as (pixels onder de voeten), van lijn, tot lijn, sterkte 0-16
        s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3)     # vx, vy (zestiende pixels), soort (0 vlok, 1 blad, 2 stof), aantal, kleur
        s.bundel = [(0, 0, 0)] * 3
        s.img = np.zeros((H, W), int)
        s.paletten = None                             # drie lijsten kleurnummers; None = zelf laten zoeken
        s.schaduw = None                               # kleur van de schaduw onder zwevers, per tijd

    def k(s, dag, avond, nacht):
        """reeks kleuren (drie even lange lijsten); geeft het eerste nummer"""
        n = len(s.kleur)
        assert len(dag) == len(avond) == len(nacht), s.naam
        s.kleur += [tuple(tuple(int(v) for v in c) for c in q) for q in zip(dag, avond, nacht)]
        return n

    def verloop(s, t):
        """kleur per beeldlijn (112 x 3) op tijd t, zoals BuildRamp in de game"""
        y = np.array([h[0] for h in s.helling], float); c = np.array([h[1 + t] for h in s.helling], float) / 8.23
        f = np.stack([np.interp(np.arange(H), y, c[:, i]) for i in range(3)], 1)
        return np.clip(np.floor(f + .5), 0, 31) * 8.23

    def kring(s, eerste, n, tempo):
        s.kringen.append((list(range(eerste, eerste + n)), tempo))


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


# ================================================================ gedeeld
def bergkam(s, pieken, seed, voet, D, ruw, tilt, sneeuw, rots, grens, lijn=0):
    """bergen met licht van linksboven; geeft masker en beeld (sneeuw: 4 of 3 kleuren, rots: 3 of 2)"""
    m, sh, al, z = relief(W, D, pieken, seed, voet, tilt=tilt, rough=ruw, sun=(-.8, .42, .42))
    m, sh, al = m[:H], sh[:H], al[:H]
    m &= yy < voet
    n = wn(160, W, 6.4, seed + 3)[:H]
    kaal = (sh < .30 + (n - .5) * .5) & (al > lijn) if grens is None else al < grens + (n - .5) * 7
    b = np.where(kaal, rots[1] and rots[0] + tone(sh, rots[1], DI * 0 + .5, .0, .9), sneeuw[0] + tone(sh, sneeuw[1], DI * 0 + .5, .05, .98))
    return m, clean(b + 1, 1) - 1


def platform(s, p, pl, seed, e=None, dik=5):
    """pl = (rand in het licht, vlak, zijkant, schaduw op de grond); seed None = strakke rand"""
    cx, cy, a, b = p
    ang = np.arctan2((yy - cy) / b, ((xx - cx + 128) % W - 128) / a)
    n = noise((64, 256), 14, seed or 1, True)[20]
    f = schijf(p) / (1 + (n[((ang + np.pi) / (2 * np.pi) * 255).astype(int)] - .5) * (.10 if seed else 0))
    laag = lambda k: np.concatenate([np.full((k, W), 9.), f[:-k]]) if k else f
    s.img[laag(dik + 3) < 1.03] = pl[3]
    for k in range(dik, 0, -1): s.img[laag(k) < 1] = pl[2]
    s.img[f < 1] = pl[1]
    s.img[(f < 1) & (f > .93) & (yy < cy + b * .55)] = pl[0]
    if e is not None:
        s.img[(f < .9) & (e < 1.1)] = pl[2]
        s.img[(f < .9) & (np.roll(e, 1, 0) < 1.1) & (e >= 1.1)] = pl[0]
    return f


# ================================================================ 1. Salterra: de zoutvlakte onder een laag water, een spiegel
def salterra():
    s = Scene('salterra')
    s.schaduw = [(150, 168, 206), (150, 100, 140), (62, 76, 132)]
    s.helling = [(0, (44, 104, 206), (58, 48, 128), (6, 8, 38)), (22, (112, 178, 236), (176, 88, 138), (20, 28, 84)), (38, (190, 226, 244), (248, 158, 120), (48, 62, 130)),
                 (47, (240, 246, 240), (255, 220, 150), (92, 106, 170)), (48, (216, 234, 240), (250, 204, 144), (78, 92, 156)), (60, (158, 204, 234), (226, 134, 120), (38, 50, 114)),
                 (80, (92, 156, 220), (148, 76, 132), (18, 26, 78)), (95, (58, 116, 202), (72, 56, 128), (10, 14, 52)), (111, (48, 102, 190), (62, 48, 118), (8, 12, 46))]
    def bij(y, t): return tuple(int(np.interp(y, [h[0] for h in s.helling], [h[1 + t][i] for h in s.helling])) for i in range(3))
    st = s.k([bij(y, 0) for y in (4, 12, 21)], [bij(y, 1) for y in (4, 12, 21)], [(255, 255, 255), (222, 230, 255), (176, 190, 240)])
    w = s.k([(255, 255, 255), (228, 240, 252), (186, 208, 238)], [(255, 226, 180), (244, 164, 150), (178, 104, 144)], [(98, 112, 172), (70, 84, 144), (46, 58, 114)])
    ro = s.k([(190, 154, 170), (154, 122, 158), (118, 98, 146)], [(206, 104, 112), (150, 72, 108), (100, 50, 98)], [(78, 82, 136), (56, 60, 112), (36, 40, 86)])
    sn = s.k([(255, 255, 255), (212, 224, 246)], [(255, 220, 180), (228, 150, 156)], [(166, 180, 226), (112, 128, 186)])
    r = np.random.default_rng(3)
    s.img[:] = L
    for k in range(64):
        x, y = int(r.integers(1, 255)), int(r.integers(1, 26)); s.img[y, x] = st + (0 if y < 8 else 1 if y < 17 else 2)
    wolken(s, [(34, 9, 25, 8), (122, 9, 34, 8), (208, 9, 21, 7)], 0, 11, w, 5)
    wo = (s.img >= w) & (s.img < w + 3)
    s.img[wo & (sum(np.roll(wo, q, 1).astype(int) for q in range(-4, 5)) < 6)] = L      # geen losse blokjes naast een wolk
    m, berg = bergkam(s, [(44, 26, 21, 46), (112, 34, 13, 36), (172, 24, 19, 42), (232, 30, 15, 38)], 43, HOR + 3, 56, 6, .05, (sn, 2), (ro, 3), 10.5)
    m &= (yy >= 22) & (yy < HOR)
    s.img[m] = berg[m]
    for q in range(3):                                  # geen losse rotspixels op de sneeuwrand tegen de lucht
        rand = m & ~np.roll(m, 1 + q, 0) & (s.img >= ro) & (s.img < ro + 3) & ((np.roll(s.img, -1, 0) >= sn) | (np.roll(s.img, -2, 0) >= sn) | (np.roll(s.img, -3, 0) >= sn)) & (yy < 42)
        s.img[rand] = sn
    s.img[HOR - 1] = np.where(m[HOR - 1], sn, s.img[HOR - 1])      # oeverlijn van zout
    # spiegel: dezelfde tegels op hun kop, met een eigen palet
    n0 = len(s.kleur)
    dof = lambda c, t: tuple(int(v * .52 + q * .48) for v, q in zip(c, [(128, 180, 228), (196, 112, 126), (26, 36, 94)][t]))
    s.kleur += [tuple(dof(c[t], t) for t in range(3)) for c in s.kleur[1:n0]]
    s.img[48:96] = np.where(s.img[47::-1] == L, L, s.img[47::-1] + n0 - 1)
    for y in range(50, 68, 2):                          # rimpels breken het spiegelbeeld
        gat = wn(160, W, 9, 60 + y)[y] > (.62 - (y - 50) * .012); s.img[y, gat] = L
    # zout: korst vooraan, platen, en losse eilandjes in de verte
    g = s.k([(255, 255, 255), (238, 243, 251), (208, 220, 240), (166, 184, 220)], [(255, 236, 212), (250, 208, 188), (214, 154, 164), (150, 98, 140)], [(158, 174, 226), (128, 144, 200), (92, 106, 164), (52, 62, 116)])
    sd_ = s.k([(92, 138, 200)], [(118, 72, 126)], [(22, 28, 74)])
    gl = s.k([(255, 255, 255), (226, 242, 250), (170, 210, 238), (226, 242, 250)], [(255, 248, 216), (252, 210, 160), (222, 142, 128), (252, 210, 160)], [(230, 238, 255), (126, 146, 206), (50, 64, 126), (126, 146, 206)])
    n = fbm(160, W, 40, 19)[:H]; e, idn = voronoi((xx - 128) * 1. + 4000, (yy - 40) * 2.6, 26., 8, 26. * 999)
    oever = 98 + (n[100] - .5) * 9 + 60 / (1 + np.exp((np.arange(W) - 146) / 6.)) + 60 / (1 + np.exp((250. - np.arange(W)) / 3))   # het eigen platform staat vrij in het water
    d = yy - oever[None]
    kor = np.where((idn * 7919 % 101) / 101 > .55, g + 1, g)
    kor = np.where((e < 1.3), g + 3, np.where(np.roll(e, 1, 0) < 1.3, g, kor)); kor = np.where((d < 2) , g + 2, kor); kor = np.where((d >= 2) & (d < 3), g, kor)
    s.img = np.where(d >= 0, kor, s.img)
    for X, Y, b in ((26, 58, 11), (78, 63, 17), (58, 54, 9), (12, 76, 16), (70, 79, 12)):   # zoutkoekjes: licht bovenvlak, schaduwrand
        for q, c, dy in ((1., g + 2, 1.5), (1., g + 3, 2.6)): s.img[((xx - X) / b) ** 2 + ((yy - Y - dy) / (b * .20)) ** 2 < 1] = c
        s.img[((xx - X) / b) ** 2 + ((yy - Y) / (b * .20)) ** 2 < 1] = g + 1
        s.img[((xx - X + 1) / b) ** 2 + ((yy - Y + .7) / (b * .20)) ** 2 < .72] = g
    r = np.random.default_rng(11)
    for k in range(90):
        x, y = int(r.integers(2, 250)), int(r.integers(HOR + 2, 97)); l_ = 1 + (y > 58) + (y > 74) * 2
        if (s.img[y, x - 1:x + l_ + 1] == L).all() and schijf(FOE, 5)[y, x] > 1: s.img[y, x:x + l_] = gl + k % 4
    s.kring(gl, 4, 12)
    ep, _ = voronoi(xx + 4000., yy * 2.1, 17., 31, 17. * 999)
    for p in (FOE, ME): platform(s, p, (g, g + 1, g + 2, sd_), 9, ep)
    s.banden = [(0, 4, 0), (16, 0, 0), (48, 0, 1), (53, 0, 0), (86, 4, 2), (96, 0, 0)]
    R = lambda b, n: list(range(b, b + n))
    s.paletten = [R(1, n0 - 1), R(n0, n0 - 1) + R(g, 3), R(g, 4) + R(gl, 4) + [sd_] + R(n0 + 3, 3), R(g, 4) + R(n0 + 6, 5) + R(gl, 4) + [sd_]]
    s.spiegel = (9, 86, 112, 7)
    s.deeltjes = (14, 1, 2, 9, [(255, 255, 255), (255, 232, 190), (190, 206, 255)])
    return s


# ================================================================ 2. Jungle: waterval met lichtbundels
def jungle():
    s = Scene('jungle')
    s.schaduw = [(74, 138, 70), (118, 90, 58), (22, 52, 60)]
    # achter de bomen gloeit het licht; op de grond loopt het gras van licht ver weg naar donker dichtbij
    s.helling = [(0, (246, 252, 206), (255, 232, 160), (74, 108, 150)), (20, (206, 240, 190), (255, 190, 128), (52, 84, 130)), (47, (136, 204, 160), (220, 136, 108), (28, 54, 96)),
                 (48, (178, 222, 104), (228, 186, 96), (58, 112, 98)), (76, (134, 194, 84), (184, 144, 78), (42, 86, 84)), (111, (88, 156, 70), (134, 104, 64), (26, 60, 68))]
    ver = s.k([(122, 188, 138), (88, 158, 122), (62, 128, 106)], [(190, 130, 100), (146, 100, 94), (106, 76, 86)], [(34, 68, 92), (24, 52, 78), (18, 40, 64)])
    kr = s.k([(156, 212, 88), (100, 170, 76), (58, 130, 70), (34, 96, 66), (20, 66, 58)], [(232, 174, 82), (172, 126, 70), (116, 94, 66), (74, 70, 62), (46, 48, 56)],
             [(52, 104, 96), (34, 78, 82), (22, 56, 68), (14, 40, 56), (10, 26, 42)])
    st = s.k([(158, 120, 84), (110, 80, 66), (70, 50, 54)], [(180, 110, 76), (116, 70, 62), (68, 44, 52)], [(54, 60, 80), (36, 40, 60), (20, 24, 42)])
    ro = s.k([(184, 176, 156), (134, 126, 120), (90, 84, 92)], [(214, 160, 126), (150, 106, 98), (96, 70, 80)], [(86, 100, 132), (56, 66, 96), (34, 42, 68)])
    val = s.k(*[[a, b, c, d, c] for a, b, c, d in ([(255, 255, 255), (222, 242, 252), (180, 220, 244), (140, 194, 232)],
                                                      [(255, 246, 224), (252, 214, 180), (232, 176, 158), (196, 138, 148)], [(178, 212, 250), (128, 168, 224), (88, 126, 192), (62, 94, 160)])])
    s.kring(val, 5, 5)
    rim = s.k([(196, 232, 244), (118, 188, 214), (92, 168, 200), (84, 160, 192)], [(248, 208, 176), (196, 142, 144), (172, 120, 132), (162, 112, 128)], [(140, 176, 226), (66, 100, 160), (48, 78, 138), (42, 70, 128)])
    s.kring(rim, 4, 9)
    sc = s.k([(255, 255, 255), (196, 226, 242)], [(255, 246, 224), (240, 194, 170)], [(196, 222, 252), (114, 152, 212)])
    gr = s.k([(190, 230, 112), (90, 156, 74), (62, 126, 66), (164, 214, 98)], [(244, 202, 108), (142, 110, 68), (108, 86, 62), (216, 174, 92)], [(76, 134, 108), (30, 68, 74), (20, 50, 62), (60, 114, 98)])
    s.img[:] = L
    r = np.random.default_rng(5)
    c = [(k * 19 + r.uniform(-6, 6), 33 + r.uniform(-8, 4), r.uniform(8, 13)) for k in range(14)]
    c += [(x + 8, y + 13, q * .8) for x, y, q in c]
    c.sort(key=lambda q: q[1])
    t = puffs(160, c, 3, 1, 25, rough=.6)[:H]; t[HOR + 2:] = 0
    s.img[t > 0] = ver + t[t > 0] - 1
    # gras
    n = fbm(160, W, 14, 31)[:H]; n2 = wn(160, W, 5.12, 32)[:H]
    grond = np.array([HOR + 1.5 * np.sin(x / 40.7) * np.sin(x * np.pi / W) + 2 * (wn(160, W, 16, 35)[5, x] - .5) - 2 * (r.random() ** 3) for x in range(W)])
    d = yy - grond[None]
    vorm = fbm(160, W, 18, 36)[:H] * .65 + wn(160, W, 5.12, 37)[:H] * .35
    g = np.where(vorm > .64, gr + 3, np.where(vorm < .36, gr + 1, L)); g = np.where((vorm < .26), gr + 2, g)
    spriet = (wn(160, W, 2.6, 52)[:H] > .80) & (d > 5); g = np.where(spriet & (np.roll(spriet, 1, 0) == False), gr, g)   # losse sprieten in het licht
    g = np.where((d < 3) & (n2 > .4), gr, g)
    s.img = np.where(d >= 0, g, s.img)
    # rotswand met waterval, helemaal links van het platform
    mid = 87
    lip = 13
    l = mid - 13 + (n[:, 10] - .5) * 7 - yy[:, 0] * .08; q = mid + 9 + (n[:, 60] - .5) * 7 + yy[:, 0] * .06
    voetr = 60.5 + 5.5 * wn(160, W, 5, 71)[9] + 2 * (np.arange(W) % 3 == 1)   # grillige voet, loopt door tot achter de poelrand
    for y in range(lip - 5, 68):
        for x in range(int(l[y] - 11 - y * .10), int(q[y] + 7 + y * .04)):
            rand = min(x - (l[y] - 11 - y * .10), (q[y] + 7 + y * .04) - x)
            if rand < 3.5 * n2[y, x] or y > voetr[x] - 1.6 * max(0, 3 - rand) or (x < 56 and y > 47): continue
            f = n2[y, x] * .6 + n[y, x] * .55 + (.15 if (y + int(7 * n[y, x])) % 9 < 3 else 0) + (.14 if x < mid else -.05) - (.16 if (y + int(7 * n[y, x])) % 9 > 6 else 0)
            s.img[y, x] = ro if f > .72 else ro + 1 if f > .50 else ro + 2
    straal = np.repeat(r.random(256), r.integers(1, 4, 256))[:256]; rafel = r.random(256)
    for _ in range(34): r.uniform(), r.normal(), r.uniform()   # houdt de rest van het beeld (bomen, bladeren) gelijk
    # poel: rustig water, met kringen die vanaf de inslag naar buiten lopen en steeds verder uit elkaar liggen
    ix, iy = int(l[59] + q[59]) // 2, 64                # waar het water inslaat
    br = (q[59] - l[59]) / 2                            # halve breedte van het water: het volle gordijn van ronde 1 (Jordi, 30 dec)
    oever = np.sqrt(((xx - ix + 5) / 23.5) ** 2 + ((yy - 69) / 10.5) ** 2) + (n - .5) * .22
    poel = (oever < 1) & (yy >= 59)
    ver_ = np.sqrt((xx - ix) ** 2 + ((yy - iy) * 2.3) ** 2)  # afstand tot de inslag, plat gezien
    s.img[poel] = (rim + np.floor(400 - np.sqrt(ver_ + 1) * 2.7 + (n2 - .5) * .5).astype(int) % 4)[poel]
    s.img[np.roll(poel, 1, 0) & ~poel & (yy > 62)] = ro + 2
    # het vallende water: strengen die naar beneden toe versnellen (steeds langere strepen)
    voet_ = iy + 1 - 3.5 * np.abs((np.arange(W) - ix) / br) ** 2
    lr, qr = [np.array([f_(a_[np.clip(np.arange(y - 3, y + 4), lip, 59)]) for y in range(H)]) for f_, a_ in ((np.max, l), (np.min, q))]   # gladde zijkant, geen losse spatten op de rots
    boven = lip + np.round(2.5 * np.abs((np.arange(W) - ix) / br) ** 2 + (straal > .6))                                                       # het water buigt over de rotsrand
    for y in range(lip, 67):
        for x in range(int(lr[y]), int(qr[y]) + 1):
            if boven[x] <= y < voet_[x] + 1: s.img[y, x] = val + int(60 - np.sqrt(y - lip + 3) * 1.1 + straal[x] * 5 + rafel[x] * .9) % 5
    # schuim: een kolkende rand waar het water de poel raakt, daaromheen losse vlokken op het water
    r2 = np.random.default_rng(12)
    bol = [(ix + u * (br - 1), voet_[int(ix + u * (br - 1))] + r2.uniform(-1.4, 1.6), r2.uniform(2.0, 3.6) * (1.15 - .3 * abs(u))) for u in np.linspace(-1, 1, 21)]
    bol.sort(key=lambda b_: b_[1])
    for a, b, q_ in bol:
        w_ = np.hypot(xx - a, (yy - b) * 1.25)
        s.img[(w_ < q_) & (yy > 56)] = sc + 1
        s.img[(np.hypot(xx - a + .5, (yy - b + .8) * 1.25) < q_ * .78)] = sc
    kolk = np.isin(s.img, (sc, sc + 1)) & (wn(160, W, 2.2, 44)[:H] > .66)
    s.img[kolk] = (val + (wn(160, W, 2.4, 41)[:H] * 17).astype(int) % 5)[kolk]
    vlok = np.zeros((H, W), bool)                        # platte vlokken: een beeldlijn hoog, twee of drie breed
    for _ in range(26):
        x, y, b = int(r2.integers(ix - 22, ix + 21)), int(r2.integers(65, 74)), int(r2.integers(1, 4))
        if br + 2 < ver_[y, x] < 25 and not vlok[y - 1:y + 2, x - 1:x + b + 1].any(): vlok[y, x:x + b] = True
    vlok &= poel & ~np.isin(s.img, (sc, sc + 1))
    s.img[vlok] = sc
    for x, y, q_ in ((66, 63, 5), (61, 70, 4), (70, 78, 6), (84, 81, 4), (95, 77, 5), (103, 68, 3)):
        m = puffs(160, [(x, y, q_)], 3, 1, 40 + x, rough=.3)[:H]; m[int(y + q_ * .6):] = 0
        s.img[m > 0] = ro + m[m > 0] - 1
    for a_, b_ in ((56, 64), (96, 112)): s.img[72:80, a_:b_][np.isin(s.img[72:80, a_:b_], range(gr, gr + 4))] = L      # rond de poel effen gras: anders past het palet niet
    # stammen: dichtbij links, dunne in de verte rechts (voet boven het platform)
    for tx, w_, voet in ((166, 5, 49), (204, 6, 50), (143, 4, 48), (226, 4, 48), (16, 14, 76), (43, 8, 60)):
        for y in range(0, voet + 3):
            c_ = tx + 2.5 * np.sin(y / 17 + tx); hw = w_ / 2 + max(0, y - voet + w_ * .7) ** 1.6 * .12
            for x in range(int(c_ - hw), int(c_ + hw) + 1):
                f = (x - c_) / hw + (n2[y, x % W] - .5) * .5
                s.img[y, x % W] = (st + (0 if f < -.35 else 1 if f < .4 else 2)) if w_ > 6 else ver + (1 if f < 0 else 2)
    # kruinen bovenaan
    cr = []
    for tx, ty, q_ in ((14, 5, 22), (50, 3, 15), (92, 2, 15), (122, -3, 12), (156, -3, 14), (200, -1, 18), (240, 3, 20)):
        for _ in range(11):
            a = r.uniform(0, 2 * np.pi); cr.append((tx + np.cos(a) * q_ * .95, ty + np.sin(a) * q_ * .50, q_ * r.uniform(.30, .48)))
    cr.sort(key=lambda q: q[1])
    t = puffs(160, [(x, y + 40, z) for x, y, z in cr], 5, 1, 27, rough=.75)[40:40 + H]
    s.img[:t.shape[0]][t > 0] = kr + t[t > 0] - 1
    for x0, dx, dip in ((20, 34, 14), (118, 40, 12), (190, 46, 15)):
        for i in range(dx * 2):
            k = i / (dx * 2); x, y = int(x0 + dx * k), int(6 + dip * 4 * k * (1 - k))
            s.img[y, x % W] = kr + 3; s.img[y + 1, x % W] = kr + 4
            if i % 13 == 0:
                for j in range(int(r.integers(3, 8))): s.img[y + 2 + j, (x + j % 2) % W] = kr + 2
    for p, sd in ((FOE, 9), (ME, 12)):
        s.img[(schijf(p, 2) < 1.05) & (yy < p[1])] = gr + 1        # donkere achterrand: het platform komt los van het gras
        f = platform(s, p, (gr, gr + 3, st + 1, kr + 3), sd)
        hang = (f < 1) & (np.roll(f, -1, 0) >= 1) | (f < 1) & (np.roll(f, -2, 0) >= 1) & (xx % 3 == 0)
        top = f < .90
        s.img[top & spriet & ~np.roll(spriet, 1, 0)] = gr
        s.img[hang & (yy > p[1])] = gr + 1              # gras hangt over de rand
    v = np.zeros((160, W), int)
    for x, y, l_ in ((4, 86, 18), (226, 110, 22), (152, 111, 16)):
        for a in (-2.7, -2.2, -1.7, -1.3, -.9, -.4): frond(v, x, y, int(l_ * r.uniform(.75, 1.05)), a, 1)
    v = v[:H]; v[schijf(FOE, 4) < 1.02] = 0; v[schijf(ME, 3) < 1.02] = 0
    s.img[v > 0] = kr + v[v > 0]
    vv = s.k([(250, 255, 210), (214, 236, 150), (150, 204, 92), (214, 236, 150)], [(255, 240, 176), (250, 206, 122), (196, 154, 82), (250, 206, 122)], [(250, 255, 150), (160, 196, 100), (40, 84, 82), (40, 84, 82)])
    s.kring(vv, 4, 20)
    vrij = [L, gr, gr + 1, gr + 2, *range(vv, vv + 4)]
    for k in range(60):
        x, y = int(r.integers(1, 31)) * 8 + int(r.integers(1, 6)), int(r.integers(7, 14)) * 8 + int(r.integers(1, 6))
        if not np.isin(s.img[y // 8 * 8:y // 8 * 8 + 8, x // 8 * 8:x // 8 * 8 + 8], vrij).all(): continue
        s.img[y, x] = vv + k % 4
        if k % 3 == 0: s.img[y, x + 1] = s.img[y + 1, x] = s.img[y + 1, x + 1] = vv + k % 4
    s.img[16:48, 104:112][np.isin(s.img[16:48, 104:112], (ver + 1, ver + 2))] = ver    # struik naast de rots: anders past het palet niet
    s.banden = [(0, 0, 0)]
    s.vlag = 2
    s.bundel = [(255, 248, 184), (255, 206, 120), (120, 160, 224)]
    s.deeltjes = (6, 5, 1, 5, [(150, 210, 90), (240, 176, 84), (80, 140, 116)])
    return s


# ================================================================ 3. Helado Heights: sneeuwbergen
def helado():
    s = Scene('helado')
    s.schaduw = [(158, 192, 226), (190, 140, 176), (70, 100, 160)]
    s.helling = [(0, (40, 100, 200), (66, 54, 140), (4, 8, 34)), (24, (116, 184, 242), (206, 108, 150), (14, 32, 78)), (47, (255, 240, 222), (255, 206, 162), (52, 92, 140)),
                 (48, (252, 254, 255), (255, 232, 212), (154, 180, 226)), (74, (236, 244, 253), (250, 206, 196), (118, 144, 202)), (111, (206, 224, 246), (222, 164, 178), (80, 104, 168))]
    s.img[:] = L
    x = np.arange(W)
    lk = lambda y, t: tuple(int(np.interp(y, [h[0] for h in s.helling], [h[1 + t][i] for h in s.helling])) for i in range(3))
    st = s.k([lk(6, 0), lk(18, 0)], [lk(6, 1), lk(18, 1)], [(255, 255, 255), (196, 210, 250)])
    r = np.random.default_rng(8)
    for _ in range(60):
        X, Y = int(r.integers(1, 255)), int(r.integers(1, 28)); s.img[Y, X] = st + (Y > 12)
    sl = [(150, 200, 238), (176, 214, 244), (206, 230, 249), (236, 246, 253)]; av = [(200, 120, 164), (226, 142, 160), (246, 172, 164), (255, 204, 178)]
    au = s.k([sl[0], sl[1], sl[2], sl[3], sl[2], sl[1]], [av[0], av[1], av[2], av[3], av[2], av[1]], [(18, 60, 96), (30, 128, 122), (128, 244, 164), (84, 208, 180), (76, 130, 196), (70, 66, 150)])
    s.kring(au, 6, 12)
    kr = 12 + 4 * np.sin(x * 2 * np.pi / W * 2 + .6) + 2 * np.sin(x * 2 * np.pi / W * 5)
    hoog = 9 + 3 * np.sin(x * 2 * np.pi / W * 3 + 2) + 4 * wn(160, W, 8, 3)[9]
    strook = wn(160, W, 4, 21)[4]
    for X in range(W):
        for Y in range(max(0, int(kr[X] - hoog[X])), int(kr[X]) + 3):
            if strook[X] * .9 + (kr[X] - Y) / (hoog[X] * 2.2) > 1.02: continue
            s.img[Y, X] = au + int(X / W * 24 + 2.2 * np.sin(X / W * 6 * np.pi) + (kr[X] - Y) * .10) % 6
    ber = s.k([(255, 255, 255), (222, 234, 250), (180, 204, 238), (112, 144, 202)], [(255, 230, 208), (248, 190, 180), (206, 144, 172), (122, 82, 144)], [(168, 190, 234), (118, 142, 198), (78, 100, 162), (50, 70, 130)])
    rk = s.k([(120, 122, 162), (78, 82, 128)], [(136, 86, 122), (88, 54, 100)], [(48, 58, 104), (28, 36, 76)])
    # verre kam in luchtkleur, daarvoor de grote bergen
    vk = s.k([(176, 208, 238), (150, 188, 230)], [(226, 150, 160), (198, 124, 156)], [(44, 74, 124), (32, 58, 108)])
    kam = 33 + 6 * np.abs(np.sin(x * 2 * np.pi / W * 5 + 1)) + 4 * (wn(160, W, 8, 77)[3] - .5) * 2
    dk = yy - kam[None]; s.img[(dk >= 0) & (yy < HOR)] = vk + 1; s.img[(dk >= 0) & (dk < 4 + 3 * wn(160, W, 4, 78)[:H]) & (yy < HOR)] = vk
    m, berg = bergkam(s, [(26, 26, 27, 42), (92, 30, 34, 46), (158, 26, 27, 38), (218, 28, 32, 46)], 110, HOR + 6, 60, 12, .06, (ber, 4), (rk, 2), None, 6)
    m &= yy >= 17
    s.img[m] = berg[m]
    # sneeuwvelden: verloop met duinen, hun voet loopt over de bergen heen
    top = HOR + 1 + 2.2 * np.sin(x * 2 * np.pi / W * 2) + 1.2 * np.sin(x * 2 * np.pi / W * 5) + 1.5 * (wn(160, W, 5, 79)[7] - .5); top = np.maximum(top, HOR)
    d = yy - top[None]; n = fbm(160, W, 36, 140)[:H]
    g = np.full((H, W), L)                              # duinen: verlichte kam, daaronder aan de kant van de zon af een schaduw die oplost
    for yc, amp, f_, ph, dik in ((55, 1.2, 3, .3, 3), (62, 2., 2, 2.1, 5), (71, 3., 3, 4.0, 7), (82, 4., 2, 5.2, 9), (95, 5., 2, 1.0, 12), (106, 5., 1, 3.4, 12)):
        a = x * 2 * np.pi / W * f_ + ph
        kam = yc + amp * np.sin(a) + amp * .4 * np.sin(2 * a + ph) + 1.2 * (wn(160, W, 9, 150 + yc)[3] - .5)
        hel = np.gradient(amp * np.sin(a) + amp * .4 * np.sin(2 * a + ph)); hel = hel / np.abs(hel).max()
        dy = yy - kam[None]; sch = np.clip(hel[None], 0, 1) * dik
        g = np.where((dy >= 0) & (dy < dik + 2), L, g)
        g = np.where((dy >= 0) & (dy < sch) & (dy / np.maximum(sch, .1) < .55 + DI * .5), ber + 1, g)
        g = np.where((dy >= 0) & (dy < sch * .35), ber + 2, g)
        g = np.where((dy >= -1.6) & (dy < 0) & (hel[None] > -.55), ber, g)
    s.img = np.where(d >= 0, g, s.img)
    s.img[44:HOR + 4][s.img[44:HOR + 4] == L] = np.where(yy[44:HOR + 4] < top[None], ber + 1, L)[s.img[44:HOR + 4] == L]
    gn = s.k([(250, 253, 255), (200, 222, 244), (70, 134, 126), (40, 96, 104), (22, 60, 80)], [(255, 224, 206), (222, 164, 176), (112, 88, 106), (78, 58, 92), (50, 40, 72)], [(158, 180, 226), (92, 116, 174), (30, 66, 92), (20, 46, 72), (10, 26, 50)])
    p = np.full((160, W), -1)
    bomen = [(int(r.integers(4, 104)), int(r.integers(51, 60)), int(r.integers(9, 15))) for _ in range(40)] + [(int(r.integers(118, 238)), 51, int(r.integers(7, 10))) for _ in range(30)] + [(14, 80, 40), (34, 73, 27), (94, 74, 25)]
    los = []
    for b_ in bomen[::-1]:                              # geen boom half achter een andere
        if all(abs(b_[0] - o[0]) > (b_[2] + o[2]) * .30 + 1 for o in los): los.append(b_)
    bomen = los
    for X, Y, h in sorted(bomen, key=lambda q: q[1]): pine(p, X, Y, h, 0, r)
    p = p[:H]; p[schijf(FOE, 2) < 1] = -1; s.img[p >= 0] = gn + p[p >= 0]
    pl = s.k([(206, 234, 250), (164, 208, 238), (124, 178, 228)], [(244, 206, 206), (220, 168, 192), (176, 126, 178)], [(134, 168, 226), (92, 130, 194), (48, 80, 144)])
    for q, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, q, (ber, pl, pl + 2, ber + 3), sd)
        s.img[(f < 1) & (np.roll(f, 1, 0) >= 1)] = pl + 1
        glim = np.abs((xx - q[0]) + (yy - q[1]) * 2.2 + 18) < 11
        s.img[(f < .90) & (glim | (np.abs((xx - q[0]) + (yy - q[1]) * 2.2 - 4) < 3))] = ber + 1   # glans op het ijs
        kras = (np.abs(((xx - q[0]) * .5 + (yy - q[1]) * 1.7) % 23 - 11) < .6) & (noise((H, W), 17, sd) > .5)
        s.img[(f < .88) & kras] = ber; s.img[(f < .88) & np.roll(kras, 1, 0) & ~kras] = pl + 1
    s.banden = [(0, 1, 4), (16, 0, 0)]
    s.spiegel = (0, 72, 82, 8)
    s.deeltjes = (-3, 9, 0, 12, [(255, 255, 255), (255, 240, 228), (226, 236, 255)])
    return s


# ================================================================ 4. Kosmos: arena
def kosmos():
    """dag = gewoon, avond = laatste Pokemon van de tegenstander, nacht = gelijk aan dag"""
    s = Scene('kosmos'); K = lambda a, b: s.k(a, b, a)
    s.schaduw = [(30, 32, 88), (72, 26, 62), (30, 32, 88)]
    B = [(0, (6, 4, 28), (24, 2, 22)), (26, (20, 14, 66), (58, 6, 36)), (40, (44, 34, 122), (124, 22, 46)), (47, (92, 84, 196), (220, 82, 54)),
         (48, (74, 156, 226), (244, 132, 72)), (56, (54, 116, 196), (192, 72, 64)), (80, (34, 72, 150), (128, 38, 56)), (111, (16, 34, 92), (62, 14, 42))]
    s.helling = [(y, a, b, a) for y, a, b in B]
    s.img[:] = L
    ne = K([(56, 42, 126), (96, 62, 174), (146, 92, 214), (206, 150, 244)], [(112, 20, 48), (170, 38, 50), (226, 82, 56), (255, 158, 88)])
    n = fbm(160, W, 32, 60, 4)
    rand = np.minimum(np.arange(24), np.arange(24)[::-1])[:, None]
    v = n[4:28] - np.clip(7 - rand, 0, 7) * .036 + (DI[:24] - .5) * .05
    s.img[2:26] = np.where(v > .72, ne + 3, np.where(v > .64, ne + 2, np.where(v > .57, ne + 1, np.where(v > .51, ne, L))))
    sb = K([(255, 255, 255), (196, 208, 255), (110, 116, 206), (196, 208, 255)], [(255, 255, 255), (255, 214, 170), (206, 90, 80), (255, 214, 170)])
    s.kring(sb, 4, 16)
    sterren(s, 60, 0, 27, sb, 4, 1); sterren(s, 22, 27, 44, sb, 4, 2)
    pn = K([(70, 136, 208), (42, 90, 170), (20, 42, 108), (200, 246, 255), (112, 128, 230)], [(222, 100, 72), (152, 52, 58), (78, 18, 46), (255, 240, 190), (246, 120, 72)])
    mx = np.minimum(np.abs(xx - 120), 256 - np.abs(xx - 120)); d = yy - (HOR + .3 + mx * mx / 2600)
    b1 = fbm(160, W, 64, 66)[:H]; b2 = wn(160, W, 10, 67)[:H]
    w_ = np.sin(yy * .24 + b1 * 6 + (b2 - .5) * 1.4) + (DI - .5) * .28   # wolkenbanden over het verloop van de planeet
    pv = np.where(w_ > .72 + np.clip(yy - 66, 0, 99) * .03, pn, np.where(w_ < -.62 - np.clip(yy - 66, 0, 99) * .03, pn + 1, np.where((w_ > .55 + np.clip(100 - yy, 0, 99) * .03) & (yy > 80), pn + 2, L)))
    s.img = np.where((yy >= HOR - 2) & (d < 0) & ((d > -2) | (yy >= HOR)), pn + 4, s.img)
    s.img = np.where(d >= 0, clean(pv + 1, 1) - 1, s.img); s.img = np.where((d >= 0) & (d < 1), pn + 3, s.img); s.img = np.where((d >= 1) & (d < 2.4), pn, s.img)
    me = K([(214, 226, 250), (134, 150, 204), (64, 74, 132)], [(255, 226, 204), (204, 138, 132), (108, 58, 86)])
    gl = K([(46, 50, 116), (72, 86, 164)], [(88, 32, 72), (138, 60, 88)])
    lp = K([(255, 255, 255), (140, 244, 255), (62, 182, 236), (40, 84, 156), (40, 84, 156), (46, 118, 190)], [(255, 255, 230), (255, 214, 110), (244, 142, 60), (146, 52, 60), (146, 52, 60), (196, 82, 58)])
    s.kring(lp, 6, 8)
    for q in (FOE, ME):
        f = platform(s, q, (me, me + 1, me + 2, pn + 2), None)
        hoek = np.arctan2((yy - q[1]) / q[3], (xx - q[0]) / q[2]); seg = ((hoek + np.pi) / (2 * np.pi) * 48).astype(int)
        s.img[f < .93] = lp + (seg % 6)[f < .93]; s.img[f < .85] = me + 2; s.img[f < .81] = gl
        s.img[(f < .81) & (np.abs((xx - q[0]) + (yy - q[1]) * 2.2 + 16) < 10)] = gl + 1
        ring = (f < .48) & (f > .40); s.img[ring] = lp + (seg[ring] // 2 + 3) % 6
    s.banden = [(0, 4, 0), (27, 2, 0), (45, 0, 0)]
    s.vlag = 1
    s.spiegel = (0, 72, 82, 9)
    s.deeltjes = (2, -4, 2, 10, [(190, 236, 255), (255, 206, 130), (190, 236, 255)])
    return s


# ================================================================ inpakken: vier paletten van 15 (kleur 1 is het verloop), tegels, tilemap
def inpakken(s):
    kl = np.array(s.kleur, float)                      # n x 3 tijden x rgb
    afst_ = ((kl[:, None] - kl[None]) ** 2).sum(-1).max(-1).tolist()
    afst = lambda a, b: afst_[a][b]
    img = s.img.copy()
    afst_[L] = [9e5] * len(kl)                         # het verloop laat zich niet vervangen
    for q in afst_: q[L] = 9e5
    vast = {k for r, _ in s.kringen for k in r} | {L}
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
    best = (0, [set(p) | {L} for p in s.paletten]) if s.paletten else None
    for p in s.paletten or []: assert len(set(p) | {L}) <= 15, (s.naam, len(set(p)))
    for poging in range(0 if s.paletten else 120):                          # willekeurige volgordes; wat niet past telt als kosten
        r = np.random.default_rng(poging)
        pals = [{L}, {L}, {L}, {L}]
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
        for a, b in lut.items():
            c[oud == a] = b; fout += int((oud == a).sum())
            if '-v' in sys.argv: print(s.naam, 'tegel', t[1] * 8, t[0] * 8, 'kleur', a, '->', b, int((oud == a).sum()))
    pals = [[L] + sorted(p - {L}) for p in pals]          # oplopend: gespiegelde kleuren staan zo op dezelfde plek
    plek = [{c: i + 1 for i, c in enumerate(p)} for p in pals]
    sheet, idx, kaart = [np.zeros((8, 8), np.uint8)], {}, np.zeros((32, 64), int)
    for t in tegels:
        c = cel(t); p = next(i for i in range(4) if set(np.unique(c).tolist()) <= set(pals[i]))
        q = np.vectorize(plek[p].get)(c).astype(np.uint8)
        for hf in (0, 1):
            for vf in (0, 1):
                z = q[::-1] if vf else q; z = z[:, ::-1] if hf else z
                if (z.tobytes()) in idx: break
            else: continue
            break
        else:
            hf = vf = 0; idx[q.tobytes()] = len(sheet); sheet.append(q); z = q
        e = idx[z.tobytes()] | hf << 10 | vf << 11 | (2, 3, 4, 7)[p] << 12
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
        for c in p[1:]: waar.setdefault(c, []).append(i * 16 + plek[i][c])
    print(f'{s.naam}: {len(sheet)} tegels, kleuren {[len(p) for p in pals]}, vervangen pixels {fout}')
    return img, pals, waar


def maak(f):
    s = f()
    return s, inpakken(s)


def bundel():
    """lichtbundel 64x64 die schuin naar rechts valt; twee onder elkaar sluiten aan (32 pixels per 64 lijnen)"""
    y, x = np.mgrid[0:64, 0:64]; u = x - y / 2
    a = ((u > 2) & (u < 13)) | ((u > 16) & (u < 20)) | ((u > 24) & (u < 30))
    b = Image.fromarray((a * 1).astype(np.uint8), 'P'); b.putpalette([v for i in range(16) for v in (i * 17,) * 3]); b.save(f'{OUT}/bundel.png', bits=4)


def main():
    os.makedirs(OUT, exist_ok=True); bundel()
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
                b = kl[:, t].astype(np.uint8)[img]; b[img == L] = s.verloop(t).astype(np.uint8)[np.nonzero(img == L)[0]]
                Image.fromarray(b[:, :240]).resize((720, 336), 0).save(f'{prev}/{s.naam}_{nm}.png')
        N = s.naam.capitalize()
        o.append(f'static const u32 sFuBgTiles_{N}[] = INCGFX_U32("graphics/battle_environment/fu/{s.naam}.png", ".4bpp.smol");')
        o.append(f'static const u32 sFuBgMap_{N}[] = INCGFX_U32("graphics/battle_environment/fu/{s.naam}_map.bin", ".smolTM");')
        o.append(f'static const u16 sFuBgPal_{N}[3][PAL_COUNT] =\n{{')
        for t in range(3):
            r = []
            for p in pals: r += [0] + [0 if c == L else rgb15(kl[c, t]) for c in p] + [0] * (15 - len(p))
            r += [0] + [rgb15(h[1 + t]) for h in s.helling] + [0] * (15 - len(s.helling))
            o.append('    {' + ', '.join('0x%04X' % v for v in r) + '},')
        o.append('};')
        # een kring kan in meer paletten staan: dan per palet een eigen (gelijklopende) kring
        kr = []
        for r, tempo in s.kringen:
            for p in range(4):
                q = [next((w for w in waar.get(c, []) if w // 16 == p), 0) for c in r]
                if any(q): kr.append((q, r, tempo))
        # kleuren van een kring die een palet niet nodig heeft ontbreken daar: de bron is daarom altijd de hele kring
        o.append(f'static const struct FuBgCycle sFuBgCycles_{N}[] =\n{{')
        for q, r, tempo in kr:
            f = lambda t: '{' + ', '.join('0x%04X' % rgb15(kl[c, t]) for c in r) + '}'
            o.append(f'    {{ .count = {len(r)}, .speed = {tempo}, .slot = {{{", ".join(map(str, q))}}}, .color = {{{f(0)}, {f(1)}, {f(2)}}} }},')
        o.append('    { .count = 0 },\n};')
        d3 = lambda c: '{' + ', '.join('0x%04X' % rgb15(v) for v in c) + '}'
        tab.append(f'''    [FU_BG_{s.naam.upper()}] =
    {{
        .tiles = sFuBgTiles_{N}, .map = sFuBgMap_{N}, .pal = sFuBgPal_{N}, .cycles = sFuBgCycles_{N},
        .bandCount = {len(s.banden)}, .bands = {{{", ".join("{%d, %d, %d}" % b for b in s.banden)}}},
        .stopCount = {len(s.helling)}, .stops = {{{", ".join(str(h[0]) for h in s.helling)}}}, .flags = {s.vlag},
        .mirrorAxis = {s.spiegel[0]}, .mirrorFrom = {s.spiegel[1]}, .mirrorTo = {s.spiegel[2]}, .mirrorAlpha = {s.spiegel[3]},
        .flakeX = {s.deeltjes[0]}, .flakeY = {s.deeltjes[1]}, .flakeKind = {s.deeltjes[2]}, .flakeCount = {s.deeltjes[3]}, .flakeColor = {d3(s.deeltjes[4])},
        .beamColor = {d3(s.bundel)}, .shadow = {d3(s.schaduw)},
    }},''')
    o.append('static const struct FuBgScene sFuBgScenes[FU_BG_COUNT] =\n{\n' + '\n'.join(tab) + '\n};\n')
    open(f'{REPO}/src/data/fu_battle_bg.h', 'w').write('\n'.join(o))


SCENES = (salterra, jungle, helado, kosmos)
if __name__ == '__main__':
    main()
