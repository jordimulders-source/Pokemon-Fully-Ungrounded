"""Icoon = exacte 2x2-reductie van de front (methode Krassault, half2.py): elk icoonpixel komt uit zijn eigen 2x2-blok, niets getekend.
Regels per blok: >=3 leeg -> leeg; >= `lijn_min` lijnpixels (frontkleur met L < `lijn_L`) -> donkerste lijnkleur;
anders de meest voorkomende niet-lijnkleur (gelijkspel: gemiddelde dichtst bij) -> kleurcfg.vast -> palet. Rand van het silhouet 15.
python3 half_icoon.py <config.json>  config: model, uit, kleurcfg{pal,pal_reden,vast}, oy, ox (0/1), lijn_min (2), lijn_L (22), onder (29), fixes,
ogen: [[x0,y0,x1,y1,modus]] in frontcoördinaten (ook voor de mond); modus donker/licht/meest/glans/pupil (ICOON_WERKWIJZE §3)"""
import os, sys, json, numpy as np
from PIL import Image
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_); import kleur, frame2
R = os.path.abspath(H_ + '/../../../..') + '/'
cfg = json.load(open(sys.argv[1])); U = R + cfg['uit'] + '/'; os.makedirs(U, exist_ok=True)
kc = cfg['kleurcfg']; vast = kc['vast']
fr = np.array(Image.open(R + cfg['model']).convert('RGBA'))[:64]
x0, y0, x1, y1 = Image.fromarray(fr).getbbox(); oy, ox = cfg.get('oy', 0), cfg.get('ox', 0)
fr = np.pad(fr, ((1, 2), (1, 2), (0, 0))); a = fr[y0 + 1 - oy:y1 + 2, x0 + 1 - ox:x1 + 2]; H, W = a.shape[:2]; h, w = (H + 1) // 2, (W + 1) // 2
a = np.pad(a, ((0, 2 * h - H), (0, 2 * w - W), (0, 0)))
L = kleur.lab(a[..., :3].reshape(-1, 3)).reshape(H + 2 * h - H, -1, 3)[..., 0]
lijn = (L < cfg.get('lijn_L', 22)) & (a[..., 3] > 0)
for c in cfg.get('geen_lijn', []): lijn &= ~(a[..., :3] == [int(v) for v in c.split(',')]).all(2)   # donkere schaduwkleur die geen lijn is (Lunacrim)
FY, FX = y0 + 1 - oy - 1, x0 + 1 - ox - 1   # frontcoördinaat = blokcoördinaat + (FY, FX)
idx = np.zeros((h, w), int); vol = np.zeros((h, w), bool); gez = {}   # gezichtsvak -> icoonpixels (voor gezicht_check)
for j in range(h):
    for i in range(w):
        b = a[2*j:2*j+2, 2*i:2*i+2].reshape(-1, 4); lb = lijn[2*j:2*j+2, 2*i:2*i+2].reshape(-1); op = b[:, 3] > 0
        if op.sum() < 2: continue
        vol[j, i] = True
        if cfg.get('ogen') and any(ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 for ex0, ey0, ex1, ey1, _ in cfg['ogen'] for yy in (2*j, 2*j+1) for xx in (2*i, 2*i+1)): pass
        elif lb.sum() >= cfg.get('lijn_min', 2) or not (op & ~lb).any():
            c = min((tuple(x[:3]) for x in b[op & lb]), key=lambda t: sum(map(int, t))); idx[j, i] = vast.get(kleur.key(c), 15); continue
        oog = None
        for vi, (ex0, ey0, ex1, ey1, md) in enumerate(cfg.get('ogen', [])):   # oogvak: donkerste (of lichtste) frontpixel van het blok binnen het vak (§0 nr. 6)
            pts = [(yy, xx) for yy in (2*j, 2*j+1) for xx in (2*i, 2*i+1) if ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 and a[yy, xx, 3] > 0]
            if pts and md == 'meest':   # meest voorkomende frontkleur binnen het vak (oogring + iris, Lunacrim)
                ks = [kleur.key(a[t][:3]) for t in pts]; best = max(set(ks), key=lambda q: (ks.count(q), -sum(map(int, q.split(','))))); oog = pts[ks.index(best)]
            elif pts and md in ('glans', 'pupil'):   # opbouw van het oog uit het model (GEZICHT-tabel in ICOON_WERKWIJZE §3)
                vk = [(yy, xx) for yy in range(H) for xx in range(W) if ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 and a[yy, xx, 3] > 0]
                som = lambda t: int(a[t][:3].astype(int).sum())
                uit = (max if md == 'glans' else min)(vk, key=som)   # glans: lichtste pixel van het hele oog; pupil: donkerste
                oog = uit if uit in pts else (min if md == 'glans' else max)(pts, key=som)
            elif pts: oog = (max if md == 'licht' else min)(pts, key=lambda t: int(a[t][:3].astype(int).sum()))
            if oog and pts: gez.setdefault(vi, []).append((j, i)); break
        if oog: idx[j, i] = vast.get(kleur.key(a[oog][:3]), 15); continue
        px = b[op & ~lb][:, :3]; u, n = np.unique(px, axis=0, return_counts=True)
        if n.max() == 1: c = u[np.argmin(((u - px.mean(0)) ** 2).sum(1))]
        else: c = u[np.lexsort((u.astype(int).sum(1), -n))[0]]
        idx[j, i] = vast[kleur.key(c)]
