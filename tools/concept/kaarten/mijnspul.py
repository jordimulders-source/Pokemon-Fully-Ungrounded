#!/usr/bin/env python3
"""Spullen van de mijn (Spoortunnel) als echte volumes, allemaal door dezelfde camera als de meubels (volume.py): groot bovenvlak, smallere voorkant,
licht van linksboven. Na Jordi (30 dec): "de kar verandert helemaal als je erin zit opeens, verder vind ik ook hier het perspectief van de assets niet allemaal even netjes".
De mijnkar is één model: op het spoor (kar) en tijdens de rit (graphics/fu_dungeons/kar.png) exact dezelfde pixels.
python3 mijnspul.py <vel.png>   = proefvel;   python3 mijnspul.py rom   = kar.png voor de game"""
import sys,os,math,functools
import numpy as np
from PIL import Image
import volume as v
from volume import doos,cil,ell,buis,rolz,ring,groeven,V,D,B
from eigen import C
def hx(*a): return [tuple(int(q[i:i+2],16)&0xF8 for i in (0,2,4)) for q in a]
LIJN=(32,24,40)
HOUT=hx('f0c088','d09858','a86c40','784828','502c28'); LICHT=hx('f8e0a8','e0b870','b88850','886040','583830'); IJZER=hx('d8e0f0','a0a8c0','707898','505070','302c48')
JUTE=hx('f8e8b8','e0c890','b89868','886848','583c30'); ROEST=hx('f0b080','d08050','a05840','703840','482838'); ROOD=hx('f8a088','e05848','b03040','702838'); GROEN=hx('b8f088','68c848','389040','285838')
GLOED=hx('f8f8c0','f8d858','e0a038','a86030'); ZOUT=hx('f8f8f8','e0e8f8','b0c0e0','8090c0','6070a0'); DONK=hx('382838','281c30','201828','181420')
def beeld(w,h,d,grond=None,rek=1.25,na=None):
    oud=v.UIT; v.UIT=LIJN
    try: return v.beeld(w,h,d,grond,rek,na)
    finally: v.UIT=oud
def voor_(r,m): return np.where(m&(r['N'][...,1]<.6),1,0)                       # voorkant een tint donkerder dan het bovenvlak
def bak(buiten,binnen): return lambda p:np.maximum(buiten(p),-binnen(p))
@functools.lru_cache(None)
def kar_(kant):
    """kant 'zij' (rijdt naar links of rechts) of 'eind' (omhoog of omlaag) -> hele kar en alleen de voorwand (die komt vóór de speler), beide op 32x32"""
    a,b=(11.4,6) if kant=='zij' else (8.6,8); r_={}
    d=[D(bak(doos((0,8,0),(a,4.6,b),1),doos((0,11,0),(a-2,6.6,b-2),.4)),IJZER),D(doos((0,5.6,0),(a-2.2,.5,b-2.2)),IJZER,vlak=3,stil=True,schaduw=0),
       D(bak(doos((0,12.2,0),(a+.7,.9,b+.6),.4),doos((0,12.2,0),(a-1.4,3,b-1.3),.3)),IJZER,dr=(.4,.3,.12,.04))]
    for x in ((-6,6) if kant=='zij' else (0,)): d.append(D(doos((x,7.8,b+.2),(1.1,4,.5)),IJZER,vlak=1,stil=True))
    if kant=='zij': d+=[D(rolz((x,2.8,b-.4),3.2,2.4,.4),ROEST,vlak=1) for x in (-6.8,6.8)]
    else: d+=[D(doos((s*6,2.6,b-1.4),(1.9,2.7,2),.6),ROEST,vlak=1) for s in (-1,1)]
    c=beeld(40,40,d,16,na=lambda r,P:r_.update(img=r['img'].copy(),z=P[...,2].copy()))
    ys,xs=np.nonzero(r_['img'][...,3]); z=r_['z'][ys.min():ys.max()+1,xs.min():xs.max()+1]; heel=C(32,32); voor=C(32,32); f=C(c.w,c.h); f.a[:]=c.a; f.a[z<b-2.4]=0
    X=(32-c.w)//2; Y=23-c.h                                       # onderkant op de voorste rail: 15 px onder de bovenkant van de cel
    heel.at(c,X,Y); voor.at(f,X,Y); return heel,voor
