"""Kaartenbouwer voor de hele regio: een plek is een korte beschrijving, de rest volgt vanzelf.
Beschrijving (dict): m=(breed,hoog) b=biome w=[wegen als puntenlijst] k=[kliflijnen, laag naar hoog] z=[water] h=[(gebouw,x,y)] u={uitgang:(kant,plek)} gr={grot:(x,lijn)}
 o=[(functie,x,y,(breed,diep))] g=aantal grasvelden i=aantal items s=aantal borden n=aantal plekken voor mensen bos=[(cx,cy,a,b)] seed na=functie(k)
Trappen komen waar een verticale weg een klif kruist, vlonders waar een weg water kruist, deuren krijgen een pad naar de dichtstbijzijnde weg.
Coördinaten in cellen van 16px. Overzicht van alle plekken: wereld.py."""
from sneeuwdorp import *
import terras,jungle,ruine,zout,centers2,centers3
from collections import deque
from functools import lru_cache
ZAND=hx('fff0c8','f8dca0','e0b880','a88058','684838'); ZPAD=hx('fff8e0','f8e8c0','e0c090','b09068','705040'); RAND_=hx('ffc090','e88860','b85848','803848','402038')
PUPAD=hx('f8ecd0','e8d0a0','c8a878','987858','584038'); MEERW=hx('e0f8f8','a8e0f0','68b8e0','4080b8','284878'); SGR=hx('ffffff','d8e8f0','a0b8c8','6880a0','384868')
GROEN=GRAS; GPAD=hx('fff0d0','f0d8a8','d0a878','a07858','684838'); JG_=jungle.JG; JW_=jungle.JW; MOD_=jungle.MODD
KRAT=hx('e8d8e0','c8b0c0','a08ca8','706080','403858'); KPAD=hx('f8e8e8','e0ccd0','b8a0b0','887088','504060'); KROTS=hx('d0a8b8','a07890','705070','483858','281c38')
HERF=hx('f0f0a8','d8d080','b0b060','788850','485040'); HBO=hx('fff0a0','f8b850','e07838','a04838','502838'); HPAD=hx('f8e8c8','e8c8a0','c09870','886850','504038')
NEV=hx('d8f0d8','a8d8b8','78b898','4c8878','2c5058'); NBO=hx('d0f0d0','80c8a8','489080','286068','183848'); NPAD=hx('f0e8d8','d8ccb8','b0a898','807c80','484858')
MOER=hx('c8d088','98a868','708050','4c6048','2c3c38'); MWAT=hx('b8d0a0','789878','506858','345048','203838'); MBO=hx('c0d078','809050','546840','344c38','1c2c28')
STR=hx('fff8d8','f8ecc0','e8d0a0','c0a080','806858'); SPD=hx('ffffff','f8f0e0','e8dcc8','c0b0a0','807068')
FEE=hx('fff0f8','f8d8f0','e8a8d8','b878b8','684878'); FPAD=hx('ffffff','fff0d8','f0d8c0','c8a8b0','806880'); FBO=hx('ffe8f8','f8a8e0','d070c0','8850a0','482868'); FWA=hx('ffffff','d8f0ff','a8d0f8','7898d8','485098')
LAVG=hx('b8a8a8','887880','605868','403c50','242438'); LPAD=hx('e8d8c8','c8b0a0','a08880','706068','403848')
WOLK=hx('ffffff','f0f8ff','d8e8ff','b0c8f0','7890c8'); LUCHTB=hx('d0f0ff','98d0f8','68b0f0','4890e0','3068b0'); WPD=hx('fff8e8','f8e8d0','e8d0c8','c0a8b8','8878a0')
SCHR=hx('e8d0b0','c8a888','a08068','705850','403438'); SPAD2=hx('d8d0c8','b8b0a8','908888','605c68','383848')
STAD_=hx('f0f0e8','d8d8d0','b8b8b8','888890','505060')
GEELG=ICHU; GROENG=BLAD
# biome: grond, gras(n,spik), pad, padsoort, klif, water, bomen, hoog gras, kleur bewegend gras, strooisel, stenen, boomdichtheid
def b_(G,PP,K,W_,bm,gr,so,st,ro,dicht=.5,pad='aarde',n=(6,5),tex=None): return dict(G=G,PP=PP,K=K,W=W_,bm=bm,gr=gr,so=so,st=st,ro=ro,dicht=dicht,pad=pad,n=n)
T_=lambda R:(lambda:[tree(1,None,R=R),tree(2,None,R=R)])
CA_=lambda:[cactus(),cactus(40,((1,14,12),),True),cactus(32,(),False)]
from zout import cactus
BIO=dict(
 puna=b_(PUNA,PUPAD,KLEI,MEERW,T_(QUE),ICHU,1,lambda:[kei(KLEI),kei(KLEI,1),bush(1),bush(2,MAG)],KLEI,.5,n=(8,5)),
 woestijn=b_(ZAND,ZPAD,RAND_,WV,CA_,ICHU,1,lambda:[kei(RAND_),kei(RAND_,1)],RAND_,.45,n=(4,6)),
 sneeuw=b_(SN,SPAD,BROTS,MEERW,lambda:[den(1)],SGR,2,lambda:[kei(BROTS),kei(BROTS,1)],BROTS,.7,n=(4,8)),
 groen=b_(GROEN,GPAD,KLEI,WV,T_(BLAD),BLAD,0,lambda:[bush(1),bush(2,MAG),bush(3,GEEL),kei(KLEI)],KLEI,.6,n=(8,3)),
 jungle=b_(JG_,MOD_,KLEI,JW_,T_(JB),BLAD,0,lambda:[jungle.varen(),bush(1),bush(2,MAG),jungle.paddo(),jungle.varen()],KLEI,1.2,n=(7,4)),
 krater=b_(KRAT,KPAD,KROTS,MEERW,lambda:[kei(KROTS,0,32,32),kei(KROTS,1,32,32)],SGR,2,lambda:[kei(KROTS),kei(KROTS,1)],KROTS,.35,n=(4,6)),
 herfst=b_(HERF,HPAD,BROTS,MEERW,T_(HBO),ICHU,1,lambda:[bush(1),kei(BROTS),kei(BROTS,1)],BROTS,.8,n=(8,4)),
 nevel=b_(NEV,NPAD,BROTS,MEERW,T_(NBO),NBO,0,lambda:[jungle.varen(),bush(1),bush(2,MAG)],BROTS,1.0,n=(8,3)),
 moeras=b_(MOER,MOD_,VULK,MWAT,T_(MBO),BLAD,0,lambda:[jungle.varen(),jungle.paddo(),bush(1)],VULK,.8,n=(8,3)),
 strand=b_(STR,SPD,KLEI,WV,lambda:[palm(1),palm(2)],BLAD,0,lambda:[bush(1),bush(2,MAG),kei(KLEI)],KLEI,.4,n=(4,6)),
 fee=b_(FEE,FPAD,BROTS,FWA,T_(FBO),FBO,0,lambda:[bush(2,MAG),bush(3,GEEL),bush(4,WIT)],BROTS,.9,n=(8,3)),
 lava=b_(LAVG,LPAD,VULK,WV,lambda:[kei(VULK,0,32,32),palm(1)],BLAD,0,lambda:[kei(VULK),kei(VULK,1),bush(1)],VULK,.4,n=(4,5)),
 gletsjer=b_(SN,SPAD,IJS,IJSW,lambda:[ijspegel(1),den(1)],SGR,2,lambda:[kei(IJS),kei(BROTS,1)],BROTS,.4,n=(4,8)),
 stad=b_(STAD_,GPAD,KLEI,WV,T_(BLAD),BLAD,0,lambda:[bush(1),bush(2,MAG)],KLEI,.35,pad='keienvol',n=(3,3)),
 wolk=b_(WOLK,WPD,WOLK,LUCHTB,lambda:[ijspegel(1)],SGR,2,lambda:[kei(WOLK),kei(WOLK,1)],WOLK,.15,n=(0,4)),
 schroot=b_(SCHR,SPAD2,VULK,MWAT,lambda:[schroot(0),schroot(1),schroot(2)],ICHU,1,lambda:[kei(ROEST),kei(IJZER,1),kei(ROEST,1)],ROEST,.9,n=(6,6)),
 ruine=b_(ruine.RG,ruine.RP,ruine.HU,hx('d8f8e8','90d8c8','50a8a0','307880','204858'),T_(ruine.NB),BLAD,0,lambda:[ruine.puin(0),ruine.puin(1),jungle.varen(),bush(1)],STEEN,1.0,pad='inca',n=(8,4)))
