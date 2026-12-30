"""Pokémon Center van de toekomst (ronde 3, 27 dec; Jordi: "liever dat de poke center opeens super geavanceerd wordt").
Eén ontworpen ruimte met schuine hoeken en hoge wanden; alles getekend in dezelfde regels: leiblauwe lijn, licht van links, groot bovenvlak.
python3 -B hightech.py <uitmap> [snel]"""
import sys,os,math
import numpy as np
from PIL import Image
from eigen import C
from gyms import hx
from interieur import W as RK,UIT,P
import echt
from spel import MBN
WT=hx('ffffff','e8ecf8','c8d0e8','98a0c8'); NV=hx('6878b8','485898','344078','283060'); CY=hx('e8fcff','90ecf8','38c0e0','2084b8'); RD=RK['rood']; FL=hx('f4f8ff','e0e8f8','c8d4ec','a8b4d8'); OK=RK['oker']; GR=RK['blad']; PC=RK['paars']; TK=RK['turk']
CX=168; X0,X1=16,319; WY=16; HO=48; SCH=32                      # midden, binnenkant links/rechts, bovenkant wand, wandhoogte, schuine hoek
def el(x,rx): return math.sqrt(max(0,1-(x/rx)**2))
def tint(R,u): return R[0] if u<-.55 else R[1] if u<.25 else R[2] if u<.72 else R[3]
def cil(c,cx,y0,y1,rx,ry,R,T=None,rand=None):
    """cilinder: bovenvlak midden y0, onderrand midden y1"""
    for x in range(math.ceil(cx-rx),math.floor(cx+rx)+1):
        e=ry*el(x-cx,rx+.2); a,b=round(y0-e),round(y1+e); u=(x-cx)/rx; c.r(x,a-1,x,b+1,UIT); c.r(x,round(y0+e),x,b,tint(R,u))
        if T is not None: c.r(x,a,x,round(y0+e)-1,T[1] if u>-.2 else T[0]); c.r(x,round(y0+e),x,round(y0+e),T[0]); rand and c.r(x,round(y0+e)+2,x,round(y0+e)+3,rand[1 if u<.5 else 2])
    c.r(math.ceil(cx-rx)-1,round(y0),math.ceil(cx-rx)-1,round(y1),UIT); c.r(math.floor(cx+rx)+1,round(y0),math.floor(cx+rx)+1,round(y1),UIT)
def schijf(c,cx,cy,rx,ry,K):
    for x in range(math.ceil(cx-rx),math.floor(cx+rx)+1): e=ry*el(x-cx,rx+.2); c.r(x,round(cy-e),x,round(cy+e),K)
def ring(c,cx,cy,rx,ry,d,K):
    for y in range(int(cy-ry)-1,int(cy+ry)+2):
        for x in range(int(cx-rx)-1,int(cx+rx)+2):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1 and ((x-cx)/(rx-d))**2+((y-cy)/(ry-d))**2>1: c.p(x,y,K)
def scherm(c,x,y,w,h,K=None):
    """beeldscherm met witte rand en donker glas"""
    c.r(x,y,x+w-1,y+h-1,UIT); c.r(x+1,y+1,x+w-2,y+h-2,WT[2]); c.r(x+1,y+1,x+w-2,y+1,WT[0]); c.r(x+1,y+1,x+1,y+h-2,WT[0]); c.r(x+2,y+2,x+w-3,y+h-3,UIT); c.r(x+3,y+3,x+w-4,y+h-4,K or NV[3])
def balletje(c,x,y,r=3):
    for j in range(-r-1,r+2):
        for i in range(-r-1,r+2):
            d=math.hypot(i,j)
            if d<=r+1.1: c.p(x+i,y+j,UIT if d>r+.2 or (j==0 and abs(i)>0) else WT[0] if j>=0 else RD[0] if i<0 and j<-1 else RD[1])
