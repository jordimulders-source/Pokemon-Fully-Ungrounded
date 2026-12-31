"""De drie beelden van de Dragon-gym (De Standbeelden) in steen, recht van voren en in losse stukken: Dragonite (dragonbeeld.py, goedgekeurd), Garchomp en Hydreigon.
Alles door dezelfde camera en in dezelfde steen. python3 -B standbeelden_volume.py <uit.png>  -> vel met alle beelden, los en heel"""
import sys
from dragonbeeld import *
import dragonbeeld as db
BUIK=hx('f4ecd8 e4dcc0 c8bca0 a89c88 7c7060 342c30'); DONKER=hx('b8ae98 988f7e 7c7466 625a50 4a423e 342c30')
s_=lambda f,x:(lambda p:f(p*V(x,1,1)))
def dl(f,R=S2,**k): return Deel(f,R,None,dr=TI,**k)
def kegel(a,b,r,e=.6): return buis([B(*a),B(*b)],[r,e])
def garchomp():
    O={}
    romp=samen(ell(B(0,40,0),(25,30,22)),ell(B(0,76,0),(20,28,17)),ell(B(0,96,0),(30,13,15)),k=12)
    been=lambda x:s_(samen(ell(B(27,30,4),(16,22,18)),buis([B(31,20,6),B(35,8,8)],[11,8.5]),k=5),x)
    O['romp']=[dl(romp),*[dl(been(x)) for x in (1,-1)],*[dl(s_(ell(B(36,5,18),(13,7,15)),x)) for x in (1,-1)],
        *[dl(s_(samen(*klauwen([(27,4,29),(36,4,32),(45,4,29)],(0,-.25,1),4,8)),x),LICHT) for x in (1,-1)],
        *[dl(s_(samen(kegel((38,38,14),(50,45,20),3.6),kegel((40,28,16),(52,32,22),3.4)),x),LICHT) for x in (1,-1)]]
    O['staart']=[dl(buis(vloei([B(16,16,-16),B(46,8,-16),B(70,8,-8),B(92,14,-4)]),np.linspace(1,0,16)**.8*13+3.4,1.5)),
        dl(veelhoek([(88,Y0+12),(92,Y0+30),(106,Y0+42),(103,Y0+22),(114,Y0+6),(100,Y0+6)],-3,2),DONKER)]
    for n,x in (('arm_r',1),('arm_l',-1)):
        O[n]=[dl(s_(veelhoek([(50,Y0+82),(70,Y0+92),(76,Y0+70),(74,Y0+46),(66,Y0+24),(60,Y0+44),(54,Y0+58)],6,1.8),x),DONKER),
              dl(s_(buis([B(27,97,2),B(46,84,8),B(64,92,14)],[11.5,9,7.5],5),x)),dl(s_(buis(vloei([B(64,92,15),B(76,100,18),B(84,96,22),B(87,86,25)]),np.linspace(6.4,.8,16)),x),LICHT),
              dl(s_(samen(kegel((36,96,10),(38,111,14),3.6),kegel((45,91,12),(50,104,17),3.4)),x),LICHT)]
    kop=samen(ell(B(0,129,2),(23,18,19)),ell(B(0,121,17),(18,10,17)),k=9)
    O['kop']=[*[dl(s_(samen(buis([B(12,136,-2),B(30,142,-2)],[8,7]),buis([B(26,142,-6),B(40,144,-2),B(54,146,2)],[7,10.5,6.5],4),k=3),x)) for x in (1,-1)],
        *[dl(s_(kegel((52,146,2),(63,148,4),6.4,1.4),x),DONKER) for x in (1,-1)],dl(kop),dl(samen(kegel((0,140,12),(0,158,2),6.5,1.2),*[s_(kegel((4,141,12),(14,151,8),4,1),x) for x in (1,-1)]),BUIK),
        dl(samen(*[s_(kegel((q,114,32-abs(q)*.5),(q,108.5,33-abs(q)*.5),2.3,.5),x) for x in (1,-1) for q in (4.5,12)]),LICHT)]
    return O
def slanghoofd(cx,cy,cz,x,u=1):
    """klein hoofd aan een arm: bek naar voren, kleine kuif"""
    c=lambda a,b,d:B(cx+a*u,cy+b*u,cz+d*u)
    return [dl(s_(samen(*[buis([c(a,6,-2),c(b,h,-6)],[4.4*u,.8]) for a,b,h in ((-10,-20,16),(0,-3,25),(10,17,18))]),x),DONKER),dl(s_(samen(ell(c(0,0,0),(17*u,12*u,13*u)),ell(c(0,-4,12),(14*u,8*u,13*u)),k=6*u),x)),
            dl(s_(samen(*[buis([c(q,-9,23),c(q,-14,24)],[2.1*u,.5]) for q in (-7,7)]),x),LICHT)]
