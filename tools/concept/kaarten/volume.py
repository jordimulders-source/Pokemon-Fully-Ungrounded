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
def lijnen(r,contour,fijn=False):
    """lijnwerk zoals Emerald: dezelfde donkere lijn als de buitenrand ook BINNEN het meubel, om elk onderdeel en op de vouw van bovenkant naar voorkant.
    Kleine deeltjes (kopje, bol wol) krijgen de donkerste tint van hun eigen kleur; stil=True blijft zonder lijn"""
    I,t,img,Ny=r['id'],r['t'],r['img'],r['N'][...,1]; H,W_=I.shape; DL=r['delen']; stil=np.array([d.stil for d in DL]+[True]); vol=I>=0
    p=lambda a,j,i,c:np.pad(a,2,constant_values=c)[2+j:H+2+j,2+i:W_+2+i]
    buiten=np.zeros((H,W_),bool); binnen=buiten.copy(); kaal=img.copy(); tinten(r,kaal)
    for k,d in enumerate(DL):
        if hasattr(d,'draad'): kaal[d.draad(r)&(I==k),:3]=d.R[2]           # draden van een bol wol: na het opschonen, als dunne hele bogen
    img[:]=kaal
    for j,i in ((-1,0),(1,0),(0,-1),(0,1)):
        n=p(I,j,i,-1); dt=t-p(np.where(vol,t,1e4),j,i,1e4); buiten|=vol&(n<0); ander=vol&(n>=0)&(n!=I)&~stil[n]
        binnen|=ander&((dt>.6)|((np.abs(dt)<=.6)&(n>I)))|(vol&(n==I)&(dt>5))|(vol&~stil[I]&(n>=0)&(n!=I)&stil[n]&(dt<-2.5))      # voor een stille achtergrond (kast, gat) draagt het ding zelf de lijn
    alles=buiten|binnen; binnen&=np.any([p(alles,j,i,False) for j in (-1,0,1) for i in (-1,0,1) if j or i],0)      # losse stip is geen lijn
    vouw=np.zeros((H,W_),bool); dicht=buiten.copy()
    z=dicht|binnen; opzij=np.any([p(z,0,i,False) for i in (0,-1,1,-2,2)],0); dicht=np.any([p(z,j,0,False) for j in (0,-1,1,-2,2)],0)      # geen vouwlijn pal boven of onder een andere lijn: dat wordt rommel; opzij loopt hij door tot de rand
    for k,d in enumerate(DL):
        m=I==k; top=m&(Ny>.7); groot=m.sum()>=34; c=d.lijn or (contour if groot else d.R[-1])
        if not d.stil:
            img[m&binnen]=c+(255,)
            if groot and top.sum()>40 and (m&(Ny>.93)).sum()>.55*top.sum() and (m&~top).sum()>30:      # echt plat bovenvlak (geen bol): rand rondom doortrekken
                q=m&~top&~dicht&(p(top,-1,0,False)|(~opzij&(p(top,0,-1,False)|p(top,0,1,False)))); 
                if q.any(0).sum()>=.7*top.any(0).sum(): vouw|=q; img[q]=c+(255,)                       # alleen hele lijnen, geen streepjes
        img[m&buiten]=(d.lijn or contour)+(255,)
    L=buiten|(binnen&~stil[I])|(vouw&~stil[I])
    for y,x in zip(*np.nonzero(L&~buiten)):                               # geen klonten: waar lijnen samenkomen blijft de lijn een pixel dik
        if any(L[y+j:y+j+2,x+i:x+i+2].all() for j in (-1,0) for i in (-1,0) if 0<=y+j<H-1 and 0<=x+i<W_-1): L[y,x]=False; img[y,x]=kaal[y,x]
    r['rand']=L
