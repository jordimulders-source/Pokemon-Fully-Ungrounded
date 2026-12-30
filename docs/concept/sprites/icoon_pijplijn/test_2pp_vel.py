"""Vel test 2++ (ROUTES_TESTEN.md): per soort front | icoon (8x), bij Zapacha ook het goedgekeurde icoon; onderaan alle
vier op 1x (en 2x) tussen echte in-game iconen. python3 icoon_pijplijn/test_2pp_vel.py"""
import os, re, numpy as np, importlib.util as iu
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../..') + '/'; S = R + 'docs/concept/sprites/'
G = np.array([98, 156, 131], np.uint8)
def rgb(p, rows=32):
    im = Image.open(p); a = np.array(im)[:rows]; P = np.array(im.getpalette()[:48]).reshape(16, 3).astype(np.uint8)
    o = np.zeros(a.shape + (3,), np.uint8) + G; o[a > 0] = P[a[a > 0]]; return Image.fromarray(o)
def pal_van(sp):
    for f in os.listdir(R + 'src/data/pokemon/species_info'):
        t = open(R + 'src/data/pokemon/species_info/' + f).read(); i = t.find(f'[SPECIES_{sp.upper()}]')
        if i >= 0: j = t.find('iconPalIndex', i); return int(t[j:j + 60].split('=')[1].split(',')[0].split('?')[-1].split(':')[-1].strip().rstrip(','))
def echt(sp):
    im = Image.open(R + f'graphics/pokemon/{sp}/icon.png'); a = np.array(im)[:32]
    try: P = np.array([[int(v) for v in l.split()[:3]] for l in open(R + f'graphics/pokemon/icon_palettes/pal{pal_van(sp)}.pal').read().split('\n')[3:19]], np.uint8)
    except Exception: P = np.array(im.getpalette()[:48]).reshape(16, 3).astype(np.uint8)
    o = np.zeros((32, 32, 3), np.uint8) + G; o[a > 0] = P[a[a > 0]]; return Image.fromarray(o)
SOORTEN = [('Zapacha', 'zapacha/af/zapacha.png', 'zapacha/icoon/b2', 'zapacha/icoon/af/icon.png'),
           ('Coathief', 'coathief/af/coathief.png', 'coathief/icoon/b2', None),
           ('Princadee', 'princadee/af/princadee.png', 'princadee/icoon/b2', None),
           ('Kadabra (regional)', 'kadabra_regional/af/kadabra_regional.png', 'kadabra_regional/icoon/b2', None)]
W = 1200; RH = 300; vel = Image.new('RGB', (W, 20 + RH * 4 + 260), 'white'); d = ImageDraw.Draw(vel)
for k, (naam, fr, b2, af) in enumerate(SOORTEN):
    y = 10 + k * RH; rap = open(S + b2 + '/rapport.txt').read()
    d.text((10, y), naam, fill=0)
    f = Image.open(S + fr).convert('RGBA'); bg = Image.new('RGBA', f.size, tuple(G) + (255,)); bg.alpha_composite(f)
    vel.paste(bg.convert('RGB').resize((256, 256), 0), (10, y + 16)); d.text((280, y), 'icoon 2++ (8x)', fill=0)
    vel.paste(rgb(S + b2 + '/icon.png').resize((256, 256), 0), (280, y + 16))
    x = 550
    if af: d.text((x, y), 'goedgekeurd (8x)', fill=0); vel.paste(rgb(S + af).resize((256, 256), 0), (x, y + 16)); x += 270
    regels = [l for l in rap.split('\n') if l.startswith(('NEE', 'recht', 'C1 dunne', 'palet pal'))]
    for i, l in enumerate(regels[:12]): d.text((x, y + 16 + 14 * i), l[:95], fill=(160, 0, 0) if l.startswith('NEE') else 0)
y = 20 + RH * 4; d.text((10, y), 'op 1x en 2x tussen echte iconen (icon.png): raticate, yungoos, nickit, coalossal? nee: zie namen', fill=0)
BUREN = ['raticate', 'yungoos', 'nickit', 'pidgeot', 'fearow', 'kadabra', 'alakazam', 'skwovet', 'litten', 'rookidee']
rij = [('raticate',), ('yungoos',), ('Zapacha', 'zapacha/icoon/b2/icon.png'), ('nickit',), ('Coathief', 'coathief/icoon/b2/icon.png'),
       ('pidgeot',), ('Princadee', 'princadee/icoon/b2/icon.png'), ('fearow',), ('kadabra',), ('Kadabra r.', 'kadabra_regional/icoon/b2/icon.png'), ('alakazam',), ('skwovet',)]
ims = [echt(r[0]) if len(r) == 1 else rgb(S + r[1]) for r in rij]
strook = Image.new('RGB', (32 * len(ims), 32)); [strook.paste(im, (32 * i, 0)) for i, im in enumerate(ims)]
vel.paste(strook, (10, y + 20)); vel.paste(strook.resize((strook.width * 2, 64), 0), (10, y + 70))
for i, r in enumerate(rij): d.text((10 + 64 * i, y + 140), r[0][:10], fill=0)
d.rectangle([0, y + 10, 0, y + 10], fill=0); d.text((10, y), ' ' * 0, fill=0)
d.rectangle([10, y, W, y + 14], fill='white'); d.text((10, y), 'onder: op 1x en 2x tussen echte in-game iconen (icon.png)', fill=0)
vel.save(S + 'icoon_pijplijn/test_2pp_vel.png'); print('ok')
