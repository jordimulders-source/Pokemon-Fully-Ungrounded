"""Roze highlights van de blonde vrouw (V1) naar haar front: lok vanaf de haarlijn langs het oor, plukje als schuin streepje.
b = lok + knot, c = alleen de lok. Vier vakken gelijk (hoofd schuift per vak). Alleen kleuren uit haar palet."""
import sys;sys.path.insert(0,'rug')
import numpy as np
from PIL import Image
c='.abcdefghijklmno'; im=Image.open('rug/v1_rug_64_r1.png'); A=np.array(im)
# openingen tussen arm en romp (vak 1 en 4): wit weg, rokrand blijft
for k in (0,3):
    f=A[64*k:64*k+64]
    for y in range(54,64):
        for x in range(64):
            if f[y,x]==15 and not (y==63 and 28<=x<=36): f[y,x]=0
A[192+63,38]=13
im2=Image.fromarray(A,'P');im2.putpalette(im.getpalette());im2.save('rug/v1_rug_64_r1.png')
ref=A[192+16:192+36,14:44]
def plek(k):
    f=A[64*k:64*k+64]
    return max(((f[y:y+20,x:x+30]==ref).mean(),y-16,x-14) for y in range(12,24) for x in range(0,34))
LOK={31:{21:'g'},32:{21:'g',22:'k'},33:{21:'g',22:'k'},34:{21:'g',22:'k'},35:{21:'g',22:'k'},36:{21:'g',22:'k'},37:{20:'g',21:'k'},38:{20:'g',21:'k'},39:{20:'g',21:'k'},40:{20:'g'},41:{20:'g'},42:{20:'g'}}
KNOT={18:{21:'k',22:'k'},19:{20:'k',21:'k'},20:{19:'k',20:'k'},21:{18:'g',19:'k'},22:{18:'g'}}
for v in 'bc':
    B=A.copy()
    for k in range(4):
        s,dy,dx=plek(k); f=B[64*k:64*k+64]; print(v,k,round(s,2),dy,dx)
        for y in range(30,44):
            for x in range(18,26):
                p=f[y+dy,x+dx+14]
                if p in (7,11): f[y+dy,x+dx+14]=(3 if k==2 else 0) if y>=42 else (2 if y==41 else (10 if y==40 else 14))
        for y,r in LOK.items():
            for x,q in r.items(): f[y+dy,x+dx+14]=c.index(q)
        if v=='b':
            for y in range(17,24):
                for x in range(17,24):
                    if f[y+dy,x+dx+14] in (7,11): f[y+dy,x+dx+14]=12
            for y,r in KNOT.items():
                for x,q in r.items(): f[y+dy,x+dx+14]=c.index(q)
    o=Image.fromarray(B,'P');o.putpalette(im.getpalette());o.save(f'rug/v1_rug_64_r1{v}.png')
