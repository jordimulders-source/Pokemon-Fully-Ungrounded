# r7 = r6 + (1) koepel/oogbovenkant als één ronde lijn, (2) L-hoekje onder het linkeroog zachter,
# (3) onderpoten opnieuw als schone diagonalen uit het model: middenlijn = lineaire fit door de modelmiddens per rij
#     (knie -> voet), breedte = modelbreedte per rij (lopend mediaan, naar beneden niet smaller), groep (rood/bordeaux/
#     antraciet/aarde) per rij uit de modelkleur; vaste rijpatronen met selout links, glans mee, zwart rechts.
import numpy as np, os
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R6=np.load(os.path.join(D,'r6_idx.npy')); I=R6.copy()
F=np.load(os.path.join(D,'fig.npy')); KL=np.load(os.path.join(D,'figkl.npy'))
PAL=[tuple(int(v) for v in p) for p in np.load(os.path.join(D,'../r3/palet.npy'))]
# ---- 1 koepel: model top-y x25 14,45 / x26 14,04 -> rij 14 is lijf; oogbovenkant rechts (rij 14 x28-29) = rand van
#      het rechteroog zoals in het model (rood diep, het oog ligt in de koepel), geen tan
for x in (25,26): I[14,x]=3
I[15,25]=2 if I[15,25]==3 else I[15,25]
for x in (28,29): I[14,x]=4
# ---- 2 L-hoekje: lip begint op x22 (model 21,8), x21 rij 21 rood
I[21,21]=2
# ---- 3 onderpoten
POTEN={'L1':((3,14),37,55),'L2':((12,21),37,55),'L3':((21,29),37,54),'L4':((38,46),37,59),'L5':((45,53),37,55),'L6':((52,62),37,56)}
GRP=lambda k: 'R' if k in (1,2,3,4) else 'D' if k in (11,12) else 'K' if k==13 else 'B' if k in (8,9,10,15) else None
PAT={'R':{3:[3,2,14],4:[3,1,2,14],5:[3,1,2,2,14]},'D':{3:[11,12,14],4:[11,11,12,14],5:[11,11,12,12,14]},
     'K':{3:[13,13,14],4:[13,13,13,14],5:[13,13,13,13,14]},'B':{3:[9,8,10],4:[9,8,9,10],5:[9,8,9,9,10]}}
rapport=[]
for naam,((a,b),y0,y1) in POTEN.items():
    ys=list(range(y0,y1+1)); mid=[]; w=[]; g=[]
    for y in ys:
        m=np.where(F[y,a:b])[0]+a
        # alleen de run die het dichtst bij de vorige rij ligt (andere poten in het venster negeren)
        runs=np.split(m,np.where(np.diff(m)>1)[0]+1) if len(m) else []
        if mid and runs: r=min(runs,key=lambda q:abs(q.mean()-mid[-1]))
        elif runs: r=max(runs,key=len)
        else: r=np.array([int(np.mean(mid[-1:]) if mid else (a+b)//2)])
        mid.append(r.mean()); w.append(len(r))
        gg=[GRP(KL[y,x]) for x in r if GRP(KL[y,x])]; g.append(max(set(gg),key=gg.count) if gg else None)
    p=np.polyfit(ys,mid,1)
    w=np.clip(np.array([int(np.median(w[max(0,i-2):i+3])) for i in range(len(w))]),3,5)
    w=np.maximum.accumulate(w)
    # groep: bovenste deel rood/bordeaux, onderste aarde/antraciet: beste enkele splitsing
    boven=max(set([q for q in g if q in ('R','D')]) or {'R'},key=lambda q:g.count(q))
    onder=max(set([q for q in g if q in ('B','K')]) or {'B'},key=lambda q:g.count(q))
    if naam in ('L3','L5'): boven,onder='D','K'    # verre poten: bordeaux, onderaan antraciet (model)
    T=min(range(len(ys)+1),key=lambda t:sum(q!=boven for q in g[:t] if q)+sum(q!=onder for q in g[t:] if q))
    oud=np.zeros((64,64),bool)
    for i,y in enumerate(ys):
        # r6-pixels van deze poot in deze rij weg (runs die het venster rond de modelpoot raken)
        c=np.polyval(p,y); row=I[y]; x=max(a-1,0)
        while x<min(b+1,64):        # runs waarvan het midden binnen 3 px van de modelmiddenlijn ligt
            if row[x]:
                e=x
                while e<63 and row[e+1]: e+=1
                if abs((x+e)/2-c)<=3: I[y,x:e+1]=0
                x=e+1
            else: x+=1
        grp=boven if i<T else onder
        left=int(np.floor(c-(w[i]-1)/2+0.5))
        I[y,left:left+w[i]]=PAT[grp][w[i]]
    rapport.append('%s: rij %d-%d, helling %.3f px/rij (x %.1f -> %.1f), breedte %s, %s->%s vanaf rij %d'%(naam,y0,y1,p[0],np.polyval(p,y0),np.polyval(p,y1),''.join(map(str,w)),boven,onder,ys[min(T,len(ys)-1)]))
np.save(os.path.join(D,'sprite_idx.npy'),I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p_ in PAL for v in p_]; im.putpalette(flat+[0]*(768-len(flat)))
im.save(os.path.join(D,'sprite.png'),transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save(os.path.join(D,'sprite_8x.png'))
print('\n'.join(rapport)); d=I!=R6; print('t.o.v. r6: kop/lijf (rij<=28) %d, poten %d, kleuren %d'%(d[:29].sum(),d[29:].sum(),len(set(I[I>0].ravel()))))
for y in range(12,64): print('%2d '%y+''.join('%x'%I[y,x] if I[y,x] else '.' for x in range(64)))
