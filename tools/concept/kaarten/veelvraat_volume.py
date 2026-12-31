"""Alle voorwerpen van gymzaal De Veelvraat (Poison, Malos Aires): een oude stokerij van golfplaat en baksteen, met vaten vol paars spul.
Staande voorwerpen zijn echte volumes door dezelfde camera als de goedgekeurde interieurs (volume.py). Vel op 4x + keuring: python3 -B veelvraat_volume.py uit.png"""
import sys,math
import numpy as np
from eigen import C,hx
import volume as vo, meubels as M, ontdooiers_volume as ov
from volume import D,doos,cil,ell,buis,ring,rolz,groeven,beeld,UIT,B,W
from zandloper_decor import VORM,teken7
import veelvraat_sprites as vs
vast=M.vast
W['drab']=hx('f8c8fc','dc90f0','b060d0','7c3ca0'); W['golf1']=hx('b8f0dc','70ccbc','449c98','387478'); W['golf2']=hx('ffd8e8','f088b8','cc5894','8c3c70'); W['golf3']=hx('ffeca8','f0c060','cc9040','946038'); W['koper']=hx('ffd0a0','e89860','b86840','7c4038')
W['limoen']=hx('e8f898','bcdc58','88ac40','587834')
BAK=hx('f0a080','d07458','a85048','783848'); KAP=hx('e8e4f0','c4c0d4','9c98b4','74708c'); VL=(168,144,152); VL2=(152,128,140); VL3=(128,104,120)
HM=8                                                            # hoogte van een binnenmuurtje
def muurtje(bo,on,li,re,kier=None):
    """laag muurtje van baksteen met een ijzeren kap. kier='v': gleuf waar je van onder naar boven doorheen kijkt, 'h': van links naar rechts"""
    c=C(16,16+HM)                                     # kap = rij 0..15, voorkant = 16..16+HM-1
    v=23 if on else 15; c.r(0,0,15,v,KAP[1])
    if not bo: c.r(0,0,15,0,UIT); c.r(0,1,15,2,KAP[0])
    if not li: c.r(0,0,0,v,UIT); c.r(1,1,1,v,KAP[0])
    if not re: c.r(15,0,15,v,UIT); c.r(14,1,14,v,KAP[2])
    if li or re: c.r(2 if not li else 0,7,13 if not re else 15,7,KAP[2])
    else: c.r(7,1,7,v,KAP[2])
    if not on:
        c.r(0,14,15,14,KAP[2]); c.r(0,15,15,15,UIT); c.r(0,16,15,22,BAK[1]); c.r(0,16,15,16,BAK[2]); c.r(0,19,15,19,BAK[3]); c.r(0,17,15,17,BAK[0]); c.r(0,20,15,20,BAK[0])
        for x,y in ((5,17),(13,17),(1,20),(9,20)): c.r(x,y,x,y+1,BAK[3])
        c.r(0,23,15,23,UIT)
        if not li: c.r(0,16,0,23,UIT)
        if not re: c.r(15,16,15,23,UIT)
    if kier=='v':                                               # gleuf van vier pixels: de vloer loopt er in de schaduw doorheen
        c.a[0:24,5:11]=0; c.r(5,0,10,23,VL3); c.r(5,0,10,8,(96,76,100)); c.r(4,0,4,23,UIT); c.r(11,0,11,23,UIT); c.r(3,1,3,14,KAP[2]); c.r(12,1,12,14,KAP[0])
        for x in (2,3): c.p(x,3,UIT); c.p(x+10,10,UIT)               # het is een barst, geen deur
        c.p(3,18,UIT); c.p(12,20,UIT)
    if kier=='h':                                               # het muurtje erboven houdt op met zijn voorkant; dan een strook vloer, dan begint de muur weer
        c.a[0:16]=0; c.r(0,8,15,14,VL2); c.r(0,8,15,9,VL3); c.r(0,15,15,15,UIT); c.r(1,16,14,17,KAP[0])
    c.bron='volume'; return c
