"""Gym 3 (Fire, San Picante): De Lont. python3 tools/concept/kaarten/lont.py   -> docs/concept/kaarten/gyms/zalen/lont/
Je pakt een lekke zak kruit bij de oven, loopt een ronde en steekt hem bij de vuurmond aan: de vlam rent je route na.
Regels (dezelfde in src/gym_lont.c): alles wat recht naast de lont staat, vat vlam. Kom je op je eigen spoor, dan vervalt de lus ertussen. Branden alle korven van de zaal in één keer,
dan gaat de deur open; anders doven ze. Doorgebrande touwen blijven door: een brug zakt (b), of een hek springt omhoog (v). De emmer bij de oven zet de zaal terug.
Met een gif van het levende vuur: `lont.py uit.png vuur.gif`. Snel bekijken: `lont.py snel uit.png` (beide standen, zonder tegels). `overlap()` bewijst bij elke bouw dat geen twee voorwerpen elkaar raken.
Zalen: raster van 4 x n kruispunten uit lont_zoek.py; `controle()` rekent alles na op de echte cellen."""
import sys,os
from gymzaal import *
import gba,gymzaal
import binnen as bn
import gymdelen as gd
UIT=REPO+'docs/concept/kaarten/gyms/zalen/lont/'
ZALEN=[dict(rij=2,s=['o','o','o','o','o','o','o','o',('b',0)],t=[6],k=[3,2],keer=2),
       dict(rij=3,s=['o','o','o','o','o','o',('b',0),'w','o','o','o','o',('b',1),'o',('v',2),'w'],t=[3,4,5],k=[0,9],keer=3),
       dict(rij=3,s=['o','o','o','o','o',('b',1),('b',0),'o',('v',4),'o','o','o',('b',3),('v',2),'o','o'],t=[4,3,7,11,15],k=[2,0,10],keer=4)]
OVENVLAM,LEIDERVLAM=-1,5                                       # dy van de vlam in de ovenmond (MaakVlam in src/gym_lont.c)
OX=2; W,H=19,50; CX=(0,5,9,14); OY=[38,26,14]; LY=3; FY=46; DEURX=OX+7        # bovenste gangrij per zaal, zaal van de leader, voorhal
VLOER_=hx('fff0c8','f8dcac','e8c08c','b88860','70483c'); TOP=hx('c87850','b06444','98523c','703c34','3c2028'); MUUR=hx('f8c890','e8a068','c87c4c','985438','502c2c'); KOOL=hx('fff0a0','ffb838','f06820','a83028','481820')
KRUIT=hx('807078','585060','383040','201828','201828'); AS=hx('e0c4a0','c8a888','a08070','786060','806058'); SCHROEI=hx('d0a070','b88058','986048','784838','583028'); ROET=hx('ffb050','a85038','784030','583028','402428')
MERK=[(hx('ffb0a0','f05048','c03038','802038','401828'),'driehoek'),(hx('a8f8f0','38c8c0','2090a0','206078','183048'),'rond'),(hx('d8b8ff','a878e8','7850b8','503080','281848'),'blok'),(hx('fff8a0','f8c830','c88828','885020','402818'),'ruit'),(hx('d0f8a0','80c848','489038','286038','183028'),'kruis')]
def randen(rij): return [((c,r),(c+1,r)) for r in range(rij) for c in range(3) if not(c==1 and r==rij-1)]+[((c,r),(c,r+1)) for r in range(rij-1) for c in range(4)]
def ding_cel(e,z,i):
    """cel waar het voorwerp van een rand staat, en de gangcel ernaast"""
    (a,r),(b,q)=e
    if r==q: x=OX+(2 if a==0 else 12 if a==2 else (7 if r else 8)); return (x,OY[z]+r*4-1),(x,OY[z]+r*4)
    s=(1,-1,1,-1)[a]; x=OX+CX[a]; return (x+s,OY[z]+r*4+2),(x,OY[z]+r*4+2)
# ---- levende kleuren: paletwissels, 16 stappen van 7 beeldjes (levend.json -> sielo_wereld.py). Elke kleur hieronder komt nergens anders voor
DEURVUUR=hx('f8f880','f8c030','f07018','f88010','d04010')     # kern, midden, rand en twee groepen vlampunten die om en om oplichten en in het ijzer verdwijnen
KOLEN=[hx('f8b030','e85818','982020'),hx('f8a828','e05010','902818')]; BEKKEN=hx('f8f8b8','f8d050','f88838')
def _meng(a,b,t): return tuple(int(max(0,min(255,round(p+(q-p)*t))))&0xF8 for p,q in zip(a,b))
def levend_reeksen(ijzer):
    """kleur -> 16 kleuren. De deur flakkert onregelmatig, de kolen gloeien één keer op en neer per ronde (twee groepen na elkaar), de ovenbekken licht mee"""
    F=(0,2,1,3,1,0,2,3,0,1,3,2,0,3,1,2); W_=(255,255,232); D_=(120,24,24); L={}; q=[tuple(c)[:3] for c in DEURVUUR]
    for i,c in enumerate(q[:3]): L[c]=[_meng(c,q[i-1] if i else W_,(0,.18,.36,.5)[F[s]]) if (s+i)%3 else _meng(c,q[i+1] if i<2 else D_,.22) for s in range(16)]
    for i,c in enumerate(q[3:]): L[c]=[c if F[(s+i*3)%16] in ((0,1),(2,3))[i] else ijzer for s in range(16)]
    g=lambda s,f:.5+.5*math.sin((s/16+f)*2*math.pi)
    for i,R in enumerate(KOLEN):
        for j,c in enumerate(R): c=tuple(c)[:3]; L[c]=[_meng(_meng(c,KOOL[4],.42),_meng(c,(W_,R[0],R[1])[j],.45),g(s,i*.38)) for s in range(16)]
    for j,c in enumerate(BEKKEN): c=tuple(c)[:3]; L[c]=[_meng(_meng(c,GLOED[3],.18),_meng(c,W_,.3),g(s,.2)) for s in range(16)]
    return L
LEEF={tuple(int(v)&0xF8 for v in c[:3]) for c in DEURVUUR+KOLEN[0]+KOLEN[1]+BEKKEN}; gba.LEEFKLEUR.clear(); gba.LEEFKLEUR.update(LEEF); _ver0=gymzaal._ver
def _ver_leef(K):
    """levende kleuren liggen ver van alles af: dan voegt de paletzoeker ze nooit samen"""
    D=_ver0(K); m=np.array([tuple(int(v) for v in c) in LEEF for c in np.asarray(K).tolist()]); D=np.where(m[:,None]|m[None],np.maximum(D,200),D); np.fill_diagonal(D,0); return D
gymzaal._ver=_ver_leef
def bekken(c,h):
    """de gloed in de ovenmond bovenin krijgt eigen kleuren"""
    a=c.a[:h]
    for i in range(3): m=(a[...,:3]==np.array(GLOED[i][:3],np.uint8)).all(-1)&(a[...,3]>0); a[m,:3]=BEKKEN[i][:3]
    return c
def levend(K,D,uit,getekend,gif=None):
    """schrijft levend.json: [palet, plek, 16 kleuren]; bewijst dat elke levende kleur precies staat waar hij getekend is en nergens anders"""
    PA=[[tuple(int(v)&0xF8 for v in c.split(',')) for c in l.split()] for l in open(uit+'/paletten.pal')]; x,y=K.deurplek; ij=tuple(int(v) for v in K.beeld[y,x][:3]); R=levend_reeksen(ij); mag={i:np.zeros((H*P,W*P),bool) for i in 'dkb'}      # deur, kolen, bekken: alleen daar mag hun kleur staan
    for q in D['zalen']:
        x,y=q['deur']; mag['d'][(y-1)*P:y*P+P,x*P:x*P+P]=True; x,y=q['mond']; mag['b'][(y-3)*P-12:(y-1)*P-4,(x-1)*P:(x+2)*P]=True
        for e in q['doelen']:
            for x,y in e['cel']: mag['k'][y*P:y*P+P,x*P:x*P+P]=e['s']!='v'
    x,y=D['leidermond']; mag['b'][(y-4)*P-12:(y-2)*P,(x-1)*P:(x+2)*P]=True; soort={**{tuple(c)[:3]:'d' for c in DEURVUUR},**{tuple(c)[:3]:'k' for c in KOLEN[0]+KOLEN[1]},**{tuple(c)[:3]:'b' for c in BEKKEN}}; b=K.beeld[...,:3]&0xF8; g=getekend[...,:3]&0xF8; lijst=[]
    for c in sorted(LEEF):
        m=(b==np.array(c)).all(-1); n=(g==np.array(c)).all(-1); assert n.any() and (m==n).all(),('levende kleur elders of verdwenen',c,int(m.sum()),int(n.sum())); buiten=m&~np.vstack([mag[soort[c]]]*K.n); assert not buiten.any(),('levende kleur buiten het vuur',c,np.argwhere(buiten)[:3].tolist()); w=[(p,i) for p,q in enumerate(PA) for i,z in enumerate(q) if i and z==c]; assert w; lijst+=[(p,i,R[c]) for p,i in w]
    assert len({(p,i) for p,i,_ in lijst})==len(lijst); json.dump(lijst,open(uit+'/levend.json','w'),default=int); print('levende kleuren',len(LEEF),'paletplekken',len(lijst))
    if gif:
        fr=[]
        for s in range(16):
            q=K.beeld[:H*P,:,:3].copy()
            for c in LEEF: q[(b[:H*P]==np.array(c)).all(-1)]=R[c][s]
            im=Image.fromarray(np.hstack([q[0:12*P],q[12*P:24*P],q[24*P:36*P]])); fr.append(im.resize((im.width*3,im.height*3),0))
        p=fr[0].quantize(255); fr=[f.quantize(palette=Image.fromarray(np.vstack([np.array(z) for z in fr[::5]])).quantize(255),dither=0) for f in fr]; fr[0].save(gif,save_all=True,append_images=fr[1:],duration=117,loop=0)
