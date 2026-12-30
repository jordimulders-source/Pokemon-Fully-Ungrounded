"""Testkaart 4: verlaten ruines in het nevelwoud, met de slapende Huacasa als één van de ruines. python3 tools/concept/kaarten/ruine.py"""
from terras import *
_h=np.array(Image.open(REPO+'docs/concept/sprites/huacasa/overworld/af/huacasa_slaapt.png').convert('RGBA')); _h[...,:3]&=0xF8
HU=[tuple(int(v) for v in np.array(Image.open(REPO+'docs/concept/sprites/huacasa/overworld/af/huacasa_slaapt.png').getpalette()[:48]).reshape(-1,3)[i]&0xF8) for i in (3,4,5,6,14)]; ZW=tuple(int(v) for v in np.array(Image.open(REPO+'docs/concept/sprites/huacasa/overworld/af/huacasa_slaapt.png').getpalette()[:48]).reshape(-1,3)[1]&0xF8)
RG=hx('d0e080','98c058','70a048','487848','2c4038'); NB=hx('c0e080','78b058','488850','2c6050','1c3838'); RP=hx('e8d8b0','c8b088','a08c70','706458','403c40')
def huacasa():
    c=C(152,146); c.a[:]=np.where(_h[...,3:]>0,_h,0); return c
def mosje(c,x,y,w,h=5,seed=0):
    r=random.Random(seed)
    for i in range(w):
        k=h-1+r.choice((-2,0,0,1))-(3 if i in(0,w-1) else 0)
        for j in range(max(1,k)): 
            if 0<=y+j<c.h and 0<=x+i<c.w and c.a[y+j,x+i,3]: c.p(x+i,y+j,RG[1] if j<2 else RG[2] if j<k-1 else RG[3])
