"""Surfen, vissen en Poké Ball (Jordi, 31 dec): de houding van Brendan per frame, met eigen hoofd, kleren, armen en benen.
Surfen: zittend op de blob. De ogen verspringen per frame zoals bij hem (kijk). Vissen: hand vast aan de hengel, arm vast aan de schouder. Poké Ball: het hoofd draait mee.
Alle maten zijn (x, y) in een vak van 32x32; een eigen loopframe is 16 breed."""
from PIL import Image
import brendan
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
# ogen: bovenste rij (kolom 6 en 9, twee hoog); schoen licht/donker; broek of been licht/donker
OOG=dict(mads=19,eduardo=19,juninho=19,carlos=20,kylie=18,donna=18,selena=18,ophelie=18,xzoyc=17)
SCHOEN=dict(mads='12',eduardo='6a',juninho='9b',carlos='36',kylie='27',donna='12',selena='ad',ophelie='ab',xzoyc='25')
BROEK=dict(mads='ee',eduardo='47',juninho='cc',carlos='27',kylie='96',donna='9b',selena='47',ophelie='1b',xzoyc='bb')
# hoofd: rij van de kruin die verdubbelt of verdwijnt, laatste rij van hoed of haarlijn
KRUIN=dict(mads=(14,17),eduardo=(13,18),juninho=(13,16),carlos=(13,18),kylie=(13,15),donna=(13,16),selena=(13,15),ophelie=(13,15),xzoyc=(13,14))
HOED={'eduardo','carlos'}
def hoofd(P,f,knik,ox,oy):
    """kantelt het hoofd (16 breed, voorkant). knik 1 = omlaag: hoed of haarlijn zakt en je ziet meer kruin; -1 = omhoog.
    ox, oy = waar de ogen heen gaan, gemeten bij Brendan"""
    f=f.copy(); y0=OOG[P.n]; c,hl=KRUIN[P.n]; alien=P.n=='xzoyc'
    if alien:
        o={(x,y):f.getpixel((x,y)) for y in range(17,20) for x in range(3,13) if f.getpixel((x,y)) in (1,11)}
        for q in o: f.putpixel(q,14)
    else:
        v=[f.getpixel((6,y0)),f.getpixel((6,y0+1))]
        for y in (0,1):
            for x in (6,9): f.putpixel((x,y0+y),f.getpixel((7,y0+y)))
    g=f.copy()
    if knik>0:
        for y in range(c+1,hl+2):
            for x in range(16) if P.n in HOED else range(2,14):
                if f.getpixel((x,y-1)) or P.n in HOED: g.putpixel((x,y),f.getpixel((x,y-1)))
    if knik<0:
        for y in range(c+1,min(21,y0+2)):
            for x in range(16): g.putpixel((x,y),f.getpixel((x,y+1)))
    if alien:
        for (x,y),k in o.items():
            if 3<=x+ox<=12: g.putpixel((x+ox,y+oy),k)
    else:
        for y in (0,1):
            for x in (6,9): g.putpixel((x+ox,y0+y+oy),v[y])
    return g
KRUIS=dict(mads='ef',eduardo='47',juninho='ce',carlos='24',kylie='7a',donna='9b',selena='47',ophelie='7b',xzoyc='be')
# eerste rij van het gezicht; daarboven schuift muts of haar een pixel mee (niet bij een brede hoedrand)
GEZICHT=dict(mads=18,eduardo=19,juninho=18,carlos=20,kylie=16,donna=17,selena=17,ophelie=17)
def kwartslag(P,q):
    """klein stukje naar links gedraaid, dezelfde verschuiving als Brendans worp (Jordi, 31 dec: "zo ver draait het hoofd ook weer niet"):
    gezicht 2 naar links, linkeroor weg, rechteroor 1 breder, ogen 1 rij omhoog; alleen eigen pixels"""
    if P.n=='xzoyc': return hoofd(P,q,0,-2,-1)
    f=q.copy(); y0=OOG[P.n]; huid=(P.l,P.d)
    if all(q.getpixel((x,y0-1)) in huid for x in(6,9)):
        v=[q.getpixel((6,y0)),q.getpixel((6,y0+1))]
        for x in (6,9):
            f.putpixel((x,y0+1),q.getpixel((7,y0+1))); f.putpixel((x,y0),v[1]); f.putpixel((x,y0-1),v[0])
    g=f.copy()
    for y in range(12,22):
        r=[f.getpixel((x,y)) for x in range(16)]
        if y>=GEZICHT[P.n]:
            rand=next(v for v in r if v); R=max(x for x in range(16) if r[x]); n=r[5:R]; E=min(R,13)
            n=[0,0,rand]+n+[r[R-1]]*(E-3-len(n))+[r[R]]; n+=[0]*(16-len(n))
            for x in range(16): g.putpixel((x,y),n[x])
        elif P.n not in HOED and not(P.n=='kylie' and y<13):
            vol=[x for x in range(16) if r[x]]
            for x in range(min(vol)+1,max(vol)-1): g.putpixel((x,y),r[x+1])
    return g
