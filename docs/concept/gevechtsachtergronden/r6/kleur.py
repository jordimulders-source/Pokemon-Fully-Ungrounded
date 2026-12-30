"""Ronde 6, Painted Mountains versie 3: alles in een hand getekend (Jordi over versie 2: "berg in het midden is een vlek geworden, stenen zijn
niet mooi, sowieso is deze hele achtergrond inconsistent, te vlekkerig"). Bergen bestaan uit gezette graten en geulen: links van een graat zon,
rechts schaduw; de aardlagen lopen door en knikken op elke graat. Gebruik: python3 bouw.py kleur kleurenberg_3"""
import numpy as np
from gevechtsachtergronden import Scene, platform, heel, wn, clean, L, W, H, HOR, FOE, ME, xx, yy
from droog import boog, vlak, lijn, dx_, hemel, lijf, WEG


VERTEL = False


def kam(pts):
    """hoogte van een kam per x: rechte stukken met harde knikken, zoals rots"""
    p = sorted(pts); return np.interp(np.arange(W), [q[0] for q in p], [q[1] for q in p])


def graten(lijnen):
    """lijnen = [(soort, [(x, y) ...])] van links naar rechts, soort 'g' graat of 'd' geul. Geeft per pixel: zon (links van een graat),
    hoogte op de rib (0 geul .. 1 graat) en de afstand in pixels tot de dichtstbijzijnde graat (min = links ervan)"""
    xs = np.array([np.interp(np.arange(H), [y for _, y in p], [x for x, _ in p]) for _, p in lijnen])               # lijn x beeldlijn
    zon = np.zeros((H, W), bool); hoog = np.zeros((H, W)); af = np.full((H, W), 99.)
    for (a, _), (b, _), x0, x1 in zip(lijnen, lijnen[1:], xs, xs[1:]):
        m = (xx >= x0[:, None]) & (xx < x1[:, None]); f = (xx - x0[:, None]) / np.maximum(x1 - x0, 1)[:, None]
        zon[m] = b == 'g'; hoog[m] = (f if b == 'g' else 1 - f)[m]
    for (a, _), x0 in zip(lijnen, xs):
        if a == 'g': d = xx - np.round(x0)[:, None]; af = np.where(np.abs(d) < np.abs(af), d, af)
    return zon, hoog, af


def boompje(s, x, voet, h, c, st, sch, seed):
    """stam met takken en een kroon van duidelijke bladtrossen, licht linksboven"""
    r = np.random.default_rng(seed); k = h * .36
    q = ((dx_(x + h * .30) / (h * .46)) ** 2 + ((yy - voet) / (h * .085 + .6)) ** 2) < 1; s.img[q & (s.img == L)] = sch
    for pts, d in (([(x, voet), (x - .4, voet - h * .3), (x + .4, voet - h * .6)], (h * .075 + .5, h * .055 + .4, h * .05 + .3)), ([(x, voet - h * .34), (x + h * .16, voet - h * .52)], (h * .04 + .3,) * 2)):
        m, u, _ = lijf(pts, d); m &= yy <= voet; s.img[m] = np.where(u < -.1, st, st + 1)[m]
    for a, b, q in ((-.62, .10, .56), (.62, .14, .54), (0, .22, .60), (-.34, -.30, .56), (.38, -.24, .54), (.02, -.62, .50), (-.06, -.06, .60)):
        cx, cy, rr = x + a * k * 1.25, voet - h * .66 + b * k, q * k
        e = np.hypot(dx_(cx), (yy - cy) * 1.12) / rr; m = e < 1 + .10 * np.sin(np.arctan2(yy - cy, dx_(cx)) * 5 + seed + a * 9)
        l_ = (dx_(cx) * -.62 - (yy - cy) * .78) / rr
        s.img[m] = (c + np.where(l_ > .42, 0, np.where(l_ > -.12, 1, np.where(l_ > -.62, 2, 3))))[m]


def polletje(s, x, y, c):
    for a, b, k in ((-3, -2, 0), (-2, -1, 0), (-1, -4, 0), (-1, -3, 1), (-1, -2, 1), (0, -2, 1), (0, -1, 1), (1, -5, 1), (1, -4, 1), (1, -3, 2), (1, -2, 2), (3, -3, 2), (2, -2, 2), (2, -1, 2), (-1, -1, 1), (1, -1, 2), (-2, 0, 2), (-1, 0, 2), (0, 0, 2), (1, 0, 2), (2, 0, 3), (3, 0, 3)):
        s.img[y + b, (x + a) % W] = c + k


