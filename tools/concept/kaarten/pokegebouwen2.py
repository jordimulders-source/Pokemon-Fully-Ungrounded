"""Ronde 2 van de gebouwen en beelden (Jordi, 26 dec): Sipmate, Ludicolo en Glyptitan opgepoetst, Baltoy en Claydol recht van voren.
Maatstaf = onze gyms: fundering, deur van een cel met kozijn, ramen en ogen ín het oppervlak, contour in de kleur van het deel.
python3 tools/concept/kaarten/pokegebouwen2.py <map> [naam ...]"""
import sys,os
from beeldhouw import *
from pokegebouwen import STEEN,HOUT,DONK,SK,trap,gang,plint,trapband,begroeid
VOET=hx('f8f4e8 e4dccc c4b8ac 988c8c 685c6c 383048'); MAT=hx('e87060 c84848 983040 602038'); TINT=(.90,.70,.48,.27,.11)
def fundering(rx,rz,h=5):
    """lage ronde stoep van natuursteen, zoals onder de gyms"""
    def tex(r,m):
        P,N=r['P'],r['N']; o=np.zeros(m.shape,int); t=m&(N[...,1]>.7); a=np.arctan2(P[...,0]/rx,P[...,2]/rz)*(rx+rz)/2; d=np.hypot(P[...,0]/rx,P[...,2]/rz); o[m&~t]=1; o[m&~t&(a%12<1)]=2; o[t&(np.abs(d-.90)<.012)]=1; o[t&(d>.90)&((a+6)%12<1)]=1; return o
    return Deel(lambda p:(lambda d:np.maximum((d-1)*min(rx,rz),np.abs(p[:,1]-h/2)-h/2)*.8)(np.hypot(p[:,0]/rx,p[:,2]/rz)),VOET,tex,dr=(.75,.45,.25,.1))
def deur(z,b=24,h=34,y=5,R=HOUT,diep=12,tex=None,top=6,mat=MAT):
    """portaal: omlijsting met dikte, drempel, loper en een donkere gang erachter; b = 24 zodat de deur één cel breed leest"""
    return [Deel(min_(poort(0,b+12,h+top,z-diep,z+3,y),poort(0,b,h,-99,99,y)),R,tex,dr=(.8,.5,.3,.1)),Deel(poort(0,b+1,h+.5,z-diep-30,z-diep,y),DONK,dr=(9,9,.2),schaduw=0),
            Deel(doos((0,y,z-diep/2+2),(b/2,1,diep/2+5),.5),mat,loper(b/2),dr=(.6,.3,.1))]
def wijzer(v): v=V(*v); return v/ln(v)
def balken(b,h,y=5):
    """houten kozijn: stijlen, een gebogen latei met sluitblok en pennen"""
    def f(r,m):
        P=r['P']; x,q=np.abs(P[...,0]),P[...,1]-y-h+b/2; z=m&(r['N'][...,2]>.6); d=np.where(q>0,np.hypot(x,q),x)-b/2; o=np.zeros(m.shape,int); o[z&(d>4.4)]=1; o[z&(d<1)]=-1; o[z&(np.abs(q)<.7)]=2; o[z&(q>0)&(np.abs(x-4.5)<.7)]=2; o[z&(q>0)&(x<3.8)]=-1; o[z&(np.abs(q+5)<1)&(np.abs(d-3)<1)]=3; o[z&(np.abs(P[...,1]-y-3)<.7)]=1; return o
    return f
def boogsteen(b,h,y=5):
    """stenen portaal: metselwerk met een krans van wigvormige stenen om de boog"""
    st=stenen(9,7)
    def f(r,m):
        P=r['P']; x,q=P[...,0],P[...,1]-y-h+b/2; o=st(r,m); d=np.hypot(x,np.maximum(q,0)); z=m&(r['N'][...,2]>.6); k=z&(d<b/2+5); a=(np.degrees(np.arctan2(x,q))+18)%36; o[k]=0; o[k&(q>0)&(a<4)]=2; o[k&(q<=0)&(P[...,1]%7<1)]=2; o[k&(d<b/2+1)]=1; o[z&(np.abs(d-b/2-5)<.6)]=2; o[k&(q>0)&(np.abs(x)<3.6)]=-1; return o
    return f
