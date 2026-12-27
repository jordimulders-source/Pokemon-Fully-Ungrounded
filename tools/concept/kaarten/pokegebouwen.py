"""Gebouwen in de vorm van onze Pokemon (idee: de Seviper van de Battle Pike). Kleuren komen uit de frontsprites.
python3 tools/concept/kaarten/pokegebouwen.py <map> [naam ...]"""
import sys,os
from beeldhouw import *
STEEN=hx('f0ecdc d8d0bc b8ac98 90847c 645a60 3c3444'); HOUT=hx('e0b070 c48a5a a0663e 70442c 42281c')
DONK=hx('483048 30203c 201430 100820')
def trap(x,b,z,n=3,h=4,d=7,R=STEEN):
    """treden voor de deur, laagste vooraan"""
    return [Deel(doos((x,h*(n-i)/2-1,z+d*i),(b/2+2*i,h*(n-i)/2+1,d)),R,trede,dr=(.7,.4,.2)) for i in range(n)]
def trede(r,m):
    """bovenvlak licht, stootbord donker, lichte neus"""
    o=np.zeros(m.shape,int); v=m&(r['N'][...,2]>.6); o[v]=2; o[v&(r['P'][...,1]%4<1)]=3; return o
def gang(r,D):
    """donkere opening: bovenin het donkerst, onderin een stukje vloer"""
    k=[i for i,d in enumerate(D) if d.R is DONK][0]; m=ergens(r,k)
    if not m.any(): return
    y=np.nonzero(m)[0]; a,b=y.min(),y.max(); yy=np.mgrid[0:r['H'],0:r['W']][0]
    for i,t in ((3,0),(2,.45),(1,.7),(0,.86)): doe(r,m&(yy>=a+(b-a)*t),DONK[i])
    doe(r,m&~np.roll(m,3,1)&(yy>a+6),DONK[3])
# ---- Gengas: grijnzende bol, ingang door de tanden
def gengas():
    R=hx('e8c0c8 cc7c8c b04864 8c3155 6c2c48 4c2038 2c1020'); K=hx('d0ccc8 b0aeac 888784 646360 444442 242028'); cy=64; dr=(1.2,.97,.76,.46,.21); bol=ell((0,cy,0),(74,66,60))
    oor=spiegel(buis([(36,cy+42,-4),(53,cy+64,-8),(70,cy+80,-14)],[21,11,1.5])); kuif=samen(buis([(-2,cy+60,8),(-18,cy+76,2),(-34,cy+80,-8)],[14,8,1.5]),buis([(6,cy+60,4),(18,cy+74,0),(32,cy+76,-10)],[13,7,1.5]),k=4)
    wenk=spiegel(buis([(3,cy+20,60),(26,cy+29,55),(52,cy+40,36)],[5,7,3]))
    def midden(x): return cy-22+(x/54)**2*30
    def mond(p): x,y=p[:,0],p[:,1]; h=19*np.sqrt(np.clip(1-(x/60)**2,0,1)); return np.maximum(np.abs(y-midden(x))-h,-p[:,2])*.7
    kin=ell((0,3,10),(46,19,50)); lijf=min_(samen(bol,oor,kuif,kin,k=11),lambda p:np.maximum(mond(p),-(bol(p)+15)),poort(0,34,46,20,90)); binnen=lambda p: bol(p)+8
    def tex(r,m):
        P=r['P']; o=np.zeros(m.shape,int); x,y,z=P[...,0],P[...,1]-cy,P[...,2]
        band=(y>27+5*np.sin(x/11)-(x/40)**2*2)&(y<41+4*np.sin(x/9+2)-(x/50)**2*3)&(z>0); o[band&m]=1                      # donkere band over het voorhoofd
        wolk=(np.sin(x/17+y/9)+np.sin(x/9-y/14+2)+np.sin(z/11+y/6))>1.55; o[wolk&m&~band&(y<60)]=1
        for a,b,c in ((-62,-6,6),(60,2,6),(-50,-44,5),(45,-46,6),(-48,46,4),(30,50,5),(64,-22,4),(-14,55,4)):     # kraters
            d=np.hypot((x-a),(y-b)*1.1); f=z>-14; o[m&f&(d<c)]=1; o[m&f&(np.abs(d-c)<.9)&(y<b)]=-1; o[m&f&(np.abs(d-c)<.9)&(y>b)]=2
        return o
    D=[Deel(lijf,R,tex,dr=dr),Deel(min_(binnen,poort(0,34,46,20,90)),hx('fff6ff f0e8f4 d0c0d8 9c84ac 604860'),dr=(.42,.28,.14,.04)),Deel(wenk,R,vlak=1,dr=dr),Deel(poort(0,33,45,-6,50),DONK,dr=(9,9,.2),schaduw=0)]
    D.append(Deel(samen(doos((0,1,70),(13,1.5,18),1),doos((0,3,58),(13,2.5,10),1)),hx('f8a0a8 e06878 b84058 802840 501828'),lambda r,m:np.where(m&(np.abs(r['P'][...,0])<1.2),1,0),dr=(.8,.5,.3,.1)))          # tong als loper
    D.append(Deel(min_(lambda p:np.maximum(poort(0,46,52,10,80)(p),samen(bol,kin,k=11)(p)-2.5),poort(0,34,46,0,90)),hx('f8a0a8 e06878 b84058 802840 501828'),groeven('y',99),dr=(.8,.55,.3,.1)))      # tandvlees om de ingang
    for (a,z,g,s) in ((-72,40,13,1),(74,34,15,2),(-48,66,8,3),(52,64,9,4)): D.append(Deel(ell((a,g*.6,z),(g,g*.86,g*.9)),K,cellen(9,s,b=1.0)))
    r=beeld(192,208,D,grond=52,contour=(24,8,20)); gang(r,D); P=r['P']; X,Y=naar(r); t=ergens(r,1); x=P[...,0]
    for a in (24,33,42,50): doe(r,t&(np.abs(np.abs(x)-a)<.55),(156,132,172))
    doe(r,t&(np.abs(P[...,1]-midden(x))<.6),(156,132,172))
    for s in (-1,1):                                                 # ogen: schuin en rood, met pupil
        q=lambda *p:vlak2(r,[(s*a,b) for a,b in p]); E=q((8,36),(39,52),(40,41),(33,31),(17,28)); ok=ergens(r,0)|ergens(r,2); doe(r,groei(E,2)&ok,R[5]); doe(r,groei(E)&ok,R[6]); doe(r,E,(248,88,88)); doe(r,q((15,36),(38,48),(38,44),(25,35)),(248,144,144)); doe(r,E&(Y<33),(192,48,64)); e=vlak2(r,[(s*25+a,b) for a,b in ((-4,46),(4,50),(4,33),(-1,31),(-4,33))])&E; doe(r,e,(16,8,16)); doe(r,vlak2(r,[(s*25+a,b) for a,b in ((-3,42),(0,42),(0,38),(-3,38))])&E,(248,248,248))
    return r