@vast
def poort(p,dicht):
    """stalen blok in de kleur van zijn plaat; open ligt hij in de vloer"""
    return ov.poortblok(p,dicht)
@vast
def plaat(p,neer):
    """drukplaat: stalen rand met een deksel in de kleur van zijn poort, omhoog of ingedrukt"""
    K='kleur'+'ABC'[p]; h=.4 if neer else 3
    d=[D(doos((0,.7,0),(7.4,.8,8.8),.6),'ijzer'),D(doos((0,h,0),(5.8,h*.6+.4,6.9),.6),K)]+([] if neer else [D(doos((0,h*2-.4,0),(4.4,.5,5.2),.2),'room')])
    if neer: d.append(D(doos((0,1.7,0),(4.4,.3,5.2),.2),'steen'))
    o=beeld(40,40,d,18); X,Y=o.plek(0,1.8 if neer else h*2,0); teken7(o,X,Y,p); return o
def gat(vol):
    """ronde put in de vloer met een stalen rand; vol = Gulpin zit erin als stop, alleen zijn bol steekt eruit"""
    c=C(16,20); X,Y=7.5,12
    for y in range(20):
        for x in range(16):
            r=math.hypot((x-X)/7.9,(y-Y)/7.4)
            if r<=1: c.p(x,y,UIT if r>.88 else (KAP[0] if y<Y-1 else KAP[1] if y<Y+4 else KAP[2]) if r>.72 else UIT if r>.6 else (40,28,52) if y>Y-2 else (72,54,82))
    if vol:
        o=vs.lijf(17,13,mond=0); ys=np.flatnonzero(o[...,3].any(1)); xs=np.flatnonzero(o[...,3].any(0)); o=o[ys[0]:ys[-1]-1,xs[0]:xs[-1]+1]; h,w=o.shape[:2]
        for y in range(h):
            for x in range(w):
                X_,Y_=8-w//2+x,17-h+y
                if o[y,x,3] and 0<=X_<16 and 0<=Y_<20: c.p(X_,Y_,tuple(int(v) for v in o[y,x,:3]))
    return c
def borrel(r,P,k,R,y0):
    """bellen in het spul: lichte kringen"""
    for x0,z0,q in ((-R*.4,-R*.2,R*.24),(R*.35,R*.25,R*.18),(R*.2,-R*.5,R*.12)): M.verf(r,P,k,lambda x,y,z,n:W['drab'][0] if math.hypot(x-x0,z-z0)<q*.55 else W['drab'][2] if math.hypot(x-x0,z-z0)<q else None)
@vast
def grootvat(K='golf1',h=26,r=14.5,druip=1):
    """groot open vat vol paars spul, met banden, en het loopt over de rand"""
    d=[D(cil((0,0,0),r,h,1.2),K),*[D(ring((0,h*q,0),r+.2,1.2),'ijzer') for q in ((.3,.68) if h>25 else (.45,) if h>9 else ())],D(ring((0,h,0),r-.4,1.7),'steen'),D(cil((0,h-.6,0),r-1.8,1,.2),'drab',vlak=1,stil=True)]
    for a,l in ((.5,12),(-.35,8))[:2+druip if druip>=0 else 0]: x,z=math.sin(a)*(r+.2),math.cos(a)*(r+.2); d.append(D(buis([(x*.9,h+1.2,z*.9),(x,h-1,z),(x,h-l,z)],[2.2,2.2,1.7]),'drab'))
    return beeld(48,72,d,26,na=lambda rr,P:borrel(rr,P,2+(2 if h>25 else h>9),r-2,h))
