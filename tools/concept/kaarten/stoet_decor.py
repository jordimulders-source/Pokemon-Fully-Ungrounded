"""Decor van gym 6 (Bug, Rio de Saudade): de werkplaats en opstelplaats van de carnavalsoptocht. Praalwagens met een laadvloer, schotten, een naaihoek en trommels.
Alles wat staat is een volume (V uit binnen.py): bovenvlak, voorkant en schaduw. Op de wagens staan echte Pokémon van de game, 1:1 uit graphics/pokemon (poke, praal, PRAAL). Een wagen past in n x 2 cellen. Vel: python3 stoet_decor.py uit.png"""
from gyms import *
import os
from binnen import V,rij,tafel,bovenop,naaimachine,raam_
GEEL5=hx('fff8b0','f8e050','e8b030','a87030','402430'); GRN=hx('d8f880','98d848','58a848','307850','201430'); ZW=hx('887898','584868','382c48','281c38','201430'); LIJN=ZW[4]
VLOER_=hx('f8e8c8','f0d8a8','e8c890','d0a878','a88060')
def af(v): return v.af(LIJN)
def oog(v,x,y,z,r):
    v.bol(x,y,z,r,r*.7,r*1.15,KALK,lambda q:(np.where(((q.x-x-1)/(r*.62))**2+((q.z-z)/(r*.8))**2<1,3,0)-(((q.x-x-1+r*.35)/(r*.3))**2+((q.z-z-r*.45)/(r*.3))**2<1)*3.0,[[WIT,WIT,KALK[1],ZWART,ZWART]],np.zeros(len(q.x),int)),schaduw=False)
def spriet(v,P_,r,R,b=0,BR=None):
    v.buis(P_,r,R)
    if b: x,y,z=P_[-1][:3]; v.bol(x,y,z,b,b*.7,b,BR or R)
