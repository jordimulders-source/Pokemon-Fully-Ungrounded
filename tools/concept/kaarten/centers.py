"""Pokémon Centers in de eigen Sielo-stijl: python3 tools/concept/kaarten/centers.py"""
from eigen import *
from ref import R as REPO
from PIL import ImageDraw, ImageFont
RIET=hx('f8e8a0','e0c070','b89048','886038','483028'); SNEEUW=hx('ffffff','e8f0f8','c0d8f0','90b0d8','485890')
W1=hx('d8fff8','88e8e8','40c0d8','2890c0','285898'); ZOUTR=hx('ffffff','f0f0f8','d0d8e8','a8b0d0','606890')
PUNA=hx('f8e8a0','e0c878','c0a058','987840','605038'); PLANK=hx('f0c890','d09860','a87048','784838','402430')
IJZER=hx('d0d8e8','98a0b8','687090','484868','282848')
def deur(c,cx,yb,hw=11,h=24,F=BLW):
    """glazen schuifdeur: hét herkenningspunt, in elk Center gelijk"""
    c.r(cx-hw-1,yb-h,cx+hw+1,yb,F[4]); c.r(cx-hw,yb-h+1,cx+hw,yb-1,GLAS[1])
    for j in range(1,h):
        for i in range(-hw,hw+1):
            if (i+j)%17 in(2,3,4): c.p(cx+i,yb-h+j,GLAS[0])
            elif j>h-7: c.p(cx+i,yb-h+j,GLAS[2])
    c.r(cx-hw,yb-h+1,cx+hw,yb-h+2,GLAS[3]); c.r(cx,yb-h+1,cx,yb-1,F[3]); c.r(cx-hw,yb-h//2,cx+hw,yb-h//2,F[2]); c.r(cx-hw-1,yb,cx+hw+1,yb+1,STEEN[0])
def luifel(c,x0,x1,y,h=8,s=5):
    m=(x0+x1)//2
    for j in range(h):
        for i in range(x0-j//3,x1+1+j//3):
            q=((i-m+s*20+s//2)//s)%2; f=j>h-3; c.p(i,y+j,(ROOD[2] if f else ROOD[0] if j<1 else ROOD[1]) if q else (KALK[2] if f else WIT))
    c.r(x0,y-1,x1,y-1,ROOD[4]); c.r(x0-h//3,y+h,x1+h//3,y+h,ROOD[4])
def riet(c,x,y,w,h,R,inset,laag=9,bol=0):
    """rieten/bladdak: lagen strengen met rafelrand"""
    rr=random.Random(w*h); n=[rr.random() for _ in range(w+4)]
    for i in range(w):
        e=abs(i-w/2+.5)/(w/2); top=int(bol*e*e); 
        for j in range(top,h+int(n[i]*4)):
            k=max(0,int(inset*(1-j/(h*.8))))
            if i<k or i>=w-k: continue
            jj=(j+int(n[i]*3)-top); q=jj%laag; t=1 if n[(i+jj//laag*7)%w]>.55 else 2
            if q>=laag-2: t=3
            if q==0: t=0 if n[i]>.4 else 1
            if i-k<4 and t>0: t-=1
            if w-k-i<6: t=min(3,t+1)
            c.p(x+i,y+j,R[t])
def planken(c,x,y,w,h,R=PLANK,b=6):
    for i in range(w):
        for j in range(h):
            q=i%b; t=0 if q==0 else 3 if q==b-1 else 1; 
            if (j*3+i//b*11)%17==0 and 1<q<b-1: t=2
            if j<3: t=min(4,t+2)
            c.p(x+i,y+j,R[t])
    c.r(x-1,y,x-1,y+h-1,R[4]); c.r(x+w,y,x+w,y+h-1,R[4])
def raam(c,x,y,w=10,h=11,F=ROOD,licht=False):
    G=[(255,248,200),(255,224,120),(248,184,80),(224,136,64),GLAS[4]] if licht else GLAS
    c.r(x-1,y-1,x+w,y+h,F[4]); c.r(x,y,x+w-1,y+h-1,G[1])
    for j in range(h):
        for i in range(w):
            if j<2: c.p(x+i,y+j,G[3])
            elif (i+j)%13 in(4,5): c.p(x+i,y+j,G[0])
            elif i+j>w+h-9: c.p(x+i,y+j,G[2])
    c.r(x+w//2,y,x+w//2,y+h-1,F[2]); c.r(x,y+h//2,x+w-1,y+h//2,F[2]); c.r(x-1,y+h,x+w,y+h+1,F[4]); c.r(x-1,y+h,x+w,y+h,F[1])
def boog(c,cx,yb,hw,h,vul=None):
    for j in range(h+1):
        k=hw if j>=hw else int(math.sqrt(max(0,hw*hw-(hw-j)**2)))
        c.r(cx-k-2,yb-h+j-1,cx+k+2,yb-h+j-1,KALK[0]) if j<hw else (c.r(cx-k-2,yb-h+j,cx-k-1,yb-h+j,KALK[0]),c.r(cx+k+1,yb-h+j,cx+k+2,yb-h+j,KALK[3]))
    for j in range(h+1):
        k=hw if j>=hw else int(math.sqrt(max(0,hw*hw-(hw-j)**2))); c.r(cx-k,yb-h+j,cx+k,yb-h+j,KALK[4])
        if k>1: c.r(cx-k+1,yb-h+j,cx+k-1,yb-h+j,STEEN[3] if j<hw+4 else STEEN[2])
# ---------------------------------------------------------------- ontwerpen
def dorp():
    """klein: één deur, puntgevel"""
    c=C(48,64); wall(c,3,34,42,29,KALK,4); roof(c,1,16,46,21,ROOD,6); g=C(48,64)
    for j in range(36):
        k=min(17,int(3+j*.75)); 
        for i in range(-k,k+1): g.p(24+i,3+j,KALK[0] if i<-k+2 else KALK[2] if i>k-3 else KALK[1])
    g.outline(KALK[4]); c.at(g,0,0)
    for j in range(1,20):
        k=min(17,int(3+j*.75))
        for d in (0,1): c.p(24-k-1+d,2+j,ROOD[1]); c.p(24+k+1-d,2+j,ROOD[2])
    ball(c,24,17,7); weave(c,8,28,33); luifel(c,14,34,38,6,3); deur(c,24,62,8,17); 
    for x in (7,41): c.r(x-3,54,x+3,61,KLEI[4]); c.r(x-2,55,x+2,60,KLEI[1]); c.r(x+1,55,x+2,60,KLEI[2]); [c.p(x+i,52+abs(i)%2,q) for i,q in ((-3,MAG),(-1,GEEL),(1,MAG),(3,WIT))]; c.r(x-2,53,x+2,53,BLAD[2])
    return c
def missie():
    """middel: het Center uit de eerste proef"""
    return center()
def hoogland():
    """middel: Inca-steen, rieten dak, trapeziumpoort"""
    c=C(80,80); H_=36; y0=43
    c.r(4,y0,75,79,STEEN[2]); rr=random.Random(3); y=y0; k=0
    for hh in (9,8,10,9):
        x=4-rr.randrange(0,8)
        while x<76:
            w=rr.choice([9,11,13,15]); a,b=max(4,x),min(75,x+w-1)
            if b>=a:
                q=rr.choice([1,1,2]); c.r(a,y,b,y+hh-1,STEEN[q]); c.r(a,y,b,y,STEEN[q-1]); c.r(a,y,a,y+hh-2,STEEN[q-1]); c.r(a,y+hh-2,b,y+hh-2,STEEN[q+1]); c.r(a,y+hh-1,b,y+hh-1,STEEN[4]); c.r(b,y,b,y+hh-1,STEEN[4])
            x+=w
        y+=hh
    c.r(4,y0,75,y0+4,STEEN[4]); c.r(3,y0,3,79,STEEN[4]); c.r(76,y0,76,79,STEEN[4])
    riet(c,1,8,78,36,RIET,9,9); c.outline(RIET[4])
    for i in range(8,72): c.r(i,4,i,9,RIET[1] if i%8<5 else RIET[2]); c.p(i,3,RIET[4]); c.p(i,4,RIET[0]); c.p(i,10,RIET[4])
    for x in (18,40,61): # touwen over de nok
        c.r(x-1,3,x+1,11,ROOD[2]); c.r(x-1,3,x-1,11,ROOD[1]); c.p(x,2,ROOD[4])
    # schild met bal aan geweven doek
    c.r(27,15,53,47,ROOD[4]); c.r(28,16,52,46,ROOD[2]); c.r(28,16,29,46,ROOD[1]); weave(c,28,16,25); weave(c,28,39,25); ball(c,40,31,7)
    for i in range(28,53,3): c.r(i,47,i,49,GEEL)
    # poort
    for j in range(27):
        k=11+j*3//27; c.r(40-k-3,53+j,40+k+3,53+j,STEEN[4]); c.r(40-k-2,53+j,40-k-1,53+j,STEEN[0]); c.r(40+k+1,53+j,40+k+2,53+j,STEEN[1])
    c.r(25,50,55,54,STEEN[4]); c.r(26,51,54,53,STEEN[0]); deur(c,40,78,10,23)
    for x in (12,60): raam(c,x,56,8,10,HOUT)
    return c
def jungle():
    """middel: paalwoning met bladdak en trap"""
    W=96;c=C(W,104); 
    for x in (8,26,64,82):
        c.r(x,72,x+6,102,HOUT[4]); c.r(x+1,72,x+5,101,HOUT[2]); c.r(x+1,72,x+2,101,HOUT[1])
        for y in (78,90): c.r(x,y,x+6,y+1,RIET[1]); c.r(x,y+2,x+6,y+2,HOUT[4])
    for y in range(76,98): # donker onder de vloer
        for x in range(9,88):
            if not c.a[y,x,3] and y<84: c.p(x,y,HOUT[4])
    planken(c,10,42,76,30,PLANK,6)
    c.r(2,70,93,78,HOUT[4]); c.r(3,71,92,74,PLANK[1]); c.r(3,71,92,71,PLANK[0]); c.r(3,75,92,77,PLANK[3])
    for x in range(8,92,9): c.r(x,72,x,77,PLANK[4])
    for x0,x1 in ((3,33),(62,92)): # leuning
        c.r(x0,60,x1,62,HOUT[4]); c.r(x0,60,x1,61,PLANK[0]); 
        for x in range(x0,x1+1,5): c.r(x,62,x+1,70,PLANK[2]); c.r(x+2,62,x+2,70,HOUT[4])
    raam(c,16,47,11,11,TURK); raam(c,69,47,11,11,TURK)
    riet(c,0,8,96,36,BLAD,13,8,8)
    b=c.a[...,3]>0
    for i in range(16,80): # nok
        d=int(8*((i-48)/48)**2); c.r(i,5+d,i,9+d,HOUT[1] if i%10<8 else HOUT[3]); c.p(i,4+d,HOUT[4]); c.p(i,10+d,HOUT[4])
    c.r(31,17,65,41,HOUT[4]); c.r(32,18,64,40,PLANK[1]); c.r(32,18,64,18,PLANK[0]); c.r(32,29,64,29,PLANK[3]); c.r(32,39,64,40,PLANK[3]); ball(c,48,29,9)
    for x in (36,59): c.r(x,10,x,17,RIET[1]); c.r(x+1,10,x+1,17,HOUT[4])
    luifel(c,34,62,44,6); deur(c,48,71,11,20)
    for q in range(5): # trap
        y=73+q*6; c.r(34-q//2,y,62+q//2,y+5,HOUT[4]); c.r(35-q//2,y,61+q//2,y+3,PLANK[1]); c.r(35-q//2,y,61+q//2,y,PLANK[0]); c.r(35-q//2,y+3,61+q//2,y+3,PLANK[2])
    for x,n in ((5,14),(11,8),(86,16),(92,9),(80,6)): # lianen
        for j in range(n): c.p(x+(j//4)%2,46+j,BLAD[2]); (j%4==1) and (c.p(x+1,46+j,BLAD[1]),c.p(x-1,46+j,BLAD[3]))
        c.r(x,46+n,x+1,47+n,MAG)
    c.outline(BLAD[4]); return c
def stad():
    """groot: twee verdiepingen, galerij en toren"""
    W=128;c=C(W,136); wall(c,3,62,W-6,73,KALK,12); roof(c,1,38,W-2,26,ROOD,7)
    c.r(3,98,W-4,103,KALK[4]); c.r(3,99,W-4,100,KALK[0]); c.r(3,101,W-4,102,KALK[2])
    for x in (14,34,84,104): raam(c,x,74,10,16,BLW); c.r(x-4,74,x-2,90,ROOD[1]); c.r(x+11,74,x+13,90,ROOD[1]); [ (c.r(x-4,y,x-2,y,ROOD[3]),c.r(x+11,y,x+13,y,ROOD[3])) for y in range(75,90,2)]
    for x in (19,39,89,109): boog(c,x,127,7,21)
    for x in (19,109): raam(c,x-4,111,8,9,TURK)
    for x in (39,89): c.r(x-5,117,x+5,120,HOUT[1]); c.r(x-5,121,x+5,121,HOUT[4]); c.r(x-4,122,x-4,126,HOUT[3]); c.r(x+4,122,x+4,126,HOUT[3])
    # toren
    t=C(W,136); wall(t,45,34,38,101,KALK,21); c.at(t,0,0)
    prof=[3,6,8,9,10,10,10,10,11,13,16,18,19,19,19,19,19,19,19]
    g=C(W,136)
    for j,k in enumerate(prof+[19]*18): 
        for i in range(-k,k+1): g.p(64+i,5+j,KALK[0] if i<-k+2 else KALK[2] if i>k-3 else KALK[1])
    g.outline(KALK[4]); c.at(g,0,0)
    for j in range(1,len(prof)):
        for d in range(min(prof[j-1],prof[j]),prof[j]+1): c.p(64-d,5+j,ROOD[1]); c.p(64+d,5+j,ROOD[2])
    c.r(63,0,64,4,GEEL); c.r(61,1,66,2,GEEL)
    for j in range(9): # klokraam
        k=min(4,2+j); c.r(64-k,9+j,64+k,9+j,KALK[4])
    c.r(62,11,66,14,OKER[1]); c.r(61,15,67,15,OKER[2]); c.p(64,16,OKER[3])
    ball(c,64,34,12); weave(c,46,50,37)
    raam(c,53,65,9,18,BLW); raam(c,67,65,9,18,BLW); c.r(46,85,82,87,HOUT[4]); c.r(46,85,82,86,IJZER[1])
    for x in range(47,82,3): c.r(x,87,x,93,IJZER[3])
    c.r(45,93,83,96,KALK[4]); c.r(46,94,82,95,KALK[0])
    for x in range(47,82,2): c.p(x,92,BLAD[1+(x//2)%2]); (x%6==5) and c.p(x,91,MAG)
    luifel(c,46,82,103,9,5); deur(c,64,134,14,22); 
    return c
def koepel():
    """groot: het gebouw ís een Poké Ball"""
    W=112;c=C(W,104); cx=56; cy=58; rx,ry=53,52
    for y in range(4,103):
        for x in range(W):
            nx=(x-cx+.5)/rx; ny=(y-cy)/ry if y<=cy else (y-cy)/86
            d=nx*nx+ny*ny
            if d>1: continue
            nz=math.sqrt(1-d); l=-.5*nx-.6*ny+.62*nz
            if y<cy-4:
                R=ROOD; t=1 if l>.62 else 2 if l>.18 else 3
                if ((nx+.38)/.2)**2+((ny+.5)/.17)**2<1: t=0
                # gebogen dakpannen: ribben en rijen volgen de bol
                u=nx/max(.05,math.sqrt(max(.0025,1-ny*ny))); rib=math.asin(max(-1,min(1,u)))*11; row=math.asin(max(-1,min(1,-ny)))*14
                if min(abs(rib-7),abs(rib+7))<.22 and t<3: t+=1
                elif 7<row<7.35 and t<3: t+=1
            elif y<=cy+3: R=KALK; t=4
            else:
                R=KALK; q=nx+(y-cy)*.004; t=0 if q<-.74 else 1 if q<.62 else 2 if q<.92 else 3
                if y<cy+7: t=min(3,t+2)
            c.p(x,y,R[t])
    c.r(5,96,106,102,STEEN[4])
    for x in range(6,106,9): c.r(x,97,x+7,101,STEEN[1]); c.r(x,97,x+7,97,STEEN[0]); c.r(x,100,x+7,101,STEEN[2])
    c.outline(KALK[4])
    # knop = rond raam
    for y in range(-14,15):
        for x in range(-14,15):
            d=math.hypot(x,y)
            if d<=14.3: c.p(cx+x,cy+y,KALK[4] if d>13 else WIT if d>10 and x+y<4 else KALK[2] if d>10 else KALK[4] if d>9 else GLAS[0] if (x-y)%15 in(3,4,5) and y<4 else GLAS[1] if y<2 else GLAS[2])
    luifel(c,41,71,73,6,5); deur(c,56,101,13,22)
    for x in (13,29,75,91): # patrijspoorten
        for y in range(-6,7):
            for i in range(-6,7):
                d=math.hypot(i,y)
                if d<=6.3: c.p(x+4+i,80+y,ROOD[4] if d>5.3 else ROOD[1] if d>4.2 else GLAS[0] if i-y==1 or i-y==2 else GLAS[1] if y<1 else GLAS[2])
    return c
def sneeuw():
    """middel: steile berghut met schoorsteen"""
    W=96;c=C(W,104); cx=48
    c.r(70,10,81,48,STEEN[4]); c.r(71,12,80,48,STEEN[2]); 
    for y in range(12,48,6): c.r(71,y+5,80,y+5,STEEN[4]); c.r(74+(y//6%2)*3,y,74+(y//6%2)*3,y+5,STEEN[4]); c.r(71,y,72,y+4,STEEN[1])
    c.r(68,7,83,12,SNEEUW[4]); c.r(69,7,82,11,SNEEUW[0]); c.r(69,10,82,11,SNEEUW[2])
    f=C(W,104)
    for y in range(10,103):
        k=int((y-10)*.46)+2
        for x in range(max(-k,-42),min(k,42)+1): 
            q=(y-10)%7; t=0 if q==0 else 3 if q==6 else 1
            if t==1 and (x*3+y//7*19)%31<2: t=2
            f.p(cx+x,y,PLANK[t])
    c.at(f,0,0)
    # daklijsten met sneeuw
    for y in range(3,96):
        k=int((y-3)*.46); dik=13
        rag=[0,1,2,1,0,2,3,1][y%8]
        for i in range(dik+3):
            for s in (-1,1):
                x=cx+s*(k-dik//2+i)
                if i<dik-1 and s*(x-cx)<0: continue
                if i>=dik+2: q=SNEEUW[4]
                elif i<3: q=HOUT[4] if i==0 else ROOD[2] if s<0 else ROOD[3]
                elif i==3 or i-3<=rag//2: q=SNEEUW[3]
                else: q=SNEEUW[0] if (s<0 and i>5) else SNEEUW[1] if s<0 or i>9 else SNEEUW[2]
                c.p(x,y,q)
    c.r(cx-5,1,cx+5,5,SNEEUW[0]); c.r(cx+2,3,cx+5,5,SNEEUW[2]); c.outline(SNEEUW[4])
    ball(c,cx,38,8); raam(c,cx-18,55,9,12,ROOD,True); raam(c,cx+10,55,9,12,ROOD,True); raam(c,cx-4,52,9,13,ROOD,True)
    c.r(cx-30,69,cx+30,72,HOUT[4]); c.r(cx-29,69,cx+29,70,PLANK[0]); 
    for i in range(-28,29,5): c.r(cx+i,72,cx+i+1,75,SNEEUW[0]); c.p(cx+i,76,SNEEUW[2])
    c.r(cx-30,67,cx+30,69,SNEEUW[0]); c.r(cx-30,66,cx+30,66,SNEEUW[4]) if 0 else None
    luifel(c,cx-15,cx+15,74,6,3); deur(c,cx,102,12,22)
    for s in (-1,1): x=cx+s*24; raam(c,x-4,82,9,10,ROOD,True)
    c.r(4,95,cx-14,102,STEEN[4]); c.r(cx+14,95,91,102,STEEN[4])
    for a,b in ((5,cx-15),(cx+15,90)):
        for x in range(a,b,8): c.r(x,97,min(b,x+6),101,STEEN[1]); c.r(x,100,min(b,x+6),101,STEEN[2])
        c.r(a,93,b,96,SNEEUW[0]); c.r(a,96,b,96,SNEEUW[2])
    return c
def wagon():
    """klein: oude treinwagon op de zoutvlakte"""
    W=96;c=C(W,72)
    # rails
    for x in range(0,W,9): c.r(x,65,x+5,71,HOUT[4]); c.r(x,65,x+4,70,HOUT[2]); c.r(x,65,x+4,65,HOUT[1])
    c.r(0,66,W-1,68,IJZER[4]); c.r(0,66,W-1,66,IJZER[0])
    # bak
    c.r(3,24,92,59,ROOD[4]); c.r(4,25,91,56,ROOD[1]); 
    for x in range(4,92):
        if x%8==0: c.r(x,25,x,56,ROOD[2])
        if x%8==1: c.r(x,25,x,56,ROOD[0])
    c.r(4,25,91,28,ROOD[3]); c.r(4,44,91,48,KALK[1]); c.r(4,44,91,44,KALK[0]); c.r(4,48,91,48,KALK[3]); c.r(4,57,91,59,IJZER[3]); c.r(4,57,91,57,IJZER[1])
    for x,y in ((10,53),(26,51),(71,53),(85,54),(12,31),(88,33)): c.r(x,y,x+2,y+1,OKER[3]); c.p(x+1,y+2,HOUT[2])
    # bol dak
    for i in range(94):
        e=abs(i-46.5)/47; top=int(6+10*e**4); c.p(1+i,top-1,IJZER[4])
        for y in range(top,24): t=0 if y<top+2 else 1 if y<18 else 2 if y<22 else 3; c.p(1+i,y,IJZER[min(4,t+(1 if i>78 and t<3 else 0)+(1 if i%16==15 and t<3 else 0))])
        c.p(1+i,24,IJZER[4])
    for x in (20,72): c.r(x-4,2,x+4,7,IJZER[4]); c.r(x-3,3,x+3,6,IJZER[2]); c.r(x-3,3,x+3,3,IJZER[0])
    for x in (9,23,64,78): raam(c,x,30,9,11,HOUT)
    ball(c,48,14,9); luifel(c,34,62,27,6,5); deur(c,48,58,12,24)
    # wielen
    for x in (14,29,67,82):
        for y in range(-6,7):
            for i in range(-6,7):
                d=math.hypot(i,y)
                if d<=6.4: c.p(x+i,61+y,IJZER[4] if d>5.3 else IJZER[1] if d>3.8 else IJZER[3] if d>1.6 and i and y else IJZER[0])
    for q in range(2): c.r(36-q*2,60+q*5,60+q*2,65+q*5,HOUT[4]); c.r(37-q*2,60+q*5,59+q*2,63+q*5,PLANK[1]); c.r(37-q*2,60+q*5,59+q*2,60+q*5,PLANK[0])
    return c
def schip():
    """groot: drijvend Center met zeil"""
    W=128;c=C(W,128)
    # mast en zeil
    c.r(91,2,95,84,HOUT[4]); c.r(92,2,94,84,HOUT[1]); c.r(94,2,94,84,HOUT[3])
    s=C(W,128)
    for y in range(8,56):
        a=62-int(3*math.sin((y-8)/48*math.pi)); b=122+int(4*math.sin((y-8)/48*math.pi))
        for x in range(a,b): 
            q=((x-62)//10)%2; e=(x-a)/(b-a); t=1 if e<.62 else 2
            if y<11: t=min(3,t+1)
            s.p(x,y,(ROOD if q else KALK)[t if q else (1 if t==1 else 2 if t==2 else 3)])
    s.outline(KALK[4]); c.at(s,0,0); c.r(58,5,126,8,HOUT[4]); c.r(59,6,125,6,HOUT[1]); c.r(58,55,126,58,HOUT[4]); c.r(59,56,125,56,HOUT[1]); ball(c,93,32,14)
    for j in range(5): c.r(96,j,96+12-abs(j-2)*2-(3 if j==2 else 0),j,ROOD[1 if j<3 else 2])
    c.outline(KALK[4])
    # romp
    for y in range(88,122):
        j=y-88; l=3+int((j/33)**2*16); r_=124-int((j/33)**2*12); 
        if j<4: l-=2; r_+=1
        for x in range(l,r_+1):
            t=1 if j%8<5 else 2 if j%8<7 else 4
            q=PLANK[t]
            if 3<=j<9: q=TURK[1 if j<5 else 2]
            if j<2: q=PLANK[0]
            if j==2 or j==9: q=HOUT[4]
            if x>r_-10 and t<3 and q in PLANK: q=PLANK[t+1]
            if (x*7+j//8*23)%41==0 and q in PLANK: q=PLANK[3]
            c.p(x,y,q)
        c.p(l-1,y,HOUT[4]); c.p(r_+1,y,HOUT[4])
    # kajuit = Center
    wall(c,10,58,70,31,KALK,9); roof(c,7,34,76,25,ROOD,7)
    g=C(W,128); prof=[4,7,9,10,11,11,11,12,14,16,17,17,17]
    for j,k in enumerate(prof+[17]*15):
        for i in range(-k,k+1): g.p(45+i,29+j,KALK[0] if i<-k+2 else KALK[2] if i>k-3 else KALK[1])
    g.outline(KALK[4]); c.at(g,0,0)
    for j in range(1,len(prof)):
        for d in range(min(prof[j-1],prof[j]),prof[j]+1): c.p(45-d,29+j,ROOD[1]); c.p(45+d,29+j,ROOD[2])
    ball(c,45,42,7); weave(c,29,51,33); luifel(c,30,60,60,6,5); deur(c,45,87,12,21); raam(c,15,68,10,11,ROOD); raam(c,66,68,10,11,ROOD)
    # reling
    for a,b in ((3,29),(61,122)):
        c.r(a,79,b,81,HOUT[4]); c.r(a,79,b,80,PLANK[0])
        for x in range(a+1,b,6): c.r(x,81,x+1,88,PLANK[1]); c.r(x+2,81,x+2,88,HOUT[4])
    for x in (18,108): # reddingsboeien
        for y in range(-5,6):
            for i in range(-5,6):
                d=math.hypot(i,y)
                if 2.2<d<=5.4: c.p(x+i,101+y,ROOD[4] if d>4.8 else ROOD[1] if (i>0)==(y>0) else WIT)
    # loopplank
    for q in range(40): c.r(33,88+q,57,88+q,HOUT[4] if q%6==5 else PLANK[0] if q%6==0 else PLANK[1]); c.p(33,88+q,HOUT[4]); c.p(57,88+q,HOUT[4]); c.p(34,88+q,PLANK[2]); c.p(56,88+q,PLANK[2])
    return c
# ---------------------------------------------------------------- vel
def grond(w,h,R,seed=1):
    c=C(w,h); c.r(0,0,w-1,h-1,R[1]); rr=random.Random(seed)
    for _ in range(w*h//170):
        x,y=rr.randrange(w),rr.randrange(h)
        for dx,dy,q in ((0,1,2),(1,2,2),(2,1,2),(3,0,2),(1,1,0)): c.p(x+dx,y+dy,R[q])
    return c
def keien(c,x0,y0,x1,y1,R=PAD):
    for y in range(max(0,y0),min(c.h,y1+1)):
        for x in range(max(0,x0),min(c.w,x1+1)):
            row=y//8; o=(x+(row%2)*8); i,j=o%16,y%8; v=((o//16%2)*3+(row%4)*2)%5; t=3 if j==7 or i==15 else 0 if j==0 or i==0 else 2 if v==0 else 1
            if x in(x0,x1) or y in(y0,y1): t=3
            c.p(x,y,R[t])
def zee(c,y0):
    for y in range(y0,c.h):
        for x in range(c.w):
            q=W1[2]
            for px,py,L in ((3,4,9),(19,10,7),(9,19,11),(26,25,6)):
                u=(x-px)%32; v=(y-py-(u//4==1))%32
                if v==0 and u<L: q=W1[1]
                if v==1 and 1<u<L-1: q=W1[3]
            c.p(x,y,q)
def speler(k):
    """echte Emerald-spelersprite, voor de schaal"""
    im=Image.open(REPO+f'graphics/object_events/pics/people/{k}/walking.png'); a=np.array(im)[:32,:16]; p=np.array(im.getpalette()).reshape(-1,3); c=C(16,32)
    for y in range(32):
        for x in range(16):
            if a[y,x]: c.p(x,y,tuple(int(v) for v in p[a[y,x]]))
    return c
def voet(c,o,x,y,R,rij=26):
    """slagschaduw die de vorm van het gebouw volgt (rechtsonder)"""
    al=o.a[...,3]>0; onder=np.flatnonzero(al.any(1))[-1]; m=np.zeros((c.h+80,c.w+80),bool)
    for d in range(1,7):
        q=al.copy(); q[:max(0,onder-rij)]=False; yy,xx=np.nonzero(q); m[np.clip(yy+y+min(d,4),0,c.h+79),np.clip(xx+x+d,0,c.w+79)]=True
    mp={t[i]:t[i+1] for t in R for i in range(3)}
    for yy,xx in zip(*np.nonzero(m[:c.h,:c.w])):
        v=tuple(int(a) for a in c.a[yy,xx,:3])
        if v in mp: c.p(xx,yy,mp[v])
def plaat(o,soort,k):
    w,h=176,184; R={'gras':GRAS,'puna':PUNA,'sneeuw':SNEEUW,'zout':ZOUTR,'zee':GRAS}[soort]; c=grond(w,h,R,o.w); x=(w-o.w)//2; b=158
    B2=BLAD if soort!='sneeuw' else hx('ffffff','c8e8f0','78b0b8','387880','183c50'); tr=tree(1,MAG if soort=='gras' else None,R=B2)
    dx={'dorp':36,'schip':47}.get(k,o.w//2)
    if soort=='zee':
        zee(c,0); keien(c,0,174,w-1,h-1); c.r(0,171,w-1,173,PAD[4]); b=173; voet(c,o,x,b+4-o.h,[W1],60)
    else: 
        P_={'puna':PAD,'sneeuw':hx('f0f0ff','d0d0e8','b0b0d0','8888b0','585880'),'zout':ZOUTR,'gras':PAD}[soort]
        if soort!='zout': keien(c,x+dx-16,b+1,x+dx+15,h+8,P_); keien(c,-2,170,w+1,h+8,P_)
        if soort!='zout': c.r(x+dx-15,170,x+dx+14,170,P_[1])
        voet(c,o,x,b+1-o.h,[R,PAD,P_])
        if soort=='gras':
            for tx in ((2,140) if o.w<100 else ()): c.at(tr,tx,b-50)
            if k=='jungle':
                pa=palm(2); c.at(pa,-6,b-70); c.at(pa,w-42,b-66)
        if soort=='puna': c.at(tree(1,None,R=hx('d8e088','a8b058','788848','506040','303830')),6,b-46)
        if soort=='sneeuw': c.at(tr,0,b-46); c.at(tr,146,b-50)
        if soort=='gras':
            for q,(fx,fy) in enumerate(((8,160),(160,158),(30,20),(150,14))): c.at(bush(q,[MAG,GEEL,WIT,None][q]),fx-4,fy-6) if q<2 else flowers(c,fx,fy)
    c.at(o,x,b+1-o.h) if soort!='zee' else c.at(o,x,b+4-o.h)
    c.at(speler('brendan' if o.w%32 else 'may'),min(w-20,x+dx+22) if k!='zee' else x+dx+20,b-6 if soort!='zee' else 150); return c
LIJST=[('Dorpje','klein',dorp,'gras'),('Treinwagon','klein',wagon,'zout'),('Missiepost','middel',missie,'gras'),('Hoogland','middel',hoogland,'puna'),('Paalwoning','middel',jungle,'gras'),('Berghut','middel',sneeuw,'sneeuw'),('Schip','groot',schip,'zee'),('Grote stad','groot',stad,'gras'),('Bolgebouw','groot',koepel,'gras')]
if __name__=='__main__':
    UIT=REPO+'docs/concept/kaarten/proto2/'; S=3; PW,PH=176,184; G=8; T=22
    v=Image.new('RGB',((PW*3+G*4)*S,((PH+T)*3+G)*S),(32,30,48)); d=ImageDraw.Draw(v); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
    for i,(n,m,fn,s) in enumerate(LIJST):
        o=fn(); c=plaat(o,s,fn.__name__); x=G+(i%3)*(PW+G); y=T+(i//3)*(PH+T)
        v.paste(Image.fromarray(c.a).convert('RGB').resize((PW*S,PH*S),0),(x*S,y*S)); d.text((x*S,(y-14)*S),f'{i+1}. {n}',font=f,fill=(248,240,216)); 
        t=f'{m}, {-(-o.w//16)} tegels breed'; d.text(((x+PW)*S-d.textlength(t,font=f2),(y-13)*S+4),t,font=f2,fill=(176,170,200))
        k=len({tuple(q) for q in o.a[o.a[...,3]>0][:,:3].tolist()}); print(n,o.w,o.h,k,'kleuren')
    v.save(UIT+'pokemon_centers.png')
