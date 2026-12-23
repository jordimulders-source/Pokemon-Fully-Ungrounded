"""Graphics voor de gevechtsintro van La Banda (src/data/labanda_intro.h). Bron: het logo dat Jordi koos
(docs/concept/logos/la_banda/r3/gemini_r3.png, linksboven). Gebruik: python3 tools/grounded/labanda_intro.py
  labanda_logo.png + labanda_map1-3.bin: het logo in drie formaten op ware grootte (8bpp, affien, 256x256)
  labanda_tear.png + labanda_left_map.bin / labanda_right_map.bin: het beeld met het grootste logo als papier, doormidden
  gescheurd (4bpp, 512x256; elke helft een eigen laag); labanda_whole_map.bin = het hele papier, voor onder de scheur
  labanda_ring.png + ring_map.bin: omtrek voor de schokgolf; labanda_scraps.png: snippers; labanda_tear_line.bin: x van de scheur
Kleuren: 1 = kop, 2 = vlekken, 3 = ogen, 4 = wit randje, 5 = papier, 6/7 = scheurrand (wit, grijs)."""
import os, math, numpy as np
from PIL import Image, ImageDraw
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); G = R + '/graphics/battle_transitions/labanda_'
SRC = R + '/docs/concept/logos/la_banda/r3/gemini_r3.png'
C = np.array([[214, 217, 224], [0, 0, 0], [255, 255, 255], [216, 30, 32]])

