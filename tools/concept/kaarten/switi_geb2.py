"""Ronde 2 van de gebouwen en spullen van Switi Moksi City: elk huis een eigen vorm, materiaal en kleur (Jordi, 30 dec: "de huisjes [zijn] toch allemaal wel vrij vergelijkbaar").
python3 switi_geb2.py <uit.png> = proefvel"""
import sys
from switi_geb import *
import switi_geb as g1
LEI=hx('b8c0d0','8890a8','606880','404860','282840'); GEEL_=hx('f8f0b0','f8d878','e0b050','a87838','583820'); ROZ=hx('f8d0c8','f0a0a0','c87080','884860','482838'); TUR=hx('b0f0d8','70d0b8','48a0a0','307080','203848')
STEENR=hx('e89070','c86050','a04040','702838','401828'); BAMB=hx('f8e0a0','e0b868','b88848','805830','483020'); LEEM=hx('f0c090','d89860','a86848','704030','402820'); PAARS=hx('e0b0f0','b078d0','8050a0','503070','301840')
def lei(q):
    zij=abs(q.nx)>.4; u=I(np.where(zij,q.y,q.x)); r=I(q.z)//4; return np.where(q.nz<.2,1,np.where(I(q.z)%4==0,.8,0)+np.where((u+r%2*4)%8==0,.5,0))
def balkon(verd=2,L=GROENL):
    """wit houten balkonhuis met een steil leien dak; twee of drie verdiepingen"""
    h=58+(verd-2)*26; W,H=80,h+92; T=Toneel(W,H,h+50); cx=40; y1=H-14; y0=y1-30
    r=[(20,12,9,14),(60,12,9,14)]+[(x,41+26*i,9,11) for i in range(verd-1) for x in(20,40,60)]
    T.zet(doos(8,72,y0,y1,0,h),houtwand(r,L),WIT_,z=(0,h)); T.zet(doos(7,73,y0,y1+1,0,8),baksteen(),BAKST,z=(0,8))
    T.zet(schilddak(3,77,y0-4,y1+8,h-2,h+38,13),lei,LEI,z=(h-2,h+38)); T.zet(doos(2,78,y0-5,y1+9,h-4,h-1),None,WIT_,z=(h-4,h-1))
    for dx in((-17,17) if verd==3 else (0,)):
        c_=cx+dx; kap=lambda q,c_=c_:((q.ny>.6)&(abs(q.x-c_)<4)&(q.z>h+6)&(q.z<h+15))
        T.zet(doos(c_-8,c_+8,y1-14,y1+3,h,h+17),lambda q,k=kap,c_=c_:(np.where(k(q),np.where(abs(q.x-c_)<.6,-1.5,0),-.3),[WIT_,RUIT],k(q).astype(int)),WIT_,x=(c_-9,c_+9),z=(h,h+17)); T.zet(zadel_y(c_,10.5,y1-18,y1+4,h+16,h+25),lambda q:(np.where(q.ny>.6,0,.9),[LEI,WIT_],(q.ny>.6).astype(int)),LEI,x=(c_-12,c_+12),z=(h+16,h+25))
    for i in range(verd-1):
        z=34+26*i; T.zet(doos(5,75,y1,y1+8,z,z+3),None,WIT_,z=(z,z+3)); T.zet(doos(6,74,y1+6,y1+8,z+9,z+11),None,L,z=(z+9,z+11)); T.zet(lambda x,y,zz,z=z:np.maximum(doos(6,74,y1+6.5,y1+7.5,z+3,z+10)(x,y,zz),1.2-abs((x%5)-2.5)),None,WIT_,z=(z+3,z+10))
    for x in (7,29,51,73): T.zet(doos(x-1.5,x+1.5,y1+5,y1+8,0,h-3),None,WIT_,x=(x-2,x+2),z=(0,h-3))
    c=T.teken(); c.outline(WIT_[4]); deur(c,cx,y1+1,L); stoep(c,cx,y1+4); return c
