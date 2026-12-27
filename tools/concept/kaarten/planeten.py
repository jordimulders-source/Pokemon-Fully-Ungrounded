"""Gym 8 (Cosmic, Astrazonas): De Planeten. python3 -B tools/concept/kaarten/planeten.py   -> docs/concept/kaarten/gyms/zalen/planeten/
De ruimte staat stil tot jij een stap zet: dan schuift elke planeet één plek op langs zijn baan (tik). Lopen op je eigen planeet is dus de klok vooruitzetten.
Regels (dezelfde in src/gym_planeten.c): ligt er precies twee cellen verderop (recht) een planeet of het plateau, dan spring je met A; springen kost geen tik.
Vaart je planeet door puin, dan zweef je terug naar het plateau van die zaal. Vanaf de binnenste baan spring je recht het zwarte gat in: de uitgang.
controle() bewijst op alle standen (klok + plek) dat elke zaal op te lossen is en dat je nooit vast zit. Zalen zoeken: planeten_zoek.cpp. Decor: planeten_decor.py. In de ROM: tools/grounded/maptools/gymzaal_planeten.py."""
import sys,os,json
from collections import deque,Counter
from gymzaal import *
from planeten_decor import *
import planeten_meubels as pm
UIT=REPO+'docs/concept/kaarten/gyms/zalen/planeten/'
def baan(r,s):
    """gesloten baan rond (0,0), met de klok mee vanaf rechts: rechte stukken en schuine hoeken, elke stap naar een buurcel"""
    k=[(r,y) for y in range(-s,s)]+[(r-i,s+i) for i in range(r-s)]; u=[]
    for q in range(4):
        for p in k:
            for _ in range(q): p=(-p[1],p[0])
            u.append(p)
    return u
BANEN=[baan(3,1),baan(5,1),baan(7,3)]; KLOK=math.lcm(*map(len,BANEN)); BREED=(1,1,3)
W,H,CX=31,100,15
# per zaal: midden van het gat, buitenste baan, richting per baan, planeten (baan, beginplek, gezicht, bewoner), puin (baan, plek)
ZALEN=[dict(y=77,buiten=1,dir=(1,-1,1),p=[(0,7,'zand'),(1,17,'aarde')],puin=[],hop=2),
       dict(y=53,buiten=2,dir=(-1,1,1),p=[(0,12,'lava'),(1,10,'gas'),(1,2,'snoep'),(2,4,'ijs'),(2,24,'aarde')],puin=[(2,35),(2,6)],hop=3),
       dict(y=27,buiten=2,dir=(1,-1,-1),p=[(0,1,'lava'),(0,9,'goud'),(1,5,'gas'),(1,23,'jungle'),(1,9,'snoep'),(2,34,'ijs'),(2,30,'stad','m'),(2,21,'aarde')],puin=[(0,1),(0,7),(1,3),(0,5),(0,13)],hop=5)]
