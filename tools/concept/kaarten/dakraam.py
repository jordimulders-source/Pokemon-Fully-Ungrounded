"""Gym 7 (Grass, Switi Moksi City): Het Dakraam. python3 -B tools/concept/kaarten/dakraam.py   -> docs/concept/kaarten/gyms/zalen/dakraam/
Een schemerige kas met terrassen. In het dak zitten luiken, er staat er per zaal steeds één open. In het licht groeit alles: rank = ladder, reuzenblad op het water = brug,
heg = verspert de doorgang, taroblad = lift (sta erop en trek aan het touw ernaast). Gaat het luik dicht, dan krimpt het weer.
De zalen komen uit dakraam_zoek.py; `controle()` bewijst op de echte cellen dat je uit elke stand zowel het podium als de uitgang haalt.
Standen per zaal: 0..3 = luik k open, 4 = alles dicht, 5..8 = luik k open met planten die nog halverwege zijn."""
import sys,os
from collections import deque
from gymzaal import *
import gymzaal
UIT=REPO+'docs/concept/kaarten/gyms/zalen/dakraam/'; DICHT=4; STANDEN=9; ZAAD=10      # ZAAD: verdeling van de potten en spullen; gekozen omdat alles dan precies in het tegelbudget past
Z1=dict(R=2,n=2,luik=[(1,0),(0,0)],gat=['bed','water'],hor={(0,0):'w',(1,0):('blad',0),(0,1):('haag',1),(1,1):'w'},ver={(0,0):('rank',1),(1,0):('rank',1),(2,0):('rank',0)},
        touw={(0,0):[0,1],(1,0):[0],(2,0):[],(0,1):[0],(1,1):[1],(2,1):[1]},start=(0,0),doel=(2,1),stijl='peper')
Z2=dict(R=3,n=3,luik=[(1,0),(1,1),(0,1)],gat=['water','bed'],hor={(0,0):'o',(1,0):('haag',0),(0,1):('blad',2),(1,1):('haag',0),(0,2):'w',(1,2):'o'},
        ver={(0,0):'w',(1,0):('rank',0),(2,0):('rank',0),(0,1):('lift',2,2),(1,1):('rank',2),(2,1):('rank',1)},
        touw={(0,0):[],(1,0):[1,0],(2,0):[2],(0,1):[2,1],(1,1):[1],(2,1):[],(0,2):[1],(1,2):[2],(2,2):[0]},start=(2,0),doel=(0,2),stijl='boon')
Z3=dict(R=3,n=4,luik=[(1,0),(1,1),(0,0),(0,1)],gat=['water','bed'],hor={(0,0):'w',(1,0):('haag',0),(0,1):('blad',3),(1,1):'w',(0,2):'o',(1,2):('haag',1)},
        ver={(0,0):('rank',2),(1,0):('lift',2,0),(2,0):'o',(0,1):'w',(1,1):('rank',1),(2,1):('lift',1,1)},
        touw={(0,0):[2,1],(1,0):[0,1],(2,0):[0,2],(0,1):[0,3],(1,1):[0,2],(2,1):[1,3],(0,2):[1],(1,2):[2,0],(2,2):[3]},start=(0,0),doel=(0,2),stijl='bloem')
ZALEN=[Z1,Z2,Z3]; W=18; HL=12
OY=[0]*4                                                          # bovenste rij per zaal (3 = zaal van de leader)
_y=HL
for _z in (2,1,0): OY[_z]=_y; _y+=3+6*ZALEN[_z]['R']-2
OY[3]=0; H=_y+2
X0=lambda c:1+c*6
TY=lambda z,r:OY[z]+3+(ZALEN[z]['R']-1-r)*6                      # bovenste vloerrij van een terras
def kolom(z,c,r):
    """kolom (0 of 3) waar de rank, trap of lift van vak (c,r) omhoog staat"""
    q=ZALEN[z]; e=q['ver'].get((c,r),'w')
    if e=='w': return None
    if e=='o': return 3 if c==2 else 0
    a,b=q['luik'][e[1]]; assert b==r and a in(c,c-1); return 3 if a==c else 0
# ---- kleuren
VL=hx('fff0c8','f0d8a0','d8b078','a87858','584038'); MUUR=hx('f8c098','d88868','b05c50','7c3c48','401c30'); GR=hx('e0f890','98d850','50a850','287850','183c40'); DG=hx('b8f0a0','58c070','309068','206058','183c40')
WA=hx('d8fff8','88e0e8','40b0d8','2880b8','204878'); AA=hx('c08858','905848','683c40','482838','301828'); RD=hx('ffc0a0','f86850','d03040','882040','401c30'); GL=hx('fff8b0','f8d840','e09828','985030','402430'); RZ=hx('ffe0f0','f890c0','d04890','803070','401c30')
WT=hx('ffffff','f0f0e0','c8d0c8','8890a0','404860'); PT=hx('f8b080','d87850','a84c40','703038','381c30'); BL=hx('b0f0ff','58b8f0','3078c8','284888','202850')
VORM=[(RD,'driehoek'),(BL,'rond'),(GL,'ruit'),(RZ,'blok')]
def donker(a):
    """hetzelfde beeld in de schemer"""
    q=a.astype(float); q[...,0]=q[...,0]*.46+4; q[...,1]=q[...,1]*.58+8; q[...,2]=q[...,2]*.64+34; return np.clip(q,0,255).astype(np.uint8)
