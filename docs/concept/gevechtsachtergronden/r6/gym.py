"""Ronde 6, groep gym: de zalen van de gym leaders. Ground (De Zandloper), Fire (De Lont), Bug (De Stoet) en Grass (Het Dakraam).
Binnen is er geen dag en nacht: stand 1 en 3 zijn gelijk, stand 2 is dezelfde zaal bij de laatste Pokemon van de trainer.
Bron voor vormen en kleuren: kaart/*_Gym.png. Gebruik: python3 bouw.py gym [scene]"""
import numpy as np
from gevechtsachtergronden import Scene, platform, schijf, heel, onder, korst, grens, L, W, H, HOR, FOE, ME, xx, yy
from droog import vlak, lijn, rand, dx_, boog, top
from bos import tak, bollen, pol, groot_blad


# ================================================================ gereedschap
def el(cx, cy, a, b): return (dx_(cx) / a) ** 2 + ((yy - cy) / b) ** 2 < .995
def blok(x0, y0, x1, y1): return (dx_((x0 + x1) / 2) >= x0 - (x0 + x1) / 2) & (dx_((x0 + x1) / 2) <= x1 - (x0 + x1) / 2) & (yy >= y0) & (yy <= y1)
def op(m, dx, dy):
    """masker verschoven; boven en onder komt niets binnen"""
    q = np.roll(np.roll(m, dx, 1), dy, 0)
    if dy > 0: q[:dy] = False
    if dy < 0: q[dy:] = False
    return q
def buiten(m): return (op(m, 1, 0) | op(m, -1, 0) | op(m, 0, 1) | op(m, 0, -1)) & ~m
PLAT = (schijf(FOE, 1) < 1.02) | (op(schijf(FOE, 1) < 1.02, 0, 8)) | (schijf(ME, 1) < 1.02)


def twee(s): return lambda a, b: s.k(a, b, a)


def verloop2(s, rij): s.helling = [(y, a, b, a) for y, a, b in rij]


def cellen(cw, ch, seed, jit=.34, y0=0):
    """onregelmatige stenen, rondlopend: nummer, afstand tot de naad (pixels) en plek binnen de steen (-1..1)"""
    r = np.random.default_rng(seed); nx, ny = W // cw, H // ch + 3; best = np.full((H, W), 1e9); twd = best.copy(); idn = np.zeros((H, W), int); ox = np.zeros((H, W)); oy = ox.copy()
    for j in range(ny):
        for i in range(nx):
            px = (i + .5 * (j % 2) + r.uniform(-jit, jit)) * cw; py = y0 + (j - .5 + r.uniform(-jit, jit) * .7) * ch
            dx, dy = dx_(px % W), yy - py; d = np.hypot(dx / cw, dy / ch)
            m = d < best; twd = np.where(m, best, np.minimum(twd, d)); best = np.where(m, d, best); idn = np.where(m, j * nx + i, idn); ox = np.where(m, dx / cw * 2, ox); oy = np.where(m, dy / ch * 2, oy)
    return idn, (twd - best) * min(cw, ch), ox, oy


def cil(s, m, cx, hw, c, n=4, uit=(-.55, -.05, .55)):
    """rond voorwerp (zuil, pot, paal): licht links, schaduw rechts"""
    u = dx_(cx) / np.maximum(hw, .5); t = np.zeros((H, W), int)
    for g in uit[:n - 1]: t += u > g
    s.img[m] = (c + t)[m]


def zandhoop(s, x, y, a, h, zd, seed=0):
    """bergje zand: ronde top iets uit het midden, brede dunne voet; rechts van de golvende graat ligt schaduw"""
    X = dx_(x); u = X / a; c = .12 * np.sin(seed * 2.1); v = (u - c) / np.where(u < c, 1 + c, 1 - c); bol = np.clip(np.cos(np.clip(v, -1, 1) * np.pi / 2), 0, 1) ** 1.5
    prof = np.round(y - h * bol); m = (np.abs(u) < 1) & (yy >= prof) & (yy <= y + 1.9 * np.sqrt(np.clip(1 - u * u, 0, 1)))
    graat = c * a + 1 + (yy - (y - h)) * .45 + .8 * np.sin(yy * .9 + seed); s.img[m] = np.where(X < graat, zd + 1, zd + 2)[m]
    s.img[m & (yy < prof + 1) & (X < graat) & (u > -.8)] = zd; return m


