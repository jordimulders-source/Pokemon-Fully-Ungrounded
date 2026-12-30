"""De zeven dungeons van Sielo (26 dec): elke grot heeft een eigen mechaniek. Uitleg per dungeon: docs/concept/kaarten/dungeons/README.md.
Hier staan ontwerp, tekening én bewijs: de oplosser rekent met de echte botsing uit of alles te halen is en of je nergens vast kunt komen te zitten.
python3 tools/concept/kaarten/dungeons.py <uitmap> [plek ...] = beelden + oplosser (compileren voor de game gaat via spel.py)

Eén kaart bestaat uit een basis en een of meer 'alt'-tekeningen van dezelfde maat. Een lapje (patch) is een rechthoek die uit alt komt zodra zijn bit aan staat;
src/fu_dungeons.c leest dezelfde tabellen (src/data/fu_dungeons.h, geschreven door sielo_wereld.py)."""
import nieuw7
from nieuw7 import *
import landschap
from collections import deque
from markt import bank as bank_
DX=dict(N=(0,-1),Z=(0,1),W=(-1,0),O=(1,0)); OM=dict(N='Z',Z='N',W='O',O='W')
BUITEN.update(kloof=hx('705868','584458','443448','342838','281e2c'),spook=hx('486878','385468','2c4058','203048','182238')); ZWEEFMIST.update(('kloof','spook'))
# ---- biomen
MIJN=hx('d8c0a0','b89878','907058','684e44','443438'); MIJNP=hx('e8d8b8','ccb494','a48a70','7c6454','544440')
LAG=hx('e8b8a0','c89080','a07068','785058','503844'); LAGP=hx('f0d0b8','d8b098','b08878','886464','604850'); LAGW=hx('f8d0c0','f08870','d85858','a83850','702848')
KRG=hx('b8a8d0','9084b0','6c6090','4c4470','302a50'); KRGP=hx('d0c8e8','aca0cc','8478a8','605480','40385c')
SPK=hx('a8a8b8','84849c','646480','484864','303048'); SPKP=hx('c8c4c8','a4a0a8','7c7888','5c586c','403c50'); SPKK=hx('9890a8','746c88','544c68','3c3450','282038')
DUN=lambda G,PP,K,W_,bm,st,ro,n=(4,6): b_(G,PP,K,W_,bm,None,0,st,ro,.5,n=n)
BIO.update(
 mijn=DUN(MIJN,MIJNP,hx('b89070','906850','684840','4c3434','342428'),MEERW,lambda:[kei(LUG_,0,32,32),kei(LUG_,1,32,32)],lambda:[kei(LUG_),kei(LUG_,1)],MIJN) if (LUG_:=hx('c8b0a0','a08878','786458','584844','383034')) else None,
 spiegel=DUN(SN,SPAD,IJS,IJSW,lambda:[ijspegel(1),kristal(IJS)],lambda:[kei(IJS),kei(IJS,1)],IJS,(4,8)),
 geiser=DUN(LAG,LAGP,VULK,LAGW,lambda:[kei(VULK,0,32,32),kei(VULK,1,32,32)],lambda:[kei(VULK),kei(VULK,1)],VULK),
 sterren=DUN(KRG,KRGP,hx('a090c8','786aa0','564a7c','3c3058','241c3c'),NEON,lambda:[kristal(PAB),kei(KRG,0,32,32)],lambda:[kei(KRG),kristal(NEON,16),kei(KRG,1)],KRG),
 spookg=DUN(SPK,SPKP,SPKK,MWAT,lambda:[kei(SPK,0,32,32),kei(SPK,1,32,32)],lambda:[kei(SPK),kei(ROEST,1),kei(SPK,1)],SPK),
 gletsjer2=DUN(SN,SPAD,IJS,IJSW,lambda:[ijspegel(1),kristal(hx('f8e8ff','d8b8f8','a080e0','6050b0','302868'))],lambda:[kei(IJS),kei(BROTS,1)],BROTS,(4,8)))
ALLE=['spoortunnel','ijsgrot','lagunegrot','kratergrot','spooktunnel','gletsjergrot','zwammenrijk']
GROT.update(('spoortunnel','ijsgrot','lagunegrot','kratergrot','spooktunnel','gletsjergrot','zwammenrijk'))
# ---- tekenhulp op de afgewerkte grond (na leg)
def rail_cel(g,x,y,a,b):
    """één cel spoor van kant a naar kant b (N/O/Z/W), recht of bocht"""
    X,Y=x*P,y*P
    if OM[a]==b:
        for t in range(16):
            for s in range(-8,8):
                q=t%8; c=None
                if q<5: c=HOUT[4] if s in(-8,7) or q==4 else HOUT[1] if q<2 else HOUT[2]
                for r in (-5,3):
                    if s in(r-1,r+2): c=IJZER[4]
                    if s==r: c=IJZER[0]
                    if s==r+1: c=IJZER[2]
                if c: g.p(*((X+t,Y+8+s) if a in 'WO' else (X+8+s,Y+t)),c)
        return
    cx=X+(16 if 'O' in(a,b) else 0); cy=Y+(16 if 'Z' in(a,b) else 0)
    for j in range(16):
        for i in range(16):
            dx,dy=X+i+.5-cx,Y+j+.5-cy; d=math.hypot(dx,dy)-8; t=math.atan2(abs(dy),abs(dx))/(math.pi/2)*12.6%6.3; c=None
            if abs(d)<8 and t<3.6: c=HOUT[4] if t>2.8 or abs(d)>7 else HOUT[1] if t<1.3 else HOUT[2]
            for r in (-4,4):
                e=d-r
                if abs(e)<2: c=IJZER[4] if abs(e)>1.1 else IJZER[0] if e<0 else IJZER[2]
            if c: g.p(X+i,Y+j,c)
