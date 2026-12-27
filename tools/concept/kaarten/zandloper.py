"""Gym 1 (Ground, Salterra): De Zandloper. python3 tools/concept/kaarten/zandloper.py [standen.png [snel]]   -> docs/concept/kaarten/gyms/zalen/zandloper/
Eén kaart, twee ringen naast elkaar: boven (links) en beneden (rechts) hebben dezelfde plattegrond. Trek je boven een stop los, dan zakt al het zand op die plek één ring.
Eén regel voor alles: boven gaat het zand één stand omlaag (bult -> vlak -> kuil), beneden één stand omhoog (kuil -> vlak -> bult). Alleen vlak zand is begaanbaar.
De inrichting (een zoutmijn) staat in zandloper_decor.py; overlap() meldt elk paar voorwerpen dat getekende pixels deelt.
De zalen komen uit een zoeker (zandloper_zoek.py) die bewijst dat je nooit vast kunt zitten; `controle()` doet dat hier opnieuw op de echte cellen."""
import sys,os
from collections import deque
from gymzaal import *
from zandloper_decor import *
import binnen as bn
UIT=REPO+'docs/concept/kaarten/gyms/zalen/zandloper/'
POORT=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]               # kamers 0 1 2 / 3 4 5 (rij 0 = noord)
# b/o: poorten boven/beneden: w wand, o open, (stop, vlak-in-welke-stand). boven (p,0): vlak -> kuil, (p,1): bult -> vlak; beneden (p,1): kuil -> vlak, (p,0): vlak -> bult
ZALEN=[dict(b=['o','o',(0,0),'o','o','o','o'],o=['w','w',(0,1),'o','w','w','o'],L={3},H={0:1},Z=set(),start=(1,4),doel=(0,2)),
       dict(b=[(0,0),'w','w','o','w',(1,1),'o'],o=[(0,1),'w','o','o','o',(1,0),'o'],L={3,5},H={0:2,1:2},Z={(1,0),(0,3)},start=(0,5),doel=(1,0)),
       dict(b=['o','o',(2,0),(0,1),(1,0),'w','o'],o=['w','w',(2,1),(0,1),(1,1),'o','o'],L={3},H={0:5,1:2,2:2},Z={(0,3),(1,5)},start=(1,3),doel=(0,0))]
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
def plekken(z,q):
    """vaste plek van ladder, hendels en lift in een kamer. Ladder rechtsboven, lift in een hoek onderaan, twee hendels nooit naast elkaar"""
    uit={}
    for k in q['L']: uit['L',k]=(2,0)
    for k in set(q['H'].values()):
        ps=[p for p,c in q['H'].items() if c==k]
        for p,c in zip(ps,[(1,0)] if k==1 else [(2,0),(0,0)]): uit['H',p]=c
    for v,k in q['Z']: uit['Z',v]=(2,2) if k==5 else (0,2)
    return uit
