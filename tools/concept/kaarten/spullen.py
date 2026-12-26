"""Marktkramen, waar, bloembakken en straatspullen voor La Caltura (26 dec), opnieuw getekend na Jordi: 'de tenten lijken onafgemaakt en de spullen
die ze verkopen zijn 2d, evenals de bloemen perkjes'. Regels: elk ding heeft een bovenkant, een voorkant, een eigen rand en een schaduw waar het op staat;
alles past in vakken van 8 of 16 px, zodat gelijke spullen op de kaart gelijke tegels zijn (dan hoeft er niets samengevoegd te worden en ontstaan er geen vlekjes).
python3 spullen.py <uit.png>  = proefvel"""
import markt
from markt import *
RAND=HOUT[4]
import kleurset
BLAD_=hx('80d058','80d058','48a050','287050','482838')
def ell(c,cx,cy,rx,ry,f):
    """ellips; f(d,i,j) geeft een kleur (of None)"""
    for j in range(-int(ry)-1,int(ry)+2):
        for i in range(-int(rx)-1,int(rx)+2):
            d=math.hypot(i/rx,j/ry)
            if d<=1: k=f(d,i,j); k is not None and c.p(int(cx+i),int(cy+j),k)
VRUCHT=('.xxxx.','xabbcx','xbbbcx','xbbccx','xcccdx','.xxxx.')
def vrucht(c,x,y,R):
    """rond stuk fruit van 6x6 met eigen rand, glans en schaduwkant"""
    for j,r in enumerate(VRUCHT):
        for i,q in enumerate(r):
            if q!='.': c.p(x+i,y+j,R[4] if q=='x' else R['abcd'.index(q)])