def steen_(b): R=BIO[b]['ro']; return [kei(R,0,32,32),kei(R,1,32,32)]
def schroot(s=0):
    """hoop oud ijzer: platen, wielen en pijpen"""
    c=C(32,32); r=random.Random(s+4)
    for i in range(16):
        y=28-i*22//16; b=14-(28-y)//2; x=16+r.randint(-b,max(-b,b-9)); R=[ROEST,IJZER,ROEST,STEEN][r.randrange(4)]; w,h=r.randint(5,10),r.randint(3,6)
        c.r(x,y-h,x+w,y,R[4]); c.r(x+1,y-h+1,x+w-1,y-1,R[1]); c.r(x+1,y-h+1,x+w-1,y-h+1,R[0]); c.r(x+w-1,y-h+2,x+w-1,y-1,R[2])
    x=(9,20,14)[s%3]
    for j in range(-5,6):
        for i in range(-5,6):
            d=math.hypot(i,j)
            if d<=5.3: c.p(x+i,24+j,IJZER[4] if d>4.4 or d<1.4 else IJZER[1] if d>3 else IJZER[3])
    return c
def gymhal(R,M,E,F,vorm='rond'):
    """gym: brede hal met uitstekende gevel, zuilen en een schild met een teken. R dak, M muur, E schild, F teken (lijst punten of functie)"""
    W,H=112,88; c=C(W,H); cx=56; y=dak(c,4,8,W-8,14,18,R,8); romp(c,6,y,W-12,82-y,M)
    for x in (18,W-27): venster(c,x,58,9,12,R,False)
    for x in (10,30,W-36,W-16): c.r(x-1,y+1,x+6,81,KALK[4]); c.r(x,y+2,x+5,80,KALK[1]); c.r(x,y+2,x+1,80,KALK[0]); c.r(x+4,y+2,x+5,80,KALK[2]); c.r(x-2,77,x+7,81,KALK[4]); c.r(x-1,78,x+6,80,KALK[1])
    gevel(c,cx,[7,11,14,16,17,18,19,19,20,20,21],14,82,12,KALK,R,E)
    for j in range(-13,14):
        for i in range(-13,14):
            d=math.hypot(i,j)
            if d<=13: c.p(cx+i,35+j,E[4] if d>12 else E[0 if i+j<0 else 2] if d>10 else F(i,j) or E[3])
    weave(c,cx-18,50,37); c.r(cx-11,57,cx+11,82,HOUT[4]); c.r(cx-10,58,cx-1,81,HOUT[1]); c.r(cx+1,58,cx+10,81,HOUT[1]); c.r(cx-10,58,cx+10,60,HOUT[3])
    ball(c,cx,70,5); c.r(cx-15,82,cx+15,83,STEEN[0]); c.r(cx-15,84,cx+15,85,STEEN[2]); c.r(cx-16,86,cx+16,86,STEEN[4]); return c
