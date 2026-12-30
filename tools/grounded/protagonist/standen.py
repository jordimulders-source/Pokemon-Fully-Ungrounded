"""Surfen, vissen en Poké Ball (Jordi, 31 dec): de houding van Brendan per frame, met eigen hoofd, kleren, armen en benen.
Surfen: hele figuur ingedoken met beide voeten op de blob. Vissen: hand vast aan de hengel, arm vast aan de schouder. Poké Ball: het hoofd draait mee.
Alle maten zijn (x, y) in een vak van 32x32; een eigen loopframe is 16 breed."""
from PIL import Image
from ledematen import K, h
MOUW=dict(mads='7c',eduardo='8c',juninho='36',carlos='8a',kylie='36',donna='35',selena='23',ophelie='8c',xzoyc='9d')
# hengel: extra punten zodat hij doorloopt tot de hand (frame: punten), en of hij voor of achter de figuur zit
DOOR={0:[(23,13),(22,14),(21,15),(20,16),(19,17),(18,18),(17,19)],1:[(26,12),(25,13),(25,14),(24,15),(24,16),(23,17),(23,18),(22,19),(22,20)],
2:[(15,22)],3:[],4:[],5:[(20,17),(19,16),(19,17),(19,18)],6:[(21,15),(21,16),(20,17),(20,18)],7:[(15,12),(16,12),(15,13),(16,13)],8:[],9:[],10:[(10,18),(11,18),(10,19)],11:[(15,19),(16,19),(15,20),(16,20)]}
VOOR={8,9,11}
class Pop:
    def __init__(s,naam,nieuw,p):
        s.n=naam; s.l,s.d=(h(c) for c in K[naam][:2]); s.r=h(K[naam][3]); s.m,s.M=(h(c) for c in MOUW[naam]); s.tas={h(c) for c in K[naam][4:] if c!='-'}; s.nieuw=nieuw; s.p=p
    def leeg(s,b=32): return s.nieuw(b,32,s.p)
    def z(s,f,x,y,rol,leeg=False):
        if 0<=x<f.width and 0<=y<32 and not(leeg and f.getpixel((x,y))): f.putpixel((x,y),getattr(s,rol) if isinstance(rol,str) else rol)
    def op(s,dst,src,dx,dy,wil=lambda x,y:True):
        for y in range(32):
            for x in range(src.width):
                v=src.getpixel((x,y))
                if v and wil(x,y) and 0<=x+dx<32 and 0<=y+dy<32: dst.putpixel((x+dx,y+dy),v)
    def vorm(s,f,cellen):
        """cellen = {(x,y): rol}; tekent ze met een rand eromheen op lege plekken"""
        for (x,y) in cellen:
            for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
                if (x+a,y+b) not in cellen: s.z(f,x+a,y+b,'r',True)
        for (x,y),c in cellen.items(): s.z(f,x,y,c)
    def vuist(s,x,y): return {(x,y):'l',(x+1,y):'l',(x,y+1):'l',(x+1,y+1):'d'}
    def gebogen(s,f,links,rechts):
        """hand weg aan een kant: de arm is gebogen, alleen de elleboog blijft staan (16 breed, voor of achter)"""
        f=f.copy()
        for aan,k in ((links,(0,1,2,3)),(rechts,(15,14,13,12))):
            if not aan: continue
            for y in range(23,28):
                for x in k:
                    if f.getpixel((x,y)) in s.tas: continue
                    if x in k[:2]: s.z(f,x,y,0) if y>22 else None
                    elif x==k[2]: s.z(f,x,y,'r' if y<26 else 0)
                    else: s.z(f,x,y,'m' if y<25 else 'M' if y==25 else 'r')
        return f
    def opzij(s,f):
        f=f.copy()
        for y in range(24,28):
            for x in range(4,12):
                if f.getpixel((x,y)) in (s.l,s.d):
                    if s.n=='kylie': s.z(f,x,y,12 if y<26 else 2)
                    else: s.z(f,x,y,'m')
        return f
def surfen(P,w,r):
    uit=[]
    for k in range(2):                 # voor en achter: ingedoken, vuisten op kniehoogte, beide voeten op de blob
        f=P.leeg(); q=r.crop((k*16,0,k*16+16,32)); P.op(f,q,8,0,lambda x,y:y>27); P.op(f,q,8,1,lambda x,y:y<27); uit.append(f)
    f=P.leeg(); P.op(f,r.crop((7*16,0,8*16,32)),8,-1,lambda x,y:y>27); P.op(f,w.crop((32,0,48,32)),8,0,lambda x,y:y<27); uit.append(f)
    return uit
