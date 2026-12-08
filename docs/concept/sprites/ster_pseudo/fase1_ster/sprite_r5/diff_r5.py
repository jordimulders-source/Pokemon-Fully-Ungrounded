# Bewijs: elke pixel die r4 -> r5 verandert hoort bij een benoemde zone (uit _log.json van maak_r5.py)
import numpy as np, json; from PIL import Image
a = np.array(Image.open('../sprite_r4/sprite_r4.png')); b = np.array(Image.open('sprite_r5.png'))
OX, OY = -1, 7
log = json.load(open('_log.json'))
zone_van = {}
for z, v in log.items():
    for y, x, oud, nieuw in v: zone_van[(y, x)] = z.split(' (')[0]
tel = {}
for sy, sx in zip(*np.where(a != b)):
    y, x = sy - OY, sx - OX
    z = zone_van.get((y, x), 'BUITEN')
    k = tel.setdefault(z, [0, []]); k[0] += 1
    if (a[sy, sx] == 0) != (b[sy, sx] == 0): k[1].append((int(y), int(x), 'weg' if b[sy, sx] == 0 else 'erbij'))
for z in sorted(tel): print('%-16s %3d px anders, silhouet %d %s' % (z, tel[z][0], len(tel[z][1]), tel[z][1]))
print('BUITEN zones:', tel.get('BUITEN', [0])[0])
