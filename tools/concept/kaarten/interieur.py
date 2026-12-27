"""Interieurs ronde 2 (27 dec): kamers uit echte Game Freak-meubels en -vloeren (echt.py), per kamer één kleurenset, plus een paar eigen stukken in dezelfde tekenregels:
leiblauwe omlijning, groot bovenvlak, smalle voorkant, licht van linksboven, kleden zijn rechthoeken en liggen plat."""
import sys,colorsys,math,os
import numpy as np
from eigen import C
from gyms import hx
import echt
from spel import MBN
P=16; UIT=(74,72,104)
# reeksen van vier tinten, licht naar donker
W=dict(hout=hx('ffe4a8','eec078','cc9450','9c6838'),warm=hx('f8cc90','dca060','b47440','845030'),donker=hx('d8a070','b07848','885434','603c30'),bleek=hx('fff4dc','f0dcbc','d4b494','a88870'),
 wit=hx('ffffff','ece8ec','c8c4d4','9c98b0'),room=hx('fffcec','f8ecc8','e4d0a0','bca480'),rood=hx('ffa088','ee6a58','c84848','943a48'),teja=hx('ffc898','f4a070','d47850','a05444'),oker=hx('fff0a0','fcd058','dca038','a87434'),
 turk=hx('b8f0dc','70ccbc','449c98','387478'),blauw=hx('c0e4fc','84b8ec','5888c8','44609c'),roze=hx('ffd8dc','f8acb8','dc7c94','a85878'),blad=hx('c8f088','88cc58','509c4c','38704c'),steen=hx('e8e4e8','c4c0cc','9894a8','706c88'),paars=hx('ecd8fc','c8a8ec','9c7ccc','70589c'))
def lum(c): return .3*c[0]+.59*c[1]+.11*c[2]
def groep(c):
    r,g,b=[v/255 for v in c]; h,s,v=colorsys.rgb_to_hsv(r,g,b); h*=360
    if s<.17: return 'n'
    return 'r' if h<22 or h>=330 else 'h' if h<66 else 'g' if h<160 else 'b' if h<262 else 'p'
def verf(c,**k):
    """zet kleurgroepen (h hout/geel, r rood, g groen, b blauw, p paars, n neutraal) om naar reeksen; volgorde van licht naar donker blijft"""
    o=C(c.w,c.h); a=c.a; o.a[:]=a; m=a[...,3]>0; L=echt.lijn(a[...,:3])&m; o.a[L,:3]=UIT; G={}
    for q in {tuple(v) for v in a[m&~L][:,:3].tolist()}: G.setdefault(groep(q),[]).append(q)
    for g,K in G.items():
        if g not in k: continue
        R=k[g]; R=W[R] if isinstance(R,str) else R; K.sort(key=lum,reverse=True); n=len(K)
        for i,q in enumerate(K): t=1 if n==1 else (1,2)[i] if n==2 else round(i*3/(n-1)); o.a[(a[...,:3]==q).all(-1)&m&~L,:3]=R[t]
    return o
def sluit(c,grijs_=True):
    """oude vloerschaduw eraf en een open rand dichtmaken met de vaste lijnkleur"""
    o=C(c.w+2,c.h+2); o.at(c,1,1); a=o.a
    while grijs_:
        m=np.pad(a[...,3]>0,1); vrij=~(m[2:,1:-1]&m[:-2,1:-1]&m[1:-1,2:]&m[1:-1,:-2]); v=a[...,:3].astype(int); grijs=(v.max(-1)-v.min(-1)<22)&(v.max(-1)>95)&(v.max(-1)<200)&~echt.lijn(v); z=vrij&grijs&(a[...,3]>0)
        if not z.any(): break
        a[z]=0
    al=a[...,3]>0; open_=al&~echt.lijn(a[...,:3]); q=np.pad(open_,1); e=(q[2:,1:-1]|q[:-2,1:-1]|q[1:-1,2:]|q[1:-1,:-2])&~al; a[e]=(*UIT,255); return o
def st(naam,**k):
    c=echt.stuk(naam)
    if naam=='laag':
        for y,x in zip(*np.nonzero(c.a[...,3])):
            if groep(tuple(int(v) for v in c.a[y,x,:3]))=='g': c.a[y,x]=0
    return verf(sluit(c,echt.ST[naam][0] not in 'GVW'),**{**dict(n='wit',g='blad'),**k})
def vloer(k,*cel):
    """echte vloer als toonpatroon: cel=(kolom,rij) per 16 px naast elkaar"""
    b=echt.blad(k); a=np.concatenate([b[r*16+c] for c,r in cel],1); l=np.array([lum(v) for v in a.reshape(-1,3).tolist()]); u=sorted(set(np.round(l,1)),reverse=True); return np.array([u.index(v) for v in np.round(l,1)]).reshape(a.shape[:2]).clip(0,3)
