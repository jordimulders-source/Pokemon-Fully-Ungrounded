"""Stap 3: losse bruine pixel op de lichtkant van L4 (aansluiting buiklijn) -> selout rood 3; daarna eindbestanden."""
import numpy as np
from PIL import Image
a = np.load('../stap2_idx.npy'); b = a.copy()
r9 = np.array(Image.open('../../r9/sprite.png'))
pal = Image.open('../../r9/sprite.png').getpalette()
assert b[29, 36] == 10; b[29, 36] = 3
im = Image.fromarray(b, 'P'); im.putpalette(pal); im.save('../sprite.png', transparency=0)
np.save('../sprite_idx.npy', b)
im = Image.open('../sprite.png').convert('RGBA')
im.resize((512, 512), Image.NEAREST).save('../sprite_8x.png')
# controles
for c in (14,):
    for y in range(63):
        for x in range(63):
            if (b[y:y+2, x:x+2] == c).all(): print('zwart 2x2', x, y)
print('kleuren gebruikt:', len(set(b.flatten().tolist())), '(incl. transparant)')
print('alpha-silhouet verschil t.o.v. r9:', int(((r9 > 0) != (b > 0)).sum()), 'px')
d = r9 != b
zones = {'kop/lijf (rij<=27)': (0, 28), 'bovenpoten+knieen (28-36)': (28, 37), 'onderpoten (37-55)': (37, 56), 'voeten (56-63)': (56, 64)}
for k, (y0, y1) in zones.items(): print(f'{k}: {int(d[y0:y1].sum())} px')
print('totaal:', int(d.sum()), 'px')