def kar(kant='zij'): return kar_(kant)[0]
def hendel(aan):
    """wisselhendel: voetplaat met een gleuf, stang scheef naar links (rood) of rechts (groen)"""
    s=1 if aan else -1
    return beeld(28,40,[D(doos((0,1.9,0),(6.6,1.9,5.4),.6),IJZER),D(doos((0,3.9,0),(4.2,.3,1.5)),DONK,stil=True,vlak=1),D(buis([(0,3,0),(s*4,12,0)],[1.3,1.2]),LICHT,vlak=1),D(ell((s*4.4,13.6,0),(2.8,2.5,2.8)),GROEN if aan else ROOD)],12)
def lantaarn():
    d=[D(cil((0,0,0),5.6,2.4,.5),IJZER,vlak=1),D(cil((0,2.4,0),4.2,7.4,.4),GLOED,dr=(.5,.2,.05,.0)),D(cil((0,9.6,0),5.7,3.6,.5,2.4),IJZER),D(buis(B.boog(lambda t:(math.cos(t*math.pi)*3.6,12.6+math.sin(t*math.pi)*4.4,0)),[.8]*14),IJZER,vlak=1)]
    return beeld(28,40,d,12)
def _zak(x,z,s=1.):
    return [D(B.samen(ell((x,5*s,z),(6.8*s,5.8*s,5.8*s)),doos((x,2*s,z),(5.4*s,2*s,4.4*s),1.6),k=2.2),JUTE),D(cil((x,10*s,z),2.7,1.8,.5),ROOD,vlak=1),D(cil((x,11.6*s,z),1.9,3.2,.4,3.9),JUTE)]
def zakken(): return beeld(48,44,_zak(-7.8,-2)+_zak(7.6,1,.94),16)
def _krat(x,y,z,b=7,h=5.6,t=6.4):
    """krat: planken bovenop, voorkant met een lijst"""
    return [D(doos((x,y+h,z),(b,h,t),.4),LICHT,lambda r,m:voor_(r,m)+np.where(m&(r['N'][...,1]>.7)&((r['P'][...,2]-z)%4.3<1),1,0),dr=(.45,)),D(doos((x,y+h,z+t+.1),(b-2.2,h-2.2,.35)),LICHT,vlak=2,stil=True,dr=())]
def kratten(): return beeld(48,64,_krat(-7.6,0,2)+_krat(7.6,0,2)+_krat(-1,11.6,-.6),20)
def _ton(x,z,R=6.9):
    def t(r,m):                                                 # duigen en twee ijzeren banden
        y=r['P'][...,1]/1.25; o=np.where((r['P'][...,0]-x+40.6)%3.8<.9,1,0); return np.where(m&(r['N'][...,1]<.6),o,0)
    def band(y): return D(cil((x,y,z),R+.1,2.2,.2),IJZER,vlak=1,stil=True)
    return [D(cil((x,0,z),R-.5,14.6,.6),HOUT,t),band(2.6),band(9.2),D(cil((x,14.4,z),R-1.9,.7),LICHT,lambda r,m:np.where(m&((r['P'][...,0]-x+40)%4.6<.9),1,0),dr=())]
def vaten(): return beeld(48,56,_ton(-7.4,-1.5)+_ton(7.4,1),20)
def werkbank():
    """werkbank met een blok zout, een hamer en een beitel"""
    d=[D(doos((0,10.6,0),(15,1.6,9.4),.4),HOUT,lambda r,m:voor_(r,m)+np.where(m&(r['N'][...,1]>.7)&((r['P'][...,2]+20)%6.3<1),1,0))]+[D(doos((x,4.6,z),(1.7,4.6,1.7),.3),HOUT,vlak=1) for x in (-12.4,12.4) for z in (-7,7)]
    d+=_punten([(-8,-1,3.4,9,-.5),(-4,1.6,2.6,5.6,1)],12)+[D(buis([(2,12.9,4),(10.6,12.9,1.2)],[1,1]),LICHT,vlak=1),D(doos((10.8,13.6,1),(1.8,1.7,3.2),.4),IJZER),D(buis([(3,12.8,-4.6),(9,12.8,-5.4)],[1,.8]),IJZER)]
    return beeld(48,56,d,20)
