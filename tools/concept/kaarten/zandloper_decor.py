"""Inrichting van gymzaal De Zandloper (zandloper.py): een zoutmijn. Alles wat staat is een volume met bovenvlak, voorkant en rand, in de bouw van binnen.py.
Vel met alle voorwerpen: python3 -B zandloper_decor.py uit.png"""
import sys
from gyms import *
import binnen as bn
from binnen import V,rij,nerf,METAAL,LICHTH,DONKERH
RAND=bn.ZWARTM[4]; DIEP=(48,40,64,255); GBUIS=hx('f8ffff','c8f0f8','90d0e8','5890b8','305070')
ZAND_=hx('fff4c0','f8dc88','e8b860','b88048','704838')
VORM=[(hx('ffb0a0','f05048','c03038','802038','401828'),'driehoek'),(hx('a8f8f0','38c8c0','2090a0','206078','183048'),'rond'),(hx('d8b8ff','a878e8','7850b8','503080','281848'),'blok')]
JUTE=hx('f8e0b0','e0c088','c0a070','886848','483038'); KOPER=hx('ffe0b0','e8a060','b86840','783c38','402030'); KRISTAL=bn.ZT
mid=lambda t,l,n=1:np.abs(t%l-l/2)<n
# ---------------------------------------------------------------- de puzzel
def teken7(c,x,y,p):
    """vormteken van de stop, 7x7 met het midden op (x,y): kleur en vorm, licht linksboven en donker rechtsonder"""
    R,v=VORM[p]; F=dict(driehoek=('...1...','...1...','..112..','..122..','.11222.','.12222.','1122222'),rond=('..111..','.10112.','1011122','1111122','1111222','.11222.','..222..'),blok=('0000001','0111112','0111112','0111112','0111112','0111112','1222222'))[v]
    for j,q in enumerate(F):
        for i,k in enumerate(q): k!='.' and c.p(x-3+i,y-3+j,R[int(k)])
def plaatje(c,x,y,p):
    """bordje van 13x9 met het vormteken: donkere rand, lichte steen"""
    c.r(x-6,y-4,x+6,y+4,RAND); c.r(x-5,y-4,x+5,y+4,STEEN[0]); [c.p(x+i,y+j,RAND) for i in(-5,5) for j in(-4,4)]; teken7(c,x,y,p)
def binnen_(X,Y,wand=False): return X+5,X+26,Y if wand else Y+4,Y+20      # binnenvlak van een bak: alleen hier mag zand liggen
def duin(w,h,st):
    """zandduin die het hele vak van w x h vult: brede lage rug, een kam die naar voren slingert met links de lichte en rechts de schaduwkant, voet die uitloopt tot de rand. st 1 laag, 2 vol.
    Geeft (tinten 0..3 van ZAND_, masker van de rug zelf); nooit een donkere omtrek"""
    cx,cy,top=w*.5,h-5.6,(4.2,9)[st-1]; rx,ry=w/2+1,6.4
    def H(x,y):
        i,j=x-cx,y-cy; r=np.hypot(i/rx,j/ry)*(1+.05*np.sin(np.arctan2(j/ry,i/rx)*3+.6)); return top*((np.cos(min(r,1)*np.pi)+1)/2)**.75 if r<1 else 0
    t=np.full((h,w),2); m=np.zeros((h,w),bool)
    for j in range(h):
        for i in range(w):
            z=next((z for z in np.arange(top*1.1,.05,-.05) if H(i+.5,j+.5+z)>=z),0); q=z/top; diep=j+z; kam=cx+.6+2.6*math.sin((1-q)*2.6)+(1-q)*1.5
            if z<=.35:                                          # voet: vlak zand, iets donkerder achteraan
                t[j,i]=3 if j<1 or (j+round(1.1*math.sin(i*.6)))%5==1 and i%8 not in(2,3,4) and j<h-6 else 2; continue
            m[j,i]=True; d=i+.5-kam; rib=(z+.5*math.sin(i*.55))%2.6<.55 and .12<q<.75 and i%7 not in(0,1)
            t[j,i]=(0 if q>.3 and d>-2.6-3*q else 1)+rib if d<0 else 3 if q>.16 else 2
    t[-1]=np.maximum(t[-1],2)
    return t,m
