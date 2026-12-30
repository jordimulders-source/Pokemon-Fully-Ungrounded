# Bewijs: diff r2 -> r3 per zone; buiten de 2 opdrachtzones moet het 0 zijn
import numpy as np; from PIL import Image
a = np.array(Image.open('../sprite_r2/sprite_r2.png')); b = np.array(Image.open('sprite_r3.png'))
OX, OY = -1, 7
def zone(sy, sx):
    y, x = sy - OY, sx - OX
    if 30 <= y <= 38 and 36 <= x <= 42: return '1 rechterkant bol'
    if 39 <= y <= 49 and 33 <= x <= 40: return '2 dij/poot'
    return 'BUITEN'
tel = {}
for sy, sx in zip(*np.where(a != b)):
    z = zone(sy, sx); k = tel.setdefault(z, [0, 0, []]); k[0] += 1
    if (a[sy, sx] == 0) != (b[sy, sx] == 0): k[1] += 1; k[2].append((int(sy - OY), int(sx - OX), 'weg' if b[sy, sx] == 0 else 'erbij'))
for z in sorted(tel): print('%-20s %3d px anders, silhouet %d %s' % (z, tel[z][0], tel[z][1], tel[z][2]))
print('BUITEN zones:', tel.get('BUITEN', [0])[0])
