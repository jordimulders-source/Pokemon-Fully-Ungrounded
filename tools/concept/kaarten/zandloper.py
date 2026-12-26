"""Gym 1 (Ground, Salterra): De Zandloper. python3 tools/concept/kaarten/zandloper.py   -> docs/concept/kaarten/gyms/zalen/zandloper/
Eén kaart, twee ringen naast elkaar: boven (links) en beneden (rechts) hebben dezelfde plattegrond. Trek je boven een stop los, dan zakt al het zand op die plek één ring.
Eén regel voor alles: boven gaat het zand één stand omlaag (bult -> vlak -> kuil), beneden één stand omhoog (kuil -> vlak -> bult). Alleen vlak zand is begaanbaar.
De zalen komen uit een zoeker (zandloper_zoek.py) die bewijst dat je nooit vast kunt zitten; `controle()` doet dat hier opnieuw op de echte cellen."""
import sys,os
from collections import deque
from gymzaal import *
UIT=REPO+'docs/concept/kaarten/gyms/zalen/zandloper/'
POORT=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]               # kamers 0 1 2 / 3 4 5 (rij 0 = noord)
# b/o: poorten boven/beneden: w wand, o open, (stop, vlak-in-welke-stand). boven (p,0): vlak -> kuil, (p,1): bult -> vlak; beneden (p,1): kuil -> vlak, (p,0): vlak -> bult
ZALEN=[dict(b=['o','o',(0,0),'o','o','o','o'],o=['w','w',(0,1),'o','w','w','o'],L={3},H={0:1},Z=set(),start=(1,4),doel=(0,2)),
       dict(b=[(0,0),'w','w','o','w',(1,1),'o'],o=[(0,1),'w','o','o','o',(1,0),'o'],L={3,5},H={0:2,1:2},Z={(1,0),(0,3)},start=(0,5),doel=(1,0)),
       dict(b=['o','o',(2,0),(0,1),(1,0),'w','o'],o=['w','w',(2,1),(0,1),(1,1),'o','o'],L={3},H={0:5,1:2,2:2},Z={(0,3),(1,5)},start=(1,3),doel=(0,0))]
