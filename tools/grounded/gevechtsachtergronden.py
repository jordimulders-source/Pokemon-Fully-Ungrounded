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
        s.anders = {}                                  # {1: beeld, 2: beeld}: eigen beeld voor avond of nacht (bijv. een zon die lager staat); weglaten = zelfde als overdag
        s.zacht = False                                # True: kringen met tempo 8 of trager vloeien in elkaar over in plaats van te springen
        s.films = []                                   # echte beweging, zie film()
        s.paletten = None                             # drie lijsten kleurnummers; None = zelf laten zoeken
        s.finale = False                              # beeld of stand van een gymfinale (FINALES)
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


    def film(s, vak, beelden, tempo, volgorde=None, wacht=0, fase=0):
        """Laat een vak van het beeld echt bewegen (stoom die stijgt, een bloem die wiegt, een vallende druppel).
        vak = (x, y, breedte, hoogte) in pixels, veelvouden van 8, binnen het beeld; beelden = lijst van hele beelden (H x W), beeld 0 = s.img zelf.
        Heeft avond of nacht een eigen beeld in dit vak (s.anders), geef dan {0: [...], 1: [...], 2: [...]}.
        volgorde = beeldnummers per stap (bijv. [0, 1, 2, 1]); tempo = beeldjes per stap (60 per seconde); daarna `wacht` beeldjes op beeld 0; fase = verschuiving.
        Alleen tegels die verschillen kosten ruimte (samen met de rest max. 512 tegelijk; wordt het meer, dan laadt de game filmtegels per beeld). Aanroepen als s.img helemaal klaar is."""
        x, y, b, h = vak; assert not any(v % 8 for v in vak) and x + b <= W and y + h <= H and len(s.films) < 8, vak
        q = beelden if isinstance(beelden, dict) else {0: beelden}; n = len(q[0]); volgorde = list(volgorde or range(n))
        assert 1 < n and len(volgorde) <= 16 and max(volgorde) < n and tempo < 256
        sn = np.s_[y:y + h, x:x + b]
        for t in range(3):
            basis = s.anders.get(t, s.img)
            if t not in q: assert (basis[sn] == s.img[sn]).all(), 'dit vak ziet er op tijd %d anders uit: geef eigen beelden' % t
            else: assert len(q[t]) == n and (q[t][0][sn] == basis[sn]).all(), 'beeld 0 moet het gewone beeld zijn'
        s.films.append(dict(vak=vak, beelden={t: [i.copy() for i in l] for t, l in q.items()}, tempo=tempo, volgorde=volgorde, wacht=wacht, fase=fase))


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
def wolk_vrij(s, w, x, y, bollen_):
    """losse stapelwolk zonder rechte onderkant: elke bol (dx, dy, rx, ry) wordt van achter naar voren getekend, met licht linksboven.
    De onderkant volgt de bollen zelf, dus geef de onderste bollen ongelijke hoogtes"""
    m = np.zeros((H, W), bool); t = np.zeros((H, W), int)
    for dx, dy, rx, ry in sorted(bollen_, key=lambda q: q[1]):
        a, b = ((xx - x - dx + W / 2) % W - W / 2) / rx, (yy - y - dy) / ry; bol = a * a + b * b < 1
        li = -a * .45 - b * .85
        t[bol] = np.where(li > -.18, 0, 1)[bol]; m |= bol
    onder = m & ~np.roll(m, -1, 0)
    t[onder] = 2; t[m & (t > 0) & np.roll(onder, -1, 0) & ~np.roll(m, -1, 1)] = 2
    s.img[m] = (w + t)[m]


VRIJ = [False]                                         # True = wolken zonder rechte onderkant (Jordi, 30 dec: "Onderkant wolken is 1 rechte lijn")
def vrij(f, band=None):
    """versie 2 van een scene waarin alleen de wolken anders zijn. band = beeldlijn waar de drijvende wolkenband voortaan ophoudt"""
    def g():
        VRIJ[0] = True
        try: s = f()
        finally: VRIJ[0] = False
        s.naam += '_2'
        if band: s.banden = [s.banden[0], (band, 0, 0)] + s.banden[2:]
        return s
    g.__name__ = f.__name__ + '_2'; return g


def bodem(voet, seed, diep=4.):
    """ongelijke onderkant voor een stapelwolk: per kolom de laagste lijn, uit ronde lobben van verschillende breedte en hoogte"""
    r = np.random.default_rng(seed); u = np.full(W, -99.); x = r.uniform(0, 8)
    while x < W + 6:
        q = r.uniform(5, 11); d = ((np.arange(W) - x + W / 2) % W - W / 2) / q
        u = np.maximum(u, np.where(np.abs(d) < 1, voet - r.uniform(0, diep) - q * .34 * (1 - np.sqrt(np.clip(1 - d * d, 0, 1))), -99)); x += q * 1.25
    return np.round(u)[None]


