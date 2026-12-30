#!/usr/bin/env python3
"""Meubels als echte volumes, allemaal door dezelfde camera (45 graden van boven, recht van voren, licht linksboven).
Zo kan geen enkel voorwerp een andere kijkhoek hebben. Assen: x rechts, y omhoog, z naar de kijker; op het scherm is 1 px hoogte = 1 px diepte = .71 px."""
import importlib.util,os,math,sys
import numpy as np
from eigen import C
from interieur import W
_s=importlib.util.spec_from_file_location('beeldhouw_binnen',os.path.join(os.path.dirname(os.path.abspath(__file__)),'beeldhouw.py')); B=importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
B.HOEK=math.radians(45); B.SA,B.CA=math.sin(B.HOEK),math.cos(B.HOEK)
UIT=(72,72,104); K=1/B.CA
doos,cil,ell,buis,draai,rolz,ring,groeven,V,Deel,ln=B.doos,B.cil,B.ell,B.buis,B.draai,B.rolz,B.ring,B.groeven,B.V,B.Deel,B.ln
def D(f,r,tex=None,**k): return Deel(f,W[r] if isinstance(r,str) else r,tex,**k)
def beeld(w,h,delen,grond=None,rek=1.32):
    """rek: hoogte maal 1.32, zodat hoogte en diepte zich verhouden zoals bij de meubels van Emerald"""
    h=round(h*rek)+4
    for d in delen: d.f=(lambda f:lambda p:f(p/np.array([1,rek,1]))*.8)(d.f)
    r=B.beeld(w,h,delen,grond=grond or h//3,contour=UIT,stap=90); a=r['img']; ys,xs=np.nonzero(a[...,3]); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    assert x0>0 and y0>0 and x1<w-1 and y1<h-1,('doek te klein',x0,y0,x1,y1)
    c=C(x1-x0+1,y1-y0+1); c.a[:]=a[y0:y1+1,x0:x1+1]; m=c.a[...,3]>0; p=np.pad(m,1)
    rand=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); c.a[rand,:3]=UIT
    los=m&~(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]); c.a[los]=0; return c
def kegelkrans(y0,h,r,n,fase,zak=3.):
    """krans sparrentakken: kegel met gepunte, hangende rand"""
    def f(p):
        a=np.arctan2(p[:,0],p[:,2]); d=np.hypot(p[:,0],p[:,2]); pt=np.abs(((a*n/(2*np.pi)+fase)%1)-.5)*2; R=r*(.74+.26*(1-pt)); t=(p[:,1]-y0)/h; boven=d-R*(1-np.clip(t,0,1)); onder=(y0-zak*(d/r)**2*(1.1-pt))-p[:,1]
        return np.maximum(np.maximum(boven*.62,onder*.7),p[:,1]-y0-h)
    return f
SPAR=W['blad'][1:]+[W['blad'][3]]
def spar():
    """jonge spar rondom vol takken, in een houten ton met ijzeren banden"""
    d=[D(cil((0,0,0),9.5,16,1,11.5),'warm',groeven('a',14,1.6)),D(ring((0,4,0),10.2,.9),'steen'),D(ring((0,11.5,0),11.2,.9),'steen'),D(cil((0,15.4,0),9.4,1.2),'donker',vlak=1),D(cil((0,15,0),2.4,12),'donker')]
    for i,(y,h,r,n) in enumerate(((27,18,16.5,11),(37,17,13.5,10),(47,16,10.5,8),(56,16,7,7))): d.append(D(kegelkrans(y,h,r,n,i*.5),SPAR,dr=(.86,.5,.22,.05)))
    return beeld(64,84,d,30,1.08)
def ski(x,z,kl,h=46,b=2.6,hel=7):
    """ski die tegen het rek leunt, met omgebogen punt"""
    kan=lambda f:draai(f,(x,4,z),'x',-hel)
    return [D(kan(B.samen(doos((x,h/2+4,z),(b,h/2,.9),.5),buis([(x,h+3,z),(x,h+7,z+1),(x,h+10,z+4)],[b*.8,b*.7,.9]))),kl),D(kan(doos((x,24,z+1.2),(b+.3,3,1.2),.3)),'room')]
