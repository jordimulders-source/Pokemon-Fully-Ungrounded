"""Gebouwen van Switi Moksi City (gym 7): een smeltkroes, elk huis uit een andere windstreek, allemaal van hetzelfde witte hout op een bakstenen voet.
Volumes uit ruimtelijk.py (kijkhoek van Emerald). python3 switi_geb.py <uit.png> = proefvel"""
import sys,math
from gyms import *
from huizen import deur
from spullen10 import bol10
import kleurset
I=lambda v:np.floor(v).astype(int)
WIT_=hx('f8f8f8','e8e8e8','c0c0d0','8888a0','484860'); GROENL=hx('80d058','48a050','287050','205048','183838'); PANR=hx('f0a070','d87850','b05040','803838','482838'); DAKB=hx('e0b080','b88058','906040','684038','402830')
DAKG=hx('a8e0c8','68b8a8','409088','306870','203848'); GOUD_=hx('f8f0a0','f8d050','d8a038','a07030','583820'); RUIT=hx('c8f0f8','88c8e8','5890c8','385888','283858'); STRO_=hx('f8e8a0','e0c070','b89048','806030','483020')
def houtwand(ramen,L,z0=8,extra=None):
    """liggende witte planken met ramen: ramen = [(x,z onder,breed,hoog)], luiken in kleur L"""
    def f(q):
        v=q.ny>.6; d=np.where(I(q.z)%5==0,.9,0)-.35; d=np.where(q.nz>.7,0,d); k=np.zeros(len(q.x),int)
        for x,z,b,h in ramen:
            i=(q.x-x); w=v&(abs(i)<b/2)&(q.z>z)&(q.z<z+h); r=v&(abs(i)<b/2+1.5)&(q.z>z-1.5)&(q.z<z+h+1.5)&~w; l=v&(abs(abs(i)-b/2-4)<2.6)&(q.z>z-1)&(q.z<z+h+1)
            d=np.where(w,np.where((abs(i)<.6)|(abs(q.z-z-h/2)<.6),-1.5,np.where(q.z-z+i<h/2,.8,-.2)),np.where(l,np.where(I(q.z)%3==0,1,.1),np.where(r,-.8,d))); k[w]=1; k[l]=2
        if extra: d,k=extra(q,d,k)
        return d,[WIT_,RUIT,L],k
    return f
def pan(q):
    zij=abs(q.nx)>.4; u=I(np.where(zij,q.y,q.x))%8; return np.where(q.nz<.2,1,np.array((.9,.3,0,-.3,-.3,0,.2,.5))[u]+np.where(I(q.z)%6==0,.9,0))
