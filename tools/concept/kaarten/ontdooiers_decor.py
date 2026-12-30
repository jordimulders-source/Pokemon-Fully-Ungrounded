"""Inrichting van gymzaal De Ontdooiers (ontdooiers.py): een berghut met een kachel, waar smeltwater doorheen loopt. Alles wat staat is een volume met bovenvlak, voorkant en rand.
De ijsblokken zelf staan in ontdooiers_ijs.py. Vel met alle voorwerpen: python3 -B ontdooiers_decor.py uit.png"""
import sys
from gyms import *
import binnen as bn
from binnen import V,rij,nerf,SNEEUW,METAAL
from zandloper_decor import VORM,teken7,hendel
LIJN=hx('382830')[0]                                            # één buitenlijn voor alles wat in de hut staat
VL=hx('f8d8a0','ecc48c','d8a870','b88454','70483c'); MU=hx('d09060','b07448','905838','704030','382830'); BALK=hx('f0b880','d08c58','a86840','804830','382830')
WAT=hx('b8ecf8','78c8f0','4898d8','3070b8','283c78'); IJ=hx('ffffff','d8f4ff','a8dcf4','78b8e4','304c88'); TEGEL=hx('f8b0a0','e06050','b83840','802840','382830'); VUUR=bn.VUUR
def een_lijn(o):
    a=o.a; al=np.pad(a[...,3]>0,1); rand=(a[...,3]>0)&~(al[:-2,1:-1]&al[2:,1:-1]&al[1:-1,:-2]&al[1:-1,2:]); l=a[...,:3].astype(int)@np.array([3,6,1])//10; a[rand&(l<90),:3]=LIJN[:3]; return o
def ketel():
    """rode geëmailleerde ketel met tuit en hengsel, er komt net een pluimpje damp uit"""
    v=V(11,9,9); v.draai(5,5,lambda z:4.6-.22*np.abs(z-3)**1.25,0,7,ROOD,lambda q:np.where(rij(q.z)==1,.9,0),plat=.75); v.cil(5,5,2.4,1.7,7,8,ROOD); v.bol(5,5,8.6,1.1,1,1,GOUD); c=v.af(); y=c.h-9
    yy=np.flatnonzero(c.a[...,3].any(1)); c.a=c.a[yy[0]:yy[-1]+1].copy(); c.h=len(yy); y=c.h-9; u=C(16,c.h+3); u.at(c,2,3); T=ZWARTM_; u.r(12,y+5,13,y+6,ROOD[1]); u.p(14,y+4,ROOD[1]); u.p(14,y+5,ROOD[2]); u.p(15,y+4,LIJN); u.p(15,y+3,LIJN); u.p(14,y+3,LIJN); u.p(13,y+4,LIJN); u.p(12,y+4,LIJN); u.r(12,y+7,13,y+7,LIJN); u.p(14,y+6,LIJN)
    for x,j in ((4,3),(4,2),(5,1),(6,0),(7,0),(8,0),(9,0),(10,1),(11,2),(11,3)): u.p(x,j,T)
    return u
ZWARTM_=bn.ZWARTM[3]
KETELPLEK={2:((-16,-8),(15,-8)),3:((-17,-13),(15,-13),(-1,-2)),4:((-17,-13),(15,-13),(-9,-2),(7,-2))}                    # waar de ketels staan: midden van de ketel t.o.v. het midden van de kachel, onderkant t.o.v. de voorrand van de plaat
def kachel(n=0,K=4):
    """brede tegelkachel met een ijzeren kookplaat; in het midden de schoorsteen, links en rechts plek voor K ketels, waarvan er n vol staan"""
    v=V(48,26,44); t=lambda q:np.where((q.ny>.6)&((rij(q.z)%7==0)|(rij(q.x)%8==0)),1.1,0)
    v.doos(0,48,0,26,0,2,STEEN); v.doos(1,47,1,25,2,14,TEGEL,t); v.doos(0,48,0,26,14,17,METAAL,lambda q:np.where(q.nz>.6,2.2,1)); v.doos(18,30,2,11,17,22,TEGEL,t); v.doos(17,31,1,12,22,24,STEEN); c=v.af(); yb=c.h-1; X=c.w//2; vr=yb-16
    c.r(X-9,yb-14,X+8,yb-2,LIJN); c.r(X-8,yb-13,X+7,yb-3,METAAL[3]); c.r(X-8,yb-13,X+7,yb-13,METAAL[2]); c.r(X-6,yb-11,X+5,yb-3,LIJN)
    for x in range(-5,5):
        for h in range(4,11):
            t_=(h-4)/(5.4-abs(x+.5)*.6+(x%3==0)*1.3)
            if t_<1: c.p(X+x,yb-h,VUUR[0] if t_<.22 else VUUR[1] if t_<.45 else VUUR[2] if t_<.75 else VUUR[3])
    for x in (-2,1): c.r(X+x,yb-11,X+x,yb-3,METAAL[3])
    for i,(x,y) in enumerate(KETELPLEK[K]):                         # de gloeiende ring waar een ketel hoort
        for a in range(-5,6):
            if abs(a)<5: c.p(X+x+a,vr+y-1-(abs(a)<3),VUUR[2]); c.p(X+x+a,vr+y+(abs(a)<3),VUUR[3])
        for k in (-5,5): c.p(X+x+k,vr+y-1,VUUR[3])
    for x,y in KETELPLEK[K][:n]: k=ketel(); c.at(k,X+x-6,vr+y-k.h+2)
    return c
