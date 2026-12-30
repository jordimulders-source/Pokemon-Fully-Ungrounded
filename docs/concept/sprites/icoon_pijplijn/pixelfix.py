"""Gelogde pixelfixes op frame 1 van een icoon, daarna frame 2 opnieuw met frame2.py (zoals princadee/icoon/h_ijk2/fix.py).
python3 pixelfix.py <fixes.json>   fixes.json: {"bron": "<icon.png>", "uit": "<map>", "fixes": [[x, y, index, "reden"], ...]}
Paden t.o.v. de repo-root. Schrijft icon.png, icon_anim.gif en pixelfixes.txt in "uit"."""
import os, sys, json, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import frame2
R = os.path.abspath(H + '/../../../..') + '/'
cfg = json.load(open(sys.argv[1])); U = R + cfg['uit'] + '/'; os.makedirs(U, exist_ok=True)
im = Image.open(R + cfg['bron']); pal = im.getpalette(); f1 = np.array(im)[:32].copy(); LOG = []
for x, y, v, r in cfg['fixes']: LOG.append(f'({x},{y}) {f1[y, x]:x} -> {v:x}: {r}'); f1[y, x] = v
f2 = frame2.maak(f1)
out = Image.fromarray(np.vstack([f1, f2]), 'P'); out.putpalette(pal); out.save(U + 'icon.png', transparency=0)
fr = [Image.fromarray(f, 'P') for f in (f1, f2)]
for f in fr: f.putpalette(pal)
fr[0].save(U + 'icon_anim.gif', save_all=True, append_images=[fr[1]], duration=400, loop=0, transparency=0, disposal=2)
open(U + 'pixelfixes.txt', 'w').write('\n'.join(LOG) + '\n'); print('\n'.join(LOG))