def dekplaat(r,m):
    """bovenvlak met een gegroefde rand"""
    P,o=r['P'],np.zeros(m.shape,int); t=m&(r['N'][...,1]>.7)
    if t.any(): x,z=np.abs(P[...,0]),P[...,2]; b,d=x[t].max(),np.abs(z[t]).max(); o[t&((np.abs(x-b+2.6)<.6)&(np.abs(z)<d-3)|(np.abs(np.abs(z)-d+3.4)<1)&(x<b-2.2))]=1
    return o
def loper(b):
    """geweven loper: lichte rand en ruiten"""
    def f(r,m):
        x,z=np.abs(r['P'][...,0]),r['P'][...,2]; o=np.zeros(m.shape,int); q=np.abs((z+4)%12-6)*.62; o[m&(np.abs(x-q)<.8)]=1; o[m&(np.abs(x-b+2.2)<.6)]=1; return o
    return f
class Vlak:
    """rond raam of oog dat schuin in een oppervlak zit: midden c, richting n (naar buiten)"""
    def __init__(s,c,n): s.c=V(*c); s.n=wijzer(n); s.u=wijzer(np.cross(V(0,1,0),s.n)); s.v=np.cross(s.n,s.u)
    def lok(s,p): q=p-s.c; return q@s.u,q@s.v,q@s.n
    def schijf(s,a,b,d,rd=0):
        """ellipsvormige plak: halve breedte a, halve hoogte b, halve dikte d"""
        def f(p): x,y,z=s.lok(p); return np.maximum((np.hypot(x/a,y/b)-1)*min(a,b),np.abs(z)-d)*.85
        return f
    def kozijn(s,a,b,dik,d):
        g=s.schijf(a-dik,b-dik,d+9); return min_(s.schijf(a,b,d),g)
def ramen(V_,a,b,R,G):
    """raam met kozijn en kruis; geeft delen + schilderfunctie"""
    D=[Deel(V_.kozijn(a,b,2.8,3.4),R,dr=(.85,.55,.3,.1)),Deel(V_.schijf(a-2.4,b-2.4,1),G,dr=(9,9,.0),stil=True)]
    def verf(r,k):
        m=ergens(r,k); x,y,_=V_.lok(r['P']); s=x+y; doe(r,m,G[2]); doe(r,m&(s>-3),G[1]); doe(r,m&(y>b*.45),G[3]); doe(r,m&(np.abs(s-3)<1.6),G[0]); doe(r,m&(np.abs(s-7)<.8),G[0]); X,Y=naar(r); X=X-V_.c[0]; Y=Y-V_.c[1]*CA+V_.c[2]*SA; doe(r,m&((np.abs(X)<1.1)|(np.abs(Y)<1.2)),R[4]); doe(r,m&(X>-1.1)&(X<-.1)&(np.abs(Y)>1.2),R[2])
    return D,verf