p = np.pad(vol, 1); rand = vol & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]); idx[rand] = 15
# vlekken weg (Jordi 16 dec: "Er komen heel vaak vlekken, dat is niet de bedoeling"; ICOON_WERKWIJZE §0 nr. 14):
# een groepje van <= `vlek_max` (2) pixels van één kleur binnen een deel, niet de rand en niet uit een gezichtsvak, krijgt
# de kleur die er het meest omheen ligt (4-buren). Herhaald tot er niets meer verandert; gelogd in rapport.txt.
beschermd = rand.copy()
for ex0, ey0, ex1, ey1 in cfg.get('details', []):   # bedoelde kleine details buiten het gezicht (stippen, lampjes), frontcoördinaten
    for j in range(h):
        for i in range(w):
            if any(ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 for yy in (2*j, 2*j+1) for xx in (2*i, 2*i+1)): beschermd[j, i] = True
PL = kleur.lab(kleur.lpal(kc['pal']))
verwant = lambda k1, k2: k1 in (14, 15) or float(((PL[k1] - PL[k2]) ** 2).sum() ** 0.5) < cfg.get('vlek_dE', 30)   # tintruis of donker spikkeltje
for v in gez.values():
    for j, i in v: beschermd[j, i] = True
VLOG = []; VM = cfg.get('vlek_max', 2)
for _ in range(4):
    gezien = np.zeros_like(vol); veranderd = False
    for j0 in range(h):
        for i0 in range(w):
            if not vol[j0, i0] or gezien[j0, i0] or beschermd[j0, i0]: continue
            k = idx[j0, i0]; groep = [(j0, i0)]; gezien[j0, i0] = True; q = 0
            while q < len(groep):
                j, i = groep[q]; q += 1
                for dj, di in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    jj, ii = j + dj, i + di
                    if 0 <= jj < h and 0 <= ii < w and vol[jj, ii] and not gezien[jj, ii] and idx[jj, ii] == k and not beschermd[jj, ii]:
                        gezien[jj, ii] = True; groep.append((jj, ii))
            if len(groep) > VM: continue
            bur = [idx[j + dj, i + di] for j, i in groep for dj, di in ((1, 0), (-1, 0), (0, 1), (0, -1))
                   if 0 <= j + dj < h and 0 <= i + di < w and vol[j + dj, i + di] and (j + dj, i + di) not in groep and not rand[j + dj, i + di]]
            if not bur: continue
            nieuw = max(set(bur), key=lambda t: (bur.count(t), -t))
            if nieuw == k or not verwant(k, nieuw): continue   # afwijkende kleur (stip, lampje, oog) blijft
            for j, i in groep: idx[j, i] = nieuw
            VLOG.append(f'vlek {groep}: {k} -> {nieuw}'); veranderd = True
    if not veranderd: break
ys, xs = np.where(vol); cy, cx = ys.min(), xs.min(); idx = idx[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; h, w = idx.shape   # lege randen na de reductie weg
assert w <= 32 and h <= 32, (w, h)
f1 = np.zeros((32, 32), np.uint8); top = max(0, min(cfg.get('onder', 29) + 1 - h, 32 - h)); lx = (32 - w) // 2; f1[top:top + h, lx:lx + w] = idx
for x, y, v, _ in cfg.get('fixes', []): f1[y, x] = v
json.dump({str(k): [[int(i - cx + lx), int(j - cy + top), int(f1[j - cy + top, i - cx + lx])] for j, i in v] for k, v in gez.items()}, open(U + 'gezicht.json', 'w'))
P = kleur.lpal(kc['pal']); pal = [int(v) for c in P for v in c]
out = Image.fromarray(np.vstack([f1, frame2.maak(f1)]), 'P'); out.putpalette(pal); out.save(U + 'icon.png', transparency=0)
frs = [Image.fromarray(f, 'P') for f in (f1, frame2.maak(f1))]
for f in frs: f.putpalette(pal)
frs[0].save(U + 'icon_anim.gif', save_all=True, append_images=[frs[1]], duration=400, loop=0, transparency=0, disposal=2)
open(U + 'rapport.txt', 'w').write(f"half_icoon: {cfg['model']} {w}x{h} oy{oy} ox{ox} pal{kc['pal']} ({kc['pal_reden']})\n" + f"vlekken weg: {len(VLOG)}\n" + ''.join(l + '\n' for l in VLOG))
print(w, h)
