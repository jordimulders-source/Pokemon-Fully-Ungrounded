"""Spullen voor La Caltura r10 (30 dec), na Jordi: 'de cactussen en bankjes, de parasol, de kleding is allemaal teveel 2d plaatjes wat niet bij de rest past.
Het perspectief in de kraampjes is ook gek'. Regel, afgekeken van Slateport: je kijkt schuin van boven, dus alles heeft een groot bovenvlak en een smallere
voorkant. Ronde dingen lopen naar één punt bovenop (parasol, cactus), wat op tafel staat ligt op een vlak waar je op kijkt.
python3 spullen10.py <uit.png> = proefvel"""
import kleurset,spullen,spullen9
from spullen9 import *
h1=lambda s:hx(s)[0]
D,W_,G_=h1('482838'),h1('f8f8f8'),h1('b8b0c0')
R3=hx('f8a088','f06050','d03848'); B3=hx('98e0f8','50b0e8','3880d0'); O3=hx('f8e8a0','f8c868','e8b070'); N3=hx('80d058','48a050','287050'); H3=hx('e8b070','c08050','905840'); K3=hx('f8f8f8','f8f8f8','b8b0c0')
def parasol(K=R3):
    """terrasje: parasol van boven gezien (alle banen lopen naar de knop), tafelblad eronder en twee krukjes, elk met een bovenvlak"""
    c=C(48,48); m=23.5
    def schijf(cx,cy,rx,ry,dik,T,V):                             # rond blad met een rand
        for y in range(int(cy-ry)-1,int(cy+ry)+dik+2):
            for x in range(int(cx-rx)-1,int(cx+rx)+2):
                t=((x-cx)/rx)**2; 
                if t>1: continue
                q=ry*math.sqrt(1-t); a,b=round(cy-q),round(cy+q)
                if a<=y<=b+dik: c.p(x,y,D if y==a or y==b+dik or ((abs(x-cx)+1)/rx)**2>1 else (T[0] if x<cx else T[1]) if y<b else T[0] if y==b else V)
    c.r(21,40,26,46,D); c.r(22,40,23,45,H3[1]); c.r(24,40,25,45,H3[2])
    schijf(m,34,13.5,5.6,2,(H3[0],H3[0]),H3[2])
    for x in range(13,35): c.p(x,31,H3[2]) if ((x-m)/12)**2<.8 else 0      # schaduw van het doek op het blad
    c.r(16,31,31,32,H3[2]); c.r(22,28,25,36,D); c.r(23,28,23,35,H3[0]); c.r(24,28,24,35,H3[1])
    for x in (4.5,42.5):                                          # krukjes: rood kussen van boven
        for q in (-3,3): c.r(int(x+q),40,int(x+q)+1,45,D)
        schijf(x,38,4.6,2.7,2,(R3[0],R3[1]),R3[2])
    # het doek: grote ronde kap, knop iets boven het midden
    X,Y,rx,ry=23.5,14,15.8,13.6; hx_,hy=23.5,9.5
    vak=np.zeros((48,48),int)
    for y in range(0,31):
        for x in range(6,42):
            d=((x-X)/rx)**2+((y-Y)/ry)**2
            if d>1: continue
            a=math.atan2((y-hy)*1.12,x-hx_)/math.tau+1/16+.25; b=int(a*8)%8; f=(a*8)%1
            rand_=((x-X)/rx)**2+((y+3-Y)/ry)**2>1 and y>Y
            K_=K if b%2 else K3; t=2 if rand_ else 0 if (not b%2 or (y<Y-4 and x<X)) else 1; c.p(x,y,K_[t]); vak[y,x]=b+1
    for y in range(48):
        for x in range(48):
            if vak[y,x] and any(not(0<=y+j<48 and 0<=x+i<48) or not vak[y+j,x+i] for j,i in ((0,1),(0,-1),(1,0),(-1,0))): c.p(x,y,D)
            elif vak[y,x] and vak[y,x-1] and vak[y,x]!=vak[y,x-1] and y>Y-2 and ((x-X)/rx)**2+((y+3-Y)/ry)**2>1: c.p(x,y,D)
    c.r(22,7,25,11,D); c.r(23,8,24,9,W_); c.r(23,10,24,10,G_); c.merk='parasol'
    return kleurset.tuin(c)
