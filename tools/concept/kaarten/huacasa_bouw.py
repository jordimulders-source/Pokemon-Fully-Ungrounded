"""Huacasa overworld r5: op pixelmaat gebouwd zoals de Pokemon Centers (niet verkleind uit de tekening).
Ontwerp uit het model: terraslagen tegen een bergwand, ruines met puntgevels, deur = mond, twee raampjes = ogen, mos.
Kleuren: uitsluitend normal.pal van Huacasa (15)."""
import huacasa_ow as H
from huacasa_ow import *
W,HH=152,146; O=[3,4,5,6,15,14,2,1]         # licht -> donker
A=np.zeros((HH,W),np.uint8); rr=random.Random(7)
def p(x,y,t):
    if 0<=x<W and 0<=y<HH: A[y,x]=O[max(0,min(7,t))]
def k(x,y,i):
    if 0<=x<W and 0<=y<HH: A[y,x]=i
def rh(x0,y0,x1,y1,t):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): p(x,y,t)
def schaduw(x0,y0,x1,y1,n=1,mask=None):
    for y in range(max(0,y0),min(HH,y1+1)):
        for x in range(max(0,x0),min(W,x1+1)):
            if A[y,x] in O and (mask is None or mask(x,y)): p(x,y,O.index(A[y,x])+n)
