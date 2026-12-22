"""Drie grotten met dezelfde tegelvormen in andere kleuren (samen één tegelset): spoortunnel, ijsgrot, lagunegrot. python3 tools/concept/kaarten/grotten.py"""
from sielo import *
from zout import rails_h,rails_v,boogspoor
DK=hx('504060','403050','302040','281838','201030'); VL=hx('c8b0a0','a89088','887078','605060','383048'); IJV=hx('e8f8ff','c0e0f0','98c0e0','6890c0','385080'); LAV=hx('d8a898','b88078','905c64','684454','402c40'); ST_=hx('d0c0b8','a89898','807080','584c64','302840')
def grot(W,H,naam,gangen,kamers,vloer,wand,rots,seed):
    """gangen: punten van 3 breed; kamers: vlekken; alles daarbuiten is rots"""
    k=Kaart(W,H,naam); k.grotvloer=True; f=np.zeros((H,W),bool)
    for pts in gangen: f|=weg(W,H,pts,b=3)
    for cx,cy,a,b,s in kamers: f|=vlek(W,H,cx,cy,a,b,s,.25)
    f[:4]=False; ro=~f
    for _ in range(3):                                          # rots is overal minstens drie rijen hoog
        for y in range(1,H-3):
            for x in range(W):
                if ro[y,x] and not ro[y-1,x] and not(ro[y+1,x] and ro[y+2,x]): ro[y,x]=False
    k.vloer=~ro; k.ramps=[vloer,DK]; k.gras(np.ones((k.ph,k.pw),bool),vloer,4,3); klifset(k,[ro],wand,ROTS,DK,np.zeros((k.ph,k.pw),bool),vol=True); top=rond(np.vstack([ro[2:],np.repeat(ro[-1:],2,0)])); k.gras(top,DK,0,0,spik=0); k.zet(top&edge(top,2),wand[2]); k.zet(top&edge(top,1),wand[4])
    k.dicht|=ro; k.niv[:]=0; k.rots=rots; return k
def puinig(k,seed,n=.05):
    v=leeg(k,np.zeros((k.H,k.W),bool)); r=random.Random(seed); ro=[kei(k.rots),kei(k.rots,1)]
    for y in range(2,k.H-3):
        for x in range(1,k.W-1):
            if v[y,x] and k.dicht[y-1:y+2,x-1:x+2].sum()>=3 and r.random()<n*4 and not k.dicht[y,x-1:x+2:2].all() and v[y+1,x] and (v[y,x-1] and v[y+1,x-1] or v[y,x+1] and v[y+1,x+1]): k.zetob(ro[r.randrange(2)],x,y,None); k.dicht[y,x]=True; v[max(0,y-2):y+3,max(0,x-2):x+3]=False
def tunnel():
    W,H=46,34; k=grot(W,H,'Spoortunnel',[[(6,33),(6,24),(10,20),(20,19),(30,20),(36,24),(36,33)],[(10,20),(8,12),(14,7),(24,8),(30,12),(30,20)],[(24,8),(35,7),(40,10)],[(20,19),(20,27)]],[(8,21,4,3,1),(34,21.5,5,3.6,2),(20,28,5,3,3),(40,10,3.4,2.6,4),(13,8,4,2.6,5)],VL,ST_,ST_,1)
    k.houd=[(41,10),(22,27),(12,8),(7,31),(37,31)]
    rails_h(k,17*P,33*P+7,20*P); boogspoor(k,33*P+8,24*P+8,4*P,-math.pi/2,0); rails_v(k,37*P,24*P+8,34*P-1)
    for x,y in ((41,10),(22,27),(12,8)): k.zetob(item(),x,y,None,(1,1))
    puinig(k,3); k.extra=[(7,33),(37,33),(41,11),(22,28),(12,9)]; return k
def ijsgrot():
    W,H=44,38; k=grot(W,H,'IJsgrot',[[(6,37),(6,28),(12,25),(20,27),(28,25),(28,16),(20,14),(12,15),(9,9)],[(28,16),(36,13),(37,7)],[(28,25),(36,28),(36,37)],[(12,25),(12,15)]],[(20,27,5,3.4,1),(28,16,4,3,2),(10,8,4,2.6,3),(37,8,3.4,2.6,4),(12,20,3,3,5)],IJV,IJS,IJS,2)
    k.houd=[(10,8),(38,8),(23,27),(7,35),(37,35)]
    for x,y in ((10,7),(38,7),(23,27)): k.zetob(item(),x,y,None,(1,1))
    for x,y in ((23,26),(16,28),(30,15),(11,19)): leeg(k,np.zeros((H,W),bool))[y-1:y+1,x:x+2].all() and k.zetob(ijspegel(),x,y,None,(2,1))
    puinig(k,4); k.extra=[(7,37),(37,37),(10,8),(38,8),(23,28)]; return k
