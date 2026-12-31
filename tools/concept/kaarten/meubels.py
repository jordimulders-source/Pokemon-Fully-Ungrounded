#!/usr/bin/env python3
"""Alle staande meubels van de interieurs als volume door dezelfde camera (volume.py). Regels: docs/concept/kaarten/ASSET_EISEN.md; keuring: assetkeur.py.
Poke Balls komen altijd uit de game (spelbal). Vel: python3 -B meubels.py uit.png [naam ...]"""
import math,random,sys,functools
import numpy as np
from PIL import Image,ImageDraw
import echt
from eigen import C
from interieur import W
from volume import B,D,beeld,doos,cil,ell,buis,draai,rolz,ring,groeven,V,ln,UIT
hx=lambda s:[tuple(int(q[i:i+2],16)&0xF8 for i in (0,2,4)) for q in s.split()]
W.update(cwit=hx('ffffff e8ecf8 c8d0e8 98a0c8'),nacht=hx('6878b8 485898 344078 283060'),cyaan=hx('e8fcff 90ecf8 38c0e0 2084b8'),zout=hx('ffffff f0ecf4 d8d0e4 a8a0c4'),zoutroze=hx('fff0f0 f8dce0 ecc4d0 c898b0'),roet=hx('685878 584868 483c58 403450'),grijs=hx('8c88b0 6c6890 585480 403c60'),metaal=hx('a8a4c0 7c7898 5c5878 443f60'))
_c={}
def vast(f):
    """zelfde aanroep = zelfde plaatje (scheelt rekentijd); altijd een kopie terug"""
    @functools.wraps(f)
    def g(*a,**k):
        s=(f.__name__,a,tuple(sorted(k.items())))
        if s not in _c: _c[s]=f(*a,**k)
        o=_c[s]; n=C(o.w,o.h); n.a[:]=o.a; n.bron=o.bron; n.plek=getattr(o,'plek',None); n.naam=f.__name__; n.smal=getattr(o,'smal',0); return n
    return g
def spelbal(groot=False):
    """Poke Ball uit de game: groot = het tas-icoon (22 px), klein = de bal van de overworld (10 px)"""
    if groot: q=Image.open(echt.REPO+'graphics/items/icons/poke_ball.png'); a=np.array(q)
    else: q=Image.open(echt.REPO+'graphics/object_events/pics/misc/ball_poke.png'); a=np.array(q)[:,:16]
    pal=np.array(q.getpalette()).reshape(-1,3); ys,xs=np.nonzero(a); c=C(xs.max()-xs.min()+1,ys.max()-ys.min()+1)
    ROOD={2:hx('303038')[0],7:hx('982c34')[0],8:hx('b83840')[0],9:hx('d84848')[0],10:hx('f07060')[0],11:hx('ffb8a0')[0]}                                    # het tas-icoon is oranje: beide ballen hetzelfde rood
    if not groot: ROOD={i:hx('b83840')[0] if sum(k)<300 else hx('e05850')[0] for i,k in enumerate(pal[:16].astype(int)) if i and k[0]>k[1]*1.5 and k[0]>90}
    for y,x in zip(ys,xs): c.p(x-xs.min(),y-ys.min(),ROOD.get(int(a[y,x]),tuple(int(v)&0xF8 for v in pal[a[y,x]])))
    c.bron='game'; return c
