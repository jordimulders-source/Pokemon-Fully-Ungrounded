"""Icoon = exacte 2x2-reductie van de front (methode Krassault, half2.py): elk icoonpixel komt uit zijn eigen 2x2-blok, niets getekend.
Regels per blok: >=3 leeg -> leeg; >= `lijn_min` lijnpixels (frontkleur met L < `lijn_L`) -> donkerste lijnkleur;
anders de meest voorkomende niet-lijnkleur (gelijkspel: gemiddelde dichtst bij) -> kleurcfg.vast -> palet. Rand van het silhouet 15.
python3 half_icoon.py <config.json>  config: model, uit, kleurcfg{pal,pal_reden,vast}, oy, ox (0/1), lijn_min (2), lijn_L (22), onder (29), fixes,
ogen: [[x0,y0,x1,y1,modus]] in frontcoördinaten (ook voor de mond); modus donker/licht/meest/glans/pupil (ICOON_WERKWIJZE §3)"""
import os, sys, json, numpy as np
from PIL import Image
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_); import kleur, frame2
R = os.path.abspath(H_ + '/../../../..') + '/'
cfg = json.load(open(sys.argv[1])); U = R + cfg['uit'] + '/'
if not cfg.get('ogen') and not cfg.get('geen_gezicht'):
    sys.exit('STOP: geen gezichtstabel. Ogen en mond mogen nooit ontbreken (ICOON_WERKWIJZE §0 nr. 15): zet ze in "ogen", of "geen_gezicht": "<reden>" als de soort echt geen ogen en mond heeft.')
os.makedirs(U, exist_ok=True)
kc = cfg['kleurcfg']; vast = kc['vast']
fr = np.array(Image.open(R + cfg['model']).convert('RGBA'))[:64]
x0, y0, x1, y1 = Image.fromarray(fr).getbbox(); oy, ox = cfg.get('oy', 0), cfg.get('ox', 0)
fr = np.pad(fr, ((1, 2), (1, 2), (0, 0))); a = fr[y0 + 1 - oy:y1 + 2, x0 + 1 - ox:x1 + 2]; H, W = a.shape[:2]; h, w = (H + 1) // 2, (W + 1) // 2
a = np.pad(a, ((0, 2 * h - H), (0, 2 * w - W), (0, 0)))
L = kleur.lab(a[..., :3].reshape(-1, 3)).reshape(H + 2 * h - H, -1, 3)[..., 0]
lijn = (L < cfg.get('lijn_L', 22)) & (a[..., 3] > 0)
for c in cfg.get('geen_lijn', []): lijn &= ~(a[..., :3] == [int(v) for v in c.split(',')]).all(2)   # donkere schaduwkleur die geen lijn is (Lunacrim)
FY, FX = y0 + 1 - oy - 1, x0 + 1 - ox - 1   # frontcoördinaat = blokcoördinaat + (FY, FX)
GF = [(k, v) for k, v in enumerate(cfg.get('ogen', [])) if v[4] == 'gf']   # 'gf' (Jordi 17 dec, §0 nr. 30): oog vertalen zoals Game Freak: 1 pupilpixel + 1 witpixel op hun plek uit het model
if GF:
    ORIG = [k for k, v in enumerate(cfg['ogen']) if v[4] != 'gf']
    cfg = dict(cfg); cfg['oog_vrij'] = list(cfg.get('oog_vrij', [])) + [v[:4] for _, v in GF]; cfg['ogen'] = [v for v in cfg['ogen'] if v[4] != 'gf']
