"""Kaartprototypes ronde 1: python3 tools/concept/kaarten/maps.py [naam ...]"""
from nat import *
from ref import OUT
import sys
G1=lambda:g1(0x001,andes,keep=True)
FL=0x004; SIGN=0x003; LAMP=None
def base(w,h,st=None):
    m=Map(h,w); m.fill(st or G1()); return m
def lamp(m,pts):
    s=lift('RustboroCity',19,15,20,17,drop=RUSTDROP+(0x2ec,0x2dc))
    for x,y in pts: m.put(s,x,y-1)
def stall(kind=0): 
    s=lift('SlateportCity',10,41,14,44,drop=(0x211,0x210,0x212)); return s
def crates(m,x,y): m.put(lift('SlateportCity',13,44,14,45,drop=(0x211,)),x,y)
def fence(m,x0,x1,y):  # grijze Hoenn-paaltjes
    for x in range(x0,x1+1): m.put(g1(0x148 if x==x0 else 0x14a if x==x1 else 0x149),x,y)
def big(m,x,y,rec=andes): m.put(gen('068 06a/078 07a',rec),x,y)  # losse rots 2x2
def fountain(m,x,y): m.put(lift('RustboroCity',27,38,30,41,drop=RUSTDROP),x,y)

def startstad():
    W,H=58,48; m=base(W,H); r=random.Random(3)
    T3=rect(m,(0,0,W,13)); T2=rect(m,(0,0,W,26)); T4=rect(m,(0,0,W,3),(0,0,1,13),(50,0,W,13)); T2|=rect(m,(0,26,8,30)); T3|=rect(m,(0,13,5,17))
    cliffs(m,T2,3); cliffs(m,T3,3); cliffs(m,T4,3,rock=True)
    # straten
    c=rect(m,(10,10,48,10),(8,9,48,10),(28,11,29,21),(10,21,55,23),(24,24,25,31),(8,31,54,41),(26,42,29,H),(0,35,9,37),(8,11,9,11))
    cobble(m,c,WARM)
    # bovenstad (T3)
    for x,s in ((13,zinc(4,ROOD,BAKSTEEN)),(21,zinc(5,ZINK,BAKSTEEN)),(31,zinc(4,GROEN,OKERM)),(35,flat('g',BAKSTEEN,ZINK)),(41,zinc(5,ZINK,OKERM)),(46,zinc(4,ROOD,BAKSTEEN))): m.put(s,x,9-s.h)
    m.put(STATION_R,2,3)
    # midden (T2)
    for x,s in ((11,flat('g',BAKSTEEN,ZINK)),(17,zinc(4,GROEN,OKERM)),(22,zinc(5,ROOD,BAKSTEEN)),(31,pc()),(36,mart())): m.put(s,x,21-s.h)
    m.put(STATION_L,42,14); 
    # onderstad / plein (T1)
    s=flat('T',BAKSTEEN,ZINK); m.put(s,1,43-s.h-8 if 0 else 22+3-0 if 0 else 38,) if 0 else None
    for x,y,s in ((10,31,zinc(5,ZINK,BAKSTEEN)),(16,31,zinc(4,ROOD,OKERM)),(29,31,flat('xl',BAKSTEEN,ZINK)),(39,31,zinc(5,GROEN,OKERM)),(45,31,zinc(4,ZINK,BAKSTEEN)),(10,47,flat('g',BAKSTEEN,ZINK)),(16,47,zinc(4,ROOD,OKERM)),(21,47,zinc(4,ZINK,OKERM)),(32,47,zinc(5,ZINK,BAKSTEEN)),(38,47,flat('t',BAKSTEEN,ZINK)),(43,47,zinc(4,GROEN,BAKSTEEN)),(48,47,flat('m',BAKSTEEN,ZINK))): m.put(s,x,y-s.h)
    fountain(m,26,35)
    for i,(x,y) in enumerate(((11,33),(17,33),(11,37),(17,37))): m.put(stall(),x,y)
    lamp(m,((22,33),(22,39),(34,33),(34,39),(44,33),(44,39),(50,39),(12,23),(26,23),(40,23),(20,10),(38,10)))
    stairs(m,28,11,2,3); stairs(m,24,24,2,3)
    for x,y in ((38,34),(41,34),(38,37),(41,37),(47,34),(47,37)): tree(m,x,y)
    put1(m,FL,((40,36),(43,35),(46,36),(49,35),(8,29),(20,28),(27,30),(15,18),(27,19),(9,20),(10,19),(35,29),(36,18),(12,8),(30,8),(40,8),(7,44),(7,46),(30,46),(31,44),(47,45)))
    put1(m,SIGN,((30,20),(9,12),(24,33),(27,23)))
    # kabelbaan
    cable(m,9*16+12,93,18*16+8,93); cable(m,18*16+8,93,18*16+8+352,269); cable(m,18*16+8+352,269,42*16+4,269)
    for x,y in ((18,5),(26,9),(40,16)): m.put(PYLON,x,y)
    for x,y,q in ((49,30,flat('m',OKERM,ZINK)),(53,47,zinc(4,ROOD,BAKSTEEN)),(3,47,zinc(5,GROEN,OKERM)),(50,21,flat('g',BAKSTEEN,ZINK))): m.put(q,x,y-q.h) if x!=49 else m.put(zinc(4,ROOD,OKERM),50,27)
    for x,y in ((16,7),(12,26) if 0 else (27,6),(1,44),(6,37) if 0 else (1,40),(55,36),(55,39),(55,32),(47,19) if 0 else (55,43) if 0 else (30,44)): tree(m,x,y)
    scatter(m,0x0e0,(9,24,56,30),4,5); return m
