# r2 stap 3: van de 2x-reductie (94x74) naar 64 breed, verhoudingen zoals het model (coördinator r2: lijf ±41-45 %,
# gezicht hooguit licht beschermd x1,2-1,3).
#  - Eén gelijke schaal voor de hele figuur (horizontaal s, verticaal sy), alleen de oogzone (2x-arraykolommen 33-48,
#    rijen 18-25 = natief kol. 68-96, rij 38-50) op A = s*1,25.
#  - Verticaal: per doelrij de dichtstbijzijnde bronrij (gelijk verdeeld schrappen, geen menging).
#  - Horizontaal per rij: smalle runs (<= RUN px, poten) als onderdeel verschoven (midden op g(midden)), breedte
#    max(3, round(w*WF)) met de randpixels behouden; brede runs (lijf, voeten) geschrapt (dichtstbijzijnde bronpixel).
import numpy as np, sys
o=np.load('red2_11.npy'); PAL=np.load('natief_pal.npy')
TW,TH,RUN,WF,BOOST=64,int(sys.argv[1]),5,float(sys.argv[2]),float(sys.argv[3])
ys,xs=np.where(o>=0); y0,x0=ys.min(),xs.min(); o=o[y0:ys.max()+1,x0:xs.max()+1]; H,W=o.shape
EX=(33-x0,49-x0); EY=(18-y0,26-y0)
def maak(a,b,n,tot):   # stuksgewijs lineair: zone [a,b) helling BOOST*s, rest s; totaal (n-1)->(tot-1)
    s=(tot-1)/((n-1-(b-a))+(b-a)*BOOST); seg=[(0,a,s),(a,b,s*BOOST),(b,n-1,s)]
    def f(x):
        t=0.0
        for p,q,h in seg:
            if x<=q: return t+(x-p)*h
            t+=(q-p)*h
        return t
    def finv(tt):
        t=0.0
        for p,q,h in seg:
            if tt<=t+(q-p)*h+1e-9: return p+(tt-t)/h
            t+=(q-p)*h
        return n-1
    return f,finv,s
hy,hyinv,sy=maak(EY[0],EY[1],H,TH)
keep=[int(round(hyinv(t))) for t in range(TH)]; o=o[keep]; H=TH
g,ginv,s=maak(EX[0],EX[1],W,TW)
out=np.full((H,TW),-1); smal=[]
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
for y,x,e in smal:
    w=e-x; w2=min(w,max(3,int(round(w*WF))))
    keepc=list(range(w)) if w2>=w else [0]+[int(round(1+(w-2)*(k+0.5)/(w2-2)-0.5)) for k in range(w2-2)]+[w-1]
    c=g((x+e-1)/2); t0=int(round(c-(w2-1)/2))
    for k,src in enumerate(keepc):
        if 0<=t0+k<TW: out[y,t0+k]=o[y,x+src]
res=np.full((64,64),-1); res[64-H:,:]=out
np.save('kaal_lab.npy',res)
np.save('afbeelding.npy',np.array([s,sy,EX[0],EX[1],EY[0],EY[1],x0,y0,64-H,BOOST]))
open('smal.txt','w').write('2x-figuur %dx%d -> 64x%d; s=%.3f sy=%.3f, oogzone (2x-kol %d-%d, rij %d-%d) x%.2f; geschrapte rijen %s; poten: runs<=%d verschoven, breedte max(3,w*%.2f)\n'%(W,len(keep)+0,H,s,sy,EX[0]+x0,EX[1]+x0-1,EY[0]+y0,EY[1]+y0-1,BOOST,[r for r in range(74) if r not in keep],RUN,WF))
print(open('smal.txt').read())
from PIL import Image
img=np.full((64,64,3),255,'uint8'); img[res>=0]=PAL[res[res>=0]]
Image.fromarray(img).save('kaal.png'); Image.fromarray(img).resize((512,512),Image.NEAREST).save('kaal_8x.png')
