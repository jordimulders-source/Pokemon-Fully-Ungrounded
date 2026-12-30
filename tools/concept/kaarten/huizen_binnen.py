"""Huizen van binnen, ronde 3 (27 dec): elke woning is een ontworpen ruimte met hoge wand, vaste bouwkunst (balken, nis, vide met trap) en één groot blikvangerstuk.
python3 -B huizen_binnen.py <uitmap> [snel] [naam ...]"""
from hightech import *
from interieur import st,vloer,kleed,kleed2,W,oven,mandje,pot,bordje,mok,bol_,hout_,plank,verf
from interieur import bel as _b
from volume import spar,slee,kledingrek,droogrek,hangmat,lage_kast,spinnewiel,bed
import meubels as M
H_=W['warm']; D_=W['donker']; RO=W['room']; TJ=W['teja']; BL=W['blauw']; RZ=W['roze']
def cellen(k):
    """dichte cellen uit de getekende voeten: precies waar iets staat kun je niet lopen, en nergens anders (kamercheck.py controleert het)"""
    from kamercheck import vlakken
    from binnen import bereik
    voet,alles=vlakken(k); hand=k.dicht.copy()
    for y in range(4,k.H-2):
        for x in range(1,k.W-1):
            q=lambda m:int(m[y*P:y*P+P,x*P:x*P+P].sum()); k.dicht[y,x]=q(voet)>24 or (hand[y,x] and q(alles)>=40)
    B_=bereik(k)
    for y in range(4,k.H-2):
        for x in range(1,k.W-1):
            if (x,y) not in B_: k.dicht[y,x]=True
    return k
