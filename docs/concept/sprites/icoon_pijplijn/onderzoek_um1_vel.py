"""Vel voor ONDERZOEK_ICOON_UIT_MODEL.md: per proefsoort front | Gemini-bronmodel | icoon uit de front | icoon uit
het model (8x), onderaan alle proeficonen op 1x en 2x tussen echte in-game iconen op icoongroen (110,190,160).
python3 onderzoek_um1_vel.py"""
import os, json, numpy as np
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/../'; R = os.path.abspath(H + '/../../../..') + '/'
G = (110, 190, 160)
L = [('coathief', 'Coathief'), ('mr_prime', 'Mr. Prime'), ('dundragoon', 'Dundragoon'), ('ijskomeet', 'Cryomet'),
     ('capybarrel', 'Capybarrel'), ('hatun_runa', 'Kiskiddo')]
ECHT = ['zigzagoon', 'nickit', 'mr_mime', 'mr_rime', 'dunsparce', 'cryogonal', 'solrock', 'lunatone', 'bidoof',
        'mudbray', 'pidgeotto', 'taillow', 'fletchinder', 'staravia']
def pal_van(sp):
    for f in sorted(os.listdir(R + 'src/data/pokemon/species_info')):
        if not f.startswith('gen_'): continue
        t = open(R + 'src/data/pokemon/species_info/' + f).read(); i = t.find(f'[SPECIES_{sp.upper()}]')
        if i < 0: continue
        j = t.find('iconPalIndex', i); v = t[j:t.find(',', j)].split('=')[1]
        return int(v.split(':')[1]) if '?' in v else int(v)
def echt(sp):
    im = Image.open(R + f'graphics/pokemon/{sp}/icon.png'); p = open(R + f'graphics/pokemon/icon_palettes/pal{pal_van(sp)}.pal').read().split('\n')[3:19]
    im.putpalette(sum([[int(v) for v in l.split()[:3]] for l in p], []) + [0] * 720); a = np.array(im)[:32]; rgba = np.array(im.convert('RGBA'))[:32]; rgba[..., 3] = np.where(a > 0, 255, 0); return Image.fromarray(rgba)
def eigen(p): return Image.open(p).convert('RGBA').crop((0, 0, 32, 32))
B = 256; W = Image.new('RGB', (4 * (B + 8) + 8, 40 + len(L) * (B + 30) + 200), G); d = ImageDraw.Draw(W)
for j, t in enumerate(['front (4x)', 'Gemini-bronmodel', 'icoon uit de front (8x)', 'icoon uit het model (8x)']):
    d.text((8 + j * (B + 8), 12), t, fill=(0, 0, 0))
for i, (s, n) in enumerate(L):
    c = json.load(open(S + s + '/icoon/um1/config.json')); y = 40 + i * (B + 30)
    d.text((8, y - 2), n, fill=(0, 0, 0)); y += 12
    f = Image.open(R + c['front']).convert('RGBA').crop((0, 0, 64, 64)).resize((B, B), Image.NEAREST); W.paste(f, (8, y), f)
    W.paste(Image.open(R + c['model']).convert('RGB').resize((B, B)), (8 + (B + 8), y))
    for j, sub in enumerate(['um1', 'um1/model']):
        ic = eigen(S + s + f'/icoon/{sub}/icon.png').resize((B, B), Image.NEAREST); W.paste(ic, (8 + (j + 2) * (B + 8), y), ic)
y = 40 + len(L) * (B + 30) + 10
d.text((8, y), 'Onder: 1x en 2x. Echte iconen (grijs kader eronder) en proeficonen uit de front (F) / uit het model (M).', fill=(0, 0, 0))
rij = []
for sp in ECHT: rij.append((echt(sp), sp[:6], True))
for s, n in L:
    rij.append((eigen(S + s + '/icoon/um1/icon.png'), n[:5] + ' F', False)); rij.append((eigen(S + s + '/icoon/um1/model/icon.png'), n[:5] + ' M', False))
# 1x: proeficonen afwisselend tussen echte iconen
mix = []; e = [r for r in rij if r[2]]; o = [r for r in rij if not r[2]]
for k in range(max(len(e), len(o))):
    if k < len(e): mix.append(e[k])
    if k < len(o): mix.append(o[k])
for k, (im, lab, ec) in enumerate(mix): W.paste(im, (8 + k * 34, y + 18), im)
for k, (im, lab, ec) in enumerate(mix):
    x = 8 + (k % 16) * 66; yy = y + 60 + (k // 16) * 70; im2 = im.resize((64, 64), Image.NEAREST); W.paste(im2, (x, yy), im2)
    if ec: d.line([(x, yy + 64), (x + 63, yy + 64)], fill=(90, 90, 90))
W = W.crop((0, 0, W.width, y + 60 + 2 * 70 + 10))
W.save(H + '/onderzoek_uit_model_vel.png'); print(H + '/onderzoek_uit_model_vel.png', W.size)
