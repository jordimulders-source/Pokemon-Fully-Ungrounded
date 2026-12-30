# Stap 2: modelpixels (1024x1024) indelen in kleurgroepen met dezelfde 26 clusters als natief.py.
# Z zwart (buitenlijn + donkere barstranden), P paars (korst, kop, vleugels, poten, staart), R rood (vleugel-/staartonderrand,
# barstranden), O oranje (barsten, mondlijn), Y witgeel (gloed in het midden, ogen).
# Witte gaten binnen de figuur (gloed/ogen zo licht dat ze als achtergrond telden) worden Y; echte achtergrondgaten blijven open
# (gecontroleerd op het model, zie GATEN_OPEN). Uit: mlab.npy (clusterlabel per modelpixel, -1 = achtergrond), mgrp.npy (groep).
import numpy as np; from PIL import Image; from scipy.cluster.vq import kmeans2; from scipy import ndimage
a=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
bg=a.min(axis=2)>=225
fig=a[~bg]; np.random.seed(1)
cent,_=kmeans2(fig[::5],26,minit='++',seed=1,iter=40)   # zelfde aanroep als natief.py -> zelfde clusters
assert np.allclose(np.clip(cent,0,255).astype(int),np.load('natief_pal.npy'))
L=np.full(bg.shape,-1); L[~bg]=np.argmin(((fig[:,None,:]-cent[None])**2).sum(2),1)
GR={}
for k in (8,14,25): GR[k]='Z'
for k in (5,21,1,6,20,17,12,24,11): GR[k]='P'
for k in (4,13,18,23,10,16,3,7): GR[k]='R'
for k in (19,22,0): GR[k]='O'
for k in (15,9,2): GR[k]='Y'
G=np.full(L.shape,'.',dtype='<U1')
for k,g in GR.items(): G[L==k]=g
lab,n=ndimage.label(bg); rand=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])
gat=bg&~np.isin(lab,rand)
sz=ndimage.sum(gat,lab,range(n+1))
print('gaten (label, px, zwaartepunt):')
for l in np.unique(lab[gat]):
    if sz[l]>=30: print(l,int(sz[l]),[int(v) for v in ndimage.center_of_mass(lab==l)])
GATEN_OPEN=[(416,375)]   # (y,x): wit gat onder de kin (tussen kaak en rode vleugelrand), echte achtergrond
for (y,x) in GATEN_OPEN: gat[lab==lab[y,x]]=False
G[gat]='Y'; L[gat]=9
np.save('mlab.npy',L); np.save('mgrp.npy',G)
for g in 'ZPROY': print(g,(G==g).sum())
