"""De zestien wallpapers van de pc-boxen: scenes van 160x128 in 7 kleuren.
Los draaien geeft een overzicht: python3 tools/grounded/pc_wallpapers.py uit.png
pc_scherm.py maakt er tegels van (max 255 per wallpaper; de vakjes zijn een donkerder versie van dezelfde scene)."""
import math,random,sys
from PIL import Image,ImageDraw
W,H=160,128
BAY=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
class Doek:
    def __init__(s,k=0):
        s.im=Image.new('P',(W,H),k);s.d=ImageDraw.Draw(s.im);s.px=s.im.load();s.r=random.Random(7)
    def p(s,x,y,k):
        x,y=int(x),int(y)
        if 0<=x<W and 0<=y<H:s.px[x,y]=k
    def verloop(s,y0,y1,kl):
        """banden van boven naar beneden, met een korte rasterovergang"""
        n=len(kl);b=(y1-y0)/n
        for y in range(y0,y1):
            t=(y-y0)/b;i=min(int(t),n-1);f=t-i
            for x in range(W):
                k=i+1 if i<n-1 and f>.6 and (f-.6)/.4*16>BAY[y%4][x%4] else i
                s.px[x,y]=kl[k]
    def onder(s,f,k):
        for x in range(W):s.d.line([x,int(f(x)),x,H-1],fill=k)
    def schijf(s,x,y,r,k):
        for yy in range(-r,r+1):
            b=int(math.sqrt(max(0,(r+.4)**2-yy*yy)));s.d.line([x-b,y+yy,x+b,y+yy],fill=k)
    def den(s,x,y,h,k,l=None,sneeuw=None):
        """naaldboom met lagen; y = voet"""
        lagen=max(3,h//9);s.d.rectangle([x-1,y-3,x,y],fill=k);top=y-h
        for i in range(lagen):
            a=top+i*(h-4)//lagen-(2 if i else 0);b=top+(i+1)*(h-4)//lagen+1;br=3+int((i+1)*h*.24/lagen)
            for yy in range(a,b+1):
                w=int(br*(yy-a)/(b-a))+(yy%2 if yy>b-3 else 0)
                s.d.line([x-w,yy,x+w,yy],fill=k)
                if l is not None and w>2:s.d.line([x-w+1,yy,x-w+max(1,w//2)-(yy%2),yy],fill=l)
                if sneeuw is not None and yy>b-4 and w>2:s.d.line([x-w,yy,x-w//3-(yy%3),yy],fill=sneeuw)
    def ster(s,n,y0,y1,k,groot=None):
        for i in range(n):
            x,y=s.r.randrange(W),s.r.randrange(y0,y1);s.p(x,y,k)
            if groot is not None and i%5==0:
                for a,b in((1,0),(-1,0),(0,1),(0,-1)):s.p(x+a,y+b,groot)
    def berg(s,pt,k,licht=None,donker=None,sneeuw=None,sh=0):
        """bergketen uit toppen [(x,y)...]; links van elke top belicht"""
        s.d.polygon([(pt[0][0],H)]+pt+[(pt[-1][0],H)],fill=k)
        for i in range(1,len(pt)-1):
            (x0,y0),(x,y),(x1,y1)=pt[i-1:i+2]
            if y<y0 and y<y1:
                if donker is not None:
                    q=[(x,y)];xx=x
                    for j in range(1,40):
                        xx+=s.r.choice([-2,-1,0,1,2]) if j%3==0 else 0;q.append((xx+j//6,y+j*(H-y)//40))
                    s.d.polygon(q+[(x1+(x1-x),H),(x1,y1)],fill=donker)
                if sneeuw is not None and sh:
                    for yy in range(sh):
                        a=x+(x0-x)*yy/max(1,y0-y);b=x+(x1-x)*yy/max(1,y1-y)
                        for xi in range(int(a)+1,int(b)):
                            if yy<sh-4+3*math.sin(xi*1.3)+((xi*7)%5-2):s.p(xi,y+yy,sneeuw if xi<=x+yy//5 or licht is None else licht)
    def gras(s,y,k,h=5,stap=3):
        for x in range(-2,W+2,stap):
            hh=s.r.randrange(2,h+1);dx=s.r.choice([-1,0,1])
            s.d.line([x,y,x+dx,y-hh],fill=k)
def bos():
    c=Doek();c.verloop(0,70,[0,1,2])
    c.schijf(118,26,11,3);c.schijf(118,26,9,6)
    for x in range(-4,170,11):c.den(x+c.r.randrange(-2,3),92,c.r.randrange(34,52),3)
    for x in range(4,170,21):c.den(x+c.r.randrange(-3,4),108,c.r.randrange(46,62),4,3)
    c.onder(lambda x:106+2*math.sin(x/11),5);c.gras(107,5,5)
    for x in(8,56,104,150):c.den(x,124,44 if x!=56 else 34,5,4)
    for i in range(16):
        x,y=c.r.randrange(W),c.r.randrange(60,122);c.p(x,y,6)
    for i in range(24):
        x,y=c.r.randrange(W),c.r.randrange(112,127);c.d.line([x,y,x+1,y-2],fill=4);c.d.line([x,y,x-1,y-2],fill=4)
    return c.im,[(24,44,72),(32,72,88),(48,112,104),(72,152,112),(40,104,80),(16,56,56),(240,240,168)]
def stad():
    c=Doek();c.verloop(0,96,[0,0,1,2]);c.ster(22,2,44,6)
    c.schijf(34,24,10,6);c.schijf(39,21,9,0)
    x=0
    while x<W:
        b=c.r.randrange(10,20);t=c.r.randrange(44,74);c.d.rectangle([x,t,x+b-1,H],fill=3)
        if b>14:c.d.line([x+b//2,t-7,x+b//2,t],fill=3)
        for yy in range(t+4,H,6):
            for xx in range(x+2,x+b-3,4):
                if c.r.random()<.25:c.d.rectangle([xx,yy,xx+1,yy+1],fill=2)
        x+=b
    for x,b,t in((2,24,72),(32,18,88),(56,26,60),(88,20,82),(112,22,68),(138,20,90)):
        c.d.rectangle([x,t,x+b-1,H],fill=4);c.d.line([x,t,x,H],fill=2);c.d.line([x,t,x+b-1,t],fill=2)
        if b>20:c.d.rectangle([x+6,t-5,x+b-8,t],fill=4);c.d.line([x+b//2,t-14,x+b//2,t-5],fill=4);c.p(x+b//2,t-15,5)
        for yy in range(t+5,H-4,7):
            for xx in range(x+4,x+b-4,5):
                if c.r.random()<.6:c.d.rectangle([xx,yy,xx+1,yy+2],fill=c.r.choice([5,5,6]))
    return c.im,[(24,28,72),(64,48,112),(136,80,136),(56,56,112),(28,32,64),(248,184,88),(255,240,184)]
def woestijn():
    c=Doek();c.verloop(0,72,[0,1,2])
    c.schijf(50,38,17,3);c.schijf(50,38,14,6)
    f1=lambda x:62+6*math.sin(x/23+1.2);c.onder(f1,5)
    def duin(top,y0,br,h):
        """duin: belichte linkerkant, schaduwkant rechts achter een slingerende kam"""
        kam=lambda y:top+(y-y0)*.5+6*math.sin((y-y0)/10)
        for x in range(W):
            y=y0+h*(1-math.cos(min(math.pi,abs(x-top)/br*math.pi)))/2
            for yy in range(int(y),H):c.px[x,yy]=3 if x<kam(yy) else 4
            for yy in range(int(y),int(y)+2):
                if yy<H and x>=kam(yy):c.px[x,yy]=5
    duin(116,60,96,34);duin(34,80,90,30);duin(128,100,80,22)
    for j,(a,b) in enumerate(((8,96),(20,106),(4,114),(38,118))):
        for x in range(a,a+44):
            y=b+2*math.sin(x/4.)
            if c.im.getpixel((x,int(y)))==3:c.p(x,y,4)
    for x,y,h in((92,112,20),(18,92,13)):
        c.d.rectangle([x,y-h,x+3,y],fill=0);c.d.line([x-5,y-h+5,x-5,y-h//2],fill=0);c.d.line([x-5,y-h//2,x,y-h//2],fill=0)
        c.d.line([x+8,y-h+3,x+8,y-h//2-3],fill=0);c.d.line([x+3,y-h//2-3,x+8,y-h//2-3],fill=0)
    return c.im,[(88,40,88),(168,72,88),(224,120,80),(240,176,96),(200,120,72),(144,80,72),(255,240,176)]
def acacia(c,x,y,h,k,l):
    c.d.line([x,y,x+1,y-h+4],fill=k);c.d.line([x+1,y,x+2,y-h+4],fill=k)
    c.d.line([x+1,y-h//2,x-h//3,y-h+3],fill=k);c.d.line([x+1,y-h//2,x+h//3+2,y-h+2],fill=k)
    for dx,dy,b in((-h//3,0,h//2),(h//3,-2,h//2),(0,-4,h//2+2)):
        for yy in range(5):
            w=b*[5,8,10,9,6][yy]//10;c.d.line([x+dx-w,y-h+dy+yy,x+dx+w,y-h+dy+yy],fill=l if yy==0 else k)
def savanne():
    c=Doek();c.verloop(0,84,[0,1,2,3])
    c.schijf(104,66,21,6)
    for y in(60,66,72,78):c.d.line([80,y,128,y],fill=3)
    c.berg([(-10,86),(20,78),(46,82),(70,76),(100,84),(140,77),(170,86)],4)
    c.onder(lambda x:88,3);c.gras(89,3,3);acacia(c,18,92,20,4,4);acacia(c,142,94,17,4,4)
    c.onder(lambda x:98+2*math.sin(x/14),4);c.gras(99,4,5);acacia(c,58,104,46,5,5)
    c.onder(lambda x:114+2*math.sin(x/9),5);c.gras(115,5,7,2)
    for x,y in((88,24),(97,20),(108,26)):
        c.d.line([x-3,y-1,x,y+1],fill=5);c.d.line([x,y+1,x+3,y-1],fill=5)
    return c.im,[(72,48,96),(168,72,80),(232,128,64),(248,184,80),(136,96,40),(56,40,48),(255,232,144)]
def rotsen():
    c=Doek();c.verloop(0,80,[0,0,1,2])
    c.berg([(-10,86),(16,58),(34,72),(60,42),(84,70),(112,50),(136,72),(170,52)],3)
    c.berg([(-20,118),(24,68),(48,94),(92,50),(130,96),(150,80),(182,120)],4,3,5,6,13)
    c.berg([(-20,120),(10,104),(40,120),(66,98),(104,124),(136,102),(176,128)],3,None,5)
    for i in range(26):
        x,y=c.r.randrange(W),c.r.randrange(108,127)
        c.d.line([x,y,x+3,y],fill=5);c.d.line([x,y-1,x+1,y-1],fill=6 if i%4==0 else 4)
    return c.im,[(72,88,128),(112,128,152),(168,168,168),(120,112,128),(152,120,104),(80,64,80),(232,216,192)]
def vulkaan():
    c=Doek();c.verloop(0,96,[0,0,1,2])
    for x,y,r in((78,26,9),(68,18,11),(84,10,12),(58,8,10),(100,4,11),(44,2,10)):c.schijf(x,y,r,3)
    for x,y,r in((70,16,7),(86,8,8),(60,6,6)):c.schijf(x-2,y-2,r,1)
    for x in range(W):
        a=abs(x-78);y=38 if a<13 else 38+(a-13)**.93*1.15;c.d.line([x,int(y),x,H],fill=3 if x<74+(x%3) else 4)
    c.d.polygon([(65,38),(91,38),(86,43),(78,41),(70,44)],fill=5);c.d.line([68,38,88,38],fill=6)
    for sx,dx in((72,-.35),(80,.15),(87,.6)):
        x=sx
        for y in range(39,112):
            x+=dx+c.r.choice([-1,0,0,1]);w=1+(y-39)//30
            c.d.line([x-w,y,x+w,y],fill=5)
            if w>1:c.d.line([x-w+1,y,x+w-1,y],fill=6)
    c.berg([(-10,100),(14,92),(34,108),(50,116),(86,120),(116,108),(140,94),(172,104)],4)
    for x in range(W):
        y=119+2*math.sin(x/8);c.d.line([x,int(y),x,H],fill=5);c.d.line([x,int(y)+3,x,int(y)+4+(x//5)%2],fill=6)
    for i in range(26):
        x,y=c.r.randrange(W),c.r.randrange(6,100);c.p(x,y,6 if i%2 else 5)
        if i%4==0:c.p(x+1,y,5)
    return c.im,[(48,24,48),(104,32,56),(176,56,48),(80,48,64),(40,24,40),(240,96,40),(255,208,88)]
def sneeuw():
    c=Doek();c.verloop(0,84,[0,0,1,2])
    c.berg([(-10,90),(22,54),(44,74),(78,34),(108,72),(134,50),(172,92)],3,2,4,6,18)
    c.onder(lambda x:86+4*math.sin(x/19),2)
    for x,h in((6,30),(20,38),(38,26),(112,30),(130,40),(148,32)):c.den(x,98,h,4,None,6)
    c.onder(lambda x:98+4*math.sin(x/24+2),6)
    for x in range(W):
        if x%2:c.p(x,105+4*math.sin(x/24+2),5)
    c.onder(lambda x:112+3*math.sin(x/17),5);c.onder(lambda x:115+3*math.sin(x/17),6)
    c.ster(46,4,96,6,None)
    for i in range(12):
        x,y=c.r.randrange(W),c.r.randrange(4,92);c.d.rectangle([x,y,x+1,y+1],fill=6)
    return c.im,[(32,56,112),(64,104,160),(128,168,208),(88,120,176),(40,64,104),(184,208,232),(240,248,255)]
def grot():
    c=Doek();c.verloop(0,H,[1,1,1])
    for r,k in((44,2),(33,3),(22,6)):c.schijf(84,70,r,k)
    c.d.rectangle([30,96,140,H],fill=1)
    for x in range(W):
        n=9*math.sin(x/13)+5*math.sin(x/5.3);c.d.line([x,0,x,int(26+n+abs(x-84)*.38)],fill=4);c.d.line([x,H,x,int(98-n*.6-abs(x-84)*.22)],fill=4)
    def punt(x,y,h,b,k,l,op):
        for i in range(h):
            w=int(b*(1-i/h)**1.4);yy=y-i if op else y+i
            c.d.line([x-w,yy,x+w,yy],fill=k)
            if w>1:c.d.line([x-w,yy,x-w+w//2,yy],fill=l)
    for x,h,b in((12,54,8),(32,38,6),(52,26,5),(70,34,5),(104,30,5),(124,46,7),(146,58,9)):punt(x,14,h,b,0,1,0)
    c.d.rectangle([0,0,W,15],fill=0)
    for x,h,b in((8,44,9),(28,26,7),(118,22,6),(140,40,9),(156,30,7)):punt(x,H-6,h,b,0,1,1)
    c.onder(lambda x:120+2*math.sin(x/7),0)
    for x,y,h in((50,120,15),(57,122,22),(64,121,12),(98,122,16),(104,121,10)):
        c.d.polygon([(x-3,y),(x-3,y-h+4),(x,y-h),(x+3,y-h+4),(x+3,y)],fill=5);c.d.line([x-2,y-1,x-2,y-h+4],fill=6);c.d.line([x+3,y,x+3,y-h+4],fill=3)
    c.ster(14,20,90,5)
    return c.im,[(32,24,56),(56,40,88),(88,64,136),(136,96,184),(44,32,72),(104,208,216),(224,208,248)]
def palm(c,x,y,h,helling,k,b,l):
    for i in range(h):
        xx=x+helling*(i/h)**2;c.d.line([xx-1,y-i,xx+1,y-i],fill=k if i%5 else b)
    tx,ty=x+helling,y-h
    for a,n in((-2.9,20),(-2.3,18),(-1.6,13),(-.8,18),(-.2,20),(.35,15),(2.8,15)):
        px,py=tx,ty
        for i in range(n):
            qx=tx+math.cos(a)*i;qy=ty+math.sin(a)*i*.8+i*i*.045
            c.d.line([px,py,qx,qy],fill=l);c.d.line([qx,qy+1,qx,qy+2+(i%3)*(1 if i<n-4 else 0)],fill=b);px,py=qx,qy
def strand():
    c=Doek();c.verloop(0,58,[0,0,1,2]);c.schijf(112,34,10,6)
    for x,y,b in((30,20,16),(44,16,12),(84,12,14)):
        for q in(0,1,2):c.d.line([x-b+q*3,y-q*2,x+b-q*4,y-q*2],fill=6)
    c.d.rectangle([0,58,W,90],fill=3);c.d.line([0,58,W,58],fill=6)
    c.verloop(66,90,[3,3])
    for i in range(34):
        x,y=c.r.randrange(W),c.r.randrange(61,86);c.d.line([x,y,x+3+(y-58)//4,y],fill=2)
    f=lambda x:92+4*math.sin(x/15)+2*math.sin(x/6)
    c.onder(lambda x:f(x)-3,2);c.onder(f,6);c.onder(lambda x:f(x)+3,4);c.onder(lambda x:f(x)+6,5)
    for i in range(40):c.p(c.r.randrange(W),c.r.randrange(106,127),4)
    palm(c,18,116,62,16,4,0,3);palm(c,146,120,48,-14,4,0,3)
    for x,y in((70,114),(112,118)):
        c.d.line([x-3,y,x+3,y],fill=6);c.d.line([x,y-3,x,y+2],fill=6);c.p(x-2,y+2,6);c.p(x+2,y+2,6)
    return c.im,[(40,72,136),(72,144,192),(120,208,208),(40,152,168),(184,128,88),(232,192,128),(255,248,216)]
def zeebodem():
    c=Doek();c.verloop(0,H,[2,1,1,0,0])
    for x0,b in((34,12),(72,18),(118,11),(152,15)):
        for y in range(0,88):
            q=x0-y*.35;w=b*(1+y/140);k=2 if y<44 else 1
            t=(y%44)/44
            for x in range(int(q-w/2),int(q+w/2)):
                if 0<=x<W and c.px[x,y]>-1 and t*16<BAY[y%4][x%4]+4:c.px[x,y]=k
    c.berg([(-10,112),(18,86),(40,104),(74,96),(98,108),(130,82),(172,110)],3)
    c.onder(lambda x:110+3*math.sin(x/13),4);
    for i in range(50):c.p(c.r.randrange(W),c.r.randrange(114,127),3)
    for x,h in((12,46),(18,34),(94,30),(100,42),(152,50)):
        for i in range(h):
            q=x+3*math.sin(i/6+x);c.d.line([q-1,114-i,q+1,114-i],fill=3 if i%6>2 else 4)
    def koraal(x,y,h,a,k):
        if h<3:return
        qx,qy=x+math.cos(a)*h,y-math.sin(a)*h
        c.d.line([x,y,qx,qy],fill=k,width=2 if h>6 else 1)
        koraal(qx,qy,h*.68,a+.5,k);koraal(qx,qy,h*.68,a-.45,k)
    koraal(44,118,13,1.6,5);koraal(124,118,12,1.5,5);koraal(70,120,8,1.7,5)
    for i in range(20):
        x=(26,82,136)[i%3]+c.r.randrange(-8,9);y=8+i*5;r=i%3
        if r:c.d.ellipse([x-r,y-r,x+r,y+r],outline=6)
        else:c.p(x,y,6)
    for x,y in((60,52),(70,46),(74,56),(118,38)):
        c.d.ellipse([x-4,y-2,x+3,y+1],fill=5);c.d.polygon([(x+3,y),(x+6,y-2),(x+6,y+2)],fill=5);c.p(x-2,y-1,6)
    return c.im,[(16,40,96),(32,80,152),(64,136,200),(24,64,104),(40,48,80),(232,112,120),(184,232,248)]
def rivier():
    c=Doek();c.verloop(0,60,[0,1])
    for x in range(-4,170,9):
        r=c.r.randrange(9,15);c.schijf(x,48+c.r.randrange(-6,5),r,2)
    for x in range(0,170,8):
        y=54+c.r.randrange(-3,5);c.schijf(x,y,7,3)
        for i in range(4):c.p(x+c.r.randrange(-5,5),y+c.r.randrange(-6,2),2)
    c.d.rectangle([0,60,W,H],fill=4)
    # waterval achterin
    c.d.rectangle([66,30,94,64],fill=5)
    for x in range(66,95):
        for y in range(30,64):
            if (x*5+(y//5)*(x%3))%7<2:c.px[x,y]=6
            elif x%5==0:c.px[x,y]=4
    c.d.rectangle([62,28,66,64],fill=3);c.d.rectangle([95,28,98,64],fill=3)
    for x in range(62,100,4):c.schijf(x,65,3,6)
    for y in range(70,H,1):
        for q in range(2 if y%5==0 else 0):
            x=c.r.randrange(W);b=4+(y-60)//5;c.d.line([x,y,x+b,y],fill=5 if y%2 else 6)
    for x in range(W):
        y=66+abs(x-80)*.18;c.d.line([x,int(y)-6,x,int(y)],fill=3 if abs(x-80)>24 else c.im.getpixel((x,int(y))))
    for x,y in((40,104),(56,112),(116,100),(104,118)):
        c.d.ellipse([x-8,y-2,x+8,y+3],fill=2);c.d.line([x-6,y-1,x+3,y-1],fill=3);c.d.polygon([(x,y),(x+9,y-2),(x+9,y+2)],fill=4)
    c.schijf(40,100,2,6)
    for x0,x1 in((-2,30),(132,164)):
        for x in range(x0,x1,3):
            h=c.r.randrange(16,38);dx=c.r.randrange(-5,6);c.d.line([x,H,x+dx,H-h],fill=2 if x%2 else 3);c.d.line([x+1,H,x+dx,H-h],fill=0)
    return c.im,[(24,80,88),(120,200,176),(32,112,80),(72,160,88),(40,128,168),(88,184,208),(224,248,240)]
def lucht():
    c=Doek();c.verloop(0,112,[0,1,2,3])
    lucht0=c.im.copy()
    def wolk(x,y,b,k,s):
        for i in range(b*2//7):
            q=x-b+i*7;h=int(b*.42*math.sin(math.pi*(i+.7)/(b*2/7+1)))+3+(i*5)%4;c.schijf(q,y-h//3,h,s)
        for i in range(b*2//7):
            q=x-b+i*7;h=int(b*.42*math.sin(math.pi*(i+.7)/(b*2/7+1)))+3+(i*5)%4;c.schijf(q-1,y-h//3-2,max(1,h-2),k)
        v=(max(0,x-b-14),y+2,min(W,x+b+14),min(H,y+b));c.im.paste(lucht0.crop(v),v)
    wolk(118,40,22,5,4);wolk(36,62,28,5,4)
    for x in range(-6,172,13):c.schijf(x,108+(x*7)%9,15,4)
    for x in range(-2,172,17):c.schijf(x,114+(x*5)%8,14,5)
    for x in range(4,172,15):c.schijf(x,126+(x*3)%7,13,6)
    for x,y in((70,24),(80,19),(92,27)):
        c.d.line([x-4,y-2,x,y],fill=6);c.d.line([x,y,x+4,y-2],fill=6)
    return c.im,[(40,72,168),(64,112,208),(104,160,232),(152,200,240),(168,192,232),(216,232,248),(255,255,255)]
def stippen():
    c=Doek(0)
    for j in range(-1,8):
        for i in range(-1,8):
            x,y=i*24+(12 if j%2 else 0),j*18+6;g=(i*2+j)%3
            c.schijf(x,y,(4,6,8)[g],1+g);
            if g:c.d.arc([x-3-g,y-3-g,x+2,y+2],180,270,fill=6)
    for i in range(20):c.p(c.r.randrange(W),c.r.randrange(H),5)
    return c.im,[(112,40,88),(152,64,120),(200,88,144),(240,128,168),(176,72,128),(248,184,208),(255,232,240)]
def center():
    c=Doek(0)
    for x in range(0,W,16):c.d.rectangle([x,0,x+7,H],fill=1)
    x,y,r=80,68,45
    c.schijf(x,y,r+3,2);c.schijf(x,y,r,3)
    c.d.pieslice([x-r,y-r,x+r,y+r],0,180,fill=5);c.d.rectangle([x-r-3,y-4,x+r+3,y+4],fill=2)
    c.d.arc([x-r+5,y-r+5,x+r-5,y+r-5],195,250,fill=6,width=3)
    c.schijf(x,y,14,2);c.schijf(x,y,10,6);c.schijf(x,y,6,5)
    for a,b in((16,18),(142,18),(16,112),(142,112)):
        c.d.rectangle([a-6,b-2,a+6,b+2],fill=6);c.d.rectangle([a-2,b-6,a+2,b+6],fill=6)
    return c.im,[(120,40,56),(152,48,64),(56,24,48),(224,72,72),(184,56,64),(208,200,216),(255,248,248)]
def machine():
    c=Doek(1)
    for y in range(0,H,4):c.d.line([0,y,W,y],fill=0)
    def plaat(x,y,w,h):
        c.d.rectangle([x,y,x+w,y+h],fill=2);c.d.line([x,y,x+w,y],fill=3);c.d.line([x,y,x,y+h],fill=3);c.d.line([x,y+h,x+w,y+h],fill=0);c.d.line([x+w,y,x+w,y+h],fill=0)
        for a,b in((3,3),(w-4,3),(3,h-4),(w-4,h-4)):c.d.rectangle([x+a,y+b,x+a+1,y+b+1],fill=0)
    plaat(4,4,72,50);plaat(84,4,72,34);plaat(4,62,44,62);plaat(56,62,100,62)
    c.d.rectangle([12,12,68,46],fill=0);
    for x in range(13,68):
        y=29+9*math.sin(x/5)*math.sin(x/17);c.d.line([x,y,x,y+1],fill=5)
    for x in range(16,68,8):c.d.line([x,13,x,45],fill=1) if 0 else None
    for i in range(6):c.d.rectangle([92+i*10,14,97+i*10,28],fill=(5,6,0,4,5,0)[i])
    def tand(x,y,r,k):
        for a in range(8):
            q=a*math.pi/4;c.schijf(int(x+math.cos(q)*r),int(y+math.sin(q)*r),2,k)
        c.schijf(x,y,r,k);c.schijf(x,y,r-4,2);c.schijf(x,y,r//3,k)
    tand(26,84,15,3);tand(36,109,10,4)
    for i,y in enumerate((72,80,88,96)):
        c.d.line([64,y,100+i*8,y],fill=3);c.d.line([100+i*8,y,112+i*8,y+12],fill=3);c.d.line([112+i*8,y+12,148,y+12],fill=3);c.schijf(64,y,1,5);c.schijf(148,y+12,1,6)
    for i in range(7):c.d.line([64+i*4,106,64+i*4,118],fill=0)
    return c.im,[(24,32,48),(44,54,74),(72,86,110),(120,136,160),(200,88,72),(88,216,184),(248,208,104)]
def effen():
    c=Doek(0)
    for y in range(H):
        for x in range(W):
            if (x+y)%48<24:c.px[x,y]=1
    return c.im,[(38,45,70),(47,55,84)]+[(72,80,112)]*5
# naam, enum, kleur van de titelbalk
LIJST=[('Forest','FOREST',(56,144,88),bos),('City','CITY',(96,88,160),stad),('Desert','DESERT',(208,136,72),woestijn),('Savanna','SAVANNA',(216,120,56),savanne),
 ('Crag','CRAG',(144,112,104),rotsen),('Volcano','VOLCANO',(208,72,48),vulkaan),('Snow','SNOW',(88,144,200),sneeuw),('Cave','CAVE',(120,88,168),grot),
 ('Beach','BEACH',(40,152,168),strand),('Seafloor','SEAFLOOR',(40,96,176),zeebodem),('River','RIVER',(40,136,120),rivier),('Sky','SKY',(80,136,216),lucht),
 ('PolkaDot','POLKADOT',(216,96,152),stippen),('Pokecenter','POKECENTER',(200,56,72),center),('Machine','MACHINE',(96,112,136),machine),('Plain','PLAIN',(64,72,104),effen)]
CEL=(24,27,43)
def vakjes(im,p):
    """scene -> kleuren 1-7, in de vakjes 8-14 (iets donkerder, geen rand: die snijdt de tekening in stukken); geeft plaatje en palet"""
    uit=im.point(lambda k:k+1);px=uit.load()
    for j in range(5):
        for i in range(6):
            x0,y0=9+24*i,1+24*j
            for y in range(22):
                for x in range(22):
                    a,b=min(x,21-x),min(y,21-y)
                    if a+b<2:continue
                    px[x0+x,y0+y]+=7
    # donkerder met behoud van kleur, een tikje naar het nachtblauw van de menu's
    don=[tuple(int(v*.66+CEL[i]*.1) for i,v in enumerate(c)) for c in p]
    return uit,[(0,0,0)]+list(p)+don
if __name__=='__main__':
    v=Image.new('RGB',(4*326,4*262))
    for i,(n,_,_,f) in enumerate(LIJST):
        im,p=vakjes(*f()) if len(sys.argv)>2 else f();im.putpalette([a for c in p for a in c]);v.paste(im.convert('RGB').resize((320,256),0),(i%4*326,i//4*262))
    v.save(sys.argv[1])