def logo(n, h):
    """n x n met de kop h hoog in het midden; links gespiegeld naar rechts (de bron is symmetrisch, het raster niet)"""
    a = np.asarray(Image.open(SRC).convert('RGB')).astype(int)[60:500, 60:492]
    idx = ((a[:, :, None] - C) ** 2).sum(-1).argmin(-1)
    m = Image.fromarray(np.where((idx == 1) | (idx == 3), 255, 0).astype('uint8').copy())
    m = Image.frombytes('L', m.size, m.tobytes()); ImageDraw.floodfill(m, (0, 0), 128); b = np.asarray(m) == 128
    idx = np.where(b, 0, np.where(idx == 0, 2, idx))
    ys, xs = np.where(idx > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    s = (y1 - y0) / h; cx = (x0 + x1) / 2; top = (n - h) / 2; o = np.zeros((n, n), 'uint8'); k = 8
    for y in range(n):
        for x in range(n // 2):
            c = np.zeros(4)
            for j in range(k):
                for i in range(k):
                    sy, sx = int(y0 + (y - top + (j + .5) / k) * s), int(cx + (x - n / 2 + (i + .5) / k) * s)
                    c[idx[sy, sx] if 0 <= sy < idx.shape[0] and 0 <= sx < idx.shape[1] else 0] += 1
            o[y, x] = o[y, n - 1 - x] = c.argmax()
    return o

def rand(o, d):
    """wit randje van d pixels om de kop"""
    m = o > 0; r = m.copy(); n = int(d) + 1; h, w = o.shape; q = np.pad(m, n)
    for y in range(-n, n + 1):
        for x in range(-n, n + 1):
            if x * x + y * y <= d * d + 0.5: r |= q[n + y:n + y + h, n + x:n + x + w]
    return np.where(m, o, np.where(r, 4, 0)).astype('uint8')

def bewaar(tiles, p, bits):
    w = 16; hh = -(-len(tiles) // w); im = np.zeros((hh * 8, w * 8), 'uint8')
    for i, t in enumerate(tiles): im[i // w * 8:i // w * 8 + 8, i % w * 8:i % w * 8 + 8] = t
    q = Image.fromarray(im, 'P'); n = 256 if bits == 8 else 16
    pal = [255, 0, 255, 16, 16, 20, 255, 255, 255, 216, 30, 32] + sum([[20 * i + 40] * 3 for i in range(9)], []); q.putpalette((pal + [0] * 768)[:3 * n]); q.save(p, bits=bits)

def main():
    tiles, ids = [np.zeros((8, 8), 'uint8')], {bytes(64): 0}      # affien: geen spiegeling, bytes
    for k, (h, d) in enumerate(((56, 1.5), (96, 2), (146, 2.5)), 1):
        im = rand(logo(256, h), d); m = np.zeros((32, 32), 'uint8')
        for y in range(32):
            for x in range(32):
                t = im[y * 8:y * 8 + 8, x * 8:x * 8 + 8]; b = t.tobytes()
                if b not in ids: ids[b] = len(tiles); tiles.append(t)
                assert ids[b] < 256; m[y, x] = ids[b]
        m.tofile(G + 'map%d.bin' % k)
    bewaar(tiles, G + 'logo.png', 8)

    ring = rand(logo(256, 146), 5); ring = np.where(ring == 4, 8, 0).astype('uint8')     # schokgolf: alleen de omtrek
    et, ei, m = [np.zeros((8, 8), 'uint8')], {bytes(64): 0}, np.zeros((32, 32), 'uint8')
    for y in range(32):
        for x in range(32):
            t = ring[y * 8:y * 8 + 8, x * 8:x * 8 + 8]; b = t.tobytes()
            if b not in ei: ei[b] = len(et); et.append(t)
            m[y, x] = ei[b]
    m.tofile(G + 'ring_map.bin'); bewaar(et, G + 'ring.png', 8)

    paper = im[48:208, 8:248].copy(); paper[paper == 0] = 5       # zelfde plek als op het scherm
    rng = np.random.default_rng(7); x, dx, lijn = 116.0, 0.0, []
    for y in range(160):                                          # kartelige scheur van boven naar beneden
        if y % 5 == 0: dx = rng.uniform(-2.2, 2.2) + (120 - x) * .06
        x += dx * .6 + rng.integers(-1, 2) * .6; lijn.append(int(round(x)))
    np.array(lijn, 'uint8').tofile(G + 'tear_line.bin')
    sn = []                                                       # vier papiersnippers
    for hoeken in ([(2, 4), (12, 1), (14, 8), (5, 12)], [(4, 1), (11, 3), (9, 14), (3, 10)],
                   [(1, 8), (9, 2), (13, 12)], [(3, 3), (14, 6), (11, 11), (6, 9)]):      # 16x16, hoekig; 1 = papier, 2 = scheurrand
        v = Image.new('L', (16, 16)); ImageDraw.Draw(v).polygon(hoeken, fill=1); m = np.pad(np.array(v) > 0, 1)
        binnen = m[1:-1, 1:-1] & m[:-2, 1:-1] & m[2:, 1:-1] & m[1:-1, :-2] & m[1:-1, 2:]
        t = np.where(binnen, 1, np.where(m[1:-1, 1:-1], 2, 0)).astype('uint8')
        sn += [t[:8, :8], t[:8, 8:], t[8:, :8], t[8:, 8:]]
    bewaar(sn, G + 'scraps.png', 4)
    wl, wr = 3.0, 2.0; L, Rr = paper.copy(), paper.copy(); xs = np.arange(240)
    for y, c in enumerate(lijn):
        wl = min(max(wl + rng.uniform(-1.2, 1.2), 1), 6); wr = min(max(wr + rng.uniform(-1.2, 1.2), 1), 6)
        L[y, c:] = 0; Rr[y, :c] = 0
        L[y, max(c - int(wl), 0):c] = 6; L[y, c - int(wl) - 1] = 7
        Rr[y, c:c + int(wr)] = 6; Rr[y, c + int(wr)] = 7
    bt, bi = [np.zeros((8, 8), 'uint8')], {bytes(64): 0}
    for q, naam in ((L, 'left_map.bin'), (Rr, 'right_map.bin'), (paper, 'whole_map.bin')):
        m = np.zeros((1 if q is paper else 2, 32, 32), '<u2')
        for r in range(20):
            for c in range(30):
                t = q[r * 8:r * 8 + 8, c * 8:c * 8 + 8]
                for fl, v in ((0, t), (1, t[:, ::-1]), (2, t[::-1]), (3, t[::-1, ::-1])):
                    if v.tobytes() in bi: n = bi[v.tobytes()] | fl << 10; break
                else: n = bi[t.tobytes()] = len(bt); bt.append(t)
                m[0, r, c] = n
        vol = np.full((8, 8), 5, 'uint8')                         # papier loopt buiten beeld door (trillen)
        if vol.tobytes() not in bi: bi[vol.tobytes()] = len(bt); bt.append(vol)
        if q is L: m[1, :20, 30:] = bi[vol.tobytes()]
        else: m[0, :20, 30:] = bi[vol.tobytes()]
        m.tofile(G + naam)
    bewaar(bt, G + 'tear.png', 4); print(len(tiles), 'logotegels', len(bt), 'scheurtegels')
if __name__ == '__main__': main()
