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


SCENES = [gym_ground, gym_fire, gym_bug, gym_grass]
