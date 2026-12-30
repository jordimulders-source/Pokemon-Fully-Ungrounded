"""Zet het filmpje van La Caltura (variant B van sfeerfilm.py, gekozen door Jordi op 30 dec) om naar bestanden voor de ROM.
Uitvoer: graphics/arrival/caltura_*.bin en src/data/fu_arrival_caltura.h (src/fu_arrival.c speelt het af).
Gebruik: python3 tools/concept/sfeer_rom.py"""
import os,itertools
from sfeerfilm import *
REPO=os.path.normpath(R_+'/../..'); UIT=REPO+'/graphics/arrival'; os.makedirs(UIT,exist_ok=True)
rgb=lambda c:(int(c[0])>>3)|(int(c[1])>>3)<<5|(int(c[2])>>3)<<10
FPS=60; DUUR=5.4
def tegel(q): return (q[:,::2]|q[:,1::2]<<4).astype(np.uint8).tobytes()                      # 8x8 -> 32 bytes
def raak(a): return a[...,3]>0
def kleurbeeld(a):
    """RGBA -> 15-bits kleur, -1 = doorzichtig"""
    a=a.astype(int); return np.where(raak(a),(a[...,0]>>3)|(a[...,1]>>3)<<5|(a[...,2]>>3)<<10,-1)
