"""De acht gyms van Sielo: elk gebouw een eigen vorm naar type en plek, met één vast gym-motief: de ingang (`gympoort`).
Motief, overal even groot: rond schild met gouden rand en het typeteken, geweven band, dubbele deur met Poké Ball, twee zuilen met een Poké Ball erop.
Vel met alle gyms: python3 tools/concept/kaarten/gyms.py <uit.png>"""
from sielo import *
from huizen import schild as schilddak
import terras
NACHT=hx('a8b8f8','6878d8','4048a0','282c70','181840'); GOUD=hx('fff8c0','f8d858','d8a038','986030','502838'); PAARS=hx('f8c8ff','d888f0','a050c8','683090','301848')
ZOUTB=hx('ffffff','f8f0f0','e0d8e8','b8b0d0','605880'); AARDE=hx('f0c898','d09868','a86c50','784848','402838'); ADO=hx('ffd8b0','e8a878','c88060','905048','502c38'); GLOED=hx('fff8a8','ffc840','f87828','c83830','601c28')
MOR=hx('b8f0ff','58c0f8','2888e8','2850b0','182050'); SLIJM=hx('f0ffa8','b8e848','78b030','406830','203828'); BAKST=hx('f0a880','c86c50','a04c44','703440','401c30')
def poly(c,pts,kl):
    """gevuld veelvlak"""
    ys=[q[1] for q in pts]
    for y in range(max(0,int(min(ys))),min(c.h,int(max(ys))+2)):
        xs=[]
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[:1]):
            if (y0<=y+.5)!=(y1<=y+.5): xs.append(x0+(y+.5-y0)*(x1-x0)/(y1-y0))
        xs.sort()
        for a,b in zip(xs[::2],xs[1::2]):
            for x in range(int(math.ceil(a-.5)),int(math.ceil(b-.5))): c.p(x,y,kl(x,y) if callable(kl) else kl)
def lijntje(c,x0,y0,x1,y1,k,d=1):
    n=int(max(abs(x1-x0),abs(y1-y0),1))
    for i in range(n+1): x,y=round(x0+(x1-x0)*i/n),round(y0+(y1-y0)*i/n); c.r(x,y,x+d-1,y+d-1,k)
def kogel(c,cx,yb,r):
    """Poké Ball met het midden op een celgrens (even breed)"""
    cy=yb-r
    for y in range(-r,r):
        for x in range(-r,r):
            i,j=x+.5,y+.5; d=math.hypot(i,j)
            if d<=r: q=ROOD[1] if j<-1 else KALK[4] if j<1 else WIT; q=ROOD[0] if j<-1 and i+j<-r*.75 else ROOD[2] if j<-1 and i>r*.45 else KALK[2] if j>1 and i+j>r*.7 else q; q=KALK[4] if d>r-1 else WIT if d<1.5 else KALK[4] if d<2.6 else q; c.p(cx+x,cy+y,q)
# ---- het motief
def gymdeur(c,cx,yb,stand=0,h=26):
    """dubbele deur van één cel breed; stand 0 dicht .. 3 open: de helften met de halve Poké Ball schuiven opzij"""
    c.r(cx-8,yb-h,cx+7,yb,ZWART); g=C(16,h+1); g.r(0,0,15,h,HOUT[1]); g.r(0,0,15,2,HOUT[3])
    for x in (3,12): g.r(x,3,x,h-1,HOUT[2])
    for y in (5,h-4): g.r(1,y,14,y+1,GOUD[1]); g.r(1,y+2,14,y+2,HOUT[3])
    g.r(0,0,0,h,HOUT[4]); g.r(15,0,15,h,HOUT[4]); g.r(0,h,15,h,HOUT[4]); kogel(g,8,h-6,5); g.r(7,3,7,8,HOUT[4]); g.r(7,h-6,7,h,HOUT[4]); o=(0,3,6,8)[stand]
    for y in range(h+1):
        for x in range(8-o): c.a[yb-h+y,cx-8+x]=g.a[y,x+o]; c.a[yb-h+y,cx+7-x]=g.a[y,15-x-o]
def gymschild(c,cx,cy,E,F,r=13):
    """rond schild: gouden rand, veld in de typekleur, teken F(i,j)"""
    for y in range(-r-1,r+1):
        for x in range(-r-1,r+1):
            i,j=x+.5,y+.5; d=math.hypot(i,j)
            if d<=r+.6: c.p(cx+x,cy+y,GOUD[4] if d>r-.5 else (GOUD[0] if i+j<-6 else GOUD[1] if i+j<9 else GOUD[2]) if d>r-3 else GOUD[4] if d>r-4 else F(i,j) or E[3 if i+j<4 else 2])