def capsule(soort,h=66,w=36,K=CY):
    """genezingstank: glazen buis met vloeistof, Pokémon (echt icoon) en luchtbellen"""
    c=C(w,h); m=(w-1)/2; r=m-1; b=h-13
    cil(c,m,b+3,h-6,r,4,WT,WT,CY)
    for x in range(3,w-3):
        u=(x-m)/(r-2); e=3*el(x-m,r-1.5); c.r(x,10,x,round(b+2+e),NV[1] if abs(u)<.7 else NV[2]); 
        for y in range(16,round(b+2+e)): c.p(x,y,(CY[2] if abs(u)<.55 else CY[3]) if y>17 else CY[1])
    c.r(2,9,2,b+2,UIT); c.r(w-3,9,w-3,b+2,UIT)
    q=Image.open(echt.REPO+f'graphics/pokemon/{soort}/icon.png'); 
    a=np.array(q)[:32]; pal=np.array(q.getpalette()).reshape(-1,3); ys,xs=np.nonzero(a); ox=round(m-(xs.min()+xs.max())/2); oy=round(27-(ys.min()+ys.max())/2)
    for y,x in zip(ys,xs):
        if 3<x+ox<w-4: c.p(x+ox,y+oy,tuple(int(v)&0xF8 for v in pal[a[y,x]]))
    for x,y in ((7,b-4),(8,24),(w-9,30),(w-8,b-9),(w-10,20),(6,33)): c.r(x,y,x+1,y+1,CY[0])
    c.r(5,13,6,b-8,CY[1]); c.r(5,13,5,b-12,CY[0]); c.r(w-6,22,w-6,b-6,CY[1])
    cil(c,m,5,9,r,3,WT,WT,None); schijf(c,m,5,r-5,1.4,CY[1]); return c
def kern(h=74,w=76):
    """genezingskern: ronde sokkel met zes ballen, lichtzuil met een Poké Ball van licht, kop met schijnwerpers aan het plafond"""
    c=C(w,h); m=(w-1)/2; b=h-22
    cil(c,m,b+4,h-10,m-1,8,WT,WT,CY); schijf(c,m,b+3,m-7,5.6,UIT); schijf(c,m,b+3,m-8,4.8,NV[2]); schijf(c,m,b+3,22,3.6,CY[2]); schijf(c,m,b+3,18,2.6,CY[0])
    for y in range(12,b+4):
        q=13+(y-12)/(b-8)*9
        for x in range(math.ceil(m-q),math.floor(m+q)+1): u=abs(x-m)/q; c.p(x,y,CY[2] if u>.84 else CY[1] if u>.5 or (y%6==0 and u>.2) else CY[0])
    cy=b//2+9
    for j in range(-12,13):
        for i in range(-12,13):
            d=math.hypot(i,j)
            if d<12.4: c.p(round(m)+i,cy+j,NV[1] if d>11.2 else NV[1] if abs(j)<1.5 and d>4 or 3.2<d<=4.6 else WT[0] if d<=3.2 or j>0 else RD[0] if (i+j)<-9 else RD[1])
    for t in (-1,1):                                               # arm links en rechts
        x=round(m+t*30); c.r(x-4,16,x+4,b+2,UIT); c.r(x-3,16,x+3,b+1,WT[1]); c.r(x-3,16,x-2,b+1,WT[0]); c.r(x+2,16,x+3,b+1,WT[2]); [c.r(x-1,y,x+1,y+2,CY[1]) or c.r(x-1,y+2,x+1,y+2,CY[2]) for y in range(20,b-3,6)]
    c.r(1,2,w-2,17,UIT); c.r(0,4,w-1,15,UIT); c.r(2,3,w-3,16,WT[1]); c.r(1,5,w-2,14,WT[1]); c.r(2,3,w-3,4,WT[0]); c.r(1,13,w-2,14,WT[2]); c.r(2,15,w-3,16,WT[3]); c.r(8,7,w-9,11,UIT); c.r(9,8,w-10,10,RD[1]); c.r(9,8,w-10,8,RD[0]); c.r(round(m)-14,16,round(m)+14,18,UIT); c.r(round(m)-13,16,round(m)+13,17,CY[1])
    balletje(c,round(m),9,5)
    for i in range(6): t=math.pi*(.12+i*.152); balletje(c,round(m-math.cos(t)*31),round(b+4+math.sin(t)*6),2)
    return c
