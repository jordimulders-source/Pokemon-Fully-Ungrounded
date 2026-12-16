"""Icoon = vlakverkleining van het model (Jordi 15 dec, §0 nr. 39: vorm en volume van het model moeten blijven).
Geen 'donker wint', geen verdikken, geen varianten op rondheid: die vervormden het silhouet (Scrapstack, Baltoy).
1. model zonder achtergrond, bijgesneden; 2. BOX-verkleining naar de icoonhoogte (elk icoonpixel = gemiddelde van
zijn vlak in het model, dus licht/schaduw blijft); 3. kwantiseren naar `kleuren` (mediaan-snede) en met kleur.py
naar het icoonpalet (palet met de hand, `pal` + `pal_reden`); 4. rand van het silhouet index 15; 5. frame 2 (frame2.py).
python3 vlak_naar_icoon.py <config.json>
config: {"model", "uit", "h": 21, "kleuren": 10, "alfa": 0.5, "kleurcfg": {"pal": n, "pal_reden": "...", ...}, "crop": [x0,y0,x1,y1]}"""
import sys as _s
if __name__ == '__main__' and '--toch' not in _s.argv: _s.exit('VERVALLEN (16 dec): gebruik de methodiek in docs/lessen/ICOON_WERKWIJZE.md (§2, §4, §8).')
import os, sys, json, numpy as np
from PIL import Image
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_); import kleur, frame2
R = os.path.abspath(H_ + '/../../../..') + '/'
cfg = json.load(open(sys.argv[1])); U = R + cfg['uit'] + '/'; os.makedirs(U, exist_ok=True)
kc = cfg['kleurcfg']; assert isinstance(kc.get('pal'), int) and kc.get('pal_reden'), 'pal + pal_reden verplicht'
m = Image.open(R + cfg['model']).convert('RGBA')
if cfg.get('crop'): m = m.crop(tuple(cfg['crop']))
a = np.array(m)
if a[..., 3].min() == 255:   # geen alfa: achtergrond = kleur van de hoek, alleen het aaneengesloten deel vanaf de rand
    from scipy import ndimage
    bg = np.abs(a[..., :3].astype(int) - a[0, 0, :3]).sum(2) < 40
    lab, _ = ndimage.label(bg); rand = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    a[np.isin(lab, list(rand)), 3] = 0
m = Image.fromarray(a); bb = m.getbbox(); m = m.crop(bb)
h = int(cfg['h']); w = max(1, round(m.width * h / m.height))
# BOX op voorvermenigvuldigde kleur, zodat de achtergrond niet in de randkleur lekt
pm = np.array(m).astype(float); al = pm[..., 3:] / 255; pm[..., :3] *= al
s = np.array(Image.fromarray(pm.astype(np.uint8)).resize((w, h), Image.BOX)).astype(float)
s_al = np.array(Image.fromarray((al[..., 0] * 255).astype(np.uint8)).resize((w, h), Image.BOX)).astype(float) / 255
vol = s_al >= cfg.get('alfa', 0.5)
rgb = np.where(vol[..., None], s[..., :3] / np.maximum(s_al[..., None], 1e-3), 0).clip(0, 255).astype(np.uint8)
q = Image.fromarray(rgb).quantize(cfg.get('kleuren', 10), method=Image.MEDIANCUT, dither=0).convert('RGB')
if cfg.get('ref'):   # elk pixel naar de dichtstbijzijnde kleur van de front (kwantiseren als onderlaag, GEMINI.md); kleurcfg.vast per frontkleur
    fa = np.array(Image.open(R + cfg['ref']).convert('RGBA'))[:64]; fp = np.unique(fa[..., :3][fa[..., 3] > 0], axis=0)
    fl = kleur.lab(fp); ql = kleur.lab(rgb.reshape(-1, 3)).reshape(-1, 3)
    q = Image.fromarray(fp[((ql[:, None, :] - fl[None]) ** 2).sum(2).argmin(1)].reshape(rgb.shape).astype(np.uint8))
qa = np.array(q)
if cfg.get('modus') == 'meest':   # per blok de meest voorkomende modelkleur (gelijkspel: donkerste); geen menging, dus geen brei (Missingraph., 15 dec)
    src = np.array(m); sc = h / m.height
    for j in range(h):
        for i in range(w):
            ya, yb = int(j / sc), max(int(j / sc) + 1, int(round((j + 1) / sc))); xa, xb = int(i / sc), max(int(i / sc) + 1, int(round((i + 1) / sc)))
            blk = src[ya:yb, xa:xb].reshape(-1, 4); blk = blk[blk[:, 3] > 0][:, :3]
            if not len(blk): continue
            u, n = np.unique(blk, axis=0, return_counts=True); k = np.lexsort((u.astype(int).sum(1), -n))[0]; qa[j, i] = u[k]
