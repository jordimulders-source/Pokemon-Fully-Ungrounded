"""Proefkaart: discogrot. python3 tools/concept/kaarten/disco.py
Alle lichten zijn paletwissels: elke lichtkleur is een vaste plek in een palet; per stap krijgt die plek een andere kleur (palanim.bin). Er bewegen dus geen tegels.
Tekenen: ph() geeft een unieke plaatshouderkleur met een functie stap -> echte kleur; na het compileren zoeken we op waar die plekken terechtkwamen."""
from terras import *
import colorsys, json, os
U=os.environ.get('DISCO_UIT',REPO+'docs/concept/kaarten/disco/'); gba.PROEF=9000; STAPPEN,PER,BEAT=96,4,8        # 96 stappen van 4 frames = 6,4 s; tel = 32 frames (112 bpm)
RK=hx('b098d0','8068a8','5c4888','40306c','181030'); VL=hx('6860a0','484080','383070','2c2458','181030'); TP=hx('6c5898','281c48','302454','201638','181030'); MT=hx('f8f8f8','b8b8d8','8080a8','505078','181030')
# ---- plaatshouders
PH={}; _n=[0]
def ph(naam,f):
    if naam not in PH: i=_n[0]; _n[0]+=1; PH[naam]=((8+(i%5)*56,248-(i//25)*16,8+(i//5%5)*56),f)     # felle, verder ongebruikte kleuren
    return PH[naam][0]
def hsv(h,s=.75,v=1.): return np.array(colorsys.hsv_to_rgb(h%1,s,v))*255
def mix(a,b,t): return np.asarray(a,float)*(1-t)+np.asarray(b,float)*t
vlak=lambda k:np.array(k,float)
# lichtvlekken van de grote bal: 6 fases x 2 tinten, twee vlekken tegelijk onderweg
def vlek(p,z):
    """elke fase een eigen kleur (regenboog die langzaam doorschuift); nooit helemaal uit"""
    def f(s):
        d=(s/4-p)%3; w=.38+.62*max(0,1-min(d,3-d)/1.3); return mix(VL[1],hsv(p/6+s/STAPPEN,.5 if z else .85,1),w)
    return ph(('vlek',p,z),f)
def wand(z,t):
    if t==3: return RK[3]                             # donkerste tint is voor alle zones gelijk (paletruimte)
    return _wand(z,t)
def _wand(z,t):
    """gekleurd licht op rots: 6 zones, de regenboog loopt langs de wand"""
    def f(s): k=hsv(z/6-s/STAPPEN,.62,1); return mix(RK[t],k*(1.,.74,.5,.3)[t],.72)
    return ph(('wand',z,t),f)
def kristal(p,t):
    if t: return TP[0]                                # donkere kant van het kristal is vast (paletruimte)
    def f(s): w=.45+.55*max(0,np.cos(2*np.pi*(s/24-p/4))); return mix(TP[1],hsv(p/4+.08+s/STAPPEN,.8,1),w)
    return ph(('kristal',p,t),f)
def gloed(t):
    return ph(('gloed',t),lambda s:mix(VL[1],hsv(.85+s/STAPPEN,.7,1),((.62,.34)[t])*(.7+.3*np.cos(2*np.pi*s/BEAT))))
RAND=os.environ.get('RAND','D')                         # dansvloer: A gloed, B gelijk met de grond (vierkant), C podium, D verzonken in de rots
def vloer(g,t):
    def stand(b):
        q=(b//4)%3
        if RAND in 'CD':                                # g = kolom%4 + 4*(rij%2): zo passen twee rijen in één palet
            k,r=g%4,g//4
            if q==0: aan=(k+r+b)%2==0; h=(b//2)*.17+.85
            elif q==1: aan=True; h=(k*2+r-b)/8
            else: aan=(k+2*r+b)%4<2; h=.55+(k%2)*.33+(b//2)*.1
            return hsv(h,.72,1.) if aan else hsv(.7+(k-1.5)*.03,.62,.42)
        if q==0: aan=(g+b)%2==0; h=(b//2)*.17+.85
        elif q==1: aan=True; h=(g-b)/8
        else: aan=(g//2+b)%4<2; h=.55+(g//2%2)*.33+(b//2)*.1
        return hsv(h,.72,1.) if aan else hsv(.7+(g%4-1.5)*.03,.62,.42)
    def f(s):
        b,r=s//BEAT,s%BEAT; k=mix(stand((b-1)%12),stand(b),min(1,(r+1)/3)); return [mix(k,(255,255,255),.5),k,k*.72][t]
    return ph(('vloer',g,t),f)
def straal(g,t):
    H=(.88,.5,.13,.36)
    def f(s):
        x=(s/BEAT/2-g)%4; w=max(0,1-min(abs(x-.75),abs(x-4.75))/1.0)**.7; w=.4+.6*w; return mix(VL[1],hsv(H[g],.75,1),w*(.95,.72,.46)[t])
    return ph(('straal',g,t),f)
def lampje(g,t):
    H=(.95,.15)
    def f(s): x=(s/BEAT-g)%2; w=max(0,1-min(x,2-x)); return mix(hsv(H[g],.9,.8),hsv(H[g],.3,1),w)*(1 if t else .8)
    return ph(('lampje',g,t),f)
def facet(p,t):
    def f(s):
        n=3 if t else 6; d=(s/4-p)%n; d=min(d,n-d); w=max(0,1-d/1.4); h=.86+.12*np.sin(2*np.pi*s/STAPPEN)+.33*(p%3); h=p/6+s/STAPPEN; k=mix((96,96,144),hsv(h,.7,1),.7); k=mix(k,(255,255,255),w); return k*(1. if t==0 else .62)
    return ph(('facet',p,t),f)
# ---- objecten
def bal(d,ketting,seed=1):
    """spiegelbal: vlakjes langs lengte- en breedtegraden; de fase loopt met de lengtegraad mee, dus wisselen van palet = draaien"""
    H=d+ketting; W=(d+15)//16*16; c=C(W,H); m=W/2-.5; cy=ketting+d/2-.5; R=d/2-1; r=random.Random(seed); nb=max(5,round(d/6)); off=[r.randrange(6) for _ in range(nb+1)]
    for y in range(max(0,ketting-1)):
        c.p(int(m),y,MT[1] if y%4<2 else MT[3]); c.p(int(m)+1,y,MT[2] if y%4<2 else MT[4]); c.p(int(m)-1,y,MT[4]); c.p(int(m)+2,y,MT[4])
    for y in range(H):
        for x in range(W):
            u,v=(x-m)/R,(y-cy)/R; q=u*u+v*v
            if q>1: continue
            la=math.asin(v)/math.pi+.5; b=la*nb; i=int(b); k=max(.05,math.sqrt(1-v*v)); lo=math.asin(max(-1,min(1,u/k)))/math.pi+.5; n=max(3,round(nb*1.15*math.sin(math.pi*(i+.5)/nb))); l=lo*n; j=int(l)
            z=(-u*.6-v*.75)+math.sqrt(max(0,1-q))*.45
            if (b-i)*math.pi*R/nb*k**.3<1 or (l-j)*math.pi*R*k/n*max(.25,math.sqrt(1-(u/k)**2))<.95: c.p(x,y,MT[3])
            else: c.p(x,y,facet((j+off[i])%6,0) if z>.12 else facet((j+off[i])%3,1))
    c.outline(MT[4])
    if ketting: c.r(int(m)-3,ketting-3,int(m)+4,ketting+1,MT[4]); c.r(int(m)-2,ketting-2,int(m)+3,ketting,MT[2]); c.r(int(m)-2,ketting-2,int(m),ketting-1,MT[0])
    return c
def lamp(g,naar=1,omlaag=True):
    """schijnwerper op een statief"""
    c=C(16,32)
    for i in range(9): c.p(7-i//2,20+i,MT[3]); c.p(8+i//2,20+i,MT[3]); c.p(6-i//2,20+i,MT[4]); c.p(9+i//2,20+i,MT[4])
    c.r(7,18,8,29,MT[2]); c.r(6,18,6,29,MT[4]); c.r(9,18,9,29,MT[4])
    for y in range(-6,7):
        for x in range(-7,8):
            u=(x*.85+y*(.5 if omlaag else -.5)); v=(-x*(.5 if omlaag else -.5)+y*.85)
            if -5.5<u<5 and abs(v)<4+(u>1)*1.2:
                k=straal(g,0) if u>3 else MT[1] if v<-1.5 else MT[2] if v<2 else MT[3]; X=7+x if naar>0 else 8-x; c.p(X,13+y,k)
    c.outline(MT[4]); return c
# druipsteen: elke kolom is een stapel ongelijke bobbels (midden x, midden y, halve breedte, halve hoogte), van boven naar beneden
DRUIP=[(16,[(8,5,2.4,3.6),(7,10,3.6,4),(9,15,3.6,4.2),(7.5,21,5.2,4.8),(8.5,26,6.4,4)]),                       # krom en hoog
 (16,[(7,15,3.8,4),(9.5,20,4.6,4),(7.5,25.5,6.8,4.6)]),                                                       # stomp
 (32,[(20,14,2.8,4),(21,19,4,4.4),(20,25,6,4.6),(9,6,3,4.4),(10.5,12,4,4.6),(8.5,18,4.8,5),(10,25,7.4,5.2)]), # twee, aan de voet vergroeid
 (32,[(24,19,2.6,3.4),(24.5,25.5,5,4),(15,9,4.4,4.4),(13.5,14,4.6,4.6),(16,20,6,5),(14.5,25.5,8.4,4.8),(5,22,2.6,3.6),(5.5,26.5,4,3.2)]), # groepje
 (16,[(8,21,4,3.4),(6.5,26,5.6,4),(11.5,27,3.6,3)])]                                                          # lage bult
def stalag(s=0,z=0):
    W,B=DRUIP[s]; c=C(W,32); R=[wand(z,t) for t in range(4)]
    for n,(mx,my,a,b) in enumerate(B):
        for y in range(32):
            for x in range(W):
                u,v=(x-mx)/a,(y-my)/b; rand=.1*math.sin(y*1.9+n*2.3)
                if y<31 and abs(u)**2.2+abs(v)**(2.2 if v<0 else 3)<=1+rand:
                    l=u*.8+v*.55; c.p(x,y,R[0 if l<-.55 and u<.2 else 1 if l<.18 else 2 if l<.78 else 3])
        c.p(int(mx-a*.35),int(my+b*.35),R[0])                                                                 # natte glans
    c.outline(RK[4]); return c
def rots():
    c=C(16,16)
    for y in range(3,15):
        w=[3,5,6,6,7,7,7,7,7,7,6,6][y-3]
        for x in range(8-w,8+w): u=(x-8)/7+(y-9)/9; c.p(x,y,RK[0 if u<-.75 else 1 if u<.1 else 2 if u<.8 else 3])
    c.r(8,7,9,8,RK[2]); c.r(9,9,10,10,RK[3]); c.outline(RK[4]); return c
def grotwand():
    """ruwe rots: hoge, smalle brokken met lichtkant links en diepe naden"""
    q,_=voronoi(64,48,17,11,.62); R=np.roll; r=random.Random(5); b=np.array([r.choice((1,1,2)) for _ in range(17)])[q]; l=(R(q,1,1)!=q)|(R(q,1,0)!=q); d=(R(q,-1,1)!=q)|(R(q,-1,0)!=q); t=b.copy(); t[R(l,1,1)&~l]=np.maximum(0,b-1)[R(l,1,1)&~l]; t[l]=np.maximum(0,b-1)[l]; t[R(d,-1,1)|R(d,-2,1)]=np.minimum(3,b+1)[R(d,-1,1)|R(d,-2,1)]; t[d]=4; return t
WAND=grotwand()
def dansvloer(k,D,ran):
    """zelfde kijkhoek als de grot: tegels 16 breed en 12 diep, smalle voegen, geen opstaande randjes"""
    r=random.Random(12); m=rond(D,9)
    if RAND=='D':                                       # rots groeit grillig over de rand
        n=np.array([r.random() for _ in range(64)]); gol=lambda a,f:np.interp(a/f%64,np.arange(65),np.append(n,n[0])); X,Y=k.xx,k.yy
        b=np.pad(ran.astype(float),12,mode='edge')
        for ax in (0,1):
            cs=np.cumsum(np.insert(b,0,0,axis=ax),axis=ax); b=((cs[25:]-cs[:-25]) if ax==0 else (cs[:,25:]-cs[:,:-25]))/25
        m=b>.36+.34*gol(X*1.+Y*.6,7.)*gol(Y*1.+300-X*.3,9.)+.06*gol(X+Y*2.,3.)
    ruim=m.copy()                                       # stralen eindigen vlak voor de rand (anders te veel kleuren in één tegel)
    for q in range(18 if RAND=='C' else 9): ruim|=sh(ruim,1,0) if q>8 else sh(ruim,1,0)|sh(ruim,-1,0)|sh(ruim,0,1)|sh(ruim,0,-1)
    k.zet(ruim&~m,VL[1])
    rij=(k.yy//12); g=(k.xx//16)%4+4*(rij%2); i,j=k.xx%16,k.yy%12
    for q in range(8):
        w=m&(g==q); k.zet(w,vloer(q,1)); k.zet(w&(j==10),vloer(q,2)); k.zet(w&(((j==2)&(i>2)&(i<8))|((j==3)&(i>1)&(i<5))),vloer(q,0))
    k.zet(m&((i==15)|(j==11)),VL[4])
    buur=lambda a:sh(a,1,0)|sh(a,-1,0)|sh(a,0,1)|sh(a,0,-1)
    if RAND=='C':                                       # podium: 10 px hoge voorkant onder elke rand, licht in de voorkant
        u=m.copy()
        for d in range(1,11):
            nw=sh(m,d,0)&~u; u|=nw
            k.zet(nw,MT[3] if d<3 else VL[4] if d in (3,9,10) else MT[3])
            if 4<=d<=7:
                for q in range(4): k.zet(nw&(k.xx//16%4==q)&(i>2)&(i<13),vloer(q,1 if d<6 else 2))
        k.zet(m&~sh(m,0,1)|m&~sh(m,0,-1)|m&~sh(m,1,0),MT[3]); k.zet(buur(u)&~u,VL[4])
        for d in (1,2,3,4): k.zet(sh(u,d,3)&~u&~buur(u)&(k.a[...,:3]==np.array(VL[1])).all(2),VL[2])
    else:                                               # verzonken: aan de achterkant zie je de rotswand van de kuil, daaronder schaduw
        dep=np.zeros(m.shape,int); boven=np.zeros(m.shape,bool)
        for d in range(1,10): dep[(dep==0)&m&~sh(m,d,0)]=d
        for q in range(8): k.zet(m&(g==q)&(dep>6),vloer(q,2))
        for a,b_,c_ in ((1,4,3),(5,6,4)): k.zet(m&(dep>=a)&(dep<=b_),VL[c_])
        k.zet(m&(dep>1)&(dep<5)&((k.xx*5+k.xx//7)%11==0),VL[4]); k.zet(m&(~sh(m,0,1)|~sh(m,0,-1)),VL[4])
        uit=buur(m)&~m; k.zet(uit,VL[0]); k.zet(sh(m,1,0)&~m,VL[0]); k.zet(sh(m,2,0)&~m&~sh(m,1,0),VL[0])
def rijen(W,H,*blok):
    m=np.zeros((H,W),bool)
    for y0,rs in blok:
        for i,rij in enumerate(rs):
            for a,b in (rij if isinstance(rij,list) else [rij]): m[y0+i,a:b+1]=True
    return m
def bouw():
    W,H=41,46; k=Kaart(W,H,'Discogrot'); k.ramps=[VL,RK]; alles=np.ones((k.ph,k.pw),bool)
    O=rijen(W,H,(8,[(14,26),(11,29),(10,31),(9,31),[(3,6),(8,32)],[(2,6),(8,32)],[(2,7),(8,32)],(2,33),(2,33),[(3,6),(9,33)],[(3,6),(9,33)],[(9,32),(35,38)],[(9,31),(35,38)],(9,39),(9,39),[(9,32),(34,39)],[(9,31),(34,38)],[(10,30),(35,37)],[(10,14),(17,24),(26,30)]]),
        (27,[[(10,13),(27,30)],[(9,13),(27,30)],[(9,12),(26,30)],[(9,12),(26,29)],[(9,12),(26,29)],[(9,13),(26,29)],[(8,13),(25,30)],[(8,15),(23,31)],(7,31),(6,32),(6,32),(7,32),(8,31),(10,29),(11,20),(12,17),(13,16),(13,16),(13,16)]))
    wand_m=np.zeros_like(O)
    for y in range(H):
        for x in range(W):
            if not O[y,x]: wand_m[y,x]=any(y+q<H and O[y+q,x] and not O[y+1:y+q,x].any() for q in (1,2,3))
    wand_c=wand_m; T=~O&~wand_m; ko=np.vstack([T[:1]]*3+[T[:-3]])
    # vloer
    t=np.ones((32,32),int); r=random.Random(5)
    for x,y in ((3,5),(18,3),(11,13),(26,18),(5,21),(20,27)): t[y,x]=t[y,x+1]=0; t[y+1,x]=t[y+1,x+1]=t[y+1,x+2]=2
    for x,y in ((12,4),(27,10),(1,14),(18,20),(10,29)): t[y,x]=t[y,x+1]=2
    k.textuur(alles,t,VL)
    cx,cy=20.5*16,17.5*16; X,Y=k.xx+.5,k.yy+.5
    # stralen: van de lampen naar de dansvloer
    L=((9,13,0,1,1),(31,13,1,-1,1),(9,22,2,1,0),(31,22,3,-1,0))
    for lx,ly,g,ri,oml in L:
        px,py=lx*16+(13 if ri>0 else 3),ly*16+(2 if oml else -4); tx,ty=cx-ri*46,cy+(-10 if oml else 10); n=math.hypot(tx-px,ty-py); ux,uy=(tx-px)/n,(ty-py)/n; a=(X-px)*ux+(Y-py)*uy; b=np.abs(-(X-px)*uy+(Y-py)*ux); br=4+a*.24
        for d,z in (((1,2),(.55,0)) if RAND in 'CD' else ((1,2),(.72,1),(.4,0))): k.zet((a>0)&(b<br*d)&(a<n),straal(g,z))
    # dansvloer: elke steen 16x16, 8 groepen
    D=rijen(W,H,(13,[(18,24),(15,26),(14,27),(13,27),(13,28),(13,28),(14,27),(14,27),(16,25),(17,22)]))
    for x,y in ((21,13),(27,16),(13,17),(23,21),(17,20),(25,15),(19,22),(16,16)): D[y,x]=False
    for x,y in () if RAND in 'CD' else ((16,16),(25,15),(17,20)): k.zet((k.xx//16==x)&(k.yy//16==y),VL[2])     # kapotte tegels: kale grond
    if RAND=='C': D=rijen(W,H,(13,[(17,24),(15,26),(14,27),(13,28),(13,28),(13,28),(13,28),(14,27),(15,26),(17,24)]))
    if RAND=='D':
        for x,y in ((17,20),(25,15),(16,16)): D[y,x]=True
    ran=np.kron(D,np.ones((16,16),bool)); rr=ran.copy()
    for dy in (-2,-1,0,1,2,3,4):
        for dx in (-2,-1,0,1,2): rr|=sh(ran,dy,dx)
    g2=rr.copy(); g1=rr.copy()
    for q in range(12): g2|=sh(g2,1,0)|sh(g2,-1,0)|sh(g2,0,1)|sh(g2,0,-1); g1=g2.copy() if q==5 else g1
    kaal=(k.a[...,:3]==np.array(VL[1])).all(2); A_=RAND=='A'
    if A_: k.zet(g2&kaal,gloed(1)); k.zet(g1&kaal,gloed(0))
    if RAND in 'CD': dansvloer(k,D,ran)
    else:
        if not A_:                                            # gelijk met de grond: smalle voeg, geen dikke onderrand
            rr=ran.copy()
            for q in ((1,0),(-1,0),(0,1),(0,-1)): rr|=sh(ran,*q)
            k.zet((sh(rr,1,0)|sh(rr,-1,0)|sh(rr,0,1)|sh(rr,0,-1))&~rr,VL[0]); k.zet(rr&~ran,MT[4])
        if A_: k.zet(rr&~ran,MT[4]); k.zet(sh(ran,1,0)&~ran,MT[2]); k.zet((sh(ran,-1,0)|sh(ran,0,1)|sh(ran,0,-1))&~ran,MT[3])
        for y in range(H):
            for x in range(W):
                if D[y,x]:
                    g=(x+3*y)%8; a,b=x*16,y*16; q=lambda i,j,I,J,c_:k.g.r(a+i,b+j,a+I,b+J,c_)
                    q(0,0,15,15,MT[4]); q(1,1,14,14,vloer(g,1)); q(1,1,14,1,vloer(g,0)); q(1,1,1,14,vloer(g,0)); q(2,14,14,14,vloer(g,2)); q(14,2,14,14,vloer(g,2)); q(3,3,6,3,vloer(g,0)); q(3,4,3,5,vloer(g,0)); q(11,12,12,12,vloer(g,2)); q(12,11,12,11,vloer(g,2))
    # lichtvlekken in ringen om de dansvloer, op het 8px-raster
    def st(p,h=8):
        o=C(16,8)
        for j in range(8):
            for i in range(16):
                q=((i-7.5)/7.6)**2+((j-3.5)/3.9)**2
                if q<=1: o.p(i,j,vlek(p,1 if q<.38 else 0))
        return o
    ST=[st(p) for p in range(6)]; ballen=((cx,cy),(4.5*16,18*16),(37*16,22*16),(17*16,37.5*16)); legvol=k.vulop
    def strooi():
        """los gestrooid over alle vrije grond (ook de gangen): afstand wisselt van 16 tot 60 px, geen kale plekken; de fase draait om de dichtstbijzijnde bal"""
        vrij_=(k.a[...,:3]==np.array(VL[1])).all(2)
        for vb,x,y,o,sc in k.ob:
            a,b=max(0,-y),max(0,-x); q=o.a[a:,b:,3]>0; r_=vrij_[max(0,y):y+o.h,max(0,x):x+o.w]; r_&=~q[:r_.shape[0],:r_.shape[1]]
        kan=[(x,y) for y in range(0,k.ph-8,8) for x in range(0,k.pw-16,8) if vrij_[y:y+8,x:x+16].all()]; r=random.Random(23); r.shuffle(kan); K=np.array(kan,float)
        n=np.array([[r.random() for _ in range(14)] for _ in range(14)])               # dichtheid golft: hier dicht op elkaar, daar ruimer
        def ruimte(x,y): a,b=x/88,y/72; i,j=int(a)%13,int(b)%13; u,w=a%1,b%1; q=(n[j,i]*(1-u)+n[j,i+1]*u)*(1-w)+(n[j+1,i]*(1-u)+n[j+1,i+1]*u)*w; return 20+min(1,max(0,(q-.22)/.56))*34
        ligt=[]; alle_=np.array([ruimte(*q) for q in kan])*np.array([r.uniform(.8,1.2) for _ in kan]); open_=np.ones(len(kan),bool)
        for m_ in range(len(kan)):
            if not open_[m_]: continue
            x,y=kan[m_]; ligt.append((x,y)); open_&=((K-[x,y])**2*[1,2.2]).sum(1)>=alle_**2; open_[m_]=False
        # kleur: buren nooit dezelfde fase (Jordi: "niet dat er 4 in dezelfde kleur naast of onder elkaar zitten")
        L=np.array(ligt,float); af=np.sqrt(((L[:,None]-L[None])**2*[1,1.5]).sum(2)); np.fill_diagonal(af,1e9); G=1/af**3; G[af>110]=0
        N=len(L); fase=np.array([r.randrange(6) for _ in range(N)])
        for _ in range(60):
            oud=fase.copy()
            for a in r.sample(range(N),N):
                kost=[G[a][fase==q].sum()+1e-7*(fase==q).sum() for q in range(6)]; fase[a]=int(np.argmin(kost))
            if (oud==fase).all(): break
        gelijk=np.where(fase[:,None]==fase[None],af,1e9).min(1); buur6=np.argsort(af,1)[:,:4]
        print('  vlekken',N,'per fase',np.bincount(fase,minlength=6).tolist(),'| kleinste afstand zelfde kleur %.0f px'%gelijk.min(),'| dichtstbijzijnde buur zelfde kleur:',int((fase[buur6[:,0]]==fase).sum()),'| van de 4 naaste buren zelfde kleur, max:',int((fase[buur6]==fase[:,None]).sum(1).max()))
        for (x,y),p in zip(ligt,fase): k.motief.insert(0,(VL[1],ST[int(p)],[(x,y)]))
        legvol()
    k.vulop=strooi
    # rots
    tt=np.ones((32,32),int)
    for x,y,n in ((2,3,5),(17,6,6),(9,17,4),(25,21,5),(3,27,3)):
        for i in range(n): tt[y+(i>n//2),x+i]=2; tt[y+1+(i>n//2),x+i]=3
    tm=rond(np.vstack([ko[3:],np.repeat(ko[-1:],3,0)])); k.textuur(tm,tt,TP); k.klif(ko,RK,WAND,TP,h=48,gras=False,vol=True); tb=tm&(k.yy<k.ph-80); k.zet(tb&edge(tm,3),TP[0]); k.zet(tb&edge(tm,1),RK[0])
    on=rond(T)&(k.yy>=k.ph-80); k.textuur(on,tt,TP); rT=rond(T); k.zet(on&edge(rT,3),TP[0]); k.zet(on&edge(rT,1),RK[0]); tm|=on       # klif() ziet onder de kaart geen rots meer
    k.dicht=~O; k.niv[:]=0
    zone=(k.xx//16)%6; kk=k.a[...,:3].copy(); muur=np.kron(wand_c,np.ones((16,16),bool)); muur|=sh(muur,-8,0); muur&=~tm
    for t in range(4):
        for z in range(6): k.zet(muur&(zone==z)&(kk==np.array(RK[t])).all(2),wand(z,t))
    KR=[]
    for p in range(4):
        o=C(8,8); o.r(3,1,4,6,kristal(p,0)); o.r(2,3,5,5,kristal(p,0)); o.r(4,2,4,6,kristal(p,1)); o.p(5,4,kristal(p,1)); KR.append(o)
    r=random.Random(21)
    for i in range(420): k.motief.append((TP[1],KR[i%4],[(r.randrange(k.pw//8)*8,r.randrange(k.ph//8)*8)]))
    # lampjesslinger langs de achterwanden: vast patroon van 32 px, volgt de rand van de rots
    for x in range(k.pw):
        ys=np.flatnonzero(tm[:-1,x]&~tm[1:,x])
        for y0 in ys:
            if y0+48>=k.ph or tm[y0+1:y0+44,x].any(): continue
            u=x%16; y=y0+9+int(5*(1-((u-7.5)/7.5)**2))
            if (k.a[y,x,:3]==np.array(TP[0])).all(): continue
            k.zet((k.yy==y)&(k.xx==x),RK[4])
    for x in range(3,k.pw,16):
        for dx in (0,8):
            X0=x+dx; g=(X0//8)%2
            ys=np.flatnonzero(tm[:-1,min(X0,k.pw-1)]&~tm[1:,min(X0,k.pw-1)])
            for y0 in ys:
                if y0+48>=k.ph or X0+4>=k.pw or tm[y0+1:y0+44,X0:X0+4].any(): continue
                y=y0+10+int(5*(1-((X0%16+1-7.5)/7.5)**2))
                k.g.r(X0-1,y,X0+3,y+5,RK[4]); k.g.r(X0,y+1,X0+2,y+4,lampje(g,1))
    # ballen
    def schaduw(x,y,a,b): m=((X-x)/a)**2+((Y-y)/b)**2<=1; k.donker(m,1)
    schaduw(cx,11*16-2,24,7); k.zetob(bal(64,16),18,9,None,dx=8,dy=0,voor=9999); 
    for x,y in ((4,13),(36,20),(17,34)): 
        schaduw(x*16+8,y*16+30,10,4); k.zetob(bal(32,10,x),x-1,y,None,dx=8,dy=0,voor=9998)
    # lampen en stenen
    for lx,ly,g,ri,oml in L: k.zetob(lamp(g,ri,bool(oml)),lx,ly,None,(1,1))
    for s,x,y in ((2,11,10),(3,28,10),(0,8,17),(1,32,19),(3,16,26),(2,23,26),(4,3,18),(0,38,24),(3,8,37),(2,30,37),(0,11,40),(4,26,40),(1,2,14),(4,35,24),(4,20,38)): k.zetob(stalag(s,(x*3+y)%6),x,y,None,(DRUIP[s][0]//16,1))
    for x,y in ((14,9),(30,24),(11,25),(39,21),(6,18),(22,40),(24,35),(30,33),(9,29)): k.zetob(rots(),x,y,None,(1,1))
    k.D=D; k.mensen('brendan/walking',15,42); return k
def animatie(uit):
    """zoekt de plaatshouders op in de paletten en schrijft alle stappen; geeft lijst van veranderende paletten"""
    P=np.array([[list(map(int,c.split(','))) for c in l.split()] for l in open(f'{uit}/paletten.pal')]); A=np.repeat(P[None],STAPPEN,0); kwijt=[]
    for n,(kl,f) in PH.items():
        w=np.argwhere((P==np.array(kl)).all(2))
        if len(w)==0: kwijt.append(n)
        for s in range(STAPPEN):
            v=np.clip(np.round(f(s)),0,255).astype(int)&0xF8
            for p,i in w: A[s,p,i]=v
    ver=[p for p in range(len(P)) if (A[:,p]!=A[:1,p]).any()]; print('  verdwenen plaatshouders:',kwijt or 'geen','| bewegende paletten',ver)
    B=A[:,ver]>>3; (B[...,0]|B[...,1]<<5|B[...,2]<<10).astype('<u2').tofile(uit+'/palanim.bin'); json.dump(dict(paletten=ver,stappen=STAPPEN,frames=PER),open(uit+'/palanim.json','w')); print('  paletanimatie %.1f KB'%(os.path.getsize(uit+'/palanim.bin')/1024))
    open(uit+'/paletten.pal','w').write('\n'.join(' '.join('%d,%d,%d'%tuple(c) for c in p) for p in A[0])); return A
if __name__=='__main__':
    k=bouw(); assert len({v[0] for v in PH.values()})==len(PH); uit=U+'data/discogrot'; v,r=k.klaar(uit); assert r['afwijkend']==0,'paletten passen niet exact: lichten krijgen verkeerde kleuren'; A=animatie(uit); z=k.bereik((15,45))
    print('  bereikbaar:',{n:p in z for n,p in dict(dansvloer=(20,17),links=(4,17),rechts=(36,22),gang_l=(11,30),gang_r=(28,30)).items()})
    k.D.astype(np.uint8).tofile(uit+'/dans.bin')
    F=[]
    for s in range(0,STAPPEN,2):
        open(uit+'/_p','w'); q=A[s]; naar=uit+'/paletten.pal'; open(naar,'w').write('\n'.join(' '.join('%d,%d,%d'%tuple(c) for c in p) for p in q)); F.append(gba.render(uit)[0])
    os.remove(uit+'/_p'); open(naar,'w').write('\n'.join(' '.join('%d,%d,%d'%tuple(c) for c in p) for p in A[0]))
    Image.fromarray(F[6]).resize((k.pw*2,k.ph*2),0).save(U+'discogrot.png')
    W=os.environ.get('WERK')
    if W:
        for i,f in enumerate(F): Image.fromarray(f).save(f'{W}/f{i:03d}.png')
