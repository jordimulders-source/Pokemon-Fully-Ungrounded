"""Patroonstalen dadaistisch team: A = ringen om elkaar heen, B = stippen die vanuit het midden groter worden."""
import math
from PIL import Image, ImageDraw, ImageFont
W, Z = (245, 243, 235), (24, 22, 30)

def ringen(n, dikte):
    im = Image.new('RGB', (n, n), W); c = (n - 1) / 2
    for y in range(n):
        for x in range(n):
            if int(math.hypot(x - c, y - c) / dikte) % 2 == 0: im.putpixel((x, y), Z)
    return im

def stippen(n, basis):
    s = 8; g = Image.new('RGB', (n * s, n * s), W); d = ImageDraw.Draw(g); c = n * s / 2
    r, straal = 0.0, basis
    while r < n * s:
        aantal = 1 if r == 0 else max(6, int(2 * math.pi * r / (straal * 3)))
        for i in range(aantal):
            a = 2 * math.pi * i / aantal + r
            x, y = c + r * math.cos(a), c + r * math.sin(a)
            d.ellipse((x - straal, y - straal, x + straal, y + straal), fill=Z)
        nieuw = straal * 1.4; r += (straal + nieuw) * 1.35; straal = nieuw
    return g.resize((n, n), Image.LANCZOS).convert('L').point(lambda v: 255 if v > 128 else 0).convert('RGB')

vel = Image.new('RGB', (900, 560), (120, 150, 130)); d = ImageDraw.Draw(vel)
f = ImageFont.load_default(22)
for i, (t, fn, p) in enumerate([('A: ringen om elkaar heen', ringen, (3, 2)), ('B: stippen die groter worden', stippen, (10, 8))]):
    x = 30 + i * 440
    d.text((x, 20), t, font=f, fill='white')
    vel.paste(fn(64, p[0]).resize((384, 384), Image.NEAREST), (x, 60))
    d.text((x, 470), 'overworldmaat (16 px):', font=f, fill='white')
    vel.paste(fn(16, p[1]).resize((64, 64), Image.NEAREST), (x + 300, 465))
vel.save('docs/concept/sprites/dada_team/patronen_r1.png')