# ================================================================ 1. Ground: De Zandloper
def gym_ground():
    s = Scene('gym_ground'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(116, 78, 78), (44, 24, 58), (116, 78, 78)]
    verloop2(s, [(0, (124, 84, 78), (46, 24, 64)), (47, (168, 118, 98), (106, 52, 88)), (48, (176, 132, 116), (112, 66, 104)), (70, (188, 144, 124), (104, 60, 102)), (111, (166, 120, 106), (66, 38, 82))])
    k_ = K([(62, 36, 48)], [(24, 12, 38)])
    sa = K([(255, 252, 255), (236, 228, 244), (210, 198, 228), (174, 158, 204)], [(214, 200, 255), (158, 138, 226), (116, 96, 188), (78, 60, 144)])
    ro = K([(108, 70, 68)], [(58, 32, 68)])
    ho = K([(236, 180, 106), (206, 138, 78), (156, 94, 58), (104, 58, 48)], [(250, 166, 78), (212, 116, 64), (146, 70, 64), (82, 38, 56)])
    zd = K([(255, 244, 192), (246, 214, 138), (236, 180, 106)], [(255, 250, 176), (255, 208, 92), (250, 166, 78)])
    hv = K([(236, 198, 122)], [(248, 188, 80)])
    gl = K([(244, 254, 255), (184, 230, 242), (128, 186, 212)], [(220, 255, 255), (120, 214, 246), (72, 132, 206)])
    vl = K([(204, 162, 140), (108, 70, 68), (108, 70, 68)], [(138, 86, 122), (58, 32, 68), (58, 32, 68)])
    lo = K([(255, 248, 200), (250, 218, 138), (232, 184, 104), (250, 218, 138)], [(255, 252, 200), (255, 214, 100), (244, 164, 70), (255, 214, 100)]); s.kring(lo, 4, 8)
    la = K([(255, 232, 150), (250, 206, 110)], [(255, 240, 160), (255, 190, 80)]); s.kring(la, 2, 30)
    s.img[:] = L
    # ---- achterwand: gelaagd gesteente in de nis
    for y0, a, f, p in ((13, 1.6, 3, .4), (22, 1.8, 2, 2.), (31, 1.5, 3, 4.1), (39, 1.4, 2, 5.)):
        k = y0 + a * np.sin(xx * 2 * np.pi / W * f * 2 + p) + .8 * np.sin(xx * 2 * np.pi / W * f * 5 + p); d = yy - np.round(k)
        aan = (np.sin(xx * 2 * np.pi / 64 + y0) > -.55) & (np.abs(dx_(76)) > 8) & (np.abs(dx_(211)) > 6); s.img[(d == 0) & aan] = ro; s.img[(d == 1) & aan & (np.sin(xx / 7. + y0) > -.3)] = ro
    # ---- zoutmuur links en rechts, met een grillige rand langs de nis
    idn, naad, ox, oy = cellen(32, 17, 5); golf = 2.2 * np.sin(yy / 5.) + 1.2 * np.sin(yy / 2.3 + 1)
    zout = ((xx < 66 + golf) | (xx > 220 - golf)) & (yy < HOR + 1)
    hang = 6 + 2.5 * np.abs(np.sin(xx * 2 * np.pi / 32)) + 4.5 * np.clip(np.sin(xx * 2 * np.pi / 19.7 + 1) * np.sin(xx * 2 * np.pi / 51 + 2), 0, 1); hang = hang[0]
    zout |= yy < hang
    lk = ox * .7 + oy; t = np.where(naad < 1.1, 3, np.where((lk < -.62) & (naad < 3.6), 0, np.where((lk > .55) & (naad < 3.4), 2, 1)))
    s.img[zout] = (sa + t)[zout]; q = zout & ~op(zout, 0, -1) & (yy < 30); s.img[q] = sa + 3
    s.img[zout & (op(~zout, -1, 0)) & (yy > 8) & (yy < HOR)] = sa + 3; s.img[zout & op(~zout, 1, 0) & (yy > 8)] = sa
    sch = ~zout & (op(zout, 0, 1) | op(zout, 0, 2)) & (yy < 30); s.img[sch] = ro; sch = ~zout & (op(zout, 1, 0) | op(zout, 2, 0) | op(zout, 3, 0)) & (yy < HOR) & (yy > 6); s.img[sch] = ro
    # plint en slagschaduw
    s.img[blok(0, 45, 255, 47)] = sa + 2; s.img[45] = sa; s.img[47] = sa + 3; s.img[46:48][:, np.arange(5, 256, 17)] = sa + 3; s.img[48:50] = vl + 2
    # ---- vloer: gebroken plavuizen in perspectief
    s.img[14:44][(s.img[14:44] == ro) & ~heel(s.img == ro, 6)[14:44]] = L
    t_, id2 = korst(64, 21, 26., 9, 20.); g = grens(id2) & (yy > 52) & (np.abs(xx - 248) > 2); g = heel(g & ~((yy < 57) & (np.abs(xx - 176) < 44)), 9)
    s.img[onder(g, 1) & (yy > 62)] = vl; s.img[g] = vl + 1
    # ---- mijnpoort links
    x0, x1 = 10, 46; s.img[blok(x0 + 6, 17, x1 - 6, 52)] = k_
    for (a, b) in ((x0 + 6, 0), (x1 - 9, 1)): s.img[blok(a, 20, a + 3, 51)] = ro
    for y in range(24, 52, 6): s.img[blok(x0 + 13, y, x1 - 13, y + 1)] = ho + 2; s.img[blok(x0 + 13, y, x1 - 13, y)] = ho + 1
    for a in (x0 + 11, x1 - 13): s.img[blok(a, 18, a + 1, 52)] = ho + 2; s.img[blok(a, 18, a, 52)] = ho + 1
    for a in (x0, x1 - 6):
        m = blok(a, 14, a + 6, 54); s.img[buiten(m)] = k_; cil(s, m, a + 3, 3, ho, 4, (-.7, .1, .7)); s.img[m & (yy == 54)] = ho + 3
        s.img[m & (np.abs(dx_(a + 3) + 1.2 * np.sin(yy / 4. + a)) < .6) & (np.sin(yy / 3.) > -.4)] = ho + 2
    m = blok(x0 - 5, 9, x1 + 5, 15); s.img[m] = ho + 1; s.img[m & ~op(m, 0, 1)] = ho; s.img[m & ~op(m, 0, -1)] = ho + 3
    s.img[m & (np.abs(yy - 12 - .8 * np.sin(xx / 5.)) < .6) & (np.sin(xx / 4.) > -.5)] = ho + 2; s.img[buiten(m)] = k_
    # ---- stortkokers met lopend zand
    def koker(cx, bak):
        m = blok(cx - 5, 6, cx + 5, 14); s.img[m] = ho + 1; s.img[blok(cx - 5, 6, cx + 5, 7)] = ho; s.img[blok(cx - 5, 14, cx + 5, 14)] = ho + 3; s.img[blok(cx + 4, 8, cx + 5, 13)] = ho + 2; s.img[blok(cx - 2, 11, cx + 2, 15)] = k_; s.img[buiten(m)] = k_
        a, y = 13, bak; m = vlak([(cx - a, y - 8), (cx + a, y - 8), (cx + a, y), (cx - a, y)]); s.img[m] = sa + 1; s.img[blok(cx - a, y - 3, cx + a, y)] = sa + 2; s.img[blok(cx - a, y - 3, cx + a, y - 3)] = sa + 3; s.img[blok(cx - a, y - 8, cx + a, y - 8)] = sa
        for u in (-5, 4): s.img[blok(cx + u, y - 2, cx + u, y)] = sa + 3
        s.img[buiten(m) & (yy > y - 9)] = k_; s.img[blok(cx - a, y + 1, cx + a, y + 1) & ~PLAT] = k_; zandhoop(s, cx, y - 5, a - 2, 9, zd, cx)
        s.img[blok(cx - a + 2, y + 2, cx + a + 3, y + 2) & ~PLAT] = vl + 2
        for d in (-1, 0, 1): s.img[16:y - 12, cx + d] = (lo + (-(yy + d * 3 + 40 * d) // 3) % 4)[16:y - 12, cx + d]
    koker(74, 57)
    koker(231, 55)
    # ---- de grote zandloper
    cx = 121; prof = lambda y: 2. + 17.5 * np.sin(np.clip((np.abs(y - 29.) - .5) / 19., 0, 1) * np.pi * .60) ** .9
    hw = prof(yy); X = dx_(cx); glas = (np.abs(X) <= hw) & (yy > 9) & (yy < 49)
    for a in (cx - 23, cx + 23):
        m = blok(a - 2, 8, a + 2, 50); s.img[m | buiten(m)] = k_; cil(s, m, a, 2.4, ho, 4, (-.6, .2, .7))
        for y in (11, 28, 45): q = blok(a - 3, y, a + 3, y + 2); s.img[q | buiten(q)] = k_; cil(s, q, a, 3.2, zd, 3, (-.4, .4))
    s.img[glas] = ro; s.img[glas & (X < hw * .2)] = ro
    s.img[glas] = np.where(X < -hw * .15, gl + 1, gl + 2)[glas]
    boven = glas & (yy >= 17 + 2.5 * (1 - np.abs(X) / 20)) & (yy < 30); s.img[boven] = np.where(X < -hw * .1, zd + 1, zd + 2)[boven]; s.img[boven & ~op(boven, 0, 1)] = zd
    hoop = glas & (yy > 29) & (yy >= 37 + np.abs(X) ** 1.15 * .42); s.img[hoop] = np.where(X + (yy - 40) * .4 < -1, zd + 1, zd + 2)[hoop]; s.img[hoop & ~op(hoop, 0, 1) & (X < 2)] = zd
    s.img[hoop & (np.abs(X) > hw - 2) & (X > 0)] = ho + 1; s.img[boven & (np.abs(X) > hw - 2) & (X > 0)] = ho + 1
    for d in (-1, 0, 1): s.img[27:38, cx + d] = (lo + (-(yy + d * 3) // 3) % 4)[27:38, cx + d]
    rg = rand(glas); s.img[rg] = np.where(X < 0, gl, gl + 2)[rg]; s.img[buiten(glas)] = k_
    for y0, y1 in ((12, 24), (35, 44)):                                      # lichtglans op het glas
        q = glas & (np.abs(X + hw * .66) < 1.1) & (yy >= y0) & (yy <= y1); s.img[q] = gl
    for y, a, b, dik in ((3, 28, 3.6, 4), (48, 30, 4., 4)):                      # ronde houten platen
        zij = np.zeros((H, W), bool); weg = glas & (yy < 48) if y > 9 else glas; weg = weg | (np.abs(np.abs(X) - 23) < 4) & (yy < 49) & (yy > 9)
        for k in range(dik + 1): zij |= el(cx, y + k, a, b)
        s.img[buiten(zij) & ~weg] = k_; m = el(cx, y, a, b); q = zij & ~m; s.img[q] = ho + 2; s.img[q & (X < -a * .55)] = ho + 1; s.img[q & (X > a * .62)] = ho + 3
        q = m & ~weg; s.img[q] = ho + 1; s.img[q & ~op(m, 0, -1)] = ho; s.img[q & ~op(m, 0, 1) & (X < 0)] = ho
        s.img[q & el(cx, y, a * .72, b * .6) & ~el(cx, y, a * .6, b * .36)] = ho + 2
    # ---- zand over de vloer
    for x, y, a, h, q in ((36, 70, 18, 4, 2), (108, 92, 13, 5, 4), (236, 94, 14, 5, 5)): zandhoop(s, x, y, a, h, zd, q)
    # ---- zoutkristallen
    def kristal(x, y, pts):
        for dx, w, h, sch in pts:
            p = [(x + dx - w, y), (x + dx - w + sch, y - h + w * 1.3), (x + dx + sch * 1.3, y - h), (x + dx + w + sch, y - h + w * 1.6), (x + dx + w, y)]; m = vlak(p); s.img[m] = np.where(dx_(x + dx) - sch * (y - yy) / h < .2, sa + 1, sa + 2)[m]
            s.img[m & (np.abs(dx_(x + dx) - sch * (y - yy) / h + w * .6) < .6)] = sa; s.img[m & (dx_(x + dx) - sch * (y - yy) / h > w * .55)] = sa + 3; s.img[rand(m) & (yy < y)] = k_
        s.img[el(x, y + .5, 11, 2.2) & (yy > y)] = vl + 2
    # ---- lantaarn in de nis
    x = 207; s.img[blok(x, 9, x, 17)] = k_; m = blok(x - 4, 18, x + 4, 31) & ~(blok(x - 4, 18, x - 3, 19) | blok(x + 3, 18, x + 4, 19)); s.img[m] = k_
    s.img[blok(x - 3, 19, x + 3, 20)] = ho + 1; s.img[blok(x - 3, 19, x, 19)] = ho; s.img[blok(x - 3, 29, x + 3, 30)] = ho + 1; s.img[blok(x - 3, 30, x + 3, 30)] = ho + 2; s.img[blok(x - 2, 22, x + 2, 27)] = zd + 1
    s.img[el(x, 25.4, 1.6, 2.6)] = la; s.img[x_ := el(x, 26.4, .9, 1.4)] = zd
    kristal(9, 88, ((-6, 3, 13, -3), (6, 3, 15, 3), (0, 4, 23, 0), (-2, 3, 9, -1), (4, 3, 8, 1)))
    # ---- podiums: rand van zout, geharkt zand erin
    for p, sd in ((FOE, 9), (ME, 12)):
        f = platform(s, p, (sa, sa + 1, sa + 2, vl + 2), sd, None, 5); s.img[(f < 1) & op(f >= 1, 0, 1)] = sa
        ho_ = np.arctan2((yy - p[1]) / p[3], dx_(p[0]) / p[2]); v = (f >= 1) & (s.img == sa + 2) & (np.abs(np.sin(ho_ * 11)) < .10) & (yy > p[1]) & (np.abs(dx_(p[0])) < p[2] * .72); s.img[v] = sa + 3
        s.img[f < .88] = zd + 1; s.img[(f < .88) & (yy < p[1]) & op(f >= .88, 0, 1)] = hv
        for a in (.70, .50, .30):                                            # geharkte voren, met onderbrekingen
            g = (f < a) & (op(f >= a, 0, 1) | op(f >= a, 0, -1)) & (np.sin(ho_ * 3 + a * 21) > -.62); s.img[g] = hv; s.img[op(g, 0, 1) & (yy < p[1]) & (f < a) & (s.img == zd + 1)] = zd + 1
    s.paletten = [[k_, *range(sa, sa + 4), *range(ho, ho + 4), vl, ro, zd, zd + 1, hv], [k_, *range(gl, gl + 3), zd, zd + 1, *range(ho, ho + 4), ro, la, la + 1],
                  [k_, *range(lo, lo + 4), zd, zd + 1, ho, *range(sa, sa + 4), ro], [k_, *range(gl, gl + 3), *range(lo, lo + 4), zd, zd + 1, ho, ro, ho + 1]]
    s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


# ================================================================ 2. Fire: De Lont
def vlam(s, x, y, a, h, buit, kern, seed=0, voet=None):
    """vuur uit tongen (druppelvorm met een buigende punt); in de kern lopen de vormen naar boven. voet = masker waar het vuur binnen moet blijven"""
    d = np.full((H, W), -9.); n = 3 if a > 5 else 2
    for i in range(n):
        q = (i - (n - 1) / 2) / max((n - 1) / 2, .5); q = q * .55; hh = h * (1. if i == n // 2 else (.62, .74)[(i + seed) % 2]); w = a * (.62 if n > 2 else .7)
        v = np.clip((y - yy) / hh, 0, 1); br = w * np.where(v < .25, .82 + .18 * np.sin(v / .25 * np.pi / 2), (1 - ((v - .25) / .75)) ** .85) + .2
        d = np.maximum(d, np.where((yy <= y) & (yy > y - hh), br - np.abs(dx_(x + q * a) - 1.6 * np.sin(v * 3.6 + seed + i) * v), -9))
    d = np.where((yy > y) & (yy <= y + 1), d[int(y)], d); m = d > 0
    if voet is not None: m &= voet
    s.img[m] = buit; k = m & (d > 1.1); s.img[k] = (kern + (((yy - y) + 2.2 * d + 90) // 3.2).astype(int) % 4)[k]; return m


def gym_fire():
    s = Scene('gym_fire'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(206, 150, 104), (92, 34, 48), (206, 150, 104)]
    verloop2(s, [(0, (226, 140, 88), (74, 22, 50)), (47, (238, 162, 104), (170, 58, 50)), (48, (240, 200, 148), (190, 84, 60)), (66, (248, 214, 162), (170, 70, 58)), (111, (236, 190, 136), (92, 32, 54))])
    k_ = K([(78, 32, 48)], [(34, 10, 32)])
    cl = K([(255, 238, 200), (250, 212, 158), (234, 166, 108), (198, 118, 78)], [(255, 222, 140), (248, 162, 86), (198, 88, 64), (126, 44, 58)])
    kl_ = K([(243, 197, 140)], [(236, 142, 76)])
    st = K([(208, 116, 72), (248, 186, 130)], [(116, 36, 48), (196, 82, 58)])
    vl = K([(255, 232, 188), (214, 164, 114)], [(214, 104, 66), (112, 42, 54)])
    go = K([(255, 224, 160)], [(252, 156, 72)])
    vb = K([(244, 122, 44)], [(255, 116, 40)])
    vu = K([(255, 252, 196), (255, 222, 104), (255, 186, 64), (255, 222, 104)], [(255, 255, 220), (255, 230, 110), (255, 180, 56), (255, 230, 110)]); s.kring(vu, 4, 10)
    re = K([(236, 78, 76), (178, 42, 66)], [(238, 58, 58), (138, 22, 56)])
    ta = K([(108, 212, 184), (54, 148, 142)], [(92, 150, 150), (44, 78, 104)])
    lu = K([(112, 196, 244), (240, 248, 255)], [(58, 48, 118), (120, 92, 160)])
    gr = K([(136, 220, 96), (64, 166, 82), (34, 102, 76)], [(196, 176, 70), (84, 112, 72), (38, 58, 66)])
    me = K([(170, 158, 184), (112, 96, 130), (72, 56, 88)], [(214, 128, 100), (112, 62, 88), (58, 30, 62)])
    s.img[:] = L
    # ---- wand: leempleister, op een paar plekken komt de steen erdoor
    for bx, by, n in ((44, 6, (2, 3, 2)), (112, 5, (1, 2)), (158, 9, (2, 3, 3, 1)), (186, 34, (3, 2)), (247, 39, (1,))):
        for j, q in enumerate(n):
            for i in range(q):
                m = blok(bx + i * 13 + (j % 2) * 6, by + j * 6, bx + i * 13 + (j % 2) * 6 + 11, by + j * 6 + 4); h = (op(~m, 1, 0) | op(~m, -1, 0)) & (op(~m, 0, 1) | op(~m, 0, -1)) & m
                m &= ~h; q_ = op(m, 1, 1) & ~m; s.img[q_] = st; s.img[m & ~op(m, 0, 1)] = st + 1
    s.img[0:3] = cl + 2; s.img[3] = cl + 3; s.img[0] = cl + 1
    s.img[44:48] = cl + 3; s.img[44] = cl + 2; s.img[47] = k_; s.img[48:50] = vl + 1
    # ---- vloer: lichte lemen tegels, naar het verdwijnpunt
    y = 111.; rij = []; d = 13.
    while y > 53: rij.append(int(round(y))); y -= d; d = max(d * .82, 3.4)
    for y in rij: s.img[y] = vl + 1; s.img[min(y + 1, 111)] = np.where(y > 62, vl, s.img[min(y + 1, 111)])
    for j, (a, b) in enumerate(zip(rij, rij[1:])):
        if b < 62: break
        for i in range(-9, 10):
            q = lambda y: 120 + (i + .5 * (j % 2)) * 26 * (y - 14) / 97
            if abs(q(a) - 120) < 126: s.img[lijn([(q(a), a), (q(b), b)]) & (yy > b) & (yy < a)] = vl + 1
    r = np.random.default_rng(4)
    for _ in range(26):                                                        # kleine putjes en schilfers in de tegels
        x, y = int(r.integers(4, 250)), int(r.integers(64, 108)); b = 2 + (y > 84)
        if (s.img[y - 1:y + 2, x - 1:x + b + 1] == L).all(): s.img[y, x:x + b] = vl + 1
    # ---- raam met rode gordijnen
    x0 = 127; m = blok(x0, 9, x0 + 22, 33); s.img[buiten(m)] = k_; s.img[m] = lu; s.img[m & (yy > 24)] = gr + 1; s.img[m & (yy > 21 + 2 * np.sin(xx / 3.)) & (yy <= 26)] = gr
    for a, b, q in ((x0 + 9, 16, 3), (x0 + 13, 17, 3)): s.img[m & el(a, b, q, 1.6)] = lu + 1
    s.img[blok(x0 + 11, 9, x0 + 11, 33)] = st; s.img[blok(x0, 20, x0 + 22, 20)] = st
    for a, q in ((x0, 1), (x0 + 22, -1)):
        br = 4 + 3 * np.clip((22 - yy) / 12, 0, 1); g = m & ((dx_(a) * q) <= br); s.img[g] = re; s.img[g & ((xx - x0) % 3 == 1)] = re + 1; s.img[g & op(~g, -q, 0)] = k_
    g = blok(x0 - 2, 8, x0 + 24, 13); s.img[buiten(g)] = k_; s.img[g] = np.where((xx - x0) % 6 < 3, re, re + 1)[g]
    g = blok(x0 - 2, 34, x0 + 24, 36); s.img[buiten(g)] = k_; s.img[g] = cl + 2; s.img[g & (yy == 34)] = cl + 1
    # ---- kasten met potten
    def pot(x, y, a, b):
        m = blok(x - 2, y - 7, x + 2, y - 7) | blok(x - 1, y - 6, x + 1, y - 6) | el(x, y - 2.5, 3.6, 3.2) & (yy <= y); s.img[m] = a; s.img[m & (dx_(x) > .5)] = b
    def kast(x0, voet):
        m = blok(x0, voet - 40, x0 + 31, voet); s.img[buiten(m)] = k_; s.img[m] = cl + 3; s.img[blok(x0, voet - 40, x0 + 31, voet - 37)] = cl + 1; s.img[blok(x0, voet - 40, x0 + 31, voet - 40)] = cl; s.img[blok(x0, voet - 36, x0 + 31, voet - 36)] = cl + 2
        for j in range(3):
            y = voet - 25 + j * 11; s.img[blok(x0 + 2, y - 9, x0 + 29, y)] = k_; s.img[blok(x0 + 2, y + 1, x0 + 29, y + 1)] = cl + 2
            for i in range(3): pot(x0 + 6 + i * 10, y, *[(ta, ta + 1), (cl + 2, st), (cl, cl + 2)][(i + 2 * j) % 3])
        s.img[blok(x0 - 1, voet + 1, x0 + 34, voet + 2)] = vl + 1
    kast(2, 53); kast(213, 51)
    # ---- de grote ronde oven
    cx = 75; P = np.array(boog([(16, 4), (14.4, 10), (16, 17), (22, 27), (30, 37), (36, 47), (37.2, 55), (36.4, 62)], 20)); hw = np.interp(yy, P[:, 1], P[:, 0]); X = dx_(cx); u = X / hw
    ov = (np.abs(X) <= hw) & (yy >= 5) & (yy <= 62) | el(cx, 62, 36.5, 6.6) & (yy > 61)
    s.img[(el(cx + 5, 65, 37, 6.4)) & ~ov & ~PLAT & (yy > 60)] = vl + 1; s.img[buiten(ov) & ~PLAT] = k_
    bocht = yy + 5.5 * (1 - np.clip(u * u, 0, 1)) * np.clip((yy - 8) / 30, 0, 1)
    g_ = u + .035 * np.sin(yy * .33 + 1)
    s.img[ov] = np.where(g_ < -.80, cl + 1, np.where(g_ < -.28, cl, np.where(g_ < .36, cl + 1, np.where(g_ < .82, cl + 2, cl + 3))))[ov]
    laag = np.floor((bocht - 13) / 6.2).astype(int); naad = ov & (laag != op_int(laag)) & (yy > 14)
    al = np.sin(np.arcsin(np.clip(u, -1, 1)) * 7 + laag * 2.4); don = np.where(g_ < .36, cl + 2, cl + 3); ln = heel(naad & (al > -.15), 4); s.img[ln] = don[ln]
    uk = X / np.interp(yy - (bocht - 13 - 6.2 * (laag + .5)), P[:, 1], P[:, 0]); hk = np.arcsin(np.clip(uk, -1, 1)) * 5.2 + .5 * (laag % 2); st_ = np.floor(hk); kop = ov & (st_ != np.roll(st_, 1, 1)) & (np.abs(u) < .93) & (np.sin(st_ * 5.3 + laag * 3.7) > .30) & (yy > 14); kop = heel(kop | ln, 7) & kop; s.img[kop] = don[kop]
    # gat bovenin, met gloed
    q = el(cx, 6, 17.5, 4.6); s.img[buiten(q | op(q, 0, 2))] = k_; s.img[op(q, 0, 2)] = cl + 2; s.img[op(q, 0, 2) & (X > 8)] = cl + 3; s.img[q] = cl + 1; s.img[q & (X < 4)] = cl; gat = el(cx, 6, 12.5, 2.7); s.img[gat] = k_; s.img[gat & (yy >= 6)] = vb; s.img[gat & (yy >= 7)] = vu + 1
    # stookmond
    mx = cx + 13; boogm = lambda a, y0, y1: (np.abs(dx_(mx)) <= a) & (yy >= y0 + a) & (yy <= y1) | (np.hypot(dx_(mx), yy - y0 - a) <= a + .3) & (yy < y0 + a)
    bu, mo = boogm(14, 34, 67), boogm(10, 38, 66); s.img[buiten(bu) & ov] = cl + 3; hoek = np.arctan2(yy - 48, dx_(mx)); s.img[bu] = np.where(dx_(mx) + (yy - 48) * .5 < 0, cl, cl + 1)[bu]
    voeg = bu & np.where(yy < 48, np.abs(np.sin(hoek * 4.5)) < .16, (yy - 48) % 7 == 0); s.img[voeg] = cl + 3; s.img[buiten(mo)] = k_; s.img[mo] = k_; s.img[bu & (yy > 66)] = cl + 2
    s.img[mo & (yy > 59)] = re + 1; s.img[mo & (yy > 64)] = vb
    basis = s.img.copy()
    # ---- gloed op de vloer, vuurkorven, cactussen
    def korf(x, y, m_, vuur):
        """vuurkorf: gietijzeren pot op pootjes met gouden rand"""
        a = 8 * m_; h = 11 * m_; X = dx_(x); b = a * (1 - .30 * np.clip((yy - y + h) / h, 0, 1) ** 2); m = (np.abs(X) <= b) & (yy >= y - h) & (yy <= y - 2)
        for q in (-1, 1): m |= blok(int(x + q * a * .5) - 1, y - 3, int(x + q * a * .5) + 1, y)
        if m_ > .7: s.img[el(x + 3, y, a * 1.15, 2.4 * m_) & (yy > y - 1) & ~m] = vl + 1
        s.img[buiten(m)] = k_; cil(s, m, x, b, me, 3, (-.35, .35))
        r_ = el(x, y - h, a + 1, 2.8 * m_); s.img[buiten(r_)] = k_; s.img[r_] = cl + 1; s.img[r_ & (X > a * .3)] = cl + 2; q = el(x, y - h, a - 1, 1.7 * m_); s.img[q] = k_
        vlam(s, x, int(y - h + .5), a - 1.5, vuur, vb, vu, x)
    def cactus(x, y, h, m_):
        w = 4.2 * m_; pa, ph = int(6 * m_), int(10 * m_); X = dx_(x)
        s.img[el(x + 3, y, pa + 3, 2.2) & (yy >= y - 1)] = vl + 1
        lijf = np.hypot(X, np.minimum(yy - (y - ph - h + w), 0)) <= w; lijf &= (yy <= y - ph) & (yy > y - ph - h - 2); arm = []
        for q, ya, yt in ((-1, y - ph - h * .40, y - ph - h * .74), (1, y - ph - h * .28, y - ph - h * .60)):
            aw = w * .62; ax = x + q * (w + aw + 1.5); b = np.zeros((H, W), bool)
            for i in np.linspace(0, 1, 14): b |= np.hypot(dx_(x + q * (w * .6) + (ax - x - q * w * .6) * np.sin(i * np.pi / 2)), yy - (ya - aw * 1.1 * (1 - np.cos(i * np.pi / 2)))) <= aw
            for yq in np.arange(yt, ya, .7): b |= np.hypot(dx_(ax), yy - yq) <= aw
            arm.append((b, ax, aw))
        al = lijf.copy()
        for b, *_ in arm: al |= b
        s.img[buiten(al)] = k_
        for b, ax, aw in arm: cil(s, b, ax, aw, gr, 3, (-.2, .45))
        cil(s, lijf, x, w, gr, 3, (-.35, .45)); s.img[buiten(lijf) & al & (yy > y - ph - h * .8)] = gr + 2
        for q in (-.1,): s.img[lijf & (np.abs(X - q * w) < .5) & (yy % 5 < 3) & (yy > y - ph - h + 3)] = gr
        for a_, b_ in ((x, y - ph - h), (arm[0][1], int(arm[0][0].any(1).argmax()))): s.img[blok(int(a_) - 1, b_ - 1, int(a_) + 1, b_)] = re; s.img[blok(int(a_), b_ - 1, int(a_), b_ - 1)] = re + 1
        p_ = vlak([(x - pa, y - ph), (x + pa, y - ph), (x + pa * .68, y), (x - pa * .68, y)]); r_ = blok(x - pa - 1, y - ph, x + pa + 1, y - ph + int(2.6 * m_)); al = p_ | r_
        s.img[buiten(al)] = k_; s.img[p_] = np.where(X < pa * .1, cl + 2, cl + 3)[p_]; s.img[r_] = np.where(X < pa * .3, cl + 1, cl + 2)[r_]
    def beeld(fel):
        s.img = basis.copy()
        g = (el(mx + 8, 74, 27, 6.5) if not fel else el(mx + 6, 76, 40, 9)) & ~PLAT & ~ov & (yy > 66) & (s.img != k_); s.img[g & (s.img == L)] = go
        vlam(s, mx, 65, 9.5, 18 if not fel else 25, vb, vu, 1, mo)
        if fel: vlam(s, cx, 7, 11, 15, vb, vu, 2)
        korf(129, 55, .62, 6 if not fel else 11); korf(118, 99, .9, 9 if not fel else 17); korf(233, 104, 1.1, 10 if not fel else 20); cactus(16, 95, 23, 1.); return s.img
    fel = beeld(True)
    # ---- podiums: gebakken klei met een rode band
    def podium(im):
        s.img = im
        for p in (FOE, ME):
            f = platform(s, p, (cl, cl + 1, cl + 3, vl + 1), None, None, 5); X, Y = dx_(p[0]) / p[2], (yy - p[1]) / p[3]; h = np.arctan2(Y, X)
            zij = (f >= 1) & (s.img == cl + 3) & (yy > p[1] - 2); s.img[zij & op(f < 1, 0, 1)] = cl + 2; s.img[zij & op(f < 1, 0, 2)] = cl + 2
            b = (f < .90) & (f > .72); s.img[b] = re; s.img[b & (op(f >= .90, 0, 1) | op(f <= .72, 0, 1)) ] = re + 1
            n = h / (2 * np.pi) * 36 % 1; s.img[b & (np.abs(f - .81) < np.where(np.abs(Y) > .5, .045, .035)) & (n < .5)] = cl
            for a, w in ((.56, .3), (.40, 2.), (.22, 4.2)):                         # draaigroeven van de pottenbakkersschijf
                g = (f < a) & (op(f >= a, 0, 1) | op(f >= a, 0, -1)) & (np.sin(h * 2 + w) > -.35); s.img[g] = kl_
        return s.img
    fel = podium(fel); s.img = podium(beeld(False)); s.anders = {1: fel}
    s.paletten = [[k_, *range(cl, cl + 4), st, st + 1, vl, vl + 1, re, re + 1, ta, ta + 1, kl_], [k_, *range(cl, cl + 4), vb, *range(vu, vu + 4), re + 1, vl, vl + 1, go],
                  [k_, *range(me, me + 3), cl + 1, cl + 2, cl + 3, vl, vb, *range(vu, vu + 4), vl + 1], [k_, lu, lu + 1, *range(gr, gr + 3), re, re + 1, cl + 1, cl + 2, cl + 3, vl, st, vl + 1]]
    s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


def op_int(a): q = np.roll(a, 1, 0); q[0] = a[0]; return q


# ================================================================ 3. Bug: De Stoet
def gym_bug():
    s = Scene('gym_bug'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(198, 122, 150), (58, 24, 88), (198, 122, 150)]
    verloop2(s, [(0, (252, 238, 206), (44, 26, 92)), (47, (255, 248, 228), (112, 52, 140)), (48, (246, 186, 200), (150, 58, 142)), (70, (248, 196, 208), (128, 50, 136)), (111, (238, 172, 192), (72, 30, 104))])
    k_ = K([(66, 32, 66)], [(22, 8, 44)])
    ge = K([(255, 226, 92), (240, 164, 58)], [(255, 236, 96), (246, 140, 60)]); ta = K([(124, 226, 200), (50, 160, 144)], [(84, 236, 224), (34, 128, 170)])
    ro = K([(255, 164, 214), (232, 94, 172)], [(255, 134, 224), (206, 54, 178)]); rd = K([(252, 112, 98), (204, 54, 84)], [(255, 104, 92), (186, 34, 92)]); bl = K([(148, 178, 255), (92, 114, 218)], [(118, 156, 255), (74, 76, 212)])
    bd = K([(176, 232, 100), (50, 160, 144)], [(150, 226, 110), (34, 128, 170)]); ha = K([(255, 254, 210), (255, 206, 84)], [(255, 255, 230), (255, 176, 70)]); s.kring(ha, 2, 26)
    ho = K([(240, 190, 126), (214, 148, 92), (160, 98, 70)], [(214, 132, 116), (164, 84, 104), (100, 44, 84)])
    cr = K([(255, 252, 238), (234, 216, 192)], [(206, 170, 236), (132, 82, 170)]); wi = K([(98, 80, 112)], [(56, 32, 86)])
    vl = K([(254, 216, 222), (214, 138, 164)], [(186, 82, 164), (78, 32, 106)])
    nf = K([(242, 178, 194)], [(116, 46, 126)]); in_ = K([(248, 226, 218)], [(178, 134, 214)])
    s.img[:] = L
    # ---- wand: creme planken, roze lambrisering, lichtblauwe lijst
    wl = K([(240, 222, 188)], [(66, 34, 114)])
    for x in range(6, W, 10): s.img[20:37, x] = wl
    s.img[0:3] = bl; s.img[2] = bl + 1; s.img[3] = k_
    s.img[37:48] = ro + 1; s.img[36] = ro; s.img[37] = ro; s.img[38] = rd + 1
    for x in range(1, W, 10): s.img[39:46, x] = rd + 1; s.img[39:46, (x + 1) % W] = ro
    s.img[46] = ro; s.img[47] = k_; s.img[48:50] = vl + 1
    # ---- slingers: twee lijnen vlaggetjes met plooien; ze wiegen (golfband), dus op deze lijnen staat verder niets
    kl = [rd, ta, ge, ro, bl]
    for (y0, dip, n, fase, l_) in ((5, 7, 4, 32, 7),):
        hg = lambda x: y0 + dip * 4 * (((x + fase) % (W / n)) / (W / n)) * (1 - ((x + fase) % (W / n)) / (W / n))
        for x in range(W): s.img[int(round(hg(x))), x] = k_
        for i, x in enumerate(np.arange(0, W, 12.8)):
            c = kl[i % 5]; a, b, m_ = x + 1.2, x + 11.2, x + 6.2; p = [(a, hg(a % W) + 1), (b, hg(b % W) + 1), (m_, hg(m_ % W) + l_ + 1)]; m = vlak(p) & (s.img != k_)
            s.img[m] = np.where(dx_(m_) < 0, c, c + 1)[m]
    # ---- vloer: roze planken
    y = 111.; rij = []; d = 11.
    while y > 52: rij.append(int(round(y))); y -= d; d = max(d * .84, 3.2)
    for y in rij: s.img[y] = vl + 1; s.img[min(y + 1, 111)] = np.where(y > 58, vl, s.img[min(y + 1, 111)])
    r = np.random.default_rng(8)
    for j, (a, b) in enumerate(zip(rij, rij[1:])):
        for i in range(-5, 6):
            q = lambda y: 120 + (i + (.0, .55, .25, .8)[j % 4]) * 56 * (y - 6) / 105
            if abs(q(a) - 120) < 126: s.img[lijn([(q(a), a), (q(b), b)]) & (yy > b) & (yy < a)] = vl + 1
        if a - b > 5:
            for _ in range(9):                                                 # houtnerf
                x, y, l_ = int(r.integers(4, 240)), int(r.integers(b + 3, a - 1)), int(r.integers(4, 10))
                if (s.img[y - 1:y + 2, x - 1:x + l_ + 1] == L).all(): s.img[y, x:x + l_] = nf
    # ---- raam en de vergulde poort met de grote trom
    x0 = 170; m = blok(x0, 22, x0 + 24, 35); s.img[buiten(m)] = k_; s.img[m] = bl; s.img[m & (yy > 30)] = bl + 1; s.img[blok(x0 + 12, 22, x0 + 12, 35)] = ho + 1
    for a, q in ((x0, 1), (x0 + 24, -1)):
        g = m & (dx_(a) * q <= 5); s.img[g] = ta; s.img[g & ((xx - x0) % 3 == 1)] = ta + 1; s.img[g & op(~g, -q, 0)] = k_
    g = blok(x0 - 2, 21, x0 + 26, 25); s.img[buiten(g)] = k_; s.img[g] = np.where((xx - x0) % 6 < 3, ta, ta + 1)[g]
    g = blok(x0 - 2, 36, x0 + 26, 37); s.img[buiten(g)] = k_; s.img[g] = ho; s.img[g & (yy == 37)] = ho + 1
    px = 221; po = lambda a, y0: (np.abs(dx_(px)) <= a) & (yy >= y0 + a) & (yy <= 49) | (np.hypot(dx_(px), yy - y0 - a) <= a + .3) & (yy < y0 + a)
    m = po(14, 20); s.img[buiten(m)] = k_; s.img[m] = np.where(dx_(px) < 2, ge, ge + 1)[m]; q = po(10, 24); s.img[buiten(q)] = k_; s.img[q] = ro + 1; s.img[q & ((xx - px) % 4 == 0)] = ro
    def trom(x, y, a, h, c, vel=None):
        """trom op de grond: creme vel, gekleurde kuip met zigzagkoord"""
        kuip = blok(x - a, y - h, x + a, y) | el(x, y, a + .3, a * .34); s.img[el(x + 3, y + 1, a + 2, a * .4) & (yy > y) & ~PLAT] = vl + 1; s.img[buiten(kuip)] = k_; cil(s, kuip, x, a, c, 2, (.15, 2))
        zz = [(x + a * np.sin(u), y - h + a * .34 * np.cos(u) + (2.5 if i % 2 else h - 1)) for i, u in enumerate(np.linspace(-1.35, 1.35, 8))]; s.img[lijn(zz) & kuip] = cr
        r_ = el(x, y - h, a + 1, a * .42); s.img[buiten(r_)] = k_; s.img[r_] = ge; s.img[r_ & (dx_(x) > a * .4)] = ge + 1; q = el(x, y - h - .3, a - 1, a * .30); s.img[q] = cr; s.img[q & (dx_(x) > a * .35)] = cr + 1
        s.img[el(x, y - h, a * .32, a * .10)] = c
    m = np.hypot(dx_(px), yy - 34) <= 8.2; s.img[buiten(m)] = k_; s.img[m] = ro; s.img[m & (dx_(px) + yy - 34 > 5)] = ro + 1; m = np.hypot(dx_(px), yy - 34) <= 6; s.img[m] = cr; s.img[m & (dx_(px) + yy - 34 > 4)] = cr + 1
    m = np.hypot(dx_(px), yy - 34) <= 2.4; s.img[m] = ro + 1
    # ---- praalwagens
    def bloem(x, y, r_, c, draai=0.):
        n = 6; al = np.zeros((H, W), bool); bb = []
        for i in range(n):
            a = 2 * np.pi * i / n + draai; b = np.hypot(dx_(x + np.cos(a) * r_ * .60), yy - y - np.sin(a) * r_ * .60) <= r_ * .42 + .2; al |= b; bb.append((a, b))
        al |= np.hypot(dx_(x), yy - y) < r_ * .6; s.img[buiten(al)] = k_; s.img[al] = c
        for i, (a, b) in enumerate(bb):                                        # elk blad licht naar linksboven, schaduw aan de buitenrand rechtsonder, een naad ertussen
            X, Y = dx_(x + np.cos(a) * r_ * .60), yy - y - np.sin(a) * r_ * .60; s.img[b & (X * .6 + Y * .8 > r_ * .16)] = c + 1
            if r_ > 5.5: q = lijn([(x + np.cos(a + np.pi / n) * r_ * .3, y + np.sin(a + np.pi / n) * r_ * .3), (x + np.cos(a + np.pi / n) * r_ * .72, y + np.sin(a + np.pi / n) * r_ * .72)]) & al; s.img[q] = c + 1
        q = np.hypot(dx_(x), yy - y) <= r_ * .34; s.img[buiten(q)] = c + 1; s.img[q] = ha; s.img[q & (dx_(x) + yy - y > r_ * .16)] = ha + 1 if r_ > 5.5 else ha
    def bladeren(items):
        t = bollen(items, 2, 5, blad=.12); s.img[buiten(t > 0)] = k_; s.img[t > 0] = (bd + t - 1)[t > 0]
    def wagen(x, y, w, m, rok, tuin):
        """praalwagen: planken bak met gouden randen, rok van vlaggetjes en wielen; y = onderkant van de wielen"""
        R = lambda v: int(round(v * m)); h = w // 2; x0, x1 = x - h, x + h; yr, yb, yt = y - R(3), y - R(10), y - R(25)
        s.img[(vlak([(x0 + 2, y - 1), (x1 + R(5), y - 1), (x1 + R(8), y + R(2)), (x0 + R(3), y + R(2))])) & ~PLAT] = vl + 1
        bak = blok(x0, yt, x1, yb); s.img[buiten(bak)] = k_; s.img[bak] = ho + 1; s.img[bak & (yy <= yt + 1)] = ho
        for q in range(yt + R(5), yb, max(R(5), 3)):
            s.img[bak & (yy == q)] = ho + 2; s.img[bak & (yy == q + 1)] = ho
        for i, q in enumerate(range(x0 + R(9), x1 - 2, R(15))): z = yt + R(5) * (i % 3); s.img[blok(q, z + 1, q, min(z + max(R(5), 3) - 1, yb))] = ho + 2
        rk = blok(x0, yb + 1, x1, yr); s.img[rk] = k_; v = R(8)
        for i in range(-(-(w + 1) // v)):
            a = x0 + i * v; c = rok[i % 2]; q = vlak([(a, yb + 1), (a + v - 1, yb + 1), (a + (v - 1) / 2, yr)]) & (xx <= x1) & (yy > yb); s.img[q] = c; s.img[q & (xx > a + (v - 1) / 2)] = c + 1
        for a in (x0 + R(9), x1 - R(9)):
            q = np.hypot(dx_(a), yy - y + R(4.4)) <= 4.4 * m; s.img[buiten(q)] = k_; s.img[q] = wi; s.img[np.hypot(dx_(a), yy - y + R(4.4)) <= 2 * m] = ge; s.img[q & (np.hypot(dx_(a) + 1, yy - y + R(4.4) + 1) > 4.4 * m - .3) & (dx_(a) > 0)] = k_
        lat = blok(x0 - 1, yb - R(1), x1 + 1, yb + 1); s.img[buiten(lat)] = k_; s.img[lat] = ge; s.img[lat & (yy == yb + 1)] = ge + 1
        for a in (x0, x1 - 1):
            q = blok(a, yt - R(1), a + 1, yb); s.img[buiten(q)] = k_; s.img[q] = ge; s.img[q & (xx == a + 1)] = ge + 1
        tuin(x, yt, yb, m, h)
        for a in (x0, x1): q = np.hypot(dx_(a), yy - (yb - R(6))) <= 2.4 * m; s.img[buiten(q)] = k_; s.img[q] = rok[0]; s.img[q & (dx_(a) + yy - (yb - R(6)) > .8 * m)] = rok[0] + 1
    def vol(x, yt, yb, m, h):
        bladeren([(x - h * .72, yt - 1 * m, 8 * m, 6 * m), (x + h * .74, yt - 1 * m, 8 * m, 6 * m), (x - h * .3, yt - 9 * m, 8 * m, 7 * m), (x + h * .32, yt - 9 * m, 8 * m, 7 * m)])
        for dx, dy, r_, c, q in ((-.36, -13, 9.5, ge, .2), (.36, -14, 9.5, ta, .5)): bloem(x + dx * h, yt + dy * m, r_ * m, c, q)
        bladeren([(x + u * h, yt + (7 + abs(u) * 2) * m, 6 * m, 5 * m) for u in (-.86, .86, -.5, .5, -.18, .18)])
        for dx, dy, r_, c, q in ((-.68, 1.5, 8.6, ro, .1), (.70, 1, 8.6, bl, .4), (.02, 2.5, 9, rd, .3)): bloem(x + dx * h, yt + dy * m, r_ * m, c, q)
    def boeket(x, yt, yb, m, h):
        for z, cc in ((-1, (ro, ge)), (1, (bl, rd))):
            c = x + z * h * .58; bladeren([(c - 6 * m, yt + 4 * m, 7 * m, 6 * m), (c + 6 * m, yt + 4 * m, 7 * m, 6 * m), (c, yt + 8 * m, 7 * m, 4 * m)]); bloem(c + 5 * m, yt - 5 * m, 8.4 * m, cc[1], .5); bloem(c - 5 * m, yt + 1 * m, 8.4 * m, cc[0], .1)
    wagen(136, 52, 34, .62, (ta, cr), vol); wagen(87, 66, 44, .86, (ro, ge), boeket); wagen(29, 86, 58, 1.22, (ta, cr), vol)
    trom(117, 99, 8, 9, ro); trom(238, 102, 9, 10, ta)
    # ---- podiums: creme met een ingelegde bloem, vlaggetjes langs de rand
    for p in (FOE, ME):
        f = platform(s, p, (cr, cr, ro + 1, vl + 1), None, None, 6); X, Y = dx_(p[0]) / p[2], (yy - p[1]) / p[3]; h = np.arctan2(Y, X)
        zk = np.where(np.abs(X) < 1, p[1] + p[3] * np.sqrt(np.clip(1 - X * X, 0, 1)), 0); hh = np.arcsin(np.clip(X, -1, 1)) * 13 / np.pi * 2; fr = hh % 1; zij = (f >= 1) & (s.img == ro + 1) & (yy > p[1] - 1)
        d = yy - zk; tr = zij & (d < 1 + 5.4 * (1 - np.abs(fr - .5) * 2)); s.img[tr] = np.where(np.floor(hh).astype(int) % 2, ge, cr)[tr]
        b = (f < .90) & (f > .82); s.img[b] = ro; bl_ = .36 + .30 * np.abs(np.cos(h * 3)) ** .8
        g = (f < bl_) & (op(f >= bl_, 0, 1) | op(f >= bl_, 0, -1) | op(f >= bl_, 1, 0) | op(f >= bl_, -1, 0)); s.img[g] = in_
        s.img[(f < .20)] = in_
    s.banden = [(0, 0, 0), (4, 0, 4), (20, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


# ================================================================ 4. Grass: Het Dakraam
SLA = ('...o.ooo.o...', '..omommmomo..', '.omllmlmllmo.', 'omdlmlllmldmo', '.omlmlllmlmo.', 'omdlmlmlmldmo', '.omddmlmddmo.', '..odmdddmdo..', '...ooooooo...')


def gym_grass():
    s = Scene('gym_grass'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(50, 66, 84), (18, 20, 48), (50, 66, 84)]
    verloop2(s, [(0, (52, 78, 110), (14, 18, 52)), (47, (98, 132, 156), (44, 50, 104)), (48, (104, 126, 132), (54, 62, 104)), (70, (98, 120, 128), (46, 52, 96)), (111, (72, 92, 108), (24, 28, 66))])
    k_ = K([(28, 24, 46)], [(10, 8, 30)])
    gs = K([(18, 52, 88), (30, 94, 104)], [(12, 20, 62), (28, 52, 104)]); fr = K([(180, 206, 226), (112, 142, 176)], [(116, 128, 200), (66, 74, 140)])
    wl = K([(72, 102, 132)], [(28, 32, 78)]); li = K([(154, 180, 180)], [(150, 102, 92)])
    bs = K([(110, 82, 102), (220, 134, 106)], [(62, 40, 88), (250, 130, 74)])
    lt = K([(255, 240, 192), (236, 184, 122)], [(255, 240, 156), (252, 172, 78)]); tr = K([(182, 130, 96), (130, 90, 80), (88, 60, 70), (56, 40, 58)], [(150, 86, 88), (92, 54, 84), (56, 34, 68), (32, 20, 50)])
    vl = K([(66, 84, 98), (122, 146, 152)], [(26, 30, 68), (88, 82, 116)]); lv = K([(250, 222, 164)], [(255, 206, 112)])
    wa = K([(38, 110, 178), (26, 78, 146)], [(36, 70, 156), (22, 38, 112)]); wr = K([(156, 220, 244), (38, 110, 178), (88, 166, 216)], [(156, 196, 255), (36, 70, 156), (86, 128, 214)]); s.kring(wr, 3, 16)
    gr = K([(206, 242, 116), (120, 206, 78), (48, 142, 84), (98, 184, 80)], [(236, 246, 110), (118, 190, 74), (32, 112, 88), (94, 162, 78)])
    ro = K([(206, 92, 148), (124, 48, 104)], [(190, 62, 140), (92, 30, 96)]); ge = K([(255, 222, 84)], [(255, 236, 100)])
    s.img[:] = L
    # ---- wand: grijsblauwe delen op een voet van baksteen
    for y in (18, 24, 30, 36): s.img[y] = wl
    s.img[38:48] = bs; s.img[37] = k_; s.img[38] = tr; s.img[39] = tr + 2; s.img[43] = tr + 2; s.img[47] = k_
    for j, y in enumerate((40, 44)): s.img[y:y + 3, (np.arange(0, W, 8) + 4 * j) % W] = tr + 2
    s.img[48:50] = vl
    # ---- vloer: grote natuurstenen tegels
    y = 111.; rij = []; d = 14.
    while y > 54: rij.append(int(round(y))); y -= d; d = max(d * .78, 3.6)
    for y in rij: s.img[y] = vl; s.img[min(y + 1, 111)] = np.where(y > 62, vl + 1, s.img[min(y + 1, 111)])
    for j, (a, b) in enumerate(zip(rij, rij[1:])):
        if b < 60: break
        for i in range(-7, 8):
            q = lambda y: 120 + (i + .5 * (j % 2)) * 34 * (y - 14) / 97
            if abs(q(a) - 120) < 126: s.img[lijn([(q(a), a), (q(b), b)]) & (yy > b) & (yy < a)] = vl
    r = np.random.default_rng(6)
    for _ in range(34):
        x, y = int(r.integers(4, 240)), int(r.integers(66, 108)); b = 2 + (y > 84)
        if (s.img[y - 1:y + 3, x - 1:x + b + 2] == L).all(): s.img[y, x:x + b] = vl; s.img[y + 1, x + 1:x + b + 1] = vl + 1
    # ---- glazen dak
    s.img[0:11] = gs
    for x in range(0, W, 32):
        for a, w in ((6, 5), (14, 2)): q = vlak([(x + a + 7, 0), (x + a + 7 + w, 0), (x + a + w, 10), (x + a, 10)]) & (yy < 11); s.img[q] = gs + 1
        s.img[0:11, x:x + 2] = fr + 1; s.img[0:11, x] = fr
    s.img[11] = fr; s.img[12] = fr + 1; s.img[13] = k_
    # ---- raam met groene luiken
    x0 = 192; m = blok(x0, 18, x0 + 32, 34); s.img[buiten(m)] = k_; s.img[m] = gs + 1; s.img[m & (yy % 3 == 0)] = gs; g = blok(x0 + 9, 18, x0 + 23, 34); s.img[g] = fr; g = blok(x0 + 11, 20, x0 + 21, 32); s.img[g] = gs + 1; s.img[g & (yy + (xx - x0) * .5 > 33)] = gs; s.img[blok(x0 + 16, 20, x0 + 16, 32) | blok(x0 + 11, 26, x0 + 21, 26)] = fr
    for a in (x0 + 8, x0 + 24): s.img[blok(a, 18, a, 34)] = k_
    # ---- beek: uit een poortje in de muur, naar linksvoor
    li_, re_ = [(8, 51), (1, 62), (-14, 80), (-26, 95)], [(28, 51), (28, 62), (21, 76), (6, 90), (-8, 98)]
    kort = dx_(0) > -13; bed = kort & vlak([(a - 3, b) for a, b in li_] + [(a + 3, b + 1) for a, b in re_[::-1]]) & ~PLAT; wat = kort & vlak(li_ + re_[::-1]) & ~PLAT
    s.img[op(bed, 0, 1) & ~bed & ~PLAT] = vl; s.img[bed] = fr; s.img[bed & (op(~bed, 0, -1) | op(~bed, -1, 0))] = fr + 1; s.img[bed & ((yy * 1 + (xx > 12) * 3) % 8 == 0) & ~wat] = fr + 1
    s.img[wat] = wa; s.img[wat & (op(~wat, 0, 1) | op(~wat, 1, 0) | op(~wat, 0, 2))] = wa + 1
    r = np.random.default_rng(3)
    for y in range(54, 96, 3):
        xs = np.nonzero(wat[y] & ~op(~wat, 0, 2)[y])[0]; xs = np.sort((xs + 128) % W - 128)
        if len(xs) < 9: continue
        for u in (.14, .58) if (y // 3) % 2 else (.36, .78):
            a = int(xs[0] + u * len(xs)); l_ = int(4 + (y - 52) / 9)
            for i in range(l_):
                Y, X = y + (i in (0, l_ - 1)), (a + i) % W
                if wat[Y, X]: s.img[Y, X] = wr + -(y // 3) % 3
    m = blok(5, 22, 30, 50); s.img[buiten(m)] = k_; s.img[m] = fr + 1; s.img[blok(5, 22, 30, 24)] = fr; s.img[blok(5, 22, 7, 50)] = fr; q = blok(10, 28, 25, 50); s.img[q] = k_
    for x in range(11, 25): s.img[33:52, x] = (wr + (-((yy[33:52, x] + [0, 5, 2, 7, 3, 9, 1, 6, 4, 8, 2, 5, 0, 7][x - 11]) // 3)) % 3)
    s.img[blok(11, 33, 24, 33)] = fr
    s.img[el(18, 52, 9, 1.8)] = fr
    def lelie(x, y, a):
        q = el(x, y + 1, a, a * .36); s.img[q] = wa + 1; q = el(x, y, a, a * .36); s.img[q] = gr + 1; s.img[q & op(~q, 0, 1) & (dx_(x) < a * .5)] = lt; s.img[q & (np.abs(yy - y + dx_(x) * .3) < .6) & (dx_(x) > 0)] = wa + 1
    lelie(17, 66, 5); lelie(1, 81, 6)
    # ---- de reusachtige boomstam
    cx = 112; hw = np.interp(yy, [0, 14, 26, 36, 44, 50, 54], [25, 25.5, 28, 32, 36.5, 38, 38.5]); X = dx_(cx) + 1.5 * np.sin(yy / 13.); u = X / hw
    voet = 54 - 4 * np.abs(u) ** 2; st = (np.abs(u) <= 1) & (yy <= voet); tn = np.full((H, W), -1)
    def bast(m, u, golf):
        """schors: vijf tinten van licht (links) naar donker, met lange groeven die de vorm volgen"""
        g = u + .05 * np.sin(golf * .35 + u * 9); t = np.where(g < -.62, 1, np.where(g < -.05, 0, np.where(g < .42, 1, np.where(g < .82, 2, 3)))); tn[m] = t[m]
    bast(st, u, yy)
    for a, f, ln in ((-.84, 0, .1), (-.66, 2, -.2), (-.47, 4, -.5), (-.27, 1, -.1), (-.08, 5, -.45), (.10, 3, -.2), (.27, .5, -.5), (.44, 2.6, -.1), (.60, 4.4, -.4), (.76, 1.4, -.2), (.90, 3.3, -.3)):
        lyn = np.abs(u - a - .022 * np.sin(yy / 4.5 + f)) * hw; aan = np.sin(yy / 8. + f * 2.1) > ln
        q = st & (lyn < .8) & aan; tn[q] = np.minimum(tn[q] + 2 - (a > .5), 3); q = st & (np.abs((u - a) * hw - .022 * hw * np.sin(yy / 4.5 + f) - 1.4) < .55) & aan & (a < .5); tn[q] = np.maximum(tn[q] - 1, 0)
    alles = st.copy()
    for pts, w0, w1 in (([(98, 40), (82, 47), (68, 50), (57, 54)], 15, 5), ([(126, 40), (138, 46), (145, 48), (150, 48.6)], 13, 4), ([(112, 44), (117, 49), (120, 50.5)], 16, 5), ([(104, 42), (96, 54), (86, 61), (76, 66)], 18, 7), ([(112, 44), (108, 55), (104, 62), (99, 66.5)], 17, 7)):
        m, fx, w = tak(pts, w0, w1); m &= ~PLAT; nieuw = m & (yy > 42 - 3 * np.cos(xx / 5.)); rnd = buiten(m) & alles & (yy > 47); tn[rnd] = 3; bast(nieuw, fx * .9, yy + xx * .5); alles |= nieuw
        for a in (-.35, .25): q = nieuw & (np.abs(fx - a - .1 * np.sin(w * 14 + a * 5)) < .12) & (np.sin(w * 17 + a * 9) > -.3); tn[q] = np.minimum(tn[q] + 1, 3)
    sch = (op(alles, 5, 2) | op(alles, 3, 1)) & ~alles & (yy > 49) & ~PLAT; s.img[sch] = vl
    s.img[buiten(alles) & (yy > 13) & ~PLAT] = k_; s.img[alles] = (tr + tn)[alles]; s.img[0:14][buiten(alles)[0:14]] = k_
    # ---- plantenbakken en een varen in een pot
    def bak(x, y, w, soort):
        h = w // 2; g = vlak([(x - h + 3, y - 15), (x + h - 3, y - 15), (x + h, y - 7), (x - h, y - 7)]); m = blok(x - h, y - 7, x + h, y)
        s.img[(vlak([(x + h, y - 9), (x + h + 5, y - 4), (x + h + 4, y + 2), (x - h + 3, y + 2)])) & ~PLAT] = vl; s.img[buiten(g | m)] = k_; s.img[g] = k_ if soort else tr + 1; s.img[g & (op(~g, 1, 0) | op(~g, -1, 0) | op(~g, 0, 1))] = lt + 1 if soort else lt
        s.img[m] = tr + 1 if soort else lt + 1; s.img[blok(x - h, y - 7, x + h, y - 6)] = lt + 1 if soort else lt; s.img[blok(x - h, y - 3, x + h, y - 3)] = vl if soort else tr + 1
        for q in (x - h + 2, x + h - 2): s.img[y - 5, q % W] = s.img[y - 1, q % W] = vl if soort else tr + 1
        if soort == 0:                                                         # kroppen sla, in het licht
            for a, b in [(x + q, y - 18) for q in (-17, -6, 5)] + [(x + q, y - 12) for q in (-18, -6, 6)]:
                for j, rij_ in enumerate(SLA):
                    for i, c in enumerate(rij_):
                        if c != '.': s.img[b + j, a + i] = {'o': k_, 'd': gr + 2, 'm': gr + 1, 'l': gr}[c]
            return
        for j, (yb, n) in enumerate(((y - 13, 3), (y - 8, 3))):
            for i in range(n):
                a = x + (i - (n - 1) / 2) * (w - 6 - (1 - j) * 3) / n
                t_ = bollen([(a, yb + 1, 5.4, 3.4)], 2, 9 + i, blad=.2); s.img[buiten(t_ > 0)] = k_; s.img[t_ > 0] = (gr + t_)[t_ > 0]
                for b, c in ((-3, -1), (1, -3), (3, 0), (-1, 1)): q = np.hypot(dx_(a + b), yy - yb - c) <= 1.9; s.img[q] = ge; s.img[q & (dx_(a + b) + yy - yb - c > 1)] = lt + 1
    bak(231, 104, 32, 1)
    def varen(x, y):
        p_ = vlak([(x - 6, y - 10), (x + 6, y - 10), (x + 4, y), (x - 4, y)]); q = p_ | blok(x - 7, y - 11, x + 7, y - 8); s.img[blok(x - 3, y + 1, x + 8, y + 1) & ~PLAT] = vl; s.img[buiten(q)] = k_; s.img[p_] = np.where(dx_(x) < 1, tr, tr + 1)[p_]; s.img[q & (yy <= y - 8)] = tr; s.img[q & (yy <= y - 8) & (dx_(x) > 3)] = tr + 1
        for a, l_, br in ((-2.75, 13, 2.4), (-.4, 13, 2.4), (-2.3, 15, 2.6), (-.85, 15, 2.6), (-1.9, 15, 2.6), (-1.25, 16, 2.6)):
            b = s.img.copy(); groot_blad(s, x, y - 11, l_, a, br, 900, krom=.045 * l_); m = s.img >= 900; s.img[m] = np.array([gr, gr + 2, gs + 1])[s.img[m] - 900]; s.img[buiten(m) & ~np.isin(s.img, (gr, gr + 2, gs + 1))] = k_
    varen(231, 54)
    # ---- licht: wat in de bundel valt krijgt zijn lichte kleur; het verloop zelf wordt per plek een eigen kleur
    basis = s.img.copy(); hoger = {wl: vl + 1, bs: bs + 1, tr: lt, tr + 1: lt + 1, tr + 2: tr, tr + 3: tr + 1, vl: lt + 1, vl + 1: lt, gr + 1: gr, gr + 2: gr + 1, gr + 3: gr + 2}
    def licht(im, lucht_, poel, luik):
        im = im.copy(); m = (lucht_ & (yy > 13) | poel) & ~PLAT; oud = im.copy()
        for a, b in hoger.items(): im[m & (oud == a)] = b
        im[m & (oud == tr + 2) & ~alles & (yy < 48) & (yy > 39)] = tr + 1; im[m & (oud == L) & (yy < 48)] = li; im[m & (oud == L) & (yy >= 48)] = lv
        for a, b in luik: q = blok(a, 1, b, 9); im[buiten(q)] = k_; im[q] = lt; im[blok(a, 7, b, 9)] = lv; im[0, a - 1:b + 2] = im[10, a - 1:b + 2] = k_
        s.img = im; bak(85, 97, 38, 0); return s.img
    l1 = vlak([(34, 13), (60, 13), (116, 68), (112, 80), (54, 84)]); p1 = el(84, 82, 31, 16); s.img = licht(basis, l1, p1, [(33, 62)])
    l2 = vlak([(163, 13), (188, 13), (150, 50), (120, 58), (92, 58)]) & ((yy < 48) | alles & (yy < 58) & (xx < 136)); fel = licht(basis, l1 | l2, p1, [(34, 63), (161, 190)])
    # ---- podiums: reuzenlelieblad, groen met een roze onderkant
    def podium(im):
        s.img = im
        for p in (FOE, ME):
            f = platform(s, p, (gr, gr + 1, ro, vl), None, None, 5); X, Y = dx_(p[0]) / p[2], (yy - p[1]) / p[3]; h = np.arctan2(Y, X); zij = (f >= 1) & (s.img == ro) & (yy > p[1] - 2)
            s.img[zij & op(~zij & (f >= 1), 0, -1)] = ro + 1; s.img[zij & op(~zij & (f >= 1), 0, -2)] = ro + 1; s.img[zij & (np.abs(np.sin(h * 15)) < .16)] = ro + 1
            s.img[(f < 1) & op(f >= 1, 0, 1)] = gr; s.img[(f < .93) & (f > .93 - .035) & (Y < .2)] = gr + 3     # opstaande rand: licht van binnen, daarachter een zachte schaduw
            n = 9; a = (h + np.pi) / (2 * np.pi) * n + .10 * np.sin(f * 5); m_ = np.abs(a % 1 - .5) * 2 * np.pi / n; dik = np.where(np.abs(Y) > np.abs(X) * .8, .034, .016)          # negen nerven, die zich voor de rand splitsen
            w = np.clip(f - .52, 0, 1) * .62; v = (np.abs(m_ - w) * f < dik) & (f < .84) & (f > .12); s.img[v] = gr + 3; s.img[f <= .12] = gr + 3
        return s.img
    fel = podium(fel); s.img = podium(licht(basis, l1, p1, [(33, 62)])); s.anders = {1: fel}
    s.paletten = [[k_, lt, lt + 1, *range(tr, tr + 4), li, bs, bs + 1, lv, wl, vl, vl + 1], [k_, *range(tr, tr + 4), wl, bs, vl, gs, gs + 1, fr, fr + 1, gr, gr + 2],
                  [k_, *range(wr, wr + 3), wa, wa + 1, fr, fr + 1, vl, vl + 1, lt, lv, li, gr + 1], [k_, *range(gr, gr + 4), ro, ro + 1, ge, lt, lt + 1, lv, vl, vl + 1, tr + 1]]
    s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


# ####################################################################### RONDE 2: echte ruimte ##########################################
# De zalen van versie 2 zijn driedimensionaal opgebouwd en worden per pixel doorgerekend: camera, licht van linksboven, slagschaduw en
# aanraakschaduw kloppen daardoor vanzelf. Het licht wordt in vier tot zes vaste tinten per materiaal gezet, zodat het pixelart blijft.
# Eenheden: 10 = ooghoogte. Schermplek van een punt: x = 120 + 400 X / Z, y = -30 + 400 (10 - Y) / Z. De achterwand staat op Z = 51 (lijn 48).
BR, OOG, F0, YH = 256, 10., 400., -30.
ZW = F0 * OOG / (48 - YH)
KX = (np.arange(W) + 8) % W - 8                                                # kolom 248-255 = net links van het beeld: schudden toont geen naad
SOL = np.array([-.52, .66, -.54]); SOL = SOL / np.linalg.norm(SOL)
def grond(sx, sy): z = F0 * OOG / (sy - YH); return np.array([(sx - 120) * z / F0, 0., z])
def maat(sy): return (sy - YH) / OOG                                            # pixels per eenheid voor iets dat op lijn sy staat


def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def bol3(p, c, r): return np.sqrt(sum((p[i] - c[i]) ** 2 for i in range(3))) - r
def ei3(p, c, r):
    q = [(p[i] - c[i]) / r[i] for i in range(3)]; k0 = np.sqrt(sum(v * v for v in q)); k1 = np.sqrt(sum((q[i] / r[i]) ** 2 for i in range(3))); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def doos3(p, c, h, r=.06):
    q = [np.abs(p[i] - c[i]) - h[i] + r for i in range(3)]; return np.sqrt(sum(np.maximum(v, 0) ** 2 for v in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - r
def staaf3(p, a, b, r1, r2=None):
    """ronde staaf van a naar b, met een straal die verloopt"""
    r2 = r1 if r2 is None else r2; a, b = np.array(a, float), np.array(b, float); v = b - a; w = [p[i] - a[i] for i in range(3)]
    t = np.clip(sum(w[i] * v[i] for i in range(3)) / (v @ v), 0, 1); return np.sqrt(sum((w[i] - t * v[i]) ** 2 for i in range(3))) - (r1 + (r2 - r1) * t)
def veel(u, v, pts):
    """afstand tot een veelhoek in het vlak (binnen negatief)"""
    d = np.full(np.shape(u), 1e9); s_ = np.ones(np.shape(u)); n = len(pts)
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[i - 1]; ex, ey = bx - ax, by - ay; wx, wy = u - ax, v - ay; t = np.clip((wx * ex + wy * ey) / max(ex * ex + ey * ey, 1e-9), 0, 1)
        d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2); c = (v >= ay, v < by, ex * wy > ey * wx); om = (c[0] & c[1] & c[2]) | (~c[0] & ~c[1] & ~c[2]); s_ = np.where(om, -s_, s_)
    return s_ * np.sqrt(d)
def draai3(p, c, pts):
    """omwentelingslichaam: pts = (straal, hoogte) langs de buitenkant; wordt langs de as gesloten"""
    r = np.hypot(p[0] - c[0], p[2] - c[2]); return veel(r, p[1] - c[1], [(-.5, pts[0][1])] + list(pts) + [(-.5, pts[-1][1])])
def glad(pts, n=6): return boog(pts, n)


class Ding:
    """f = afstandsfunctie, (c, r) = bol waar het binnen past, mat = materiaal, rand = krijgt een donkere omtrek, werp = geeft slagschaduw"""
    def __init__(d, f, c, r, mat, rand=True, groep=None, werp=True): d.f, d.c, d.r, d.mat, d.rand, d.groep, d.werp = f, np.array(c, float), r, mat, rand, groep, werp


class Mat:
    """k = eerste kleur (lichtst), n = aantal tinten, grens = lichtwaarden tussen de tinten; tex(p, n, licht) mag het licht bijstellen of een vaste kleur geven"""
    def __init__(m, k, n, grens=None, tex=None, glans=0, vrij=False): m.k, m.n, m.tex, m.glans, m.vrij = k, n, tex, glans, vrij; m.grens = grens or [1 - (i + 1) / n for i in range(n - 1)]


def afstand(dingen, p, wie=False):
    best = np.full(p.shape[1], 1e9); idn = np.full(p.shape[1], -1)
    for i, d in enumerate(dingen):
        b = np.sqrt(((p - d.c[:, None]) ** 2).sum(0)) - d.r; dicht = b < .6; v = b + .0
        if dicht.any(): v[dicht] = d.f(p[:, dicht])
        m = v < best; best = np.where(m, v, best); idn = np.where(m, i, idn)
    return (best, idn) if wie else best


def reken(dingen, vak=None, kaal=False):
    """schiet door elke pixel een straal. Geeft nummer van het ding, punt, normaal, licht (0-1) en diepte"""
    x0, y0, b, h = vak or (0, 0, W, H); Y, X = np.mgrid[y0:y0 + h, x0:x0 + b]; sx = KX[X].ravel() + .5; sy = Y.ravel() + .5
    ri = np.stack([(sx - 120) / F0, -(sy - YH) / F0, np.ones(len(sx))]); ln = np.sqrt((ri ** 2).sum(0)); ri = ri / ln; oog = np.array([0, OOG, 0.])[:, None]
    t = np.full(len(sx), 22.); act = np.ones(len(sx), bool)
    for _ in range(110):
        if not act.any(): break
        d = afstand(dingen, oog + ri[:, act] * t[act]); t[act] += d * .85; i = np.nonzero(act)[0]; act[i[(d < .006) | (t[act] > 90)]] = False
    p = oog + ri * t; d, idn = afstand(dingen, p, True); idn = np.where(t > 88, -1, idn); e = .035; n = np.zeros_like(p)
    for i, q in enumerate(dingen):
        m = idn == i
        if not m.any(): continue
        for a in range(3):
            u = np.zeros((3, 1)); u[a] = e; n[a, m] = q.f(p[:, m] + u) - q.f(p[:, m] - u)
    n /= np.maximum(np.sqrt((n ** 2).sum(0)), 1e-6)
    if kaal: return [v.reshape(v.shape[:-1] + (h, b)) for v in (idn, p, n, t)]
    dif = np.clip((n * SOL[:, None]).sum(0), 0, 1); sch = np.ones(len(sx)); q0 = p + n * .07; s_ = np.full(len(sx), .05); act = dif > 0
    wd = [d for d in dingen if d.werp]
    for _ in range(46 if wd else 0):
        if not act.any(): break
        i = np.nonzero(act)[0]; d = afstand(wd, q0[:, i] + SOL[:, None] * s_[i]); sch[i] = np.minimum(sch[i], np.clip(14 * d / s_[i] + .1, 0, 1)); s_[i] += np.clip(d, .05, 1.5); act[i[(d < .004) | (s_[i] > 11)]] = False
    vr = np.array([d.mat.vrij for d in dingen] + [False])[idn]; sch[vr] = 1; ao = np.ones(len(sx))
    for a, w in ((.18, .34), (.5, .30), (1.1, .2)): ao -= w * np.clip(1 - afstand(dingen, p + n * a) / a, 0, 1)
    terug = np.clip((n * np.array([.75, -.25, -.35])[:, None]).sum(0), 0, 1)
    li = (.26 + .16 * np.clip(n[1], 0, 1) + .10 * terug) * (.35 + .65 * np.clip(ao, 0, 1)) + .60 * dif * np.clip(sch * 1.2 - .1, 0, 1)
    hv = SOL[:, None] - ri; hv = hv / np.sqrt((hv ** 2).sum(0)); gl = np.clip((hv * n).sum(0), 0, 1) ** 26 * (sch > .5)
    return [v.reshape(v.shape[:-1] + (h, b)) for v in (idn, p, n, t, li, gl, sch)]


def schoon(t, m, n=4, keer=2):
    """losse plukjes van een tint in masker m gaan op in de meest voorkomende tint eromheen"""
    for _ in range(keer):
        for q in np.unique(t[m]):
            k_ = m & (t == q); los = k_ & ~heel(k_, n)
            for y, x in zip(*np.nonzero(los)):
                b = [t[a, c % W] for a, c in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)) if 0 <= a < H and m[a, c % W] and not los[a, c % W]]
                if b: t[y, x] = max(set(b), key=b.count)
    return t


def kleurin(s, dingen, k_, vak=None, doel=None, n=4, extra=None):
    """zet het doorgerekende beeld om in vaste tinten met een donkere omtrek om elk ding"""
    idn, p, nn, t, li, gl, sch = reken(dingen, vak); x0, y0, b, h = vak or (0, 0, W, H); uit = np.full((H, W), -1); sn = np.s_[y0:y0 + h, x0:x0 + b]; vol = np.full((H, W), -1); vol[sn] = idn
    if extra: li = li + extra(p, vol[sn])
    for i, d in enumerate(dingen):
        m = idn == i
        if not m.any(): continue
        v = li[m].copy(); vast_ = np.full(len(v), -1)
        if d.mat.tex: r_ = d.mat.tex(p[:, m], nn[:, m], v); v, vast_ = r_ if isinstance(r_, tuple) else (r_, vast_)
        tn = np.zeros(len(v), int)
        for g_ in d.mat.grens: tn += v < g_
        if d.mat.glans: tn = np.where(gl[m] > d.mat.glans, 0, tn)
        T = np.zeros((H, W), int); M = np.zeros((H, W), bool); q = np.zeros((h, b), int); q[m] = np.where(vast_ >= 0, 1000 + vast_, d.mat.k + tn); T[sn] = q; q2 = np.zeros((h, b), bool); q2[m] = True; M[sn] = q2
        T = schoon(T, M, n); uit[M] = np.where(T >= 1000, T - 1000, T)[M]
    diep = np.full((H, W), 1e9); diep[sn] = t; gr = np.array([d.groep if d.groep is not None else i for i, d in enumerate(dingen)] + [-1]); rd = np.array([d.rand for d in dingen] + [False]); G, R_ = gr[vol], rd[vol]
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):                             # een pixel van het achterste ding wordt omtrek van het voorste
        g2, d2, r2 = np.roll(G, (dy, dx), (0, 1)), np.roll(diep, (dy, dx), (0, 1)), np.roll(R_, (dy, dx), (0, 1)); q = (g2 != G) & r2 & ((d2 < diep - .02) | ((dy == 1) & ~R_)) & (vol >= 0)
        if dy == 1: q[0] = False
        if dy == -1: q[-1] = False
        uit[q] = k_
    im = (s.img if doel is None else doel); m = uit >= 0; im[m] = uit[m]; return dict(idn=vol, uit=uit, p=p, n=nn, sch=sch)


def podium3(s, p, vlakk, c, sch, seed, dik=6, stuk=7):
    """rond platform als echt blok: bovenvlak, lichte bovenrand, een zijkant die van links (licht) naar rechts (donker) loopt en in stukken gebroken is, en een
    slagschaduw naar rechts. c = vijf tinten van de zijkant, vlakk(f, X, Y) tekent het bovenvlak"""
    f = schijf(p); X, Y = dx_(p[0]) / p[2], (yy - p[1]) / p[3]; r = np.random.default_rng(seed); laag = lambda k, d=0: np.roll(np.concatenate([np.full((k, W), 9.), f[:-k]]) if k else f, d, 1)
    s.img[laag(dik + 3, 5) < 1.] = sch; s.img[laag(dik + 2, 2) < 1.01] = sch
    zij = np.zeros((H, W), bool)
    for k in range(1, dik + 1): zij |= laag(k) < 1
    zij &= f >= 1; h = np.arcsin(np.clip(X, -1, 1)); g = np.cumsum(r.uniform(.6, 1.4, 2 * stuk)); g = g / g[-1] * np.pi - np.pi / 2; zk = np.where(np.abs(X) < 1, p[1] + p[3] * np.sqrt(np.clip(1 - X * X, 0, 1)), 0); d = yy - zk
    i = np.clip(np.searchsorted(g, h), 0, len(g) - 1); l = .74 - .30 * X - .10 * X * X + r.uniform(-.025, .025, len(g))[i] - .035 * np.clip(d - 2, 0, 9)
    t = 1 + (l < .74).astype(int) + (l < .56) + (l < .40); t = np.clip(t, 1, 4); s.img[zij] = (np.array(c)[t])[zij]
    naad = zij & (i != np.roll(i, 1, 1)) & (np.abs(X) < .93) & (d > 1) & (d < dik * (.5 + .5 * r.random(len(g))[i])); s.img[naad] = np.array(c)[np.minimum(t + 1, 4)][naad]
    s.img[zij & op(~zij & (f >= 1), 0, -1)] = c[4]; s.img[f < 1] = c[1]; m = (f < 1) & (op(f >= 1, 0, -1) | (f > .955)); s.img[m & (X < .55)] = c[0]; vlakk(s, f, X, Y); return zij


def naarscherm(x, y, z): return 120 + F0 * x / z, YH + F0 * (OOG - y) / z


# ---- 1. Ground
def gelaagd3(p, seed, dik=1.6, bocht=.35):
    """uitgehakt gesteente: dikke banken die naar voren bollen (licht op de bovenrand, schaduw onder de overstek), gebroken in grote stukken. Geeft hoeveel de wand uitsteekt"""
    r = np.random.default_rng(seed); g = np.cumsum(r.uniform(.75, 1.3, 14)) * dik - 3.; ut = r.uniform(0, .9, 14); lg = r.uniform(3.2, 6.5, 14); fs = r.random(14) * 9; br = r.uniform(-.38, .38, (14, 40))
    v = p[1] + bocht * np.sin(p[0] * .42 + seed) + .14 * np.sin(p[0] * 1.15 + 2); h = np.zeros(p.shape[1])
    i = np.clip(np.searchsorted(g, v), 1, 13); f = np.clip((v - g[i - 1]) / (g[i] - g[i - 1]), 0, 1); X = (p[0] + .35 * np.sin(p[1] * 1.7 + i)) / lg[i] + fs[i]; b = np.floor(X).astype(int); q = (X - b) * lg[i]
    w = np.clip(q / .45, 0, 1); w = w * w * (3 - 2 * w); blokje = br[i, (b - 1) % 40] * (1 - w) + br[i, b % 40] * w                    # breuk: het volgende stuk ligt dieper of steekt uit
    pr = np.where(f < .16, f / .16, 1.) * (1 - .55 * np.clip((f - .55) / .45, 0, 1) ** 2); onder_ = ut[i - 1] * .45
    return (ut[i] + blokje) * pr + onder_ * (1 - pr) + .1


def facet3(u, v, seed, cu=3.4, cv=2.3):
    """zout: grote schuine kristalvlakken (het hoogste van een stel hellende vlakken)"""
    r = np.random.default_rng(seed); h = np.full(np.shape(u), -9.); 
    for i in range(-7, 8):
        for j in range(-1, 4):
            a, b = (i + r.uniform(-.3, .3) + .5 * (j % 2)) * cu, (j + r.uniform(-.25, .25)) * cv; top_ = r.uniform(.6, 1.05); ka, kb = r.uniform(-.13, .13), r.uniform(-.10, .20)
            d = np.maximum(np.maximum(np.abs(u - a) * .30 + (v - b) * .10, np.abs(v - b) * .42 - (u - a) * .06), .28); h = np.maximum(h, top_ - d + ka * (u - a) + kb * (v - b))
    return h


def plavuizen(vlw, seed, rijen, breed, tinten, weg=.3, schuin=.25):
    """vloer van grote platen: voegen met een lichte onderkant, in groepen (hier en daar is de voeg dichtgelopen). tinten = (schaduw, voeg, licht)"""
    r = np.random.default_rng(seed); zs = np.array(rijen); kol = [np.cumsum(r.uniform(.75, 1.35, 40)) * breed - 20 * breed for _ in range(len(zs) + 1)]; dicht = r.random((len(zs) + 1, 40)) < weg
    def tex(p, n, li):
        x, z = p[0], p[2]; zz = z + schuin * np.sin(x * .33 + seed) + schuin * .5 * np.sin(x * .9 + 1); i = np.searchsorted(zs, zz); px = z / F0; pz = z * z / F0 / OOG       # een pixel in de breedte en in de diepte
        d1 = np.where(i > 0, zz - zs[np.clip(i - 1, 0, len(zs) - 1)], 9) / pz; k = np.zeros(len(x), int); dx = np.full(len(x), 9.)
        for j in range(len(zs) + 1):
            m = i == j
            if m.any(): xx_ = x[m] + .10 * np.sin(z[m] * 2.1 + j); q = np.searchsorted(kol[j], xx_); k[m] = q; dx[m] = (xx_ - kol[j][np.clip(q - 1, 0, 39)]) / px[m]
        do = dicht[np.clip(i, 0, len(zs)), np.clip(k, 0, 39)]; do2 = dicht[np.clip(i - 1, 0, len(zs)), np.clip(k, 0, 39)]
        uit = np.where(li < .60, tinten[0], L); voeg = ((d1 < 1) & ~(do & do2) | (dx < 1) & ~do); uit = np.where(voeg, tinten[1], uit); lk = (d1 >= 1) & (d1 < 0) ; dv = np.where(i < len(zs), zs[np.clip(i, 0, len(zs) - 1)] - zz, 9) / pz
        uit = np.where((dv < 1.) & (li >= .60) & (z < 41) & ~do & ~voeg, tinten[2], uit); uit = np.where((dx >= 1) & (dx < 2) & ~do & (li >= .6) & (z < 37) & ~voeg, tinten[2], uit)
        return li, uit
    return tex


def zandkegel(x, z, r, h, mat, y=0., seed=0):
    pr = [(r * a / 10, h * (.5 + .5 * np.cos(np.pi * (a / 10) ** .82))) for a in range(11)]; f = lambda p: draai3((p[0] + .04 * r * np.sin(np.arctan2(p[2] - z, p[0] - x) * 3 + seed), p[1], p[2]), (x, y, z), pr) * .9
    def rond_(p, n, li):
        """licht dat om de kegel heen draait en onderaan uitloopt; een grillige lawine van zand breekt de grens"""
        u = np.clip((p[1] - y) / h, 0, 1); a = (p[0] - x) / r; b = (p[2] - z) / r; q = a - .22 * (1 - u) ** 2 * np.sign(a + .1) + .10 * np.sin(u * 7 + seed) * (1 - u) + .30 * b
        l = .74 - 1.15 * q / (.35 + .9 * (1 - u)); l = np.where(u > .86, l + .12, l); l = np.where((u < .16) & (a > .2), l + .16, l); return np.where(li < .42, np.minimum(l, .45), l)
    return Ding(f, (x, y + h / 2, z), max(r, h) * 1.15, Mat(mat.k, 4, [.98, .60, .26], tex=rond_))


def banken3(p, seed, grenzen, lang=(5., 9.), bol=.40, sprong=.32, bocht=.22, toon=False):
    """een paar grote banken gesteente: elke bank bolt naar voren, heeft een lichte bovenrand en een schaduw onder de overstek, en is in lange stukken gebroken. grenzen = hoogtes van de naden"""
    r = np.random.default_rng(seed); g = np.array(grenzen, float); n = len(g); ut = r.uniform(0, sprong, n) + np.arange(n) % 2 * sprong * .5; lg = r.uniform(*lang, n); fs = r.random(n) * 9; br = r.uniform(-sprong, sprong, (n, 40)) * .8
    v = p[1] + bocht * np.sin(p[0] * .40 + seed); i = np.clip(np.searchsorted(g, v), 1, n - 1); f = np.clip((v - g[i - 1]) / (g[i] - g[i - 1]), 0, 1); X = (p[0] + .22 * np.sin(p[1] * 1.6 + i)) / lg[i] + fs[i]; b = np.floor(X).astype(int); q = (X - b) * lg[i]
    if toon: return .17 * np.clip((f - .74) / .1, 0, 1) - .24 * (1 - np.clip((f - .14) / .08, 0, 1)) - .15 * (q > lg[i] - .75) + .07 * (q < .8) + .06 * (br[i, b % 40] / max(sprong, .01))      # licht op de bovenrand en links, schaduw onder de overstek en rechts
    w = np.clip(q / .3, 0, 1); naad = np.exp(-((np.minimum(q, lg[i] - q)) / .12) ** 2); st_ = br[i, (b - 1) % 40] * (1 - w) + br[i, b % 40] * w
    return ut[i] + st_ + bol * np.clip(np.minimum(f / .10, 1), 0, 1) * (1 - np.clip((f - .72) / .28, 0, 1) ** 2) - .22 * naad


def ground3():
    s = Scene('gym_ground_2'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(112, 76, 76), (44, 24, 58), (112, 76, 76)]
    verloop2(s, [(0, (150, 108, 96), (92, 50, 92)), (40, (166, 122, 106), (104, 58, 100)), (70, (186, 142, 122), (106, 60, 104)), (111, (166, 120, 106), (66, 38, 82))])
    k_ = K([(60, 36, 50)], [(22, 12, 38)])
    sa = K([(255, 253, 255), (238, 230, 246), (214, 202, 232), (182, 166, 210), (140, 122, 176)], [(222, 210, 255), (170, 150, 236), (126, 104, 200), (90, 70, 158), (58, 42, 116)])
    ro = K([(206, 156, 124), (168, 118, 98), (132, 88, 80), (94, 60, 62), (60, 36, 50)], [(170, 96, 112), (136, 72, 98), (100, 52, 84), (66, 34, 64), (22, 12, 38)])
    ho = K([(244, 196, 120), (218, 156, 90), (178, 114, 68), (128, 76, 56), (94, 60, 62)], [(255, 186, 86), (232, 138, 70), (170, 86, 64), (112, 52, 60), (66, 34, 64)])
    zd = K([(255, 248, 206), (250, 224, 152), (244, 196, 120), (218, 156, 90)], [(255, 252, 188), (255, 216, 102), (255, 186, 86), (232, 138, 70)])
    gl = K([(250, 255, 255), (190, 232, 242), (140, 196, 220), (98, 150, 188)], [(230, 255, 255), (128, 220, 248), (80, 150, 220), (52, 92, 172)])
    vl = ro
    M = dict(zout=Mat(sa, 5, [.80, .56, .40, .27]), rots=Mat(ro, 5, [.84, .60, .40, .22], vrij=True, tex=lambda p, n, li: li + .10 - .22 * np.clip(1 - p[1] / .7, 0, 1) - .16 * np.clip((p[1] - 4.) / 1.2, 0, 1)), hout=Mat(ho, 5, [.84, .60, .40, .22]), zand=Mat(zd, 4, [.88, .62, .38]), kris=Mat(sa, 5, [.78, .58, .42, .28], glans=.8))
    M['vloer'] = Mat(0, 1, tex=plavuizen(0, 4, [30.2, 32.6, 35.6, 38.8, 42.4, 46.4, 50.5], 4.6, (ro + 3, ro + 3, vl), weg=.38, schuin=.5))
    def nerf(p, n, li): return li - .13 * (np.sin(p[0] * 1.3 + 2 * np.sin(p[1] * .8) + p[2]) * np.sin(p[1] * 9 + 3 * np.sin(p[0] * .7)) > .72)
    D = [Ding(lambda p: p[1] + 0., (0, -500, 45), 520, M['vloer'], rand=False)]
    gat = glad([(-7.2, -1.), (-7.5, 1.6), (-6.9, 3.6), (-5.6, 4.9), (-2, 5.35), (3, 5.2), (8, 5.45), (11.4, 5.0), (13.1, 3.6), (13.5, 1.6), (13.1, -1.)], 4)
    tun = [(-13.1, -1.), (-13.1, 3.8), (-9.1, 3.8), (-9.1, -1.)]
    ZB = ([-2.2, 1.35, 3.35, 5.45, 8.4], (3.6, 5.6), .50, .30, .30); RB = ([-2., 1.55, 3.35, 5.9, 8.], (4.2, 7.), .60, .55, .42)
    def boring(p, extra=0.): return np.maximum(np.hypot(np.maximum(np.abs(p[0] + 11.1) - 1.25, 0), np.maximum(p[1] - 2.9, 0)) - .85 - extra * .3, 50. - p[2] if extra == 0 else -9)
    PEG = [(-6.0, 4.6, .9, 1.), (-4.9, 5.2, .55, .7), (4.0, 5.2, .75, 1.), (5.3, 5.3, 1.3, 1.1), (6.5, 5.4, .6, .8), (8.7, 5.4, 1.0, 1.), (10.6, 5.1, .7, .9), (12.0, 4.6, 1.2, 1.1)]
    M['zoutw'] = Mat(sa, 5, [.92, .70, .50, .30], vrij=True, tex=lambda p, n, li: (np.where(n[2] < -.45, .50 + .35 * (li - .5) + banken3(p, 11, *ZB, toon=True) + .05, li), np.full(len(li), -1)))
    M['rots'] = Mat(ro, 5, [.84, .60, .40, .22], vrij=True, tex=lambda p, n, li: .52 + .35 * (li - .6) + banken3(p, 5, *RB, toon=True) - .22 * np.clip(1 - p[1] / .5, 0, 1) - .20 * np.clip((p[1] - 4.3) / .8, 0, 1))
    def zoutwand(p):
        h = banken3(p, 11, *ZB); d = np.maximum(ZW + .1 - h * 1.1 - p[2], p[2] - 54) * .6; a = veel(p[0], p[1], gat) - .16 * np.sin(p[1] * 2.3 + p[0]); d = smin(d, -a * .8, -.25)
        for x, y, l_, q in PEG: d = smin(d, staaf3(p, (x, y + .5, 51.7), (x + .08, y - l_, 51.4), .46 * q, .03), .22)
        return np.maximum(d, -veel(p[0], p[1], tun))
    D += [Ding(zoutwand, (0, 3, 52), 60, M['zoutw'], rand=False, werp=False),
          Ding(lambda p: np.maximum((56.6 - banken3(p, 5, *RB) - p[2]) * .5, -boring(p, 1.)), (0, 3, 100), 60, M['rots'], rand=False, werp=False)]
    # mijngang: een geboorde gang die de berg in loopt, met stutten, een ladder en rails; hoe dieper, hoe donkerder
    def diep(k0):
        def tex(p, n, li): z = p[2] - 50.6; return li - .055 * np.clip(z, 0, 9), np.where(z > 4.6, k0, -1)
        return tex
    def gang(p):
        rots_ = np.maximum(np.maximum(51.4 - p[2], p[2] - 63), np.maximum(np.abs(p[0] + 11.1) - 3.2, p[1] - 4.5)); ruw = .22 * np.sin(p[2] * 1.9 + 1.3 * np.sin(p[1] * 1.7)) * np.sin(p[1] * 1.6 + 1); return np.maximum(rots_, -(boring(p, 0.) + ruw)) * .7
    D.append(Ding(gang, (-11.1, 2.6, 57), 7.8, Mat(ro, 5, [.72, .50, .32, .18], tex=diep(k_), vrij=True), rand=False, werp=False)); D.append(Ding(lambda p: np.maximum(62 - p[2], np.abs(p[0] + 11.1) - 3), (-11.1, 2, 62), 5, Mat(k_, 1), rand=False, werp=False))
    D.append(Ding(lambda p: np.maximum(np.abs(p[1]) - .05, np.maximum(np.abs(p[0] + 11.1) - 2.7, np.maximum(50.7 - p[2], p[2] - 62))), (-11.1, 0, 56.3), 6.2, Mat(ro + 2, 3, [.5, .1], tex=lambda p, n, li: (li, np.where(p[2] > 57.6, k_, np.where(p[2] > 53.4, ro + 3, ro + 2)))), rand=False, werp=False))
    for z, r_ in ((50.5, .44), (54.4, .36)):
        hm = Mat(ho, 5, [.84, .60, .40, .22], tex=lambda p, n, li, z=z: li - (.24 if z > 52 else 0)); hl = Mat(ho, 5, [.84, .60, .40, .22], tex=lambda p, n, li, z=z: nerf(p, n, li) - (.24 if z > 52 else 0))
        for x in (-12.95, -9.25): D.append(Ding(lambda p, x=x, z=z, r_=r_: staaf3(p, (x, -.3, z), (x + (.16 if x < -11 else -.16), 3.75, z), r_ * 1.08, r_), (x, 1.8, z), 2.7, hm, groep=100 + int(z)))
        D.append(Ding(lambda p, z=z, r_=r_: doos3((p[0], p[1] - .06 * np.sin(p[0] * 1.1), p[2]), (-11.1, 3.95, z), (2.55, r_, r_ * 1.1), .16), (-11.1, 4, z), 2.9, hl, groep=200 + int(z)))
    for x in (-11.85, -10.35): D.append(Ding(lambda p, x=x: doos3(p, (x, .20, 46.), (.075, .12, 11.6), .03), (x, .2, 46), 11.8, Mat(sa + 2, 3, [.60, .32], tex=lambda p, n, li: (li - .07 * np.clip(p[2] - 51, 0, 9), np.where(p[2] > 56.4, k_, -1))), rand=False, groep=120))
    for z in (35.6, 37., 38.5, 40., 41.6, 43.3, 45., 46.8, 48.7, 51.8, 53.6): D.append(Ding(lambda p, z=z: doos3(p, (-11.1, .05, z), (1.25, .09, .24), .04), (-11.1, .05, z), 1.4, Mat(ho + 1, 4, [.74, .50, .28], tex=lambda p, n, li: (li - .05 * np.clip(p[2] - 50, 0, 9), np.full(len(li), -1))), rand=False, groep=121))
    # stortgoten met bak
    def goot(x, z, za, seed):
        dy = .16; q = []
        for a in (-1, 1): q.append(Ding(lambda p, a=a: doos3((p[0], p[1] - (p[2] - z) * dy, p[2]), (x + a * .62, 4.75, (z + za) / 2), (.13, .42, (za - z) / 2), .05), (x + a * .62, 5.2, (z + za) / 2), (za - z) / 2 + 1, M['hout'], groep=300 + seed))
        q.append(Ding(lambda p: doos3((p[0], p[1] - (p[2] - z) * dy, p[2]), (x, 4.42, (z + za) / 2), (.7, .12, (za - z) / 2), .05), (x, 5, (z + za) / 2), (za - z) / 2 + 1, M['hout'], groep=300 + seed))
        q.append(Ding(lambda p: ei3((p[0], p[1] - (p[2] - z) * dy, p[2]), (x, 4.6, (z + za) / 2), (.5, .34, (za - z) / 2)), (x, 5, (z + za) / 2), (za - z) / 2 + 1, M['zand'], rand=False))
        for a in (-1, 1): q.append(Ding(lambda p, a=a: staaf3(p, (x + a * .74, 0, z + 1.5), (x + a * .74, 4.7, z + 1.5), .16), (x + a * .74, 2.4, z + 1.5), 2.7, M['hout'], groep=300 + seed))
        def bak(p): return np.maximum(doos3(p, (x, .5, z), (1.62, .55, 1.25), .12), -doos3(p, (x, 1.1, z), (1.28, .75, .95), .1))
        q += [Ding(bak, (x, .5, z), 2.2, M['zout'], groep=310 + seed), zandkegel(x, z, 1.15, 1.0, M['zand'], .62, seed)]; return q
    g1 = grond(76, 54); g2 = grond(232, 54); D += goot(g1[0], g1[2], 56., 1) + goot(g2[0], g2[2], 51., 2)
    # de grote zandloper
    c = grond(118, 50.4); cx, cz = c[0], c[2]; HG = 5.55
    plaat = lambda y0: [(0, y0 + .5), (3.1, y0 + .5), (3.42, y0 + .42), (3.5, y0 + .25), (3.42, y0 + .08), (3.1, y0), (0, y0)]
    ring = lambda p, n, li: li - .16 * ((np.abs(np.hypot(p[0] - cx, p[2] - cz) - 2.75) < .10) & (n[1] > .7))
    D += [Ding(lambda p, y=y: draai3(p, (cx, y, cz), plaat(0)), (cx, y + .3, cz), 3.6, Mat(ho, 5, [.84, .60, .40, .22], tex=ring), groep=400 + i) for i, y in enumerate((0., HG - .5))]
    for a in (-1, 1):
        x = cx + a * 2.75; D.append(Ding(lambda p, x=x: staaf3(p, (x, .5, cz - .6), (x, HG - .5, cz - .6), .34), (x, HG / 2, cz - .6), HG / 2 + .3, M['hout'], groep=410 + a))
        for y in (.95, HG / 2, HG - .95): D.append(Ding(lambda p, x=x, y=y: ei3(p, (x, y, cz - .6), (.52, .27, .52)), (x, y, cz - .6), .6, M['zand'], groep=410 + a))
    M_ = HG / 2; pr = [(0, .52), (.7, .54), (1.32, .74), (1.72, 1.2), (1.76, 1.7), (1.44, 2.2), (.8, 2.62), (.34, 2.8), (.24, M_)]; pr = glad(pr + [(r_, HG - y) for r_, y in pr[-2::-1]], 4)
    glas = Ding(lambda p: draai3(p, (cx, 0, cz), pr), (cx, M_, cz), 3.1, Mat(gl, 4, [.90, .62, .44], vrij=True), groep=420)
    # lantaarn aan een haak onder de rand van de nis
    lx, lz = 10.2, 50.4; D += [Ding(lambda p: staaf3(p, (lx, 3.95, lz), (lx, 5.6, lz), .06), (lx, 4.8, lz), 1., Mat(k_, 1), rand=False), Ding(lambda p: draai3(p, (lx, 3.62, lz), [(0, .42), (.16, .36), (.62, .06), (.62, -.04), (0, -.04)]), (lx, 3.8, lz), .8, M['hout'], groep=500),
          Ding(lambda p: doos3(p, (lx, 3.08, lz), (.42, .5, .42), .1), (lx, 3.1, lz), .9, Mat(zd, 4, [.72, .42, .2], vrij=True), groep=501), Ding(lambda p: draai3(p, (lx, 2.36, lz), [(0, .22), (.6, .22), (.6, .02), (0, .02)]), (lx, 2.5, lz), .8, M['hout'], groep=502)]
    for a in (-.45, .45): D.append(Ding(lambda p, a=a: staaf3(p, (lx + a, 2.5, lz - .44), (lx + a, 3.6, lz - .44), .07), (lx + a, 3., lz - .44), .7, M['hout'], rand=False))
    # zoutkristallen: zeskantige zuilen met een schuin geslepen punt
    def zuil(c, as_, l_, r_, draai):
        e = np.array(as_, float); e /= np.linalg.norm(e); a = np.cross(e, [0, 0, 1.]); a /= np.linalg.norm(a); b = np.cross(e, a); a, b = a * np.cos(draai) + b * np.sin(draai), b * np.cos(draai) - a * np.sin(draai)
        def f(p):
            q = [p[i] - c[i] for i in range(3)]; u, v_, w_ = (sum(q[i] * k[i] for i in range(3)) for k in (a, b, e)); hx = np.maximum(np.abs(u), np.maximum(np.abs(u * .5 + v_ * .866), np.abs(u * .5 - v_ * .866)))
            return np.maximum(np.maximum(hx - r_ * (.86 + .14 * np.clip(w_ / l_, 0, 1)), (hx * 1.5 + (w_ - l_)) * .55), -w_ - .3)
        return Ding(f, np.array(c) + e * l_ / 2, l_ / 2 + r_ + .4, M['kris'])
    c = grond(38, 90)
    for dx, dz, as_, l_, r_, dr in ((0, 0, (.05, 1, .05), 2.75, .50, .2), (-.75, -.15, (-.45, 1, -.05), 1.7, .36, .5), (.72, -.1, (.42, 1, -.1), 1.75, .38, .1), (.25, -.62, (.2, 1, -.45), 1.0, .30, .4), (-.40, -.6, (-.2, 1, -.5), .85, .28, .0)): D.append(zuil((c[0] + dx, 0, c[2] + dz), as_, l_, r_, dr))
    for a, b, r_, h in ((112, 95, 1.35, .62), (222, 99, 1.45, .74)): c = grond(a, b); D.append(zandkegel(c[0], c[2], r_, h, M['zand'], -.02, 44 if a > 200 else a))
    s.img[:] = L; info = kleurin(s, D + [glas], k_)
    return s, info, D, M, dict(k_=k_, sa=sa, ro=ro, ho=ho, zd=zd, gl=gl, vl=vl, cx=cx, cz=cz, pr=pr, HG=HG)


def straal2(im, x, y0, y1, c, f, n, breed=3, seed=0):
    """vallend zand: korrels zakken twee pixels per beeld, de straal wordt onderaan iets breder en rafelt uit. c = drie tinten"""
    per = 2 * n
    for y in range(int(y0), int(y1) + 1):
        u = (y - y0) / max(y1 - y0, 1); w = breed + (u > .82)
        for i in range(-(w // 2), w - w // 2):
            q = (y - 2 * f + (0, 5, 9, 3, 7)[(i + seed) % 5]) % per; t = 0 if q < 3 else 1 if q < 8 else 2
            if abs(i) == w // 2 and q > per - 3 and w > 3: continue
            im[y, (x + i) % W] = c[t]


def gym_ground_2():
    s, info, D, M, q = ground3(); k_, sa, ro, ho, zd, gl, cx, cz, HG = (q[a] for a in ('k_', 'sa', 'ro', 'ho', 'zd', 'gl', 'cx', 'cz', 'HG')); N = 6
    # kristallen en losse zandkegels vooraan staan al in D; de podiums liggen eroverheen
    def zandvlak(s, f, X, Y):
        s.img[f < .87] = zd + 1; s.img[(f < .87) & op(f >= .87, 0, 1)] = zd + 3; s.img[(f < .87) & op(f >= .87, 0, 2) & ~op(f >= .87, 0, 1) & (X > -.7)] = zd + 2; h = np.arctan2(Y, X)
        for a in (.68, .44):                                            # geharkte voren: donkere groef met een lichte rug
            g = (f < a) & op(f >= a, 0, 1) & (np.sin(h * 2 + a * 17) > -.55); g |= (f < a) & op(f >= a, 0, -1) & (np.sin(h * 2 + a * 17) > -.55); s.img[g] = zd + 2
    podium3(s, FOE, zandvlak, [sa + i for i in range(5)], ro + 3, 3); podium3(s, ME, zandvlak, [sa + i for i in range(5)], ro + 3, 5)
    basis = s.img.copy(); glas = info['idn'] == len(D); binnen = [(r_ - .16 if r_ > .4 else r_ * .5, y) for r_, y in q['pr']]; beelden = []; bx = [int(round(naarscherm(*grond(a, 54))[0])) for a in (76, 232)]
    for f in range(N):
        s.img = basis.copy(); u = f / N; sl = .5 - .5 * np.cos(2 * np.pi * u)                      # de kegel groeit en zakt weer uit
        def onder_z(p):
            r_ = np.hypot(p[0] - cx, p[2] - cz); return np.maximum(draai3(p, (cx, 0, cz), binnen), (p[1] - (1.62 + .16 * sl - r_ * (.52 + .07 * sl) + .05 * np.sin(r_ * 6 - 2 * np.pi * u))) * .8)
        def boven_z(p):
            r_ = np.hypot(p[0] - cx, p[2] - cz); return np.maximum(np.maximum(draai3(p, (cx, 0, cz), binnen), HG / 2 - p[1]), (p[1] - (4.12 - .30 * np.exp(-(r_ / .55) ** 2) + .03 * r_)) * .8)
        zm = Mat(zd, 4, [.80, .60, .43], vrij=True); w = np.full((H, W), -1); lijst = [Ding(onder_z, (cx, 1.2, cz), 2.1, zm, rand=False, werp=False), Ding(boven_z, (cx, 3.5, cz), 2.1, zm, rand=False, werp=False)]
        kleurin(s, lijst, k_, (96, 0, 56, 56), w, 3); x_ = int(round(naarscherm(cx, 0, cz)[0])); hoog = w[:, x_] >= 0; ys = np.nonzero(w[:, x_] >= 0)[0]; laag_ = ys[ys > 28].min() if (ys > 28).any() else 40
        m = glas & (w >= 0) & ~((s.img == gl) & (yy < 60)); s.img[m] = w[m]; straal2(s.img, x_, 26, laag_, (zd, zd + 1, zd + 2), f, N, 2)
        for i, a in enumerate(bx): straal2(s.img, a, 14, 43, (zd, zd + 1, zd + 2), f, N, 4, 2 + i)
        beelden.append(s.img.copy())
    s.paletten = [[k_, *range(sa, sa + 5), *range(ro, ro + 4), *range(ho, ho + 4)], [k_, *range(gl, gl + 4), zd, zd + 1, *range(ho, ho + 4), ro + 1, ro + 2, ro + 3], [k_, *range(sa, sa + 5), zd, zd + 1, *range(ho, ho + 4), ro, ro + 3], [k_, *range(ro, ro + 4), *range(ho, ho + 4), zd, zd + 1, sa + 1, sa + 2, sa + 3]]
    s.img = beelden[0].copy(); s.film((96, 8, 40, 40), beelden, 9)
    for a in bx: s.film((a // 8 * 8 - 8 * (a % 8 < 3), 8, 16 if a < 200 else 16, 40), beelden, 8, fase=11)
    s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


# ---- 2. Fire
def vuur(im, x, y, a, h, c, f, n, voet=None, seed=0, los=True, kern=1.):
    """vuur uit tongen die elk in hun eigen maat rekken, buigen en naar boven golven; c = vier tinten van buiten (rood) naar de kern (bijna wit). Sluit na n beelden"""
    u = 2 * np.pi * f / n; d = np.full((H, W), -9.); zs = np.zeros((H, W)); nt = 5 if a > 7 else 3
    for i in range(nt):
        q = (i - (nt - 1) / 2) / ((nt - 1) / 2); hh = h * (1 - .42 * abs(q) - .10 * (i % 2)) * (1 + .16 * np.sin(u + i * 2.4 + seed)); w = a * (.50 if nt == 3 else .36)
        v = np.clip((y - yy) / hh, 0, 1); br = w * np.where(v < .28, .80 + .20 * np.sin(v / .28 * np.pi / 2), (1 - ((v - .28) / .72)) ** .8)
        zw = v ** 1.3 * a * .34 * np.sin(v * 3.4 - u + i * 1.7 + seed); d = np.maximum(d, np.where((yy <= y) & (yy > y - hh), br - np.abs(dx_(x + q * a * .62) - zw), -9)); zs += np.exp(.55 * np.where((yy <= y + 2) & (yy > y - hh), br - np.abs(dx_(x + q * a * .62) - zw), -9))
    if los:                                                                     # een tong die loslaat en opstijgt
        p = (f / n + seed * .17) % 1
        if p < .6: d = np.maximum(d, (1.7 - p * 1.3) * (1 - np.sqrt((dx_(x + a * .3 * np.sin(seed + 2)) / (1.6 - p)) ** 2 + ((yy - (y - h * (.98 + .5 * p))) / 2.6) ** 2)) + .1)
    m = (d > 0) & ((yy < y - 2) | (np.abs(dx_(x)) < a * np.sqrt(np.clip(1 - ((yy - y + 2) / 3.6) ** 2, 0, 1))))
    if voet is not None: m &= voet
    laag = np.minimum(np.log(zs + 1e-6) / .55, d + 2.5) + .10 * a * np.clip((yy - (y - h * .5)) / (h * .5), -1, 1); im[m] = c[0]
    for q, k in ((.16, 1), (.34, 2), (.47, 3)): im[m & (laag > q * a * kern + .5)] = c[k]
    schoon(im, m, 3, 1); return m


def fire3():
    s = Scene('gym_fire_2'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(206, 150, 104), (92, 34, 48), (206, 150, 104)]
    verloop2(s, [(0, (232, 188, 132), (140, 58, 58)), (48, (236, 192, 138), (150, 62, 58)), (70, (248, 214, 162), (164, 68, 58)), (111, (236, 188, 134), (86, 30, 54))])
    k_ = K([(78, 32, 48)], [(34, 10, 32)])
    cl = K([(255, 242, 212), (250, 216, 164), (236, 176, 118), (206, 132, 88), (158, 88, 72)], [(255, 214, 128), (242, 150, 80), (190, 88, 62), (128, 46, 58), (80, 24, 48)])
    st = K([(244, 156, 104), (218, 108, 74), (170, 72, 62), (118, 48, 56)], [(236, 118, 66), (178, 64, 56), (112, 34, 54), (68, 20, 44)])
    vu = K([(236, 84, 52), (255, 154, 46), (255, 216, 92), (255, 252, 206)], [(226, 56, 44), (255, 136, 40), (255, 214, 84), (255, 255, 220)])
    ta = K([(150, 232, 204), (76, 182, 164), (42, 118, 126)], [(120, 176, 168), (62, 112, 128), (38, 62, 92)])
    gr = K([(166, 228, 104), (84, 178, 84), (40, 116, 78)], [(206, 186, 84), (102, 122, 72), (46, 66, 66)])
    lu = K([(142, 212, 248), (238, 248, 255)], [(58, 48, 118), (120, 92, 160)])
    vl = K([(255, 242, 212)], [(222, 112, 62)])
    kleiwand = lambda p, n, li: li + .10 * np.clip((p[1] - 2.2) / 4, -.5, 1)
    M = dict(klei=Mat(cl, 5, [.84, .60, .41, .25]), wand=Mat(cl + 1, 4, [.80, .52, .32]), steen=Mat(st, 4, [.76, .52, .32]), blauw=Mat(ta, 3, [.72, .50], vrij=True), rood=Mat(st, 4, [.86, .66, .46], vrij=True), pot=Mat(cl, 5, [.92, .72, .54, .38], vrij=True), groen=Mat(gr, 3, [.70, .42]))
    M['vloer'] = Mat(0, 1, tex=plavuizen(0, 9, [30.0, 32.6, 35.8, 39.4, 43.4, 47.6], 4.4, (cl + 3, cl + 3, vl), weg=.25, schuin=.12))
    D = [Ding(lambda p: p[1] + 0., (0, -500, 45), 520, M['vloer'], rand=False)]
    # wand: dik leem met een diep boograam en een nis; steunberen en een doorlopende bank geven de zaal reliëf
    rx, nx = 2.2, 8.85; boog_ = lambda p, x, y0, y1, b: veel(p[0] - x, p[1], [(-b, y0), (-b, y1 - b * .6), (-b * .80, y1 - b * .25), (-b * .45, y1 - .06), (0, y1), (b * .45, y1 - .06), (b * .80, y1 - b * .25), (b, y1 - b * .6), (b, y0)])
    def wand(p):
        d = ZW - .10 * np.sin(p[0] * .8 + 1) * np.sin(p[1] * .9) - p[2]; d = np.maximum(d, p[2] - 55.); a = np.minimum(boog_(p, rx, 2.1, 5.5, 1.65), boog_(p, nx, 1.9, 5.5, 2.35)); return np.maximum(d, -a)
    D.append(Ding(wand, (0, 3, 52), 60, M['wand'], rand=False, werp=False)); D.append(Ding(lambda p: np.maximum(53.9 - p[2], np.abs(p[0] - nx) - 2.5), (nx, 3, 53.9), 4.6, M['wand'], rand=False, werp=False))
    for x in (-14.2, -1.35, 5.45, 13.1): D.append(Ding(lambda p, x=x: doos3((p[0] + .03 * np.sin(p[1] * 2), p[1], p[2] - .16 * (p[1] - 3) * 1), (x, 3, ZW - .1), (.62, 4.6, .75), .28), (x, 3, ZW), 5.2, M['klei'], groep=600))
    def bank(p): return doos3(p, (5.6, .5, ZW - .5), (6.3, .62, 1.0), .16)
    D.append(Ding(bank, (5.6, .5, ZW - .5), 6.7, M['klei'], groep=601))
    for x, y0, b, h, gr_ in ((rx, 1.9, 1.65, 5.5, 602), (nx, 1.7, 2.35, 5.5, 603)):              # dikke omlijsting om raam en nis
        D.append(Ding(lambda p, x=x, y0=y0, b=b, h=h: np.maximum(np.abs(boog_(p, x, y0, h, b) - .16) - .20, np.abs(p[2] - ZW) - .42), (x, 3.6, ZW), 3.3, M['klei'], groep=gr_))
    # raam: kozijn met spijlen, luiken half open, uitzicht op heuvels
    def uitzicht(p, n, li):
        x, y = p[0], p[1]; h1 = 2.7 + .4 * np.sin(x * 1.1 + 5.2); h2 = 3.15 + .45 * np.sin(x * 1.2 + 2.2) ; k = np.full(len(x), lu); w = ((x - 1.6) / 1.1) ** 2 + ((y - 4.15) / .22) ** 2 < 1; w |= ((x - 2.1) / .55) ** 2 + ((y - 4.4) / .26) ** 2 < 1; k[w] = lu + 1
        k[y < h2] = gr + 2; k[y < h1] = gr + 1; k[(y < h1) & (y > h1 - .25)] = gr; return li, k
    D.append(Ding(lambda p: np.maximum(56.2 - p[2], np.abs(p[0] - rx) - 2.3), (rx, 3, 56.2), 4.6, Mat(lu, 1, tex=uitzicht), rand=False, werp=False))
    D += [Ding(lambda p: np.minimum(doos3(p, (rx, 3.8, 53.2), (.11, 1.9, .14), .03), doos3(p, (rx, 3.9, 53.2), (1.7, .11, .14), .03)), (rx, 3.8, 53.2), 2.4, M['steen'], groep=610), Ding(lambda p: doos3(p, (rx, 2.02, ZW - .15), (2.0, .20, .62), .08), (rx, 2, ZW), 2.3, M['steen'], groep=611)]
    # kommen en kruiken in de nis en op de bank
    D.append(Ding(lambda p: doos3(p, (nx, 3.55, 52.6), (2.4, .13, 1.1), .04), (nx, 3.55, 52.6), 2.8, M['steen'], groep=612))
    vorm = dict(kruik=[(0, 0), (.34, 0), (.60, .32), (.62, .58), (.42, .92), (.26, 1.08), (.36, 1.24), (0, 1.24)], kom=[(0, 0), (.30, 0), (.58, .34), (.66, .62), (0, .56)], vaas=[(0, 0), (.30, 0), (.42, .5), (.36, .95), (.22, 1.2), (.34, 1.4), (0, 1.4)])
    def pot(x, y, z, v_, mat, sch=1.):
        pr = [(a * sch, b * sch) for a, b in glad(vorm[v_], 3)]; band = lambda p, n, li: li
        return Ding(lambda p: draai3(p, (x, y, z), pr), (x, y + .65 * sch, z), 1.0 * sch, mat)
    for x, v_, m in ((-1.45, 'kruik', 'blauw'), (.0, 'vaas', 'rood'), (1.45, 'kruik', 'pot')): D.append(pot(nx + x, 1.9, 52.2, v_, M[m], 1.05))
    for x, v_, m in ((-1.25, 'kom', 'rood'), (0, 'kruik', 'pot'), (1.25, 'kom', 'blauw')): D.append(pot(nx + x, 3.68, 52.2, v_, M[m], .95))
    # de oven: gladde lemen koepel met twee banden stenen die de bolling volgen
    c = grond(72, 61.5); cx, cz = c[0], c[2]; lijf = glad([(0, 0), (4.05, 0), (4.15, .8), (3.95, 1.9), (3.35, 3.0), (2.4, 3.95), (1.75, 4.5), (1.5, 5.0), (1.6, 5.3), (1.95, 5.5), (1.95, 5.82), (0, 5.82)], 4); mx = cx + 1.05
    mond = lambda p, b, h: boog_((p[0], p[1], p[2]), mx, -.5, h, b)
    def oven(p): return np.maximum(draai3(p, (cx, 0, cz), lijf), -np.maximum(mond(p, 1.42, 2.75), p[2] - cz - 1.4))
    hr_ = np.linspace(0, 5.5, 56); buik = np.interp(hr_, [y for _, y in lijf[1:-4]], [r_ for r_, _ in lijf[1:-4]]); kn_ = np.exp(-(np.arange(-12, 13) / 5.) ** 2); buik = np.convolve(np.pad(buik, 12, 'edge'), kn_ / kn_.sum(), 'valid'); hg_, hh_ = hr_, np.gradient(buik, hr_)
    def ovenk(p, n, li):
        h, rr = p[1], np.hypot(p[0] - cx, p[2] - cz); a = np.arctan2(p[0] - cx, -(p[2] - cz)); uit = np.full(len(h), -1); px = p[2] / F0; binnen_ = (mond(p, 1.44, 2.8) < .03) & (rr < 3.75)
        uit[binnen_] = np.where(h[binnen_] < 1.5 + .5 * np.cos((p[0][binnen_] - mx) * 1.4), st + 3, k_); buit = ~binnen_
        rg = np.interp(np.clip(h, 0, 5.4), hg_, hh_); nl = np.sqrt(1 + rg ** 2); li = .24 + .13 * np.clip(-rg / nl, 0, 1) + .10 * np.clip(np.sin(a) * .8 - .2, 0, 1) + .66 * np.clip((SOL[0] * np.sin(a) - SOL[2] * np.cos(a) - SOL[1] * rg) / nl, 0, 1) - .16 * np.clip(1 - h / .5, 0, 1) - .22 * np.clip(1 - np.abs(h - 5.1) / .5, 0, 1) * (rr < 1.9); li = np.where(h > 5.45, li + .16, li)     # licht uit een glad profiel: de grenzen volgen de bolling
        for y0, y1, stap, rs in ((3.45, 3.95, .42, 0), (4.62, 4.98, .62, .3)):
            b = buit & (h > y0) & (h < y1); t = np.where(li > .74, 0, np.where(li > .50, 1, np.where(li > .32, 2, 3))); uit[b] = (st + t)[b]
            q = (a + rs) / stap; vg = np.abs(q - np.round(q)) * stap * rr < px * .55 / np.maximum(np.cos(a), .35); uit[b & vg] = np.minimum(st + t + 1, st + 3)[b & vg]
            uit[buit & (h <= y0) & (h > y0 - .13)] = np.where(li > .45, cl + 3, cl + 4)[buit & (h <= y0) & (h > y0 - .13)]
        uit[buit & (h > 5.76) & (rr < 1.45)] = k_; return li + .02, uit
    D.append(Ding(oven, (cx, 3.1, cz), 5.5, Mat(cl, 5, [.84, .62, .43, .27], tex=ovenk), groep=620))
    def poort(p): return np.maximum(np.maximum(mond(p, 2.0, 3.25), -mond(p, 1.42, 2.75)), np.abs(p[2] - (cz - 3.55)) - .95)
    def poortk(p, n, li):
        a = np.where(p[1] > 1.6, np.arctan2(p[1] - 1.45, (p[0] - mx) * 1.05), (p[1] - 1.6) / 1.75); a = np.where((p[1] <= 1.6), np.where(p[0] > mx, a, np.pi - a), a); q = a / (np.pi / 7) + .5; vg = np.abs(q - np.round(q)) < .13; uit = np.full(len(a), -1); uit[vg & (n[2] < -.5)] = st + 3; return li + .12 * (n[2] < -.5), uit
    D.append(Ding(poort, (mx, 1.6, cz - 3.5), 2.8, Mat(st, 4, [.76, .50, .30], tex=poortk), groep=621)); D.append(Ding(lambda p: doos3(p, (mx, .12, cz - 4.9), (2.25, .2, .95), .1), (mx, .1, cz - 4.9), 2.6, M['steen'], groep=622))
    for a, b, h, w in ((-1.0, .5, .3, -.1), (1.0, -.4, .3, .1), (-.7, -.5, .62, .15)): D.append(Ding(lambda p, a=a, b=b, h=h, w=w: staaf3(p, (mx + a, h, cz - 2.9 + b), (mx - a, h + w, cz - 2.9 - b), .24), (mx, h, cz - 2.9), 1.5, Mat(st, 4, [.70, .42, .20]), rand=False, groep=623))      # houtblokken in de oven
    # vuurkorven: ijzeren schaal op drie poten
    korven = []
    def korf(sx, sy, q):
        g = grond(sx, sy); x, z = g[0], g[2]; pr = [(0, .62 * q), (.45 * q, .66 * q), (.86 * q, .95 * q), (1.05 * q, 1.32 * q), (1.16 * q, 1.36 * q), (1.16 * q, 1.50 * q), (.9 * q, 1.50 * q), (.8 * q, 1.2 * q), (0, 1.05 * q)]
        def tex(p, n, li): rr = np.hypot(p[0] - x, p[2] - z); return li, np.where((rr < .88 * q) & (p[1] > .9 * q), st + 1, -1)
        D.append(Ding(lambda p: draai3(p, (x, 0, z), pr), (x, 1.0 * q, z), 1.4 * q, Mat(ij, 3, [.62, .34], tex=tex), groep=630 + len(korven)))
        for a, b in ((-.72, -.35), (.72, -.35), (0, .75)): D.append(Ding(lambda p, a=a, b=b: staaf3(p, (x + a * q * 1.05, .08, z + b * q), (x + a * q * .55, .95 * q, z + b * .5 * q), .11 * q), (x + a * q * .8, .5 * q, z + b * .8 * q), .75 * q, Mat(ij, 3, [.62, .34]), groep=630 + len(korven)))
        a = naarscherm(x, 1.38 * q, z); korven.append((a[0], a[1], q * F0 / z))
    ij = K([(176, 160, 186), (116, 98, 132), (72, 54, 86)], [(216, 124, 96), (112, 62, 88), (56, 28, 60)])
    korf(107, 102, .80); korf(235, 107, .9)
    # cactussen in potten: ribben die de ronding volgen
    def cactus(sx, sy, q, armen=True, plek=None):
        g = grond(sx, sy) if plek is None else plek; x, z, o_ = g[0], g[2], g[1]; eerst = len(D)
        D.append(Ding(lambda p: draai3(p, (x, 0, z), [(a * q, b * q) for a, b in ((0, 0), (.62, 0), (.84, .92), (.98, .94), (.98, 1.22), (.8, 1.22), (.74, 1.1), (0, 1.1))]), (x, .6 * q, z), 1.25 * q, M['steen'], groep=640 + sx))
        def rib(ax): return lambda p, n, li: li - .17 * (np.cos(np.arctan2(p[0] - ax, -(p[2] - z)) * 9) < -.35)
        D.append(Ding(lambda p: staaf3(p, (x, 1.1 * q, z), (x, 3.5 * q, z), .56 * q, .50 * q), (x, 2.3 * q, z), 1.9 * q, Mat(gr, 3, [.70, .42], tex=rib(x)), groep=650 + sx))
        if armen:
            for a, y0, y1 in ((-1, 1.95, 2.95), (1, 2.35, 3.3)):
                ax = x + a * 1.02 * q; D.append(Ding(lambda p, a=a, ax=ax, y0=y0, y1=y1: smin(staaf3(p, (x + a * .3 * q, y0 * q, z), (ax, (y0 + .12) * q, z), .27 * q), staaf3(p, (ax, (y0 + .12) * q, z), (ax, y1 * q, z), .30 * q), .1), (ax, (y0 + y1) / 2 * q, z), 1.35 * q, Mat(gr, 3, [.70, .42], tex=rib(ax)), groep=650 + sx))
        for d in D[eerst:]: d.c = d.c + np.array([0, o_, 0]); d.f = (lambda f: lambda p: f((p[0], p[1] - o_, p[2])))(d.f)
    cactus(16, 86, .98); cactus(0, 0, .44, False, (rx + .85, 2.2, ZW - .1))
    s.img[:] = L; info = kleurin(s, D, k_); return s, info, D, dict(k_=k_, cl=cl, st=st, vu=vu, cx=cx, cz=cz, mx=mx, korven=korven, vl=vl, go=vl, ij=ij, gr=gr, ta=ta, lu=lu)


def gym_fire_2():
    s, info, D, q = fire3(); k_, cl, st, vu, cx, cz, mx, vl, go = (q[a] for a in ('k_', 'cl', 'st', 'vu', 'cx', 'cz', 'mx', 'vl', 'go')); N = 6; p = info['p']; idn = info['idn']
    iov = next(i for i, d in enumerate(D) if d.groep == 620); X_, Y_, Z_ = p; rr = np.hypot(X_ - cx, Z_ - cz)
    mond = (idn == iov) & (rr < 3.75) & (np.abs(X_ - mx) < 1.6) & (yy > 30) & np.isin(s.img, (st + 1, st + 3, k_)); mond |= (idn == 0) & (np.abs(X_ - mx) < 1.6) & (rr < 3.75); ih = [i for i, d in enumerate(D) if d.groep == 623]; mond |= np.isin(idn, ih) & (yy < naarscherm(0, .62, cz - 2.9)[1])
    def schaal(s, f, X, Y):                                                    # een grote aardewerken schaal met een geglazuurde rand
        s.img[f < .90] = cl + 2; bin_ = f < .84; s.img[bin_] = cl + 1; diep = bin_ & op(~bin_, 0, 2); s.img[diep] = cl + 2; s.img[bin_ & op(~bin_, 0, 1)] = cl + 3
        h = np.arctan2(Y, X); rb = (f < .74) & (f >= .50); s.img[rb] = st + 1; t = (h / (2 * np.pi) * 28) % 1; m = rb & (np.abs(t - .5) * 2 < (f - .50) / .24); s.img[m] = cl; s.img[(f < .50) & (f >= .45)] = st + 2; s.img[(f < .74) & op(f >= .74, 0, 1)] = st + 2
    podium3(s, FOE, schaal, [cl + i for i in range(5)], cl + 3, 3); podium3(s, ME, schaal, [cl + i for i in range(5)], cl + 3, 5)
    # stand 2: het vuur staat hoger en legt een gloed op de vloer
    holte = (np.isin(idn, [iov, 0] + ih)) & (np.abs(X_ - mx) < 1.6) & (rr < 3.75) & (yy > 40) & (yy < 68); s.img[mond & (s.img == k_) & ((yy > 60) | (yy > 51) & (X_ > mx - .5))] = st + 3; s.img[mond & (idn == 0)] = st + 2; b0 = s.img.copy(); b1 = b0.copy(); vloer = (idn == 0) & ((b0 == L) | (b0 == vl)); g = ((X_ - mx - .4) / 5.2) ** 2 + ((Z_ - cz + 4.2) / 6.6) ** 2
    b1[vloer & (g < 1)] = cl + 2; b1[vloer & (g < .45)] = go; vc = [vu, vu + 1, vu + 2, vu + 3]; mxs, mys = naarscherm(mx, .3, cz - 2.6); schx, schy = naarscherm(cx, 5.8, cz); bl = {0: [], 1: []}
    rand_ = ~((idn == iov) & (yy > schy + 1) & (yy < schy + 40))
    for t, b in ((0, b0), (1, b1)):
        for f in range(N):
            im = b.copy(); vuur(im, mxs, round(mys), 11.5, (17.5, 23)[t], vc, f, N, mond, 0, False, .72); schoon(im, holte, 5, 2)
            for i, (x, y, q_) in enumerate(q['korven']): vuur(im, x, round(y) + 1, .80 * q_, (11, 9.5)[i], vc, (f + 2 * i) % N, N, None, 1.3 * i + 1, False, (.85, 1.)[i])
            if t: vuur(im, schx, round(schy) + 1, 13, 12, vc, (f + 3) % N, N, rand_, 2.2, False)
            bl[t].append(im)
    ij, gr, ta, lu = (q[a] for a in ('ij', 'gr', 'ta', 'lu')); ST = [*range(st, st + 4)]; CL = [*range(cl, cl + 5)]
    s.paletten = [[k_, *CL[1:], *range(gr, gr + 3), *ST, lu, lu + 1], [k_, *CL, *ST, *vc], [k_, *CL, *ST, *range(ta, ta + 3), vl], [k_, *range(ij, ij + 3), st, st + 1, *vc, cl + 1, cl + 3, vl, cl + 2]]
    bl[2] = bl[0]; s.img = bl[0][0].copy(); s.anders = {1: bl[1][0].copy()}
    s.film((64, 32, 40, 32), bl, 9); s.film((88, 64, 32, 32), bl, 9, fase=20); s.film((216, 72, 40, 32), bl, 9, fase=37); s.film((48, 0, 48, 16), bl, 9)
    s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


# ---- 3. Bug
def assen(rg):
    """twee assen haaks op richting rg"""
    e = np.array(rg, float); e /= np.linalg.norm(e); a = np.cross([0, 1., 0], e); a /= np.linalg.norm(a); return a, np.cross(e, a), e


def bloem3(c, rg, R, n, k, hart, seed=0, soort='rond', donker=0, kn=4):
    """bloem met echte bladen om een bol hart. soort: rond, smal, spits of pompon. k = eerste kleur (kn tinten), hart = materiaal"""
    a, b, e = assen(rg); c = np.array(c, float); lg, br = dict(rond=(.44, .40), smal=(.50, .20), spits=(.50, .28), pompon=(.5, .5))[soort]; hoek = [2 * np.pi * i / n + seed for i in range(n)]
    def lok(p): q = [p[i] - c[i] for i in range(3)]; return [sum(q[i] * w[i] for i in range(3)) for w in (a, b, e)]
    if soort == 'pompon':
        def f(p): u, v_, w = lok(p); return bol3(p, c, R * .80) - .05 * R * np.cos(np.arctan2(v_, u) * n) * np.clip(np.hypot(u, v_) / R * 1.6 - .4, 0, 1)
        def tex(p, nn, li): u, v_, w = lok(p); q = np.hypot(u, v_) / R; g = np.cos(np.arctan2(v_, u) * n) < -.80; return li + .06 - .26 * (g & (q > .34)) - .22 * (np.abs(q - .30) < .06), np.full(len(u), -1)
        return [Ding(f, c, R * 1.0, Mat(k, kn, [.80, .55, .34][:kn - 1], tex=tex))]
    def blad(p):
        u, v_, w = lok(p); ds = []
        for i, h in enumerate(hoek): x = u * np.cos(h) + v_ * np.sin(h) - R * .56; y = v_ * np.cos(h) - u * np.sin(h); ds.append(ei3((x, y, w - .16 * R * np.clip(x / R + .5, 0, 1) - (.05 * R if i % 2 else 0)), (0, 0, 0), (lg * R, br * R, .17 * R)))
        return np.sort(np.array(ds), 0)
    def tex(p, nn, li): d = blad(p); u, v_, w = lok(p); q = np.hypot(u, v_) / R; nd = (d[1] - d[0] < .085 * R) & (q > .30); return np.where(nd, li - .30, li + .05 - .16 * (q < .46)), np.full(len(li), -1)
    return [Ding(lambda p: blad(p)[0] * .9, c, R * 1.1, Mat(k, kn, [.78, .54, .34][:kn - 1], tex=tex)), Ding(lambda p: bol3(p, c + e * .10 * R, .27 * R), c + e * .1 * R, .3 * R, hart)]


def blad3(c, rg, l_, w_, mat, groep=None, kr=.25):
    """blad met een nerf, iets gebogen; begint in c en wijst naar rg"""
    e = np.array(rg, float); e /= np.linalg.norm(e); a = np.cross(e, [0, 0, 1.]); a /= np.linalg.norm(a); b = np.cross(a, e); c = np.array(c, float)
    def lok(p): q = [p[i] - c[i] for i in range(3)]; return [sum(q[i] * w[i] for i in range(3)) for w in (a, b, e)]
    def f(p): u, v_, w = lok(p); s_ = np.clip(w / l_, 0, 1); br = w_ * np.sin(np.pi * s_ ** .75) ** .8 + .03; return np.maximum(np.sqrt((u / br) ** 2 + ((v_ + kr * l_ * s_ * s_ - .30 * np.abs(u)) / .13) ** 2 + 1e-9) - 1, np.abs(w - l_ / 2) / (l_ / 2) - 1) * .11
    def tex(p, n, li): u, v_, w = lok(p); return li - .24 * (np.abs(u) < .05 + .0 * w) + .10 * (u < -.05), np.full(len(li), -1)
    return Ding(f, c + e * l_ / 2, l_ * .75, Mat(mat.k, mat.n, mat.grens, tex=tex), groep=groep)


def bug3(fase=0., vak=None):
    s = Scene('gym_bug_2'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(198, 122, 150), (58, 24, 88), (198, 122, 150)]
    verloop2(s, [(0, (252, 238, 206), (44, 26, 92)), (47, (255, 248, 228), (112, 52, 140)), (48, (244, 178, 196), (142, 54, 140)), (70, (248, 194, 208), (124, 48, 134)), (111, (238, 170, 192), (72, 30, 104))])
    k_ = K([(84, 34, 72)], [(24, 8, 46)])
    cr = K([(255, 253, 244), (252, 236, 212), (232, 204, 188), (200, 160, 164)], [(214, 180, 250), (150, 92, 190), (106, 66, 166), (68, 38, 118)])
    ro = K([(255, 206, 228), (250, 148, 198), (224, 88, 158), (162, 52, 124)], [(255, 178, 240), (240, 108, 208), (184, 52, 168), (106, 26, 118)])
    ge = K([(255, 246, 156), (255, 212, 76), (236, 150, 54), (178, 94, 54)], [(255, 250, 170), (255, 206, 78), (226, 122, 70), (140, 56, 84)])
    bl = K([(192, 216, 255), (122, 158, 250), (76, 102, 206)], [(150, 196, 255), (86, 122, 248), (56, 62, 184)])
    mi = K([(190, 250, 226), (114, 220, 194), (44, 140, 124)], [(150, 252, 238), (66, 206, 208), (28, 104, 138)])
    gr = K([(180, 232, 100), (88, 186, 92), (44, 140, 124)], [(150, 222, 112), (50, 146, 120), (28, 104, 138)])
    vl = cr + 1; M = dict(cr=Mat(cr, 4, [.78, .54, .34]), ro=Mat(ro, 4, [.82, .56, .34]), ge=Mat(ge, 4, [.78, .52, .32]), mi=Mat(mi, 3, [.74, .44]), bl=Mat(bl, 3, [.68, .40]), gr=Mat(gr, 3, [.66, .38]), k=Mat(k_, 1))
    def vloer(p, n, li):
        x, z = p[0], p[2]; a = np.floor(x / 3.6 + .5).astype(int); b = np.searchsorted([30.6, 33.6, 37.2, 41.4, 46.0], z); px = z / F0; pz = z * z / F0 / OOG; kl = np.where((a + b) % 2 == 0, L, vl); kl = np.where(li < .60, ro + 1 if 0 else cr + 3, kl); return li, kl
    D = [Ding(lambda p: p[1] + 0., (0, -500, 45), 520, Mat(0, 1, tex=vloer), rand=False)]
    deur, raam = 6.6, 1.25
    def boogd(p, x, y0, y1, b): return veel(p[0] - x, p[1], [(-b, y0), (-b, y1 - b * .95), (-b * .86, y1 - b * .45), (-b * .5, y1 - b * .12), (0, y1), (b * .5, y1 - b * .12), (b * .86, y1 - b * .45), (b, y1 - b * .95), (b, y0)])
    def muurtex(p, n, li):
        k = np.full(len(li), -1); v_ = (np.abs(n[2]) > .8) & ((li >= .55) | (p[1] > 4.3)); k[v_] = L; v_ = v_ & (p[1] < 4.3); bn = np.abs((p[0] / 1.35) % 1 - .5) < .5 / 1.35 * p[2] / F0; k[v_ & bn] = cr + 2; return li, k
    def muur(p): return np.maximum(np.maximum(ZW + .1 - p[2], p[2] - 54.5), -np.minimum(boogd(p, deur, -1, 3.55, 1.55), doos3(p, (raam, 2.95, 52), (1.75, .85, 5), .02)))
    D.append(Ding(muur, (0, 3, 52), 60, Mat(cr, 4, [.78, .54, .34], tex=muurtex), rand=False, werp=False))
    # lambrisering met paneeltjes en een dikke lijst
    def lam(p):
        q = np.abs((p[0] / 2.1) % 1 - .5) * 2.1; pan = np.maximum(q - .76, np.abs(p[1] - .85) - .48); d = np.maximum(np.abs(p[2] - ZW) - .22 + .12 * (pan < 0), p[1] - 1.72); return np.maximum(d, -boogd(p, deur, -1, 3.55, 2.0)) * .8
    D += [Ding(lam, (0, .8, ZW), 60, M['ro'], rand=False, werp=False), Ding(lambda p: np.maximum(np.hypot(p[1] - 1.80, p[2] - ZW + .30) - .20, -boogd(p, deur, -1, 3.55, 1.9)), (0, 1.8, ZW), 60, M['cr'], groep=700, werp=False), Ding(lambda p: np.hypot(p[1] - 4.24, (p[2] - ZW) * .8) - .17, (0, 4.4, ZW), 60, M['cr'], groep=700, werp=False)]
    # poort: dikke gouden boog, een kier tussen twee deuren die schuin openstaan
    D.append(Ding(lambda p: np.maximum(np.maximum(np.abs(boogd(p, deur, -.5, 3.55, 1.55) - .20) - .24, np.abs(p[2] - ZW) - .55), -p[1]), (deur, 2.4, ZW), 3.6, M['ge'], groep=701))
    def deurtje(kant):
        t = kant * .62; cs, sn = np.cos(t), np.sin(t); hx = deur + kant * 1.5
        def lok(p): x, z = p[0] - hx, p[2] - 51.6; return -kant * (x * cs - z * sn), x * sn + z * cs
        def f(p): u, w = lok(p); vorm = np.maximum(np.abs(u - .74) - .74, boogd((deur + kant * (1.5 - u), p[1], 0), deur, -.5, 3.51, 1.5)); return np.maximum(vorm, np.abs(w) - .10) * .8
        def tex(p, n, li):
            u, w = lok(p); k = np.full(len(li), -1); pan = np.maximum(np.abs(u - .74) - .42, np.abs(p[1] - 1.0) - .52); ra = np.hypot(u - .74, (p[1] - 2.35)) - .36; k[(np.abs(pan) < .07)] = np.where(li < .44, mi + 1, mi + 2)[np.abs(pan) < .07]; k[ra < 0] = ge + 1; k[(ra >= 0) & (ra < .14)] = k_; return li, k
        return Ding(f, (hx - kant * .6, 2.4, 51.6), 2.9, Mat(mi, 3, [.74, .44], tex=tex), groep=702 + kant)
    D += [deurtje(-1), deurtje(1), Ding(lambda p: np.maximum(56 - p[2], np.abs(p[0] - deur) - 2), (deur, 2, 56), 4, Mat(ro + 3, 1), rand=False, werp=False)]
    # raam met kozijn, vensterbank en een gestreept zonnescherm dat naar voren helt
    def buiten_(p, n, li): x, y = p[0], p[1]; k = np.full(len(x), bl); h = 2.55 + .22 * np.sin(x * 1.5 + .6); k[y < h] = mi + 1; k[(y < h) & (y > h - .22)] = mi; k[y < h - .55] = mi + 2; return li, k
    D += [Ding(lambda p: np.maximum(54.2 - p[2], np.abs(p[0] - raam) - 2.2), (raam, 3, 54.2), 4, Mat(bl, 1, tex=buiten_), rand=False, werp=False), Ding(lambda p: np.maximum(np.abs(np.maximum(np.abs(p[0] - raam) - 1.75, np.abs(p[1] - 2.95) - .85) - .10) - .17, np.abs(p[2] - ZW) - .35), (raam, 2.95, ZW), 2.6, M['ge'], groep=710),
          Ding(lambda p: doos3(p, (raam, 2.9, 51.5), (.10, .9, .12), .03), (raam, 2.9, 51.5), 1.5, M['ge'], groep=710), Ding(lambda p: doos3(p, (raam, 2.02, ZW - .4), (2.15, .17, .55), .08), (raam, 2.2, ZW - .4), 2.4, M['cr'], groep=711)]
    def scherm(p): z = ZW - p[2]; y = p[1] - (4.02 - .40 * z); ro_ = .10 * np.abs(np.sin((p[0] - raam) * np.pi / .92)); return np.maximum(np.maximum(np.abs(y - .0) - .16 - ro_ * np.clip(z - .7, 0, 1), np.abs(z - .6) - .7), np.abs(p[0] - raam) - 2.3) * .75
    def schermk(p, n, li): st = np.floor((p[0] - raam) / .92 + 50).astype(int) % 2 == 0; t = np.where(li > .74, 0, np.where(li > .52, 1, 2)); return li, np.where(st, ro + 1 + np.minimum(t, 2), cr + t)
    D.append(Ding(scherm, (raam, 3.9, ZW - .6), 2.7, Mat(ro, 1, tex=schermk), groep=712))
    # praalwagens
    wagens = []; HART = Mat(ge, 4, [.72, .46, .28])
    def wagen(sx, sy, q, th, tuil, wiel_k, id_):
        g = grond(sx, sy); gx, gz = g[0], g[2]; cs, sn = np.cos(th), np.sin(th); n0 = len(D)
        def lok(p): x, z = (p[0] - gx) / q, (p[2] - gz) / q; return x * cs - z * sn, p[1] / q, x * sn + z * cs
        def wer(u, y, w): return np.array([gx + q * (u * cs + w * sn), y * q, gz + q * (-u * sn + w * cs)])
        def D_(f, c, r_, mat, gr_): D.append(Ding(lambda p: f(lok(p)) * q, wer(*c), r_ * q, mat, groep=720 + id_ * 20 + gr_))
        def paneel(p, n, li):
            u, y, w = lok(p); t = np.where(li > .74, 0, np.where(li > .50, 1, 2)); lang = np.abs(w) > 1.27; e = np.where(lang, u / .86, w / .86); f_ = np.abs((e + 50.5) % 1 - .5) * 2; rt = (1 - f_) > (1.86 - y) / .80; return li, np.where((y > 1.0) & (y < 1.86) & ~rt | (q < .85), ro + 1 + np.minimum(t, 2), -1)
        D_(lambda p: np.maximum(doos3(p, (0, 1.42, 0), (2.6, .56, 1.3), .08), -doos3(p, (0, 1.9, 0), (2.35, .5, 1.05), .05)), (0, 1.4, 0), 3.1, Mat(cr, 4, [.80, .56, .36], tex=paneel), 0)
        D_(lambda p: np.maximum(doos3(p, (0, 1.98, 0), (2.75, .13, 1.45), .10), -doos3(p, (0, 1.9, 0), (2.35, .8, 1.05), .05)), (0, 1.98, 0), 3.2, M['ge'], 1); D_(lambda p: doos3(p, (0, .90, 0), (2.7, .12, 1.4), .08), (0, .9, 0), 3.2, M['ge'], 2)
        D_(lambda p: doos3(p, (0, .72, 0), (2.2, .12, 1.0), .04), (0, .7, 0), 2.6, Mat(k_, 1), 3)
        for u, w in ((-1.65, -1.5), (1.65, -1.5), (1.65, 1.5), (-1.65, 1.5)):
            def wiel(p, u=u, w=w): rr = np.hypot(p[0] - u, p[1] - .78); return np.maximum(rr - .78, np.abs(p[2] - w) - .15) - .03
            def wielk(p, n, li, u=u, w=w):
                a, y, z = lok(p); rr = np.hypot(a - u, y - .78); h = np.arctan2(y - .78, a - u); k = np.full(len(li), -1); bn = (rr > .24) & (rr < .56); k[bn & ((np.abs(np.sin(h * 3 + .4)) > .42) | (q < .85))] = k_; k[rr < (.15 if q > .85 else .24)] = wiel_k; return li, k
            D_(wiel, (u, .78, w), .95, Mat(ge, 4, [.76, .50, .30], tex=wielk), 4 + int(u > 0) + 2 * int(w > 0))
        D_(lambda p: np.minimum(staaf3(p, (2.7, .95, 0), (3.9, .55, 0), .12), bol3(p, (3.95, .55, 0), .24)), (3.3, .7, 0), 1.1, M['ge'], 9)
        def mos(p, n, li): return li - .16 * (np.sin(p[0] * 5 / q) * np.sin(p[2] * 5 / q + 1) > .35), np.full(len(li), -1)
        D_(lambda p: ei3(p, (0, 1.95, 0), (2.35, .75, 1.08)), (0, 1.95, 0), 2.4, Mat(gr, 3, [.66, .38], tex=mos), 10); D[-1].rand = False
        mid = wer(0, 2, 0)
        for i, (u, y, w, R, n, soort, kl, sd) in enumerate(tuil):                  # elke bloem heeft een eigen vorm, maat, richting en ritme
            zw = .08 * np.sin(2 * np.pi * fase + i * 1.3) * (y - 1.6); c = wer(u, y, w) + np.array([zw, -.03 * abs(zw), 0]) * q; rg = np.array([(c[0] - mid[0]) * .32 / q + zw * .8, .42 + .10 * (y - 2.8), -1.]); k, kn, hart = dict(ro=(ro, 4, HART), ge=(ge, 4, M['ro']), bl=(bl, 3, HART), cr=(cr, 4, HART), mi=(mi, 3, HART))[kl]
            D.append(Ding(lambda p, c=c, m=wer(u * .7, 1.9, w * .5): staaf3(p, c, m, .10 * q), (c + wer(u * .7, 1.9, w * .5)) / 2, 1.6 * q, M['gr'])); D.extend(bloem3(c, rg, R * q, n, k, hart, sd, soort, 0, kn))
        for u, y, w, du, dy, l_ in ((-2.2, 2.1, -.9, -.8, .15, 1.3), (2.2, 2.1, -.9, .8, .2, 1.3), (-1.1, 2.0, -1.15, -.3, -.25, 1.0), (.55, 2.0, -1.2, .35, -.2, 1.05))[:4 if q > .85 else 2]:
            a, b = wer(u, y, w), wer(u + du, y + dy, w - .45); D.append(blad3(a, b - a, l_ * q, .34 * q, M['gr'], groep=720 + id_ * 20 + 15))
        wagens.append((n0, len(D)))
    wagen(38, 84, .94, .36, [(-1.55, 3.0, .2, 1.05, 5, 'rond', 'ro', .3), (1.6, 3.15, .3, 1.0, 9, 'smal', 'cr', .1), (.05, 3.95, .5, 1.12, 6, 'rond', 'ge', .5), (-.55, 2.55, -.8, .72, 5, 'pompon', 'bl', 0), (.95, 2.45, -.95, .80, 5, 'spits', 'ro', .9), (-1.9, 2.35, -.9, .55, 8, 'smal', 'ge', .4)], bl + 1, 0)
    wagen(96, 57.5, .74, .34, [(-1.35, 3.0, .0, 1.42, 6, 'rond', 'bl', .2), (1.45, 3.0, .0, 1.38, 5, 'rond', 'ro', .7), (.1, 4.25, .5, 1.30, 5, 'pompon', 'ge', 0)], ro + 2, 1)
    wagen(215, 52, .68, .34, [(-1.35, 3.0, .0, 1.38, 5, 'pompon', 'ro', 0), (1.45, 3.05, .0, 1.42, 5, 'rond', 'ge', .5), (.1, 4.25, .5, 1.36, 6, 'rond', 'cr', .3)], bl + 1, 2)
    # trommels
    def trom(sx, sy, q, mat, zz):
        g = grond(sx, sy); x, z = g[0], g[2]
        def tex(p, n, li): a = np.arctan2(p[0] - x, -(p[2] - z)); t = np.abs((a * 4 / np.pi + 50) % 1 - .5) * 2; k = np.full(len(li), -1); m = (np.abs((p[1] / q - .34) / .62 - t) < .20) & (n[1] < .7) & (p[1] < 1.02 * q) & (p[1] > .28 * q); k[m] = cr; k[(n[1] > .7) & (np.hypot(p[0] - x, p[2] - z) < .86 * q) & (p[1] > q)] = cr; return li, k
        D.append(Ding(lambda p: draai3(p, (x, 0, z), [(a * q, b * q) for a, b in ((0, 0), (.95, 0), (1.02, .06), (1.02, .22), (.94, .28), (.98, .66), (.94, 1.04), (1.02, 1.10), (1.02, 1.28), (.96, 1.32), (.88, 1.30), (.84, 1.24), (0, 1.24))]), (x, .65 * q, z), 1.35 * q, Mat(mat, 3 if mat == mi else 4, [.80, .54, .32][:2 if mat == mi else 3], tex=tex), groep=790 + sx))
        D.append(Ding(lambda p: np.minimum(np.abs(p[1] - .14 * q) - .10 * q, np.abs(p[1] - 1.19 * q) - .10 * q) * 0 + np.maximum(np.minimum(np.abs(p[1] - .14 * q), np.abs(p[1] - 1.19 * q)) - .11 * q, np.abs(np.hypot(p[0] - x, p[2] - z) - 1.0 * q) - .06 * q), (x, .65 * q, z), 1.4 * q, M['ge'], groep=790 + sx))
    trom(107, 97, .92, ro, 0); trom(237, 107, .80, mi, 1)
    s.img[:] = L; info = kleurin(s, D, k_, vak, n=3); return s, info, D, dict(k_=k_, cr=cr, ro=ro, ge=ge, bl=bl, mi=mi, gr=gr, vl=vl)


def gym_bug_2():
    N = 4; s, info, D, q = bug3(); k_, cr, ro, ge, bl, mi, gr, vl = (q[a] for a in ('k_', 'cr', 'ro', 'ge', 'bl', 'mi', 'gr', 'vl')); beelden = [s.img] + [bug3(f / N, (0, 16, 128, 64))[0].img for f in range(1, N)]
    # ---- slinger: vlaggetjes met een plooi; wiegt met een golfband, dus op die regels staat verder niets
    def slinger(im):
        kl = [dict(r=ro, g=ge, n=gr, b=bl, m=mi)[a] + 1 for a in 'rgnbmbnrgbmbgnrgbmbg']; hg = lambda x: .6 + 4.4 * 4 * (((x + 20) % 64) / 64) * (1 - ((x + 20) % 64) / 64)
        for x in range(W): im[int(round(hg(x))), x] = k_
        for i, x in enumerate(np.arange(0, W, 12.8)):
            m_ = x + 6.4; pt = [(m_ - 4.9, hg((m_ - 4.9) % W) + 1), (m_ + 4.9, hg((m_ + 4.9) % W) + 1), (m_ + .3, hg(m_ % W) + 6.7)]; m = vlak(pt) & (im != k_); u = dx_(m_) + (yy - hg(m_ % W)) * .25; c = kl[i]; licht = c - 1 if c != cr else c; don = c + 1 if c != cr else c + 2; mid = c if c != cr else c + 1
            im[m] = np.where(u < -1.6, mid, np.where(u < .8, licht, np.where(u < 2.6, mid, don)))[m]
    def toneel(s, f, X, Y):
        s.img[f < .90] = cr; bin_ = f < .86; s.img[bin_] = ro + 1; s.img[bin_ & op(~bin_, 0, 1)] = ro + 2; b2 = f < .70; s.img[b2] = cr; s.img[b2 & op(~b2, 0, 1)] = cr + 2; s.img[bin_ & ~b2 & op(b2, 0, 1)] = ro
        h = np.arctan2(Y, X); b3 = f < .34 + .15 * np.abs(np.cos(h * 4)); s.img[b3] = cr + 1; s.img[b3 & op(~b3, 0, 1)] = cr + 2; s.img[f < .13] = ge + 1; s.img[(f < .13) & op(f >= .13, 0, -1)] = ge + 2
    for i, im in enumerate(beelden):
        s.img = im; slinger(im)
        for pt in (FOE, ME):
            zij = podium3(s, pt, toneel, [cr, cr, cr + 1, cr + 2, cr + 3], cr + 3, 3); X = dx_(pt[0]) / pt[2]; h = np.arcsin(np.clip(X, -1, 1)); zk = np.where(np.abs(X) < 1, pt[1] + pt[3] * np.sqrt(np.clip(1 - X * X, 0, 1)), 0); d = yy - zk
            e = np.abs((h * 24 / np.pi + 50) % 1 - .5) * 2; m = zij & (1 - e > (d - 1) / 5.4) & (d > 0); rij_ = np.floor(h * 24 / np.pi + 50).astype(int) % 2 == 0; l = (X > -.1).astype(int) + (X > .62)
            s.img[m] = np.where(rij_, ro + 1 + np.minimum(l, 2), ge + 1 + np.minimum(l, 2))[m]
    s.paletten = [[k_, *range(ro, ro + 4), *range(ge, ge + 4), gr, gr + 1, mi + 2, cr, cr + 3], [k_, *range(bl, bl + 3), *range(ge, ge + 4), gr, gr + 1, mi + 2, ro + 1, ro + 2, cr + 3], [k_, *range(cr, cr + 4), ge, ge + 1, ge + 2, gr, gr + 1, mi + 2, ro + 1, ro + 2, ro + 3], [k_, *range(cr, cr + 4), mi, mi + 1, mi + 2, *range(bl, bl + 3), ge + 1, ge + 2, ge + 3]]
    beelden = [im.copy() for im in beelden]; s.img = beelden[0].copy(); s.film((0, 24, 72, 48), beelden, 14); s.film((72, 24, 48, 24), beelden, 14, fase=20)
    s.banden = [(0, 0, 4), (13, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


# ---- 4. Grass
def bundel2(sx, sy, boven, onder_, y1=92, zacht=5.):
    """lichtbundel op het scherm: 0 buiten, 1 in de kern; de rand loopt over een paar pixels uit"""
    u = np.clip(sy / y1, 0, 1); a = boven[0] + (onder_[0] - boven[0]) * u; b = boven[1] + (onder_[1] - boven[1]) * u; z = zacht * (.7 + .8 * u); return np.clip(np.minimum(sx - a, b - sx) / z + .0, 0, 1) * np.clip((y1 + 6 - sy) / 10, 0, 1)


def grass3(t=0, vak=None):
    s = Scene('gym_grass_2'); s.vlag = 1; s.zacht = True; K = twee(s); s.schaduw = [(48, 70, 84), (16, 16, 50), (48, 70, 84)]
    verloop2(s, [(0, (104, 138, 138), (40, 44, 96)), (48, (96, 130, 132), (38, 44, 98)), (75, (112, 146, 140), (44, 52, 106)), (111, (84, 116, 122), (24, 28, 72))])
    k_ = K([(30, 32, 48)], [(12, 8, 34)])
    mu = K([(150, 176, 168), (108, 138, 140), (78, 106, 116), (54, 76, 92)], [(104, 116, 176), (66, 74, 138), (44, 48, 104), (26, 28, 72)])
    bu = K([(214, 220, 176), (166, 186, 160), (136, 162, 150)], [(255, 224, 120), (190, 146, 108), (128, 100, 118)])
    st = K([(226, 192, 136), (184, 142, 100), (138, 98, 76), (96, 66, 60), (64, 46, 54)], [(255, 214, 124), (214, 138, 84), (142, 80, 80), (88, 48, 72), (50, 26, 58)])
    gr = K([(188, 226, 104), (108, 184, 84), (52, 130, 82), (30, 82, 72)], [(196, 226, 96), (92, 170, 88), (36, 106, 90), (22, 58, 80)])
    wa = K([(232, 250, 250), (150, 214, 232), (84, 158, 206), (48, 104, 162)], [(206, 226, 255), (112, 158, 246), (62, 96, 212), (36, 54, 150)])
    pi_ = K([(222, 110, 160), (150, 62, 116)], [(236, 92, 176), (136, 40, 122)])
    M = dict(muur=Mat(mu, 4, [.74, .50, .30]), hout=Mat(st, 5, [.86, .64, .44, .26]), groen=Mat(gr, 4, [.72, .48, .28]))
    # beek: een geul in de vloer langs een gebogen lijn, van de waterval in de wand naar links vooraan
    pad = np.array([(-12.35, 53.), (-12.3, 48.), (-12.2, 44.), (-12.6, 40.), (-13.6, 36.5), (-15.6, 34.)])
    def langs(p):
        """afstand tot de beek, met teken (links -, rechts +) en de weg langs de beek"""
        best = np.full(p[0].shape, 1e9); tk = np.zeros(p[0].shape); weg = np.zeros(p[0].shape); tot = 0
        for (ax, az), (bx, bz) in zip(pad, pad[1:]):
            vx, vz = bx - ax, bz - az; L_ = np.hypot(vx, vz); u = np.clip(((p[0] - ax) * vx + (p[2] - az) * vz) / L_ ** 2, 0, 1); dx, dz = p[0] - ax - u * vx, p[2] - az - u * vz; d = np.hypot(dx, dz); m = d < best; best = np.where(m, d, best); tk = np.where(m, np.sign(vx * dz - vz * dx), tk); weg = np.where(m, tot + u * L_, weg); tot += L_
        return best, tk, weg
    def vloertex(p, n, li):
        _, u = plavuizen(0, 6, [30.4, 33.4, 37.0, 41.0, 45.6], 4.8, (mu + 3, mu + 3, mu), weg=.3, schuin=.25)(p, n, li); return li, u
    D = [Ding(lambda p: np.maximum(p[1], 1.75 - langs(p)[0]), (0, -500, 45), 520, Mat(0, 1, tex=vloertex), rand=False), Ding(lambda p: p[1] + .62, (0, -500.6, 45), 520, Mat(wa + 2, 1), rand=False)]
    # oever: een dikke rand van grote afgeronde stenen
    def oever(p):
        d, tk, weg = langs(p); w = weg + (tk > 0) * 1.1; q = np.abs(w / 2.3 - np.round(w / 2.3)) * 2.3                       # voegen tussen de stenen
        return np.sqrt(np.maximum(np.abs(d - 1.95) - .22, 0) ** 2 + np.maximum(np.abs(p[1] + .1) - .42, 0) ** 2) * .85 - .14 + .12 * np.exp(-(q / .10) ** 2)
    D.append(Ding(oever, (-13, 0, 43), 13.5, M['muur'], groep=800))
    # wand: pijlers, een plint van grote blokken en bovenin een rij dakramen met een diepe negge
    ramen = [(-13.4, -7.6), (-6.4, -.6), (.6, 6.4), (7.6, 13.4)]
    def wand(p):
        d = np.maximum(ZW + .2 - p[2], p[2] - 55.)
        for a, b in ramen: d = np.maximum(d, -np.maximum(np.maximum(a - p[0], p[0] - b), 4.85 - p[1]))
        return np.maximum(d, -np.maximum(np.abs(p[0] + 12.35) - 1.45, np.maximum(p[1] - 3.25 + .22 * (p[0] + 12.35) ** 2 * .6, -p[1] - 2)))
    D.append(Ding(wand, (0, 3, 52), 60, M['muur'], rand=False, werp=False))
    D.append(Ding(lambda p: np.maximum(54 - p[2], np.abs(p[0] + 12.35) - 2), (-12.35, 1, 54), 5, Mat(k_, 1), rand=False, werp=False))
    def glas(p, n, li):
        x, y = p[0], p[1]; k = np.where(y > 5.55, mu + 2, mu + 1); open_ = ((x > -13.4) & (x < -7.6)) | ((x > 7.6) & (t == 1)); k = np.where(open_, np.where(((x + y * 1.4) % 3.1 < .5), bu + 1, bu), k); s2 = ((x * .8 + y) % 3.4 < .55) & ~open_; k = np.where(s2, mu, k); return li, k
    D.append(Ding(lambda p: np.maximum(52.6 - p[2], 4.5 - p[1]), (0, 5, 60), 60, Mat(mu, 1, tex=glas), rand=False, werp=False))
    D.append(Ding(lambda p: doos3(p, (0, 4.72, ZW - .1), (40, .16, .62), .08), (0, 4.7, ZW), 41, M['muur'], groep=801))
    def plint(p):
        w = p[0] / 3.9 + .2; q = np.abs(w - np.round(w)) * 3.9; d = doos3(p, (0, .55, ZW + .1), (40, .72, .45), .18) + .16 * np.exp(-(q / .12) ** 2); return np.maximum(d, 1.9 - np.abs(p[0] + 12.35))
    D.append(Ding(plint, (0, .5, ZW), 41, M['muur'], groep=802))
    for x in (-7.0, 7.0): D.append(Ding(lambda p, x=x: doos3(p, (x, 2.8, ZW), (.55, 4., .62), .16), (x, 2.8, ZW), 4.5, M['muur'], groep=803))
    # omlijsting van de waterval
    D.append(Ding(lambda p: np.maximum(np.abs(np.maximum(np.abs(p[0] + 12.35) - 1.45, p[1] - 3.25 + .13 * (p[0] + 12.35) ** 2) - .22) - .30, np.abs(p[2] - ZW + .1) - .55) - .06, (-12.35, 1.6, ZW), 3.6, M['muur'], groep=804))
    # luik rechts: een gewoon raam met kozijn, vensterbank en half open luiken
    rx = 10.2; D += [Ding(lambda p: np.maximum(np.abs(np.maximum(np.abs(p[0] - rx) - 1.25, np.abs(p[1] - 3.0) - 1.05) - .1) - .17, np.abs(p[2] - ZW) - .4), (rx, 3, ZW), 2.3, M['hout'], groep=805), Ding(lambda p: np.maximum(np.maximum(np.abs(p[0] - rx) - 1.2, np.abs(p[1] - 3.0) - 1.0), np.abs(p[2] - ZW) - .25), (rx, 3, ZW), 1.8, Mat(wa, 1, tex=lambda p, n, li: (li, np.where((p[0] - rx + p[1]) % 1.7 < .4, wa + 1, wa + 2))), rand=False), Ding(lambda p: np.minimum(doos3(p, (rx, 3., 50.75), (.09, 1.05, .1), .03), doos3(p, (rx, 3., 50.75), (1.25, .09, .1), .03)), (rx, 3, 50.75), 1.8, M['hout'], groep=805), Ding(lambda p: doos3(p, (rx, 1.86, ZW - .4), (1.6, .15, .55), .07), (rx, 1.86, ZW - .4), 1.9, M['hout'], groep=806)]
    # de reuzenstam: schors in lange ribbels, wortels die uit de stam vloeien en in de vloer verdwijnen
    c = grond(79, 60); cx, cz = c[0], c[2]
    wt = [(-2.9, -.2, .75), (-2.0, -2.6, .80), (.2, -3.6, .92), (2.3, -2.7, .80), (3.4, -.6, .62), (2.4, 2., .7), (-2.2, 2., .7)]
    def stam(p):
        x, y, z = p[0] - cx - .10 * np.sin(p[1] * .7), p[1], p[2] - cz; a = np.arctan2(x, -z); rr = np.hypot(x, z); R = 2.05 + 1.05 * np.exp(-np.clip(y, -1, 9) / 1.0) + .05 * np.clip(y - 3.5, 0, 9); d = (rr - R) * .8
        for wx, wz, q in wt:
            l_ = np.hypot(wx, wz); ux, uz = wx / l_, wz / l_; o = min(1., q / .75); g = [(ux * 1.5, 1.7, uz * 1.5), (ux * 2.5 * o, .80, uz * 2.5 * o), (ux * 3.4 * o + .3 * uz, .30, uz * 3.4 * o - .3 * ux), (ux * 4.7 * o - .2 * uz, -.35, uz * 4.7 * o + .2 * ux)]; P = (x, y, z); e = np.full(np.shape(x), 1e9)
            for (a0, a1), (r0, r1) in zip(zip(g, g[1:]), ((.95, .72), (.72, .50), (.50, .26))): e = np.minimum(e, staaf3(P, a0, a1, r0 * q, r1 * q))
            d = smin(d, e, .75)
        rib = np.abs(np.sin(a * 5.5 + .5 * np.sin(y * .9) + .35 * np.sin(y * 2.1 + a * 3))) ; return (d + .13 * np.exp(-(rib / .22) ** 2) * np.clip((y + .3) / 1.2, .25, 1)) * .8
    def schorst(p, n, li):
        x, y, z = p[0] - cx - .10 * np.sin(p[1] * .7), p[1], p[2] - cz; a = np.arctan2(x, -z); rib = np.abs(np.sin(a * 5.5 + .5 * np.sin(y * .9) + .35 * np.sin(y * 2.1 + a * 3)))
        b_ = (a * 5.5 + .5 * np.sin(y * .9) + .35 * np.sin(y * 2.1 + a * 3)) / np.pi; k = np.floor(b_); u = b_ - k - .5 + .13 * np.sin(y * 1.5 + k * 2.1); lang_ = np.sin(y * 1.15 + k * 2.4) > -.15        # lange groef midden op een ribbel, die uitloopt en verderop weer begint
        return li - .22 * (rib < .26) - .17 * ((np.abs(u) < .10) & lang_) + .07 * ((u > -.30) & (u < -.12) & lang_), np.full(len(li), -1)
    D.append(Ding(stam, (cx, 3.2, cz), 6.6, Mat(st, 5, [.80, .58, .40, .24], tex=schorst), groep=810, werp=False))
    for a, y, q in ((-.75, 3.7, .62), (-.45, 2.75, .52), (.75, 3.2, .60)):       # elfenbankjes op de stam
        fx, fz = cx + np.sin(a) * 2.35, cz - np.cos(a) * 2.35; D.append(Ding(lambda p, fx=fx, fz=fz, y=y, q=q: np.maximum(ei3(p, (fx, y - .1, fz), (q, .72 * q, q)), y - .12 - p[1]), (fx, y, fz), q * 1.2, Mat(st, 4, [.90, .66, .42], tex=lambda p, n, li, fx=fx, fz=fz, q=q, y=y: (li - .20 * (np.abs(np.hypot(p[0] - fx, p[2] - fz) / q - .72) < .08) + .1 * (p[1] < y + .02), np.full(len(li), -1))), groep=811))
    # kweekbakken: planken kist met zichtbare zijkant, aarde en kroppen sla
    def bak(sx, sy, q, th, n_, rood=False):
        g = grond(sx, sy); gx, gz = g[0], g[2]; cs, sn = np.cos(th), np.sin(th); hb = .62 * n_ + .12; id_ = 820 + int(sx)
        def lok(p): x, z = (p[0] - gx) / q, (p[2] - gz) / q; return x * cs - z * sn, p[1] / q, x * sn + z * cs
        def wer(u, y, w): return np.array([gx + q * (u * cs + w * sn), y * q, gz + q * (-u * sn + w * cs)])
        def plank(p, n, li): u, y, w = lok(p); return li - .22 * (np.abs(y - .47) < .05) , np.full(len(li), -1)
        D.append(Ding(lambda p: (lambda l: np.maximum(doos3(l, (0, .45, 0), (hb, .45, .72), .05), -doos3(l, (0, .95, 0), (hb - .13, .3, .59), .02)))(lok(p)) * q, wer(0, .45, 0), (hb + 1.1) * q, Mat(st, 5, [.86, .62, .42, .24], tex=plank), groep=id_))
        for u in (-1, 1): D.append(Ding(lambda p, u=u: doos3(lok(p), (u * (hb - .06), .5, -.70), (.13, .56, .10), .04) * q, wer(u * hb, .5, -.7), .9 * q, M['hout'], groep=id_))
        for i in range(n_):
            c_ = wer(-hb + .74 + i * 1.24, 1.02 + .04 * (i % 2), 0); R = .74 * q * (1 + .06 * ((i * 7) % 3 - 1)); vs = [(np.sin(h), .10 + .22 * (j % 2), -np.cos(h)) for j, h in enumerate(np.linspace(0, 2 * np.pi, 7, endpoint=False) + i * .5)]
            def krop(p, c_=c_, R=R, vs=vs, wie=False):
                x = [(p[a] - c_[a]) / R for a in range(3)]; ds = [bol3(x, (0, .30, 0), .55)]
                for a, b, c2 in vs: ds.append(ei3(x, (a * .55, b + .08, c2 * .55), (.44, .46, .44)))
                return np.array(ds) if wie else np.min(ds, 0) * R * .9
            def kropk(p, n, li, krop=krop, c_=c_, R=R, vs=vs):
                d = np.sort(krop(p, wie=True), 0); y = (p[1] - c_[1]) / R; return li - .34 * (d[1] - d[0] < .11) + .08 * (y > .5), np.full(len(li), -1)
            D.append(Ding(krop, c_ + np.array([0, .2 * R, 0]), 1.25 * R, Mat(gr, 4, [.80, .56, .34], tex=kropk)))
    bak(86, 93, .80, .30, 3); bak(238, 109, .86, .30, 3)
    # klimop die van de richel hangt
    def klimop(x, l_, seed):
        z = ZW - .75; w = lambda y: x + .16 * np.sin(y * 1.7 + seed); n_ = int(l_ / .42); bl = [(w(4.6 - i * .42) + (.27 if i % 2 else -.27), 4.55 - i * .42, z - .08, .40 - .012 * i, (1 if i % 2 else -1)) for i in range(n_)]
        def vorm(p, wie=False):
            ds = []
            for a, b, c2, R, k in bl: u = (p[0] - a) * .85 - k * (p[1] - b) * .5; q_ = (p[1] - b) * .85 + k * (p[0] - a) * .5; ds.append(ei3((u, q_, p[2] - c2 - .25 * np.abs(q_)), (0, 0, 0), (R, R * .66, .14)))
            return np.array(ds) if wie else np.min(ds, 0) * .8
        def tex(p, n, li): d = np.sort(vorm(p, True), 0); return li - .30 * (d[1] - d[0] < .06), np.full(len(li), -1)
        D.append(Ding(vorm, (x, 4.7 - l_ / 2, z), l_ / 2 + .8, Mat(gr, 4, [.78, .56, .36], tex=tex)))
    klimop(13.4, 3.3, 1.); klimop(12.35, 1.9, 2.4)
    s.img[:] = L; X = KX[xx] + .5; licht_ = [i for i, d in enumerate(D) if d.groep in (801, 802, 803, 804, 810, 811) or (d.mat is M['muur'] and d.groep is None)]
    def extra(p, vol):
        b = bundel2(X, yy, (14, 52), (54, 124)) + (bundel2(X, yy, (190, 226), (120, 196), 84) if t else 0); x0, y0, w, h = vak or (0, 0, W, H); return (np.where(vol == ist, .10, 0)) * np.clip(b, 0, 1)[y0:y0 + h, x0:x0 + w]
    ist = next(i for i, d in enumerate(D) if d.groep == 810); info = kleurin(s, D, k_, vak, n=4, extra=extra); return s, info, D, dict(licht=[i for i in licht_ if i != ist and D[i].groep != 811], iw=next(i for i, d in enumerate(D) if d.f is wand), k_=k_, mu=mu, bu=bu, st=st, gr=gr, wa=wa, pi_=pi_, langs=langs, X=X)


def rustig(t, m, r_=3, keer=2):
    """grote vlakken in masker m: elke pixel krijgt de meest voorkomende tint van zijn omgeving, zodat schaduwranden glad lopen"""
    for _ in range(keer):
        tn = np.unique(t[m]); tel = []
        for q in tn: h = ((t == q) & m).astype(int); tel.append(sum(np.roll(h, (dy, dx), (0, 1)) for dy in range(-r_, r_ + 1) for dx in range(-r_, r_ + 1) if dx * dx + dy * dy <= r_ * r_ + 1))
        t[m] = tn[np.argmax(tel, 0)][m]
    return t


def gym_grass_2():
    N = 6; uit = []; lel = None
    for t in (0, 1):
        s_, info, D, q = grass3(t); im = s_.img; idn = info['idn']; p = info['p']; X = q['X']; mu, bu, wa, gr, k_, pi_ = (q[a] for a in ('mu', 'bu', 'wa', 'gr', 'k_', 'pi_'))
        if t == 0: s = s_
        m = (idn == q['iw']) & (im != k_); rustig(im, m); b = bundel2(X, yy, (18, 50), (22, 116))
        if t: b = np.maximum(b, bundel2(X, yy, (194, 222), (124, 192), 84))
        muur = np.isin(idn, q['licht']) & (im != k_) & (yy < 50)
        sm = muur & (X > 79) & (X < 79 + 25 + 9 + 11 * np.clip((yy - 26) / 22, 0, 1) ** 2) & (yy > 9); im[sm] = np.minimum(im[sm] + 1, mu + 3)                                       # schaduw van de stam: een strook die de stam volgt en bij de wortels uitwaaiert
        c_ = grond(79, 60); sv = (idn == 0) & (im != k_) & (((p[0] - c_[0] - 2.2) / 4.6) ** 2 + ((p[2] - c_[2] - .8) / 3.4) ** 2 < 1) & (p[0] > c_[0] - 1); im[sv] = mu + 3
        for m_, k in ((muur & (b > .30) & (X < 230), bu + 2), (muur & (b > .75), bu + 1)): im[m_] = k                 # een doorlopende bundel op de wand met een halfschaduw
        naadl = muur & (b > .30) & op(im == k_, 0, 1); im[naadl & (b > .75)] = bu + 2                               # onder elke richel en voeg blijft een schaduwlijn
        # lichtplas op de vloer: het dakraam geprojecteerd, met een halfschaduw en de roeden ertussen
        fx, fz = p[0] + .42 * (p[2] - 38.) + 2.6, p[2] - 38.6; r_ = np.maximum(np.abs(fx) / 5.0, np.abs(fz) / 4.6); r_ = np.maximum(r_, np.hypot(fx / 5.0, fz / 4.6) * .86); vl_ = (idn == 0) & (im != k_) & (im != mu + 3); im[vl_ & (r_ < 1)] = bu + 1; im[vl_ & (r_ < .84)] = bu
        uit.append(im)
    # ---- podiums: een reuzenwaterlelie met een opstaande rand
    def lel_(s, f, X, Y, pt):
        s.img[f < 1] = gr + 1; s.img[(f < 1) & (f > .93)] = gr; b_ = f < .88; s.img[b_ & op(~b_, 0, 1)] = gr + 3; s.img[b_ & op(~b_, 0, 2) & ~op(~b_, 0, 1)] = gr + 2
        u_, v_ = X, Y; hk = np.arctan2(v_, u_); ink = -2.0                                       # inkeping achteraan: de vloer is erdoor te zien
        for i in range(10):                                                         # nerven: doorlopende bogen vanuit het hart, die zich vertakken
            a = ink + (i + .5) * 2 * np.pi / 10; bo = .20 * (1 if i < 5 else -1); pt_ = lambda k, d=0.: (pt[0] + np.cos(a + bo * k * k + d) * k * pt[2], pt[1] + np.sin(a + bo * k * k + d) * k * pt[3])
            s.img[lijn([pt_(k) for k in np.linspace(.05, .80, 24)]) & (f < .72)] = gr + 2
            if np.sin(a + bo * .5) > .55:
                for e in (-1, 1): s.img[lijn([pt_(k, e * .20 * ((k - .50) / .34) ** .8) for k in np.linspace(.50, .84, 14)]) & (f < .74)] = gr + 2
        d_ = np.abs((hk - ink + np.pi) % (2 * np.pi) - np.pi); r_ = np.sqrt(f); w = .045 + .07 * r_; ks = (d_ < w) & (r_ > .16) & (f < 1); rd = (d_ < w + .05) & ~ks & (f < 1) & (r_ > .13); s.img[rd] = gr; s.img[ks] = mu + 3
    wat = info['idn'] == 1; ach = np.zeros((H, W), bool)
    iz = next(i for i, d in enumerate(D) if d.mat.k == k_ and d.mat.n == 1); ach = info['idn'] == iz; dd, tk, weg = q['langs'](p); lat = tk * dd; X = q['X']; bl = {0: [], 1: []}
    for t in (0, 1):
        s.img = uit[t]
        for pt in (FOE, ME):
            zij = podium3(s, pt, (lambda s, f, X_, Y_, pt=pt: lel_(s, f, X_, Y_, pt)), [gr, gr + 1, gr + 2, gr + 3, gr + 3], mu + 3, 3, 7)
            X_ = dx_(pt[0]) / pt[2]; zo = zij & (op(~zij & (schijf(pt) >= 1), 0, -1) | op(~zij & (schijf(pt) >= 1), 0, -2)); s.img[zo] = np.where(X_ < .35, pi_, pi_ + 1)[zo]      # de roze onderkant van het blad
        for f in range(N):
            im = uit[t].copy(); im[wat] = wa + 2; im[wat & (dd > 1.45)] = wa + 3; im[wat & (tk < 0) & (dd > 1.0)] = wa + 3                    # diepte langs de oever
            for i, (l0, br, fs, ln) in enumerate(((-.85, .16, .0, .34), (-.30, .13, .55, .24), (.25, .17, .25, .40), (.85, .14, .75, .28))):                # golflijnen die met de stroom mee schuiven
                u = (weg / 5.2 - f / N + fs) % 1; m = wat & (np.abs(lat - l0 - .14 * np.sin(weg * 1.1 + i)) < br) & (u < ln); im[m] = wa + 1; im[m & (u > ln - .07)] = wa
            # waterval: banen met een vaste tint en lange glanzen die twee pixels per beeld zakken
            im[ach] = k_; xs = np.nonzero(ach.any(0))[0]; x0, x1 = xs.min(), xs.max(); banen = [3, 2, 2, 1, 2, 2, 3, 2, 1, 1, 2, 2, 3, 2, 2, 1, 2, 3, 3, 3]; dl = [0, 0, 0, 5, 5, 5, 9, 9, 2, 2, 2, 7, 7, 7, 4, 4, 4, 10, 10, 10]
            for j, x in enumerate(range(x0 + 1, x1)):
                k = min(j, 19); kol = ach[:, x]; y_ = np.nonzero(kol)[0]; rand_ = min(j, x1 - 1 - x)
                for y in y_[y_ >= y_.min() + (3 if rand_ > 1 else 4)]: h = (y - 2 * f - dl[k] + (0, 2, 1)[j % 3]) % 12; tn = banen[k]; tn = max(tn - 1, 0) if h < 5 and tn < 3 else tn; im[y, x] = wa + (3 if rand_ == 0 else tn)
                y0 = y_.min() + (3 if rand_ > 1 else 4); im[y0, x] = wa + 1 if rand_ else wa + 3
            onder_r = int(np.nonzero(ach.any(1))[0].max()); mid = (x0 + x1) / 2
            for i in range(5):                                                      # schuim dat opbolt aan de voet
                a = mid - 7 + i * 3.5; h = 2.3 + .7 * np.sin(2 * np.pi * (f / N + i * .37)); e = (((X - a) / 2.9) ** 2 + ((yy - onder_r - .5) / h) ** 2 < 1) & (wat | ach); im[e] = wa + 1; im[e & (((X - a + .6) / 2.2) ** 2 + ((yy - onder_r + .4) / (h * .7)) ** 2 < 1)] = wa
            bl[t].append(im)
    bl[2] = bl[0]; s.img = bl[0][0].copy(); s.anders = {1: bl[1][0].copy()}; s.film((0, 24, 40, 48), bl, 9)
    s.banden = [(0, 0, 0)]; s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3); return s


SCENES = [gym_ground, gym_fire, gym_bug, gym_grass, gym_ground_2, gym_fire_2, gym_bug_2, gym_grass_2]
