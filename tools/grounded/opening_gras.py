#!/usr/bin/env python3
"""Fully Ungrounded: het begin van de opening: het copyrightscherm (jaartallen t/m 2027) en het gras met het vallende blaadje.

Uitvoer: graphics/opening/grass.png + grass_map.bin (één laag, 256 breed, GRASS_H hoog), presents.png, leaf.png,
src/data/fu_opening_grass_pal.h en, met `copyright` als tweede argument, graphics/intro/copyright.png/.bin (eenmalig gedaan).
`python3.11 tools/grounded/opening_gras.py [voorbeeldmap]`"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamallpa_intro import grad, rgb15, save_sheet, REPO
from realm_intro import pack
from opening import double, grow, tiles8
OUT = os.path.join(REPO, 'graphics/opening')
W, H, TIPS = 256, 208, 48                              # de bovenste TIPS rijen zijn losse punten


def blade(img, x, base, length, lean, width, tone):
    """een halm: loopt spits toe en buigt door; links donker, rechts licht, nerf ertussen"""
    n = int(length * 1.4)
    for i in range(n):
        u = i / (n - 1)
        cx = x + lean * u ** 2.1; y = base - length * (u - .13 * u ** 4 * abs(lean) / 30)
        w = width * (1 - u) ** .75 * (.62 + .38 * min(1, u * 3))
        Y = int(round(y))
        if not 0 <= Y < H:
            continue
        a, b = int(round(cx - w / 2)), int(round(cx + w / 2))
        for X in range(a, max(b, a + 1)):
            k = (X - cx) / max(w, 1) + .5
            t = tone + (1 if k > .55 else -1 if k < .3 else 0) + (1 if u > .72 else 0) - (1 if u < .3 else 0)
            img[Y, X % W] = max(2, min(14, t))


def grass():
    r = np.random.default_rng(5)
    img = np.zeros((H, W), int)
    y, x = np.mgrid[0:H, 0:W]
    edge = np.full(W, TIPS + 14.)                      # het donker erachter: ook halmen, geen rechte rand
    for k in range(75):
        c, top, w = r.uniform(0, W), r.uniform(4, 40), r.uniform(2, 5)
        d = np.abs((np.arange(W) - c + W / 2) % W - W / 2)
        edge = np.minimum(edge, np.where(d < w, top + d / w * (TIPS + 14 - top), 999))
    img[y >= edge] = 1
    for depth, (count, width, tone, lo, hi) in enumerate(((120, 4, 3, .80, 1.0), (90, 6, 5, .62, .92), (54, 9, 8, .48, .80), (24, 13, 11, .34, .62))):
        for k in range(count):
            px = (k + r.uniform(-.4, .4)) * W / count
            top = H * (1 - r.uniform(lo, hi)) + depth * 4
            blade(img, px, H + 20, H + 20 - top, r.uniform(-1, 1) * (16 + depth * 12) + 8, width * r.uniform(.8, 1.2), tone + int(r.integers(-1, 1)))
    return img


GRASS = grad([(6, 14, 30), (8, 28, 40), (14, 52, 54), (30, 88, 66), (66, 134, 84), (132, 188, 118), (206, 232, 168)], 14)


def presents():
    font = np.array(Image.open(os.path.join(REPO, 'graphics/fonts/latin_normal.png')))
    def line(s):
        out = []
        for ch in s:
            if ch == ' ':
                out.append(np.zeros((16, 4), bool)); continue
            i = (0xBB + ord(ch) - 65) if ch.isupper() else (0xD5 + ord(ch) - 97)
            g = font[i // 16 * 16:i // 16 * 16 + 16, i % 16 * 16:i % 16 * 16 + 16] == 1
            out += [g[:, :np.where(g.any(0))[0].max() + 1], np.zeros((16, 1), bool)]
        return np.concatenate(out[:-1], 1)
    big, small = double(line('Sick Blik')), line('productions presents')
    print('Sick Blik', big.shape, 'productions presents', small.shape)
    out = np.zeros((64, 128), int)
    for m, y0, c in ((big, 4, (1, 2)), (small, 36, (1, 1))):
        f = np.zeros((64, 128), bool); x0 = (128 - m.shape[1]) // 2
        f[y0:y0 + m.shape[0], x0:x0 + m.shape[1]] = m
        e = grow(f, 1); e |= np.roll(e, 1, 0)
        out[e] = 3
        ys = np.mgrid[0:64, 0:128][0]
        out[f] = np.where(ys < y0 + m.shape[0] * .55, c[0], c[1])[f]
    return out


def leaf():
    """blad van 32 bij 32, punt naar rechtsboven: twee helften om een nerf, zijnerven, steel"""
    out = np.zeros((32, 32), int)
    y, x = np.mgrid[0:32, 0:32]
    u, v = ((x - 15.5) - (y - 15.5)) / 2 ** .5, ((x - 15.5) + (y - 15.5)) / 2 ** .5   # u langs het blad, v dwars
    p = (u + 13) / 27                                  # 0 steel, 1 punt
    v = v - 1.6 * np.sin(np.clip(p, 0, 1) * np.pi)     # licht gebogen
    half = 7.4 * np.clip(p, 0, 1) ** .55 * np.clip(1 - p, 0, 1) ** .8 * 1.75
    m = (p > 0) & (p < 1) & (np.abs(v) < half)
    out[m] = np.where(v < 0, 5, 3)[m]
    out[m & (np.abs(v) > half - 1.3)] = np.where(v < 0, 6, 2)[m & (np.abs(v) > half - 1.3)]
    side = (np.mod(u - np.abs(v) * .9, 5) < 1)
    out[m & side] = np.where(v < 0, 4, 2)[m & side]
    out[m & (np.abs(v) < .7)] = 7
    out[(p <= .04) & (p > -.2) & (np.abs(v) < .8)] = 1
    o = grow(out > 0, 1) & (out == 0)
    e = np.zeros_like(o); e[1:] |= (out > 0)[:-1]; e[:-1] |= (out > 0)[1:]; e[:, 1:] |= (out > 0)[:, :-1]; e[:, :-1] |= (out > 0)[:, 1:]
    out[o & e] = 8
    return out


LEAF = [(120, 58, 30), (176, 62, 34), (212, 92, 36), (226, 128, 44), (242, 164, 60), (255, 206, 104), (255, 232, 160), (52, 22, 34)]
TEXT = [(255, 252, 232), (255, 226, 132), (10, 14, 34)]


def copyright():
    p = os.path.join(REPO, 'graphics/intro/copyright')
    im = Image.open(p + '.png'); sheet = np.array(im); mp = np.fromfile(p + '.bin', '<u2')
    a = np.zeros((256, 256), int)
    for i, e in enumerate(mp):
        a[i // 32 * 8:i // 32 * 8 + 8, i % 32 * 8:i % 32 * 8 + 8] = sheet[:8, (e & 1023) * 8:(e & 1023) * 8 + 8]
    seven = np.array([[{'f': 15, 'a': 10, '.': 1}[c] for c in r] for r in 'ffff f..f ..fa ..f. .fa. .f.. .f..'.split()])
    for k in range(4):
        y, x = 49 + 16 * k, 65 if k == 0 else 89
        assert (a[y, x + 15:x + 19] == 15).all()
        a[y:y + 7, x + 10:x + 14] = a[y:y + 7, x:x + 4]; a[y:y + 7, x + 15:x + 19] = seven
    tiles, idx, out = [np.array(sheet[:8, :8])], {}, []
    idx[tiles[0].tobytes()] = 0
    for i in range(1024):
        t = a[i // 32 * 8:i // 32 * 8 + 8, i % 32 * 8:i % 32 * 8 + 8].astype(sheet.dtype)
        if t.tobytes() not in idx:
            idx[t.tobytes()] = len(tiles); tiles.append(t)
        out.append(idx[t.tobytes()])
    o = Image.fromarray(np.concatenate(tiles, 1)); o.putpalette(im.getpalette()); o.save(p + '.png', bits=4)
    np.array(out, '<u2').tofile(p + '.bin'); print('copyright', len(tiles), 'tiles')


def main():
    prev = sys.argv[1] if len(sys.argv) > 1 else None
    if 'copyright' in sys.argv[2:]:
        copyright()
    g, t, l = grass(), presents(), leaf()
    sheet, (m,) = pack([(g, 2)], 900, 'gras')
    m[H // 8:] = 0
    save_sheet(sheet, f'{OUT}/grass.png')
    np.where((m & 0x3FF) > 0, m + 80, 80).astype('<u2').tofile(f'{OUT}/grass_map.bin')   # charblock 1 vanaf tegel 80
    save_sheet(tiles8(t[:, :64]) + tiles8(t[:, 64:]), f'{OUT}/presents.png')
    save_sheet(tiles8(l), f'{OUT}/leaf.png')
    with open(f'{REPO}/src/data/fu_opening_grass_pal.h', 'w') as f:
        f.write('// Gemaakt door tools/grounded/opening_gras.py; niet met de hand aanpassen.\n')
        for n, p in (('Grass', GRASS), ('Presents', TEXT), ('Leaf', LEAF)):
            q = ([(0, 0, 0)] + [tuple(int(v) for v in c) for c in p] + [(0, 0, 0)] * 16)[:16]
            f.write(f'static const u16 sOpeningPal_{n}[16] = {{' + ', '.join('0x%04X' % rgb15(c) for c in q) + '};\n')
    if prev:
        a = np.array([(90, 90, 120)] + [tuple(int(v) for v in c) for c in GRASS] + [(0, 0, 0)], np.uint8)[g]
        for img, pal, x, y in ((t, TEXT, 56, 80), (l, LEAF, 180, 130)):
            b = np.array([(0, 0, 0)] + pal, np.uint8)[img]; h, w = img.shape
            a[y:y + h, x:x + w] = np.where((img > 0)[..., None], b, a[y:y + h, x:x + w])
        Image.fromarray(a).resize((768, 624), 0).save(f'{prev}/gras.png')


if __name__ == '__main__':
    main()