def plaatvloer(c,X,Y,w,h):
    """stenen plaat waar de kachel en de ketels op staan"""
    R=STEEN; c.r(X,Y,X+w-1,Y+h-1,LIJN); c.r(X+1,Y+1,X+w-2,Y+h-6,R[1]); c.r(X+1,Y+1,X+w-2,Y+1,R[0]); c.r(X+1,Y+1,X+1,Y+h-6,R[0]); c.r(X+1,Y+h-5,X+w-2,Y+h-5,R[0]); c.r(X+1,Y+h-4,X+w-2,Y+h-2,R[2])
    for i in range(X+11,X+w-4,12): c.r(i,Y+2,i,Y+h-6,R[2]); c.r(i,Y+h-4,i,Y+h-2,R[3])
    for j in range(Y+10,Y+h-8,10): c.r(X+2,j,X+w-3,j,R[2])
def klapblok(p,dicht,w=16):
    """poort: een balk die uit de vloer omhoog komt (dicht) of verzonken ligt (open), in de kleur van zijn hendel, met hetzelfde teken bovenop"""
    R=VORM[p][0]
    if not dicht:
        c=C(16,16); c.r(0,1,15,14,LIJN); c.r(1,2,14,13,STEEN[2]); c.r(1,2,14,2,STEEN[3]); c.r(2,4,13,12,STEEN[1]); teken7(c,8,8,p); return c
    c=C(16,24); c.r(0,0,15,23,LIJN); c.r(1,1,14,13,R[1]); c.r(1,1,14,1,R[0]); c.r(1,1,1,13,R[0]); c.r(14,2,14,13,R[2]); c.r(3,3,12,11,STEEN[0]); teken7(c,8,7,p); c.r(1,14,14,14,R[0]); c.r(1,15,14,22,R[2]); c.r(1,21,14,22,R[3])
    for x in (5,10): c.r(x,15,x,22,R[3])
    return c
def dek():
    """de slee als brug: de planken van de kist plat over de glijders, van oever tot oever"""
    c=C(16,20); c.r(1,0,14,19,LIJN)
    for y in range(1,17,4): c.r(2,y,13,y+2,BALK[1]); c.r(2,y,13,y,BALK[0]); c.r(2,y+2,13,y+2,BALK[2]); c.p(4,y+1,BALK[3]); c.p(11,y+1,BALK[3])
    c.r(2,17,13,18,BALK[3]); [c.r(x,0,x+1,18,ROOD[1]) or c.r(x+1,0,x+1,18,ROOD[3]) for x in (2,12)]; return c
