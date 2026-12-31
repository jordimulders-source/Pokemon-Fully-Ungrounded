#!/usr/bin/env python3
"""Proef van de cutscene "nachtrit": Hexpress en zijn sleep Wagogogon door de nacht, dan de tunnel in (Jordi, 31 dec: "Maak de nachtrit"). 240x160, 60 beelden per seconde, geen game-code.
Opgezet voor vier achtergrondlagen en sprites: lucht+bergen, veld+spoor (per beeldlijn een eigen snelheid), dode bomen+telegraafpalen, voorgrond/rots; de trein is sprites. Alles volgt uit de tijd t.
Kleuren van de schets spooktrein_2 (gevecht op de rijdende trein). Gebruik: python3 nachtrit.py [film]"""
import math,sys,os,random
import numpy as np
from PIL import Image,ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__))); W,H=240,160
rnd=random.Random(7)
def doek(P): return Image.new('RGBA',(P,H),(0,0,0,0))
class Rond:                                                                    # tekenen op een laag die rondloopt
    def __init__(s,P): s.P=P; s.im=doek(P); s.d=ImageDraw.Draw(s.im)
    def poly(s,p,c):
        for o in (-s.P,0,s.P): s.d.polygon([(x+o,y) for x,y in p],c)
    def lijn(s,p,c,w=1):
        for o in (-s.P,0,s.P): s.d.line([(x+o,y) for x,y in p],c,w)
    def vak(s,x0,y0,x1,y1,c):
        for o in (-s.P,0,s.P): s.d.rectangle((x0+o,y0,x1+o,y1),c)
    def stip(s,x,y,c): s.d.point((int(x)%s.P,int(y)),c)
    def klaar(s): return np.array(s.im)
def rgb(*c): return c+(255,)
# ---------------------------------------------------------------- lucht
def lucht():
    a=np.zeros((H,W,4),'uint8'); a[...,3]=255; B=[(0,(26,18,48)),(14,(34,24,60)),(30,(44,32,74)),(46,(56,42,88)),(60,(70,54,104)),(72,(88,70,120)),(82,(108,88,136))]
    for i,(y,c) in enumerate(B): a[y:,:,:3]=c
    r=random.Random(3)
    for i,(y,c) in enumerate(B[1:],1):                                          # bandranden breken op in lange, platte strepen
        x=0
        while x<W:
            l=r.randint(10,34)
            if r.random()<.5: a[y-1,x:x+l,:3]=c; 
            if r.random()<.25: a[y-2,x+4:x+l-3,:3]=c
            x+=l+r.randint(2,14)
    for _ in range(46):
        x,y=r.randrange(W),r.randrange(50); a[y,x,:3]=r.choice([(150,140,190),(200,196,226),(108,96,150)])
    return a
def maan():
    n=33; a=np.zeros((n,n,4),'uint8'); c=n//2
    for y in range(n):
        for x in range(n):
            q=math.hypot(x-c,y-c)
            if q<=12.4: a[y,x]=rgb(236,244,220) if q<11.2 or x+y<n else rgb(196,212,200)
            elif q<=16.2: a[y,x]=rgb(74,60,112)
    for kx,ky,rx,ry in ((-4,-4,3.2,2.2),(4,2,4,2.6),(-3,6,2.4,1.6),(6,-6,1.8,1.4)):
        for y in range(n):
            for x in range(n):
                e=((x-c-kx)/rx)**2+((y-c-ky)/ry)**2
                if e<=1: a[y,x]=rgb(190,206,190) if (y-c-ky)>-ry*.5 else rgb(164,182,176)
    return a
