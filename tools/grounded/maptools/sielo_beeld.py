"""Tekent een kaart van Sielo (tegelsets in data/tilesets/sielo/) als PNG, zonder build.
Gebruik (vanuit de root): python3 tools/grounded/maptools/sielo_beeld.py <uitmap> <MapNaam> [MapNaam ...]"""
import json, sys, os
import numpy as np
from PIL import Image


def kaart(naam):
    lay = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}[json.load(open(f'data/maps/{naam}/map.json'))['layout']]
    d = 'data/tilesets/sielo/' + lay['primary_tileset'].replace('gTileset_Sielo_', '').rstrip('0')
    tg = np.zeros((1024, 8, 8), int)
    for q in (0, 1):
        t = np.array(Image.open(f'{d}/tiles{q}.png')); n = t.shape[0] // 8 * (t.shape[1] // 8)
        tg[q * 512:q * 512 + n] = t.reshape(t.shape[0] // 8, 8, -1, 8).swapaxes(1, 2).reshape(-1, 8, 8)
    mt = np.concatenate([np.fromfile(f'{d}/metatiles{q}.bin', '<u2').reshape(-1, 8) for q in (0, 1)])
    p = np.fromfile(f'{d}/palettes.bin', '<u2').reshape(-1, 16); p = np.stack([(p >> s & 31) * 8 for s in (0, 5, 10)], -1).astype(np.uint8)
    w, h = lay['width'], lay['height']; b = np.fromfile(lay['blockdata_filepath'], '<u2').reshape(h, w) & 1023
    uit = np.zeros((h * 16, w * 16, 3), np.uint8); klaar = {}
    for y in range(h):
        for x in range(w):
            k = b[y, x]
            if k not in klaar:
                m = np.zeros((16, 16, 3), np.uint8)
                for i, v in enumerate(mt[k] if k < len(mt) else []):
                    t = tg[v & 1023]
                    if v & 1024: t = t[:, ::-1]
                    if v & 2048: t = t[::-1]
                    o = m[i % 4 // 2 * 8:i % 4 // 2 * 8 + 8, i % 2 * 8:i % 2 * 8 + 8]; o[t > 0] = p[(v >> 12) % len(p)][t[t > 0]]
                klaar[k] = m
            uit[y * 16:y * 16 + 16, x * 16:x * 16 + 16] = klaar[k]
    return Image.fromarray(uit)


if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for n in sys.argv[2:]: kaart(n).save(f'{sys.argv[1]}/{n}.png')
