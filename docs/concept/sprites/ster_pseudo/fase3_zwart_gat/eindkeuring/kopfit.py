# Lokale fit van de kop (x10-23, y16-28) op het model: schaal + verschuiving met de hoogste IoU -> s=10.3, ox=235, oy=259
from PIL import Image; import numpy as np
a=np.array(Image.open('../sprite_r4/sprite_r4b.png'))
fg=np.asarray(Image.open('../model/model.png').convert('RGB')).min(2)<225
ii=np.cumsum(np.cumsum(np.pad(fg,((1,0),(1,0))).astype(float),0),1)
def covf(s,ox,oy,X0,Y0,h,w):
    ys=oy+np.arange(h+1)*s; xs=ox+np.arange(w+1)*s
    yi=np.round(ys).astype(int); xi=np.round(xs).astype(int)
    A=ii[np.ix_(yi[1:],xi[1:])]-ii[np.ix_(yi[:-1],xi[1:])]-ii[np.ix_(yi[1:],xi[:-1])]+ii[np.ix_(yi[:-1],xi[:-1])]
    return A/np.outer(np.diff(yi),np.diff(xi))
X0,X1,Y0,Y1=10,24,16,29
Sm=a[Y0:Y1,X0:X1]>0
best=None
for s in np.arange(9.5,13.6,0.1):
  for ox in range(150,330,1):
    for oy in range(180,330,1):
      M=covf(s,ox,oy,X0,Y0,Y1-Y0,X1-X0)>=.5
      iou=(M&Sm).sum()/(M|Sm).sum()
      if best is None or iou>best[0]: best=(iou,s,ox,oy)
print(best)