def skirek():
    """open bak met dichte rug: twee paar ski's en een snowboard staan er schuin in"""
    d=[D(doos((0,18,-9),(25,18,1.4),.4),'donker',groeven('x',8.3,1.1)),D(doos((0,36.5,-8.4),(26.5,1.6,3),.5),'warm'),D(doos((0,2,0),(25,2,9)),'donker',vlak=1),D(doos((0,6,9),(26.5,6,1.8),.4),'warm',groeven('y',6,1.1))]+[D(doos((s*25,8,0),(1.6,8,9.4),.4),'warm') for s in (-1,1)]
    for x,kl in ((-19,'rood'),(-12.4,'rood'),(12.4,'turk'),(19,'turk')): d+=ski(x,3,kl)
    kan=lambda f:draai(f,(0,4,3),'x',-7)
    d+=[D(kan(doos((0,27,3),(5.4,23,1.),4.8)),'oker'),D(kan(doos((0,36,3.4),(5.6,2.4,1.2),.2)),'rood')]
    return beeld(80,90,d,28,1.12)
def slee():
    """houten slee: lage zitting van drie latten met een donkere voorrand, twee glij-ijzers die voor omkrullen, gevouwen deken"""
    d=[]
    for z in (-7.5,7.5): d+=[D(buis([(-25,1.4,z),(19,1.4,z),(25,3.4,z),(28.4,8,z),(27,12.6,z)],[1.5]*5),'steen')]+[D(doos((x,5,z),(1.6,3.6,1.3),.3),'warm',vlak=1) for x in (-17,0,15)]
    d+=[D(doos((-1,9.8,z),(22,1.4,2.5),.5),'hout') for z in (-6,0,6)]+[D(doos((-1,8.4,8.9),(22,1.9,.8),.3),'warm',vlak=1),D(doos((22,9.6,0),(1.6,1.7,9.4),.4),'warm')]
    d+=[D(doos((-6,11.6,0),(7,1.4,9.2),.7),'rood'),D(doos((-6,8.8,10.2),(7,3.4,.8),.4),'rood',vlak=1)]+[D(doos((-6+x,11.9,0),(1.1,1.4,9.3),.2),'room') for x in (-4,4)]+[D(doos((-6+x,8.8,10.6),(1.1,3.3,.7),.2),'room',vlak=1) for x in (-4,4)]
    return beeld(76,60,d,24)
def houtmuur():
    """houtrek: open bak met dak, gestapelde blokken met de kopse kant naar voren"""
    d=[D(doos((0,40,0),(24,1.6,9),.5),'warm',groeven('z',6,1.2)),D(doos((0,1.5,0),(24,1.5,9),.4),'warm')]+[D(doos((s*22.6,20,z),(1.6,20,1.8),.3),'warm') for s in (-1,1) for z in (-7,7.4)]+[D(doos((0,20,-8.4),(22,19,.5)),'donker',vlak=2)]
    for j in range(4):
        for i in range(4-j%2): x=-15.6+i*10.4+(j%2)*5.2; y=8+j*8.9; d+=[D(rolz((x,y,0),4.9,7.2,.4),'donker',schaduw=0),D(rolz((x,y,.4),3.9,7.3,.2),'bleek',schaduw=0,vlak=0)]
    return beeld(64,70,d,20)
def jurk(x,z,kl,h=27):
    """jurk aan een knaapje: schouders, smal middel, wijde rok met zoom"""
    t=36; n='room' if kl!='room' else 'rood'
    return [D(B.samen(cil((x,t-h,z),6.4,h-10,.5,2.5),cil((x,t-10.5,z),2.5,7,.4,4.2),k=1),kl),D(cil((x,t-10.8,z),3.1,1.7,.3),n),D(cil((x,t-h-.2,z),6.8,2,.4,6.6),n),D(buis([(x-5,t-3.6,z),(x-3.4,t-1.4,z),(x,t-.2,z),(x+3.4,t-1.4,z),(x+5,t-3.6,z)],[1.1]*5),kl,vlak=1),D(buis([(x,t,z),(x,41,z)],[.7,.7]),'steen')]
def kledingrek():
    """rijdend rek met drie jurken en een plank onderin; poten met wieltjes naar voren en achteren"""
    d=[D(buis([(-30,41,0),(30,41,0)],[2.1,2.1]),'steen')]
    for s in (-1,1): d+=[D(buis([(s*30,3,0),(s*30,41,0)],[1.9,1.9]),'steen'),D(doos((s*30,3.4,0),(2.4,1.8,13),.6),'steen'),D(ell((s*30,1.8,12),(2,1.9,2)),'steen',vlak=1),D(ell((s*30,1.8,-12),(2,1.9,2)),'steen',vlak=1)]
    for x,k in ((-17,'roze'),(0,'turk'),(17,'rood')): d+=jurk(x,0,k)
    d+=[D(doos((0,2.6,1),(28,1.2,9),.3),'wit',vlak=1)]
    return beeld(76,64,d,20)
