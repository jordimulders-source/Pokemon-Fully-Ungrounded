"""Onderzoek "icoon rechtstreeks uit het model" (ONDERZOEK_ICOON_UIT_MODEL.md, 7 dec). Geen productie-route.
Niets tekenen, geen Gemini: elke pixel komt uit een reductie van de bron (front of het Gemini-bronmodel).
Wat er anders is dan de mislukte pogingen (2+, 2++, G+ slank, front-als-model):
 a. geen 3x3-mediaan op een front (bug o_naar_icoon bij pitch 1); het Gemini-model wordt per blok op de meest
    voorkomende kleur teruggebracht (geen mengkleuren aan de randen);
 b. kop groter met een doorlopende lens (vergroting m in het midden van de kop, 1 op de rand van straal R), dus
    geen losse onderdelen en geen naden (test B/2++ brak het silhouet op de aanhechtingen);
 c. reductie met overbemonstering (6x6 monsters per icoonpixel, dekking >= `dekking`), donker wint bij
    >= `donker_deel`, oogvak: pupil wint;
 d. C1 op icoonniveau: een strook die na het omlijnen alleen lijn is (<= 2 px) wordt 1 px dikker naar buiten,
    de oude lijn krijgt de kleur van het deel (dichtstbijzijnde lichte bronkleur); gelogd;
 e. kleur.py (palet met de hand op de hoofdkleur), hele rand 15, frame 2 met frame2.py.
python3 onderzoek_um1.py <config.json>
config: {"soort", "front", "model"|null, "uit", "kleurcfg", "kop": [cx, cy, r] (frontcoord.), "m": 1.35,
         "R_x": 2.0 (lensstraal = R_x * r), "ogen": [[y,x,h,w]] (frontcoord.), "dekking": 0.4, "donker_deel": 0.34}"""
import os, sys, json, subprocess, numpy as np
from PIL import Image
from scipy import ndimage
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
import kleur, frame2
R = os.path.abspath(H_ + '/../../../..') + '/'
cfg = json.load(open(sys.argv[1])); bron = sys.argv[2] if len(sys.argv) > 2 else 'front'
LOG = []

def front_rgba(p):
    a = np.array(Image.open(R + p).convert('RGBA'))[:64]
    return a

