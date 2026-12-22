"""Natuur: autotilers op Emerald-tegels, in Andes-kleuren of gewoon groen; plus het weinige dat Emerald niet heeft."""
from kit import *
import json
PUNA=[(248,232,160),(216,192,112),(192,160,80),(168,128,48)]
CLAY=[(248,208,176),(232,168,128),(200,128,96),(168,96,72),(128,64,56),(88,48,48)]
ROAD=[(248,232,192),(232,208,160),(208,176,128),(184,144,104)]
GREEN=[(192,232,128),(136,184,88),(64,128,56),(72,64,16)]
def andes(p,c):
    g=(115,197,164); q=[PUNA[1] if tuple(map(int,v))==g else tuple(map(int,v)) for v in c]
    if p==2: q=ramp(q,{1:GREEN[0],2:GREEN[1],3:GREEN[2],4:GREEN[3],12:PUNA[0],13:PUNA[1],14:PUNA[2],15:PUNA[3]})
    if p==3: q=ramp(q,{6:PUNA[2],7:PUNA[0],9:CLAY[0],10:CLAY[1],11:CLAY[2],12:CLAY[3],13:CLAY[4],14:CLAY[5]})
    if p==5: q=ramp(q,{11:ROAD[0],12:ROAD[1],13:ROAD[2],14:ROAD[3]})
    return q
_c={}
def g1(m,rec=andes,sec='petalburg',keep=False,key=None):
    k=(m,id(rec),sec,keep,str(key))
    if k not in _c: _c[k]=liftg('general',sec,[[m]],rec,keep=keep,key=key)
    return _c[k]
def nine(ids,inner=None,**kw):
    """ids: 9 metatiles; inner: (nw,ne,sw,se) = hoek die ontbreekt"""
    def f(n,x,y):
        N,S,W,E=n[0,1],n[2,1],n[1,0],n[1,2]
        r=0 if not N else 2 if not S else 1; c=0 if not W else 2 if not E else 1
        i=ids[r*3+c]
        if r==c==1 and inner:
            for q,ok in zip(inner,(n[0,0],n[0,2],n[2,0],n[2,2])):
                if not ok: i=q
        return g1(i,**kw)
    return f
PATH=(0x118,0x119,0x11a,0x120,0x121,0x122,0x128,0x129,0x12a)
COB=(0x208,0x209,0x20a,0x210,0x211,0x212,0x218,0x219,0x21a); COBI=(0x232,0x233,0x23a,0x23b)
POND=(0xc8,0xc9,0xca,0xd0,0xd1,0xd2,0xd8,0xd9,0xda)
def path(m,mask,rec=andes): m.auto(mask,nine(PATH,rec=rec))
def cobble(m,mask,tint=None):
    def rec(p,c): return ramp(c,tint) if tint and p>5 else andes(p,c)
    m.auto(mask,nine(COB,COBI,rec=rec,sec='slateport'))
def rect(m,*rs):
    M=np.zeros((m.h,m.w),bool)
    for x0,y0,x1,y1 in rs: M[max(0,y0):y1+1,max(0,x0):x1+1]=True
    return M
def cliffs(m,R,h=2,rec=andes,rock=False):
    """R: bool-masker van het plateau (incl. wand onderaan). h wandhoogte."""
    lv=[R.copy()]
    for _ in range(h-1):
        P=lv[-1]; Q=P.copy(); pad=np.pad(P,1,mode='edge')
        Q&=pad[2:,1:-1]&pad[1:-1,:-2]&pad[1:-1,2:]&pad[2:,:-2]&pad[2:,2:]; lv.append(Q)
    wall=np.zeros(R.shape,bool)
    for li,P in enumerate(lv):
        pad=np.pad(P,1,mode='edge'); W2=wall.copy()
        for y in range(m.h):
            for x in range(m.w):
                if not P[y,x]: continue
                n=pad[y:y+3,x:x+3]; N,S,W,E=n[0,1],n[2,1],n[1,0],n[1,2]; ov=li>0; t=None
                if not S: t=(0x7b if ov else 0x78) if not W else (0x7d if ov else 0x7a) if not E else (0x7c if ov else 0x79)
                elif not N: t=0x68 if not W else 0x6a if not E else 0x69
                elif not W: t=0x73 if ov else 0x70
                elif not E: t=0x75 if ov else 0x72
                elif not n[2,0]: t=0x89
                elif not n[2,2]: t=0x74
                elif rock and li==h-1: t=0x71
                if t is not None: m.c[y][x]=m.c[y][x]+g1(t,rec).c[0][0]; W2[y,x]=True
        wall=W2
    return wall