def zuil(c,cx,yt,yb,r,bloem=False):
    """ronde cactuszuil van schuin boven: bolle kap waar de ribbels samenkomen, ribbels lopen door naar beneden, ronde voet"""
    ry=max(2.2,r*.62); n=5 if r>4 else 4 if r>3 else 3
    for x in range(int(cx-r)-1,int(cx+r)+2):
        t=(x-cx)/r
        if abs(t)>1: continue
        q=math.sqrt(1-t*t); a=round(yt+ry-ry*1.25*q); b=round(yb-ry+ry*q)
        for y in range(a,b+1):
            rand_=y==a or y==b or abs(x-cx)+1>r
            if y<yt+ry*1.5:                                       # kap: hoek rond de top
                v=max(.25,min(1,(y-yt+1.5)/(ry*1.5+1.5))); u=max(-1,min(1,t/math.sin(v*math.pi/2)))
            else: u=t
            f=((math.asin(u)/math.pi+.5)*n)%1; k=0 if u<-.25 else 1 if u<.45 else 2
            if f<.26 and r>2.5: k=min(2,k+1)
            elif u<.1 and .45<f<.75: k=0
            if y>=b-1: k=min(2,k+1)
            if r>3 and abs(f-.13)<.6/n and y>yt+2 and y%4==1 and u<.6 and y<b-1: k=3
            c.p(x,y,D if rand_ else (N3+[O3[0]])[k])
    if bloem: x,y=int(cx),round(yt); c.r(x-1,y-1,x+2,y+1,R3[2]); c.r(x-1,y-1,x+1,y,R3[0]); c.r(x,y,x+1,y,O3[0])
def cactus(n=0):
    """0 = zuil met twee armen, 1 = groepje bolcactussen, 2 = zuil met een bol ernaast"""
    c=C(16,32)
    if n==1: zuil(c,8,13,25,4.6,True); zuil(c,4,20,30,4,False); zuil(c,11.5,20,31,4.4,True); return kleurset.tuin(c)
    if n==0:
        zuil(c,7.5,3,30,3.6,True)
        for x,y0,y1 in ((1.5,9,17),(13.5,12,20)):                 # arm: elleboog in de zuil, dan omhoog met een eigen bolle kap
            a,b=(1,5) if x<8 else (10,14); c.r(a,y1-2,b,y1+2,D); c.r(a+(x<8),y1-1,b,y1,N3[0]); c.r(a+(x<8),y1+1,b,y1+1,N3[2]); zuil(c,x,y0,y1+1,2.1)
    else: zuil(c,5.5,4,28,4.6,True); zuil(c,11.5,21,31,4.2)
    return kleurset.tuin(c)
def zitbank():
    """houten bank in de hoek van Emerald: smalle rugleuning in de schaduw achter, breed licht zitvlak, dunne voorkant, armleuningen"""
    c=C(32,24)
    for x in (3,26): c.r(x,19,x+2,23,D); c.r(x+1,19,x+1,22,H3[2])
    c.r(2,2,29,9,D); c.r(3,3,28,3,O3[0]); c.r(3,4,28,8,H3[2]); c.r(3,6,28,6,D)          # rugleuning: lichte bovenrand, twee latten
    c.r(1,9,30,20,D); c.r(3,10,28,17,H3[0]); c.r(3,10,28,10,H3[1]); c.r(3,13,28,13,H3[1]); c.r(3,17,28,17,O3[0]); c.r(3,18,28,19,H3[2])
    for x in (0,29): c.r(x,6,x+2,20,D); c.r(x+1,7,x+1,16,O3[0]); c.r(x+1,17,x+1,19,H3[2])
    return kleurset.tuin(c)

def lap(c,x0,y0,b,h,A,banen=None,per=12,fase=0):
    """doek over de lijn, bol in de wind: ronde vouw bovenop, brede plooien, een golvende zoom met de onderkant in de schaduw"""
    for i in range(b):
        p=(i+fase)/per*math.tau; s=math.sin(p); yb=y0+h+round(1.2*math.cos(p)); x=x0+i; kant=i in(0,b-1)
        for y in range(y0,yb+1):
            q=(y-y0)/h; R=banen[min(len(banen)-1,int((y-y0-round(math.cos(p)*q))*len(banen)/h))] if banen else A
            k=0 if y<y0+2 else 2 if s>.35 and q>.18+.1*(s<.8) or y>=yb-1 else 0 if s<-.4 else 1
            c.p(x,y,D if kant or y==yb or y==y0 else R[k])
