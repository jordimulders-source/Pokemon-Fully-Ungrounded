"""Cloud Concourse (Wolken), zone 2 en 3 (Jordi, 30 dec: "ja het wolken gebied moet uit meerdere zones bestaan en uiteindelijk donder wolken waar meer electric pokemon voor komen en de regionalm swablu";
"kunnen we zelf ook pallette swaps maken van die wolken"). Zelfde wolken als zone 1 (proef7.py), andere kleuren: geen nieuwe tekeningen.
Bekijken: python3 -B nieuw7.py <uit.png> wolken2"""
from landschap import *
from landschap import WOLKR
from proef7 import G7 as _G
from bouwer import *
def verf(wolk,lucht):
    """na het tekenen: elke wolk- en luchtkleur door die van deze zone vervangen"""
    van=[*WOLKR,*LUCHT_]; naar=[*hx(*wolk),*hx(*lucht)]; assert len(van)==len(naar),(len(van),len(naar))
    def f(k):
        for c in (k.g,k.b):
            o=c.a[...,:3].copy()
            for u,v in zip(van,naar): c.a[...,:3][(o==np.array(u)).all(-1)&(c.a[...,3]>0)]=v
    return f
BASIS=dict(buiten='lucht',bio=['wolk']*4,wh=[2,2,2,2],slinger=2,gras=1e9,strooi=.012)
G7={}
# zone 2: het trekt dicht. Boven ligt een lange bank met twee toppen; onderlangs kom je bij het gat naar het onweer
G7['wolken2']=dict(BASIS,m=(76,60),seed=11,naleg=verf(('f0f4fc','dce4f0','c0cce0','98a8c8','7080a8'),('38507c','48648c','5c789c','7890ac','98b0c4')),
 vlak=[(0,'s',[(0,46),(12,46)],6),(0,'v',14,45,9,7),(1,'v',14,42,5,3.4),(0,'v',35,49,9,6),(0,'s',[(14,47),(34,49)],4),(0,'v',38,28,13,9),(1,'v',38,26,9,6),(2,'v',38,23,5,3),(0,'s',[(35,48),(38,32)],4),(0,'v',14,18,8,6),(1,'v',14,16,5,3),(0,'s',[(34,32),(14,21)],4),
  (0,'v',60,40,9,7),(1,'v',60,38,6,4),(0,'s',[(40,34),(60,43)],4),(0,'v',60,14,11,7),(0,'s',[(67,40),(66,14)],5),(0,'s',[(60,14),(75,14)],6),(0,'v',5,5,3,2.4),(0,'v',70,55,4,2.6)],
 w=[[(14,49),(14,42)],[(38,34),(38,29),(38,23)],[(14,22),(14,16)],[(60,45),(60,38)]],it=[(14,15),(38,22),(60,37)])
# zone 3: het onweer zelf, een donderkop in vier lagen
G7['wolken3']=dict(BASIS,m=(64,70),seed=17,naleg=verf(('98a0bc','8088a8','646c90','484e74','303454'),('181834','20203c','2c2a4c','3c385c','504c70')),
 vlak=[(0,'s',[(0,58),(14,58)],6),(0,'v',14,58,9,7),(1,'v',14,55,5,3.4),(0,'v',44,57,11,7),(0,'s',[(14,59),(44,59)],4),(1,'v',42,54,6,3.6),(0,'v',52,37,8,7),(0,'s',[(51,58),(54,48),(53,38)],5),(0,'v',11,36,7,7),(1,'v',11,34,4,3),(0,'s',[(20,56),(16,46),(14,38)],4),
  (0,'v',32,20,18,15),(1,'v',32,18,14,11),(2,'v',32,15,10,8),(3,'v',32,12,6,4.4),(0,'s',[(52,38),(40,29)],5),(0,'s',[(12,38),(22,29)],4),(0,'v',5,8,3,3),(0,'v',58,10,4,3)],
 w=[[(14,62),(14,55)],[(42,61),(42,54)],[(11,40),(11,34)],[(32,33),(32,27),(32,21),(32,12)]],it=[(14,54),(42,53),(11,33),(32,10)])
_R=lambda x,y:[(x,y),(x,y+1)]
UIT7=dict(wolken2=dict(west=(_R(0,46),'W'),oost=(_R(75,14),'O')),wolken3=dict(west=(_R(0,58),'W')))
