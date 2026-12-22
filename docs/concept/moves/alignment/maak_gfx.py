"""Alignment: knipt de zes losse hemellichamen van Regicosmo uit zijn goedgekeurde model en verkleint ze (geen hertekening).
Gebruik (vanuit de repo): python3 docs/concept/moves/alignment/maak_gfx.py
Schrijft graphics/battle_anims/sprites/fu_align_bodies.png (6 frames 32x32 onder elkaar) en drukt het palet voor de C-code af."""
import numpy as np
from collections import deque
from PIL import Image
im = Image.open('docs/concept/sprites/regicosmo/model.png').convert('RGB')
a = np.asarray(im).astype(int)
H, W, _ = a.shape
wit = a.min(2) > 236
buiten = np.zeros((H, W), bool); q = deque([(0, 0)]); buiten[0, 0] = True
while q:
    y, x = q.popleft()
    for v, u in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
        if 0 <= v < H and 0 <= u < W and wit[v, u] and not buiten[v, u]: buiten[v, u] = True; q.append((v, u))
S = W / 900  # grenzen gemeten op een model van 900 px breed: ijs, Saturnus, bruine rots, maan, blauwe rots, zandrots
VAK = [(226, 165, 314, 252), (598, 166, 722, 252), (224, 282, 320, 386), (586, 292, 684, 386), (334, 368, 432, 444), (466, 380, 556, 460)]
KLEIN = 5.0  # modelpixels (op 900 px) per spritepixel
frames = []
for x0, y0, x1, y1 in VAK:
    x0, y0, x1, y1 = (round(v * S) for v in (x0, y0, x1, y1))
    m = ~buiten[y0:y1, x0:x1]
    ys, xs = np.where(m)
    y0, y1, x0, x1 = y0 + ys.min(), y0 + ys.max() + 1, x0 + xs.min(), x0 + xs.max() + 1
    m = ~buiten[y0:y1, x0:x1]; f = KLEIN * S
    w, h = round((x1 - x0) / f), round((y1 - y0) / f)
    f32 = np.zeros((32, 32, 4), np.uint8); ox, oy = (32 - w) // 2, (32 - h) // 2
    for y in range(h):
        for x in range(w):
            sy, ey = int(y * (y1-y0) / h), int((y+1) * (y1-y0) / h); sx, ex = int(x * (x1-x0) / w), int((x+1) * (x1-x0) / w)
            mm = m[sy:ey, sx:ex]
            if mm.mean() < 0.5: continue
            f32[oy+y, ox+x] = (*np.median(a[y0+sy:y0+ey, x0+sx:x0+ex][mm], axis=0).astype(int), 255)
    frames.append(f32)
vel = np.concatenate(frames); dek = vel[..., 3] > 0
pix = vel[dek][:, :3].astype(float)
sat = frames[1][frames[1][..., 3] > 0][:, :3]  # Saturnus telt zwaarder, anders verdwijnt zijn oranje uit het palet
strip = Image.fromarray(np.concatenate([vel[dek][:, :3]] + [sat] * 5).reshape(1, -1, 3))
pal = np.array(strip.quantize(15, method=Image.Quantize.MEDIANCUT, kmeans=8).getpalette()[:45]).reshape(-1, 3)
pal = pal[np.argsort(pal.sum(1))]
idx = np.zeros(dek.shape, np.uint8)
idx[dek] = 1 + ((pix[:, None] - pal[None]) ** 2).sum(2).argmin(1)
uit = Image.fromarray(idx, 'P')
uit.putpalette([255, 0, 255] + [int(v) for v in pal.ravel()] + [0] * (768 - 48))
uit.save('graphics/battle_anims/sprites/fu_align_bodies.png', bits=4)
print(', '.join('RGB(%d, %d, %d)' % tuple(int(v) >> 3 for v in p) for p in pal))
