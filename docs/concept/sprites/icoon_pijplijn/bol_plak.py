"""Ronde delen (bollen) apart uit de front verkleinen en over het icoon leggen (Jordi 15 dec: "de bollen van cosmodome moeten ronder").
Per bol (cx, cy, r in frontcoördinaten): icoonpixels binnen de verkleinde cirkel krijgen de meest voorkomende frontkleur van hun blok
(alleen frontpixels binnen de cirkel), via kleurcfg.vast naar het palet; de ring eromheen wordt 15. Frame 2 opnieuw met frame2.py.
python3 bol_plak.py <config.json>   config = vlak_naar_icoon-config + "bollen": [[cx,cy,r],...], "bron": map met icon.png"""
import os, sys, json, numpy as np
from PIL import Image
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_); import kleur, frame2
R = os.path.abspath(H_ + '/../../../..') + '/'
cfg = json.load(open(sys.argv[1])); U = R + cfg['uit'] + '/'; os.makedirs(U, exist_ok=True)
ic = Image.open(R + cfg['bron'] + '/icon.png'); pal = ic.getpalette(); f1 = np.array(ic)[:32].copy()
fr = np.array(Image.open(R + cfg['model']).convert('RGBA'))[:64]
bx0, by0, bx1, by1 = Image.fromarray(fr).getbbox(); h = cfg['h']; s = h / (by1 - by0); w = round((bx1 - bx0) * s)
ox = (32 - w) // 2; oy = cfg.get('onder', 29) + 1 - h; vast = cfg['kleurcfg']['vast']
yy, xx = np.mgrid[0:64, 0:64]
for cx, cy, r in cfg['bollen']:
    icx, icy, iR = (cx + .5 - bx0) * s + ox, (cy + .5 - by0) * s + oy, r * s
    for j in range(int(icy - iR - 1), int(icy + iR + 2)):
        for i in range(int(icx - iR - 1), int(icx + iR + 2)):
            d = np.hypot(i + .5 - icx, j + .5 - icy)
            if d > iR + .5: continue
            if d > iR - .6: f1[j, i] = 15; continue
            fx0, fx1 = (i - ox) / s + bx0, (i + 1 - ox) / s + bx0; fy0, fy1 = (j - oy) / s + by0, (j + 1 - oy) / s + by0
            m = (xx >= int(fx0)) & (xx < max(int(fx0) + 1, round(fx1))) & (yy >= int(fy0)) & (yy < max(int(fy0) + 1, round(fy1))) & (np.hypot(xx + .5 - cx - .5, yy + .5 - cy - .5) <= r - .8) & (fr[..., 3] > 0)
            px = fr[m][:, :3]
            if not len(px): continue
            u, n = np.unique(px, axis=0, return_counts=True); c = u[np.lexsort((u.astype(int).sum(1), -n))[0]]
            f1[j, i] = vast[kleur.key(c)]
for x, y, v, _ in cfg.get('fixes', []): f1[y, x] = v
out = Image.fromarray(np.vstack([f1, frame2.maak(f1)]), 'P'); out.putpalette(pal); out.save(U + 'icon.png', transparency=0)
frs = [Image.fromarray(f, 'P') for f in (f1, frame2.maak(f1))]
for f in frs: f.putpalette(pal)
frs[0].save(U + 'icon_anim.gif', save_all=True, append_images=[frs[1]], duration=400, loop=0, transparency=0, disposal=2)
print('ok', U)