# ---- Sipmate: kalebas als eethuis; mond = deur, ogen = ramen, rand en rietje op het dak
def sipmate():
    R=hx('e0ac78 c48a5a a0663e 8c5230 70442c 42281c'); M=hx('f8f8f8 d6d6d7 a2a3a3 78787c 505054'); G=hx('b8e070 8cb85c 5c8c40 3c6430 2c461f'); cy=60
    bol=lambda p: glad(ell((0,cy-6,0),(68,58,56))(p),ell((0,cy+30,0),(46,40,40))(p),16)
    oor=spiegel(buis([(40,cy+40,0),(54,cy+56,-2),(56,cy+74,-4)],[15,10,2])); arm=spiegel(ell((66,cy-16,18),(15,20,16))); voet=spiegel(ell((36,5,44),(19,11,17)))
    neus=samen(ell((0,cy+6,56),(8,14,9)),ell((0,cy-3,60),(13,9,10)),k=5); top=cy+72
    def nerf(r,m):
        o=groeven('a',31,1.3,licht=False)(r,m); P=r['P']; o[(P[...,1]>cy+52)|(P[...,1]<26)]=0; o[np.hypot(P[...,0],P[...,1]-cy)<48]*=(P[...,2][np.hypot(P[...,0],P[...,1]-cy)<48]<20)
        a=np.floor(P[...,0]/5); b=np.floor(P[...,1]/6); s=np.sin(a*12.9+b*78.2)*43758%1; o[(s<.13)&m&(P[...,1]%6<1.1)]=1; o[(s<.05)&m&(P[...,1]%6>=5)]=-1; return o
    mondje=lambda p: np.maximum(np.minimum(np.maximum(np.hypot(p[:,0]/33,(p[:,1]-(39+(p[:,0]/30)**2*7))/27)*27-27,p[:,1]-(39+(p[:,0]/30)**2*7)),np.maximum(np.abs(p[:,0])-16,p[:,1]-36))*.7,18-p[:,2])
    lip=lambda p: np.maximum(np.maximum(mondje(p*V(.9,1,1)+V(0,-1.5,0))-1.5,bol(p)-2.5),-mondje(p))
    lijf=min_(samen(bol,lambda p:oor(p),k=8),mondje,cil((0,top-8,0),29,40))
    D=[Deel(lijf,R,nerf,dr=(.92,.70,.46,.26,.10)),Deel(arm,R,dr=(.92,.70,.46,.26,.10)),Deel(voet,R,dr=(.92,.70,.46,.26,.10)),Deel(neus,R,dr=(.90,.66,.42,.22,.1)),
       Deel(min_(cil((0,top-9,0),36,12,3),cil((0,top-6,0),29,30)),M,dr=(.8,.55,.35,.15),lijn=None),Deel(lambda p: np.maximum(ell((0,top-6,0),(29.5,8,29.5))(p),0*p[:,0]-99),G,cellen(5,5,b=.9)),
       Deel(buis([(12,top-4,4),(24,top+22,-4),(33,top+34,-6),(52,top+44,-6)],[4,4,4,4]),M,dr=(.78,.5,.3,.12)),Deel(ell((56,top+46,-6),(8,5,6)),M,dr=(.78,.5,.3,.12)),
       Deel(lambda p:np.maximum(np.minimum(bol(p)+4,poort(0,31,34,0,46)(p)),np.maximum(np.maximum(np.abs(p[:,0])-36,p[:,1]-50),-p[:,2]))*.8,DONK,dr=(9,9,.2),schaduw=0),Deel(lip,R,dr=(.80,.55,.36,.18,.08))]
    D+=trap(0,30,54,2,4,9,HOUT)
    r=beeld(192,232,D,contour=(16,8,8)); gang(r,D); X,Y=naar(r); P=r['P']
    for s in (-1,1):                                                  # ogen: groene ramen met kozijn
        c=s*31; ey=50; d=np.hypot((X-c)/12.5,(Y-ey)/14); lf=ergens(r,0); doe(r,(d<1.16)&lf,R[5]); doe(r,(d<1.08)&lf,R[1]); doe(r,(d<.93)&lf,R[5]); g=(d<.86)&lf; doe(r,g,G[2]); doe(r,g&(X-c+Y-ey>3),G[1]); doe(r,g&(X-c+Y-ey>11),G[0]); doe(r,g&((np.abs(X-c)<1)|(np.abs(Y-ey)<1)),R[5]); doe(r,g&(np.abs(X-c+Y-ey-7)<1.1)&(np.abs(X-c)>1)&(np.abs(Y-ey)>1),(232,248,184))
    return r
# ---- Salticonda: opgerolde zoutslang als toren, ingang in de onderste ring
def salticonda():
    R=hx('fcfaf0 e8e0cc d4c8a8 b8a880 908060 645640 3c3028'); T=hx('d0fcf0 88e4dc 60ccc0 2c9498 185c68 103840'); dr=(.88,.70,.48,.28,.12); zout=cellen(20,7,(1.2,.8,1.2),b=.9)
    def knik(r,m):
        o=zout(r,m); return o
    D=[]; ringen=[(0,0,15,80,34,58,15,-3),(3,29,29,66,30,48,14,3),(-2,55,55,52,27,38,13,-3),(2,78,78,39,24,29,12,3)]
    for cx,_,y,rx,ry,rz,h,gr in ringen: D.append(Deel(draai(ell((cx,y,0),(rx,h+5,rz)),(cx,y,0),'z',gr),R,knik,dr=dr))
    D[0]=Deel(min_(D[0].f,poort(0,32,40,20,90)),R,knik,dr=dr)
    for i,(cx,y,rx,rz,gr) in enumerate(((1,26,67,50,2),(0,44,54,40,-2),(0,68,41,31,2))): D.append(Deel(min_(draai(ring((cx,y,0),rx-3,3.8,rz=rz-3),(cx,y,0),'z',gr),poort(0,44,46,0,90)),T,groeven('a',9,1.2),dr=(.84,.6,.34,.14)))
    hals=buis([(2,80,-4),(1,96,-6),(0,112,-2)],[27,25,25]); kop=samen(ell((0,122,0),(35,25,29)),ell((0,112,20),(27,14,23)),k=10); D.append(Deel(samen(hals,kop,k=8),R,knik,dr=dr))
    D.append(Deel(ring((0,97,-5),25,3.6),T,groeven('a',9,1.2),dr=(.84,.6,.34,.14)))
    D.append(Deel(buis(boog(lambda t:(70+22*math.sin(t*2.2),8+34*t*t,20-10*t)),[9-.55*i for i in range(14)]),R,groeven('y',7,1),dr=dr)); D.append(Deel(buis([(87,40,10),(90,50,10)],[3.6,1]),T,dr=dr))
    F=samen(min_(poort(0,44,46,44,62),poort(0,32,40,0,90))); D.append(Deel(F,R,stenen(11,7),dr=(.8,.5,.3,.1))); D.append(Deel(poort(0,32,40,-10,46),DONK,dr=(9,9,.2),schaduw=0))
    D+=trap(0,32,62,2,3.5,8,R)
    for a,z,g in ((-70,46,9),(-58,56,6),(62,52,8),(76,40,5)): D.append(Deel(cil((a,0,z),g*1.5,g*1.7,1,1.5),hx('ffffff f4f4f8 dcdce8 b0b0c4 787890'),cellen(6,4,b=.7),dr=(.8,.5,.3,.12)))
    r=beeld(208,224,D,contour=(40,28,24)); gang(r,D); X,Y=naar(r); P=r['P']; k=7
    for s in (-1,1):
        q=lambda *p:vlak2(r,[(s*a,b) for a,b in p]); ok=ergens(r,k)
        E=q((7,91),(12,99),(24,101),(33,97),(30,88),(19,84)); doe(r,groei(E)&ok,T[4]); doe(r,E&ok,T[2]); doe(r,q((9,96),(13,99),(24,101),(33,97),(31,93),(20,94))&ok,T[1]); doe(r,q((9,91),(29,92),(27,88),(19,85))&ok,(24,24,32)); doe(r,q((11,91),(29,92),(28,94),(10,93))&ok,T[4]); doe(r,q((13,90),(17,90),(17,88),(14,88))&ok,(248,248,248))
        n=q((5,83),(9,84),(9,80),(6,80)); doe(r,n&ok,R[6])
    mo=(np.abs(Y-(74+(X/28)**2*7+1.2*np.cos(X/4)))<.8)&(np.abs(X)<29)&ergens(r,k); doe(r,mo,R[6]); doe(r,np.roll(mo,1,0)&ergens(r,k)&~mo,R[1])
    for cx,y in ((-37,27),(37,26),(-23,52),(23,53)):                    # ramen in de ringen
        d=(np.abs(X-cx)<5)&(np.abs(Y-y+22)<6)&(np.hypot(X-cx,np.maximum(Y-y+22-1,0))<5.2); doe(r,groei(d,2),R[4]); doe(r,groei(d),R[1]); doe(r,d,(248,216,112)); doe(r,d&(Y-y+22<-2),(240,168,72)); doe(r,d&(np.abs(X-cx)<.6),R[5])
    return r
