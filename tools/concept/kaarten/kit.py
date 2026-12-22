"""Sielo-gebouwenset: alles op Emerald-gebouwen (zelfde omlijning/ramen/deuren), per streek alleen dak- en muurkleuren."""
from eng import *
import random
def rp(st,f):
    """f(px,py,oudpalet(list))->nieuw palet of None, per 8x8"""
    o=st.copy(); inv={i:p for p,i in PALS.items()}
    for y in range(o.h):
        for x in range(o.w):
            nl=[]
            for lay in o.c[y][x]:
                l=[]
                for k,e in enumerate(lay):
                    if e is None: l.append(None); continue
                    n=f(x*16+(k%2)*8,y*16+(k//2)*8,list(inv[e[1]])); l.append((e[0],pid(n)) if n else e)
                nl.append(l)
            o.c[y][x]=nl
    return o
def cols(st,m): # kleur -> kleur
    return rp(st,lambda x,y,p:[m.get(c,c) for c in p])
def two(st,ysplit,top,bot):
    return rp(st,lambda x,y,p:ramp(p,top if y<ysplit else bot))
OUT=[(131,131,139),(98,98,123),(65,74,106),(41,49,90)]
# dak: 4 tinten licht->donker
TERRA=[(255,205,148),(238,156,98),(213,115,74),(164,74,57)]
ROOD=[(255,180,148),(222,106,90),(189,74,74),(139,49,65)]
ZINK=[(222,230,238),(180,189,205),(148,156,180),(106,115,148)]
GROEN=[(180,222,164),(106,172,115),(74,131,98),(49,90,82)]
BLAUW=[(172,213,238),(98,164,213),(65,123,180),(49,82,139)]
OKER=[(255,230,148),(230,189,90),(197,148,65),(148,106,49)]
STRO=[(255,238,164),(230,197,106),(197,156,74),(148,115,57)]
ROEST=[(230,172,131),(189,115,82),(148,82,65),(106,57,57)]
# muur: licht->donker
BAKSTEEN=[(255,205,164),(230,148,106),(205,115,82),(156,82,65)]
OKERM=[(255,238,180),(238,213,123),(213,180,90),(172,131,65)]
LICHTBL=[(230,246,255),(180,222,238),(139,189,222),(98,139,180)]
ROZE=[(255,230,222),(246,189,180),(222,148,148),(172,106,115)]
WIT=[(255,255,255),(246,238,222),(222,213,197),(172,156,148)]
ADOBE=[(255,230,189),(230,189,139),(213,168,120),(180,131,90)]
ZOUT=[(255,255,255),(238,238,230),(213,213,213),(164,172,180)]
def R4(idx,c): return dict(zip(idx,c))
# --- model C: golfplaathuis (Mauville)
def zinc(w=4,dak=ZINK,muur=BAKSTEEN,deur=None):
    s=lift('MauvilleCity',18,11,22,15) if w==4 else lift('MauvilleCity',34,2,39,6)
    st=[(238,222,189),(213,189,156),None,(164,131,106)]
    pil={11:(246,230,197),12:(230,205,164),14:(172,139,115)}
    def f(x,y,p):
        if (238,238,90) in p: # huispalet
            q=ramp(p,R4((1,2,3,4),muur)); return ramp(q,R4((11,12,13,14),dak if y<40 else (deur or dak)))
        return ramp(p,pil)
    return rp(s,f)
def zincflat(muur=OKERM,dak=ZINK):
    """plat dak, twee ramen (Mauville): bijgebouw/bovenwoning"""
    s=lift('MauvilleCity',36,11,40,16,drop=(0x111,0x110,0x112))
    return s
# --- model A: pannendakhuis (Lilycove)
def pan(w=4,dak=TERRA,muur=WIT,hout=BLAUW):
    s=lift('LilycoveCity',35,3,39,7) if w==4 else lift('LilycoveCity',37,11,42,15,key={(222,180,164),(189,148,139),(156,115,115),(131,90,90),(98,65,82)}) 
    def f(x,y,p):
        if (115,148,213) not in p: return p
        if y<40: return ramp(p,R4((1,2,3,4),dak))
        q=ramp(p,R4((1,2,3,4),hout)); return ramp(q,{8:muur[1],11:muur[0],2:muur[2] if 0 else hout[1]})
    return rp(s,f)
# --- model B: plat dak (Rustboro)
def flat(kind='m',muur=ADOBE,dak=None,raam=None):
    dak=dak or muur
    a={'m':('RustboroCity',7,34,12,39),'w':('RustboroCity',24,30,31,35),'n':('RustboroCity',24,42,30,47),'xl':('RustboroCity',9,25,18,31),
       'g':('RustboroCity',28,24,33,29),'t':('RustboroCity',31,39,35,47),'T':('RustboroCity',3,43,10,52)}[kind]
    s=lift(*a,key={(238,238,213),(205,205,164),(189,189,131),(205,213,230),(255,255,213)} if 0 else None,drop=RUSTDROP)
    def f(x,y,p):
        if (180,180,148) in p: return ramp(p,R4((1,2,3,4),dak if y<40 else muur))
        if (172,180,189) in p: return ramp(p,R4((1,2,3,4),dak if y<40 else muur))
        return p
    return rp(s,f)
L,g=layout('RustboroCity')
RUSTDROP=(0x2bb,0x2c3,0x2bd,0x2d5,0x2c7)
# --- Sielo-Center en -Mart: pannendak van het Emerald-huis + het Center eronder
def center(kind='pc',snow=False):
    y,x=(13,19) if kind=='pc' else None or (9,24)
    pc=lift('PetalburgCity',19,13,23,17) if kind=='pc' else lift('PetalburgCity',24,9,28,13)
    hs=lift('PetalburgCity',9,16,13,20)
    o=St(4,4); o.put(hs.sub(0,0,4,2),0,0)
    if kind!='pc':
        q=pc.rgba()
        o=cols(o,{(255,189,131):(139,197,246),(238,148,115):(106,164,222),(222,106,98):(74,131,197),(205,65,82):(57,98,164)})
    a=o.rgba(); b=pc.rgba()
    a[32:]=b[32:]
    # medaillon (rond, midden) uit het Center-dak overnemen
    yy,xx=np.mgrid[0:64,0:64]; m=((xx-31.5)**2+(yy-31.5)**2<=8.6**2)&(yy<32); a[m]=b[m]
    return a,b
