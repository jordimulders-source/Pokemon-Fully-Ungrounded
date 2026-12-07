# Rechte stukken (>= 4 px) in de buitenomtrek van een sprite, met onderdeel (natief-coordinaten in de uitvoer)
import sys, numpy as np; from PIL import Image
OX, OY = -1, 7
def onderdeel(y, x):
    if y <= 29 and x <= 31: return 'kop'
    if x >= 36 and y <= 31: return 'vleugel'
    if x >= 42 and 34 <= y <= 44: return 'staart'
    if y >= 44 or (x <= 20 and 30 <= y <= 38): return 'poten'
    return 'bol'
def runs(p):
    s = np.array(Image.open(p)); m = s > 0; res = []
    for y in range(1, 63):
        for side in (-1, 1):
            x = 0
            while x < 64:
                if m[y, x] and not m[y + side, x]:
                    x0 = x
                    while x < 64 and m[y, x] and not m[y + side, x]: x += 1
                    if x - x0 >= 4: res.append((onderdeel(y - OY, (x0 + x) // 2 - OX), 'hor', y - OY, x0 - OX, x - x0))
                else: x += 1
    for x in range(1, 63):
        for side in (-1, 1):
            y = 0
            while y < 64:
                if m[y, x] and not m[y, x + side]:
                    y0 = y
                    while y < 64 and m[y, x] and not m[y, x + side]: y += 1
                    if y - y0 >= 4: res.append((onderdeel((y0 + y) // 2 - OY, x - OX), 'ver', y0 - OY, x - OX, y - y0))
                else: y += 1
    return sorted(res)
for p in sys.argv[1:]:
    print(p)
    for r in runs(p): print('  %-8s %s rij %d x %d lengte %d' % r)
