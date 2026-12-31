"""Gym 4, De Standbeelden (Dragon, Las Ruincas; idee van Jordi, 30 dec: "grote standbeelden van pseudo's die je dan met knoppen bestuurt en je dan geheel moet maken").
De losse stukken staan op stenen wagens in geulen. Naast het stuk is een looppad: een wagen is dus ook je brug. Elke knop schuift een of twee wagens een plek op. Staat elke wagen bij de
rand in zijn eigen kleur, dan zet het beeld zichzelf in elkaar en gaat de poort in het voetstuk open. Regels en bewijs: standbeelden_zoek.cpp; in de game: src/gym_standbeelden.c.
python3 -B tools/concept/kaarten/standbeelden.py [snel uit.png]   -> docs/concept/kaarten/gyms/zalen/standbeelden/ (zaal.png, data/) en graphics/gym_standbeelden/"""
import sys,os,subprocess,tempfile
from gymzaal import *
import gymdelen as gd, standbeelden_volume as sv
UIT=REPO+'docs/concept/kaarten/gyms/zalen/standbeelden/'; GFX=REPO+'graphics/gym_standbeelden/'
S2,DONKER=sv.S2,sv.DONKER; LIJN=S2[5]
VL=hx('d8d0bc','c8bea8','b4a890','988c78'); NIS=hx('4c7c80','386468','284c54','203840'); GEUL=hx('786c60','5c5450','443c44','302830')
GEM=dict(rood=hx('f89888','e04848','902838'),blauw=hx('98d0f8','3880d8','284080'),geel=hx('fff0a0','f0b828','986020'),groen=hx('b0f0a0','48b050','286038')); GV=list(GEM)
# elke zaal: soort, zaal zoals standbeelden_zoek.cpp hem leest, trainers (sprite, geul, plek, kant: b = strook boven de geul, o = eronder, zijde)
ZALEN=[dict(soort='dragonite',z='2\n0 1 3\n1 3 1\n0\n2 2 5\n0\n3\n0 0 0 1 -1 0\n1 14 1 -1 0 -1\n1 6 1 1 0 1',trainers=[('hiker',1,3,'b',-1)]),
       dict(soort='garchomp',z='3\n1 3 1\n0 2 3\n0 1 2\n0\n0\n2 2 5\n0\n5\n3 11 2 1 -1 0\n1 14 1 1 0 1\n2 8 1 1 2 1\n1 12 0 -1 1 -1\n2 12 1 -1 2 -1',trainers=[('expert_f',1,3,'b',1)]),
       dict(soort='hydreigon',z='4\n1 1 0\n1 2 0\n1 0 3\n1 0 3\n0\n0\n0\n2 3 8\n1 6\n6\n1 3 0 1 1 1\n0 0 0 -1 -1 0\n3 12 3 1 2 -1\n3 14 2 1 3 -1\n1 14 0 1 1 -1\n4 8 3 1 -1 0',trainers=[('black_belt',3,2,'b',1),('cooltrainer_f',1,0,'b',1)])]
B=15; W=B+2; OX=1; KOL=7; MX=OX+KOL; NW=12; TUS=5                    # NW: rijen wand met het beeld, TUS: zwart tussen de zalen
def lees(t):
    r=[list(map(int,l.split())) for l in t.split('\n')]; n=r[0][0]; return dict(n=n,wagens=r[1:1+n],muur=[q[1:] for q in r[1+n:2+2*n]],knop=r[3+2*n:])