def vissen(P,w,r,vis,hengel,kleur,onder):
    F=[w.crop((k*16,0,k*16+16,32)) for k in range(3)]; stap=P.opzij(F[2]); been=r.crop((7*16,0,8*16,32))
    for y in range(27,32):
        for x in range(16): stap.putpixel((x,y),been.getpixel((x,y+1)) if y<31 else 0)
    uit=[]
    for k,(ri,cx,voet,(x0,y0,x1,y1)) in enumerate(vis):
        dx,dy=min(cx-8,16),voet-onder; stok=P.leeg(); f=P.leeg()
        for y in range(y0,y1):
            for x in range(x0,x1):
                v=hengel.getpixel((k*32+x,y))
                if v: stok.putpixel((x,y),kleur(v))
        for x,y in DOOR[k]:
            P.z(stok,x,y,kleur(5),True)
            if k in(0,1): P.z(stok,x+1,y,kleur(15),True)
        if k<4: q=P.opzij(F[2]) if k==3 else stap
        elif k==4: q=F[1]
        elif k<8: q=P.gebogen(F[1],k==7,True)
        elif k==10: q=F[0]
        else: q=P.gebogen(F[0],True,True)
        if k not in VOOR: P.op(f,stok,0,0)
        P.op(f,q,dx,dy)
        if k in VOOR: P.op(f,stok,0,0)
        c={}
        S=lambda y,*xs:c.update({(x,y):'m' for x in xs})
        D=lambda y,*xs:c.update({(x,y):'M' for x in xs})
        T=lambda x,y:c.update(P.vuist(x,y))
        if k==0: S(23,13,14,15);D(24,13,14,15);T(11,23)
        if k==1: S(24,20,21);D(25,20,21);T(18,24)
        if k==2: S(24,17,18,19);D(25,18,19);S(23,17);T(15,22)
        if k==3: S(24,20,21);D(25,20,21);T(18,24)
        if k==8: S(19,11,12);S(20,11,12);S(21,12,13);D(22,12);T(10,17);D(24,18,19);T(16,23)
        if k==9: S(23,10,11);D(24,10,11);S(22,10);T(8,22);D(26,18,19);T(16,25)
        if k==11: S(17,12);D(18,12);S(17,19);D(18,19);T(13,17);T(17,17)
        if k==11: c.update({(15,17):'l',(16,17):'l',(15,18):'d',(16,18):'d'})
        if c: P.vorm(f,c)
        if k==4:                                   # hengel hangt aan de eigen hand
            for y in range(21,31): P.z(f,20,y,stok.getpixel((20,y)) or 0) if stok.getpixel((20,y)) else None
        uit.append(f)
    return uit
KOP=[(2,0),(2,0),(1,0),(-1,0),(-1,-1)]   # het hoofd per frame, naar Brendan: eerst weggedraaid, dan mee met de worp
def bal(P,w,veld,kleur):
    q=w.crop((0,0,16,32)); uit=[]
    def kop(x,y): return y<22 or (y==22 and (x<2 or x>13 or (P.n=='ophelie' and (x<4 or x>11))))
    B=[(x-5,y-17,veld.getpixel((3*32+x+2,y))) for y in range(17,24) for x in range(3,8 if y>21 else 9 if y==20 else 10)]; B=[(x,y,kleur(v)) for x,y,v in B if v]
    for k in range(5):
        f=P.leeg(); g=P.gebogen(q,True,k==2); P.op(f,g,8,0,lambda x,y:not kop(x,y) or (y==21 and 3<x<12)); P.op(f,q,8+KOP[k][0],KOP[k][1],kop); c={}
        if k<2:
            c={(12,24):'m',(12,25):'M',(13,25):'m',(14,25):'l'}; c.update(P.vuist(15,24)); P.vorm(f,c)
        elif k==2:
            for x,y,v in B: P.z(f,x+15,y+22,v)
            P.vorm(f,{(12,25):'m',(12,26):'M',(13,26):'l',(19,26):'l',(19,25):'m'})
        else:
            a,b=(0,0) if k==3 else (-1,-1)
            for x,y,v in B: P.z(f,x+7+a,y+17+b,v)
            c={(x,y):'m' for x,y in((11,23),(12,23),(11+a,23+b),(12+a,23+b))}; c.update({(x,24):'M' for x in(11+a,11,12)}); c.update(P.vuist(9+a,23+b)); P.vorm(f,c)
        uit.append(f)
    return uit
