# Meet: silhouetdiff per zone t.o.v. natief, rechte stukken in de omtrek, om-en-om op de rand, kleine clusters
import numpy as np; from PIL import Image
from collections import deque
Z = np.load('_zones.npy')
a = np.asarray(Image.open('natief.png').convert('RGB')).astype(int)
H, W = Z.shape
bgl = a.min(2) >= 248
bg = np.zeros((H, W), bool); q = deque([(0, 0)]); bg[0, 0] = 1
while q:
    y, x = q.popleft()
    for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
        yy, xx = y+dy, x+dx
        if 0<=yy<H and 0<=xx<W and not bg[yy,xx] and bgl[yy,xx]: bg[yy,xx]=1; q.append((yy,xx))
m0 = ~bg
s = np.array(Image.open('sprite_r1.png'))
ys, xs = np.where(m0); 
# sprite terug naar natief-coordinaten
ox, oy = -1, 7
m1 = np.zeros((H, W), bool)
yy, xx = np.where(s > 0); m1[yy-oy, xx-ox] = True
def zn(y, x):
    if y <= 28 and x <= 30: return 'kop'
    if x >= 36 and y <= 31 and not ((x-31.25)**2+(y-35)**2 <= 11.6**2): return 'vleugel'
    if 20<=y<=24 and 21<=x<=26: return 'oog'
    if x >= 41 and y >= 34: return 'staart'
    if y >= 42 or x <= 20: return 'poten'
    return 'bol'
d = {}
for y, x in zip(*np.where(m0 != m1)):
    k = zn(y, x); d.setdefault(k, []).append((int(y), int(x), 'weg' if m0[y,x] else 'erbij'))
for k, v in d.items(): print('silhouetdiff', k, len(v), v)
# rechte stukken: runs van randpixels met transparant erboven/eronder (horizontaal) of links/rechts (verticaal)
m = s > 0
def runs(mask_edge):
    best = 0; cur = 0; out=[]
    return
res = {}
for y in range(64):
    for side in (-1, 1):
        x = 0
        while x < 64:
            if m[y, x] and not m[y+side, x]:
                x0 = x
                while x < 64 and m[y, x] and not m[y+side, x]: x += 1
                n = x - x0
                if n >= 4: res.setdefault(zn(y-oy, (x0+x)//2-ox), []).append(('hor', y, x0, n))
            else: x += 1
for x in range(64):
    for side in (-1, 1):
        y = 0
        while y < 64:
            if m[y, x] and not m[y, x+side]:
                y0 = y
                while y < 64 and m[y, x] and not m[y, x+side]: y += 1
                n = y - y0
                if n >= 4: res.setdefault(zn((y0+y)//2-oy, x-ox), []).append(('ver', x, y0, n))
            else: y += 1
for k, v in res.items(): print('recht>=4', k, sorted(v, key=lambda t: -t[3]))
# om-en-om zwart (1) / donkerblauw (2) op de rand
edge = [(y, x) for y in range(1,63) for x in range(1,63) if m[y,x] and any(not m[y+dy,x+dx] for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)))]
E = set(edge); alt = 0
for y, x in edge:
    c = s[y, x]
    if c not in (1, 2, 7, 8): continue
    nb = [s[y+dy, x+dx] for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and (y+dy, x+dx) in E]
    pair = {1:2, 2:1, 7:8, 8:7}[c]
    if len(nb) >= 2 and all(n == pair for n in nb): alt += 1
print('geisoleerde om-en-om randpixels', alt)