B.lijnen=lijnen
def tinten(r,img,n=6):
    """tintvlekjes kleiner dan n pixels gaan op in het vlak eromheen (binnen hetzelfde onderdeel)"""
    I=r['id']; H,W_=I.shape
    for _ in range(2):
        code=(img[...,0].astype(int)<<16)|(img[...,1].astype(int)<<8)|img[...,2]; gezien=I<0
        for y0,x0 in zip(*np.nonzero(I>=0)):
            if gezien[y0,x0]: continue
            st=[(y0,x0)]; gezien[y0,x0]=True; vlak=[]; om={}
            while st:
                y,x=st.pop(); vlak.append((y,x))
                for a,b in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                    if 0<=a<H and 0<=b<W_ and I[a,b]==I[y0,x0]:
                        if code[a,b]==code[y0,x0]:
                            if not gezien[a,b]: gezien[a,b]=True; st.append((a,b))
                        else: om[code[a,b]]=om.get(code[a,b],0)+1
            if len(vlak)<n and om:
                k=max(om,key=om.get)
                for y,x in vlak: img[y,x,:3]=(k>>16,k>>8&255,k&255); code[y,x]=k
def D(f,r,tex=None,**k): return Deel(f,W[r] if isinstance(r,str) else r,tex,**k)
def schoon(r):
    """losse pixels binnen een deel krijgen de kleur van de meeste buren (geen vlekjes); lijnen blijven staan"""
    a=r['img']; H,W_=a.shape[:2]; m=(a[...,3]>0)
    for _ in range(2):
        q=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; q=np.where(m,q,-1); p=np.pad(q,1,constant_values=-1); n=np.stack([p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]])
        for y,x in zip(*np.nonzero(m&~r['rand']&(n!=q).all(0)&(n>=0).all(0))): z=n[:,y,x]; k=max(set(z.tolist()),key=z.tolist().count); a[y,x,:3]=(k>>16,k>>8&255,k&255)
def beeld(w,h,delen,grond=None,rek=1.32,na=None):
    """rek: hoogte maal 1.32, zodat hoogte en diepte zich verhouden zoals bij de meubels van Emerald"""
    h=round(h*rek)+4
    for d in delen: d.f=(lambda f:lambda p:f(p/np.array([1,rek,1]))*.8)(d.f)
    r=B.beeld(w,h,delen,grond=grond or h//3,contour=UIT,stap=90); schoon(r); na and na(r,r['P']/np.array([1,rek,1])); a=r['img']; ys,xs=np.nonzero(a[...,3]); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    assert x0>0 and y0>0 and x1<w-1 and y1<h-1,('doek te klein',x0,y0,x1,y1)
    c=C(x1-x0+1,y1-y0+1); c.a[:]=a[y0:y1+1,x0:x1+1]; m=c.a[...,3]>0; p=np.pad(m,1)
    rand=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); c.a[rand,:3]=UIT
    los=m&~(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]); c.a[los]=0; c.bron='volume'; G=grond or h//3; c.plek=lambda x,y,z:(round(w/2+x-.5-x0),round(h-G-(y*rek*B.CA-z*B.SA)-.5-y0)); return c
def kegelkrans(y0,h,r,n,fase,zak=3.):
    """krans sparrentakken: kegel met gepunte, hangende rand"""
    def f(p):
        a=np.arctan2(p[:,0],p[:,2]); d=np.hypot(p[:,0],p[:,2]); pt=np.abs(((a*n/(2*np.pi)+fase)%1)-.5)*2; R=r*(.74+.26*(1-pt)); t=(p[:,1]-y0)/h; boven=d-R*(1-np.clip(t,0,1)); onder=(y0-zak*(d/r)**2*(1.1-pt))-p[:,1]
        return np.maximum(np.maximum(boven*.62,onder*.7),p[:,1]-y0-h)
    return f
SPAR=W['blad'][1:]+[W['blad'][3]]
def spar():
    """jonge spar rondom vol takken, in een houten ton met ijzeren banden"""
    d=[D(cil((0,0,0),9.5,16,1,11.5),'warm',groeven('a',19,3,licht=False,d=2)),D(ring((0,7.4,0),10.4,1.2),'steen'),D(cil((0,15.4,0),9.4,1.2),'donker',vlak=2,stil=True),D(cil((0,15,0),2.4,12),'donker')]
    for i,(y,h,r,n) in enumerate(((27,18,16.5,11),(37,17,13.5,10),(47,16,10.5,8),(56,16,7,7))): d.append(D(kegelkrans(y,h,r,n,i*.5),SPAR,dr=(.86,.5,.22,.05)))
    return beeld(64,84,d,30,1.08)
