#!/usr/bin/env python3
"""Voetafdrukken voor alle soorten uit NAMEN.md (Jordi, 20 dec: "maak maar footprints voor iederen").
Stijl Gen 3 (vergelijk.png): één compacte gevulde vorm, korte tenen eraan vast, grootte naar de soort;
soorten zonder poten krijgen geen afdruk (zoals Gastly, Ekans, Zubat, Glalie in Gen 3).
Vorm per soort in VORM (stam -> (soort, maat)). Uit: af/<stam>.png (16x16, 1 bit) en vel.png."""
import os, random
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R = os.path.abspath(H + '../../../../..') + '/'
SPR = R + 'docs/concept/sprites/'

def leeg():
    return [[0] * 16 for _ in range(16)]

def ellips(g, cx, cy, rx, ry):
    for y in range(16):
        for x in range(16):
            if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1:
                g[y][x] = 1

def blok(g, x0, y0, w, h):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            if 0 <= x < 16 and 0 <= y < 16:
                g[y][x] = 1

M = {'S': 0, 'M': 1, 'L': 2}


from sjablonen import T  # noqa: E402


def sjabloon(vorm, maat):
    rijen = T[(vorm, maat)]
    g = leeg(); y0 = (16 - len(rijen)) // 2
    for i, r in enumerate(rijen):
        g[y0 + i] = [1 if c == '#' else 0 for c in r]
    return g


def glitch_s(m):  # Missingraph.-lijn: kapotte poot (pixels om, rijen verschoven)
    g = sjabloon('poot4', m); rnd = random.Random({'S': 1, 'M': 2, 'L': 3}[m])
    for _ in range(8 + 5 * M[m]):
        x, y = rnd.randrange(2, 14), rnd.randrange(2, 14)
        g[y][x] ^= 1
    for y in (5, 9):
        g[y] = g[y][2:] + [0, 0]
    return g


from tekens import TEKEN  # noqa: E402


def teken(stam):
    """Eigen spoor (tekens.py) voor soorten zonder poten; verticaal gecentreerd."""
    rijen = TEKEN[stam][1]
    g = leeg(); y0 = (16 - len(rijen)) // 2
    for i, r in enumerate(rijen):
        g[y0 + i] = [1 if c == '#' else 0 for c in r]
    return g


VORMEN = {v: (lambda m, v=v: sjabloon(v, m)) for v, _ in T}
VORMEN['glitch'] = glitch_s
from vormen import VORM  # noqa: E402

def soorten():
    for r in open(R + 'docs/concept/NAMEN.md', encoding='utf-8'):
        if r.startswith('| ') and not r.startswith('| Naam'):
            c = [x.strip() for x in r.strip().strip('|').split('|')]
            yield c[0].replace('"', ''), c[3].strip('`')

def beeld(g):
    im = Image.new('1', (16, 16), 1)
    im.putdata([0 if g[y][x] else 1 for y in range(16) for x in range(16)])
    return im

def main(S=4, C=8):
    os.makedirs(H + 'af', exist_ok=True)
    rij = list(soorten())
    F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; f = ImageFont.truetype(F, 12)
    cw, ch = 64 + 16 * S + 24, 82
    img = Image.new('RGB', (C * cw + 10, ((len(rij) + C - 1) // C) * ch + 10), (246, 242, 233)); d = ImageDraw.Draw(img)
    for k, (naam, pad) in enumerate(rij):
        stam = os.path.splitext(os.path.basename(pad))[0]
        vorm, maat = VORM[stam]
        if vorm == 'geen':
            g = teken(stam)
        else:
            g = VORMEN[vorm](maat)
        beeld(g).save(H + 'af/%s.png' % stam)
        x, y = 5 + (k % C) * cw, 5 + (k // C) * ch
        sp = Image.open(SPR + pad).crop((0, 0, 64, 64)).convert('RGBA')
        if Image.open(SPR + pad).mode == 'P':
            src = Image.open(SPR + pad).load(); a = sp.load()
            for yy in range(64):
                for xx in range(64):
                    if src[xx, yy] == 0: a[xx, yy] = (0, 0, 0, 0)
        img.paste(sp, (x, y), sp)
        b = beeld(g).convert('RGB').resize((16 * S, 16 * S), Image.NEAREST)
        img.paste(b, (x + 68, y)); d.rectangle((x + 68, y, x + 68 + 16 * S - 1, y + 16 * S - 1), outline=(190, 180, 160))
        d.text((x, y + 66), naam[:22], font=f, fill=(40, 35, 30))
    img.save(H + 'vel.png')
    print(len(rij), 'afdrukken')

if __name__ == '__main__':
    main()
