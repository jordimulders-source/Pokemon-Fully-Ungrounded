"""Ronde 4 van Switi Moksi City: bomen, palmen, struiken en boten opnieuw (Jordi, 31 dec: "bomen die veel te plat 2d zijn",
"struiken zijn ook niet mooi", "de boten zelf ook niet mooi, palmbomen zijn niet mooi"). Alles heeft een lichte bovenkant, een donkere
onderkant en een slagschaduw binnen de vorm. In de boten zitten de echte overworldsprites.
python3 switi_natuur4.py <uit.png> = proefvel"""
import sys,math,random
import numpy as np
from PIL import Image
from eigen import C,hx
REPO=__file__.split('tools/')[0]
from switi_geb import BLAD as LOOF,HOUT as STAM
DIEP=hx('80c060','489050','306848','204838','182830')
PALM=LOOF
ROZE_=hx('f8c0e0','f078b0','c04888','803060'); GEELB=hx('f8f0a0','f8d048','d89030','985028')
L3=np.array([-.5,.72,.48]); L3=L3/np.linalg.norm(L3)
def rand(c,k):
    """contour van één pixel (norm van La Caltura): alleen naast een lichte pixel; waar al een donkere rand staat komt er niets bij"""
    a=c.a; m=a[...,3]>0; licht=m&(a[...,:3].astype(int).sum(2)>250); P=np.pad(licht,1); q=~m&(P[:-2,1:-1]|P[2:,1:-1]|P[1:-1,:-2]|P[1:-1,2:]); a[q]=(*k[:3],255); return c
def dome(w,h,bossen,R,top_=.62):
    """bladerkroon uit weinig, grote bossen, van achter naar voor. Eén lichtrichting voor de hele kroon (bovenkant licht, onderkant donker) en per bos
    alleen een schone schaduwboog onderaan: geen losse vlekjes."""
    c=C(w,h); T=np.full((h,w),-1); yy,xx=np.mgrid[0:h,0:w]; x0=min(b[0]-b[2] for b in bossen); x1=max(b[0]+b[2] for b in bossen); y0=min(b[1]-b[3] for b in bossen); y1=max(b[1]+b[3] for b in bossen)
    for bx,by,rx,ry in bossen:
        gx=(bx-(x0+x1)/2)/((x1-x0)/2); gy=(by-(y0+y1)/2)/((y1-y0)/2); l=-gx*.35-gy; basis=0 if l>top_ else 1 if l>-.25 else 2
        u=(xx+.5-bx)/rx; v=(yy+.5-by)/ry; m=u*u+v*v<1; schaduw=m&((u+.22)**2+(v+.34)**2>1); top=m&((u+.30)**2+(v+.42)**2<.30)&(l>-.45)
        t=np.where(schaduw,basis+1,np.where(top&(basis>0),basis-1,basis)); T[m]=np.minimum(t,3)[m]
    for t in range(4): c.a[T==t]=(*R[t],255)
    return c
def krans(cx,cy,rx,ry,n,b,fase=0,plat=.8): return [(cx+rx*math.cos(a),cy+ry*math.sin(a),b,b*plat) for a in (fase+2*math.pi*i/n for i in range(n))]
def stam(c,cx,y0,y1,b,R=STAM,voet=3):
    for y in range(y0,y1+1):
        k=max(0,voet-(y1-y)); q=b+k
        for x in range(cx-q,cx+q):
            f=(x-cx+q)/(2*q); t=0 if f<.2 else 1 if f<.55 else 2 if f<.85 else 3
            if y<y0+5: t=min(3,t+1)                              # schaduw van de kroon op de stam
            c.p(x,y,R[t])
def pol4(c,x,y,b,R=LOOF):
    """graspolletjes links en rechts tegen de voet, zodat iets in de grond staat en niet erop ligt"""
    for s,n in((-1,3),(1,3)):
        for i in range(n): X=x+s*(b-1+i*2-2); hh=(4,5,3)[i]; c.r(X,y-hh+1,X,y,R[2]); c.p(X,y-hh+1,R[1]); c.p(X+s,y,R[3])
