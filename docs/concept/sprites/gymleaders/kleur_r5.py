"""Ronde 5 (30 dec): Nieves' riem afgewerkt (glans, goud, schaduw, lijn); Joaninha A met drie ogen en huidtinten. Alles cel voor cel met de hand."""
import numpy as np
from PIL import Image
G='docs/concept/sprites/gymleaders/'
def lees(p):
    I=Image.open(G+p); return np.array(I),[list(c) for c in np.array(I.getpalette()[:48]).reshape(16,3)]
def schrijf(A,P,p):
    O=Image.fromarray(A.astype(np.uint8),'P'); O.putpalette([int(v) for c in P for v in c]); O.save(G+p,bits=4)
H=lambda s:[int(s[k:k+2],16) for k in(0,2,4)]
def zet(A,D,C):
    for y,(x,t) in D.items():
        for d,c in enumerate(t):
            if c!='.': A[y,x+d]=C[c]
# ---- Nieves: wit = glans, eca848 = goud, b46e50 = schaduw, 78463c = lijn; geen huidkleur in de riem, anders lijkt het een blote buik
A,P=lees('nieves/r4/front.png'); n=lambda s:P.index(H(s))
C=dict(w=n('ffffff'),g=n('eca848'),e=n('b46e50'),d=n('78463c'))
zet(A,{29:(29,'egggged'),30:(29,'gwwgged'),31:(28,'egggeeeed'),32:(28,'.eeeeed')},C); schrijf(A,P,'nieves/af/nieves.png')
# ---- Joaninha: zwart en donkerste haar worden een kleur, de vrije plek is de lichte huidtint
A,P=lees('joaninha/r4/front_a.png'); zw,hd=P.index(H('141414')),P.index(H('28140a')); A[A==zw]=hd; P[hd]=H('20120c'); P[zw]=H('c07c54'); n=lambda s:P.index(H(s))
C=dict(L=zw,s=n('a05a3c'),d=n('783c28'),h=n('502814'),H=hd,k=hd,w=n('fafafa'),r=n('e63c3c'))
GEZICHT={15:(25,'sLL'),16:(24,'sLLLs'),17:(22,'sssLLsssssd'),18:(22,'sHHssssHHsd'),19:(22,'HwHssssHwHd'),20:(22,'hwHssssHwsd'),21:(22,'hwhsLsshwsd'),22:(22,'hLLdssssssd'),23:(22,'hLLswwwdssd'),24:(23,'hsdddddsdh'),25:(24,'hsdrrsdhh')}
LIJF={27:(5,'LL'),28:(8,'LLLLLL'),26:(49,'LL'),41:(21,'LLLL'),42:(19,'LLLLL'),43:(19,'LLL'),44:(19,'LL'),45:(20,'L'),52:(35,'LLL'),53:(35,'LL'),54:(35,'LL'),55:(35,'L')}
huid=C['s']; B=A.copy()
for y,(x,t) in LIJF.items():
    for d in range(len(t)):
        if B[y,x+d]==huid: B[y,x+d]=C['L']
        else: print('geen huid',x+d,y)
zet(B,GEZICHT,C)
OGEN=dict(a1={},                                                            # model: wit buiten, pupil binnen, drie pixels hoog
          a2={21:(22,'hsssLsssssd')},                                        # zelfde blik, twee pixels hoog
          a3={19:(22,'hHwssssHwHd'),20:(22,'hHwssssHwsd'),21:(22,'hhwsLsshwsd')})   # beide pupillen links: ze kijkt waar ze wijst
for k,D in OGEN.items(): E=B.copy(); zet(E,D,C); schrijf(E,P,f'joaninha/r5/front_{k}.png'); print(k,len(set(E[E>0])))
