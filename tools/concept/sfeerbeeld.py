"""Proef: sfeerbeeld bij het eerste bezoek aan een plek (Jordi, 30 dec), hier La Caltura. Niet in de ROM.
Alles op het GBA-raster (240x160). python3 tools/concept/sfeerbeeld.py stil <uit.png> | delen <uit.png>; de films: sfeerfilm.py"""
import sys,os,math,random
import numpy as np
from PIL import Image
R_=os.path.dirname(os.path.abspath(__file__))
sys.path[:0]=[R_+'/kaarten',R_+'/../grounded']
from eigen import C,hx,HOUT,ROOD,OKER,TURK,ROZE,TEJA,KALK,GLAS,BLW,GRAS,BLAD,STEEN
from opening import relief,fbm
from mamallpa_intro import clean
W,H=240,160
KL=hx('ffd0a0','e89868','c87050','984850','603048','382440')       # rots van de kloof
VER=hx('d8b0a8','c08890','a07088','785878','584468')               # dezelfde rots ver weg, met lucht ertussen
WEI=hx('d8e078','a8c858','78a850','508848','305c48'); WAT=hx('f8ffff','a8e8f8','60b8e8','3888d0','2860a0')
SNW=hx('ffffff','e0ecf8','b0c4e8','8094c8','5c6098'); BRG=hx('c8a0b0','a07890','785878','544468','3c3454')
PUN=hx('f8e8a0','e8cc80','d0ac60','a88448','6c5038')                    # goudgeel hooglandgras, als op de kaart
WLK=hx('ffffff','ecf4fc','cce0f4','a4c4e8')
def lucht(h=H,a=(72,136,224),b=(208,240,248)):
    c=C(W,h)
    for y in range(h):
        t=min(1,y/(h*.72)); t=t**.8; c.a[y,:]=[int(a[i]+(b[i]-a[i])*t)&0xF8 for i in range(3)]+[255]
    return c
def wolk(w,seed=0,R=WLK,dicht=1.0):
    """stapelwolk: ronde bollen, van linksboven verlicht; de onderkant is een rij platte bollen, geen rechte streep"""
    r=random.Random(seed); m=w//2+8; g=w+2*m; h=int(w*.8)+16; bo=h-m//2-4; B=[]; n=max(4,min(9,w//9))
    for i in range(n):
        t=(i+.5)/n; q=math.sin(math.pi*t)**.7; rr=w*(.09+.10*q)*r.uniform(.8,1.2); B.append((m+w*.08+t*w*.84,bo-rr*.6-q*w*.13*r.random(),rr))
    for i in range(2,n-2,2): t=(i+.5)/n; B.append((m+w*.1+t*w*.8,bo-w*.24,w*.13*r.uniform(.9,1.15)))
    yy,xx=np.mgrid[0:h,0:g]; T=np.full((h,g),-1); lo=max(y for _,y,_ in B)
    for x,y,rr in sorted(B,key=lambda b:b[1]):
        plat=np.where(yy>y,1.9,1.0); d=np.hypot(xx-x,(yy-y)*plat); k=d<=rr; l=((xx-x)*.45+(yy-y)*plat*.9)/rr; T[k]=np.where(l<.30,0,np.where(l<.68,1,np.where(l<.92,2,3)))[k]
    T=clean(T+1,2)-1; ys,xs=np.where(T>=0); T=T[ys.min():ys.max()+1,xs.min():xs.max()+1]; c=C(T.shape[1],T.shape[0])
    for k in range(4): c.a[T==k]=(*R[k],255)
    return c