def boom4(R=LOOF,seed=0,w=48,h=56):
    """loofboom: brede ronde kroon, korte stam met wortelvoet"""
    cx=w//2; c=C(w,h); stam(c,cx,h-20,h-2,4,voet=4)
    B=[(cx-9,30,10,7.5),(cx+9,30,10,7.5),(cx,32,10,7.5),(cx-13,21,9.5,8.5),(cx+13,21,9.5,8.5),(cx,22,11,9),(cx-9,14,9.5,8),(cx+10,15,9,7.5),(cx,10,10.5,8.5)]
    rand(c,R[4]); pol4(c,cx,h-1,9,R)
    if seed: B=[(2*cx-x,y,rx,ry) for x,y,rx,ry in B]
    d=rand(dome(w,h,B,R),R[4]); c.at(d,0,0); return c
def struik4(bl=None,R=LOOF,w=32,h=24):
    """volle ronde struik; bloemen liggen als trosjes op de lichte bovenkant"""
    cx=w/2; c=rand(dome(w,h,[(cx-7.5,h-8,7,6),(cx+7.5,h-8,7,6),(cx,h-7.5,8,6),(cx-6,h-12,7.5,6),(cx+6.5,h-12,7,6),(cx,h-15,8,6.5)],R),R[4])
    if bl:
        for x,y in((-9,-12),(-4,-18),(3,-16),(9,-12),(-1,-11),(5,-9),(-6,-7)):
            X,Y=int(cx+x),h+y; c.r(X-1,Y-1,X+1,Y+1,bl[2]); c.r(X-1,Y-1,X,Y,bl[1]); c.p(X-1,Y-1,bl[0]); c.p(X+1,Y+1,bl[3])
    return c
def blad(c,pts,b0,R,licht):
    """palmblad: gladde boog die spits toeloopt; bovenkant licht, onderkant een tint donkerder, dunne nerf, drie nette inkepingen aan de onderkant"""
    (ax,ay),(bx,by),(dx,dy)=pts; T=np.linspace(0,1,160); PX=(1-T)**2*ax+2*T*(1-T)*bx+T*T*dx; PY=(1-T)**2*ay+2*T*(1-T)*by+T*T*dy; m=np.zeros((c.h,c.w),bool); K=np.zeros((c.h,c.w),int); zij=1 if dx>=ax else -1
    for y in range(c.h):
        for x in range(c.w):
            d=np.hypot(PX-x-.5,PY-y-.5); i=int(d.argmin()); t=T[i]; j=min(158,max(1,i)); tx,ty=PX[j+1]-PX[j-1],PY[j+1]-PY[j-1]; kant=(tx*(y+.5-PY[i])-ty*(x+.5-PX[i]))*zij
            br=b0*min(1,(t+.05)*5)*max(0,1-t)**.6; onder=kant>0
            if onder and .25<t: br*=1-.4*((t*3.4)%1>.74)
            if t>=.995 or d[i]>br: continue
            m[y,x]=True; K[y,x]=licht+1 if onder and d[i]>.6 else licht-1 if d[i]<.6 and .1<t<.8 else licht
    p=np.pad(m,1); r=m&~(p[2:,1:-1]); K[r]=np.minimum(3,K[r]+1)      # onderrand een tint donkerder in plaats van een zwarte lijn
    for y,x in np.argwhere(m): c.p(int(x),int(y),R[min(3,max(0,K[y,x]))])
