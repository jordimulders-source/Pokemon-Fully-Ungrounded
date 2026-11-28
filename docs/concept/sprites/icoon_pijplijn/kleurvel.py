"""Kleurvel voor de ijking van kleur.py: Zapacha-overworld (zijframe) | kleur.py | o1 (dichtstbijzijnde kleur) | goedgekeurd icoon.
python3 icoon_pijplijn/kleurvel.py   (vanuit docs/concept/sprites) -> viscacha/icoon/o2/"""
import sys; sys.path.insert(0, 'icoon_pijplijn'); import kleur, numpy as np
from PIL import Image, ImageDraw
O = 'viscacha/icoon/o2/'
src = Image.open('viscacha/overworld/gemini_route/af/overworld.png'); src.info['transparency'] = 0
rgba = np.array(src.convert('RGBA')); zij = rgba[:, 128:160]
idx, p, rap = kleur.vertaal(zij); kleur.bewaar(idx, p, O + 'zijframe_kleur.png'); open(O + 'kleur_rapport.txt', 'w').write(rap + '\n')
idx, pa, _ = kleur.vertaal(rgba); kleur.bewaar(idx, pa, O + 'overworld_kleur.png')
def rg(p, box=None):
    im = Image.open(p); im.info['transparency'] = 0; im = im.convert('RGBA'); return im.crop(box) if box else im
items = [('overworld (bron)', Image.fromarray(zij)), ('kleur.py (nieuw)', rg(O + 'zijframe_kleur.png')),
         ('o1: dichtstbijzijnde kleur', rg('viscacha/icoon/o1/icon.png', (0, 0, 32, 32))), ('goedgekeurd icoon', rg('viscacha/icoon/af/icon.png', (0, 0, 32, 32)))]
Z, T, G = 8, 24, 16; bg = (98, 156, 131, 255)
v = Image.new('RGBA', (len(items) * (32 * Z + G) + G, T + 32 * Z + G + T + 128 + G), (255, 255, 255, 255)); d = ImageDraw.Draw(v)
for i, (t, im) in enumerate(items):
    x = G + i * (32 * Z + G); d.text((x, 6), t, fill=(0, 0, 0, 255))
    tile = Image.new('RGBA', (32 * Z, 32 * Z), bg); tile.alpha_composite(im.resize((32 * Z, 32 * Z), 0)); v.paste(tile, (x, T))
y = T + 32 * Z + G; d.text((G, y + 6), 'overige overworldframes, 4x: links bron, rechts kleur.py', fill=(0, 0, 0, 255))
for k, im in enumerate([Image.fromarray(rgba), rg(O + 'overworld_kleur.png')]):
    tile = Image.new('RGBA', (384, 128), bg); tile.alpha_composite(im.crop((0, 0, 96, 32)).resize((384, 128), 0)); v.paste(tile, (G + k * 400, y + T))
v.save(O + 'kleurvel.png'); print(rap)