def bergen(h=190,base=138):
    """de grote sneeuwberg boven de stad, met lagere toppen ernaast"""
    m,sh,al,zz=relief(256,64,[(120,30,122,112),(158,22,88,70),(44,44,78,66),(210,40,86,70),(250,20,56,44),(4,20,58,44)],33,base,tilt=.30,rough=22,h=h)
    n=fbm(h,256,24,5); T=np.where(sh>.62,0,np.where(sh>.40,1,np.where(sh>.16,2,3))); sn=(al+(n-.5)*60-(sh<.3)*10)>50; sn|=(np.arange(h)[:,None]<base-44+(fbm(h,256,20,71)-.5)*70)   # losse rotsvlekjes boven de sneeuwgrens weg
    T=np.where(sh>.62,0,np.where(sh>.40,1,np.where(sh>.16,2,3))); T=np.where(m,T+np.where(sn,0,4),-1); T=clean(T+1,3)-1
    c=C(256,h)
    for k in range(4): c.a[T==k]=(*SNW[k],255); c.a[T==k+4]=(*BRG[k+(0)],255)
    m2,s2,_,_=relief(256,40,[(20,14,62,46),(64,10,48,40),(100,16,66,48),(140,8,46,38),(176,14,64,48),(214,10,50,42),(248,16,60,40)],8,h-22,tilt=.4,rough=12,h=h)
    m2[h-24:]=1; T2=clean(np.where(m2,np.where(s2>.60,0,np.where(s2>.34,1,np.where(s2>.12,2,3))),-1)+1,3)-1     # rotsvoet: kale voorbergen
    k=T>=0; rand=k&~np.pad(k,((1,0),(0,0)))[:-1]; c.a[rand&sn]=(*SNW[1],255)
    for k in range(4): c.a[T2==k]=(*BRG[k],255)
    k=T2>=0; c.a[k&~np.pad(k,((1,0),(0,0)))[:-1]]=(*VER[0],255); return c