def palm4(w=64,h=72,seed=0):
    """kokospalm: licht gebogen stam met ringen, tien bladeren rondom, achterste donker en voorste licht"""
    c=C(w,h); cx,cy=w//2,24
    for y in range(cy,h-1):
        t=(y-cy)/(h-2-cy); m=cx-round(4*math.sin(t*math.pi*.5)); b=3+(3 if y>h-4 else 2 if y>h-6 else 1 if y>h-10 else 0)
        for x in range(m-b,m+b):
            f=(x-m+b)/(2*b); q=0 if f<.25 else 1 if f<.6 else 2 
            if (y-cy)%6==5: q+=1
            if y<cy+11: q=min(3,q+1)
            c.p(x,y,STAM[q])
    rand(c,STAM[4]); pol4(c,cx-4,h-1,7); b=C(w,h); A=(cx,cy-4)
    for (mx,my),(ex,ey),br,l in [((-10,-18),(-21,-13),4.6,2),((10,-18),(21,-13),4.6,2),((0,-14),(1,-20),4.6,2),
      ((-17,-14),(-29,3),5.6,1),((17,-14),(29,3),5.6,2),((-15,-5),(-19,18),5.4,1),((15,-5),(19,18),5.4,2),((-1,5),(0,19),5.2,1)]:
        q=C(w,h); blad(q,(A,(A[0]+mx,A[1]+my),(A[0]+ex,A[1]+ey)),br,PALM,l); b.at(q,0,0)
    b.a[:,w//2:]=b.a[:,:w//2][:,::-1]; rand(b,PALM[4])            # kroon symmetrisch: scheelt de helft van de tegels
    X,Y=A                                                        # hart van de kroon: jonge blaadjes, geen gat
    for x in range(-4,5):
        for y in range(-3,3):
            if (x/4.6)**2+(y/3)**2<1: b.p(X+x,Y+y,PALM[1 if y<-1 else 2 if y<1 else 3])
    for x,y in((-9,4),(3,5)):                                    # twee kokosnoten tegen de stam
        X,Y=cx+x,cy+y; c.r(X+1,Y-1,X+4,Y+5,STAM[4]); c.r(X-1,Y+1,X+6,Y+3,STAM[4]); c.r(X,Y,X+5,Y+4,STAM[4]); c.r(X+1,Y,X+4,Y+4,STAM[2]); c.r(X,Y+1,X+5,Y+3,STAM[2]); c.r(X+1,Y+1,X+2,Y+2,STAM[0])
    c.at(b,0,0)
    return c
# ---- boten
WATER=hx('f0f8d8','a0e0c0','388880')
HOUTB=STAM
def kleurboot(n): return dict(rood=(hx('f89878','e05848','a83048','682840','382028'),hx('f8f8f0','e0d8d8','a8a0b8')),blauw=(hx('88d0f8','4890d8','3060a8','283870','201c38'),hx('f8e080','f0b040','b87030')),groen=(hx('a0e070','50a850','287850','205048','182c38'),hx('f8e080','f0b040','b87030')))[n]
def mens4(naam,ri):
    q=Image.open(REPO+f'graphics/object_events/pics/people/{naam}.png'); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3); r=2 if ri==3 else ri; f=a[:,r*16:r*16+16]; f=f[:,::-1] if ri==3 else f
    o=C(16,a.shape[0]); o.a[...,:3]=pal[f]&0xF8; o.a[...,3]=(f>0)*255; return o