Z3=[lees(q['z']) for q in ZALEN]
hoogte=lambda n:NW+3+6*n
LY=2; LH=12                                                        # leaderzaal bovenaan
OY=[0,0,0]; y_=LY+LH+TUS
for z_ in (2,1,0): OY[z_]=y_; y_+=hoogte(Z3[z_]['n'])+TUS+1
H=y_-TUS+2
strook=lambda z,s:OY[z]+NW+6*s
geul=lambda z,i:OY[z]+NW+6*i+3
pad=lambda kant,p:3*p+(4 if kant else 1)
links=lambda kant,p:3*p+(0 if kant else 1)                         # linkercel van de wagen; het looppad is de laatste (kant 1) of de eerste cel
stukx=lambda kant,p:links(kant,p)+(0 if kant else 1)               # eerste van de vier cellen van het stuk
def bewijs():
    d=tempfile.mkdtemp(); subprocess.run(['g++','-O2','-std=c++17','-w','-o',d+'/z',os.path.dirname(os.path.abspath(__file__))+'/standbeelden_zoek.cpp'],check=True); uit=[]
    for i,q in enumerate(ZALEN):
        o=subprocess.run([d+'/z','test'],input=q['z']+'\n',capture_output=True,text=True).stdout.split(); g=lambda k:int(o[o.index(k)+1]); assert g('vorm')==1 and g('op')==1 and g('vast')==0,o
        ver=o[o.index('verplicht')+1:]; assert all(f'{w}:{p}' in ver for _,w,p,_,_ in q['trainers']),('trainer te omzeilen',i,ver); uit.append([int(k) for k in o[o.index('weg')+1:o.index('verplicht')]])
        print(f"zaal {i+1}: minstens {g('druk')} keer drukken, {g('standen')} standen, nergens vast, op goed geluk {g('gok')}; verplichte oversteken {' '.join(ver)}")
    return uit
# ---- losse onderdelen
def wagen(kant,kl):
    """stenen wagen: een dek voor het stuk, een looppad van plaat naar plaat, en de steen in zijn kleur op de voorkant"""
    c=C(80,48); X=0 if kant else 16; A,M,D=GEM[kl]
    c.r(X+1,11,X+62,46,LIJN); c.r(X,12,X+63,45,LIJN); c.r(X+1,12,X+62,35,S2[1]); c.r(X+1,12,X+62,13,S2[0]); c.r(X+1,14,X+1,35,S2[0]); c.r(X+62,14,X+62,35,S2[2])
    c.r(X+5,16,X+58,32,S2[2]); c.r(X+6,17,X+58,32,S2[1]); c.r(X+58,17,X+58,32,S2[0]); c.r(X+6,32,X+58,32,S2[0])                 # verdiept vlak
    c.r(X+1,36,X+62,36,LIJN); c.r(X+1,37,X+62,45,S2[3]); c.r(X+1,37,X+62,37,S2[2]); c.r(X+1,44,X+62,45,S2[4])
    for i in (5,17,41,53): c.r(X+i,40,X+i+5,43,S2[4]); c.r(X+i,40,X+i+5,40,LIJN); c.r(X+i,43,X+i+5,43,S2[2])
    g=X+31
    for j in range(-4,5): b=4-abs(j); c.r(g-b-1,41+j,g+b+2,41+j,LIJN)
    for j in range(-3,4): b=3-abs(j); c.r(g-b,41+j,g+b+1,41+j,M if j<2 else D)
    c.r(g-1,39,g,40,A)
    P_=64 if kant else 0                                               # looppad: platen dwars, gelijk met de vloer
    c.r(P_,0,P_+15,47,LIJN); c.r(P_+1,0,P_+14,47,S2[1])
    for j in range(0,48,8): c.r(P_+1,j,P_+14,j,S2[0]); c.r(P_+1,j+7,P_+14,j+7,S2[3]); c.r(P_+14,j+1,P_+14,j+6,S2[2]); c.r(P_+3,j+3,P_+3,j+3,S2[3]); c.r(P_+12,j+3,P_+12,j+3,S2[3])
    return c
def pijl(c,x,y,kl,r):
    """pijltje van 11x7 in de kleur van de wagen; r -1 = links, 1 = rechts"""
    A,M,D=GEM[kl]
    for i in range(11):
        h=(0,1,2,3)[i] if i<4 else 1
        for j in range(-h,h+1): c.p(x+(i if r<0 else 10-i),y+3+j,A if j<0 else M if j<max(1,h) else D)
