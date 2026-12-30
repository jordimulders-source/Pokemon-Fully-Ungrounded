"""Proef: filmpje bij het eerste bezoek aan Salterra (30 dec). Niet in de ROM.
Laag over de oude rails de zoutvlakte op (de trein rijdt er al lang niet meer), dan omhoog: het dorp van treinwagons.
Rekent zoals de GBA het kan: de vloer is een gekantelde laag met kleinere kopieen voor veraf, alles wat erop staat is een geschaalde sprite (heel, half of kwart).
python3 tools/concept/sfeer_salterra.py film <uitmap> [stap]"""
import sys,os,math,random,functools
import numpy as np
from PIL import Image
import sfeerfilm as F
from sfeerfilm import W,H,LU,WO,plak,ease,uit,naamplaat
from sfeerbeeld import R_,C,hx
import zout as Z_, gyms
# camera: (horizon op beeldlijn, hoogte onderweg, hoogte aan het eind). De gebouwen zijn van schuin boven getekend, dus de camera moet ook hoog hangen (Jordi, 30 dec: "dat moet dus van iets hoger zijn als je niet alle assets wil herontwerpen")
VERSIE=os.environ.get('HOOGTE','2'); HOR,H0,H1=dict([('0',(60,30,62)),('1',(46,52,84)),('2',(34,74,112)),('3',(22,96,144))])[VERSIE]
FF=120.; ACHTER=1500; VOOR=1000; B=512; RX=-10; BIELS=26; ROUTE=1250
ZOUT=hx('ffffff','f4f0f0','e4e0ec','c8c8dc','a0a0c4'); RAIL=hx('d8dce8','8890a8','4c4c68','a06848','68403c','402838')
def korst(n=256,cel=36,seed=5):
    """zoutplaten met opstaande witte randen en een schaduwlijn eronder; herhaalt elke 256"""
    r=random.Random(seed); P=[]; k=round(n/cel); k+=k%2
    for j in range(k):
        for i in range(k): P.append(((i+.5*(j%2)+r.uniform(-.22,.22))*n/k%n,(j+r.uniform(-.22,.22))*n/k%n))
    yy,xx=np.mgrid[0:n,0:n]; D=[]
    for x,y in P: a=np.abs(xx-x); b=np.abs(yy-y); D.append(np.hypot(np.minimum(a,n-a),np.minimum(b,n-b)))
    D=np.sort(np.array(D),0)[:2]; ra=D[1]-D[0]<3.2; T=np.full((n,n),1); 
    for i,c in ((4,2),(3,2),(2,3),(1,3)): T[np.roll(ra,-i,0)]=c                       # schaduw aan de kant van de camera
    T[ra]=0; return np.array(ZOUT,int)[T]
def mips(G,n=6):
    M=[G.astype(float)]
    for _ in range(n-1): g=M[-1]; M.append((g[0::2,0::2]+g[1::2,0::2]+g[0::2,1::2]+g[1::2,1::2])/4)
    return M