if cfg.get('ogen_raster'):   # Jordi 17 dec (§0 nr. 39): "ogen en gezicht ... niet goed naar verhouding geschaald": elk vak = ceil(w/2) x ceil(h/2) blokken met de meeste overlap; rest van het oog via oog_vrij
    def _snap(a0, a1, F):
        n = (a1 - a0 + 1) // 2; best = max(range((a0 - F) // 2 - 1, (a1 - F) // 2 + 1), key=lambda i0: len(set(range(a0, a1)) & set(range(2 * i0 + F, 2 * (i0 + n) + F))))
        return 2 * best + F, 2 * (best + n) + F
    cfg = dict(cfg); ORIGV = [v[:4] for v in cfg['ogen']]
    cfg['oog_vrij'] = list(cfg.get('oog_vrij', [])) + [v[:4] for v in cfg['ogen'] if v[4] != 'gf']
    SN = cfg['ogen_raster'] if isinstance(cfg['ogen_raster'], list) else range(len(cfg['ogen']))   # lijst = alleen die vakken (een golvende mond over 2 rijen niet: dan valt hij half weg)
    cfg['oog_vrij'] = [b for b in cfg['oog_vrij'] if b not in [v[:4] for k, v in enumerate(cfg['ogen']) if k not in SN]]
    cfg['ogen'] = [[*_snap(v[0], v[2], FX)[:1], *_snap(v[1], v[3], FY)[:1], _snap(v[0], v[2], FX)[1], _snap(v[1], v[3], FY)[1], *v[4:]] if k in SN else v for k, v in enumerate(cfg['ogen'])]
else: ORIGV = None
idx = np.zeros((h, w), int); vol = np.zeros((h, w), bool); gez = {}   # gezichtsvak -> icoonpixels (voor gezicht_check)
for j in range(h):
    for i in range(w):
        b = a[2*j:2*j+2, 2*i:2*i+2].reshape(-1, 4); lb = lijn[2*j:2*j+2, 2*i:2*i+2].reshape(-1); op = b[:, 3] > 0
        if op.sum() < 2: continue
        vol[j, i] = True
        if cfg.get('ogen') and any(ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 for ex0, ey0, ex1, ey1, *_ in cfg['ogen'] for yy in (2*j, 2*j+1) for xx in (2*i, 2*i+1)): pass
        elif (lb.sum() >= cfg.get('lijn_min', 2) or not (op & ~lb).any()) and not (any(vx0 <= xx + FX < vx1 and vy0 <= yy + FY < vy1 for vx0, vy0, vx1, vy1 in cfg.get('oog_vrij', []) for yy in (2*j, 2*j+1) for xx in (2*i, 2*i+1)) and (op & ~lb).any()):
            # oog_vrij (Jordi 17 dec, §0 nr. 29 "De ogen ontbreken telkens"): rond het oog wint de lijn niet maar de deelkleur uit het model, zodat het oog los staat
            c = min((tuple(x[:3]) for x in b[op & lb]), key=lambda t: sum(map(int, t))); idx[j, i] = vast.get(kleur.key(c), 15); continue
        oog = None
        for vi, (ex0, ey0, ex1, ey1, md, *pk) in enumerate(cfg.get('ogen', [])):   # oogvak: donkerste (of lichtste) frontpixel van het blok binnen het vak (§0 nr. 6)
            pts = [(yy, xx) for yy in (2*j, 2*j+1) for xx in (2*i, 2*i+1) if ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 and a[yy, xx, 3] > 0]
            if ORIGV and pts:   # ogen_raster: kies uit de pixels van het echte oog (oorspronkelijk vak), anders uit het blok
                o0, o1, o2, o3 = ORIGV[vi]; pts = [t for t in pts if o0 <= t[1] + FX < o2 and o1 <= t[0] + FY < o3] or pts
            if pts and md == 'meest':   # meest voorkomende frontkleur binnen het vak (oogring + iris, Lunacrim)
                ks = [kleur.key(a[t][:3]) for t in pts]; best = max(set(ks), key=lambda q: (ks.count(q), -sum(map(int, q.split(','))))); oog = pts[ks.index(best)]
            elif pts and md in ('glans', 'pupil'):   # opbouw van het oog uit het model (GEZICHT-tabel in ICOON_WERKWIJZE §3)
                vk = [(yy, xx) for yy in range(H) for xx in range(W) if ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 and a[yy, xx, 3] > 0]
                if ORIGV: o0, o1, o2, o3 = ORIGV[vi]; vk = [t for t in vk if o0 <= t[1] + FX < o2 and o1 <= t[0] + FY < o3] or vk
                if pk and md == 'pupil': vk = [t for t in vk if kleur.key(a[t][:3]) in pk[0]] or vk   # pupilkleuren uit het model (17 dec, §0 nr. 31: omlijning die donkerder is dan de pupil telt niet)
                som = lambda t: int(a[t][:3].astype(int).sum())
                uit = (max if md == 'glans' else min)(vk, key=som)   # glans: lichtste pixel van het hele oog; pupil: donkerste
                oog = uit if uit in pts else (min if md == 'glans' else max)(pts, key=som)
            elif pts: oog = (max if md == 'licht' else min)(pts, key=lambda t: int(a[t][:3].astype(int).sum()))
            if oog and pts: gez.setdefault(vi, []).append((j, i)); oog_vi = vi; break
        if oog:
            idx[j, i] = vast.get(kleur.key(a[oog][:3]), 15)
            if oog_vi in cfg.get('oog_15', []) and md not in ('glans', 'pupil'): idx[j, i] = 15   # oog_15 (17 dec, proef): de donkerste oogtoon wordt lijnkleur 15, zoals de ogen in de officiële iconen
            continue
        px = b[op & ~lb][:, :3]
        if any(vx0 <= xx + FX < vx1 and vy0 <= yy + FY < vy1 for vx0, vy0, vx1, vy1 in cfg.get('oog_vrij', []) for yy in (2*j, 2*j+1) for xx in (2*i, 2*i+1)):
            ld = np.array([vast.get(kleur.key(c), 15) not in (14, 15) for c in px])   # oog_vrij: tinten die op 14/15 staan (wenkbrauw, ooglijn) winnen hier niet
            if ld.any(): px = px[ld]
        u, n = np.unique(px, axis=0, return_counts=True)
        if n.max() == 1: c = u[np.argmin(((u - px.mean(0)) ** 2).sum(1))]
        else: c = u[np.lexsort((u.astype(int).sum(1), -n))[0]]
        idx[j, i] = vast[kleur.key(c)]
