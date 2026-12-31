#!/usr/bin/env python3
"""Zet de galerij met gevechtsachtergronden klaar om te publiceren.
Gebruik: python3 tools/grounded/achtergrond_app/klaarzetten.py <uitmap>
Bron: lijst.json hier (plekken en versies) en docs/concept/gevechtsachtergronden/r6/data. Een plek is 'af' als alle versies er zijn."""
import json, os, shutil, sys
from PIL import Image
HIER = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HIER, '../../..'); B = R + '/docs/concept/gevechtsachtergronden/r6'; U = sys.argv[1]
for d in ('data', 'kaart'): os.makedirs(f'{U}/{d}', exist_ok=True)
l = json.load(open(HIER + '/lijst.json'))
for p in l:
    p['af'] = all(os.path.exists(f'{B}/data/{v}.json') for v in p['v'])
    if p['af']:
        for v in p['v'] + ([p['rust']] + [b[0] for b in p['reeks']] if p.get('reeks') else []): shutil.copy(f'{B}/data/{v}.json', f'{U}/data/{v}.json')
    if p['kaart']: shutil.copy(f"{B}/kaart/{p['kaart']}.png", f"{U}/kaart/{p['kaart']}.png")
json.dump(l, open(U + '/lijst.json', 'w'), ensure_ascii=False, indent=0)
shutil.copy(HIER + '/index.html', U + '/index.html')
for naam, bron in (('voor', 'hoatoxin/anim_front'), ('achter', 'glyptitan/back')):
    i = Image.open(f'{R}/graphics/pokemon/{bron}.png').crop((0, 0, 64, 64)); soort = bron.split('/')[0]
    pal = [int(v) for r in open(f'{R}/graphics/pokemon/{soort}/normal.pal').read().split('\n')[3:19] for v in r.split()]
    i.putpalette(pal + [0] * (768 - len(pal))); i.info.pop('transparency', None); i.save(f'{U}/{naam}.png', transparency=0)
print(sum(p['af'] for p in l), 'van', len(l), 'af')