if cfg.get('lijnen'):   # harde lijnen zoals de sprite (Jordi 15 dec: "de lijnen ... moeten harder, zoals de sprite, zodat het niet op een pixelbrei lijkt"):
    # een blok wordt lijn als minstens `aandeel` van zijn pixels lijnkleur is; dan de donkerste lijnkleur van het blok
    lk = {tuple(map(int, c.split(','))) for c in cfg['lijnen']['kleuren']}; th = cfg['lijnen'].get('aandeel', 0.3)
    src = np.array(m); sc = h / m.height
    for j in range(h):
        for i in range(w):
            if not vol[j, i]: continue
            ya, yb = int(j / sc), max(int(j / sc) + 1, int(round((j + 1) / sc))); xa, xb = int(i / sc), max(int(i / sc) + 1, int(round((i + 1) / sc)))
            blk = src[ya:yb, xa:xb].reshape(-1, 4); n = len(blk); blk = [tuple(int(v) for v in b[:3]) for b in blk if b[3] > 0 and tuple(int(v) for v in b[:3]) in lk]
            if n and len(blk) / n >= th: qa[j, i] = min(blk, key=sum)
if cfg.get('ogen'):   # oogvak (§0 nr. 6): binnen het oog wint de donkerste (of lichtste) frontpixel van het blok, zodat de pupil blijft
    bx, by = bb[0], bb[1]; sc = h / m.height; src = np.array(m.convert('RGB')).astype(int); sl = src.sum(2); sa = np.array(m)[..., 3] > 0
    for x0, y0, x1, y1, *modus in cfg['ogen']:
        licht = modus and modus[0] == 'licht'
        for j in range(h):
            for i in range(w):
                ya, yb = int(j / sc), max(int(j / sc) + 1, int((j + 1) / sc)); xa, xb = int(i / sc), max(int(i / sc) + 1, int((i + 1) / sc))
                ys_ = [y for y in range(ya, yb) if y0 <= y + by < y1]; xs_ = [x for x in range(xa, xb) if x0 <= x + bx < x1]
                pts = [(y, x) for y in ys_ for x in xs_ if y < sl.shape[0] and x < sl.shape[1] and sa[y, x]]
                if not pts or not vol[j, i]: continue
                y, x = (max if licht else min)(pts, key=lambda t: sl[t]); qa[j, i] = src[y, x]
rgba = np.dstack([qa, np.where(vol, 255, 0).astype(np.uint8)])
if cfg.get('auto_vast') and cfg.get('ref'):   # per frontkleur de paletkleur met de kleinste afstand, kleurtoon zwaarder dan helderheid (§0 nr. 17)
    P_ = kleur.lpal(kc['pal']); pl = kleur.lab(P_[1:]); vast = dict(kc.get('vast', {}))
    for c in fp:
        if kleur.key(c) in vast: continue
        l = kleur.lab(c[None])[0]
        if l[0] < 22: vast[kleur.key(c)] = 15; continue            # lijnkleur
        d = 0.35 * (pl[:, 0] - l[0]) ** 2 + (pl[:, 1] - l[1]) ** 2 + (pl[:, 2] - l[2]) ** 2
        vast[kleur.key(c)] = int(np.argmin(d)) + 1
    kc = dict(kc, vast=vast)
idx, PAL, krap = kleur.vertaal(rgba, kc); idx = idx.astype(int); idx[~vol] = 0
# rand: elk silhouetpixel met een lege 4-buur wordt 15
p = np.pad(vol, 1); rand = vol & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
if cfg.get('rand', True): idx[rand] = 15   # rand: false voor soorten zonder doorlopende omlijning (Missingraph., Jordi 15 dec: "zwarte omlijning die niet helemaal klopt")
f1 = np.zeros((32, 32), np.uint8); oy = cfg.get('onder', 29) + 1 - h; ox = (32 - w) // 2
f1[oy:oy + h, ox:ox + w] = idx
for x, y, v, r in cfg.get('fixes', []): f1[y, x] = v   # gelogde pixelfixes, coördinaten in frame 1
out = Image.fromarray(np.vstack([f1, frame2.maak(f1)]), 'P'); P = kleur.lpal(PAL)
pal = [int(v) for c in P for v in c]; out.putpalette(pal); out.save(U + 'icon.png', transparency=0)
fr = [Image.fromarray(f, 'P') for f in (f1, frame2.maak(f1))]
for f in fr: f.putpalette(pal)
fr[0].save(U + 'icon_anim.gif', save_all=True, append_images=[fr[1]], duration=400, loop=0, transparency=0, disposal=2)
open(U + 'rapport.txt', 'w').write(f"vlak_naar_icoon: model {cfg['model']}, {w}x{h}, pal{PAL} ({kc['pal_reden']})\n{krap}\n")
print(f'{w}x{h} pal{PAL}')