# ---- DJ Rotom: gettoblaster als club
def djrotom():
    R=hx('f8c090 f8a058 e87028 c04818 98341c 602014'); Z=hx('5c6890 39415a 283450 182031 101020'); G=hx('e8fcf0 c5f6d5 83d5a4 41a47b 246850'); dr=(1.0,.86,.50,.26); GR=hx('f8f8f8 d0d4dc 989ca8 606474 383848')
    def ribbel(r,m):
        P,N=r['P'],r['N']; o=np.zeros(m.shape,int); dak=m&(N[...,1]>.7); o[dak]=np.where(P[...,2][dak]%8<1.2,1,0); z=m&(N[...,2]>.7); x=np.abs(P[...,0]); y=P[...,1]
        o[z&(x<33)&(np.abs(y-47)<.6)]=1; o[z&(x<33)&(np.abs(y-46)<.6)]=-1; o[z&(x<33)&(np.abs(y-6)<.6)]=1; b=z&(np.hypot(x-25.5,y-70)<1.6)|z&(np.hypot(x-25.5,y-41)<1.6)|z&(np.hypot(x-25.5,y-10)<1.6); o[b]=2; return o
    def gaas(r,m): P=r['P']; a=np.floor(P[...,0]).astype(int); b=np.floor(P[...,1]).astype(int); return np.where(m&(a%4==0)&(b%4==0),-1,0)
    D=[Deel(min_(doos((0,38,0),(31,38,34),4),poort(0,34,36,10,60)),R,ribbel,dr=dr)]
    for s,b,h in ((-1,26,36),(1,31,42)):
        x=s*(31+b)
        D+=[Deel(min_(doos((x,h,-2),(b,h,30),4),doos((x,h,30),(b-5,h-6,6),2)),R,ribbel,dr=dr),Deel(doos((x,h,23),(b-4,h-5,3)),Z,gaas,dr=(.9,.6,.2,.05))]
        for y,g in ((h*.62,b*.62),(h*1.44,b*.42)):
            D+=[Deel(min_(rolz((x,y,25),g,5,1.5),ell((x,y,33),(g*.82,g*.82,9))),GR,dr=(.8,.55,.35,.2)),Deel(min_(ell((x,y,20),(g*.86,g*.86,8)),ell((x,y,33),(g*.82,g*.82,9))),Z,lambda r,m,x=x,y=y:np.where(m&(np.hypot(r['P'][...,0]-x,r['P'][...,1]-y)%5<1.2),1,0),dr=(.8,.5,.25,.1)),Deel(ell((x,y,25),(g*.34,g*.34,6)),Z,dr=(.7,.5,.25,.1))]
    D+=[Deel(poort(0,34,36,-6,30),DONK,dr=(9,9,.2),schaduw=0),Deel(cil((0,76,0),15,34,0,2),R,groeven('y',9,1),dr=dr)]
    for a in (-23,23): D.append(Deel(cil((a,76,14),6,5,1),GR,dr=(.8,.5,.3,.1)))
    for x,y,k in ((-57,72,0),(62,84,1)):
        for i,q in enumerate(('e83838 b02030 701828','f8d048 d09028 805018','38b8d8 2880a8 184860')): D.append(Deel(doos((x-15+i*15,y+1.5,14),(5,2,5),1),hx(q),dr=(.6,.3)))
    D+=trap(0,36,38,2,4,8,GR); 
    r=beeld(224,232,D,contour=(24,16,24)); gang(r,D); X,Y=naar(r); f=ergens(r,0); W_=(248,248,248); al=r['img'][...,3]>0
    st=vlak2(r,[(-3,90),(3,90),(4,112),(16,110),(6,124),(19,126),(12,144),(-14,140),(-4,126),(-16,122),(-3,112)])&~al; doe(r,st,G[2]); doe(r,krimp(st),G[1]); doe(r,krimp(st,3),G[0]); al=al|st      # plasma: bliksem uit de antenne
    for n,q in ((5,G[4]),(4,G[3]),(3,G[2]),(2,G[2]),(1,G[3])): doe(r,groei(al,n)&~al&(Y>-34),q)
    for s in (-1,1):                                                   # gezicht
        d=np.hypot((X-s*13)/7.2,(Y-41)/10.5); a=(X-s*13)*s; e=(d<1)&f&(Y<41+9+a*.7); doe(r,groei(e)&f,R[5]); doe(r,e,W_); i=(np.hypot((X-s*11)/3.9,(Y-40)/7)<1)&e; doe(r,i,(57,148,164)); doe(r,(np.hypot((X-s*11)/2,(Y-39)/4)<1)&e,(16,40,56)); doe(r,(np.abs(X-s*11+2)<1.1)&(np.abs(Y-43)<1.6)&e,W_)
    lach=(np.abs(Y-(24+(X/13)**2*4))<1)&(np.abs(X)<14)&f; doe(r,lach,R[5]); t_=(np.abs(np.abs(X)-3.5)<2.6)&(Y<24)&(Y>19.5)&f; doe(r,groei(t_)&f&~lach,R[5]); doe(r,t_,W_)
    dk=ergens(r,[i for i,d in enumerate(D) if d.R is DONK][0])
    for i,h in enumerate((5,9,14,8,12,6)):                             # equalizer boven de ingang
        x0=-15+i*5; doe(r,dk&(X>=x0)&(X<x0+4)&(Y>13-h)&(Y<14)&(np.floor(Y)%3!=0),(49,213,148) if h<10 else (248,216,96) if h<13 else (248,96,96))
    return r
