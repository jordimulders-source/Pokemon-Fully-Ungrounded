"""Onderdelen voor de eerste echte plekken van Sielo (ronde 4): plattegrondhulp met grillige lijnen, en nieuwe gebouwen/objecten in de stijl van proto3."""
from waterval import *
import sys
ANDES=hx('f8f0b8','e0d490','b8a868','808050','484830'); KEI=hx('f8f0f0','d8d0d8','b8b0c0','88809c','585070'); BAKS=hx('f8c090','e09060','c06848','904840','582c40')
ICHU=hx('f8f8a8','c8c860','98a048','687838','404c30'); QUE=hx('e8f0a0','b0c060','788c48','4c6440','2c3c38')
SN=hx('ffffff','e8f0f8','c0d8f0','90b0d8','485890'); IJS=hx('f8ffff','c8f0f8','90d0f0','60a0d8','385898'); IJSW=hx('ffffff','d8f8f8','b0e8f0','80c0e0','5080b8'); DENS=hx('ffffff','d0e8f8','58a090','307068','183c48'); SPAD=hx('f8f8ff','d8d8f0','b8b8d8','8888b0','585888'); BROTS=hx('d8d8e8','a8a8c8','8080a8','585880','303050')
RODE=hx('f8d0b8','e88870','d05850','a03848','602840'); LIP=hx('f8e0c0','e0b890','b88868','806050','483838'); VULK=hx('e0a890','b87868','885058','583c48','302838')
# ---- plattegrond
def lijn(W,pts,vast=()):
    """kliflijn: laatste rij van het hoge vlak (incl. 2 rijen wand) per kolom; vast=(x0,x1): daar horizontaal, voor trappen"""
    xs,ys=zip(*pts); y=np.round(np.interp(np.arange(W),xs,ys)).astype(int)
    for x in range(1,W-1):
        if y[x-1]==y[x+1]!=y[x]: y[x]=y[x-1]                    # geen hapjes van één cel
    for a,b in vast: y[a-1:b+2]=y[a]
    return y
def onder(W,H,t): return np.arange(H)[:,None]<=np.asarray(t)[None]
def vlek(W,H,cx,cy,a,b,seed=1,ruw=.16):
    """grillige vlek; geen uitsteeksels of gaten van één cel"""
    r=random.Random(seed); f=[(n,r.random()*6.28,r.uniform(.4,1)/n**.6) for n in (2,3,4,5)]; yy,xx=np.mgrid[0:H,0:W]; dx=(xx-cx)/a; dy=(yy-cy)/b; t=np.arctan2(dy,dx)
    return schoon(dx**2+dy**2<=(1+ruw*sum(s*np.sin(n*t+p) for n,p,s in f))**2)
def schoon(m):
    """alleen cellen die in een vol blok van 2x2 liggen"""
    q=m[:-1,:-1]&m[1:,:-1]&m[:-1,1:]&m[1:,1:]; o=np.zeros_like(m)
    for dy in (0,1):
        for dx in (0,1): o[dy:m.shape[0]-1+dy,dx:m.shape[1]-1+dx]|=q
    return o
def weg(W,H,*paden,b=2):
    """pad van b cellen breed langs punten; schuine stukken lopen in stapjes mee"""
    m=np.zeros((H,W),bool)
    for pts in paden:
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            n=max(abs(x1-x0),abs(y1-y0),1)
            for i in range(n+1): x=round(x0+(x1-x0)*i/n); y=round(y0+(y1-y0)*i/n); m[max(0,y):y+b,max(0,x):x+b]=True
    return m
def klifset(k,maskers,R,tex,G,pm,deksteen=False,n=(6,5),vol=False):
    for h_ in maskers:
        u,tp=k.klif(h_,R,tex,G,deksteen=deksteen,vol=vol); k.zet(tp&edge(tp,3)&~pm,G[0]); k.zet((sh(tp,0,1)|sh(tp,0,-1)|sh(tp,-1,0))&~u&~tp,G[4])
def trapop(k,x,y,R,n=2):
    """zoekt de wand rond (x,y) en zet er de trap in"""
    for q in range(8):
        for Y in (y+q,y-q):
            if 0<Y<k.H and k.dicht[Y,x] and not k.dicht[Y-1,x]: assert k.dicht[Y:Y+2,x:x+n].all() and not k.dicht[Y-1,x:x+n].any(),('scheve trap',x,Y); k.stairs(x,Y,n,R); return Y
    raise SystemExit(f'geen wand bij {x},{y}')
def door(p,*traps):
    """laat het pad onder de trap doorlopen (de wand wordt er later overheen getekend)"""
    for x,y in traps: p[max(0,y-3):y+5,x:x+2]=True
    return p
def leeg(k,verb):
    """cellen waar nog decor mag; voor deuren blijft vrij"""
    v=~(k.dicht|k.bezet|k.trap|verb); v[0]=False
    for y,x in zip(*np.nonzero(k.trap)): v[max(0,y-2):y+3,max(0,x-1):x+2]=False
    for a,b in k.deuren: v[b:b+2,max(0,a-1):a+2]=False
    for x,y in [q[1:3] for q in k.npc]+getattr(k,'houd',[]): v[max(0,y-1):y+2,max(0,x-1):x+2]=False      # mensen en vindplaatsen blijven vrij
    return v
