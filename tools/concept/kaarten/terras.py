"""Testkaart 3: bewoonde terrassenstad rond een verzonken ronde kom. python3 tools/concept/kaarten/terras.py"""
from jungle import *
IN=hx('f8f0e0','d8ccb8','b0a098','807078','483c50'); GG=hx('f0e8a0','d0c870','a8a850','707840','404830'); TG=hx('fff8d8','e8d8b0','c8b090','987c70','584458'); AK=hx('d8a878','a87858','885848','603c40','382830')
STRO=hx('fff0b8','f8e8a0','e0c070','b89048','483028')
def hoog(m,n=2):
    """hoog vlak -> masker inclusief n rijen muur eronder"""
    o=m.copy()
    for d in range(1,n+1): o[d:]|=m[:-d]
    return o
def pmuur(c,x0,y0,w,h,R=IN,ch=6,plint=0):
    """muur van stapelstenen met schuine zijvlakken; textuur hangt aan de objectpositie, dus herhaalt per 32px"""
    for i in range(w):
        l=max(0,ch-i); r=max(0,i-(w-1-ch)); e=max(l,r); b=y0+h-1-e
        for y in range(y0,b+1):
            t=PIRCA[(y+e)%32,(x0+i)%32]; t=max(0,t-1) if l else min(4,t+1) if r else t
            if y<y0+5: t=min(4,t+1)
            c.p(x0+i,y,R[t])
        c.p(x0+i,b+1,R[4])
    c.r(x0-1,y0,x0-1,y0+h-ch,R[4]); c.r(x0+w,y0,x0+w,y0+h-ch,R[4])
def trapdeur(c,cx,yb,h,b0,b1,L,R=IN,vol=True,gat=None):
    """trapeziumdeur met zware latei"""
    for j in range(h):
        k=b0+(b1-b0)*j//h
        c.r(cx-k-4,yb-h+j,cx+k+4,yb-h+j,R[4]); c.r(cx-k-3,yb-h+j,cx-k-1,yb-h+j,R[0]); c.r(cx+k+1,yb-h+j,cx+k+3,yb-h+j,R[2]); c.r(cx-k,yb-h+j,cx+k,yb-h+j,gat or HOUT[4])
        if vol and j>2: c.r(cx-k+1,yb-h+j,cx+k-1,yb-h+j,L[2 if j<6 else 1]); c.p(cx,yb-h+j,L[3]); c.p(cx-k+1,yb-h+j,L[0] if j>5 else L[2])
    k=b0+6; c.r(cx-k-1,yb-h-7,cx+k+1,yb-h,R[4]); c.r(cx-k,yb-h-6,cx+k,yb-h-1,R[1]); c.r(cx-k,yb-h-6,cx+k,yb-h-5,R[0]); c.r(cx-k,yb-h-1,cx+k,yb-h-1,R[2])
    c.r(cx-b1-5,yb,cx+b1+5,yb+2,R[0]); c.r(cx-b1-5,yb+3,cx+b1+5,yb+3,R[2]); c.r(cx-b1-5,yb+4,cx+b1+5,yb+4,R[4])
