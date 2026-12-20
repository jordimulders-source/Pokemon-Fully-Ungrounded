#!/usr/bin/env python3
"""Eigen voetafdrukken naast een rij bestaande Gen 1-3-afdrukken (zelfde schaal), om consistentie te zien."""
import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R = os.path.abspath(H + '../../../../..') + '/'
BESTAAND = ['bulbasaur', 'charmander', 'pikachu', 'vulpix', 'meowth', 'growlithe', 'ponyta', 'rapidash', 'tauros',
            'eevee', 'pidgey', 'spearow', 'doduo', 'farfetchd', 'rattata', 'sandshrew', 'cyndaquil', 'totodile',
            'sentret', 'mareep', 'aipom', 'teddiursa', 'houndour', 'phanpy', 'stantler', 'skitty', 'zigzagoon',
            'taillow', 'poochyena', 'shroomish', 'slakoth', 'absol', 'torchic', 'mudkip', 'zangoose', 'spinda',
            'camerupt', 'swablu', 'seviper', 'snorunt']
EIGEN = ['palpaca', 'cholucha', 'bandolingo', 'vigiloot', 'kiskiddo', 'sunperor', 'zapacha', 'mosaguar', 'gnomad', 'ludicolo_gaucho']

def plaatje(pad, S):
    s = Image.open(pad).convert('L'); px = s.load()
    im = Image.new('RGB', (16, 16), (255, 255, 255))
    im.putdata([(30, 30, 30) if (px[x, y] < 128 if '/af/' in pad else Image.open(pad).getpixel((x, y))) else (255, 255, 255)
                for y in range(16) for x in range(16)])
    return im.resize((16 * S, 16 * S), Image.NEAREST)

def main(S=6, C=10):
    F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    f = ImageFont.truetype(F, 13); fb = ImageFont.truetype(F.replace('.ttf', '-Bold.ttf'), 18)
    cw, ch = 16 * S + 16, 16 * S + 26
    rijen = 1 + (len(BESTAAND) + C - 1) // C
    img = Image.new('RGB', (C * cw + 20, 60 + rijen * ch + 40), (246, 242, 233)); d = ImageDraw.Draw(img)
    d.text((10, 10), 'Nieuwe voetafdrukken (boven, rood kader) naast bestaande Gen 1-3-afdrukken', font=fb, fill=(50, 40, 35))
    for k, n in enumerate(EIGEN):
        x, y = 10 + k * cw, 50
        img.paste(plaatje(H + 'af/%s.png' % n, S), (x, y)); d.rectangle((x - 2, y - 2, x + 16 * S + 1, y + 16 * S + 1), outline=(200, 40, 40), width=2)
        d.text((x, y + 16 * S + 4), n.replace('_gaucho', '').capitalize(), font=f, fill=(150, 30, 30))
    for k, n in enumerate(BESTAAND):
        x, y = 10 + (k % C) * cw, 50 + ch + 20 + (k // C) * ch
        img.paste(plaatje(R + 'graphics/pokemon/%s/footprint.png' % n, S), (x, y))
        d.text((x, y + 16 * S + 4), n.capitalize(), font=f, fill=(50, 50, 50))
    img.save(H + 'vergelijk.png')

main()