def riet(q): return np.where(I(q.z)%7==0,1,0)+np.where((I(q.x)*7+I(q.z)//7*3)%5==0,.5,0)
def stoep(c,cx,yb,w=11): c.r(cx-w,yb-2,cx+w-1,yb,STEEN[0]); c.r(cx-w,yb+1,cx+w-1,yb+1,STEEN[4])
def heren(L=GROENL,D=PANR):
    """herenhuis: twee lagen wit hout, balkon op palen over de hele voorkant, steil dak met dakkapel"""
    W,H=80,136; T=Toneel(W,H,120); cx=40; y0,y1=88,120
    T.zet(doos(8,72,y0,y1,0,58),houtwand([(20,12,9,13),(60,12,9,13),(20,41,9,11),(40,41,9,11),(60,41,9,11)],L),WIT_,z=(0,58)); T.zet(doos(7,73,y0,y1+1,0,7),baksteen(),BAKST,z=(0,7))
    T.zet(schilddak(3,77,y0-5,y1+8,56,88,16),pan,D,z=(56,88)); T.zet(doos(2,78,y0-6,y1+9,54,57),None,WIT_,z=(54,57))
    kap=lambda q:((q.ny>.6)&(abs(q.x-40)<4.5)&(q.z>64)&(q.z<73))
    T.zet(doos(31,49,y1-12,y1+4,58,76),lambda q:(np.where(kap(q),np.where(abs(q.x-40)<.6,-1.5,0),-.3),[WIT_,RUIT],kap(q).astype(int)),WIT_,x=(30,50),z=(58,76)); T.zet(zadel_y(40,11.5,y1-16,y1+5,75,84),lambda q:(np.where(q.ny>.6,0,.9),[D,WIT_],(q.ny>.6).astype(int)),D,x=(28,52),z=(75,84))
    T.zet(doos(5,75,y1,y1+8,34,37),None,WIT_,z=(34,37))
    for x in (7,29,51,73): T.zet(doos(x-1.5,x+1.5,y1+5,y1+8,0,55),None,WIT_,x=(x-2,x+2),z=(0,55))
    T.zet(doos(6,74,y1+6,y1+8,43,45),None,L,z=(43,45)); T.zet(lambda x,y,z:np.maximum(doos(6,74,y1+6.5,y1+7.5,37,44)(x,y,z),1.2-abs((x%5)-2.5)),None,WIT_,z=(37,44))
    c=T.teken(); c.outline(WIT_[4]); deur(c,cx,y1+1,L); stoep(c,cx,y1+4); return c
def laag(L=ROOD,D=PANR):
    """laag huis met een stoep onder een afdak"""
    W,H=80,104; T=Toneel(W,H,90); cx=40; y0,y1=60,92
    T.zet(doos(8,72,y0,y1,0,32),houtwand([(20,12,10,13),(60,12,10,13)],L),WIT_,z=(0,32)); T.zet(doos(7,73,y0,y1+1,0,7),baksteen(),BAKST,z=(0,7))
    T.zet(schilddak(3,77,y0-5,y1+6,30,58,14),pan,D,z=(30,58)); T.zet(doos(2,78,y0-6,y1+7,28,31),None,WIT_,z=(28,31))
    c=T.teken(); c.outline(WIT_[4]); deur(c,cx,y1+1,L); stoep(c,cx,y1+4); return c
def toko():
    """winkelhuis: rood hout, groen dak met opgewipte punten, lampions aan de gevel"""
    W,H=80,120; T=Toneel(W,H,110); cx=40; y0,y1=78,108
    T.zet(doos(9,71,y0,y1,0,55),houtwand([(20,11,10,13),(60,11,10,13),(24,41,10,10),(56,41,10,10)],ROOD),WIT_,z=(0,55)); T.zet(doos(8,72,y0,y1+1,0,7),baksteen(),BAKST,z=(0,7))
    def krul(x0,x1,ya,yb_,z0,zt):
        ym=(ya+yb_)/2; hw=(x1-x0)/2; xm=(x0+x1)/2
        def f(x,y,z):
            op=9*np.clip(abs(x-xm)/hw,0,1)**5; k=(zt-z0)/(yb_-ym); v=z-op-zt+abs(y-ym)*k
            return np.maximum.reduce(np.broadcast_arrays(v/np.hypot(k,1),x0-x,x-x1,z0+op-z,ya-y,y-yb_))
        return f
    T.zet(krul(2,78,y0+3,y1+8,54,77),lambda q:np.where(I(q.x)%6==0,1,np.where(I(q.x)%6==1,-.5,0))+np.where(q.y>112,.9,0)+np.where(abs(q.x-40)>31,.9,0),DAKG,z=(50,90)); T.zet(krul(4,76,y1-8,y1+12,34,41),lambda q:np.where(I(q.x)%6==0,1,np.where(I(q.x)%6==1,-.5,0)),DAKG,z=(33,52))
    for x in (12,68): T.zet(doos(x-1.5,x+1.5,y1+6,y1+9,0,36),None,ROOD,x=(x-2,x+2),z=(0,36))
    c=T.teken(); c.outline(WIT_[4]); deur(c,cx,y1+1,ROOD)
    for x in (27,53): y=y1-13; c.r(x-3,y,x+2,y+7,ROOD[4]); c.r(x-2,y+1,x+1,y+6,ROOD[1]); c.r(x-2,y+1,x-2,y+6,ROOD[0]); c.r(x-2,y,x+1,y,GOUD_[1]); c.r(x-2,y+7,x+1,y+7,GOUD_[1]); c.r(x-1,y+8,x,y+10,GOUD_[2])
    stoep(c,cx,y1+4); return c
def joglo():
    """breed huis met een laag dak rondom, een smaller steil dak erbovenop en een open voorgalerij op houten palen"""
    W,H=112,128; T=Toneel(W,H,110); cx=56; y0,y1=78,112
    T.zet(doos(12,100,y0,y1-8,0,38),houtwand([(27,13,11,14),(85,13,11,14)],HOUT),WIT_,z=(0,38)); T.zet(doos(8,104,y0,y1+2,0,5),baksteen(),BAKST,z=(0,5))
    rij=lambda q:np.where(q.nz<.2,1,np.where(I(q.z)%4==0,.9,0)); T.zet(schilddak(3,109,y0-4,y1+4,38,52,20),rij,PANR,z=(38,52)); T.zet(doos(29,83,y0+3,y1-7,44,56),lambda q:np.where(I(q.x)%6==0,1,0),HOUT,z=(44,56)); T.zet(schilddak(24,88,y0-2,y1-2,55,76,13),rij,PANR,z=(55,76))
    T.zet(doos(2,110,y0-5,y1+5,36,39),None,HOUT,z=(36,39)); T.zet(doos(23,89,y0-3,y1-1,53,56),None,HOUT,z=(53,56)); T.zet(cil(cx,(y0+y1)/2-2,2.5,2,75,81),None,GOUD_,z=(75,81))
    for x in (10,38,74,102): T.zet(cil(x,y1,2.2,2,5,37),None,HOUT,x=(x-3,x+3),z=(5,37))
    c=T.teken(); c.outline(HOUT[4]); deur(c,cx,y1-11,HOUT); c.r(cx-10,y1-10,cx+9,y1+3,STEEN[1])
    for y in range(y1-7,y1+4,4): c.r(cx-10,y,cx+9,y,STEEN[2])
    c.r(cx-11,y1-12,cx-11,y1+3,STEEN[4]); c.r(cx+10,y1-12,cx+10,y1+3,STEEN[4]); c.r(cx-11,y1+4,cx+10,y1+4,STEEN[4]); return c
def koepel():
    """wit huis met een groenblauwe koepel en twee slanke torens"""
    W,H=112,168; T=Toneel(W,H,160); cx=56; y0,y1=112,156
    boog=lambda q,x,z,b,h:(q.ny>.6)&(abs(q.x-x)<b)&(q.z>z)&(q.z<z+h-np.maximum(0,abs(q.x-x)-1)**2/b*.9)
    def muur(q):
        k=np.zeros(len(q.x),int); d=np.where(q.nz>.7,-.2,-.3); lijst=(q.ny>.6)&((abs(q.z-40)<1)|(abs(q.z-11)<.6)); d=np.where(lijst,1,d)
        for x in (28,84): w=boog(q,x,14,5,22); r=boog(q,x,12.5,7,26)&~w; d=np.where(w,np.where(abs(q.x-x)<.6,1.5,np.where(q.x<x,-.2,.6)),np.where(r,0,d)); k[w]=1; k[r]=2
        return d,[WIT_,RUIT,DAKG],k
    T.zet(doos(16,96,y0,y1,0,46),muur,WIT_,z=(0,46)); T.zet(doos(14,98,y0,y1+2,0,6),None,STEEN,z=(0,6)); T.zet(min_(doos(16,96,y0,y1,46,51),doos(19,93,y0+3,y1-3,40,60)),None,WIT_,z=(46,51))
    ym=(y0+y1)/2; T.zet(cil(cx,ym,24,13,46,54),lambda q:np.where(I(q.x)%7==0,1,0),WIT_,z=(46,54)); T.zet(draai(cx,ym,lambda z:27*np.sqrt(np.clip(1-((z-60)/30)**2,0,1))*np.where(z>78,1-(z-78)*.02,1),53,90,.55),lambda q:np.where(I(np.arctan2(q.x-cx,(q.y-ym)*1.8)*6)%3==0,.6,0),DAKG,z=(53,90)); T.zet(cil(cx,ym,1.6,1.5,88,97),None,GOUD_,z=(88,97)); T.zet(bol(cx,ym,97,3,2.5,3),None,GOUD_,z=(93,101))
    for x in (11,101):
        T.zet(cil(x,y1-6,6.5,5,0,84),lambda q:np.where(abs(q.z%26-24)<1,1,0),WIT_,x=(x-8,x+8),z=(0,84)); T.zet(cil(x,y1-6,9,7,66,69),None,DAKG,x=(x-10,x+10),z=(66,69)); T.zet(draai(x,y1-6,lambda z:8.5*np.sqrt(np.clip(1-((z-86)/13)**2,0,1)),83,99,.75),None,DAKG,x=(x-10,x+10),z=(83,99)); T.zet(cil(x,y1-6,1.2,1.2,98,105),None,GOUD_,x=(x-2,x+2),z=(98,105))
    c=T.teken(); c.outline(WIT_[4]); deur(c,cx,y1+1,DAKG); stoep(c,cx,y1+4); return c
def zuilen():
    """witte houten hal met vier zuilen en een topgevel met een rond raam"""
    W,H=112,136; T=Toneel(W,H,120); cx=56; y0,y1=80,116
    def gevel(q): r=np.hypot(q.x-cx,q.z-57); w=(q.ny>.6)&(r<6); k=np.where(w,1,0); return np.where(w,np.where((abs(q.x-cx)<.6)|(abs(q.z-57)<.6),1.5,0),np.where((q.ny>.6)&(r<8),1,np.where(I(q.z)%5==0,.8,-.3))),[WIT_,RUIT],k
    T.zet(doos(12,100,y0,y1,0,46),houtwand([(27,13,11,22),(85,13,11,22)],BLW),WIT_,z=(0,46)); T.zet(doos(8,104,y0,y1+9,0,6),None,STEEN,z=(0,6))
    T.zet(zadel_y(cx,48,y0-6,y1+8,46,74),lambda q:(np.where(q.ny>.6,gevel(q)[0],np.where(I(q.y)%6==0,1,0)),[BLW,WIT_,RUIT],np.where(q.ny>.6,1+gevel(q)[2],0)),BLW,z=(46,74)); T.zet(doos(8,104,y1-2,y1+10,43,47),None,WIT_,z=(43,47))
    for x in (13,38,74,99): T.zet(cil(x,y1+6,3.2,2.6,6,43),lambda q:np.where(I(q.x)%2==0,.5,0),WIT_,x=(x-4,x+4),z=(6,43)); T.zet(doos(x-4,x+4,y1+3,y1+9,6,9),None,WIT_,x=(x-5,x+5),z=(6,9))
    c=T.teken(); c.outline(WIT_[4]); deur(c,cx,y1+1,BLW); c.r(cx-11,y1-1,cx+10,y1,STEEN[0])
    for i in range(3): c.r(cx-12,y1+1+i*3,cx+11,y1+3+i*3,STEEN[0]); c.r(cx-12,y1+3+i*3,cx+11,y1+3+i*3,STEEN[2])
    c.r(cx-13,y1+1,cx-13,y1+9,STEEN[4]); c.r(cx+12,y1+1,cx+12,y1+9,STEEN[4]); c.r(cx-13,y1+10,cx+12,y1+10,STEEN[4]); return c
def puntdak():
    """huis uit het bos: hoog rieten puntdak, gevel met geschilderde banen"""
    W,H=80,120; T=Toneel(W,H,100); cx=40; y0,y1=82,112; KL=[HOUT,ROOD,GOUD_,WIT_,DAKG]
    def verf(q):
        v=q.ny>.6; i=abs(q.x-cx); z=q.z; k=np.zeros(len(q.x),int); p=I(i+z*.9)%14; k=np.where(v&(z>28),np.select([p<3,p<5,p<8,p<10],[1,3,4,2],0),0); band=v&(z>24)&(z<=28); k=np.where(band,np.where(I(q.x)//4%2==0,1,3),k)
        d=np.where(k==0,np.where(I(q.x)%6==0,.9,-.2),-.2); 
        for x in (19,61): w=v&(abs(q.x-x)<5)&(z>9)&(z<20); r=v&(abs(q.x-x)<6.5)&(z>7.5)&(z<21.5)&~w; k=np.where(w,5,np.where(r,3,k)); d=np.where(w,np.where(abs(q.x-x)<.6,1.5,.3),np.where(r,0,d))
        return d,KL+[RUIT],k
    T.zet(doos(9,71,y0,y1,0,28),verf,HOUT,z=(0,28)); T.zet(zadel_y(cx,30,y0,y1-1,26,62),verf,HOUT,z=(26,62)); T.zet(min_(zadel_y(cx,40,y0-6,y1+5,18,72),zadel_y(cx,34,y0-9,y1+9,0,62.5)),riet,STRO_,z=(18,72))
    T.zet(doos(8,72,y0,y1+1,0,5),baksteen(),BAKST,z=(0,5)); c=T.teken(); c.outline(HOUT[4]); deur(c,cx,y1+1,ROOD); stoep(c,cx,y1+4); return c
def markthal():
    """overdekte markt: drie ronde golfdaken op palen, open voorkant met waar op de toonbanken"""
    W,H=176,120; T=Toneel(W,H,110); y0,y1=74,112; K=(ROOD,GOUD_,GROENL)
    T.zet(doos(6,170,y0,y0+6,0,40),lambda q:np.where(I(q.z)%5==0,1,.6),HOUT,z=(0,40)); T.zet(doos(4,172,y0,y1,0,4),None,STEEN,z=(0,4))
    for i,cx in enumerate((32,88,144)):
        def f(x,y,z,cx=cx): return np.maximum.reduce(np.broadcast_arrays((np.hypot((x-cx)/29,(z-40)/20)-1)*20,y0-4-y,y-y1-4,40-z))
        T.zet(f,lambda q:np.where(q.ny>.6,np.where(I(q.x)//4%2==0,-.6,.2),np.where(I(q.y)%6==0,.9,0)),K[i],x=(cx-30,cx+30),z=(40,60))
        if i!=1: T.zet(doos(cx-21,cx+21,y1-16,y1-4,4,14),lambda q:np.where((q.ny>.6)&(I(q.x)%7==0),1,0),HOUT,x=(cx-22,cx+22),z=(4,14))
    T.zet(doos(3,173,y1+1,y1+4,37,41),None,WIT_,z=(37,41))
    for x in (5,60,116,171): T.zet(doos(x-2,x+2,y1,y1+4,0,38),None,WIT_,x=(x-3,x+3),z=(0,38))
    c=T.teken(); c.outline(HOUT[4])
    for i,cx in ((0,32),(2,144)):
        for j in range(2):
            for q in range(7): bol10(c,cx-20+q*6-(j==1)*0,y1-30+j*5,((OKER,ROOD,GROENL,ROZE)[(q+j*2+i)//2%4]))
    return c
def kookpot():
    """moksi patu: de smeltkroes als monument op de rotonde, een reuzenpot op drie poten met pruttelende stoofpot"""
    W,H=80,96; T=Toneel(W,H,80); cx,cy=40,64; P_=hx('b0a8c0','807890','585070','403858','281c38'); SO=hx('f8d878','f0a848','d87838','a85030','582828')
    T.zet(cil(cx,cy,37,20,0,5),lambda q:np.where((q.nz<.6)&(I(np.arctan2(q.x-cx,q.y-cy)*12)%4==0),1,0),STEEN,z=(0,5))
    for a in (-19,0,19): T.zet(cil(cx+a,cy+(9 if a==0 else 3),3,2.6,5,16),None,P_,x=(cx+a-4,cx+a+4),z=(5,16))
    T.zet(draai(cx,cy,lambda z:28*np.sqrt(np.clip(1-((z-31)/23)**2,0,1)),10,42,.55),lambda q:np.where(abs(q.z-34)<1,1,0),P_,z=(10,42)); T.zet(min_(cil(cx,cy,28,15,42,47),cil(cx,cy,24,12,40,60)),None,P_,z=(42,47)); T.zet(cil(cx,cy,24.5,12.5,40,43.5),lambda q:np.where(np.sin(q.x*.5+np.sin(q.y*.7))+np.sin(q.y*.9)>1,-1,0),SO,z=(40,44),schaduw=False)
    for x,y,r,R in ((30,60,4,GROENL),(46,58,4,ROOD),(52,65,3.5,OKER),(37,68,3.5,ROZE),(26,66,3,OKER)): T.zet(bol(x,y,44,r,r*.8,r),None,R,x=(x-5,x+5),z=(40,49))
    for s in (-1,1): T.zet(lambda x,y,z,s=s:np.hypot(np.hypot(x-cx-s*30,z-36)-6,y-cy)-2,None,GOUD_,x=(cx+s*30-9,cx+s*30+9),z=(27,46))
    c=T.teken(); c.outline(P_[4]); return c
def palm():
    """slanke koningspalm: gladde stam, volle kroon van boven gezien"""
    c=C(32,56); r=random.Random(2)
    for y in range(22,54): b=2 if y<46 else 3; c.r(16-b,y,15+b,y,HOUT[2]); c.r(16-b,y,16-b+1,y,HOUT[0]); c.r(15+b,y,15+b,y,HOUT[3]); y%5==0 and c.r(16-b,y,15+b,y,HOUT[3])
    for a,l,t in ((200,13,3),(340,13,3),(255,12,3),(285,12,3),(165,14,2),(15,14,2),(225,14,1),(315,14,1),(135,13,1),(45,13,2),(180,15,1),(0,15,2),(95,11,1),(75,11,2)):
        A=math.radians(a)
        for q in range(l*2):
            u=q/2/l; x=16+math.cos(A)*l*u; y=15-math.sin(A)*8*u+9*u*u; b=2.6*math.sin(math.pi*min(1,.25+u*.8))
            for j in range(-int(b+.5),int(b+.5)+1): c.p(int(x+(j*.4 if abs(math.cos(A))<.5 else 0)),int(y+j),GROENL[t if j>0 else max(0,t-1)])
    c.outline(GROENL[4]); return c
GEBS=dict(heren=heren,heren_blauw=lambda:heren(BLW),laag=laag,laag_groen=lambda:laag(GROENL),toko=toko,joglo=joglo,puntdak=puntdak,koepel=koepel,zuilen=zuilen,markthal=markthal,kookpot=kookpot)
if __name__=='__main__':
    b=Image.new('RGB',(620,360),(168,208,104)); x=y=4; hh=0
    for n,f in GEBS.items():
        o=f()
        if x+o.w>616: x=4; y+=hh+6; hh=0
        i=Image.fromarray(o.a.astype('uint8'),'RGBA'); b.paste(i,(x,y),i); x+=o.w+6; hh=max(hh,o.h)
    b=b.crop((0,0,620,y+hh+4)); b.resize((b.width*3,b.height*3),0).save(sys.argv[1])