def balie(w=144,h=50):
    """gebogen balie in U-vorm: wit blad, twee ingebouwde schermen, scanplaat; rode band met Poké Ball, lichtrand onderaan"""
    c=C(w,h); m=(w-1)/2; f=lambda x:(h-19)-13*(abs(x-m)/(m))**3; bi=16
    for x in range(1,w-1):
        o=round(f(x)); i=round(f(x)-15) if bi<x<w-1-bi else 3; u=(x-m)/m
        c.r(x,i-1,x,o+17,UIT); c.r(x,i,x,o-1,WT[1]); c.r(x,i,x,i,WT[0]); c.r(x,o-2,x,o-1,WT[0]); c.r(x,o+1,x,o+15,RD[1] if u<.45 else RD[2]); c.r(x,o+1,x,o+2,RD[0] if u<.45 else RD[1]); c.r(x,o+11,x,o+11,RD[3]); c.r(x,o+12,x,o+13,CY[1]); c.r(x,o+14,x,o+15,NV[3])
        if x%16==8 and abs(x-m)>14: c.r(x,o+3,x,o+10,RD[3])
    for x in (0,w-1): o=round(f(x)); c.r(x,3,x,o+16,UIT)
    c.r(2,3,3,14,WT[0])
    for x in (bi,w-1-bi): c.r(x,2,x,round(f(x)-15),UIT)
    M=round(m); y=h-10
    for j in range(-9,10):
        for i in range(-9,10):
            d=math.hypot(i,j)
            if d<9.4: c.p(M+i,y+j-1,UIT if d>8.1 or abs(j)<1.2 and d>3 or 2.6<d<=3.9 else WT[0] if d<3 or j>0 else RD[0])
    for x,k in ((22,0),(w-46,1)):                                  # twee schermen in het blad
        o=round(f(x+12))-13; c.r(x,o,x+23,o+10,UIT); c.r(x+1,o+1,x+22,o+9,NV[3]); c.r(x+1,o+1,x+22,o+1,NV[1])
        if k: [c.r(x+3+q*4,o+8-n,x+5+q*4,o+8,(GR,CY,OK)[q%3][1]) for q,n in enumerate((3,5,2,6,4))]
        else: [c.p(x+2+q,o+5-(0,0,0,1,2,3,2,0,-2,-3,-1,0,0,0,0,1,2,0,-1,0)[q],GR[0]) for q in range(20)]
    o=round(f(M))-12; c.r(M-13,o,M+12,o+8,UIT); c.r(M-12,o+1,M+11,o+7,CY[2]); c.r(M-11,o+2,M+10,o+6,CY[1]); [balletje(c,M+q,o+4,2) for q in (-7,0,7)]
    for x in (6,w-10): c.r(x-1,14,x+5,26,UIT); c.r(x,15,x+4,25,CY[2]); c.r(x,15,x+4,16,CY[0]); c.r(x+1,18,x+3,18,CY[0]); c.r(x+1,21,x+3,21,CY[0])
    return c