def hydreigon():
    O={}
    kraag=samen(ell(B(0,88,0),(26,21,19)),*[kegel((14*np.cos(t),78,12*np.sin(t)+4),(25*np.cos(t),56,17*np.sin(t)+6),9,1) for t in np.linspace(.1,np.pi-.1,6)],k=3)
    O['romp']=[dl(buis(vloei([B(0,60,0),B(0,40,2),B(2,22,2),B(10,9,2),B(26,6,6),B(40,7,16)]),np.linspace(1,.16,26)*17,1)),
        *[dl(s_(samen(buis([B(12,46,4),B(25,34,10)],[9,7]),buis([B(25,34,10),B(29,18,14)],[7,1.4]),buis([B(25,34,10),B(20,20,17)],[5,1]),k=2),x)) for x in (1,-1)],dl(kraag,DONKER),
        *[dl(s_(ell(B(24,92,0),(12,11,12)),x),DONKER) for x in (1,-1)]]
    O['staart']=[dl(samen(*[kegel((40,7,16),q,4.4,.8) for q in ((54,9,17),(51,4,26))]),DONKER)]
    for n,x in (('vleugel_r',1),('vleugel_l',-1)):
        O[n]=[dl(s_(buis(vloei([B(14,92,-14),*[B(a,b,-18-i) for a,b in p]]),np.array([5,5.4,6,6.6,7.2,7.6,7.6,7.2,6.8,6.4,6,5.4,4.6,3.6,2.4,1]) ,1),x),DONKER) for i,p in enumerate((((30,122),(46,146),(62,160)),((38,112),(62,128),(86,138)),((40,102),(66,106),(92,110))))]
    for n,x in (('hoofd_r',1),('hoofd_l',-1)): O[n]=[dl(s_(buis(vloei([B(24,90,4),B(42,78,8),B(56,66,12)]),np.linspace(9.5,7.5,11),1),x),DONKER)]+slanghoofd(64,58,20,x,1)
    kop=samen(ell(B(0,127,4),(21,15,17)),ell(B(0,120,20),(17,9,17)),k=8)
    O['kop']=[dl(samen(*[s_(kegel((a,132,-2),q,6.4,1),x) for x in (1,-1) for a,q in ((5,(10,168,-6)),(11,(29,156,-6)),(14,(39,138,-4)),(13,(33,119,-2)))]),DONKER),dl(buis([B(0,100,0),B(0,122,0)],[13,12]),DONKER),dl(kop),
        dl(samen(*[s_(kegel((q,114,35-abs(q)*.5),(q,108.5,36-abs(q)*.5),2.3,.5),x) for x in (1,-1) for q in (4,11)]),LICHT)]
    return O
def ogen(r,i,O,naam,plek,aan,u,b=6,h=3.6,scheef=.62):
    """boze ogen onder een schuine wenkbrauw, zoals op de frontsprite; heel beeld = licht in de ogen"""
    m=ergens(r,i)&~r['rand']; X,Y=naar(r); X,Y=X/u,Y/u
    for s,(ax,ay,az) in plek:
        cx,cy=scherm(ax,Y0+ay,az); ex,ey=X-cx,Y-cy; t=s*ex*scheef-ey; e=m&((ex/b)**2+(ey/h)**2<1.15)&(t>-.6); rnd=m&(((ex/(b+1.2))**2+(ey/(h+1.2))**2<1.15)&~e&(t>-3.4)|(np.abs(t+2.2)<1.4)&(np.abs(ex)<b+2))
        doe(r,rnd,S2[5]); doe(r,e,hx('48c8e8' if aan else 'f8f8e8')[0]); q=e&(((ex+s*.6)/1.5)**2+((ey+.8)/2.4)**2<1); doe(r,q,hx('f8f8f8' if aan else '342c30')[0])
def mond(r,i,y,z0,br,u,k=.02):
    P=r['P']/u; x,yy,z=P[...,0],P[...,1]-Y0,P[...,2]; m=ergens(r,i)&~r['rand']; l=m&(z>z0)&(np.abs(yy-(y+x*x*k))<.9/u)&(np.abs(x)<br); doe(r,l,S2[5]); doe(r,np.roll(l,1,0)&m&~l,S2[1])
