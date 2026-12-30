"""Proef voor gym 5 (Poison, De Veelvraat): Gulpin die dingen inslikt. Uitgangspunt = de echte loopsprites van Gulpin en Swalot; alleen happen en opzwellen is nieuw getekend.
python3 tools/concept/kaarten/veelvraat_sprites.py -> docs/concept/kaarten/gyms/zalen/veelvraat/"""
import math,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; UIT=R+'docs/concept/kaarten/gyms/zalen/veelvraat/'
K={'.':None,'1':(112,88,40),'2':(0,0,0),'3':(232,184,64),'4':(56,96,16),'5':(168,128,56),'6':(32,48,16),'7':(104,152,64),'8':(136,192,112),'9':(72,88,96),'a':(80,120,40),'b':(176,224,144),'c':(96,32,48),'d':(216,96,112)}
LIP1=['.444.','4bb84','.444.','48874','.444.']; LIP2=['..4444..','.4bbb84.','.488884.','..4444..','.4bb884.','.488874.','..4444..']      # getuite lippen, zoals op zijn frontsprite
VEER=['...21','..232','..132','22332']                          # veer van de echte sprite, van voren
VEER_G=['....21','...232','..2332','..232.','..132.','.22332']; VEER_GZ=['....221','...2332','..23332','.23332.','.2332..','625552.']
VEER_Z=['..221','21332','23332','625552'[:5]]
def echt(soort,k,b=32):
    a=Image.open(f'{R}graphics/pokemon/{soort}/overworld.png'); q=np.array(a); p=np.array(a.getpalette()+[0]*768)[:768].reshape(-1,3); f=q[:,k*32:k*32+32]; o=np.zeros((32,32,4),np.uint8); m=f!=q[0,0]; o[m,:3]=p[f[m]]; o[m,3]=255; return o