# ---- Sipmate
def sipmate():
    R=hx('ecbc88 d09860 ac7044 8c5038 683838 402030'); M=hx('f8f8f8 dcdce4 b0b0c0 7c7c94 505068 302c48'); G=hx('e0f8a0 98d060 58a048 387848 24504c 183040'); T=hx('c8e878 98c458 64984c 406c40 284838'); cy=62
    romp=lambda p: glad(ell((0,cy-7,0),(68,57,56))(p),ell((0,cy+30,0),(47,40,41))(p),26); top=cy+72
    oor=spiegel(buis([(38,cy+42,0),(53,cy+56,0),(57,cy+66,0),(56,cy+77,0)],[15,10,6,1.6]))
    def nerf(r,m):
        """kalebas: lange nerven van steel naar bodem, met korte krasjes"""
        P=r['P']; o=np.zeros(m.shape,int); a=np.arctan2(P[...,0],P[...,2]+1e-6)*60+1.5*np.sin(P[...,1]/9); i=np.floor(a/9); k=a%9; h=(P[...,1]+37*((np.sin(i*2.4)*43758)%1))%46; g=(np.hypot(P[...,0],P[...,1]-cy+4)>16)&(np.abs(P[...,1]-cy)<62)
        o[m&g&(k<1.1)&(h<15)]=1; o[m&g&(k>=1.1)&(k<2.2)&(h<15)]=-1; o[m&g&(k>4)&(k<5.1)&(h>26)&(h<30)]=1; return o
    def mond(p):
        """open lach zoals op de sprite: bovenlip licht gebogen, onderkant rond, tot op de vloer; die is dus de ingang"""
        x,y=p[:,0],p[:,1]; t=39+(x/34)**2*7; return np.maximum(np.maximum((np.hypot(x/34,(y-41)/37)-1)*34,(y-t)*.9),6-p[:,2])*.8
    lip=lambda p: np.maximum(np.maximum(mond(p)-4.4,np.abs(romp(p))-3),-mond(p))
    kom=min_(cil((0,top-10,0),36,13,4),cil((0,top-5,0),29,30))
    D=[Deel(min_(samen(romp,oor,k=9),mond,cil((0,top-8,0),29,40)),R,nerf,dr=TINT),fundering(80,64),Deel(spiegel(ell((67,cy-14,16),(15,21,16))),R,dr=TINT),Deel(spiegel(ell((42,13,46),(19,11,17))),R,dr=TINT),
       Deel(samen(ell((0,cy+7,55),(7.5,15,9)),ell((0,cy-2,60),(13,9.5,10)),k=6),R,dr=TINT),Deel(lip,R,dr=(.8,.5,.3,.12,.04)),Deel(lambda p:np.maximum(romp(p)+13,np.maximum(p[:,1]-54,-p[:,2])),DONK,dr=(9,9,.2),schaduw=0,stil=True),
       Deel(kom,M,lambda r,m:np.where(m&(np.abs(r['P'][...,1]-top+7)<.7)&(r['N'][...,2]>.3),1,0),dr=(.86,.62,.40,.2,.06)),Deel(ell((0,top-6,0),(29.5,7,29.5)),T,cellen(5,5,b=.9),dr=(.8,.5,.3)),
       Deel(buis([(12,top-4,4),(22,top+18,-2),(30,top+30,-4),(50,top+40,-4)],[3.6,3.6,3.8,3.8],3),M,dr=(.78,.5,.32,.15)),Deel(ell((54,top+42,-4),(8,5.4,6)),M,dr=(.78,.5,.32,.15))]
    ram=[]
    for s in (-1,1): v=Vlak((s*29,cy+17,46.5),(s*.46,.18,.86)); d,f=ramen(v,14,15,R,G); ram.append((len(D)+1,f)); D+=d
    D.append(Deel(doos((0,5,44),(10,1,24),.5),MAT,loper(10),dr=(.6,.3,.1)))
    D+=trap(0,30,66,2,2.5,7,VOET)
    r=beeld(192,232,D,fijn=True); 
    for k,f in ram: f(r,k)
    P=r['P']; X,Y=naar(r); q=P.reshape(-1,3); diep=(romp(q)<-2.6).reshape(X.shape)&(mond(q)<1.5).reshape(X.shape)&(P[...,1]<54); k=ergens(r,0)|ergens(r,6)|ergens(r,1); m=diep&k                       # binnen in de mond: donker, met een stuk vloer
    h=Y-Y[m].min(); H_=h[m].max(); doe(r,m,DONK[3]); doe(r,m&(h<H_*.62),DONK[2]); doe(r,m&(h<H_*.42),DONK[1]); doe(r,m&(h<H_*.24),DONK[0]); t=[i for i,d in enumerate(D) if d.R is MAT][0]; l=ergens(r,t); doe(r,l&(P[...,2]<36),MAT[2]); doe(r,l&(P[...,2]<28),MAT[3]); return r
