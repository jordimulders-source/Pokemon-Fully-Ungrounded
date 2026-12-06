# Model op het getekende pixelraster (pitch ~15,36 = 1,5 x Gemini-raster 10,24) -> natief.png
import numpy as np; from PIL import Image
a=np.asarray(Image.open('model/model.png').convert('RGB')).astype(int); g=a.mean(2)
dx=np.abs(np.diff(g,axis=1)).sum(0); dy=np.abs(np.diff(g,axis=0)).sum(1)
def fit(e):
    best=(0,0,0)
    for p in np.arange(15.2,15.5,0.005):
        for ph in np.arange(0,p,0.1):
            idx=np.round(np.arange(ph,len(e),p)).astype(int); idx=idx[idx<len(e)]
            s=e[idx].mean()
            if s>best[0]: best=(s,p,ph)
    return best
_,px,phx=fit(dx); _,py,phy=fit(dy); print(px,phx,py,phy)
xs=np.arange(phx+0.5+px/2,1024,px); ys=np.arange(phy+0.5+py/2,1024,py)
out=np.zeros((len(ys),len(xs),3),'uint8')
for j,y in enumerate(ys):
    for i,x in enumerate(xs):
        y0,y1=int(y-3),int(y+4); x0,x1=int(x-3),int(x+4)
        out[j,i]=np.median(a[max(0,y0):y1,max(0,x0):x1].reshape(-1,3),axis=0)
Image.fromarray(out).save('sprite_r1/natief.png')
Image.fromarray(out).resize((out.shape[1]*12,out.shape[0]*12),Image.NEAREST).save('sprite_r1/natief_12x.png')
m=out.min(2)<230; yy,xx=np.where(m); print(out.shape,xx.min(),xx.max(),yy.min(),yy.max())
