"""Gym 1 (Ground, Salterra): De Zandloper. python3 tools/concept/kaarten/zandloper.py [standen.png [snel]]   -> docs/concept/kaarten/gyms/zalen/zandloper/
Eén kaart, twee ringen naast elkaar: boven (links) en beneden (rechts) hebben dezelfde plattegrond. Trek je boven een stop los, dan zakt al het zand op die plek één ring.
Eén regel voor alles: boven gaat het zand één stand omlaag (bult -> vlak -> kuil), beneden één stand omhoog (kuil -> vlak -> bult). Alleen vlak zand is begaanbaar.
De inrichting (een zoutmijn) staat in zandloper_decor.py; overlap() meldt elk paar voorwerpen dat getekende pixels deelt.
De zalen komen uit een zoeker (zandloper_zoek.cpp) die bewijst dat je nooit vast kunt zitten; `controle()` doet dat hier opnieuw op de echte cellen."""
import sys,os
from collections import deque
from gymzaal import *
from zandloper_decor import *
import binnen as bn
import gymdelen as gd
UIT=REPO+'docs/concept/kaarten/gyms/zalen/zandloper/'
POORT=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]               # kamers 0 1 2 / 3 4 5 (rij 0 = noord)
# b/o: poorten boven/beneden: w wand, o open, (stop, vlak-in-welke-stand). boven (p,0): vlak -> kuil, (p,1): bult -> vlak; beneden (p,1): kuil -> vlak, (p,0): vlak -> bult
# L: ladders, H: stop -> kamer van de hendel (altijd boven), Z: zandliften (ring, kamer), start en doel (ring, kamer). Gezocht en gemeten met zandloper_zoek.cpp
ZALEN=[dict(b=[(1,1),'o','o',(0,0),'o','w',(2,0)],o=[(1,0),'w','w',(0,1),'o','o',(2,1)],L={0,5},H={0:0,1:2,2:2},Z={(1,2)},start=(1,4),doel=(0,2)),
       dict(b=['o',(2,0),'o','o',(1,0),(0,1),(3,1)],o=['w',(2,1),'o','w',(1,1),(0,1),(3,0)],L={5},H={0:2,1:2,2:4,3:3},Z={(1,3)},start=(0,5),doel=(0,0)),
       dict(b=[(4,1),(1,1),(0,1),(3,0),'o','o',(2,0)],o=[(4,1),(1,0),(0,1),(3,1),'w','w',(2,1)],L={3},H={0:0,1:5,2:1,3:1,4:2},Z={(1,3)},start=(0,3),doel=(0,0))]