KAM = [(0, 12), (8, 8), (17, 5), (24, 8), (31, 9), (38, 14), (46, 17), (52, 23), (60, 26), (66, 31), (74, 34), (80, 40), (88, 43), (95, 49), (106, 55), (118, 55), (127, 49), (133, 47), (140, 40), (148, 37), (154, 30), (162, 27), (168, 20), (177, 17), (184, 10), (194, 8), (202, 3), (212, 5), (220, 9), (232, 10), (240, 14), (249, 15), (255, 12)]
GRATEN = [('g', [(-10, 0), (-8, 56)]), ('d', [(4, 8), (0, 24), (3, 40), (0, 56)]), ('g', [(17, 5), (14, 16), (19, 28), (15, 40), (18, 56)]), ('d', [(24, 8), (28, 22), (27, 36), (32, 56)]), ('g', [(38, 13), (42, 24), (40, 34), (47, 45), (47, 56)]),
          ('d', [(46, 16), (54, 30), (55, 42), (62, 56)]), ('g', [(60, 26), (65, 36), (64, 44), (72, 56)]), ('d', [(66, 30), (76, 42), (82, 56)]), ('g', [(80, 39), (86, 47), (91, 56)]), ('d', [(110, 50), (112, 56)]),
          ('g', [(140, 39), (136, 47), (135, 56)]), ('d', [(147, 36), (144, 46), (145, 56)]), ('g', [(168, 19), (163, 30), (166, 40), (160, 56)]), ('d', [(177, 16), (174, 30), (176, 42), (171, 56)]),
          ('g', [(202, 3), (198, 14), (202, 26), (196, 40), (198, 56)]), ('d', [(212, 5), (209, 20), (212, 36), (209, 56)]), ('g', [(232, 10), (229, 22), (233, 34), (229, 56)]), ('d', [(242, 14), (240, 30), (243, 56)]), ('g', [(247, 14), (248, 56)]), ('d', [(260, 8), (256, 24), (259, 40), (256, 56)])]