_T = [(-19, 3, 5, 2.4), (-12, 1, 7, 4.2), (-3, -3, 8, 5.4), (6, 0, 8, 5), (1, 3.5, 8, 3.6), (14, 2.4, 6, 3.4), (-8, 4.6, 5, 2.6), (21, 1.4, 3.6, 1.8)]     # toren
_S = [(-17, 0, 5, 1.8), (-9, -.6, 7, 3), (1, .8, 8, 2.8), (10, -1.6, 6, 3.2), (18, .4, 5, 2), (5, 2.6, 5, 2)]                                             # sliert
_H = [(-14, 3.4, 6, 3), (-6, 1.4, 7, 4.4), (4, -1, 7, 5), (12, 2.6, 7, 4), (2, 4.4, 7, 3.4), (20, 5, 4.4, 2.2)]                                             # scheve stapel
_B = [(-22, 1.6, 4, 2), (-14, -.6, 7, 4), (-4, 2, 8, 4.6), (6, -3.2, 8, 5.2), (15, .6, 8, 5), (9, 4.4, 7, 3.4), (24, 3.4, 5, 2.6), (-11, 3.6, 5, 2.4)]     # brede
_K = [(-4, 0, 4, 1.8), (2, -.8, 4.6, 2.4), (7, .8, 3, 1.4)]                                                                                               # klein
_P = [(-9, 2, 5, 2.4), (-2, -.6, 6, 4), (6, 1.4, 6, 3.4), (1, 3, 5, 2.6), (13, 3, 4, 1.8)]                                                                # plukje
_m = lambda q: [(-a, *r) for a, *r in q]
WOLK_VRIJ = {(34, 10): [(30, 9, _T)], (98, 10): [(92, 12, _S), (124, 5, _K)], (150, 9): [(158, 8, _H)], (208, 10): [(213, 9, _B)],                       # Canopia
             (30, 10): [(26, 9, _m(_B))], (106, 10): [(84, 12, _P), (118, 8, _m(_H))], (160, 10): [(168, 12, _m(_S)), (150, 4, _K)], (214, 10): [(222, 9, _m(_T))],   # Salterra
             (112, 10): [(108, 9, _H)], (160, 9): [(158, 11, _m(_S)), (139, 4, _m(_K))]}                                                                   # Igapó Forest


def wolk(s, x, y, w, vorm, spiegel=1):
    """stapelwolk uit ronde bollen met een vlakke onderkant (ronde 4)"""
    if VRIJ[0]:
        for a, c, b in WOLK_VRIJ[x, y]: wolk_vrij(s, w, a, c, b)
        return
    b = ([(-15, 1, 6, 4), (-8, -2, 7, 6), (1, -4, 8, 7), (10, -1, 7, 5), (17, 2, 6, 3.5), (5, 2, 9, 4), (-6, 2, 8, 4)],
         [(-20, 2, 6, 3), (-13, -1, 6, 5), (-6, -4, 6, 6), (2, -1, 6, 5), (9, -5, 7, 7), (17, 0, 7, 4.5), (24, 3, 5, 2.6), (0, 3, 14, 3.4), (12, 3, 9, 3.6)],
         [(-10, 2, 5, 2.6), (-3, 0, 6, 4), (5, 1, 6, 3.6), (11, 3, 5, 2)])[vorm]
    m = np.zeros((H, W), bool); li = m.copy()
    for a, c, rx, ry in b:
        a, c, ry = a * spiegel, c * .8 + .8, ry * .85
        m |= ((xx - x - a) / rx) ** 2 + ((yy - y - c) / ry) ** 2 < 1
        bol = ((xx - x - a) / rx) ** 2 + ((yy - y - c) / ry) ** 2 < 1
        li = li & ~bol | bol & (((xx - x - a + 1.5) / rx) ** 2 + ((yy - y - c + 1.6) / ry) ** 2 < .8)
    m &= (yy <= y + 4) & (yy < 15); s.img[m] = w + 1; s.img[m & li] = w; s.img[m & ~np.roll(m, -1, 0)] = w + 2


def korst(cel, seed, hoog=25., krom=11, y0=22.):
    """zoutkorst op de grond, in perspectief: afstand in schermpixels tot de dichtstbijzijnde ribbel. Vooraan is een vak `cel` breed en `hoog` hoog"""
    D = 111 - y0; d = np.maximum(yy - y0, 4.); X = (xx - 118) * D / d; Z = D * D / d * cel / hoog
    kx = (noise((H, W), 11, seed + 1) - .5) * krom * D / d; ky = (noise((H, W), 9, seed + 2) - .5) * krom * D / d * 1.4
    e, idn = voronoi(X + kx + 40000, Z + ky + 40000, float(cel), seed, cel * 9999)
    gy, gx = np.gradient(e); return e / np.maximum(np.hypot(gx, gy), .5), idn


def heel(m, n):
    """gooit losse stukjes van minder dan n pixels weg"""
    m = m.copy(); gezien = np.zeros_like(m)
    for y, x in zip(*np.nonzero(m)):
        if gezien[y, x]: continue
        st, q = [(y, x)], [(y, x)]; gezien[y, x] = True
        while st:
            a, b = st.pop()
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    c, e = a + da, b + db
                    if 0 <= c < H and 0 <= e < W and m[c, e] and not gezien[c, e]: gezien[c, e] = True; st.append((c, e)); q.append((c, e))
        if len(q) < n:
            for a, b in q: m[a, b] = False
    return m


