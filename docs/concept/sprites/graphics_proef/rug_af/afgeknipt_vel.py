# Vel voor Jordi (20 dec): sterk afgeknipte ruggen. Per soort: front | goedgekeurd Gemini-beeld | rug nu (64x64).
import re, numpy as np
from PIL import Image, ImageDraw, ImageFont
from bouw import NAMEN, SP, KNIP
L = 'swablu_regional dustly pitaleap altaria_regional picaraio oricorio_cumbia buzzquito yakuray skinguin hitmonchan_regional lunacrim'.split()
C = 256; F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
def wit(pad):
    im = Image.open(pad)
    if im.mode == 'P':
        p = im.getpalette(); p[0:3] = [255, 255, 255]; im.putpalette(p)
    return im.convert('RGB')
W = 3 * (C + 14) + 10; Hr = C + 30
img = Image.new('RGB', (2 * W, 40 + ((len(L) + 1) // 2) * Hr), (206, 226, 206)); d = ImageDraw.Draw(img)
d.text((10, 10), 'Sterk afgeknipte ruggen: front | goedgekeurd Gemini-beeld | rug nu. Welke moeten opnieuw?', font=F, fill=(20, 20, 20))
for k, s in enumerate(L):
    x0 = (k % 2) * W + 10; y0 = 40 + (k // 2) * Hr
    fr = wit(SP + re.findall(r'`([^`]+af/' + s + r'\.png)`', NAMEN)[0]).crop((0, 0, 64, 64)).resize((C, C), 0)
    g = Image.open('gemini/%s.png' % s).convert('RGB').resize((C, C))
    r = wit('%s.png' % s).resize((C, C), 0)
    for j, (lab, im) in enumerate((('front', fr), ('Gemini', g), ('rug nu' + (' (knip %d rijen)' % KNIP[s] if s in KNIP else ''), r))):
        x = x0 + j * (C + 14); img.paste(im, (x, y0 + 22)); d.rectangle((x, y0 + 22, x + C - 1, y0 + 21 + C), outline=(120, 140, 120))
        d.text((x, y0 + 2), (s + ': ' if j == 0 else '') + lab, font=F, fill=(20, 20, 20))
img.save('afgeknipt_vel.png'); print(img.size)
