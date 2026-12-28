"""Het Kruinwoud (werktitel): jungle in twee lagen die precies boven elkaar liggen.
kruinwoud = de bosbodem, kruinen = de boomkruinen. Lianen gaan omhoog, gaten in het bladerdek laten je op dezelfde plek op de bodem vallen.
Plekken op de bodem die dicht zijn, haal je dus alleen van boven. Beweging (waterval, water, vuurvliegjes) = paletwissels: LEVEND.
python3 kruinwoud.py is niet nodig: proef7.py en nieuw7.py kennen beide plekken."""
import veld
import proef7
from proef7 import *
KR1=hx('d8f880','98d848','58a838','286838','103828'); KR2=hx('c0f0b0','78c890','409070','205860','103040'); KRZ=hx('fff0f0','f8b8d0','e878a8','a04078','481840')
GDK=hx('fffcb0','f0d850','c89c30','886020','402c10'); DIEPB=hx('387048','285840','204838','183830','102828'); SCHORS=hx('d8b088','a87850','785038','503428','281c20')
VALK=hx('e0fff8','a8f0f0','58d0e0','30a0c8')                    # vier fasen van het vallende water, nergens anders gebruikt
GLINS=hx('b0ffe0','78d8c8'); VLIEG=hx('f0ff50','507840')
LEVEND=dict(val=[tuple(c) for c in VALK],glins=[tuple(c) for c in GLINS],vlieg=[tuple(c) for c in VLIEG])
def leefkleuren(): return {tuple(int(v)&0xF8 for v in c) for q in LEVEND.values() for c in q}
import gba; gba.LEEFKLEUR.update(leefkleuren())
def valstroom(k,x0,x1,y0,h,W_):
    """waterval waarvan de banden echt zakken: de fase loopt met y mee, het palet schuift"""
    for x in range(x0,x1):
        o=(0,1,3,2,0,2,1,3)[(x//2)%8]*3
        for y in range(y0,y0+h): k.g.p(x,y,VALK[((y+o)//4)%4] if x0+2<=x<x1-2 else W_[3])
    for i in range((x1-x0)//8+1):
        for dy in range(-4,5):
            for dx in range(-5,6):
                if dx*dx+dy*dy*1.4<=22: k.g.p(x0+i*8+dx,y0+h-1+dy,WIT if dy<1 else W_[0])
PROEF=dict(kruinwoud=1500)                                      # meer volgordes proberen bij het verdelen van de paletten
def zacht(g):
    """de kronen van de reuzen vallen op: hun tegels liever niet laten samengaan met een lijkende tegel"""
    for R in (KR1,KR2,KRZ,GDK):
        o=woudreus(R); q=o.a.copy(); q[...,:3]&=0xF8; q[q[...,3]==0]=0
        for y in range(0,o.h//8*8,8):
            for x in range(0,o.w//8*8,8): g.ZACHT[q[y:y+8,x:x+8].tobytes()]=12.
def woudreus(R=KR1,g=144,h=176,open_=True,bloem=None):
    """woudreus: brede stam met plankwortels, kruin van bladplukken, lianen"""
    c=C(g,h); cx=g//2; top=h*46//100
    for y in range(top,h-3):
        v=(y-top)/(h-top); k=int(g*.11+max(0,v-.5)**2*g*.62)
        for x in range(cx-k,cx+k+1):
            u=(x-cx)/k; t=0 if u<-.72 else 1 if u<-.15 else 2 if u<.55 else 3; n=int((x-cx)*7/max(8,k)+30)
            if n%3==0 and v>.35: t=min(4,t+1)
            if v>.93 and n%3==1: continue
            c.p(x,y,SCHORS[t])
    c.outline(SCHORS[4]); b=C(g,h); rr=random.Random(4); pts=[]; A,B=g/2-13,h*.27
    for f,n in ((0,1),(.34,7),(.66,13),(.96,20)):
        for i in range(n): a=2*math.pi*(i+rr.random()*.35)/n; pts.append((int(cx+A*f*math.cos(a)),int(h*.3+B*f*math.sin(a)),11))
    for x,y,r in sorted(pts,key=lambda p:-p[1]): clump(b,x,y,r,R,rr)
    b.outline(R[4]); c.at(b,0,0)
    for x,n in ((g//5,30),(g//3,46),(g*2//3,40),(g*4//5,26)):
        y0=int(np.flatnonzero(b.a[:,x,3])[-1])
        for j in range(n): c.p(x+(j//4)%2,y0+j,KR1[2]); (j%5==1) and (c.p(x+1,y0+j,KR1[1]),c.p(x-1,y0+j,KR1[3]))
    if open_:                                                   # holte met een ladder van liaan
        yb=h-3
        for y in range(yb-30,yb+1):
            q=9 if y>yb-20 else int(math.sqrt(max(0,81-(yb-20-y)**2)))
            for x in range(-q,q): c.p(cx+x,y,SCHORS[4] if abs(x+.5)>q-1.5 else ZWART)
        for y in range(yb-26,yb+1): c.p(cx-4,y,KR1[1]); c.p(cx+3,y,KR1[1]); (y%5==0) and c.r(cx-4,y,cx+3,y,KR1[2])
    return c
def vuurvlieg():
    c=C(16,16)
    for x,y in ((3,4),(11,2),(7,11)): c.r(x,y,x+1,y+1,VLIEG[(x+y)%2])
    return c
def orchidee(R=KRZ):
    c=C(16,16)
    for x,y in ((7,13),(6,12),(8,12),(4,11),(10,11),(3,12),(11,12)): c.p(x,y,KR1[2]); c.p(x,y+1,KR1[3])
    for x,y in ((7,4),(4,7),(10,7)):
        for dx,dy in ((0,-1),(-1,0),(1,0),(0,1)): c.r(x+dx,y+dy,x+dx+1,y+dy,R[1 if dy<1 else 2])
        c.r(x,y,x+1,y,GEEL); c.r(x,y+2,x,11,KR1[2]) if x==7 else None
    c.outline(R[4]); return c
def reuzenblad():
    """groot blad waar je onderdoor kijkt"""
    c=C(32,32)
    for m,f in ((11,-1),(21,1)):
        for y in range(6,28):
            q=(1-((y-17)/11)**2)**.5*9
            for x in range(int(-q),int(q)+1): X=m+x+f*(17-y)//5; c.p(X,y,KR1[0 if x==0 else 2 if (y+abs(x))%4==0 else 1 if x<0 else 2])
    c.r(15,24,16,31,KR1[3]); c.outline(KR1[4]); return c
JUNG=hx('a8e078','70b850','488c44','28603c','143828'); JUNGP=hx('e8c898','c09868','987048','684830','382820'); RIV=hx('d0fff0','88e0c8','48b8a8','288890','185868')
BIO['woud']=b_(JUNG,JUNGP,hx('b8c0a0','889878','607058','404c44','202c2c'),RIV,T2(JB,BLAD,JB),BLAD,0,lambda:[jungle.varen(),vuurvlieg(),jungle.paddo(),orchidee()],hx('b8c0a0','889878','607058','404c44','202c2c'),1.5,n=(9,4))
BIO['bloeiwoud']=b_(JUNG,hx('fff0f0','f0d0d8','d0a0b8','986888','503050'),hx('b8c0a0','889878','607058','404c44','202c2c'),RIV,T2(KRZ,KRZ,PAB),BLAD,0,lambda:[bloesem(KRZ),orchidee(),vuurvlieg()],hx('b8c0a0','889878','607058','404c44','202c2c'),1.8,n=(9,4))
BIO['kruin']=dict(BIO['wolk'],bm=lambda:[tree(1,None,R=KR1)],st=lambda:[orchidee(),orchidee(PAB)],dicht=0,K=KR1,G=KR1,PP=JUNGP)
def glinster(k):
    """lichtjes op het water die aan- en uitgaan"""
    n=k.nat.reshape(k.H,P,k.W,P).all((1,3))
    for y,x in zip(*np.nonzero(n)):
        if (x*7+y*11)%5==0 and not k.bezet[y,x]: X,Y=x*P+4,y*P+6; k.g.r(X,Y,X+3,Y,GLINS[0]); k.g.r(X+6,Y+5,X+8,Y+5,GLINS[1])
def bodem_na(k):
    glinster(k); r=random.Random(9)
    for x,y in ((40,46),(29,27),(75,35),(62,59)): k.dicht[y-2:y+1,x:x+2]=False; k.dicht[y-2:y+1,x+7:x+9]=False; k.dicht[y-2:y+1,x+2:x+7]=True
    for x,y in VALPLEK.values(): k.bezet[y-1:y+2,x-1:x+2]=True
    k.bezet[20:25,13:17]=True                                   # landtong voor de zeldzame Pokémon
    for x0,x1,y in ((16,23,21),): val_mist(k,x0,x1,y,.7)
    dal=[(x,y) for y in range(14,33) for x in range(2,40) if k.L[y,x]==0 and not(k.bezet|k.dicht|k.nat.reshape(k.H,P,k.W,P).any((1,3)))[y,x]]; r.shuffle(dal); B=T2(KRZ,PAB,KRZ,PAB)(); vol=set()
    for i,(x,y) in enumerate(dal):                              # het dal staat vol bloesem
        if len(vol)<7 and all(abs(x-a)>2 or abs(y-b)>2 for a,b in vol) and x<37 and y>17 and not k.bezet[y-2:y+1,x:x+2].any() and not k.dicht[y,x:x+2].any() and (x,y) not in VALBUUR: k.zetob(B[i%4],x,y,'rond',(2,1)); vol.add((x,y))
        elif not k.bezet[y,x] and r.random()<.33: k.zetob((bloesem(KRZ),orchidee())[i%4==3],x,y,None)
    from jungle import lelie
    for i,(x,y) in enumerate(((9,26),(21,26),(52,56))):
        if k.nat[y*P+8,x*P+8]: k.zetob(lelie(24 if i%2 else 32,i%2==0),x,y,None)
VALBUUR={(x,y) for x in range(29,35) for y in range(26,33)}
VALPLEK=dict(roze=(26,30),oost=(77,40),west=(9,55),fout1=(28,45),fout2=(60,23))
G7['kruinwoud']=dict(kleingolf=True,m=(88,80),buiten='bos',seed=21,bio=['woud','bloeiwoud','bloeiwoud'],wh=[2,3,4],slinger=5,brug=False,dicht=.6,strooi=.03,gras=150,na=bodem_na,watervalf=valstroom,
 vlak=[(0,'v',30,68,15,8),(0,'s',[(30,66),(30,80)],8),(0,'s',[(32,66),(46,50)],9),(0,'v',46,51,13,9),(0,'v',25,43,9,4.6),(0,'s',[(26,43),(42,49)],7),(0,'s',[(50,48),(62,24)],9),(0,'v',62,20,12,9),(0,'s',[(60,0),(60,20)],8),(0,'v',70,65,11,8),(0,'s',[(48,56),(68,65)],7),
  (0,'v',78,38,7,6),(0,'v',9,54,6,5),(0,'s',[(9,56),(12,66),(26,68)],7),(0,'v',21,25,19,9),(0,'s',[(27,30),(27,42)],7),(1,'v',20,11,19,6.4),(2,'v',20,3,17,5)],
 stroom=[(8,4,0,24),(16,7,0,24),(28,3,0,22)],z=[(9,24.5,4.2,3.6),(22.5,24.5,6.6,3.6),(53,57,5,2.6),(72,68,4,2.4)],
 w=[[(30,79),(30,68),(44,51),(56,40),(62,24),(60,10),(60,0)],[(44,51),(26,43)],[(44,53),(58,62),(68,64)],[(13,65),(30,68)]],
 o=[(lambda:woudreus(KR1),40,46,(9,3)),(lambda:woudreus(KRZ),29,27,(9,3)),(lambda:woudreus(GDK),75,35,(9,3)),(lambda:woudreus(KR1,open_=False),62,59,(9,3)),
  *[(lambda R=R:woudreus(R,open_=False),x,y,(0,0)) for R,x,y in ((KR2,40,30),(KR2,4,45),(KR1,12,79),(KR1,45,14))],
  (lambda:regenboog(144,64),11,23,(0,0),None),(reuzenblad,54,23,(2,1)),(reuzenblad,68,19,(2,1)),(reuzenblad,51,47,(2,1))],
 bos=[],rand=[(20,34,36),(4,16,60)],it=[(38,24),(80,41),(8,52),(76,66),(20,44),(68,24)])
# ---- de kruinen
KRONEN=[(26,22,11.5,10.6,KRZ),(43,13,9,7.5,KR2),(80,22,9,8,GDK),(11,54,9.5,7.6,KR2),(77,40,8.6,7.6,GDK)]   # kleur per kroon: zo zie je waar je bent
def pluktex(n=11,seed=5):
    """onregelmatige bladplukken, naadloos 32x32"""
    r=random.Random(seed); t=np.full((32,32),3); pts=[]
    while len(pts)<n: pts.append(max(((r.randrange(0,32,1),r.randrange(0,32,1)) for _ in range(20)),key=lambda q:min((min(abs(q[0]-a),32-abs(q[0]-a))**2+min(abs(q[1]-b),32-abs(q[1]-b))**2 for a,b,_ in pts),default=1e9))+(r.choice((6,7,8)),))
    for a,b,R in sorted(pts,key=lambda q:q[1]):
        for oy in (-32,0,32):
            for ox in (-32,0,32):
                for y in range(32):
                    for x in range(32):
                        dx,dy=x-a-ox,y-b-oy; d=math.hypot(dx*.95,dy*1.1)
                        if d<=R: l=(-dx*.5-dy*.9)/R; t[y,x]=0 if l>.7 and d<R-1 else 1 if l>.12 else 2 if l>-.55 else 3
    return t
def tak(k,p,b=5):
    """dikke tak die uit het bladerdek komt: loopt over de kroon"""
    m=np.zeros((k.ph,k.pw),bool)
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        n=int(max(abs(x1-x0),abs(y1-y0))*P)
        for i in range(0,n+1,2): X,Y=(x0+(x1-x0)*i/n)*P,(y0+(y1-y0)*i/n)*P; z=(slice(max(0,int(Y)-b),int(Y)+b+1),slice(max(0,int(X)-b),int(X)+b+1)); m[z]|=(k.xx[z]-X)**2+(k.yy[z]-Y)**2<=b*b
    k.zet(m,SCHORS[1]); k.zet(m&~sh(m,3,0),SCHORS[0]); k.zet(m&~sh(m,-4,0),SCHORS[2]); k.zet(edge(m,1),SCHORS[4])
def kruinland(k,T,plas=((53,57,5.4,3),(72,68,4.4,2.6),(22,26,6,3)),kronen=None,takken=None):
    """bladerdek van bovenaf: bolle plukken, rand volgt de vorm"""
    yy,xx=np.mgrid[-17:18,-17:18]; m=np.zeros((k.ph+80,k.pw+80),bool)
    for y,x in zip(*np.nonzero(T)): R=(14,10,13,11)[(x*3+2*y)%4]; Y,X=y*P+48,x*P+48; m[Y-17:Y+18,X-17:X+18]|=xx**2+yy**2<=R*R
    m=m[40:-40,40:-40]; vrij=np.ones(m.shape,bool); t=pluktex(); z_=[]
    for cx,cy,a,b in plas:   # water op de bodem, door het blad heen
        q=(((k.xx/P-cx)/a)**2+((k.yy/P-cy)/b)**2+.12*np.sin(k.xx/9+k.yy/7))<1; k.zet(q,hx(*['287878']*5)[0]); k.zet(q&edge(q,3),DIEPB[3]); k.zet(sh(q,0,2)&~q|sh(q,0,-2)&~q|sh(q,2,0)&~q|sh(q,-2,0)&~q,DIEPB[1]); g_=veld.golven(True)[k.yy%32,k.xx%32]; k.zet(q&~edge(q,4)&(g_<2),GLINS[1]); k.zet(q&~edge(q,4)&(g_>2),DIEPB[3])
    for cx,cy,a,b,R in KRONEN if kronen is None else kronen: q=((k.xx/P-cx)/a)**2+((k.yy/P-cy)/b)**2<1; q=np.kron(q[8::16,8::16],np.ones((P,P),bool))&vrij; z_.append((R,q)); vrij&=~q
    zone=[(R,q[8::16,8::16].copy()) for R,q in z_]; vr=vrij[8::16,8::16].copy(); st=jungle.stukken(T|sh(T,1,0)|sh(T,0,1)|sh(T,0,-1)|sh(T,-1,0))
    lab=np.zeros(T.shape,int)                                   # rand van drie cellen hoort bij het dichtstbijzijnde eiland
    for i_,s_ in enumerate(st): lab[s_]=i_+1
    for _ in range(3):
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)): q=sh(lab>0,dy,dx)&(lab==0); lab[q]=np.roll(lab,(dy,dx),(0,1))[q]
    for i0,s_ in enumerate(st):                                 # een los eiland krijgt één kleur, tot en met de rand (28 dec)
        if zone and s_.any():
            n_=[int((q&T&s_).sum()) for _,q in zone]; i_=int(np.argmax(n_))
            if n_[i_]>.45*(T&s_).sum():
                ruim=lab==i0+1
                for j,(R,q) in enumerate(zone): zone[j]=(R,(q|ruim) if j==i_ else q&~ruim)
                vr&=~ruim
    KL=KRONEN if kronen is None else kronen                      # kronen die elkaar raken: de rand hoort bij de dichtstbijzijnde kroon
    if KL:
        Y_,X_=np.mgrid[0:T.shape[0],0:T.shape[1]]; dd=np.stack([((X_-c[0])/c[2])**2+((Y_-c[1])/c[3])**2 for c in KL]); bij_=dd.argmin(0); mn=dd.min(0); bezet_=np.any([q for _,q in zone],0)
        for j,(R,q) in enumerate(zone): zone[j]=(R,q|(bij_==j)&~bezet_&((mn<1.2)|~T&(mn<1.9)))
    vast_=np.zeros_like(vr); z_=[]
    for R,q in zone: q=q&~vast_; vast_|=q; z_.append((R,np.kron(q,np.ones((P,P),bool))))
    vrij=np.kron(~vast_,np.ones((P,P),bool))
    z_.append((KR1,vrij)); u=m.copy(); dep=np.zeros(m.shape,int)
    for q in range(1,33): s=sh(m,q,0); dep[s&~u]=q; u|=s
    w=u&~m; k.zet(sh(u,10,6)&~u,DIEPB[4])
    for R,z in z_:
        k.zet(w&z,R[3]); k.zet(w&z&((dep+(k.xx%16-8)**2//9)>17),R[4]); k.zet(w&z&(dep<4),R[2]); k.tegel(m&z,t,R); k.zet(m&z&edge(m,3)&~sh(m,-4,0),R[0]); k.zet(z&u&edge(u,1),R[4])
    for p in TAKKEN if takken is None else takken: tak(k,p)
    return m
TAKKEN=[[(45,44.5),(41,47),(37,52)],[(45,44.5),(49,47),(52,48)],[(45,44.5),(41,43)],[(81,21.5),(78,23),(74,23.2)],[(81,21.5),(84,25)]]
def touwbrug(k,x,y,w,h):
    X0,Y0,X1,Y1=x*P,y*P,(x+w)*P,(y+h)*P; hor=w>h
    for a in range(X0,X1):
        for b in range(Y0,Y1):
            i=(a-X0 if hor else b-Y0)%8; q=b-Y0 if hor else a-X0; L=(Y1-Y0 if hor else X1-X0)
            c=PLANK[4] if i==7 else PLANK[0 if i==0 else 1 if i<5 else 2]
            if q<3 or q>=L-3: c=RIET[0] if q in(1,L-2) and i%4<2 else RIET[2] if q in(1,L-2) else HOUT[4]
            k.g.p(a,b,c)
    if hor:
        for a in range(X0,X1): [k.g.p(a,Y1+e,DIEPB[4]) for e in range(5)]
    k.dicht[y:y+h,x:x+w]=False; k.bezet[y:y+h,x:x+w]=True; k.niv[y:y+h,x:x+w]=0
GATEN=dict(roze=(26,28),oost=(77,38),west=(9,54),fout1=(28,43),fout2=(60,21))
def gat(k,x,y):
    """opening van 2x2 waar je de bosbodem ziet"""
    X,Y=x*P,y*P
    for j in range(-15,16):
        for i in range(-16,17):
            d=math.hypot(i/16,j/15)
            if d<=1: k.g.p(X+16+i,Y+16+j,KR1[4] if d>.82 or j<-7 else JUNG[1] if math.hypot((i+1)/10,(j-3)/8)<.8 else JUNG[2])
    k.bezet[y:y+2,x:x+2]=True
def stam(k,x,y):
    """top van de stam met de liaanladder: hier kom je boven"""
    o=C(48,40); c=o
    for b in range(6,38):
        q=int(18-((b-22)/16)**2*4)
        for a in range(-q,q+1): c.p(24+a,b,SCHORS[0 if a<-q*.6 else 1 if a<q*.1 else 2 if a<q*.7 else 3])
    c.outline(SCHORS[4])
    for b in range(10,38):
        q=8 if b>16 else int(math.sqrt(max(0,64-(16-b)**2*1.4)))
        for a in range(-q,q): c.p(24+a,b,ZWART if abs(a+.5)<q-1 else SCHORS[4])
    for b in range(14,38): c.p(20,b,KR1[1]); c.p(27,b,KR1[1]); (b%5==0) and c.r(20,b,27,b,KR1[2])
    k.zetob(o,x-1,y,None,(3,2),dy=0)
BRUGGEN=[(34,51,5,2),(17,54,6,2),(50,47,8,2),(68,43,5,2),(33,42,5,2),(69,22,6,2),(50,13,5,2),(32,16,7,2)]
def kruin_na(k):
    for q in BRUGGEN: touwbrug(k,*q)
    for x,y in GATEN.values(): gat(k,x,y)
    stam(k,44,43); stam(k,80,20); r=random.Random(3)
    for y in range(3,k.H-3):                                    # planten die in de kruinen groeien
        for x in range(2,k.W-3):
            if k.L[y-1:y+2,x-1:x+2].min()>=0 and not k.bezet[y-1:y+2,x-1:x+2].any() and r.random()<.075: k.zetob((orchidee(),orchidee(PAB),bush(1),orchidee(),bush(2,MAG))[(x*3+y)%5],x,y,None); k.dicht[y,x]=True; k.bezet[y,x]=True
G7['kruinen']=dict(m=(88,80),buiten='bladdiep',seed=22,bio=['kruin','kruin'],wh=[2,2],slinger=2,gras=1e9,strooi=.05,na=kruin_na,landf=kruinland,
 vlak=[(0,'v',44,47,8,7),(0,'v',28,51,7,5.4),(0,'v',11,54,8,6),(0,'v',28,42,6,4),(0,'v',62,46,8,6),(0,'v',77,40,7,6),(0,'v',78,22,7,6.4),(0,'v',61,18,9,8),(0,'v',43,13,8,6),(0,'v',26,22,10,9),(0,'v',30,68,8,5),(0,'v',66,68,9,5)],
 w=[],it=[(61,42),(43,9),(26,48),(83,26)])
# ---- Oerwouddorp (27 dec): een dorp op de boomkruinen, touwbruggen ertussen
DORPBRUG=[(29,9,2,8),(29,33,2,9),(14,24,7,2),(39,24,7,2),(9,25,2,11),(49,25,2,11),(14,45,10,2),(36,45,10,2)]
def dorp_na(k):
    for q in DORPBRUG: touwbrug(k,*q)
    r=random.Random(6)
    for y in range(3,k.H-3):
        for x in range(2,k.W-3):
            if k.L[y-1:y+2,x-1:x+2].min()>=0 and not k.bezet[y-1:y+3,x-1:x+2].any() and r.random()<.06: k.zetob((orchidee(),orchidee(PAB),bush(1),bush(2,MAG))[(x*3+y)%4],x,y,None); k.dicht[y,x]=True; k.bezet[y,x]=True
G7['oerwouddorp']=dict(m=(60,56),buiten='bladdiep',seed=26,bio=['kruin','kruin'],wh=[2,2],slinger=2,gras=1e9,strooi=.04,na=dorp_na,
 landf=lambda k,T:kruinland(k,T,((4,48,4,2.4),(55,8,5,2.6)),[(30,25,14,10.6,KR2),(10,20,8.4,7.6,KRZ),(50.5,41,8.6,8,GDK)],[]),
 vlak=[(0,'v',30,7,7,5),(0,'s',[(30,0),(30,6)],5),(0,'v',30,25,12.4,10),(0,'v',10,20,7.4,7),(0,'v',48.5,20,6.6,7),(0,'v',10,41,7.6,7.4),(0,'v',50,41,7.6,7.4),(0,'v',30,45,7,5),(0,'s',[(30,46),(30,55)],5)],
 h=[('pc_paal',21,22),('mart_hut',32,22),('w_blad',5,19),('w_blad',11,20),('w_blad',44,19),('w_blad',50,20),('hut2',4,44),('w_blad',11,43),('w_blad',44,43),('hut2',50,44)],w=[],it=[(33,6),(6,23),(54,46)])
# ---- in de game (nieuw7.py): G = gat (je valt), V = plek waar je neerkomt, D = liaan
R2=lambda x,y,d='v':[(x,y),(x+1,y)] if d=='h' else [(x,y),(x,y+1)]
UIT7=dict(
 kruinwoud=dict(zuid=(R2(30,79,'h'),'Z'),noord=(R2(60,0,'h'),'N'),liaan1=([(44,46)],'D'),liaan2=([(79,35)],'D'),**{'neer_'+n:([c],'V') for n,c in VALPLEK.items()}),
 kruinen=dict(stam1=([(44,43)],'D'),stam2=([(80,20)],'D'),**{'gat_'+n:([(x+i,y+j) for j in (0,1) for i in (0,1)],'G') for n,(x,y) in GATEN.items()}))
G7['kruinwoud']['ook']=[VALPLEK['roze'],VALPLEK['oost'],VALPLEK['west']]     # dichte plekken: alleen van boven te bereiken
G7['kruinen']['ook']=[(80,21)]
