"""Cryomet: het proeficoon uit de front (um1) netjes afwerken, zonder het opnieuw te ontwerpen (Jordi, 8 dec).
Niets getekend (ICOON_WERKWIJZE §0 nr. 1): elke wijziging is gemeten tegen de front of een gelogde pixelfix.
1. basis = onderzoek_um1.py met dezelfde instellingen als um1, alleen de staartrand naar de dichtstbijzijnde
   paletkleur (config_basis.json);
2. per icoonpixel de 6x6 frontmonsters van de gekozen variant terughalen (zelfde k, fase, lens);
3. staartruis: een donker pixel binnen de staart blijft alleen als het donker in zijn frontmonsters overheerst
   (>= DREMPEL); anders de lichte meerderheidskleur uit die monsters;
4. omtrek: twijfelpixels (dekking in de front tussen 0,2 en 0,6) aan/uit als dat het silhouet ronder maakt
   (hoekig_meet), nieuwe binnenpixels krijgen hun meerderheidskleur uit de front, hele rand 15;
5. handmatige pixelfixes uit FIXES (gelogd, volgen de front);
6. frame 2 met frame2.py.
python3 afwerk.py   (vanuit de repo-root)"""
import os, sys, runpy, json, numpy as np, importlib.util as iu
from PIL import Image
from scipy import ndimage
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../../../..') + '/'
U = R + 'docs/concept/sprites/ijskomeet/icoon/um2/'
sys.path.insert(0, R + 'docs/concept/sprites/icoon_pijplijn')
import frame2
sp = iu.spec_from_file_location('hk', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py'); hk = iu.module_from_spec(sp); sp.loader.exec_module(hk)
DREMPEL = 0.5
LOG = []

# 1. basis (schrijft um2/basis/)
sys.argv = ['onderzoek_um1.py', U + 'config_basis.json']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(R + 'docs/concept/sprites/icoon_pijplijn/onderzoek_um1.py', run_name='um1')
f1 = g['f1'].astype(int).copy(); IP = g['IP']; DONKER = g['DONKER']; idx = g['idx']

# 2. frontmonsters per icoonpixel (zelfde variant als het script koos)
Hh, fase, k = g['Hh'], g['fase'], g['k']; y0, x0, x1 = g['y0'], g['x0'], g['x1']; S = 6
Ww = int(np.ceil((x1 - x0) / k))
gy = y0 + (np.arange(Hh * S) + 0.5) / S * k - fase[0] * k; gx = x0 + (np.arange(Ww * S) + 0.5) / S * k - fase[1] * k
GY, GX = np.meshgrid(gy, gx, indexing='ij'); BY, BX = g['bronpunt'](GY, GX)
iy = np.clip(np.floor(BY).astype(int), 0, idx.shape[0] - 1); ix = np.clip(np.floor(BX).astype(int), 0, idx.shape[1] - 1)
ok = (BY >= 0) & (BY < idx.shape[0]) & (BX >= 0) & (BX < idx.shape[1])
smp = np.where(ok, idx[iy, ix], 0).reshape(Hh, S, Ww, S).transpose(0, 2, 1, 3).reshape(Hh, Ww, S * S)
# van variantcoördinaten naar frame 1: pad 2, bijsnijden, plaatsen
dy = 2 - g['ys'].min() + g['oy']; dx = 2 - g['xs'].min() + g['ox']
SM = np.zeros((32, 32, S * S), int)
for j in range(Hh):
    for i in range(Ww):
        if 0 <= j + dy < 32 and 0 <= i + dx < 32: SM[j + dy, i + dx] = smp[j, i]
dek = (SM > 0).mean(2)
def licht_meerderheid(y, x):
    s = SM[y, x]; l = [v for v in s if v > 0 and v not in DONKER]
    if not l: return None
    v, n = np.unique(l, return_counts=True); return int(v[n.argmax()])
def donker_deel(y, x):
    s = SM[y, x]; nz = s[s > 0]; return np.isin(nz, list(DONKER)).mean() if len(nz) else 0
assert ((dek > 0) | (f1 == 0)).all(), 'uitlijning frontmonsters klopt niet'

def rand(mm):
    p = np.pad(mm, 1); return mm & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])

# 3. staartruis: staart = pixels waarvan de lichte meerderheid paars is (8/9) of de staartrand (12) rechts van de bol
STAART = {8, 9}
binnen = (f1 > 0) & ~rand(f1 > 0)
for y, x in zip(*np.nonzero(binnen)):
    v = f1[y, x]
    if v not in DONKER: continue
    lm = licht_meerderheid(y, x)
    if lm not in STAART: continue
    d = donker_deel(y, x)
    if d < DREMPEL:
        f1[y, x] = lm; LOG.append(f'staartruis ({x},{y}): {v} -> {lm} (donker in front {d:.2f} < {DREMPEL})')

