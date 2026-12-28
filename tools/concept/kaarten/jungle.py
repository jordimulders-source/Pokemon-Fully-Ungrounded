"""Testkaart 2: paaldorp boven de rivier in de jungle. python3 tools/concept/kaarten/jungle.py"""
from zout import *
JG=hx('b0e060','80c050','589848','387848','204840'); JW=hx('c0f0d0','70c8a8','409880','286870','184858'); JB=hx('b0e868','60b850','388848','205848','103038'); MODD=hx('e8c890','c09868','987050','704c40','402c38')
LICHT=hx('e8ffa0','c8f078','80d058','48a050','183c40')
def hut(R=BLAD,T_=LICHT,L=ROOD,W=88,mart=False):
    """woonhut op palen, zelfde bouw als Paalwoning r3, kleiner: rondom vloer, twee dakvlakken, trapje"""
    H=112;c=C(W,H); X0,X1=4,W-5; m=W//2
    for x in (9,W-16):
        c.r(x-1,84,x+7,107,HOUT[4]); c.r(x,84,x+6,106,HOUT[2]); c.r(x,84,x+1,106,HOUT[0]); c.r(x+2,84,x+3,106,HOUT[1]); c.r(x-1,96,x+7,98,RIET[2]); c.r(x-1,96,x+7,96,RIET[0]); c.r(x-1,99,x+7,99,HOUT[4])
    c.r(X0+3,86,X1-3,92,HOUT[4])
    for x in (9,W-16): c.r(x,92,x+1,106,HOUT[0])
    c.r(X0-1,50,X1+1,88,HOUT[4])
    for y in range(51,83):
        b,q=(y-51)//5,(y-51)%5
        for x in range(X0,X1+1): c.p(x,y,PLANK[2] if q==4 or (x+b*8)%32==0 else PLANK[0])
    c.r(X0,83,X1,83,PLANK[0])
    for x in range(X0,X1+1): c.r(x,84,x,87,PLANK[3] if x%16==15 else PLANK[2])
    x0,w=14,W-28; y0,h=48,26; ch=5
    for i in range(w):
        l=max(0,ch-i); r=max(0,i-(w-1-ch)); e=max(l,r); b=y0+h-1-e
        for y in range(y0,b+1): t=0 if l else 2 if r else 1; t+=((y-y0+e)%6==5)+(y<y0+4); c.p(x0+i,y,PLANK[min(3,t)])
        c.p(x0+i,b+1,HOUT[4])
    c.r(x0-1,y0,x0-1,y0+h-ch,HOUT[4]); c.r(x0+w,y0,x0+w,y0+h-ch,HOUT[4]); slag(c,x0+w+1,50,x0+w+5,72)
    if not mart:
        venster(c,21,56,9,9,L,True); venster(c,W-30,56,9,9,L,True)
    g=C(W,H); riet(g,8,4,W-16,16,T_,3,8,2); riet(g,7,18,W-14,30,R,1,8,3); g.outline(R[4]); c.at(g,0,0)
    for i in range(8,W-8): d=int(3*((i-m)/(m-8))**2); c.r(i,17+d,i,23+d,HOUT[4]); c.r(i,18+d,i,19+d,HOUT[0] if i%8 else HOUT[2]); c.r(i,20+d,i,22+d,HOUT[1] if i%8 else HOUT[3]); slag(c,i,24+d,i,25+d)
    if mart:
        c.r(m-20,24,m+20,41,HOUT[4]); c.r(m-19,25,m+19,40,HOUT[1]); c.r(m-19,25,m+19,26,HOUT[0]); c.r(m-17,28,m+17,38,KALK[1])
        F={'M':['10001','11011','10101','10001','10001','10001','10001'],'A':['01110','10001','10001','11111','10001','10001','10001'],'R':['11110','10001','10001','11110','10100','10010','10001'],'T':['11111','00100','00100','00100','00100','00100','00100']}
        for k,l in enumerate('MART'):
            for j,r in enumerate(F[l]):
                for i,b in enumerate(r): (b=='1') and c.p(m-13+k*7+i,30+j,BLW[3])
        for j in range(10):
            for x in range(12-j//3,W-12+j//3): q=(x//8)%2; f=j>6; c.p(x,48+j,(BLW[2] if f else BLW[1] if j>1 else BLW[0]) if q else (KALK[2] if f else WIT))
        c.r(12,47,W-13,47,BLW[4]); c.r(9,58,W-10,58,BLW[4])
        for a in (17,W-32):
            c.r(a-1,64,a+15,76,HOUT[4]); c.r(a,67,a+14,75,PLANK[1]); c.r(a,71,a+14,71,HOUT[4]); 
            for i in range(a+1,a+13,5): q=[ROOD,OKER,TURK][(i//5)%3]; c.r(i,63,i+3,67,q[1]); c.p(i,63,q[0]); c.r(i+3,66,i+3,67,q[3])
        ingang(c,m,75,10,17)
    else: huisdeur(c,m,75,L,21)
    for q in range(3):
        y=83+q*9; a,b=m-13-q,m+12+q; c.r(a-1,y-1,b+1,y+9,HOUT[4]); c.r(a,y,b,y+3,PLANK[0]); c.r(a,y+4,b,y+8,PLANK[3]); c.r(a,y+4,b,y+4,PLANK[2])
    for x in (X0-1,X1-2): c.r(x-1,54,x+3,81,HOUT[4]); c.r(x,55,x+1,80,PLANK[0]); c.r(x+2,55,x+2,80,PLANK[2])
    for a,b in ((X0-1,m-18),(m+17,X1+1)):
        c.r(a-1,75,b+1,79,HOUT[4]); c.r(a,76,b,77,PLANK[0]); c.r(a,78,b,78,PLANK[2])
        for x in list(range(a,b-3,8))+[b-2]: c.r(x-1,75,x+3,86,HOUT[4]); c.r(x,74,x+2,85,PLANK[0]); c.r(x+2,76,x+2,85,PLANK[2]); c.r(x-1,73,x+3,73,HOUT[4])
    return c
def maloca():
    """grote ronde gemeenschapshut: kegeldak van riet, van bovenaf gezien"""
    W,H=160,136; c=C(W,H); cx=80; rx,ry=76,30; yt,yb=12,84; r=random.Random(7); n=[r.random() for _ in range(400)]
    for x in range(cx-62,cx+63):                                 # ronde wand
        u=(x-cx)/62; b=int(yb+16+22*math.sqrt(1-u*u)*1.0); t=0 if u<-.75 else 1 if u<.35 else 2 if u<.8 else 3
        for y in range(yb-4,b+1): c.p(x,y,PLANK[4] if x%8==0 else PLANK[min(3,t+(y<b-15))])
        c.r(x,b-3,x,b-1,STEEN[min(3,t+(x%8==0))]); c.r(x,b,x,b,HOUT[4])
    for x in range(cx-rx,cx+rx+1):
        ys=None
        for y in range(yt-6,yb+ry+6):
            lo,hi=0.,1.02                                        # ring t waarvan de voorrand door (x,y) gaat
            if y<yt: continue
            for _ in range(9):
                t=(lo+hi)/2; k=rx*t; f=yt+(yb-yt)*t+(ry*t*math.sqrt(1-((x-cx)/k)**2) if k>abs(x-cx) else 1e9 if False else -1e9)
                if f<y: lo=t
                else: hi=t
            t=hi; k=max(1,rx*t); u=(x-cx)/k; f=yt+(yb-yt)*t+(ry*t*math.sqrt(1-u*u) if abs(u)<=1 else 0)
            if f-y>2.5: continue
            if t>1 or abs(u)>1: continue
            a=math.asin(max(-1,min(1,u))); s=int((a+1.6)*46*max(.35,t)); j=t*60+n[s%400]*2.2; q=j%10
            if t>.97-.03*n[(s*3)%400]: continue
            z=1 if n[(s*7+int(j//10)*13)%400]>.5 else 2
            if q>=8: z=3
            if q<1.2: z=0
            if a<-.75: z=max(0,z-1)
            if a>.55: z=min(3,z+1)
            if a>1.15: z=min(3,z+1)
            c.p(x,y,RIET[z])
    al=c.a[...,3]>0
    c.r(cx-7,6,cx+7,17,RIET[4]); c.r(cx-6,7,cx-1,16,RIET[0]); c.r(cx,7,cx+3,16,RIET[1]); c.r(cx+4,7,cx+6,16,RIET[2]); c.r(cx-9,12,cx+9,15,ROOD[4]); c.r(cx-8,13,cx+2,14,ROOD[1]); c.r(cx+3,13,cx+8,14,ROOD[2])
    c.outline(HOUT[4])
    gevel(c,cx,[3,5,7,9,11,13,15,17,18,18,18],78,122,22,PLANK,RIET,HOUT); weave(c,cx-15,94,31)
    c.r(cx-11,103,cx+11,122,HOUT[4]); c.r(cx-10,104,cx+10,122,HOUT[3]) ; c.r(cx-10,104,cx-3,122,ROOD[2]); c.r(cx+3,104,cx+10,122,ROOD[2]); c.r(cx-10,104,cx-8,122,ROOD[1]); c.r(cx+3,104,cx+4,122,ROOD[1]); c.r(cx-10,114,cx-3,115,GEEL); c.r(cx+3,114,cx+10,115,GEEL)
    c.r(cx-20,123,cx+20,125,STEEN[0]); c.r(cx-20,126,cx+20,127,STEEN[2]); c.r(cx-20,128,cx+20,128,STEEN[4]); return c
def reus(seed=3):
    """reuzenboom met plankwortels"""
    W,H=96,120; c=C(W,H); cx=48
    for y in range(62,116):
        k=9+int(max(0,(y-86)/30)**2*17)
        for x in range(cx-k,cx+k+1):
            u=(x-cx)/k; t=0 if u<-.7 else 1 if u<-.1 else 2 if u<.55 else 3; n=(x-cx)*9//max(9,k)
            if n%5==0 and y>74: t=min(4,t+1)
            c.p(x,y,HOUT[t])
    for x0,x1 in ((cx-19,cx-14),(cx-3,cx+3),(cx+13,cx+18)):
        for x in range(x0,x1+1): c.a[112:,x]=0
    c.outline(HOUT[4]); b=C(W,H); rr=random.Random(seed); pts=[]
    for n,rad in ((1,0),(6,13),(11,25),(17,36)):
        for i in range(n): a=2*math.pi*(i+rr.random()*.4)/n; pts.append((int(cx+rad*math.cos(a)),int(40+rad*.8*math.sin(a)),8 if rad<30 else 7))
    for x,y,r in sorted(pts,key=lambda p:-p[1]): clump(b,x,y,r,JB,rr)
    b.outline(JB[4]); c.at(b,0,0)
    for x,n in ((20,14),(30,20),(66,18),(77,12)):
        y0=int(np.flatnonzero(b.a[:,x,3])[-1])
        for j in range(n): c.p(x+(j//4)%2,y0+j,BLAD[2]); (j%4==1) and (c.p(x+1,y0+j,BLAD[1]),c.p(x-1,y0+j,BLAD[3]))
        c.r(x,y0+n,x+1,y0+n+1,MAG)
    return c
def lelie(d=24,bloem=False):
    """reuzenlelie met opstaande rand"""
    h=int(d*.72); c=C(d,h+3); cx,cy=d/2-.5,h/2-.5
    for y in range(h):
        for x in range(d):
            q=math.hypot((x-cx)/(d/2),(y-cy)/(h/2))
            if q<=1.02:
                u=math.atan2(y-cy,x-cx); t=1 if q<.72 else 0 if y<cy else 2
                if q<.72 and abs(math.sin(u*4))<.14: t=2
                c.p(x,y,LICHT[t] if q<.94 else ROZE[2] if y>cy else BLAD[3])
    if bloem: c.r(d//2-3,h//2-3,d//2+2,h//2,WIT); c.r(d//2-2,h//2-1,d//2+1,h//2+1,ROZE[1]); c.p(d//2,h//2-1,GEEL)
    return c
def kano():
    c=C(48,16)
    for x in range(48):
        u=(x-23.5)/23.5; a=int(3*u*u*1.6); 
        for y in range(4-a+3,8-a+3): c.p(x,y,HOUT[3] if abs(u)<.85 else HOUT[1])
        c.p(x,6-a,PLANK[0]); 
        for y in range(8-a+2,14-int(9*abs(u)**3)): c.p(x,y,HOUT[1 if u<-.3 else 2])
    for x in (14,30): c.r(x,6,x+3,9,PLANK[1])
    c.outline(HOUT[4]); return c
def varen(s=0):
    c=C(16,16)
    for a in (200,235,270,305,340):
        for i in range(8): x=8+math.cos(math.radians(a))*i; y=13+math.sin(math.radians(a))*i*1.1+i*i*.09; c.p(int(x),int(y),BLAD[1]); c.p(int(x),int(y)+1,BLAD[2]); (i%2) and c.p(int(x)+1,int(y)+1,BLAD[3])
    c.outline(BLAD[4]); return c
def paddo():
    c=C(16,16)
    for x,y,r in ((6,7,4),(12,10,3)):
        c.r(x-1,y,x,y+4,KALK[1]); c.p(x,y+4,KALK[3])
        for j in range(-r,1):
            for i in range(-r,r): 
                if (i+.5)**2+(j*1.2)**2<=r*r: c.p(x+i,y+j,ROOD[1 if i+j<0 else 2])
        c.p(x-2,y-2,WIT); c.p(x+1,y-1,WIT)
    c.outline(HOUT[4]); return c
def stukken(m):
    """losse groepen cellen (4 kanten) van een celmasker"""
    over=m.copy(); uit=[]
    while over.any():
        y,x=np.argwhere(over)[0]; st=[(y,x)]; over[y,x]=False; q=np.zeros_like(m)
        while st:
            y,x=st.pop(); q[y,x]=True
            for a,b in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                if 0<=a<m.shape[0] and 0<=b<m.shape[1] and over[a,b]: over[a,b]=False; st.append((a,b))
        uit.append(q)
    return uit
def bruggen(p,nat,klein=6):
    """nette bruggen uit een pad p over water nat: stompjes langs een oever vervallen (daar wordt het water land), de uiteinden lopen
    recht door tot het pad over de hele breedte op het land ligt. Geeft (brug, nat)."""
    nat=nat.copy(); brug=np.zeros_like(p)
    for q in stukken(p&nat):
        ys,xs=np.nonzero(q); h,b=np.ptp(ys)+1,np.ptp(xs)+1
        lang=sum(1 for d in ((1,0) if b>=h else (0,1),(-1,0) if b>=h else (0,-1)) if (nat&~p&(sh(q,*d))).sum()<max(h,b)*.35)
        if lang and max(h,b)<14: nat[q]=False; continue       # loopt langs de oever in plaats van eroverheen
        if len(ys)<=klein or min(h,b)==1 and len(ys)<8: nat[q]=False; continue
        q=q.copy()
        for _ in range(2):
            n=q.copy()
            for as_ in ((0,1) if h>=b else (1,0))[:1]:             # loopt hij omhoog, dan elke rij over de volle breedte van het pad (en andersom)
                n|=(sh(q,0,1)|sh(q,0,-1))&p if as_==0 else (sh(q,1,0)|sh(q,-1,0))&p
            q=n
        brug|=q
    for q in stukken(nat&~(p&~brug)):                                     # losse plasjes die van een gedempt stukje overblijven
        if q.sum()<12: nat[q]=False
    return brug,nat
def vlonder(k,cel):
    """loopvlonder uit een celmasker: één plankrichting per brug, lichte voorrand, palen in het water, leuning waar water naast ligt"""
    m=np.kron(cel,np.ones((P,P),bool)); xx,yy=k.xx,k.yy; g=k.g; onder=np.zeros_like(cel); onder[:-1]=cel[1:]; hor=np.zeros_like(m)
    for q in stukken(cel):
        ys,xs=np.nonzero(q); breed=np.mean([q[y].sum() for y in np.unique(ys)]); diep=np.mean([q[:,x].sum() for x in np.unique(xs)])
        if breed>diep: hor|=np.kron(q,np.ones((P,P),bool))         # meest zijwaarts: planken staan rechtop
    # schaduw en palen: alleen waar er echt water onder de rand ligt
    for y,x in zip(*np.nonzero(cel&~onder)):
        if y+1>=k.H: continue
        X,Y=x*P,(y+1)*P
        if not k.nat[min(k.ph-1,Y+8),X+8]: g.r(X,Y,X+15,Y+1,PLANK[3]); g.r(X,Y+2,X+15,Y+2,HOUT[4]); continue      # loopt uit op het land: alleen een drempel
        g.r(X,Y,X+15,Y+5,PLANK[2]); g.r(X,Y,X+15,Y,PLANK[1]); g.r(X,Y+5,X+15,Y+5,PLANK[3]); g.r(X,Y+6,X+15,Y+6,HOUT[4]); g.r(X+15,Y,X+15,Y+5,PLANK[3])
        for j in range(7,13): g.r(X,Y+j,X+15,Y+j,JW[4] if j<10 else JW[3])
        if x%2==0: g.r(X+5,Y+7,X+10,Y+15,HOUT[4]); g.r(X+6,Y+7,X+9,Y+14,HOUT[2]); g.r(X+6,Y+7,X+6,Y+14,HOUT[0])
    t=np.where(yy%8==7,2,np.where(yy%8==0,0,1)); t=np.where(hor,np.where(xx%8==7,2,np.where(xx%8==0,0,1)),t); 
    for i,q in enumerate((PLANK[0],PLANK[1],PLANK[3])): k.zet(m&(t==i),q)
    k.zet(m&~sh(m,1,0),HOUT[4]); k.zet(m&sh(m,1,0)&~sh(m,3,0),PLANK[0])
    for dx,sg in ((1,1),(-1,-1)):
        k.zet(m&~sh(m,0,dx),HOUT[4]); k.zet(m&sh(m,0,dx)&~sh(m,0,3*dx),PLANK[0] if dx>0 else PLANK[2]); k.zet(m&sh(m,0,3*dx)&~sh(m,0,4*dx),HOUT[4])
    k.dicht&=~cel; k.niv[cel]=0
def bosrand(k,cellen,bomen,seed=1):
    """dicht bos op een vast raster van 2 cellen breed: herhaalt, dus goedkoop"""
    for y in range(k.H):
        for x in range(0,k.W-1):
            if (x+y)%2==0 and cellen[y,x] and cellen[y,min(k.W-1,x+1)]:
                k.zetob(bomen[(y//2)%len(bomen)],x,y,None); k.dicht[y,x:x+2]=True; k.bezet[y,x:x+2]=True
def bouw():
    W,H=46,46; k=Kaart(W,H,'Paaldorp in de jungle'); k.ramps=[JG,JW,MODD]; alles=np.ones((k.ph,k.pw),bool); k.gras(alles,JG,7,4)
    pad=k.m((21,2,23,4),(20,3,23,6),(4,17,8,19),(0,18,5,20),(6,38,9,41),(8,40,12,43),(11,42,14,45),(36,38,40,40),(39,39,45,41),(33,6,37,9),(36,8,40,11)); k.pad(pad,MODD,JG,'aarde')
    # rivier met grillige oevers
    links=[14,14,13,13,12,11,11,10,10,9,9,8,8,8,8,9,9,9,9,8,8,7,7,6,6,6,6,6,7,7,8,8,9,9,10,10,10,10,11,11,12,12,13,14,15,16]; rechts=[19,19,19,20,24,28,31,32,32,33,34,35,36,37,37,37,38,38,38,38,38,37,37,38,39,39,39,39,38,38,37,37,36,36,35,35,35,34,34,33,33,33,32,32,31,31]
    riv=np.array([[links[y]<=x<=rechts[y] for x in range(W)] for y in range(H)]); eil=k.m((16,18,28,29),(18,17,26,30)); riv&=~eil; riv&=~k.m((20,0,24,5)); r2=k.m((38,24,45,26)); riv|=r2
    wm=rond(riv); mod=(sh(wm,4,0)|sh(wm,-3,0)|sh(wm,0,4)|sh(wm,0,-4)|sh(wm,3,3)|sh(wm,-2,-3)|sh(wm,3,-3))&~wm; k.zet(mod,MODD[1]); k.zet(mod&~(sh(wm,2,0)|sh(wm,0,2)|sh(wm,0,-2)|sh(wm,-1,0)),MODD[2]); k.water(wm,JW,True,6); k.dicht|=riv
    # vlonders: een lus rond het eiland met zijtakken
    v=k.m((9,17,16,18),(12,18,13,33),(12,32,24,33),(8,38,14,39),(13,33,14,39),(22,31,23,37),(22,36,36,37),(27,24,34,25),(33,13,34,36),(21,5,22,17),(14,12,22,13),(22,13,34,14),(33,9,34,14),(34,18,38,19)); v&=~(eil&~k.m((16,17,17,18),(27,24,28,25),(21,16,23,17),(22,29,23,31))); vlonder(k,v)
    k.pad(k.m((18,18,25,19),(21,17,23,24),(17,24,27,26),(21,26,24,30)),MODD,JG,'aarde') if 0 else k.pad(k.m((18,24,26,26),(17,18,18,25),(21,26,24,29),(25,24,26,25)),MODD,JG,'aarde')
    k.zetob(maloca(),17,24,'gebouw',(10,5),dx=8,dy=-8,deur=22)
    from centers3 import paal
    c_=afwerk(paal()); k.zetob(c_,24,12,None,(7,4),dx=0,dy=0,deur=27)
    k.zetob(hut(BLAD,LICHT,ROOD),14,11,None,(6,4),dx=-8,deur=16); k.zetob(hut(RIET,hx('fff0b8','f8e8a0','e0c070','b89048','483028'),TURK),14,31,None,(6,4),dx=0,deur=16)
    k.zetob(hut(RIET,hx('fff0b8','f8e8a0','e0c070','b89048','483028'),BLW,mart=True),27,35,None,(6,4),deur=29); k.zetob(hut(BLAD,LICHT,OKER),27,23,None,(6,4),dx=8,deur=30)
    k.zetob(hut(RIET,hx('fff0b8','f8e8a0','e0c070','b89048','483028'),ROOD),7,37,None,(6,4),dx=8,deur=10)
    for x,y in ((40,20),(3,14),(40,33),(2,27),(24,43),(40,6),(5,6)): 
        if riv[y,x:x+6].any(): k.dicht[y,x+2:x+4]=False; continue
        k.zetob(reus(),x,y,'rond',None); k.dicht[y-1:y+1,x+1:x+5]=True
    for i,(x,y,d) in enumerate(((9,22,24),(9,26,32),(31,28,32),(30,31,24),(25,39,32),(28,41,24),(18,40,24),(16,36,32),(28,17,24),(36,15,16),(12,9,24),(26,7,32),(29,9,24),(36,28,24),(35,22,16),(41,25,24),(19,36,16),(23,40,16))): 
        o=lelie(d,i%3==0); k.zetob(o,x,y,None)
    k.zetob(kano(),17,34,None,dy=8); k.zetob(kano(),30,38,None,dy=8); k.zetob(kano(),9,20,None)
    BM=[tree(3,None,R=JB),tree(4,None,R=JB),palm(1)][:2]
    vrij=~(riv|pad|v|k.bezet|eil); vr2=vrij.copy()
    for y in range(H):
        for x in range(W):
            if pad[max(0,y-1):y+3,max(0,x-1):x+3].any() or v[max(0,y-1):y+3,max(0,x-1):x+3].any() or riv[max(0,y-1):y+1,max(0,x-1):x+3].any(): vr2[y,x]=False
    vr2&=~k.m((36,20,45,23),(0,14,9,21)); bosrand(k,vr2,BM)
    r=random.Random(5); klein=[varen(),bush(1),bush(2,MAG),paddo(),varen()]
    for y in range(1,H):
        for x in range(W):
            if vrij[y,x] and not k.bezet[y,x] and not k.dicht[y,x] and r.random()<.17: o=klein[r.randrange(5)]; k.zetob(o,x,y,None); k.dicht[y,x]=True
            elif eil[y,x] and not v[y,x] and not k.bezet[y,x] and not k.dicht[y,x] and not k.m((17,18,18,25),(18,24,26,29))[y,x] and r.random()<.3: k.zetob(klein[r.randrange(4)],x,y,None); k.dicht[y,x]=True
    for q in (('old_woman',19,26),('little_boy',22,33),('fisherman',34,29),('man_3',13,24),('girl_2',28,37),('brendan/walking',22,15)): k.mensen(*q)
    return k
if __name__=='__main__': toon(bouw(),'paaldorp',(22,15),((37,10),(42,40),(1,19),(12,43),(22,1)))