def stairs(m,x,y,w=2,h=2,rec=andes):
    for j in range(h):
        for i in range(w): m.c[y+j][x+i]=list(g1(0xaf if i==0 else 0xcf,rec,keep=True).c[0][0])
def tree(m,x,y,rec=andes):   # vrijstaande boom 2x2 + kruinpuntje
    m.put(gen('1ce 1cf',rec),x,y-1); m.put(gen('1d6 1d7/1e6 1e7',rec),x,y)
def forest(m,x0,y0,nx,ny,rec=andes):
    for j in range(ny):
        for i in range(nx):
            x,y=x0+2*i,y0+2*j; L=i>0;Rr=i<nx-1;B=j<ny-1
            if j==0: m.put(gen('1ce 1cf',rec),x,y-1)
            m.put(gen(('1d4' if L else '1d6')+' '+('1d5' if Rr else '1d7'),rec),x,y,True)
            m.put(gen('1dc 1dd' if B else ('1e4' if L else '1e6')+' '+('1e5' if Rr else '1e7'),rec),x,y+1,True)
def bush(m,x,y,hh=1,rec=andes): # smalle Hoenn-boom
    m.put(gen('/'.join(['0c6']*hh+['016']),rec),x,y)
def put1(m,t,pts,rec=andes,sec='petalburg'):
    for x,y in pts:
        if 0<=y<m.h and 0<=x<m.w and (len(m.c[y][x])<=1 or t!=0x4): m.put(g1(t,rec,sec),x,y)
def scatter(m,t,rs,n,seed,rec=andes,ok=None):
    r=random.Random(seed); done=set()
    for _ in range(n*20):
        if len(done)>=n: break
        x,y=r.randrange(rs[0],rs[2]+1),r.randrange(rs[1],rs[3]+1)
        if (x,y) in done or len(m.c[y][x])>1 or (ok and not ok(x,y)): continue
        done.add((x,y)); m.put(g1(t,rec),x,y)
def rec_bld(p,c): return andes(p,c) if p in(2,3) else [tuple(map(int,v)) for v in c]
# ---- kabelbaan uit Emerald
ROCK={(213,156,139),(189,131,115),(156,98,82),(230,180,164),(131,49,32),(98,16,0),(82,16,0),(106,24,8)}
def wl(name,x0,y0,x1,y1,ids):
    L,g=layout(name); gg=g[y0:y1,x0:x1]&1023; o=liftg('general','lavaridge',gg,None,key=LAVKEY)
    for y in range(o.h):
        for x in range(o.w):
            if int(gg[y,x]) not in ids: o.c[y][x]=[]
    return o
_lp=load('secondary','lavaridge')[2]
LAVKEY={tuple(int(v) for v in _lp[p][i]) for p in (10,) for i in range(9,16)}
STATION_L=wl('Route112',26,22,34,29,set(range(0x220,0x248))|{0x258,0x259,0x25a})
STATION_R=wl('MtChimney',13,31,21,38,set(range(0x220,0x248))|{0x257,0x262,0x260,0x258,0x25a})
PYLON=wl('Route112',24,24,25,27,{0x254,0x264,0x25c})
CABP=[(255,0,255),(205,222,238),(148,164,189),(98,98,123),(65,74,106)]+[(0,0,0)]*11
def cable(m,x0,y0,x1,y1):
    """kabel in pixels, helling 0 of 1/2 (herhaalt per 2 tegels)"""
    a=np.zeros((m.h*16,m.w*16,4),np.uint8); s=np.sign(x1-x0)
    for i in range(abs(x1-x0)+1):
        x=x0+i*s; y=y0+int(round((y1-y0)*i/max(1,abs(x1-x0))))
        for d,c in ((-2,4),(-1,1),(0,2),(1,4)):
            if 0<=x<m.w*16 and 0<=y+d<m.h*16: a[y+d,x]=CABP[c]+(255,)
    m.put(frompix(a,palette=CABP),0,0)