def knop(z,k):
    """stenen blok met een schuin blad; daarop voor elke wagen een pijl in zijn kleur, de achterste wagen bovenaan"""
    c=C(16,24); c.r(1,0,14,23,LIJN); c.r(0,1,15,22,LIJN); c.r(1,1,14,16,S2[1]); c.r(1,1,14,1,S2[0]); c.r(1,1,1,16,S2[0]); c.r(1,17,14,17,LIJN); c.r(1,18,14,22,S2[3]); c.r(1,18,14,18,S2[2]); c.r(1,22,14,22,S2[4])
    c.r(2,2,14,15,hx('342c30')[0]); c.r(3,3,13,14,hx('5c5450')[0])
    d=sorted([(k[2],k[3])]+([(k[4],k[5])] if k[4]>=0 else []))
    for (w,r),y in zip(d,(5,) if len(d)==1 else (2,9)): pijl(c,3,y,GV[w],r)
    return c
def rand(c,x0,w,y,kl,aan):
    """de rand van de geul waar een wagen thuishoort: strook in zijn kleur met een ruit in het midden; brandt als hij er staat"""
    A,M,D=GEM[kl]; R=(WIT,A,M) if aan else (M,D,LIJN); X=x0*P
    c.r(X,y,X+w*P-1,y+4,LIJN); c.r(X+1,y+1,X+w*P-2,y+3,R[1]); c.r(X+1,y+1,X+w*P-2,y+1,R[0]); c.r(X+1,y+3,X+w*P-2,y+3,D if aan else hx('5c5450')[0]); m=X+w*P//2
    for j in range(-6,7): b=6-abs(j); c.r(m-b-1,y+5+j,m+b,y+5+j,LIJN)
    for j in range(-5,6): b=5-abs(j); c.r(m-b,y+5+j,m+b-1,y+5+j,R[1] if j<1 else R[2] if aan else D)
    c.r(m-2,y+2,m-1,y+3,R[0])
def muurtje():
    """laag muurtje dwars over een strook van drie cellen"""
    c=C(16,48); c.r(0,0,15,47,LIJN); c.r(1,1,14,36,S2[1]); c.r(1,1,1,36,S2[0]); c.r(14,1,14,36,S2[2]); c.r(1,1,14,1,S2[0])
    for y in (12,24): c.r(1,y,14,y,S2[3]); c.r(1,y+1,14,y+1,S2[0])
    c.r(1,38,14,46,S2[3]); c.r(1,38,14,38,S2[2]); c.r(1,42,14,42,S2[4]); c.r(7,39,7,41,S2[4]); c.r(3,43,3,46,S2[4]); c.r(11,43,11,46,S2[4]); return c
def vuurschaal():
    """bronzen schaal op een stenen voet, met vuur"""
    from volume import beeld,D,cil,ring
    G=[GOUD[1],GOUD[2],GOUD[3],GOUD[4]]; c=beeld(34,60,[D(cil((0,0,0),7,3,.8),'steen'),D(cil((0,3,0),3.6,11),'steen'),D(cil((0,14,0),4,6,.4,8.6),G),D(cil((0,19.6,0),7,.8),[GLOED[2],GLOED[3],GLOED[3],GLOED[4] if len(GLOED)>4 else GLOED[3]])],16); X,Y=c.plek(0,20,0); o=C(c.w,c.h+8); o.at(c,0,8); Y+=8
    for i in range(-7,8):
        h=int([4,7,10,12,15,19,21,22,19,16,17,12,9,6,3][i+7])
        for j in range(h):
            f=j/h; b=abs(i)/8
            if j<h: o.p(X+i,Y+2-j,GLOED[0] if f<.45-b*.5 else GLOED[1] if f<.68-b*.35 else GLOED[2] if f<.88 or b>.5 else GLOED[3])
    return o
def banier():
    """rood kleed met gouden draak, zoals aan de gevel"""
    c=C(28,64); c.r(0,1,27,3,GOUD[4]); c.r(0,1,27,1,GOUD[1]); c.r(0,2,27,2,GOUD[2])
    c.r(2,4,25,57,ROOD[4]); c.r(3,4,24,56,ROOD[2]); c.r(3,4,5,56,ROOD[1]); c.r(22,4,24,56,ROOD[3]); weave(c,3,8,22); weave(c,3,46,22)
    gymschild(c,14,30,NACHT,t_draak,9)
    for x in range(3,25,4): c.r(x,57,x+2,60,GOUD[2]); c.r(x,57,x,60,GOUD[1]); c.r(x,61,x+2,61,GOUD[4])
    return c