# ---- praalwagen: wielen, onderstel, laadvloer van planken met een gouden rand, rok en hoekpalen
DEK=11                                                          # hoogte van de laadvloer
def wagen(n,beest,R,R2,d=24,h=30):
    w=n*16-2; v=V(w,d,h); wiel=[7,w-7] if n<6 else [9,w//3,w-w//3,w-9]
    for x in wiel:
        for y in (3,d-1.5): v.zet(lambda a,b,c,x=x,y=y:np.maximum(np.hypot(a-x-1,c-4.5)-4.6,abs(b-y-h-1)-1.5),lambda q,x=x:(np.where(np.hypot(q.x-x-1,q.z-4.5)<1.7,-1,0),[ZW,GEEL5],np.where(np.hypot(q.x-x-1,q.z-4.5)<1.7,1,0)),ZW,x=(x-5,x+7),z=(0,10))
    v.doos(3,w-3,3,d-4,2,6,ZW)
    def dek(q):
        top=q.nz>.6; X,Y=rij(q.x)-1,rij(q.y)-h-1; rand=(X<2)|(X>=w-2)|(Y<2)|(Y>=d-3); naad=(Y%5==1)|((X+(Y//5)*8)%32==5)
        return np.where(top,np.where(rand,0,np.where(naad,1,np.where(((X%16)*3+Y*7)%31<2,.7,.1))),0),[HOUT,GEEL5],np.where(top&~rand,0,1)
    v.doos(0,w,0,d-1,DEK-3,DEK,HOUT,dek)
    def rok(q): u=rij(q.x-1)%8; k=rij(q.x-1)//8%2; return np.where((u==0),.8,np.where(u==1,-.8,0)),[R,R2],k
    v.zet(lambda a,b,c:np.maximum.reduce(np.broadcast_arrays(1.2-a,a-w-.8,d-3+h-b+1,b-(d+h+.6),c-(DEK-2.6),4.2+1.6*np.cos((a-1)/8*2*np.pi)-c)),rok,R,z=(2,DEK))
    beest(v,w,d)
    for x in (1.8,w-1.8): v.cil(x,d-2.4,1.1,1,DEK,DEK+6,GEEL5); v.bol(x,d-2.4,DEK+7,2,1.6,2,R)
    return af(v)
# ---- de Pokémon op de wagens: de echte sprites van de game, nooit geschaald of nagetekend
def _pal(f): return ([tuple(map(int,l.split()[:3])) for l in open(f).read().split('\n')[3:] if l.strip()]+[(0,0,0)]*16)[:16]
ZAALK=[tuple(k)[:3] for R in (KALK,STEEN[:4],ZW,ROOD,GEEL5[:4],GRN[:4],HERA,TURK,MAGR,HOUT,GOUD,GLAS,hx('e87018')) for k in R]     # laatste: het oranje van Volcarona, ook voor Combee en Paras
def passen(q,nrs,grens=38):
    """kleuren van een Pokémon die dicht bij een kleur van de zaal liggen, nemen die over: er zijn 13 paletten voor de hele kaart. Grijs blijft grijs en twee kleuren van dezelfde Pokémon worden nooit één tint."""
    from gymzaal import _ver
    vaal=lambda k:max(k)-min(k)<34
    Z=ZAALK; n=[i for i in nrs if q[i]!=LIJN]; D=_ver([q[i] for i in n]+Z)[:len(n),len(n):]; q=list(q); vol={LIJN}
    for d,i,j in sorted((D[i,j]+30*(vaal(q[n[i]])!=vaal(Z[j])),i,j) for i in range(len(n)) for j in range(len(Z))):
        if d<=grens and n[i]>=0 and Z[j] not in vol: q[n[i]]=Z[j]; vol.add(Z[j]); n[i]=-1
    return q
def poke(soort,lijn=LIJN,ow=False):
    """de frontsprite (eerste beeldje) of de overworld-sprite, bijgesneden; het zwart van de buitenlijn wordt de donkere lijn van deze kaart"""
    d=REPO+f'graphics/pokemon/{soort}/'; a=np.array(Image.open(d+('overworld.png' if ow else 'anim_front.png' if os.path.exists(d+'anim_front.png') else 'front.png'))); a=(a[:32,:32] if ow else a[:64,:64])%16; k=np.argwhere(a>0); (y0,x0),(y1,x1)=k.min(0),k.max(0)+1; a=a[y0:y1,x0:x1]; c=C(a.shape[1],a.shape[0])
    q=[lijn if lijn and .3*r+.59*g+.11*b<27 else (r,g,b) for r,g,b in _pal(d+('overworld_normal.pal' if ow else 'normal.pal'))]
    if lijn: q=passen(q,np.unique(a[a>0]).tolist())
    for y,x in np.argwhere(a>0): c.p(int(x),int(y),q[a[y,x]])
    return c
def praal(n,soort,R,R2,dx=0,voor=9,schaduw=1,bloem=0,d=24,o=None):
    """praalwagen van n cellen met een Pokémon op het dek: voeten `voor` px achter de voorrand, slagschaduw op de planken; bloem = pollen op de lege hoeken"""
    w=wagen(n,(lambda v,w,d:perk(v,w,d,bloem)) if bloem else (lambda *a:None),R,R2,d); m=o or poke(soort); X=(w.w-m.w)//2+dx; dek=w.h-13; Y=dek-voor-m.h+1; e=max(0,-Y); c=C(w.w,w.h+e); c.at(w,0,e); Y+=e
    if schaduw:                                                 # ovaal van de breedte van de voeten, iets naar rechts (licht van linksboven)
        v=np.nonzero((m.a[-9:,:,3]>0).any(0))[0]; a,b=X+v.min()-1,X+v.max()+4; cx,cy,rx=(a+b)/2,Y+m.h-2.5,(b-a)/2+1
        for y in range(int(cy)-5,int(cy)+6):
            for x in range(int(cx-rx),int(cx+rx)+2):
                k=tuple(int(t) for t in c.a[y,x,:3]) if 0<=y<c.h and 0<=x<c.w else None
                if k in HOUT[:3] and ((x+.5-cx)/rx)**2+((y+.5-cy)/4.6)**2<1: c.p(x,y,HOUT[min(3,HOUT.index(k)+(2 if HOUT.index(k)==0 else 1))])
    c.at(m,X,Y); return c
# elke wagen een andere soort (alleen soorten uit docs/concept/VINDPLAATSEN.md). Vrijstaande wagens dragen lage Pokémon, zodat je de vloer en de stoet erachter blijft zien.
PRAAL=dict(pupoodle=(3,'pupoodle',TURK,KALK,dict(voor=7)),combee=(4,'combee',MAGR,GEEL5),caterpie=(3,'caterpie',MAGR,GEEL5),yanma=(5,'yanma',TURK,KALK),durant=(4,'durant',MAGR,GEEL5,dict(voor=7,dx=2)),venipede=(5,'venipede',MAGR,GEEL5,dict(bloem=16)),
    paras=(3,'paras',MAGR,GEEL5),kricketot=(3,'kricketot',TURK,KALK),purrpillar=(6,'purrpillar',MAGR,GEEL5,dict(bloem=19,voor=5)),volcarona=(7,'volcarona',MAGR,KALK,dict(bloem=22,d=40,voor=13)),ledian=(3,'ledian',MAGR,GEEL5))
POKE={}
def pronk(naam):
    if not POKE: POKE.update((n,poke(q[1])) for n,q in PRAAL.items())      # in vaste volgorde, zodat elke bouw dezelfde kleuren geeft
    q=PRAAL[naam]; return praal(*q[:4],o=POKE[naam],**(q[4] if len(q)>4 else {}))
def perk(v,w,d,n):
    """papieren bloemen op de twee lege hoeken van een lange wagen, n px breed"""
    for i,x in enumerate((n*.5+1,w-n*.5-1)):
        for a in (-1,0,1): v.bol(x+a*n*.3,11+(a==0)*4,DEK+1,n*.24,3.2,3.6,BLAD)
        for a,y,z,Q in ((-.24,14,6,(MAGR,GEEL5)[i]),(.22,13,8.5,(GEEL5,MAGR)[i])):
            for t in range(6): u=t*math.pi/3+.5; v.bol(x+a*n+math.cos(u)*3.2,y+.5,DEK+z+math.sin(u)*3.2,2.1,1.7,2.1,Q,schaduw=False)
            v.bol(x+a*n,y+2.2,DEK+z,1.9,1.6,1.9,MAGR if Q is GEEL5 else GEEL5,schaduw=False)
def bloemen(v,w,d):
    """bolle papieren bloemen in een perk"""; n=w
    for x in range(5,w-3,6): v.bol(x,13+(x%4),DEK+1,4.2,3.6,4.4,BLAD)
    for x in range(6,w-3,6): v.bol(x,6,DEK+1,4.2,3.6,5,BLAD)
    L=((w*.27,15,DEK+7,4.3,MAGR,GEEL5),(w*.75,15,DEK+6.5,4.3,ROOD,GEEL5),(w*.5,9,DEK+14,4.8,GEEL5,ROOD)) if n<40 else ((8,15,DEK+7,4.3,MAGR,GEEL5),(23,15,DEK+6.5,4.3,ROOD,GEEL5),(38,15,DEK+7,4.3,HERA,GEEL5),(15,9,DEK+14,4.8,GEEL5,ROOD),(31,9,DEK+14,4.8,TURK,GEEL5))
    for x,y,z,r,Q,H_ in L:
        v.cil(x,y,1.2,1,DEK,z,BLAD)
        for i in range(6): a=i*math.pi/3+.5; v.bol(x+math.cos(a)*r,y+.5,z+math.sin(a)*r,r*.62,r*.5,r*.62,Q,schaduw=False)
        v.bol(x,y+2.4,z,r*.55,r*.5,r*.55,H_,schaduw=False)
# ---- schotten: de scheiding van de opstelvakken; cellen (x,y) in een kader van w x h cellen
def schot(cel,w,h,R=TURK):
    """laag houten schot met een wit bovenblad; valt binnen zijn cellen, met gouden knoppen op de uiteinden en hoeken"""
    v=V(w*16,h*16,16); C_=set(cel); buur=lambda x,y:[(a,c) for a,c in ((1,0),(-1,0),(0,1),(0,-1)) if (x+a,y+c) in C_]
    def st(q): z=rij(q.z); u=rij(q.x-1)%8; t=q.nz>.6; return np.where(t,0,np.where(z>6,.2,np.where((u==7)|(z==6),1,np.where(u==0,-.7,0)))),[KALK,R],np.where(t|(z>6),0,1)
    for x,y in cel:
        X,Y=x*16,y*16; b=buur(x,y); l,r=(-1,0) in b,(1,0) in b
        if not l and (r or not b):                              # een rij cellen is één plank, anders geeft elke naad een vlekje
            e=x
            while (e+1,y) in C_: e+=1
            hk=lambda a:any((a,y+t) in C_ for t in (-1,1)); v.doos(X+(6 if hk(x) else 2),e*16+(10 if hk(e) else 14),Y+10,Y+14,0,9,R,st)
        if (0,-1) in b: v.doos(X+6,X+10,Y,Y+14,0,9,R,st)
        if (0,1) in b: v.doos(X+6,X+10,Y+10,Y+16,0,9,R,st)
    for x,y in cel:
        b=buur(x,y)
        if len(b)==2 and (b[0][0]+b[1][0],b[0][1]+b[1][1])==(0,0): continue
        px,py=x*16+(4 if b==[(1,0)] else 12 if b==[(-1,0)] else 8),y*16+(12); v.doos(px-2.5,px+2.5,py-2.5,py+2.5,0,10,KALK); v.bol(px,py,11.6,2.4,2,2.2,GEEL5)
    o=af(v); c=C(w*16,o.h); c.at(o,-1,0); return c
def teken(n,i,j):
    """de drie tekens van de trommels: 0 punt, 1 ruit, 2 zigzag"""
    return math.hypot(i,j)<2.6 if n==0 else 1.2<abs(i)+abs(j)<3.8 if n==1 else abs(j-(abs(((i+8)%4)-1.5)*1.6-1.2))<1.0 and abs(i)<4.4
def schijf(R,n):
    """rond trommelvel met een dikke rand: het teken bij een doorgang"""
    c=C(15,17)
    for y in range(17):
        for x in range(15):
            i,j=x-7,y-7; d=math.hypot(i,j); e=math.hypot(i,j-2.4)
            if e<7.3 or d<7.3: c.p(x,y,LIJN)
            if e<6.4: c.p(x,y,R[3] if x%3 else R[2])
            if d<6.4: c.p(x,y,(R[0] if i+j<-2 else R[1]) if d>4.9 else R[3] if teken(n,i,j) else KALK[0] if i+j<3 else KALK[1])
    return c
def poortje(R,n):
    """dicht deurtje in het schot: gestreepte slagboom met het teken van zijn trommels"""
    v=V(18,16,15); v.doos(0,18,10,14,1,9,R,lambda q:(np.zeros(len(q.x)),[R,KALK],np.where(rij(q.x-1+np.where(q.nz>.6,9,q.z))//3%2==0,0,1))); o=af(v); c=C(16,24); c.at(o,-2,c.h-o.h); s=schijf(R,n); c.at(s,1,7); return c
# ---- vloer en doorgangen
def vloertrom(R,n,in_):
    """trommel in de vloer, precies één cel: staat hij, dan zie je de zijkant; ingetrapt ligt het vel gelijk met de vloer en licht het op"""
    c=C(16,16); h=1 if in_ else 5; b=10.4                       # b = midden van de onderrand
    for y in range(16):
        for x in range(16):
            i=(x-7.5)/7.9
            if abs(i)<1 and b-h-5.2*math.sqrt(1-i*i)<=y<=b+5.2*math.sqrt(1-i*i): c.p(x,y,LIJN)
    for y in range(16):
        for x in range(16):
            i=(x-7.5)/6.9
            if abs(i)>=1: continue
            s=4.4*math.sqrt(1-i*i); t=b-h
            if t<y<=b+s: c.p(x,y,R[1] if x<5 else R[2] if x<11 else R[3])
            if not in_ and t+s<y<=b+s and (x+(1 if y>b+s-2 else 0))%4==0: c.p(x,y,KALK[1])
            j=(y-t)/4.4
            if i*i+j*j<=1:
                e=i*i+j*j; k=(R[0] if x+y<13 else R[1]) if e>.62 else (GEEL5[0] if in_ else KALK[0]) if x+y<15 else (GEEL5[1] if in_ else KALK[1])
                if e<.62 and teken(n,(x-7.5)*1.15,(y-t)*1.5): k=R[3]
                c.p(x,y,k)
    return c
def gordijn(R,n,open_,h=28):
    """doorgang in de wand: dikke gouden boog, een doek in plooien en het teken van zijn trommels; open: het doek hangt opzij"""
    c=C(24,h+4); boog=lambda y,k,t:k if y>t+k else int(math.sqrt(max(0,k*k-(t+k-y)**2)))
    for y in range(h+4):
        k=boog(y,12,0); 
        if k: c.r(12-k,y,11+k,y,LIJN)
        k=boog(y,11,1)
        if k: c.r(12-k,y,11+k,y,GOUD[1]); c.p(12-k,y,GOUD[0]); c.p(11+k,y,GOUD[2]); y<5 and c.r(12-k+1,y,10+k,y,GOUD[0])
        k=boog(y,8,4)
        if k: c.r(12-k,y,11+k,y,GOUD[3])
        k=boog(y,7,5)
        for x in range(12-k,12+k):
            u=(x-5)
            if open_:
                p=x<12-k+max(1,3-abs(y-13)//5) or x>=12+k-max(1,3-abs(y-13)//5); q=ZW[4] if y<14 else ZW[3] if y<20 else ZW[2] if y<24 else VLOER_[3] if y<29 else VLOER_[2]; q=(R[1] if x%2 else R[2]) if p and y<h else q
            else: s=u//3%2; q=(R,KALK)[s]; q=q[3 if y<8 else (0,1,2)[u%3]]; q=q if y<h+1 else R[3]
            c.p(x,y,q)
    if not open_: c.at(schijf(R,n),4,9)
    return c
def deurtje(R=TURK):
    """deur achterom: kozijn, verdiepte panelen en een drempel; pijl boven de klink"""
    c=C(18,31); c.r(0,0,17,30,LIJN); c.r(1,1,16,30,HOUT[1]); c.r(1,1,16,1,HOUT[0]); c.r(1,1,1,30,HOUT[0]); c.r(16,2,16,30,HOUT[2]); c.r(3,3,14,29,LIJN); c.r(4,4,13,28,R[1]); c.r(4,4,13,5,R[3]); c.r(4,6,4,28,R[2])
    c.r(5,7,12,14,GEEL5[3]); c.r(5,7,12,13,GEEL5[1]); c.r(5,7,12,7,GEEL5[0]); c.r(6,10,8,10,LIJN); [c.r(9+i,8+i,9+i,12-i,LIJN) for i in range(3)]
    c.r(5,17,12,26,R[2]); c.r(6,18,12,26,R[0]); c.r(6,18,11,25,R[1]); c.r(11,16,12,17,GOUD[0]); c.r(3,29,14,30,HOUT[2]); return c
def bel16():
    """blauw bordje met een rond pijltje op een voet: laat de stoet los en begint de zaal opnieuw"""
    v=V(12,8,11); v.doos(1,11,1,7,0,2,HOUT); v.doos(0,12,3,5.5,2,11,HERA); c=af(v); y=c.h-10; 
    for b,l in enumerate(('..####.#','.#....##','#....###','#.......','#......#','.#....#.','..####..')):
        for a,t in enumerate(l): t=='#' and c.p(3+a,y+b-4,WIT)
    return c
def bloempot(K=GEEL5):
    v=V(12,9,14); v.draai(6,5,lambda z:3.8+z*.2,0,6,TURK,plat=.7); 
    for x,y,z in ((3.4,5,8),(8.6,5,8),(6,6,8.5),(6,3,10)): v.bol(x,y,z,3,2.4,2.8,BLAD)
    for x,y,z in ((3,6.4,9.6),(9,6.4,9.4),(6,5,12)): v.bol(x,y,z,1.7,1.3,1.6,K,schaduw=False)
    return af(v)
def verftafel():
    """werktafel met drie blikken verf en een kwast, naast de wagen die nog nat is"""
    op=[]
    for R in (MAGR,GEEL5,GRN): v=V(7,5,6); v.cil(3.5,2.6,3.2,2.2,0,6,KALK,lambda q,R=R:(np.zeros(len(q.x)),[KALK,R],np.where((q.nz>.6)|(rij(q.z)==4)|((rij(q.z)==3)&(rij(q.x)%3==0)),1,0))); op.append(v.af(LIJN))
    k=C(9,4); k.r(0,1,4,2,HOUT[1]); k.r(5,0,8,3,TURK[1]); k.r(5,0,8,0,TURK[0]); k.outline(LIJN); return bovenop(tafel(2),(op[0],1,12),(op[1],10,9),(op[2],19,12))
if __name__=='__main__':
    import sys
    L=[*map(pronk,PRAAL),wagen(3,bloemen,TURK,KALK),schot([(0,0),(1,0),(2,0),(3,0)],4,1),schot([(0,0),(1,0),(1,1),(1,2)],2,3),poortje(TURK,0),*[vloertrom(R,n,k) for R,n in ((ROOD,0),(HERA,1),(MAGR,2)) for k in (0,1)],gordijn(ROOD,0,0),gordijn(ROOD,0,1),gordijn(HERA,1,0),gordijn(MAGR,2,0),deurtje(),bel16(),bloempot(),naaimachine(),raam_(uit='zee',gord=ROOD)]
    S=C(480,250); S.r(0,0,479,249,VLOER_[1]); x=y=4; rh=0
    for o in L:
        if x+o.w>475: x=4; y+=rh+6; rh=0
        S.at(o,x,y); x+=o.w+6; rh=max(rh,o.h)
    Image.fromarray(S.a).convert('RGB').resize((1440,750),0).save(sys.argv[1])