def model_rgba(p, doelh):
    a = np.array(Image.open(R + p).convert('RGB')).astype(int)
    wit = a.min(2) >= 225
    lab, n = ndimage.label(wit); rand = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    bg = np.isin(lab, list(rand))
    yy, xx = np.nonzero(~bg); a = a[yy.min():yy.max() + 1, xx.min():xx.max() + 1]; bg = bg[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
    b = max(1, int(round(a.shape[0] / doelh)))            # blokmaat: model terug naar ±2x de fronthoogte
    H, W = a.shape[0] // b, a.shape[1] // b
    q = (a[:H * b, :W * b] // 8).reshape(H, b, W, b, 3).transpose(0, 2, 1, 3, 4).reshape(H, W, b * b, 3)
    g = bg[:H * b, :W * b].reshape(H, b, W, b).transpose(0, 2, 1, 3).reshape(H, W, b * b)
    out = np.zeros((H, W, 4), np.uint8)
    for j in range(H):
        for i in range(W):
            if g[j, i].mean() > 0.5: continue
            c = q[j, i][~g[j, i]]; k = c[:, 0] * 1024 + c[:, 1] * 32 + c[:, 2]
            v, cnt = np.unique(k, return_counts=True); m = v[cnt.argmax()]
            out[j, i, :3] = np.array([m // 1024, (m // 32) % 32, m % 32]) * 8 + 4; out[j, i, 3] = 255
    # Gemini-ruis: kleuren binnen dE 8 samen (zoals o_naar_icoon)
    px = out[..., :3][out[..., 3] > 0].astype(int); u, cnt = np.unique(px, axis=0, return_counts=True)
    ul = kleur.lab(u); cen = []; lc = []
    for j in np.argsort(-cnt):
        d = [np.linalg.norm(ul[j] - l) for l in lc]
        if not d or min(d) >= cfg.get('dE', 8): cen.append(u[j]); lc.append(ul[j])
    lc = np.array(lc); al = kleur.lab(out[..., :3])
    for j, i in zip(*np.nonzero(out[..., 3])): out[j, i, :3] = cen[int(np.argmin(((lc - al[j, i]) ** 2).sum(1)))]
    # kwantiseren als onderlaag (GEMINI.md): elke modelkleur naar de dichtstbijzijnde kleur van de front, zodat
    # de kleurkeuze per soort (kleurcfg) voor front en model dezelfde is
    if cfg.get('model_naar_frontpalet', True):
        fa_ = np.array(Image.open(R + cfg['front']).convert('RGBA'))[:64]; fp = np.unique(fa_[..., :3][fa_[..., 3] > 0], axis=0)
        fl = kleur.lab(fp); al = kleur.lab(out[..., :3])
        for j, i in zip(*np.nonzero(out[..., 3])): out[j, i, :3] = fp[int(np.argmin(((fl - al[j, i]) ** 2).sum(1)))]
    return out

# 1. bron
fa = front_rgba(cfg['front']); fm = fa[..., 3] > 0; fy, fx = np.nonzero(fm)
fb = (fy.min(), fx.min(), fy.max() + 1, fx.max() + 1); fh = fb[2] - fb[0]
doel = float(np.interp(fh, [25, 35, 45, 54, 61, 64], [15, 18, 21, 22, 24, 25]))
if bron == 'model':
    src = model_rgba(cfg['model'], 2 * fh)
    sy, sx = np.nonzero(src[..., 3]); sb = (sy.min(), sx.min(), sy.max() + 1, sx.max() + 1)
    def T(y, x):  # frontcoördinaat -> modelcoördinaat via de kaders (alleen voor kop en ogen)
        return (sb[0] + (y - fb[0]) * (sb[2] - sb[0]) / (fb[2] - fb[0]), sb[1] + (x - fb[1]) * (sb[3] - sb[1]) / (fb[3] - fb[1]))
    sc = (sb[2] - sb[0]) / fh
else:
    src = fa.copy(); T = lambda y, x: (y, x); sc = 1.0
KC = cfg.get('kleurcfg', {})
idx, PAL, krap = kleur.vertaal(src, KC); idx = idx.astype(int)
IP = kleur.lpal(PAL); lum = IP.mean(1); DONKER = {i for i in range(1, 16) if lum[i] < 100}
M = idx > 0
# 2. lens op de kop + 3. reductie met overbemonstering
cx, cy, r = cfg['kop']; cy_, cx_ = T(cy, cx); r_ = r * sc; Rl = cfg.get('R_x', 2.0) * r_; m = cfg.get('m', 1.35)
ogen = []
for y, x, h, w in cfg.get('ogen', []):
    y0, x0 = T(y, x); y1, x1 = T(y + h, x + w); ogen.append((y0, x0, y1, x1))
def bronpunt(Y, X):
    dy, dx = Y - cy_, X - cx_; d = np.hypot(dy, dx); f = np.ones_like(d)
    bin_ = d < Rl; t = 1 - d[bin_] / Rl
    f[bin_] = 1 - (1 - 1 / m) * t ** 2          # rho/d: in het midden 1/m (vergroting m), op de rand 1
    return cy_ + dy * f, cx_ + dx * f
# doelkader: de lens houdt alles binnen R op zijn plek, dus het kader van de bron blijft; hoogte -> doel
ys, xs = np.nonzero(M); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
best = None
for Hh in (int(round(doel)) - 1, int(round(doel)), int(round(doel)) + 1):
    k = (y1 - y0) / Hh; Ww = int(np.ceil((x1 - x0) / k)); S = 6
    for fase in ((0, 0), (0.5, 0), (0, 0.5), (0.5, 0.5)):
        gy = y0 + (np.arange(Hh * S) + 0.5) / S * k - fase[0] * k; gx = x0 + (np.arange(Ww * S) + 0.5) / S * k - fase[1] * k
        GY, GX = np.meshgrid(gy, gx, indexing='ij'); BY, BX = bronpunt(GY, GX)
        iy = np.clip(np.floor(BY).astype(int), 0, idx.shape[0] - 1); ix = np.clip(np.floor(BX).astype(int), 0, idx.shape[1] - 1)
        ok = (BY >= 0) & (BY < idx.shape[0]) & (BX >= 0) & (BX < idx.shape[1])
        smp = np.where(ok, idx[iy, ix], 0).reshape(Hh, S, Ww, S).transpose(0, 2, 1, 3).reshape(Hh, Ww, S * S)
        oogm = np.zeros(BY.shape, bool)
        for (a0, b0, a1, b1) in ogen: oogm |= (BY >= a0) & (BY < a1) & (BX >= b0) & (BX < b1)
        oogm = oogm.reshape(Hh, S, Ww, S).transpose(0, 2, 1, 3).reshape(Hh, Ww, S * S).any(2)
        c = np.zeros((Hh, Ww), np.uint8); pupil_gezet = 0; L = []
        # pupil: per oog het icoonpixel met het meeste donker in het oogvak
        for j in range(Hh):
            for i in range(Ww):
                s_ = smp[j, i]; nz = s_[s_ > 0]
                if len(nz) < cfg.get('dekking', 0.4) * s_.size: continue
                d = [v for v in nz if v in DONKER]; l = [v for v in nz if v not in DONKER]
                if oogm[j, i] and l and len(d) < 0.5 * len(nz):
                    v, n_ = np.unique(l, return_counts=True); c[j, i] = v[n_.argmax()]; continue
                if len(d) >= cfg.get('donker_deel', 0.28) * len(nz): v, n_ = np.unique(d, return_counts=True); c[j, i] = v[n_.argmax()]; continue
                v, n_ = np.unique(l, return_counts=True); c[j, i] = v[n_.argmax()]
        # oog: per oogvak het pixel met het hoogste aandeel donker wordt pupil (§0 nr. 6)
        lab_o, no = ndimage.label(oogm)
        for o in range(1, no + 1):
            pts = list(zip(*np.nonzero(lab_o == o)))
            sc_ = [(np.isin(smp[j, i], list(DONKER)).mean(), j, i) for j, i in pts]
            if sc_:
                s0, j, i = max(sc_)
                if s0 > 0.1 and c[j, i]: c[j, i] = min(DONKER, key=lambda v: lum[v]) if 15 in DONKER else 15; L.append(f'oog: pupil ({i},{j})')
        # los weg
        for _ in range(2):
            mm = c > 0; nb = ndimage.convolve(mm.astype(int), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), mode='constant')
            for j, i in zip(*np.nonzero(mm & (nb <= 1))): c[j, i] = 0; L.append(f'los weg ({i},{j})')
        import importlib.util as iu
        sp = iu.spec_from_file_location('hk', R + 'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py'); hk = iu.module_from_spec(sp); sp.loader.exec_module(hk)
        rr, tt = hk.maat(c); sc2 = rr - tt / 200
        if best is None or sc2 < best[0]: best = (sc2, c, L, Hh, fase, k)
_, c, L, Hh, fase, k = best; LOG += L; LOG.append(f'variant: hoogte {Hh}, fase {fase}, k {k:.2f} (bron {"model" if bron=="model" else "front"})')
# 4. C1 op icoonniveau + omlijning
def rand(mm):
    p = np.pad(mm, 1); return mm & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
c = np.pad(c, 2); mm = c > 0
kern = ndimage.binary_opening(mm, np.ones((3, 3)))          # waar een 3x3 past
dun = mm & ~ndimage.binary_dilation(kern, np.ones((3, 3)))   # strook zonder kern in de buurt
if cfg.get('c1', True) and dun.any():
    lab_d, nd = ndimage.label(dun, np.ones((3, 3)))
    add = np.zeros_like(mm)
    for o in range(1, nd + 1):
        st = lab_d == o
        if st.sum() < 2: continue
        rond = ndimage.binary_dilation(st, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])) & ~mm
        # niet tegen een ander deel van de figuur aan (tussenruimtes blijven open)
        anders = mm & ~ndimage.binary_dilation(st, np.ones((3, 3)), iterations=2)
        rond &= ~ndimage.binary_dilation(anders, np.ones((3, 3)))
        add |= rond
    licht = mm & ~np.isin(c, list(DONKER))
    if licht.any():
        _, (iy, ix) = ndimage.distance_transform_edt(~licht, return_indices=True)
        nieuw = mm | add; binnen = nieuw & ~rand(nieuw)
        zet = binnen & (np.isin(c, list(DONKER)) & dun | add)
        c[zet] = c[iy[zet], ix[zet]]; c[add & ~zet] = 15
        LOG.append(f'C1: +{int(add.sum())} px buiten, {int(zet.sum())} px lijn -> deelkleur')
mm = c > 0; e = rand(mm); n15 = int((e & (c != 15)).sum()); c[e] = 15; LOG.append(f'omlijning: {n15} randpixels -> 15')
# 5. plaatsen + frame 2
ys, xs = np.nonzero(c); c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; h, w = c.shape
if w > 30: LOG.append(f'LET OP: breedte {w} > 30, rechts afgekapt')
f1 = np.zeros((32, 32), np.uint8); oy = max(0, 30 - h); ox = max(0, 16 - (w + 1) // 2); f1[oy:oy + h, ox:ox + w] = c[:32 - oy, :32 - ox]
f2 = frame2.maak(f1)
U = R + cfg['uit'] + ('' if bron == 'front' else '/model') + '/'; os.makedirs(U, exist_ok=True)
im = Image.fromarray(np.vstack([f1, f2]), 'P'); im.putpalette(IP.astype(int).flatten().tolist() + [0] * 720); im.save(U + 'icon.png', transparency=0)
chk = subprocess.run(['python3', R + 'docs/concept/sprites/rug_icoon_studie/icoon_check.py', U + 'icon.png', R + cfg['front']], cwd=R, capture_output=True, text=True).stdout
rap = (f"{cfg['soort']}: icoon uit {'het Gemini-bronmodel ' + cfg['model'] if bron == 'model' else 'de front ' + cfg['front']}\n"
       f"Script: docs/concept/sprites/icoon_pijplijn/onderzoek_um1.py (onderzoek, geen productie). Niets getekend, geen Gemini.\n"
       f"Kop-lens m {m} op {cfg['kop']} (R = {cfg.get('R_x', 2.0)} x r); dekking {cfg.get('dekking', 0.4)}; donker_deel {cfg.get('donker_deel', 0.28)}; icoon {w}x{h}, doel {doel:.0f}\n"
       f"Palet pal{PAL}: {KC.get('pal_reden', '')}\n\nIngrepen (automatisch, gelogd):\n  " + '\n  '.join(LOG) + '\n\nicoon_check.py:\n' + chk)
open(U + 'rapport.txt', 'w').write(rap); print(rap)
