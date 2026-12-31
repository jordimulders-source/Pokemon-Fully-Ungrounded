"""De donderwolken achter de wolkgrot van Cloud Concourse (Jordi, 30 dec: "ja het wolken gebied moet uit meerdere zones bestaan en uiteindelijk donder wolken waar meer electric pokemon voor komen en de regionalm swablu";
"kunnen we zelf ook pallette swaps maken van die wolken"). Zelfde wolken als Cloud Concourse (proef7.py), andere kleuren: geen nieuwe tekeningen.
Bekijken: python3 -B nieuw7.py <uit.png> donderwolken"""
from landschap import *
from landschap import WOLKR
from proef7 import G7 as _G,pluimen
from bouwer import *
from wolkgrot import wolkgrot
def verf(wolk,lucht):
    """na het tekenen: elke wolk- en luchtkleur vervangen door die van het onweer"""
    van=[*WOLKR,*LUCHT_]; naar=[*hx(*wolk),*hx(*lucht)]; assert len(van)==len(naar),(len(van),len(naar))
    def f(k):
        for c in (k.g,k.b):
            o=c.a[...,:3].copy()
            for u,v in zip(van,naar): c.a[...,:3][(o==np.array(u)).all(-1)&(c.a[...,3]>0)]=v
    return f
BASIS=dict(bollig=True,buiten='lucht',bio=['wolk']*4,wh=[2,2,2,2],slinger=2,gras=1e9,strooi=.02,na=lambda k:pluimen(k,14))
G7={}
# het onweer zelf, een donderkop in vier lagen; je komt er bovenop uit een donkere wolkgrot
G7['donderwolken']=dict(BASIS,m=(64,70),seed=17,naleg=verf(('98a0bc','8088a8','646c90','484e74','303454'),('181834','20203c','2c2a4c','3c385c','504c70')),
 vlak=[(0,'v',14,58,10,8),(0,'v',44,57,11,7),(0,'s',[(14,59),(44,59)],4),(1,'v',42,54,6,3.6),(0,'v',52,37,8,7),(0,'s',[(51,58),(54,48),(53,38)],5),(0,'v',11,36,7,7),(1,'v',11,34,4,3),(0,'s',[(20,56),(16,46),(14,38)],4),
  (0,'v',32,20,18,15),(1,'v',32,18,14,11),(2,'v',32,15,10,8),(3,'v',32,12,6,4.4),(0,'s',[(52,38),(40,29)],5),(0,'s',[(12,38),(22,29)],4),(0,'v',5,8,3,3),(0,'v',58,10,4,3)],
 o=[(lambda:wolkgrot(True,donder=True),11,57,(7,5),None)],w=[[(14,58),(14,62),(24,59)],[(42,61),(42,54)],[(11,40),(11,34)],[(32,33),(32,27),(32,21),(32,12)]],it=[(8,60),(42,53),(11,33),(32,10)])
# het grotje boven op de hoogste stapel van Cloud Concourse: een holte in de wolk met iets om te pakken
def holte(k,WAND=hx('8470b4','6c5a9c','584888','483c74')):
    """na het verven: alles buiten de vloer wordt een wand van gestapelde pluimen, zodat je echt in de wolk staat"""
    verf(('f0e4fc','e0d0f4','c8b0e4','a088d0','7060a8'),('54488c','54488c','54488c','54488c','54488c'))(k)
    a=k.g.a[...,:3]; H,W=a.shape[:2]; N=160; t=np.full((N,N,3),WAND[3]); yy,xx=np.mgrid[0:N,0:N]; r=random.Random(11); B=[]
    for y in range(0,N,13):                                                                      # elke pluim een eigen maat en plek: nergens hetzelfde stuk
        x=0
        while x<N-8: B+=[(y+dy+b,x+a_,R) for dy,R in [(r.randrange(-6,7),r.choice((11,14,17,21,25)))] for a_ in (-N,0,N) for b in (-N,0,N)]; x+=r.randrange(16,34)          # sluit om de 10 vakken aan
    for y0,x0,R in sorted(B):
        d=np.hypot(xx-x0,yy-y0); v=d<=R; h=(yy-y0)/R+.25*(xx-x0)/R
        for c,m in ((1,v),(0,v&(d>R-2.2)&(h<.1)),(2,v&(h>.38)),(3,v&(h>.8))): t[m]=WAND[c]
    m=(a==np.array(hx('54488c')[0])).all(-1); a[m]=np.tile(t,(H//N+1,W//N+1,1))[:H,:W][m]
def holte_dicht(k): k.dicht[25:]=True                              # de vloer loopt zichtbaar door naar buiten, maar de uitgang is rij 24
G7['wolkholte']=dict(BASIS,m=(30,31),seed=5,strooi=0,na=holte_dicht,naleg=holte,
 vlak=[(0,'v',15,15,8,6),(0,'r',13,17,16,30),(1,'v',15,11,5,3)],recht=[(13,4,12,25)],w=[[(14,23),(14,16)],[(14,16),(14,11)]],it=[(16,9)])
UIT7=dict(wolkholte=dict(zuid=([(14,24),(15,24)],'Z')),donderwolken=dict(grot=([(14,57)],'D')))
