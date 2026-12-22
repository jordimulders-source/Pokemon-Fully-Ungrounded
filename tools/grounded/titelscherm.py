#!/usr/bin/env python3
"""Fully Ungrounded: art en paletten voor het titelscherm (src/title_screen.c).

De berg van Mamallpa met een lucht die doortrekt, vier uren van de dag en zijzelf op een eigen laag (vervagen kan dan per laag).
Hergebruikt de lagen en het gekozen model uit mamallpa_intro.py; nieuw zijn alleen de letters FULLY UNGROUNDED en de wolken.
Uitvoer: graphics/title_screen/fu_*.png + fu_*_map.bin en src/data/title_screen_fu.h.
Gebruik: python3.11 tools/grounded/titelscherm.py [voorbeeld.png]"""
import os, re, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mamallpa_intro as mm
from mamallpa_intro import noise, clean, grad, mix, light, rgb15, save_sheet, tiles_of, quant, kmeans, DITHER, REPO, W, H, HX, HY
from realm_intro import puffs
OUT = os.path.join(REPO, 'graphics/title_screen')
D_FAR, D_MOUNT, D_LAND = 24, 42, 12                    # zoveel lager dan in de gevechtsintro (ruimte voor het logo)
yy, xx = np.mgrid[0:H, 0:W]


def down(img, d):
    out = np.zeros_like(img); out[d:] = img[:H - d]
    return out


# ---------------------------------------------------------------- lucht: 1-10 verloop, 11-12 melkweg/wolkensliert, 13-15 sterren
def make_sky(top):
    """`top` = eerste rij die niet meer meeschuift; alles daarboven loopt horizontaal rond."""
    v = yy / 118.0 * 9 + (noise((H, W), 32, 5, True) - 0.5) * 0.5
    img = 1 + np.clip(np.floor(v + DITHER * 0.95), 0, 9).astype(int)
    slope = lambda x: 78 - x * 0.42
    d = np.minimum(abs(yy - slope(xx)), abs(yy - slope(xx - W))) + (noise((H, W), 32, 8, True) - 0.5) * 24
    dens = np.exp(-(d / 15.0) ** 2) * (0.45 + 0.75 * noise((H, W), 8, 9, True))
    dens[(noise((H, W), 16, 12, True) > 0.66) & (abs(d) < 12)] *= 0.25
    dens *= np.clip((top - 2 - yy) / 26.0, 0, 1)       # lost op naar de horizon
    img = np.where(dens > 0.40 + DITHER * 0.42, 11, img)
    img = np.where(dens > 0.68 + DITHER * 0.42, 12, img)
    r = np.random.default_rng(1208)
    for k in range(120):
        x, y = int(r.integers(1, W - 1)), int(1 + r.random() ** 1.2 * (top - 3))
        c = 13 if y < 26 else 14 if y < 50 else 15
        img[y, x] = c
        if k % 17 == 0:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= y + dy < top:
                    img[y + dy, x + dx] = c
    return img


def merge_far(sky, far):
    """Verre bergen in de luchtlaag: tegels met berg krijgen palet 1 = 8 bergkleuren + de luchtkleuren die daar voorkomen."""
    cells = far.reshape(20, 8, 32, 8).any((1, 3))
    big = np.kron(cells, np.ones((8, 8), bool))
    sk = np.where(sky > 10, 1 + np.clip(np.floor(yy / 118.0 * 9 + .5), 0, 9).astype(int), sky)
    use = [int(c) for c in np.unique(sk[big & (far == 0)])]
    assert len(use) <= 7, use
    lut = np.zeros(16, int)
    for i, c in enumerate(use):
        lut[c] = 9 + i
    return np.where(big, np.where(far > 0, far, lut[sk]), sky), cells.astype(int), use


