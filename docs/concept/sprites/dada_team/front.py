"""Gemini-front (1024x1024, raster 16) -> 64x64 met palet. python3 front.py <bron> <doel>: neemt elke modelpixel over, voegt bijna-gelijke kleuren samen."""
import sys, collections
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(int); s = im.width / 64
g = np.zeros((64, 64, 3), int); spreiding = []
for y in range(64):
    for x in range(64):
        b = a[int(y*s+s*.25):int(y*s+s*.75), int(x*s+s*.25):int(x*s+s*.75)].reshape(-1, 3)
        g[y, x] = np.median(b, axis=0); spreiding.append(b.std(axis=0).max())
bg = g[0, 0]
mask = np.abs(g - bg).max(axis=2) > 40
tel = collections.Counter(tuple(c) for c in g[mask])
groepen = []
for c, n in tel.most_common():
    for q in groepen:
        if max(abs(c[i] - q[0][i]) for i in range(3)) <= 22: q[1].append((c, n)); break
    else: groepen.append((c, [(c, n)]))
print('raster', s, 'onzuivere vakken (std>20):', sum(v > 20 for v in spreiding))
print('kleuren', [(q[0], sum(n for _, n in q[1])) for q in groepen])
assert len(groepen) <= 15
rep = {c: i + 1 for i, q in enumerate(groepen) for c, _ in q[1]}
uit = Image.new('P', (64, 64)); pal = [152, 208, 160]
for q in groepen: pal += [min(255, round(v / 8) * 8) for v in q[0]]
uit.putpalette(pal + [0] * (768 - len(pal)))
for y in range(64):
    for x in range(64):
        if mask[y, x]: uit.putpixel((x, y), rep[tuple(g[y, x])])
uit.save(sys.argv[2], transparency=0)
ys, xs = np.where(mask); print('vak', xs.min(), ys.min(), xs.max(), ys.max(), 'hoog', ys.max() - ys.min() + 1)
