#!/usr/bin/env python3
"""Fully Ungrounded: art voor de gevechtsintro van Mamallpa (B_TRANSITION_MAMALLPA, src/data/mamallpa_intro.h).

Alles wordt hier getekend (geen bestaande Pokémon-sprite in beeld): de berg is een hoogteveld met twee uitlopers naar
voren (haar armen) in de gesteentebanden van haar eigen palet (sneeuw, crème, rood, roze, oker, turquoise).
Uitvoer: graphics/battle_transitions/mamallpa_{sky,mountain,land}.png + *_map.bin, mamallpa_{sun,flower,petal}.png en
src/data/mamallpa_intro_pal.h (paletten voor nacht, dageraad en dag).
Gebruik: python3.11 tools/grounded/mamallpa_intro.py [voorbeeld.png]"""
import os, sys
import numpy as np
from PIL import Image
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(REPO, 'graphics/battle_transitions')
W, H = 256, 160
rng = np.random.default_rng(1208)                      # 1 augustus = dag van de Pachamama
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
yy, xx = np.mgrid[0:H, 0:W]
DITHER = BAYER[yy % 4, xx % 4]


def noise(shape, cell, seed, wrap=False):
    """Gladde ruis (0..1) met cellen van `cell` pixels."""
    r = np.random.default_rng(seed)
    gh, gw = int(shape[0] / cell) + 3, int(shape[1] / cell) + 3
    g = r.random((gh, gw))
    if wrap:
        g[:, int(shape[1] / cell):] = g[:, :gw - int(shape[1] / cell)]
    y, x = np.mgrid[0:shape[0], 0:shape[1]] / cell
    y0, x0 = y.astype(int), x.astype(int)
    fy, fx = y - y0, x - x0
    fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
    return ((g[y0, x0] * (1 - fx) + g[y0, x0 + 1] * fx) * (1 - fy)
            + (g[y0 + 1, x0] * (1 - fx) + g[y0 + 1, x0 + 1] * fx) * fy)


def clean(img, rounds=2):
    """Losse pixels weg: een pixel zonder buur (4) van dezelfde kleur neemt de meest voorkomende buurkleur over."""
    for _ in range(rounds):
        p = np.pad(img, 1, mode='edge')
        n = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]])
        lonely = (n == img).sum(0) <= 1
        votes = np.array([(n == n[k]).sum(0) for k in range(4)])
        best = np.take_along_axis(n, votes.argmax(0)[None], 0)[0]
        img = np.where(lonely & (votes.max(0) >= 2) & (best != 0) & (img != 0), best, img)
    return img


# ---------------------------------------------------------------- lucht (palet 0): 1-10 verloop, 11-12 melkweg, 13-15 sterren
def make_sky():
    v = yy / 118.0 * 9 + (noise((H, W), 40, 5) - 0.5) * 0.5
    img = 1 + np.clip(np.floor(v + DITHER * 0.95), 0, 9).astype(int)
    # melkweg (Mayu, de hemelrivier): een schuine band met donkere wolken erin
    d = (yy - (112 - xx * 0.46)) + (noise((H, W), 30, 8) - 0.5) * 26
    dens = np.exp(-(d / 17.0) ** 2) * (0.45 + 0.75 * noise((H, W), 11, 9))
    dark = noise((H, W), 15, 12) > 0.66
    dens[dark & (np.abs(d) < 12)] *= 0.25
    dens[yy > 100] = 0
    img = np.where(dens > 0.40 + DITHER * 0.42, 11, img)
    img = np.where(dens > 0.68 + DITHER * 0.42, 12, img)
    for k in range(120):                               # sterren, drie groepen die om en om fonkelen
        x, y = rng.integers(0, 240), int(rng.random() ** 1.3 * 104)
        c = 13 if y < 34 else 14 if y < 68 else 15          # per hoogte, zodat ze overdag in de lucht oplossen
        img[y, x] = c
        if k % 17 == 0:                                # een paar grote
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= y + dy < H and 0 <= x + dx < 240:
                    img[y + dy, x + dx] = c
    return img


# ---------------------------------------------------------------- de berg (palet 2)
# 1-2 sneeuw, 3-4 crème, 5-7 rood, 8-9 roze, 10-12 oker, 13-15 turquoise (telkens licht -> donker)
BANDS = [(1, 2), (3, 4), (5, 3), (8, 2), (10, 3), (13, 3)]
PEAK_X = 120