# ---- Ludicolo (gaucho)
def ludicolo():
    R=hx('f4a884 dc7c5c bc5c44 984038 742c38 481c30'); O=hx('d0c484 a89c5c 847c48 645c40 484038 481c30'); S_=hx('fcecb0 ecd080 d0ac64 a88454 742c38 481c30'); BA=R; VT=hx('f8f4e8 e4dccc c4b8ac 988c8c 645c40 481c30'); cy=42; y0=94
    def lokken(b,am,f,h_):
        """haar als losse lokken: elke lok licht links, donker rechts, met een punt eronder"""
        def g(r,m):
            P=r['P']; a=np.arctan2(P[...,0],P[...,2]+4)*56+am*np.sin(P[...,1]/f); i=np.floor(a/b); k=(a%b)/b; o=np.zeros(m.shape,int); o[m&(k<.13)]=2; o[m&(k>.80)]=1; o[m&(k>=.20)&(k<.42)]=-1
            h=(P[...,1]+31*((np.sin(i*7.7)*437.58)%1))%h_; o[m&(k>.55)&(k<.68)&(h<h_*.5)]=1; return o
        return g
    def hoed(r,m):
        P=r['P']; d=np.hypot(P[...,0]/92,P[...,2]/64); a=np.arctan2(P[...,0]/92,P[...,2]/64); o=np.zeros(m.shape,int); N=r['N'][...,1]>.5
        o[m&N&(np.abs(d-.90)<.013)]=1; o[m&N&(np.abs(d-.875)<.012)]=-1; o[m&N&(d<.87)&((d*64)%9<1)&((a*9+np.floor(d*7)*2.1)%2.2<1.3)]=1; return o
    lijf=min_(samen(ell((0,cy-10,0),(64,56,50)),ell((0,cy+20,0),(50,44,44)),k=12),poort(0,26,42,16,90))
    rand=lambda p:(lambda d,h: np.maximum(np.abs(p[:,1]-(y0+h))-3.6,(d-1)*60)*.72)(np.hypot(p[:,0]/92,p[:,2]/64),7*(np.hypot(p[:,0]/92,p[:,2]/64))**3)
    kroon=min_(cil((0,y0,0),43,50,8,33),cil((0,y0+16,0),27,60)); scheur=lambda p:(lambda a:(p[:,1]-(y0+44+4.5*np.sin(a*5+.3)+2.2*np.sin(a*9+1)))*.6)(np.arctan2(p[:,0],p[:,2]))
    def deuk(r,m): P=r['P']; a=np.arctan2(P[...,0],P[...,2])*40; o=np.zeros(m.shape,int); z=m&(r['N'][...,1]<.7); h=(P[...,1]+np.floor(a/13)*17)%40; o[z&(a%13<1.1)&(h<24)]=1; o[z&(a%13>=1.1)&(a%13<2.3)&(h<24)]=-1; return o
    A=[V(50,cy+16,10),V(74,cy-4,20),V(63,cy-25,34)]
    def mouw(r,m):
        """plooien haaks op de arm, dus rond de mouw"""
        P=r['P'].copy(); P[...,0]=np.abs(P[...,0]); o=np.zeros(m.shape,int); s0=0
        for a,b in zip(A,A[1:]):
            d=(b-a); l=np.sqrt(d@d); t=(P-a)@d/l; q=m&((t<=l) if s0==0 else (t>0)); k=(t+s0)%8; o[q]=0; o[q&(k<1.2)]=1; o[q&(k>=1.2)&(k<2.4)]=-1; s0+=l
        return o
    baard=spiegel(samen(buis([(16,47,48),(22,30,53),(23,10,56)],[7,9,6]),buis([(27,46,42),(35,28,46),(36,10,50)],[8,9,5]),k=2))
    D=[Deel(lijf,R,lokken(11,5,13.,34),dr=TINT),fundering(84,66),Deel(en(kroon,scheur),R,deuk,dr=TINT),Deel(rand,R,hoed,dr=(.92,.66,.42,.24,.1)),Deel(cil((0,y0+2,0),45.5,14,2,43),O,groeven('a',9,1.2),dr=TINT),
       Deel(cil((0,y0+16,0),28,7),hx('f8f8a0 f8d048 f09030 bc5c44 742c38'),cellen(9,2,b=1.8),dr=(9,.62,.3,.05)),Deel(samen(ell((0,cy+27,30),(37,24,18)),ell((0,cy+17,42),(35,12,15)),k=6),S_,dr=TINT),
       Deel(spiegel(buis(A,[14,14,12],5)),O,mouw,dr=TINT),Deel(spiegel(ell((53,14,48),(20,13,18))),R,dr=TINT),Deel(baard,BA,lokken(9,4,9.,28),dr=TINT)]
    n=len(D); D+=deur(62,24,36,5,S_[1:],8,balken(24,36),mat=R[1:5]); D+=trap(0,30,68,2,2.5,7,VT); D[1].R=VT
    r=beeld(208,240,D,fijn=True); gang(r,D); X,Y=naar(r); f=ergens(r,6)&~r['rand']; e0=S_[5]
    for s in (-1,1):                                                 # ogen onder een zware wenkbrauw, zoals op de sprite
        a=X*s; e=(np.hypot((a-17)/9,(Y-41)/6.5)<1)&f; doe(r,groei(e)&f,S_[4]); doe(r,e,(248,248,248)); doe(r,e&(Y>43.5-(a-17)*-.12),S_[0]); p=(np.hypot((a-14.5)/3.6,(Y-40.5)/4.8)<1)&e; doe(r,p,(32,20,40)); doe(r,p&(X>s*14.5-2.6)&(X<s*14.5-.6)&(Y>40.5)&(Y<43),(248,248,248))
        w=vlak2(r,[(s*6,41),(s*28,47),(s*29,52),(s*7,46)])&f; doe(r,w,O[4]); doe(r,w&~np.roll(w,1,0),O[3]); doe(r,vlak2(r,[(s*3,32),(s*6,33),(s*6,30.6),(s*3,30.6)])&f,e0)
    m=(np.abs(Y-(23+(X/33)**2*5+1.1*np.cos(X/4.2)))<.9)&(np.abs(X)<31)&f; doe(r,m,e0); doe(r,np.roll(m,1,0)&f&~m,S_[0]); return r
