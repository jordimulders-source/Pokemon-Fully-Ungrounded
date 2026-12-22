#!/usr/bin/env python3
"""Keuzevel wolkjes Storm Front: bestaande wolken (niet zelf getekend), omgekleurd naar onweer, in een gevechtsbeeld.
Gebruik (vanuit de repo): python3 docs/concept/moves/storm_front/wolkkeuze/maak_vel.py"""
from PIL import Image, ImageDraw, ImageFont, ImageSequence
D = 'docs/concept/moves/storm_front/'
S = 'graphics/battle_anims/sprites/'
def kleur(f, box, tinten):
    """Kleurt op volgorde van helderheid om; tinten = donker naar licht."""
    i = Image.open(f).crop(box); rgb = i.convert('RGB'); uit = Image.new('RGBA', i.size)
    lum = lambda c: c[0] * 3 + c[1] * 6 + c[2]
    pix = [(x, y) for y in range(i.height) for x in range(i.width) if i.getpixel((x, y))]
    ls = sorted({lum(rgb.getpixel(p)) for p in pix})
    for p in pix:
        k = ls.index(lum(rgb.getpixel(p))) / max(1, len(ls) - 1) * (len(tinten) - 1)
        uit.putpixel(p, tinten[round(k)] + (255,))
    return uit.crop(uit.getbbox())
GRIJS = [(40, 44, 60), (72, 78, 98), (104, 112, 134), (140, 150, 170), (180, 190, 206), (216, 224, 234)]
BLAUW = [(28, 48, 80), (52, 84, 124), (80, 124, 164), (120, 168, 200), (164, 206, 226), (208, 236, 246)]
OPT = [
    ('A  Ronde pluiswolk (uit Game Freaks move-animaties), onweersgrijs', [kleur(S + 'pink_cloud.png', (0, 0, 32, 32), GRIJS)]),
    ('B  Zelfde pluiswolk, in het blauw van Altaria', [kleur(S + 'pink_cloud.png', (0, 0, 32, 32), BLAUW)]),
    ('C  Platte sliertwolk (Mist van Game Freak), effen', [kleur(S + 'mist_cloud.png', (0, 0, 32, 16), [(92, 104, 132)]), kleur(S + 'mist_cloud.png', (0, 16, 32, 32), [(92, 104, 132)])]),
    ('D  Stoomwolk uit Sauna Session, onweersgrijs', [kleur(S + 'fu_sauna_steam.png', (0, 32, 32, 64), GRIJS), kleur(S + 'fu_sauna_steam.png', (0, 64, 32, 96), GRIJS)]),
]
LOS = [(-50, 4), (48, 8), (-20, -8), (26, -6)]
SAMEN = [(-17, 2), (17, 2), (-7, -5), (9, -5)]
bg = [f.convert('RGB').resize((240, 160), 0) for f in ImageSequence.Iterator(Image.open(D + 'r2/storm_front.gif'))][0].crop((0, 0, 240, 112))
font = ImageFont.load_default(16)
v = Image.new('RGB', (1130, 4 * 380), (245, 245, 245)); d = ImageDraw.Draw(v)
for n, (naam, w) in enumerate(OPT):
    y0 = n * 380; d.text((10, y0 + 8), naam, fill=0, font=font)
    for k, plek in enumerate((LOS, SAMEN)):
        b = bg.copy()
        if k: b = Image.blend(b, Image.new('RGB', b.size, (32, 48, 88)), .35)
        for i in (2, 3, 0, 1):
            s = w[i % len(w)]; b.paste(s, (177 + plek[i][0] - s.width // 2, 19 + plek[i][1] - s.height // 2), s)
        v.paste(b.crop((60, 0, 240, 112)).resize((540, 336), 0), (10 + 560 * k, y0 + 32))
v.save(D + 'wolkkeuze/wolkkeuze.png')
