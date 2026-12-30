"""Terrein in de eigen Sielo-stijl, gemaakt voor de GBA: herhalende texturen, randen die alleen van buurcellen afhangen,
objecten op een 8px-raster en een aparte grond- en bovenlaag (zie gba.py)."""
from centers2 import *
import gba
ROEST=hx('f8c090','d08050','a05840','703c40','382438'); CACT=hx('d8f098','98c860','589850','387050','203848')
P=16
SPEL=False                              # True = voor in de game: deuren midden op een cel, items en gedrag apart onthouden (zie spel.py)
def sh(a,dy,dx,fill=False):
    o=np.full(a.shape,fill); H_,W_=a.shape
    o[max(0,dy):H_+min(0,dy),max(0,dx):W_+min(0,dx)]=a[max(0,-dy):H_-max(0,dy),max(0,-dx):W_-max(0,dx)]; return o
def erod(m,d):
    o=m.copy()
    for _ in range(d):
        q=np.pad(o,1,mode='edge'); o=q[1:-1,1:-1]&q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]
    return o
def edge(m,d): return m&~erod(m,d)
def rond(m,r=7):
    b=np.pad(np.kron(m,np.ones((P,P))),r,mode='edge')
    for ax in (0,1):
        cs=np.cumsum(np.insert(b,0,0,axis=ax),axis=ax); n=2*r+1; b=((cs[n:]-cs[:-n]) if ax==0 else (cs[:,n:]-cs[:,:-n]))/n
    return b>.5
def voronoi(w,h,n,seed,rek=1.4,iso=None):
    """naadloze cellen (torus): geeft celnummer per pixel"""
    r=random.Random(seed); pts=[]
    while len(pts)<n:
        best=max(((r.random()*w,r.random()*h) for _ in range(12)),key=lambda q:min((min(abs(q[0]-a),w-abs(q[0]-a))**2+(rek*min(abs(q[1]-b),h-abs(q[1]-b)))**2 for a,b in pts),default=1e9)); pts.append(best)
    yy,xx=np.mgrid[0:h,0:w]; D=[]
    for a,b in pts: dx=np.abs(xx-a); dy=np.abs(yy-b); D.append(np.minimum(dx,w-dx)**2+(rek*np.minimum(dy,h-dy))**2)
    return np.argmin(D,0),pts
def pircatex(w=64,h=32,n=30,seed=4):
    """ruw stapelwerk als naadloze tegel: licht linksboven, donkere voeg rechtsonder; waarden 0..4"""
    q,_=voronoi(w,h,n,seed,1.5); r=random.Random(seed); b=np.array([r.choice((1,1,1,2,2,0)) for _ in range(n)])[q]
    R=np.roll; rechts=(R(q,-1,1)!=q); onder=(R(q,-1,0)!=q); links=(R(q,1,1)!=q); boven=(R(q,1,0)!=q); t=b.copy()
    t[(links|boven)]=np.maximum(0,b-1)[links|boven]; b2=(R(rechts|onder,-1,1)|R(rechts|onder,-1,0)); t[b2]=np.minimum(3,b+1)[b2]; t[rechts|onder]=4; return t
PIRCA=pircatex(32,32,15,4); ROTS=pircatex(32,32,7,9)
MOT=(((1,4,2),(2,3,2),(2,2,2),(3,4,2),(4,3,2),(4,2,2),(3,3,0)),((2,5,2),(3,4,2),(4,5,2),(5,4,2),(6,5,2),(3,3,0),(5,3,0)),((1,2,2),(2,1,2),(3,2,2),(5,6,2),(6,5,2)),((2,3,0),(3,3,0),(4,3,0),(3,2,0),(3,4,2),(4,4,2)),((4,1,2),(4,2,2),(5,3,2),(1,6,2),(2,5,2),(2,6,0)))
def grond(seed,n=7,spik=4):
    """grond met structuur: in elke 8px-tegel een plukje, spriet of lichtvlek (32 px periode)"""
    t=np.ones((32,32),int); r=random.Random(seed*7+1); so=[0,1,2,3,4]*4; r.shuffle(so)
    for q in range(16):
        X,Y=q%4*8,q//4*8; dx,dy=r.randrange(2),r.randrange(-1,2)
        for x,y,z in MOT[so[q]]: t[Y+min(7,max(0,y+dy)),X+min(7,x+dx)]=z
        if r.random()<.5: a,b=r.randrange(7),r.randrange(8); t[Y+b,X+a]=t[Y+b,X+a+1]=0 if q%2 else 2
    return t