def bal_op(c,x,y,z,groot=False): b=spelbal(groot); X,Y=c.plek(x,y,z); c.at(b,X-b.w//2,Y-b.h+1); return c
def verf(r,P,k,f):
    """schilder op het vlak van deel k: f(x,y,z,n) -> kleur of None"""
    for j,i in zip(*np.nonzero((r['id']==k)&~r['rand'])):
        q=f(*P[j,i],r['N'][j,i]); 
        if q is not None: r['img'][j,i,:3]=q
def bovenkant(r,P,k,K,in_=2):
    """leeg bovenvlak krijgt een ingelegde rand"""
    m=(r['id']==k)&(r['N'][...,1]>.75); a=B.krimp(m,in_); r['img'][a&~B.krimp(a),:3]=W[K][2]; b=B.krimp(a)&~B.krimp(a,2); u=np.roll(b,1,0)&~b&B.krimp(a,2); r['img'][u,:3]=W[K][0]
def poten(xs,zs,h,r,K): return [D(doos((x,h/2,z),(r,h/2,r),.3),K,vlak=1 if z>0 else 2) for x in xs for z in zs]
def fles(x,y,z,K,h=6,r=2.2,dop='wit',bol=False):
    if bol: return [D(ell((x,y+r*.8,z),(r,r*.8,r*.8)),K),D(cil((x,y+r*1.4,z),1.3,h-r*1.6,.2),dop)]
    return [D(cil((x,y,z),r,h-1.6,.6),K),D(cil((x,y+h-1.8,z),r*.62,1.8,.2),dop)]
def bord(x,y,z,K): return [D(cil((x,y,z),5,1.2,.4),'wit'),D(ell((x-.6,y+1.2,z),(2.8,1.5,2.1)),K),D(ell((x+2,y+1.2,z+.9),(1.2,1.1,1)),'blad')]
def mok(x,y,z,K): return [D(cil((x,y,z),3,5.4,.5),K),D(cil((x,y+5,z),2.1,.5),'donker',vlak=2,stil=True),D(buis([(x+2.8,y+4.2,z),(x+4.9,y+3.8,z),(x+4.7,y+1.7,z),(x+2.8,y+1.4,z)],[.75]*4),K,vlak=1)]
def bol(x,y,z,r,K):
    """bol wol: rond op het scherm, met draden in bogen om een punt linksonder en een kruisende bundel"""
    def draad(q): P=q['P']; X=P[...,0]-x; Y=((P[...,1]/1.32-y-r*.76)*1.32-(P[...,2]-z))*.707; a=np.hypot(X+r*.9,Y+r*.9); return (np.abs(a-r*.95)<.5)|(np.abs(a-r*1.75)<.5)
    e=D(ell((x,y+r*.76,z),(r,r*.76,r)),K,dr=(.7,.3,.1,.02)); e.draad=draad; return e
def leg(w,y,d,items):
    o=[]
    for i in items: o+=i if isinstance(i,list) else [i]
    return o
# ---- planten
@vast
def plant(n=0,pot='teja',band='turk',h=33,N=11):
    """bladplant in een pot: echte gebogen bladen rondom, elk met een nerf"""
    rnd=random.Random(41+n); d=[D(cil((0,0,0),8,12,1,11),pot),D(ring((0,5.4,0),9.4,1),band),D(ring((0,11.6,0),10.6,1.5),pot,vlak=-1),D(cil((0,11,0),9.4,1),'donker',vlak=2,stil=True)]
    def blad(az,L,st,w):
        ca,sa=math.cos(az),math.sin(az)
        def f(p):
            u=p[:,0]*ca+p[:,2]*sa; s=-p[:,0]*sa+p[:,2]*ca; t=np.clip(u/L,0,1); yc=11+st*t-st*.55*t**3.2; b=w*np.sin(np.pi*np.clip(t*.86+.1,0,1))**.7; a=(np.abs(p[:,1]-yc+np.abs(s)*-.25)-.7)*.42; return np.maximum(np.maximum(a,(np.abs(s)-b)*.8),np.maximum(-u-.4,u-L)*.8)
        return f
    def nerf(az):
        ca,sa=math.cos(az),math.sin(az)
        def t(r,m): s=-r['P'][...,0]*sa+r['P'][...,2]*ca; o=np.zeros(m.shape,int); o[m&(np.abs(s)<.55)]=1; return o
        return t
    for i in range(N):
        az=2*math.pi*i/N+rnd.uniform(-.22,.22); hoog=i%2; L=(17 if hoog else 21)*(h/33)*rnd.uniform(.88,1.12); st=(h*1.12 if hoog else h*.72)*rnd.uniform(.86,1.14); d.append(D(blad(az,L,st,3),'blad',nerf(az),dr=(.8,.5,.26,.04),schaduw=0))
    c=beeld(74,104,d,30); c.smal=1; return c                          # een pot is smaller dan zijn blad
@vast
def pot(K='teja',n=0):
    """kruik met een band"""
    d=[D(cil((0,0,0),5.4,2.4,.4),K,vlak=1),D(ell((0,6.4,0),(6.8,6,6.8)),K),D(cil((0,10.4,0),3.4,3.4,.4,4.6),K),D(cil((0,13.5,0),2.9,.6),'roet',vlak=1,stil=True),D(cil((0,5.2,0),6.86,2.2),'oker' if n==0 else 'room',stil=True)]
    return beeld(30,40,d,14)
@vast
def mand(K,n=0):
    """gevlochten mand met bollen wol of vruchten"""
    def vlecht(r,m): P=r['P']; return np.where(m,(np.floor(P[...,1]/3.3)%2).astype(int),0)
    d=[D(cil((0,0,0),8.4,8.6,.6,10.4),'hout',vlecht),D(ring((0,8.8,0),10.2,1.3),'hout'),D(cil((0,7.4,0),8.8,1),'donker',vlak=2,stil=True)]
    for (x,z,r,y),k in zip(((-4.6,-2.6,4.3,7),(4.4,-3.2,4.6,7),(-1,3.6,4.4,7),(5.4,3,3.4,7.4)) if n==0 else ((-4,2.8,4.6,7),(4.6,1.8,4,7),(.6,-3.8,4.5,8),(-6,-3,3.3,7)),K): d.append(bol(x,y,z,r,k)); n and delattr(d[-1],'draad')          # n=1: fruit, dus zonder draden
    return beeld(40,46,d,18)
@vast
def houtkruk(K='warm',n=0):
    d=poten((-5,5),(-3.6,4),8,1.4,'warm')+[D(cil((0,7.6,0),8,2.8,.8),K,groeven('x',4.6,.9))]
    if n: d.append(D(cil((0,10,0),6.8,2,.9),('rood','turk')[n-1]))
    return beeld(30,34,d,13)
def tafel(w,dp,op,K='hout',h=12):
    """houten tafel met spullen erop; op = lijst delen op hoogte h+3"""
    d=[D(doos((0,h+1.2,0),(w/2,1.6,dp/2),.6),K,groeven('z',6.4,.9)),D(doos((0,h-2,0),(w/2-3,1.8,dp/2-2),.2),'warm',vlak=1)]+poten((-w/2+4,w/2-4),(-dp/2+3,dp/2-3),h,1.8,'warm')+op
    return beeld(w+14,54,d,24)
@vast
def wevertafel(): y=14.8; return tafel(54,28,bord(-18,y,2,'oker')+mok(-6,y,3,'turk')+[bol(7,y,4,4.4,'roze'),bol(18,y,6,4.2,'blauw')])
@vast
def boomtafel(): y=14.8; return tafel(42,24,mok(-13,y,3,'turk')+bord(0,y,2,'teja')+fles(13,y,4,'paars',7.6,3.1,'wit',True))
@vast
def huttafel():
    y=14.8; d=bord(-31,y,2,'teja')+mok(-19,y,3,'blauw')+mok(19,y,3,'turk')+bord(31,y,3,'rood')
    d+=[D(cil((0,y,1),6,1.4,.3),'metaal'),D(cil((0,y+1.2,1),7.6,4,1,8.4),'rood'),D(cil((0,y+4.8,1),6.9,.7,.2),'oker',stil=True)]+[D(doos((x,y+1,z),(1.4,1.2,1.4),.4),'bleek') for x,z in ((-11.4,4),(-11,-1),(11,5))]+[D(buis([(1.6,y+5.4,2),(8.4,y+9.4,-1)],[.7,.8]),'donker')]
    return tafel(82,27,d)
def kast(w,h,dp,rijen,vul,K='warm',n=0):
    """open kast: rijen planken, vul(j,x0,y,z) geeft delen; diepte en bovenblad altijd te zien"""
    H=(h-4)/rijen; gat=[doos((0,3+H*j+H/2-.3,dp/2),(w/2-2.4,H/2-1.1,dp-2)) for j in range(rijen)]
    d=[D(B.min_(doos((0,h/2,0),(w/2,h/2,dp/2),.5),*gat),K),D(doos((0,h+.6,0),(w/2+1.4,1.3,dp/2+1.2),.4),K,groeven('z',4.4,.9)),D(doos((0,h/2,-dp/2+1.2),(w/2-2.6,h/2-2,.7)),'donker',vlak=2,stil=True,schaduw=0)]
    for j in range(rijen): d+=vul(j,2+H*j+.9,1.2,H-3)
    return d
@vast
def wolkast():
    """kast met strengen wol; de bollen liggen los en verschillend in de vakken"""
    rnd=random.Random(5); KL=['rood','blad','oker','blauw','paars','roze','turk','teja']
    def vul(j,y,z,H): return [bol(-15+i*10+rnd.uniform(-.7,.7),y,z+rnd.uniform(0,1),4.3+rnd.uniform(-.4,.3),KL[(i*3+j*2)%8]) for i in range(4)]
    d=kast(44,45,11,3,vul)
    return beeld(64,86,d,24)
@vast
def kruidenkast():
    """hoge kast: flessen, potten, boeken en schelpen, geen twee planken gelijk"""
    KL=['blad','roze','oker','turk','paars','teja','blauw','rood']; R=[['b','p','B'],['B','f','b'],['p','B','f']]
    def vul(j,y,z,H):
        o=[]
        for i,s in enumerate(R[j]):
            x=-13.4+i*13.4; k=KL[(i*3+j*5)%8]
            if s=='b': o+=fles(x,y,z,k,11,4.6,'wit',True)
            elif s=='f': o+=[D(doos((x,y+4,z),(3.2,4,2.4),1),k),D(doos((x,y+9.2,z),(1.7,1.6,1.4),.3),'hout')]
            elif s=='p': o+=[D(doos((x,y+3.8,z),(4.2,3.8,2.8),1),k),D(doos((x,y+8.4,z),(4.6,1.2,3.2),.4),'room')]
            else: o+=[D(doos((x-3.4+q*3.4,y+5+(q%2)*.6,z-.4),(1.6,5+(q%2)*.6,2.4),.2),KL[(i+q*3+j)%8]) for q in range(3)]
        return o
    d=kast(46,56,11,3,vul)+[D(ell((-11,62.4,0),(4.6,4,4.6)),'turk'),D(cil((-11,65,0),2.6,2.2,.3),'turk'),D(cil((-11,66.8,0),1.9,.6),'roet',vlak=1,stil=True)]+[D(ell((8,63.5,0),(5,4.4,5)),'teja'),D(cil((8,66,0),2.8,2.4,.3),'teja'),D(cil((8,68,0),2.1,.6),'roet',vlak=2,stil=True)]
    return beeld(66,108,d,26)
# ---- ovens
def vlam(r,P,k,x0,y0,b,h):
    """vuur in lagen in het donkere gat (deel k)"""
    H_,W_=r['id'].shape; ys,xs=np.nonzero(r['id']==k); m=(xs.min()+xs.max())/2; y1=ys.max()
    for q,K in ((1,W['rood'][2]),(.84,W['rood'][1]),(.64,W['teja'][1]),(.44,W['oker'][1]),(.24,W['oker'][0])):
        for x in range(math.ceil(m-b*q),math.floor(m+b*q)+1):
            u=(x-m)/(b*q+.01); t=h*q*(1-abs(u)**1.5)*(.64+.36*abs(math.cos(u*4.7+.5+q)))
            for y in range(round(y1-t),y1+1):
                if 0<=y<H_ and r['id'][y,x]==k: r['img'][y,x,:3]=K
def afkap(c,h):
    """schoorsteen loopt door het plafond: bovenste stuk eraf, met een dichte lijn"""
    o=C(c.w,h); o.a[:]=c.a[c.h-h:]; o.a[0][o.a[0,:,3]>0,:3]=UIT; o.bron='volume'; return o
def holte(r,P,k,van,b,y0,y1,z1):
    """bodem van een vuurmond hoort bij het donkere gat, niet bij het lichte werkblad"""
    m=np.isin(r['id'],van)&(np.abs(P[...,0])<b)&(P[...,1]>y0)&(P[...,1]<y1)&(P[...,2]<z1)&(r['N'][...,1]>.6); r['id'][m]=k; r['img'][m,:3]=W['roet'][3]; r['rand'][m]=False
@vast
def oven(K='teja',blok='bleek',n=0):
    """koepeloven op een stenen blok: ronde koepel, gewelfde mond met rand, vuur, stookplaat, houtvak, schoorsteen"""
    k0=lambda p:B.min_(ell((0,15,-2),(23,23,14)),doos((0,4,0),(40,11,40)))(p)
    mond=B.poort(0,19,17,-4,30,y=16); d=[D(B.min_(k0,mond),K),D(B.min_(B.poort(0,28,22,6,11.4,y=15),mond),'steen' if n else 'bleek'),D(doos((0,24,-3.4),(11,10,.6)),'roet',vlak=3,stil=True,schaduw=0)]
    gat=doos((0,6.4,13),(18,5.2,9)); d+=[D(B.min_(doos((0,7,0),(25,7,13),.8),gat),K,vlak=0),D(doos((0,14.4,.6),(26,1.4,14),.6),blok),D(doos((0,6,5),(17,4.6,.5)),'roet',vlak=2,stil=True,schaduw=0)]
    rnd=random.Random(3+n)
    for i in range(4): x=-12.6+i*8.4+rnd.uniform(-.4,.4); d+=[D(rolz((x,5.2,8.6),3.8,3.4,.3),'donker',vlak=1,schaduw=0),D(rolz((x,5.2,9.2),2.6,3.4,.2),'bleek',vlak=1,schaduw=0,stil=True)]
    d+=[D(cil((0,33,-6),7.4,34,.4),K),D(cil((0,36,-6),9,3,.8),K),D(cil((0,48,-6),7.9,2.4,.3),'oker')]
    return afkap(beeld(72,100,d,26,na=lambda r,P:(holte(r,P,2,(3,4,5),9.4,14,17,11.6),vlam(r,P,2,0,0,6.5,13))),68)
@vast
def ketel():
    """vierkante lemen stookplaats met een boogmond en vuur, daarop een ijzeren ketel vol borrelende soep"""
    mond=B.poort(0,17,15,2,30,y=1); S='metaal'
    d=[D(B.min_(doos((0,9,0),(18,9,13),2.4),mond),'teja'),D(doos((0,9,2.4),(9.4,8,.5)),'roet',vlak=3,stil=True,schaduw=0),D(B.min_(B.poort(0,23,18.6,10,13.8,y=0),mond),'steen'),D(en_onder(ell((0,27,-1),(17,11,14)),30),S),D(cil((0,29,-1),16.4,3.6,1.2,17.4),S),D(cil((0,31.8,-1),14.8,1.2,.2),'blad',vlak=1,stil=True)]
    d+=[D(ell((x,32.8,z),(r,r*.7,r)),'blad',vlak=-1,stil=True) for x,z,r in ((-8,1,2.6),(3,6,2),(-1,-7,1.8),(-5,7,1.4))]+[D(buis([(4,32,-1),(14,47,-6)],[1.4,1.5]),'hout')]+[D(ell((s*17.6,28,1),(1.8,3.4,2.4)),S,vlak=1) for s in (-1,1)]
    d+=[D(doos((0,1.4,0),(20,1.6,15),.5),'steen')]; v=len(d)-1                    # plint: sluit de stookplaats van onderen
    return beeld(58,78,d,26,na=lambda r,P:(holte(r,P,1,(0,2,v),8.4,-1,4,11.5),vlam(r,P,1,0,0,6.4,13)))
def en_onder(f,y): return lambda p:np.maximum(f(p),p[:,1]-y)
# ---- zout
@vast
def kristal(K='roze',seed=1,n=8,h=44,b=26):
    """groep zeskantige kristallen: elk een eigen hoogte, dikte en helling, de groep zelf scheef opgebouwd; facetten krijgen elk een eigen tint"""
    rnd=random.Random(seed); d=[]
    def pr(cx,cz,H,r,kx,kz,dr):
        A=[(math.cos(a+dr),math.sin(a+dr)) for a in (0,math.pi/3,2*math.pi/3)]
        def f(p):
            t=p[:,1]; x=p[:,0]-cx-kx*t; z=p[:,2]-cz-kz*t; q=np.max([np.abs(x*a+z*e) for a,e in A],0); top=(H-t+x*.35)*.62; R=np.minimum(r*(.88+.12*np.clip(t/H*2,0,1)),top); return np.maximum((q-R)*.72,-t)
        return f
    # vaste, scheve opbouw: een hoofdkristal opzij van het midden, een tweede dat er schuin tegenaan staat, de rest waaiert weg
    basis=[(-.22,-.2,1,.25,-.06),(.24,-.3,.74,.21,.2),(-.62,-.1,.6,.18,-.34),(.02,.24,.5,.19,.08),(.62,.02,.46,.17,.44),(-.42,.34,.34,.15,-.3),(.4,.38,.28,.14,.34),(-.84,.22,.22,.11,-.5)][:n]
    for x,z,H,r,k in basis: x=x if seed%2 else -x; k=k if seed%2 else -k; d.append(D(pr(x*b+rnd.uniform(-1,1),z*b*.8,h*H*rnd.uniform(.86,1.08),b*r*rnd.uniform(.92,1.1),k*rnd.uniform(.7,1.1),rnd.uniform(-.04,.1),rnd.uniform(.1,.9)),K,dr=(.74,.5,.33,.16)))
    d.append(D(ell((0,-1,0),(b*1.08,4.4,b*.72)),'zout'))
    for i in range(3): a=rnd.uniform(.2,2.9); d.append(D(ell((math.cos(a)*b*1.02,1,math.sin(a)*b*.7),(2.4,2.6,2)),K))
    def facet(r,P):
        for q in range(len(basis)):
            def f(x,y,z,nm):
                a=math.atan2(nm[0],max(.05,nm[2])); t=0 if a<-.42 else 1 if a<.36 else 2
                if nm[1]>.34: t=max(0,t-1)
                return W[K][t] if t or nm[1]>.34 or a>-.9 else W[K][1]
            verf(r,P,q,f)
            m=(r['id']==q)&~r['rand']; n=r['N']; v=np.where(n[...,1]>.34,3,0)+np.digitize(np.arctan2(n[...,0],np.maximum(.05,n[...,2])),(-.42,.36))      # ribbe tussen twee facetten = lijn
            if m.sum()>130: g=m&(((v!=np.roll(v,1,1))&np.roll(m,1,1))|((v!=np.roll(v,1,0))&np.roll(m,1,0))); r['img'][g,:3]=W[K][3]
    return beeld(round(b*2.6)+26,h+34,d,round(b*.8)+10,1.2,na=facet)
@vast
def nisbed(K='roze'):
    """slaapplaats uitgehakt in een blok zout: het bed ligt op een zoutblok dat op de vloer staat en de nis in loopt"""
    nis=B.poort(0,32,36,-13,30,y=3); d=[D(B.min_(doos((0,23.6,-9),(25,23.6,11),1.6),nis),'zout'),D(B.min_(B.poort(0,39,40.6,0,3.4,y=0),nis),'zoutroze'),D(doos((0,24,-12.6),(15.6,22,.6)),'paars',vlak=2,stil=True,schaduw=0),D(doos((0,12,-10),(14,7,1.4),1),'warm')]
    d+=[D(doos((0,4.4,5),(16.4,4.4,21),1),'zout',groeven('x',11,1)),D(doos((0,9.6,4),(14.6,2.4,19.4),1.2),'wit'),D(doos((0,13.6,-4.6),(10,2.8,4),2.6),'wit',vlak=0),D(doos((0,10.4,11),(15.6,4.2,12),2.8),K,dr=(.86,.62,.34,.1)),D(doos((0,12,1.6),(15.2,2.8,2),1.6),'wit'),D(doos((0,5.4,25.6),(16.8,5.4,1.6),1),'warm')]
    d+=[D(ell((x,y,-12.8),(1.4,1.6,1.2)),'oker',stil=True,schaduw=0) for x,y in ((-8,28),(0,31.4),(8,28))]
    def na(r,P):
        bovenkant(r,P,0,'zout'); verf(r,P,2,lambda x,y,z,n:W['paars'][3] if y>27-abs(x)*.12 or x<-11 else None)
        verf(r,P,0,lambda x,y,z,n:W['zout'][2] if n[2]>.7 and (int(y+100)%12==0 or (int(x+60+(int(y+100)//12)%2*11)%22==0)) else None)
    return beeld(72,96,d,36,na=na)
@vast
def pilaar():
    d=[D(doos((0,3,0),(10.6,3,8.6),.8),'zout'),D(cil((0,6,0),8.4,2.6,.8),'zoutroze'),D(cil((0,8,0),7,39,.2),'zout',groeven('y',15,1.3)),D(cil((0,45.4,0),8.4,2.6,.8),'zoutroze'),D(doos((0,51.6,0),(10.6,3.2,8.6),.8),'zout')]
    return beeld(44,100,d,24,na=lambda r,P:bovenkant(r,P,5,'zout'))
@vast
def zouttafel():
    """tafelblad van een plaat zout op twee ruwe blokken"""
    y=17.6; d=[D(doos((s*24,7,0),(8.4,7,9),1.2),'zout',B.cellen(9,2+s,b=.8)) for s in (-1,1)]+[D(doos((0,15.6,0),(36,2,13),1),'zout',B.cellen(15,7,b=1.1))]
    d+=[D(cil((-20,y,2),5.4,1.2,.4),'blauw'),D(cil((-20,y+1,2),4.2,.4,.1),'wit',stil=True),D(ell((-20.6,y+1.4,2),(2.6,1.7,2)),'roze')]+mok(-5,y,3,'blauw')+fles(17,y,3,'oker',8.6,3.6,'wit',True)
    return beeld(92,66,d,26)
@vast
def zoutberg():
    """hoop los zout met een schep die erin steekt"""
    def h(p): r=np.hypot(p[:,0]*.92,p[:,2]*1.12); return (p[:,1]-(22*np.exp(-(r/12.4)**2)-1.2))*.42
    f=lambda p:np.maximum(h(p),np.maximum(-p[:,1],np.hypot(p[:,0],p[:,2]*1.15)-20)*.7)
    d=[D(f,'zoutroze',dr=(.62,.34,.12,.02)),D(ell((-11,-1,10),(12,6,6.6)),'zoutroze'),D(ell((12,-1,8),(10.6,5,6)),'zoutroze'),D(buis([(7,13,3),(17,30,-6)],[1.5,1.5]),'warm'),D(buis([(13.4,31.6,-6),(21,28.4,-6)],[1.7,1.7]),'hout'),D(draai(doos((6,12.6,4),(4,5,1),.8),(6,12.6,4),'z',-28),'steen')]
    return beeld(66,66,d,28)
@vast
def zoutkruk(K='roze'):
    d=[D(cil((0,0,0),8.4,8,1,7.6),'zout',B.cellen(6,3,b=.8)),D(cil((0,8,0),9,4.2,1.8),K),D(ell((0,12.2,0),(1.2,.6,1.2)),K,vlak=2,stil=True)]
    return beeld(34,42,d,16)
# ---- wol
@vast
def getouw():
    """staand weefgetouw: twee zware stijlen op voeten, bovenboom met rollen garen, kettingdraden, doek met patroon, borstboom en bankje"""
    d=[D(doos((s*29,30,0),(2.6,30,3),.5),'warm') for s in (-1,1)]+[D(doos((s*29,1.8,1),(3,1.8,12),.5),'warm') for s in (-1,1)]
    d+=[D(doos((0,58,0),(33,2.8,4.4),.6),'warm',groeven('z',3.6,.9)),D(rolzx(-26,26,50,2,3.6),'room',groeven('x',5,1)),D(rolzx(-27,27,12,5,4),'rood',groeven('x',9,2.4)),D(doos((0,30,1.4),(24.6,17,.7)),'room',schaduw=0,stil=True)]
    def doek(r,P):
        def f(x,y,z,n):
            if y>38: return W['steen'][1] if int(x+60)%3==0 else W['room'][0] if y<45 else W['room'][1]
            if y>36.4: return W['donker'][1]
            j=y-14; u=abs(x); 
            if j<2 or 19<j<=20.4: return W['oker'][1]
            if j<3.6 or 17.4<j<=19: return W['turk'][1]
            if j>20.4: return W['turk'][2]
            e=abs(((x+24)%16)-8)*.95+abs(j-10.4)*1.1
            return W['room'][0] if e<2 else W['turk'][2] if e<4 else W['oker'][1] if e<6 else W['rood'][1] if e<8.4 else W['rood'][2]
        verf(r,P,7,f)
    c=beeld(84,96,d,26,na=doek); return c
def rolzx(x0,x1,y,z,r): return buis([(x0,y,z),(x1,y,z)],[r,r])
@vast
def kuip(K='blauw'):
    """verfkuip van duigen met banden, verf erin, een doek half over de rand"""
    d=[D(cil((0,0,0),12.4,15,.6,14.2),'hout'),D(cil((0,5,0),13.2,3,.3,13.6),'steen'),D(ring((0,15,0),13.2,1.4),'hout'),D(cil((0,14.4,0),12.4,1,.2),K,vlak=1,stil=True)]
    d+=[D(ell((-4,15.4,1),(4.4,.6,2.4)),K,vlak=-1,stil=True),D(buis([(3,14.6,3),(5,17,9.6),(6,15.6,13.4),(6.4,9.4,14.6)],[3.2,3.6,4,4.4]),'room'),D(cil((6.4,5.4,14.6),4.6,3.4,.8,4.4),K)]
    return beeld(44,48,d,20)
# ---- samba
@vast
def trom(K='rood',A='oker',r=14,h=17):
    """trom: strak vel met rand, gekleurde duigen, touwen in zigzag"""
    d=[D(cil((0,0,0),r-.6,h,.6),K),D(ring((0,1.6,0),r-.4,1.5),A),D(ring((0,h-1.6,0),r-.2,1.6),A),D(cil((0,h-.6,0),r-1.4,1.4,.3),'room')]
    def f(R,P):
        def g(x,y,z,n):
            if abs(n[1])>.6: return None
            a=math.atan2(x,z)*r/6.6; t=(y-3)/(h-6); q=abs((a%2)-1); 
            return W[A][0] if abs(q-t)<.15 and .1<t<.9 else None
        verf(R,P,0,g); verf(R,P,3,lambda x,y,z,n:W['room'][1] if math.hypot(x+1.5,z+1.5)<r*.42 else None)
    return beeld(r*2+14,52,d,22,na=f)
@vast
def luidspreker(n=0):
    """geluidsbox: kast met diepte, twee luidsprekers met ring en bolle kern, voetjes"""
    d=[D(doos((0,25,0),(14,23,9),1),'grijs',dr=(.72,.4,.2,.05)),D(doos((0,25.6,8.8),(12,20.6,.8),.6),'grijs',vlak=1)]+poten((-11,11),(-6,6),2.4,2,'steen')
    for y,r in ((37,5.6),(17.4,9.4)): d+=[D(rolz((0,y,9),r,1.4,.5),'steen'),D(rolz((0,y,9.4),r-1.7,1.4,.2),'roet',vlak=1,stil=True),D(ell((0,y,10),(r*.45,r*.45,1.6)),'roze')]
    return beeld(48,72,d,24,na=lambda r,P:bovenkant(r,P,0,'grijs'))
@vast
def kaptafel():
    """kaptafel: spiegel in een lijst met lampjes, blad met flesjes, poederdoos en kwast, twee laden met knop, vier poten"""
    d=[D(B.min_(doos((0,40,-8),(20,19,2.2),1.6),doos((0,40,-5),(14.6,13.6,3))),'roze'),D(doos((0,40,-7.4),(15,14,.8)),'blauw',stil=True,schaduw=0)]
    d+=[D(ell((x,y,-5.6),(1.7,1.8,1.4)),'oker',vlak=-1,schaduw=0) for x,y in [(-17.4,y) for y in (30,40,50)]+[(17.4,y) for y in (30,40,50)]+[(x,56.4) for x in (-10,0,10)]]
    d+=[D(doos((0,17,0),(22.6,1.6,11),.7),'room'),D(doos((0,11.4,0),(21,4.4,9.6),.4),'roze'),]+[D(doos((s*10.4,11.6,9.8),(8.6,2.8,.8),.3),'roze',vlak=-1) for s in (-1,1)]+[D(ell((s*10.4,11.6,11.2),(1.3,1.2,1)),'oker',stil=True) for s in (-1,1)]+poten((-19,19),(-7.6,7.6),7.4,1.6,'roze')
    d+=fles(-17,18.4,-1,'rood',8,2.2,'oker')+fles(-11,18.4,1,'turk',10,2,'wit')+fles(-5.6,18.4,-1.6,'paars',7.6,2.8,'oker',True)+[D(cil((10,18.4,1),5,3.6,.6),'turk'),D(cil((10,21.8,1),5.2,1.3,.5),'roze'),D(ell((10,23.4,1),(1.2,1.2,1.2)),'oker')]
    def sp(r,P): verf(r,P,1,lambda x,y,z,n:W['blauw'][0] if (x+y*1.0+60)%21<6 or (x+y+60)%21 in range(8,10) else W['blauw'][1])
    return beeld(62,96,d,26,na=sp)
@vast
def poefje(K='roze'):
    d=poten((-5.4,5.4),(-3.6,4.4),7,1.4,'oker')+[D(cil((0,6.6,0),8.6,5.4,2.4),K),D(ell((0,12,0),(1.2,.6,1.2)),K,vlak=2,stil=True)]
    return beeld(34,42,d,15)
def zonnekop(x,y,z,s=1.,kl=True):
    """Sunflora recht van voren: twee kransen bloembladen, rond gezicht"""
    d=[]
    for q,(n,R,l,b,dz,f) in enumerate(((10,11.6,6.2,3.9,-1.6,.5),(10,9.8,5.4,3.7,0,0))):
        for i in range(n):
            a=(i+f)*2*math.pi/n; cx,cy=x+math.sin(a)*R*s,y+math.cos(a)*R*s; e=ell((cx,cy,z+dz*s),(b*s,l*s,1.8*s)); d.append(D(draai(e,(cx,cy,z+dz*s),'z',-math.degrees(a)),'zongeel',vlak=1-q,schaduw=0))
    d.append(D(ell((x,y,z+1.4*s),(8.8*s,8.8*s,3.6*s)),'zonkop',schaduw=0,dr=(.5,.3,.15,.05))); return d
W['zongeel']=hx('fff068 f8d020 d8a018 a06c18'); W['zonkop']=hx('fff8b0 f8e888 e0c860 a88838')
GEZICHT=("...................","...................","...................","....b.........b....","...b.b.......b.b...","..b...b.....b...b..","...................","...................","....mmmmmmmmmmm....","....mrrrrrrrrrm....",".....mrrrrrrrm.....","......mmrrrmm......","........mmm........")
def gezicht(c,X,Y,rijen=GEZICHT):
    K=dict(b=UIT,m=hx('843828')[0],r=hx('e05038')[0]); w=len(rijen[0])
    for j,rij in enumerate(rijen):
        for i,q in enumerate(rij):
            if q in K: c.p(X-w//2+i,Y-len(rijen)//2+j,K[q])
@vast
def praalwagen():
    """praalwagen: Sunflora van voren op een sokkel, daarachter een waaier van elf struisveren (schacht, baarden, gekrulde top, oog)"""
    d=[D(doos((0,13,0),(40,6,11),1),'oker',groeven('x',13.2,1.4)),D(doos((0,19.6,0),(41.4,1.4,12.4),.5),'rood'),D(doos((0,7.6,11),(39,2.4,1.2),.3),'turk')]
    for x in (-20,20): d+=[D(rolz((x,6,11.4),6,2,.6),'rood'),D(rolz((x,6,12.4),3.6,2,.4),'oker'),D(rolz((x,6,13.4),1.4,1.6,.3),'roet',vlak=2)]
    d+=[D(cil((0,21,3),9,3,.8),'oker'),D(cil((0,24,3),3,7,.4),'blad')]
    K=['roze','turk','rood']; N=11; ax=(0,21,-5)
    def veer(a,L,z0):
        s,k=math.sin(a),math.cos(a)
        def f(p):
            x,y=p[:,0]-ax[0],(p[:,1]-ax[1]); u=x*s+y*k; v=x*k-y*s; t=np.clip(u/L,0,1); b=(1.6+5.6*t**1.15)*np.where(t>.8,np.sqrt(np.clip(1-((t-.8)/.215)**2,0,1)),1); return np.maximum((np.abs(v)-b)*.75,np.maximum(np.maximum(-u,u-L)*.8,np.abs(p[:,2]-z0-t*-2)-1.2))
        return f
    n0=len(d)
    for i in range(N):
        a=math.radians(-80+160*i/(N-1)); L=(38,42)[i%2]; z0=-8-(i%2)*2.2; d.append(D(veer(a,L,z0),K[min(i,N-1-i)%3],schaduw=0,dr=(.5,.3,.12,.02)))
    d+=zonnekop(0,38.6,6,.94)
    def baard(r,P):
        for i in range(N):
            a=math.radians(-80+160*i/(N-1)); L=(38,42)[i%2]; s,k=math.sin(a),math.cos(a); R=W[K[min(i,N-1-i)%3]]
            def f(x,y,z,n):
                X,Y=x-ax[0],y-ax[1]; u=X*s+Y*k; v=X*k-Y*s; o=math.hypot(v,(u-L+8.6))
                if o<1.7: return W['nacht'][3]
                if o<3.6: return W['turk'][1] if K[min(i,N-1-i)%3]!='turk' else W['roze'][1]
                return R[1] if v>0 else R[0]
            verf(r,P,n0+i,f)
    def na(r,P): baard(r,P); bovenkant(r,P,1,'rood',3)
    c=beeld(136,120,d,28,na=na); X,Y=c.plek(0,38.6,10.6); gezicht(c,X,Y); return c
@vast
def vaandel():
    """vaandel aan een standaard, met het hoofd van Sunflora"""
    d=[D(cil((0,0,0),9,2,.8),'warm'),D(cil((0,1.8,0),3,1.6,.4),'oker'),D(buis([(0,2,0),(0,53,0)],[1.5,1.5]),'warm'),D(buis([(-14,50,1),(14,50,1)],[1.5,1.5]),'oker')]+[D(ell((x,y,1),(2,2.2,2)),'oker') for x,y in ((-15,50),(15,50),(0,54))]
    def doek(p): x=p[:,0]; y0=25+np.abs(x)*.42; return np.maximum(np.maximum(np.abs(x)-12.6,np.maximum(y0-p[:,1],p[:,1]-49))*.7,(np.abs(p[:,2]-3-1.1*np.sin(x*.55))-.8)*.7)
    def rand(p): x=p[:,0]; y0=25+np.abs(x)*.42; return np.maximum(np.maximum(np.abs(x)-12.8,np.maximum(y0-3.4-p[:,1],p[:,1]-y0))*.7,(np.abs(p[:,2]-3-1.1*np.sin(x*.55))-1.1)*.7)
    d+=[D(doek,'turk'),D(rand,'oker')]+zonnekop(0,37.6,5.4,.54)
    c=beeld(48,86,d,20); X,Y=c.plek(0,37.6,7.4); gezicht(c,X,Y+1,(".b.....b.","b.b...b.b",".........","..mmmmm..","..mrrrm..","...mmm...")); return c
# ---- berghut
@vast
def houtstapel():
    """gekloofd hout tussen twee palen: elke laag ligt een stukje verder naar achteren, dus je ziet de bast van boven; dikte, lengte en jaarringen verschillen"""
    rnd=random.Random(11); d=[D(doos((0,1.2,0),(24,1.2,13),.4),'warm')]+[D(doos((s*22.6,16.5,z),(1.6,16.5,1.6),.3),'warm') for s in (-1,1) for z in (-10,)]+[D(doos((s*22.6,7,11),(1.6,7,1.6),.3),'warm') for s in (-1,1)]
    y=2.4
    for j in range(4):                                                          # elke laag vult het rek precies, met wisselende diktes
        n=(4,5,4,5)[j]; R=[rnd.choice((3,3.8,4.6,5.4)) for _ in range(n)]; f=41.4/(2*sum(R)); x=-20.7
        for r in R:
            r*=f; l=rnd.uniform(-1,1); cx=x+r; q=min(r,5.6); z1=12-j*1.9+l; hl=(z1+6)/2; za=z1-hl; cy=y+4.2+rnd.uniform(-.7,.7); d+=[D(rolz((cx,cy,za),q+.25,hl,.5),'donker',groeven('x',2.6,.7)),D(rolz((cx,cy,za+.5),q-.5,hl,.3),'bleek',schaduw=0)]; d[-1].ringen=(cx,cy,q-.5,rnd.uniform(-.6,.6)); x+=2*r
        y+=8
    def jaar(r_,P):
        for k,q in enumerate(d):
            if hasattr(q,'ringen'):
                cx,cy,r,e=q.ringen; ys,xs=np.nonzero(r_['id']==k)
                if not len(ys): continue
                verf(r_,P,k,lambda x,y,z,n:(W['bleek'][2] if n[2]>.5 and r>3.6 and math.hypot(x-cx,(y-cy)*1.2)<r*.32 else W['bleek'][1] if n[2]>.5 else None))
    return beeld(64,80,d,28,na=jaar)
def ski_(x0,x1,z,kl,hel,L=62):
    """lange smalle ski met taille: ronde, bredere punt die naar voren krult, streep, kleine binding halverwege"""
    k=lambda f:draai(draai(f,(x0,0,z),'x',-hel),(x0,0,z),'z',-(x1-x0))
    zc=lambda t:np.where(t>.84,((t-.84)*L)**2*.035,0)
    def plank(b0,dik,uit=0):
        def f(p):
            t=np.clip(p[:,1]/L,0,1); b=np.where(t>.86,(b0+.7)*np.clip(1-((t-.86)/.14)**2,0,1)**.75,b0-.1+np.clip((t-.7)/.16,0,1)*.8); return np.maximum(np.maximum(np.abs(p[:,0]-x0)-b,np.abs(p[:,2]-z-uit-zc(t))-dik),np.maximum(-p[:,1],p[:,1]-L))*.7
        return f
    return [D(k(plank(2.4,.8)),kl),D(k(doos((x0,L*.76,z+.7),(2,1.1,.6),.1)),'room',stil=True),D(k(doos((x0,25,z+1.4),(1.7,2.6,1.2),.4)),'roet'),D(k(doos((x0,29.6,z+1.4),(1.5,.9,1.1),.3)),'metaal')]
def stok(x0,x1,z,kl):
    k=lambda y:(x0,y+7,z+3-6*y/44); return [D(buis([k(0),k(34)],[1,1]),'metaal'),D(buis([k(32),k(39)],[1.7,1.8]),kl),D(cil(k(3),3,1.2,.3),'metaal')]
@vast
def skis():
    """twee paar ski's met een stok ernaast: onderkant in een lage bak, punten tegen een lat aan de achterkant"""
    d=[D(doos((s*25,20,-10),(1.8,20,1.8),.4),'warm') for s in (-1,1)]+[D(doos((0,37,-9.6),(27.4,2.4,1.8),.5),'hout'),D(doos((0,3,0),(27,3,8.4),.6),'warm'),D(doos((0,6,0),(24.6,.5,6.4)),'donker',vlak=2,stil=True)]
    for x,kl in ((-19,'rood'),(5.6,'blauw')): d+=ski_(x-.5,x-.5,1,kl,8)+ski_(x+7.5,x+7.5,1,kl,8)
    d+=stok(-5.4,-4.6,2,'rood')+stok(19,19.8,2,'blauw')
    return beeld(76,116,d,26)
# ---- Center
def dun(r,P,k,K): verf(r,P,k,K)
def _scherm(r,k):
    """opslagbox op het scherm: titelbalk en acht vakken met een effen blokje; volgt de vorm van deel k"""
    I=r['img']; m=(r['id']==k)&~r['rand']; ys,xs=np.nonzero(m); x0,y0,x1,y1=xs.min(),ys.min(),xs.max(),ys.max(); N=W['nacht']; I[m,:3]=N[3]
    def b(a,b_,c,e,K):
        q=np.zeros_like(m); q[b_:e+1,a:c+1]=True; I[q&m,:3]=K
    b(x0,y0,x1,y0+2,W['cyaan'][2]); b(x0+2,y0+1,x0+9,y0+1,W['cyaan'][0]); mx=(x0+x1+1)//2; n=4 if x1-x0>29 else 3
    for j,rij in enumerate((('rood','oker','blad','turk'),('paars','cyaan','rood','oker'))):
        for i in range(n): K=rij[i]; x=mx-(n*7)//2+i*7; y=y0+5+j*7; b(x,y,x+5,y+5,N[1]); b(x+1,y+1,x+4,y+4,W[K][1])
@vast
def pc():
    """de pc: rond bureau met cyaan band, dik beeldscherm op een voet, schuin toetsenbord ervoor; ronde vormen zodat je de diepte ziet"""
    def rond(y0,y1,a,b,zv,o=0):                                                     # halfrond blad: achter recht, voor een boog
        def g(p): x,y,z=p[:,0],p[:,1],p[:,2]; q=(np.sqrt((x/(a+o))**2+(np.maximum(z-zv,0)/(b+o))**2)-1)*min(a,b); return np.maximum(np.maximum(q,-11-o-z),np.maximum(y0-y,y-y1))*.8
        return g
    d=[D(rond(0,15,25,15,-3,-3),'nacht'),D(rond(4,6.6,25,15,-3,-2.7),'cyaan',stil=True),D(rond(15,18,25,15,-3,1),'cwit')]
    d+=[D(cil((0,17.6,-3),8,1.8,.6),'cwit',vlak=1),D(cil((0,19,-4),3.4,6,.3),'cwit',vlak=2)]
    kast=B.samen(doos((0,36,-2.6),(19.6,12.6,3),2),doos((0,35,-9),(13,8.6,5),2.4),k=2)
    d+=[D(kast,'cwit'),D(doos((0,35.6,.4),(16.4,9.6,.9),1.2),'nacht',vlak=3,stil=True)]
    d+=[D(draai(doos((-1.6,20,7),(11.6,1.5,4),.8),(-1.6,20,7),'x',14),'cwit'),D(ell((14.6,19.4,5.6),(2.5,1.8,3)),'rood')]
    def f(r,P):
        bovenkant(r,P,2,'cwit'); _scherm(r,6)
        m=(r['id']==7)&~r['rand']; ys,xs=np.nonzero(m); x0,x1,y0=xs.min(),xs.max(),ys.min()
        for y in (y0+1,y0+3): q=np.zeros_like(m); q[y,x0+2:x1-1]=True; r['img'][q&m,:3]=W['cwit'][3]
    return beeld(66,84,d,28,na=f)
@vast
def pc_b():
    """de pc als staande zuil, zoals de pc in de Pokemon Centers van Hoenn: rond onderstel, schuin bedieningspaneel, bolle kop met scherm"""
    d=[D(cil((0,0,0),17,3,.8),'nacht'),D(cil((0,2.6,0),12.6,16,.6,14.4),'cwit'),D(cil((0,8,0),13.5,2.4),'cyaan',stil=True)]
    d+=[D(cil((0,18,0),18,3.6,1.2),'cwit'),D(draai(doos((0,23,8),(12,1.6,5),.8),(0,23,8),'x',18),'nacht',vlak=1)]
    d+=[D(cil((0,21,-5),6,5,.4),'cwit',vlak=2),D(B.samen(doos((0,37,-3),(18,12.6,3.4),2.4),doos((0,36,-10),(12,8.6,5),2.4),k=2),'cwit'),D(doos((0,36.4,.4),(15,9.4,.9),1.4),'nacht',vlak=3,stil=True)]
    def f(r,P):
        _scherm(r,7); m=(r['id']==4)&~r['rand']; ys,xs=np.nonzero(m); x0,x1,y0=xs.min(),xs.max(),ys.min()
        for y in (y0+1,y0+3): q=np.zeros_like(m); q[y,x0+2:x1-1]=True; r['img'][q&m,:3]=W['cwit'][1]
    return beeld(60,84,d,26,na=f)
@vast
def automaat():
    """drankautomaat: kast met diepte, twee planken met elk drie grote effen blikjes, muntpaneel, uitgifteklep"""
    d=[D(B.min_(doos((0,24,0),(14,24,9),1.2),doos((-3,29,9),(8.6,12,5)),doos((-3,8,10),(8,3.4,2.4))),'rood'),D(doos((-3,29,3.6),(8.8,12,.5)),'nacht',vlak=1,stil=True,schaduw=0),D(doos((0,45,9.2),(12,2.2,.8),.4),'cwit'),D(doos((9.4,30,9.2),(2.6,8,.8),.4),'cwit',vlak=1),D(doos((-3,8,7.7),(8,3.4,.4)),'roet',vlak=2,stil=True,schaduw=0)]
    def f(r,P):
        bovenkant(r,P,0,'rood'); I=r['img']; m=(r['id']==1); ys,xs=np.nonzero(m); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); N=W['nacht']
        def b(a,b_,c,e,K): I[b_:e+1,a:c+1,:3]=K
        b(x0,y0,x1,y1,N[3]); b(x0,y0,x1,y0,UIT); b(x0,y0,x0,y1,UIT); h=(y1-y0)//2
        for j,rij in enumerate((('cyaan','oker','blad'),('oker','blad','cyaan'))):
            v=y0+h*(j+1)-1+j; b(x0+1,v,x1,v+1,W['cwit'][1])                              # plank
            for i,K in enumerate(rij): x=x0+2+i*5; b(x,v-8,x+3,v-1,W[K][1]); b(x,v-8,x+3,v-8,W['cwit'][2]); b(x,v-7,x,v-1,W[K][0])
        ys,xs=np.nonzero((r['id']==3)&~r['rand']); x,y=xs.min(),ys.min(); b(x+1,y+2,xs.max()-1,y+5,W['cyaan'][1]); b(x+1,y+9,xs.max()-1,y+10,N[3])
    return beeld(48,80,d,24,na=f)
@vast
def poef(K='rood',n=0):
    """poef: bol kussen met naden naar een knoop, bies, plint"""
    def naad(q,m): a=np.degrees(np.arctan2(q['P'][...,0],q['P'][...,2])); return np.where(m&(np.abs((a+30)%60-30)<4),3,0)
    def zit(q,m):                                                              # schaduwkant rechtsonder
        x,z=q['P'][...,0],q['P'][...,2]; r=np.hypot(x,z); o=np.where(m&(np.hypot(x+3,z+3)>10),1,0); return o
    d=[D(cil((0,1.4,0),11.2,8.4,2.4),K,naad,vlak=1,dr=(.8,.4,.2,.02)),D(cil((0,8.8,0),10.8,3,2.6),K,zit,dr=(.5,.3,.1,.02)),D(cil((0,0,0),10,2.4,.4),K,vlak=2),D(cil((0,11.6,0),2.9,.7,.2),K,vlak=3,stil=True),D(cil((-.4,12.2,-.4),1.7,.5,.1),K,vlak=1,stil=True,schaduw=0)]
    return beeld(38,42,d,17)
@vast
def bank(w=62,K='turk'):
    """bank voor drie: ronde armleuningen, drie dikke zitkussens, drie losse rugkussens, pootjes"""
    b=w/2; d=poten((-b+4,b-4),(-7,9),3,1.6,'nacht')+[D(doos((0,6.4,0),(b-3,3.6,11),1),K,vlak=1),D(doos((0,14,-9),(b-3,11,3.4),2.6),K)]
    n=3; q=(w-15)/n
    for i in range(n): x=-b+7.5+q*(i+.5); d+=[D(doos((x,11.4,2.2),(q/2-.1,2.8,9),2),K,vlak=0),D(draai(doos((x,18.4,-4),(q/2-.4,6.4,2.8),2.4),(x,12,-4),'x',-10),K)]
    for s in (-1,1): d+=[D(B.samen(doos((s*(b-3.6),8.6,1),(3.4,6,10.6),1),buis([(s*(b-3.6),14.6,-8),(s*(b-3.6),14.6,10)],[4,4]),k=1.5),K)]
    return beeld(w+14,62,d,26)
# keuze voor de bank (30 dec, Jordi: "de bank is nog steeds niet mooi, de rest wel nu"): lage rug en lichte zitting, zoals de banken van Emerald
def bank_arm(s,b,K,hoog=13,dik=4.4,z0=-9,z1=11):
    x=s*(b-dik); return [D(B.samen(doos((x,hoog/2+1,1),(dik-.8,hoog/2,(z1-z0)/2),1),buis([(x,hoog,z0),(x,hoog,z1)],[dik,dik]),k=1.2),K,dr=(.9,.4,.2,.02))]
def bank_rug(b,K,h=23,n=1):
    if n==1: return [D(doos((0,h/2+3,-9.5),(b-5,h/2,3.6),3),K,vlak=0)]
    q=(b-6)*2/n; return [D(doos((-b+6+q*(i+.5),h/2+3,-9.5),(q/2-.1,h/2,3.6),3),K) for i in range(n)]
def bank_onder(b,K): return poten((-b+4,b-4),(-7,9),3,1.6,'donker')+[D(doos((0,5.4,0),(b-4,3,10.6),1),K,vlak=1)]
def bank_zit(b,K,n,dik=4.6,dr=(.66,.4,.2,.02),vl=0):
    q=(b-8.4)*2/n; return [D(doos((-b+8.4+q*(i+.5)+(.3 if n==3 else 0),11.6,2.4),(q/2-.1,dik*.72,9.6),2.4),K,dr=dr,vlak=vl) for i in range(n)]
@vast
def bank_a(w=62,K='turk'):
    """lage rug uit een stuk, twee lichte zitkussens"""
    b=w/2; return beeld(w+14,62,bank_onder(b,K)+bank_rug(b,K,17)+bank_zit(b,K,2)+bank_arm(-1,b,K)+bank_arm(1,b,K),26)
@vast
def bank_b(w=62,K='turk'):
    """als A, met cremekleurige zitting en twee sierkussens"""
    b=w/2; d=bank_onder(b,K)+bank_rug(b,K,17)+bank_zit(b,'room',2)+bank_arm(-1,b,K)+bank_arm(1,b,K)
    for x,k,h in ((-14.6,'rood',10),(14.6,'oker',-10)): d.append(D(draai(doos((x,19,-2.6),(5.4,5,2.2),2.2),(x,19,-2.6),'z',h),k))
    return beeld(w+14,62,d,26)
@vast
def bank_c(w=62,K='rood'):
    """rood met wit onderstel, drie zitkussens"""
    b=w/2; d=poten((-b+4,b-4),(-7,9),3,1.6,'nacht')+[D(doos((0,5.2,0),(b-4,2.8,10.6),1),'cwit',vlak=1)]+bank_rug(b,K,16)+bank_zit(b,K,3)+bank_arm(-1,b,'cwit',12,3.6)+bank_arm(1,b,'cwit',12,3.6)
    return beeld(w+14,62,d,26)
@vast
def bank_d(w=62,K='turk'):
    """ronde loungebank: de rug loopt met een boog door in de armleuningen"""
    b=w/2; boog=[(-b+5,11,11),(-b+5,14,-1),(-b+9,16,-8),(-b+17,17,-10),(b-17,17,-10),(b-9,16,-8),(b-5,14,-1),(b-5,11,11)]
    d=poten((-b+6,b-6),(-6,9),3,1.6,'donker')+[D(doos((0,6,0),(b-3,3.4,11),3),K,vlak=1),D(buis(boog,[5]*8),K)]+bank_zit(b+1,K,2)
    return beeld(w+14,62,d,26)
@vast
def boekenrek():
    """boekenrek zoals in de Centers van Hoenn, wit met boeken in twee rijen"""
    rnd=random.Random(8); KL=['turk','oker','paars','blad','rood','blauw','roze']
    def vul(j,y,z,H):
        o=[]; x=-14.6
        while x<13.6:
            b=rnd.choice((1.5,2,2)); h=rnd.choice((4.8,5.6))
            o.append(D(doos((x+b,y+h,z),(b,h,2.6),.2),KL[rnd.randrange(7)],schaduw=0)); x+=2*b+.2
        return o
    return beeld(52,72,kast(35,32,12,2,vul,'cwit'),24)
def sokkel(r,h,extra=None): return [D(cil((0,0,0),r-3,3,.6),'cwit',vlak=1),D(cil((0,2.4,0),r,h-2.4,1.8),'cwit'),D(cil((0,h*.36,0),r+.15,1.7),'cyaan',stil=True),D(cil((0,h-.7,0),r-4,1.1,.3),'nacht',vlak=2,stil=True)]
def ringlicht(r,P,k,R,b=1.6,c=None): verf(r,P,k,lambda x,y,z,n:W['cyaan'][1] if abs(math.hypot(x,z)-R)<b/2 else W['cyaan'][0] if c and math.hypot(x,z)<c else None)
LAND=((.2,.5,.55,.5),(-.9,.1,.5,.62),(1.5,-.35,.5,.4),(2.6,.55,.6,.4),(-2.2,-.45,.55,.42),(.55,-.5,.35,.4),(-1.2,.95,.7,.3))
@vast
def wereldbol():
    """projector met een wereldbol in een beugel: ronde bol, twee rustige landen, lage voet"""
    k=1.12; y0=22/(.7071*k); R=15; q=R+.9; u=.7071      # beugel ligt in het beeldvlak om de bol heen en de voet staat eronder: niets hapt een stuk uit de cirkel
    d=sokkel(24,9)+[D(ell((0,y0,0),(R,R/k,R)),'cyaan'),D(buis([(math.cos(a)*q,y0+(math.sin(a)*q*u-3)/k,-math.sin(a)*q*u-3) for a in [math.radians(v) for v in range(72,-91,-6)]],[2.3]*28),'steen'),D(cil((0,8.6,1),7,2.4,.6),'steen',vlak=1)]
    LANDEN=[[(-9,-8),(-6,-11),(-1,-11),(0,-8),(-4,-6),(-5,-4),(-9,-5)],[(-6,-2),(-2,-2),(1,1),(0,4),(-3,6),(-4,10),(-6,8),(-7,3)],[(5,-9),(9,-7),(12,-3),(11,1),(9,5),(7,5),(6,0),(4,-2),(3,-6)]]
    def f(r,P):
        ringlicht(r,P,3,17.4,2)
        m=(r['id']==4); ys,xs=np.nonzero(m); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2 ; L_=Image.new('1',(r['W'],r['H'])); t=ImageDraw.Draw(L_)
        for p in LANDEN: t.polygon([(cx+a,cy+b) for a,b in p],fill=1)
        L_=np.array(L_)
        for y,x in zip(*np.nonzero(m&~r['rand'])):
            u=math.hypot(x-cx+3.6,y-cy+3.6); t_=0 if u<5.4 else 1 if u<14.4 else 2; r['img'][y,x,:3]=W['blad'][t_] if L_[y,x] else W['cyaan'][t_+1 if t_ else 1]
    return beeld(66,86,d,28,k,na=f)
@vast
def projector():
    """projector met het gevecht tussen twee Pokemon (goedgekeurd: "De blauwe pokemon in dat cyber ding dan wel weer tof")"""
    def f(r,P): ringlicht(r,P,3,21,2,9)
    b=beeld(74,60,sokkel(29,9),28,na=f); c=C(b.w,b.h+22); c.at(b,0,22); c.bron='volume'; pl=b.plek; c.plek=lambda x,y,z:(pl(x,y,z)[0],pl(x,y,z)[1]+22); X,Y=c.plek(0,9,0); m=X
    for s,x0,sp in ((-1,m-29,'zapacha'),(1,m-2,'palpaca')):                      # plek zoals in ronde 5, die Jordi goed vond
        q=Image.open(echt.REPO+f'graphics/pokemon/{sp}/icon.png'); a=np.array(q)[:32]; pal=np.array(q.getpalette()).reshape(-1,3); l=pal@np.array([.3,.59,.11]); a=a[:,::-1] if s<0 else a
        for y,x in zip(*np.nonzero(a)): v=l[a[y,x]]; c.p(x0+x,Y-32+y,W['cyaan'][1] if v>170 else W['cyaan'][2] if v>90 else W['cyaan'][3])
    return c
@vast
def heler(aan=0):
    """genezingsmachine zoals in Emerald: leeg blad met zes vakken; de ballen komen er pas bij het genezen een voor een op (aan = hoeveel)"""
    d=[D(cil((0,0,0),31,3,.6),'cwit',vlak=1),D(cil((0,2.4,0),33,6,1.8),'cwit'),D(cil((0,3.4,0),33.15,1.8),'cyaan',stil=True),D(cil((0,7.8,0),27,1,.3),'nacht',vlak=1,stil=True),D(doos((0,10,1),(15,2.6,19),2),'cwit')]
    for s in (-1,1): d+=[D(cil((s*27,7,-4),5,3,.6),'cwit'),D(cil((s*27,9,-4),3.7,31,.3),'cwit')]+[D(cil((s*27,h_,-4),3.9,2.6),'cyaan',stil=True) for h_ in (17,30)]
    d+=[D(doos((0,44,-4),(33,4.6,6.4),1.6),'cwit'),D(doos((0,44,2.4),(27,2,.6),.3),'cyaan' if aan else 'nacht',vlak=0 if aan else 2)]
    def f(r,P):
        ringlicht(r,P,3,21.5,2); bovenkant(r,P,len(d)-2,'cwit')
        def blad(x,y,z,n):
            if n[1]<.7 or abs(x)>12.6 or abs(z-1)>16.6: return None
            return W['nacht'][2]
        verf(r,P,4,blad)
    c=beeld(84,100,d,34,na=f)
    X,Y=c.plek(0,12.6,1); V6=[(X+a,Y+b) for b in (-8,1,10) for a in (-6,7)]             # twee naast elkaar, drie onder elkaar, in de volgorde van de game (sPokeballCoordOffsets)
    for x,y in V6[aan:]:                                                                  # houder: gelijke ovale kuil met lichtrand
        for j,(p,q) in enumerate(((1,0),(0,0),(0,0),(1,0))): c.r(x-5+p,y-2+j,x+5-p,y-2+j,W['nacht'][3]); c.p(x-5+p,y-2+j,W['cyaan'][2]); c.p(x+5-p,y-2+j,W['cyaan'][2])
        c.r(x-3,y-3,x+3,y-3,W['cyaan'][2]); c.r(x-3,y+2,x+3,y+2,W['cyaan'][2])
    b=spelbal()
    for x,y in V6[:aan]: c.at(b,x-b.w//2+1,y-b.h+5)
    return c
@vast
def balie(w=140):
    """gebogen balie: blad waar je op kijkt met twee schermen en een legplaat, rode voorkant met naden, Poke Ball uit de game"""
    m=w/2; f=lambda x:12-15*(np.abs(x)/m)**2.6
    def vorm(o,y0,y1):
        def g(p):
            x,y,z=p[:,0],p[:,1],p[:,2]; q=f(x)+o; voor=(z-q)*.8; achter=np.where(np.abs(x)<m-17,(q-19-2*o-z)*.8,(-30-o-z)); return np.maximum(np.maximum(voor,achter),np.maximum(np.abs(x)-m-o,np.maximum(y0-y,y-y1)))
        return g
    d=[D(vorm(-1.4,0,3),'nacht',vlak=1),D(vorm(0,2.6,5),'cyaan',vlak=0,stil=True),D(vorm(0,5,16.6),'rood',groeven('x',14,1,licht=False)),D(vorm(1.6,16.4,20),'cwit')]
    def blad(r,P):
        def g(x,y,z,n):
            if n[1]<.7: return None
            q=z-float(f(np.array([x]))[0]); 
            for a,b in ((-44,-22),(22,44)):
                if a<=x<=b and -15<q<-4:
                    if x<a+1 or x>b-1 or q<-14 or q>-5: return W['nacht'][2]
                    if a<0: return W['blad'][0] if abs(q+9.6-2.6*math.sin((x+44)*.75)*(1 if abs(x+33)<6 else .25))<.75 else W['nacht'][3]
                    i,u=divmod(x-a-2,4); return W[('blad','cyaan','oker','rood','turk')[int(i)%5]][1] if u<2.8 and -6.4-q<(3,6,4,7,5)[int(i)%5] and 0<=i<5 else W['nacht'][3]
            if abs(x)<15 and -15<q<-4: return W['cyaan'][2] if abs(x)>14 or q<-14 or q>-5 else W['cyaan'][1]
            return None
        bovenkant(r,P,3,'cwit'); verf(r,P,3,g)
    c=beeld(w+14,74,d,34,na=blad)
    for x in (-60,62): bal_op(c,x,20,-2,True)                                    # twee sierballen op de uiteinden, zoals in Emerald
    return c
ALLE=[f for f in list(globals().values()) if callable(f) and hasattr(f,'__wrapped__')]
if __name__=='__main__':
    nm=sys.argv[2:]; L=[]
    for f in ALLE:
        if nm and f.__name__ not in nm: continue
        try: o=f(('rood','blad','oker','turk')) if f.__name__=='mand' else f(); L.append(o); print(f.__name__,o.w,o.h)
        except Exception as e: print('FOUT',f.__name__,repr(e)[:150])
    v=Image.new('RGB',(540,480),(206,180,140)); x=y=4; h=0
    for c in sorted(L,key=lambda c:-c.h):
        if x+c.w>536: x=4; y+=h+5; h=0
        i=Image.fromarray(c.a); v.paste(i,(x,y),i); x+=c.w+6; h=max(h,c.h)
    v.crop((0,0,540,min(480,y+h+4))).resize((1620,3*min(480,y+h+4)),0).save(sys.argv[1])