# ---------------------------------------------------------------- Mamallpa op haar eigen laag
def her_layer():
    """Drie standen (ogen open, half, dicht) als index + palet per tegel (4 lijf, 5 gezicht, 6 ogen)."""
    her = mm.make_her()
    rgb, m = her['noarm']; rgb, m = rgb.copy(), m.copy()
    for img, am in (her['armL'], her['armR']):         # armen op hun plek in het model
        for y, x in zip(*np.where(am)):
            if y + HY < H and x + HX < W:
                rgb[y + HY, x + HX], m[y + HY, x + HX] = img[y, x], True
    base, pm = mm.her_index((rgb, m), her)
    eye = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in mm.EYES:
        for y in range(y0 - 2, y1 + 3):
            for x in range(x0 - 2, x1 + 3):
                eye[y + HY, x + HX] |= ((x - (x0 + x1) / 2) / ((x1 - x0) / 2 + .5)) ** 2 + ((y - (y0 + y1) / 2) / ((y1 - y0) / 2 + .5)) ** 2 < 1
    # de tegels worden pas na het zakken geteld: 42 is geen veelvoud van 8
    sh = lambda a: np.concatenate([np.zeros((D_MOUNT,) + a.shape[1:], a.dtype), a[:H - D_MOUNT]])
    rgb, m, eye = sh(rgb), sh(m), sh(eye)
    low, pm = mm.her_index((rgb, m), her)
    et = np.kron(eye.reshape(20, 8, 32, 8).any((1, 3)), np.ones((8, 8), bool))
    skin = kmeans(rgb[et & ~eye & m], 8, 7)
    white = kmeans(rgb[eye], 7, 5)
    lids = mm.make_lids(her)
    out = []
    for k in (None, 1, 0):                             # open, half, dicht
        img = np.where(eye, quant(rgb, white)[0] + 8, quant(rgb, skin)[0])
        if k is not None:
            for e, (x0, y0, x1, y1) in enumerate(mm.EYES):
                t = lids[(e * 3 + k) * 4:(e * 3 + k) * 4 + 4]
                q = np.vstack([np.hstack(t[:2]), np.hstack(t[2:])])
                for j, i in zip(*np.where(q)):
                    c = np.array([[her['palF'][q[j, i] - 1]]])
                    Y, X = y0 - 1 + j + HY + D_MOUNT, x0 - 1 + i + HX
                    if m[Y, X]:
                        img[Y, X] = quant(c, skin)[0][0, 0]
        out.append((np.where(et & m, img, low), np.where(et[::8, ::8], 6, pm)))
    return out, her['palB'], her['palF'], np.concatenate([skin, white])


# ---------------------------------------------------------------- logo, letters, wolken, vuurvliegje
G = {'F': '######## ######## ###..... ###..... ###..... ######.. ######.. ###..... ###..... ###..... ###.....',
     'U': '###..### ###..### ###..### ###..### ###..### ###..### ###..### ###..### ###..### ######## .######.',
     'L': '###..... ###..... ###..... ###..... ###..... ###..... ###..... ###..... ###..... ######## ########',
     'Y': '###..### ###..### ###..### ###..### ######## .######. ..####.. ..####.. ..####.. ..####.. ..####..',
     'N': '###..### ####.### ####.### ######## ######## ######## ###.#### ###.#### ###..### ###..### ###..###',
     'G': '.######. ######## ###..### ###..... ###..... ###.#### ###.#### ###..### ###..### ######## .######.',
     'R': '#######. ######## ###..### ###..### ###..### #######. ######.. ###.###. ###..### ###..### ###..###',
     'O': '.######. ######## ###..### ###..### ###..### ###..### ###..### ###..### ###..### ######## .######.',
     'D': '#######. ######## ###..### ###..### ###..### ###..### ###..### ###..### ###..### ######## #######.',
     'E': '######## ######## ###..... ###..... ###..... ######.. ######.. ###..... ###..... ######## ########'}


def outline(m, dy=(-1, 0, 1, 2)):
    o = np.zeros_like(m)
    for a in dy:
        for b in (-1, 0, 1):
            o |= np.roll(m, (a, b), (0, 1))
    return o