# ---- huizen in drie maten, schuin van boven: dak met pannen, lage muur
DAK=(TEJA,ROOD,hx('f8c090','e09868','c07050','904848','582c40')); MUUR=(ROZE,OKER,KALK,hx('ffd8b0','f0a878','d08058','a05848','582c40'))
def huis(w,s=0,licht=None,plat=False):
    """w = breedte; dak ±45%, muur ±45%"""
    r=random.Random(s*7+w); D=DAK[s%3]; M=MUUR[(s*3+s//4)%4]; dh=max(3,round(w*.40)); mh=max(3,round(w*.42)); c=C(w+3,dh+mh+3); L=D[4]
    ins=max(1,w//7); y0=1
    x0,x1=1,w
    if plat:                                                     # zelfgebouwd huis met dakterras
        c.r(x0,y0,x1,y0+dh,L); c.r(x0+1,y0+1,x1-1,y0+dh-1,KALK[1]); c.r(x0+1,y0+dh-1,x1-1,y0+dh-1,KALK[2]); c.r(x0+2,y0+2,x1-2,y0+dh-2,KALK[2]) if w>11 else None
        if w>15: c.r(x1-6,y0,x1-3,y0+3,BLW[4]); c.r(x1-5,y0,x1-4,y0+2,BLW[1])
    for j in range(dh+1) if not plat else ():
        i=round(ins*(1-j/dh)); a,b=x0+i-(j==dh),x1-i+(j==dh); c.r(a,y0+j,b,y0+j,L if j in(0,dh) else D[0] if j==1 else D[1] if j<dh*.6 else D[2])
        if 0<j<dh:
            c.p(a,y0+j,L); c.p(b,y0+j,L)
            for x in range(a+1,b): 
                if w>10 and (x-x0)%3==2 and j>1: c.p(x,y0+j,D[2] if j<dh*.6 else D[3])
    m0=y0+dh+1; m1=m0+mh-1; a,b=x0+1,x1-1; c.r(a-1,m0,b+1,m1,L); c.r(a,m0,b,m1-1,M[1]); c.r(a,m0,b,m0,M[3]); c.r(b-max(1,w//8)+1,m0+1,b,m1-1,M[2])
    G=licht or (BLW[1],BLW[2]); 
    if w<11: c.p(a+1,m0+1,G[1]); c.p(b-2,m0+1,G[1]); w>8 and c.r(a+3,m1-1,a+4,m1-1,HOUT[3])
    else:
        q=max(2,w//7); d=w//2-q//2+1
        for x in (a+1,b-q-max(1,w//8)+1): c.r(x,m0+2,x+q-1,m0+1+q,G[1]); c.r(x,m0+2,x+q-1,m0+2,G[0])
        c.r(d-1,m1-q-2,d+q,m1-1,L); c.r(d,m1-q-1,d+q-1,m1-1,TURK[2] if s%2 else HOUT[2]); c.r(d,m1-q-1,d,m1-1,TURK[1] if s%2 else HOUT[1])
    c.voet=m1; return c
def paleis(licht=None):
    """het grote gebouw met de klok aan het plein"""
    c=C(46,40); L=TURK[4]; G=licht or (BLW[1],BLW[3])
    def dak(x0,y0,x1,y1,ins):
        for y in range(y0,y1+1):
            i=round(ins*(1-(y-y0)/max(1,y1-y0))); c.r(x0+i,y,x1-i,y,L if y in(y0,y1) else TURK[1] if y<y0+2 else TURK[2]); c.p(x0+i,y,L); c.p(x1-i,y,L)
            if y0<y<y1: [c.p(x,y,TURK[3]) for x in range(x0+i+3,x1-i,3)]
    c.r(2,18,43,37,OKER[4]); c.r(3,18,42,36,OKER[1]); c.r(37,20,42,36,OKER[2]); dak(1,12,44,19,3); c.r(3,20,42,20,OKER[3])
    for x in (5,10,32,37): c.r(x,22,x+2,25,G[1]); c.r(x,22,x+2,22,G[0]); c.r(x-1,29,x+3,36,OKER[4]); c.r(x,30,x+2,36,HOUT[4]); c.r(x,28,x+2,28,OKER[0])
    c.r(15,8,30,37,OKER[4]); c.r(16,8,29,36,OKER[0]); c.r(26,9,29,36,OKER[2]); dak(14,1,31,8,5)
    for y in range(10,17):
        for x in range(19,27):
            if math.hypot(x-22.5,y-13)<=3.6: c.p(x,y,OKER[4] if math.hypot(x-22.5,y-13)>2.7 else KALK[0])
    c.r(22,11,22,13,OKER[4]); c.p(23,13,OKER[4]); c.r(19,26,26,36,OKER[4]); c.r(20,27,25,36,HOUT[3]); c.r(20,27,21,36,HOUT[2]); c.voet=37; return c
def kraam(K):
    """marktkraam: gestreept zeil dat naar voren afloopt, palen, donkere binnenkant, toonbank met waar"""
    c=C(17,17); D=K[4]
    for j in range(6):
        i=2-j//2; c.r(i,j,16-i,j,D)
        if j: [c.p(x,j,(KALK[0] if j<4 else KALK[1]) if ((x-8)*8//(8-i)+80)//3%2 else K[1] if j<4 else K[2]) for x in range(i+1,16-i)]
    c.r(0,6,16,6,D); [c.p(x,7,D) for x in range(0,17) if x%4!=3]; c.r(2,7,14,11,HOUT[4]); c.r(1,7,1,16,HOUT[3]); c.r(15,7,15,16,HOUT[3])
    for x in range(3,14,2): c.r(x,10,x+1,11,(ROOD[1],OKER[0],BLAD[1],OKER[1])[x//2%4])
    c.r(1,12,15,12,HOUT[0]); c.r(1,13,15,16,D); c.r(2,13,14,15,HOUT[1]); c.r(2,15,14,15,HOUT[2]); c.voet=16; return c
def station():
    """bergstation van de kabelbaan: rood boogdak, open mond waar de cabine in gaat"""
    c=C(25,19); D=ROOD[4]
    for j in range(7): i=max(0,4-j*2); c.r(i,j,24-i,j,D); j and c.r(i+1,j,23-i,j,ROOD[0] if j==1 else ROOD[1] if j<4 else ROOD[2])
    c.r(1,7,23,18,D); c.r(2,8,22,17,KALK[1]); c.r(20,8,22,17,KALK[3]); c.r(2,8,22,8,KALK[3]); c.r(4,9,13,17,D); c.r(5,10,12,17,HOUT[4]); c.r(5,16,12,17,STEEN[1])
    c.r(16,10,18,13,BLW[2]); c.r(16,10,18,10,BLW[1]); c.voet=18; return c
def boompje(n=9):
    c=C(n,n+2); m=n//2
    for y in range(n):
        for x in range(n):
            if math.hypot(x-m,(y-m)*1.05)<=n/2-.3: l=(x-m)*.5+(y-m)*.85; c.p(x,y,WEI[4] if math.hypot(x-m,(y-m)*1.05)>n/2-1.2 and l>0 else WEI[1] if l<-1 else WEI[2] if l<1.5 else WEI[3])
    c.r(m,n-1,m,n+1,HOUT[3]); c.voet=n+1; return c
# ---- de kloof: terrassen van ver naar dichtbij. (y van de rand, binnenste x, voet van de wand, huisbreedte)
LI=[(63,113,82,6),(70,104,87,7),(79,95,94,8),(90,83,103,11),(104,66,118,14),(122,42,142,19)]
RE=[(60,136,82,6),(68,146,87,7),(76,157,94,8),(87,170,103,11),(101,187,118,14),(119,211,142,19)]
def golf(x,k,a): return a*(math.sin(x*.21+k*2.1)+.6*math.sin(x*.47+k*4.3))
def rivierx(y):
    """midden en halve breedte van de rivier op beeldlijn y (82..160)"""
    t=(y-82)/78; return 126+13*math.sin(t*4.3+.5)*(.25+t*.95)+t*4,1.2+t**1.35*24
def kloof(nacht=False,H_=H):
    """alles onder de horizon: dal met rivier, wanden, terrassen, huizen. Geeft het beeld en de losse gegevens voor de beweging"""
    c=C(W,H_); info=dict(rook=[],vlag=[],val=None); n1=fbm(200,256,10,3); n2=fbm(200,256,26,8); LT=(hx('f8f0a0','f8c850') if nacht else None)
    # verste heuvels
    for x in range(W):
        y=int(66+5*math.sin(x*.045+1)+3*math.sin(x*.11)); c.r(x,y,x,92,VER[1]); c.r(x,y,x,y+1,VER[0])
        for j in range(y+3,92): (n1[j,x]>.58) and c.p(x,j,VER[2])
    # dalbodem
    for y in range(80,H_):
        t=(y-80)/80
        for x in range(W):
            m,b=rivierx(max(82,y)); d=x-m; q=n2[y,(x+int(d*.2))%256]
            c.p(x,y,WEI[1] if q>.5 else WEI[2])
            if abs(d)<b+1+t*4: c.p(x,y,OKER[1] if d<0 else OKER[2])
            if abs(d)<=b: c.p(x,y,WAT[4] if d<-b+1+t*2 else WAT[3] if d<-b*.45 or d>b*.7 else WAT[2])
    dal=c.a.copy()
    r=random.Random(4)
    for y,dx,n in ((99,-17,5),(101,21,5),(108,-24,7),(112,27,7),(117,-34,8),(124,36,9),(131,-38,10)):
        o=boompje(n); m,b=rivierx(y); c.at(o,int(m+dx-n//2),y-o.voet)
    for y,dx,w,h in ((106,-31,12,4),(118,-46,18,6),(110,16,13,4),(126,36,22,7)):     # akkers langs de rivier
        m,b=rivierx(y)
        for j in range(h):
            for i in range(w): c.p(int(m+dx+i+j*(.7 if dx<0 else .2)-j),y+j,PUN[3] if j%2 else WEI[3])
    for y,x,w,s in ((103,103,9,1),(107,152,10,2),(135,82,16,5),(141,176,16,3)): o=huis(w,s,LT); schaduw(c,x,y,w); c.at(o,x,y-o.voet)
    for y in range(70,83): c.r(125,y,128,y,WAT[2]); c.p(126,y,WAT[0] if y%4<3 else WAT[1]); c.p(128,y,WAT[1]); c.p(124,y,VER[3]); c.p(129,y,VER[3])   # bron: waterval uit de kloofwand
    c.r(123,82,130,83,WAT[1]); c.r(124,82,129,82,WAT[0])
    m,b=rivierx(116); x0,x1=int(m-b-5),int(m+b+6)               # brug
    for x in range(x0,x1+1): q=int(3*math.sin(math.pi*(x-x0)/(x1-x0))); c.r(x,114-q,x,118-q,HOUT[4]); c.r(x,115-q,x,116-q,HOUT[0] if x%3 else HOUT[2]); c.p(x,117-q,HOUT[2])
    for k in range(6):
        for kant,(yt,xi,vf,hb) in ((-1,LI[k]),(1,RE[k])): terras(c,k,kant,yt,xi,vf,hb,n1,info,LT)
    o=station(); schaduw(c,166,66,24); c.at(o,164,66-o.voet); return c,info
def schaduw(c,x,y,w):
    """slagschaduw rechts van de voet, op de grond die er al ligt"""
    n=max(1,w//5)
    for i in range(n+1):
        for j in range(max(1,n)): 
            X,Y=x+w+i-j//2,y-j
            if 0<=X<c.w and 0<=Y<c.h and c.a[Y,X,3]: c.a[Y,X,:3]=(c.a[Y,X,:3]*.72).astype(int)&0xF8
def terras(c,k,kant,yt,xi,vf,hb,n1,info,LT):
    P=VER if k<1 else KL; gr=PUN; xs=range(0,xi+1) if kant<0 else range(xi,W); rand={}
    for x in xs:
        d=abs(xi-x); y=yt-d*.07+golf(x,k,.7+k*.25); E=9+3*k; e=max(0,1-d/E); y+=(vf-yt-2)*(1-math.sqrt(max(0,1-e*e))); rand[x]=int(round(y))
    for x in xs:
        d=abs(xi-x); y=rand[x]; dik=3+k; bo=vf+int(min(d,30)*.12); o=min(y+dik+2+k//2,bo)
        for j in range(o,min(c.h,bo+1)):                          # rotswand: lagen met verticale kloven; links ligt in de schaduw, rechts in het licht
            laag=(j-y+int(golf(x,k,1)))%(5+k); kloof_=n1[(j//3)%200,(x*2+k*31)%256]
            t=(2 if kant<0 else 1)+(laag==0)+(kloof_>.66)-(kloof_<.30 and laag==1); 
            if j>bo-2: t+=1
            c.p(x,j,P[max(0,min(4,t))])
        c.r(x,y,x,min(c.h-1,o-1),gr[1] if k else gr[0]); c.p(x,y,gr[0]); c.r(x,o-1,x,o-1,P[4] if k>1 else P[3]); c.p(x,o,P[0] if kant>0 else P[1])
        if (x*7+k*3)%9==0 and k>1: c.p(x,y+2,gr[2])
        if (x*5+k)%7<2 and k>1: c.p(x,o,gr[2])                     # gras hangt over de rand
    r=random.Random(k*10+kant); L=[]; pl=(k==4 and kant<0); x=(-4 if kant<0 else W-2)
    eind=xi-hb-6-2*k if kant<0 else xi+6+2*k; stap=1 if kant<0 else -1; i=0
    x=r.randrange(-6,0) if kant<0 else W+r.randrange(-8,0)-hb+4
    while (x<eind if kant<0 else x>eind):
        X=max(0,min(W-1,x+hb//2)); s=r.randrange(24); wb=hb+r.choice((-1,0,0,1)); L.append((x,rand.get(X,yt)+2+k//2+r.choice((0,0,1)),s,wb)); i+=1
        x+=stap*(wb+r.choice((1,2,3,4+k)))
    if pl: L=[q for q in L if q[0]<4]
    if k==4 and kant>0: L=[q for q in L if q[0]>205]
    if k==5: L=[q for q in L if (q[0]<4 if kant<0 else q[0]>226)]
    if k in(1,2,3): L+=[(x+hb//2+1,y-3-k,(s*5+7)%24,wb) for x,y,s,wb in L if r.random()<.6 and (x+hb*1.6<eind if kant<0 else x+hb//2>eind+3) and not(k==3 and kant<0 and x<62)]
    if k==3 and kant<0: L=[q for q in L if q[0]>56 or q[0]<8]
    for x,y,s,wb in sorted(L,key=lambda q:q[1]): o=huis(wb,s,LT,plat=s%5==0); schaduw(c,x+1,y,wb) if k else None; c.at(o,x,y-o.voet); (r.random()<.35 and k in(2,3)) and info['rook'].append((x+wb-2,y-o.voet))
    if pl:                                                       # het plein met het paleis en de markt
        o=paleis(LT); Y=rand[34]+4; schaduw(c,15,Y,46); c.at(o,12,Y-37)
        for x,K in ((1,ROOD),(56,OKER)): pass
    if k==4 and kant>0:
        for x,K in ((188,ROOD),(206,BLW),(224,OKER)): Y=rand[min(239,x+6)]+6; o=kraam(K); schaduw(c,x,Y,16); c.at(o,x,Y-16)
def kabine(w,R=ROOD,raam=None):
    """cabine van de kabelbaan, w = breedte (7 tot 48); hangt met zijn haak op het midden boven"""
    h=round(w*1.02); st=max(2,round(w*.34)); c=C(w,h+st); m=w//2; G=raam or (GLAS[1],GLAS[2],GLAS[3]); L=R[4]; Y=st
    c.r(m-(w>12),0,m+(w>20),st,STEEN[3] if w>12 else STEEN[4]); w>12 and c.r(m-w//7,0,m+w//7,max(0,w//16),STEEN[4])
    k=max(1,w//9)
    for j in range(h):
        i=k-j if j<k else k-(h-1-j) if j>h-1-k else 0; i=max(0,i); c.r(i,Y+j,w-1-i,Y+j,L)
        if 0<j<h-1:
            a,b=i+1,w-2-i; dk=j<h*.26
            c.r(a,Y+j,b,Y+j,R[0] if j==1 else R[1] if dk else R[2] if j<h*.72 else R[2]); c.r(max(a,b-max(0,w//10)),Y+j,b,Y+j,R[3] if w>9 else R[2])
    y0,y1=Y+round(h*.30),Y+round(h*.68)
    if w>12: c.r(1,y0-2,w-2,y0-2,R[3])
    n=2 if w>=8 else 1; q=max(1,w//12); br=(w-2-q*(n+1)-w//10)/n
    for z in range(n):
        x0=round(1+q+z*(br+q)); x1=round(x0+br-1); c.r(x0,y0,x1,y1,L if w>15 else G[1]); a=(w>15)
        c.r(x0+a,y0+a,x1-a,y1-a,G[1]); c.r(x0+a,y1-a-(y1-y0)//3,x1-a,y1-a,G[2]) if w>9 else None
        if w>16:
            for j in range(y0+1,y1): X=x0+2+(y1-j)*2//3; [c.p(X+e,j,G[0]) for e in range(max(1,w//14)) if x0<X+e<x1]
    if w>16: c.r(2,Y+round(h*.80),w-3,Y+round(h*.80)+w//24,KALK[1]); c.r(w-2-w//10,Y+round(h*.80),w-3,Y+round(h*.80)+w//24,KALK[2])
    c.haak=(m,0); return c
def mast(h=66):
    """stalen mast, schuin van voren"""
    c=C(26,h); 
    for y in range(6,h-3):
        b=3+round((y-6)/(h-9)*5); c.r(12-b,y,12-b+1,y,STEEN[1]); c.p(12-b-1,y,STEEN[4]); c.p(12-b+2,y,STEEN[4]); c.r(12+b,y,12+b+1,y,STEEN[2]); c.p(12+b-1,y,STEEN[4]); c.p(12+b+2,y,STEEN[4])
        z=(y-6)%12; X=round(-b+2+z/11*(2*b-3)); c.p(12+X,y,STEEN[2]); c.p(12-X+1,y,STEEN[3])
        if z==0: c.r(12-b,y,12+b+1,y,STEEN[4]); c.r(12-b+2,y-1,12+b-1,y-1,STEEN[2])
    c.r(1,0,24,5,STEEN[4]); c.r(2,1,23,2,STEEN[0]); c.r(2,3,23,4,STEEN[2]); c.r(1,h-4,24,h-1,STEEN[4]); c.r(2,h-3,23,h-3,STEEN[1]); c.r(2,h-2,23,h-2,STEEN[2]); return c
def tekst(t,s=2,K=((248,248,248),(16,16,40))):
    """letters van het spel zelf, dubbele grootte"""
    im=np.array(Image.open(R_+'/../../graphics/fonts/latin_short.png').convert('RGB')).astype(int); G=[]
    for ch in t:
        k=0 if ch==' ' else 0xBB+ord(ch)-65 if ch<'a' else 0xD5+ord(ch)-97; g=im[k//16*16:k//16*16+16,k%16*16:k%16*16+16]; G.append(g)
    return G
def licht_pad(z): return 1/z
if __name__=='__main__':
    kl,_=kloof(); b=lucht(); m=bergen(); o=C(W,H); o.a[:]=b.a
    for q in (m,kl): k=q.a[:H,:W,3]>0; o.a[k]=q.a[:H,:W][k]
    v=C(W,H*2); v.a[:H]=o.a; v.a[H:]=(120,150,190,255); x=2
    for w in (48,36,26,18,13,9,7): q=kabine(w); v.at(q,x,H+4); x+=w+4
    v.at(mast(),200,H+2); x=2
    for w,z in ((90,1),(60,2),(40,3),(28,4)): v.at(wolk(w,z),x,H+80); x+=w+3
    Image.fromarray(v.a).convert('RGB').resize((W*5,H*10),0).save(sys.argv[-1])