# ---- Ludicolo (gaucho): hoed als dak, poncho als tent, ingang in de baard
def ludicolo():
    R=hx('f0a080 d67e58 c06242 a04a32 803626 58241c 341818'); O=hx('c0b478 9c8e56 807444 6e623a 564c2c 302a18'); S_=hx('f8e4a8 e8cc7c ccac60 b49656 846830 483818'); dr=(.88,.68,.46,.26,.10); cy=40
    haar=lambda q,g=2.5: groeven('x',q,1.2,g)
    def franje(r,m):
        P=r['P']; a=np.arctan2(P[...,0],P[...,2]+4)*56+3.5*np.sin(P[...,1]/13.)+2*np.sin(P[...,1]/6.+P[...,0]/20); o=np.zeros(m.shape,int); i=np.floor(a/8); k=a%8; o[(k<1.2)&m]=2; o[(k>=6.6)&m]=-1
        h=(P[...,1]+23*(np.sin(i*2.4)*.5+.5))%34; o[(h<1.4)&m&(k>=1.2)]=1; o[(h>=1.4)&(h<6)&(k>3)&(k<4.4)&m]=-1; return o
    def hoed(r,m):
        P=r['P']; d=np.hypot(P[...,0]/88,P[...,2]/62); o=np.zeros(m.shape,int); k=(d*62)%10; o[(k<1)&m]=1; o[(np.abs(d-.94)<.012)&m]=-1; a=np.arctan2(P[...,0]/88,P[...,2]/62)*24; o[(a%3<.35)&(np.floor(d*12)%2==0)&m&(d<.9)]=1; return o
    lijf=min_(samen(ell((0,cy-12,0),(66,58,50)),ell((0,cy+20,0),(50,44,44)),k=12),poort(0,34,42,16,90)); y0=92
    rand=lambda p: np.maximum(ell((0,y0-20+0,0),(92,24+0,66))(p*V(1,1,1)-V(0,0,0)),np.maximum(y0-7-p[:,1],-99))*.9
    rand=lambda p:(lambda d,h: np.maximum(np.abs(p[:,1]-(y0+h))-3.4,(d-1)*60)*.75)(np.hypot(p[:,0]/92,p[:,2]/64),6*(np.hypot(p[:,0]/92,p[:,2]/64))**3)
    bol=min_(cil((0,y0,0),43,50,8,34),cil((0,y0+16,0),27,60)); 
    def scheur(p): a=np.arctan2(p[:,0],p[:,2]); return (p[:,1]-(y0+44+5*np.sin(a*5)+3*np.sin(a*9+1)))*.6
    D=[Deel(lijf,R,franje,dr=dr),Deel(en(bol,scheur),R,optel(groeven('a',26,1.2),groeven('y',99,1)),dr=dr),Deel(rand,R,hoed,dr=dr),Deel(lambda p:np.maximum(cil((0,y0+2,0),45.5,14,2,43)(p),-99),O,groeven('a',8,1.2),dr=dr),
       Deel(cil((0,y0+16,0),28,7),hx('f8f8a0 f8d048 f09030 c04820 602018'),cellen(9,2,b=1.8),dr=(9,.62,.3,.05)),
       Deel(samen(ell((0,cy+27,30),(37,24,18)),ell((0,cy+20,42),(34,9,14)),k=5),S_,dr=dr),
       Deel(spiegel(buis([(52,cy+14,12),(72,cy-8,22),(64,cy-26,32)],[14,14,12])),O,groeven('y',8,1.2,1),dr=dr),Deel(spiegel(ell((42,9,48),(20,13,18))),R,dr=dr),
       Deel(poort(0,32,41,-8,36),DONK,dr=(9,9,.2),schaduw=0),Deel(spiegel(buis([(19,44,46),(24,22,50),(22,4,52)],[6,8,5])),R,franje,dr=dr,vlak=0)]
    D+=trap(0,30,56,2,3.5,8,HOUT)
    r=beeld(208,240,D,contour=(20,16,18)); gang(r,D); X,Y=naar(r); f=ergens(r,5)
    for s in (-1,1):
        e=(np.hypot((X-s*18)/9,(Y-38)/7)<1)&f&(Y<41.5-(X*s-18)*-.18); doe(r,groei(e,1)&f,S_[5]); doe(r,e,(248,248,248)); doe(r,(np.hypot((X-s*15)/3.6,(Y-37.5)/5)<1)&e,(24,16,24)); doe(r,vlak2(r,[(s*7,40),(s*30,45),(s*30,48),(s*7,44)])&f,O[4]); doe(r,vlak2(r,[(s*4,30),(s*7,30),(s*7,28),(s*4,28)])&f,S_[5])
    m=(np.abs(Y-(16+(X/33)**2*5+1.2*np.cos(X/4)))<.9)&(np.abs(X)<32)&f; doe(r,m,S_[5])
    return r
# ---- Blobble: puddinggebouw met gelaagde rand
def blobble():
    R=hx('fcecf0 f0d0d8 dcaeb8 c08c9c 98687c 6c4458 3c2434'); C=hx('f08898 d05868 a83850 782440 501830 280c1c'); dr=(.98,.86,.60,.34,.14)
    def rok(y,rx,rz,h,n,f): return lambda p:(ell((0,y,0),(rx,h,rz))(p*V(1,1,1)-np.stack([p[:,0]*0,2.4*np.sin(np.arctan2(p[:,0],p[:,2]*rx/rz)*n+f),p[:,0]*0],1))+1.2*np.sin(np.arctan2(p[:,0],p[:,2]*rx/rz)*n+f))*.55
    bult=samen(ell((0,62,-4),(60,62,48)),ell((0,30,0),(72,40,56)),k=16)
    def vlekjes(r,m):
        P=r['P']; o=np.zeros(m.shape,int); d=(np.sin(P[...,0]/6+P[...,1]/11)+np.sin(P[...,1]/7-P[...,0]/13+2))>1.6; o[d&m]=1; k=np.abs(((P[...,1]-86)+(P[...,0]/20)**2)%17-1)<.7; o[k&m&(np.abs(P[...,0])>34)]=1; return o
    def rimpel(r,m): P=r['P']; o=groeven('a',11,1.1)(r,m); s_=np.sin(np.floor(P[...,0]/5)*12.9+np.floor(P[...,2]/4)*78.2)*43758%1; o[(s_<.10)&m]=-1; return o
    deur=poort(0,32,40,20,99)
    D=[Deel(min_(bult,deur),R,vlekjes,dr=dr)]+[Deel(min_(rok(y,rx,rz,h,n,f),deur),C,rimpel,dr=(.80,.58,.36,.14),vlak=v) for y,rx,rz,h,n,f,v in ((24,78,60,8,13,0,0),(14,86,66,8,14,2,1),(4,93,72,8,15,4,0))]
    D+=[Deel(spiegel(ell((70,40,14),(15,12,14))),R,dr=dr),Deel(buis(boog(lambda t:(-38+76*t,47+17*math.sin(math.pi*t),50+6*math.sin(math.pi*t))),[7]*3+[6]*8+[7]*3),R,dr=dr,vlak=1),Deel(samen(ell((0,71,53),(14,11,13)),k=1),R,dr=dr),
        Deel(poort(0,31,39,-8,50),DONK,dr=(9,9,.2),schaduw=0)]
    D+=trap(0,32,70,3,3.5,6,C)
    r=beeld(208,208,D,contour=(40,16,32)); gang(r,D); X,Y=naar(r); f=ergens(r,0)
    for s in (-1,1):
        e=np.hypot((X-s*28)/5.5,(Y-51)/6.5)<1; doe(r,groei(e)&f,R[4]); doe(r,e&f,(24,12,24)); doe(r,(np.abs(X-s*28+1.5)<1.2)&(np.abs(Y-53)<1.6),(248,248,248))
    g=(np.hypot((X+24)/13,(Y-94)/5)<1)&f; doe(r,g,(248,248,248)); doe(r,(np.hypot((X+42)/4,(Y-86)/3)<1)&f,(248,248,248))
    return r