def make_version(text='FULLY UNGROUNDED'):
    """192x32: 1-3 letters van licht naar donker, 4 rand."""
    w = sum(6 if c == ' ' else 10 for c in text) - 2
    m = np.zeros((32, 192), bool); x = 96 - w // 2
    for c in text:
        if c != ' ':
            m[8:19, x:x + 8] |= np.array([[q == '#' for q in r] for r in G[c].split()])
        x += 6 if c == ' ' else 10
    k = (yy[:32, :192] - 8) / 10
    return np.where(m, np.where(k < .3, 1, np.where(k < .55, 2, 3)), np.where(outline(m), 4, 0))


def make_logo():
    """Het bestaande Pokémon-logo in 15 kleuren, 192x64."""
    i = Image.open(OUT + '/pokemon_logo.png'); q = np.array(i); rgb = np.array(i.convert('RGB')).astype(float)
    ys, xs = np.where(q != 0); s = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    q, rgb = q[s], rgb[s]; m = q != 0
    cols = rgb[m]; u, n = np.unique(cols, axis=0, return_counts=True)
    top = u[np.argsort(-n)[:2]]                        # het gewone geel en blauw blijven exact
    pal = np.concatenate([top, kmeans(cols[(cols[:, None] != top[None]).any(2).all(1)], 13, 2)])
    out = np.zeros((64, 192), int); ox = 96 - q.shape[1] // 2
    out[4:4 + q.shape[0], ox:ox + q.shape[1]] = np.where(m, quant(rgb, pal)[0], 0)
    return out, pal