WARM={} # vult zich hieronder: Slateport-kasseien in warm grijs
_sp=load('secondary','slateport')
def _w():
    t=set()
    for e in _sp[1][0x211-512]: t.add(int(e)>>12)
    return t
def cobble(m,mask,tint=None):
    def rec(p,c):
        if p<6: return andes(p,c)
        q=[]
        for v in c:
            v=tuple(int(a) for a in v)
            if max(v)-min(v)<60 and min(v)>120: L=sum(v)/3; q.append((int(min(255,L*1.04)),int(L*.99),int(L*.90)))
            else: q.append(PUNA[1] if v==(115,197,164) else PUNA[2] if v==(65,180,131) else PUNA[0] if v==(164,213,197) else v)
        return q
    m.auto(mask,nine(COB,COBI,rec=REC.setdefault('w',rec),sec='slateport'))
REC={}

def pond(m,r,rec=andes):
    x0,y0,x1,y1=r; m.auto(rect(m,r),nine((0xb0,0xb1,0xb2,0xb8,0xa1,0xba,0xb8,0xa1,0xba),rec=rec))
    for x in range(x0,x1+1): m.put(g1(0x002,rec),x,y1+1)

def hoogvlakte():
    W,H=60,38; m=base(W,H)
    R=rect(m,(0,0,W,3),(0,0,9,8),(20,0,31,6),(46,0,W,10),(54,0,W,16)); cliffs(m,R,3,rock=True)
    P=rect(m,(12,22,26,33)); cliffs(m,P,2); path(m,rect(m,(19,34,34,35)))
    P2=rect(m,(42,27,W,H),(50,24,W,H)); cliffs(m,P2,2)
    path(m,rect(m,(0,14,12,15),(11,11,12,15),(11,11,34,12),(33,11,34,18),(33,17,48,18),(47,17,48,22),(47,20,W,21),(33,18,34,H),(36,33,43,34),(33,33,44,34)))
    pond(m,(35,5,43,9)); 
    path(m,rect(m,(16,10,17,12))); m.put(flat('m',ADOBE,STRO),14,5)
    # kraal
    fence(m,11,19,17) if 0 else None
    for x in range(3,11): m.put(g1(0x149 if 3<x<10 else 0x148 if x==3 else 0x14a),x,28)
    for x in list(range(3,6))+list(range(7,11)): m.put(g1(0x149 if x not in(3,5,7,10) else 0x148 if x in(3,7) else 0x14a),x,34)
    for y in range(29,34): m.put(g1(0x140),3,y); m.put(g1(0x141),10,y)
    tg=[(13,14,21,17),(24,14,31,17),(36,12,43,15),(50,14,53,18),(28,23,31,34),(36,22,45,25),(36,28,40,31),(36,36,41,37),(52,28,58,33),(15,25,18,29)]
    for a in tg: 
        for y in range(a[1],a[3]+1):
            for x in range(a[0],a[2]+1):
                e=(y in(a[1],a[3]))+(x in(a[0],a[2])); q=min(x-a[0],a[2]-x)+min(y-a[1],a[3]-y)
                if q<(hash((a,x//2>a[0]))%2+1) or (e and (x*7+y*13)%5==0): continue
                if len(m.c[y][x])==1: m.put(g1(0x00d),x,y)
    for x,y in ((22,24),(24,28),(1,10),(3,11),(45,5),(47,30),(55,35),(1,24),(44,12)): tree(m,x,y)
    for x,y in ((28,8),(11,8),(50,12),(1,36) if 0 else (6,11)): big(m,x,y)
    scatter(m,0xe0,(1,5,57,36),16,2); scatter(m,FL,(1,5,57,36),18,9)
    put1(m,SIGN,((9,13),(35,19))); stairs(m,16,36,2,2) if 0 else None
    stairs(m,19,32,2,2)
    return m

def cactus(m,x,y,k=0):
    k=[0,1,3,4,5,6,7][k%7]
    a=fit(ekat('Wild West',[0,16,32,48,64,80,96,112][k%8],272,[0,16,32,48,64,80,96,112][k%8]+16,304)); m.put(frompix(a),x,y-1)
def wagon(m,x,y):
    a=np.array(ekat('Cattle Car',0,32,128,128)); c=np.zeros((96,128,4),np.uint8); c[:]=a
    L=c[...,:3].astype(float); c[...,0]=np.clip(L[...,0]*1.08+8,0,255); c[...,1]=np.clip(L[...,1]*.88,0,255); c[...,2]=np.clip(L[...,2]*.75,0,255)
    m.put(frompix(fit(Image.fromarray(c),15)),x,y)

def zoutrec(p,c):
    q=andes(p,c)
    if p==3: q=ramp(q,{6:ZP[3],7:ZP[1],9:ZP[1],10:ZP[2],11:ZP[3],12:ZP[4],13:ZP[5],14:(98,115,164)})
    return q
def zoutvlakte():
    W,H=56,42; m=base(W,H)
    S=rect(m,(0,0,25,H),(0,0,30,8),(0,14,28,21),(0,31,27,H)); saltedge(m,S)
    R=rect(m,(38,0,W,4),(48,0,W,8)); cliffs(m,R,3,rock=True)
    path(m,rect(m,(28,24,W,25),(36,12,37,37),(36,12,50,13),(28,16,37,17),(30,36,52,37)))
    m.put(pc(),39,20); m.put(mart(),46,20); m.put(gym(ZOUT),40,7)
    for x,y,s in ((30,19,flat('m',ZOUT,ROEST)),(47,12-4+0,flat('g',ZOUT,ZINK)),(39,36,zinc(5,ROEST,ZOUT)),(46,36,flat('m',ZOUT,ZOUT)),(51,24 if 0 else 20,zinc(4,ZINK,ZOUT)),(30,36,zinc(4,ROEST,ZOUT)) ):
        m.put(s,x,y-(s.h if y in(36,) else 0) if y!=8 else 7)
    for x,y in ((21,3),(24,11),(20,16),(23,17),(26,18),(22,34),(24,39),(21,24)): m.put(gen('068 06a/078 07a',zoutrec),x,y)
    for x,y in ((23,4),(22,15),(25,16),(26,12),(20,36),(26,35),(22,26),(3,18),(9,20),(14,16)): m.put(g1(0xe0,zoutrec),x,y)
    # cactuseiland
    I=rect(m,(5,3,17,11),(7,2,15,12)); 
    for y in range(H):
        for x in range(W):
            if I[y,x]: m.c[y][x]=list(G1().c[0][0]) if (3<y<11 and 5<x<17 and False) else m.c[y][x]
    I2=I; cliffs(m,I2,2)
    for y in range(H):
        for x in range(W):
            if I2[y,x] and len(m.c[y][x])<=2 : m.c[y][x]=list(G1().c[0][0]) if len(m.c[y][x])==2 else m.c[y][x]
    for i,(x,y) in enumerate(((8,5),(11,5),(14,6),(9,8),(12,8),(15,9),(7,8))): cactus(m,x,y,i)
    stairs(m,11,11,2,2)
    # treinkerkhof
    rails(m,0,27,29); rails(m,0,19,37)
    wagon(m,1,25-1+0); wagon(m,10,24); wagon(m,4,32); 
    put1(m,SIGN,((35,23),(29,15),(28,27))); put1(m,FL,((38,18),(44,24),(45,20),(39,38),(44,38),(50,35),(35,31),(54,26),(34,33)))
    for x,y in ((52,10),(52,28),(48,28),(40,28)): tree(m,x,y)
    scatter(m,0xe0,(38,26,54,40),6,4); scatter(m,0x0e0,(20,10,34,30),4,1); return m

def woestijndorp():
    W,H=50,40; sand=liftg('general','petalburg',[[0x121]],andes,keep=True); m=base(W,H,sand)
    R=rect(m,(0,0,W,4),(0,0,5,12),(36,0,W,8),(44,0,W,16)); 
    CL=lambda R,h:cliffs(m,R,h,rock=True,rec=andes)
    CL(R,3)
    cobble2=rect(m,(10,16,38,17),(23,10,24,H),(10,27,40,28),(20,20,28,25),(0,27,10,28),(37,17,38,27))
    cobble(m,cobble2)
    for x,y,s in ((8,16,flat('m',ADOBE)),(14,16,flat('w',ADOBE)),(26,16,flat('m',OKERM)),(32,16,flat('n',ADOBE)),(8,26,flat('w',OKERM)),(11,38,flat('m',ADOBE)),(16,38,flat('n',ADOBE)),(40,27,flat('m',ADOBE)),(26,38,flat('xl',ADOBE)),(37,38,flat('m',OKERM))): m.put(s,x,y-s.h)
    m.put(pc(),16,23); m.put(mart(),31,23); m.put(gym(ADOBE),21,5)
    fountain(m,23,21)
    put1(m,SIGN,((21,18),(26,29)))
    for i,(x,y) in enumerate(((3,16),(5,20),(2,23),(7,12),(41,12),(42,20),(46,21),(47,27),(45,33),(3,32),(7,35),(4,38),(47,37),(33,8),(12,9))): cactus(m,x,y,i)
    pond(m,(43,32,47,35))
    for x,y in ((28,20),(42,30),(48,33),(18,8)): tree(m,x,y)
    for x,y in ((2,18),(44,30) if 0 else (46,18),(8,31)): big(m,x,y)
    scatter(m,0xe2,(1,6,48,38),9,7); return m

def ruinestad():
    W,H=58,48; m=base(W,H,liftg('general','petalburg',[[0x001]],None,keep=True)); A=lambda p,c:groen(p,c)
    R=rect(m,(0,0,W,3),(0,0,3,16),(53,0,W,12)); cliffs(m,R,3,rock=True,rec=groen)
    st=rect(m,(8,14,49,15),(28,9,29,46),(16,29,41,39),(6,26,51,28),(0,42,W,43),(8,15,9,27),(48,15,49,27)); cobble3(m,st)
    # bovenplein: tempel/gym
    mus=lift('LilycoveCity',7,1,17,9,key=CLK); mus=rp(mus,lambda x,y,p: ramp(p,{12:WIT[1],13:WIT[2],14:WIT[3],1:(238,230,213),2:(222,205,180),3:(189,164,148)}) if (115,148,213) in p else p)
    a=mus.rgba(); 
    m.put(temple(),24,4-2+0)
    incawall(m,0,W-1,17,((8,9),(28,29),(48,49))); incawall(m,0,W-1,24,((8,9),(28,29),(48,49)))
    for x in(8,28,48): stairs(m,x,17,2,2,groen); stairs(m,x,24,2,2,groen)
    for x,y,s in ((11,14,pan(5,hout=BLAUW)),(17,14,pan(4,hout=GROEN)),(35,14,pan(5,hout=ROEST)),(41,14,pan(4,hout=BLAUW)),
                  (11,23,pan(4,hout=ROEST)),(16,23,pan(5,hout=BLAUW)),(22,23,pan(4,hout=GROEN)),(31,23,pan(5,hout=BLAUW)),(37,23,pan(4,hout=ROEST)),(42,23,pan(5,hout=GROEN)),
                  (4,33,pan(4,hout=BLAUW)),(9,33,pan(5,hout=GROEN)),(4,41,pan(5,hout=ROEST)),(10,41,pan(4,hout=BLAUW)),(44,33,pan(5,hout=BLAUW)),(50,33,pan(4,hout=ROEST)),(44,41,pan(4,hout=GROEN)),(49,41,pan(5,hout=BLAUW))): m.put(s,x,y-s.h)
    m.put(pc(),17,38); m.put(mart(),36,38); cobble3(m,rect(m,(16,42,41,43)))
    fountain(m,27,33)
    lamp(m,((20,31),(25,31),(32,31),(37,31),(25,37),(32,37)))
    for i,x in enumerate((21,33)): m.put(stall(),x,33) if i else m.put(stall(),x,33)
    for x,y in ((5,14),(46,12),(5,21),(51,20),(2,45),(8,45),(14,45),(20,45),(36,45),(42,45),(48,45),(54,45),(54,14),(54,18),(16,7),(20,5),(38,5),(42,7)): tree(m,x,y,groen)
    put1(m,FL,((10,13),(16,13),(33,13),(34,14),(40,13),(15,22),(21,22),(36,22),(41,22),(26,22),(8,32),(14,32),(49,32),(43,40),(9,40),(14,40),(30,46),(31,46),(26,46),(27,46),(23,10),(34,10)),groen)
    put1(m,SIGN,((27,16),(22,41)),groen)
    poort(m,6,8) if 0 else None
    return m
def groen(p,c): return [tuple(int(v) for v in q) for q in c]
def cobble3(m,mask):
    def rec(p,c):
        q=[]
        for v in c:
            v=tuple(int(a) for a in v)
            if p>5 and max(v)-min(v)<60 and min(v)>120: L=sum(v)/3; q.append((int(min(255,L*1.0)),int(L*.96),int(L*.88)))
            else: q.append(v)
        return q
    m.auto(mask,nine(COB,COBI,rec=REC.setdefault('g',rec),sec='slateport'))
CLK={(222,180,164),(189,148,139),(156,115,115),(131,90,90),(98,65,82),(65,49,65)}
def temple():
    s=lift('LilycoveCity',7,0,17,9); inv={i:p for p,i in PALS.items()}; o=s.copy()
    for y in range(o.h):
        for x in range(o.w):
            nl=[]
            for l in o.c[y][x]:
                q=[]
                for k,e in enumerate(l):
                    ok=e and ((115,148,213) in inv[e[1]] or (3<=x<=6 and 4<=y and (tuple(inv[e[1]][13])!=(131,90,90) or (e[0]==8).sum()>16)))
                    if not ok: q.append(None); continue
                    p=inv[e[1]]
                    if (115,148,213) in p:
                        p=ramp(p,{1:(238,230,213),2:(222,205,180),3:(197,172,148),12:WIT[0],13:(230,189,90),14:(172,123,65)})
                        n8=(e[0]==8).sum(); n11=(e[0]==11).sum()
                        if y<=4 and n8>=3 and n11>=12: p=ramp(p,{11:TERRA[1],8:TERRA[2]})
                    q.append((e[0],pid(p)))
                if any(q): nl.append(q)
            o.c[y][x]=nl
    return o
def recroof(o): return o
def sneeuw():
    W,H=46,40; N=sn; m=base(W,H,N('snow')); r=random.Random(5)
    class A: # adapter voor snowlib-achtige namen
        pass
    def put(x,y,n): 
        if 0<=x<W and 0<=y<H: m.c[y][x]=list(N(n).c[0][0])
    for y in range(H):
        for x in range(W):
            if r.random()<.08: put(x,y,r.choice(['snow_dots','snow_dots','tuft0','tuft3']))
    def terr(R,face=2):
        ins=lambda x,y: (not(0<=x<W and 0<=y<H)) or R[y,x]
        for y in range(H):
            for x in range(W):
                if not R[y,x]: continue
                d=next((k for k in range(1,face+1) if not ins(x,y+k)),0)
                L_=not ins(x-1,y);Rr=not ins(x+1,y)
                if d: put(x,y,'cliff_bl' if L_ else 'cliff_br' if Rr else 'cliff_b') if d==face else put(x,y,'cliff_front_a' if L_ else 'cliff_front_c' if Rr else 'cliff_b')
                elif L_: put(x,y,'cliff_l')
                elif Rr: put(x,y,'cliff_r')
    T1=rect(m,(0,0,W,5)); T2=rect(m,(0,0,W,19)); 
    terr(T2); 
    for y in range(18): 
        for x in range(W): pass
    terr(rect(m,(4,0,W-5,5)),3)
    cells={(x,y) for a in ((4,16,41,17) if 0 else (6,14,39,15),(22,14,23,H-1),(6,28,38,29)) for x in range(a[0],a[2]+1) for y in range(a[1],a[3]+1)}
    for x,y in cells:
        I=lambda i,j:(i,j) in cells or j>=H
        n,s,w,e=I(x,y-1),I(x,y+1),I(x-1,y),I(x+1,y)
        k='c'
        if not n: k='tl' if not w else 'tr' if not e else 't'
        elif not s: k='bl' if not w else 'br' if not e else 'b'
        elif not w:k='l'
        elif not e:k='r'
        else:
            for (dx,dy),q in (((-1,-1),'in_br'),((1,-1),'in_bl'),((-1,1),'in_tr'),((1,1),'in_tl')):
                if not I(x+dx,y+dy): k='c'  # pad van 2 breed: hoekstukjes zouden losse stipjes geven
        put(x,y,'path_stone_'+k)
    stairs(m,22,18,2,2)
    for x,y,s in ((9,14,snowcap(pan(5,ROEST,WIT,ROEST))),(29,14,snowcap(pan(4,ROEST,WIT,ROEST))),(35,14,snowcap(pan(4,ROEST,WIT,BLAUW),seed=4)),(7,28,snowcap(pan(5,ROEST,WIT,BLAUW),seed=7)),(33,28,snowcap(pan(5,ROEST,WIT,ROEST),seed=8))): m.put(s,x,y-s.h)
    m.put(snowcap(gym(),14),20,9); m.put(snowcap(pc()),15,24); m.put(snowcap(mart(),seed=3),26,24)
    pc_={(x,y) for x in range(27,38) for y in range(31,35)}
    for x,y in pc_:
        n=('n' if y==31 else 's' if y==34 else '')+('w' if x==27 else 'e' if x==37 else ''); put(x,y,'shore_'+n if n else 'water')
    stairs(m,33,3,2,3)
    # bomen
    def ht(x,y): 
        for (dx,dy),k in {(0,0):'1d6',(1,0):'1d7',(0,1):'1e6',(1,1):'1e7'}.items(): put(x+dx,y+dy,'htree_'+k)
    def row(xs,ys):
        for yi,y in enumerate(ys):
            for xi,x in enumerate(xs):
                l=xi>0;rr=xi<len(xs)-1;b=yi<len(ys)-1
                put(x,y,'htree_'+('1d4' if l else '1d6'));put(x+1,y,'htree_'+('1d5' if rr else '1d7'))
                put(x,y+1,'htree_'+('1dc' if b else '1e4' if l else '1e6'));put(x+1,y+1,'htree_'+('1dd' if b else '1e5' if rr else '1e7'))
    row([0,2],range(0,18,2)); row([W-4,W-2],range(0,18,2)); row([0,2],range(20,H,2)); row([W-4,W-2],range(20,H,2)); row(range(4,20,2),[36,38]); row(range(26,W-4,2),[36,38])
    def pine(x,y,g=False):
        for dy in range(3):
            for dx in range(2): put(x+dx,y+dy,f"{'pinegreen' if g else 'pine'}_{dx}{dy}")
    for x,y,g in ((6,10,0),(26,10,1),(17,31,1),(9,32,0),(24,31,0),(39,31,1),(13,23,1),(31,23,0),(39,23,0)): 
        try: pine(x,y,g)
        except KeyError: pass
    return m
ALL=dict(startstad=startstad,hoogvlakte=hoogvlakte,zoutvlakte=zoutvlakte,sneeuwbergen=sneeuw,woestijndorp=woestijndorp,ruinestad=ruinestad)
if __name__=='__main__':
    for n in sys.argv[1:] or ALL:
        m=ALL[n](); a=m.rgba(); i=Image.fromarray(a).convert('RGB'); i.resize((i.width*2,i.height*2),0).save(OUT+n+'.png'); print(n,m.w,'x',m.h,m.budget())
