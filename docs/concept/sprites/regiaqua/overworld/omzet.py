#!/usr/bin/env python3
"""Regiaqua overworld: gemini_r2.png -> raster terughalen (14,4 px per pixel), dan rijen en kolommen weglaten die het minst zeggen."""
import numpy as np,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/'
C=14.4; a=np.asarray(Image.open(H+'gemini_r2.png').convert('RGB')).astype(int)
def raster(x0,x1):
    n=round((x1-x0)/C); ox=x0; V=np.zeros((36,n,4),int)
    for y in range(36):
        for x in range(n):
            c=a[int(29+y*C+4):int(29+(y+1)*C-4),int(ox+x*C+4):int(ox+(x+1)*C-4)].reshape(-1,3)
            if len(c): m=np.median(c,0); V[y,x]=[*m,0 if m.min()>195 else 255]
    m=V[...,3]>0; ys,xs=np.where(m); return V[ys.min():ys.max()+1,xs.min():xs.max()+1]
def dunner(V,as_,n):                                                        # laat n lijnen weg waar het verschil met de buur het kleinst is
    for _ in range(n):
        W=V if as_==0 else V.transpose(1,0,2); k=np.abs(W[1:]-W[:-1]).sum((1,2)).astype(float); k[:3]=9e9; k[-3:]=9e9
        i=k.argmin(); W=np.delete(W,i,0); V=W if as_==0 else W.transpose(1,0,2)
    return V
def beeld(V): return Image.fromarray(V.astype('uint8'),'RGBA')
VOL=[raster(*r) for r in((29,562),(591,1138),(1167,1699))]
