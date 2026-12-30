"""Zuilcactus en steenstapel met wensvlaggetjes, als vorm in 3D en bekeken in de kijkhoek van de kaart (beeldhouw.py).
Vervangt de platte tekeningen (Jordi, 30 dec: "zijn 2d, perspectief klopt niet"). python3 hoogland.py <uit.png> = vel met alles naast elkaar"""
import math,random
import numpy as np
from eigen import C,hx,HOUT,ROOD,OKER,MAG,WIT
from veld import CACT
from sielo import KEI,TURK,BLW
from beeldhouw import Deel,beeld,buis,ell,samen,scherm
def plaat(r,W,H):
    c=C(W,H); c.a[:]=r['img']; return c
def ribben(mid,n):
    """donkere groeven die langs de zuil omhoog lopen en bovenop bij elkaar komen; mid(P) = hart van de zuil op die plek"""
    def f(r,m):
        P=r['P']; x,z=mid(P); d=np.hypot(P[...,0]-x,P[...,2]-z); a=np.arctan2(P[...,0]-x,P[...,2]-z)/(2*math.pi)*n; k=np.abs(a-np.round(a))
        o=np.zeros(m.shape,int); o[m&(k<.2)&(d>1.8)]=1; o[m&(k>.38)&(r['licht']>.5)&(d>2.5)]=-1; return o
    return f
def cactus(h=48,armen=((-1,13,11),(1,18,9)),bloem=True):
    """h = hoogte van de tekening; armen: (kant, hoogte van de elleboog, lengte omhoog)"""
    R=6.3; top=(h-12)/.857-3; D=[Deel(buis([(0,-3,0),(0,top-R,0)],[R-.5,R]),CACT,tex=ribben(lambda P:(0,0),10),dr=(.82,.50,.26,.05))]
    for s,y,n in armen:
        z=3.5 if s<0 else 1.5; x=s*11.2
        D.append(Deel(buis([(s*3,y,z*.4),(s*8.4,y+.6,z),(x,y+4,z),(x,y+4+n,z)],[3.1,3.3,3.5,3.6],k=1.5),CACT,tex=ribben(lambda P,x=x,z=z:(np.where(P[...,1]>y+3,x,1e3),z),7),dr=(.80,.48,.24,.05)))
    W=32; r=beeld(W,h,D,grond=5,fijn=True); c=plaat(r,W,h)
    if bloem:
        for x,y,z in [(0,top,0)]+[(s*11.2,y+4+n+3.4,3.5 if s<0 else 1.5) for s,y,n in armen]:
            a,b=scherm(x,y,z); X=int(W/2+a); Y=int(h-5-b); g=3 if x==0 else 2
            c.r(X-g+1,Y,X+g-2,Y+1,MAG); c.r(X-g+2,Y-1,X+g-3,Y+2,MAG); c.p(X-1,Y,WIT); c.p(X,Y,hx('f8d868')[0])
    c.los=True; return c
def steen(x,y,z,rx,ry,rz,q):
    """hoekige kei: bol met afgeslagen vlakken"""
    r=random.Random(q); vl=[]
    for i in range(9):
        a=2*math.pi*(i+r.random()*.6)/9; e=(-.2,.35,.7)[i%3]; n=np.array([math.cos(a)*math.cos(e),math.sin(e),math.sin(a)*math.cos(e)]); vl.append((n,.80+.12*r.random()))
    vl.append((np.array([.05,1,.05]),.78)); f0=ell((0,0,0),(1,1,1)); m=min(rx,ry,rz)
    def f(p):
        u=(p-np.array([x,y,z]))/np.array([rx,ry,rz]); o=np.sqrt((u*u).sum(-1))-1
        for n,d in vl: o=np.maximum(o,(u@n)/math.sqrt(n@n)-d)
        return o*m*.8
    return f
RINGEN=((0,12.5,8,5.6,4.2,.2),(6,8.4,6,5.0,3.9,.75),(11.6,4.6,4,4.4,3.5,.3),(16.6,0,1,4.6,3.4,0))
VLAG=(ROOD,OKER,TURK,BLW)
def apacheta(vlaggen=True):
    """hoop losse keien, bovenop een stok; twee lijnen met vlaggetjes lopen naar de grond, links en rechts vóór de hoop"""
    W,H,G=48,48,10; D=[]; rr=random.Random(5)
    for y,ra,n,r_,h_,off in RINGEN:
        for i in range(n):
            a=2*math.pi*(i+off+.22*rr.uniform(-1,1))/n; g=rr.uniform(.84,1.2); D.append(Deel(steen(ra*math.cos(a)*rr.uniform(.94,1.06),y+h_*.6,ra*math.sin(a)*.86,r_*g,h_*rr.uniform(.85,1.15),r_*.92,i*7+int(y*3)+1),KEI,dr=(.74,.46,.24,.06)))
    if vlaggen: D.append(Deel(buis([(0,17,0),(0,34,0)],[.9,.9]),HOUT,dr=(.7,.4,.2,.0)))
    c=plaat(beeld(W,H,D,grond=G,fijn=True),W,H)
    if vlaggen:
        for s,vs in ((-1,(0,1,2)),(1,(3,0,1))):
            A,B=scherm(0,33,0),scherm(s*20,1,9); lijn=[]
            for i in range(41):
                t=i/40; X=int(round(W/2-.5+A[0]+(B[0]-A[0])*t)); Y=int(round(H-G-(A[1]+(B[1]-A[1])*t)+1.5*math.sin(math.pi*t))); lijn.append((X,Y))
            for X,Y in lijn: c.p(X,Y,HOUT[4])
            for q,t in zip(vs,(9,20,31)):                          # elk vlaggetje hangt recht omlaag aan de lijn, met een donkere kant
                X,Y=lijn[t]; K=VLAG[q]; X-=1
                for j,(i0,i1) in enumerate(((0,4),(0,4),(0,3),(1,3),(1,2)) if s<0 else ((-1,3),(-1,3),(0,3),(0,2),(1,2))):      # puntig, waait van de hoop af
                    for i in range(i0,i1): c.p(X+i,Y+1+j,K[4] if j==4 or i==i1-1 else K[1] if i<i0+2 else K[2])
            X,Y=lijn[-1]; c.r(X-1,Y,X+1,Y+1,KEI[4]); c.p(X,Y,KEI[1])
    c.dx=-8; return c                                            # drie cellen breed getekend, twee cellen dicht: midden erop
if __name__=='__main__':
    import sys; from PIL import Image
    import zout,sielo
    from sielo import kei,KLEI,bush,chullpa
    im=Image.new('RGBA',(330,70),(200,176,120,255)); x=4
    for o in (cactus(),cactus(40,((1,9,8),)),cactus(32,(),False),apacheta(),apacheta(False),kei(KLEI,0,32,32),bush(1),chullpa()):
        i=Image.fromarray(o.a.astype('uint8'),'RGBA'); i=i.crop((0,max(0,i.height-66),i.width,i.height)); im.alpha_composite(i,(x,66-i.height)); x+=i.width+3
    im.convert('RGB').resize((im.width*4,im.height*4),0).save(sys.argv[1])