# 3b. losse donkere stip in de staart (geen donkere 8-buur binnen de staart) weg (§0 nr. 1: losse pixels weg);
#     een grijze stip (1) in de staart: bij een gelijke stand in de frontmonsters wint de staartkleur
binnen = (f1 > 0) & ~rand(f1 > 0)
def in_staart(y, x):
    s = SM[y, x]; return np.isin(s, list(STAART)).sum() >= 0.25 * (s > 0).sum()
for y, x in zip(*np.nonzero(binnen)):
    v = f1[y, x]
    if not in_staart(y, x): continue
    if v in DONKER:
        bu = [f1[y + a, x + b] for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and binnen[y + a, x + b]]
        if not any(u in DONKER for u in bu):
            s_ = [u for u in SM[y, x] if u in STAART]; w, n = np.unique(s_, return_counts=True); f1[y, x] = int(w[n.argmax()])
            LOG.append(f'losse stip staart ({x},{y}): {v} -> {f1[y, x]} (donker in front {donker_deel(y, x):.2f}, geen donkere buur)')
    elif v == 1:
        s_ = SM[y, x]; n1 = (s_ == 1).sum(); w, n = np.unique([u for u in s_ if u in STAART], return_counts=True)
        if len(n) and n.max() >= n1:
            f1[y, x] = int(w[n.argmax()]); LOG.append(f'grijs in staart ({x},{y}): 1 -> {f1[y, x]} (front: {n.max()} staart tegen {n1} grijs)')
OOG = (f1 == 13)
# 4. omtrek: twijfelpixels aan/uit als het ronder wordt
def herlijn(c):
    c = c.copy(); mm = c > 0; e = rand(mm)
    for y, x in zip(*np.nonzero(mm & ~e & (c == 15))):   # oude randpixel nu binnen: meerderheidskleur uit de front
        lm = licht_meerderheid(y, x)
        if lm is not None and donker_deel(y, x) < DREMPEL: c[y, x] = lm
    c[e] = 15; return c
def score(c):
    r, t = hk.maat(c); return r - t / 200
best = f1.copy(); s0 = score(best); start = hk.maat(best)
for ronde in range(4):
    verbeterd = False
    mm = best > 0
    kand = [(y, x) for y in range(32) for x in range(32) if 0.2 <= dek[y, x] <= 0.6 and
            (rand(mm)[y, x] or (not mm[y, x] and ndimage.binary_dilation(mm)[y, x]))]
    for y, x in kand:
        c = best.copy()
        if c[y, x]: c[y, x] = 0
        else: c[y, x] = 15
        lab, n = ndimage.label(c > 0)
        if n != 1: continue
        m2 = c > 0; nb = ndimage.convolve(m2.astype(int), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), mode='constant')
        if (m2 & (nb <= 1)).any(): continue          # geen uitstekende losse pixels
        if (OOG & rand(m2)).any(): continue          # oogpixels blijven oog
        c = herlijn(c); s = score(c)
        if s < s0 - 1e-9:
            LOG.append(f'omtrek ({x},{y}): {"weg" if best[y, x] else "erbij"} (dekking front {dek[y, x]:.2f}); recht/trapjes {hk.maat(best)[0]:.2f}/{hk.maat(best)[1]:.0f} -> {hk.maat(c)[0]:.2f}/{hk.maat(c)[1]:.0f}')
            best, s0, verbeterd = c, s, True
    if not verbeterd: break
f1 = best

# 5. handmatige pixelfixes (x, y, nieuw, reden); worden in rapport.txt gelogd
FIXES = json.load(open(U + 'fixes.json')) if os.path.exists(U + 'fixes.json') else []
for x, y, v, reden in [f[:4] for f in FIXES if len(f) == 4]:
    LOG.append(f'pixelfix ({x},{y}): {f1[y, x]} -> {v}: {reden}'); f1[y, x] = v
f1 = herlijn(f1).astype(np.uint8)

