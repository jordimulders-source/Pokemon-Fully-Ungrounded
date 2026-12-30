# Stap 1: natief raster terughalen. Pitch gemeten met pitch.py: 5,12 px (1024/200) in x en y, fase ±4,1 (beide fases van
# 10,24 scoren hoog -> echte cel = 5,12; visueel bevestigd op 4x bij de ogen). Elke natieve cel = de MEEST VOORKOMENDE
# modelkleur in de cel (kleuren eerst geclusterd tot modelkleuren, k-means); geen mediaan, geen menging.
# Uit: natief.npy (labels, -1 = achtergrond), natief_pal.npy (RGB per label), natief.png
import numpy as np; from PIL import Image
from scipy.cluster.vq import kmeans2
a=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float)
P=5.12; PH=4.1   # celrand tussen pixel round(PH+kP) en de volgende
# achtergrond = bijna wit en weinig verzadigd
mx,mn=a.max(2),a.min(2); wit=(mn>232)&(mx-mn<18)
# achtergrond = wit dat met de beeldrand verbonden is (wit binnen de figuur, zoals de oogglans, blijft figuur)
from scipy import ndimage
lb,_=ndimage.label(wit); rand=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
bg=np.isin(lb,list(rand))
fig=a[~bg]; np.random.seed(1)
K=26
cent,_=kmeans2(fig[::5],K,minit='++',seed=1,iter=40)
L=np.full(bg.shape,-1); 
idx=np.argwhere(~bg); lab=np.empty(len(fig),int)
for s in range(0,len(fig),200000):
    lab[s:s+200000]=np.argmin(((fig[s:s+200000,None,:]-cent[None])**2).sum(2),1)
L[~bg]=lab
ed=[int(round(PH+k*P))+1 for k in range(-1,201)]; ed=[e for e in ed if 0<=e<=1024]
if ed[0]>0: ed=[0]+ed
n=len(ed)-1; out=np.full((n,n),-1)
for j in range(n):
    for i in range(n):
        b=L[ed[j]+1:ed[j+1]-1, ed[i]+1:ed[i+1]-1].ravel()   # 1 px marge tegen JPEG-randen
        if len(b)==0: continue
        v,c=np.unique(b,return_counts=True)
        out[j,i]=v[np.argmax(c)]
pal=np.clip(cent,0,255).astype(int)
np.save('natief.npy',out); np.save('natief_pal.npy',pal)
img=np.full(out.shape+(3,),255,'uint8'); img[out>=0]=pal[out[out>=0]]
Image.fromarray(img).save('natief.png'); Image.fromarray(img).resize((n*5,n*5),Image.NEAREST).save('natief_5x.png')
ys,xs=np.where(out>=0); print('natief',out.shape,'figuur x',xs.min(),xs.max(),'y',ys.min(),ys.max())
for k,c in enumerate(pal): print(k,tuple(c),(out==k).sum())
