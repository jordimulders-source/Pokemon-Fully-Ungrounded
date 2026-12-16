"""Vel voor batch F (route F-soorten, maak_icoon.py). Per soort: front (4x) | icoon frame 1 en 2 (8x), naam en cijfer.
Bovenaan de kandidaten (cijfer >= 6), daaronder een aparte rij "niet gelukt" met de reden. Onderaan alle kandidaten op 1x
(en op 3x) tussen echte in-game iconen op groen (110,190,160).
python3 docs/concept/sprites/icoon_pijplijn/batch_F_vel.py [cijfers.json] [uit.png]
cijfers.json: {"<soort>": {"cijfer": 6.5, "icoon": "<pad t.o.v. sprites/>" (optioneel, standaard <soortmap>/icoon/mk1/icon.png),
               "reden": "..." (bij < 6)}}"""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
import maak_icoon as M
R = M.R; SP = R + M.SP
CJ = sys.argv[1] if len(sys.argv) > 1 else H_ + '/batch_F_cijfers.json'
UIT = sys.argv[2] if len(sys.argv) > 2 else H_ + '/batch_F_vel.png'
cj = json.load(open(CJ))
GROEN = (110, 190, 160)
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18); FK = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: F = FK = ImageFont.load_default()

def laad(p):
    im = Image.open(p)
    if im.mode == 'P': im.info['transparency'] = 0   # index 0 = transparant (in-game icon.png heeft geen tRNS)
    return im.convert('RGBA')

def icoon_pad(s, v):
    return SP + v['icoon'] if v.get('icoon') else SP + M.soortmap(M.wachtrij(s.split('|')[0])['front']) + '/icoon/mk1/icon.png'

ok = [(s, v) for s, v in cj.items() if v['cijfer'] >= 6]; nee = [(s, v) for s, v in cj.items() if v['cijfer'] < 6]
TW, TH, PER = 800, 300, 3
def blok(lst): return (len(lst) + PER - 1) // PER * TH
REAL = ['solrock', 'bronzong', 'baltoy', 'claydol', 'magnemite', 'rotom', 'regirock', 'regice', 'lunatone', 'grimer',
        'voltorb', 'magneton', 'klink', 'pyukumuku', 'sandygast', 'dhelmise', 'cufant', 'koffing', 'probopass', 'beldum']
REAL = [p for p in (R + f'graphics/pokemon/{n}/icon.png' for n in REAL) if os.path.exists(p)]
H = 50 + blok(ok) + 50 + blok(nee) + 60 + 32 + 50 + 32 * 3 + 30
W = Image.new('RGB', (PER * TW, H), GROEN); d = ImageDraw.Draw(W)
y = 10; d.text((10, y), f'Batch F (route F, maak_icoon.py): kandidaten, cijfer >= 6 ({len(ok)})', fill=0, font=F); y += 40
def teken(lst, y0):
    for n, (s, v) in enumerate(lst):
        x, y = (n % PER) * TW + 10, y0 + (n // PER) * TH
        fr = Image.open(SP + M.wachtrij(s.split('|')[0])['front']).convert('RGBA').crop((0, 0, 64, 64)).resize((256, 256), 0); W.paste(fr, (x, y + 26), fr)
        ic = laad(icoon_pad(s, v))
        for c in range(2):
            f = ic.crop((0, 32 * c, 32, 32 * c + 32)).resize((256 if c == 0 else 128, 256 if c == 0 else 128), 0)
            W.paste(f, (x + 266 + c * 266, y + 26), f)
        t = f"{s}: {v['cijfer']:g}/10" + (f" ({v['icoon'].split('/icoon/')[1].split('/')[0]})" if v.get('icoon') else '')
        d.text((x, y + 2), t, fill=0, font=F)
        if v.get('reden'): d.text((x + 532, y + 160), '\n'.join(v['reden'][i:i + 30] for i in range(0, len(v['reden']), 30))[:300], fill=(90, 0, 0), font=FK)
teken(ok, y); y += blok(ok)
d.text((10, y + 10), f'Niet gelukt (< 6), met reden ({len(nee)})', fill=(90, 0, 0), font=F); y += 50
teken(nee, y); y += blok(nee) + 10
d.text((10, y), 'Kandidaten tussen echte in-game iconen (1x en 3x); echte iconen links en rechts', fill=0, font=F); y += 30
strip = [laad(p).crop((0, 0, 32, 32)) for p in REAL[:6]] + \
        [laad(icoon_pad(s, v)).crop((0, 0, 32, 32)) for s, v in ok] + \
        [laad(p).crop((0, 0, 32, 32)) for p in REAL[6:]]
for z, yy in ((1, y), (3, y + 50)):
    x = 10
    for i, im in enumerate(strip):
        W.paste(im.resize((32 * z, 32 * z), 0), (x, yy), im.resize((32 * z, 32 * z), 0)); x += 32 * z + (4 if z == 1 else 8)
        if x > W.width - 32 * z: break
W.save(UIT); print(UIT, W.size)
