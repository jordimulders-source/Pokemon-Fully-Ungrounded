# Bewijs: diff r1 -> r2 per zone; buiten de 5 opdrachtzones moet het 0 zijn
import numpy as np; from PIL import Image
a = np.array(Image.open('../sprite_r1/sprite_r1.png')); b = np.array(Image.open('sprite_r2.png'))
bol = np.load('_bol.npy')
OX, OY = -1, 7
def zone(sy, sx):
    y, x = sy - OY, sx - OX
    if 29 <= y <= 39 and 30 <= x <= 38 and not bol[y, x]: return '1 ovaal'
    if 20 <= y <= 25 and 21 <= x <= 27: return '3 oog'
    if 30 <= y <= 38 and 13 <= x <= 20 and not bol[y, x]: return '4 voorpootje links'
    if (y, x) in ((40, 21), (40, 22)): return '5 bolomtrek linksonder'
    if bol[y, x]: return '2 bolverloop'
    return 'BUITEN'
tel = {}
for sy, sx in zip(*np.where(a != b)):
    z = zone(sy, sx); k = tel.setdefault(z, [0, 0]); k[0] += 1
    if (a[sy, sx] == 0) != (b[sy, sx] == 0): k[1] += 1
for z in sorted(tel): print('%-24s %3d px anders, waarvan %d silhouet' % (z, tel[z][0], tel[z][1]))
print('BUITEN zones:', tel.get('BUITEN', [0])[0])
