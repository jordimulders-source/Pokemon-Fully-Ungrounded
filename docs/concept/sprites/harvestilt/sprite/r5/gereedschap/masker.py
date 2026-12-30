# Stap 1: lijfmasker uit het model (1024): figuur zonder poten (opening met schijf r=22 modelpx, poten zijn ±30-45 breed),
# zonder torentje (crème/lijnpixels boven de rode koepel in kol. 440-575), daarna de omtrek glad (gauss sigma 6 modelpx,
# drempel 0,5 = de modelcurve zonder pixeltrapjes van het model) en per spritepixel dekking >= 0,5 (8x8 subpunten).
import numpy as np, sys, os
from PIL import Image
from scipy import ndimage
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB')).astype(int)
fig=A.min(2)<240
# torentje: alles boven de eerste rode pixel in kolommen 440-575
r,g,b=A[...,0],A[...,1],A[...,2]
rood=(r>1.6*g)&(r>=110)
for x in range(440,576):
    ys=np.where(rood[100:260,x])[0]
    if len(ys): fig[:100+ys[0],x]=False
fig[:100]=False
# alleen het lijfgebied (poten eronder/opzij vallen met de opening weg)
fig[430:]=False
fig=ndimage.binary_fill_holes(fig)
yy,xx=np.mgrid[-22:23,-22:23]; schijf=(xx**2+yy**2)<=22**2
lijf=ndimage.binary_opening(fig,structure=schijf)
lab,n=ndimage.label(lijf); grootte=ndimage.sum(lijf,lab,range(1,n+1)); lijf=lab==(1+int(np.argmax(grootte)))
lijf=ndimage.binary_fill_holes(lijf)
glad=ndimage.gaussian_filter(lijf.astype(float),6)>0.5
np.save(os.path.join(D,'lijf_model.npy'),glad)
M=np.zeros((64,64),bool); dek=np.zeros((64,64))
for Y in range(5,34):
    for X in range(10,56):
        t=0
        for j in range(8):
            for i in range(8):
                px,py=s2m(X-0.5+(i+.5)/8,Y-0.5+(j+.5)/8); t+=glad[int(py),int(px)]
        dek[Y,X]=t/64; M[Y,X]=t>=32
np.save(os.path.join(D,'lijf_sprite.npy'),M); np.save(os.path.join(D,'lijf_dekking.npy'),dek)
for Y in range(8,34): print('%2d '%Y+''.join('#' if M[Y,X] else '.' for X in range(10,56)))