# ---- texturen
_t=np.ones((32,32),int)                                         # gebakken tegels van 16 px met een dunne voeg, om en om iets anders
for _y in range(32):
    for _x in range(32):
        a,b=_x%16,_y%16; k=(_x//16+_y//16)%2; _t[_y,_x]=2 if a==15 or b==15 else 0 if (a==0 and b<5) or (b==0 and a<5) else 1
for _x,_y,_n in ((4,5,3),(10,11,2),(21,9,2),(26,3,3),(19,27,3),(28,22,2),(7,24,2),(12,19,3)): _t[_y,_x:_x+_n]=2
for _x,_y,_n in ((6,8,2),(23,12,2),(22,20,2),(9,28,2)): _t[_y,_x:_x+_n]=0
VT=_t; _q=pircatex(32,32,9,6); TT=np.array([1,1,1,1,2])[_q]; TT[0:32,0:32]=np.where(_q==4,2,1); TT[(np.roll(_q,1,0)==4)&(_q!=4)]=0
def muurtex(h):
    """lemen stenen, bovenrand licht, plint donker"""
    t=np.ones((h,32),int)
    for y in range(h):
        for x in range(32):
            r=y//6; u=(x+r%2*8)%16; t[y,x]=2 if y%6==5 or u==15 else 0 if y%6==0 and (x//16*3+r*5+u//16)%3==0 and 2<u<12 else 1
    t[0:2]=0; t[h-4:h-3]=3; t[h-3:]=2; t[h-1]=3; return t
M16,M32=muurtex(16),muurtex(32)
def merk(c,x,y,p,groot=1):
    """herkenningsplaatje: kleur én vorm; zelfde op het touw als op wat eraan vastzit"""
    R,v=MERK[p]; n=7
    for j in range(-2,n+2):
        for i in range(-2,n+2):
            if not((i in(-2,n+1)) and (j in(-2,n+1))): c.p(x+i,y+j,R[4])
    c.r(x-1,y-1,x+n,y+n,R[1]); c.r(x-1,y+n,x+n,y+n,R[2]); c.r(x-1,y-1,x+n,y-1,R[0])
    for j in range(7):
        for i in range(7):
            a,b=abs(i-3),abs(j-3); q=dict(driehoek=a<=(j+1)/2 and j<6,rond=math.hypot(a,b)<3.2,blok=a<3 and b<3,ruit=a+b<=3,kruis=(a<1.5 or b<1.5) and max(a,b)<=3)[v]
            if q: c.p(x+i,y+j,WIT)
LIJN=hx('502c2c')[0]                                            # één buitenlijn voor alles wat in deze gym staat (Jordi, 30 dec: "mogen nog net wat consistenter, beetje lo-fi"); zelfde als de rand van de muurtjes
def een_lijn(o):
    """donkere buitenrand van een voorwerp krijgt de lijnkleur van de zaal"""
    a=o.a; al=np.pad(a[...,3]>0,1); rand=(a[...,3]>0)&~(al[:-2,1:-1]&al[2:,1:-1]&al[1:-1,:-2]&al[1:-1,2:]); l=a[...,:3].astype(int)@np.array([3,6,1])//10; a[rand&(l<85),:3]=LIJN; return o
def brok(x,y):
    """steenkooltjes van 6x5 in verband: 0 = gloeiende kier, 1 = brok, 2 = licht op de bovenkant van het brok"""
    r_=y//5; i,j=(x+r_%2*3)%6,y%5
    return 0 if i==5 or j==4 or (i in(0,4) and j in(0,3)) else 2 if j==0 or (i==0 and j==1) else 1
# ---- voorwerpen: elk met bovenvlak, voorkant en (via `schim`) een schaduw op de vloer
def korf():
    """vuurschaal op een voet: gouden rand, een bult kooltjes erin; 14 breed, zodat er rondom lucht blijft. De vlam zelf is een sprite"""
    c=C(16,18); J=NACHTIJZER; c.r(4,13,11,16,J[2]); c.r(4,13,6,16,J[1]); c.r(3,15,12,16,J[2]); c.r(3,15,7,15,J[0])
    for y in range(18):
        for x in range(16):
            i=(x-7.5)/6.3; d=math.hypot(i,(y-6)/4.1)
            if d<=1:
                g=math.hypot((x-7.5)/5.1,(y-6)/3)
                c.p(x,y,(GOUD[0] if y<6 and x<9 else GOUD[1] if x<12 else GOUD[2]) if g>1 else KRUIT[4] if g>.86 else (KOOL[3],KRUIT[2],KRUIT[0])[brok(x+3,y+1)])
            elif y>6 and abs(i)<=1 and y<=8+6.6*math.sqrt(1-i*i): c.p(x,y,GOUD[3] if y<7+3.7*math.sqrt(1-i*i) else J[0] if x<5 else J[1] if x<9 else J[2] if x<12 else J[3])
    c.outline(J[4]); return c
NACHTIJZER=hx('c0a8b0','887080','605060','443848','281c28')
TOUW=hx('fff0b8','f0d080','c89850','906038','482c28'); BERM=hx('ffdca8','f0b880','cc8858','a06040','502c2c')
def bord(c,p,x,y):
    """herkenningsplaatje van 11x11 met een licht randje; op de touwpaal en op het merksteentje precies hetzelfde"""
    merk(c,x+2,y+2,p)
def touwpaal(p,om):
    """houten paal: bovenaan het bordje, eronder een dikke bos touw in lagen met een los eind; om: het touw is weg, de paal zwartgeblakerd met een smeulend eindje"""
    c=C(16,30); R=ROET if om else HOUT; c.r(4,1,11,29,R[4]); c.r(5,0,10,0,R[4]); c.r(5,1,10,28,R[1]); c.r(5,1,6,28,R[0]); c.r(9,3,10,28,R[2]); c.r(5,1,10,2,R[0]); c.r(7,1,8,1,R[2])
    if om:
        c.r(5,14,10,15,R[4]); c.r(6,18,8,18,R[3]); c.r(6,22,9,22,R[3])
        for x,y,w in ((1,26,5),(10,24,5),(9,27,6)): c.r(x,y-1,x+w-1,y+2,TOUW[4]); c.r(x+1,y,x+w-2,y,TOUW[1]); c.r(x+1,y+1,x+w-2,y+1,TOUW[2])
        c.p(3,26,KOOL[1]); c.p(12,24,KOOL[1])
    else:
        for i,(y,a,b) in enumerate(((18,2,13),(21,1,14),(24,1,14))):
            c.r(a+1,y-1,b-1,y+3,TOUW[4]); c.r(a,y,b,y+2,TOUW[4])
            for x in range(a+1,b):
                for j in range(3): c.p(x,y+j,TOUW[3] if (x+j)%5==0 else TOUW[2] if j==2 or x>11 else TOUW[0] if j==0 and x<9 else TOUW[1])
        c.r(9,26,13,29,TOUW[4]); c.r(10,26,11,28,TOUW[1]); c.r(11,28,12,28,TOUW[2]); c.p(10,27,TOUW[3])
    bord(c,p,2,3); return c
def merksteen(p):
    """stenen blokje op de rand van het muurtje, met hetzelfde teken als op de paal"""
    v=bn.V(12,4,13); v.doos(0,12,0,4,0,13,STEEN); c=v.af(); bord(c,p,1,c.h-14); return c
def brugplank(w,h,p,neer=False):
    """ophaalbrug: twee palen met het dek ertussen, opgehesen aan touwen; bij de brede hangt er een balk tussen de palen. neer: alleen palen, balk en strakke touwen"""
    c=C(w,h); H_=HOUT; breed=w>16; d=4 if breed else 2; t=9 if breed else 4
    if not neer:
        c.r(d,t,w-d-1,h-1,H_[4]); c.r(d+1,t+1,w-d-2,t+2,H_[0])
        for i,x in enumerate(range(d+1,w-d-1,3)): b=min(x+1,w-d-2); c.r(x,t+3,b,h-2,H_[1]); c.r(x,t+3,x,h-2,H_[0]); c.p(x+1,t+3,H_[3])
        bord(c,p,w//2-6,h-13)
    for x in ((d+2,w-d-4) if breed else ()):
        for y in range(4,h-1 if neer else t+3): c.p(x,y,TOUW[0] if y%3 else TOUW[3]); c.p(x+1,y,TOUW[2] if y%3 else TOUW[4])
    for x in (0,w-d):
        c.r(x,1,x+d-1,h-1,H_[4])
        if breed: c.r(x+1,2,x+2,h-2,H_[1]); c.r(x+1,2,x+1,h-2,H_[0])
        else: c.r(x,2,x,h-2,H_[1] if x else H_[0]); c.r(x+1,2,x+1,h-2,H_[2]); c.r(x,3,x+1,4,GOUD[1]); c.r(x,5,x+1,5,GOUD[3])
    if breed: c.r(0,0,w-1,4,H_[4]); c.r(1,1,w-2,1,H_[0]); c.r(1,2,w-2,3,H_[1]); [c.p(x,2,GOUD[1]) for x in (d+2,d+3,w-d-4,w-d-3)]
    return c
def dek(w,h,staand,p):
    """neergelaten brug: planken dwars op de looprichting, balken langs de zijkant, een dikke voorrand"""
    c=C(w,h); c.r(0,0,w-1,h-1,HOUT[4])
    if staand:
        for y in range(0,h-3,5): b=min(y+3,h-4); c.r(2,y,w-3,b,HOUT[1]); c.r(2,y,w-3,y,HOUT[0]); c.r(2,b,w-3,b,HOUT[2]); c.p(4,y+1,HOUT[3]); c.p(w-5,y+1,HOUT[3])
        for x in (0,w-2): c.r(x,0,x+1,h-4,TOUW[3]); c.r(x+(x>0),0,x+(x>0),h-4,TOUW[1])
        c.r(0,h-3,w-1,h-2,HOUT[3]); bord(c,p,w//2-6,h//2-7)
    else:
        for x in range(0,w,5): b=min(x+3,w-1); c.r(x,2,b,h-5,HOUT[1]); c.r(x,2,x,h-5,HOUT[0]); c.r(b,2,b,h-5,HOUT[2]); c.p(x+1,4,HOUT[3]); c.p(x+1,h-7,HOUT[3])
        c.r(0,0,w-1,1,TOUW[3]); c.r(0,0,w-1,0,TOUW[1]); c.r(0,h-5,w-1,h-4,TOUW[1]); c.r(0,h-4,w-1,h-4,TOUW[2]); c.r(0,h-3,w-1,h-2,HOUT[3]); bord(c,p,w//2-6,1)
    return c
def hek(op):
    """ijzeren hek dwars over de gang; naar beneden getrokken steken alleen de punten uit de sleuf, anders staat het rechtop"""
    J=NACHTIJZER
    if not op:
        c=C(16,16); c.r(0,3,15,12,STEEN[4]); c.r(0,4,15,9,STEEN[1]); c.r(0,4,15,4,STEEN[0]); c.r(0,10,15,11,STEEN[3]); c.r(0,6,15,8,J[4])
        c.r(0,5,15,8,J[4])
        for x in range(1,16,4): c.r(x,6,x,8,J[0]); c.r(x+1,5,x+1,8,WIT); c.r(x+2,6,x+2,8,J[2])
        return c
    c=C(16,31)
    for x in range(2,16,4): c.r(x-1,4,x+1,30,J[4]); c.r(x-1,5,x-1,29,J[0]); c.r(x,3,x,29,J[1]); c.p(x,2,J[4]); c.p(x,4,WIT)
    for y in (8,21): c.r(0,y,15,y+5,J[4]); c.r(0,y+1,15,y+2,J[0]); c.r(0,y+3,15,y+4,J[2])
    return c
def oven_(R,h,nek=.42,mond=0,raam=True,zw=None):
    """lemen stookoven, dezelfde als op het dak van de gym"""
    w=2*R+4; T=Toneel(w,int(h+R*1.2)+4,int(h)+6); X=w/2; Y=T.H-R*.55-1; r=lambda z:R*(nek+(1-nek)*np.clip(1-(z/h-.14)/.72,0,1)**1.2)+np.where(z>h-5,2.2,0)
    gat=draai(X,Y,lambda z:R*nek-2+0*z,h-8,h+9)
    def stof(q):
        u=np.arctan2(q.x-X,np.maximum(.1,(q.y-Y)/.55)); s=I(q.z)//6; d=np.where((I(q.z)%6==0)|(I(u*R*.9+s%2*5+60)%10==0),.8,0)*(q.z<h-6); k=np.zeros(len(u),int)
        if mond:
            a=abs(q.x-X)*(q.y>Y); top=mond*1.9-np.maximum(0,a-mond*.55)*1.3; g=(q.y>Y)&(a<mond)&(q.z<top)&(q.z>1); b=(q.y>Y)&(a<mond+2.6)&(q.z<top+3)&~g; d=np.where(g,np.where(q.z<2,-.3,np.where(q.z<4,1.2,np.where(q.z<6,2.2,6))),np.where(b,-1.2+np.where((I(q.z)%5==0),1.6,0),d)); k[g]=1
        elif raam: a=abs(q.x-X); v=q.z-h*.22; hr=R*.66-np.maximum(0,a-R*.08)*1.4; g=(q.y>Y)&(a<R*.24)&(v>0)&(v<hr); b=(q.y>Y)&(a<R*.24+1.8)&(v>-1.6)&(v<hr+1.8)&~g; d=np.where(g,np.where(v<hr*.3,-.4,np.where(v<hr*.62,1.0,2.2)),np.where(b,1.3,d)); k[g]=1
        return d,[ADO,GLOED],k
    T.zet(min_(draai(X,Y,r,0,h),gat),stof,ADO); T.zet(draai(X,Y,lambda z:R*nek-1.5+0*z,h-11,h-4),lambda q:(np.where(np.hypot(q.x-X,(q.y-Y-1)*1.8)<R*nek*.55,.2,1.2),[GLOED],np.zeros(len(q.x),int)),GLOED,schaduw=False)
    c=T.teken(); c.outline(ADO[4]); yy=np.flatnonzero(c.a[...,3].any(1)); u=C(w,yy[-1]-yy[0]+1); u.a[:]=c.a[yy[0]:yy[-1]+1]; return u
def stookoven():
    """lemen oven die achteraan op de plaat staat; de stookgang is een gewelfje dat rond op de oven aansluit, met een boog vooraan en het vuur erbinnen"""
    k=bekken(oven_(20,17,.5,raam=False),16); n=20; c=C(k.w,k.h+n); c.at(k,0,0); X,Y=k.w//2-8,c.h-1; R=TEJA; diep=17
    boog=lambda x,h,b:h if abs(x-7.5)<b*.35 else h-1 if abs(x-7.5)<b*.62 else h-2 if abs(x-7.5)<b*.82 else h-4 if abs(x-7.5)<b else -1      # hoogte van de boog per kolom
    for x in range(16):
        t=boog(x,14,8); toon=(3,1,0,0,0,1,1,1,1,1,2,2,2,2,3,3)[x]
        for q in range(diep):                                     # rug van het gewelf: de boog, steeds een pixel hoger
            c.p(X+x,Y-t-q,R[4] if q==diep-1 or x in(0,15) else R[min(3,toon+1)] if q%6==5 else R[toon])
        for y in range(t+1):                                      # voorkant: ring van stenen, daarbinnen het donkere gat met gloed op de bodem
            i=boog(x-0,11,5); g=1<=y<=i; c.p(X+x,Y-y,R[4] if x in(0,15) or y==0 else (GLOED[2] if y==1 else GLOED[3] if y==2 else ADO[4]) if g else R[4] if (y==i+1 and i>0) or (i<0 and abs(x-7.5)<6 and y<9) else R[2] if (y%4==0 and i<0) or (i>0 and x in(5,10)) else R[0])
    return c
def kruitvat():
    """rood vaatje zonder deksel, vol zwart kruit, met een vlam op de buik"""
    c=C(12,17)
    for y in range(4,17):
        b=4.6+.6*math.sin((y-4)/12*math.pi)
        for x in range(1,11):
            i=x-5.5; d=min(1,abs(i)/5.2)
            if abs(i)>b or y>13.4+2*math.sqrt(1-d*d): continue
            q=y-round(1.6*math.sqrt(1-d*d)); R=GOUD if q in (5,12) else ROOD; c.p(x,y,R[0 if i<-b+1.6 else 1 if i<1 else 2 if i<b-1.4 else 3])
    for y in range(1,8):
        for x in range(1,11):
            d=math.hypot((x-5.5)/4.9,(y-4)/3)
            if d<=1: c.p(x,y,ROOD[0] if d>.76 else KRUIT[4] if y<3 else KRUIT[0] if (x*3+y*5)%7==0 else KRUIT[1] if x+y<9 else KRUIT[2])
    for j,(a,b) in enumerate(((5,5),(5,6),(4,7),(4,7))): c.r(a,9+j,b,9+j,GOUD[1] if j<2 else GOUD[0])
    c.outline(HOUT[4]); return c
def emmer():
    """emmer water: je kijkt er van boven in; een nieuw touw om de buik"""
    v=bn.V(10,8,8); v.draai(5,4,lambda z:3.7+z*.13,0,8,STEEN,lambda q:(np.where(q.nz>.6,-1,0),[STEEN,TOUW],np.where((q.nz<.6)&(I(q.z)>=2)&(I(q.z)<5),1,0)),plat=.7); c=v.af(); t=np.flatnonzero((c.a[...,3]>0).any(1))[0]
    for y in range(c.h):
        for x in range(c.w):
            if math.hypot((x-5.5)/3.6,(y-t-4)/2.2)<1: c.p(x,y,BLW[2] if y<t+3 else WIT if x in(4,5) and y==t+4 else BLW[1])
    return c
def deur_dicht():
    """ijzeren ovendeur met een vlam erop, in een lijst van steen"""
    c=C(16,24); J=NACHTIJZER; c.r(0,0,15,23,J[4]); c.r(1,1,14,22,J[1]); c.r(1,1,2,22,J[0]); c.r(13,1,14,22,J[2])
    for y in (1,19): c.r(0,y,15,y+3,GOUD[4]); c.r(1,y,14,y+1,GOUD[1]); c.r(1,y+2,14,y+2,GOUD[2])
    for y in range(16):
        for x in range(16):
            v=t_vlam(x-7.5,y-7.5)
            if v and 1<x<14:
                i=[tuple(q) for q in GLOED].index(tuple(v)); punt=not t_vlam(x-7.5,y-8.5) or y<4; c.p(x,y+4,DEURVUUR[3+(x//3+y//4)%2] if punt and i>=2 else DEURVUUR[i])
    return c
def latei():
    """stenen balk boven de deur"""
    c=C(30,8); c.r(0,0,29,7,STEEN[4]); c.r(1,1,28,3,STEEN[0]); c.r(1,4,28,7,STEEN[1]); c.r(1,6,28,6,STEEN[2]); [c.r(x,4,x,6,STEEN[3]) for x in (9,20)]; return c
def lift(boven):
    """goederenlift voor aardewerk, in de wand: ijzeren schacht met wiel en kabels, een kooi met een pot erin en een bordje met de richting. Boven staat de kooi klaar, beneden zie je hem nog net hangen"""
    c=C(24,32); J=NACHTIJZER; S_=STEEN; c.r(0,0,23,31,J[4]); c.r(1,1,22,30,S_[1]); c.r(1,1,1,30,S_[0]); c.r(22,1,22,30,S_[2]); c.r(1,1,22,1,S_[0]); c.r(4,10,19,30,J[4]); c.r(5,11,18,29,TOP[4])
    for x in (5,18): c.r(x,11,x,29,J[3])
    c.r(5,0,18,10,ROOD[4]); c.r(6,1,17,9,ROOD[2])
    for j in range(6): b=j+1 if j<3 else 1; y=8-j if boven else 2+j; c.r(12-b,y,11+b,y,WIT)      # pijl
    ka=lambda x,y0,y1:(c.r(x,y0,x,y1,J[0]),c.r(x+1,y0,x+1,y1,J[2]))
    ka(11,11,14 if boven else 12)
    if boven:                                                    # kooi: dak, spijlen, vloer, pot erin
        c.r(6,14,17,15,GOUD[1]); c.r(6,14,17,14,GOUD[0]); c.r(6,16,6,26,GOUD[2]); c.r(17,16,17,26,GOUD[2]); c.r(6,27,17,29,GOUD[4]); c.r(6,27,17,28,GOUD[1]); c.r(6,28,17,28,GOUD[2])
        c.r(9,19,14,26,TEJA[4]); c.r(10,18,13,18,TEJA[4]); c.r(10,19,13,19,TEJA[0]); c.r(9,21,14,25,TEJA[1]); c.r(9,21,10,24,TEJA[0]); c.r(13,21,14,25,TEJA[2]); c.r(10,23,13,23,WIT); c.r(10,26,13,26,TEJA[2])
    else:                                                        # onderkant van de kooi hoog in de schacht, twee losse kabels eronder
        c.r(6,11,6,14,GOUD[2]); c.r(17,11,17,14,GOUD[2]); c.r(10,11,13,14,TEJA[1]); c.r(10,11,10,14,TEJA[0]); c.r(6,15,17,17,GOUD[4]); c.r(6,15,17,16,GOUD[1]); c.r(6,16,17,16,GOUD[2]); ka(8,18,29); ka(14,18,29); c.r(5,28,18,29,J[2]); c.r(5,28,18,28,J[1])
    return c
def stenen():
    """getrapte stapel losse bakstenen: drie onderaan, twee erop, één bovenop"""
    c=C(28,20)
    for r,(x0,n) in enumerate(((0,3),(4,2),(9,1))):
        for i in range(n):
            x,y=x0+i*9,13-r*5; R=(TEJA,KLEI)[(i+r)%2]; c.r(x,y-1,x+9,y+6,ADO[4]); c.r(x+1,y,x+8,y+1,R[0]); c.r(x+1,y+2,x+8,y+5,R[1]); c.r(x+1,y+5,x+8,y+5,R[2]); c.r(x+8,y+2,x+8,y+5,R[2]); c.r(x+3,y+3,x+5,y+3,R[2])
    return c
# ---- kruit: 3 soorten x 16 verbindingen (bit 0 noord, 1 zuid, 2 west, 3 oost), vier kwarten van 8x8
def kruit(soort,m):
    c=C(16,16); R=(KRUIT,AS,SCHROEI)[soort]; ruis=np.random.RandomState(7).rand(16,16); br=(2.6,2.4,3.1)[soort]
    def in_(x,y,e=0.):
        a,b=x-7.5,y-7.5; w=br+e
        return max(abs(a),abs(b))<w or abs(a)<w and (b<0 and m&1 or b>0 and m&2) or abs(b)<w and (a<0 and m&4 or a>0 and m&8)
    for y in range(16):
        for x in range(16):
            n=ruis[y,x]; d=in_(x,y); rand=d and not in_(x,y,-1)
            if soort==0:                                         # hoopje korrels: dichte kern, losse korrels ernaast
                if d and not(rand and n<.22): c.p(x,y,R[2] if rand else R[0] if n<.12 else R[1] if n<.34 else R[3])
                elif in_(x,y,1.3) and n>.86: c.p(x,y,R[1])
            elif soort==1:                                       # vertrapt: alleen nog losse korrels
                if in_(x,y,1.2) and n<.3: c.p(x,y,R[2] if n<.2 else R[3])
            elif d and not(rand and n<.45): c.p(x,y,R[1] if rand else R[0] if n<.2 else R[2] if n>.72 else R[1])
    return c
# ---- de zaal
MENSEN=[]
def verf_(K,k,m,k_=None):
    """schaduw: vloer in masker m een tint donkerder"""
    a=K.g[k].a; q=a[...,:3].copy()
    for i in (0,1): a[m&(q==np.array(VLOER_[i],np.uint8)).all(-1),:3]=VLOER_[2]
    a[m&(q==np.array(VLOER_[2],np.uint8)).all(-1),:3]=DONKERV
LOS=[]                                                          # wat aan de wand hangt: (stand, x, y, voorwerp)
def hang(k,c,o,x,y): c.at(o,x,y); LOS.append((k,x,y,o))
DONKERV=hx('d4a070')[0]
def neer(K,k,o,x,y,dx=0,dy=0,d=11,sch=True,rond=False):
    """voorwerp met zijn schaduw op de vloer, rechts en onder de voet"""
    K.ding(k,o,x,y,dx,dy)
    X,Y=x*P+8-o.w//2+dx,y*P+P+dy; q=np.flatnonzero((o.a[-5:,:,3]>0).any(0)); m=np.zeros((H*P,W*P),bool)
    if sch and rond: a,b=q[0]+X,q[-1]+X; yy,xx=np.mgrid[0:H*P,0:W*P]; m=np.hypot((xx-(a+b)/2-2.5)/((b-a)/2+3),(yy-Y+3)/5.2)<1; verf_(K,k,m)      # ronde voet: ovale schaduw naar rechtsonder
    elif sch: q=np.flatnonzero((o.a[-9:,:,3]>0).any(0)); m[Y-d+2:Y+2,X+q[0]+2:X+q[-1]+4]=True; verf_(K,k,m)
def paal_(q,o):
    """verschuiving in px: op het muurtje, vrij van de voorrand; twee buren schuiven uit elkaar"""
    (x,y),(a,b)=q['cel'],q['naast']
    if y==b: return (1 if a<x else -1)*(-1),0        # opzij van de gang
    return {(OX+2):3,(OX+12):-3}.get(x,0),-VH-4
def eindje(K,k,q,g=None):
    """touwtje dat van een korf of touwpaal over de rand van het muurtje tot aan het midden van de gang hangt: waar dat hangt, springt het vuur over (Jordi, 30 dec: "niet meteen intuitief wat je specifiek in de fik moet zetten")"""
    (x,y),(a,b)=q['cel'],q['naast']; touw=g is not None
    if touw: K.eigenaar[b,a]=g if K.eigenaar[b,a]<0 else K.eigenaar[b,a]; assert K.eigenaar[b,a]==g,('gangcel hoort al bij iets anders',a,b)
    if touw and k: return                                       # doorgebrand
    dx,dy=paal_(q,0) if touw else (0,-9); X=x*P+8+dx; Y=y*P+P+dy-(6 if y==b else 4)
    if y==b: s=1 if a>x else -1; eind=a*P+(4 if s>0 else 11); rand=a*P+(-1 if s>0 else 16); pts=[(u,Y+(min(2,max(0,(u-rand)*s+2)))) for u in range(X+4*s,eind+s,s)]
    else: X+=3*touw; pts=[(X+(v//5)%2,v) for v in range(Y,b*P+5)]
    c=K.g[k]
    h=y==b; B=lambda u,v,r:(c.r(u-1,v-r,u+1,v+r,TOUW[4]) if h else c.r(u-r,v-1,u+r,v+1,TOUW[4]))
    for u,v in pts: B(u,v,2)
    u,v=pts[-1]; B(u,v,3)
    for i,(u,v) in enumerate(pts):                              # drie strengen breed, schuin gedraaid; de laatste drie px zijn een rafel van vijf breed
        n=2 if i>=len(pts)-3 else 1
        for t in range(-n,n+1): R=TOUW[3] if (n==1 and (i+t)%5==0) or (n==2 and t%2 and i==len(pts)-1) else TOUW[0] if t<0 else TOUW[1] if t==0 else TOUW[2]; c.p(u+(0 if h else t),v+(t if h else 0),R)
def teken():
    K=Zaal(W,H,2,'lont'); vl=np.zeros((H,W),bool); D=dict(zalen=[]); niche=[]; nis_=[]; mat=(DEURX,FY+2)
    vl[LY:LY+8,OX:OX+15]=True; vl[FY:FY+2,OX+3:OX+12]=True; vl[FY+2,DEURX]=True
    gang=np.zeros((H,W),bool); g=0
    for z,q in enumerate(ZALEN):
        o=OY[z]; r=randen(q['rij']); y1=o+4*(q['rij']-1); info=dict(rij=q['rij'],o=o,y1=y1,korven=[],touwen=[],S=(OX+6,y1),E=(OX+7,y1),vat=(OX+6,y1-1),mond=(OX+7,y1-1),emmer=(OX+8,y1-1),deur=(DEURX,o-1)); gi={}
        for t in range(len(q['t'])): gi[t]=g; g+=1
        for i,((a,b),(c,d)) in enumerate(r):
            s=q['s'][i]
            if s=='w': continue
            cs=[(OX+x,o+4*b) for x in range(CX[a],CX[c]+1)] if b==d else [(OX+CX[a],o+y) for y in range(4*b,4*d+1)]
            for x,y in cs: gang[y,x]=True
        for x in range(5,10): gang[y1,OX+x]=True
        for soort,l in (('korf',q['k']),('touw',q['t'])):
            for n,i in enumerate(l):
                c,p=ding_cel(r[i],z,i); wand=c[1]==o-1; (nis_ if wand else niche).append(c); (info['korven'] if soort=='korf' else info['touwen']).append(dict(cel=c,naast=p,wand=wand,**({} if soort=='korf' else dict(g=gi[n],n=n))))
        info['doelen']=[]
        for i,s in enumerate(q['s']):
            if s in('o','w'): continue
            (a,b),(c,d)=r[i]; n=s[1]
            if b==d: x=OX+CX[a]+2; cel=[(x,o+4*b),(x+1,o+4*b)]; info['doelen'].append(dict(s='bh',n=n,g=gi[n],cel=cel,plaat=(x+2,o+4*b-1)))
            else: x=OX+CX[a]; cel=[(x,o+4*b+k) for k in ((1,2,3) if s[0]=='b' else (2,))]; info['doelen'].append(dict(s=s[0]+('v' if s[0]=='b' else ''),n=n,g=gi[n],cel=cel,plaat=(x+(1,-1,1,-1)[a],o+4*b+2)))
        info['dg']=None; D['zalen'].append(info)
    for z,info in enumerate(D['zalen']):
        info['dg']=g; g+=1; x,y=info['deur']; vl[y-2:y+1,x]=True
    x=DEURX; vl[FY-3:FY,x]=True; vl|=gang
    ALK=[(OX+11,OY[0]+3),(OX+4,OY[1]+6),(OX+4,OY[2]+3)]             # alkoven voor mensen
    ALK=[a for a in ALK if not vl[a[1],a[0]]]; D['alk']=ALK
    for x,y in ALK: vl[y,x]=True
    # kamer = vloer plus de muurtjes ertussen; haard = stenen plaat onder de oven; werk = de werkplaats in zaal 2
    kamer=vl.copy(); berm=np.zeros((H,W),bool)
    for q in D['zalen']: kamer[q['o']:q['y1']+1,OX:OX+15]=True; berm[q['o']:q['y1']+1,OX:OX+15]=True
    wx,wy=OX+10,OY[1]+5; berm[wy+1:wy+4,wx+1:]=False
    for q in D['zalen']: berm[q['y1']-3:q['y1'],OX+6:OX+9]=False
    berm&=~vl; [berm.__setitem__((y,x),False) for x,y in ALK]
    for x,y in nis_: kamer[y,x]=True
    px=lambda q:np.repeat(np.repeat(q,P,0),P,1); m=px(kamer); bm=px(berm); wand=np.zeros_like(m); hoog=np.zeros(m.shape,int)
    for y in range(1,H):
        for x in range(W):
            if kamer[y,x] and not kamer[y-1,x]: h=26 if (x,y) in nis_ else 32; wand[y*P-h:y*P,x*P:x*P+P]=True; hoog[y*P-h:y*P,x*P:x*P+P]=np.arange(32-h,32)[:,None]
    for x,y in nis_: Y,X=y*P,x*P; m[Y:Y+P,X-2:X+P+2]=True; wand[Y-26:Y,X-2:X+P+2]=True; hoog[Y-26:Y,X-2:X+P+2]=np.arange(6,32)[:,None]      # nis iets ruimer dan de vuurschaal
    wand&=~m
    for y in range(H):                                          # hoeken van de muurtjes rond
        for x in range(W):
            if berm[y,x]:
                for dx in (-1,1):
                    for dy in (-1,1):
                        if not berm[y,x+dx] and not berm[y+dy,x]:
                            X,Y=x*P+(0 if dx<0 else 15),y*P+(0 if dy<0 else 15)
                            for i,j in ((0,0),(1,0),(0,1)): bm[Y-dy*j,X-dx*i]=False
    for q in D['zalen']:                                         # waar niets in de gang ernaast staat, is een muurtje aan weerszijden 2 px breder: dan staan de korven en palen vrij van de rand
        dicht_=[c for d in q['doelen'] if d['s']!='bh' for c in d['cel']]
        for x0,x1 in ((OX+1,OX+4),(OX+6,OX+8),(OX+10,OX+13)):
            for b in range(q['rij']-1):
                ys=range(q['o']+4*b+1,q['o']+4*b+4); Y0,Y1=ys[0]*P,ys[-1]*P+P
                if not berm[ys[0],x0]: continue
                if not any((x0-1,y) in dicht_ for y in ys): bm[Y0+2:Y1-2,x0*P-1]|=bm[Y0+2:Y1-2,x0*P]; bm[Y0:Y1,x0*P-2:x0*P]=bm[Y0:Y1,x0*P:x0*P+2]|bm[Y0:Y1,x0*P+2:x0*P+4]; bm[Y0:Y0+2,x0*P-2:x0*P]=False; bm[Y1-2:Y1,x0*P-2:x0*P]=False; bm[Y0,x0*P]=False; bm[Y1-1,x0*P]=False
                if berm[ys[1],x1] and not any((x1+1,y) in dicht_ for y in ys): X=x1*P+P; bm[Y0:Y1,X:X+2]=bm[Y0:Y1,X-4:X-2]; bm[Y0:Y0+2,X:X+2]=False; bm[Y1-2:Y1,X:X+2]=False
        for d in q['doelen']:
            if d['s']=='bh': (x_,y_)=d['cel'][0]; bm[y_*P-19:y_*P,x_*P+2:x_*P+30]=False
        for d in q['doelen']:                                    # naast een staande kuil wijkt het muurtje 2 px, dan is er vloer omheen
            if d['s']!='bv': continue
            x_,Y0,Y1=d['cel'][0][0],d['cel'][0][1]*P,d['cel'][-1][1]*P+P
            for X in (x_*P-2,x_*P+P):
                buur=X-1 if X<x_*P else X+2; ys=np.flatnonzero(bm[Y0:Y1,buur])+Y0
                if len(ys): bm[Y0:Y1,X:X+2]=False; g=np.split(ys,np.flatnonzero(np.diff(ys)>1)+1); [bm.__setitem__((slice(a,a+1),buur),False) or bm.__setitem__((slice(b,b+1),buur),False) for a,b in ((z[0],z[-1]) for z in g)]
    bm[(wy+1)*P:(wy+4)*P,(wx+1)*P-4:(wx+1)*P+4]=True
    for x,y in ALK: bm[y*P-2:y*P+P,x*P-2:x*P+P+2]=False; bm[y*P-2:y*P+P,x*P-6:x*P-2]&=berm[y,x-1]; bm[y*P-2:y*P+P,x*P+P+2:x*P+P+6]&=berm[y,x+1]
    vb=~bm; af=np.full(m.shape,99); onder=np.full(m.shape,99)
    for i in range(1,17): s_=np.zeros_like(vb); s_[:-i]=vb[i:]; onder[bm&s_]=np.minimum(onder[bm&s_],i)
    voor=bm&(onder<=VH); blad=bm&~voor; nb=~blad
    for j in range(-4,5):
        for i in range(-4,5): s_=np.roll(np.roll(nb,j,0),i,1)&blad; af[s_]=np.minimum(af[s_],max(abs(i),abs(j)))
    for k in range(2):
        a=K.g[k].a; K.dicht[k]=~vl; K.tex(k,m,VT,VLOER_); [K.dicht[k].__setitem__((y,x),True) for x,y in ALK]
        a[wand,:3]=np.array(MUUR,np.uint8)[M32[hoog[wand],K.xx[wand]%32]]; a[wand,3]=255
        sch=np.zeros_like(m)
        for dy in range(1,6): sch|=np.roll(wand,dy,0)
        for dy in range(1,5): sch|=np.roll(bm,dy,0)
        for dx in range(1,4): sch|=np.roll(np.roll(bm,dx,1),2,0)
        for x,y in nis_: Y,X=y*P,x*P; sch[Y:Y+P,X-2:X+P+2]=True
        verf_(K,k,sch&m&~bm)
        K.tex(k,blad,BT,BERM); a[voor,:3]=np.array(BERM,np.uint8)[BV[VH-onder[voor],K.xx[voor]%32]]
        for q,kl in ((1,BERM[0]),(2,BERM[0])): a[blad&(af==q),:3]=kl
        rand=bm&~(np.roll(bm,1,0)&np.roll(bm,-1,0)&np.roll(bm,1,1)&np.roll(bm,-1,1)); a[rand,:3]=BERM[4]
        bin_=m|wand; d=np.full(m.shape,99); n=6; b_=np.pad(bin_,n)      # dikke rand om de kamer, zoals in binnen.py
        for j in range(-n,n+1):
            for i in range(-n,n+1): q=b_[n+j:n+j+m.shape[0],n+i:n+i+m.shape[1]]&~bin_; d[q]=np.minimum(d[q],max(abs(i),abs(j)))
        for q,kl in ((1,MUUR[4]),(2,MUUR[2]),(3,MUUR[1]),(4,MUUR[1]),(5,MUUR[0]),(6,MUUR[4])): z_=d==q; a[z_,:3]=kl; a[z_,3]=255
        for x,y in nis_:
            Y,X=y*P,x*P; q=a[Y-26:Y,X-2:X+P+2]; q0=q[...,:3].copy(); [q.__setitem__(((q0==np.array(MUUR[i],np.uint8)).all(-1),slice(0,3)),MUUR[i+1]) for i in (0,1,2)]; q[0:2,:,:3]=MUUR[4]; K.g[k].r(X-3,Y-26,X-3,Y+15,MUUR[4]); K.g[k].r(X+P+2,Y-26,X+P+2,Y+15,MUUR[4])
        z_=wand&~(np.roll(bin_,1,1)&np.roll(bin_,-1,1)&np.roll(wand,1,1)&np.roll(wand,-1,1)); a[z_,:3]=MUUR[4]
        a[a[...,3]==0]=(0,0,0,255); K.ring=(d<=6)|~bin_
    # ---- per zaal: oven, vat, emmer, deur, korven, touwen, bruggen, hekken
    ov=stookoven(); vt=kruitvat(); em=emmer(); kf=korf()
    for z,info in enumerate(D['zalen']):
        o,y1=info['o'],info['y1']
        for k in range(2):
            c=K.g[k]; X,Y=(OX+6)*P,(y1-3)*P; plaatvloer(c,X,Y,48,48); m_=np.zeros(m.shape,bool); m_[Y+47:Y+50,X+3:X+49]=True; m_[Y+7:Y+49,X+47:X+50]=True; verf_(K,k,m_)
            K.ding(k,ov,OX+7,y1-1,0,-7); K.ding(k,vt,*info['vat'],0,-8); K.ding(k,em,*info['emmer'],0,-8)
            for q in info['korven']: neer(K,k,kf,*q['cel'],0,-9,rond=True)
            for q in info['touwen']: neer(K,k,touwpaal(q['n'],k),*q['cel'],*paal_(q,o),sch=False); K.eigenaar[q['cel'][1]-1:q['cel'][1]+1,q['cel'][0]]=q['g']
            x,y=info['deur']; X=x*P; Y=(y+1)*P
            for x0 in (X-5,X+16): c.r(x0,Y-24,x0+4,Y-1,STEEN[4]); c.r(x0+1,Y-24,x0+3,Y-2,STEEN[1]); c.r(x0+1,Y-24,x0+1,Y-2,STEEN[0]); c.r(x0,Y-6,x0+4,Y-1,STEEN[4]); c.r(x0+1,Y-5,x0+3,Y-2,STEEN[2])
            m_=np.zeros(m.shape,bool); m_[(y-2)*P:Y,X:X+P]=True; verf_(K,k,m_)
            K.ob[k].append((Y+1,X-7,Y-32,latei())); 
            if k==0: K.ding(k,deur_dicht(),x,y); K.dicht[0][y-1:y+1,x]=True
            K.eigenaar[y-1:y+1,x]=info['dg']
            for d in info['doelen']:
                (px_,py)=d['plaat']; d['s']=='v' and K.ding(k,merksteen(d['n']),px_,py,2 if px_ in (wx,OX+1) else -1,-10); xs=[q[0] for q in d['cel']]; ys=[q[1] for q in d['cel']]
                for q in d['cel']: K.eigenaar[q[1],q[0]]=d['g']
                X,Y=min(xs)*P,min(ys)*P
                if d['s']=='v':
                    K.eigenaar[Y//P-1,X//P]=d['g']; c.at(hek(0),X,Y)
                    if k: K.ding(k,hek(1),X//P,Y//P,0,-4); K.dicht[1][Y//P,X//P]=True
                    continue
                st=d['s']=='bv'; kuil(c,X+2,Y+20,12,25) if st else kuil(c,X+1,Y+2,30,12)
                if st:
                    if k: c.at(brugplank(16,17,0,True),X,Y); c.at(dek(14,34,True,d['n']),X+1,Y+14)
                    else: K.ding(k,brugplank(16,20,d['n']),X//P,Y//P,0,1); K.dicht[0][Y//P:Y//P+3,X//P]=True
                    K.eigenaar[Y//P+3,X//P]=d['g']
                elif k: c.at(dek(38,15,False,d['n']),X-3,Y+1); K.ding(k,brugplank(24,24,0,True),X//P,Y//P-1,8,0)
                else:
                    K.ding(k,brugplank(24,24,d['n']),X//P,Y//P-1,8,0); K.dicht[0][Y//P,X//P:X//P+2]=True
                    e=K.eigenaar[Y//P-2:Y//P+1,X//P-1:X//P+3]; e[e<0]=d['g']
        for k in range(2): [eindje(K,k,q) for q in info['korven']]; [eindje(K,k,q,q['g']) for q in info['touwen']]
        for c_ in (info['vat'],info['mond'],info['emmer']): K.dicht[:,c_[1],c_[0]]=True
    # ---- zaal van de leader
    cx=DEURX; y0=LY; LX=OX+11
    for k in range(2):
        c=K.g[k]; X,Y=cx*P,(y0+5)*P; c.r(X-4,Y,X+19,Y+47,ROOD[4]); c.r(X-3,Y,X+18,Y+47,ROOD[2]); c.r(X-1,Y,X+16,Y+47,ROOD[1])
        for q in range(0,48,8):
            for d in range(4): c.r(X+7-d,Y+q+d,X+8+d,Y+q+d,GOUD[1]); c.r(X+4+d,Y+q+d+4,X+11-d,Y+q+d+4,GOUD[2])
        X,Y=(cx-2)*P,(y0+3)*P+3; m_=np.zeros(m.shape,bool); m_[Y+4:Y+43,X:X+83]=True; verf_(K,k,m_); c.at(gd.podium(GLOED,t_vlam,tuple(ROOD[2])),X,Y)
        K.ding(k,bekken(oven_(34,48,.36,mond=9,raam=False),24),cx,y0+2,0,1); K.dicht[k][y0:y0+3,cx-2:cx+3]=True
        for x in (cx-3,cx+3): neer(K,k,gd.zuil(GLOED),x,y0+4); K.dicht[k][y0+4,x]=True
        for x in (cx-5,cx+5): neer(K,k,kf,x,y0+4,0,-9,rond=True); K.dicht[k][y0+4,x]=True
        zet=lambda o,x,y,w=1,dx=0,dy=0,rond=False:(neer(K,k,o,x,y,8*(w-1)+dx,dy,rond=rond),K.dicht[k].__setitem__((y,slice(x,x+w)),True))
        # leader: twee kasten met gebakken potten tegen de achterwand, twee cactussen in de hoeken
        zet(bn.kast(2,wat='potten'),OX,y0,2); zet(bn.kast(2,wat='potten',seed=2),OX+13,y0,2); [zet(bn.plant('cactus'),x,y0+7,1,dx,rond=True) for x,dx in ((OX,4),(OX+14,-4))]
        hang(k,c,lift(True),LX*P-4,y0*P-32); hang(k,c,raam(),(OX+3)*P-6,y0*P-29)
        # voorhal
        X,Y=mat[0]*P,mat[1]*P; c.at(gd.mat(),X,Y)
        for x in (DEURX-1,DEURX+1): neer(K,k,gd.zuil(GLOED),x,FY); K.dicht[k][FY,x]=True
        hang(k,c,lift(False),(OX+10)*P-4,FY*P-32); hang(k,c,raam(),(OX+4)*P-6,FY*P-29); [zet(bn.kruik(),x,FY+1,rond=True) for x in (OX+3,OX+11)]
        # zaal 1: drie gelijke potten te drogen op het muurtje; zaal 2: de werkplaats van de pottenbakker (tafel, kruk, stapel stenen); zaal 3 heeft de drukste puzzel en blijft leeg
        for i in range(3): K.ding(k,bn.kruik(h=7),OX+10+i,OY[0]+1,3+i*5,4)
        zet(bn.bovenop(bn.tafel(2),(bn.kruik(KLEI,KLEI,h=7),7,13)),wx+1,wy+3,2,5,-2); zet(bn.kruk(),wx+3,wy+3,1,10,-4,rond=True)
        neer(K,k,stenen(),wx+3,wy+1,7,0,6)
        # één ding per wandstuk: een raam, behalve waar een korf staat
        for q in D['zalen']:
            for x in (OX+2,OX+12):
                if (x,q['o']-1) not in nis_: hang(k,c,raam(),x*P-6,q['o']*P-29)
    for k in range(2): [een_lijn(o) for _,_,_,o in K.ob[k] if NAAM(o)!='zuil']
    D.update(mat=mat,leader=(cx,y0+4),lift_in=(OX+10,FY-1),lift_uit=(LX,LY-1),leiderkorven=[(cx-5,y0+4),(cx+5,y0+4)],leidermond=(cx,y0+2)); K.gedrag[mat[1],mat[0]]=MBN['MB_SOUTH_ARROW_WARP']; K.gang=gang; K.vl=vl; K.kant=bm&((af<=1)|voor|rand); K.los=LOS
    return K,D
def overlap(K,D,lucht=1):
    """bewijst op getekende pixels dat voorwerpen elkaar niet raken (minstens `lucht` px ertussen), niet over de rand van de kamer steken en niet over de rand van een muurtje; mensen en podium tellen mee"""
    fout=[]; X,Y=(DEURX-2)*P,(LY+3)*P+3; pod=C(80,40); pod.r(0,0,79,39,STEEN[1]); pod.naam='podium'
    for k in range(2):
        T=[(o,x,y) for _,x,y,o in K.ob[k]]+[(o,x,y) for q,x,y,o in K.los if q==k]+[(pod,X,Y)]; M=[]
        for n,x,y,_ in MENSEN: q=Image.open(REPO+f'graphics/object_events/pics/people/{n}.png').crop((0,0,16,32)); o=C(16,32); o.a[np.array(q)>0]=255; o.naam=n; T.append((o,x*P,y*P-16))
        for o,x,y in T:
            m=np.zeros((H*P,W*P),bool); q=o.a[...,3]>0; y0=max(0,y); m[y0:y+o.h,x:x+o.w]=q[y0-y:]; M.append(m); n=int((m&K.ring).sum()); n and fout.append((NAAM(o),'rand van de kamer',x//P,(y+o.h-1)//P,n,k))
            if NAAM(o) in OPBLOK: voet=m.copy(); voet[:y+o.h-6]=False; n=int((voet&K.kant).sum()); n and not (k_:=[z for z in D['zalen'] if any(t['wand'] and t['cel'][0]==x//P and abs(t['cel'][1]-(y+o.h-1)//P)<2 for t in z['korven'])]) and fout.append((NAAM(o),'rand van het muurtje',x//P,(y+o.h-1)//P,n,k))
        for i in range(len(T)):
            d=M[i].copy()
            for _ in range(lucht): d=d|np.roll(d,1,0)|np.roll(d,-1,0)|np.roll(d,1,1)|np.roll(d,-1,1)
            for j in range(i):
                n=int((d&M[j]).sum()); a,b=NAAM(T[i][0]),NAAM(T[j][0])
                if n and {a,b}!={'deur_dicht','latei'}: fout.append((a,b,T[i][1]//P,(T[i][2]+T[i][0].h-1)//P,n,k))      # deur en balk erboven zijn samen één ding
    for f in fout: print('  overlap',*f)
    assert not fout or sys.argv[1:2]==['snel'],('voorwerpen raken elkaar',len(fout)); print('overlap:',len(fout))
OPBLOK=('korf','touwpaal','merksteen','potje')
def NAAM(o): return getattr(o,'naam',f'{o.w}x{o.h}')
def _naam(f,n):
    def g(*a,**k): o=f(*a,**k); o.naam=n; return o
    return g
for _n in 'korf touwpaal merksteen brugplank hek emmer kruitvat stookoven deur_dicht latei lift stenen'.split(): globals()[_n]=_naam(globals()[_n],_n)
def raam(): return bn.raam_(uit='bergen',gord=ROOD)
def plaatvloer(c,X,Y,w,h):
    """stenen plaat waar de oven op staat: bovenvlak van grote tegels, voorrand van 4 px"""
    R=PLAAT; c.r(X,Y,X+w-1,Y+h-1,LIJN); c.r(X+1,Y+1,X+w-2,Y+h-6,R[1]); c.r(X+1,Y+1,X+w-2,Y+1,R[0]); c.r(X+1,Y+1,X+1,Y+h-6,R[0]); c.r(X+1,Y+h-5,X+w-2,Y+h-5,R[0]); c.r(X+1,Y+h-4,X+w-2,Y+h-2,R[2])
    for i in range(X+11,X+w-4,11): c.r(i,Y+2,i,Y+h-6,R[2]); c.r(i,Y+h-4,i,Y+h-2,R[3])
    for j in range(Y+10,Y+h-8,10): c.r(X+2,j,X+w-3,j,R[2])
PLAAT=STEEN
BT=np.ones((32,32),int)                                         # bovenkant van een lemen muurtje: aangesmeerd leem met hier en daar een streek
for _x,_y,_n,_i in ((5,6,5,0),(20,12,6,0),(12,22,4,0),(26,27,4,0),(24,4,3,2),(3,14,4,2),(16,18,3,2),(6,28,4,2)): BT[_y,_x:_x+_n]=_i
VH=7; BV=np.full((VH,32),2); BV[0]=1; BV[6]=3; BV[3]=3; BV[1:3,7::16]=3; BV[4:6,15::16]=3      # voorkant van een muurtje: twee lagen steen
def kuil(c,X,Y,w,h):
    """kuil in de vloer: donkere rand met ronde hoeken, achterin zie je de wand naar beneden gaan, daaronder de kolen; de vloer vangt licht langs de voorrand"""
    for y in range(h):
        for x in range(w):
            r=max(0,2-min(x,w-1-x))+max(0,2-min(y,h-1-y))
            if r>2: continue
            rand=r==2 or x in(0,w-1) or y in(0,h-1); a,b=X+x,Y+y
            if rand: c.p(a,b,MUUR[4])
            elif y<6: c.p(a,b,MUUR[4] if y==5 or (y==3 or (a+(y>3)*3)%6==0) else MUUR[3] if y>1 else KOOL[4])
            else: q=brok(x+(5-w%6)//2,y-6); K_=KOLEN[(x//6+y//5)%2]; c.p(a,b,KOOL[4] if x in(1,w-2) else (K_[0] if (x+y*2)%7<3 else K_[1],KOOL[4],K_[2])[q])
    c.r(X+2,Y+h,X+w-3,Y+h,VLOER_[0])
def bouw(K,uit,log=print):
    """als Zaal.bouw, met onderaan een strook met alle stukjes kruit: die staan niet op de kaart, alleen in de tegelset"""
    s=K; EX=6
    for k in range(s.n):
        for v,x,y,o in sorted(s.ob[k],key=lambda t:t[0]): s.b[k].at(o,x,y)
    g2,b2=C(W*P,EX*P),C(W*P,EX*P); g2.r(0,0,W*P-1,EX*P-1,(0,0,0)); plek=[]; gba.BESCHERM.clear()
    for q in range(3):
        for m in range(16): i=q*16+m; x,y=i%W,i//W; b2.at(kruit(q,m),x*P,y*P); plek.append((x,y))
    n=s.n; G=np.vstack([g.a for g in s.g]+[g2.a]); B=np.vstack([b.a for b in s.b]+[b2.a]); leeg=G[...,3]==0; G[leeg]=(0,0,0,255); d=np.vstack(list(s.dicht)+[np.ones((EX,W),bool)]); HT=H*n+EX; s.getekend=np.where(B[...,3:]>0,B[...,:3],G[...,:3])[:H*n*P]
    s.delen=kleuren_delen(G,B,s.naam,log=log); gba.PROEF=400; [gba.BESCHERM.add(B[(H*n*2+j)*8:(H*n*2+j)*8+8,i*8:i*8+8].tobytes()) for j in range(2*EX) for i in range(2*W)]
    over=(B[...,3]>0).reshape(HT,P,W,P).any((1,3))&~d; r=gba.compileer(G,B,uit,s.naam,over,log,np.vstack([s.gedrag]*n+[np.zeros((EX,W),int)])); beeld,_=gba.render(uit); s.beeld=beeld[:H*n*P]
    mm=np.fromfile(uit+'/map.bin','<u2').reshape(HT,W); mp=mm[:H*n].reshape(n,H,W); mt=np.fromfile(uit+'/metatiles.bin','<u2').reshape(-1,8); wis={}; gelijk=0
    for y in range(H):
        for x in range(W):
            if (mp[0,y,x],s.dicht[0,y,x])!=(mp[1,y,x],s.dicht[1,y,x]): e=int(s.eigenaar[y,x]); e=e if e>=0 else next((int(s.eigenaar[y+j,x+i]) for j,i in ((1,0),(0,1),(0,-1),(1,1),(1,-1),(2,0)) if 0<=y+j<H and 0<=x+i<W and s.eigenaar[y+j,x+i]>=0),-1); assert e>=0,('wisselende cel zonder groep',x,y); wis.setdefault(e,[]).append((x,y,[(int(mp[k,y,x]),int(s.dicht[k,y,x])) for k in range(n)]))
    (mp[0]|s.dicht[0].astype('<u2')<<10|3<<12).astype('<u2').tofile(uit+'/zaal.bin'); s.uit=dict(W=W,H=H,rand=int(mp[0][H-1,0]),wissels=wis,kruit=[[int(v) for v in mt[mm[H*n+y,x]][4:]] for x,y in plek]); return r
def vlammen(map_):
    """sprites: grote vlam 16x32 (korven, vuurmond, kop van de lont) en kleine 16x16 (de staart), elk vier beelden onder elkaar"""
    os.makedirs(map_,exist_ok=True); PAL=[(80,200,120)]+GLOED+[(255,255,255)]; PAL+=[(0,0,0)]*(16-len(PAL))
    def beeld(w,h,H_,f,B):
        a=np.zeros((h,w),np.uint8); yb=h-1; X=(w-1)/2
        def vorm(k,sx,y0,H1,B1):
            for y in range(h):
                q=(yb-y0-y)/H1
                if not 0<=q<1: continue
                br=B1*(1-q)**.62*(min(1,(q+.12)*3.2))**.6; s=sx+math.sin(q*3.6+f*math.pi/2+k)*2.1*q*(w/16)
                for x in range(w):
                    if abs(x-X-s)<=br: a[y,x]=k
        vorm(4,0,0,H_*(1,.92,1.04,.95)[f],B); vorm(3,0,1,H_*(.8,.78,.82,.74)[f],B*.78); vorm(2,0,1,H_*(.55,.5,.58,.52)[f],B*.56); vorm(1,0,1,H_*(.3,.27,.32,.28)[f],B*.36)
        for i,(x,y) in enumerate(((4,-1),(-4,2),(3,3),(-3,0))):      # vonk
            if i==f: yy=int(yb-H_*.98-y*.5+2); xx=int(X+x*w/16); 0<=yy<h and a.__setitem__((yy,xx),2 if h>16 else 3)
        return a
    for n,w,h,H_,B in (('vlam',16,32,23,6.2),('vlammetje',16,16,10,4.1)):
        im=Image.fromarray(np.vstack([beeld(w,h,H_,f,B) for f in range(4)])); im.putpalette(sum([list(c) for c in PAL],[])); im.save(f'{map_}{n}.png',bits=4)
# ---- de puzzel op de echte cellen
def controle(K,D,wissels):
    """rekent elke zaal na: alle routes zonder kruising vanaf het vat, in elke stand van de touwen; geeft het pad van de kortste oplossing"""
    pad=[]; NB=((0,-1),(0,1),(-1,0),(1,0)); hier=D['mat']; mens={(m[1],m[2]) for m in MENSEN}
    def vrij(st,x,y):
        e=K.eigenaar[y,x]; return 0<=x<W and 0<=y<H and (x,y) not in mens and not K.dicht[1 if e>=0 and e in st else 0][y,x]
    def loop(st,a,b):
        van={a:None}; q=[a]
        for c in q:
            if c==b: break
            for dx,dy in NB:
                n=(c[0]+dx,c[1]+dy)
                if n not in van and vrij(st,*n): van[n]=c; q.append(n)
        if b not in van: return None
        u=[]
        while b is not None: u.append(b); b=van[b]
        return u[::-1]
    af=set()                                                    # groepen die door zijn (touwen en deuren)
    for z,q in enumerate(D['zalen']):
        S,E=tuple(q['S']),tuple(q['E']); ding={}
        for i,k in enumerate(q['korven']): ding[tuple(k['cel'])]=('k',i)
        for k in q['touwen']: ding[tuple(k['cel'])]=('t',k['g'])
        def routes(st):
            uit={}; weg=[S]; gez={S}; sys.setrecursionlimit(9999)
            bereik_=set(); [bereik_.add(c) for c in [S]]
            def f(c,k,t):
                for dx,dy in NB:
                    o=ding.get((c[0]+dx,c[1]+dy))
                    if o: k,t=(k|{o[1]},t) if o[0]=='k' else (k,t|{o[1]})
                if c==E: key=(k,t); (key not in uit or len(uit[key])>len(weg)) and uit.__setitem__(key,list(weg)); f.n+=1; return
                for dx,dy in NB:
                    n=(c[0]+dx,c[1]+dy)
                    if n not in gez and q['o']<=n[1]<=q['y1'] and vrij(st,*n): gez.add(n); weg.append(n); f(n,k,t); weg.pop(); gez.discard(n)
            f.n=0; f(S,frozenset(),frozenset()); return uit,f.n
        A=frozenset(af); dist={A:0}; vor={}; qu=[A]; win=[]; naar={}; nr={}
        for st in qu:
            u,nr[st]=routes(st); naar[st]=set()
            for (k,t),w in u.items():
                n=st|t; naar[st].add(n)
                if len(k)==len(q['korven']): win.append((dist[st]+1,st,n,w))
                if n not in dist: dist[n]=dist[st]+1; vor[n]=(st,w); qu.append(n)
        assert win,('niet oplosbaar',z); win.sort(key=lambda t:(t[0],len(t[3]))); kan={w[1] for w in win}
        while True:
            x={s for s in naar if s not in kan and naar[s]&kan}
            if not x: break
            kan|=x
        # nooit vast: in elke stand kom je overal waar je kunt lopen ook weer terug bij de emmer (de standen wisselen alleen terwijl je bij de oven staat), en na winst is de deur bereikbaar
        for s in dist: assert loop(s,S,tuple(q['E'])) and vrij(s,q['emmer'][0],q['emmer'][1]+1)
        boven=(q['deur'][0],q['deur'][1]-2)
        for _,_,n,_ in win: assert loop(n|{q['dg']},E,boven),('deur onbereikbaar na winst',z)
        print('zaal',z+1,'standen',len(dist),'zonder uitweg',len(set(dist)-kan),'winnende routes',len(win),'minst aantal keer',win[0][0],'routes in het begin',nr[A]); assert win[0][0]==ZALEN[z]['keer']
        keten=[(win[0][1],win[0][3])]; s=win[0][1]
        while s in vor: s,w=vor[s]; keten.append((s,w))
        for i,(st,w) in enumerate(keten[::-1]): pad.append(['loop',loop(st,hier,S)]); pad.append(['kruit',w]); hier=E
        af=set(win[0][2])|{q['dg']}
        q['oplossing']=len(keten)
    pad.append(['loop',loop(af,hier,(D['leader'][0],D['leader'][1]+1))]); return pad
MENSEN+=[('gym_guy',OX+5,FY+1,"Welcome to the kiln Gym! See the barrel next to the fire? Yes, it is powder. Yes, next to the fire.|Grab a bag, walk a lap and come back to the kiln. Anything with a bit of rope hanging into the path will catch fire.|Bowls light up. Posts lose their rope, and then a bridge drops or a gate jumps up.|All the bowls in a room have to burn in one go, or they fizzle out."),
         ('hiker',OX+11,OY[0]+3,"Do not cross your own trail! The flame is lazy. It takes the shortcut and skips the whole loop.|I have relit this place eleven times. Ask me how I know."),
         ('expert_f',OX+4,OY[1]+6,"Each rope holds something. The sign on the post tells you what.|Some ropes hold up a bridge. Some hold down a gate. I would look before I burn."),
         ('camper',OX+4,OY[2]+3,"Zzz... I sleep with my eyes open. It is a gift. Mind the bowls... Zzz...")]
def schets(K,D,uit):
    """`lont.py snel uit.png`: beide standen naast elkaar zoals getekend, met mensen en vlammen, zonder om te zetten naar tegels"""
    v=[]
    for k in range(2):
        c=C(W*P,H*P); c.at(K.g[k],0,0)
        for yb,x,y,o in sorted(K.ob[k],key=lambda t:t[0]): c.at(o,x,y)
        z=Image.fromarray(c.a.astype(np.uint8),'RGBA')
        for n,x,y,_ in MENSEN:
            q=Image.open(REPO+f'graphics/object_events/pics/people/{n}.png').crop((0,0,16,32)); z.paste(q.convert('RGB'),(x*P,y*P-16),Image.fromarray(((np.array(q)>0)*255).astype(np.uint8)))
        def vlam(n,h,x,y): q=Image.open(REPO+f'graphics/gym_lont/{n}.png').crop((0,0,16,h)); z.paste(q.convert('RGB'),(x,y),Image.fromarray(((np.array(q)>0)*255).astype(np.uint8)))
        for q in D['zalen']: vlam('vlammetje',16,q['mond'][0]*P,q['mond'][1]*P-8+OVENVLAM); k and [vlam('vlam',32,t['cel'][0]*P,t['cel'][1]*P-30) for t in q['korven']]
        vlam('vlammetje',16,D['leidermond'][0]*P,D['leidermond'][1]*P-8+LEIDERVLAM); [vlam('vlam',32,x*P,y*P-30) for x,y in D['leiderkorven']]; v.append(np.array(z.convert('RGB')))
    Image.fromarray(np.hstack(v)).save(uit); sys.exit()
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); overlap(K,D); pad=controle(K,D,None); sys.argv[1:2]==['snel'] and schets(K,D,sys.argv[2]); bouw(K,U); D['mensen']=MENSEN
    x,y=D['zalen'][0]['deur']; K.deurplek=(x*P+4,y*P-3); levend(K,D,U,K.getekend,sys.argv[2] if len(sys.argv)>2 else None); K.klaar(U,**D,pad=pad); a=K.beeld; vlammen(REPO+'graphics/gym_lont/'); z=Image.fromarray(a[:H*P]).convert('RGBA')
    def vlam(n,h,x,y): v=Image.open(REPO+f'graphics/gym_lont/{n}.png').crop((0,0,16,h)); m=Image.fromarray(((np.array(v)>0)*255).astype(np.uint8)); z.paste(v.convert('RGB'),(x,y),m)
    for q in D['zalen']: vlam('vlammetje',16,q['mond'][0]*P,q['mond'][1]*P-8+OVENVLAM)
    vlam('vlammetje',16,D['leidermond'][0]*P,D['leidermond'][1]*P-8+LEIDERVLAM); [vlam('vlam',32,x*P,y*P-30) for x,y in D['leiderkorven']]
    z.convert('RGB').resize((W*P*2,H*P*2),0).save(UIT+'zaal.png')
    if len(sys.argv)>1: Image.fromarray(np.hstack([a[:H*P],a[H*P:]])).save(sys.argv[1])
