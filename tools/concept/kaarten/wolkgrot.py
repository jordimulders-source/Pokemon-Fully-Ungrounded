"""De wolkgrot aan het eind van Cloud Concourse (Jordi, 31 dec): een wolk die al gedeeltelijk donderwolk is; er komt een opening in als het dondergedeelte open is.
Elke pluim is een bol met licht van linksboven, van achteren naar voren gestapeld; van buiten naar het midden loopt de kleur van wolk naar donderwolk."""
import math,numpy as np
from eigen import C
from sielo import hx
LICHT=hx('ffffff','fff4f8','f8d8f0','d8b0e8','a088d0'); MIDDEN=hx('d8c8ec','b8a4d8','9080b8','685c94','484e74'); DONDER=hx('8088a8','646c90','484e74','3a3c62','282848')
BOVEN=hx('98a0bc','8088a8','646c90','484e74','303454'); LIJN=hx('303454')[0]; GAT=hx('282848','1c1a36','120f26'); FLITS=hx('fff8c0','f8d850')
# pluimen: x, y (midden), straal, kleur (0 wolk, 1 half, 2 donder); van achter naar voren
P_=[(38,26,11,1),(53,19,13,2),(70,22,12,2),(85,31,11,1),(24,37,11,0),(39,38,13,1),(57,35,15,2),(75,38,14,2),(92,43,11,0),(14,50,11,0),(28,52,13,0),(44,52,12,1),(69,52,13,2),(85,55,12,1),(100,56,10,0),
 (9,66,9,0),(21,67,12,0),(36,68,11,1),(56,58,11,2),(76,68,11,2),(91,68,12,0),(103,69,8,0)]
VOOR=[(12,78,8,0),(26,79,9,0),(39,78,8,1),(73,78,8,2),(86,79,9,1),(99,78,8,0)]; DEUR=[(49,72,10,2),(62,71,10,2),(56,78,9,2)]
RAND=[(-1,9,12,0),(113,8,12,0),(12,3,13,0),(100,3,13,0),(27,4,12,0),(87,4,12,1),(42,3,13,1),(73,3,13,2),(57,2,14,2),(4,25,12,0),(108,24,12,0),(22,20,12,0),(92,20,12,1),(3,41,11,0),(109,42,11,0)]   # tegen de bovenrand van de kaart: de wolk loopt door buiten beeld
Y1=85
def schicht(c,mx):
    """bliksem diep in de opening: dunne, vertakte schicht van boven tot onder, met een blauwe gloed die de grot verlicht"""
    from PIL import Image,ImageDraw
    p=Image.new('L',(40,90)); d=ImageDraw.Draw(p); T=[(24,47),(20,54),(23,57),(16,65),(20,68),(17,75),(18,81)]
    d.line(T,fill=2,width=2); d.line([(23,57),(28,62),(26,66),(29,70)],fill=1); d.line([(16,65),(12,69),(13,73)],fill=1); v=np.array(p)
    yy,xx=np.nonzero(v); 
    for y in range(47,85):
        for x in range(4,36):
            X=mx-20+x; q=tuple(int(u) for u in c.a[y,X,:3]); D=np.hypot(yy-y,xx-x).min()
            if q not in [tuple(int(u) for u in g) for g in GAT]: continue                                  # alleen in het gat, niet over de pluimen
            if v[y,x]: c.p(X,y,FLITS[0] if v[y,x]==2 else FLITS[1])
            elif D<1.5: c.p(X,y,DONDER[1])
            elif D<3.3: c.p(X,y,DONDER[3])
            elif D<5.5: c.p(X,y,DONDER[4])
def wolkgrotje(W=208,H=88,mx=112):
    """klein gat in de bovenste laag van de wolkentoren, voor een voorwerp of een Pokémon. De pluimen groeien uit de laag zelf (Jordi, 31 dec: "organisch vast te maken aan de bovenste verdieping").
    Bewust scheef: hoge top links, lage rechts, brede lage opening. Een gespiegelde ronde berg leek op "hoofd van een mens" (Jordi)."""
    c=C(W,H); y1=H-1; G=hx('9080b8','685c94','484e74')
    A=[(60,26,25,0),(28,48,17,0),(92,40,18,0),(150,50,19,0),(122,52,15,0),(10,66,10,0),(46,58,21,0),(176,68,13,0),(78,62,16,0),(140,70,15,0),(26,74,12,0)]     # x, y, straal, kleur; achter naar voren
    B=[(66,77,11,0),(82,79,8,0),(130,78,9,0),(156,79,8,0),(44,79,8,0)]
    def pluim(i,cx,cy,r,k):
        cx+=8                                                   # opening twee cellen breed, recht boven de trap (Jordi, 31 dec: "de trap moet alignen met de ingang")
        for y in range(max(0,cy-r-1),min(H,cy+r+2)):
            for x in range(max(0,cx-r-1),min(W,cx+r+2)):
                d=math.hypot(x-cx,y-cy); s=(y-cy)/r+.3*(x-cx)/r
                if d<=r+.3: g=.10*abs(math.sin((x-cx)*.36+i)); c.p(x,y,LICHT[0 if r-d<2.6 and s<.1 else 1 if s<.55-g else 2 if s<.86-g else 3])
                elif d<=r+1.3 and s<-.35 and c.a[y,x,3]>0: c.p(x,y,LICHT[2])                                  # alleen linksboven een zacht lijntje: geen krullen
    for i,q in enumerate(A): pluim(i,*q)
    for y in range(60,y1+1):
        w=16*math.sqrt(max(0,1-((78-y)/17)**2)) if y<78 else 16
        for x in range(W):
            g=w-abs(x+.5-mx)
            if g>=0: q=min(g,(y-60)*.7); c.p(x,y,G[0 if q<2.5 else 1 if q<5 else 2])
    for i,q in enumerate(B): pluim(i,*q)
    return c