def steenhuis(L=ROOD,R=RIET,T_=STRO,mart=False,W=72):
    H=80;c=C(W,H); m=W//2; pmuur(c,5,44,W-10,31); slag2(c,8,44,W-9,49,IN)
    if not mart:
        for x in (13,W-23): venster(c,x,55,9,9,L,True)
        trapdeur(c,m,74,20,6,8,L)
    else:
        ingang(c,m,74,10,17)
        for a in (9,W-21): c.r(a-1,63,a+12,74,HOUT[4]); c.r(a,66,a+11,73,PLANK[1]); c.r(a,69,a+11,69,HOUT[4]); [ (c.r(i,62,i+2,66,[ROOD,OKER,TURK][(i//4)%3][1]),c.p(i,62,WIT)) for i in range(a+1,a+11,4)]
    g=C(W,H); riet(g,7,3,W-14,16,T_,7,8,2); riet(g,2,17,W-4,29,R,4,8,0); g.outline(R[4]); c.at(g,0,0)
    for i in range(5,W-5): c.r(i,15,i,20,R[1] if i%8 else R[3]); c.p(i,14,R[4]); c.r(i,15,i,16,R[0]); c.p(i,21,R[4])
    for x in (12,W-13): c.r(x-2,13,x+2,22,L[4]); c.r(x-1,14,x+1,21,L[2]); c.r(x-1,14,x,16,L[0])
    if mart:
        c.r(m-20,24,m+20,41,HOUT[4]); c.r(m-19,25,m+19,40,HOUT[1]); c.r(m-19,25,m+19,26,HOUT[0]); c.r(m-17,28,m+17,38,KALK[1])
        F={'M':['10001','11011','10101','10001','10001','10001','10001'],'A':['01110','10001','10001','11111','10001','10001','10001'],'R':['11110','10001','10001','11110','10100','10010','10001'],'T':['11111','00100','00100','00100','00100','00100','00100']}
        for k,l in enumerate('MART'):
            for j,r in enumerate(F[l]):
                for i,b in enumerate(r): (b=='1') and c.p(m-13+k*7+i,30+j,BLW[3])
        for j in range(10):
            for x in range(6-j//3,W-6+j//3): q=(x//8)%2; f=j>6; c.p(x,46+j,(BLW[2] if f else BLW[1] if j>1 else BLW[0]) if q else (KALK[2] if f else WIT))
        c.r(6,45,W-7,45,BLW[4]); c.r(3,56,W-4,56,BLW[4])
    return c
def drakengym():
    """Dragon-gym: hal op een gestapelde voet, hoog rieten dak, twee torens en een drakenschild"""
    W,H=176,144;c=C(W,H); m=88
    pmuur(c,6,104,164,34,IN,8); c.r(8,88,167,103,IN[4])                        # voet met bovenvlak
    for y in range(89,104):
        for x in range(9,167): c.p(x,y,IN[max(0,INCATEX[y%32,x%32]-(1 if y<91 else 0))])
    c.r(6,102,169,104,IN[0]); c.r(6,105,169,105,IN[2])
    pmuur(c,30,62,116,34,IN,6); slag2(c,33,62,143,68,IN)                       # hal
    for x in (46,126): trapdeur(c,x,88,15,4,5,BLW,vol=False); 
    g=C(W,H); riet(g,34,4,108,28,STRO,12,8,3); riet(g,24,29,128,38,RIET,7,8,0); g.outline(RIET[4]); c.at(g,0,0)
    for i in range(30,146): c.r(i,26,i,32,RIET[1] if i%8 else RIET[3]); c.p(i,25,RIET[4]); c.r(i,26,i,27,RIET[0]); c.p(i,33,RIET[4])
    for x in (44,132): c.r(x-3,23,x+3,35,TURK[4]); c.r(x-2,24,x+2,34,TURK[2]); c.r(x-2,24,x-1,34,TURK[1])
    for x0 in (4,140):                                                         # torens
        slag2(c,x0+33,60,x0+37,100,IN); pmuur(c,x0,56,32,48,IN,6); c.r(x0-1,41,x0+32,56,IN[4]); c.r(x0,42,x0+31,55,IN[0]); c.r(x0+4,45,x0+27,52,IN[3]); c.r(x0+5,47,x0+26,52,IN[2])
        c.r(x0+9,60,x0+22,92,ROOD[4]); c.r(x0+10,61,x0+21,90,ROOD[2]); c.r(x0+10,61,x0+11,90,ROOD[1]); weave(c,x0+10,62,12); weave(c,x0+10,83,12)
        for i in range(x0+10,x0+22,3): c.r(i,91,i,93,GEEL)
        for y,x in ((70,16),(72,14),(74,16),(76,18),(78,16)): c.r(x0+x-1,y,x0+x+1,y+1,GEEL)
    gevel(c,m,[5,8,11,14,17,20,22,24,25,26,26],50,100,20,IN,RIET,IN)
    for y in range(-13,14):                                                    # drakenschild: ringvormige draak
        for x in range(-13,14):
            d=math.hypot(x,y); a=math.atan2(y,x)
            if d<=13.2:
                q=OKER[4] if d>12.2 else TURK[4]
                if 4.6<d<10.6 and not(-.9<a<-.25): q=OKER[4] if d<5.5 or d>9.7 else OKER[1] if x+y<0 else OKER[2]
                if 5.5<=d<=9.7 and -1.35<a<-.85 : q=OKER[0]
                c.p(m+x,69+y,q)
    c.r(m+4,59,m+8,63,OKER[1]); c.p(m+6,60,ROOD[2]); c.r(m-1,68,m+1,70,ROOD[1])
    trapdeur(c,m,103,18,9,11,TURK)
    for q in range(5): y=104+q*7; a,b=m-18-q,m+18+q; c.r(a-1,y-1,b+1,y+7,IN[4]); c.r(a,y,b,y+3,IN[0]); c.r(a,y+4,b,y+6,IN[2])
    for x in (m-28,m+24):
        c.r(x-2,96,x+7,139,IN[4]); c.r(x-1,97,x+6,102,IN[0]); c.r(x-1,103,x+6,138,IN[1]); c.r(x+4,103,x+6,138,IN[2]); [c.r(x-1,y,x+6,y,IN[3]) for y in (112,121,130)]
    return c
def gewas(s=0):
    """bedje van 1 cel: aardrug met planten"""
    c=C(16,16)
    for x in (1,9):
        for y in (4,12):
            c.r(x,y-2,x+5,y+1,BLAD[2]); c.r(x+1,y-3,x+4,y-1,BLAD[1]); c.p(x+1,y-3,BLAD[0]); c.r(x,y+2,x+5,y+2,BLAD[3]); 
            if s==1: c.p(x+2,y-3,ROZE[1]); c.p(x+4,y-1,WIT)
            if s==2: c.r(x+2,y-4,x+3,y-1,OKER[1]); c.p(x+2,y-4,OKER[0])
    return c
def goot(k,cel,W_=None):
    W_=W_ or hx('d8fff8','88e8e8','40c0d8','2890c0','285898'); m=rond(cel,3); k.zet((sh(m,2,0)|sh(m,-3,0)|sh(m,0,3)|sh(m,0,-3)|sh(m,2,2)|sh(m,-2,-2)|sh(m,2,-2)|sh(m,-2,2))&~m,IN[1]); k.zet((sh(m,-1,0)|sh(m,0,1)|sh(m,0,-1))&~m,IN[3]); k.water(m,W_,True,4); k.dicht|=cel; return m
def val(k,x0,x1,y0,h=34,W_=None):
    """waterval over een muur"""
    W_=W_ or hx('d8fff8','88e8e8','40c0d8','2890c0','285898')
    for x in range(x0,x1):
        u=x%8; s=[1,0,1,2,3,2,1,0][u]
        for y in range(y0-2,y0+h):
            w=(y+[0,5,3,6,1,4,2,7][u])%8; q=max(0,s-(w<3)); q=3 if x<x0+2 or x>=x1-2 else q; q=0 if y<y0+1 else q; k.g.p(x,y,WIT if q==0 else W_[q])
    for i in range((x1-x0)//5+2):
        cx=min(x0-2+i*5,x1-1); r=[4,3,5][i%3]
        for dy in range(-r,r+1):
            for dx in range(-r,r+1):
                if dx*dx+dy*dy<=r*r: k.g.p(cx+dx,y0+h-1+dy,WIT if dy<1 else W_[0])
def brug(k,x0,y0,x1,y1):
    """stenen platen over de goot"""
    X0,Y0,X1,Y1=x0*P-4,y0*P+2,(x1+1)*P+3,(y1+1)*P-7; g=k.g; g.r(X0-1,Y0-1,X1+1,Y1+6,IN[4])
    for x in range(X0,X1+1): g.r(x,Y0,x,Y1,IN[2 if (x-X0)%10==9 else 0 if (x-X0)%10==0 else 1]); g.r(x,Y1+1,x,Y1+5,IN[3 if (x-X0)%10==9 else 2])
    g.r(X0,Y0,X1,Y0+1,IN[0]); g.r(X0,Y1-1,X1,Y1,IN[0]); k.dicht[y0:y1+1,x0:x1+1]=False
def bouw():
    W,H=46,50; k=Kaart(W,H,'Terrassenstad'); WA=hx('d8fff8','88e8e8','40c0d8','2890c0','285898'); k.ramps=[GG,TG,AK,WA]; alles=np.ones((k.ph,k.pw),bool); k.gras(alles,GG,7,4)
    yy,xx=np.mgrid[0:H,0:W]; el=lambda cx,cy,a,b: ((xx+.5-cx)/a)**2+((yy+.5-cy)/b)**2<=1
    lijn=lambda t: np.array([[y<=t[x] for x in range(W)] for y in range(H)])
    B2=[17,17,17,17,16,16,15,15,14,14,14,14,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,14,14,14,14,15,15,16,16,17,17,17,17]
    B3=[8,8,8,8,8,8,7,7,6,6,5,5,3,3]+[-1]*18+[3,3,5,5,6,6,7,7,8,8,8,8,8,8]
    kom1=el(23,31,11,8.6); kom2=el(23,31.5,7.2,5.4)
    # paden eerst, muren eroverheen
    ring=el(23,30.5,13.4,11.4)&~kom1
    pad=ring|k.m((21,41,24,49),(4,41,41,43),(0,24,10,25),(36,24,45,25),(9,15,10,25),(35,15,36,25),(9,14,36,15),(3,10,10,11),(35,10,45,11),(8,6,9,14),(36,6,37,14),(9,10,36,11),(12,44,16,48) if 0 else (0,0,-1,-1))|(kom1&~kom2&k.m((21,20,24,32)))
    k.pad(pad&~lijn([b+0 for b in B2])|pad,TG,GG,'inca')
    G=GG
    def top_(tp,u,kleur=True): k.gras(tp&~pm,G,7,4); k.zet(tp&edge(tp,3)&~pm,G[0]); k.zet((sh(tp,0,1)|sh(tp,0,-1)|sh(tp,-1,0))&~u&~tp,G[4])
    pm=rond(pad)
    lo=np.zeros_like(kom1)
    for h_ in (hoog(~kom1),hoog(~(kom1&kom2))):                     # kom: twee ringen omlaag
        pass
    def ringmuur(gat):                                            # muur alleen aan de noordkant zichtbaar
        k_=~gat; k_=hoog(k_); u0=k.a.copy(); u,tp=k.klif(k_,IN,PIRCA,G,deksteen=True,vol=True); return u,tp
    akk=(kom1&~kom2); am=rond(akk); k.zet(rond(kom1),G[1]); 
    a0=k.a.copy(); u,tp=ringmuur(kom1); k.zet(sh(tp,-1,0)&~tp&~u,G[4])
    u2,tp2=ringmuur(kom2); k.zet(sh(tp2,-1,0)&~tp2&~u2,G[4])
    b=k.m((21,33,24,34)); goot(k,b)
    # water van de berg: goot langs de gym, val over muur 2, val in de kom
    goot(k,k.m((29,0,30,13))); 
    for h_ in (lijn(B2),lijn(B3)):
        u,tp=k.klif(h_,IN,PIRCA,G,deksteen=True); k.zet(tp&edge(tp,3)&~pm&~rond(k.m((29,0,30,13)),9),G[0]); k.zet((sh(tp,0,1)|sh(tp,0,-1))&~u&~tp,G[4])
    goot(k,k.m((29,14,30,17),(28,16,31,17))) ; val(k,29*P+1,31*P-1,12*P,34); brug(k,29,10,30,11); brug(k,29,14,30,15)
    val(k,29*P+1,31*P-1,23*P+0,30) if 0 else None
    k.stairs(9,13,2,IN); k.stairs(35,13,2,IN); k.stairs(8,5,2,IN); k.stairs(36,5,2,IN); k.stairs(18,13,2,IN) if 0 else None
    ty=[y for y in range(H) if k.dicht[y,22] and 18<y<33]; k._ty=ty
    ys=[ty[0]]+[ty[i] for i in range(1,len(ty)) if ty[i]!=ty[i-1]+1]
    for y in ys: k.stairs(22,y,2,IN)
    # gebouwen
    import gyms; k.zetob(gyms.gym('g_draak'),17,9,'gebouw',(11,5),dx=-8,deur=22)
    k.zetob(hoogland(),5,40,'gebouw',(6,4),dx=-4 if 0 else 0,deur=7); k.zetob(steenhuis(BLW,mart=True),35,40,'gebouw',(5,3),deur=37)
    for x,y,L in ((2,23,TURK),(39,23,ROOD),(2,35,OKER),(39,35,TURK),(3,9,ROOD),(38,9,BLW),(12,47,ROOD),(30,47,OKER),(1,47,BLW)):
        k.zetob(steenhuis(L),x,y,'gebouw',(5,3),dx=-4 if 0 else 0,deur=x+2)
    # akkers op de ringen
    for y in range(18,42):
        for x in range(W):
            if akk[y,x] and not k.dicht[y,x] and not k.bezet[y,x] and not k.m((21,18,24,42))[y,x] and akk[y-1:y+2,x-1:x+2].all() and y<38: k.zetob(gewas((y//2)%3),x,y,None); k.dicht[y,x]=True
            if kom2[y,x] and not k.dicht[y,x] and not k.bezet[y,x] and not k.m((20,18,25,42))[y,x] and kom2[y-1:y+2,x-1:x+2].all() and y<34: k.zetob(gewas(1),x,y,None); k.dicht[y,x]=True
    for x0,y0,x1,y1,s in ((2,27,6,28,2),(39,27,43,28,0),(12,16,17,17,0),(20,16,25,17,2),(16,46,18,47,1),(27,46,28,47,1),(1,20,1,22,0) if 0 else (12,5,14,7,1)):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if not(k.dicht[y,x] or k.bezet[y,x] or pad[y,x]): k.zetob(gewas(s),x,y,None); k.dicht[y,x]=True
    QU=hx('e8f0a0','b0c060','788c48','4c6440','2c3c38'); BM=[tree(1,None,R=QU),tree(2,None,R=QU)]
    for x,y in ((0,4),(13,3),(12,8),(34,3),(43,4),(0,13),(43,13),(13,18),(31,18) if 0 else (33,18),(0,28),(43,28),(8,30) if 0 else (7,28),(37,29),(11,42) if 0 else (16,44),(27,44),(19,48),(25,48),(42,46),(37,47),(7,48),(43,38),(0,38),(12,17)):
        if not k.bezet[y-1:y+1,x:x+2].any() and not pad[y-1:y+1,x:x+2].any(): k.zetob(BM[(x+y)%2],x,y,'rond',(2,1))
    r=random.Random(3)
    for y in range(1,H):
        for x in range(W):
            if not any(abs(x-a)<2 and 0<=y-b<2 for a,b in k.deuren) and not k.bezet[y,x] and not k.dicht[y,x] and not pad[y,x] and not kom1[y,x] and not k.trap[y,x] and r.random()<.055: k.zetob([bush(1),bush(2,MAG),bush(3,GEEL)][r.randrange(3)],x,y,None); k.dicht[y,x]=True
    for q in (('old_woman',12,24),('hiker',28,42),('expert_m',25,11),('little_girl',34,33),('man_2',18,31),('brendan/walking',22,44)): k.mensen(*q)
    return k
if __name__=='__main__': toon(bouw(),'terrassenstad',(22,44),((22,31),(22,10),(9,4),(37,4)))