def voetstuk(b=136,h=30,diep=16):
    """sokkel met een doorgang in het midden; de voorkant heeft een fries van trapjes"""
    c=C(b,h+diep); c.r(1,0,b-2,h+diep-1,LIJN); c.r(0,1,b-1,h+diep-1,LIJN); c.r(1,1,b-2,diep-1,S2[1]); c.r(1,1,b-2,1,S2[0]); c.r(4,4,b-5,diep-3,S2[2]); c.r(5,5,b-5,diep-3,S2[1]); c.r(1,diep,b-2,diep,LIJN)
    c.r(1,diep+1,b-2,diep+h-2,S2[2]); c.r(1,diep+1,b-2,diep+3,S2[1]); c.r(1,diep+4,b-2,diep+4,S2[4]); c.r(1,diep+h-6,b-2,diep+h-2,S2[3]); c.r(1,diep+h-6,b-2,diep+h-6,S2[1])
    for s in (-1,1):
        for i in range(4):
            x=b//2+s*(22+i*12); 
            for q,(w,hh) in enumerate(((5,3),(3,6),(1,9))): c.r(x-w,diep+h-9-hh,x+w-1,diep+h-9,S2[4])
            c.r(x-5,diep+h-8,x+4,diep+h-8,S2[0])
    return c
def poortje(c,x,yb,open_):
    """doorgang in het voetstuk, 16 breed: bronzen deur met een drakenoog, of open met licht erachter"""
    c.r(x-4,yb-29,x+19,yb,LIJN); c.r(x-3,yb-28,x+18,yb,S2[1]); c.r(x-3,yb-28,x+18,yb-28,S2[0]); c.r(x-3,yb-27,x-3,yb,S2[0]); c.r(x+18,yb-27,x+18,yb,S2[3]); c.r(x-1,yb-25,x+16,yb,LIJN)
    if open_:
        c.r(x,yb-24,x+15,yb,hx('302830')[0]); [c.r(x+i,yb-3*i-2,x+15-i,yb-3*i,k) for i,k in enumerate(hx('b4a890','988c78','786c60','5c5450','443c44'))]
    else:
        c.r(x,yb-24,x+15,yb,GOUD[3]); c.r(x,yb-24,x+15,yb-24,GOUD[1]); c.r(x,yb-24,x,yb,GOUD[2]); c.r(x+7,yb-24,x+8,yb,GOUD[4]); c.r(x+2,yb-22,x+5,yb-3,GOUD[2]); c.r(x+10,yb-22,x+13,yb-3,GOUD[2])
        for j in range(-5,6): b=int((25-j*j)**.5+.5); c.r(x+8-b,yb-13+j,x+7+b,yb-13+j,GOUD[4] if abs(j)==5 else GOUD[1]); 
        for j in range(-3,4): c.r(x+8-(3-abs(j)),yb-13+j,x+7+(3-abs(j)),yb-13+j,TURK[2]); 
        c.r(x+7,yb-16,x+8,yb-10,LIJN)
def trapgat(open_):
    """stenen luik in de vloer; open = een trap naar beneden"""
    c=C(16,16); c.r(0,0,15,15,LIJN); c.r(1,1,14,14,S2[2]); c.r(1,1,14,1,S2[0]); c.r(1,1,1,14,S2[0]); c.r(1,14,14,14,S2[4])
    if open_: [c.r(2,2+3*i,13,4+3*i,k) for i,k in enumerate(hx('302830','443c44','5c5450','786c60'))]; [c.r(2,4+3*i,13,4+3*i,k) for i,k in enumerate(hx('443c44','5c5450','786c60','988c78'))]
    else: c.r(6,5,9,5,GOUD[4]); c.r(5,6,5,9,GOUD[4]); c.r(10,6,10,9,GOUD[4]); c.r(6,10,9,10,GOUD[4]); c.r(6,6,9,6,GOUD[1]); c.r(6,7,6,9,GOUD[2])
    return c