# ---- texturen (indextegels)
def vloertex():
    """plavuizen van 16 breed in halfsteens verband, met hier en daar een sleetse plek"""
    t=np.ones((32,32),int); r=random.Random(5)
    for y in range(32):
        for x in range(32):
            j,i=y%16,(x+(8 if (y//16)%2 else 0))%16; t[y,x]=2 if j==15 or i==15 else 0 if j==0 or i==0 else 1
    t[22,20]=t[23,21]=2
    return t
def muurtex():
    """keermuur van gestapelde baksteen (32 hoog) met een houten dekbalk en mos"""
    t=np.ones((32,32),int)
    for y in range(32):
        for x in range(32):
            j=(y-6)%5; i=(x+((y-6)//5%2)*4)%8; t[y,x]=3 if j==4 or i==7 else 0 if j==0 and i<5 else 2 if (x//8*3+(y-6)//5*5)%7==0 else 1
    return t
VT,MT_=vloertex(),muurtex()
def golf():
    t=np.full((16,16),2)
    for y in range(16):
        for x in range(16):
            q=(y+[0,0,1,1,1,1,0,0][x%8]+(4 if x>7 else 0))%8; t[y,x]=1 if q==1 and x%8 not in(3,) else 3 if q==5 and x%8 in(1,2,3) else 2
    return t
GT=golf()
_l=np.random.default_rng(3).random((16,16)); LOOF=np.where(_l<.18,0,np.where(_l<.5,1,np.where(_l<.8,2,3)))
def dichtblad(w,h,seed,R=GR,rand=True):
    """bol pakket bladeren"""
    c=C(w,h); r=random.Random(seed)
    for y in range(3,h+2,4):
        for x in range(-1+(y//4%2)*3,w+2,6): clump(c,x+r.randrange(-1,2),y,r.choice((4,5)),R if y<h*.45 else [R[1],R[2],R[2],R[3],R[4]] if y<h*.75 else [R[2],R[3],R[3],R[4],R[4]],r)
    if w<=14:                                                     # losse planten zijn rond, geen blokje
        for y in range(h):
            for x in range(w):
                if abs((x+.5-w/2)/(w/2))**2.6+abs((y+.5-h/2)/(h/2))**2.6>1: c.a[y,x]=0
    return c
# ---- planten: g = grootte 0 klein, 1 halverwege, 2 vol
def pijl(o,m): c=C(o.w,o.h); c.a=o.a[:,::-1].copy(); return c if m else o
def bladje(c,x,y,R,s=1,k=1):
    """los blaadje van 4 breed, s = kant"""
    for i,j,t in ((0,0,1),(1,-1,0),(2,-1,1),(1,0,1),(2,0,2),(3,0,2),(1,1,2),(2,1,3)): c.p(x+s*i,y+j,R[t])
def rank(g):
    """16x48: onderste cel = grond, daarboven twee cellen muur"""
    c=C(16,52); top=(38,18,1)[g]
    for x,f in ((3,0),(11,2)):                                    # twee stengels
        for y in range(top,48): X=x+(1 if (y+f)%12<6 else 0); c.r(X-1,y,X+2,y,GR[4]); c.r(X,y,X+1,y,GR[2] if (y+f)%6<3 else GR[3])
    if g:
        for y in range(top+3,46,6): c.r(3,y-1,12,y+2,GR[4]); c.r(3,y,12,y+1,GR[1]); c.r(3,y,12,y,GR[0])      # sporten van stengel
        for i,y in enumerate(range(top+2,46,5)): bladje(c,2 if i%2 else 13,y,GR,-1 if i%2 else 1); bladje(c,4 if i%2 else 11,y+2,GR,-1 if i%2 else 1)
        for i,y in enumerate(range(top+4,44,11)): X=(1,13)[i%2]; c.r(X-1,y,X+1,y,RZ[1]); c.r(X,y-1,X,y+1,RZ[1]); c.p(X,y,GL[1]); c.p(X+1,y+1,RZ[2])
    else:
        for X,y,s in ((3,39,-1),(5,41,1),(11,38,-1),(13,42,1)): bladje(c,X,y,GR,s)
    return c
def rekje():
    """touwtjes en krammen op de muur: hier kan iets klimmen"""
    c=C(16,32)
    for x in (4,12):
        for y in range(3,32): c.p(x,y,AA[0] if y%4<2 else AA[1])
        c.r(x-1,2,x+1,3,WT[3])
    for y in (10,20): c.r(4,y,12,y,AA[1])
    return c
def victoria(g):
    """reuzenblad (Victoria) van 32x32 op het water"""
    c=C(32,32)
    def blad(cx,cy,rx,ry,h=3):
        for y in range(-ry-1,ry+h+2):
            for x in range(-rx-1,rx+1):
                u=(x+.5)/rx; d=u*u+((y+.5)/ry)**2; e=u*u+((y+.5-h)/ry)**2; i=u*u+((y+.5)/max(1,(ry-2)))**2*1.0
                if d<1: a=math.atan2((y+.5)/ry,u); n=(a/(2*math.pi)*10)%1; c.p(cx+x,cy+y,GR[0] if d>.80 else GR[3] if d>.66 and y<0 else GR[0] if (n<.10 or n>.93) and d>.03 else GR[1] if (x+y)<0 else GR[1] if d<.36 else GR[2])
                elif e<1: c.p(cx+x,cy+y,RZ[3] if (cx+x)%4 else RZ[2])
                elif u*u+((y+.5-h)/(ry+1.2))**2<1.06 and abs(u)<1: c.p(cx+x,cy+y,WA[4])
    if g==2: blad(16,15,15,13,3); bloem(c,26,27)
    elif g==1: blad(16,16,10,8,2); bloem(c,25,24,1)
    else: blad(9,11,5,4,1); blad(22,20,6,4,1); bloem(c,16,27,0)
    return c
def bloem(c,x,y,g=2):
    if g==0:                                                      # knop: roze punt in een groen kelkje
        for j,k in ((-4,0),(-3,1),(-2,1),(-1,2),(0,2),(1,1)): c.r(x-k,y+j,x+k,y+j,RZ[1] if j<-1 else GR[2]); k and c.p(x+k,y+j,RZ[2] if j<-1 else GR[3])
        c.p(x,y-3,RZ[0]); return
    r=g+1
    for i in range(-r-1,r+2):
        for j in range(-r,r+1):
            d=abs(i)*.8+abs(j); 
            if d<=r+1: c.p(x+i,y+j,RZ[4] if d>r+.4 and j>0 else WT[0] if (i+j)%2==0 or j<0 else RZ[1])
    c.p(x,y,GL[1]); c.p(x,y-1,GL[1])
def haag(g):
    """32 breed: rij zaailingen (32x32, vlak) of een heg met rode bloemen (32x44)"""
    if g==0:
        c=C(32,32)
        for y in (4,20):
            c.r(1,y,30,y+7,VL[3]); c.r(2,y+1,29,y+6,AA[1]); c.r(2,y+1,29,y+1,AA[2]); 
            for x in range(4,30,6): c.r(x,y,x,y+5,GR[1]); c.p(x+1,y+5,GR[3]); bladje(c,x+1,y,GR,1); bladje(c,x-1,y,GR,-1)
        return c
    h=(0,30,44)[g]; c=C(32,h+2); b=dichtblad(30,h-2,7,DG); c.at(b,1,1); r=random.Random(9)
    for y in range(3):                                            # afgeronde bovenhoeken
        for x in range(3-y): c.a[1+y,1+x]=0; c.a[1+y,30-x]=0
    c.a[:, 0,3]=0; c.outline(DG[4])
    for i in range(5*g):
        x,y=r.randrange(4,28),r.randrange(4,h-6); 
        if c.a[y,x,3]: c.r(x-1,y,x+1,y,RD[1]); c.r(x,y-1,x,y+1,RD[1]); c.p(x,y,GL[1]); c.p(x+1,y+1,RD[2]); c.p(x-1,y-1,RD[0])
    return c
def taro(g):
    """liftblad, 24x54: onderste cel = grond. Klein: plat op de grond; halverwege: blad een cel hoger; vol: twee cellen hoger, gelijk met het terras"""
    c=C(24,54); t=(36,20,2)[g]; rx,ry=((8.4,7.6),(9.6,8),(11.4,9))[g]; cx=12
    c.r(cx-7,45,cx+6,51,AA[4]); c.r(cx-6,46,cx+5,50,AA[1]); c.r(cx-6,46,cx+5,46,AA[0])
    if g:                                                         # dikke steel met een scheut
        for y in range(t+12,49): c.r(cx-3,y,cx+2,y,GR[4]); c.r(cx-2,y,cx+1,y,GR[1]); c.p(cx-2,y,GR[0]); c.p(cx+1,y,GR[2]); y%8==0 and c.r(cx-2,y,cx+1,y,GR[3])
        bladje(c,cx+3,40,GR,1); bladje(c,cx-4,44,GR,-1)
    for y in range(-1,19):                                        # breed hart met de punt naar voren, lichte nerven en een omgekrulde rand
        for x in range(24):
            i,j=(x-11.5)/rx,(y+.5-ry)/ry; k=1-.32*max(0,j); d=(i/k)**2+j*j
            if j<-.62 and abs(i)<.12: continue
            if d<1: n=abs(abs(i)-abs(((y*1.0+abs(x-11.5)*.7)%5)-9)*0)<0; c.p(x,t+y,GR[4] if d>.87 else GR[0] if d>.70 and j<.2 else GR[0] if abs(i)<.07 or (int(y+abs(x-11.5)*.6)%5==0 and d<.62) else GR[1] if i<.12 else GR[2])
    if g:
        for x in range(cx-9,cx+9):                                # schaduwrand onder het blad
            yy=[y for y in range(t+6,t+20) if c.a[y,x,3]]
            if yy and yy[-1]<t+12+4: c.p(x,yy[-1]+1,GR[4])
    return c
# ---- het touw, de bel, de holle wortel
def teken_(c,x,y,p,rand=True):
    R,v=VORM[p]
    if rand: c.r(x-1,y-1,x+7,y+7,R[4])
    for j in range(7):
        for i in range(7):
            a=abs(i-3); q=dict(driehoek=a<=j/2 and j<6,rond=math.hypot(i-3,j-3)<3.2,blok=1<=i<=5 and 1<=j<=5,ruit=a+abs(j-3)<=3)[v]
            if q or rand: c.p(x+i,y+j,WT[0] if q else R[1 if j<4 else 2])
def merk(p):
    """tegel in de vloer op de hoeken van de lichtplek"""
    c=C(16,16); R=VORM[p][0]; c.r(0,0,15,15,VL[2]); c.r(0,0,14,14,VL[0]); c.r(1,1,14,14,VL[2]); c.r(2,2,13,13,R[3]); c.r(3,3,12,12,R[1]); c.r(3,3,12,3,R[0]); c.r(3,12,12,12,R[2]); c.r(4,4,11,11,R[2]); teken_(c,5,5,p,False); return c
def touw(p,open_,h=48):
    """touw langs de muur; het bordje zegt welk luik. Open: het touw is ingekort en vastgezet, het gewicht hangt hoog"""
    c=C(16,h)
    for y in range(0,h-6): c.r(6,y,9,y,AA[4]); c.r(7,y,8,y,GL[0] if (y//2)%2 else GL[2])
    c.r(3,h-13,12,h-2,AA[4]); c.r(4,h-12,11,h-3,AA[1]); c.r(4,h-12,11,h-12,AA[0]); c.r(2,h-10,13,h-7,AA[4]); c.r(3,h-9,12,h-8,WT[2])                        # klos
    for y in (h-6,h-4): c.r(4,y,11,y,GL[2])
    yy=h-(40 if open_ else 26); c.r(3,yy-1,12,yy+9,AA[4]); teken_(c,4,yy+1,p)
    if open_: c.r(3,yy+10,12,yy+12,AA[4]); c.r(4,yy+11,11,yy+11,GL[1])
    return c
def bel():
    """grote koperen bel onder een rood afdakje; hangt altijd in het licht"""
    c=C(16,32)
    for x in (1,12): c.r(x,7,x+2,29,AA[4]); c.r(x+1,8,x+1,28,AA[0])
    for y,k in enumerate((3,5,6,7,7,7)): c.r(8-k-1,1+y,7+k+1,1+y,RD[4]); c.r(8-k,1+y,7+k,1+y,RD[0] if y<2 else RD[1] if y<4 else RD[2])
    c.r(3,0,12,0,RD[4]); c.r(0,7,15,7,RD[4])
    for y in range(12):
        k=(1,2,3,3,3,4,4,4,4,5,5,5)[y]; c.r(8-k-(k<5),9+y,7+k+(k<5),9+y,GL[4]); c.r(9-k,9+y,6+k,9+y,GL[1]); c.r(9-k,9+y,9-k+(k>2),9+y,GL[0]); c.r(5+k,9+y,6+k,9+y,GL[2])
    c.r(4,19,11,19,GL[2]); c.r(3,21,12,21,GL[4]); c.r(7,8,8,9,GL[4]); c.r(6,22,9,24,GL[4]); c.r(7,22,8,23,GL[2])
    c.r(0,28,4,31,AA[4]); c.r(11,28,15,31,AA[4]); c.r(1,29,3,30,AA[1]); c.r(12,29,14,30,AA[1]); return c
def wortel():
    """holle wortel: de korte weg tussen podium en ingang"""
    c=C(32,40); T=Toneel(32,40,40); T.zet(plus(cil(16,31,13,7,0,22),bol(16,31,21,13,7,9)),lambda q:np.where((I(q.x+np.sin(q.z/4)*2)%5==0),1,0),HOUT,z=(0,34)); c=T.teken()
    for y in range(14,38):
        k=min(7,int((y-13)**.5*3)); c.r(16-k-1,y,15+k+1,y,HOUT[4]); c.r(16-k,y,15+k,y,AA[4])
    for x,y in ((5,9),(24,13),(9,4),(20,5)): bladje(c,x,y,GR,1)
    c.outline(HOUT[4]); return c
# ---- aankleding
def pot(k=0,R=PT):
    c=C(16,26)
    for y in range(14,25): b=6 if y<17 else 5-(y-17)//3; c.r(8-b-1,y,7+b+1,y,R[4]); c.r(8-b,y,7+b,y,R[1]); c.r(8-b,y,8-b+1,y,R[0]); c.r(6+b,y,7+b,y,R[2])
    c.r(2,17,13,17,R[3]); c.r(4,25,11,25,R[4])
    if k==0: d=dichtblad(14,14,3,GR); d.outline(GR[4]); c.at(d,1,0); [c.r(x,y,x+1,y+2,q[1]) for x,y,q in ((4,4,RD),(9,2,GL),(11,8,RD),(6,9,GL))]
    if k==1: [bladje(c,8,y,DG,s) or bladje(c,8+s*2,y-1,DG,s) for y,s in ((12,1),(11,-1),(7,1),(6,-1),(3,1))]; c.r(7,2,8,13,DG[3])
    if k==2: d=dichtblad(12,9,5,GR); c.at(d,2,5); [(c.r(x-2,y,x+2,y,q[1]),c.r(x,y-2,x,y+2,q[1]),c.r(x-1,y-1,x+1,y+1,q[0]),c.p(x,y,GL[2])) for x,y,q in ((5,4,GL),(11,5,GL),(8,9,GL))]
    return c
def gieter():
    c=C(16,18); R=BL; c.r(3,6,11,16,R[4]); c.r(4,7,10,15,R[1]); c.r(4,7,5,15,R[0]); c.r(9,7,10,15,R[2]); c.r(4,7,10,7,R[3])
    for i in range(5): c.r(11+i//2,11-i,13+i//2,12-i,R[4]); c.p(12+i//2,11-i,R[1])
    c.r(12,4,15,7,R[4]); c.r(13,5,14,6,R[0]); c.r(4,1,9,2,R[4]); c.r(2,3,4,5,R[4]); c.r(9,3,10,6,R[4]); return c
def krat(R=RD,v=0):
    c=C(16,20); c.r(0,7,15,18,AA[4])
    for y in (9,13,16): c.r(1,y,14,y+2,AA[1]); c.r(1,y,14,y,AA[0]); 
    c.r(1,15,14,15,AA[3]); c.r(1,12,14,12,AA[3])
    for i,(x,y) in enumerate(((1,4),(5,3),(9,4),(3,1),(8,0))): c.r(x,y,x+5,y+4,R[4]); c.r(x+1,y+1,x+4,y+3,R[1]); c.p(x+1,y+1,R[0]); c.p(x+4,y+3,R[2]); c.r(x+2,y-1,x+3,y,GR[2])
    return c
def kalebas():
    c=C(16,16)
    for y in range(3,15):
        for x in range(1,15):
            d=((x-7.5)/6.8)**2+((y-9)/5.6)**2
            if d<1: q=(x+(0 if x<8 else 1))%4; c.p(x,y,GL[4] if d>.84 else GL[3] if q==0 else GL[1] if x<9 and y<10 else GL[2])
    c.r(6,1,8,4,GR[4]); c.r(7,2,7,3,GR[1]); bladje(c,9,3,GR,1); return c
def emmer_():
    c=C(16,18)
    for y in range(6,17): k=6-(y-6)//4; c.r(8-k-1,y,7+k+1,y,WT[4]); c.r(8-k,y,7+k,y,WT[2]); c.r(8-k,y,8-k+1,y,WT[0]); c.r(6+k,y,7+k,y,WT[3])
    c.r(3,6,12,8,WT[4]); c.r(4,7,11,7,WA[1]); c.r(3,1,3,5,WT[4]); c.r(12,1,12,5,WT[4]); c.r(4,0,11,0,WT[4]); return c
def struikgewas(seed,R=GR):
    d=dichtblad(14,16,seed,R); c=C(16,18); c.at(d,1,1)
    for y in range(18):
        for x in range(16):
            if ((x-7.5)/7.2)**2+((y-9.5)/(8.2 if y<10 else 6.8))**2>1: c.a[y,x]=0
    c.outline(R[4]); return c
def staken(st):
    """klimrek met bonen of tomaten, 16x34"""
    c=C(16,34)
    for x0,x1 in ((1,7),(14,8)):
        for y in range(2,33): X=int(x0+(x1-x0)*(32-y)/32); c.r(X-1,y,X+1,y,AA[4]); c.p(X,y,GL[2])
    b=dichtblad(12,20,11+st,GR); q=C(14,22); q.at(b,1,1); q.outline(GR[4]); c.at(q,1,5)
    for i,(x,y) in enumerate(((3,9),(8,7),(11,13),(5,17),(9,20),(12,21))):
        if st==0: c.r(x,y,x+2,y+2,RD[4]); c.r(x,y,x+1,y+1,RD[1]); c.p(x,y,RD[0])
        else: c.r(x,y,x+1,y+8,GR[4]); c.r(x,y,x,y+7,GR[0])
    return c
def was(kl,w=48):
    """waslijn langs de muur"""
    c=C(w,24)
    for x in range(w): y=2+int(3*(1-((x-w/2)/(w/2))**2)); c.p(x,y,WT[1])
    c.r(0,0,1,3,AA[4]); c.r(w-2,0,w-1,3,AA[4]); x=4
    for i,(R,b,h,s) in enumerate(kl):
        y=3+int(3*(1-((x+b/2-w/2)/(w/2))**2)); c.r(x-1,y,x+b,y+h+1,R[4]); c.r(x,y+1,x+b-1,y+h,R[1]); c.r(x,y+1,x+b-1,y+1,R[0]); c.r(x+b-2,y+1,x+b-1,y+h,R[2])
        for yy in range(y+2,y+h):
            for xx in range(x,x+b):
                if s=='ruit' and (xx%4==1 or (yy-y)%4==2): c.p(xx,yy,R[3] if xx%4==1 and (yy-y)%4==2 else R[2] if xx%4==1 else WT[1])
                if s=='stip' and (xx-x)%4==2 and (yy-y)%4==((xx-x)//4%2)*2: c.p(xx,yy,R[0])
                if s=='rand' and yy>y+h-4: c.p(xx,yy,GL[1] if (xx+yy)%2 else GL[2])
        c.p(x+1,y,WT[0]); c.p(x+b-2,y,WT[0]); x+=b+3
        if x+10>w: break
    return c
def raam():
    """kasraam met groene luiken; buiten staat de boom"""
    c=C(32,24); c.r(0,0,31,22,GR[4]); c.r(9,1,22,21,WT[1]); c.r(10,2,21,20,WT[3])
    for x0 in (11,17): 
        for y0 in (3,12):
            c.r(x0,y0,x0+3,y0+7,BL[1]); c.p(x0,y0+1,WT[0]); c.p(x0+1,y0,WT[0]); c.r(x0,y0+5,x0+3,y0+7,DG[2]); c.p(x0+1,y0+4,DG[2]); c.p(x0+2,y0+5,DG[1])
    for x0 in (1,23):
        c.r(x0,1,x0+7,21,DG[2]); c.r(x0,1,x0,21,DG[1])
        for y in range(3,20,3): c.r(x0+1,y,x0+6,y,DG[3]); c.r(x0+1,y+1,x0+6,y+1,DG[1])
    c.r(8,21,23,23,WT[4]); c.r(9,21,22,22,WT[0]); return c
def gereed(k):
    """gereedschap aan de muur"""
    c=C(12,28)
    if k==0: c.r(5,8,7,27,AA[4]); c.r(6,9,6,26,AA[0]); c.r(1,1,11,8,WT[4]); [c.r(x,2,x,7,WT[1]) for x in (2,4,6,8,10)]; c.r(2,1,10,2,WT[2])
    if k==1: c.r(5,0,7,19,AA[4]); c.r(6,1,6,18,AA[0]); c.r(2,17,10,25,WT[4]); c.r(3,18,9,24,WT[2]); c.r(3,18,4,24,WT[0]); c.r(4,25,8,26,WT[4])
    if k==2:                                                      # hoed
        for y in range(10):
            for x in range(12):
                d=((x-5.5)/5.8)**2+((y-5)/4.8)**2
                if d<1: c.p(x,y+4,GL[4] if d>.8 else RD[1] if .2<d<.4 else GL[1] if x<7 else GL[2])
    if k==3:                                                      # bos uien
        for i,(x,y) in enumerate(((5,4),(2,8),(7,8),(4,12),(8,13),(3,17),(6,20))): c.r(x-1,y-1,x+3,y+3,PT[4]); c.r(x,y,x+2,y+2,PT[1]); c.p(x,y,PT[0])
        c.r(6,0,6,4,GL[2])
    return c
def varen():
    c=C(16,24); c.r(7,0,8,6,AA[2]); d=dichtblad(14,12,21,GR); c.at(d,1,8); c.r(4,6,11,10,PT[4]); c.r(5,7,10,9,PT[1])
    for x,h in ((2,22),(5,20),(10,23),(13,19)): c.r(x,16,x,h,GR[2]); c.p(x,h,GR[1])
    return c
def bord():
    c=C(16,20); c.r(6,12,9,19,AA[4]); c.r(7,12,8,18,AA[1]); c.r(0,1,15,13,AA[4]); c.r(1,2,14,12,AA[0]); c.r(1,11,14,12,AA[1]); bladje(c,3,6,GR,1); [c.r(8,y,12,y,AA[3]) for y in (5,7,9)]; return c
def gewas_(st,i):
    """één plant in een bed, 16x20, onderkant in de grond"""
    c=C(16,20)
    if st=='peper':
        if i%2: d=dichtblad(12,11,2+i,GR); c.at(d,2,7); [ (c.r(x,y,x+1,y+3,q[1]),c.p(x,y,q[0]),c.p(x+1,y+3,q[2])) for x,y,q in ((4,10,GL),(9,9,RD),(7,13,GL),(11,13,RD))]
        else:                                                     # kool
            for R_,k in ((DG,6),(GR,4)):
                for y in range(-k,k+1):
                    for x in range(-k-1,k+2):
                        if (x/(k+1))**2+(y/k)**2<1: c.p(8+x,12+y,R_[1] if x+y<0 else R_[2])
            for y in range(7,17): c.p(8,y,GR[0])
            c.r(5,11,6,12,GR[0]); c.r(10,10,11,11,DG[0]); 
    if st=='boon':
        c.r(7,0,9,18,AA[4]); c.r(8,1,8,17,GL[2]); d=dichtblad(12,13,4+i,GR); c.at(d,2,3); [(c.r(x,y,x+1,y+7,GR[4]),c.r(x,y,x,y+6,GR[0])) for x,y in ((4,7),(9,9),(12,6))]
    if st=='bloem':
        d=dichtblad(14,8,6+i,GR); c.at(d,1,11); R=GL if i%2 else [GL[0],GL[2],GL[3],GL[3],GL[4]]
        for x,y in ((4,8),(11,7),(7,12)):
            for a in range(-3,4):
                for b in range(-3,4):
                    if a*a+b*b<11: c.p(x+a,y+b,R[2] if a*a+b*b>6 else R[1] if (a+b)%2 else R[0])
            c.p(x,y,RD[2])
    d=c.a[...,3]>0; k=GR[4]; al=d; q=np.pad(al,1); e=(q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:])&~al; c.a[e]=(*k,255); return c
def zuil():
    c=C(16,34); c.r(2,14,13,32,WT[4]); c.r(3,15,12,31,WT[2]); c.r(3,15,4,31,WT[0]); c.r(10,15,12,31,WT[3]); c.r(1,12,14,17,WT[4]); c.r(2,13,13,16,WT[1]); c.r(1,29,14,33,WT[4]); c.r(2,30,13,32,WT[2]); c.r(3,22,12,24,GR[2]); c.r(3,22,12,22,GR[1]); kogel(c,8,12,6); return c
def boom():
    """de stam van de reuzenboom die buiten door het dak komt, met wortels over de vloer (128x112)"""
    T=Toneel(144,112,120); cx,cy=72,92
    T.zet(draai(cx,cy,lambda z:24+16*np.clip((26-z)/26,0,1.2)**1.6,0,92,.55),lambda q:np.where((I(np.arctan2(q.x-cx,q.y-cy)*8)+I(q.z)//10)%4==0,1,np.where((I(np.arctan2(q.x-cx,q.y-cy)*8+q.z/14)%5==1),-.5,0)),HOUT,z=(0,92))
    for s in (-1,1):
        for P_ in ([(18,cy+4,16,8),(36,cy+8,7,6),(52,cy+6,5,4.5),(66,cy+10,2,3)],[(10,cy+10,14,7),(24,cy+15,5,5),(38,cy+17,2,3)]):
            f,X,Z=kabel([(cx+s*a,b,z,q) for a,b,z,q in P_],4); T.zet(f,lambda q:np.where((I(q.x)+I(q.z)*2)%9==0,.8,0),HOUT,x=X,z=Z)
    c=T.teken(); c.outline(HOUT[4]); c.a[:,104:]=c.a[:,:40][:,::-1]; return c      # wortels gespiegeld: scheelt tegels
# ---- de zaal
def licht(z,k):
    """open luik en grootte van de planten in stand k"""
    n=ZALEN[z]['n']
    if k==DICHT: return -1,0
    j,g=(k,2) if k<4 else (k-5,1); return (j if j<n else 0),g
def plek(z,w):
    """lichtplek van luik w: 6x6 cellen (linksboven)"""
    c,b=ZALEN[z]['luik'][w]; return X0(c)+2,TY(z,b+1)+2
def rijen_(z,c,y,e):
    """rij waarop de doorgang tussen vak (c,y) en (c+1,y) begint; die is twee cellen hoog"""
    if e=='o': return TY(z,y)+1
    b=ZALEN[z]['luik'][e[1]][1]; return TY(z,y)+(0 if b==y else 2)
def deuren():
    """per zaal: kolom van de doorgang in de noordwand"""
    return [X0(q['doel'][0])+(2 if i==0 else 1) for i,q in enumerate(ZALEN)]
def touwen(z):
    """[(luik,x,y,liftkant)]: plaats van elk touw; het touw naast een liftblad staat aan die kant"""
    q=ZALEN[z]; uit=[]
    for (c,r),t in q['touw'].items():
        x,y=X0(c),TY(z,r); e=q['ver'].get((c,r),'w'); kol=kolom(z,c,r) if e!='w' else None; vrij=[2,1]
        if r==q['R']-1:                                          # bovenste terras: naast de deur, en niet naast de goot
            vrij=[2,1]
            if (c,r)==q['doel']: vrij.remove(deuren()[z]-x)
        elif kol==0: vrij=[1,2]
        for i,p in enumerate(t): s=vrij[i]; uit.append((p,x+s,y,(1 if kol==0 else -1) if e!='w' and e[0]=='lift' and i==0 else 0))     # liftkant 1: blad links van het touw
    return uit
STIJL=dict(peper=dict(was=[(RD,11,13,'ruit'),(GL,9,10,'ruit'),(BL,11,14,'ruit')],staak=0),boon=dict(was=[(AA,12,14,'stip'),(BL,9,12,'stip'),(PT,11,14,'stip')],staak=1),bloem=dict(was=[(RZ,14,15,'rand'),(GL,10,12,'rand'),(DG,10,14,'rand')],staak=0))
def bak_(g,X,A,B):
    """houten bak met aarde, twee cellen breed, van y=A tot B"""
    g.r(X,A,X+31,B,AA[4]); g.r(X+1,A+1,X+30,B-6,AA[1]); g.r(X+1,A+1,X+30,A+1,AA[0]); g.r(X+4,A+4,X+27,B-9,AA[3]); g.r(X+3,A+3,X+28,A+3,AA[4])
    for v in range(A+7,B-9,5): [g.r(u,v,u+2,v,AA[2]) for u in range(X+6+(v%2)*3,X+26,7)]
    g.r(X+1,B-6,X+30,B-1,AA[0]); g.r(X+1,B-3,X+30,B-3,AA[2]); g.r(X+1,B-1,X+30,B-1,AA[2])
def kasdak():
    """bovenkant van de muren: glas in witte roeden"""
    c=C(16,16); c.r(0,0,15,15,DG[3]); c.r(0,0,15,1,WT[1]); c.r(0,0,1,15,WT[1]); c.r(15,0,15,15,WT[3]); c.r(0,15,15,15,WT[3]); c.r(2,2,14,2,DG[4]); c.r(2,2,2,14,DG[4])
    for i in range(5): c.p(5+i,9-i,DG[1]); c.p(6+i,9-i,DG[1]); c.p(9+i//2,12-i//2,DG[2])
    return c
class Dak(Zaal):
    def __init__(s): super().__init__(W,H,STANDEN,'dakraam'); s.deel=False
    def aan(s,k,x,y):
        """is het in stand k licht op cel (x,y)?"""
        if y<HL: return True
        z=[i for i in range(3) if OY[i]<=y][0] if y<OY[0] else 0
        for i in (2,1,0):
            if y>=OY[i]: z=i
        w,_=licht(z,k)
        if w<0: return False
        a,b=plek(z,w); return a<=x<a+6 and b<=y<b+6
    def zet(s,k,o,x,y,dx=0,dy=0,aan=None):
        s.ob[k].append((y*P+P+dy,x*P+8-o.w//2+dx,y*P+P-o.h+dy,o,s.aan(k,x,y) if aan is None else aan))
    def bouw(s,uit,log=print):
        """alles in volle kleuren op LP paletten brengen en pas dan dimmen: schemer is zo dezelfde tegel met een ander palet"""
        LP=6; n=s.n; DR=deuren(); mx=X0(ZALEN[0]['start'][0])+1; h,w=H*2,W*2; G=np.stack([g.a for g in s.g]); B=np.zeros_like(G); lb=np.zeros((n,h,w),bool); lg=np.zeros((n,h,w),bool); lg[:,:HL*2]=True
        for k in range(n):
            c=s.b[k]
            for v,x,y,o,l in sorted(s.ob[k],key=lambda t:t[0]):
                c.at(o,x,y)
                if l: q=np.zeros((H*P,W*P),bool); j=slice(max(0,-y),o.h); i=slice(max(0,-x),o.w); m=o.a[...,3]>0; yy,xx=np.nonzero(m); yy+=y; xx+=x; v_=(yy>=0)&(yy<H*P)&(xx>=0)&(xx<W*P); lb[k,yy[v_]//8,xx[v_]//8]=True
            B[k]=c.a
            lg[k,H*2-4:,mx*2:mx*2+2]=True
            for z in range(3):
                u,_=licht(z,k); lg[k,OY[z]*2:OY[z]*2+6,DR[z]*2:DR[z]*2+2]=True
                if u>=0: x,y=plek(z,u); lg[k,y*2:y*2+12,x*2:x*2+12]=True
        A=np.stack([G,B]); A[...,:3]&=0xF8; A[A[...,3]==0]=0; T=A.reshape(2,n,h,8,w,8,4).transpose(0,1,2,4,3,5,6); vorm=T.shape; T=T.reshape(-1,8,8,4); T0=T.reshape(vorm); l=np.stack([lg,lb])[...,None,None,None]; s.getekend=np.where(l,T0,np.concatenate([donker(T0[...,:3]),T0[...,3:]],-1)).transpose(0,1,2,4,3,5,6).reshape(2,n*H*P,W*P,4); un,ix,cnt=np.unique(T.reshape(len(T),-1),axis=0,return_inverse=True,return_counts=True); un=un.reshape(-1,8,8,4); ix=ix.ravel()
        vol=[i for i in range(len(un)) if un[i][...,3].any()]
        # zes paletten zoeken op alle verschillende tegels; elke tegel komt meteen in zijn palet
        q=np.stack([un[i] for i in vol]); G2=np.zeros((-(-len(q)//64)*64,8,8,4),np.uint8); G2[:len(q)]=q; vl2=lambda a:a.reshape(-1,64,8,8,4).transpose(0,2,1,3,4).reshape(-1,512,4).copy(); G2=vl2(G2); leeg=np.zeros_like(G2)
        Pl=palet_zoeken(G2,leeg,LP,200000,log,np.maximum(1,cnt[vol]//n)); q2=G2.reshape(-1,8,64,8,4).transpose(0,2,1,3,4).reshape(-1,8,8,4)[:len(q)]; ke=[]
        for i,t in zip(vol,q2): un[i]=t; m=t[...,3]>0; ke.append(int(np.argmin([gba._d(t[m][:,:3].astype(float),p.astype(float)).min(1).sum() for p in Pl])))
        # schemerkleur per paletkleur, zonder dubbelen (anders is de donkere tegel een andere tekening)
        pk=np.zeros(len(un),int); pk[vol]=ke; DK=[]
        for p in Pl:
            uit_=[]
            for c in donker(p[None])[0]&0xF8:
                c=[int(v) for v in c]; i=0
                while tuple(c) in uit_: c[i%3]+=8; i+=1
                uit_.append(tuple(c))
            DK.append(np.array(uit_,np.uint8))
        du=un.copy()
        for i in vol: m=un[i][...,3]>0; pp=Pl[pk[i]]; du[i][m,:3]=DK[pk[i]][gba._d(un[i][m][:,:3].astype(float),pp.astype(float)).argmin(1)]
        T=un[ix].reshape(vorm); l=np.stack([lg,lb])[...,None,None]; T=np.where(l[...,None],T,du[ix].reshape(vorm)); T=T.transpose(0,1,2,4,3,5,6).reshape(2,n,H*P,W*P,4)
        for k in range(n): s.g[k].a=T[0,k].copy(); s.b[k].a=T[1,k].copy()
        s.licht=(lg,lb); s.ob=[[] for _ in range(n)]; return super().bouw(uit,log)
def teken():
    K=Dak(); D=dict(touwen=[],bellen=[],liften=[],merken=[],deuren=deuren()); vl=np.zeros((H,W),bool); blok=np.zeros((STANDEN,H,W),bool); vast=[]; muurdeco={}
    for z,q in enumerate(ZALEN):
        R=q['R']; K.eigenaar[OY[z]:OY[z]+3+6*R-2]=z
        for r in range(R): vl[TY(z,r):TY(z,r)+4,1:W-1]=True
        vl[OY[z]:OY[z]+3,D['deuren'][z]]=True
    vl[3:HL,1:W-1]=True; mx=X0(ZALEN[0]['start'][0])+1; vl[H-2:H,mx]=True; D['mat']=(mx,H-1); K.gedrag[H-1,mx]=MBN['MB_SOUTH_ARROW_WARP']
    px=lambda m:np.kron(m,np.ones((P,P),bool)); KD=kasdak()
    # ---- vaste grond, één keer; daarna per stand kopiëren
    g=K.g[0]; K.tex(0,px(vl),VT,VL)
    for y in range(H):
        for x in range(W):
            if not vl[y,x] and not(y==H-1 and abs(x-mx)>1): g.at(KD,x*P,y*P)
    faces=[]                                                      # (y, noordwand?)
    for z in range(4):
        faces.append((OY[z]+1,True))
        if z<3: faces+=[(TY(z,r)-2,False) for r in range(ZALEN[z]['R']-1)]
    for y,noord in faces:
        Y=y*P; m=np.zeros((H*P,W*P),bool); m[Y:Y+32,P:(W-1)*P]=True
        for z in range(3):
            if OY[z]+1==y: m[Y:Y+32,D['deuren'][z]*P:D['deuren'][z]*P+16]=False
        t=np.roll(MT_,Y%32,0); K.tex(0,m,t,MUUR); d=np.zeros_like(m)
        if noord:                                                 # boven: witte planken, onder: baksteen
            d[Y:Y+21]=True; d&=m; pl=np.ones((8,8),int); pl[7]=3; pl[0]=0; pl[:,7]=2; pl[0,7]=1; K.tex(0,d,np.roll(pl,Y%8,0),WT); a=g.a
            for yy,k in ((Y,WT[4]),(Y+1,WT[2]),(Y+21,WT[4]),(Y+20,WT[2])): a[yy,m[yy],:3]=k
        else:
            for yy,k in ((Y,AA[4]),(Y+1,AA[0]),(Y+2,AA[1]),(Y+3,AA[1]),(Y+4,AA[2]),(Y+5,AA[4]),(Y+6,MUUR[3])): g.a[yy,m[yy],:3]=k
        g.a[Y+31,m[Y+31],:3]=MUUR[4]
        for x in range(P,(W-1)*P):                                # gras en mos aan de voet
            n={2:3,3:2,9:4,10:3,17:2,18:3,29:2}.get(x%32,0)
            if m[Y+31,x] and n: g.r(x,Y+32-n,x,Y+31,GR[2 if x%2 else 3])
        g.shade(P,Y+32,(W-1)*P-1,Y+34,[VL])
    for z,q in enumerate(ZALEN):                                  # goten en bedden tussen de vakken
        for c in (0,1):
            x=X0(c)+4; X=x*P; water=q['gat'][c]=='water'
            for r in range(q['R']):
                y=TY(z,r); Y=y*P; e=q['hor'][c,r]
                if water:
                    m=np.zeros((H*P,W*P),bool); m[Y:Y+64,X:X+32]=True; K.tex(0,m,GT,WA); blok[:,y:y+4,x:x+2]=True
                    for xx,t in ((X,1),(X+1,0),(X+2,2),(X+3,4),(X+31,3),(X+30,1),(X+29,0),(X+28,4)): g.r(xx,Y,xx,Y+63,WT[t])
                    for yy in range(Y+5,Y+64,8): g.r(X,yy,X+2,yy,WT[3]); g.r(X+29,yy+3,X+31,yy+3,WT[3])
                    F=Y-32                                         # waterval langs de keermuur, of een spuier in de noordwand
                    if r<q['R']-1:
                        for xx in range(X+3,X+29): 
                            for yy in range(F,F+32): j=((xx-X)*7)%5; v=yy-F; g.p(xx,yy,WA[4] if xx in(X+3,X+28) else WA[0] if (v+j*5)%16<5 and j in(0,2) else WA[1] if (v+j*3)%8<5 else WA[2])
                        for xx in range(X+4,X+28): g.p(xx,F+31+((xx-X)%3==0),WT[0]); g.p(xx,F+33+((xx-X)*5%4),WA[0]); g.p(xx,F,WA[0])
                    else:
                        g.r(X+7,F+10,X+24,F+31,WT[4]); g.r(X+8,F+11,X+23,F+31,WT[2]); g.r(X+8,F+11,X+23,F+12,WT[0]); g.r(X+11,F+15,X+20,F+31,AA[4])
                        for xx in range(X+12,X+20):
                            for yy in range(F+20,F+34): g.p(xx,yy,WA[0] if (xx*3+yy)%5==0 else WA[1])
                        muurdeco[x,y]=muurdeco[x+1,y]=1
                    if r==0: g.r(X+4,Y+58,X+27,Y+63,WA[4]); [g.r(xx,Y+57,xx+1,Y+63,WT[3]) for xx in range(X+6,X+27,5)]
                    if e=='o':
                        yy=rijen_(z,c,r,e); YY=yy*P; blok[:,yy:yy+2,x:x+2]=False; g.r(X-2,YY+3,X+33,YY+31,WA[4])
                        for i in range(9): a=X-2+i*4; g.r(a,YY+2,a+3,YY+28,HOUT[1]); g.r(a,YY+2,a,YY+28,HOUT[0]); g.r(a+3,YY+2,a+3,YY+28,HOUT[3])
                        for b in (2,28): g.r(X-3,YY+b-1,X+34,YY+b+1,HOUT[4]); g.r(X-3,YY+b,X+34,YY+b,HOUT[1])
                else:
                    open_=set()
                    if e!='w': yy=rijen_(z,c,r,e); open_={yy,yy+1}
                    bed=[yy for yy in range(y,y+4) if yy not in open_]; blok[:,bed,x:x+2]=True
                    i=0
                    while i<len(bed):                              # aaneengesloten stukken bed
                        j=i
                        while j+1<len(bed) and bed[j+1]==bed[j]+1: j+=1
                        A,B=bed[i]*P,bed[j]*P+15; bak_(g,X,A,B); vast+=[(gewas_(q['stijl'],(yy+u)%2),x+u,yy,0,-4) for yy in bed[i:j+1] for u in (0,1)]; i=j+1
    # ---- merktekens op de hoeken van elke lichtplek, een dunne rand eromheen
    for z,q in enumerate(ZALEN):
        for w in range(q['n']):
            a,b=plek(z,w); D['merken'].append((z,w,a,b)); o=merk(w)
            for x,y in ((a,b),(a+5,b),(a,b+5),(a+5,b+5)): g.at(o,x*P,y*P)
        for (c,r),e in q['ver'].items():                          # klimrekjes en trappen
            if e=='w': continue
            x=X0(c)+kolom(z,c,r); y=TY(z,r); X,Y=x*P,y*P
            if e=='o':
                g.r(X,Y-32,X+15,Y-1,WT[4])
                for i in range(6): j=Y-31+i*5+(i>0); g.r(X+1,j,X+14,j+2,WT[1]); g.r(X+1,j,X+14,j,WT[0]); g.r(X+1,j+3,X+14,j+4,WT[3])
            elif e[0]=='rank': g.at(rekje(),X,Y-32); g.r(X+1,Y+1,X+14,Y+8,AA[4]); g.r(X+2,Y+2,X+13,Y+7,AA[2])
            else: g.r(X+1,Y-32,X+1,Y-1,AA[4]); g.r(X+14,Y-32,X+14,Y-1,AA[4]); [g.r(X+1,j,X+14,j,AA[1]) for j in range(Y-24,Y-2,8)]
    for z in range(3):                                            # deurpost
        X,Y=D['deuren'][z]*P,OY[z]*P; g.r(X,Y+16,X+1,Y+47,AA[4]); g.r(X+14,Y+16,X+15,Y+47,AA[4]); g.shade(X,Y+8,X+15,Y+30,[VL]); g.r(X,Y+8,X+15,Y+15,VL[3])
    K.g[0]=g
    # ---- zaal van de leader
    cx=8; X,Y=(cx-2)*P,6*P; c=g; c.r(X-8,Y,X+87,Y+39,WT[4]); c.r(X-7,Y+1,X+86,Y+32,WT[2]); c.r(X-7,Y+1,X+86,Y+2,WT[0]); c.r(X-7,Y+33,X+86,Y+38,WT[3]); c.r(X-7,Y+33,X+86,Y+33,WT[1])
    c.r(X-1,Y+5,X+80,Y+29,GR[4]); c.r(X,Y+6,X+79,Y+28,GR[2]); weave(c,X,Y+7,80,ROOD); weave(c,X,Y+24,80,ROOD); gymschild(c,X+40,Y+17,GR,t_blad,9); D['leader']=(cx,7)
    for x in (3,12): bak_(c,x*P,9*P,11*P-1)
    X,Y=mx*P,(H-2)*P; c.r(X,Y+16,X+15,Y+31,RD[4]); c.r(X+1,Y+17,X+14,Y+30,RD[2]); weave(c,X,Y+20,16,ROOD)
    for k in range(1,STANDEN): K.g[k].a=g.a.copy()
    # ---- per stand: planten, touwen
    TW=[(z,*t) for z in range(3) for t in touwen(z)]; PL={}
    for k in range(STANDEN):
        c=K.g[k]
        for z,q in enumerate(ZALEN):
            w,gr=licht(z,k)
            for (cc,r),e in q['hor'].items():
                if e in('w','o'): continue
                s=gr if e[1]==w else 0; x,y=X0(cc)+4,rijen_(z,cc,r,e)
                if e[0]=='blad': c.at(PL.setdefault(('v',s),victoria(s)),x*P,y*P); blok[k,y:y+2,x:x+2]=s==0
                else:
                    if s: 
                        o=PL.setdefault(('h',s),haag(s)); K.zet(k,o,x,y+1,8,0,True); blok[k,y:y+2,x:x+2]=True
                    else: c.at(PL.setdefault(('h',0),haag(0)),x*P,y*P)
            for (cc,r),e in q['ver'].items():
                if e=='w': continue
                x,y=X0(cc)+kolom(z,cc,r),TY(z,r)
                if e=='o': vl[y-2:y,x]=True; continue
                s=gr if e[1]==w else 0
                if e[0]=='rank': c.at(PL.setdefault(('r',s),rank(s)),x*P,y*P-40); vl[y-2:y,x]=True; blok[k,y-2:y,x]=s==0
                else: c.at(PL.setdefault(('t',s),taro(s)),x*P-4,y*P-36); vl[y-2,x]=True; blok[k,y-2,x]=s==0; blok[k,y,x]=s>0
                if k==0 and e[0]=='lift': D['liften'].append(dict(zaal=z,luik=e[1],laag=(x,y),hoog=(x,y-2)))
        for z,p,x,y,s in TW: K.zet(k,PL.setdefault(('w',p,licht(z,k)[0]==p),touw(p,licht(z,k)[0]==p)),x,y,0,0); blok[k,y,x]=True
    for z,p,x,y,s in TW: D['touwen'].append(dict(zaal=z,luik=p,plek=(x,y),kant=s))
    D['start']=[(D['mat'][0],H-3)]+[(D['deuren'][z-1],TY(z,0)+3) for z in (1,2)]
    K.dicht=~(vl[None]&~blok); return K,D,vast,muurdeco,TW
# zaal, vak (c,r), cel in het vak
MENSEN=[('gym_guy',0,(0,0),(0,3),'RIGHT',"Welcome! This Gym is a greenhouse, and it is always a little too dark in here.|There are windows in the roof, but the budget only allows for one open at a time. Pull a rope and see what the light does.|Everything grows here. Whether it grows in your way is a different matter."),
        ('old_woman',0,(1,0),(1,3),'LOOK_AROUND',"Oma Wies: These are my peppers. The yellow ones are small, so people think they are friendly.|My family has had this garden for four generations. Nobody has ever asked for seconds of the yellow ones."),
        ('expert_f',1,(1,0),(1,3),'LOOK_AROUND',"Mbah Sari: My beans climb faster than my grandchildren. And they never ask for the Wi-Fi.|See that big flat leaf on the ground? In the light it goes up. It does not check first if someone is standing on it."),
        ('woman_2',2,(1,0),(2,3),'LOOK_AROUND',"Nani Asha: I grow marigolds for everybody's weddings. This city has a lot of weddings.|A plant that goes up will also come down again. My knees taught me that one."),
        ('poke:SUNFLORA',2,(2,1),(2,3),'FACE_UP',"Sunflora: Flora...|It is staring at the closed windows. It has all day."),('poke:BELLOSSOM',1,(2,0),(3,2),'LOOK_AROUND',"Bellossom: Bello!|It dances whenever a window opens. It does not care which one.")]
BORDEN=[(0,(0,0),(0,2),"Garden of the Wies family.|Peppers, cabbage and opinions."),(1,(2,0),(0,3),"Garden of the Sari family.|Beans. Please do not count them."),(2,(0,0),(0,3),"Garden of the Asha family.|The flowers are not for sale. The advice is free.")]
BELLEN=[(0,(0,0),(3,3)),(0,(2,1),(3,0)),(1,(2,0),(3,3)),(1,(0,2),(0,0)),(2,(0,0),(3,3)),(2,(0,2),(3,0))]
WORTELS=[(1,TY(0,0)),(14,5)]
def cel(z,v,p): return X0(v[0])+p[0],TY(z,v[1])+p[1]
def bezet_cellen():
    """mensen, borden, bellen en wortels: dichte cellen die er al vóór de versiering staan"""
    return {cel(m[1],m[2],m[3]):'mens' for m in MENSEN}|{cel(*b[:3]):'bord' for b in BORDEN}|{cel(*b):'bel' for b in BELLEN}
def controle(K,D,extra=()):
    """loopt alle standen na op de echte cellen: uit elke bereikbare stand zijn het podium én de uitgang haalbaar, en je staat nooit in een dichte cel"""
    mens={cel(m[1],m[2],m[3]) for m in MENSEN}; T=[(t['zaal'],t['luik'],tuple(t['plek']),t['kant']) for t in D['touwen']]; bel={tuple(b['plek']):b['zaal'] for b in D['bellen']}
    trek={}                                                       # (staanplaats) -> [(zaal,luik,hendelcel)]
    for z,p,(x,y),s in T:
        trek.setdefault((x,y+1),[]).append((z,p,(x,y)))
        if s: trek.setdefault((x-s,y),[]).append((z,p,(x,y))); trek.setdefault((x-s,y-2),[]).append((z,p,(x,y-2)))
    lift={(l['zaal'],l['luik'],tuple(l['laag'])):tuple(l['hoog']) for l in D['liften']}
    def dicht(x,y,w):
        z=int(K.eigenaar[y,x]); return (x,y) in mens or (x,y) in extra or K.dicht[w[z] if z>=0 else 0][y,x]
    s0=(tuple(D['mat']),(0,0,0)); dist={s0:0}; vor={}; rug={}; Q=deque([s0]); eind=[]; hoe={}
    while Q:
        s=Q.popleft(); (x,y),w=s; N=[]
        if (x,y)==tuple(D['leader']): eind.append(s)
        for dx,dy in ((0,-1),(0,1),(1,0),(-1,0)):
            a,b=x+dx,y+dy
            if not(0<=a<K.W and 0<=b<K.H): continue
            if (a,b) in bel: z=bel[a,b]; N.append((tuple(D['start'][z]),tuple(0 if i==z else v for i,v in enumerate(w))))
            if not dicht(a,b,w): N.append(((a,b),w))
        for z,p,h in trek.get((x,y),()):
            if w[z]==p: continue
            n=tuple(p if i==z else v for i,v in enumerate(w)); q=(x,y)
            for (zz,l,laag),hoog in lift.items():
                if zz==z and l==w[z] and q==hoog: q=laag
                elif zz==z and l==p and q==laag: q=hoog
            assert not dicht(*q,n),('speler in een dichte cel',q,n); N.append((q,n)); hoe[s,(q,n)]=h
        for t in N:
            rug.setdefault(t,[]).append(s)
            if t not in dist: dist[t]=dist[s]+1; vor[t]=s; Q.append(t)
    assert eind,'niet oplosbaar'
    for doel in (eind,[s for s in dist if s[0]==tuple(D['mat'])]):
        ok=set(doel); l=list(doel)
        for s in l:
            for t in rug.get(s,()):
                if t not in ok: ok.add(t); l.append(t)
        assert len(ok)==len(dist),('vastlopen kan',len(dist)-len(ok),[s for s in dist if s not in ok][:6])
    e=min(eind,key=dist.get); pad=[e]
    while pad[-1] in vor: pad.append(vor[pad[-1]])
    for v,naam in [(b['plek'],'bel') for b in D['bellen']]+[(b[:2],'bord') for b in D.get('borden',())]+[(w_,'wortel') for w_ in D.get('wortels',())]: assert any((v[0]+a,v[1]+b,) in {q[0] for q in dist} for a,b in ((0,1),(1,0),(-1,0),(0,-1))),('niemand kan bij',naam,v)
    pad=pad[::-1]; hen=[hoe.get((a,b)) if a[1]!=b[1] else None for a,b in zip(pad,pad[1:])]; print('standen',len(dist),'vast 0, stappen',dist[e],'keer trekken',[sum(1 for a,b in zip(pad,pad[1:]) if a[1][z]!=b[1][z]) for z in range(3)])
    return pad,hen,{s[0] for s in dist}
def aankleden(K,D,vast,muurdeco,TW):
    """mensen, bellen, bedden, potten en spullen aan de muur; wat een doorgang kan blokkeren, wordt door controle() geweigerd"""
    r=random.Random(ZAAD); bz=bezet_cellen(); O=[]                  # O: vaste voorwerpen (o,x,y,dx,dy)
    for z,v,p in BELLEN: D['bellen'].append(dict(zaal=z,plek=cel(z,v,p))); O.append((bel(),*cel(z,v,p),0,0,True))
    D['borden']=[(*cel(*b[:3]),b[3]) for b in BORDEN]; O+=[(bord(),*cel(*b[:3]),0,0) for b in BORDEN]
    D['mensen']=[(m[0],*cel(m[1],m[2],m[3]),m[4],m[5]) for m in MENSEN]; D['wortels']=WORTELS
    for x,y in WORTELS: O.append((wortel(),x,y,-8,0)); bz[x,y]='wortel'
    for (x,y),s in bz.items():
        if s!='mens': assert not K.dicht[:,y,x].all(),(s,x,y); K.dicht[:,y,x]=True
    O+=vast; merk_={(x,y) for z,w,a,b in D['merken'] for x,y in ((a,b),(a+5,b),(a,b+5),(a+5,b+5))}
    # leaderzaal: boom, zuilen, bloemperken
    cx=D['leader'][0]; O.append((boom(),cx,5,0,-8)); K.dicht[:,3:6,cx-3:cx+4]=True; K.dicht[:,3:5,cx-5:cx+6]=True
    for x in (cx-3,cx+3): O.append((zuil(),x,6,0,0)); K.dicht[:,6,x]=True
    for x,y,o in [(1,3,pot(0)),(2,3,struikgewas(3)),(15,3,struikgewas(3)),(16,3,pot(2)),(1,4,struikgewas(3,DG)),(16,4,pot(1)),(1,6,pot(2)),(1,7,struikgewas(3)),(16,8,struikgewas(3)),(16,9,pot(0)),(1,11,struikgewas(3)),(6,11,pot(2)),(4,11,krat(RD)),(1,9,staken(0)),(1,8,gieter()),(16,11,struikgewas(3)),(15,11,pot(1)),(14,11,kalebas()),(11,11,emmer_()),(16,5,staken(1)),(8,11,struikgewas(3)),(9,11,pot(0)),(16,7,krat(GL))]:
        O.append((o,x,y,0,0)); K.dicht[:,y,x]=True
    for x,st in ((3,'peper'),(12,'bloem')):
        for y in (9,10):
            for u in (0,1): O.append((gewas_(st,(y+u)%2),x+u,y,0,-4)); K.dicht[:,y,x+u]=True
    # potten en kratten op de vloer: willekeurig, maar nooit in de weg
    _,_,ok=controle(K,D); nodig={(t['plek'][0],t['plek'][1]+1) for t in D['touwen']}|{tuple(l['laag']) for l in D['liften']}|{(m[1]+a,m[2]+b) for m in D['mensen'] for a,b in ((0,1),(1,0),(-1,0),(0,-1))}
    for z,q in enumerate(ZALEN):
        nodig|={(X0(c)+a,TY(z,rr)+b) for (c,rr),e in q['hor'].items() if e!='w' for a in (3,6) for b in (rijen_(z,c,rr,e)-TY(z,rr),rijen_(z,c,rr,e)-TY(z,rr)+1)}
        nodig|={(X0(c)+kolom(z,c,rr),y) for (c,rr),e in q['ver'].items() if e!='w' for y in (TY(z,rr),TY(z,rr)-3)}
    nodig|={(x+a,y) for (x,y),so in bz.items() if so in('bel','bord') for a in (-1,1)}|{(x,y+1) for x,y in WORTELS}      # er moet iemand bij kunnen
    keus=[lambda i:pot(i%3),lambda i:krat((RD,GL,GR)[i%3]),lambda i:gieter(),lambda i:kalebas(),lambda i:emmer_(),lambda i:struikgewas(3,(GR,DG)[i%2]),lambda i:staken(ST['staak']),lambda i:pot((i+1)%3),lambda i:struikgewas(3)]; doel_=0
    for z,q in enumerate(ZALEN):
        ST=STIJL[q['stijl']]
        for rr in range(q['R']):
            for c in range(3):
                cel_=[(X0(c)+a,TY(z,rr)+b) for b in range(4) for a in range(4)]; r.shuffle(cel_); n=0; cel_.sort(key=lambda p:(p[0]-X0(c) in(1,2))+(p[1]-TY(z,rr) in(1,2)))
                for x,y in cel_:
                    if n>=5 or K.dicht[:,y,x].any() or (x,y) in nodig or (x,y) in merk_ or (x,y) in bz or (x,y)==tuple(D['start'][z]) or any(abs(x-d)<1 and y in(OY[i]+3,OY[i]-1) for i,d in enumerate(D['deuren'])): continue
                    K.dicht[:,y,x]=True                           # vak moet één geheel blijven
                    vak=[p for p in cel_ if not K.dicht[DICHT][p[1],p[0]] and p not in bz]; zz={vak[0]}; l=[vak[0]]
                    for a,b in l:
                        for d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                            if d in vak and d not in zz: zz.add(d); l.append(d)
                    if len(zz)<len(vak): K.dicht[:,y,x]=False; continue
                    i=r.randrange(99); f=(lambda i:(gieter,emmer_,kalebas)[doel_%3]()) if (x,y-1) in merk_ or (x,y-1) in bz else keus[doel_%len(keus)]; doel_+=1+r.randrange(2)
                    o=f(i); O.append((o,x,y,0,0)); n+=1
    # aan de muren
    for z in range(4):
        q=ZALEN[z] if z<3 else None; y=OY[z]+1; st=STIJL[q['stijl']]['was'] if q else None; door={D['deuren'][z]} if q else set(); tx={x for zz,p,x,yy,s in TW if yy==y+2}|door|{x for x,yy in muurdeco if yy==y+2}
        vrij=[x not in tx and x>0 and x<W-1 for x in range(W)]; x=1; n=0
        while x<W-1:
            if not vrij[x]: x+=1; continue
            e=x
            while e<W-1 and vrij[e]: e+=1
            L=e-x
            if z==3 and x<=cx+3 and e>cx-3: 
                for u in (1,3,12,14): O.append((raam(),u,y+1,8,-8))
                break
            while L>=3: O.append((was(st),x,y+1,16,-8)); x+=3; L-=3
            if L==2: O.append((raam(),x,y+1,8,-8)); x+=2; L=0
            if L==1: O.append((gereed(n%4),x,y+1,0,-4)); n+=1; x+=1
        for x in door: O.append((latei(),x,OY[z],0,0))
        if not q: continue
        for rr in range(q['R']-1):                                # keermuren: varens en gereedschap
            y=TY(z,rr); tx={x for zz,p,x,yy,s in TW if yy==y}|{X0(c)+kolom(z,c,rr) for c in range(3) if kolom(z,c,rr) is not None}
            for c in range(3):
                for a in range(4):
                    x=X0(c)+a
                    if x not in tx: n+=1; O.append(((varen(),gereed(n%4))[n%3==1],x,y-1,0,-8 if n%3!=1 else -4))
    for o,x,y,dx,dy,*a in O:                                      # a: altijd in het licht (de bel moet je ook in de schemer meteen zien)
        for k in range(STANDEN): K.zet(k,o,x,y,dx,dy,*(a or [None]))
def latei():
    c=C(16,16); c.r(0,2,15,12,AA[4]); c.r(0,3,15,11,AA[1]); c.r(0,3,15,4,AA[0]); c.r(0,9,15,11,AA[2])
    for x,y,s in ((2,3,1),(8,5,1),(14,3,1),(5,9,1),(12,10,1),(14,8,-1)): bladje(c,x,y,GR,s)
    return c
def afmaken(K):
    """de schaduw van de roeden in elke lichtplek"""
    for k in range(STANDEN):
        for z in range(3):
            w,_=licht(z,k)
            if w<0: continue
            x,y=plek(z,w); X,Y=x*P,y*P; a=K.g[k].a; st=np.zeros(a.shape[:2],bool); st[Y:Y+96,X:X+96]=True; st&=(K.xx+K.yy)%32<11      # schuine stralen: één tint lichter
            for R_ in (VL,):
                for i in (1,2): a[st&(a[...,:3]==np.array(R_[i],np.uint8)).all(-1),:3]=R_[i-1]
            K.g[k].shade(X,Y+46,X+95,Y+49,[VL,MUUR]); K.g[k].shade(X+46,Y,X+49,Y+95,[VL,MUUR])
def ruw(K,uit,k=0,s=1):
    """beeld vóór het omzetten naar tegels"""
    c=C(W*P,H*P); c.a=K.g[k].a.copy()
    for v,x,y,o,l in sorted(K.ob[k],key=lambda t:t[0]): c.at(o,x,y)
    Image.fromarray(c.a).convert('RGB').resize((W*P*s,H*P*s),0).save(uit)
def beeld(K,uit,k=0,s=1): Image.fromarray(K.beeld.reshape(STANDEN,H*P,W*P,3)[k]).resize((W*P*s,H*P*s),0).save(uit)
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D,vast,md,TW=teken(); aankleden(K,D,vast,md,TW); afmaken(K); pad,hen,ok=controle(K,D)
    if len(sys.argv)>1: [ruw(K,f'{sys.argv[1]}/ruw{k}.png',k) for k in range(STANDEN)]
    K.bouw(U)
    K.klaar(U,**{k:v for k,v in D.items() if k!='merken'},pad=pad,hendel=hen,luiken=[[plek(z,w) for w in range(q['n'])] for z,q in enumerate(ZALEN)],zalen=[OY[z] for z in range(4)])
    beeld(K,UIT+'zaal.png',0,2)
    v=K.beeld.reshape(STANDEN,H*P,W*P,3); y0=HL*P; o=Image.new('RGB',(W*P*4+24,H*P-y0)); [o.paste(Image.fromarray(v[k,y0:]),(k*(W*P+8),0)) for k in range(4)]; o.save(UIT+'standen.png')      # per luik (zaal 1 heeft er twee, zaal 2 drie)
    if len(sys.argv)>1: [beeld(K,f'{sys.argv[1]}/stand{k}.png',k) for k in range(STANDEN)]
