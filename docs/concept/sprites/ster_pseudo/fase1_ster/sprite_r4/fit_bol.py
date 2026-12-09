# Cirkel fitten op de vrije bolomtrek van het model (1024 px), in celcoordinaten (cel i = [i, i+1))
import numpy as np, json; from PIL import Image
r = json.load(open('../sprite_r2/raster.json'))
a = np.asarray(Image.open('../model/model.png').convert('RGB')).astype(int)
bg = a.min(2) >= 248
nb = np.zeros_like(bg)
nb[1:-1, 1:-1] = (~bg[1:-1, 1:-1]) & (bg[:-2, 1:-1] | bg[2:, 1:-1] | bg[1:-1, :-2] | bg[1:-1, 2:])
Y, X = np.where(nb)
u = (X - r['phx'] - 0.5) / r['px']; v = (Y - r['phy'] - 0.5) / r['py']
cx, cy = 31.75, 35.5
dd = np.hypot(u - cx, v - cy); ang = np.degrees(np.arctan2(v - cy, u - cx))   # 0 = rechts, 90 = onder
sel = (dd > 9) & (dd < 13.5) & (
    ((ang > 150) | (ang < -165)) |            # links (boven de arm/onder de arm apart hieronder)
    ((ang > 95) & (ang < 150)) |              # linksonder
    ((ang > -20) & (ang < 20)))               # rechts
# arm (links, rij 31-38, u < 21) en poten eruit
sel &= ~((u < 21) & (v > 30.5) & (v < 38))
sel &= ~((v > 44.8))                          # onderkant raakt de poten; die punten apart
pts = np.c_[u[sel], v[sel]]
for it in range(5):
    A = np.c_[2 * pts[:, 0], 2 * pts[:, 1], np.ones(len(pts))]
    b = (pts ** 2).sum(1)
    (x0, y0, c), *_ = np.linalg.lstsq(A, b, rcond=None)
    R = np.sqrt(c + x0 ** 2 + y0 ** 2)
    res = np.abs(np.hypot(pts[:, 0] - x0, pts[:, 1] - y0) - R)
    pts = pts[res < max(0.35, 2.5 * np.median(res))]
print('cirkel (cellen): midden %.2f %.2f straal %.2f, punten %d, rest-mediaan %.3f' % (x0, y0, R, len(pts), np.median(res)))
json.dump(dict(cx=x0, cy=y0, R=R), open('cirkel.json', 'w'))
# afwijking per hoek (welke kant is niet rond in het model)
A2 = np.degrees(np.arctan2(pts[:, 1] - y0, pts[:, 0] - x0)); D2 = np.hypot(pts[:, 0] - x0, pts[:, 1] - y0) - R
for lo in range(-180, 180, 20):
    k = (A2 >= lo) & (A2 < lo + 20)
    if k.any(): print('hoek %4d..%4d  n %4d  afwijking %+.2f' % (lo, lo + 20, k.sum(), D2[k].mean()))
