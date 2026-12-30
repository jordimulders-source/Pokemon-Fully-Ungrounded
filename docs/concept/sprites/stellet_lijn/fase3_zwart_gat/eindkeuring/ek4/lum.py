import sys; from PIL import Image; import numpy as np
m=np.array(Image.open('../../model/model.png').convert('RGB')).astype(float)
mask=(m.min(2)<200); L=m@[0.299,0.587,0.114]
a=np.array(Image.open(sys.argv[1]))
Y0,Y1,X0,X1=map(int,sys.argv[2:6])
al=a>0
best=None
for S in np.arange(11.4,13.0,0.2):
  for ox in range(40,240,2):
    for oy in range(20,240,2):
      ys=(oy+(np.arange(Y0,Y1)+0.5)*S).astype(int); xs=(ox+(np.arange(X0,X1)+0.5)*S).astype(int)
      if ys.max()>=1024 or xs.max()>=1024: continue
      cov=mask[np.ix_(ys,xs)]; aa=al[Y0:Y1,X0:X1]
      iou=(cov&aa).sum()/(cov|aa).sum()
      if best is None or iou>best[0]: best=(iou,S,ox,oy)
iou,S,ox,oy=best; print('fit',best)
for y in range(Y0,Y1):
  s=''.join('.' if v==0 else '0123456789ABCDEF'[v] for v in a[y,X0:X1]); row=''
  for x in range(X0,X1):
    blk=L[int(oy+y*S):int(oy+(y+1)*S), int(ox+x*S):int(ox+(x+1)*S)]; mk=mask[int(oy+y*S):int(oy+(y+1)*S), int(ox+x*S):int(ox+(x+1)*S)]
    row+=' %3d'%int(np.median(blk[mk])) if mk.mean()>0.4 else '   .'
  print('%2d %s %s'%(y,s,row))