MAG={('mijnkar','spoor')}                                      # hoort op elkaar: de kar staat op zijn rails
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
    def vlak(X,Y,w,h): m=np.zeros((H*P,W*P),bool); m[Y:Y+h,X:X+w]=True; return m
    def zandbak(k,x,y,st,p,v,wand=False):
        Z=bak(K.g[k],x*P,y*P,st,p,v,ZTEX,wand); x0,x1,y0_,y1=binnen_(x*P,y*P,wand); z=np.zeros((H*P,W*P),bool); z[[q[1] for q in Z],[q[0] for q in Z]]=True
        r_=vlak(x*P,y*P,32,32); r_[y0_:y1+1,x0:x1+1]=False; PL[k]+=[('bakrand',r_)]+[('zand',z)]*bool(Z)      # rand en zand apart: zand mag alleen op het binnenvlak
    def leg(k,o,x,y,dx=0,dy=0,muur=False):
        X=x*P+8-o.w//2+dx; Y=y*P+P+dy-o.h; m=np.zeros((H*P,W*P),bool); b=o.a[max(0,-Y):,:,3]>0; m[max(0,Y):Y+o.h,X:X+o.w]=b; PL[k].append((o.naam,m)); muur or K.ding(k,o,x,y,dx,dy)
    def zet(k,o,x,y,dx=0,dy=0,h=12,muur=False):
        """voorwerp op de onderrand van cel (x,y), met een schaduw van h px diep eronder; muur = hangt aan de wand (achter alles wat staat)"""
        X=x*P+8-o.w//2+dx; yb=y*P+P+dy; m=np.zeros((H*P,W*P),bool)
        if muur: hier=o.a[...,3]>0; m[yb-o.h+2:yb+2,X+2:X+2+o.w]=hier; donker(K.g[k],m); K.g[k].at(o,X,yb-o.h); leg(k,o,x,y,dx,dy,True); return
        leg(k,o,x,y,dx,dy); q=np.flatnonzero(o.a[-10:,:,3].any(0)); m[yb-h:yb+1,X+q[0]+2:X+q[-1]+4]=True; donker(K.g[k],m)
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
                for k in range(3): K.g[k].at(laddergat(),o[0][0]*P,o[0][1]*P); PL[k].append(('luik',vlak(o[0][0]*P,o[0][1]*P,16,16))); zet(k,ladderop(),*o[1],h=3)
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
        c=K.g[k]; X,Y=(cx-2)*P-4,(y0+5)*P; S=STEEN; PL[k].append(('podium',vlak(X+4,Y,80,48))); m=np.zeros((H*P,W*P),bool); m[Y+4:Y+50,X+6:X+88]=True; donker(c,m)
        X+=4
        c.r(X,Y,X+79,Y+47,S[4]); c.r(X+1,Y+1,X+78,Y+35,S[1]); c.r(X+1,Y+1,X+78,Y+2,S[0]); c.r(X+1,Y+36,X+78,Y+46,S[2]); c.r(X+1,Y+36,X+78,Y+36,S[0]); c.r(X+1,Y+44,X+78,Y+46,S[3])
        for i in range(12,78,11): c.r(X+i,Y+38,X+i,Y+46,S[3]); c.r(X+i,Y+1,X+i,Y+4,S[2]); c.r(X+i,Y+32,X+i,Y+35,S[2])
        c.r(X+23,Y+33,X+56,Y+47,S[4])                          # trap van drie treden midden voor het podium
        for j in range(3): c.r(X+24,Y+33+j*5,X+55,Y+35+j*5,S[0] if j else S[1]); c.r(X+24,Y+36+j*5,X+55,Y+37+j*5,S[2]); c.r(X+24,Y+37+j*5,X+55,Y+37+j*5,S[3])
        c.r(X+3,Y+5,X+76,Y+30,ROOD[4]); c.r(X+4,Y+6,X+75,Y+29,AARDE[1]); c.r(X+4,Y+6,X+75,Y+6,AARDE[0]); weave(c,X+4,Y+7,72,ROOD); weave(c,X+4,Y+24,72,ROOD); gymschild(c,X+40,Y+18,AARDE,t_berg,8)
        for x in (cx-6,cx+5):
            zandbak(k,x,y0+2,2,None,False,True); leg(k,straal(24),x,y0+1,8,0); K.dicht[k][y0+2:y0+4,x:x+2]=True
        zet(k,zandloper_(),cx,y0+4,0,-1,h=20); K.dicht[k][y0+2:y0+5,cx-2:cx+3]=True
        # ingang: mat met de geweven band
        X,Y=ix*P,iy*P+16; c.r(X,Y,X+15,Y+15,ROOD[1])
        for j,q in ((0,ROOD[4]),(1,GOUD[1]),(2,GOUD[1]),(3,ROOD[3]),(11,ROOD[3]),(12,GOUD[1]),(13,GOUD[1]),(14,ROOD[3]),(15,ROOD[4])): c.r(X,Y+j,X+15,Y+j,q)
        for i in (3,11): [c.p(X+i+a,Y+7+b,WIT) for a,b in ((0,-2),(-1,-1),(0,-1),(1,-1),(-2,0),(-1,0),(0,0),(1,0),(2,0),(-1,1),(0,1),(1,1),(0,2))]
    for x in (cx-3,cx+3): staat(zuil(),x,y0+5)
    staat(zandlift(),cx+6,y0+7)
    for x,d in ((ix-1,1),(ix+1,-1)): staat(zuil(15,1.5),x,iy-1,dx=d,dy=-2)
    lx,ly=VX(1)+KX(3),OY(0)+7; staat(zandlift(),lx,ly)
    # ---- waar de mijn voor dient: per ring een of twee hoekjes
    def aan(o,x,y,dx=0,dy=0): [zet(k,o,x,y,dx,dy,muur=True) for k in range(3)]
    bx,ox=VX(1),VX(0); y=OY(0)                                  # zaal 0 boven: weegkamer en verzending
    staat(weegtafel(),bx+12,y+2,2); staat(zakken(),bx+12,y+9,2); lamp(bx+2,y)
    for k in range(3):                                          # zaal 0 beneden: de mijngang, alleen te zien
        zet(k,mijngang(),ox+4,y+1,dx=8,muur=True); K.g[k].at(spoor(3),(ox+5)*P-14,(y+2)*P); PL[k].append(('spoor',vlak((ox+5)*P-14,(y+2)*P,28,48)))
    K.dicht[:,y+2:y+5,ox+1:ox+9]=True; staat(kristal(),ox+1,y+3,2,dx=2); staat(kristal(),ox+7,y+3,2,dx=-2); staat(mijnkar(),ox+4,y+4,2,dy=-10)
    y=OY(1)                                                     # zaal 1 boven: werkplaats; beneden: pomphuis
    staat(werkbank(),bx+7,y+2,2); aan(pikhouweel(),bx+6,y+1,dy=-6)
    staat(pomp(),ox+7,y+2,2); lamp(ox+2,y); staat(vaten(),ox+12,y+2,2,dx=-2)
    y=OY(2)                                                     # zaal 2 boven: opslag; beneden: het oudste stuk van de mijn
    staat(kast(),bx+2,y+2,2); staat(kratten(),bx+6,y+2,3)
    lamp(ox+7,y); staat(kristal(),ox+12,y+2,2,dx=-2,dy=2)
    D.update(lift_in=(lx,ly),lift_uit=(cx+6,y0+7) if 0 else (cx+6,OY(3)+7),leader=(cx,OY(3)+6)); K.gedrag[iy+1,ix]=MBN['MB_SOUTH_ARROW_WARP']
    overlap([p+[('mens',vlak(m[1]*P,m[2]*P-5,16,21)) for m in MENSEN]+[('mat',vlak(ix*P,iy*P+16,16,16))] for p in PL],MUUR)
    for c in K.g+[q[3] for l in K.ob for q in l]:                # zelfde stof = zelfde tinten: eigen reeksen van voorwerpen naar die van het gebouw, en overal één donkere rand
        if getattr(c,'om',0): continue
        a=c.a; w=a[...,3]>0; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; n=a[...,:3].copy(); c.om=1
        for v,q in STOF.items(): n[(k==v)&w]=q
        a[...,:3]=n
    return K,D