# 5b. binnenomlijning. Jordi, 8 dec: "Als de ogen en het lichaam bij het vuur nog een omlijning kunnen krijgen
#     (zoals andere iconen dat doen) ben ik tevreden hoor"; over de eerste poging (ring van 15 om elk oog,
#     rechte trap tussen bol en staart): "Nee dit is niet netjes. Lijkt alsof die een bril draagt en de hoofdlijn is recht".
#     Regel, geen tekenwerk; elk pixel gelogd.
#     lijf bij het vuur: de bol is in de front een cirkel (kleinste kwadraten op de buitenrand links/onder:
#       middelpunt (20,3; 41,0), straal 19,3, gem. afwijking 0,37 px). Icoonpixels met >= 50 % van hun frontmonsters
#       in die cirkel horen bij de bol; de pixels buiten de bol die eraan grenzen (4-buren) worden 15. Zo volgt de lijn
#       de ronde omtrek van de bol, en de kern (8) blijft zichtbaar binnen de bol zoals in de front.
#     ogen: zie OOG (geen ring: dat werd een bril).
BINNEN = os.environ.get('BINNEN', '1') == '1'
OOG = os.environ.get('OOG', 'boven14')
CX, CY, CR = 20.31, 41.00, 19.32
if BINNEN:
    BYi, BXi = BY.reshape(Hh, S, Ww, S).transpose(0, 2, 1, 3).reshape(Hh, Ww, S * S), BX.reshape(Hh, S, Ww, S).transpose(0, 2, 1, 3).reshape(Hh, Ww, S * S)
    inc = (np.hypot(BYi - CY, BXi - CX) <= CR + 0.5).mean(2)
    BOL = np.zeros((32, 32))
    for j in range(Hh):
        for i in range(Ww):
            if 0 <= j + dy < 32 and 0 <= i + dx < 32: BOL[j + dy, i + dx] = inc[j, i]
    bol = (BOL >= 0.5) & (f1 > 0)
    rand_ = rand(f1 > 0); nieuw = []
    for y, x in zip(*np.nonzero((f1 > 0) & ~bol & ~rand_ & (f1 != 15))):
        if not any(bol[y + a, x + b] for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1))): continue
        # geen klont: niet als de lijn hier zelf al tegen twee 15-buren van de buitenrand ligt (keurder r2)
        if sum(f1[y + a, x + b] == 15 and rand_[y + a, x + b] for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1))) >= 2: continue
        nieuw.append((x, y, 15, 'lijf bij het vuur (bolcirkel front)'))
    oog = f1 == 13
    if OOG == 'boven14':      # ooglid: de pixel boven elk oogpixel wordt 14 (zoals de lijnen in het ijs), geen ring
        for y, x in zip(*np.nonzero(oog)):
            if f1[y - 1, x] not in (0, 13, 15): nieuw.append((x, y - 1, 14, 'ooglid boven het oog'))
    for x, y, v, w in dict(((x, y), (x, y, v, w)) for x, y, v, w in nieuw).values():
        LOG.append(f'binnenomlijning ({x},{y}): {f1[y, x]} -> {v} ({w})'); f1[y, x] = v

# 5c. pixelfixes na de binnenomlijning (vijfde veld "na" in fixes.json)
for x, y, v, reden, _ in [f for f in FIXES if len(f) == 5]:
    LOG.append(f'pixelfix ({x},{y}): {f1[y, x]} -> {v}: {reden}'); f1[y, x] = v

# 6. frame 2 + opslaan
f2 = frame2.maak(f1)
im = Image.fromarray(np.vstack([f1, f2]), 'P'); im.putpalette(IP.astype(int).flatten().tolist() + [0] * 720); im.save(U + 'icon.png', transparency=0)
fr = [im.crop((0, 0, 32, 32)).convert('RGBA'), im.crop((0, 32, 32, 64)).convert('RGBA')]
fr = [f.resize((128, 128), Image.NEAREST) for f in fr]
fr[0].save(U + 'icon_anim.gif', save_all=True, append_images=[fr[1]], duration=250, loop=0, disposal=2)
import subprocess
chk = subprocess.run(['python3', R + 'docs/concept/sprites/rug_icoon_studie/icoon_check.py', U + 'icon.png', R + 'docs/concept/sprites/ijskomeet/af/ijskomeet.png'], cwd=R, capture_output=True, text=True).stdout
rap = ('Cryomet um2: proeficoon um1 netjes afgewerkt (afwerk.py). Niets getekend, geen Gemini.\n'
       'Basis: onderzoek_um1.py, zelfde instellingen als um1; enige wijziging staartrand (208,206,242) -> 12 lichtblauw (dichtstbijzijnde paletkleur, was 2 grijs).\n'
       f'Start recht/trapjes {start[0]:.2f}/{start[1]:.0f}, eind {hk.maat(f1)[0]:.2f}/{hk.maat(f1)[1]:.0f}\n\n'
       'Wijzigingen (gemeten tegen de front of gelogde pixelfix):\n  ' + '\n  '.join(LOG) + f'\n\nTotaal: {len(LOG)} pixels gewijzigd t.o.v. de basis\n\nicoon_check.py:\n' + chk)
open(U + 'rapport.txt', 'w').write(rap); print(rap)
for y in range(32):
    r = ''.join('.' if f1[y, x] == 0 else format(f1[y, x], 'x') for x in range(32))
    if r.strip('.'): print(f'{y:2d} {r}')