def terminal(w=52,h=62):
    """pc: groot gebogen scherm met de opslagboxen, twee zijschermen, toetsenbord en Poké Ball-sleuf"""
    c=C(w,h); m=w//2
    c.r(7,0,w-8,37,UIT); c.r(8,1,w-9,36,WT[1]); c.r(8,1,w-9,2,WT[0]); c.r(8,34,w-9,36,WT[2]); c.r(10,4,w-11,32,UIT); c.r(11,5,w-12,31,NV[3]); c.r(11,5,w-12,8,CY[3]); c.r(13,6,22,7,CY[0]); c.r(w-16,6,w-14,7,RD[1])
    for y in (13,25): c.r(5,y,w-6,y+3,UIT); c.r(5,y+1,w-6,y+2,WT[2])
    c.r(8,1,w-9,3,WT[0]); c.r(8,4,9,33,WT[1]); c.r(w-10,4,w-9,33,WT[2]); c.r(10,4,w-11,32,UIT); c.r(11,5,w-12,31,NV[3]); c.r(11,5,w-12,8,CY[3]); c.r(13,6,22,7,CY[0]); c.r(w-16,6,w-14,7,RD[1])
    for x,s in ((0,1),(w-9,-1)): c.r(x,9,x+8,31,UIT); c.r(x+1,10,x+7,30,WT[2]); c.r(x+2,11,x+6,28,CY[3]); [c.r(x+2,y,x+3+(y*5)%4,y,CY[0]) for y in range(13,28,3)]
    K=[OK,TK,RD,GR,PC,CY]
    for j in range(3):
        for i in range(5):
            x,y=13+i*5,11+j*7; c.r(x,y,x+3,y+4,NV[1]); q=(i*2+j*3)%7; q<6 and (c.r(x+1,y+1,x+2,y+3,K[q][1]),c.p(x+1,y+1,K[q][0]))
    c.r(22,10,27,16,CY[0]); c.r(23,11,26,15,NV[1]); c.r(24,12,25,14,OK[1])
    c.r(3,38,w-4,h-1,UIT); c.r(1,42,w-2,h-6,UIT); c.r(4,39,w-5,46,WT[1]); c.r(2,43,w-3,48,WT[1]); c.r(4,39,w-5,39,WT[0]); c.r(2,48,w-3,48,WT[0]); c.r(2,50,w-3,h-7,WT[2]); c.r(4,h-6,w-5,h-2,WT[3]); c.r(2,56,w-3,56,CY[1])
    c.r(9,40,w-19,47,UIT); [c.r(x,y,x+1,y+1,WT[0] if (x+y)%5 else CY[1]) for y in (41,43,45) for x in range(10,w-20,3)]; balletje(c,w-11,43,3)
    c.r(m-5,51,m+4,55,UIT); c.r(m-4,52,m+3,54,RD[1]); return c
def automaat(K,D):
    """drankautomaat met verlicht raam"""
    c=C(26,46); R=K; c.r(0,2,25,44,UIT); c.r(1,0,24,45,UIT); c.r(1,2,24,10,WT[1]); c.r(1,1,24,2,WT[0]); c.r(1,11,24,43,R[1]); c.r(1,11,2,43,R[0]); c.r(23,11,24,43,R[2]); c.r(1,41,24,43,R[2]); c.r(3,4,22,8,UIT); c.r(4,5,21,7,CY[1]); c.r(6,6,11,6,CY[0]); c.r(3,12,17,33,UIT); c.r(4,13,16,32,NV[3])
    for j in range(3):
        for i in range(4): q=D[(i+j)%len(D)]; x,y=5+i*3,14+j*6; c.r(x,y,x+1,y+3,q[1]); c.p(x,y,q[0])
        c.r(4,18+j*6,16,18+j*6,CY[2])
    c.r(19,13,22,20,UIT); c.r(20,14,21,17,CY[0]); c.r(20,19,21,19,GR[1]); c.r(19,23,22,27,UIT); c.r(20,24,21,26,OK[1]); c.r(5,36,16,40,UIT); c.r(6,37,15,38,NV[2]); return c
def holotafel(wat,w=54,h=58):
    """ronde tafel met een hologram erboven"""
    c=C(w,h); m=(w-1)/2; b=h-20
    cil(c,m,h-7,h-6,m-9,4.5,NV,NV); cil(c,m,b,b+6,m-1,11,WT,WT,CY); schijf(c,m,b,m-5,8.4,UIT); schijf(c,m,b,m-6,7.6,NV[2]); ring(c,m,b,m-9,5.6,1.4,CY[2]); schijf(c,m,b,7,2.4,CY[1])
    for y in range(12,b):                                          # lichtkegel
        q=(8 if wat=='bol' else 17)+(b-y)*.42
        for x in range(math.ceil(m-q),math.floor(m+q)+1):
            if (x+y)%2==0 and y>b-9: c.p(x,y,CY[1])
    if wat=='bol':                                                 # hologram: wereldbol met breedtelijnen
        for y in range(-14,15):
            for x in range(-14,15):
                d=math.hypot(x,y)
                if d<14.4: land=(math.sin(x*.42+1)+math.cos(y*.5+x*.2))>.55; c.p(round(m)+x,17+y,CY[3] if d>13.2 else (GR[0] if x+y<-6 else GR[1]) if land else CY[1] if (y%6==0) else CY[2])
        ring(c,m,18,22,5,1.2,CY[0])
    else:                                                          # hologram: gevechtsveld met twee Pokémon
        for s,x0,sp in ((-1,1,'zapacha'),(1,24,'palpaca')):
            q=Image.open(echt.REPO+f'graphics/pokemon/{sp}/icon.png').convert('L') if 0 else Image.open(echt.REPO+f'graphics/pokemon/{sp}/icon.png'); a=np.array(q)[:32]; pal=np.array(q.getpalette()).reshape(-1,3); l=(pal@np.array([.3,.59,.11])); 
            if s<0: a=a[:,::-1]
            for y,x in zip(*np.nonzero(a)): v=l[a[y,x]]; c.p(x0+(2 if s<0 else 4)+x,y+10,CY[1] if v>170 else CY[2] if v>90 else CY[3])
    return c
