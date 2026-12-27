"""Inrichting van gymzaal De Zandloper (zandloper.py): een zoutmijn. Alles wat staat is een volume met bovenvlak, voorkant en rand, in de bouw van binnen.py.
Vel met alle voorwerpen: python3 -B zandloper_decor.py uit.png"""
import sys
from gyms import *
import binnen as bn
from binnen import V,rij,nerf,METAAL,LICHTH,DONKERH
RAND=bn.ZWARTM[4]; GBUIS=hx('f8ffff','c8f0f8','90d0e8','5890b8','305070')
ZAND_=hx('fff4c0','f8dc88','e8b860','b88048','704838')
VORM=[(hx('ffb0a0','f05048','c03038','802038','401828'),'driehoek'),(hx('a8f8f0','38c8c0','2090a0','206078','183048'),'rond'),(hx('d8b8ff','a878e8','7850b8','503080','281848'),'blok')]
JUTE=hx('f8e0b0','e0c088','c0a070','886848','483038'); KOPER=hx('ffe0b0','e8a060','b86840','783c38','402030'); KRISTAL=bn.ZT
mid=lambda t,l,n=1:np.abs(t%l-l/2)<n
# ---------------------------------------------------------------- de puzzel
def steen_(c,x,y,p):
    """geslepen steen van 9x9 in de kleur en vorm van de stop: rand, licht linksboven, donker rechtsonder"""
    R,v=VORM[p]
    def f(i,j): return dict(driehoek=j<=3 and abs(i)<=(j+4)/2+.3,rond=math.hypot(i,j)<4.3,blok=max(abs(i),abs(j))<4)[v]
    for j in range(-5,6):
        for i in range(-5,6):
            if not f(i,j) and any(f(i+a,j+b) for a,b in ((1,0),(-1,0),(0,1),(0,-1))): c.p(x+i,y+j,RAND)
            if f(i,j): bi=all(f(i+a,j+b) for a,b in ((1,0),(-1,0),(0,1),(0,-1))); c.p(x+i,y+j,R[1] if bi else R[0] if i+j<0 and j<3 else R[2])
    c.p(x-1,y-1 if v!='driehoek' else y+1,WIT); c.p(x,y-1 if v!='driehoek' else y,R[0])
