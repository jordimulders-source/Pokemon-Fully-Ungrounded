# ek3: vormen uit het model als vloeiende pixellijnen (Jordi: "De vormen in het model zijn leidend").
# Basis ek2b.
# Kop: omtrek gemeten op de gladgemaakte modelomtrek via de ek2b-kopfit (s0=10.3, k=1.1, dy +0.2, dx -0.2; kopcov.py),
#      als schone boog per rij vastgelegd in KOP_RIJEN (stappen naar buiten afnemend, geen hoekjes); tinten per pixel uit het model.
# Scherven: modelscherf (omtrek glad, SIG) op 64-maat (S=12.4 = maat van het lijf) om het zwaartepunt van de ek2b-scherf gerasterd;
#      raakt hij een ander stuk, dan kleinste verschuiving (stap 0,25 px, max 1,5) of iets kleiner (SF 1,0 -> 0,8).
# Tinten: mediaan modelhelderheid per pixel -> paletstap (zoals ek2); lijnen DC in afwerk.py.
import os, json, numpy as np; from PIL import Image; from scipy import ndimage
SIG=3.0; S0=float(os.environ.get('S','12.4'))
src=Image.open('../ek2b.png'); e2=np.array(src)
M=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float)
L=0.299*M[...,0]+0.587*M[...,1]+0.114*M[...,2]; fg=M.min(2)<225
oranje=fg&(M[...,0]>M[...,2]+40)&(L>60)
lab,n=ndimage.label(e2>0,structure=np.ones((3,3)))
labm,nm=ndimage.label(fg,structure=np.ones((3,3)))
big=[i for i in range(1,nm+1) if (labm==i).sum()>200]
BODY=lab[40,30]
OR={6,7,8,9,11,12}; BEVROREN=np.isin(e2,list(OR))
def tone(m): return 1 if m<22 else 2 if m<47 else 3 if m<75 else 4 if m<120 else 5
a=e2.copy(); uu=(np.arange(8)+.5)/8
# ---------- kop
KOP_RIJEN={15:(17,21),16:(15,23),17:(14,25),18:(13,26),19:(12,27),20:(12,28),21:(11,28),22:(11,28),23:(11,28),
           24:(11,22),25:(11,22),26:(11,22),27:(12,20),28:(12,18),29:(14,16)}
R=np.zeros((64,64),bool)       # kopgebied dat opnieuw gezet wordt (nek/banden en oranje blijven)
for y in range(13,30):
    xmax={21:28,22:28,23:28}.get(y,22 if y>=24 else 30)
    R[y,9:xmax+1]=True
R&=(lab==BODY)|(e2==0)
R&=~BEVROREN
KOP=np.zeros((64,64),bool)
for y,(x0,x1) in KOP_RIJEN.items(): KOP[y,x0:x1+1]=True
s0,ox,oy=10.3,235,259; k=1.1; sdy,sdx=0.2,-0.2
OOG=[(22,19),(23,18),(23,19),(24,17),(24,18),(24,19)]
ey,ex=np.mean([p[0] for p in OOG])+.5, np.mean([p[1] for p in OOG])+.5
mey,mex=oy+(ey-16)*s0, ox+(ex-10)*s0; s=s0/k
kt=np.zeros((64,64),int)
for y in range(13,30):
    for x in range(9,31):
        w=(slice(int(round(mey+(y+sdy-ey)*s)),int(round(mey+(y+1+sdy-ey)*s))),slice(int(round(mex+(x+sdx-ex)*s)),int(round(mex+(x+1+sdx-ex)*s))))
        f=fg[w]&~oranje[w]; kt[y,x]=tone(np.median(L[w][f])) if f.sum()>=3 else 2
a[R]=0; a[R&KOP]=kt[R&KOP]
ZONE=R.copy()
# ---------- scherven
SMS={j:ndimage.gaussian_filter((labm==j).astype(float),SIG)>0.5 for j in big}
def raster(i,j,S,cs):
    mk=labm==j; cm=np.array(ndimage.center_of_mass(mk)); sm=SMS[j]
    ys,xs=np.where(lab==i); y0,y1,x0,x1=ys.min()-6,ys.max()+7,xs.min()-6,xs.max()+7
    tn={}
    for y in range(max(0,y0),min(64,y1)):
        for x in range(max(0,x0),min(64,x1)):
            my=np.clip(np.round(cm[0]+(y+uu[:,None]-cs[0])*S).astype(int),0,1023); mx=np.clip(np.round(cm[1]+(x+uu[None,:]-cs[1])*S).astype(int),0,1023)
            if sm[my,mx].mean()>=0.5:
                w=(slice(int(cm[0]+(y-cs[0])*S),int(cm[0]+(y+1-cs[0])*S)),slice(int(cm[1]+(x-cs[1])*S),int(cm[1]+(x+1-cs[1])*S)))
                f=mk[w]; tn[(y,x)]=tone(np.median(L[w][f])) if f.sum()>=3 else 2
    return tn
for i in range(1,n+1):
    if i!=BODY: a[lab==i]=0
# vorm = vlieger uit kite_hand.json (hoekpunten A-C-B-D gemeten op de modelscherf door kite.py, op pixelmiddens gezet;
# rechte randen geven gelijkmatige pixelstappen); tint per pixel uit het model op dezelfde afbeelding (S, cs uit kite.py)
from kiteras import poly_mask
KH=json.load(open('kite_hand.json')); KM=json.load(open('kite.json')); KZ=json.load(open('scherf_keuze.json'))
nieuw={}
for si,v in KH.items():
    i=int(si); j=big[i-1]; mk=labm==j; cm=np.array(ndimage.center_of_mass(mk))
    cs=np.array(ndimage.center_of_mass(lab==i))+.5+[KZ[si]['dy'],KZ[si]['dx']]
    m=poly_mask([v[c] for c in 'ACBD'],v.get('d',0.3))
    if 'px' in v:
        m[:]=False
        for y,x in v['px']: m[y,x]=True
    for y,x in v.get('weg',[]): m[y,x]=False
    for y,x in v.get('erbij',[]): m[y,x]=True
    tn={}
    for y,x in zip(*np.where(m)):
        # terug naar de onverschaalde vlieger (tf: midden, f, verschuiving), dan naar het model
        ky,kx,kf,kdy,kdx=v['tf']; p0y=ky+(y+.5-kdy-ky)/kf; p0x=kx+(x+.5-kdx-kx)/kf; h=S0/kf/2
        my=cm[0]+(p0y-cs[0])*S0; mx=cm[1]+(p0x-cs[1])*S0
        w=(slice(int(my-h),int(my+h)),slice(int(mx-h),int(mx+h)))
        f=mk[w]; tn[(y,x)]=tone(np.median(L[w][f])) if f.sum()>=3 else 2
    nieuw[i]=tn
SH=np.zeros((64,64),int)
for i,tn in nieuw.items():
    for p,t in tn.items(): a[p]=t; SH[p]=i
np.save('scherf_lab.npy',SH); np.save('ek3_raw.npy',a); np.save('zone.npy',ZONE)
print('stukken',ndimage.label(a>0,structure=np.ones((3,3)))[1])
# contact tussen stukken melden
own=SH.copy(); own[(SH==0)&(a>0)]=99
for y,x in zip(*np.where(own>0)):
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            yy,xx=y+dy,x+dx
            if 0<=yy<64 and 0<=xx<64 and own[yy,xx] and own[yy,xx]!=own[y,x] and own[y,x]<own[yy,xx]: print('contact',own[y,x],(y,x),own[yy,xx],(yy,xx))
