"""Prototype-engine: kaarten uit echte Emerald-tegels (8x8 indexen + palet), lagen per cel, met budgettelling."""
import numpy as np, re, os, json
from functools import lru_cache
from PIL import Image, ImageDraw
from ref import load, layout, ts, R
load=lru_cache(None)(load)
G=load('primary','general')
GR=[tuple(int(v) for v in G[2][2][i]) for i in (12,13,14,15)]
GRASS={(115,197,164)}|set()
PALS={}   # tuple -> id
def pid(p):
    p=tuple(tuple(int(v) for v in c) for c in p); return PALS.setdefault(p,len(PALS))
def pal(i): return PL()[i]
def PL():
    if len(PL.c)!=len(PALS): PL.c=[np.array(k,np.uint8) for k in PALS]
    return PL.c
PL.c=[]
# ---------- palet omkleuren
def ramp(p,m): 
    p=[tuple(int(v) for v in c) for c in p]
    for k,v in m.items(): p[k]=tuple(v)
    return p
class St:
    """stempel: h x w cellen; elke cel = lijst lagen; laag = 4x (idx, palid) of None"""
    def __init__(s,h,w): s.h,s.w=h,w; s.c=[[[] for _ in range(w)] for _ in range(h)]
    def sub(s,x0,y0,x1,y1):
        o=St(y1-y0,x1-x0); o.c=[r[x0:x1] for r in s.c[y0:y1]]; return o
    def copy(s):
        o=St(s.h,s.w); o.c=[[list(l) for l in r] for r in s.c]; return o
    def put(s,o,x,y,clear=False):
        for j in range(o.h):
            for i in range(o.w):
                if 0<=y+j<s.h and 0<=x+i<s.w:
                    if clear: s.c[y+j][x+i]=[]
                    s.c[y+j][x+i]=s.c[y+j][x+i]+o.c[j][i]
        return s
    def rgba(s):
        im=np.zeros((s.h*16,s.w*16,4),np.uint8); P=PL()
        for y in range(s.h):
            for x in range(s.w):
                for lay in s.c[y][x]:
                    for k,e in enumerate(lay):
                        if e is None: continue
                        idx,p=e; m=idx>0; b=im[y*16+(k//2)*8:y*16+(k//2)*8+8,x*16+(k%2)*8:x*16+(k%2)*8+8]
                        b[m,:3]=P[p][idx][m]; b[m,3]=255
        return im
    def img(s,scale=1):
        i=Image.fromarray(s.rgba()); return i.resize((i.width*scale,i.height*scale),0)
def mt(src_p,src_s,m,rec,key,drop,pal_all):
    e8=src_p[1][m] if m<512 else src_s[1][m-512]
    lays=[]
    for li in (0,1):
        lay=[]
        for k in range(4):
            e=int(e8[li*4+k]); t=e&1023; p=e>>12
            if t in drop: lay.append(None); continue
            tp=src_p[0][t] if t<512 else (src_s[0][t-512] if t-512<len(src_s[0]) else np.zeros((8,8),int))
            tp=np.array(tp,np.uint8)
            if li==0 and False: pass
            if e&1024: tp=tp[:,::-1]
            if e&2048: tp=tp[::-1]
            cp=pal_all[p]
            kk=[i for i in range(16) if tuple(int(v) for v in cp[i]) in key]
            if li==0: 
                pass
            if kk: tp=np.where(np.isin(tp,kk),0,tp)
            if not tp.any(): lay.append(None); continue
            np_=rec(p,cp) if rec else [tuple(int(v) for v in c) for c in cp]
            lay.append((tp,pid(np_)))
        if any(l is not None for l in lay): lays.append(lay)
    return lays
def tilesof(prim,sec,ms):
    P=load('primary',prim);S=load('secondary',sec); d=set()
    for m in ms:
        for e in (P[1][m] if m<512 else S[1][m-512]): d.add(int(e)&1023)
    return d
def lift(name,x0,y0,x1,y1,rec=None,key=None,drop=(),keep=False):
    L,g=layout(name); return liftg(ts(L['primary_tileset']),ts(L['secondary_tileset']),g[y0:y1,x0:x1]&1023,rec,key,drop,keep)
def liftg(prim,sec,grid,rec=None,key=None,drop=(),keep=False):
    P=load('primary',prim);S=load('secondary',sec); pa=np.concatenate([P[2][:6],S[2][6:13],P[2][13:]])
    key=set() if keep else (set(GKEY)|set(key or ()))
    d=set() if keep else tilesof(prim,sec,[1]) if prim=='general' else set()
    if drop: d|=tilesof(prim,sec,drop)
    grid=np.array(grid); o=St(*grid.shape)
    for y in range(o.h):
        for x in range(o.w): o.c[y][x]=mt(P,S,int(grid[y,x]),rec,key,d,pa)
    return o
def gen(ms,rec=None,**k): return liftg('general','petalburg',[[int(m,16) for m in r.split()] for r in ms.strip().split('/')],rec,**k)
# grastinten van General: alles wat grondgras is
_gt=G[0]; GKEY=set()
for e in G[1][1]:
    e=int(e); t=_gt[e&1023]
    for i in np.unique(t): 
        if i: GKEY.add(tuple(int(v) for v in G[2][e>>12][i]))
def frompix(rgba,maxcol=15,palette=None):
    """RGBA (veelvoud van 16) -> stempel met een eigen palet"""
    a=np.array(rgba); h,w=a.shape[:2]; cols=[tuple(int(v) for v in c[:3]) for c in np.unique(a[a[...,3]>0].reshape(-1,4),axis=0)]
    if palette is None:
        assert len(cols)<=15,(len(cols),'kleuren'); palette=[(255,0,255)]+cols+[(0,0,0)]*(15-len(cols))
    pp=pid(palette); lut={c:min(range(1,16),key=lambda i:sum((a-b)**2 for a,b in zip(c,palette[i]))) for c in cols}
    idx=np.zeros((h,w),np.uint8)
    for c,i in lut.items(): idx[(a[...,:3]==c).all(-1)&(a[...,3]>0)]=i
    o=St(h//16,w//16)
    for y in range(o.h):
        for x in range(o.w):
            lay=[]
            for k in range(4):
                b=idx[y*16+(k//2)*8:y*16+(k//2)*8+8,x*16+(k%2)*8:x*16+(k%2)*8+8].copy(); lay.append((b,pp) if b.any() else None)
            o.c[y][x]=[lay] if any(lay) else []
    return o
class Map(St):
    def fill(s,st,x0=0,y0=0,x1=None,y1=None,clear=True):
        for y in range(y0,s.h if y1 is None else y1):
            for x in range(x0,s.w if x1 is None else x1):
                c=st.c[y%st.h][x%st.w]; s.c[y][x]=list(c) if clear else s.c[y][x]+c
    def auto(s,mask,f,clear=False):
        """mask[h][w] bool; f(dict buren)->stempel 1x1"""
        M=np.pad(mask,1,mode='edge')
        for y in range(s.h):
            for x in range(s.w):
                if mask[y,x]:
                    n=M[y:y+3,x:x+3]; st=f(n,x,y)
                    if st is not None: s.c[y][x]=([] if clear else s.c[y][x])+st.c[0][0]
    def budget(s,prim_pals=()):
        tl=set();pals=set();mts=set();over=0;used={}
        for r in s.c:
            for c in r:
                q=[]
                for k in range(4):
                    st=[l[k] for l in c if l[k] is not None]
                    # dekkende laag: alles eronder weg
                    for i in range(len(st)-1,-1,-1):
                        if st[i][0].all(): st=st[i:];break
                    out=[]
                    for e in st:
                        if out and out[-1][1]==e[1]: out[-1]=(np.where(e[0]>0,e[0],out[-1][0]),e[1])
                        else: out.append(e)
                    if len(out)>2: over+=1
                    for e in out:
                        t=e[0]; v=[t,t[:,::-1],t[::-1],t[::-1,::-1]]; tl.add(min(z.tobytes() for z in v)); pals.add(e[1])
                    q.append(tuple((e[0].tobytes(),e[1]) for e in out))
                mts.add(tuple(q))
        # paletten echt inpakken: kleursets per 8x8 -> zo min mogelijk paletten van 15 kleuren
        P=PL(); sets=set()
        for r in s.c:
            for c in r:
                for l in c:
                    for e in l:
                        if e: sets.add(frozenset(tuple(int(v)>>3 for v in P[e[1]][i]) for i in np.unique(e[0]) if i))
        sets=[a for a in sets if not any(a<b for b in sets)]; bins=[]
        for a in sorted(sets,key=lambda a:(-len(a),sorted(a))):
            best=min((b for b in bins if len(b|a)<=15),key=lambda b:len(b|a)-len(b),default=None)
            if best is None: bins.append(set(a))
            else: best|=a
        return dict(tegels=len(tl),paletten=len(bins),metatiles=len(mts),lagen3=over)
