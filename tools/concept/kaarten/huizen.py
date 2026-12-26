"""Huizen, Pokémon Center en Mart voor La Caltura (25 dec): vormen naar La Paz (Calle Jaén, gestapelde baksteen, San Francisco, cholets),
met een voet van dezelfde rots als de kloof. Elke deur heeft vier standen (0 dicht .. 3 open) voor de deuranimatie van de game (16x32 px, één cel breed)."""
import math,random
from sielo import *
REPO=__file__.split('tools/')[0]
from markt import spiegel
import centers2 as K2
RIET=K2.RIET
DONK=hx('483858','382848','281c38'); WARM=hx('fff0d8','f0d8b0','d8b080','a87860','604048')
import kleurset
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
KEIEN={8:('..xxxx..','.xxxxxx.','xxxxxxxx','xxxxxxxx','xxxxxxxx','.xxxxxx.'),10:('...xxxx...','.xxxxxxxx.','xxxxxxxxxx','xxxxxxxxxx','xxxxxxxxxx','xxxxxxxxxx','xxxxxxxxxx','.xxxxxxxx.'),6:('.xxxx.','xxxxxx','xxxxxx','xxxxxx','.xxxx.')}
def kei_(c,x,yb,w):
    """één hele, afgeronde kei met eigen rand, licht linksboven en schaduw rechtsonder"""
    M=KEIEN[w]; h=len(M); y0=yb-h+1; op=lambda i,j: 0<=j<h and 0<=i<w and M[j][i]=='x'
    for j in range(h):
        for i in range(w):
            if not op(i,j): continue
            r=not(op(i-1,j) and op(i+1,j) and op(i,j-1) and op(i,j+1)); d=i/w+j/h
            c.p(x+i,y0+j,KLEI[4] if r else KLEI[0] if d<.75 else KLEI[2] if d>1.2 else KLEI[1])
def rotsvoet(c,x0,x1,yb,seed=1,h=8,vrij=None):
    """rij hele keien langs de voet van het huis, nooit afgesneden bij deur of hoek; wat overblijft wordt een graspol"""
    r=random.Random(seed)
    for a,b in (((x0-2,vrij[0]-1),(vrij[1],x1+2)) if vrij else ((x0-2,x1+2),)):
        x=a
        while x<=b:
            w=r.choice((8,10,6,8)); w=w if x+w-1<=b else next((q for q in (8,6) if x+q-1<=b),0)
            if w and r.random()<.86: kei_(c,x,yb,w); x+=w; continue
            for dx,hh in ((0,3),(1,5),(2,4),(3,2)):
                if x+dx<=b: c.r(x+dx,yb-hh+1,x+dx,yb,ICHU[1 if dx%2 else 2]); c.p(x+dx,yb-hh+1,ICHU[0])
            x+=4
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
BOOG=[5,3,2,1,1,0,0,0]
def top(i,boog): return BOOG[min(i,15-i)] if boog else 0
def opening(c,cx,yb,h,boog,licht=HOUT):
    """donkere binnenkant, exact de vorm van de deur"""
    for i in range(16):
        c.r(cx-8+i,yb-h+top(i,boog),cx-8+i,yb,DONK[1]); c.r(cx-8+i,yb-h+top(i,boog),cx-8+i,yb-h+4+top(i,boog),DONK[2]); c.r(cx-8+i,yb-3,cx-8+i,yb,licht[2]); c.p(cx-8+i,yb-4,licht[3])