class Huis:
    def __init__(s,naam,w,h,vl,wand,lijst=W['room'],hoog=48,deur=None):
        s.naam=naam; s.W,s.H=w,h; s.g=C(w*P,h*P); s.b=C(w*P,h*P); s.dicht=np.ones((h,w),bool); s.dicht[4:h-2,1:w-1]=False; s.d=deur or w//2; s.dicht[h-2,s.d:s.d+2]=False; s.gedrag=np.zeros((h,w),int); s.gedrag[h-2,s.d:s.d+2]=MBN['MB_SOUTH_ARROW_WARP']; s.mat=(s.d,h-2); s.ob=[]; s.op=[]; s.mu=[]; s.vide=[]; s.achter=[]; s.npc=[]; s.vl,s.wand,s.lijst=vl,wand,lijst
    zet=Center.zet
    def leg(s,o,x,y): s.op.append((o,x,y))
    def aan(s,o,x,y): s.mu.append((o,x,y))
    def teken(s):
        H,Q=s.H*P,s.W*P; c=s.g; x1=Q-17; y1=(s.H-2)*P-1; bn=np.zeros((H,Q),bool); bn[16:y1+1,16:x1+1]=True; dx=s.d*P; bn[y1+1:y1+17,dx:dx+32]=True; vl=bn.copy(); vl[:64]=False
        t,R=s.vl; h,w=t.shape; e=np.zeros((H,Q),int); e[64:71,16:x1+1]=1; e[64:,16:20]=1
        for a0,b0,a1,b1,rep in s.vide: e[b1+26:b1+34,a0+6:a1+1]=1; b0==64 and None
        def sch(L):
            for yb,X,Y,o,sc in L:
                if sc: a=o.a[...,3]>0; q=np.flatnonzero(a[-7:].any(0)); n=min(12,o.h//3); e[yb-n:yb+2,X+q[0]+3:X+q[-1]+5]=1
        sch(s.ob); donk={tuple(r[i]):r[i+1] for r in list(W.values())+[R] for i in range(3)}
        for y,x in zip(*np.nonzero(vl)): c.p(x,y,R[min(3,t[y%h,x%w]+e[y,x])])
        s.wand(c,16,x1)
        for o,x,y in s.mu: c.at(o,x,y)
        for o,X,Y in s.op:
            for j,i in zip(*np.nonzero(o.a[...,3])):
                k=tuple(int(v) for v in o.a[j,i,:3]); c.p(X+i,Y+j,donk.get(k,k) if e[Y+j,X+i] else k)
        for f in s.vide: s.teken_vide(c,e,*f)
        U=s.lijst; d=np.full((H,Q),99); a=np.pad(bn,6)
        for j in range(-6,7):
            for i in range(-6,7): q=a[6+j:6+j+H,6+i:6+i+Q]&~bn; d[q]=np.minimum(d[q],max(abs(i),abs(j)))
        for q,k in ((1,UIT),(2,U[2]),(3,U[1]),(4,U[0]),(5,U[0]),(6,UIT)): c.a[d==q,:3]=k; c.a[d==q,3]=255
        a,b=dx,y1+1; c.r(a,b,a+31,b+15,UIT); A,B=[W[q] for q in getattr(s,'matk',('rood','oker'))]; c.r(a+3,b,a+28,b+13,A[1]); c.r(a+3,b,a+28,b,A[2]); [c.r(a+3,b+q,a+28,b+q,B[1]) for q in (3,10)]; [c.r(a+x,b+6-z,a+x+1,b+7+z,W['room'][0]) for x in range(7,25,5) for z in (0,)]; [c.r(a+x-1,b+6,a+x+2,b+7,W['room'][0]) for x in range(7,25,5)]
        if getattr(s,'buiten',None): s.buiten(s,c.a[...,3]==0)
        c.a[c.a[...,3]==0]=(0,0,0,255)
        for _,X,Y,o,_ in sorted(s.ob,key=lambda t:t[0]): s.b.at(o,X,Y)
        s.over=(s.b.a[...,3]>0).reshape(s.H,P,s.W,P).any((1,3))&~s.dicht
        for x,y in s.achter: s.over[y,x]=True
        return s
    def teken_vide(s,c,e,x0,y0,x1,y1,trap):
        """verhoogde vloer: planken in de andere richting, lichte rand, voorkant van 16 px met vakken, trap op kolom trap"""
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): t=2 if (y-y0)%8==7 else 0 if (y-y0)%8==0 else 1; t=t if (x+((y-y0)//8%2)*20)%40 else 2; c.p(x,y,H_[min(3,t+e[y,x])])
        b=y1+25; c.r(x0,y0,x0,b,UIT); c.r(x0+1,y0,x0+4,y1,H_[1]); c.r(x0+1,y0,x0+2,y1,H_[0]); c.r(x0+5,y0,x0+5,y1,UIT); c.r(x0,y1-4,x1,y1,UIT); c.r(x0+1,y1-3,x1,y1-1,H_[1]); c.r(x0+1,y1-3,x1,y1-2,H_[0]); c.r(x0+1,y1+1,x1,b-1,D_[2]); c.r(x0+1,y1+1,x1,y1+3,D_[3]); c.r(x0,b,x1,b,UIT)
        K=[W[q] for q in ('rood','turk','oker','roze','blauw')]; X=trap*P
        for i,(a,e_) in enumerate(((x0+2,X-3),(X+18,X+31),(X+33,x1-1))):          # vakken met rollen stof onder de vloer
            c.r(a,y1+5,e_,b-2,UIT); c.r(a+1,y1+6,e_-1,b-3,D_[3])
            if getattr(s,'vak','stof')=='hout':
                for j in range(2):
                    for q in range(0,(e_-a-2)//8): blokje(c,a+5.5+q*8+j%2*0,y1+10.5+j*8,3.9,a+1,e_-1)
                continue
            for q in range((e_-a-1)//4): r=K[(i*2+q)%5]; c.r(a+1+q*4,y1+10,a+3+q*4,b-3,r[1]); c.r(a+1+q*4,y1+9,a+3+q*4,y1+10,r[0]); c.r(a+3+q*4,y1+11,a+3+q*4,b-3,r[2])
        c.r(X-1,y1-4,X+16,b+6,UIT)                                                  # trap die de kamer in steekt
        for q in range(6): y=y1-3+q*6; c.r(X+1,y,X+14,y+2,H_[0]); c.r(X+1,y+2,X+14,y+2,H_[1]); c.r(X+1,y+3,X+14,y+3,UIT); c.r(X+1,y+4,X+14,y+5,D_[1])
def leemwand(c,x0,x1):
    """lemen wand: balkkoppen, okeren pleister met baksteen die erdoorheen komt, geschilderde trapjesrand, turkooizen onderkant"""
    A=RO; T=W['turk']; B=W['teja']
    for x in range(x0,x1+1):
        for j in range(48):
            k=D_[3] if j<1 else H_[1] if j<4 else H_[0] if j==4 else UIT if j==5 else A[2] if j<9 else A[1] if j<29 else B[2] if j==29 else None
            if k is None:
                if j<38: i=x%16; h=(3,5,7,7,5,3,1,1)[i//2]; k=B[1] if j-30<h+0 and j<37 else W['oker'][1] if j<37 else B[2]
                elif j<46: k=T[0] if j==38 else T[1] if j<44 else T[2]
                else: k=T[3] if j==46 else UIT
            c.p(x,16+j,k)
    for x in range(x0+10,x1-6,28): c.r(x-1,20,x+8,30,UIT); c.r(x,20,x+7,29,H_[1]); c.r(x,20,x+1,29,H_[0]); c.r(x+7,20,x+7,29,H_[2]); c.r(x+1,24,x+6,29,H_[0]); c.r(x+2,25,x+5,28,H_[2]); c.r(x+3,26,x+4,27,H_[0])
def panorama(w=62,h=31):
    """breed raam: kloof met huizen tegen de helling en een gele kabelkar"""
    c=C(w,h); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,h-2,H_[1]); c.r(1,1,w-2,1,H_[0]); c.r(3,3,w-4,h-7,UIT); c.r(0,h-5,w-1,h-1,UIT); c.r(1,h-4,w-2,h-2,H_[0]); c.r(1,h-2,w-2,h-2,H_[2])
    for x in range(4,w-4):
        t=13-7*math.exp(-((x-20)/8)**2)-9*math.exp(-((x-45)/9)**2)+math.sin(x*1.3)*.7; v=19-6*abs((x-w/2)/(w/2))**1.5
        for y in range(4,h-7):
            sn=y<t+3.5; k=BL[0] if y<t else W['wit'][0] if sn else BL[1]
            if y>=v:
                k=TJ[1] if (x//6+int(y-v)//5)%3==0 else TJ[2] if (x//6+int(y-v)//5)%3==1 else W['oker'][1]
                if x%6==0 or int(y-v)%5==4: k=TJ[3]
                elif x%6==3 and int(y-v)%5==1: k=W['oker'][0]
            c.p(x,y,k)
    for x in range(4,w-4): c.p(x,round(7+x*.07),UIT)
    o=w//2-5; c.r(o,10,o+10,17,UIT); c.r(o+1,11,o+9,16,W['oker'][1]); c.r(o+1,11,o+9,11,W['oker'][0]); c.r(o+2,12,o+4,14,BL[0]); c.r(o+6,12,o+8,14,BL[0]); c.r(o+5,8,o+5,10,UIT)
    for x in (w//3,2*w//3): c.r(x-1,3,x+1,h-7,UIT); c.r(x,3,x,h-7,H_[1])
    return c
def mok(K='wit'):
    """mok van schuin boven: ovale opening met koffie, oor rechts, schaduw op het blad"""
    c=C(10,10); R=W[K]; c.r(1,0,5,9,UIT); c.r(0,1,6,8,UIT); c.r(1,1,5,4,R[0]); c.r(2,1,4,3,W['donker'][3]); c.r(1,2,5,2,W['donker'][3]); c.r(1,5,5,8,R[1]); c.r(1,5,1,8,R[0]); c.r(5,5,5,8,R[2]); c.r(7,3,8,3,UIT); c.r(9,4,9,6,UIT); c.r(7,7,8,7,UIT); c.r(7,4,8,4,R[1]); c.p(8,5,R[1]); c.p(8,6,R[2]); c.p(7,6,R[2]); return c
def pokemon(soort,spiegel=False):
    q=Image.open(echt.REPO+f'graphics/pokemon/{soort}/icon.png'); a=np.array(q)[:32]; a=a[:,::-1] if spiegel else a; pal=np.array(q.getpalette()).reshape(-1,3); ys,xs=np.nonzero(a); c=C(xs.max()-xs.min()+1,ys.max()-ys.min()+1)
    for y,x in zip(ys,xs): c.p(x-xs.min(),y-ys.min(),tuple(int(v)&0xF8 for v in pal[a[y,x]]))
    return c
def wever():
    k=Huis('wever',18,15,(vloer('F',(1,17)),hx('f0cc98','e0b47c','c4905c','986444')),leemwand,W['room'],deur=8); z=k.zet
    k.aan(panorama(56),210,21)
    k.vide=[(208,64,271,103,14)]; k.dicht[6:8,13:17]=True; k.dicht[4:7,13]=True; k.dicht[6:8,14]=False
    z(M.wolkast(),41,80); z(M.oven('teja'),97,84); z(M.getouw(),176,96)
    k.leg(kleed(124,76,'room','rood','turk',ruit=False),76,116); z(M.wevertafel(),138,174)
    for x in (98,178): z(M.houtkruk('warm',1),x,166)
    z(M.kuip('blauw'),33,122); z(M.kuip('rood'),33,158); z(droogrek(('blauw','rood','oker','turk')),47,204,(1,11,4,12))
    z(bed('rood'),254,98,(15,5,16,6)); z(spinnewiel(),250,198); z(M.mand(('rood','turk','oker','roze')),212,206); z(M.pot('turk'),133,82)
    k.npc=[('people/old_woman',168,112,1),('people/little_girl',120,208,3),(pokemon('palpaca',True),216,160,0)]; return cellen(k)
# ---- Salterra
Z_=hx('ffffff','f0ecf4','d8d0e4','a8a0c4'); ZR=hx('fff0f0','f8dce0','ecc4d0','c898b0')
def zeshoek():
    """zoutvlakte op de vloer: grillige zeshoeken met opstaande naden"""
    w,h=32,48; t=np.ones((h,w),int); M=[(a+(16 if b%48 else 0),b) for a in (-32,0,32,64) for b in (-24,0,24,48,72)]
    for y in range(h):
        for x in range(w): q=sorted(math.hypot(x-a+.5,(y-b+.5)*1.155) for a,b in M); r=q[1]-q[0]; t[y,x]=2 if r<1.9 else 0 if r<4.6 else 1
    return t
def zoutwand(c,x0,x1):
    """gestapelde zoutblokken met glinstering, roze zoutlaag, pilaren met een boog ertussen"""
    for x in range(x0,x1+1):
        for j in range(48):
            r=j//9; q=(x+(8 if r%2 else 0))%18; v=(x//18*7+r*5)%4; k=Z_[0] if j%9==0 or q==0 else Z_[3] if j%9==8 or q==17 else Z_[2] if j%9==7 or q==16 else ZR[1] if v==0 else Z_[1]
            if j<3: k=Z_[3]
            if j>=43: k=Z_[2] if j<46 else Z_[3] if j<47 else UIT
            c.p(x,16+j,k)
def vlakte(w=92,h=31):
    """panoramaraam: zoutvlakte bij zonsondergang met spiegeling"""
    c=C(w,h); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,h-2,Z_[1]); c.r(1,1,w-2,1,Z_[0]); c.r(3,3,w-4,h-7,UIT); c.r(0,h-5,w-1,h-1,UIT); c.r(1,h-4,w-2,h-2,Z_[0]); c.r(1,h-2,w-2,h-2,Z_[2]); L=hx('88a8e8','b0b0f0','e0b8e8','f8c0d0','ffd8b0','ffeca8'); m=w//2
    for y in range(4,h-7):
        for x in range(4,w-4):
            q=y-4; hor=11; s=q if q<hor else 2*hor-q-1; k=L[max(0,min(5,s//2+(1 if (x+y)%2 and s%2 else 0)))]; berg=8.6-2.8*abs(math.sin(x*.075+.6))
            if s>=berg and s<hor: k=hx('9080c0')[0] if q<hor else hx('b098d0')[0]
            if q<hor and math.hypot(x-m,q-7.5)<4.4 or q>=hor and q%2==1 and abs(x-m)<4.6-(q-hor)*.35: k=hx('fff8d0')[0]
            if q>=hor and q%3==2 and (x+q*7)%19<5: k=Z_[0]
            c.p(x,y,k)
    for x in (w//3,w-1-w//3): c.r(x-1,3,x+1,h-7,UIT); c.r(x,3,x,h-7,Z_[1])
    return c
def spiegelvijver(w=112,h=56):
    """pekelpoel: opgehoopte zoutkorst eromheen, verdiepte achterrand, water met de lucht erin"""
    c=C(w,h); L=hx('a8b8f0','c8bcf0','f0c4e0','ffd8c0'); D=np.zeros((h,w))
    for y in range(h):
        for x in range(w): u=(x-w/2+.5)/(w/2-2.5); v=(y-h/2+.5)/(h/2-2); t=math.atan2(v,u); D[y,x]=(abs(u)**2.6+abs(v)**2.6)**(1/2.6)/(1+.04*math.sin(t*7)+.025*math.sin(t*13+1))
    for y in range(h):
        for x in range(w):
            d=D[y,x]; bin2=lambda q:D[max(0,y-q),x]>=.8
            if d<.8:
                k=UIT if bin2(1) else Z_[3] if bin2(3) else Z_[2] if bin2(5) else UIT if any(D[min(h-1,max(0,y+b)),min(w-1,max(0,x+a))]>=.8 for a,b in ((1,0),(-1,0),(0,1))) else None
                if k is None: k=L[min(3,max(0,int(((y-8)/(h-16)*4)+(.5 if (x+y)%2 else 0)*.9)))]; k=Z_[0] if (y*5+x)%41<6 and y%7==3 else k
                c.p(x,y,k)
            elif d<.96: hob=math.sin(x*.8)+math.sin(y*1.1+x*.3); c.p(x,y,Z_[0] if (y<h/2 and d>.88) or (y>=h/2 and d<.88) or hob>1.3 else Z_[1])
    c.outline(UIT); return c
def zout():
    k=Huis('zout',18,15,(zeshoek(),hx('fffcff','f8ecf0','e8d4e0','c0a4c0')),zoutwand,hx('ffffff','ece8f4','c8c0dc'),deur=8); z=k.zet
    k.aan(vlakte(84),102,20); z(M.nisbed('roze'),44,96); z(M.oven('zout','bleek',1),243,86); z(M.pilaar(),84,84); z(M.pilaar(),204,84); z(M.kristal('roze',1),54,206) 
    z(M.kristal('paars',2,7,48,27),236,206); z(M.zouttafel(),144,88); 
    k.dicht[4,6:12]=True; k.matk=('blauw','roze'); k.leg(spiegelvijver(92,46),98,129); z(M.kristal('blauw',5,4,30,14),255,136); z(M.zoutberg(),44,147); z(M.pot('roze'),226,136); z(M.pot('paars',1),104,206)
    for x in (128,160): z(M.zoutkruk('roze' if x<144 else 'blauw'),x,112)
    k.npc=[('people/old_man_1',184,128,2),('people/girl_2',88,128,3),('people/little_boy',168,208,1)]; return cellen(k)
def vuur(c,m,y1,b,h):
    """vuur in drie lagen: donkere rand, oranje tongen, gele kern"""
    for q,K in ((1,W['rood'][2]),(.86,W['rood'][1]),(.66,W['teja'][1]),(.46,W['oker'][1]),(.26,W['oker'][0])):
        for x in range(math.ceil(m-b*q),math.floor(m+b*q)+1):
            u=(x-m)/(b*q+.01); t=h*q*(1-abs(u)**1.6)*(.66+.34*abs(math.cos(u*5.2+.35))); t>=1 and c.r(x,round(y1-t),x,y1,K)
W['riet']=hx('ecdc9c','d8c078','b09850','8c7440')
# ---- Rio de Saudade
from interieur import trom,kostuum,stam,kruin,bladtextuur
from interieur_r2 import bladeren
PK=W['roze']; ST_=W['steen']
def sambawand(c,x0,x1):
    """okergele wand met ruiten, roze slingerdoek bovenaan met lampjes, turkooizen onderkant"""
    O=W['oker']; T=W['turk']
    for x in range(x0,x1+1):
        b=9+round(5*math.sin(math.pi*((x-x0)%32)/32))
        for j in range(48):
            if j<b: k=PK[3] if j<1 else PK[(0,1,1,2)[((x-x0)%8)//2]]
            elif j==b: k=O[2]
            elif j<35: a=abs((x-x0)%16-8)+abs((j-11)%16-8); k=O[0] if a in(7,8) else RO[1] if j>b+2 else RO[2]
            elif j<46: k=O[2] if j==35 else T[0] if j==36 else T[2] if (x-x0)%16==15 else T[0] if (x-x0)%16==0 else T[1] if j<44 else T[2]
            else: k=T[3] if j==46 else UIT
            c.p(x,16+j,k)
    for x in range(x0,x1,32): lamp=x>x0 and abs(x-160)>40; c.r(x-2,24,x+3,29,UIT) if lamp else 0; lamp and (c.r(x-1,25,x+2,28,O[1]),c.r(x-1,25,x,26,O[0]))
def podium(w=162,d=48,h=16,trap=30):
    """houten podium: planken, gouden rand, voorkant met lampjes, trapje in het midden"""
    c=C(w,d+h+8); c.r(0,0,w-1,d+h-1,UIT); O=W['oker']; R=W['rood']
    for y in range(1,d-5):
        for x in range(1,w-1): c.p(x,y,H_[2] if y%8==7 else H_[0] if y%8==0 else H_[1] if (x+(y//8)*22)%46 else H_[2])
    c.r(1,d-5,w-2,d-2,O[1]); c.r(1,d-5,w-2,d-5,O[0]); c.r(1,d-1,w-2,d-1,UIT); c.r(1,d,w-2,d+h-2,R[2]); c.r(1,d,w-2,d+1,R[3])
    for x in range(1,w-1):
        if x%16<8: c.r(x,d+2,x,d+h-3,R[1])
    for x in range(8,w-6,12): c.r(x-2,d+4,x+3,d+9,UIT); c.r(x-1,d+5,x+2,d+8,O[1]); c.r(x-1,d+5,x,d+6,W['wit'][0])
    a=w//2-trap//2; c.r(a-1,d-4,a+trap,d+h+7,UIT)
    for q in range(4): y=d-3+q*7; c.r(a+1,y,a+trap-2,y+3,H_[0]); c.r(a+1,y+3,a+trap-2,y+3,H_[1]); c.r(a+1,y+4,a+trap-2,y+4,UIT); c.r(a+1,y+5,a+trap-2,y+6,R[2])
    return c
def golfvloer(w=144,h=64):
    """dansvloer met de golven van de stoep van Copacabana, gouden rand"""
    c=C(w,h); O=W['oker']; D=hx('6c6890','585480'); L=hx('fffcf4','f0e8e0')
    for y in range(h):
        for x in range(w): f=(y+4.6*math.sin(x*math.pi/16)*(1 if 1 else 0))%16; n=(f<8); q=f%8; c.p(x,y,(D[0] if q>1.2 else D[1]) if n else (L[0] if q<6.4 else L[1]))
    for i,k in enumerate((UIT,O[1],O[0],O[2],UIT)): c.r(i,i,w-1-i,i,k); c.r(i,h-1-i,w-1-i,h-1-i,k); c.r(i,i,i,h-1-i,k); c.r(w-1-i,i,w-1-i,h-1-i,k)
    return c
def samba():
    k=Huis('samba',20,16,(vloer('F',(1,17)),hx('f8dcb0','ecc48c','d09c60','a87444')),sambawand,W['room'],deur=9); z=k.zet; k.matk=('roze','oker')
    k.aan(podium(),79,64); k.op.append(k.mu.pop()); k.dicht[7,5:15]=True; k.dicht[7,9:11]=False; k.dicht[4,5:15]=True
    z(M.praalwagen(),160,96); z(M.plant(0),43,84); z(M.plant(1),277,75); z(M.luidspreker(),93,98); z(M.luidspreker(),227,98)
    k.leg(golfvloer(),88,154); 
    z(M.trom('rood','oker'),34,124); z(M.trom('turk','oker'),34,162); z(M.trom('oker','rood',12,14),66,146); z(M.trom('roze','oker',12,14),66,184)
    z(M.kaptafel(),276,146); z(M.poefje('roze'),276,168); z(kledingrek(),268,222,(15,11,18,12)); z(M.vaandel(),34,223)
    k.npc=[(pokemon('dj_rotom'),120,112,0),(pokemon('hitmongroove'),168,192,0),('people/beauty',200,112,0),('people/girl_3',200,176,2),('people/little_boy',120,176,3),('people/girl_1',232,144,3)]; return cellen(k)
# ---- Astrazonas
def bamboewand(c,x0,x1):
    """gevlochten bamboe tussen staanders, touwbinding, dikke balk onderaan"""
    B=W['blad']; G=hx('f0dc98','dcbc70','b88c48','8c6034')
    for x in range(x0,x1+1):
        for j in range(48):
            i=(x-x0)%32
            if j<5: k=(D_[3],D_[1],D_[0],D_[1],UIT)[j]
            elif i<7: k=UIT if i in(0,6) else (G[3] if j%14==9 else G[0] if i<3 else G[1] if i<5 else G[2]) if j%22 not in(12,13,14) else RO[1] if (i+j)%2 else RO[3]
            elif j<39: a=(x//8+(j-5)//4)%2; k=(G[1] if (j-5)%4 else G[2]) if a else (G[2] if x%8<7 else G[3]) if (j-5)%4!=1 else G[1]
            else: k=(UIT,D_[0],D_[1],D_[1],D_[1],D_[2],D_[2],D_[3],UIT)[j-39]
            c.p(x,16+j,k)
def junglezicht(w=74,h=36):
    """open luik: waterval tussen het oerwoud, met lianen ervoor"""
    c=C(w,h); G=hx('b0e078','70b858','408c50','286850'); B_=BL; c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,h-2,D_[0]); c.r(1,1,w-2,1,H_[0]); c.r(3,3,w-4,h-7,UIT); c.r(0,h-6,w-1,h-1,UIT); c.r(1,h-5,w-2,h-2,D_[0]); c.r(1,h-5,w-2,h-5,H_[0]); c.r(1,h-2,w-2,h-2,D_[2])
    for y in range(4,h-7):
        for x in range(4,w-4):
            a=9+2.4*math.sin(x*.33)+1.6*math.sin(x*.8+1); b=17+2*math.sin(x*.45+2)+1.4*math.sin(x*1.1); k=BL[0] if y<a else G[2] if y<b else G[1] if y>b+2 else G[0]
            if a<=y<a+1.4: k=G[1]
            f=round(x-w*.62)
            if abs(f)<14 and y>=10+abs(f)//4 and y<25: k=G[0] if y<12+abs(f)//4 else G[3] if (x*3+y)%7<3 else G[2]
            if abs(f)<8 and 11<y<26: k=G[3] if abs(f)==7 else BL[1] if f in(-4,1,5) and (y+f)%9>2 else BL[0] if f in(-3,2,-6,4) or (y*2+f)%13==0 else W['wit'][0]
            if y>=24: k=W['wit'][0] if abs(f)<11-(y-24)*2 or (abs(f)<13 and y==24) else BL[1] if (x+y*3)%9 else BL[0]
            c.p(x,y,k)
    for x,l in ((8,14),(13,8),(30,10),(w-12,16),(w-17,9)):
        for y in range(4,4+l): c.p(x+round(math.sin(y*.6)),y,G[3]); y%4==1 and (c.r(x-2,y,x-1,y+1,G[1]),c.r(x+1,y+1,x+2,y+2,G[0]))
    return c
LOOF=hx('a0dc74','68b850','3c8848','28604c','1c4840')
def tros(p,X,Y,r,t,fase=0):
    """één bladertros: gekartelde rand, licht linksboven, losse bladpunten op de overgang; t = eerste tint uit LOOF"""
    for y in range(int(Y-r)-1,int(Y+r)+2):
        for x in range(int(X-r)-1,int(X+r)+2):
            a=math.atan2(y-Y,x-X); d=math.hypot(x-X,(y-Y)*1.12); R=r*(.9+.1*math.cos(a*8+fase))
            if d>R: continue
            v=((x-X)*.6+(y-Y))/r+.16*math.cos(a*9+fase*2); p(x,y,LOOF[t+(3 if d>R-1.1 and v>-.35 else 0 if v<-.62 else 1 if v<.18 else 2)])
def bosrand(s,m):
    """hetzelfde blad als de kruin, twee tinten dieper, om de 48 px herhaald"""
    n=48; T=np.zeros((n,n,3),int); T[:]=LOOF[4]
    def p(x,y,k): T[y%n,x%n]=k
    for j in range(6):
        for i in range(4): tros(p,i*12+(j%2)*6+1.5*math.sin(i*2.1+j),j*8+1.2*math.sin(i*1.7+j*2.3),8.2,1,i*1.3+j)
    H,Q=m.shape; yy,xx=np.mgrid[0:H,0:Q]; s.g.a[m,:3]=T[yy%n,xx%n][m]; s.g.a[m,3]=255
def bladerkruin(w=132,h=36):
    c=C(w,h); L=[]
    for j in range(5):
        for i in range(-1,14): X=i*11+(j%2)*5.5+1.5*math.sin(i*2.7+j); Z=j*7-3+1.4*math.sin(i*1.9+j*2.2); u=abs(X-w/2)/(w/2); Z<(h-9)*math.sqrt(max(0,1-u**2.4)) and u<.88 and L.append((Z,X))
    for Z,X in sorted(L): tros(c.p,X,Z,8,0,X+Z)
    c.outline(UIT); return c
def zwam(c,X,Y,r):
    """zwam op de bast: ronde hoed van boven gezien, lichte rand, eronder schaduw"""
    A=W['teja']
    for x in range(X-r-1,X+r+2):
        e=el(x-X,r+.4)
        if abs(x-X)<=r: c.r(x,round(Y-r*.55*e)-1,x,round(Y+r*.42*e)+3,UIT)
    for x in range(X-r,X+r+1):
        e=el(x-X,r+.4); a,b=round(Y-r*.55*e),round(Y+r*.42*e); c.r(x,a,x,b,A[1]); c.r(x,b+1,x,b+2,RO[1]); x>X+r*.4 and c.r(x,a,x,b,A[2]); x<X-r*.1 and b-a>1 and c.r(x,a,x,(a+b)//2-1,A[0])
    c.r(X-r//2,Y-1,X-r//2+1,Y-1,RO[0]); r>5 and c.p(X+1,Y+1,RO[0])
def holleboom(w=92,h=112):
    """reuzenboom als één geheel: elke schorsrib loopt van boven door tot in een wortel; holte met een ronde rand van overgroeid hout"""
    N=W['donker']; c=C(w,h); m=(w-1)/2; q=33; T=np.full((h,w),-1.); E=np.zeros((h,w),bool)
    # (plek boven, plek aan de voet, einde y, dikte): buitenste eerst, zodat de voorste wortels ervoor liggen
    ribben=[(-1,-1.24,h-13,8),(1,1.24,h-13,8),(-.8,-1.02,h-7,8),(.8,1.02,h-7,8),(-.56,-.68,h-4,8),(.58,.7,h-4,8),(-.32,-.38,h-7,7.5),(.34,.4,h-7,7.5),(-.08,-.1,h-3,8),(.13,.12,h-6,6)]
    for u,f,e,d in ribben:
        for y in range(e+1):
            z=max(0,(y-(h-34))/(e-(h-34))); x0=m+q*(u*.88+(f-u*.88)*z**2.1)+1.1*math.sin(y*.13+u*7); b=d*(1-.0*z) if z<.55 else d*(1-((z-.55)/.45)**2.2*.85)
            for x in range(math.ceil(x0-b),math.floor(x0+b)+1):
                if not 0<=x<w: continue
                v=(x-x0)/b; T[y,x]=1.25+u*.75+v*.8+.28*math.sin(y*.31+u*11)*(abs(v)<.7); E[y,x]=v>.8 and z>-1
        for x in range(w):
            if 0<e<h-1 and T[e,x]>=0 and T[e+1,x]<0: E[e,x]=True
    for y,x in zip(*np.nonzero(T>-1)):
        t=T[y,x]; c.p(x,y,N[3] if E[y,x] else N[max(0,min(2,round(t)))])
    for i in range(30):                                                         # korte schorsnerven, met lichte kant links
        x=round(m+q*.92*math.sin(i*2.39)); y=(i*23)%(h-34)+4; l=5+i%4
        for j in range(l):
            if c.a[y+j,x,3] and 1<x<w-2: c.p(x,y+j,N[3] if j not in(0,l-1) else N[2]); x-1>=0 and c.a[y+j,x-1,3] and tuple(c.a[y+j,x-1,:3])==tuple(N[2]) and c.p(x-1,y+j,N[1])
    c.outline(UIT)
    b0=hx('4c3850')[0]                                                          # holte
    for y in range(40,97):
        for x in range(w):
            dx=x-m; dy=y-(60 if y<60 else 80 if y>80 else y); a=math.atan2(dy,dx); g=math.hypot(dx,dy if y<60 else dy*1.5)/(1+.025*math.sin(a*5+1))
            if g<=22.5: c.p(x,y,UIT if g>21.5 or 16<=g<17 else (N[0] if dx*.6+dy<-4 or (y>84 and dx<8) else N[1] if dx*.6+dy<9 else N[2]) if g>=17 else b0)
            if g<16 and math.hypot(dx,y-58)<14: c.p(x,y,hx('8c5c48')[0] if math.hypot(dx,y-58)<8.5 else hx('6c4850')[0])
    O=W['oker']; A=W['teja']; M=round(m); c.r(M,44,M,51,UIT); c.r(M-4,51,M+4,63,UIT); c.r(M-3,52,M+3,53,A[2]); c.r(M-3,54,M+3,60,O[1]); c.r(M-2,55,M+1,59,O[0]); c.r(M-1,56,M,58,W['wit'][0]); c.r(M-3,61,M+3,62,A[2])
    for x,K in ((M-11,'turk'),(M-3,'roze'),(M+7,'oker')): R=W[K]; c.r(x,71,x+3,76,UIT); c.r(x+1,72,x+2,75,W['wit'][1]); c.r(x-2,75,x+5,82,UIT); c.r(x-1,76,x+4,81,R[1]); c.r(x-1,76,x,79,R[0]); c.r(x+4,78,x+4,81,R[2])
    c.r(M-15,82,M+15,87,UIT); c.r(M-14,83,M+14,84,H_[0]); c.r(M-14,85,M+14,86,H_[1]); c.r(M-14,86,M+14,86,H_[2])
    zwam(c,M-31,44,7); zwam(c,M-28,57,5); zwam(c,M+31,42,6)
    return c
def kruiden():
    """touw met twee bossen drogende bloemen: stelen boven, bloemen onder"""
    c=C(32,26); c.r(0,0,31,2,UIT); c.r(1,1,30,1,RO[1])
    for i,(A,B) in enumerate((('blad','roze'),('blad','paars'))):
        m=7+i*16; b=C(16,25); R=W[A]
        for y in range(2,15):
            q=1 if y<6 else 1+(y-6)*.5; [b.p(x,y,R[0] if (x-8)*6==0 or x==round(8-q) else R[1] if (x+y//3)%3 else R[2]) for x in range(round(8-q),round(8+q)+1)]
        for x,y in ((4,14),(12,14),(8,13),(6,18),(10,18)):
            for v in range(-2,3):
                for u in range(-2,3): u*u+v*v<6 and b.p(x+u,y+v,W[B][0] if u+v<-1 else W[B][1] if u+v<2 else W[B][2])
            b.p(x,y,W['oker'][0] if B!='oker' else W['rood'][1])
        b.outline(UIT); b.r(6,6,10,7,RO[1]); c.at(b,m-8,1)
    return c
def matje(w=84,h=60):
    """gevlochten rietmat"""
    G=W['riet']; T=W['turk']; c=C(w,h)
    for y in range(h):
        for x in range(w): a=(x//6+y//6)%2; c.p(x,y,G[0 if (x%6 if a else y%6)<4 else 1])
    for i,k in enumerate((UIT,T[2],T[1],T[1],T[2])): c.r(i,i,w-1-i,i,k); c.r(i,h-1-i,w-1-i,h-1-i,k); c.r(i,i,i,h-1-i,k); c.r(w-1-i,i,w-1-i,h-1-i,k)
    for x in range(8,w-8,8): c.r(x,2,x+2,2,RO[0]); c.r(x,h-3,x+2,h-3,RO[0])
    return c
def luikgat(w=92,h=64):
    """rond gat in de vloer met touwhek; een touwladder hangt langs de rand omlaag, diep eronder rivier en kruinen in de schaduw"""
    c=C(w,h); m=(w-1)/2; Y=h/2+3; ry=h/2-5; rx=m-1; G=hx('70b858','408c50','286850','1c4c48')
    schijf(c,m,Y,rx,ry,UIT); schijf(c,m,Y+0,rx-1,ry-1,H_[1]); schijf(c,m,Y-1,rx-1.4,ry-2,H_[0]); schijf(c,m,Y,rx-5,ry-4,UIT); ix,iy=rx-6,ry-5; bin_=lambda x,y:((x-m)/ix)**2+((y-Y)/iy)**2<=1
    diep=lambda x,y:((x-m)/ix)**2+((y-Y-14)/iy)**2<=1
    for y in range(h):
        for x in range(w):
            if bin_(x,y): c.p(x,y,(D_[2] if x%8 else D_[3]) if not diep(x,y) else G[3])
    R=[(x*9+(j%2)*4+round(1.5*math.sin(x*2.3+j)),15+j*6+round(1.4*math.sin(x*1.7+j*2))) for j in range(9) for x in range(12)]
    rv=lambda y:m+9*math.sin((y-10)*.15)+3; br=lambda y:max(0,min(4.6,(y-21)*.3))
    for X,Z in R:
        if abs(X-rv(Z))<br(Z)+4: continue
        for y in range(Z-5,Z+6):
            for x in range(X-6,X+7):
                e=math.hypot((x-X)/5.6,(y-Z)/4.6)
                if e<=1 and bin_(x,y) and diep(x,y): v=(x-X)*.5+(y-Z); c.p(x,y,G[3] if e>.84 and v>0 else G[1] if v<-2.4 else G[2] if v<2.6 else G[3])
    for y in range(h):
        for x in range(w):
            f=x-rv(y)
            if bin_(x,y) and diep(x,y):
                if abs(f)<br(y)+.5*math.sin(y*.9): c.p(x,y,BL[0] if (round(f)+y*2)%9==0 else BL[1])
                elif abs(f)<br(y)+2: c.p(x,y,G[3])
                if not diep(x,y-3): c.p(x,y,UIT if not diep(x,y-1) else G[3])
    n=10; P_=[(round(m+(rx-3)*math.cos(math.pi*(1+i/(n-1)))),round(Y+(ry-3)*math.sin(math.pi*(1+i/(n-1))))) for i in range(n)]; T_=[]
    for i,((x0,y0),(x1,y1)) in enumerate(zip(P_,P_[1:])):
        if i==n//2-1: continue                                                 # opening boven de ladder
        for q in range(25): t=q/24; T_.append((round(x0+(x1-x0)*t),round(y0+(y1-y0)*t+2.5*math.sin(math.pi*t))-5))
    for x,y in T_: c.r(x-1,y-1,x+1,y+1,UIT)
    for x,y in T_: c.p(x,y,RO[1])
    for x,y in P_: c.r(x-2,max(0,y-9),x+2,y+2,UIT); c.r(x-1,max(1,y-8),x+1,y+1,H_[1]); c.r(x-1,max(1,y-8),x-1,y+1,H_[0])
    a=round(Y-ry)
    for i in range(27):                                                        # touwladder, wordt naar beneden smaller en donkerder
        y=a+2+i; q=6.5-i*.13; K=RO[0] if i<9 else RO[1] if i<18 else H_[2]; x0,x1=round(m-q),round(m+q); c.p(x0-1,y,UIT); c.p(x1+1,y,UIT); c.p(x0,y,K); c.p(x1,y,K)
        if i%5==2: c.r(x0,y,x1,y,H_[0] if i<15 else H_[1]); c.r(x0+1,y+1,x1-1,y+1,UIT)
    return c
def boom():
    k=Huis('boom',19,16,(vloer('B',(1,0)),hx('e8c08c','d4a470','b07c4c','845434')),bamboewand,hx('f0c890','d09c60','9c6838'),deur=9); z=k.zet; k.matk=('blad','oker')
    k.buiten=bosrand
    k.aan(junglezicht(),34,20); k.aan(kruiden(),206,22)
    z(holleboom(),145,118,(6,4,12,6)); k.ob.append((9999,90,0,bladerkruin(112),False))
    z(hangmat(),56,104,(1,4,6,6)); z(M.ketel(),214,108); z(M.kruidenkast(),262,87)
    k.leg(matje(),194,136); z(M.boomtafel(),236,184); z(M.houtkruk('hout'),205,176); z(M.houtkruk('hout'),267,176)
    k.leg(luikgat(),54,146); k.mag={('RAND','holleboom')}
    z(M.plant(2),36,222); z(M.mand(('rood','blad','oker','teja'),1),274,222); z(M.pot('teja'),250,222); z(M.pot('turk',1),230,222)
    k.npc=[(pokemon('nocticue'),168,144,0),('people/hex_maniac',216,128,1),('people/little_boy',168,192,2)]; return cellen(k)
# ---- Helado Heights
def blokwand(c,x0,x1):
    """ronde boomstammen op elkaar, mos in de naden, gesneden rand"""
    for x in range(x0,x1+1):
        for j in range(48):
            q=j%9; k=(H_[0],H_[1],H_[1],H_[1],H_[2],D_[2],D_[2],D_[3],UIT)[q]
            if q in(2,3) and (x*3+j*11)%53<9: k=H_[2]
            if j<4: k=(D_[3],D_[2],D_[3],UIT)[j]
            if j>=44: k=(D_[1],D_[2],D_[3],UIT)[j-44]
            c.p(x,16+j,k)
    for x in (99,212):
        for j in range(4,44,9): j+8<44 and blokje(c,x+3.5,20.5+j,4.5)
def noorderlicht(w=84,h=34):
    """panoramaraam: besneeuwde toppen onder het poollicht"""
    N=hx('34387c','4858a0','6c7cc4'); G=hx('90f0c8','58c8b0','4898a8'); Wt=W['wit']; c=C(w,h); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,h-2,H_[1]); c.r(1,1,w-2,1,H_[0]); c.r(3,3,w-4,h-7,UIT); c.r(0,h-6,w-1,h-1,UIT); c.r(1,h-5,w-2,h-2,Wt[0]); c.r(1,h-3,w-2,h-2,Wt[2]); m=w//2
    for x in range(4,w-4):
        t=25-15*math.exp(-((x-22)/9)**2)-11*math.exp(-((x-60)/11)**2)-7*math.exp(-((x-43)/7)**2)+.9*math.sin(x*1.7); a=9+3.4*math.sin(x*.13+1)
        for y in range(4,h-7):
            k=N[0] if y<14 else N[1]
            if a<=y<a+6: k=G[0] if y<a+1.5 else G[1] if (y<a+3.5 or x%3==0) else G[2]
            if (x*7+y*13)%61==0 and y<a: k=Wt[0]
            if y>=t: k=Wt[0] if y<t+6+2*math.sin(x*.9) and (x*2+y)%9<6 else Wt[2] if y<t+8 else N[2]
            if y>=h-10: k=Wt[0] if y>h-10 else Wt[1]
            c.p(x,y,k)
    for x in (w//3,w-1-w//3): c.r(x-1,3,x+1,h-7,UIT); c.r(x,3,x,h-7,H_[1])
    return c
def reuzenhaard(w=84,h=88):
    """natuurstenen haard tot het plafond: schoorsteen, schouw met spullen en winterkrans, groot vuur"""
    c=C(w,h); m=w//2; S=ST_; b0=hx('483c58')[0]
    def stenen(x0,y0,x1,y1,s):
        c.r(x0-1,y0-1,x1+1,y1+1,UIT); c.r(x0,y0,x1,y1,S[3]); y=y0; j=0
        while y<=y1:
            hh=(8,6,9,7)[(j+s)%4]; x=x0-((j*7+s)%9)
            i=0
            while x<=x1:
                ww=(13,9,16,11)[(i+j*3+s)%4]; a,b,u=max(x0,x),min(x1,x+ww-2),min(y1,y+hh-2); R=(S[1],S[1],S[2],hx('d0c8c0')[0])[(i*5+j*3+s)%4]
                if b>=a and u>=y: c.r(a,y,b,u,R); c.r(a,y,b,y,S[0]); c.r(a,y,a,u,S[0]) if R!=S[2] else 0; c.r(a,u,b,u,S[2]); b-a>5 and [c.p(q,v,S[3]) for q,v in ((a,y),(b,y),(a,u),(b,u))]
                x+=ww; i+=1
            y+=hh; j+=1
    stenen(17,1,w-18,34,0); stenen(5,42,w-6,h-6,3)
    c.r(0,32,w-1,41,UIT); c.r(1,33,w-2,40,H_[1]); c.r(1,33,w-2,35,H_[0]); c.r(1,39,w-2,40,H_[2]); [c.r(x,37,x+6,37,H_[2]) for x in (8,30,52,68)]
    for y in range(42,h-6):                                                    # boog van sluitstenen
        for x in range(4,w-4):
            u=x-m+.5; v=min(0,y-62); q=lambda g:(u/(20+g))**2+(v/(14+g*.8))**2<=1
            if q(5): c.p(x,y,b0 if q(0) else UIT if q(1) or not q(4) else UIT if y>62 and y%7==6 or v<0 and int((math.atan2(v,u)+math.pi)*5.1)%2 and abs(((math.atan2(v,u)+math.pi)*5.1)%1-.5)<.14 else S[0] if u<4 else S[1])
    vuur(c,m-.5,h-9,16,27)
    for x0 in (m-17,m-2): c.r(x0,h-14,x0+18,h-7,UIT); c.r(x0+1,h-13,x0+17,h-8,D_[1]); c.r(x0+1,h-13,x0+17,h-12,D_[0]); c.r(x0+13,h-12,x0+17,h-8,RO[1]); c.r(x0+15,h-11,x0+15,h-9,H_[2])
    c.r(0,h-6,w-1,h-1,UIT); c.r(1,h-5,w-2,h-2,S[1]); c.r(1,h-5,w-2,h-5,S[0]); [c.r(x,h-4,x,h-2,S[3]) for x in range(14,w-4,17)]
    for x,K in ((6,W['turk']),(w-15,W['rood'])): c.r(x,24,x+8,32,UIT); c.r(x+1,25,x+7,31,K[1]); c.r(x+1,25,x+2,31,K[0]); c.r(x+6,26,x+7,31,K[2]); c.r(x+1,25,x+7,25,K[0]); c.r(x+2,26,x+6,26,UIT); c.r(x+2,29,x+6,29,RO[0])
    G=W['blad'][1:]; k=C(30,30)                                      # winterkrans van sparrentakken met besjes en strik
    for q in range(26):
        a=q*2*math.pi/26; x,y=14.5+9.6*math.cos(a),13.5+9.4*math.sin(a); r=3.3+.5*(q%2)
        for v in range(-4,5):
            for u in range(-4,5): d=math.hypot(u,v); d<r and k.p(round(x+u),round(y+v),G[2] if d>r-1.1 and u+v>1 else G[0] if u+v<-2 else G[1])
    for a in (.5,1.0,2.2,2.8,3.7,4.4,5.2,5.9): x,y=round(14.5+9.4*math.cos(a)),round(13.5+9.2*math.sin(a)); k.r(x,y,x+1,y+1,W['rood'][1]); k.p(x,y,W['rood'][0])
    k.outline(UIT); R=W['rood']
    for t in (-1,1):
        for q in range(6): x=round(14.5+t*(1.5+q)); k.r(x,22-q//2,x,24+q//2,R[0] if t<0 else R[1]); k.p(x,21-q//2,UIT); k.p(x,25+q//2,UIT)
        x=round(14.5+t*7.5); k.r(x,20,x,27,UIT)
    k.r(13,21,16,25,UIT); k.r(14,22,15,24,R[2]); c.at(k,m-15,2)
    return c
def blokje(c,cx,cy,r,x0=0,x1=999):
    B=W['bleek']
    for y in range(int(cy-r),int(cy+r)+2):
        for x in range(int(cx-r),int(cx+r)+2):
            d=math.hypot(x-cx,y-cy); 
            if d<=r and x0<=x<=x1: c.p(x,y,UIT if d>r-1 else H_[2] if d>r-2 and x+y>cx+cy else H_[1] if d>r-2 else B[1] if d>r*.45 else B[2])
def lange_bank(w=70):
    c=C(w,16); c.r(0,0,w-1,10,UIT); c.r(1,1,w-2,6,H_[1]); c.r(1,1,w-2,2,H_[0]); c.r(1,4,w-2,4,H_[2]); c.r(1,6,w-2,6,UIT); c.r(1,7,w-2,9,H_[2]); [(c.r(x,9,x+5,15,UIT),c.r(x+1,9,x+4,14,H_[2])) for x in (3,w-9)]; return c
def berghut():
    k=Huis('berghut',20,16,(vloer('F',(1,17)),hx('d8a878','c49464','a47048','784c38')),blokwand,hx('ffffff','ece8f4','b8c0dc'),deur=9); z=k.zet; k.vak='hout'
    k.vide=[(224,64,303,103,15)]; k.dicht[6:8,14:19]=True; k.dicht[4:7,14]=True; k.dicht[6:8,15]=False
    k.aan(noorderlicht(76),20,20); k.aan(raamrond(),258,24)
    z(reuzenhaard(),154,104,(7,4,12,6))
    z(bed('blauw'),282,98,(16,5,18,5))
    z(M.houtstapel(),41,108)
    k.leg(kleed(148,85,'room','rood','blauw',ruit=False),80,132); z(lange_bank(),154,155,(7,9,11,9)); z(M.huttafel(),154,194); z(lange_bank(),154,212,(7,12,11,12))
    z(M.skis(),45,180); z(slee(),45,222,(1,12,4,13)); z(spar(),280,221,(14,13,16,13)); z(lage_kast(),88,100)
    k.npc=[(pokemon('globsnail'),200,128,0),('people/hiker',104,128,1),('people/old_man_1',248,192,2),('people/girl_2',104,176,3)]; return cellen(k)
def raamrond():
    """klein raam met luikjes boven het bed"""
    c=C(36,28); c.r(0,0,35,27,UIT); R=W['rood']
    for x in (1,27): c.r(x,1,x+7,26,R[1]); c.r(x,1,x,26,R[0]); [c.r(x+2,y,x+5,y,R[3]) for y in (6,11,16,21)]
    c.r(9,1,26,26,H_[1]); c.r(10,3,25,22,UIT); c.r(11,4,24,21,hx('34387c')[0]); c.r(11,17,24,21,W['wit'][0]); [c.p(x,y,W['wit'][0]) for x,y in ((12,6),(15,9),(13,13),(21,6),(23,10),(20,13))]; [c.r(x,17-q,x,17,W['wit'][0]) for x,q in ((11,0),(12,1),(13,2),(14,3),(15,2),(16,1),(19,1),(20,2),(21,3),(22,2),(23,1))]; c.r(17,4,18,21,H_[0]); [c.p(x,y,W['steen'][1]) for x,y in ((14,16),(15,16),(15,17),(15,18),(14,18),(22,17),(22,18),(23,18),(21,20),(12,20))]; c.r(8,0,8,26,UIT); c.r(27,0,27,26,UIT); c.r(8,23,27,27,UIT); c.r(9,24,26,25,W['wit'][0]); c.r(9,26,26,26,W['wit'][2]); return c
def _noem(f):
    def g(*a,**k):
        o=f(*a,**k)
        if isinstance(o,C):
            o.naam=f.__name__ if f.__name__!='st' else a[0]
            if f.__name__ in ('st','pokemon'): o.bron='game'
        return o
    return g
for _n,_f in list(globals().items()):                                         # namen voor kamercheck.py
    if callable(_f) and getattr(_f,'__code__',None) and _n not in ('hx','_noem','_f','bosrand') and not _n.startswith('_') and _n not in ('wever','zout','samba','boom','berghut','poppen','center','Image'): globals()[_n]=_noem(_f)
KAMERS=[wever,zout,samba,boom,berghut]
if __name__=='__main__':
    uit=sys.argv[1]; os.makedirs(uit,exist_ok=True); nm=[a for a in sys.argv[2:] if a!='snel']
    from binnen import bereik,set_maken
    for f in KAMERS:
        if nm and f.__name__ not in nm: continue
        k=f()
        if 'snel' in sys.argv:
            k.teken(); im=k.g.a[...,:3].copy(); L=sorted([(t[0],0,t) for t in k.ob]+[(t[2],1,t) for t in k.npc],key=lambda t:t[:2])
            for _,s,t in L:
                if s: q=k.npc; k.npc=[t]; poppen(k,im,np.zeros(im.shape[:2],bool)); k.npc=q
                else: _,X,Y,o,_=t; y0=max(0,-Y); a=o.a[y0:]; T=im[Y+y0:Y+o.h,X:X+o.w]; m=a[:T.shape[0],:T.shape[1],3]>0; T[m]=a[:T.shape[0],:T.shape[1],:3][m]
            print(k.naam,'los',[(int(x),int(y)) for y,x in zip(*np.nonzero(~k.dicht)) if (x,y) not in bereik(k)])
        else: print(set_maken(k.naam,[k],f'{uit}/{k.naam}')); im=poppen(k,k.beeld.copy(),k.boven)
        Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save(f'{uit}/{k.naam}.png')
