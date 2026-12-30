# Ronde 2 zonder Gemini: Sunova, Dundragoon, Abra (regional), Mr. Prime met meer beweging
# Jordi (30 dec): "sunova en dundragoon bewegen te weinig, abra is te statisch zonder bewegende staart en mr prime beweegt ook net te weinig"
import os,math,numpy as np
from PIL import Image
from scipy.interpolate import splprep,splev
H=os.path.dirname(os.path.abspath(__file__))+'/'
def laad(n):
    im=Image.open(f'graphics/pokemon/{n}/anim_front.png'); a=np.array(im); return a[:64].copy(),a[64:].copy(),im.getpalette()
def bewaar(n,f1,f2,p):
    o=Image.fromarray(np.vstack([f1,f2]),'P'); o.putpalette(p); o.save(H+n+'_anim_front.png',transparency=0)
def epx(a):
    b=np.repeat(np.repeat(a,2,0),2,1); P=np.pad(a,1); u,d,l,r=P[:-2,1:-1],P[2:,1:-1],P[1:-1,:-2],P[1:-1,2:]
    for (y,x,m,n,o,q) in ((0,0,u,l,d,r),(0,1,u,r,d,l),(1,0,d,l,u,r),(1,1,d,r,u,l)):
        t=b[y::2,x::2]; k=(m==n)&(m!=o)&(n!=q); t[k]=m[k]
    return b
def draai(a,gr,cy,cx,dy=0,dx=0):   # met de klok mee
    b=epx(epx(epx(a))); h=math.radians(gr); o=np.zeros_like(a)
    for y in range(64):
        for x in range(64):
            v,u=y-dy-cy,x-dx-cx; s=round((cy+v*math.cos(h)-u*math.sin(h)+.5)*8-.5); t=round((cx+u*math.cos(h)+v*math.sin(h)+.5)*8-.5)
            if 0<=s<512 and 0<=t<512: o[y,x]=b[s,t]
    return o
def leg(onder,boven): o=onder.copy(); o[boven>0]=boven[boven>0]; return o
# Sunova: bloem zakt 6 px door de steel, blaadjes blijven staan
f,q,p=laad('sunova'); bl=f.copy(); bl[54:]=0; st=f.copy(); st[:51]=0; b=np.zeros_like(f); b[6:]=bl[:-6]; b[60:]=0
q=leg(st,b); bewaar('sunova',f,q,p)
# Dundragoon: vleugels slaan omlaag, het hele lijf gaat daardoor omhoog
f,_,p=laad('dundragoon'); m=np.zeros((64,64),bool)
s0={**{y:28 for y in range(0,10)},**{y:26 for y in range(10,18)},18:28,19:32,20:33,21:34,22:34,23:34,24:35}
for y,x in s0.items(): m[y,x:]=f[y,x:]>0
lijf=np.where(m,0,f); w=np.where(m,f,0); klein=w.copy(); groot=w.copy()
for y in range(64):
    g=37 if y<13 else 37 if y<16 else 36 if y<18 else 34; klein[y,g:]=0; groot[y,:g]=0
UP=4; o=np.zeros_like(f); L=np.zeros_like(f); L[:-UP]=lijf[UP:]
q=leg(draai(klein,38,21,31,-UP),L); q=leg(q,draai(groot,48,22,36,-UP)); import scipy.ndimage as nd
l,_c=nd.label(q>0,np.ones((3,3))); q[l!=np.bincount(l[l>0]).argmax()]=0
for y in range(8,24):   # open rug na het weghalen van de vleugels: zwarte rand
    for x in range(22,50):
        if q[y,x] in (2,3,4,5,8) and L[y,x] and (q[y-1,x]==0 or q[y,x+1]==0): q[y,x]=1
bewaar('dundragoon',f,q,p)
# Abra: eigen staart (zelfde pixels langs een nieuwe kromme)
f,q0,p=laad('abra_regional'); q=q0.copy(); q[24:44,46:]=0; q[44:,47:]=0; q[58:]=0
oud=[(46,47),(49.5,48.3),(52,50.5),(53.6,53.5),(53,56.3),(50,58.6),(45,60.2),(38,60.9),(31,60.4),(27,59.9),(23,61)]
nw=[(46,47),(50,46),(54,43.5),(58,43),(60.5,46),(60,51),(56,55.5),(50,58.5),(43,60.5),(38,59.5),(34,56.5)]
def lijn(P): t,_=splprep(np.array(P,float).T,s=0); u=np.linspace(0,1,1500); a=np.array(splev(u,t)).T; d=np.array(splev(u,t,der=1)).T; return a,d/np.linalg.norm(d,axis=1)[:,None]
A,DA=lijn(oud); B,DB=lijn(nw); fe=epx(epx(epx(f))); t2=np.zeros_like(f)
for y in range(64):
    for x in range(64):
        e=np.array([x,y])-B; k=int(np.argmin((e**2).sum(1))); d=e[k]@np.array([-DB[k][1],DB[k][0]])
        if abs(d)>2.6 or abs(e[k]@DB[k])>.8 : continue
        g=A[k]+d*np.array([-DA[k][1],DA[k][0]]); c=np.round((g+.5)*8-.5).astype(int)
        if 0<=c[0]<512 and 0<=c[1]<512 : t2[y,x]=fe[c[1],c[0]]
r=t2.copy()   # onderrand van de staart dicht
for y in range(63):
    for x in range(64):
        if t2[y,x] in (2,6,7,9,10) and t2[y+1,x]==0: r[y,x]=3
t2=r; q=leg(t2,q); bewaar('abra_regional',f,q,p)
# Mr. Prime: ogen van frame 1, bovenlijf 3 px door de knieen, oren slaan op
f,q,p=laad('mr_prime'); q[14:21,22:50]=f[14:21,22:50]
b=np.zeros_like(q); b[3:49]=q[:46]; b[49:]=q[49:]; bewaar('mr_prime',f,b,p)
