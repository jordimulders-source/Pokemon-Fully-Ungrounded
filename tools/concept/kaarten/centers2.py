"""Pokémon Centers ronde 2: met volume (Jordi: "net iets te plat"). Zelfde kijkhoek als Emerald: dak van boven, nok, voorvlak, dikke dakrand, schuine zijmuren, uitstekende ingang."""
from centers import *
import centers as K1
VLOER=PLANK
def er(m,d):
    o=m.copy()
    for _ in range(d):
        q=np.pad(o,1); q[-1]=q[-2]; o=q[1:-1,1:-1]&q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]
    return o
RAM=[GLAS,SNEEUW,TEJA,ROOD,BLW,OKER,TURK,ROZE,STEEN,HOUT,PLANK,RIET,IJZER,BLAD,KALK]
def slag(c,x0,y0,x1,y1): c.shade(x0,y0,x1,y1,RAM)
P9=9                                    # herhaling van nok- en plintnaden; 8 = op het tegelraster (scheelt tegels)
def dak(c,x,y,w,ha,hv,R,rib=6,ov=2):
    """zadeldak van boven gezien: achtervlak (licht, verkort), nokbalk, voorvlak, dikke dakrand"""
    def pan(i,j,basis,rij):
        q=(i-w//2)%rib; t=basis+(0 if q in(1,2) else 1 if q in(3,4) or rib<6 else 1)
        if q==0: t=basis+2
        if q==2: t=basis
        if (j+(((i-w//2)//rib)%2)*(rij//2))%rij==rij-1 and q in(1,2,3): t+=1
        return min(3,t)
    for j in range(ha):
        k=1 if j<1 else 0
        for i in range(k,w-k): c.p(x+i,y+j,R[max(0,pan(i,j,0,4)-(0 if j>1 else 1))])
    yn=y+ha
    for i in range(-1,w+1):
        q=i%9 if P9==9 else (i-w//2)%8; c.p(x+i,yn,R[4]); c.p(x+i,yn+1,R[0]); c.p(x+i,yn+2,R[0] if q else R[2]); c.p(x+i,yn+3,R[1] if q else R[3]); c.p(x+i,yn+4,R[4])
    yv=yn+5
    for j in range(hv):
        for i in range(-ov*(j>2),w+ov*(j>2)):
            t=pan(i,j,1,6)
            if j<3: t=min(4,t+1)            # slagschaduw van de nok
            if i<1: t=max(0,t-1)
            if i>w-4: t=min(4,t+1)
            c.p(x+i,yv+j,R[t])
    ye=yv+hv
    for i in range(-ov,w+ov): # dikke dakrand
        q=(i-w//2)%rib; c.p(x+i,ye,R[0] if q in(1,2,3) else R[2]); c.p(x+i,ye+1,R[2]); c.p(x+i,ye+2,R[4]); c.p(x+i,ye+3,R[4])
    for a,b in ((x-1,range(y,yv+3)),(x+w,range(y,yv+3)),(x-ov-1,range(yv+3,ye+3)),(x+w+ov,range(yv+3,ye+3))):
        for yy in b: c.p(a,yy,R[4])
    c.r(x+1,y-1,x+w-2,y-1,R[4]); return ye+4
def romp(c,x,y,w,h,R,ch=6,plint=True,stenen=False):
    """voormuur met schuine zijvlakken (licht links, donker rechts) en schaduw onder de dakrand"""
    for i in range(w):
        l=max(0,ch-i); r=max(0,i-(w-1-ch)); e=max(l,r); b=y+h-1-e
        for yy in range(y,b+1):
            j=yy-y; f=b-yy; t=0 if l else 2 if r else 1
            if j<4: t=min(3,t+2)
            elif j<6: t=min(3,t+1)
            col=R[t]
            if plint and f<7:
                S=STEEN; t2=(0 if l else 2 if r else 1)
                col=S[4] if f in(0,7) else S[t2-1 if f>=5 and t2 else t2] if f>1 else S[min(3,t2+1)]
                if ((i-ch)%9==8 if P9==9 else (x+i)%8==3) and f<6: col=S[3]
            if plint and f==7: col=R[3]
            c.p(x+i,yy,col)
        c.p(x+i,b+1,KALK[4])
    for xx in (x+ch,x+w-1-ch): c.r(xx,y,xx,y+h-2,R[3])
    c.r(x+ch+1,y+6,x+ch+1,y+h-9,R[0]); c.r(x-1,y,x-1,y+h-ch-1,KALK[4]); c.r(x+w,y,x+w,y+h-ch-1,KALK[4])
def venster(c,x,y,w=10,h=12,F=ROOD,bak=True,licht=False):
    """verdiept raam: donkere neg boven/links, uitstekende dorpel met schaduw"""
    raam(c,x,y,w,h,F,licht); c.r(x,y,x+w-1,y+1,F[4] if licht else GLAS[4]); c.r(x,y+2,x,y+h-1,F[3] if licht else GLAS[3])
    c.r(x-2,y+h,x+w+1,y+h,KALK[0]); c.r(x-2,y+h+1,x+w+1,y+h+1,KALK[2]); c.r(x-2,y+h+2,x+w+1,y+h+2,KALK[4])
    if bak:
        for i in range(-1,w+1): c.p(x+i,y+h-1,BLAD[1+i%2]); c.p(x+i,y+h-2,[MAG,BLAD[2],GEEL,BLAD[1]][i%4])
def bol(c,cx,cy,r):
    """verhoogde Poké Ball met slagschaduw en glans"""
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            if math.hypot(x,y)<=r+.3:
                p=c.a[cy+y+2,cx+x+2]
                for R in RAM[::-1]:
                    if tuple(int(v) for v in p[:3]) in R[:4]: c.p(cx+x+2,cy+y+2,R[min(4,R.index(tuple(int(v) for v in p[:3]))+2)]); break
    ball(c,cx,cy,r)
    c.p(cx-r//2,cy-r//2,WIT); c.p(cx-r//2+1,cy-r//2,WIT); c.p(cx-r//2,cy-r//2+1,WIT)
def scherm(c,x0,x1,y,top=6,val=5,s=5):
    """luifel met bovenvlak dat naar voren komt, hangende rand en schaduw eronder"""
    m=(x0+x1)//2; e=top//2
    for j in range(top+val):
        o=min(j,top)//2
        for i in range(x0-o,x1+o+1):
            q=((i-m+s*20+s//2)//s)%2
            t=(0 if j<2 else 1) if j<top else (2 if j<top+val-1 else 3)
            c.p(i,y+j,(ROOD if q else [WIT,KALK[1],KALK[2],KALK[3]])[t])
        c.p(x0-o-1,y+j,ROOD[4]); c.p(x1+o+1,y+j,ROOD[4])
    c.r(x0,y-1,x1,y-1,ROOD[4]); c.r(x0-e,y+top,x1+e,y+top,ROOD[3])
    for i in range(x0-e,x1+e+1):
        q=(i-m+s*20+s//2)%s; c.p(i,y+top+val-(1 if q in(0,s-1) else 0),ROOD[4])
    slag(c,x0-e+1,y+top+val+1,x1+e+3,y+top+val+4)
def ingang(c,cx,yb,hw=11,h=23):
    """verdiepte schuifdeur in een kozijn, stoep met bovenvlak"""
    c.r(cx-hw-4,yb-h-2,cx+hw+4,yb,KALK[4]); c.r(cx-hw-3,yb-h-1,cx-hw-2,yb,KALK[0]); c.r(cx+hw+2,yb-h-1,cx+hw+3,yb,KALK[2])
    deur(c,cx,yb,hw,h); c.r(cx-hw,yb-h+1,cx+hw,yb-h+3,GLAS[4]); c.r(cx-hw,yb-h+4,cx-hw+1,yb-1,GLAS[3])
    c.r(cx-hw-4,yb,cx+hw+4,yb+2,STEEN[0]); c.r(cx-hw-4,yb+3,cx+hw+4,yb+4,STEEN[2]); c.r(cx-hw-4,yb+5,cx+hw+4,yb+5,STEEN[4]); c.r(cx-hw-5,yb,cx-hw-5,yb+4,STEEN[4]); c.r(cx+hw+5,yb,cx+hw+5,yb+4,STEEN[4])
def volume(c,m,D,kleur,rand=KALK[4]):
    """schuift masker m naar achteren (omhoog) over D pixels: het bovenvlak dat je van boven ziet"""
    g=C(c.w,c.h); u=m.copy()
    for d in range(1,D+1):
        s=np.zeros_like(m); s[:-d]=m[d:]; n=s&~u; u|=s
        for y,x in zip(*np.nonzero(n)): g.p(x,y,kleur(x,y,d))
    g.outline(rand); g.a[m]=0; c.at(g,0,0)
def gevel(c,cx,prof,yt,yb,D,M=KALK,R=ROOD,lijst=ROOD,ch=0):
    """uitstekende gevel met een eigen dak naar achteren, dikke daklijst en schaduw op de vleugels"""
    m=np.zeros((c.h,c.w),bool)
    for j in range(yb-yt+1): k=prof[min(j,len(prof)-1)]; m[yt+j,cx-k:cx+k+1]=True
    k=prof[-1]; slag(c,cx+k+2,yt+len(prof),cx+k+6,yb-2)
    def kl(x,y,d):
        s=x-cx; t=1 if s<-1 else 0 if abs(s)<=1 else 2
        if d%5==4: t+=1
        if s and abs(s)%6==0: t=min(3,t+1)
        if d<=2: t=0 if s<=0 else 1
        return R[t]
    volume(c,m,D,kl,R[4])
    b=~er(m,3)&m; b[yt+len(prof):]=False; b2=~er(m,5)&m&~b; b2[yt+len(prof)+2:]=False; g=C(c.w,c.h)
    for y,x in zip(*np.nonzero(m)):
        s=x-cx; q=M[1]
        if s<=-k+1: q=M[0]
        if s>=k-2: q=M[2]
        if b2[y,x]: q=M[3] if s<=0 else M[2]
        if b[y,x]: q=lijst[0] if s<-1 and not m[y-1,x-1] else lijst[1] if s<=0 else lijst[2]
        g.p(x,y,q)
    g.outline(M[4]); c.at(g,0,0)
KLOK=[5,8,10,11,12,12,12,12,13,14,16,18,19,20,20,20]
def afwerk(c):
    """sluit elke open hoek: waar een licht vlak zonder donkere rand eindigt, komt een omlijning"""
    al=c.a[...,3]>0; L=c.a[...,:3].astype(int).sum(2); licht=al&(L>330); q=np.pad(licht,1)
    e=(q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:])&~al; c.a[e]=(*KALK[4],255); return c
# ---------------------------------------------------------------- ontwerpen
def dorp():
    c=C(72,84)
    gevel(c,36,[7,10,12,14,16,18,20,21,23,24,26,27,28,29,30,30],27,76,24)
    for x in range(5,68): # schuine zijvlakken en plint
        l=x<11; r_=x>61; e=(11-x) if l else (x-61) if r_ else 0
        for y in range(50 if l or r_ else 70,77):
            if y>76-e: c.a[y,x]=0; continue
            f=76-e-y; t=0 if l else 2 if r_ else 1
            c.p(x,y,STEEN[4] if f in(0,7) else STEEN[max(0,t-(f>4))] if f<7 else KALK[t] if y>53 else KALK[min(3,t+1)])
    c.r(11,54,11,75,KALK[3]); c.r(61,54,61,75,KALK[3])
    c.a[70:84,0:5]=0; c.a[70:84,68:]=0; c.a[77:84]=0
    for x in range(5,68):
        yb=np.flatnonzero(c.a[:,x,3])[-1]; c.p(x,yb+1,KALK[4])
    for x in (4,68): c.r(x,46,x,71,KALK[4])
    bol(c,36,42,7); weave(c,12,52,49); scherm(c,24,48,58,4,4); ingang(c,36,76,9,12)
    for x in (17,55): venster(c,x-4,60,8,8,ROOD)
    return c
def missie():
    c=C(100,94); y=dak(c,4,20,92,16,20,ROOD); romp(c,6,y,88,86-y,KALK); venster(c,15,y+7); venster(c,75,y+7)
    gevel(c,50,KLOK,18,86,17); bol(c,50,33,9); weave(c,31,46,39); scherm(c,35,65,55); ingang(c,50,86,11,18); return c
def hoogland():
    c=C(88,88); y=52
    romp(c,7,y,74,30,STEEN,6,False); rr=random.Random(3); yy=y+5
    for hh in (8,9,8):
        x=13-rr.randrange(0,6)
        while x<75:
            w=rr.choice([9,11,13]); a,b=max(14,x),min(73,x+w-1)
            if b>a:
                q=rr.choice([1,1,2]); c.r(a,yy,b,yy+hh-1,STEEN[q]); c.r(a,yy,b,yy,STEEN[0]); c.r(a,yy,a,yy+hh-2,STEEN[q-1]); c.r(a+1,yy+hh-2,b,yy+hh-2,STEEN[q+1]); c.r(a,yy+hh-1,b,yy+hh-1,STEEN[4]); c.r(b,yy,b,yy+hh-1,STEEN[4])
            x+=w
        for q in range(6): c.p(7+q,yy+hh-7+q,STEEN[3]); c.p(80-q,yy+hh-7+q,STEEN[4])
        yy+=hh
    slag(c,13,y,75,y+6)
    for x in (18,59): venster(c,x,y+10,9,10,HOUT,False)
    g=C(88,88); riet(g,8,2,72,18,hx('fff0b8','f8e8a0','e0c070','b89048','483028'),8,8,3); riet(g,3,20,82,32,RIET,5,8,0); g.outline(RIET[4]); c.at(g,0,0)
    slag(c,5,24,82,26)
    for i in range(6,82): c.r(i,18,i,23,RIET[1] if i%9 else RIET[3]); c.p(i,17,RIET[4]); c.r(i,18,i,19,RIET[0]); c.p(i,23,RIET[2]); c.p(i,24,RIET[4])
    for x in (15,44,73): c.r(x-2,16,x+2,25,ROOD[4]); c.r(x-1,17,x+1,24,ROOD[2]); c.r(x-1,17,x,19,ROOD[0])
    # poort: stenen blok dat naar voren staat, met dikke latei
    slag(c,65,54,69,80)
    for j in range(32): k=17+j//10; c.r(44-k-1,54+j,44+k+1,54+j,STEEN[4]); c.r(44-k,54+j,44+k,54+j,STEEN[1]); c.r(44-k,54+j,44-k+1,54+j,STEEN[0]); c.r(44+k-2,54+j,44+k,54+j,STEEN[2])
    for yy in (62,70,78): c.r(26,yy,62,yy,STEEN[3])
    c.r(23,45,65,60,STEEN[4]); c.r(24,46,64,52,STEEN[0]); c.r(24,53,64,59,STEEN[1]); c.r(24,58,64,59,STEEN[2]); 
    for x in (37,51): c.r(x,46,x,59,STEEN[3])
    slag(c,26,61,62,63); ingang(c,44,82,10,19)
    c.r(29,24,59,55,ROOD[4]); c.r(30,25,58,54,ROOD[2]); c.r(30,25,31,54,ROOD[1]); c.r(57,25,58,54,ROOD[3]); weave(c,30,25,29); weave(c,30,48,29); bol(c,44,40,7)
    for i in range(30,59,3): c.r(i,56,i,58,GEEL)
    return c
def jungle():
    W=104;c=C(W,116)
    for x in (12,30,68,86):
        c.r(x-1,84,x+7,113,HOUT[4]); c.r(x,84,x+6,112,HOUT[2]); c.r(x,84,x+1,112,HOUT[0]); c.r(x+2,84,x+3,112,HOUT[1]); c.r(x+5,84,x+6,112,HOUT[3])
        for y in (92,103): c.r(x-1,y,x+7,y+2,RIET[2]); c.r(x-1,y,x+7,y,RIET[0]); c.r(x-1,y+3,x+7,y+3,HOUT[4])
    for x in range(13,92):
        for y in range(84,95):
            if not c.a[y,x,3]: c.p(x,y,HOUT[4])
    slag(c,12,86,95,93)
    planken(c,14,48,76,26,PLANK,6); c.r(14,48,19,73,PLANK[0]); c.r(84,48,89,73,PLANK[3]); slag(c,14,48,89,53)
    for x in (14,20,83,89): c.r(x,48,x,73,HOUT[4])
    venster(c,24,55,10,11,TURK); venster(c,70,55,10,11,TURK)
    # vloer met bovenvlak
    c.r(4,72,99,87,HOUT[4])
    for x in range(5,99): c.r(x,73,x,81,PLANK[2] if x%7==0 else PLANK[0]); c.r(x,82,x,86,PLANK[3] if x%7==0 else PLANK[2]); c.p(x,82,PLANK[1])
    slag(c,14,73,95,75)
    for x0,x1 in ((5,33),(71,98)):
        c.r(x0-1,64,x1+1,67,HOUT[4]); c.r(x0,64,x1,65,PLANK[0]); c.r(x0,66,x1,66,PLANK[2])
        for x in list(range(x0,x1-1,7))+[x1-2]: c.r(x-1,68,x+3,83,HOUT[4]); c.r(x,68,x,82,PLANK[0]); c.r(x+1,68,x+2,82,PLANK[2])
    # dak: achtervlak, nok, voorvlak
    g=C(W,116); riet(g,14,6,76,14,hx('e8ffa0','c8f078','80d058','48a050','183c40'),9,7,4); riet(g,3,18,98,32,BLAD,9,8,5); g.outline(BLAD[4]); c.at(g,0,0)
    for i in range(11,93):
        d=int(5*((i-52)/42)**2); c.r(i,16+d,i,22+d,HOUT[4]); c.r(i,17+d,i,18+d,HOUT[0] if i%11 else HOUT[2]); c.r(i,19+d,i,20+d,HOUT[1] if i%11 else HOUT[3]); c.r(i,21+d,i,21+d,HOUT[3])
        for q in (23,24):
            if c.a[q+d,i,3]: slag(c,i,q+d,i,q+d)
    slag(c,71,28,75,50); c.r(33,23,71,51,HOUT[4]); c.r(34,24,70,50,PLANK[1]); c.r(34,24,70,25,PLANK[0]); c.r(34,24,35,50,PLANK[0]); c.r(69,26,70,50,PLANK[3]); c.r(34,49,70,50,PLANK[3]); c.r(36,37,68,37,PLANK[3]); bol(c,52,36,9)
    scherm(c,36,68,49,5,4); ingang(c,52,77,11,17)
    for q in range(5):
        y=80+q*7; a,b=35-q,69+q; c.r(a-1,y,b+1,y+7,HOUT[4]); c.r(a,y,b,y+3,PLANK[0]); c.r(a,y+3,b,y+3,PLANK[1]); c.r(a,y+4,b,y+6,PLANK[3]); c.r(a,y+4,b,y+4,PLANK[2])
    for x,n in ((8,16),(14,9),(95,17),(89,9)):
        for j in range(n): c.p(x+(j//4)%2,50+j,BLAD[2]); (j%4==1) and (c.p(x+1,50+j,BLAD[1]),c.p(x-1,50+j,BLAD[3]))
        c.r(x,50+n,x+1,51+n,MAG)
    return c
def stad():
    W=136;c=C(W,152); y=dak(c,4,40,128,19,22,ROOD)
    romp(c,6,y,124,62,KALK,7)
    c.r(12,y+27,123,y+33,KALK[4]); c.r(11,y+28,124,y+29,KALK[0]); c.r(11,y+30,124,y+32,KALK[2]); slag(c,13,y+34,122,y+36)
    for x in (17,34,92,109): venster(c,x,y+8,10,13,BLW); 
    for x in (23,39,97,113): boog(c,x,y+54,7,17); c.r(x-6,y+43,x-5,y+53,STEEN[4]); c.r(x-7,y+37,x+7,y+38,KALK[4]) if 0 else None
    for x in (23,113): raam(c,x-3,y+42,7,8,TURK)
    for x in (39,97): clump(c,x,y+48,5,BLAD,0); c.r(x-3,y+51,x+3,y+54,KLEI[2]); c.p(x-2,y+46,MAG); c.p(x+2,y+48,MAG)
    gevel(c,68,[4,7,9,10,11,11,11,12,14,17,19,20,20,20],20,147,18); 
    # klokraam met diepte
    for j in range(11): k=min(5,2+j); c.r(68-k,25+j,68+k,25+j,KALK[4])
    c.r(64,34,72,35,KALK[0]); c.r(66,27,70,31,OKER[1]); c.r(66,27,67,31,OKER[0]); c.r(65,32,71,32,OKER[2]); c.p(68,33,OKER[3])
    c.r(67,4,69,8,OKER[4]); c.r(68,4,68,8,OKER[1]); ball(c,68,3,3)
    bol(c,68,50,12); weave(c,49,67,39); venster(c,55,79,10,17,BLW,False); venster(c,71,79,10,17,BLW,False)
    # balkon steekt uit
    c.r(47,99,89,101,STEEN[4]); c.r(46,101,90,111,KALK[4]); c.r(47,102,89,104,KALK[0]); c.r(47,105,89,107,KALK[1]); c.r(47,108,89,110,KALK[2]); c.r(47,92,89,93,IJZER[1]); c.r(47,94,89,94,IJZER[4])
    for x in range(47,90,3): c.r(x,94,x,101,IJZER[4])
    for x in range(48,89): c.p(x,101,BLAD[1+x%2]); (x%4==0) and c.p(x,100,MAG if x%8 else GEEL)
    slag(c,49,112,87,115); scherm(c,51,85,115,6,5); ingang(c,68,146,14,20); return c
def koepel():
    W=120;c=C(W,116); cx=60; cy=64; rx,ry=55,56
    zoom=lambda x: int(12*math.sqrt(max(0,1-((x-cx)/(rx-3.))**2)))  # ronde onderkant
    for x in range(cx-rx+3,cx+rx-2):
        n=(x-cx)/(rx-3); t=0 if n<-.8 else 1 if n<.35 else 2 if n<.78 else 3; yb=94+zoom(x)
        for y in range(cy,yb+1):
            f=yb-y; q=KALK[t]
            if f<7: q=STEEN[4] if f in(0,6) or int(math.asin(max(-1,min(1,n)))*8+20)!=int(math.asin(max(-1,min(1,(x+1-cx)/(rx-3))))*8+20) else STEEN[min(3,max(0,t-(f>3)))]
            elif y<cy+11+zoom(x)//2: q=KALK[min(3,t+2)]
            elif y<cy+14+zoom(x)//2: q=KALK[min(3,t+1)]
            c.p(x,y,q)
    for y in range(9,cy+14):
        for x in range(cx-rx,cx+rx+1):
            nx=(x-cx)/rx; ny=(y-cy)/(ry+0.); rnd=cy+int(9*math.sqrt(max(0,1-nx*nx)))
            if y>rnd or (y<cy and nx*nx+ny*ny>1): continue
            ny=(y-rnd)/(ry+9.); nz=math.sqrt(max(0,1-nx*nx-ny*ny)); l=-.5*nx-.55*ny+.62*nz
            t=0 if ((nx+.38)/.17)**2+(((y-cy)/ry+.52)/.13)**2<1 else 1 if l>.70 else 2 if l>.36 else 3
            u=nx/max(.05,math.sqrt(max(.003,1-ny*ny))); a=math.asin(max(-1,min(1,u)))
            if min(abs(a-.72),abs(a+.72))<.022: t=min(4,t+1)
            if y>rnd-2: t=4
            c.p(x,y,ROOD[max(0,t)])
    # zwarte ring als dikke band
    for x in range(cx-rx-1,cx+rx+2):
        n=(x-cx)/(rx+1); y0=cy+int(9*math.sqrt(max(0,1-n*n)))-1
        for j in range(10): c.p(x,y0+j,IJZER[4] if j in(0,9) else IJZER[1] if j==1 and -.7<n<.2 else IJZER[2] if j<4 and n<.5 else IJZER[3])
    c.outline(KALK[4])
    for x,o in ((26,0),(94,0)):
        for y in range(-7,8):
            for i in range(-7,8):
                d=math.hypot(i*(1.25 if o==0 else 1.05),y)
                if d<=7.3: c.p(x+i,85+o*4+y,KALK[4] if d>6.4 else ROOD[1 if i+y<0 else 3] if d>4.6 else GLAS[4] if i+y<-4 else GLAS[0] if i-y in(1,2) else GLAS[1] if y<1 else GLAS[2])
    # portaal als eigen blok
    m=np.zeros((116,W),bool); m[82:110,cx-18:cx+19]=True; slag(c,cx+20,84,cx+24,104); volume(c,m,9,lambda x,y,d:ROOD[1] if d<8 else ROOD[2],ROOD[4])
    c.r(cx-19,82,cx+19,110,KALK[4]); c.r(cx-18,83,cx+18,109,KALK[1]); c.r(cx-18,83,cx-17,109,KALK[0]); c.r(cx+16,83,cx+18,109,KALK[2])
    for y in range(-14,15):
        for x in range(-14,15):
            d=math.hypot(x,y)
            if d<=14.3: 
                q=KALK[4] if d>13.2 else (WIT if x+y<-2 else KALK[1] if x+y<8 else KALK[3]) if d>9.6 else KALK[4] if d>8.6 else GLAS[4] if x+y<-8 else GLAS[0] if (x-y)%15 in(3,4,5) and y<4 else GLAS[1] if y<2 else GLAS[2]
                c.p(cx+x,69+y,q)
    scherm(c,cx-16,cx+16,82,4,4); ingang(c,cx,109,11,17); return c
def sneeuw():
    """brede berghut: dik besneeuwd dak met overstek, van boven gezien"""
    W=112;c=C(W,124); cx=56; yt=38
    top=lambda x: yt+max(0,abs(x-cx)-9)*8//11
    # houten lijf
    for x in range(cx-42,cx+43):
        l=x<cx-35; r_=x>cx+35; e=(cx-35-x) if l else (x-cx-35) if r_ else 0
        for y in range(top(x)+6,117-e):
            q=(y-2)%7; t=(0 if q==0 else 3 if q==6 else 1)+(1 if r_ else 0); t=max(0,t-(1 if l and t==1 else 0))
            c.p(x,y,PLANK[min(4,t)])
        for y in range(103-e,117-e):
            t=0 if l else 2 if r_ else 1; j=y-103+e
            c.p(x,y,SNEEUW[0 if j<3 else 2] if j<4 else STEEN[4] if j==4 or (x-cx)%10==0 else STEEN[max(0,t-(j<7))] if j<11 else STEEN[t+1])
    for x in (cx-35,cx+35): c.r(x,top(x)+8,x,115,PLANK[4])
    # besneeuwd dak
    m=np.zeros((124,W),bool)
    for x in range(cx-51,cx+52): m[top(x):top(x)+12,x]=True
    for x in range(cx-42,cx+43): slag(c,x,top(x)+12,x,top(x)+16)
    def kl(x,y,d):
        s_=x-cx; t=0 if s_<7 else 1
        if d>27: t+=1
        if s_>=7 and (d*3+x)%19==0: t=2
        if s_<7 and (d*5+x*2)%31==0: t=1
        if s_>44: t=2
        return SNEEUW[t]
    volume(c,m,30,kl,SNEEUW[4])
    # schoorsteen, staat op het rechterdakvlak
    c.r(76,8,93,46,STEEN[4]); c.r(77,14,87,45,STEEN[1]); c.r(88,14,92,45,STEEN[3])
    for y in range(18,45,6): c.r(77,y+4,92,y+4,STEEN[4]); c.r(80+(y//6%2)*4,y-1,80+(y//6%2)*4,y+3,STEEN[3])
    c.r(74,3,95,17,SNEEUW[4]); c.r(75,4,94,11,SNEEUW[0]); c.r(75,12,94,16,SNEEUW[2]); c.r(80,6,89,9,STEEN[4])
    for i in range(18): c.p(76+i,46+i//4,SNEEUW[3]); c.p(76+i,47+i//4,SNEEUW[2])
    g=C(W,124)
    for y,x in zip(*np.nonzero(m)):
        d=y-top(x); s_=x-cx; rag=[0,1,2,2,1,0,1,3,2,1][x%10]
        g.p(x,y,SNEEUW[0 if s_<7 else 1] if d<5+rag//2 else SNEEUW[2] if d<6+rag//2 else ROOD[4] if d in(6+rag//2,11) else ROOD[1 if s_<7 else 2])
    g.outline(SNEEUW[4]); c.at(g,0,0)
    bol(c,cx,59,7)
    for x in (cx-19,cx+10): venster(c,x,67,9,9,ROOD,False,True)
    # balkon met bovenvlak
    c.r(cx-28,81,cx+28,92,HOUT[4]); c.r(cx-27,82,cx+27,86,SNEEUW[0]); c.r(cx-27,87,cx+27,87,SNEEUW[2]); c.r(cx-27,88,cx+27,91,PLANK[1]); c.r(cx-27,90,cx+27,91,PLANK[3])
    for i,n in zip(range(-26,28,6),(4,2,5,3,4,2,5,3,4)): c.r(cx+i,88,cx+i+1,87+n,SNEEUW[0]); c.p(cx+i,88+n,SNEEUW[2])
    slag(c,cx-27,93,cx+29,95)
    for x in (cx-31,cx+22): venster(c,x,93,9,8,ROOD,False,True)
    scherm(c,cx-15,cx+15,89,4,4); ingang(c,cx,116,11,17); return c
def wagon():
    W=112;c=C(W,88)
    for x in range(0,W,9): c.r(x,76,x+5,86,HOUT[4]); c.r(x,76,x+4,83,HOUT[2]); c.r(x,76,x+4,77,HOUT[1]); c.r(x,84,x+4,85,HOUT[3])
    for y in (77,83): c.r(0,y-1,W-1,y+2,IJZER[4]); c.r(0,y-1,W-1,y,IJZER[0]); c.r(0,y+1,W-1,y+1,IJZER[2])
    c.r(8,66,103,76,IJZER[4])
    for x in (18,33,79,94):
        for y in range(-7,8):
            for i in range(-7,8):
                d=math.hypot(i,y)
                if d<=7.4: c.p(x+i,74+y,IJZER[4] if d>6.4 else IJZER[0] if d>5 and i+y<0 else IJZER[2] if d>4.6 else IJZER[4] if d>1.8 and i and y else IJZER[1])
    # bak met afgeschuinde hoeken
    for x in range(4,108):
        l=x<11; r=x>100; e=(11-x)//2 if l else (x-100)//2 if r else 0
        for y in range(36,68-e):
            t=0 if l else 3 if r else 1
            if not(l or r): t=2 if x%8==0 else 0 if x%8==1 else 1
            q=ROOD[t]
            if 55<=y<60: q=KALK[0 if l else 3 if r else 1] if y<59 else KALK[3]
            if y>=63-e: q=IJZER[0 if y==63-e else 2 if y<66-e else 3]
            c.p(x,y,q)
        c.p(x,68-e,IJZER[4])
    for x in (11,100): c.r(x,36,x,67,ROOD[4])
    c.r(3,36,3,64,ROOD[4]); c.r(108,36,108,64,ROOD[4])
    for x,y in ((16,61),(30,53),(83,61),(97,53),(6,50)): c.r(x,y,x+2,y+1,OKER[3]); c.p(x+1,y+2,HOUT[2])
    # tondak van boven gezien
    for i in range(108):
        n=(i-53.5)/54; top=6+int(4*n**6)
        for y in range(top,36):
            v=(y-top)/(35-top); t=1 if v<.18 else 0 if v<.42 else 1 if v<.68 else 2 if v<.88 else 3
            if i%18==17 or i%18==0: t=min(3,t+1)
            if i>98: t=min(3,t+1)
            c.p(2+i,y,IJZER[t])
        c.p(2+i,top-1,IJZER[4]); c.r(2+i,33,2+i,34,IJZER[1]); c.r(2+i,35,2+i,36,IJZER[4])
    c.r(1,8,1,36,IJZER[4]); c.r(110,8,110,36,IJZER[4]); slag(c,5,37,107,41)
    for x in (22,90): # ontluchters met hoogte
        slag(c,x+6,8,x+10,18); c.r(x-6,2,x+6,16,IJZER[4]); c.r(x-5,3,x+5,8,IJZER[0]); c.r(x-5,9,x+5,15,IJZER[2]); c.r(x-4,11,x+4,11,IJZER[4]); c.r(x-4,13,x+4,13,IJZER[4])
    for x in (14,27,76,89): venster(c,x,43,10,9,HOUT,False)
    bol(c,56,19,10); scherm(c,41,71,34,6,5); ingang(c,56,68,11,20)
    for q in range(2): y=69+q*7; a,b=38-q*2,74+q*2; c.r(a-1,y,b+1,y+8,HOUT[4]); c.r(a,y,b,y+3,PLANK[0]); c.r(a,y+4,b,y+6,PLANK[2])
    return c
def schip():
    W=144;c=C(W,148)
    # romp: dek van boven + gebogen boeg
    for x in range(4,140):
        n=(x-72)/68; b=int(round(16*math.sqrt(max(0,1-n**4)))); ya=86; yd=ya+b   # voorrand dek
        for y in range(ya-int(b*.3),yd): c.p(x,y,PLANK[2] if (y-ya)%5==4 else PLANK[1] if (x*5+y)%37 else PLANK[2])
        sm=int(abs(n)**3*14); yb=yd+30-sm
        for y in range(yd,yb+1):
            j=y-yd; l=-n; t=1 if n<-.35 else 2 if n<.45 else 3
            if n<-.8: t=0
            q=PLANK[t]
            if j%7==6: q=PLANK[min(4,t+1)]
            if j%7==0 and j>6: q=PLANK[max(0,t-1)]
            if j<2: q=PLANK[0]
            elif j<8: q=TURK[min(4,(0 if n<-.8 else 1 if n<.3 else 2)+(j>5))]
            elif j==8: q=HOUT[4]
            if y>yb-3: q=PLANK[min(4,t+2)]
            c.p(x,y,q)
    c.outline(HOUT[4])
    # mast met zeil dat bol staat
    c.r(107,4,113,96,HOUT[4]); c.r(108,4,109,95,HOUT[0]); c.r(110,4,110,95,HOUT[1]); c.r(111,4,112,95,HOUT[3]); c.r(104,93,116,98,HOUT[4]); c.r(105,93,115,95,PLANK[0]); c.r(105,96,115,97,PLANK[3])
    s=C(W,148)
    for y in range(12,66):
        v=(y-12)/53; bu=math.sin(v*math.pi); a=78-int(4*bu); b=141+int(1*bu)
        for x in range(a,b):
            u=(x-a)/(b-a); q=int(u*6)%2; l=1-abs(u-.36)*1.7-abs(v-.42)*.7
            t=0 if l>.78 else 1 if l>.35 else 2 if l>-.05 else 3
            s.p(x,y,(ROOD if q else [WIT]+KALK[1:])[min(3,t)])
    for y in range(12,66): # rand van het doek
        xs=np.flatnonzero(s.a[y,:,3]); s.p(xs[0],y,KALK[4]); s.p(xs[-1],y,KALK[4])
    s.outline(KALK[4]); c.at(s,0,0)
    c.r(74,8,143,13,HOUT[4]); c.r(75,9,142,10,HOUT[0]); c.r(75,11,142,12,HOUT[2]); slag(c,78,14,140,16)
    bol(c,110,38,14)
    for j in range(5): c.r(113,1+j,113+13-abs(j-2)*2,1+j,ROOD[1 if j<3 else 2])
    # kajuit
    slag(c,85,82,93,100); y=dak(c,10,30,74,13,16,ROOD); romp(c,12,y,70,98-y,KALK,6)
    venster(c,19,y+9,10,10,ROOD); venster(c,65,y+9,10,10,ROOD)
    gevel(c,47,[4,7,9,10,10,10,11,13,15,16,17,17],33,97,13); bol(c,47,47,7); weave(c,31,57,33); scherm(c,35,59,67,5,4); ingang(c,47,96,10,18)
    # reling volgt de boeg
    for x in range(5,140):
        if 31<x<63: continue
        n=(x-72)/68; yd=86+int(round(16*math.sqrt(max(0,1-n**4))))
        if x%8 in (0,1,2): c.r(x,yd-8,x,yd,HOUT[4] if x%8==2 else PLANK[0 if x%8==0 else 2])
        c.p(x,yd-12,HOUT[4]); c.p(x,yd-11,PLANK[0]); c.p(x,yd-10,PLANK[1]); c.p(x,yd-9,HOUT[4])
    for x,yy in ((20,113),(120,113)):
        for y in range(-6,7):
            for i in range(-6,7):
                d=math.hypot(i,y)
                if 2.4<d<=6.4: c.p(x+i,yy+y,ROOD[4] if d>5.6 or d<3 else (ROOD[1] if i+y<2 else ROOD[2]) if (i>0)==(y>0) else (WIT if i+y<2 else KALK[2]))
    for q in range(43): # loopplank met dikte
        y=103+q; k=q%6; c.r(33,y,61,y,HOUT[4]); c.r(34,y,58,y,PLANK[4] if k==5 else PLANK[0] if k<3 else PLANK[1]); c.r(59,y,60,y,PLANK[3])
    return c
LIJST2=[('Dorpje','klein',dorp,'gras'),('Treinwagon','klein',wagon,'zout'),('Missiepost','middel',missie,'gras'),('Hoogland','middel',hoogland,'puna'),('Paalwoning','middel',jungle,'gras'),('Berghut','middel',sneeuw,'sneeuw'),('Schip','groot',schip,'zee'),('Grote stad','groot',stad,'gras'),('Bolgebouw','groot',koepel,'gras')]
if __name__=='__main__':
    UIT=REPO+'docs/concept/kaarten/proto2/'; S=3; PW,PH=176,184; G=8; T=22
    v=Image.new('RGB',((PW*3+G*4)*S,((PH+T)*3+G)*S),(32,30,48)); d=ImageDraw.Draw(v); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24); B=[]
    for i,(n,m,fn,s) in enumerate(LIJST2):
        o=afwerk(fn()); B.append(o); c=plaat(o,s,fn.__name__); x=G+(i%3)*(PW+G); y=T+(i//3)*(PH+T)
        v.paste(Image.fromarray(c.a).convert('RGB').resize((PW*S,PH*S),0),(x*S,y*S)); d.text((x*S,(y-14)*S),f'{i+1}. {n}',font=f,fill=(248,240,216))
        xs=np.flatnonzero(o.a[...,3].any(0)); br=xs[-1]-xs[0]+1; t=f'{m}, {-(-br//16)} tegels breed'; d.text(((x+PW)*S-d.textlength(t,font=f2),(y-13)*S+4),t,font=f2,fill=(176,170,200))
        print(n,br,o.h,len({tuple(q) for q in o.a[o.a[...,3]>0][:,:3].tolist()}),'kleuren')
    v.save(UIT+'pokemon_centers_r2.png')