# ---- Glyptitan
def glyptitan():
    S_=hx('c8b094 a89078 8c7464 705850 544048 382c3c'); B=hx('fcf4dc f0dcb8 d8c09c b0947c 7c6464 443848'); G=hx('b8b4b8 90909c 6c6c7c 505064 38384c 201c30'); H=hx('fcf8d0 f4e8a0 dccc80 b4a060 7c6850 443848'); cy=60; dr=TINT
    koep=lambda p: np.maximum(ell((0,cy,-6),(84,72,62))(p),cy-6-p[:,1])
    def schub(r,m):
        """zeshoekige platen in kransen om de hoorn; elke plaat één tint, met een lichte bovenkant en een donkere onderkant"""
        P=r['P']; q=np.stack([P[...,0]/84,(P[...,1]-cy)/72,(P[...,2]+6)/62],-1); q=q/np.maximum(ln(q),1e-6)[...,None]; el=np.arcsin(np.clip(q[...,1],-1,1)); az=np.arctan2(q[...,0],q[...,2]); b=el/.25; j=np.floor(b); n=np.maximum(np.round(np.cos((j+.5)*.25)*22),6); a=az/(2*math.pi)*n+(j%2)*.5; i=np.floor(a); u,v=a-i-.5,b-j-.5
        o=perplaat(r,m,(i+500+1000*j).astype(int)); d=np.maximum(np.maximum(np.abs(u),np.abs(v)),(np.abs(u)+np.abs(v))*.72); lk=(v*.8-u*.6); o[m&(d>.37)&(lk>.2)]-=1; o[m&(d>.37)&(lk<-.24)]+=1; o[m&(d>.465)]=np.maximum(o[m&(d>.465)],0)+2; return o
    rand=ring((0,cy-3,-6),83,6.5,rz=61); wenk=buis(boog(lambda t:(-48+96*t,cy-1+22*math.sin(math.pi*t),41+19*math.sin(math.pi*t))),[6]*14)
    kop=samen(ell((0,cy+4,48),(34,20,20)),ell((0,cy-7,61),(25,12.5,15)),k=9)
    voor=spiegel(samen(cil((52,5,30),18,54,5),cil((52,5,33),22,10,4),k=5)); achter=spiegel(cil((70,5,-10),15,54,4)); klauw=spiegel(samen(*[ell((52+a,8,z),(5.5,4.5,6)) for a,z in ((-13,49),(0,54),(13,49))]))
    st=boog(lambda t:(68+36*math.sin(t*1.9),12+70*t**1.5,-20+14*t)); huid=cellen(11,9,b=.8,plaat=True)
    def staart(r,m): return groeven('y',8,1.4)(r,m)
    D=[Deel(koep,S_,schub,dr=dr),fundering(90,66),Deel(rand,B,groeven('a',14,1.2),dr=dr),Deel(kop,G,cellen(14,6,b=.7,licht=False,plaat=True),dr=dr),Deel(voor,G,huid,dr=dr),Deel(achter,G,huid,dr=dr),Deel(ell((0,40,-6),(66,32,40)),G,huid,dr=dr),
       Deel(cil((0,cy+66,-6),13,46,0,1),H,groeven('y',9,1.1,1),dr=dr),Deel(ring((0,cy+70,-6),15,5),B,groeven('a',12,1),dr=dr),Deel(buis(st[:12],[13-.62*i for i in range(12)]),B,staart,dr=dr),Deel(buis(st[11:],[7,5.8,4.6]),G,staart,dr=dr),Deel(wenk,B,groeven('x',13,1.1),dr=dr),Deel(klauw,B,dr=dr)]
    D+=deur(64,26,34,5,B,14,boogsteen(26,34),12); D+=trap(0,30,70,2,2.5,7,VOET)
    r=beeld(224,232,D,fijn=True); gang(r,D); X,Y=naar(r); f=ergens(r,3)
    for s in (-1,1):                                                 # ogen diep onder de rand van het schild
        q=lambda *p:vlak2(r,[(s*a,b) for a,b in p]); e=q((8,29),(26,35),(27,29),(23,24),(14,23)); doe(r,groei(e)&f,G[5]); doe(r,e&f,(248,152,72)); doe(r,e&f&(Y>29),(216,96,56)); doe(r,q((16,35),(20,36),(20,23),(17,23))&e&f,(32,20,40)); doe(r,q((14,28),(16,29),(16,26),(14,26))&e&f,(248,216,152)); doe(r,q((3,14),(8,15),(8,12),(4,12))&f,G[5])
    m=(np.abs(Y-(3+(X/22)**2*5))<.7)&(np.abs(X)<20)&f; doe(r,m,G[5]); return r
