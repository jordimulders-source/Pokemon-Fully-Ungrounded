#!/usr/bin/env python3
"""Salterra ronde 5 (voorstel, niet in de ROM): zoutkorst met ribbels tot aan de horizon, droog of met een laagje water erop.
Jordi, 30 dec: "Het is óf die zoutformaties, of hetzelfde met water erin". Gebruik: python3 zoutproef.py <tijdelijke map>"""
import os, sys, importlib.util
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HIER, '../../../../tools/grounded'))
import numpy as np, gevechtsachtergronden as g
from gevechtsachtergronden import *
from PIL import Image, ImageDraw, ImageFont
UIT = sys.argv[1]; sys.argv = [sys.argv[0], UIT]
g.OUT = UIT


def wolk(s, x, y, w, vorm, spiegel=1):
    """stapelwolk uit ronde bollen met een vlakke onderkant (ronde 4)"""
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
    s = Scene('salterra'); r = np.random.default_rng(3)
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


def beeld(f, *a):
    s = f(*a); img, p, w = g.inpakken(s); k = np.array(s.kleur); uit = []
    for t in range(3):
        b = k[:, t].astype(np.uint8)[img]; m = img == L; b[m] = s.verloop(t).astype(np.uint8)[np.nonzero(m)[0]]; uit.append(b[:, :240])
    return uit


if __name__ == '__main__':
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
    v = Image.new('RGB', (1440, 3 * 370), (24, 24, 32)); d = ImageDraw.Draw(v)
    rij = [(beeld(g.salterra), 'Nu in de game'), (beeld(zout, False), 'A  droog: zoutformaties'), (beeld(zout, True), 'B  dezelfde vlakte met een laagje water')]
    for i, (b, t) in enumerate(rij):
        d.text((8, i * 370 + 6), t, (240, 240, 240), ft)
        for j, q in enumerate((0, 2)): v.paste(Image.fromarray(b[q]).resize((720, 336), 0), (j * 720, i * 370 + 34))
    v.save(HIER + '/vel_salterra.png')
    for (b, t), n in zip(rij[1:], 'AB'):
        for q, nm in enumerate(('dag', 'avond', 'nacht')): Image.fromarray(b[q]).save(f'{HIER}/{n}_{nm}.png')