def slee():
    """houten slee overdwars: open onder de zitting, twee losse glij-ijzers met een ronde krul voorbij de zitting, deken erover"""
    d=[]
    for z in (-9,9):                                                           # achterste ijzer blijft laag: twee krullen boven elkaar lezen als een 3
        krul=[(19+math.sin(a)*7.5,8.9-math.cos(a)*7.5,z) for a in [math.radians(q) for q in range(0,211 if z>0 else 31,30)]]
        d+=[D(buis([(-25 if z>0 else -16,1.4,z)]+krul,[1.3]*(len(krul)+1)),'steen')]+[D(doos((x,6,z),(1.5,4.6,1.2),.3),'warm',vlak=1) for x in (-18,-2,11)]
    d+=[D(doos((-4,11.4,z),(19,1,2.3),.5),'hout') for z in (-8,-2.7,2.7,8)]+[D(doos((x,10,0),(1.3,.9,10),.3),'warm') for x in (-18,11)]
    d+=[D(doos((-7,12.6,0),(6,1,10.8),.6),'rood')]+[D(doos((-7+x,12.9,0),(1,1,10.9),.2),'room') for x in (-3.4,3.4)]
    return beeld(76,60,d,24)
def kleed_(x,kl,soort):
    """kledingstuk aan een knaapje, plat zoals het hangt: jurk met bandjes, hemd met mouwen, broek"""
    pl=lambda pts:(lambda p:np.maximum(np.maximum((np.abs(p[:,0]-x)-np.interp(p[:,1],[a for a,_ in pts],[b for _,b in pts]))*.7,np.abs(p[:,2])-2.2),np.maximum(pts[0][0]-p[:,1],p[:,1]-pts[-1][0])))
    haak=[D(buis([(x,36,0),(x,41,0)],[.8,.8]),'steen'),D(buis([(x-6,33.6,0),(x,36.6,0),(x+6,33.6,0)],[1.1]*3),'hout')]
    if soort=='jurk': return haak+[D(pl([(8,8.4),(20,5),(24,3.6),(29,5.4)]),kl,groeven('x',4.2,.9)),D(doos((x,24,1),(3.9,1.2,1.8),.3),'oker'),D(pl([(6,8.8),(8.6,8.6)]),'roze',vlak=1,stil=True)]+[D(buis([(x+s*3.6,29,0),(x+s*3.2,34.6,0)],[1.1,1.1]),kl) for s in (-1,1)]
    if soort=='hemd': return haak+[D(pl([(14,5.6),(28,5.6),(33.6,3.4)]),kl),D(doos((x,20.6,2.4),(5.4,1.5,.5),.1),'room',stil=True),D(doos((x,33,1),(2.2,1.2,1.8),.3),'room')]+[D(buis([(x+s*5,31,0),(x+s*8.4,23,.6)],[2.3,2.1]),kl) for s in (-1,1)]
    return haak+[D(doos((x,31.4,0),(5.6,1.5,2.4),.4),'oker')]+[D(buis([(x+s*2.7,29.6,0),(x+s*3.6,8.6,0)],[2.7,3]),kl) for s in (-1,1)]
def kledingrek():
    """rijdend rek met een jurk, een hemd en een broek, en een plank onderin; poten met wieltjes"""
    d=[D(buis([(-30,41,0),(30,41,0)],[2.1,2.1]),'steen')]
    for s in (-1,1): d+=[D(buis([(s*30,3,0),(s*30,41,0)],[1.9,1.9]),'steen'),D(doos((s*30,3.4,0),(2.4,1.8,13),.6),'steen'),D(ell((s*30,1.8,12),(2,1.9,2)),'steen',vlak=1),D(ell((s*30,1.8,-12),(2,1.9,2)),'steen',vlak=1)]
    for x,k,q in ((-18,'roze','jurk'),(1,'turk','hemd'),(19,'rood','broek')): d+=kleed_(x,k,q)
    d+=[D(doos((0,2.6,1),(28,1.2,9),.3),'wit',vlak=1)]
    return beeld(76,64,d,20)
