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
        if getattr(s,'buiten',None): s.buiten(s,c.a[...,3]==0)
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
def vuur(c,m,y1,b,h):
    """vuur in drie lagen: donkere rand, oranje tongen, gele kern"""
    for q,K in ((1,W['rood'][2]),(.86,W['rood'][1]),(.66,W['teja'][1]),(.46,W['oker'][1]),(.26,W['oker'][0])):
        for x in range(math.ceil(m-b*q),math.floor(m+b*q)+1):
            u=(x-m)/(b*q+.01); t=h*q*(1-abs(u)**1.6)*(.66+.34*abs(math.cos(u*5.2+.35))); t>=1 and c.r(x,round(y1-t),x,y1,K)
def trom2(w,h,A,B):
    """staande trom, vel met rondlopende glans"""
    c=trom(w,h,A,B); cx=(w-1)/2; e=w*.27; R=W['room']; schijf(c,cx,e+1,w/2-3,e-2,R[1]); schijf(c,cx-w*.1,e+.2,w*.24,e*.42,R[0]); return c
def lijnstuk(c,x0,y0,x1,y1,d,K):
    """staaf met rand, lichte kant boven"""
    L=math.hypot(x1-x0,y1-y0)
    for y in range(c.h):
        for x in range(c.w):
            t=max(0,min(1,((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/L/L)); e=math.hypot(x-x0-t*(x1-x0),y-y0-t*(y1-y0)); v=(y-y0-t*(y1-y0))
            if e<=d+1: c.p(x,y,UIT if e>d else K[0] if v<-.4 else K[1] if v<1 else K[2])
def buis(c,P_,d,K):
    """gebogen staaf door punten, één doorlopende omlijning"""
    for y in range(c.h):
        for x in range(c.w):
            b=(99,0)
            for (x0,y0),(x1,y1) in zip(P_,P_[1:]): t=max(0,min(1,((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/max(1e-6,(x1-x0)**2+(y1-y0)**2))); b=min(b,(math.hypot(x-x0-t*(x1-x0),y-y0-t*(y1-y0)),y-y0-t*(y1-y0)))
            if b[0]<=d+1: c.p(x,y,UIT if b[0]>d else K[0] if b[1]<.3 else K[1])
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
    for x in range(x0,x1,32): c.r(x-2,24,x+3,29,UIT) if x>x0 else 0; x>x0 and (c.r(x-1,25,x+2,28,O[1]),c.r(x-1,25,x,26,O[0]))
def zonnewaaier(w=126,h=82):
    """decorstuk van de praalwagen: waaier van reuzenveren achter een gouden zon"""
    c=C(w,h); X=(w-1)/2; Y=h-22; O=W['oker']; T=W['turk']; n=11
    for y in range(h-16):
        for x in range(w):
            dx,dy=(x-X),(Y-y)*1.06; d=math.hypot(dx,dy); t=math.atan2(dy,dx)
            if dy<1: continue
            i=min(n-1,max(0,int(t/math.pi*n)))
            if i in(0,n-1): continue
            m=(i+.5)*math.pi/n; off=(t-m)*d; lang=48 if i%2 else 60; b=min(d*math.pi/n/2,8.6)
            if d>lang-8: q=1-((d-(lang-8))/8.2)**2; b=8.4*math.sqrt(q) if q>0 else -1
            if abs(off)>b: continue
            R=(PK,T,W['rood'])[(i if i<6 else 10-i)%3]; oog=math.hypot(off,d-(lang-11))
            k=UIT if abs(off)>b-1.1 or d>lang-1 else UIT if 5<oog<=6 else O[1] if 3.4<oog<=5 else R[3] if 1.8<oog<=3.4 else O[0] if oog<=1.8 else R[2] if off*(1 if t<math.pi/2 else -1)<-b*.4 else R[0] if off*(1 if t<math.pi/2 else -1)>b*.3 else R[1]
            c.p(x,y,k)
    z=C(w,h)                                                                   # zon met puntige stralen, omlijning in één keer
    for y in range(h-14):
        for x in range(w):
            d=math.hypot(x-X,y-Y); t=math.atan2(y-Y,x-X)*8/math.pi; q=abs(t-math.floor(t+.5))*2
            if d<15.5 or d<21.5-6.5*q: z.p(x,y,O[2] if 14.4<d<15.6 else O[1] if d>15 else O[0] if x+y<X+Y-7 else O[1] if x+y<X+Y+9 else O[2])
    z.outline(UIT); c.at(z,0,0)
    M=round(X)
    for s_ in (-1,1): a=M+s_*5; c.r(a-1,h-29,a+1,h-26,UIT); c.p(a-1,h-29,W['wit'][0]); c.r(a+s_*3-1,h-24,a+s_*3+1,h-23,W['teja'][2])
    c.r(M-4,h-21,M+4,h-21,UIT); c.r(M-3,h-20,M+3,h-19,W['rood'][2]); c.r(M-2,h-18,M+2,h-18,UIT)
    c.r(24,h-15,w-25,h-4,UIT); c.r(25,h-14,w-26,h-12,O[0]); c.r(25,h-12,w-26,h-12,O[1]); c.r(25,h-11,w-26,h-11,UIT); c.r(25,h-10,w-26,h-5,T[1]); c.r(25,h-10,w-26,h-10,T[0]); c.r(25,h-5,w-26,h-5,T[2])
    for x in range(30,w-32,12): c.r(x,h-9,x+5,h-6,O[1]); c.r(x,h-9,x+2,h-8,O[0])
    for x in (37,w-38): schijf(c,x,h-6,6,5.4,UIT); schijf(c,x,h-6,4.8,4.3,W['rood'][1]); schijf(c,x,h-6,3,2.6,O[0]); schijf(c,x,h-6,1,1,UIT)
    return c
def vaandel(w=32,h=44):
    """vaandel van de sambaschool aan een standaard: zon op turkoois, gouden franje"""
    O=W['oker']; T=W['turk']; c=C(w,h); m=w//2; c.r(m-2,0,m+1,h-3,UIT); c.r(m-1,1,m,h-4,O[1]); schijf(c,m-.5,h-4,9,3.6,UIT); schijf(c,m-.5,h-5,8,2.6,O[1]); schijf(c,m-2,h-6,4,1,O[0]); c.r(m-1,h-9,m,h-5,O[2])
    c.r(1,3,w-2,7,UIT); c.r(2,4,w-3,5,O[0]); c.r(2,6,w-3,6,O[2])
    for x in range(3,w-3):
        b=27-round(abs(x-m+.5)*.45)+3; k=T[0] if (x-3)%9<2 else T[2] if (x-3)%9>6 else T[1]; c.r(x,8,x,b+4,UIT); c.r(x,8,x,b,k); c.r(x,b+1,x,b+3,O[0] if x%2 else O[2])
    c.r(3,8,3,25,UIT); c.r(w-4,8,w-4,25,UIT)
    for y in range(10,27):
        for x in range(6,w-6):
            d=math.hypot(x-m+.5,y-18); t=math.atan2(y-18,x-m+.5)
            if d<6.6+1.6*math.cos(t*8): c.p(x,y,UIT if d>5.4+1.6*math.cos(t*8) else PK[1] if d<2.6 else O[0] if x+y<m+16 else O[1])
    return c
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
def kaptafel(w=46,h=60):
    """kaptafel met spiegel vol lampjes, potjes en een pruik"""
    c=C(w,h); O=W['oker']; B=W['blauw']; c.r(3,0,w-4,36,UIT); c.r(4,1,w-5,35,PK[1]); c.r(4,1,w-5,1,PK[0]); c.r(w-6,2,w-5,35,PK[2]); c.r(9,6,w-10,34,UIT); c.r(10,7,w-11,33,B[1])
    for y in range(7,34):
        for x in range(10,w-10): (x+y)%19 in(0,1,2,3,4,7) and c.p(x,y,B[0])
    for x,y in [(x,2) for x in range(6,w-7,8)]+[(x,y) for x in (5,w-9) for y in range(9,33,8)]: c.r(x,y,x+2,y+2,O[0]); c.p(x+2,y+2,O[1])
    c.r(0,34,w-1,h-1,UIT); c.r(1,35,w-2,45,RO[1]); c.r(1,35,w-2,35,RO[0]); c.r(1,44,w-2,45,RO[2]); c.r(1,47,w-2,h-4,PK[2]); c.r(1,47,w-2,48,PK[1]); 
    for x in (5,w//2+2): c.r(x,50,x+w//2-9,54,UIT); c.r(x+1,51,x+w//2-10,53,PK[1]); c.r(x+w//4-5,52,x+w//4-4,52,O[0])
    c.r(4,h-3,w-5,h-1,(0,0,0)); c.a[h-3:,4:w-4]=0
    for x,K,q in ((4,W['rood'],7),(10,W['turk'],9),(16,O,6)): c.r(x,42-q,x+4,42,UIT); c.r(x+1,43-q,x+3,41,K[1]); c.r(x+1,43-q,x+1,41,K[0])
    schijf(c,33,33,8,7.4,UIT); [schijf(c,33+a,33+b,q,q*.92,W['blad'][k]) for a,b,q,k in ((0,0,7,2),(-1,-1,6,1),(-3,-3,2.4,0),(2,-3,1.6,0),(-4,1,1.4,0),(1,1,1.3,0))]; c.r(30,36,36,42,UIT); c.r(31,36,35,41,W['teja'][0]); c.r(34,37,35,41,W['teja'][1]); return c
def kledingrek(K=('roze','turk','oker','rood'),w=57,h=46):
    """rijdend rek met vier glitterjurken: bandjes, smalle taille, wijde rok met stroken"""
    c=C(w,h); S=ST_
    for x in (0,w-4): c.r(x,2,x+3,h-1,UIT); c.r(x+1,3,x+2,h-4,S[1]); c.r(x+1,h-4,x+2,h-2,S[2])
    c.r(0,2,w-1,6,UIT); c.r(1,3,w-2,5,S[1]); c.r(1,3,w-2,3,S[0]); c.r(3,h-7,w-4,h-4,UIT); c.r(4,h-6,w-5,h-5,S[2])
    for i,k in enumerate(K):
        R=W[k]; m=10+i*12; Q=O_=W['roze' if k=='oker' else 'oker']
        c.r(round(m),6,round(m),8,UIT); c.r(round(m)-3,8,round(m)+3,9,UIT)
        for y in range(9,37):
            q=2.6-(abs(y-9)*.1 if y<15 else .6) if y<17 else 2+(y-17)**.8*.33
            if y<12: q=3
            a,b=round(m-q),round(m+q); c.r(a-1,y,b+1,y,UIT); str_=y>18 and (y-18)%6==5; c.r(a,y,b,y,R[2] if str_ else R[1]); c.p(a,y,R[0]); not str_ and a+1<b and y>18 and (y-18)%6==0 and c.r(a,y,b-1,y,R[0]); c.p(b,y,R[2])
        c.r(round(m)-1,9,round(m)+1,11,UIT); c.r(round(m-1.4),16,round(m+1.4),17,Q[1]); a,b=round(m-q),round(m+q); c.r(a,37,b,37,UIT)
    return c
def box_(w=30,h=50):
    """geluidsbox"""
    c=C(w,h); S=hx('8c88b0','6c6890','585480','403c60'); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,7,S[0]); c.r(1,1,w-2,1,ST_[1]); c.r(1,8,w-2,8,UIT); c.r(1,9,w-2,h-2,S[2]); c.r(1,9,2,h-2,S[1])
    for cy,r in ((18,6.5),(36,10.5)):
        for y in range(h):
            for x in range(w):
                d=math.hypot(x-w/2+.5,y-cy)
                if d<r: c.p(x,y,UIT if d>r-1.2 else ST_[1] if d>r-2.6 and x+y<w/2+cy else ST_[2] if d>r-2.6 else S[3] if d>r*.42 else PK[1] if x+y<w/2+cy else PK[2])
    return c
def kruk2(K='roze'):
    R=W[K]; c=C(20,18)
    for x in (3,14): c.r(x,8,x+2,17,UIT); c.r(x+1,8,x+1,16,W['oker'][1])
    c.r(8,10,11,15,UIT); c.r(9,10,10,14,W['oker'][2]); schijf(c,9.5,7,9.5,6,UIT); schijf(c,9.5,7.6,8.5,4.4,R[2]); schijf(c,9.5,6,8.5,4.4,R[1]); schijf(c,7.5,5,4.4,2,R[0]); return c
def kostuum2(*K):
    """kostuum op een ronde gouden voet"""
    q=kostuum(*K); c=C(q.w,q.h+2); m=q.w/2-.5; schijf(c,m,q.h-2,8,3.4,UIT); schijf(c,m,q.h-3,7,2.4,W['oker'][1]); schijf(c,m-2,q.h-4,3,.8,W['oker'][0]); a=q.a.copy(); a[-4:]=0; q.a=a; c.at(q,0,0); return c
def samba():
    k=Huis('samba',20,16,(vloer('F',(1,17)),hx('f8dcb0','ecc48c','d09c60','a87444')),sambawand,W['room'],deur=9); z=k.zet; k.matk=('roze','oker')
    k.aan(podium(),79,64); k.op.append(k.mu.pop()); k.dicht[7,5:15]=True; k.dicht[7,9:11]=False; k.dicht[7:14,1:3]=True; k.dicht[13,16]=True; k.dicht[4,5:15]=True
    z(zonnewaaier(),160,96); z(kostuum2('roze','turk','oker'),44,84,(1,4,3,4)); z(kostuum2('turk','roze','oker'),276,84,(16,4,18,4)); z(box_(),94,106,(5,5,6,5)); z(box_(),226,106,(13,5,14,5))
    k.leg(golfvloer(),88,154); 
    z(trom2(30,34,'rood','oker'),34,136,(1,7,2,7)); z(trom2(30,34,'turk','oker'),34,176,(1,9,2,10)); z(trom2(26,30,'oker','rood'),63,150,(3,8,4,8)); z(trom2(26,30,'roze','oker'),63,192,(3,10,4,11))
    z(kaptafel(),272,146,(15,7,18,8)); z(kruk2(),272,163,(16,9,17,9)); z(kledingrek(),270,214,(15,11,18,12)); z(vaandel(),36,222,(1,12,2,13)); k.dicht[13,15:19]=True
    k.npc=[(pokemon('hitmongroove'),160,194,0),('people/beauty',196,120,0),('people/girl_3',200,176,2),('people/little_boy',120,176,3),('people/girl_1',232,144,3)]; return k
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
def holleboom(w=78,h=112):
    """reuzenboom die door de hut groeit, met een uitgesneden holte: lantaarn, nestje en plank; zwammen op de bast"""
    c=stam(w,h); m=c.w//2; O=W['oker']; A=W['teja']
    for y in range(44,92):
        q=17 if y>60 else 17*math.sqrt(max(0,1-((y-61)/17)**2)); 
        if q<1: continue
        a,b=round(m-q),round(m+q); c.r(a-4,y,b+4,y,UIT); c.r(a-3,y,b+3,y,H_[0]); c.r(b+1,y,b+3,y,H_[2]); c.r(a-1,y,b+1,y,UIT); c.r(a,y,b,y,hx('4c3850')[0]); 
        for x in range(a,b+1):
            d=math.hypot(x-m,(y-58)); d<13 and c.p(x,y,hx('8c5c48')[0] if d<8 else hx('6c4850')[0])
    c.r(m-21,90,m+21,94,UIT); c.r(m-20,91,m+20,93,H_[0]); c.r(m-20,93,m+20,93,H_[2])
    c.r(m,44,m,51,UIT); c.r(m-4,51,m+4,63,UIT); c.r(m-3,52,m+3,53,A[2]); c.r(m-3,54,m+3,60,O[1]); c.r(m-2,55,m+1,59,O[0]); c.r(m-1,56,m,58,W['wit'][0]); c.r(m-3,61,m+3,62,A[2])
    for x,K in ((m-11,'turk'),(m-4,'roze'),(m+9,'oker')): R=W[K]; c.r(x,72,x+3,77,UIT); c.r(x+1,73,x+2,76,W['wit'][1]); c.r(x-2,76,x+5,83,UIT); c.r(x-1,77,x+4,82,R[1]); c.r(x-1,77,x,80,R[0]); c.r(x+4,79,x+4,82,R[2])
    c.r(m-15,84,m+15,90,UIT); [c.r(x,85,x+1,89,H_[1] if (x//2)%2 else H_[2]) for x in range(m-14,m+14,2)]; c.r(m-13,83,m+13,84,H_[0])
    for s_,K in ((-1,W['donker'][1]),(1,W['donker'][2])):                    # wortels over de planken
        for x0,l,q in ((30,13,5),(16,9,5)):
            for i in range(l+8): x=m+s_*(x0+i*(.95 if x0>20 else .5)); y=h-16+i*.72 if x0>20 else h-10+i*.55; e=q*(1-i/(l+9))+.8; a,b=round(y-e),min(h-1,round(y+e)); [c.r(xx,a-1,xx,min(h-1,b+1),UIT) for xx in (round(x),)]
            for i in range(l+7): x=m+s_*(x0+i*(.95 if x0>20 else .5)); y=h-16+i*.72 if x0>20 else h-10+i*.55; e=q*(1-i/(l+9))+.8; a,b=round(y-e),min(h-2,round(y+e)); a<=b and (c.r(round(x),a,round(x),b,K if x0>20 else W['donker'][1]),c.p(round(x),a,W['donker'][0]))
    for x,y,r in ((m-30,40,8),(m-31,52,6)):
        for i in range(-r,r+1): e=round(r*.62*math.sqrt(max(0,1-(i/r)**2))); c.r(x+i,y-e-1,x+i,y+3,UIT); c.r(x+i,y-e,x+i,y,A[1] if i<r*.4 else A[2]); i%4==0 and e>1 and c.r(x+i,y-e+1,x+i,y-e+1,RO[0]); c.r(x+i,y+1,x+i,y+2,RO[1])
    return c
def hangmat(K='turk',D='roze',w=84,h=50):
    """hangmat tussen twee palen, met kussen en franje"""
    R,Q=W[K],W[D]; c=C(w,h)
    for x in (0,w-7): c.r(x,2,x+6,h-1,UIT); c.r(x+1,3,x+5,h-2,H_[1]); c.r(x+1,3,x+2,h-2,H_[0]); c.r(x+5,3,x+5,h-2,H_[2]); c.r(x+1,9,x+5,12,RO[2]); c.r(x+1,10,x+5,10,RO[0])
    for x in range(7,w-7):
        u=(x-w/2+.5)/(w/2-7); t=11+15*(1-u*u); b=t+(13 if abs(u)<.8 else 13*(1-abs(u))/.2)
        if b-t<3: c.r(x,round(t),x,round(t)+1,UIT); continue
        c.r(x,round(t)-1,x,round(b)+1,UIT)
        for y in range(round(t),round(b)+1): v=(y-t)/(b-t); c.p(x,y,R[3] if v<.16 else Q[1] if (x//5)%3==0 else RO[0] if (x//5)%3==1 and x%5==2 else R[1] if v<.75 else R[2])
        x%3==0 and c.r(x,round(b)+1,x,round(b)+4,Q[2])
    for x in range(13,30):                                                    # kussen volgt de kromming van het doek
        u=(x-w/2+.5)/(w/2-7); t=round(11+15*(1-u*u)); q=abs(x-21)/8; a=t-3+round(2*q**3); b=t+6-round(2*q**3); c.r(x,a-1,x,b+1,UIT); x not in(13,29) and (c.r(x,a,x,b,W['wit'][0] if x<25 else W['wit'][1]),c.r(x,b-1,x,b,W['wit'][2]))
    return c
def ketel(w=44,h=50):
    """lemen stookplaats met een ketel borrelende soep"""
    A=W['teja']; G=W['blad']; c=C(w,h); m=(w-1)/2; c.r(2,28,w-3,h-1,UIT); c.r(3,29,w-4,h-2,A[1]); c.r(3,29,5,h-2,A[0]); c.r(w-7,29,w-4,h-2,A[2]); c.r(12,33,w-13,h-1,UIT); c.r(13,34,w-14,h-2,hx('483c58')[0])
    vuur(c,m,h-2,8.5,14); c.r(14,h-4,w-15,h-2,D_[0]); c.r(14,h-2,w-15,h-2,D_[2]); c.r(14,h-5,w-15,h-5,UIT)
    S=hx('a8a4c0','7c7898','5c5878','443f60'); cil(c,m,14,24,17,7,S,S); schijf(c,m,14,14.5,5,UIT); schijf(c,m,14,13.5,4.2,G[2]); schijf(c,m-2,14,9,2.6,G[1])
    for x,y in ((16,12),(23,15),(28,12)): c.r(x-1,y-1,x+1,y+1,G[0])
    lijnstuk(c,25,14,31,1,1,(H_[0],H_[1],H_[1])); c.r(22,15,28,16,G[1]); c.r(3,18,5,24,UIT); c.r(w-6,18,w-4,24,UIT); return c
def kruidenkast(w=48,h=60):
    """kast tot het plafond met potten, drankjes, schelpen en boeken"""
    c=C(w,h); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,h-2,D_[0]); c.r(1,1,w-2,3,H_[0]); c.r(w-3,4,w-2,h-2,D_[2]); K=['blad','roze','oker','turk','paars','teja','blauw','rood']
    for j in range(4):
        y=5+j*13; c.r(3,y,w-4,y+11,UIT); c.r(4,y+1,w-5,y+10,D_[3]); 
        for i in range(5):
            R=W[K[(i*3+j*2)%8]]; x=5+i*8; 
            if (i+j)%3==0: c.r(x+1,y+3,x+4,y+4,H_[0]); c.r(x,y+5,x+5,y+10,R[1]); c.r(x,y+5,x+1,y+9,R[0]); c.r(x+5,y+6,x+5,y+10,R[2])
            elif (i+j)%3==1: c.r(x+2,y+2,x+3,y+5,W['wit'][1]); c.r(x+1,y+6,x+4,y+10,R[1]); c.r(x,y+7,x+5,y+9,R[1]); c.p(x+1,y+7,R[0]); c.r(x+4,y+9,x+5,y+9,R[2])
            else: [c.r(x+q*2,y+3+(q%2),x+q*2+1,y+10,W[K[(i+q+j)%8]][1]) for q in range(3)]
    return c
def kruiden():
    """touw met drie bossen drogende bloemen: stelen boven, bloemen onder"""
    c=C(46,26); c.r(0,0,45,2,UIT); c.r(1,1,44,1,RO[1])
    for i,(A,B) in enumerate((('blad','roze'),('teja','oker'),('blad','paars'))):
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
def lemenpot():
    """de grote plant in een pot van gebakken klei"""
    c=bakplant(); A=W['teja']; b=c.a[-18:]; i=b.astype(int); m=(b[...,3]>0)&(i[...,2]>150)&(i[...,2]>=i[...,0]-12); l=i[...,0]*3+i[...,1]*6+i[...,2]; q=(i[...,0]<200)&m
    b[m,:3]=A[1]; b[q,:3]=W['turk'][1]; X=np.arange(c.w)[None,:].repeat(b.shape[0],0); b[m&~q&(X<c.w*.32),:3]=A[0]; b[m&~q&(X>c.w*.68),:3]=A[2]; return c
def luikgat(w=92,h=64):
    """rond gat in de vloer met touwhek; een touwladder hangt langs de rand omlaag, diep eronder rivier en kruinen in de schaduw"""
    c=C(w,h); m=(w-1)/2; Y=h/2+3; ry=h/2-5; rx=m-1; G=hx('70b858','408c50','286850','1c4c48')
    schijf(c,m,Y,rx,ry,UIT); schijf(c,m,Y+0,rx-1,ry-1,H_[1]); schijf(c,m,Y-1,rx-1.4,ry-2,H_[0]); schijf(c,m,Y,rx-5,ry-4,UIT); ix,iy=rx-6,ry-5; bin_=lambda x,y:((x-m)/ix)**2+((y-Y)/iy)**2<=1
    diep=lambda x,y:((x-m)/ix)**2+((y-Y-14)/iy)**2<=1
    for y in range(h):
        for x in range(w):
            if bin_(x,y): c.p(x,y,(D_[2] if x%8 else D_[3]) if not diep(x,y) else G[3])
    R=[(x*9+(j%2)*4+round(1.5*math.sin(x*2.3+j)),15+j*6+round(1.4*math.sin(x*1.7+j*2))) for j in range(9) for x in range(12)]
    rv=lambda y:m+13*math.sin((y-10)*.085)+3
    for X,Z in R:
        if abs(X-rv(Z))<9: continue
        for y in range(Z-5,Z+6):
            for x in range(X-6,X+7):
                e=math.hypot((x-X)/5.6,(y-Z)/4.6)
                if e<=1 and bin_(x,y) and diep(x,y): v=(x-X)*.5+(y-Z); c.p(x,y,G[3] if e>.84 and v>0 else G[1] if v<-2.4 else G[2] if v<2.6 else G[3])
    for y in range(h):
        for x in range(w):
            f=x-rv(y)
            if bin_(x,y) and diep(x,y):
                if abs(f)<4.5: c.p(x,y,BL[0] if (round(f)+y*2)%9==0 else BL[1])
                elif abs(f)<5.6: c.p(x,y,G[3])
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
def bladerkruin(w=132,h=34):
    """kruin uit losse bladertrossen, onregelmatige onderrand"""
    R=hx('a0dc74','68b850','3c8848','28604c'); c=C(w,h); L=[]
    for j in range(6):
        for i in range(-1,17): X=i*8.6+(j%2)*4.3+1.6*math.sin(i*2.7+j); Z=j*5.4-3+1.8*math.sin(i*1.9+j*2.2); u=abs(X-w/2)/(w/2); Z<(h-9)*math.sqrt(max(0,1-u**2.4)) and u<.88 and L.append((Z,X))
    for Z,X in sorted(L):
        for y in range(int(Z-6),int(Z+8)):
            for x in range(int(X-7),int(X+8)):
                a=math.atan2(y-Z,x-X); r_=5.7+.8*math.cos(a*7+X); d=math.hypot(x-X,(y-Z)*1.1)
                if d<=r_: v=(x-X)*.55+(y-Z); c.p(x,y,R[3] if d>r_-1 and v>0 else R[0] if v<-3.2 else R[1] if v<.6 else R[2])
    c.outline(UIT); return c
def boom():
    k=Huis('boom',19,16,(vloer('B',(1,0)),hx('e8c08c','d4a470','b07c4c','845434')),bamboewand,hx('f0c890','d09c60','9c6838'),deur=9); z=k.zet; k.matk=('blad','oker')
    k.buiten=lambda s,m:bladeren(type('q',(),dict(g=s.g)),m)
    k.aan(junglezicht(),34,20); k.aan(kruiden(),192,22)
    z(holleboom(),152,118,(6,4,12,6)); k.ob.append((9999,86,0,bladerkruin(),False))
    z(hangmat(),62,120,(1,6,6,6)); z(ketel(),213,106,(12,5,14,5)) ; z(kruidenkast(),263,88,(15,4,17,4))
    k.leg(matje(),194,136); z(samen(tafel_(44,18,'hout'),(mok('turk'),6,3),(bordje('teja'),20,5)),236,182,(13,10,15,11)); z(st('krukW',h='hout',r='teja'),204,174,(12,10,12,10)); z(st('krukW',h='hout',r='teja'),268,174,(16,10,16,10),False)
    k.leg(luikgat(),54,146); k.dicht[10:13,4:9]=True; k.dicht[10:12,3]=True; k.dicht[4:6,1:6]=True; k.dicht[4,12:15]=True
    z(lemenpot(),34,222,(1,12,2,13)); z(mandje('rood','blad','oker'),272,222,(16,13,17,13)); z(st('potten',h='teja'),248,222,(15,13,15,13)); z(st('potten',h='turk'),230,222,(14,13,14,13))
    k.npc=[(pokemon('nocticue'),152,152,0),('people/hex_maniac',216,128,1),('people/little_boy',168,192,2)]; return k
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
    """natuurstenen haard tot het plafond: schoorsteen, schouw met spullen, groot vuur"""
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
    for z_,K in ((-1,W['blauw']),(1,W['rood'])):                               # gekruiste ski's met omgebogen punt
        buis(c,[(m-z_*17,27),(m+z_*13,7),(m+z_*17,3)],1.5,K); c.r(m-z_*1-1,18,m-z_*1+1,19,UIT)
    return c
def blokje(c,cx,cy,r,x0=0,x1=999):
    B=W['bleek']
    for y in range(int(cy-r),int(cy+r)+2):
        for x in range(int(cx-r),int(cx+r)+2):
            d=math.hypot(x-cx,y-cy); 
            if d<=r and x0<=x<=x1: c.p(x,y,UIT if d>r-1 else H_[2] if d>r-2 and x+y>cx+cy else H_[1] if d>r-2 else B[1] if d>r*.45 else B[2])
def houtmuur(w=44,h=52):
    """opgestapeld haardhout in een rek"""
    c=C(w,h); c.r(0,0,w-1,h-1,UIT); c.r(1,1,w-2,4,H_[0]); c.r(1,4,w-2,4,H_[2]); c.r(1,5,3,h-2,H_[1]); c.r(w-4,5,w-2,h-2,H_[2]); c.r(5,6,w-6,h-2,D_[3])
    for j in range(5):
        for i in range(3-j%2): blokje(c,10.5+i*11+(j%2)*5.5,h-7.5-j*9,5.5,5,w-6)
    return c
def slee(w=54,h=34):
    """houten slee schuin van voren opzij: zitlatten, omgebogen glij-ijzers, deken en trektouw"""
    c=C(w,h); R=W['rood']
    P_=[(3,30),(38,30),(44,28.5),(48,25),(50,20),(49,15),(46,12),(43,13)]
    buis(c,[(4,24),(40,24)],1,(ST_[2],ST_[2]))
    for x in (6,34): c.r(x-1,18,x+3,29,UIT); c.r(x,18,x+2,28,H_[1])
    buis(c,P_,1.4,(ST_[0],ST_[1]))
    c.r(1,2,41,18,UIT)
    for i in range(3): y=3+i*5; c.r(2,y,40,y+3,H_[1]); c.r(2,y,40,y,H_[0]); c.r(2,y+4,40,y+4,UIT)
    c.r(1,18,41,21,UIT); c.r(2,18,40,20,H_[2])
    c.r(12,0,28,24,UIT); c.r(13,1,27,23,R[1]); c.r(13,1,14,23,R[0]); c.r(26,1,27,23,R[2]); [c.r(13,y,27,y+1,RO[0]) for y in (4,15)]; c.r(13,18,27,18,R[2]); [c.r(x,24,x,26,R[2]) for x in range(13,28,2)]
    return c
def spar(w=38,h=52):
    """jonge spar in een houten kuip"""
    G=hx('70b858','408c50','286850','1c4c48'); c=C(w,h); m=(w-1)/2; c.r(int(m)-1,34,int(m)+2,40,UIT); c.r(int(m),34,int(m)+1,40,D_[1])
    for l in (3,2,1,0):
        y0=[0,7,15,23][l]; b=[8,11.5,14.5,17.5][l]; hh=[13,14,15,15][l]
        for y in range(y0,y0+hh+4):
            for x in range(w):
                u=abs(x-m)/b
                if u<=1 and u*b<=(y-y0)/hh*b+.6 and y<=y0+hh-1.5*u+1.5*abs(math.sin(x*.9)): v=(x-m)/b; c.p(x,y,G[3] if y>y0+hh-3 else G[0] if v<-.1 and (x+y)%5<2 and y>y0+3 else G[1] if v<.25 else G[2])
    c.outline(UIT); K=D_
    for y in range(38,h-1): q=10.5-(y-38)*.16; c.r(round(m-q)-1,y,round(m+q)+1,y,UIT); [c.p(x,y,UIT if y in(42,48) and 0 else ST_[2] if y in(42,43) else H_[2] if (x-int(m))%5==0 else H_[0] if x<m-5 else H_[1] if x<m+5 else H_[2]) for x in range(round(m-q),round(m+q)+1)]
    c.r(round(m-10),37,round(m+10),37,UIT); c.r(round(m-8),h-1,round(m+8),h-1,UIT); return c
def lage_kast(w=48,h=38):
    """laag kastje met boeken achter glas, bovenop een radio en een lamp"""
    c=C(w,h); c.r(0,10,w-1,h-1,UIT); c.r(1,11,w-2,16,H_[1]); c.r(1,11,w-2,12,H_[0]); c.r(1,17,w-2,17,UIT); c.r(1,18,w-2,h-2,H_[2]); K=['rood','turk','oker','blauw','teja','blad','roze']
    for x0 in (3,w//2+1):
        c.r(x0,20,x0+19,h-4,UIT); c.r(x0+1,21,x0+18,h-5,D_[3])
        for q in range(6): R=W[K[(q*3+x0)%7]]; t=22+(q*2+x0)%3; c.r(x0+1+q*3,t,x0+2+q*3,h-5,R[1]); c.r(x0+1+q*3,t,x0+1+q*3,h-5,R[0])
    c.r(4,2,24,14,UIT); c.r(5,3,23,5,W['teja'][0]); c.r(5,6,23,13,W['teja'][1]); c.r(7,7,14,12,UIT); [c.r(8,y,13,y,RO[1]) for y in (8,10)]; c.r(17,7,21,9,W['oker'][0]); c.r(17,11,18,12,UIT); c.r(20,11,21,12,UIT)
    c.r(w-14,8,w-9,14,UIT); c.r(w-13,9,w-10,13,ST_[1])
    for y in range(0,9): q=3+y*.55; c.r(round(w-11.5-q)-1,y,round(w-11.5+q)+1,y,UIT); 0<y<8 and (c.r(round(w-11.5-q),y,round(w-11.5+q),y,W['oker'][0]),c.r(round(w-11.5+q)-1,y,round(w-11.5+q),y,W['oker'][1]))
    return c
def fondue():
    c=C(24,20); R=W['rood']; cil(c,11,8,13,9,4,R,R); schijf(c,11,8,6.8,2.6,UIT); schijf(c,11,8,6,2,W['oker'][1]); c.r(8,7,11,7,W['oker'][0]); c.r(19,1,20,7,UIT); c.r(4,0,5,7,UIT); c.r(19,0,20,1,W['turk'][1]); c.r(4,0,5,1,W['blad'][1]); return c
def lange_bank(w=70):
    c=C(w,16); c.r(0,0,w-1,10,UIT); c.r(1,1,w-2,8,H_[1]); c.r(1,1,w-2,2,H_[0]); c.r(1,5,w-2,5,H_[2]); [(c.r(x,9,x+5,15,UIT),c.r(x+1,9,x+4,14,H_[2])) for x in (3,w-9)]; return c
def berghut():
    k=Huis('berghut',20,16,(vloer('F',(1,17)),hx('d8a878','c49464','a47048','784c38')),blokwand,hx('ffffff','ece8f4','b8c0dc'),deur=9); z=k.zet; k.vak='hout'
    k.vide=[(224,64,303,103,15)]; k.dicht[6:8,14:19]=True; k.dicht[4:7,14]=True; k.dicht[6:8,15]=False
    k.aan(noorderlicht(76),20,20); k.aan(raamrond(),258,24)
    z(reuzenhaard(),154,104,(7,4,12,6))
    z(st('bed1',b='blauw',p='blauw',h='warm'),282,99,(16,5,18,5))
    z(houtmuur(),38,116,(1,5,3,6))
    k.leg(kleed(148,82,'room','rood','blauw',ruit=False),80,132); z(lange_bank(),154,158,(7,9,11,9)); z(samen(tafel_(84,26),(bordje('teja'),8,6),(mok('blauw'),23,5),(fondue(),32,3),(mok('turk'),60,5),(bordje('rood'),69,12)),154,192,(7,10,12,11)); z(lange_bank(),154,212,(7,12,11,12))
    z(skirek(),41,176,(1,9,3,10)); z(slee(),46,222,(1,12,4,13)); z(spar(),284,185,(16,10,18,11)); z(lage_kast(),276,222,(16,12,18,13))
    k.npc=[(pokemon('globsnail'),216,220,0),('people/hiker',88,112,1),('people/old_man_1',240,176,2),('people/girl_2',72,192,3)]; return k
def raamrond():
    """klein raam met luikjes boven het bed"""
    c=C(36,28); c.r(0,0,35,27,UIT); R=W['rood']
    for x in (1,27): c.r(x,1,x+7,26,R[1]); c.r(x,1,x,26,R[0]); [c.r(x+2,y,x+5,y,R[3]) for y in (6,11,16,21)]
    c.r(9,1,26,26,H_[1]); c.r(10,3,25,22,UIT); c.r(11,4,24,21,hx('34387c')[0]); c.r(11,17,24,21,W['wit'][0]); [c.p(x,y,W['wit'][0]) for x,y in ((12,6),(15,9),(13,13),(21,6),(23,10),(20,13))]; [c.r(x,17-q,x,17,W['wit'][0]) for x,q in ((11,0),(12,1),(13,2),(14,3),(15,2),(16,1),(19,1),(20,2),(21,3),(22,2),(23,1))]; c.r(17,4,18,21,H_[0]); c.r(8,23,27,27,UIT); c.r(9,24,26,25,W['wit'][0]); c.r(9,26,26,26,W['wit'][2]); return c
def skirek(w=44,h=52):
    """staand rek met twee paar ski's en een snowboard"""
    c=C(w,h)
    for x,b,k in ((5,5,'rood'),(11,5,'rood'),(28,5,'turk'),(34,5,'turk')):
        R=W[k]; c.r(x+1,0,x+b-2,h-3,UIT); c.r(x,3,x+b-1,h-3,UIT); c.r(x+1,2,x+b-2,h-4,R[1]); c.r(x+1,2,x+1,h-4,R[0]); c.r(x+1,8,x+b-2,9,RO[0]); c.r(x+1,34,x+b-2,35,RO[0])
    R=W['oker']; c.r(17,2,25,h-3,UIT); c.r(18,0,24,h-2,UIT); c.r(18,3,24,h-4,R[1]); c.r(19,1,23,h-3,R[1]); c.r(18,3,19,h-4,R[0]); c.r(24,4,24,h-5,R[2]); [c.r(19,y,23,y+1,W['rood'][1]) for y in (9,13,34)]
    for y in (18,38): c.r(0,y,w-1,y+5,UIT); c.r(1,y+1,w-2,y+4,H_[1]); c.r(1,y+1,w-2,y+1,H_[0]); c.r(1,y+4,w-2,y+4,H_[2])
    for x in (0,w-5): c.r(x,16,x+4,h-1,UIT); c.r(x+1,17,x+3,h-2,H_[1]); c.r(x+1,17,x+1,h-2,H_[0])
    return c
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