if GF: gez = {ORIG[k]: v for k, v in gez.items()}   # sleutels terug naar de oorspronkelijke vakvolgorde
for k, (ex0, ey0, ex1, ey1, *_) in GF:
    pts = [(yy, xx) for yy in range(H) for xx in range(W) if ex0 <= xx + FX < ex1 and ey0 <= yy + FY < ey1 and a[yy, xx, 3] > 0]
    som = {t: int(a[t][:3].astype(int).sum()) for t in pts}
    don = [t for t in pts if vast.get(kleur.key(a[t][:3]), 15) in (14, 15)]   # het zwart van het oog (lijn-/pupiltinten)
    if not don: don = [min(pts, key=som.get)]
    mx = max(som.values()); wit = [t for t in pts if som[t] >= mx - 60 and t not in don and mx >= 600]   # wit/glans van het oog, als het model het heeft
    blok = lambda L: (int(round(np.mean([t[0] for t in L]) - 0.5)) // 2, int(round(np.mean([t[1] for t in L]) - 0.5)) // 2)
    pj, pi = blok(don); pc = vast.get(kleur.key(a[min(don, key=som.get)][:3]), 15)
    idx[pj, pi] = pc; gez.setdefault(k, []).append((pj, pi))
    if wit:
        wj, wi = blok(wit)
        if (wj, wi) == (pj, pi):   # zelfde blok: wit naar de kant waar het wit in het model ligt
            dy = np.mean([t[0] for t in wit]) - np.mean([t[0] for t in don]); dx = np.mean([t[1] for t in wit]) - np.mean([t[1] for t in don])
            wj, wi = (pj + int(np.sign(dy)), pi) if abs(dy) > abs(dx) else (pj, pi + int(np.sign(dx)))
        if (wj, wi) != (pj, pi) and 0 <= wj < h and 0 <= wi < w and vol[wj, wi]:
            idx[wj, wi] = vast.get(kleur.key(a[max(wit, key=som.get)][:3]), 3); gez.setdefault(k, []).append((wj, wi))
p = np.pad(vol, 1); rand = vol & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]); idx[rand] = 15
# Geen opruimstap na de reductie (vlekken weghalen gaf effen vlakken en kostte ogen, Jordi 16 dec; ICOON_WERKWIJZE §0 nr. 14-15):
# vlekken worden voorkomen in de kleurtabel (één deel = één kleurfamilie).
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
open(U + 'rapport.txt', 'w').write(f"half_icoon: {cfg['model']} {w}x{h} oy{oy} ox{ox} pal{kc['pal']} ({kc['pal_reden']})\n")
print(w, h)
