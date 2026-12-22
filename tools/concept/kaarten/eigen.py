"""Eigen Sielo-stijl: alles getekend met dezelfde materialen, tinten en lichtrichting (linksboven)."""
import numpy as np, random, math
from PIL import Image
def hx(*s): return [tuple(int(a[i:i+2],16)&0xF8 for i in (0,2,4)) for a in s]
# licht -> donker, schaduw schuift naar paars; laatste = omlijning van het materiaal
TEJA=hx('ffc890','f09858','d06840','a04440','682c40'); ROOD=hx('ffa088','f06050','d03848','982848','581c40')
BLW=hx('98e0f8','50b0e8','3880d0','3058a0','283468'); KALK=hx('fffff8','f8f0d8','e0d0b8','b8a0a0','685070')
OKER=hx('ffe8a0','f8c868','e0a048','b07048','603848'); TURK=hx('b0f0d8','70d0b8','48a0a0','387088','283858')
ROZE=hx('ffd8d0','f8a8a8','e07890','a85078','582c50'); STEEN=hx('e8e0d8','c0b8b8','9890a0','706880','403858')
HOUT=hx('e8b070','c08050','905840','683c38','402430'); GRAS=hx('d8e890','b0d070','88b858','609850','386848')
BLAD=hx('c8f078','80d058','48a050','287050','183c40'); KLEI=hx('ffc8a0','e89870','c06c58','8c4850','502c48')
PAD=hx('fff0d0','f0d8a8','d8b888','b89078','805868'); GLAS=hx('f8ffff','b8f0f8','70c0e8','4078b8','283868')
GEEL=(248,216,72); WIT=(248,248,248); MAG=(232,64,136); GRO=(72,176,96)
class C:
    def __init__(s,w,h): s.a=np.zeros((h,w,4),np.uint8); s.w,s.h=w,h
    def p(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h: s.a[y,x]=(*c,255)
    def r(s,x0,y0,x1,y1,c): s.a[max(0,y0):y1+1,max(0,x0):x1+1]=(*c,255)
    def at(s,o,x,y):
        for j in range(o.h):
            for i in range(o.w):
                if o.a[j,i,3] and 0<=y+j<s.h and 0<=x+i<s.w: s.a[y+j,x+i]=o.a[j,i]
    def shade(s,x0,y0,x1,y1,ramps):
        """één tint donkerder binnen elke ramp"""
        m={r[i]:r[i+1] for r in ramps for i in range(4)}
        for y in range(max(0,y0),min(s.h,y1+1)):
            for x in range(max(0,x0),min(s.w,x1+1)):
                c=tuple(int(v) for v in s.a[y,x,:3])
                if s.a[y,x,3] and c in m: s.a[y,x,:3]=m[c]
    def outline(s,c):
        al=s.a[...,3]>0; q=np.pad(al,1); e=(q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:])&~al; s.a[e]=(*c,255)