def boot4(kl='rood',wie=(),dak=False,lading=None,W=64,H=64,banken=(14,49)):
    """houten korjaal van schuin boven: je kijkt in de boot. Achterboord, vloer met spanten, banken, voorboord en een bolle zijkant.
    wie = [(sprite,x,kijkrichting)]: de echte overworldsprite, tot zijn middel achter het voorboord."""
    K,B=kleurboot(kl); c=C(W,H); cy=H-19; xm=(W-1)/2; hl=W/2-2
    def lijn(x):
        u=abs(x-xm)/hl; q=max(0,1-u**2.1); op=8*u**3.6            # spits toelopend: beide boorden komen in één punt samen en lopen omhoog
        n=cy+5*q**.8-op; return cy-7*q**.8-op,n,n+9.5*max(0,1-u**3.2)**.62
    for x in range(2,W-2):
        v,n,o=(round(q) for q in lijn(x)); u=(x-xm)/hl
        for y in range(v,n+1): d=(y-v)/max(1,n-v); c.p(x,y,HOUTB[3] if d<.34 else HOUTB[2] if d<.48 or (x-5)%9==0 else HOUTB[1])
        c.p(x,v,B[0]); c.p(x,v+1,B[1])
    for x0 in banken:                                             # plank dwars over de boot, van boord tot boord: bovenkant licht, schaduw rechts
        for x in range(x0-3,x0+3): v,n,o=(round(q) for q in lijn(x)); c.r(x,v+3,x,n-2,HOUTB[0] if x<x0+2 else HOUTB[1])
        v,n,o=(round(q) for q in lijn(x0)); c.r(x0-4,v+3,x0-4,n-2,HOUTB[3]); c.r(x0+3,v+3,x0+4,n-2,HOUTB[3])
    if dak:
        for x in(12,W-14): c.r(x,cy-26,x+2,cy-6,HOUTB[3]); c.r(x,cy-26,x+1,cy-6,HOUTB[1]); c.r(x,cy-26,x,cy-6,HOUTB[0])
    for naam,x,ri in wie: m=mens4(naam,ri); m.a[-5:]=0; c.at(m,x-8,cy+7-m.h)
    if lading: lading(c,cy)
    for x in range(2,W-2):                                        # voorboord en bolle zijkant: licht boven, donker naar de waterlijn
        v,n,o=(round(q) for q in lijn(x)); u=(x-xm)/hl; c.p(x,n-1,HOUTB[3]); c.p(x,n,B[0]); c.p(x,n+1,B[1]); c.p(x,n+2,K[2])
        for y in range(n+3,o+1): d=(y-n-3)/max(1,o-n-3); t=(0 if d<.22 else 1 if d<.62 else 2)+(1 if u>.55 else 0); c.p(x,y,K[min(3,t)])
    if dak:                                                      # bol zonnedoek over een boog, bovenkant licht, afhangende rand
        y0=cy-40
        for x in range(8,W-7):
            u=(x-xm)/(xm-7); top=y0+round(9*abs(u)**3.2); ond=y0+17+round(1.5*u*u); s=((x-8)//7)%2; R=K if s==0 else hx('f8f8f8','e8e0e8','b8b0c8','887898')
            for y in range(top,ond+1): c.p(x,y,R[0 if y<top+5 else 1 if y<ond-4 else 2])
            c.p(x,ond-4,R[2]); 
            if (x-8)%7 in(0,6): c.p(x,ond,(0,0,0)); c.a[ond,x]=0
    rand(c,K[4])
    d=C(W,H); m=c.a[...,3]>0                                      # in het water: donkere weerspiegeling onder de romp en een schuimrand
    for x in range(1,W-1):
        k=np.flatnonzero(m[:,x]); 
        if len(k) and 5<x<W-6: y=int(k[-1]); [d.p(x,q,WATER[2]) for q in range(y+1,min(H,y+4-(abs(x-xm)>hl*.75)))]; (x//3)%4 and d.p(x,y+1,WATER[0])
    d.at(c,0,0); return d
if __name__=='__main__':
    L=[boom4(),boom4(DIEP),palm4(),struik4(),struik4(ROZE_),struik4(GEELB),boot4('rood',[('woman_2',22,0),('man_3',40,0)],True),boot4('blauw',[('girl_3',22,0),('old_man',40,3)],True),boot4('groen',[('fisherman',30,3)])]
    b=Image.new('RGB',(340,150),(168,208,112)); b.paste((88,176,160),(0,76,340,150)); x=4
    for i,o in enumerate(L):
        if i==6: x=4
        q=Image.fromarray(o.a,'RGBA'); b.paste(q,(x,(74 if i<6 else 146)-o.h),q); x+=o.w+4
    b.resize((b.width*5,b.height*5),0).save(sys.argv[1])
