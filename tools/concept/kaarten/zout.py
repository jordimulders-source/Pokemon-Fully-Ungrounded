"""Testkaart 1: spoordorp op de zoutvlakte. python3 tools/concept/kaarten/zout.py"""
from veld import *
Z=hx('ffffff','f0f0f8','d8e0f0','b0b8d8','606890'); LUCHT=hx('ffffff','d0f0ff','a8d8f8','80b8e8','5080b8'); ROZEW=hx('fff0f0','f8d0d8','f0a8b8','d07898','804068')
def rails_h(k,x0,x1,y):
    """spoor langs een rij cellen (px-coördinaten)"""
    g=k.g
    for x in range(x0,x1+1):
        q=x%8
        if q<5:
            for j in range(1,15): g.p(x,y+j,HOUT[4] if j in(1,14) or q==4 else HOUT[1] if j<4 else HOUT[2])
        for r in (4,10): g.p(x,y+r-1,IJZER[4]); g.p(x,y+r,IJZER[0]); g.p(x,y+r+1,IJZER[2]); g.p(x,y+r+2,IJZER[4])
def rails_v(k,x,y0,y1):
    g=k.g
    for y in range(y0,y1+1):
        q=y%8
        if q<5:
            for j in range(-1,17): g.p(x+j,y,HOUT[4] if j in(-1,16) or q==4 else HOUT[1] if q<2 else HOUT[2])
        for r in (2,11): g.p(x+r-1,y,IJZER[4]); g.p(x+r,y,IJZER[0]); g.p(x+r+1,y,IJZER[2]); g.p(x+r+2,y,IJZER[4])
def boogspoor(k,cx,cy,R,a0,a1):
    """bocht: dwarsliggers en rails langs een cirkel"""
    g=k.g; n=int(abs(a1-a0)*R/8)
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for t in np.arange(-8,8.5,.5):
            for s in np.arange(-2.5,2.6,.5):
                x=cx+(R+t)*math.cos(a)-s*math.sin(a); y=cy+(R+t)*math.sin(a)+s*math.cos(a); g.p(int(round(x)),int(round(y)),HOUT[4] if abs(t)>7 or abs(s)>2 else HOUT[2] if s>-.6 else HOUT[1])
    for t in (-4.5,4.5):
        for dy,c_ in ((-1,4),(2,4),(1,2),(0,0)):
            for i in range(int(R*3*abs(a1-a0))): a=a0+(a1-a0)*i/(R*3*abs(a1-a0)); g.p(int(round(cx+(R+t)*math.cos(a)))+(1 if c_==2 and abs(math.cos(a))>.7 else 0),int(round(cy+(R+t)*math.sin(a)))+(dy if abs(math.cos(a))<.8 else 0),IJZER[c_])
def huisdeur(c,cx,yb,L,h=21):
    c.r(cx-8,yb-h-1,cx+8,yb,HOUT[4]); c.r(cx-7,yb-h,cx+7,yb,HOUT[0]); c.r(cx-5,yb-h+2,cx+5,yb,L[4]); c.r(cx-4,yb-h+3,cx+4,yb,L[1]); c.r(cx+2,yb-h+3,cx+4,yb,L[2]); c.r(cx-4,yb-h+3,cx+4,yb-h+4,L[3])
    c.r(cx-3,yb-h+6,cx+3,yb-h+11,GLAS[4]); c.r(cx-2,yb-h+7,cx+2,yb-h+10,GLAS[2]); c.r(cx-2,yb-h+7,cx-1,yb-h+8,GLAS[0]); c.r(cx+2,yb-6,cx+3,yb-5,GEEL)
