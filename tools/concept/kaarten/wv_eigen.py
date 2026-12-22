"""Watervalstad in de eigen stijl; alles op een 16px-raster zodat het in tegels te knippen is."""
from eigen import *
from watervalstad import *
from ref import R as REPO
P=16
def rond(m,r=7):
    """celmasker -> pixels met afgeronde hoeken (alleen afhankelijk van buurcellen)"""
    b=np.pad(np.kron(m,np.ones((P,P))),r,mode='edge'); 
    for ax in (0,1):
        cs=np.cumsum(np.insert(b,0,0,axis=ax),axis=ax); n=2*r+1
        b=(cs[n:]-cs[:-n]) if ax==0 else (cs[:,n:]-cs[:,:-n]); b=b/n
    return b>.5
def sh(a,dy,dx,fill=False):
    o=np.full(a.shape,fill); H_,W_=a.shape
    o[max(0,dy):H_+min(0,dy),max(0,dx):W_+min(0,dx)]=a[max(0,-dy):H_-max(0,dy),max(0,-dx):W_-max(0,dx)]; return o
def edge(m,d):
    o=m.copy()
    for _ in range(d):
        q=np.pad(o,1,mode='edge'); o=q[1:-1,1:-1]&q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]
    return m&~o
def bouw(obj=True):
    PH,PW=H*P,W*P; c=C(PW,PH); a=c.a; yy,xx=np.mgrid[0:PH,0:PW]
    def zet(m,col): a[m,:3]=col; a[m,3]=255
    # gras: basis, plukjes en bloemetjes op een 64px-herhaling
    zet(np.ones((PH,PW),bool),GRAS[1]); rr=random.Random(8); t=C(64,64)
    for _ in range(26):
        x,y=rr.randrange(64),rr.randrange(64)
        for dx,dy,q in ((0,1,2),(1,2,2),(2,1,2),(3,0,2),(1,1,0),(-1,0,2)): t.a[(y+dy)%64,(x+dx)%64]=(*GRAS[q],255)
    for _ in range(16):
        x,y=rr.randrange(64),rr.randrange(64); t.a[y,x]=t.a[y,(x+1)%64]=(*GRAS[0],255)
    T=np.tile(t.a,(PH//64+1,PW//64+1,1))[:PH,:PW]; g=T[...,3]>0; a[g]=T[g]
    gras=a.copy()
    # water
    wm=rond(WATER|FALL); W1=hx('d8fff8','88e8e8','40c0d8','2890c0','285898')
    def water(m,sel):
        zet(sel,W1[2]); 
        for k,(px,py,L) in enumerate(((3,4,9),(19,10,7),(9,19,11),(26,25,6),(2,28,5))):
            u=(xx-px)%32; v=(yy-py-(u//4==1)*1)%32; zet(sel&(v==0)&(u<L),W1[1]); zet(sel&(v==1)&(u>1)&(u<L-1),W1[3] if k%2 else W1[1])
        top=sel&~sh(m,9,0,True); zet(top,W1[4]); zet(sel&~top&~sh(m,12,0,True),W1[3])
        zet(sel&edge(m,3)&~top,W1[1]); zet(sel&edge(m,1)&~top,W1[0])
    # paden: keien
    pm=rond(PATH); row=yy//8; ox=xx+(row%2)*8; i,j=ox%16,yy%8; v=((ox//16)*5+row*3)%7
    # per 32px herhalend
    v=(((ox//16)%2)*3+(row%4)*2)%5
    tone=np.where(v==0,2,1); mk=[PAD[0],PAD[1],PAD[2],PAD[3]]
    zet(pm,PAD[1]); zet(pm&(tone==2),PAD[2]); zet(pm&((j==0)|(i==0)),PAD[0]); zet(pm&((j==7)|(i==15)),PAD[3])
    for q in ((0,0),(14,0),(0,6),(14,6)): zet(pm&(i==q[0])&(j==q[1]),PAD[3])
    zet(pm&edge(pm,3),PAD[1]); zet(pm&edge(pm,1),PAD[3]); 
    kr=sh(pm,1,0)|sh(pm,-1,0)|sh(pm,0,1)|sh(pm,0,-1); zet(kr&~pm&(((xx+yy)%3)>0),GRAS[2])
    water(wm,wm)
    # hoogten: laag -> hoog
    h=32
    for k in M:
        top=rond(np.vstack([k[2:],np.zeros((2,W),bool)])); 
        union=top.copy(); depth=np.zeros((PH,PW),int)
        for d in range(1,h+1):
            s=sh(top,d,0); n=s&~union; depth[n]=d; union|=s
        wall_=union&~top
        # slagschaduw rechts en onder
        for dy,dx in ((0,4),(3,2)):
            s=(sh(union,dy,dx)|sh(union,dy,dx-1))&~union
            for R in (GRAS,PAD,W1):
                for q in (3,2,1,0):
                    e=s&(a[...,:3]==R[q]).all(-1); 
                    if (dy,dx)==(0,4): zet(e,R[q+1])
        # rots: afwisselend brede blokken, licht bovenop, donkere spleten
        D=depth-1; r_=np.select([D<10,D<20],[0,1],2); y0=np.array([0,10,20])[r_]; hh=np.array([10,10,12])[r_]
        jj=D-y0; off=np.array([0,11,5])[r_]; u=(xx+off)%32; cut=np.array([14,18,12])[r_]; ii=np.where(u<cut,u,u-cut); ww=np.where(u<cut,cut,32-cut)
        t_=np.full((PH,PW),2); t_[(ii>ww*2//3)|(jj>hh-4)]=3; t_[(jj<2)|(ii<2)]=1; t_[(jj==1)&(ii>1)&(ii<ww//2)]=0; t_[(jj==hh-1)|(ii==ww-1)]=4
        cor=((ii==0)|(ii==ww-2))&((jj==0)|(jj==hh-2)); t_[cor]=4; t_[(jj==4)&(ii>4)&(ii<8)]=3; t_[(D>=26)&(t_<4)]+=1; t_=np.minimum(t_,4)
        for q in range(5): zet(wall_&(t_==q),KLEI[q])
        zet(wall_&(sh(~union,0,1)|sh(~union,0,-1)|sh(~union,-1,0)),KLEI[4])
        # begroeide voet en overhangend gras
        foot=wall_&(D>=30)&(((xx*5+yy)%7)<4); zet(foot,GRAS[3])
        hang=np.array([3,5,7,6,4,3,5,8,9,6,4,3,4,6,5,3])[xx%16]
        zet(wall_&(D<hang),GRAS[2]); zet(wall_&(D<hang-2)&(xx%3==0),GRAS[1]); zet(wall_&(D==hang),GRAS[4])
        # bovenvlak: randen
        rim=top&edge(top,3); near=sh(union&~top,-3,0)|sh(union&~top,-2,0)|sh(union&~top,-1,0)
        r1=top&edge(top,1); side=r1&~sh(union,1,0) if 0 else r1
        keep=~(wm|pm)
        zet(rim&keep,GRAS[0]); zet(r1&keep&~sh(top,-1,0),GRAS[0])
        out=~union&(sh(top,0,1)|sh(top,0,-1)|sh(top,-1,0)|sh(top,1,0)); zet(out,GRAS[4]); 
    # watervallen
    for x0,x1,y0 in ((21,24,9),(20,25,19),(18,27,30)):
        X0,X1,Y0=x0*P,(x1+1)*P,y0*P
        for x in range(X0,X1):
            u=x%16; s=[1,1,0,1,2,2,1,0,0,1,2,3,2,1,0,1][u]
            for y in range(Y0-6,Y0+34):
                w=(y+[0,9,3,14,6,1,11,4,8,2,13,5,10,0,7,12][u])%16; q=s
                if w<3 and q>0: q-=1
                if y<Y0-3: q=2 if (x+y)%4 else 1
                elif y<Y0+1: q=0
                if x<X0+2 or x>=X1-2: q=3
                c.p(x,y,WIT if q==0 else W1[q])
        for k in range((X1-X0)//6+3): # schuimkoppen
            x=X0-6+k*6; y=Y0+33+[0,2,1,3][k%4]; r=[5,4,6,4][k%4]
            for dy in range(-r,r+1):
                for dx in range(-r,r+1):
                    if dx*dx+dy*dy<=r*r: c.p(x+dx,y+dy,WIT if dy<1 else W1[0] if dy<r-1 else W1[1])
        for k in range(1,4): # kringen
            for x in range(X0-8+k*6,X1+8-k*6):
                if (x//5+k)%3: c.p(x,Y0+38+k*5+(x//5)%2,W1[0] if k<3 else W1[1])
    # trappen
    for x,y in STAIRS:
        X,Y=x*P,y*P
        for q in range(-3,34):
            k=(q+3)%6; c.r(X+3,Y+q,X+28,Y+q,[STEEN[0],STEEN[0],STEEN[1],STEEN[1],STEEN[2],STEEN[4]][k])
        for sx in (X-1,X+28): c.r(sx,Y-6,sx+5,Y+33,STEEN[4]); c.r(sx+1,Y-5,sx+4,Y+32,STEEN[2]); c.r(sx+1,Y-5,sx+3,Y+2,STEEN[0]); c.r(sx+1,Y+3,sx+1,Y+32,STEEN[1])
    # eiland van zand
    x0,y0,x1,y1=EILAND; m=np.zeros((H,W),bool); m[y0:y1+1,x0:x1+1]=True; m[y0,x0]=m[y0,x1]=m[y1,x0]=False; I=rond(m)
    zet((sh(I,3,0)|sh(I,0,3)|sh(I,0,-3)|sh(I,-3,0)|sh(I,5,0))&~I,W1[1]); zet((sh(I,1,0)|sh(I,0,1)|sh(I,0,-1)|sh(I,2,0))&~I,WIT)
    zet(I,PAD[1]); zet(I&edge(I,2),PAD[2]); zet(I&((xx*7+yy*13)%53==0),PAD[3]); zet(I&((xx*5+yy*11)%47==0),PAD[0])
    J=rond(np.pad(m[1:,1:]&m[:-1,:-1]&m[1:,:-1]&m[:-1,1:],((0,1),(0,1)))) ; J=sh(J,8,8); zet(J,GRAS[1]); zet(J&edge(J,1),GRAS[3]); zet(J&edge(J,2)&~edge(J,1),GRAS[0])
    # touwbruggen + steiger
    def brug(xa,xb,y,touw=True):
        X0,X1,Y=xa*P,(xb+1)*P,y*P
        for x in range(X0,X1):
            zak=int(round(5*math.sin(math.pi*(x-X0)/(X1-X0)))) if touw else 0
            for q in range(8): 
                yy_=Y+33+zak+q
                if yy_<PH and wm[yy_,x] and (q<6): c.p(x,yy_,W1[4] if q<4 else W1[3])
            for q in range(4,30):
                k=(x-X0)%8; t=4 if k==7 else 0 if k==0 else 1 if k<5 else 2
                if q in (4,): t=0 if k!=7 else 4
                if q>=27: t=3 if q<29 else 4
                if q in (9,23) and k in (2,3): t=4
                c.p(x,Y+q+zak,HOUT[t])
            if touw:
                for base in (-6,18): 
                    b=Y+base+zak+ (0)
                    c.p(x,b,HOUT[4]); c.p(x,b+1,KALK[2] if (x//2)%2 else KALK[1]); c.p(x,b+2,HOUT[4])
                    if (x-X0)%16==8: 
                        for q in range(3,11): c.p(x,b+q,KALK[3])
        if touw:
            for X in (X0-3,X1-4):
                for b in (-12,12): c.r(X,Y+b,X+6,Y+b+20,HOUT[4]); c.r(X+1,Y+b+1,X+5,Y+b+19,HOUT[2]); c.r(X+1,Y+b+1,X+2,Y+b+19,HOUT[1]); c.r(X+1,Y+b+1,X+5,Y+b+3,HOUT[0]); c.r(X+1,Y+b+7,X+5,Y+b+9,ROOD[2])
    for xa,y,xb in BRIDGES: brug(xa,xb,y)
    brug(11,16,47,False)
    if not obj: return c
    # objecten, van achter naar voren
    ob=[]
    def add(o,x,b,s=True): ob.append((b,x,o,s))
    hs={'a':[(TEJA,KALK,BLW,1),(ROOD,OKER,TURK,1),(TEJA,ROZE,BLW,1)],'b':[(TEJA,ROZE,TURK,0),(TEJA,TURK,ROOD,0),(BLW,KALK,ROOD,0)],'c':[(ROOD,OKER,TURK,0),(BLW,OKER,HOUT,0)],'d':[(BLW,KALK,ROOD,1),(TURK,OKER,ROOD,0),(TEJA,KALK,TURK,0)]}; n={}
    for k,x,y,w in HUIZEN:
        if k in('gym','pc','mart'): o={'gym':gym,'pc':center,'mart':mart}[k]()
        else: q=n.get(k,0); n[k]=q+1; R,mu,L,bl=hs[k][q%len(hs[k])]; o=house(w*16-4 if w>4 else 58,R,mu,L,x+y,bool(bl))
        add(o,x*16+(w*16-o.w)//2,y*16+15)
    B=bezet(); r=random.Random(11); free=lambda x,y,w,hh: 0<=x and x+w<=W and y>=0 and y+hh<=H and not B[y:y+hh,x:x+w].any()
    TR=[tree(s,[MAG,None,GEEL,None][s%4]) for s in range(4)]; TR+=[tree(9,None,32,48,hx('e0f088','a8d850','68b048','388048','204838'))]; PA=palm(1); BU=[bush(1),bush(2,MAG),bush(3,GEEL),bush(4,WIT)]
    for y in range(1,H-1):
        for x in range(W-1):
            top=y<=B3[x]-2
            if free(x,y-1,2,3) and not PATH[max(0,y-2),x:x+2].any() and r.random()<(.9 if top else .32):
                o=PA if r.random()<(.12 if top else .4) else r.choice(TR); add(o,x*16+16-o.w//2+(r.randrange(-7,8) if top else 0),y*16+15+(r.randrange(-7,3) if top else 0)); B[y:y+2,x:x+2]=True
    for y in range(H):
        for x in range(W):
            if not B[y,x]:
                q=r.random()
                if q<.16: add(r.choice(BU),x*16,y*16+15,False)
                elif q<.34: f=C(16,16); flowers(f,1,3); add(f,x*16,y*16+15,False)
    add(PA,19*16+4,43*16+2); add(PA,21*16+12,42*16+6); add(BU[1],20*16+6,44*16-2,False); add(boot(),26*16,42*16,False); add(boot(),14*16,40*16+6,False)
    def flp(x,b): l=C(8,33); lamp(l,0,1); add(l,x,b,False)
    for x,y in ((228,246),(468,300),(246,470),(596,590),(236,610) if 0 else (92,790),(588,770)): flp(x,y)
    for b,x,o,s in sorted(ob,key=lambda t:t[0]):
        if s:
            sm=np.zeros((PH,PW),bool); w=o.w
            if o in TR or o is PA:
                sm|=((xx-(x+w//2+3))/13.)**2+((yy-(b-1))/5.)**2<=1
            else: sm[max(0,b-22):b+3,x+w-2:x+w+4]=True; sm[b:b+3,x+3:x+w+4]=True
            for R in (GRAS,PAD,W1):
                ms=[sm&(a[...,:3]==R[q]).all(-1) for q in range(3)]
                for q in range(3): zet(ms[q],R[q+1])
        c.at(o,x,b-o.h+1)
    return c
def tel(c):
    """unieke 8x8-tegels (spiegelen telt als dezelfde) en paletten van 15 kleuren"""
    a=c.a; ts=set(); st=set(); hh,ww=a.shape[:2]
    for y in range(0,hh-7,8):
        for x in range(0,ww-7,8):
            t=a[y:y+8,x:x+8]
            if t[...,3].any(): ts.add(min(v.tobytes() for v in (t,t[::-1],t[:,::-1],t[::-1,::-1]))); st.add(frozenset(map(tuple,t[t[...,3]>0][:,:3].tolist())))
    return ts,st
def pak(sets):
    sets=[s for s in sets if not any(s<q for q in sets)]; b=[]
    for s in sorted(sets,key=lambda s:(-len(s),sorted(s))):
        m=min((q for q in b if len(q|s)<=15),key=lambda q:len(q|s)-len(q),default=None)
        if m is None: b.append(set(s))
        else: m|=s
    return len(b),max(map(len,sets))
UIT=REPO+'docs/concept/kaarten/proto2/'
def wissel(c,m):
    d=c.a.copy()
    for v,n in m.items(): d[(c.a[...,:3]==v).all(-1),:3]=n
    return d
def streken(c):
    """zelfde tekening, alleen andere paletten"""
    z=lambda R,*n: dict(zip(R,hx(*n)))
    JB=hx('e0f088','a8d850','68b048','388048','204838')
    puna={**z(JB,'e8e898','c0c068','909050','606840','383830'),**z(GRAS,'f8e8a0','e0c878','c0a058','987840','605038'),**z(BLAD,'d8e088','a8b058','788848','506040','303830'),**z(KLEI,'e8d0d8','b898a8','907088','685070','403050')}
    sn={**z(JB,'ffffff','d8f0f0','90c0c8','488890','204860'),**z(GRAS,'ffffff','e8f0f8','c0d8f0','90b0d8','5878a8'),**z(BLAD,'ffffff','c8e8f0','78b0b8','387880','183c50'),**z(PAD,'f0f0ff','d0d0e8','b0b0d0','8888b0','585880'),**z(KLEI,'d8e0f8','98a8d0','7080b0','505888','303460')}
    out=[wissel(c,puna),wissel(c,sn)]
    n=c.a.astype(float); q=n.copy(); q[...,0]=n[...,0]*.38; q[...,1]=n[...,1]*.45; q[...,2]=np.minimum(255,n[...,2]*.68+22)
    for v,l in ((GLAS[1],(255,216,112)),(GLAS[0],(255,248,192)),(GLAS[2],(240,168,72)),(OKER[0],(255,240,160)),(WIT,(200,208,248))): q[(c.a[...,:3]==v).all(-1),:3]=l
    q[...,3]=255; out.append((q.astype(np.uint8)&0xF8)|0); out[-1][...,3]=255
    return out
if __name__=='__main__':
    kaal=bouw(False); ts,st=tel(kaal); print('grond',len(ts))
    obj=[house(76,TEJA,KALK,BLW,1,True),house(58,TEJA,ROZE,TURK,2),center(),mart(),gym(),tree(0),palm(1),bush(1),bush(2,MAG),boot()]
    for o in obj:
        t,s=tel(o); print(o.w,o.h,len(t),len(set().union(*s)),'kleuren'); ts|=t; st|=s
    print('totaal tegels',len(ts),'paletten/grootste tegel',pak(st))
    c=bouw(); sla=lambda a,n,s=2: Image.fromarray(a).convert('RGB').resize((a.shape[1]*s,a.shape[0]*s),0).save(UIT+n)
    sla(c.a,'watervalstad_eigen.png')
    vak=[d[340:660,0:330] for d in streken(c)]; w=np.full((320,330*3+16,4),255,np.uint8)
    for i,d in enumerate(vak): w[:,i*338:i*338+330]=d
    sla(w,'streken_eigen.png')
    ob=[center(),mart(),gym(),house(76,TEJA,KALK,BLW,1,True),house(58,TEJA,ROZE,TURK,2)]; v=C(440,92); v.a[:]=(*GRAS[1],255); x=6
    for o in ob: v.shade(x+4,88,x+o.w+3,90,[GRAS]); v.at(o,x,88-o.h); x+=o.w+6
    sla(v.a,'gebouwen_eigen.png',4)