for q in ZALEN: q['py']=q['y']+(7 if q['buiten']==1 else 9)       # voorste rij van het plateau
LD=dict(y0=8,y1=14); HAL=dict(wand=90,y0=92,y1=95)
PL_B=5                                                            # plateau: CX-5 .. CX+5, vijf rijen: voorrand, vloer, vloer, meubels, looppad ervoor
def plek(q,i,t): b,f=q['p'][i][:2]; n=len(BANEN[b]); return (f+q['dir'][b]*t)%n
# ---- tekenen
def teken():
    K=Zaal(W,H,1,'planeten'); g,b=K.g[0],K.b[0]; vl=np.zeros((H,W),bool); r=random.Random(12); D={}
    for z,q in enumerate(ZALEN): vl[q['py']:q['py']+5,CX-PL_B:CX+PL_B+1]=True
    vl[LD['y0']:LD['y1']+1,CX-7:CX+8]=True; hal=np.zeros((H,W),bool); hal[HAL['y0']:HAL['y1']+1,CX-5:CX+6]=True; hal[HAL['wand']-1:HAL['y0'],CX]=True; mat=(CX,HAL['y1']+1); hal[mat[1],mat[0]]=True; vl|=hal
    gebouw=np.zeros((H,W),bool); gebouw[HAL['wand']-1:HAL['y1']+2,CX-6:CX+7]=True; wand=np.zeros((H,W),bool); wand[HAL['wand']:HAL['y0'],CX-5:CX+6]=True; wand&=~vl
    # ruimte: nevels op een raster van celhoeken; rond het gat, de banen en de grote planeet blijft het donker
    leeg=~vl&~gebouw; ho=np.zeros((2,H+1,W+1),int); f=[np.random.RandomState(s).rand(H//4+3,W//4+3) for s in (3,9)]
    def ruw(k,x,y): x/=4; y/=4; i,j=int(x),int(y); a,c=x-i,y-j; q=f[k]; return (q[j,i]*(1-a)+q[j,i+1]*a)*(1-c)+(q[j+1,i]*(1-a)+q[j+1,i+1]*a)*c
    for y in range(H+1):
        for x in range(W+1):
            stil=any(abs(x-CX-.5)<5.6 and abs(y-q['y']-.75)<4 for q in ZALEN) or abs(x-CX-.5)<6.5 and y<LD['y0']+1
            for k in (0,1): ho[k,y,x]=ruw(k,x,y)>(.60,.66)[k] and not stil
    def ruim(m):
        """alleen wolken van minstens 2x3 hoeken: geen dunne armen en kruisjes"""
        o=np.zeros_like(m)
        for h,w in ((2,3),(3,2)):
            for y in range(H+2-h):
                for x in range(W+2-w):
                    if m[y:y+h,x:x+w].all(): o[y:y+h,x:x+w]=1
        return o
    ho=np.stack([ruim(m) for m in ho]); ruim2=lambda m:np.max([np.roll(np.roll(e_,j,0),i,1) for j in range(4) for i in range(4) for e_ in [np.array([[m[y:y+4,x:x+4].all() and y+4<=H+1 and x+4<=W+1 for x in range(W+1)] for y in range(H+1)]).astype(int)]],0); dik=lambda m,n=1:np.max([np.roll(np.roll(m,dy,0),dx,1) for dy in range(-n,n+1) for dx in range(-n,n+1)],0); ho[1]=ruim2(ruim(ho[1]&(1-dik(ho[0]))))                  # twee nevels raken elkaar nooit in één cel
    def rond(m):
        """rechte hoeken van een wolk eraf: dan zie je het celraster niet"""
        p=np.pad(m,1,mode='edge'); return m&~(((p[:-2,1:-1]+p[2:,1:-1])<2)&((p[1:-1,:-2]+p[1:-1,2:])<2)&(m>0)).astype(int)
    ho=np.stack([rond(m) for m in ho])
    kern=np.array([[ruw(0,x,y)>.74 for x in range(W+1)] for y in range(H+1)]).astype(int)&(1-dik(1-ho[0]))              # lichte kern, een cel binnen de rand
    kern2=ruim(np.array([[ruw(1,x,y)>.76 for x in range(W+1)] for y in range(H+1)]).astype(int)&(1-dik(1-ho[1]))); K.donker=np.zeros((H,W),bool); STER=[ster(i) for i in range(11)]
    for y in range(H):
        for x in range(W):
            X,Y=x*P,y*P; e=[ho[k,y+j,x+i] for k in (0,1) for j in (0,1) for i in (0,1)]
            g.at(nevel(*(e[4:] if any(e[4:]) else e[:4]),NEVEL2 if any(e[4:]) else NEVEL),X,Y); K.donker[y,x]=not any(e); n_=[kern[y+j,x+i] for j in (0,1) for i in (0,1)]; any(n_) and g.at(nevel(*n_,NEVELK),X,Y); n_=[kern2[y+j,x+i] for j in (0,1) for i in (0,1)]; any(n_) and g.at(nevel(*n_,NEVELK2),X,Y)
    def rust(x,y): return any(abs(x-CX)<5 and abs(y-q['y'])<3 for q in ZALEN) or abs(x-CX)<6 and y<LD['y0']
    veld=[]                                                       # vaste set van sterrencellen, anders kost elke cel een eigen metatile
    for i in range(26):
        o=C(16,16)
        for k in range(4):
            if r.random()<(.45 if i<20 else .15): o.at(STER[r.choice((0,1,2,3,0,1,2,3,4,5,4,6,7,8,9))],k%2*8,k//2*8)
        veld.append(o)
    for y in range(H):
        for x in range(W):
            if leeg[y,x] and not rust(x,y) and (K.donker[y,x] or any(all(m[y+j,x+i]>0 for j in (0,1) for i in (0,1)) for m in (ho[0]-kern,ho[1]-kern2))) and r.random()<.72: g.at(veld[r.randrange(26 if K.donker[y,x] else 5)],x*P,y*P)
    vrij=lambda x,y,w,h: x+w<=W and y+h<=H and all(K.donker[j,i] and leeg[j,i] and not rust(i,j) for j in range(y,y+h) for i in range(x,x+w)); n=0
    for _ in range(4000):                                         # fonkelsterren en een paar melkwegen, met afstand
        soort=n%6==5; x,y=r.randrange(W),r.randrange(H); w=2 if soort else 1
        if n<44 and vrij(x,y,w,1) and not(any(math.hypot(x-CX,y-q['y'])<9 for q in ZALEN)) and all(abs(x-a)+abs(y-c)>5+4*soort for a,c in D.setdefault('_',[])): g.r(x*P,y*P,x*P+w*16-1,y*P+15,RUIMTE[4]); g.at(melkweg() if soort else STER[10],x*P,y*P); D['_'].append((x,y)); n+=1
    del D['_']
    # per zaal: gat, banen, puin
    G_=gat(); PN=puin(); PS=C(PN.w,PN.h); PS.a[:]=PN.a[:,::-1]; K.over=np.zeros((H,W),bool); K.puin=C(W*P,H*P); D['gat']=[]
    for z,q in enumerate(ZALEN):
        mx,my=CX*P+8,q['y']*P+12; g.at(G_,mx-G_.w//2,my-G_.h//2)
        for b_ in range(q['buiten']+1):
            B=BANEN[b_]; n=len(B); R=((GOUD[2],GOUD[1]),(TURK[2],TURK[1]),(ROZE[2],ROZE[1]))[b_]
            for i,(x,y) in enumerate(B):
                X,Y=mx+x*P,my+y*P; v=B[(i+q['dir'][b_])%n]; dx,dy=v[0]-x,v[1]-y
                for t in (5,8,11): b.p(X+dx*t,Y+dy*t,R[0])
                blok=lambda i:(b_,i%n) in q['puin'] or b_==0 and B[i%n][1]==0      # pijl niet onder puin of op de schijf
                if i%4==1 and not blok(i) or i%4==3 and blok(i-2) and not blok(i): pijl(b,X,Y,dx,dy,R[1],None)
                else: b.p(X,Y,WIT); [b.p(X+a,Y+c,R[1]) for a,c in ((1,0),(-1,0),(0,1),(0,-1))]
        for k,(b_,i) in enumerate(q['puin']): x,y=BANEN[b_][i]; K.puin.at((PN,PS)[k%2],mx+x*P-PN.w//2,my+y*P-PN.h//2-1)
    m=(K.puin.a[...,3]>0).reshape(H,P,W,P).any((1,3)); K.over|=m; b.at(K.puin,0,0)
    # vloer van de sterrenwacht
    VT=np.ones((32,32),int); VT[15::16]=2; VT[:,15::16]=2; VT[0::16]=0; VT[:,0::16]=0
    m=np.kron(vl,np.ones((P,P),bool)); K.tex(0,m,VT,VLOER8+[HERA[1]])
    def bies(x0,y0,x1,y1):
        """ingelegde blauwe lijn langs de rand van een vloer, met een hoekje erin"""
        A,B,C_,D_=x0*P+6,y0*P+10,x1*P+9,y1*P+5
        for a_,b_,c_,d_,k in ((A,B,C_,B+1,NACHT[1]),(A,D_-1,C_,D_,NACHT[1]),(A,B,A+1,D_,NACHT[1]),(C_-1,B,C_,D_,NACHT[1])): g.r(a_,b_,c_,d_,k)
        for X,Y in ((A,B),(C_,B),(A,D_),(C_,D_)): g.r(X-2,Y-2,X+2,Y+2,NACHT[1]); g.r(X-1,Y-1,X+1,Y+1,GOUD[1]); g.p(X-1,Y-1,GOUD[0])
    for q in ZALEN: bies(CX-PL_B,q['py'],CX+PL_B,q['py']+4)
    a=g.a; K.dicht[0]=~vl
    def rand(x0,y0,x1,y1,onder=True):
        """vloer als zwevend dek: gouden rand, aan de voorkant een blauwe zijkant met lampjes en rots eronder"""
        X0,Y0,X1,Y1=x0*P,y0*P,x1*P+15,y1*P+15; g.r(X0,Y0,X1,Y0,NACHT[4]); g.r(X0,Y0+1,X1,Y0+2,GOUD[1]); g.r(X0,Y0+3,X1,Y0+3,GOUD[3]); g.r(X0+1,Y0+1,X1-1,Y0+1,GOUD[0])
        for X,s in ((X0,1),(X1,-1)):
            for d,k in ((0,NACHT[4]),(1,GOUD[1]),(2,GOUD[2]),(3,GOUD[3])): g.r(min(X+s*d,X+s*d),Y0+(1 if d else 0),X+s*d,Y1,k)
        for x in range(x0,x1+1):                                   # klinknagels
            g.r(x*P+7,Y0+1,x*P+8,Y0+2,GOUD[0]); 
        if not onder: return
        g.r(X0,Y1-2,X1,Y1-2,GOUD[3]); g.r(X0,Y1-1,X1,Y1,GOUD[1]); g.r(X0,Y1-1,X1,Y1-1,GOUD[0]); g.r(X0,Y1+1,X1,Y1+14,NACHT[4]); g.r(X0+1,Y1+1,X1-1,Y1+13,NACHT[2]); g.r(X0+1,Y1+1,X1-1,Y1+3,NACHT[3]); g.r(X0+1,Y1+11,X1-1,Y1+12,GOUD[2]); g.r(X0+1,Y1+13,X1-1,Y1+13,GOUD[3])
        for x in range(x0,x1+1): X=x*P; g.r(X+5,Y1+5,X+10,Y1+9,NACHT[4]); g.r(X+6,Y1+6,X+9,Y1+8,GLOED[1] if (x-CX)%2==0 else HERA[1]); g.r(X+6,Y1+6,X+7,Y1+6,GLOED[0] if (x-CX)%2==0 else HERA[0]); g.r(X+15,Y1+4,X+15,Y1+10,NACHT[1]); g.r(X,Y1+4,X,Y1+10,NACHT[3])
        n=X1-X0-3; F=[]; x=0; rr=random.Random(8)                  # rots eronder: één brok over de hele breedte, in facetten, in het midden het diepst
        while x<n: b_=rr.randint(7,17); b_=n-x if n-x-b_<7 else b_; F.append((x,b_,rr.randint(-3,3))); x+=b_
        diep=lambda u:5+17*(1-abs(u/n*2-1)**2.2)
        for x in range(n):
            for j in range(26):                                   # facetten lopen naar onderen toe naar het midden
                w=n/2+(x-n/2)*(1+j/34)+(1.5 if j%9>5 else 0)
                if not 0<=w<n: break
                f=max(i for i,q in enumerate(F) if q[0]<=w); x0_,b_,d_=F[f]; v=(w-x0_)/b_; e=F[f+1][2] if f+1<len(F) else 0; h=diep(w)+d_*(1-v)+e*v+(2.2 if .35<v<.75 else 0)
                if j>=h: break
                laag=f%2*4+9; q=4 if j>=h-1 else 3 if j<2 else 1 if v<.34+.12*(f%3) else 2                 # een breuklijn halverwege, per facet op een andere hoogte
                if q<4 and (j>h-5 or v>.86): q=min(3,q+1)
                if q<3 and j==laag and v>.2: q=3
                elif q==2 and j==laag+1 and v<.8: q=1
                g.p(X0+2+x,Y1+15+j,PUIN[q])
    for z,q in enumerate(ZALEN): rand(CX-PL_B,q['py'],CX+PL_B,q['py']+4,z>0)
    rand(CX-7,LD['y0'],CX+7,LD['y1'])
    q=ZALEN[0]; Y=(q['py']+5)*P
    # hal: dak, wand, vloer
    dak=gebouw&~vl&~wand; DT=np.ones((16,16),int); DT[0]=0; DT[7]=2; DT[8]=0; DT[15]=2; DT[1:7,3]=2; DT[9:15,11]=2; dm=np.kron(dak,np.ones((P,P),bool)); K.tex(0,dm,DT,NACHT); vm=np.kron(gebouw,np.ones((P,P),bool))
    e=dm&~(np.roll(dm,1,0)&np.roll(dm,-1,0)&np.roll(dm,1,1)&np.roll(dm,-1,1)); a[e,:3]=NACHT[4]
    y0=HAL['wand']*P
    for x in range((CX-5)*P,(CX+6)*P):
        if CX*P<=x<CX*P+16: continue
        u=x%16
        for j in range(32):
            k=NACHT[4] if j==0 else GOUD[0] if j==1 else GOUD[1] if j==2 else GOUD[3] if j==3 else HERA[2] if j<21 and u not in (0,15) else HERA[3] if j<20 and u==15 else HERA[1] if j<20 else GOUD[1] if j==20 else GOUD[3] if j==21 else HOUT[1] if u%8 not in (7,0) else HOUT[2] if u%8==7 else HOUT[0]
            if j==31: k=HOUT[4]
            if 4<=j<6: k=HERA[3]
            g.p(x,y0+j,k)
    for x in (CX*P-1,CX*P+16): g.r(x,y0-16,x,y0+31,NACHT[4])
    for dy in range(5):                                            # schaduw onder de wand
        for x in range((CX-5)*P,(CX+6)*P):
            if CX*P<=x<CX*P+16: continue
            q_=tuple(int(v) for v in a[y0+32+dy,x,:3])
            if q_ in VLOER8[:3]: g.p(x,y0+32+dy,VLOER8[min(3,VLOER8.index(q_)+1)])
    X,Y=mat[0]*P,mat[1]*P; g.r(X,Y,X+15,Y+15,ROOD[4]); g.r(X+1,Y+1,X+14,Y+14,ROOD[1]); weave(g,X,Y+4,16,ROOD)
    D.update(mat=mat); K.gedrag[mat[1],mat[0]]=MBN['MB_SOUTH_ARROW_WARP']; K.vl=vl; return K,D
def aankleden(K,D):
    def zet(o,x,y,b=1,dx=0,dy=0,achter=False):
        """voorwerp met een voet van b cellen breed vanaf x, achterste vaste rij y"""
        K.ding(0,o,x,y,dx+(b-1)*8,dy); K.dicht[0,y-achter:y+1,x:x+b]=True      # achter: hoog ding, erachter zou de speler verdwijnen
    g=K.g[0]; D['poort']=[]; D['model']=[]; D['kijker']=[]; D['aankomst']=[]
    def meubel(o,x,y,b=1,dx=0,achter=False):
        """meubel met een schaduw op de vloer (rechts en onder), voet b cellen vanaf x"""
        X=x*P+b*8+dx; q=np.flatnonzero((o.a[-8:,:,3]>0).any(0)); x0,x1=X-o.w//2+q[0]+2,X-o.w//2+q[-1]+4
        for Y in range(y*P+4,y*P+18):
            for i in range(x0+(Y>y*P+15),x1+1-(Y>y*P+15)):
                k=tuple(int(v) for v in g.a[Y,i,:3]); VS={tuple(a[:3]):tuple(b[:3]) for a,b in ((VLOER8[0],VLOER8[1]),(VLOER8[1],VLOER8[2]),(VLOER8[2],VLOER8[3]))}; k in VS and g.p(i,Y,VS[k])
        zet(o,x,y,b,dx,0,achter)
    for z,q in enumerate(ZALEN):
        y=q['py']+3; D['aankomst'].append((CX,q['py']+2)); xk=CX-2 if z else CX-4; xm=CX+3
        meubel(pm.kijker3(),xk,y,2,4,True); D['kijker'].append((xk,y)); meubel(pm.orrery3(),xm,y,2,0,True); D['model'].append((xm,y))
        if z: meubel(pm.ring3(),CX-5,y,2,9,True); D['poort'].append((CX-5,y))
    # leader
    y0=LD['y0']; R_=reus(); g.at(R_,CX*P+8-R_.w//2,y0*P-R_.h-2); X,Y=(CX-2)*P,(y0+1)*P
    for q in range(4,int((LD['y1']-y0-2)*P)): pass
    Yl=(y0+3)*P; g.r(CX*P-4,Yl,CX*P+19,(LD['y1']+1)*P-3,ROOD[4]); g.r(CX*P-3,Yl,CX*P+18,(LD['y1']+1)*P-3,NACHT[1]); g.r(CX*P-1,Yl,CX*P+16,(LD['y1']+1)*P-3,NACHT[2])
    for q in range(Yl,(LD['y1']+1)*P-10,16):
        for d in range(4): g.r(CX*P+7-d,q+d,CX*P+8+d,q+d,GOUD[1]); g.r(CX*P+4+d,q+d+4,CX*P+11-d,q+d+4,GOUD[2])
    g.r(X-4,Y,X+83,Y+39,STEEN[4]); g.r(X-3,Y+1,X+82,Y+32,STEEN[1]); g.r(X-3,Y+1,X+82,Y+2,STEEN[0]); g.r(X-3,Y+33,X+82,Y+38,STEEN[2]); g.r(X-3,Y+33,X+82,Y+33,STEEN[0]); g.r(X+2,Y+5,X+77,Y+29,ROOD[4]); g.r(X+3,Y+6,X+76,Y+28,NACHT[2]); weave(g,X+4,Y+7,72,ROOD); weave(g,X+4,Y+24,72,ROOD); gymschild(g,X+40,Y+17,NACHT,t_ster,10)
    for x in (CX-4,CX+4): zet(zuil8(),x,y0+1,1,0,-3)
    meubel(pm.orrery3(),CX-5,y0+4,2,0,True); meubel(pm.ring3(),CX+4,y0+4,2,2,True); D['poort'].append((CX+4,y0+4))      # links en rechts van het podium
    D['leader']=(CX,y0+2); D['aankomst'].append((CX,LD['y1']-1))
    # hal
    y=HAL['y0']; meubel(pm.ring3(),CX+3,y,2,0,True); D['poort_hal']=(CX+3,y); meubel(pm.kast3(2),CX-5,y,2,0); meubel(pm.tafel3(),CX-5,HAL['y1'],2,1); meubel(pm.stoel(HOUT,NACHT),CX-3,HAL['y1'],1,1); meubel(pm.plant3(),CX+5,HAL['y1'],1,-6)
    for x in (CX-1,CX+1): zet(zuil8(),x,y,1,0,0)
def overlap(K):
    """geen twee voorwerpen over elkaar (Jordi, 27 dec), op de getekende pixels; de schaduw telt niet mee"""
    vol=np.zeros((H*P,W*P),int); fout=[]
    for i,(v,x,y,o) in enumerate(K.ob[0],1):
        m=o.a[...,3]>0; q=vol[y:y+o.h,x:x+o.w]; [fout.append((i,int(j),int(((q==j)&m).sum()),x//P,y//P)) for j in np.unique(q[m]) if j]; q[m]=i
    assert not fout,('voorwerpen over elkaar',fout)
def eenpalet(K):
    """kleuren die bijna gelijk zijn echt gelijk maken: dan past alles in 13 paletten zonder dat er iets verkleurt"""
    M={HERA[0]:NACHT[0],HERA[2]:NACHT[1],HERA[3]:NACHT[2],HERA[4]:NACHT[4],GLOED[0]:GOUD[0],GLOED[1]:GOUD[1],GOUD[4]:NACHT[4],GOUD[3]:HOUT[2],HOUT[4]:NACHT[4],HOUT[3]:HOUT[2],ROOD[4]:NACHT[4],STEEN[4]:NACHT[4],PUIN[4]:NACHT[4],KALK[0]:VLOER8[0],KALK[1]:VLOER8[0],KALK[2]:VLOER8[1],KALK[3]:VLOER8[3],KALK[4]:NACHT[4],STEEN[0]:VLOER8[1],STEEN[1]:VLOER8[2],RUIMTE[0]:VLOER8[0],WIT:VLOER8[0],PAARS[4]:NACHT[4],PAARS[0]:PAARS[0],BLAD[4]:NACHT[4],VLOER8[4]:NACHT[2],RUIMTE[3]:NACHT[3],RUIMTE[2]:NACHT[3]}
    import binnen as bn
    for A,B in ((bn.ZWARTM,NACHT),(bn.DONKERH,HOUT),(bn.TEJA,PUIN),(bn.OKER,GOUD),(bn.BLW,HERA),(bn.ROZE,MAGR),(bn.KLEI,PUIN)):          # dezelfde reeksen als de rest van de zaal
        for k,q in zip(A,B): M.setdefault(k,M.get(q,q))
    M={tuple(int(v)&0xF8 for v in k[:3]):tuple(int(v)&0xF8 for v in q[:3]) for k,q in M.items()}
    for k in SCHIJF+SCHIJF2+LICHT: M.pop(tuple(int(v)&0xF8 for v in k[:3]),None)      # de schijf van het gat houdt zijn eigen kleuren
    for c in (K.g[0],K.b[0]):
        a=c.a; a[...,:3]&=0xF8; o=a.copy()
        for k,q in M.items(): m=(o[...,:3]==np.array(k,np.uint8)).all(-1)&(o[...,3]>0); m[:LD['y0']*P+4]=False; a[m,:3]=q
def paletten(K,G,B):
    """de schijf van het zwarte gat krijgt een eigen palet (die kleuren draaien in de game), de rest wordt verdeeld door gymzaal.py"""
    vast=SCHIJF+SCHIJF2+LICHT+[(0,0,0),RUIMTE[4]]; vast=np.array([[int(v)&0xF8 for v in c[:3]] for c in vast],np.uint8); G[...,:3]&=0xF8; B[...,:3]&=0xF8; T=G.reshape(H*2,8,W*2,8,4).transpose(0,2,1,3,4)
    m=(T[:,:,:,:,None,:3]==vast[[*range(12),13]]).all(-1).any((2,3,4)); n=np.zeros((H*2,W*2),bool)
    for q in ZALEN: n[(q['y']-3)*2:(q['y']+4)*2,(CX-4)*2:(CX+5)*2]=True
    m=np.kron(m&n,np.ones((8,8),bool)); G[m&~(G[:,:,None,:3]==vast).all(-1).any(-1)]=(*vast[14],255); K.schijf=m&(B[...,3]==0)     # een ster achter de schijf valt weg
    K.getekend=(G.copy(),B.copy()); g,b=G.copy(),B.copy(); g[m]=(0,0,0,255); kleuren_delen(g,b,'planeten',n=gba.MAXP-1)
    if 'planeten' not in gba.KLAARPAL: gba.KLAARPAL['planeten']=palet_zoeken(g,b,gba.MAXP-1,1000)
    g[m]=G[m]; gba.KLAARPAL['planeten']=[*gba.KLAARPAL['planeten'],vast]; return g,b
def bouw(K,uit,log=print):
    for v,x,y,o in sorted(K.ob[0],key=lambda t:t[0]): K.b[0].at(o,x,y)
    eenpalet(K); gba.LEEFKLEUR.clear(); gba.LEEFKLEUR.update(tuple(c)[:3] for c in SCHIJF+SCHIJF2); G0,B0=K.g[0].a,K.b[0].a; G,B=paletten(K,G0,B0); d=K.dicht[0]; gba.PROEF=400
    over=(B[...,3]>0).reshape(H,P,W,P).any((1,3))&(~d|K.over); r=gba.compileer(G,B,uit,'planeten',over,log,K.gedrag); K.beeld,_=gba.render(uit); mp=np.fromfile(uit+'/map.bin','<u2').reshape(H,W)
    (mp|d.astype('<u2')<<10|3<<12).astype('<u2').tofile(uit+'/zaal.bin'); K.uit=dict(W=W,H=H,rand=int(mp[2,1]),wissels={})
    echt=np.where(B0[...,3:]>0,B0,G0)[...,:3]&0xF8; v=np.abs(echt.astype(int)-(K.beeld&0xF8)).max(-1); K.verschil=v; print('pixels anders dan getekend',int((v>0).sum()),'waarvan duidelijk',int((v>24).sum())); K.echt=echt; return r
def schijf(uit,K):
    """waar de twaalf kleuren van de schijf in de paletten staan: (palet, kleur). Niets anders op de kaart mag ze gebruiken, want ze draaien mee."""
    PA=[[tuple(int(v)&0xF8 for v in c.split(',')) for c in l.split()] for l in open(uit+'/paletten.pal')]; K_=[tuple(c)[:3] for c in SCHIJF+SCHIJF2]; p=[i for i,q in enumerate(PA) if all(k in q for k in K_)]; assert len(p)==1,p
    m=(K.beeld[:,:,None]==np.array(K_,np.uint8)).all(-1).any(-1); yy,xx=np.nonzero(m); ok=np.zeros(len(yy),bool)
    for q in ZALEN: ok|=(abs(yy-q['y']*P-12)<=40)&(abs(xx-CX*P-8)<=64)
    t=np.array(Image.open(uit+'/tiles.png')).reshape(64,8,16,8).transpose(0,2,1,3).reshape(-1,8,8); mt=np.fromfile(uit+'/metatiles.bin','<u2').reshape(-1,8); mp=np.fromfile(uit+'/map.bin','<u2').reshape(H,W); ix={PA[p[0]].index(k) for k in K_}; fout=0
    for y in range(H):
        for x in range(W):
            if any(abs(y-q['y'])<=3 and abs(x-CX)<=4 for q in ZALEN): continue
            for e in mt[mp[y,x]]: fout+=e>>12==p[0] and bool(ix&set(np.unique(t[e&1023]).tolist()))
    assert not fout,('schijfkleuren elders gebruikt',fout); v=K.verschil[K.schijf].max(); print('zwart gat: grootste kleurverschil',v); assert v==0; return [(p[0],PA[p[0]].index(k)) for k in K_]
def met_planeten(K):
    """de zaal met de planeten zoals ze klaarstaan als je binnenkomt"""
    import planeten_bollen as pb
    b=K.beeld.copy()
    for q in ZALEN:
        for i,p in enumerate(q['p']):
            o=pb.beeld(p[2]); X,Y=(CX+BANEN[p[0]][p[1]][0])*P-8,(q['y']+BANEN[p[0]][p[1]][1])*P-4
            for v,x in ((o,X),(pb.ringbeeld(),X-16)) if p[2]=='gas' else ((o,X),):
                m=(v.a[...,3]>0)&~(K.puin.a[Y:Y+32,x:x+v.w,3]>0); b[Y:Y+32,x:x+v.w][m]=v.a[m][:,:3]
    return b
# ---- bewijs op alle standen
def sprongen(q,t,s,puin):
    """s: planeetnummer of 'P' (plateau, op elke x van de voorste rij). Geeft [(doel)] of 'GAT'"""
    b=q['buiten']; r=(3,5,7)[b]; pos=lambda i:BANEN[q['p'][i][0]][plek(q,i,t)]; ok=lambda j:len(q['p'][j])<4 and (q['p'][j][0],plek(q,j,t)) not in puin      # niemand landt in het puin
    aan=lambda x,y:y==r and abs(x)<=PL_B
    if s=='P': return [j for j in range(len(q['p'])) if ok(j) and aan(*pos(j))]
    x,y=pos(s); u=[j for j in range(len(q['p'])) if j!=s and ok(j) and sorted((abs(pos(j)[0]-x),abs(pos(j)[1]-y)))==[0,2]]
    if aan(x,y): u.append('P')
    if q['p'][s][0]==0 and 0 in (x,y): u.append('GAT')
    return u
def controle(D):
    D['oplossing']=[]
    for z,q in enumerate(ZALEN):
        puin=set(q['puin']); n=len(q['p']); tik=lambda t,s:((t+1)%KLOK,'P' if s!='P' and (q['p'][s][0],plek(q,s,(t+1)%KLOK)) in puin else s); vol=lambda t,s:[(t,j) for j in sprongen(q,t,s,puin)]
        # planeten raken elkaar nooit en varen nooit over het plateau
        for t in range(KLOK):
            ps=[BANEN[q['p'][i][0]][plek(q,i,t)] for i in range(n)]
            assert all((ps[i][0]-ps[j][0])**2+(ps[i][1]-ps[j][1])**2>=4 for i in range(n) for j in range(i)),('botsing',z,t); assert all(y<=(3,5,7)[q['buiten']] for _,y in ps)
        # vanaf het plateau, elke klokstand; elke bereikbare stand moet zowel het gat als het plateau kunnen halen
        st={(t,'P') for t in range(KLOK)}; qu=deque(st); terug={}
        while qu:
            s=qu.popleft()
            for m in [tik(*s)]+vol(*s):
                terug.setdefault(m,set()).add(s)
                if m[1]!='GAT' and m not in st: st.add(m); qu.append(m)
        def kan(doel):
            o=set(doel); k=deque(o)
            while k:
                for v in terug.get(k.popleft(),()):
                    if v not in o: o.add(v); k.append(v)
            return o
        uit=kan([(t,'GAT') for t in range(KLOK)]); pl=kan([(t,'P') for t in range(KLOK)]); assert st<=uit,('vast',z,len(st-uit)); assert st<=pl|uit
        # kortste oplossing: eerst zo min mogelijk sprongen, dan zo min mogelijk stappen, vanaf klok 0
        import heapq
        d={(0,'P'):(0,0)}; vo={}; h=[((0,0),0,(0,'P'))]; c=0; eind=None
        while h:
            w,_,s=heapq.heappop(h)
            if s[1]=='GAT': eind=s; break
            if w>d[s]: continue
            for m,k in [(tik(*s),(0,1))]+[(m,(1,0)) for m in vol(*s)]:
                nw=(w[0]+k[0],w[1]+k[1])
                if nw<d.get(m,(99,0)): d[m]=nw; vo[m]=s; c+=1; heapq.heappush(h,(nw,c,m))
        weg=[eind]
        while weg[-1] in vo: weg.append(vo[weg[-1]])
        weg=weg[::-1]; D['oplossing'].append(weg); w=d[eind]; opstap=[(t,j) for t in range(KLOK) for j in sprongen(q,t,'P',puin)]; plan=0
        for s in opstap:                                          # van hoeveel opstapmomenten kom je er zonder terug te zweven?
            gez={s}; k=[s]
            for a_ in k:
                if a_[1]=='GAT': plan+=1; break
                for m in [tik(*a_)]+vol(*a_):
                    if m[1]!='P' and m not in gez: gez.add(m); k.append(m)
        print(f'zaal {z+1}: {len(st)} standen, allemaal met uitweg; minst {w[0]-1} planeten/overstappen + het gat, {w[1]} stappen; goede opstapmomenten {plan} van {len(opstap)}'); assert w[0]-1==q['hop'],w
def echt(K,D,hoogst=(20,40,45)):
    """hetzelfde bewijs op de echte cellen: de speler loopt stap voor stap over het plateau (meubels en mensen staan in de weg), moet recht voor de planeet staan en elke stap telt."""
    import heapq
    d,NP=K.dicht[0],{(m[1],m[2]) for m in MENSEN}
    for z,q in enumerate(ZALEN):
        puin=set(q['puin']); n=len(q['p']); pos=lambda i,t:(CX+BANEN[q['p'][i][0]][plek(q,i,t)][0],q['y']+BANEN[q['p'][i][0]][plek(q,i,t)][1]); vuil=lambda i,t:(q['p'][i][0],plek(q,i,t)) in puin
        begin=(0,'P',tuple(D['aankomst'][z])); al={begin}; st=[begin]; van={}
        while st:
            s=t,p,(x,y)=st.pop(); t1=(t+1)%KLOK; u=[]; rand=lambda x,y:y==q['py'] and abs(x-CX)<=PL_B
            if p=='P':
                u=[((t1,'P',(x+i,y+j)),1) for i,j in ((0,1),(0,-1),(1,0),(-1,0)) if q['py']<=y+j<=q['py']+4 and not d[y+j,x+i] and (x+i,y+j) not in NP]
                if rand(x,y): u+=[((t1,'P',(x,y)),1)]+[((t,i,(x,y-2)),0) for i in range(n) if pos(i,t)==(x,y-2) and len(q['p'][i])<4 and not vuil(i,t)]
            else:
                u=[((t1,'P',(CX,q['py']+1)) if vuil(p,t1) else (t1,p,pos(p,t1)),1)]+[((t,i,pos(i,t)),0) for i in range(n) if i!=p and len(q['p'][i])<4 and not vuil(i,t) and sorted((abs(pos(i,t)[0]-x),abs(pos(i,t)[1]-y)))==[0,2]]
                if rand(x,y+2): u.append(((t,'P',(x,y+2)),0))
                if q['p'][p][0]==0 and 0 in (x-CX,y-q['y']): u.append(('GAT',0))
            for m,w in u:
                van.setdefault(m,[]).append((s,w))
                if m not in al: al.add(m); m!='GAT' and st.append(m)
        ver={'GAT':0}; h=[(0,0,'GAT')]; k=0
        while h:
            w,_,s=heapq.heappop(h)
            if w>ver[s]: continue
            for v,g in van.get(s,()):
                if w+g<ver.get(v,1e9): ver[v]=w+g; k+=1; heapq.heappush(h,(w+g,k,v))
        fr=sorted(ver[t,'P',(CX,q['py']+1)] for t in range(KLOK) if (t,'P',(CX,q['py']+1)) in ver); print(f'zaal {z+1} op de echte cellen: {len(al)} standen, vast {len(al-set(ver))}; kortste weg {ver[begin]} stappen vanaf het begin, vanaf een willekeurig moment {fr[0]}-{fr[-1]}'); assert al<=set(ver) and ver[begin]<=hoogst[z]
MENSEN=[('gym_guy',CX-2,HAL['y0']+2,"Welcome to the Gym at the end of the jungle! It's bigger on the inside. We stopped asking.|Out there nothing moves until you do. Every step you take, every planet moves up one spot on its orbit.|Stand still and the universe waits for you. Take all the time you need. Then use it."),
        ('scientist_1',CX+2,ZALEN[0]['py']+1,"Is a planet right in front of you? Face it and press A to hop on.|Then just keep walking. You go around your planet, and your planet goes around the hole.|The exit? In the middle. Management says it's perfectly safe. Management has never used it."),
        ('psychic_m',CX+2,ZALEN[1]['py']+1,"See the rocks on the outer orbit? A planet sails right through. A person does not.|You'd float back here, unharmed and slightly embarrassed. So hop off in time.|I knew you were going to ask that."),
        ('hex_maniac',CX+2,ZALEN[2]['py']+1,"Three of the four ways in are full of rocks. So where is the open side, and who is going there?|Sometimes the way in goes back out for a bit.|I've been standing here since spring. It is still spring, as long as I don't move.")]
BEWONER=dict(z=2,i=6,gfx='expert_m',tekst="Get your own planet!|...Sorry. It's one room, it's rent-free, and the view changes every step you take. I'm not sharing it.")
if __name__=='__main__':
    ZT=int(os.environ.get('ZT','0')); U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); aankleden(K,D); overlap(K); controle(D); echt(K,D); bouw(K,U); D['mensen']=MENSEN; D['bewoner']=BEWONER; D['schijf']=schijf(U,K); D['ld']=LD; D['plateau']=PL_B; D['zalen']=ZALEN; D['banen']=BANEN; D['klok']=KLOK
    json.dump(dict(K.uit,**D),open(U+'zaal.json','w')); Image.fromarray(met_planeten(K)).resize((W*P*2,H*P*2),0).save(sys.argv[1] if len(sys.argv)>1 else UIT+'zaal.png')
