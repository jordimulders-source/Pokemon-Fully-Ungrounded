"""Proef: twee varianten van het sfeerbeeld van La Caltura als film. Niet in de ROM.
python3 tools/concept/sfeerfilm.py A|B <uitmap> [loop.npy]  (loop.npy = spelbeelden van het binnenlopen, 60 per seconde)"""
import sys,math,subprocess,functools
import numpy as np
from PIL import Image
from sfeerbeeld import *
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def uit(t): t=max(0,min(1,t)); return 1-(1-t)**3
def in_(t): t=max(0,min(1,t)); return t**3
LU=lucht(H).a[...,:3]; BE=bergen().a; KLO,INFO=kloof(); KLA=KLO.a
def plak(d,o,x,y):
    """beeld o (RGBA) op d (RGB)"""
    x,y=int(round(x)),int(round(y)); h,w=o.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(d.shape[1],x+w),min(d.shape[0],y+h)
    if x1<=x0 or y1<=y0: return
    s=o[y0-y:y1-y,x0-x:x1-x]; k=s[...,3]>0; d[y0:y1,x0:x1][k]=s[k][:,:3]
@functools.lru_cache(None)
def KAB(w,kl=0): return kabine(w,[ROOD,BLW,OKER][kl])
@functools.lru_cache(None)
def WO(w,s): return wolk(w,s).a
MAST=mast(66).a
# --- het water: smalle lichte strepen die met de stroom mee naar beneden komen; langzamer in de verte
def waterkaart():
    M=np.zeros((H,W),bool); U=np.zeros((H,W)); V=np.zeros((H,W))
    kl={tuple(c) for c in WAT[2:4]}
    for y in range(82,H):
        m,b=rivierx(y)
        for x in range(W):
            if KLA[y,x,3] and tuple(KLA[y,x,:3]) in kl: M[y,x]=1; U[y,x]=(x-m)/b; V[y,x]=26*math.log((y-78)/4)   # V loopt gelijk op met de afstand
    return M,U,V
WM,WU,WV=waterkaart()
BAAN=[(random.Random(i*13).uniform(-.85,.85),random.Random(i*13+1).uniform(0,1),random.Random(i*13+2).uniform(.10,.22),random.Random(i+99).choice((0,0,1))) for i in range(26)]
def water(d,t):
    for u,f,br,wit in BAAN:
        v0=((f*80+t*13)%84); L=5+6*br*4
        k=WM&(np.abs(WU-u-.06*np.sin(WV*.35+f*9))<br*.42)&(np.abs(WV-v0)<L/2)
        k&=np.arange(H)[:,None]>84; d[k]=WAT[0] if wit else WAT[1]; k[:122]=0; d[k]=WAT[1]
# --- kabelbaan: van linksboven dichtbij naar het station ver in de stad; diepte z, 1 = vlak voor de camera
EIND=(172,56)
def kabelpunt(z,x0=-6,y0=-4):
    """z=1 dichtbij .. 0 bij het verre station; kabel hangt door"""
    p=z**1.0; return EIND[0]+(x0-EIND[0])*p, EIND[1]+(y0-EIND[1])*p+14*math.sin(math.pi*p)*.55
def lijn(d,P,k):
    for a,b in zip(P,P[1:]):
        n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))+1
        for i in range(n+1):
            x,y=int(round(a[0]+(b[0]-a[0])*i/n)),int(round(a[1]+(b[1]-a[1])*i/n))
            if 0<=x<W and 0<=y<H: d[y,x]=k
MATEN=tuple(range(7,49))
def hang(d,x,y,w,kl=0):
    w=min(MATEN,key=lambda q:abs(q-w)); o=KAB(w,kl); plak(d,o.a,x-o.haak[0],y-(1 if w>12 else 0))