def grens(idn):
    """rand tussen twee vakken: altijd een doorlopende lijn van een pixel"""
    q = np.zeros(idn.shape, bool); q[:-1] |= idn[:-1] != idn[1:]; q[:, :-1] |= (idn[:, :-1] != idn[:, 1:]) & ~q[:, 1:]; return q


def onder(q, a):
    u = np.roll(q, a, 0) & ~q; u[:max(a, 0)] = False; return u


def zout(nat):
    """Salterra: droge zoutkorst, of dezelfde korst met een laagje water (regentijd)"""
    s = Scene('salterra_nat' if nat else 'salterra'); r = np.random.default_rng(3)
    lucht = [(0, (44, 104, 206), (58, 48, 128), (6, 8, 38)), (22, (112, 178, 236), (176, 88, 138), (20, 28, 84)), (38, (190, 226, 244), (248, 158, 120), (48, 62, 130)), (47, (240, 246, 240), (255, 220, 150), (92, 106, 170))]
    if nat:
        s.schaduw = [(150, 186, 206), (170, 106, 134), (56, 56, 104)]
        s.helling = lucht + [(48, (240, 244, 238), (254, 216, 158), (104, 110, 166)), (60, (206, 230, 236), (246, 180, 142), (84, 88, 146)), (80, (184, 218, 230), (222, 144, 142), (72, 74, 130)), (111, (162, 204, 224), (184, 114, 140), (56, 58, 112))]
    else:
        s.schaduw = [(198, 184, 176), (186, 128, 138), (74, 68, 108)]
        s.helling = lucht + [(48, (252, 250, 242), (255, 226, 182), (150, 144, 180)), (66, (247, 244, 236), (250, 208, 172), (130, 124, 164)), (111, (232, 226, 220), (226, 168, 158), (98, 92, 134))]
    bij = lambda y, t: tuple(int(np.interp(y, [h[0] for h in s.helling], [h[1 + t][i] for h in s.helling])) for i in range(3))
    st = s.k([bij(y, 0) for y in (4, 12, 21)], [bij(y, 1) for y in (4, 12, 21)], [(255, 255, 255), (222, 230, 255), (176, 190, 240)])
    w = s.k([(255, 255, 255), (222, 236, 250), (180, 204, 236)], [(255, 226, 180), (244, 164, 150), (178, 104, 144)], [(98, 112, 172), (70, 84, 144), (46, 58, 114)])
    ro = s.k([(190, 154, 170), (154, 122, 158), (118, 98, 146)], [(206, 104, 112), (150, 72, 108), (100, 50, 98)], [(78, 82, 136), (56, 60, 112), (36, 40, 86)])
    sn = s.k([(255, 255, 255), (212, 224, 246)], [(255, 220, 180), (228, 150, 156)], [(166, 180, 226), (112, 128, 186)])
    s.img[:] = L
    for k in range(64):
        x, y = int(r.integers(1, 255)), int(r.choice([2, 3, 4, 5, 6, 11, 12, 13, 19, 20, 21, 22, 23])); s.img[y, x] = st + (0 if y < 8 else 1 if y < 17 else 2)
    for q in ((30, 10, w, 0), (106, 10, w, 1), (160, 10, w, 2), (214, 10, w, 1, -1)): wolk(s, *q)
    m, berg = bergkam(s, [(44, 26, 21, 46), (112, 34, 13, 36), (172, 24, 19, 42), (232, 30, 15, 38)], 43, HOR + 3, 56, 6, .05, (sn, 2), (ro, 3), 10.5)
    m &= (yy >= 22) & (yy < HOR); s.img[m] = berg[m]
    for q in range(3):
        rand = m & ~np.roll(m, 1 + q, 0) & (s.img >= ro) & (s.img < ro + 3) & ((np.roll(s.img, -1, 0) >= sn) | (np.roll(s.img, -2, 0) >= sn) | (np.roll(s.img, -3, 0) >= sn)) & (yy < 42)
        s.img[rand] = sn
    s.img[HOR - 1] = np.where(m[HOR - 1], sn, s.img[HOR - 1])
    if nat:                                             # alleen de bergen spiegelen; de wolken drijven, hun spiegelbeeld zou de korst meeslepen
        sp = s.k(*[[tuple(int(a * .55 + b * .45) for a, b in zip(s.kleur[c][t], bij(58, t))) for c in (ro, ro + 1, ro + 2, sn, sn + 1)] for t in range(3)])
        bg = np.where(m, s.img, L)[HOR - 1::-1]
        naar = np.where(bg >= sn, bg - sn + 3 + sp, np.where(bg >= ro, bg - ro + sp, L)); s.img[HOR:HOR * 2] = naar
        for y in range(50, 74, 2): s.img[y, wn(160, W, 9, 60 + y)[y] > (.62 - (y - 50) * .012)] = L
    # zout: kruin in het licht, zijkant in de schaduw, diepste schaduw vooraan
    z = s.k([(255, 255, 252), (247, 240, 228), (216, 206, 202), (178, 166, 176)], [(255, 242, 214), (250, 214, 180), (220, 158, 150), (172, 112, 134)], [(214, 206, 222), (166, 156, 184), (122, 112, 150), (84, 76, 116)])
    t, idn = korst(74, 8); dik = np.interp(yy, [50, 62, 80, 111], [.5, .75, 1.1, 1.8])
    rib = heel((grens(idn) | (t < dik) & (yy > 70)) & (yy > HOR + 2), 9)
    if nat: rib &= yy > 57
    diep = nat & rib & (noise((H, W), 24, 91) > .56)                                     # hier staat de ribbel net onder water: zichtbaar, maar zachter
    if nat:
        water = s.k([(146, 190, 210)], [(196, 116, 132)], [(52, 54, 104)])                 # donker lijntje: de ribbel in het water
        s.img[onder(rib, 1) & (yy > 56)] = water; s.img[rib] = z + 1; s.img[rib & ~np.roll(rib, 1, 0)] = z
        s.img[rib & ~np.roll(rib, -1, 0) & (yy > 74)] = z + 2
        bod = s.k([(222, 238, 236)], [(252, 190, 160)], [(112, 110, 160)]); s.img[onder(rib, 1) & np.roll(diep, 1, 0)] = L; s.img[diep] = bod
    else:
        s.img[onder(rib, 1)] = z + 2; s.img[onder(rib, 2) & ~onder(rib, 1) & (yy > 78)] = z + 2; s.img[onder(rib, 1) & (yy > 70)] = z + 3
        s.img[rib] = z; s.img[HOR] = np.where(s.img[HOR] == L, L, s.img[HOR])
    gl = s.k([(255, 255, 255), (238, 242, 246), (214, 226, 240), (238, 242, 246)], [(255, 248, 216), (252, 218, 180), (236, 174, 150), (252, 218, 180)], [(240, 246, 255), (150, 168, 224), (84, 98, 164), (150, 168, 224)])
    s.kring(gl, 4, 12); r = np.random.default_rng(11)
    for k in range(110 if nat else 70):
        x, y = int(r.integers(2, 250)), int(r.integers(HOR + 3, 109)); l_ = (1 + (y > 58) + (y > 74) * 2) if nat else 1
        if (s.img[y, x - 1:x + l_ + 1] == L).all() and min(schijf(FOE, 5)[y, x], schijf(ME, 5)[y, x]) > 1: s.img[y, x:x + l_] = gl + k % 4
    # het platform is een verhoogd stuk van dezelfde korst, met een rand van opgedrukt zout
    for p, sd in ((FOE, 9), (ME, 12)):
        vrij = (schijf(p, 3) < 1) | (np.roll(schijf(p, 3), 6, 0) < 1)
        s.img[vrij] = np.where(s.img >= z, L, s.img)[vrij]       # ribbels stoppen net voor het platform
        f = platform(s, p, (z, z + 1, z + 2, water if nat else z + 3), sd, None, 3 if nat else 4)
        _, tp = voronoi(xx + 4000. + (noise((H, W), 8, sd) - .5) * 8, yy * 2.2 + (noise((H, W), 8, sd + 1) - .5) * 9, 22., 31, 22. * 999)      # weinig, grote vakken: de Pokémon moet leesbaar blijven
        rp = heel(grens(tp) & (f < .90), 7); s.img[onder(rp, 1) & (f < .90)] = z + 2; s.img[rp] = z
    s.banden = [(0, 4, 0), (16, 0, 0)] + ([(48, 0, 1), (53, 0, 0)] if nat else [(44, 0, 1), (50, 0, 0)])
    s.spiegel = (9, 86, 112, 7) if nat else (0, 0, 0, 0)
    s.deeltjes = (14, 1, 2, 9, [(255, 255, 255), (255, 232, 190), (190, 206, 255)])
    return s


