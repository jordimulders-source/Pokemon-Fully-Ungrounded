"""Stap 3 van ICOON_WERKWIJZE: eerste kleurtabel (frontkleur -> icoonindex) voor half_icoon.py, via kleur.py
(goedgekeurde kleurvertaling: familie per tint, tinten op licht/donker-volgorde). Claude loopt de tabel daarna na
(hoofdkleur blijft, 2-3 tonen per deel, lijn 15/14) en past hem met de hand aan; niets aan de paletten veranderen.

python3 docs/concept/sprites/icoon_pijplijn/kleurtabel.py <front.png> <pal 0-5> [uit.png]
Drukt het blok "vast" af (plakken in kleurcfg.vast) en maakt optioneel een staalvel (frontkleur | icoonkleur, met aantal)."""
import os, sys, json, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kleur
fr = np.array(Image.open(sys.argv[1]).convert('RGBA'))[:64]; pal = int(sys.argv[2])
idx, _, _ = kleur.vertaal(fr, {'pal': pal, 'donker_marge': 90})
op = fr[..., 3] > 0; vast = {}; n = {}
for c, i in zip(fr[op][:, :3], idx[op]):
    k = kleur.key(c); vast.setdefault(k, int(i)); n[k] = n.get(k, 0) + 1
vast = dict(sorted(vast.items(), key=lambda t: -kleur.lum(np.array([[int(v) for v in t[0].split(',')]], float))[0]))
print(json.dumps(vast, indent=1))
if len(sys.argv) > 3:
    P = kleur.lpal(pal); W = Image.new('RGB', (260, 22 * len(vast)), (255, 255, 255)); d = ImageDraw.Draw(W)
    for r, (k, i) in enumerate(vast.items()):
        d.rectangle([0, r * 22, 40, r * 22 + 20], fill=tuple(int(v) for v in k.split(',')))
        d.rectangle([50, r * 22, 90, r * 22 + 20], fill=tuple(int(v) for v in P[i]))
        d.text((100, r * 22 + 4), f'{k} -> {i}  ({n[k]} px)', fill=0)
    W.save(sys.argv[3])