def zijwagon(R,D=IJZER,W=96,L=TURK,soort='huis',seed=0):
    """wagon van opzij en van boven: tondak, bak met schuine koppen, draaistellen; staat op een spoor in de grondlaag"""
    H=88; c=C(W,H); rr=random.Random(seed); m=W//2
    c.r(8,66,W-9,76,IJZER[4])
    for x in (16,29,W-30,W-17):
        for y in range(-7,8):
            for i in range(-7,8):
                d=math.hypot(i,y)
                if d<=7.4: c.p(x+i,74+y,IJZER[4] if d>6.4 else IJZER[0] if d>5 and i+y<0 else IJZER[2] if d>4.6 else IJZER[4] if d>1.8 and i and y else IJZER[1])
    for x in range(4,W-4):
        l=x<11; r=x>W-12; e=(11-x)//2 if l else (x-W+12)//2 if r else 0
        for y in range(36,68-e):
            t=0 if l else 3 if r else 2 if x%8==0 else 0 if x%8==1 else 1; q=R[t]
            if 55<=y<60: q=KALK[0 if l else 3 if r else 1] if y<59 else KALK[3]
            if y>=63-e: q=IJZER[0 if y==63-e else 2 if y<66-e else 3]
            c.p(x,y,q)
        c.p(x,68-e,IJZER[4])
    for x in (11,W-12): c.r(x,36,x,67,R[4])
    c.r(3,36,3,64,R[4]); c.r(W-4,36,W-4,64,R[4])
    for i in range(W-4):
        n=(i-(W-5)/2)/((W-4)/2); top=6+int(4*n**6)
        for y in range(top,36):
            v=(y-top)/(35-top); t=1 if v<.18 else 0 if v<.42 else 1 if v<.68 else 2 if v<.88 else 3
            if (i+2)%16 in(0,1): t=min(3,t+1)
            if i>W-14: t=min(3,t+1)
            c.p(2+i,y,D[t])
        c.p(2+i,top-1,D[4]); c.r(2+i,33,2+i,34,D[1]); c.r(2+i,35,2+i,36,D[4])
    c.r(1,8,1,36,D[4]); c.r(W-2,8,W-2,36,D[4]); slag(c,5,37,W-6,40)
    if soort=='center':
        for x in (22,W-23): slag(c,x+6,8,x+10,18); c.r(x-6,2,x+6,16,IJZER[4]); c.r(x-5,3,x+5,8,IJZER[0]); c.r(x-5,9,x+5,15,IJZER[2]); c.r(x-4,11,x+4,11,IJZER[4]); c.r(x-4,13,x+4,13,IJZER[4])
        for x in (14,27,W-37,W-24): venster(c,x,43,10,9,HOUT,False)
        bol(c,m,19,10); scherm(c,m-15,m+15,34,6,5); ingang(c,m,68,11,20)
        for q in range(2): y=69+q*7; a,b=m-18-q*2,m+18+q*2; c.r(a-1,y,b+1,y+8,HOUT[4]); c.r(a,y,b,y+3,PLANK[0]); c.r(a,y+4,b,y+6,PLANK[2])
    elif soort=='huis' and W==112:                              # deelt ramen, wielen, dak en treden met het Center
        for x in (14,27,W-37,W-24): venster(c,x,43,10,9,HOUT,False)
        huisdeur(c,m,67,L)
        for q in range(2): y=69+q*7; a,b=m-18-q*2,m+18+q*2; c.r(a-1,y,b+1,y+8,HOUT[4]); c.r(a,y,b,y+3,PLANK[0]); c.r(a,y+4,b,y+6,PLANK[2])
        for y in range(28,38):
            for x in range(m-12,m+12): c.p(x,y,(L[1] if ((x-m+60)//4)%2 else KALK[0]) if y<34 else (L[2] if ((x-m+60)//4)%2 else KALK[2]))
        c.r(m-12,27,m+11,27,L[4]); c.r(m-13,28,m-13,37,L[4]); c.r(m+12,28,m+12,37,L[4]); c.r(m-12,38,m+11,38,L[4])
    elif soort=='huis':
        dx=m if seed%2 else 28                                 # deur
        for x in ([14,W-26] if seed%2 else [W-44,W-26]): venster(c,x,44,12,9,L,True)
        huisdeur(c,dx,66,L); x=W-24 if seed%2 else 60
        c.r(x-5,0,x+5,15,STEEN[4]); c.r(x-4,1,x+4,5,STEEN[0]); c.r(x-4,6,x+1,14,STEEN[1]); c.r(x+2,6,x+4,14,STEEN[3]); c.r(x-2,2,x+2,3,STEEN[4]); slag(c,x+6,8,x+9,16)
        a,b=dx-10,dx+10
        for q in range(2): y=68+q*7; c.r(a-1-q,y,b+1+q,y+8,HOUT[4]); c.r(a-q,y,b+q,y+3,PLANK[0]); c.r(a-q,y+4,b+q,y+6,PLANK[2])
        for y in range(28,38):                                 # luifeltje
            for x in range(dx-11,dx+12): c.p(x,y,(L[1] if ((x-dx+60)//4)%2 else KALK[0]) if y<34 else (L[2] if ((x-dx+60)//4)%2 else KALK[2]))
        c.r(dx-11,27,dx+11,27,L[4]); c.r(dx-12,28,dx-12,37,L[4]); c.r(dx+12,28,dx+12,37,L[4]); c.r(dx-11,38,dx+11,38,L[4])
    return c
def martwagon():
    """goederenwagon met opengeslagen zijwand als winkel"""
    c=zijwagon(BLW,W=112,soort='leeg'); 
    c.r(35,10,77,27,HOUT[4]); c.r(36,11,76,26,HOUT[1]); c.r(36,11,76,12,HOUT[0]); c.r(38,14,74,24,KALK[1])
    F={'M':['10001','11011','10101','10001','10001','10001','10001'],'A':['01110','10001','10001','11111','10001','10001','10001'],'R':['11110','10001','10001','11110','10100','10010','10001'],'T':['11111','00100','00100','00100','00100','00100','00100']}
    for k,l in enumerate('MART'):
        for j,r in enumerate(F[l]):
            for i,b in enumerate(r): (b=='1') and c.p(43+k*7+i,16+j,BLW[3])
    slag(c,38,28,78,30)
    for a,b in ((13,40),(72,99)):                             # uitstalling
        c.r(a-1,43,b+1,60,HOUT[4]); c.r(a,44,b,48,HOUT[3]); c.r(a,49,b,59,HOUT[2]); 
        for r_ in range(2):
            c.r(a,51+r_*6,b,52+r_*6,PLANK[1]); c.r(a,53+r_*6,b,53+r_*6,HOUT[4])
            for i in range(a+1,b-2,5): q=[ROOD,TURK,OKER,BLAD][(i//5+r_)%4]; c.r(i,47+r_*6,i+2,50+r_*6,q[1]); c.p(i,47+r_*6,q[0]); c.p(i+2,50+r_*6,q[3])
    for a,b in ((10,43),(69,102)):
        for j in range(11):
            for x in range(a-j//3,b+1+j//3): q=((x+2)//6)%2; f=j>7; c.p(x,34+j,(BLW[2] if f else BLW[1] if j>1 else BLW[0]) if q else (KALK[2] if f else WIT))
        c.r(a,33,b,33,BLW[4]); c.r(a-3,45,b+3,45,BLW[4]); c.r(a-1,46,b+3,48,HOUT[4])
    ingang(c,56,68,11,22)
    for q in range(2): y=69+q*7; a,b=38-q*2,74+q*2; c.r(a-1,y,b+1,y+8,HOUT[4]); c.r(a,y,b,y+3,PLANK[0]); c.r(a,y+4,b,y+6,PLANK[2])
    return c
def kopwagon(R,L,D=IJZER):
    """wagon die naar je toe staat: lang tondak van boven, kopgevel met deur en balkonnetje"""
    W,H=48,112; c=C(W,H)
    for y in range(3,70):
        for x in range(3,45):
            v=(x-3)/41; t=2 if v<.07 else 1 if v<.2 else 0 if v<.42 else 1 if v<.66 else 2 if v<.88 else 3
            if y%16 in(0,1): t=min(3,t+1)
            c.p(x,y,D[t])
    for x in range(3,45):                                       # voorrand van het dak bolt
        d=int(6*((x-23.5)/20.5)**2)
        for y in range(62+d,74): c.p(x,y,R[2] if y<67+d else R[1])
        c.p(x,62+d,D[0]); c.p(x,63+d,D[1]); c.p(x,64+d,D[4]); 
        for y in range(68+d,98): c.p(x,y,R[0] if x<6 else R[3] if x>41 else R[2] if x%6==5 else R[1])
        for y in range(65+d,68+d): c.p(x,y,R[3])
        c.r(x,84,x,87,KALK[1] if x<40 else KALK[3]); c.p(x,87,KALK[3]); c.r(x,95,x,100,IJZER[3]); c.p(x,95,IJZER[0]); c.p(x,101,IJZER[4])
    c.r(3,2,44,2,D[4]); c.r(2,3,2,67,D[4]); c.r(45,3,45,67,D[4]); c.r(2,68,2,100,R[4]); c.r(45,68,45,100,R[4])
    for y in (18,): c.r(17,y-6,30,y+8,IJZER[4]); c.r(18,y-5,29,y,IJZER[0]); c.r(18,y+1,29,y+7,IJZER[2]); c.r(19,y+3,28,y+3,IJZER[4]); c.r(19,y+5,28,y+5,IJZER[4]); slag(c,31,y-2,34,y+8)
    for x in (6,34): venster(c,x,75,7,8,L,False)
    huisdeur(c,24,97,L,22)
    for x in (8,39): c.r(x-3,97,x+3,104,IJZER[4]); c.r(x-2,98,x+2,103,IJZER[1]); c.r(x-2,98,x,100,IJZER[0])
    for q in range(2): y=98+q*6; c.r(13-q,y,35+q,y+7,HOUT[4]); c.r(14-q,y,34+q,y+3,PLANK[0]); c.r(14-q,y+4,34+q,y+5,PLANK[2])
    return c
def bult(c,x0,x1,y,h,seed=0,Z=Z):
    """opgewaaid zout tegen een wrak"""
    r=random.Random(seed); m=(x0+x1)/2
    for x in range(x0,x1+1):
        k=int(h*(1-abs((x-m)/((x1-x0)/2+1))**2.2)+r.random())
        for j in range(k+1): c.p(x,y-j,Z[0] if j>k-3 else Z[1] if j>k//3 else Z[2])
        c.p(x,y-k-1,Z[3])
def locwrak(hoop=None):
    """verroeste stoomlocomotief, half in het zout gezakt"""
    W,H=128,88; c=C(W,H); R=ROEST
    for x in (22,44,66):                                        # drijfwielen
        for y in range(-13,14):
            for i in range(-13,14):
                d=math.hypot(i,y); 
                if d<=13.3: c.p(x+i,68+y,R[4] if d>12.2 else R[1 if i+y<-6 else 2] if d>9.4 else R[4] if d>8.4 else (R[2] if abs(i*y)<9 or d<3.5 else R[4]))
    c.r(8,66,100,69,R[4]); c.r(9,66,99,67,R[1]); c.r(9,68,99,68,R[3])
    for y in range(22,56):                                      # ketel: cilinder van boven aangelicht
        v=(y-22)/33; t=2 if v<.08 else 1 if v<.2 else 0 if v<.36 else 1 if v<.55 else 2 if v<.8 else 3
        for x in range(8,78):
            q=t+(1 if x%16 in(0,1) and t<3 else 0)-(1 if x%16==2 and t>0 else 0); c.p(x,y,R[q])
        c.p(78,y,R[4])
    for y in range(24,54):                                      # rookkastdeur, schuin gezien
        k=int(6*math.sqrt(max(0,1-((y-38.5)/15.5)**2)))
        for x in range(8-k,8): c.p(x,y,R[0] if y<36 else R[1] if y<46 else R[2])
        c.p(7-k,y,R[4])
    c.r(8,21,78,21,R[4]); c.r(8,56,78,57,R[4])
    c.r(14,2,29,24,R[4]); c.r(16,8,20,23,R[1]); c.r(21,8,24,23,R[2]); c.r(25,8,27,23,R[3]); c.r(13,2,30,8,R[4]); c.r(14,3,29,4,R[0]); c.r(14,5,29,7,R[1]); c.r(17,3,26,4,R[4])   # schoorsteen
    for x,w in ((44,14),(62,10)):                               # dom
        for y in range(10,25):
            k=int(w/2*min(1,math.sqrt(max(0,(y-9)/6)))); 
            for i in range(-k,k+1): c.p(x+i,y,R[0 if i<-k*.4 and y<17 else 1 if i<1 else 2 if i<k*.7 else 3])
            c.p(x-k-1,y,R[4]); c.p(x+k+1,y,R[4])
        c.r(x-2,9,x+2,9,R[4])
    c.r(76,24,112,70,R[4]); c.r(77,24,106,69,R[1]); c.r(107,24,111,69,R[3])                    # cabine
    for y in range(28,69,8): c.p(80,y,R[0]); c.p(103,y,R[0]); c.p(81,y+1,R[3]); c.p(104,y+1,R[3])
    c.r(83,32,100,48,R[4]); c.r(85,34,100,48,HOUT[4]); c.r(91,34,92,48,R[2]); c.r(83,49,100,50,R[0])
    for x in range(72,117):                                      # cabinedak van boven
        d=int(3*((x-94)/22)**2)
        for y in range(6+d,25+d//2): v=(y-6-d)/18; c.p(x,y,R[1] if v<.2 else R[0] if v<.45 else R[1] if v<.7 else R[2])
        c.p(x,5+d,R[4]); c.r(x,25+d//2,x,26+d//2,R[3]); c.p(x,27+d//2,R[4])
    c.r(71,9,71,27,R[4]); c.r(117,9,117,27,R[4])
    for x,y,w,h in ((97,10,8,6),(34,30,9,7),(60,42,6,4)):         # gaten en roestplekken
        for j in range(h):
            for i in range(w):
                if ((i-w/2)/(w/2))**2+((j-h/2)/(h/2))**2<1.05: c.p(x+i,y+j,R[4])
    for x,y,n in ((12,57,6),(50,57,8),(86,51,9),(104,30,12)): 
        for j in range(n): c.p(x,y+j,R[3]); (j<n-2) and c.p(x+1,y+j,R[2])
    c.a[79:]=0
    bult(c,2,60,80,9,1,hoop or Z); bult(c,48,122,81,14,2,hoop or Z); return c
def bakwrak():
    """casco zonder dak: je kijkt van boven tussen de spanten"""
    W,H=96,72; c=C(W,H); R=ROEST
    c.r(6,8,89,40,R[4]); c.r(7,9,88,39,HOUT[4]); c.r(9,11,86,20,R[3]); c.r(9,12,86,13,R[2])
    for y in range(22,40): 
        for x in range(9,87): c.p(x,y,R[3] if (y-22)%5==4 or (x+y*7)%23==0 else HOUT[3])
    for x in range(10,88,13): c.r(x,8,x+3,40,R[4]); c.r(x+1,8,x+2,39,R[1]); c.r(x+1,8,x+1,24,R[0])
    c.r(5,6,90,9,R[4]); c.r(6,7,89,8,R[1]); c.r(5,38,90,66,R[4]); c.r(6,39,89,41,R[0])
    for x in range(6,90): c.r(x,42,x,64,R[3] if x>84 else R[2] if x%8==0 else R[0] if x%8==1 and x<50 else R[1])
    for x in (14,34,62,76): c.r(x-1,45,x+10,55,R[4]); c.r(x,47,x+9,54,HOUT[4]); c.r(x,46,x+9,46,R[3]); c.r(x-1,56,x+10,56,R[0])
    for x,y,n in ((26,42,14),(27,42,9),(52,44,12),(73,42,16),(88,42,10)): c.r(x,y,x,y+n,R[3])
    for x0,h in ((50,9),(54,13),(58,7)): c.r(x0,42,x0+3,42+h,HOUT[4])
    c.a[66:]=0; bult(c,0,95,68,9,5); bult(c,58,95,68,17,6); return c
def cactus(h=48,armen=((-1,20,14),(1,12,12)),bloem=True):
    c=C(32,h); K=CACT
    def stam(x,y0,y1,b=4):
        for y in range(y0,y1+1):
            k=b if y>y0+2 else b-(y0+3-y)
            for i in range(-k,k+1): c.p(x+i,y,K[0 if i==-k+1 else 2 if i in(-1,k-1) else 3 if i in(k,) else 1])
            if y%4==0: c.p(x,y,WIT)
            c.p(x-k-1,y,K[4]); c.p(x+k+1,y,K[4])
        c.r(x-b+3,y0-1,x+b-3,y0-1,K[4])
    for s,y,n in armen:
        x=16+s*9; stam(x,y,y+n,3)
        for i in range(0,9):
            for j in range(6): c.p(16+s*i,y+n-3+j,K[4] if j in(0,5) else K[1 if j<3 else 3])
    stam(16,2,h-3)
    c.r(12,h-2,20,h-2,K[4])
    if bloem: c.r(14,0,18,2,MAG); c.p(15,0,WIT); [c.r(16+s*9-1,y-2,16+s*9+1,y-1,MAG) for s,y,n in armen]
    c.los=True; return c                                         # staat alleen, vormt geen kaartrand (spel.massa_)
def zouthoop():
    c=C(32,24)
    for y in range(2,23):
        k=int((y-1)*.66)
        for x in range(-k,k+1): c.p(16+x,y,Z[0] if x<-k*.15 else Z[1] if x<k*.35 else Z[2] if x<k*.75 else Z[3])
        c.p(16+k+1,y,Z[4]) ; c.p(16-k-1,y,Z[4])
    c.r(15,1,17,1,Z[4]); c.r(2,23,30,23,Z[4]); c.p(12,14,Z[2]); c.p(20,17,Z[3]); c.p(14,19,Z[2]); return c
def sielo_embleem(o,x0=.36,x1=.64,y0=14,y1=52):
    """klok of Poké Ball op de gevel: die tegels mogen niet met een lijkende samengaan"""
    a=o.a.copy(); a[...,:3]&=0xF8; a[a[...,3]==0]=0
    for y in range(y0//8*8,min(o.h//8*8,y1),8):
        for x in range(int(o.w*x0)//8*8,int(o.w*x1)+1,8): gba.BESCHERM.add(a[y:y+8,x:x+8].tobytes())
    return o
def station():
    """stationsgebouw: lang dak, klokgevel, bogen"""
    W=144;H=104;c=C(W,H); y=dak(c,4,18,136,17,20,TEJA,8); romp(c,6,y,132,96-y,OKER,6)
    for x in (20,44,100,124): 
        boog(c,x,94,7,24); c.r(x-6,80,x+6,93,GLAS[2]); c.r(x-6,80,x-3,86,GLAS[1]); c.r(x,79,x,93,KALK[4]); c.r(x-6,86,x+6,86,KALK[4])
    gevel(c,72,[5,8,10,12,13,13,14,16,18,20,21,21,21],22,97,16,OKER,TEJA,KALK)
    for a in range(-9,10):
        for b in range(-9,10):
            d=math.hypot(a,b)
            if d<=9.3: c.p(72+a,39+b,KALK[4] if d>8.2 else WIT if a+b<4 else KALK[1])
    c.r(72,33,72,39,KALK[4]); c.r(72,39,76,39,KALK[4]); weave(c,52,52,41)
    boog(c,72,95,11,34); c.r(62,72,82,94,HOUT[4]); c.r(63,73,71,94,HOUT[1]); c.r(73,73,81,94,HOUT[1])
    for x in (63,73): c.r(x+2,76,x+6,84,GLAS[2]); c.r(x+2,76,x+4,79,GLAS[0]); c.r(x+7,73,x+8,94,HOUT[2])
    c.r(60,95,84,97,STEEN[0]); c.r(60,98,84,99,STEEN[2]); c.r(60,100,84,100,STEEN[4]); return c
def blok(c,x,y,w,h,R,bw=14,bh=9,seed=1,rand=True):
    """metselwerk van zoutblokken met volume"""
    r=random.Random(seed)
    for j in range(h):
        rij=j//bh; q=j%bh
        for i in range(w):
            o=(i+rij%2*(bw//2)); b=o//bw; u=o%bw; t=1+(b%2 if rij%2 else 0)
            if q==0 or u==0: t=0
            if q==bh-2 or u==bw-2: t=2
            if q==bh-1 or u==bw-1: t=3
            c.p(x+i,y+j,R[t])
def zoutgym():
    """gym van zoutblokken: plat dak dat je van boven ziet, twee treden terug, zware poort"""
    W,H=144,128; c=C(W,H); B_=hx('ffffff','f8f0f0','e0d8e8','b8b0d0','605880')
    def doos(x,y,w,d,h,seed):                                    # y = achterrand dak, d = diepte dak, h = muurhoogte
        c.r(x-1,y-1,x+w,y+d+h,B_[4]); blok(c,x,y+d,w,h,B_,16,8,seed); slag2(c,x,y+d+3,x+w-1,y+d+5,B_)
        c.r(x,y,x+w-1,y+d-1,B_[1]); c.r(x+5,y+5,x+w-6,y+d-5,B_[3]); c.r(x+7,y+8,x+w-6,y+d-5,PUNA[1]); 
        for i in range(x+8,x+w-7,6): 
            for j in range(y+9,y+d-6,5): c.p(i+(j%2)*3,j,PUNA[2])
        c.r(x,y,x+w-1,y+1,B_[0]); c.r(x,y,x+1,y+d+h-1,B_[0]); c.r(x,y+d-4,x+w-1,y+d-1,B_[0]); c.r(x,y+d,x+w-1,y+d,B_[2]); c.r(x+w-4,y+d,x+w-1,y+d+h-1,B_[3])
    doos(8,30,128,44,44,1); 
    for x in range(12,60): pass
    doos(30,14,84,34,24,2); slag2(c,30,72,118,75,B_)
    for x in (18,34,100,116): c.r(x-1,87,x+10,105,B_[4]); c.r(x,88,x+9,104,GLAS[3]); c.r(x,88,x+9,90,GLAS[4]); c.r(x+1,92,x+4,97,GLAS[1]); c.r(x-1,105,x+10,106,B_[0]); c.r(x+4,88,x+5,104,B_[4])
    # poort met twee zuilen
    c.r(48,66,96,119,B_[4]); c.r(49,67,95,118,B_[1]); c.r(49,67,95,70,B_[0]); c.r(49,67,51,118,B_[0]); c.r(92,71,95,118,B_[2]); weave(c,50,73,45,OKER)
    for s,x in ((0,51),(1,85)): blok(c,x,82,9,36,B_,20,9,s)
    c.r(61,84,83,118,HOUT[4]); c.r(62,85,71,118,HOUT[1]); c.r(73,85,82,118,HOUT[1])
    for x in (65,69,76,80): c.r(x,85,x,118,HOUT[2])
    c.r(62,85,82,87,HOUT[3]); ball(c,72,101,6)
    for y in range(-12,13):                                      # Ground-zegel: berg in een cirkel
        for x in range(-12,13):
            d=math.hypot(x,y)
            if d<=12.3: q=HOUT[4] if d>11.3 else OKER[1] if d>9 else HOUT[4] if d>8.2 else (HOUT[1] if x<0 else HOUT[3]) if y>abs(x+1)*1.1-5 else OKER[0]; c.p(72+x,58+y,q)
    c.r(44,119,100,121,STEEN[0]); c.r(44,122,100,123,STEEN[2]); c.r(44,124,100,124,STEEN[4]); return c
def slag2(c,x0,y0,x1,y1,R): c.shade(x0,y0,x1,y1,[R])
def watertoren():
    W,H=48,88; c=C(W,H)
    for x in (8,36): c.r(x-1,40,x+4,84,HOUT[4]); c.r(x,40,x+1,83,HOUT[0]); c.r(x+2,40,x+3,83,HOUT[2])
    for i in range(27): c.r(11+i,52+i,12+i,54+i,HOUT[2]); c.r(36-i,52+i,37-i,54+i,HOUT[1])
    c.r(6,49,41,53,HOUT[4]); c.r(6,50,41,51,HOUT[0])
    for x in range(3,45):
        v=(x-3)/41; t=2 if v<.06 else 1 if v<.16 else 0 if v<.36 else 1 if v<.6 else 2 if v<.85 else 3; n=(x-24)/21.; e=int(7*math.sqrt(max(0,1-n*n)))
        for y in range(16,42+e): c.p(x,y,IJZER[3] if y in(24,36) else ROEST[t+(1 if x%6==0 and t<3 else 0)])
        c.p(x,42+e,ROEST[4])
        for y in range(16-e,16+e+1): c.p(x,y,ROEST[4] if y in(16-e,16+e) else ROEST[2] if y<16-e+3 else BLW[1] if y<18 else BLW[2])
    c.r(2,16,2,42,ROEST[4]); c.r(45,16,45,42,ROEST[4]); c.r(30,10,34,12,WIT); return c
def buffer():
    c=C(16,24); c.r(1,6,14,16,ROOD[4]); c.r(2,7,13,9,ROOD[0]); c.r(2,10,13,15,ROOD[1])
    for i in range(2,14): c.r(i,10,i,15,WIT if (i//3)%2 else ROOD[1])
    for x in (3,11): c.r(x-1,16,x+2,22,HOUT[4]); c.r(x,16,x+1,21,HOUT[1])
    return c
TW=hx('e0fff0','a8f0e0','78d8d0','48a8b0','306880'); WITP=hx('fff8f0','f8e8d8','e8d0c0','c8a8a8','806878')
def wolk(w,h,seed):
    """spiegelbeeld van een wolk: platte bovenkant, bolle onderkant"""
    c=C(w,h); B=[(w*.5,h*.62,w*.5,h*.36),(w*.36,h*.4,w*.2,h*.4),(w*.62,h*.34,w*.24,h*.34)]
    for y in range(h):
        for x in range(w):
            if any(((x+.5-a)/p)**2+((y+.5-b)/q)**2<1 for a,b,p,q in B): c.p(x,y,LUCHT[0])
    for y in range(h-1,0,-1):
        for x in range(w):
            if c.a[y-1,x,3] and not c.a[y,x,3]: c.p(x,y,LUCHT[2])
    return c
def plas(k,m,r=7):
    wm=rond(m,r); k.zet(wm,LUCHT[1]); k.zet(wm&~sh(wm,5,0,True),LUCHT[2]); k.zet(wm&~sh(wm,2,0,True),LUCHT[3]); k.zet(wm&edge(wm,1),LUCHT[2]); k.zet(wm&edge(wm,1)&~sh(wm,1,0,True),Z[3]); k.zet(~wm&(sh(wm,2,0)|sh(wm,0,2)|sh(wm,0,-2)|sh(wm,-2,0)),Z[0]); return wm
def bouw():
    k=Kaart(48,42,'Spoordorp op de zoutvlakte'); k.ramps=[Z,PAD,LUCHT,ROZEW,PUNA,TW,WITP]; k.blokramps=[WITP]; alles=np.ones((k.ph,k.pw),bool)
    q,_=voronoi(64,32,6,21,1.0); R_=np.roll; ran=(R_(q,-1,0)!=q)|(R_(q,-1,1)!=q); t=np.ones((32,64),int); t[R_(ran,1,0)|R_(ran,1,1)]=0; t[ran]=2
    k.textuur(alles,t,Z)
    kl=np.zeros((42,48),bool)
    for x in range(48): kl[:[8,8,7,7,8,8,9,9,9,9,8,8,7,7,6,6,7,7,8,8,8,8,7,7,6,6,6,6,7,7,8,8,8,8,7,7,8,8,8,8,8,8,8,8,7,7,6,6][x],x]=True
    meer=k.m((38,23,47,41),(36,31,47,41),(45,17,47,41),(46,14,47,41)); wm=plas(k,meer); k.dicht|=meer
    for r_ in (((2,11,6,13),),((33,25,36,27),),((22,21,25,22),)): plas(k,k.m(*r_))
    for i,(w,h) in enumerate(((40,16),(24,16),(32,8))): k.motief.append((LUCHT[1],wolk(w,h,i),[(x+i*24+(y//32%2)*40,y+i*8) for y in range(0,k.ph,32) for x in range(0,k.pw,80)]))
    pans=[(1,34,4,36,TW),(6,34,9,36,ROZEW),(11,34,14,36,LUCHT),(1,38,4,40,ROZEW),(6,38,9,40,LUCHT),(11,38,14,40,TW)]
    for x0,y0,x1,y1,W_ in pans:
        c_=k.m((x0,y0,x1,y1)); m=rond(c_,3); k.dicht|=c_; k.zet((sh(m,2,0)|sh(m,-2,0)|sh(m,0,2)|sh(m,0,-2)|sh(m,1,1)|sh(m,-1,-1))&~m,Z[0]); k.zet((sh(m,3,0)|sh(m,4,0)|sh(m,0,3)|sh(m,0,4))&~(sh(m,2,0)|sh(m,0,2)|m),Z[2])
        k.zet(m,W_[1]); k.zet(m&(((k.xx+2*k.yy)%32<3)|((k.xx+2*k.yy)%32==6)),W_[0]); k.zet(m&~sh(m,5,0),W_[2]); k.zet(m&~sh(m,3,0),W_[3]); k.zet(m&edge(m,1)&~sh(m,-1,0),Z[3])
    k.pad(k.m((9,17,20,19),(18,16,26,17),(25,16,34,17),(17,19,20,22),(18,22,21,25),(19,25,22,28),(18,27,21,31),(4,31,10,32),(9,30,15,32),(13,29,19,31),(20,30,25,32),(24,31,30,32),(17,31,18,41)),WITP,Z)
    RY=20*P; rails_h(k,0,37*P+8,RY); cx,cy=37*P+8,14*P; boogspoor(k,cx,cy,6*P+8,math.pi/2,0); rails_v(k,43*P+8,8*P,14*P)
    rails_h(k,20*P+8,28*P-1,15*P); rails_h(k,28*P+8,36*P-1,15*P); rails_h(k,10*P+8,18*P-1,27*P); rails_h(k,20*P+8,28*P+7,39*P)
    G=PUNA
    def top_(tp,u): k.gras(tp,G,6,5); k.zet(tp&edge(tp,3),G[0]); k.zet((sh(tp,0,1)|sh(tp,0,-1)|sh(tp,-1,0))&~u&~tp,G[4])
    u,tp=k.klif(kl,KLEI,ROTS,G); top_(tp,u)
    zand=k.m((39,25,46,36)); zand[25,39]=zand[36,39]=zand[36,46]=False; k.dicht&=~zand; zm=rond(zand); k.zet((sh(zm,3,0)|sh(zm,0,2)|sh(zm,0,-2)|sh(zm,-2,0))&~zm,Z[0]); k.gras(zm,G,6,5); k.zet(zm&edge(zm,2),G[2]); k.zet(zm&edge(zm,1),G[3])
    ei=k.m((40,24,45,33)); ei2=k.m((41,24,44,29))
    for m_ in (ei,): u,tp=k.klif(m_,KLEI,ROTS,G); top_(tp,u)
    k.dicht[24,40:46]=True; k.stairs(42,32,2,KLEI)
    dam=k.m((34,39,42,40),(41,36,42,40)); dm=rond(dam)&~zm; k.dicht&=~dam; k.zet((sh(dm,2,0)|sh(dm,3,0))&~dm&~zm&wm,LUCHT[3]); k.zet(dm,Z[1]); k.zet(dm&edge(dm|zm,2)&wm,Z[0]); k.zet(dm&edge(dm|zm,1)&wm,Z[2])
    o=C(48,40)                                                  # tunnel
    for y in range(40):
        kx=23 if y>=12 else int(math.sqrt(max(0,23**2-((12-y)*1.9)**2)))
        for x in range(-kx,kx+1): o.p(24+x,y,STEEN[4] if abs(x)==kx else STEEN[0 if x<-kx+3 else 1 if x<kx-3 else 2])
        ki=16 if y>=18 else int(math.sqrt(max(0,16**2-((18-y)*1.5)**2))) if y>7 else -1
        for x in range(-ki,ki+1): o.p(24+x,y,HOUT[4])
    for y in range(12,40,7): o.r(1,y,6,y,STEEN[3]); o.r(42,y,46,y,STEEN[3])
    k.zetob(o,42,7,None,(3,2),dx=8); k.dicht[7,43]=k.dicht[7,44]=False
    k.zetob(sielo_embleem(station()),8,16,'gebouw',(9,4),deur=12)
    k.zetob(zijwagon(ROOD,W=112,soort='center'),21,15,'gebouw',(7,4),deur=24); k.zetob(martwagon(),29,15,'gebouw',(7,4),deur=32)
    k.zetob(kopwagon(OKER,TURK),3,30,'gebouw',(3,5),deur=4); k.zetob(kopwagon(TURK,ROOD),7,29,'gebouw',(3,5),deur=8)
    k.zetob(zijwagon(BLW,W=112,L=OKER,seed=3),11,27,'gebouw',(7,3),deur=14)
    import gyms; k.zetob(gyms.gym('g_grond'),23,30,'gebouw',(9,5),deur=27)
    k.zetob(locwrak(),20,39,'gebouw',(8,3)); k.zetob(kopwagon(ROEST,ROEST,ROEST),29,38,'gebouw',(3,5)); k.zetob(kopwagon(ROEST,ROEST,ROEST),32,40,'gebouw',(3,5))
    k.zetob(watertoren(),37,18,'gebouw',(3,1)); k.zetob(buffer(),20,15,None,(1,1))
    for x,y in ((1,31),(17,34),(15,36),(36,36),(17,11),(18,13),(21,20) if 0 else (25,11)): k.zetob(zouthoop(),x,y,None,(2,1))
    CA=[cactus(),cactus(40,((1,14,12),),True),cactus(32,(),False)]
    for i,x,y in ((0,1,4),(1,5,3),(0,9,5),(2,12,3),(1,16,4),(0,19,5),(2,22,3),(0,26,3),(1,31,4),(2,34,3),(0,38,4),(1,41,3),(1,46,3),(0,41,27),(2,43,26),(1,44,30),(0,39,35),(2,45,35),(2,1,15),(1,39,12),(2,36,22)): k.zetob(CA[i],x,y,None,(2,1))
    for x,y in ((17,17),(16,34),(35,17)): l=C(8,40); lamp(l,0,1); k.zetob(l,x,y,None,(1,1))
    for q in (('mom',6,32),('hiker',22,17),('old_man',14,21),('girl_1',27,34),('fisherman',37,39),('brendan/walking',18,25)): k.mensen(*q)
    return k
def toon(k,naam,start,extra=()):
    U=REPO+'docs/concept/kaarten/proto3/'; os.makedirs(U,exist_ok=True); v,r=k.klaar(U+'data/'+naam); z=k.bereik(start)
    print('  deuren bereikbaar:',{f'{d}':d in z for d in k.deuren},{str(e):e in z for e in extra}); Image.fromarray(v.a).convert('RGB').resize((k.pw*2,k.ph*2),0).save(U+naam+'.png'); return v,r
import os
if __name__=='__main__': toon(bouw(),'zoutvlakte',(20,26),((42,28),(41,35),(35,37)))