MENSEN=[('gym_guy',VX(1)+9,OY(0)+8,"Welcome, traveler! This Gym is one big hourglass.|Pull a plug, and the sand up here falls to the very same spot one ring down.|A pit gets filled. A path gets buried. And what was sand up here is now a hole."),
        ('hiker',VX(1)+13,OY(1)+4,"Sand is honest. It is either up here or down there. It has never once been in between.")]
def controle(K,D):
    """loopt alle standen na op de echte cellen: van elke bereikbare stand is het einde haalbaar"""
    S=D['stoppen']; lad={}; [lad.update({tuple(a):tuple(b),tuple(b):tuple(a)}) for a,b in D['ladders']]; hd={}; lift={tuple(l['plek']):l['zaal'] for l in D['liften']}
    base=K.dicht[0]; eig=K.eigenaar; n=len(S); zaal={s['n']:s['zaal'] for s in S}
    for s in S: hd[tuple(s['hendel'])]=s['n']
    base=base.copy(); mens={(m[1],m[2]) for m in MENSEN}
    def dicht(x,y,m): e=eig[y,x]; return (x,y) in mens or K.dicht[2 if e>=0 and m>>e&1 else 0][y,x]
    start=((D['mat'][0],D['mat'][1]),0); dist={start:0}; vor={}; q=deque([start]); rug={}; eind=[]
    while q:
        s=q.popleft(); (x,y),m=s; N=[]
        if (x,y)==tuple(D['leader']): eind.append(s)
        for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
            a,b=x+dx,y+dy
            if not(0<=a<K.W and 0<=b<K.H): continue
            if (a,b) in hd and not m>>hd[a,b]&1: N.append(((x,y),m|1<<hd[a,b]))
            if (a,b) in lift: z=lift[a,b]; N.append((tuple(D['start'][z]),m&~sum(1<<i for i in zaal if zaal[i]==z)))
            if not dicht(a,b,m): N.append((lad.get((a,b),(a,b)),m))
        for t in N:
            rug.setdefault(t,[]).append(s)
            if t not in dist: dist[t]=dist[s]+1; vor[t]=s; q.append(t)
    ok=set(eind); l=list(eind)
    for s in l:
        for t in rug.get(s,[]):
            if t not in ok: ok.add(t); l.append(t)
    assert eind,'niet oplosbaar'; e=min(eind,key=dist.get); pad=[e]
    while pad[-1] in vor: pad.append(vor[pad[-1]])
    pad=pad[::-1]; vast=len(dist)-len(ok); trek=[[i for i in range(n) if (b[1]&~a[1])>>i&1][0] for a,b in zip(pad,pad[1:]) if b[1]&~a[1]]
    print('standen',len(dist),'vast',vast,'stappen',dist[e],'stoppen in volgorde',trek); 
    if vast: import collections; print(collections.Counter((m,[z for z in range(4) if OY(z)<=y<OY(z)+HZ],x>=O_X-4).__repr__() for (x,y),m in dist if ((x,y),m) not in ok).most_common(12))
    assert vast==0; return pad,{s[0] for s in dist}
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); pad,ok=controle(K,D); los=[(x,y) for y,x in zip(*np.nonzero(~K.dicht.all(0))) if (x,y) not in ok|{tuple(m[1:3]) for m in MENSEN}|{tuple(a) for p in D['ladders'] for a in p}]; assert not los,('open maar onbereikbaar',los)
    if 'snel' in sys.argv:                                      # alleen kijken: zonder omzetting naar tegels
        for k in range(3): [K.g[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
        Image.fromarray(np.vstack([g.a[...,:3] for g in K.g])).save(sys.argv[1]); sys.exit()
    K.bouw(U); D['mensen']=MENSEN; im=K.klaar(U,**D,pad=[(a,m) for a,m in pad]).convert('RGB'); im.crop((0,0,W*P,H*P)).resize((W*P*2,H*P*2),0).save(UIT+'zaal.png'); len(sys.argv)>1 and im.save(sys.argv[1])