def trapgevel():
    """bakstenen huis met een trapgevel, witte lijsten en een hijsbalk"""
    W,H=80,144; T=Toneel(W,H,120); cx=40; y1=136; y0=y1-34
    def top(x): d=np.abs(x-cx); return 100-np.ceil(np.maximum(0,d-6)/6.5)*8
    def f(x,y,z): return np.maximum.reduce(np.broadcast_arrays(np.abs(x-cx)-32,y1-5-y,y-y1,-z,(z-top(x))))
    def gevel(q):
        v=q.ny>.6; d,k=baksteen()(q),np.zeros(len(q.x),int); rand=(q.z>top(q.x)-2.5); d=np.where(rand,0,d); k[rand]=1; band=v&((abs(q.z-34)<1.5)|(abs(q.z-62)<1.5)); d=np.where(band,0,d); k[band]=1
        for x,z,b,h in((20,12,10,15),(60,12,10,15),(22,41,10,14),(40,41,10,14),(58,41,10,14),(40,69,10,13)):
            i=q.x-x; w=v&(abs(i)<b/2)&(q.z>z)&(q.z<z+h); r=v&(abs(i)<b/2+1.6)&(q.z>z-1.6)&(q.z<z+h+1.6)&~w; d=np.where(w,np.where((abs(i)<.6)|(abs(q.z-z-h/2)<.6),-1.5,np.where(q.z-z+i<h/2,.8,-.2)),np.where(r,-.3,d)); k[w]=2; k[r]=1
        return d,[STEENR,WIT_,RUIT],k
    T.zet(zadel_y(cx,31,y0,y1-4,58,90),lei,LEI,z=(58,90)); T.zet(doos(9,71,y0,y1-4,0,58),None,STEENR,z=(0,58)); T.zet(f,gevel,STEENR,z=(0,101)); T.zet(doos(38,42,y1-2,y1+7,86,90),None,HOUT,z=(86,90))
    c=T.teken(); c.outline(STEENR[4]); deur(c,cx,y1-1,GROENL); stoep(c,cx,y1+2); return c