def aarde():
    """aangestampte aarde met steentjes en sporen (16 px periode)"""
    t=np.ones((16,16),int)
    for x,y,b in ((1,2,3),(9,1,4),(5,6,3),(12,8,3),(2,11,4),(9,13,3)): t[y,x:x+b]=2
    for x,y in ((1,1),(2,1),(10,0),(11,0),(5,5),(13,7),(3,10),(4,10),(10,12),(7,3),(14,4),(0,7),(7,9),(15,14)): t[y,x]=0
    for x,y in ((3,3),(12,2),(14,9),(5,12)): t[y,x]=2
    return t
def golven(klein=False):
    """water, 64x32: ribbels van drie maten in losse groepjes met open plekken ertussen (28 dec; was één streepje op een raster)"""
    B=32 if klein else 64; t=np.full((32,B),2)
    def boog(x,y,L):                                           # lage golf: lichte kam, donkere schaduw eronder
        for i in range(L):
            h=(i in(0,1,L-2,L-1))+(L>9 and i in(2,L-3)); t[(y+h)%32,(x+i)%B]=1
            if 1<i<L-1: t[(y+h+1)%32,(x+i)%B]=3
    for x,y,L in ((3,3,13),(12,7,7),(40,4,8),(25,12,15),(35,16,6),(50,14,11),(6,19,8),(17,24,12),(43,24,14),(54,28,6),(60,8,7)) if not klein else ((3,3,11),(18,9,7),(8,17,8),(20,24,12)): boog(x,y,L)
    return t