# ---- zoutvlakte (nieuw)
ZP=[(255,0,255),(255,255,255),(238,244,250),(213,226,238),(180,200,222),(148,172,205)]+[(0,0,0)]*10
def salt():
    """droge zeshoekkorst: 48x32 patroon, randje licht/schaduw zoals een Emerald-vloer"""
    H,W=32,48; a=np.zeros((H,W,4),np.uint8); a[...,3]=255; a[...,:3]=ZP[2]
    cs=[(12,8),(36,8),(0,24),(24,24),(48,24)]; cs+= [(x,y+dy) for x,y in cs for dy in (-32,32)]
    own=np.zeros((H,W),int); jit={0:(0,0),1:(1,-1),2:(-1,1),3:(1,1)}
    for y in range(H):
        for x in range(W):
            def dd(c): dx=abs(x+.5-c[0]);dx=min(dx,W-dx); dy=abs(y+.5-c[1]); return max(dy*1.0,(dx*0.82+dy*0.55))
            own[y,x]=min(range(len(cs)),key=lambda i:dd(cs[i]))
    base=[0,1,2,3,2]*3
    own=np.array(base)[own]
    e=(own!=np.roll(own,-1,0))|(own!=np.roll(own,-1,1))
    a[e,:3]=ZP[4]; hi=np.roll(e,1,0)&~e; a[hi,:3]=ZP[1]
    r=random.Random(4)
    for _ in range(26):
        x,y=r.randrange(W-2),r.randrange(H)
        if not e[y,x:x+2].any() and not hi[y,x:x+2].any(): a[y,x:x+2,:3]=ZP[r.choice([1,3,3])]
    return frompix(a,palette=ZP)