B_,O_X=15,23; HZ=11; W,H=O_X+B_,HZ*4+3                          # breedte van een ring, verschuiving naar beneden, hoogte van een zaal
OY=lambda z:HZ*(3-z)                                            # zaal 0 onderaan, de zaal van de leader (3) bovenaan
VX=lambda v:0 if v else O_X
KX=lambda k:1+(k%3)*5; KY=lambda z,k:OY(z)+2+(k//3)*5           # linkerbovencel van kamer k
VLB=hx('f8e0b8','e8c898','d0a878','a88060','684838'); VLO=hx('d0ac98','b89080','987468','705058','402838'); ZAND_=hx('fff4c0','f8dc88','e8b860','b88048','704838')
VORM=[(hx('ffb0a0','f05048','c03038','802038','401828'),'driehoek'),(hx('a8f8f0','38c8c0','2090a0','206078','183048'),'rond'),(hx('d8b8ff','a878e8','7850b8','503080','281848'),'blok')]
_t=pircatex(32,32,7,3); VLOER=np.array([0,1,1,2,2])[_t]; ZTEX=np.ones((16,16),int)
for _y in range(16):
    for _x in range(16):
        q=(_y+[0,0,1,1,1,1,0,0,0,-1,-1,-1,-1,0,0,0][_x])%8; ZTEX[_y,_x]=0 if q==1 else 2 if q==3 and _x%16 not in(4,5,12) else 1
def wandtex():
    """aardlagen met een zoutkorst die van de bovenrand druipt (32 hoog)"""
    t=np.ones((32,32),int); z=np.zeros((32,32),int); r=random.Random(4)
    for y,k in ((9,2),(10,3),(17,2),(18,0),(24,3),(25,2),(30,3),(31,4)): t[y]=k
    for _ in range(16): x,y=r.randrange(29),r.choice((13,14,15,21,22,28)); t[y,x:x+3]=2; t[y-1,x:x+2]=0
    for x in range(32):
        d=(5,7,4,3,5,9,6,4,3,4,7,10,5,4,3,5)[x%16]; z[:d,x]=1; z[d,x]=3
        for y in range(d): t[y,x]=0 if y<2 else 1 if y<d-1 else 2
    return t,z
WT,WZ=wandtex(); _z=pircatex(32,32,8,12); ZOUTT=np.array([0,0,1,1,2])[_z]
def bult(h):
    """zandhoop van twee cellen breed: brede voet, schuine zijkanten, ronde top"""
    T=Toneel(32,48,40); T.zet(draai(16,34,lambda z:15.4*np.clip(1-(np.maximum(z,0)/h)**1.25,0,1)**.62,0,h,.8),lambda q:np.where((I(q.z*1.1+np.sin(q.x/3)*1.2)%6==0)&(q.z>2),.8,0),ZAND_,z=(0,h+1)); return T.teken()
def teken_(c,x,y,p):
    """herkenningsplaatje 7x7: kleur én vorm van de stop"""
    R,v=VORM[p]
    for j in range(-1,8):
        for i in range(-1,8): c.p(x+i,y+j,R[4])
    for j in range(7):
        for i in range(7):
            a=abs(i-3); q=dict(driehoek=a<=(j+1)/2 and j<6,rond=math.hypot(i-3,j-3)<3.2,blok=1<=i<=5 and 1<=j<=5)[v]; c.p(x+i,y+j,WIT if q else R[1 if j<4 else 2])
def lier(p,om):
    """houten lier met touw: zo trek je de stop los"""
    c=C(16,30); H_=HOUT
    c.r(1,8,3,27,H_[4]); c.r(12,8,14,27,H_[4]); c.r(2,9,2,26,H_[1]); c.r(13,9,13,26,H_[1]); c.r(1,10,14,16,H_[4]); c.r(2,11,13,15,H_[2]); c.r(2,11,13,11,H_[0])
    for x in range(4,12): c.r(x,10,x,16,[ZAND_[0],ZAND_[1],ZAND_[2],ZAND_[3]][(x+om)%4] if not om else H_[1 if x%3 else 2])
    if om: c.r(7,16,8,24,ZAND_[3]); c.r(5,23,10,28,H_[4]); c.r(6,24,9,27,H_[1])                        # stop hangt los
    else:                                                       # stop zit nog in de vloer
        c.r(7,16,8,24,ZAND_[3]); c.r(4,25,11,28,H_[4]); c.r(5,24,10,24,H_[4]); c.r(5,25,10,27,H_[1]); c.r(5,25,10,25,H_[0]); c.r(5,29,10,29,ZWART)
    if om: c.r(14,13,15,20,STEEN[4]); c.r(14,14,14,19,STEEN[1])
    else: c.r(14,5,15,13,STEEN[4]); c.r(14,6,14,12,STEEN[1])
    teken_(c,5,1,p); return c
def zandlift():
    """emmer aan een katrol: brengt al het zand van deze zaal weer omhoog"""
    c=C(16,40); H_=HOUT; c.r(1,3,14,6,H_[4]); c.r(2,4,13,5,H_[1])
    for x in (1,12): c.r(x,3,x+2,37,H_[4]); c.r(x+1,4,x+1,36,H_[1])
    c.r(7,6,8,20,ZAND_[3]); c.r(5,6,10,10,STEEN[4]); c.r(6,7,9,9,STEEN[1]); c.r(3,20,12,31,H_[4]); c.r(4,21,11,30,H_[2]); c.r(4,21,11,24,ZAND_[1]); c.r(5,20,10,21,ZAND_[0]); c.r(4,26,11,26,STEEN[2]); c.r(4,25,5,30,H_[1])
    for i in range(4): c.r(6-i//2,33+i,9+i//2,33+i,ZAND_[2] if i<3 else ZAND_[3])
    return c
def laddergat():
    c=C(16,16)
    for y in range(16):
        for x in range(16):
            d=((x-7.5)/7.8)**2+((y-8)/7)**2
            if d<1: c.p(x,y,HOUT[4] if d>.78 else AARDE[3] if y<6 else AARDE[4] if y<9 else ZWART)
    for x in (4,10): c.r(x,2,x+1,13,HOUT[4]); c.r(x,2,x,12,HOUT[0])
    for y in (4,8,12): c.r(5,y,10,y,HOUT[1])
    return c
def ladderop():
    c=C(16,40)
    for x in (3,11): c.r(x-1,0,x+2,38,HOUT[4]); c.r(x,0,x+1,37,HOUT[1]); c.r(x,0,x,37,HOUT[0])
    for y in range(2,38,6): c.r(5,y,10,y+2,HOUT[4]); c.r(5,y,10,y+1,HOUT[1])
    return c
def krist(g=1):
    T=Toneel(24,34,40); [T.zet(punt(x,y,r,h,s,0,.6),None,ZOUTB) for x,y,r,h,s in (((12,26,5,20,1),(6,28,3.5,11,-2),(18,29,3.5,9,2)) if g else ((9,28,4,12,-1),(16,29,4,8,2)))]; return krist_(T.teken())
def zuil():
    """zuil met Poké Ball: het motief van de poort buiten"""
    c=C(16,34); c.r(2,14,13,32,STEEN[4]); c.r(3,15,12,31,STEEN[1]); c.r(3,15,4,31,STEEN[0]); c.r(10,15,12,31,STEEN[2]); c.r(1,12,14,17,STEEN[4]); c.r(2,13,13,16,STEEN[0]); c.r(1,29,14,33,STEEN[4]); c.r(2,30,13,32,STEEN[1]); c.r(3,22,12,24,AARDE[1]); c.r(3,22,12,22,AARDE[0]); kogel(c,8,12,6); return c
def zandloper_():
    """groot uurglas achter het podium"""
    T=Toneel(64,80,80); cx,cy=32,66; G_=hx('f8ffff','d0f0f8','a0d0e0','6898b8','305070'); t0,t1=48,53
    for z0,z1 in ((0,6),(t0,t1)): T.zet(cil(cx,cy,24,11,z0,z1),planken,HOUT,z=(z0,z1))
    m=(6+t0)/2; r=lambda z:3+16.5*np.sqrt(np.clip(1-((abs(z-m)-11.5)/11.)**2,0,1))
    def glas(q):
        i=q.x-cx; on=np.where(q.z<m,(q.z<17-abs(i)*.45)|(abs(i)<1.6),q.z<m+13-abs(i)*.25); g_=(abs(q.z-m)>4)&(abs(i+11-abs(abs(q.z-m)-11)*.35)<1.1)&(abs(abs(q.z-m)-11)<6)
        return np.where(g_,-3,np.where(on,0,.55)),[G_,ZAND_],np.where(on&~g_,1,0)
    T.zet(draai(cx,cy,r,6,t0,.5),glas,G_,z=(6,t0)); T.zet(cil(cx,cy,4.6,2.8,m-1.6,m+1.6),None,HOUT,z=(m-3,m+3))
    for x in (cx-22,cx+22): T.zet(cil(x,cy+3,2.4,2,6,t0),None,HOUT,x=(x-4,x+4),z=(6,t0))
    c=T.teken(); c.outline(HOUT[4]); return c
def krist_(o): o.outline(ZOUTB[4]); return o
def vat():
    """ton vol zand"""
    T=Toneel(16,26,26); T.zet(cil(8,20,6.6,4,0,15),lambda q:(np.where((I(q.z)==3)|(I(q.z)==11),1.2,np.where(I(q.x)%4==0,.6,0))*(q.nz<.6)),HOUT); T.zet(cil(8,20,5,2.8,14.5,16),None,ZAND_); c=T.teken(); c.outline(HOUT[4]); return c
def kist():
    """krat: licht deksel met een lijst, voorkant met hoekposten en een schuine lat"""
    c=C(16,24); H_=HOUT; c.r(0,3,15,23,H_[4]); c.r(1,4,14,12,H_[0]); c.r(3,6,12,10,H_[1]); c.r(3,6,12,6,H_[2]); c.r(7,6,8,10,H_[2]); c.r(1,13,14,13,H_[3]); c.r(1,14,14,22,H_[2]); c.r(1,14,14,15,H_[1]); c.r(1,21,14,22,H_[1])
    for i in range(6): c.r(4+i,20-i,6+i,20-i,H_[1])
    for x in (1,12): c.r(x,14,x+2,22,H_[1]); c.r(x,14,x,22,H_[0]); c.p(x+1,15,H_[4]); c.p(x+1,21,H_[4])
    c.r(4,16,4,20,H_[3]); return c
def banier():
    c=C(12,24); c.r(0,0,11,2,HOUT[4]); c.r(1,1,10,1,HOUT[1]); c.r(1,3,10,20,AARDE[4]); c.r(2,3,9,19,ROOD[1]); c.r(2,3,2,19,ROOD[0]); c.r(9,3,9,19,ROOD[2]); c.r(2,17,9,17,GOUD[1])
    for j in range(5): c.r(5-j,6+j,6+j,6+j,GOUD[1] if j<4 else GOUD[2])
    for x in (2,4,6,8): c.r(x,20,x,22,GOUD[2])
    return c
def lamp_():
    c=C(12,20); c.r(5,0,6,3,HOUT[4]); c.r(2,3,9,5,HOUT[4]); c.r(3,4,8,4,HOUT[1]); c.r(2,6,9,15,HOUT[4]); c.r(3,6,8,14,GLOED[1]); c.r(4,7,7,13,GLOED[0]); c.r(5,9,6,13,GLOED[2]); c.r(2,15,9,17,HOUT[4]); c.r(3,16,8,16,HOUT[1]); return c
def val_(h):
    """zandstraal uit een houten goot in de wand; onderaan waaiert hij uit over de hoop"""
    c=C(16,h); c.r(1,0,14,6,HOUT[4]); c.r(2,1,13,5,HOUT[1]); c.r(2,1,13,1,HOUT[0]); c.r(2,5,13,5,HOUT[2]); c.r(3,3,12,5,ZAND_[3])
    for y in range(4,h):
        w=4 if y<h-7 else (4,5,5,6,6,4,2)[y-h+7]
        for x in range(8-w,8+w): u=(y+(0,3,1,4,4,1,3,0)[x%8]*2)%13; c.p(x,y,ZAND_[2 if x in(8-w,7+w) else 0 if u<6 else 1])
    return c
def poortcellen(z,v,i):
    a,b=POORT[i]; x,y=VX(v)+KX(a),KY(z,a); return (x+3,y+1,x+4,y+2) if i<4 else (x,y+3,x+1,y+4)
def plekken(z,q):
    """vaste plek van ladder, hendels en lift in een kamer: noordrij drie plekken, zuidrij twee"""
    uit={}
    for k in range(6):
        pl=[(2,0),(1,0),(0,0)] if k<3 else [(2,0),(1,2)]
        if (1,k)==q['doel'] or (0,k)==q['doel']: pl=[p for p in pl if p!=(1,0)]
        for d in [('L',k)]*(k in q['L']): uit[d]=pl.pop(0)
        for v in (1,0):
            p2=list(pl)
            if (v,k)==q['start'] and (1,2) in p2: p2.remove((1,2))
            for d in ([('H',p) for p,c in q['H'].items() if c==k] if v else [])+([('Z',v)] if (v,k) in q['Z'] else []): uit[d]=p2.pop(0)
    return uit
def teken():
    K=Zaal(W,H,3,'zandloper'); blok=np.zeros((H,W),bool); vl=np.zeros((H,W),int); D=dict(stoppen=[],liften=[],ladders=[],borden=[]); n=0; nr={}
    for v in (0,1):
        for z in range(4):
            if z==3 and v: continue
            x0,y0=VX(v),OY(z); vl[y0+2:y0+10,x0+1:x0+14]=2-v
    for z,q in enumerate(ZALEN):                                # wanden tussen de kamers
        for v in (1,0):
            x0,y0=VX(v),OY(z); p=(q['o'],q['b'])[v]
            for c in range(2): blok[y0+2:y0+10,x0+4+c*5:x0+6+c*5]=True
            blok[y0+5:y0+7,x0+1:x0+14]=True
            for i,t in enumerate(p):
                if t!='w': a,b,c,d=poortcellen(z,v,i); blok[b:d+1,a:c+1]=False
        for s in q['H']: nr[z,s]=n; n+=1
    for (v,z,k) in [(ZALEN[z]['doel'][0],z,ZALEN[z]['doel'][1]) for z in range(3)]:                   # doorgang naar de volgende zaal
        x=VX(v)+KX(k)+1; vl[OY(z)-1:OY(z)+2,x]=2-v; D.setdefault('door',[]).append((x,OY(z)))
    ix,iy=VX(1)+KX(4)+1,OY(0)+10; vl[iy:iy+2,ix]=1; D['mat']=(ix,iy+1)
    vrij=(vl>0)&~blok
    for k in range(3):
        g=K.g[k]; m=np.kron(vl>0,np.ones((P,P),bool)); up=np.kron(vl==1,np.ones((P,P),bool)); K.tex(k,m&up,VLOER,VLB); K.tex(k,m&~up,VLOER,VLO); K.dicht[k]=~vrij
        rand=np.zeros((H,W),bool)                                # buitenwand: bovenkant rondom, voorkant aan de noordkant
        for v in (0,1):
            for z in range(4):
                if z==3 and v: continue
                x0,y0=VX(v),OY(z); rand[y0:y0+11,x0:x0+15]=True
        rand[iy+1,ix-1:ix+2]=True; rand&=vl==0; mu=np.kron(rand|blok,np.ones((P,P),bool)); fr=np.zeros_like(mu)
        nz=mu&~np.vstack([mu[1:],np.zeros((1,mu.shape[1]),bool)])                                       # onderrand van een muur: daar begint de voorkant
        for yy,xx in zip(*np.nonzero(nz)):
            cy,cx=yy//P,xx//P; h=32 if rand[cy,cx] and cy%HZ==1 else 16
            if vl[min(H-1,cy+1),cx]==0: continue
            fr[yy-h+1:yy+1,xx]=True
        top=mu&~fr; K.tex(k,top,ZOUTT,hx('f8f0f0','e8dce0','c8b8c8','9888a0','504860'))
        for v in (0,1):
            zone=(K.xx<O_X*P-32) if v else (K.xx>=O_X*P-32); R=AARDE if v else hx('d09878','b07860','885458','603c50','302038')
            f=fr&zone; ys=np.zeros(fr.shape,int); lv=np.zeros(fr.shape[1],int)
            for y in range(fr.shape[0]): lv=np.where(fr[y],lv+1,0); ys[y]=lv
            t=WT[np.minimum(ys-1,31),K.xx%32]; zz=WZ[np.minimum(ys-1,31),K.xx%32]; pal=np.array([R,ZOUTB],dtype=np.uint8); g.a[f,:3]=pal[(zz[f]==1).astype(int),t[f]]; g.a[f,3]=255; vo=f&(np.roll(~fr,-1,0)); g.a[vo,:3]=R[4]
        for dy in range(1,6):                                     # schaduw op de vloer onder de wanden
            q_=np.roll(fr,dy,0)&~mu&m; a=g.a
            for V in (VLB,VLO):
                for i_ in (0,1,2):
                    w_=q_&(a[...,:3]==np.array(V[i_],np.uint8)).all(-1); a[w_,:3]=V[min(3,i_+1)]
        e=top&~(np.roll(top,1,0)&np.roll(top,-1,0)&np.roll(top,1,1)&np.roll(top,-1,1)); g.a[e,:3]=hx('504860')[0]
    def bak(k,v,st,x,y,p):
        """zandbak van 2x2 cellen; st: hoogte van het zand, -2 kuil .. 0 vlak .. 2 bult"""
        c=K.g[k]; X,Y=x*P,y*P; R=STEEN; c.r(X,Y,X+31,Y+31,R[4]); c.r(X+1,Y+1,X+30,Y+30,R[1]); c.r(X+1,Y+1,X+30,Y+2,R[0]); c.r(X+1,Y+29,X+30,Y+30,R[2]); c.r(X+3,Y+3,X+28,Y+28,R[4]); c.r(X+4,Y+4,X+27,Y+27,R[4])
        m=np.zeros((H*P,W*P),bool); m[Y+4:Y+28,X+4:X+28]=True
        if st>=0: K.tex(k,m,ZTEX,ZAND_); c.r(X+4,Y+4,X+27,Y+5,ZAND_[3]); 
        else:
            d=14 if st==-2 else 7; g=AARDE if v else VLO; c.r(X+4,Y+4,X+27,Y+4+d,g[3]); c.r(X+4,Y+4,X+27,Y+5,g[4])
            for i in range(0,24,6): c.r(X+4+i,Y+9,X+7+i,Y+9,g[2]); d>8 and c.r(X+6+i,Y+13,X+8+i,Y+13,g[2])
            m[:Y+5+d]=False
            if st==-2: K.g[k].a[m]=(*ZWART,255); [c.p(X+6+(i*7)%20,Y+20+(i*5)%7,g[4]) for i in range(7)]
            else: K.tex(k,m,ZTEX,ZAND_[1:]+ZAND_[-1:])
        if st>0: K.g[k].at(bult(12 if st==1 else 24),X,Y-16)
        teken_(c,X+12,Y+25,p)
    for z,q in enumerate(ZALEN):
        pl=plekken(z,q)
        for i in range(7):
            for v in (1,0):
                t=(q['o'],q['b'])[v][i]
                if isinstance(t,tuple):
                    p,s=t; a,b,_,_=poortcellen(z,v,i); van=(2 if s else 0) if v else (-2 if s else 0); N=nr[z,p]; K.eigenaar[b-1:b+2,a:a+2]=N
                    for k in range(3): st=van+(-k if v else k); bak(k,v,st,a,b,p); K.dicht[k][b:b+2,a:a+2]=st!=0
        def cel(k,v,c): return VX(v)+KX(k)+c[0],KY(z,k)+c[1]
        for (s,a),c in pl.items():
            if s=='L':
                o=[cel(a,v,c) for v in (1,0)]; D['ladders'].append(o)
                for k in range(3): K.g[k].at(laddergat(),o[0][0]*P,o[0][1]*P); K.ding(k,ladderop(),*o[1])
                for x,y in o: K.gedrag[y,x]=MBN['MB_LADDER']
            if s=='H':
                x,y=cel(q['H'][a],1,c); N=nr[z,a]; pc=[(w,j) for w in (1,0) for j in range(7) if isinstance((q['o'],q['b'])[w][j],tuple) and (q['o'],q['b'])[w][j][0]==a]
                D['stoppen'].append(dict(n=N,zaal=z,hendel=(x,y),beneden=[poortcellen(z,0,j)[:2] for w,j in pc if not w][0],boven=[poortcellen(z,1,j)[:2] for w,j in pc if w][0])); K.eigenaar[y-1:y+1,x]=N
                for k in range(3): K.ding(k,lier(a,k==2 or k==1),x,y); K.dicht[k][y,x]=True
            if s=='Z':
                kk=[k for v,k in q['Z'] if v==a][0]; x,y=cel(kk,a,c); D['liften'].append(dict(zaal=z,plek=(x,y)))
                for k in range(3): K.ding(k,zandlift(),x,y); K.dicht[k][y,x]=True
        v,k_=q['start']; D.setdefault('start',[]).append((VX(v)+KX(k_)+1,KY(z,k_)+2))
    # ---- zaal van de leader
    x0,y0=VX(0),OY(3); cx=x0+7
    for k in range(3):
        c=K.g[k]; X,Y=(cx-2)*P,(y0+5)*P; c.r(X-4,Y,X+83,Y+39,STEEN[4]); c.r(X-3,Y+1,X+82,Y+32,STEEN[1]); c.r(X-3,Y+1,X+82,Y+2,STEEN[0]); c.r(X-3,Y+33,X+82,Y+38,STEEN[2]); c.r(X-3,Y+33,X+82,Y+33,STEEN[0])
        c.r(X+2,Y+5,X+77,Y+29,ROOD[4]); c.r(X+3,Y+6,X+76,Y+28,AARDE[1]); weave(c,X+4,Y+7,72,ROOD); weave(c,X+4,Y+24,72,ROOD); gymschild(c,X+40,Y+17,AARDE,t_berg,9)
        for x in (cx-5,cx+5): K.ding(k,val_(58),x,y0+3,0,-2); K.g[k].at(bult(14),x*P-8,(y0+2)*P-8)
        K.ding(k,zandloper_(),cx,y0+4,0,0)
        for x in (cx-3,cx+3): K.ding(k,zuil(),x,y0+5); K.dicht[k][y0+5,x]=True
        K.ding(k,zandlift(),cx+5,y0+7); K.dicht[k][y0+7,cx+5]=True
        for x in range(cx-2,cx+3): K.dicht[k][y0+2:y0+5,x]=True
        for x in (cx-6,cx-5,cx+5,cx+6): K.dicht[k][y0+2:y0+4,x]=True
        for x,g in ((x0+1,1),(x0+13,0)): K.ding(k,krist(g),x,y0+9,4 if g else -4); K.dicht[k][y0+9,x]=True
        # ingang: mat, zuilen en de lift naar boven
        X,Y=ix*P,iy*P; c.r(X-0,Y+16,X+15,Y+31,ROOD[4]); c.r(X+1,Y+17,X+14,Y+30,ROOD[1]); weave(c,X,Y+20,16,ROOD)
        for x in (ix-1,ix+1): K.ding(k,zuil(),x,iy-1); K.dicht[k][iy-1,x]=True
        for x,y,g in ((VX(1)+4,OY(1)+8,1),(VX(1)+9,OY(1)+6,0),(VX(0)+5,OY(1)+6,0),(VX(1)+4,OY(0)+6,0),(VX(1)+10,OY(0)+6,1),(VX(0)+4,OY(0)+6,1),(VX(0)+10,OY(0)+6,0),(VX(1)+5,OY(2)+6,1),(VX(0)+9,OY(2)+6,1),(VX(0)+4,OY(2)+6,0)): K.ding(k,krist(g),x,y,0,-10)
    lx,ly=VX(1)+KX(3),OY(0)+7
    for k in range(3): K.ding(k,zandlift(),lx,ly); K.dicht[k][ly,lx]=True
    D.update(lift_in=(lx,ly),lift_uit=(cx+5,y0+7),leader=(cx,y0+6)); K.gedrag[iy+1,ix]=MBN['MB_SOUTH_ARROW_WARP']; K.gedrag[[c[1] for c in ()],[c[0] for c in ()]]=0
    return K,D
MENSEN=[('gym_guy',VX(1)+9,OY(0)+8,"Welcome, traveler! This Gym is one big hourglass.|Pull a plug, and the sand up here falls to the very same spot one ring down.|A pit gets filled. A path gets buried. And what was sand up here is now a hole."),
        ('hiker',VX(1)+13,OY(1)+4,"Sand is honest. It is either up here or down there. It has never once been in between.")]
def aankleden(K,D,ok):
    """vult wat de speler toch niet kan bereiken, en hangt de noordwanden vol"""
    r=random.Random(3); vrij=~K.dicht.all(0); g=K.gedrag>0; soort=[vat,kist,lambda:krist(0),vat,kist]
    for y in range(K.H):
        for x in range(K.W):
            if vrij[y,x] and (x,y) not in ok and (x,y) not in {(m[1],m[2]) for m in MENSEN} and not g[y,x] and K.eigenaar[y,x]<0:
                n=r.random(); K.dicht[:,y,x]=True
                if n<.62: o=soort[r.randrange(5)](); [K.ding(k,o,x,y,0,-1) for k in range(3)]
    bezet={(int(v*P+8)//P,y) for q in K.ob[0] for v,y in [((q[1]+q[3].w/2)/P,q[0]//P-1)]}
    for v in (1,0):
        for z in range(3):
            for kk in range(3):
                x,y=VX(v)+KX(kk)+(0 if v and kk==2 and z else 1 if (v,z,kk)!=(1,0,1) else 0),OY(z)
                if (VX(v)+KX(kk)+1,y) in D['door']: continue
                n=(kk+z+v)%3
                for k in range(3):
                    if n==0: K.g[k].at(banier(),x*P+2,y*P+7)
                    elif n==1: K.g[k].at(lamp_(),x*P+2,y*P+9)
                    else: K.g[k].at(fossiel(),x*P-1,y*P+12)
def fossiel():
    """ammoniet in de wand: een opgerolde schelp met ribben"""
    c=C(18,18); tau=2*math.pi
    for y in range(18):
        for x in range(18):
            i,j=x-8.5,y-8.5; d=math.hypot(i,j); a=(math.atan2(j,i)+math.pi)/tau; R=8.4-a*1.4
            if d>R: continue
            lijn=min(abs(d-(7.0-a*1.4-n*3.3)) for n in range(-1,3))<.62 and d>1.4; rib=int(a*tau*5.2+.3*d)%4==0 and d>3.6
            c.p(x,y,AARDE[4] if d>R-1.2 else ZOUTB[3] if lijn else ZOUTB[2] if rib or i+j>6 else ZOUTB[0] if i+j<-3 else ZOUTB[1])
    return c
def controle(K,D):
    """loopt alle standen na op de echte cellen: van elke bereikbare stand is het einde haalbaar"""
    S=D['stoppen']; lad={}; [lad.update({tuple(a):tuple(b),tuple(b):tuple(a)}) for a,b in D['ladders']]; hd={}; lift={tuple(l['plek']):l['zaal'] for l in D['liften']}
    base=K.dicht[0]; eig=K.eigenaar; n=len(S); zaal={s['n']:s['zaal'] for s in S}
    for s in S: hd[tuple(s['hendel'])]=s['n']
    base=base.copy(); mens={(m[1],m[2]) for m in MENSEN}
    def dicht(x,y,m): e=eig[y,x]; return (x,y) in mens or K.dicht[2 if e>=0 and m>>e&1 else 0][y,x]
    start=((D['mat'][0],D['mat'][1]),0); dist={start:0}; vor={}; q=deque([start]); rug={}; eind=[]
    while q:
        s=q.popleft(); (x,y),m=s; N=[]
        if (x,y)==tuple(D['leader']): eind.append(s)
        for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
            a,b=x+dx,y+dy
            if not(0<=a<K.W and 0<=b<K.H): continue
            if (a,b) in hd and not m>>hd[a,b]&1: N.append(((x,y),m|1<<hd[a,b]))
            if (a,b) in lift: z=lift[a,b]; N.append((tuple(D['start'][z]),m&~sum(1<<i for i in zaal if zaal[i]==z)))
            if not dicht(a,b,m): N.append((lad.get((a,b),(a,b)),m))
        for t in N:
            rug.setdefault(t,[]).append(s)
            if t not in dist: dist[t]=dist[s]+1; vor[t]=s; q.append(t)
    ok=set(eind); l=list(eind)
    for s in l:
        for t in rug.get(s,[]):
            if t not in ok: ok.add(t); l.append(t)
    assert eind,'niet oplosbaar'; e=min(eind,key=dist.get); pad=[e]
    while pad[-1] in vor: pad.append(vor[pad[-1]])
    pad=pad[::-1]; vast=len(dist)-len(ok); trek=[[i for i in range(n) if (b[1]&~a[1])>>i&1][0] for a,b in zip(pad,pad[1:]) if b[1]&~a[1]]
    print('standen',len(dist),'vast',vast,'stappen',dist[e],'stoppen in volgorde',trek); 
    if vast: import collections; print(collections.Counter((m,[z for z in range(4) if OY(z)<=y<OY(z)+HZ],x>=O_X-4).__repr__() for (x,y),m in dist if ((x,y),m) not in ok).most_common(12))
    assert vast==0; return pad,{s[0] for s in dist}
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); pad,ok=controle(K,D); aankleden(K,D,ok); K.bouw(U); D['mensen']=MENSEN; K.klaar(U,**D,pad=[(a,m) for a,m in pad]).save(sys.argv[1] if len(sys.argv)>1 else UIT+'standen.png')
