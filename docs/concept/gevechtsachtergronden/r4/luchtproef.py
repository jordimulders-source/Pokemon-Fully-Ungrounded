#!/usr/bin/env python3
"""Voorstel ronde 4 (alleen beelden, niets in de ROM): lucht van Helado Heights (gordijn) en Salterra (wolken) zonder rechte lijnen.
Past de scenes uit tools/grounded/gevechtsachtergronden.py ter plekke aan. Gebruik: python3 luchtproef.py <tijdelijke map>"""
import os, sys, inspect
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HIER, '../../../../tools/grounded'))
import numpy as np, gevechtsachtergronden as g
from PIL import Image, ImageDraw, ImageFont
g.OUT = sys.argv[1]


def gordijn(s, au):
    """noorderlicht als een golvend gordijn: gladde onderrand, bovenaan zachte ronde tongen, plooien die meebuigen; vrij van de bergtoppen"""
    x = np.arange(g.W); p = x * 2 * np.pi / g.W
    voet = 14 + 3.4 * np.sin(2 * p + .6) + 1.6 * np.sin(5 * p)
    tong = np.abs(np.sin(6 * p + 1.1 * np.sin(2 * p))) ** .6 * (.55 + .45 * np.sin(3 * p + 2) ** 2)      # ronde tongen van wisselende hoogte
    top = 4.5 + 10.5 * tong
    for X in range(g.W):
        for Y in range(0, 20):
            u = (voet[X] - Y) / top[X]                  # 0 = onderrand, 1 = top
            if not 0 <= u < 1: continue
            bocht = 2.6 * np.sin(u * 2.4 + 3 * p[X])    # de plooien buigen in plaats van recht omhoog te lopen
            s.img[Y, X] = au + int(12 + X / g.W * 24 + 2.2 * np.sin(6 * np.pi * X / g.W) + bocht * .55 - u * 1.2) % 6


def wolk(s, x, y, w, vorm, spiegel=1):
    """stapelwolk uit ronde bollen met een vlakke onderkant: wit, lichte schaduw, onderrand"""
    b = ([(-15, 1, 6, 4), (-8, -2, 7, 6), (1, -4, 8, 7), (10, -1, 7, 5), (17, 2, 6, 3.5), (5, 2, 9, 4), (-6, 2, 8, 4)],
         [(-20, 2, 6, 3), (-13, -1, 6, 5), (-6, -4, 6, 6), (2, -1, 6, 5), (9, -5, 7, 7), (17, 0, 7, 4.5), (24, 3, 5, 2.6), (0, 3, 14, 3.4), (12, 3, 9, 3.6)],
         [(-10, 2, 5, 2.6), (-3, 0, 6, 4), (5, 1, 6, 3.6), (11, 3, 5, 2)])[vorm]
    m = np.zeros((g.H, g.W), bool); li = m.copy()
    for a, c, rx, ry in b:
        a, c, ry = a * spiegel, c * .8 + .8, ry * .85
        m |= ((g.xx - x - a) / rx) ** 2 + ((g.yy - y - c) / ry) ** 2 < 1
        bol = ((g.xx - x - a) / rx) ** 2 + ((g.yy - y - c) / ry) ** 2 < 1; li = li & ~bol | bol & (((g.xx - x - a + 1.5) / rx) ** 2 + ((g.yy - y - c + 1.6) / ry) ** 2 < .8)
    m &= (g.yy <= y + 4) & (g.yy < 15); s.img[m] = w + 1; s.img[m & li] = w
    s.img[m & ~np.roll(m, -1, 0)] = w + 2


def helado():
    bron = inspect.getsource(g.helado); a = bron.index("    kr = 12 + 4 * np.sin"); b = bron.index("    ber = s.k(")
    d = dict(vars(g), gordijn=gordijn); exec(bron[:a] + "    gordijn(s, au)\n" + bron[b:], d); return d['helado']()


def salterra():
    bron = inspect.getsource(g.salterra)
    def r(a, b):
        nonlocal bron
        assert bron.count(a) == 1, a; bron = bron.replace(a, b)
    r("wolken(s, [(34, 9, 25, 8), (122, 9, 34, 8), (208, 9, 21, 7)], 0, 11, w, 5)", "[wolk(s, *q) for q in ((30, 10, w, 0), (106, 10, w, 1), (160, 10, w, 2), (214, 10, w, 1, -1))]")
    d = dict(vars(g), wolk=wolk); exec(bron, d); return d['salterra']()


def beeld(f):
    s, (img, p, w) = g.maak(f); k = np.array(s.kleur); uit = []
    for t in (0, 2):
        b = k[:, t].astype(np.uint8)[img]; m = img == g.L; b[m] = s.verloop(t).astype(np.uint8)[np.nonzero(m)[0]]; uit.append(b[:, :240])
    return np.concatenate(uit, 1)


ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
for naam, oud, nieuw in (('helado', g.helado, helado), ('salterra', g.salterra, salterra)):
    v = Image.new('RGB', (1440, 2 * 370), (24, 24, 32)); d = ImageDraw.Draw(v)
    for i, (f, t) in enumerate(((oud, 'Nu in de game'), (nieuw, 'Voorstel'))):
        d.text((8, i * 370 + 6), t, (240, 240, 240), ft); v.paste(Image.fromarray(beeld(f)).resize((1440, 336), 0), (0, i * 370 + 34))
    v.save(f'{HIER}/vel_{naam}.png')
