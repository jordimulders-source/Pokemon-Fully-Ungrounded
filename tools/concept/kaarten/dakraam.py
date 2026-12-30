"""Gym 7 (Grass, Switi Moksi City): Het Dakraam. python3 -B tools/concept/kaarten/dakraam.py [uitmap [snel]]   -> docs/concept/kaarten/gyms/zalen/dakraam/
Een schemerige kas met terrassen. In het dak zitten luiken, er staat er per zaal steeds één open (zaal 3: links één en rechts één). In het licht groeit alles: rank = ladder, reuzenblad op het water = brug,
heg = verspert de doorgang, taroblad = lift (sta erop en trek aan het touw ernaast). Gaat het luik dicht, dan krimpt het weer.
De zalen komen uit dakraam_zoek.py; `controle()` bewijst op de echte cellen dat je uit elke stand zowel het podium als de uitgang haalt.
Standen per groep luiken (GROEPEN): 0..3 = k-de luik open, 4 = alles dicht, 5..8 = luik k open met planten die nog halverwege zijn."""
import sys,os
from collections import deque
from gymzaal import *
import gymzaal
UIT=REPO+'docs/concept/kaarten/gyms/zalen/dakraam/'; DICHT=4; STANDEN=9; BEURTEN=250000      # BEURTEN: zoekstappen voor de paletten
Z1=dict(R=2,n=2,luik=[(0,0),(1,0)],gat=['bed','water'],hor={(0,0):'w',(1,0):('blad',1),(0,1):('haag',0),(1,1):'w'},ver={(0,0):('rank',0),(1,0):('rank',0),(2,0):('lift',1,1)},
        touw={(0,0):[0,1],(1,0):[0,1],(2,0):[1,0],(0,1):[1],(1,1):[0],(2,1):[]},start=(0,0),doel=(2,1),stijl='peper')
Z2=dict(R=3,n=4,luik=[(1,0),(0,1),(0,0),(1,1)],gat=['water','bed'],hor={(0,0):('blad',2),(1,0):('haag',0),(0,1):('blad',1),(1,1):'w',(0,2):'w',(1,2):('haag',3)},
        ver={(0,0):('lift',2,2),(1,0):('rank',2),(2,0):('lift',0,0),(0,1):('lift',1,1),(1,1):('lift',3,0),(2,1):('lift',3,3)},
        touw={(0,0):[2,3],(1,0):[0,3],(2,0):[0,1],(0,1):[1],(1,1):[0,2],(2,1):[3,1],(0,2):[],(1,2):[3,2],(2,2):[0]},start=(2,0),doel=(0,2),stijl='boon')
# zaal 3: twee rails in het dak (dub): links en rechts staat elk één luik open, een touw schuift alleen het luik van zijn eigen helft
Z3=dict(R=3,n=4,dub=1,luik=[(0,0),(0,1),(1,1),(1,0)],gat=['bed','water'],hor={(0,0):('haag',0),(1,0):('blad',3),(0,1):'w',(1,1):('blad',2),(0,2):('haag',1),(1,2):'w'},
        ver={(0,0):('rank',0),(1,0):('rank',0),(2,0):('lift',3,3),(0,1):('lift',1,0),(1,1):('lift',1,1),(2,1):('lift',2,2)},
        touw={(0,0):[1],(1,0):[0],(2,0):[3,2],(0,1):[0,1],(1,1):[1,2],(2,1):[2,0],(0,2):[1,2],(1,2):[0,3],(2,2):[]},start=(0,0),doel=(2,2),stijl='bloem')
ZALEN=[Z1,Z2,Z3]
GROEPEN=[(z,[w for w in range(q['n']) if not q.get('dub') or q['luik'][w][0]==c]) for z,q in enumerate(ZALEN) for c in range(1+q.get('dub',0))]      # (zaal, luiken waarvan er steeds één open staat)
W=18; HL=12
OY=[0]*4                                                          # bovenste rij per zaal (3 = zaal van de leader)
_y=HL
for _z in (2,1,0): OY[_z]=_y; _y+=3+6*ZALEN[_z]['R']-2
OY[3]=0; H=_y+2
X0=lambda c:1+c*6
TY=lambda z,r:OY[z]+3+(ZALEN[z]['R']-1-r)*6                      # bovenste vloerrij van een terras
def kolom(z,c,r):
    """kolom (0 of 3) waar de rank, trap of lift van vak (c,r) omhoog staat"""
    q=ZALEN[z]; e=q['ver'].get((c,r),'w')
    if e=='w': return None
    if e=='o': return 3 if c==2 else 0
    a,b=q['luik'][e[1]]; assert b==r and a in(c,c-1); return 3 if a==c else 0
# ---- kleuren
from dakraam_decor import VL,MUUR,GR,DG,WA,AA,RD,GL,RZ,WT,PT,BL,VORM
import dakraam_decor as dd
import gymdelen as gd
schaduw_podium=[]
def donker(a):
    """hetzelfde beeld in de schemer"""
    f=a.astype(float); q=f*(.46,.58,.64)+(4,8,34); w=f*(.62,.60,.62)+(4,4,10)
    for c in EIGEN: m=(a==np.array(c,np.uint8)).all(-1); q[m]=w[m]*(1.25 if c in GEEL else 1)                       # rood, geel en roze houden hun eigen kleur, anders zijn de tekens niet uit elkaar te houden
    q[((a&0xF8)==0xF8).all(-1)]=(184,200,216); return np.clip(q,0,255).astype(np.uint8)     # het wit van de tekens blijft lichtgrijs