BY=NW*P-30-8                                                       # de voeten van het beeld staan op deze pixelrij van de wand
def beeldplek(a): y=np.nonzero(a[...,3])[0]; return MX*P+8-a.shape[1]//2,BY-int(y.max())
def groot(img): c=C(img.shape[1],img.shape[0]); c.a[:]=img; return c
_heel={}
def los(z): return sv.BEELD[ZALEN[z]['soort']][3]
def heel(z):
    s=ZALEN[z]['soort']
    if z not in _heel: _heel[z]=sv.beeldje(s,sv.BEELD[s][1],True)
    return _heel[z]
def teken():
    N=2; K=Zaal(W,H,N,'standbeelden'); D=dict(zalen=[]); vl=np.zeros((H,W),bool); wand=np.zeros((H,W),bool)
    vl[LY+4:LY+LH,OX:OX+B]=True; wand[LY:LY+4,OX:OX+B]=True; vl[LY+LH,MX]=True
    for z in range(3):
        wand[OY[z]:OY[z]+NW,OX:OX+B]=True; vl[OY[z]+NW:OY[z]+hoogte(Z3[z]['n']),OX:OX+B]=True; vl[OY[z]+hoogte(Z3[z]['n']),MX]=True
    px=lambda q:np.repeat(np.repeat(q,P,0),P,1); m,fm=px(vl),px(wand); top=~m&~fm; K.los=[]; GEUL_=np.zeros((H,W),bool)
    for z in range(3):
        for i in range(Z3[z]['n']): GEUL_[geul(z,i):geul(z,i)+3,OX:OX+B]=True
    for k in range(N):
        c=K.g[k]; a=c.a; yy,xx=K.yy,K.xx; rij=yy//32; X=xx
        a[m,:3]=VL[1]; a[m,3]=255; a[m&(((X//32)*7+rij*5)%11==0),:3]=VL[2]; g=m&((yy%32==31)|(X%32==31)); a[g,:3]=VL[3]; g=m&((yy%32==0)&(X%32!=31)|(X%32==0)&(yy%32!=31)); a[g,:3]=VL[0]
        # wand: grote blokken natuursteen
        r2=yy//16; X=xx+r2%2*16; a[fm,:3]=S2[2]; a[fm,3]=255; a[fm&(yy%16==15),:3]=S2[4]; a[fm&(X%32==31),:3]=S2[4]; a[fm&(yy%16==0)&(X%32<31),:3]=S2[1]; a[fm&(X%32==0)&(yy%16<15),:3]=S2[1]
        for y0,h in [(LY,4)]+[(OY[z],NW) for z in range(3)]:
            a_=(y0+h)*P; c.r(OX*P,y0*P,(OX+B)*P-1,y0*P+3,LIJN); c.r(OX*P,y0*P+4,(OX+B)*P-1,y0*P+11,TURK[2]); c.r(OX*P,y0*P+4,(OX+B)*P-1,y0*P+5,TURK[1]); c.r(OX*P,y0*P+11,(OX+B)*P-1,y0*P+11,TURK[4])
            for x in range(OX*P,(OX+B)*P,8): c.r(x,y0*P+7,x,y0*P+10,TURK[3]); c.r(x+7,y0*P+6,x+7,y0*P+8,TURK[3])
            c.r(OX*P,a_-7,(OX+B)*P-1,a_-1,S2[3]); c.r(OX*P,a_-7,(OX+B)*P-1,a_-7,S2[0]); c.r(OX*P,a_-1,(OX+B)*P-1,a_-1,LIJN); s=m&(yy>=a_)&(yy<a_+5); q=a[...,:3]; oud=q.copy()
            for u,v in ((0,1),(1,2),(2,3)): q[s&(oud==np.array(VL[u])).all(-1)]=VL[v]
        a[top]=0; d=np.full(top.shape,9); nt=~top
        for n in range(6,0,-1):
            q=nt.copy()
            for _ in range(n): q=q|np.roll(q,1,0)|np.roll(q,-1,0)|np.roll(q,1,1)|np.roll(q,-1,1)
            d[top&q]=n
        a[top&(d<9)]=(0,0,0,255)
        for n,kl in ((1,LIJN),(6,LIJN),(2,S2[3]),(3,S2[1]),(4,S2[0]),(5,S2[1])): a[d==n,:3]=kl
        K.dicht[k]=~vl|GEUL_
    def schaduw(k,q):
        a=K.g[k].a[...,:3]; o=a.copy()
        for u,v in ((0,1),(1,2),(2,3)): a[q&(o==np.array(VL[u])).all(-1)]=VL[v]
    def slag(k,o,X,Y,d=8):
        q=np.flatnonzero((o.a[-6:,:,3]>0).any(0)); s=np.zeros((H*P,W*P),bool); s[max(0,Y-d+2):Y+2,X+q[0]+2:X+q[-1]+4]=True; schaduw(k,s&m)
    def neer(k,o,x,y,dx=0,dy=0,d=8,naam=''): o.naam=naam; K.ding(k,o,x,y,dx,dy); slag(k,o,x*P+8-o.w//2+dx,y*P+P+dy,d)
    def staat(o,x,y,w=1,h=1,dx=0,dy=0,naam=''):
        for k in range(N): neer(k,o,x,y,dx=(w-1)*8+dx,dy=dy,naam=naam); K.dicht[k][y-h+1:y+1,x:x+w]=True
    def plat(o,x,y,k=None):
        for j in (range(N) if k is None else (k,)): K.g[j].at(o,x,y)
    vs=voetstuk(); sc=vuurschaal(); bn=banier(); grp=0
    for z,q in enumerate(Z3):
        yo=OY[z]; info=dict(y0=yo,soort=ZALEN[z]['soort'],n=q['n'],wagens=q['wagens'],knop=q['knop'],muur=q['muur'],groep=[]); s=ZALEN[z]['soort']
        rom=sv.beeldje(s,[n for n in sv.BEELD[s][1] if n not in los(z)]); bx,by=beeldplek(rom); by+=yo*P; info['beeld']=[bx,by]
        for k in range(N):
            c=K.g[k]
            # nis: donker jade met een boog, zodat het lichte beeld eruit springt
            x0,x1,yt,yn=MX*P+8-92,MX*P+8+91,yo*P+18,(yo+NW)*P-8
            for y in range(yt,yn+1):
                u=y-yt; b=0 if u>=40 else int(40-(1600-(40-u)**2)**.5); f=u/(yn-yt); kl=NIS[2] if f<.28 else NIS[1]
                c.r(x0+b-4,y,x1-b+4,y,LIJN); c.r(x0+b-3,y,x1-b+3,y,S2[1] if u<3 else S2[0]); c.r(x0+b,y,x1-b,y,LIJN)
                if u>3: c.r(x0+b+1,y,x1-b-1,y,kl); c.r(x0+b+1,y,x0+b+6,y,NIS[3]); 
                if u>3 and u%24==0: c.r(x0+b+7,y,x1-b-1,y,NIS[2] if f>=.28 else NIS[3])
            X,Y=MX*P+8-vs.w//2,(yo+NW)*P-vs.h; c.r(X-6,Y-4,X+vs.w+4,Y+8,NIS[3]); c.at(vs,X,Y); c.at(groot(rom),bx,by); poortje(c,MX*P,(yo+NW)*P-1,k)
            for x in (OX*P+2,(OX+B)*P-30): c.at(bn,x,(yo+3)*P) if 0 else None
        info['groep'].append(grp); K.eigenaar[yo+NW-2:yo+NW,MX-1:MX+2]=grp; grp+=1; K.dicht[1][yo+NW-1,MX]=False; K.gedrag[yo+NW-1,MX]=MBN['MB_NON_ANIMATED_DOOR']
        for x in (2,12): staat(sc,OX+x,yo+NW,naam='vuurschaal')
        for i,(kant,st,doel) in enumerate(q['wagens']):
            y=geul(z,i)*P; info['groep'].append(grp)
            for k in range(N):
                c=K.g[k]; X0,X1=OX*P,(OX+B)*P-1; c.r(X0,y,X1,y+47,GEUL[3]); c.r(X0,y,X1,y,LIJN); c.r(X0,y+1,X1,y+13,GEUL[1]); c.r(X0,y+1,X1,y+2,GEUL[0]); c.r(X0,y+13,X1,y+13,LIJN)
                for x in range(X0,X1,16): c.r(x+15,y+3,x+15,y+7,GEUL[2]); c.r(x+7,y+8,x+7,y+12,GEUL[2])
                c.r(X0,y+7,X1,y+7,GEUL[2]); c.r(X0,y+14,X1,y+18,GEUL[3]); c.r(X0,y+19,X1,y+46,GEUL[2])
                for x in range(X0,X1,16): c.r(x+5,y+22,x+10,y+43,GEUL[1]); c.r(x+5,y+22,x+10,y+22,GEUL[0]); c.r(x+5,y+43,x+10,y+43,LIJN)
                for r in (26,37): c.r(X0,y+r-1,X1,y+r+3,LIJN); c.r(X0,y+r,X1,y+r,DONKER[0]); c.r(X0,y+r+1,X1,y+r+2,DONKER[2])
                c.r(X0,y+47,X1,y+47,LIJN); rand(c,OX+stukx(kant,doel),4,y+48,GV[i],k)
            for x in range(stukx(kant,doel),stukx(kant,doel)+4): K.eigenaar[geul(z,i)+3,OX+x]=grp
            grp+=1
        for s_ in range(q['n']+1):
            for x in q['muur'][s_]:
                Y=strook(z,s_)
                for k in range(N): neer(k,muurtje(),OX+x,Y+2,naam='muurtje',d=40); K.dicht[k][Y:Y+3,OX+x]=True
        for kn in q['knop']: staat(knop(z,kn),OX+kn[1],strook(z,kn[0]),naam='knop',dy=2)
        info['trainers']=[]
        for gfx,w,p,kant,zij in ZALEN[z]['trainers']:
            c_=pad(q['wagens'][w][0],p); y=geul(z,w)-1 if kant=='b' else geul(z,w)+3; info['trainers'].append([gfx,OX+c_+zij,y,'LEFT' if zij>0 else 'RIGHT']); assert not K.dicht[0][y,OX+c_+zij] and not K.dicht[0][y,OX+c_],('trainer',z,gfx)
        info['wagenrij']=[geul(z,i) for i in range(q['n'])]; info['poort']=[MX,yo+NW-1]; info['begin']=[MX,yo+hoogte(q['n'])-1]; info['mat']=[MX,yo+hoogte(q['n'])]; D['zalen'].append(info); K.gedrag[yo+hoogte(q['n']),MX]=MBN['MB_SOUTH_ARROW_WARP']
        for k in range(N): K.g[k].at(gd.mat(),MX*P,(yo+hoogte(q['n']))*P)
    # leaderzaal: podium, met de drie beelden heel in het klein langs de wand
    PY=LY+6
    for k in range(N):
        s=np.zeros((H*P,W*P),bool); s[PY*P+4:PY*P+43,(MX-2)*P+3:(MX+3)*P+4]=True; schaduw(k,s); K.g[k].at(gd.podium(TURK,t_draak),(MX-2)*P,PY*P); K.g[k].at(gd.mat(),MX*P,(LY+LH)*P)
        for x in (MX*P+8-14-64,MX*P+8-14+64,MX*P+8-14): K.g[k].at(bn,x,LY*P-4+14)
    K.dicht[:,PY:PY+2,MX-2:MX+3]=True; K.gedrag[LY+LH,MX]=MBN['MB_SOUTH_ARROW_WARP']
    for x in (MX-3,MX+3): staat(gd.zuil(TURK),x,PY+1,naam='zuil')
    for x in (MX-6,MX+6): staat(vuurschaal(),x,LY+4,naam='vuurschaal')
    D['leader']=(MX,PY+1); D['lmat']=(MX,LY+LH); D['lbegin']=(MX,LY+LH-1); D['mat']=tuple(D['zalen'][0]['mat'])
    by_=D['zalen'][0]['begin'][1]; D['luik']=[[MX-6,by_],[MX+6,LY+LH-1]]; D['luikgroep']=grp
    for k in range(N): plat(trapgat(k),(MX-6)*P,by_*P,k); plat(trapgat(1),(MX+6)*P,(LY+LH-1)*P,k)
    K.eigenaar[by_,MX-6]=grp; K.dicht[:,by_,MX-6]=True; K.dicht[:,LY+LH-1,MX+6]=True
    D['mensen']=[['gym_guy',MX+2,by_-1,'']]; return K,D
def stukken(z):
    """per los stuk: (naam, los beeld, beeld op zijn plaats) uitgesneden uit het hele beeld; op zijn plaats valt weg wat achter een ander stuk zit"""
    from pokegebouwen2 import beeld,dicht; s=ZALEN[z]['soort']; f,volg,vf,ls=sv.BEELD[s]; h=heel(z); uit=[]
    for n in ls:
        a=sv.beeldje(s,(n,)); vol=sv.beeldje(s,(n,),True); zonder=sv.beeldje(s,[q for q in volg if q!=n],True); b=h.copy(); weg=(h==zonder).all(-1)|(a[...,3]==0)&~np.pad((vol[...,3]>0),1)[1:-1,1:-1]; b[weg]=0
        # randpixels die gelijk zijn aan wat erachter staat horen er wel bij als het stuk daar zelf ligt
        zelf=(vol[...,3]>0)&(vol[...,:3]==h[...,:3]).all(-1); b[zelf]=h[zelf]; uit.append((n,a,b))
    return uit
def poppen(K,D,stand=0):
    L=[]; pop=lambda n:np.array(Image.open(REPO+f'graphics/object_events/pics/people/{n}.png').crop((0,0,16,32)).convert('RGBA'))*(np.array(Image.open(REPO+f'graphics/object_events/pics/people/{n}.png').crop((0,0,16,32)))>0)[...,None]
    for z,q in enumerate(Z3):
        yo=D['zalen'][z]
        for i,((kant,st,doel),(n,a,b)) in enumerate(zip(q['wagens'],stukken(z))):
            p=doel if stand else st; X=(OX+links(kant,p))*P; Y=geul(z,i)*P; w=wagen(kant,GV[i]); L.append(('wagen',w.a,X,Y,Y))
            if stand: L.append(('stuk',b,yo['beeld'][0],yo['beeld'][1],yo['beeld'][1])); continue
            ys,xs=np.nonzero(a[...,3]); c=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; L.append(('stuk',c,(OX+stukx(kant,p))*P+32-c.shape[1]//2,Y+34-c.shape[0],Y+40))
        for gfx,x,y,_ in yo['trainers']: L.append(('trainer',pop(gfx),x*P,y*P-16,y*P+16))
    for n,x,y,_ in D['mensen']: L.append((n,pop(n),x*P,y*P-16,y*P+16))
    return L
def plaat(K,D,a,stand=0):
    im=Image.fromarray(a[:H*P]).convert('RGBA')
    for n,b,x,y,_ in sorted(poppen(K,D,stand),key=lambda t:t[4]): v=Image.fromarray(b.astype(np.uint8)); im.paste(v,(x,y),v)
    return im.convert('RGB')
def randcellen(K):
    B_=[C(W*P,H*P) for _ in range(2)]; oud=K.eigenaar.copy()
    for k in (0,1): [B_[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
    d=((K.g[0].a!=K.g[1].a)|(B_[0].a!=B_[1].a)).any(-1).reshape(H,P,W,P).any((1,3))
    for y,x in zip(*np.nonzero(d&(oud<0))): raise SystemExit(f'cel zonder groep {x},{y}')
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); randcellen(K)
    if sys.argv[1:2]==['snel']:
        for k in range(K.n): [K.g[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
        Image.fromarray(np.hstack([np.array(plaat(K,D,K.g[k].a[...,:3],k)) for k in (0,1)])).save(sys.argv[2]); sys.exit()