KO=korst(); KM=mips(KO)
def pr(p): return int(p)+ACHTER                                  # rij in de vloer; p = afstand tot de camera in het laatste beeld
BP=H1*FF/(125-HOR)-20; BAK=((-112,BP),(-74,BP),(-112,BP-25),(-74,BP-25))
def vloer(DI):
    L=ACHTER+VOOR; L-=L%64; G=np.tile(KO,(L//256+1,B//256,1))[:L]
    def r(x0,p0,x1,p1,c): p0,p1=int(p0),int(p1); G[max(0,pr(p0)):max(0,pr(p1)),int(x0)+B//2:int(x1)+B//2]=c
    WI=hx('fcf0e0','f0dcc8','dcbca8')
    def ei(cx,cp,a,b):
        cp=int(cp)
        for p in range(int(cp-b),int(cp+b)+1):
            m=a*math.sqrt(max(0,1-((p-cp)/b)**2))
            r(cx-m-2,p,cx+m+2,p+1,WI[2])
            for x in range(int(cx-m),int(cx+m)): r(x,p,x+1,p+1,WI[1] if p%10==0 or (x+(p//10%2)*9)%18==0 else WI[0])
    a,b=diep(LA)-7,diep(LB)-7; ei(-64,a,80,15); ei(72,b,84,15); r(-64,a-10,72,a+3,WI[0]); [r(x,a-10,x+1,a+3,WI[1]) for x in range(-60,72,18)]
    for i,(x,p) in enumerate(BAK):                 # bakken met gekleurd zoutwater
        A=(hx('a8f0d8','68c8b0','e0fff4'),hx('f8c8d8','e088a8','fff0f4'),hx('c0ecf8','78b8e0','f4ffff'),hx('f8c8d8','e088a8','fff0f4'))[i]
        r(x-1,p-1,x+35,p+21,ZOUT[4]); r(x,p,x+34,p+20,ZOUT[0]); r(x+2,p+2,x+32,p+18,A[0]); r(x+2,p+15,x+32,p+18,A[1])
        for q in range(12): r(x+8+q,p+3+q,x+11+q,p+4+q,A[2]); r(x+17+q,p+3+q,x+18+q,p+4+q,A[2])
    for p in range(-ACHTER,VOOR-40):                              # oude rails, zover je kunt kijken
        q=p%BIELS
        if q<8: r(RX-17,p,RX+17,p+1,RAIL[5] if q==0 else RAIL[4] if q<6 else RAIL[3])
    q=random.Random(8)                                            # opgewaaid zout over de bielzen
    for _ in range(46):
        p=q.randrange(-ACHTER+20,VOOR-60); x=q.choice((-15,-2,-1,0,14))+RX; a=q.randrange(4,9); b=q.randrange(6,16)
        for j in range(-b,b+1): m=a*math.sqrt(1-(j/b)**2); r(x-m,p+j,x+m+1,p+j+1,ZOUT[3] if j<-b+3 else ZOUT[1] if j<b//2 else ZOUT[0])
    for p in range(-ACHTER,VOOR-40):                              # de rails zelf blijven vrij: anders lijken ze doorgesneden
        for x in (-12,9): r(RX+x-1,p,RX+x+4,p+1,RAIL[5]); r(RX+x,p,RX+x+3,p+1,RAIL[1]); r(RX+x,p,RX+x+1,p+1,RAIL[0])
    for o,X,p,u,s in DI:                                          # slagschaduw op het zout, naar rechts
        if s:
            w=o.shape[1]*u*.5; d=max(5,w*.22)
            for j in range(int(-3),int(d)): r(X-w*.45+j*.9,p+j,X+w*.92+j*1.1,p+j+1,ZOUT[3])
    return G
# --- dingen: de tekeningen van de kaart van Salterra zelf
def bij(o):
    a=o.a if hasattr(o,'a') else o; ys,xs=np.where(a[...,3]>0); return a[ys.min():ys.max()+1,xs.min():xs.max()+1].copy()
def half(a):
    """halve maat zonder vage randen: het gemiddelde, teruggebracht naar de kleuren van de tekening zelf; donkere lijnen tellen zwaarder"""
    h,w=a.shape[0]//2*2+2*(a.shape[0]%2),a.shape[1]//2*2+2*(a.shape[1]%2); b=np.zeros((h,w,4),int); b[h-a.shape[0]:,:a.shape[1]]=a
    q=b.reshape(h//2,2,w//2,2,4).transpose(0,2,1,3,4).reshape(h//2,w//2,4,4); al=q[...,3]>0; lum=q[...,:3].sum(-1)
    g=al*np.where(lum<260,1.7,1.0); s=g.sum(-1); m=(q[...,:3]*g[...,None]).sum(2)/np.maximum(s,1)[...,None]
    P=np.unique(a[a[...,3]>0][:,:3],axis=0).astype(int); d=((m[:,:,None]-P[None,None])**2).sum(-1); o=np.zeros((h//2,w//2,4),np.uint8); o[...,:3]=P[d.argmin(-1)]; o[...,3]=(al.sum(-1)>=2)*255; return o
@functools.lru_cache(None)
def stapel(k): 
    a=ART[k]; M=[a]
    while min(M[-1].shape[:2])>6 and len(M)<5: M.append(half(M[-1]))
    return M
CT=Z_.cactus
ART=dict(station=bij(Z_.sielo_embleem(Z_.station())),gym=bij(gyms.gym('g_grond')),center=bij(Z_.zijwagon(Z_.ROOD,W=112,soort='center')),mart=bij(Z_.martwagon()),
 huis=bij(Z_.zijwagon(Z_.BLW,W=112,L=Z_.OKER,seed=3)),toren=bij(Z_.watertoren()),loc=bij(Z_.locwrak()),bak=bij(Z_.bakwrak()),hoop=bij(Z_.zouthoop()),
 c1=bij(CT()),c2=bij(CT(40,((1,9,8),))),kop=bij(Z_.kopwagon(Z_.ROEST,Z_.ROEST,Z_.ROEST)))
def diep(sy): return H1*FF/(sy-HOR)                              # afstand die in het laatste beeld op beeldlijn sy valt
def zet(naam,sx,sy,schaal=.5):
    """zet iets zo neer dat het in het laatste beeld met zijn voet op (sx,sy) staat, met precies deze schaal"""
    p=diep(sy); return naam,(sx-W/2)*p/FF,p,schaal*p/FF
LA,LB=113,120                                                    # beeldlijnen van station en gym
SCENE=[zet('station',52,LA),zet('gym',190,LB),zet('toren',101,92),zet('center',20,74 if HOR<46 else 78,.25),zet('mart',139,74 if HOR<46 else 78,.25),zet('huis',222,76 if HOR<46 else 80,.25),zet('kop',72,68 if HOR<46 else 74,.25),zet('hoop',10,121),zet('hoop',229,126),
 zet('c1',9,98),zet('c2',134,105),
 # onderweg langs de rails
 ('loc',96,-250,1.15),('bak',-112,-480,1.1),('hoop',-72,-60,1.3),('hoop',-104,-120,1.6),('hoop',84,-660,1.5),('hoop',118,-610,1.7),('hoop',-84,-820,1.6),('c1',74,-20,1.0),('c2',-66,-300,1.0),('c1',-72,-620,1.0),('c2',70,-880,1.0),('hoop',100,-1000,1.6),('c1',-104,-1040,1.1)]
DI=[(ART[n],X,p,u,n not in('c1','c2')) for n,X,p,u in SCENE]
VL=mips(vloer(DI))
VER=np.array((240,236,244),float)
def teken_vloer(d,c,h,t):
    for y in range(HOR,H):
        s=(y-HOR+.5)/h; z=FF/s; st=z/FF; m=0
        while st>1.5 and m<5: st/=2; m+=1
        q=2**m; X=np.floor(((np.arange(W)-W/2+.5)/s+B/2)/q).astype(int); g=VL[m]; R=int(pr(z-c)//q); k=KM[m]
        rij=k[(int(z-c)//q)%k.shape[0],X%k.shape[1]].copy(); b=(X>=0)&(X<g.shape[1])
        if 0<=R<g.shape[0]: rij[b]=g[R,X[b]]
        f=max(0,min(1,(9-(y-HOR))/9)); d[y]=(rij+(VER-rij)*f*.8).astype(int)&0xF8
def teken_dingen(d,c,h):
    for n,X,p,u in sorted(SCENE,key=lambda q:-q[2]):
        z=p+c
        if z<26: continue
        s=u*FF/z; sx=W/2+X*FF/z; sy=HOR+h*FF/z; M=stapel(n); m=0; e=s
        while e<.72 and m<len(M)-1: e*=2; m+=1
        a=M[m]; w,hh=a.shape[1]*e,a.shape[0]*e
        if w<1.5 or sx+w<-9 or sx-w>W+9: continue
        x0,y0=int(round(sx-w/2)),int(round(sy-hh)); ww,hw=max(1,int(round(w))),max(1,int(round(hh)))
        xi=np.minimum(((np.arange(ww)+.5)/e).astype(int),a.shape[1]-1); yi=np.minimum(((np.arange(hw)+.5)/e).astype(int),a.shape[0]-1); plak(d,a[yi][:,xi],x0,y0)
# --- lucht en bergen van de goedgekeurde gevechtsachtergrond
def bergrand():
    a=np.array(Image.open(R_+'/../../docs/concept/gevechtsachtergronden/r6/beeld/salterra_2_dag.png').convert('RGB')).astype(int); o=np.zeros((22,W,4),np.uint8); g=a[25:47]
    for x in range(W):
        blauw=(g[:,x,2]-g[:,x,0]>58); ys=np.where(~blauw)[0]; y=21
        while y>=0 and not blauw[y]: y-=1
        o[y+1:,x,:3]=g[y+1:,x]; o[y+1:,x,3]=255
    return o
BE=bergrand()
def lucht(d,t):
    d[:]=0; d[:HOR]=LU[np.minimum(H-1,(np.arange(HOR)*105/HOR).astype(int))]
    for x,y,w,s,v in ((30,3,60,5,2.4),(150,-6,74,12,3.0),(96,24,30,8,1.4),(214,22,34,3,1.6),(8,32,22,2,1.1)): plak(d,WO(w,s),(x+t*v+90)%(W+180)-90,round(y-(60-HOR)*.62))
    plak(d,BE,0,HOR-22)
def spiegel(d):
    """luchtspiegeling: vlak onder de horizon lijkt het zout op water"""
    for j in range(5): d[HOR+j]=((d[HOR-1-2*j]*.55+np.array((190,222,248))*.45).astype(int))&0xF8
def glans(d,c,h,t):
    """aan het eind schuift er een lichte streep over de bakken met zoutwater"""
    q=((t*.55)%1)*150-30
    for x0,p0 in BAK:
        for y in range(HOR+14,H):
            s_=(y-HOR+.5)/h; p=FF/s_-c-int(p0)
            if 2<=p<18:
                for e in range(3):
                    x=q-116+p+e
                    if x0+2<=x<x0+32: X=int(W/2+x*s_); (0<=X<W) and d.__setitem__((y,X),(248,248,248))
F.NM=naamplaat('Salterra'); F.NB=sum(l.shape[1] for l in F.NM)+6*(len(F.NM)-1)
DUUR=5.4
def beeld(t):
    q=max(0,min(1,(t-.1)/3.5)); c=ROUTE*(1-q)**1.8; k=ease((t-2.0)/1.7); h=H0+(H1-H0)*k; d=np.zeros((H,W,3),int)
    lucht(d,t); teken_vloer(d,c,h,t); spiegel(d); teken_dingen(d,c,h); glans(d,c,h,t)
    for X,Y,ww,s,vx,t0 in ((-70,-20,150,11,-230,.15),(110,6,160,12,240,.18),(-60,60,170,13,-260,.3),(90,84,180,14,260,.32),(10,30,130,15,-240,.08)):
        v=max(0,t-t0); plak(d,WO(ww,s),X+vx*v*(1+v),Y+v*v*60)
    F.naam(d,t-3.45,y=128); return np.clip(d,0,255).astype(np.uint8)
if __name__=='__main__':
    U=sys.argv[2]; fps=int(sys.argv[3]) if len(sys.argv)>3 else 60; O=[beeld(i/fps) for i in range(int(DUUR*fps))]
    if fps>=30: F.schrijf(O,U+'/salterra.mp4',4,fps)
    F.vel(O,U+'/salterra_vel.png',20,4); np.save(U+'/salterra.npy',np.array(O))
