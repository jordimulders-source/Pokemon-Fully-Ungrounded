"""Gym 2, De Ontdooiers (Ice, Helado Heights): een berghut waarin iedereen midden in een beweging is bevroren.
Een zaal is 13x9 cellen met de kachel in het midden. Een ketel is goed voor één blok; wie ontdooid is loopt rechtdoor en doet wat hij van plan was. De regels staan in ontdooiers_zoek.cpp, in Stand hieronder en in src/gym_ontdooiers.c: overal dezelfde.
python3 -B tools/concept/kaarten/ontdooiers.py [snel uit.png | uit.png]   -> docs/concept/kaarten/gyms/zalen/ontdooiers/ (zaal.png, data/)"""
import sys,os
from collections import deque
from itertools import permutations
from gymzaal import *
import gymdelen as gd, binnen as bn
import ontdooiers_decor as od, ontdooiers_ijs as oi, ontdooiers_volume as ov, huizen_binnen as hb, meubels as M
from volume import spar
from interieur import vloer,W as KL
from volume import UIT as LIJN
VL=hx('d8a878','c49464','a47048','784c38')+[LIJN]; BALK=[*KL['warm'],LIJN]; MUUR=[*KL['donker'],LIJN]; WAT=hx('c8f0fc','90d0f4','60a8e4','4078c0','304c88'); SN=KL['sneeuw']; ST=KL['steen']
UIT=REPO+'docs/concept/kaarten/gyms/zalen/ontdooiers/'
# ---- de zalen. rijen van achter naar voren: . vloer  # hekje  ~ water  A-C balk omhoog  a-c balk verzonken  1-3 hendel  O kachel  S slee
# wie: (soort, x, y, kijkt, sprite): P mens, M Pokémon die duwt, T trainer met een Poké Ball omhoog, Z zwemmer op een schots. K = ketels
ZALEN=[dict(K=2,kleur=0,g=('.............','######A######','.............','~~~~~~~~~~~~~','....#........','...S.OOO.....','.....OOO.....','............1','.............'),
            wie=(('P',9,7,'RIGHT','hiker'),('M',3,7,'UP','delibird'),('T',0,4,'RIGHT','camper'))),
       dict(K=3,kleur=1,g=('.............','############A','...........~.','..........1~.','...........~.','.....OOO...~.','.....OOO.S.~.','...........~.','...........~.'),
            wie=(('T',2,3,'UP','picnicker'),('Z',11,6,'UP','spheal'),('M',9,8,'UP','teddiursa'),('M',4,3,'DOWN','snover'),('P',0,3,'RIGHT','old_man_1'))),
       dict(K=4,kleur=2,g=('....#.....#..','..........#..','....#........','~~~~~~~~~~~~1','..S......a...','.....OOO.#...','.....OOO.#...','.........#...','.........#...'),
            wie=(('T',4,8,'UP','man_4'),('Z',4,3,'RIGHT','spheal'),('M',8,8,'UP','sneasel'),('P',11,6,'UP','girl_3'),('P',12,8,'LEFT','expert_m'),('M',0,4,'RIGHT','mudbray'),('T',8,2,'UP','woman_5')))]