def gympoort(c,cx,yb,M,E,F,diep=12,dak_=None,stand=0,zuil=True,h=64):
    """uitstekende poort met een gebogen kop; M muur, E schildkleur, F teken, dak_ kleur van het dakvlak erachter"""
    dak_=dak_ or M; prof=[5,9,12,14,16,17,18,19,19,20,20]; m=np.zeros((c.h,c.w),bool); yt=yb-h
    for j in range(h+1): k=prof[min(j,len(prof)-1)]; m[max(0,yt+j),cx-k:cx+k]=True
    slag(c,cx+20,yt+12,cx+23,yb-1); volume(c,m,diep,lambda x,y,d:dak_[0 if x<cx-6 else 1 if x<cx+8 else 2] if d%4 else dak_[2 if x<cx+8 else 3],dak_[4]); g=C(c.w,c.h); b=~er(m,3)&m; b[yb-2:]=False
    for y,x in zip(*np.nonzero(m)): i=x-cx+.5; g.p(x,y,(M[0] if i<0 else M[2]) if b[y,x] or abs(i)>17 and y>yt+8 else M[3] if y<yt+8 and not b[y,x] else M[1])
    g.outline(M[4]); c.at(g,0,0); gymschild(c,cx,yt+17,E,F); c.r(cx-17,yt+32,cx+16,yt+32,M[2]); weave(c,cx-16,yt+31,32,ROOD)
    c.r(cx-12,yb-29,cx+11,yb,M[4]); c.r(cx-11,yb-28,cx+10,yb,M[2]); c.r(cx-11,yb-28,cx-9,yb,M[0]); c.r(cx-11,yb-28,cx+10,yb-27,M[0]); gymdeur(c,cx,yb,stand)
    c.r(cx-16,yb+1,cx+15,yb+3,STEEN[0]); c.r(cx-16,yb+4,cx+15,yb+5,STEEN[2]); c.r(cx-16,yb+6,cx+15,yb+6,STEEN[4]); c.r(cx-17,yb+1,cx-17,yb+5,STEEN[4]); c.r(cx+16,yb+1,cx+16,yb+5,STEEN[4])
    if zuil:
        for x in (cx-29,cx+19):                                 # zuil van 10 breed, bal erop
            c.r(x-1,yb-14,x+10,yb+4,STEEN[4]); c.r(x,yb-13,x+9,yb+3,STEEN[1]); c.r(x,yb-13,x+1,yb+3,STEEN[0]); c.r(x+7,yb-13,x+9,yb+3,STEEN[2]); c.r(x-1,yb-15,x+10,yb-11,STEEN[4]); c.r(x,yb-14,x+9,yb-12,STEEN[0]); c.r(x-1,yb,x+10,yb+4,STEEN[4]); c.r(x,yb+1,x+9,yb+3,STEEN[1]); c.r(x+1,yb-6,x+8,yb-5,E[2]); c.r(x+1,yb-6,x+3,yb-5,E[1]); kogel(c,x+5,yb-14,5)
def t_berg(i,j): return (AARDE[1] if i<0 else AARDE[3]) if j>abs(i)*1.15-6 and j<7 else GOUD[1] if 7<=j<9 and abs(i)<8 else None
def t_sneeuw(i,j):
    for a in range(3):
        t=a*math.pi/3+math.pi/2; u=i*math.cos(t)+j*math.sin(t); v=-i*math.sin(t)+j*math.cos(t)
        if abs(v)<.8 and abs(u)<8.6 or abs(abs(v)-(abs(u)-4.5))<.75 and abs(v)<3.4 and abs(u)<8.5: return WIT
def tek(*rijen):
    """teken als pixelplaatje van 16 breed; . = leeg, cijfer = tint, * = accent"""
    def F(R,A=GOUD):
        def f(i,j):
            x,y=int(i+8),int(j+len(rijen)/2); q=rijen[y][x] if 0<=y<len(rijen) and 0<=x<len(rijen[y]) else '.'
            return None if q=='.' or i<-8 or j<-len(rijen)/2 else A[1] if q=='*' else R[int(q)]
        return f
    return F
t_vlam=tek('.......2........','.......22.......','......222.......','......2222...2..','..2..22222...22.','..22.221222.222.','.222221112222222','.221221111222122','.221211111121122','.211111001111112','.211110000111112','.211100000011112','..2110000001122.','...21100001122..','....222112222...')(GLOED)
t_draak=tek('....11..........','...1..11..*.*...','..111..1111*1...','......11111111..','.....111*11111..','.....11111..1...','....1111........','....1111..1111..','....11111111111.','.....1111111.111','.......11....111','..1.........111.','..11......1111..','...1111111111...','.....111111.....')([GOUD[0],GOUD[1],GOUD[2],GOUD[3],GOUD[4]],ROOD)
def t_gif(i,j):
    for a,b,r in ((-1,1,5.2),(5.6,-4.4,2.4),(-6,-5,1.9),(1.5,-7,1.5)):
        d=math.hypot(i-a,j-b)
        if d<r: return WIT if math.hypot(i-a+r*.4,j-b+r*.45)<r*.28 else PAARS[0] if d>r-1.1 else PAARS[1]
def t_kever(i,j):
    if (i/6.4)**2+((j-1.6)/6.6)**2<1 and j>-3: return KALK[4] if abs(i)<.8 or math.hypot(abs(i)-3,j)<1.3 or math.hypot(abs(i)-3,j-4.4)<1.2 else ROOD[1 if i<1 else 2]
    if math.hypot(i,j+4.4)<3.2: return WIT if abs(abs(i)-1.5)<.6 and -6<j<-5 else KALK[4]
    if abs(abs(i)-(2+(-j-7)*.9))<.8 and -9.5<j<-6.5: return KALK[4]
def t_blad(i,j):
    a,b=(i+j)/1.41,(i-j)/1.41
    if abs(b)<8.6 and abs(a)<4.6*math.cos(b/8.8*1.57): return BLAD[0] if abs(a)<.75 else BLAD[1] if a<0 else BLAD[2]
    if abs(a)<.8 and -10<b<-7: return BLAD[0]
def t_ster(i,j):
    if ((i*.94+j*.34)/9.6)**2+((-i*.34+j*.94)/2.9)**2<1 and not ((i*.94+j*.34)/7.6)**2+((-i*.34+j*.94)/1.5)**2<1 and not(math.hypot(i,j)<5 and -i*.34+j*.94<0): return GOUD[0]
    if math.hypot(i,j)<5: return PAARS[1] if i+j<-1 else PAARS[2]
    if (round(i-.5),round(j-.5)) in((-6,-6),(6,5),(-4,7),(3,-8)): return WIT