def droogrek(KL):
    """droogrek met geverfde doeken over de lat"""
    d=[]
    for s in (-1,1): d+=[D(buis([(s*26,0,-9),(s*26,34,0)],[1.5,1.5]),'warm'),D(buis([(s*26,0,9),(s*26,34,0)],[1.5,1.5]),'warm')]
    d+=[D(buis([(-28,34,0),(28,34,0)],[1.7,1.7]),'warm')]
    for i,k in enumerate(KL): x=-18+i*12; l=(29,32,30,31)[i]; d+=[D(B.samen(doos((x,34-l/2,2.6),(4.6,l/2,.8),.4),buis([(x-4,34,0),(x+4,34,0)],[2.9,2.9]),doos((x,34-l/2+3,-2.6),(4.6,l/2-3,.8),.4)),k,groeven('x',5,1,d=1)),D(doos((x,34-l+3,2.8),(4.8,.9,.9),.2),'room'),D(doos((x,34-l+11,3),(4.7,2.2,.8),.2),'room')]
    return beeld(78,64,d,22)
def hangmat():
    """hangmat van geweven banen tussen twee palen; het doek zakt in het midden en krult aan de randen"""
    d=[D(buis([(s*36,0,0),(s*36,36,0)],[2.6,2.4]),'warm') for s in (-1,1)]+[D(cil((s*36,28,0),3.1,4,.6),'room') for s in (-1,1)]
    g=lambda x,z:11+19*(x/33)**2+.05*z*z
    def baan(x0,x1,dik=1.1):
        def f(p):
            x,y,z=p[:,0],p[:,1],p[:,2]; b=11*np.sqrt(np.clip(1-(np.abs(x)/35)**3,0.03,1)); q=np.abs(y-g(x,z))*.62-dik; return np.maximum(np.maximum(q,np.abs(z)-b),np.maximum(x0-x,x-x1))
        return f
    B_=[-31,-24,-16,-8,0,8,16,24,31]
    for i,(a,b) in enumerate(zip(B_,B_[1:])): d.append(D(baan(a,b),('turk','roze','turk','room','turk','roze','turk','roze')[i]))
    for s in (-1,1): d+=[D(buis([(s*35,30,0),(s*31,g(31,0),z)],[1.2,1.2]),'warm',vlak=1) for z in (-5,5)]
    return beeld(100,72,d,24)
def lage_kast():
    """laag boekenkastje, bovenop een radio en een schemerlamp"""
    d=[D(B.min_(doos((0,11,0),(20,11,8),.6),doos((-9.4,11.5,8),(8,7.6,9)),doos((9.4,11.5,8),(8,7.6,9))),'warm'),D(doos((0,22.6,0),(21.4,1.4,9.4),.5),'warm'),D(doos((0,11.5,-1),(17.4,7.6,.6)),'donker',vlak=2,stil=True,schaduw=0)]
    KL=['rood','turk','oker','blauw','teja','blad','roze','paars']
    for q,x0 in enumerate((-16.4,2.4)):
        for i in range(4): h=(5.6,4.6,6,5)[(i+q)%4]; d.append(D(doos((x0+i*3.7+1.2,4+h,1.4),(1.5,h,1.6),.2),KL[(i*3+q)%8],schaduw=0))
    c=beeld(64,76,d,22,1.2); o=C(c.w,c.h+13); o.bron='volume'; o.at(c,0,13); T=W['teja']; R=W['room']; O=W['oker']; N=W['donker']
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
    d=[D(doos((0,11,-17),(13.4,11,1.6),.8),'warm'),D(doos((0,5,0),(12,3.4,16),.5),'warm'),D(doos((0,9.4,-1),(11.4,2.6,15),1.4),'wit'),D(doos((0,13.4,-10.6),(8.6,2.6,3.8),2.4),'wit'),D(doos((0,8.6,5),(13.8,6,10.4),3.4),K,groeven('x',9.2,1),dr=(.86,.62,.34,.1)),D(doos((0,9.4,-4.4),(13.4,5.6,2.2),1.8),'wit'),D(doos((0,5,16.6),(13.4,5,1.5),.8),'warm')]
    return beeld(40,84,d,34,1.)