def bank():
    """bankje van twee planken op schragen, zonder leuning"""
    d=[D(doos((0,7.4,z),(15,1.3,2.9),.3),HOUT,voor_,dr=()) for z in (-3.3,3.3)]+[D(doos((x,3.2,0),(1.5,3.2,5.4),.3),HOUT,vlak=2) for x in (-10.6,10.6)]
    return beeld(48,40,d,16)
def _punten(L,y0=0):
    """kristallen: zeskantige staaf met een punt; (x,z,straal,hoogte,helling)"""
    o=[]
    for x,z,r,h,s in L:
        def f(p,x=x,z=z,r=r,h=h,s=s):
            q=p-V(x,y0,z); t=np.clip(q[:,1]/h,0,1); q0=q[:,0]-s*t; a=np.max([np.abs(q0),np.abs(q0*.5+q[:,2]*.866),np.abs(q0*.5-q[:,2]*.866)],0); return np.maximum(np.maximum(a-r,(a-r+(q[:,1]-h*.66)*r/(h*.34))*.75),-q[:,1])
        o.append(D(f,ZOUT,lambda r,m:np.where(m,np.where(r['N'][...,0]<-.3,0,np.where(r['N'][...,0]>.3,2,1)),0),dr=()))
    return o
def kristal(): return beeld(48,72,_punten([(0,-4,4.4,25,0),(-8,-1,3.6,17,-3),(8,-1,3.7,19,3),(-3.6,5,3,9,-1),(4.4,5.4,2.9,11,1)]),22)
def zouthoop(n=0):
    """bult zout met een ronde voet en een ingezakte flank"""
    f=lambda p:B.glad(np.maximum(np.hypot(p[:,0]*(.94 if n else 1),p[:,2]*1.15)-13.4*np.clip(1-np.clip(p[:,1],0,99)/(12.5-n),0,1)**.8,p[:,1]-14)*.6,ell((5-9*n,1.6,5),(7,3.4,5))(p),3.)
    return beeld(48,48,[D(f,ZOUT,dr=(.72,.46,.22,.05))],18)
def laddergat():
    """luik in de vloer: houten raamwerk om een donker gat, met de bovenkant van de ladder erin"""
    d=[D(bak(doos((0,1.6,0),(8.4,1.6,8),.3),doos((0,1,0),(5.8,4,5.6))),HOUT,voor_,dr=()),D(doos((0,.1,0),(5.8,.1,5.8)),DONK,vlak=3,stil=True,schaduw=0)]
    d+=[D(buis([(x,.4,3),(x,13,-3.6)],[1.1,1.1]),LICHT) for x in (-3.2,3.2)]+[D(buis([(-3.2,y,z),(3.2,y,z)],[.7,.7]),LICHT,vlak=1) for y,z in ((3,1.6),(6.6,-.2),(10.2,-2.1))]
    return beeld(32,44,d,14)
def ladderop():
    """ladder die tegen de rotswand staat, met een gat naar de verdieping erboven bovenin de wand"""
    c=C(24,46); X=11.5
    for y in range(1,17):
        b=round(8.4*math.sqrt(max(0,1-((9-y)/8.5)**2))) if y<9 else 8
        c.r(round(X-b)-1,y,round(X+b)+1,y,DONK[0]); c.r(round(X-b),y+1,round(X+b),y+1,DONK[3])
    for x in range(3,21): c.p(x,17,HOUT[3]); c.p(x,18,HOUT[4])
    for y in range(9,45,5):                                     # sporten met een bovenkant
        c.r(7,y,16,y,HOUT[1]); c.r(7,y+1,16,y+1,HOUT[3])
    for x in (5,16): c.r(x,5,x+3,45,LIJN); c.r(x+1,6,x+1,44,HOUT[0]); c.r(x+2,6,x+2,44,HOUT[2])
    c.r(9,45,15,45,(0,0,0)); c.a[45,9:16]=0; return c
