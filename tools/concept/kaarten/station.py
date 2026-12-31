#!/usr/bin/env python3
"""Station Unknown (Schroothoop): spoor, perron en stationsspullen (Jordi, 31 dec: "Ja, maak het station"; plan: docs/concept/sprites/extra_sprites/R4.md).
Het spoor loopt van oost naar west, want de trein is van opzij getekend en rijdt naar links; het perron ligt ervoor (zuidkant), zodat je recht naar een wagondeur loopt.
Boven het spoor blijven vijf rijen vrij: daar staat straks de trein (80 px hoog). Spullen: volume.py via mijnspul.py. python3 -B station.py <vel.png>"""
import sys,math,functools
import numpy as np
import volume as v
from mijnspul import voor_,D,doos,cil,ell,buis,rolz,B,ROOD,GLOED,hx
from veld import HOUT,IJZER,ROEST                              # dezelfde kleuren als de rest van de kaart: scheelt paletten en tegels
LICHT=[HOUT[0]]*2+list(HOUT[1:4]); DONK=[IJZER[4]]*4
draai=B.draai
WIT=hx('f8f8f0','e0e0d8','b0b0b8','787890')
def beeld(w,h,d,grond=None,rek=1.25,na=None):
    oud=v.UIT; v.UIT=IJZER[4]
    try: return v.beeld(w,h,d,grond,rek,na)
    finally: v.UIT=oud
def _noem(n,f):
    @functools.lru_cache(None)
    def g(): o=f(); o.naam=n; return o
    return g
LET=dict(S='.##|#..|.#.|..#|##.',T='###|.#.|.#.|.#.|.#.',A='.#.|#.#|###|#.#|#.#',I='#|#|#|#|#',O='###|#.#|#.#|#.#|###',N='#..#|##.#|#.##|#..#|#..#')
def schrijf(c,x,y,t,k):
    for q in t:
        rij=LET[q].split('|')
        for j,r in enumerate(rij):
            for i,z in enumerate(r): z=='#' and c.p(x+i,y+j,k)
        x+=len(rij[0])+1
def _naambord():
    """breed bord op twee palen; de naam onder STATION is weggeroest"""
    d=[D(doos((x,9,0),(1.6,9,1.6),.3),IJZER,vlak=1) for x in (-17,17)]+[D(doos((0,19,1.4),(23,8,1.8),.5),ROEST,voor_,dr=()),D(doos((0,19,3.3),(20.6,5.8,.4)),WIT,stil=True,dr=())]
    c=beeld(60,56,d,14); X,Y=c.plek(0,19,3.7); schrijf(c,X-13,Y-5,'STATION',DONK[0])
    for x0,x1,y in ((-14,-9,4),(-7,-5,4),(-2,6,4),(9,12,4),(-12,-10,5),(1,4,5)): c.r(X+x0,Y+y-1,X+x1,Y+y-1,ROEST[2])
    return c
def _klok():
    """stationsklok aan een paal"""
    d=[D(cil((0,0,0),4,2.4,.4),IJZER,vlak=1),D(cil((0,2,0),1.7,22,.2),IJZER),D(rolz((0,28,0),7.6,2.6,.5),ROEST,dr=()),D(rolz((0,28,2.8),5.8,.4),WIT,stil=True,dr=())]
    c=beeld(28,72,d,14); X,Y=c.plek(0,28,3.2)
    for q in range(4): c.p(X,Y-q,DONK[0])
    c.r(X,Y,X+2,Y,DONK[0]); return c
def _lamp():
    """perronlamp: glazen lantaarn met een ijzeren kap op een paal"""
    d=[D(cil((0,0,0),4.2,2.6,.4),IJZER,vlak=1),D(cil((0,2.4,0),1.6,21,.2),IJZER),D(doos((0,23.6,0),(3.4,1,3.4),.3),IJZER,vlak=1),D(doos((0,29,0),(4.4,4.6,4.4),.3),GLOED,lambda r,m:voor_(r,m),dr=(.3,.05)),D(cil((0,33.6,0),6.4,3.2,.3,1.2),IJZER)]
    return beeld(28,80,d,12)
def _bank():
    """perronbank: ijzeren zijstukken met armleuning, houten zitting en leuning van twee latten"""
    d=[D(doos((x,5.6,.4),(1.5,5.6,5.4),.4),IJZER) for x in (-14,14)]+[D(doos((0,7.6,z),(12.8,1.2,2.1),.2),HOUT,voor_,dr=()) for z in (-1,3.6)]
    d+=[D(doos((0,y,-4.6),(12.8,2,1),.2),HOUT,voor_,dr=(.3,)) for y in (12.2,17)]+[D(doos((x,10.6,-4.8),(1.4,9.6,1.2),.3),IJZER,vlak=1) for x in (-14,14)]
    return beeld(44,56,d,16)