# ---- Starmie: versierd koekje als bakkerij, ster rechtop
def starmie():
    K=hx('f8d890 e8b060 d09040 a86830 78441c 482410'); P_=hx('e0c0f0 c090e0 a868c8 8048a8 583078 341c50'); J=hx('e8d0f8 b080e0 8850b8 603888 402060'); dr=(.80,.55,.32,.12)
    def ster(R1,R2,n=5,rot=0,c=(0,72)):
        q=[(c[0]+(R1 if i%2==0 else R2)*math.sin(i*math.pi/n+rot),c[1]+(R1 if i%2==0 else R2)*math.cos(i*math.pi/n+rot)) for i in range(2*n)]
        def f(p):
            x,y=p[:,0],p[:,1]; d=np.full(len(p),1e9); s=np.ones(len(p))
            for i in range(len(q)):
                a,b=V(*q[i]),V(*q[i-1]); e=b-a; w=np.stack([x-a[0],y-a[1]],1); t=np.clip(w@e/(e@e),0,1); d=np.minimum(d,((w-t[:,None]*e)**2).sum(1)); c1,c2,c3=y>=a[1],y<b[1],e[0]*w[:,1]>e[1]*w[:,0]; s[(c1&c2&c3)|(~c1&~c2&~c3)]*=-1
            return s*np.sqrt(d)
        return f
    def plaat(f2,z,h,rd): return lambda p:(lambda a:ln(np.maximum(a,0))+np.minimum(a.max(1),0)-rd)(np.stack([f2(p)+rd,np.abs(p[:,2]-z)-h+rd],1))
    A,B,C=ster(88,54),ster(84,46,5,math.pi),ster(73,43); deur=poort(0,32,38,0,99)
    def kruim(r,m):
        P=r['P']; o=np.zeros(m.shape,int); a,b=np.floor(P[...,0]/3),np.floor((P[...,1]+P[...,2])/3); s=(np.sin(a*12.9+b*78.2)*43758)%1; o[(s<.07)&m]=1; o[(s>.95)&m]=-1; return o
    def glazuur(r,m):
        P=r['P']; o=np.zeros(m.shape,int); d=(np.sin(P[...,0]/13+P[...,1]/21)+np.sin(P[...,1]/9))>1.5; o[d&m]=-1; return o
    D=[Deel(min_(plaat(A,6,13,5),deur),K,kruim,dr=dr),Deel(plaat(B,-14,8,4),K,kruim,dr=dr,vlak=1),Deel(min_(plaat(C,18,6,4),deur),P_,glazuur,dr=dr)]
    D.append(Deel(lambda p: np.maximum.reduce([np.abs((p[:,0])*math.cos(a)+(p[:,1]-76)*math.sin(a))-19+np.maximum(p[:,2]-26,0)*.8 for a in [i*math.pi/4 for i in range(4)]]+[p[:,2]-33,14-p[:,2]])*.75,J,dr=(.85,.6,.36,.16)))
    D+=[Deel(poort(0,31,37,-8,12),DONK,dr=(9,9,.2),schaduw=0),Deel(min_(poort(0,44,45,14,30),deur),hx('fcfcfc f0e8f4 d0c4dc a090b4 604c70'),groeven('y',6,1),dr=dr)]
    D+=[Deel(min_(lambda p:cil((0,0,0),82,10,3)(p*V(1,1,2.1))*.5,deur),K,kruim,dr=dr),Deel(spiegel(ell((56,13,22),(10,10,9))),hx('a87048 805030 5c3420 3c2014 241008'),cellen(7,3,b=.8),dr=dr)]+trap(0,32,32,2,3.5,8,K)
    r=beeld(208,216,D,contour=(40,20,16)); gang(r,D); X,Y=naar(r); f=ergens(r,2)&~r['rand']; rg=np.random.RandomState(5)
    for x0,y0,s_,h_ in ((-44,72,1,0),(34,70,-1,1),(-38,14,1,1),(30,12,-1,0),(-6,103,1,0)):                # witte slierten glazuur
        t=np.linspace(0,1,60); mm=np.zeros(f.shape,bool)
        for a,b in zip(x0+20*t*(1 if s_>0 else .9),y0+4.5*np.sin(t*9+h_*3)+s_*4*t): mm|=(np.abs(X-a)<1.1)&(np.abs(Y-b)<1.1)
        mm&=f; doe(r,np.roll(mm,1,0)&f,P_[3]); doe(r,mm,(248,248,248)); r['rand']|=groei(mm,3)
    f=f&~r['rand']; kl=[(248,64,64),(64,144,232),(88,200,80),(248,216,72),(248,248,248)]
    bezet=np.zeros(f.shape,bool); n=0
    for _ in range(900):                                                 # hagelslag
        x,y=rg.uniform(-70,70),rg.uniform(-10,140); a=rg.randint(4); dx,dy=((1,0),(0,1),(.7,.7),(.7,-.7))[a]; m=np.zeros(f.shape,bool)
        for t in range(-2,3): m|=(np.abs(X-x-t*dx)<.8)&(np.abs(Y-y-t*dy)<.8)
        if (m&~krimp(f,3)).any() or (groei(m,5)&bezet).any(): continue
        bezet|=m; doe(r,m,kl[n%5]); doe(r,np.roll(m,1,0)&~m&f,P_[3]); n+=1
    j=[i for i,d in enumerate(D) if d.R is J][0]; jm=ergens(r,j); cx_,cy_=X[jm].mean(),Y[jm].mean()               # slijpvlakken van de steen
    a=np.arctan2(Y-cy_,X-cx_); d=np.hypot(X-cx_,Y-cy_); k=np.cos((a+math.pi/8)%(math.pi/4)-math.pi/8)*d; g_=np.floor((a+math.pi/8)/(math.pi/4)).astype(int)%8; T={0:3,1:2,2:1,3:0,4:1,5:2,6:3,7:4}
    for i,t in T.items(): doe(r,jm&(k>=9)&(k<17.5)&(g_==i),J[t])
    doe(r,jm&(k<9),J[1]); doe(r,jm&(k<9)&(X-cx_+cy_-Y<-3),J[0]); doe(r,jm&(k>=9)&(k<10),J[3]); doe(r,jm&(k>=9)&(k<17)&(np.abs((a+math.pi/8)%(math.pi/4)*d)<.9),J[3])
    return r
