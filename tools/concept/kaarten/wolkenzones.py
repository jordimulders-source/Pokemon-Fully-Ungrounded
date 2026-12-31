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
BASIS=dict(buiten='lucht',bio=['wolk']*4,wh=[2,2,2,2],slinger=2,gras=1e9,strooi=.02,na=lambda k:pluimen(k,14))
G7={}
# het onweer zelf, een donderkop in vier lagen; je komt er bovenop uit een donkere wolkgrot
G7['donderwolken']=dict(BASIS,m=(64,70),seed=17,naleg=verf(('98a0bc','8088a8','646c90','484e74','303454'),('181834','20203c','2c2a4c','3c385c','504c70')),
 vlak=[(0,'v',14,58,10,8),(0,'v',44,57,11,7),(0,'s',[(14,59),(44,59)],4),(1,'v',42,54,6,3.6),(0,'v',52,37,8,7),(0,'s',[(51,58),(54,48),(53,38)],5),(0,'v',11,36,7,7),(1,'v',11,34,4,3),(0,'s',[(20,56),(16,46),(14,38)],4),
  (0,'v',32,20,18,15),(1,'v',32,18,14,11),(2,'v',32,15,10,8),(3,'v',32,12,6,4.4),(0,'s',[(52,38),(40,29)],5),(0,'s',[(12,38),(22,29)],4),(0,'v',5,8,3,3),(0,'v',58,10,4,3)],
 o=[(lambda:wolkgrot(True,donder=True),11,57,(7,5))],w=[[(14,58),(14,62),(24,59)],[(42,61),(42,54)],[(11,40),(11,34)],[(32,33),(32,27),(32,21),(32,12)]],it=[(8,60),(42,53),(11,33),(32,10)])
UIT7=dict(donderwolken=dict(grot=([(14,57)],'D')))
