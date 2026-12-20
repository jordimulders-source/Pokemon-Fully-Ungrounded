# A/B (Jordi 20 dec: "doe een a/b test met cuyby en de anderen"; "als je ze kleiner wil kan je evt de onderkant eraf knippen").
# A = rug nu, B = onderkant eraf tot oppervlak rug <= 1,85x de front (gen 1-3 p90). Uit: ab/<stam>_B.png + ab/vel.png.
import os, re, numpy as np
from PIL import Image, ImageDraw, ImageFont
from bouw import bouw, NAMEN, SP
L = 'cuyby baltoy_regional oddish_regional hummlet swablu_regional glyptot'.split()
os.makedirs('ab', exist_ok=True)
def fpad(s): return SP + re.findall(r'`([^`]+af/' + s + r'\.png)`', NAMEN)[0]
def wit(pad):
    im = Image.open(pad); p = im.getpalette(); p[0:3] = [255, 255, 255]; im.putpalette(p); return im.convert('RGB').crop((0, 0, 64, 64))
C = 256; F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
W = 3 * (C + 14) + 10; Hr = C + 30
img = Image.new('RGB', (2 * W, 40 + 3 * Hr), (206, 226, 206)); d = ImageDraw.Draw(img)
d.text((10, 10), 'A = rug nu, B = onderkant eraf geknipt (oppervlak <= 1,85x front; gen 1-3: mediaan 1,34, max 2,49)', font=F, fill=(20, 20, 20))
for i, s in enumerate(L):
    fo = (np.array(Image.open(fpad(s)))[:64] != 0).sum(); h = 63 - int(np.where(np.array(Image.open(s + '.png')) != 0)[0].min()) + 1
    for k in range(h, 10, -1):
        out = bouw(s, uit='ab/%s_B.png' % s, acht='ab/8x/%s_B.png' % s, knip=k, midden=False)
        if (out != 0).sum() / fo <= 1.85: break
    ra = (np.array(Image.open(s + '.png')) != 0).sum() / fo; rb = (out != 0).sum() / fo
    print(s, 'rijen', h, '->', k, 'opp %.2f -> %.2f' % (ra, rb))
    x0 = (i % 2) * W + 10; y0 = 40 + (i // 2) * Hr
    for j, (lab, pad) in enumerate((('front', fpad(s)), ('A %.2f' % ra, s + '.png'), ('B %.2f (%d rijen)' % (rb, k), 'ab/%s_B.png' % s))):
        x = x0 + j * (C + 14); img.paste(wit(pad).resize((C, C), 0), (x, y0 + 22)); d.rectangle((x, y0 + 22, x + C - 1, y0 + 21 + C), outline=(120, 140, 120))
        d.text((x, y0 + 2), (s + ': ' if j == 0 else '') + lab, font=F, fill=(20, 20, 20))
img.save('ab/vel.png')