def krat(c,x,y,w=16,h=6,d=4):
    """open houten krat: dikke bovenrand rondom een donkere binnenkant, voorkant van twee planken. y = achterrand"""
    c.r(x,y,x+w-1,y+d+h,RAND); c.r(x+1,y+1,x+w-2,y+d+h-1,PLANK[1]); c.r(x+1,y+1,x+w-2,y+1,PLANK[0]); c.r(x+2,y+2,x+w-3,y+d-1,HOUT[3])
    c.r(x+1,y+d,x+w-2,y+d,PLANK[0]); c.r(x+1,y+d+h//2+1,x+w-2,y+d+h//2+1,PLANK[3]); c.r(x+w-2,y+d,x+w-2,y+d+h-1,PLANK[2])
def krat_fruit(c,x,y,R):
    """krat met een berg fruit; y = onderrand"""
    krat(c,x,y-9,16,5,4)
    for a,b in ((5,-15),(2,-12),(8,-12),(0,-9),(5,-9),(10,-9)): vrucht(c,x+a,y+b,R)
    c.r(x+1,y-4,x+14,y-4,PLANK[0]); c.r(x+1,y-3,x+14,y-1,PLANK[1]); c.r(x+1,y-2,x+14,y-2,PLANK[2]); c.r(x,y-4,x,y,RAND); c.r(x+15,y-4,x+15,y,RAND)
def pot_(c,x,y,R=TEJA,B=TURK):
    """aardewerken pot: je kijkt in de hals, buik met glans, geverfde band"""
    P_=(3,3,4,5,6,6,6,6,5,4,4); cx=x+7.5
    for j,k in enumerate(P_):
        Y=y-len(P_)+1+j; a,b=int(cx-k+.5),int(cx+k)
        for X in range(a-1,b+2):
            u=(X-cx)/k; e=X<a or X>b or j==len(P_)-1; c.p(X,Y,R[4] if e else (B if j in(5,6) else R)[0 if -.7<u<-.3 and 2<j<8 else 1 if u<.3 else 2 if u<.72 else 3])
    ell(c,x+7.5,y-12,5,2.4,lambda d,i,j: R[4] if d>.82 else R[1] if d>.55 or j>0 else DONK[2]); c.r(x+4,y-13,x+10,y-13,R[0]); c.r(x+5,y-12,x+10,y-12,DONK[1])
HOED=('.....xxxxxx.....','....xaaaabbx....','...xaabcbbbcx...','...xaabbbbccx...','...xrrrrrssx....'.replace('sx....','ssx...'),'.xxxrrrrrsssxxx.','xaaaxxxxxxxxbbcx','xaabbbbbbbbbbccx','xabbbbbbbbbbcccx','.xxcbbbbbbcccxx.','...xxxxxxxxxx...')
def tek(c,x,y,rijen,kl):
    """letterlijk getekend plaatje: één teken per pixel; y = onderrand"""
    for j,r in enumerate(rijen):
        for i,q in enumerate(r):
            if q!='.': c.p(x+i,y-len(rijen)+1+j,kl[q])
def hoed_(c,x,y,R=OKER,B=ROOD): tek(c,x,y,HOED,dict(x=R[4],a=R[0],b=R[1],c=R[2],r=B[1],s=B[2]))
def bal_(c,x,y):
    """de echte Poké Ball uit de game, op een houten blokje"""
    from PIL import Image
    im=Image.open(__file__.split('tools/')[0]+'graphics/object_events/pics/misc/ball_poke.png'); a=np.array(im)[:32,:16]; p=im.getpalette()
    c.r(x+1,y-5,x+14,y,RAND); c.r(x+2,y-4,x+13,y-3,PLANK[0]); c.r(x+2,y-2,x+13,y-1,PLANK[2])
    for j,i in zip(*np.nonzero(a)):
        q=tuple(p[a[j,i]*3:a[j,i]*3+3]); r,g,b=q
        if r>g+30: q=ROOD[0] if r+g+b>440 else ROOD[1] if r>190 else ROOD[2] if r>120 else RAND      # het rood van de bal blijft rood in het palet van de waar
        c.p(x+int(i),y-30+int(j)-3,q)
BLOEMKOP=('.xx.','xabx','xbcx','.xx.')
def kop(c,x,y,R):
    """bloem van 5x5: vier blaadjes met een hart"""
    for i,j in ((1,0),(2,0),(3,0),(0,1),(0,2),(0,3),(4,1),(4,2),(4,3),(1,4),(2,4),(3,4),(1,1),(2,1),(3,1),(1,2),(3,2),(1,3),(2,3),(3,3)): c.p(x+i,y+j,R[3] if i==4 and j==3 or j==4 else R[2] if i==4 or j==3 else R[0] if i+j<3 else R[1])
    c.p(x+2,y+2,OKER[0] if R is not GEELR and R is not OKER else HOUT[2])
def blad_(c,x0,x1,y0,y1,seed=0):
    """bolle bos bladeren: licht bovenop, donker onderin, eigen rand"""
    for x in range(x0,x1+1):
        a=min(x-x0,x1-x); t=y0+(2 if a==0 else 1 if a<2 else 0)+((x-x0)%4==3); c.p(x,t-1,BLAD[4])
        for y in range(t,y1+1):
            v=(y-y0)/(y1-y0+1); k=(x*3+y*5)%8; c.p(x,y,BLAD[4] if a==0 else BLAD[0 if v<.35 and k in(0,3) else 1 if v<.45 else 2 if k not in(1,) or v<.7 else 3])
def bloempot_(c,x,y,R=MAGR,P_=TEJA):
    """bos bloemen in een pot van 16 breed"""
    c.r(x+3,y-6,x+12,y,P_[4]); c.r(x+4,y-5,x+11,y-1,P_[2]); c.r(x+4,y-5,x+6,y-1,P_[1]); c.r(x+2,y-8,x+13,y-5,P_[4]); c.r(x+3,y-7,x+12,y-6,P_[1]); c.r(x+3,y-7,x+7,y-7,P_[0])
    blad_(c,x+1,x+14,y-14,y-8)
    for a,b in ((1,-15),(9,-15),(5,-17),(5,-12)): kop(c,x+a,y+b,R)
def steen_(c,x,y,R):
    """evolutiesteen: geslepen kristal met vlakken, op een kussentje in een bakje"""
    c.r(x+1,y-6,x+14,y,RAND); c.r(x+2,y-5,x+13,y-4,KALK[1]); c.r(x+2,y-3,x+13,y-1,KALK[2]); c.r(x+2,y-1,x+13,y-1,KALK[3])
    V=(2,3,4,5,5,5,5,4,3,2,1)                                  # halve breedte per rij
    for j,k in enumerate(V):
        Y=y-14+j
        for i in range(-k-1,k+1):
            e=i in(-k-1,k) or j==len(V)-1; u=(i+.5)/k
            t=0 if j<4 and abs(u)<.45 else 0 if u<-.35 and j<4 else 1 if u<-.35 else 1 if j<4 else 2 if u<.35 else 3
            c.p(x+7+i+1,Y,R[4] if e else R[t])
        if j==0: c.r(x+6,Y-1,x+9,Y-1,R[4])
    c.r(x+6,y-12,x+7,y-12,WIT); c.p(x+5,y-11,WIT)
def spies_(c,x,y):
    """bak gloeiende kolen met een rooster en twee spiesen erop; de spiesen steken voorover"""
    c.r(x,y-9,x+15,y,DONK[2]); c.r(x,y-8,x+15,y-8,STEEN[1]); c.r(x,y-7,x+15,y-4,DONK[1]); c.r(x,y-3,x+15,y-3,STEEN[2]); c.r(x,y-2,x+15,y-1,STEEN[3])
    for i in range(16): (i%4<2) and c.r(x+i,y-7,x+i,y-5,ROOD[2] if i%8<2 else OKER[2])
    for a in (1,9):
        c.r(x+a+2,y-15,x+a+2,y-1,HOUT[0]); c.r(x+a+3,y-3,x+a+3,y-1,HOUT[3])
        for b,Q in ((-14,TEJA),(-10,GRAS),(-7,TEJA)): h=3 if Q is TEJA else 2; c.r(x+a,y+b,x+a+5,y+b+h,RAND); c.r(x+a+1,y+b,x+a+4,y+b+h-1,Q[2]); c.r(x+a+1,y+b,x+a+2,y+b,Q[0]); c.r(x+a+1,y+b+1,x+a+2,y+b+h-1,Q[1])
def doek_(c,x,y,A=(ROOD,OKER,GRAS)):
    """drie rollen stof op elkaar: elke rol rond (licht boven, donker onder), met de opgerolde kop aan de rechterkant"""
    for R,X,Y in ((A[2],x+1,y-3),(A[1],x+1,y-8),(A[0],x+1,y-13)):
        c.r(X,Y,X+13,Y+5,R[4]); 
        for q,t in enumerate((0,1,1,2)): c.r(X+1,Y+1+q,X+8,Y+1+q,R[t])
        for a in (3,6): c.r(X+a,Y+1,X+a,Y+3,KALK[0]); c.p(X+a,Y+4,KALK[1])                              # geweven strepen lopen om de rol heen
        c.r(X+10,Y+1,X+12,Y+4,KALK[0]); c.r(X+11,Y+2,X+12,Y+3,R[1]); c.p(X+11,Y+3,R[4]); c.p(X+13,Y+0,(0,0,0,0)) if 0 else None
WAAR=dict(fruit=lambda c,x,y,i: krat_fruit(c,x,y,(OKER,ROOD,GRAS)[i%3]),pot=lambda c,x,y,i: pot_(c,x,y,TEJA,(TURK,KALK)[i%2]),hoed=lambda c,x,y,i: hoed_(c,x,y,(OKER,HOUT)[i%2],(ROOD,TURK)[i%2]),bal=lambda c,x,y,i: bal_(c,x,y),
 bloem=lambda c,x,y,i: bloempot_(c,x,y,(MAGR,GEELR)[i%2]),steen=lambda c,x,y,i: steen_(c,x,y,(ROOD,BLW,GEELR)[i%3]),gril=lambda c,x,y,i: spies_(c,x,y),doek=lambda c,x,y,i: doek_(c,x,y,((ROOD,OKER,GRAS),(GRAS,ROOD,OKER))[i%2]))
def kraam(K=ROOD,s='fruit',W=48,vorm='luifel'):
    """marktkraam: zeil met nok en vier vlakken, golvende voorrand, vier palen tot op de grond, toonbank met een blad waar de waar op staat"""
    c=C(W,64); m=W/2; T,NOK,R=2,11,29; ins=11
    c.r(5,34,W-6,45,DONK[1]); c.r(5,34,W-6,38,DONK[2])                      # schaduw onder het zeil
    c.r(3,45,W-4,62,RAND); c.r(4,46,W-5,54,PLANK[1]); c.r(4,46,W-5,46,PLANK[0]); c.r(4,55,W-5,55,PLANK[0]); c.r(4,56,W-5,61,HOUT[2])      # blad en voorkant
    for x in range(8,W-8,8): c.r(x,57,x,61,HOUT[3]); c.r(x+1,57,x+1,61,HOUT[1])
    c.r(4,56,W-5,56,HOUT[3]); c.r(4,61,W-5,61,HOUT[3])
    for i,x in enumerate(range(8,W-15,16)): c.r(x+2,54,x+15,54,PLANK[2]); WAAR[s](c,x,53,i)              # schaduw op het blad, dan de waar
    for x in (2,W-6): c.r(x-1,33,x+4,62,RAND); c.r(x,33,x+3,61,HOUT[1]); c.r(x,33,x,61,HOUT[0]); c.r(x+3,33,x+3,61,HOUT[2])
    w=[KALK[0],KALK[0],KALK[1],KALK[2],KALK[3]]; k_=[K[0],K[0],K[1],K[2],K[3]]
    v=lambda x,y,st,t: c.p(x,y,(k_ if st else w)[t]); eff=vorm=='zeil'
    for y in range(T,R+1):
        e=max(1,4-(y-T))
        for x in range(e,W-e):
            u=x+.5-m; l=x<m
            if vorm=='punt':                                   # vier vlakken naar één punt
                q=(y-T+1)/(NOK+4-T); f=(m-1)*max(0,(y-T-2))/(R-T-2); rn=(m-1)*min(1,(y-T+1)/(NOK-T))
                if abs(u)>rn: continue
                st=(x//8)%2==0
                if abs(u)<=f: v(x,y,int((u/max(f,1)+1)*2.5)%2==0,2 if y<R-3 else 3)
                else: v(x,y,int(max(0,min(.99,((y-T+1)/max(abs(u),1)*(m-1)-(NOK-T))/(R-2-NOK)))*4)%2==0,1 if l else 4)      # ook op de zijkanten lopen de banen naar de punt
                if abs(abs(u)-f)<.75: c.p(x,y,K[1] if l else K[3])
                continue
            hip=ins*(y-T+1)/(NOK-T) if y<NOK else ins*(R+1-y)/(R+1-NOK); st=eff or (x//8)%2==0; zij=min(x,W-1-x)<hip
            if zij: v(x,y,eff or ((y-T)//5)%2==0,1 if l else 4)
            else: v(x,y,st,1 if y<NOK else 2 if y<R-3 else 3)
            if abs(min(x,W-1-x)-hip)<.75: c.p(x,y,K[1] if l else K[3])
    if vorm!='punt': c.r(ins,NOK-1,W-1-ins,NOK-1,K[0]); c.r(ins,NOK,W-1-ins,NOK,K[3])
    for x in range(1,W-1):                                      # hangende golvende rand met plooischaduw
        n=(5,6,7,7,7,7,6,5)[x%8]; c.p(x,R+1,K[3])
        for j in range(2,n): v(x,R+j,not((x//8)%2==0) if not eff else True,1 if j<3 else 2 if j<n-1 and x%8<6 else 3)
        c.p(x,R+n,K[4])
    if vorm=='punt': c.r(int(m)-1,0,int(m),T+2,K[2])
    for y in range(T,R+7):                                      # sluitende rand om het hele zeil
        xs=np.flatnonzero(c.a[y,:,3])
        if len(xs): c.p(max(0,xs[0]-1),y,K[4]) if y<=R+5 else 0; c.p(min(W-1,xs[-1]+1),y,K[4]) if y<=R+5 else 0
    b=c.a[...,3]>0; 
    for x in range(W):
        ys=np.flatnonzero(b[:,x]); ys[0]>0 and c.p(x,ys[0]-1,K[4])
    kleurset.tuin(c,38); c.merk=s; return c
def kleed(s='pot',R=MAGR,W=48):
    """kleed op de grond: geweven banden, omgeslagen hoek, franje, en de waar staat er echt op"""
    c=C(W,32); c.r(1,9,W-2,29,R[4]); c.r(2,10,W-3,27,R[1]); c.r(2,28,W-3,28,R[3]); c.r(2,10,W-3,10,R[0])
    for y in (12,24): c.r(2,y,W-3,y+1,R[2]); [c.p(x,y+(x//2)%2,R[3]) for x in range(2,W-2,2)]
    for x in range(2,W-2): c.p(x,30,R[2] if x%2 else R[4]); x%2 and c.p(x,31,R[3])
    for i,x in enumerate(range(8,W-8,16)): c.r(x+3,23,x+15,24,R[3]); WAAR[s](c,x,22,i)
    c.merk=s; return c
def kar():
    """handkar schuin van boven: bak met rand en binnenkant, fruitberg, wielen met naaf, handvatten"""
    c=C(48,48)
    for cx in (12,30):
        for j in range(-7,8):
            for i in range(-7,8):
                d=math.hypot(i,j)
                if d<7.6: c.p(cx+i+(0),39+j,RAND if d>6.4 or 4<d<4.9 else HOUT[0] if d>4.6 and i+j<0 else HOUT[1] if d>4.6 else HOUT[0] if i==0 or j==0 or d<1.6 else HOUT[3])
    c.r(38,27,47,30,RAND); c.r(38,28,46,28,HOUT[0]); c.r(38,29,46,29,HOUT[2])
    c.r(1,20,40,36,RAND); c.r(2,21,39,28,PLANK[1]); c.r(2,21,39,21,PLANK[0]); c.r(4,23,37,28,HOUT[3])
    c.r(2,29,39,29,PLANK[0]); c.r(2,30,39,35,HOUT[1]); c.r(2,32,39,32,HOUT[3]); c.r(2,35,39,35,HOUT[2])
    for x in (10,30): c.r(x,30,x+1,35,HOUT[2])
    for k,(y,a,b) in enumerate(((8,14,24),(12,9,29),(16,6,34),(20,3,35),(23,5,33))):
        for i,x in enumerate(range(a,b,5)): vrucht(c,x,y,(OKER,TEJA,GRAS)[(i+k)%3])
    c.r(2,28,39,28,PLANK[0]); c.r(2,29,39,29,PLANK[1]); c.merk='fruit'; return c
def kratten(R=GRAS):
    """drie kratten fruit, één bovenop"""
    c=C(32,32); krat_fruit(c,0,31,OKER); krat_fruit(c,16,31,R); krat_fruit(c,8,18,ROOD); c.r(9,19,22,19,HOUT[3]); return c
def bak(R=MAGR,W=32):
    """stenen bloembak: dikke rand van boven, aarde, bolle beplanting die over de rand hangt, voorkant met blokken en een voet"""
    c=C(W,32); c.r(0,16,W-1,30,KEI[4]); c.r(1,17,W-2,21,KEI[0]); c.r(3,18,W-4,20,HOUT[3]); c.r(1,22,W-2,28,KEI[1]); c.r(1,22,W-2,22,KEI[2]); c.r(1,27,W-2,28,KEI[2]); c.r(W-3,22,W-2,28,KEI[3])
    for x in (8,16,24): c.r(x,23,x,26,KEI[2])
    c.r(1,29,W-2,29,KEI[3])
    for x in (0,16): blad_(c,x+1,x+14,9,20,x)
    c.r(1,21,W-2,21,KEI[0])
    for x in (0,16):
        for a,b,Q in ((1,7,R),(9,8,GEELR),(5,4,GEELR),(5,12,R),(10,14,R),(1,14,GEELR)): kop(c,x+a,y_:=b,Q)
    c.merk='bak'; return c
def perk(R=ROOD,W=32):
    """verhoogd bloembed: stenen bak met een lichte bovenrand en een donkerder voorkant, bolle beplanting die eroverheen groeit"""
    c=C(W,32); D=KEI[4]
    c.r(0,10,W-1,31,D); c.r(1,11,W-2,24,KEI[0]); c.r(3,13,W-4,21,D)                                       # rand van boven
    c.r(1,25,W-2,30,KEI[2]); c.r(1,24,W-2,24,KEI[2])
    for x in range(0,W,8): c.r(x+7,25,x+7,30,D); c.r(x+1,25,x+6,25,KEI[0]); c.r(x+7,22,x+7,23,KEI[2])      # blokken aan de voorkant
    for x in (0,W-1): c.r(x,10,x,31,D)
    blad_(c,3,28,7,20)
    for x in range(4,28,3): c.p(x,20,BLAD_[2]); c.p(x+1,21,BLAD_[2])
    for a,b,Q in ((5,4,R),(12,2,GEELR),(19,4,R),(23,9,GEELR),(4,11,GEELR),(10,9,R),(16,12,GEELR),(22,15,R)): kop(c,a,b,Q); c.r(a+1,b+5,a+3,b+5,BLAD_[2])      # elke bloem werpt schaduw op het blad
    c.merk='perk'; return c
def ton(c,x,y):
    """ton van 16 breed: rond deksel van boven, bolle duigen, twee ijzeren banden. y = onderrand"""
    for i in range(16):
        u=abs(i-7.5)/7.5; b=int(2.6*(1-math.sqrt(max(0,1-u*u*.96)))+.5); t=0 if 2<i<5 else 1 if i<9 else 2 if i<13 else 3
        c.r(x+i,y-13,x+i,y-b,RAND if i in(0,15) else PLANK[t]); c.p(x+i,y-b,RAND)
        if i not in(0,15):
            i%4==3 and c.r(x+i,y-12,x+i,y-b-1,PLANK[min(3,t+1)])
            for q in (4,9): c.r(x+i,y-b-q,x+i,y-b-q+1,(STEEN[1] if t<1 else STEEN[2] if t<2 else STEEN[3])); c.p(x+i,y-b-q+2,HOUT[3])
    ell(c,x+7.5,y-13,8,3.4,lambda d,i,j: RAND if d>.88 else PLANK[0] if d>.66 else HOUT[2] if j<0 else HOUT[1]); c.r(x+0,y-13,x,y-13,RAND)
def vaten():
    """drie tonnen, twee voor en één achter"""
    c=C(32,40); ton(c,8,25); ton(c,0,38); ton(c,16,38); c.r(15,37,16,38,RAND); return c
def bank():
    """houten bank: rugleuning op twee stijlen, zitting met een blad van boven en een voorkant, poten"""
    c=C(32,24)
    for x in (3,25): c.r(x,3,x+3,22,RAND); c.r(x+1,4,x+2,21,HOUT[2])
    c.r(1,2,30,9,RAND); c.r(2,3,29,4,PLANK[0]); c.r(2,5,29,5,PLANK[2]); c.r(2,6,29,7,PLANK[1]); c.r(2,8,29,8,PLANK[2])
    c.r(1,11,30,18,RAND); c.r(2,12,29,13,PLANK[0]); c.r(2,14,29,14,PLANK[2]); c.r(2,15,29,15,PLANK[0]); c.r(2,16,29,17,HOUT[2])
    for x in (3,25): c.r(x,18,x+3,22,RAND); c.r(x+1,18,x+2,21,HOUT[1])
    return c
def parasol(K=ROOD):
    """terrastafel van boven met losse krukken en een parasol met acht banen, elk met een lichte en een donkere kant"""
    c=C(48,48)
    KRUK=('..xxxxxx..','.xaaaabbx.','xaabbbbbcx','xbbbbbbccx','.xxxxxxxx.','.xhhhhhix.','.xhxxxxix.','.xhx..xix.','..x....x..')
    for x in (0,38): tek(c,x,46,KRUK,dict(x=RAND,a=K[0],b=K[1],c=K[2],h=HOUT[1],i=HOUT[2]))
    c.r(21,40,26,46,RAND); c.r(22,40,23,45,HOUT[1]); c.r(24,40,25,45,HOUT[2])
    ell(c,23.5,37,12,6.4,lambda d,i,j: RAND); ell(c,23.5,35,12,6.4,lambda d,i,j: RAND if d>.86 else PLANK[0] if j<1 else PLANK[1])
    c.r(16,33,19,37,RAND); c.r(17,33,18,36,KALK[0]); c.r(28,34,31,38,RAND); c.r(29,34,30,37,TURK[1])
    c.r(22,20,25,36,RAND); c.r(23,20,23,36,HOUT[0]); c.r(24,20,24,36,HOUT[2])
    def baan(d,i,j):
        i+=.5; t=math.atan2((j+3)*1.7,i); q=int((t+math.pi)/(math.pi/4)); f=((t+math.pi)/(math.pi/4))%1; z=0 if q in(1,2) else 1 if q in(0,3) else 2 if q in(5,6) else 1
        if d>.93: return K[4]
        z=min(3,z+(f>.86)+(d>.84 and j>4)); return (K if q%2 else KALK)[z]
    ell(c,23.5,15,22.6,13.4,baan); c.r(22,8,25,13,K[4]); c.r(23,8,24,12,HOUT[0]); return spiegel(c,0)
def voet(c,x,y):
    """stenen voet van een paal, 8 breed"""
    c.r(x,y-6,x+7,y,KEI[4]); c.r(x+1,y-5,x+6,y-4,KEI[0]); c.r(x+1,y-3,x+6,y-1,KEI[2]); c.r(x+1,y-3,x+2,y-1,KEI[1])
def paal(c,x,y0,y1,K=ROOD): c.r(x+2,y0,x+5,y1,RAND); c.r(x+3,y0,x+3,y1,HOUT[0]); c.r(x+4,y0,x+4,y1,HOUT[1]); c.r(x+1,y0-2,x+6,y0+1,RAND); c.r(x+2,y0-1,x+5,y0,K[1]); c.r(x+2,y0-1,x+3,y0-1,K[0])
def slinger(W=80):
    """vlaggetjes tussen twee palen op een stenen voet; elk vlaggetje heel, met een lichte en een donkere helft"""
    c=C(W,64)
    for x in (0,W-8): voet(c,x,62); paal(c,x,4,57)
    n=(W-16)//8
    for i in range(n):
        x=8+i*8; z=min(i,n-1-i); y=(8,12,14,14,14,14)[min(z,5)]; dy=(4,2,0,0,0)[min(z,4)]*(1 if i<n/2 else -1)
        for q in range(8): Y=y+(dy*q//8 if dy>=0 else (-dy)*(7-q)//8); c.p(x+q,Y,RAND)
        R=(ROOD,OKER,BLAD_)[i%3]; Y=y+abs(dy)//2+1
        for j,(a,b) in enumerate(((1,6),(1,6),(1,6),(1,6),(1,6),(2,5),(2,5),(3,4))): c.r(x+a,Y+j,x+3,Y+j,R[1 if j else 0]); c.r(x+4,Y+j,x+b,Y+j,R[2]); c.p(x+a-1,Y+j,R[4]); c.p(x+b+1,Y+j,R[4])
        c.r(x+3,Y+8,x+4,Y+8,R[4])
    for x in (6,7,W-8,W-7): c.p(x,8,RAND)
    return spiegel(c,0)
def waslijn(W=80):
    """was aan de lijn: elk stuk doek met een omslag over de lijn, plooien en een golvende onderkant"""
    c=C(W,48)
    for x in (0,W-8): voet(c,x,46); paal(c,x,4,41,HOUT)
    c.r(7,8,W-8,8,RAND)
    for i,x in enumerate(range(8,W-8,16)):
        R=(ROOD,KALK)[i%2]
        for q in range(14):
            t=(0,0,1,1,2,3,1,0,1,1,2,3,1,2)[q]; e=26+(0,1,1,1,0,-1,0,1,1,1,0,-1,0,0)[q]; X=x+1+q; c.r(X,7,X,e,R[t]); c.r(X,7,X,8,R[0]); c.p(X,11,R[min(3,t+1)]); c.p(X,6,R[4]); c.p(X,e+1,R[4])
        c.r(x,7,x,26,R[4]); c.r(x+15,7,x+15,25,R[4])
        for q in (3,11): c.r(x+q,4,x+q+1,9,RAND); c.p(x+q,5,HOUT[0]); c.p(x+q,6,HOUT[0])
    return spiegel(c,0)
def vlagmast(R=ROOD):
    """vlaggenmast op een stenen voet, wapperend doek met plooien"""
    c=C(32,72); voet(c,4,70); c.r(6,3,9,65,RAND); c.r(7,3,7,65,HOUT[0]); c.r(8,3,8,65,HOUT[1]); c.r(5,0,10,4,RAND); c.r(6,1,9,3,OKER[1]); c.r(6,1,7,1,OKER[0])
    g=[0,0,1,1,2,2,2,1,1,0,0,-1,-1,-1,0,0,1,1,1,2]
    for i,d in enumerate(g):
        x=10+i; y=8+d; c.r(x,y-1,x,y+16,R[4]); t=2 if d>=2 else 0 if d<0 else 1; c.r(x,y,x,y+15,R[t]); c.r(x,y+5,x,y+10,KALK[min(t+(t==2),2)])
    c.r(30,9,30,26,R[4]); return c
def banier(R=ROOD):
    """staande banier: paal met voet, dwarshout met knoppen, doek met plooien en twee slippen"""
    c=C(16,56); voet(c,0,54); c.r(2,3,5,49,RAND); c.r(3,3,3,49,HOUT[0]); c.r(4,3,4,49,HOUT[1]); c.r(2,1,5,3,RAND); c.r(3,2,4,2,OKER[0])
    for x in range(6,15):
        t=(1,0,1,1,2,1,0,1,2)[x-6]; e=36-(3 if x in(10,) else 2 if x in(9,11) else 0); c.r(x,9,x,e,R[t]); c.p(x,e+1,R[4]); c.r(x,14,x,16,KALK[1 if t<2 else 2]); c.r(x,26,x,28,KALK[1 if t<2 else 2]); (x-6)%4==1 and c.r(x,20,x+1,22,OKER[1])
    c.r(5,9,5,36,R[4]); c.r(15,9,15,36,R[4]); c.r(1,5,15,9,RAND); c.r(2,6,14,6,HOUT[0]); c.r(2,7,14,8,HOUT[1]); return c
def bloempot(R=ROOD):
    """pot met bloemen, precies één cel: raakt zo nooit een muur of een ander voorwerp"""
    c=C(16,16); K=TEJA; c.r(3,8,12,15,K[4]); c.r(4,11,11,14,K[2]); c.r(4,11,6,14,K[1]); c.r(2,7,13,11,K[4]); c.r(3,9,12,10,K[1]); c.r(3,8,12,8,K[0]); c.r(4,7,11,8,K[3])
    blad_(c,1,14,3,8)
    for a,b in ((1,1),(9,1),(5,-1),(5,3)): kop(c,a,b,R)
    return c
def mast():
    """kabelbaanmast: rechte vakwerkpoten (elke 16 px gelijk), bovenbalk met rollen, betonnen voet"""
    c=C(32,96); I=IJZER; c.r(0,2,31,9,I[4]); c.r(1,3,30,4,I[0]); c.r(1,5,30,8,I[1]); c.r(1,8,30,8,I[2])
    for q in range(10,88):
        k=(q%16); a=4+int(k*7.6/15); 
        for s in (0,1): f=lambda v: v if not s else 31-v; [c.p(f(9+u),q,I[3]) if 0 else 0 for u in ()]; X=[f(9+int(k*13/15)+u) for u in (0,1)]; c.p(X[0],q,I[2] if s else I[3]); c.p(X[1],q,I[4])
    for x in (5,22): c.r(x,9,x+4,88,I[4]); c.r(x+1,9,x+1,88,I[0]); c.r(x+2,9,x+2,88,I[1]); c.r(x+3,9,x+3,88,I[2])
    c.r(1,11,30,17,I[4]); c.r(2,12,29,13,I[0]); c.r(2,14,29,16,I[1]); c.r(2,16,29,16,I[2])                  # tweede balk: elke kabel eindigt op een eigen balk
    for q in (40,72): c.r(10,q,21,q+2,I[4]); c.r(10,q+1,21,q+1,I[1])
    c.r(2,84,29,94,KEI[4]); c.r(3,85,28,87,KEI[0]); c.r(3,88,28,93,KEI[2]); c.r(3,88,9,93,KEI[1]); 
    for x in (5,22): c.r(x,80,x+4,86,I[4]); c.r(x+1,80,x+1,85,I[0]); c.r(x+2,80,x+2,85,I[1]); c.r(x+3,80,x+3,85,I[2])
    return kleurset.zet(c,'98a0b8>b8b0c0 585880>403858')
VEL=[lambda:kraam(ROOD,'fruit',64),lambda:kraam(BLW,'pot',48,'punt'),lambda:kraam(TURK,'doek',48,'zeil'),lambda:kraam(MAGR,'bloem',48),lambda:kraam(OKER,'gril',64),lambda:kraam(BLW,'bal',64),lambda:kraam(ROOD,'hoed',48,'zeil'),lambda:kraam(MAGR,'steen',64),lambda:kraam(OKER,'doek',48,'punt'),
 lambda:kleed('pot'),lambda:kleed('hoed',BLW),lambda:kleed('steen',TURK),kar,kratten,bak,lambda:bak(ROOD),perk,vaten,bank,parasol,lambda:parasol(BLW),bloempot,slinger,waslijn,vlagmast,lambda:vlagmast(TURK),banier,mast]
def _groen(f):
    def g(*a,**k): return kleurset.tuin(f(*a,**k))
    return g
kratten,perk,bloempot,kar,slinger,bak=[_groen(f) for f in (kratten,perk,bloempot,kar,slinger,bak)]
def _paal(f):
    def g(*a,**k): return kleurset.zet(f(*a,**k),'403858>482838 d8d0d8>b8b0c0 888098>b8b0c0 585880>482838')      # voet en touw in de donkere tint van het hout
    return g
vlagmast,banier,waslijn=[_paal(f) for f in (vlagmast,banier,waslijn)]
if __name__=='__main__':
    import sys
    from PIL import Image
    im=Image.new('RGB',(400,460),(224,200,120)); x=y=6; r=0
    for f in VEL:
        o=f(); 
        if x+o.w>396: x=6; y+=r+8; r=0
        q=Image.fromarray(o.a.astype('uint8'),'RGBA'); im.paste(q,(x,y),q); x+=o.w+8; r=max(r,o.h)
    im=im.crop((0,0,400,y+r+6)); im.resize((im.width*4,im.height*4),0).save(sys.argv[1])