def strooi(k,verb,objs,kans,seed=1,waar=None):
    r=random.Random(seed); v=leeg(k,verb)
    for y in range(1,k.H):
        for x in range(k.W):
            if v[y,x] and (waar is None or waar[y,x]) and r.random()<kans: k.zetob(objs[r.randrange(len(objs))],x,y,None); k.dicht[y,x]=True
def grasveld(k,m,verb,o,soort=1):
    v=leeg(k,verb)&m; rand=None if getattr(k,'grasvlak',False) else getattr(o,'rand',None)
    for _ in range(3): v&=(sh(v,1,0).astype(int)+sh(v,-1,0)+sh(v,0,1)+sh(v,0,-1))>=2     # geen losse plukjes of sliertjes
    if hasattr(o,'ramp'): soort=next((i for i,q in enumerate(GRASR) if q==o.ramp),soort)
    b=v[:-1,:-1]&v[1:,:-1]&v[:-1,1:]&v[1:,1:]; q=np.zeros_like(v); q[:-1,:-1]|=b; q[1:,:-1]|=b; q[:-1,1:]|=b; q[1:,1:]|=b; v=q      # overal minstens twee cellen breed
    k.grascel|=v; k.grassoort[v]=soort; q=np.pad(v,1)
    for y,x in zip(*np.nonzero(v)): k.zetob(rand(*(bool(q[y+1+a,x+1+b]) for a,b in ((-1,0),(1,0),(0,-1),(0,1)))) if rand else o,x,y,None)
def bomen(k,verb,pts,objs,schaduw='rond'):
    for x,y in pts:
        v=leeg(k,verb)
        if y<k.H and x+1<k.W and v[max(1,y-1):y+1,x:x+2].all(): k.zetob(objs[(x+y)%len(objs)],x,y,schaduw,(2,1))
def toon4(k,naam,start,extra=(),ronde='proto4'):
    U=REPO+f'docs/concept/kaarten/{ronde}/'; os.makedirs(U,exist_ok=True); v,r=k.klaar(U+'data/'+naam); z=k.bereik(start); el=[d for d in k.deuren if d not in z]+[e for e in extra if e not in z]
    print('  past:',r['past'],' onbereikbaar:',el or 'niets',' cellen bereikbaar:',len(z)); Image.fromarray(v.a).convert('RGB').resize((k.pw*2,k.ph*2),0).save(U+naam+'.png'); return v,r
