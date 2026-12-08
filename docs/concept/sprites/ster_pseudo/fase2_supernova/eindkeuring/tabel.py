# tekstraster: per pixel spriteindex + modelhelderheid. python3 tabel.py x0 y0 x1 y1 [sprite]
import sys, numpy as np; from PIL import Image
x0,y0,x1,y1=map(int,sys.argv[1:5]); spr=sys.argv[5] if len(sys.argv)>5 else '../sprite_r3/sprite_r3.png'
d=np.load('meet.npz'); L=d['L']; W=d['W']; a=np.array(Image.open(spr))
print('    '+''.join('%6d'%x for x in range(x0,x1+1)))
for y in range(y0,y1+1):
  print('%2d  '%y+''.join(('     .' if a[y,x]==0 and W[y,x]>.5 else ' %s:%3d'%('%x'%a[y,x] if a[y,x] else '.',L[y,x])) for x in range(x0,x1+1)))
