"""Ronde 5 van Switi Moksi City: groen met herkenbare blaadjes (Jordi, 31 dec: "de boom van de gym is nog steeds te vlekkerig", palmen "lijken net wat teveel op elkaar
(misschien 2 of 3 verchillende afwisselen?) en de bladeren zijn net niet gedefinieerd genoeg, samen voor de struiken, net teveel een vlek"; parasol: "weer hetzelfde fout als eerst, het perspectief").
Kronen bestaan uit rijen gelijke bladpluimen; de toon verloopt over de hele kroon van licht (linksboven) naar donker (rechtsonder), elke pluim heeft een lichte rand en een donkere onderkant.
python3 switi_natuur5.py <uit.png> = proefvel"""
import sys,math
from switi_natuur4 import *
from switi_natuur4 import LOOF,DIEP,STAM,PALM
BOS=DIEP
BLAADJE=('..#..','.##..','###..','.####','..##.')
def blaadjes(w,h):
    """rooster van 16x16 met losse blaadjes: hoog op het blad, laag in de naad ertussen; hiermee krijgt elke lichtgrens een rand van blaadjes"""
    P=np.full((16,16),-1.0)
    for x,y,s in((0,0,0),(6,2,1),(11,-1,0),(3,5,1),(9,6,0),(14,5,1),(0,10,0),(6,10,1),(12,10,0),(3,14,1),(9,13,1)):
        for j,r in enumerate(BLAADJE):
            for i,k in enumerate(r[::-1] if s else r):
                if k=='#': P[(y+j)%16,(x+i)%16]=1-.35*j
    return np.tile(P,(h//16+1,w//16+1))[:h,:w]
def kroon(w,h,B,R,sterk=.17,naad=2,hol=.45,eiland=5):
    """bladerkroon uit bollen van achter naar voren (x,y,rx,ry). Elke bol is bol belicht van boven, de onderste bollen zijn donkerder; geen losse vlekjes (kleine eilandjes worden opgevuld)."""
    c=C(w,h); T=np.full((h,w),-1); yy,xx=np.mgrid[0:h,0:w]; P=blaadjes(w,h); y0=min(b[1]-b[3] for b in B); y1=max(b[1]+b[3] for b in B)
    for bx,by,rx,ry in B:
        u=(xx+.5-bx)/rx; v=(yy+.5-by)/ry; r2=u*u+v*v; m=r2<1+P*.09; nz=np.sqrt(np.clip(1-r2,0,1)); l=-.22*u-.72*v+.45*nz-hol*((by-y0)/(y1-y0)-.42)+P*sterk
        if naad:
            v2=(yy+.5+naad-by)/ry; s_=((u*u+v2*v2)<1+P*.09)&~m&(T>=0)&(v2<-.2); T[s_]=np.minimum(3,np.maximum(T[s_]+1,2))
        t=np.where(l>.72,0,np.where(l>.12,1,np.where(l>-.42,2,3))); T[m]=t[m]
    for _ in range(2):                                           # eilandjes van 1-3 pixels weg
        for k in range(4):
            z=T==k; gezien=np.zeros_like(z)
            for y,x in np.argwhere(z):
                if gezien[y,x]: continue
                st=[(y,x)]; gezien[y,x]=True; q=[]; 
                while st:
                    a,b=st.pop(); q.append((a,b))
                    for i,j in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                        if 0<=i<h and 0<=j<w and z[i,j] and not gezien[i,j]: gezien[i,j]=True; st.append((i,j))
                if len(q)<eiland:
                    n=[T[i,j] for a,b in q for i,j in((a+1,b),(a-1,b),(a,b+1),(a,b-1)) if 0<=i<h and 0<=j<w and T[i,j]>=0 and T[i,j]!=k]
                    if n: T[tuple(zip(*q))]=max(set(n),key=n.count)
    for t in range(4): c.a[T==t]=(*R[t],255)
    return c
def boom5(R=BOS,w=48,h=56):
    cx=w//2; c=C(w,h); stam(c,cx,h-20,h-2,4,voet=4); rand(c,STAM[4]); pol4(c,cx,h-1,9,R); d=kroon(w,h,[(24,12,12,10),(13,20,11,10),(35,20,11,10),(24,24,13,10),(14,31,11,8),(34,31,11,8),(24,34,11,7)],R,.18,2); c.at(rand(d,R[4]),0,0); return c
BL=('.00.','0112','1123','.22.')
def struik5(bl=None,R=LOOF,w=32,h=24):
    """struik van kleine blaadjes; bloemen met vijf blaadjes en een hart, op vaste plekken tussen het groen"""
    c=kroon(w,h,[(16,7,7.5,6),(8,12,7,6.5),(24,12,7,6.5),(16,13,7,6),(10,17.5,6.5,5),(22,17.5,6.5,5)],R,.24,2,.25); rand(c,R[4])
    if bl:
        for x,y in((8,12),(15,6),(22,10),(13,14),(21,17),(6,18)):
            for X,Y,k in((1,0,0),(0,1,0),(2,1,1),(0,2,1),(1,3,2),(2,2,2),(1,1,3),(1,2,1)): c.p(x+X,y+Y,bl[k] if k<3 else GEELB[1])
    return c
def veer(c,A,B,D_,lang,R,licht):
    """geveerd palmblad: middennerf als boog, losse blaadjes die eraan hangen en naar de punt korter worden; tussen de blaadjes zie je de achtergrond"""
    T=np.linspace(0,1,90); P=[((1-t)**2*A[0]+2*t*(1-t)*B[0]+t*t*D_[0],(1-t)**2*A[1]+2*t*(1-t)*B[1]+t*t*D_[1]) for t in T]; s=1 if D_[0]>=A[0] else -1; L_=0; vor=P[0]; n=0
    for i,(x,y) in enumerate(P):
        L_+=math.hypot(x-vor[0],y-vor[1]); vor=(x,y); t=T[i]
        if L_>=n*3 and t>.08:                                    # om de drie pixels een blaadje van twee breed
            n+=1; m=lang*min(1,.45+t*2.2)*(1-.62*max(0,t-.45)/.55)
            for q in range(int(m)+1):
                X=x+s*q*.55; Y=y+q*.9; k=licht+(0 if q<m*.45 else 1); c.p(round(X),round(Y),R[min(3,k)]); c.p(round(X)-s,round(Y),R[min(3,k+1)])
            for q in range(int(m*.45)): c.p(round(x+s*q*.8),round(y-1-q*.5),R[max(0,licht-1)])
    for i in range(89): c.p(round(P[i][0]),round(P[i][1]),R[max(0,licht-1)])
def stam5(c,x0,y0,x1,y1,b,buig):
    for y in range(y0,y1+1):
        t=(y-y0)/(y1-y0); m=x0+(x1-x0)*t+buig*math.sin(t*math.pi); k=b+(3 if y>y1-2 else 2 if y>y1-4 else 1 if y>y1-8 else 0); m=round(m)
        for x in range(m-k,m+k): f=(x-m+k)/(2*k); q=0 if f<.25 else 1 if f<.6 else 2; q+=(y-y0)%5==4; q=min(3,q+(y<y0+9)); c.p(x,y,STAM[q])
def noten(c,x,y):
    for a,b in((-6,3),(1,4)): X,Y=x+a,y+b; c.r(X+1,Y-1,X+4,Y+5,STAM[4]); c.r(X,Y,X+5,Y+4,STAM[4]); c.r(X+1,Y,X+4,Y+4,STAM[2]); c.r(X+1,Y+1,X+2,Y+2,STAM[0])
def top5(c,x,y,L,R=PALM):
    b=C(c.w,c.h)
    for (mx,my),(ex,ey),l,li in L: q=C(c.w,c.h); veer(q,(x,y),(x+mx,y+my),(x+ex,y+ey),l,R,li); b.at(q,0,0)
    b.r(x-2,y-2,x+2,y+1,R[1]); b.r(x-1,y-2,x,y-1,R[0]); rand(b,R[4]); c.at(b,0,0)
def palmA():
    """kokospalm: hoog, licht gebogen, lange hangende veren"""
    c=C(64,72); stam5(c,32,26,30,70,3,-3); rand(c,STAM[4]); pol4(c,30,71,7); noten(c,32,24)
    top5(c,32,20,[((-7,-15),(-17,-15),6,2),((8,-15),(18,-14),6,2),((-14,-13),(-28,2),8,1),((14,-13),(28,2),8,2),((-11,-5),(-19,14),7,1),((11,-5),(19,14),7,2),((1,-6),(1,14),6,1)]); return c
def palmB():
    """tweelingpalm: twee korte stammen uit één voet, kleinere kronen op verschillende hoogte"""
    c=C(64,72); stam5(c,20,38,30,70,2,-2); stam5(c,42,28,33,70,2,3); rand(c,STAM[4]); pol4(c,32,71,9)
    K=[((-6,-11),(-14,-9),5,2),((6,-11),(14,-9),5,2),((-10,-8),(-18,5),6,1),((10,-8),(18,5),6,2),((-6,-3),(-10,12),5,1),((6,-3),(10,12),5,2)]
    top5(c,42,22,K); top5(c,20,34,K); return c
def palmC():
    """jonge palm: bijna geen stam, brede bladeren die vanaf de grond uitwaaieren"""
    c=C(48,48); stam5(c,24,30,24,46,4,0); rand(c,STAM[4]); pol4(c,24,47,9)
    top5(c,24,28,[((-4,-15),(-12,-22),6,2),((4,-15),(12,-22),6,2),((0,-14),(1,-24),6,1),((-12,-12),(-21,-3),8,1),((12,-12),(21,-3),8,2),((-9,-3),(-16,13),7,1),((9,-3),(16,13),7,2),((-1,-2),(-1,12),5,1)]); return c
def kruin5(c,R=LOOF):
    """kroon van de reuzenboom: 144 breed, op het tegelraster, links en rechts gelijk"""
    B=[(72,16,22,15)]
    B=[]                                                      # gelijke bossen op een raster van 32x16: zelfde tegels komen terug
    for y,A in((16,(0,)),(24,(24,)),(32,(0,48)),(40,(24,)),(48,(0,52)),(56,(26,)),(64,(0,)),(66,(44,))): B+=[(72+s*a,y,20,15) for a in A for s in((1,-1) if a else (1,))]
    d=kroon(c.w,96,B,R,.10,3,.3,30); d.a[:,c.w//2:]=d.a[:,:c.w//2][:,::-1]; rand(d,R[4]); c.at(d,0,0)
def parasol5():
    """de goedgekeurde terrastafel van La Caltura (parasol.terras2, hoek van Emerald) met een doek van stro"""
    import parasol; from switi_geb import STRO_ as S
    o=parasol.terras2('kruk'); H,W=o.a.shape[:2]; m=np.zeros((H,W),bool); m[:31]=parasol.terras(parasol.R3,s=.82,R=15.5,top=8,zr=28,tafel=0,kruk=False,voet=30,H=48).a[:31,:,3]>0; ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); cx=(x0+x1)/2; ty=y0+8; rx=(x1-x0)/2
    for y,x in zip(ys,xs):                                       # banen, licht en omlijning van het goedgekeurde doek in stro
        q=o.a[y,x,:3].astype(int); lum=int(q.sum()); rood_=q[0]-q[2]>60 and q[1]<190
        if lum<300: o.p(int(x),int(y),S[4]); continue
        dx=(x-cx)/rx; k=(1 if dx<.1 else 2) if rood_ else (0 if dx<.5 else 1)
        o.p(int(x),int(y),S[min(3,k)])
    return o
HOUT_=STAM
if __name__=='__main__':
    L=[boom5(),boom5(LOOF),palmA(),palmB(),palmC(),struik5(),struik5(ROZE_),struik5(GEELB),parasol5()]; k=C(144,96); kruin5(k); L.append(k)
    b=Image.new('RGB',(400,190),(168,208,112)); x=4; y=80
    for i,o in enumerate(L):
        if i==8: x,y=4,184
        q=Image.fromarray(o.a.astype('uint8'),'RGBA'); b.paste(q,(x,y-o.h),q); x+=o.w+3
    b.resize((1600,760),0).save(sys.argv[1])