def witte_berg(s, k3):
    # witte berg: sneeuw en rots met dezelfde trap
    sn = k3([(255, 255, 255), (222, 236, 246), (160, 188, 220), (118, 146, 192)], [(255, 238, 208), (250, 200, 178), (190, 128, 162), (138, 86, 142)], [(206, 216, 246), (160, 176, 222), (92, 110, 168), (62, 78, 138)])
    rt = k3([(176, 160, 172), (130, 114, 142), (88, 76, 112)], [(212, 132, 128), (150, 84, 114), (94, 48, 92)], [(104, 104, 154), (74, 74, 126), (44, 44, 94)])
    gl = k3([(255, 255, 255), (240, 248, 252), (226, 240, 250)], [(255, 244, 222), (255, 228, 200), (252, 210, 186)], [(222, 230, 252), (202, 212, 244), (182, 194, 234)]); s.kring(gl, 3, 36)
    k = kam([(0, 60), (87, 60), (88, 41), (91, 38), (94, 33), (98, 30), (103, 20), (107, 16), (111, 8), (113, 6), (116, 9), (120, 17), (125, 21), (129, 30), (133, 37), (135, 43), (136, 60), (255, 60)])
    voet = np.round(53.5 + 1.6 * np.sin(np.arange(W) * 2 * np.pi / 64 + 1) + 1.1 * np.sin(np.arange(W) * 2 * np.pi / 25.6))
    m = (yy >= np.round(k)) & (yy < voet)
    zon, hoog, af = graten([('d', [(72, 6), (72, 56)]), ('g', [(98, 28), (96, 36), (88, 44), (86, 56)]), ('d', [(103, 20), (103, 30), (99, 40), (100, 56)]), ('g', [(113, 6), (110, 14), (113, 22), (108, 32), (111, 42), (107, 56)]),
                            ('d', [(114, 6), (119, 18), (120, 30), (122, 44), (121, 56)]), ('g', [(121, 18), (126, 28), (125, 36), (131, 44), (132, 56)]), ('d', [(170, 6), (170, 56)])])
    s.img[m] = np.where(zon, sn, sn + 2)[m]
    s.img[m & zon & (hoog < .38)] = sn + 1; s.img[m & ~zon & (af >= 0) & (af < 3)] = sn + 3
    # rots onder de sneeuwgrens: scherpe tongen sneeuw blijven op de graten liggen
    tand = np.abs((xx / 9.) % 1 - .5) * 2; tand2 = np.abs((xx / 14. + .3) % 1 - .5) * 2
    gr = 33 + 9 * tand + 5 * tand2 + 7 * hoog + np.where(zon, 2, -3); rots = m & (yy > gr) & (af != 0)
    s.img[rots] = np.where(zon, rt, rt + 1)[rots]; s.img[rots & zon & (hoog < .4)] = rt + 1; s.img[rots & ~zon & (af < 4) & (af > 0)] = rt + 2
    s.img[m & ~rots & np.roll(rots, -1, 0) & zon] = sn + 1
    lg = m & (af == 0) & ~rots; s.img[lg] = (gl + yy // 4 % 3)[lg]
    s.img[m & ~np.roll(m, 1, 0) & (xx < 113)] = sn; s.img[m & ~np.roll(m, -1, 1)] = sn + 3
    return sn, rt, gl, voet


def steen(s, x, y, w_, h, sd, ro, sch):
    """hoekig blok: bovenvlak in de zon, voorvlak half, zijvlak in de schaduw, donkere rand"""
    q = ((dx_(x + w_ * .5) / (w_ * 1.15)) ** 2 + ((yy - y) / (h * .16 + .8)) ** 2) < 1; s.img[q & (s.img == L)] = sch
    a, top_, zij, barst = (
        ([(-1, -.02), (-.94, -.34), (-.62, -.56), (-.42, -.96), (.02, -1), (.40, -.68), (.72, -.52), (1, -.10), (.86, .05), (.2, .10), (-.5, .06)], [(-.62, -.56), (-.42, -.96), (.02, -1), (.40, -.68), (.02, -.50), (-.36, -.46)],
         [(.40, -.68), (.72, -.52), (1, -.10), (.86, .05), (.2, .10), (.02, -.50)], [(-.36, -.46), (-.52, -.2), (-.44, .06)]),
        ([(-1, 0), (-.82, -.42), (-.30, -.70), (.12, -1), (.46, -.86), (.70, -.38), (1, -.06), (.7, .06), (-.3, .08)], [(-.82, -.42), (-.30, -.70), (.12, -1), (.46, -.86), (.20, -.52), (-.34, -.34)],
         [(.46, -.86), (.70, -.38), (1, -.06), (.7, .06), (.06, .07), (.20, -.52)], [(-.34, -.34), (-.26, -.1), (-.4, .06)]))[sd % 2]
    p = lambda z: [(x + u * w_, y + v_ * h) for u, v_ in z]; mm = vlak(p(a)); s.img[mm] = ro + 1; s.img[vlak(p(zij)) & mm] = ro + 2; s.img[vlak(p(top_)) & mm] = ro
    if h > 6: s.img[lijn(p(barst)) & mm] = ro + 2; s.img[lijn(p([(.55, -.36), (.46, -.12), (.6, .04)])) & mm] = ro + 3
    rechts = dx_(x) > w_ * .1; e = mm & (~np.roll(mm, -1, 1) & rechts | ~np.roll(mm, -1, 0)); s.img[e] = np.where(rechts, ro + 4, ro + 3)[e]; s.img[mm & ~e & ~np.roll(mm, 1, 1) & (yy > y - h * .5)] = ro + 2


def kleurenberg_3():
    s = Scene('kleurenberg_3'); s.zacht = True; s.schaduw = [(178, 126, 88), (150, 74, 84), (44, 42, 88)]
    s.helling = [(0, (84, 176, 200), (78, 50, 124), (8, 12, 46)), (24, (156, 212, 212), (214, 98, 124), (24, 38, 90)), (47, (238, 240, 206), (255, 204, 134), (78, 92, 146)),
                 (50, (240, 206, 146), (250, 178, 116), (102, 98, 142)), (74, (230, 188, 126), (234, 146, 104), (84, 82, 130)), (111, (208, 156, 100), (194, 104, 88), (58, 58, 106))]
    s.img[:] = L
    k3 = lambda *t: s.k(*[list(q) for q in t])
    # vier aardlagen, elk zon / half / schaduw, en een gedeelde donkere lijn
    kl = k3([(246, 138, 146), (214, 98, 118), (160, 62, 92), (255, 236, 194), (238, 204, 158), (188, 144, 124), (250, 194, 96), (222, 154, 72), (164, 102, 66), (126, 200, 166), (84, 162, 142), (50, 110, 112), (98, 42, 72)],
            [(255, 134, 112), (222, 84, 100), (148, 46, 88), (255, 220, 154), (246, 176, 126), (176, 104, 112), (255, 176, 84), (232, 126, 70), (156, 70, 72), (176, 164, 128), (134, 124, 120), (86, 74, 102), (78, 26, 70)],
            [(140, 100, 156), (106, 74, 134), (68, 46, 100), (178, 176, 208), (144, 142, 182), (90, 88, 136), (140, 122, 142), (108, 94, 124), (68, 60, 98), (86, 134, 160), (60, 104, 138), (38, 68, 106), (26, 20, 60)])
    don = kl + 12
    sn, rt, gl, voet = witte_berg(s, k3)
    # tegels die ook aan een geschilderde berg raken: minder tinten, anders past het palet niet
    h_ = (xx >= 88) & (xx < 96) & (yy >= 40); s.img[h_ & (s.img == rt + 2)] = rt + 1; s.img[h_ & (s.img >= gl) & (s.img < gl + 3)] = sn
    h_ = (xx >= 120) & (yy >= 48); s.img[h_ & (s.img == sn + 1)] = sn; s.img[h_ & np.isin(s.img, (rt, rt + 2))] = rt + 1
    # geschilderde bergen
    k = kam(KAM)
    m = (yy >= np.round(k)) & (yy < voet)
    zon, hoog, af = graten(GRATEN)
    X = np.abs(dx_(248)); v = yy - .62 * X - 5.5 * hoog + 2.2 * (wn(H, W, 25.6, 5) - .5) + 200
    dikte = [(0, 8), (3, 3), (6, 6), (9, 7), (3, 3), (0, 5), (6, 8), (3, 2.6), (9, 6)]; tot = sum(d for _, d in dikte)
    gz = np.cumsum([0] + [d for _, d in dikte]); w = v % tot; i = np.clip(np.searchsorted(gz, w, 'right') - 1, 0, len(dikte) - 1); laag = np.array([c for c, _ in dikte])[i]
    ky = np.round(k).astype(int); onder_ = i[np.minimum(ky + 6, H - 1), np.arange(W)][None].repeat(H, 0); j_ = i.copy()
    for q in range(len(dikte)): los = (j_ == q) & m & ~heel((j_ == q) & m, 16) & (yy < ky + 6); i = np.where(los, onder_, i)
    laag = np.array([c for c, _ in dikte])[i]          # geen snippers van een laag op de kam
    t = np.where(zon, np.where(hoog < .30, 1, 0), 2); t = np.where(~zon & (hoog < .22), 1, t)
    s.img[m] = (kl + laag + t)[m]
    onderrand = m & (i != np.roll(i, -1, 0)) & (laag != 3) & (yy > ky + 3); s.img[onderrand] = (kl + laag + np.minimum(t + 1, 2))[onderrand]
    s.img[heel(m & (yy > ky) & (yy < ky + 3) & (laag >= 9), 1) & (np.roll(laag, -3, 0) != laag)] = kl + 3          # dunne randjes groen onder de kamlijn
    s.img[m & ~zon & (af == 1)] = don                                       # diepste schaduw vlak achter de graat
    s.img[m & ~np.roll(m, 1, 0)] = np.where(zon, kl + 3, kl + 4)[m & ~np.roll(m, 1, 0)]
    on = (yy == voet) & np.roll(m, 1, 0); s.img[on] = don
    # stenen, bomen, pollen
    ro = k3([(250, 196, 166), (222, 142, 124), (178, 96, 98), (126, 60, 78), (84, 38, 62)], [(255, 176, 126), (230, 116, 100), (170, 68, 88), (112, 40, 76), (68, 22, 62)], [(146, 132, 176), (112, 96, 150), (78, 64, 122), (50, 40, 94), (28, 22, 64)])
    sch = k3([(184, 134, 92)], [(162, 82, 82)], [(48, 48, 96)])
    gn = k3([(190, 214, 100), (122, 172, 82), (70, 122, 74), (36, 78, 66)], [(244, 178, 96), (176, 128, 82), (110, 86, 80), (62, 46, 72)], [(116, 156, 156), (76, 116, 134), (48, 80, 112), (24, 44, 82)])
    for q in ((41, 95, 5, 5, 1), (29, 94, 10, 12, 0), (127, 99, 5, 5, 1), (114, 97, 11, 12, 1), (203, 100, 10, 11, 0), (52, 74, 5, 5, 0)): steen(s, *q, ro, sch)
    for q in ((15, 86, 28, 1), (40, 73, 16, 2), (101, 77, 19, 3), (232, 107, 27, 4)): boompje(s, *q[:3], gn, ro + 2, sch, q[3])
    for q in ((68, 86), (86, 98), (152, 100), (180, 96), (222, 93), (4, 100), (74, 65)): polletje(s, *q, gn)
    for p_, sd in ((FOE, 9), (ME, 12)): platform(s, p_, (kl + 3, kl + 4, ro + 2, ro + 3), sd)
    zon_ = len(s.kleur); hemel(s, None, (143, 27, 11), (74, 10, 6)); sr = k3([(170, 214, 212)], [(196, 126, 156)], [(255, 255, 250)])
    s.anders[1][s.anders[1] == zon_ + 1] = kl + 3                                 # gloed om de avondzon in de lichtste rotskleur
    r = np.random.default_rng(21)                                          # sterren: overdag geen, 's avonds een paar, 's nachts een hemel vol
    for u, n in ((1, 16), (2, 60)):
        b = s.anders[u]
        for _ in range(n):
            x, y = int(r.integers(1, 255)), int(r.integers(1, 30 if u == 2 else 16)); c = b[y // 8 * 8:y // 8 * 8 + 8, x // 8 * 8:x // 8 * 8 + 8]
            if np.isin(c, (L, sr)).all() or np.isin(c, (L, sr, *range(sn, sn + 4), *range(gl, gl + 3))).all() and (b[y - 1:y + 2, x - 1:x + 2] == L).all(): b[y, x] = sr
    al = np.concatenate([s.img, s.anders[1], s.anders[2]]); snr, klr = {*range(sn, sn + 4), *range(rt, rt + 3), *range(gl, gl + 3)}, {*range(kl, kl + 13)}
    A, B, C = klr, snr | {zon_, zon_ + 1, sr, kl + 3}, {*range(gn, gn + 4), *range(ro, ro + 5), sch, kl + 3, kl + 4, don}
    A = A | {zon_}; D = set(); tel = {}
    for y in range(0, len(al), 8):
        for x in range(0, W, 8):
            q = al[y:y + 8, x:x + 8]; k_ = set(np.unique(q).tolist()) - {L}
            if not any(k_ <= p for p in (A, B, C)):
                if VERTEL: print('tegel', x, y % H, y // H, sorted(k_))
                for c in k_: tel[c] = tel.get(c, 0) + int((q == c).sum())
    D = set(sorted(tel, key=lambda c: -tel[c])[:14]); s.paletten = [sorted(p) for p in (A, B, C, D)]
    if VERTEL: print({k: sorted(v) for k, v in zip('ABCD', (A, B, C, D))}, tel, dict(kl=kl, sn=sn, rt=rt, gl=gl, ro=ro, sch=sch, gn=gn, zon=zon_, sr=sr))
    s.deeltjes = WEG; s.banden = [(0, 0, 0)]
    return s



# ---------------------------------------------------------------- versie 4: aardlagen zoals op Vinicunca, voet die uitloopt, bodem met tekening
def barst(s, x, y, vorm, c, waar):
    """kort scheurtje in droge grond, plat gezien; waar = kleuren waarop het mag"""
    for pts in (([(0, 0), (4, 1), (7, 0), (11, 2)], [(7, 0), (9, -2)]), ([(0, 1), (3, 0), (8, 1)], [(3, 0), (2, -2)]), ([(0, 0), (5, -1), (9, 0), (13, -1)], [(5, -1), (7, 1), (6, 2)]), ([(0, 0), (4, -1), (6, 0)],))[vorm]:
        q = lijn([(x + a, y + b) for a, b in pts]) & np.isin(s.img, waar); s.img[q] = c


def ribbel(s, x, y, w_, c, waar):
    """zandribbel: een lichte, licht gebogen lijn van een pixel hoog"""
    for a in range(w_):
        b = y - int(round(1.4 * np.sin(np.pi * a / w_))); X = (x + a) % W
        if s.img[b, X] in waar: s.img[b, X] = c


def kiezels(s, x, y, vorm, licht_, donker, waar):
    for a, b, w_ in (((0, 0, 2), (4, 1, 3), (3, -2, 2)), ((0, 0, 3), (5, -1, 2)), ((0, 0, 2), (3, 2, 2), (7, 1, 3), (6, -1, 2)))[vorm]:
        X = (x + a + np.arange(w_)) % W
        if np.isin(s.img[y + b:y + b + 2, X], waar).all(): s.img[y + b, X] = licht_; s.img[y + b + 1, X] = donker


def droog_gras(s, x, y, vorm, l_, m_, d_):
    """drie vormen: hoge halmen, lage waaier, plat plukje"""
    rij = ((".l...l..", "..l.l..m", "l.lml.m.", ".lmlmmm.", "..mmmd..", ".dddddd."), ("l...l...l", ".l.lm..m.", "..lmlmm..", "...mmd...", "..ddddd.."), (".l..l.", "l.lm.m", ".mmmd.", ".dddd."))[vorm]
    if not (s.img[y - len(rij):y + 1, (x + np.arange(-5, 6)) % W] == L).all(): return
    for j, q in enumerate(rij):
        for i, c in enumerate(q):
            if c != '.': s.img[y - len(rij) + 1 + j, (x + i - 4) % W] = dict(l=l_, m=m_, d=d_)[c]


def kleurenberg_4():
    s = Scene('kleurenberg_4'); s.zacht = True; s.schaduw = [(178, 126, 88), (150, 74, 84), (44, 42, 88)]
    s.helling = [(0, (84, 176, 200), (78, 50, 124), (8, 12, 46)), (24, (156, 212, 212), (214, 98, 124), (24, 38, 90)), (47, (238, 240, 206), (255, 204, 134), (78, 92, 146)),
                 (50, (240, 206, 146), (250, 178, 116), (102, 98, 142)), (74, (230, 188, 126), (234, 146, 104), (84, 82, 130)), (111, (208, 156, 100), (194, 104, 88), (58, 58, 106))]
    s.img[:] = L; k3 = lambda *t: s.k(*[list(q) for q in t])
    # aardlagen, elk zon en schaduw: roestrood, roze, oker, zand, turkoisgroen; en een smalle wijnrode tussenlaag
    kl = k3([(200, 104, 78), (150, 72, 68), (226, 150, 134), (176, 106, 108), (228, 174, 102), (178, 126, 82), (248, 222, 174), (204, 164, 128), (136, 186, 160), (88, 136, 130), (146, 68, 74), (108, 48, 64)],
            [(218, 92, 70), (150, 54, 72), (248, 140, 112), (184, 88, 100), (246, 158, 86), (182, 98, 78), (255, 212, 148), (214, 138, 114), (172, 152, 126), (112, 98, 112), (148, 50, 72), (98, 32, 66)],
            [(110, 82, 134), (72, 54, 104), (134, 110, 162), (92, 76, 128), (128, 118, 146), (86, 80, 118), (166, 162, 198), (112, 108, 154), (88, 130, 158), (58, 92, 128), (78, 52, 104), (48, 32, 78)])
    RO, RZ, OK, ZA, TU, WI = range(kl, kl + 12, 2)
    pv = k3([(238, 204, 158)], [(246, 176, 126)], [(140, 138, 180)])
    sn, rt, gl, _ = witte_berg(s, k3)
    # de lagen: ongelijke dikte, een richting voor de hele berg; de reeks past precies in 256 pixels, dus ook op de naad
    dikte = [(ZA, 9), (RZ, 3), (RO, 12), (WI, 2), (RO, 4), (OK, 11), (ZA, 3), (TU, 6), (ZA, 2), (RZ, 13), (WI, 3), (OK, 7), (RO, 3), (ZA, 5), (TU, 3), (RZ, 4)]; tot = sum(d for _, d in dikte)
    k = kam(KAM); n1 = wn(H, W, 25.6, 5) - .5; n2 = wn(H, W, 5.12, 8) - .5
    # geulen: (linkerrand, breedte): smal bij de kam, breder naar beneden, met gebogen randen dwars door alle lagen heen
    graat = [([(18, 5), (21, 14), (20, 24), (25, 34), (26, 45), (32, 57)], [0, 4, 7, 9, 14, 18]), ([(45, 17), (51, 26), (55, 35), (65, 46), (72, 57)], [0, 3, 5, 6, 8]), ([(73, 34), (80, 42), (90, 50), (97, 57)], [0, 2.5, 5, 6]),
             ([(170, 19), (168, 27), (162, 36), (155, 46), (143, 57)], [0, 2, 4, 8, 13]), ([(203, 3), (202, 12), (199, 21), (191, 32), (185, 43), (173, 57)], [0, 3, 8, 11, 20, 26]), ([(235, 10), (234, 19), (229, 29), (225, 41), (214, 57)], [0, 2, 4, 9, 15])]
    # plooi: de lijnen waar de lagen knikken (los van de schaduw)
    plooi = [[(18, 5), (15, 14), (21, 23), (18, 33), (26, 43), (27, 57)], [(39, 14), (45, 23), (43, 31), (52, 41), (57, 57)], [(61, 26), (68, 35), (67, 41), (76, 49), (80, 57)], [(81, 40), (88, 47), (94, 57)],
             [(142, 39), (139, 45), (141, 57)], [(170, 19), (164, 28), (167, 35), (159, 45), (158, 57)], [(203, 3), (198, 12), (203, 21), (195, 32), (198, 42), (192, 57)], [(233, 10), (228, 20), (233, 29), (227, 40), (229, 57)]]
    knik = np.zeros((H, W)); lijnen = []
    for pts, br in graat:
        y = [b for _, b in pts]; g_, b_ = np.array(boog(pts, 12)), np.array(boog([(a, b) for a, b in zip(br, y)], 12)); gx = np.interp(np.arange(H), g_[:, 1], g_[:, 0])[:, None]; lijnen.append((gx, np.interp(np.arange(H), b_[:, 1], b_[:, 0])[:, None], y[0], y[-1]))
    for p in plooi:
        y = [b for _, b in p]; gx = np.interp(np.arange(H), y, [a for a, _ in p])[:, None]
        knik = np.maximum(knik, np.exp(-np.abs((xx - gx + W / 2) % W - W / 2) / 6) * np.clip((yy - y[0]) / 8, 0, 1))
    v = yy - tot / W * xx + 3.2 * np.sin(xx * 2 * np.pi / W * 2 + .6) - 2.6 * knik + 3 * n1 + 1.8 * n2 + 3 * tot + 20
    gz = np.cumsum([0] + [d for _, d in dikte]); w = v % tot; i = np.clip(np.searchsorted(gz, w, 'right') - 1, 0, len(dikte) - 1); laag = np.array([c for c, _ in dikte])[i]
    rafel = (wn(H, W, 10.67, 31) - .5) * 2.4                                             # de rechterrand golft rustig, los van de lagen
    schaduw = np.zeros((H, W), bool)
    for gx, br, y0, y1 in lijnen: d = (xx - np.round(gx) + W / 2) % W - W / 2; schaduw |= (d >= 0) & (d < br + rafel * np.clip(br / 6, 0, 1)) & (yy >= y0) & (yy <= y1)
    berg = (yy >= np.round(k)) & (yy < 57)
    # lage uitlopers voor de witte berg langs, in dezelfde lagen
    plat = FOE[1] - FOE[3] * np.sqrt(np.clip(1 - ((np.arange(W) - FOE[0]) / FOE[2]) ** 2, 0, 1)); voet = np.where(np.abs(np.arange(W) - FOE[0]) < FOE[2] + 2, np.minimum(57, np.floor(plat) + 2), 57).astype(int)
    hl = kam([(0, 60), (80, 60), (84, 52), (91, 48), (97, 46), (102, 45), (107, 46), (112, 47), (118, 45), (123, 45), (128, 47), (133, 47), (140, 50), (150, 60), (255, 60)]); h_ = yy >= np.round(hl); nieuw = h_ & ~berg; berg |= h_
    for x0, y0, b_ in ((98, 46, 9), (124, 45, 9)): d = xx - x0 - (yy - y0) * .4; q = nieuw & (d > 0) & (d < b_); schaduw = np.where(nieuw & (np.abs(xx - x0) < 14), q, schaduw)
    berg &= yy < np.minimum(voet, 56)[None]
    s.img[berg] = (laag + schaduw)[berg]
    br_ = np.array([d for _, d in dikte])[i]; f_ = (w - gz[i]) / br_                              # fijne laagjes binnen de brede banden
    for a in (.36, .68):
        fijn = (f_ >= a) & (np.concatenate([f_[:1], f_[:-1]]) < a) & (br_ >= 9) & berg & ~schaduw & (yy > np.round(k) + 2) & (np.sin(xx * 2 * np.pi / 42.67 + i * 1.7 + a * 9) > .35); fijn = heel(fijn, 6); s.img[fijn] = (laag + 1)[fijn]
    s.img[(yy >= 50) & (yy < voet[None]) & ~berg] = pv
    s.img[berg & ~np.roll(berg, 1, 0) & ~schaduw & (laag != WI)] = ZA
    # puinhellingen: brede, lage waaiers met holle flanken die in het zand opgaan
    vh = np.full(W, 99.); golf_ = wn(H, W, 8, 14)[7] + wn(H, W, 3.2, 15)[3] * .6
    for x0, y0, br in ((6, 50, 20), (37, 49, 22), (66, 50, 20), (92, 51, 17), (111, 51, 16), (131, 50, 14), (152, 49, 18), (182, 48, 20), (213, 48, 21), (240, 49, 20)):
        d = np.abs((np.arange(W) - x0 + W / 2) % W - W / 2); vh = np.minimum(vh, np.where(d < br, y0 + 1 + 6.5 * (np.sqrt(d * d + 9) / br) ** .8, 99))
    vh += golf_ * 1.6 - 1.2; puin_ = (yy >= np.round(vh)) & (yy < voet[None]); s.img[puin_] = pv; s.img[puin_ & ~np.roll(puin_, 1, 0) & heel(np.sin(xx * 2 * np.pi / 28.44 + 2) > -.1, 4)] = ZA
    los_ = (yy >= 54 + np.round(golf_ * 2.2 - 1)) & (voet[None] > 56) & np.isin(s.img, (pv,)); s.img[los_] = L                    # onderrand: geen rechte lijn, het zand neemt het over
    r = np.random.default_rng(3)
    for _ in range(38):                                                    # brokjes uit de lagen erboven, op de rand van het puin
        x = int(r.integers(0, W)); y = int(min(vh[x], voet[x] - 2) + r.integers(0, 3)); c = laag[max(y - 3, 0), x]
        if y + 1 < voet[x] and y < 55 and s.img[y, x] in (pv, ZA): s.img[y, [x, (x + 1) % W]] = c if c != ZA else OK; s.img[y + 1, [x, (x + 1) % W]] = (c if c != ZA else OK) + 1
    # stenen, bomen
    ro = k3([(250, 196, 166), (222, 142, 124), (178, 96, 98), (126, 60, 78), (84, 38, 62)], [(255, 176, 126), (230, 116, 100), (170, 68, 88), (112, 40, 76), (68, 22, 62)], [(146, 132, 176), (112, 96, 150), (78, 64, 122), (50, 40, 94), (28, 22, 64)])
    sch = k3([(184, 134, 92)], [(162, 82, 82)], [(48, 48, 96)])
    gn = k3([(190, 214, 100), (122, 172, 82), (70, 122, 74), (36, 78, 66)], [(244, 178, 96), (176, 128, 82), (110, 86, 80), (62, 46, 72)], [(116, 156, 156), (76, 116, 134), (48, 80, 112), (24, 44, 82)])
    gd = k3([(206, 158, 108)], [(212, 124, 96)], [(74, 72, 122)])
    for q in ((41, 95, 5, 5, 1), (29, 94, 10, 12, 0), (127, 99, 5, 5, 1), (114, 97, 11, 12, 1), (203, 100, 10, 11, 0), (52, 74, 5, 5, 0)): steen(s, *q, ro, sch)
    for q in ((15, 86, 28, 1), (40, 73, 16, 2), (101, 77, 19, 3), (232, 107, 27, 4)): boompje(s, *q[:3], gn, ro + 2, sch, q[3])
    for x, y, q in ((68, 86, 0), (152, 100, 0), (222, 93, 0), (4, 100, 0), (74, 65, 0)): polletje(s, x, y, gn)
    for x, y, q in ((86, 98, 0), (180, 95, 1), (58, 90, 2), (162, 104, 2), (250, 88, 0), (84, 82, 1), (142, 93, 2), (214, 107, 1)): droog_gras(s, x, y, q, pv, gd, sch)
    # platforms en droge bodem
    for p_, sd in ((FOE, 9), (ME, 12)): platform(s, p_, (ZA, pv, ro + 2, ro + 3), sd)
    los = [L]
    for x, y, q in ((26, 78, 1), (66, 78, 0), (84, 71, 3), (44, 82, 3), (60, 98, 1), (134, 88, 0), (170, 91, 1), (190, 105, 0), (150, 108, 3), (240, 96, 1), (4, 74, 3), (120, 82, 3), (214, 88, 3), (2, 92, 0)): barst(s, x, y, q, sch if y > 84 else gd, los)
    for x, y, q in ((56, 82, 0), (92, 88, 1), (12, 96, 2), (74, 92, 1), (160, 96, 0), (188, 92, 1), (136, 104, 2), (244, 108, 0), (62, 68, 1), (118, 65, 1), (108, 104, 1)): kiezels(s, x, y, q, pv, sch, los)
    for x, y, q in ((52, 64, 9), (78, 76, 12), (28, 72, 8), (96, 84, 11), (50, 88, 10), (144, 90, 12), (176, 101, 14), (196, 109, 10), (2, 82, 8), (232, 90, 9), (70, 95, 9)): ribbel(s, x, y, q, pv if y < 90 else gd, los)
    vl = [pv]
    for x, y, q in ((132, 65, 1), (146, 72, 0), (196, 71, 2), (208, 62, 1), (164, 58, 3), (184, 76, 3), (30, 108, 0), (72, 105, 1), (96, 110, 3)): barst(s, x, y, q, gd, vl)
    for x, y, q in ((156, 63, 11), (178, 67, 9), (216, 68, 10), (140, 61, 7), (188, 59, 9), (52, 105, 8), (84, 108, 9)): ribbel(s, x, y, q, ZA, vl)
    for x, y, q in ((222, 65, 1), (128, 70, 1), (160, 75, 1), (48, 109, 1)): kiezels(s, x, y, q, ZA, gd, vl)
    zon_ = len(s.kleur); hemel(s, None, (143, 27, 11), (74, 10, 6)); sr = k3([(170, 214, 212)], [(196, 126, 156)], [(255, 255, 250)])
    s.anders[1][s.anders[1] == zon_ + 1] = ZA; r = np.random.default_rng(21)
    for u, n in ((1, 16), (2, 60)):
        b = s.anders[u]
        for _ in range(n):
            x, y = int(r.integers(1, 255)), int(r.integers(1, 30 if u == 2 else 16)); c = b[y // 8 * 8:y // 8 * 8 + 8, x // 8 * 8:x // 8 * 8 + 8]
            if np.isin(c, (L, sr)).all() or np.isin(c, (L, sr, *range(sn, sn + 4), *range(gl, gl + 3))).all() and (b[y - 1:y + 2, x - 1:x + 2] == L).all(): b[y, x] = sr
    for b in (s.img, s.anders[1], s.anders[2]):                             # waar sneeuw en aardlagen in een tegel komen: twee tinten van de witte berg minder
        for y, x in [(y, x) for y in (40, 48) for x in range(88, 136, 8)]:
            q = b[y:y + 8, x:x + 8]
            if np.isin(q, range(kl, kl + 14)).any(): q[np.isin(q, (gl, gl + 2))] = gl + 1; q[q == rt] = rt + 1
    al = np.concatenate([s.img, s.anders[1], s.anders[2]])
    A, B, C = {*range(kl, kl + 12), pv, zon_}, {*range(sn, sn + 4), *range(rt, rt + 3), *range(gl, gl + 3), zon_, zon_ + 1, sr, ZA}, {*range(gn, gn + 4), *range(ro, ro + 5), sch, gd, ZA, pv}
    tel = {}
    for y in range(0, len(al), 8):
        for x in range(0, W, 8):
            q = al[y:y + 8, x:x + 8]; k_ = set(np.unique(q).tolist()) - {L}
            if not any(k_ <= p for p in (A, B, C)):
                if VERTEL: print('tegel', x, y % H, y // H, sorted(k_))
                for c in k_: tel[c] = tel.get(c, 0) + int((q == c).sum())
    D = set(sorted(tel, key=lambda c: -tel[c])[:14]); s.paletten = [sorted(p) for p in (A, B, C, D)]
    if VERTEL: print(sorted(D), tel, dict(RO=RO, RZ=RZ, OK=OK, ZA=ZA, TU=TU, WI=WI, pv=pv, sn=sn, rt=rt, gl=gl, ro=ro, sch=sch, gn=gn, gd=gd))
    s.deeltjes = WEG; s.banden = [(0, 0, 0)]
    return s


SCENES = [kleurenberg_3, kleurenberg_4]