def wolkgrot(open_=True,W=112,H=88,donder=False,rand=False):
    """donder=True: dezelfde grot van binnen het onweer gezien, helemaal donderwolk (je komt er bovenop uit)"""
    U=16 if rand else 0; W+=2*U                                                                           # met rand: een tegel breder aan elke kant
    R3=(BOVEN,DONDER,DONDER) if donder else (LICHT,MIDDEN,DONDER)
    c=C(W,H); a=c.a; wie=np.full((H,W),-1); N=len(P_)+(len(RAND) if rand else 0); L=(RAND if rand else [])+P_+([] if open_ else DEUR)+VOOR; mx=56+U; L=[(x+U,*q) for x,*q in L]
    def gat(x,y):
        if y<48 or y>Y1: return -1
        w=16 if y>=62 else math.sqrt(max(0,256-((62-y)*1.2)**2)); return w-abs(x+.5-mx)
    def pluim(i,cx,cy,r,k,masker=None):
        R=R3[k]
        for y in range(max(0,cy-r),min(Y1+1,cy+r+1)):
            for x in range(max(0,cx-r),min(W,cx+r+1)):
                d=math.hypot(x-cx,y-cy)
                if d>r+.3: continue
                rand=r-d; s=(y-cy)/r+.22*(x-cx)/r; golf=.10*abs(math.sin((x-cx)*.42+i))                  # schaduw onderin met een bolle rand, net als onder onze wolkenvloer
                t=0 if rand<2.2 and s<.25 else 1 if s<.42-golf else 2 if s<.78-golf else 3
                c.p(x,y,R[t]); wie[y,x]=i
        for j,i_,w in (((-.30,-.35,.5),(-.05,.15,.4)),(),((-.15,-.5,.6),),((-.35,.0,.45),),((.05,-.4,.35),(-.2,.1,.5)))[(i*3+cx)%5]:   # krulletjes: per pluim anders, of geen
            for x in range(int(cx+i_*r),int(cx+i_*r+w*r)): c.p(x,int(cy+j*r),R[0]); c.p(x+1,int(cy+j*r)+1,R[2])
    for i,q in enumerate(L):
        if open_ and i==N:                                                                          # eerst het gat, dan de pluimen ervoor
            for y in range(48,Y1+1):
                for x in range(mx-16,mx+17):
                    g=gat(x,y)
                    if g<0: continue
                    diep=min(g,(y-48)*.8); c.p(x,y,GAT[0] if diep<3 else GAT[1] if diep<7 else GAT[2]); wie[y,x]=90
            for x0,y0,r,k in ((39,59,6,2),(44,51,6,2),(56,46,7,2),(67,51,6,2),(72,59,6,2)): pluim(91,x0+U,y0,r,k)       # kraag van pluimen om de opening
            if not donder: schicht(c,mx)
        pluim(i,*q)
    vol=a[...,3]>0; o=a.copy()
    for y in range(H):
        for x in range(W):
            if vol[y,x] and any((not(0<=v<H and 0<=u<W) or not vol[v,u]) and not(rand and v<8) for v,u in ((y-1,x),(y,x-1),(y,x+1),(y+1,x))):
                k=(L[wie[y,x]] if 0<=wie[y,x]<len(L) else (0,0,0,2))[3]; o[y,x,:3]=(R3[0][3],R3[1][3],R3[2][3])[k] if y<Y1-6 else LIJN if k else R3[0][4]
    a[:]=o; return c
if __name__=='__main__':
    import sys
    from PIL import Image
    g=Image.open(sys.argv[1]).convert('RGBA'); s=Image.open('../../../graphics/object_events/pics/people/brendan/walking.png'); i=s.crop((48,0,64,32)) if 0 else s.crop((16,0,32,32)); m=Image.frombytes('L',i.size,i.tobytes()).point(lambda v:255 if v else 0); L=[]
    for op in(0,1):
        b=g.crop((1040,150,1200,310)); w=Image.fromarray(wolkgrot(op).a.astype(np.uint8)); b.paste(w,(24,20),w); b.paste(i.convert('RGBA'),(72,96),m); L.append(b.resize((800,800),0))
    o=Image.new('RGB',(1620,800)); [o.paste(q.convert('RGB'),(k*820,0)) for k,q in enumerate(L)]; o.save(sys.argv[2])