B,HZ=13,9; W=B+2; OX=1; MX=OX+6                                # MX = de kolom van alle doorgangen
LY=3; OY=[LY+8+3+2*(HZ+3),LY+8+3+HZ+3,LY+8+3]; FY=OY[0]+HZ+3; H=FY+5  # leaderzaal bovenaan, dan zaal 3, 2, 1 en het halletje
VR=dict(UP=(0,-1),DOWN=(0,1),LEFT=(-1,0),RIGHT=(1,0)); MENSEN=[('gym_guy',MX+2,FY+1,'')]
class Stand:
    """de zaal na een rij ontdooide figuren; open_(x,y) zegt of een cel zonder figuren en sleeën begaanbaar is (uit de schets of uit de echte tegels)"""
    def __init__(s,z): q=ZALEN[z]; s.z=z; s.g=[list(r) for r in q['g']]; s.wie=q['wie']; s.p=[(w[1],w[2]) for w in s.wie]; s.vast=[True]*len(s.wie); s.slee=[(x,y) for y in range(HZ) for x in range(B) if s.g[y][x]=='S']; s.brug=[None]*len(s.slee); s.om=0
    def cel(s,x,y): return s.g[y][x] if 0<=x<B and 0<=y<HZ else None
    def bezet(s,x,y): return (x,y) in s.p
    def tegen(s,x,y): c=s.cel(x,y); return c is None or not(c=='.' or c in 'abc') or s.bezet(x,y)
    def ontdooi(s,i):
        so,_,_,k,_=s.wie[i]; dx,dy=VR[k]; x,y=s.p[i]; s.vast[i]=False; n=0; e=dict(stap=0,hendel=False,slee=None,duw=0,brug=False); x0,y0=x,y
        while not((s.cel(x+dx,y+dy)!='~' or s.bezet(x+dx,y+dy)) if so=='Z' else s.tegen(x+dx,y+dy)): x+=dx; y+=dy; s.p[i]=(x,y); e['stap']+=1
        u,v=x+dx,y+dy; c=s.cel(u,v) or '#'
        if so in 'PZ' and c in '123':
            A='ABC'[int(c)-1]; e['hendel']=True; s.om^=1
            for r in s.g: r[:]=[q.swapcase() if q in(A,A.lower()) else q for q in r]
        if so=='M' and c=='S':
            j=s.slee.index((u,v)); s.g[v][u]='.'; e['slee']=j
            while True:
                if s.cel(u+dx,v+dy)=='~' and not s.bezet(u+dx,v+dy): u+=dx; v+=dy; e['duw']+=1; e['brug']=True; break
                if s.tegen(u+dx,v+dy): break
                u+=dx; v+=dy; e['duw']+=1
            s.slee[j]=(u,v); s.g[v][u]='.' if e['brug'] else 'S'
            if e['brug']: s.brug[j]=(u,v)
        return e
    def vrij(s,x,y):
        c=s.cel(x,y)
        if c is None: return False
        for i,p in enumerate(s.p):
            if p==(x,y): return s.wie[i][0]=='Z' and s.vast[i]
        return c=='.' or c in 'abc'
    def bereik(s,start=(6,7)):
        z={start}; q=deque(z)
        while q:
            x,y=q.popleft()
            for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if (a,b) not in z and s.vrij(a,b): z.add((a,b)); q.append((a,b))
        return z
def alles(z):
    """alle standen die je in een zaal kunt maken: rij -> (Stand, bereikbare cellen)"""
    uit={}
    def ga(rij):
        s=Stand(z); [s.ontdooi(i) for i in rij]; b=s.bereik(); uit[rij]=(s,b)
        if (6,0) in b or len(rij)>=ZALEN[z]['K']: return
        for i,w in enumerate(s.wie):
            if s.vast[i] and any((w[1]+a,w[2]+c) in b for k,(a,c) in VR.items() if k!=w[3]): ga(rij+(i,))
    ga(()); return uit