def droogrek(KL):
    """droogrek met geverfde doeken over de lat"""
    d=[]
    for s in (-1,1): d+=[D(buis([(s*26,0,-9),(s*26,34,0)],[1.5,1.5]),'warm'),D(buis([(s*26,0,9),(s*26,34,0)],[1.5,1.5]),'warm')]
    d+=[D(buis([(-28,34,0),(28,34,0)],[1.7,1.7]),'warm')]
    for i,k in enumerate(KL): x=-18+i*12; l=(29,32,30,31)[i]; d+=[D(B.samen(doos((x,34-l/2,2.6),(4.6,l/2,.8),.4),buis([(x-4,34,0),(x+4,34,0)],[2.9,2.9]),doos((x,34-l/2+3,-2.6),(4.6,l/2-3,.8),.4)),k,groeven('x',5,1,d=1)),D(doos((x,34-l+3,2.8),(4.8,.9,.9),.2),'room')]
    return beeld(78,64,d,22)
def hangmat():
    """hangmat van geweven banen tussen twee palen, met kussen; het doek zakt in het midden en krult aan de randen"""
    d=[D(buis([(s*36,0,0),(s*36,36,0)],[2.6,2.4]),'warm') for s in (-1,1)]+[D(cil((s*36,28,0),3.1,4,.6),'room') for s in (-1,1)]
    g=lambda x,z:11+19*(x/33)**2+.05*z*z
    def baan(x0,x1,dik=1.1):
        def f(p):
            x,y,z=p[:,0],p[:,1],p[:,2]; b=11*np.sqrt(np.clip(1-(np.abs(x)/35)**3,0.03,1)); q=np.abs(y-g(x,z))*.62-dik; return np.maximum(np.maximum(q,np.abs(z)-b),np.maximum(x0-x,x-x1))
        return f
    B_=[-31,-24,-16,-8,0,8,16,24,31]
    for i,(a,b) in enumerate(zip(B_,B_[1:])): d.append(D(baan(a,b),('turk','roze','turk','room','turk','roze','turk','roze')[i]))
    for s in (-1,1): d+=[D(buis([(s*35,30,0),(s*31,g(31,0),z)],[1.2,1.2]),'warm',vlak=1) for z in (-5,5)]
    d+=[D(draai(doos((-18,g(-18,0)+3.4,0),(5.4,2.6,7.4),2),(-18,g(-18,0)+4,0),'z',-24),'wit',groeven('x',5,1))]
    return beeld(100,72,d,24)
def lage_kast():
    """laag boekenkastje, bovenop een radio en een schemerlamp"""
    d=[D(B.min_(doos((0,11,0),(20,11,8),.6),doos((-9.4,11.5,8),(8,7.6,9)),doos((9.4,11.5,8),(8,7.6,9))),'warm'),D(doos((0,22.6,0),(21.4,1.4,9.4),.5),'warm'),D(doos((0,11.5,-1),(17.4,7.6,.6)),'donker',vlak=2,stil=True,schaduw=0)]
    KL=['rood','turk','oker','blauw','teja','blad','roze','paars']
    for q,x0 in enumerate((-16.4,2.4)):
        for i in range(4): h=(5.6,4.6,6,5)[(i+q)%4]; d.append(D(doos((x0+i*3.7+1.2,4+h,1.4),(1.5,h,1.6),.2),KL[(i*3+q)%8],schaduw=0))
    c=beeld(64,76,d,22,1.2); o=C(c.w,c.h+13); o.at(c,0,13); T=W['teja']; R=W['room']; O=W['oker']; N=W['donker']
    o.r(4,5,21,18,UIT); o.r(5,6,20,8,T[0]); o.r(5,9,20,9,T[2]); o.r(5,10,20,17,T[1]); o.r(5,10,5,17,T[0]); o.r(20,10,20,17,T[2]); o.r(8,3,17,3,UIT); o.r(8,3,8,5,UIT); o.r(17,3,17,5,UIT)   # radio: bovenvlak, voorkant, hengsel
    o.r(7,11,12,16,UIT); o.r(8,10,11,17,UIT); o.r(8,11,11,16,R[1]); o.r(9,12,10,15,N[2]); o.r(14,11,19,13,UIT); o.r(15,12,18,12,R[0]); o.p(15,15,R[0]); o.p(18,15,R[0]); o.r(5,19,23,19,N[1])
    for y in range(9): q=2+y*.5; a,b=round(30-q),round(30+q); o.r(a-1,y+1,b+1,y+1,UIT); o.r(a,y+1,b,y+1,O[1]); o.r(a,y+1,a+1,y+1,O[0]); o.r(b,y+1,b,y+1,O[2])                                       # lamp: kap, voet, schaduw
    o.r(27,0,33,0,UIT); o.r(23,10,37,11,UIT); o.r(25,10,35,10,O[2]); o.r(29,12,31,17,UIT); o.r(30,12,30,16,W['steen'][0]); o.r(26,16,34,19,UIT); o.r(27,17,33,18,W['steen'][0]); o.r(30,18,33,18,W['steen'][2]); o.r(35,19,37,19,N[1]); return o
