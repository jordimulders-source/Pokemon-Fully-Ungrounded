"""Finale van Ignacio (Fire): drie ontwerpen voor de Arcanine-koppen die links en rechts aan de rand van het scherm hangen. Alleen een keuzevel; finale_fire.py blijft zoals het is.
Gebruik: python3 finale_fire_koppen.py = vel_finale_fire_koppen.png"""
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import gym as G, finale_fire as F
from gym import W, H, KX, xx, yy, glad

S = 6                                                                             # zo veel fijner wordt een kop uitgerekend; daarna een meetpunt per pixel


class Kop:
    """beeld uit bolle vormen die over elkaar liggen. Elke vorm krijgt vlakke tinten van licht (boven, naar het midden van het scherm) naar donker; alleen aan de schaduwkant een groef"""
    def __init__(s, b, h, k=1., dx=0, dy=0, licht=(-.55, -.62, .56)): s.b, s.h, s.k, s.dx, s.dy = b, h, k, dx, dy; s.q = np.full((h, b), -1); l = np.array(licht); s.l = l / np.linalg.norm(l); s.y, s.x = np.mgrid[0:h, 0:b]
    def masker(s, p, rond=True):
        p = [(x * s.k + s.dx, y * s.k + s.dy) for x, y in p]; p = glad(list(p) + [p[0]], 8) if rond else p; im = Image.new('1', (s.b * S, s.h * S)); ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in p], 1); return np.array(im)
    def vorm(s, p, c, bol=5., rond=True, grens=(.80, .60, .38, .18), groef=None, dieper=0., over=None):
        """c = tinten van licht naar donker; bol = hoe ver de ronding naar binnen loopt (pixels); dieper = donkerder"""
        M = p if isinstance(p, np.ndarray) else s.masker(p, rond); d = np.zeros(M.shape); e = M.copy(); R = int(bol * S)
        for i in range(R):
            if not e.any(): break
            d += e; e = e & np.roll(e, 1, 0) & np.roll(e, -1, 0); e = e & np.roll(e, 1, 1) & np.roll(e, -1, 1) if i % 3 else e
        z = np.sqrt(np.clip(1 - (1 - d / R) ** 2, 0, 1)) * R * .62
        for _ in range(3):
            for a in (0, 1): z = sum(np.roll(z, j, a) for j in range(-S // 2, S // 2 + 1)) / (S // 2 * 2 + 1)
        gy, gx = np.gradient(z); n = np.sqrt(gx ** 2 + gy ** 2 + 1); li = (-gx * s.l[0] - gy * s.l[1] + s.l[2]) / n * .5 + .42 - dieper; li = li[S // 2::S, S // 2::S]; m = M[S // 2::S, S // 2::S]
        if over is not None: m = m & over
        t = sum((li < g).astype(int) for g in grens[:len(c) - 1]); r_ = (s.op(m, 1, 0) | s.op(m, 0, 1) | s.op(m, 1, 1)) & ~m & (s.q >= 0); s.q[r_] = c[-1] if groef is None else groef; s.q[m] = np.array(c)[t][m]; s.net(m); return m
    def op(s, m, dx, dy): r = np.zeros_like(m); r[max(dy, 0):s.h + min(dy, 0), max(dx, 0):s.b + min(dx, 0)] = m[max(-dy, 0):s.h + min(-dy, 0), max(-dx, 0):s.b + min(-dx, 0)]; return r
    def net(s, m):
        """losse pixels binnen een vorm gaan op in hun omgeving"""
        for _ in range(2):
            q = s.q.copy()
            for y, x in zip(*np.nonzero(m)):
                b = [q[y + j, x + i] for j, i in ((0, 1), (0, -1), (1, 0), (-1, 0)) if 0 <= y + j < s.h and 0 <= x + i < s.b]
                if sum(v == q[y, x] for v in b) == 0: s.q[y, x] = max(set(b), key=b.count)
    def verf(s, p, c, rond=False, op_=None): m = s.masker(p, rond)[S // 2::S, S // 2::S]; m &= s.q >= 0; m = m if op_ is None else m & op_; s.q[m] = c; return m
    def lok(s, a, t, b, c, bocht=0., **k):
        """haarlok: van voet a-b naar punt t, gebogen als een vlam"""
        a, t, b = map(np.array, (a, t, b)); v = t - (a + b) / 2; n = np.array([-v[1], v[0]]) * bocht; u = np.linspace(0, 1, 9)[:, None]; A = (1 - u) ** 2 * a + 2 * u * (1 - u) * ((a * .62 + t * .38) + n + (a - b) * .16) + u ** 2 * t; B = (1 - u) ** 2 * b + 2 * u * (1 - u) * ((b * .62 + t * .38) + n + (b - a) * .16) + u ** 2 * t
        return s.vorm([tuple(p) for p in A] + [tuple(p) for p in B[::-1]], c, rond=False, **k)
    def rand(s, k_): v = s.q >= 0; b = np.pad(v, 1); s.q[v & ~(b[:-2, 1:-1] & b[2:, 1:-1] & b[1:-1, :-2] & b[1:-1, 2:])] = k_


# vaste plekken in een kop: 0 omtrek, 1-5 vacht licht-donker, 6-8 rood masker/oren licht-donker, 9 streep, 10 oogwit, 11 pupil, 12 keel, 13 tong, 14 tand, 15-18 plaat licht-donker
V = [1, 2, 3, 4, 5]; R_ = [6, 7, 8]; P_ = [15, 16, 17, 18]


def kop_a():
    """A: driekwart, precies de stand van de sprite, als bronzen kop"""
    s = Kop(56, 60, 1.42, 2, 5)
    # manen: een volle kraag met korte punten, daarop twee lagen lokken
    s.vorm([(22, 6), (28, 6.5), (26.5, 9), (31.5, 11.5), (29.5, 14), (34.5, 18), (31.5, 19.5), (36, 24.5), (32, 25.5), (33.5, 31), (29, 31), (28, 36), (24, 34.5), (19, 39), (16.5, 35.5), (11, 38), (10.5, 33), (6.5, 33), (8, 26), (18, 14)], V[1:], 9, rond=False)
    s.lok((22, 27), (30, 33), (17, 31), V[1:], .05, bol=4); s.lok((23, 19), (33.5, 26), (21, 27), V[1:], .10, bol=5); s.lok((24, 12), (31.5, 18), (23, 21), V[1:], .08, bol=5); s.lok((9, 30), (13, 38), (18, 30), V, .05, bol=5); s.lok((16, 28), (23, 35), (23, 25), V, .05, bol=5)
    s.vorm([(-.5, 10), (3, 9), (7, 12), (6, 18), (2, 15.5)], R_, 2.5)
    # onderkaak, keel, tanden
    s.vorm([(4.5, 28), (9, 29.8), (14, 28.5), (17.5, 24.5), (20.5, 26.5), (18, 32), (11.5, 34), (6, 33)], V, 3.5); s.verf([(3, 24), (18, 23.5), (16, 28.4), (9.5, 30.2), (5, 29)], 12); s.verf([(7.4, 28.8), (10, 27.3), (14, 27), (14.6, 28.2), (9.5, 30)], 13)
    # brede, korte snuit
    s.vorm([(.2, 21), (1.6, 17.6), (6, 15.6), (12, 16), (17, 19), (20.5, 22.5), (18, 25.6), (11, 26), (4, 26.2), (.8, 24.6)], V, 5, groef=12)
    for a in ([(2.6, 25.6), (5.6, 25.8), (4.2, 29.6)], [(12.6, 25.2), (15.2, 24.8), (13.9, 28)], [(6.6, 30.6), (9.2, 30.6), (7.8, 27.2)], [(12.6, 30), (14.6, 29), (13.4, 27)]): s.verf(a, 14)
    s.verf([(.4, 18.6), (1.6, 17), (5.6, 16.6), (6, 18.6), (4, 20.6), (1.2, 21)], 9); s.verf([(2, 17.4), (4.2, 17.2), (4.2, 18), (2, 18.2)], 4)
    # rood masker, oog
    s.verf([(7.6, 19.6), (11, 16), (17, 14), (24, 14), (25, 17), (20, 19.4), (13, 20.8)], 7); s.verf([(9.4, 20.2), (13, 20.9), (20, 19.5), (24.6, 17.2), (24, 16.6), (18, 18.6), (12, 19.8)], 8)
    s.verf([(10.2, 18.8), (15.4, 15.8), (15.2, 18.6), (12.4, 19.6)], 10); s.verf([(11, 17.6), (13.2, 16.4), (13, 19.4), (11.4, 19.4)], 11)
    # oor, schuin naar achteren, met lichte binnenkant
    s.vorm([(17, 16.4), (17.5, 11), (21.5, 7.6), (27.4, 6.4), (27, 12), (25, 16.4), (21, 18.4)], R_, 3); s.verf([(20, 15.4), (20.8, 11.8), (25, 9.2), (24.6, 13.2), (22, 16)], 2)
    # kuif: een volle bos die over het voorhoofd en de wenkbrauw valt
    s.vorm([(3.6, 14.5), (2.2, 10), (4.6, 10.5), (4, 5.4), (7.4, 7.6), (8, 2.6), (11, 4.6), (13.8, -1.4), (15.6, 2.2), (20, .6), (19.6, 3.8), (24, 4.4), (21.4, 7.4), (22, 10.5), (18, 12.6), (14, 14), (9.6, 18.4), (9, 15), (5.6, 18)], V, 6, rond=False)
    s.lok((12, 9), (9.4, 18), (17, 11), V, -.05, bol=4); s.lok((5, 9), (6, 17.4), (11, 9), V, .0, bol=4); s.lok((9, 9), (13.6, -1), (16, 9), V, .04, bol=4); s.rand(0); return s.q


def toon(q, kl, z):
    a = np.array(kl + [(60, 26, 40)], np.uint8)[q]; return Image.fromarray(a).resize((q.shape[1] * z, q.shape[0] * z), 0)


BRONS = [(38, 14, 32), (255, 240, 178), (248, 202, 114), (216, 148, 76), (158, 90, 56), (100, 46, 46), (226, 104, 62), (170, 56, 50), (108, 28, 44), (52, 18, 34), (255, 246, 214), (38, 14, 32), (70, 14, 34), (190, 60, 56), (255, 246, 214)] + [(206, 118, 72), (160, 78, 56), (112, 48, 48), (72, 28, 42)]
if __name__ == '__main__': pass
