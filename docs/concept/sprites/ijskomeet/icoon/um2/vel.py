"""Vel voor Jordi: front | um1 | um2 frame 1 en 2 op 8x; daaronder um2 op 1x tussen echte in-game iconen op groen."""
import os, sys
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../../../..') + '/'
D = R + 'docs/concept/sprites/ijskomeet/'
uit = sys.argv[1] if len(sys.argv) > 1 else D + 'icoon/um2/vel.png'
G = (110, 190, 160, 255); Z = 8
def rgba(pad, box):
    im = Image.open(pad); m = im.convert('P') if im.mode == 'P' else None
    a = im.convert('RGBA').crop(box)
    if m is not None:
        import numpy as np; mk = Image.fromarray(((np.array(m.crop(box)) > 0) * 255).astype('uint8'), 'L'); a.putalpha(mk)
    return a
fr = Image.open(D + 'af/ijskomeet.png').convert('RGBA')
u1 = rgba(D + 'icoon/um1/icon.png', (0, 0, 32, 64)); u2 = rgba(D + 'icoon/um2/icon.png', (0, 0, 32, 64))
tegels = [('front', fr.resize((256, 256), 0)), ('um1', u1.crop((0, 0, 32, 32)).resize((256, 256), 0)),
          ('afgewerkt frame 1', u2.crop((0, 0, 32, 32)).resize((256, 256), 0)), ('afgewerkt frame 2', u2.crop((0, 32, 32, 64)).resize((256, 256), 0))]
REF = ['cryogonal', 'glalie', 'eiscue', 'vanillish', 'lunatone', 'solrock', 'minior', 'staryu', 'beldum', 'bronzor', 'snorunt', 'spheal']
W = 4 * 272 + 16; v = Image.new('RGBA', (W, 256 + 40 + 120), (235, 235, 235, 255)); d = ImageDraw.Draw(v)
for n, (t, im) in enumerate(tegels):
    x = 16 + n * 272; v.paste(Image.new('RGBA', (256, 256), G), (x, 24)); v.paste(im, (x, 24), im); d.text((x, 6), t, fill=(0, 0, 0))
rij = Image.new('RGBA', ((len(REF) + 1) * 34 + 4, 36), G); ic = [rgba(f'{R}graphics/pokemon/{s}/icon.png', (0, 0, 32, 32)) for s in REF]
ic.insert(len(ic) // 2, u2.crop((0, 0, 32, 32)))
for n, im in enumerate(ic): rij.paste(im, (4 + n * 34, 2), im)
y = 24 + 256 + 24; d.text((16, y - 16), '1x tussen echte iconen (Cryomet in het midden); rechts dezelfde rij op 2x', fill=(0, 0, 0))
v.paste(rij, (16, y)); r2 = rij.resize((rij.width * 2, 72), 0)
if 16 + rij.width + 16 + r2.width <= W: v.paste(r2, (16 + rij.width + 16, y))
else: v.paste(r2.crop((0, 0, W - rij.width - 48, 72)), (16 + rij.width + 16, y))
v.save(uit); print(uit)
