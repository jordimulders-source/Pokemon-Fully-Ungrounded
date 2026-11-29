# Stap 2: onderste deel nabije vleugel (rij 21-29, groep V onder het valse oog): banden breken.
# Basis W1; aders 1 px in W2 op de gemeten modeladers (modelkaart.py, verschuiving dx-0,5 dy+0,25: aandeel
# aderpixels per cel); onderrand: lijn volgt het model (rij 28 x28-33, daarna rij 29), buitenrand onder = zwart.
import numpy as np; from PIL import Image
A=np.load('stap1.npy'); P=A.copy(); G=np.load('../r3/groepen.npy'); M,V,Z,C=np.load('mk_V.npy'); log={}
ZW,W3,W1,W2=1,2,10,11
def zet(n,y,x,v):
    if A[y,x]!=v: A[y,x]=v; log[n]=log.get(n,0)+1
# a. vlak rij 22-27: alles wat W1/W2/W3 is en niet aan transparant grenst -> W1 (basis)
zone=[(y,x) for y in range(22,28) for x in range(28,44) if G[y,x]=='V' and A[y,x] in (W1,W2,W3)
      and not any(A[y+dy,x+dx]==0 for dy,dx in ((0,1),(1,0),(0,-1),(-1,0)))]
for y,x in zone: zet('a basis W1',y,x,W1)
# b. aders W2 (1 px), gemeten modeladers:
aders = [(23,28),(22,29),(22,30),(21,31),(21,32),                           # ader a: van de vleugelvoet schuin naar het valse oog
         (25,28),(25,29),(25,30),(25,31),(25,32),(25,33),                   # ader b links (model rij 25 x26-32, aandeel 30-47 %)
         (24,34),(24,35),(24,36),(24,37),(24,38),                           # ader b midden (rij 24, 40-56 %)
         (23,39),(23,40),(23,41),(23,42),                                   # ader b rechts (rij 23, 38-55 %)
         (26,34),                                                           # ader c: tak omlaag naar de onderader (44 %)
         (26,39),(26,40),(25,41),(25,42),                                   # ader d (35-36 %, lum 123-128)
         (22,39),(22,43)]                                                   # donkere cellen onder het oog (lum 115/125)
for y,x in aders: zet('b aders W2',y,x,W2)
# onderader rij 27: model lum < 127 x29-37 en x41 -> W2; x38-40 (130-143) -> W1
for x in range(29,42): zet('b aders W2' if M[27,x]<127 else 'a basis W1',27,x,W2 if M[27,x]<127 else W1)
# c. onderrand: rij 28 x34-37 is in het model nog vleugel (lum 129/145/138/126, zwart 0-12 %); de lijn ligt daar op rij 29
for x,v in ((34,W1),(35,W1),(36,W1),(37,W2)): zet('c onderrand',28,x,v)
#    buitenrand onder (grenst aan transparant) x38-40 was W2 -> zwart (outline shadow; model zwart 15-55 %)
for x in (38,39,40): zet('c onderrand',28,x,ZW)
# (41,26) idx2 naast de zwarte rand: model 136 -> W1
zet('a basis W1',26,41,W1)
np.save('stap2.npy',A)
print(log,' silhouet-diff:',int(((A>0)!=(P>0)).sum()))
for y in range(19,31): print('%2d '%y+''.join('.' if v==0 else '%x'%v for v in A[y,24:46]))
