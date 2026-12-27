"""Decor van gym 8 (Cosmic, Astrazonas): de ruimte met sterren en nevels, een zwart gat, brokken puin en alles uit de sterrenwacht. Vel: python3 planeten_decor.py uit.png"""
from gyms import *
import gba,sys
RUIMTE=hx('f8f8ff','a8a0f0','383078','281858','180c38'); NEVEL=hx('502080','401c70','301858','241048','180c38'); NEVELK=hx('8838a8','782c98','682890','582488','502080'); NEVEL2=hx('205088','1c4880','1c3060','181c48','180c38'); NEVELK2=hx('3880b0','3070a0','286098','205890','205088')
VLOER8=hx('fff8f0','f0e0e0','d8c0d8','a890c0','605088'); KOPER=GOUD; PUIN=hx('ffd0a8','d89880','a06068','683c50','301c30')
IJZ=hx('d8e0f0','98a8c8','6070a0','404878','201c48')
MOS=BLAD
def bui(T,P,r,R,**k): f,X,Z=kabel(P,r); T.zet(f,None,R,x=X,z=Z,**k)
def schoon(c,n=3):
    """losse pixels op de grens tussen twee tinten wegnemen"""
    for _ in range(n):
        a=c.a.copy()
        for y in range(1,c.h-1):
            for x in range(1,c.w-1):
                if not a[y,x,3]: continue
                m=a[y,x].tobytes(); b=[a[y+j,x+i].tobytes() for j,i in ((-1,0),(1,0),(0,-1),(0,1))]
                if m in b: 
                    if b.count(m)>1: continue
                    ro=[a[y+j,x+i].tobytes() for j in (-1,0,1) for i in (-1,0,1) if (j or i)]
                    if ro.count(m)>2: continue
                k=max(set(b),key=b.count)
                if b.count(k)>=3 and k[3]: c.a[y,x]=np.frombuffer(k,np.uint8)
    return c
def af(T,uit=NACHT[4],slag=40):
    c=schoon(T.teken(slag=slag)); c.outline(uit); yy=np.flatnonzero(c.a[...,3].any(1)); u=C(c.w,yy[-1]-yy[0]+1); u.a[:]=c.a[yy[0]:yy[-1]+1]; return u
# ---- ruimte: tegels van 16x16 die tussen vier hoeken overlopen; ruis is overal dezelfde, dus er blijven weinig tegels over
_r=np.random.RandomState(4); _g=_r.rand(8,8)
def ruis16(n=16):
    yy,xx=np.mgrid[0:n,0:n]; o=np.zeros((n,n))
    for m,a in ((4,.55),(8,.3),(16,.15)):
        g=np.random.RandomState(m).rand(m,m); x=xx*m/n; y=yy*m/n; i,j=x.astype(int),y.astype(int); fx,fy=x-i,y-j; q=lambda b,c:g[(j+b)%m,(i+c)%m]; o+=a*((q(0,0)*(1-fx)+q(0,1)*fx)*(1-fy)+(q(1,0)*(1-fx)+q(1,1)*fx)*fy)
    return (o-o.min())/(o.max()-o.min())
RUIS=ruis16()
def nevel(a,b,c,d,R):
    """a b / c d: hoeken met nevel (1) of leeg (0)"""
    q=(np.arange(16)+.5)/16; X,Y=np.meshgrid(q,q); v=(a*(1-X)+b*X)*(1-Y)+(c*(1-X)+d*X)*Y; w=v+(RUIS-.5)*np.where(v>.9,.48,.5)*np.minimum(1,v*3)
    t=np.where(w<.30,4,np.where(w<.44,3,np.where(w<.58,2,np.where(w<.74,1,0)))); o=C(16,16); o.a[...,:3]=np.array(R,np.uint8)[t]; o.a[...,3]=255; return o