@vast
def distilleer():
    """koperen stookketel: bolle buik op een gemetselde stookplaats, zwanenhals naar een koelvat met een kraan"""
    d=[D(B.min_(doos((-12,6,0),(16,6,13),1),B.poort(-12,13,6,8,18,y=0)),BAK),D(doos((-12,5.5,10),(6.4,5.4,.5)),'roet',vlak=3,stil=True,schaduw=0),D(ell((-12,25,0),(15,14,13)),'koper',dr=(.8,.5,.26,.04)),D(ring((-12,21,0),14.6,1.3),'oker'),D(cil((-12,36,0),6,7,1,4),'koper'),D(ring((-12,37,0),6,1.1),'oker')]
    d+=[D(buis([(-12,42,0),(-11,50,0),(-4,54,0),(8,48,0),(20,36,0),(22,26,0)],[3.6,3.6,3.2,2.8,2.6,2.6]),'koper'),D(cil((22,0,0),10.5,24,1),'golf1'),D(ring((22,7,0),10.7,1.1),'ijzer'),D(ring((22,18,0),10.7,1.1),'ijzer'),D(cil((22,23.6,0),9,.8,.2),'drab',vlak=1,stil=True),D(buis([(22,5,10),(22,5,14),(22,2.6,14)],[1.4,1.4,1.2]),'oker')]
    def na(r,P): M.vlam(r,P,1,-12,0,5,7)
    return beeld(88,110,d,34,na=na)
@vast
def vaatjes():
    """drie lege houten vaten bij elkaar"""
    w=lambda x,z:[D(cil((x,0,z),6.6,15,1.6),'hout',groeven('a',11,3,licht=False,d=1)),D(ring((x,4,z),6.8,1),'ijzer'),D(ring((x,11.5,z),6.8,1),'ijzer'),D(cil((x,15,z),5,.6,.1),'bleek',vlak=1)]
    return beeld(48,64,w(0,-6)+w(-7.2,3)+w(7.2,3),20)
