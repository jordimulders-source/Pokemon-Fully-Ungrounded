#!/usr/bin/env python3
"""Vel met de eigen sporen (tekens.py) per soort, naast Magnemite, Magneton en Dusclops als voorbeeld."""
import os
from PIL import Image, ImageDraw, ImageFont
import maak
from tekens import TEKEN

def main(S=5, C=6):
    F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; f = ImageFont.truetype(F, 12)
    fb = ImageFont.truetype(F.replace('.ttf', '-Bold.ttf'), 17)
    rij = [(n, p) for n, p in maak.soorten() if os.path.splitext(os.path.basename(p))[0] in TEKEN]
    cw, ch = 64 + 16 * S + 26, 16 * S + 34
    img = Image.new('RGB', (C * cw + 10, 50 + ch + 10 + ((len(rij) + C - 1) // C) * ch), (246, 242, 233)); d = ImageDraw.Draw(img)
    d.text((10, 10), 'Afdrukken van het deel dat de grond raakt (zwevers: klein teken); bovenaan de Gen 3-voorbeelden', font=fb, fill=(50, 40, 35))
    for k, s in enumerate(['magnemite', 'magneton', 'dusclops']):
        x, y = 10 + k * cw, 44
        im = Image.open(maak.R + 'graphics/pokemon/%s/footprint.png' % s); px = im.load()
        b = Image.new('RGB', (16, 16), 'white'); b.putdata([(30, 30, 30) if px[xx, yy] else (255, 255, 255) for yy in range(16) for xx in range(16)])
        sp = Image.open(maak.R + 'graphics/pokemon/%s/anim_front_gba.png' % s).crop((0, 0, 64, 64)).convert('RGBA')
        bg = sp.getpixel((0, 0)); sp.putdata([(0, 0, 0, 0) if c == bg else c for c in sp.getdata()])
        img.paste(sp, (x, y), sp); img.paste(b.resize((16 * S, 16 * S), Image.NEAREST), (x + 68, y))
        d.text((x, y + 16 * S + 2), s.capitalize() + ' (Gen 3)', font=f, fill=(80, 80, 80))
    for k, (naam, pad) in enumerate(rij):
        stam = os.path.splitext(os.path.basename(pad))[0]
        x, y = 10 + (k % C) * cw, 44 + ch + 10 + (k // C) * ch
        sp = Image.open(maak.SPR + pad).crop((0, 0, 64, 64))
        a = sp.convert('RGBA')
        if sp.mode == 'P':
            src = sp.load(); aa = a.load()
            for yy in range(64):
                for xx in range(64):
                    if src[xx, yy] == 0: aa[xx, yy] = (0, 0, 0, 0)
        img.paste(a, (x, y), a)
        b = maak.beeld(maak.teken(stam)).convert('RGB').resize((16 * S, 16 * S), Image.NEAREST)
        img.paste(b, (x + 68, y)); d.rectangle((x + 68, y, x + 67 + 16 * S, y + 16 * S - 1), outline=(190, 180, 160))
        d.text((x, y + 16 * S + 2), naam[:20], font=f, fill=(40, 35, 30))
        d.text((x, y + 16 * S + 16), TEKEN[stam][0][:26], font=f, fill=(110, 90, 70))
    img.save(maak.H + 'sporen.png')

main()