AL=[alles(z) for z in range(3)]
# ---------------------------------------------------------------- tekenen
VT=vloer('F',(1,17)); KOUD=hx('f0fcff','d0ecf8','b0d0e4','90b4d0','6888b0')
RIJP=hx('ffffff','d8f0f8')
def ruis(x): return round(1.6*abs(math.sin(x*.21))+1.5*abs(math.sin(x*.13+1)))      # ronde hoopjes sneeuw
def teken():
    N=5; K=Zaal(W,H,N,'ontdooiers'); D=dict(zalen=[]); vl=np.zeros((H,W),bool); vl[LY:LY+8,OX:OX+B]=True
    for z in range(3): vl[OY[z]:OY[z]+HZ,OX:OX+B]=True
    vl[FY:FY+3,OX+2:OX+11]=True; vl[FY+3,MX]=True
    deur=np.zeros((H,W),bool)
    for y in (OY[2]-0,): pass
    for y in (OY[2],OY[1],OY[0],FY): deur[y-3:y,MX]=True
    binnen=vl|deur; px=lambda q:np.repeat(np.repeat(q,P,0),P,1); m=px(binnen); face=np.zeros((H,W),bool)
    for y in range(H-2):
        for x in range(W):
            if not binnen[y,x] and (y+1<H and vl[y+1,x] or vl[y+2,x] and not binnen[y+1,x]): face[y,x]=True
    fm=px(face); top=~m&~fm; K.los=[]; K.schaduw=[]
    def warm(yc,xc): return np.hypot((K.xx-xc)/92,(K.yy-yc)/62)
    for k in range(N):
        c=K.g[k]; a=c.a; K.tex(k,m,VT,VL)
        # wand: stammen, onderaan een plint, bovenaan een balk; daarboven de zaagkant van de muur
        for y in range(H):
            for x in range(W):
                if not face[y,x]: continue
                X,Y=x*P,y*P; boven=not face[y-1,x]
                for j in range(16):                              # ronde stammen, bovenaan een balk, onderaan een plint: de wand van de goedgekeurde berghut
                    v=j if boven else j+16; u=(v-3)%9
                    for i in range(16):
                        kl=(BALK[0],BALK[1],BALK[1],BALK[1],BALK[2],MUUR[2],MUUR[2],MUUR[3],LIJN)[u]
                        if u in(2,3) and ((X+i)*3+v*11)%53<9: kl=BALK[2]
                        if v<3: kl=(MUUR[3],MUUR[2],LIJN)[v]
                        if v>27: kl=(BALK[0],BALK[1],BALK[2],LIJN)[v-28]
                        c.p(X+i,Y+j,kl)
        a[top]=0
        d=np.full(top.shape,9); nt=~top
        for n in range(6,0,-1):
            q=nt.copy()
            for _ in range(n): q=q|np.roll(q,1,0)|np.roll(q,-1,0)|np.roll(q,1,1)|np.roll(q,-1,1)
            d[top&q]=n
        a[top&(d<9)]=(0,0,0,255)
        for n,kl in ((1,LIJN),(6,LIJN),(2,SN[2]),(3,SN[1]),(4,SN[0]),(5,SN[0])): a[d==n,:3]=kl[:3]
        # rijp die langs de randen naar binnen kruipt, niet bij de warmte van de kachel
        for y,x in zip(*np.nonzero(vl)):
            X,Y=x*P,y*P
            for i in range(16):
                def rand_(dx,dy,n,zet):
                    for j in range(n): q=zet(j); a[q[1],q[0],:3]=(SN[2] if j>=n-1 else SN[1] if j>=n-2 else SN[0])[:3]
                if not binnen[y-1,x] : rand_(0,0,max(1,1+ruis(X+i)),lambda j:(X+i,Y+j))
                if not binnen[y,x-1] : rand_(0,0,max(1,1+ruis(Y+i)),lambda j:(X+j,Y+i))
                if not binnen[y,x+1] : rand_(0,0,max(1,1+ruis(Y+i+40)),lambda j:(X+15-j,Y+i))
        K.dicht[k]=~binnen
    VA=[np.array(v[:3],np.uint8) for v in VL]
    def schaduw(k,q):
        a=K.g[k].a; o=a[...,:3].copy()
        for i in (2,1,0): a[q&(o==VA[i]).all(-1),:3]=VA[i+1]
        for i in (1,0): a[q&(o==np.array(SN[i][:3])).all(-1),:3]=SN[2][:3]
        a[q&(o==np.array(SN[2][:3])).all(-1),:3]=SN[3][:3]
    def neer(k,o,x,y,dx=0,dy=0,d=10,naam='',sch=True):
        """voorwerp op de onderrand van cel (x,y), met schaduw rechts en onder de voet"""
        o.naam=naam; K.ding(k,o,x,y,dx,dy); X,Y=x*P+8-o.w//2+dx,y*P+P+dy; q=np.flatnonzero((o.a[-6:,:,3]>0).any(0)); s=np.zeros((H*P,W*P),bool); s[max(0,Y-d+2):Y+2,X+q[0]+2:X+q[-1]+4]=True; sch and schaduw(k,s&px(vl))
    def staat(o,x,y,w=1,h=1,**kw):
        for k in range(N): neer(k,o,x,y,dx=kw.get('dx',0)+(w-1)*8,dy=kw.get('dy',0),naam=kw.get('naam',''),d=kw.get('d',10)); K.dicht[k][y-h+1:y+1,x:x+w]=True
    def hang(o,x,y,naam):
        """aan de wand: linkerbovenhoek in pixels"""
        o.naam=naam
        for k in range(N): K.g[k].at(o,x,y); K.los.append((k,o,x,y))
    for k in range(N):                                          # schaduw van de wand op de vloer, en langs de linkerkant
        w=fm|top; s=np.zeros_like(w)
        for i in range(1,6): s|=np.roll(fm,i,0)
        for i in range(1,4): s|=np.roll(w,i,1)
        schaduw(k,s&m)
        for y in (OY[2]-3,OY[1]-3,OY[0]-3,FY-3):                # doorgang: stijlen en een drempel
            c=K.g[k]; X,Y=MX*P,y*P; s=np.zeros_like(w); s[Y:Y+48,X:X+16]=True; schaduw(k,s)
            for x_,t in ((X-3,0),(X+16,1)): c.r(x_,Y+2,x_+2,Y+47,BALK[1]); c.r(x_,Y+2,x_,Y+47,BALK[0]); c.r(x_+2,Y+2,x_+2,Y+47,BALK[2]); c.r(x_-1,Y+2,x_-1,Y+47,LIJN); c.r(x_+3,Y+2,x_+3,Y+47,LIJN); c.r(x_-1,Y+47,x_+3,Y+47,LIJN)
    grp=0
    for z,q in enumerate(ZALEN):
        o=OY[z]; g=q['g']; p=q['kleur']; info=dict(y0=o,K=q['K'],kleur=p,wie=[[*w,schuif(w[1],w[2])] for w in q['wie']],g=''.join(g)); cel=lambda x,y:g[y][x] if 0<=x<B and 0<=y<HZ else None
        nat=lambda x,y:cel(x,y) in('~',) or (cel(x,y) or '.') in '123' and any(cel(x+a,y+b)==cel(x+2*a,y+2*b)=='~' for a,b in VR.values())
        info['ketel']=grp; info['hendel']=grp+1; grp+=2
        bruggen=sorted({b for s,_ in AL[z].values() for b in s.brug if b}); schots=[(i,(w[1],w[2])) for i,w in enumerate(q['wie']) if w[0]=='Z']
        info['brug']=[(x,y,grp+i) for i,(x,y) in enumerate(bruggen)]; grp+=len(bruggen); info['schots']=[(i,x,y,grp+j) for j,(i,(x,y)) in enumerate(schots)]; grp+=len(schots)
        for x,y,e in info['brug']: K.eigenaar[o+y:o+y+2,OX+x]=e
        for i,x,y,e in info['schots']: K.eigenaar[o+y,OX+x]=e
        for k in range(N):
            c=K.g[k]; a=c.a; om=min(k,1); los=min(k,1)
            # smeltwater: een goot tussen stenen randen
            wm=np.zeros((H*P,W*P),bool)
            for y in range(HZ):
                for x in range(B):
                    if nat(x,y): wm[(o+y)*P:(o+y+1)*P,(OX+x)*P:(OX+x+1)*P]=True; K.dicht[k][o+y,OX+x]=True
            kad=wm.copy(); 
            a[wm,:3]=WAT[2][:3]; a[wm,3]=255
            for y in range(HZ):
                for x in range(B):
                    if not nat(x,y): continue
                    X,Y=(OX+x)*P,(o+y)*P; bo,on,li,re=[nat(x+i,y+j) or (i and not 0<=x+i<B) or (j<0 and y==0) for i,j in((0,-1),(0,1),(-1,0),(1,0))]
                    hor=li or re
                    gootcel(c,X,Y,bo,on,li,re)
                    if y==0: c.r(X+1,Y-13,X+14,Y-1,LIJN); c.r(X+2,Y-12,X+13,Y-1,WAT[4]); c.r(X+2,Y-3,X+13,Y-1,WAT[3]); c.r(X,Y-15,X+15,Y-13,LIJN); c.r(X+1,Y-14,X+14,Y-14,ST[1])      # het komt onder de wand vandaan
                    if x==0: c.r(X,Y+4,X+3,Y+11,WAT[4])
                    if x==B-1: c.r(X+12,Y+4,X+15,Y+11,WAT[4])
            # de kachel: het middelpunt, op een stenen plaat, met een warme gloed op de planken
            K.dicht[k][o+5:o+7,OX+5:OX+8]=True
            neer(k,ov.kachel(max(0,q['K']-k),q['K']),OX+6,o+6,dy=0,naam='kachel'); K.eigenaar[o+3:o+7,OX+5:OX+8]=info['ketel']
            for y in range(HZ):
                for x in range(B):
                    t=g[y][x]; X,Y=OX+x,o+y
                    if t=='#': K.dicht[k][Y,X]=True; u=[y==0 or cel(x,y-1) in('#','A','a'),cel(x,y+1) in('#','A','a'),x==0 or cel(x-1,y) in('#','A','a'),x==B-1 or cel(x+1,y) in('#','A','a')]; neer(k,ov.hekje(*u) if any(u) else ov.hakblok(),X,Y,naam='hek',d=6)
                    if t in 'Aa' and t!='.':
                        dicht=(t=='A')^bool(om); b=ov.poortblok(p,dicht); K.eigenaar[Y-1:Y+1,X]=info['hendel']; K.dicht[k][Y,X]=dicht
                        if dicht: neer(k,b,X,Y,naam='balk',d=8)
                        else: c.at(b,X*P+8-b.w//2,Y*P+16-b.h)
                    if t in '123':
                        K.dicht[k][Y,X]=True; K.eigenaar[Y-1:Y+1,X]=info['hendel']
                        if nat(x,y): c.r(X*P+1,Y*P+3,X*P+14,Y*P+14,LIJN); c.r(X*P+2,Y*P+4,X*P+13,Y*P+11,STEEN[1]); c.r(X*P+2,Y*P+12,X*P+13,Y*P+13,STEEN[2])
                        neer(k,ov.hendel(p,om>0),X,Y,dy=-2 if nat(x,y) else 1,naam='hendel',sch=not nat(x,y))
            for x,y,e in info['brug']:
                if los: b=ov.dek(); K.g[k].at(b,(OX+x)*P+8-b.w//2,(o+y)*P+18-b.h); K.dicht[k][o+y,OX+x]=False
            for i,x,y,e in info['schots']:
                if not los: K.g[k].at(schotsje(oi.figuur(oi.MON%q['wie'][i][4],'DOWN')),(OX+x)*P,(o+y)*P); K.dicht[k][o+y,OX+x]=False
        D['zalen'].append(info)
    # ---- aan de wand, steeds op dezelfde plek: een raam links en rechts, ijspegels aan de balk
    for z in range(3):
        Y=OY[z]*P-32
        for x in ((2,8.2) if z==2 else (2.5,10.2)): hang(hb.raamrond(),int((OX+x)*P)-10,Y+2,'raam')
        for x,s_ in ((0,1),(5,2),(12,4)) if z==2 else ((0,1),(5,2),(7,3),(12,4)): hang(od.ijspegels(13,s_+z*5),(OX+x)*P+1,Y+3,'pegels')
    staat(M.houtstapel(),OX+2,FY,3,1,naam='hout',dy=6,dx=-1); staat(spar(),OX+9,FY+2,2,2,naam='spar',dx=0,dy=-2)
    # ---- leaderzaal: de gletsjer is door de achterwand gekomen
    gr=ov.kristallen()
    for k in range(N): neer(k,gr,MX,LY+2,dy=-2,naam='gletsjer',sch=False)
    K.dicht[:,LY:LY+3,MX-3:MX+4]=True; PY=LY+4
    for k in range(N):
        s=np.zeros((H*P,W*P),bool); s[PY*P+4:PY*P+43,(MX-2)*P+3:(MX+3)*P+4]=True; schaduw(k,s); K.g[k].at(gd.podium(BLW,t_sneeuw),(MX-2)*P,PY*P); K.g[k].at(gd.mat(),MX*P,(FY+2)*P+16)
    for x in (MX-3,MX+3): staat(gd.zuil(BLW),x,PY+1,naam='zuil')
    hang(hb.raamrond(),OX*P+14,LY*P-30,'raam')
    staat(M.skis(),OX,LY+3,3,1,naam='skis',dx=1,dy=2); staat(M.houtstapel(),OX,LY+7,3,1,naam='hout',dx=1,dy=-2); staat(spar(),OX+11,LY+7,2,2,naam='spar',dy=-2); 
    D['leader']=(MX,PY+1); D['mat']=(MX,FY+3); K.gedrag[FY+3,MX]=MBN['MB_SOUTH_ARROW_WARP']
    L=ov.skilift(False); hang(L,(OX+8)*P+8-L.w//2,(FY-2)*P+32-L.h,'lift'); D['lift_in']=(OX+8,FY-1); L=ov.skilift(True); hang(L,(OX+10)*P+8-L.w//2,(LY-2)*P+32-L.h,'lift'); D['lift_uit']=(OX+10,LY-1)
    D['podium']=((MX-2)*P,PY*P,80,40); D['mensen']=[list(m_) for m_ in MENSEN]; return K,D
def gootcel(c,X,Y,bo,on,li,re):
    """een cel smeltwater: diep in de vloer, met een rand van losse ronde stenen; je ziet de binnenkant van de achterste rand"""
    c.r(X,Y,X+15,Y+15,WAT[2]); hor=li or re
    for j,i0,n in ((8,2,5),(11,10,3)) if hor else ((3,6,3),(11,7,2)): c.r(X+i0,Y+j,X+i0+n,Y+j,WAT[1]); c.p(X+i0+1,Y+j-1,WAT[1]); c.p(X+i0+2,Y+j-1,WAT[0]); c.r(X+i0+1,Y+j+1,X+i0+n+1,Y+j+1,WAT[3])
    def steen(x,y,w,h): c.r(X+x,Y+y,X+x+w-1,Y+y+h-1,LIJN); c.r(X+x+1,Y+y+1,X+x+w-2,Y+y+h-2,ST[1]); c.r(X+x+1,Y+y+1,X+x+w-3,Y+y+1,ST[0]); c.r(X+x+2,Y+y+h-2,X+x+w-2,Y+y+h-2,ST[2])
    if not bo: c.r(X,Y+4,X+15,Y+5,ST[3]); c.r(X,Y+6,X+15,Y+6,WAT[4]); [steen(x,0,8,5) for x in (0,8)]
    if not on: c.r(X,Y+10,X+15,Y+10,WAT[4]); [steen(x,11,8,5) for x in (0,8)]
    if not li: c.r(X+4,Y,X+4,Y+15,WAT[4]); [steen(0,y,5,8) for y in (0,8)]
    if not re: c.r(X+11,Y,X+11,Y+15,WAT[4]); [steen(11,y,5,8) for y in (0,8)]
def schotsje(f):
    """dikke schots die de goot vult, met de zwemmer erop vastgevroren: een brug zolang hij bevroren is. Een volume als de ijsblokken, met de rand in het water"""
    c=C(16,16); o=ov.ijs(3,7.6,8.6,rijp=False); X0=8-o.w//2; Y0=16-o.h
    for y in range(o.h):
        for x in range(o.w):
            if o.a[y,x,3] and 0<=X0+x<16 and 0<=Y0+y<16: c.a[Y0+y,X0+x]=o.a[y,x]
    q=np.flatnonzero(f[...,3].any(0)); f=f[:,q[0]:q[-1]+1]; h,w=f.shape[:2]
    for y in range(h):
        for x in range(w):
            X,Y_=8-w//2+x,max(0,13-h)+y
            if f[y,x,3] and 0<=X<16 and Y_<13: q_=tuple(int(b) for b in f[y,x,:3]); c.p(X,Y_,LIJN if sum(q_)<200 else q_)
    return c
def schuif(x,y):
    """een blok is breder dan zijn cel: tegen de wand en naast de kachel schuift het een paar pixels op"""
    return -4 if (x,y)==(8,8) else 4 if x==0 else -4 if x==B-1 or x==4 and 3<y<7 else 4 if x==8 and 3<y<7 else 0
def poppen(K,D):
    """de figuren zoals ze in de ROM als sprite staan: (naam, plaatje, x, y) in pixels, voor zaal.png en de overlapcontrole"""
    L=[]
    for z,q in enumerate(ZALEN):
        for i,(so,x,y,k,n) in enumerate(q['wie']):
            if so!='Z': b=oi.blok_van(so,n,k); L.append((n,b,(OX+x)*P-8+schuif(x,y),(OY[z]+y+1)*P-oi.BH))
        for y in range(HZ):
            for x in range(B):
                if q['g'][y][x]=='S': o=ov.slee(); L.append(('slee',o.a,(OX+x)*P+8-o.w//2,(OY[z]+y+1)*P-o.h-1))
    for n,x,y,_ in MENSEN: im=Image.open(REPO+oi.MENS%n); L.append((n,np.array(im.crop((0,0,16,32)).convert('RGBA'))*(np.array(im.crop((0,0,16,32)))>0)[...,None],x*P,y*P-16))
    return L
def overlap(K,D):
    """bewijst op getekende pixels dat voorwerpen en figuren elkaar niet raken en niet over de wand steken"""
    fout=[]
    for k in (0,1):
        T=[(o.naam,o.a,x,y) for _,x,y,o in K.ob[k]]+[(o.naam,o.a,x,y) for q,o,x,y in K.los if q==k]+poppen(K,D); X,Y,w,h=D['podium']; T.append(('podium',np.full((h,w,4),255,np.uint8),X,Y)); M=[]
        if k: T=[t for t in T if t[0] in('hek','balk','hendel','kachel')]
        for n,a,x,y in T:
            m=np.zeros((H*P,W*P),bool); q=a[...,3]>0; y0=max(0,y); q=q[y0-y:]; m[y0:y0+len(q),x:x+a.shape[1]]=q; M.append(m)
        for i in range(len(T)):
            for j in range(i):
                n=int((M[i]&M[j]).sum()); a,b=T[i][0],T[j][0]
                if n and not({a,b}<={'hek','balk'}): fout.append((a,b,T[i][2]//P,T[i][3]//P,n,k))
    for f in fout: print('  overlap',*f)
    print('overlap:',len(fout)); assert not fout or 'snel' in sys.argv
def controle(K,D):
    """Op de echte cellen: begaanbaarheid komt uit de tegels (K.dicht en de groepen), figuren en sleeën uit de regels. Bewijst per zaal dat hij op te lossen is, dat je altijd bij de kachel en de ingang kunt, en meet de moeilijkheid."""
    for z,q in enumerate(ZALEN):
        o=OY[z]; info=D['zalen'][z]
        def echt(s):
            st=lambda x,y:s.om if (e:=int(K.eigenaar[o+y,OX+x]))==info['hendel'] else 1 if any(b==(x,y) for b in s.brug) else 1 if any((u,v)==(x,y) and not s.vast[i] for i,u,v,_ in info['schots']) else 0
            return {(x,y) for x in range(B) for y in range(HZ) if not K.dicht[st(x,y)][o+y,OX+x] and (x,y) not in s.slee+[p for i,p in enumerate(s.p) if not(s.wie[i][0]=='Z')] or (x,y) in [b for b in s.brug if b]}
        wint=[]; begin=(6,8)
        for rij,(s,b) in AL[z].items():
            c=echt(s); assert b<=c and {p for p in b}=={p for p in _vul(c,(6,7))},('tegels en regels verschillen',z,rij,sorted(b^_vul(c,(6,7)))[:5]); assert begin in b,('ingang afgesloten',z,rij)
            for i,w in enumerate(q['wie']): assert s.vast[i] or s.p[i] not in ((6,7),(6,8)),('staat op de plek voor de kachel',z,rij)
            if (6,0) in b: wint.append(rij)
        def kans(rij):
            s,b=AL[z][rij]
            if (6,0) in b: return 1,len(rij)
            v=[t for t in AL[z] if len(t)==len(rij)+1 and t[:-1]==rij]
            if not v: return 0,len(rij)
            r=[kans(t) for t in v]; return sum(a for a,_ in r)/len(r),sum(n for _,n in r)/len(r)
        p,n=kans(()); kort=min(wint,key=lambda t:(len(t),t)); assert len(kort)==q['K']; info['oplossing']=list(kort); fout=[t for t in AL[z] if len(t)==q['K'] and t not in wint]
        T=[i for i,w in enumerate(q['wie']) if w[0]=='T']; nodig=[i for i in T if all(i in t for t in wint)]; assert z==0 or nodig,('geen verplicht gevecht',z)
        print(f'zaal {z+1}: {len(AL[z])} standen, ketels {q["K"]}, oplossingen {[list(t) for t in wint]}, foute volle rijen {len(fout)}, willekeurige speler {n/p:.0f} keuzes, verplichte trainers {nodig} van {T}')
    print('nooit vast: vanuit elke stand is de kachel bereikbaar, en die zet de zaal terug')
def randcellen(K,D):
    """schaduwen en hoge onderdelen steken over hun cel heen: die buurcellen horen bij dezelfde groep. Klopt alleen als er één groep in de buurt is; dat wordt hier bewezen"""
    ket={q['ketel'] for q in D['zalen']}; hen={q['hendel'] for q in D['zalen']}; B_=[[C(W*P,H*P) for _ in range(2)] for _ in range(1)][0]; oud=K.eigenaar.copy()
    for k in (0,1): [B_[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
    d=((K.g[0].a!=K.g[1].a)|(B_[0].a!=B_[1].a)).any(-1).reshape(H,P,W,P).any((1,3))
    for y,x in zip(*np.nonzero(d&(oud<0))):
        e={g for i,j in ((-1,0),(0,-1),(-1,-1),(0,1),(0,2),(0,-2),(-1,-2)) if 0<=y+j<H and 0<=x+i<W and (g:=int(oud[y+j,x+i])) not in ket and g>=0 and (j>0 or g in hen)}; assert len(e)==1,('welke groep?',x,y,e); K.eigenaar[y,x]=e.pop()
def _vul(c,start):
    z={start}; q=deque(z)
    while q:
        x,y=q.popleft()
        for t in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if t in c and t not in z: z.add(t); q.append(t)
    return z
def plaat(K,D,a):
    im=Image.fromarray(a[:H*P]).convert('RGBA')
    for n,b,x,y in sorted(poppen(K,D),key=lambda t:t[3]+len(t[1])): v=Image.fromarray(b.astype(np.uint8)); im.paste(v,(x,y),v)
    return im.convert('RGB')
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); randcellen(K,D); controle(K,D); overlap(K,D)
    if sys.argv[1:2]==['snel']:
        for k in range(K.n): [K.g[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
        Image.fromarray(np.hstack([np.array(plaat(K,D,K.g[0].a[...,:3])),*[K.g[k].a[...,:3] for k in (1,4)]])).save(sys.argv[2]); sys.exit()
    K.bouw(U); K.klaar(U,**D); a=K.beeld; plaat(K,D,a[...,:3]).resize((W*P*2,H*P*2),0).save(UIT+'zaal.png')
    if len(sys.argv)>1: Image.fromarray(np.hstack([a[k*H*P:(k+1)*H*P] for k in range(K.n)])).save(sys.argv[1])
