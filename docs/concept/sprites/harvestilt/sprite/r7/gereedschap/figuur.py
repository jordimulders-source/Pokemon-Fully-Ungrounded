# r7 stap 1: hele figuur uit het model (1024) naar spriteruimte op dezelfde schaal:
#  - masker: figuurpixels (min<240, torentje weg), omtrek licht glad (gauss sigma 3 modelpx), dekking >= 0,5 per spritepixel;
#  - kleur: per modelpixel het dichtstbijzijnde paletkleur (r3-palet) of L (lijn, lum<30), per spritepixel de meest
#    voorkomende (8x8 subpunten), lijn alleen als >= 40 %.
import numpy as np, sys, os
from PIL import Image
from scipy import ndimage
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB')).astype(int)
PAL=np.load(os.path.join(D,'../r3/palet.npy')).astype(int)
fig=A.min(2)<240
r,g=A[...,0],A[...,1]; rood=(r>1.6*g)&(r>=110)
for x in range(440,576):
    ys=np.where(rood[100:260,x])[0]
    if len(ys): fig[:100+ys[0],x]=False
fig[:100]=False
glad=ndimage.gaussian_filter(fig.astype(float),3)>0.5
lum=.299*A[...,0]+.587*A[...,1]+.114*A[...,2]
d=((A[:,:,None,:]-PAL[None,None,1:,:])**2).sum(3); idx=1+d.argmin(2)
idx[lum<30]=99
FIG=np.zeros((64,64),bool); KL=np.zeros((64,64),int); DEK=np.zeros((64,64))
for Y in range(64):
    for X in range(64):
        t={}; c=0
        for j in range(8):
            for i in range(8):
                px,py=s2m(X-0.5+(i+.5)/8,Y-0.5+(j+.5)/8); px,py=int(px),int(py)
                if not(0<=px<1024 and 0<=py<1024): continue
                c+=glad[py,px]
                if fig[py,px]: t[idx[py,px]]=t.get(idx[py,px],0)+1
        DEK[Y,X]=c/64; FIG[Y,X]=c>=32
        if t:
            if t.get(99,0)>=0.4*sum(t.values()): KL[Y,X]=99
            else:
                t.pop(99,None); KL[Y,X]=max(t,key=t.get) if t else 99
np.save(os.path.join(D,'fig.npy'),FIG); np.save(os.path.join(D,'figkl.npy'),KL); np.save(os.path.join(D,'figdek.npy'),DEK)
for Y in range(10,64): print('%2d '%Y+''.join(('L' if KL[Y,X]==99 else '%x'%KL[Y,X]) if FIG[Y,X] else '.' for X in range(64)))
