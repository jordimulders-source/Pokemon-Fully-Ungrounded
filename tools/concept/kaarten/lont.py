"""Gym 3 (Fire, San Picante): De Lont. python3 tools/concept/kaarten/lont.py   -> docs/concept/kaarten/gyms/zalen/lont/
Je pakt een lekke zak kruit bij de oven, loopt een ronde en steekt hem bij de vuurmond aan: de vlam rent je route na.
Regels (dezelfde in src/gym_lont.c): alles wat recht naast de lont staat, vat vlam. Kom je op je eigen spoor, dan vervalt de lus ertussen. Branden alle korven van de zaal in één keer,
dan gaat de deur open; anders doven ze. Doorgebrande touwen blijven door: een brug zakt (b), of een hek springt omhoog (v). De emmer bij de oven zet de zaal terug.
Zalen: raster van 4 x n kruispunten uit lont_zoek.py; `controle()` rekent alles na op de echte cellen."""
import sys,os
from gymzaal import *
import gba
UIT=REPO+'docs/concept/kaarten/gyms/zalen/lont/'
ZALEN=[dict(rij=2,s=['o','o','o','o','o','o','o','o',('b',0)],t=[6],k=[3,2],keer=2),
       dict(rij=3,s=['o','o','o','o','o','o',('b',0),'w','o','o','o','o',('b',1),'o',('v',2),'w'],t=[3,4,5],k=[0,9],keer=3),
       dict(rij=3,s=['o','o','o','o','o',('b',1),('b',0),'o',('v',4),'o','o','o',('b',3),('v',2),'o','o'],t=[4,3,7,11,15],k=[2,0,10],keer=4)]
OX=2; W,H=19,50; CX=(0,5,9,14); OY=[38,26,14]; LY=3; FY=46; DEURX=OX+7        # bovenste gangrij per zaal, zaal van de leader, voorhal
VLOER_=hx('fff0c8','f8dcac','e8c08c','b88860','70483c'); TOP=hx('c87850','b06444','98523c','703c34','3c2028'); MUUR=hx('f8c890','e8a068','c87c4c','985438','502c2c'); KOOL=hx('fff0a0','ffb838','f06820','a83028','481820')
KRUIT=hx('807078','585060','383040','201828','201828'); AS=hx('e0c4a0','c8a888','a08070','786060','806058'); SCHROEI=hx('d0a070','b88058','986048','784838','583028'); ROET=hx('ffb050','a85038','784030','583028','402428')
MERK=[(hx('ffb0a0','f05048','c03038','802038','401828'),'driehoek'),(hx('a8f8f0','38c8c0','2090a0','206078','183048'),'rond'),(hx('d8b8ff','a878e8','7850b8','503080','281848'),'blok'),(hx('fff8a0','f8c830','c88828','885020','402818'),'ruit'),(hx('d0f8a0','80c848','489038','286038','183028'),'kruis')]
def randen(rij): return [((c,r),(c+1,r)) for r in range(rij) for c in range(3) if not(c==1 and r==rij-1)]+[((c,r),(c,r+1)) for r in range(rij-1) for c in range(4)]
def ding_cel(e,z,i):
    """cel waar het voorwerp van een rand staat, en de gangcel ernaast"""
    (a,r),(b,q)=e
    if r==q: x=OX+(2 if a==0 else 12 if a==2 else (7 if r else 8)); return (x,OY[z]+r*4-1),(x,OY[z]+r*4)
    s=(1,-1,1,-1)[a]; x=OX+CX[a]; return (x+s,OY[z]+r*4+2),(x,OY[z]+r*4+2)
