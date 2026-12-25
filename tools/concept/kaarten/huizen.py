"""Huizen, Pokémon Center en Mart voor La Caltura (25 dec): vormen naar La Paz (Calle Jaén, gestapelde baksteen, San Francisco, cholets),
met een voet van dezelfde rots als de kloof. Elke deur heeft vier standen (0 dicht .. 3 open) voor de deuranimatie van de game (16x32 px, één cel breed)."""
import math,random
from sielo import *
REPO=__file__.split('tools/')[0]
from markt import spiegel
DONK=hx('483858','382848','281c38'); WARM=hx('fff0d8','f0d8b0','d8b080','a87860','604048')
def hsh(x,y,s=1): x,y,s=x%8,y%8,1; return ((x*73856093)^(y*19349663)^(s*83492791))%101
# ---- bouwstenen; alle patronen herhalen per 8 of 16 px, anders kost elk huis honderd losse tegels
def roof(c,x,y,w,h,R,inset=8):
    """schilddak met bolle pannen, pan van 8 breed en rij van 8 hoog op het tegelraster; schuine zijkanten in stappen van 1 op 1"""
    T=[4,2,1,0,1,1,2,3]
    for j in range(h):
        k=max(0,inset-j); Y=y+j; row=(Y-y-h)%8
        for i in range(k,w-k):
            X=x+i; q=X%8; t=T[q]
            if row==7: t=min(4,t+2)
            elif row==6: t=min(3,t+1)
            elif row==0 and q in(2,3,4): t=0
            if i>=w-k-3: t=min(4,t+1)
            c.p(X,Y,R[min(3,t) if row!=7 else t])
        c.p(x+k-1,Y,R[4]); c.p(x+w-k,Y,R[4])
    for i in range(inset-2,w-inset+2):
        q=(x+i)%8; c.p(x+i,y-4,R[4]); c.p(x+i,y-3,R[0]); c.p(x+i,y-2,R[1 if q else 3]); c.p(x+i,y-1,R[2 if q else 3]); c.p(x+i,y,R[4])
    for X in (x+inset-3,x+w-inset+2): c.r(X,y-3,X,y,R[4])
    for i in range(-1,w+1): q=(x+i)%8; c.p(x+i,y+h,R[4] if q==0 else R[1] if q in(2,3,4) else R[2]); c.p(x+i,y+h+1,R[4])
