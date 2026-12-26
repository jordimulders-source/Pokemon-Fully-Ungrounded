"""Stadsspullen voor La Caltura (24 dec): echte deuropeningen, stadspaleis, marktkramen, kleden, karren, terrasjes, slingers, waslijnen."""
import sielo, centers2, zout
from sielo import *
from centers2 import dak, romp, venster, slag
GEELR=hx('fff8b0','f8e060','e0b030','a07028','583820')
DONK=hx('483858','382848','281c38')
def spiegel(o,rand=16,houd=()):
    """rechterhelft = gespiegelde linkerhelft (halveert de tegels); de buitenste rand rechts houdt zijn schaduw; houd = (x0,y0,x1,y1) blijft zoals getekend"""
    a=o.a; w=o.w; m=w//2; b=a.copy(); b[:,m:w-rand]=a[:,::-1][:,m:w-rand]
    for x0,y0,x1,y1 in houd: b[y0:y1,x0:x1]=a[y0:y1,x0:x1]
    o.a=b; return o
# ---- deuren: een donkere opening waar je in kijkt, drempel op de grond
def huisdeur(c,cx,yb,L,h=21):
    """open voordeur: kozijn, donkere gang met een streep licht op de vloer, deurblad naar binnen gedraaid; loopt door tot op de stoep"""
    y=yb-h-2; b=yb+1; c.r(cx-10,y,cx+9,b,HOUT[4]); c.r(cx-9,y+1,cx+8,b,HOUT[0]); c.r(cx+6,y+3,cx+8,b,HOUT[1]); c.r(cx-7,y+3,cx+6,b,DONK[2])
    c.r(cx-3,y+7,cx+5,b,DONK[1]); c.r(cx-3,b-4,cx+5,b,HOUT[3]); c.r(cx-3,b-2,cx+5,b,HOUT[2])
    for i in range(5): c.r(cx-7+i,y+4+i//2,cx-7+i,b-i//2,L[0 if i==0 else 1 if i<3 else 2])
    c.r(cx-2,y+4+2,cx-2,b-2,L[4]); c.r(cx-6,y+8,cx-4,y+12,GLAS[1]); c.p(cx-3,b-9,GEEL)
def ingang(c,cx,yb,hw=11,h=23):
    """schuifdeur: strak kozijn, twee gelijke deurbladen met greep, in het midden open naar een verlichte hal; precies symmetrisch"""
    hw=max(hw,11); y=yb-h; m=cx
    for i in range(-hw-4,hw+5):                                 # kozijn
        a=abs(i); c.r(m+i,y-3,m+i,yb,KALK[4] if a==hw+4 else KALK[0] if a>hw+1 else KALK[4])
    c.r(m-hw-3,y-2,m+hw+3,y-1,KALK[0]); c.r(m-hw-1,y,m+hw+1,yb,DONK[2])
    c.r(m-4,y+3,m+4,yb,DONK[1]); c.r(m-4,yb-5,m+4,yb,OKER[3]); c.r(m-4,yb-3,m+4,yb,OKER[2]); c.r(m-3,yb-1,m+3,yb,OKER[1])   # hal
    for z in (-1,1):                                            # deurbladen, gespiegeld
        X=lambda a,b: (m+z*a,m+z*b) if z>0 else (m-b,m-a)
        a,b=X(4,hw); c.r(a,y+2,b,yb,BLW[4]); a,b=X(5,hw-1); c.r(a,y+3,b,yb-1,GLAS[1]); c.r(a,y+3,b,y+5,GLAS[2]); c.r(a,yb-5,b,yb-1,BLW[2]); c.r(a,yb-5,b,yb-5,BLW[4])
        a,b=X(5,6); c.r(a,yb-11,b,yb-8,GEEL)
        a,b=X(hw-2,hw-2); c.r(a,y+6,b,yb-7,GLAS[0])
    c.r(m-hw-4,yb+1,m+hw+4,yb+2,STEEN[0]); c.r(m-hw-4,yb+3,m+hw+4,yb+4,STEEN[2]); c.r(m-hw-4,yb+5,m+hw+4,yb+5,STEEN[4])
def deuren_aan():
    """alleen voor La Caltura: vervangt de deuren in de gedeelde huizen (andere plekken blijven zoals ze zijn)"""
    zout.huisdeur=huisdeur; centers2.ingang=ingang
    import sys
    for m in list(sys.modules.values()):
        if str(getattr(m,'__file__','')).startswith(__file__.rsplit('/',1)[0]):
            if hasattr(m,'ingang'): m.ingang=ingang
            if hasattr(m,'huisdeur'): m.huisdeur=huisdeur
def woning(M,L,verd=1,dak_='tank',balkon=True):
    """berghuis met open deur; boven een echt balkon in plaats van een zwevende deur"""
    c=sielo.bergwoning(M,L,verd,64,dak_); W=64; b=c.h-6
    if verd==2:
        y=37; c.r(W//2-6,y-1,W//2+5,y+15,L[4]); c.r(W//2-5,y,W//2+4,y+15,DONK[2]); c.r(W//2-5,y+2,W//2-3,y+15,L[1]); c.r(W//2+3,y+2,W//2+4,y+15,L[2])
        c.r(9,y+14,W-10,y+22,HOUT[4]); c.r(10,y+15,W-11,y+16,HOUT[0]); c.r(10,y+20,W-11,y+21,HOUT[2])
        for x in range(10,W-11,4): c.r(x,y+17,x+1,y+19,HOUT[1])
        for x in (13,42):
            for i in range(9): c.p(x+i,y+14,BLAD[1+i%2]); c.p(x+i,y+13,[MAG,BLAD[1],GEEL,BLAD[2]][i%4])
        slag(c,10,y+23,W-11,y+25)
    return c
def boogopen(c,cx,yb,w,h,K=KALK,licht=True):
    """open boog met diepte"""
    r=w//2
    for y in range(yb-h-2,yb+1):
        for x in range(-r-3,r+4):
            j=yb-h+r-y; d=math.hypot(x,j) if j>0 else abs(x)
            if d<=r+2.6: c.p(cx+x,y,K[4] if d>r+1.7 else (K[0] if x<0 else K[2]) if d>r+.4 else DONK[2] if (x<-r+4 or j>r-4) else DONK[1] if y<yb-5 or not licht else OKER[3] if y<yb-2 else OKER[2])
def paleis():
    """groot gebouw aan het plein: galerij met bogen, balkon, klokkentoren (11 x 9 cellen)"""
    W,H=176,150; c=C(W,H); cx=88
    y=dak(c,6,38,W-12,10,16,TURK,8); romp(c,8,y,W-16,141-y,OKER,7)
    for a in (8,W-40): dak(c,a,28,32,8,14,TURK,8); romp(c,a+2,54,28,88,OKER,5)                                           # hoekpaviljoens
    for a in (24,W-24): venster(c,a-5,64,10,16,TURK,True)
    c.r(4,92,W-5,99,KALK[4]); c.r(5,93,W-6,94,KALK[0]); c.r(5,95,W-6,96,KALK[1]); c.r(5,97,W-6,98,KALK[2]); slag(c,9,100,W-10,102)
    for x in (47,63,112,128): venster(c,x-5,72,10,14,TURK,False)
    for x in (24,47,63,112,128,W-24): boogopen(c,x,137,10,28)
    for x in (39,55,120,136): c.r(x-2,100,x+2,140,KALK[4]); c.r(x-1,100,x+1,139,KALK[1]); c.r(x-1,100,x-1,139,KALK[0]); c.r(x+1,100,x+1,139,KALK[2])
    # middenstuk met klokkentoren
    romp(c,cx-17,26,34,116,KALK,5); yy=dak(c,cx-20,4,40,8,10,TURK,8); slag(c,cx-16,yy,cx+15,yy+2)
    for j in range(-9,10):
        for i in range(-9,10):
            d=math.hypot(i,j)
            if d<9.4: c.p(cx+i,40+j,OKER[4] if d>8.4 else OKER[1 if i+j<0 else 2] if d>6.6 else WIT if i+j<3 else KALK[1])
    c.r(cx,35,cx,40,HOUT[4]); c.r(cx,40,cx+3,40,HOUT[4]); weave(c,cx-15,54,30,ROOD)
    boogopen(c,cx,86,12,22,KALK,False); c.r(cx-16,82,cx+16,91,HOUT[4]); c.r(cx-15,83,cx+15,84,HOUT[0]); c.r(cx-15,89,cx+15,90,HOUT[2])
    for x in range(cx-14,cx+15,4): c.r(x,85,x+1,88,HOUT[1])
    boogopen(c,cx,141,22,38); 
    for x in (52,117):                                                                                             # vaandels
        for j in range(26): c.r(x,62+j,x+6,62+j,[ROOD,OKER,TURK][(j//4)%3][1]); c.p(x+6,62+j,[ROOD,OKER,TURK][(j//4)%3][2])
        c.r(x-1,60,x+7,61,HOUT[4])
    for i,(a,q) in enumerate(((18,142),(20,145))): c.r(cx-a,q,cx+a,q+1,KEI[0]); c.r(cx-a,q+2,cx+a,q+2,KEI[2+i]); 
    c.r(cx-21,148,cx+21,148,KEI[4]); c.r(cx-21,142,cx-21,148,KEI[4]); c.r(cx+21,142,cx+21,148,KEI[4])
    return spiegel(c,houd=((78,30,98,50),))
# ---- markt
def bal(c,x,y,R,r=2):
    for j in range(-r,r+1):
        for i in range(-r,r+1):
            if i*i+j*j<=r*r+1: c.p(x+i,y+j,R[0 if i+j<-r+1 else 1 if i+j<=1 else 2])
    c.p(x+r,y+r-0,R[3])
def waar(c,x0,x1,y,s):
    """uitgestalde waar op een toonbank; y = achterrand, 13 px diep"""
    if s=='fruit':
        for j in range(3):
            for i,x in enumerate(range(x0+2+j%2*2,x1-1,4)): bal(c,x,y+2+j*4,[OKER,ROOD,GRAS][((x-x0+2)//16)%3])
    elif s=='pot':
        for i,x in enumerate(range(x0+4,x1-3,8)):
            for j in range(12): k=[2,2,1,2,2,3,3,3,3,3,2,2][j]; c.r(x-k,y+j,x+k,y+j,TEJA[2]); c.r(x-k,y+j,x-k+1,y+j,TEJA[0]); c.p(x+k,y+j,TEJA[3])
            c.r(x-3,y+6,x+3,y+6,KALK[0] if i%2 else TURK[1])
    elif s=='hoed':
        for i,x in enumerate(range(x0+5,x1-3,16)):
            R=[HOUT,OKER,KEI][i%3]
            for yy in (y+3,y+9):
                c.r(x-5,yy+1,x+5,yy+2,R[3]); c.r(x-5,yy,x+5,yy+1,R[1]); c.r(x-2,yy-3,x+2,yy,R[0]); c.r(x+1,yy-3,x+2,yy,R[1]); c.r(x-2,yy,x+2,yy,ROOD[2])
    elif s=='bal':
        for i,x in enumerate(range(x0+4,x1-3,8)): R=[ROOD,BLW][i%2]; c.r(x-3,y+1,x+3,y+4,R[1]); c.r(x-2,y,x+2,y,R[0]); c.r(x-3,y+4,x+3,y+4,HOUT[4]); c.r(x-3,y+5,x+3,y+7,WIT); c.p(x,y+4,WIT); c.r(x-2,y+8,x+2,y+8,KALK[2]); c.r(x-2,y+10,x+1,y+12,OKER[1])
    elif s=='bloem':
        for i,x in enumerate(range(x0+4,x1-3,8)):
            R=[MAGR,GEELR][i%2]; c.r(x-3,y+7,x+3,y+12,BLW[2]); c.r(x-3,y+7,x-2,y+12,BLW[1]); c.r(x-4,y+3,x+4,y+7,BLAD[2])
            for a,b in ((-3,2),(0,0),(3,2),(-1,4),(2,5)): bal(c,x+a,y+b,R,1)
    elif s=='steen':
        for i,x in enumerate(range(x0+5,x1-3,16)):
            R=[ROOD,BLW,GEELR,BLAD,MAGR][i%5]; c.r(x-5,y+8,x+4,y+12,DONK[0]); c.r(x-5,y+8,x+4,y+8,MAGR[3])
            for j in range(-5,6):
                k=4-abs(j)*4//5
                for q in range(-k,k+1): c.p(x+q,y+4+j,R[0 if q<0 and j<0 else 1 if q+j<1 else 2])
            c.p(x-1,y+2,WIT)
    elif s=='gril':
        c.r(x0+2,y+2,x1-2,y+11,DONK[1]); 
        for x in range(x0+3,x1-2,2): c.r(x,y+4,x,y+10,ROOD[2] if x%4 else OKER[2])
        for x in range(x0+4,x1-4,8): c.r(x,y,x+2,y+9,HOUT[2]); c.r(x,y+1,x+2,y+3,TEJA[1]); c.r(x,y+5,x+2,y+7,TEJA[2]); c.r(x+1,y+9,x+1,y+12,KALK[1])
    elif s=='doek':
        for i,x in enumerate(range(x0,x1-6,8)):
            R=[BLW,TURK,OKER,ROOD][i%4]
            for j in range(13): Q=R if j%6<4 else GEELR; c.r(x,y+j,x+6,y+j,Q[1]); c.p(x,y+j,Q[0]); c.p(x+6,y+j,Q[2]) 
def tent(o,s,W,K,vorm,hoog):
    """zeil met volume (Jordi: 'te 2d'): nok, licht achtervlak en linkervlak, donker rechtervlak, voorvlak en een hangende geschulpte rand met schaduw"""
    c=C(W,56+hoog); c.a[hoog:]=o.a; T=4; R=T+hoog+17; A=T+11; ins=11; m=W/2      # R = voorrand, A = hoogte van de achterhoeken
    wit=[KALK[0],KALK[0],KALK[1],KALK[2],KALK[2]]; kl=[K[0],K[0],K[1],K[2],K[2]]      # drie tinten per kleur: meer past niet in het palet van de kaart
    def verf(x,y,streep,t): c.p(x,y,(kl if streep or vorm=='zeil' else wit)[max(0,min(4,t))])
    for y in range(T,R+1):
        for x in range(W):
            u=x+.5-m
            if vorm=='punt':
                rand=m*min(1,(y-T+1.5)/(A-T)); f=m*(y-T+1)/(R-T+1)
                if abs(u)>rand: continue
                if abs(u)<=f: verf(x,y,int((u/f+1)*2.5)%2==0,2+(y>R-4))          # voorvlak: banen lopen naar de punt
                else: verf(x,y,(y-T)*2//(R-T)%2==(1 if u<0 else 1),1 if u<0 else 4)
                if abs(abs(u)-f)<.8: c.p(x,y,K[0] if u<0 else HOUT[4])
            else:
                nok=T+9; hip=ins*(y-T+1)/(nok-T) if y<nok else ins*(R-y)/(R-nok); e=max(0,3-(y-T))
                if not e<=x<W-e: continue
                st=(x//8)%2==0
                if x<hip-1: verf(x,y,(y//6)%2==0,1)
                elif x>W-hip: verf(x,y,(y//6)%2==0,4)
                else: verf(x,y,st,0 if y<nok-1 else 2 if y<R-4 else 3)
                if y in(nok-1,nok) and ins-2<=x<W-ins+2: c.p(x,y,KALK[0] if y==nok-1 else K[2])
                elif abs(x-hip+.5)<.8: c.p(x,y,KALK[0])
                elif abs(x-(W-hip)-.5)<.8: c.p(x,y,HOUT[4])
    for x in range(W):                                          # hangende rand
        n=(5,6,7,7,7,7,6,5)[x%8]; c.p(x,R,HOUT[4])
        for j in range(1,n): verf(x,R+j,(x//8)%2==0,1 if j<3 else 2 if j<5 else 3)
    if vorm=='punt': c.r(int(m)-1,1,int(m),T+1,HOUT[1]); c.r(int(m)-1,1,int(m),2,K[1])
    c.outline(HOUT[4]); slag(c,6,R+8,W-7,R+11); c.merk=s; return c
def stal(K=ROOD,s='fruit',W=48,vorm='luifel',hoog=0):
    """marktkraam met zeil, stokken, toonbank en kratten; elk soort waar anders; hoog = extra diepte van het zeil (achterkant van bovenaf), zodat wie erachter staat bedekt wordt"""
    c=C(W,56)
    for x in (4,W-7): c.r(x-1,22,x+2,50,HOUT[4]); c.r(x,22,x+1,49,HOUT[1])
    c.r(6,24,W-7,34,DONK[1])
    if s in('doek','hoed'): [ (c.r(x,25,x+4,33,R[1]),c.r(x+4,25,x+4,33,R[2])) for x,R in zip(range(9,W-12,8),(ROOD,TURK,OKER,BLW,ROOD,TURK,OKER)) ]
    c.r(2,33,W-3,54,HOUT[4]); c.r(3,34,W-4,47,HOUT[2]); c.r(3,34,W-4,34,HOUT[0]); waar(c,4,W-5,34,s)
    c.r(3,48,W-4,53,PLANK[2]); c.r(3,48,W-4,48,PLANK[0]); c.r(3,53,W-4,53,PLANK[3])
    for x in range(8,W-6,16): c.r(x,49,x,53,PLANK[3])
    if hoog: return tent(c,s,W,K,vorm,hoog)
    H=22
    for j in range(H):
        for x in range(W):
            q=(x//8)%2; f=j>=H-5
            if vorm=='punt':                                    # puntdak
                k=(H-6-j)*W//3//(H-6) if j<H-6 else 0
                if not k<=x<W-k: continue
            if f and vorm!='zeil' and x%8 in(0,7) and j==H-1: continue
            t=0 if j<3 else 1 if j<H-6 else 2
            if vorm=='punt' and x>W//2: t=min(3,t+1)
            if vorm=='zeil': c.p(x,4+j,K[0 if j<2 else 1 if j<H-5 else 2] if not (H-9<=j<H-6) else KALK[1])
            else: c.p(x,4+j,K[t] if q else [WIT,KALK[1],KALK[2],KALK[3]][t])
    for x in range(1,W-1):
        if c.a[4+H-6,x,3]: c.p(x,4+H-6,K[3])
    c.outline(HOUT[4]); slag(c,6,26,W-7,29); c.merk=s; return c
def kleed(s='pot',R=MAGR,W=48):
    """verkoopkleed op de grond"""
    c=C(W,32); c.r(1,4,W-2,29,R[4]); c.r(2,5,W-3,28,R[2])
    for a,Q in ((6,OKER),(24,OKER)): c.r(2,a,W-3,a+1,Q[1])
    for x in range(2,W-2,4): c.r(x,30,x,31,R[1])
    waar(c,4,W-5,10,s); return c
def kar():
    """handkar vol fruit"""
    c=C(48,40)
    c.r(2,17,40,29,HOUT[4]); c.r(3,18,39,24,HOUT[1]); c.r(3,25,39,28,HOUT[3]); c.r(38,19,47,20,HOUT[4]); c.r(38,18,46,18,HOUT[0])
    for j in range(4):
        for x in range(6+j*3,38-j*3,5): bal(c,x,16-j*4,[OKER,TEJA,GRAS][(x//5+j)%3])
    for cx in (12,30):
        for j in range(-7,8):
            for i in range(-7,8):
                d=math.hypot(i,j)
                if d<7.5: c.p(cx+i,31+j,HOUT[4] if d>6.3 else HOUT[1] if d>4.6 or i==0 or j==0 or d<1.6 else HOUT[3])
    c.outline(HOUT[4]); c.merk='fruit'; return c
def parasol(K=ROOD):
    """terrastafel met parasol en krukjes"""
    c=C(48,48); c.r(23,20,24,44,HOUT[4])
    for x in (5,36): c.r(x,36,x+7,43,HOUT[4]); c.r(x+1,36,x+6,38,OKER[1]); c.r(x+1,39,x+6,42,HOUT[2])
    for j in range(-6,7):
        for i in range(-12,13):
            if (i/12)**2+(j/6)**2<=1: c.p(24+i,36+j,PLANK[0] if j<0 else PLANK[1])
    c.r(12,38,36,40,PLANK[2]); c.r(18,33,20,35,WIT); c.r(27,32,29,36,TURK[1]); c.r(23,42,25,46,HOUT[3])
    for j in range(-13,12):
        for i in range(-21,22):
            d=math.hypot(i/21,j/12.5)
            if d<=1: t=math.atan2(j*1.7,i); q=int((t+math.pi)/(math.pi/5))%2; z=0 if i+j<-12 else 1 if i+j<10 else 2; c.p(24+i,15+j,K[z] if q else [WIT,KALK[1],KALK[2]][z])
    c.r(23,1,24,3,HOUT[1]); c.outline(K[4]); return spiegel(c,0)
def lantaarn():
    c=C(16,48); c.r(6,14,9,44,DONK[2]); c.r(7,14,7,43,STEEN[2]); c.r(4,43,11,46,DONK[2]); c.r(5,43,10,44,STEEN[1])
    c.r(3,3,12,14,DONK[2]); c.r(4,5,11,12,GEELR[1]); c.r(5,6,8,10,GEELR[0]); c.r(5,1,10,3,DONK[2]); c.r(6,20,9,22,DONK[0]); return c
def bak(R=MAGR,W=32):
    """stenen bloembak"""
    c=C(W,24); c.r(1,9,W-2,22,KEI[4]); c.r(2,10,W-3,12,KEI[0]); c.r(2,13,W-3,21,KEI[1]); c.r(2,19,W-3,21,KEI[2])
    for x in range(3,W-3): c.r(x,5+(x%3),x,11,BLAD[1+(x//2)%2])
    for i,x in enumerate(range(5,W-4,5)): bal(c,x,5+(i%2)*3,[R,GEELR][i%2],1)
    c.outline(KEI[4]); return c
def bank():
    c=C(32,24); c.r(2,7,29,12,HOUT[4]); c.r(3,8,28,9,HOUT[0]); c.r(3,10,28,11,HOUT[1]); c.r(1,14,30,19,HOUT[4]); c.r(2,15,29,16,PLANK[0]); c.r(2,17,29,18,PLANK[1])
    for x in (4,25): c.r(x,19,x+2,22,HOUT[4])
    return c
def kratten():
    c=C(32,32)
    for x,y,R in ((1,14,OKER),(16,14,GRAS),(8,1,ROOD)): c.r(x,y+3,x+14,y+16,HOUT[4]); c.r(x+1,y+8,x+13,y+15,PLANK[1]); c.r(x+1,y+11,x+13,y+11,HOUT[3]); [bal(c,x+3+i*4,y+5,R) for i in range(3)]; c.r(x+1,y+8,x+13,y+8,PLANK[0])
    return c
def slinger(W=96,laag=10):
    """feestvlaggetjes tussen twee palen, hoog genoeg om onderdoor te lopen"""
    c=C(W,56)
    for x in (2,W-5): c.r(x-1,2,x+3,54,HOUT[4]); c.r(x,3,x+2,53,HOUT[1]); c.r(x,3,x,53,HOUT[0]); c.r(x-1,1,x+3,4,ROOD[2])
    for x in range(4,W-4):
        u=(x-4)/(W-9); y=6+int(4*laag*u*(1-u)); c.p(x,y,HOUT[4])
        q=(x-6)%10
        if q<8 and 6<=x<W-7: R=[ROOD,OKER,TURK][((x-6)//10)%3]; c.r(x,y+1,x,y+9-(q%3==1)*2,R[1 if q<6 else 2]); q in(2,5) and c.p(x,y+4,R[3])
    return c
def waslijn(W=80):
    c=C(W,40)
    for x in (2,W-5): c.r(x-1,3,x+2,38,HOUT[4]); c.r(x,4,x+1,37,HOUT[1])
    c.r(4,7,W-5,7,KALK[4])
    for x,w,h,R in ((9,13,14,ROOD),(25,13,14,KALK),(41,13,14,TURK),(57,13,14,OKER)):
        if x+w<W-6: c.r(x-1,7,x+w,8+h,R[4]); c.r(x,8,x+w-1,7+h,R[1]); c.r(x+w-2,8,x+w-1,7+h,R[2]); c.r(x,6+h,x+w-1,7+h,R[2]); c.p(x+1,6,HOUT[1]); c.p(x+w-2,6,HOUT[1])
    return c
def vlagmast(R=ROOD):
    """vlaggenmast op een stenen voet; de vlag wappert naar rechts, de paal staat in de linker cel"""
    c=C(32,72); c.r(3,64,12,70,KEI[4]); c.r(4,65,11,66,KEI[0]); c.r(4,67,11,69,KEI[1])
    c.r(6,4,9,65,HOUT[4]); c.r(7,4,7,64,HOUT[0]); c.r(8,4,8,64,HOUT[1]); c.r(6,1,9,4,HOUT[4]); c.r(7,2,8,3,OKER[0])
    g=[0,0,1,1,2,2,2,1,1,0,0,-1,-1,-1,0,0,1,1,1,2]              # golf in het doek: hoogte per kolom, schaduw in het dal
    for i,d in enumerate(g):
        x=10+i; y=8+d; c.r(x,y-1,x,y+16,R[4] if len(R)>4 else HOUT[4]); t=2 if d>=2 else 0 if d<0 else 1
        c.r(x,y,x,y+15,R[t]); c.r(x,y+5,x,y+10,KALK[min(t,2)])
    c.r(30,9,30,26,R[4] if len(R)>4 else HOUT[4]); return c
def banier(R=ROOD):
    """staande banier aan een paal met dwarshout, twee slippen onderaan"""
    c=C(16,48); c.r(1,4,3,45,HOUT[4]); c.r(2,5,2,44,HOUT[1]); c.r(0,43,5,46,KEI[4]); c.r(1,44,4,45,KEI[1]); c.r(1,4,14,6,HOUT[4]); c.r(2,5,13,5,HOUT[0]); c.p(2,3,OKER[1])
    for x in range(5,14):
        e=29-(abs(x-9)<2)*4+(abs(x-9)>3); c.r(x,7,x,e+1,R[4] if len(R)>4 else HOUT[4]); c.r(x,7,x,e,R[0 if x==6 else 2 if x>11 else 1])
        if x in(5,13): c.r(x,7,x,e+1,R[4] if len(R)>4 else HOUT[4])
    for y in (11,20):                                           # geweven banden
        for x in range(6,13): c.p(x,y,KALK[1]); c.p(x,y+4,KALK[1]); (x-6)%3!=1 or c.r(x-1,y+2,x+1,y+2,OKER[0])
    return c
def bloempot(R=ROOD):
    c=C(16,16); c.r(3,8,12,15,DONK[2]); c.r(4,9,11,14,ROOD[2]); c.r(4,9,6,13,ROOD[1]); c.r(3,7,12,9,DONK[2]); c.r(4,8,11,8,ROOD[0])
    for x in range(3,13): c.r(x,2+(x%3),x,6,BLAD[1+(x//2)%2])
    for x,y in ((4,3),(8,2),(11,4)): bal(c,x,y,R,1)
    return c
def perk():
    """bloemperk met stenen rand"""
    c=C(32,16); c.r(1,4,30,15,KEI[4]); c.r(2,5,29,14,KEI[1]); c.r(2,5,29,5,KEI[0]); c.r(3,6,28,12,BLAD[2])
    for x in range(3,29): c.p(x,6+(x*5)%6,BLAD[1]); c.p(x,3+(x%2),BLAD[1]) if x%3 else 0
    for i,x in enumerate(range(5,29,4)): bal(c,x,5+(i%2)*4,[ROOD,GEELR][i%2],1)
    for x in range(5,29,6): c.p(x,14,KEI[2]); c.p(x,13,KEI[2])
    return c
def vaten():
    c=C(32,32)
    for x,y in ((9,2),(1,13),(16,13)):
        c.r(x,y+1,x+13,y+15,HOUT[4]); c.r(x+1,y+3,x+12,y+14,PLANK[1]); c.r(x+1,y+3,x+3,y+14,PLANK[0]); c.r(x+11,y+3,x+12,y+14,HOUT[2]); c.r(x+1,y+1,x+12,y+3,HOUT[1]); c.r(x+3,y+2,x+10,y+2,HOUT[3])
        for q in (6,12): c.r(x+1,y+q,x+12,y+q,KEI[2])
    return c