def bak(c,X,Y,st,p,boven,ZTEX,wand=False):
    """zandbak van 32x32 in de vloer: dikke stenen rand met een voorkant. st -2 kuil, -1 half leeg, 0 vlak (loopbaar), 1 en 2 een ronde hoop. wand = staat tegen de muur, zonder achterrand, de straal van straal() loopt erin door en verdwijnt achter de duin.
    Geeft (rand, zand) als lijsten van pixels, voor de overlapcontrole."""
    S=STEEN; W_=hx('c88860','a06850','704848','402838') if boven else hx('a07060','805058','583c48','302038'); x0,x1,y0,y1=binnen_(X,Y,wand); Z=set()
    c.r(X,Y,X+31,Y+31,RAND); c.r(X+1,Y+1,X+30,Y+25,S[1]); c.r(X+1,Y+1,X+30,Y+1,S[0]); c.r(X+1,Y+1,X+1,Y+25,S[0]); c.r(X+30,Y+2,X+30,Y+25,S[2])
    if not wand: [(c.r(X+i,Y+1,X+i,Y+2,S[2]),c.r(X+i+1,Y+1,X+i+1,Y+2,S[0])) for i in (9,20)]
    for j in (9,17): c.r(X+1,Y+j,X+3,Y+j,S[2]); c.r(X+28,Y+j,X+30,Y+j,S[2]); c.r(X+2,Y+j+1,X+3,Y+j+1,S[0]); c.r(X+28,Y+j+1,X+29,Y+j+1,S[0])
    c.r(X+1,Y+22,X+30,Y+22,S[0]); c.r(X+1,Y+26,X+30,Y+30,S[2]); c.r(X+1,Y+26,X+30,Y+26,S[3]); c.r(X+1,Y+30,X+30,Y+30,S[3]); [c.r(X+i,Y+27,X+i,Y+30,S[3]) for i in (7,24)]
    c.r(x0-1,max(Y,y0-1),x1+1,y1+1,RAND); d={-2:11,-1:6}.get(st,1); hp,rug=duin(x1-x0+1,y1-y0+1,st) if st>0 else (None,None)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            i,j=x-x0,y-y0
            if st>0: k=ZAND_[straaltint(i-9,y) if wand and 9<=i<=12 and not rug[:j+1,i].any() else hp[j,i]]; Z.add((x,y))
            elif j<d: k=ZAND_[3] if d<3 else W_[0] if j==0 else W_[2 if j<7 else 3] if j%5==4 or (i+(j//5)*4)%9==8 else W_[2 if d>8 and j>6 else 1]
            elif st==-2: k=W_[3] if j<d+2 or i<2 or i>19 else ZWART
            else: e=st==-1; t=ZTEX[y%16,x%16]+e; t=max(t,2+e) if j<d+2 or i==0 else t; k=ZAND_[min(3,t)]; Z.add((x,y))
            c.p(x,y,k)
    if st==-2:
        for i,j in ((4,14),(5,14),(5,13),(13,15),(14,15),(16,14)): c.p(x0+i,y0+j,ZAND_[3]); Z.add((x0+i,y0+j))
    p is None or plaatje(c,X+16,Y+26,p); assert all(x0<=x<=x1 and y0<=y<=y1 for x,y in Z)
    return Z
def straaltint(i,y): return 2 if i in(0,3) else 0 if (y+3*i)%11<6 else 1   # zandstraal van 4 breed
def hendel(p,om):
    """trekmachine: stenen voet, ijzeren huis met de steen van de stop, koperen zijkant en een grote hefboom; om = al overgehaald"""
    R=VORM[p][0]; v=V(14,11,25); v.doos(0,14,0,11,0,4,STEEN,lambda q:np.where((q.ny>.6)&(rij(q.x)%6==0),.9,0)); v.doos(1,13,1,9.5,4,14,METAAL,lambda q:np.where((q.ny>.6)&((rij(q.z)==5)|(rij(q.z)==12)),.9,0)); v.doos(3,11,2,8,14,16,KOPER)
    x=11.4 if om else 2.6; z=17 if om else 21; v.buis([(7,5,15),(x,5,z)],1.5,HOUT); v.bol(x,5,z+1,2.5,2.3,2.5,R)
    c=v.af(slag=12); c.r(3,c.h-14,13,c.h-6,STEEN[0]); teken7(c,8,c.h-10,p); return c
def zandlift():
    """emmer zand aan een katrol in een houten raam op een blauwe kast met een witte pijl omhoog: overal gelijk, zodat je hem herkent"""
    B=[GBUIS[i] for i in(2,3,3,4)]+[DIEP]; v=V(14,7,22); v.doos(0,14,0,7,0,8,B)
    for x in (0,12): v.doos(x,x+2,2,5,8,20,HOUT)
    v.doos(0,14,1,5,19,22,HOUT,nerf); v.buis([(7,4,19),(7,4,16)],.7,JUTE); v.cil(7,4,4,2.6,9,14,[STEEN[i] for i in(1,2,3,3,4)]); v.cil(7,4,3.4,1.8,14,14.6,ZAND_[1:]+[ZAND_[4]]); v.bol(7,4,14,3.2,1.6,2.4,ZAND_)
    c=v.af(slag=10); y=c.h-8
    for j,(a,b) in enumerate(((0,0),(1,1),(2,2),(3,3),(1,1),(1,1))): c.r(8-a-1,y+j,8+b,y+j,STEEN[0])
    return c
def laddergat():
    """open schacht in de vloer: lage stenen rand, zwart gat, en een ladder die boven de rand uitsteekt en in het donker verdwijnt"""
    c=C(16,16); S=STEEN; H_=HOUT; c.r(0,4,15,15,RAND); c.r(1,5,14,14,S[1]); c.r(1,5,14,5,S[0]); c.r(1,13,14,14,S[2]); c.r(1,12,14,12,S[0]); c.r(2,6,13,11,RAND)
    for x in (4,10): c.r(x-1,0,x+2,5,RAND); c.r(x,1,x,8,H_[0]); c.r(x+1,1,x+1,8,H_[2]); c.r(x,9,x+1,10,H_[3])
    for y,k in ((2,0),(5,0),(8,1)): c.r(6,y-1,9,y+1,RAND); c.r(6,y,9,y,H_[k])
    return c
def ladderop():
    """ladder tegen de wand: ronde stijlen, dikke sporten"""
    v=V(14,5,31)
    for z in range(4,31,6): v.buis([(2,3,z),(12,3,z)],1.1,HOUT)
    for x in (2,12): v.buis([(x,3,0),(x,3,31)],1.7,HOUT)
    return v.af(slag=1)
# ---------------------------------------------------------------- vaste onderdelen van het gebouw
def zuil(h=26,smal=0):
    """ronde zuil met voet, kapiteel en Poké Ball: zelfde bouw en balmaat als zuil8() in planeten_decor.py, in steen"""
    I_=rij; T=Toneel(20,h+26,h+20); T.zet(cil(10,h+16,5.8-smal,3.8-smal*.6,0,h),lambda q:np.where((I_(q.z)==4)|(I_(q.z)==h-5),1.2,np.where(I_(q.x)%4==0,.5,0)),STEEN,z=(0,h)); T.zet(cil(10,h+16,7-smal,4.6-smal*.6,0,3),None,STEEN,z=(0,3)); T.zet(cil(10,h+16,7-smal,4.6-smal*.6,h-3,h),None,STEEN,z=(h-3,h)); c=T.teken(); c.outline(RAND)
    yy=np.flatnonzero(c.a[...,3].any(1)); n=yy[-1]-yy[0]+1; u=C(20,n+9); u.a[9:]=c.a[yy[0]:yy[-1]+1]; kogel(u,10,13,6); return u
def lantaarn():
    """mijnlamp: ring, bolle kap, glas met een vlam achter twee spijlen, voetje"""
    c=C(14,19); M=METAAL
    for y,q in enumerate(('....0000....','...0....0...','...0....0...','....0110....','...011230...','..01122330..','.0111222330.','..04556540..','..04566540..','..04566540..','..05666650..','..05666650..','..04566540..','.0111222330.','.0122222330.','..00000000..')):
        for x,k in enumerate(q): k!='.' and c.p(x+1,y+1,{'0':RAND,'1':M[0],'2':M[1],'3':M[2],'4':GOUD[2],'5':GOUD[1],'6':ZAND_[0]}[k])
    return c
def stut(h=32,b=32):
    """houten mijnstut om een doorgang: twee balken en een dikke ligger; de doorgang zelf (16 breed) blijft open"""
    v=V(b-2,6,h-8)
    for x in (0,b-9): v.doos(x,x+7,1,6,0,h-14,HOUT,nerf)
    v.doos(0,b-2,0,6,h-14,h-8,HOUT,nerf); c=v.af(slag=10); y=c.h-(h-11)
    for x in (4,b-6): c.r(x,y-1,x+1,y,METAAL[1]); c.p(x+1,y,METAAL[3])
    return c
def zandloper_():
    """het grote uurglas van de gym: voet en kop van hout, vier stijlen, twee glazen bollen met zand"""
    W=80; T=Toneel(W,82,60); cx,cy=W/2,67; G_=hx('f8ffff','c8f0f8','90d0e8','5890b8','305070'); t0,t1=42,48; m=(6+t0)/2; pl=lambda q:np.where((rij(q.z)%6==0)&(q.nz<.6),.9,np.where((q.nz>.6)&(rij(np.hypot((q.x-cx)/27,(q.y-cy)/11.5)*9)%4==3),.7,0))
    for z0,z1,r in ((0,3,31),(3,6,27),(t0,t0+3,27),(t0+3,t1,31)): T.zet(cil(cx,cy,r,r*.4,z0,z1),pl,HOUT,z=(z0,z1))
    def r(z): u=np.clip(np.abs(z-m)/(m-6),0,1); return 2.6+17.5*np.sin(np.clip(u*1.18,0,1)*np.pi/2)**1.5*np.where(u>.8,1-((u-.8)/.2)**2*.28,1)
    def glas(q):
        i=q.x-cx; u=q.z-m; zand=np.where(u<0,q.z<6+11.5*np.clip(1-(i/19)**2,0,1)**.8+.7*np.sin(i*.5+1),(u>1)&(u<12+np.abs(i)*.12)); straal=(u<=1)&(np.abs(i)<1.2); on=~(zand|straal); gl=on&(np.abs(i+r(q.z)*.62)<1.3)&(np.abs(np.abs(u)-15)<6); vlak=(u>0)&(np.abs(u-12-np.abs(i)*.12)<1.6)
        return np.where(gl,-3,np.where(on,.35,np.where(straal,-1,np.where(vlak,-1,.1)))),[G_,ZAND_],np.where(on|gl,0,1)
    T.zet(draai(cx,cy,r,6,t0,.4),glas,G_,z=(6,t0)); T.zet(cil(cx,cy,5,2.6,m-1.5,m+1.5),None,GOUD,z=(m-3,m+3),schaduw=False)
    for x,y in ((cx-25,cy+3),(cx+25,cy+3)): T.zet(cil(x,y,2.6,1.8,6,t0),lambda q:np.where((rij(q.z)==12)|(rij(q.z)==35),1,0),HOUT,x=(x-4,x+4),z=(6,t0)); [T.zet(bol(x,y,z,3.6,2.6,2.6),None,GOUD,x=(x-4,x+4),z=(z-3,z+3)) for z in (9,39)]
    c=T.teken(slag=14); c.outline(RAND); return c
def straal(h):
    """zand dat als smalle straal uit een houten goot in de wand valt; bak(wand=True) laat hem doorlopen tot achter de duin"""
    v=V(12,6,6); v.doos(0,12,0,6,0,6,HOUT,nerf); g=v.af(); c=C(14,h); c.at(g,0,0); c.r(4,g.h-5,9,g.h-1,RAND)
    for y in range(g.h-4,h):
        for i in range(4): c.p(5+i,y,ZAND_[straaltint(i,y-h)])
    return c
# ---------------------------------------------------------------- de mijn aan het werk
def mijngang():
    """gestutte opening in de achterwand, daar komt het spoor vandaan"""
    o=stut(32,40); c=C(40,o.h); c.r(5,6,34,c.h-1,ZWART); c.r(6,12,9,c.h-1,AARDE[4]); c.r(6,12,33,14,AARDE[4]); c.at(o,0,0); return c
def spoor(n):
    """rails recht naar voren, n cellen lang, 20 breed"""
    c=C(28,n*16)
    for y in range(2,c.h,8): c.r(1,y,26,y+4,RAND); c.r(2,y,25,y+2,HOUT[2]); c.r(2,y,25,y,HOUT[1]); c.r(2,y+3,25,y+3,HOUT[3])
    for x in (5,20): c.r(x-1,0,x+2,c.h-1,RAND); c.r(x,0,x+1,c.h-1,METAAL[1]); c.r(x+1,0,x+1,c.h-1,METAAL[2])
    return c
def mijnkar():
    """ijzeren kar vol zout, van voren; smal genoeg om het spoor voor en achter te zien"""
    v=V(24,12,17)
    for x in (4,17): v.doos(x,x+3,9,12,0,4,bn.ZWARTM)
    v.doos(2,22,0,11,3,5,HOUT,nerf); f=lambda b,d,z0,z1:lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(np.abs(x-13)-(b+(z-5)*.25),np.abs(y-(v.h+6.5))-(d+(z-5)*.12),z0-z,z-z1))
    v.zet(min_(f(9,4.6,5,13),f(7,3,10,99)),lambda q:np.where((q.ny>.5)&((rij(q.x)==8)|(rij(q.x)==17)),1,np.where((q.ny>.5)&(rij(q.z)==11),-.8,0)),METAAL)
    for x,y,z,r in ((8,5,11.5,4),(16,5,11.5,4),(12,4,13,4.6),(12,7.5,11.5,4)): v.bol(x,y,z,r,r*.6,r*.65,ZOUTB,schaduw=False)
    return v.af(slag=8)
def kristal(h=27):
    """groep zoutkristallen, 2 cellen breed: ranke punten met een lichte en een donkere kant"""
    v=V(31,13,h)
    for x,y,r,hh,s in ((15,5,4.6,h,0),(7,6,3.6,h*.66,-4),(24,6,3.7,h*.74,4),(11,10,2.7,h*.4,-1),(19,10,2.7,h*.46,1)): v.zet(punt(x+1,y+v.h+1,r,hh,s,0),lambda q:np.where(q.nx>.35,1.1,np.where(q.nx<-.35,-.6,.1)),KRISTAL)
    return v.af(slag=1)
_ZAK=('....00....00....','...0120..0130...','...0221002230...','....02122230....','.....055550.....','.....055550.....','....01223330....','...0112232330...','..011222232330..','.01112222223330.','.01122223222330.','0112222223223340','0112222222322340','0122222222232340','0122222222223340','0122222222223340','0232222222233440','0.23333333344400','.0044444444400..','...000000000....')
def zak(om=0):
    """jutezak zout: dichtgebonden hals met twee punten, een schuine plooi en een doorgezakte onderkant"""
    c=C(16,20); kl={'0':RAND,'1':JUTE[0],'2':JUTE[1],'3':JUTE[2],'4':JUTE[3],'5':ROOD[2]}
    for y,r in enumerate(_ZAK):
        for x,q in enumerate(r):
            if y==17: q='0' if x in(0,1) else q
            if q in kl: c.p(15-x if om else x,y,kl[q])
    if om:                                                      # licht blijft links
        for y in range(7,17):
            for x in range(1,15):
                if tuple(c.a[y,x,:3])==tuple(JUTE[3][:3]) and x<8: c.p(x,y,JUTE[1])
    return c
def zakken():
    """twee zakken los naast elkaar"""
    a=zak(); c=C(32,20); c.at(a,-1,0); c.at(a,16,0); return c
def kratten():
    """stapel van drie gelijke kratten"""
    def krat():
        v=V(14,10,10); v.doos(0,14,0,10,0,10,LICHTH,lambda q:np.where((q.nz>.6),np.where(rij(q.y)%4==0,.9,0),np.where((q.x>3)&(q.x<13)&(q.z>2)&(q.z<8),np.where(np.abs((q.x-3)-(8-q.z)*1.5)<1.4,0,.95),0))); return v.af(slag=1)
    a=krat(); c=C(32,a.h+10); c.at(a,0,10); c.at(a,16,10); c.at(a,8,0); return c
def weegtafel():
    """tafel met een balans: links zout, rechts gewichten"""
    t=bn.tafel(2,HOUT); v=V(26,8,18); v.cil(13,4,4.4,3,0,2,KOPER); v.buis([(13,4,1),(13,4,15)],1.1,KOPER); v.buis([(3,4,13),(23,4,15)],.9,KOPER); v.bol(13,4,16,1.8,1.6,1.8,KOPER)
    for x,z in ((4,5),(22,7)): v.cil(x,4,4,2.6,z,z+1.6,KOPER); v.buis([(x,4,z+1),(x,4,13)],.5,KOPER)
    v.bol(4,4,7,3,2,2.4,ZOUTB); v.cil(22,4,2,1.5,8,11,METAAL); return bn.bovenop(t,(v.af(slag=1),1,14))
def werkbank():
    """werkbank met een blok zout, een hamer en een beitel"""
    t=bn.tafel(2,HOUT); v=V(11,7,12); [v.zet(punt(x+1,y+v.h+1,w,hh,q,0),lambda q:np.where(q.nx>.35,1.1,0),KRISTAL) for x,y,w,hh,q in ((5.5,3,2.8,11,0),(2.4,4.5,1.9,6,-1),(8.8,4.5,1.9,7,1))]; o=v.af(slag=1); c=bn.bovenop(t,(o,1,13)); y=c.h-t.h+6
    c.r(18,y-1,27,y-1,RAND); c.r(18,y,26,y,LICHTH[1]); c.r(18,y+1,26,y+1,LICHTH[2]); c.r(18,y+2,26,y+2,RAND); c.r(27,y,27,y+1,RAND); c.r(13,y-3,18,y+4,RAND); c.r(14,y-2,17,y-1,METAAL[0]); c.r(14,y,17,y+1,METAAL[1]); c.r(14,y+2,17,y+3,METAAL[2]); return c
_PIK=('....0000000....','..00111111100..','.0112223222110.','0120000230002 0'.replace(' ','1'),'020...0450...20','00....0450...00')
def pikhouweel():
    """pikhouweel aan de wand"""
    c=C(16,18); kl={'0':RAND,'1':METAAL[0],'2':METAAL[1],'3':METAAL[2],'4':HOUT[0],'5':HOUT[2]}
    for y,r in enumerate(_PIK+('......0450.....',)*10+('......0450.....','.......00......')): [c.p(x,y,kl[q]) for x,q in enumerate(r) if q in kl]
    return c
def pomp():
    """handpomp voor pekel op een stenen voet: blauwe kolom, lange zwengel rechts, tuit links boven een houten tobbe met water"""
    B=GBUIS[1:]+[DIEP]; v=V(30,14,34); v.doos(0,30,0,14,0,4,STEEN,lambda q:np.where((q.ny>.6)&(rij(q.x)%8==0),.9,0))
    v.cil(17,5,5,3.4,4,7,B); v.cil(17,5,3.6,2.8,7,26,B,lambda q:np.where(rij(q.z)==12,1,0)); v.cil(17,5,4.8,3.4,24,27,B); v.bol(17,5,27.5,3.6,2.8,3,B)
    v.buis([(15,6,20),(7,8,20),(6,8,16)],1.7,B); v.buis([(17,5,31),(24,6,32),(28,7,20)],1.3,HOUT); v.bol(28,7,19,1.9,1.9,1.9,B); v.buis([(17,5,29),(17,5,32)],1.1,B)
    v.cil(6.5,8.5,5.8,4,4,11,HOUT,lambda q:np.where((q.nz<.5)&((rij(q.z)==5)|(rij(q.z)==9)),1.2,np.where(rij(q.x)%3==0,.5,0))); v.cil(6.5,8.5,4.4,2.8,11,11.5,GBUIS); return v.af(slag=10)
def vaten():
    a=bn.ton(); c=C(35,a.h); c.at(a,0,0); c.at(a,17,0); return c
def _noem(n,f):
    def g(*a,**k): o=f(*a,**k); o.naam=n; return o
    return g
for _n in 'hendel zandlift ladderop zuil lantaarn stut zandloper_ straal mijngang mijnkar kristal zakken kratten weegtafel werkbank pikhouweel pomp vaten'.split(): globals()[_n]=_noem(_n,globals()[_n])
def kast(): o=bn.kast(2,wat='potten'); o.naam='kast'; return o
ALLES=dict(hendel=lambda:hendel(0,0),hendel2=lambda:hendel(0,1),hendel3=lambda:hendel(1,0),hendel4=lambda:hendel(2,1),lift=zandlift,luik=laddergat,ladder=ladderop,zuil=zuil,zuil2=lambda:zuil(15,1.5),lantaarn=lantaarn,stut=stut,uurglas=zandloper_,straal=lambda:straal(50),gang=mijngang,spoor=lambda:spoor(2),kar=mijnkar,kristal=kristal,zakken=zakken,kratten=kratten,weeg=weegtafel,werkbank=werkbank,pik=pikhouweel,pomp=pomp,vaten=vaten,kast=lambda:bn.kast(2,wat='potten'))
if __name__=='__main__':
    im=C(330,300); x=y=4; r=0; t=np.array([0,1,1,2,2])[pircatex(32,32,8,4)]
    def leg(o):
        global x,y,r
        if x+o.w>im.w-4: x=4; y+=r+6; r=0
        im.at(o,x,y); x+=o.w+6; r=max(r,o.h)
    [leg(f()) for f in ALLES.values()]
    from zandloper import ZTEX as ZTEX_
    for st in (-2,-1,0,1,2): o=C(32,32); bak(o,0,0,st,st%3,True,ZTEX_); leg(o)
    o=C(32,32); bak(o,0,0,2,None,False,ZTEX_,True); leg(o)
    a=im.a; a[a[...,3]==0]=(200,152,120,255); q=Image.fromarray(a).convert('RGB'); q.resize((q.width*4,q.height*4),0).save(sys.argv[1])