def heightfield():
    D = 150                                            # diepte (z: 0 = voor)
    z, x = np.mgrid[0:D, 0:W].astype(float)
    fb = (noise((D, W), 34, 21) + noise((D, W), 17, 22) * 0.55 + noise((D, W), 8, 23) * 0.28) / 1.83
    ridged = 1 - np.abs(noise((D, W), 26, 31) * 2 - 1)

    def cone(cx, cz, hgt, rx, rz, p, spurs, phase, amp):
        dx, dz = (x - cx) / rx, (z - cz) / rz
        r = np.sqrt(dx * dx + dz * dz)
        a = np.arctan2(dz, dx)
        spur = 1 - np.abs(((a * spurs / np.pi / 2 + phase + (fb - .5) * 1.1) % 1) * 2 - 1)
        return hgt * np.clip(1 - r, 0, None) ** p + amp * (spur - .5) * np.clip(r * (1.15 - r), 0, None) * 4
    m = cone(PEAK_X, 92, 128, 128, 100, 1.10, 9, 0.15, 11)
    left = cone(46, 34, 70, 56, 46, 0.85, 6, 0.3, 7)   # de uitlopers: haar armen, elk met een eigen besneeuwd topje
    right = cone(190, 28, 66, 58, 44, 0.85, 6, 0.55, 7)
    h = np.maximum(np.maximum(m, left), right)
    h += (fb - .5) * 11 + (ridged - .5) * 7
    own = np.argmax(np.stack([m, left, right]), 0)
    return np.clip(h, 0, None), own


def make_mountain():
    h, own = heightfield()
    D = h.shape[0]
    gz, gx = np.gradient(h)
    n = np.stack([-gx, np.ones_like(h) * 1.0, gz], 0)  # licht van linksboven-voor
    n /= np.linalg.norm(n, axis=0)
    L = np.array([-0.62, 0.55, 0.56])
    shade = np.tensordot(L / np.linalg.norm(L), n, 1)
    warp = (noise((D, W), 38, 41) - .5) * 26 + (noise((D, W), 12, 42) - .5) * 9
    detail = noise((D, W), 9, 51)
    shade = shade + (detail - .5) * .30 + (noise((D, W), 5, 52) - .5) * .16
    img = np.zeros((H, W), int)
    for z in range(D - 1, -1, -1):                     # van achter naar voren
        for x in range(W):
            top = int(round(158 - z * 0.10 - h[z, x]))
            if h[z, x] < 2 and z > 3:
                continue
            alt = h[z, x] + warp[z, x] + (x - PEAK_X) * 0.05
            if own[z, x]:                              # armen: dezelfde lagen, samengedrukt, met een sneeuwtopje
                alt = h[z, x] * 1.75 + warp[z, x] * 0.8
                snow = h[z, x] > (57 if own[z, x] == 1 else 51) + warp[z, x] * 0.15
            else:
                snow = h[z, x] > 101 + warp[z, x] * 0.45
            b = 0 if snow else 1 if (alt > 97 and not own[z, x]) else 2 if alt > 74 else 3 if alt > 57 else 4 if alt > 36 else 5
            base, cnt = BANDS[b]
            s = shade[z, x]
            if cnt == 3:
                k = 0 if s > 0.80 else 1 if s > 0.42 else 2
            else:
                k = 0 if s > 0.52 else 1
            f = ((alt + detail[z, x] * 5) / 6.5) % 1       # gesteentelagen: dunne strepen die met de hoogte meelopen
            if b >= 2 and f < 0.24 and detail[z, x] > .33:
                k = min(k + 1, cnt - 1)
            y0 = max(top, 0)
            img[y0:H, x] = base + k
    # een kolom vult alles eronder; de voorste rijen overschrijven dat vanzelf
    return clean(img, 2)