def bescherm(o):
    a=o.a.copy(); a[...,:3]&=0xF8; a[a[...,3]==0]=0
    for y in range(0,o.h//8*8,8):
        for x in range(0,o.w//8*8,8): gba.BESCHERM.add(a[y:y+8,x:x+8].tobytes())
    return o
# ---- objecten
GRASR=[BLAD,ICHU,hx('ffffff','d8e8f0','a0b8c8','6880a0','384868'),hx('ffe8f8','f8a8e0','d070c0','8850a0','482868'),hx('d0f0d0','80c8a8','489080','286068','183848')]   # kleuren van het gras dat om je voeten beweegt (graseffect.py): groen, droog, sneeuw, fee, nevel
PLUK=(".......0.......","...0..01..1....","...10.012.21...",".0..1101221..1.",".110.112.2.112.","..1113123.122..","0..112312122..2","1110.2122.2212.",".1122312322223.","..33223232233..","....4433344....")
def pluk(c,cx,cy,R,top=0,rij=PLUK):
    """één graspol (15x11) met de voet op rij cy: sprieten die naar buiten hangen; top = rijen die boven wegvallen"""
    for j,q in enumerate(rij):
        for i,z in enumerate(q):
            if z!='.' and j>=top: c.p(cx-7+i,cy-10+j,R[int(z)])
def pol(R):
    """hoog gras (28 dec): dicht veld van verspringende plukken; .rand(boven,onder,links,rechts) geeft de cel met een losse, rafelige rand waar het veld ophoudt"""
    R=[tuple(q) for q in R]; memo={}
    def rand(bo,on,li,re):
        q=(bo,on,li,re)
        if q not in memo:
            c=C(56,64); pts=[(y,x) for y,xs in ((15,(24,)),(23,(16,32)),(31,(24,)),(39,(16,32))) for x in xs if (x>16 or li) and (x<32 or re) and (y>15 or bo) and (y<39 or on)]
            if bo:
                for y,b_ in enumerate((6,6,5,4,3,2,2,3,3,2,2,1,1,2,3,4)): c.r(16+(0 if li else b_),16+y,31-(0 if re else b_),16+y,R[3])      # donkere grond tussen de pollen
            else:
                for y,b_ in enumerate((9,9,9,9,9,9,8,6,4,3,2,1,1,2,3,4)): c.r(16+(0 if li and y>7 else b_),16+y,31-(0 if re and y>7 else b_),16+y,R[3])
            if not on:
                c.a[31,16:32]=0; c.a[30,16:18]=c.a[30,30:32]=0
            for y,x in sorted(pts): pluk(c,x,y,R)
            o=C(16,16); o.a[:]=c.a[16:32,16:32]; memo[q]=o
        return memo[q]
    c=C(16,16); c.a[:]=rand(True,True,True,True).a; c.rand=rand; c.ramp=R; return c
def kei(R,seed=0,W=16,H=16):
    """hoekig rotsblok: schuin bovenvlak, lichte linkerkant, donkere rechterkant"""
    c=C(W,H); r=random.Random(seed); f=W/16; top=[(1,9),(4,3),(9,2),(13,5),(15,9)] if seed%2==0 else [(1,7),(3,4),(7,4),(11,2),(14,6),(15,10)]
    xs,ys=zip(*top); rug=(6,9)[seed%2]
    for x in range(W):
        u=x/f
        if not 1<=u<=14.9: continue
        t0=int(np.interp(u,xs,ys)*H/16); mid=int((np.interp(u,[1,rug,15],[8.5,10.5,8]))*H/16); bot=int(H-2-(2*f if u<2 or u>14 else 0))
        for y in range(t0,bot+1): t=(0 if u<rug+1 else 1) if y<mid else (1 if u<rug else 3 if u>12 else 2); t=t+1 if y>bot-2*f and t<3 else t; c.p(x,y,R[t])
    for i in range(int(4*f)): c.p(int((rug+1)*f)+i//2,int(10.5*H/16)-int(4*f)+i,R[2])
    c.outline(R[4]); c.ramp=R; return c
def apacheta():
    """steenstapel met wensvlaggetjes"""
    c=C(32,32)
    for y,w,x in ((24,12,16),(18,9,15),(13,7,17),(8,5,16),(4,3,16)):
        for i in range(-w,w+1):
            d=int(1.6*(i/w)**4*2)
            for j in range(0,6-d): c.p(x+i,y+j+d//2,KEI[0 if j<2 and i<w*.5 else 1 if j<3 or i<-w*.3 else 2 if i<w*.6 else 3])
    c.outline(KEI[4])
    for i in range(4): a=[ROOD,OKER,TURK,BLW][i]; x=4+i*7; y=12+[0,3,3,0][i]; c.r(x,y,x+3,y+4,a[1]); c.r(x+3,y,x+3,y+4,a[3]); c.p(x+1,y+5,a[2]); 
    for x in range(2,30): y=9+int(3-3*((x-16)/14)**2); (c.a[y+1,x,3]==0 or 1) and c.p(x,y+1,HOUT[4])
    return c
def chullpa():
    """oude graftoren: ronde toren die naar boven breder wordt"""
    W,H=48,80; c=C(W,H)
    for y in range(18,76):
        k=15+int((76-y)*.09); 
        for x in range(-k,k+1):
            u=x/k; yb=y+int(5*math.sqrt(max(0,1-u*u)))-5; t=PIRCA[(y*1)%32,int(24+math.asin(u)*15)%32]; t=max(0,t-1) if u<-.55 else min(4,t+1) if u>.5 else t; c.p(24+x,yb+4,KEI[t])
    for y in range(-8,9):
        for x in range(-21,22):
            d=(x/21)**2+(y/8)**2
            if d<=1: c.p(24+x,14+y,KEI[0] if d>.55 else ICHU[1] if (x+y*3)%5 else ICHU[2])
            if d<=1:
                for q in range(1,6): (((x/21)**2+((y+1)/8)**2)>1) and c.p(24+x,14+y+q,KEI[2 if x<8 else 3])
    for j in range(16): k=4+j//8; c.r(24-k-1,59+j,24+k+1,59+j,KEI[4]); c.r(24-k,60+j,24+k,60+j,HOUT[4])
    c.r(15,54,33,59,KEI[4]); c.r(16,55,32,58,KEI[1]); c.r(16,55,32,55,KEI[0]); c.outline(KEI[4]); return c
def grotmond(R,W=48):
    """ingang in een klif van twee rijen"""
    c=C(W,32); m=W//2
    for y in range(32):
        k=20 if y>12 else int(math.sqrt(max(0,400-((12-y)*1.6)**2))); q=13 if y>16 else int(math.sqrt(max(0,169-((16-y)*1.3)**2))) if y>5 else -1
        for x in range(-k,k+1): c.p(m+x,y,R[0 if x<-k+4 or y<4 else 1 if x<k*.3 else 2 if x<k-4 else 3])
        for x in range(-q,q+1): c.p(m+x,y,ZWART if abs(x)<q-1 else R[4])
    for a,b in ((6,14),(9,24),(40,18),(38,27)): c.r(a,b,a+3,b,R[3])
    c.outline(R[4]); return c
ZWART=hx('301828')[0]
def bordje():
    c=C(16,16); c.r(6,9,9,15,HOUT[4]); c.r(7,9,8,14,HOUT[1]); c.r(1,1,14,10,HOUT[4]); c.r(2,2,13,9,PLANK[1]); c.r(2,2,13,3,PLANK[0]); c.r(4,5,11,5,HOUT[3]); c.r(4,7,9,7,HOUT[3]); c.soort='bord'; return c
def item():
    c=C(16,16); ball(c,7,9,5); c.soort='item'; return c
def platdak(c,x,y,w,d,R,V):
    """plat dak met opstaande rand, van boven gezien"""
    c.r(x-1,y-1,x+w,y+d,R[4]); c.r(x,y,x+w-1,y+d-1,R[1]); c.r(x,y,x+w-1,y+1,R[0]); c.r(x,y,x+1,y+d-1,R[0]); c.r(x+w-2,y+2,x+w-1,y+d-1,R[2]); c.r(x+4,y+4,x+w-5,y+d-5,R[3]); c.r(x+5,y+7,x+w-5,y+d-5,V[1]); c.r(x+4,y+5,x+w-5,y+6,V[2]); c.r(x,y+d-4,x+w-1,y+d-2,R[0]); c.r(x,y+d-1,x+w-1,y+d-1,R[2])
def baksteen(c,x,y,w,h,R=BAKS,ch=6):
    """muur van baksteen met betonnen balken; voegen op een 8px-herhaling"""
    for i in range(w):
        l=i<ch; r=i>=w-ch; e=(ch-i) if l else (i-(w-ch-1)) if r else 0
        for j in range(h-e):
            q=j%4; b=(i+(j//4%2)*4)%8; t=2 if q==3 or b==7 else 1
            if l: t=max(0,t-1)
            if r: t=min(3,t+1)
            if j<4: t=min(3,t+1)
            c.p(x+i,y+j,R[t])
            f=h-e-j
            if f<=5: c.p(x+i,y+j,KEI[(0 if l else 2 if r else 1)+(f<3)] if f<5 else KEI[4])
        c.p(x+i,y+h-e,KEI[4])
    c.r(x-1,y,x-1,y+h-ch,R[4]); c.r(x+w,y,x+w,y+h-ch,R[4])
def tank(c,x,y,R=BLW):
    for i in range(12):
        v=i/11; t=1 if v<.15 else 0 if v<.4 else 1 if v<.65 else 2 if v<.9 else 3
        c.r(x+i,y+3,x+i,y+13+(1 if 2<i<9 else 0),R[t])
    c.r(x+1,y+1,x+10,y+4,R[0]); c.r(x+3,y,x+8,y+2,R[1]); c.r(x+3,y,x+8,y,R[4]); c.r(x,y+2,x+2,y+2,R[4]); c.r(x+9,y+2,x+11,y+2,R[4]); c.r(x-1,y+3,x-1,y+13,R[4]); c.r(x+12,y+3,x+12,y+13,R[4]); c.r(x,y+14,x+11,y+15,R[4]); c.r(x,y+8,x+11,y+8,R[3])
def was(c,x0,x1,y):
    c.r(x0,y-1,x0,y+8,HOUT[4]); c.r(x1,y-1,x1,y+8,HOUT[4]); c.r(x0,y,x1,y,HOUT[4])
    for i,a in enumerate((ROOD,KALK,TURK,OKER,ROZE)):
        x=x0+3+i*6
        if x+4<x1: c.r(x,y+1,x+4,y+7,a[1]); c.r(x+4,y+1,x+4,y+7,a[2]); c.r(x,y+7,x+4,y+7,a[3])
def bergwoning(M,L,verd=1,W=64,dak_='tank'):
    """huis op de helling: plat dak met spullen, bakstenen of gepleisterde muur"""
    H=64+verd*24-8; c=C(W,H); y=30; h=H-7-y; muur=M
    if M is BAKS: baksteen(c,5,y,W-10,h)
    else: romp(c,5,y,W-10,h,M)
    platdak(c,3,6,W-6,25,KALK if M is not KALK else KEI,KEI); slag(c,6,31,W-7,34)
    if dak_=='tank': tank(c,W-22,4); c.r(11,14,20,21,KEI[4]); c.r(12,15,19,17,KEI[0]); c.r(12,18,19,20,KEI[2])
    if dak_=='was': was(c,9,W-22,8); tank(c,W-19,4,OKER)
    if dak_=='luik': was(c,W-38,W-9,8); c.r(9,9,22,24,KEI[4]); c.r(10,10,21,13,KEI[0]); c.r(10,14,21,23,KEI[1]); c.r(13,16,18,23,L[4]); c.r(14,17,17,23,L[2])
    if verd==2:
        yb=y+7
        for x in (13,W-23): venster(c,x,yb,10,9,L,False)
        c.r(4,y+22,W-5,y+25,KALK[4]); c.r(4,y+22,W-5,y+23,KALK[0]); c.r(4,y+24,W-5,y+24,KALK[2]); slag(c,6,y+26,W-7,y+27)
        c.r(W//2-4,yb-1,W//2+3,yb+13,L[4]); c.r(W//2-3,yb,W//2+2,yb+13,L[1]); c.r(W//2+1,yb,W//2+2,yb+13,L[2])
    b=H-6; huisdeur(c,W//2,b-1,L,20); c.r(W//2-9,b,W//2+9,b+1,KEI[0]); c.r(W//2-9,b+2,W//2+9,b+2,KEI[2]); c.r(W//2-10,b+3,W//2+10,b+3,KEI[4])
    for x in (12,W-21): venster(c,x,b-20,9,9,L)
    return c
def cholet():
    """feestpaleis van de bovenstad: kleurige gevel met ronde ramen en een huisje op het dak"""
    W,H=96,136; c=C(W,H); A,B,D=TURK,OKER,MAGR
    romp(c,5,52,86,78,A); platdak(c,3,24,90,29,KALK,KEI); slag(c,6,53,89,57)
    y=dak(c,30,3,36,8,9,D,8); romp(c,32,y,32,46-y,B,4,False); venster(c,43,y+6,9,8,BLW,False)
    for a in (8,W-13): c.r(a-1,53,a+5,123,KALK[4]); c.r(a,54,a+4,122,B[1]); c.r(a,54,a+1,122,B[0]); c.r(a+4,54,a+4,122,B[2])
    for yy in (76,101): c.r(3,yy,W-4,yy+5,KALK[4]); c.r(4,yy+1,W-5,yy+2,B[0]); c.r(4,yy+3,W-5,yy+4,D[2])
    for i in range(6,W-10,8): c.r(i,103,i+3,104,D[0])
    for x in (24,48,72):                                            # zeshoekige ramen in een zonnerand
        for j in range(-10,11):
            for i in range(-9,10):
                d=max(abs(i)*1.0+abs(j)*.45,abs(j)*.95)
                if d<=9: c.p(x+i,65+j,D[4] if d>8 else (D[1] if i+j<0 else D[2]) if d>6 else GLAS[4] if d>5 else GLAS[0] if (i-j)%11 in(2,3) else GLAS[1] if i+j<2 else GLAS[2])
    for x in (24,40,56,72): venster(c,x-4,84,9,13,D,False)
    for x in (24,72): boog(c,x,123,8,17); c.r(x-7,113,x+7,123,D[2]); c.r(x-7,113,x+7,113,D[4]); [c.r(x-7,q,x+7,q,D[3]) for q in (116,119,122)]
    scherm(c,35,61,104,5,4); ingang(c,48,129,10,18); return c
MAGR=hx('ffc8e8','f080c0','c84898','883078','482050')
def kabelstation(K=ROOD):
    """station van de kabelbaan: open hal met glazen voorkant, bovenin de opening voor de cabines"""
    W,H=112,104; c=C(W,H); romp(c,6,50,100,48,KALK)
    for i in range(108):                                            # gebogen dak van boven
        n=(i-53.5)/54; top=9+int(5*abs(n)**3)
        for y in range(top,54):
            v=(y-9)/44; t=1 if v<.12 else 0 if v<.34 else 1 if v<.62 else 2 if v<.86 else 3
            if i%16 in(0,1): t=min(3,t+1)
            c.p(2+i,y,K[t])
        c.p(2+i,top-1,K[4]); c.r(2+i,51,2+i,52,K[0]); c.r(2+i,53,2+i,54,K[4])
    c.r(1,13,1,54,K[4]); c.r(110,13,110,54,K[4]); slag(c,7,55,105,59)
    c.r(33,3,78,36,IJZER[4]); c.r(34,4,77,8,IJZER[0]); c.r(34,9,77,35,IJZER[3]); c.r(37,10,74,33,IJZER[4])            # opening
    for y in range(-11,12):
        for x in range(-16,17):
            d=math.hypot(x/16,y/11)
            if d<=1: c.p(56+x,22+y,IJZER[0 if d>.86 and x+y<0 else 1] if d>.76 else IJZER[2] if abs(x)<2 or abs(y)<2 or d<.25 else IJZER[4])
    for x in (13,29,73,89):                                        # vier gelijke hoge ramen op het raster
        c.r(x,62,x+11,86,KALK[4]); c.r(x+1,63,x+10,85,HOUT[0]); c.r(x+2,64,x+9,84,GLAS[2]); c.r(x+2,64,x+9,66,GLAS[3])
        for j in range(18):
            for i in range(8): (i+j)%16 in(5,6,7) and c.p(x+2+i,67+j,GLAS[0])
        c.r(x+2,74,x+9,74,HOUT[1]); c.r(x-1,87,x+12,88,KALK[0]); c.r(x-1,89,x+12,89,KALK[4])
    weave(c,24,57,64,K); ingang(c,56,97,11,25); return c
def cabine(K=ROOD):
    """gondel"""
    c=C(32,40); c.r(14,0,17,9,IJZER[4]); c.r(15,1,15,9,IJZER[0]); c.r(16,1,16,9,IJZER[2]); c.r(10,0,21,3,IJZER[4]); c.r(11,1,20,1,IJZER[0]); c.r(11,2,20,2,IJZER[2])
    for y in range(9,38):
        k=9 if y==9 else 11 if y==10 else 12 if y<34 else 11 if y<36 else 9
        for x in range(-k,k): 
            t=0 if x<-k+2 else 3 if x>k-3 else 1 if x<4 else 2; g=17<=y<=27 and abs(x+.5)<10
            c.p(16+x,y,K[0 if y<12 and x<4 else t] if not g else GLAS[4] if y in(17,) or int(abs(x+.5)) in(3,) and 0 else GLAS[3 if y<20 else 1 if (x-y)%13 not in(2,3) else 0])
    c.r(15,17,16,34,K[3]); c.r(6,16,25,16,K[4]); c.r(6,28,25,28,K[4]); c.r(4,30,27,31,KALK[1]); c.outline(K[4]); return c
def mast():
    c=C(32,96); I=IJZER
    c.r(0,2,31,8,I[4]); c.r(1,3,30,4,I[0]); c.r(1,5,30,7,I[1]); 
    for x in (4,27): c.r(x-2,8,x+2,12,I[4]); c.r(x-1,8,x+1,11,I[2])
    for y in range(9,90):
        k=5+(y-9)//14
        for s in (-1,1): x=16+s*k; c.r(x-2,y,x+2,y,I[4]); c.p(x-1,y,I[0]); c.p(x,y,I[1]); c.p(x+1,y,I[2])
        q=(y-9)%16; w=k-2; a=int(-w+2*w*q/15); 
        for s in (-1,1): c.p(16+s*a,y,I[3]); c.p(16+s*a,y+1,I[4])
    c.r(2,88,30,94,KEI[4]); c.r(3,89,29,90,KEI[0]); c.r(3,91,29,93,KEI[2]); return c
def kraam(K=ROOD,waar=0):
    """marktkraam: zeil van boven, uitgestalde waar ervoor"""
    c=C(48,48); 
    for x in (4,41): c.r(x-1,20,x+2,44,HOUT[4]); c.r(x,20,x+1,43,HOUT[1])
    c.r(3,29,44,44,HOUT[4]); c.r(4,30,43,37,PLANK[1]); c.r(4,38,43,43,PLANK[3]); c.r(4,38,43,38,PLANK[0])
    for i in range(5,41,6):
        a=[ROOD,OKER,BLAD,MAGR,TURK][(i//6+waar)%5]; c.r(i,31,i+4,35,a[2]); c.r(i,30,i+3,33,a[1]); c.p(i+1,30,a[0]); c.p(i+4,35,a[4])
    for j in range(24):
        for x in range(2-(j>12),46+(j>12)):
            q=(x//6)%2; f=j>=19; t=(0 if j<3 else 1) if j<12 else 1 if j<17 else 2; c.p(x,4+j,(K[t] if q else [WIT,KALK[1],KALK[2]][t]) if not f else (K[2] if q else KALK[3]))
    c.outline(HOUT[4]); slag(c,4,28,43,30); return c
def fontein():
    c=C(64,56); 
    for y in range(-19,20):
        for x in range(-30,31):
            d=math.hypot(x/30,y/19)
            if d<=1:
                c.r(32+x,30+y,32+x,30+y+5,KEI[3 if x>10 else 2])
    for y in range(-19,20):
        for x in range(-30,31):
            d=math.hypot(x/30,y/19)
            if d<=1: c.p(32+x,30+y,(KEI[0] if y<8 else KEI[1]) if d>.82 else KEI[4] if d>.77 else WV[3] if y<-9 else WV[2])
    c.r(28,12,36,34,KEI[4]); c.r(29,12,31,33,KEI[0]); c.r(32,12,35,33,KEI[2])
    for y in range(-5,6):
        for x in range(-13,14):
            if (x/13)**2+(y/5)**2<=1: c.r(32+x,12+y,32+x,15+y,KEI[2]); c.p(32+x,12+y,WV[1] if (x/10)**2+(y/3.2)**2<=1 else KEI[0])
    for x in (-11,-4,4,11):
        for q in range(12): c.p(32+x,17+q,WIT if q%3 else WV[1]); c.p(33+x,17+q,WV[1])
    c.r(30,3,33,11,WV[1]); c.r(31,2,32,10,WIT); c.outline(KEI[4]); return c
# ---- sneeuw
def den(seed=0,k=1):
    """besneeuwde den, 32 breed"""
    H=56; c=C(32,H); r=random.Random(seed); c.r(13,46,18,54,HOUT[4]); c.r(14,46,15,53,HOUT[1]); c.r(16,46,17,53,HOUT[3])
    for a,b,w in ((30,49,15),(18,37,12),(8,25,9),(1,13,6)):
        for y in range(a,b):
            v=(y-a)/(b-a); q=int(w*(.25+.75*v))-(1 if y%3==0 else 0)
            for x in range(-q,q+1):
                s=v+.25*abs(x)/w+(.12 if (x*7+y*3)%5==0 else 0); t=0 if s<.42 and x<q*.5 else 1 if s<.6 else 2 if s<.85 or x<-q*.4 else 3; c.p(16+x,y,DENS[t])
        for x in range(-w+1,w,4): c.p(16+x,b,DENS[3]); c.p(17+x,b,DENS[3])
    c.outline(DENS[4]); return c
def chalet(L=ROOD,mart=False,W=80):
    """houten huis met dik sneeuwdak en puntgevel, familie van de berghut"""
    H=88; c=C(W,H); cx=W//2; yt=27; hw=W//2-10; ov=W//2-4; top=lambda x: yt+max(0,abs(x-cx)-6)*8//12
    for x in range(cx-hw,cx+hw+1):
        l=x<cx-hw+6; r_=x>cx+hw-6; e=(cx-hw+6-x) if l else (x-cx-hw+6) if r_ else 0
        for y in range(top(x)+5,82-e):
            q=(y-2)%7; t=max(0,(0 if q==0 else 3 if q==6 else 1)+(1 if r_ else 0)); c.p(x,y,PLANK[min(4,t)])
        for y in range(73-e,82-e): j=y-73+e; c.p(x,y,SNEEUW[0 if j<2 else 2] if j<3 else STEEN[4] if j==3 or (x-cx)%10==0 else STEEN[(0 if l else 2 if r_ else 1)+(j>6)])
        c.p(x,82-e,STEEN[4])
    m=np.zeros((H,W),bool)
    for x in range(cx-ov,cx+ov+1): m[top(x):top(x)+9,x]=True
    for x in range(cx-hw,cx+hw+1): slag(c,x,top(x)+9,x,top(x)+12)
    def kl(x,y,d):
        s_=x-cx; t=0 if s_<5 else 1
        if d>20: t+=1
        if s_>ov-6: t=2
        if (d*(3 if s_>=5 else 5)+x*2)%29==0: t+=1
        return SNEEUW[min(3,t)]
    volume(c,m,24,kl,SNEEUW[4]); g=C(W,H)
    for y,x in zip(*np.nonzero(m)): d=y-top(x); s_=x-cx; rag=[0,1,2,2,1,0,1,3,2,1][x%10]//2; g.p(x,y,SNEEUW[0 if s_<5 else 1] if d<4+rag else SNEEUW[2] if d<5+rag else L[4] if d in (5+rag,8) else L[1 if s_<5 else 2])
    g.outline(SNEEUW[4]); c.at(g,0,0)
    if mart:
        c.r(cx-19,42,cx+19,55,HOUT[4]); c.r(cx-18,43,cx+18,54,KALK[1]); c.r(cx-18,43,cx+18,43,WIT); letters(c,cx-13,45)
        for j in range(9):
            for x in range(cx-hw+1-j//3,cx+hw+j//3): q=(x//8)%2; f=j>5; c.p(x,57+j,(BLW[2] if f else BLW[1] if j>1 else BLW[0]) if q else (KALK[2] if f else WIT))
        c.r(cx-hw+1,56,cx+hw-1,56,BLW[4]); c.r(cx-hw-2,66,cx+hw+2,66,BLW[4]); ingang(c,cx,81,10,13)
    else:
        venster(c,cx-4,41,9,8,L,False,True); huisdeur(c,cx,80,L,19); c.r(cx-9,81,cx+9,82,SNEEUW[0]); c.r(cx-9,83,cx+9,83,SNEEUW[2]); c.r(cx-10,84,cx+10,84,STEEN[4])
        for x in (cx-hw+7,cx+hw-15): venster(c,x,60,8,8,L,False,True)
    return c
def ijsgym():
    """Ice-gym: besneeuwde hal, gevel van ijsblokken met een sneeuwkristal"""
    W,H=128,112; c=C(W,H); cx=64; y=dak(c,5,16,W-10,18,18,SNEEUW,8); romp(c,8,y,W-16,105-y,IJS)
    for x in (22,W-33): venster(c,x,76,11,13,BLW,False)
    for x in range(6,W-6,5): n=[4,7,3,6,5][x//5%5]; c.r(x,y,x+2,y+n-2,IJS[0]); c.r(x+1,y+n-1,x+1,y+n,IJS[2])
    for x in (12,38,W-46,W-20): c.r(x-1,y+1,x+8,104,IJS[4]); c.r(x,y+2,x+7,103,IJS[1]); c.r(x,y+2,x+2,103,IJS[0]); c.r(x+6,y+2,x+7,103,IJS[2]); c.r(x-3,y,x+10,y+5,IJS[4]); c.r(x-2,y+1,x+9,y+3,SNEEUW[0]); c.r(x-2,y+4,x+9,y+4,SNEEUW[2]); c.r(x-3,98,x+10,104,IJS[4]); c.r(x-2,99,x+9,103,IJS[2]); c.r(x-2,99,x+9,100,IJS[0])
    gevel(c,cx,[4,8,12,16,19,21,23,24,24,24,24],26,105,16,SNEEUW,SNEEUW,IJS); 
    for y in range(-15,16):
        for x in range(-15,16):
            d=math.hypot(x,y)
            if d<=15.2: c.p(cx+x,51+y,IJS[4] if d>14 else IJS[0 if x+y<0 else 2] if d>12 else BLW[3 if x+y>4 else 2])
    for a in range(6):
        t=a*math.pi/3+math.pi/2; ca,sa=math.cos(t),math.sin(t)
        for i in range(0,23): c.p(round(cx+ca*i/2),round(51+sa*i/2),WIT)
        for s in (-1,1):
            for i in range(8): u=t+s*1.0; c.p(round(cx+ca*6+math.cos(u)*i/2),round(51+sa*6+math.sin(u)*i/2),WIT)
    c.r(cx-13,74,cx+13,104,IJS[4]); c.r(cx-12,75,cx-1,103,BLW[2]); c.r(cx+1,75,cx+12,103,BLW[2]); c.r(cx-12,75,cx+12,77,BLW[3])
    for x in (-10,-6,5,9): c.r(cx+x,78,cx+x+1,103,BLW[1])
    ball(c,cx,90,5); c.r(cx-17,104,cx+17,106,SNEEUW[0]); c.r(cx-17,107,cx+17,108,SNEEUW[2]); c.r(cx-18,109,cx+18,109,IJS[4]); return c
def sneeuwpop():
    c=C(16,32)
    for cy,r in ((23,7),(12,5)):
        for y in range(-r,r+1):
            for x in range(-r,r+1):
                if math.hypot(x,y)<=r+.3: c.p(8+x,cy+y,SN[0 if x+y<1 else 1 if x+y<r else 2])
    c.outline(SN[4]); c.r(5,2,11,6,ROOD[4]); c.r(6,3,10,5,ROOD[1]); c.r(3,7,13,7,ROOD[4]); c.p(6,11,ZWART); c.p(10,11,ZWART); c.r(8,13,10,13,TEJA[1]); c.r(4,17,12,18,ROOD[2]); c.r(11,18,12,22,ROOD[1]); return c
def ijspegel(seed=0):
    """groep ijskristallen"""
    c=C(32,40); r=random.Random(seed)
    for x,w,h in ((8,5,20),(24,4,16),(16,6,33)):
        for y in range(38-h,38):
            v=(y-38+h)/h; k=int(w*min(1,v*2.6))
            for i in range(-k,k+1): c.p(x+i,y,IJS[0 if i<-k*.3 else 1 if i<k*.35 else 2])
            c.p(x-k-1,y,IJS[4]); c.p(x+k+1,y,IJS[4]); c.p(x+int(k*.35),y,IJS[3])
    c.r(2,38,29,38,IJS[4]); c.los=True; return c
# ---- rode lagune
def geiser(fase=0):
    """stoompluim uit een kratertje"""
    c=C(32,64); r=random.Random(fase)
    for y in range(-5,6):
        for x in range(-13,14):
            d=(x/13)**2+(y/5)**2
            if d<=1: c.r(16+x,55+y,16+x,57+y,LIP[2 if x<5 else 3]); c.p(16+x,55+y,LIP[0] if d>.5 else LIP[4])
    pluf=((16,49,4),(15,43,5),(18,37,6),(13,31,6),(18,26,7),(11,21,7),(20,16,8),(13,10,8),(22,8,6)); m=np.zeros((64,32),bool); yy,xx=np.mgrid[0:64,0:32]
    for x,y,q in pluf: m|=(xx-x)**2+(yy-y)**2<=q*q
    m[54:]=False; c.a[m]=(*WIT,255)
    for dy,dx,q in ((-2,-3,1),(-1,-1,2)): z=m&~sh(m,dy,dx); c.a[z]=(*SN[q],255)          # één schaduwkant voor de hele pluim
    for x,y,q in pluf[2:7:2]:
        for a_ in range(10,80,6): t=math.radians(a_); X,Y=int(x+math.cos(t)*q*.7),int(y+math.sin(t)*q*.7); m[min(63,Y),min(31,X)] and c.p(X,Y,SN[2])
    return c
def rotsboom(W=64,H=72):
    """door de wind uitgesleten rots: smalle voet, brede kop"""
    c=C(W,H); R=LIP; cx=W/2
    for y in range(4,H-4):
        v=(y-4)/(H-9); k=26*math.sqrt(max(0,1-((.3-v)/.3)**2)) if v<.3 else 26-17*min(1,(v-.3)/.32)**.8 if v<.62 else 9+9*((v-.62)/.38)**2.2; k=int(k+1.5*math.sin(y*.9)); o=int(3*math.sin(v*5))
        for x in range(-k,k+1):
            u=x/max(1,k); t=(0 if u<.2 else 1) if v<.18 else 0 if u<-.6 else 1 if u<.1 else 2 if u<.65 else 3
            if v>.2 and (y+int(2*math.sin(x*.35)))%9==0: t=min(3,t+1)
            if .32<v<.55: t=min(3,t+1)
            c.p(int(cx+x+o),y,R[t])
    c.outline(R[4]); return c
def modderpoel():
    c=C(32,24)
    for y in range(-10,11):
        for x in range(-15,16):
            d=(x/15)**2+(y/10)**2
            if d<=1: c.p(16+x,12+y,LIP[0] if d>.72 and y<5 else LIP[1] if d>.72 else LIP[4] if d>.6 else STEEN[2])
    for x,y,q in ((11,12,3),(20,9,2),(19,15,3)):
        for j in range(-q,q+1):
            for i in range(-q,q+1):
                d=math.hypot(i,j)
                if d<=q: c.p(x+i,y+j,STEEN[3] if d>q-1 else STEEN[1])
        c.p(x-1,y-1,WIT)
    return c
if __name__=='__main__':
    B=[('b',bergwoning(BAKS,TURK)),('b2',bergwoning(BAKS,ROOD,2,dak_='was')),('b3',bergwoning(ROZE,BLW,2,dak_='luik')),('b4',bergwoning(KALK,TURK)),('ch',cholet()),('st',kabelstation()),('cab',cabine()),('m',mast()),('kr',kraam()),('kr2',kraam(BLW,2)),('f',fontein()),('ap',apacheta()),('chu',chullpa()),('g',grotmond(KLEI)),('bo',bordje()),('it',item()),('k',kei(KLEI)),('k2',kei(KLEI,1,2,32,32)),('po',pol(ICHU)),('den',den()),('chal',chalet()),('cm',chalet(BLW,True)),('ij',ijsgym()),('sp',sneeuwpop()),('ip',ijspegel()),('ge',geiser()),('rb',rotsboom()),('mp',modderpoel())]
    v=C(560,440); v.r(0,0,560,440,ANDES[1]); v.r(0,300,560,440,SN[1]); x=y=6; h=0
    for n,o in B:
        if n=='den': x=6; y=306; h=0
        if x+o.w>552: x=6; y+=h+8; h=0
        v.at(o,x,y); x+=o.w+8; h=max(h,o.h)
    Image.fromarray(v.a).convert('RGB').resize((1680,1320),0).save(sys.argv[1])
