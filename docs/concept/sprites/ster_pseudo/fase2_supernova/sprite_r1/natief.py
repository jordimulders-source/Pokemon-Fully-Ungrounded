# Stap 1 (fase 2): natief raster van het model (pitch 5,12 = 200x200 cellen, fase x 4,0 / y 4,0; gemeten met pitch.py, even en
# oneven rasterlijnen even sterk, dus 5,12 is echt de Gemini-pixel). Elke cel = de MEEST VOORKOMENDE modelkleur in de cel
# (modelkleuren eerst geclusterd), geen mediaan of menging. Achtergrond = bijna-wit. Uit: natief.npy, natief_pal.npy, natief.png
import numpy as np; from PIL import Image
from scipy.cluster.vq import kmeans2
a=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
bg=a.min(axis=2)>=225
fig=a[~bg]; np.random.seed(1)
cent,_=kmeans2(fig[::5],26,minit='++',seed=1,iter=40)
L=np.full(bg.shape,-1); L[~bg]=np.argmin(((fig[:,None,:]-cent[None])**2).sum(2),1)
P=5.12; PX,PY=4.0,4.0
gx=[PX+k*P for k in range(-1,202) if PX+k*P<1024+P]; gy=[PY+k*P for k in range(-1,202) if PY+k*P<1024+P]
gx=[v for v in gx if v>-P]; gy=[v for v in gy if v>-P]
H,W=len(gy)-1,len(gx)-1; out=np.full((H,W),-1)
for j in range(H):
    for i in range(W):
        y0,y1=int(np.ceil(gy[j]+1)),int(np.floor(gy[j+1]-1)); x0,x1=int(np.ceil(gx[i]+1)),int(np.floor(gx[i+1]-1))
        b=L[max(y0,0):min(y1,1024),max(x0,0):min(x1,1024)].ravel()
        if len(b)==0: continue
        v,c=np.unique(b,return_counts=True)
        nbg=(b<0).sum()
        out[j,i]=v[np.argmax(c)]
pal=np.clip(cent,0,255).astype(int)
np.save('natief.npy',out); np.save('natief_pal.npy',pal)
img=np.full(out.shape+(3,),255,'uint8'); img[out>=0]=pal[out[out>=0]]
Image.fromarray(img).save('natief.png'); Image.fromarray(img).resize((W*4,H*4),Image.NEAREST).save('natief_4x.png')
ys,xs=np.where(out>=0); print('natief',out.shape,'figuur x',xs.min(),xs.max(),'y',ys.min(),ys.max())
lum=pal@[.299,.587,.114]
for k in np.argsort(lum): print(k,tuple(pal[k]),int(lum[k]),(out==k).sum())