def terrashuis(M=GEEL_,L=TUR):
    """gepleisterd huis met bogen beneden, een groot dakterras met plantenbakken en een zonnedak"""
    W,H=80,128; T=Toneel(W,H,110); cx=40; y1=118; y0=y1-38
    def boogmuur(q):
        v=q.ny>.6; d=np.where(q.nz>.7,.1,-.2); k=np.zeros(len(q.x),int); band=v&(abs(q.z-31)<1.6); k[band]=1
        for x in(19,61):
            i=abs(q.x-x); z1=22-np.maximum(0,i-1)**2/8*1.1; w=v&(i<7)&(q.z>8)&(q.z<z1); r=v&(i<9)&(q.z>6)&(q.z<z1+3)&~w; k[w]=2; k[r]=1; d=np.where(w,np.where((abs(q.x-x)<.6)|(abs(q.z-15)<.6),-1.5,np.where(q.x<x,.7,0)),d)
        for x in(26,54):
            w=v&(abs(q.x-x)<5)&(q.z>39)&(q.z<51); r=v&(abs(q.x-x)<7)&(q.z>37.5)&(q.z<52.5)&~w; k[w]=2; k[r]=3; d=np.where(w,np.where(abs(q.x-x)<.6,-1.5,.2),d)
        return d,[M,WIT_,RUIT,L],k
    T.zet(doos(6,74,y0,y1,0,32),boogmuur,M,z=(0,32)); T.zet(doos(12,68,y0,y1-7,32,58),boogmuur,M,z=(32,58))
    T.zet(min_(doos(6,74,y0,y1+1,31,37),doos(9,71,y0,y1-2,34,60)),None,WIT_,z=(31,37)); T.zet(min_(doos(10,70,y0-1,y1-6,57,63),doos(13,67,y0+2,y1-9,60,70)),None,WIT_,z=(57,63))
    for x in(20,60): T.zet(doos(x-1,x+1,y1-12,y1-10,60,80),None,HOUT,x=(x-2,x+2),z=(60,80)); T.zet(doos(x-1,x+1,y0+5,y0+7,60,84),None,HOUT,x=(x-2,x+2),z=(60,84))
    T.zet(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(16-x,x-64,y0+3-y,y-y1+9,abs(z-82+(y-y0)*.12)-1.3)),lambda q:(np.where(q.nz>.4,-.2,.6),[ROOD,WIT_],(I(q.x-16)//6%2)),ROOD,z=(74,86))
    T.zet(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(16-x,x-64,abs(y-y1+8.5)-1,z-79,73+np.where(np.abs((x-16)%6-3)>2,1.5,0)-z)),lambda q:(np.full(len(q.x),.9),[ROOD,WIT_],(I(q.x-16)//6%2)),ROOD,z=(72,80))
    c=T.teken(); c.outline(M[4]); deur(c,cx,y1+1,L); stoep(c,cx,y1+4)
    for x in range(10,71,10): 
        if abs(x-40)>5: clump(c,x,y1-37,4,BLAD,random.Random(x)); c.r(x-1,y1-39,x,y1-38,MAG); 
    return c
def winkel():
    """rood geverfd winkelhuis: groen geglazuurd dak met opgewipte punten, gouden bord, lampions"""
    W,H=80,128; T=Toneel(W,H,116); cx=40; y1=116; y0=y1-30; R_=hx('f8a088','e05048','b03040','782038','401828')
    def muur(q):
        v=q.ny>.6; k=np.zeros(len(q.x),int); d=np.where(I(q.x)%8==0,.8,-.2)
        for x,z,b,h in((20,11,10,13),(60,11,10,13),(24,48,9,9),(56,48,9,9)): i=q.x-x; w=v&(abs(i)<b/2)&(q.z>z)&(q.z<z+h); r=v&(abs(i)<b/2+1.6)&(q.z>z-1.6)&(q.z<z+h+1.6)&~w; k[w]=1; k[r]=2; d=np.where(w,np.where((I(i+20)%4==0)|(I(q.z-z)%5==4),1.4,-.6),np.where(r,-.2,d))
        return d,[R_,GOUD_,GOUD_],k
    T.zet(doos(9,71,y0,y1,0,62),muur,R_,z=(0,62)); T.zet(doos(8,72,y0,y1+2,0,5),None,STEEN,z=(0,5))
    def krul(x0,x1,ya,yb_,z0,zt):
        ym=(ya+yb_)/2; hw=(x1-x0)/2; xm=(x0+x1)/2; k_=(zt-z0)/(yb_-ym)
        def f(x,y,z): op=9*np.clip(abs(x-xm)/hw,0,1)**5; v=z-op-zt+abs(y-ym)*k_; return np.maximum.reduce(np.broadcast_arrays(v/np.hypot(k_,1),x0-x,x-x1,z0+op-z,ya-y,y-yb_))
        return f
    pn=lambda q:np.where(I(q.x)%6==0,.9,np.where(I(q.x)%6==1,-.5,0))+np.where(abs(q.x-40)>32,.9,0)
    T.zet(krul(2,78,y0+2,y1+9,61,84),pn,GROENL,z=(59,100)); T.zet(krul(4,76,y1-10,y1+12,34,44),pn,GROENL,z=(33,54))
    for x in(12,68): T.zet(cil(x,y1+8,2.2,2,0,36),None,GOUD_,x=(x-3,x+3),z=(0,36))
    c=T.teken(); c.outline(R_[4]); deur(c,cx,y1+1,R_)
    for x in(25,55):
        y=y1-24; c.r(x-4,y,x+3,y+8,R_[4]); c.r(x-3,y+1,x+2,y+7,ROOD[1]); c.r(x-3,y+2,x-3,y+6,ROOD[0]); c.r(x,y+1,x,y+7,GOUD_[1]); c.r(x-1,y+9,x,y+11,GOUD_[1])
    stoep(c,cx,y1+4); return c
def bamboehuis():
    """breed bamboe huis met een dubbel dak van donkere pannen en een open voorgalerij"""
    W,H=112,128; T=Toneel(W,H,110); cx=56; y0,y1=78,112
    def wand(q):
        v=q.ny>.6; d=np.where((I(q.x)//4+I(q.z)//4)%2==0,.5,-.4); k=np.zeros(len(q.x),int)
        for x in(27,85): w=v&(abs(q.x-x)<6)&(q.z>13)&(q.z<27); r=v&(abs(q.x-x)<8)&(q.z>11)&(q.z<29)&~w; k[w]=1; k[r]=2; d=np.where(w,np.where(I(q.x-x+20)%4==0,1.5,.2),np.where(r,0,d))
        return d,[BAMB,RUIT,HOUT],k
    T.zet(doos(12,100,y0,y1-8,0,38),wand,BAMB,z=(0,38)); T.zet(doos(8,104,y0,y1+2,0,5),None,STEEN,z=(0,5)); rij=lambda q:np.where(q.nz<.2,1,np.where(I(q.z)%4==0,.9,0)); D=hx('e8a878','b87050','884838','583028','302028')
    T.zet(schilddak(3,109,y0-4,y1+4,38,52,20),rij,D,z=(38,52)); T.zet(schilddak(24,88,y0-2,y1-2,50,80,16),rij,D,z=(50,80)); T.zet(doos(2,110,y0-5,y1+5,36,39),None,HOUT,z=(36,39)); T.zet(doos(37,75,(y0+y1)/2-4,(y0+y1)/2,79,82),None,BAMB,z=(79,82))
    for x in (10,38,74,102): T.zet(cil(x,y1,2.2,2,5,37),None,HOUT,x=(x-3,x+3),z=(5,37))
    c=T.teken(); c.outline(HOUT[4]); deur(c,cx,y1-11,HOUT); c.r(cx-10,y1-10,cx+9,y1+3,STEEN[1])
    for y in range(y1-7,y1+4,4): c.r(cx-10,y,cx+9,y,STEEN[2])
    c.r(cx-11,y1-12,cx-11,y1+3,STEEN[4]); c.r(cx+10,y1-12,cx+10,y1+3,STEEN[4]); c.r(cx-11,y1+4,cx+10,y1+4,STEEN[4]); return c
def ovaalhut():
    """open ronde hut: laag palmbladdak op palen, hangmatten eronder"""
    W,H=96,112; T=Toneel(W,H,96); cx,cy=48,82
    T.zet(cil(cx,cy,37,20,0,2),lambda q:np.where((I(q.x)*3+I(q.y)*5)%23==0,.8,0),LEEM,z=(0,2))
    for x,y in((13,82),(83,82),(30,96),(66,96),(48,66)): T.zet(cil(x,y,2.2,2,2,46),None,HOUT,x=(x-3,x+3),z=(2,46))
    for a,b,R in((13,48,ROOD),(48,83,TUR)): f,X,Z=kabel([(a+(b-a)*t,92,13+30*(t-.5)**2,1.8+2.6*math.sin(math.pi*t)) for t in np.linspace(0,1,7)],2); T.zet(f,lambda q:(np.zeros(len(q.x)),[R,WIT_],I(q.x)//3%2),R,x=X,z=Z)
    T.zet(draai(cx,cy,lambda z:45-(z-42)*1.12+3*np.sin((z-42)*.12),42,79,.46),lambda q:np.where(I(q.z)%6==0,1,0)+np.where(I(np.arctan2(q.x-cx,(q.y-cy)*1.9)*14)%3==0,.5,-.2),BAMB,z=(42,79)); T.zet(cil(cx,cy,4,3,77,81),None,HOUT,z=(77,81))
    c=T.teken(); c.outline(HOUT[4]); return c
def klokhuis():
    """bakstenen gebouw met een witte zuilengalerij en een hoge witte houten klokkentoren"""
    W,H=112,208; T=Toneel(W,H,196); cx=56; y1=196; y0=y1-34
    def muur(q):
        v=q.ny>.6; d,k=baksteen()(q),np.zeros(len(q.x),int)
        for x in(20,37,75,92):
            for z in(40,): i=q.x-x; w=v&(abs(i)<4.5)&(q.z>z)&(q.z<z+14); r=v&(abs(i)<6.5)&(q.z>z-2)&(q.z<z+16)&~w; k[w]=2; k[r]=1; d=np.where(w,np.where((abs(i)<.6)|(abs(q.z-z-7)<.6),-1.5,.2),np.where(r,-.2,d))
        return d,[STEENR,WIT_,RUIT],k
    T.zet(doos(8,104,y0,y1-6,0,62),muur,STEENR,z=(0,62)); T.zet(doos(6,106,y1-8,y1+4,31,35),None,WIT_,z=(31,35)); T.zet(doos(6,106,y0,y1+6,0,5),None,STEEN,z=(0,5))
    for x in(10,26,42,70,86,102): T.zet(cil(x,y1+1,2.6,2.2,5,31),None,WIT_,x=(x-4,x+4),z=(5,31))
    T.zet(schilddak(4,108,y0-4,y1-2,60,82,16),lei,LEI,z=(60,82)); T.zet(doos(3,109,y0-5,y1-1,59,62),None,WIT_,z=(59,62)); ty0,ty1=y1-34,y1-18
    def toren(q):
        v=q.ny>.6; d=np.where(I(q.z)%5==0,.8,-.3); k=np.zeros(len(q.x),int); r=np.hypot(q.x-cx,q.z-112); w=v&(r<8); d=np.where(w,np.where(r>6.7,2,-.5),d); d=np.where(v&(abs((q.z-111)-abs(q.x-cx))<1)&(abs(q.x-cx)<5)&(q.z>110),3,d); k[w]=1
        u=v&(abs(q.x-cx)<5)&(q.z>85)&(q.z<96); k[u]=2; d=np.where(u,np.where(I(q.z)%3==0,1.4,.6),d)
        return d,[WIT_,WIT_,GROENL],k
    T.zet(doos(cx-14,cx+14,ty0,ty1,60,124),toren,WIT_,x=(cx-15,cx+15),z=(60,124)); T.zet(doos(cx-17,cx+17,ty0-2,ty1+3,100,103),None,WIT_,x=(cx-18,cx+18),z=(100,103)); T.zet(doos(cx-17,cx+17,ty0-2,ty1+3,123,127),None,WIT_,x=(cx-18,cx+18),z=(123,127))
    ym=(ty0+ty1)/2; T.zet(draai(cx,ym,lambda z:15-(z-127)*.5+2*np.sin((z-127)*.3),127,155,.7),lei,LEI,x=(cx-18,cx+18),z=(127,155)); T.zet(cil(cx,ym,1,1,154,164),None,GOUD_,x=(cx-2,cx+2),z=(154,164))
    c=T.teken(); c.outline(STEENR[4]); deur(c,cx,y1-6,GROENL); c.r(cx-11,y1-5,cx+10,y1+5,STEEN[0])
    for y in(y1-2,y1+2): c.r(cx-11,y,cx+10,y,STEEN[2])
    c.r(cx-12,y1-5,cx-12,y1+5,STEEN[4]); c.r(cx+11,y1-5,cx+11,y1+5,STEEN[4]); c.r(cx-12,y1+6,cx+11,y1+6,STEEN[4]); return c
# ---- spullen
def keuken():
    """buitenkeuken: een kookpot op een houtvuur, een lange tafel met kommen en een golfplaten afdak met slingerlampjes"""
    W,H=96,80; T=Toneel(W,H,70); P_=hx('b0a8c0','807890','585070','403858','281c38'); SO=hx('f8d878','f0a848','d87838','a85030','582828')
    for x in(6,90): T.zet(doos(x-2,x+2,46,50,0,50),None,HOUT,x=(x-3,x+3),z=(0,50)); T.zet(doos(x-2,x+2,64,68,0,43),None,HOUT,x=(x-3,x+3),z=(0,43))
    T.zet(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(2-x,x-94,30-y,y-68,abs(z-54+(y-30)*.27)-1.5)),lambda q:(np.where(I(q.x)%6==0,.9,np.where(I(q.x)%6==1,-.4,0)),[TUR,WIT_,ROOD,WIT_],I(q.x)//8%4),TUR,z=(40,60))
    T.zet(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(2-x,x-94,abs(y-68)-1.2,z-45,37+np.where(np.abs(x%8-4)>2.8,1.5,0)-z)),lambda q:(np.full(len(q.x),.9),[TUR,WIT_,ROOD,WIT_],I(q.x)//8%4),TUR,z=(36,46))
    T.zet(doos(43,88,66,76,0,11),lambda q:np.where((q.ny>.6)&(I(q.x)%8==0),1,0),HOUT,x=(41,91),z=(0,11))
    cx,cy=24,72
    for a in(-9,-3,3,9): T.zet(cil(cx+a,cy+3,3.2,2.6,0,5),None,STEEN,x=(cx+a-4,cx+a+4),z=(0,5))
    T.zet(draai(cx,cy,lambda z:13*np.sqrt(np.clip(1-((z-14)/11)**2,0,1)),5,20,.55),None,P_,x=(8,38),z=(5,20)); T.zet(min_(cil(cx,cy,13.5,7.4,19,22),cil(cx,cy,11,5.6,18,30)),None,P_,x=(8,38),z=(19,22)); T.zet(cil(cx,cy,11.4,6,19,21.3),None,SO,x=(8,38),z=(19,22),schaduw=False)
    c=T.teken(); c.outline(HOUT[4])
    for x,R in((19,GROENL),(25,ROOD),(22,OKER)): c.r(x,50+x%3,x+1,51+x%3,R[1])
    for x,t in((14,0),(18,3),(22,1),(26,4),(30,1)): c.r(x,71-t,x+3,75,ROOD[1]); c.r(x+1,69-t,x+2,71-t,ROOD[1]); c.r(x+1,73-t,x+2,75,GOUD_[1]); c.r(x+1,75,x+2,75,GOUD_[0])
    c.r(11,75,35,78,HOUT[4]); c.r(12,76,34,77,HOUT[1]); c.r(12,77,34,77,HOUT[2]); [c.r(x,76,x,77,HOUT[4]) for x in(18,27)]
    for i,x in enumerate(range(48,85,8)): R=(ROOD,TUR,GOUD_,WIT_,GROENL)[i]; c.r(x-1,56,x+5,61,HOUT[4]); c.r(x,57,x+4,60,R[1]); c.r(x,57,x+4,58,(SO[1],WIT_[0])[i%2])
    return c
def bus():
    """beschilderde bus, zijkant naar voren"""
    W,H=64,64; T=Toneel(W,H,48); y0,y1=39,59
    def zij(q):
        v=q.ny>.6; k=np.zeros(len(q.x),int); d=np.full(len(q.x),-.1); golf=q.z<17+4*np.sin(q.x*.16); k=np.where(v&golf,1,0); k=np.where(v&(abs(q.z-17-4*np.sin(q.x*.16))<1.2),2,k)
        for x in(10,21,32,43): w=v&(abs(q.x-x)<4.6)&(q.z>21)&(q.z<31); k=np.where(w,3,k); d=np.where(w,np.where(q.x+q.z-x<24,-.8,.2),d)
        w=v&(q.x>50)&(q.x<58)&(q.z>7)&(q.z<31); k=np.where(w,3,k); d=np.where(w,np.where(abs(q.x-54)<.6,2,.2),d)
        z=v&(np.hypot(q.x-20,q.z-12)<4.4); k=np.where(z,2,k); z=v&(np.hypot(q.x-34,q.z-11)<3.6); k=np.where(z,4,k)
        return d,[TUR,ROOD,GOUD_,RUIT,PAARS],k
    T.zet(doos(4,60,y0+2,y1-1,0,6),None,hx('585070','504868','403858','382f50','281c38'),z=(0,6)); T.zet(doos(2,62,y0,y1,5,34),zij,TUR,z=(5,34)); T.zet(doos(4,60,y0+1,y1-1,34,36),lambda q:np.where(I(q.x)%10==0,1,0),WIT_,z=(34,36))
    for x in(14,45): T.zet(lambda x_,y,z,x=x:np.maximum(np.hypot(x_-x,z-6)-6,abs(y-y1+1)-2.5),lambda q,x=x:np.where(np.hypot(q.x-x,q.z-6)<2.6,-3,1),hx('b8b0c0','888098','585070','403858','281c38'),x=(x-7,x+7),z=(0,13))
    for x,R in((14,ROOD),(31,GOUD_),(48,GROENL)): T.zet(doos(x-6,x+6,y0+7,y1-7,36,40),lambda q,x=x:np.where(abs(abs(q.x-x)-3)<.8,2,0),R,x=(x-8,x+8),z=(36,42))
    c=T.teken(); c.outline(hx('403858')[0]); return c
def taxiboot(K=ROOD,L=TUR,mensen=True):
    """lange houten taxiboot met een geschilderde romp en een zonnedak; past in 64x64 (een los figuur in de game)"""
    W,H=64,64; T=Toneel(W,H,50); cy=46
    half=lambda x:7*np.sqrt(np.clip(1-(np.abs(x-31)/31)**3,0,1)); op=lambda x:7+5*np.clip(np.abs(x-31)/31,0,1)**4
    T.zet(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(np.abs(y-cy)-half(x)*(.7+.3*z/8),z-op(x),-z)),lambda q:(np.where(q.nz>.6,.4,0),[L,WIT_,K,HOUT],np.where(q.nz>.6,3,np.where(q.z>op(q.x)-2.2,1,np.where((q.z>2.5)&(I(q.x)%10<5),2,0)))),L,z=(0,13))
    for x in(14,31,48):
        for y in(cy-4,cy+4): T.zet(cil(x,y,1,1,7,30),None,HOUT,x=(x-2,x+2),z=(7,30))
    T.zet(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(9-x,x-53,cy-9-y,y-cy-6,abs(z-31+(y-cy)**2*.03)-1.2)),lambda q:(np.where(q.nz>.4,-.1,.5),[K,WIT_],I(q.x-9)//6%2),K,z=(26,34))
    c=T.teken(); c.outline(HOUT[4])
    if mensen:                                                  # passagiers op de banken, half achter de rand
        for x,H_,S_ in((22,HOUT,GOUD_),(39,LEI,ROOD)):
            y=cy-20; c.r(x-3,y-1,x+4,y+6,HOUT[4]); c.r(x-2,y,x+3,y+5,H_[2]); c.r(x-1,y,x+2,y,H_[1]); c.r(x-1,y+3,x+3,y+5,LEEM[0]); c.p(x,y+4,HOUT[4]); c.p(x+3,y+4,HOUT[4]); c.r(x-4,y+7,x+5,y+11,HOUT[4]); c.r(x-3,y+7,x+4,y+11,S_[1]); c.r(x-3,y+9,x+4,y+11,S_[2])
    return c
def korjaal(K=ROOD,vracht=True):
    """smalle boomstamboot met vracht en een geschilderde boeg"""
    W,H=64,32; T=Toneel(W,H,18); cy=22; half=lambda x:4.6*np.sqrt(np.clip(1-(np.abs(x-31)/31)**4,0,1)); op=lambda x:5+5*np.clip(np.abs(x-31)/31,0,1)**4
    T.zet(lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(np.abs(y-cy)-half(x),z-op(x),-z,np.where((np.abs(y-cy)<half(x)-1.4)&(z>3)&(np.abs(x-31)<27),1,-9))),lambda q:(np.where(q.z<3.6,.8,0),[HOUT,K,WIT_],np.where(np.abs(q.x-31)>25,1,np.where(np.abs(q.x-31)>23,2,0))),HOUT,z=(0,11))
    if vracht:
        for x,R in((18,GROENL),(23,GOUD_),(28,GROENL),(38,ROOD),(43,OKER)): T.zet(bol(x,cy,5,3.4,2.6,3.4),None,R,x=(x-4,x+4),z=(1,9))
    c=T.teken(); c.outline(HOUT[4]); return c
def lelie2(bloem=True):
    """reuzenlelie: een drijvend bord met een opstaande rand (roze van buiten) en een bloem die boven het blad uitsteekt"""
    W,H=32,32; T=Toneel(W,H,16); cx,cy=16,22; R=hx('f8c0c8','d88098','a85070','703858','302028')
    T.zet(cil(cx,cy,14,8.5,0,2),lambda q:(np.where(q.nz<.5,.5,np.where((abs(np.sin(np.arctan2((q.y-cy)*1.6,q.x-cx)*4))<.2)|(abs(np.hypot((q.x-cx)/14,(q.y-cy)/8.5)-.5)<.05),1,0)),[GROENL,R],(q.nz<.5).astype(int)),GROENL,z=(0,2))
    T.zet(lambda x,y,z:np.maximum(cil(cx,cy,14.4,8.9,0,3.4)(x,y,z),-cil(cx,cy,13.2,7.8,-1,9)(x,y,z)),lambda q:(np.where(q.nz>.6,-.6,.2),[R,GROENL],((q.nz>.6)|(q.y<cy-1)).astype(int)),GROENL,z=(0,5))
    c=T.teken(); c.outline(GROENL[4])
    if not bloem: return c
    for dx,dy,s in((-4,0,1),(3,0,1),(-2,-3,0),(1,-3,0),(0,1,0),(-1,1,0)): c.r(15+dx-1,18+dy-1,15+dx+2,18+dy+2,R[3])
    for dx,dy,s in((-4,0,1),(3,0,1),(-2,-3,0),(1,-3,0),(0,1,0),(-1,1,0)): c.r(15+dx,18+dy,15+dx+1,18+dy+1,WIT_[0] if not s else R[0])
    c.r(15,17,16,17,GOUD_[1]); return c
def riet():
    """oeverriet met pluimen, in het water"""
    c=C(16,32); r=random.Random(5)
    for x,h_,s in((3,17,-2),(12,16,2),(6,22,-1),(10,20,1),(8,25,0)):
        for i in range(h_): X=x+int(s*(i/h_)**2*2); c.r(X,30-i,X+1,30-i,GROENL[1 if i>h_*.6 else 2])
        X=x+s*2; c.r(X,30-h_-4,X+1,30-h_+2,HOUT[2]); c.r(X,30-h_-4,X,30-h_+1,HOUT[1])
    c.outline(GROENL[4]); K=hx('a0e0c0','388880'); c.a[29:]=0; c.r(1,28,14,28,K[1]); c.r(0,29,15,29,K[0]); c.r(3,30,12,30,K[0]); return c
def bolder():
    """meerpaal op een steiger"""
    c=C(16,16); c.r(4,2,11,14,HOUT[4]); c.r(5,3,10,13,HOUT[2]); c.r(5,3,6,13,HOUT[1]); c.r(5,3,10,5,HOUT[0]); c.r(5,8,10,9,WIT_[0]); c.r(5,9,10,9,WIT_[2]); return c
def kapok():
    """reuzenboom: brede kruin uit losse bladplukken, stam met plankwortels; links en rechts gespiegeld"""
    W,H=96,120; c=C(W,H); cx=48
    for y in range(58,118):
        k=8+int(max(0,(y-84)/32)**2*20)
        for x in range(cx-k,cx+k):
            u=(x-cx)/k; f=abs(u); t=1 if u<-.45 else 2 if u<.35 else 3
            if y>84 and (.30<f<.42 or .66<f<.74): t=4
            elif y>84 and (.42<f<.52 or .74<f<.82): t=max(0,t-1)
            if y>112-(0) and int(f*k)%9>6 and y>114: continue
            c.p(x,y,HOUT[t])
    c.outline(HOUT[4]); b=C(W,H); rr=random.Random(4); K=[BLAD[1],BLAD[1],BLAD[2],BLAD[3],BLAD[4]]
    for x,y,r in((30,62,9),(48,64,9),(14,54,9),(22,46,11),(38,54,11),(12,40,9),(48,50,11),(28,34,12),(42,40,12),(16,28,9),(24,20,10),(36,24,12),(48,30,12),(48,14,10),(36,12,9)):
        for X in {x,95-x}: clump(b,X,y,r,BLAD if y<44 else [BLAD[1],BLAD[2],BLAD[2],BLAD[3],BLAD[4]],rr)
    b.outline(BLAD[4]); c.at(b,0,0); return c
def bananen():
    """bananenplant: brede gebogen bladeren met een lichte nerf, tros eronder"""
    c=C(48,56)
    for dx in(-4,4): c.r(24+dx-3,28,24+dx+2,53,GROENL[2]); c.r(24+dx-3,28,24+dx-2,53,GROENL[0]); c.r(24+dx+2,28,24+dx+2,53,GROENL[3])
    c.outline(GROENL[4])
    for a,l,t in((262,20,1),(300,21,1),(225,21,0),(195,21,1),(345,22,2),(160,16,2),(20,17,2),(280,14,0)):
        A=math.radians(a); b=C(48,56); P_=[]
        for q in range(l*2+1):
            u=q/2/l; P_.append((24+math.cos(A)*l*u,27+math.sin(A)*l*u+11*u*u,5.2*math.sin(math.pi*min(1,.14+u*.84))))
        for i,(x,y,w) in enumerate(P_):
            q=P_[min(i+1,len(P_)-1)]; p=P_[max(0,i-1)]; dx,dy=q[0]-p[0],q[1]-p[1]; n=math.hypot(dx,dy) or 1
            for j in np.arange(-w,w+.1,.4): b.p(int(x-dy/n*j),int(y+dx/n*j),GROENL[min(3,t+(1 if (j if dx>=0 else -j)>0 else 0)+(1 if i%6==5 and abs(j)>w*.55 else 0))])
        for x,y,w in P_: w>1 and b.p(int(x),int(y),hx('d8f8a0')[0])
        b.outline(GROENL[4]); c.at(b,0,0)
    for i,(x,y) in enumerate(((29,33),(32,33),(28,36),(31,36),(34,36),(30,39),(33,39))): c.r(x-1,y-1,x+3,y+3,HOUT[4])
    for i,(x,y) in enumerate(((29,33),(32,33),(28,36),(31,36),(34,36),(30,39),(33,39))): c.r(x,y,x+2,y+2,GOUD_[1]); c.r(x,y,x,y+1,GOUD_[0])
    return c
def bougain(K=MAGR):
    """volle bloeiende struik"""
    c=C(32,32); r=random.Random(7)
    for x,y,q in((8,22,7),(23,22,7),(16,24,8),(10,14,7),(21,14,7),(16,10,7)): clump(c,x,y,q,BLAD,r)
    for i in range(34):
        x,y=r.randrange(2,28),r.randrange(4,27)
        if c.a[y:y+3,x:x+3,3].all(): c.r(x,y,x+2,y+1,K[1]); c.p(x,y,K[0]); c.p(x+2,y+2,K[2]); c.p(x+1,y+2,K[2])
    c.outline(BLAD[4]); return c
def vanen():
    """bamboestokken met driehoekige vlaggetjes in verschillende kleuren"""
    c=C(48,64)
    for i,(x,h,R) in enumerate(((4,44,ROOD),(18,54,GOUD_),(32,48,WIT_))):
        c.r(x-3,58,x+4,63,HOUT[4]); c.r(x-2,59,x+3,62,STEEN[1]); c.r(x-2,59,x+3,59,STEEN[0]); c.r(x-1,62-h,x+2,60,HOUT[4]); c.r(x,63-h,x,59,BAMB[0]); c.r(x+1,63-h,x+1,59,BAMB[2])
        for j in range(12): w=13-abs(j-6)*2; c.r(x+2,63-h+j,x+3+w,63-h+j,HOUT[4]); w>2 and 0<j<11 and c.r(x+2,63-h+j,x+2+w,63-h+j,R[1 if j<7 else 2])
    return c
def markthal2():
    """overdekte markt: rood, geel, rood; waar op alle drie de toonbanken"""
    W,H=176,120; T=Toneel(W,H,110); y0,y1=74,112
    T.zet(doos(6,170,y0,y0+6,0,40),lambda q:np.where(I(q.z)%5==0,1,.6),HOUT,z=(0,40)); T.zet(doos(4,172,y0,y1,0,4),None,STEEN,z=(0,4))
    for i,cx in enumerate((32,88,144)):
        def f(x,y,z,cx=cx): return np.maximum.reduce(np.broadcast_arrays((np.hypot((x-cx)/29,(z-40)/20)-1)*20,y0-4-y,y-y1-4,40-z))
        T.zet(f,lambda q:np.where(q.ny>.6,np.where(I(q.x)//4%2==0,-.6,.2),np.where(I(q.y)%6==0,.9,0)),(ROOD,GOUD_,ROOD)[i],x=(cx-30,cx+30),z=(40,60)); b=21 if i!=1 else 13
        T.zet(doos(cx-b,cx+b,y1-16,y1-4,4,14),lambda q:np.where((q.ny>.6)&(I(q.x)%7==0),1,0),HOUT,x=(cx-22,cx+22),z=(4,14))
    T.zet(doos(3,173,y1+1,y1+4,37,41),None,WIT_,z=(37,41))
    for x in (5,60,116,171): T.zet(doos(x-2,x+2,y1,y1+4,0,38),None,WIT_,x=(x-3,x+3),z=(0,38))
    c=T.teken(); c.outline(HOUT[4])
    for j in range(2):
        for q in range(7): bol10(c,32-20+q*6,y1-30+j*5,(OKER,ROOD,GROENL,ROZE)[(q+j*2)//2%4])
        for q in range(4): bol10(c,88-12+q*6,y1-30+j*5,(GROENL,OKER,OKER,GROENL)[q])
    return c
GEB2=dict(balkon2=balkon,balkon3=lambda:balkon(3),balkon2b=lambda:balkon(2,BLW),trapgevel=trapgevel,terras_geel=terrashuis,terras_roze=lambda:terrashuis(ROZ,BLW),winkel=winkel,bamboe=bamboehuis,ovaal=ovaalhut,klok=klokhuis,punt=puntdak,koepel=koepel,zuilen=zuilen,markthal=markthal2)
SPUL2=dict(lelie=lelie2,lelieb=lambda:lelie2(False),riet=riet,bolder=bolder,kapok=kapok,keuken=keuken,bus=bus,taxi=taxiboot,taxi2=lambda:taxiboot(BLW,GEEL_),korjaal=korjaal,korjaal2=lambda:korjaal(TUR,False),banaan=bananen,bougain=bougain,bougain2=lambda:bougain(GOUD_),vanen=vanen)
if __name__=='__main__':
    b=Image.new('RGB',(620,700),(168,208,104)); x=y=4; hh=0
    for n,f in {**GEB2,**SPUL2}.items():
        o=f()
        if x+o.w>616: x=4; y+=hh+6; hh=0
        i=Image.fromarray(o.a.astype('uint8'),'RGBA'); b.paste(i,(x,y),i); x+=o.w+6; hh=max(hh,o.h)
    b=b.crop((0,0,620,y+hh+4)); b.resize((b.width*3,b.height*3),0).save(sys.argv[1])