# ---- Glyptitan: pantserhal met gouden hoorn, ingang tussen de voorpoten
def glyptitan():
    S_=hx('b8a088 9c8470 8c7664 745f4e 5a473e 403230 241c1c'); B=hx('fcf4dc f0dcb8 deccaa b49a72 806848 483828'); G=hx('b0aca4 807e78 646460 4c4c4c 38383a 242428 100e14'); H=hx('fcf8d0 f0e4a0 dccc80 b2a660 7c7040 443c24'); dr=(.94,.76,.50,.28,.10); cy=58
    koep=lambda p: np.maximum(ell((0,cy,-6),(84,74,64))(p),cy-6-p[:,1])
    def schub(r,m):
        P=r['P']; q=np.stack([P[...,0]/84,(P[...,1]-cy)/74,(P[...,2]+6)/64],-1); q=q/np.maximum(ln(q),1e-6)[...,None]; el=np.arcsin(np.clip(q[...,1],-1,1)); az=np.arctan2(q[...,0],q[...,2]); b=el/.27; j=np.floor(b); n=np.maximum(np.round(np.cos((j+.5)*.27)*22),4); a=az/(2*math.pi)*n+(j%2)*.5; i=np.floor(a); u,v=a-i-.5,b-j-.5
        o=np.zeros(m.shape,int); d=np.maximum(np.abs(u),np.maximum(np.abs(v),(np.abs(u)+np.abs(v))*.70)); o[(d>.45)&m]=1; o[(d>.36)&(d<=.45)&(v-u*.4>.14)&m]=-1; return o
    rand=lambda p: ring((0,cy-3,-6),83,6.5,rz=63)(p); wenk=buis(boog(lambda t:(-50+100*t,cy-2+22*math.sin(math.pi*t),40+18*math.sin(math.pi*t))),[6]*14); wenk2=buis([(-9,cy+30,54),(0,cy+17,60),(9,cy+30,54)],[4,6,4])
    kop=samen(ell((0,cy+2,50),(35,20,18)),ell((0,cy-8,60),(27,13,15)),k=8); poot=spiegel(samen(cil((50,0,32),20,56,5),cil((50,0,34),22,9,3),k=3)); achter=spiegel(cil((68,0,-10),16,56,4)); 
    ring_=lambda r,m: groeven('a',99)(r,m)*0
    st=boog(lambda t:(70+34*math.sin(t*1.9),12+70*t**1.5,-20+14*t)); 
    D=[Deel(koep,S_,schub,dr=dr),Deel(rand,B,groeven('a',14,1.2),dr=dr),Deel(kop,G,cellen(9,6,b=.8,licht=False),dr=dr),Deel(samen(poot,achter),G,cellen(10,4,b=.9),dr=dr),
       Deel(cil((0,cy+68,-6),13,44,0,1),H,groeven('y',8,1.1,1),dr=dr),Deel(ring((0,cy+72,-6),15,5),B,dr=dr),Deel(buis(st,[13-.62*i for i in range(14)]),B,lambda r,m:groeven('y',8,1.6)(r,m)+np.where(m&(r['P'][...,1]>66),3,0),dr=dr),
       Deel(doos((0,20,34),(27,20,22),2),B,stenen(12,8),dr=dr,vlak=1),Deel(wenk,B,groeven('x',13,1.1),dr=dr)]
    D[7].f=min_(D[7].f,poort(0,32,33,10,90)); D.append(Deel(poort(0,31,32,-8,44),DONK,dr=(9,9,.2),schaduw=0));
    D+=trap(0,34,64,2,4,8,STEEN)
    r=beeld(224,232,D,contour=(16,12,16)); gang(r,D); X,Y=naar(r); f=ergens(r,2)
    for s in (-1,1):
        q=lambda *p:vlak2(r,[(s*a,b) for a,b in p]); e=q((9,26),(26,33),(26,26),(14,21)); doe(r,groei(e)&f,G[6]); doe(r,e&f,(248,152,72)); doe(r,q((16,30),(20,31),(20,23),(17,23))&e&f,(24,16,16)); doe(r,q((3,13),(8,14),(8,11),(4,11))&f,G[6])
    return r