@vast
def lift(neer):
    """goederenlift in de wand: stalen kooi met een houten vloer en een bord met de richting"""
    d=[D(doos((0,16,-9),(12,16,.6)),'nacht',stil=True,vlak=1),D(doos((-11.4,16,-3),(1.8,16,6),.5),'ijzer'),D(doos((11.4,16,-3),(1.8,16,6),.5),'ijzer'),D(doos((0,1,-2),(9.4,1.2,7),.3),'hout')]
    d+=[D(buis([(-3,33,-6),(-3,14,-6)],[1,1]),'metaal'),D(buis([(3,33,-6),(3,14,-6)],[1,1]),'metaal'),D(doos((0,13,-5),(9.4,1.2,1),.3),'oker'),D(doos((0,33,-2),(14,1.6,8),.5),'ijzer')]
    c=beeld(40,70,d,20); u=C(16,13); u.r(0,0,15,12,UIT); u.r(1,1,14,11,W['room'][1]); u.r(1,1,14,1,W['room'][0]); R=W['drab'][3]
    for j in range(8): b=j if j<4 else 1; y=10-j if neer else 2+j; u.r(7-b,y,8+b,y,R)
    o=C(c.w,min(32,c.h)); o.a[:]=c.a[c.h-o.h:]; o.at(u,(o.w-16)//2,0); o.bron='volume'; return o
def plas(n=0):
    """plas paars spul op de vloer: bolle rand, een glans en een losse druppel"""
    c=C(26,16); R=W['drab']; f=lambda x,y,g:min(math.hypot((x-11)/(9.6-g),(y-7)/(4.9-g*.7)),math.hypot((x-(17 if n%2 else 6))/(6-g),(y-9)/(4.2-g*.7)))
    for y in range(16):
        for x in range(26):
            if f(x,y,0)<=1: c.p(x,y,R[3] if f(x,y,1)>1 else R[2] if f(x,y-1.2,2)>1 else R[1])
    c.r(7,5,10,5,R[0]); c.r(6,6,7,6,R[0]); c.r(22,3,23,3,R[3]); c.r(21,4,24,5,R[2]); c.r(22,4,22,4,R[0]); c.r(22,6,23,6,R[3])
    if n%3==1: c.a=c.a[:,::-1].copy()
    return c
def leiding(w,m=None,af=()):
    """koperen leiding langs de wand met beugels; m = plek van een manometer, af = plekken waar een pijp naar beneden gaat"""
    c=C(w,26); R=W['koper']; Z=W['ijzer']
    for x in af: c.r(x-1,8,x+4,25,UIT); c.r(x,8,x,25,R[0]); c.r(x+1,8,x+2,25,R[1]); c.r(x+3,8,x+3,25,R[3])
    c.r(0,5,w-1,11,UIT); c.r(0,6,w-1,6,R[0]); c.r(0,7,w-1,8,R[1]); c.r(0,9,w-1,9,R[2]); c.r(0,10,w-1,10,R[3])
    for x in af: c.r(x-2,22,x+5,25,UIT); c.r(x-1,23,x+4,24,Z[1]); c.r(x-1,23,x+4,23,Z[0])      # de aftakking gaat met een flens de muur in
    for x in (0,w-4): c.r(x,2,x+3,14,UIT); c.r(x+1,3,x+2,13,Z[1]); c.r(x+1,3,x+2,5,Z[0]); c.r(x+1,11,x+2,13,Z[2])      # en de leiding zelf ook
    for x in range(26,w-20,26): c.r(x,4,x+5,12,UIT); c.r(x+1,5,x+4,11,Z[1]); c.r(x+1,5,x+4,6,Z[0]); c.r(x+1,10,x+4,11,Z[2])
    if m is not None:
        for y in range(-7,8):
            for x in range(-7,8):
                r=math.hypot(x,y)
                if r<7.4: c.p(m+x,8+y,UIT if r>6.3 else W['oker'][1] if r>5 else UIT if r>4.3 else W['wit'][0])
        c.r(m,5,m,8,W['rood'][2]); c.p(m+1,5,W['rood'][2]); c.p(m-3,9,UIT); c.p(m+3,9,UIT); c.p(m,8,UIT)
    return c
def vel():
    L=[('muur_h',muurtje(0,0,1,1)),('muur_v',muurtje(1,1,0,0)),('hoek',muurtje(0,1,1,0)),('kier_v',muurtje(0,0,1,1,'v')),('kier_h',muurtje(1,1,0,0,'h')),('plaatA',plaat(0,False)),('plaatA_in',plaat(0,True)),('poortA',poort(0,True)),('poortA_open',poort(0,False)),('gat',gat(0)),('gat_vol',gat(1)),
       ('grootvat',grootvat()),('grootvat2',grootvat('golf2',20,14.5,0)),('grootvat3',grootvat('limoen',30,14.5,1)),('distilleer',distilleer()),('vaatjes',vaatjes()),('plas',plas()),('plas2',plas(1)),('leiding',leiding(80,40,(10,))),('lift',lift(False)),('liftneer',lift(True))]
    for n,o in L: o.naam=n
    return [o for _,o in L]
if __name__=='__main__':
    from PIL import Image
    from assetkeur import keur
    L=vel(); rij=[[]]; b=0
    for o in L:
        if b+o.w+6>330: rij.append([]); b=0
        rij[-1].append(o); b+=o.w+6
        if o.naam in('plaatA','poortA','grootvat','grootvat2','grootvat3','distilleer','vaatjes'): q,F=keur(o,o.naam,True); print(f'{o.naam:12}{o.w}x{o.h}',*F or ['ok'],sep='\n   ' if F else '  ')
    H=sum(max(o.h for o in r)+8 for r in rij); c=C(336,H); c.r(0,0,335,H-1,VL); y=0
    for r in rij:
        x=4; y+=max(o.h for o in r)+6
        for o in r: c.at(o,x,y-o.h); x+=o.w+6
    Image.fromarray(c.a[...,:3]).resize((336*4,H*4),0).save(sys.argv[1])
