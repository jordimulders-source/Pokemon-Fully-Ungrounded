"""Bouwdoos voor de binnenkant van gebouwen (27 dec): kamers in elke vorm, vloeren, wanden, licht door de ramen en meubels als volume in de kijkhoek van Emerald (ruimtelijk.py).
Een kamer is een plattegrond in tekst ('.' vloer, '=' verhoogde vloer, 'r' voorkant van die verhoging, 's' trap ernaar, 'm' uitgang met mat, spatie niets) plus een lijst meubels.
Meerdere kamers worden samen omgezet (`set_maken`), dan delen ze tegels en paletten. De kamers zelf: binnen_r1.py. Vel met alle meubels: python3 binnen.py uit.png"""
import sys
from gyms import *
import gba
from gymzaal import kleuren_delen
from spel import MBN
P=16
WOL=hx('fff0f8','f0d0e0','d8a8c8','a878a0','503058'); DONKERH=hx('c08858','986040','704030','502830','301828'); LICHTH=hx('ffe8b8','f0c888','d0a060','a07048','583038')
SNEEUW=hx('ffffff','e0f0f8','b8d8f0','88a8d0','404870'); METAAL=hx('f8f8f8','d0d8e0','a0a8b8','687088','303850'); ZWARTM=hx('8890a8','585c78','404060','282840','181828')
ZT=hx('ffffff','f0e8f4','ccbcdc','9c8cb8','483868'); VUUR=hx('fffff0','fff088','ffb030','f06020','a02020'); KRIST=hx('fff0f0','ffc8c8','f89898','d06880','703858'); PIEK=hx('ffffff','d8e8f8','98b8e0','6888c0','404878')
# ---------------------------------------------------------------- volumes
class V(Toneel):
    """toneel voor een meubel van w bij d pixels op de vloer en h hoog; y=0 is de achterrand, y=d de voorrand"""
    def __init__(s,w,d,h): super().__init__(w+2,d+h+2,d+h+2); s.w,s.dp,s.h=w,d,h
    def _st(s,stof):
        def f(q):
            o=stof(q) if stof else 0; v=np.where((q.ny>.6)&(q.nz<.5),.55,0)
            return (o[0]+v,*o[1:]) if isinstance(o,tuple) else o+v
        return f
    def doos(s,x0,x1,y0,y1,z0,z1,R,stof=None,**k): s.zet(doos(x0+1,x1+1,y0+s.h+1,y1+s.h+1,z0,z1),s._st(stof),R,x=(x0,x1+2),z=(z0,z1),**k)
    def cil(s,cx,cy,rx,ry,z0,z1,R,stof=None,**k): s.zet(cil(cx+1,cy+s.h+1,rx,ry,z0,z1),stof,R,x=(cx-rx,cx+rx+2),z=(z0,z1),**k)
    def bol(s,cx,cy,cz,rx,ry,rz,R,stof=None,**k): s.zet(bol(cx+1,cy+s.h+1,cz,rx,ry,rz),stof,R,x=(cx-rx,cx+rx+2),z=(max(0,cz-rz),cz+rz),**k)
    def draai(s,cx,cy,r,z0,z1,R,stof=None,plat=.6,**k): s.zet(draai(cx+1,cy+s.h+1,r,z0,z1,plat),stof,R,z=(z0,z1),**k)
    def buis(s,PT,r,R,stof=None,**k): f,X,Z=kabel([(p[0]+1,p[1]+s.h+1,*p[2:]) for p in PT],r); s.zet(f,stof,R,x=X,z=Z,**k)
    def af(s,uit=None,slag=36):
        c=s.teken(slag=slag); c.outline(uit or ZWARTM[4]); return c                       # randje past: canvas is rondom 1 px ruimer
