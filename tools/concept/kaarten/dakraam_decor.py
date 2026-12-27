"""Inrichting van Het Dakraam (gym 7) als volume, in de bouw van binnen.py: moestuinbakken, gewassen, de kast met het touw, tekenplaten, klimrek, heg, bel en werkhoek.
Regels: docs/concept/kaarten/gyms/zalen/INRICHTING.md. Vel met alles, 4x vergroot: python3 -B dakraam_decor.py <uit.png>"""
import sys
from binnen import *
VL=hx('fff0c8','f0d8a0','d8b078','a87858','584038'); MUUR=hx('f8c098','d88868','b05c50','7c3c48','401c30'); GR=hx('e0f890','98d850','50a850','287850','183c40'); DG=hx('b8f0a0','58c070','309068','206058','183c40')
WA=hx('d8fff8','88e0e8','40b0d8','2880b8','204878'); AA=HOUT; RD=hx('ffc0a0','f86850','d03040','882040','401c30'); GL=hx('fff8b0','f8d840','e09828','985030','402430'); RZ=hx('ffe0f0','f890c0','d04890','803070','401c30')
WT=hx('ffffff','f0f0e0','c8d0c8','8890a0','404860'); PT=hx('f8b080','d87850','a84c40','703038','381c30'); BL=hx('b0f0ff','58b8f0','3078c8','284888','202850')
VORM=[(RD,'driehoek'),(BL,'rond'),(GL,'ruit'),(RZ,'blok')]; Z=AA[4]
def teken_(c,x,y,p,k=None):
    """het teken van een luik, 7x7"""
    v=VORM[p][1]
    for j in range(7):
        for i in range(7):
            a=abs(i-3)
            if dict(driehoek=a<=(j+1)/2 and j<6,rond=math.hypot(i-3,j-3)<3.2,blok=1<=i<=5 and 1<=j<=5,ruit=a+abs(j-3)<=3)[v]: c.p(x+i,y+j,k or WT[0])
# ---------------------------------------------------------------- bakken en gewassen
def bak(w,n,h=6):
    """opstaande moestuinbak, w cellen breed en n cellen diep: brede rand, aarde erin, planken voorkant, stijlen op de hoeken"""
    b,d=w*16-2,n*16-h-2; v=V(b,d,h)
    def stof(q):
        x,y,z=rij(q.x)-1,rij(q.y)-h-1,rij(q.z); top=q.nz>.6; aarde=top&(x>=3)&(x<b-3)&(y>=3)&(y<d-2)
        t=np.where(aarde,np.where((y==3)|(x==3),2,np.where((x*5+y*3)%16<2,.6,np.where((y%8==1),1.9,1.3))),np.where(top,np.where((y==2)&(x>1)&(x<b-2)|((x==2)|(x==b-3))&(y>1)&(y<d-2),1,0),np.where((x<3)|(x>=b-3),-.6,np.where(z==3,1.2,np.where((x%16==9),.8,0)))))
        return t,[AA,VLA],np.where(aarde,1,0)
    v.doos(0,b,0,d,0,h,AA,stof); return v.af(Z)