# ---- texturen
_t=np.ones((32,32),int)                                         # gebakken tegels van 16 px met een dunne voeg, om en om iets anders
for _y in range(32):
    for _x in range(32):
        a,b=_x%16,_y%16; k=(_x//16+_y//16)%2; _t[_y,_x]=2 if a==15 or b==15 else 0 if (a==0 and b<5) or (b==0 and a<5) else 1
for _x,_y,_n in ((4,5,3),(10,11,2),(21,9,2),(26,3,3),(19,27,3),(28,22,2),(7,24,2),(12,19,3)): _t[_y,_x:_x+_n]=2
for _x,_y,_n in ((6,8,2),(23,12,2),(22,20,2),(9,28,2)): _t[_y,_x:_x+_n]=0
VT=_t; _q=pircatex(32,32,9,6); TT=np.array([1,1,1,1,2])[_q]; TT[0:32,0:32]=np.where(_q==4,2,1); TT[(np.roll(_q,1,0)==4)&(_q!=4)]=0
def muurtex(h):
    """lemen stenen, bovenrand licht, plint donker"""
    t=np.ones((h,32),int)
    for y in range(h):
        for x in range(32):
            r=y//6; u=(x+r%2*8)%16; t[y,x]=2 if y%6==5 or u==15 else 0 if y%6==0 and (x//16*3+r*5+u//16)%3==0 and 2<u<12 else 1
    t[0:2]=0; t[h-4:h-3]=3; t[h-3:]=2; t[h-1]=3; return t
M16,M32=muurtex(16),muurtex(32)
def merk(c,x,y,p,groot=1):
    """herkenningsplaatje: kleur én vorm; zelfde op het touw als op wat eraan vastzit"""
    R,v=MERK[p]; n=7
    for j in range(-2,n+2):
        for i in range(-2,n+2):
            if not((i in(-2,n+1)) and (j in(-2,n+1))): c.p(x+i,y+j,R[4])
    c.r(x-1,y-1,x+n,y+n,R[1]); c.r(x-1,y+n,x+n,y+n,R[2]); c.r(x-1,y-1,x+n,y-1,R[0])
    for j in range(7):
        for i in range(7):
            a,b=abs(i-3),abs(j-3); q=dict(driehoek=a<=(j+1)/2 and j<6,rond=math.hypot(a,b)<3.2,blok=a<3 and b<3,ruit=a+b<=3,kruis=(a<1.5 or b<1.5) and max(a,b)<=3)[v]
            if q: c.p(x+i,y+j,WIT)
# ---- voorwerpen
def korf():
    """vuurkorf op drie poten; de vlam zelf is een sprite"""
    c=C(16,24); J=NACHTIJZER
    for x,d in ((3,-1),(12,1)): lijntje(c,x,14,x+d,22,J[4],2); lijntje(c,x,14,x+d,21,J[1])
    c.r(7,16,8,23,J[4]); c.r(7,16,7,22,J[2])
    for j,(a,b) in enumerate(((1,14),(0,15),(0,15),(0,15),(1,14),(1,14),(2,13),(3,12),(5,10))):
        c.r(a,8+j,b,8+j,J[4]); a+1<=b-1 and c.r(a+1,8+j,b-1,8+j,J[1] if j<4 else J[2]); c.p(a+2,8+j,J[0]); c.p(a+3,8+j,J[0]) if j<6 else None
    for x in range(2,14): c.p(x,9,KOOL[4]); c.p(x,8,KRUIT[2] if x%3 else KRUIT[0]); x%4==1 and c.p(x,9,KOOL[3])
    c.r(3,7,6,7,KRUIT[2]); c.r(8,7,12,7,KRUIT[2]); c.r(5,6,9,6,KRUIT[1]); c.r(1,11,14,11,GOUD[2]); c.r(2,11,6,11,GOUD[1]); return c
NACHTIJZER=hx('c0a8b0','887080','605060','443848','281c28')
def touwpaal(p,om):
    """paal waar het touw aan vastzit; om: doorgebrand"""
    c=C(16,30); H_=HOUT; T_=hx('fff0b8','e8c070','b88040','805030','402028')
    c.r(4,2,11,29,H_[4]); c.r(5,3,10,28,H_[1]); c.r(5,3,6,28,H_[0]); c.r(9,3,10,28,H_[2]); c.r(2,26,13,29,H_[4]); c.r(3,27,12,28,H_[2]); c.r(3,27,12,27,H_[1])
    if not om:                                                  # wikkels schuin touw, het eind loopt strak omhoog
        for j in range(3):
            y=15+j*4; c.r(1,y,14,y+4,T_[4])
            for y_ in range(y+1,y+4):
                for x in range(2,14): c.p(x,y_,T_[3] if (x+y_)%4==0 else T_[0] if (x+y_)%4==1 and y_==y+1 else T_[2] if y_==y+3 else T_[1])
        c.r(12,0,15,15,T_[4])
        for y in range(0,16): c.p(13,y,T_[1] if y%4 else T_[3]); c.p(14,y,T_[2] if (y+1)%4 else T_[3])
    else:
        c.r(4,14,11,26,ROET[3]); c.r(5,15,10,25,ROET[2]); c.r(5,17,6,23,ROET[1])
        for x0,y0 in ((0,25),(11,24)): c.r(x0,y0,x0+4,y0+4,T_[4]); c.r(x0+1,y0+1,x0+3,y0+3,T_[2]); c.r(x0+1,y0+1,x0+2,y0+1,T_[1]); c.p(x0+1,y0,KOOL[1]); c.p(x0+2,y0,KOOL[2])
    merk(c,5,4,p); return c
def plaat(p):
    """hetzelfde plaatje in een stenen lijst, naast de brug of het hek"""
    c=C(15,15); c.r(0,0,14,14,STEEN[4]); c.r(1,1,13,13,STEEN[1]); c.r(1,1,13,1,STEEN[0]); c.r(1,13,13,13,STEEN[2]); merk(c,4,4,p); return c
def dek(w,h,staand):
    """brugdek plat op de grond: planken dwars op de looprichting"""
    c=C(w,h); T_=hx('fff0b8','f0d080','c89850','906038','482c28'); H_=HOUT; c.r(0,0,w-1,h-1,H_[4])
    if staand:
        for y in range(0,h,5): c.r(2,y,w-3,y+3,H_[1]); c.r(2,y,w-3,y,H_[0]); c.r(2,y+3,w-3,y+3,H_[2]); c.p(4,y+1,H_[3]); c.p(w-5,y+1,H_[3])
        for x in (0,w-2): c.r(x,0,x+1,h-1,T_[4]); c.r(x+(x>0),0,x+(x>0),h-1,T_[1])
    else:
        for x in range(0,w,5): c.r(x,2,x+3,h-4,H_[1]); c.r(x,2,x,h-4,H_[0]); c.r(x+3,2,x+3,h-4,H_[2]); c.p(x+1,4,H_[3]); c.p(x+1,h-6,H_[3])
        for y in (0,h-3): c.r(0,y,w-1,y+1,T_[4]); c.r(0,y,w-1,y,T_[1])
    return c
def brug_op(staand):
    """opgehesen ophaalbrug: het dek staat rechtop aan twee touwen"""
    T_=hx('fff0b8','f0d080','c89850','906038','482c28'); H_=HOUT
    if staand:
        c=C(16,22); c.r(0,2,15,21,H_[4])
        for y in range(3,20,4): c.r(1,y,14,y+2,H_[1]); c.r(1,y,14,y,H_[0]); c.r(1,y+2,14,y+2,H_[2])
        for x in (2,12): c.r(x,0,x+1,20,T_[4]); c.r(x,0,x,20,T_[1])
        c.r(0,20,15,21,NACHTIJZER[4]); return c
    c=C(34,34); c.r(0,3,7,31,H_[4])
    for y in range(4,30,4): c.r(1,y,6,y+2,H_[1]); c.r(1,y,2,y+2,H_[0]); c.r(1,y+2,6,y+2,H_[2])
    lijntje(c,6,5,32,24,T_[4],2); lijntje(c,6,5,32,24,T_[1]); c.r(30,22,33,31,H_[4]); c.r(31,23,32,30,H_[1]); return c
def hek(op):
    """ijzeren stangen: gespannen onder de vloer (alleen de punten in een sleuf) of omhooggesprongen"""
    J=NACHTIJZER
    if not op:
        c=C(16,16); c.r(0,5,15,11,J[4]); c.r(0,6,15,10,J[3]); c.r(0,11,15,11,J[2]); c.r(0,5,15,5,J[2])
        for x in range(2,16,4): c.r(x-1,7,x+1,9,J[4]); c.r(x,7,x,8,J[0]); c.p(x+1,8,J[1])
        return c
    c=C(16,30)
    for y in (9,20): c.r(0,y,15,y+3,J[4]); c.r(0,y+1,15,y+2,J[1]); c.r(0,y+1,15,y+1,J[0])
    for x in range(2,16,4):
        c.r(x-1,4,x+1,29,J[4]); c.r(x,3,x,28,J[1]); c.p(x,2,J[4]); c.r(x,4,x,8,J[0]); c.p(x,3,J[0]); c.r(x-1,3,x-1,4,J[4]); c.r(x+1,3,x+1,4,J[4])
    return c
def oven_(R,h,nek=.42,mond=0,raam=True,zw=None):
    """lemen stookoven, dezelfde als op het dak van de gym"""
    w=2*R+4; T=Toneel(w,int(h+R*1.2)+4,int(h)+6); X=w/2; Y=T.H-R*.55-1; r=lambda z:R*(nek+(1-nek)*np.clip(1-(z/h-.14)/.72,0,1)**1.2)+np.where(z>h-5,2.2,0)
    gat=draai(X,Y,lambda z:R*nek-2+0*z,h-8,h+9)
    def stof(q):
        u=np.arctan2(q.x-X,np.maximum(.1,(q.y-Y)/.55)); s=I(q.z)//6; d=np.where((I(q.z)%6==0)|(I(u*R*.9+s%2*5+60)%10==0),.8,0)*(q.z<h-6); k=np.zeros(len(u),int)
        if mond:
            a=abs(q.x-X)*(q.y>Y); top=mond*1.9-np.maximum(0,a-mond*.55)*1.3; g=(q.y>Y)&(a<mond)&(q.z<top)&(q.z>1); b=(q.y>Y)&(a<mond+2.6)&(q.z<top+3)&~g; d=np.where(g,np.where(q.z<2,-.3,np.where(q.z<4,1.2,np.where(q.z<6,2.2,6))),np.where(b,-1.2+np.where((I(q.z)%5==0),1.6,0),d)); k[g]=1
        elif raam: a=abs(q.x-X); v=q.z-h*.22; hr=R*.66-np.maximum(0,a-R*.08)*1.4; g=(q.y>Y)&(a<R*.24)&(v>0)&(v<hr); b=(q.y>Y)&(a<R*.24+1.8)&(v>-1.6)&(v<hr+1.8)&~g; d=np.where(g,np.where(v<hr*.3,-.4,np.where(v<hr*.62,1.0,2.2)),np.where(b,1.3,d)); k[g]=1
        return d,[ADO,GLOED],k
    T.zet(min_(draai(X,Y,r,0,h),gat),stof,ADO); T.zet(draai(X,Y,lambda z:R*nek-1.5+0*z,h-11,h-4),lambda q:(np.where(np.hypot(q.x-X,(q.y-Y-1)*1.8)<R*nek*.55,.2,1.2),[GLOED],np.zeros(len(q.x),int)),GLOED,schaduw=False)
    c=T.teken(); c.outline(ADO[4]); yy=np.flatnonzero(c.a[...,3].any(1)); u=C(w,yy[-1]-yy[0]+1); u.a[:]=c.a[yy[0]:yy[-1]+1]; return u
def kruitvat():
    """rood vat met zwart kruit, deksel eraf; een vonkteken op de buik"""
    c=C(18,24); T=Toneel(18,26,24); T.zet(cil(9,19,7.4,4.2,0,14),lambda q:(np.where((I(q.z)==3)|(I(q.z)==11),-.4,np.where(I(q.x)%4==0,.5,0)),[ROOD,GOUD],((I(q.z)==3)|(I(q.z)==11)).astype(int)),ROOD); T.zet(cil(9,19,5.8,3,13.5,15),None,KRUIT); o=T.teken(); o.outline(ROOD[4]); c.at(o,0,-1)
    for x,y in ((6,7),(10,6),(8,8),(12,7)): c.p(x,y,KRUIT[0])
    for x,y in ((9,11),(8,12),(9,12),(8,13),(9,13),(10,13),(7,14),(8,14),(9,14),(10,14),(7,15),(8,15),(9,15),(10,15),(8,16),(9,16)): c.p(x,y,WIT if y>13 and x in(8,9) else GOUD[1])
    return c
def emmer():
    """emmer water met een nieuw stuk touw eraan"""
    c=C(16,18); J=STEEN; T_=hx('fff0b8','f0d080','c89850','906038','482c28')
    for i in range(12): x=2+i; y=round(1+((i-5.5)/6)**2*5); c.p(x,y,J[4])
    for j in range(11): k=2+j//4; c.r(k-1,6+j,16-k,6+j,J[4]); c.r(k,6+j,15-k,6+j,J[1]); c.p(k,6+j,J[0]); c.p(k+1,6+j,J[0]); c.p(15-k,6+j,J[2]); c.p(14-k,6+j,J[2])
    c.r(3,5,12,5,J[4]); c.r(3,6,12,7,hx('78d0f8')[0]); c.r(5,6,8,6,WIT); c.r(3,17,12,17,J[4])
    for y in (11,13): c.r(3,y,12,y+1,T_[1]); c.r(3,y+1,12,y+1,T_[3])
    return c
def deur_dicht():
    """ijzeren ovendeur met een vlam erop"""
    c=C(16,32); J=NACHTIJZER; c.r(0,0,15,31,J[4]); c.r(1,1,14,30,J[1]); c.r(1,1,2,30,J[0]); c.r(13,1,14,30,J[2])
    for y in (4,24): c.r(0,y,15,y+2,GOUD[4]); c.r(1,y,14,y+1,GOUD[1])
    for x in (2,13): c.p(x,8,J[4]); c.p(x,21,J[4]); c.p(x,14,J[4])
    for y in range(16):
        for x in range(16):
            v=t_vlam(x-7.5,y-7.5)
            if v and 1<x<14: c.p(x,y+8,v)
    return c
def pot(R,v=0):
    T=Toneel(16,26,26); r=(lambda z:2.6+4*np.sin(np.clip((z+2)/15,0,1)*3.14)+np.where(z>13.5,1.4,0)) if v==0 else (lambda z:3+3.6*np.sqrt(np.clip(1-((z-5)/6)**2,0,1))+np.where(z>10,.8,0)); h=16 if v==0 else 12
    T.zet(min_(draai(8,20,r,0,h),draai(8,20,lambda z:2.2+0*z,h-3,h+3)),lambda q:(np.where((I(q.z)==6)|(I(q.z)==9),-1.2,np.where((I(q.z)>6)&(I(q.z)<9)&(I(q.x+q.z)%4<2),1.4,0)),[R],np.zeros(len(q.x),int)),R); c=T.teken(); c.outline(R[4]); return c
def chilirek():
    """rek met strengen drogende pepers"""
    c=C(32,28); H_=HOUT
    for x in (1,28): c.r(x,2,x+2,27,H_[4]); c.r(x+1,3,x+1,26,H_[1])
    c.r(0,2,31,5,H_[4]); c.r(1,3,30,4,H_[1]); c.r(1,3,30,3,H_[0])
    for i,x in enumerate((5,10,15,20,25)):
        n=(16,19,17,20,15)[i]; c.r(x+1,5,x+1,8,H_[3])
        for y in range(7,7+n): w=2 if y<5+n else 1; c.r(x+1-w,y,x+1+w,y,ROOD[4])
        for y in range(8,6+n): 
            for d in (-1,0,1): c.p(x+1+d,y,ROOD[(y+d*2+i)%3+(d>0)] if (y+d)%4 else (GRAS[3] if y<10 else ROOD[3]))
    return c
def zakje():
    c=C(16,16); K_=hx('fff0c8','e8cc98','c8a070','987050','503830')
    for j,(a,b) in enumerate(((6,9),(5,10),(6,9),(4,11),(3,12),(2,13),(1,14),(1,14),(1,14),(1,14),(1,14),(2,13))): c.r(a-1,3+j,b+1,3+j,K_[4]); c.r(a,3+j,b,3+j,K_[1]); c.p(a,3+j,K_[0]); c.p(a+1,3+j,K_[0]); c.r(b-1,3+j,b,3+j,K_[2])
    c.r(2,15,13,15,K_[4]); c.r(5,5,10,5,ROOD[2])
    for x,y in ((6,9),(7,8),(8,9),(9,10),(7,10),(6,11)): c.p(x,y,ROOD[1])
    return c
def houtstapel():
    c=C(32,20)
    for r,(n,x0) in enumerate(((4,0),(3,4),(2,8))):
        for i in range(n):
            x,y=x0+i*8,13-r*6
            for j in range(7):
                for k in range(8):
                    d=math.hypot(k-3.5,j-3)
                    if d<4: c.p(x+k,y+j,HOUT[4] if d>3.1 else HOUT[0] if d>2 else HOUT[1] if d>1 else HOUT[2])
    return c
def cactus_():
    c=C(16,24); G_=hx('d0f090','98c860','609848','386840','1c3830')
    def tak(x,y0,y1,w):
        c.r(x-1,y0,x+w,y1,G_[4]); c.r(x,y0-1,x+w-1,y1,G_[4]); c.r(x,y0,x+w-1,y1,G_[1]); c.r(x,y0,x,y1,G_[0]); c.r(x+w-1,y0,x+w-1,y1,G_[2])
        for y in range(y0+2,y1,3): c.p(x+w//2,y,G_[3])
    tak(2,8,13,3); c.r(3,13,7,15,G_[4]); c.r(4,13,7,14,G_[2]); tak(12,5,10,3); c.r(9,10,13,12,G_[4]); c.r(9,10,13,11,G_[2]); tak(6,3,18,4); c.r(6,1,9,2,MAGR[1]); c.p(7,0,MAGR[0]); c.p(6,2,MAGR[2])
    c.r(3,17,12,23,TEJA[4]); c.r(4,18,11,22,TEJA[1]); c.r(4,18,5,22,TEJA[0]); c.r(3,17,12,18,TEJA[2]); return c
def slinger_(n,seed=0):
    """papel picado: slinger van geknipte vlaggetjes"""
    K_=[MAGR,TURK,GOUD,ROOD,GRAS]; c=C(n*16,16)
    for x in range(n*16): y=round(1+2.4*math.sin((x%32)/32*math.pi)); c.p(x,y,HOUT[4])
    for i in range(n*2):
        x=i*8+1; y=round(2+2.4*math.sin(((x+3)%32)/32*math.pi)); R=K_[(i+seed)%5]; c.r(x,y,x+5,y+8,R[4]); c.r(x,y,x+5,y+7,R[1]); c.r(x,y,x+5,y,R[0]); c.p(x+2,y+3,R[4]); c.p(x+3,y+3,R[4]); c.p(x+1,y+5,R[3]); c.p(x+4,y+5,R[3]); c.p(x+1,y+8,R[1]); c.p(x+4,y+8,R[1]); c.p(x+2,y+8,(0,0,0)); c.a[y+8,x+2:x+4]=0
    return c
def nis():
    """rond raam met gloed"""
    c=C(16,18)
    for y in range(18):
        for x in range(16):
            d=math.hypot(x-7.5,max(0,7.5-y)) if y<8 else abs(x-7.5)
            if d<8 and y<17: c.p(x,y,MUUR[4] if d>6.8 or y>15 else GLOED[2] if d>5.4 else GLOED[1] if y<9 else GLOED[0])
    c.r(7,1,8,16,MUUR[4]); c.r(1,9,14,10,MUUR[4]); return c
def lamp():
    c=C(12,20); J=NACHTIJZER; c.r(5,0,6,4,J[4]); c.r(2,4,9,6,J[4]); c.r(3,5,8,5,J[1]); c.r(1,7,10,16,J[4]); c.r(2,7,9,15,GLOED[2]); c.r(3,8,8,15,GLOED[1]); c.r(4,10,7,15,GLOED[0]); c.r(5,7,6,15,J[3]); c.r(2,16,9,18,J[4]); c.r(3,17,8,17,J[1]); return c
def streng():
    """streng pepers aan de muur"""
    c=C(10,24); c.r(4,0,5,4,HOUT[3])
    for y in range(3,23):
        w=3 if 5<y<18 else 2 if y<21 else 1; c.r(4-w,y,5+w,y,ROOD[4])
        for x in range(5-w,5+w): c.p(x,y,ROOD[1] if (x*2+y)%5<2 else ROOD[2] if (x+y)%4 else ROOD[0])
    c.r(3,3,6,4,GRAS[3]); c.r(2,5,3,5,GRAS[2]); c.p(7,5,GRAS[2]); return c
def zuil():
    c=C(16,34); c.r(2,14,13,32,STEEN[4]); c.r(3,15,12,31,STEEN[1]); c.r(3,15,4,31,STEEN[0]); c.r(10,15,12,31,STEEN[2]); c.r(1,12,14,17,STEEN[4]); c.r(2,13,13,16,STEEN[0]); c.r(1,29,14,33,STEEN[4]); c.r(2,30,13,32,STEEN[1]); c.r(3,22,12,24,GLOED[2]); c.r(3,22,12,22,GLOED[1]); kogel(c,8,12,6); return c
def lift():
    """goederenlift voor aardewerk: van de zaal van de leader naar de voordeur"""
    c=C(16,38); H_=HOUT; J=NACHTIJZER; c.r(0,2,15,6,H_[4]); c.r(1,3,14,5,H_[1]); c.r(1,3,14,3,H_[0]); c.r(5,0,10,6,J[4]); c.r(6,1,9,5,J[1]); c.p(7,3,J[4])
    for x in (0,13): c.r(x,6,x+2,36,H_[4]); c.r(x+1,6,x+1,35,H_[1])
    c.r(3,7,12,33,TOP[4]); c.r(5,6,5,18,J[1]); c.r(10,6,10,18,J[1]); c.r(3,18,12,20,H_[4]); c.r(4,19,11,19,H_[1]); c.r(3,30,12,34,H_[4]); c.r(4,31,11,33,H_[1]); c.r(4,31,11,31,H_[0])
    for x,R in ((4,TURK),(8,ROOD)): c.r(x,24,x+3,30,R[4]); c.r(x+1,25,x+3,29,R[1]); c.r(x+1,25,x+1,29,R[0]); c.r(x+1,23,x+2,24,R[2])
    return c
# ---- kruit: 3 soorten x 16 verbindingen (bit 0 noord, 1 zuid, 2 west, 3 oost), vier kwarten van 8x8
def kruit(soort,m):
    c=C(16,16); R=(KRUIT,AS,SCHROEI)[soort]; ruis=np.random.RandomState(7).rand(16,16); br=(2.6,2.4,3.1)[soort]
    def in_(x,y,e=0.):
        a,b=x-7.5,y-7.5; w=br+e
        return max(abs(a),abs(b))<w or abs(a)<w and (b<0 and m&1 or b>0 and m&2) or abs(b)<w and (a<0 and m&4 or a>0 and m&8)
    for y in range(16):
        for x in range(16):
            n=ruis[y,x]; d=in_(x,y); rand=d and not in_(x,y,-1)
            if soort==0:                                         # hoopje korrels: dichte kern, losse korrels ernaast
                if d and not(rand and n<.22): c.p(x,y,R[2] if rand else R[0] if n<.12 else R[1] if n<.34 else R[3])
                elif in_(x,y,1.3) and n>.86: c.p(x,y,R[1])
            elif soort==1:                                       # vertrapt: alleen nog losse korrels
                if in_(x,y,1.2) and n<.3: c.p(x,y,R[2] if n<.2 else R[3])
            elif d and not(rand and n<.45): c.p(x,y,R[1] if rand else R[0] if n<.2 else R[2] if n>.72 else R[1])
    return c
# ---- de zaal
MENSEN=[]
def teken():
    K=Zaal(W,H,2,'lont'); vl=np.zeros((H,W),bool); D=dict(zalen=[]); niche=[]; pits=[]; HK=[(18 if False else 0)]
    streek=np.zeros((H,W),bool); streek[0:FY-3]=True; streek[FY-3:FY+3,3:16]=True; mat=(DEURX,FY+2)
    vl[LY:LY+8,OX:OX+15]=True; vl[FY:FY+2,OX+3:OX+12]=True; vl[FY+2,DEURX]=True
    gang=np.zeros((H,W),bool); g=0; groepen=[]
    for z,q in enumerate(ZALEN):
        o=OY[z]; r=randen(q['rij']); y1=o+4*(q['rij']-1); info=dict(rij=q['rij'],o=o,y1=y1,korven=[],touwen=[],S=(OX+6,y1),E=(OX+7,y1),vat=(OX+6,y1-1),mond=(OX+7,y1-1),emmer=(OX+8,y1-1),deur=(DEURX,o-1)); gi={}
        for t in range(len(q['t'])): gi[t]=g; g+=1
        for i,((a,b),(c,d)) in enumerate(r):
            s=q['s'][i]
            if s=='w': continue
            cs=[(OX+x,o+4*b) for x in range(CX[a],CX[c]+1)] if b==d else [(OX+CX[a],o+y) for y in range(4*b,4*d+1)]
            for x,y in cs: gang[y,x]=True
        for x in range(5,10): gang[y1,OX+x]=True
        for soort,l in (('korf',q['k']),('touw',q['t'])):
            for n,i in enumerate(l):
                c,p=ding_cel(r[i],z,i); wand=c[1]==o-1; (None if wand else niche.append(c)); (info['korven'] if soort=='korf' else info['touwen']).append(dict(cel=c,naast=p,wand=wand,**({} if soort=='korf' else dict(g=gi[n],n=n))))
        info['doelen']=[]
        for i,s in enumerate(q['s']):
            if s in('o','w'): continue
            (a,b),(c,d)=r[i]; n=s[1]
            if b==d: x=OX+CX[a]+2; cel=[(x,o+4*b),(x+1,o+4*b)]; info['doelen'].append(dict(s='bh',n=n,g=gi[n],cel=cel,plaat=(x+2,o+4*b-1)))
            else: x=OX+CX[a]; cel=[(x,o+4*b+k) for k in ((1,2,3) if s[0]=='b' else (2,))]; info['doelen'].append(dict(s=s[0]+('v' if s[0]=='b' else ''),n=n,g=gi[n],cel=cel,plaat=(x+(1,-1,1,-1)[a],o+4*b+2)))
        info['dg']=None; D['zalen'].append(info)
    for z,info in enumerate(D['zalen']):
        info['dg']=g; g+=1; x,y=info['deur']; vl[y-2:y+1,x]=True
    x=DEURX; vl[FY-3:FY,x]=True; vl|=gang
    for x,y in niche: vl[y,x]=True
    ALK=[(OX+11,OY[0]+3),(OX+10,OY[1]+3),(OX+4,OY[2]+3)]             # alkoven voor mensen
    ALK=[a for a in ALK if not vl[a[1],a[0]]]; D['alk']=ALK
    for x,y in ALK: vl[y,x]=True
    m=np.kron(vl,np.ones((P,P),bool)); st=np.kron(streek,np.ones((P,P),bool)); mu=st&~m; fr=np.zeros_like(mu); hoog=np.zeros((H*P,W*P),int)
    for y in range(H-1):
        for x in range(W):
            if streek[y,x] and not vl[y,x] and vl[y+1,x]:
                h=32 if y in (LY-1,FY-1,*(o-1 for o in OY)) and not vl[y-1,x] else 16; Y=(y+1)*P; fr[Y-h:Y,x*P:x*P+P]=mu[Y-h:Y,x*P:x*P+P]
                for j in range(h): hoog[Y-h+j,x*P:x*P+P]=(j if h==16 else 100+j)
    for k in range(2):
        c=K.g[k]; K.dicht[k]=~vl; K.tex(k,m,VT,VLOER_); top=mu&~fr; K.tex(k,top,TT,TOP); a=c.a
        for v,t in ((0,M16),(100,M32)): q=fr&(hoog>=v)&(hoog<v+100); a[q,:3]=np.array(MUUR,np.uint8)[t[hoog[q]-v,K.xx[q]%32]]; a[q,3]=255
        for dy in range(1,5):                                    # schaduw onder de wand
            q=np.roll(fr,dy,0)&m
            for i_ in (0,1): w_=q&(a[...,:3]==np.array(VLOER_[i_],np.uint8)).all(-1); a[w_,:3]=VLOER_[2]
        e=top&~(np.roll(top|fr,1,0)&np.roll(top|fr,1,1)&np.roll(top|fr,-1,1)&np.roll(top,-1,0)); a[e,:3]=TOP[4]
        li=top&~e&np.roll(e,1,0)&np.roll(m,2,0); a[li,:3]=TOP[0]; zij=fr&~(np.roll(fr,1,1)&np.roll(fr,-1,1)); a[zij,:3]=MUUR[4]
    for x,y in niche+ALK:                                         # vloer van een nis: donkerder, dan zie je dat je er niet langs loopt
        for k in range(2): X,Y=x*P,y*P; w_=np.zeros(m.shape,bool); w_[Y:Y+16,X:X+16]=True; K.tex(k,w_,VT,VLOER_[1:]+VLOER_[-1:]); K.dicht[k][y,x]=True; X_=X-1 if gang[y,x-1] else None
    # ---- per zaal: oven, vat, emmer, deur, korven, touwen, bruggen, hekken
    ov=oven_(23,33,.44,mond=8,raam=False); vt=kruitvat(); em=emmer(); kf=korf()
    for z,info in enumerate(D['zalen']):
        o,y1=info['o'],info['y1']
        for k in range(2):
            c=K.g[k]; X,Y=(OX+6)*P,(y1-1)*P; w_=np.zeros(m.shape,bool); w_[Y-32:Y+16,X:X+48]=True; K.tex(k,w_,VT,VLOER_[2:]+VLOER_[-1:]*2); c.r(X,Y-32,X+47,Y-31,TOP[4]); c.r(X,Y-32,X,Y+15,TOP[4]); c.r(X+47,Y-32,X+47,Y+15,TOP[4]); c.r(X,Y+15,X+47,Y+15,VLOER_[3]); K.ding(k,ov,OX+7,y1-1,0,-2)
            K.ding(k,vt,*info['vat'],-1,1); K.ding(k,em,*info['emmer'],1,1)
            for q in info['korven']: K.ding(k,kf,*q['cel'],0,-1)
            for q in info['touwen']: K.ding(k,touwpaal(q['n'],k),*q['cel'],0,-1); K.eigenaar[q['cel'][1]-1:q['cel'][1]+1,q['cel'][0]]=q['g']
            x,y=info['deur']
            for j in range(3): w_=np.zeros(m.shape,bool); w_[(y-j)*P:(y-j+1)*P,x*P:x*P+P]=True; K.tex(k,w_,VT,VLOER_[1:]+VLOER_[-1:])
            c.r(x*P,(y-2)*P,x*P,y*P+15,TOP[4]); c.r(x*P+15,(y-2)*P,x*P+15,y*P+15,TOP[4])
            if k==0: K.ding(k,deur_dicht(),x,y); K.dicht[0][y-1:y+1,x]=True
            K.eigenaar[y-1:y+1,x]=info['dg']
            for d in info['doelen']:
                (px,py)=d['plaat']; pl=plaat(d['n']); K.g[k].at(pl,px*P+1,py*P+(0 if d['s']=='bh' else 1)); xs=[q[0] for q in d['cel']]; ys=[q[1] for q in d['cel']]
                for q in d['cel']: K.eigenaar[q[1],q[0]]=d['g']
                X,Y=min(xs)*P,min(ys)*P
                if d['s']=='v': 
                    K.eigenaar[Y//P-1,X//P]=d['g']
                    if k: K.ding(k,hek(1),X//P,Y//P,0,-2); K.dicht[1][Y//P,X//P]=True; c.r(X,Y+5,X+15,Y+11,NACHTIJZER[4])
                    else: c.at(hek(0),X,Y)
                    continue
                if d['s']=='bv': Yp=Y+16; hp=32; wp=16
                else: Yp=Y; hp=16; wp=32
                kuil(c,X,Yp,wp,hp,d['s']=='bh')
                if d['s']=='bv':
                    if k: c.at(dek(16,36,True),X,Y+12)
                    else: K.ding(k,brug_op(True),X//P,Y//P); K.dicht[0][Y//P:Y//P+3,X//P]=True
                else:
                    if k: c.at(dek(36,16,False),X-2,Y)
                    else: K.ding(k,brug_op(False),X//P,Y//P,8,-2); K.dicht[0][Y//P,X//P:X//P+2]=True; K.eigenaar[Y//P-2:Y//P+1,X//P-1:X//P+3]=np.where(K.eigenaar[Y//P-2:Y//P+1,X//P-1:X//P+3]<0,d['g'],K.eigenaar[Y//P-2:Y//P+1,X//P-1:X//P+3])
        for c_ in (info['vat'],info['mond'],info['emmer']): K.dicht[:,c_[1],c_[0]]=True
    # ---- zaal van de leader
    cx=DEURX; y0=LY
    for k in range(2):
        c=K.g[k]
        for x0 in (OX,OX+11): kuil(c,x0*P,(y0+0)*P,64,40,True,True); K.dicht[k][y0:y0+3,x0:x0+4]=True
        X,Y=cx*P,(y0+5)*P; c.r(X-4,Y,X+19,Y+47,ROOD[4]); c.r(X-3,Y,X+18,Y+47,ROOD[2]); c.r(X-1,Y,X+16,Y+47,ROOD[1])
        for q in range(0,48,8):
            for d in range(4): c.r(X+7-d,Y+q+d,X+8+d,Y+q+d,GOUD[1]); c.r(X+4+d,Y+q+d+4,X+11-d,Y+q+d+4,GOUD[2])
        X,Y=(cx-2)*P,(y0+3)*P; c.r(X-4,Y,X+83,Y+39,STEEN[4]); c.r(X-3,Y+1,X+82,Y+32,STEEN[1]); c.r(X-3,Y+1,X+82,Y+2,STEEN[0]); c.r(X-3,Y+33,X+82,Y+38,STEEN[2]); c.r(X-3,Y+33,X+82,Y+33,STEEN[0])
        c.r(X+2,Y+5,X+77,Y+29,ROOD[4]); c.r(X+3,Y+6,X+76,Y+28,GLOED[3]); weave(c,X+4,Y+7,72,ROOD); weave(c,X+4,Y+24,72,ROOD); gymschild(c,X+40,Y+17,GLOED,t_vlam,9)
        K.ding(k,oven_(36,66,.36,mond=9,raam=False),cx,y0+2,0,4); K.dicht[k][y0:y0+3,cx-2:cx+3]=True
        for x in (cx-3,cx+3): K.ding(k,zuil(),x,y0+3); K.dicht[k][y0+3,x]=True
        for x in (cx-5,cx+5): K.ding(k,kf,x,y0+4,0,-2); K.dicht[k][y0+4,x]=True
        K.ding(k,lift(),OX+13,y0+6); K.dicht[k][y0+6,OX+13]=True
        for x,o_ in ((OX,cactus_()),(OX+14,cactus_()),(OX+1,pot(TURK)),(OX+14,None)): 
            if o_: K.ding(k,o_,x,y0+7); K.dicht[k][y0+7,x]=True
        X,Y=mat[0]*P,mat[1]*P; c.r(X,Y,X+15,Y+15,ROOD[4]); c.r(X+1,Y+1,X+14,Y+14,ROOD[1]); weave(c,X,Y+4,16,ROOD)
        for x in (DEURX-1,DEURX+1): K.ding(k,zuil(),x,FY-1); 
        K.ding(k,lift(),OX+10,FY); K.dicht[k][FY,OX+10]=True
        for x,o_ in ((OX+3,cactus_()),(OX+11,cactus_()),(OX+4,pot(TURK))): K.ding(k,o_,x,FY); K.dicht[k][FY,x]=True
    D.update(mat=mat,leader=(cx,y0+4),lift_in=(OX+10,FY),lift_uit=(OX+13,y0+6),leiderkorven=[(cx-5,y0+4),(cx+5,y0+4)],leidermond=(cx,y0+2)); K.gedrag[mat[1],mat[0]]=MBN['MB_SOUTH_ARROW_WARP']; K.gang=gang; K.vl=vl; K.top=top
    return K,D
def kuil(c,X,Y,w,h,rand,groot=False):
    """gat met gloeiende kolen"""
    r=random.Random(X*3+Y); c.r(X,Y,X+w-1,Y+h-1,KOOL[4]); c.r(X,Y,X+w-1,Y+4,TOP[2]); c.r(X,Y,X+w-1,Y,TOP[4]); c.r(X,Y+5,X+w-1,Y+6,TOP[3])
    for y in range(Y+7,Y+h):
        for x in range(X,X+w):
            q=pircat_(x,y); c.p(x,y,KOOL[q])
    if not groot: c.r(X,Y+h-1,X+w-1,Y+h-1,TOP[4]); c.r(X,Y+h-2,X+w-1,Y+h-2,TOP[0])     # voorrand: het gat houdt daar op
    if not groot and w==16: c.r(X,Y,X,Y+h-1,TOP[4]); c.r(X+w-1,Y,X+w-1,Y+h-1,TOP[4])
    if rand and w>16: c.r(X,Y,X+1,Y+h-1,TOP[4]); c.r(X+w-2,Y,X+w-1,Y+h-1,TOP[4])
    if groot: c.r(X,Y+h-2,X+w-1,Y+h-1,TOP[4]); c.r(X-2 if X%P==0 and X>2*P else X,Y+h,X+w-1,Y+h+2,STEEN[1]); c.r(X,Y+h+3,X+w-1,Y+h+3,STEEN[3])
_k=pircatex(32,32,22,5)
def pircat_(x,y): v=_k[y%32,x%32]; return (1,2,3,3,4)[v] if (x//5+y//7)%3 else (2,2,3,3,4)[v]
def aankleden(K,D):
    """blokken en wanden vol zetten; niets op de gangen"""
    r=random.Random(5); vrij=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W): vrij[y,x]=not K.vl[y,x] and (K.g[0].a[y*P+8,x*P+8,:3]==np.array(TOP[:3],np.uint8)).all(-1).any()
    zet=lambda o,x,y,dx=0,dy=0:[K.ding(k,o,x,y,dx,dy) for k in range(2)]
    pl={d['plaat'] for q in D['zalen'] for d in q['doelen']}; bez=set(pl)
    klein=[lambda:pot(TURK),lambda:pot(TEJA,1),lambda:zakje(),lambda:cactus_(),lambda:pot(BLW),lambda:pot(ROOD,1),lambda:zakje()]; i=0
    for z,q in enumerate(D['zalen']):
        for b in range(q['rij']-1):
            for x0,x1 in ((1,4),(10,13)):
                y=q['o']+4*b+2; cel=[OX+x for x in range(x0,x1+1) if vrij[y,OX+x] and (OX+x,y) not in bez]
                j=0
                while j<len(cel):
                    x=cel[j]
                    vol_=z==1 and b==q['rij']-2 and x0==10        # daar staan straks de twee grote ovens
                    if j+1<len(cel) and cel[j+1]==x+1: vol_ or zet((chilirek,houtstapel)[(i+b)%2](),x,y,8,-2); j+=2
                    else: vol_ or zet(klein[(i*3+z)%7](),x,y,0,-2); j+=1
                    i+=1
            if b<q['rij']-2: 
                y=q['o']+4*b+2; cel=[x for x in (OX+6,OX+7,OX+8) if vrij[y,x]]
                if len(cel)==3: zet(oven_(14,30,.45),OX+7,y,0,2); zet(pot(TURK),OX+6,y,-3,-2); zet(pot(ROOD,1),OX+8,y,3,-2)
        if z==1:
            zet(oven_(17,34,.44),OX+11,q['o']+7,4,4); zet(oven_(14,24,.46),OX+13,q['o']+7,6,-2); zet(houtstapel(),OX+14,q['o']+8,0,0); zet(zakje(),OX+12,q['o']+8,4,2)
        # noordwand
        bz={k['cel'][0] for k in q['korven']+q['touwen'] if k['wand']}
        for j,x in enumerate(range(OX,OX+15)):
            if x in bz or abs(x-DEURX)<1 or (x+1 in bz or x-1 in bz) and (x-OX)%5 in (0,3): continue
            n=(x-OX)%5
            if x in(OX+5,OX+9): zet(lamp(),x,q['o']-1,0,-6)
            elif n==0 and x!=OX+5: zet(streng(),x,q['o']-1,0,-4)
            elif n==3 and x not in(OX+8,): zet(nis(),x,q['o']-1,0,-6)
        for x0 in (OX,OX+10): zet(slinger_(5,z+x0),x0+2,q['o']-3,0,17)
        for x0 in (OX+3,OX+8): zet(slinger_(4,x0),x0+1,FY-3,8,17)
    for x in (OX+5,OX+9): zet(streng(),x,FY-1,0,-4)
    for x0 in (OX,OX+10): zet(slinger_(5,x0),x0+2,LY-2,0,1)
    for x in (OX+4,OX+10): zet(lamp(),x,LY-1,0,-5)
    zet(pot(BLW),OX+2,LY+7,-2); zet(chilirek(),OX+11,LY+7,8); zet(pot(ROOD,1),OX+10,LY+7)
    for x in range(OX,OX+15):
        if x in (OX,OX+1,OX+2,OX+11,OX+12,OX+10,OX+14): K.dicht[:,LY+7,x]=True
    for x in (OX+1,OX+3,OX+11,OX+13): zet(streng() if x in(OX+3,OX+11) else nis(),x,LY-1,0,-6 if x in(OX+1,OX+13) else -4)
def bouw(K,uit,log=print):
    """als Zaal.bouw, met onderaan een strook met alle stukjes kruit: die staan niet op de kaart, alleen in de tegelset"""
    s=K; EX=6
    for k in range(s.n):
        for v,x,y,o in sorted(s.ob[k],key=lambda t:t[0]): s.b[k].at(o,x,y)
    g2,b2=C(W*P,EX*P),C(W*P,EX*P); g2.r(0,0,W*P-1,EX*P-1,(0,0,0)); plek=[]; gba.BESCHERM.clear()
    for q in range(3):
        for m in range(16): i=q*16+m; x,y=i%W,i//W; b2.at(kruit(q,m),x*P,y*P); plek.append((x,y))
    n=s.n; G=np.vstack([g.a for g in s.g]+[g2.a]); B=np.vstack([b.a for b in s.b]+[b2.a]); leeg=G[...,3]==0; G[leeg]=(0,0,0,255); d=np.vstack(list(s.dicht)+[np.ones((EX,W),bool)]); HT=H*n+EX
    s.delen=kleuren_delen(G,B,s.naam,log=log); gba.PROEF=400; [gba.BESCHERM.add(B[(H*n*2+j)*8:(H*n*2+j)*8+8,i*8:i*8+8].tobytes()) for j in range(2*EX) for i in range(2*W)]
    over=(B[...,3]>0).reshape(HT,P,W,P).any((1,3))&~d; r=gba.compileer(G,B,uit,s.naam,over,log,np.vstack([s.gedrag]*n+[np.zeros((EX,W),int)])); beeld,_=gba.render(uit); s.beeld=beeld[:H*n*P]
    mm=np.fromfile(uit+'/map.bin','<u2').reshape(HT,W); mp=mm[:H*n].reshape(n,H,W); mt=np.fromfile(uit+'/metatiles.bin','<u2').reshape(-1,8); wis={}; gelijk=0
    for y in range(H):
        for x in range(W):
            if (mp[0,y,x],s.dicht[0,y,x])!=(mp[1,y,x],s.dicht[1,y,x]): e=int(s.eigenaar[y,x]); e=e if e>=0 else next((int(s.eigenaar[y+j,x+i]) for j,i in ((1,0),(0,1),(0,-1),(1,1),(1,-1),(2,0)) if 0<=y+j<H and 0<=x+i<W and s.eigenaar[y+j,x+i]>=0),-1); assert e>=0,('wisselende cel zonder groep',x,y); wis.setdefault(e,[]).append((x,y,[(int(mp[k,y,x]),int(s.dicht[k,y,x])) for k in range(n)]))
    (mp[0]|s.dicht[0].astype('<u2')<<10|3<<12).astype('<u2').tofile(uit+'/zaal.bin'); s.uit=dict(W=W,H=H,rand=int(mp[0][H-1,0]),wissels=wis,kruit=[[int(v) for v in mt[mm[H*n+y,x]][4:]] for x,y in plek]); return r
def vlammen(map_):
    """sprites: grote vlam 16x32 (korven, vuurmond, kop van de lont) en kleine 16x16 (de staart), elk vier beelden onder elkaar"""
    os.makedirs(map_,exist_ok=True); PAL=[(80,200,120)]+GLOED+[(255,255,255)]; PAL+=[(0,0,0)]*(16-len(PAL))
    def beeld(w,h,H_,f,B):
        a=np.zeros((h,w),np.uint8); yb=h-1; X=(w-1)/2
        def vorm(k,sx,y0,H1,B1):
            for y in range(h):
                q=(yb-y0-y)/H1
                if not 0<=q<1: continue
                br=B1*(1-q)**.62*(min(1,(q+.12)*3.2))**.6; s=sx+math.sin(q*3.6+f*math.pi/2+k)*2.1*q*(w/16)
                for x in range(w):
                    if abs(x-X-s)<=br: a[y,x]=k
        vorm(4,0,0,H_*(1,.92,1.04,.95)[f],B); vorm(3,0,1,H_*(.8,.78,.82,.74)[f],B*.78); vorm(2,0,1,H_*(.55,.5,.58,.52)[f],B*.56); vorm(1,0,1,H_*(.3,.27,.32,.28)[f],B*.36)
        for i,(x,y) in enumerate(((4,-1),(-4,2),(3,3),(-3,0))):      # vonk
            if i==f: yy=int(yb-H_*.98-y*.5+2); xx=int(X+x*w/16); 0<=yy<h and a.__setitem__((yy,xx),2 if h>16 else 3)
        return a
    for n,w,h,H_,B in (('vlam',16,32,23,6.2),('vlammetje',16,16,12,4.6)):
        im=Image.fromarray(np.vstack([beeld(w,h,H_,f,B) for f in range(4)])); im.putpalette(sum([list(c) for c in PAL],[])); im.save(f'{map_}{n}.png',bits=4)
# ---- de puzzel op de echte cellen
def controle(K,D,wissels):
    """rekent elke zaal na: alle routes zonder kruising vanaf het vat, in elke stand van de touwen; geeft het pad van de kortste oplossing"""
    pad=[]; NB=((0,-1),(0,1),(-1,0),(1,0)); hier=D['mat']; mens={(m[1],m[2]) for m in MENSEN}
    def vrij(st,x,y):
        e=K.eigenaar[y,x]; return 0<=x<W and 0<=y<H and (x,y) not in mens and not K.dicht[1 if e>=0 and e in st else 0][y,x]
    def loop(st,a,b):
        van={a:None}; q=[a]
        for c in q:
            if c==b: break
            for dx,dy in NB:
                n=(c[0]+dx,c[1]+dy)
                if n not in van and vrij(st,*n): van[n]=c; q.append(n)
        if b not in van: return None
        u=[]
        while b is not None: u.append(b); b=van[b]
        return u[::-1]
    af=set()                                                    # groepen die door zijn (touwen en deuren)
    for z,q in enumerate(D['zalen']):
        S,E=tuple(q['S']),tuple(q['E']); ding={}
        for i,k in enumerate(q['korven']): ding[tuple(k['cel'])]=('k',i)
        for k in q['touwen']: ding[tuple(k['cel'])]=('t',k['g'])
        def routes(st):
            uit={}; weg=[S]; gez={S}; sys.setrecursionlimit(9999)
            bereik_=set(); [bereik_.add(c) for c in [S]]
            def f(c,k,t):
                for dx,dy in NB:
                    o=ding.get((c[0]+dx,c[1]+dy))
                    if o: k,t=(k|{o[1]},t) if o[0]=='k' else (k,t|{o[1]})
                if c==E: key=(k,t); (key not in uit or len(uit[key])>len(weg)) and uit.__setitem__(key,list(weg)); f.n+=1; return
                for dx,dy in NB:
                    n=(c[0]+dx,c[1]+dy)
                    if n not in gez and q['o']<=n[1]<=q['y1'] and vrij(st,*n): gez.add(n); weg.append(n); f(n,k,t); weg.pop(); gez.discard(n)
            f.n=0; f(S,frozenset(),frozenset()); return uit,f.n
        A=frozenset(af); dist={A:0}; vor={}; qu=[A]; win=[]; naar={}; nr={}
        for st in qu:
            u,nr[st]=routes(st); naar[st]=set()
            for (k,t),w in u.items():
                n=st|t; naar[st].add(n)
                if len(k)==len(q['korven']): win.append((dist[st]+1,st,n,w))
                if n not in dist: dist[n]=dist[st]+1; vor[n]=(st,w); qu.append(n)
        assert win,('niet oplosbaar',z); win.sort(key=lambda t:(t[0],len(t[3]))); kan={w[1] for w in win}
        while True:
            x={s for s in naar if s not in kan and naar[s]&kan}
            if not x: break
            kan|=x
        # nooit vast: in elke stand kom je overal waar je kunt lopen ook weer terug bij de emmer (de standen wisselen alleen terwijl je bij de oven staat), en na winst is de deur bereikbaar
        for s in dist: assert loop(s,S,tuple(q['E'])) and vrij(s,q['emmer'][0],q['emmer'][1]+1)
        boven=(q['deur'][0],q['deur'][1]-2)
        for _,_,n,_ in win: assert loop(n|{q['dg']},E,boven),('deur onbereikbaar na winst',z)
        print('zaal',z+1,'standen',len(dist),'zonder uitweg',len(set(dist)-kan),'winnende routes',len(win),'minst aantal keer',win[0][0],'routes in het begin',nr[A]); assert win[0][0]==ZALEN[z]['keer']
        keten=[(win[0][1],win[0][3])]; s=win[0][1]
        while s in vor: s,w=vor[s]; keten.append((s,w))
        for i,(st,w) in enumerate(keten[::-1]): pad.append(['loop',loop(st,hier,S)]); pad.append(['kruit',w]); hier=E
        af=set(win[0][2])|{q['dg']}
        q['oplossing']=len(keten)
    pad.append(['loop',loop(af,hier,(D['leader'][0],D['leader'][1]+1))]); return pad
MENSEN+=[('gym_guy',OX+5,FY+1,"Welcome to the kiln Gym! See the barrel next to the fire? Yes, it is powder. Yes, next to the fire.|Grab a bag, walk a lap and come back to the kiln. Whatever sits right beside your trail will burn.|All the bowls in a room have to burn in one go, or they fizzle out."),
         ('hiker',OX+11,OY[0]+3,"Do not cross your own trail! The flame is lazy. It takes the shortcut and skips the whole loop.|I have relit this place eleven times. Ask me how I know."),
         ('expert_f',OX+10,OY[1]+3,"Each rope holds something. The sign on the post tells you what.|Some ropes hold up a bridge. Some hold down a gate. I would look before I burn."),
         ('camper',OX+4,OY[2]+3,"Zzz... I sleep with my eyes open. It is a gift. Mind the bowls... Zzz...")]
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); aankleden(K,D); pad=controle(K,D,None); bouw(K,U); D['mensen']=MENSEN
    K.klaar(U,**D,pad=pad); a=K.beeld; vlammen(REPO+'graphics/gym_lont/'); z=Image.fromarray(a[:H*P]).convert('RGBA')
    def vlam(n,h,x,y): v=Image.open(REPO+f'graphics/gym_lont/{n}.png').crop((0,0,16,h)); m=Image.fromarray(((np.array(v)>0)*255).astype(np.uint8)); z.paste(v.convert('RGB'),(x,y),m)
    for q in D['zalen']: vlam('vlammetje',16,q['mond'][0]*P,q['mond'][1]*P-4)
    vlam('vlammetje',16,D['leidermond'][0]*P,D['leidermond'][1]*P+1); [vlam('vlam',32,x*P,y*P-30) for x,y in D['leiderkorven']]
    z.convert('RGB').resize((W*P*2,H*P*2),0).save(UIT+'zaal.png')
    if len(sys.argv)>1: Image.fromarray(np.hstack([a[:H*P],a[H*P:]])).save(sys.argv[1])