# ---- standbeelden, recht van voren
RD=hx('e07868 c85850 a83840 782838 481828'); TS=(.77,.55,.38,.23,.09); S2=hx('ece4cc d4cab0 b4aa94 988f7e 6c6054 342c30')
def blok(r,m):
    """voorvlakken lopen van licht (linksboven) naar donker (rechtsonder); plus verweerde putjes"""
    X,Y=naar(r); z=m&(r['N'][...,2]>.6); o=dekplaat(r,m)
    if z.any(): x,y=X[z],Y[z]; a=(X-x.min())/max(np.ptp(x),1); b=(y.max()-Y)/max(np.ptp(y),1); o[z&(a*.62+b*.55>.72)]+=1
    return o
def voetstuk(b,d,h,tr=1,y=0):
    """getrapt voetstuk; geeft delen (blok eerst) en de hoogte van het bovenvlak"""
    D=[Deel(doos((0,tr*5+h/2,0),(b,h/2,d),1),S2,plint(b,0),dr=TS)]
    return D+[Deel(doos((0,5*(tr-i)/2,0),(b+5*(i+1),5*(tr-i)/2,d+5*(i+1)),1),S2,plint(b,99),dr=TS) for i in range(tr)],tr*5+h
def fries(r,k,h,tr,br=3):
    """trapmotief op de voorkant van het blok, gekerfd: donker met een licht randje eronder"""
    P=r['P']; m=ergens(r,k)&~r['rand']; v=m&(r['N'][...,2]>.6); l=v&trapband(P[...,1]-tr*5-h/2+3,P[...,0],br,2.4); doe(r,l,S2[4]); doe(r,np.roll(l,1,0)&v&~l,S2[1]); t=m&(r['N'][...,1]>.7); x,z=np.abs(P[...,0]),np.abs(P[...,2]); b,d=x[m].max(),z[m].max(); doe(r,t&((np.abs(x-b+3.5)<.6)&(z<d-3)|(np.abs(z-d+3.5)<.8)&(x<b-3)),S2[3])
