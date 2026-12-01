# Stap 3 (versie die gebruikt wordt): van de 2x-reductie (94x74) naar 64 breed.
#  a) Hoogte 74 -> TH: rijen schrappen die het meest op hun buur lijken (Gengas), gelijk verdeeld (onderlinge afstand >=4),
#     gezichtsrijen beschermd.
#  b) Breedte 94 -> 64 PER RIJ, zonder poten dunner te maken: een vaste horizontale afbeelding g(x) (helling 1 in de
#     gezichtskolommen = gezicht beschermd, elders één gelijke helling s zodat het geheel 64 breed wordt).
#     - smalle runs (aaneengesloten figuurpixels in een rij, breedte <= RUN, dus poten) worden ONGEWIJZIGD gekopieerd,
#       met hun midden op g(midden): de poot schuift als onderdeel mee, dikte en kleuropbouw blijven zoals in de 2x-reductie;
#     - brede runs (lijf, voeten) worden geschrapt: elke doelpixel = de bronpixel g^-1 (dichtstbijzijnde, geen menging).
# Geen pixel wordt gemengd of verzonnen. Uit: kaal_lab.npy (64x64), kaal.png, kaal_8x.png, smal.txt
import numpy as np, sys
o=np.load('red2_11.npy'); PAL=np.load('natief_pal.npy')
ys,xs=np.where(o>=0); y0,x0=ys.min(),xs.min(); o=o[y0:ys.max()+1,x0:xs.max()+1]; H,W=o.shape
TW,TH,RUN=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
KX=(31-x0,51-x0); KY=set(range(18-y0,31-y0))
# a) verticaal: rijen schrappen via een stuksgewijze afbeelding (zoals horizontaal): gezichtsrijen helling 1, overige
#    lijfrijen helling SBY, poten sy; per doelrij de dichtstbijzijnde bronrij (= gelijk verdeeld schrappen, geen menging).
SBY=float(sys.argv[7]) if len(sys.argv)>7 else 0.85
BY1=38-y0   # onderkant lijf (2x-arrayrij 37)
vseg=[(0,min(KY),SBY),(min(KY),max(KY)+1,1.0),(max(KY)+1,BY1,SBY),(BY1,H-1,None)]
vast=sum((q-p)*h for p,q,h in vseg if h); sy=(TH-1-vast)/(H-1-BY1)
vseg=[(p,q,h if h else sy) for p,q,h in vseg]
def hinv(tt):
    t=0.0
    for p,q,h in vseg:
        if tt<=t+(q-p)*h+1e-9: return p+(tt-t)/h
        t+=(q-p)*h
    return H-1
keep=[int(round(hinv(t))) for t in range(TH)]
rows=[r for r in range(H) if r not in keep]
o=o[keep]
# g: stuksgewijs lineair. Zones (2x-arraykolommen): gezicht KX helling 1; rest van het lijf (BX) helling SB; poten s.
SB=float(sys.argv[6]) if len(sys.argv)>6 else 0.0
BX=(27-x0,69-x0)
seg=[(0,BX[0],None),(BX[0],KX[0],SB),(KX[0],KX[1],1.0),(KX[1],BX[1],SB),(BX[1],W-1,None)]
vast=sum((b-a)*h for a,b,h in seg if h); vrij=sum(b-a for a,b,h in seg if not h)
s=(TW-1-vast)/vrij
seg=[(a,b,h if h else s) for a,b,h in seg]
if SB==0: seg=[(0,KX[0],s),(KX[0],KX[1],1.0),(KX[1],W-1,s)]; s=(TW-1-(KX[1]-KX[0]))/(W-1-(KX[1]-KX[0])); seg=[(0,KX[0],s),(KX[0],KX[1],1.0),(KX[1],W-1,s)]
kw=KX[1]-KX[0]
def g(x):
    t=0.0
    for a,b,h in seg:
        if x<=b: return t+(x-a)*h
        t+=(b-a)*h
    return t
def ginv(tt):
    t=0.0
    for a,b,h in seg:
        if tt<=t+(b-a)*h: return a+(tt-t)/h
        t+=(b-a)*h
    return W-1
H=o.shape[0]; out=np.full((H,TW),-1)
smal=[]
for y in range(H):
    r=o[y]; x=0
    while x<W:
        if r[x]<0: x+=1; continue
        e=x
        while e<W and r[e]>=0: e+=1
        if e-x<=RUN: smal.append((y,x,e))
        else:
            t0,t1=int(round(g(x))),int(round(g(e-1)))
            for t in range(t0,t1+1): out[y,t]=r[min(e-1,max(x,int(round(ginv(t)))))]
        x=e
MINW=int(sys.argv[4]) if len(sys.argv)>4 else 3; F=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
for y,x,e in smal:
    w=e-x; w2=min(w,max(MINW,int(round(w*F))))
    # randpixels (lijn/selout) blijven, uit het midden worden pixels geschrapt (gelijk verdeeld)
    if w2<w: keep=[0]+[int(round(1+(w-2)*(k+0.5)/(w2-2)-0.5)) for k in range(w2-2)]+[w-1] if w2>=2 else [w//2]
    else: keep=list(range(w))
    c=g((x+e-1)/2); t0=int(round(c-(w2-1)/2))
    for k,src in enumerate(keep):
        if 0<=t0+k<TW: out[y,t0+k]=o[y,x+src]
res=np.full((64,64),-1); res[64-H:,:]=out
np.save('kaal_lab.npy',res)
open('smal.txt','w').write('2x-figuur %dx%d; geschrapte rijen (figuurcoord.) %s\nhorizontaal: g helling 1 in kolommen %d-%d (gezicht), elders s=%.3f; runs <=%d px als onderdeel verschoven, breedte max(MINW, w*F) met randen behouden (%d runs)\n'%(W,H+len(rows),rows,KX[0],KX[1]-1,s,RUN,len(smal)))
print(open('smal.txt').read())
from PIL import Image
img=np.full((64,64,3),255,'uint8'); img[res>=0]=PAL[res[res>=0]]
Image.fromarray(img).save('kaal.png'); Image.fromarray(img).resize((512,512),Image.NEAREST).save('kaal_8x.png')