def lagunegrot():
    W,H=40,36; k=grot(W,H,'Lagunegrot',[[(18,35),(18,27),(10,24),(8,16),(14,11),(22,12)],[(18,27),(27,25),(32,18),(29,11),(22,12)],[(8,16),(4,10),(7,7)],[(18,27),(20,19)]],[(18,26,4,3,1),(9,20,3.4,3,2),(30,20,4,3.4,3),(22,11,5,3,4),(7,7,3.4,2.4,5),(20,19,3.4,2.4,6)],LAV,VULK,VULK,3)
    k.houd=[(7,7),(20,18),(23,10),(19,33)]
    for x,y in ((7,7),(20,18),(23,10)): k.zetob(item(),x,y,None,(1,1))
    for x,y in ((28,21),(10,21),(17,12)): leeg(k,np.zeros((H,W),bool))[y-1:y+1,x:x+2].all() and k.zetob(modderpoel(),x,y,None,(2,1))
    puinig(k,5); k.extra=[(19,35),(7,8),(20,19),(23,11)]; return k
KG=hx('b8a0c0','988098','786080','584468','382c48'); LUG=hx('b8b0a8','908880','706860','504848','302c30')
def _g(W,H,naam,g,ka,items,vl,ro,rots,seed,extra=lambda k:None):
    k=grot(W,H,naam,g,ka,vl,ro,rots,seed); k.houd=[(x,y+1) for x,y in items]+[g[0][0]]; extra(k)
    for x,y in items: k.zetob(item(),x,y,None,(1,1))
    puinig(k,seed+3); return k
def kratergrot():
    def ster(k):
        from bouwer import bol_
        k.zetob(bol_(),20,12,None,(4,2)); 
        for x,y in ((17,12),(26,12),(18,16),(25,16)): leeg(k,np.zeros((k.H,k.W),bool))[y-1:y+1,x:x+2].all() and k.zetob(ijspegel(1),x,y,None,(2,1))
    return _g(44,38,'Kratergrot',[[(22,37),(22,30),(12,28),(8,20),(14,14),(22,14)],[(22,30),(34,28),(36,20),(30,14),(22,14)],[(8,20),(5,12)],[(36,20),(39,10)]],[(22,13,7,4.4,1),(9,21,4,3,2),(35,21,4,3,3),(5,11,3,2.4,4),(38,9,3,2.4,5),(22,29,4,2.4,6)],[(5,11),(39,9),(22,24)] if 0 else [(5,11),(39,9)],KG,LAV,LAV,6,ster)
def gletsjergrot():
    return _g(48,44,'Gletsjergrot',[[(8,43),(8,34),(16,30),(26,32),(38,28),(38,18),(26,16),(14,18),(10,10)],[(26,32),(26,16)],[(38,18),(40,8)],[(16,30),(14,18)],[(26,32),(38,36),(38,43)]],[(16,30,5,3,1),(37,20,5,3.4,2),(26,15,5,3.4,3),(10,9,3.4,2.6,4),(40,8,3.4,2.6,5),(26,33,4,2.6,6)],[(10,8),(41,7),(26,24),(39,35)] if 0 else [(10,8),(41,7),(27,14)],IJV,IJS,IJS,8)
def spooktrein():
    def rail(k): rails_v(k,23*P,6*P,30*P); rails_h(k,8*P,23*P+7,30*P) if 0 else None
    return _g(48,48,'Spooktunnel',[[(8,47),(8,38),(16,34),(24,32),(24,20),(24,8)],[(24,20),(36,18),(40,10)],[(24,32),(36,34),(40,40),(40,47)],[(16,34),(10,24),(14,14),(24,10)]],[(24,8,4,2.8,1),(38,10,4,3,2),(16,34,4,3,3),(11,23,3.4,3,4),(24,26,5,4,5),(37,34,4,3,6)],[(40,9),(10,22),(24,7)],LUG,VULK,VULK,9,rail)
if __name__=='__main__':
    for f,s in ((tunnel,(7,32)),(ijsgrot,(7,35)),(lagunegrot,(19,33))): k=f(); toon4(k,f.__name__,s,k.extra,'proto5')