# ---- eigen stukken
def kist(w,top,voor,A,B=None,poot=0,vak=0,bal=False):
    """blok: bovenvlak met lichtrand, dan een lijn en de voorkant; w,top,voor in pixels inclusief omlijning. vak: panelen in de voorkant; bal: Poké Ball in het midden"""
    A=W[A]; B=W[B] if B else A; c=C(w,top+voor); h=c.h-1; c.r(0,0,w-1,h-poot,UIT); c.r(1,1,w-2,top-2,A[1]); c.r(1,1,w-2,1,A[0]); c.r(1,1,1,top-2,A[0]); c.r(1,top-2,w-2,top-2,A[2]); c.r(1,top,w-2,h-1-poot,B[2]); c.r(1,top,w-2,top,B[1]); c.r(1,h-1-poot,w-2,h-1-poot,B[3])
    if vak:
        n=(w-2)//vak; o=(w-n*vak)//2
        for i in range(n): x=o+i*vak; c.r(x+1,top+2,x+vak-2,h-3-poot,B[3]); c.r(x+2,top+3,x+vak-2,h-3-poot,B[1])
    if bal:
        m=w//2; y=top+voor//2-1
        for j in range(-6,7): r=round(math.sqrt(6.4**2-j*j)); c.r(m-r,y+j,m+r-1,y+j,UIT); r>1 and abs(j)<6 and c.r(m-r+1,y+j,m+r-2,y+j,W['rood'][0 if j<-3 else 1] if j<0 else W['wit'][0 if j<4 else 2])
        c.r(m-6,y,m+5,y,UIT); c.r(m-2,y-2,m+1,y+1,UIT); c.r(m-1,y-1,m,y,W['wit'][0])
    if poot:
        for x in (1,w-5): c.r(x,h-poot,x+3,h,UIT); c.r(x+1,h-poot,x+2,h-1,B[2])
    return c