# ---- 1 Salterra, Ground
def g_grond():
    """ronde heuvel in de zoutkorst: drie ringen aarde met een korst van zeshoekig zout; bovenin gaat het gat de grond in"""
    W,H=144,120; c=C(W,H); cx=72; vq,_=voronoi(32,24,6,8,1.3); R_=np.roll; barst=(R_(vq,-1,0)!=vq)|(R_(vq,-1,1)!=vq); licht=R_(barst,1,0)|R_(barst,1,1)
    for rx,ry,cy,h in ((69,32,62,19),(52,24,43,15),(35,16,27,13)):
        for x in range(cx-rx,cx+rx):
            n=(x-cx+.5)/rx; e=math.sqrt(max(0,1-n*n)); y0,y1=round(cy-ry*e),round(cy+ry*e); yb=y1+h
            for y in range(y0,yb+1):
                d=y-y1
                if d<=0: q=ZOUTB[1] if barst[y%24,x%32] else AARDE[2] if licht[y%24,x%32] else AARDE[0 if n<.2 else 1]; q=ZOUTB[0 if n<.3 else 1] if d>-3 or y-y0<2 else q
                else:                                          # aardlagen met zout dat eroverheen druipt
                    drup=(3,4,3,3,5,3,2,4)[(x//2)%8]; t=(1 if n<-.55 else 1 if n<.35 else 2)+(d*3//h==1)+(n>.75); t=min(3,t-(d%6==1 and t>1)); q=ZOUTB[0 if n<.3 else 2] if d<drup-1 else ZOUTB[3] if d<drup else AARDE[t]
                    if d in(h*2//5+(x//9%2),): q=AARDE[3]
                    if (x*7+d*13)%53==0 and d>drup: q=AARDE[0]
                    if d>=h-1: q=AARDE[4]
                c.p(x,y,q)
    c.outline(AARDE[4])
    for y in range(-9,10):                                       # de kuil bovenin
        for x in range(-20,20):
            d=((x+.5)/20)**2+(y/9.)**2
            if d<=1: e=((x+.5)/20)**2+((y-3)/9.)**2; c.p(cx+x,25+y,AARDE[4] if d>.86 else AARDE[2 if x<4 else 3] if e>.86 else AARDE[3 if y>2 else 4] if e>.55 else ZWART)
    for x in (cx+4,cx+12): lijntje(c,x,15,x-2,31,HOUT[4],3); lijntje(c,x+1,15,x-1,30,HOUT[0])   # ladder de kuil in
    for y in (18,22,26): c.r(cx+5,y,cx+12,y+1,HOUT[4]); c.r(cx+6,y,cx+11,y,HOUT[1])
    for i,(x,y) in enumerate(((18,63),(122,63),(32,42),(108,42))):  # zoutkristallen op de ringen
        poly(c,[(x-6,y+4),(x-3,y-9),(x+1,y-3),(x+4,y-7),(x+8,y+4)],lambda a,b,x=x:ZOUTB[0] if a<x-2 or x+1<a<x+4 else ZOUTB[2]); lijntje(c,x-6,y+5,x+8,y+5,ZOUTB[4]); lijntje(c,x-4,y-9,x-7,y+4,ZOUTB[4]); lijntje(c,x+1,y-4,x-2,y-10,ZOUTB[4]); lijntje(c,x+5,y-8,x+9,y+4,ZOUTB[4]); lijntje(c,x+1,y-4,x+4,y-8,ZOUTB[4])
    gympoort(c,cx,112,ZOUTB,OKER,t_berg,10); return c
# ---- 2 Helado Heights, Ice
def kristal(c,x,yb,w,h,sch=0,R=IJS):
    """zeskantige ijspunt: licht vlak links, midden, schaduw rechts, schuine top"""
    a,b=x-w//2,x+w//2; k=max(3,w*2//3); T=lambda y:round(sch*(yb-y)/h)
    for y in range(yb-h,yb+1):
        j=y-(yb-h); s=T(y); l,r=(a,b) if j>=k else (round(x-w/2*j/k),round(x+w/2*j/k)); m1,m2=l+(r-l)*3//10,l+(r-l)*7//10
        for q in range(l,r+1): c.p(q+s,y,R[4] if q in(l,r) else R[0] if q<=m1 else R[1] if q<=m2 else R[2] if y<yb-8 else R[3])
        if j>4: c.p(m1+s,y,WIT)
        if j>k and (j-k)%13<5 and m1+3+(j-k)%13<m2: c.p(m1+3+(j-k)%13+s,y,WIT)
def g_ijs():
    """steil sneeuwdak van een berghut waar de gletsjer aan beide kanten doorheen is gegroeid"""
    W,H=128,120; c=C(W,H); cx=64
    for x,yb,w,h,s in ((26,92,20,74,-6),(102,92,20,70,6),(44,60,16,54,-3),(86,60,16,50,4)): kristal(c,x,yb,w,h,s)
    m=np.zeros((H,W),bool); top=lambda x:40+int(abs(x-cx+.5)*1.02)+(2 if abs(x-cx+.5)>30 else 0)
    for x in range(cx-46,cx+46): m[top(x):min(top(x)+9,96),x]=True
    romp(c,cx-38,72,76,34,HOUT,4,False)
    for y in range(76,104,6): c.r(cx-37,y,cx+36,y,HOUT[3])
    for x in range(cx-38,cx+38): c.r(x,top(x),x,96 if top(x)<96 else top(x),HOUT[2 if (x//4)%2 else 1])
    c.r(cx-39,97,cx+38,106,IJS[4])
    for x in range(cx-38,cx+38): c.r(x,98,x,105,IJS[1 if x<cx else 2]); c.p(x,98,WIT); x%10==2 and c.r(x,99,x,105,IJS[3])
    for x in (cx-37,cx+25): venster(c,x+1,80,9,10,BLW,False,True)
    volume(c,m,30,lambda x,y,d:SNEEUW[(1 if d%11 in(9,10) and x%9<6 else 0) if x<cx else (2 if d%11 in(9,10) and x%9<6 else 1)+(x>cx+36)],SNEEUW[4]); g=C(W,H)
    for y,x in zip(*np.nonzero(m)): d=y-top(x); rag=(0,1,2,1,0,1,2,2)[x%8]; g.p(x,y,(WIT if x<cx else SNEEUW[1]) if d<4+rag else SNEEUW[2] if d<5+rag else HOUT[0 if x<cx else 1] if d<8 else HOUT[3])
    g.outline(SNEEUW[4]); c.at(g,0,0)
    for i,x in enumerate(range(cx-42,cx+44,5)):                  # ijspegels aan de dakrand
        if abs(x-cx)>20: y=top(x)+10; n=(5,8,4,7)[i%4]; c.r(x,y,x+1,y+n-2,IJS[0]); c.p(x,y+n-1,IJS[1]); c.p(x+1,y+n-2,IJS[2])
    for x,yb,w,h,s in ((12,108,18,46,-5),(116,108,18,42,5),(27,110,12,26,-2),(101,110,12,24,3)): kristal(c,x,yb,w,h,s)
    gympoort(c,cx,112,IJS,BLW,t_sneeuw,14,SNEEUW,zuil=True); return c
# ---- 3 San Picante, Fire
def oven(c,cx,yb,r,h,nek=.36,gaten=True):
    """flesvormige oven van leem: gloed uit de mond en de stookgaten"""
    for y in range(yb-h,yb+1):
        v=(y-(yb-h))/h; k=r*(nek+(1-nek)*min(1,max(0,(v-.12)/.62))**.8) if v>.08 else r*(nek+.12); e=0
        for x in range(int(-k-1),int(k+1)):
            u=(x+.5)/k
            if abs(u)>1: continue
            Y=y; bol_=round(r*.28*math.sqrt(1-u*u))
            if y==yb: [c.p(cx+x,yb+q,ADO[0 if u<-.62 else 1 if u<.15 else 2 if u<.7 else 3]) for q in range(bol_+1)]
            j=(y-yb-bol_)%8; t=0 if u<-.62 else 1 if u<.15 else 2 if u<.7 else 3; t=min(3,t+(j==0 or (x+(y-yb-bol_)//8*5)%12==0 and v>.1)); c.p(cx+x,Y,ADO[t] if v>.08 else ADO[0 if u<.2 else 1])
    a,b=r*(nek+.02),r*.13+1; y0=yb-h+1                           # mond van boven gezien
    for y in range(int(-b-1),int(b+2)):
        for x in range(int(-a-2),int(a+2)):
            d=((x+.5)/a)**2+(y/b)**2
            if d<1.35: c.p(cx+x,y0+y,ADO[0] if d>1 else GLOED[3] if d>.75 else GLOED[2 if y<0 else 1] if d>.3 else GLOED[0])
    if gaten:
        for i in (-1,1):
            x=cx+round(i*r*.44); y=yb-round(h*.34)
            for q in range(-3,3): s=1 if q in(-3,2) else 0; c.r(x+q,y+s-1,x+q,y+8,GLOED[4]); q in(-2,-1,0,1) and c.r(x+q,y+1,x+q,y+7,GLOED[2 if q in(-2,1) else 1]); q in(-1,0) and c.r(x+q,y+4,x+q,y+7,GLOED[0])
def g_vuur():
    """lemen hal met stookovens op het dak, zoals het dorp zelf van leem is; de ovens branden"""
    W,H=112,120; c=C(W,H); cx=56
    romp(c,3,84,106,29,ADO,6,False); c.r(2,55,109,84,ADO[4]); c.r(3,56,108,83,ADO[0]); c.r(6,60,105,79,ADO[3]); c.r(6,63,105,79,ADO[2]); c.r(3,80,108,83,ADO[0]); c.r(106,60,108,83,ADO[1])
    for x in range(9,104,8): c.p(x,68+(x//8%3)*3,ADO[1]); c.p(x+1,68+(x//8%3)*3,ADO[1])
    for x in list(range(9,30,9))+list(range(82,104,9)): c.r(x-1,86,x+4,91,HOUT[4]); c.r(x,87,x+3,90,HOUT[1]); c.r(x,87,x+1,88,HOUT[0]); c.r(x,92,x+4,93,ADO[3])
    for x in (10,95): c.r(x-1,97,x+7,107,ADO[4]); c.r(x,98,x+6,106,GLOED[2]); c.r(x+1,101,x+5,106,GLOED[1]); c.r(x+3,98,x+3,106,ADO[4]); c.r(x-2,108,x+8,109,ADO[0])
    t=C(W,H); oven(t,20,68,15,40); t.outline(ADO[4]); c.at(t,0,0); t=C(W,H); oven(t,92,68,15,40); t.outline(ADO[4]); c.at(t,0,0); t=C(W,H); oven(t,56,62,27,56,.34); t.outline(ADO[4]); c.at(t,0,0)
    gympoort(c,cx,112,ADO,GLOED,t_vlam,12,TEJA); return c
# ---- 4 Las Ruincas, Dragon
def g_draak():
    """de stenen hal op zijn gestapelde voet, met een dak van drakenschubben en een kam over de nok; slangenkoppen naast de trap"""
    from terras import pmuur,IN,trapdeur,INCATEX
    W,H=176,144; c=C(W,H); m=88; pmuur(c,6,104,164,34,IN,8); c.r(8,88,167,103,IN[4])
    for y in range(89,104):
        for x in range(9,167): c.p(x,y,IN[max(0,INCATEX[y%32,x%32]-(1 if y<91 else 0))])
    c.r(6,102,169,104,IN[0]); c.r(6,105,169,105,IN[2]); pmuur(c,30,62,116,34,IN,6); c.shade(33,62,143,68,[IN])
    for x in (46,126): trapdeur(c,x,88,15,4,5,BLW,vol=False)
    g=C(W,H); S=TURK
    for y in range(10,60):                                       # schubben: rijen van 8, om en om verspringend
        a=0 if y<27 else 1; k=(56+(y-10)//3) if not a else 64+(y-27)//3; rij=(y-10)//6; j=(y-10)%6
        for x in range(-k,k):
            i=(x+rij%2*4)%8-3.5; r_=j-(4.2-(abs(i)**2)*.32); t=(1 if not a else 2); t+=1 if r_>.6 else -1 if j<2 and abs(i)<2 else 0; g.p(m+x,y,S[4] if -.4<=r_<=.6 else S[max(0,min(3,t+(x>k-8)-(x<-k+5)))])
    g.r(m-62,58,m+61,61,S[4]); g.outline(S[4]); c.at(g,0,0)
    for i,x in enumerate(range(m-56,m+57,14)):                   # kam: stekels van goud over de nok
        h=11-abs(x-m)//12; poly(c,[(x-6,31),(x-1,30-h),(x+6,31)],lambda a,b,x=x:GOUD[1] if a<x else GOUD[2]); lijntje(c,x-7,31,x-2,29-h,GOUD[4]); lijntje(c,x-1,29-h,x+6,31,GOUD[4])
    c.r(m-60,31,m+59,34,GOUD[4]); c.r(m-60,32,m+59,33,GOUD[2]); c.r(m-60,32,m+20,32,GOUD[1])
    for x0 in (4,140):                                           # torens met banier
        c.shade(x0+33,60,x0+37,100,[IN]); pmuur(c,x0,56,32,48,IN,6); c.r(x0-1,41,x0+32,56,IN[4]); c.r(x0,42,x0+31,55,IN[0]); c.r(x0+4,45,x0+27,52,IN[3]); c.r(x0+5,47,x0+26,52,IN[2])
        c.r(x0+9,60,x0+22,92,ROOD[4]); c.r(x0+10,61,x0+21,90,ROOD[2]); c.r(x0+10,61,x0+11,90,ROOD[1]); weave(c,x0+10,62,12); weave(c,x0+10,83,12)
        for i in range(x0+10,x0+22,3): c.r(i,91,i,93,GEEL)
        for y,x in ((70,16),(72,14),(74,16),(76,18),(78,16)): c.r(x0+x-1,y,x0+x+1,y+1,GEEL)
    gympoort(c,m,103,IN,NACHT,t_draak,16,TURK,zuil=False,h=62)
    for q in range(5): y=104+q*7; a,b=m-18-q,m+17+q; c.r(a-1,y-1,b+1,y+7,IN[4]); c.r(a,y,b,y+3,IN[0]); c.r(a,y+4,b,y+6,IN[2])
    for s in (-1,1):                                             # drakenlijf als leuning, kop onderaan
        X=lambda i:(m-1-i if s<0 else m+i); K=lambda i:0 if s<0 else 1
        for y in range(94,126):
            for i in range(22,31): t=(y+(i//3)*2)%6; c.p(X(i),y,TURK[4] if i in(22,30) or y==94 else TURK[3 if t==5 else 2 if t>2 else 1])
        for y in range(118,141):
            k=(5,7,8,9,9,9,9,9,8,8,8,7,7,7,7,7,7,7,6,6,5,4,3)[y-118]
            for i in range(-k,k+1): e=abs(i)==k or y in(118,140); q=TURK[4] if e else TURK[1 if (i*s)<-1 else 0 if abs(i)<3 and y<132 else 2]; c.p(X(26)+i,y,q)
        for i in (-5,4): c.r(X(26)+i,125,X(26)+i+1,128,GOUD[1]); c.p(X(26)+i+(i>0),127,ZWART); c.r(X(26)+i-(i<0),123,X(26)+i+1+(i>0),123,TURK[4])
        for i in (-3,3): c.p(X(26)+i,134,TURK[4]); c.p(X(26)+i,135,TURK[4])
        c.r(X(26)-5,137,X(26)+5,137,TURK[4]); c.p(X(26)-4,138,WIT); c.p(X(26)+4,138,WIT)
        for i,z in ((-7,-1),(7,1)): lijntje(c,X(26)+i,119,X(26)+i+z*3,113,GOUD[4],2); lijntje(c,X(26)+i,118,X(26)+i+z*2,114,GOUD[1])
        kogel(c,X(26),104,6)
    return c
# ---- 5 Havenstad, Poison
def vat(c,cx,yb,r,h,R,vol=True):
    """ronde tank van ijzer, van boven open"""
    b=r*.42; t=C(c.w,c.h); y0=yb-h
    for x in range(-r,r):
        u=(x+.5)/r; e=b*math.sqrt(1-u*u); q=0 if -.75<u<-.45 else 1 if u<.1 else 2 if u<.65 else 3
        for y in range(round(y0),round(yb+e)+1): d=round(yb+e)-y; t.p(cx+x,y,IJZER[4] if d in(0,) else IJZER[min(3,q+1)] if (d%15) in(4,8) else IJZER[q] if 4<d%15<8 else R[q+(d%15==3 and q<3)] if y>y0 else R[0])
    for y in range(int(-b)-1,int(b)+2):
        for x in range(-r,r):
            d=((x+.5)/r)**2+(y/b)**2; d2=((x+.5)/(r-3))**2+(y/(b-2))**2
            if d<=1: t.p(cx+x,y0+y,IJZER[0 if x+y*2<0 else 1] if d2>1 else PAARS[4] if ((x+.5)/(r-3))**2+((y-2.5)/(b-2))**2>1 else PAARS[2])
    if vol:
        for i,(x,y,q) in enumerate(((-.45,.1,.2),(.3,.35,.16),(.1,-.25,.13),(-.1,.55,.1),(.6,0,.1))):
            X,Y,Q=cx+x*r,y0+y*b+1,max(1.4,q*r)
            for yy in range(int(Y-Q),int(Y+Q)+1):
                for xx in range(int(X-Q),int(X+Q)+1):
                    d=math.hypot(xx-X,yy-Y)
                    if d<=Q: t.p(xx,yy,PAARS[0] if d>Q-1 else PAARS[1])
            t.p(int(X-Q*.3),int(Y-Q*.3),WIT)
    t.outline(IJZER[4]); c.at(t,0,0)
def g_gif():
    """oude stokerij aan de haven: baksteen, golfplaat in gelapte kleuren en open vaten vol paars spul dat overloopt"""
    W,H=128,120; c=C(W,H); cx=64
    for y in range(80,113):                                      # bakstenen muur
        for x in range(18,110): j=y%4; i=(x+(y//4%2)*4)%8; c.p(x,y,BAKST[3] if y<84 else BAKST[2] if j==3 or i==7 else BAKST[0] if x<20 else BAKST[1] if x<106 else BAKST[2])
    c.r(17,80,17,112,BAKST[4]); c.r(110,80,110,112,BAKST[4]); c.r(17,113,110,113,BAKST[4]); kl=(MAGR,TURK,OKER,MAGR,BLW,ROZE,TURK,MAGR)
    for a,(y0,y1) in enumerate(((26,46),(51,80))):               # dak: twee vlakken golfplaat, elke plaat een eigen kleur
        for y in range(y0,y1):
            for x in range(12,116): p=(x-12)//16; R=kl[(p*3+a*2+(y-y0)//15*5)%8]; q=x%4; t=(0,1,1,2)[q]+(1 if a else 0)-(0 if a else 0); t+=(y-y0)%15==14; c.p(x,y,R[min(4,t)])
        c.r(11,y0,11,y1,IJZER[4]); c.r(116,y0,116,y1,IJZER[4])
    c.r(12,25,115,25,IJZER[4]); c.r(11,46,116,51,IJZER[4]); c.r(12,47,115,48,IJZER[0]); c.r(12,49,115,50,IJZER[2]); c.r(11,80,116,82,IJZER[4]); c.r(12,79,115,80,IJZER[1])
    for x,h in ((34,24),(92,20)):                                # schoorstenen met groene damp
        c.r(x-6,30-h+4,x+5,34,BAKST[4]); c.r(x-5,30-h+5,x+4,33,BAKST[1]); c.r(x-5,30-h+5,x-4,33,BAKST[0]); c.r(x+2,30-h+5,x+4,33,BAKST[2]); c.r(x-7,30-h+2,x+6,30-h+7,IJZER[4]); c.r(x-6,30-h+3,x+5,30-h+4,SLIJM[1]); c.r(x-6,30-h+5,x+5,30-h+6,IJZER[1])
    vat(c,20,98,18,44,PAARS); vat(c,109,100,16,30,SLIJM)
    for x,y,n in ((9,58,24),(12,60,34),(28,61,18),(100,75,14),(117,76,20)):   # overlopend
        c.r(x,y,x+2,y+n,PAARS[1]); c.r(x+2,y,x+2,y+n,PAARS[2]); c.r(x-1,y+n-2,x+3,y+n,PAARS[1]); c.r(x,y+n+1,x+2,y+n+1,PAARS[3]); c.p(x,y+n-2,WIT)
    for a,b in (((38,66),(50,66)),((50,66),(50,72))): pass
    c.r(37,62,48,68,IJZER[4]); c.r(37,63,47,67,IJZER[1]); c.r(37,63,47,63,IJZER[0]); c.r(37,66,47,67,IJZER[2])
    c.r(80,64,97,70,IJZER[4]); c.r(81,65,97,69,IJZER[1]); c.r(81,65,97,65,IJZER[0]); c.r(81,68,97,69,IJZER[2]); c.r(93,64,99,82,IJZER[4]); c.r(94,65,98,82,IJZER[1]); c.r(94,65,94,82,IJZER[0]); c.r(97,69,98,82,IJZER[2])
    gympoort(c,cx,112,STEEN,PAARS,t_gif,14,MAGR); return c
# ---- 6 Rio de Saudade, Bug
def g_kever():
    """vlinderdak: witte strandhal in gebogen beton, het dak zijn vier vleugels van een blauwe morpho, de poort is het lijf"""
    W,H=144,112; c=C(W,H); cx=72
    for x in range(12,132):                                      # gebogen gevel van glas en wit beton
        n=(x-cx+.5)/60; e=int(8*math.sqrt(max(0,1-n*n))); yb=97+e
        for y in range(62,yb+1): f=yb-y; q=x%12; c.p(x,y,KALK[4] if f==0 else KALK[0 if n<0 else 1] if f<5 else KALK[3] if f==5 else KALK[0] if q in(0,) else KALK[1] if q==1 else KALK[3] if q==2 else GLAS[1] if (x+y)%24<5 else GLAS[2 if n<.4 else 3])
    c.outline(KALK[4]); m=np.zeros((H,W),bool); D=np.zeros((H,W)); V=np.zeros((H,W),int); w=C(W,H)
    def deel(ax,ay,a,b,hoek,nr):
        t=math.radians(hoek)
        for y in range(H):
            for x in range(cx,W):
                i,j=x+.5-cx-ax,y+.5-ay; u=i*math.cos(t)+j*math.sin(t); v=-i*math.sin(t)+j*math.cos(t); s=(abs(u)/a)**2.3+(abs(v)/b)**2.3
                if s<=1 and (not m[y,x] or 1-s>D[y,x]): m[y,x]=True; D[y,x]=1-s; V[y,x]=nr
    deel(30,58,31,17,14,2); deel(36,30,36,20,-24,1)
    m2=m|m[:,::-1]; bv=~er(m2,5)&m2
    for y in range(H):
        for x in range(W):
            if not m2[y,x]: continue
            X=x if x>=cx else W-1-x; i,j=X-cx,y-46; nr=V[y,X]; d=math.hypot(i,j*1.2); ang=math.degrees(math.atan2(j,i)); t=0 if d<20 else 1 if d<46 else 2; t+=x>=cx and d>30
            ader=min(abs(ang-q) for q in (-50,-28,-8,16,38,62))*d/57<.7 and d>10; q=MOR[min(3,t+(1 if ader else 0))]
            if bv[y,x]: q=MOR[4]
            w.p(x,y,q)
    for y in range(6,H-6,1):                                     # witte stippen in de rand
        for x in range(4,W-4): pass
    er8=er(m2,2)&~er(m2,4); zet=[]
    for y,x in sorted(zip(*np.nonzero(er8)),key=lambda q:(math.atan2(q[0]-46,abs(q[1]-cx+.5)),q[1])):
        X=x if x>=cx else W-1-x
        if all(math.hypot(X-a,y-b)>7 for a,b in zet) and X-cx>22: zet.append((X,y)); w.r(X-1,y,X,y+1,WIT); w.r(W-1-X,y,W-X,y+1,WIT)
    for sx in (cx+34,cx-35):                                      # oogvlek op de ondervleugel
        for y in range(-6,7):
            for x in range(-6,7):
                d=math.hypot(x+.5,y+.5); d<6.2 and w.p(sx+x,60+y,MOR[4] if d>5 else GOUD[1] if d>3.4 else MOR[4] if d>1.6 else WIT)
    for y in range(H-6):                                         # dikte van het betonnen dak + schaduw op de gevel
        for x in range(W):
            if m2[y,x] and not m2[y+1,x]:
                c.shade(x,y+5,x,y+9,[KALK,GLAS]) if c.a[y+5,x,3] else None
                for q in range(1,6): c.p(x,y+q,KALK[0] if q<3 else KALK[2] if q<5 else KALK[4])
    w.outline(MOR[4]); c.at(w,0,0)
    for s in (-1,1):                                             # voelsprieten
        pts=[(4,34),(7,24),(12,15),(19,10)]
        for (a,b),(d,e) in zip(pts,pts[1:]): lijntje(c,cx+s*a-(s<0),b,cx+s*d-(s<0),e,HOUT[4],2)
        kx=cx+s*21-(s<0); c.r(kx-3,6,kx+3,12,HOUT[4]); c.r(kx-2,7,kx+2,11,GOUD[1]); c.r(kx-2,7,kx-1,8,GOUD[0])
    gympoort(c,cx,104,KALK,BLAD,t_kever,22,HOUT,h=62); return c
# ---- 7 Switi Moksi City, Grass
def g_blad():
    """wit houten huis op een bakstenen voet, zoals de oude stad, met een reuzenboom die door het dak is gegroeid"""
    W,H=128,136; c=C(W,H); cx=64; y=schilddak(c,6,48,W-12,14,26,HOUT,14)
    for yy in range(y,129):                                      # witte planken, bakstenen voet
        for x in range(10,118): f=128-yy; q=(yy-y)%5; c.p(x,yy,(BAKST[2] if yy%4==3 or (x+(yy//4%2)*4)%8==7 else BAKST[1 if x<112 else 2]) if f<8 else BAKST[4] if f==8 else KALK[2] if yy<y+4 else KALK[2] if q==4 else KALK[0] if q==0 else KALK[1 if x<112 else 2])
    c.r(9,y,9,128,KALK[4]); c.r(118,y,118,128,KALK[4]); c.r(9,129,118,129,BAKST[4])
    for x in (18,99): raam(c,x,y+10,10,14,BLAD); c.r(x-4,y+24,x+13,y+25,KALK[4]); c.r(x-4,y+24,x+13,y+24,WIT)
    for x in (11,33,91,113): c.r(x-1,y+1,x+4,121,KALK[4]); c.r(x,y+1,x+3,120,WIT); c.r(x+2,y+1,x+3,120,KALK[1])
    k=C(W,H)                                                     # stam en wortels
    for yy in range(36,76): n=9+max(0,yy-64)//2; [k.p(cx+x,yy,HOUT[0 if x<-n+4 else 1 if x<1 else 2 if x<n-4 else 3] if (x+yy//5)%6 else HOUT[3]) for x in range(-n,n)]
    for s in (-1,1):
        for q,(a,b) in enumerate(((26,60),(38,56))):
            px=cx+s*8; py=66
            for i in range(60):
                f=i/59; X=round(px+s*(a*f)); Y=round(py+(b-(10*q))*f**1.8+3*math.sin(f*7)); r=max(1,round(4*(1-f)+1)); k.r(X-r,Y-1,X+r,Y+1,HOUT[1]); k.r(X-r,Y-1,X-r+1,Y+1,HOUT[0]); k.r(X+r-1,Y-1,X+r,Y+1,HOUT[3])
    k.outline(HOUT[4]); c.at(k,0,0); r=random.Random(4); b=C(W,H)
    pl=[]; DB=[BLAD[1],BLAD[2],BLAD[3],BLAD[3],BLAD[4]]
    for rij,yy in enumerate(range(13,54,8)):                     # rijen dakpansgewijs, onderste rij in de schaduw
        for x in range(4,128,14):
            X=x+rij%2*7; n=((X-cx)/56)**2+((yy-31)/23)**2
            if n<=1: pl.append((yy+r.randrange(-1,2),X+r.randrange(-2,3),r.choice((9,10,11)),X))
    for Y,X,q,x0 in sorted(pl): clump(b,X,Y,q,DB if Y>44 or X>104 and Y>28 else BLAD,r)
    b.outline(BLAD[4]); c.at(b,0,0)
    for i in range(26):                                          # bloesem
        x,yy=r.randrange(12,116),r.randrange(8,48)
        if b.a[yy-2:yy+3,x-2:x+3,3].all(): R=(ROZE,GOUD)[i%2]; c.r(x-1,yy,x+1,yy,R[1]); c.r(x,yy-1,x,yy+1,R[1]); c.p(x-1,yy-1,R[0]); c.p(x+1,yy+1,R[3])
    gympoort(c,cx,128,KALK,BLAD,t_blad,12,BLAD); return c
# ---- 8 Astrazonas, Cosmic
def g_ster():
    """sterrenwacht op een ronde houten voet in de jungle: een nachtblauwe planeet met een gouden ring en een kijker in de spleet"""
    W,H=144,128; c=C(W,H); cx=72
    for x in range(cx-50,cx+50):                                 # palissade
        n=(x-cx+.5)/50; e=12*math.sqrt(max(0,1-n*n)); yb=round(106+e); s=math.asin(max(-1,min(1,n))); p=int(s*16+40); r_=int((x+1-cx+.5)/50*1000)
        for y in range(70,yb+1): f=yb-y; q=(s*16+40)%1; t=1 if n<-.3 else 2; t=t-1 if q<.4 and n<.6 else t+(q>.75); t+=n>.75; c.p(x,y,HOUT[4] if f==0 or q>.88 else RIET[1 if (x+f)%3 else 3] if 14<=f<18 else HOUT[max(0,min(3,t))])
    r=random.Random(2)
    for x0 in (26,30,113,117,38,107):                             # lianen
        n=r.randrange(12,24); y0=84
        for j in range(n): c.p(x0+(j//4)%2,y0+j,BLAD[2]); j%4==1 and (c.p(x0+1,y0+j,BLAD[1]),c.p(x0-1,y0+j,BLAD[1]))
    c.outline(HOUT[4]); R=46; cy=56
    def ring(voor):
        for y in range(-26,27):
            for x in range(-71,71):
                i,j=x+.5,y+.5; a=(i/71)**2+(j/21)**2; b=(i/57)**2+(j/13.5)**2
                if a<=1 and b>=1 and (j>=0)==voor: m_=(i/64)**2+(j/17.2)**2; c.p(cx+x,cy+16+y,GOUD[4] if a>.94 or b<1.07 else GOUD[3] if abs(m_-1)<.035 else GOUD[0 if i<-20 else 1 if i<30 else 2] if m_>1 else GOUD[1 if i<-20 else 2])
                if voor and j>0 and 1<a<=1.28 and abs(i)<71 and c.a[min(H-1,cy+16+y),cx+x,3]: q=GOUD[3] if a<1.16 else GOUD[4]; c.p(cx+x,cy+16+y,q)
    ring(False)
    for y in range(-R,R+1):
        for x in range(-R,R):
            i,j=x+.5,y; d=math.hypot(i,j)
            if d>R: continue
            z=math.sqrt(max(0,R*R-d*d)); l=(-.5*i-.6*j+.6*z)/R; t=1 if l>.8 else 2 if l>.28 else 3; t=0 if math.hypot(i+18,j+22)<6 else t; t=4 if d>R-1 else t; c.p(cx+x,cy+y,NACHT[t])
    ster=[(-30,-8),(-20,-18),(-6,-14),(-26,6),(-12,4)]; ster2=[(24,-22),(33,-8),(26,6),(38,4)]
    for S in (ster,ster2):                                       # sterrenbeelden
        for a,b in zip(S,S[1:]): lijntje(c,cx+a[0],cy+a[1],cx+b[0],cy+b[1],NACHT[0 if S is ster else 1])
        for a,b in S: c.r(cx+a-1,cy+b,cx+a+1,cy+b,WIT); c.r(cx+a,cy+b-1,cx+a,cy+b+1,WIT)
    for a,b in ((-36,-14),(-12,-32),(-2,-2),(-34,12),(36,-20),(20,2),(-24,-30),(30,-30)): c.p(cx+a,cy+b,GOUD[1])
    poly(c,[(cx+3,cy-44),(cx+17,cy-41),(cx+21,cy-4),(cx+4,cy-4)],ZWART)       # spleet met kijker
    lijntje(c,cx+2,cy-44,cx+3,cy-4,GOUD[1],2); lijntje(c,cx+17,cy-42,cx+21,cy-4,GOUD[2],2)
    poly(c,[(cx+8,cy-10),(cx+12,cy-50),(cx+24,cy-48),(cx+18,cy-9)],lambda x,y:STEEN[0] if x<cx+13 else STEEN[1] if x<cx+17 else STEEN[3]); 
    for q in (0,20): poly(c,[(cx+9-q//10,cy-28+q-8),(cx+22-q//10,cy-26+q-8),(cx+22-q//10,cy-22+q-8),(cx+9-q//10,cy-24+q-8)],GOUD[1])
    poly(c,[(cx+10,cy-54),(cx+27,cy-51),(cx+26,cy-46),(cx+10,cy-49)],lambda x,y:GLAS[1] if y<cy-50 else GOUD[2]); lijntje(c,cx+9,cy-55,cx+27,cy-52,GOUD[4]); lijntje(c,cx+8,cy-48,cx+7,cy-10,STEEN[4]); lijntje(c,cx+25,cy-46,cx+19,cy-9,STEEN[4]); lijntje(c,cx+27,cy-52,cx+26,cy-46,GOUD[4]); lijntje(c,cx+9,cy-54,cx+9,cy-49,GOUD[4])
    ring(True); gympoort(c,cx,120,STEEN,NACHT,t_ster,8,NACHT,h=62); return c
GYMS=dict(g_grond=g_grond,g_ijs=g_ijs,g_vuur=g_vuur,g_draak=g_draak,g_gif=g_gif,g_kever=g_kever,g_blad=g_blad,g_ster=g_ster)
def gym(n):
    """gym voor op een kaart; breedte altijd een oneven aantal cellen, zodat de deur midden op een cel komt"""
    o=GYMS[n]()
    if o.w//16%2==0 and n!='g_ijs': c=C(o.w+16,o.h); c.a[:,8:-8]=o.a; o=c
    a=o.a.copy(); a[...,:3]&=0xF8; a[a[...,3]==0]=0; m=o.w//2     # bij te veel tegels: poort nooit samenvoegen, de rest liever niet
    for y in range(0,o.h,8):
        for x in range(0,o.w,8):
            t=a[y:y+8,x:x+8].tobytes(); (gba.BESCHERM.add(t) if m-32<=x<m+32 and y>=o.h-72 else gba.ZACHT.__setitem__(t,8))
    return o
GROND=dict(g_grond=hx('f8f8f8')[0],g_ijs=(232,240,248),g_vuur=(248,216,160),g_draak=(200,208,120),g_gif=(216,216,208),g_kever=(248,232,192),g_blad=(168,208,112),g_ster=(120,168,88))
if __name__=='__main__':
    v=Image.new('RGB',(4*184+8,2*152+8),(90,90,100))
    for q,(n,f) in enumerate(GYMS.items()):
        o=f(); x,y=8+q%4*184,8+q//4*152; v.paste(GROND[n],(x,y,x+176,y+144)); im=Image.fromarray(o.a); v.paste(im,(x+(176-o.w)//2,y+144-o.h),im)
    v.resize((v.width*3,v.height*3),0).save(sys.argv[1])