def stenen(x0,x1,y0,y1,basis,rij=8,seed=0,vorm=None,ch=5,b0=9,b1=15):
    """gestapelde blokken met licht bovenaan/links, schaduw onder/rechts en donkere voeg; ch = schuine zijkant"""
    r=random.Random(seed); y=y1+1
    while y>y0:
        t0=y-rij; x=x0-r.randrange(0,8)
        while x<=x1:
            w=r.randrange(b0,b1); w=x1-x+1 if x1-x-w<4 else w; toon=r.choice((0,0,0,1)); chip=r.random()
            for yy in range(t0,y):
                for xx in range(x,x+w):
                    if not(x0<=xx<=x1 and y0<=yy<=y1) or (vorm and not vorm(xx,yy)): continue
                    i,j=xx-x,yy-t0; t=basis+toon
                    if j==rij-1 or i==w-1: t=basis+3
                    elif j==0 and i<w-2: t=basis-1
                    elif i==0: t=basis-1 if toon==0 else basis
                    elif j==rij-2 or i==w-2: t=basis+1+toon
                    if (i,j) in ((0,0),(w-2,rij-2)): t=basis+2
                    if chip<.25 and (i,j) in ((w//2,3),(w//2+1,3),(w//2+1,4)): t+=1
                    if ch:
                        if xx-x0<ch: t-=1
                        if x1-xx<ch: t+=1 if x1-xx else 2
                    p(xx,yy,t)
            x+=w
        y-=rij
def dek(x0,x1,y0,y1,seed=0):
    """terrasvloer van boven: grote plavuizen, dikke lichte rand vooraan"""
    r=random.Random(seed); n=0; y=y1-3
    for yy in range(y0,y1+1):
        for xx in range(x0,x1+1): p(xx,yy,1)
    while y>y0:
        x=x0-r.randrange(12); 
        while x<x1:
            w=r.randrange(13,20); q=r.random()<.3
            for yy in range(max(y0,y-6),y):
                for xx in range(max(x0,x),min(x1,x+w-1)+1): p(xx,yy,2 if yy==y-1 or xx==x+w-1 else 0 if (yy==y-6 and q) or (q and xx==x) else 1)
            x+=w
        y-=6
    rh(x0,y0,x1,y0+1,3); rh(x0,y0+2,x1,y0+2,2)          # schaduw tegen de achtermuur
    rh(x0-1,y1-3,x1+1,y1-2,0); rh(x0-1,y1-1,x1+1,y1-1,2); rh(x0-1,y1,x1+1,y1,5)
    for x in range(x0+6,x1,17): p(x,y1-3,2); p(x,y1-2,2); p(x,y1-1,4)
    for y in range(y0,y1+1): p(x0-1,y,5); p(x1+1,y,5)
def terras(x0,x1,yd,yw,yb,basis=2,seed=0):
    """dek van yd tot yw, muur van yw tot yb"""
    stenen(x0,x1,yw+1,yb,basis,seed=seed); schaduw(x0,yw+1,x1,yw+2,2); schaduw(x0,yw+3,x1,yw+3,1)
    for y in range(yw+1,yb+1): p(x0-1,y,5); p(x1+1,y,5)
    dek(x0,x1,yd,yw,seed)
def mos(x,y,n,seed):
    r=random.Random(seed)
    for i in range(n):
        e=min(i,n-1-i); l=1+min(3,e//2)+r.randrange(0,2)+(2 if i%5==2 and e>2 else 0)
        for j in range(-2,l): k(x+i,y+j,8 if j<0 and e else 9 if j<l-1 else 13)
        if e>1 and i%3==0: k(x+i,y,8)
def ruine(x0,x1,yt,yb,D=9,raam=True,seed=3):
    """dakloos huisje van bovenaf: achtergevel, donkere binnenruimte, zijmuren op hun kop gezien, voorgevel"""
    c=(x0+x1)/2; hw=(x1-x0)/2; hd=yb-yt; e=yb-int(hd*.42)
    top=lambda x:yt+max(0,abs(x-c)-1.5)*(e-yt)/(hw-1.5)
    schaduw(x1+1,e-2,x1+6,yb,2,lambda x,y:y>e-D+(x-x1)*1.6); 
    for x in range(x0,x1+1):                                  # achtergevel, binnenkant
        for y in range(int(round(top(x)))-D,yb+1): p(x,y,4 if (y+D)%5 else 5)
        q=int(round(top(x)))-D; p(x,q-1,5); p(x,q,1); p(x,q+1,3)
    for y in range(e-D+3,yb): 
        for x in range(x0+3,x1-2): p(x,y,6)
        for i,t in enumerate((0,1,3)): p(x0+i,y,t)
        for i,t in enumerate((3,1,2)): p(x1-2+i,y,t)
        p(x0-1,y,5); p(x1+1,y,5)
    stenen(x0,x1,yt,yb,1,6,seed,lambda x,y:y>=round(top(x)),0,7,11)
    for x in range(x0,x1+1):
        q=int(round(top(x))); p(x,q-1,5) if q-1>e-D+3 or True else 0
        for i,t in enumerate((0,0,3)): p(x,q+i,t+(1 if x>c+1 and i<2 else 0))
        p(x,yb+1,5)
    for y in range(e,yb+1): p(x0-1,y,5); p(x1+1,y,5); p(x1,y,3); p(x0,y,0)
    if raam:
        m=int(c); yy=e-1; rh(m-1,yy,m+2,yy+5,6); rh(m-2,yy-1,m+3,yy-1,3); rh(m-2,yy+6,m+3,yy+6,0); rh(m-1,yy,m-1,yy+5,5)
def berg():
    """hoekige rotswand die per terras een trede verspringt: lichte bovenrand, verticale ribben (geen koepel)"""
    r=random.Random(11)
    # (links, rechts, top, onder) per trede, van achter naar voren
    for x0,x1,yt,yb in ((37,114,5,44),(22,129,33,74),(7,144,62,106)):
        x=x0
        while x<=x1:
            w=r.randrange(6,10); w=x1-x+1 if x1-x-w<5 else w; h=yt+r.choice((0,2,3,5)); don=1 if x>W*.6 else 0
            rand=(x==x0)*2 or (x+w-1>=x1)*3
            for y in range(h,yb+1):
                for i in range(w):
                    if (i==0 or i==w-1) and y==h: continue                   # afgeschuinde hoek
                    t=(1 if y<h+2 else 2) if y<h+4 else 3+don+(i>w*.6)       # bovenvlak, dan wand
                    if y==h+4: t=4+don
                    if y>h+4:
                        if i==0: t=3
                        if i==w-1: t=6
                        if (y-h+x*3)%13==0 and 0<i<w-1: t=5+don
                        if (y-h+x*3)%13==1 and 0<i<w-2: t=2+don
                    p(x+i,y,min(6,t))
            for i in range(1,w-1): p(x+i,h-1,6)
            for y in range(h,yb+1): (p(x-1,y,6) if x==x0 else 0,p(x+w,y,6) if x+w>x1 else 0)
            x+=w
def bouw(wakker,rots=True):
    A[:]=0
    if rots: berg()
    terras(45,106,16,30,42,2,4); ruine(48,69,13,26,8,False,5); ruine(82,103,13,26,8,False,8); mos(60,31,12,2)
    terras(31,120,42,57,71,2,9); ruine(35,57,35,53,9,True,6); 
    rh(94,45,113,47,0); rh(94,48,113,48,2); stenen(94,113,49,53,1,5,3,None,0,7,10); rh(93,45,93,53,5); rh(114,45,114,53,5); rh(93,54,114,54,5); rh(94,44,113,44,5); schaduw(115,48,118,54)
    mos(64,58,20,5)
    terras(16,135,71,88,106,2,14); ruine(20,45,60,83,11,True,12); ruine(106,131,60,83,11,True,21); mos(17,89,13,3); mos(118,89,16,8)
    terras(3,148,106,121,145,2,31); mos(5,122,21,6); mos(118,122,28,9); mos(40,122,6,1)
    # voorgebouw: schaduw naar rechts, plat dak van boven, dikke dakrand, muur met schuine zijden
    schaduw(103,96,111,145,1,lambda x,y:x<=103+min(8,(y-92)//2))
    stenen(48,103,94,145,1,8,17); 
    for y in range(94,146): p(47,y,6); p(104,y,6)
    dek(45,106,75,86,40); rh(44,86,107,87,0); stenen(44,107,88,93,1,6,23,None,4,12,17); rh(44,94,107,94,6); rh(43,84,43,94,6); rh(108,84,108,94,6); schaduw(48,95,103,97,2); schaduw(48,98,103,98,1); mos(78,88,19,7); mos(46,88,7,4)
    # deur = mond
    rh(65,117,86,145,7); rh(66,120,85,122,6)
    for x0,t in ((59,0),(87,1)):
        rh(x0,117,x0+5,145,t+1); rh(x0,117,x0+1,145,t); rh(x0+4,117,x0+5,145,t+3); rh(x0-1,117,x0-1,145,5); 
        for y in (126,136): rh(x0,y,x0+5,y,t+4); rh(x0,y+1,x0+3,y+1,t)
    rh(87,117,87,145,4); rh(54,109,97,110,0); rh(54,111,97,114,1); rh(54,115,97,115,3); rh(54,116,97,116,6); rh(53,109,53,116,6); rh(98,109,98,116,6); rh(54,108,97,108,5); rh(93,111,97,114,2)
    for x in (68,83): rh(x,111,x,114,3); 
    schaduw(59,117,64,119,2); schaduw(88,117,92,119,2); schaduw(99,111,101,118,1)
    # ogen: trapeziumnissen
    for x0 in (56,87):
        for j in range(10):
            q=1 if j<4 else 0; y=98+j
            for x in range(x0+q,x0+9-q):
                rand=x in(x0+q,x0+8-q)
                if j==0: p(x,y,6)
                elif not wakker: p(x,y,6 if rand or j==1 else 7)
                else: k(x,y,11 if rand or j in(1,9) else 10)
            p(x0+q-1,y,5); p(x0+9-q,y,3)
        rh(x0-1,97,x0+9,97,5); rh(x0-1,108,x0+9,108,0)
    # omtrek
    al=A>0; q=np.pad(al,1); 
    b=al&~(q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]); b[-1]=0; A[b&~np.isin(A,(8,9))]=1
    return A.copy()
if __name__=='__main__':
    P=pal(); U=D+'overworld/r6/'; H.UIT=U; T=[]
    for n,rots in (('A_rotswand',True),('B_zonder_rots',False)):
        u=[bouw(0,rots),bouw(1,rots)]; bewaar(u[0],P,n+'_slaapt'); bewaar(u[1],P,n+'_wakker'); print(n,len(np.unique(u[1]))-1,'kleuren')
        ims=[Image.fromarray(scene(z,P,deur=True).a).convert('RGB').resize((960,640),0) for z in u]; T.append(ims[1])
        fr=[ims[0]]; du=[1400]
        for i,d in ((1,120),(0,180),(1,90),(0,240)): fr.append(ims[i]); du.append(d)
        for i in range(8): fr.append(Image.fromarray(np.roll(np.array(ims[1]),[4,-4][i%2],1))); du.append(60)
        fr.append(ims[1]); du.append(1600); fr[0].save(U+n+'.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
    v=Image.new('RGB',(960*2+48,640+72),(32,30,48)); d=ImageDraw.Draw(v); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
    for i,(im,t) in enumerate(zip(T,('A. Hoekige rotswand','B. Zonder rots'))): v.paste(im,(16+i*976,56)); d.text((16+i*976,12),t,font=f,fill=(248,240,216))
    v.save(U+'huacasa_AB.png')
