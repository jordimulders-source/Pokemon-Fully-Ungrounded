"""Joaninha A6 met een lichte huidtint die dichter bij de basiskleur ligt (Jordi: "kijk goed naar de gezichtskleur dat die niet overdone wordt"). Uit de repo-root."""
import numpy as np
from PIL import Image
G='docs/concept/sprites/gymleaders/joaninha/'; I=Image.open(G+'r6/front_a6.png'); A=np.array(I); P=I.getpalette()[:48]; n=lambda h:next(k for k in range(1,16) if P[3*k:3*k+3]==[int(h[i:i+2],16) for i in(0,2,4)])
L,s,d=n('c07c54'),n('a05a3c'),n('783c28')
def uit(B,kleur,naam):
    Q=list(P); Q[3*L:3*L+3]=kleur; O=Image.fromarray(B); O.putpalette(Q); O.save(G+naam,bits=4)
uit(A,(176,106,72),'r7/front_a.png')                                  # zelfde pixels, zachtere tint
B=A.copy()
for y in range(15,26):
    for x in range(22,33):
        if B[y,x]==L and not((y in(15,16,17) and x in(25,26)) or (y in(22,23) and x in(23,24))): B[y,x]=s
        if B[y,x]==d and x==31 and y in(22,23): B[y,x]=s
uit(B,(176,106,72),'r7/front_b.png'); print('verschil a/b',int((A!=B).sum()))