def _salterra(nat):                                    # Jordi, 30 dec: "nee bij salterra mogen de wolken ook veranderen"
    s = vrij(lambda: zout(nat), 20)(); s.naam = s.naam[:-2]; return s
def salterra(): return _salterra(False)
def salterra_nat(): return _salterra(True)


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


# ================================================================ kaartcellen
# In de tool en in filmkaarten: 12 bits tegelnummer (samen hooguit 4096: vast + voorraad), 2 bits spiegeling, 2 bits palet. De gewone kaart van een scene gaat
# rechtstreeks naar het videogeheugen en heeft de vorm van de GBA (10 bits tegelnummer, dus 1024; daar staan nooit meer dan 512 tegels in).
FILM_TEGELS = 1 << 12
PLEKKEN = np.array((2, 3, 4, 7))                       # paletten in het geheugen; in dezelfde volgorde in sFilmCellHigh (src/fu_battle_bg.c)
def filmcel(nr, hf, vf, p): return nr | hf << 12 | vf << 13 | p << 14
def gba_kaart(k):
    assert ((k & 0xFFF) < 512).all(); return (k & 0xFFF) | (k >> 12 & 3) << 10 | PLEKKEN[k >> 14] << 12


# ================================================================ inpakken: vier paletten van 15 (kleur 1 is het verloop), tegels, tilemap
def inpakken(s):
    kl = np.array(s.kleur, float)                      # n x 3 tijden x rgb
    afst_ = ((kl[:, None] - kl[None]) ** 2).sum(-1).max(-1).tolist()
    afst = lambda a, b: afst_[a][b]
    img = np.concatenate([s.img] + [s.anders.get(t, s.img) for t in (1, 2)]) if s.anders else s.img.copy()
    basis_n = len(img); film_plek = []                 # filmbeelden komen onder de gewone beelden; alleen hun vak telt mee
    for f in s.films:
        for t, l in f['beelden'].items():
            for i, b in enumerate(l): film_plek.append((f, t, i, len(img))); img = np.concatenate([img, b])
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
    tegels = [(ty, tx) for ty in range(basis_n // 8) for tx in range(W // 8)]
    for f, t, i, y0 in film_plek:
        x, y, b, h = f['vak']; tegels += [((y0 + y) // 8 + j, x // 8 + k) for j in range(h // 8) for k in range(b // 8)]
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
    sheet, idx, kaarten = [np.zeros((8, 8), np.uint8)], {}, [np.zeros((32, 64), int) for _ in range(len(img) // H)]
    vast_n = 0
    for tn, t in enumerate(tegels):
        if tn == basis_n // 8 * (W // 8): vast_n = len(sheet)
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
        e = filmcel(idx[z.tobytes()], hf, vf, p)
        kaart = kaarten[t[0] // 14]; kaart[t[0] % 14, t[1]] = kaart[t[0] % 14, t[1] + 32] = e
    for f in s.films: f['uit'], f['kaart'] = {}, {}
    for f, t, i, y0 in film_plek:
        x, y, b, h = f['vak']; f['uit'].setdefault(t, []).append(img[y0 + y:y0 + y + h, x:x + b].copy())
        f['kaart'].setdefault(t, []).append(kaarten[y0 // H][y // 8:(y + h) // 8, x // 8:(x + b) // 8].copy())
        if i == 0:                                     # beeld 0 = precies het gewone beeld, ook na het vervangen van kleuren
            bt = t if basis_n > H else 0; f['uit'][t][0] = img[bt * H + y:bt * H + y + h, x:x + b].copy()
            f['kaart'][t][0] = kaarten[bt][y // 8:(y + h) // 8, x // 8:(x + b) // 8].copy()
    img, kaarten = img[:basis_n], [gba_kaart(k) for k in kaarten[:basis_n // H]]
    assert len(sheet) <= FILM_TEGELS, (s.naam, len(sheet), 'tegels: een filmcel kan er hooguit', FILM_TEGELS, 'aan')
    os.makedirs(OUT, exist_ok=True)
    # Vanaf tegel 512 staat de tilemap van het menu in het videogeheugen. Past alles eronder, dan staat alles vast; anders worden de tegels die alleen
    # in filmbeelden voorkomen pas geladen als hun beeld aan de beurt is (elk film een eigen rij plekken: slot).
    s.voorraad, in_beeld = [], len(sheet)
    if len(sheet) > 512:
        s.voorraad, sheet = sheet[vast_n:], sheet[:vast_n]; in_beeld = vast_n
        for f in s.films:
            f['slot'] = in_beeld; in_beeld += max(int(((k & 0xFFF) >= vast_n).sum()) for l in f['kaart'].values() for k in l)
    assert in_beeld <= 512, (s.naam, vast_n, in_beeld)
    s.vast_n = vast_n
    # finale: stukken van 128 tegels, zodat de game ze over een paar beeldjes kan uitpakken zonder te haperen
    s.delen = [sheet[i:i + 128] for i in range(0, len(sheet), 128)] if s.finale else [sheet]
    for deel, stuk in enumerate(s.delen):
        vel = np.zeros((-(-len(stuk) // 16) * 8, 128), np.uint8)
        for i, t in enumerate(stuk): vel[i // 16 * 8:i // 16 * 8 + 8, i % 16 * 8:i % 16 * 8 + 8] = t
        b = Image.fromarray(vel, 'P'); b.putpalette([v for i in range(16) for v in (i * 17,) * 3]); b.save(f'{OUT}/{s.naam}{f"_{'abcd'[deel]}" if s.finale else ""}.png', bits=4)
    for t, kaart in enumerate(kaarten):
        if t and t not in s.anders: continue
        for y in range(14, 32): kaart[y] = kaart[0] if y > 24 else kaart[13]     # schudden: randen doortrekken
        if s.finale: kaart[14] ^= 0x800; kaart[31] ^= 0x800                       # een finale schudt zelf: daar de rand gespiegeld, dan zie je geen naad
        np.concatenate([kaart[:, :32], kaart[:, 32:]]).astype('<u2').tofile(f'{OUT}/{s.naam}{("", "_avond", "_nacht")[t]}_map.bin')
    waar = {}
    for i, p in enumerate(pals):
        for c in p[1:]: waar.setdefault(c, []).append(i * 16 + plek[i][c])
    print(f'{s.naam}: {in_beeld} tegels in beeld, {len(s.voorraad)} in voorraad, kleuren {[len(p) for p in pals]}, vervangen pixels {fout}')
    return img, pals, waar


def op_tijd(img, t):
    """beeld (112 x 256) op tijd t uit de uitvoer van inpakken"""
    return img[t * H:t * H + H] if len(img) > H else img


def schets(groep, versie, naam):
    import importlib
    sys.modules.setdefault('gevechtsachtergronden', sys.modules[__name__])
    p = os.path.join(REPO, 'docs/concept/gevechtsachtergronden/r6')
    if p not in sys.path: sys.path.insert(0, p)
    s = next(f for f in importlib.import_module(groep).SCENES if f.__name__ == versie)(); s.naam = naam; return s


def finale_namen():
    """[(naam, taak)] voor alle finalescenes, per zaal eerst de losse beelden en dan de standen"""
    uit = {}
    for f in FINALES.values():
        for n in [b[0] for b in f['beelden']] + f['standen']: uit[n] = ('finale', f['groep'], n, n)
    return list(uit.items())


def maak(taak):
    s = SCENES[taak[1]]() if taak[0] == 'eigen' else schets(*taak[1:])
    if taak[0] == 'finale': s.finale = True; s.vlag &= ~1                                # geen tweede stand binnen een stand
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
    taken = [('eigen', i) for i in range(len(SCENES))] + [('r6', *r) for r in R6] + [t for _, t in finale_namen()]
    with ProcessPoolExecutor(4) as ex:
        klaar = list(ex.map(maak, taken))
    for s, (img, pals, waar) in klaar:
        kl = np.array(s.kleur); s.banden = s.banden or [(0, 0, 0)]      # zonder band wordt de schuifstand (en het schudden) niet gezet
        if prev:
            for t, nm in enumerate(('dag', 'avond', 'nacht')):
                i_ = op_tijd(img, t); b = kl[:, t].astype(np.uint8)[i_]; b[i_ == L] = s.verloop(t).astype(np.uint8)[np.nonzero(i_ == L)[0]]
                Image.fromarray(b[:, :240]).resize((720, 336), 0).save(f'{prev}/{s.naam}_{nm}.png')
        N = s.naam.capitalize()
        for d in range(len(s.delen)): x = 'abcd'[d] if s.finale else ''; o.append(f'static const u32 sFuBgTiles_{N}{x}[] = INCGFX_U32("graphics/battle_environment/fu/{s.naam}{"_" * bool(x)}{x}.png", ".4bpp.{"fastSmol" if s.finale else "smol"}");') # finale: sneller uitpakken, anders hapert de worp
        o.append(f'static const u32 sFuBgMap_{N}[] = INCGFX_U32("graphics/battle_environment/fu/{s.naam}_map.bin", ".smolTM");')
        for t in sorted(s.anders): o.append(f'static const u32 sFuBgMap_{N}{t}[] = INCGFX_U32("graphics/battle_environment/fu/{s.naam}{("", "_avond", "_nacht")[t]}_map.bin", ".smolTM");')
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
        for j, f in enumerate(s.films):
            for t, l in f['kaart'].items():
                o.append(f'static const u16 sFuBgFilm_{N}{j}_{t}[] = {{' + ', '.join('0x%04X' % v for b in l for v in b.flatten()) + '};')
        if s.voorraad:
            z = np.array(s.voorraad).reshape(-1, 8); w = (z.astype(np.uint32) << (np.arange(8, dtype=np.uint32) * 4)).sum(1)
            o.append(f'static const u32 sFuBgStock_{N}[] = {{' + ', '.join('0x%X' % v for v in w) + '};')
        if s.films:
            o.append(f'static const struct FuBgFilm sFuBgFilms_{N}[] =\n{{')
            for j, f in enumerate(s.films):
                x, y, b, h = f['vak']; m = ', '.join(f'sFuBgFilm_{N}{j}_{t if t in f["kaart"] else 0}' for t in range(3))
                o.append(f'    {{ .map = {{{m}}}, .x = {x // 8}, .y = {y // 8}, .width = {b // 8}, .height = {h // 8}, .speed = {f["tempo"]}, .stepCount = {len(f["volgorde"])}, .steps = {{{", ".join(map(str, f["volgorde"]))}}}, .wait = {f["wacht"]}, .phase = {f["fase"]}, .slot = {f.get("slot", 0)} }},')
            o.append('};')
        d3 = lambda c: '{' + ', '.join('0x%04X' % rgb15(v) for v in c) + '}'
        tab.append(f'''    [FU_BG_{s.naam.upper()}] =
    {{
        .tiles = sFuBgTiles_{N}{'a' * s.finale},{' .moreTiles = {' + ', '.join(f'sFuBgTiles_{N}{x}' for x in 'bcd'[:len(s.delen) - 1]) + '},' if s.finale else ''} .map = {{{", ".join(f"sFuBgMap_{N}{t if t in s.anders else ''}" for t in range(3))}}}, .pal = sFuBgPal_{N}, .cycles = sFuBgCycles_{N},
        .bandCount = {len(s.banden)}, .bands = {{{", ".join("{%d, %d, %d}" % b for b in s.banden)}}},
        .stopCount = {len(s.helling)}, .stops = {{{", ".join(str(h[0]) for h in s.helling)}}}, .flags = {s.vlag | 4 * s.zacht},
        .mirrorAxis = {s.spiegel[0]}, .mirrorFrom = {s.spiegel[1]}, .mirrorTo = {s.spiegel[2]}, .mirrorAlpha = {s.spiegel[3]},
        .flakeX = {s.deeltjes[0]}, .flakeY = {s.deeltjes[1]}, .flakeKind = {s.deeltjes[2]}, .flakeCount = {s.deeltjes[3]}, .flakeColor = {d3(s.deeltjes[4])},
        .beamColor = {d3(s.bundel)}, .shadow = {d3(s.schaduw)},{f' .films = sFuBgFilms_{N}, .filmCount = {len(s.films)},' if s.films else ''}{f' .stock = sFuBgStock_{N}, .fixedTiles = {s.vast_n},' if s.voorraad else ''}
    }},''')
    namen = [n for n, _ in finale_namen()]
    o.append('enum // beelden en standen van de gymfinales; alleen fu_battle_bg.c kent ze\n{\n' + ''.join(f'    FU_BG_{n.upper()}{" = FU_BG_COUNT" * (i == 0)},\n' for i, n in enumerate(namen)) + '    FU_BG_COUNT_ALL\n};')
    o.append('static const struct FuBgScene sFuBgScenes[FU_BG_COUNT_ALL] =\n{\n' + '\n'.join(tab) + '\n};')
    for zaal, f in FINALES.items():
        o.append(f'static const struct FuBgFinaleStep sFuBgFinaleSteps_{zaal.capitalize()}[] =\n{{')
        for b, duur, schud, licht in f['beelden'] + [(f['standen'][0], *f['landing'])]:
            assert 6 < duur < 256 and schud <= 6 and licht <= 12, (zaal, b); o.append(f'    {{ FU_BG_{b.upper()}, {duur}, {schud}, {licht} }},')
        o.append('};')
    o.append('static const struct FuBgFinale sFuBgFinales[] =\n{')
    for zaal, f in FINALES.items():
        assert len(f['standen']) <= 6; o.append(f'    {{ .hall = FU_BG_{zaal.upper()}, .stepCount = {len(f["beelden"]) + 1}, .throwStep = {[b[0] for b in f["beelden"]].index(f["worp"]) if "worp" in f else 0}, .stageCount = {len(f["standen"])}, .stages = {{{", ".join("FU_BG_" + n.upper() for n in f["standen"])}}}, .steps = sFuBgFinaleSteps_{zaal.capitalize()} }},')
    o.append('};\n')
    open(f'{REPO}/src/data/fu_battle_bg.h', 'w').write('\n'.join(o))


SCENES = (salterra, jungle, helado, kosmos, salterra_nat)
# door Jordi goedgekeurde schetsen uit docs/concept/gevechtsachtergronden/r6: (groepsbestand, versie, naam in de ROM). Volgorde = enum in include/fu_battle_bg.h, na SCENES
R6 = (('bos', 'kruinwoud_2', 'kruinwoud'), ('bos', 'astrazonas', 'astrazonas'), ('bos', 'nevelwoud_2', 'nevelwoud'), ('droog', 'rodelagune_2', 'rodelagune'),
      ('water', 'meerroute_2', 'meerroute'), ('water', 'zeeroute_3', 'zeeroute'),
      ('droog', 'cactuswoestijn_2', 'cactuswoestijn'), ('droog', 'kloven_2', 'kloven'), ('droog', 'woestijnroute_2', 'woestijnroute'), ('water', 'strandroute_3', 'strandroute'), ('water', 'waterval_2', 'waterval'),
      ('hoogte', 'hoogvlakte_4', 'hoogvlakte'), ('hoogte', 'sneeuwtoppen_5', 'sneeuwtoppen'),
      ('kleur', 'kleurenberg_4', 'kleurenberg'), ('hoogte', 'bergroute_3', 'bergroute'), ('bos', 'verdronkenwoud_4', 'verdronkenwoud'),
      ('droom', 'feewereld_2', 'feewereld'), ('droom', 'krimpwereld_2', 'krimpwereld'), ('droom', 'zwammenrijk_2', 'zwammenrijk'), ('droom', 'wolken_2', 'wolken'),
      ('grot', 'ijsgrot_2', 'ijsgrot'), ('grot', 'lagunegrot_2', 'lagunegrot'), ('grot', 'kratergrot_2', 'kratergrot'),
      ('duister', 'spooktunnel_2', 'spooktunnel'), ('duister', 'onweersmoeras_2', 'onweersmoeras'), ('duister', 'schroothoop_2', 'schroothoop'),
      ('gym', 'gym_ground_2', 'gym_ground'), ('finale_fire_a', 'gym_fire_a', 'gym_fire'), ('gym', 'gym_bug_2', 'gym_bug'), ('gym', 'gym_grass_2', 'gym_grass'),
      ('finale_dragon', 'gym_dragon', 'gym_dragon'), ('finale_ice', 'gym_ice', 'gym_ice'), ('gym_poison', 'gym_poison', 'gym_poison'),
      ('g3_ijs', 'gletsjer', 'gletsjer'), ('g3_ijs', 'gletsjergrot', 'gletsjergrot'), ('g4_water', 'onderwater_2', 'onderwater'))
# De zaal gaat los bij de laatste Pokemon van een gymleider. groep = bestand in r6 met de standen; beelden = (beeld, beeldjes, schudden 0-6 pixels,
# lichtflits 0-12: hooguit een per finale); de eerste zes lopen mee met de worp van de laatste Pokemon (de bal gaat open na 38 beeldjes, vanaf 42 zie je de Pokemon; het grote moment dus op 42-44); elk beeld en elke stand is een gewone scene uit de groep (mag dus bewegen: banden, kringen, films), minstens 7 beeldjes in beeld;
# landing = (beeldjes, schudden, flits) voor de eerste stand, daarna komt de laatste Pokemon het veld op; worp = alleen bij een lange finale: die begint dan meteen na de woorden
# van de leider, en de bal wordt pas gegooid bij dit beeld; standen = een per beurt, de laatste blijft.
FINALES = {
    'gym_ground': dict(groep='finale', beelden=[('finale_ground_b1', 7, 1, 0), ('finale_ground_b2', 7, 2, 0), ('finale_ground_b3', 7, 3, 0), ('finale_ground_b4', 7, 4, 0),
                                                ('finale_ground_b5', 7, 3, 0), ('finale_ground_b6', 7, 3, 0), ('finale_ground_b7', 12, 4, 6), ('finale_ground_b8', 14, 2, 0)],
                       landing=(20, 0, 0), standen=['finale_ground_1', 'finale_ground_2', 'finale_ground_3', 'finale_ground_4']),
    'gym_fire': dict(groep='finale_fire_a', beelden=[('finale_fire_a_b1', 7, 1, 0), ('finale_fire_a_b2', 7, 1, 0), ('finale_fire_a_b3', 7, 2, 0), ('finale_fire_a_b4', 7, 2, 0), ('finale_fire_a_b5', 7, 2, 0),
                                                    ('finale_fire_a_b6', 7, 3, 0), ('finale_fire_a_b7', 12, 4, 6), ('finale_fire_a_b8', 12, 2, 0), ('finale_fire_a_b9', 12, 1, 0)],
                     landing=(20, 0, 0), standen=['finale_fire_a_1']),
    'gym_grass': dict(groep='finale_grass', beelden=[('finale_grass_b1', 11, 1, 0), ('finale_grass_b2', 10, 2, 0), ('finale_grass_b3', 10, 3, 0), ('finale_grass_b4', 11, 3, 0),
                                                    ('finale_grass_b5', 14, 4, 6), ('finale_grass_b6', 12, 2, 0), ('finale_grass_b7', 14, 0, 0)],
                      landing=(20, 0, 0), standen=['finale_grass_1', 'finale_grass_2']),
    'kosmos': dict(groep='finale_cosmic', worp='finale_cosmic_b8', beelden=[('finale_cosmic_b1', 16, 2, 0), ('finale_cosmic_b2', 13, 4, 0), ('finale_cosmic_b3', 12, 5, 0), ('finale_cosmic_b4', 11, 4, 0),
                                                                            ('finale_cosmic_b5', 12, 3, 0), ('finale_cosmic_b6', 12, 3, 0), ('finale_cosmic_b7', 12, 2, 0), ('finale_cosmic_b8', 12, 2, 0),
                                                                            ('finale_cosmic_b9', 15, 1, 0), ('finale_cosmic_b10', 18, 0, 0)],
                   landing=(20, 0, 0), standen=['finale_cosmic_1', 'finale_cosmic_2', 'finale_cosmic_3']),
    'gym_dragon': dict(groep='finale_dragon', beelden=[('finale_dragon_b1', 9, 1, 0), ('finale_dragon_b2', 9, 1, 0), ('finale_dragon_b3', 9, 2, 0), ('finale_dragon_b4', 8, 3, 0), ('finale_dragon_b5', 8, 3, 0),
                                                       ('finale_dragon_b6', 7, 4, 6), ('finale_dragon_b7', 8, 4, 0), ('finale_dragon_b8', 9, 3, 0), ('finale_dragon_b9', 9, 2, 0), ('finale_dragon_b10', 9, 0, 0)],
                       landing=(20, 0, 0), standen=['finale_dragon_1']),
    'gym_ice': dict(groep='finale_ice_2', beelden=[('finale_ice_2_b1', 9, 1, 0), ('finale_ice_2_b2', 8, 1, 0), ('finale_ice_2_b3', 8, 2, 0), ('finale_ice_2_b4', 9, 2, 0), ('finale_ice_2_b5', 9, 3, 0),
                                                   ('finale_ice_2_b6', 8, 5, 6), ('finale_ice_2_b7', 8, 4, 0), ('finale_ice_2_b8', 9, 3, 0), ('finale_ice_2_b9', 10, 2, 0), ('finale_ice_2_b10', 12, 1, 0)],
                    landing=(20, 0, 0), standen=['finale_ice_2_1']),
    'gym_poison': dict(groep='finale_poison', beelden=[('finale_poison_b1', 9, 0, 0), ('finale_poison_b2', 9, 0, 0), ('finale_poison_b3', 8, 0, 0), ('finale_poison_b4', 8, 1, 0),
                                                      ('finale_poison_b5', 9, 1, 0), ('finale_poison_b6', 14, 3, 5), ('finale_poison_b7', 12, 1, 0), ('finale_poison_b8', 12, 0, 0)],
                       landing=(20, 0, 0), standen=['finale_poison_1']),
}
if __name__ == '__main__':
    main()
