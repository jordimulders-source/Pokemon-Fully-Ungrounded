import sys; from PIL import Image; import numpy as np
from scipy import ndimage
a=np.array(Image.open(sys.argv[1])); H,W=a.shape
def t(y,x): return y<0 or x<0 or y>=H or x>=W or a[y,x]==0
light={4,5,10,11,12,7,8}
print('lichte tint op buitenrand (y,x,idx, kanten lucht):')
for y in range(H):
  for x in range(W):
    v=a[y,x]
    if v==0: continue
    s=''.join(d for d,(dy,dx) in zip('BORL',[(-1,0),(1,0),(0,1),(0,-1)]) if t(y+dy,x+dx))
    if s and v in light: print(' ',y,x,v,s)
print('zwart met lucht alleen boven/links (lichtkant):')
for y in range(H):
  for x in range(W):
    v=a[y,x]
    if v!=1: continue
    s=''.join(d for d,(dy,dx) in zip('BORL',[(-1,0),(1,0),(0,1),(0,-1)]) if t(y+dy,x+dx))
    if s and not ('O' in s or 'R' in s): print(' ',y,x,s)
print('kleine clusters (<3 px) per index, niet-zwart:')
for i in range(2,13):
  lab,n=ndimage.label(a==i)
  for k in range(1,n+1):
    pts=np.argwhere(lab==k)
    if len(pts)<3: print('  idx',i,[tuple(p) for p in pts])