def t_vuur(i,j):
    w=6*math.sin(min(1,max(0,(j+9)/13))*2.4)**1 if -9<=j<=7 else -1; i2=i+1.6*math.sin(j*.7)
    return None if abs(i2)>w else OKER[0] if abs(i2)<w*.45 and j>0 else OKER[1] if abs(i2)<w*.7 and j>-3 else ROOD[1]
def t_gif(i,j): d=math.hypot(i,j+1); return (WIT if math.hypot(i+2,j+3)<1.6 else MAGR[1]) if d<5 else MAGR[2] if d<6.2 or math.hypot(i-5,j-6)<2.4 or math.hypot(i+6,j-5)<1.8 else None
def t_blad(i,j): a=i+j; b=i-j; return BLAD[0] if abs(a)<1 and abs(b)<14 else BLAD[1] if (b/12)**2+(a/7)**2<1 and a<0 else BLAD[2] if (b/12)**2+(a/7)**2<1 else None
def t_kever(i,j): return HOUT[4] if (abs(i)<1 and j>-4) or (abs(j+4)<1 and abs(i)<6) else (ROOD[1] if (i%5!=2 or j%5!=1) else HOUT[4]) if (i/7)**2+((j-1)/7)**2<1 and j>-4 else HOUT[3] if math.hypot(i,j+5)<4 else None
def t_ster(i,j): t=math.atan2(j,i); d=math.hypot(i,j); return GEEL if d<3.2+4.8*abs(math.cos(2*t))**6 else WIT if (i*7+j*13)%37==0 else None
def boot(R=ROOD):
    """veerboot met loopplank; onderkant = de plank"""
    c=C(96,96)
    for y in range(40,76):
        k=44-(max(0,y-58)**2)//18
        for x in range(-k,k+1): c.p(48+x,y,WIT if y<44 else R[1 if x<0 else 2] if y<50 else HOUT[1 if x<-k*.3 else 2 if x<k*.6 else 3] if y%6 else HOUT[3])
    c.r(24,18,72,44,KALK[4]); c.r(25,19,71,43,KALK[1]); c.r(25,19,71,22,R[1]); c.r(25,23,71,23,R[3]); c.r(66,24,71,43,KALK[2])
    for x in (29,57): venster(c,x,27,9,8,BLW,False)
    c.r(54,2,63,18,IJZER[4]); c.r(55,3,58,17,IJZER[1]); c.r(59,3,62,17,IJZER[2]); c.r(55,5,62,8,R[1])
    c.outline(HOUT[4]); c.r(41,26,55,44,HOUT[4]); c.r(42,27,54,44,GLAS[3])
    for y in range(44,94): c.r(41,y,55,y,HOUT[4] if y%6==5 else PLANK[1]); c.p(41,y,HOUT[4]); c.p(55,y,HOUT[4]); c.p(42,y,PLANK[0])
    c.r(41,94,55,94,HOUT[4]); return c
def tempel(R=STEEN,O=TURK):
    """trappiramide met een tempeltje erop"""
    W,H=160,144; c=C(W,H); cx=80; t=PIRCA
    for q,(b,y0,h) in enumerate(((74,104,34),(56,78,34),(38,52,34))):
        for y in range(y0,y0+h):
            k=b+(y-y0)//8
            for x in range(-k,k+1): z=0 if y<y0+3 else 1 if y<y0+10 else min(4,t[y%32,(x+80)%32]+(1 if x>k*.6 else 0)); c.p(cx+x,y,R[z])
        c.r(cx-b-1,y0-1,cx+b+1,y0-1,R[4])
    romp(c,cx-24,24,48,30,R,4,False); y=dak(c,cx-28,6,56,8,12,O,8); c.r(cx-7,34,cx+7,54,R[4]); c.r(cx-6,35,cx+6,54,ZWART)
    for y in range(54,138): z=(y%5); c.r(cx-14,y,cx+14,y,R[0 if z<2 else 1 if z<3 else 2 if z<4 else 4])
    for s in (-1,1): c.r(cx+s*16-2,52,cx+s*16+2,138,R[4]); c.r(cx+s*16-1,53,cx+s*16+1,137,R[1])
    c.r(cx-9,116,cx+9,138,R[4]); c.r(cx-7,118,cx+7,138,ZWART); c.outline(R[4]); return c
