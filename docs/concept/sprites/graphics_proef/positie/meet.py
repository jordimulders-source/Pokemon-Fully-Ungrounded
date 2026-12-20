#!/usr/bin/env python3
"""Gevechtspositie per soort (NAMEN.md): frontPicYOffset/backPicYOffset = lege rijen onder de sprite
(geijkt op de expansion: bij alle gen 1/3-soorten precies gelijk), frontPicSize/backPicSize = bbox
op 8 px afgerond, enemyMonElevation uit ZWEVERS. Schrijft positie.tsv en vel.png (gevechtsproef)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R = os.path.abspath(H + '../../../../..') + '/'
SPR = R + 'docs/concept/sprites/'
RUG = SPR + 'graphics_proef/rug_af/'
sys.path.insert(0, H)
from zwevers import ZWEVERS

def soorten():
    for r in open(R + 'docs/concept/NAMEN.md', encoding='utf-8'):
        if r.startswith('| ') and not r.startswith('| Naam'):
            c = [x.strip() for x in r.strip().strip('|').split('|')]
            yield c[0].replace('"', ''), c[3].strip('`')

def dekking(im, top):
    px = im.load(); P = im.mode == 'P'
    pts = [(x, y - top) for y in range(top, top + 64) for x in range(64)
           if (px[x, y] != 0 if P else px[x, y][3] > 0)]
    return pts

def maat(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    r8 = lambda v: min(64, (v + 7) // 8 * 8)
    return 63 - max(ys), r8(max(xs) - min(xs) + 1), r8(max(ys) - min(ys) + 1)

def frames(pad):
    im = Image.open(pad)
    if im.mode != 'P': im = im.convert('RGBA')
    tops = [0, 64] if im.size[1] >= 128 else [0]
    return im, tops

def main():
    rijen = []
    for naam, pad in soorten():
        im, tops = frames(SPR + pad)
        pts = sum((dekking(im, t) for t in tops), [])
        fy, fw, fh = maat(pts)
        stam = os.path.splitext(os.path.basename(pad))[0]
        rp = RUG + stam + '.png'
        if os.path.exists(rp):
            ri = Image.open(rp); ri = ri if ri.mode == 'P' else ri.convert('RGBA')
            by, bw, bh = maat(dekking(ri, 0))
        else:
            by = bw = bh = None
        top = min(p[1] for p in pts)  # lege rijen boven de sprite (beide frames)
        el = min(ZWEVERS.get(stam, 0), top + fy) if stam in ZWEVERS else 0
        if stam in ZWEVERS: el = max(el, 4)
        rijen.append((naam, stam, fy, fw, fh, by, bw, bh, el))
    with open(H + 'positie.tsv', 'w') as f:
        f.write('naam\tstam\tfrontPicYOffset\tfrontPicSize\tbackPicYOffset\tbackPicSize\tenemyMonElevation\n')
        for n, s, fy, fw, fh, by, bw, bh, el in rijen:
            f.write('%s\t%s\t%d\tMON_COORDS_SIZE(%d, %d)\t%s\t%s\t%d\n' % (n, s, fy, fw, fh,
                    '-' if by is None else by, '-' if by is None else 'MON_COORDS_SIZE(%d, %d)' % (bw, bh), el))
    vel(rijen)
    print(len(rijen), 'soorten;', sum(1 for r in rijen if r[5] is None), 'zonder rug')

def vel(rijen, S=2, C=8):
    """Gevechtsproef: front op de vijandpositie (64x64-vak, onderkant + yOffset + elevation) boven een
    platform-ellips, zoals in de game; rug op de spelerpositie."""
    F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    f = ImageFont.truetype(F, 13)
    cw, ch = 64 * S * 2 + 30, 64 * S + 48
    W = C * cw; Hh = ((len(rijen) + C - 1) // C) * ch
    img = Image.new('RGB', (W, Hh), (214, 232, 214)); d = ImageDraw.Draw(img)
    for k, (n, s, fy, fw, fh, by, bw, bh, el) in enumerate(rijen):
        x0 = (k % C) * cw; y0 = (k // C) * ch
        d.rectangle((x0 + 2, y0 + 2, x0 + cw - 2, y0 + ch - 2), outline=(160, 180, 160))
        # front: in de game staat de sprite in een 64x64-vak; yOffset schuift hem omlaag, elevation omhoog
        pad = [p for nm, p in soorten() if nm == n][0]
        im, tops = frames(SPR + pad)
        fr = im.crop((0, 0, 64, 64)).convert('RGBA')
        if im.mode == 'P':
            a = fr.load(); src = im.load()
            for yy in range(64):
                for xx in range(64):
                    if src[xx, yy] == 0: a[xx, yy] = (0, 0, 0, 0)
        grond = y0 + 20 + 64 * S  # grondlijn van het platform
        d.ellipse((x0 + 8, grond - 10, x0 + 8 + 64 * S, grond + 6), fill=(190, 205, 160))
        fr = fr.resize((64 * S, 64 * S), Image.NEAREST)
        img.paste(fr, (x0 + 8, y0 + 20 + (fy - el) * S), fr)
        if el:
            d.ellipse((x0 + 8 + 40, grond - 6, x0 + 8 + 64 * S - 40, grond + 2), fill=(120, 130, 110))
        if by is not None:
            ri = Image.open(RUG + s + '.png').convert('RGBA').resize((64 * S, 64 * S), Image.NEAREST)
            img.paste(ri, (x0 + 18 + 64 * S, y0 + 20 + by * S), ri)
        d.text((x0 + 6, y0 + 4), '%s  y%d%s' % (n, fy, ' zweeft %d' % el if el else ''), font=f, fill=(30, 30, 30))
    img.save(H + 'vel.png')

if __name__ == '__main__':
    main()