def zit(K,w=24):
    """ronde poef: kussen met naad en knoop op een witte voet met lichtrand"""
    c=C(w,21); m=(w-1)/2; cil(c,m,14,16,m-3,3.4,WT,None); cil(c,m,16,16,m-4,3,CY,None); cil(c,m,7,12,m-1,5.6,K,None)
    schijf(c,m,7,m-1.5,5,K[1]); schijf(c,m-1,6,m-4,3.6,K[0]); schijf(c,m+.5,7,m-5,3,K[1]); c.r(round(m),7,round(m)+1,7,K[3]); return c
def bank(w=86,K=TK):
    """lange bank: rug, diep zitvlak in vier kussens, smalle voorkant, zwevende lichtrand"""
    c=C(w,35); c.r(1,0,w-2,31,UIT); c.r(0,6,w-1,29,UIT); c.r(2,1,w-3,5,K[0]); c.r(2,1,w-3,1,WT[0]); c.r(2,6,w-3,10,K[2]); c.r(7,11,w-8,22,UIT); n=4; b=(w-14)//n
    for i in range(n): x=7+i*b; e=x+b-2 if i<n-1 else w-8; c.r(x,7,e,9,K[1]); c.r(x,12,e,21,K[1]); c.r(x+1,12,e-1,13,K[0]); c.r(x,13,x+1,20,K[0]); c.r(e,14,e,21,K[2]); e-7>x+6 and c.r(x+5,17,e-7,17,K[0]); c.r(e+1,2,e+1,22,K[3]) if i<n-1 else 0
    c.r(7,23,w-8,27,K[2]); c.r(7,23,w-8,23,K[3]); c.r(2,28,w-3,28,K[3]); c.r(4,30,w-5,31,CY[1]); c.r(3,32,w-4,32,UIT)
    for x in (1,w-7): c.r(x-1,7,x+6,29,UIT); c.r(x,8,x+5,22,WT[1]); c.r(x,8,x+5,9,WT[0]); c.r(x,8,x,22,WT[0]); c.r(x,23,x+5,28,WT[2]); c.r(x,23,x+5,23,WT[3])
    return c
def bakplant(n=1):
    """bladplant in een witte bak met lichtrand: gebogen bladeren met nerf, achterste donker, voorste licht"""
    c=C(36,46); m=17.5; cil(c,m,33,39,11,4,WT,WT,CY); schijf(c,m,33,8,2.6,RK['donker'][3])
    def blad(x1,y1,b,k,bocht):
        o=C(c.w,c.h); x0,y0=m,31; N=60; mx,my=(x0+x1)/2+bocht*.2,min(y0,y1)-4+abs(bocht)*.1
        for q in range(N+1):
            t=q/N; x=(1-t)**2*x0+2*t*(1-t)*mx+t*t*x1; y=(1-t)**2*y0+2*t*(1-t)*my+t*t*y1; w=b*math.sin(math.pi*min(1,t*.92+.06))**.8
            for a in range(-4,5):
                if abs(a)<=w: o.p(round(x+a*.5),round(y+a*.85),GR[k] if a<=0 else GR[min(3,k+1)])
        for q in range(8,N-5,1): t=q/N; o.p(round((1-t)**2*x0+2*t*(1-t)*mx+t*t*x1),round((1-t)**2*y0+2*t*(1-t)*my+t*t*y1),GR[min(3,k+1)] if k else GR[2])
        o.outline(UIT); c.at(o,0,0)
    for q in ((8,5,3,2,-6),(27,5,3,2,6),(17,2,3,1,0),(2,15,3,1,-10),(33,15,3,1,10),(6,26,2.6,1,-6),(30,26,2.6,1,6),(11,12,2.8,0,-4),(24,13,2.8,0,4),(17,20,2.6,0,1)): blad(*q)
    return c