def schroot(n=0):
    """hoop oud ijzer: platen, een wiel, een pijp en een kist; elk stuk met een eigen bovenkant"""
    R=B.draai
    if n!=1: d=[D(ell((0,1,0),(14,6,8)),ROEST,vlak=1),D(R(doos((-5,8,0),(7,1.1,5),.2),(-5,8,0),'z',14) if 0 else doos((-6,6.5,1),(6.4,3,5),.4),IJZER),D(doos((5.4,5,2),(6.4,2.2,5),.4),ROEST),D(doos((-3,11,-2),(5,1.6,4),.4),ROEST),D(rolz((7,8.6,5),4.6,2,.4),IJZER,vlak=1),D(rolz((7,8.6,6.2),1.6,1.6,.3),ROEST),D(buis([(-1,9,-3),(9,17,-5)],[1.7,1.7]),IJZER)]
    else: d=[D(ell((0,1,0),(14,5,8)),ROEST,vlak=1),D(doos((5,5.6,0),(7,3.4,5.6),.5),ROEST),D(doos((5,10.2,-1),(5,1.4,4),.4),IJZER),D(rolz((-6.6,5.6,4.6),5.4,2.2,.4),IJZER,vlak=1),D(rolz((-6.6,5.6,6),1.9,1.6,.3),ROEST),D(cil((-6,6,-3),3.4,6.6,.6),ROEST),D(buis([(1,8,5.4),(12,4.4,7)],[1.4,1.4]),IJZER)]
    if n==2:                                                    # dezelfde hoop andersom; het licht blijft links
        for q in d: q.f=(lambda f:lambda p:f(p*V(-1,1,1)))(q.f)
    return beeld(48,56,d,20)
def puin():
    """ingestorte gang: hoop rotsblokken, 2 cellen breed"""
    K=hx('d0b8a0','a88c78','806858','604840','402c30')
    return beeld(56,96,[D(ell((x,h*.8,z),(r,h,r*.86)),K) for x,z,r,h in ((-8,-20,8,9),(7,-22,9,11),(-1,-12,9,12),(9,-6,7.6,9),(-9,-3,8.6,10),(1,5,9,10),(-10,12,6.4,6),(10,11,6.6,7))],44,1.1)
def schraag(g,x,y,diep,h=3):
    """houten schraag onder het spoor: twee schuine poten met een kruis, stap voor stap donkerder naar beneden"""
    X,Y=x*16,(y+1)*16; T=[HOUT,hx('b08050','885c40','603c30','402830','281c30'),hx('684838','503430','382430','281c30','201830')]
    def p(i,q,k):
        if 0<=q<h*16-4: R=T[min(2,q*3//(h*16-4))]; g.p(X+i,Y+q,R[k])
    for q in range(-1,h*16-4):
        t=q/(h*16)*2.4
        for s,b in ((-1,4-t),(1,11+t)): b=round(b); p(b-1,q,4); p(b,q,1); p(b+1,q,2); p(b+2,q,4) if s>0 else p(b+2,q,4)
        if q%16 in(8,9,10,11) and q<h*16-14:
            for i in range(round(4-t)+2,round(11+t)): p(i,q,(4,1,2,4)[q%16-8])
def _noem(n,f):
    def g(*a,**k): o=f(*a,**k); o.naam='mijn_'+n; return o
    return g
for _n in 'hendel lantaarn zakken kratten vaten werkbank bank kristal zouthoop laddergat ladderop schroot puin'.split(): globals()[_n]=functools.lru_cache(None)(_noem(_n,globals()[_n]))
def rom():
    F=[*kar_('zij'),*kar_('eind')]; K=sorted({tuple(int(q) for q in px[:3]) for f in F for px in f.a.reshape(-1,4) if px[3]}); assert len(K)<16,len(K)
    a=np.zeros((128,32),np.uint8)
    for i,f in enumerate(F):
        for j,k in enumerate(K): a[i*32:i*32+32][(f.a[...,3]>0)&(f.a[...,:3]==k).all(2)]=j+1
    im=Image.fromarray(a,'P'); im.putpalette(sum([list(k) for k in [(255,0,255)]+K],[])+[0]*3*(15-len(K))); im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../graphics/fu_dungeons/kar.png'),bits=4)
def vel(u):
    L=[kar('zij'),kar('eind'),hendel(0),hendel(1),lantaarn(),zakken(),kratten(),vaten(),werkbank(),bank(),kristal(),zouthoop(),zouthoop(1),laddergat(),ladderop(),schroot(0),schroot(1),schroot(2),puin()]
    im=Image.new('RGBA',(330,120),(176,144,112,255)); x=y=4; r=0
    for o in L:
        if x+o.w>326: x=4; y+=r+5; r=0
        im.alpha_composite(Image.fromarray(o.a),(x,y)); x+=o.w+5; r=max(r,o.h)
    im.resize((1320,480),0).save(u)
if __name__=='__main__': rom() if sys.argv[1]=='rom' else vel(sys.argv[1])