def schraag(g,x,y,h=3):
    """houten poot onder het spoor, verdwijnt in de diepte"""
    X,Y=x*P,(y+1)*P
    for q in range(h*16):
        for i in (3,4,5,11,12,13):
            if q<h*16-14 or (q//2+i)%2: g.p(X+i,Y+q,HOUT[2 if i in(4,12) else 3 if i in(3,11) else 4])
        if q%14 in(5,6,7): [g.p(X+i,Y+q,HOUT[3 if q%14<7 else 4]) for i in range(3,14)]
def hendel(aan):
    c=C(16,16); c.r(3,10,12,14,IJZER[3]); c.r(4,10,11,11,IJZER[1]); s=1 if aan else -1
    for q in range(8): c.p(8+s*q//2-(s<0),10-q,HOUT[1]); c.p(8+s*q//2+1-(s<0),10-q,HOUT[3])
    X=8+s*4-(s<0); R=BLAD if aan else ROOD; c.r(X-1,1,X+2,4,R[1]); c.r(X-1,1,X,2,R[0]); c.outline(IJZER[4]); return c
def kar(leeg_=False):
    """mijnkar van 16x16 op de kaart"""
    c=C(16,16)
    for y in range(2,13): c.r(1+(y>9),y,14-(y>9),y,IJZER[1 if y<5 else 2 if y<9 else 3])
    c.r(3,4,12,6,IJZER[4]); c.r(1,2,14,2,IJZER[0]); [c.p(x,9,IJZER[0]) for x in (3,7,11)]; c.r(3,12,5,14,HOUT[4]); c.r(10,12,12,14,HOUT[4]); c.outline(IJZER[4]); return c
def ster_tegel(aan=False):
    """ingelegde meteoorsteen in de vloer"""
    c=C(16,16)
    for y in range(16):
        for x in range(16):
            dx,dy=x-7.5,y-7.5; d=math.hypot(dx,dy); s=abs(dx)*abs(dy)<4.5 and d<7.4
            if d<7.8: c.p(x,y,KRG[4] if d>6.8 else (NEON[0] if d<2.6 else NEON[1] if d<5 else NEON[2]) if s else KRG[3])
    return c
def lichtlijn(g,x0,y0,x1,y1):
    """brug van licht tussen twee sterren: 1 cel breed"""
    hor=y0==y1
    for y in range(min(y0,y1)*P,max(y0,y1)*P+P):
        for x in range(min(x0,x1)*P,max(x0,x1)*P+P):
            q,t=(y%16,x) if hor else (x%16,y); c=NEON[3] if q in(1,14) else NEON[2] if q in(2,3,12,13) else NEON[0] if q in(7,8) or (t%8<2 and 5<q<10) else NEON[1] if 1<q<14 else None
            if c: g.p(x,y,c)
def planken(g,x0,y0,x1,y1,hor,R=HOUT):
    for y in range(y0*P,(y1+1)*P):
        for x in range(x0*P,(x1+1)*P):
            t,s,S_n=(x,y-y0*P,(y1-y0+1)*P) if hor else (y,x-x0*P,(x1-x0+1)*P); q=t%8
            if s<1 or s>S_n-2: c=R[4]
            elif s<4 or s>S_n-5: c=R[0] if s in(1,S_n-4) else R[2]
            else: c=R[4] if q==7 else R[0] if q==0 else R[1] if q<5 else R[2]
            g.p(x,y,c)
GEEST=hx('e8fff8','a0f0e0','58c8c8','308898','184860')
def geestwagon(g,x0,y0,x1,y1,hor):
    """dak van een wagon die er alleen 's nachts is: om overheen te lopen"""
    X0,Y0,X1,Y1=x0*P,y0*P,(x1+1)*P-1,(y1+1)*P-1
    for y in range(Y0,Y1+1):
        for x in range(X0,X1+1):
            s,t=(y-Y0,x-X0) if hor else (x-X0,y-Y0); n=(Y1-Y0) if hor else (X1-X0); L=(X1-X0) if hor else (Y1-Y0); e=min(s,n-s); v=t%48; f=min(v,47-v)
            if f<2: c=GEEST[3] if 10<s<n-10 else None                         # koppeling
            elif e<1: c=None
            elif e<2 or f<3: c=GEEST[3]
            elif e<4 or f<5: c=GEEST[1]
            else: c=GEEST[0] if e in(7,8) and v%8<5 else GEEST[2 if (v//8)%2 else 1] if e<13 else GEEST[2]
            if c: g.p(x,y,c)
def seinpaal(rood=True):
    c=C(16,32); c.r(7,10,9,30,IJZER[2]); c.r(7,10,7,30,IJZER[0]); c.r(4,29,12,31,IJZER[3]); c.r(3,1,13,13,IJZER[3]); c.r(4,2,12,12,IJZER[4]); R=GEEST if not rood else hx('fff8c0','f8d850','f0a030','a05828','503020')
    for y in range(-4,5):
        for x in range(-4,5):
            if x*x+y*y<=18: c.p(8+x,7+y,R[0 if x+y<-2 else 1 if x*x+y*y<9 else 2])
    c.outline(IJZER[4]); return c
def vent(st):
    """geiser: 'dicht' = deksteen erop, 0 pruttelt, 1 lage straal, 2 hoge straal; 16 breed, 48 hoog"""
    c=C(16,48)
    for y in range(-6,7):
        for x in range(-8,8):
            d=(x+.5)**2/60+y*y/36
            if d<=1: c.p(8+x,40+y,VULK[1] if d>.72 and y<0 else VULK[2] if d>.55 else LAGW[4] if d>.35 else LAGW[2])
    if st=='dicht':
        for y in range(-5,5):
            for x in range(-7,7):
                if (x+.5)**2/49+(y+.5)**2/22<=1: c.p(8+x,39+y,KEI[0 if y<-2 else 1 if y<2 else 3])
        [c.p(x,y,KEI[3]) for x,y in ((5,38),(6,39),(7,39),(9,37),(10,38))]; return c
    h={0:7,1:20,2:38}[st]
    for q in range(h):
        b=(2 if st==0 else 3 if st==1 else 4)+(3*(q>h-7) if st else 0)+(q%5==0)
        for x in range(-b,b): c.p(8+x,40-q,WIT if abs(x)<b-2 and q%4 else LAGW[0] if abs(x)<b-1 else LAGW[1])
    return c
def sluitplaat(g,x,y,R,aan=False):
    X,Y=x*P,y*P; g.r(X+1,Y+2,X+14,Y+14,R[4]); g.r(X+2,Y+3,X+13,Y+(12 if not aan else 13),R[1]); g.r(X+2,Y+3,X+13,Y+4,R[0]); g.r(X+5,Y+6,X+10,Y+9,R[2] if not aan else GEEL); g.r(X+6,Y+7,X+9,Y+8,R[0] if not aan else WIT)
def ijspoort(g,x0,x1,y):
    """dichtgevroren doorgang, twee cellen hoog"""
    X0,X1,Y=x0*P,(x1+1)*P-1,(y-1)*P
    for j in range(32):
        for i in range(X0,X1+1):
            u=(i-X0)%16; h=[0,2,4,7,9,6,3,1,2,5,8,10,8,5,2,0][u]; 
            if j>=12-h: g.p(i,Y+j,IJS[4] if j==12-h or i in(X0,X1) or j==31 else IJS[0 if u in(3,4,11) else 1 if u<8 else 2] if (i+j*2)%23>1 else IJS[3])
def schots():
    """ijsschots 32x32 (op de kaart en als sprite)"""
    c=C(32,32); r=random.Random(4)
    for y in range(32):
        for x in range(32):
            dx,dy=(x-15.5)/15.5,(y-13)/12; e=abs(dx)**3.2+abs(dy)**3.2+.06*math.sin(x*1.1+y*.7)
            if e<=1: c.p(x,y,IJS[0] if e>.72 else SN[1] if (x*3+y*7)%19 else SN[2])
            elif abs(dx)**3.2+abs((y-18)/12)**3.2<=1 and y>13: c.p(x,y,IJS[2 if (x//5)%2 else 3])
    c.outline(IJS[4]); return c
def serac(los=True):
    c=kei(IJS,0,32,32)
    if los:
        for x,y in ((15,8),(16,9),(15,10),(14,11),(15,12),(17,13),(18,14),(17,15),(16,16),(16,17),(13,12),(12,13),(19,15),(20,16),(15,18),(14,19)): c.p(x,y,IJS[4]); c.p(x+1,y,IJS[3])
    return c
def zaaiplek():
    c=C(16,16)
    for y in range(-5,6):
        for x in range(-7,8):
            if x*x/50+y*y/28<=1: c.p(8+x,9+y,ZST[4] if x*x/50+y*y/28>.75 else hx('604068','483050','382440')[(x*2+y*3)%3] if (x+y)%5 else ZST[3])
    [c.p(x,y,GLW[1]) for x,y in ((5,8),(9,7),(8,11),(11,10))]; return c
def plantje():
    c=zaaiplek(); z=zwam(KOR,16,16); al=z.a[...,3]>0; c.a[al]=z.a[al]; return c
def elfenbank(g,x0,y0,x1,y1,hor):
    """brug van grote platte zwammen, twee cellen breed"""
    n=(x1-x0+1) if hor else (y1-y0+1); i=0
    for q in range(0,n,2):
        cx,cy=((x0+q+1)*P,(y0+1)*P) if hor else ((x0+1)*P,(y0+q+1)*P); R=(KOR,GDB,NEON)[i%3]; i+=1
        for y in range(-16,16):
            for x in range(-16,16):
                d=abs((x+.5)/16)**2.6+abs((y+.5)/15)**2.6
                if d<=1: g.p(cx+x,cy+y,R[4] if d>.86 else R[1] if d>.6 or y<-7 else ZST[0] if (x//4+y//4)%5==0 and d<.4 else R[2] if y>8 else R[1 if (x+y)%7 else 0])
def gat_in_spore():
    c=C(16,16); z=zwam(GDB,16,16); return z
def stempel(g,o,x,y):
    g.at(o,x*P,(y+1)*P-o.h)
def laddergat():
    """gat in de vloer met een ladder naar de verdieping eronder"""
    c=C(16,16)
    for y in range(16):
        for x in range(16):
            d=((x-7.5)/7.9)**2+((y-8)/7.2)**2
            if d<1: c.p(x,y,HOUT[3] if d>.86 and y>7 else HOUT[4] if d>.74 or y<6 else ZWART)
    for x in (4,10): c.r(x,2,x+1,13,HOUT[4]); c.r(x,2,x,12,HOUT[0])
    for y in (4,8,12): c.r(5,y,10,y,HOUT[1])
    return c
def ladderop(R=BROTS):
    """ladder tegen een rotsblok, met bovenin het gat naar de verdieping erboven"""
    c=C(32,48)
    for x in range(32):
        t=int(5-4*math.sin((x+1.5)/35*math.pi)+(x*7%5)*.5); o=43-(x in(0,31))*3-(x in(1,30))
        for y in range(t,o): q=(x*3+y*2+int(5*math.sin(y*.45)))%17; c.p(x,y,R[0] if y<t+3 else R[3] if q<2 or x>28 else R[1] if x<20 and q<11 else R[2])
    for y in range(6,19):                                       # het gat, met lichte onderrand
        b=9 if y>9 else 6+(y-6)
        for x in range(16-b,16+b): c.p(x,y,ZWART if y<17 else R[3])
    c.outline(R[4])
    for x in (11,19): c.r(x-1,10,x+2,46,HOUT[4]); c.r(x,10,x+1,45,HOUT[1]); c.r(x,14,x,45,HOUT[0])
    for y in range(14,45,6): c.r(13,y,18,y+2,HOUT[4]); c.r(13,y,18,y+1,HOUT[1])
    for x in (11,19): c.r(x,10,x+1,13,HOUT[3])
    return c
def ijsrichel(w,h=20):
    """richel van ijs die uit de wand steekt: draagt een ijsblok"""
    c=C(w,h)
    for x in range(w):
        o=h-2-(3 if x<4 or x>w-5 else 0)-(x*5%3); 
        for y in range(2+(x<2 or x>w-3),o): c.p(x,y,WIT if y<4 else IJS[0] if y<9 else IJS[2 if (x//5+y//5)%3 else 1] if y<o-3 else IJS[3])
    c.outline(IJS[4]); return c
def valpoort(w=48,h=44):
    """stuk ijswand met een opening waar het water uit komt"""
    c=C(w,h)
    for x in range(w):
        t=int(8-7*math.sin((x+1)/(w+1)*math.pi)+(x*7%5)*.4)
        for y in range(t,h): q=(x*2+y*3+int(5*math.sin(x*.4)))%19; c.p(x,y,WIT if y<t+2 else IJS[0] if y<t+6 else IJS[3] if q<2 else IJS[1] if x<w*.6 and q<12 else IJS[2])
    for y in range(12,h):
        b=min(15,9+(y-12)//2)
        for x in range(w//2-b,w//2+b): c.p(x,y,IJS[4] if y<15 or abs(x+.5-w/2)>b-2 else ZWART)
    c.outline(IJS[4]); return c
# ---- model van een dungeon
class Dungeon:
    def __init__(s,naam,S,uit,**q):
        s.naam,s.S,s.uit=naam,S,uit; s.alt=1; s.pat=[]; s.punt=[]; s.rit=[]; s.items=[]; s.start0=0; s.trap=[]; s.rand=q.get('rand',(2,2)); s.rust=q.get('rust',lambda W,H:np.zeros((H,W),bool)); s.extra=[]; s.__dict__.update(q)
    def bouw(s):
        global MBN; from spel import MBN
        W,H=s.S['m']; vrij=np.zeros((H,W),bool)
        for cs,r in s.uit.values():                             # alleen bij een uitgang loopt de vloer door tot de rand
            x0,y0,x1,y1=cs[0][0]-1,cs[0][1]-1,cs[-1][0]+2,cs[-1][1]+2; vrij|=rechthoek(W,H,x0,H-6,x1,H) if r=='Z' else rechthoek(W,H,x0,0,x1,7) if r=='N' else rechthoek(W,H,W-6,y0,W,y1+1)
        def weg_(W,H): m=np.zeros((H,W),bool); m[:4]=m[-3:]=True; m[:,:3]=m[:,-3:]=True; return m&~vrij
        s.S['weg']=weg_; vr=s.S.get('vrij',lambda W,H:np.zeros((H,W),bool)); s.S['vrij']=lambda W,H:vr(W,H).astype(bool)|sum((rechthoek(W,H,x-1,y-2,x+1,y+1) for ab in s.trap for x,y in ab),np.zeros((H,W),bool)).astype(bool)      # rond elke ladder blijft het vrij
        k=s.k=gebied(s.S,s.naam)
        for x,y in s.items: k.bezet[y,x]=True
        if hasattr(s,'voor'): s.voor(k)
        k.leg(); g,d,el=dicht7(k,s.S,s.naam)
        nat=k.nat.reshape(k.H,P,k.W,P).mean((1,3))>=.3 if s.S.get('buiten')=='rots' else (k.L<0)
        q=(g==MBN['MB_POND_WATER'])|nat&(k.L>=0)&k.dicht if s.S.get('buiten')=='rots' else k.L<0; g[q]=0; d|=q; el[d&(el==1)]=3
        g[s.rust(k.W,k.H)&(g==MBN['MB_CAVE'])]=0
        s.g,s.b=C(k.pw,k.ph),C(k.pw,k.ph); s.g.a[:]=k.g.a; s.b.a[:]=k.b.a; s.ge,s.d,s.el,s.over=g,d,el,k.over.copy()
        for u,(cs,r) in s.uit.items():                          # de rand van de kaart is geen klifwand
            if r=='Z':
                for x in range(cs[0][0]-1,cs[-1][0]+2): d[-4:,x]&=~(k.L[-4:,x]>=0)
        s.basis(s)                                              # tekent vaste onderdelen en zet botsing
        for u,(cs,r) in s.uit.items():
            for x,y in cs: s.ge[y,x]=MBN[PIJL[r]]; s.d[y,x]=False; r=='D' and s.over.__setitem__((y,x),False)
        for (ax,ay),(bx,by) in s.trap:                          # verdiepingen: gat naar beneden (a) en ladder omhoog (b)
            for x,y in ((ax,ay),(bx,by)):
                assert not s.d[y,x] and k.L[y,x]>=0,(s.naam,'ladder staat niet op de vloer',x,y); s.ge[y,x]=MBN['MB_LADDER']; s.over[y,x]=False
            L_=s.S.get("ladders"); stempel(s.g,(L_[0] if L_ else laddergat)(),ax,ay); o=L_[1]() if L_ else ladderop(s.S.get("wandk",BIO[s.S["bio"][0]]["K"])); s.b.at(o,bx*P+8-o.w//2,(by+1)*P-o.h); s.d[by-1,bx]=True; s.over[by-1,bx]=False
            for q in (-1,1): s.d[by-1,bx+q]=True; s.over[by-1,bx+q]=False
            for q in (-1,0,1): s.over[by-2,bx+q]=not s.d[by-2,bx+q]
        s.A=[]
        for i in range(s.alt):
            q=NS(g=C(k.pw,k.ph),b=C(k.pw,k.ph),d=s.d.copy(),ge=s.ge.copy(),el=s.el.copy(),over=s.over.copy()); q.g.a[:]=s.g.a; q.b.a[:]=s.b.a; s.A.append(q)
        s.anders(s); rust=k.p.copy()                            # op het pad en rond alles van de puzzel geen wilde Pokémon
        for ab in s.trap:
            for x,y in ab: rust[y-1:y+2,x-1:x+2]=True
        for _,_,x,y,w,h in s.pat: rust[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True
        for q in [s,*s.A]: q.ge[rust&(q.ge==MBN['MB_CAVE'])]=0
        return s
    def kaarten(s):
        """basis en alt-tekeningen als kaarten voor spel.groep()"""
        import json; o=[]
        for q in [s,*s.A]:
            n=NS(W=s.k.W,H=s.k.H,pw=s.k.pw,g=q.g,b=q.b,over=q.over,geb=(q.ge,q.d,q.el),uit={u:[tuple(map(int,c)) for c in cs] for u,(cs,r) in s.uit.items()},richt={u:r for u,(cs,r) in s.uit.items()},naar={},start=s.begin,items=s.items,deuren=[],gebouwen=[],borden=[],ook=(),bordnaar=[],npc=[],off=(0,0),mens=s.mens,verborgen=getattr(s,'verborgen',[]),randc=s.rand,a0=0,b0=s.k.H,nr7=True); o.append(n)
        return o
    def vrijzet(s,q,x0,y0,x1,y1,dicht=False):
        q.d[y0:y1+1,x0:x1+1]=dicht; q.ge[y0:y1+1,x0:x1+1]=0; q.el[y0:y1+1,x0:x1+1]=3; q.over[y0:y1+1,x0:x1+1]=False; q.b.a[y0*P:(y1+1)*P,x0*P:(x1+1)*P]=0
    def lap(s,bit,x,y,w=1,h=1,alt=0): s.pat.append((bit,alt,x,y,w,h))
    def solide(s,x,y,o=None,over=0):
        """vast voorwerp op de kaart; `over` cellen erboven horen vóór de speler"""
        s.d[y,x]=True
        if o is not None: stempel(s.b,o,x,y); [s.over.__setitem__((y-i,x),not s.d[y-i,x]) for i in range(1,over+1)]
    def botsing(s,m):
        d=s.d.copy(); el=s.el.copy()
        for bit,a,x,y,w,h in s.pat:
            if m>>bit&1: z=(slice(y,y+h),slice(x,x+w)); d[z]=s.A[a].d[z]; el[z]=s.A[a].el[z]
        return d,el
    def toon(s,m=0):
        a=s.g.a.copy(); q=s.b.a[...,3]>0; a[q]=s.b.a[q]
        for bit,i,x,y,w,h in s.pat:
            if m>>bit&1: z=(slice(y*P,(y+h)*P),slice(x*P,(x+w)*P)); A=s.A[i]; c=A.g.a[z].copy(); t=A.b.a[z]; e=t[...,3]>0; c[e]=t[e]; a[z]=c
        return Image.fromarray(a[...,:3])
def vloed(d,el,s,trap=()):
    z=loop(np.zeros_like(el),d,el,s); nieuw=True
    while nieuw:
        nieuw=False
        for a,b in trap:
            for p,q in ((a,b),(b,a)):
                if p in z and q not in z: z=z|loop(np.zeros_like(el),d,el,q); nieuw=True
    return z
def los_op(D,start,doelen,druk=True):
    """alle toestanden langs: (gebied, stand) -> acties. Geeft per doel de kortste reeks, de vereniging van bereikbare cellen, en controleert op doodlopen."""
    cache={}
    def gebied_(c,st):
        m=D.masker(st); 
        if (m,c) not in cache:
            d,el=D.botsing(m); z=frozenset(vloed(d,el,c,D.trap))
            for q in z: cache[m,q]=z
        return cache[m,c]
    n0=(min(gebied_(start,D.start0)),D.start0); van={n0:None}; q=deque([n0]); uit={}; alles=set(); terug={}; afst={n0:0}
    while q:
        n=q.popleft(); z=gebied_(*n); alles|=z
        for nm,c in doelen.items():
            if nm not in uit and c in z: uit[nm]=n
        for naam,c,st in D.acties(z,n[1]):
            w=gebied_(c,st); nn=(min(w),st); terug.setdefault(nn,set()).add(n)
            if nn not in van: van[nn]=(n,naam); afst[nn]=afst[n]+1; q.append(nn)
    def reeks(n):
        o=[]
        while van[n]: n,a=van[n]; o.append(a)
        return o[::-1]
    fout=0
    for nm,c in doelen.items():
        if nm not in uit: print('   NIET TE HALEN:',nm); fout+=1; continue
        r=reeks(uit[nm]); print(f'   {nm}: {len(r)} acties',*r) if druk else None
        goed={n for n in van if c in gebied_(*n)}; st=list(goed)
        while st:
            for p in terug.get(st.pop(),()):
                if p not in goed: goed.add(p); st.append(p)
        if len(goed)<len(van): fout+=1; print(f'   LET OP: {len(van)-len(goed)} van {len(van)} standen kunnen {nm} niet meer halen, bv.',next((n,reeks(n)) for n in van if n not in goed))
    print(f'  {D.naam}: {len(van)} standen, {len(alles)} cellen bereikbaar, fouten {fout}'); D.alles=alles; D.reeksen={nm:reeks(uit[nm]) for nm in uit}; D.eind={nm:uit[nm][1] for nm in uit}; return fout
naast=lambda z,x,y: any((x+a,y+b) in z for a,b in ((0,1),(0,-1),(1,0),(-1,0)))
def keur(D):
    """vanaf elke ingang: niets vastlopen, alle items te halen"""
    f=los_op(D,D.begin,D.doelen); alles=set(D.alles); r=D.reeksen; D.klaar=D.eind
    for u,(cs,ri) in D.uit.items():
        c=(cs[0][0]+DX[OM[ri]][0]*3,cs[0][1]+DX[OM[ri]][1]*3)
        if c not in vloed(*D.botsing(D.masker(D.start0)),D.begin,D.trap): print('  andere ingang:',u); los_op(D,c,{u:cs[0]})
    D.alles=alles; D.reeksen=r; k=[c for c in D.items if c not in alles]; k and print('  ITEMS ONBEREIKBAAR',k)
    for c in D.items:
        if D.d[c[1],c[0]] and c in alles: print('  item staat op puzzelstuk',c)
    return f+len(k)
RI=dict(Z=1,N=2,W=3,O=4)
def rle(pad):
    o=[]
    for r in pad:
        if o and o[-1][0]==r and o[-1][1]<250: o[-1][1]+=1
        else: o.append([r,1])
    return o
def gegevens(D):
    """alles wat src/fu_dungeons.c van deze dungeon moet weten"""
    n=D.naam; far=D.uit.get('oost' if n not in('lagunegrot','kratergrot','zwammenrijk') else 'noord')[0][0]; st=0; op=0; bl=0; x=''; vel=lambda l:'{'+', '.join(str(int(v)) if not isinstance(v,(list,tuple)) else vel(v) for v in l)+'}'
    arr=lambda t,l:f'static const {t}[] =\n{{\n'+''.join('    '+(vel(q) if isinstance(q,(list,tuple)) else str(q))+',\n' for q in l)+'};\n'
    if n=='spoortunnel':
        P_=[(q['x'],q['y'],q['arg']) for q in D.punt]; H=[]; [H.append(q['van']) for q in D.rit if q['van'] not in H]; paden={}; R=[]; op=D.klaar['oost']|1<<5      # het puin ligt opzij
        for q in D.rit: t=tuple((RI[a],b) for a,b in rle(q['pad'])); paden.setdefault(t,len(paden)); R.append((H.index(q['van']),q['waarde'],q['naar'],paden[t]))
        for t,i in paden.items(): x+=f'static const u8 sSpoorPad{i}[] = {{{", ".join(f"{a}, {b}" for a,b in t)}, 0}};\n'
        x+=arr('u8 sHaltes',[]).replace('sHaltes[]','sHaltes[][2]').replace('{\n}','{\n'+''.join(f'    {vel(h)},\n' for h in H)+'}')
        x+='static const struct FuSpoorRit sSpoorRitten[][8] =\n{\n'+''.join('    {'+', '.join(f'{{{z}, sSpoorPad{p}}}' for h,m,z,p in R if h==i)+'},\n' for i in range(len(H)))+'};\n'
    if n=='ijsgrot': P_=[]; bl=7; op=0; x=arr('struct FuKamer sKamers',[(q['x'],q['y'],q['b'],q['h'],*(q['pj'] or (255,0)),*q['pt']) for q in D.KM])
    if n=='lagunegrot':
        P_=[(v['x'],v['y'],i) for i,v in enumerate(D.V)]; op=D.klaar['noord']; x=arr('struct FuVent sVents',[(RI[v['r']],v['a'],v['b']) for v in D.V])+arr('struct FuTocht sTochtgaten',[(a,b,RI[r],q) for a,b,r,q in D.TERUG])
    if n=='kratergrot':
        inp=lambda r:sum(q<<5*i for i,q in enumerate([*r,31,31,31,31][:4])); P_=[(*c,i) for i,c in enumerate(D.STER)]; st=op=inp([]); bl=3<<27; x=f'#define STERREN_KLAAR 0x{sum(1<<i for i in D.kort):X}\n'
        x+=arr('struct FuLijn sLijnen',D.LIJN)+arr('u32 sSterrenbeelden',[sum(1<<i for i in p['fig']) for p in D.POORT]); assert len(D.LIJN)<=28
    if n=='spooktunnel': P_=[(*c,0) for c in D.SEIN.values()]; op=D.klaar['oost']
    if n=='gletsjergrot':
        P_=[(q['x']+a,q['y']-b,i) for i,q in enumerate(D.KALF) for a in (0,1) for b in (0,1)]+[(*c,128) for c in D.SLUIS]; op=D.klaar['oost']; rv=D.rivier
        x=arr('struct FuKalf sKalven',[(q['i'],q['groot'],rv.index(q['p'])) for q in D.KALF])+arr('u16 sLigplaatsen',[rv.index(D.PL[i]) for i in range(6)])+f'#define NAUWTES {D.NAUW}\n'+arr('u8 sRivier',[]).replace('sRivier[]','sRivier[][2]').replace('{\n}','{\n    '+', '.join(vel(c) for c in rv)+'\n}')
    if n=='zwammenrijk': P_=[(*c,i) for i,c in enumerate(D.PLANT)]+[(*c,128+i) for i,c in enumerate(D.SPOOR)]; bl=3<<16; op=D.klaar['noord']&0xffff|3<<16
    if n in('gletsjergrot','zwammenrijk','kratergrot'):                              # opgelost = je loopt er in één keer doorheen
        d,el=D.botsing(op if n!='kratergrot' else sum(1<<i for i in D.kort)|3<<28); assert tuple(far) in vloed(d,el,D.begin,D.trap),(n,'opgeloste stand sluit niet aan')
    return dict(trap=D.trap,patches=[(b,a,X,Y,w,h) for b,a,X,Y,w,h in D.pat],punten=[tuple(map(int,q)) for q in P_],begin=D.begin,ver=far,start=st,opgelost=int(op),blijft=bl,tabellen=x,nalt=D.alt,
        # alleen voor tools/grounded/maptools/dungeontest.py: de oplossing, zodat de emulator hem kan nadoen
        reeksen=D.reeksen,doelen=D.doelen,stap=[tuple(q['van']) for q in D.rit] if n=='spoortunnel' else [q[:2] for q in P_+D.TERUG] if n=='lagunegrot' else [],
        namen=D.SEIN if n=='spooktunnel' else D.NM if n=='zwammenrijk' else {},kamers=[dict(x=q['x'],y=q['y'],h=q['h'],start=q['start'],pad=q['z'][2]) for q in D.KM] if n=='ijsgrot' else [])
def zetten(p,r):                                                # reeks (richting,aantal) aflopen
    x,y=p
    for d,n in r: x+=DX[d][0]*n; y+=DX[d][1]*n
    return x,y
# ======================================================================= 1. Spoortunnel: rijden met de mijnkar, wissels bepalen waarheen
def spoortunnel():
    spoor={}
    def leg(*pts):
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            r='O' if x1>x0 else 'W' if x1<x0 else 'Z' if y1>y0 else 'N'
            while (x0,y0)!=(x1,y1): n=(x0+DX[r][0],y0+DX[r][1]); spoor.setdefault((x0,y0),set()).add(r); spoor.setdefault(n,set()).add(OM[r]); x0,y0=n
    # links de groeve rond de Put, rechts de oude mijn eronder; samen één kaart. Spoor en wissels: dezelfde puzzel als de eerste versie
    leg((18,38),(48,38)); leg((27,38),(27,14),(17,14)); leg((27,26),(16,26)); leg((36,38),(36,10),(47,10)); leg((36,23),(47,23)); leg((75,12),(88,12)); leg((82,12),(82,25))
    # wissel: cel -> (bit, stam, kant bij 0, kant bij 1)
    wis={(27,38):(0,'W','N','O'),(36,38):(1,'W','N','O'),(27,26):(2,'Z','N','W'),(82,12):(2,'W','Z','O'),(36,23):(2,'Z','O','N')}
    halte=dict(A=((18,38),'W'),B=((48,38),'O'),C=((17,14),'W'),D=((47,10),'O'),E=((16,26),'W'),F=((75,12),'W'),G=((88,12),'O'),H=((82,25),'Z'),K=((47,23),'O'))      # laatste railcel, kant van het perron
    ends={c:(n,r) for n,(c,r) in halte.items()}
    lev=[(12,36,0),(52,35,1),(52,8,1),(9,24,2),(85,28,2)]; PUIN=(39,45,2,6)                  # puin: x, y, breedte, hoogte; weg zodra je er één keer door bent (bit 5)
    W_,H_=98,58; V=lambda x,y,a,b,s=1: vlek(W_,H_,x,y,a,b,s,.16); G_=lambda b,*p: weg(W_,H_,p,b=b)
    PUTK=hx('141028','141028','141028','141028','141028')[0]
    ZOUT=V(80,44,12.5,7,3)
    vloer=V(9.5,39,8,5.6)|G_(5,(6,40),(6,57))|V(24,49,8,3.4,2)|G_(5,(8,49),(24,49),(40,48),(56,49))|V(56,39,8,5.6,3)|G_(5,(54,40),(54,57))                       # ingang, schaftlokaal, overkant
    vloer|=V(9,13,7.6,6,4)|G_(3,(3,9),(4,5),(13,5))|V(9.5,26,6.4,3.6,5)|V(55,10,7.6,5.4,6)|V(53.5,24,6,3.6,7)                                                    # losplaats met nis, oude stal, wisselhuis, dood spoor
    mijn=V(71,12,4.6,5,8)|G_(3,(68,14),(69,22),(67,30),(71,40))|G_(3,(69,23),(75,22))|V(93,12,3.6,5.6,9)|G_(3,(92,14),(91,22),(92,30))|ZOUT|V(83,29,5,3.6,10)|G_(3,(84,30),(82,38))|G_(3,(90,44),(92,40),(91,37))
    vloer|=mijn
    for n,((x,y),r) in halte.items():                           # perron: drie cellen vloer waar je uitstapt
        dx,dy=DX[r]; vloer|=rechthoek(W_,H_,*((x+dx*2-(dx<0),y-1,x+dx*2+(dx>0),y+1) if dx else (x-1,y+1,x+1,y+3))); vloer|=rechthoek(W_,H_,x+dx,y+dy,x+dx,y+dy)
    put=V(32,25,17,20,11)|V(82,17,7.6,8,12)
    for (x,y) in spoor: put|=rechthoek(W_,H_,x-1,y-1,x+1,y+3)
    put&=~vloer
    for x,y in spoor: put[y,x]=True
    put|=rechthoek(W_,H_,19,38,46,43)&~vloer; put[44:]=False
    rnd=np.zeros((H_,W_),bool); rnd[4:-4,4:-3]=True; rnd[-4:,6:11]=rnd[-4:,54:59]=True; vloer&=rnd; put&=rnd
    def hf(W,H): return np.where(vloer|put,0,-1)
    def voor(k):
        """de Put: rotswand die in het donker wegzakt; vloer van de zoutzaal"""
        los=(k.L>=0)&~vloer&~put; put[:]&=k.L>=0                  # wat het afronden erbij maakte hoort bij de put als het eraan vastzit, en anders bij de vloer
        for _ in range(4): put[:]=put|los&(sh(put,1,0)|sh(put,-1,0)|sh(put,0,1)|sh(put,0,-1))
        op=put.copy()                                             # smalle inhammen van één cel dicht: daar past geen wand in
        k3=lambda a,f:f.reduce([sh(a,i,j) for i in (-1,0,1) for j in (-1,0,1)]); op=k3(k3(put,np.logical_and),np.logical_or)|~sh(vloer|los,0,0)&put&~k3(vloer,np.logical_or)
        for x,y in spoor: op[y-1:y+2,x-1:x+2]=put[y-1:y+2,x-1:x+2]
        los=los|put&~op; put[:]=op; vloer[:]=vloer|los&~put; k.ramps.append(ZOUTR); m=rond(put); z=rond(V(80,44.5,10.5,5,3)&(k.L>=0)); k.gras(z,ZOUTR,4,8,spik=6); from veld import edge as rand_; k.zet(z&rand_(z,2)&~k._vrij,ZOUTR[1]); k.zet(z&rand_(z,1)&~k._vrij,ZOUTR[3])
        a=k.a.copy(); k.a[...,:3]=PUTK; v=k._vrij; k._vrij=np.zeros_like(v); T=(k.L>=0)&~put; k.klif(T|neer(T,3),BIO['mijn']['K'],ROTS,MIJN,h=48,gras=True,deksteen=False,topcel=T); k._vrij=v; d=k.a.copy(); K_=BIO['mijn']['K']; o=d.copy(); KL=[*K_,PUTK]      # de wand zakt weg in het donker
        for h in (1,2):
            r_=rond(neer(T,3))&~rond(neer(T,h)|T)
            for i in range(5): d[r_&(o[...,:3]==np.array(K_[i])).all(2),:3]=KL[min(5,i+h)]
        k.a[:]=a; k.a[m]=d[m]
        k.ramps.append([PUTK]*5); k.dicht|=put; k.bezet|=put; k.put=put
    import mijnspul as M                                        # alle spullen door één camera; de kar is dezelfde als de sprite tijdens de rit
    zakken,kratten,vaten,werkbank,bank_,zoutkristal,lamp_=M.zakken,M.kratten,M.vaten,M.werkbank,M.bank,M.kristal,M.lantaarn; sch=lambda i:(lambda:M.schroot(i)); zh=M.zouthoop; zh2=lambda:M.zouthoop(1)
    def zetkar(g,x,y,r): g.at(M.kar('zij' if r in 'WO' else 'eind'),x*P-8,y*P-8)
    O=[(kratten,5,11,(2,1)),(zakken,5,16,(2,1)),(vaten,8,17,(2,1)),(kratten,11,11,(2,1)),(kratten,13,10,(2,1)),(lamp_,15,12,(1,1)),                                   # losplaats
       (werkbank,21,48,(2,1)),(bank_,24,48,(2,1)),(vaten,28,48,(2,1)),(lamp_,26,48,(1,1)),(zakken,19,48,(2,1)),            # schaftlokaal
       (zakken,5,26,(2,1)),(vaten,6,24,(2,1)),(lamp_,12,24,(1,1)),                                                         # oude stal
       (werkbank,54,7,(2,1)),(kratten,59,12,(2,1)),(lamp_,57,7,(1,1)),                                                    # wisselhuis
       (sch(2),54,22,(2,1)),(sch(1),57,22,(2,1)),(sch(0),51,22,(1,1)),                                 # dood spoor
       (kratten,60,38,(2,1)),(lamp_,58,36,(1,1)),(zakken,60,41,(2,1)),(kratten,5,38,(2,1)),(lamp_,8,36,(1,1)),(vaten,14,40,(2,1)),(lamp_,69,20,(1,1)),(lamp_,86,29,(1,1)),(lamp_,91,20,(1,1)),
       (zh,72,43,(2,1)),(zh2,74,43,(2,1)),(zh,77,46,(2,1)),(zh,82,43,(2,1)),(zh2,84,43,(2,1)),(zh,87,46,(2,1)),(zh,71,45,(2,1)),(zoutkristal,74,48,(2,1)),(zoutkristal,79,41,(2,1)),(zoutkristal,81,47,(2,1)),(zoutkristal,88,42,(2,1))]
    def spullen_(k):
        """elk voorwerp op de dichtstbijzijnde plek met vloer eromheen: nooit op een rand, in een wand of op het pad"""
        f=vloer&(k.L>=0)&~k.wand&~k.dicht; vol=~f|k.p|k.trap; hou=[c for ab in D.trap for c in ab]+[(x,y) for x,y,b in lev]+D.items+D.verborgen+[*D.doelen.values()]
        for x,y in hou: vol[y-1:y+2,x-1:x+2]=True
        for (x,y),r in halte.values(): vol[y-2:y+3,x-3:x+4]=True
        for fn,x,y,d in O:
            c=[(abs(a-x)+abs(b-y),a,b) for b in range(max(3,y-3),y+4) for a in range(max(2,x-4),x+5) if not vol[b,a:a+d[0]].any() and f[b-1:b+2,a:a+d[0]].all()]
            if not c: print('  geen plek voor',fn,x,y); continue
            _,a,b=min(c); k.zetob(fn(),a,b,'rond',d); vol[b-1:b+1,a:a+d[0]]=True
    S=dict(m=(W_,H_),ladders=(M.laddergat,M.ladderop),buiten='rots',seed=11,bio=['mijn'],wandk=BIO['mijn']['K'],dak=hx('4c3838','3c2c30','302428','241a20','181018'),wh=[3],slinger=2,gras=1e9,strooi=0,stenen=False,dicht=0,vlak=[],hf=hf,voor=voor,na=spullen_,
     w=[[(7,56),(7,40),(14,38)],[(8,50),(20,50),(36,50)],[(42,50),(54,50)],[(56,56),(56,40),(52,38)],[(69,16),(69,23),(68,31),(71,41)],[(92,16),(92,30)],[(83,30),(83,39)]])
    D=Dungeon('spoortunnel',S,dict(west=([(x,57) for x in (6,7,8,9,10)],'Z'),oost=([(x,57) for x in (54,55,56,57,58)],'Z')),items=[(7,27),(12,6),(57,24),(92,30),(92,38),(76,22)],verborgen=[(25,51),(57,13),(70,45)],mens=[(9,41),(12,14)],rand=(63,30),trap=[((5,14),(70,8)),((58,8),(93,7))])
    def tek(g,skip=()):
        for (x,y),r in spoor.items():
            if (x,y) in skip: continue
            if len(r)==2: rail_cel(g,x,y,*sorted(r,key='NOZW'.index))
            elif len(r)==1: a=next(iter(r)); rail_cel(g,x,y,a,OM[a])
    def wissel_(g,x,y,st,aan,uit):
        """wissel: het spoor dat nu niet gebruikt wordt ligt er donker onder, zo sluit alles aan"""
        rail_cel(g,x,y,st,uit); a=g.a[y*P:y*P+P,x*P:x*P+P]; o=a[...,:3].copy()
        for R in (HOUT,IJZER):
            for i in range(4): a[(o==np.array(R[i])).all(2),:3]=R[min(4,i+1)]
        rail_cel(g,x,y,st,aan)
    def basis(s):
        k=s.k
        for (x,y),r in spoor.items():
            if r<={'W','O'} and x%4==1 and all((x,y+q) not in spoor and k.put[y+q,x] for q in (1,2,3)): M.schraag(s.g,x,y,PUTK)
        tek(s.g)
        for (x,y),(b,st,n0,n1) in wis.items(): wissel_(s.g,x,y,st,n0,n1)
        for (x,y) in spoor: s.d[y,x]=True; s.ge[y,x]=0; s.over[y,x]=False
        for n,((x,y),r) in halte.items(): s.d[y,x]=False; s.el[y,x]=3; zetkar(s.b,x,y,r)
        for x,y,b in lev: s.solide(x,y,M.hendel(s.start0>>b&1))
        x0,y0,b,h=PUIN; PK=hx('c8b0a0','a08878','786458','584844','383034')
        for y in range(y0,y0+h):
            for x in range(x0,x0+b): s.d[y,x]=True
        rij_=[y for y in range(y0,y0+h) if s.k.L[y,x0]>=0 and not s.k.wand[y,x0]]
        s.b.at(M.puin(),x0*P+16-M.puin().w//2,(max(rij_)+1)*P-M.puin().h-2)
    def anders(s):
        q=s.A[0]
        for (x,y),(b,st,n0,n1) in wis.items():
            for j in range(16):                                 # wisselcel schoon beginnen: diepte eronder
                for i in range(16): q.g.p(x*P+i,y*P+j,PUTK)
            wissel_(q.g,x,y,st,n1,n0); s.lap(b,x,y)
        for x,y,b in lev: q.b.a[y*P-P:y*P+P,x*P:x*P+P]=0; stempel(q.b,M.hendel(1),x,y); s.lap(b,x,y-1,1,2)
        x0,y0,b,h=PUIN; z=(slice(y0,y0+h),slice(x0,x0+b)); q.b.a[y0*P:(y0+h)*P,x0*P:(x0+b)*P]=0; q.d[z]=s.k.dicht[z]; q.over[z]=False; s.lap(5,x0,y0,b,h)
        for i,(n,((x,y),r)) in enumerate(halte.items()): q.b.a[y*P-P:y*P+P,x*P-P:x*P+2*P]=0; s.lap(8+i,x-1,y-1,3,2)          # bit 8+: kar is onderweg
    D.basis,D.anders=basis,anders
    def rij(n,m):
        c,r=halte[n]; r=OM[r]; pad=[]
        while True:
            pad.append(r); c=(c[0]+DX[r][0],c[1]+DX[r][1]); van=OM[r]
            if c in ends: r=ends[c][1]; pad+=[r]; return pad,ends[c][0]
            if c in wis: b,st,n0,n1=wis[c]; r=(n1 if m>>b&1 else n0) if van==st else st
            else: r=next(iter(spoor[c]-{van}))
    for i,(n,(c,r)) in enumerate(halte.items()):
        for m in range(8): pad,z=rij(n,m); D.rit.append(dict(soort='KAR',van=c,mask=7,waarde=m,naar='ABCDEFGHK'.index(z),pad=pad,tijdelijk=1<<8+i|1<<8+'ABCDEFGHK'.index(z)))
    for x,y,b in lev: D.punt.append(dict(soort='WISSEL',x=x,y=y,arg=b))
    D.masker=lambda st:st
    def acties(z,st):
        for x,y,b in lev:
            if naast(z,x,y): c=next((x+a,y+q) for a,q in ((0,1),(0,-1),(1,0),(-1,0)) if (x+a,y+q) in z); yield f'wissel{b+1}@{x},{y}',c,st^1<<b
        for q in D.rit:
            if q['van'] in z and st&q['mask']==q['waarde']: yield 'kar'+str(q['van']),zetten(q['van'],[(d,1) for d in q['pad']]),st
    D.acties=acties; D.begin=(8,54); D.doelen=dict(oost=(56,54),C=(9,14),E=(12,26),D=(53,10),K=(53,24),H=(83,28),G=(92,29)); return D
# ======================================================================= 2. IJsgrot: je spiegelbeeld loopt gespiegeld mee
def ijsgrot():
    """kamers: x,y = linkerbovenhoek van jouw helft (b x h), dan een spiegelwand van 2 breed, dan de helft van je spiegelbeeld. Cellen in kamercoördinaten."""
    KM=[dict(x=6,y=86,b=6,h=8,blok=5,deur='N',zaad=1,jij=False,min=9),dict(x=25,y=12,b=6,h=8,blok=7,deur='N',zaad=2,jij=True,min=14,max=17),dict(x=22,y=43,b=6,h=8,blok=8,deur='N',zaad=3,jij=True,min=20,max=24)]
    def los(km,wa,wb,start,doel):
        b,h=km['b'],km['h']; s=(start,start); van={s:None}; q=deque([s])
        while q:
            n=q.popleft(); (x,y),(u,v)=n
            if (not km['jij'] or (x,y)==doel[0]) and (u,v)==doel[1]:
                r=[]
                while van[n]: m=van[n]; r.append({(0,1):'Z',(0,-1):'N',(1,0):'O',(-1,0):'W'}[n[0][0]-m[0][0],n[0][1]-m[0][1]]); n=m
                return len(r),len(van),''.join(r[::-1])
            for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
                p=(x+dx,y+dy); o=(u+dx,v+dy)                     # tweeling in gespiegelde coördinaten: zelfde stap
                p=p if 0<=p[0]<b and 0<=p[1]<h and p not in wa else None
                if not p: continue
                o=o if 0<=o[0]<b and 0<=o[1]<h and o not in wb else (u,v)
                if (p,o) not in van: van[p,o]=n; q.append((p,o))
        return None
    for km in KM:
        b,h=km['b'],km['h']; r=random.Random(km['zaad']); km['start']=(b//2-1,h-1); beste=None
        for _ in range(900):
            cel=[(x,y) for x in range(b) for y in range(1,h-1)]; wa=set(r.sample(cel,km['blok']-2)); wb=set(r.sample(cel,km['blok']))
            vr=[c for c in cel if c not in wa|wb and c!=km['start']]; dj,dt=r.choice(vr),r.choice(vr)
            z=los(km,wa,wb,km['start'],(dj,dt))
            if z and z[0]>=km['min'] and z[0]<=km.get('max',12):
                buur=sum((x+1,y) in wa or (x,y+1) in wa for x,y in wa)+sum((x+1,y) in wb or (x,y+1) in wb for x,y in wb)
                if beste is None or buur<beste[0]: beste=(buur,z,wa,wb,dj,dt)
        km.update(zip(('z','wa','wb','dj','dt'),beste[1:]))
    W,H=64,110
    vk=lambda km:[(0,'r',km['x'],km['y'],km['x']+km['b']-1,km['y']+km['h']+1),(0,'r',km['x']+km['b']+2,km['y'],km['x']+2*km['b']+1,km['y']+km['h']+1)]
    S=dict(m=(W,H),buiten='rots',seed=9,bio=['spiegel'],wandk=IJS,dak=hx('5070a0','405890','304078','203060','101c40'),slinger=2,gras=1e9,strooi=.03,dicht=.3,
     vlak=sum(map(vk,KM),[])+[(0,'v',10,103,8,3.8),(0,'s',[(8,100),(8,110)],5),(0,'s',[(8,94),(8,98)],2),(0,'s',[(8,86),(8,80)],2),(0,'v',13,78,8,3.6),(0,'v',25,80,5,3),(0,'v',28,102,7,3.6),(0,'s',[(14,102),(26,103)],3),
       (0,'v',54,100,7,5),(0,'s',[(54,100),(54,110)],5),(0,'s',[(57,86),(57,99)],3),(0,'v',52,82,9,5),(0,'v',42,88,4,3),(0,'s',[(42,88),(47,84)],3),
       (0,'v',10,45,7,4.4),(0,'s',[(8,46),(7,59)],3),(0,'v',10,60,6,3.4),(0,'s',[(12,60),(24,61)],3),(0,'v',30,61,9,3.8),(0,'s',[(24,51),(24,60)],2),(0,'s',[(24,43),(24,36)],2),(0,'v',22,36,5,3),(0,'v',52,46,8,5.4),(0,'s',[(56,48),(56,60)],3),(0,'v',51,61,7,3.8),
       (0,'v',11,20,7,5),(0,'s',[(9,17),(8,8)],3),(0,'v',10,7,6,2.8),(0,'s',[(12,24),(27,26)],3),(0,'s',[(27,20),(27,26)],2),(0,'s',[(27,11),(27,5)],2),(0,'s',[(27,6),(47,6)],3),(0,'v',51,9,8,5),(0,'v',52,21,6,3.8),(0,'s',[(54,11),(54,20)],3)],
     z=[(50,99,2.4,1.6)],
     w=[[(8,108),(8,100),(8,96)],[(8,84),(8,80),(14,78)],[(12,45),(8,47),(8,58),(12,61),(24,61),(24,55)],[(24,61),(34,61)],[(15,19),(12,24),(27,26),(27,22)],[(28,6),(44,6),(51,9)],[(50,45),(56,49),(56,59)],[(52,82),(57,86),(57,98),(54,101),(54,108)]],
     vrij=lambda W,H:sum((rechthoek(W,H,km['x']-1,km['y']-3,km['x']+2*km['b']+2,km['y']+km['h']) for km in KM)).astype(bool))
    D=Dungeon('ijsgrot',S,dict(west=([(x,109) for x in (8,9,10,11)],'Z'),oost=([(x,109) for x in (54,55,56,57)],'Z')),KM=KM,rand=(40,2),mens=[(13,103),(31,60)],items=[(23,36),(31,102),(42,88),(9,7),(52,22)],
      rust=lambda W,H:sum((rechthoek(W,H,km['x'],km['y'],km['x']+2*km['b']+1,km['y']+km['h']) for km in KM)).astype(bool))
    def basis(s):
        for i,km in enumerate(KM):
            x,y,b,h=km['x'],km['y'],km['b'],km['h']; X0,X1,Y0,Y1=(x+b)*P,(x+b+2)*P,(y-2)*P,(y+h)*P
            for Y in range(Y0,Y1):                              # de spiegelwand: glad ijs met schuine glans
                for X in range(X0,X1):
                    u=X-X0; v=(X+Y)%64; c=IJS[4] if u in(0,31) or Y in(Y0,Y1-1) else IJS[2] if u in(1,2,29,30) or Y<Y0+4 else IJS[0] if v<6 or 10<v<13 else IJS[1] if (Y-Y0)<(h+2)*6 else hx(*['a8e0f8']*5)[0]
                    s.g.p(X,Y,c)
            s.d[y-2:y+h,x+b:x+b+2]=True
            for (c,ox) in ((km['wa'],None),(km['wb'],1)):
                for a,q in c: X=x+a if ox is None else x+2*b+1-a; s.solide(X,y+q,kei(IJS,(a+q)%2))
            for q in range(h):
                for a in range(b):
                    for X in (x+a,x+2*b+1-a): assert s.k.L[y+q,X]>=0,('spiegelkamer',i,X,y+q); s.k.bezet[y+q,X] and print('staat iets in kamer',i,X,y+q)
                    s.d[y+q,x+a]=(a,q) in km['wa']; s.d[y+q,x+2*b+1-a]=(a,q) in km['wb']
            km['pt']=(x+2*b+1-km['dt'][0],y+km['dt'][1]); km['pj']=(x+km['dj'][0],y+km['dj'][1]) if km['jij'] else None
            for c,R in ((km['pt'],TURK),(km['pj'],OKER)):
                if c: sluitplaat(s.g,*c,R)
            gx=x+km['start'][0]; km['gx']=gx; ijspoort(s.g,gx,gx+1,y-1); s.d[y-2:y,gx:gx+2]=True
    def anders(s):
        q=s.A[0]
        for i,km in enumerate(KM):
            gx,y=km['gx'],km['y']; q.g.a[(y-2)*P:y*P,gx*P:(gx+2)*P]=s.k.g.a[(y-2)*P:y*P,gx*P:(gx+2)*P]; s.vrijzet(q,gx,y-2,gx+1,y-1); s.lap(i,gx,y-2,2,2)
            for c,R in ((km['pt'],TURK),(km['pj'],OKER)):
                if c: sluitplaat(q.g,*c,R,True); s.lap(i,*c)
    D.basis,D.anders=basis,anders; D.masker=lambda st:st
    def acties(z,st):
        for i,km in enumerate(KM):
            c=(km['x']+km['start'][0],km['y']+km['h']-1)
            if not st>>i&1 and c in z: yield f"spiegelkamer{i+1}({km['z'][0]} stappen)",c,st|1<<i
    D.acties=acties; D.trap=[((16,78),(12,45)),((36,61),(15,19)),((49,45),(53,8)),((52,82),(50,62))]; D.begin=(8,107); D.doelen=dict(oost=(54,107),schat=(24,36)); return D
# ======================================================================= 3. Lagunegrot: geisers delen één druk; stoppen dichtmaken maakt de rest sterker
def lagunegrot():
    E_=[(25,92,10,5),(27,75,5.6,3.4),(27,61,6,3.4),(45,91,4.8,4.4),(57,91,2.6,3),(51,72,8,4.6),(9,77,4.6,6),(39,81,1.6,1.2),(16,67,1.8,1.3),(38,61,2.2,1.4),
        (26,32,7,4.6),(48,32,6,4.4),(48,15,8,5),(26,10,7,3.8),(10,13,5.4,4.4),(9,31,4,5),(37,21,1.8,1.3),(18,22,1.5,1.2)]           # eilanden
    # geiser: plek, richting, landing bij 2 of 3 open (laag) en 1 open (hoog). Alle vier open = niets
    V=[dict(x=27,y=88,r='N',a=12,b=27),dict(x=33,y=92,r='O',a=10,b=23),dict(x=31,y=32,r='O',a=13,b=13),dict(x=49,y=29,r='N',a=12,b=12)]
    TERUG=[(24,62,'Z',28),(30,76,'Z',15),(47,74,'Z',15),(9,81,'Z',13),(45,94,'W',15),(57,93,'W',26),(43,34,'W',15),(45,17,'Z',14),(21,33,'W',12),(9,34,'O',14)]
    W,H=64,104; land=lambda W,H:(sum((vlek(W,H,*e,seed=i+3,ruw=.18) for i,e in enumerate(E_)))+weg(W,H,[(25,93),(25,104)],b=5)+weg(W,H,[(27,0),(27,10)],b=4)+vlek(W,H,10,93,6,4,seed=8,ruw=.2)+weg(W,H,[(10,93),(22,93)],b=3)+weg(W,H,[(12,11),(24,10)],b=3)).astype(bool)
    S=dict(m=(W,H),buiten='rots',seed=5,bio=['geiser'],wandk=VULK,dak=hx('483038','382430','2c1c28','201420','140c18'),slinger=1.5,gras=1e9,strooi=.04,dicht=.3,
     vlak=[(0,'v',26,90,24,11),(0,'v',18,74,16,13),(0,'v',30,66,20,11),(0,'v',47,78,15,14),(0,'v',50,91,12,9),(0,'v',12,90,10,9),(0,'v',28,78,18,12),(0,'v',14,30,13,10),(0,'v',28,28,18,12),(0,'v',47,30,14,10),(0,'v',49,16,13,10),(0,'v',26,12,16,8),(0,'v',11,14,9,8),(0,'v',34,20,18,8),(0,'s',[(25,93),(25,104)],5),(0,'s',[(27,0),(27,10)],4)],natf=lambda W,H:~land(W,H),
     w=[[(26,102),(26,94)],[(26,94),(33,94)],[(26,94),(12,94)],[(28,10),(28,1)],[(26,10),(12,12)]],
     vrij=lambda W,H:sum((rechthoek(W,H,v['x']-1,v['y']-3,v['x']+1,v['y']+1) for v in V)).astype(bool)|sum((rechthoek(W,H,x-1,y-1,x+1,y+1) for x,y,*_ in TERUG)).astype(bool)|sum((rechthoek(W,H,x+DX[r][0]*n-1,y+DX[r][1]*n-1,x+DX[r][0]*n+1,y+DX[r][1]*n+1) for x,y,r,n in TERUG+[(v['x'],v['y'],v['r'],v[q]) for v in V for q in 'ab'])).astype(bool))
    D=Dungeon('lagunegrot',S,dict(zuid=([(x,103) for x in range(25,30)],'Z'),noord=([(x,0) for x in (27,28,29,30)],'N')),rand=(2,46),alt=3,V=V,mens=[(22,94),(24,10)],items=[(7,93),(8,30),(56,72),(53,16),(57,89)],start0=0,trap=[((26,34),(25,74)),((30,10),(29,60)),((51,33),(50,71)),((8,14),(8,75))])
    def basis(s):
        for v in V: v['bit']=None
        for i,v in enumerate(V): stempel(s.b,vent(0),v['x'],v['y']); s.d[v['y'],v['x']]=False
        for x,y,r,n in TERUG: tochtgat(s.g,x,y,r)
    def anders(s):
        for i,v in enumerate(V):
            x,y=v['x'],v['y']; v['el']=0
            for a,t in enumerate(('dicht',1,2)):
                q=s.A[a]; q.b.a[(y-2)*P:(y+1)*P,x*P:x*P+P]=0; stempel(q.b,vent(t),x,y); 
                for j in (1,2): q.over[y-j,x]=not q.d[y-j,x]
                s.lap(a*4+i,x,y-2,1,3,a)
    D.basis,D.anders=basis,anders
    open_=lambda st:4-bin(st&15).count('1')
    def masker(st):                                             # stand: bit i = stop op geiser i
        n=open_(st); m=st&15
        for i in range(4):
            if not st>>i&1 and n<=3: m|=1<<(8 if n==1 else 4)+i
        return m
    D.masker=masker
    def acties(z,st):
        n=open_(st)
        for i,v in enumerate(V):
            c=(v['x'],v['y']); 
            if naast(z,*c) or c in z:
                p=c if c in z else next((c[0]+a,c[1]+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0)) if (c[0]+a,c[1]+b) in z); yield f"{'open' if st>>i&1 else 'dicht'}{i+1}",p,st^1<<i
                if not st>>i&1 and n<=3: yield f"{'hoog' if n==1 else 'laag'}{i+1}",zetten(c,[(v['r'],v['b'] if n==1 else v['a'])]),st
        for x,y,r,n_ in TERUG:
            if (x,y) in z: yield f'terug@{x},{y}',zetten((x,y),[(r,n_)]),st
    D.acties=acties; D.TERUG=TERUG; D.begin=(26,101); D.doelen=dict(noord=(28,2),west=(9,31),oost=(45,91),mid=(48,32),schat=(57,91)); return D
def tochtgat(g,x,y,r):
    """klein vast stoomgat dat je altijd terugblaast"""
    X,Y=x*P,y*P
    for j in range(-5,6):
        for i in range(-7,8):
            d=i*i/50+j*j/26
            if d<=1: g.p(X+8+i,Y+9+j,KEI[1] if d>.75 and j<0 else KEI[3] if d>.6 else LAGW[4] if d>.3 else LAGW[1])
    dx,dy=DX[r]
    for q in range(3):
        for s in range(-q,q+1): g.p(X+8+dx*(6-q)+(s if dx==0 else 0),Y+9+dy*(5-q)+(s if dy==0 else 0),WIT)
# ======================================================================= 4. Kratergrot: van ster naar ster een brug van licht; oudste van vier dooft; sterrenbeelden openen poorten
def kratergrot():
    # drie verdiepingen: a-g, h-n, o-u. Er is licht voor vier lijnen, over alle verdiepingen samen.
    SP=dict(a=(23,104),b=(38,104),c=(53,104),d=(53,89),e=(38,89),f=(9,104),g=(9,89),h=(53,66),i=(38,66),j=(22,66),k=(9,66),l=(22,53),m=(38,53),n=(53,53),o=(38,28),p=(53,28),q=(53,14),r=(37,14),s=(22,14),t=(22,28),u=(9,28))
    SP['r']=(38,14); ster=list(SP); P_=SP.get; nr={c:i for i,c in enumerate(ster)}
    E_=[(nr[a],nr[b]) for a,b in 'ab bc cd be fa gf ih ji lj lm nh mn mi kj op to qp rq sr st ut'.split()]
    e_=lambda q:next(i for i,z in enumerate(E_) if set(z)=={nr[q[0]],nr[q[1]]})
    POORT=[dict(x=37,y=10,fig=[e_('pq'),e_('qr'),e_('rs'),e_('st')],laag='opqrstu'),dict(x=22,y=49,fig=[e_('ij'),e_('jl'),e_('lm'),e_('mi')],laag='hijklmn')]
    # elk eiland zijn eigen maat en vorm (Jordi, 26 dec: "maak alles ook onregelmatiger, elk 'eilandje' heeft dezelfde grootte"); de laatste zijn losse brokken zonder ster
    EIL=[(22,103,6.4,5),(38,104,3.4,2.6),(53,105,5.4,3.6),(54,88,5,4),(37,88,6,4.4),(9,104,3.2,2.6),(10,89,6,4.8),(54,66,4.8,3.8),(38,66,3,2.4),(21,67,5.4,3.2),(9,65,4.6,4.6),(22,53,5,3),(39,52,6.4,4),(53,53,3.4,2.6),(21,45,4.6,2.8),
     (38,27,6.6,4.4),(53,28,3.4,2.6),(54,14,5.8,4.8),(38,14,7,3.6),(22,14,3,2.4),(21,28,5.4,3.8),(9,27,4.4,5),(46,96,2.4,1.6),(16,96,1.8,1.4),(30,59,2.4,1.6),(46,59,1.8,1.4),(30,21,2,1.5),(46,21,2.6,1.6),(12,16,2.2,1.6)]
    W,H=62,112; S=dict(m=(W,H),buiten='sterren',seed=7,bio=['sterren'],wh=[3],slinger=1,gras=1e9,strooi=.03,dicht=.25,
     vlak=[(0,'v',*q) for q in EIL]+[(0,'s',[(22,103),(22,112)],4),(0,'s',[(36,0),(36,13)],4),(0,'s',[(21,45),(21,53)],4)],
     w=[[(22,110),(22,105)],[(37,12),(37,1)]],vrij=lambda W,H:sum((rechthoek(W,H,x-1,y-1,x+1,y+1) for x,y in SP.values())).astype(bool)|rechthoek(W,H,34,0,41,12)|rechthoek(W,H,18,45,26,51)|sum((rechthoek(W,H,min(P_(ster[a])[0],P_(ster[b])[0]),min(P_(ster[a])[1],P_(ster[b])[1]),max(P_(ster[a])[0],P_(ster[b])[0]),max(P_(ster[a])[1],P_(ster[b])[1])) for a,b in E_)).astype(bool))
    D=Dungeon('kratergrot',S,uit=dict(zuid=([(x,111) for x in (22,23,24,25)],'Z'),noord=([(x,0) for x in (36,37,38,39)],'N')),alt=1,rand=(16,76),mens=[(26,105),(18,103)],items=[(35,87),(21,44),(7,65),(8,25)],STER=list(SP.values()),LIJN=E_,POORT=POORT,trap=[((55,65),(56,87)),((8,64),(7,89)),((41,27),(42,52))])
    def basis(s):
        for c in s.STER: stempel(s.g,ster_tegel(),*c); s.d[c[1],c[0]]=False
        for p in POORT:
            x,y=p['x'],p['y']; o=sterpoort(p['fig'],E_,[SP[c] if c in p['laag'] else None for c in ster]); X=x*P+16-o.w//2; s.b.at(o,x*P-16,(y+1)*P-o.h); s.d[y-1:y+1,x-1:x+3]=True; p['x0']=x-1
    def anders(s):
        q=s.A[0]
        for i,(a,b) in enumerate(E_):
            (x0,y0),(x1,y1)=s.STER[a],s.STER[b]; lichtlijn(q.g,x0,y0,x1,y1)
            for c in (a,b): stempel(q.g,ster_tegel(),*s.STER[c])
            s.vrijzet(q,x0,min(y0,y1),max(x0,x1),max(y0,y1))
            lx,hx_,ly,hy=min(x0,x1),max(x0,x1),min(y0,y1),max(y0,y1)
            s.lap(i,lx+1,ly,hx_-lx-1,1) if ly==hy else s.lap(i,lx,ly+1,1,hy-ly-1)
        for i,p in enumerate(POORT):
            x,y=p['x0'],p['y']; q.b.a[(y-2)*P:(y+1)*P,x*P:(x+4)*P]=0; s.vrijzet(q,x,y-2,x+3,y); q.d[y-2:y+1,x:x+4]=s.k.L[y-2:y+1,x:x+4]<0; s.lap(28+i,x,y-2,4,3)
    D.kort=[e_(q) for q in 'ab bc cd hi im ot ts sr'.split()]                       # na de eerste keer staat deze route al klaar
    D.basis,D.anders=basis,anders
    # stand: (rij van hooguit 4 lijnnummers, poorten)
    def masker(st):
        if st==0: return 0
        r,p=st; return sum(1<<i for i in r)|p<<28
    D.masker=masker; D.start0=((),0)
    def richt(a,b): (x0,y0),(x1,y1)=D.STER[a],D.STER[b]; return ('O' if x1>x0 else 'W') if y0==y1 else 'Z' if y1>y0 else 'N'
    D.richt=richt
    def acties(z,st):
        r,p=st
        for i,(a,b) in enumerate(E_):
            for c,d in ((a,b),(b,a)):
                if D.STER[c] in z and i not in r:
                    n=(r+(i,))[-4:]; q=p
                    for j,g in enumerate(POORT):
                        if set(g['fig'])<=set(n): q|=1<<j
                    yield f'{c}{richt(c,d)}',D.STER[c],(n,q)
    D.acties=acties; D.begin=(23,109); D.doelen=dict(noord=(37,1),schat=(21,45)); return D
def sterpoort(fig,E_,ster):
    """stenen poort met het sterrenbeeld erin gekrast: het raster is de grot zelf"""
    c=C(64,48); R=KRG
    for y in range(4,46):
        for x in range(1,63): c.p(x,y,R[0 if y<7 else 1 if y<34 else 2 if y<42 else 3] if (x%16 or y<8) else R[3])
    for y in range(9,34): c.r(12,y,51,y,R[4])
    S_=[q for q in ster if q]; a0,a1,b0,b1=min(q[0] for q in S_),max(q[0] for q in S_),min(q[1] for q in S_),max(q[1] for q in S_)
    P2=lambda q:(15+(q[0]-a0)*32//(a1-a0),14+(q[1]-b0)*14//(b1-b0))
    for s in S_: x,y=P2(s); c.r(x,y,x+1,y+1,R[1])
    for i in fig:
        (x0,y0),(x1,y1)=P2(ster[E_[i][0]]),P2(ster[E_[i][1]])
        c.r(min(x0,x1),min(y0,y1),max(x0,x1)+1,max(y0,y1)+1,NEON[1])
    for i in fig:
        for s in E_[i]: x,y=P2(ster[s]); c.r(x-1,y-1,x+2,y+2,NEON[0]); c.r(x,y,x+1,y+1,WIT)
    c.outline(R[4]); return c
# ======================================================================= 5. Spooktunnel: seinlicht aan = nu, seinlicht uit = de nacht van de laatste trein
def spooktunnel():
    # eiland: midden en halve maat; brug: van, naar, vaste rij of kolom (de eilanden liggen bewust scheef ten opzichte van elkaar), G = alleen bij uit licht
    IE=dict(A=(9,103,5.5,4.4),B=(24,105,3.6,3),C=(39,101,6.4,5.4),H=(57,102,5.6,5),D=(8,86,5.5,4.4),E=(27,87,5,3.4),Q=(45,85,4.4,3.4),
     F=(9,61,6,4.4),G=(25,58,5.4,4),I=(42,61,6.4,4),J=(57,57,4.6,5),K=(33,45,8,3),T=(10,45,4.4,3.2),
     L=(8,24,5,4.4),M=(23,20,6,4),N=(41,24,5.4,4),O=(56,20,5,5),P=(33,8,7,3.4),R=(11,8,5.4,3.6)); I={n:q[:2] for n,q in IE.items()}      # drie verdiepingen: ABCHDEQ, FGIJKT, LMNOPR
    AS=dict(BC=103,AD=8,BE=24,DE=86,QC=42,FG=59,GI=59,IJ=59,FT=9,GK=27,TK=44,MN=21,NO=22,LR=9,RP=8,NP=37)
    BR=[(*q,AS[q],'G' if q in 'DE QC GI FT GK MN NO LR'.split() else 'L') for q in AS]
    def baan(a,b,c): (x0,y0),(x1,y1)=I[a],I[b]; hor=abs(x0-x1)>abs(y0-y1); return (*sorted((x0,x1) if hor else (y0,y1)),hor)
    def vb(W,H,a,b,c): u,v,hor=baan(a,b,c); return rechthoek(W,H,u,c,v,c+1) if hor else rechthoek(W,H,c,u,c+1,v)
    SEIN=dict(A=(6,101),D=(5,85),E=(29,86),Q=(47,84),T=(8,44),M=(27,19),N=(44,23),R=(7,7)); W,H=64,112
    S=dict(m=(W,H),buiten='spook',seed=8,bio=['spookg'],wh=[3],slinger=1.5,gras=1e9,strooi=.05,dicht=.6,vlak=[(0,'v',*q) for q in IE.values()]+[(0,'v',14,95,1.8,1.4),(0,'v',52,92,2,1.4),(0,'v',47,49,2.4,1.6),(0,'v',18,51,1.6,1.3),(0,'v',50,10,2,1.5),(0,'v',18,27,1.8,1.4)]+[(0,'s',[(7,102),(7,112)],5),(0,'s',[(55,102),(55,112)],5)],
     w=[[(8,110),(8,102)],[(56,110),(56,102)]],
     vrij=lambda W,H:sum((vb(W,H,a,b,c) for a,b,c,_ in BR)).astype(bool)|sum((rechthoek(W,H,x-1,y-1,x+1,y+1) for x,y in SEIN.values())).astype(bool))
    D=Dungeon('spooktunnel',S,dict(west=([(x,111) for x in range(7,12)],'Z'),oost=([(x,111) for x in range(55,60)],'Z')),rand=(16,76),mens=[(11,104),(35,102)],items=[(58,21),(35,7),(46,62),(41,104),(25,106)],I=I,SEIN=SEIN,trap=[((58,55),(59,101)),((45,62),(45,84)),((38,45),(37,99)),((6,25),(12,45)),((14,8),(12,60)),((21,19),(23,58))])
    def vak(s,a,b,c):
        u,v,hor=baan(a,b,c); L=s.k.L>=0; q=[t for t in range(u,v+1) if not ((L[c,t] and L[c+1,t]) if hor else (L[t,c] and L[t,c+1]))]
        assert q and q[-1]-q[0]==len(q)-1 and q[0]>u and q[-1]<v,(a,b,q); return (q[0]-1,c,q[-1]+1,c+1,True) if hor else (c,q[0]-1,c+1,q[-1]+1,False)
    def basis(s):
        for a,b,c,t in BR:
            q=vak(s,a,b,c)
            if t=='L': planken(s.g,*q); s.vrijzet(s,*q[:4])
            else:                                               # wat er nu nog van over is: afgebroken stompen
                x0,y0,x1,y1,h=q
                for r in ((x0,y0,x0,y1),(x1,y0,x1,y1)) if h else ((x0,y0,x1,y0),(x0,y1,x1,y1)): planken(s.g,*r,h,ROEST)
        for n,(x,y) in SEIN.items(): s.solide(x,y,seinpaal(),1)
    def anders(s):
        z=s.A[0]
        for a,b,c,t in BR:
            q=vak(s,a,b,c); x0,y0,x1,y1,h=q
            if t=='G': geestwagon(z.g,*q); s.vrijzet(z,*q[:4])
            else:
                f=(slice(y0*P,(y1+1)*P),slice(x0*P,(x1+1)*P)); z.g.a[f]=s.k.g.a[f]; z.d[y0:y1+1,x0:x1+1]=s.k.L[y0:y1+1,x0:x1+1]<0
                for y in range(y0,y1+1):
                    for x in range(x0,x1+1): z.d[y,x]=not(s.k.L[y,x]>=0 and not s.k.dicht[y,x])
            s.lap(0,x0,y0,x1-x0+1,y1-y0+1)
        for n,(x,y) in SEIN.items(): z.b.a[(y-1)*P:(y+1)*P,x*P:x*P+P]=0; stempel(z.b,seinpaal(False),x,y); s.lap(0,x,y-1,1,2)
    D.basis,D.anders=basis,anders; D.masker=lambda st:st
    def acties(z,st):
        for n,(x,y) in SEIN.items():
            if naast(z,x,y): yield 'sein'+n,next((x+a,y+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0)) if (x+a,y+b) in z),st^1
    D.acties=acties; D.begin=(8,109); D.doelen={'oost':(57,109),'O':(56,21),'P':(33,8)}; return D
# ======================================================================= 6. Gletsjergrot: ijs laten afkalven; schotsen drijven met de stroom mee en worden bruggen
def gletsjergrot():
    # drie verdiepingen: het water komt boven binnen en valt twee keer een verdieping lager. Vaarroute van de linkerbovenhoek van een schots, per verdieping
    W,H=64,100; PT=[[(4,13),(27,13),(27,16),(57,16),(57,21)],[(57,45),(57,49),(35,49),(35,53),(5,53),(5,58)],[(5,81),(5,85),(25,85),(25,88),(39,88),(39,85),(60,85)]]
    PL={0:(16,13),1:(46,16),2:(48,49),3:(18,53),4:(14,85),5:(46,85)}; NAUW=0b010100
    # afkalfplek: plek van het ijsblok (linksonder, 2x2), waar het in het water valt, eerste ligplaats, groot
    KALF=[dict(x=8,y=88,p=(8,85),i=4,groot=True),dict(x=9,y=84,p=(9,85),i=4,groot=False),dict(x=40,y=48,p=(40,49),i=3,groot=False),dict(x=54,y=52,p=(54,49),i=2,groot=True),dict(x=10,y=16,p=(10,13),i=0,groot=True)]
    SLUIS=[(23,92),(52,93),(39,57)]
    riv=[(min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0])+1,max(a[1],b[1])+1) for pt in PT for a,b in zip(pt,pt[1:])]
    S=dict(m=(W,H),buiten='rots',seed=3,bio=['gletsjer2'],wandk=IJS,dak=hx('5070a0','405890','304078','203060','101c40'),slinger=2,gras=1e9,strooi=.03,dicht=.25,
     vlak=[(0,'r',x0,y0,x1,y1+2) for x0,y0,x1,y1 in riv]+[(0,'v',16,9,9,6),(0,'v',46,10,12,8),(0,'s',[(56,8),(64,8)],4),(0,'v',17,23,11,5),(0,'v',45,23,9,4.6),
      (0,'v',17,46,10,7),(0,'r',13,50,22,53),(0,'v',46,44,9,5),(0,'v',20,60,12,4.6),(0,'v',46,58,9,5),(0,'s',[(30,61),(40,60)],4),
      (0,'v',20,79,12,5),(0,'v',46,78,9,6),(0,'s',[(28,80),(40,80)],4),(0,'v',15,92,10,8),(0,'v',45,92,12,7),(0,'s',[(24,94),(34,94)],5),(0,'s',[(16,92),(16,100)],5)],
     natf=lambda W,H:sum((rechthoek(W,H,*q) for q in riv)).astype(bool),
     w=[[(16,98),(16,91),(16,90)],[(16,93),(29,94),(46,93),(46,90)],[(16,82),(28,80),(46,80),(46,82)],[(18,59),(31,61),(47,60)],[(18,51),(16,45)],[(46,45),(50,45)],[(12,21),(15,24)],[(46,20),(50,23)],[(46,10),(55,8),(62,8)]],
     vrij=lambda W,H:sum((rechthoek(W,H,q['x']-1,q['y']-2,q['x']+2,q['y']+1) for q in KALF)).astype(bool)|sum((rechthoek(W,H,x-1,y-2,x+2,y+3) for x,y in PL.values())).astype(bool)|sum((rechthoek(W,H,x-1,y-1,x+1,y+1) for x,y in SLUIS)).astype(bool))
    D=Dungeon('gletsjergrot',S,dict(west=([(x,99) for x in range(15,21)],'Z'),oost=([(63,8),(63,9)],'O')),PL=PL,NAUW=NAUW,KALF=KALF,SLUIS=SLUIS,rand=(30,34),mens=[(20,95),(22,79)],items=[(11,8),(22,24),(46,92),(52,77),(10,44),(51,59)],trap=[((43,60),(43,77)),((13,61),(13,78)),((14,24),(14,43)),((50,24),(50,43))])
    def basis(s):
        for q in KALF: L_=s.k.L[q['y']-1:q['y']+1,q['x']:q['x']+2]; (L_<0).any() and s.g.at(ijsrichel(48),q['x']*P-8,(q['y']+1)*P-10)
        for x0,y0,x1,y1 in riv: s.d[y0:y1+1,x0:x1+1]=True; s.ge[y0:y1+1,x0:x1+1]=0; s.el[y0:y1+1,x0:x1+1]=3
        for x,y in (PT[1][0],PT[2][0]):                         # hier valt het water van de verdieping erboven naar binnen
            o=valpoort(); s.g.at(o,x*P-8,(y-3)*P-4)
            for Y in range((y-2)*P,(y+1)*P):
                for X in range(x*P,(x+2)*P):
                    u=X-x*P; t=(Y+(u*7)%16)%16; c=IJSW[4] if u in(0,31) else WIT if t<5 and u%4 in(1,2) else IJSW[0] if u%8<3 else IJSW[1] if t<11 else IJSW[2]
                    if Y<y*P or (X*3+Y*5)%7<3+(Y-y*P<6)*4: s.g.p(X,Y,WIT if Y>=y*P-2 else c)
        for x,y in (PT[0][-1],PT[1][-1]):                       # en hier verdwijnt het naar beneden
            for Y in range((y+1)*P-6,(y+2)*P):
                for X in range(x*P,(x+2)*P):
                    q=Y-(y+1)*P; h=(X*5//3)%5
                    if q>=-4+h//2: s.g.p(X,Y,WIT if q<h-1 else IJSW[0] if q<h+1 else IJSW[3] if q<6 and X%4<2 else S['dak'][4])
        for i,(x,y) in PL.items():                              # koude plek: rijp op het water; nauwte: tanden van steen
            for Y in range(y*P,(y+2)*P):
                for X in range(x*P,(x+2)*P):
                    dx,dy=abs(X-x*P-15.5),abs(Y-y*P-15.5)
                    if max(dx,dy)>12 and (X+Y)%4<2 and dx+dy>17: s.g.p(X,Y,WIT)
            if NAUW>>i&1:
                q=x-1 if y in(49,53) else x+2
                for yy,o in ((y,kei(BROTS,0)),(y+1,kei(BROTS,1))): stempel(s.b,o,q,yy)
            for Y in (y-1,y+2): s.vrijzet(s,x,Y,x+1,Y)
        for q in KALF: x,y=q['x'],q['y']; s.d[y-1:y+1,x:x+2]=True; stempel(s.b,serac() if q['groot'] else serac_klein(),x,y)
        for x,y in SLUIS: s.solide(x,y,hendel(0))
    def anders(s):
        q=s.A[0]
        for i,(x,y) in PL.items(): q.b.a[y*P:(y+2)*P,x*P:(x+2)*P]=0; q.g.at(schots(),x*P,y*P); s.vrijzet(q,x,y,x+1,y+1); s.lap(i,x,y,2,2)
    D.basis,D.anders=basis,anders; D.masker=lambda st:st
    def val(o,q):
        p=q['i']
        if o>>p&1: return None
        while p<5 and not(q['groot'] and NAUW>>p&1) and not o>>(p+1)&1: p+=1
        return p
    D.val=val; rv=[]
    for (x0,y0),(x1,y1) in (z for pt in PT for z in zip(pt,pt[1:])):
        dx,dy=(x1>x0)-(x1<x0),(y1>y0)-(y1<y0); n=abs(x1-x0)+abs(y1-y0); rv+=[(x0+dx*i,y0+dy*i) for i in range(n)]
    D.rivier=rv
    for q in KALF: assert q['p'] in rv; assert rv.index(q['p'])<rv.index(PL[q['i']]),q
    def buren(x,y,b=1,h=1): return [(x+i,y+1) for i in range(b)]+[(x+i,y-h) for i in range(b)]+[(x-1,y-j) for j in range(h)]+[(x+b,y-j) for j in range(h)]
    def acties(z,st):
        for i,q in enumerate(KALF):
            c=next((c for c in buren(q['x'],q['y'],2,2) if c in z),None); p=val(st,q)
            if c and p is not None: yield f"kalf{i+1}>{p+1}",c,st|1<<p
        for x,y in SLUIS:
            c=next((c for c in buren(x,y) if c in z),None)
            if c and st: yield 'sluis',c,0
    D.acties=acties; D.begin=(17,97); D.doelen=dict(oost=(62,8),T1=(16,11),M1=(18,45)); return D
def serac_klein():
    c=C(32,32); c.at(kei(IJS,0),0,14); c.at(kei(IJS,1),15,15); return c
# ======================================================================= 7. Zwammenrijk: een paar sporen, veel zaaiplekken
def zwammenrijk():
    I=dict(a=(10,102,7,5.4),b=(28,104,5,3.8),c=(48,101,9,5.4),d=(10,85,5,4),e=(30,87,7.4,3.6),k=(53,84,5,3.6),
     f=(10,61,6.4,5),g=(28,58,5.4,3.8),l=(46,62,8,4),m=(56,47,5,4),n=(32,45,7.4,3.4),o=(11,45,4.4,3.2),
     i=(26,21,7,4.4),p=(44,25,5.4,3.6),q=(55,18,5,5),r=(13,8,6,3.4),s=(33,8,4.4,3.4),j=(50,7,9,3.4)); W,H=64,112      # drie verdiepingen: a-k, f-o, i-j
    # brug: zaaiplek staat op het eerste eiland; vaste as (x bij verticaal, y bij horizontaal)
    BR=[('a','b',103),('b','c',102),('e','d',86),('b','e',28),('e','k',85),('g','f',59),('f','o',10),('n','g',29),('i','p',22),('p','q',22),('s','r',8),('s','j',8),('j','q',55),('i','s',30)]; SPOOR=[(53,98),(55,83)]
    land=lambda W,H:(sum((vlek(W,H,*e,seed=i+2,ruw=.2) for i,e in enumerate(I.values())))+weg(W,H,[(9,102),(9,112)],b=4)+weg(W,H,[(51,0),(51,7)],b=4)).astype(bool)
    def as_(q): a,b,c=q; hor=abs(I[a][0]-I[b][0])>abs(I[a][1]-I[b][1]); return hor,c
    def baan(q): a,b,c=q; hor,_=as_(q); return (*sorted((I[a][0],I[b][0])),c) if hor else (*sorted((I[a][1],I[b][1])),c)
    def vm(W,H):
        m=np.zeros((H,W),bool)
        for q in BR: u,v,c=baan(q); m|=rechthoek(W,H,u,c-1,v,c+2) if as_(q)[0] else rechthoek(W,H,c-1,u,c+2,v)
        return m
    S=dict(m=(W,H),buiten='rots',seed=6,bio=['zwam'],wandk=hx('8068b8','584090','3c2c70','241850','100828'),dak=hx('281c50','201440','181038','100828','080418'),slinger=2,gras=1e9,strooi=.06,dicht=.9,
     vlak=[(0,'v',14,102,13,8),(0,'v',34,101,16,9),(0,'v',50,99,12,9),(0,'v',12,87,10,8),(0,'v',32,88,24,8),(0,'v',52,87,10,8),(0,'v',12,60,11,8),(0,'v',30,58,16,9),(0,'v',50,60,12,8),(0,'v',14,47,12,6),(0,'v',34,46,16,6),(0,'v',54,48,9,7),(0,'v',16,10,13,6),(0,'v',32,13,18,9),(0,'v',50,11,12,8),(0,'v',28,21,14,7),(0,'v',48,22,14,7),(0,'s',[(9,102),(9,112)],4),(0,'s',[(51,0),(51,9)],4)],natf=lambda W,H:~land(W,H),
     w=[[(9,110),(9,102)],[(51,8),(51,1)]],vrij=vm)
    D=Dungeon('zwammenrijk',S,dict(zuid=([(x,111) for x in range(8,13)],'Z'),noord=([(x,0) for x in range(51,55)],'N')),rand=(2,36),mens=[(12,105),(46,8),(46,103)],items=[(10,46),(11,8),(58,17),(8,85),(50,62),(8,62)],SPOOR=SPOOR,trap=[((57,48),(53,84)),((35,45),(25,105)),((23,22),(25,58)),((45,26),(45,62))])
    def vak(s,q):
        a,b,c=q; u,v,_=baan(q); hor,_=as_(q); L=land(W,H); r=[t for t in range(u,v+1) if not ((L[c,t] and L[c+1,t]) if hor else (L[t,c] and L[t,c+1]))]
        x0,x1=r[0]-1,r[-1]+1; voor=(I[a][0]<I[b][0]) if hor else (I[a][1]<I[b][1]); p=x0-1 if voor else x1+1
        if (x1-x0)%2==0: x0,x1=(x0,x1+1) if voor else (x0-1,x1)
        return ((x0,c,x1,c+1,True),(p,c)) if hor else ((c,x0,c+1,x1,False),(c,p))
    def basis(s):
        s.PLANT=[]; L=land(W,H)
        for q in BR:
            u,v,c=baan(q); hor,_=as_(q)                          # landkant van elke brug vrijhouden
            for t in range(u,v+1):
                for w in (0,1):
                    x,y=(t,c+w) if hor else (c+w,t)
                    if L[y,x] and s.k.L[y,x]>=0: s.d[y,x]=False; s.el[y,x]=3
        for q in BR:
            r,p=vak(s,q); assert p not in s.PLANT,(q,p); s.PLANT.append(p); s.solide(*p,None); s.g.at(zaaiplek(),p[0]*P,p[1]*P)
        for x,y in SPOOR: s.solide(x,y,sporenpot())
    def anders(s):
        z=s.A[0]
        for i,q in enumerate(BR):
            r,p=vak(s,q); elfenbank(z.g,*r); s.vrijzet(z,*r[:4]); s.lap(i,r[0],r[1],r[2]-r[0]+1,r[3]-r[1]+1)
            z.g.at(plantje(),p[0]*P,p[1]*P); s.lap(i,*p)
        for i,(x,y) in enumerate(SPOOR): z.b.a[y*P:y*P+P,x*P:x*P+P]=0; s.vrijzet(z,x,y,x,y); s.lap(16+i,x,y)
    D.basis,D.anders=basis,anders; D.masker=lambda st:st
    def acties(z,st):
        vrij=2+bin(st>>16).count('1')-bin(st&0xffff).count('1')
        for i,p in enumerate(D.PLANT):
            c=next(((p[0]+a,p[1]+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0)) if (p[0]+a,p[1]+b) in z),None)
            if c and (st>>i&1 or vrij): yield ('oogst' if st>>i&1 else 'plant')+BR[i][0]+BR[i][1],c,st^1<<i
        for i,(x,y) in enumerate(SPOOR):
            c=next(((x+a,y+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0)) if (x+a,y+b) in z),None)
            if c and not st>>16+i&1: yield 'spoor',c,st|1<<16+i
    D.NM={q[0]+q[1]:i for i,q in enumerate(BR)}; D.acties=acties; D.begin=(9,109); D.doelen={'noord':(51,2),**{n:(int(I[n][0]),int(I[n][1])) for n in 'dorq'}}; return D
def sporenpot():
    c=C(16,16); c.at(zwam(GDB,16,16),0,0); [c.p(x,y,GLW[0]) for x,y in ((3,3),(12,2),(8,1),(2,8),(13,7))]; return c
def sprites(uit):
    """de kar en de schots als sprite van 32x32: python3 dungeons.py sprites (schrijft graphics/fu_dungeons/)"""
    import os; os.makedirs(uit,exist_ok=True); k=C(32,32); a=kar().a; g=np.zeros((14,28,4),np.uint8)
    for y in range(14):
        for x in range(28): g[y,x]=a[1+y if y<13 else 14,min(15,x*16//28)]                      # breder dan op de kaart: je zit erin
    k.a[14:28,2:30]=g
    for n,o in (('kar',k),('schots',schots())):
        q=o.a; al=q[...,3]>0; kl=[(255,0,255)]+sorted({tuple(int(v) for v in c) for c in q[al][:,:3]}); assert len(kl)<=16,(n,len(kl)); im=Image.new('P',(32,32)); im.putpalette(sum(map(list,kl+[(0,0,0)]*(16-len(kl))),[]))
        for y in range(32):
            for x in range(32): im.putpixel((x,y),kl.index(tuple(int(v) for v in q[y,x,:3])) if al[y,x] else 0)
        im.save(f'{uit}/{n}.png',bits=4)
if __name__=='__main__':
    import sys,os
    if sys.argv[1]=='sprites': sprites(REPO+'graphics/fu_dungeons'); sys.exit()
    U=sys.argv[1]; os.makedirs(U,exist_ok=True)
    for n in sys.argv[2:] or ALLE:
        D=globals()[n]().bouw(); keur(D); D.toon(D.masker(D.start0)).save(f'{U}/{n}.png')
