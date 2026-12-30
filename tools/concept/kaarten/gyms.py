"""De acht gyms van Sielo: elk gebouw een eigen vorm naar type en plek, met één vast gym-motief: de ingang (`gympoort`).
Motief, overal even groot: rond schild met gouden rand en het typeteken, geweven band, dubbele deur met Poké Ball, twee zuilen met een Poké Ball erop.
Vel met alle gyms: python3 tools/concept/kaarten/gyms.py <uit.png>"""
from sielo import *
from huizen import schild as schilddak
import terras
import numpy as np
from ruimtelijk import *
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
def _rups():
    """Caterpie uit de game (overworldsprite van voren), gecentreerd: ook het teken op het podium binnen"""
    d=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/graphics/pokemon/caterpie/'; a=np.array(Image.open(d+'overworld.png'))[:32,:32]%16; a=a*(a>0); k=np.argwhere(a>0); (y0,x0),(y1,x1)=k.min(0),k.max(0)+1
    return a[y0:y1,x0:x1],[tuple(map(int,q.split())) for q in open(d+'overworld_normal.pal').read().split('\n')[3:19]]
_RU,_RP=_rups()
def t_rups(i,j):                                                 # Caterpie i.p.v. het getekende lieveheersbeestje (Jordi, 30 dec: "generieke insecten in een pokemon game kan niet")
    x,y=int(i+_RU.shape[1]/2),int(j+_RU.shape[0]/2)
    if i>=-_RU.shape[1]/2 and j>=-_RU.shape[0]/2 and y<_RU.shape[0] and x<_RU.shape[1] and _RU[y,x]: return _RP[_RU[y,x]]
def t_blad(i,j):
    a,b=(i+j)/1.41,(i-j)/1.41
    if abs(b)<8.6 and abs(a)<4.6*math.cos(b/8.8*1.57): return BLAD[0] if abs(a)<.75 else BLAD[1] if a<0 else BLAD[2]
    if abs(a)<.8 and -10<b<-7: return BLAD[0]
def t_ster(i,j):
    if ((i*.94+j*.34)/9.6)**2+((-i*.34+j*.94)/2.9)**2<1 and not ((i*.94+j*.34)/7.6)**2+((-i*.34+j*.94)/1.5)**2<1 and not(math.hypot(i,j)<5 and -i*.34+j*.94<0): return GOUD[0]
    if math.hypot(i,j)<5: return PAARS[1] if i+j<-1 else PAARS[2]
    if (round(i-.5),round(j-.5)) in((-6,-6),(6,5),(-4,7),(3,-8)): return WIT