def ruinehuis(seed=0,W=64,H=72):
    """dakloos huisje: over de voorgevel heen kijk je naar binnen; zelfde steen als Huacasa"""
    c=C(W,H); R=HU; m=W//2; r=random.Random(seed); J=[r.choice((0,0,2,4,1)) for _ in range(W//4+1)]; D=18
    top=lambda x:int(8+abs(x-m+.5)*.62)//2*2+J[x//4]
    for x in range(4,W-4):
        for y in range(top(x),top(x)+22): c.p(x,y,R[min(4,PIRCA[y%32,x%32]+1)])
        c.p(x,top(x),R[1]); c.p(x,top(x)+1,R[2])
    c.r(4,30,W-5,46,R[4])
    for x in range(9,W-9):
        for y in range(26,46): c.p(x,y,RG[3] if (x*3+y*5)%11<3 or y>36 else RG[4])
    for x0,t in ((4,0),(W-9,1)):
        for y in range(top(x0)+4,50):
            for i in range(5): c.p(x0+i,y,R[t+(1 if (y+i//3)%6==0 else 0)])
    for x in range(4,W-4):
        q=top(x)+D+6
        for y in range(q,H-3): t=PIRCA[y%32,x%32]; c.p(x,y,R[max(0,t-1) if x<9 else min(4,t+1) if x>W-10 else t])
        for j in range(3): c.p(x,q+j,R[0 if j<2 else 2])
        c.p(x,q-1,R[4]); c.p(x,H-3,R[4])
    trapdeur(c,m,H-6,22,5,8,R,R,vol=False,gat=ZW)
    for x in (15,W-21): c.r(x-1,49,x+5,57,R[4]); c.r(x-1,58,x+5,58,R[0])
    mosje(c,6,34+J[1],14,6,seed); mosje(c,W-22,33,12,5,seed+1); mosje(c,m-4,31,10,4,seed+2); c.outline(R[4]); return c
def muurstuk(W=48,seed=0,H=40):
    c=C(W,H); R=HU; r=random.Random(seed); hh=[]; h=r.randrange(12,26)
    for i in range(W//8): hh.append(h); h=max(8,min(30,h+r.choice((-8,-4,0,4,6))))
    for x in range(1,W-1):
        q=H-2-hh[x//8]
        for y in range(q-6,q): c.p(x,y,R[0 if y<q-1 else 1] if (x+y)%7 else R[1])
        for y in range(q,H-1): t=PIRCA[y%32,x%32]; c.p(x,y,R[min(4,t+(y<q+2))])
    mosje(c,4,H-4-hh[0],10,6,seed); mosje(c,W//2,H-6-hh[W//16],12,6,seed+3); c.outline(R[4]); return c
def poort():
    c=C(64,72); R=HU; pmuur(c,4,20,56,48,R,5); c.r(1,8,62,22,R[4]); c.r(2,9,61,15,R[0]); c.r(2,16,61,21,R[1]); c.r(2,20,61,21,R[2])
    for x in (20,41): c.r(x,9,x,21,R[3])
    trapdeur(c,32,66,34,9,13,R,R,vol=False,gat=ZW); mosje(c,4,9,18,8,2); mosje(c,44,9,14,6,5); c.outline(R[4])
    gat=(c.a[...,:3]==np.array(ZW[:3])).all(2)&(c.a[...,3]>0); gat[:36]=False; kol=np.flatnonzero(gat.any(0)); c.a[gat]=0; c.a[60:,kol[0]:kol[-1]+1]=0; return c     # doorgang: je ziet het pad en de speler erdoorheen
def monoliet(s=0):
    c=C(16,40); R=HU
    for y in range(4+s*6,38):
        k=5-(1 if y<8+s*6 else 0)
        for x in range(-k,k+1): c.p(8+x,y,R[0 if x<-k+2 or y<7+s*6 else 1 if x<k-2 else 2])
    c.r(5,16,10,16,R[3]); c.r(6,19,6,24,R[3]); c.r(9,19,9,24,R[3]); c.r(5,27,10,27,R[3]); mosje(c,3,4+s*6,9,5,s); c.outline(R[4]); return c
def puin(s=0):
    c=C(16,16); R=HU
    for x,y,w,h in (((1,8,8,6),(8,5,6,5),(9,10,5,4)) if s==0 else ((2,6,11,8),(10,11,4,3))): c.r(x,y,x+w,y+h,R[4]); c.r(x+1,y+1,x+w-1,y+h-1,R[1]); c.r(x+1,y+1,x+w-1,y+2,R[0]); c.r(x+1,y+h-1,x+w-1,y+h-1,R[2])
    if s: mosje(c,3,7,7,3)
    return c
def hooggras():
    c=C(16,16)
    for x0,y0 in ((0,7),(8,7),(-4,15),(4,15),(12,15)):
        for i,(dx,h) in enumerate(((0,4),(1,6),(2,3),(3,7),(4,5),(5,6),(6,3),(7,4))): c.r(x0+dx,y0-h,x0+dx,y0,NB[2]); c.p(x0+dx,y0-h,NB[0]); c.p(x0+dx,y0-h+1,NB[1]); c.p(x0+dx,y0,NB[4] if i%2 else NB[3])
    return c
def bouw():
    W,H=44,48; k=Kaart(W,H,'Verlaten ruines'); WA=hx('d8f8e8','90d8c8','50a8a0','307880','204858'); k.ramps=[RG,RP,WA]; alles=np.ones((k.ph,k.pw),bool); k.gras(alles,RG,8,4)
    lijn=lambda t: np.array([[y<=t[x] for x in range(W)] for y in range(H)])
    B1=[33]*2+[33]*4+[32]*4+[31]*4+[30]*2+[30]*6+[31]*4+[32]*4+[33]*4+[34]*10; B2=[24]*4+[23]*4+[22]*2+[21]*2+[20]*6+[20]*4+[21]*2+[22]*4+[23]*2+[24]*4+[24]*10; B3=[14]*4+[13]*4+[12]*2+[11]*2+[-1]*20+[11]*2+[12]*2+[13]*4+[14]*10
    B1,B2,B3=B1[:W],B2[:W],B3[:W]
    pad=k.m((20,44,23,47),(18,40,24,44),(12,37,20,41),(11,30,12,38),(11,27,22,28),(20,26,31,27),(29,18,30,27),(18,16,30,18),(17,12,26,17),(32,36,38,38),(24,40,34,41),(33,30,34,40),(33,28,38,29),(5,17,18,18) if 0 else (12,16,18,17)); k.pad(pad,RP,RG,'inca'); pm=rond(pad)
    vij=k.m((3,37,8,42),(5,36,9,41),(4,38,7,44)); wm=rond(vij); k.zet((sh(wm,3,0)|sh(wm,-2,0)|sh(wm,0,3)|sh(wm,0,-3))&~wm,RG[2]); k.water(wm,WA,True,5); k.dicht|=vij
    for h_ in (B1,B2,B3):
        u,tp=k.klif(lijn(h_),HU,PIRCA,RG,deksteen=True); k.zet(tp&edge(tp,3)&~pm,RG[0]); k.zet((sh(tp,0,1)|sh(tp,0,-1))&~u&~tp,RG[4])
    for x,y,n in ((11,30,2),(33,32,2),(29,22,2),(12,20,2),(8,12,2),(34,10,2)): 
        while not k.dicht[y,x]: y+=1
        while k.dicht[y-1,x]: y-=1
        k.stairs(x,y,n,HU)
    k.zetob(huacasa(),17,11,'gebouw',(10,4),dy=0)
    for s,x,y in ((1,4,29),(2,36,28),(3,14,27),(4,37,19),(5,2,20),(1,37,10),(2,3,10),(5,24,37)): k.zetob(ruinehuis(s%3),x,y,'gebouw',(4,3)); k.dicht[y,x+1:x+3]=False; k.dicht[y-1:y+1,x+2]=False
    k.zetob(poort(),20,42,None,None,dx=0); k.dicht[41:43,20]=k.dicht[41:43,23]=True
    for s,W_,x,y in ((1,48,12,43),(2,48,27,44),(3,32,8,34),(4,64,18,35),(5,48,22,24),(6,32,38,41),(7,48,6,24),(8,32,32,16)): k.zetob(muurstuk(W_,s),x,y,'gebouw',(W_//16,1))
    for s,x,y in ((0,15,14),(1,28,14),(0,15,18),(0,31,19),(1,27,29),(0,17,38),(1,26,41),(0,35,35)): 
        if not k.dicht[y,x]: k.zetob(monoliet(s),x,y,None,(1,1))
    BM=[tree(5,None,R=NB),tree(6,None,R=NB)]; r=random.Random(9)
    vr=~(k.dicht|k.bezet|pad|k.trap); w2=vr.copy()
    for y in range(H):
        for x in range(W):
            w2[y,x]=vr[max(0,y-2):y+1,x:x+1].all() and not pad[max(0,y-2):y+1,max(0,x-1):x+2].any() and not k.trap[max(0,y-3):y+3,x].any() and (x<8 or x>35 or y<7 or y>43)
    bosrand(k,w2,BM)
    for x,y in ((9,18),(26,20) if 0 else (25,21),(9,28),(30,31),(14,34),(27,36),(38,34),(13,9),(29,6),(9,45),(31,45),(36,45) if 0 else (24,33)):
        if vr[y-1:y+1,x:x+2].all() and not k.bezet[y-1:y+1,x:x+2].any(): k.zetob(BM[x%2],x,y,'rond',(2,1))
    gr=k.m((14,33,20,36),(26,31,31,35),(33,42,39,45),(3,26,9,27),(20,22,27,24),(33,21,38,23),(10,14,14,15),(1,16,6,18)); hg=hooggras()
    for y in range(1,H):
        for x in range(W):
            if vr[y,x] and not k.bezet[y,x] and not k.dicht[y,x]:
                if gr[y,x]: k.zetob(hg,x,y,None)
                elif r.random()<.14: q=r.randrange(4); k.zetob([puin(0),puin(1),varen(),bush(1)][q],x,y,None); k.dicht[y,x]=True
    k.mensen('brendan/walking',21,45); return k
if __name__=='__main__': toon(bouw(),'ruines',(21,45),((21,12),(9,11),(35,9),(35,29),(22,14)))