TRUI='''......xxx..xxx......
....xxaadxxdbbxx....
...xaaabxddxbbbbxx..
.xxaaabbbbbbbbbbbcx.
xaaabbbbbbbbbbbbbbcx
xaabbxabbbbbbbxbbbcx
xabbxxabbcbbbcxxbbcx
xbbx.xabbcbbbcx.xbcx
.xx..xabbcbbbcx..xx.
.....xabbcbbbcx.....
.....xabbbcbbcx.....
.....xabbbcbbccx....
.....xabbbcbbbcx....
.....xaabbccbbcx....
.....xbbbbbcbbcx....
......xcccxxccx.....
.......xxx..xx......'''.split('\n')
def trui(c,x0,y0,A):
    """trui aan de schouders: je kijkt van boven in de hals, mouwen hangen af, plooien in het lijf"""
    plak(c,x0,y0,TRUI,dict(x=D,a=A[0],b=A[1],c=A[2],d=H3[2]))
def was(W=80):
    """was aan een doorhangende lijn"""
    c=C(W,48)
    for x in (0,W-8): spullen.voet(c,x,46); spullen.paal(c,x,6,41,HOUT)
    m=(W-1)/2; lijn=lambda x: 9+round(3*(1-((x-m)/(m-7))**2))
    for x in range(7,W-7): c.p(x,lijn(x),D); c.p(x,(lijn(x)+lijn(min(W-8,x+1)))//2,D)
    trui(c,9,lijn(18)-1,R3); lap(c,31,lijn(40)-1,16,21,(W_,W_,G_),per=8,fase=1); lap(c,49,lijn(58)-1,21,18,O3,[O3,O3,R3,R3,O3,N3,O3,R3,R3,O3,O3],fase=4)
    for x in (13,24,33,43,52,66): y=lijn(x); c.r(x,y-2,x+1,y+2,D); c.r(x,y-1,x,y+1,O3[0])
    return kleurset.tuin(c)
# ---- kraam: waar op een tafelkleed waar je op kijkt. (x,y) = linksonder, 14 breed
def schaduw_(c,x0,x1,y): c.r(x0+2,y-2,x1+2,y,h1('e8b070')); c.r(x0+2,y+1,x1+1,y+1,h1('e8b070'))
def mandje(c,x,y,A):
    """ronde mand van boven: rieten rand, een berg losse bessen die erboven uitkomt, smalle voorkant"""
    schaduw_(c,x+2,x+12,y); m=x+6.5
    for j in range(-9,1):                                       # mand
        Y=y+j; 
        for i in range(14):
            t=(x+i-m)/7; q=math.sqrt(max(0,1-t*t)); a,b=round(y-6-4*q),round(y-3+3.4*q)
            if a<=Y<=b: c.p(x+i,Y,D if Y in(a,b) or i in(0,13) else H3[0] if Y<=round(y-6+3.6*q) else H3[1] if (i+j)%3 else H3[2])
    for X,Y in ((4,-14),(8,-14),(2,-11),(6,-12),(10,-11),(4,-9),(8,-9)):      # bessen van achter naar voren
        plak(c,x+X-1,y+Y,('.xxx.','xaabx','xabbx','xbbcx','.xxx.'),dict(x=A[3],a=A[0],b=A[1],c=A[2]))
def bol10(c,x,y,A):                                             # vrucht of bloem van boven, 6x6
    plak(c,x,y,('..xx..','.xaax.','xawabx','xaabbx','.xbcx.','..xx..'),dict(x=H3[2],a=A[0],b=A[1],c=A[2],w=W_))
def krat10(c,x,y,A,W=16):
    """open krat in de hoek van Emerald: rand rondom, vruchten van boven gezien, smalle voorkant van planken; y = onderste regel, 16 hoog"""
    c.r(x,y-15,x+W-1,y,D); c.r(x+1,y-14,x+W-2,y-5,H3[0]); c.r(x+2,y-13,x+W-3,y-6,H3[2])
    for X,Y in ((1,-14),(5,-14),(9,-14),(3,-11),(7,-11)): bol10(c,x+X,y+Y,A)
    c.r(x+1,y-14,x+W-2,y-14,H3[0]); c.r(x+1,y-5,x+W-2,y-5,O3[0]); c.r(x+1,y-4,x+W-2,y-1,H3[1]); c.r(x+1,y-1,x+W-2,y-1,H3[2])
    for q in (x+2,x+W-3): c.r(q,y-4,q,y-1,H3[0])
def kratten10():
    """twee kratten naast elkaar en een derde erachter"""
    c=C(32,32); krat10(c,8,16,R3); krat10(c,0,31,O3); krat10(c,16,31,N3); return kleurset.tuin(c)
def bak10(R=R3,W=32):
    """stenen bloembak: brede rand van boven, aarde en bloemen van boven, smalle voorkant met blokken"""
    S=hx('f8f8f8','b8b0c0','786888'); c=C(W,32); c.r(0,11,W-1,31,D); c.r(1,12,W-2,25,S[0]); c.r(3,14,W-4,23,H3[2]); c.r(2,13,W-3,13,S[1]); c.r(2,13,2,24,S[1])
    for x in range(3,W-3):                                      # blad vult de bak
        for y in range(14,24): c.p(x,y,N3[2])
    for i in range(8):                                          # bladtoefjes
        for j in range(3): plak(c,3+i*4-(j%2)*2+(2 if j%2 else 0),14+j*3,('.ab.','abbb','.bb.'),dict(a=N3[0],b=N3[1]))
    for k,(x,y) in enumerate(((4,13),(12,13),(20,13),(8,17),(16,17),(24,17))): plak(c,x,y,('.aa..','aawab','awwwb','baabb','.bb..'),dict(a=(R,O3)[k%2][0],b=(R,O3)[k%2][1],w=(O3,R3)[k%2][0]))
    c.r(W-3,13,W-2,24,S[0]); c.r(W-1,11,W-1,31,D); c.r(1,24,W-2,24,S[0])
    c.r(1,26,W-2,30,S[1]); c.r(1,30,W-2,30,S[2]); c.r(1,25,W-2,25,S[0])
    for x in (8,16,24): c.r(x,26,x,30,H3[2])
    c.merk='bak'; return kleurset.tuin(c)
def kar10():
    """handkar van boven: laadbak met rand rondom en fruit erin, smalle voorkant, twee wielen half onder de bak, handvatten rechts"""
    c=C(48,48)
    for y in (24,33): c.r(37,y,47,y+3,D); c.r(37,y+1,46,y+1,H3[0]); c.r(37,y+2,46,y+2,H3[1])
    for cx in (10,29):                                          # wielen: alleen de onderkant steekt uit
        for j in range(-6,7):
            for i in range(-6,7):
                d=math.hypot(i,j)
                if d<6.6: c.p(cx+i,41+j,D if d>5.4 else H3[1] if d>3.4 else H3[0] if d<1.6 or i==0 else H3[2])
    c.r(0,18,39,42,D); c.r(1,19,38,36,H3[0]); c.r(3,21,36,34,H3[2])
    for j in range(4):
        for i in range(7-(j%2)): bol10(c,3+i*5-(i>5)*1+(j%2)*2,19+j*4,(O3,R3,N3)[(i*2+j)%3])
    c.r(1,36,38,36,O3[0]); c.r(1,37,38,41,H3[1]); c.r(1,39,38,39,H3[2]); c.r(1,41,38,41,H3[2])
    for x in (2,19,37): c.r(x,37,x,41,H3[0])
    c.merk='fruit'; return kleurset.tuin(c)
FL='''...xxxxxx...
..xkkkkkkx..
..xkkkkkmx..
..xxmmmmxx..
.xwwxxxxgsx.
xwwggggggssx
xwgaaaaaagsx
xwaaaaabbbsx
xaaawabbbbcx
xabbbbbbbccx
.xbbbbbcccx.
..xxccccxx..
....xxxx....'''.split('\n')
def flesje(c,x,y,A): schaduw_(c,x+3,x+11,y); plak(c,x+1,y-12,FL,dict(x=D,k=O3[0],m=H3[1],g=W_,w=W_,s=G_,a=A[0],b=A[1],c=A[2]))
ST='''.......xxxxxx.
.....xxwwwaabx
...xxwwwwaabbx
..xwwwwwaabbbx
.xwwwwwaabbbbx
xwwwwwaabbbbcx
xaaaaaabbbbbcx
xabbbbbbbbbcx.
xabbbbbbbbccx.
xcbbbbbbccxx..
.xccccccxx....
..xxxxxx......'''.split('\n')
VUUR_=(O3,R3[1],((8,2),(7,3),(8,3),(6,4),(7,4),(9,4),(5,5),(6,5),(7,5),(8,5),(4,6),(5,6),(6,6),(7,6),(3,7),(4,7),(5,7),(6,7),(4,8),(5,8)))
WATER_=(B3,W_,((9,3),(8,4),(10,4),(9,5),(5,7),(4,8),(6,8),(5,9)))
DONDER_=(N3,O3[0],((9,2),(8,3),(7,4),(6,5),(7,5),(8,5),(9,5),(7,6),(6,7),(5,8),(4,9)))
def edelsteen(c,x,y,A):
    """evolutiesteen zoals in de game: schuin liggend kristal met een lichte kant en zijn teken erin (vlam, druppels, bliksem)"""
    A,m,vorm=A; schaduw_(c,x+1,x+11,y); plak(c,x,y-12,ST,dict(x=D,w=W_,a=A[0],b=A[1],c=A[2])); [c.p(x+i,y-12+j,m) for i,j in vorm]
def rollen(c,x,y,A):
    """stapel gevouwen dekens: bovenop kijk je op het geweven patroon, aan de voorkant zie je de ronde vouwen van drie dekens op elkaar"""
    schaduw_(c,x+2,x+13,y); P1,P2=A; c.r(x+1,y-14,x+12,y,D); c.r(x,y-13,x+13,y-1,D)
    for i in range(12):                                         # bovenvlak
        q=(P1,P1,O3,P2,P2,O3,O3,P2,P2,O3,P1,P1)[i]
        for j in range(-13,-6): c.p(x+1+i,y+j,q[0] if j<-11 else q[1])
        if i in(3,4,7,8): c.p(x+1+i,y-10+(i in(4,7)),O3[0])
    for n,q in enumerate((P1,O3,P2)):                           # drie vouwen
        Y=y-6+n*2; c.r(x+1,Y,x+12,Y,q[0]); c.r(x+1,Y+1,x+12,Y+1,q[2]); c.r(x+10,Y,x+12,Y,q[1])
        c.p(x,Y+1,D)
WAAR10=dict(bes=(mandje,(R3+[h1('905840')],O3+[h1('905840')],hx('f8e8a0','80d058','48a050','287050'))),drank=(flesje,(R3,B3,O3)),steen=(edelsteen,(VUUR_,WATER_,DONDER_)),deken=(rollen,((R3,K3),(O3,R3))))
def kraam10(K=ROOD,s='bes',W=48,vorm='luifel',n=0):
    """het zeil van r9; eronder een tafel met een kleed: groot blad waar je op kijkt, het kleed valt over de voorkant"""
    WAAR['leeg']=lambda *a:None; o=spullen.kraam(K,'leeg',W,vorm); boven=o.a[:38].copy(); c=o; c.a[37:]=0
    c.r(3,33,W-4,62,D); c.r(5,37,W-6,40,h1('482838'))
    c.r(4,40,W-5,56,O3[0]); c.r(4,40,W-5,41,O3[2])                        # blad, bovenaan in de schaduw van het zeil
    c.r(4,57,W-5,61,O3[2])
    for x in range(4,W-4):                                         # zoom van het kleed: puntjes over de rand, dan het hout van de tafel
        d=min((x-4)%8,7-(x-4)%8); c.r(x,57,x,58+min(2,d),O3[1]); c.r(x,59+min(2,d),x,61,H3[2])
    c.r(4,56,W-5,56,W_)
    f,A=WAAR10[s]
    for i,x in enumerate(range(9,W-15,16)): f(c,x,54,A[(i+n)%len(A)])
    for x in (2,W-6): c.r(x-1,33,x+4,62,D); c.r(x,33,x+3,61,HOUT[1]); c.r(x,33,x,61,HOUT[0]); c.r(x+3,33,x+3,61,HOUT[2])
    z=boven[:37]; k=(z[...,3]>0)&~((z[...,:3]==np.array(DONK[1][:3])).all(2)|(z[...,:3]==np.array(DONK[2][:3])).all(2)); c.a[:37][k]=z[k]
    if s!='steen' and s!='drank': kleurset.tuin(c,38)
    else:
        kleurset.vast(c.a)
        for i,x in enumerate(range(8,W-15,16)):
            if A[(i+n)%len(A)] not in (B3,WATER_): q=C(16,24); q.a=c.a[40:64,x:x+16].copy(); kleurset.tuin(q); c.a[40:64,x:x+16]=q.a
    c.merk=s; return c
if __name__=='__main__':
    import sys
    from PIL import Image
    im=Image.new('RGB',(300,200),(224,200,120)); x=y=4; r=0
    for o in (kraam10(ROOD,'bes',64),kraam10(OKER,'deken',48,'punt'),kraam10(BLW,'drank',64),kraam10(BLW,'steen',64,'luifel'),was(),cactus(),cactus(1),cactus(2),zitbank(),__import__('parasol').terras2('kruk'),*[__import__('spullen9').__dict__[f]() for f in('was','cactus','zitbank','parasol9')]):
        if x+o.w>296: x=4; y+=r+6; r=0
        q=Image.fromarray(o.a.astype('uint8'),'RGBA'); im.paste(q,(x,y),q); x+=o.w+8; r=max(r,o.h)
    im.resize((im.width*5,im.height*5),0).save(sys.argv[1])