# ---- stoffen (zie ruimtelijk.py)
_vq,_=voronoi(32,24,6,8,1.3); BARST=(np.roll(_vq,-1,0)!=_vq)|(np.roll(_vq,-1,1)!=_vq); BLICHT=np.roll(BARST,1,0)|np.roll(np.roll(BARST,1,0),1,1)
I=lambda a:np.floor(a).astype(int)
def baksteen(R2=None): return lambda q:np.where((I(q.z)%4==0)|((I(np.where(abs(q.nx)>.7,q.y,q.x))+I(q.z)//4%2*4)%8==0),.9,np.where((I(q.x)//8*3+I(q.z)//4*5)%7==0,-.5,0))*(q.nz<.7)
def planken(q): return np.where(I(q.z)%6==0,1,np.where(I(q.z)%6==5,-.4,0))*(q.nz<.7)
# ---- 1 Salterra, Ground
def g_grond():
    """ronde heuvel in de zoutkorst: drie ringen aarde met een korst van zeshoekig zout; bovenin gaat het gat de grond in"""
    W,H=208,168; T=Toneel(W,H); cx=104; yb=160; Yc=104; ringen=((96,46,0,27),(70,34,27,50),(46,22,50,72))
    def aarde(zt,zb,rx,ry):
        def f(q):
            h=zt-zb; top=q.nz>.6; b=BARST[I(q.y*1.0)%24,I(q.x)%32]; li=BLICHT[I(q.y)%24,I(q.x)%32]; e=np.hypot((q.x-cx)/rx,(q.y-Yc)/ry); d=zt-q.z; hoek=I(np.arctan2((q.y-Yc)/ry,(q.x-cx)/rx)*rx/2)
            drup=np.array((4,5,3,4,7,4,3,6,8,5,3,4))[hoek%12]; zout=np.where(top,b|(e>.955),d<drup); laag=(I(d)%9==7)|(I(d+hoek//5%3)%13==11)
            return np.where(top,np.where(li&~b,1.2,0)+(zout*.0),np.where(zout,np.where(d>drup-1,1,0),np.where(laag,1,0)+.25+np.where((hoek*7+I(d)*13)%47==0,-1,0))),[AARDE,ZOUTB],zout.astype(int)
        return f
    kuil=cil(cx,Yc,30,13,52,99)
    for i,(rx,ry,z0,z1) in enumerate(ringen):
        f=lambda x,y,z,rx=rx,ry=ry,z0=z0,z1=z1:np.maximum(np.maximum((np.hypot((x-cx)/rx,(y-Yc)/ry)-1)*ry+(z-z0-8)*.10,z-z1),z0-z)
        T.zet(min_(f,kuil) if i==2 else f,aarde(z1,z0,rx,ry),AARDE,z=(z0,z1))
    for x,y,r,h in ((26,116,7,17),(182,116,7,19),(37,124,5,11),(171,125,5,12)): T.zet(punt(x,y,r,h,0,27,.6),None,ZOUTB,x=(x-12,x+12),z=(27,50))
    for x,y,r,h in ((48,112,6,15),(160,112,6,14)): T.zet(punt(x,y,r,h,0,50,.6),None,ZOUTB,x=(x-12,x+12),z=(50,70))
    c=T.teken(); m=np.zeros((H,W),bool)
    yk=Yc-72                                                     # de kuil: donkere bodem, ladder tegen de achterwand
    for y in range(-13,14):
        for x in range(-30,30):
            d=((x+.5)/30)**2+(y/13)**2; e=((x+.5)/28)**2+((y-9)/12)**2
            if d<.93: e<1 and c.p(cx+x,yk+y,ZWART if e<.8 else AARDE[4])
    for x in (cx+4,cx+14): c.r(x,yk-17,x+2,yk+4,HOUT[4]); c.r(x+1,yk-16,x+1,yk+4,HOUT[0])
    for y in range(yk-13,yk+4,5): c.r(cx+7,y,cx+13,y+1,HOUT[4]); c.r(cx+7,y,cx+13,y,HOUT[1])
    c.outline(AARDE[4]); gympoort(c,cx,yb,ZOUTB,OKER,t_berg,18); return c
# ---- 2 Helado Heights, Ice
def ijsstof(q): return np.where((I(q.z+q.x)%19<2)&(q.nz<.6),-1,0)-.1
def g_ijs():
    """steil sneeuwdak van een berghut waar de gletsjer aan alle kanten doorheen is gegroeid"""
    W,H=208,184; T=Toneel(W,H); cx=104; yb=176; y0,y1=114,158
    T.zet(doos(cx-52,cx+52,y0,y1-6,0,34),lambda q:planken(q)+np.where((abs(abs(q.x-cx)-39)<7)&(q.z>14)&(q.z<28)&(q.ny>.6),0,0),HOUT,z=(0,34))
    T.zet(doos(cx-54,cx+54,y0,y1-4,0,9),lambda q:np.where((I(q.x)%11==0)&(q.z<7),1,0),STEEN,z=(0,9))
    T.zet(zadel_y(cx,54,y0,y1-7,30,88),lambda q:np.where(I(q.x)%6==0,1,0)+.4,HOUT,z=(30,88))
    def sneeuw(q):
        voor=q.ny>.6; g=(I(q.y*1.3+q.z*.35)%15==0)&(I(q.x)%11<7); return np.where(voor,np.where(q.z-(92-abs(q.x-cx)*1.06)<-9,2,0),np.where(g,1,0)-np.where(q.nx>.2,.9,0)),[SNEEUW,HOUT],(voor&(q.z-(96-abs(q.x-cx)*1.06)<-9)).astype(int)
    dak=lambda x,y,z:np.maximum(zadel_y(cx,66,y0-6,y1,26,96)(x,y,z),-zadel_y(cx,54,0,300,14,84)(x,y,z)); T.zet(dak,sneeuw,SNEEUW,z=(24,97))
    for x,y,r,h,s in ((42,118,13,88,-12),(166,116,13,94,12),(64,108,10,102,-9),(146,106,9,96,8),(23,134,11,60,-9),(186,135,11,54,8),(38,154,9,40,-5),(171,155,9,44,5),(15,151,7,26,-4),(194,153,7,24,4),(54,163,6,20,-2),(155,164,6,18,2)):
        T.zet(punt(x,y,r,h,s),ijsstof,IJS,x=(x-r-14,x+r+14),z=(0,h))
    c=T.teken()
    for x in (cx-46,cx+34): venster(c,x,yb-44,10,12,BLW,False,True)
    for i,x in enumerate(range(cx-64,cx+64,5)):                  # ijspegels
        if abs(x-cx)>22: y=round(y1-96+abs(x-cx)*1.06)+9; n=(6,10,5,8)[i%4]; c.r(x,y,x+1,y+n-2,IJS[0]); c.p(x,y+n-1,IJS[1]); c.p(x+1,y+n-2,IJS[2])
    c.outline(IJS[4]); gympoort(c,cx,yb,IJS,BLW,t_sneeuw,18,SNEEUW); return c
# ---- 3 San Picante, Fire
def g_vuur():
    """lemen hal met stookovens op het dak, zoals het dorp zelf van leem is; de ovens branden"""
    W,H=176,184; T=Toneel(W,H,190); cx=88; yb=176; y0,y1=108,164
    def leem(q):
        voor=q.ny>.7; X=I(q.x); r=np.zeros(len(X),int); d=np.where((I(q.z)%16==5)&((X//7+I(q.z)//16)%4<2)&(q.nz<.6),.7,0)
        for wx in (22,154): 
            k=voor&(abs(q.x-wx)<7)&(q.z>11)&(q.z<28-(abs(q.x-wx)>4)); d=np.where(k,np.where((abs(q.x-wx)>6)|(q.z>27)|(q.z<12)|(abs(q.x-wx)<.9),3,np.where(q.z<18,-.4,.6)),d); r[k]=1
        return d,[ADO,GLOED],r
    hal=min_(doos(10,166,y0,y1,0,38),doos(15,161,y0+5,y1-6,32,60)); T.zet(hal,leem,ADO,z=(0,38)); T.zet(doos(6,170,y0-2,y1+4,0,5),None,ADO,z=(0,5))
    for x in list(range(36,64,9))+list(range(114,142,9)): T.zet(cil(x,y1+2,2.6,3,26,30),None,HOUT,x=(x-4,x+4),z=(24,31))
    def oven(X,Y,R,z0,h,nek):
        r=lambda z:R*(nek+(1-nek)*np.clip(1-((z-z0)/h-.12)/.72,0,1)**1.25)+np.where(z>z0+h-5,2.2,0)
        gat=draai(X,Y,lambda z:R*nek-2.5+0*z,z0+h-9,z0+h+9); vuur_=lambda q:(np.where(np.hypot(q.x-X,(q.y-Y-2)*1.8)<R*nek*.5,.2,1.3),[GLOED],np.zeros(len(q.x),int))
        def stof(q):
            u=np.arctan2(q.x-X,np.maximum(.1,(q.y-Y)/.55)); s=I(q.z-z0)//7; d=np.where((I(q.z-z0)%7==0)|(I(u*R*.9+s%2*5+60)%10==0),.8,0)*(q.z<z0+h-6); k=np.zeros(len(u),int)
            for a in (-.62,.62) if R>20 else (0,):
                g=(abs(u-a)*R*.8<4.2)&(q.z>z0+h*.24)&(q.z<z0+h*.24+13-(abs(u-a)*R*.8>2.6)*1.6); b=(abs(u-a)*R*.8<5.6)&(q.z>z0+h*.24-1.5)&(q.z<z0+h*.24+14.5)&~g; d=np.where(g,np.where(q.z<z0+h*.24+6,.0,1.0)-.9*(q.nx>.2),np.where(b,3,d)); k[g]=1
            return d,[ADO,GLOED],k
        T.zet(min_(draai(X,Y,r,z0,z0+h),gat),stof,ADO,x=(X-R-3,X+R+3),z=(z0,z0+h)); T.zet(draai(X,Y,lambda z:R*nek-1.5+0*z,z0+h-12,z0+h-4),vuur_,GLOED,x=(X-R,X+R),z=(z0+h-12,z0+h-4),schaduw=False)
    oven(cx,136,40,32,92,.36); oven(33,141,20,32,56,.42); oven(143,141,20,32,56,.42)
    c=T.teken(); c.outline(ADO[4]); gympoort(c,cx,yb,ADO,GLOED,t_vlam,16,TEJA); return c
# ---- 4 Las Ruincas, Dragon
def g_draak():
    """stenen hal op een gestapelde voet; het dak is de rug van een draak: schubben, gouden stekels over de nok; koppen naast de trap"""
    from terras import IN,INCATEX
    W,H=208,200; T=Toneel(W,H,170); m=104; yv=192; P=24; yb=yv-P-10; y0,y1=108,158
    def inca(q): v=np.where(abs(q.nx)>.7,q.y,q.x); t=INCATEX[(-I(q.z))%32,I(v)%32]; return np.where(q.nz>.7,np.where((I(q.x)%16==0)|(I(q.y)%12==0),.8,0),(t-1)*.8)
    T.zet(doos(6,202,96,yv-14,0,P),inca,IN,z=(0,P)); T.zet(doos(4,204,94,yv-12,P-4,P),lambda q:np.where(q.nz>.7,np.where((I(q.x)%16==0)|(I(q.y)%12==0),.8,0),0),IN,z=(P-4,P))
    T.zet(doos(34,174,y0,y1,P,P+38),inca,IN,z=(P,P+38))
    def schub(q):
        a=I(q.z*1.0-P-36+200); rij=a//7; j=6-a%7; i=(q.x+rij%2*5)%10-5; r_=j-(5.4-(i**2)*.2); t=np.where(abs(r_)<.62,1.5,np.where(r_>.6,.7,np.where((j<3)&(abs(i)<2.2),-.8,0))); u=q.nz<.2; return np.where(u,1,t)
    dak=schilddak(24,184,y0-12,y1+12,P+34,P+80,30); T.zet(dak,schub,TURK,z=(P+34,P+80)); T.zet(doos(23,185,y0-13,y1+13,P+32,P+36),lambda q:0*q.x+.3,GOUD,z=(P+32,P+36))
    ym=(y0+y1)/2; T.zet(lambda x,y,z:np.maximum(np.hypot(y-ym,z-P-78)-4.5,abs(x-m)-52),None,GOUD,x=(50,158),z=(P+70,P+86))
    for x in range(m-49,m+50,14): h=20-abs(x-m)//7; T.zet(punt(x,ym,6.5,h,-2,P+80,.6,2.6),None,GOUD,x=(x-10,x+10),z=(P+80,P+80+h))
    for x0,x1 in ((6,44),(164,202)):                             # torens met een plat dak dat je van boven ziet
        t=min_(doos(x0,x1,y1-22,y1+16,P-24,P+58),doos(x0+5,x1-5,y1-17,y1+10,P+51,P+90)); T.zet(t,inca,IN,x=(x0-1,x1+1),z=(0,P+58)); T.zet(doos(x0-2,x1+2,y1-24,y1+18,P+44,P+48),None,IN,x=(x0-3,x1+3),z=(P+44,P+48))
    c=T.teken()
    for x0 in (17,175):                                          # banieren op de torens
        y=y1+16-P-38; c.r(x0-1,y-1,x0+16,y+33,ROOD[4]); c.r(x0,y,x0+15,y+31,ROOD[2]); c.r(x0,y,x0+2,y+31,ROOD[1]); weave(c,x0,y+1,16); weave(c,x0,y+24,16)
        for i in range(x0,x0+16,3): c.r(i,y+32,i,y+35,GEEL)
        for j,x in ((9,8),(11,6),(13,8),(15,10),(17,9),(19,7)): c.r(x0+x-2,y+j,x0+x+1,y+j+1,GEEL)
    from terras import trapdeur
    for x in (56,136): trapdeur(c,x,y1-P-4,16,4,5,BLW,vol=False)
    c.outline(IN[4]); gympoort(c,m,yb,IN,NACHT,t_draak,20,TURK,zuil=False,h=62); n=5; y2=yb+1
    for q in range(n): y=y2+q*7; a,b=m-18-q,m+17+q; c.r(a-1,y-1,b+1,y+7,IN[4]); c.r(a,y,b,y+3,IN[0]); c.r(a,y+4,b,y+6,IN[2])
    o=yb-103
    for s in (-1,1):                                             # drakenlijf als leuning, kop onderaan
        X=lambda i:(m-1-i if s<0 else m+i)
        for y in range(94,126):
            for i in range(22,31): t=(y+(i//3)*2)%6; c.p(X(i),y+o,TURK[4] if i in(22,30) or y==94 else TURK[3 if t==5 else 2 if t>2 else 1])
        for y in range(118,137):
            k=(5,7,8,9,9,9,9,9,8,8,8,7,7,7,7,6,6,5,4)[y-118]
            for i in range(-k,k+1): e=abs(i)==k or y in(118,136); q=TURK[4] if e else TURK[1 if (i*s)<-1 else 0 if abs(i)<3 and y<130 else 2]; c.p(X(26)+i,y+o,q)
        for i in (-5,4): c.r(X(26)+i,125+o,X(26)+i+1,128+o,GOUD[1]); c.p(X(26)+i+(i>0),127+o,ZWART); c.r(X(26)+i-(i<0),123+o,X(26)+i+1+(i>0),123+o,TURK[4])
        for i in (-3,3): c.r(X(26)+i,131+o,X(26)+i,132+o,TURK[4])
        c.r(X(26)-5,134+o,X(26)+5,134+o,TURK[4]); c.p(X(26)-4,135+o,WIT); c.p(X(26)+4,135+o,WIT)
        for i,z in ((-7,-1),(7,1)): lijntje(c,X(26)+i,119+o,X(26)+i+z*3,112+o,GOUD[4],2); lijntje(c,X(26)+i,118+o,X(26)+i+z*2,113+o,GOUD[1])
        kogel(c,X(26),104+o,6)
    return c
# ---- 5 Havenstad, Poison
def g_gif():
    """oude stokerij aan de haven: baksteen, golfplaat in gelapte kleuren en open vaten vol paars spul dat overloopt"""
    W,H=208,184; T=Toneel(W,H); cx=104; yb=176; y0,y1=100,158; kl=(MAGR,TURK,OKER,BLW,ROZE,TURK,MAGR,OKER)
    def muur(q):
        d=baksteen()(q); k=np.zeros(len(q.x),int); v=q.ny>.6
        for wx in (62,146): w=v&(abs(q.x-wx)<9)&(q.z>16)&(q.z<30); r=v&(abs(q.x-wx)<11)&(q.z>14)&(q.z<32)&~w; d=np.where(w,np.where((abs(q.x-wx)<1)|(abs(q.z-23)<.8),3,np.where(q.z+q.x-wx<20,-1,0)),np.where(r,3,d)); k[w]=1
        return d,[BAKST,PAARS],k
    T.zet(doos(38,170,y0,y1,0,42),muur,BAKST,z=(0,42))
    def golf(q):
        X=I(q.x); a=(q.y>(y0+y1)/2).astype(int); p=(X-28)//16; rij=I(abs(q.y-(y0+y1)/2))//17; w=(p*3+a*2+rij*5)%8; g=np.array((.6,1.0,1.5,2.0))[X%4]; naad=I(abs(q.y-(y0+y1)/2))%17==16; rand=(q.z<41); return np.where(naad,2.4,g)-np.where(abs(q.nx)>.3,1,0),list(kl),w
    T.zet(schilddak(30,178,y0-10,y1+10,38,76,6),golf,MAGR,z=(38,76)); T.zet(doos(29,179,y0-11,y1+11,36,39),None,IJZER,z=(36,39)); ym=(y0+y1)/2; T.zet(lambda x,y,z:np.maximum(np.hypot(y-ym,z-75)-3,abs(x-cx)-70),lambda q:np.where(I(q.x)%16==0,1,0),IJZER,z=(70,80))
    for x,y,h in ((62,ym-6,112),(146,ym-4,100)):                 # schoorstenen
        T.zet(cil(x,y,9,5.5,55,h),lambda q:np.where(I(q.z)%5==0,.8,0),BAKST,x=(x-12,x+12),z=(55,h)); T.zet(min_(cil(x,y,11,6.8,h-4,h+3),cil(x,y,7,4,h-2,h+9)),None,IJZER,x=(x-12,x+12),z=(h-5,h+4)); T.zet(cil(x,y,7.5,4.4,h-9,h-1),lambda q:0*q.x+.9,PAARS,x=(x-12,x+12),z=(h-9,h))
    def vat(X,Y,r,h,R):
        def ijz(q):
            u=I(np.arctan2(q.x-X,(q.y-Y)*2)*r*.9+90); d=np.array((9,16,7,24,11,6,19,8))[u//5%8]*(u//5%3!=1); drup=(h-q.z<d)&(q.nz<.6)&(u%5!=0); band=I(q.z)%17; b=(band<4)&~drup
            return np.where(drup,np.where(u%5==4,.9,np.where(h-q.z>d-2,.8,-.3)),np.where(b&((band==0)),1,0)),[R,IJZER,PAARS],np.where(drup,2,np.where(b|(q.nz>.6),1,0))
        T.zet(min_(cil(X,Y,r,r*.5,0,h),cil(X,Y,r-3.5,r*.5-2,h-6,h+9)),ijz,IJZER,x=(X-r-1,X+r+1),z=(0,h))
        bel=((-.4,.1,.22),(.35,.25,.17),(.1,-.35,.14),(-.12,.5,.11),(.62,-.1,.1),(-.65,-.2,.1)); vl=[cil(X,Y,r-3,r*.5-1.8,h-9,h-3)]; T.zet(vl[0],lambda q:0*q.x+1.3+np.where(np.hypot(q.x-X+4,(q.y-Y)*2+3)%9<1.4,-1,0),PAARS,x=(X-r,X+r),z=(h-9,h-3))
        for a,b,s in bel: q_=s*r; T.zet(bol(X+a*r,Y+b*r*.5,h-3,q_,q_*.6,q_*.85),lambda q:0*q.x-.3,PAARS,x=(X+a*r-q_-1,X+a*r+q_+1),z=(h-3,h+q_+1),schaduw=False)
    vat(31,146,29,62,PAARS); vat(181,152,25,40,SLIJM); vat(187,112,18,66,TURK)
    pijp=lambda y,z,x0,x1,r=4:(lambda x,yy,zz:np.maximum(np.hypot(yy-y,zz-z)-r,np.maximum(x0-x,x-x1))); T.zet(pijp(162,28,56,84),lambda q:np.where(I(q.x)%14<2,1,0),IJZER,x=(54,86),z=(20,34)); T.zet(pijp(162,28,128,160),lambda q:np.where(I(q.x)%14<2,1,0),IJZER,x=(126,162),z=(24,36))
    c=T.teken(); c.outline(IJZER[4]); gympoort(c,cx,yb,STEEN,PAARS,t_gif,18,MAGR); return c
# ---- 6 Rio de Saudade, Bug
HERA=hx('b8c8ff','8ca4f8','6478d0','485090','20244c')
def g_kever():
    """het hoofd van Heracross als strandhal: de poort is zijn mond, grote ogen ernaast, voelsprieten opzij en de hoorn boven de stad uit"""
    W,H=176,240; T=Toneel(W,H,220); cx=88; yb=232; Yc=186
    T.zet(cil(cx,Yc,74,38,0,9),lambda q:np.where(I(q.z)==4,1.2,0),KALK,z=(0,9)); T.zet(cil(cx,Yc,70,36,8,13),lambda q:np.where(I(np.arctan2(q.x-cx,(q.y-Yc)*2)*70+210)%12<2,1.5,.2)*(q.nz<.6),GLAS,z=(8,13))
    # kop: breed en bol, met een kaaklijn en een platte snuit waar de hoorn uit komt
    def huid(q): d=np.where(abs(q.z-34-((q.x-cx)/74)**2*16)<.9,1.6,0)*(q.ny>.05); return d+.25
    T.zet(lambda x,y,z:np.maximum(bol(cx,Yc,44,75,37,46)(x,y,z),12-z),huid,HERA,z=(12,105))
    for s in (-1,1):                                             # ogen: gele rand, staande ovale pupil met glans
        def oog(q,s=s): i,k=(q.x-cx-s*37),(q.z-66); p=(i/8.4)**2+(k/12.5)**2<1; w=((i+2)/3)**2+((k-6.5)/4)**2<1; return np.where(w,-1,np.where(p,3,.5+(i*i/160+k*k/300>1)*.0)),[GOUD,[ZWART]*5,[WIT]*5],np.where(w,2,np.where(p,1,0))
        T.zet(bol(cx+s*37,Yc+30,64,13.5,9,18.5),oog,GOUD,x=(cx+s*37-15,cx+s*37+15),z=(44,84),schaduw=False)
        f,X,Z=kabel([(cx+s*27,Yc+18,84,3.8),(cx+s*42,Yc+18,102,3.2),(cx+s*50,Yc+18,113,3)],2); T.zet(f,None,HERA,x=X,z=Z); T.zet(bol(cx+s*54,Yc+18,119,10,6.6,9.5),None,HERA,x=(cx+s*54-11,cx+s*54+11),z=(108,130))
    # snuit en hoorn: breed tussen de ogen, naar boven smaller; de vork heeft punten omhoog en omlaag
    def snuit(q): h=q.z; return np.where((abs(h-60)<1)&(abs(q.x-cx)<16)|(abs(abs(q.x-cx)-14-(h-60)*.35)<.9)&(h>60)&(h<72),1.8,0)-.15
    T.zet(bol(cx,Yc+30,64,22,13,15),snuit,HERA,x=(cx-24,cx+24),z=(48,80))
    for P in ([(cx,Yc+30,72,17),(cx,Yc+26,90,11.5),(cx,Yc+20,116,7.6),(cx,Yc+17,143,7.4)],)+tuple([(cx,Yc+17,142,8.5),(cx+s*13,Yc+16,150,9.5),(cx+s*24,Yc+14,164,7),(cx+s*32,Yc+12,182,3.4)] for s in (-1,1))+tuple([(cx+s*10,Yc+17,147,8),(cx+s*25,Yc+18,142,6.5),(cx+s*33,Yc+20,129,2.6)] for s in (-1,1)):
        f,X,Z=kabel(P,4); T.zet(f,None,HERA,x=X,z=Z)
    c=T.teken(); c.outline(HERA[4]); gympoort(c,cx,yb,KALK,BLAD,t_rups,14,HERA,h=62); return c
def kogel_(c,cx,cy,r,R):
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            d=math.hypot(x,y)
            if d<=r+.3: c.p(cx+x,cy+y,R[4] if d>r-.8 else R[0] if x+y<-r*.6 else R[1] if x+y<r*.5 else R[2])
# ---- 7 Switi Moksi City, Grass
def g_blad():
    """wit houten huis op een bakstenen voet, zoals de oude stad, met een reuzenboom die door het dak is gegroeid"""
    W,H=176,192; T=Toneel(W,H,180); cx=88; yb=184; y0,y1=112,168
    def muur(q):
        v=q.ny>.6; d=np.where(I(q.z)%6==0,1,np.where(I(q.z)%6==5,-.3,0))-.3; k=np.zeros(len(q.x),int); st=(q.z>11)&(((abs(abs(q.x-cx)-72)<3)|(abs(abs(q.x-cx)-36)<2.5))&v); d=np.where(st,-.6,d)
        for wx in (35,141): w=v&(abs(q.x-wx)<8)&(q.z>15)&(q.z<34); r=v&(abs(q.x-wx)<10)&(q.z>13)&(q.z<36)&~w; lk=v&(abs(abs(q.x-wx)-12.5)<3.2)&(q.z>13)&(q.z<36); d=np.where(w,np.where((abs(q.x-wx)<1)|(abs(q.z-25)<.8),3,np.where(q.z+q.x-wx<24,-1,.2)),np.where(lk,np.where(I(q.z)%3==0,1,.2),np.where(r,3,d))); k[w]=1; k[lk]=2
        return d,[KALK,GLAS,BLAD],k
    T.zet(doos(13,163,y0,y1,0,42),muur,KALK,z=(0,42)); T.zet(doos(11,165,y0,y1+2,0,11),baksteen(),BAKST,z=(0,11))
    def pan(q): zij=abs(q.nx)>.4; u=I(np.where(zij,q.y,q.x))%8; rij=I(q.z)%6; return np.where(q.nz<.2,1,np.array((1.2,.4,0,-.4,-.4,0,.2,.6))[u]+np.where(rij==0,1,0))
    T.zet(schilddak(4,172,y0-10,y1+10,38,78,34),pan,HOUT,z=(38,78)); T.zet(doos(3,173,y0-11,y1+11,36,39),None,HOUT,z=(36,39)); ym=(y0+y1)/2
    T.zet(draai(cx,ym,lambda z:15+9*np.clip((78-z)/18,0,1.4)**1.5,50,122,.6),lambda q:np.where((I(np.arctan2(q.x-cx,q.y-ym)*9)+I(q.z)//9)%4==0,1,0),HOUT,x=(40,136),z=(50,122))
    for s in (-1,1):                                             # wortels: over de rand van het dak en slingerend langs de muur de grond in
        for P in ([(8,ym+6,84,7),(26,ym+16,72,6),(40,y1+2,52,5),(58,y1+12,41,4.6),(52,y1+14,26,4.4),(60,y1+13,12,4.6),(72,y1+12,3,3)],[(6,ym+8,82,6),(16,ym+20,64,5),(30,y1+9,46,4),(27,y1+13,32,3.6),(36,y1+12,16,3.6),(30,y1+12,3,3)],[(58,y1+12,41,3.6),(76,y1+13,36,3.2),(81,y1+13,20,2.8),(76,y1+13,6,2.4)]):
            f,X,Z=kabel([(cx+s*a,b,z,q) for a,b,z,q in P],4); T.zet(f,lambda q:np.where((I(q.z)*2+I(q.x))%11==0,.8,0),HOUT,x=X,z=Z)
    c=T.teken(); c.outline(HOUT[4]); r=random.Random(4); b=C(W,H); ky,kx,by=52,76,44; pl=[]
    for y in range(max(0,ky),min(H,ky+by+26)):                   # schaduw van de kruin op het dak
        for x in range(8,168):
            if ((x-cx-6)/70)**2+((y-ky-26)/34)**2<1: c.shade(x,y,x,y,[HOUT])
    for rij,yy in enumerate(range(ky-by+8,ky+by-2,9)):
        for x in range(2,176,14):
            X=x+rij%2*7; i,j=(X-cx)/kx,(yy-ky)/by; n=i*i+j*j
            if n<=.86: z=math.sqrt(1-n); l=-.45*i-.55*j+.62*z; pl.append((yy+r.randrange(-1,2),X+r.randrange(-2,3),r.choice((10,11,12)),l))
    for Y,X,q,l in sorted(pl): B=BLAD; clump(b,X,Y,q,B if l>.42 else [B[1],B[2],B[3],B[3],B[4]] if l>.02 else [B[2],B[3],B[3],B[4],B[4]],r)
    b.outline(BLAD[4]); c.at(b,0,0)
    for i in range(40):                                          # bloesem
        x,yy=r.randrange(12,164),r.randrange(8,84)
        if b.a[yy-2:yy+3,x-2:x+3,3].all(): R=(ROZE,GOUD)[i%2]; c.r(x-1,yy,x+1,yy,R[1]); c.r(x,yy-1,x,yy+1,R[1]); c.p(x-1,yy-1,R[0]); c.p(x+1,yy+1,R[3])
    gympoort(c,cx,yb,KALK,BLAD,t_blad,16,BLAD); return c
# ---- 8 Astrazonas, Cosmic
def g_ster():
    """sterrenwacht op een ronde houten voet in de jungle: een nachtblauwe planeet met een gouden ring en een kijker in de spleet"""
    W,H=208,216; T=Toneel(W,H,200); cx=104; yb=208; Yc=162; R=60; Z=78
    def paal(q):
        u=np.arctan2(q.x-cx,(q.y-Yc)*2)*72+300; a=u%9; d=np.where(a<1.3,2.2,np.where(a<4,-.5,np.where(a>7,.8,.1))); tw=(abs(q.z-16)<2.5)|(abs(q.z-38)<2.5); return np.where(q.nz>.6,np.where(I(q.x)%7==0,1,0),np.where(tw,np.where((I(u)+I(q.z))%4==0,1,-.2),d)),[HOUT,RIET],(tw&(q.nz<.6)).astype(int)
    T.zet(cil(cx,Yc,76,36,0,46),paal,HOUT,z=(0,46)); T.zet(cil(cx,Yc,80,38,0,5),lambda q:np.where(I(q.x)%9==0,1,0),STEEN,z=(0,5))
    bal=bol(cx,Yc-2,Z,R,R*.55,R*.84); T.zet(bal,lambda q:np.where(((q.x-cx+26)**2+(q.z-Z-26)**2<70)|((q.x-cx-12)**2+(q.z-Z+2)**2<40),-1,.55),NACHT,z=(20,140)); T.zet(lambda x,y,z:np.maximum(bol(cx,Yc-2,Z,R+4,(R+4)*.55,(R+4)*.84)(x,y,z),np.maximum(abs(x-cx-24)-11,Z+4-z)),lambda q:np.where(abs(q.x-cx-24)<8,4,.4)*1.0,GOUD,x=(cx,cx+40),z=(Z,140))
    ring=lambda x,y,z:np.maximum(abs(z-60-(x-cx)*.05)-2.2,abs(np.hypot((x-cx)/87,(y-Yc+2)/42)-1)*42-6.5); T.zet(ring,lambda q:np.where(abs(np.hypot((q.x-cx)/87,(q.y-Yc+2)/42)-1)*42<1.0,1.6,0)*(q.nz>.5)+.2,GOUD,z=(50,70))
    P,Q=np.array([cx+16,Yc-2,Z+18.]),np.array([cx+38,Yc+8,Z+72.]); D=(Q-P)/np.linalg.norm(Q-P); lang=np.linalg.norm(Q-P)
    def buis(r,a,b): 
        def f(x,y,z): i,j,k=x-P[0],y-P[1],z-P[2]; t=i*D[0]+j*D[1]+k*D[2]; return np.maximum(np.sqrt(np.maximum(0,i*i+j*j*1.6+k*k-t*t))-r,np.maximum(a-t,t-b))
        return f
    T.zet(buis(8,0,lang),None,STEEN,x=(cx,cx+60),z=(90,175)); T.zet(buis(10,lang-7,lang+3),None,GOUD,x=(cx,cx+70),z=(120,178)); T.zet(buis(10,lang*.45,lang*.45+6),None,GOUD,x=(cx,cx+60),z=(90,170)); T.zet(buis(7,lang,lang+3.6),lambda q:np.where(q.x-q.z*.4<cx-26,-1,0),GLAS,x=(cx,cx+70),z=(120,180))
    c=T.teken(); bx,by=cx,Yc-2-Z
    S1=[(-46,2),(-32,-14),(-12,-8),(-40,24),(-18,20)]; S2=[(36,-6),(48,12),(38,28),(54,20)]
    for S,k in ((S1,0),(S2,1)):
        for a,b in zip(S,S[1:]): lijntje(c,bx+a[0],by+a[1],bx+b[0],by+b[1],NACHT[k])
        for a,b in S: c.r(bx+a-1,by+b,bx+a+1,by+b,WIT); c.r(bx+a,by+b-1,bx+a,by+b+1,WIT)
    for a,b in ((-50,-16),(-16,-38),(-2,6),(-26,-30),(4,-40),(24,34),(-4,-26),(46,-18)): c.r(bx+a,by+b,bx+a+1,by+b,GOUD[1])
    r=random.Random(2)
    for x0 in (36,44,164,171,52,156):                            # lianen
        y0_=c.a[:,x0,3].nonzero()[0].max()-44
        for j in range(r.randrange(14,30)): c.p(x0+(j//4)%2,y0_+j,BLAD[2]); j%4==1 and (c.p(x0+1,y0_+j,BLAD[1]),c.p(x0-1,y0_+j,BLAD[1]))
    c.outline(NACHT[4]); gympoort(c,cx,yb,STEEN,NACHT,t_ster,14,NACHT,h=62); return c
# ---- huizen in de stijl van de gym: zelfde stoffen, dus gedeelde kleuren en deels gedeelde tegels
def wijkhuis(stijl,L=TURK,spiegel=False):
    from huizen import deur
    W,H=80,104; T=Toneel(W,H,90); cx=40; yb=100; y0,y1=64,96
    if stijl=='gif':
        T.zet(doos(7,73,y0,y1,0,30),baksteen(),BAKST,z=(0,30)); ym=(y0+y1)/2; P=L
        T.zet(schilddak(3,77,y0-6,y1+6,28,50,4),lambda q:np.array((.6,1.0,1.5,2.0))[I(q.x)%4]+np.where(I(abs(q.y-ym))%11==10,1,0)-np.where(abs(q.nx)>.3,1,0),P,z=(28,50)); T.zet(doos(2,78,y0-7,y1+7,26,29),None,IJZER,z=(26,29)); T.zet(cil(20,ym-3,6,4,40,64),lambda q:np.where(I(q.z)%5==0,.8,0),BAKST,x=(12,28),z=(40,64)); T.zet(cil(20,ym-3,7.5,5,62,66),None,IJZER,x=(11,29),z=(61,67))
    if stijl=='blad':
        T.zet(doos(7,73,y0,y1,0,30),lambda q:np.where((q.z>9)&(q.ny>.6)&(abs(abs(q.x-cx)-31)<2),-.6,np.where(I(q.z)%6==0,1,np.where(I(q.z)%6==5,-.3,0))-.3),KALK,z=(0,30)); T.zet(doos(5,75,y0,y1+2,0,8),baksteen(),BAKST,z=(0,8))
        T.zet(schilddak(3,77,y0-6,y1+6,28,52,20),lambda q:np.array((1.2,.4,0,-.4,-.4,0,.2,.6))[I(np.where(abs(q.nx)>.4,q.y,q.x))%8]+np.where(I(q.z)%6==0,1,0),HOUT,z=(28,52)); T.zet(doos(2,78,y0-7,y1+7,26,29),None,HOUT,z=(26,29))
    if stijl=='strand':
        Y=76; T.zet(cil(cx,Y,36,19,0,28),lambda q:np.where(I(q.z)==6,1.2,0),KALK,z=(0,28)); T.zet(cil(cx,Y,38,21,23,29),None,KALK,z=(23,29)); T.zet(bol(cx,Y-1,28,35,18,27),lambda q:np.where(abs(q.x-cx)<1.2,3,np.where(abs(abs(q.x-cx)-15)<.9,1,0))+.6,L,z=(28,56)); T.zet(bol(cx,Y-1,56,4,3,4),None,KALK,x=(34,46),z=(50,62))
    c=T.teken(); c.outline(dict(gif=IJZER,blad=HOUT,strand=KALK)[stijl][4]); deur(c,cx,yb-3,dict(gif=TURK,blad=BLAD,strand=ROOD)[stijl]); c.r(cx-10,yb-2,cx+9,yb,STEEN[0]); c.r(cx-10,yb+1,cx+9,yb+1,STEEN[4])
    for x in (13,57): venster(c,x,yb-23,10,11,KALK if stijl!='strand' else L,False,stijl!='strand')
    return c
GYMS=dict(g_grond=g_grond,g_ijs=g_ijs,g_vuur=g_vuur,g_draak=g_draak,g_gif=g_gif,g_kever=g_kever,g_blad=g_blad,g_ster=g_ster)
def gym(n):
    """gym voor op een kaart; breedte altijd een oneven aantal cellen, zodat de deur midden op een cel komt"""
    o=GYMS[n]()
    if o.w//16%2==0 : c=C(o.w+16,o.h); c.a[:,8:-8]=o.a; o=c
    a=o.a.copy(); a[...,:3]&=0xF8; a[a[...,3]==0]=0; m=o.w//2     # bij te veel tegels: poort nooit samenvoegen, de rest liever niet
    for y in range(0,o.h,8):
        for x in range(0,o.w,8):
            t=a[y:y+8,x:x+8].tobytes(); (gba.BESCHERM.add(t) if m-32<=x<m+32 and y>=o.h-72 else gba.ZACHT.__setitem__(t,40))
    o.merk='gym'; return o
HUIZEN=dict(w_gif=lambda:wijkhuis('gif',MAGR),w_gif2=lambda:wijkhuis('gif',TURK),w_blad=lambda:wijkhuis('blad'),w_strand=lambda:wijkhuis('strand',HERA),w_strand2=lambda:wijkhuis('strand',TEJA))
GROND=dict(g_grond=hx('f8f8f8')[0],g_ijs=(232,240,248),g_vuur=(248,216,160),g_draak=(200,208,120),g_gif=(216,216,208),g_kever=(248,232,192),g_blad=(168,208,112),g_ster=(120,168,88))
if __name__=='__main__':
    v=Image.new('RGB',(4*216+8,2*248+8),(90,90,100))
    for q,(n,f) in enumerate(GYMS.items()):
        o=f(); x,y=8+q%4*216,8+q//4*248; v.paste(GROND[n],(x,y,x+208,y+240)); im=Image.fromarray(o.a); v.paste(im,(x+(208-o.w)//2,y+240-o.h),im)
    v.resize((v.width*3,v.height*3),0).save(sys.argv[1])