def baltoy_(u,b,d,h,tr,W,H,oud,seed):
    D,y0=voetstuk(b,d,h,tr); y0-=1; n=len(D); s=lambda *a:tuple(q*u for q in a); Y_=lambda q:y0+q*u; st=blok
    D+=[Deel(samen(cil((0,Y_(0),0),2.5*u,8*u,1,7.5*u),cil((0,Y_(8),0),7.5*u,5*u,.6,5*u)),S2,vlak=-1,dr=TINT),Deel(doos((0,Y_(23),0),s(9.5,12,6),1.2*u),S2,st,dr=TS),Deel(doos((0,Y_(43),0),s(13,8.5,8.5),1.5*u),S2,st,dr=TS),
        Deel(doos((0,Y_(57),0),s(16,6,10),1.5*u),S2,st,dr=TS),Deel(doos((0,Y_(65),0),s(12.2,3,8.2),1.2*u),S2,st,dr=TS),Deel(spiegel(buis([(9*u,Y_(31.5),0),(19*u,Y_(27.5),2*u),(29*u,Y_(17),5*u)],s(3.3,4.1,4.9),2*u)),S2,dr=TS)]
    r=beeld(W,H,D,grond=int((d+5*tr)*SA)+4,fijn=True); fries(r,0,h,tr); P=r['P']; x=P[...,0]/u; a=np.abs(x); px=.55/u; y=(P[...,1]-y0)/u; vk=lambda k:ergens(r,n+k)&~r['rand']&(r['N'][...,2]>.6); kerf=lambda l,v:(doe(r,np.roll(l,1,0)&v&~l,S2[0]),doe(r,l&v,S2[4]))
    hl=lambda q,x0,x1:(np.abs(y-q)<px*1.2)&(a>x0-px)&(a<x1+px); vl=lambda q,y0_,y1:(np.abs(a-q)<px)&(y>y0_)&(y<y1)
    v=vk(1); l=hl(30,4,9.5)|vl(4,27,30)|hl(27,4,9.5)|hl(21.5,2.7,9.5)|vl(2.7,11,21.5)|hl(17.5,6,9.5)|vl(6,11,17.5) if u>1 else hl(28.5,3.5,9.5)|hl(22,3.5,9.5)|vl(3.5,11,22); kerf(l,v)          # reliëf op het lijf
    v=vk(2); t=51.4-y; g=np.interp(a,[0,2,4.5,9,11,13.3],[9,5.8,2.9,2.4,3.7,6]); w=1.35 if u>1 else 1.8
    e=np.hypot((a-7.2)/4.4,(t-8)/4.7); rood=v&(np.abs(t-g)<w); doe(r,rood,RD[2]); doe(r,rood&(t<g-w+1.2/u),RD[1])
    ok=v&(e<1.12); doe(r,ok,S2[4]); doe(r,ok&(e<1.12-1.15/u/4.4),S2[1]); doe(r,ok&(e<.8)&(t<6.6),S2[0]); doe(r,v&(np.abs(t-8.2)<px*1.25)&(np.abs(a-7.2)<3.1),S2[5]); kerf((np.abs(t-14.2-(a>3)*.9)<px*1.2)&(a<4.2),v)
    v=vk(3); k=y-57; c=(a<1.9)&(np.abs(k)<5)|(a<5.1)&(np.abs(k)<1.9); l=c&~krimp(c&v)                                                                       # kruis en trappen op de hoofdband
    q=np.floor((a-6)/2.2); st_=(a>6)&(a<14.5)&(k<4.4-q*2.5)&(k>-5); l|=st_&~krimp(st_&v)&(k>-4.6)&(a<14); kerf(l,v)
    return begroeid(r,r['img'][...,3]>0,seed,8 if u<1 else 14) if oud else r
