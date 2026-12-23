"""Graphics voor de gevechtsintro van La Banda (src/data/labanda_intro.h). Bron: het logo dat Jordi koos
(docs/concept/logos/la_banda/r3/gemini_r3.png, linksboven). Gebruik: python3 tools/grounded/labanda_intro.py
  labanda_logo.png + labanda_logo_map.bin (128x128) en labanda_grid_map.bin (128x128 = 2x2 koppen van 64): 8bpp, affien
  labanda_bg.png + labanda_rings_map.bin + labanda_rays_map.bin: ringen en stralen in 8 fasen (het bewegen doet het palet)
Kleuren: logo 1 = kop, 2 = vlekken, 3 = ogen; achtergrond 1-8 = fase, 9 = dekvlak."""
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

def bewaar(tiles, p, bits):
    w = 16; hh = -(-len(tiles) // w); im = np.zeros((hh * 8, w * 8), 'uint8')
    for i, t in enumerate(tiles): im[i // w * 8:i // w * 8 + 8, i % w * 8:i % w * 8 + 8] = t
    q = Image.fromarray(im, 'P'); n = 256 if bits == 8 else 16
    pal = [255, 0, 255, 16, 16, 20, 255, 255, 255, 216, 30, 32] + sum([[20 * i + 40] * 3 for i in range(9)], []); q.putpalette((pal + [0] * 768)[:3 * n]); q.save(p, bits=bits)

def main():
    # affien: geen spiegeling, bytes
    tiles, ids = [np.zeros((8, 8), 'uint8')], {bytes(64): 0}
    def zet(im, naam):
        m = np.zeros((16, 16), 'uint8')
        for y in range(16):
            for x in range(16):
                t = im[y * 8:y * 8 + 8, x * 8:x * 8 + 8]; b = t.tobytes()
                if b not in ids: ids[b] = len(tiles); tiles.append(t)
                m[y, x] = ids[b]
        m.tofile(G + naam)
    zet(logo(128, 122), 'logo_map.bin'); zet(np.tile(logo(64, 58), (2, 2)), 'grid_map.bin'); assert len(tiles) <= 256, len(tiles)
    bewaar(tiles, G + 'logo.png', 8)
    bt, bi = [np.zeros((8, 8), 'uint8'), np.full((8, 8), 9, 'uint8')], {}
    def tekst(f, naam):
        y, x = np.mgrid[:160, :240]; im = f(x - 119.5, y - 79.5).astype('uint8'); m = np.zeros((32, 32), '<u2')
        for r in range(20):
            for c in range(30):
                t = im[r * 8:r * 8 + 8, c * 8:c * 8 + 8]
                for fl, q in ((0, t), (1, t[:, ::-1]), (2, t[::-1]), (3, t[::-1, ::-1])):
                    if q.tobytes() in bi: m[r, c] = bi[q.tobytes()] | fl << 10 | 1 << 12; break
                else: bi[t.tobytes()] = len(bt); m[r, c] = len(bt) | 1 << 12; bt.append(t)
        m.tofile(G + naam)
    tekst(lambda x, y: (np.hypot(x, y) / 5).astype(int) % 8 + 1, 'rings_map.bin')
    tekst(lambda x, y: (np.degrees(np.arctan2(y, x)) % 360 / 3.75).astype(int) % 8 + 1, 'rays_map.bin')
    bewaar(bt, G + 'bg.png', 4); print(len(tiles), 'logotegels', len(bt), 'achtergrondtegels'); assert len(bt) <= 1024
if __name__ == '__main__': main()
