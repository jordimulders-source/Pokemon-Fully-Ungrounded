"""Ronde 5 van Switi Moksi City (Jordi, 31 dec: "De huisjes helemaal ombouwen was niet wat ik bedoelde, nu zijn ze weer teveel een 2d plaatje, eerder waren ze
echt veel beter, alleen soms net wat afgeknipt en net niet helemaal het juiste perspectief/schaduw"). De huizen van ronde 3 (3D-camera, ruimtelijk.py) met:
een dak zoals in La Caltura (achtervlak, nok, hoekkepers, voorvlak, dikke rand), muren zo hoog dat ramen en deur onder de dakrand passen, en schaduw onder die rand.
python3 switi_bouw5.py <uit.png> = proefvel"""
import sys,math
import switi_geb as g1, switi_geb2 as g2, switi_geb3 as g3
import math
from switi_geb3 import *
from switi_natuur4 import rand as lijn1
PANK=BAKST; ZINK=PANK
def kap(c,x,yb,w,ha,hv,R,ins,soort='lei',rnd=WIT_):
    """schilddak in de opbouw van huizen.schild (La Caltura, goedgekeurd); yb = onderkant van de dakrand. Eerst een schaduw van 4 rijen op de muur eronder."""
    for q in range(4): c.shade(x+4,yb+1+q,x+w-5,yb+1+q,[WIT_,BAKST,ROOD,GOUD_,g2.ROZ,HOUT,STRO_,GROENL,RUIT,BLW,LEI])
    H=ha+hv; y=yb-3-H
    for j in range(H):
        ac=j<ha; hip=ins*(j+1)/ha if ac else ins*(H-j)/hv; e=max(0,3-j); Y=y+j; r=j-ha
        for i in range(e,w-e):
            X=x+i; li=i<hip-1; re=i>w-hip
            if soort=='zink': n_=X%8; d=1 if n_==0 else -1 if n_==1 else 0
            elif soort=='pan': n_=X%8; d=(1,0,0,-1,-1,0,0,1)[n_]+(1 if r%8==7 else 0)
            elif soort=='rij': d=1 if r%8==7 or (X+(r//8)*8)%16==0 else 0
            else: d=1 if r%4==3 or (X+(r//4%2)*4)%8==0 else 0
            t=(2 if li or re else 0 if ac else 1)+(d if not ac else max(0,d))
            if not ac and not li and not re and r<3: t+=1        # schaduw van de nokbalk
            c.p(X,Y,R[min(3,max(0,t))])
        for a,l in((int(round(hip))-1,0),(w-int(round(hip)),1)):
            if e<=a<w-e: c.p(x+a,Y,R[l]); a+1<w-e and c.p(x+a+1,Y,R[3])
        c.p(x+e-1,Y,R[4]); c.p(x+w-e,Y,R[4])
    c.r(x+3,y-1,x+w-4,y-1,R[4]); n=y+ha; a,b=x+ins-2,x+w-ins+1
    c.r(a,n-3,b,n+1,R[4]); c.r(a+1,n-2,b-1,n,R[1]); c.r(a+1,n-2,b-1,n-2,R[0]); [c.p(q,n,R[2]) for q in range(a+1,b)]
    G=rnd; c.r(x-2,yb-3,x+w+1,yb,G[4]); c.r(x-1,yb-3,x+w,yb-1,G[1]); c.r(x-1,yb-3,x+w,yb-3,G[0]); c.r(x-1,yb-1,x+w,yb-1,G[2])
def kapel(c,cx,yb,R):
    """dakkapel op het voorvlak: eigen zadeldakje, zijwang in de schaduw, slagschaduw rechts op het dak"""
    c.shade(cx+8,yb-7,cx+10,yb,[R]); c.r(cx-7,yb-11,cx+6,yb,WIT_[4]); c.r(cx-6,yb-10,cx+5,yb-1,WIT_[1]); c.r(cx-3,yb-9,cx+2,yb-2,RUIT[1]); c.r(cx-3,yb-9,cx-1,yb-7,RUIT[0]); c.r(cx,yb-9,cx,yb-2,WIT_[0]); c.r(cx-6,yb-1,cx+5,yb-1,WIT_[2])
    for j in range(9): c.r(cx-1-j,yb-19+j,cx+j,yb-19+j,R[4]); j and c.r(cx-j,yb-19+j,cx-1,yb-19+j,R[0]); j and c.r(cx,yb-19+j,cx+j-1,yb-19+j,R[2])
    c.r(cx-10,yb-10,cx+9,yb-10,R[4])
def grond(c,x0,x1,y,K=WIT_):
    """plint die op de straat staat: lichte bovenkant, donkere voorkant"""
    c.r(x0,y-1,x1,y,K[2]); c.r(x0,y-1,x1,y-1,K[0])
def balkon(R=LEI,L=GROENL):
    """wit houten balkonhuis van ronde 3: muur 16 hoger, zodat de bovenramen en de leuning vrij onder de dakrand staan"""
    W,H=80,128; T=Toneel(W,H,90); cx=40; y1=H-14; y0=y1-24; h=66
    T.zet(doos(8,72,y0,y1,0,h),houtwand([(20,12,9,15),(60,12,9,15)]+[(x,46,9,14) for x in(20,40,60)],L),WIT_,z=(0,h)); T.zet(doos(7,73,y0,y1+1,0,8),baksteen(),BAKST,z=(0,8))
    T.zet(doos(5,75,y1,y1+8,36,39),None,WIT_,z=(36,39)); T.zet(doos(6,74,y1+6,y1+8,47,49),None,L,z=(47,49)); T.zet(lambda x,y,z:np.maximum(doos(6,74,y1+6.5,y1+7.5,39,48)(x,y,z),1.2-abs((x%8)-4)),None,WIT_,z=(39,48))
    for x in(7,73): T.zet(doos(x-1.5,x+1.5,y1+5,y1+8,0,h),None,WIT_,x=(x-2,x+2),z=(0,h))
    for x in(29,51): T.zet(doos(x-1.5,x+1.5,y1+5,y1+8,0,36),None,WIT_,x=(x-2,x+2),z=(0,36))
    c=T.teken(); lijn1(c,WIT_[4]); kap(c,3,y1-55,74,12,36,R,18); kapel(c,cx,y1-68,R); d_hout(c,cx,y1+1,L); stoep(c,cx,y1+4); return c
def galerij(L=ROOD,D=ZINK):
    """laag houten huis op bakstenen neuten: de deur zit nu in de achterwand, onder het afdak, en de trap loopt naar de rand van de galerij"""
    W,H=112,128; T=Toneel(W,H,90); cx=56; y1=112; y0=y1-30; B=13; h=54
    T.zet(doos(8,104,y0,y1-7,0,h),houtwand([(26,B+10,11,17),(86,B+10,11,17)],L),WIT_,z=(0,h)); T.zet(doos(7,105,y0,y1+1,B-3,B),lambda q:np.where((q.nz<.6)&(I(q.x)%8==0),1,0),HOUT,z=(B-3,B))
    for x in(9,33,79,103): T.zet(doos(x-4,x+4,y1-6,y1,0,B-2),baksteen(),BAKST,x=(x-5,x+5),z=(0,B-2)); T.zet(doos(x-1.5,x+1.5,y1-3,y1,B,h),None,WIT_,x=(x-2,x+2),z=(B,h))
    for a,b in((9,33),(79,103)): T.zet(lambda x,y,z,a=a,b=b:np.maximum(doos(a,b,y1-2.4,y1-.6,B,B+10)(x,y,z),np.where(z>B+8,-9,1.2-abs((x%8)-4))),None,WIT_,x=(a,b),z=(B,B+10))
    c=T.teken(); lijn1(c,WIT_[4]); kap(c,3,y1-h+4,106,12,32,D,16,'zink'); d_hout(c,cx,y1-B-6,L)
    for i in range(5): y=y1-B-4+i*4; b=11+i//2; c.r(cx-b-1,y,cx+b,y+4,WIT_[4]); c.r(cx-b,y,cx+b-1,y+1,WIT_[0]); c.r(cx-b,y+2,cx+b-1,y+3,WIT_[2])
    return c
def chinees():
    """rood winkelhuis: twee opgewipte pannendaken, nu met nok en achtervlak, en de ingang vrij onder het onderste dak"""
    W,H=80,128; T=Toneel(W,H,100); cx=40; y1=116; y0=y1-24; R_=ROOD; h=66
    def muur(q):
        v=q.ny>.6; k=np.zeros(len(q.x),int); d=np.where(I(q.x)%8==0,.8,-.2)
        for x,z,b,h_ in((20,9,11,17),(60,9,11,17),(24,53,9,9),(56,53,9,9),(40,53,9,9)): i=q.x-x; w=v&(abs(i)<b/2)&(q.z>z)&(q.z<z+h_); r=v&(abs(i)<b/2+1.6)&(q.z>z-1.6)&(q.z<z+h_+1.6)&~w; k[w]=1; k[r]=2; d=np.where(w,np.where((I(i+20)%4==0)|(I(q.z-z)%5==4),1.4,-.6),np.where(r,-.2,d))
        return d,[R_,GOUD_,GOUD_],k
    T.zet(doos(10,70,y0,y1,0,h),muur,R_,z=(0,h)); T.zet(doos(9,71,y0,y1+2,0,5),None,STEEN,z=(0,5))
    for x in(12,68): T.zet(cil(x,y1+8,2.2,2,0,38),None,GOUD_,x=(x-3,x+3),z=(0,38))
    c=T.teken(); lijn1(c,R_[4])
    def krul(x,yb,w,ha,hv,ins):
        o=C(W,H); kap(o,x,yb,w,ha,hv,GROENL,ins,'pan',GOUD_)
        for i in range(c.w):                                     # de hoeken wippen op: kolommen aan de zijkant schuiven omhoog
            u=abs(i+.5-cx)/(w/2); s=round(7*max(0,min(1,u)-.55)**2/.2025); q=np.roll(o.a[:,i],-s,0); m=q[...,3]>0; c.a[m,i]=q[m]
    for q in range(4): c.shade(11,y1-30+q,68,y1-30+q,[R_,GOUD_])
    krul(5,y1-54,70,9,25,16); krul(4,y1-31,72,3,12,5)
    d_schuif_(c,cx,y1+1,R_)
    for x in(16,57):
        y=y1-28; c.r(x,y,x+7,y+8,R_[4]); c.r(x+1,y+1,x+6,y+7,ROOD[1]); c.r(x+1,y+2,x+1,y+6,ROOD[0]); c.r(x+3,y+1,x+4,y+7,GOUD_[1]); c.r(x+3,y+9,x+4,y+11,GOUD_[1])
    stoep(c,cx,y1+4); return c
def d_schuif_(c,cx,yb,L):
    """schuifdeur; het gouden bord hangt aan de muur onder de dakrand"""
    kozijn(c,cx,yb,20,L); c.r(cx-8,yb-19,cx+7,yb,L[2]); c.r(cx-13,yb-28,cx+12,yb-22,L[4]); c.r(cx-12,yb-27,cx+11,yb-23,GOUD_[1]); c.r(cx-12,yb-27,cx+11,yb-27,GOUD_[0])
    for x in(cx-8,cx-2,cx+4): c.r(x,yb-26,x+3,yb-26,L[3]); c.r(x+1,yb-27,x+2,yb-24,L[3])
    for x in(cx-7,cx-4,cx+1,cx+4):
        for t in(18,13,8): c.r(x,yb-t,x+1,yb-t+3,GOUD_[0])
    c.r(cx-1,yb-19,cx,yb,L[4])
def terras(M=GOUD_,L=DAKG,Z=ROOD):
    """gepleisterd huis met dakterras: het zonnezeil bolt en beslaat alleen de achterkant, zodat je de vloer en de borstwering van het terras ziet"""
    f=g2.terrashuis(M,L); o=C(80,128); o.a[:]=f.a; a=o.a; y1=118; yd=y1-7-63                 # onderste helft blijft zoals in ronde 3
    a[:yd+1]=0; c=o; x0,x1=10,69; top=yd-27
    c.r(x0-1,top,x1+1,yd,WIT_[4]); c.r(x0,top+1,x1,yd,WIT_[1]); c.r(x0,top+1,x1,top+2,WIT_[0]); c.r(x0+4,top+5,x1-4,yd-4,WIT_[4]); c.r(x0+5,top+6,x1-5,yd-5,LEI[0]); [c.r(x,top+6,x,yd-5,LEI[1]) for x in range(x0+6,x1-5,8)]; c.r(x0+5,top+6,x0+7,yd-5,LEI[1]); c.r(x0+5,yd-4,x1-5,yd,WIT_[0]); c.r(x1-3,top+5,x1,yd,WIT_[2])
    zt=top-10
    for x in(17,61): c.r(x,zt+18,x+2,yd-6,HOUT[4]); c.r(x+1,zt+18,x+1,yd-7,HOUT[1])
    c.shade(20,zt+20,62,zt+25,[LEI])
    for x in range(14,66):
        u=(x+.5-40)/26; b=round(5*(1-u*u)); s=(x//8)%2; R=Z if s else WIT_
        for y in range(zt+5-b,zt+21-b//2):
            d=y-(zt+5-b); t=0 if d<5 else 1 if d<12 else 2; c.p(x,y,R[t])
        c.p(x,zt+5-b-1,HOUT[4]); q=zt+21-b//2; c.p(x,q,R[2] if x%8 in(2,3,4,5) else HOUT[4]); x%8 in(2,3,4,5) and c.p(x,q+1,HOUT[4])
    c.r(13,zt+5,13,zt+20,HOUT[4]); c.r(66,zt+5,66,zt+20,HOUT[4]); lijn1(c,M[4]); return c
def javaans():
    """bamboehuis: twee schilddaken op elkaar, deur en ramen vrij onder de rand"""
    W,H=112,128; T=Toneel(W,H,100); cx=56; y0,y1=88,114; h=46
    def wand(q):
        v=q.ny>.6; d=np.where((I(q.x)//4+I(q.z)//4)%2==0,.4,-.4); k=np.zeros(len(q.x),int)
        for x in(26,86): w=v&(abs(q.x-x)<6)&(q.z>13)&(q.z<30); r=v&(abs(q.x-x)<8)&(q.z>11)&(q.z<32)&~w; k[w]=1; k[r]=2; d=np.where(w,np.where(I(q.x-x+20)%4==0,1.5,.2),np.where(r,0,d))
        return d,[STRO_,RUIT,HOUT],k
    T.zet(doos(12,100,y0,y1-7,0,h),wand,STRO_,z=(0,h)); T.zet(doos(8,104,y0,y1+2,0,5),None,STEEN,z=(0,5))
    for x in(10,38,74,102): T.zet(cil(x,y1,2.2,2,5,h),None,HOUT,x=(x-3,x+3),z=(5,h))
    c=T.teken(); lijn1(c,HOUT[4]); kap(c,3,y1-h+4,106,8,20,HOUT,10,'rij',HOUT); c.shade(28,y1-h-9,84,y1-h-7,[HOUT]); kap(c,26,y1-h-10,60,10,24,HOUT,12,'rij',HOUT); d_bamboe(c,cx,y1-9,HOUT)
    c.r(cx-11,y1-8,cx+10,y1+4,STEEN[4]); c.r(cx-10,y1-8,cx+9,y1+3,STEEN[1]); [c.r(cx-10,y,cx+9,y,STEEN[2]) for y in range(y1-5,y1+4,4)]; return c
def klok():
    """bakstenen gebouw met zuilengalerij en houten klokkentoren die uit het dak komt"""
    W,H=112,192; T=Toneel(W,H,170); cx=56; y1=180; y0=y1-30; h=64
    def muur(q):
        v=q.ny>.6; d,k=baksteen()(q),np.zeros(len(q.x),int)
        for x in(20,37,75,92):
            i=q.x-x; w=v&(abs(i)<4.5)&(q.z>43)&(q.z<57); r=v&(abs(i)<6.5)&(q.z>41)&(q.z<59)&~w; k[w]=2; k[r]=1; d=np.where(w,np.where((abs(i)<.6)|(abs(q.z-50)<.6),-1.5,.2),np.where(r,-.2,d))
        return d,[BAKST,WIT_,RUIT],k
    T.zet(doos(8,104,y0,y1-6,0,h),muur,BAKST,z=(0,h)); T.zet(doos(6,106,y1-6,y1+4,34,38),None,WIT_,z=(34,38)); T.zet(doos(6,106,y0,y1+6,0,5),lambda q:np.where(q.nz>.6,np.where(q.y<y1-1,2.0,1.0)-q.sch*1.0,0),STEEN,z=(0,5))
    for x in(10,26,42,70,86,102): T.zet(cil(x,y1+1,2.6,2.2,5,34),None,WIT_,x=(x-4,x+4),z=(5,34))
    c=T.teken(); lijn1(c,BAKST[4]); kap(c,4,y1-6-h+5,104,12,28,LEI,14); yn=y1-6-h+5-3-28            # yn = schermregel van de nok
    c.shade(cx+14,yn-14,cx+20,yn+9,[LEI]); t0=yn-48
    c.r(cx-14,t0+18,cx+13,yn+8,WIT_[4])                             # toren staat met zijn voet in het voorvlak van het dak
    for y in range(t0+18,yn+8): c.r(cx-13,y,cx+12,y,WIT_[2 if y%5==0 else 0 if y%5==1 else 1]); c.r(cx+10,y,cx+12,y,WIT_[2])
    c.r(cx-5,yn-8,cx+4,yn+3,WIT_[4]); [c.r(cx-4,y,cx+3,y,GROENL[1 if y%3 else 3]) for y in range(yn-7,yn+3)]
    for y,b in((t0+39,16),(t0+14,17)): c.r(cx-b-1,y,cx+b,y+5,WIT_[4]); c.r(cx-b,y+1,cx+b-1,y+4,WIT_[1]); c.r(cx-b,y+1,cx+b-1,y+2,WIT_[0]); c.shade(cx-13,y+6,cx+12,y+7,[WIT_])
    for y in range(-8,9):
        for x in range(-8,9):
            d=math.hypot(x+.5,y+.5) if 0 else math.hypot(x,y)
            if d<8.6: c.p(cx+x,t0+29+y,WIT_[4] if d>7.3 else WIT_[0])
    c.r(cx,t0+24,cx,t0+29,WIT_[4]); c.r(cx,t0+29,cx+4,t0+29,WIT_[4])
    for y in range(-22,1):                                          # koepeltje: bol met verticale ribben, staat op de kroonlijst
        r=14*math.sqrt(max(0,1-(y/23)**2)); r=r+1 if y>-3 else r
        for x in range(-round(r),round(r)):
            u=(x+.5)/max(1,r); c.p(cx+x,t0+15+y+round(2*math.sqrt(1-u*u)*(y>-2)),LEI[0 if -.75<u<-.35 and y<-3 else 1 if u<.25 else 2 if u<.75 else 3])
    c.r(cx-2,t0-12,cx+1,t0-7,LEI[4]); c.r(cx-1,t0-11,cx,t0-7,LEI[1]); c.r(cx-1,t0-19,cx,t0-12,GOUD_[1]); lijn1(c,LEI[4])
    d_steen(c,cx,y1-4,GROENL); c.r(cx-12,y1-3,cx+11,y1+6,STEEN[4]); c.r(cx-11,y1-3,cx+10,y1+5,STEEN[0]); [c.r(cx-11,y,cx+10,y,STEEN[2]) for y in(y1,y1+4)]; return c
def zuilen():
    """witte hal met zuilen en topgevel: nok met lichte balk, dakrand rondom, pannen lopen van de nok naar de goot"""
    W,H=112,128; T=Toneel(W,H,110); cx=56; y0,y1=84,112
    def gevel(q): r=np.hypot(q.x-cx,q.z-58); w=(q.ny>.6)&(r<6); k=np.where(w,1,0); return np.where(w,np.where((abs(q.x-cx)<.6)|(abs(q.z-58)<.6),1.5,0),np.where((q.ny>.6)&(r<8),1,np.where(I(q.z)%5==0,.8,-.3))),[WIT_,RUIT],k
    def dak(q):
        v=q.ny>.6; g=gevel(q); a=abs(q.x-cx); rnd=v&(q.z-49+a*.5>21.5); nok=(a<2.2)&~v; goot=(a>46)&~v; d=np.where(v,np.where(rnd,-.5,g[0]),np.where(nok,-1,np.where(goot,1.5,np.where(I(q.y)%8==0,.8,0)+np.where(I(a)%8==0,.8,0)+.4))); return d,[BLW,WIT_,RUIT],np.where(v,np.where(rnd,0,1+g[2]),0)
    T.zet(doos(12,100,y0+6,y1,0,44),houtwand([(27,13,11,22),(85,13,11,22)],BLW),WIT_,z=(0,50)); T.zet(doos(8,104,y0,y1+9,0,6),None,STEEN,z=(0,6))
    T.zet(zadel_y(cx,48,y0+4,y1+9,49,73),dak,BLW,z=(49,73)); T.zet(doos(7,105,y1-2,y1+10,46,50),None,WIT_,z=(46,50))
    for x in(13,38,74,99): T.zet(cil(x,y1+6,3.2,2.6,6,46),lambda q:np.where(I(q.x)%2==0,.5,0),WIT_,x=(x-4,x+4),z=(6,46)); T.zet(doos(x-4,x+4,y1+3,y1+9,6,9),None,WIT_,x=(x-5,x+5),z=(6,9))
    c=T.teken(); lijn1(c,WIT_[4]); d_hout(c,cx,y1-3,BLW)
    c.r(cx-13,y1-2,cx+12,y1+10,STEEN[4])
    for i in range(4): c.r(cx-12,y1-2+i*3,cx+11,y1+i*3,STEEN[0]); c.r(cx-12,y1+i*3,cx+11,y1+i*3,STEEN[2])
    return c
def punt():
    """hut met hoog rieten puntdak: bredere geveldriehoek, nokbundel, en de dakranden lopen door tot naast de muur"""
    W,H=80,120; T=Toneel(W,H,100); cx=40; y0,y1=92,112; KL=[HOUT,ROOD,GOUD_,WIT_,DAKG]
    def verf(q):
        v=q.ny>.6; i=abs(q.x-cx); z=q.z; p=I(i*1.5+z-34); k=np.where(v&(z>32),np.select([(p>=8)&(p<11),(p>=14)&(p<17)],[1,2],0),0); band=v&(z>29)&(z<=33); k=np.where(band,np.where(I(q.x)//4%2==0,1,3),k); d=np.where(k==0,np.where(I(q.z)%5==0,.9,-.2),-.2)
        for x in(20,60): w=v&(abs(q.x-x)<5)&(z>8)&(z<17); r=v&(abs(q.x-x)<6.5)&(z>6.5)&(z<18.5)&~w; k=np.where(w,5,np.where(r,3,k)); d=np.where(w,np.where(abs(q.x-x)<.6,1.5,.3),np.where(r,0,d))
        return d,KL+[RUIT],k
    def stro(q): v=q.ny>.6; a=abs(q.x-cx); return np.where(v,1.2,np.where(a<3,np.where(I(q.y)%6==0,1.6,-1),np.where(I(a)%7==0,1.1,0)+np.where((I(q.y)*3+I(a)//7*5)%8==0,.6,0)))
    T.zet(doos(10,70,y0,y1,0,31),verf,HOUT,z=(0,31)); T.zet(zadel_y(cx,33,y0,y1-1,28,76),verf,HOUT,z=(28,76)); T.zet(min_(zadel_y(cx,39,y0-1,y1+5,22,79),zadel_y(cx,33.5,y0-9,y1+9,0,71)),stro,STRO_,z=(22,79))
    T.zet(doos(9,71,y0,y1+1,0,6),baksteen(),BAKST,z=(0,6)); c=T.teken(); lijn1(c,HOUT[4]); d_kerf(c,cx,y1+1,ROOD); stoep(c,cx,y1+4); return c
def ovaal():
    """ronde open hut van ronde 3 met één hangmat tussen twee palen"""
    W,H=96,112; T=Toneel(W,H,96); cx,cy=48,82
    T.zet(cil(cx,cy,37,20,0,2),lambda q:np.where((I(q.x)*3+I(q.y)*5)%23==0,.6,0),g2.LEEM,z=(0,2))
    for x,y in((13,82),(83,82),(22,95),(74,95)): T.zet(cil(x,y,2.4,2.2,2,48),None,HOUT,x=(x-3,x+3),z=(2,48))
    f,X,Z=kabel([(22+52*t,95,15+44*(t-.5)**2,1.4+3.4*math.sin(math.pi*t)) for t in np.linspace(0,1,9)],2); T.zet(f,lambda q:np.where(q.nz>.55,-.4,np.where(q.nz>.1,.4,1)),DAKG,x=X,z=Z)
    T.zet(draai(cx,cy,lambda z:45-(z-44)*1.12+3*np.sin((z-44)*.12),44,81,.5),lambda q:np.where(I(q.z)%6==0,1,0)+np.where(q.z<47,.8,0)+np.where(I(np.arctan2(q.x-cx,(q.y-cy)*1.9)*14)%3==0,.5,-.2),STRO_,z=(44,81)); T.zet(cil(cx,cy,4,3,79,83),None,HOUT,z=(79,83))
    c=T.teken(); lijn1(c,HOUT[4]); return c
def koepel(): return met(lambda c,cx,yb,L:d_steen(c,cx,yb,GROENL),g2.GEB2['koepel_'])
def markthal():
    """de drie boogdaken van ronde 3 op zuilen, met daaronder de toonbanken met bessen van ronde 4"""
    import switi_bouw4 as b4; W,H=176,120; T=Toneel(W,H,100); y0,y1=76,104; K=(ROOD,GOUD_,ROOD); o=b4.markthal4(); c=C(W,H); c.a[H-54:]=o.a[50:104]
    for i,cx in enumerate((32,88,144)):
        def f(x,y,z,cx=cx): return np.maximum.reduce(np.broadcast_arrays((np.hypot((x-cx)/28.6,(z-40)/19)-1)*19,y0-y,y-y1-4,40-z))
        T.zet(f,lambda q,cx=cx:np.where(q.ny>.6,np.where(np.hypot((q.x-cx)/28.6,(q.z-40)/19)>.86,-.6,1.6),np.where(I(q.y)%8==0,.9,0)+np.where(q.y<y0+3,1,0)),K[i],x=(cx-30,cx+30),z=(40,60))
    T.zet(doos(2,174,y1+1,y1+5,37,41),None,WIT_,z=(37,41)); d=T.teken(); c.shade(8,H-54,167,H-46,[HOUT]); c.at(d,0,0); lijn1(c,HOUT[4]); return c
def rustig(c):
    """poort in dezelfde wit-, goud-, rood- en houtreeks als de rest van de kaart: anders verkleuren tegels bij het indelen van de paletten"""
    from switi_natuur4 import STAM
    y0=136; q=c.a[y0:]; K=[tuple(k)[:3] for r in(WIT_,GOUD_,ROOD,GROENL,RUIT,STAM,BAKST) for k in r]; K=np.array(K); m=q[...,3]>0; v=q[...,:3].astype(int); u,ix=np.unique(v[m],axis=0,return_inverse=True)
    q[m,:3]=K[((u[:,None]-K[None])**2*np.array([3,4,2])).sum(2).argmin(1)][ix.ravel()]; return c
def n_stam():
    from switi_natuur4 import STAM; return STAM
def gym():
    """gym van ronde 4 met een dak in de opbouw van de andere huizen; stam en wortels liggen eroverheen"""
    import switi_bouw4 as b4; oud=b4.dakvorm; kr=b4.kruin
    def lager(c): d=C(c.w,c.h); kr(d); c.at(d,0,2)               # kroon op hetzelfde tegelraster als de reuzenboom: zelfde tegels
    b4.kruin=lager
    b4.dakvorm=lambda c,x0,x1,y0,y1,ins,R,soort,**k: kap(c,x0,y1+6,x1-x0+1,12,36,GROENL,18,'lei')
    try:
        c=b4.gym4(); S_=n_stam()
        for y in range(104,113):                                   # stam loopt rond af in het dak, met zijn schaduw eronder
            k=round(18*math.sqrt(1-((y-103)/10)**2))
            for x in range(72-k,72+k): f=(x-72+k)/(2*k); c.p(x,y,S_[4] if y==112 or x in(72-k,71+k) else S_[1 if f<.4 else 2 if f<.8 else 3])
            for y in range(96,112): [c.p(x,y,S_[1 if x<72 else 2]) for x in range(64,81)] if y<111 else None
        return rustig(c)
    finally: b4.dakvorm=oud; b4.kruin=kr
GEB5=dict(balkon2=balkon,balkonr=lambda:balkon(PANK),galerij=galerij,winkel=chinees,terras_geel=terras,terras_roze=lambda:terras(g2.ROZ,BLW,BLW),klok=klok,zuilen=zuilen,koepel=koepel,markthal=markthal,bamboe=javaans,punt=punt,ovaal=ovaal)
if __name__=='__main__':
    b=Image.new('RGB',(660,520),(168,208,112)); x=y=6; hh=0
    for o in [f() for f in GEB5.values()]:
        if x+o.w>654: x=6; y+=hh+6; hh=0
        i=Image.fromarray(o.a.astype('uint8'),'RGBA'); b.paste(i,(x,y),i); x+=o.w+6; hh=max(hh,o.h)
    b.crop((0,0,660,y+hh+6)).resize((1980,(y+hh+6)*3),0).save(sys.argv[1])