def hakblok():
    """stronk om hout op te kloven, met de bijl er nog in"""
    v=V(14,11,20); v.cil(7,5.5,5.6,4.4,0,8,[BALK[1],BALK[2],BALK[3],BALK[3],LIJN],lambda q:np.where((q.nz<.4)&(rij(q.x)%3==0),1,0)); v.cil(7,5.5,4.6,3.4,8,8.5,[BALK[0],BALK[0],BALK[1],BALK[2],LIJN]); c=v.af()
    yy=np.flatnonzero(c.a[...,3].any(1))[0]; u=C(16,c.h-yy+6); u.a[6:]=0; u.at(C(1,1),0,0); o=C(c.w,c.h-yy); o.a[:]=c.a[yy:]; u.at(o,(16-c.w)//2,6)
    for i in range(7): u.r(8+i//2,8-i,9+i//2,8-i,BALK[2]); u.p(7+i//2,8-i,LIJN); u.p(10+i//2,8-i,LIJN)
    u.r(4,8,9,11,LIJN); u.r(5,9,8,10,METAAL[1]); u.r(5,9,5,10,METAAL[0]); return u
def slee():
    """houten kist op een rode slee: 14 breed; van voren en van opzij even goed te duwen"""
    v=V(14,12,13); v.doos(1,13,1,11,3,13,bn.LICHTH,lambda q:np.where((q.ny>.6)&((rij(q.z)==4)|(rij(q.z)==12)),-.6,np.where((q.ny>.6)&((rij(q.x)%4==1)),.9,np.where((q.nz>.6)&(rij(q.y)%4==0),.8,0)))); v.doos(0,14,0,12,1,3,ROOD)
    for x in (1,11): v.doos(x,x+2,0,12,0,1,METAAL)
    c=v.af(slag=10); return c
def skilift(boven):
    """stoeltje van een skilift in een houten opening in de wand: wiel en kabel, rood bankje, bordje met de richting. Boven hangt het klaar, beneden ook; het verschil is de pijl"""
    c=C(24,32); c.r(0,0,23,31,LIJN); c.r(1,1,22,30,BALK[1]); c.r(1,1,22,1,BALK[0]); c.r(1,1,1,30,BALK[0]); c.r(22,2,22,30,BALK[2]); c.r(4,4,19,30,LIJN); c.r(5,5,18,29,WAT[4])
    for x,y in ((7,8),(15,7),(10,12),(17,15),(6,19),(16,24)): c.p(x,y,SNEEUW[1])
    c.r(5,27,18,29,SNEEUW[1]); c.r(5,27,18,27,SNEEUW[0]); c.r(5,7,18,7,METAAL[2]); c.r(9,4,14,9,METAAL[4]); c.r(10,5,13,8,METAAL[1]); c.r(11,6,12,7,METAAL[3])
    c.r(11,9,12,14,METAAL[2]); c.r(7,14,16,15,METAAL[2]); [c.r(x,15,x,23,METAAL[2]) for x in (7,16)]; c.r(8,17,15,20,ROOD[2]); c.r(8,17,15,17,ROOD[0]); c.r(7,21,16,24,LIJN); c.r(8,21,15,23,ROOD[1]); c.r(8,21,15,21,ROOD[0])
    c.r(0,0,11,10,LIJN); c.r(1,1,10,9,ROOD[2])
    for j in range(6): b=j+1 if j<3 else 1; y=7-j if not boven else 2+j; y=2+j if not boven else 7-j; c.r(6-b,y,5+b,y,WIT)
    return c
def raam(): return bn.raam_(uit='sneeuw',gord=BLW)
def ijspegels(w,seed=0):
    """rij ijspegels aan de bovenbalk van een wand"""
    c=C(w,9); r=random.Random(seed); x=0
    while x<w-1:
        n=r.choice((3,5,8,4,6))
        for j in range(n): c.p(x,j,IJ[0] if j<n-2 else IJ[1]); j<n-2 and c.p(x+1,j,IJ[2])
        x+=r.choice((3,4,4,5))
    return c
def kristallen():
    """de gletsjer is door de achterwand gegroeid: dezelfde kristallen als buiten, vijf cellen breed"""
    from gyms import ijsstof
    T=Toneel(96,84); 
    for x,y,r,h,s in ((48,30,13,60,0),(28,32,10,44,-8),(68,32,10,46,8),(13,36,8,28,-7),(83,36,8,26,7),(38,42,7,22,-3),(60,43,7,20,3)): T.zet(punt(x,y+30,r,h,s),ijsstof,IJS_,x=(x-r-14,x+r+14),z=(0,h))
    c=T.teken(); c.outline(IJ[4]); yy=np.flatnonzero(c.a[...,3].any(1)); u=C(96,yy[-1]-yy[0]+1); u.a[:]=c.a[yy[0]:yy[-1]+1]; return u
from gyms import IJS as IJS_
from ruimtelijk import punt
if __name__=='__main__':
    L=[ketel(),kachel(0),kachel(4),klapblok(0,True),klapblok(1,False),klapblok(2,True),dek(),slee(),skilift(False),hakblok(),skilift(True),raam(),ijspegels(32),kristallen(),hendel(0,False),hendel(1,True),bn.skis(),bn.houtstapel_(2,2)]; W_=sum(o.w+6 for o in L); c=C(W_,90); c.r(0,0,W_,89,VL[1]); x=3
    for o in L: c.at(een_lijn(o),x,86-o.h); x+=o.w+6
    Image.fromarray(c.a[...,:3]).resize((W_*3,270),0).save(sys.argv[1])