def ster(n):
    """losse sterren, doorzichtig, 8x8 of 16x16"""
    c=C(16,16) if n>9 else C(8,8); Q=RUIMTE
    if n<4: x,y=((1,2),(5,1),(3,5),(6,6))[n]; c.p(x,y,Q[(1,1,2,1)[n]])
    elif n<6: c.p((2,5)[n-4],3,Q[0]); c.p((6,1)[n-4],6,Q[2])
    elif n<8: x=3; c.p(x,3,Q[0]); [c.p(x+i,3+j,Q[(1,2)[n-6]]) for i,j in ((1,0),(-1,0),(0,1),(0,-1))]
    elif n<10: c.p(4,4,GOUD[1] if n==8 else PAARS[0]); c.p(1,1,Q[2])
    elif n==10:                                                  # grote fonkelster
        for i in range(-6,7): k=Q[0] if abs(i)<3 else Q[1] if abs(i)<5 else Q[2]; c.p(8+i,8,k); c.p(8,8+i,k)
        for i,j in ((1,1),(-1,1),(1,-1),(-1,-1)): c.p(8+i,8+j,Q[1]); c.p(8+2*i,8+2*j,Q[2])
    return c
def melkweg():
    c=C(32,16)
    for y in range(16):
        for x in range(32):
            i,j=x-15.5,(y-7.5)*2.1+(x-15.5)*.35; r=math.hypot(i,j); a=math.atan2(j,i); s=math.cos(2*(a-math.log(r+1)*2.1)); v=(1-r/15.5)*1.3+s*.45*(r>3)
            if r<15: k=0 if v>1.05 else 1 if v>.8 else 2 if v>.55 else 3 if v>.32 else 9; k<9 and c.p(x,y,[(248,248,248),PAARS[0],PAARS[2],PAARS[3]][k])
    return c
# ---- zwart gat: gloeiende schijf die voorlangs gaat en door de zwaartekracht ook erboven en eronder te zien is
SCHIJF=hx('fff8e0','ffe098','ffb850','f07838','c04840','803050')                 # zes stappen; draaien mee met elke tik (paletwissel)
SCHIJF2=hx('f8c890','f09858','d06840','a04040','702c40','481c40')
LICHT=hx('fffff0')
def gat(W=128,H=80,R=19):
    c=C(W,H); cx,cy=W/2-.5,H/2-.5
    def band(a,r,snel=1.): return int(((a/(2*math.pi)*12+math.log(max(r,1))*5*snel)%6))
    for y in range(H):
        for x in range(W):
            i,j=x-cx,y-cy; r=math.hypot(i,j); a=math.atan2(j,i); k=None
            e=math.hypot(i,j*4.6); g=math.atan2(j*4.6,i)          # schijf plat in beeld
            boog=R+3.5+ (6.5+2.5*math.cos(a+math.pi/2) if j<0 else 2.5)                                  # lichtboog erboven dik, eronder dun
            if r<R: k=(0,0,0)
            elif r<R+1.6: k=LICHT[0]
            elif R+3<=r<boog: b=band(a,r); k=(SCHIJF if r<boog-2.2 else SCHIJF2)[b]
            if e<62 and e>R+4.5 and (j>-1.5 or r>R+1.6):
                b=band(g,e); d=(e-R)/(62-R); n=RUIS[y%16,x%16]
                if not (d>.72 and n<(d-.72)*3 and (abs(j)>2.5 or d>.94)): k=(SCHIJF if d<.52 else SCHIJF2)[b]
                elif k is None: k=None
            if k is not None: c.p(x,y,k)
    return c
def rots(s,r):
    """zwevend rotsblok"""
    w=int(r*2+6); T=Toneel(w,int(r*3)+8,int(r*2)+6); X,Y,Z=w/2,r*2+3,r+2; q=np.random.RandomState(s).rand(12)*6.28
    f=lambda x,y,z:np.sqrt((x-X)**2+((y-Y)*1.4)**2+((z-Z)*1.05)**2)-r*(.86+.10*np.sin((x-X)*2.6/r+q[0])*np.cos((z-Z)*3.1/r+q[1])+.09*np.sin((y-Y)*3/r+(z-Z)*2/r+q[2]))
    kr=[(math.cos(q[3+i])*r*.45,math.sin(q[6+i])*r*.45,r*.26) for i in range(3)]
    def stof(p):
        d=np.zeros(len(p.x))
        for a,b,g in kr: h=np.hypot(p.x-X-a,p.z-Z-b); d=np.where(h<g,1.1,np.where(h<g+1.2,-.8,d))
        return d
    T.zet(f,stof,PUIN); return af(T,PUIN[4])
