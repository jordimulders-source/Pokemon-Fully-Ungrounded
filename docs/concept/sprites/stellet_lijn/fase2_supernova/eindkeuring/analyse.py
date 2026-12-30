# DC-controle: licht op de buitenrand, zwart aan de lichtkant, dubbele zwarte lijn, zwart binnen (niet aan lucht), kleine tintclusters.
import sys, numpy as np; from PIL import Image; from scipy import ndimage
a=np.array(Image.open(sys.argv[1] if len(sys.argv)>1 else '../sprite_r3/sprite_r3.png')); H,W=a.shape
def t(y,x): return y<0 or x<0 or y>=H or x>=W or a[y,x]==0
DIRS=dict(B=(-1,0),O=(1,0),R=(0,1),L=(0,-1))
licht={4,5,6,8,9,10,11,12,13}
def kant(y,x): return ''.join(k for k,(dy,dx) in DIRS.items() if t(y+dy,x+dx))
out=[]
out.append('licht op de buitenrand (x,y,idx,lucht):')
out+=['  %d,%d %x %s'%(x,y,a[y,x],kant(y,x)) for y in range(H) for x in range(W) if a[y,x] in licht and kant(y,x)]
out.append('zwart met lucht alleen boven/links (lichtkant):')
out+=['  %d,%d %s'%(x,y,kant(y,x)) for y in range(H) for x in range(W) if a[y,x]==1 and kant(y,x) and not set(kant(y,x))&set('OR')]
out.append('zwart zonder lucht (binnenlijn of dubbel):')
out+=['  %d,%d'%(x,y) for y in range(H) for x in range(W) if a[y,x]==1 and not kant(y,x) and not any(t(y+dy,x+dx) for dy in(-1,0,1) for dx in(-1,0,1))]
out.append('kleine clusters <3 px (4-buren) per index:')
for i in range(1,16):
  lab,n=ndimage.label(a==i)
  for k in range(1,n+1):
    pts=np.argwhere(lab==k)
    if len(pts)<3: out.append('  idx %x: %s'%(i,' '.join('%d,%d'%(p[1],p[0]) for p in pts)))
print('\n'.join(out))