def leaguepoort():
    """paleis van de League: tempel met goud"""
    return tempel(KALK,OKER)
def toren(R=IJZER,L=ROOD,h=112):
    """fabrieksschoorsteen / koeltoren"""
    c=C(48,h)
    for y in range(6,h-4):
        v=(y-6)/(h-10); k=int(14+8*(v-.35)**2*2.2)
        for x in range(-k,k+1): u=x/k; c.p(24+x,y,(L if 12<y<26 or 38<y<46 else R)[0 if u<-.55 else 1 if u<.1 else 2 if u<.65 else 3])
    for x in range(-15,16):
        for y in range(-4,5):
            if (x/15)**2+(y/4)**2<1: c.p(24+x,7+y,R[4])
    c.outline(R[4]); return c
def fabriek():
    W,H=160,112; c=C(W,H); romp(c,6,52,148,54,IJZER,6); y=0
    for i in range(4):
        x=8+i*36
        for j in range(30): c.r(x,24+j,x+35-j//3 if 0 else x+35,24+j,IJZER[1] if j>6 else ROEST[1]); 
        c.r(x,24,x+35,25,IJZER[0]); c.r(x+34,24,x+35,53,IJZER[3]); c.r(x+6,33,x+28,46,GLAS[4]); c.r(x+7,34,x+27,45,GLAS[2]); c.r(x+7,34,x+16,39,GLAS[1])
    for x in (16,42,106,132): c.r(x-1,66,x+12,80,IJZER[4]); c.r(x,67,x+11,79,GLAS[3]); c.r(x,67,x+5,72,GLAS[1])
    for x in range(8,153,8): c.r(x,96,x+3,101,GEEL); c.r(x+4,96,x+7,101,ZWART)
    c.outline(IJZER[4]); ingang(c,80,105,12,24); return c
def reuzenbloem(R=ROZE,n=6,g=64):
    """bloem zo groot als een boom"""
    c=C(g,g+16); m=g//2; c.r(m-3,m,m+3,g+12,BLAD[4]); c.r(m-2,m,m+2,g+11,BLAD[2]); c.r(m-2,m,m-1,g+11,BLAD[1])
    for a in range(n):
        t=a*6.283/n-1.57; X,Y=m+math.cos(t)*g*.27,m+math.sin(t)*g*.25; q=g*.2
        for j in range(int(-q),int(q)+1):
            for i in range(int(-q),int(q)+1):
                d=math.hypot(i,j)
                if d<=q: c.p(int(X+i),int(Y+j),R[4] if d>q-1.2 else R[0] if i+j<-q*.4 else R[1] if i+j<q*.5 else R[2])
    for j in range(-g//7,g//7+1):
        for i in range(-g//7,g//7+1):
            d=math.hypot(i,j)
            if d<=g/7: c.p(m+i,m+j,OKER[4] if d>g/7-1.3 else OKER[0 if i+j<0 else 1 if (i+j)%3 else 2])
    c.outline(R[4]); return c
def reuzenpaddo(R=ROOD):
    c=C(64,64); c.r(23,34,40,60,KALK[4]); c.r(24,34,39,59,KALK[1]); c.r(24,34,28,59,KALK[0]); c.r(36,34,39,59,KALK[2])
    for y in range(2,40):
        for x in range(-30,31):
            v=(y-38)/36
            if (x/30)**2+v*v<=1 and y<34+4*(1-(x/30)**2): t=0 if x<-6 and y<16 else 1 if x<10 else 2; st=any(math.hypot(x-a,(y-b)*1.2)<q for a,b,q in ((-12,16,6),(8,12,5),(20,24,5),(-2,28,4),(-22,29,4))); c.p(32+x,y,KALK[0 if x<6 else 1] if st else R[t+(1 if y>31 else 0)])
    c.outline(R[4]); return c
def glitch(s=0,W=32,H=48):
    """blok kapotte tegels"""
    c=C(W,H); r=random.Random(s); K=[MAGR,TURK,GLAS,IJZER,OKER]
    for y in range(0,H,8):
        for x in range(0,W,8):
            if r.random()<.12: continue
            R=K[r.randrange(5)]; q=r.randrange(4)
            for j in range(8):
                for i in range(8): c.p(x+i,y+j,R[[(i+j)%2*4,1 if i<4 else 3,(j%3)+1,(i*j)%5][q]])
    return c
def wrakken(): return zout.locwrak()
def obelisk(R=KEI):
    c=C(32,80)
    for y in range(4,74):
        k=5+(y-4)//11
        for x in range(-k,k+1): c.p(16+x,y,R[0 if x<-k+2 else 1 if x<1 else 2 if x<k-1 else 3])
        if y%12==0: c.r(16-k+2,y,16+k-2,y,R[3])
    for i in range(4): c.r(16-i,i+1,16+i,i+1,R[0])
    c.outline(R[4]); return c
def schotel():
    """radiotelescoop"""
    c=C(80,80); c.r(34,48,46,74,IJZER[4]); c.r(35,48,45,73,KALK[1]); c.r(42,48,45,73,KALK[3]); c.r(26,70,54,76,KALK[4]); c.r(27,71,53,75,KALK[2])
    for y in range(-26,27):
        for x in range(-34,35):
            a=(x*.8+y*.6); b=(-x*.6+y*.8); d=(a/34)**2+(b/20)**2
            if d<=1: c.p(40+x,30+y,WIT if d>.86 else KALK[1 if b<-4 else 2 if b<8 else 3] if int(a+99)%12 else KALK[3])
    c.r(39,6,41,30,IJZER[3]); c.r(36,4,44,9,ROOD[4]); c.r(37,5,43,8,ROOD[1]); c.outline(IJZER[4]); return c
def bol_():
    """steen in een krater: meteoriet met gloed"""
    c=C(64,56)
    for y in range(-20,21):
        for x in range(-26,27):
            q=(x/26)**2+(y/20)**2+.08*math.sin(x*.5)+.06*math.cos(y*.7+x*.2)
            if q<=1: n=(x*3+y*5)%17; c.p(32+x,30+y,KROTS[1 if x+y<-14 else 2 if x+y<12 else 3] if not(abs((x+y*2)%23)<2 and q<.8) else MAGR[1])
    c.outline(KROTS[4]); return c
# ---- gebouwen: naam -> tekening (één keer gemaakt), diepte
def gb(f): return lru_cache(None)(f)
HUTG=hx('fff0b8','f8e8a0','e0c070','b89048','483028')
GEB=dict(
 pc_missie=lambda:missie(),pc_hoog=lambda:hoogland(),pc_paal=lambda:afwerk(centers3.paal()),pc_stad=lambda:afwerk(centers2.stad()),pc_dorp=lambda:afwerk(centers2.dorp()),pc_koepel=lambda:afwerk(centers2.koepel()),pc_sneeuw=lambda:afwerk(sneeuw()),
 mart=lambda:bescherm(koloniaal(BLW,KALK,BLW,mart=True)),mart_steen=lambda:steenhuis(BLW,mart=True),mart_hut=lambda:jungle.hut(RIET,HUTG,BLW,mart=True),mart_sneeuw=lambda:chalet(BLW,True),
 k_rood=lambda:koloniaal(TEJA,KALK,TURK),k_blauw=lambda:koloniaal(TEJA,BLW,ROOD),k_geel=lambda:koloniaal(TEJA,OKER,TURK,True),k_roze=lambda:koloniaal(TEJA,ROZE,BLW),k_turk=lambda:koloniaal(TEJA,TURK,ROOD,True),k_wit=lambda:koloniaal(BLW,KALK,BLW),
 steen=lambda:steenhuis(TURK),steen2=lambda:steenhuis(ROOD),steen3=lambda:steenhuis(OKER),
 adobe=lambda:bergwoning(ADOBE_,TURK,dak_='luik'),adobe2=lambda:bergwoning(ADOBE_,ROOD,2,dak_='was'),adobe3=lambda:bergwoning(KALK,BLW),flat=lambda:bergwoning(KALK,TURK,2,dak_='was'),flat2=lambda:bergwoning(ROZE,BLW,2,dak_='luik'),flat3=lambda:bergwoning(OKER,ROOD,2),
 hut=lambda:jungle.hut(BLAD,jungle.LICHT,ROOD),hut2=lambda:jungle.hut(RIET,HUTG,TURK),maloca=lambda:jungle.maloca(),
 chalet=lambda:chalet(TURK),chalet2=lambda:chalet(ROOD),wagon=lambda:zout.zijwagon(BLW,W=112,L=OKER,seed=3),kop=lambda:zout.kopwagon(OKER,TURK),station=lambda:zout.station(),
 g_vuur=lambda:gymhal(TEJA,ADOBE_,OKER,t_vuur),g_gif=lambda:gymhal(MAGR,STEEN,MAGR,t_gif),g_kever=lambda:gymhal(BLAD,OKER,BLAD,t_kever),g_blad=lambda:gymhal(TURK,KALK,TURK,t_blad),g_ster=lambda:gymhal(IJZER,KROTS,BLW,t_ster),g_draak=lambda:terras.drakengym(),
 boot=lambda:boot(),fabriek=lambda:fabriek(),tempel=lambda:tempel(),league=lambda:leaguepoort(),huacasa=lambda:ruine.huacasa())
ADOBE_=hx('ffd8b0','e8a878','c88060','905048','502c38')
_G={}
def geb(n):
    if n not in _G: _G[n]=GEB[n]()
    return _G[n]
DUNGEON=('fabriek','tempel','league','boot')                     # deuren die naar een andere kaart gaan
# ---- de bouwer
def kruisingen(wegen,l):
    uit=[]
    for pts in wegen:
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            if x0==x1 and min(y0,y1)<l[x0] and max(y0,y1)>=l[x0]: uit.append(x0)
    return sorted(set(uit))
def plek(S,naam):
    W,H=S['m']; B=BIO[S['b']]; r=random.Random(S.get('seed',7)); G,PP=B['G'],B['PP']; k=Kaart(W,H,naam); k.ramps=[G,PP,B['W']]; leegm=np.zeros((H,W),bool)
    k.gras(np.ones((k.ph,k.pw),bool),G,*B['n']); wegen=[list(q) for q in S['w']]
    # kliffen: vlak waar een weg eroverheen gaat
    ls=[]; trap=[]
    for pts in S.get('k',()):
        l=lijn(W,pts); xs=kruisingen(wegen,l); l=lijn(W,pts,[(x,x+1) for x in xs]); ls.append(l)
    for i in range(len(ls)-2,-1,-1): ls[i]=np.maximum(ls[i],ls[i+1])
    for i,l in enumerate(ls):
        for x in kruisingen(wegen,l):
            if l[x]>1 and not any(l[x]==ls[j][x] for j in range(i)): trap.append((x,int(l[x])))
    wand=leegm.copy()
    for l in ls:
        for x in range(W):
            for q in (0,1):
                if 0<=l[x]-q<H: wand[l[x]-q,x]=True
    p=weg(W,H,*wegen); 
    for cx,cy,a,b in S.get('plein',()): p|=vlek(W,H,cx,cy,a,b,5,.12)
    door(p,*trap)
    tc=leegm.copy()
    for x,y in trap: tc[y-1:y+1,x:x+2]=True
    if (p&wand&~tc).any(): raise SystemExit(f'{naam}: weg kruist klif schuin bij {[(int(x),int(y)) for y,x in zip(*np.nonzero(p&wand&~tc))][:6]}')
    # water
    nat=leegm.copy()
    for q in S.get('z',()):
        if q[0]=='zee':                                         # ('zee','Z',[(x,y)..]) alles voorbij de lijn
            kant,pts=q[1:]
            if kant in 'ZN': l=lijn(W,pts); nat|=(np.arange(H)[:,None]>l[None]) if kant=='Z' else (np.arange(H)[:,None]<l[None])
            else:
                l=np.round(np.interp(np.arange(H),[b for a,b in pts],[a for a,b in pts])); nat|=(np.arange(W)[None]<l[:,None]) if kant=='W' else (np.arange(W)[None]>l[:,None])
        elif q[0]=='rivier': m=weg(W,H,q[1],b=q[2]); nat|=m
        elif q[0]=='al': nat[:]=True
        else: nat|=vlek(W,H,*q[:4],seed=len(naam)+int(q[0]),ruw=.22)
    for e in S.get('eil',()): nat&=~vlek(W,H,*e,seed=3,ruw=.25)
    nat=schoon(nat); brug=p&nat
    if not S.get('brug'): nat&=~weg(W,H,*wegen,b=3); nat&=~p; brug=leegm.copy(); nat=schoon(nat)
    ww=nat&wand; near=wand.copy(); near[1:]|=wand[:-1]; near[:-1]|=wand[1:]
    if S.get('val'): waterwand=nat&wand
    else: nat&=~near; waterwand=leegm.copy(); nat=schoon(nat)
    brug=p&nat
    akk=leegm.copy()
    for x0,y0,x1,y1,s_ in S.get('akker',()): akk[y0:y1+1,x0:x1+1]=True
    # gebouwen: dichtstbijzijnde vrije plek
    bez=wand|nat|p; bez[:, :1]=True; niv=sum((np.arange(H)[:,None]<=l[None]).astype(int) for l in ls) if ls else np.zeros((H,W),int)
    huizen=[]; extra=leegm.copy(); reserve=akk&~(p|wand|nat)
    def zoek(o,x,y,deur=True):
        w=(o.w+15)//16; h=(o.h+7)//16; best=None
        for dy in range(-9,10):
            for dx in range(-9,10):
                X,Y=x+dx,y+dy
                if X<1 or X+w>W-1 or Y-h<0 or Y+2>=H: continue
                if (bez|reserve)[Y-h+1:Y+1,X:X+w+(o.w%32>0)].any() or (wand|nat|reserve)[Y+1:Y+2,X:X+w].any(): continue
                if len(set(niv[Y-1:Y+2,X:X+w].ravel()))>1: continue
                c=abs(dx)+abs(dy)*1.3
                if best is None or c<best[0]: best=(c,X,Y)
        if not best: raise SystemExit(f'{naam}: geen plek voor gebouw bij {x},{y}')
        return best[1:]+(w,h)
    def pad_naar(x,y):
        """kortste verbinding met de weg"""
        van={(x,y):None}; q=deque([(x,y)]); blok=wand|nat|reserve
        while q:
            c=q.popleft()
            if p[c[1],c[0]]:
                while c: extra[c[1],c[0]]=True; c=van[c]
                return True
            for a,b in ((0,1),(-1,0),(1,0),(0,-1)):
                n=(c[0]+a,c[1]+b)
                if n in van or not(0<=n[0]<W and 0<=n[1]<H) or blok[n[1],n[0]]: continue
                van[n]=c; q.append(n)
        return False
    for q in S.get('h',()):
        o=geb(q[0]); X,Y,w,h=zoek(o,q[1],q[2]) if q[0]!='boot' else (q[1],q[2],6,6); reserve[max(0,Y-h+1):Y+1,X:X+w]=True; huizen.append((q[0],o,X,Y,w,h))
    for n,o,X,Y,w,h in huizen:
        if n!='boot' and not pad_naar(X+w//2,Y+1): raise SystemExit(f'{naam}: deur van {n} op {X},{Y} heeft geen weg')
    ob=[]
    for q in S.get('o',()):
        f,x,y,d=q[:4]; o=f(); 
        if len(q)<5: X,Y,w,h=zoek(o,x,y)
        else: X,Y,w,h=x,y,(o.w+15)//16,(o.h+7)//16
        reserve[max(0,Y-min(h,d[1]+1)+1):Y+1,X:X+w]=True; ob.append((o,X,Y,d))
    grot={}
    for n,(x,i) in S.get('gr',{}).items():
        l=ls[i]; y=int(l[x]); l0=[int(l[x+q]) for q in (-1,0,1)]
        if len(set(l0))>1:                                      # rand recht maken waar de grot komt
            raise SystemExit(f'{naam}: grot {n} op scheve klif {l0}')
        grot[n]=(x,y)
        if not pad_naar(x,y+1): raise SystemExit(f'{naam}: grot {n} zonder weg')
    e2=extra.copy()
    for y,x in zip(*np.nonzero(extra)):                         # tweede cel breed waar ruimte is
        for a in (x-1,x+1):
            if 0<=a<W and not(wand|nat|reserve)[y,a]: e2[y,a]=True; break
    p=(p|e2)&~(nat&~brug); land=p&~brug
    # tekenen
    k.pad(land|brug,PP,G,B['pad'],) ; pm=rond(p)
    if nat.any():
        wm=rond(nat); oev=(sh(wm,3,0)|sh(wm,-3,0)|sh(wm,0,3)|sh(wm,0,-3)|sh(wm,2,2)|sh(wm,-2,2)|sh(wm,2,-2)|sh(wm,-2,-2))&~wm; k.zet(oev,PP[1]); k.water(wm,B['W'],True,5); k.dicht|=nat; k._vrij=wm|pm
    else: k._vrij=pm
    if S.get('voor'): S['voor'](k)
    mask=[onder(W,H,l) for l in ls]
    if S['b'] in('wolk',): klifset(k,mask,B['K'],zachttex(),G,k._vrij)
    elif 'kk' in S:
        for m_,R in zip(mask,S['kk']): klifset(k,[m_],R,ROTS,G,k._vrij)
    else: klifset(k,mask,B['K'],ROTS if S['b']!='ruine' else PIRCA,G,k._vrij,S['b']=='ruine')
    if waterwand.any():
        for l in ls:
            xs=[x for x in range(W) if 0<=l[x]<H and nat[l[x],x] and nat[min(H-1,l[x]+1),x]]
            while xs:
                a=xs[0]; b=a
                while b+1 in xs and l[b+1]==l[a]: b+=1
                terras.val(k,a*P,(b+1)*P,(l[a]-1)*P-2,36,B['W']); xs=[x for x in xs if x>b]
        k.dicht|=nat
    for x,y in trap: k.stairs(x,y-1,2,B['K'] if S['b'] not in('ruine','wolk') else STEEN)
    if brug.any(): k.nat[:]&=~np.kron(brug,np.ones((P,P),bool)); jungle.vlonder(k,brug); k.niv[brug]=niv[brug]; k.bezet|=brug
    for n,(x,y) in grot.items(): k.zetob(grotmond(B['K'] if S['b']!='sneeuw' else BROTS),x-1,y,None,(3,2)); k.dicht[y,x]=False
    k.grot2=grot; k.gebouwen=[]
    for n,o,X,Y,w,h in huizen:
        dpt=min(5,max(3,(o.h-24)//16)); k.zetob(o,X,Y,'gebouw' if n not in('boot','pc_paal') and not n.startswith('hut') and n!='mart_hut' else None,(w,dpt) if n!='boot' else (w,5),deur=X+w//2,dx=0); k.gebouwen.append((n,X+w//2,Y))
    for o,X,Y,d in ob:
        k.zetob(o,X,Y,'rond' if o.w<=64 else 'gebouw',d if d[0] else None)
    for x0,y0,x1,y1,s_ in S.get('akker',()):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if not(k.dicht[y,x] or k.bezet[y,x] or p[y,x]): k.zetob(terras.gewas(s_),x,y,None); k.dicht[y,x]=True
    # borden bij de uitgangen, items ver van de weg
    k.houd=[]; los=~(wand|nat|p|reserve); los[:2]=False
    def dichtbij(m,x,y):
        c=sorted(((abs(a-x)+abs(b-y),a,b) for b,a in zip(*np.nonzero(m))))
        return c[0][1:]
    u=S.get('u',{}); C_={'W':lambda q:[(0,q),(0,q+1)],'O':lambda q:[(W-1,q),(W-1,q+1)],'N':lambda q:[(q,0),(q+1,0)],'Z':lambda q:[(q,H-1),(q+1,H-1)]}
    k.uitgang={n:(C_[z](q),{'W':'MB_WEST_ARROW_WARP','O':'MB_EAST_ARROW_WARP','N':'MB_NORTH_ARROW_WARP','Z':'MB_SOUTH_ARROW_WARP'}[z]) for n,(z,q) in u.items()}
    for n,(cs,s) in k.uitgang.items():
        for c in cs: assert p[c[1],c[0]],(naam,'uitgang ligt niet op een weg',n,c)
    rnd=los.copy(); rnd[:,:2]=rnd[:,-2:]=False; rnd[-2:]=False; naast=np.zeros_like(p); naast[1:]|=p[:-1]; naast[:-1]|=p[1:]; naast[:,1:]|=p[:,:-1]; naast[:,:-1]|=p[:,1:]
    for n,(cs,s) in list(k.uitgang.items())[:S.get('s',len(u))]:
        x,y=cs[0]; q={'W':(4,y-1),'O':(W-5,y-1),'N':(x-1,4),'Z':(x-1,H-4)}[u[n][0]]; m=rnd&naast&~k.bezet; X,Y=dichtbij(m,*q); k.zetob(bordje(),X,Y,None,(1,1)); los[Y,X]=False; rnd[max(0,Y-1):Y+2,max(0,X-1):X+2]=False
    d=np.full((H,W),99.); yy,xx=np.mgrid[0:H,0:W]; py,px=np.nonzero(p)
    for y in range(H):
        for x in range(W): d[y,x]=np.min(np.abs(py-y)+np.abs(px-x))
    ber=k.bereik(tuple(k.uitgang[next(iter(k.uitgang))][0][0]) if k.uitgang else S['start']); bm=leegm.copy()
    for x,y in ber: bm[y,x]=True
    vast=list(S.get('it',())); n=S.get('i',2)-len(vast); k.vindplek=vast[:]; cand=rnd&bm&~k.bezet&~k.trap
    for _ in range(max(0,n)):
        w_=np.where(cand,np.minimum(d,9)+np.array([[r.random()*2 for x in range(W)] for y in range(H)]),-1)
        for a,b in k.vindplek: w_-=np.where(np.abs(xx-a)+np.abs(yy-b)<14,8,0)
        y,x=np.unravel_index(int(w_.argmax()),w_.shape); k.vindplek.append((int(x),int(y)))
    for x,y in k.vindplek: k.zetob(item(),x,y,None,(1,1)); k.houd.append((x,y))
    for x,y in ((a,b) for cs,_ in k.uitgang.values() for a,b in cs[:1]): k.houd.append((x,y))
    # plekken voor mensen: naast de weg, verspreid
    k.mens=[]; m=rnd&naast&bm&~k.bezet; cs=[(int(x),int(y)) for y,x in zip(*np.nonzero(m)) if 5<x<W-5 and 4<y<H-4]; r.shuffle(cs)
    for _ in range(S.get('n',4)):
        if not cs: break
        x,y=max(cs[:160],key=lambda c:min([abs(c[0]-a)+abs(c[1]-b) for a,b in k.mens+[q[1:] for q in k.gebouwen if 0]] or [r.random()*9])); k.mens.append((x,y)); cs=[c for c in cs if abs(c[0]-x)+abs(c[1]-y)>4]
    k.houd+=k.mens
    # begroeiing
    BM=B['bm'](); verb=p|nat
    for cx,cy,a,b in S.get('bos',()): m=vlek(W,H,cx,cy,a,b,int(cx),.3)&leeg(k,verb); bosrand(k,m,BM[:1]) if S['b']!='woestijn' else bomen(k,verb,[(x,y) for y,x in zip(*np.nonzero(m)) if (x+y)%3==0],BM)
    ro=steen_(S['b']); pts=[(r.randrange(W-1),r.randrange(2,H)) for _ in range(int(W*H*.045*B['dicht']*S.get('boom',1)))]
    bomen(k,verb,pts,BM); bomen(k,verb,[(r.randrange(W-1),r.randrange(2,H)) for _ in range(W*H//130)],ro)
    gm=leegm.copy(); ruimte=[(int(x),int(y)) for y,x in zip(*np.nonzero(bm&(d>2)&(d<6)))]; k.graspl=[]
    for q in range(S.get('g',0)):
        for _ in range(60):
            if not ruimte: break
            x,y=ruimte[r.randrange(len(ruimte))]
            if all(abs(x-a)+abs(y-b)*1.5>11 for a,b in k.graspl): k.graspl.append((x,y)); gm|=vlek(W,H,x,y,r.uniform(3,5.5),r.uniform(1.6,3),q+3,.3); break
    gm&=~reserve; near=nat.copy()
    for s_ in ((0,1),(0,-1)): near|=np.roll(nat,s_[1],1)
    grasveld(k,gm,verb|near,pol(B['gr']),B['so']); strooi(k,verb,B['st'](),S.get('strooi',.045),S.get('seed',7))
    if S.get('na'): S['na'](k)
    k.extra=[c for cs,_ in k.uitgang.values() for c in cs[:1]]; k.p=p; return k
def zachttex():
    t=np.ones((32,32),int); t[:3]=0; t[12:]=2; return t
def schets(k):
    """snel beeld zonder compileren"""
    k.leg(); a=k.g.a.copy(); m=k.b.a[...,3]>0; a[m]=k.b.a[m]; return Image.fromarray(a).convert('RGB')