class Kaart:
    def __init__(s,W,H,naam):
        s.W,s.H,s.naam=W,H,naam; s.pw,s.ph=W*P,H*P; s.g=C(s.pw,s.ph); s.b=C(s.pw,s.ph); s.a=s.g.a; s.yy,s.xx=np.mgrid[0:s.ph,0:s.pw]
        s.ob=[]; s.dicht=np.zeros((H,W),bool); s.over=np.zeros((H,W),bool); s.bezet=np.zeros((H,W),bool); s.npc=[]; s.ramps=[]; s.niv=np.zeros((H,W),int); s.trap=np.zeros((H,W),bool); s.deuren=[]; s.vul=[]; s.motief=[]; s.padcel=np.zeros((H,W),bool); s.nat=np.zeros((H*P,W*P),bool); s.grascel=np.zeros((H,W),bool); s.items=[]; s.borden=[]; s.wand=np.zeros((H,W),bool); s.grassoort=np.zeros((H,W),int)
    def m(s,*rs):
        m=np.zeros((s.H,s.W),bool)
        for x0,y0,x1,y1 in rs: m[max(0,y0):y1+1,max(0,x0):x1+1]=True
        return m
    def zet(s,m,c): s.a[m,:3]=c; s.a[m,3]=255
    def donker(s,m,n=1,ramps=None):
        """één tint donkerder binnen elke grondramp; de textuur valt in de schaduw weg (scheelt veel tegels)"""
        ry,rx=np.flatnonzero(m.any(1)),np.flatnonzero(m.any(0))
        if not len(ry): return
        z=(slice(ry[0],ry[-1]+1),slice(rx[0],rx[-1]+1)); m=m[z]                     # alleen het stukje rond het object: scheelt minuten bij honderden rotsen
        a=s.a[z].astype(int); k=(a[...,0]<<16)|(a[...,1]<<8)|a[...,2]
        for _ in range(n):
            nk=k.copy()
            for R in (ramps or s.ramps):
                for i in range(4): v=R[i]; w=R[i+1 if s.zacht(R) and i else 2 if i<2 else 3]; nk[m&(k==(v[0]<<16|v[1]<<8|v[2]))]=w[0]<<16|w[1]<<8|w[2]
            k=nk
        q=s.a[z]; q[...,0],q[...,1],q[...,2]=k>>16,(k>>8)&255,k&255
    def zacht(s,R): return R in (PAD,) or R in getattr(s,'blokramps',[])
    def textuur(s,m,t,R,basis=1):
        """vlak nu, textuur pas na de schaduwen (zie leg): alleen in 8px-tegels die helemaal leeg zijn gebleven"""
        s.zet(m,R[basis])
        if not any(q[0]==R[basis] for q in s.vul): s.vul.append((R[basis],t,R))
    def vulop(s):
        a=s.a; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]
        for kl,o,plekken in s.motief:                          # losse motieven, alleen waar ze helemaal passen
            kk=kl[0]<<16|kl[1]<<8|kl[2]
            for x,y in plekken:
                h,w=o.h,o.w
                if 0<=x and 0<=y and y+h<=s.ph and x+w<=s.pw and (k[y:y+h,x:x+w]==kk).all(): q=o.a[...,3]>0; a[y:y+h,x:x+w][q]=o.a[q]; k[y:y+h,x:x+w]=-1
        T=k.reshape(s.H*2,8,s.W*2,8).transpose(0,2,1,3); zuinig=getattr(s,'zuinig',False)
        if zuinig:                                              # textuur alleen in hele lege cellen: randen en voorwerpen houden één fase (scheelt veel metatiles)
            C_=k.reshape(s.H,16,s.W,16).transpose(0,2,1,3); vrij=np.ones((s.H,s.W),bool)
            for vb,x,y,o,sc in s.ob: vrij[max(0,y//16):max(0,(y+o.h-1)//16+1),max(0,x//16):max(0,(x+o.w-1)//16+1)]=False
        for kl,t,R in s.vul:
            kk=kl[0]<<16|kl[1]<<8|kl[2]; pad_=zuinig and any(R is q for q in getattr(s,'padramp',[]))
            if pad_ and t.shape==(32,32): t=t[:16,:16]
            vol=np.kron((C_==kk).all((-1,-2))&vrij,np.ones((16,16),bool)) if zuinig and not pad_ else np.kron((T==kk).all((-1,-2)),np.ones((8,8),bool)); h,w=t.shape; v=t[s.yy%h,s.xx%w]
            for i in np.unique(v): s.zet(vol&(v==i),R[i])
            if zuinig and any(R is q for q in getattr(s,'kwart',[])):   # randcellen en cellen met een voorwerp: patroon van één cel, dus geen extra metatiles
                k2=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; T2=k2.reshape(s.H*2,8,s.W*2,8).transpose(0,2,1,3); r_=np.kron((T2==kk).all((-1,-2)),np.ones((8,8),bool)); v=t[s.yy%16,s.xx%16]
                for i in np.unique(v): s.zet(r_&(v==i),R[i])
    def tegel(s,m,t,R):
        """naadloze indextegel in masker m"""
        h,w=t.shape; v=t[s.yy%h,s.xx%w]
        for i in np.unique(v): s.zet(m&(v==i),R[i])
    def gras(s,m,R,n=7,seed=8,per=32,spik=4):
        t=np.ones((per,per),int); r=random.Random(seed); vak=[(i,j) for i in range(per//8) for j in range(per//8)]; r.shuffle(vak)
        for q in range(n):                                      # elk plukje valt heel binnen één 8px-tegel, drie soorten
            x,y=vak[q][0]*8+1,vak[q][1]*8+2; so=q%3
            for dx,dy,z in (((0,1,2),(1,2,2),(2,1,2),(3,0,2),(1,1,0)),((1,1,2),(2,2,2),(3,2,2),(4,1,2),(5,0,2),(2,1,0)),((0,3,2),(1,2,2),(4,0,2),(5,1,2)))[so]: t[y+dy,x+dx]=z
        for q in range(n,min(len(vak),n+spik)): x,y=vak[q][0]*8+3,vak[q][1]*8+3; t[y,x]=t[y,x+1]=0
        if getattr(s,'zuinig',False) and spik: t=grond(seed,n,spik); s.kwart=getattr(s,'kwart',[])+[R]
        s.textuur(m,t,R)
    def pad(s,cel,R=PAD,G=GRAS,soort='keien',r=7):
        pm=rond(cel,r); xx,yy=s.xx,s.yy; s.padcel|=cel
        if soort in ('keien','keienvol'):
            y_,x_=np.mgrid[0:32,0:32]; row=y_//8; ox=x_+(row%2)*8; i,j=ox%16,y_%8; t=np.where((((ox//16)%2)*3+(row%4)*2)%5==0,2,1); t[(j==0)|(i==0)]=0; t[(j==7)|(i==15)]=3
            for q in ((0,0),(14,0),(0,6),(14,6)): t[(i==q[0])&(j==q[1])]=3
        elif soort in ('inca','incavlak'): t=INCATEX
        else:                                   # aangestampte aarde
            t=np.ones((32,32),int); rr=random.Random(5)
            for _ in range(9): x,y=rr.randrange(31),rr.randrange(1,32); t[y,x]=t[y,x+1]=2; t[y-1,x]=0
        if getattr(s,'zuinig',False) and soort=='aarde': t=aarde()
        if getattr(s,'zuinig',False) and soort=='keienvol': t=t[:16,:16]
        s.tegel(pm,t,R) if soort in ('inca','keienvol') else s.textuur(pm,t,R)
        s.zet(pm&edge(pm,3),R[1]); s.zet(pm&edge(pm,1),R[3 if soort!='aarde' else 2])
        kr=(sh(pm,1,0)|sh(pm,-1,0)|sh(pm,0,1)|sh(pm,0,-1))&~pm; s.zet(kr&(((xx+yy)%4)>0),G[2]); return pm
    def water(s,m,W,oever=True,diep=9,golf=None):
        s.nat|=m; t=np.full((32,32),2); yy,xx=np.mgrid[0:32,0:32]
        if golf is None: t=golven(getattr(s,'kleingolf',False))
        for k,(px,py,L) in enumerate(golf or ()):
            u=(xx-px)%32; v=(yy-py-(u//4==1))%32; t[(v==0)&(u<L)]=1; t[(v==1)&(u>1)&(u<L-1)]=3
        s.textuur(m,t,W,2)
        if oever=='strand':                                     # strand: het water loopt uit met een schuimrand in plaats van een donkere kade
            v=((s.xx%16-8)**2)//22; d=np.full(m.shape,99); u=m
            for q in range(1,15): e=erod(m,q); d[u&~e]=q; u=e
            d=d+v; s.zet(m&(d<=13),W[1]); s.zet(m&(d>=10)&(d<=11),W[0]); s.zet(m&(d<=4),W[0]); return
        if oever:
            top=m&~sh(m,diep,0,True); s.zet(top,W[4]); s.zet(m&~top&~sh(m,diep+3,0,True),W[3]); s.zet(m&edge(m,3)&~top,W[1]); s.zet(m&edge(m,1)&~top,W[0])
    def klif(s,k,R,tex,G,h=32,deksteen=False,gras=True,rand=True,vol=False,topcel=None):
        """k: celmasker van het hoge vlak inclusief twee rijen wand; muur volgt de bocht van de rand"""
        n=h//16; top=rond(np.vstack([k[n:],np.repeat(k[-1:]&k[-n-1:-n],n,0) if vol else np.zeros((n,s.W),bool)])) if n<s.H else k
        if topcel is not None: top=rond(topcel)
        u=top.copy(); dep=np.zeros((s.ph,s.pw),int)
        for d in range(1,h+1): q=sh(top,d,0); nw=q&~u; dep[nw]=d; u|=q
        w=u&~top; s.donker((sh(u,0,4)|sh(u,3,2)|sh(u,3,3)|sh(u,2,0)|sh(u,4,0))&~u,1)
        th,tw=tex.shape; t=(tex[s.yy%th,s.xx%tw] if getattr(s,'vastrots',False) else tex[(dep-1)%th,s.xx%tw]).copy();   # vastrots: stenen vast op het raster, alleen de randen kosten nog eigen tegels
        t[(dep>=h-5)&(t<4)]+=1; t[(dep<=(9 if deksteen else 3))&(dep>(5 if deksteen else 0))&(t<4)]+=1
        for i in range(5): s.zet(w&(t==i),R[i])
        s.zet(w&(sh(~u,0,1)|sh(~u,0,-1)|sh(~u,-1,0)),R[4])
        if deksteen:                                         # ongelijke lichte dekstenen
            x=s.xx%32; b=np.isin(x,(6,13,21,31));
            for i,c_ in ((1,0),(2,0),(3,1),(4,2),(5,4)): s.zet(w&(dep==i),R[c_])
            s.zet(w&(dep<5)&b,R[3])
        if gras:
            hang=np.array([3,5,7,5,4,6,8,6,6,8,6,4,5,7,5,3] if getattr(s,'vastrots',False) else [3,5,7,6,4,3,5,8,9,6,4,3,4,6,5,3])[s.xx%16]-(3 if deksteen else 0); pl=np.ones_like(w) if not deksteen else np.isin(s.xx//16%5,(1,3))
            s.zet(w&pl&(dep<hang),G[2]); s.zet(w&pl&(dep<hang-2)&((s.xx%8%7==2) if getattr(s,'vastrots',False) else (s.xx%3==0)),G[1]); s.zet(w&pl&(dep==hang),G[4]); foot=w&(dep>=h-2)&((np.minimum(s.xx%16,15-s.xx%16)//2%2==0) if getattr(s,'vastrots',False) else (((s.xx*5+s.yy)%getattr(s,'voet',7))<4)); s.zet(foot,G[3])
        if rand:
            r1=top&edge(top,1); s.zet(top&edge(top,3)&~s.vrij(),G[0]); out=~u&(sh(top,0,1)|sh(top,0,-1)|sh(top,-1,0)|sh(top,1,0)); s.zet(out,G[4])
        kk=np.zeros_like(k);
        for y in range(s.H):
            for x in range(s.W): kk[y,x]=k[y,x] and any((not vol) if y+q>=s.H else not k[y+q,x] for q in range(1,n+1))
        s.dicht|=kk; s.wand|=kk; s.niv+=(k&~kk).astype(int); return u,top
    def vrij(s): return getattr(s,'_vrij',np.zeros((s.ph,s.pw),bool))
    def stairs(s,x,y,n=2,R=STEEN,h=2,wang=True):
        X,Y=x*P,y*P; L=n*P; H=h*P
        for q in range(-3,H+2): k=(q+3)%7; s.g.r(X+3,Y+q,X+L-4,Y+q,[R[0],R[0],R[1],R[1],R[2],R[2],R[4]][k])
        for sx in (X-1,X+L-4):
            s.g.r(sx,Y-6,sx+4,Y+H+1,R[4]); s.g.r(sx+1,Y-5,sx+3,Y+H,R[2]); s.g.r(sx+1,Y-5,sx+3,Y+1,R[0]); s.g.r(sx+1,Y+2,sx+1,Y+H,R[1])
        s.trap[y:y+h,x:x+n]=True; s.dicht[y:y+h,x:x+n]=False; s.bezet[y-1:y+h+1,x:x+n]=True
    # ---- objecten
    def zetob(s,o,cx,cy,schaduw='gebouw',dicht=None,dx=0,dy=0,deur=None,voor=None):
        """o met de onderrand op de onderrand van cel cy, linkerrand op cel cx (+dx,dy in veelvouden van 8)"""
        soort=getattr(o,'soort',None); dx+=getattr(o,'dx',0)
        if SPEL and soort=='item': s.items.append((cx,cy)); s.bezet[cy,cx]=True; return      # wordt een echt object
        if soort=='bord': s.borden.append((cx,cy))
        if SPEL and deur is not None: dx=round(((deur-cx)*P+8-o.w/2)/8)*8
        x,y=cx*P+dx,(cy+1)*P+dy-o.h; s.ob.append(((cy+1)*P+dy if voor is None else voor,x,y,o,schaduw))
        if dicht: a,b=dicht; X0,X1=max(0,(x+o.w//2)//P-a//2),0; s.dicht[max(0,cy-b+1):cy+1,cx:cx+a]=True
        if dicht and dicht[1]>2:                                # gebouw: alleen de bovenste rij per kolom is 'erachter langs' (als Emerald); dieper verdwijnt de speler
            for X in range(x//P,(x+o.w-1)//P+1):
                gezien=False
                for Y in range(y//P,cy+1):
                    c=o.a[max(0,Y*P-y):max(0,Y*P+P-y),max(0,X*P-x):max(0,X*P+P-x),3]; vol=(c>0).sum()>=P*P*.35
                    if vol and gezien and 0<=Y<s.H and 0<=X<s.W: s.dicht[Y,X]=True
                    gezien|=(c>0).sum()>=P*P*.12
        if deur is not None: s.deuren.append((deur,cy+1))
        al=o.a[...,3]>0
        for j in range(0,o.h,8):
            for i in range(0,o.w,8):
                if al[j:j+8,i:i+8].any():
                    Y,X=(y+j)//P,(x+i)//P
                    if 0<=Y<s.H and 0<=X<s.W: s.bezet[Y,X]=True
    def mensen(s,k,x,y,ri=0): s.npc.append((k,x,y,ri))
    def leg(s):
        for vb,x,y,o,sc in sorted(s.ob,key=lambda t:t[0]):
            al=o.a[...,3]>0; m=np.zeros((s.ph+64,s.pw+64),bool); ys=np.flatnonzero(al.any(1)); on=ys[-1]
            def plak(q,dy,dx):
                Y,X=y+dy+32,x+dx+32; h,w=q.shape; a,b=max(0,-Y),max(0,-X); r=m[Y+a:Y+h,X+b:X+w]; r|=q[a:a+r.shape[0],b:b+r.shape[1]]
            if sc=='palen':                                     # twee losse palen (slinger): alleen naast elke paal een schaduw
                for x1 in (x+7,x+o.w-1): O=(y+on+4)//8*8+4; E=(x1+6)//4*4; m[32+O-28:32+O,32+x1-2:32+E]=True
                s.donker(m[32:-32,32:-32],1); continue
            if sc=='gebouw':                                    # vaste schaduwvorm: weinig verschillende tegels
                xs=np.flatnonzero(al[max(0,on-20):on+1].any(0)); x0,x1=x+xs[0],x+xs[-1]; yb=y+on
                if getattr(s,'vastrots',False):                 # schaduw op het 8px-raster: elk voorwerp gebruikt dezelfde paar tegels
                    E=(x1+6)//4*4; O=(yb+4)//8*8+4; T_=O-28; A=(x0+11)//8*8
                    for q in range(A,E): m[32+(T_+max(0,q-E+5) if q>x1 else O-12):32+O-(q>=E-2)-(q>=E-1),32+q]=True
                    s.donker(m[32:-32,32:-32],1); continue
                for d in range(1,7): m[32+yb-22+d:32+yb+4-(d>4),32+x1+d]=True
                m[32+yb-6:32+yb+4,32+x0+6:32+x1+1]=True
            elif sc=='rond':
                r=o.w*.36; cx,cy=x+o.w/2+3,y+on-1; m[32:-32,32:-32]|=((s.xx-cx)/r)**2+((s.yy-cy)/(max(4,r*.38)))**2<=1
            if sc: s.donker(m[32:-32,32:-32]&~s.nat,1)          # nooit op water: daar wordt een schaduw een hard blauw vlak
        s.vulop()
        for vb,x,y,o,sc in sorted(s.ob,key=lambda t:t[0]):
            a,b=max(0,-y),max(0,-x); r=s.b.a[max(0,y):y+o.h,max(0,x):x+o.w]; q=o.a[a:a+r.shape[0],b:b+r.shape[1]]; k=q[...,3]>0; r[k]=q[k]
        bv=(s.b.a[...,3]>0);
        for Y in range(s.H):
            for X in range(s.W): s.over[Y,X]=bv[Y*P:Y*P+P,X*P:X*P+P].any() and not s.dicht[Y,X] and not (SPEL and s.grascel[Y,X])
    def klaar(s,uit,log=print):
        s.leg(); r=gba.compileer(s.g.a,s.b.a,uit,s.naam,s.over,log); el=np.where(s.trap,0,3+2*np.clip(s.niv,0,5)); (s.dicht.astype('<u2')<<10|el.astype('<u2')<<12).tofile(uit+'/botsing.bin'); beeld,boven=gba.render(uit)
        orig=s.g.a.copy(); k=s.b.a[...,3]>0; orig[k]=s.b.a[k]; e=np.abs(beeld.astype(int)-(orig[...,:3]&0xF8)).sum(2); r['pixels_anders']=round(float((e>0).mean()*100),2); r['pixels_zichtbaar']=round(float((e>40).mean()*100),2)
        v=C(s.pw,s.ph); v.a[...,:3]=beeld; v.a[...,3]=255
        import json; mon=[(k[8:],x,y,ri) for k,x,y,ri in s.npc if k.startswith('pokemon/')]; json.dump(mon,open(uit+'/pokemon.json','w'))
        for k,x,y,ri in sorted(s.npc,key=lambda q:q[2]):
            q=persoon(k,ri); X,Y=x*P-(q.w-16)//2,y*P-16
            for j in range(32):
                for i in range(q.w):
                    if q.a[j,i,3] and 0<=Y+j<s.ph and 0<=X+i<s.pw and not boven[Y+j,X+i]: v.p(X+i,Y+j,tuple(int(z) for z in q.a[j,i,:3]))
        log('  anders dan de tekening: %.2f%% van de pixels, duidelijk zichtbaar %.2f%%'%(r['pixels_anders'],r['pixels_zichtbaar'])); return v,r
    def bereik(s,start):
        """welke cellen haalt de speler? niveauwissel alleen via een trap, trap alleen van boven/onder"""
        st=[start]; zien={start}
        while st:
            x,y=st.pop()
            for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if q in zien or not(0<=q[0]<s.W and 0<=q[1]<s.H) or s.dicht[q[1],q[0]]: continue
                t0,t1=s.trap[y,x],s.trap[q[1],q[0]]
                if not(t0 or t1) and s.niv[y,x]!=s.niv[q[1],q[0]]: continue
                if (t0!=t1) and q[1]==y: continue
                zien.add(q); st.append(q)
        return zien
def persoon(k,ri=0):
    if k.startswith('pokemon/'):                                # overworldsprite van een Pokémon; ri: 0 onder, 1 boven, 2 links, 3 rechts
        a=np.array(Image.open(REPO+f'graphics/{k}/overworld.png'))[:32,min(ri,2)*64:min(ri,2)*64+32]; p=[tuple(map(int,l.split())) for l in open(REPO+f'graphics/{k}/overworld_normal.pal').read().split('\n')[3:19]]; c=C(32,32)
        if ri==3: a=a[:,::-1]
        for y in range(32):
            for x in range(32):
                if a[y,x]: c.p(x,y,p[a[y,x]])
        return c
    im=Image.open(REPO+f'graphics/object_events/pics/people/{k}.png'); a=np.array(im)[:32,ri*16:ri*16+16]; p=np.array(im.getpalette()).reshape(-1,3); c=C(16,32)
    if a.shape[0]<32: a=np.vstack([np.zeros((32-a.shape[0],16),a.dtype),a])
    for y in range(32):
        for x in range(a.shape[1]):
            if a[y,x]: c.p(x,y,tuple(int(v) for v in p[a[y,x]]))
    return c
def _inca():
    """grote platte stenen, naadloos 32x32"""
    q,_=voronoi(32,32,8,3,1.0); R=np.roll; t=np.ones((32,32),int); r=random.Random(2); b=np.array([r.choice((1,1,2)) for _ in range(8)])[q]; t=b
    t=np.where((R(q,1,0)!=q)|(R(q,1,1)!=q),0,t); return np.where((R(q,-1,0)!=q)|(R(q,-1,1)!=q),3,t)
INCATEX=_inca()