def spinnewiel():
    """spinnewiel: open wiel met acht spaken hoog boven een bankje met poten, twee staanders, en een spil met wol"""
    c=(-5,31,0)
    def wiel(p): q=p-V(*c); a=np.hypot(q[:,0],q[:,1])-13; b=np.stack([np.abs(a)-1.5,np.abs(q[:,2])-1.6],-1); return ln(np.maximum(b,0))+np.minimum(b.max(-1),0)
    d=[D(doos((1,9,0),(18,1.6,5.5),.4),'hout'),D(doos((1,6.2,4.6),(16.5,2,1),.2),'warm',vlak=1)]+[D(buis([(x,8,z),(x*1.08,0,z*1.15)],[1.5,1.5]),'warm',vlak=1) for x in (-14,16) for z in (-4,4)]
    d+=[D(wiel,'donker')]+[D(buis([c,(c[0]+12.4*math.cos(a),c[1]+12.4*math.sin(a),0)],[.95,.95]),'hout') for a in [i*math.pi/4 for i in range(8)]]+[D(rolz(c,2.8,3,.4),'rood'),D(buis([(-5,30,3.4),(-5,10,3.4)],[1.4,1.4]),'warm')]
    d+=[D(buis([(14,10,0),(14,28,0)],[1.5,1.5]),'warm'),D(ell((14,32,0),(4.8,5.6,4.8)),'roze',groeven('y',3.6,1,golf=2))]
    return beeld(70,80,d,22,1.08)
def bed(K='rood'):
    """eenpersoonsbed van voren gezien: hoofdeinde, breed bol kussen, omgeslagen laken, bolle deken die over de zijkanten hangt, laag voeteneinde"""
    d=[D(doos((0,11,-17),(13.4,11,1.6),.8),'warm'),D(doos((0,5,0),(12,3.4,16),.5),'warm'),D(doos((0,9.4,-1),(11.4,2.6,15),1.4),'wit'),D(doos((0,13.4,-10.6),(8.6,2.6,3.8),2.4),'wit'),D(doos((0,8.6,5),(13.8,6,10.4),3.4),K,dr=(.86,.62,.34,.1)),D(doos((0,9.4,-4.4),(13.4,5.6,2.2),1.8),'wit'),D(doos((0,5,16.6),(13.4,5,1.5),.8),'warm')]
    return beeld(40,84,d,34,1.)
def kruk(K):
    """rond krukje: zoutblok, daarop een kussen met een licht ovaal zitvlak en een donkere zijkant"""
    d=[D(cil((0,0,0),8.6,8,1),'wit',groeven('a',26,1.6)),D(cil((0,7.6,0),9.4,4,1.2),K,vlak=1),D(cil((0,11.2,0),7.6,.9,.3),K,dr=(.3,.2,.1,.05),stil=True)]
    return beeld(34,44,d,16,1.)
def vel():
    import inspect
    L=[spar(),skirek(),slee(),houtmuur(),kledingrek(),droogrek(('blauw','rood','oker','turk')),hangmat(),lage_kast(),spinnewiel(),bed('blauw'),kruk('roze')]; return L
if __name__=='__main__':
    from PIL import Image
    L=vel(); v=Image.new('RGB',(330,200),(200,150,100)); x=y=4
    for c in L:
        if x+c.w>326: x=4; y+=88
        i=Image.fromarray(c.a); v.paste(i,(x,y),i); print(c.w,c.h); x+=c.w+6
    v.resize((1320,800),0).save(sys.argv[1])
