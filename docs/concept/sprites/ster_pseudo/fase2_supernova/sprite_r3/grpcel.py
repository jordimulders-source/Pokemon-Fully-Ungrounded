# hulpje r3: per spritecel aandeel gloeiende barst (O+Y+R) en (Y) in het model (mgrp.npy). python3 grpcel.py x0 y0 x1 y1
import sys, numpy as np; from PIL import Image; from geo import s2m, G
x0,y0,x1,y1=map(int,sys.argv[1:5]); a=np.array(Image.open(sys.argv[5] if len(sys.argv)>5 else '../sprite_r2/sprite_r2.png'))
def cel(y,x):
    ya,xa=s2m(y,x); yb,xb=s2m(y+1,x+1); g=G[int(round(ya)):int(round(yb)),int(round(xa)):int(round(xb))]
    n=g.size; return ((g=='O')|(g=='R')).sum()/n, (g=='Y').sum()/n, (g=='Z').sum()/n
print('    '+''.join('%7d'%x for x in range(x0,x1+1)))
for y in range(y0,y1+1):
    s='%2d  '%y
    for x in range(x0,x1+1):
        o,yy,z=cel(y,x); s+=' %x%3d%s'%(a[y,x],round(100*(o+yy)),'*' if yy>.3 else ('z' if z>.3 else ' '))
    print(s)
