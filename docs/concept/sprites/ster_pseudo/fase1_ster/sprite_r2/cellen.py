# Per natief-cel: dekking van 'blauw/donker' en 'bleek' in het model op volle resolutie + gemiddelde helderheid
import numpy as np, json; from PIL import Image
r=json.load(open('raster.json'))
a=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
R,G,B=a[...,0],a[...,1],a[...,2]; L=0.3*R+0.59*G+0.11*B
blauw=((G<160)&(B-R>50))|(L<60)
achter=a.min(2)>=248
def cel(i,j):
    x0=r['phx']+0.5+i*r['px']; y0=r['phy']+0.5+j*r['py']
    return slice(int(round(y0)),int(round(y0+r['py']))), slice(int(round(x0)),int(round(x0+r['px'])))
N=66
cov=np.zeros((N,N)); bg=np.zeros((N,N)); Lm=np.zeros((N,N)); Lb=np.zeros((N,N)); Lp=np.zeros((N,N))
for j in range(N):
    for i in range(N):
        ys,xs=cel(i,j); bb=blauw[ys,xs]; ll=L[ys,xs]
        if bb.size==0: continue
        cov[j,i]=bb.mean(); bg[j,i]=achter[ys,xs].mean(); Lm[j,i]=ll.mean()
        Lb[j,i]=ll[bb].mean() if bb.any() else 0
        pp=(~bb)&(~achter[ys,xs]); Lp[j,i]=ll[pp].mean() if pp.any() else 0
np.savez('cellen.npz',cov=cov,bg=bg,Lm=Lm,Lb=Lb,Lp=Lp)
