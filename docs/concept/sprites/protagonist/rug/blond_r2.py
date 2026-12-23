"""Blonde vrouw, ronde 2 (Jordi: nettere hoofdvorm, maar het hoofd mag bij de worp niet draaien; "die stip moet een lijn hebben
door het midden naar voor en achter"). Hoofd van het stilstaande vak in alle vier de vakken, lijf/arm van ronde 2.
a = lijn van 1 pixel door de stip, b = lijn van 2 pixels."""
import numpy as np
from PIL import Image
c='.abcdefghijklmno'; I=c.index; im=Image.open('rug/v1_rug_64_r2.png'); A=np.array(im); H=A[192:256].copy()
def zet(f,y,x,s):
    for i,q in enumerate(s): f[y,x+i]=I(q)
# lok vanaf de haarlijn langs het oor
for y,s in {36:'gkn',37:'gknn',38:'gknnn',39:'gknnn',40:'gknjj',41:'gkjjj',42:'gbbbb',43:'g'}.items(): zet(H,y,34,s)
H[37,33]=I('j'); H[43,38]=0
def lijn(h,v):
    h=h.copy()
    P={'a':{22:'32k 33k 37k',23:'30g 31k 38k 35l'},
       'b':{21:'33k 37k',22:'31k 32k 33k 37k 38k',23:'30k 31k 32g 33g 34g 35g 36g 37g 38g',24:'30g 31g'}}[v]
    for y,r in P.items():
        for t in r.split(): h[y,int(t[:-1])]=I(t[-1])
    return h
def plak(f,h,dy,dx,wis,tot=43):
    x0,x1=wis; f[18+dy-1:36+dy,x0:x1]=0
    for y in range(18,tot+1):
        r=np.where(h[y]>0)[0]
        if y>=36: f[y+dy,r.min()+dx:x1]=0
        for x in r: f[y+dy,x+dx]=h[y,x]
for v in 'ab':
    B=A.copy(); h=lijn(H,v)
    h[44:]=0
    B[192:192+44]=0; B[192:192+44][h[:44]>0]=h[:44][h[:44]>0]
    plak(B[0:64],h,1,-1,(14,44)); plak(B[64:128],h,1,5,(20,50))
    f=B[128:192]; oud=f.copy(); f[:47,:36]=0; f[:35,:36]=0
    for y in range(35,40):
        for x in range(33 if y>35 else 34,36): f[y,x]=I('b') if (y,x) in ((35,34),(35,35),(36,33)) else I('j')
    for y,s in {40:'ddjj',41:'ddcfja',42:'dddcaa',43:'dddca'}.items(): zet(f,y,32,s)
    for y,s in {44:'ddddca',45:'dddddcc',46:'cddddc'}.items(): zet(f,y,28 if y==44 else 27,s)
    for y in range(18,44):
        for x in np.where(h[y]>0)[0]: f[y+3,x-8]=h[y,x]
    for y in (46,47,48):
        for x in range(22,27):
            if f[y,x]==2: f[y,x]=I('j')
    o=Image.fromarray(B,'P');o.putpalette(im.getpalette());o.save(f'rug/v1_rug_64_r2{v}.png')