VLA=[*AA[1:4],AA[3],AA[4]]                                 # aarde: zelfde tinten als het hout, alleen donkerder
def struik(v,L,R): [v.bol(x,y,z,a,b,c_,R) for x,y,z,a,b,c_ in L]
def gewas(st):
    """één plant, 16x16; onderkant = 8 px boven de onderrand van zijn cel: rijen raken elkaar niet en alles ligt op het raster van 8"""
    c=C(16,16)
    if st=='peper':                                               # peperstruik met rode en gele pepers
        v=V(13,8,13); v.cil(6.5,4,1,1,0,4,AA); struik(v,[(4,4,6,3.8,3,3.6),(9,4,6,3.8,3,3.6),(6.5,4,10,3.8,3,3)],GR); o=v.af(GR[4])
        for x,y,R in ((3,12,RD),(8,14,GL),(11,10,RD),(6,8,GL)): c_=o; c_.r(x,y,x+1,y+2,R[1]); c_.p(x,y,R[0]); c_.p(x+1,y+3,R[2]); c_.p(x,y+3,GR[4]); c_.p(x+2,y+2,GR[4])
    if st=='kool':                                                # kool: ronde krop in een krans van grote bladeren
        o=C(16,15)
        for y in range(15):
            for x in range(16):
                i,j=x-7.5,y-7.5; a=math.atan2(j*1.15,i); e=6.5+.9*math.cos(a*7+1.6); d=math.hypot(i,j*1.12)
                if d<e: 
                    n=abs(math.sin(a*3.5+.8))<.22; o.p(x,y,DG[4] if d>e-1 else GR[0] if n and d>3.6 else DG[1] if j<-1.5 else DG[2] if j<3.4 else DG[3])
                d2=math.hypot(i,(j+1)*1.1)
                if d2<4.1: o.p(x,y,GR[4] if d2>3.4 and j>0 else GR[3] if d2>3.4 else GR[0] if i+j<-3 else GR[1] if i+j<1.2 else GR[2])
        for x,y in ((7,4),(7,5),(8,6),(8,7),(9,8),(5,6),(5,7)): o.p(x,y,GR[0] if y<6 else GR[3])
    if st=='boon':                                                # stokbonen: een rechte zuil van blad om een stok, met hangende peulen
        o=C(14,16); q=random.Random(4); o.r(6,0,8,15,AA[4]); o.r(7,1,7,14,AA[0])
        for x,y,k in ((3,11,3),(10,11,3),(7,12,3),(4,7,3),(9,7,3),(6,4,3)): clump(o,x,y,k,DG if y>9 else [GR[1],DG[1],DG[1],DG[2],DG[4]],q)
        m=o.a[...,3]>0; e=m&~(np.pad(m,1)[:-2,1:-1]&np.pad(m,1)[2:,1:-1]&np.pad(m,1)[1:-1,:-2]&np.pad(m,1)[1:-1,2:]); o.a[e,:3]=DG[4]
        for x,y in ((3,9),(9,8),(6,4)): o.r(x-1,y,x+2,y+5,DG[4]); o.r(x,y,x,y+4,GR[0]); o.r(x+1,y+1,x+1,y+4,GR[1]); o.p(x+1,y+4,GR[2])
    if st=='bloem':                                               # afrikaantjes: drie oranje bollen boven het blad
        v=V(14,8,8); struik(v,[(4,4,4,3.8,3,3.4),(10,4,4,3.8,3,3.4)],DG); q=v.af(DG[4]); o=C(16,16); o.at(q,0,16-q.h); 
        for X,Y in ((4,4),(11,4),(7,9)):
            for a in range(-4,5):
                for b in range(-4,5):
                    d=math.hypot(a,b*1.12)
                    if d<4.3: o.p(X+a,Y+b,GL[4] if d>3.5 else GL[0] if (a+b==-4 and a<0 and b<0 and d<3) else GL[3] if (a*2+b)%5==0 and d>1.2 or b>2 else GL[2] if (a+b)>1 else GL[1])
            o.p(X,Y,RD[1])
    y=np.flatnonzero((o.a[...,3]>0).any(1)); q=C(o.w,y[-1]-y[0]+1); q.a[:]=o.a[y[0]:y[-1]+1]; o=q; assert o.h<=16,(st,o.h)
    c.at(o,(16-o.w+1)//2,16-o.h); return c
# ---------------------------------------------------------------- de puzzel
def merk(p):
    """rond medaillon van mozaïek, vlak in de vloer op de hoeken van de lichtplek: smalle rand en het teken, geen voorkant (de kasten staan, dit ligt)"""
    R=VORM[p][0]; c=C(16,16)
    for y in range(16):
        for x in range(16):
            d=math.hypot(x-7.5,y-7.5)
            if d<7.7: c.p(x,y,VL[3] if d>6.5 else R[2])
    teken_(c,5 if p==2 else 4,4 if p!=0 else 5,p); return c
def touwkast(p):
    """gekleurde kast waar het touw in loopt; het teken op de voorkant zegt welk luik"""
    R=VORM[p][0]; v=V(14,8,13); v.doos(0,14,0,8,0,13,R,lambda q:np.where((q.nz>.6)&((rij(q.x)<4)|(rij(q.x)>11)|(rij(q.y)-14<2)|(rij(q.y)-14>5)),0,np.where(q.nz>.6,.8,0))); v.doos(0,14,0,8.6,0,2,AA); c=v.af(Z)
    y=c.h-13; c.r(3,y,12,y+8,R[3]); c.r(3,y,12,y,R[4]); teken_(c,4,y+1,p); c.r(6,4,9,6,Z); c.r(6,4,9,4,R[3]); return c
def touw_(p,open_,h=48):
    """touw langs de muur, onder de dekbalk: katrol en een steen als gewicht; luik open = steen hoog, dicht = steen in de kast gezakt"""
    c=C(16,h); c.r(6,10,9,h-19,Z); [c.r(7,y,8,y,GL[0] if (y//2)%2 else GL[2]) for y in range(10,h-18)]
    for j in range(8):                                            # katrol
        for i in range(8):
            d=math.hypot(i-3.5,j-3.5)
            if d<4.1: c.p(4+i,6+j,Z if d>3.2 or d<.9 else WT[1] if i+j<6 else WT[3])
    if open_:                                                     # vierkant blok steen met het touw eromheen
        c.r(3,17,12,26,Z); c.r(4,18,11,25,WT[3]); c.r(4,18,11,19,WT[1]); c.r(4,20,9,23,WT[2]); c.r(7,18,8,25,GL[2]); c.r(7,18,8,20,GL[0]);
    return c
def klimrek():
    """ruitvormig latwerk tegen de keermuur waar de rank langs groeit"""
    c=C(16,32); m=[(x,y) for y in range(8,31) for x in range(1,15) if (x+y)%8<2 or (x-y)%8<2]
    for x,y in m: c.p(x+1,y+1,MUUR[4])
    for x,y in m: c.p(x,y,AA[0] if (x-y)%8==0 else AA[1] if (x-y)%8==1 or (x+y)%8==0 else AA[2])
    for y in (7,29): c.r(0,y,15,y+2,AA[4]); c.r(1,y,14,y+1,AA[1]); c.r(1,y,14,y,AA[0])
    return c
def grondgat(w=14,h=8,R=VL):
    """plantgat in de vloer met een rand van steentjes"""
    c=C(w+2,h+3)
    for y in range(h+3):
        for x in range(w+2):
            d=math.hypot((x-(w+1)/2)/((w+2)/2),(y-(h+1)/2)/((h+2)/2))
            if d<1.02: c.p(x,y,R[4] if .70<d<.80 else (R[0] if y<h*.6 else R[2]) if d>=.80 else AA[3] if y<h*.45 else AA[2])
    for x in range(w+2):
        q=[y for y in range(h+3) if c.a[y,x,3]]
        if q: c.p(x,q[-1],R[3]); x%4==1 and c.p(x,q[0],R[3])
    return c
def heg(g):
    """zaaibed (plat, 32x32, je loopt eroverheen): lage lijst met een vlak aarde en losse kiemen; of een bolle heg met rode bloesem"""
    if g==0:
        c=C(32,32); c.r(1,2,30,29,AA[4]); c.r(2,3,29,27,AA[1]); c.r(2,3,29,3,AA[0]); c.r(2,28,29,28,AA[2]); c.r(4,5,27,25,AA[4]); c.r(5,6,27,25,AA[3])
        for x,y in ((8,8),(20,9),(14,15),(25,17),(7,20),(17,22),(24,23)): c.r(x,y,x+1,y,AA[2])
        for x,y in ((9,12),(17,10),(23,13),(12,20),(20,19),(25,23)):          # kiem: steeltje met twee blaadjes
            c.r(x-1,y+2,x+2,y+2,AA[4]); c.r(x,y,x,y+1,GR[2]); c.r(x-2,y-2,x-1,y-1,GR[1]); c.r(x+1,y-2,x+2,y-1,GR[1]); c.p(x-2,y-2,GR[0]); c.p(x+1,y-2,GR[0]); c.p(x,y-1,GR[2])
        return c
    L=([(6,6,4,6,6,6),(16,7,5,7,6,7),(26,6,4,5.5,6,6)] if g==1 else [(7,5,7,6.5,5,7),(17,4,8,7,5,8),(26,5,6,5,5,7),(5.5,12,5,5.5,5,7),(14,12,7,7,5,7.5),(24.5,12,6,6.5,5,7)])
    v=V(32,18 if g==2 else 13,18)
    G5=[GR[0],GR[1],GR[2],DG[2],DG[3]]
    def blad(q):                                                  # bovenvlak licht, de zijkant naar de speler donker, schubben van blad
        x,y,z=rij(q.x),rij(q.y),rij(q.z); t=((x+(z+y)//3%2*2)%4==0)&((z+y)%3!=0)
        return np.where(q.nz>.62,-.3,np.where(q.nz>.30,.7,1.6))+np.where(t,.9,0)
    for x,y,z,a,b,h in L: v.bol(x,y,z,a,b,h,G5,blad)
    o=v.af(DG[4]); y=np.flatnonzero((o.a[...,3]>0).any(1)); x_=np.flatnonzero((o.a[...,3]>0).any(0)); n=y[-1]-y[0]+1; w=x_[-1]-x_[0]+1; c=C(32,n+2); X=(32-w)//2
    for x in range(X+1,31): c.r(x,n-3,x,n+(1 if X+3<x<28 else 0),VL[3])                    # schaduw op de vloer
    q=C(w,n); q.a[:]=o.a[y[0]:y[-1]+1,x_[0]:x_[-1]+1]; c.at(q,X,0)
    for x,y in ([(8,7),(17,12),(25,6)] if g==1 else [(8,7),(19,5),(26,12),(13,17),(22,21),(6,21)]):
        c.r(x-2,y-1,x+2,y+1,DG[4]); c.r(x-1,y-2,x+1,y+2,DG[4]); c.r(x-1,y,x+1,y,RD[1]); c.r(x,y-1,x,y+1,RD[1]); c.p(x-1,y-1,RD[0]); c.p(x+1,y+1,RD[2]); c.p(x+1,y-1,RD[1]); c.p(x-1,y+1,RD[2]); c.p(x,y,GL[1])
    return c
def bel():
    """koperen tuinbel onder een rood dakje op twee palen, 16 breed; hangt altijd in het licht"""
    v=V(14,5,25)
    for x in (0,12): v.doos(x,x+2,1,4,0,19,AA)
    v.zet(zadel_y(8,7.9,26,31,17,25),lambda q:np.where((rij(q.y)%4==0)&(q.nz>.4),.8,0),RD); c=v.af(Z); y=c.h-16
    for i,k in enumerate((1,2,3,3,3,3,3,4,4)):
        for x in range(8-k,8+k): c.p(x,y+i,GL[0] if x==8-k+(k>2) and i<7 else GL[3] if x>=6+k or i==8 else GL[2] if x>8 else GL[1])
    c.r(7,y-3,8,y-1,Z); c.r(4,y+9,11,y+9,Z); c.r(7,y+9,8,y+11,GL[4]); c.p(7,y+10,GL[2]); c.r(5,y+6,10,y+6,GL[3]); return c
def bordje_():
    """houten naambord met dikte"""
    v=V(14,3,11); v.doos(5.5,8.5,1,3,0,5,AA); v.doos(0,14,0,3,4,11,AA,lambda q:np.where(q.ny>.6,-.35,0)); c=v.af(Z); y=5
    [c.r(8,y+j,12,y+j,AA[3]) for j in (1,3)]; [c.p(4+a,y+b,k) for a,b,k in ((0,0,DG[1]),(1,1,DG[1]),(-1,1,DG[1]),(0,1,DG[2]),(0,2,DG[2]),(1,2,DG[3]),(0,3,DG[3]))]; return c
def stronk():
    """holle stronk van één cel breed, met jaarringen op het zaagvlak: de korte weg naar het podium"""
    v=V(14,9,22); v.draai(7,4.5,lambda z:6+1*np.exp(-z/3),0,22,HOUT,lambda q:np.where(q.nz>.6,np.where((np.hypot(q.x-8,(q.y-27.5)*1.55)%2.4)<1,1.2,-.3),np.where((rij(q.x+np.sin(q.z/4)*1.5)%4==0),1,0)),plat=.62); c=v.af(HOUT[4])
    for y in range(c.h-17,c.h-5):
        k=min(4,int((y-(c.h-18))**.5*2)); c.r(8-k-1,y,7+k+1,y,HOUT[4]); c.r(8-k,y,7+k,y,AA[4])
    return c
def rails():
    """twee houten stijlen tegen de keermuur: hier gaat het liftblad langs"""
    c=C(16,32); [(c.r(x+1,8,min(15,x+3),31,MUUR[4]),c.r(x,7,x+2,31,AA[4]),c.r(x+1,8,x+1,31,AA[0])) for x in (0,13)]; return c
def deurbalk():
    """balk boven een doorgang, met een dikke voorkant"""
    v=V(14,6,7); v.doos(0,14,0,6,0,7,AA,nerf); c=v.af(Z); return c
# ---------------------------------------------------------------- werkhoek
def bloempot(K=PT,plant=None):
    v=V(9,6,8); v.draai(4.5,3,lambda z:2.8+z*.16,0,6,K); v.cil(4.5,3,4.3,2.7,5.5,8,K,lambda q:np.where((q.nz>.6)&(np.hypot(q.x-5.5,(q.y-12)*1.5)<2.7),9,0)); c=v.af(Z)
    if plant:
        o=C(12,14); o.at(c,1,14-c.h+0)
        for x,y,k in ((6,6,2),(6,5,2),(6,4,1),(6,3,1),(4,4,1),(3,3,0),(5,5,2),(8,4,1),(9,3,1),(7,5,2),(5,2,0),(7,2,1),(4,3,1),(8,3,2),(6,7,3)): o.p(x,y,plant[k])
        o.outline(DG[4]) if 0 else None; return o
    return c
def gieter():
    v=V(16,8,9); v.cil(6,4,5,3.4,0,8,BL,lambda q:np.where(rij(q.z)==6,.8,np.where((q.nz>.6)&(np.hypot(q.x-7,(q.y-13)*1.5)<3.4),2,0))); v.buis([(10,4,3),(14.5,4,8)],1.1,BL); c=v.af(Z); return c
def pottafel(R=PT,kan=False):
    """werkbank met een lage onderplank: potten, een zaailing en een schep; erachter niets"""
    v=V(30,12,12); 
    for x in (0,27): v.doos(x,x+3,9,12,0,10,AA); v.doos(x,x+3,0,3,0,10,AA)
    v.doos(1,29,1,11,2,4,AA); v.doos(0,30,0,12,9,12,AA,nerf); c=v.af(Z); u=C(c.w,c.h+9); u.at(c,0,9); b=bloempot(R,GR); u.at(b,2,1); kan or u.at(b,19,1)
    kan and u.at(gieter(),14,1); kan or (u.r(15,16,16,18,WT[2]),u.r(15,13,16,15,AA[4]),u.p(15,16,WT[0])); return u
def zaadkast():
    """open kast, twee cellen breed: potten boven, zakjes en manden zaad eronder"""
    c=kast(2,AA,'potten',30); h=c.h; 
    return c
def oogstkrat(R=RD):
    c=krat(AA,(R,GR,R)); return c
def kasrand(ligt):
    """glazen wand van boven gezien: ruiten van twee cellen in witte roeden, met een dikke vensterbank aan de binnenkant. ligt: 32x16, anders 16x32 (linkerwand; rechts gespiegeld)"""
    w,h=(32,16) if ligt else (16,32); c=C(w,h); c.r(0,0,w-1,h-1,DG[3]); 
    for x in range(w):
        for y in range(h):
            q=(x+y)%32
            if q in(9,10,11,12): c.p(x,y,DG[2])
            if q==15: c.p(x,y,DG[2])
    c.r(0,0,w-1,0,WT[4]); c.r(0,0,0,h-1,WT[4]); c.r(1,1,w-1,1,DG[4]); c.r(1,1,1,h-1,DG[4])
    if ligt: c.r(0,0,1,10,WT[2]); c.r(2,1,2,10,DG[4]); c.r(0,0,w-1,1,WT[3]); c.r(0,11,w-1,11,DG[4]); c.r(0,12,w-1,12,WT[1]); c.r(0,13,w-1,13,WT[1]); c.r(0,14,w-1,14,WT[2]); c.r(0,15,w-1,15,WT[4])
    else: c.r(0,0,10,1,WT[2]); c.r(1,2,10,2,DG[4]); c.r(0,0,1,h-1,WT[3]); c.r(11,0,11,h-1,DG[4]); c.r(12,0,12,h-1,WT[1]); c.r(13,0,13,h-1,WT[1]); c.r(14,0,14,h-1,WT[2]); c.r(15,0,15,h-1,WT[4])
    return c
ALLES=dict(bak22=lambda:bak(2,2),bak21=lambda:bak(2,1),bak13=lambda:bak(1,3),**{k:(lambda k=k:gewas(k)) for k in ('peper','kool','boon','bloem')},**{f'merk{p}':(lambda p=p:merk(p)) for p in range(4)},**{f'kast{p}':(lambda p=p:touwkast(p)) for p in range(4)},
    t0=lambda:touw_(0,False),t1=lambda:touw_(0,True),rek=klimrek,gat=grondgat,h0=lambda:heg(0),h1=lambda:heg(1),h2=lambda:heg(2),bel=bel,bord=bordje_,stronk=stronk,balk=deurbalk,tafel=pottafel,tafel2=lambda:pottafel(PT,True),kast=zaadkast,krat=oogstkrat,gieter=gieter,rl=lambda:kasrand(True),rs=lambda:kasrand(False))
if __name__=='__main__':
    im=C(330,210); x=y=4; r=0
    for n,f in ALLES.items():
        o=f()
        if x+o.w>im.w: x=4; y+=r+5; r=0
        im.at(o,x,y); x+=o.w+5; r=max(r,o.h)
    a=im.a; a[a[...,3]==0]=(*VL[1],255); q=Image.fromarray(a).convert('RGB'); q.resize((q.width*4,q.height*4),0).save(sys.argv[1])
