# box-reductie van het natieve model + 1 px rand 15 eromheen; daarna dubbele randen terug naar vulkleur
import sys,numpy as np
from PIL import Image
from scipy import ndimage
n=np.asarray(Image.open('princadee/icoon/p1/natief.png').convert('RGB')).astype(float)
bg=(n.min(2)>=254)
H,W,thr=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
P={15:(34,19,15),14:(67,49,49),6:(110,85,72),9:(244,224,110),7:(224,167,82),8:(182,140,66),13:(215,100,52),10:(150,50,44),2:(145,140,130),3:(234,230,222),11:(128,107,190),12:(205,190,241)}
keys=list(P); C=np.array([P[k] for k in keys],float)
hy,wx=n.shape[0]/H,n.shape[1]/W
out=np.zeros((H,W),int)
for j in range(H):
  for i in range(W):
    y0,y1=int(round(j*hy)),int(round((j+1)*hy)); x0,x1=int(round(i*wx)),int(round((i+1)*wx))
    b=n[y0:y1,x0:x1].reshape(-1,3); m=bg[y0:y1,x0:x1].ravel()
    if m.mean()>0.5: continue
    b=b[~m]; d=((b[:,None,:]-C[None])**2).sum(2).argmin(1)
    v,c=np.unique(d,return_counts=True); dk=[keys[x] for x in v]
    dark=sum(cc for k,cc in zip(dk,c) if k==15)
    if dark>=thr*len(b): out[j,i]=15; continue
    l=[(cc,k) for k,cc in zip(dk,c) if k!=15]; out[j,i]=max(l)[1]
m=out>0
out=np.pad(out,1); m=np.pad(m,1)
ring=ndimage.binary_dilation(m,np.ones((3,3)) if len(sys.argv)>4 and sys.argv[4]=='8' else [[0,1,0],[1,1,1],[0,1,0]])&~m
out[ring]=15
np.save(sys.argv[-1],out)
for j in range(out.shape[0]): print('%2d '%j+''.join('.' if v==0 else '0123456789abcdef'[v] for v in out[j]))