def make_start(s='Press Start'):
    """64x16 in het gewone lettertype van de game: 1 letter, 2 rand."""
    src = open(REPO + '/src/fonts.c').read()
    wd = [int(v) for v in re.findall(r'\d+', re.search(r'gFontNormalLatinGlyphWidths\[\] = \{(.*?)\}', src, re.S).group(1))]
    f = np.array(Image.open(REPO + '/graphics/fonts/latin_normal.png'))
    code = lambda c: 0 if c == ' ' else 0xBB + ord(c) - 65 if c.isupper() else 0xD5 + ord(c) - 97
    m = np.zeros((32, 64), bool); x = 32 - sum(wd[code(c)] for c in s) // 2
    for c in s:
        k = code(c); g = f[k // 16 * 16:k // 16 * 16 + 15, k % 16 * 16:k % 16 * 16 + wd[k]] == 1
        m[2:17, x:x + wd[k]] |= g; x += wd[k]
    return np.where(m, 1, np.where(outline(m, (-1, 0, 1)), 2, 0))


def make_clouds():
    """Drie wolken van 64x32, 5 tinten (licht -> donker), met een platte onderkant."""
    out = []
    for seed, n, flat in ((3, 15, .62), (11, 10, .5), (29, 7, .34)):
        r = np.random.default_rng(seed); cs = []
        half = (27, 22, 25)[len(out)]
        for _ in range(n * 3):
            u = r.uniform(-1, 1); rad = (1 - abs(u) ** 1.6) * 13 * flat * 1.4 + 3.2
            cs.append((32 + u * half, 23 - r.uniform(0, 1) * rad * .9, rad * r.uniform(.6, .95)))
        cs.sort(key=lambda c: c[1])
        img = puffs(32, cs, 5, 1, seed, wrap=False)[:, :64].copy()
        img[25:] = 0
        for x in range(64):                            # rafelige platte voet
            cut = 24 - int(2.4 * noise((1, 64), 7, seed + 1)[0, x])
            img[cut:, x] = 0
        img[:, :2] = img[:, 62:] = 0
        out.append(clean(img))
    return out


SPARK = np.array([[int(c) for c in r] for r in ("00000000", "00000000", "00044000", "00433400", "00433400", "00044000", "00000000", "00000000")])


def make_petal():
    """Het blaadje uit de opening: 16x16, 8 standen (tuimelen). Kleuren van de cantuta: 3 licht, 4 rood, 5 geel hart."""
    out = []
    y, x = (np.mgrid[0:64, 0:64] - 31.5) / 4           # 4x zo fijn rekenen, dan per pixel de meeste stemmen
    for f in range(8):
        a, tilt = f * np.pi / 4 + .4, np.cos(f * np.pi / 4)
        u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
        v = v + tilt * .045 * (u ** 2) - tilt * .8                 # gebogen
        k = np.clip((u + 7) / 13.5, 0, 1)                          # smal bij het hart, breed en rond bij de punt
        w = 7.6 * (.4 + .6 * abs(tilt)) * k ** .9 * np.clip(1 - k, 0, 1) ** .5 * (1 - .35 * np.clip((k - .86) / .14, 0, 1) * (abs(v) < .7))
        body = abs(v) < w
        c = np.where(u < -3.8, 5, np.where(v * np.sign(tilt + .01) < -w * .1, 3, 4))
        img = np.zeros((16, 16), int)
        for j in range(16):
            for i in range(16):
                b, q = body[j * 4:j * 4 + 4, i * 4:i * 4 + 4], c[j * 4:j * 4 + 4, i * 4:i * 4 + 4]
                if b.sum() >= 8:
                    img[j, i] = np.bincount(q[b]).argmax()
        out.append(img)
    return out


def cut(img, w, h):
    """losse OAM-blokken naast elkaar, tegels in 1D-volgorde"""
    return [img[y0 + y:y0 + y + 8, x0 + x:x0 + x + 8] for y0 in range(0, img.shape[0], h) for x0 in range(0, img.shape[1], w)
            for y in range(0, h, 8) for x in range(0, w, 8)]


# ---------------------------------------------------------------- vier uren: nacht, dageraad, dag, schemer
def palettes(use, palB, palF, palE, logo):
    P = mm.palettes(); Z = (0, 0, 0)
    night, dawn, dusk = ((.30, .36, .62), (4, 6, 20)), ((.98, .74, .72), (14, 4, 8)), ((.80, .52, .66), (12, 4, 20))
    four = lambda c: [[Z] + [light(q, *night) for q in c], [Z] + [light(q, *dawn) for q in c], [Z] + [tuple(q) for q in c], [Z] + [light(q, *dusk) for q in c]]
    dg = grad([(30, 28, 86), (92, 48, 124), (196, 74, 108), (246, 132, 84), (255, 196, 116)], 10)
    sky = P['Sky']; sky = [sky[0], sky[1], sky[2], [Z] + dg + [mix(dg[3], (255, 190, 170), .3), (226, 150, 168), dg[1], dg[3], dg[5]]]
    sky[2] = sky[2][:11] + [mix(sky[2][3], (255, 255, 255), .35), (240, 246, 250)] + [sky[2][2], sky[2][4], sky[2][5]]
    sky[1] = sky[1][:13] + [sky[1][2], sky[1][4], sky[1][5]]
    far = P['Far']; far = [far[0], far[1], far[2], [Z] + [light(c, (.66, .44, .68), (16, 4, 28)) for c in far[2][1:9]]]
    out = {'Sky': sky, 'Far': [far[k][:9] + [sky[k][c] for c in use] for k in range(4)],
           'Mountain': four(P['Mountain'][2][1:]), 'Land': [P['Land'][0], P['Land'][1], P['Land'][2], four(P['Land'][2][1:])[3]],
           'Body': four(palB), 'Face': four(palF)}
    eye = four(palE)
    for k in range(4):                                 # ogen vangen het licht: bijna niet donkerder
        for i in range(9, 16):
            eye[k][i] = tuple(np.clip(np.array(palE[i - 1]) * (1.06 if k == 0 else 1.0), 0, 255))
    out['Eyes'] = eye
    sun = mm.OBJ['Sun'][1:]
    out['Sun'] = [[Z] + sun, [Z] + sun, [Z] + [(255, 255, 250), (255, 252, 222), (255, 244, 190), (236, 240, 214), (204, 228, 232)],
                  [Z] + [(255, 246, 206), (255, 218, 130), (255, 168, 84), (244, 122, 80), (226, 92, 92)]]
    for n in ('Cantuta', 'Lila'):
        out[n] = four(mm.OBJ[n][1:])
    cl = [(255, 255, 255), (238, 244, 250), (212, 226, 242), (184, 204, 230), (160, 184, 218)]
    out['Cloud'] = [[Z] + [(104, 112, 168), (84, 92, 148), (66, 74, 128), (52, 58, 110), (42, 48, 94)],
                    [Z] + [(255, 236, 206), (255, 204, 180), (244, 164, 158), (206, 126, 146), (160, 98, 138)], [Z] + cl,
                    [Z] + [(255, 206, 160), (252, 154, 132), (220, 108, 122), (166, 78, 122), (116, 58, 112)]]
    gold = [(255, 250, 208), (255, 220, 104), (240, 160, 56), (72, 28, 40)]
    chrome = [(255, 255, 255), (216, 224, 240), (160, 176, 208), (24, 24, 56)]
    out['Version'] = [[Z] + c for c in (chrome, gold, chrome, gold)]
    one = {'Logo': [Z] + [tuple(c) for c in logo], 'Start': [Z, (255, 255, 255), (16, 16, 40), (255, 250, 170), (214, 226, 96)]}
    pad = lambda p: ([tuple(c) for c in p] + [Z] * 16)[:16]
    return {k: [pad(p) for p in v] for k, v in out.items()}, {k: pad(v) for k, v in one.items()}


def main():
    far = down(mm.make_far(), D_FAR); far[H - 1] = far[H - 2]
    top = int(np.argmax(far.any(1))) - 2
    sky, pm, use = merge_far(make_sky(top), far)
    mount, land = down(mm.make_mountain(), D_MOUNT), down(mm.make_fore(), D_LAND)
    cover = yy > np.array([mm.fg_top(v) for v in range(W)])[None] + D_LAND + 9   # achter de akkers niets tekenen (marge voor de camera)
    mount[cover] = 0
    mount[:, :8] = mount[:, 248:] = 0
    hers, palB, palF, palE = her_layer()
    for img, _ in hers:
        img[cover] = 0
    logo, palL = make_logo()
    pals, one = palettes(use, palB, palF, palE, palL)

    sheet, maps = tiles_of([(sky, pm), (land, 3)], 1024)
    print('lucht + akkers', len(sheet), 'tegels; vaste rij', top)
    save_sheet(sheet, f'{OUT}/fu_sky.png')
    s2, m2 = tiles_of([(mount, 2)] + [(i, p) for i, p in hers], 768)
    print('berg + Mamallpa', len(s2), 'tegels')
    save_sheet(s2, f'{OUT}/fu_mountain.png')
    for m, n in zip(maps + m2[:2], ('sky', 'land', 'mountain', 'her')):
        m[20] = 0
        if n == 'sky':
            m[20:] = m[19]
        m.astype('<u2').tofile(f'{OUT}/fu_{n}_map.bin')
    et = np.where((m2[1] != m2[3]) | (m2[1] != m2[2]))
    ey0, ey1, ex0, ex1 = et[0].min(), et[0].max() + 1, et[1].min(), et[1].max() + 1

    ver, start, clouds = make_version(), make_start(), make_clouds()
    save_sheet(cut(logo, 64, 64), f'{OUT}/fu_logo.png')
    save_sheet(cut(ver, 64, 32), f'{OUT}/fu_version.png')
    save_sheet(cut(start, 64, 32), f'{OUT}/fu_start.png')
    save_sheet([t for c in clouds for t in cut(c, 64, 32)], f'{OUT}/fu_clouds.png')
    save_sheet([SPARK] + [np.zeros((8, 8), int)] * 15, f'{OUT}/fu_spark.png')

    save_sheet([t for p in make_petal() for t in cut(p, 16, 16)], f'{OUT}/fu_petal.png')

    flowers = sorted(((int(x), min(int(mm.fg_top(x)) + 11 * k + 1 + D_LAND, 170)) for x, k in mm.FLOWERS), key=lambda s: s[0])
    flowers = [f for f in flowers if f[1] < 172]
    with open(f'{REPO}/src/data/title_screen_fu.h', 'w') as f:
        f.write('// Gemaakt door tools/grounded/titelscherm.py; niet met de hand aanpassen.\n')
        f.write(f'#define TITLE_SKY_ROWS {top}   // tot deze rij trekt de lucht door; daaronder staan de verre bergen\n')
        f.write(f'#define TITLE_EYES_X {ex0}\n#define TITLE_EYES_Y {ey0}\n#define TITLE_EYES_W {ex1 - ex0}\n#define TITLE_EYES_H {ey1 - ey0}\n\n')
        f.write('// ogen: open, half, dicht\nstatic const u16 sTitleEyes[3][TITLE_EYES_H * TITLE_EYES_W] =\n{\n')
        for m in m2[1:]:
            f.write('    {' + ', '.join('0x%04X' % v for v in m[ey0:ey1, ex0:ex1].ravel()) + '},\n')
        f.write('};\n\nstatic const u8 sTitleFlowers[][2] = {' + ', '.join(f'{{{x}, {y}}}' for x, y in flowers) + '};\n\n')
        for k, v in pals.items():
            f.write(f'static const u16 sTitlePal_{k}[4][16] = // nacht, dageraad, dag, schemer\n{{\n')
            for p in v:
                f.write('    {' + ', '.join('0x%04X' % rgb15(c) for c in p) + '},\n')
            f.write('};\n')
        for k, v in one.items():
            f.write(f'static const u16 sTitlePal_{k}[16] = {{' + ', '.join('0x%04X' % rgb15(c) for c in v) + '};\n')

    if len(sys.argv) > 1:
        def show(k, h):
            a = np.zeros((H, W, 3))
            def lay(img, pal):
                a[img > 0] = pal[img[img > 0]]
            pp = np.array([pals['Sky'][k], pals['Far'][k]], float)
            a[:] = pp[np.kron(pm, np.ones((8, 8), int)), sky]
            for i, (x, y) in enumerate(((20, 30), (150, 62), (190, 14))):
                c = clouds[i]; q = a[y:y + 32, x:x + 64]; q[c > 0] = np.array(pals['Cloud'][k], float)[c[c > 0]]
            if h is None:
                lay(mount, np.array(pals['Mountain'][k], float))
            else:
                img, p = hers[h]; p = np.kron(p, np.ones((8, 8), int)); pp = np.array([pals[n][k] for n in ('Body', 'Face', 'Eyes')], float)
                s = img > 0; a[s] = pp[p[s] - 4, img[s]]
            lay(land, np.array(pals['Land'][k], float))
            for img, pal, x, y in ((logo, one['Logo'], 24, 0), (ver, pals['Version'][k], 24, 53), (start, one['Start'], 88, 141)):
                q = a[y:y + img.shape[0], x:x + img.shape[1]]; img = img[:q.shape[0]]; q[img > 0] = np.array(pal, float)[img[img > 0]]
            return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).crop((0, 0, 240, 160)).resize((480, 320), 0)
        o = Image.new('RGB', (1448, 972))
        for i, (k, h) in enumerate(((0, None), (1, None), (2, None), (3, None), (0, 2), (0, 1), (0, 0), (1, 0), (2, 0))):
            o.paste(show(k, h), (i % 3 * 484, i // 3 * 324))
        o.save(sys.argv[1])


if __name__ == '__main__':
    main()
