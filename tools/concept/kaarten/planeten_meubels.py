"""Meubels van gym 8 als volume (bouwdoos binnen.py): bovenvlak, voorkant, schaduw. Vel: python3 -B planeten_meubels.py uit.png
Inrichting volgens docs/concept/kaarten/gyms/zalen/INRICHTING.md: weinig, ver uit elkaar, elk ding met een functie."""
import sys
from planeten_decor import *
from binnen import V,rij,nerf,kast,tafel,stoel,plant,bovenop
def voet(v,cx,cy,rx,h):
    """ronde sokkel: koperen rand boven en onder, donkerblauw ertussen"""
    v.cil(cx,cy,rx,rx*.55,0,3,GOUD); v.cil(cx,cy,rx-1.2,(rx-1.2)*.55,3,h-2,NACHT,lambda q:np.where(rij(q.x)%5==0,.8,0)); v.cil(cx,cy,rx,rx*.55,h-2,h,GOUD)
def koker(v,a,b,r,R,stof=None):
    """rechte buis met platte uiteinden van a naar b"""
    A=np.array([a[0]+1,a[1]+v.h+1,a[2]],float); B=np.array([b[0]+1,b[1]+v.h+1,b[2]],float); d=B-A; L=np.linalg.norm(d); d/=L
    def f(x,y,z):
        X,Y,Z=x-A[0],y-A[1],z-A[2]; t=X*d[0]+Y*d[1]+Z*d[2]; return np.maximum(np.sqrt(np.maximum(0,X*X+Y*Y+Z*Z-t*t))-r,np.maximum(-t,t-L))
    v.zet(f,stof,R,x=(min(A[0],B[0])-r-1,max(A[0],B[0])+r+1),z=(max(0,min(a[2],b[2])-r-1),max(a[2],b[2])+r+1))
def kijker3():
    """koperen kijker op een ronde sokkel, wijst schuin de ruimte in; voet 2x1"""
    v=V(38,16,44); voet(v,14,8.5,9.5,9); v.cil(14,8.5,3.4,2.4,9,17,HOUT); v.bol(14,8.5,18,4.6,3.4,3.6,GOUD)
    P=lambda t:(5+27*t,13-10*t,12+17*t)                          # as van de kijker: van het oog linksvoor naar de lens rechtsachter
    koker(v,P(0),P(.08),3,GOUD); koker(v,P(.08),P(.34),2.5,NACHT); koker(v,P(.34),P(.42),4,GOUD); koker(v,P(.42),P(.80),3.8,NACHT); koker(v,P(.80),P(1),5.2,GOUD)
    c=v.af(NACHT[4]); return c
def orrery3():
    """planetenmodel op een ronde kast, met een zwengel; voet 2x1"""
    v=V(34,18,34); voet(v,17,9.5,13.5,13); v.cil(17,9.5,10.4,5.6,13,13.6,NACHT,lambda q:np.where(np.abs(np.hypot((q.x-18)/10.4,(q.y-44.5)/5.6)-.72)<.09,-1.2,.6))
    v.cil(17,9.5,1.4,1.2,13,25,GOUD); v.bol(17,9.5,26,4.6,3.2,4,GLOED,schaduw=False)
    for a,b,h,r,R in ((-12.5,1.5,21,3.6,HERA),(12,3,18,3.8,ROOD),(8,-3,25,2.6,TURK)): v.buis([(17,9.5,h),(17+a,9.5+b,h)],.8,GOUD,schaduw=False); v.bol(17+a,9.5+b,h+1.5,r,r*.7,r*.86,R,schaduw=False)
    v.buis([(29,14,8),(33,14.5,8)],1,GOUD); v.buis([(33,14.5,8),(33,14.5,4)],1.2,HOUT); return v.af(NACHT[4])
def ring3():
    """poort: dikke koperen ring op een stenen voetstuk met een trede, sterrenkolk erin; voet 2x1"""
    v=V(34,16,42); v.doos(2,32,3,16,0,3,STEEN); v.doos(5,29,4,13,3,6,STEEN); cx,cz,R=17+1,22,13.2; Y=8+42+1
    v.zet(lambda x,y,z:np.maximum(np.abs(np.hypot(x-cx,z-cz)-R)-2.7,np.abs(y-Y)-3.6),lambda q:np.where(np.abs((np.arctan2(q.z-cz,q.x-cx)/(math.pi/4)+8.5)%1-.5)>.43,1.1,np.where(q.ny>.6,.35,0)),GOUD,x=(0,36),z=(4,40))
    def kolk(q):
        i,j=q.x-cx,cz-q.z; r=np.hypot(i,j); w=np.cos(2*np.arctan2(j,i)+r*.62); return np.where(r<1.9,-3,np.where(w>.55,0,np.where(w>.05,1,np.where(w>-.5,2,3)))),[KOLK],np.zeros(len(r),int)
    KOLK=[RUIMTE[0],PAARS[1],PAARS[2],NACHT[2],NACHT[3]]
    v.zet(lambda x,y,z:np.maximum(np.hypot(x-cx,z-cz)-R+1.5,np.abs(y-Y)-.6),lambda q:(lambda d,a,b:(d-.05,a,b))(*kolk(q)),KOLK,x=(0,36),z=(4,40),schaduw=False)
    c=v.af(NACHT[4])
    a=c.a; h,w=a.shape[:2]                                       # kolk zonder belichting: de kleuren zelf
    for y in range(h):
        for x in range(w):
            i,j=x+.5-cx,(y+.5)-(Y-cz); r=math.hypot(i,j)
            if r<R-2.6: k=math.cos(2*math.atan2(j,i)+r*.62); c.p(x,y,RUIMTE[0] if r<1.8 else PAARS[1] if k>.55 else PAARS[2] if k>.05 else NACHT[2] if k>-.5 else NACHT[3])
    return c
def kast3(seed=1): return kast(2,HOUT,'boeken',30,seed)
def tafel3():
    """schrijftafel met een uitgerolde sterrenkaart"""
    k=C(22,9); k.r(0,0,21,8,NACHT[4]); k.r(1,1,20,7,NACHT[2]); S=[(4,5),(8,2),(12,4),(16,2),(18,6)]
    for a,b in zip(S,S[1:]): lijntje(k,*a,*b,NACHT[0])
    for x,y in S: k.p(x,y,WIT)
    k.r(0,0,1,8,KALK[1]); k.r(20,0,21,8,KALK[1]); c=tafel(2,HOUT); c.at(k,4,5); return c
def plant3(): return plant('palm',HERA)
if __name__=='__main__':
    O=[kijker3(),orrery3(),ring3(),kast3(),tafel3(),stoel(HOUT,NACHT),plant3()]; S=C(300,60); S.r(0,0,299,59,VLOER8[1]); x=4
    for o in O: S.at(o,x,56-o.h); x+=o.w+6
    Image.fromarray(S.a[...,:3]).resize((1500,300),0).save(sys.argv[1])