B_,O_X=15,23; HZ=11; W,H=O_X+B_,HZ*4+4                          # breedte van een ring, verschuiving naar beneden, hoogte van een zaal
OY=lambda z:HZ*(3-z)+1                                            # zaal 0 onderaan, de zaal van de leader (3) bovenaan
VX=lambda v:0 if v else O_X
KX=lambda k:1+(k%3)*5; KY=lambda z,k:OY(z)+2+(k//3)*5           # linkerbovencel van kamer k
VLB=hx('f8e0b8','e8c898','d0a878','a88060','684838'); VLO=hx('d0ac98','b89080','987468','705058','402838')
_t=pircatex(32,32,7,3); VLOER=np.array([0,1,1,2,2])[_t]; ZTEX=np.ones((16,16),int)
for _y in range(16):
    for _x in range(16):
        q=(_y+[0,0,1,1,1,1,0,0,0,-1,-1,-1,-1,0,0,0][_x])%8; ZTEX[_y,_x]=0 if q==1 else 2 if q==3 and _x%16 not in(4,5,12) else 1
TOPR=hx('ffffff','f0e8f0','d8c8e0','b8a8d0','605880'); WANDB=hx('e8b080','c88860','a06850','704848','402838'); WANDO=hx('b89080','a07060','805058','583c48','302038')
_z=pircatex(32,32,8,12); ZOUTT=np.array([0,1,1,2,2])[_z]; DRUP=(4,5,6,5,3,3,4,7,8,6,4,3,3,5,5,3)
def wandtex(h):
    """voorkant van een wand, h hoog: aardlagen met stenen, een zoutkorst die over de bovenrand hangt en een stenen plint. Geeft (tint, soort): 0 aarde, 1 zout, 2 plint"""
    t=np.ones((h,32),int); z=np.zeros((h,32),int); r=random.Random(4); n=h-6
    for y in range(h):
        for x in range(32):
            g=round(1.2*math.sin(x/32*2*math.pi)); q=(y+g)%11; t[y,x]=2 if q in(9,) else 0 if q==10 else 1
            if (y+g)//11%2 and q in(3,4,5,6): t[y,x]=2
    for _ in range(h//5): x,y=r.randrange(1,26),r.randrange(9,max(10,n-3)); t[y:y+2,x:x+4]=0; t[y+2,x:x+4]=3; t[y+1,x+3]=1
    for x in range(32):
        d=DRUP[x%16]; z[:d,x]=1; t[:d,x]=0; t[d-1,x]=2; t[d-2,x]=1; t[d,x]=3; d<6 or t.__setitem__((d-3,x),1)
    z[n:]=2; t[n]=0; t[n+1:h-2]=1; t[h-2]=2; t[h-1]=4; t[n-1]=3
    for x in (7,23): t[n+1:h-1,x]=3
    return t,z
WT={h:wandtex(h) for h in (22,32)}
def dik(m,n):
    """masker n pixels dikker (vierkant)"""
    a=np.pad(m,n); o=np.zeros_like(m); h,w=m.shape
    for j in range(2*n+1):
        for i in range(2*n+1): o|=a[j:j+h,i:i+w]
    return o
_kl=lambda c:(int(c[0])<<16)|(int(c[1])<<8)|int(c[2])
SCHADUW={_kl(R[i]):R[i+1][:3] for R in (WANDB,WANDO,STEEN,VLB,VLO,TOPR) for i in (2,1,0)}; LICHT={_kl(R[i+1]):R[i][:3] for R in (WANDB,WANDO,STEEN) for i in (0,1,2)}
def _tint(c,m,tab):
    a=c.a; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; n=a[...,:3].copy()
    for v,q in tab.items(): n[(k==v)&m]=q
    a[...,:3]=n
DONK=(48,40,64); STOF={}
def _stof(R,*N): STOF.update({_kl(a):tuple(b[:3]) for a,b in zip(R,N) if _kl(a)!=_kl(b)})
Z0,Z1,Z2,Z3=TOPR[:4]
for _R in (HOUT,LICHTH,DONKERH,AARDE,ROOD,GOUD,KOPER,JUTE,ZAND_,GLOED,OKER,TEJA,KLEI,WANDB,WANDO,VLB,VLO,STEEN,METAAL,TOPR,bn.ZT,ZOUTB,KALK,TURK,BLW,bn.ZWARTM,GBUIS)+tuple(q[0] for q in VORM): _stof(_R[4:],DONK)
_stof([ZWART],DONK); _stof([WIT],Z0); _stof(ZOUTB,Z0,Z1,Z2,Z3); _stof(bn.ZT,Z0,Z1,Z2,Z3); _stof(KALK,Z0,Z1); _stof(METAAL,Z0,METAAL[1],METAAL[2],STEEN[3]); _stof(bn.ZWARTM,STEEN[3],STEEN[3],WANDO[3],DONK)
_stof(LICHTH,VLB[0],HOUT[0],HOUT[1],HOUT[2]); _stof(DONKERH,HOUT[1],HOUT[2],HOUT[3],DONK); _stof(JUTE,*VLB[:4]); _stof(KOPER,ZAND_[0],ZAND_[2],ZAND_[3],HOUT[2]); _stof(GOUD,ZAND_[0],GOUD[1],ZAND_[3],HOUT[2]); _stof(GLOED,ZAND_[0],GOUD[1]); _stof(AARDE,HOUT[0],HOUT[1],HOUT[2],HOUT[3]); _stof(ROOD,*VORM[0][0][:4])
def donker(c,m): _tint(c,m,SCHADUW)
def licht_(c,m): _tint(c,m,LICHT)
def poortcellen(z,v,i):
    a,b=POORT[i]; x,y=VX(v)+KX(a),KY(z,a); return (x+3,y+1,x+4,y+2) if i<4 else (x,y+3,x+1,y+4)
def hoek(q,v,k):
    """vrije hoek onderaan een kamer: aan die kant geen doorgang, en geen bak die eronder begint"""
    p=(q['o'],q['b'])[v]; r=k%3; li=r>0 and p[r-1 if k<3 else r+1]!='w'; re=r<2 and p[r if k<3 else r+2]!='w'
    return [c for c,d in (((0,2),li or k<3 and p[4+r]!='w'),((2,2),re)) if not d]
def plekken(z,q):
    """vaste plek van ladder, hendels en lift in een kamer. Ladder rechtsboven, lift in een vrije hoek onderaan, twee hendels nooit naast elkaar"""
    uit={}
    for k in q['L']: uit['L',k]=(2,0)
    for k in set(q['H'].values()):
        ps=[p for p,c in q['H'].items() if c==k]
        for p,c in zip(ps,[(0,0)] if k in q['L'] else [(2,0),(0,0)]): uit['H',p]=c
    for v,k in q['Z']: uit['Z',v]=hoek(q,v,k)[0]
    return uit
MAG=set()                                                       # paren die op elkaar horen (nu geen)
def overlap(PL,muur):
    """meldt elk paar voorwerpen dat in een van de standen getekende pixels deelt, en alles wat over de bovenkant van een muur valt"""
    uit={}
    for k,l in enumerate(PL):
        for i,(a,m) in enumerate(l):
            yy,xx=np.nonzero(m); pk=(int(xx.min())//P,int(yy.max())//P)
            for b,q in l[i+1:]+[('MUURRAND',muur)]:
                n=int((m&q).sum())
                if n: t=tuple(sorted((a,b))); uit.setdefault((t,pk),n)
    for (t,pk),n in uit.items(): print('  overlap',*t,'bij',pk,n,'px','(hoort zo)' if t in MAG else '<<<')
    assert all(t in MAG for t,_ in uit),'voorwerpen over elkaar'
def teken():
    K=Zaal(W,H,3,'zandloper'); blok=np.zeros((H,W),bool); vl=np.zeros((H,W),int); D=dict(stoppen=[],liften=[],ladders=[],borden=[]); n=0; nr={}
    for v in (0,1):
        for z in range(4):
            if z==3 and v: continue
            x0,y0=VX(v),OY(z); vl[y0+2:y0+10,x0+1:x0+14]=2-v
    for z,q in enumerate(ZALEN):                                # wanden tussen de kamers
        for v in (1,0):
            x0,y0=VX(v),OY(z); p=(q['o'],q['b'])[v]
            for c in range(2): blok[y0+2:y0+10,x0+4+c*5:x0+6+c*5]=True
            blok[y0+5:y0+7,x0+1:x0+14]=True
            for i,t in enumerate(p):
                if t!='w': a,b,c,d=poortcellen(z,v,i); blok[b:d+1,a:c+1]=False
        for s in q['H']: nr[z,s]=n; n+=1
    for (v,z,k) in [(ZALEN[z]['doel'][0],z,ZALEN[z]['doel'][1]) for z in range(3)]:                   # doorgang naar de volgende zaal
        x=VX(v)+KX(k)+1; vl[OY(z)-1:OY(z)+2,x]=2-v; D.setdefault('door',[]).append((x,OY(z)))
    ix,iy=VX(1)+KX(4)+1,OY(0)+10; vl[iy:iy+2,ix]=1; D['mat']=(ix,iy+1)
    vrij=(vl>0)&~blok
    for k in range(3):
        g=K.g[k]; m=np.kron(vl>0,np.ones((P,P),bool)); up=np.kron(vl==1,np.ones((P,P),bool)); K.tex(k,m&up,VLOER,VLB); K.tex(k,m&~up,VLOER,VLO); K.dicht[k]=~vrij
        rand=np.zeros((H,W),bool)                                # buitenwand: bovenkant rondom, voorkant aan de noordkant
        for v in (0,1):
            for z in range(4):
                if z==3 and v: continue
                x0,y0=VX(v),OY(z); rand[y0-1:y0+11,x0:x0+15]=True
        rand[iy+1,ix-1:ix+2]=True; rand&=vl==0; blok[OY(0)+2:OY(0)+5,O_X+4:O_X+6]=False; mu=np.kron(rand|blok,np.ones((P,P),bool)); fr=np.zeros_like(mu)
        top=mu.copy(); g=K.g[k]
        for cy,cx in zip(*np.nonzero((rand|blok)&~np.vstack([(rand|blok)[1:],np.zeros((1,W),bool)])&np.vstack([vl[1:]>0,np.zeros((1,W),bool)]))):
            h=32 if rand[cy,cx] and cy%HZ==2 else 22; v=cx<O_X-4; t,zz=WT[h]; Y=cy*P+P-h; X=cx*P; R=np.array([WANDB if v else WANDO,TOPR,STEEN],np.uint8); top[Y:Y+h,X:X+P]=False
            li=~(rand|blok)[cy,cx-1] ; re=~(rand|blok)[cy,cx+1]; t=t[:,X%32:X%32+P].copy(); zz=zz[:,X%32:X%32+P]
            if li: t[:,1]=np.maximum(0,t[:,1]-1)
            if re: t[:,-3:]=np.minimum(4,t[:,-3:]+1)
            if li: t[:,0]=4
            if re: t[:,-1]=4
            g.a[Y:Y+h,X:X+P,:3]=R[zz,t]; g.a[Y:Y+h,X:X+P,3]=255; fr[Y:Y+h,X:X+P]=True
        # bovenkant van de muur: donkere rand, lichte kant, zoutkorst
        d=np.full(top.shape,9); vrij_=~top
        for n in range(4,0,-1): d[top&dik(vrij_,n)]=n
        K.tex(k,top,ZOUTT,TOPR); a=g.a
        for n,kl in ((1,TOPR[4]),(2,TOPR[0]),(3,TOPR[0]),(4,TOPR[3])): a[d==n,:3]=kl[:3]
        ns=np.roll(mu,1,1)&np.roll(mu,-1,1)&top; a[ns&np.roll(fr,-1,0),:3]=TOPR[0][:3]; a[ns&np.roll(fr,-2,0)&(d==2),:3]=TOPR[0][:3]
        s_=np.zeros_like(mu)                                     # schaduw op de vloer: onder de wanden en langs de linkerkant
        for dy in range(1,7): s_|=np.roll(fr,dy,0)
        for dx in range(1,4): s_|=np.roll(mu,dx,1)
        donker(g,s_&~mu)
    PL=[[] for _ in range(3)]; MUUR=top.copy()                  # alles wat geplaatst is, als pixelmasker: voor overlap()
    BOVEN=[]
    def vlak(X,Y,w,h): m=np.zeros((H*P,W*P),bool); m[Y:Y+h,X:X+w]=True; return m
    def zandbak(k,x,y,st,p,v,wand=False):
        Z=bak(K.g[k],x*P,y*P,st,p,v,ZTEX,wand); x0,x1,y0_,y1=binnen_(x*P,y*P,wand); z=np.zeros((H*P,W*P),bool); z[[q[1] for q in Z],[q[0] for q in Z]]=True
        r_=vlak(x*P,y*P,32,32); r_[y0_:y1+1,x0:x1+1]=False; PL[k]+=[('bakrand',r_)]+[('zand',z)]*bool(Z)      # rand en zand apart: zand mag alleen op het binnenvlak
    def leg(k,o,x,y,dx=0,dy=0,vloer=False):
        X=x*P+8-o.w//2+dx; Y=y*P+P+dy-o.h; m=np.zeros((H*P,W*P),bool); b=o.a[max(0,-Y):,:,3]>0; m[max(0,Y):Y+o.h,X:X+o.w]=b; PL[k].append((o.naam,m)); BOVEN.append((o.naam,k,m,(y*P+P+dy-1)//P)) if not vloer else 0; vloer or K.ding(k,o,x,y,dx,dy)
    def zet(k,o,x,y,dx=0,dy=0,h=12,muur=False,vloer=False):
        """voorwerp op de onderrand van cel (x,y), met een schaduw van h px diep eronder; muur = hangt aan de wand (achter alles wat staat); vloer = in de laag onder de speler, voor iets waar hij zelf op staat (ladder)"""
        X=x*P+8-o.w//2+dx; yb=y*P+P+dy; m=np.zeros((H*P,W*P),bool)
        if muur: hier=o.a[...,3]>0; m[yb-o.h+2:yb+2,X+2:X+2+o.w]=hier; donker(K.g[k],m); K.g[k].at(o,X,yb-o.h); leg(k,o,x,y,dx,dy,True); return
        leg(k,o,x,y,dx,dy,vloer); q=np.flatnonzero(o.a[-10:,:,3].any(0)); m[yb-h:yb+1,X+q[0]+2:X+q[-1]+4]=True; donker(K.g[k],m); vloer and K.g[k].at(o,X,yb-o.h)
    def staat(o,x,y,w=1,d=1,**k_):
        """hetzelfde voorwerp in alle standen; maakt w x d cellen dicht (linkerbovenhoek is de achterste rij)"""
        for k in range(3): zet(k,o,x,y,dx=k_.get('dx',0)+(w-1)*8,dy=k_.get('dy',0),h=k_.get('h',12)); K.dicht[k][y-d+1:y+1,x:x+w]=True
    def lamp(x,y):
        """mijnlamp aan de noordwand, met een lichtkring op de wand"""
        for k in range(3): m=((K.xx-(x*P+7.5))/19)**2+((K.yy-(y*P+15))/16)**2<1; licht_(K.g[k],m&(K.yy<y*P+26)); zet(k,lantaarn(),x,y+1,dy=-5,muur=True)
    for z,q in enumerate(ZALEN):
        pl=plekken(z,q)
        for i in range(7):
            for v in (1,0):
                t=(q['o'],q['b'])[v][i]
                if isinstance(t,tuple):
                    p,s=t; a,b,_,_=poortcellen(z,v,i); van=(2 if s else 0) if v else (-2 if s else 0); N=nr[z,p]; K.eigenaar[b-1:b+2,a:a+2]=N
                    for k in range(3):
                        st=van+(-k if v else k); zandbak(k,a,b,st,p,v); K.dicht[k][b:b+2,a:a+2]=st!=0
        def cel(k,v,c): return VX(v)+KX(k)+c[0],KY(z,k)+c[1]
        for (s,a),c in pl.items():
            if s=='L':
                o=[cel(a,v,c) for v in (1,0)]; D['ladders'].append(o)
                for k in range(3): K.g[k].at(laddergat(),o[0][0]*P,o[0][1]*P); PL[k].append(('luik',vlak(o[0][0]*P,o[0][1]*P,16,16))); zet(k,ladderop(),*o[1],h=3,vloer=True)
                for x,y in o: K.gedrag[y,x]=MBN['MB_LADDER']
            if s=='H':
                x,y=cel(q['H'][a],1,c); N=nr[z,a]; pc=[(w,j) for w in (1,0) for j in range(7) if isinstance((q['o'],q['b'])[w][j],tuple) and (q['o'],q['b'])[w][j][0]==a]
                D['stoppen'].append(dict(n=N,zaal=z,hendel=(x,y),beneden=[poortcellen(z,0,j)[:2] for w,j in pc if not w][0],boven=[poortcellen(z,1,j)[:2] for w,j in pc if w][0])); K.eigenaar[y-2:y+1,x]=N
                for k in range(3): zet(k,hendel(a,k>0),x,y); K.dicht[k][y,x]=True
            if s=='Z':
                kk=[k for v,k in q['Z'] if v==a][0]; x,y=cel(kk,a,c); D['liften'].append(dict(zaal=z,plek=(x,y))); staat(zandlift(),x,y)
        v,k_=q['start']; D.setdefault('start',[]).append((VX(v)+KX(k_)+1,KY(z,k_)+2))
    for x,y in D['door']:                                       # gestutte doorgang naar de volgende zaal; je loopt onder de ligger door
        for k in range(3): m=K.cel(x,y-1,x,y); donker(K.g[k],m); leg(k,stut(),x,y+1)
    # ---- zaal van de leader: het uurglas op de kop, een podium ervoor, en aan beide kanten het zand dat van boven komt
    x0,y0=VX(0),OY(3); cx=x0+7
    for k in range(3):
        c=K.g[k]; X,Y=(cx-2)*P-4,(y0+5)*P; S=STEEN; PL[k].append(('podium',vlak(X+4,Y,80,40))); m=np.zeros((H*P,W*P),bool); m[Y+4:Y+43,X+7:X+87]=True; donker(c,m)
        X+=4
        c.at(gd.podium(AARDE,t_berg),X,Y)
        for x in (cx-6,cx+5):
            zandbak(k,x,y0+2,2,None,False,True); leg(k,straal(24),x,y0+1,8,0); K.dicht[k][y0+2:y0+4,x:x+2]=True
        zet(k,zandloper_(),cx,y0+4,0,-1,h=20); K.dicht[k][y0+2:y0+5,cx-2:cx+3]=True
        # ingang: mat met de geweven band
        X,Y=ix*P,iy*P+16; c.at(gd.mat(),X,Y)
    for x in (cx-3,cx+3): staat(gd.zuil(AARDE),x,y0+6)
    staat(zandlift(),cx+6,y0+7)
    for x,d in ((ix-1,1),(ix+1,-1)): staat(gd.zuil(AARDE),x,iy-1,dx=d,dy=-2)
    lx,ly=VX(1)+KX(3),KY(0,3)+2; staat(zandlift(),lx,ly)
    # ---- waar de mijn voor dient: per ring een of twee hoekjes
    def aan(o,x,y,dx=0,dy=0): [zet(k,o,x,y,dx,dy,muur=True) for k in range(3)]
    def in_(z,v,k,c=0,r=0): return VX(v)+KX(k)+c,KY(z,k)+r
    staat(weegtafel(),*in_(0,1,1),2); staat(zakken(),*in_(0,1,5,1,2),2); lamp(VX(1)+KX(0)+1,OY(0))          # zaal 0 boven: weegkamer en verzending
    x,y=in_(0,0,1,1)                                            # zaal 0 beneden: de mijngang, met het spoor
    for k in range(3): zet(k,mijngang(),x,y-1,muur=True); K.g[k].at(spoor(3),x*P-6,y*P); PL[k].append(('spoor',vlak(x*P-6,y*P,28,48)))
    staat(werkbank(),*in_(1,1,0,1),2); aan(pikhouweel(),VX(1)+KX(0),OY(1)+1,dy=-6); lamp(VX(1)+KX(1)+1,OY(1))  # zaal 1 boven: werkplaats; beneden: pomphuis
    staat(pomp(),*in_(1,0,1,1),2); staat(vaten(),*in_(1,0,2,1),2,dx=-1)
    lamp(VX(1)+KX(0),OY(2)); staat(kast(),*in_(2,0,1,1),2)       # zaal 2 boven: opslag; beneden: het oudste stuk van de mijn
    staat(kratten(),*in_(2,0,4),2); staat(kristal(),*in_(2,0,2,1),2,dx=-2,dy=2)
    for n_,k,m,yb in BOVEN:                                     # wat voor de speler langs getekend wordt, moet ook echt vóór hem staan: nooit op een cel waar hij zelf op de voet van het ding staat (de buitenste 2 px van een cel raken hem niet: stijl van een doorgang)
        for ry,rx in zip(*np.nonzero(m.reshape(H,P,W,P)[...,2:14].any((1,3))&~K.dicht[k])): assert ry<yb,('valt over de speler',n_,int(rx),int(ry))
    D.update(lift_in=(lx,ly),lift_uit=(cx+6,OY(3)+7),leader=(cx,OY(3)+6)); K.gedrag[iy+1,ix]=MBN['MB_SOUTH_ARROW_WARP']
    overlap([p+[('mens',vlak(m[1]*P,m[2]*P-5,16,21)) for m in [*MENSEN,*[('',t['x'],t['y']) for t in TRAINERS]]]+[('mat',vlak(ix*P,iy*P+16,16,16))] for p in PL],MUUR)
    for c in K.g+[q[3] for l in K.ob for q in l]:                # zelfde stof = zelfde tinten: eigen reeksen van voorwerpen naar die van het gebouw, en overal één donkere rand
        if getattr(c,'om',0): continue
        a=c.a; w=a[...,3]>0; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; n=a[...,:3].copy(); c.om=1
        for v,q in STOF.items(): n[(k==v)&w]=q
        a[...,:3]=n
    return K,D
MENSEN=[('gym_guy',VX(1)+4,OY(0)+9,"Welcome, traveler! This Gym is one big hourglass.|Pull a plug, and the sand up here falls to the very same spot one ring down.|A pit gets filled. A path gets buried. And what was sand up here is now a hole.|So look at the road back before you pull. A plug does not go back in.")]
def _tr(z,v,k,c,r,kijk,**kw): return dict(x=VX(v)+KX(k)+c,y=KY(z,k)+r,kijk=kijk,**kw)
# trainers kijken één cel ver: ze lopen dus nooit en zetten niets dicht. ZIEN bewijst dat je er niet omheen kunt.
TRAINERS=[_tr(1,0,5,2,2,'LEFT',naam='Placido',kl='hik',team='GEODUDE 14,HIPPOPOTAS 14',
              intro="Sand is honest. It is either up there or down here. Which one are you?",verlies="Down here, then. That was me.",na="The lever closest to you is not always the one to pull first. I sat in this ring for a whole afternoon."),
          _tr(2,0,3,0,2,'RIGHT',naam='Salome',kl='pic',team='SANDSHREW 14,SILICOBRA 15',
              intro="I came for the salt and stayed for the battles!",verlies="And now I have salt in my eyes.",na="Before you climb up, look across this ring. Something down here is still open. I would keep it that way."),
          _tr(2,1,5,0,2,'UP',naam='Eusebio',kl='rui',team='DRILBUR 15,GRAINGLASS 16',
              intro="Shh! I am listening to the sand. It says you are in trouble!",verlies="It said nothing about me.",na="Count the pits below. Each of them needs its own plug, and one plug up here does more harm than good.")]
KIJK=dict(LEFT=(-1,0),RIGHT=(1,0),UP=(0,-1),DOWN=(0,1))
def controle(K,D):
    """loopt alle standen na op de echte cellen, met trainers en meubels: van elke bereikbare stand is het einde haalbaar. Verlies je een gevecht (of loop je weg), dan begin je bij de mat met het zand zoals het lag;
    de lift bij de ingang brengt je dan naar het begin van de verste zaal. Ook die standen horen erbij."""
    S=D['stoppen']; lad={}; [lad.update({tuple(a):tuple(b),tuple(b):tuple(a)}) for a,b in D['ladders']]; hd={}; lift={tuple(l['plek']):l['zaal'] for l in D['liften']}
    eig=K.eigenaar; n=len(S); zaal={s['n']:s['zaal'] for s in S}; wis=[~sum(1<<i for i in zaal if zaal[i]==z) for z in range(3)]
    for s in S: hd[tuple(s['hendel'])]=s['n']
    mens={(m[1],m[2]) for m in MENSEN}|{(t['x'],t['y']) for t in TRAINERS}; mat=(D['mat'][0],D['mat'][1]); eis=[]
    for y in range(K.H):                                        # per cel: dicht (True/False) of (stop, dicht voor, dicht na)
        eis.append([True if (x,y) in mens else bool(K.dicht[0][y,x]) if eig[y,x]<0 or K.dicht[0][y,x]==K.dicht[2][y,x] else (int(eig[y,x]),bool(K.dicht[0][y,x]),bool(K.dicht[2][y,x])) for x in range(K.W)])
    BU={}
    for y in range(K.H):
        for x in range(K.W):
            if eis[y][x] is True: continue
            BU[x,y]=[(a,b,eis[b][a],hd.get((a,b)),lift.get((a,b)),lad.get((a,b),(a,b))) for a,b in ((x,y+1),(x,y-1),(x+1,y),(x-1,y)) if 0<=a<K.W and 0<=b<K.H and (eis[b][a] is not True or (a,b) in hd or (a,b) in lift)]
    def zoek(weg=(),extra=True):
        """weg = cellen die je niet mag betreden; extra = ook opnieuw binnenkomen met elke stand"""
        start=(mat,0); dist={start:0}; vor={}; rug={}; eind=[]; q=deque([start]); gez={0}
        while q:
            s=q.popleft(); p,m=s; N=[]
            if p==tuple(D['leader']): eind.append(s)
            for a,b,e,h,l,naar in BU[p]:
                if h is not None: m>>h&1 or N.append((p,m|1<<h))
                elif l is not None: N.append((tuple(D['start'][l]),m&wis[l]))
                elif not (e if e is True or e is False else e[1+(m>>e[0]&1)]) and (a,b) not in weg: N.append((naar,m))
            for t in N:
                rug.setdefault(t,[]).append(s)
                if t not in dist: dist[t]=dist[s]+1; vor[t]=s; q.append(t)
                if extra and t[1] not in gez:
                    gez.add(t[1])
                    for u in [(mat,t[1])]+[(tuple(D['start'][z]),t[1]) for z in (1,2)]:
                        if u not in dist: dist[u]=10**6; q.append(u)
        return dist,vor,rug,eind
    dist,vor,rug,eind=zoek(); ok=set(eind); l=list(eind)
    for s in l:
        for t in rug.get(s,[]):
            if t not in ok: ok.add(t); l.append(t)
    vast=len(dist)-len(ok); d2,vor,_,eind=zoek(extra=False); assert eind,'niet oplosbaar'; e=min(eind,key=d2.get); pad=[e]
    while pad[-1] in vor: pad.append(vor[pad[-1]])
    pad=pad[::-1]; trek=[[i for i in range(n) if (b[1]&~a[1])>>i&1][0] for a,b in zip(pad,pad[1:]) if b[1]&~a[1]]
    print('standen',len(dist),'vast',vast,'stappen',d2[e],'stoppen in volgorde',trek)
    if vast: import collections; print(collections.Counter((bin(m),[z for z in range(4) if OY(z)<=y<OY(z)+HZ],x>=O_X-4).__repr__() for (x,y),m in dist if ((x,y),m) not in ok).most_common(12))
    assert vast==0
    for t in TRAINERS:                                          # om geen enkele trainer kun je heen
        c=(t['x']+KIJK[t['kijk']][0],t['y']+KIJK[t['kijk']][1]); assert not zoek({c},False)[3],('ontwijkbaar',t['naam']); print('  trainer',t['naam'],'niet te ontwijken; eerste keer met stoppen',next(([i for i in range(n) if m>>i&1] for p,m in pad if p==c),None))
    return pad,{s[0] for s in dist}
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); pad,ok=controle(K,D); los=[(x,y) for y,x in zip(*np.nonzero(~K.dicht.all(0))) if (x,y) not in ok|{tuple(m[1:3]) for m in MENSEN}|{(t['x'],t['y']) for t in TRAINERS}|{tuple(a) for p in D['ladders'] for a in p}]; assert not los,('open maar onbereikbaar',los)
    if 'snel' in sys.argv:                                      # alleen kijken: zonder omzetting naar tegels
        for k in range(3): [K.g[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
        Image.fromarray(np.vstack([g.a[...,:3] for g in K.g])).save(sys.argv[1]); sys.exit()
    K.bouw(U); D['mensen']=MENSEN; D['trainers']=TRAINERS; im=K.klaar(U,**D,pad=[(a,m) for a,m in pad]).convert('RGB'); im.crop((0,0,W*P,H*P)).resize((W*P*2,H*P*2),0).save(UIT+'zaal.png'); len(sys.argv)>1 and im.save(sys.argv[1])