def buikvlak(r,i,ys,bs,u,strepen=True,R=BUIK,ruit=None):
    P=r['P']/u; x,y,z=P[...,0],P[...,1]-Y0,P[...,2]; m=ergens(r,i)&(z>0)&~r['rand']; v=m&(np.abs(x)<np.interp(y,ys,bs))&(y>ys[0])&(y<ys[-1]); T=np.maximum(np.clip(r['tint'],0,4)-1,0); r['img'][v]=np.array([q+(255,) for q in R],np.uint8)[T][v]
    doe(r,v&~krimp(v),S2[4])
    if strepen: X,Y=naar(r); st=round(10*u); g=(np.floor(Y+(X/u)**2*.004*u)+4)%st; doe(r,v&(g==0)&krimp(v),R[4]); doe(r,v&(g==st-1)&krimp(v),R[0])
    if ruit: q=m&(np.abs(x)/ruit[1]+np.abs(y-ruit[0])/ruit[2]<1); doe(r,q,R[0]); doe(r,q&~krimp(q),S2[5])
def verf_g(r,n,i,O,aan,u):
    if n=='romp': buikvlak(r,i,[34,48,70,96,106],[3,9,11,17,8],u); buikvlak(r,i,[0,1],[0,0],u,False,ruit=(38,10,10))
    if n=='kop': k=i+4; ogen(r,k,O,n,[(s,(s*12.5,132,20)) for s in (-1,1)],aan,u); mond(r,k,115.5,12,17,u)
def verf_h(r,n,i,O,aan,u):
    if n=='romp': buikvlak(r,i,[10,24,44,62],[4,8,9,9],u)
    if n=='kop': k=i+2; ogen(r,k,O,n,[(s,(s*11.5,130,20)) for s in (-1,1)],aan,u); mond(r,k,115,14,16,u)
    if n[:5]=='hoofd': x=1 if n[-1]=='r' else -1; ogen(r,i+2,O,n,[(s,(x*64+s*7,62,32)) for s in (-1,1)],aan,u,4.6,2.9); P=r['P']/u; m=ergens(r,i+2)&~r['rand']; l=m&(P[...,2]>26)&(np.abs(P[...,1]-Y0-(50.5+(P[...,0]-x*64)**2*.03))<.9/u); doe(r,l,S2[5])
def dragonite(): O=db.delen(False); return {k:v for k,v in O.items() if k!='voet'}
# naam -> (stukken, tekenvolgorde van achter naar voren, verf, losse stukken in de volgorde van de geulen)
BEELD=dict(dragonite=(dragonite,('vleugel_l','vleugel_r','staart','romp','arm_l','arm_r','kop'),lambda r,n,i,O,aan,u:db.verf(r,n,i,O,aan,u),('kop','vleugel_r')),
    garchomp=(garchomp,('staart','romp','arm_l','arm_r','kop'),verf_g,('kop','arm_l','arm_r')),
    hydreigon=(hydreigon,('vleugel_l','vleugel_r','staart','romp','hoofd_l','hoofd_r','kop'),verf_h,('kop','hoofd_l','vleugel_r','hoofd_r')))
SCHAAL=dict(dragonite=.8,garchomp=.86,hydreigon=.9)
KB=dict(W=208,H=176,grond=22,u=.8)
def beeldje(soort,namen,aan=False,W=224,H=192,grond=22,u=None):
    u=u or SCHAAL[soort]; f,volg,vf,_=BEELD[soort]; O=f(); D=[];I={}
    for n in volg:
        if n in namen: I[n]=len(D); D+=O[n]
    for q in D: q.f=(lambda p,f=q.f:f(p/u)*u)
    r=beeld(W,H,D,grond=grond,fijn='rond')
    for n in I: vf(r,n,I[n],O,aan,u)
    a=r['img']; dicht(a); a[...,:3]&=0xF8; a[a[...,3]==0]=0; return a
if __name__=='__main__':
    vel=Image.new('RGBA',(3*232,3*200),(200,184,168,255))
    from concurrent.futures import ProcessPoolExecutor as E
    J=[]
    for s,(f,v,_,los) in BEELD.items(): J+=[(s,v,False),(s,v,True),(s,[n for n in v if n not in los],False)]
    with E(4) as e:
        for i,a in enumerate(e.map(beeldje,*zip(*J))): q=Image.fromarray(a); vel.paste(q,(i//3*232+4,i%3*200+4),q)
    vel.resize((vel.width*2,vel.height*2),0).convert('RGB').save(sys.argv[1])