def baltoy(oud=False): return baltoy_(.86,17,13,12,1,80,112,oud,3)
def baltoy_groot(oud=False): return baltoy_(1.55,31,22,20,2,128,176,oud,7)
def claydol(oud=False):
    """zelfde bouw als de kolos, op halve maat en met de armen op hetzelfde voetstuk"""
    h=12; D,y0=voetstuk(43,17,h,1); y0-=1; n=len(D); u=.56; E=lambda c,q:ell((c[0]*u,y0+c[1]*u,c[2]*u),tuple(i*u for i in q)); B=lambda p,q,k=0:buis([(a*u,y0+b*u,c*u) for a,b,c in p],[i*u for i in q],k); st=cellen(20,8,b=.6,licht=False)
    D+=[Deel(E((0,84,0),(62,42,42)),S2,st,dr=(.92,.70,.46,.27,.1)),Deel(samen(E((0,30,0),(29,30,22)),E((0,14,2),(31,14,24)),k=5),S2,dr=(.92,.70,.46,.27,.1)),Deel(spiegel(B([(24,42,4),(38,30,10),(46,22,12)],[10,11,10])),S2,dr=(.92,.70,.46,.27,.1)),Deel(spiegel(E((15,7,12),(14,10,17))),S2,dr=(.92,.70,.46,.27,.1)),
        Deel(cil((0,y0+116*u,-2),13*u,32*u,3,4*u),S2,dr=(.92,.70,.46,.27,.1)),Deel(B([(0,94,40),(0,74,46)],[5,8]),S2,dr=(.92,.70,.46,.27,.1))]
    for s in (-1,1): D.append(Deel(E((s*25,82,35),(17,17,8)),S2,dr=(.92,.70,.46,.27,.1)))
    for i in range(10): a=math.radians((i-4.5)*24.5+(5 if i>4 else -5)); D.append(Deel(E((78*math.sin(a),82+58*math.cos(a),0),(12.5,12.5,10)),S2,vlak=-1 if i==9 else 0,dr=(.92,.70,.46,.27,.1)))
    j=len(D)
    for s in (-1,1): D+=[Deel(B([(s*58,1,20),(s*62,18,20),(s*67,33,20)],[5,5.5,7.5]),S2,dr=(.92,.70,.46,.27,.1)),Deel(B([(s*67,33,20),(s*69,44,20)],[11,7.5]),S2,dr=(.92,.70,.46,.27,.1))]
    r=beeld(112,144,D,grond=int(22*SA)+4,fijn='rond'); fries(r,0,h,1); P=r['P']; X,Y=naar(r); x=np.abs(P[...,0])/u; yb=(P[...,1]-y0)/u
    for i in range(n+6,n+18):                                        # ogen: streep of stip, om en om zoals op de sprite
        m=ergens(r,i)&~r['rand']; xm,ym=X[ergens(r,i)].mean(),Y[ergens(r,i)].mean(); g=np.hypot(X-xm,Y-ym); xm,ym=np.floor(xm)+.5,np.floor(ym)+.5
        if i<n+8: doe(r,m&(np.abs(X-xm)<5)&(np.abs(Y-ym)<.6),S2[5])
        elif (i-n)%2==0: doe(r,m&(np.abs(X-xm)<2.6)&(np.abs(Y-ym)<.6),S2[5])
        else: doe(r,m&(np.abs(X-xm-.5)<1.1)&(np.abs(Y-ym-.5)<1.1),S2[5])
    f=ergens(r,n)&~r['rand']; l=np.interp(x,[0,9,17,28,42,62],[84,96,106,106,94,88]); m=f&(P[...,2]>0)&(np.abs(yb-l)<3.3); doe(r,m,RD[2]); doe(r,m&(yb>l+1),RD[1])
    f=ergens(r,n+1)&~r['rand']; v=f&(P[...,2]>4); l=v&(np.abs(yb-34-(np.floor(x/6)%2)*3.5)<1.3)&(x>3)&(x<20); doe(r,l,S2[4])
    m=v&((np.abs(x-6)<1)&(yb>11)&(yb<27)|(np.abs(yb-27)<1.1)&(x>5)&(x<23)|(np.abs(x-12)<1)&(yb>11)&(yb<21)|(np.abs(yb-21)<1.1)&(x>11)&(x<17)); doe(r,m,RD[2])
    for i in (j,j+2): m=ergens(r,i)&~r['rand']; doe(r,m&((np.abs(yb-13)<1.3)|(np.abs(yb-20)<1.3)),RD[2])
    return begroeid(r,r['img'][...,3]>0,5,11) if oud else r
def dicht(a):
    """losse gaatjes van een pixel in het beeld vullen"""
    v=a[...,3]>0; q=np.pad(v,1); n=q[:-2,1:-1].astype(int)+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:]; g=~v&(n>=3); a[g]=np.roll(a,-1,0)[g]
NAMEN=dict(sipmate=sipmate,ludicolo=ludicolo,glyptitan=glyptitan,baltoy=baltoy,claydol=claydol,baltoy_groot=baltoy_groot); GEB=('sipmate','ludicolo','glyptitan')
NAMEN.update({n+'_oud':(lambda f=NAMEN[n]:f(True)) for n in ('baltoy','claydol','baltoy_groot')})
if __name__=='__main__':
    uit=sys.argv[1]; os.makedirs(uit,exist_ok=True)
    for n in sys.argv[2:] or NAMEN: a=NAMEN[n]()['img']; dicht(a); a[...,:3]&=0xF8; a[a[...,3]==0]=0; y=np.nonzero(a[...,3].any(1))[0]; a=a[y[0]:y[-1]+3]; a=np.pad(a,((-len(a)%16,0),(0,0),(0,0))); o=8 if n in GEB and a.shape[1]//16%2==0 else 0; a=np.pad(a,((0,0),(o,o),(0,0))); Image.fromarray(a).save(f'{uit}/{n}.png')   # hele cellen, deur midden op een cel