def afst(a,b): return sum(((a>>s&31)-(b>>s&31))**2 for s in(0,5,10))
# ------------------------------------------------ achtergrond: lucht, bergen, land
class Bg:
    def __init__(s): s.vel=[bytes(32)]; s.idx={bytes(32):0}; s.pal=[]
    def tegels(s,img,pals,eerste,geen=None):
        """img h x 240; geeft kaart (rijen x 32)"""
        h=img.shape[0]; K=np.zeros((h//8,32),np.uint16); fout=0
        for ty,tx in sorted(((a,b) for a in range(h//8) for b in range(30)),key=lambda q:not(geen and q in geen)):
            if 1:
                c=img[ty*8:ty*8+8,tx*8:tx*8+8]; S={int(k) for k in np.unique(c) if k>=0}
                if not S: continue
                def kost(p): return sum(min(afst(k,q) for q in p)*int((c==k).sum()) for k in S-set(p))
                p=0 if geen and (ty,tx) in geen else min(range(len(pals)),key=lambda i:kost(pals[i])); P=pals[p]; lut={k:(P.index(k) if k in P else min(range(len(P)),key=lambda i:afst(k,P[i])))+1 for k in S}; lut[-1]=0
                fout+=sum(int((c==k).sum()) for k in S-set(P)); q=np.vectorize(lut.get)(c).astype(np.uint8)
                if geen and (ty,tx) in geen: geen[ty,tx]=(len(s.vel),p,q); s.vel.append(tegel(q)); K[ty,tx]=len(s.vel)-1|(p+eerste)<<12; continue
                for hf,vf in itertools.product((0,1),(0,1)):
                    z=q[::-1] if vf else q; z=z[:,::-1] if hf else z
                    if tegel(z) in s.idx: K[ty,tx]=s.idx[tegel(z)]|hf<<10|vf<<11|(p+eerste)<<12; break
                else: s.idx[tegel(q)]=len(s.vel); s.vel.append(tegel(q)); K[ty,tx]=len(s.vel)-1|(p+eerste)<<12
        print('vervangen pixels',fout); return K
def paletten(img,n,vast=(),nat=()):
    """verdeelt de kleuren over n paletten van 15 met zo weinig mogelijk zichtbaar verschil; vast = kleuren die in palet 0 horen, voor de tegels in nat"""
    kl=sorted({int(k) for k in np.unique(img) if k>=0}); nr={k:i for i,k in enumerate(kl)}; A=np.array([[afst(a,b) for b in kl] for a in kl],float); T=[]; is0=[]
    for y in range(0,img.shape[0]//8*8,8):
        for x in range(0,240,8):
            c=img[y:y+8,x:x+8]; v=np.zeros(len(kl)); [v.__setitem__(nr[int(k)],m) for k,m in zip(*np.unique(c,return_counts=True)) if k>=0]
            if v.any(): T.append(v); is0.append((y//8,x//8) in nat)
    T=np.array(T); is0=np.array(is0); V=[nr[k] for k in vast]; best=(9e18,None)
    for poging in range(24):
        r=np.random.default_rng(poging); P=[list(V)]+[[] for _ in range(n-1)]
        for q in sorted(range(len(T)),key=lambda q:-(T[q]>0).sum()+r.random()*(poging%6)):
            S=set(np.nonzero(T[q])[0]); kan=[(len(S-set(p)),-len(p),i) for i,p in enumerate(P) if len(set(p)|S)<=15 and (i==0 or not is0[q])]
            if kan: P[min(kan)[2]]=list(set(P[min(kan)[2]])|S)
        for ronde in range(12):
            K=np.array([(T*A[:,p].min(1)).sum(1) if p else np.full(len(T),9e9) for p in P]); K[1:,is0]=9e12; w=K.argmin(0); tot=K.min(0).sum()
            if tot<best[0]: best=(tot,[list(p) for p in P])
            if tot==0: break
            for i in range(n):
                H_=T[w==i].sum(0); p=list(V) if i==0 else []
                while len(p)<min(15,max(1,int((H_>0).sum()))) or not p:
                    nu=A[:,p].min(1) if p else np.full(len(kl),2000.); win=[(H_*np.maximum(0,nu-A[:,c])).sum() if c not in p else -1 for c in range(len(kl))]
                    if p and max(win)<=0: break
                    p.append(int(np.argmax(win)))
                P[i]=p
    print('paletten',[len(p) for p in best[1]],'fout',best[0]); return [[*map(int,vast)]+sorted(kl[c] for c in p if kl[c] not in vast) if i==0 else sorted(kl[c] for c in p) for i,p in enumerate(best[1])]
bg=Bg()
# lijn: tegel 1 = trapje met streepjes van 1 tot 8 breed (rij r = r+1 pixels)
q=np.zeros((8,8),np.uint8)
for r in range(8): q[r,:r+1]=1
bg.vel.append(tegel(q)); PAL0=[rgb(WLK[0]),rgb(STEEN[4])]; PAL0=[PAL0[1],PAL0[0]]            # 1 = kabel, 2 = wolkenwit
lu=kleurbeeld(np.dstack([LU,np.full((H,W),255,np.uint8)])); be=kleurbeeld(BE)[:,:240]; h_=be.shape[0]//8*8; be=be[:h_]
kla=KLA.copy()
for a,b in zip(*[[(x,57+7*math.sin(math.pi*(x-96)/62)) for x in range(96,159)][i:] for i in (0,1)]):         # blauwe kabel ligt vast in het land
    n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))+1
    for i in range(n+1): kla[int(round(a[1]+(b[1]-a[1])*i/n)),int(round(a[0]+(b[0]-a[0])*i/n))]=(*STEEN[3],255)
# lichtstrepen op het water: per pixel wanneer hij oplicht (een klok van 256 stappen per ronde)
WIT,LICHT=rgb(WAT[0]),rgb(WAT[1]); punt=[]
for (u,f,br,wit) in BAAN:
    L=5+6*br*4; k=WM&(np.abs(WU-u-.06*np.sin(WV*.35+f*9))<br*.42)&(np.arange(H)[:,None]>84)
    for y,x in np.argwhere(k): punt.append((int(y),int(x),round((WV[y,x]-L/2-f*80)%84*256/84)%256,max(1,round(L*256/84)),bool(wit and y<122)))
nat={(y//8,x//8):None for y,x,*_ in punt}; la=kleurbeeld(kla)
W0={int(k) for t in nat for k in np.unique(la[t[0]*8:t[0]*8+8,t[1]*8:t[1]*8+8]) if k>=0}|{WIT,LICHT}; print('kleuren rond het water',len(W0))
if len(W0)>15:                                                                                    # zeldzame kleuren naast het water samenvoegen
    tel={k:sum(int((la[t[0]*8:t[0]*8+8,t[1]*8:t[1]*8+8]==k).sum()) for t in nat) for k in W0}; tel[WIT]=tel[LICHT]=9e9
    houd=set(sorted(W0,key=lambda k:-tel[k])[:15])
    for t in nat:
        c=la[t[0]*8:t[0]*8+8,t[1]*8:t[1]*8+8]
        for k in set(map(int,np.unique(c)))-houd-{-1}: c[c==k]=min(houd,key=lambda q:afst(k,q))
    W0=houd
la0=la.copy(); LP=paletten(la,11,sorted(W0),nat); MP=paletten(be,1); SP=paletten(lu,3)
Kla=bg.tegels(la,LP,1,nat); Kbe=bg.tegels(be,MP,12); Klu=bg.tegels(lu,SP,13); 
zie=np.zeros((160,240,3),np.uint8)
for ty in range(20):
    for tx in range(30):
        e=int(Kla[ty,tx]); b=np.frombuffer(bg.vel[e&1023],np.uint8).reshape(8,4); q=np.zeros((8,8),int); q[:,::2]=b&15; q[:,1::2]=b>>4
        q=q[:,::-1] if e&1024 else q; q=q[::-1] if e&2048 else q; P=[0]+LP[(e>>12)-1]+[0]*15
        for y in range(8):
            for x in range(8): v=P[q[y,x]] if q[y,x] else 31775; zie[ty*8+y,tx*8+x]=[(v&31)*8,(v>>5&31)*8,(v>>10)*8]
Image.fromarray(zie).resize((1200,800),0).save('/tmp/sfeer_land.png') if '-v' in sys.argv else None
print('bg-tegels',len(bg.vel)); assert len(bg.vel)<=1024
eerste=min(v[0] for v in nat.values()); n_nat=len(nat); assert sorted(v[0] for v in nat.values())==list(range(eerste,eerste+n_nat))
assert all(v[1]==0 for v in nat.values()),'water niet in palet 1'
PUNT=sorted(((nat[y//8,x//8][0]-eerste)*64+(y%8)*8+x%8|0,s|(l|wit<<7)<<8) for y,x,s,l,wit in punt); print('waterpunten',len(PUNT),'tegels',n_nat); assert n_nat*64<65536
# ------------------------------------------------ sprites
OP0=[rgb(c) for c in WLK]+[rgb((248,248,248)),rgb((40,24,56))]                                     # wolken + letters
def index(a,P): k=kleurbeeld(a); return np.vectorize(lambda v:0 if v<0 else P.index(int(v))+1)(k).astype(np.uint8)
VORM={(8,16):(2,0),(16,16):(0,1),(32,32):(0,2),(64,64):(0,3),(32,16):(1,2),(64,32):(1,3),(32,64):(2,3)}
class Obj:
    """sprite-tegels met hergebruik van gelijke blokken"""
    def __init__(s,start): s.data=b''; s.idx={}; s.start=start
    def blok(s,q):
        b=b''.join(tegel(q[y:y+8,x:x+8]) for y in range(0,q.shape[0],8) for x in range(0,q.shape[1],8)); k=(q.shape,b)
        if k not in s.idx: s.idx[k]=s.start+len(s.data)//32; s.data+=b
        return s.idx[k]
def stukken(o,q,ox,oy,fijn):
    """q (index) opdelen in 32x32, met 16x16 waar dat ruimte scheelt; geeft (dx,dy,tegel,vorm)"""
    h,w=q.shape; g=np.zeros((-(-(h+oy)//32)*32,-(-(w+ox)//32)*32),np.uint8); g[oy:oy+h,ox:ox+w]=q; R=[]
    for y in range(0,g.shape[0],32):
        for x in range(0,g.shape[1],32):
            b=g[y:y+32,x:x+32]; v=[(i,j,b[j:j+16,i:i+16]) for j in(0,16) for i in(0,16) if b[j:j+16,i:i+16].any()]
            if not v: continue
            nieuw=len({z.tobytes() for *_,z in v if ((16,16),b''.join(tegel(z[a:a+8,c:c+8]) for a in(0,8) for c in(0,8))) not in o.idx})
            if nieuw<=4-fijn: R+=[(x+i-ox,y+j-oy,o.blok(z),(16,16)) for i,j,z in v]
            else: R.append((x-ox,y-oy,o.blok(b),(32,32)))
    return R
VOOR=((-70,-10,150,11,-150,.35),(150,16,160,12,170,.4),(-60,70,170,13,-190,.75),(90,100,180,14,190,.8),(-20,44,110,15,-150,.3))
LUCHT=((18,8,46,2,2.2),(196,4,58,5,2.8),(92,26,26,8,1.4),(150,2,30,3,1.8))
def bank():
    d=np.zeros((160,400,4),np.uint8)
    for i,(y,w,s) in enumerate(((-30,130,31),(22,140,32),(70,130,33),(112,150,34))):
        for a,x,Y in ((WO(w,s),100+(i%2)*14-6,y),(WO(w,s+7),118-(i%2)*14,y+22)):
            h,b=a.shape[:2]; y0=max(0,Y); y1=min(160,Y+h); k=raak(a[y0-Y:y1-Y]); d[y0:y1,x:x+b][k]=a[y0-Y:y1-Y][k]
    return d
BK=bank(); k=raak(BK); L_=min(int(np.argmax(r)) for r in k); R_x=max(399-int(np.argmax(r[::-1])) for r in k)
wit=np.all(BK[...,:3]==WLK[0],2)&k; mid=(L_+R_x)//2
li=np.where(k,1,0); 
STL=index(BK[:,L_:L_+64],OP0); STR=index(BK[:,R_x-63:R_x+1],OP0)
def dicht(s,kant):
    """binnenkant van de strook volledig wit maken, zodat hij op het witte vlak aansluit"""
    s=s.copy()
    for y in range(160):
        r=s[y] if kant=='L' else s[y,::-1]; i=int(np.argmax(r>0)); r[i:][r[i:]==0]=1
        r[-10:]=1
    return s
STL,STR=dicht(STL,'L'),dicht(STR,'R'); print('strook',L_-100,R_x-100)
for n,s in (('links',STL),('rechts',STR)): open(f'{UIT}/veeg_{n}.bin','wb').write(b''.join(tegel(s[y+a:y+a+8,x:x+8]) for y in range(0,160,32) for a in range(0,32,8) for x in range(0,64,8)))
KROOD=sorted({int(v) for w in range(7,49) for v in np.unique(kleurbeeld(KAB(w).a)) if v>=0}); KBLAUW=sorted({int(v) for v in np.unique(kleurbeeld(KAB(7,1).a)) if v>=0}); assert len(KROOD)<=15,len(KROOD)
o1=Obj(64+160); D={}                                                                               # 0-63 cabine, 64-223 strook
for i,(x,y,w,s,v) in enumerate(LUCHT):
    a=index(WO(w,s).copy(),OP0); g=np.zeros((32,64) if w>40 else (16,32),np.uint8); g[:a.shape[0],:a.shape[1]]=a; D['lucht',i]=[(0,0,o1.blok(g),g.shape[::-1])]
FIJN=1
for i,(X,Y,ww,s,vx,t0) in enumerate(VOOR):
    a=index(WO(ww,s),OP0); best=None
    for ox in range(0,32,4):
        for oy in range(0,32,4):
            p=Obj(0); p.idx=dict(o1.idx); r=stukken(p,a,ox,oy,FIJN); v=(len(p.data)+len(r)*24,ox,oy)
            if best is None or v<best: best=v
    D['voor',i]=stukken(o1,a,best[1],best[2],FIJN)
n_oam=sum(len(v) for v in D.values()); print('sprites',n_oam,'sprite-tegels',64+160+len(o1.data)//32); assert 224+len(o1.data)//32<=1024
luchtdeel=max(p[0][2]+p[0][3][0]*p[0][3][1]//64 for k_,p in D.items() if k_[0]=='lucht')            # hierna mag alles overschreven worden zodra de voorste wolken weg zijn
o2=Obj(luchtdeel); x=(W-NB)//2; LET=[]
for i,l in enumerate(NM):
    if l.any():
        G=np.pad(l,3); O=np.zeros_like(G)
        for a in range(-2,3):
            for b in range(-2,4):
                if a*a+b*b<=6: O|=np.roll(np.roll(G,a,1),b,0)
        q=np.where(G,5,np.where(O,6,0)).astype(np.uint8); ys=np.where(q.any(1))[0]; q=q[ys[0]:ys[-1]+1]; assert q.shape[0]<=32 and q.shape[1]<=32,q.shape
        g=np.zeros((32,32),np.uint8); g[:q.shape[0],:q.shape[1]]=q; LET.append((x-3,126-3+int(ys[0]),o2.blok(g),i*2))
    x+=l.shape[1]+6
b=index(KAB(7,1).a,KBLAUW); g=np.zeros((16,8),np.uint8); g[:b.shape[0],:b.shape[1]]=b; BL=o2.blok(g); print('blauwe cabine',b.shape,'fase 2 tot tegel',luchtdeel+len(o2.data)//32)
assert o2.start+len(o2.data)//32<=1024
# cabine: elke breedte een eigen beeld
kab=b''; KT=[]
N=round(DUUR*FPS); F=[]
for i in range(N+1):
    t=i/FPS; p=ease((t-1)/2.3); dy=round((1-p)*150); zc=1-ease((t-1.15)/2.6)*.93; e=(EIND[0],EIND[1]+dy*.92); zw=.62*zc-.02
    x_=e[0]+(118-e[0])*zw; y_=e[1]+(-30-e[1])*zw+16*math.sin(math.pi*zw)*(1-zw*.4); w=min(MATEN,key=lambda q:abs(q-(7+(zc**1.7)*41)))
    a=KAB(w); X=round(x_+math.sin(t*3.1)*1.6*zc-a.haak[0]); Y=round(y_+(1-uit(t/.8))*-70*(t<.8)-(1 if w>12 else 0)); F.append((dy,round((1-p)*62),round((1-p)*30),X,Y,w))
wmin,wmax=min(f[5] for f in F),max(f[5] for f in F)
for w in range(wmin,wmax+1):
    q=index(KAB(w).a,KROOD); h,b=q.shape; st=int(np.argmax([(r>0).sum()>b*.6 and j>2 for j,r in enumerate(q)]))
    while h>64: q=np.delete(q,st-2,0); h-=1
    v=(32,32) if b<=32 and h<=32 else (32,64) if b<=32 else (64,64); g=np.zeros(v[::-1],np.uint8); g[:h,:b]=q
    KT.append((len(kab),*VORM[v],v[0]*v[1]//2)); kab+=b''.join(tegel(g[y:y+8,x:x+8]) for y in range(0,v[1],8) for x in range(0,v[0],8))
mx=0                                                                                               # hoeveel sprites er tegelijk echt in beeld zijn (hardware: 128)
for i in range(8,150):
    t=i/60; m=9
    for k_,q in enumerate(VOOR):
        X,Y,ww,s,vx,t0=q; z=max(0,t-t0); cx=X+vx*z*(1+z)+t*8*(1 if vx>0 else -1); cy=Y+z*z*70-t*6
        m+=sum(-v[0]<cx+dx<240 and -v[1]<cy+dy<160 for dx,dy,_,v in D['voor',k_])
    mx=max(mx,m)
print('sprites tegelijk in beeld',mx); assert mx<=128
print('cabinebeelden',wmin,wmax,len(kab))
# ------------------------------------------------ wegschrijven
def bin_(n,b): open(f'{UIT}/caltura_{n}.bin','wb').write(b+bytes(-len(b)%4)); return len(b)
bin_('tegels',b''.join(bg.vel)); bin_('obj1',o1.data); bin_('obj2',o2.data); bin_('cabine',kab)
def kaart(K,h): z=np.zeros((h,32),np.uint16); z[:K.shape[0]]=K; return z.astype('<u2').tobytes()
bin_('kaart',kaart(Kla,64)+kaart(Kbe,32)+kaart(Klu,32))
bin_('water',b''.join(int(a).to_bytes(2,'little')+int(b).to_bytes(2,'little') for a,b in PUNT))
def pal(P): P=list(P)+[0]*(15-len(P)); return '{ 0, '+', '.join('0x%04X'%c for c in P)+' }'
BPAL=[PAL0]+LP+[MP[0]]+SP; OPAL=[OP0,KROOD,KBLAUW]
R=['// Gemaakt door tools/concept/sfeer_rom.py; niet met de hand wijzigen.','',f'#define CALTURA_FRAMES      {N}',f'#define CALTURA_WATER_TILE  {eerste}',f'#define CALTURA_WATER_TILES {n_nat}',f'#define CALTURA_WATER_DOTS  {len(PUNT)}',f'#define CALTURA_OBJ1_TILE   {o1.start}',f'#define CALTURA_OBJ2_TILE   {o2.start}',f'#define CALTURA_BLUE_TILE   {BL}',f'#define CALTURA_CABIN_MIN   {wmin}',f'#define CALTURA_WHITE       {LP[0].index(WIT)+1}',f'#define CALTURA_LIGHT       {LP[0].index(LICHT)+1}',f'#define SWEEP_LEFT          {L_-100}  // buitenrand van de wolkenveeg, vanaf zijn nulpunt',f'#define SWEEP_RIGHT         {R_x-99}','']
R+=['static const u16 sCaltura_BgPal[][16] =','{']+['    '+pal(P)+',' for P in BPAL]+['};','','static const u16 sCaltura_ObjPal[][16] =','{']+['    '+pal(P)+',' for P in OPAL]+['};','']
R+=['// land, berg, wolken in de lucht, cabine x, y en breedte','static const struct CalturaFrame sCaltura_Frames[] =','{']+['    '+' '.join('{ '+', '.join(map(str,f))+' },' for f in F[i:i+6]) for i in range(0,len(F),6)]+['};','']
R+=['static const struct CalturaCabin sCaltura_Cabins[] =','{']+['    { %d, %d, %d, %d },'%v for v in KT]+['};','']
P=[];C=[]
for naam_,L in (('lucht',LUCHT),('voor',VOOR)):
    for i,q in enumerate(L):
        a=len(P); P+=[(dx,dy,t_,VORM[v][0],VORM[v][1]) for dx,dy,t_,v in D[naam_,i]]
        if naam_=='lucht': X,Y,ww,s,v=q; C.append((a,len(P)-a,X,Y,round(v*256),0,0))
        else: X,Y,ww,s,vx,t0=q; C.append((a,len(P)-a,X,Y,(8 if vx>0 else -8)*256,vx,round(t0*60)))
R+=['static const struct CalturaPiece sCaltura_Pieces[] =','{']+['    { %d, %d, %d, %d, %d },'%p for p in P]+['};','','// eerst de vier in de lucht, dan de vijf vlak voor de camera','static const struct CalturaCloud sCaltura_Clouds[] =','{']+['    { %d, %d, %d, %d, %d, %d, %d },'%c for c in C]+['};','']
R+=['static const struct CalturaLetter sCaltura_Letters[] =','{']+['    { %d, %d, %d, %d },'%l for l in LET]+['};','']
S=[]; j=0
while True:
    q=j/60/.22; S.append(255 if q<=.35 else round((1-uit(q))*10)); j+=1
    if q>=1: break
R+=['// hoe ver een letter nog onder zijn plek staat; 255 = nog niet te zien','static const u8 sCaltura_LetterRise[] = { '+', '.join(map(str,S))+' };','']
R+=['// doorhang van de kabel, in 1/256 pixel','static const u16 sCaltura_CableSag[] = { '+', '.join(str(round(16*math.sin(math.pi*i/40)*(1-i/40*.4)*256)) for i in range(41))+' };','']
R+=['static const u8 sCaltura_BlueCable[] = { '+', '.join(str(round(57+7*math.sin(math.pi*i/62))) for i in range(63))+' };','']
open(REPO+'/src/data/fu_arrival_caltura.h','w').write('\n'.join(R)); print('rom', sum(os.path.getsize(f'{UIT}/{f}') for f in os.listdir(UIT)))
