"""Alle voorwerpen van gymzaal De Ontdooiers als echte volumes, door dezelfde camera als de goedgekeurde interieurs (volume.py/meubels.py).
Jordi, 30 dec: "de assets zijn echt spuuglelijk 2d, daar mag je in het algemeen echt even wat strenger op gaan worden".
Vel op 4x + keuring (assetkeur.py): python3 -B ontdooiers_volume.py uit.png"""
import sys,math,functools
import numpy as np
from eigen import C,hx
import volume as vo, meubels as M
from volume import D,doos,cil,ell,buis,ring,rolz,groeven,beeld,V,ln,UIT,B,W
from zandloper_decor import VORM,teken7
W['nacht']=hx('6070b8','485898','384880','303868'); W['ijsblok']=hx('f8fcff','c8ecfc','90c8ec','5890c8'); W['sneeuw']=hx('ffffff','e8f4fc','c0d8ec','90b0d0'); W['ijzer']=hx('b8b8d0','8888a8','606080','404060'); W['tegel']=hx('f8a088','e06850','b84848','803048')
for i,k in enumerate(('kleurA','kleurB','kleurC')): R=VORM[i][0]; W[k]=[R[0],R[1],R[2],R[3]]
vast=M.vast
def ketel_delen(x,y,z,s=1.,K='tegel'):
    """bolle emaillen ketel: buik, deksel met knop, tuit"""
    return [D(ell((x,y+5.4*s,z),(7.4*s,6*s,6.4*s)),K,dr=(.8,.5,.26,.04)),D(buis([(x+5*s,y+4.6*s,z+1),(x+10*s,y+9.6*s,z+1.6)],[2.3*s,1.5*s]),K),D(cil((x,y+9.8*s,z),4.6*s,1.5*s,.6),'room',vlak=1),D(ell((x,y+12.4*s,z),(1.9*s,1.7*s,1.9*s)),'oker')]