# ---------------------------------------------------------------- achterste keten (palet 1) + voorgrond (palet 3), samen 1 tileset
def ridge(seed, base, amp, cells):
    y = np.zeros(W)
    for c, a in cells:
        g = np.random.default_rng(seed + c).random(W // c + 3)
        x = np.arange(W) / c
        i = x.astype(int)
        y += (g[i] * (1 - (x - i)) + g[i + 1] * (x - i)) * a
    return base - amp * y / sum(a for _, a in cells)


def make_far():
    img = np.zeros((H, W), int)
    for lay, (seed, base, amp, c0) in enumerate(((3, 112, 58, 1), (90, 124, 46, 4))):   # 1-3 verre keten, 4-6 dichterbij
        t = ridge(seed, base, amp, ((42, 1.0), (19, .45), (7, .16)))
        slope = np.gradient(np.convolve(np.pad(t, 3, mode='edge'), np.ones(7) / 7, 'valid'))
        for x in range(W):
            y0 = int(t[x])
            img[y0:, x] = c0 + 1
            zig = int(4 * np.sin(x * .9 + lay) + 3 * np.sin(x * .37))
            for y in range(y0, H):
                lit = slope[min(W - 1, max(0, x + (y - y0) // 3 + zig // 2))] < 0   # links = lichtkant
                snowy = y < y0 + max(0, (base - 22 - t[x])) * .42 + zig * .8
                img[y, x] = (7 if lit else 8) if snowy else (c0 if lit else c0 + 1)
                if y > base - 6 + 5 * DITHER[y, x]:
                    img[y, x] = c0 + 2
    return clean(img)


def fg_top(x):
    return 128 + 15 * np.exp(-((x - 122) / 62.0) ** 2) + 3 * np.sin(x / 23.0) - 6 * np.exp(-((x - 20) / 34.0) ** 2)


def make_fore():
    """Akkerterrassen (andenes): bochten met een grasrand (1-4) en een stenen muurtje (5-7), ichu-pollen (8-9)."""
    img = np.zeros((H, W), int)
    n = noise((H, W), 9, 61)
    for x in range(W):
        t = fg_top(x)
        for y in range(int(t), H):
            d = (y - t) * (1 + 0.004 * abs(x - 122)) + 1.4 * np.sin(x / 13.0)
            per = 11.0
            k, f = divmod(max(d, 0), per)
            if f < 6.5:
                c = 1 if f < 1.2 else 2 if f + n[y, x] * 4 < 5.5 else 3
            else:
                brick = (x + int(k) * 5 + (3 if f > 8.7 else 0)) % 7
                c = 7 if brick == 0 or f > 10.2 else 5 if f < 8 else 6
            img[y, x] = c
    img = clean(img, 1)
    r = np.random.default_rng(77)
    for _ in range(44):                                # pollen
        x = int(r.integers(3, 252)); k = int(r.integers(0, 4))
        y = int(fg_top(x) + k * 11 + 1)
        if y >= H + 2:
            continue
        for dx, hh in ((-3, 3), (-2, 5), (-1, 6), (0, 7), (1, 6), (2, 4), (3, 3)):
            hh += int(r.integers(-1, 2))
            for j in range(hh):
                xx_ = x + dx + (int(np.sign(dx)) if j > hh * .6 else 0)
                if 0 <= y - j < H and 0 <= xx_ < W:
                    img[y - j, xx_] = 8 if dx <= 0 else 9
    return img


# ---------------------------------------------------------------- sprites
def make_sun():
    img = np.zeros((64, 64), int)
    y, x = np.mgrid[0:64, 0:64] - 31.5
    r = np.hypot(x, y)
    b = BAYER[np.arange(64)[:, None] % 4, np.arange(64)[None] % 4]
    img[r < 31.5 - b * 6] = 5
    img[r < 27 - b * 5] = 4
    img[r < 21] = 3
    img[r < 19.5 - b * 2] = 2
    img[(np.hypot(x + 3, y + 3) < 14 - b * 4)] = 1
    return img


FLOWER = [   # cantuta (de bloem van de Andes): spriet, steel met knop, knop open, hangende klokken
    ["................"] * 11 + [".......1........", ".....1.1........", "......11.1......", ".......11.......", ".......1........"],
    ["................"] * 6 + ["........3.......", ".......343......", ".......343......", "........1.......", ".....1..1.......",
     "......1.1..1....", ".......11.1.....", "........11......", "........1.......", "........2......."],
    ["................"] * 3 + ["......1111......", ".....1....1.....", "....34....34....", "....344..344....", "....355..355....",
     ".....5....5.....", ".......11.......", ".....1.1..1.....", "......111.1.....", "........11......", "........1.......",
     "........1.......", "........2......."],
    [".......11.......", ".....11..11.....", "....1.1....1....", "...33.1...333...", "..3343.1..3443..", "..3443.33.3443..",
     "..3443.343.44...", "..5665.3443.55..", ".56.65.34435665.", ".......5665.....", "...1..56.165....", "....11..1..1....",
     ".....111111.....", "........1.......", "........1.......", "........2......."],
]


def make_flower():
    img = np.zeros((64, 16), int)
    for f, rows in enumerate(FLOWER):
        for y, row in enumerate(rows):
            assert len(row) == 16, (f, y, row)
            for x, c in enumerate(row):
                img[f * 16 + y, x] = 0 if c == '.' else int(c)
    return img


def make_petal():
    rows = ["........", "...33...", "..3443..", "..3444..", "...455..", "....5...", "........", "........",
            "........", "........", "..33....", ".344445.", "..34455.", "........", "........", "........"]
    return np.array([[0 if c == '.' else int(c) for c in r] for r in rows])


# ---------------------------------------------------------------- paletten
def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def grad(stops, n):
    out = []
    for i in range(n):
        p = i / (n - 1) * (len(stops) - 1)
        j = min(int(p), len(stops) - 2)
        out.append(mix(stops[j], stops[j + 1], p - j))
    return out


def light(c, mul, add=(0, 0, 0)):
    return tuple(min(255, max(0, c[i] * mul[i] + add[i])) for i in range(3))


def palettes():
    nsky = grad([(6, 8, 30), (14, 20, 58), (32, 38, 88), (62, 56, 112)], 10)
    asky = grad([(38, 44, 104), (110, 76, 134), (222, 118, 112), (255, 190, 112), (255, 226, 150)], 10)
    dsky = grad([(54, 128, 206), (96, 168, 226), (156, 206, 236), (222, 236, 228), (252, 240, 200)], 10)
    sky = [nsky + [(48, 52, 104), (94, 92, 148), (255, 255, 255), (200, 214, 255), (255, 236, 190)],
           asky + [None, None, (236, 220, 232), None, None], dsky + [None] * 5]
    # verloopkleur op de plek van melkweg/sterren in de dag: ongeveer de lucht op die hoogte
    for s, col in ((1, asky), (2, dsky)):
        for i, h in ((10, 3), (11, 4), (12, 1), (13, 4), (14, 6)):
            if sky[s][i] is None:
                sky[s][i] = mix(col[h], (255, 255, 255), .25 if i < 12 else 0)   # melkweg wordt een sliert wolk
    far = [(150, 142, 176), (112, 108, 152), (128, 128, 168), (128, 116, 142), (92, 86, 120), (112, 108, 138),
           (244, 246, 252), (186, 196, 224)]
    mount = [(246, 250, 252), (178, 196, 222), (244, 236, 214), (190, 170, 146), (200, 112, 92), (168, 84, 74), (112, 60, 60),
             (200, 140, 142), (154, 96, 108), (226, 190, 100), (190, 146, 70), (134, 98, 52),
             (128, 188, 162), (84, 144, 124), (44, 92, 92)]
    fore = [(170, 208, 96), (116, 172, 84), (76, 132, 76), (60, 104, 66), (188, 166, 132), (146, 122, 100), (92, 74, 70),
            (236, 206, 112), (176, 136, 70)]
    night, dawn = ((.26, .32, .56), (4, 6, 18)), ((.98, .74, .72), (14, 4, 8))
    nfar, ndawn = ((.24, .28, .50), (6, 8, 26)), ((.92, .66, .72), (22, 10, 14))
    out = {}
    out['Sky'] = [[(0, 0, 0)] + s for s in sky]
    out['Far'] = [[(0, 0, 0)] + [light(c, *nfar) for c in far], [(0, 0, 0)] + [light(c, *ndawn) for c in far], [(0, 0, 0)] + far]
    out['Mountain'] = [[(0, 0, 0)] + [light(c, *night) for c in mount], [(0, 0, 0)] + [light(c, *dawn) for c in mount], [(0, 0, 0)] + mount]
    out['Land'] = [[(0, 0, 0)] + [light(c, (.16, .22, .36), (2, 4, 12)) for c in fore], [(0, 0, 0)] + [light(c, *dawn) for c in fore],
                   [(0, 0, 0)] + fore]
    return {k: [(p + [(0, 0, 0)] * 16)[:16] for p in v] for k, v in out.items()}


OBJ = {'Sun': [(0, 0, 0), (255, 255, 236), (255, 240, 170), (255, 212, 104), (252, 178, 92), (240, 148, 96)],
       'Cantuta': [(0, 0, 0), (112, 176, 84), (56, 104, 60), (248, 128, 112), (222, 52, 72), (255, 214, 92), (232, 156, 48)],
       'Lila': [(0, 0, 0), (112, 176, 84), (56, 104, 60), (252, 206, 236), (222, 128, 196), (255, 240, 176), (240, 190, 88)]}


def rgb15(c):
    r, g, b = (min(31, int(round(v / 255 * 31))) for v in c)
    return r | g << 5 | b << 10


# ---------------------------------------------------------------- tiles en tilemaps
def tiles_of(layers, limit):
    """layers: (beeld, palet); geeft tilesheet (tile 0 leeg) + tilemaps van 32x32 (rij 20 = rij 19, tegen schudden)."""
    sheet, idx, maps = [np.zeros((8, 8), int)], {}, []
    idx[sheet[0].tobytes()] = (0, 0)
    for img, pal in layers:
        m = np.zeros((32, 32), np.uint16)
        for ty in range(20):
            for tx in range(32):
                t = img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].astype(int)
                if t.tobytes() not in idx:
                    k = len(sheet)
                    sheet.append(t)
                    for fl, v in ((0, t), (0x400, t[:, ::-1]), (0x800, t[::-1]), (0xC00, t[::-1, ::-1])):
                        idx.setdefault(v.astype(int).tobytes(), (k, fl))
                k, fl = idx[t.tobytes()]
                m[ty, tx] = k | fl | pal << 12 if k else 0
        m[20] = m[19]
        maps.append(m)
    assert len(sheet) <= limit, ('te veel tiles', len(sheet), limit)
    return sheet, maps


def save_indexed(img, path):
    im = Image.fromarray(img.astype(np.uint8), 'P')
    im.putpalette([v for i in range(16) for v in (i * 17,) * 3])
    im.save(path, bits=4)


def save_sheet(sheet, path):
    rows = -(-len(sheet) // 16)
    img = np.zeros((rows * 8, 128), int)
    for i, t in enumerate(sheet):
        img[i // 16 * 8:i // 16 * 8 + 8, i % 16 * 8:i % 16 * 8 + 8] = t
    save_indexed(img, path)


def main():
    sky, far, mount, fore = make_sky(), make_far(), make_mountain(), make_fore()
    pals = palettes()
    if len(sys.argv) > 1:
        big = Image.new('RGB', (240 * 3, 160 * 1))
        for s in range(3):
            a = np.zeros((H, W, 3))
            for img, name in ((sky, 'Sky'), (far, 'Far'), (mount, 'Mountain'), (fore, 'Land')):
                a = np.where((img > 0)[..., None], np.array(pals[name][s])[img], a)
            big.paste(Image.fromarray(a.astype(np.uint8)).crop((0, 0, 240, 160)), (240 * s, 0))
        big.resize((big.width * 2, big.height * 2), 0).save(sys.argv[1])
    for name, layers, limit in (('sky', [(sky, 0)], 512), ('mountain', [(mount, 2)], 512), ('land', [(fore, 3), (far, 1)], 768)):
        sheet, maps = tiles_of(layers, limit)
        save_sheet(sheet, f'{OUT}/mamallpa_{name}.png')
        for m, nm in zip(maps, [name, 'far']):
            m.astype('<u2').tofile(f'{OUT}/mamallpa_{nm}_map.bin')
        print(name, len(sheet), 'tiles')
    save_indexed(make_sun(), f'{OUT}/mamallpa_sun.png')
    save_indexed(make_flower(), f'{OUT}/mamallpa_flower.png')
    save_indexed(make_petal(), f'{OUT}/mamallpa_petal.png')
    top = [int(np.argmax(mount[:, x] > 0)) for x in range(240)]
    slots = [(int(x), int(fg_top(x)) + 11 * k + 1) for x, k in FLOWERS]
    with open(f'{REPO}/src/data/mamallpa_intro_pal.h', 'w') as f:
        f.write('// Gemaakt door tools/grounded/mamallpa_intro.py; niet met de hand aanpassen.\n')
        f.write(f'#define MAMALLPA_PEAK_X {int(np.argmin(top))}\n#define MAMALLPA_PEAK_Y {min(top)}\n\n')
        for k, v in pals.items():
            f.write(f'static const u16 sMamallpaPal_{k}[3][16] = // nacht, dageraad, dag\n{{\n')
            for p in v:
                f.write('    {' + ', '.join('0x%04X' % rgb15(c) for c in p) + '},\n')
            f.write('};\n')
        for k, v in OBJ.items():
            f.write(f'static const u16 sMamallpaPal_{k}[16] = {{' + ', '.join('0x%04X' % rgb15(c) for c in v) + '};\n')
        f.write('\n// bloemen: x en y van de voet, van het midden naar buiten\nstatic const u8 sMamallpaFlowers[][2] =\n{\n')
        for x, y in sorted(slots, key=lambda s: abs(s[0] - 120)):
            f.write(f'    {{{x}, {min(y, 158)}}},\n')
        f.write('};\n')


FLOWERS = [(118, 1), (134, 0), (100, 0), (150, 1), (84, 1), (112, 2), (166, 0), (66, 0), (178, 2), (72, 2), (194, 1), (48, 1),
           (208, 0), (32, 0), (222, 2), (24, 2), (232, 1), (10, 1), (142, 2), (54, 3)]

if __name__ == '__main__':
    main()
