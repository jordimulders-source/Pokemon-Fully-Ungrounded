"""Huizen van binnen, ronde 3 (27 dec): elke woning is een ontworpen ruimte met hoge wand, vaste bouwkunst (balken, nis, vide met trap) en één groot blikvangerstuk.
python3 -B huizen_binnen.py <uitmap> [snel] [naam ...]"""
from hightech import *
from interieur import st,vloer,kleed,kleed2,W,oven,mandje,pot,bordje,mok,bol_,hout_,plank,verf
from interieur import bel as _b
H_=W['warm']; D_=W['donker']; RO=W['room']; TJ=W['teja']; BL=W['blauw']; RZ=W['roze']
class Huis:
    def __init__(s,naam,w,h,vl,wand,lijst=W['room'],hoog=48,deur=None):
        s.naam=naam; s.W,s.H=w,h; s.g=C(w*P,h*P); s.b=C(w*P,h*P); s.dicht=np.ones((h,w),bool); s.dicht[4:h-2,1:w-1]=False; s.d=deur or w//2; s.dicht[h-2,s.d:s.d+2]=False; s.gedrag=np.zeros((h,w),int); s.gedrag[h-2,s.d:s.d+2]=MBN['MB_SOUTH_ARROW_WARP']; s.mat=(s.d,h-2); s.ob=[]; s.op=[]; s.mu=[]; s.vide=[]; s.achter=[]; s.npc=[]; s.vl,s.wand,s.lijst=vl,wand,lijst
    zet=Center.zet
    def leg(s,o,x,y): s.op.append((o,x,y))
    def aan(s,o,x,y): s.mu.append((o,x,y))
    def teken(s):
        H,Q=s.H*P,s.W*P; c=s.g; x1=Q-17; y1=(s.H-2)*P-1; bn=np.zeros((H,Q),bool); bn[16:y1+1,16:x1+1]=True; dx=s.d*P; bn[y1+1:y1+17,dx:dx+32]=True; vl=bn.copy(); vl[:64]=False
        t,R=s.vl; h,w=t.shape; e=np.zeros((H,Q),int); e[64:71,16:x1+1]=1; e[64:,16:20]=1
        for a0,b0,a1,b1,rep in s.vide: e[b1+26:b1+34,a0:a1+1]=1; b0==64 and None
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
        c.a[c.a[...,3]==0]=(0,0,0,255)
        for _,X,Y,o,_ in sorted(s.ob,key=lambda t:t[0]): s.b.at(o,X,Y)
        s.over=(s.b.a[...,3]>0).reshape(s.H,P,s.W,P).any((1,3))&~s.dicht
        for x,y in s.achter: s.over[y,x]=True
        return s
    def teken_vide(s,c,e,x0,y0,x1,y1,trap):
        """verhoogde vloer: planken in de andere richting, lichte rand, voorkant van 16 px met vakken, trap op kolom trap"""
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): t=2 if (x-x0)%8==7 else 0 if (x-x0)%8==0 else 1; t=t if (y+((x-x0)//8%2)*20)%40 else 2; c.p(x,y,H_[min(3,t+e[y,x])])
        b=y1+25; c.r(x0,y0,x0,b,UIT); c.r(x0+1,y0,x0+4,y1,H_[1]); c.r(x0+1,y0,x0+2,y1,H_[0]); c.r(x0+5,y0,x0+5,y1,UIT); c.r(x0,y1-4,x1,y1,UIT); c.r(x0+1,y1-3,x1,y1-1,H_[1]); c.r(x0+1,y1-3,x1,y1-2,H_[0]); c.r(x0+1,y1+1,x1,b-1,D_[2]); c.r(x0+1,y1+1,x1,y1+3,D_[3]); c.r(x0,b,x1,b,UIT)
        K=[W[q] for q in ('rood','turk','oker','roze','blauw')]; X=trap*P
        for i,(a,e_) in enumerate(((x0+2,X-3),(X+18,X+31),(X+33,x1-1))):          # vakken met rollen stof onder de vloer
            c.r(a,y1+5,e_,b-2,UIT); c.r(a+1,y1+6,e_-1,b-3,D_[3])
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
def strengen(n,K):
    """waslijn met strengen geverfde wol te drogen"""
    c=C(n*13+2,24)
    for x in range(c.w): c.p(x,round(1+3*(1-((x-c.w/2)/(c.w/2))**2)),UIT)
    for i in range(n):
        x=2+i*13; y=round(1+3*(1-((x+5-c.w/2)/(c.w/2))**2)); R=W[K[i%len(K)]]; h=16+(i*5)%4
        c.r(x,y,x+9,y+h,UIT); c.r(x+1,y+h+1,x+8,y+h+1,UIT)
        for q in range(8): c.r(x+1+q,y+1,x+1+q,y+h-(q in(0,7)),R[(0,1,1,2,0,1,2,2)[q]])
        c.r(x+1,y+6,x+8,y+7,R[3]); c.r(x+2,y,x+7,y,UIT)
    return c
def grootgetouw(w=66,h=66):
    """groot trapgetouw: zwaar frame, schering, half afgewerkt kleed met condor en ruiten dat over de rol naar voren komt"""
    c=C(w,h)
    for x in (0,w-8): c.r(x,0,x+7,h-1,UIT); c.r(x+1,1,x+6,h-2,H_[1]); c.r(x+1,1,x+2,h-2,H_[0]); c.r(x+6,1,x+6,h-2,H_[2]); [c.r(x+2,y,x+5,y+2,W['rood'][1]) or c.r(x+3,y,x+4,y+2,W['oker'][1]) for y in (12,30)]
    c.r(4,2,w-5,9,UIT); c.r(5,3,w-6,8,H_[1]); c.r(5,3,w-6,4,H_[0]); c.r(5,8,w-6,8,H_[2]); [c.r(x,3,x+2,8,(W['rood'],W['turk'],W['oker'])[x//11%3][1]) for x in range(12,w-12,11)]
    a,b=8,w-9; c.r(a,10,b,24,RO[1]); [c.r(x,10,x,24,RO[3]) for x in range(a+1,b,3)]; c.r(a,10,b,10,RO[3]); c.r(5,16,w-6,20,UIT); c.r(6,17,w-7,19,D_[1]); c.r(6,17,w-7,17,D_[0])
    Rr,Tt,Oo,Bb=W['rood'],W['turk'],W['oker'],W['blauw']; c.r(a,24,b,24,UIT); c.r(a,25,b,h-14,Rr[1])
    for y,k in ((25,Oo[1]),(26,Tt[1]),(27,Tt[1]),(28,Oo[1]),(h-19,Oo[1]),(h-18,Tt[1]),(h-17,Tt[1]),(h-16,Oo[1])): c.r(a,y,b,y,k)
    m=w//2; cy=38
    for j in range(-8,9):                                          # grote ruit
        q=7-abs(j)
        for k,z in ((Oo[1],0),(D_[3],1),(Tt[1],2),(RO[0],5)):
            if q-z>=0: c.r(m-(q-z)*2,cy+j,m+(q-z)*2-1,cy+j,k)
    for s in (-1,1):
        for z,k in ((5,Oo[1]),(4,D_[3]),(2,RO[0]),(0,Rr[1])) if 1 else ((7,Oo[1]),(5,D_[3]),(3,RO[0]),(1,Rr[1])):
            for j in range(-z,z+1): x=m+s*20; c.r(max(a,x-(z-abs(j))),cy+j,min(b,x+(z-abs(j))),cy+j,k)
    c.r(2,h-15,w-3,h-7,UIT); c.r(3,h-14,w-4,h-8,Rr[1]); c.r(3,h-14,w-4,h-13,Rr[0]); c.r(3,h-9,w-4,h-8,Rr[2]); [c.r(x,h-14,x+3,h-8,(Oo,Tt,Oo)[x//10%3][1]) for x in range(9,w-10,10)]; c.r(a,h-6,b,h-5,UIT); c.r(10,h-6,24,h-2,UIT); c.r(w-25,h-6,w-11,h-2,UIT); c.r(11,h-5,23,h-3,H_[1]); c.r(w-24,h-5,w-12,h-3,H_[1]); return c
def wolkast(w=46,h=48):
    c=C(w,h+9); o=_wolkast(w,h); c.at(o,0,9); c.at(mandje('oker','rood','turk'),0,1); c.at(mandje('roze','blauw','blad'),w-22,1); return c
def _wolkast(w=46,h=50):
    """kast tot het plafond met rollen wol, elk vak een kleurverloop, bovenop manden"""
    c=C(w,h); c.r(0,10,w-1,h-1,UIT); c.r(1,11,w-2,h-2,H_[1]); c.r(1,11,w-2,13,H_[0]); c.r(1,11,2,h-2,H_[0]); c.r(w-2,11,w-2,h-2,H_[2]); K=['rood','teja','oker','blad','turk','blauw','paars','roze']
    for j in range(3):
        y=15+j*10; c.r(3,y,w-4,y+8,UIT); c.r(4,y+1,w-5,y+7,D_[3])
        for i in range(5):
            R=W[K[(i+j*2+(j>1))%8]]; x=4+i*8-(i>3); c.r(x+1,y+2,x+5,y+7,R[1]); c.r(x,y+3,x+6,y+6,R[1]); c.r(x+1,y+2,x+3,y+3,R[0]); c.r(x+5,y+5,x+6,y+6,R[2]); c.r(x+2,y+7,x+5,y+7,R[2]); c.r(x+3,y+4,x+4,y+5,D_[3])
    return c
def kuip(K,w=30):
    """houten verfkuip met gekleurd bad en een streng wol over de rand"""
    R=W[K]; c=C(w,30); m=(w-1)/2; cil(c,m,10,23,m-1,6,H_,H_)
    for y in (15,22):
        for x in range(1,w-1): e=6*el(x-m,m-.8); c.r(x,round(y+e),x,round(y+e)+1,W['steen'][1 if x<m else 2])
    for x in range(4,w-3,5): e=6*el(x-m,m-.8); [c.p(x,y,H_[3]) for y in range(round(11+e),round(23+e)) if y not in (round(15+e),round(16+e),round(22+e),round(23+e))]
    schijf(c,m,10,m-3,4.6,UIT); schijf(c,m,10,m-4,3.8,R[2]); schijf(c,m-1,10,m-7,2.6,R[1]); c.r(8,8,12,8,R[0]); c.r(15,11,19,11,R[0]); c.r(w-11,4,w-5,20,UIT); c.r(w-10,5,w-6,19,R[1]); c.r(w-10,5,w-9,19,R[0]); c.r(w-6,8,w-6,19,R[2]); c.r(w-10,16,w-6,16,R[3]); return c
def grootoven(w=52,h=66):
    """lemen haardoven met schoorsteen tot het plafond, pan op het vuur, houtvak"""
    A=W['teja']; c=C(w,h); m=(w-1)/2; c.r(17,0,34,24,UIT); c.r(18,0,33,24,A[1]); c.r(18,0,20,24,A[0]); c.r(31,0,33,24,A[2]); [c.r(17,y,34,y+3,UIT) or c.r(18,y+1,33,y+2,W['oker'][1]) for y in (6,)]
    for y in range(18,h-14):
        q=(m)*math.sqrt(max(0,1-((y-40)/23)**2)) if y<40 else m
        a,b=math.ceil(m-q),math.floor(m+q); c.r(a,y,b,y,UIT)
        for x in range(a+1,b): u=(x-m)/m*.8+(y-28)/40; c.p(x,y,A[0] if u<-.42 else A[1] if u<.4 else A[2])
    for i in range(-3,4): x=round(m+i*6.4); y=round(28+abs(i)**1.8*.9); c.r(x-1,y,x+2,y+2,W['oker'][1]); c.r(x,y+1,x+1,y+1,RO[0])
    for y in range(33,h-15):
        q=12 if y>41 else 12*math.sqrt(max(0,1-((y-42)/9.5)**2)); c.r(round(m-q-2),y,round(m+q+2),y,UIT); q>1 and c.r(round(m-q),y,round(m+q),y,hx('483c58')[0])
    for y in range(40,h-15): q=(y-39)*.8+math.sin(y*2)*1.2; c.r(round(m-q),y,round(m+q),y,W['rood'][1]); q>3 and c.r(round(m-q+2.4),y,round(m+q-2.4),y,W['oker'][1]); q>6 and c.r(round(m-3),y,round(m+3),y,W['oker'][0])
    c.r(0,h-15,w-1,h-1,UIT); c.r(1,h-14,w-2,h-11,A[0]); c.r(1,h-10,w-2,h-2,A[1]); c.r(w-6,h-10,w-2,h-2,A[2]); c.r(7,h-9,w-8,h-2,UIT); 
    for i in range(6): x=8+i*6; c.r(x,h-7,x+4,h-3,W['warm'][1]); c.r(x+1,h-6,x+3,h-4,RO[1]); c.p(x+2,h-5,H_[2])
    return c
def kookspul():
    """rek met pannen, pepers en knoflook"""
    c=C(44,24); c.r(0,0,43,3,UIT); c.r(1,1,42,2,H_[1])
    for x,r,K in ((7,5,W['steen']),(20,4,W['teja'])): c.r(x,4,x,8,UIT); [c.p(x+i,8+r+j,UIT if math.hypot(i,j)>r-.2 else K[0] if i+j<-3 else K[1] if i+j<3 else K[2]) for i in range(-r,r+1) for j in range(-r,r+1) if math.hypot(i,j)<r+.6]
    for x,K in ((29,W['rood']),(37,RO)):
        c.r(x,4,x,6,UIT)
        for i in range(4): y=6+i*4; c.r(x-3,y,x+3,y+3,UIT); c.r(x-2,y,x-1,y+2,K[1]); c.p(x-2,y,K[0]); c.r(x+1,y,x+2,y+2,K[1]); c.p(x+2,y+2,K[2])
        c.r(x-1,22,x+1,22,UIT)
    return c
def spinnewiel():
    c=C(34,34); m=(12,14)
    for y in range(28):
        for x in range(26):
            d=math.hypot(x-m[0],y-m[1])
            if 8<d<12.4: c.p(x,y,UIT if d>11.4 or d<9 else H_[0] if x+y<22 else H_[1])
            elif d<=8 and (abs(x-m[0])<1 or abs(y-m[1])<1 or abs(abs(x-m[0])-abs(y-m[1]))<1): c.p(x,y,H_[2])
            if d<2.6: c.p(x,y,UIT if d>1.6 else W['rood'][1])
    c.r(3,26,32,31,UIT); c.r(4,27,31,30,H_[1]); c.r(4,27,31,27,H_[0]); [c.r(x,30,x+3,33,UIT) or c.r(x+1,30,x+2,32,H_[2]) for x in (4,27)]; c.r(26,8,28,27,UIT); c.r(27,9,27,26,H_[1]); c.at(bol_('roze'),22,2); return c
def tafel_(w,h,K='hout'):
    """zware houten tafel, planken bovenblad, vier poten"""
    R=W[K]; c=C(w,h+9); c.r(0,0,w-1,h+3,UIT); c.r(1,1,w-2,h-2,R[1]); [c.r(1,y,w-2,y,R[2]) for y in range(7,h-3,7)]; c.r(1,1,w-2,1,R[0]); c.r(1,1,1,h-2,R[0]); [c.r(x,y,x+5,y,R[0]) for x,y in ((6,4),(w-20,4),(14,11),(w-12,11)) if y<h-2]; c.r(1,h,w-2,h+2,R[2])
    for x in (2,w-7): c.r(x,h+3,x+4,h+8,UIT); c.r(x+1,h+3,x+3,h+7,R[2]); c.r(x+1,h+3,x+1,h+7,R[1])
    return c
def pokemon(soort,spiegel=False):
    q=Image.open(echt.REPO+f'graphics/pokemon/{soort}/icon.png'); a=np.array(q)[:32]; a=a[:,::-1] if spiegel else a; pal=np.array(q.getpalette()).reshape(-1,3); ys,xs=np.nonzero(a); c=C(xs.max()-xs.min()+1,ys.max()-ys.min()+1)
    for y,x in zip(ys,xs): c.p(x-xs.min(),y-ys.min(),tuple(int(v)&0xF8 for v in pal[a[y,x]]))
    return c
def samen(b,*op):
    for o,x,y in op: b.at(o,x,y)
    return b
def ingang(k,*c):
    for x,y in c: k.dicht[y,x]=False
def droogrek(K):
    """staand rek waar geverfde wol hangt te drogen"""
    c=C(54,38); b=strengen(4,K); 
    for x in (0,50): c.r(x,2,x+3,37,UIT); c.r(x+1,3,x+2,36,H_[1]); c.r(x+1,3,x+1,36,H_[0])
    c.r(0,2,53,6,UIT); c.r(1,3,52,5,H_[1]); c.r(1,3,52,3,H_[0]); 
    for i,k in enumerate(K):
        R=W[k]; x=6+i*11; c.r(x,1,x+8,24+i%2*3,UIT); [c.r(x+1+q,2,x+1+q,23+i%2*3,R[(0,1,1,2,1,2,2)[q]]) for q in range(7)]; c.r(x+1,8,x+7,9,R[3])
    return c
def pepers():
    c=C(20,24)
    for x,K in ((4,W['rood']),(14,RO)):
        c.r(x,0,x,3,UIT)
        for i in range(4): y=3+i*4; c.r(x-4,y,x+4,y+4,UIT); c.r(x-3,y,x-1,y+3,K[1]); c.p(x-3,y,K[0]); c.r(x+1,y,x+3,y+3,K[1]); c.r(x+2,y+3,x+3,y+3,K[2])
    return c
def wever():
    k=Huis('wever',18,15,(vloer('F',(1,17)),hx('f0cc98','e0b47c','c4905c','986444')),leemwand,W['room'],deur=8); z=k.zet
    k.aan(panorama(56),210,21)
    k.vide=[(208,64,271,103,14)]; k.dicht[6:8,13:17]=True; k.dicht[4:7,13]=True; k.dicht[6:8,14]=False
    z(wolkast(),41,80,(1,4,3,4)); z(grootoven(),97,84,(4,4,7,4)); z(grootgetouw(),177,98,(9,4,12,5))
    k.leg(kleed(124,76,'room','rood','turk',ruit=False),76,116); z(samen(tafel_(56,22),(bordje('oker'),6,4),(mok('turk'),20,4),(bol_('roze'),33,3),(bol_('blauw'),43,8)),138,174,(7,9,10,10))
    for x in (94,182): z(st('krukY',h='warm'),x,164,(x//16,9,x//16,9))
    z(kuip('blauw'),33,130,(1,7,2,7)); z(kuip('rood'),33,162,(1,9,2,9)); z(droogrek(('blauw','rood','oker','turk')),45,204,(1,11,4,12))
    z(st('bed1',b='rood',p='rood',h='warm'),256,96,(15,5,16,6)); z(spinnewiel(),230,162,(13,9,15,9)); z(mandje('rood','turk','oker'),256,202,(15,12,16,12)); z(st('plantC'),134,82,(8,4,8,4)); k.dicht[11,13:15]=True
    k.npc=[('people/old_woman',168,112,1),('people/little_girl',200,192,3),(pokemon('palpaca',True),226,192,0)]; return k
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
def pilaar(h=60):
    c=C(22,h); m=10.5; cil(c,m,8,h-8,8,1,Z_,Z_)
    for y in range(12,h-8,9): c.r(3,y,18,y,Z_[3]); c.r(3,y+1,18,y+1,Z_[0])
    for y in (2,h-10): c.r(0,y,21,y+8,UIT); c.r(1,y+1,20,y+7,Z_[1]); c.r(1,y+1,20,y+2,Z_[0]); c.r(16,y+3,20,y+7,Z_[2]); c.r(1,y+7,20,y+7,Z_[3])
    return c
def vlakte(w=92,h=31):
    """panoramaraam: zoutvlakte bij zonsondergang met spiegeling"""
    c=C(w,h); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,h-2,Z_[1]); c.r(1,1,w-2,1,Z_[0]); c.r(3,3,w-4,h-7,UIT); c.r(0,h-5,w-1,h-1,UIT); c.r(1,h-4,w-2,h-2,Z_[0]); c.r(1,h-2,w-2,h-2,Z_[2]); L=hx('88a8e8','b0b0f0','e0b8e8','f8c0d0','ffd8b0','ffeca8'); m=w//2
    for y in range(4,h-7):
        for x in range(4,w-4):
            q=y-4; hor=11; s=q if q<hor else 2*hor-q-1; k=L[max(0,min(5,s//2+(1 if (x+y)%2 and s%2 else 0)))]; berg=8.6-2.8*abs(math.sin(x*.075+.6))
            if s>=berg and s<hor: k=hx('9080c0')[0] if q<hor else hx('b098d0')[0]
            if math.hypot(x-m,s-8)<4.4: k=hx('fff8d0')[0]
            if q>=hor and q%3==2 and (x+q*7)%19<5: k=Z_[0]
            c.p(x,y,k)
    for x in (w//3,w-1-w//3): c.r(x-1,3,x+1,h-7,UIT); c.r(x,3,x,h-7,Z_[1])
    return c
def krooncluster(w=72,h=66,K='roze',s=0):
    """groot kristalblok dat uit de grond groeit"""
    R=W[K]; c=C(w,h); rnd=[(30,60,58,8.5,0),(17,62,42,6.5,-7),(43,62,46,7,7),(8,63,24,4.8,-7),(52,63,27,4.8,6),(24,64,25,5.4,-2),(38,64,20,4.8,3)]
    for cx,b,hh,r,sch in rnd:
        cx+=6
        for y in range(hh):
            q=min(r,(y+.5)*r/(r*1.25)); m=cx+sch*(hh-y)/hh; a,e=round(m-q),round(m+q); Y=b-hh+1+y; n=e-a+1; c.r(a-1,Y,e+1,Y,UIT); k=a+max(1,round(n*.3)); l=a+round(n*.7); c.r(a,Y,k-1,Y,R[1]); c.r(k,Y,l-1,Y,R[0] if (y+a)%17>2 else W['wit'][0]); c.r(l,Y,e,Y,R[2]); y>hh*.72 and c.r(l,Y,e,Y,R[3]); 
            if y>r*1.25: c.p(k,Y,W['wit'][0])
        c.r(round(cx-r),b+1,round(cx+r),b+1,UIT)
    return c
def nisbed(K='roze',w=48,h=56):
    """bed uitgehakt in een blok zout, met gordijn"""
    R=W[K]; c=C(w,h); c.r(0,2,w-1,h-1,UIT); c.r(2,0,w-3,3,UIT); c.r(1,3,w-2,h-2,Z_[1]); c.r(3,1,w-4,3,Z_[0]); c.r(1,3,w-2,5,Z_[0]); c.r(w-5,6,w-2,h-2,Z_[2])
    for y in range(9,h-13): q=16 if y>20 else 16*math.sqrt(max(0,1-((y-21)/13)**2)); m=w/2-.5; c.r(round(m-q-1),y,round(m+q+1),y,UIT); q>1 and c.r(round(m-q),y,round(m+q),y,hx('685c94')[0])
    c.r(9,h-31,w-10,h-14,UIT); c.r(9,h-30,w-10,h-20,R[1]); c.r(9,h-30,w-10,h-29,R[0]); c.r(9,h-32,w-10,h-31,W['wit'][0]); c.r(11,h-36,24,h-29,UIT); c.r(10,h-35,25,h-30,UIT); c.r(11,h-35,24,h-30,W['wit'][0]); c.r(13,h-31,24,h-30,W['wit'][2]); c.r(23,h-34,24,h-30,W['wit'][1]); [c.r(x,h-27,x+2,h-25,W['oker'][1]) for x in range(12,w-13,7)]; c.r(9,h-19,w-10,h-14,R[2]); c.r(9,h-20,w-10,h-20,UIT); c.r(9,h-15,w-10,h-15,R[3])
    for i in range(7): x=w-17+i; c.r(x,12+abs(i-3)//2,x,h-14,W['blauw'][(0,1,1,2,1,2,3)[i]])
    c.r(w-18,14,w-18,h-14,UIT); c.r(1,h-13,w-2,h-13,UIT); c.r(1,h-12,w-2,h-2,Z_[1]); c.r(1,h-12,w-2,h-11,Z_[0]); [c.r(x,h-10,x,h-2,Z_[3]) or c.r(x+1,h-10,x+1,h-2,Z_[0]) for x in (15,31)]; return c
def zoutoven(w=48,h=64):
    c=grootoven(52,h); o=C(52,h); o.a[:]=c.a; A=W['teja']
    for i,k in enumerate(A): o.a[(c.a[...,:3]==np.array(k)).all(-1)&(c.a[...,3]>0),:3]=Z_[i]
    return o
def zoutberg():
    """berg los zout met korrels en een schep erin"""
    c=C(48,40); m=20
    for i in range(24): x=31+i//3; c.r(x-1,3+i,x+2,3+i,UIT)
    for i in range(24): x=31+i//3; c.r(x,3+i,x+1,3+i,H_[1]); c.p(x,3+i,H_[0])
    c.r(27,1,35,3,UIT); c.r(28,1,34,2,H_[1])
    for x in range(1,40):
        u=(x-m)/19; t=9+26*abs(u)**1.7*(1 if u<0 else 1.02)+math.sin(x*.9)*.7; b=35+3*el(x-m,19.6)
        if t>b: continue
        for y in range(round(t),round(b)+1): v=u*.9+(y-14)/60; c.p(x,y,ZR[3] if y>b-1.5 else Z_[3] if (x*7+y*5)%37==0 and v>-.2 else Z_[0] if v<.02+math.sin(y*.8)*.08 else Z_[1] if v<.42 else ZR[2])
    c.outline(UIT); return c
def kroonlamp():
    """hanglamp van kristal"""
    c=C(40,24); c.r(19,0,20,7,UIT); 
    for x,y,h in ((5,9,9),(13,11,11),(21,12,11),(29,11,11),(35,9,9)): c.r(x-3,y,x+2,y+h-3,UIT); c.r(x-2,y+h-2,x+1,y+h-2,UIT); c.r(x-1,y+h-1,x,y+h-1,UIT); c.r(x-2,y,x-1,y+h-3,W['oker'][0]); c.r(x,y,x+1,y+h-3,W['teja'][0]); c.p(x-1,y+h-2,W['teja'][1])
    c.r(1,6,38,10,UIT); c.r(2,7,37,9,Z_[1]); c.r(2,7,37,7,Z_[0]); return c
def spiegelvijver(w=112,h=56):
    """pekelpoel: opgehoopte zoutkorst eromheen, verdiepte achterrand, water met de lucht erin"""
    c=C(w,h); L=hx('a8b8f0','c8bcf0','f0c4e0','ffd8c0'); D=np.zeros((h,w))
    for y in range(h):
        for x in range(w): u=(x-w/2+.5)/(w/2); v=(y-h/2+.5)/(h/2); t=math.atan2(v,u); D[y,x]=(abs(u)**2.6+abs(v)**2.6)**(1/2.6)/(1+.04*math.sin(t*7)+.025*math.sin(t*13+1))
    for y in range(h):
        for x in range(w):
            d=D[y,x]; bin2=lambda q:D[max(0,y-q),x]>=.8
            if d<.8:
                k=UIT if bin2(1) else Z_[3] if bin2(3) else Z_[2] if bin2(5) else UIT if any(D[min(h-1,max(0,y+b)),min(w-1,max(0,x+a))]>=.8 for a,b in ((1,0),(-1,0),(0,1))) else None
                if k is None: k=L[min(3,max(0,int(((y-8)/(h-16)*4)+(.5 if (x+y)%2 else 0)*.9)))]; k=Z_[0] if (y*5+x)%41<6 and y%7==3 else k
                c.p(x,y,k)
            elif d<.96: hob=math.sin(x*.8)+math.sin(y*1.1+x*.3); c.p(x,y,Z_[0] if (y<h/2 and d>.88) or (y>=h/2 and d<.88) or hob>1.3 else Z_[1])
    c.outline(Z_[3]); return c
def zout():
    k=Huis('zout',18,15,(zeshoek(),hx('fffcff','f8ecf0','e8d4e0','c0a4c0')),zoutwand,hx('ffffff','ece8f4','c8c0dc'),deur=8); z=k.zet
    k.aan(vlakte(84),102,20); z(nisbed('roze'),44,88,(1,4,3,5)); z(zoutoven(),243,86,(14,4,16,4)); z(pilaar(66),82,84,(5,4,5,4)); z(pilaar(66),205,84,(12,4,12,4)); z(krooncluster(),53,206,(1,10,5,12)) 
    z(krooncluster(K='paars'),235,154,(12,7,16,9)); z(samen(kist2(72,22),(bordje('roze'),10,5),(mok('blauw'),24,5),(_vaas(),52,1)),144,96,(7,5,10,5)); 
    k.dicht[4,6:12]=True; k.matk=('blauw','roze'); k.leg(spiegelvijver(),88,120); z(krooncluster2('blauw'),104,142,(6,8,6,8)); z(zoutberg(),246,206,(14,11,16,12)); z(st('potten',h='roze'),216,204,(13,12,13,12)); z(st('potten',h='paars'),102,206,(6,12,6,12))
    for x in (128,160): z(zit(W['roze'] if x<144 else W['blauw'],20),x,112,(x//16,6,x//16,6))
    k.npc=[('people/old_man_1',200,112,2),('people/girl_2',72,128,3),('people/little_boy',168,208,1)]; return k
def kist2(w,h):
    """tafel uit één blok zout"""
    c=C(w,h+11); c.r(0,0,w-1,h+10,UIT); c.r(1,1,w-2,h-1,Z_[1]); c.r(1,1,w-2,2,Z_[0]); c.r(1,1,2,h-1,Z_[0]); [c.r(x,y,x+4,y,ZR[2]) for x,y in ((14,16),(38,5),(34,18),(52,14))]; c.r(1,h+1,w-2,h+9,Z_[2]); c.r(1,h+1,w-2,h+1,Z_[0]); [c.r(x,h+2,x,h+9,Z_[3]) for x in range(15,w-4,16)]; c.r(1,h+9,w-2,h+9,Z_[3]); return c
def _vaas():
    from interieur import kristal
    o=kristal('oker'); q=C(14,16); s=o.a[2:26:1]; q.a[:]=0
    for x,y,h,r in ((7,13,13,3),(3,14,8,2),(11,14,9,2)):
        q.r(x-r,y,x+r-1,y,UIT)
        for j in range(h): a=min(r,j); q.r(x-a-1,y-h+j,x+a,y-h+j,UIT); a and q.r(x-a,y-h+j,x-1,y-h+j,W['oker'][0]); a>1 and q.r(x,y-h+j,x+a-1,y-h+j,W['oker'][1])
    return q
def krooncluster2(K):
    from interieur import kristal
    return kristal(K)
KAMERS=[wever,zout]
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