def lijf(P,f,kaart,romp,dx,dy,kleur=None,benen=None):
    """zet Brendans pixels neer in de kleuren van het personage"""
    A,B=(h(c) for c in SCHOEN[P.n]); b1,b2=benen or tuple(h(c) for c in BROEK[P.n]); kaal=P.n in('carlos','kylie'); m=brendan.lees(kaart)
    K15=min(range(1,16),key=lambda k:sum(P.p[k]))
    for (x,y),c in m.items():
        if c=='K': v=P.r if any(m.get((x+a,y+b),'') in tuple('HhA') for a,b in((1,0),(-1,0),(0,1),(0,-1))) else K15
        elif c in 'Tt':
            o=romp.getpixel((x-dx,y-dy)) if 0<=x-dx<16 and 0<=y-dy<32 else 0
            v=o or (P.m if c=='T' else P.M)
        elif c in brendan.BALKLEUR: v=kleur(brendan.BALKLEUR[c])
        else: v=dict(S=P.m,s=P.M,A=P.l if kaal else P.M,H=P.l,h=P.d,P=b1,p=b2,F=A,f=B)[c]
        P.z(f,x,y,v)
def kop(P): return lambda x,y: y<22 or (y==22 and (x<2 or x>13 or (P.n=='ophelie' and (x<4 or x>11))))
def surfen(P,w,r):
    """zittend: Brendans pixels, eigen hoofd"""
    uit=[]
    for k in range(3):
        f=P.leeg(); q=w.crop((k*16,0,k*16+16,32)); dx=9 if k==2 else 8
        romp=P.opzij(q) if k==2 else q; zit=dict(ophelie=(11,10),kylie=(1,2)).get(P.n) if k==1 else None
        lijf(P,f,brendan.SURF[k],romp,dx,1,benen=zit)
        if k==2:                       # Brendans rugzak eraf: daar hun eigen rug of tas uit het loopframe
            for y in range(23,28):
                for x in range(20,25): f.putpixel((x,y),romp.getpixel((x-dx,y-1)) if x-dx<16 else 0)
        if k==0:
            q=hoofd(P,q,1,0,0 if P.n=='carlos' else 1)
            for y,c in zip((28,29),KRUIS[P.n]):   # stuk tussen de voeten, met een iets donkerdere lijn eronder (Jordi, 31 dec)
                for x in (15,16): f.putpixel((x,y),h(c))
        P.op(f,q,dx,1,kop(P)); uit.append(f)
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
# per frame: plek van het hoofd (x, y), knik, ogen (x, y); knik None = kwartslag: een klein stukje naar links
KOP=[(1,1,1,1,0),(1,1,1,1,0),(1,1,1,0,0),(1,1,None,0,0),(0,0,None,0,0)]
def bal(P,w,veld,kleur):
    q=w.crop((0,0,16,32)); uit=[]
    for k,(hx,hy,knik,ox,oy) in enumerate(KOP):
        f=P.leeg(); P.op(f,q,8,0,lambda x,y:y>26 or (y>21 and 3<x<12))   # eigen benen: Brendan staat hier gewoon
        P.op(f,kwartslag(P,q) if knik is None else hoofd(P,q,knik,ox,oy),8+hx,hy,kop(P))
        g=P.leeg(); lijf(P,g,brendan.BAL[k],q,8,0,kleur)
        for y in range(32):
            for x in range(32):
                v=g.getpixel((x,y))
                if v and not(y<=21+hy and x>11 and f.getpixel((x,y))): f.putpixel((x,y),v)
        uit.append(f)
    return uit
# duiken: Brendans duikvel en onderwaterpalet letterlijk, alleen het hoofd is van henzelf
DUIKTINT=[(15,0),(8,40),(7,64),(6,92),(5,121),(9,160)]
def duiken(P,w,duik):
    """per vak: Brendans Pokémon, lijf, armen en handen; eigen hoofd met de ogen op zijn plek, in zijn zes blauwtinten"""
    uit=[]; lum=[.3*r+.59*g+.11*b for r,g,b in P.p]
    for k,(dx,dy,rij,x0) in enumerate(((8,-5,13,0),(8,-6,13,0),(7,-6,14,17))):
        f=P.leeg(); q=w.crop((k*16,0,k*16+16,32)); vol=lambda x,y:0<=x<16 and 0<=y<32 and q.getpixel((x,y))
        for y in range(rij,32):
            for x in range(32):
                if x>=x0 or y>15: f.putpixel((x,y),duik.getpixel((k*32+x,y)))
        for y in range(22):
            for x in range(16):
                v=vol(x,y)
                if not v: continue
                rand=not all(vol(x+a,y+b) for a,b in((1,0),(-1,0),(0,-1))) and lum[v]<155
                f.putpixel((x+dx,y+dy),15 if rand else min(DUIKTINT,key=lambda t:abs(t[1]-lum[v]*.75))[0])
        uit.append(f)
    return uit