def kleed(w,h,A,B,D,ruit=True):
    """geweven kleed, plat op de vloer (rechthoek in px): A veld, B band, D accentlijn. Veld in twee dichte tinten zodat het stof lijkt"""
    A,B,D,E=[W[q] for q in (A,B,D,'room')]; c=C(w,h); x0,x1=2,w-3
    for y in range(1,h-1,2): c.r(0,y,1,y,E[1]); c.r(w-2,y,w-1,y,E[1])
    c.r(x0,0,x1,h-1,B[3]); c.r(x0+1,1,x1-1,h-2,A[1])
    for y in range(3,h-2,4): c.r(x0+1,y,x1-1,y,A[0] if A is not W['room'] else A[2])
    for q,z in ((x0+1,1),(x1-1,-1)):
        f=lambda a,b,k:c.r(min(q+a*z,q+b*z),1,max(q+a*z,q+b*z),h-2,k); f(0,1,B[2]); f(2,8,B[1]); f(9,9,E[0]); f(10,11,D[1]); f(12,12,E[0])
        n=(h-6)//8
        for y in range((h-n*8)//2+1,(h-n*8)//2+n*8,8):
            for j,r in enumerate((0,1,2,1,0)): m=q+5*z; c.r(m-r,y+j,m+r,y+j,E[0]); r==2 and c.r(m-1,y+j,m+1,y+j,D[2])
    if ruit:
        n=max(1,(w-44)//22); cy=h//2
        for i in range(n):
            cx=w//2+round((i-(n-1)/2)*22)
            for r,k in ((9,B[1]),(6,E[0]),(4,D[1]),(1,B[2])):
                for j in range(-r,r+1): c.r(cx-(r-abs(j)),cy+j,cx+(r-abs(j)),cy+j,k)
    c.r(x0+1,h-2,x1-1,h-2,B[3]); return c
def kleed2(w,h,A,B,D='room'):
    """effen veld met brede rand en hoekblokken, zoals de kleden in Emerald"""
    A,B,D=W[A],W[B],W[D]; c=C(w,h); c.r(0,0,w-1,h-1,B[3]); c.r(1,1,w-2,h-2,B[1]); c.r(3,3,w-4,h-4,D[0]); c.r(5,5,w-6,h-6,B[2]); c.r(6,6,w-7,h-7,A[1])
    for y in range(7,h-7):
        for x in range(7,w-7): (x+y)%8==0 and (x-y)%8==0 and x<w-9 and y<h-9 and [c.p(x+i,y+j,A[0]) for i,j in ((0,0),(1,0),(0,1),(1,1))]
    for x in (1,w-6):
        for y in (1,h-6): c.r(x,y,x+4,y+4,D[0]); c.r(x+1,y+1,x+3,y+3,B[2])
    c.r(0,h-1,w-1,h-1,B[3]); return c
def embleem(R,d=62):
    """Poké Ball in de vloer, in de vloertinten zelf"""
    c=C(d,d); m=(d-1)/2
    for y in range(d):
        for x in range(d):
            r=math.hypot(x-m,y-m)
            if r<m+.4: c.p(x,y,R[2] if r>m-2.2 or (abs(y-m)<2.2 and r>9) or 7<r<9.6 else R[1] if y<m and r>9 else R[0])
    return c
def raam(uit='bergen',w=30,gord=None):
    c=C(w,22); c.r(0,0,w-1,20,UIT); c.r(1,1,w-2,19,W['wit'][0]); c.r(1,18,w-2,19,W['wit'][2]); c.r(3,3,w-4,16,UIT); L=hx('a8dcf8','d0f0ff'); H=dict(bergen=hx('ffffff','8cb0dc','a8cc80'),zee=hx('5898d8','78b8e8','f0dca0'),zout=hx('f4ecf4','c8b4d8','ffffff'),sneeuw=hx('ffffff','b0c8e4','e4f0fc'),jungle=hx('70b85c','488c50','98d468'))[uit]
    g=np.zeros((12,w-8),int)
    for y in range(12):
        for x in range(w-8):
            m={'bergen':abs((x*1.0-(w-8)*.3 if x<(w-8)*.62 else x-(w-8)*.88))*.8+2,'zout':7.5+(x%11>5)*.8,'sneeuw':abs(x-(w-8)*.68)*.55+3,'zee':5.5,'jungle':4+1.6*abs(math.sin(x*.62))}[uit]; k=L[0] if y<3 else L[1]
            if y>=m: k=H[0] if (uit in('bergen','sneeuw') and y<m+1.7) or uit=='zee' and (x+y*3)%7>1 and y<10 else H[1] if uit!='zee' else H[0] if y<10 else H[2]
            if uit in('bergen','zout','sneeuw','jungle') and y>=10: k=H[2]
            c.p(4+x,4+y,k)
    for q in ((w//2,3,w//2,16),): c.r(*q,W['wit'][0]); c.r(q[0]-1,3,q[0]-1,16,W['wit'][2])
    if gord:
        R=W[gord]
        for x,s in ((0,1),(w-7,-1)):
            c.r(x,0,x+6,20,UIT); 
            for i in range(5): c.r(x+1+i,1,x+1+i,19,R[(0,1,2,1,2)[i]])
        c.r(0,0,w-1,4,UIT); c.r(1,1,w-2,3,R[1]); c.r(1,1,w-2,1,R[0]); [c.r(x,2,x,3,R[2]) for x in range(4,w-2,4)]
    return c
def doek(A,B,D,w=22,h=20):
    """wandkleed aan een stok"""
    c=C(w+2,h); c.r(0,0,w+1,2,UIT); c.r(1,1,w,1,W['warm'][1]); c.r(1,2,w,h-3,UIT); c.r(2,3,w-1,h-4,W[A][1]); 
    for y,k in ((4,W[D][1]),(6,W[B][1]),(h-6,W[B][1]),(h-5,W[D][1])): c.r(2,y,w-1,y,k)
    cx=w//2
    for i in range(4): c.r(cx-i,8+i-1,cx+1+i,8+i-1,W[D][1]); c.r(cx-i,h-8-i+1,cx+1+i,h-8-i+1,W[D][1])
    c.r(cx,9,cx+1,h-10,W[B][1]); [c.p(x,h-2,W[A][2]) for x in range(2,w,2)]; return c
def lijst(A='blauw',B='room',w=16,h=13,soort=0):
    c=C(w,h); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,h-2,W['oker'][2]); c.r(1,1,w-2,1,W['oker'][1]); c.r(2,2,w-3,h-3,W[A][0]); m=h-4
    for x in range(2,w-2):
        y=m-int(5-abs(x-w*.45)*.9) if soort==0 else m-1; c.r(x,max(3,y),x,h-3,W[B][2] if soort==0 else W[B][1])
    if soort: c.r(w//2-2,4,w//2+1,m-1,W['oker'][1]); c.r(w//2-1,3,w//2,3,W['oker'][0])
    return c
def slinger(n,K):
    c=C(n*16,12)
    for x in range(n*16): y=round(1.6*(1-((x%32-16)/16)**2)); c.p(x,y,UIT)
    for i in range(n*2):
        x=i*8+1; R=W[K[i%len(K)]]; y=1+round(1.6*(1-(((x+3)%32-16)/16)**2))
        for j,(a,b) in enumerate(((0,5),(0,5),(1,4),(1,4),(2,3))): c.r(x+a,y+j,x+b,y+j,R[1]); c.p(x+b,y+j,R[2])
        c.r(x,y-1,x+5,y-1,UIT)
    return c
def weefgetouw():
    """staand getouw tegen de wand, 2 cellen breed: twee palen, warp boven, geweven doek onder, rol onderaan"""
    c=C(36,38); H=W['warm']
    for x in (0,31): c.r(x,0,x+4,37,UIT); c.r(x+1,1,x+3,36,H[1]); c.r(x+1,1,x+1,36,H[0]); c.r(x+3,1,x+3,36,H[2])
    c.r(3,3,32,8,UIT); c.r(4,4,31,7,H[1]); c.r(4,4,31,4,H[0]); c.r(4,7,31,7,H[2])
    c.r(5,9,30,29,W['room'][1]); [c.r(x,9,x,17,W['room'][3]) for x in range(6,31,3)]; c.r(5,9,30,9,W['room'][3])
    for y,n,k in ((18,1,'rood'),(19,3,'turk'),(22,1,'oker'),(23,4,'rood'),(27,1,'oker'),(28,2,'turk')): c.r(5,y,30,y+n-1,W[k][1])
    for x in range(7,30,6): c.r(x,24,x+2,25,W['room'][0]); c.p(x+1,23,W['room'][0]); c.p(x+1,26,W['room'][0])
    c.r(5,17,30,17,UIT); c.r(4,9,4,30,UIT); c.r(31,9,31,30,UIT); c.r(3,30,32,35,UIT); c.r(4,31,31,34,W['rood'][1]); c.r(4,31,31,31,W['rood'][0]); c.r(4,34,31,34,W['rood'][2]); [c.r(x,31,x+1,34,W['oker'][1]) for x in (8,17,26)]; return c
def oven(R='teja',w=30):
    """lemen koepeloven met een plat bovenlicht en een voorplaat"""
    R=W[R]; c=C(w,34); cx=(w-1)/2
    for y in range(6,32):
        r=(w/2)*math.sqrt(max(0,1-((y-22)/17)**2)) if y<22 else w/2
        a,b=math.ceil(cx-r+.4),math.floor(cx+r-.4); c.r(a,y,b,y,UIT)
        for x in range(a+1,b):
            u=(x-cx)/(w/2); v=(y-14)/20; t=u*.75+v*.8; c.p(x,y,R[0] if t<-.42 else R[1] if t<.33 else R[2])
    c.r(11,0,17,7,UIT); c.r(12,1,16,8,R[1]); c.r(12,1,13,8,R[0]); c.r(16,1,16,8,R[2]); c.r(12,1,16,2,R[3]); a=C(w,34)
    for y in range(17,31):
        r=5.5 if y>21 else 5.5*math.sqrt(max(0,1-((y-22)/5.5)**2)); c.r(round(cx-r-1),y-1,round(cx+r+1),y,UIT)
    for y,k,b in ((24,'rood',1),(25,'rood',2),(26,'oker',2),(27,'oker',3),(28,'oker',4),(29,'oker',4)): c.r(round(cx)-b,y,round(cx)+b-1,y,W[k][1]); 
    c.r(round(cx)-2,28,round(cx)+1,29,W['oker'][0]); c.r(0,30,w-1,33,UIT); c.r(1,31,w-2,32,R[1]); c.r(1,31,w-2,31,R[0]); return c
def haard(w=42):
    """stenen open haard tegen de wand"""
    S=W['steen']; c=C(w,38); c.r(5,0,w-6,14,UIT); c.r(6,1,w-7,14,S[1]); 
    def steen(x0,y0,x1,y1):
        for j,y in enumerate(range(y0,y1+1,5)):
            c.r(x0,min(y1,y+4),x1,min(y1,y+4),S[2]); [c.r(x,y,x,min(y1,y+3),S[2]) for x in range(x0+(4 if j%2 else 9),x1,10)]; c.r(x0,y,x1,y,S[0]) if j==0 else 0
    steen(6,1,w-7,13); H=W['warm']; c.r(0,12,w-1,18,UIT); c.r(1,13,w-2,17,H[1]); c.r(1,13,w-2,14,H[0]); c.r(1,17,w-2,17,H[2])
    c.r(2,19,w-3,37,UIT); c.r(3,19,w-4,36,S[1]); steen(3,19,w-4,36); a,b=11,w-12; c.r(a-1,22,b+1,37,UIT); c.r(a,23,b,33,hx('483c58')[0]); c.r(a,33,b,36,S[2]); m=w//2
    for y,k,r in ((25,'rood',1),(26,'rood',2),(27,'rood',3),(28,'rood',4),(29,'rood',5),(30,'rood',6),(31,'rood',6),(32,'rood',5)): c.r(m-r,y,m+r-1,y,W[k][1])
    for y,r in ((28,1),(29,2),(30,3),(31,4),(32,4)): c.r(m-r,y,m+r-1,y,W['oker'][1]); y>30 and c.r(m-r+2,y,m+r-3,y,W['oker'][0])
    c.r(m-7,33,m+6,35,UIT); c.r(m-6,34,m+5,34,H[2]); return c
def trom(w=18,h=20,A='rood',B='oker'):
    """staande trom: vel in een ring, ketel met een zigzag van koord"""
    A,B=W[A],W[B]; c=C(w,h); cx=(w-1)/2; r=w/2-1; e=w*.27; y1=h-2-e
    f=lambda x:min(e-.6,e*math.sqrt(max(0,1-((x-cx)/(r+.3))**2)))
    for x in range(1,w-1):
        for y in range(1,h-1):
            t=e+1-f(x); v=e+1+f(x)
            if t<=y<=y1+f(x): u=(x-cx)/r; c.p(x,y,(W['room'][0] if x<cx and y<e+1 else W['room'][1]) if y<v-.5 else UIT if y<v+.5 else B[1] if y<v+2.5 else A[0] if u<-.5 else A[1] if u<.4 else A[2])
        x in [round(cx+r*i) for i in (-.68,-.25,.25,.68)] and c.r(x,round(e+1+f(x))+3,x,round(y1+f(x))-1,B[0]); c.p(x,round(y1+f(x)),B[2])
    m=c.a[...,3]>0; p=np.pad(m,1); z=~m&(p[2:,1:-1]|p[:-2,1:-1]|p[1:-1,2:]|p[1:-1,:-2]); c.a[z]=(*UIT,255); return c
def kostuum(A,B,D):
    """verenkostuum op een paspop: zeven grote veren achter een lijfje met rok"""
    c=C(46,50); A,B,D=W[A],W[B],W[D]; X,Y=22.5,26
    for i in (0,6,1,5,2,4,3):
        t=math.pi*(i/6*.94+.03); K=(A,B)[i%2]; dx,dy=-math.cos(t),-math.sin(t); Z={}
        for yy in range(c.h):
            for xx in range(c.w):
                s=(xx-X)*dx+(yy-Y)*dy; o=(xx-X)*-dy+(yy-Y)*dx
                if 3<s<22: r=4.3*math.sin(min(1,(s-1)/17)*math.pi/2) if s<17 else 4.3*math.sqrt(max(0,1-((s-17)/5)**2)); abs(o)<r+.3 and Z.__setitem__((xx,yy),(s,o,r))
        for _ in range(3): Z={k:v for k,v in Z.items() if sum((k[0]+a,k[1]+b) in Z for a,b in ((1,0),(-1,0),(0,1),(0,-1)))>1}
        for (xx,yy),(s,o,r) in Z.items():
            rand=any((xx+a,yy+b) not in Z for a,b in ((1,0),(-1,0),(0,1),(0,-1))); oog=(s-16)**2+o*o; l=-o if dx>0 else o
            c.p(xx,yy,UIT if rand else D[0] if oog<1.6 else D[2] if oog<6 else K[0] if abs(o)<.55 and s<13 else K[2] if (o>r*.45) else K[1])
    r=lambda *a:c.r(*a); L=W['room']
    r(19,16,26,24,UIT); r(20,17,25,23,L[1]); r(20,17,21,22,L[0]); r(25,18,25,23,L[2]); r(18,15,27,18,UIT); r(19,16,26,17,D[1]); r(19,16,26,16,D[0]); r(21,13,24,15,UIT); r(22,14,23,15,A[1])
    r(17,24,28,33,UIT); r(18,25,27,32,A[1]); r(18,25,19,32,A[0]); r(26,25,27,32,A[2]); r(18,31,27,32,D[1]); r(26,31,27,32,D[2]); r(22,26,23,29,D[1])
    for y in range(33,46):
        q=5.5+(y-32)*.42; a,b=round(X-q),round(X+q); r(a,y,b,y,UIT); K=(B,A,B)[min(2,(y-33)//4)]; e=(y-33)%4==3
        for x in range(a+1,b): u=(x-X)/q; c.p(x,y,K[3] if e and x%4<3 else K[0] if u<-.45 else K[2] if u>.55 else K[1])
    r(12,45,33,45,UIT); r(20,46,25,47,UIT); r(17,47,28,49,UIT); r(18,48,27,48,W['warm'][1]); return c
def kristal(A='roze',s=0):
    """groepje zeskantige kristallen met een spitse top: links licht, midden, rechts donker"""
    R=W[A]; c=C(24,27)
    def p(cx,b,h,r,t,sch=0):
        for y in range(h):
            q=min(r,(y+.5)*r/t); m=cx+sch*(h-y)/h; a,e=round(m-q),round(m+q); Y=b-h+1+y; c.r(a-1,Y,e+1,Y,UIT); n=e-a+1; k=a+max(1,round(n*.36)); l=a+round(n*.72)
            c.r(a,Y,k-1,Y,R[0]); c.r(k,Y,e,Y,R[1]); l<=e and n>2 and c.r(l,Y,e,Y,R[2])
            if y in(t,t+1) and n>4: c.r(k,Y,l-1,Y,R[0])
        c.r(round(cx-r),b,round(cx+r),b,UIT)
    p(11.5,22,21,4,7); p(5,24,13,3,5,-2); p(18,24,14,3.2,5,2); p(11,25,8,2.4,4); return c
def stam(w=46,h=74):
    """levende boom dwars door de hut, wortels over de planken; bovenin verdwijnt hij in de kruin (kruin())"""
    H=W['donker']; B=W['bleek']; c=C(w+22,h); m=(c.w-1)/2; q=w/2-3
    for y in range(h):
        for x in range(c.w):
            d=max(0,y-(h-20))/20; r=q+d**2.2*7; o=x-m
            if abs(o)>r: continue
            onder=h-2-9*(1-abs(math.cos(math.pi*o/14))**.45)-3*(abs(o)/r)**2
            if y>onder: continue
            u=o/r; k=round(o*(q/r)*1.0+1.2*math.sin(y/8)); n=k%7; t=0 if u<-.62 else 1 if u<.3 else 2; c.p(x,y,H[3] if n==0 and (y//9+k//7)%4 else H[min(3,t+1)] if n==1 else H[t])
    c.outline(UIT); al=c.a[...,3]>0; p=np.pad(al,1); z=al&~(p[2:,1:-1]&p[1:-1,2:]&p[1:-1,:-2]&p[:-2,1:-1]); c.a[z,:3]=UIT; return c
def bladtextuur():
    echt.SET['X']=('general','fortree',1); b=echt.blad('X')[2*16+2]; q=np.array([[round(lum(v),1) for v in r] for r in b.tolist()]); u=sorted(set(q.ravel().tolist()),reverse=True); return np.array([[min(3,u.index(v)*4//len(u)) for v in r] for r in q])
def kruin(w=112,h=40):
    """kruin van de boom boven de muur langs: zelfde bladeren als het oerwoud eromheen, een tint lichter, met bolle onderrand"""
    t=bladtextuur(); R=hx('a0dc74','68b850','3c8848','28604c'); c=C(w,h)
    for x in range(w):
        o=abs(x-(w-1)/2)/(w/2); d=(h-3)*math.sqrt(max(0,1-o**2.6))-3+4*abs(math.sin((x+4)*math.pi/16))
        for y in range(round(d)):
            if o<1: c.p(x,y,R[min(3,t[(y+(x//16%2)*8)%16,x%16]+(1 if y>d-4 else 0))])
    c.outline(UIT); return c
# ---- kamer
class Kamer:
    """plan: '.' vloer, 'm' uitgang, spatie niets. vloer=(patroon,reeks); wand=(soort,reeks,lambrizering)"""
    def __init__(s,naam,plan,vl,wand,lam,licht='room',titel='',buiten=None):
        b=max(map(len,plan)); s.naam,s.titel=naam,titel; s.plan=[r.ljust(b) for r in plan]; s.H=len(plan)+4; s.W=b+2; s.g=C(s.W*P,s.H*P); s.b=C(s.W*P,s.H*P); s.matk=('rood','oker'); s.k=np.full((s.H,s.W),' ')
        for y,r in enumerate(s.plan): s.k[y+3,1:b+1]=list(r)
        s.v=np.isin(s.k,['.','m']); s.dicht=~s.v; s.gedrag=np.zeros((s.H,s.W),int); s.vl,s.wand,s.lam,s.licht,s.buiten=vl,wand,lam,licht,buiten; s.ob=[]; s.op=[]; s.muur=[]; s.npc=[]; s.achter=[]; s.vrij=[]; s.mat=None; s.zon=[]
        for y,x in zip(*np.nonzero(s.k=='m')): s.gedrag[y,x]=MBN['MB_SOUTH_ARROW_WARP']; s.mat=(x,y)
    def zet(s,o,x,y,w=1,d=1,dx=0,dy=0,dicht=True,sch=True):
        """voorwerp op cellen x..x+w-1; y = voorste rij, d rijen diep"""
        s.ob.append(((y+4)*P+dy,(x+1)*P+w*8-o.w//2+dx,(y+4)*P-o.h+dy,o,sch))
        if dicht: s.dicht[y+4-d:y+4,x+1:x+1+w]=True
    def op_(s,o,x,y): s.ob.append((10**4+len(s.ob),x+P,y+3*P,o,False))   # los spulletje op een meubel, in px van de kamer (0,0 = linkerbovencel van het plan)
    def leg(s,o,x,y,dx=0,dy=0): s.op.append((o,(x+1)*P+dx,(y+3)*P+dy))
    def aan(s,o,x,y=8): s.muur.append((o,round((x+1)*P),y))
    def teken(s):
        H,Q=s.H*P,s.W*P; g=s.g.a; v=s.v; wd=np.zeros_like(v)
        for y in range(2,s.H):
            for x in range(s.W):
                if v[y,x] and not v[y-1,x] and s.k[y,x]!='m': wd[y-2:y,x]=True
        wd&=~v; s.wd=wd; up=lambda m:np.repeat(np.repeat(m,P,0),P,1); wp,vp=up(wd),up(v); yy,xx=np.mgrid[0:H,0:Q]
        if s.buiten: s.buiten(s,~(wp|vp))
        soort,WR=s.wand; WR=np.array(W[WR]); 
        for x in range(s.W):
            for y in range(1,s.H-1):
                if not(wd[y,x] and not wd[y+1,x]): continue
                t0=(y+1)*P-32; X=x*P; c=s.g
                for j in range(32):
                    for i in range(P):
                        X_=X+i; t=1
                        if soort=='glad': t=1
                        elif soort=='latten': t=2 if X_%8==7 else 1
                        elif soort=='blok': t=2 if j%8==7 or (X_+(8 if j//8%2 else 0))%16==15 else 0 if j%8==0 else 1
                        elif soort=='stam': t=(0,1,1,1,2,3)[j%6]
                        elif soort=='behang': t=0 if X_%8 in(3,4) else 1
                        if j<4: t=min(3,t+1)
                        c.p(X_,t0+j,WR[t])
                L=W[s.lam]; c.r(X,t0+22,X+15,t0+22,L[0]); c.r(X,t0+23,X+15,t0+27,L[1]); c.r(X,t0+28,X+15,t0+29,L[2]); c.r(X,t0+30,X+15,t0+30,L[3]); c.r(X,t0+31,X+15,t0+31,UIT)
        for y in range(1,s.H):                                    # muurhoek die de kamer in steekt: opstaande rand met zijkant
            for x in range(1,s.W-1):
                for z in (-1,1):
                    if wd[y,x] and v[y,x+z]: X=x*P+(15 if z>0 else 0); s.g.r(X,y*P,X,y*P+15,UIT); s.g.r(min(X-z,X-3*z),y*P,max(X-z,X-3*z),y*P+15,W[s.licht][0]); s.g.r(X-4*z,y*P,X-4*z,y*P+15,UIT)
        for o,X,y in s.muur:
            x=min(s.W-1,(X+o.w//2)//P); r=[q for q in range(s.H-1) if wd[q,x] and not wd[q+1,x]][0]; s.g.at(o,X,(r-1)*P+y)
        e=np.zeros((H,Q),int)
        for x,y,w,l in s.zon:
            for j in range(l): a=int((x+1)*P+j*.5); e[(y+3)*P+j,a:a+w]=-1
        for y in range(s.H):
            for x in range(s.W):
                if v[y,x] and wd[y-1,x]: e[y*P:y*P+6,x*P:x*P+P]=1
                if v[y,x] and not v[y,x-1]: e[y*P:y*P+P,x*P:x*P+4]=1
        for yb,X,Y,o,sch in s.ob:
            if not sch: continue
            a=o.a[...,3]>0; q=np.flatnonzero(a[-8:].any(0)); x0,x1=X+q[0],X+q[-1]; n=min(12,o.h-2); e[yb-n+1:yb+1,x0+3:x1+4]=1
        for o,X,Y in s.op: g[Y:Y+o.h,X:X+o.w][o.a[...,3]>0]=0
        t,R=s.vl; R=np.array(W[R] if isinstance(R,str) else R); h,w=t.shape; T=(t[yy%h,xx%w]+e).clip(0,3); g[vp,:3]=R[T[vp]]; g[vp,3]=255
        donk={tuple(r[i]):r[i+1] for r in W.values() for i in range(3)}
        for o,X,Y in s.op:
            u=C(o.w,o.h); u.a[:]=o.a
            for j,i in zip(*np.nonzero((e[Y:Y+o.h,X:X+o.w]>0)&(o.a[...,3]>0))): q=tuple(int(z) for z in o.a[j,i,:3]); q in donk and u.p(i,j,donk[q])
            s.g.at(u,X,Y)
        for y,x in zip(*np.nonzero(s.k=='m')):                    # deurmat
            X,Y=x*P,y*P; A,B=[W[q] for q in s.matk]; c=s.g; l=s.k[y,x-1]!='m'; r=s.k[y,x+1]!='m'; c.r(X,Y,X+15,Y+15,UIT); a,b=X+3*l,X+15-3*r; c.r(X,Y,X+15,Y+13,R[1]); c.r(a-1 if l else a,Y+1,b+1 if r else b,Y+13,UIT); c.r(a,Y+2,b,Y+12,A[1]); c.r(a,Y+4,b,Y+4,B[1]); c.r(a,Y+10,b,Y+10,B[1]); c.r(a,Y+12,b,Y+12,A[2]); c.r(X,Y+14,X+15,Y+15,R[2])
        U=W[s.licht]; bn=wp|vp; n=5; d=np.full((H,Q),99); a=np.pad(bn,n)
        for j in range(-n,n+1):
            for i in range(-n,n+1): q=a[n+j:n+j+H,n+i:n+i+Q]; z=q&~bn; d[z]=np.minimum(d[z],max(abs(i),abs(j)))
        for q,kl in ((1,UIT),(2,U[1]),(3,U[0]),(4,U[0]),(5,UIT)): g[d==q,:3]=kl; g[d==q,3]=255
        g[g[...,3]==0]=(0,0,0,255)
        for _,X,Y,o,_ in sorted(s.ob,key=lambda t:t[0]): s.b.at(o,X,Y)
        s.over=(s.b.a[...,3]>0).reshape(s.H,P,s.W,P).any((1,3))&~s.dicht
        for x,y in s.achter: s.over[y+3,x+1]=True
        return s

# ---- kleine spullen
def bordje(K='rood'):
    c=C(12,8); c.r(2,0,9,7,UIT); c.r(0,2,11,5,UIT); c.r(1,1,10,6,UIT); c.r(2,1,9,6,W['wit'][0]); c.r(1,2,10,5,W['wit'][0]); c.r(3,6,9,6,W['wit'][2]); c.r(3,2,8,4,W[K][1]); c.r(3,2,5,2,W['oker'][0]); c.r(6,4,8,4,W['blad'][2]); return c
def mok(K='wit'):
    c=C(9,9); c.r(0,1,6,7,UIT); c.r(1,0,5,8,UIT); c.r(1,1,5,1,W[K][0]); c.r(1,2,5,2,W['donker'][3]); c.r(1,3,5,7,W[K][1]); c.r(1,3,1,7,W[K][0]); c.r(5,3,5,7,W[K][2]); c.r(7,2,7,2,UIT); c.r(8,3,8,5,UIT); c.r(7,6,7,6,UIT); c.r(7,3,7,3,W[K][1]); return c
def bel():
    c=C(11,9); c.r(3,1,7,7,UIT); c.r(2,3,8,7,UIT); c.r(4,0,6,2,UIT); c.p(5,1,W['oker'][0]); c.r(3,3,7,5,W['oker'][1]); c.r(4,2,6,2,W['oker'][1]); c.r(3,3,4,4,W['oker'][0]); c.r(7,4,7,5,W['oker'][2]); c.r(0,6,10,8,UIT); c.r(1,7,9,7,W['wit'][1]); return c
def bol_(K='rood'):
    """bol wol: rond, met een paar gebogen draden"""
    R=W[K]; c=C(11,11)
    for y in range(11):
        for x in range(11):
            d=math.hypot(x-5,y-5)
            if d<5.4: c.p(x,y,UIT if d>4.3 else R[2] if round(math.hypot(x+1,y+2))%4==0 else R[0] if x+y<8 else R[1])
    return c
def mandje(*K):
    """mand met bollen wol"""
    c=C(22,20); H=W['hout']
    for i,k in enumerate(K): c.at(bol_(k),(1,11,6)[i],(1,1,4)[i])
    for y in range(9,20): a=1 if y<12 else 2+(y-12)//4; b=21-a; c.r(a,y,b,y,UIT); y<19 and [c.p(x,y,H[1] if ((x//2+y//2)%2) else H[2]) for x in range(a+1,b)]
    c.r(0,9,21,12,UIT); c.r(1,10,20,11,H[1]); c.r(1,10,20,10,H[0]); return c
def plank(w,*op):
    """wandplank met spullen erop"""
    h=max(o.h for o,x in op); c=C(w,h+5); [c.at(o,x,h-o.h) for o,x in op]; c.r(0,h,w-1,h+4,UIT); c.r(1,h+1,w-2,h+2,W['hout'][1]); c.r(1,h+1,w-2,h+1,W['hout'][0]); c.r(1,h+3,w-2,h+3,W['hout'][2]); return c
def pot(K='teja',B='oker'):
    R=W[K]; c=C(12,14); 
    for y,r in enumerate((3,3,2,3,4,5,6,6,6,6,5,5,4,3)): c.r(6-r,y,5+r,y,UIT); r>1 and 0<y<13 and (c.r(7-r,y,4+r,y,R[1]),c.p(7-r,y,R[0]),c.p(4+r,y,R[2]))
    c.r(4,1,7,1,W['donker'][3]); c.r(2,7,9,7,W[B][1]); [c.p(x,8,W[B][1]) for x in range(2,10,2)]; return c
def liaan(n=22,K='blad'):
    """hangplant: pot aan het plafond met ranken van ronde blaadjes"""
    R=W[K]; c=C(24,n+12); H=W['teja']; bl=[]
    for x,l,z in ((5,.8,-1),(9,.5,0),(15,.6,0),(19,1,1)): bl+=[(x+z*min(2,j)+(j%2)*2-1,9+j*4) for j in range(round(n*l/4)+1)]
    bl+=[(7,7),(12,8),(17,7),(10,10),(15,11)]
    for x,y in bl:
        c.r(x-2,y-2,x+2,y+2,UIT); c.r(x-3,y-1,x+3,y+1,UIT)
    for x,y in bl: c.r(x-2,y-1,x+2,y+1,R[1]); c.r(x-1,y-2,x+1,y-2,R[1]); c.r(x-2,y-1,x,y-1,R[0]); c.r(x-1,y+1,x+2,y+1,R[2])
    c.r(11,0,12,2,UIT); c.r(6,1,17,6,UIT); c.r(7,2,16,5,H[1]); c.r(7,2,9,5,H[0]); c.r(15,2,16,5,H[2]); return c
def skis():
    c=C(17,34)
    for x,k in ((1,'rood'),(9,'blauw')): R=W[k]; c.r(x+2,0,x+3,33,UIT); c.r(x+1,1,x+4,33,UIT); c.r(x,4,x+5,33,UIT); c.r(x+1,4,x+4,32,R[1]); c.r(x+2,1,x+3,3,R[0]); c.r(x+1,4,x+1,32,R[0]); c.r(x+4,4,x+4,32,R[2]); c.r(x+2,8,x+3,9,W['wit'][0]); c.r(x+2,24,x+3,25,W['wit'][0]); c.r(x+1,15,x+4,18,UIT); c.r(x+1,16,x+4,17,W['oker'][1])
    return c
def hout_(n=2):
    """gestapeld brandhout, ronde kopse kanten, bovenste rij tussen de onderste"""
    c=C(30,9*n+4); H=W['warm']; B=W['bleek']
    for j in range(n):
        for i in range(3-j%2):
            cx,cy=5+i*9.5+(j%2)*4.7,c.h-5-j*8
            for y in range(c.h):
                for x in range(c.w):
                    d=math.hypot(x-cx,y-cy); d<5.3 and c.p(x,y,UIT if d>4.4 else H[2] if d>3.4 else B[2] if 1.2<d<2.2 else B[1])
    return c