def tunnel(): pass
class Center:
    def __init__(s):
        s.naam='center'; s.W,s.H=21,15; s.g=C(s.W*P,s.H*P); s.b=C(s.W*P,s.H*P); s.dicht=np.ones((s.H,s.W),bool); s.dicht[4:13,1:20]=False; s.dicht[13,9:12]=False; s.gedrag=np.zeros((s.H,s.W),int); s.gedrag[13,9:12]=MBN['MB_SOUTH_ARROW_WARP']; s.mat=(10,13); s.ob=[]; s.achter=[]; s.npc=[]
        for y,x in ((4,1),(4,2),(5,1),(4,19),(4,18),(5,19)): s.dicht[y,x]=True
    def zet(s,o,cx,yb,cel=None,sch=True):
        """cx = midden, yb = onderkant in px; cel = (x0,y0,x1,y1) dicht"""
        s.ob.append((yb,cx-o.w//2,yb-o.h,o,sch)); 
        if cel: s.dicht[cel[1]:cel[3]+1,cel[0]:cel[2]+1]=True
    def teken(s):
        H,Q=s.H*P,s.W*P; c=s.g; d=lambda x:max(0,X0+SCH-x,x-(X1-SCH))
        bin_=np.zeros((H,Q),bool); vl=np.zeros((H,Q),bool)
        for x in range(X0,X1+1): t=WY+d(x); bin_[t:208,x]=True; vl[t+HO:208,x]=True
        bin_[208:224,144:192]=True; vl[208:224,144:192]=True
        # vloer: gepolijste platen van 32 px, lichtlijnen, grote Poké Ball
        e=np.zeros((H,Q),int)
        for x in range(X0,X1+1): t=WY+d(x)+HO; e[t:t+7,x]=1
        for yb,X,Y,o,sch in s.ob:
            if sch: a=o.a[...,3]>0; q=np.flatnonzero(a[-7:].any(0)); n=min(12,o.h//3); e[yb-n:yb+2,X+q[0]+3:X+q[-1]+5]=1
        L=np.zeros((H,Q),int); bx,by=CX,166
        def pad(x0,y0,x1,y1): L[y0-2:y1+3,x0-2:x1+3]=np.maximum(L[y0-2:y1+3,x0-2:x1+3],1); L[y0:y1+1,x0:x1+1]=2
        pad(156,190,157,223); pad(178,190,179,223); pad(156,120,157,140); pad(178,120,179,140); pad(74,165,130,166); pad(206,165,262,166); pad(262,100,263,166); pad(72,92,73,166)
        for y,x in zip(*np.nonzero(vl)):
            t=1; i,j=x%32,(y-8)%32
            if i==0 or j==0: t=2
            elif i==1 or j==1: t=0
            elif (i+j)%32 in (12,13,14,18) and 4<i<28 and 4<j<28: t=0
            k=FL[min(3,t+e[y,x])]
            r=math.hypot(x-bx+.5,(y-by))
            if L[y,x] and r>40: k=(FL[2] if L[y,x]==1 else CY[2 if e[y,x] else 1])
            if r<=40:
                k=NV[1] if r>38.8 else CY[1] if r>36.6 else NV[1] if r>35.4 else None
                if k is None:
                    dy=y-by
                    if r<7: k=WT[0]
                    elif r<9: k=CY[1]
                    elif r<14: k=NV[1]
                    elif abs(dy)<4: k=CY[1] if abs(dy)<1.5 else NV[1]
                    else: t=0 if (x+y)%32 in (0,1,2,3,9) else 1; k=(RD if dy<0 else WT)[t+(1 if dy<0 and r>33 or dy>0 and r>33 else 0)]
                if e[y,x]: k={**{WT[q]:WT[q+1] for q in range(3)},**{RD[q]:RD[q+1] for q in range(3)}}.get(k,k)
            c.p(x,y,k)
        # wand: witte panelen, donkere glasband met lopend licht, lichtlijst boven en onder
        for x in range(X0,X1+1):
            t=WY+d(x); hoek=d(x)>0; g=lambda R,i:R[min(3,i+(1 if hoek else 0))]
            for j in range(HO):
                if j<2: k=NV[2]
                elif j<4: k=CY[1]
                elif j==4: k=UIT
                elif j<29: k=g(NV,2) if (x%16!=0) else NV[3]; k=g(NV,1) if (x*3+j*2)%97 in(0,1,2,3,4,5,9) else k
                elif j==29: k=UIT
                elif j<33: k=g(WT,0)
                elif j<44: k=g(WT,1) if x%32 not in(15,16) else g(WT,3 if x%32==15 else 0)
                elif j<46: k=RD[2 if hoek else 1]
                elif j==46: k=RD[3]
                else: k=UIT
                c.p(x,t+j,k)
        for x in (X0+SCH,X1-SCH): c.r(x-1,WY,x+1,WY+HO-1,UIT); c.r(x,WY+1,x,WY+HO-3,WT[1])
        # wandschermen
        scherm(c,50,18,48,22)
        L=("....................xx........","...............x..xxxxxx......","..........xxxxxxxxxxxxxxx.....",".......xxxxxxxxxxxxxxxxxxx....","......xxxxxxxxxxxxxxxxxxxxx...",".......xxxxxxxxxxxxxxxxxxxx...","........xxxxxxxxxxxxxxxxxx....",".........xxxxxxxxxxxxxxx......","..xx......xxxxxxxxxxxxx.......",".xxx.......xxxxxxxxxxx........","..x.........xxxxxxxxx.........","............xxxxxxx...........",".............xxxxx....x.......",".............xxxx.............")
        for y in range(21,37):                                     # weerkaart van de regio (vrij silhouet)
            for x in range(53,95): c.p(x,y,NV[2] if x%8==5 or y%8==5 else NV[3])
        for y,rij in enumerate(L):
            for x,q in enumerate(rij):
                if q=='x': kust=any(not(0<=y+b<len(L) and 0<=x+a<30) or L[y+b][x+a]!='x' for a,b in ((1,0),(-1,0),(0,1),(0,-1))); c.p(59+x,22+y,CY[2] if kust else GR[0] if (x+y)%7==0 else GR[1])
        for x,y,k in ((70,25,RD),(77,28,OK),(73,32,RD)): c.r(x,y,x+1,y+1,k[1])
        # schuine hoeken: lichtpaneel
        for z in (0,1):
            for q in range(6,26):
                x=X0+q if not z else X1-q; t=WY+d(x)
                for j in range(9,25): c.p(x,t+j,UIT if q in(6,25) or j in(9,24) else CY[0] if (q+j)%9<2 else CY[1] if j<17 else CY[2])
        # rand
        bn=bin_; dd=np.full((H,Q),99); a=np.pad(bn,6)
        for j in range(-6,7):
            for i in range(-6,7): q=a[6+j:6+j+H,6+i:6+i+Q]&~bn; dd[q]=np.minimum(dd[q],max(abs(i),abs(j)))
        for q,k in ((1,UIT),(2,WT[2]),(3,WT[1]),(4,WT[0]),(5,WT[0]),(6,UIT)): c.a[dd==q,:3]=k; c.a[dd==q,3]=255
        # deurplaat
        c.r(144,208,191,223,UIT); c.r(146,208,189,222,NV[2]); c.r(148,210,187,220,CY[2]); c.r(150,212,185,218,CY[1]); [c.p(x+a,214+b,CY[0]) or c.p(x-a,214+b,CY[0]) for x in (158,168,178) for a,b in ((0,3),(1,2),(2,1),(3,0),(0,2),(1,1),(2,0),(3,-1))]
        c.a[c.a[...,3]==0]=(0,0,0,255)
        for _,X,Y,o,_ in sorted(s.ob,key=lambda t:t[0]): s.b.at(o,X,Y)
        s.over=(s.b.a[...,3]>0).reshape(s.H,P,s.W,P).any((1,3))&~s.dicht
        for x,y in s.achter: s.over[y,x]=True
        return s
def center():
    k=Center(); z=k.zet
    z(kern(),CX,80,(7,4,13,4)); z(capsule('cuyby',62),111,78); z(capsule('sputnot',62,K=CY),225,78); z(balie(),CX,128,(6,4,14,7))
    z(automaat(RD,(CY,OK,WT)),78,86); z(terminal(),269,90); z(bakplant(),34,106); z(bakplant(),301,138)
    z(bank(64),48,142,(1,7,4,8)); z(holotafel('bol'),72,202,(3,11,5,12)); z(zit(RD),30,202); z(zit(RD),113,202)
    z(holotafel('veld',62,62),263,202,(15,11,17,12)); z(zit(OK),219,202); z(zit(OK),307,202)
    k.achter=[(x,5) for x in range(9,12)]; k.mag={('RAND','kern'),('POP','nurse')}
    k.npc=[('people/nurse',168,96,0),('people/hiker',168,160,1),('people/girl_1',264,112,1),('people/little_boy',216,160,3),('people/old_man_1',88,112,1)]
    from huizen_binnen import cellen
    cellen(k)
    return k
def poppen(k,im,bo):
    for n,cx,yb,r in k.npc:
        if not isinstance(n,str):                                  # Pokémon als los figuur (eigen palet, geen tegels)
            m=(n.a[...,3]>0)&~bo[yb-n.h:yb,cx-n.w//2:cx-n.w//2+n.w]; im[yb-n.h:yb,cx-n.w//2:cx-n.w//2+n.w][m]=n.a[m][:,:3]; continue
        q=Image.open(echt.REPO+f'graphics/object_events/pics/{n}.png'); ix=np.array(q); pal=np.array(q.getpalette()).reshape(-1,3); h=q.height; b=16 if h==32 else h; f=ix[:,min(r,2)*b:min(r,2)*b+b]; f=f[:,::-1] if r==3 else f; X,Y=cx-b//2,yb-h; m=(f>0)&~bo[Y:Y+h,X:X+b]; im[Y:Y+h,X:X+b][m]=pal[f[m]]
    return im
def _noem(f):
    def g(*a,**k):
        o=f(*a,**k)
        if isinstance(o,C): o.naam=f.__name__
        return o
    return g
for _n in ('kern','capsule','balie','terminal','automaat','holotafel','zit','bank','bakplant'): globals()[_n]=_noem(globals()[_n])
if __name__=='__main__':
    uit=sys.argv[1]; os.makedirs(uit,exist_ok=True); k=center()
    if 'snel' in sys.argv:
        from binnen import bereik
        k.teken(); im=k.g.a[...,:3].copy(); m=k.b.a[...,3]>0; im[m]=k.b.a[m][:,:3]; bo=np.zeros(m.shape,bool); lim=[(yb,X,Y,o) for yb,X,Y,o,_ in k.ob]
        for n,cx,yb,r in k.npc:                                     # voorbeeld: voorwerpen die verder naar voren staan dekken de pop af
            bb=np.zeros_like(bo)
            for y2,X,Y,o in lim:
                if y2>yb: bb[Y:Y+o.h,X:X+o.w]|=o.a[...,3]>0
            t=k.npc; k.npc=[(n,cx,yb,r)]; poppen(k,im,bb); k.npc=t
        z=bereik(k); print('los',[(int(x),int(y)) for y,x in zip(*np.nonzero(~k.dicht)) if (x,y) not in z])
    else:
        from binnen import set_maken
        print(set_maken('center',[k],uit+'/center')); im=poppen(k,k.beeld.copy(),k.boven)
    Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save(uit+'/center.png')