def bak(c,X,Y,st,p,boven,ZTEX):
    """zandbak van 32x32 in de vloer: dikke stenen rand met een voorkant; st -2 kuil .. 0 vlak (en 1, 2: er ligt een hoop op, zie hoop())"""
    S=STEEN; W_=hx('c88860','a06850','704848','402838') if boven else hx('a07060','805058','583c48','302038')
    c.r(X,Y,X+31,Y+31,RAND); c.r(X+1,Y+1,X+30,Y+27,S[1]); c.r(X+1,Y+1,X+30,Y+1,S[0]); c.r(X+1,Y+1,X+1,Y+27,S[0]); c.r(X+30,Y+2,X+30,Y+27,S[2])
    for i in (9,20): c.r(X+i,Y+1,X+i,Y+4,S[2]); c.r(X+i+1,Y+2,X+i+1,Y+4,S[0])
    for j in (10,19): c.r(X+1,Y+j,X+5,Y+j,S[2]); c.r(X+26,Y+j,X+30,Y+j,S[2]); c.r(X+2,Y+j+1,X+5,Y+j+1,S[0]); c.r(X+26,Y+j+1,X+29,Y+j+1,S[0])
    c.r(X+1,Y+27,X+30,Y+30,S[2]); c.r(X+1,Y+27,X+30,Y+27,S[3]); c.r(X+1,Y+30,X+30,Y+30,S[3]); [c.r(X+i,Y+28,X+i,Y+30,S[3]) for i in (6,25)]
    x0,x1,y0,y1=X+6,X+25,Y+5,Y+22; c.r(x0-1,y0-1,x1+1,y1+1,RAND); d={-2:12,-1:6}.get(st,1)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            i,j=x-x0,y-y0
            if j<d: k=W_[2 if d>8 and j>6 else 1] if d>2 else ZAND_[3]; k=W_[0] if d>2 and j==0 else k; k=W_[2 if j<7 else 3] if d>2 and (j%5==4 or (i+(j//5)*4)%9==8) and j else k
            elif st==-2: k=W_[3] if j<d+2 or i<2 or i>17 else ZWART
            else:
                s=1 if st==-1 else 0; t=ZTEX[(y)%16,(x)%16]+s; t=max(t,2+s) if j<d+2 or i==0 else t; k=ZAND_[min(3,t)]
            c.p(x,y,k)
    if st==-2: [c.p(x0+i,y0+j,ZAND_[3]) for i,j in ((4,15),(5,15),(5,14),(12,16),(13,16),(15,15))]
    p is None or steen_(c,X+16,Y+26,p)
def hoop(st,w=32):
    """zandhoop: ruggen lopen van de top naar de brede voet; st 1 laag, 2 hoog"""
    h={1:12,2:20}[st]; W,H=w+2,46; T=Toneel(W,H,h+3); cx,cy=W/2,H-14; rx,ry=(w/2-2)*(.86 if st==1 else 1),8.6
    def top(x,y):
        a=np.arctan2((y-cy)/ry,(x-cx)/rx); r=np.hypot((x-cx)/rx,(y-cy)/ry)*(1+.05*np.sin(3*a+1)); return h*np.clip(1.06-np.sqrt(r*r+.012),0,1)
    T.zet(lambda x,y,z:np.maximum(z-top(x,y),-z),lambda q:np.where((rij(np.arctan2((q.y-cy)/ry,(q.x-cx)/rx)*3.2+np.sin(q.z*.5)*.6)%4==0)&(q.z<h*.75),.6,0)+np.clip((q.x-cx-q.z*.15)/rx*1.5,0,1.1),ZAND_); c=T.teken(rand=99,slag=1); c.outline(ZAND_[4]); return c
def hendel(p,om):
    """trekmachine: stenen voet, ijzeren huis met de steen van de stop, koperen zijkant en een grote hefboom; om = al overgehaald"""
    R=VORM[p][0]; v=V(14,11,25); v.doos(0,14,0,11,0,4,STEEN,lambda q:np.where((q.ny>.6)&(rij(q.x)%6==0),.9,0)); v.doos(1,13,1,9.5,4,14,METAAL,lambda q:np.where((q.ny>.6)&((rij(q.z)==5)|(rij(q.z)==12)),.9,0)); v.doos(3,11,2,8,14,16,KOPER)
    x=11.4 if om else 2.6; z=17 if om else 21; v.buis([(7,5,15),(x,5,z)],1.5,HOUT); v.bol(x,5,z+1,2.5,2.3,2.5,R)
    c=v.af(slag=12); y=c.h-6-6; steen_(c,8,y+1,p); return c
def zandlift():
    """emmer zand aan een katrol in een houten raam op een vloertje"""
    v=V(14,9,21); v.doos(0,14,0,9,0,2,HOUT,nerf)
    for x in (0,12): v.doos(x,x+2,2,5,2,19,HOUT)
    v.doos(0,14,1,6,18,21,HOUT,nerf); v.buis([(7,4,17),(7,4,12)],.7,JUTE); v.cil(7,5,4.4,2.9,3,10,METAAL,lambda q:np.where((q.nz<.5)&(rij(q.z)==5),1.1,0)); v.cil(7,5,3.5,2,10,10.6,ZAND_); v.bol(7,5,10,3.1,1.7,2.2,ZAND_)
    c=v.af(slag=10); x,y=7,6
    for j in range(-3,4):
        for i in range(-3,4):
            d=math.hypot(i,j)
            if d<3.6: c.p(x+i,y+j,RAND if d>2.7 else METAAL[0] if i+j<-1 else METAAL[2] if d>1 else RAND)
    return c
def laddergat():
    """luik in de vloer: opstaande houten rand, donkere schacht, ladder die erin verdwijnt"""
    c=C(16,16); H_=HOUT; c.r(0,0,15,15,RAND); c.r(1,1,14,11,H_[1]); c.r(1,1,14,1,H_[0]); c.r(1,12,14,14,H_[3]); c.r(1,12,14,12,H_[2]); c.r(3,3,12,10,ZWART); c.r(3,3,12,5,AARDE[3]); c.r(3,3,12,3,AARDE[4])
    for x in (5,10): c.r(x,3,x,8,H_[1]); c.p(x,9,H_[2]); c.p(x,10,H_[3])
    for y,k in ((5,1),(8,2)): c.r(6,y,9,y,H_[k])
    for x in (1,14): c.p(x,13,RAND)
    return c
def ladderop():
    """ladder tegen de wand: ronde stijlen, dikke sporten"""
    v=V(14,5,31)
    for z in range(4,31,6): v.buis([(2,3,z),(12,3,z)],1.1,HOUT)
    for x in (2,12): v.buis([(x,3,0),(x,3,31)],1.7,HOUT)
    return v.af(slag=1)
# ---------------------------------------------------------------- vaste onderdelen van het gebouw
def zuil():
    """stenen zuil met Poké Ball: het motief van de poort buiten"""
    v=V(14,10,22); v.doos(0,14,0,10,0,4,STEEN); v.doos(2,12,1.5,8,4,18,STEEN,lambda q:(np.zeros(len(q.x)),[STEEN,AARDE],np.where((q.ny>.6)&(rij(q.z)>=9)&(rij(q.z)<12),1,0))); v.doos(0,14,0,9.5,18,22,STEEN); o=v.af(slag=12); c=C(16,o.h+6); c.at(o,0,6); kogel(c,8,12,5); return c
def lantaarn():
    """mijnlamp aan een ijzeren arm"""
    c=C(14,20); M=METAAL; c.r(6,0,7,3,M[3]); c.r(3,3,10,5,M[2]); c.r(4,3,8,3,M[0]); c.r(4,2,9,2,M[1]); c.r(3,6,10,13,GLOED[1]); c.r(5,7,8,12,GLOED[0]); c.r(6,9,7,12,WIT); c.r(3,6,3,13,M[1]); c.r(10,6,10,13,M[3]); c.r(3,14,10,16,M[2]); c.r(3,14,9,14,M[0]); c.r(3,16,10,16,M[3]); c.outline(RAND); return c
def stut(h=32,b=32):
    """houten mijnstut om een doorgang: twee balken en een dikke ligger; de doorgang zelf (16 breed) blijft open"""
    v=V(b-2,6,h-8)
    for x in (0,b-9): v.doos(x,x+7,1,6,0,h-14,HOUT,nerf)
    v.doos(0,b-2,0,6,h-14,h-8,HOUT,nerf); c=v.af(slag=10); y=c.h-(h-11)
    for x in (4,b-6): c.r(x,y-1,x+1,y,METAAL[1]); c.p(x+1,y,METAAL[3])
    return c
def zandloper_():
    """het grote uurglas van de gym: voet en kop van hout, vier stijlen, twee glazen bollen met zand"""
    W=80; T=Toneel(W,82,60); cx,cy=W/2,67; G_=hx('f8ffff','c8f0f8','90d0e8','5890b8','305070'); t0,t1=46,52; m=(6+t0)/2; pl=lambda q:np.where((rij(q.z)%6==0)&(q.nz<.6),.9,np.where((q.nz>.6)&(rij(np.hypot((q.x-cx)/27,(q.y-cy)/11.5)*9)%4==3),.7,0))
    for z0,z1,r in ((0,3,31),(3,6,27),(t0,t0+3,27),(t0+3,t1,31)): T.zet(cil(cx,cy,r,r*.4,z0,z1),pl,HOUT,z=(z0,z1))
    def r(z): u=np.clip(np.abs(z-m)/(m-6),0,1); return 2.6+17.5*np.sin(np.clip(u*1.18,0,1)*np.pi/2)**1.5*np.where(u>.8,1-((u-.8)/.2)**2*.28,1)
    def glas(q):
        i=q.x-cx; u=q.z-m; zand=np.where(u<0,q.z<6+15-np.abs(i)*.55,(u>1)&(u<12+np.abs(i)*.12)); straal=(u<=1)&(np.abs(i)<1.2); on=~(zand|straal); gl=on&(np.abs(i+r(q.z)*.62)<1.3)&(np.abs(np.abs(u)-15)<6); vlak=(u>0)&(np.abs(u-12-np.abs(i)*.12)<1.6)
        return np.where(gl,-3,np.where(on,.35,np.where(straal,-1,np.where(vlak,-1,.1)))),[G_,ZAND_],np.where(on|gl,0,1)
    T.zet(draai(cx,cy,r,6,t0,.4),glas,G_,z=(6,t0)); T.zet(cil(cx,cy,5,2.6,m-1.5,m+1.5),None,GOUD,z=(m-3,m+3),schaduw=False)
    for x,y in ((cx-25,cy+3),(cx+25,cy+3)): T.zet(cil(x,y,2.6,1.8,6,t0),lambda q:np.where((rij(q.z)==12)|(rij(q.z)==39),1,0),HOUT,x=(x-4,x+4),z=(6,t0)); [T.zet(bol(x,y,z,3.6,2.6,2.6),None,GOUD,x=(x-4,x+4),z=(z-3,z+3)) for z in (9,43)]
    c=T.teken(slag=14); c.outline(RAND); return c
def straal(h):
    """zand dat uit een houten goot in de wand valt"""
    v=V(20,9,8); v.doos(0,20,0,9,0,8,HOUT,nerf); g=v.af(); c=C(22,h); c.at(g,0,0); c.r(4,11,17,16,RAND); c.r(5,12,16,16,ZAND_[2])
    for y in range(13,h):
        for x in range(6,16): u=(y+(0,3,1,4,2,4,1,3,0,2)[x-6]*3)%11; c.p(x,y,ZAND_[3 if x in(6,15) else 2 if x==14 else 0 if u<5 else 1])
    return c
# ---------------------------------------------------------------- de mijn aan het werk
def mijngang():
    """gestutte opening in de achterwand, daar komt het spoor vandaan"""
    o=stut(32,40); c=C(40,o.h); c.r(5,6,34,c.h-1,ZWART); c.r(6,12,9,c.h-1,AARDE[4]); c.r(6,12,33,14,AARDE[4]); c.at(o,0,0); return c
def spoor(n):
    """rails recht naar voren, n cellen lang, 20 breed"""
    c=C(28,n*16)
    for y in range(2,c.h,8): c.r(1,y,26,y+4,RAND); c.r(2,y,25,y+2,HOUT[2]); c.r(2,y,25,y,HOUT[1]); c.r(2,y+3,25,y+3,HOUT[3])
    for x in (5,20): c.r(x-1,0,x+2,c.h-1,RAND); c.r(x,0,x+1,c.h-1,METAAL[1]); c.r(x+1,0,x+1,c.h-1,METAAL[2])
    return c
def mijnkar():
    """ijzeren kar vol zout, van voren"""
    v=V(28,20,24)
    for x in (4,20): v.doos(x,x+4,14,19,0,6,bn.ZWARTM)
    v.doos(2,26,0,18,4,7,HOUT,nerf); bak_=min_(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(np.abs(x-15)-(10.5+(z-7)*.3),np.abs(y-(v.h+10))-(7+(z-7)*.16),7-z,z-18)),lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(np.abs(x-15)-(8+(z-7)*.3),np.abs(y-(v.h+10))-(5+(z-7)*.16),14-z)))
    v.zet(bak_,lambda q:np.where((q.ny>.5)&((rij(q.x)==9)|(rij(q.x)==20)),1,np.where((q.ny>.5)&(rij(q.z)==16),-.8,0)),METAAL)
    for x,y,z,r in ((9,8,16,5),(20,8,16,5),(14,6,19,6),(14,12,16,6)): v.bol(x,y,z,r,r*.7,r*.7,ZOUTB,schaduw=False)
    return v.af(slag=8)
def kristal(h=27):
    """groep zoutkristallen, 2 cellen breed: ranke punten met een lichte en een donkere kant"""
    v=V(31,13,h)
    for x,y,r,hh,s in ((15,5,4.6,h,0),(7,6,3.6,h*.66,-4),(24,6,3.7,h*.74,4),(11,10,2.7,h*.4,-1),(19,10,2.7,h*.46,1)): v.zet(punt(x+1,y+v.h+1,r,hh,s,0),lambda q:np.where(q.nx>.35,1.1,np.where(q.nx<-.35,-.6,.1)),KRISTAL)
    return v.af(slag=1)
def zak():
    """open jutezak met een omgeslagen rand, tot boven vol zout"""
    v=V(16,12,17); v.draai(8,6.5,lambda z:np.interp(z,[0,2,5,9,10,12.5],[6,7.2,7.4,6.4,7.4,7.2]),0,12.5,JUTE,lambda q:np.where((q.z<9.6)&(q.z>8.4),1.3,np.where((rij(q.x)+rij(q.z))%5==0,.55,0)),plat=.7); v.bol(8,6.5,12,5.8,3.9,4,ZOUTB,lambda q:np.where((rij(q.x)*3+rij(q.y)*5)%13==0,.9,0)); return v.af(slag=1)
def zakken():
    """drie gelijke zakken: twee achter, een ervoor"""
    a=zak(); c=C(32,a.h+7); c.at(a,-1,0); c.at(a,14,0); c.at(a,6,7); return c
def kratten():
    """stapel van drie gelijke kratten"""
    def krat():
        v=V(14,10,10); v.doos(0,14,0,10,0,10,LICHTH,lambda q:np.where((q.nz>.6),np.where(rij(q.y)%4==0,.9,0),np.where((q.x>3)&(q.x<13)&(q.z>2)&(q.z<8),np.where(np.abs((q.x-3)-(8-q.z)*1.5)<1.4,0,.95),0))); return v.af(slag=1)
    a=krat(); c=C(32,a.h+10); c.at(a,0,10); c.at(a,16,10); c.at(a,8,0); return c
def weegtafel():
    """tafel met een balans: links zout, rechts gewichten"""
    t=bn.tafel(2,HOUT); v=V(26,8,18); v.cil(13,4,4.4,3,0,2,KOPER); v.buis([(13,4,1),(13,4,15)],1.1,KOPER); v.buis([(3,4,13),(23,4,15)],.9,KOPER); v.bol(13,4,16,1.8,1.6,1.8,KOPER)
    for x,z in ((4,5),(22,7)): v.cil(x,4,4,2.6,z,z+1.6,KOPER); v.buis([(x,4,z+1),(x,4,13)],.5,KOPER)
    v.bol(4,4,7,3,2,2.4,ZOUTB); v.cil(22,4,2,1.5,8,11,METAAL); return bn.bovenop(t,(v.af(slag=1),1,14))
def werkbank():
    """werkbank met een blok zout, een hamer en een beitel"""
    t=bn.tafel(2,HOUT); v=V(9,7,7); v.doos(0,9,0,7,0,7,bn.ZT,bn.zoutkorrel); o=v.af(slag=1); c=bn.bovenop(t,(o,2,12)); y=c.h-t.h+6
    c.r(18,y-1,27,y-1,RAND); c.r(18,y,26,y,LICHTH[1]); c.r(18,y+1,26,y+1,LICHTH[2]); c.r(18,y+2,26,y+2,RAND); c.r(27,y,27,y+1,RAND); c.r(13,y-3,18,y+4,RAND); c.r(14,y-2,17,y-1,METAAL[0]); c.r(14,y,17,y+1,METAAL[1]); c.r(14,y+2,17,y+3,METAAL[2]); return c
_PIK=('....0000000....','..00111111100..','.0112223222110.','0120000230002 0'.replace(' ','1'),'020...0450...20','00....0450...00')
def pikhouweel():
    """pikhouweel aan de wand"""
    c=C(16,18); kl={'0':RAND,'1':METAAL[0],'2':METAAL[1],'3':METAAL[2],'4':HOUT[0],'5':HOUT[2]}
    for y,r in enumerate(_PIK+('......0450.....',)*10+('......0450.....','.......00......')): [c.p(x,y,kl[q]) for x,q in enumerate(r) if q in kl]
    return c
def pomp():
    """pekelpomp: ketel met klinknagels op een stenen voet, wiel, meter en een pijp de wand in"""
    v=V(30,14,27); v.doos(0,30,0,14,0,5,STEEN,lambda q:np.where((q.ny>.6)&(rij(q.x)%8==0),.9,0)); v.cil(10,7,8.6,5.4,5,22,METAAL,lambda q:np.where((q.nz<.5)&((rij(q.z)==7)|(rij(q.z)==19)),1.1,0)); v.bol(10,7,22,8,5,4,METAAL)
    v.buis([(17,7,12),(24,7,12),(24,5,22),(24,1,25)],2.6,KOPER); v.doos(20.5,27.5,4,10,5,8,KOPER); v.doos(20.5,27.5,4,10,16,18.5,KOPER); c=v.af(slag=10); x,y=11,c.h-15
    for j in range(-6,7):
        for i in range(-6,7):
            d=math.hypot(i,j)
            if 3.3<d<5.6: c.p(x+i,y+j,ROOD[0] if i+j<-3 else ROOD[1] if i+j<4 else ROOD[2])
            elif d<3.4 and (abs(i)<1 or abs(j)<1): c.p(x+i,y+j,ROOD[2])
            elif 5.6<=d<6.5 or d<3.4 and d>2.6: c.p(x+i,y+j,RAND)
    return c
def vaten():
    a=bn.ton(); c=C(35,a.h); c.at(a,0,0); c.at(a,17,0); return c
def _noem(n,f):
    def g(*a,**k): o=f(*a,**k); o.naam=n; return o
    return g
for _n in 'hoop hendel zandlift ladderop zuil lantaarn stut zandloper_ straal mijngang mijnkar kristal zakken kratten weegtafel werkbank pikhouweel pomp vaten'.split(): globals()[_n]=_noem(_n,globals()[_n])
def kast(): o=bn.kast(2,wat='potten'); o.naam='kast'; return o
ALLES=dict(hendel=lambda:hendel(0,0),hendel2=lambda:hendel(0,1),hendel3=lambda:hendel(1,0),hendel4=lambda:hendel(2,1),lift=zandlift,luik=laddergat,ladder=ladderop,hoop1=lambda:hoop(1),hoop2=lambda:hoop(2),zuil=zuil,lantaarn=lantaarn,stut=stut,uurglas=zandloper_,straal=lambda:straal(50),gang=mijngang,spoor=lambda:spoor(2),kar=mijnkar,kristal=kristal,zakken=zakken,kratten=kratten,weeg=weegtafel,werkbank=werkbank,pik=pikhouweel,pomp=pomp,vaten=vaten,kast=lambda:bn.kast(2,wat='potten'))
if __name__=='__main__':
    im=C(330,300); x=y=4; r=0; t=np.array([0,1,1,2,2])[pircatex(32,32,8,4)]
    def leg(o):
        global x,y,r
        if x+o.w>im.w-4: x=4; y+=r+6; r=0
        im.at(o,x,y); x+=o.w+6; r=max(r,o.h)
    [leg(f()) for f in ALLES.values()]
    tex=np.array([[1]*32]*32); 
    for st in (-2,-1,0): o=C(32,32); bak(o,0,0,st,st%3,True,tex); leg(o)
    a=im.a; a[a[...,3]==0]=(200,152,120,255); q=Image.fromarray(a).convert('RGB'); q.resize((q.width*4,q.height*4),0).save(sys.argv[1])