# ---- standbeelden: Baltoy en Claydol (regional), op een Tiwanaku-sokkel
SK=hx('f0e8d4 d4cab0 b4aa94 958771 786c5a 5c5244 383038'); MOS=hx('a8c860 78a040 4c7830 2c5028')
def plint(b,h0):
    """voorkant een tint donkerder dan het bovenvlak, met stenen naden"""
    return lambda r,m:(lambda v,P:np.where(v,1,0)+np.where(v&(np.abs((P[...,0]+(P[...,1]//6)*7)%19)<1)&(P[...,1]<h0),1,0)-np.where(m&~v&(r['P'][...,2]>0)&(np.roll(v,-1,0)),1,0))(m&(r['N'][...,2]>.6),r['P'])
def trapband(y,x,br=3,ho=2,n=3):
    """getrapte piramides naast elkaar (Tiwanaku); waar = donkere steen"""
    q=np.floor((x+br*n)%(br*(2*n))/br); return (y>=0)&(y<ho*(1+np.minimum(q,2*n-1-q)))
def sokkel(b,d,h,W,H,trap_=2,band=True):
    """getrapt voetstuk met een gekerfde trapband; geeft beeld + schermhoogte van het midden van het bovenvlak"""
    D=[Deel(doos((0,h/2,0),(b,h/2,d),1),SK,plint(b,0),dr=(.86,.62,.36,.14))]
    for i in range(trap_): D.append(Deel(doos((0,3*(trap_-i),0),(b+5*(i+1),3*(trap_-i),d+5*(i+1)),1),SK,plint(b,99),dr=(.86,.62,.36,.14)))
    r=beeld(W,H,D,grond=int((d+5*trap_)*SA)+5,contour=SK[6]); P=r['P']; m=ergens(r,0)&~r['rand']; v=m&(r['N'][...,2]>.6); y=P[...,1]-6*trap_; x=np.abs(P[...,0])
    if band:                                                        # trapmotief zoals op de hoofdband van Baltoy
        l=v&trapband(y-(h-6*trap_)/2+3,P[...,0]); doe(r,l,SK[4]); doe(r,l&~np.roll(l,1,0),SK[5]); doe(r,np.roll(l,1,0)&v&~l,SK[1])
    t=m&(r['N'][...,1]>.7); doe(r,t&(np.abs(x-b+4)<.6),SK[3]); doe(r,t&(np.abs(np.abs(P[...,2])-d+4)<.6)&(x<b-4),SK[3]); return r,h*CA
def zet(r,a,x,y):
    """sprite a (RGBA) met het midden-onder op x,y (scherm), over het beeld"""
    H,W=r['H'],r['W']; X=int(W/2+x-a.shape[1]//2); Y=int(H-r['grond']-y-a.shape[0]); g=r['img'][Y:Y+a.shape[0],X:X+a.shape[1]]; m=a[...,3]>0; g[m]=a[m]; k=np.zeros((H,W),bool); k[Y:Y+a.shape[0],X:X+a.shape[1]]=m; return k
def snij(f): a=np.array(Image.open(f).convert('RGBA')); a[a[...,3]<128]=0; y,x=np.nonzero(a[...,3]); a=a[y.min():y.max()+1,x.min():x.max()+1]; a[...,:3]&=0xF8; return a
BAL='docs/concept/sprites/baltoy_regional/'
def natief(f,p,pal):
    """Gemini-model op zijn eigen pixelraster: per blok de middelste kleur, daarna naar de kleuren van de sprite (rood apart van steen)"""
    A=np.array(Image.open(f).convert('RGB')).astype(int); K=int(1024/p); beste=None
    for o in range(0,int(p),2):
        i=(o+p*(np.arange(K-1)+.5)).astype(int); q=A[i][:,i]; e=sum(np.abs(A[np.clip(i+j,0,1023)][:,i]-q).sum()+np.abs(A[i][:,np.clip(i+j,0,1023)]-q).sum() for j in (-3,3))
        if beste is None or e<beste[0]: beste=(e,q)
    q=beste[1]; wit=q.min(-1)>236; buiten=np.zeros_like(wit); buiten[0]=buiten[-1]=True; buiten[:,0]=buiten[:,-1]=True
    for _ in range(200): buiten=groei(buiten)&wit|buiten
    a=np.zeros(q.shape[:2]+(4,),np.uint8); m=~buiten; P_=np.unique(pal[pal[...,3]>0][:,:3],axis=0).astype(int); w=np.array([.3,.59,.11])**.5; rp=P_[:,0]-P_[:,1]>50; rq=q[m][:,0]-q[m][:,1]>45; d=(((q[m][:,None]-P_[None])*w)**2).sum(-1)+np.where(rq[:,None]!=rp[None],1e6,0); d=d.argmin(1); a[m]=np.concatenate([P_[d],np.full((m.sum(),1),255)],1); y,x=np.nonzero(m); return a[y.min():y.max()+1,x.min():x.max()+1]
def begroeid(r,m,seed=1,n=9,verf=True):
    """oud beeld: mos op wat naar boven wijst, een barst en verweerde verf"""
    I=r['img']; rg=np.random.RandomState(seed); boven=m&~np.roll(m,1,0); H,W=m.shape; c=I[...,:3].astype(int)
    rood=m&(c[...,0]-c[...,1]>50)
    if verf:
        yy,xx=np.mgrid[0:H,0:W]; w=(np.sin(xx/3.1+yy/2.3+seed)+np.sin(yy/4.1-xx/5.))>.3; doe(r,rood&w,SK[4])
    ly,lx=np.nonzero(m&~np.roll(m,2,0)); 
    for i in rg.permutation(len(ly))[:n]:
        y,x=ly[i],lx[i]; b=rg.randint(3,7)
        for j in range(-b,b+1):
            h=int((1-(abs(j)/(b+1))**2)*rg.uniform(3,6))+1
            for k in range(-2,h):
                if 0<=x+j<W and 0<=y+k<H and m[y+k,x+j] and (not r.get('fijn') or r['id'][y+k,x+j]==r['id'][y,x]): I[y+k,x+j]=MOS[0 if k<1 and j<1 else 1 if k<h-2 else 2]+(255,)
                elif 0<=x+j<W and 0<=y+k<H and k>=0 and False: pass
    return r
def losse_arm(kant,maat):
    """losse arm van Claydol, overgenomen (niet zelf gebouwd). maat 1 = het model op zijn eigen pixelraster; maat 2 = dat
    twee keer zo groot met scale2x. Beide krijgen een nieuwe contour van een pixel. kant -1 links, 1 rechts. Geeft RGBA."""
    a=np.array(Image.open(BAL+'claydol_model/model_natief_samengesteld.png').convert('RGBA')); m=(a[...,3]>127)&(a[...,:3].min(-1)<236)
    H,W=m.shape; best=None; vrij=m.copy()                            # samenhangende stukken; de armen zijn de twee grote onderaan buiten het lijf
    while vrij.any():
        y,x=np.argwhere(vrij)[0]; d=np.zeros_like(m); d[y,x]=True; st=[(y,x)]; vrij[y,x]=False
        while st:
            y,x=st.pop()
            for j in (-1,0,1):
                for i in (-1,0,1):
                    if 0<=y+j<H and 0<=x+i<W and vrij[y+j,x+i]: vrij[y+j,x+i]=False; d[y+j,x+i]=True; st.append((y+j,x+i))
        yy,xx=np.nonzero(d); k=(xx.mean()-W/2)*kant
        if len(yy)>90 and k>0 and yy.mean()>H*.55 and (best is None or k>best[0]): best=(k,d)
    d=best[1]; y,x=np.nonzero(d); sl=np.s_[y.min()-1:y.max()+2,x.min()-1:x.max()+2]; q=np.pad(np.where(d[...,None],a,0),((2,2),(2,2),(0,0))); y+=2; x+=2; q=q[y.min()-1:y.max()+2,x.min()-1:x.max()+2].astype(int); q[...,3]=np.where(q[...,3]>0,255,0)
    c=q[...,:3]; donker=(q[...,3]>0)&(c.max(-1)<48); vul=(q[...,3]>0)&~donker; q[~vul]=0
    c=np.where(vul[...,None],c*1.17,c); R_=np.array(ARMK+[(168,48,56),(200,88,80)]); f=(c[...,0]-c[...,1]>45)&vul; w=np.array([.3,.59,.11])**.5; e=(((c[:,:,None]-R_)*w)**2).sum(-1)+np.where(f[...,None]!=np.array([0]*len(ARMK)+[1,1],bool),1e6,0); q[vul,:3]=R_[e.argmin(-1)][vul]
    z=np.pad(q,((1,1),(1,1),(0,0))); g=lambda j,i:z[1+j:z.shape[0]-1+j,1+i:z.shape[1]-1+i]; A,B,C,E=g(-1,0),g(0,1),g(0,-1),g(1,0); eq=lambda a,b:(a==b).all(-1); U=np.zeros((q.shape[0]*2,q.shape[1]*2,4),int)
    for (j,i),v,h,v2,h2 in (((0,0),A,C,E,B),((0,1),A,B,E,C),((1,0),E,C,A,B),((1,1),E,B,A,C)): t=eq(v,h)&~eq(v,h2)&~eq(h,v2); U[j::2,i::2]=np.where(t[...,None],v,q)
    if maat==1: U=q
    m=U[...,3]>0; U[groei(m)&~m]=(52,44,48,255); U[...,:3]&=0xF8; return U.astype(np.uint8)
ARMK=hx('ece4cc d4cab0 b4aa94 988f7e 786c5a 5c5244')
def zet_arm(r,a,x,y,z):
    """arm met zijn onderste punt op plek (x,y,z) in de wereld; met een schaduwplek aan de voet"""
    X,Y=naar(r); sx,sy,_=x,y*CA-z*SA,0; ry,rx=np.nonzero(a[...,3]); vx=rx[ry>=ry.max()-2].mean(); k=max(2.,a.shape[1]*.16)
    s_=(np.hypot((X-sx-1.5)/(k*1.5),(Y-sy)/(k*.7))<1)&(r['id']>=0)&~r['rand']; doe(r,s_,SK[3]); doe(r,(np.hypot((X-sx)/(k*.95),(Y-sy)/(k*.5))<1)&s_,SK[4])
    H,W=r['H'],r['W']; ox=int(round(W/2+sx-vx)); oy=int(round(H-r['grond']-sy-ry.max())); 
    for j,i in zip(ry,rx):
        if 0<=oy+j<H and 0<=ox+i<W: r['img'][oy+j,ox+i]=a[j,i]; r['id'][oy+j,ox+i]=-1
def mos(r,seed,n,maat,niet=(),weg=False,kop=-1):
    """mos op het oppervlak zelf: plukken op wat echt naar boven wijst, binnen een deel, met een rafelrand en eigen contour"""
    rg=np.random.RandomState(seed); P,N,I=r['P'],r['N'],r['id']; al=I>=0; H,W=I.shape; rand=al&~krimp(al); c_=r['img'][...,:3].astype(int); vrij=~np.isin(I,niet)&~np.broadcast_to(weg,I.shape)&~groei((c_[...,0]-c_[...,1]>50)&al,2)&~groei((c_.sum(-1)<170)&al&~r['rand']); top=al&(N[...,1]>.92)&vrij; y,x=np.nonzero(top); vol=np.zeros((H,W),bool); klaar=[]
    for i in rg.permutation(len(y)):
        if len(klaar)>=n: break
        c=P[y[i],x[i]]; k=I[y[i],x[i]]
        if any(ln(c-e)<maat*4 for e in klaar): continue
        klaar.append(c); d=P-c; f=np.arctan2(d[...,2],d[...,0]); g=maat*rg.uniform(.8,1.5)*(.72 if k==kop else 1)*(1+.22*np.sin(f*3+seed+i)+.14*np.sin(f*7+i)); p=(I==k)&(ln(d*V(1,1,1.15))<g)&(N[...,1]>.62)&vrij
        if p.sum()<14: continue
        u=np.nonzero(p.any(0))[0]
        for q in u[1:-1]:                                            # rafels die over de rand hangen
            z=np.nonzero(p[:,q])[0].max(); e=(q*7+i)%4
            if e<3: p[z+1:z+1+e,q]|=(I[z+1:z+1+e,q]==k)&(N[z+1:z+1+e,q,1]>.1)&vrij[z+1:z+1+e,q]
        vol|=p
    onder=vol&~np.roll(vol,-1,0); boven=vol&~np.roll(vol,1,0); s_=(np.sin(np.floor(P[...,0]/2)*12.9+np.floor(P[...,2]/2)*78.2)*43758)%1
    doe(r,vol,MOS[1]); doe(r,vol&(boven|(s_<.28)),MOS[0]); doe(r,vol&(s_>.82),MOS[2]); doe(r,onder,MOS[2]); doe(r,vol&rand,MOS[3]); return r
def verweer(r,seed):
    """rode verf deels weggesleten"""
    c=r['img'][...,:3].astype(int); yy,xx=np.mgrid[0:r['H'],0:r['W']]; doe(r,(c[...,0]-c[...,1]>50)&((np.sin(xx/3.1+yy/2.3+seed)+np.sin(yy/4.1-xx/5.))>.3),SK[4]); return r
def baltoy_beeld(oud=False):
    r,h=sokkel(20,13,24,80,96); k=zet(r,snij(BAL+'af/baltoy_regional.png'),0,h-3)
    return begroeid(r,k|(r['img'][...,3]>0),3,8) if oud else r
def claydol_beeld(oud=False):
    r,h=sokkel(38,15,26,112,136); k=zet(r,snij(BAL+'claydol_af/claydol_regional.png'),0,h-4)
    return begroeid(r,k|(r['img'][...,3]>0),5,13) if oud else r
def baltoy_groot(oud=False):
    r,h=sokkel(34,18,36,128,152,3); k=zet(r,natief(BAL+'referenties/gemini_gekozen_r5.png',10.1,snij(BAL+'af/baltoy_regional.png')),0,h-5)
    return begroeid(r,k|(r['img'][...,3]>0),7,14) if oud else r
def claydol_kolos(oud=False):
    """groot beeld recht van voren, armen los op eigen voetstukken"""
    S_=hx('ece4cc d4cab0 b4aa94 988f7e 786c5a 5c5244 342c30'); RD=hx('d87068 be5c54 a6343c 782430 501820'); dr=(.90,.70,.46,.25,.09); st=cellen(23,8,b=.7,licht=False); y0=26
    kop=ell((0,y0+84,0),(62,42,42)); D=[Deel(kop,S_,st,dr=dr),Deel(samen(ell((0,y0+30,0),(29,30,22)),ell((0,y0+14,2),(31,14,24)),k=8),S_,st,dr=dr),Deel(spiegel(buis([(24,y0+42,4),(38,y0+30,10),(44,y0+22,12)],[10,11,10])),S_,st,dr=dr),Deel(spiegel(ell((15,y0+4,8),(14,9,17))),S_,dr=dr)]
    D.append(Deel(cil((0,y0+116,-4),12,30,5,4),S_,groeven('y',9,1),dr=dr)); D.append(Deel(samen(buis([(0,y0+92,40),(0,y0+74,46)],[5,7])),S_,dr=dr))
    ogen=[]; 
    for s in (-1,1): D.append(Deel(ell((s*24,y0+82,35),(17,16,8)),S_,dr=dr)); ogen.append(len(D)-1)
    for i in range(10):                                             # krans van ogen, vijf aan elke kant
        a=math.radians((i-4.5)*27+(6 if i>4 else -6)); D.append(Deel(ell((76*math.sin(a),y0+82+56*math.cos(a),0),(11.5,11.5,9)),S_,dr=dr,vlak=-1 if i==9 else 0)); ogen.append(len(D)-1)
    for s in (-1,1): D.append(Deel(doos((s*76,6,26),(15,6,12),1),S_,plint(15,99),dr=dr))
    n=len(D); D+=[Deel(doos((0,y0/2+3,0),(48,y0/2-3,28),1),S_,plint(48,0),dr=dr),Deel(doos((0,6,0),(57,6,36),1),S_,plint(57,99),dr=dr)]
    r=beeld(224,208,D,grond=32,contour=S_[6]); P=r['P']; X,Y=naar(r)
    for i in ogen:                                                  # dichte ogen (streep) en open ogen (stip), om en om zoals op de sprite
        m=ergens(r,i); xm,ym=X[m].mean(),Y[m].mean(); g=np.hypot(X-xm,Y-ym); b=m.sum()**.5*.56
        if i==ogen[0] or i==ogen[1]: doe(r,m&(np.abs(g-b+3.2)<.7),S_[4]); doe(r,m&(np.abs(Y-ym)<1.1)&(np.abs(X-xm)<b*.62),S_[6]); doe(r,m&(np.abs(Y-ym+2)<.6)&(np.abs(X-xm)<b*.62),S_[0])
        elif i%2: doe(r,m&(np.hypot(X-xm,Y-ym)<1.9),S_[6])
        else: doe(r,m&(np.abs(Y-ym)<1.1)&(np.abs(X-xm)<5),S_[6])
    f=ergens(r,0); x=np.abs(P[...,0]); yb=P[...,1]-y0; l=np.interp(x,[0,24,44,62],[86,107,92,88]); m=f&(P[...,2]>0)&(np.abs(yb-l)<3.2); doe(r,m,RD[2]); doe(r,m&(yb>l+1),RD[1]); doe(r,m&(yb<l-2),RD[3])
    f=ergens(r,1); x=np.abs(P[...,0]); v=f&(P[...,2]>4)                  # buikpatroon
    for a,b,c,d in ((5,26,7,40),(5,38,16,40),(14,28,16,40),(10,26,16,28)): doe(r,v&(x>a)&(x<c)&(yb>b-14)&(yb<d-14),RD[2])
    l=v&trapband(yb-33,P[...,0],3,2); doe(r,l,S_[5])
    for s in (-1,1): zet_arm(r,losse_arm(s,2),s*74,12,27)
    m=ergens(r,n)&~r['rand']; v=m&(r['N'][...,2]>.6); l=v&trapband(P[...,1]-14,P[...,0],4,2); doe(r,l,S_[5]); doe(r,np.roll(l,1,0)&v&~l,S_[1])
    return mos(verweer(r,11),11,15,8,ogen[:2]+[5],(r['id']==n+1)&(np.abs(P[...,0])>46)&(P[...,2]<28),0) if oud else r
GEBOUWEN=dict(gengas=gengas,sipmate=sipmate,salticonda=salticonda,djrotom=djrotom,ludicolo=ludicolo,blobble=blobble,starmie=starmie,glyptitan=glyptitan)
BEELDEN=dict(baltoy=baltoy_beeld,claydol=claydol_beeld,baltoy_groot=baltoy_groot,claydol_kolos=claydol_kolos)
NAMEN={**GEBOUWEN,**BEELDEN,**{n+'_oud':(lambda f=f:f(True)) for n,f in BEELDEN.items()}}
if __name__=='__main__':
    uit=sys.argv[1]; os.makedirs(uit,exist_ok=True)
    for n in sys.argv[2:] or NAMEN: a=NAMEN[n]()['img']; a[...,:3]&=0xF8; a[a[...,3]==0]=0; y=np.nonzero(a[...,3].any(1))[0]; a=a[y[0]:y[-1]+3]; a=np.pad(a,((-len(a)%16,0),(0,0),(0,0))); o=8 if n in GEBOUWEN and a.shape[1]//16%2==0 else 0; a=np.pad(a,((0,0),(o,o),(0,0))); Image.fromarray(a).save(f'{uit}/{n}.png')   # hele cellen, deur midden op een cel
