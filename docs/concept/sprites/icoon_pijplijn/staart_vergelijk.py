"""Vergelijking met echte Gen 7–9-iconen (Jordi 29 nov: "vergelijk de staarten met de al bestaande staarten in pokemon van
gen 7-9, evenals belijning en de vormen"). Vel: 8× op icoongroen, met per icoon hoekig_meet (recht/trapjes),
omlijning dicht (aandeel randpixels donker) en de dikte van dunne uitsteeksels (staart): het aandeel figuurpixels dat
in een smalle strook ligt (breedte <= 2 px, horizontaal of verticaal), en hoeveel daarvan alleen omlijning is.
python3 staart_vergelijk.py uit.png  [eigen.png:label ...]"""
import sys, os, numpy as np, importlib.util as iu
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../..') + '/'
sp = iu.spec_from_file_location('hk', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py'); hk = iu.module_from_spec(sp); sp.loader.exec_module(hk)
SOORTEN = ['nickit', 'thievul', 'skwovet', 'yungoos', 'gumshoos', 'rockruff', 'litten', 'torracat', 'yamper', 'pawmi',
           'pawmo', 'sprigatito', 'floragato', 'maschiff', 'shroodle', 'grafaiai', 'salandit', 'dachsbun']
def pal_van(sp):
    t = open(R + 'src/data/pokemon/species_info/' + next(f for f in os.listdir(R + 'src/data/pokemon/species_info') if sp.upper() in open(R + 'src/data/pokemon/species_info/' + f).read().upper() and f.startswith('gen_'))).read()
    i = t.find(f'[SPECIES_{sp.upper()}]'); j = t.find('iconPalIndex', i); return int(t[j:j + 20].split('=')[1].split(',')[0])
def lpal(i): return np.array([[int(v) for v in l.split()[:3]] for l in open(R + f'graphics/pokemon/icon_palettes/pal{i}.pal').read().split('\n')[3:19]])
def maten(f1, P):
    m = f1 > 0; lum = P.mean(1); r, t = hk.maat(f1)
    p = np.pad(m, 1); rand = m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
    dicht = (lum[f1][rand] < 110).mean()
    # smalle strook: pixel waar de figuur horizontaal of verticaal hooguit 2 breed is
    def run(a):
        o = np.zeros_like(a, int)
        for i, row in enumerate(a):
            j = 0
            while j < len(row):
                if row[j]:
                    k = j
                    while k < len(row) and row[k]: k += 1
                    o[i, j:k] = k - j; j = k
                else: j += 1
        return o
    smal = m & ((run(m) <= 2) | (run(m.T).T <= 2))
    alleen_lijn = (smal & (lum[f1] < 110)).sum() / max(1, smal.sum())
    return r, t, dicht, smal.sum() / m.sum(), alleen_lijn
items = []
for sp_ in SOORTEN:
    im = Image.open(R + f'graphics/pokemon/{sp_}/icon.png'); a = np.array(im)[:32]
    try: P = lpal(pal_van(sp_))
    except Exception: P = np.array(im.getpalette()[:48]).reshape(16, 3)
    items.append((sp_, a, P))
for arg in sys.argv[2:]:
    p, lab = arg.split(':'); im = Image.open(R + p); items.append((lab, np.array(im)[:32], np.array(im.getpalette()[:48]).reshape(16, 3)))
Z = 6; C = 8; W = C * (32 * Z + 10) + 10; H = ((len(items) + C - 1) // C) * (32 * Z + 52) + 10
vel = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(vel); rows = []
for n, (lab, a, P) in enumerate(items):
    o = np.zeros((32, 32, 3), np.uint8) + np.array([98, 156, 131], np.uint8); o[a > 0] = P[a[a > 0]]
    x = 10 + (n % C) * (32 * Z + 10); y = 10 + (n // C) * (32 * Z + 52)
    vel.paste(Image.fromarray(o).resize((32 * Z, 32 * Z), 0), (x, y + 14))
    r, t, dicht, smal, lijn = maten(a, P); rows.append((lab, r, t, dicht, smal, lijn))
    d.text((x, y), lab, fill=0); d.text((x, y + 32 * Z + 16), f'recht {r:.2f} trap {t:.0f} dicht {dicht:.2f}', fill=0)
    d.text((x, y + 32 * Z + 28), f'smal {smal:.2f} waarvan lijn {lijn:.2f}', fill=0)
vel.save(sys.argv[1])
print(f'{"icoon":<14}{"recht":>6}{"trap":>6}{"dicht":>7}{"smal":>6}{"lijn":>6}')
for lab, r, t, dicht, smal, lijn in rows: print(f'{lab:<14}{r:6.2f}{t:6.0f}{dicht:7.2f}{smal:6.2f}{lijn:6.2f}')
g = np.array([x[1:] for x in rows[:len(SOORTEN)]]); print(f'{"Gen7-9 mediaan":<14}' + ''.join(f'{v:6.2f}' if i != 1 else f'{v:6.0f}' for i, v in enumerate(np.median(g, 0))))