GEEL=[tuple(int(v)&0xF8 for v in c[:3]) for c in GL[1:4]]
EIGEN=[tuple(int(v)&0xF8 for v in c[:3]) for R in (RD,GL,RZ) for c in R[1:4]]
# ---- texturen (indextegels)
def vloertex():
    """plavuizen van 16 breed in halfsteens verband, met hier en daar een sleetse plek"""
    t=np.ones((32,32),int); r=random.Random(5)
    for y in range(32):
        for x in range(32):
            j,i=y%16,(x+(8 if (y//16)%2 else 0))%16; t[y,x]=2 if j==15 or i==15 else 1
    t[22,20]=t[23,21]=2
    return t
def muurtex():
    """keermuur van gestapelde baksteen (32 hoog) met een houten dekbalk en mos"""
    t=np.ones((32,32),int)
    for y in range(32):
        for x in range(32):
            j=(y-6)%5; i=(x+((y-6)//5%2)*4)%8; t[y,x]=3 if j==4 or i==7 else 0 if j==0 and i<5 else 2 if (x//8*3+(y-6)//5*5)%7==0 else 1
    return t
VT,MT_=vloertex(),muurtex()
def golf():
    t=np.full((16,16),2)
    for y in range(16):
        for x in range(16):
            q=(y+[0,0,1,1,1,1,0,0][x%8]+(4 if x>7 else 0))%8; t[y,x]=1 if q==1 and x%8 not in(3,) else 3 if q==5 and x%8 in(1,2,3) else 2
    return t
GT=golf()
# ---- planten: g = grootte 0 klein, 1 halverwege, 2 vol
def pijl(o,m): c=C(o.w,o.h); c.a=o.a[:,::-1].copy(); return c if m else o
def bladje(c,x,y,R,s=1,k=1):
    """los blaadje van 4 breed, s = kant"""
    for i,j,t in ((0,0,1),(1,-1,0),(2,-1,1),(1,0,1),(2,0,2),(3,0,2),(1,1,2),(2,1,3)): c.p(x+s*i,y+j,R[t])
def rank(g):
    """16x48: onderste cel = grond, daarboven twee cellen muur"""
    c=C(16,52); top=(38,18,1)[g]
    for x,f in ((3,0),(11,2)):                                    # twee stengels
        for y in range(top,48): X=x+(1 if (y+f)%12<6 else 0); c.r(X-1,y,X+2,y,GR[4]); c.r(X,y,X+1,y,GR[2] if (y+f)%6<3 else GR[3])
    if g:
        for y in range(top+3,46,6): c.r(3,y-1,12,y+2,GR[4]); c.r(3,y,12,y+1,GR[1]); c.r(3,y,12,y,GR[0])      # sporten van stengel
        for i,y in enumerate(range(top+2,46,5)): bladje(c,2 if i%2 else 13,y,GR,-1 if i%2 else 1); bladje(c,4 if i%2 else 11,y+2,GR,-1 if i%2 else 1)
        for i,y in enumerate(range(top+4,44,11)): X=(1,13)[i%2]; c.r(X-1,y,X+1,y,RZ[1]); c.r(X,y-1,X,y+1,RZ[1]); c.p(X,y,WT[0])
    else:
        for X,y,s in ((3,39,-1),(5,41,1),(11,38,-1),(13,42,1)): bladje(c,X,y,GR,s)
    return c
def victoria(g):
    """reuzenblad (Victoria) van 32x32 op het water"""
    c=C(32,32)
    def blad(cx,cy,rx,ry,h=3):
        for y in range(-ry-1,ry+h+2):
            for x in range(-rx-1,rx+1):
                u=(x+.5)/rx; d=u*u+((y+.5)/ry)**2; e=u*u+((y+.5-h)/ry)**2; i=u*u+((y+.5)/max(1,(ry-2)))**2*1.0
                if d<1: a=math.atan2((y+.5)/ry,u); n=(a/(2*math.pi)*10)%1; c.p(cx+x,cy+y,GR[0] if d>.80 else GR[3] if d>.66 and y<0 else GR[0] if (n<.10 or n>.93) and d>.03 else GR[1] if (x+y)<0 else GR[1] if d<.36 else GR[2])
                elif e<1: c.p(cx+x,cy+y,RZ[3] if (cx+x)%4 else RZ[2])
                elif u*u+((y+.5-h)/(ry+1.2))**2<1.06 and abs(u)<1: c.p(cx+x,cy+y,WA[4])
    if g==2: blad(16,15,15,13,3)
    elif g==1: blad(16,16,10,8,2)
    else: blad(9,11,5,4,1); blad(22,20,6,4,1)
    return c
def taro(g):
    """liftblad, 24x54: onderste cel = grond. Klein: plat op de grond; halverwege: blad een cel hoger; vol: twee cellen hoger, gelijk met het terras"""
    c=C(24,54); t=(36,20,2)[g]; rx,ry=((7.8,7.6),(7.9,8),(7.9,9))[g]; cx=12
    c.r(cx-7,45,cx+6,51,AA[4]); c.r(cx-6,46,cx+5,50,AA[1]); c.r(cx-6,46,cx+5,46,AA[0])
    if g:                                                         # dikke steel met een scheut
        for y in range(t+12,49): c.r(cx-3,y,cx+2,y,GR[4]); c.r(cx-2,y,cx+1,y,GR[1]); c.p(cx-2,y,GR[0]); c.p(cx+1,y,GR[2]); y%8==0 and c.r(cx-2,y,cx+1,y,GR[3])
        bladje(c,cx+3,40,GR,1); bladje(c,cx-4,44,GR,-1)
    for y in range(-1,19):                                        # breed hart met de punt naar voren, lichte nerven en een omgekrulde rand
        for x in range(24):
            i,j=(x-11.5)/rx,(y+.5-ry)/ry; k=1-.32*max(0,j); d=(i/k)**2+j*j
            if j<-.62 and abs(i)<.12: continue
            if d<1: n=abs(abs(i)-abs(((y*1.0+abs(x-11.5)*.7)%5)-9)*0)<0; c.p(x,t+y,GR[4] if d>.87 else GR[0] if d>.70 and j<.2 else GR[0] if abs(i)<.07 or (int(y+abs(x-11.5)*.6)%5==0 and d<.62) else GR[1] if i<.12 else GR[2])
    if g:
        for x in range(cx-9,cx+9):                                # schaduwrand onder het blad
            yy=[y for y in range(t+6,t+20) if c.a[y,x,3]]
            if yy and yy[-1]<t+12+4: c.p(x,yy[-1]+1,GR[4])
    return c
def wortel():
    """holle wortel: de korte weg tussen podium en ingang"""
    c=C(32,40); T=Toneel(32,40,40); T.zet(plus(cil(16,31,13,7,0,22),bol(16,31,21,13,7,9)),lambda q:np.where((I(q.x+np.sin(q.z/4)*2)%5==0),1,0),HOUT,z=(0,34)); c=T.teken()
    for y in range(15,34):
        k=min(6,int((y-14)**.5*3)); c.r(16-k-1,y,15+k+1,y,HOUT[3]); c.r(16-k,y,15+k,y,AA[4])
    for x,y in ((5,9),(24,13),(9,4),(20,5)): bladje(c,x,y,GR,1)
    c.outline(HOUT[4]); o=C(36,40)                                  # slagschaduw op de vloer, rechts en onder de voet
    for y in range(18,40):
        for x in range(36):
            if ((x-19)/16.5)**2+((y-32)/7.5)**2<1: o.p(x,y,VL[3])
    o.at(c,2,0); return o
def raam():
    """kasraam met groene luiken; buiten staat de boom"""
    c=C(32,24); c.r(0,0,31,22,GR[4]); c.r(9,1,22,21,WT[1]); c.r(10,2,21,20,WT[3])
    for x0 in (11,17): 
        for y0 in (3,12):
            c.r(x0,y0,x0+3,y0+7,BL[1]); c.p(x0,y0+1,WT[0]); c.p(x0+1,y0,WT[0]); c.r(x0,y0+5,x0+3,y0+7,DG[2]); c.p(x0+1,y0+4,DG[2]); c.p(x0+2,y0+5,DG[1])
    for x0 in (1,23):
        c.r(x0,1,x0+7,21,DG[2]); c.r(x0,1,x0,21,DG[1])
        for y in range(3,20,3): c.r(x0+1,y,x0+6,y,DG[3]); c.r(x0+1,y+1,x0+6,y+1,DG[1])
    c.r(8,21,23,23,WT[4]); c.r(9,21,22,22,WT[0]); return c
def boom():
    """de stam van de reuzenboom die buiten door het dak komt, met wortels over de vloer (128x112)"""
    T=Toneel(144,112,120); cx,cy=72,92
    T.zet(draai(cx,cy,lambda z:24+16*np.clip((26-z)/26,0,1.2)**1.6,0,92,.55),lambda q:np.where((I(np.arctan2(q.x-cx,q.y-cy)*8)+I(q.z)//10)%4==0,1,np.where((I(np.arctan2(q.x-cx,q.y-cy)*8+q.z/14)%5==1),-.5,0)),HOUT,z=(0,92))
    for s in (-1,1):
        for P_ in ([(18,cy+4,16,8),(36,cy+8,7,6),(52,cy+6,5,4.5),(66,cy+10,2,3)],[(10,cy+10,14,7),(24,cy+15,5,5),(38,cy+17,2,3)]):
            f,X,Z=kabel([(cx+s*a,b,z,q) for a,b,z,q in P_],4); T.zet(f,lambda q:np.where((I(q.x)+I(q.z)*2)%9==0,.8,0),HOUT,x=X,z=Z)
    c=T.teken(); c.outline(HOUT[4]); c.a[:,104:]=c.a[:,:40][:,::-1]; return c      # wortels gespiegeld: scheelt tegels
# ---- de zaal
def licht(z,k):
    """open luiken en grootte van de planten in stand k: van elke groep het k-de luik"""
    if k==DICHT: return (),0
    j,g=(k,2) if k<4 else (k-5,1); return tuple(l[j if j<len(l) else 0] for zz,l in GROEPEN if zz==z),g
def groep(z,w):
    """(groep, volgnummer daarin) van luik w van zaal z"""
    return next((i,l.index(w)) for i,(zz,l) in enumerate(GROEPEN) if zz==z and w in l)
def plek(z,w):
    """lichtplek van luik w: 6x6 cellen (linksboven)"""
    c,b=ZALEN[z]['luik'][w]; return X0(c)+2,TY(z,b+1)+2
def rijen_(z,c,y,e):
    """rij waarop de doorgang tussen vak (c,y) en (c+1,y) begint; die is twee cellen hoog"""
    if e=='o': return TY(z,y)+1
    b=ZALEN[z]['luik'][e[1]][1]; return TY(z,y)+(0 if b==y else 2)
def deuren():
    """per zaal: kolom van de doorgang in de noordwand"""
    return [X0(q['doel'][0])+(2 if i==0 else 1) for i,q in enumerate(ZALEN)]
def touwen(z):
    """[(luik,x,y,liftkant)]: plaats van elk touw; het touw naast een liftblad staat aan die kant"""
    q=ZALEN[z]; uit=[]
    for (c,r),t in q['touw'].items():
        x,y=X0(c),TY(z,r); e=q['ver'].get((c,r),'w'); kol=kolom(z,c,r) if e!='w' else None; vrij=[2,1]
        if r==q['R']-1:                                          # bovenste terras: naast de deur, en niet naast de goot
            vrij=[2,1]
            if (c,r)==q['doel']: vrij.remove(deuren()[z]-x)
        elif q.get('dub') and c!=1: t=sorted(t,key=lambda w:q['luik'][w][0]!=min(c,1)); vrij=[1,2] if kol==0 else [2,1]      # touw van de andere helft buiten het licht van deze helft
        elif q.get('dub'): t=sorted(t,key=lambda w:q['luik'][w][0]); vrij=[1,2] if len(t)==2 or q['luik'][t[0]][0]==0 else [2]
        elif kol==0: vrij=[1,2]
        for i,p in enumerate(t): s=vrij[i]; uit.append((p,x+s,y,(1 if kol==0 else -1) if e!='w' and e[0]=='lift' and p==e[2] else 0))     # liftkant 1: blad links van het touw
    return uit
MAG={('bak','plant'):'groeit in de bak',('touw','touwkast'):'touw loopt de kast in',('klimrek','rank'):'groeit langs het rek',('plantgat','rank'):'groeit uit het plantgat',('dekbalk','rank'):'je klimt eroverheen',('rails','taro'):'lift langs de stijlen',('dekbalk','taro'):'het blad komt op het terras uit',
     ('blad','goot'):'drijft op het water',('brug','goot'):'ligt over het water',('goot','spuier'):'water loopt erin',('dekbalk','goot'):'waterval over de keermuur',('dekbalk','trap'):'trap door de keermuur',('boom','rand'):'stam gaat door het dak',('deurbalk','rand'):'balk in de doorgang'}
ZELFDE=[(tuple(a)[:3],tuple(b)[:3]) for R,N in ((ROOD,RD),(dd.TEJA,PT),(dd.KLEI,PT),(OKER,GL),(GOUD,GL),(BLAD,GR),(KALK,WT),(TURK,WA)) for a,b in zip(R,N)]+[(tuple(a)[:3],tuple(HOUT[4])[:3]) for a in (RD[4],PT[4],GL[4],RZ[4],MUUR[4],dd.ZWARTM[4],dd.TEJA[4],dd.KLEI[4],OKER[4],GOUD[4],ROOD[4])]
class Dak(Zaal):
    def __init__(s): super().__init__(W,H,STANDEN,'dakraam'); s.deel=False; s.schaduw=[]; s.wat=[[] for _ in range(STANDEN)]; s.snel=False
    def leg(s,k,o,x,y,naam): s.g[k].at(o,x,y); s.meld(k,naam,x,y,o.a[...,3]>0)
    def meld(s,k,naam,x,y,m): s.wat[k].append((naam,x,y,m))
    def vlak(s,naam,X,Y,X2,Y2): [s.meld(k,naam,X,Y,np.ones((Y2-Y+1,X2-X+1),bool)) for k in range(STANDEN)]
    def overlap(s):
        """legt de getekende pixels van alle voorwerpen over elkaar; alleen wat in MAG staat, mag elkaar raken"""
        rest={}
        for k in range(STANDEN):
            L=s.wat[k]
            for i,(a,x,y,m) in enumerate(L):
                for b,u,v,n in L[i+1:]:
                    x0,x1,y0,y1=max(x,u),min(x+m.shape[1],u+n.shape[1]),max(y,v),min(y+m.shape[0],v+n.shape[0])
                    if x0<x1 and y0<y1:
                        t=int((m[y0-y:y1-y,x0-x:x1-x]&n[y0-v:y1-v,x0-u:x1-u]).sum())
                        if t: rest.setdefault(tuple(sorted((a,b))),{}).setdefault((x0//P,y0//P),t)
        fout={p:q for p,q in rest.items() if p not in MAG and p[::-1] not in MAG}
        for p,q in sorted(rest.items()): print('  overlap',*p,len(q),'keer','' if p not in fout else 'FOUT '+str(q))
        return fout
    def zet(s,k,o,x,y,dx=0,dy=0,aan=None,naam='?'):
        s.meld(k,naam,x*P+8-o.w//2+dx,y*P+P-o.h+dy,o.a[...,3]>0)
        s.ob[k].append((y*P+P+dy,x*P+8-o.w//2+dx,y*P+P-o.h+dy,o,aan))      # aan: True = altijd in het licht, None = zoals de vloer eronder
    def bouw(s,uit,log=print):
        """alles in volle kleuren op LP paletten brengen en pas dan dimmen: schemer is zo dezelfde tegel met een ander palet"""
        LP=6; n=s.n; DR=deuren(); mx=X0(ZALEN[0]['start'][0])+1; h,w=H*2,W*2; G=np.stack([g.a for g in s.g]); B=np.zeros_like(G); lb=np.zeros((n,h,w),bool); lg=np.zeros((n,h,w),bool); lg[:,:HL*2]=True
        for k in range(n):
            c=s.b[k]
            for v,x,y,o,l in sorted(s.ob[k],key=lambda t:t[0]):
                c.at(o,x,y)
                if l: m=o.a[...,3]>0; yy,xx=np.nonzero(m); yy+=y; xx+=x; v_=(yy>=0)&(yy<H*P)&(xx>=0)&(xx<W*P); lb[k,yy[v_]//8,xx[v_]//8]=True
            B[k]=c.a
            lg[k,H*2-4:,mx*2:mx*2+2]=True
            for z in range(3):
                us,_=licht(z,k); lg[k,OY[z]*2:OY[z]*2+6,DR[z]*2:DR[z]*2+2]=True
                for u in us: x,y=plek(z,u); lg[k,y*2:y*2+12,x*2:x*2+12]=True
        lb|=lg
        for A in (G,B):                                           # reeksen uit de bouwdoos op de tinten van deze zaal: minder kleuren, dus minder sprongen
            c0=A[...,:3].copy()
            for van,naar in ZELFDE: A[(c0==np.array(van,np.uint8)).all(-1),:3]=naar
        A=np.stack([G,B]); A[...,:3]&=0xF8; A[A[...,3]==0]=0; T=A.reshape(2,n,h,8,w,8,4).transpose(0,1,2,4,3,5,6); vorm=T.shape; T=T.reshape(-1,8,8,4); T0=T.reshape(vorm); l=np.stack([lg,lb])[...,None,None,None]; s.getekend=np.where(l,T0,np.concatenate([donker(T0[...,:3]),T0[...,3:]],-1)).transpose(0,1,2,4,3,5,6).reshape(2,n*H*P,W*P,4)
        if s.snel: return
        un,ix,cnt=np.unique(T.reshape(len(T),-1),axis=0,return_inverse=True,return_counts=True); un=un.reshape(-1,8,8,4); ix=ix.ravel()
        vol=[i for i in range(len(un)) if un[i][...,3].any()]
        # zes paletten zoeken op alle verschillende tegels; elke tegel komt meteen in zijn palet
        q=np.stack([un[i] for i in vol]); G2=np.zeros((-(-len(q)//64)*64,8,8,4),np.uint8); G2[:len(q)]=q; vl2=lambda a:a.reshape(-1,64,8,8,4).transpose(0,2,1,3,4).reshape(-1,512,4).copy(); G2=vl2(G2); leeg=np.zeros_like(G2)
        # tegels met wit (borden) en met echt rood (Poké Ball op de zuil) wegen zwaar: daar valt een verkeerde tint het meest op
        Pl=palet_zoeken(G2,leeg,LP,BEURTEN,log,np.maximum(1,cnt[vol]//n)*np.where((q==0xF8).all(-1).sum((1,2))>3,60,1)*np.where(sum((q[...,:3]==np.array(r[:3],np.uint8)&0xF8).all(-1).sum((1,2)) for r in RD[:3])>5,25,1)); q2=G2.reshape(-1,8,64,8,4).transpose(0,2,1,3,4).reshape(-1,8,8,4)[:len(q)]; ke=[]
        for i,t in zip(vol,q2): un[i]=t; m=t[...,3]>0; ke.append(int(np.argmin([gba._d(t[m][:,:3].astype(float),p.astype(float)).min(1).sum() for p in Pl])))
        # schemerkleur per paletkleur, zonder dubbelen (anders is de donkere tegel een andere tekening)
        pk=np.zeros(len(un),int); pk[vol]=ke; DK=[]
        for j,p in enumerate(Pl):                                 # elke paletkleur wordt gedimd als de getekende kleur die er het vaakst op valt, niet als het gemiddelde
            stem=[{} for _ in p]
            for i,o in zip(vol,q):
                if pk[i]!=j: continue
                m=o[...,3]>0; cc=o[m][:,:3]
                for a_,c_ in zip(gba._d(un[i][m][:,:3].astype(float),p.astype(float)).argmin(1),cc): c_=tuple(int(v) for v in c_); stem[a_][c_]=stem[a_].get(c_,0)+int(cnt[i])*(1000 if c_==(248,)*3 else 1)
            uit_=[]; p=np.array([max(t,key=t.get) if t else tuple(int(v) for v in c) for t,c in zip(stem,p)],np.uint8)
            for c in donker(p[None])[0]&0xF8:
                c=[int(v) for v in c]; i=0
                while tuple(c) in uit_: c[i%3]+=8; i+=1
                uit_.append(tuple(c))
            DK.append(np.array(uit_,np.uint8))
        du=un.copy()
        for i in vol: m=un[i][...,3]>0; pp=Pl[pk[i]]; du[i][m,:3]=DK[pk[i]][gba._d(un[i][m][:,:3].astype(float),pp.astype(float)).argmin(1)]
        T=un[ix].reshape(vorm); l=np.stack([lg,lb])[...,None,None]; T=np.where(l[...,None],T,du[ix].reshape(vorm)); T=T.transpose(0,1,2,4,3,5,6).reshape(2,n,H*P,W*P,4)
        for k in range(n): s.g[k].a=T[0,k].copy(); s.b[k].a=T[1,k].copy()
        s.licht=(lg,lb); s.ob=[[] for _ in range(n)]; return super().bouw(uit,log)
def teken():
    K=Dak(); D=dict(touwen=[],bellen=[],liften=[],merken=[],deuren=deuren()); vl=np.zeros((H,W),bool); blok=np.zeros((STANDEN,H,W),bool); vast=[]; muurdeco={}
    for z,q in enumerate(ZALEN):
        R=q['R']; gr=[i for i,(zz,_) in enumerate(GROEPEN) if zz==z]; K.eigenaar[OY[z]:OY[z]+3+6*R-2]=gr[0]; K.eigenaar[OY[z]:OY[z]+3+6*R-2,X0(1)+2:]=gr[-1]
        for r in range(R): vl[TY(z,r):TY(z,r)+4,1:W-1]=True
        vl[OY[z]:OY[z]+3,D['deuren'][z]]=True
    vl[3:HL,1:W-1]=True; mx=X0(ZALEN[0]['start'][0])+1; vl[H-2:H,mx]=True; D['mat']=(mx,H-1); K.gedrag[H-1,mx]=MBN['MB_SOUTH_ARROW_WARP']
    px=lambda m:np.kron(m,np.ones((P,P),bool)); KL,KS=dd.kasrand(True),dd.kasrand(False); KR=C(16,32); KR.a=KS.a[:,::-1].copy()
    # ---- vaste grond, één keer; daarna per stand kopiëren
    g=K.g[0]
    for y in (*OY,H-2):                                           # dwarswanden: ruiten van twee cellen breed
        for x in range(1,W-1,2): g.at(KL,x*P,y*P)
    for y in range(0,H-2,2): g.at(KS,0,y*P); g.at(KR,(W-1)*P,y*P)
    K.tex(0,px(vl),VT,VL); X,Y=mx*P,(H-2)*P; g.r(X-2,Y,X-1,Y+31,WT[2]); g.r(X+16,Y,X+17,Y+31,WT[2]); g.r(X-3,Y,X-3,Y+31,WT[4]); g.r(X+18,Y,X+18,Y+31,WT[4])
    faces=[]                                                      # (y, noordwand?)
    for z in range(4):
        faces.append((OY[z]+1,True))
        if z<3: faces+=[(TY(z,r)-2,False) for r in range(ZALEN[z]['R']-1)]
    mu=np.zeros((H*P,W*P),bool); mu[px(~vl)]=True; mu[(H-1)*P:]=False
    for y,_ in faces: mu[y*P:y*P+32,P:(W-1)*P]=False
    [K.meld(k,'rand',0,0,mu) for k in range(STANDEN)]
    for y,noord in faces:
        Y=y*P; noord or K.vlak('dekbalk',P,Y,(W-1)*P-1,Y+5); m=np.zeros((H*P,W*P),bool); m[Y:Y+32,P:(W-1)*P]=True
        for z in range(3):
            if OY[z]+1==y: m[Y:Y+32,D['deuren'][z]*P:D['deuren'][z]*P+16]=False
        t=np.roll(MT_,Y%32,0); K.tex(0,m,t,MUUR); d=np.zeros_like(m)
        if noord:                                                 # boven: witte planken, onder: baksteen
            d[Y:Y+21]=True; d&=m; pl=np.full((8,8),2); pl[7]=3; K.tex(0,d,np.roll(pl,Y%8,0),WT); a=g.a
            for yy,k in ((Y,WT[4]),(Y+1,WT[2]),(Y+21,WT[4]),(Y+20,WT[2])): a[yy,m[yy],:3]=k
        else:
            for yy,k in ((Y,AA[4]),(Y+1,AA[0]),(Y+2,AA[1]),(Y+3,AA[1]),(Y+4,AA[2]),(Y+5,AA[4]),(Y+6,MUUR[3])): g.a[yy,m[yy],:3]=k
        g.a[Y+31,m[Y+31],:3]=MUUR[4]
        for x in range(P,(W-1)*P):                                # gras en mos aan de voet
            n={2:3,3:2,9:4,10:3,17:2,18:3,29:2}.get(x%32,0)
            if m[Y+31,x] and n: g.r(x,Y+32-n,x,Y+31,GR[2 if x%2 else 3])
        g.shade(P,Y+32,(W-1)*P-1,Y+34,[VL])
    for z,q in enumerate(ZALEN):                                  # goten en bedden tussen de vakken
        for c in (0,1):
            x=X0(c)+4; X=x*P; water=q['gat'][c]=='water'
            for r in range(q['R']):
                y=TY(z,r); Y=y*P; e=q['hor'][c,r]
                if water:
                    m=np.zeros((H*P,W*P),bool); m[Y:Y+64,X:X+32]=True; K.tex(0,m,GT,WA); blok[:,y:y+4,x:x+2]=True
                    for xx,t in ((X,1),(X+1,1),(X+2,2),(X+3,4),(X+31,3),(X+30,1),(X+29,1),(X+28,4)): g.r(xx,Y,xx,Y+63,WT[t])
                    for yy in range(Y+5,Y+64,8): g.r(X,yy,X+2,yy,WT[3]); g.r(X+29,yy+3,X+31,yy+3,WT[3])
                    K.vlak('goot',X,Y-(32 if r<q['R']-1 else 0),X+31,Y+63); F=Y-32                                         # waterval langs de keermuur, of een spuier in de noordwand
                    if r<q['R']-1:
                        for xx in range(X+3,X+29): 
                            for yy in range(F,F+32): j=((xx-X)*7)%5; v=yy-F; g.p(xx,yy,WA[4] if xx in(X+3,X+28) else WA[0] if (v+j*5)%16<5 and j in(0,2) else WA[1] if (v+j*3)%8<5 else WA[2])
                        for xx in range(X+4,X+28): g.p(xx,F+31+((xx-X)%3==0),WA[0]); g.p(xx,F+33+((xx-X)*5%4),WA[0]); g.p(xx,F,WA[0])
                    else:
                        g.r(X+7,F+10,X+24,F+31,WT[4]); g.r(X+8,F+11,X+23,F+31,WT[2]); g.r(X+8,F+11,X+23,F+12,WT[1]); g.r(X+11,F+15,X+20,F+31,AA[4])
                        for xx in range(X+12,X+20):
                            for yy in range(F+20,F+34): g.p(xx,yy,WA[0] if (xx*3+yy)%5==0 else WA[1])
                        muurdeco[x,y]=muurdeco[x+1,y]=1; K.vlak('spuier',X+7,F+10,X+24,F+33)
                    if r==0: g.r(X+4,Y+58,X+27,Y+63,WA[4]); [g.r(xx,Y+57,xx+1,Y+63,WT[3]) for xx in range(X+6,X+27,5)]
                    if e=='o':
                        yy=rijen_(z,c,r,e); YY=yy*P; blok[:,yy:yy+2,x:x+2]=False; K.vlak('brug',X-3,YY+1,X+34,YY+31); g.r(X-2,YY+3,X+33,YY+31,WA[4])
                        for i in range(9): a=X-2+i*4; g.r(a,YY+2,a+3,YY+28,HOUT[1]); g.r(a,YY+2,a,YY+28,HOUT[0]); g.r(a+3,YY+2,a+3,YY+28,HOUT[3])
                        for b in (2,28): g.r(X-3,YY+b-1,X+34,YY+b+1,HOUT[4]); g.r(X-3,YY+b,X+34,YY+b,HOUT[1])
                else:
                    open_=set()
                    if e!='w': yy=rijen_(z,c,r,e); open_={yy,yy+1}
                    bed=[yy for yy in range(y,y+4) if yy not in open_]; blok[:,bed,x:x+2]=True
                    i=0
                    while i<len(bed):                              # aaneengesloten stukken bed
                        j=i
                        while j+1<len(bed) and bed[j+1]==bed[j]+1: j+=1
                        A,B=bed[i]*P,bed[j]*P+15; g.at(dd.bak(2,j-i+1),X,A); K.vlak('bak',X,A,X+31,B); K.schaduw.append((x,bed[i],2,j-i+1)); vast+=[('plant',gw(q['stijl']),x+u,yy,0,-8) for yy in bed[i+(bed[i]-1 in open_ and e[0]=='haag'):j+1] for u in (0,1)]; i=j+1      # onder een heg blijft de achterste rij leeg, anders steken de planten ervoor
    # ---- merktekens op de hoeken van elke lichtplek, een dunne rand eromheen
    for z,q in enumerate(ZALEN):
        for w in range(q['n']):
            a,b=plek(z,w); D['merken'].append((z,w,a,b)); o=dd.merk(w)
            for x,y in ((a,b),(a+5,b),(a,b+5),(a+5,b+5)): g.at(o,x*P,y*P); K.vlak('merk',x*P+1,y*P+1,x*P+14,y*P+14)
        for (c,r),e in q['ver'].items():                          # klimrekjes en trappen
            if e=='w': continue
            x=X0(c)+kolom(z,c,r); y=TY(z,r); X,Y=x*P,y*P
            if e=='o':
                g.r(X,Y-32,X+15,Y-1,AA[4]); K.vlak('trap',X,Y-32,X+15,Y-1)      # houten trap: licht treedvlak, donkere voorkant
                for i in range(4): j=Y-32+i*8; g.r(X+2,j,X+13,j+3,AA[0]); g.r(X+2,j+4,X+13,j+4,AA[1]); g.r(X+2,j+5,X+13,j+6,AA[2])
                for x_ in (X,X+14): g.r(x_,Y-32,x_+1,Y-1,AA[2]); g.r(x_,Y-32,x_,Y-1,AA[4])
            elif e[0]=='rank': g.at(dd.klimrek(),X,Y-32); g.at(dd.grondgat(),X,Y+1); K.vlak('klimrek',X,Y-25,X+15,Y-1); K.vlak('plantgat',X,Y+1,X+15,Y+11)
            else: g.at(dd.rails(),X,Y-32); K.vlak('rails',X,Y-25,X+15,Y-1)
    for z in range(3):                                            # deurpost
        X,Y=D['deuren'][z]*P,OY[z]*P; g.r(X,Y+16,X+1,Y+47,AA[4]); g.r(X+14,Y+16,X+15,Y+47,AA[4]); g.shade(X,Y+8,X+15,Y+30,[VL]); g.r(X,Y+8,X+15,Y+15,VL[3])
    K.g[0]=g
    # ---- zaal van de leader
    cx=8; X,Y=(cx-2)*P,6*P; c=g; c.at(gd.podium(GR,t_blad),X,Y); K.vlak('podium',X,Y,X+79,Y+39); schaduw_podium.append((X,Y)); D['leader']=(cx,7)
    for x in (3,12): c.at(dd.bak(2,2),x*P,9*P); K.vlak('bak',x*P,9*P,x*P+31,11*P-1); K.schaduw.append((x,9,2,2))
    X,Y=mx*P,(H-2)*P; c.at(gd.mat(),X,Y+16)
    for k in range(1,STANDEN): K.g[k].a=g.a.copy()
    # ---- per stand: planten, touwen
    TW=[(z,*t) for z in range(3) for t in touwen(z)]; PL={}
    for k in range(STANDEN):
        c=K.g[k]
        for z,q in enumerate(ZALEN):
            w,gr=licht(z,k)
            for (cc,r),e in q['hor'].items():
                if e in('w','o'): continue
                s=gr if e[1] in w else 0; x,y=X0(cc)+4,rijen_(z,cc,r,e)
                if e[0]=='blad': K.leg(k,PL.setdefault(('v',s),victoria(s)),x*P,y*P,'blad'); blok[k,y:y+2,x:x+2]=s==0
                else:
                    if s: 
                        o=PL.setdefault(('h',s),dd.heg(s)); K.zet(k,o,x,y+1,8,0,True,'heg'); blok[k,y:y+2,x:x+2]=True
                    else: K.leg(k,PL.setdefault(('h',0),dd.heg(0)),x*P,y*P,'zaailingen')
            for (cc,r),e in q['ver'].items():
                if e=='w': continue
                x,y=X0(cc)+kolom(z,cc,r),TY(z,r)
                if e=='o': vl[y-2:y,x]=True; continue
                s=gr if e[1] in w else 0
                if e[0]=='rank': K.leg(k,PL.setdefault(('r',s),rank(s)),x*P,y*P-40,'rank'); vl[y-2:y,x]=True; blok[k,y-2:y,x]=s==0
                else: K.leg(k,PL.setdefault(('t',s),taro(s)),x*P-4,y*P-36,'taro'); vl[y-2,x]=True; blok[k,y-2,x]=s==0; blok[k,y,x]=s>0
                if k==0 and e[0]=='lift': D['liften'].append(dict(zaal=z,luik=e[1],groep=groep(z,e[1]),laag=(x,y),hoog=(x,y-2)))
        for z,p,x,y,s in TW: op=p in licht(z,k)[0]; K.eigenaar[y-2:y+1,x]=groep(z,p)[0]; K.zet(k,PL.setdefault(('w',p,op),dd.touw_(p,op)),x,y,0,0,True,'touw'); K.zet(k,PL.setdefault(('k',p),dd.touwkast(p)),x,y,0,0,True,'touwkast'); blok[k,y,x]=True; k or K.schaduw.append((x,y,1,1))       # touw en kast blijven helder, ook in de schemer
    for z,p,x,y,s in TW: D['touwen'].append(dict(zaal=z,luik=p,groep=groep(z,p),plek=(x,y),kant=s))
    for z,p,x,y,_ in TW:                                          # een touw mag niet in het licht van een andere groep hangen: dan hing zijn cel van twee luiken af
        for w in range(ZALEN[z]['n']):
            a,b=plek(z,w); assert groep(z,w)[0]==groep(z,p)[0] or not any(a<=x<a+6 and b<=v<b+6 for v in (y-2,y-1,y)),('touw in het licht van de andere helft',z,p,w)
    D['start']=[(D['mat'][0],H-3)]+[(D['deuren'][z-1],TY(z,0)+3) for z in (1,2)]
    K.dicht=~(vl[None]&~blok); return K,D,vast,muurdeco,TW
# zaal, vak (c,r), cel in het vak
MENSEN=[('gym_guy',0,(0,0),(3,2),'LEFT',"Welcome! This Gym is a greenhouse, and it is always a little too dark in here.|There are windows in the roof, but the budget only allows for one open at a time. Pull a rope and see what the light does.|Everything grows here. Whether it grows in your way is a different matter."),
        ('poke:SUNFLORA',2,(2,1),(2,3),'FACE_UP',"Sunflora: Flora...|It is staring at the closed windows. It has all day."),('poke:BELLOSSOM',1,(2,0),(3,1),'LOOK_AROUND',"Bellossom: Bello!|It dances whenever a window opens. It does not care which one.")]
# trainers: de families van de moestuinen. (KL-sleutel, naam, team, zaal, vak, cel, kijkrichting, intro, verlies, na het gevecht). Zicht is 1: ze staan boven aan een rank of blad, één cel van
# waar je uitkomt, en lopen dus nooit weg. Vast in de puzzel: controle() telt ze als dichte cel.
TRAINERS=[('exf','Wilhelmina','SCOVILLAIN 59,VILEPLUME 59',0,(0,1),(3,2),'DOWN',"Mind the peppers. The yellow ones are small, so people think they are friendly.","Hm. You have a strong stomach.","My family has had this garden for four generations. Nobody has ever asked for seconds of the yellow ones.|The same light that grows the ladder grows the hedge. So think before you climb."),
          ('par','Soeki','VICTREEBEL 59,TANGROWTH 60',1,(2,1),(0,2),'DOWN',"The parasol? I sit under a roof full of windows. One of them is always open above me.","Somebody pulled the rug. Or the rope.","My beans climb faster than my grandchildren.|A leaf that took you up will also take you down. Sometimes down is the way."),
          ('fis','Maikel','LUDICOLO 60,ROWMATE 60',1,(0,2),(3,2),'DOWN',"I have been fishing here since this morning. Turns out it is an irrigation canal.","That is the biggest thing I caught all day. A loss.","I am not moving. If I leave now, the fish win.|The next garden has a roof on two rails. Left side and right side each keep a window open."),
          ('gen','Radjesh','ROSERADE 60,SUNOVA 61',2,(1,1),(0,2),'DOWN',"My marigolds are at every wedding in this city. I am at most of them too.","They will hear about this at the next wedding.","The bridge at the very bottom gets its light from the far side. Its other rope is not down there, I can tell you that much."),
          ('coo','Tjon','GUARANGLE 60,BRELOOM 60,PITAREX 61',2,(2,2),(0,2),'DOWN',"You came up twice. I counted. Everybody comes up twice.","And I only go down once.","The first time you come for the rope. The second time you come for the door.")]
BORDEN=[(0,(1,0),(3,3),"Garden of Wilhelmina's family.|Peppers, cabbage and opinions."),(1,(2,0),(1,3),"Garden of Soeki's family.|Beans. Please do not count them."),(2,(0,0),(0,3),"Garden of Radjesh's family.|The roof has two rails, left and right. Each side always has one window open.")]
BELLEN=[(0,(0,0),(2,3)),(0,(2,1),(3,0)),(1,(2,0),(3,3)),(1,(0,2),(0,0)),(2,(0,0),(3,3)),(2,(2,2),(3,0))]
WORTELS=[(1,TY(0,0)+2),(14,5)]
def cel(z,v,p): return X0(v[0])+p[0],TY(z,v[1])+p[1]
def mensen_(): return [cel(*m[1:4]) for m in MENSEN]+[cel(*t[3:6]) for t in TRAINERS]
def bezet_cellen():
    """mensen, borden, bellen en wortels: dichte cellen die er al vóór de versiering staan"""
    return dict.fromkeys(mensen_(),'mens')|{cel(*b[:3]):'bord' for b in BORDEN}|{cel(*b):'bel' for b in BELLEN}
def controle(K,D,extra=()):
    """loopt alle standen na op de echte cellen: uit elke bereikbare stand zijn het podium én de uitgang haalbaar, en je staat nooit in een dichte cel"""
    mens=set(mensen_()); T=[(*t['groep'],tuple(t['plek']),t['kant']) for t in D['touwen']]; bel={tuple(b['plek']):b['zaal'] for b in D['bellen']}
    trek={}                                                       # (staanplaats) -> [(zaal,luik,hendelcel)]
    for z,p,(x,y),s in T:
        trek.setdefault((x,y+1),[]).append((z,p,(x,y)))
        if s: trek.setdefault((x-s,y),[]).append((z,p,(x,y))); trek.setdefault((x-s,y-2),[]).append((z,p,(x,y-2)))
    lift={(*l['groep'],tuple(l['laag'])):tuple(l['hoog']) for l in D['liften']}
    def dicht(x,y,w):
        z=int(K.eigenaar[y,x]); return (x,y) in mens or (x,y) in extra or K.dicht[w[z] if z>=0 else 0][y,x]
    s0=(tuple(D['mat']),(0,)*len(GROEPEN)); dist={s0:0}; vor={}; rug={}; Q=deque([s0]); eind=[]; hoe={}
    while Q:
        s=Q.popleft(); (x,y),w=s; N=[]
        if (x,y)==tuple(D['leader']): eind.append(s)
        for dx,dy in ((0,-1),(0,1),(1,0),(-1,0)):
            a,b=x+dx,y+dy
            if not(0<=a<K.W and 0<=b<K.H): continue
            if (a,b) in bel: z=bel[a,b]; N.append((tuple(D['start'][z]),tuple(0 if GROEPEN[i][0]==z else v for i,v in enumerate(w))))
            if not dicht(a,b,w): N.append(((a,b),w))
        for z,p,h in trek.get((x,y),()):
            if w[z]==p: continue
            n=tuple(p if i==z else v for i,v in enumerate(w)); q=(x,y)
            for (zz,l,laag),hoog in lift.items():
                if zz==z and l==w[z] and q==hoog: q=laag
                elif zz==z and l==p and q==laag: q=hoog
            assert not dicht(*q,n),('speler in een dichte cel',q,n); N.append((q,n)); hoe[s,(q,n)]=h
        for t in N:
            rug.setdefault(t,[]).append(s)
            if t not in dist: dist[t]=dist[s]+1; vor[t]=s; Q.append(t)
        t=(tuple(D['mat']),w)                                     # verloren gevecht of Fly: terug bij de mat, luiken blijven staan. Telt mee als stand, niet als uitweg
        if t not in dist: dist[t]=dist[s]+1; vor[t]=s; Q.append(t)
    assert eind,'niet oplosbaar'
    for doel in (eind,[s for s in dist if s[0]==tuple(D['mat'])]):
        ok=set(doel); l=list(doel)
        for s in l:
            for t in rug.get(s,()):
                if t not in ok: ok.add(t); l.append(t)
        assert len(ok)==len(dist),('vastlopen kan',len(dist)-len(ok),[s for s in dist if s not in ok][:6])
    e=min(eind,key=dist.get); pad=[e]
    while pad[-1] in vor: pad.append(vor[pad[-1]])
    for v,naam in [(b['plek'],'bel') for b in D['bellen']]+[(b[:2],'bord') for b in D.get('borden',())]+[(w_,'wortel') for w_ in D.get('wortels',())]: assert any((v[0]+a,v[1]+b,) in {q[0] for q in dist} for a,b in ((0,1),(1,0),(-1,0),(0,-1))),('niemand kan bij',naam,v)
    pad=pad[::-1]; hen=[hoe.get((a,b)) if a[1]!=b[1] else None for a,b in zip(pad,pad[1:])]; print('standen',len(dist),'vast 0, stappen',dist[e],'keer trekken',[sum(1 for a,b in zip(pad,pad[1:]) for i,(zz,_) in enumerate(GROEPEN) if zz==z and a[1][i]!=b[1][i]) for z in range(3)])
    return pad,hen,{s[0] for s in dist}
_GW={}
def gw(st): return _GW.setdefault(st,dd.gewas(st))
# ---- inrichting: zaal 1 en 2 elk één werkhoek op een plek zonder puzzel, zaal 3 niets; verder leeg
WERK=[(0,(1,TY(0,1)),[(lambda:dd.pottafel(PT,True),0,0,8,0,2)]),(1,(3,TY(1,2)),[(dd.zaadkast,0,0,8,0,2)])]
RAMEN=[(7,),(13,),(),(3,12)]
def aankleden(K,D,vast,muurdeco,TW):
    """mensen, bellen, borden, bakken en de werkhoeken; wat een doorgang kan blokkeren, wordt hier en door controle() geweigerd"""
    bz=bezet_cellen(); O=[]                                         # O: vaste voorwerpen (o,x,y,dx,dy[,altijd licht])
    BEL,BORD=dd.bel(),dd.bordje_()
    for z,v,p in BELLEN: D['bellen'].append(dict(zaal=z,plek=cel(z,v,p))); O.append(('bel',BEL,*cel(z,v,p),0,0,True))
    D['borden']=[(*cel(*b[:3]),b[3]) for b in BORDEN]; O+=[('bord',BORD,*cel(*b[:3]),0,0,True) for b in BORDEN]
    D['mensen']=[(m[0],*cel(m[1],m[2],m[3]),m[4],m[5]) for m in MENSEN]; D['trainers']=[dict(kl=t[0],naam=t[1],team=t[2],plek=cel(*t[3:6]),kijkt=t[6],intro=t[7],verlies=t[8],na=t[9]) for t in TRAINERS]; D['wortels']=WORTELS
    DR={'LEFT':(-1,0),'RIGHT':(1,0),'UP':(0,-1),'DOWN':(0,1)}
    for t in D['trainers']: x,y=t['plek']; dx,dy=DR[t['kijkt']]; assert (x,y) not in {(a+i,b+j) for z,w,a,b in D['merken'] for i in (0,5) for j in (0,5)},('trainer op een teken',t['naam']); assert not K.dicht[:,y+dy,x+dx].all(),('trainer kijkt tegen iets aan',t['naam'])
    for (x,y),o in zip(WORTELS,(dd.stronk(),wortel())): O.append(('wortel',o,x,y,0 if o.w<20 else -8,0)); bz[x,y]='wortel'
    for (x,y),s in bz.items():
        if s!='mens': assert not K.dicht[:,y,x].all(),(s,x,y); K.dicht[:,y,x]=True
    O+=vast; merk_={(x,y) for z,w,a,b in D['merken'] for x,y in ((a,b),(a+5,b),(a,b+5),(a+5,b+5))}
    def dichtmaken(x,y): assert not K.dicht[:,y,x].any() and (x,y) not in merk_ and (x,y) not in bz,('cel is al bezet',x,y); K.dicht[:,y,x]=True
    # zaal van de leader: boom, zuilen, twee bakken en twee grote planten, gespiegeld rond het podium
    cx=D['leader'][0]; O.append(('boom',boom(),cx,5,0,-8)); K.dicht[:,3:6,cx-3:cx+4]=True; K.dicht[:,3:5,cx-5:cx+6]=True
    for x in (cx-3,cx+3): O.append(('zuil',gd.zuil(GR),x,7,0,0)); dichtmaken(x,7); K.schaduw.append((x,7,1,1))          # naast het podium, niet erop
    for x,st in ((3,'kool'),(12,'bloem')):
        for y in (9,10):
            for u in (0,1): O.append(('plant',gw(st),x+u,y,0,-8)); dichtmaken(x+u,y)
    for x,dx in ((1,5),(16,-5)): O.append(('kamerplant',dd.plant('palm',PT),x,3,dx,0)); dichtmaken(x,3)
    for z,(x,y),dingen in WERK:
        for o,a,b,dx,dy,cellen in dingen: O.append(('werkhoek',o(),x+a,y+b,dx,dy)); [dichtmaken(x+a+i,y+b) for i in range(cellen)]; K.schaduw.append((x+a,y+b,cellen,1))
    # aan de muren: één raam per zaal op een vrij stuk, twee in de zaal van de leader; op de keermuren niets
    for z in range(4):
        y=OY[z]+1; 
        for x in RAMEN[z]: O.append(('raam',raam(),x,y+1,8,-8))
        if z<3: O.append(('deurbalk',dd.deurbalk(),D['deuren'][z],OY[z],0,0,True))
    for naam,o,x,y,dx,dy,*a in O:                                      # a: altijd in het licht (de bel moet je ook in de schemer meteen zien)
        for k in range(STANDEN): K.zet(k,o,x,y,dx,dy,*(a or [None]),naam)
    for x,y in mensen_():                                         # de sprites van de mensen tellen mee
        [K.meld(k,'mens',x*P+1,y*P-5,np.ones((21,14),bool)) for k in range(STANDEN)]
    fout=K.overlap(); assert not fout,('voorwerpen over elkaar',list(fout))
def afmaken(K):
    """slagschaduw rechts van alles wat staat en langs de linkerwand, daarna de schaduw van de roeden in elke lichtplek"""
    m=np.zeros((H*P,W*P),bool); m[3*P:(H-2)*P,P:P+3]=True
    for x,y,b,h in K.schaduw: X,Y=(x+b)*P,y*P; m[Y+5:Y+h*P-1,X:X+3]=True; m[Y+5+3:Y+h*P-3,X+3]=False
    for X,Y in schaduw_podium: m[Y+4:Y+43,X+3:X+83]=True
    for k in range(STANDEN):
        a=K.g[k].a; o=a[...,:3].copy()
        for i in (0,1,2): a[m&(o==np.array(VL[i],np.uint8)).all(-1),:3]=VL[min(3,i+1)]
    for k in range(STANDEN):
        for z in range(3):
            for w in licht(z,k)[0]:
                x,y=plek(z,w); X,Y=x*P,y*P; a=K.g[k].a; st=np.zeros(a.shape[:2],bool); st[Y:Y+96,X:X+96]=True; st&=(K.xx+K.yy)%32<11      # schuine stralen: één tint lichter
                for i in (1,2): a[st&(a[...,:3]==np.array(VL[i],np.uint8)).all(-1),:3]=VL[i-1]
                K.g[k].shade(X,Y+46,X+95,Y+49,[VL,MUUR]); K.g[k].shade(X+46,Y,X+49,Y+95,[VL,MUUR])
def beeld(K,uit,k=0,s=1): Image.fromarray(K.beeld.reshape(STANDEN,H*P,W*P,3)[k]).resize((W*P*s,H*P*s),0).save(uit)
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D,vast,md,TW=teken(); aankleden(K,D,vast,md,TW); afmaken(K); pad,hen,ok=controle(K,D)
    if len(sys.argv)>2:                                           # snel: alleen tekenen, met schemer maar zonder omzetten naar tegels
        K.snel=True; K.bouw(U); G,B=K.getekend; v=np.where(B[...,3:]>0,B[...,:3],G[...,:3]).reshape(STANDEN,H*P,W*P,3); [Image.fromarray(v[k]).save(f'{sys.argv[1]}/snel{k}.png') for k in range(STANDEN)]; sys.exit()
    K.bouw(U)
    K.klaar(U,**{k:v for k,v in D.items() if k!='merken'},pad=pad,hendel=hen,luiken=[[plek(z,w) for w in range(q['n'])] for z,q in enumerate(ZALEN)],zalen=[OY[z] for z in range(4)],groepen=GROEPEN)
    beeld(K,UIT+'zaal.png',0,2)
    v=K.beeld.reshape(STANDEN,H*P,W*P,3); y0=HL*P; o=Image.new('RGB',(W*P*4+24,H*P-y0)); [o.paste(Image.fromarray(v[k,y0:]),(k*(W*P+8),0)) for k in range(4)]; o.save(UIT+'standen.png')      # per luik (zaal 1 heeft er twee, zaal 2 drie)
    if len(sys.argv)>1: [beeld(K,f'{sys.argv[1]}/stand{k}.png',k) for k in range(STANDEN)]