def kabels(d,t,dy=0,grote=True):
    """rode baan het dal in, en verderop een blauwe van rand naar rand"""
    B=[(x,57+7*math.sin(math.pi*(x-96)/62)+dy) for x in range(96,159)]; lijn(d,B,STEEN[3])
    for q in ((t*.07)%1,(t*.07+.5)%1): i=q*62; hang(d,96+i,57+7*math.sin(math.pi*q)+dy,7,1)
    P=[(x,38-x*.02+ (x-0)*0+22*math.sin(math.pi*(x+30)/300)*.5+dy) for x in range(-2,W+2)]
def wolken_(d,t,dy=0,achter=True):
    for x,y,w,s,v in ((18,8,46,2,2.2),(196,4,58,5,2.8),(92,26,26,8,1.4),(150,2,30,3,1.8)) if achter else ():
        o=WO(w,s); X=(x+t*v+80)%(W+160)-80; plak(d,o,X,y+dy)
# --- plaatsnaam in letters van het spel, twee keer zo groot, met schaduw
def naamplaat(t='La Caltura',s=2):
    im=np.array(Image.open(R_+'/../../graphics/fonts/latin_normal.png')); L=[]; 
    for ch in t:
        k=0 if ch==' ' else (0xBB+ord(ch)-65 if ch<'a' else 0xD5+ord(ch)-97); g=im[k//16*16:k//16*16+16,k%16*16:k%16*16+16]; m=g==2
        if ch==' ': m=np.zeros((16,5),bool)
        else: xs=np.where(m.any(0))[0]; m=m[:,xs[0]:xs[-1]+1]
        L.append(np.kron(m,np.ones((s,s),bool)))
    return L
NM=naamplaat(); NB=sum(l.shape[1] for l in NM)+6*(len(NM)-1)
def naam(d,t,x=None,y=126):
    """letter voor letter omhoog in beeld"""
    x=(W-NB)//2 if x is None else x; donker=np.array((40,24,56))
    for i,l in enumerate(NM):
        q=(t-i*.035)/.22
        if q>0:
            Y=int(y+round((1-uit(q))*10)); h,w=l.shape; vol=q>.35
            G=np.pad(l,3); O=np.zeros_like(G)
            for a in range(-2,3):
                for b in range(-2,4):
                    if a*a+b*b<=6: O|=np.roll(np.roll(G,a,1),b,0)
            y0,x0=Y-3,x-3; hh,ww=G.shape
            if vol: d[y0:y0+hh,x0:x0+ww][O[:max(0,H-y0)]]=donker; d[y0:y0+hh,x0:x0+ww][G[:max(0,H-y0)]]=(248,248,248)
        x+=l.shape[1]+6
def vaag(d,q,k=(248,248,248)): return (d+(np.array(k)-d)*q).astype(int)&0xF8 if q>0 else d
# --- variant A: een stilstaand beeld waarin dingen bewegen
def basis(t,berg=0,land=0,lucht_=0):
    d=LU.copy(); wolken_(d,t,lucht_); plak(d,BE,0,berg); plak(d,KLA,0,land); return d
def beeldA(t):
    d=basis(t); water(d,t); kabels(d,t)
    P=[(x,20+x*.10+15*math.sin(math.pi*x/W)) for x in range(0,W)]                                   # grote baan voorlangs, van rand naar rand
    lijn(d,P,STEEN[4]); x=-14+t*26; hang(d,x,20+x*.10+15*math.sin(math.pi*max(0,min(1,x/W))),26)
    x+=136; hang(d,x,20+x*.10+15*math.sin(math.pi*max(0,min(1,x/W))),26)
    naam(d,t-.45); return d
# --- variant B: mee met de kabelbaan, door de wolken, en dan ligt de stad er
def beeldB(t):
    """0-1,3 s: in de wolken achter de cabine aan; 1,3-3,4 s: wolken wijken, de camera zakt van de bergtop de kloof in en de cabine glijdt vooruit; dan de naam"""
    p=ease((t-1.0)/2.3); dy=round((1-p)*150)                           # land komt van onderen omhoog
    d=LU.copy(); wolken_(d,t,round((1-p)*30)); plak(d,BE,0,round((1-p)*62)); 
    L=LU.shape and np.zeros((H,W,4),np.uint8); L[...]=KLA; s=L[...,:3].copy(); 
    if dy<100: water(s,t); L[...,:3]=np.where(L[...,3:]>0,s,L[...,:3]); 
    plak(d,L,0,dy)
    if dy<90: kabels(d,t,dy)
    # de rode kabel: loopt van boven de camera naar het verre station
    e=EIND[0],EIND[1]+dy*.92; boven=(118,-30)
    zc=1-ease((t-1.15)/2.6)*.93; 
    def pt(z): x=e[0]+(boven[0]-e[0])*z; y=e[1]+(boven[1]-e[1])*z+16*math.sin(math.pi*z)*(1-z*.4); return x,y
    lijn(d,[pt(i/40) for i in range(41)],STEEN[4]); 
    zw=.62*zc-.02; w=7+(zc**1.7)*41; x,y=pt(zw)
    zwaai=math.sin(t*3.1)*1.6*zc; y_in=(1-uit(t/.8))*-70               # komt van boven in beeld
    hang(d,x+zwaai,y+y_in*(t<.8),w)
    # wolkenbanken vlak voor de camera
    for X,Y,ww,s,vx,t0 in ((-70,-10,150,11,-150,.35),(150,16,160,12,170,.4),(-60,70,170,13,-190,.75),(90,100,180,14,190,.8),(-20,44,110,15,-150,.3)):
        q=max(0,t-t0); g=1+q*.0; plak(d,WO(ww,s),X+vx*q*(1+q)+t*8*(1 if vx>0 else -1),Y+q*q*70-t*6)
    naam(d,t-3.15); return d
def schuif(a,b,q):
    """overgang: een snelle wolkenveeg; a verdwijnt achter de wolken, b komt eronderuit"""
    r=q*(W+190)-150; d=a.copy(); k=int(r+75); 
    if k>0: d[:,:min(W,k)]=b[:,:min(W,k)]
    for i,(y,w,s) in enumerate(((-30,130,31),(22,140,32),(70,130,33),(112,150,34))):
        plak(d,WO(w,s),r+(i%2)*14-6,y)
        plak(d,WO(w,s+7),r+18-(i%2)*14,y+22)
    return d
def film(v,L):
    """L = spelbeelden 60 fps; geeft beelden 30 fps"""
    f=beeldA if v=='A' else beeldB; duur=3.6 if v=='A' else 5.4; ov=.42; O=[]; N=int(duur*30); n=int(ov*30)
    if L is not None: ink,terug=L; O+=[x for x in ink]
    else: ink=terug=None
    for i in range(N):
        d=np.clip(f(i/30),0,255).astype(np.uint8)
        if ink is not None and i<n: d=schuif(ink[-1],d,(i+1)/n)
        if terug is not None and i>=N-n: d=schuif(d,terug[0],(i-N+n+1)/n)
        O.append(d.astype(np.uint8))
    if terug is not None: O+=[x for x in terug]
    return O
def schrijf(O,p,s=3,fps=30):
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*s}x{H*s}','-r',str(fps),'-i','-','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',p],stdin=subprocess.PIPE)
    for d in O: q.stdin.write(np.repeat(np.repeat(d,s,0),s,1).tobytes())
    q.stdin.close(); q.wait()
def vel(O,p,n=20,k=5):
    im=Image.new('RGB',(k*244,(n+k-1)//k*164),(255,0,255))
    for i in range(n): im.paste(Image.fromarray(O[i*(len(O)-1)//(n-1)]),(i%k*244,i//k*164))
    im.save(p)
if __name__=='__main__':
    v,uitm=sys.argv[1:3]; L=None
    if len(sys.argv)>3: from sfeerloop import knip; L=knip(sys.argv[3])
    O=film(v,L); schrijf(O,f'{uitm}/{v}.mp4'); vel(O if L is None else O[len(L[0]):len(O)-len(L[1])],f'{uitm}/{v}_vel.png'); print(len(O)/30)
