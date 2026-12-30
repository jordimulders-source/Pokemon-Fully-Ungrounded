# Stap 1: natief raster (pitch 1408/240 = 5,867, rasterlijnen op k*P-0,5) van model/model.png.
# Kleuren eerst geclusterd tot 26 modelkleuren (k-means), elke natieve cel = de MEEST VOORKOMENDE modelkleur in de kern
# van de cel (randpixel weg). Achtergrond = -1. Uit: natief.npy, natief_pal.npy, natief.png (8x).
import numpy as np; from PIL import Image
from scipy.cluster.vq import kmeans2
a=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float)
bg=np.abs(a-255).sum(2)<30
fig=a[~bg]; np.random.seed(1)
cent,_=kmeans2(fig[::5],26,minit='++',seed=1,iter=40)
L=np.full(bg.shape,-1); L[~bg]=np.argmin(((fig[:,None,:]-cent[None])**2).sum(2),1)
P=1408/240; H,W=131,240
out=np.full((H,W),-1)
for j in range(H):
    for i in range(W):
        y0,y1=int(np.ceil(j*P-0.5+1)),int(np.floor((j+1)*P-0.5-1)); x0,x1=int(np.ceil(i*P-0.5+1)),int(np.floor((i+1)*P-0.5-1))
        b=L[max(y0,0):y1+1,max(x0,0):x1+1].ravel()
        v,c=np.unique(b,return_counts=True)
        out[j,i]=v[np.argmax(c)]
pal=np.clip(cent,0,255).astype(int)
ys,xs=np.where(out>=0); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
print('natief figuur',out.shape,'offset',ys.min(),xs.min())
np.save('natief.npy',out); np.save('natief_pal.npy',pal)
img=np.full(out.shape+(3,),255,'uint8'); img[out>=0]=pal[out[out>=0]]
Image.fromarray(img).resize((out.shape[1]*8,out.shape[0]*8),Image.NEAREST).save('natief.png')
lum=pal@[.299,.587,.114]
for k in np.argsort(lum): print(k,tuple(pal[k]),int(lum[k]),(out==k).sum())