ALLR=[TEJA,ROOD,BLW,KALK,OKER,TURK,ROZE,STEEN,HOUT,GRAS,BLAD,KLEI,PAD,GLAS]
def roof(c,x,y,w,h,R,inset=5):
    """schilddak met bolle pannen"""
    for j in range(h):
        k=max(0,inset-j*inset//max(1,h*2//3)); row=j%6
        for i in range(k,w-k):
            q=(i-w//2)%6; t=[3,2,1,0,1,2][q]
            if row==5: t=min(4,t+2 if q in(0,5) else t+1)
            elif row==4 and q in(0,1,5): t=min(3,t+1)
            if j>h-8: t=min(4,t+(q in(0,1)))
            if i<k+2 and t>0: t-=1
            if i>=w-k-3: t=min(4,t+1)
            c.p(x+i,y+j,R[t])
        c.p(x+k-1,y+j,R[4]); c.p(x+w-k,y+j,R[4])
    for i in range(inset-1,w-inset+1): # nok van dikke halfronde pannen
        q=(i-inset)%8; c.p(x+i,y-3,R[4]); c.p(x+i,y-2,R[0] if q not in(0,7) else R[2]); c.p(x+i,y-1,R[1] if q!=7 else R[3]); c.p(x+i,y,R[2] if q!=7 else R[4]); c.p(x+i,y+1,R[4])
    for i in range(-1,w+1): # onderrand: ronde uiteinden
        q=(i-w//2)%6; c.p(x+i,y+h,R[4] if q in(0,) else R[1] if q in(2,3) else R[2]); c.p(x+i,y+h+1,R[4])
def wall(c,x,y,w,h,R,seed=1):
    rr=random.Random(seed); c.r(x,y,x+w-1,y+h-1,R[1])
    for _ in range(w*h//45):
        a,b=x+rr.randrange(2,w-5),y+rr.randrange(5,max(6,h-8)); t=rr.choice([0,0,2]); 
        for i in range(rr.choice([2,3])): c.p(a+i,b,R[t])
    c.r(x,y,x+w-1,y+3,R[3]); c.r(x,y+4,x+w-1,y+4,R[2])
    c.r(x+1,y+5,x+1,y+h-2,R[0]); c.r(x+w-3,y+5,x+w-2,y+h-2,R[2])
    # plint van passende Inca-stenen
    c.r(x,y+h-7,x+w-1,y+h-1,STEEN[1]); i=0; k=0
    while i<w:
        n=[7,9,6,8][k%4]; k+=1
        c.r(x+i,y+h-7,min(x+w-1,x+i+n-2),y+h-7,STEEN[0]); c.r(x+i,y+h-3,min(x+w-1,x+i+n-2),y+h-2,STEEN[2])
        if i+n-1<w: c.r(x+i+n-1,y+h-7,x+i+n-1,y+h-1,STEEN[4])
        i+=n
    c.r(x,y+h-8,x+w-1,y+h-8,STEEN[4]); c.r(x,y+h-1,x+w-1,y+h-1,STEEN[4])
    c.r(x-1,y,x-1,y+h-1,R[4]); c.r(x+w,y,x+w,y+h-1,R[4])
def window(c,x,y,L,bloem=True):
    c.r(x-4,y-1,x+13,y+11,KALK[4]); c.r(x,y,x+9,y+10,GLAS[2]); 
    for j in range(11):
        for i in range(10):
            if 3<=i+j<=6: c.p(x+i,y+j,GLAS[1])
            if j<2: c.p(x+i,y+j,GLAS[3])
    c.p(x+2,y+3,GLAS[0]);c.p(x+1,y+4,GLAS[0]); c.r(x+4,y,x+5,y+10,L[1]); c.r(x,y+5,x+9,y+5,L[2])
    for sx in (x-3,x+11):
        c.r(sx,y,sx+1,y+10,L[1])
        for j in range(1,11,2): c.r(sx,y+j,sx+1,y+j,L[3])
    c.p(x-4,y-1,KALK[2]) if 0 else None
    if bloem:
        c.r(x-3,y+10,x+12,y+13,HOUT[1]); c.r(x-3,y+13,x+12,y+13,HOUT[3])
        for i in range(-3,13): c.p(x+i,y+10,BLAD[1+(i%2)]); c.p(x+i,y+9,[MAG,BLAD[2],GEEL,BLAD[1]][i%4])
def door(c,x,y,h,L=TURK):
    w=14
    for j in range(h):
        k=[4,2,1,1][j] if j<4 else 0
        for i in range(-2,w+2):
            if k-1<=i+0<=w-k: c.p(x+i,y+j,STEEN[1] if i<1 or j<2 else STEEN[3] if i>w-2 else L[1])
    for j in range(2,h):
        for i in range(1,w-1): c.p(x+i,y+j,L[2] if i in(4,9) else L[1] if i<9 else L[2])
    c.r(x+1,y+2,x+w-2,y+3,L[3]); c.r(x+3,y+6,x+5,y+10,GLAS[1]); c.r(x+8,y+6,x+10,y+10,GLAS[1]); c.r(x+3,y+6,x+10,y+6,L[4]); c.p(x+10,y+14,GEEL); c.p(x+10,y+15,HOUT[2]); c.r(x+6,y+5,x+7,y+h-1,L[3])
    c.r(x-1,y+h-1,x+w,y+h-1,STEEN[0])
def ball(c,cx,cy,r):
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            d=math.hypot(x,y)
            if d<=r+.3:
                q=ROOD[1] if y<0 else WIT
                if y<0 and x+y<-r*.7 and d<r-1: q=ROOD[0]
                if x+y>r*.75: q=ROOD[2] if y<0 else KALK[2]
                if abs(y)<=(1 if r>6 else 0): q=KALK[4]
                if d<=r*.42: q=KALK[4]
                if d<=r*.42-1.1: q=WIT
                if d>r-.8: q=KALK[4]
                c.p(cx+x,cy+y,q)
def weave(c,x,y,w,A=ROOD):
    """aguayo-band: het vaste Sielo-motief, 6 px hoog"""
    c.r(x,y,x+w-1,y,A[4]); c.r(x,y+1,x+w-1,y+1,GEEL); c.r(x,y+2,x+w-1,y+4,A[2]); c.r(x,y+5,x+w-1,y+5,TURK[2]); c.r(x,y+6,x+w-1,y+6,A[4])
    for i in range(w):
        q=(i-w//2)%8
        if q in(3,4,5): c.p(x+i,y+3,WIT)
        if q==4: c.p(x+i,y+2,WIT);c.p(x+i,y+4,WIT)
        if q==0: c.p(x+i,y+3,MAG if A is not ROOD else GEEL)
def house(w,R,M,L,seed=1,balk=False):
    c=C(w+4,68 if not balk else 80); H=30 if not balk else 42; wall(c,3,c.h-H-1,w-2,H,M,seed)
    by=c.h-1
    door(c,w//2-7 if w>60 else 8,by-23,23,L)
    if w>60: window(c,9+3,by-24,L); window(c,w-19,by-24,L)
    else: window(c,w-19,by-24,L)
    if balk:
        y=by-H+6
        for i in range(12,w-10,16): window(c,i,y-1,L,False)
        c.r(4,y+8,w-1,y+10,HOUT[1]); c.r(4,y+8,w-1,y+8,HOUT[0]); c.r(4,y+11,w-1,y+11,HOUT[4])
        for i in range(5,w,4): c.r(i,y+3,i,y+8,HOUT[2])
        c.r(4,y+2,w-1,y+2,HOUT[0]); c.r(4,y+3,w-1,y+3,HOUT[4])
    roof(c,2,3,w,c.h-H-5,R); return c
def center():
    """Pokémon Center: missiegevel met klokgevel, Poké Ball in top, geweven band"""
    W=80;c=C(W,84); wall(c,3,46,W-6,37,KALK,3); roof(c,2,17,W-4,30,ROOD)
    # klokgevel (espadaña) voor het dak
    cx=W//2
    prof=[5,8,10,11,12,12,12,12,12,13,14,16,18,19,20,20,20,20,20,20,20,21,22,24,26,27,27,27,27,27]
    g=C(W,84)
    for j,k in enumerate(prof+[27]*17):
        for i in range(-k,k+1): g.p(cx+i,2+j,KALK[0] if i<-k+2 or j<1 else KALK[2] if i>k-3 else KALK[1])
    g.outline(KALK[4]); c.at(g,0,0)
    for j in range(1,len(prof)):   # sierrand langs de gevelrand
        for s in (-1,1):
            for d in range(min(prof[j-1],prof[j]),prof[j]+1): c.p(cx+s*d,2+j,ROOD[1] if s<0 else ROOD[2])
    ball(c,cx,18,10); weave(c,cx-27,34,55)
    # glazen schuifdeur met luifel
    c.r(cx-13,56,cx+13,82,STEEN[4]); c.r(cx-12,57,cx-1,81,GLAS[1]); c.r(cx+1,57,cx+12,81,GLAS[1])
    for j in range(25):
        for i in range(-12,13):
            if i and (i+j)%19 in(3,4,5): c.p(cx+i,57+j,GLAS[0])
            if i and j>18: c.p(cx+i,57+j,GLAS[2])
    c.r(cx-1,57,cx+1,81,BLW[3]); c.r(cx-12,68,cx+12,68,BLW[2]); 
    for j in range(8):
        for i in range(-17-j//3,18+j//3):
            q=((i+200)//5)%2; c.p(cx+i,48+j,(ROOD[1] if j<6 else ROOD[2]) if q else (WIT if j<6 else KALK[2]))
    c.r(cx-20,56,cx+20,56,ROOD[4]); c.r(cx-17,47,cx+17,47,ROOD[4]); c.r(cx-13,57,cx+13,58,STEEN[4])
    c.r(cx-13,82,cx+13,83,STEEN[0]); 
    window(c,11,57,ROOD); window(c,W-21,57,ROOD); return c
def mart():
    """Mart: markthal met geweven luifel en uitstalling"""
    W=80;c=C(W,76); wall(c,3,38,W-6,37,KALK,5); roof(c,2,6,W-4,30,BLW)
    cx=W//2
    # uithangbord
    c.r(cx-19,14,cx+19,30,HOUT[4]); c.r(cx-18,15,cx+18,29,HOUT[1]); c.r(cx-18,15,cx+18,15,HOUT[0]); c.r(cx-16,17,cx+16,27,KALK[1])
    F={'M':['10001','11011','10101','10001','10001','10001','10001'],'A':['01110','10001','10001','11111','10001','10001','10001'],'R':['11110','10001','10001','11110','10100','10010','10001'],'T':['11111','00100','00100','00100','00100','00100','00100']}
    for k,l in enumerate('MART'):
        for j,r in enumerate(F[l]):
            for i,b in enumerate(r):
                if b=='1': c.p(cx-13+k*7+i,19+j,BLW[3])
    # luifel over de hele breedte
    for j in range(11):
        for i in range(4,W-4):
            q=((i+2)//6)%2; f=j>7
            if j==10 and (i+2)%6 in(0,5): continue
            c.p(i,44+j,(BLW[2] if f else BLW[1] if j>1 else BLW[0]) if q else (KALK[2] if f else WIT))
    c.r(4,43,W-5,43,BLW[4])
    for i in range(4,W-4): c.p(i,(55 if (i+2)%6 not in(0,5) else 54),BLW[4])
    c.shade(4,56,W-5,58,[KALK])
    c.r(cx-12,57,cx+12,75,STEEN[4]); c.r(cx-11,58,cx-1,74,GLAS[1]); c.r(cx+1,58,cx+11,74,GLAS[1]); c.r(cx-11,58,cx+11,59,GLAS[3])
    for j in range(17):
        for i in range(-11,12):
            if i and (i+j)%17 in(3,4): c.p(cx+i,58+j,GLAS[0])
    # kratten met fruit
    for x0,cols in ((9,(ROOD[1],OKER[1])),(W-26,(GRO,GEEL))):
        c.r(x0,66,x0+16,75,HOUT[4]); c.r(x0+1,67,x0+15,70,HOUT[1]); c.r(x0+1,72,x0+15,74,HOUT[1]); c.r(x0+1,67,x0+15,67,HOUT[0]); c.r(x0+8,67,x0+8,74,HOUT[4])
        for n in range(5):
            q=cols[n*2//5]
            for dy,dx in ((0,1),(0,2),(1,0),(1,1),(1,2),(1,3),(2,0),(2,1),(2,2),(2,3)): c.p(x0+1+n*3+dx,63+dy,q)
            c.p(x0+2+n*3,64,WIT)
    return c

def gym():
    """gym: brede hal met tempeltrap, zuilen en geweven fries"""
    W=96; c=C(W,84); wall(c,3,40,W-6,43,OKER,8); roof(c,2,6,W-4,33,TURK,7); cx=W//2
    weave(c,3,41,W-6)
    for x in (8,24,W-31,W-15):
        c.r(x,50,x+6,82,KALK[4]); c.r(x+1,50,x+5,81,KALK[1]); c.r(x+1,50,x+1,81,KALK[0]); c.r(x+5,50,x+5,81,KALK[3]); c.r(x-1,48,x+7,50,KALK[4]); c.r(x,49,x+6,49,KALK[0]); c.r(x-1,79,x+7,82,KALK[4]); c.r(x,80,x+6,81,KALK[1])
    for x in (16,W-25): c.r(x,54,x+8,72,GLAS[4]); c.r(x+1,55,x+7,71,GLAS[2]); c.r(x+1,55,x+3,60,GLAS[0]); c.r(x+4,55,x+4,71,GLAS[4]); c.r(x+1,63,x+7,63,GLAS[4])
    c.r(cx-13,54,cx+12,83,HOUT[4]); c.r(cx-12,55,cx+11,82,HOUT[1])
    for i in range(-12,12,4): c.r(cx+i,55,cx+i,82,HOUT[2])
    c.r(cx-1,55,cx,82,HOUT[4]); c.r(cx-12,55,cx+11,56,HOUT[3]); ball(c,cx-1,67,5)
    # zonneschild op het dak
    for y in range(-13,14):
        for x in range(-13,14):
            d=math.hypot(x,y); t=(math.atan2(y,x)/math.pi*8)%2
            if d<8.6 or (d<13 and t<(13-d)/4.6): c.p(cx+x,21+y,OKER[4] if 7.6<d<8.6 else OKER[0] if x+y<-4 and d<8 else OKER[1] if d<8 else GEEL)
    for x,y in ((-3,-2),(-3,-1),(3,-2),(3,-1),(-2,3),(-1,4),(0,4),(1,4),(2,3)): c.p(cx+x,21+y,OKER[4])
    return c
def clump(b,cx,cy,r,R,rr):
    """één bladpluk: licht linksboven, donkere onderkant, rafelrand"""
    for y in range(-r-1,r+2):
        for x in range(-r-1,r+2):
            d=math.hypot(x*.9,y*1.1); e=r+(.8 if (x*3+y*5)%4==0 else 0)
            if d>e: continue
            l=(-x*.55-y*.95)/r; t=0 if l>.75 else 1 if l>.25 else 2 if l>-.35 else 3
            if d>r-.7 and l<0: t=4 if l<-.5 else 3
            b.p(cx+x,cy+y,R[t])
def tree(seed=0,vrucht=MAG,w=32,h=48,R=BLAD):
    rr=random.Random(seed); c=C(w,h); cx=w//2
    for j in range(h-14,h-1):
        k=3+(j>h-4)*2; c.r(cx-k,j,cx+k-1,j,HOUT[2]); c.r(cx-k,j,cx-k+1,j,HOUT[1]); c.r(cx+k-2,j,cx+k-1,j,HOUT[3])
    c.outline(HOUT[4]); b=C(w,h); pts=[]
    for ring,(n,rad) in enumerate(((1,0),(6,6),(10,9.5))):
        for i in range(n):
            a=2*math.pi*(i+rr.random()*.5)/n; pts.append((cx+int(round(rad*math.cos(a)*(w/32))),16+int(round(rad*.95*math.sin(a))),5))
    for x,y,r in sorted(pts,key=lambda p:-p[1]): clump(b,x,y,r,R,rr)
    b.outline(R[4]); c.at(b,0,2)
    if vrucht:
        for _ in range(4):
            x,y=cx+rr.randrange(-10,9),8+rr.randrange(0,18); c.p(x,y,vrucht);c.p(x+1,y,vrucht);c.p(x,y+1,vrucht);c.p(x+1,y+1,ROOD[3]);c.p(x,y,WIT)
    return c
def palm(seed=0):
    c=C(48,64); rr=random.Random(seed)
    for j in range(40):
        x=24+int(5*math.sin(j/40*1.5)); y=62-j
        for i in range(-3,3): c.p(x+i,y,HOUT[1] if i<-1 else HOUT[2] if i<1 else HOUT[3])
        if j%5==0: c.r(x-3,y,x+2,y,HOUT[3])
    c.outline(HOUT[4]); b=C(48,64); tx,ty=28,22
    for a,L in ((200,21),(-20,18),(160,22),(20,18),(235,17),(-60,16),(130,17),(55,16),(270,13)):
        for s in range(L*2):
            t=s/(L*2); x=tx+math.cos(math.radians(a))*L*t; y=ty+math.sin(math.radians(a))*L*.55*t+9*t*t-4*math.sin(t*3)
            for k in range(-1,5 if t<.85 else 2):
                if k>1 and (s//2)%2: continue
                b.p(int(x),int(y)+k,BLAD[0 if k==-1 else 1 if k==0 else 2 if k<3 else 3])
    b.outline(BLAD[4]); c.at(b,0,0)
    for x,y in ((25,24),(29,25),(27,27)): c.r(x,y,x+2,y+2,HOUT[3]); c.p(x,y,HOUT[0])
    return c
def bush(seed=0,bloem=None):
    b=C(16,16); rr=random.Random(seed)
    for x,y,r in ((8,10,4),(4,10,3),(12,10,3),(8,6,4),(5,7,3),(11,7,3)): clump(b,x,y,r,BLAD,rr)
    b.outline(BLAD[4])
    if bloem:
        for x,y in ((4,6),(9,4),(12,8),(6,10)): b.r(x,y,x+1,y+1,bloem); b.p(x,y,WIT)
    return b
def boot():
    """vissersboot op het meer"""
    c=C(48,32)
    for j in range(12):
        k=[0,0,0,1,1,2,3,4,5,7,9,12][j]; c.r(2+k,16+j,45-k,16+j,[ROOD[0],ROOD[1],ROOD[1],WIT,TURK[1],TURK[2],TURK[2],TURK[2],TURK[3],TURK[3],TURK[3],TURK[4]][j])
    c.r(6,17,41,20,HOUT[3]); c.r(7,20,40,20,HOUT[2]); c.r(16,6,31,17,KALK[1]); c.r(16,6,17,17,KALK[0]); c.r(29,6,31,17,KALK[2]); c.r(19,9,27,13,GLAS[2]); c.r(19,9,22,11,GLAS[0]); c.r(13,3,34,5,ROOD[1]); c.r(13,5,34,5,ROOD[2]); c.outline(KALK[4]); return c
def lamp(c,x,y):
    c.r(x+2,y+8,x+4,y+29,STEEN[4]); c.r(x+3,y+8,x+3,y+28,STEEN[2]); c.r(x,y+28,x+6,y+31,STEEN[4]); c.r(x+1,y+29,x+5,y+30,STEEN[1])
    c.r(x,y,x+6,y+8,STEEN[4]); c.r(x+1,y+1,x+5,y+7,OKER[0]); c.r(x+2,y+2,x+3,y+4,WIT); c.r(x+1,y-1,x+5,y-1,STEEN[4])
def flowers(c,x,y):
    for k,(dx,dy) in enumerate(((0,3),(6,0),(9,6),(3,8))):
        q=[MAG,GEEL,WIT][k%3]
        for a,b in((0,0),(2,0),(1,-1),(1,1)): c.p(x+dx+a,y+dy+b,q)
        c.p(x+dx+1,y+dy,OKER[2]); c.p(x+dx+1,y+dy+2,GRAS[4]); c.p(x+dx,y+dy+3,GRAS[3]); c.p(x+dx+2,y+dy+3,GRAS[3])
