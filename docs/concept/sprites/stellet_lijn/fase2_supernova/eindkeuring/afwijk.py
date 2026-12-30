# per tintfamilie: mediaan modelhelderheid per spriteindex, en pixels die >=2 stappen afwijken van wat het model zegt (binnenpixels)
import sys, numpy as np; from PIL import Image
a=np.array(Image.open(sys.argv[1] if len(sys.argv)>1 else '../sprite_r3/sprite_r3.png')); H,W=a.shape
d=np.load('meet.npz'); L=d['L']
FAM={'paars':[2,3,14,4,5,6],'rood':[7,8,9,10,11,12,13]}
def t(y,x): return y<0 or x<0 or y>=H or x>=W or a[y,x]==0
rand=np.array([[a[y,x]>0 and any(t(y+dy,x+dx) for dy in(-1,0,1) for dx in(-1,0,1)) for x in range(W)] for y in range(H)])
for naam,ramp in FAM.items():
  med=[np.median(L[(a==i)&~rand]) for i in ramp]; print(naam,['%x:%d'%(i,m) for i,m in zip(ramp,med)])
  for y in range(H):
    for x in range(W):
      if a[y,x] in ramp and not rand[y,x]:
        k=ramp.index(a[y,x]); j=int(np.argmin([abs(L[y,x]-m) for m in med]))
        if abs(j-k)>=2: print('  %d,%d sprite %x model %d -> %x'%(x,y,a[y,x],L[y,x],ramp[j]))