def rij(q): return np.floor(q).astype(int)
def nerf(q):
    """houten planken: naden op het bovenblad, nerf op de voorkant"""
    x,y,z=rij(q.x),rij(q.y),rij(q.z); return np.where(q.nz>.6,np.where((y%5==0),.8,np.where((x*3+y*7)%23<2,.7,0)),np.where((z*5+x//3)%11==0,.6,0))
# ---------------------------------------------------------------- meubels: elk geeft een canvas; de onderrand staat op de voorrand van de cel
def tafel(w=2,R=HOUT,op=None,kleed=None,rond=False,h=11):
    n=w*16-4; v=V(n,16,h)
    if rond:
        v.cil(n/2,9,3,2.4,0,h-3,R); v.cil(n/2,9,6,4,0,2,R); v.cil(n/2,8.5,n/2-.5,7.6,h-3,h,R,nerf)
    else:
        for x in (1,n-4): v.doos(x,x+3,12,15,0,h-3,R); v.doos(x,x+3,2,5,0,h-3,R)
        v.doos(0,n,0,16,h-3,h,R,nerf)
    c=v.af()
    if kleed:                                                    # loper over het midden met een stukje over de rand
        a=n//2-5; c.r(a,1,a+11,18,kleed[1]); c.r(a,1,a,18,kleed[3]); c.r(a+11,1,a+11,18,kleed[3]); c.r(a+1,16,a+10,18,kleed[2]); [c.p(a+1+i,19,kleed[3]) for i in range(0,10,2)]
        for y in range(2,16,4): [c.p(a+5+i,y+j,kleed[0]) for i,j in ((0,0),(1,0),(-1,1),(2,1),(0,2),(1,2))]
    for o,x,y in op or (): c.at(o,x,y-o.h)
    return c
def bovenop(c,*op):
    """zet kleine spullen op een meubel; canvas groeit naar boven mee: (o,x,y) met y = onderrand gemeten vanaf de bovenkant van het meubel"""
    e=max([0]+[o.h-y for o,x,y in op]); u=C(c.w,c.h+e); u.at(c,0,e)
    for o,x,y in op: u.at(o,x,y+e-o.h)
    return u
def kruk(R=HOUT,K=ROOD):
    v=V(12,10,8)
    for x,y in ((2,2),(8,2),(2,7),(8,7)): v.doos(x,x+2,y,y+2,0,5,R)
    v.cil(6,5.5,5.6,4.4,5,8,K,lambda q:np.where((q.nz>.6)&(np.hypot(q.x-7,(q.y-14.5)*1.3)<2),-.8,0)); return v.af()
def stoel(R=HOUT,K=ROOD):
    """stoel met smalle spijlenrug en een bredere zitting die naar voren komt"""
    c=C(16,26)
    for x in (2,12): c.r(x,19,x+1,24,R[2]); c.r(x,19,x,24,R[1])
    for x in (3,11): c.r(x,2,x+1,12,R[1]); c.r(x+1,2,x+1,12,R[2])
    c.r(3,1,12,4,R[1]); c.r(3,1,12,1,R[0]); c.r(3,4,12,4,R[2]); c.r(5,5,10,12,R[4]); [c.r(x,5,x,12,R[2]) for x in (6,9)]
    c.r(1,12,14,17,K[1]); c.r(2,12,13,13,K[0]); c.r(1,17,14,17,K[2]); c.r(1,18,14,19,R[1]); c.r(1,20,14,20,R[3]); c.r(0,12,0,20,ZWARTM[4]); c.r(15,12,15,20,ZWARTM[4]); c.r(1,11,4,11,ZWARTM[4]); c.r(11,11,14,11,ZWARTM[4]); c.outline(ZWARTM[4]); return c
def bank(w=2,K=ROOD,R=HOUT):
    """zitbank van voren gezien"""
    n=w*16-2; v=V(n,13,17); st=lambda q:np.where((rij(q.x)%16==0)&(q.ny>.4)|(rij(q.x)%16==0)&(q.nz>.6),1.2,0)
    v.doos(1,n-1,0,4,0,17,K,st); v.doos(2,n-2,3,12,0,8,K,st); v.doos(0,4,1,13,0,11,K); v.doos(n-4,n,1,13,0,11,K); v.doos(0,n,1,13,0,2,R); return v.af()
def kast(w=2,R=HOUT,wat='boeken',h=30,seed=1):
    """open kast tegen de wand; wat: boeken, borden, potten, wol, kruiden, winkel"""
    n=w*16-2; v=V(n,9,h); v.doos(0,n,0,9,0,h,R,nerf); c=v.af(); r=random.Random(seed); K=[ROOD,BLW,OKER,TURK,ROZE,KALK]; pl=(h-4)//3 if h>26 else (h-4)//2; k=(h-2)//(pl+1); y=c.h-3
    for i in range(k):
        t=y-pl; c.r(3,t,n-2,y,R[4]); c.r(3,t,n-2,t+1,DONKERH[3])
        x=4
        while x<n-3:
            if wat=='boeken':
                b=r.choice((2,3,3)); h_=r.randrange(pl-3,pl); q=r.choice(K); 
                if x+b>n-2: break
                if r.random()<.13: x+=2; continue
                c.r(x,y-h_+1,x+b-1,y,q[1]); c.r(x,y-h_+1,x,y,q[0]); c.r(x,y-h_//2,x+b-1,y-h_//2,q[3]); x+=b
            elif wat=='borden':
                q=K[(x//7+i)%4]
                if x+6>n-2: break
                if i%2==0: 
                    for a,b_ in ((1,0),(0,1),(0,2),(0,3),(0,4),(1,5)): c.r(x+a,y-b_,x+5-a,y-b_,q[1] if b_>1 else q[2])
                    c.r(x+2,y-3,x+3,y-2,KALK[0]); x+=7
                else: c.r(x,y-3,x+4,y,q[1]); c.r(x,y,x+4,y,q[2]); c.r(x+1,y-3,x+3,y-3,q[3]); c.p(x+5,y-2,q[2]); c.p(x+5,y-1,q[2]); x+=7
            elif wat=='wol':
                q=[ROOD,OKER,TURK,ROZE,BLW,WOL,BLAD][(x//8+i*3)%7]
                if x+7>n-2: break
                for b_,a in enumerate((1,0,0,0,0,1)): c.r(x+a,y-b_,x+6-a,y-b_,q[1])
                for a in range(0,6,2): c.p(x+a+1,y-1-a//2,q[2]); c.p(x+a,y-4+a//2,q[0]); 
                c.r(x+1,y,x+5,y,q[2]); x+=8
            else:
                q=[TEJA,OKER,TURK,KLEI][(x//8+i)%4] if wat=='potten' else [BLAD,ROOD,OKER,PAARS][(x//8+i)%4]
                if x+6>n-2: break
                if wat=='potten': 
                    for b_,a in enumerate((1,0,0,0,1,2,1)): b_<pl and c.r(x+a,y-b_,x+6-a,y-b_,q[1] if b_!=2 else q[3]); 
                    c.p(x+1,y-3,q[0]); c.p(x+6,y-3,q[2]); c.p(x+6,y-1,q[2])
                else: c.r(x,y-5,x+5,y,GLAS[1]); c.r(x+1,y-4,x+4,y-1,q[1]); c.p(x+1,y-4,q[0]); c.r(x+1,y-1,x+4,y-1,q[2]); c.r(x+1,y-6,x+4,y-6,HOUT[1])
                x+=8
        y=t-2
    return c
def bed(K=ROOD,R=HOUT,B=OKER,w=16):
    v=V(w,30,14); v.doos(0,w,0,2,0,13,R,nerf); v.doos(0,w,28,30,0,8,R,nerf); v.doos(1,w-1,1,29,0,6,KALK)
    v.doos(1,w-1,11,29,5,8,K,lambda q:(np.where(q.nz>.6,0,0),[K,B,KALK],np.where((rij(q.y)%8<2)&(q.nz>.6),1,np.where((rij(q.y)%8==5)&(rij(q.x)%4<2)&(q.nz>.6),2,0))))
    v.bol(w/2,6.5,7.5,w/2-3,3.6,2.8,KALK); return v.af()
def plant(soort='palm',Kp=TEJA):
    """grote kamerplant in een pot"""
    v=V(24,14,34); v.draai(12,8,lambda z:4.2+z*.22,0,9,Kp,lambda q:np.where((rij(q.z)==4)&(q.ny>0),-.9,0),plat=.62); v.cil(12,8,6.4,4,8,10,Kp); v.cil(12,8,5,3,10,10.4,AARDE)
    if soort=='palm':
        for i,(a,z,l) in enumerate(((0,27,11),(.9,25,11),(2.2,25,11),(3.14,27,11),(4,19,10),(5.4,19,10),(1.57,30,6),(4.7,20,8))):
            x,y=math.cos(a)*l,math.sin(a)*l*.5; v.buis([(12,8,10,1),(12+x*.45,8+y*.5,z,1.8),(12+x*.8,8+y*.9,z-1.5,2.2),(12+x,8+y,z-7,.7)],1.6,BLAD,lambda q:np.where(rij(q.x+q.y)%3==0,.7,0),schaduw=False)
    elif soort=='cactus':
        rb=lambda q:np.where(rij(q.x)%3==0,.9,0); v.buis([(12,8,9),(12,8,27)],4,BLAD,rb); v.buis([(12,8,16),(5,8,17),(5,8,23)],2.3,BLAD,rb); v.buis([(12,8,13),(19,8,14),(19,8,19)],2.3,BLAD,rb); v.bol(12,8,31.5,2.4,2,1.8,ROZE)
    elif soort=='bloem':
        for x,y,z in ((8,7,15),(16,7,15),(12,10,14),(12,5,18)): v.bol(x,y,z,5,3.6,4.4,BLAD)
        for x,y,z,K in ((7,9,18,ROOD),(12,11,17,GOUD),(17,9,18,ROZE),(9,6,22,GOUD),(15,6,22,ROOD)): v.bol(x,y,z,2.2,1.8,2,K,schaduw=False)
    elif soort=='blad':
        for a,z,l in ((.3,22,9),(1.2,17,9),(2,17,9),(2.8,22,9),(4.2,28,6),(5.2,28,6)):
            x,y=math.cos(a)*l,math.sin(a)*l*.45; v.buis([(12,8,10,.8),(12+x*.7,8+y*.6,z-3,.8)],1,BLAD); v.bol(12+x*.85,8+y,z,4.4,2.4,3.9,BLAD,lambda q,X=12+x*.85+1:np.where(abs(q.x-X)<.8,1,0),schaduw=False)
    return v.af()
def krat(R=LICHTH,wat=None):
    v=V(15,13,10); v.doos(0,15,0,13,0,10,R,lambda q:np.where((q.ny>.6)&((rij(q.z)%5==0)),1.2,np.where(q.nz>.6,np.where((q.y<v.h+3)|(q.y>v.h+12)|(q.x<3)|(q.x>14),0,9),0))); c=v.af()
    if wat:
        for i,(x,y) in enumerate(((3,3),(7,2),(11,3),(4,7),(8,6),(12,7))): q=wat[i%len(wat)]; c.r(x-1,y,x+1,y+2,q[1]); c.p(x,y-1,q[1]); c.p(x-1,y,q[0]); c.p(x+1,y+2,q[2]); c.p(x-2,y+1,q[4]); c.p(x+2,y+1,q[4]); c.p(x,y+3,q[3])
    return c
def ton(R=HOUT):
    """vat met een dicht deksel"""
    c=C(18,28)
    for y in range(6,27):
        u=(y-16)/10.5; b=8-1.6*u*u; k=2.6*math.sqrt(max(0,1))
        for x in range(18):
            i=x-8.5
            if abs(i)>b: continue
            bodem=23.4+3*math.sqrt(max(0,1-(i/7)**2)) if abs(i)<7 else 23.4
            if y>bodem: continue
            t=0 if i<-b+2.2 else 1 if i<1 else 2 if i<b-2 else 3; q=y-2.4*math.sqrt(max(0,1-(i/8)**2)); band=9<=q<10.6 or 17.4<=q<19
            c.p(x,y,METAAL[min(3,t+1)] if band else R[min(3,t+(1 if x in(4,8,12) else 0))])
    for y in range(1,11):
        for x in range(1,17):
            d=math.hypot((x-8.5)/7,(y-5.5)/4.6)
            if d<=1: c.p(x,y,R[0] if d>.78 else R[4] if d>.64 else LICHTH[2] if x in(6,11) else LICHTH[1])
    c.outline(ZWARTM[4]); return c
def mand(R=LICHTH,wat=(ROOD,TURK,OKER)):
    """lage gevlochten mand met bollen wol; de bollen los getekend, elk met een eigen rand"""
    v=V(16,12,7); v.draai(8,6.5,lambda z:5.6+z*.3,0,7,R,lambda q:np.where((rij(q.x)//2+rij(q.z)//2)%2==0,.8,.1),plat=.72); m=v.af(); c=C(18,m.h+4); c.at(m,0,4); w=(wat*2)
    for (x,y),K in zip(((3,2),(9,1),(1,6),(6,6),(11,6)),w[:5] if len(w)>4 else w+w):
        for j in range(6):
            for i in range(6):
                e=i in(0,5) and j in(0,5); r=i in(0,5) or j in(0,5)
                if not e: c.p(x+i,y+j,K[4] if r else K[0] if i+j<4 and j<2 else K[2] if (i+2*j)%4==1 or j==4 else K[1])
    for x in range(1,17): y=m.h+4-1-7-1+(1 if 3<x<14 else 0); 
    return c
def kruik(R=TEJA,B=KALK,h=17):
    v=V(14,11,h); r=lambda z:np.interp(z/h,[0,.15,.42,.7,.84,1],[3.2,4.6,6.6,4.2,2.8,4.2]); v.draai(7,5.8,r,0,h,R,lambda q:(np.where(q.nz>.8,np.where(np.hypot(q.x-8,(q.y-h-6.8)*1.5)<2.6,9,0),0),[R,B],np.where((q.nz<.8)&((rij(q.z)==int(h*.35))|(rij(q.z)==int(h*.5))|((rij(q.z)==int(h*.35)+2)&(rij(q.x)%3==0))),1,0)),plat=.72); return v.af()
def haard(w=3,R=STEEN,h=46):
    """open haard van ruwe steen, vuur erin; het vuur is los getekend"""
    n=w*16-2; v=V(n,14,h); st=lambda q:np.where((q.ny>.5)&((rij(q.z)%7==0)|((rij(q.x)+(rij(q.z)//7%2)*5)%11==0)),1.3,np.where((rij(q.x)*7+rij(q.z)*3)%29<3,.5,0)); a,b=n/2-11,n/2+11
    v.doos(4,n-4,0,8,28,h,R,st); v.doos(0,n,0,13,24,28,HOUT,nerf); v.doos(1,a,1,12,0,24,R,st); v.doos(b,n-1,1,12,0,24,R,st); v.doos(a,b,0,4,0,24,ZWARTM,lambda q:1.5); v.doos(1,n-1,1,12,19,24,R,st); v.doos(0,n,8,14,0,2,R); c=v.af(); x=n//2+1; vuur(c,x,c.h-5); return c
def vuur(c,x,yb):
    for i,(X,h) in enumerate(((-7,4),(-6,7),(-5,9),(-4,8),(-3,11),(-2,13),(-1,12),(0,14),(1,13),(2,11),(3,12),(4,10),(5,8),(6,9),(7,5))):
        for j in range(h): t=j/h+abs(X)/11; c.p(x+X,yb-j,VUUR[1] if t<.38 else VUUR[2] if t<.75 else VUUR[3])
    for i in range(-8,9): c.p(x+i,yb+1,DONKERH[2 if i%5 else 0]); c.p(x+i,yb+2,DONKERH[3]); 
    for i in range(-5,6): c.p(x+i,yb,VUUR[0] if abs(i)<3 else VUUR[1])
def oven(R=KLEI):
    """horno: ronde lemen oven met gloed"""
    v=V(30,20,27); v.bol(15,10,7,14.5,9.6,18,R,lambda q:np.where((rij(q.x)*5+rij(q.z)*9)%37<2,.6,0)); v.doos(0,30,2,20,0,6,R); v.cil(20,6,3,2.4,18,27,R); c=v.af(); x,y=15,c.h-7
    for j in range(13):
        k=int(math.sqrt(max(0,1-(j/12.5)**2))*7)
        for i in range(-k,k+1): c.p(x+i,y-j,R[4] if abs(i)==k or j==12 else ZWARTM[4] if j>8 else VUUR[3] if j>5-abs(i)//3 else VUUR[2] if j>2-abs(i)//3 else VUUR[1])
    for i in range(-8,9,1): c.p(x+i,y+1,R[0])
    return c
def houtstapel_(w=1,n=3):
    """gekloofd hout: bovenop zie je de stammen liggen, ervoor de kopse kanten; alleen hele blokken"""
    m=(w*16-2)//7; B=m*7; c=C(B+2,n*7+11)
    for i in range(m):
        for x in range(7): c.r(1+i*7+x,1,1+i*7+x,9,HOUT[(3,1,0,0,1,2,3)[x]])
    for k in range(n):
        for i in range(m):
            X,Y=1+i*7,9+k*7+1-(k==0)
            for j in range(7):
                for a in range(7):
                    d=math.hypot(a-3,j-3); c.p(X+a,Y+j,DONKERH[4] if d>3.4 else HOUT[2] if d>2.4 else LICHTH[2] if d<.9 else LICHTH[0] if a+j<5 else LICHTH[1])
    c.a[c.h-1]=0; c.outline(ZWARTM[4]); c.r(0,c.h-2,B+1,c.h-2,ZWARTM[4]); return c
def lampion(R=GOUD):
    v=V(12,8,14); v.bol(6,4,6,5.6,3.6,5.6,R,lambda q:np.where(rij(q.x)%4==0,.8,-.4)); v.doos(4,8,2.5,5.5,11,13,HOUT); return v.af()
def staandelamp(K=OKER,R=METAAL):
    v=V(16,10,34); v.cil(8,6,5,3.4,0,2,R); v.cil(8,6,1.2,1,2,24,R); v.draai(8,6,lambda z:7.6-(z-22)*.32,22,33,K,lambda q:np.where(rij(q.z)==23,1,-.5),plat=.6); return v.af()
def weefstoel():
    """staand weefgetouw, 3 bij 1: bovenaan de draden, onderaan het doek dat al af is"""
    v=V(46,12,38)
    for x in (0,42): v.doos(x,x+4,3,8,0,38,HOUT,nerf); v.doos(x,x+4,0,12,0,3,HOUT)
    v.buis([(0,5,34),(46,5,34)],2.4,HOUT); v.buis([(0,5,8),(46,5,8)],2.6,HOUT); v.doos(5,41,4.5,5.5,9,33,KALK,lambda q:1); c=v.af(); y1=c.h-1-8-6; x0,x1=6,41; m=y1-13
    for x in range(x0,x1+1):
        for y in range(y1-21,m): c.p(x,y,KALK[1] if x%2 else KALK[3])
        for y in range(m,y1+1):
            j=y1-y; b=j//5; K=[ROOD,OKER,TURK][b%3]; q=(x-x0)%8; k=K[1]
            if j%5==0: k=K[3]
            elif b%3==0 and abs(q-3.5)+abs(j%5-2.5)<2: k=KALK[0]
            elif b%3==2 and (q+j)%4==0: k=GOUD[1]
            c.p(x,y,k)
    c.r(x0-3,m-3,x1+3,m-2,HOUT[0]); c.r(x0-3,m-1,x1+3,m-1,HOUT[3]); return c
def naaimachine():
    c=tafel(2,HOUT); v=V(20,8,13); v.doos(0,20,0,8,0,2.5,ZWARTM); v.doos(14,18,2,6,2,12,ZWARTM); v.doos(3,18,2,6,8,12,ZWARTM); v.doos(3,6,2.5,5.5,4,8,ZWARTM); v.cil(18.6,4,1.4,3,5,10,METAAL); o=v.af(); o.r(8,10,12,10,GOUD[1]); c=bovenop(c,(o,5,15)); y=c.h-14; c.r(1,y-3,10,y+5,ROZE[4]); c.r(2,y-2,9,y+4,ROZE[1]); c.r(2,y+4,9,y+4,ROZE[3]); c.r(2,y,9,y,GOUD[1]); return c
def spiegel_():
    """kaptafel met lampjes rond de spiegel"""
    v=V(30,12,36); v.doos(0,30,0,12,0,12,ROZE,lambda q:np.where((q.ny>.6)&((rij(q.x)==15)|(rij(q.z)==6)),1.2,0)); v.doos(3,27,0,3,12,36,GOUD); c=v.af(); a=c.h-22
    for y in range(a-20,a-1):
        for x in range(7,26): c.p(x,y,GLAS[0] if 9<=(x+y)%22<12 else GLAS[1] if (x+y)%22<14 else GLAS[2])
    c.r(7,a-21,25,a-21,GOUD[4]); c.r(7,a-1,25,a-1,GOUD[4]); c.r(6,a-20,6,a-2,GOUD[4]); c.r(26,a-20,26,a-2,GOUD[4])
    for y in range(a-20,a,6): [ (c.r(x,y,x+1,y+1,WIT)) for x in (4,27)]
    for x in range(8,26,6): c.r(x,a-23,x+1,a-22,WIT)
    for x,K in ((5,ROOD),(9,TURK),(23,PAARS)): c.r(x,a+2,x+2,a+6,K[1]); c.r(x,a+2,x+2,a+2,K[0]); c.r(x,a+7,x+2,a+7,K[3]); c.p(x+1,a+1,GOUD[2])
    return c
def pop(K=ROZE,A=GOUD,B=TURK):
    """paspop met carnavalskostuum: waaier van veren achter de schouders, lijfje, brede rok en een kroon"""
    c=C(34,46); X=17; vz=(K,A,B)
    def veer(a,l,R):
        dx,dy=math.cos(a),-math.sin(a)
        for t in range(6,l+1):
            br=1.2+2.2*math.sin(min(1,(t-4)/(l-3))*2.6)
            for u in np.arange(-br-1,br+1.1,.5): x,y=round(X-.5+dx*t-dy*u),round(20+dy*t+dx*u); c.p(x,y,R[4] if abs(u)>br else R[0] if abs(u)<.4 else R[1] if u<0 else R[2])
        x,y=round(X-.5+dx*(l-1)),round(20+dy*(l-1)); c.r(x-1,y-1,x+1,y+1,R[3]); c.p(x,y,R[0])
    for i in (0,8,1,7,2,6,3,5,4): veer(math.pi*(-.06+.14*i),(15,16,17,18,19,18,17,16,15)[i],vz[i%3])
    v=V(24,14,28); v.cil(12,7,7,4.4,0,2,DONKERH); v.cil(12,7,1.6,1.2,2,8,DONKERH); v.draai(12,7,lambda z:np.interp(z,[5,6,14,15,19,20],[9.5,10,4,3.2,4.6,3]),5,20,K,lambda q:(np.where(((rij(q.x)+rij(q.z)//3)%4==0)&(q.z<14),.9,.2),[K,A],np.where((rij(q.z)==5)|(rij(q.z)==14)|(rij(q.z)==9),1,0)),plat=.6); v.bol(12,7,23.5,3.4,2.6,3.6,LICHTH); v.cil(12,7,3.8,2.8,25,27,A); o=v.af(); c.at(o,X-o.w//2,c.h-o.h); return c
def trom(K=ROOD,h=15,r=7.6):
    n=int(r*2+1); v=V(n,int(r*1.3)+2,h); v.cil(n/2,r*.65+1,r,r*.62,0,h,K,lambda q:(np.where((q.nz<.5)&((rij(q.x)+rij(q.z))%6==0),-1,0)*(q.nz<.5),[K,KALK,METAAL],np.where(q.nz>.6,1,np.where((rij(q.z)<2)|(rij(q.z)>=h-2),2,0)))); return v.af()
def trommels(): 
    a,b,d=trom(ROOD,17,8),trom(TURK,12,6),trom(OKER,14,5); c=C(32,40); c.at(a,0,c.h-a.h-7); c.at(d,18,c.h-d.h-9); c.at(b,14,c.h-b.h); return c
def zoutkorrel(q):
    x,y,z=rij(q.x),rij(q.y),rij(q.z); return np.where(q.nz>.6,np.where((x*7+y*5)%31<5,1,np.where((x+2*y)%17==0,1.7,0)),np.where((z%8==0)|((x+(z//8)*5)%11==0),1.4,np.where((x*5+z*3)%13<2,.6,.3)))
def zoutbed(K=ROOD): 
    v=V(16,30,15); v.doos(0,16,0,30,0,7,ZT,zoutkorrel); v.doos(0,16,0,3,0,14,ZT,zoutkorrel); v.doos(1,15,10,29,6,9,K,lambda q:(np.zeros(len(q.x)),[K,OKER,KALK],np.where((rij(q.y)%8<2)&(q.nz>.6),1,np.where((rij(q.y)%8==5)&(rij(q.x)%4<2)&(q.nz>.6),2,0)))); v.bol(8,6.5,8.5,5,3.2,2.6,KALK); return v.af()
def zoutblok(w=1,h=9,d=14): v=V(w*16-2,d,h); v.doos(0,w*16-2,0,d,0,h,ZT,zoutkorrel); return v.af()
def zouttafel(kaars=True): v=V(28,16,10); v.doos(7,21,3,14,0,6,ZT,zoutkorrel); v.cil(14,8,13.8,8,5,10,ZT,zoutkorrel); return v.af()
def kristal_(K=KRIST,h=26):
    v=V(22,13,h); 
    for x,y,r,hh,s in ((11,6,4.2,h,0),(5,7,3,h*.62,-3),(17,7,3,h*.7,3),(9,10,2.4,h*.4,-1.5),(15,10,2.2,h*.34,1.5)): v.zet(punt(x+1,y+v.h+1,r,hh,s,0),None,K)
    return v.af()
def lamp_zout(): v=V(12,9,17); v.cil(6,5,5.4,3.6,0,3,HOUT); v.bol(6,5,8,4.6,3.2,8,GLOED,lambda q:np.where((rij(q.x)+rij(q.z)*2)%7==0,.5,-.6)); return v.af()
def boomstam(h=66):
    """een levende stam dwars door de kamer; voet 3x2, gaat boven door het dak"""
    v=V(52,30,h); b=lambda q:np.where((rij(q.x+np.sin(q.z*.12)*3)%6==0),1.0,np.where((rij(q.x*3+q.z)%13==0),.5,0)); v.draai(26,14,lambda z:14+9*np.exp(-z/6),0,h+30,DONKERH,b,plat=.6)
    for a,l in ((.35,25),(1.1,23),(2.1,23),(2.8,25)): x,y=math.cos(a)*l,math.sin(a)*l*.6; v.buis([(26+x*.45,14+y*.5,6,4),(26+x*.8,14+y*.85,2.5,3),(26+x,14+y,0,1.4)],3,DONKERH,b)
    for x,z,r in ((33,22,5),(37,28,4),(17,34,4.6),(14,40,3.6)): v.zet(min_(bol(x+1,v.h+1+21,z,r,r*.8,2.4),doos(0,60,0,300,0,z-1)),None,OKER)
    c=v.af(); c=_kap(c,v.dp+h); 
    for x,y,n in ((20,8,14),(31,3,10),(23,2,7)): liaan(c,x,y,n)
    return c
def _kap(c,h): u=C(c.w,h); u.a[:]=c.a[c.h-h:]; return u
def liaan(c,x,y,n):
    for j in range(n): c.p(x+(j//5)%2,y+j,BLAD[3]); (j%4==1) and [c.p(x-1,y+j,BLAD[1]),c.p(x-2,y+j,BLAD[2])]; (j%4==3) and [c.p(x+2,y+j,BLAD[1]),c.p(x+3,y+j,BLAD[2])]
def hangmat(K=TURK,B=GOUD):
    """hangmat tussen twee palen, voet 3x1"""
    v=V(48,14,28)
    for x in (2,46): v.buis([(x,6,0),(x,6,28)],2,HOUT)
    st=lambda q:(np.zeros(len(q.x)),[K,B,KALK],np.where(rij(q.x)%8<2,1,np.where(rij(q.x)%8==5,2,0)))
    f=lambda x,y,z:np.maximum(np.maximum(np.abs(z-(10+((x-25)/20)**2*13))-1.6,np.abs(y-(v.h+7))-6.5*np.sqrt(np.clip(1-((x-25)/21)**2,0,1))),np.abs(x-25)-20); v.zet(f,st,K)
    v.buis([(3,6,25),(7,6,20)],.8,KALK); v.buis([(45,6,25),(41,6,20)],.8,KALK); v.bol(13,6,17,4,3,2.6,KALK); return v.af()
def toonbank(cellen,R=KALK,B=ROOD,bol_=False,d=14):
    """balie: blad met een gekleurde voorkant; cellen breed, 1 diep"""
    n=cellen*16; v=V(n-2,d,13); v.doos(0,n-2,0,d,11,13,R,lambda q:np.where((q.nz>.6)&((q.y<v.h+3.5)|(q.y>v.h+d-1)|(q.x<4)|(q.x>n-3)),0,np.where(q.nz>.6,.9+.9*((rij(q.x)*3+rij(q.y)*7)%29<2),0))); v.doos(1,n-3,1,d-2,0,11,B,lambda q:(np.zeros(len(q.x)),[B,HOUT],np.where(rij(q.z)<2,1,0))); c=v.af(); weave_=c.h-9
    for x in range(2,n-2):
        q=(x-n//2)%8 if 8<=x<n-8 else 0; c.p(x,weave_,GOUD[1]); c.p(x,weave_+4,GOUD[1]); (q in (3,4,5)) and c.p(x,weave_+2,WIT); q==4 and [c.p(x,weave_+1,WIT),c.p(x,weave_+3,WIT)]
    if bol_: kogel(c,n//2,c.h-1,6)
    return c
def heler():
    """machine die Pokémon geneest: zes plekken onder glas, met een scherm erboven"""
    v=V(30,14,32); v.doos(0,30,0,14,0,12,METAAL,lambda q:np.where((q.ny>.6)&(rij(q.z)==6),1,0)); v.doos(3,27,0,4,12,32,METAAL); c=v.af(); y=c.h-14-12
    for i in range(6): X,Y=5+(i%3)*9,y+2+(i//3)*5; c.r(X,Y,X+4,Y+3,ROOD[1]); c.r(X,Y+2,X+4,Y+3,WIT); c.p(X,Y,ROOD[0]); c.r(X+1,Y-1,X+3,Y-1,ROOD[1]); c.r(X-1,Y,X-1,Y+3,METAAL[3]); c.r(X+5,Y,X+5,Y+3,METAAL[3]); c.r(X,Y+4,X+4,Y+4,METAAL[3])
    c.r(6,3,25,14,GLAS[4]); c.r(7,4,24,13,TURK[3]); 
    for x in range(7,25): h=[8,8,8,8,7,5,8,11,8,8,8,8,8,6,10,8,8,8][x-7]; c.p(x,h,TURK[0]); c.p(x,h+1,TURK[1])
    c.r(4,c.h-5,7,c.h-4,TURK[1]); c.r(10,c.h-5,13,c.h-4,GOUD[1]); c.r(20,c.h-5,26,c.h-4,ROOD[1]); return c
def pc_():
    v=V(14,13,30); v.doos(0,14,0,13,0,12,METAAL); v.doos(1,13,1,7,12,30,KALK); c=v.af(); y=4; c.r(3,y,13,y+10,BLW[4]); c.r(4,y+1,12,y+9,BLW[2])
    for i,k in enumerate((8,5,7,4)): c.r(5,y+2+i*2,4+k,y+2+i*2,BLW[0])
    c.r(3,c.h-22,13,c.h-17,ZWARTM[2]); [c.p(x,yy,METAAL[0]) for x in range(4,13,2) for yy in (c.h-21,c.h-19)]; c.r(4,c.h-7,12,c.h-7,METAAL[3]); c.p(12,c.h-10,ROOD[1]); return c
def koffie():
    v=V(14,13,27); v.doos(0,14,0,13,0,12,HOUT,nerf); v.doos(1,13,1,9,12,27,ROOD); c=v.af(); c.r(5,9,11,15,ZWARTM[4]); c.r(6,12,9,15,KALK[0]); c.p(10,13,KALK[1]); c.r(6,12,9,12,HOUT[3]); c.r(7,9,8,10,METAAL[0]); c.r(5,5,6,6,GOUD[1]); c.r(9,5,11,6,TURK[1]); return c
def tijdschriften():
    v=V(28,14,9); v.doos(1,27,1,13,0,6,HOUT,nerf); v.doos(0,28,0,14,6,9,LICHTH,nerf); c=v.af()
    for x,y,K in ((4,3,ROOD),(15,5,BLW)): c.r(x,y,x+7,y+7,K[1]); c.r(x,y,x+7,y,K[0]); c.r(x,y+7,x+7,y+7,K[3]); c.r(x+1,y+2,x+6,y+3,KALK[0]); c.r(x+2,y+5,x+5,y+5,GOUD[1])
    return c
def ketel():
    c=C(14,12); [c.r(2-(j in(5,6,7)),j,11+(j in(5,6,7)),j,ROOD[1]) for j in range(3,10)]; c.r(2,9,11,9,ROOD[3]); c.r(3,4,4,6,ROOD[0]); c.r(5,2,8,2,ROOD[2]); c.r(6,1,7,1,GOUD[1]); c.r(12,4,12,6,ROOD[2]); c.outline(ZWARTM[4]); return c
def mok(K=TURK): c=C(8,7); c.r(1,2,5,5,K[1]); c.r(1,5,5,5,K[2]); c.r(1,1,5,1,DONKERH[2]); c.p(6,3,K[2]); c.p(6,4,K[2]); c.r(1,2,1,4,K[0]); c.outline(ZWARTM[4]); return c
def schaal(wat=(ROOD,OKER,BLAD),K=TURK):
    c=C(16,11); 
    for i,(x,y) in enumerate(((3,4),(7,3),(11,4),(5,2),(9,2))): q=wat[i%len(wat)]; c.r(x-1,y-1,x+2,y+2,q[1]); c.p(x-1,y-1,q[0]); c.p(x+2,y+2,q[2]); c.r(x-1,y+2,x+1,y+2,q[2])
    for j,a in enumerate((1,1,2,3)): c.r(a,6+j,14-a,6+j,K[1] if j<2 else K[2])
    c.outline(ZWARTM[4]); return c
def sneeuwbol():
    """een Snow Globe op de schoorsteen"""
    c=C(12,13)
    for y in range(10):
        for x in range(10):
            d=math.hypot(x-4.5,y-4.5)
            if d<4.9: c.p(x+1,y+1,SNEEUW[0] if y>6 or (x,y) in ((3,2),(6,3),(2,5),(6,1)) else GLAS[1] if x+y<6 else GLAS[2])
    c.r(5,4,6,7,BLAD[2]); c.r(4,6,7,7,BLAD[2]); c.r(3,10,8,11,HOUT[1]); c.r(3,11,8,11,HOUT[3]); c.outline(ZWARTM[4]); return c
def skis():
    c=C(14,30)
    for x,K in ((3,ROOD),(9,BLW)): c.r(x,2,x+2,28,K[1]); c.r(x,2,x,28,K[0]); c.r(x+2,3,x+2,28,K[2]); c.r(x,12,x+2,14,GOUD[1]); c.p(x+1,1,K[1]); c.r(x,26,x+2,28,K[3])
    c.outline(ZWARTM[4]); return c
def knuffel(K=ROZE): 
    v=V(12,8,13); v.bol(6,5,4,4.6,3,4.2,K); v.bol(6,5,9,4,3,3.6,K); v.bol(2.8,5,12,1.6,1.4,1.8,K); v.bol(9.2,5,12,1.6,1.4,1.8,K); v.bol(1.8,6,5,1.8,1.6,2,K); v.bol(10.2,6,5,1.8,1.6,2,K); v.bol(3.4,7,1.8,2.2,1.8,1.8,K); v.bol(8.6,7,1.8,2.2,1.8,1.8,K); c=v.af(); y=6; c.p(5,y+1,ZWARTM[4]); c.p(9,y+1,ZWARTM[4]); c.p(7,y+3,ZWARTM[4]); return c
# ---------------------------------------------------------------- aan de wand (32 px hoog; y vanaf de bovenkant van de wand)
def raam_(w=22,h=20,R=HOUT,uit='lucht',gord=None):
    """raam met uitzicht: lucht, bergen, sneeuw, zee, jungle, zout"""
    c=C(w+6,h+5); c.r(0,0,w+5,h+4,R[4]); c.r(1,1,w+4,h+1,R[1]); c.r(1,1,w+4,1,R[0]); c.r(0,h+1,w+5,h+3,R[0]); c.r(0,h+3,w+5,h+3,R[2]); r=random.Random(3)
    for y in range(h-2):
        for x in range(w):
            t=y/(h-2); k=BLW[0] if t>.55 else BLW[1]
            if uit=='bergen': 
                m=h*.34+abs(((x+3)%17)-8)*.95; k=PIEK[0] if y>=m and y<m+4-(x%3==0) else (PIEK[2] if (x+3)%17<8 else PIEK[3]) if y>=m else k; k=ICH if y>h-6 and (ICH:=GRAS[1 if x%5 else 2]) else k
            elif uit=='zee': k=GLAS[0] if y==int(h*.5) else (BLW[2] if (x*3+y*5)%17>1 else GLAS[0]) if y>h*.5 else k; k=OKER[0] if y>h-5 else k
            elif uit=='zout': k=KALK[0] if y>h*.55 else k; k=ZOUTB[2] if y>h*.55 and (x+2*y)%9==0 else k; k=PAARS[1] if h*.4<y<=h*.55 and (x*2+3)%13>3+(h*.55-y)*1.4 else k
            elif uit=='sneeuw': k=SNEEUW[1] if y<h*.6 else SNEEUW[0]; k=PIEK[2] if h*.3+abs((x%15)-7)*.8<y<h*.6 else k; k=SNEEUW[0] if r.random()<.08 else k
            elif uit=='jungle': q=(x*5+y*3)%11; k=BLAD[2] if (y+[0,1,2,1][x//3%4])%6<3 else BLAD[3]; k=BLAD[1] if q==0 else k; k=GRAS[0] if y<4+[0,2,1,3,1][x//4%5] else k
            c.p(x+3,y+3,k)
    m=(w+6)//2; c.r(m-1,2,m,h,R[1]); c.r(m,2,m,h,R[2]); c.r(2,2,2,h,R[4]); c.r(w+3,2,w+3,h,R[4]); c.r(2,2,w+3,2,R[4])
    if gord:
        for j in range(2,h+1):
            a=6 if j<h*.55 else 4 if j<h*.62 else 5
            for i in range(a): t=1 if i%3==0 else 2 if i%3==1 else 0; c.p(1+i,j,gord[t]); c.p(w+4-i,j,gord[t])
            c.p(1+a,j,gord[4]); c.p(w+4-a,j,gord[4])
        for x in range(0,w+6): c.r(x,0,x,4 if x%6 in(2,3) else 3,gord[1 if x%6<3 else 2]); c.p(x,5 if x%6 in(2,3) else 4,gord[4])
    return c
def wandkleed(w=28,h=20,A=ROOD,B=TURK,D=GOUD):
    c=C(w+4,h+6); c.r(0,1,w+3,2,HOUT[1]); c.r(0,3,w+3,3,HOUT[4]); m=w//2
    for y in range(h):
        for x in range(w):
            d=abs(x-m+.5)+abs(y-h/2+.5)*1.3; k=A[1]; b=min(y,h-1-y); k=D[1] if b==2 else B[2] if b in(0,1) else k; 
            if b>3: k=WIT if d<2 else A[3] if d<4 else D[1] if d<6 else B[1] if d<9 else B[3] if d<10 else A[1] if (x//2+y//2)%4 else A[2]
            c.p(x+2,y+4,k)
    for x in range(0,w,2): c.p(x+2,h+4,D[2])
    c.r(1,4,1,h+3,A[4]); c.r(w+2,4,w+2,h+3,A[4]); return c
def schilderij(w=16,h=14,wat='berg'):
    c=C(w,h); c.r(0,0,w-1,h-1,GOUD[4]); c.r(1,1,w-2,h-2,GOUD[2]); c.r(1,1,w-2,1,GOUD[1]); c.r(3,3,w-4,h-4,BLW[0])
    for x in range(3,w-3):
        m=5+abs(x-w//2)//(1 if wat=='berg' else 9)
        for y in range(3,h-3):
            if wat=='berg' and y>=m: c.p(x,y,WIT if y<m+2 else PAARS[2])
            if wat=='zon' and y>h//2: c.p(x,y,ROOD[2])
            if wat=='zon' and math.hypot(x-w/2+.5,y-h/2)<3 and y<=h//2: c.p(x,y,GOUD[1])
            if wat=='bol': c.p(x,y,TURK[1])
    if wat=='bol': kogel(c,w//2,h//2+4,4)
    return c
def slingers(n,seed=0,K=(ROOD,GOUD,TURK,ROZE,BLW)):
    """vlaggetjes, n cellen breed"""
    c=C(n*16,13)
    for x in range(n*16): y=int(3*math.sin((x%32)/32*math.pi)); c.p(x,y,ZWARTM[4])
    for i in range(n*2):
        q=K[(i+seed)%len(K)]; x=i*8+1; y=int(3*math.sin(((x+2)%32)/32*math.pi))+1
        for j in range(6): a=j//2; c.r(x+a,y+j,x+5-a,y+j,q[1]); c.p(x+a,y+j,q[0]); c.p(x+5-a,y+j,q[2])
        c.r(x+2,y+6,x+3,y+6,q[4])
    return c
def plank(w=1,op=()):
    n=w*16; c=C(n,18); c.r(0,13,n-1,14,HOUT[0]); c.r(0,15,n-1,15,HOUT[2]); c.r(0,16,n-1,16,HOUT[4]); c.r(2,16,3,17,HOUT[3]); c.r(n-4,16,n-3,17,HOUT[3])
    for o,x in op: c.at(o,x,13-o.h)
    return c
def hangplant(K=TEJA):
    c=C(16,24); c.r(7,0,7,5,HOUT[4]); 
    for j in range(5): c.r(3+j//2,8+j,12-j//2,8+j,K[1] if j<3 else K[2]); 
    for x,n in ((2,10),(4,14),(7,9),(10,15),(13,11)): 
        for j in range(n): c.p(x+(j//4)%2,6+j,BLAD[2]); j%3==0 and c.p(x+1,6+j,BLAD[1]); j%3==1 and c.p(x-1,6+j,BLAD[1])
    c.r(3,5,12,7,BLAD[1]); c.r(4,4,11,4,BLAD[0]); [c.p(x,7,BLAD[3]) for x in range(3,13,3)]; c.outline(BLAD[4]); return c
def scherm(w=44,h=22):
    """groot scherm met de kaart van Sielo"""
    c=C(w,h); c.r(0,0,w-1,h-1,ZWARTM[4]); c.r(1,1,w-2,h-2,METAAL[2]); c.r(1,1,w-2,1,METAAL[0]); c.r(3,3,w-4,h-4,BLW[3]); r=random.Random(4)
    for y in range(4,h-4):
        for x in range(5,w-5):
            d=((x-w*.45)/(w*.27))**2+((y-h*.5)/(h*.36))**2+.35*math.sin(x*.7)+.25*math.cos(y*1.1+x*.3); 
            if d<.8: c.p(x,y,BLAD[1] if d<.45 else BLAD[2])
    for x,y in ((.4,.4),(.5,.6),(.34,.62),(.56,.35)): X,Y=int(w*x),int(h*y); c.r(X,Y,X+1,Y+1,ROOD[1])
    c.r(w-10,5,w-6,6,GLAS[1]); c.r(w-10,8,w-7,9,GOUD[1]); return c
def koord(w,dingen):
    """touw langs de wand waar iets aan hangt"""
    n=w*16; c=C(n,20)
    for x in range(n): c.p(x,1+(1 if 3<x%16<13 else 0),ZWARTM[4])
    for i in range(n//8): 
        q=dingen[i%len(dingen)]; x=i*8+1; c.r(x,3,x+4,12,q[1]); c.r(x,3,x,12,q[0]); c.r(x+4,3,x+4,12,q[2]); [c.p(x+k,y,q[2]) for y in range(5,12,3) for k in(1,3)]; c.r(x+1,13,x+3,14,q[3]); c.r(x+1,2,x+3,3,HOUT[1]); c.r(x-1,3,x-1,12,q[4]); c.r(x+5,3,x+5,12,q[4]); c.r(x,13,x,13,q[4]); c.p(x+4,13,q[4]); c.r(x+1,15,x+3,15,q[4])
    return c
# ---------------------------------------------------------------- vloerkleden (vlak op de grond)
def aguayo(w,h,A=ROOD,B=TURK,D=GOUD):
    """geweven kleed in banen, w x h cellen"""
    W,H=w*16-2,h*16-4; c=C(W+2,H+4)
    for y in range(H):
        for x in range(W):
            q=(x-W//2)%16; e=min(y,H-1-y); r=y%16; k=A[1]
            if r in(0,7): k=D[1]
            elif r in(1,6): k=B[2]
            elif 2<=r<=5: k=WIT if abs(q-7.5)+abs(r-3.5)*1.6<2.6 else B[1]
            elif r in(10,11,12) and abs(q-7.5)-abs(r-11)*2 in(1.5,2.5,3.5): k=D[1]
            elif r in(10,11,12) and q in(0,15): k=ROZE[0]
            if e==0 or min(x,W-1-x)==0: k=A[3]
            elif min(x,W-1-x)==1: k=A[2]
            c.p(x+1,y+2,k)
    for x in range(1,W,2): c.p(x+1,0,D[1]); c.p(x+1,1,D[1]); c.p(x+1,H+2,D[2]); c.p(x+1,H+3,D[2])
    return c
def rondkleed(w,h,K=(ROOD,KALK,TURK)):
    c=C(w*16,h*16)
    for y in range(c.h):
        for x in range(c.w):
            d=math.hypot((x-c.w/2+.5)/(c.w/2),(y-c.h/2+.5)/(c.h/2))
            if d<1: n=int((1-d)*c.h/2/5); q=K[n%len(K)]; f=(1-d)*c.h/2%5; c.p(x,y,q[3] if d>1-2.4/c.h else q[2] if f<1 else q[1])
    return c
def golf(w,h):
    """golven zoals de stoep van Copacabana; herhaalt per 32x16"""
    c=C(w*16,h*16)
    for y in range(c.h):
        for x in range(c.w): k=int((y+3.4*math.sin(x/32*2*math.pi))%16<8); c.p(x,y,KALK[0] if k else ZWARTM[2])
    return c
# ---------------------------------------------------------------- vloeren en wanden als patroon (index 0 licht .. 4 rand)
def planken(b=8,l=32,s=1):
    t=np.ones((32,32),int); r=random.Random(s)
    for y in range(32):
        n=y//b; o=(n*13)%l
        for x in range(32):
            i=(x+o)%l
            if y%b==b-1: t[y,x]=2
            elif i==0: t[y,x]=2
            elif y%b==0: t[y,x]=0 if (x*7+n*5)%9<7 else 1
    for _ in range(12): x,y,k=r.randrange(26),r.randrange(4)*b+r.randrange(2,b-2),r.randrange(2,6); t[y,x:x+k]=2
    return t
def tegels_(n=16,motief=True):
    t=np.ones((n*2,n*2),int)
    for y in range(n*2):
        for x in range(n*2):
            i,j=x%n,y%n; t[y,x]=2 if i==n-1 or j==n-1 else 0 if i==0 or j==0 else 1
            if motief and abs(i-n/2+1)+abs(j-n/2+1)<3: t[y,x]=0 if (x//n+y//n)%2 else 2
    return t
def keitjes(): return np.array([0,1,1,2,3])[pircatex(32,32,8,4)]
def blokken(h=8,b=16,s=2):
    """metselwerk van grote blokken"""
    t=np.ones((32,32),int); r=random.Random(s)
    for y in range(32):
        n=y//h
        for x in range(32):
            i=(x+(n%2)*b//2)%b; j=y%h; t[y,x]=3 if j==h-1 or i==b-1 else 0 if j==0 or i==0 else 1
    for _ in range(14): x,y=r.randrange(29),r.randrange(30); 
    return t
def pleister(s=1):
    t=np.ones((32,32),int); r=random.Random(s)
    for _ in range(9): x,y=r.randrange(28),r.randrange(3,30); t[y,x:x+r.choice((2,3,4))]=r.choice((0,2,2))
    return t
def stammen(b=8):
    t=np.zeros((32,32),int); r=random.Random(5)
    for y in range(32):
        j=y%b; t[y]=[0,0,1,1,2,2,3,4][j] if b==8 else 1
    for _ in range(9): x,y=r.randrange(27),r.randrange(4)*b+r.randrange(1,5); t[y,x:x+r.randrange(2,6)]+=1
    return np.minimum(t,4)
def latten():
    t=np.ones((32,32),int)
    for x in range(32): t[:,x]=[0,1,1,1,1,1,2,3][x%8]
    r=random.Random(2)
    for _ in range(10): x,y=r.randrange(4)*8+r.randrange(2,5),r.randrange(26); t[y:y+r.randrange(2,6),x]=2
    return t
# ---------------------------------------------------------------- de kamer
class Kamer:
    """plan: rijen tekst. vloer/wand/hoog = (patroon,reeks). lambriz = (hoogte,reeks,patroon) onderste deel van de wand. buiten = tekenfunctie voor wat er om de kamer ligt (anders zwart)"""
    def __init__(s,naam,plan,vloer,wand,rand=KALK,hoog=None,lambriz=None,plint=HOUT,buiten=None,titel=''):
        b=max(map(len,plan)); s.naam=naam; s.titel=titel; s.plan=[r.ljust(b) for r in plan]; s.H=len(plan)+4; s.W=b+2; s.g=C(s.W*P,s.H*P); s.b=C(s.W*P,s.H*P); s.dicht=np.ones((s.H,s.W),bool); s.gedrag=np.zeros((s.H,s.W),int); s.ob=[]; s.licht=np.zeros((s.H*P,s.W*P),int); s.npc=[]; s.achter=[]        # achter: dichte cellen waar iemand achter een balie staat
        s.vloer,s.wand,s.rand,s.hoog,s.lam,s.plint,s.buiten=vloer,wand,rand,hoog or vloer,lambriz,plint,buiten; s.op=[]; s.muur=[]; s.mat=None
        k=np.full((s.H,s.W),' ')
        for y,r in enumerate(s.plan):
            for x,q in enumerate(r): k[y+3,x+1]=q
        s.k=k; s.dicht[np.isin(k,list('.=sm'))]=False
        for y,x in zip(*np.nonzero(k=='m')): s.gedrag[y,x]=MBN['MB_SOUTH_ARROW_WARP']; s.mat=(x,y)
    def ding(s,o,x,y,w=1,d=1,dx=0,dy=0,dicht=True,sch=True,voor=None):
        """voorwerp op cellen x..x+w-1, voorste rij y, d rijen diep (alles in cellen van het plan)"""
        X,Y=x+1,y+3
        if w==1 and o.w>18 and not dx: dx=4*((s.k[Y,X-1]==' ')-(s.k[Y,X+1]==' '))      # brede plant naast de muur: iets de kamer in
        s.ob.append((Y*P+P+dy,X*P+w*8-o.w//2+dx,Y*P+P-o.h+dy+1,o,sch,(w,d))); 
        if dicht: s.dicht[Y-d+1:Y+1,X:X+w]=True
    def gloedt(s,x,y,rx,ry):
        """warme lichtplek op de vloer (vuur, lamp), midden in cel (x,y)"""
        yy,xx=np.mgrid[0:s.H*P,0:s.W*P]; d=((xx-(x+1.5)*P)/rx)**2+((yy-(y+3)*P)/ry)**2; s.licht[d<1]=-1
    def aan(s,o,x,y=4,dx=0): s.muur.append((o,(x+1)*P+dx,y))      # x in cellen, y px vanaf de bovenkant van de wand; rij = de wand boven de vloer op die kolom
    def kleed(s,o,x,y,dx=0,dy=0): s.op.append((o,(x+1)*P+dx,(y+3)*P+dy))
    def straal(s,x,y,w=22,l=40,sch=.35):
        """zonlicht door een raam: schuine baan op de vloer, vanaf cel (x,y)"""
        X,Y=(x+1)*P,(y+3)*P
        for j in range(l):
            a=int(X+j*sch); s.licht[Y+j,a:a+w]-=1; m=a+w//2; s.licht[Y+j,m-1:m+1]+=1
            if j%20 in(18,19): s.licht[Y+j,a:a+w]=0
    def teken(s):
        H,W=s.H*P,s.W*P; yy,xx=np.mgrid[0:H,0:W]; K=np.kron(s.k,np.ones((P,P),int)) if 0 else np.repeat(np.repeat(s.k,P,0),P,1); vl=np.isin(s.k,list('.=srm')); g=s.g.a
        def verf(m,t,R,extra=0):
            h,w=t.shape; q=np.clip(t[yy[m]%h,xx[m]%w]+(extra[m] if isinstance(extra,np.ndarray) else extra),0,4); g[m,:3]=np.array([tuple(c)[:3] for c in R],np.uint8)[q]; g[m,3]=255
        wand=np.zeros((s.H,s.W),bool)
        for y in range(2,s.H):
            for x in range(s.W):
                if vl[y,x] and not vl[y-1,x] and s.k[y,x]!='m': wand[y-2:y,x]=True
        wand&=~vl; s.wandm=wand; wp=np.repeat(np.repeat(wand,P,0),P,1); vp=np.repeat(np.repeat(vl,P,0),P,1); 
        if s.buiten: s.buiten(s,~(wp|vp))
        verf(wp,*s.wand)
        for x in range(s.W):                                    # per kolom: lijst, lambrisering, plint
            for y in range(s.H-1):
                if wand[y,x] and not wand[y+1,x]:
                    yb=y*P+P; x0=x*P; h=2 if wand[y-1,x] else 1; top=yb-32; c=s.g
                    if s.lam:
                        n,R,t=s.lam; m=np.zeros((H,W),bool); m[yb-n:yb,x0:x0+P]=True; verf(m,t,R); c.r(x0,yb-n,x0+15,yb-n,R[0]); c.r(x0,yb-n-1,x0+15,yb-n-1,R[4])
                    c.r(x0,yb-4,x0+15,yb-4,s.plint[0]); c.r(x0,yb-3,x0+15,yb-2,s.plint[1]); c.r(x0,yb-1,x0+15,yb-1,s.plint[4])
                    m=np.zeros((H,W),bool); m[top:top+3,x0:x0+P]=True; verf(m,s.wand[0]*0+3,s.wand[1])       # schaduw onder de rand
        for o,X,y in s.muur:
            x=X//P; rijen=[q for q in range(s.H-1) if wand[q,min(s.W-1,(X+o.w//2)//P)] and not wand[q+1,min(s.W-1,(X+o.w//2)//P)]]; assert rijen,('geen wand',s.naam,X//P-1); s.g.at(o,X,(rijen[0]-1)*P+y)
        # vloer met schaduw langs de wand en van de meubels, en licht
        e=np.zeros((H,W),int)
        for o,X,Y in s.op: pass
        for y in range(s.H):
            for x in range(s.W):
                if vl[y,x] and wand[y-1,x]: e[y*P:y*P+5,x*P:x*P+P]=1
                if vl[y,x] and not vl[y,x-1]: e[y*P:y*P+P,x*P:x*P+3]=1
        for yb,X,Y,o,sch,(w,d) in s.ob:
            if sch: a=o.a[...,3]>0; q=np.flatnonzero(a[-10:].any(0)); x0,x1=X+q[0],X+q[-1]; dd=min(d*P-3,14 if d==1 else 40); e[yb-dd+2:yb+2,x0+2:x1+5]=1
        e=np.where((e==0),s.licht,1); s.e=e
        for t,(pat,R) in (('.sm',s.vloer),('=',s.hoog)): verf(np.isin(K,list(t)),pat,R,e)
        for o,X,Y in s.op:                                       # kleden: krijgen dezelfde schaduw als de vloer
            c2=C(o.w,o.h); c2.a[:]=o.a; m=(e[Y:Y+o.h,X:X+o.w]>0)&(o.a[...,3]>0); 
            t={r[i]:r[i+1] for r in ALLR+[GOUD,PAARS,KALK] for i in range(3)}
            for j,i in zip(*np.nonzero(m)): q=tuple(int(v) for v in o.a[j,i,:3]); q in t and c2.p(i,j,t[q])
            s.g.at(c2,X,Y)
        c=s.g
        for y in range(s.H):
            for x in range(s.W):
                X,Y=x*P,y*P; q=s.k[y,x]; R=s.hoog[1]; U=s.rand
                if q=='r': m=np.zeros((H,W),bool); m[Y:Y+P,X:X+P]=True; verf(m,s.vloer[0],s.vloer[1],np.where(m,1,0)); c.r(X,Y,X+15,Y+1,R[0]); c.r(X,Y+2,X+15,Y+2,R[4]); c.r(X,Y+3,X+15,Y+10,R[2]); [c.r(X+i,Y+3,X+i,Y+10,R[3]) for i in (7,15)]; c.r(X,Y+11,X+15,Y+11,R[4])
                if q=='s':
                    for j in range(4): c.r(X,Y+j*4,X+15,Y+j*4+1,R[0]); c.r(X,Y+j*4+2,X+15,Y+j*4+2,R[2]); c.r(X,Y+j*4+3,X+15,Y+j*4+3,R[3])
                    s.k[y,x-1]!='s' and c.r(X,Y,X,Y+15,R[4]); s.k[y,x+1]!='s' and c.r(X+15,Y,X+15,Y+15,R[4])
                if q=='m':                                       # uitgang: mat met de vaste geweven band
                    c.r(X,Y,X+15,Y+15,ROOD[1]); 
                    for j,k in ((0,ROOD[4]),(1,GOUD[1]),(2,GOUD[1]),(3,ROOD[3]),(11,ROOD[3]),(12,GOUD[1]),(13,GOUD[1]),(14,ROOD[3]),(15,ROOD[4])): c.r(X,Y+j,X+15,Y+j,k)
                    for i in (3,11): [c.p(X+i+a,Y+7+b,WIT) for a,b in ((0,-2),(-1,-1),(0,-1),(1,-1),(-2,0),(-1,0),(0,0),(1,0),(2,0),(-1,1),(0,1),(1,1),(0,2))]
        # rand om de kamer: dikke bovenkant van de muren
        bin_=wp|vp; n=6; d=np.zeros((H,W),int)+99
        a=np.pad(bin_,n)
        for j in range(-n,n+1):
            for i in range(-n,n+1): q=a[n+j:n+j+H,n+i:n+i+W]; d[q&~bin_]=np.minimum(d[q&~bin_],max(abs(i),abs(j)))
        for q,kl in ((1,U[4]),(2,U[2]),(3,U[1]),(4,U[1]),(5,U[0]),(6,U[4])): z=d==q; g[z,:3]=kl; g[z,3]=255
        g[g[...,3]==0]=(0,0,0,255)
        for v,X,Y,o,_,_ in sorted(s.ob,key=lambda t:t[0]): s.b.at(o,X,Y)
        s.over=(s.b.a[...,3]>0).reshape(s.H,P,s.W,P).any((1,3))&~s.dicht
        for x,y in s.achter: s.over[y+3,x+1]=True
        return s
def bereik(k):
    """welke cellen haalt de speler vanaf de mat"""
    z={k.mat}; q=[k.mat]
    while q:
        x,y=q.pop()
        for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=a<k.W and 0<=b<k.H and not k.dicht[b,a] and (a,b) not in z: z.add((a,b)); q.append((a,b))
    return z
def set_maken(naam,kamers,uit,log=print):
    """kamers onder elkaar op één vel, samen omgezet naar tegels; schrijft per kamer <naam>.bin en geeft de beelden zoals de GBA ze toont"""
    W=max(k.W for k in kamers); G=np.zeros((sum(k.H for k in kamers)*P,W*P,4),np.uint8); G[...,3]=255; B=np.zeros_like(G); ov=np.zeros((G.shape[0]//P,W),bool); dg=np.ones_like(ov); ge=np.zeros(ov.shape,int); y=0
    for k in kamers: k.teken(); k.y=y; h=k.H; G[y*P:(y+h)*P,:k.W*P]=k.g.a; B[y*P:(y+h)*P,:k.W*P]=k.b.a; ov[y:y+h,:k.W]=k.over; dg[y:y+h,:k.W]=k.dicht; ge[y:y+h,:k.W]=k.gedrag; y+=h
    for A in (G,B):                                             # alle donkere randen: twee tinten in plaats van twintig
        for R in ALLR+[ROOD,GOUD,PAARS,WOL,DONKERH,LICHTH,VUUR,KRIST,AARDE,ADO]:
            if R in (STEEN,GLAS,BLAD,GRAS,BLW,TURK,KALK) : continue
            A[(A[...,:3]==np.array(R[4],np.uint8)).all(-1)&(A[...,3]>0),:3]=(72,40,56)
        for R in (STEEN,GLAS,BLW,TURK,KALK,SNEEUW,METAAL,PIEK,ZT,ZOUTB): A[(A[...,:3]==np.array(R[4],np.uint8)).all(-1)&(A[...,3]>0),:3]=(64,56,88)
    kleuren_delen(G,B,naam,log=log); import os; os.makedirs(uit,exist_ok=True); gba.PROEF=400; r=gba.compileer(G,B,uit,naam,ov,log,ge); o,bo=gba.render(uit); mp=np.fromfile(uit+'/map.bin','<u2').reshape(ov.shape)
    for k in kamers:
        s=slice(k.y*P,(k.y+k.H)*P); k.beeld=o[s,:k.W*P].copy(); k.boven=bo[s,:k.W*P]; k.kaart=(mp[k.y:k.y+k.H,:k.W]|k.dicht.astype('<u2')<<10|3<<12).astype('<u2'); k.kaart.tofile(f'{uit}/{k.naam}.bin'); z=bereik(k); los=[(x-1,y-3) for y,x in zip(*np.nonzero(~k.dicht)) if (x,y) not in z]; los and log('  ',k.naam,'onbereikbaar',los)
    return r
def poppen(k):
    """beeld met de mensen erin, achter wat vóór hen hoort te staan"""
    im=k.beeld.copy()
    for n,x,y,ri in k.npc:
        a=np.array(Image.open(REPO+f'graphics/object_events/pics/people/{n}.png').convert('RGBA')) if 0 else None; q=Image.open(REPO+f'graphics/object_events/pics/{n if "/" in n else "people/"+n}.png'); ix=np.array(q); pal=np.array(q.getpalette()).reshape(-1,3); h=q.height; b=16 if h==32 else h; f=ix[:, {0:0,1:1,2:2,3:2}[ri]*b:][:, :b]; f=f[:,::-1] if ri==3 else f
        X,Y=(x+1)*P+8-b//2,(y+3)*P+P-h; m=f>0; t=im[Y:Y+h,X:X+b]; bo=k.boven[Y:Y+h,X:X+b]; t[m&~bo]=pal[f[m&~bo]]
    return im
MEUBELS=dict(tafel=lambda:tafel(2,kleed=ROOD),rond=lambda:tafel(2,rond=True),kruk=kruk,stoel=stoel,bank=bank,boeken=kast,borden=lambda:kast(wat='borden'),potten=lambda:kast(wat='potten'),wol=lambda:kast(wat='wol'),kruiden=lambda:kast(1,wat='kruiden'),bed=bed,palm=plant,cactus=lambda:plant('cactus'),bloem=lambda:plant('bloem',TURK),blad=lambda:plant('blad',BLW),krat=lambda:krat(wat=[ROOD,OKER]),ton=ton,mand=mand,kruik=kruik,haard=haard,oven=oven,hout=lambda:houtstapel_(2),lampion=lampion,lamp=staandelamp,weefstoel=weefstoel,naai=naaimachine,kaptafel=spiegel_,pop=pop,pop2=lambda:pop(TURK,ROZE,GOUD),trommels=trommels,zoutbed=zoutbed,zoutblok=zoutblok,zouttafel=zouttafel,kristal=kristal_,zoutlamp=lamp_zout,stam=boomstam,hangmat=hangmat,balie=lambda:toonbank(4,bol_=True),heler=heler,pc=pc_,koffie=koffie,tijdschriften=tijdschriften,ketel=ketel,mok=mok,schaal=schaal,sneeuwbol=sneeuwbol,skis=skis,knuffel=knuffel,raam=lambda:raam_(uit='bergen',gord=ROOD),raamzee=lambda:raam_(uit='zee',gord=TURK),raamsneeuw=lambda:raam_(uit='sneeuw'),raamjungle=lambda:raam_(uit='jungle'),raamzout=lambda:raam_(uit='zout'),wandkleed=wandkleed,schilderij=schilderij,slingers=lambda:slingers(3),hangplant=hangplant,scherm=scherm,koord=lambda:koord(3,[ROOD,OKER,TURK]))
def bal_(w=3,h=3):
    """grote Poké Ball in de vloer gelegd"""
    c=C(w*16,h*16)
    for y in range(c.h):
        for x in range(c.w):
            i,j=x-c.w/2+.5,(y-c.h/2+.5)*c.w/c.h; d=math.hypot(i,j)/(c.w/2)
            if d<1: e=2.6/(c.w/2); q=ROOD[1] if j<0 else KALK[0]; q=ROOD[4] if d>1-e or abs(j)<1.8 and d>.28 or .28<d<.28+e else q; q=KALK[0] if d<.28 else q; q=ROOD[2] if j<0 and .84<d<1-e else KALK[2] if j>0 and .84<d<1-e else q; c.p(x,y,q)
    return c
def jungle_(s,m):
    """bladerdak rond een kamer: ronde kruinen, naadloos per 32 px"""
    H,W=m.shape; yy,xx=np.nonzero(m); t=np.zeros((32,32),int)+4
    for cx,cy,r in ((8,6,9),(24,2,8),(0,16,8),(16,14,9),(28,18,8),(8,25,9),(22,28,9)):
        for y in range(-r,r+1):
            for x in range(-r,r+1):
                d=math.hypot(x,y*1.15)+[0,.9,0,-.7][(x*3+y*5)%4]
                if d<r: t[(cy+y)%32,(cx+x)%32]=3 if d>r-1.6 else 0 if x+y<-r*.75 and (x+y*2)%3 else 1 if x+y<0 else 2
    R=hx('409050','307048','205040','183838','102028'); s.g.a[yy,xx,:3]=np.array(R,np.uint8)[t[yy%32,xx%32]]; s.g.a[yy,xx,3]=255
def kroon(w=84,h=40):
    """bladeren waar de stam door het dak gaat"""
    v=V(w,12,h)
    for x,z,r in ((12,14,11),(30,20,14),(52,21,14),(70,14,11),(22,9,9),(42,11,10),(60,9,9)): v.bol(x,6+(z<12)*4,z,r,5,r*.8,BLAD,lambda q:np.where((rij(q.x)*3+rij(q.z)*5)%11<3,.9,0)+np.where((rij(q.x)*5+rij(q.z)*2)%13<2,-.8,0))
    return v.af(BLAD[4])
def bel(): c=C(9,8); c.r(1,6,7,6,METAAL[3]); c.r(2,3,6,5,GOUD[1]); c.r(3,2,5,2,GOUD[1]); c.p(4,1,GOUD[2]); c.r(2,5,6,5,GOUD[2]); c.p(3,3,WIT); c.outline(ZWARTM[4]); return c
def blad_ballen():
    """dienblad met drie Poké Balls"""
    c=C(26,10); c.r(1,6,24,8,LICHTH[1]); c.r(1,8,24,8,LICHTH[3]); c.r(1,4,24,5,LICHTH[2]); [(c.r(x-2,2,x+2,7,ROOD[1]),c.r(x-1,1,x+1,1,ROOD[1]),c.r(x-1,2,x,2,ROOD[0]),c.r(x-2,5,x+2,7,WIT),c.r(x-2,4,x+2,4,ZWARTM[4]),c.p(x,4,WIT),c.r(x+2,5,x+2,7,KALK[3])) for x in (5,13,21)]; c.outline(ZWARTM[4]); return c
if __name__=='__main__':
    im=C(560,440); x=y=4; r=0
    for n,f in MEUBELS.items():
        o=f()
        if x+o.w>im.w: x=4; y+=r+6; r=0
        im.at(o,x,y); x+=o.w+6; r=max(r,o.h)
    a=im.a; a[a[...,3]==0]=(*VLO[2],255) if 0 else (208,176,136,255); q=Image.fromarray(a).convert('RGB'); q.resize((q.width*3,q.height*3),0).save(sys.argv[1])