def kozijn(c,cx,yb,h,boog,K=WARM,d=3):
    """omlijsting die het masker van de deur precies volgt: d px steen, dan een rand"""
    m=np.zeros((h+9,16+2*d+4),bool); X,Y=d+2,8                    # masker met marge
    for i in range(16): m[Y+top(i,boog):,X+i]=True
    def rek(q,n):
        for _ in range(n): p=np.pad(q,1); q=p[1:-1,1:-1]|p[2:,1:-1]|p[1:-1,2:]|p[1:-1,:-2]
        return q
    a,b=rek(m,d),rek(m,d+1)
    for y,x in zip(*np.nonzero(b&~m)):
        px,py=cx-8+x-X,yb-h+y-Y
        if py<=yb: c.p(px,py,K[4] if not a[y,x] else K[2] if (yb-py)%6==5 else K[0] if x<X+8 else K[1])
def deur(c,cx,yb,L,stand=0,h=24,boog=True,K=WARM):
    """houten draaideur: het blad heeft precies de vorm van de opening (16 px), scharnier links"""
    kozijn(c,cx,yb,h,boog,K); opening(c,cx,yb,h,boog); w=(16,12,7,3)[stand]; s=(0,1,2,2)[stand]; x0=cx-8
    for i in range(w):
        q=i*16//w; zak=s*i//max(1,w-1); y=yb-h+top(q,boog)+zak; z=yb-zak; rand=i in(0,w-1)
        t=0 if q in(1,2) else 2 if q in(5,10) or stand==3 else 1
        c.r(x0+i,y,x0+i,z,L[4] if rand else L[t]); c.p(x0+i,y,L[4]); c.p(x0+i,z,L[4])
        if not rand:
            for yy in (yb-h+7+zak,yb-7-zak): c.p(x0+i,yy,L[3]); c.p(x0+i,yy-1,L[0])
    if stand<3: g=x0+w-4+(stand==2); c.r(g,yb-12,g,yb-10,GEEL)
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
def poort(c,cx,yb,h=23,K=WARM):
    """omlijsting van gehouwen stenen met een boog en sluitsteen"""
    for y in range(yb-h-7,yb+1):
        for x in range(cx-13,cx+13):
            j=(yb-h+4)-y; i=x-cx+.5; d=math.hypot(i,j) if j>0 else abs(i)
            if d<12.6 and d>7.4: k=int(math.degrees(math.atan2(max(j,0),i))//26) if j>0 else (y-yb)//5; c.p(x,y,K[4] if d>11.6 else K[2] if (int(math.degrees(math.atan2(j,i)))%26<4 if j>0 else (yb-y)%5==4) else K[0] if i<0 else K[1])
    c.r(cx-3,yb-h-9,cx+2,yb-h-2,K[4]); c.r(cx-2,yb-h-8,cx+1,yb-h-3,K[0]); c.r(cx,yb-h-8,cx+1,yb-h-3,K[1])
def drempel(c,cx,yb,w=12): c.r(cx-w,yb+1,cx+w-1,yb+3,KEI[0]); c.r(cx-w,yb+4,cx+w-1,yb+4,KEI[2]); c.r(cx-w,yb+5,cx+w-1,yb+5,KEI[4])
# ---- daken en vloeren van bovenaf (kijkhoek van Emerald: dak minstens zo hoog als de muur, muur +-28 px)
def schild(c,x,y,w,ha,hv,R,ins=12,golf=False):
    """schilddak van boven: achtervlak (licht), twee zijvlakken, nok met hoekkepers, voorvlak, dikke dakrand. Geeft de y onder de rand."""
    H=ha+hv; P_=[1,0,1,3]*2 if golf else [3,2,1,0,0,1,1,2]      # golf = golfplaat met smalle ribbels
    for j in range(H):
        hip=ins*(j+1)/ha if j<ha else ins*(H-j)/hv; e=max(0,4-j) if j<ha else 0; Y=y+j
        for i in range(e,w-e):
            X=x+i; q=X%8; rij=(Y-c.h)%8
            if i<hip-1: t=(0,1,1,2)[X%4] if Y%8 else 2                    # zijvlak links, in het licht
            elif i>w-hip: t=(2,2,3,3)[X%4] if Y%8 else 4                  # zijvlak rechts, schaduw
            elif j<ha: t=max(0,P_[q]-1+(rij==7))
            else: t=min(3,P_[q]+(rij==7)+(j-ha<2))
            c.p(X,Y,R[t])
        for a,l in ((int(round(hip))-1,0),(w-int(round(hip)),1)):
            if e<=a<w-e: c.p(x+a,Y,R[l]); c.p(x+a+1,Y,R[3+(l>0)]) if a+1<w-e else 0
        c.p(x+e-1,Y,R[4]); c.p(x+w-e,Y,R[4])
    c.r(x+4,y-1,x+w-5,y-1,R[4]); n=y+ha
    for i in range(ins-2,w-ins+2): q=(x+i)%8; c.p(x+i,n-3,R[4]); c.p(x+i,n-2,R[0]); c.p(x+i,n-1,R[0 if q else 2]); c.p(x+i,n,R[1 if q else 3]); c.p(x+i,n+1,R[4])
    for a in (x+ins-3,x+w-ins+2): c.r(a,n-2,a,n,R[4])
    return rand_(c,x-1,y+H,w+2,R)
def rand_(c,x,y,w,R):
    for i in range(w): q=(x+i)%8; c.p(x+i,y,R[0] if q in(2,3,4,5) else R[2]); c.p(x+i,y+1,R[1] if q in(2,3,4,5) else R[3]); c.p(x+i,y+2,R[2] if q in(3,4) else R[4]); c.p(x+i,y+3,R[4])
    for a in (x-1,x+w): c.r(a,y,a,y+2,R[4])
    return y+4
def stro(c,x,y,w,ha,hv,T,ins=17):
    """schilddak van stro: dezelfde vlakken als schild(), maar zacht afgerond, met halmen, lagen en een dikke afgesneden rand"""
    H=ha+hv; n=y+ha
    for j in range(H+6):
        Y=y+j; e=(9,6,4,3,2,1,1)[j] if j<7 else 0; e=e if j<H+3 else (1,2,4)[j-H-3]; hip=ins*(j+1)/ha if j<ha else ins*(H-j)/hv
        for i in range(e,w-e):
            X=x+i; h=((X*5)%8+(X//8%2)*3)%8; r=i==e or i==w-e-1 or j==0 or j==H+5
            if r: c.p(X,Y,T[4]); continue
            if j>=H: c.p(X,Y,T[4] if j==H else T[min(3,(0 if X%4 in(1,2) else 1)+(i>w-10)+(j==H+4))]); continue                 # snijkant van het stro
            laag=(j-ha)%10 if j>=ha else (ha-j)%9
            if i<hip-1: t=(0,0,1,0,1,0,0,1)[(i+Y*3)%8]
            elif i>w-hip: t=(2,3,2,3,3,2,3,3)[(i+Y*3)%8]
            elif j<ha: t=(0,0,1,0,0,1,0,0)[h]
            else: t=(1,1,2,1,0,1,2,1)[h]+(laag==9 or laag==8 and h%3==0)-(laag in(0,1) and h in(1,4,6)); t=max(0,t)
            if j>=ha and abs(i-hip)<.8: t=0
            if j>=ha and abs(i-(w-hip))<.8: t=3
            c.p(X,Y,T[min(3,t)])
    for i in range(ins-4,w-ins+4):                                # nokbundel, om de 8 px gebonden
        k=i in(ins-4,w-ins+3)
        for q in range(-3,4): c.p(x+i,n+q,T[4] if q in(-3,3) or k else T[3] if (i+q)%8==0 else T[0 if q<0 else 1 if q<2 else 2])
        if not k: c.p(x+i,n+4,T[2]) 
def lessenaar(c,x,y,w,h,R):
    """afdakje dat naar voren afloopt, van boven"""
    for j in range(h):
        for i in range(w): q=(x+i)%8; rij=(y+j-c.h)%8; t=min(3,[3,2,1,0,0,1,1,2][q]+(rij==7)-(j<h//2)); c.p(x+i,y+j,R[max(0,t)] if i<w-2 else R[3])
        c.p(x-1,y+j,R[4]); c.p(x+w,y+j,R[4])
    c.r(x,y-1,x+w-1,y-1,R[4]); return rand_(c,x-1,y+h,w+2,R)
def vloer(c,x0,y0,x1,y1,R=KEI,rug=4):
    """plat dak of terras van boven: vloer met een opstaande rand waarvan je de bovenkant en de binnenkant ziet"""
    c.r(x0-1,y0-1,x1+1,y1+1,R[4]); c.r(x0,y0,x1,y1,R[0]); c.r(x0+3,y0+3,x1-3,y1-3,R[3]); c.r(x0+3,y0+3+rug,x1-3,y1-3,R[1])
    c.r(x1-1,y0+3,x1,y1,R[1]); c.r(x0+3,y1-3,x1-3,y1-3,R[2])
def houtbalkon(c,x,y,w,L=TURK):
    """dicht houten balkon zoals in de Calle Jaén: ruitjes, paneeltjes, eigen dakje, klossen eronder"""
    for i in range(-3,w+3):
        q=i%4; [c.p(x+i,y-6+j,HOUT[min(4,(1 if q in(1,2) else 2)+(j>3))]) for j in range(6)]; c.p(x+i,y-7,HOUT[4]); c.p(x+i,y,HOUT[4])
    c.r(x-1,y+1,x+w,y+21,HOUT[4]); c.r(x,y+1,x+w-1,y+20,HOUT[1]); c.r(x,y+1,x+w-1,y+2,HOUT[3])
    n=w//8
    for i in range(n):
        a=x+i*8+(w-n*8)//2; c.r(a+1,y+4,a+6,y+11,HOUT[4]); c.r(a+2,y+4,a+5,y+10,GLAS[2]); c.r(a+2,y+8,a+3,y+10,GLAS[1]); c.r(a+2,y+7,a+5,y+7,HOUT[0]); c.r(a+1,y+14,a+6,y+18,HOUT[3]); c.r(a+2,y+15,a+5,y+17,HOUT[0]); c.r(a+3,y+16,a+4,y+16,HOUT[2])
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
def schoorsteen(c,x,y,h=12): c.r(x,y,x+9,y+h,WARM[4]); c.r(x+1,y+1,x+8,y+5,WARM[0]); c.r(x+3,y+2,x+6,y+4,DONK[2]); c.r(x+1,y+6,x+8,y+h-1,WARM[1]); c.r(x+7,y+6,x+8,y+h-1,WARM[2])
def jaen(M=OKER,L=TURK,stand=0,verd=2):
    """huis uit de oude straat: schilddak van pannen, houten balkon, lage aanbouw met afdak, ommuurd tuintje"""
    H=112 if verd==2 else 88; c=C(80,H); b=H-6
    muur(c,3,18,b-20,b-1,M,3); y=lessenaar(c,2,b-42,18,18,TEJA); schaduw(c,3,18,y,3)          # aanbouw, iets naar achteren
    c.r(4,b-13,11,b-5,HOUT[4]); c.r(5,b-12,10,b-6,GLAS[2]); c.r(5,b-12,10,b-11,GLAS[3]); c.r(7,b-12,7,b-6,HOUT[1])
    muur(c,14,67,50,b,M,5); y=schild(c,10,10,62,17,21,TEJA,13); schaduw(c,14,67,y,4)
    schoorsteen(c,53,4,14)
    if verd==2: houtbalkon(c,24,y+7,33,L); schaduw(c,24,59,y+32,3)
    c.r(68,b-27,79,b,WARM[4]); c.r(69,b-26,78,b-10,WARM[0]); c.r(71,b-24,76,b-13,HOUT[4]); c.r(69,b-9,78,b,WARM[2]); c.r(69,b-9,78,b-9,WARM[1]); c.r(73,b-5,73,b,WARM[3])      # stenen plantenbak: rand van boven, donkerder voorkant
    
    for cy,q in ((b-22,0),(b-16,1)):
        for j in range(-5,6):
            for i in range(-5,6):
                d=math.hypot(i,j)
                if d<5 and 69<=73+q+i<=78: c.p(73+q+i,cy+j,BLAD[4] if d>4.5 else BLAD[0] if i+j<-3 else BLAD[1] if i+j<2 else BLAD[2])      # twee bolle struikjes
        for i,j in ((-2,-2),(1,0),(-1,2)): c.r(73+q+i,cy+j,74+q+i,cy+j,MAGR[1])
    raam(c,17,b-20,L,False,False,8,10); raam(c,55,b-20,L,False,False,8,10)
    deur(c,40,b,L,stand); rotsvoet(c,4,78,b,4,6,(27,52)); drempel(c,40,b)
    kleurset.zet(c,'183840>482838 f080c0>f06050 c84898>d03848 c8f078>f8e8a0'); kleurset.pertegel(c,('80d058','f8f0d8>f8f8f8 f0d8b0>f8e8a0 403858>482838 e0a048>e8b070 b07048>905840 f8a8a8>f8a088')); kleurset.zet(c,'f8c8a0>f8f0d8 e89870>f0d8b0 c06858>c08050 884850>905840 98a048>482838 687838>482838 e0c878>f0d8b0',b-9); return c      # steentjes langs de muur in de kleuren van de muur
def gestapeld(M=ROZE,L=BLW,stand=0):
    """zelf opgebouwd huis: beneden baksteen met een dakterras, daarop een geverfde kamer met golfplaat, trap langs de zijkant"""
    H=120; c=C(80,H); b=H-6; yt=b-30
    steenmuur(c,13,74,yt,b); vloer(c,12,yt-34,75,yt,KEI,3); schaduw(c,13,74,yt+2,3)
    for x,w,R in ((15,5,ROOD),(21,5,OKER)): c.r(x-1,yt-24,x+w,yt-13,R[4]); c.r(x,yt-23,x+w-1,yt-14,R[1]); c.r(x+w-1,yt-23,x+w-1,yt-14,R[2]); c.r(x,yt-10,x+w,yt-9,KEI[2])
    c.r(13,yt-25,28,yt-25,KALK[4]); c.r(13,yt-25,13,yt-8,HOUT[3])
    muur(c,30,71,yt-32,yt-9,M,9); c.shade(31,yt-8,73,yt-6,[KEI])
    y=schild(c,25,10,52,15,22,TEJA,9,True); schaduw(c,30,71,y,4)                                    # golfplaten dak met nok en zijvlakken
    for x,q in ((37,15),(58,13),(42,34),(61,37)): c.shade(x+1,q+4,x+7,q+6,[TEJA]); c.r(x-1,q-1,x+5,q+4,KLEI[4]); c.r(x,q,x+4,q+3,KLEI[1]); c.r(x,q,x+3,q+1,KLEI[0])
    raam(c,38,yt-24,L,False,False,8,9); raam(c,55,yt-24,L,False,False,8,9)
    raam(c,56,b-21,L,False,False,10,11)
    for i in range(6): y=b+1-i*6; c.r(1,y-6,12,y-3,WARM[0]); c.r(1,y-3,12,y-3,WARM[1]); c.r(1,y-2,12,y,WARM[2]); c.r(1,y,12,y,WARM[3])       # trap van boven
    for x in (0,10): c.r(x,b-36,x+3,b+1,KLEI[4]); c.r(x+1,b-35,x+2,b-4,WARM[0 if x==0 else 1]); c.r(x+1,b-3,x+2,b,WARM[2])      # wangen met een bovenkant en een kop
    deur(c,40,b,L,stand); rotsvoet(c,15,75,b,8,6,(27,52)); drempel(c,40,b); return c
def leem(M=WARM,L=ROOD,stand=0):
    """laag leemhuis: dik strodak van boven met een gebonden nok, ronde broodoven ernaast"""
    H=96; c=C(80,H); b=H-6; T=PLANK; nok=24
    muur(c,10,65,50,b,M,11,3)
    stro(c,4,5,68,17,30,T)
    schaduw(c,11,65,54,5)
    for y in range(b-24,b+1):                                   # oven: koepel van boven
        for x in range(60,80):
            d=math.hypot((x-69.5)/10,(y-b+11)/12.5)
            if d<=1 and y<b-1 or y>=b-1 and abs(x-69.5)<8: l=(x-66)+(y-b+17); c.p(x,y,BAKS[4] if d>.9 else TEJA[0 if l<3 else 1 if l<12 else 2])
    c.r(67,b-20,72,b-16,BAKS[4]); c.r(68,b-19,71,b-17,DONK[2]); c.r(65,b-7,74,b-1,BAKS[4]); c.r(66,b-9,73,b-2,DONK[2]); c.r(66,b-4,73,b-2,ROOD[1]); c.r(68,b-3,71,b-2,OKER[0])
    raam(c,15,b-21,L,False,False,9,10); deur(c,40,b,L,stand); rotsvoet(c,11,58,b,12,6,(27,52)); drempel(c,40,b); return c
# ---- Pokémon Center en Mart
def bol(c,cx,cy,r):
    for y in range(-r-2,r+3):
        for x in range(-r-2,r+3):
            d=math.hypot(x,y)
            if d<=r+1.6: c.p(cx+x,cy+y,WARM[4] if d>r+.5 else DONK[2] if d>r-.6 or abs(y)<1 or 1.8<d<3 and False else ((KALK[0]) if y>0 else ROOD[1] if x+y>-r*.9 else ROOD[0]) if d>2.6 else KALK[0] if d<1.8 else DONK[2])
def center(stand=0):
    """Pokémon Center met de gevel van een La Paz-kerk, van boven gezien: gebogen gevel met een dak naar achteren, lage vleugels onder rode pannen"""
    W,H=112,112; c=C(W,H); b=H-6; cx=56
    for x0,x1,X in ((8,46,4),(65,103,64)):
        muur(c,x0,x1,b-32,b,WARM,3); y=schild(c,X,32,44,16,24,ROOD,10); schaduw(c,x0,x1,y,4)
    for k in (17,83): raam(c,k,b-21,TURK,False,True,12,11)
    K2.gevel(c,cx,[5,8,9,10,11,11,11,12,12,13,14,16,18,19,20,20],42,b,28,WARM,ROOD,WARM)
    c.a[b+1:]=0; K2.bol(c,cx,60,8)
    c.r(cx-20,73,cx+20,78,WARM[4])                              # geweven band
    for x in range(cx-19,cx+20):
        q=(x-cx)%8; c.r(x,74,x,77,ROOD[1]); 
        if q in(3,4,5): c.r(x,75-(q==4),x,76+(q==4),OKER[0])
    for s in (-1,1):                                            # gedraaide zuilen naast de deur
        q=cx+s*16-(s<0)*1
        for y in range(82,b-3): [c.p(q-2+i,y,WARM[4] if i in(0,4) else WARM[0 if (y+i*s)%4<2 else 2]) for i in range(5)]
        c.r(q-3,80,q+3,82,WARM[4]); c.r(q-2,80,q+2,81,WARM[0]); c.r(q-3,b-4,q+3,b,WARM[4]); c.r(q-2,b-3,q+2,b-1,WARM[1])
    poort(c,cx,b,25); schuif(c,cx,b,stand,25); rotsvoet(c,8,102,b,21,6,(33,77)); drempel(c,cx,b,20); return spiegel(c,8)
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
    """Mart als kleine cholet, van boven gezien: plat dak achter een getrapte, beschilderde borstwering, diepe luifel"""
    W,H=80,104; c=C(W,H); b=H-6; cx=40; yt=42
    muur(c,6,73,60,b,WARM,13); tr=[(16,yt),(23,yt+5),(30,yt+10),(35,yt+15)]; m=np.zeros((H,W),bool)
    for w,y in tr: m[y:66,cx-w:cx+w]=True
    v=C(W,H); y_=schild(v,6,8,68,18,30,BLW,14); c.at(v,0,0)          # blauw schilddak achter de geschilderde gevel
    g=C(W,H)
    for y,x in zip(*np.nonzero(m)): g.p(x,y,BLW[1])
    for w,y in tr: g.r(cx-w,y,cx+w-1,y+2,BLW[0]); g.r(cx-w,y+3,cx+w-1,y+3,OKER[1])
    for i,(w,y) in enumerate(tr[:-1]): w2=tr[i+1][0]; g.r(cx-w,y+3,cx-w,tr[i+1][1]+2,OKER[1]); g.r(cx+w-1,y+3,cx+w-1,tr[i+1][1]+2,OKER[1])
    g.outline(BLW[4]); c.at(g,0,0)
    c.r(cx-16,yt+7,cx+15,yt+17,HOUT[4]); c.r(cx-15,yt+8,cx+14,yt+16,KALK[0]); c.r(cx-15,yt+16,cx+14,yt+16,KALK[2])
    for i,l in enumerate('MART'):
        for j,row in enumerate(LET[l].split()):
            for k,v in enumerate(row):
                if v=='1': c.p(cx-13+i*7+k,yt+9+j,BLW[3])
    for x in range(2,78):                                       # luifel: bovenvlak dat naar voren komt, hangende rand
        for j in range(16):
            if not 6-j//2<=x<=73+j//2: continue
            q=((x-cx+4)//8)%2; R=KALK if q else BLW; c.p(x,yt+19+j,HOUT[4] if j==0 or x in(6-j//2,73+j//2) else R[0 if j<6 else 1] if j<11 else R[2] if j<15-((x-cx+4)%8 in(0,7)) else HOUT[4])
    schaduw(c,7,72,yt+35,4)
    for x in (13,56): raam(c,x,b-19,TURK,False,False,11,10)
    c.r(cx-11,b-27,cx+10,b,WARM[4]); c.r(cx-10,b-26,cx+9,b,WARM[0]); schuif(c,cx,b,stand,24); rotsvoet(c,6,74,b,31,5,(27,52))
    for x,R in ((7,ROOD),(58,OKER)):                            # kisten van boven
        c.r(x,b-8,x+15,b+1,HOUT[4]); c.r(x+1,b-7,x+14,b-3,R[2]); c.r(x+1,b-2,x+14,b,PLANK[1])
        for i in range(4):
            for k in (0,1): c.r(x+1+i*4-k,b-7+k*2,x+3+i*4-k,b-6+k*2,R[1]); c.p(x+2+i*4-k,b-7+k*2,R[0])
    drempel(c,cx,b); return spiegel(c,8,((22,yt+6,58,yt+18),(56,b-9,76,b+2)))
def schuifpui(c,cx,yb,stand=0,h=24):
    """nieuwe schuifdeur over een oude ingang heen: licht kozijn, opening van één cel"""
    c.r(cx-16,yb-h-4,cx+15,yb,WARM[4]); c.r(cx-15,yb-h-3,cx+14,yb,WARM[1]); poort(c,cx,yb,h)
    schuif(c,cx,yb,stand,h); drempel(c,cx,yb,16)
def hutdeur(c,cx,yb,L=ROOD,stand=0): deur(c,cx,yb,L,stand,24,True,HOUT); drempel(c,cx,yb)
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