@vast
def ketel(): c=beeld(34,40,ketel_delen(0,0,0,.82),14); return c
PLEK={2:((-14.5,-2),(13,-2)),3:((-15.5,-7),(13,-7),(0,6.5)),4:((-16,-8),(13,-8),(-9.4,6.5),(6.8,6.5))}
@vast
def kachel(n=0,K=4):
    """tegelkachel met een ijzeren kookplaat, vuur in een gemetselde mond, koperen reling en een dikke pijp het dak in; n van de K ketels staan er nog"""
    mond=B.poort(0,17,13,3,30,y=2); bl=min(1,n)
    d=[D(B.min_(doos((0,8.6,0),(23,8.6,16),3),mond),'tegel'),D(doos((0,8,3),(9.6,7.4,.5)),'roet',vlak=3,stil=True,schaduw=0),D(B.min_(B.poort(0,23,16.6,13,18,y=0),mond),'steen'),D(doos((0,18.4,0),(24.6,1.6,17.6),1.2),'metaal'),D(doos((0,1.4,0),(26,1.6,19),.6),'steen')]; v=4
    pijp=len(d); d+=[D(cil((0,19.6,-10),5,34),'ijzer'),D(cil((0,20,-10),6.6,2.6,.8),'ijzer'),D(ring((0,31,-10),5.2,1.1),'oker')]
    d+=[D(buis([(-22,16.4,18.6),(22,16.4,18.6)],[.9,.9]),'oker')]
    pl=PLEK[K]
    for x,z in pl: d.append(D(cil((x,19.7,z),6.4,.6,.1),'roet',vlak=1,stil=True))
    for x,z in pl[:n]: d+=ketel_delen(x,20,z,.95)
    kook=[pijp+4+i for i in range(len(pl))]
    def na(r,P):
        def naad(x,y,z,nm):
            if nm[2]>.6 and y<17 and y>3.2:
                q=round(y-3) ; k=int(x//8)
                if q%7==0 or (x%8)<1: return W['tegel'][3]
            return None
        M.verf(r,P,3,lambda x,y,z,nm:W['ijzer'][3] if nm[1]>.8 and (abs(abs(x)-21.4)<.5 and abs(z)<14.6 or abs(abs(z)-14)<.7 and abs(x)<21.8) else None); M.verf(r,P,0,naad); M.holte(r,P,1,(0,2,v),8.4,0,4.5,16); M.vlam(r,P,1,0,0,6.6,11)
        for i,k in enumerate(kook):                                     # gloeiende ring waar geen ketel staat
            x0,z0=pl[i]; M.verf(r,P,k,lambda x,y,z,nm:W['oker'][1] if abs(math.hypot(x-x0,z-z0)-4.4)<.8 else W['teja'][2] if abs(math.hypot(x-x0,z-z0)-4.4)<1.7 else None)
    c=beeld(66,96,d,32,na=na); return M.afkap(c,57)
def _in16(c,o,cx,yb,hoog):
    """knip een beeld op precies een cel breed: cx,yb = plek in het beeld die midden-onder komt"""
    u=C(16,hoog); u.bron='volume'
    for y in range(hoog):
        for x in range(16):
            X,Y=cx-8+x,yb-hoog+1+y
            if 0<=X<o.w and 0<=Y<o.h: u.a[y,x]=o.a[Y,X]
    return u
@vast
def hekje(bo,on,li,re):
    """hek van rondhout met een kapje sneeuw op elke paal; de latten lopen door in de cel ernaast"""
    if li or re: d=[D(cil((0,0,0),4,19,.8),'warm'),D(ell((0,19.2,0),(4.7,2.4,4.7)),'sneeuw')]+[D(buis([(-14 if li else 0,y,0),(14 if re else 0,y,0)],[2.3,2.3]),'hout') for y in (5.5,14)]
    else:                                                        # van opzij: brede leuning over de palen, met links en rechts de latten eronder zichtbaar
        z0,z1=(-18 if bo else -4),(18 if on else 4); m,h=(z0+z1)/2,(z1-z0)/2
        d=[D(cil((0,0,0),3.4,13,.6),'warm')]+[D(doos((x,6.4,m),(.9,1.5,h),.3),'donker') for x in (-3.6,3.6)]+[D(doos((0,13.6,m),(3.9,1.3,h),.5),'hout'),D(doos((0,15.2,m),(2.5,1.1,h-(0 if on else 1.5)),.9),'sneeuw')]
    o=beeld(48,60,d,24); X,Y=o.plek(0,0,2.6); return _in16(None,o,X,Y+(3 if on else 1),28)
@vast
def poortblok(p,dicht):
    """blok in de kleur van zijn hendel, met ijzeren banden; verzonken blijft alleen het deksel in de vloer te zien"""
    K='kleur'+'ABC'[p]
    if dicht: o=beeld(40,60,[D(doos((0,8.5,0),(7.2,8.5,8.6),1.4),K),D(doos((0,3,0),(7.7,1.2,9.1),.4),'ijzer'),D(doos((0,13,0),(7.7,1.2,9.1),.4),'ijzer'),D(doos((0,17,0),(5,.7,6.6),.3),'room')],20); X,Y=o.plek(0,17.7,0); teken7(o,X,Y,p); return o
    o=beeld(40,40,[D(doos((0,.8,0),(7.4,1,9.6),.6),'steen'),D(doos((0,1.6,0),(5.9,.6,7.8),.3),K),D(doos((0,2.2,0),(4.6,.4,6),.2),'room')],18); X,Y=o.plek(0,2,0); teken7(o,X,Y,p); return o
@vast
def hendel(p,om):
    """wisselhendel: stenen voet, ijzeren kast met het teken, dikke stok met een bol in de kleur van zijn poort"""
    K='kleur'+'ABC'[p]; s=1 if om else -1
    d=[D(doos((0,2,0),(7.4,2.2,8),.8),'steen'),D(doos((0,9,0),(6.2,5.6,6),1.4),'ijzer'),D(doos((0,14.6,0),(4.6,.8,2),.3),'roet',vlak=2),D(doos((0,8.6,6),(4.6,4,.8),.4),'room'),D(buis([(0,14,0),(s*4.6,22,0)],[1.4,1.4]),'metaal'),D(ell((s*5,24,0),(3.4,3,3.4)),K)]
    o=beeld(40,60,d,18); X,Y=o.plek(0,8.6,7); teken7(o,X,Y,p); return o
@vast
def slee():
    """houten kist op twee rode glijders: planken deksel met raamwerk, voorkant met een schuine lat"""
    d=[D(buis([(x,4.4,9.6),(x,1.6,7.6),(x,1.6,-6)],[1.5]*3),'rood') for x in (-5.2,5.2)]+[D(doos((0,2,0),(6.4,1.3,6.6),.4),'rood')]
    d+=[D(doos((0,7.6,0),(6.5,5,6),.5),'hout'),D(doos((0,12.8,0),(7,1.1,6.6),.4),'warm'),D(doos((0,13.8,0),(4.4,.6,4),.2),'hout')]+[D(doos((0,y,6.2),(6.9,1.1,.7),.3),'warm') for y in (3.8,)]+[D(doos((x,7.6,6.2),(1.1,4.6,.7),.3),'warm') for x in (-5.8,5.8)]+[D(buis([(-4.6,4.6,6.4),(4.6,11,6.4)],[1,1]),'warm')]
    return beeld(36,64,d,24)
@vast
def dek():
    """de slee in de goot: planken van oever tot oever, ijzers onder water"""
    d=[D(doos((x,2,0),(1.75,1.2,14.6),.5),'hout') for x in (-5.4,-1.8,1.8,5.4)]+[D(doos((0,3.4,z),(7.2,.8,1.5),.3),'warm') for z in (-10,10)]; return beeld(36,40,d,22)
@vast
def hakblok():
    """stronk met jaarringen en een bijl erin"""
    d=[D(cil((0,0,0),6.8,9,1.,6.2),'donker',groeven('a',9,3,licht=False,d=1)),D(cil((0,8.6,0),5.6,1,.3),'bleek',vlak=0),D(buis([(1,10,0),(5.6,19,-3)],[1.1,1.2]),'warm'),D(doos((-.6,11.6,1),(3.6,1.6,.5),.2),'wit')]
    return beeld(40,50,d,18)
@vast
def kristallen():
    """de gletsjer is door de achterwand gegroeid"""
    oud=W['zout']; W['zout']=W['sneeuw']; c=M.kristal('ijsblok',3,8,58,33); W['zout']=oud; return c
@vast
def ijs(h,b=11.4,dp=7.4,barst=False,rijp=True):
    """ruw blok ijs met schuine kanten: elk vlak zijn eigen tint; bovenop een laagje sneeuw dat over de rand hangt. h = hoogte van de voorkant"""
    N=[(1,.0,0,b),(-1,0,0,b),(0,0,1,dp),(0,0,-1,dp),(0,1,0,h),(.78,0,.62,b*.97),(-.74,0,.67,b*.95),(.5,.72,.42,h*.72+b*.5),(-.62,.66,.3,h*.66+b*.55),(-.05,.62,.78,h*.62+dp*.68),(.72,.1,-.68,b*1.02),(-.7,.08,-.7,b)]
    n=[(np.array(v[:3])/math.sqrt(sum(q*q for q in v[:3])),v[3]) for v in N]
    f=lambda p:np.maximum(np.max([p@a-r for a,r in n],0)*.8,-p[:,1]); d=[D(f,'ijsblok',dr=(.74,.5,.3,.12))]
    if rijp:
        d+=[D(ell((-4,h-1.6,-5),(b*.5,2.6,dp*.42)),'sneeuw')]
    if rijp: d+=[D(ell((x,.4,z),(r,r*.6,r*.8)),'sneeuw') for x,z,r in ((-b+2,dp-1,2.8),(b-2,dp-1,2.2))]
    return beeld(44,h+40,d,20)
@vast
def skilift(boven):
    """stoeltjeslift in een diepe houten opening in de wand: wiel en kabel, rood bankje met leuning; bord met de richting erboven"""
    d=[D(doos((0,16,-9),(12,16,.6)),'nacht',stil=True,vlak=1),D(doos((-11,16,-3),(2,16,6),.5),'warm'),D(doos((11,16,-3),(2,16,6),.5),'warm'),D(doos((0,.8,-2),(9,1,7)),'sneeuw')]
    d+=[D(rolz((0,28,-4),3.4,1.2,.4),'ijzer'),D(buis([(0,28,-2),(0,18,-2)],[1,1]),'metaal'),D(buis([(-6,12,-2),(-6,17.6,-2),(6,17.6,-2),(6,12,-2)],[.9]*4),'metaal'),D(doos((0,13,-3.4),(6,3,.8),.4),'rood'),D(doos((0,8.6,0),(6.4,1.2,3.6),.6),'rood')]
    d+=[D(doos((0,33,-2),(14,1.6,8),.5),'warm')]
    c=beeld(40,70,d,20); u=C(16,13); u.r(0,0,15,12,UIT); u.r(1,1,14,11,W['room'][1]); u.r(1,1,14,1,W['room'][0]); R=W['rood'][2]
    for j in range(8): b=j if j<4 else 1; y=2+j if boven is False else 10-j; u.r(7-b,y,8+b,y,R)
    o=C(c.w,min(32,c.h)); o.a[:]=c.a[c.h-o.h:]; o.at(u,(o.w-16)//2,0); o.bron='volume'; return o
def vel():
    L=[ketel(),kachel(0,4),kachel(4,4),kachel(3,3),kachel(2,2),poortblok(0,True),poortblok(1,False),poortblok(2,True),hendel(0,False),hendel(1,True),slee(),dek(),hakblok(),hekje(0,0,1,1),hekje(1,1,0,0),kristallen(),ijs(21),ijs(12),ijs(3),skilift(False),skilift(True)]
    for n,o in zip('ketel kachel0 kachel4 kachel3 kachel2 poortA poortB_open poortC hendelA hendelB slee dek hakblok hek_h hek_v kristallen ijs21 ijs12 ijs3 liftop liftneer'.split(),L): o.naam=n
    return L
if __name__=='__main__':
    from PIL import Image
    from assetkeur import keur
    L=vel(); rij=[[]]; b=0
    for o in L:
        if b+o.w+6>330: rij.append([]); b=0
        rij[-1].append(o); b+=o.w+6
        q,F=keur(o,o.naam,o.naam not in('dek','poortB_open')); print(f'{o.naam:12}{o.w}x{o.h}',*F or ['ok'],sep='\n   ' if F else '  ')
    H=sum(max(o.h for o in r)+8 for r in rij); c=C(336,H); c.r(0,0,335,H-1,hx('d8a878')[0]); y=0
    for r in rij:
        x=4; y+=max(o.h for o in r)+6
        for o in r: c.at(o,x,y-o.h); x+=o.w+6
    Image.fromarray(c.a[...,:3]).resize((336*4,H*4),0).save(sys.argv[1])
