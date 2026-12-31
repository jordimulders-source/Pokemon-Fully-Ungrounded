#!/usr/bin/env python3
"""Regiaqua overworld: gemini_r2.png pixel voor pixel overgenomen (35x27), alleen de stippen naar 1 - 4 - 2 zoals de front.
Automatisch verkleinen naar 31x25 keurde Jordi af (31 dec: "hij werd erg matig in de versie")."""
import numpy as np,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/'
C=14.4; a=np.asarray(Image.open(H+'gemini_r2.png').convert('RGB')).astype(int)
PAL=np.array([(14,40,52),(28,84,106),(44,122,150),(78,166,190),(130,200,212),(0,240,255)])   # kleuren van het model
def raster(x0,x1):
    n=round((x1-x0)/C); V=np.zeros((36,n),int)                               # 0 = leeg, 1-6 = PAL
    for y in range(36):
        for x in range(n):
            c=a[int(29+y*C+4):int(29+(y+1)*C-4),int(x0+x*C+4):int(x0+(x+1)*C-4)].reshape(-1,3)
            if len(c):
                m=np.median(c,0); V[y,x]=0 if m.min()>195 else 1+((PAL-m)**2).sum(1).argmin()
    ys,xs=np.where(V); return V[ys.min():ys.max()+1,xs.min():xs.max()+1]
VOL=[raster(*r) for r in((29,562),(591,1138),(1167,1699))]
def stippen(v):
    v=v.copy(); assert (v==6).sum()==6
    ys,xs=np.where(v==6); print(list(zip(ys,xs))); v[v==6]=3; v[9,17]=v[11,14]=v[11,16]=v[11,18]=v[11,20]=v[13,15]=v[13,19]=6; assert (v==6).sum()==7; return v
def beeld(v): return Image.fromarray(np.vstack([[[0,0,0,0]],np.c_[PAL,[255]*6]]).astype('uint8')[v],'RGBA')
if __name__=='__main__':
    W=Image.new('RGBA',(192,64))
    for k,v in enumerate([stippen(VOL[0]),*VOL[1:]]): i=beeld(v); W.paste(i,(k*64+32-i.width//2,61-i.height))
    os.makedirs(H+'r2',exist_ok=True); W.save(H+'r2/regiaqua_ow_stil.png')
