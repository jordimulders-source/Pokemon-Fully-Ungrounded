# Ellips fitten op de kopomtrek van het model (zonder snuit en zonder de onderkant die in de bol overgaat)
import numpy as np, json; from PIL import Image
r = json.load(open('../sprite_r2/raster.json'))
a = np.asarray(Image.open('../model/model.png').convert('RGB')).astype(int); bg = a.min(2) >= 248
R, G, B = a[..., 0], a[..., 1], a[..., 2]; L = .3 * R + .59 * G + .11 * B
blue = ((G < 170) & (B - R > 50)) | (L < 70)
def cu(X): return (X - r['phx'] - .5) / r['px']
def cv(Y): return (Y - r['phy'] - .5) / r['py']
def MX(u): return int(round(r['phx'] + .5 + u * r['px']))
def MY(v): return int(round(r['phy'] + .5 + v * r['py']))
pts = []
for Y in range(MY(14), MY(27.5)):           # rechterkant (laatste blauw voor bol/achtergrond)
    row = blue[Y, MX(24):MX(34)]
    idx = np.where(row)[0]
    if len(idx): pts.append((cu(MX(24) + idx[-1] + 1), cv(Y), 'achter'))
for Y in range(MY(14), MY(21.0)):           # voorhoofd links (boven de snuit)
    idx = np.where(~bg[Y, MX(11):MX(26)])[0]
    if len(idx): pts.append((cu(MX(11) + idx[0]), cv(Y), 'voorhoofd'))
for X in range(MX(16.5), MX(31.5)):         # bovenkant
    idx = np.where(~bg[MY(12):MY(22), X])[0]
    if len(idx): pts.append((cu(X), cv(MY(12) + idx[0]), 'boven'))
for X in range(MX(22.0), MX(30.5)):         # onderkant achter (kaak -> nek), laatste blauw
    idx = np.where(blue[MY(24):MY(31), X])[0]
    if len(idx): pts.append((cu(X), cv(MY(24) + idx[-1] + 1), 'onder'))
P = np.array([(p[0], p[1]) for p in pts])
# as-parallelle ellips: A x^2 + B y^2 + C x + D y = 1
M = np.c_[P[:, 0] ** 2, P[:, 1] ** 2, P[:, 0], P[:, 1]]
co, *_ = np.linalg.lstsq(M, np.ones(len(P)), rcond=None)
A, Bq, C, D = co
cx, cy = -C / (2 * A), -D / (2 * Bq)
k = 1 + A * cx ** 2 + Bq * cy ** 2
ax, ay = np.sqrt(k / A), np.sqrt(k / Bq)
res = np.hypot((P[:, 0] - cx) / ax, (P[:, 1] - cy) / ay) - 1
print('ellips midden (%.2f, %.2f) halve assen %.2f x %.2f, rest-mediaan %.3f (rel)' % (cx, cy, ax, ay, np.median(np.abs(res))))
for naam in ('achter', 'voorhoofd', 'boven', 'onder'):
    k2 = np.array([p[2] == naam for p in pts])
    print('  %-9s n %4d gem. afwijking %+.3f (rel), dus %+.2f cel' % (naam, k2.sum(), res[k2].mean(), res[k2].mean() * (ax + ay) / 2))
json.dump(dict(cx=cx, cy=cy, ax=ax, ay=ay), open('kop_ellips.json', 'w'))