def lijf(w,h,kijk='voor',mond=0,ogen=True,buil=0,wip=0):
    """bol lijf van w breed en h hoog; mond 0..1 = hoe ver open; buil = bobbel (het ding zakt); wip = veer opzij"""
    B,H=40,40; g=[['.']*B for _ in range(H)]; cx=B//2; y1=H-3; y0=y1-h+1; half={}
    for y in range(y0,y1+1):
        t=(y-y0+1)/h; b=(w/2)*(1-(1-min(1,t*1.12))**2.3)**.5
        if buil and abs(t-.3)<.2: b+=buil*(1-abs(t-.3)/.2)
        half[y]=int(round(min(w/2,b)))
    half[y1]=max(3,half[y1]-3); vol=lambda x,y:y in half and -half[y]<=x-cx<=half[y]
    for y in half:
        for x in range(B):
            if not vol(x,y): continue
            rand=not(vol(x-1,y) and vol(x+1,y) and vol(x,y-1)) or y==y1
            t=(y-y0)/h; u=(x-cx)/max(1,half[y])
            if rand: c='4' if t<.62 and y<y1 else '2'
            else:
                c='7' if math.hypot((u+.22)/1.06,(t-.30)/.52)>1 else '8'
                if w>21 and math.hypot((u+.42)/.26,(t-.27)/.13)<1: c='b'
            g[y][x]=c
    n=3 if w<27 else 4                                           # golvende onderrand: n plooien
    for i in range(1,n): X=cx-half[y1]+round(i*2*half[y1]/n); g[y1][X]='.'; g[y1-1][X]='2'; g[y1-2][X]='4'
    yo=y0+int(h*.40); d=max(3,int(w*.17))+(w>=27)
    if kijk=='voor':
        if mond:
            mw=max(2,int(w*.36*(.55+.45*mond))); mh=max(2,int(h*.62*mond/1.4)); my=y0+int(h*.56)
            for y in range(H):
                for x in range(B):
                    r=math.hypot((x-cx)/(mw+.4),(y-my)/(mh+.4))
                    if r<=1 and vol(x,y): g[y][x]='2' if r>.8 else 'd' if y>my+mh*.35 else 'c'
            yo=max(y0+1,my-mh-3); d=int(w*.24)
        for s in (-1,1):
            X=cx+s*d
            if ogen:                                             # zijn echte ogen: korte schuine streepjes / \\, dicht bij de mond (Jordi, 30 dec: "ogen zijn niet meer herkenbaar bij groei")
                q=3 if w>21 else 2
                for i in range(q):
                    for t in range(1 if w<27 else 2): g[yo+i][X+s*(i+t)]='2'
        if mond<.2:
            L=LIP2 if w>=27 and h>18 else LIP1; ly=yo+1 if w>21 else yo
            for a,rij_ in enumerate(L):
                for b_,c in enumerate(rij_):
                    if c!='.' and ly+a<y1: g[ly+a][cx-len(rij_)//2+b_]=c
        for s in (-1,1):                                         # handjes
            X,Y=cx+s*int(w*.40),y1-3; g[Y][X]='2'; g[Y+1][X-s]='2'
        v,vx=(VEER_G if w>21 else VEER),cx-3+wip
    elif kijk=='achter':
        n=max(2,w//9)
        for y in range(H):
            for x in range(B):
                if abs(x-cx)+abs(y-(y0+int(h*.55)))<=n: g[y][x]='9'
        v,vx=(VEER_G if w>21 else VEER),cx-3+wip
    else:
        X=cx-int(w*.20); q=3 if w>21 else 2
        for i in range(q):
            for t in range(1 if w<27 else 2): g[yo+i][X+i+t]='2'
        L=LIP2 if w>=27 else LIP1; ly=yo+1; lx=cx-half[ly+len(L)//2]-1
        for a,rij_ in enumerate(L):
            for b_,c in enumerate(rij_):
                if c!='.': g[ly+a][lx+b_]=c
        n=max(1,w//11); mx=cx+int(w*.33)
        for y in range(H):
            for x in range(B):
                if abs(x-mx)+abs(y-(y0+int(h*.6)))<=n and vol(x,y): g[y][x]='9'
        v,vx=(VEER_GZ if w>21 else VEER_Z),cx-2+wip
    for j,r in enumerate(v):
        for i,c in enumerate(r):
            if c!='.' : g[y0+1-len(v)+j][vx+i]=c
    o=np.zeros((H,B,4),np.uint8)
    for y in range(H):
        for x in range(B):
            if K[g[y][x]]: o[y,x]=(*K[g[y][x]],255)
    return o
def plak(v,o,cx,y):                                              # midden-x en voetlijn
    im=Image.fromarray(o); ys=np.flatnonzero(o[...,3].any(1)); v.paste(im,(cx-o.shape[1]//2,y-ys[-1]-1),im)
def schaduw(v,cx,y,w): d=ImageDraw.Draw(v); d.ellipse((cx-w//2,y-4,cx+w//2+2,y+1),fill=(120,98,112))
VL=(168,144,152); VL2=(152,128,140)
def vloer(w,h):
    v=Image.new('RGB',(w,h),VL); d=ImageDraw.Draw(v)
    for y in range(0,h,16): d.line((0,y,w,y),fill=VL2)
    for x in range(0,w,16): d.line((x,0,x,h),fill=VL2)
    return v
M1,M2=(24,18),(30,23)                                            # maat met één en met twee dingen erin

F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
VAT=['...222222...','.2255555522.','255dddddd552','2d55555555c2','2dd5dd5d5cc2','288888888882','244444444442','2dd5dd5d5cc2','2dd5dd5d5cc2','2dd5dd5d5cc2','288888888882','244444444442','.2cc5cc5cc2.','..22222222..']
def vat():
    o=np.zeros((14,12,4),np.uint8)
    for y,r in enumerate(VAT):
        for x,c in enumerate(r):
            k={'d':(200,144,88),'5':(168,112,64),'c':(120,72,48),'8':(176,184,200),'4':(104,112,136)}.get(c,K[c])
            if k: o[y,x]=(*k,255)
    return o
def hap(v,o,ding_,x,y,dx,dy):
    """Gulpin met open mond op (x,y); het ding op (dx,dy). Wat lager komt dan de bovenlip en binnen de mond valt, blijft zichtbaar; de rest zit achter de lip."""
    plak(v,o,x,y); im=Image.fromarray(o); ys=np.flatnonzero(o[...,3].any(1)); oy=y-ys[-1]-1; ox=x-o.shape[1]//2
    mond=np.zeros(o.shape[:2],bool)
    for c in ('c','d'): mond|=(o[...,:3]==K[c]).all(2)&(o[...,3]>0)
    top=oy+np.flatnonzero(mond.any(1))[0]; L=Image.new('RGBA',v.size); q=Image.fromarray(ding_); L.paste(q,(dx-6,dy-14),q); a=np.array(L)
    for yy in range(max(0,top+3),v.size[1]):
        for xx in range(v.size[0]):
            if not(0<=yy-oy<o.shape[0] and 0<=xx-ox<o.shape[1] and mond[yy-oy,xx-ox]): a[yy,xx]=0
    q=Image.fromarray(a); v.paste(q,(0,0),q)
def stand(k,x=60,y=56,v=None,vx=None):
    """de negen beelden van het happen"""
    v=v or vloer(144,72); b=vat(); G=echt('gulpin',0); vx=vx or x+22; O=lijf(26,25,mond=1)
    o={0:G,1:lijf(20,18,mond=.5),2:O,3:O,4:O,5:lijf(27,26),6:lijf(28,16),7:lijf(22,20),8:lijf(*M1)}[k]; schaduw(v,x,y,int((o[...,3]>0).any(0).sum()))
    if k<2: schaduw(v,vx,y,12); plak(v,o,x,y); plak(v,b,vx,y)
    elif k==2: schaduw(v,vx,y,10); plak(v,o,x,y); plak(v,b,x+13,y-24)
    elif k in(3,4): hap(v,o,b,x,y,x,y-(17 if k==3 else 5))
    else: plak(v,o,x,y)
    return v
def film():
    uit=[]
    for k,t in ((0,30),(1,8),(2,7),(3,6),(4,8),(5,6),(6,6),(7,6),(8,30)): uit+=[stand(k)]*t
    def g(o,x,b=None):
        v=vloer(144,72); schaduw(v,x,56,int((o[...,3]>0).any(0).sum())); plak(v,o,x,56)
        if b: b[1]==56 and schaduw(v,b[0],56,12); plak(v,vat(),*b)
        return v
    for i in range(6): uit+=[g(lijf(*((25,17) if i%2 else M1),wip=i%2),60+i*6)]*7
    uit+=[g(lijf(28,16),96)]*8+[g(lijf(24,23,mond=1),96)]*4
    for i in range(12): p=(i+1)/12; uit.append(g(lijf(24,23,mond=1) if i<5 else lijf(18,12),96,(int(96+28*p),int(40+16*p-14*math.sin(math.pi*p)) if i<11 else 56)))
    uit+=[g(echt('gulpin',0),96,(124,56))]*40
    uit=[u.resize((576,288),0) for u in uit[::2]]; uit[0].save(UIT+'happen.gif',save_all=True,append_images=uit[1:],duration=33,loop=0)
def vel():
    S=5; v=Image.new('RGB',(1500,1330),(28,28,40)); d=ImageDraw.Draw(v); d.text((24,16),'De Veelvraat: sprites van Gulpin (proef, op echte pixels, 5x vergroot)',font=F(26),fill='white')
    def rij(y,kop,l,sub):
        d.text((24,y),kop,font=F(21),fill=(255,220,120)); d.text((24,y+28),sub,font=F(16),fill=(200,200,215)); b=vloer(290,52); x=26
        for o,t in l: schaduw(b,x,44,int((o[...,3]>0).any(0).sum())); plak(b,o,x,44); d.text((24+(x-20)*S,y+52+52*S+4),t,font=F(15),fill='white'); x+=39
        v.paste(b.resize((290*S,52*S),0),(24,y+52))
    G,W=lambda k:echt('gulpin',k),lambda k:echt('swalot',k)
    rij(58,'A. Eén Gulpin die opzwelt (r2: zijn eigen ogen en lippen)',[(G(0),'leeg (echt)'),(lijf(*M1),'1 ding erin'),(lijf(*M2),'2 dingen erin'),(lijf(*M1,'achter'),'1, achter'),(lijf(*M2,'achter'),'2, achter'),(lijf(*M1,'zij'),'1, zij'),(lijf(*M2,'zij'),'2, zij')],'Leeg = de sprite die al in de game zit. De twee dikke maten zijn nieuw getekend, in dezelfde kleuren.')
    rij(395,'B. Vol = Swalot',[(G(0),'leeg (echt)'),(lijf(*M1),'1 ding erin'),(W(0),'2 dingen (echt)'),(W(2),'achter (echt)'),(W(4),'zij (echt)')],'Meer bestaande sprites, maar het lijkt of hij evolueert en bij het spugen weer terug, en dat kan een Pokémon niet.')
    rij(732,'C. Twee Pokémon: Gulpin en Swalot',[(G(0),'Gulpin leeg'),(lijf(*M1),'Gulpin vol'),(W(0),'Swalot'),(W(4),'Swalot, zij')],'Gulpin past door een kier en slikt één ding; Swalot is te breed voor een kier, maar zwaar genoeg voor een plaat.')
    d.text((24,1066),'Happen (nieuw getekend): het vat gaat in zijn bek, hij schrokt en is een maat dikker',font=F(21),fill=(255,220,120)); b=vloer(290,44)
    for i,k in enumerate((1,2,3,4,5,6,8)): stand(k,x=22+i*42-(4 if k<2 else 0),y=40,v=b,vx=22+i*42+15)
    v.paste(b.resize((1450,220),0),(24,1098)); v.save(UIT+'gulpin_proef.png')
if __name__=='__main__': os.makedirs(UIT,exist_ok=True); vel(); film(); print('klaar')