def puin():
    """wolk van brokken op een baan, binnen 32x32 rond het midden van de cel: een groot brok, een kleiner en gruis"""
    c=C(32,32)
    for s,r,X,Y in ((3,2.2,25,4),(1,2.6,5,24),(6,2.2,14,28),(4,6.6,11,11),(5,4.6,23,20)): o=rots(s,r); y,x=np.nonzero(o.a[...,3]); o=o.a[y.min():y.max()+1,x.min():x.max()+1]; q=C(o.shape[1],o.shape[0]); q.a[:]=o; c.at(q,X-q.w//2,Y-q.h//2)
    return c
# ---- baan: op elke plek een sterretje, ertussen stippen; hier en daar een pijltje in de draairichting
PIJL={(1,0):'..X..|...X.|XXXXX|...X.|..X..',(1,1):'.XXXX|...XX|..X.X|.X..X|X....'}
def pijl(c,X,Y,dx,dy,k,uit):
    """pijl van 5x5 met het midden op (X,Y)"""
    A=np.array([[q=='X' for q in r] for r in PIJL[1,abs(dx*dy)].split('|')])
    if dx*dy: A=A[::-1]                                          # wijst nu naar rechtsonder
    if dx*dy: A=A if dx>0 else A[:,::-1]; A=A if dy>0 else A[::-1]
    elif dy: A=A.T if dy>0 else A.T[::-1]
    elif dx<0: A=A[:,::-1]
    for j,i in zip(*np.nonzero(A)): c.p(X+i-2,Y+j-2,k)
# ---- de sterrenwacht
def zuil8(h=26):
    T=Toneel(20,h+26,h+20); T.zet(cil(10,h+16,6.4,4,0,h),lambda q:np.where((I(q.z)==4)|(I(q.z)==h-5),1.2,np.where(I(q.x)%4==0,.5,0)),STEEN,z=(0,h)); T.zet(cil(10,h+16,8,5,0,3),None,GOUD,z=(0,3)); T.zet(cil(10,h+16,8,5,h-3,h),None,GOUD,z=(h-3,h)); c=T.teken(); c.outline(NACHT[4]); yy=np.flatnonzero(c.a[...,3].any(1)); u=C(20,yy[-1]-yy[0]+10); u.at(_snij(c,yy),0,9); kogel(u,10,13,6); return u
def _snij(c,yy): u=C(c.w,yy[-1]-yy[0]+1); u.a[:]=c.a[yy[0]:yy[-1]+1]; return u
def kijker():
    """grote koperen kijker op een houten driepoot, voet 2x1"""
    T=Toneel(44,72,54); y=58
    for a,b in ((-9,5),(9,5),(0,-6)): bui(T,[(20,y,17),(20+a,y+b,0)],1.6,HOUT)
    T.zet(cil(20,y,4,3,15,19),None,IJZ,x=(14,26),z=(14,20)); bui(T,[(11,y+4,16,3),(20,y,21,4),(29,y-4,27.5,4.8)],4,NACHT); bui(T,[(29,y-4,27.5,6),(32,y-5,29.5,6)],6,GOUD); bui(T,[(18,y+1,20,4.8),(21,y-.5,21.8,5)],5,GOUD); bui(T,[(8.5,y+5.5,14.5,2.4),(10.5,y+4.5,15.6,2.6)],2.4,GOUD)
    return af(T)
def orrery():
    """planetenmodel op een tafel: draai je eraan, dan staat de zaal weer als in het begin. Voet 2x1"""
    T=Toneel(40,64,54); X,y=20,48
    for i,j in ((-9,-3),(9,-3),(-10,4),(10,4)): bui(T,[(X+i*.75,y+j*.6,12),(X+i,y+j,0)],1.5,HOUT)
    T.zet(cil(X,y,4,3,5,12),None,GOUD,z=(5,12)); T.zet(cil(X,y,16,8.6,12,16),lambda q:np.where(q.nz>.6,np.where(np.abs(np.hypot((q.x-X)/16,(q.y-y)/8.6)-.68)<.07,-.9,.4),np.where(I(q.z)==14,.6,0)),NACHT,z=(12,16)); T.zet(cil(X,y,1.4,1.2,16,32),None,GOUD,x=(17,23),z=(16,32))
    T.zet(bol(X,y,30,5,3,4.2),None,GLOED,x=(14,26),z=(24,36),schaduw=False)
    for a,b,h,r,R in ((-13,2,24,3.1,HERA),(12,4,21,3.6,ROOD),(7,-5,27,2.5,TURK)): bui(T,[(X,y,h),(X+a,y+b,h)],.75,GOUD); T.zet(bol(X+a,y+b,h+1.5,r,r*.6,r*.84),None,R,x=(X+a-r-1,X+a+r+1),z=(h-3,h+6))
    return af(T)
def poortring(aan=True):
    """staande koperen ring met een draaikolk van sterren: de weg terug. Voet 2x1"""
    c=C(34,40); cx,cy=16.5,18.5
    for y in range(40):
        for x in range(34):
            i,j=x-cx,(y-cy)*.94; r=math.hypot(i,j); a=math.atan2(j,i)
            if r<11.6: v=math.cos(2*a+r*.62); k=RUIMTE[4] if r>10.8 else RUIMTE[0] if r<1.8 else (PAARS[1] if v>.55 else PAARS[2] if v>.05 else NACHT[2] if v>-.5 else NACHT[3]); c.p(x,y,k)
            elif r<16.4: k=NACHT[4] if r>15.5 or r<12.4 else GOUD[0] if i+j<-9 else GOUD[1] if i+j<6 else GOUD[2] if i+j<15 else GOUD[3]; c.p(x,y,k)
    for t in range(8):
        a=t*math.pi/4+.39; x,y=round(cx+14*math.cos(a)),round(cy+14.9*math.sin(a)); c.r(x-1,y-1,x,y,HERA[1]); c.p(x-1,y-1,WIT)
    c.r(5,34,28,39,NACHT[4]); c.r(6,35,27,38,STEEN[1]); c.r(6,35,27,35,STEEN[0]); c.r(6,38,27,38,STEEN[2]); return c
def kast(n=0):
    """kast met sterrenkaarten en rare potten, voet 2x1"""
    c=C(32,42); H_=HOUT; r=random.Random(n+3); c.r(0,0,31,41,H_[4]); c.r(1,1,30,6,H_[1]); c.r(1,1,30,1,H_[0]); c.r(1,7,30,7,H_[3])
    for y in (8,19,30):
        c.r(1,y,30,y+9,H_[3]); c.r(2,y,29,y+8,NACHT[4]); c.r(1,y+9,30,y+9,H_[0]); c.r(1,y+10,30,y+10,H_[2]); x=3
        while x<27:
            q=r.randrange(5)
            if q<3: R=(ROOD,TURK,HERA,GOUD,PAARS)[r.randrange(5)]; h=r.choice((6,7,7)); c.r(x,y+9-h,x+2,y+8,R[1]); c.r(x,y+9-h,x,y+8,R[0]); c.r(x+2,y+9-h,x+2,y+8,R[3]); c.p(x+1,y+11-h,GOUD[0]); x+=3
            elif q==3: 
                if x>19: x+=2; continue
                for u,v in ((0,5),(4,5),(2,1)):                    # opgerolde kaarten, op de kop gezien
                    c.r(x+u,y+v,x+u+3,y+v+3,KALK[1]); c.r(x+u,y+v,x+u+2,y+v,KALK[0]); c.r(x+u+1,y+v+1,x+u+2,y+v+2,HOUT[2]); c.r(x+u+3,y+v+1,x+u+3,y+v+3,KALK[3]); c.r(x+u,y+v+3,x+u+3,y+v+3,KALK[3])
                x+=9
            else: c.r(x,y+3,x+5,y+8,HERA[2]); c.r(x+1,y+2,x+4,y+8,HERA[1]); c.p(x+1,y+4,WIT); c.r(x+2,y+5,x+3,y+6,GOUD[1]); x+=7
    c.r(0,0,0,41,H_[4]); c.r(1,1,1,40,H_[1]); c.r(30,1,30,40,H_[2]); c.r(31,0,31,41,H_[4]); return c
def tafel():
    """werktafel met een uitgerolde sterrenkaart, voet 2x1"""
    c=C(32,28); H_=HOUT; c.r(0,4,31,17,H_[4]); c.r(1,5,30,14,H_[1]); c.r(1,5,30,5,H_[0]); c.r(1,15,30,16,H_[2])
    for x in (1,27): c.r(x,17,x+3,27,H_[4]); c.r(x+1,17,x+2,26,H_[1])
    c.r(5,3,26,13,NACHT[4]); c.r(6,4,25,12,NACHT[2]); c.r(4,3,5,13,KALK[2]); c.r(26,3,27,13,KALK[2]); c.r(4,3,4,13,KALK[0]); c.r(26,3,26,13,KALK[0])
    S=[(8,9),(12,6),(16,8),(20,5),(23,10)]
    for a,b in zip(S,S[1:]): lijntje(c,*a,*b,NACHT[0])
    for x,y in S: c.p(x,y,WIT)
    return c
def lamp8():
    """lantaarn met een gevangen ster"""
    c=C(16,34); c.r(6,14,9,31,NACHT[4]); c.r(7,14,8,30,GOUD[1]); c.r(8,14,8,30,GOUD[2]); c.r(3,30,12,33,NACHT[4]); c.r(4,31,11,32,GOUD[1]); c.r(4,31,11,31,GOUD[0])
    for y in range(16):
        for x in range(16):
            i,j=x-7.5,y-7.5; r=math.hypot(i,j)
            if r<7.6: k=NACHT[4] if r>6.6 else HERA[2] if r>5.4 else HERA[1]; c.p(x,y,k)
    for i in range(-4,5): c.p(7+(i>0)*1 if False else 7,7+i,GOUD[0] if abs(i)<3 else GOUD[1]); c.p(8,7+i,GOUD[0] if abs(i)<3 else GOUD[1]); c.p(7+i,7,GOUD[0]); c.p(8+i-(i==4),8,GOUD[0])
    c.r(6,6,9,9,WIT); c.p(4,3,WIT); c.p(3,4,WIT); return c
def varen():
    """jungleplant in een pot: buiten is het nog steeds Astrazonas"""
    c=C(20,28); B=BLAD
    for s,a,l in ((-1,8,10),(1,8,10),(-1,4,13),(1,4,13),(-1,12,6),(1,12,6)):
        for i in range(l):
            t=i/l; x=9.5+s*i*.72; y=19-a*math.sin(t*2.3)*1.25; c.r(int(x)-1,int(y),int(x)+1,int(y)+1,B[2]); c.p(int(x),int(y),B[0] if i%3==0 else B[1])
    c.r(8,8,11,18,B[2]); c.r(9,6,10,18,B[1]); c.outline(B[4]); c.r(4,18,15,27,NACHT[4]); c.r(5,19,14,26,HERA[2]); c.r(5,19,7,26,HERA[1]); c.r(4,18,15,20,NACHT[4]); c.r(5,18,14,19,HERA[1]); c.r(8,22,11,23,GOUD[1]); return c
def maan(R=STEEN,r=12):
    """maansteen op een sokkel"""
    T=Toneel(32,52,46); T.zet(doos(6,26,28,42,0,9),lambda q:np.where(abs(I(q.z)-4)<1,1,0),NACHT,z=(0,9)); T.zet(doos(5,27,27,43,8,10),None,GOUD,z=(8,10)); X,Y,Z=16,35,9+r
    kr=[(-4,4,3),(5,1,2.4),(-1,-5,2.8),(6,-6,1.6),(-8,-2,1.6)]
    def st(q):
        d=np.zeros(len(q.x))
        for a,b,g in kr: h=np.hypot(q.x-X-a,q.z-Z-b); d=np.where(h<g,1.0,np.where(h<g+1,-.7,d))
        return d
    T.zet(bol(X,Y,Z-2,r,r*.6,r*.80),st,R,z=(9,42)); return af(T)
def wandkaart(n=0):
    """ingelijste sterrenkaart"""
    c=C(28,22); c.r(0,0,27,21,NACHT[4]); c.r(1,1,26,20,GOUD[1]); c.r(1,1,26,1,GOUD[0]); c.r(2,20,26,20,GOUD[2]); c.r(3,3,24,18,NACHT[4]); c.r(4,4,23,17,NACHT[2])
    S=([(6,13),(9,8),(13,10),(17,6),(21,8),(19,14)],[(7,7),(11,12),(16,13),(20,9),(15,6),(11,12)])[n]
    for a,b in zip(S,S[1:]): lijntje(c,*a,*b,NACHT[1])
    for x,y in S: c.r(x,y,x+1,y+1,WIT)
    return c
def raam8(n=0):
    """rond venster met een planeet"""
    c=C(24,24); R=(ROOD,TURK,PAARS)[n]
    for y in range(24):
        for x in range(24):
            i,j=x-11.5,y-11.5; r=math.hypot(i,j)
            if r<11.8: k=NACHT[4] if r>10.9 or 7.9<r<=8.6 else (GOUD[0] if i+j<-7 else GOUD[1] if i+j<7 else GOUD[2]) if r>8.6 else RUIMTE[3]; c.p(x,y,k)
            q=math.hypot(i-1,j-2)
            if r<7.9 and q<4.6: c.p(x,y,R[1] if (i-1)+(j-2)<-1 else R[2] if (i-1)+(j-2)<4 else R[3])
    c.p(6,8,WIT); c.p(9,5,RUIMTE[1]); c.p(17,6,WIT); c.p(6,14,RUIMTE[1]); return c
def reus(r=46):
    """de grote geringde planeet achter de leader"""
    W,H=2*r+72,2*r+8; c=C(W,H); cx,cy=W/2-.5,H/2-.5; G5=GOUD
    def ring(voor):
        for y in range(H):
            for x in range(W):
                i,j=x-cx,(y-cy)-(x-cx)*-.13; e=math.hypot(i,j*4.2)/(r+34)
                if .69<e<1 and (j>0)==voor and not(.86<e<.885): c.p(x,y,G5[0] if .74<e<.79 or .93<e<.96 else G5[2] if e>.96 or .82<e<.86 else G5[1])
                elif (.675<e<=.69 and not voor or 1<=e<1.018 or .86<e<.885) and (j>0)==voor: c.p(x,y,G5[3] if e<.95 and e>.7 else NACHT[4])
    ring(False)
    for y in range(H):
        for x in range(W):
            i,j=(x-cx)/r,(y-cy)/r; d=i*i+j*j
            if d<1:
                z=math.sqrt(1-d); l=-.5*i-.55*j+.66*z; b=j+i*.16+.05*math.sin(i*7+j*3); s=math.sin(b*15)*.5+math.sin(b*7+1)*.5; t=2.6-2.5*l+s*.55; k=max(0,min(3,int(t+.5+(RUIS[y%16,x%16]-.5)*.0))); R=PAARS if s>-.35 else HERA; c.p(x,y,R[k] if d<.957 else NACHT[4])
    for y in range(H):                                           # schaduw van de ring op de bol
        for x in range(W):
            i,j=x-cx,(y-cy)+(x-cx)*.13; e=math.hypot(i,(j+5)*4.2)/(r+34); d=math.hypot(x-cx,y-cy)
            if d<r*.97 and j<4 and .72<e<1 and j>-9:
                q=tuple(int(v) for v in c.a[y,x,:3])
                for R in (PAARS,HERA):
                    if q in R: c.p(x,y,R[min(3,R.index(q)+1)])
    ring(True); return c
if __name__=='__main__':
    O=[gat(),puin(),melkweg(),kijker(),orrery(),poortring(),kast(),tafel(),lamp8(),varen(),maan(),zuil8(),wandkaart(),wandkaart(1),raam8(),raam8(1),raam8(2),reus()]
    S=C(560,330); S.r(0,0,559,329,RUIMTE[4]); x=y=4; h=0
    for o in O:
        if x+o.w>555: x=4; y+=h+4; h=0
        S.at(o,x,y); x+=o.w+4; h=max(h,o.h)
    for i in range(16): S.at(nevel(i&1,i>>1&1,i>>2&1,i>>3&1,NEVEL),4+i*18,300)
    for i in range(11): S.at(ster(i),300+i*18,300)
    Image.fromarray(S.a[...,:3]).resize((1120,660),0).save(sys.argv[1])
