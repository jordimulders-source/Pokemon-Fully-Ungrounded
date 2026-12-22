"""De zestien wallpapers van de pc-boxen: scenes van 160x128 in 7 kleuren, licht en met ronde vormen (ronde 2).
Los draaien geeft een overzicht: python3 tools/grounded/pc_wallpapers.py uit.png [vakjes]
pc_scherm.py maakt er tegels van (max 255 per wallpaper; de vakjes zijn een lichtere versie van dezelfde scene).
Ronde 1 (avond, hoekig; Jordi: "beetje te hoekig, te duister"): docs/concept/interface/menus_r1/pc_wallpapers_r1.py"""
import math,random,sys
from PIL import Image,ImageDraw
W,H=160,128
BAY=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
sin,cos,pi=math.sin,math.cos,math.pi
class Doek:
    def __init__(s,k=0):
        s.im=Image.new('P',(W,H),k);s.d=ImageDraw.Draw(s.im);s.px=s.im.load();s.r=random.Random(7)
    def p(s,x,y,k):
        x,y=int(x),int(y)
        if 0<=x<W and 0<=y<H:s.px[x,y]=k
    def verloop(s,y0,y1,kl):
        n=len(kl);b=(y1-y0)/n
        for y in range(y0,y1):
            t=(y-y0)/b;i=min(int(t),n-1);f=t-i
            for x in range(W):
                k=i+1 if i<n-1 and f>.5 and (f-.5)/.5*16>BAY[y%4][x%4] else i
                s.px[x,y]=kl[k]
    def onder(s,f,k):
        for x in range(W):s.d.line([x,round(f(x)),x,H],fill=k)
    def rond(s,x,y,rx,ry,k):
        """gevulde ellips zonder losse punten"""
        for yy in range(-int(ry),int(ry)+1):
            b=int(rx*math.sqrt(max(0,1-(yy/(ry+.5))**2))+.3);s.d.line([x-b,y+yy,x+b,y+yy],fill=k)
    def schijf(s,x,y,r,k):s.rond(x,y,r,r,k)
    def wolk(s,x,y,b,k,schaduw=None):
        """bolle wolk met zachte onderkant; b = halve breedte"""
        delen=((-.62,0,.34),(-.2,-.24,.46),(.28,-.12,.4),(.68,.03,.3))
        for dx,dy,r in delen:s.rond(int(x+dx*b),int(y+dy*b),b*r,b*r*.85,schaduw if schaduw is not None else k)
        s.rond(x,int(y+b*.12),b,b*.2,schaduw if schaduw is not None else k)
        if schaduw is not None:
            for dx,dy,r in delen:s.rond(int(x+dx*b)-1,int(y+dy*b)-2,b*r-1,b*r*.8-1,k)
            s.rond(x-1,int(y+b*.06),b-3,b*.13,k)
    def boom(s,x,y,h,b,stam,donker,vol,licht):
        """loofboom: stam en een kruin van bollen, licht van linksboven; y = voet"""
        s.d.rectangle([x-1,y-h//2,x+1,y],fill=stam);t=y-h+b
        for dx,dy,r in((-.5,.25,.62),(.5,.25,.62),(0,-.2,.8)):s.schijf(int(x+dx*b),int(t+dy*b),int(b*r),donker)
        for dx,dy,r in((-.5,.18,.5),(.36,.14,.46),(-.05,-.28,.66)):s.schijf(int(x+dx*b)-1,int(t+dy*b)-1,int(b*r),vol)
        s.rond(int(x-b*.3),int(t-b*.5),b*.34,b*.24,licht);s.rond(int(x-b*.7),int(t+b*.02),b*.2,b*.13,licht)
    def bloem(s,x,y,k,hart):
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):s.p(x+a,y+b,k)
        s.p(x,y,hart)
    def pol(s,x,y,k):
        for a,b in((-2,-1),(-2,-2),(-1,0),(0,-1),(0,-2),(0,-3),(1,0),(2,-1),(2,-2)):s.p(x+a,y+b,k)
def bos():
    c=Doek();c.verloop(0,60,[0,1]);c.wolk(34,20,20,6);c.wolk(120,12,16,6)
    for x in range(0,170,15):c.schijf(x,60+(x*7)%6,13,2)
    c.onder(lambda x:66+3*sin(x/21),2);c.onder(lambda x:84+5*sin(x/26+1),3)
    for x,y,h,b in((24,96,46,16),(136,94,48,17),(80,90,36,12),(52,88,26,9),(108,89,28,10)):c.boom(x,y,h,b,5,4,2,3)
    for x in(8,36,96,152):c.rond(x,100,9,6,4);c.rond(x-1,98,7,4,2)
    c.onder(lambda x:104+3*sin(x/18),3)
    for i in range(20):c.pol(c.r.randrange(W),c.r.randrange(110,126),2)
    for i in range(12):c.bloem(c.r.randrange(W),c.r.randrange(110,125),6,5)
    return c.im,[(152,216,240),(200,240,232),(112,192,112),(160,224,120),(72,152,96),(160,120,80),(255,255,240)]
def stad():
    c=Doek();c.verloop(0,90,[0,1,2]);c.wolk(28,18,18,6);c.wolk(116,26,22,6);c.wolk(72,10,12,6)
    def huis(x,t,b,k,r,ramen=None,stap=8):
        c.d.rounded_rectangle([x,t,x+b,H+9],radius=r,fill=k)
        if ramen is not None:
            for yy in range(t+7,H-14,stap):
                for xx in range(x+4,x+b-4,7):c.d.rounded_rectangle([xx,yy,xx+3,yy+4],radius=1,fill=ramen)
    for x,t,b in((-4,58,18),(18,46,16),(38,64,20),(62,50,14),(80,60,20),(104,44,16),(124,62,18),(146,52,18)):huis(x,t,b,3,7)
    for x,t,b,k in((4,72,22,4),(30,60,20,5),(56,76,24,4),(86,58,20,5),(110,74,22,4),(136,66,22,5)):huis(x,t,b,k,6,6)
    for x in range(-2,170,13):c.schijf(x,121,9,3)
    c.d.rectangle([0,121,W,H],fill=3)
    return c.im,[(136,200,240),(176,224,248),(224,240,240),(168,200,216),(240,176,152),(120,168,208),(255,250,232)]
def woestijn():
    c=Doek();c.verloop(0,70,[0,1,2]);c.schijf(42,28,14,2);c.schijf(42,28,11,6)
    c.wolk(118,20,16,6)
    c.onder(lambda x:60+7*sin(x/24+2),3)
    def duin(f,k,l):
        c.onder(f,k)
        for x in range(W):
            for q in range(3):
                if q<2 or x%2:c.p(x,f(x)+q,l)
    duin(lambda x:74+9*sin(x/27),4,3);duin(lambda x:94+7*sin(x/22+2.4),3,2);duin(lambda x:112+5*sin(x/30+.5),4,3)
    for y0,f in((100,2.4),(104,2.4),(118,.5),(122,.5)):
        for x in range(12,150):
            if (x//26)%2==0:c.p(x,y0+6*sin(x/24+f),4 if y0<110 else 3)
    def cactus(x,y,h):
        c.d.rounded_rectangle([x-3,y-h,x+3,y],radius=3,fill=5)
        for s,a,b in((-1,.55,.8),(1,.4,.7)):
            c.d.rounded_rectangle([min(x,x+s*9),int(y-h*a)-2,max(x,x+s*9),int(y-h*a)+1],radius=1,fill=5)
            c.d.rounded_rectangle([x+s*9-2,int(y-h*b)-1,x+s*9+2,int(y-h*a)+1],radius=2,fill=5)
        c.d.line([x-1,y-h+3,x-1,y-3],fill=0);c.p(x,y-h-1,6);c.p(x+1,y-h-1,6)
    cactus(124,92,30);cactus(26,108,22)
    return c.im,[(144,216,232),(200,232,224),(255,232,176),(248,208,136),(232,176,112),(88,168,120),(255,250,224)]
def savanne():
    c=Doek();c.verloop(0,76,[0,1,2]);c.schijf(112,42,17,6);c.wolk(40,20,18,6)
    c.onder(lambda x:70+4*sin(x/20),3)
    c.onder(lambda x:82+4*sin(x/27+2),2)
    def acacia(x,y,h,b):
        for i in range(h-6):
            q=x+int(3*sin(i/h*2));c.d.line([q-1,y-i,q+1,y-i],fill=5)
        for s in(-1,1):c.d.line([x+2,y-h//2,x+s*b//2,y-h+6],fill=5,width=2)
        for dx,dy,r in((-.5,2,.55),(.5,1,.55),(0,-3,.65)):c.rond(int(x+dx*b),y-h+dy,b*r,6,4)
        for dx,dy,r in((-.5,0,.45),(.45,-1,.42),(-.05,-5,.5)):c.rond(int(x+dx*b)-1,y-h+dy,b*r,3,3)
    acacia(20,86,24,14);acacia(140,88,20,12)
    c.onder(lambda x:94+3*sin(x/19),3);acacia(72,104,54,28)
    c.onder(lambda x:110+3*sin(x/23+1),2)
    for i in range(30):c.pol(c.r.randrange(W),c.r.randrange(98,126),4 if i%3 else 3)
    return c.im,[(168,216,232),(240,232,192),(248,216,120),(200,208,104),(136,176,88),(152,112,80),(255,250,216)]
def rotsen():
    c=Doek(1);c.verloop(0,70,[0,1]);c.wolk(30,16,18,6);c.wolk(112,24,20,6)
    def rots(x,y,b,h,k,l,d):
        for yy in range(h):
            w=b*math.sqrt(1-((h-yy)/h)**2.6) if yy else b*.2
            c.d.line([x-w,y-h+yy,x+w,y-h+yy],fill=k)
            q=x+w*.45+3*sin(yy/5)
            if q<x+w:c.d.line([int(q),y-h+yy,int(x+w),y-h+yy],fill=d)
            if yy>3:c.d.line([x-w+2,y-h+yy,x-w+2+w*.3+2*sin(yy/4),y-h+yy],fill=l)
    for x,b,h in((14,28,38),(70,34,48),(134,34,42)):rots(x,86,b,h,2,6,2)
    c.d.rectangle([0,86,W,H],fill=2)
    for x,b,h in((38,26,54),(104,30,60),(156,20,38)):rots(x,106,b,h,3,2,4)
    c.d.rectangle([0,106,W,H],fill=5)
    for x,b,h in((6,20,22),(72,17,20),(134,24,24)):rots(x,114,b,h,3,2,4)
    c.onder(lambda x:112+3*sin(x/17),5)
    for i in range(18):c.pol(c.r.randrange(W),c.r.randrange(117,127),3)
    for x,y in((26,120),(60,122),(112,121),(150,123)):c.rond(x,y,5,3,4);c.rond(x-1,y-1,3,1,2)
    return c.im,[(152,208,240),(200,224,240),(224,208,192),(200,168,144),(160,128,120),(168,208,128),(255,250,240)]
def vulkaan():
    c=Doek(1);c.verloop(0,90,[0,1])
    c.wolk(98,14,24,6,1);c.wolk(66,20,16,6,1)
    for x in range(W):
        a=abs(x-80);y=36+(78*(1-math.exp(-max(0,a-12)/38)) if a>12 else 0);c.d.line([x,round(y),x,H],fill=2)
        if x>88:c.d.line([x,round(y+max(0,8-(x-88)*.4)),x,H],fill=3)
    c.rond(80,37,13,4,5);c.rond(80,36,10,2,4)
    for sx,l,d in((74,46,-.25),(82,62,.05),(88,34,.35)):
        for i in range(l):
            w=2+i//22;x=sx+d*i+2*sin(i/8);c.d.line([x-w,38+i,x+w,38+i],fill=5)
            if i<l-3:c.d.line([x-w+2,38+i,x+w-2,38+i],fill=4)
        c.rond(int(sx+d*l+2*sin(l/8)),38+l,3+l//22,3,5)
    c.onder(lambda x:102+4*sin(x/22),3);c.onder(lambda x:110+3*sin(x/15+1),5);c.onder(lambda x:113+3*sin(x/15+1),4)
    for x,y,r in((22,120,5),(64,122,4),(108,119,6),(146,123,4)):c.rond(x,y,r+2,r//2+2,5);c.rond(x,y,r,r//2,6)
    for i in range(16):
        x,y=c.r.randrange(24,136),c.r.randrange(4,60);c.d.rectangle([x,y,x+1,y+1],fill=5 if i%2 else 4)
    return c.im,[(255,216,184),(255,236,208),(200,144,136),(168,112,120),(255,208,96),(248,136,88),(255,250,232)]
def sneeuw():
    c=Doek();c.verloop(0,76,[0,1,2])
    c.onder(lambda x:58+12*sin(x/22+.6),6);c.onder(lambda x:63+12*sin(x/22+.6)+2*sin(x/3),3)
    c.onder(lambda x:82+7*sin(x/25+3),6)
    def den(x,y,h):
        c.d.rectangle([x-1,y-4,x+1,y],fill=5)
        for i in range(3):
            b=int(h*(.2+.1*i));yy=y-h+int(h*(.24+.27*i));c.rond(x,yy,b,h*.15,5);c.rond(x,yy-1,b-1,h*.12,4);c.rond(x-1,yy-3,b*.75,h*.08,6)
    for x,y,h in((18,94,44),(40,90,30),(120,88,32),(142,94,46)):den(x,y,h)
    c.onder(lambda x:98+4*sin(x/20),3);c.onder(lambda x:100+4*sin(x/20),6)
    # sneeuwpop
    c.schijf(81,107,12,0);c.schijf(81,107,11,3);c.schijf(80,106,9,6);c.schijf(81,91,9,0);c.schijf(81,91,8,3);c.schijf(80,90,6,6)
    for x,y in((78,89),(84,89)):c.d.rectangle([x,y,x,y+1],fill=5)
    c.d.line([80,93,83,93],fill=5);c.d.rounded_rectangle([75,97,87,99],radius=1,fill=4);c.d.rounded_rectangle([84,99,87,105],radius=1,fill=4)
    c.onder(lambda x:118+3*sin(x/24+2),2);c.onder(lambda x:120+3*sin(x/24+2),6)
    for i in range(34):
        x,y=c.r.randrange(W),c.r.randrange(2,96);c.d.rectangle([x,y,x+(i%2),y+(i%2)],fill=6)
    return c.im,[(144,200,240),(176,216,248),(208,232,248),(184,216,240),(112,184,192),(80,136,168),(255,255,255)]
def grot():
    c=Doek(1)
    for rx,ry,k in((68,58,2),(54,46,3),(30,26,6)):c.rond(80,66,rx,ry,k)
    for x in range(W):
        c.d.line([x,0,x,14+4*sin(x/12)],fill=0);c.d.line([x,112+3*sin(x/14),x,H],fill=0)
    def druip(x,h,b,op):
        for i in range(h):
            w=b*(1-(i/h))**.6*.9+(b*.5 if i<4 else 0);y=(114-i) if op else 12+i
            c.d.line([x-w,y,x+w,y],fill=0)
            if w>2:c.d.line([x-w+1,y,x-w+1+w*.5,y],fill=1)
    for x,h,b in((8,46,8),(28,30,7),(48,20,5),(112,22,6),(132,36,8),(152,50,8)):druip(x,h,b,0)
    for x,h,b in((14,30,9),(36,18,7),(126,20,7),(148,34,9)):druip(x,h,b,1)
    def kristal(x,y,h):
        c.d.rounded_rectangle([x-4,y-h,x+4,y],radius=4,fill=4);c.d.rounded_rectangle([x-3,y-h+1,x,y],radius=2,fill=5);c.d.line([x-2,y-h+4,x-2,y-3],fill=6)
    for x,y,h in((56,116,18),(66,118,28),(76,118,14),(96,118,22),(106,117,13)):kristal(x,y,h)
    c.onder(lambda x:117+2*sin(x/11),0)
    for x,y in((24,122),(84,123),(134,121)):c.rond(x,y,7,3,1)
    for i in range(16):c.p(40+c.r.randrange(80),30+c.r.randrange(60),5)
    return c.im,[(144,128,184),(176,160,216),(208,192,240),(232,216,248),(120,208,216),(184,240,240),(255,248,255)]
def palm(c,x,y,h,helling,k,b,l):
    for i in range(h):
        xx=x+helling*sin(i/h*pi/2)*(i/h);c.d.line([xx-1,y-i,xx+2,y-i],fill=k if i%6 else b)
    tx,ty=int(x+helling),y-h
    for a,n in((-2.75,20),(-2.1,17),(-1.05,17),(-.4,20),(.3,16),(2.85,16)):
        for i in range(n):
            q=i/n;px=tx+cos(a)*i;py=ty+sin(a)*i*.7+q*q*13;d=2.4*sin(pi*min(1,q+.2))
            c.d.line([px,py,px,py+1+d],fill=b);c.d.line([px,py,px,py+d*.4],fill=l)
    c.schijf(tx-1,ty+3,2,k);c.schijf(tx+3,ty+3,2,k)
def strand():
    c=Doek();c.verloop(0,54,[0,1]);c.wolk(42,20,20,6);c.wolk(98,12,14,6);c.schijf(128,20,9,6)
    c.d.rectangle([0,54,W,H],fill=2)
    for i in range(18):
        x,y=c.r.randrange(W),c.r.randrange(58,80);c.d.line([x,y,x+5,y],fill=1);c.d.line([x+2,y-1,x+3,y-1],fill=1)
    f=lambda x:86+4*sin(x/17)
    c.onder(lambda x:f(x)-5,1);c.onder(f,6);c.onder(lambda x:f(x)+3,5)
    for i in range(34):c.p(c.r.randrange(W),c.r.randrange(98,127),6)
    palm(c,20,112,58,18,3,4,4);palm(c,146,118,44,-14,3,4,4)
    c.rond(20,113,12,3,5);c.rond(146,119,11,3,5)
    # parasol en strandbal
    for i in range(12):
        b=16*math.sqrt(1-(1-i/12)**2);c.d.line([86-b,92+i,86+b,92+i],fill=3);c.d.line([86-b*.33,92+i,86+b*.33,92+i],fill=6)
    c.d.line([86,104,86,120],fill=4);c.schijf(110,117,5,6);c.rond(110,117,2,5,3)
    return c.im,[(144,216,248),(192,240,248),(104,208,224),(232,152,112),(80,168,128),(255,232,176),(255,255,248)]
def zeebodem():
    c=Doek();c.verloop(0,H,[3,2,1,0])
    c.onder(lambda x:96+7*sin(x/22),0);c.onder(lambda x:108+4*sin(x/18+2),5)
    for x,h in((12,42),(20,32),(98,30),(106,42),(152,48)):
        for i in range(h):
            q=x+4*sin(i/8+x);w=1+(1 if i%8<5 else 0);c.d.line([q-w,113-i,q+w,113-i],fill=4)
    def koraal(x,y,s):
        for a,h in((-7,13),(0,20),(7,15)):
            h=int(h*s);c.d.rounded_rectangle([x+a-2,y-h,x+a+2,y],radius=2,fill=6)
        c.rond(x,y-3,9,3,6)
    koraal(46,115,1);koraal(130,117,.8)
    for x,y,s in((56,46,1),(76,58,-1),(112,34,1),(34,72,-1)):
        c.rond(x,y,7,4,6);c.d.polygon([(x-s*6,y),(x-s*11,y-4),(x-s*11,y+4)],fill=6);c.p(x+s*4,y-1,0);c.d.line([x-1,y-3,x-1,y+3],fill=5)
    for x,y,r in((86,96,3),(89,84,2),(85,74,3),(90,64,1),(22,60,3),(25,48,2),(21,38,3),(142,66,3),(146,54,2),(141,44,3),(100,16,2),(66,22,2)):
        c.d.ellipse([x-r,y-r,x+r,y+r],outline=3 if y>40 else 5);c.p(x-r//2,y-r//2,5)
    for x,y in((78,118),(18,121)):
        c.rond(x,y,5,2,6);c.rond(x,y,2,5,6)
    for i in range(24):c.p(c.r.randrange(W),c.r.randrange(114,127),0)
    return c.im,[(80,160,208),(112,192,224),(152,216,232),(200,240,240),(72,168,152),(255,240,200),(248,152,136)]
def rivier():
    c=Doek();c.verloop(0,50,[0,1]);c.wolk(28,14,16,6);c.wolk(120,18,20,6)
    for x in range(-4,170,14):c.schijf(x,48+(x*5)%7,12,4)
    c.onder(lambda x:54+3*sin(x/16),2)
    # rivier in bochten naar voren
    mid=lambda y:80+26*sin((y-54)/17)*(y-50)/70;br=lambda y:4+(y-54)*.52
    for y in range(56,H):
        m,b=mid(y),br(y);c.d.line([m-b-2,y,m+b+2,y],fill=3);c.d.line([m-b,y,m+b,y],fill=5)
        if y%6 in(0,1):
            for q in(-.5,.2):
                x=m+b*q+6*sin(y);c.d.line([x,y,x+2+(y-54)//9,y],fill=1 if y%6 else 6)
    for x,y,h,b in((20,82,32,11),(48,72,22,8),(138,80,34,12),(112,68,20,7),(154,104,34,12)):c.boom(x,y,h,b,4,4,2,3)
    for x,y in((78,110),(60,120),(92,98)):c.rond(x,y,6,2,4);c.rond(x-1,y-1,4,1,3)
    c.bloem(60,118,6,3)
    for i in range(26):
        x,y=c.r.randrange(W),c.r.randrange(66,126)
        if c.px[x,y]==2:c.pol(x,y,3) if i%2 else c.bloem(x,y,6,3)
    return c.im,[(152,216,248),(200,240,248),(136,208,120),(184,232,136),(80,160,104),(104,192,232),(255,255,248)]
def lucht():
    c=Doek();c.verloop(0,H,[0,2,3])
    # regenboog
    for r,k in((58,5),(54,1),(50,4)):
        for a in range(0,721):
            q=pi+a/720*pi
            for w in range(4):c.p(84+(r-w)*cos(q),98+(r-w)*sin(q),k)
    c.wolk(30,32,24,6,3);c.wolk(130,24,20,6,3);c.wolk(84,60,16,6,3)
    c.wolk(24,96,30,6,3);c.wolk(142,98,30,6,3)
    for x in range(-4,172,18):c.schijf(x,122+(x*5)%6,14,3)
    for x in range(4,172,18):c.schijf(x,128+(x*3)%5,14,6)
    return c.im,[(128,196,248),(255,232,152),(176,224,252),(216,240,252),(168,224,184),(255,184,192),(255,255,255)]
def stippen():
    c=Doek(0)
    for j in range(-1,9):
        for i in range(-1,8):
            x,y=i*24+(12 if j%2 else 0),j*16;g=(i+j*2)%3
            c.schijf(x,y,(3,5,7)[g],(1,2,3)[(i+j)%3])
            if g:c.rond(x-g-1,y-g-1,g,g-1,6)
    return c.im,[(255,232,240),(248,184,208),(184,216,248),(255,224,160),(255,232,240),(255,232,240),(255,255,255)]
def center():
    c=Doek(0)
    for x in range(0,W,16):c.d.rectangle([x,0,x+7,H],fill=1)
    x,y,r=80,64,44
    c.schijf(x,y,r+3,6);c.schijf(x,y,r,2)
    for yy in range(1,r+1):
        b=int(r*math.sqrt(max(0,1-(yy/(r+.5))**2))+.3);c.d.line([x-b,y+yy,x+b,y+yy],fill=3)
    c.rond(x-16,y-26,11,6,4);c.d.rectangle([x-r-2,y-3,x+r+2,y+3],fill=6);c.schijf(x,y,14,6);c.schijf(x,y,10,5);c.schijf(x,y,7,3)
    for a,b in((17,18),(143,18),(17,110),(143,110)):
        c.schijf(a,b,10,6);c.d.rounded_rectangle([a-6,b-2,a+6,b+2],radius=1,fill=2);c.d.rounded_rectangle([a-2,b-6,a+2,b+6],radius=1,fill=2)
    return c.im,[(255,216,208),(255,228,220),(240,128,120),(248,240,240),(255,176,160),(208,200,208),(255,255,255)]
def machine():
    c=Doek(0)
    for y in range(4,H,8):
        for x in range(4,W,8):c.p(x,y,1)
    def plaat(x,y,w,h):
        c.d.rounded_rectangle([x,y+2,x+w,y+h+2],radius=8,fill=1);c.d.rounded_rectangle([x,y,x+w,y+h],radius=8,fill=6);c.d.rounded_rectangle([x+2,y+2,x+w-1,y+h],radius=7,fill=2)
    plaat(5,5,70,50);plaat(84,5,70,34);plaat(5,64,46,56);plaat(60,64,94,56)
    c.d.rounded_rectangle([13,13,67,47],radius=5,fill=3)
    for x in range(16,65):
        y=30+8*sin(x/5)*sin(x/17);c.d.line([x,y,x,y+1],fill=6)
    for i in range(5):c.schijf(96+i*12,21,4,(3,4,5,3,4)[i]);c.rond(95+i*12,19,1,1,6)
    def tand(x,y,r,k):
        for a in range(8):
            q=a*pi/4;c.schijf(int(x+cos(q)*r),int(y+sin(q)*r),3,k)
        c.schijf(x,y,r,k);c.schijf(x,y,r//2,2)
    tand(24,85,11,1);tand(38,106,7,4)
    for i,k in enumerate((3,4,5)):
        y=78+i*14
        c.d.rounded_rectangle([70,y-2,144,y+2],radius=2,fill=1);c.d.rounded_rectangle([70,y-2,70+(48,28,60)[i],y+2],radius=2,fill=k);c.schijf(70+(48,28,60)[i],y,5,6);c.schijf(70+(48,28,60)[i],y,3,k)
    return c.im,[(208,220,232),(168,188,208),(228,236,244),(104,200,184),(248,152,128),(255,208,112),(255,255,255)]
def effen():
    c=Doek(0)
    for y in range(H):
        for x in range(W):
            if (x+y)%48<24:c.px[x,y]=1
    return c.im,[(176,192,224),(192,208,236)]+[(255,255,255)]*5
# naam, enum, kleur van de titelbalk
LIJST=[('Forest','FOREST',(72,168,96),bos),('City','CITY',(96,152,208),stad),('Desert','DESERT',(224,152,80),woestijn),('Savanna','SAVANNA',(184,168,64),savanne),
 ('Crag','CRAG',(168,128,112),rotsen),('Volcano','VOLCANO',(232,112,80),vulkaan),('Snow','SNOW',(96,168,216),sneeuw),('Cave','CAVE',(144,120,200),grot),
 ('Beach','BEACH',(48,176,200),strand),('Seafloor','SEAFLOOR',(56,136,200),zeebodem),('River','RIVER',(56,168,152),rivier),('Sky','SKY',(88,160,232),lucht),
 ('PolkaDot','POLKADOT',(232,120,168),stippen),('Pokecenter','POKECENTER',(224,88,88),center),('Machine','MACHINE',(112,136,168),machine),('Plain','PLAIN',(112,128,176),effen)]
def vakjes(im,p):
    """scene -> kleuren 1-7, in de vakjes 8-14 (lichter, geen rand); geeft plaatje en palet"""
    uit=im.point(lambda k:k+1);px=uit.load();hoek=(5,3,2,1,1)
    for j in range(5):
        for i in range(6):
            x0,y0=9+24*i,1+24*j
            for y in range(22):
                b=min(y,21-y);a=hoek[b] if b<5 else 0
                for x in range(a,22-a):px[x0+x,y0+y]+=7
    return uit,[(0,0,0)]+list(p)+[tuple(int(v+(255-v)*.3) for v in c) for c in p]
if __name__=='__main__':
    v=Image.new('RGB',(4*326,4*262))
    for i,(n,_,_,f) in enumerate(LIJST):
        im,p=vakjes(*f()) if len(sys.argv)>2 else f();im.putpalette([a for c in p for a in c]);v.paste(im.convert('RGB').resize((320,256),0),(i%4*326,i//4*262))
    v.save(sys.argv[1])
