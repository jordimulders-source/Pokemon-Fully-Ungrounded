"""Decor van gym 6 (Bug, Rio de Saudade): een carnavalsloods met praalwagens in de vorm van insecten, trommels, vlaggetjes en wanden met uitzicht op zee.
Elk voorwerp heeft een voet van hele cellen (b x d); alles is een volume (ruimtelijk.py), dus hoogte en kijkhoek kloppen. Vel: python3 stoet_decor.py uit.png"""
from gyms import *
GEEL5=hx('fff8b0','f8e050','e8b030','a87030','503020'); GRN=hx('d8f880','98d848','58a848','307850','183c40'); ZW=hx('887898','584868','382c48','281c38','201430')
VLOER_=hx('f8e8c8','f0d8a8','e8c890','d0a878','a88060'); BLAUWW=HERA; WAND=hx('fffff8','f0f0e8','d0d8e0','a0b0c8','485090')
FEEST=[ROOD,GEEL5,TURK,MAGR,HERA]                               # de vijf carnavalskleuren
# ---- wagen: verhoogde vloer met een geschulpte rok en wielen
def wagen(T,w,d,h0,R,R2,y0=0):
    """onderstel onder een praalwagen; w,d in px; de voet staat op canvasrij h0..h0+d"""
    a,b=h0+3,h0+d-1
    for x in (6,w-7): T.zet(cil(x,b-2.5,4.2,2.4,0,8),None,ZW,x=(x-6,x+6),z=(0,8))
    def rok(q):
        u=I(q.x)%8; laag=q.z<6-np.where((u==0)|(u==7),0,np.where((u==1)|(u==6),2,3)); k=(I(q.x)//8%2)
        return np.where(q.nz>.6,np.where((I(q.y)%5==0),.9,0),np.where(q.z>10.5,-1,np.where(laag,1.6,0))),[HOUT,R,R2],np.where(q.nz>.6,0,np.where(q.z>10.5,2,1+k))
    T.zet(doos(1,w-1,a,b,2.6,13),rok,R,z=(2,13))
OOG=lambda T,x,y,z,r,s=1:(T.zet(bol(x,y,z,r,r*.7,r*1.15),lambda q:(np.where(((q.x-x-s*.3)/(r*.62))**2+((q.z-z)/(r*.8))**2<1,3,0)-(((q.x-x+r*.35)/(r*.3))**2+((q.z-z-r*.45)/(r*.3))**2<1)*3.0,[[WIT,WIT,KALK[1],ZWART,ZWART]],np.zeros(len(q.x),int)),KALK,x=(x-r-1,x+r+1),z=(z-r*1.2-1,z+r*1.2+1),schaduw=False))
def spriet(T,P,r,R,bolr=0,BR=None):
    f,X,Z=kabel(P,r); T.zet(f,None,R,x=X,z=Z)
    if bolr: x,y,z=P[-1][:3]; T.zet(bol(x,y,z,bolr,bolr*.7,bolr),None,BR or R,x=(x-bolr-1,x+bolr+1),z=(z-bolr-1,z+bolr+1))
def klaar(T,uit=ZW[4]): c=T.teken(slag=40); c.outline(uit); return c
def lieveheers(w=48,d=32,h=30,R=ROOD,R2=GEEL5):
    """grote lieveheersbeestwagen, kop naar links onder"""
    T=Toneel(w,h+d,70); wagen(T,w,d,h,R2,R); kl=w<40; cx,cy=w/2+3,h+d*.60; rx,ry,rz=w*.36,d*.36,15
    def schild(q):
        i,j=(q.x-cx)/rx,(q.y-cy)/ry; naad=abs(j-.02)<.0; n=abs(q.x-cx)<.9; o=np.zeros(len(q.x),bool)
        for a,b in ((-.5,.30),(.5,.30),(-.5,-.42),(.5,-.42),(-.42,.90),(.62,.86)): o|=(i-a)**2+((j-b)*.8)**2<.034
        return np.where(n,1.4,np.where(o,1.6,0))-.15,[R,ZW],np.where(o,1,0)
    T.zet(bol(cx,cy,13,rx,ry,rz),schild,R,z=(13,32)); k=(cx-rx+1,cy+ry*.45); k=(k[0]+kl,k[1]); g=6.6 if kl else 8; T.zet(bol(k[0],k[1],17,g,5.5,g-.5),None,ZW,z=(9,26))
    for s in (-1,1): OOG(T,k[0]+s*(3.2-.6*kl),k[1]+4.4,18,2.6-.5*kl); spriet(T,[(k[0]+s*(3-kl),k[1],23-kl),(k[0]+s*(5.5-1.5*kl),k[1],30)],1.0,ZW,2.2-.3*kl,GEEL5)
    return klaar(T)
def rupswagen(w=64,d=32,h=30,R=GRN,R2=MAGR):
    """rups van bollen, het beeld van de hele gym"""
    T=Toneel(w,h+d,70); wagen(T,w,d,h,R2,GEEL5); n=max(3,round((w-14)/11)); y=h+d*.64
    for i in range(n-1,-1,-1):
        x=11+i*(w-22)/(n-1); g=8.2 if i else 9.8; z=20+(0 if i==0 else 2.6*math.sin(i*1.5)); Q=[R,GEEL5][i%2] if i else R
        T.zet(bol(x,y+(2 if i==0 else 0),z+(3 if i==0 else 0),g,g*.72,g),lambda q,x=x:np.where((abs(q.x-x)<1.2)&(q.z>z+4),-.6,0)-.1,Q,x=(x-g-1,x+g+1),z=(8,44))
        if i: T.zet(bol(x,y+6,13.5,3,2,2.6),None,ROOD,x=(x-4,x+4),z=(10,18))
    for s in (-1,1): OOG(T,11+s*3.8,y+8.4,25,2.9); spriet(T,[(11+s*3,y,31),(11+s*6,y,39)],1.1,ROOD,2.4,GEEL5)
    T.zet(bol(11,y+10,20,1.8,1.4,1.5),None,ROOD,z=(18,23)); return klaar(T)
def bijwagen(w=32,d=32,h=34,R=GEEL5,R2=TURK):
    T=Toneel(w,h+d,70); wagen(T,w,d,h,R2,MAGR); cx,cy=w/2,h+d*.62
    for s in (-1,1): T.zet(bol(cx+s*9,cy-5,31,6.5,3,8.5),lambda q:np.where((I(q.x+q.z)%5==0),.8,-.2),GLAS,z=(20,42))
    T.zet(bol(cx,cy,21,10.5,9,10.5),lambda q:(np.where(I(q.z)//4%2==0,0,.4),[R,ZW],np.where((I(q.z-1)//4%2==0)&(q.z<25),1,0)),R,z=(10,33))
    for s in (-1,1): OOG(T,cx+s*3.9,cy+8.2,26,2.6); spriet(T,[(cx+s*3,cy,31),(cx+s*6,cy,38)],1.0,ZW,2.1,ROOD)
    return klaar(T)
def vlinderwagen(w=48,d=32,h=40,R=MAGR,R2=HERA):
    """vlinder met opgezette vleugels; w 48, 64"""
    T=Toneel(w,h+d,80); wagen(T,w,d,h,R2,GEEL5); cx,cy=w/2,h+d*.74; k=w/48
    for s in (-1,1):
        def vl(x,y,z,s=s): i=(x-cx)*s/k; b=np.minimum(np.hypot((i-11.5)/10.5,(z-35)/11.5),np.hypot((i-9)/7.5,(z-20)/7.5))-1; return np.maximum(b*7,abs(y-cy)-1.6)
        def v(q,s=s):
            i=(q.x-cx)*s/k; a=np.minimum(np.hypot((i-11.5)/10.5,(q.z-35)/11.5),np.hypot((i-9)/7.5,(q.z-20)/7.5)); p=(np.hypot(i-13,q.z-37)<4.2)|(np.hypot(i-10,q.z-20)<2.8); r=a>.80
            return np.where(q.nz>.6,-1,np.where(r,0,np.where(p,0,-.3))),[R,ZW,GEEL5,TURK],np.where(r,1,np.where(p,np.where(np.hypot(i-13,q.z-37)<2,3,2),0))
        T.zet(vl,v,R,z=(10,50))
    T.zet(bol(cx,cy+3,24,3.6,3,13),lambda q:np.where(I(q.z)%5==0,1,0),ZW,z=(12,38)); T.zet(bol(cx,cy+4,37,5,4,5),None,ZW,z=(31,43))
    for s in (-1,1): OOG(T,cx+s*2.4,cy+7.4,37.5,2.0); spriet(T,[(cx+s*2,cy+3,41),(cx+s*6,cy+3,49)],.9,ZW,1.9,GEEL5)
    return klaar(T)
def keverwagen(w=48,d=48,h=34,R=HERA,R2=ROOD):
    """Hoornkever in het blauw van het gebouw"""
    T=Toneel(w,h+d,84); wagen(T,w,d,h,R2,KALK); cx,cy=w/2,h+d*.42
    T.zet(bol(cx,cy,15,w*.36,d*.30,20),lambda q:np.where(abs(q.x-cx)<.9,1.6,np.where(abs((q.y-cy)-6)<.8,1.2,0)),hx('8ca4f8','6478d0','485090','303870','20244c'),z=(13,36)); ky=cy+d*.30; T.zet(bol(cx,ky,18,11,7,9),None,R,z=(10,28))
    for s in (-1,1): OOG(T,cx+s*6.2,ky+6,20,3.0); spriet(T,[(cx+s*13,ky-4,16),(cx+s*18,ky+3,13),(cx+s*19,ky+6,13)],2.0,R)
    spriet(T,[(cx,ky,24,3.6),(cx,ky+1,34,2.8),(cx,ky+1,40,2.6)],2,R)
    for s in (-1,1): spriet(T,[(cx,ky+1,40,2.6),(cx+s*6,ky+1,45,2.2),(cx+s*9,ky+1,51,1.2)],2,R)
    return klaar(T)
def bloemwagen(w=32,d=32,h=36,R=MAGR,R2=GRN):
    T=Toneel(w,h+d,70); wagen(T,w,d,h,GRN,ROZE); cx,cy=w/2,h+d*.62
    for x,z,r,Q in ((cx-7,24,6.5,R),(cx+8,22,6,ROOD),(cx,33,7.5,GEEL5)):
        T.zet(lambda a,b,c_,x=x,z=z:np.maximum(np.hypot(a-x,b-cy-2)-1.3,np.maximum(12-c_,c_-z)),None,GRN,x=(x-2,x+2),z=(12,z+1))
        def bl(a,b,c_,x=x,z=z,r=r): t=np.arctan2(c_-z,a-x); return np.maximum(np.hypot(a-x,c_-z)-r*(.80+.2*np.cos(6*t)),abs(b-cy-3)-1.8)
        T.zet(bl,lambda q,x=x,z=z,r=r,Q=Q:(np.where(np.hypot(q.x-x,q.z-z)<r*.34,0,-.1),[Q,OKER],np.where(np.hypot(q.x-x,q.z-z)<r*.36,1,0)),Q,x=(x-r-1,x+r+1),z=(z-r-1,z+r+1))
    for x in (cx-10,cx-2,cx+6,cx+11): T.zet(bol(x,cy+7,14,4.5,3,4),lambda q:np.where((I(q.x)+I(q.z)*2)%5==0,.9,0),GRN,x=(x-5,x+5),z=(11,20))
    return klaar(T)
# ---- los spul van één cel breed
def trommel(T,cx,cy,r,z0,h,R,ry=.6):
    def stof(q): z=(q.z-z0); w=np.round((I(z)-2)/max(1,h-6)*3.2)==abs((I(q.x)-I(cx)+4)%8-4); rand=(z<1.6)|(z>h-1.8); return np.where(q.nz>.6,np.where(np.hypot(q.x-cx,(q.y-cy)/ry)>r-1.4,1.2,0),np.where(rand,0,np.where(w,-.6,.1))),[R,KALK,GOUD],np.where(q.nz>.6,1,np.where(rand,2,np.where(w,1,0)))
    T.zet(cil(cx,cy,r,r*ry,z0,z0+h),stof,R,x=(cx-r-1,cx+r+1),z=(z0,z0+h))
def drums(R=ROOD,R2=TURK):
    """stapel trommels, 1x1"""
    T=Toneel(16,34,34); trommel(T,8,28,7.2,0,11,R,.55); trommel(T,8,28,5.2,11,8,R2,.55); return klaar(T)
def surdo(R=HERA): T=Toneel(16,32,30); trommel(T,8,26,7.2,0,15,R,.55); return klaar(T)
def drumrij(w=32,R=(MAGR,GEEL5,TURK)):
    T=Toneel(w,38,34); n=w//16
    for i in range(n): trommel(T,8+16*i,32,7.2,0,(12,8,14)[i%3],R[i%3],.55); i%2==0 and trommel(T,8+16*i,32,4.8,(12,8,14)[i%3],7,R[(i+1)%3],.55)
    return klaar(T)
def confettiton():
    T=Toneel(16,30,30); T.zet(cil(8,24,6.6,4,0,13),lambda q:np.where((I(q.z)==3)|(I(q.z)==10),1.2,np.where(I(q.x)%4==0,.6,0))*(q.nz<.6),HOUT)
    T.zet(bol(8,24,12.5,5.6,3.4,4.5),lambda q:(np.zeros(len(q.x)),FEEST,(I(q.x*.7)*3+I(q.z*.8)*2)%5),ROOD,z=(12,18)); return klaar(T)
def box():
    """luidspreker"""
    T=Toneel(16,32,34); T.zet(doos(1,15,22,31,0,20),lambda q:np.where(q.nz>.6,0,np.where((np.hypot(q.x-8,(q.z-6.5))<5)|(np.hypot(q.x-8,(q.z-15.5))<3.2),np.where((np.hypot(q.x-8,(q.z-6.5))<1.8)|(np.hypot(q.x-8,(q.z-15.5))<1.2),-1,2),0)),hx('b0a0d8','8070b0','605090','403868','201430')); return klaar(T)
def kistje(R=OKER,z=12):
    """krat met een licht deksel, hoekposten en een gekleurd etiket"""
    c=C(16,z+12); H_=HOUT; y=11; c.r(0,0,15,z+11,H_[4]); c.r(1,1,14,9,H_[0]); c.r(3,3,12,7,H_[1]); c.r(3,3,12,3,H_[2]); c.r(1,10,14,10,H_[3]); c.r(1,y,14,z+10,H_[2]); c.r(1,y,14,y,H_[1]); c.r(1,z+10,14,z+10,H_[3])
    for x in (1,12): c.r(x,y,x+2,z+10,H_[1]); c.r(x,y,x,z+10,H_[0])
    a,b=y+max(1,z//2-3),z+10-max(1,z//2-3); c.r(5,a,10,b,H_[4]); c.r(5,a,10,b-1,R[1]); c.r(5,a,10,a,R[0]); return c
def potpalm():
    c=C(32,48); p=palm(1); q=C(32,48); q.at(p,-12,-2); q.a[38:]=0; T=Toneel(32,48,30); T.zet(cil(16,43,6.4,3.8,0,10),lambda q:np.where(I(q.z)==7,1,0),KLEI); c.at(q,0,1); c.at(klaar(T),0,0); return c
def kledingrek(w=32):
    """rek vol pakken aan hangers, op een houten bak met een zichtbare bovenkant"""
    c=C(w,30); H_=HOUT
    for x in (0,w-4): c.r(x,2,x+3,27,H_[4]); c.r(x+1,3,x+2,26,H_[1]); c.r(x+1,3,x+1,26,H_[0])
    c.r(0,0,w-1,4,H_[4]); c.r(1,1,w-2,1,H_[0]); c.r(1,2,w-2,3,H_[1])
    for i in range((w-8)//8):
        x=4+i*8; R=FEEST[(i*2+1)%5]; y1=21; c.r(x+3,5,x+4,6,GOUD[2])
        for y in range(6,y1+1):
            k=min(4,1+(y-6)); a,b=x+4-k,x+3+k; c.r(a,y,b,y,ZW[4])
            if y>6: c.r(a+1,y,b-1,y,R[1]); c.p(a+1,y,R[0]); c.p(b-1,y,R[2]); y>9 and c.p(a+2,y,R[0])
        c.r(x,y1,x+7,y1,ZW[4]); c.r(x+3,7,x+4,8,R[3])
        if i%2:
            for y in (11,15,19): c.r(x+1,y,x+6,y,ZW[2])
        else:
            for y in (11,14,17): c.p(x+4,y,WIT)
            c.r(x+1,y1-2,x+6,y1-1,R[3])
    c.r(0,22,w-1,29,H_[4]); c.r(1,23,w-2,24,H_[0]); c.r(1,25,w-2,28,H_[2]); c.r(1,25,w-2,25,H_[1]); return c
def hek(w,R=0):
    """laag dranghek met doeken: de scheiding halverwege zaal 3; w px breed, 21 hoog"""
    c=C(w,21)
    for x in range(w):
        k=FEEST[(x//16+R)%5]; u=x%16
        for y in range(4,18): c.p(x,y,k[1] if u>1 and y<15 else k[2])
        c.p(x,3,ZW[4]); c.p(x,4,k[0]); c.p(x,18,ZW[4]); u==0 and c.r(x,3,x,18,ZW[4])
    for x in range(8,w,16):
        for j in range(-4,5):
            for i in range(-4,5):
                if abs(i)+abs(j)<=4: c.p(x+i,10+j,WIT if abs(i)+abs(j)>2 else FEEST[(x//16+R)%5][3])
    for x in list(range(0,w,16))+[w-1]: c.r(x-1,1,x+1,20,ZW[4]); c.r(x,2,x,19,GOUD[1]); c.r(x-1,0,x+1,2,GOUD[4]); c.p(x,1,GOUD[0])
    return c
# ---- aan de wand
def slinger(w,seed=0,diep=5,vrij=None):
    """vlaggetjeslijn, herhaalt per 48 px; vrij: stukken (van,tot) waar hij hangt, alleen met hele vlaggetjes"""
    c=C(w,18); y_=lambda x:int(1+diep*(1-((x%48-23.5)/23.5)**2)); vrij=[(a,b) for a,b in (vrij or [(0,w)]) if b-a>=24]
    for a,b in vrij:
        for x in range(a,b): c.p(x,y_(x),ZW[3])
    for n,x in enumerate(range(3,w-5,8)):
        if not any(a<=x-1 and x+5<=b for a,b in vrij): continue
        y=y_(x+2)+1; R=FEEST[(n+seed)%5]
        for j in range(7):
            k=3-(j+1)//2
            for i in range(-k,k+1): c.p(x+2+i,y+j,R[0] if i==-k and j<4 else R[1] if i<k else R[2])
    return c
def raam():
    """rond patrijsraam met uitzicht op zee"""
    c=C(22,22)
    for y in range(22):
        for x in range(22):
            d=math.hypot(x-10.5,y-10.5)
            if d<=10.6:
                u=GLAS[1] if y<9 else GLAS[0] if y==9 else GLAS[2] if (x+y*3)%9<6 else GLAS[1]; u=WIT if (x-7)**2+(y-6)**2<5 or (x-10)**2+(y-7)**2<3 else u; u=VLOER_[1] if y>15 and y>17-x*.1 else u
                c.p(x,y,ZW[4] if d>9.8 else (GOUD[0] if x+y<17 else GOUD[1] if x+y<26 else GOUD[2]) if d>7.6 else GOUD[4] if d>6.8 else u)
    return c
def masker(R=MAGR,R2=GEEL5):
    """insectenmasker"""
    c=C(22,22)
    for s in (-1,1): lijntje(c,10+(s>0),7,10+(s>0)+s*5,1,ZW[4],1); c.r(10+s*6-(s<0),0,11+s*6-(s<0),1,R2[1])
    for y in range(6,20):
        for x in range(22):
            i,j=x-10.5,y-12; d=(i/9.5)**2+(j/7.)**2
            if d<=1: c.p(x,y,ZW[4] if d>.82 else R[0] if i+j<-6 else R[1] if i+j<5 else R[2])
    for s in (-1,1):
        for y in range(-3,4):
            for x in range(-3,4):
                d=math.hypot(x*.9,y)
                if d<3.4: c.p(int(10.5+s*4.4+x),12+y,ZW[4] if d>2.5 else R2[1] if d>1.5 else ZWART)
    c.r(9,17,12,17,ZW[4]); return c
def waaier(R=TURK):
    """papieren rozet"""
    c=C(18,18)
    for y in range(18):
        for x in range(18):
            i,j=x-8.5,y-8.5; d=math.hypot(i,j); a=int((math.atan2(j,i)+math.pi)/(math.pi/8)+.01)
            if d<8.7: c.p(x,y,ZW[4] if d>7.8 else GEEL5[1] if d<2.4 else R[0] if a%2 and i+j<4 else R[1] if a%2 or i+j<0 else R[2])
    return c
def affiche(R=ROOD):
    c=C(16,22); c.r(0,0,15,21,ZW[4]); c.r(1,1,14,20,KALK[1]); c.r(1,1,14,4,R[1]); c.r(3,2,12,2,WIT); g=C(16,16); gymschild(g,8,8,BLAD,lambda i,j:None,5); c.at(g,0,4)
    c.r(6,9,10,14,ROOD[1]); c.r(8,8,8,14,ZW[4]); c.p(6,11,ZW[4]); c.p(10,11,ZW[4]); c.p(7,13,ZW[4]); c.p(9,13,ZW[4]); c.r(3,18,12,18,R[2]); return c
# ---- vloer
def vloertrom(R,n,in_):
    """trommel in de vloer, precies één cel; n = teken van de groep (0 punt, 1 ruit, 2 zigzag)"""
    c=C(16,16); d=2 if in_ else 0
    for y in range(16):
        for x in range(16):
            e=((x-7.5)/7.9)**2+((y-8.2)/6.9)**2
            if e<=1: c.p(x,y,ZW[4])
    for y in range(16):
        for x in range(16):
            e=((x-7.5)/6.9)**2+((y-(8.6 if in_ else 6.3))/5.1)**2; f=((x-7.5)/6.9)**2+((y-9.3)/5.1)**2
            if not in_ and f<=1: c.p(x,y,R[2] if (x//2)%2 else R[1])
            if e<=1:
                k=(R[2] if x+y>17 else R[1]) if e>.68 else (GEEL5[1] if in_ else KALK[1]) if x+y<17 else (GEEL5[2] if in_ else KALK[2])
                if e<.66:
                    i,j=x-7.5,(y-(8.6 if in_ else 6.3))*1.3; t={0:math.hypot(i,y-(8 if in_ else 6))<2.7 and abs(y-(8 if in_ else 6))<2,1:abs(i)+abs(j)<3.2 and abs(i)+abs(j)>1.2,2:abs(j-(abs((x%4)-1.5)*1.6-1.2))<1.0 and abs(i)<4}[n]
                    if t: k=R[2] if not in_ else R[3]
                c.p(x,y,k)
    return c
def confetti(seed,n=5):
    c=C(16,16); r=random.Random(seed)
    for _ in range(n):
        x,y=r.randrange(1,14),r.randrange(1,14); R=FEEST[r.randrange(5)]; c.p(x,y,R[1]); r.random()<.6 and c.p(x+1,y,R[1 if r.random()<.5 else 2]); r.random()<.25 and c.p(x,y+1,R[2])
    return c
def gordijn(R,n,open_,h=30):
    """doorgang in de wand: gestreept doek met het teken van zijn trommels; open: het doek hangt opzij en de gang is verlicht"""
    c=C(24,h+4)
    for y in range(h+4):
        k=12 if y>7 else int(4+8*math.sqrt(max(0,1-((7-y)/8)**2)))
        c.r(12-k,y,11+k,y,GOUD[4]); k>1 and c.r(13-k,y,10+k,y,GOUD[1]); k>1 and c.r(13-k,y,13-k,y,GOUD[0]); k>2 and c.r(10+k,y,10+k,y,GOUD[2])
        k=8 if y>9 else int(8*math.sqrt(max(0,1-((9-y)/7)**2))) if y>2 else 0
        for x in range(12-k,12+k):
            if open_: q=ZWART if y<12 else ZW[3] if y<17 else ZW[2] if y<20 else VLOER_[4] if y<23 else VLOER_[3] if y<27 else VLOER_[2]; q=(R[1] if x%2 else R[2]) if (x<12-k+max(1,3-abs(y-12)//5) or x>=12+k-max(1,3-abs(y-12)//5)) and y<h-3 else q
            else: u=(x-4)//4; q=R if u%2 else KALK; q=q[0 if (x-4)%4==0 else 1 if (x-4)%4<3 else 2]; q=q if y<h-2 else R[3]
            c.p(x,y,q)
    if not open_:
        t=vloertrom(R,n,False); 
        for y in range(-6,7):
            for x in range(-6,6):
                d=math.hypot(x+.5,y)
                if d<6.4: i,j=x+.5,y; c.p(12+x,17+y,ZW[4] if d>5.4 else R[2] if {0:math.hypot(i,j)<2.3,1:1.0<abs(i)+abs(j)<3.4,2:abs(j-(abs(((x+8)%4)-1.5)*1.6-1.2))<1.0 and abs(i)<4}[n] else KALK[0])
    return c
def vlinderdoek():
    """groot achterdoek van het podium: vlinder met gouden rand"""
    c=C(112,82); cx=55.5; Q=C(112,76)
    def in_(x,y): i=abs(x-cx); return min(math.hypot((i-28)/25,(y-26)/24),math.hypot((i-19)/17,(y-56)/17))
    for y in range(76):
        for x in range(112):
            i,a=abs(x-cx),in_(x,y)
            if a>1: continue
            t=math.atan2(y-40,i); d=math.hypot(i,y-40); R=HERA if y<44 and (i-28)**2/625+(y-26)**2/576<=1 else MAGR; l=0 if x<cx and y<30 else 1; k=R[l] if a<.8 else ZW[2]
            if a<.8 and abs(((t*4.2)%1)-.5)<.07 and d>10: k=R[2]
            if .78<a<.86: k=GOUD[1]
            if a>.94: k=ZW[4]
            for (px,py,r) in ((33,20,8.5),(21,59,6),(44,30,4)):
                e=math.hypot(i-px,y-py)
                if e<r: k=ZW[4] if e>r-1.2 else GEEL5[1] if e>r*.55 else TURK[1] if e>r*.25 else WIT
            if a>=.88 and a<.93 and int(t*14)%2==0: k=WIT
            Q.p(x,y,k)
    c.at(Q,0,6); T=Toneel(24,96,90); T.zet(bol(12,74,32,6,5,24),lambda q:(np.zeros(len(q.x)),[GEEL5,ZW],np.where(I(q.z)//6%2==0,0,1)),GEEL5,z=(4,60)); T.zet(bol(12,76,56,8,6,7.5),None,ZW,z=(46,66))
    for s in (-1,1): OOG(T,12+s*3.6,81,56,2.9); spriet(T,[(12+s*3,76,62),(12+s*7,76,72)],1.1,ZW,2.2,GOUD)
    c.at(klaar(T),44,4); return c
def bordkast(R=TURK):
    """touwladder-knop: 'backstage'-deurtje, 16 breed"""
    c=C(16,30); c.r(0,0,15,29,HOUT[4]); c.r(1,1,14,28,R[1]); c.r(1,1,2,28,R[0]); c.r(13,1,14,28,R[2]); c.r(3,4,12,11,HOUT[4]); c.r(4,5,11,10,GEEL5[1]); c.r(5,7,8,8,ZW[4]); 
    for j in range(5): c.r(8+0,5+j,8+min(j,4-j),5+j,ZW[4])
    c.r(3,14,12,26,R[2]); c.r(4,15,11,25,R[1]); c.r(11,18,12,19,GOUD[1]); return c
def bel():
    """fluit aan een paal: laat de stoet los en begint de zaal opnieuw"""
    c=C(16,32); c.r(6,12,9,30,HOUT[4]); c.r(7,12,8,29,HOUT[1]); c.r(3,28,12,31,HOUT[4]); c.r(4,29,11,30,HOUT[2]); c.r(1,1,14,14,HOUT[4]); c.r(2,2,13,13,ROOD[1]); c.r(2,2,13,3,ROOD[0]); c.r(2,12,13,13,ROOD[2])
    for y in range(-4,5):                                           # rond pijltje
        for x in range(-4,5):
            d=math.hypot(x,y)
            if 2.2<d<4.4 and not(x>0 and -3<y<0): c.p(7+x,8+y,WIT)
    c.r(10,4,12,4,WIT); c.r(12,4,12,7,WIT); c.r(10,7,12,7,WIT); c.p(11,6,WIT); return c
if __name__=='__main__':
    import sys
    L=[lieveheers(),lieveheers(32,32,20,OKER),rupswagen(),rupswagen(48),bijwagen(),vlinderwagen(),vlinderwagen(64),keverwagen(),bloemwagen(),drums(),surdo(),drumrij(),drumrij(48),confettiton(),box(),kistje(),potpalm(),kledingrek(),kledingrek(48),hek(64),slinger(96),raam(),masker(),waaier(),affiche(),*[vloertrom(R,n,k) for R,n in ((ROOD,0),(HERA,1),(MAGR,2)) for k in (0,1)],confetti(1),confetti(2),gordijn(ROOD,0,0),gordijn(ROOD,0,1),gordijn(HERA,1,0),gordijn(MAGR,2,0),vlinderdoek(),bordkast(),bel()]
    S=C(560,330); S.r(0,0,559,329,VLOER_[1]); x=y=4; rh=0
    for o in L:
        if x+o.w>555: x=4; y+=rh+6; rh=0
        S.at(o,x,y); x+=o.w+6; rh=max(rh,o.h)
    Image.fromarray(S.a).convert('RGB').resize((1680,990),0).save(sys.argv[1])