SALT=salt()
def saltedge(m,mask):
    """zout over grond met een rafelige, geditherde rand"""
    H,W=m.h*16,m.w*16; big=np.kron(mask,np.ones((16,16),bool)); a=np.zeros((H,W,4),np.uint8)
    t=np.array(SALT.img()); a[:]=np.tile(t,(H//32+1,W//48+1,1))[:H,:W]
    # rand: 3 px dither
    d=np.zeros((H,W),int); cur=big.copy()
    for i in range(4):
        p=np.pad(cur,1,mode='edge'); cur=p[1:-1,1:-1]&p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]; d+=cur
    yy,xx=np.mgrid[0:H,0:W]; wob=((xx//3+yy//5)%3==0)|((yy//3+xx//4)%4==0)
    keep=big&~((d==0)&((xx+yy)%2==0))&~((d<=1)&wob)
    a[~keep]=0; band=keep&(d==2); a[band,:3]=ZP[3]; band=keep&(d<=1); a[band,:3]=ZP[1]
    m.put(frompix(a,palette=ZP),0,0)
# ---- rails + wagons (Ekat, Cattle Car)
RUST={}
def ekat(name,x0,y0,x1,y1): return Image.open(R+f'tilesets/nieuw/ekat/{name}.png').convert('RGBA').crop((x0,y0,x1,y1))
def fit(im,n=15):
    """naar GBA-kleuren (veelvoud van 8) en max n kleuren"""
    a=np.array(im); al=a[...,3]>127; rgb=Image.fromarray(a[...,:3]); 
    cs=np.unique(a[al][:,:3],axis=0)
    if len(cs)>n:
        q=Image.fromarray(a[al][:,:3].reshape(1,-1,3)).quantize(n,method=0); p=np.array(q.convert('RGB')).reshape(-1,3); a[al,:3]=p
    a[~al]=0; a[al,3]=255; return a
def rails(m,x0,x1,y):
    P_=[(255,0,255),(164,115,82),(115,74,57),(82,57,57),(205,213,222),(131,131,139),(65,74,106)]+[(0,0,0)]*9
    a=np.zeros((16,16,4),np.uint8)
    for sx in (1,9):
        a[1:15,sx:sx+5]=P_[1]+(255,); a[1:15,sx+4]=P_[2]+(255,); a[14,sx:sx+5]=P_[3]+(255,)
    for ry in (3,11): a[ry]=P_[4]+(255,); a[ry+1]=P_[5]+(255,); a[ry+2]=P_[6]+(255,)
    s=frompix(a,palette=P_)
    for x in range(x0,x1+1): m.put(s,x,y)
# ---- Inca-muur (nieuw): passende veelhoekige stenen, 48x32
def inca():
    P_=[(255,0,255),(238,238,230),(205,205,197),(172,172,172),(139,139,148),(98,98,115),(65,74,106)]+[(0,0,0)]*9
    W,H=48,32; a=np.zeros((H,W,4),np.uint8); a[...,3]=255
    cs=[(6,13),(18,12),(30,14),(42,12),(0,21),(12,20),(25,22),(36,21),(7,28),(19,29),(31,29),(43,28)]
    own=np.zeros((H,W),int)
    for y in range(H):
        for x in range(W):
            def dd(c): dx=abs(x-c[0]);dx=min(dx,W-dx); return max(dx*.8,abs(y-c[1])*1.25)+.25*(dx+abs(y-c[1]))
            own[y,x]=min(range(len(cs)),key=lambda i:dd(cs[i]))
    tone=[2,3,2,3,3,2,3,2,2,3,3,2]
    e=(own!=np.roll(own,-1,0))|(own!=np.roll(own,-1,1)); hi=(np.roll(e,1,0)|np.roll(e,1,1))&~e
    for y in range(H):
        for x in range(W): a[y,x,:3]=P_[5 if e[y,x] else tone[own[y,x]]-(1 if hi[y,x] else 0)]
    # deklaag bovenop (platte stenen van boven gezien) en voet
    a[0:8,:,:3]=P_[1]; a[1:7,:,:3]=P_[2]; a[2,:, :3]=P_[1]
    for x in range(11,W,16): a[0:8,x,:3]=P_[4]
    a[0,:,:3]=P_[5]; a[7,:,:3]=P_[4]; a[8,:,:3]=P_[6]; a[9,:,:3]=P_[4]; a[30,:,:3]=P_[5]; a[31,:,:3]=P_[6]
    return frompix(a,palette=P_)
INCA=inca()
def incawall(m,x0,x1,y,gaps=()):
    for x in range(x0,x1+1):
        if any(g0<=x<=g1_ for g0,g1_ in gaps): continue
        m.put(INCA.sub(x%3,0,x%3+1,2),x,y)
def poort(m,x,y):
    """Inca-poort (trapezium), 3x3, in de muurstenen"""
    a=np.zeros((48,48,4),np.uint8); w=np.array(INCA.img()); a[:32]=w; a[32:48]=w[16:32]
    a[24:40]=w[10:26]
    for yy in range(14,48):
        h_=6+ (yy-14)*4//34; a[yy,24-h_:24+h_]=(41,49,90,255); a[yy,24-h_-1]=(238,238,230,255); a[yy,24+h_]=(65,74,106,255)
    a[10:14,14:34]=(205,205,197,255); a[10,14:34]=(238,238,230,255); a[13,14:34]=(65,74,106,255); a[10:14,14]=(98,98,115,255);a[10:14,33]=(98,98,115,255)
    a[:,0]=(98,98,115,255); a[:,47]=(65,74,106,255); m.put(frompix(a),x,y)
# ---- sneeuw
SN=json.load(open(R+'data/tilesets/secondary/snow/metatile_names.json'))
def sn(n): return liftg('general','snow',[[int(SN[n]) if not isinstance(SN[n],str) else int(SN[n],0)]],None,keep=True)
SP=[(255,0,255),(255,255,255),(230,242,250),(197,222,242),(148,184,222),(90,115,172)]+[(0,0,0)]*10
def snowcap(st,depth=20,seed=1):
    a=st.rgba(); al=a[...,3]>0; H,W=al.shape; o=np.zeros_like(a); r=random.Random(seed)
    drip=[]; x=0
    while x<W:
        n=r.choice([3,4,5]); v=r.choice([0,2,4,1]); drip+=[v]*n; x+=n
    for x in range(W):
        ys=np.flatnonzero(al[:,x])
        if len(ys)==0: continue
        t=ys[0]
        if t>20: continue
        b=t+depth+drip[x]
        for y in range(t+1,b+1):
            if not al[y,x]: break
            o[y,x]=(SP[5] if y==b else SP[4] if y==b-1 else SP[3] if y>=b-3 else SP[2] if (x+2*y)%16<2 or y==t+1 else SP[1])+(255,)
    # zij-omlijning van het gebouw behouden
    ed=al&(~np.roll(al,1,1)|~np.roll(al,-1,1)); o[ed]=0
    c=st.copy(); c.put(frompix(o,palette=SP),0,0); return c
def pc(): return frompix(center('pc')[0])
def mart():
    a=center('mart')[0]; t=a.copy(); t[32:]=0; b=a.copy(); b[:32]=0
    o=frompix(t); o.put(frompix(b),0,0); return o
def gym(dak=None):
    s=lift('PetalburgCity',12,4,18,9)
    if dak: s=cols(s,{(213,180,106):dak[1],(205,156,82):dak[2]})
    return s