def muur(c,x0,x1,y0,y1,R,seed=1,rond=0,steen=None):
    """leemgepleisterde muur: licht links, donker rechts, vlekken, hier en daar kale steen; rond = afgeronde bovenhoeken"""
    for x in range(x0,x1+1):
        a,b=x-x0,x1-x; k=max(0,rond-min(a,b)); top=y0+(rond-int(math.sqrt(max(0,rond*rond-k*k))) if rond else 0)
        for y in range(top,y1+1):
            t=0 if a<2 else 3 if b<1 else 2 if b<4+(hsh(0,y//3,seed)%2) else 1; h=hsh(x//2,y//2,seed)
            if t==1: t=0 if h<4 else 2 if h>96 else 1
            c.p(x,y,R[t])
        c.p(x,top-1,R[4])
    for y in range(y0+rond,y1+1): c.p(x0-1,y,R[4]); c.p(x1+1,y,R[4])
    for bx,by,bw,bh in steen or (): baksteen(c,bx,bx+bw,by,by+bh,rafel=True)
def baksteen(c,x0,x1,y0,y1,rafel=False):
    """metselwerk, voeg om de 8 px (herhaalt per tegel)"""
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if rafel and (min(x-x0,x1-x)+min(y-y0,y1-y)<2 or hsh(x//2,y//2)<12 and min(x-x0,x1-x,y-y0,y1-y)<2): continue
            j,i=y%4,(x+(y//4%2)*4)%8; c.p(x,y,BAKS[2] if j==3 or i==7 else BAKS[0] if j==0 and hsh(x//8,y//4)<35 else BAKS[1])
def steenmuur(c,x0,x1,y0,y1):
    baksteen(c,x0,x1,y0,y1)
    for y in range(y0,y1+1): c.p(x0,y,BAKS[0]); c.p(x1,y,BAKS[3]); c.p(x1-1,y,BAKS[2]); c.p(x1-2,y,BAKS[2]); c.p(x0-1,y,BAKS[4]); c.p(x1+1,y,BAKS[4])
    c.r(x0,y0-1,x1,y0-1,BAKS[4])
def rotsvoet(c,x0,x1,yb,seed=1,h=8,vrij=None):
    """voet van losse rotsblokken in de kleur van de kloof, ongelijk hoog, met plukjes gras ertussen: het huis groeit uit de grond"""
    r=random.Random(seed); x=x0-2
    while x<=x1+1:
        w=r.choice((6,7,8,9,10)); w=min(w,x1+3-x); hh=h+r.choice((-3,-2,0,1,2)); 
        if w<4: w=4
        if not(vrij and x+w>vrij[0] and x<vrij[1]):
            for i in range(w):
                k=1 if i in(0,w-1) else 0
                for y in range(yb-hh+k*2,yb+1-(k if r.random()<.5 else 0)):
                    d=y-(yb-hh); c.p(x+i,y,KLEI[4] if i==w-1 or y==yb or d<=0 else KLEI[0] if d<=2 and i<w-2 else KLEI[2] if d>hh-3 or i>=w-3 else KLEI[1])
        x+=w-1
    for i in range(x0-2,x1+2,7):
        if vrij and vrij[0]-3<i<vrij[1]+1: continue
        q=i+r.randrange(4); 
        for dx,hh in ((0,3),(1,5),(2,2),(3,4)): c.r(q+dx,yb-hh+1,q+dx,yb,ICHU[1 if dx%2 else 2]); c.p(q+dx,yb-hh+1,ICHU[0])
def schaduw(c,x0,x1,y,n=3): c.shade(x0,y,x1,y+n-1,[TEJA,ROOD,BLW,KALK,OKER,TURK,ROZE,STEEN,HOUT,KLEI,BAKS,WARM,GLAS])
def raam(c,x,y,L=TURK,luik=True,bak=True,w=10,h=12):
    """raam met boogje, houten luiken en een bloembak"""
    c.r(x-1,y,x+w,y+h,HOUT[4]); c.r(x,y-1,x+w-1,y-1,HOUT[4]); c.r(x,y,x+w-1,y+h-1,HOUT[0]); c.r(x+1,y+1,x+w-2,y+h-1,GLAS[2]); c.r(x+1,y+1,x+w-2,y+2,GLAS[3])
    for i in range(4): c.r(x+1+i,y+h-3-i*2,x+1+i,y+h-2-i*2,GLAS[1])
    c.r(x+w//2-1,y+1,x+w//2-1,y+h-1,HOUT[1])
    if luik:
        for a in (x-6,x+w+1):
            c.r(a,y,a+4,y+h-1,L[4]); c.r(a+1,y+1,a+3,y+h-2,L[1]); [c.r(a+1,q,a+3,q,L[2]) for q in range(y+3,y+h-2,3)]; c.r(a+1,y+1,a+1,y+h-2,L[0])
    if bak:
        c.r(x-1,y+h,x+w,y+h+2,HOUT[4]); c.r(x,y+h,x+w-1,y+h+1,HOUT[1])
        for i in range(w): c.p(x+i,y+h-1,BLAD[1+i%2]); c.p(x+i,y+h-2,[ROOD[1],BLAD[1],GEEL,BLAD[2]][i%4])
def deur(c,cx,yb,L,stand=0,h=23):
    """houten voordeur, opening van 16 px (cx-8..cx+7); draait naar binnen, scharnier links"""
    x0,x1,y0=cx-8,cx+7,yb-h; c.r(x0,y0,x1,yb,DONK[2]); c.r(x0+3,y0+4,x1,yb,DONK[1]); c.r(x0+2,yb-3,x1,yb,HOUT[3]); c.r(x0+3,yb-1,x1,yb,HOUT[2])
    b=(16,12,7,3)[stand]; s=(0,1,2,2)[stand]
    for i in range(b):
        q=i*16//b; y=y0+s*i//max(1,b-1); z=yb-s*i//max(1,b-1); t=0 if q==0 else 2 if q%5==4 or stand==3 else 1
        c.r(x0+i,y,x0+i,z,L[t]); [c.p(x0+i,yy,L[3] if stand<3 else L[2]) for yy in (y+5,z-6)]; [c.p(x0+i,yy+1,L[0]) for yy in (y+5,z-6) if stand<3]
    if stand: c.r(x0+b,y0+s,x0+b,yb-s,L[4])
    if stand<3: g=x0+b-3; c.r(g,yb-12,g,yb-10,GEEL); c.p(g,yb-9,HOUT[4])
    for i,k in enumerate((4,2,1)): c.r(x0,y0+i,x0+k-1,y0+i,KLEI[4]); c.r(x1-k+1,y0+i,x1,y0+i,KLEI[4])       # boogje
def schuif(c,cx,yb,stand=0,h=24):
    """glazen schuifdeur, opening 16 px: twee gelijke bladen schuiven achter het kozijn"""
    x0,x1,y0=cx-8,cx+7,yb-h; c.r(x0,y0,x1,yb,DONK[2]); c.r(x0,y0+5,x1,yb,DONK[1]); c.r(x0,yb-5,x1,yb,OKER[3]); c.r(x0,yb-3,x1,yb,OKER[2]); c.r(x0+3,yb-1,x1-3,yb,OKER[1])
    o=(0,3,6,8)[stand]
    for z in (0,1):
        for i in range(8-o):                                    # i = 0 bij het midden
            k=7-i-o if z==0 else 8+i+o; r_=i==0 or i==7; X=x0+k
            c.r(X,y0,X,yb,BLW[4] if r_ else GLAS[2]); 
            if not r_: c.r(X,y0+1,X,y0+3,GLAS[3]); c.r(X,yb-6,X,yb-1,BLW[2]); c.p(X,yb-6,BLW[4]); c.r(X,y0+6+(i if z else 7-i),X,y0+9+(i if z else 7-i),GLAS[0])
            if i in (1,2): c.r(X,yb-12,X,yb-9,GEEL)
        c.r(x0,y0,x1,y0,BLW[4])
def drempel(c,cx,yb,w=11): c.r(cx-w,yb+1,cx+w-1,yb+2,KEI[0]); c.r(cx-w,yb+3,cx+w-1,yb+4,KEI[2]); c.r(cx-w,yb+5,cx+w-1,yb+5,KEI[4])
def poort(c,cx,yb,h=23,K=WARM):
    """omlijsting van gehouwen stenen met een boog en sluitsteen"""
    for y in range(yb-h-7,yb+1):
        for x in range(cx-13,cx+13):
            j=(yb-h+4)-y; i=x-cx+.5; d=math.hypot(i,j) if j>0 else abs(i)
            if d<12.6 and d>7.4: k=int(math.degrees(math.atan2(max(j,0),i))//26) if j>0 else (y-yb)//5; c.p(x,y,K[4] if d>11.6 else K[2] if (int(math.degrees(math.atan2(j,i)))%26<4 if j>0 else (yb-y)%5==4) else K[0] if i<0 else K[1])
    c.r(cx-3,yb-h-9,cx+2,yb-h-2,K[4]); c.r(cx-2,yb-h-8,cx+1,yb-h-3,K[0]); c.r(cx,yb-h-8,cx+1,yb-h-3,K[1])
def houtbalkon(c,x,y,w,L=TURK):
    """dicht houten balkon zoals in de Calle Jaén: ruitjes, paneeltjes, eigen dakje, klossen eronder"""
    for i in range(-3,w+3):
        q=i%4; [c.p(x+i,y-6+j,TEJA[min(4,(1 if q in(1,2) else 2)+(j>3))]) for j in range(6)]; c.p(x+i,y-7,TEJA[4]); c.p(x+i,y,TEJA[4])
    c.r(x-1,y+1,x+w,y+21,HOUT[4]); c.r(x,y+1,x+w-1,y+20,HOUT[1]); c.r(x,y+1,x+w-1,y+2,HOUT[3])
    n=w//8
    for i in range(n):
        a=x+i*8+(w-n*8)//2; c.r(a+1,y+4,a+6,y+11,L[4]); c.r(a+2,y+4,a+5,y+10,GLAS[2]); c.r(a+2,y+8,a+3,y+10,GLAS[1]); c.r(a+2,y+7,a+5,y+7,L[2]); c.r(a+1,y+14,a+6,y+18,HOUT[3]); c.r(a+2,y+15,a+5,y+17,HOUT[0]); c.r(a+3,y+16,a+4,y+16,HOUT[2])
    c.r(x,y+12,x+w-1,y+12,HOUT[0]); c.r(x+w-2,y+1,x+w-1,y+20,HOUT[2])
    for a in range(x+2,x+w-3,8): c.r(a,y+22,a+3,y+24,HOUT[4]); c.r(a,y+22,a+1,y+23,HOUT[2])
def helling(d,s): return (d+2)//16*2
def golfplaat(c,x0,x1,y,R=TEJA,scheef=.15,h=9):
    """schuin afdak van golfplaat met stenen erop tegen de wind (El Alto)"""
    for x in range(x0,x1+1):
        t=y+helling(x-x0,scheef); q=(x-x0)%4
        for j in range(h): c.p(x,t+j,R[4] if j in(0,h-1) else R[0 if q==1 else 1 if q in(0,2) else 2] if j<h-3 else R[2 if q!=3 else 3])
    for x in (x0,x1): t=y+helling(x-x0,scheef); c.r(x,t,x,t+h-1,R[4])
    for f in (.18,.55,.86): x=int(x0+(x1-x0)*f); t=y+helling(x-x0,scheef); c.r(x-3,t-1,x+3,t+3,KLEI[4]); c.r(x-2,t,x+2,t+2,KLEI[1]); c.r(x-2,t,x+1,t,KLEI[0])
def tank(c,x,y,R=BLW):
    c.r(x+1,y,x+12,y+13,R[4]); c.r(x,y+2,x+13,y+12,R[4]); c.r(x+1,y+3,x+12,y+11,R[1]); c.r(x+2,y+1,x+11,y+2,R[0]); c.r(x+2,y+3,x+3,y+11,R[0]); c.r(x+10,y+3,x+12,y+11,R[2]); c.r(x+1,y+7,x+12,y+7,R[2])
def kruik(c,x,y,R=ROOD):
    c.r(x+1,y+4,x+7,y+10,TEJA[4]); c.r(x+2,y+5,x+6,y+9,TEJA[2]); c.r(x+2,y+5,x+3,y+8,TEJA[1])
    for i in range(9): c.r(x+i,y+(i*3)%4,x+i,y+3,BLAD[1+i%2])
    for i in (1,4,7): c.r(x+i,y+(i%2),x+i+1,y+1+(i%2),R[1])
def trapje(c,x,y0,y1,w=11,links=True):
    """buitentrap langs de gevel, van de grond naar het terras"""
    n=(y1-y0)//5
    for i in range(n):
        y=y1-4-i*5; X=x+i*w//(2*n) if links else x-i*w//(2*n); c.r(X-1,y-1,X+w,y+4,KLEI[4]); c.r(X,y,X+w-1,y+1,WARM[0]); c.r(X,y+2,X+w-1,y+3,WARM[2])
# ---- huizen (80 breed, deur midden op x=40)
def jaen(M=OKER,L=TURK,stand=0,verd=2):
    """huis uit de oude straat: gekleurd pleister, pannendak, houten balkon, lage aanbouw met eigen dak en een muurtje met een struik"""
    H=106 if verd==2 else 82; c=C(80,H); b=H-6; o=0 if verd==2 else -24
    muur(c,3,24,b-30,b,M,3); roof(c,0,b-42,24,10,TEJA,5); schaduw(c,3,20,b-30)
    raam(c,7,b-22,L,False,True,8,10)
    muur(c,18,63,38,b,M,5,0)
    y=14 if verd==2 else 14; roof(c,12,y,57,24,TEJA,14); schaduw(c,18,63,y+26,4)
    c.r(55,y-8,62,y+4,WARM[4]); c.r(56,y-7,61,y+3,WARM[1]); c.r(60,y-7,61,y+3,WARM[2]); c.r(54,y-9,63,y-7,TEJA[4]); c.r(55,y-9,62,y-8,TEJA[1])     # schoorsteen
    if verd==2: houtbalkon(c,24,47,33,L)
    muur(c,66,77,b-17,b,WARM,7); [c.r(64+i,b-21,64+i,b-18,TEJA[[1,1,2,3][i%4]]) for i in range(16)]; c.r(64,b-22,79,b-22,TEJA[4]); c.r(64,b-17,79,b-17,TEJA[4])
    for i in range(12): h_=3+hsh(i,2)%6; c.r(66+i,b-22-h_,66+i,b-22,BLAD[1+(i%3>0)]); c.p(66+i,b-23-h_,BLAD[4]); i%4==1 and c.r(66+i,b-21-h_,67+i,b-20-h_,MAGR[1])
    poort(c,40,b); deur(c,40,b,L,stand); rotsvoet(c,3,78,b,4,7,(27,53)); drempel(c,40,b); return c
def gestapeld(M=ROZE,L=BLW,stand=0):
    """zelf opgebouwd huis: verspringende verdiepingen van baksteen, alleen de voorkant geverfd, dakterras met was, buitentrap, scheef golfplaatdak"""
    H=112; c=C(80,H); b=H-6
    steenmuur(c,6,70,64,b); c.r(4,60,31,63,WARM[4]); c.r(4,60,30,62,WARM[1]); c.r(4,60,30,60,WARM[0])
    muur(c,27,76,12,66,M,9,0,[(66,30,8,8)]); golfplaat(c,22,79,8,TEJA,.13,11); [c.shade(x,19+helling(x-22,0),x,22+helling(x-22,0),[M]) for x in range(27,77)]
    c.r(26,66,77,68,HOUT[4]); c.r(27,67,76,67,HOUT[1]); schaduw(c,30,70,69,3)
    raam(c,37,34,L,True,True); raam(c,57,36,L,False,True,9,11)
    for x,w,R in ((6,7,ROOD),(14,6,OKER),(21,5,TURK)): c.r(x-1,44,x+w,55,R[4]); c.r(x,45,x+w-1,54,R[1]); c.r(x+w-2,45,x+w-1,54,R[2])
    c.r(3,43,27,43,KALK[4]); c.r(3,42,4,60,HOUT[3])
    raam(c,55,b-27,L,False,True,10,12)
    c.r(29,b-30,50,b-27,HOUT[4]); [c.r(x,b-31+(x-29)//11,x,b-28+(x-29)//11,L[1 if x%4<2 else 2]) for x in range(29,51)]; c.r(29,b-27,50,b-27,L[4])
    c.r(29,b-25,50,b,WARM[4]); c.r(30,b-24,49,b,WARM[1]); c.r(30,b-24,31,b,WARM[0]); deur(c,40,b,L,stand,22); rotsvoet(c,6,71,b,8,8,(28,51)); trapje(c,5,64,b+2,12); drempel(c,40,b); return c
def leem(M=WARM,L=ROOD,stand=0):
    """laag leemhuis met ronde hoeken, dik strodak en een ronde broodoven ernaast"""
    H=84; c=C(80,H); b=H-6; T=PLANK
    for y in range(b-20,b+1):                                   # oven
        for x in range(56,80):
            d=math.hypot((x-67.5)/12.5,(y-b+1)/20)
            if d<=1: c.p(x,y,BAKS[4] if d>.92 else TEJA[0 if x+y<136 else 1 if x<74 else 2])
    c.r(63,b-9,72,b-1,DONK[2]); c.r(64,b-11,71,b-10,DONK[2]); c.r(65,b-4,70,b-1,ROOD[1]); c.r(66,b-3,69,b-1,OKER[0]); c.r(70,b-25,74,b-16,BAKS[4]); c.r(71,b-24,73,b-16,TEJA[1])
    muur(c,8,61,36,b,M,11,9)
    for y in range(8,46):                                       # strodak: bol, met rafelige rand
        v=(y-8)/37; hw=8+27*math.sqrt(min(1,v*1.15)); 
        for x in range(80):
            i=x-35+.5
            if abs(i)<=hw and y<=40+(hsh(x,3)%5)-abs(i)/14:
                s=(x+(y//8%2)*2)%8; laag=(y+(s*3)%5)%8; t=(0,1,2,0,1,1,2,1)[s]+(laag>5)+(i>hw-6); c.p(x,y,T[min(3,t)])
    a=c.a[...,3]>0
    for x in range(80):
        for y in range(7,50):
            if a[y,x] and tuple(c.a[y,x,:3]) in [tuple(q) for q in T[:4]] and (not a[y-1,x] or not a[y,max(0,x-1)] or not a[y,min(79,x+1)]): c.p(x,y,T[4])
    for x in range(36): c.a[0:42,36+x]=c.a[0:42,35-x]             # linker en rechter helft gelijk: halveert de tegels
    for x in range(20,52): c.p(x,14,HOUT[3]) if x%4 else c.r(x,13,x,15,HOUT[2])
    schaduw(c,10,60,41,6); raam(c,14,b-26,L,False,True,10,11)
    poort(c,40,b); deur(c,40,b,L,stand); rotsvoet(c,7,62,b,12,7,(27,53)); drempel(c,40,b); return c
# ---- Pokémon Center en Mart
def bol(c,cx,cy,r):
    for y in range(-r-2,r+3):
        for x in range(-r-2,r+3):
            d=math.hypot(x,y)
            if d<=r+1.6: c.p(cx+x,cy+y,WARM[4] if d>r+.5 else DONK[2] if d>r-.6 or abs(y)<1 or 1.8<d<3 and False else ((KALK[0]) if y>0 else ROOD[1] if x+y>-r*.9 else ROOD[0]) if d>2.6 else KALK[0] if d<1.8 else DONK[2])
def center(stand=0):
    """Pokémon Center met de gevel van een La Paz-kerk: gekrulde top met de Poké Ball als roosvenster, bewerkte stenen omlijsting, lage vleugels met rode pannen"""
    W,H=112,112; c=C(W,H); b=H-6; cx=56
    for z in (0,1):                                             # vleugels
        x0,x1=(6,44) if z==0 else (67,105); muur(c,x0,x1,b-36,b,WARM,3+z); X=2 if z==0 else 66; roof(c,X,b-58,44,20,ROOD,12); schaduw(c,x0,x1,b-36,4)
        a=17 if z==0 else 84
        for k in (a,): poortraam(c,k,b-12)
    def hw(y): # halve breedte van de gevel: krullen
        if y<20: return 9*math.sqrt(max(0,1-((20-y)/13)**2))+2
        if y<28: return 11+ (y-20)*.2
        if y<40: return 13+9*(1-math.sqrt(max(0,1-((y-28)/12)**2)))
        return 22
    for y in range(7,b+1):
        w=int(hw(y)); 
        for x in range(-w,w):
            t=0 if x<-w+3 else 2 if x>w-5 else 1; h=hsh((cx+x)//2,y//2,5); t=0 if t==1 and h<3 else 2 if t==1 and h>97 else t; c.p(cx+x,y,WARM[t])
        rand=y<41
        if rand: 
            for i in range(3): c.p(cx-w-1+i-1,y,ROOD[[4,0,1][i]]); c.p(cx+w+1-i,y,ROOD[[4,3,2][i]])
        else: c.p(cx-w-1,y,WARM[4]); c.p(cx+w,y,WARM[4])
    for x in range(cx-11,cx+11): 
        y=next(q for q in range(0,60) if c.a[q,x,3]); c.r(x,y-1,x,y-1,ROOD[4]); c.r(x,y,x,y+1,ROOD[0 if x<cx else 1])
    for s in (-1,1): q=cx+s*18-(s<0); c.r(q-2,34,q+2,43,WARM[4]); c.r(q-1,35,q+1,42,WARM[0]); c.p(q+1,38,WARM[2]); c.r(q-1,31,q+1,34,WARM[4]); c.p(q,32,OKER[0]); c.p(q,33,OKER[1])     # siervazen op de schouders
    bol(c,cx,28,8)
    c.r(cx-22,44,cx+21,51,WARM[4])                              # geweven band
    for x in range(cx-22,cx+22):
        q=(x-cx)%8; c.r(x,45,x,50,ROOD[1]); c.p(x,45,OKER[1]); c.p(x,50,TURK[1]); c.r(x,47-(q in(3,4)),x,48+(q in(3,4)),OKER[0]) if q in(2,3,4,5) else c.p(x,47,TURK[1])
    for i in range(16):                                         # zon in reliëf boven de poort
        g=i*math.pi/8; R=7 if i%2 else 9
        for r_ in range(5,R): c.p(int(cx-.5+r_*math.cos(g)+.5),int(62.5+r_*math.sin(g)),OKER[3] if r_==R-1 else OKER[2])
    for y in range(-5,6):
        for x in range(-5,6):
            d=math.hypot(x+.5,y); d<=5.2 and c.p(cx+x,62+y,OKER[3] if d>4.2 else OKER[0] if x+y<-1 else OKER[1])
    for x in (-3,1): c.r(cx+x,61,cx+x+1,62,OKER[3])
    c.r(cx-2,65,cx+1,65,OKER[3])
    for s in (-1,1):                                            # gedraaide zuilen naast de deur
        q=cx+s*17-(s<0)*1
        for y in range(56,b-6): [c.p(q-2+i,y,WARM[4] if i in(0,4) else WARM[0 if (y+i*s)%5<3 else 2]) for i in range(5)]
        c.r(q-3,54,q+3,56,WARM[4]); c.r(q-2,55,q+2,55,WARM[0]); c.r(q-3,b-7,q+3,b-1,WARM[4]); c.r(q-2,b-6,q+2,b-2,WARM[1])
    poort(c,cx,b,25); schuif(c,cx,b,stand,25); rotsvoet(c,6,106,b,21,8,(37,75)); drempel(c,cx,b,16); return spiegel(c,8)
def poortraam(c,x,yb,w=12,h=15):
    """boograam met tralies"""
    m=x+w//2
    for y in range(yb-h-3,yb+1):
        for i in range(-w//2-2,w//2+2):
            j=(yb-h+w//2)-y; u=i+.5; d=math.hypot(u,j) if j>0 else abs(u)
            if d<w/2+2: c.p(m+i,y,WARM[4] if d>w/2+1 else HOUT[1] if d>w/2 else GLAS[1] if (i+y)%9 in(0,1) and y>yb-h+4 else GLAS[2] if j<=2 else GLAS[3])
    c.r(m-1,yb-h+1,m,yb,HOUT[1]); c.r(m-w//2,yb-6,m+w//2-1,yb-6,HOUT[1]); c.r(m-w//2-2,yb+1,m+w//2+1,yb+3,HOUT[4]); c.r(m-w//2-1,yb+1,m+w//2,yb+2,HOUT[1])
    for i in range(-w//2,w//2): c.p(m+i,yb,BLAD[1+i%2]); c.p(m+i,yb-1,[ROOD[1],BLAD[1],GEEL,BLAD[2]][i%4])
LET=dict(M='10001 11011 10101 10101 10001 10001',A='01110 10001 10001 11111 10001 10001',R='11110 10001 10001 11110 10010 10001',T='11111 00100 00100 00100 00100 00100')
def mart(stand=0):
    """Mart als kleine cholet: getrapte topgevel met zigzagmotief, ronde ramen, luifel en fruitkisten voor de deur"""
    W,H=80,100; c=C(W,H); b=H-6; cx=40
    muur(c,6,73,38,b,WARM,13)
    tr=[(8,12),(14,18),(21,24),(28,30),(35,37)]                 # getrapte top (halve breedte, y)
    for i,(w,y) in enumerate(tr):
        y1=44; c.r(cx-w-1,y-1,cx+w,y1,BLW[4])
    for i,(w,y) in enumerate(tr): c.r(cx-w,y,cx+w-1,44,BLW[1]); c.r(cx-w,y,cx+w-1,y,BLW[0])
    for i,(w,y) in enumerate(tr): c.r(cx-w,y,cx-w+1,44,BLW[0]) if i==4 else None
    for w,y in tr: c.r(cx-w+2,y+3,cx+w-3,y+3,OKER[1]); c.r(cx-w+2,y+3,cx-w+2,min(44,y+8),OKER[1]); c.r(cx+w-3,y+3,cx+w-3,min(44,y+8),OKER[2])
    c.r(cx-3,16,cx+2,20,BLW[4]); c.r(cx-2,17,cx+1,19,OKER[0])
    c.r(cx-18,25,cx+17,37,HOUT[4]); c.r(cx-17,26,cx+16,36,KALK[0]); c.r(cx-17,35,cx+16,36,KALK[2])
    for i,l in enumerate('MART'):
        for j,row in enumerate(LET[l].split()):
            for k,v in enumerate(row):
                if v=='1': c.p(cx-13+i*7+k,28+j,BLW[3])
    c.r(5,45,74,46,WARM[4])
    for x in range(6,74): q=(x-6)%12; h=q if q<6 else 11-q; c.r(x,47,x,54,ROOD[1]); c.r(x,48+h,x,min(54,50+h),OKER[0]); c.p(x,54,ROOD[4])       # zigzag
    for x in range(3,77):                                       # luifel, golvende rand
        q=((x-cx+4)//8)%2; R=KALK if q else BLW; z=2 if (x-cx+4)%8 in(0,7) else 3
        for j in range(10+z): c.p(x,55+j,R[0 if j<2 else 1 if j<7 else 2])
        c.p(x,55+10+z,HOUT[4]); 
    c.r(2,55,2,66,HOUT[4]); c.r(77,55,77,66,HOUT[4]); schaduw(c,6,73,69,3)
    for x in (12,56): poortraam(c,x,b-8,12,13)
    c.r(cx-11,b-27,cx+10,b,WARM[4]); c.r(cx-10,b-26,cx+9,b,WARM[0]); schuif(c,cx,b,stand,24); rotsvoet(c,6,74,b,31,6,(27,53))
    for x,R in ((7,ROOD),(58,OKER)):
        c.r(x,b-6,x+15,b+1,HOUT[4]); c.r(x+1,b-4,x+14,b,PLANK[1]); c.r(x+1,b-2,x+14,b-2,HOUT[2])
        for i in range(4): c.r(x+1+i*4,b-7,x+3+i*4,b-5,R[1]); c.p(x+1+i*4,b-7,R[0])
    drempel(c,cx,b); return spiegel(c,8,((22,24,58,38),(56,b-9,76,b+2)))
def schuifpui(c,cx,yb,stand=0,h=24):
    """nieuwe schuifdeur over een oude ingang heen: licht kozijn, opening van één cel"""
    c.r(cx-15,yb-h-4,cx+15,yb,WARM[4]); c.r(cx-14,yb-h-3,cx+14,yb,WARM[0]); c.r(cx+13,yb-h-3,cx+14,yb,WARM[2]); schuif(c,cx,yb,stand,h); drempel(c,cx,yb,16)
def hutdeur(c,cx,yb,L=ROOD,stand=0): c.r(cx-10,yb-25,cx+9,yb,HOUT[4]); c.r(cx-9,yb-24,cx+8,yb,HOUT[0]); deur(c,cx,yb,L,stand,22); drempel(c,cx,yb)
def voetvoor(o,yb,x0,x1,seed,vrij):
    """oude grijze stoeprand met afgesneden hoeken vervangen door muur + rotsvoet; koel wit wordt leem"""
    a=o.a; kl=[tuple(int(v) for v in q[:3]) for q in KALK]
    for i in range(4):
        m=(a[...,:3]==np.array(kl[i])).all(2); m[:55]=False; a[m,:3]=WARM[[0,1,2,3][i]][:3]
    for x in range(x0,x1+1): o.r(x,yb-13,x,yb,WARM[0 if x<x0+2 else 2 if x>x1-5 else 1])
    o.r(x0-1,yb-13,x0-1,yb,WARM[4]); o.r(x1+1,yb-13,x1+1,yb,WARM[4]); rotsvoet(o,x0,x1,yb,seed,8,vrij); return o
for n_ in ('jaen','gestapeld','leem','center','mart'):           # beschermd: hun tegels worden niet met andere samengevoegd
    def om(f): return lambda *a,**k:(lambda o:(setattr(o,'merk','zacht'),o)[1])(f(*a,**k))
    globals()[n_]=om(globals()[n_])
SET=dict(jaen_oker=lambda s=0:jaen(OKER,TURK,s),jaen_blauw=lambda s=0:jaen(TURK,ROOD,s),jaen_laag=lambda s=0:jaen(ROZE,TURK,s,1),stapel_roze=lambda s=0:gestapeld(ROZE,BLW,s),stapel_oker=lambda s=0:gestapeld(OKER,TURK,s),leem=lambda s=0:leem(WARM,TURK,s),center=center,mart=mart)
if __name__=='__main__':
    import sys
    from PIL import Image
    g=Image.open(REPO+'docs/concept/kaarten/lacaltura/r4/rand.png').convert('RGB') if 'REPO' in globals() else None
    o=[f() for f in SET.values()]; W=sum(q.w+14 for q in o)+14; im=Image.new('RGB',(W,130),(224,200,120)); x=14
    for q in o: a=Image.fromarray(q.a.astype('uint8'),'RGBA'); im.paste(a,(x,122-q.h),a); x+=q.w+14
    m=W//2; r=[im.crop((0,0,sum(q.w+14 for q in o[:4])+7,130)),im.crop((sum(q.w+14 for q in o[:4])+7,0,W,130))]
    v=Image.new('RGB',(max(q.width for q in r)*4,1040),(224,200,120)); v.paste(r[0].resize((r[0].width*4,520),0),(0,0)); v.paste(r[1].resize((r[1].width*4,520),0),(0,520)); v.save(sys.argv[1])