def wolken(P=512):
    L=Rond(P); r=random.Random(11)
    for x,y,b in ((30,22,62),(140,44,46),(236,14,80),(350,36,56),(440,54,40)):
        for k,(c,dy) in enumerate(((rgb(62,50,98),0),(rgb(86,72,126),-2))):
            n=max(3,b//11)
            for i in range(n):
                u=i/(n-1); h=(1-abs(u-.45)*1.7)*7+1; w=b*.17; cx=x+u*b
                for o in (-P,0,P): L.d.ellipse((cx-w+o,y-h+dy,cx+w+o,y+3+dy*1.6),c)
        L.vak(x-8,y+2,x+b+8,y+12,(0,0,0,0)); L.lijn([(x-2,y+2),(x+b*.7,y+2)],rgb(62,50,98)); L.lijn([(x+b*.3,y+3),(x+b+5,y+3)],rgb(62,50,98))
    return L.klaar()
# ---------------------------------------------------------------- bergen
def bergen(P,voet,toppen,kl,seed):
    L=Rond(P); r=random.Random(seed); licht,mid,don,rand=kl
    def ruw(p,q,n,s):
        out=[p]
        for i in range(1,n): u=i/n; out.append((p[0]+(q[0]-p[0])*u+r.uniform(-s,s),p[1]+(q[1]-p[1])*u+r.uniform(-s,s)*.8))
        return out+[q]
    for x,y,b in sorted(toppen,key=lambda q:q[1]):
        l=ruw((x-b,voet),(x,y),7,2.2); e=ruw((x,y),(x+b*.92,voet),7,2.2); kam=ruw((x,y),(x+b*.18,voet),7,3)
        L.poly(l+kam[1:],mid); L.poly(e+kam[::-1][:-1],don)
        for k in range(3):                                                       # uitlopers: lichte vlakken links, middentoon rechts
            u=r.uniform(.12,.62); px,py=x-b*u,y+(voet-y)*u; w=b*r.uniform(.12,.2); L.poly([(px,py),(px+w*.5,py+(voet-py)*.45),(px+w*.1,voet),(px-w*1.3,voet)],licht)
            u=r.uniform(.15,.6); px,py=x+b*.92*u,y+(voet-y)*u; w=b*r.uniform(.1,.18); L.poly([(px-1,py+1),(px+w,voet),(px-w*.9,voet)],mid)
        L.lijn(l,licht); L.lijn(e,rand)
    return L.klaar()
# ---------------------------------------------------------------- veld met sparren, loopt per hoogte sneller
def sparren(P=384,voet=93):
    L=Rond(P); r=random.Random(5); D,M,T=rgb(26,38,58),rgb(38,58,74),rgb(56,86,92); x=4
    while x<P-6:
        h=r.choice([9,12,15,18,21]); b=h*.3; n=max(3,h//4)
        L.vak(x,voet-2,x,voet+1,D)
        for i in range(n):
            yb=voet-1-i*(h/n)*.92; w=b*(1-i/n)+1; yt=yb-h/n*1.5
            L.poly([(x-w,yb),(x,yt),(x+w,yb)],D); L.lijn([(x-w,yb),(x-w*.3,yb-h/n*.75)],M)
        L.stip(x,voet-h-1,D); L.stip(x-1,voet-h+2,T)
        x+=r.choice([5,6,8,11,17,30])
    return L.klaar()
VELD=[(90,(74,108,112)),(95,(62,94,102)),(101,(50,78,92)),(108,(40,64,80)),(116,(32,50,68))]
def veld(P=512):
    a=np.zeros((H,P,4),'uint8')
    for y,c in VELD: a[y:126,:,:3]=c; a[y:126,:,3]=255
    r=random.Random(9)
    for i,(y,c) in enumerate(VELD[1:],1):
        x=0
        while x<P: l=r.randint(8,40); a[y-1,x:min(P,x+l),:3]=c if r.random()<.55 else a[y-1,0,:3]; x+=l+r.randint(4,20)
    for _ in range(150):                                                        # platte graspolletjes in twee tinten
        y=r.randint(93,122); x=r.randrange(P-8); j=[k for k,(q,_) in enumerate(VELD) if q<=y][-1]; c=VELD[max(0,j-1)][1] if r.random()<.6 else VELD[min(len(VELD)-1,j+1)][1]
        l=2+(y-90)//8; a[y,x:x+l,:3]=c
        if y>104: a[y-1,x+1,:3]=c; a[y-1,x+l-1,:3]=c
    return a
# ---------------------------------------------------------------- dode bomen, palen en draden
def dichtbij(P=512):
    L=Rond(P); r=random.Random(21); D,M,G=rgb(22,20,44),rgb(48,42,76),rgb(84,76,116)
    def tak(x,y,h,l,w,n):
        q=[(x,y)]; hh=h
        for i in range(4): hh+=r.uniform(-.28,.28); x+=math.cos(hh)*l/4; y-=math.sin(hh)*l/4; q.append((x,y))
        for (ax,ay),(bx,by),k in zip(q,q[1:],range(4)):
            d=max(1,round(w*(1-k*.13))); L.lijn([(ax,ay),(bx,by)],D,d)
            if d>=3: L.lijn([(ax-d/2+1,ay),(bx-d/2+1,by)],M); 
        if n:
            for s in (-1,1): tak(*q[-1],hh+s*r.uniform(.35,.75),l*r.uniform(.58,.78),w*.6,n-1)
            if n>1: tak(*q[2],h+r.choice([-1,1])*r.uniform(.8,1.2),l*.5,w*.45,n-2)
    for x,h in ((70,24),(188,17),(300,27),(452,20)):
        tak(x,120,math.pi/2+r.uniform(-.12,.12),h,h*.24,3); L.poly([(x-h*.3,121),(x-h*.1,114),(x+h*.1,114),(x+h*.34,121)],D)
    for x in (128,384):                                                         # telegraafpalen, een halve laag uit elkaar
        L.vak(x-1,26,x+2,121,D); L.vak(x-1,26,x-1,121,G); L.vak(x,26,x,121,M)
        for y,b in ((31,13),(39,10)):
            L.vak(x-b,y,x+b,y+1,D); L.lijn([(x-b,y),(x+b,y)],G)
            for q in (-b+1,-b//2,b//2,b-1): L.vak(x+q,y-3,x+q+1,y-1,rgb(120,150,160)); L.stip(x+q,y-3,rgb(196,220,214))
        L.lijn([(x+2,52),(x+10,41)],D); L.lijn([(x-2,52),(x-9,41)],D)
    for y,z in ((28,17),(36,14)):
        for x in (128,384):
            for i in range(256):
                u=i/255; yy=y+z*4*u*(1-u); L.stip(x+i,yy,rgb(40,34,66))
    return L.klaar()
# ---------------------------------------------------------------- spoor: stilstaand en op snelheid
RAIL=134
def spoor(snel,P=256):
    a=np.zeros((H,P,4),'uint8'); r=random.Random(4); a[124:,:,3]=255
    a[124:128,:,:3]=(30,34,54); a[128:140,:,:3]=(40,36,58); a[140:148,:,:3]=(30,28,48); a[148:,:,:3]=(20,20,38)
    if not snel:
        for x in range(0,P,16):
            a[127:138,x+2:x+10,:3]=(82,56,66); a[127,x+2:x+10,:3]=(116,82,86); a[136:138,x+2:x+10,:3]=(52,36,52)
        for _ in range(420):
            x,y=r.randrange(P-3),r.randrange(138,148); c=r.choice([(62,58,86),(48,44,70),(84,80,110)]); a[y,x:x+2,:3]=c; a[y+1,x+1:x+3,:3]=(22,20,38)
    else:
        for y in range(127,138):
            x=0
            while x<P: l=r.randint(20,70); a[y,x:min(P,x+l),:3]=r.choice([(82,56,66),(64,46,60),(52,40,58),(98,68,76)]); x+=l
        for y in range(138,150):
            x=0
            while x<P: l=r.randint(12,60); a[y,x:min(P,x+l),:3]=r.choice([(62,58,86),(48,44,70),(40,36,58),(30,28,48)] if y<147 else [(20,20,38),(28,28,48)]); x+=l
    for y,c in ((126,(120,130,160)),(127,(56,54,84)),(RAIL-1,(176,186,206)),(RAIL,(120,126,156)),(RAIL+1,(44,40,66))): a[y,:,:3]=c
    a[RAIL-1:RAIL+1,(0,128),:3]=(50,46,72)                                       # lassen
    return a
def voorgrond(P=512):
    L=Rond(P); r=random.Random(31); D,M=rgb(12,14,28),rgb(26,34,50)
    L.vak(0,155,P,H,D)
    for i in range(190):
        x=r.randrange(P); h=r.randint(2,6)+(5 if 90<x<200 or 330<x<400 else 0); s=r.uniform(-.2,.9); L.lijn([(x,157),(x+s*h*.4,157-h*.6),(x+s*h,157-h)],D if r.random()<.75 else M)
    return L.klaar()
# ---------------------------------------------------------------- rotswand die over het beeld schuift; x=0 is de rand
def rots(B=420):
    a=np.zeros((H,B,4),'uint8'); r=random.Random(8); rand=[]; x=30.
    for y in range(H):
        if y%9==0: d=r.uniform(-7,7)
        x=min(60.,max(4.,x+d/9)); rand.append(int(x+r.choice([0,0,0,1])))
    T=[rgb(104,94,136),rgb(74,64,104),rgb(50,42,76),rgb(30,26,50),rgb(12,10,24)]
    for y in range(H):
        for x in range(B):
            q=x-rand[y]
            if q<0: continue
            j=1 if q<9 else 2 if q<30 else 3 if q<64 else 4; a[y,x]=T[j]
    im=Image.fromarray(a); d=ImageDraw.Draw(im)
    for _ in range(44):                                                         # hoekige platen met een lichte bovenrand, zoals de rotsen op de kaarten
        x,y=r.randint(28,96),r.randint(-4,154); b,h=r.randint(12,26),r.randint(8,20); p=[(x,y+h*.4),(x+b*.3,y),(x+b,y+h*.2),(x+b*.9,y+h),(x+b*.2,y+h*1.1)]; q=x-rand[min(H-1,max(0,y))]; j=2 if q<16 else 3
        d.polygon(p,T[j]); d.line(p[:3],T[j-1]); d.line(p[2:]+p[:1],T[min(4,j+1)])
    b=np.array(im)
    for y in range(H): b[y,:rand[y]]=0; b[y,rand[y]:rand[y]+2]=T[0]
    return b[:,::-1]                                                              # de trein rijdt naar links: de wand komt van links en zijn rand loopt voorop naar rechts
# ---------------------------------------------------------------- trein
def groen(a): return (a[...,3]>0)&(a[...,1].astype(int)-a[...,0]>20)
def laad(p,n,box=None):
    im=Image.open(p).convert('RGBA'); w=im.width//n; F=[]
    for i in range(n):
        q=im.crop((i*w,0,i*w+w,im.height)); q=q.crop(box) if box else q; a=np.array(q); g=groen(a); b=a.astype(float); m=(a[...,3]>0)&~g; b[m,:3]*=(.74,.68,.92); F.append((b.astype('uint8'),g))
    return F
HX=laad('../r6/hexpress_trein_r3_c.png',4); WG=laad('../r5/wagogogon_wagon_r2_d.png',4,(2,0,126,95))
LAGEN=dict(lucht=lucht(),maan=maan(),wolken=wolken(),berg1=bergen(512,92,[(40,56,60),(130,64,50),(225,50,72),(330,62,54),(420,54,66),(490,66,40)],[rgb(116,98,146),rgb(94,78,126),rgb(78,64,110),rgb(66,54,98)],2),
  berg2=bergen(512,92,[(90,72,44),(180,76,40),(280,70,50),(380,77,38),(460,71,46)],[rgb(84,74,118),rgb(64,58,100),rgb(50,46,84),rgb(42,38,72)],6),sparren=sparren(),veld=veld(),dichtbij=dichtbij(),spoor0=spoor(0),spoor1=spoor(1),voor=voorgrond(),rots=rots())
def leg(f,l,x,y=0,rijen=None):
    """laag die rondloopt, x = verschuiving naar rechts"""
    P=l.shape[1]; k=(np.arange(W)-int(math.floor(x)))%P; q=l[:,k]; m=q[...,3]>0
    if rijen: z=np.zeros(H,bool); z[rijen[0]:rijen[1]]=True; m&=z[:,None]
    f[m]=q[m][:,:3]
def plak(f,s,x,y,m=None):
    x,y=int(round(x)),int(round(y)); h,w=s.shape[:2]; x0,x1,y0,y1=max(0,x),min(W,x+w),max(0,y),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=s[y0-y:y1-y,x0-x:x1-x]; z=q[...,3]>0
    if m is not None: z&=m[y0-y:y1-y,x0-x:x1-x]
    f[y0:y1,x0:x1][z]=q[z][:,:3]
def glad(u): u=min(1,max(0,u)); return u*u*(3-2*u)
# ---------------------------------------------------------------- het verloop
V=480.; IN,RAMP=1.7,1.15; TUNNEL=8.3; UIT=10.6; EIND=12.0
def snelheid(t): return V*min(1,max(0,(t-IN)/RAMP))
def afstand(t):                                                                  # wat het landschap is opgeschoven
    u=t-IN
    return 0. if u<0 else V*u*u/2/RAMP if u<RAMP else V*RAMP/2+V*(u-RAMP)
def treinx(t):
    if t<IN+RAMP: return 4+V*RAMP/2-(V*(t-IN)-afstand(t))
    p=glad((t-4.4)/.9)-glad((t-6.4)/.9); return 4-226*p
def vonken(f,t,x):
    for i in range(34):                                                          # gloeiende vlokken uit rook en vuur; elk een vaste baan, plek volgt uit de tijd
        r=random.Random(i*7+1); T=r.uniform(.5,1.1); fase=(t/T+r.random())%1; b=x+(r.uniform(150,225) if i%3 else r.uniform(60,90)) if i<22 else x+216+116*(i%3)+r.uniform(40,110)
        y=(r.uniform(58,120) if i%3 else 26) if i<22 else r.uniform(118,130); xx=b+fase*r.uniform(70,170); yy=y-fase*r.uniform(4,34)+3*math.sin(fase*9+i)
        c=(178,246,178) if fase<.35 else (114,215,121) if fase<.7 else (70,126,95); n=2 if fase<.4 and i%2 else 1; xi,yi=int(xx),int(yy)
        if 0<=xi<W-1 and 0<=yi<H-1: f[yi:yi+n,xi:xi+n]=c
def spooklicht(f,t,x):
    """groen licht op spoor en gras onder de trein: vaste tinten, geen verloop; flakkert op en neer"""
    fl=(0,1,2,1,0,2,1,0)[int(t*12)%8]; X=np.arange(W)
    for y in range(124,154):
        kr=round(((max(0,y-136)/18)**2)*34+max(0,130-y)*2)-fl; n=np.zeros(W,int)       # drie schillen: buiten zwak, binnen fel, met ronde hoeken
        for a0,a1 in ((x+4,x+232),(x+216,x+340),(x+332,x+456),(x+448,x+572)):
            for d in (0,9,20): n=np.maximum(n,((X>a0+kr+d)&(X<a1-kr-d))*(1+(d>0)+(d>9)))
        s=n/3*(1 if y<142 else .65); f[y]=np.clip(f[y]*(1-s[:,None]*np.array((.3,0,.2)))+s[:,None]*np.array((4,34,20)),0,255)
def tunnelwand(f,t,s,z):
    """in de tunnel: de rails gloeien mee en langs de wand schieten natte plekken voorbij, alleen zichtbaar in het groene licht"""
    r=random.Random(77)
    for y,c in ((126,(40,84,64)),(RAIL-1,(90,170,110)),(RAIL,(52,104,76))): f[y]=(np.array(c)*z).astype('uint8')
    for i in range(26):
        y=r.choice([r.randint(4,34),r.randint(40,120)]); l=r.randint(24,70); a=int((r.uniform(0,600)+s)%600)-120; k=r.choice([(10,26,28),(16,38,36),(8,18,24)])
        f[y,max(0,a):max(0,min(W,a+l))]=(np.array(k)*z).astype('uint8')
def beeld(t):
    f=np.zeros((H,W,3),'uint8'); s=afstand(t); x=treinx(t); v=snelheid(t)/V; L=LAGEN; binnen=t>TUNNEL+.75
    if not binnen:
        f[:]=L['lucht'][...,:3]; plak(f,L['maan'],160,8); leg(f,L['wolken'],s*.012+t*3)
        leg(f,L['berg1'],s*.03); leg(f,L['berg2'],s*.055)
        for (a,_),(b,_),k in zip(VELD,VELD[1:]+[(126,0)],(.12,.16,.21,.27,.33)): leg(f,L['veld'],s*k,rijen=(a-2 if a==90 else a-1,b-1 if b!=126 else 126))
        leg(f,L['sparren'],s*.12); leg(f,L['dichtbij'],s*.34); leg(f,L['spoor1' if v>.45 else 'spoor0'],s)
        gl=min(1,max(0,(t-.7)/1.)) if t<IN+.35 else 0                              # het licht kruipt over de rails vooruit
        if gl>0:
            b=int(W-gl*150)
            for y,c in ((126,(110,200,140)),(RAIL-1,(178,246,190)),(RAIL,(114,215,140))): f[y,max(0,b+(y-126)):]=c
            for y in range(128,146):
                k=int(b+44+abs(y-134)*4); q=f[y,max(0,k):].astype(int); f[y,max(0,k):]=np.clip(q*(.8,1,.85)+(2,24,14),0,255)
    else: tunnelwand(f,t,s,glad((t-TUNNEL-.75)/.35)*max(0,1-glad((t-UIT+.55)/.5)))
    schok=lambda k: 1 if v>.3 and (s+k*40)%128<18 else 0
    if t>IN-.1:
        hik=int(t*14)
        if not binnen: spooklicht(f,t,x)
        licht=1. if not binnen else 0
        def deel(F,xx,yy,i):
            a,g=F[i%4]
            if not binnen: plak(f,a,xx,yy); return
            z=glad((t-TUNNEL-.75)/.35); dof=1-glad((t-UIT+.55)/.5); o=np.zeros_like(a); o[...,3]=a[...,3]; o[g,:3]=(a[g,:3]*(z*max(dof,0))).astype('uint8')
            if F is HX:                                                          # op het eind blijven alleen het oog en de grijns over
                yy_,xx_=np.mgrid[:a.shape[0],:a.shape[1]]; kop=g&(xx_<47)&(xx_>10)&(yy_>57)&(yy_<96)&(a[...,1]>200); u=1-glad((t-UIT-.35)/.12); o[kop,:3]=(a[kop,:3]*z*u).astype('uint8')
            plak(f,o,xx,yy)
        for k in (2,1,0): deel(WG,x+216+116*k,RAIL-94-schok(k+1),hik//2+k)
        deel(HX,x,RAIL-HX[0][0].shape[0]+1-schok(0),hik)
        if t<UIT-.5: vonken(f,t,x)
    if not binnen:
        leg(f,L['voor'],s*1.5)
        if t>TUNNEL-.1: r=L['rots']; plak(f,r,-r.shape[1]+(t-TUNNEL)*V*1.0+30,0)
    if t<.6: f=(f*(math.floor(glad(t/.6)*8)/8)).astype('uint8')
    return f
# ---------------------------------------------------------------- vooraf: wachten op het perron van Station Unknown
PERRON=5.2; PX,PY=132,86                                                         # duur; linkerbovenhoek van het beeld op de perronkaart
def speler():
    im=Image.open('../../../../../graphics/object_events/pics/people/brendan/walking.png'); a=np.array(im.convert('RGBA'))[:32,16:32]; a[np.array(im)[:32,16:32]==0]=0; return a   # beeld 1 = met de rug naar ons, kijkt naar het spoor
KAART=np.array(Image.open('../../../kaarten/station/perron.png').convert('RGB').resize((600,320),0))[PY:PY+H,PX:PX+W]; SPELER=speler()
def perron(t):
    f=KAART.copy(); sx,sy=220-PX,175-PY
    for y in range(sy+28,sy+33):
        b=6-abs(y-sy-30)*2; f[y,sx+8-b:sx+8+b]=(f[y,sx+8-b:sx+8+b]*.62).astype('uint8')
    plak(f,SPELER,sx,sy); q=f.astype(float); lamp=1.
    for a,b,k in ((1.5,1.56,.35),(1.7,1.76,.2),(2.3,2.36,.2),(2.42,2.5,.45),(2.62,2.68,0),(2.76,2.8,.7),(2.9,99,0)):
        if a<=t<b: lamp=k
    nacht=np.array((.30,.27,.50)); yy,xx=np.mgrid[:H,:W]; lx,ly=211-PX,218-PY; e=np.hypot(xx-lx,(yy-ly)*1.55); n=(e<78)*.34+(e<56)*.33+(e<34)*.33
    z=(n*lamp)[...,None]; uit=q*(nacht*(1-z)+np.array((1.0,.88,.66))*z)
    kop=(xx+PX>=207)&(xx+PX<=216)&(yy+PY>=194)&(yy+PY<=203)&(q[...,0]>220)&(q[...,2]<150); uit[kop]=q[kop]*(.35+.65*lamp)          # de lamp zelf
    g=glad((t-3.3)/1.3)                                                          # het groene licht kruipt van rechts over de rails
    if g>0:
        d=np.abs(yy+PY-163.); s=np.zeros((H,W))
        for start,hoog,k in ((0,42,.16),(18,29,.18),(40,17,.22)): s+=((d<hoog)&(xx>W+40-g*260+start+(1-np.sqrt(np.clip(1-(d/hoog)**2,0,1)))*70))*k      # ronde kop, zoals de lichtkring van de lamp
        rand=np.full(H,W+10-g*262)
        s=(s*(.85+.15*(int(t*12)%2)))[...,None]; uit=uit*(1-s*.5)+(q*np.array((.42,.95,.58)))*s
        for y in (155,156,170,171): m=xx[0]>rand[y-PY]; uit[y-PY,m]=(120,226,150) if y in (155,170) else (60,140,96)
    k=glad((t-PERRON+.45)/.35); k=math.floor(k*8)/8; tr=1 if t>3.6 and int(t*30)%4==0 else 0      # de grond trilt als hij eraan komt
    uit=np.clip(uit*(1-k)*min(1,.25+t*2),0,255).astype('uint8'); return np.roll(uit,tr,0) if not tr else np.vstack([uit[:1],uit[:-1]])
TOTAAL=PERRON+EIND
def alles(t): return perron(t) if t<PERRON else beeld(t-PERRON)
def film(naam='nachtrit'):
    import subprocess; fps=60; N=int(TOTAAL*fps); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','960x640','-r',str(fps),'-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',naam+'.mp4'],stdin=subprocess.PIPE); G=[]
    for i in range(N):
        f=alles(i/fps); p.stdin.write(np.repeat(np.repeat(f,4,0),4,1).tobytes())
        if i%3==0: G.append(Image.fromarray(np.repeat(np.repeat(f,2,0),2,1)))
    p.stdin.close(); p.wait(); G[0].save(naam+'.gif',save_all=True,append_images=G[1:],duration=50,loop=0)
def vel(T,naam='vel'):
    v=Image.new('RGB',(3*484,((len(T)+2)//3)*324)); [v.paste(Image.fromarray(alles(t)).resize((480,320),0),(i%3*484,i//3*324)) for i,t in enumerate(T)]; v.save(naam+'.png')
if __name__=='__main__':
    vel((1.,2.65,4.6)+tuple(PERRON+t for t in (1.5,2.0,2.8,4.9,5.9,8.2,8.62,9.6,10.85)))
    if 'film' in sys.argv: film()