def _koffer(x,y,z,b,h,t,R):
    return [D(doos((x,y+h,z),(b,h,t),.9),R,voor_,dr=(.4,)),D(doos((x,y+h*1.1,z+t+.3),(1.7,.9,.5)),DONK,stil=True,dr=())]+[D(doos((x+s*b*.62,y+h,z),(.9,h+.15,t+.15)),LICHT,voor_,stil=True,dr=()) for s in (-1,1)]
def _koffers():
    """twee koffers die zijn blijven staan, met een handvat erop"""
    greep=lambda x,y,z:D(buis([(x-2.6,y,z),(x-2.6,y+2.6,z),(x+2.6,y+2.6,z),(x+2.6,y,z)],[.7]*4),IJZER,vlak=3,dr=())
    return beeld(48,52,_koffer(-6,0,0,8.4,6,3.2,ROOD)+[greep(-6,12,0)]+_koffer(8.6,0,2,5.4,4.4,2.8,HOUT)+[greep(8.6,8.8,2)],18)
def _sein():
    """armsein uit de tijd dat er nog treinen kwamen; de arm hangt omlaag"""
    arm=lambda x,b:draai(doos((x,34,2.1),(b,2.5,.8),.2),(0,34,2.1),'z',-24)
    d=[D(doos((0,2,0),(5.4,2,4.4),.4),IJZER),D(doos((0,19,0),(1.6,18,1.6),.2),IJZER,voor_),D(arm(7.4,8),ROOD,vlak=1,dr=()),D(draai(doos((11.6,34,2.5),(1.3,2.4,.8),.1),(0,34,2.1),'z',-24),WIT,vlak=0,stil=True,dr=()),D(doos((0,33.6,1.6),(2.6,3.2,1.6),.4),ROEST),D(cil((0,37,0),2.6,2.6,.4,1.2),IJZER)]
    return beeld(44,92,d,14)
def _afdak():
    """open wachthok: laag golfplaten dak op vier palen, donkere achterwand van planken"""
    def dak(p):
        x,y,z=p[:,0],p[:,1],p[:,2]; h=38+(z+10)*-.12; return np.maximum.reduce([np.abs(x)-30,np.abs(z)-9,(y-h),(h-3.4-y)])
    golf=lambda r,m:np.where(m&((r['P'][...,0]+80)%8<2),1,0)+np.where(m&(r['N'][...,1]<.5),2,0)
    d=[D(doos((x,15,z),(1.7,16,1.7),.2),ROEST,vlak=1) for x in (-26,26) for z in (-6,6)]
    d+=[D(doos((0,16.4,-7.6),(25,16.4,1),.2),ROEST,lambda r,m:2+np.where(m&((r['P'][...,0]+80)%8<1.4),1,0),dr=())]
    d+=[D(doos((0,6.4,-4.4),(18,1,2.2),.2),IJZER,voor_,dr=())]+[D(doos((x,2.7,-4.4),(1.4,2.7,1.8),.2),HOUT,vlak=2) for x in (-13,13)]
    d+=[D(dak,ROEST,golf,dr=())]
    return beeld(76,112,d,30)
SP={n:_noem(n,f) for n,f in dict(naambord=_naambord,klok=_klok,lamp=_lamp,bank=_bank,koffers=_koffers,sein=_sein,afdak=_afdak).items()}
def spoor(k,y):
    """breed spoor over de hele kaart (24 px): een wagon van 80 px hoog past erop; het smalle spoor uit zout.py oogt onder een trein als een lint"""
    g=k.g
    for x in range(k.pw):
        q=x%16
        if q%8<5:
            for j in range(24): g.p(x,y+j,HOUT[4] if j in(0,23) or q%8==4 else HOUT[1] if j<3 else HOUT[2])
        for r in (4,17): g.p(x,y+r-1,IJZER[4]); g.p(x,y+r,IJZER[0]); g.p(x,y+r+1,IJZER[2]); g.p(x,y+r+2,IJZER[4])
if __name__=='__main__':
    import assetkeur
    from PIL import Image
    n=0; L=[f() for f in SP.values()]; Z=5; W=Image.new('RGB',(sum(o.w*Z+20 for o in L)+20,max(o.h for o in L)*Z+40),(200,168,136)); x=20
    for o in L:
        q,F=assetkeur.keur(o,o.naam,True); n+=len(F); print(o.naam,o.w,o.h,F); g=Image.fromarray(o.a).resize((o.w*Z,o.h*Z),0); W.paste(g,(x,W.height-20-g.height),g); x+=g.width+20
    W.save(sys.argv[1]); print(n,'fouten')
