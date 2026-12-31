"""Keurplaat ronde 4: assets niet los, maar in een stukje echte kaart (gras, klinkers, water, schaduw, speler ernaast).
python3 switi_proef4.py <uit.png>"""
import sys
import switimoksi2 as z
from switimoksi2 import *
import switi_natuur4 as n4
def grond(H=20,B=30,water=14):
    k=Kaart(B,H,'proef'); k.ramps=[GRAS,KLINK,RIV]; k.zuinig=k.vastrots=True; k.padramp=[KLINK]; k.gras(np.ones((k.ph,k.pw),bool),GRAS,6,5); return k
def scene(uit,natuur,paden=(),nat=None,varend=(),volk=(),mon=(),B=30,H=20,schaal=3):
    k=grond(H,B); p=np.zeros((H,B),bool)
    for q in paden: p|=k.m(q)
    if nat is None: n_=np.zeros((H,B),bool)
    else: n_=np.arange(H)[:,None]>=np.full(B,nat)[None]
    p&=~n_; k.pad(p,KLINK,GRAS,'keienvol',4)
    if n_.any(): kade=rond(n_,6); k.water(kade,RIV,True,9); k.dicht|=n_
    k.p=p
    for o,x,y,sch,maat in sorted(natuur,key=lambda q:q[2]): k.zetob(o,x,y,sch,maat)
    k.leg() if hasattr(k,'leg') else 0
    a=k.g.a.copy(); bo=k.b.a[...,3]>0; a[bo]=k.b.a[bo]; im=Image.fromarray(a[...,:3])
    for o,x,y in varend: figuur(im,o,round(x*P),round((y+1)*P)-o.h)
    im=poppen(im,volk,bo,mon); im.resize((im.width*schaal,im.height*schaal),0).save(uit); return im
if __name__=='__main__':
    n=n4
    scene(sys.argv[1],[(n.boom4(),1,5,'rond',(3,1)),(n.boom4(n.DIEP,1),5,6,'rond',(3,1)),(n.boom4(),8,4,'rond',(3,1)),(n.palm4(),12,6,'rond',(4,1)),(n.palm4(),19,9,'rond',(4,1)),
      (n.struik4(),3,9,'rond',(2,1)),(n.struik4(n.ROZE_),6,10,'rond',(2,1)),(n.struik4(n.GEELB),17,5,'rond',(2,1)),(n.struik4(n.ROZE_),24,6,'rond',(2,1))],paden=[(0,11,29,13),(24,0,27,13)],nat=14,
      varend=[(n.boot4('rood',[('woman_2',24,0),('man_3',40,0)],True),2,17),(n.boot4('blauw',[('girl_3',24,0),('old_man',40,3)],True),11,18),(n.boot4('groen',[('fisherman',32,3)]),20,17)],
      volk=[('brendan/walking',10,9,0),('woman_1',16,12,2),('boy_1',4,8,0),('girl_2',22,10,1)])
