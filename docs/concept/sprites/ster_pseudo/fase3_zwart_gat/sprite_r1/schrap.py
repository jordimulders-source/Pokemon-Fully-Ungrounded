# Stap 4: 78x69 -> 62x56 (aspect gelijk, 64-maat met 1 px marge) door hele rijen en kolommen te SCHRAPPEN die het meest op
# hun buur lijken (Gengas-methode). Niets wordt gemiddeld of getekend: elke overgebleven pixel is een pixel uit stap 3.
# Kop telt half mee (krimpt minder). Beschermd (nooit geschrapt): de twee ogen (natief y 63-68, x 48-51 en 59-66) en het hart van de kern (natief y 98-104,
# x 87-93). Uiteinden (2 aan elke kant) nooit.
# Gebruik: python3 schrap.py oy ox  -> kaal_<oy><ox>_{lab,grp,stuk}.npy (64x64)
import numpy as np, sys
oy,ox=int(sys.argv[1]),int(sys.argv[2]); T='%d%d'%(oy,ox)
o=np.load('half_%s.npy'%T); og=np.load('halfg_%s.npy'%T); os_=np.load('halfs_%s.npy'%T); ol=np.load('halfl_%s.npy'%T); PAL=np.load('natief_pal.npy')
ys,xs=np.where(o>=0); Y0,X0=ys.min(),xs.min()
o=o[Y0:ys.max()+1,X0:xs.max()+1]; og=og[Y0:ys.max()+1,X0:xs.max()+1]; os_=os_[Y0:ys.max()+1,X0:xs.max()+1]; ol=ol[Y0:ys.max()+1,X0:xs.max()+1]; H,W=o.shape
def h(nat,off,O): return (nat-off)//2-O   # natief -> figuurcoordinaat
KY=set(range(h(63,oy,Y0),h(68,oy,Y0)+1))|set(range(h(98,oy,Y0),h(104,oy,Y0)+1))
KX=set(range(h(48,ox,X0),h(51,ox,X0)+1))|set(range(h(59,ox,X0),h(66,ox,X0)+1))|set(range(h(87,ox,X0),h(93,ox,X0)+1))
rgb=np.where(o[...,None]>=0,PAL[np.maximum(o,0)],400).astype(int)
def kies(A,n,verboden,kop,R=2,KOPW=0.5):
    # Doelplekken verdeeld volgens een gewicht per rij/kolom: overal 1, in de kop KOPW (de kop krimpt minder, zoals de
    # beschermde kop bij Hanan Pacha, maar niet helemaal niet), beschermd 0. Per doelplek de goedkoopste rij/kolom binnen
    # +-R (die het meest op zijn buur lijkt); nooit twee naast elkaar.
    cost=[np.abs(A[i]-A[i+1]).sum() for i in range(len(A)-1)]
    w=np.array([0 if (i in verboden or i+1 in verboden or i<2 or i>len(A)-4) else (KOPW if i in kop else 1.0) for i in range(len(A)-1)])
    cdf=np.cumsum(w)/w.sum(); gek=[]
    for q in (np.arange(n)+0.5)/n:
        t=int(np.searchsorted(cdf,q))
        for RR in (R,R+2,R+4):
            c=[i for i in range(t-RR,t+RR+1) if 0<=i<len(w) and w[i]>0 and all(abs(i-j)>=2 for j in gek)]
            if c: break
        gek.append(min(c,key=lambda i:cost[i]))
    return sorted(gek)
TW,TH=62,56
KOPY=set(range(h(51,oy,Y0),h(78,oy,Y0)+1)); KOPX=set(range(h(49,ox,X0),h(80,ox,X0)+1))   # kop (natief y 51-78, x 49-80)
rows=kies(rgb,H-TH,KY,KOPY); cols=kies(rgb.transpose(1,0,2),W-TW,KX,KOPX)
assert len(rows)==H-TH and len(cols)==W-TW,(len(rows),len(cols))
d=lambda a:np.delete(np.delete(a,rows,0),cols,1)
b,bg,bs,bl=d(o),d(og),d(os_),d(ol)
out=np.full((64,64),-1); grp=np.full((64,64),'.',dtype='<U1'); stuk=np.zeros((64,64),int); lumk=np.zeros((64,64))
hh,ww=b.shape; y0=63-hh; x0=(64-ww)//2
out[y0:y0+hh,x0:x0+ww]=b; grp[y0:y0+hh,x0:x0+ww]=bg; stuk[y0:y0+hh,x0:x0+ww]=bs; lumk[y0:y0+hh,x0:x0+ww]=bl
np.save('kaal_%s_lab.npy'%T,out); np.save('kaal_%s_grp.npy'%T,grp); np.save('kaal_%s_stuk.npy'%T,stuk); np.save('kaal_%s_lum.npy'%T,lumk)
open('schrap_%s.txt'%T,'w').write('figuur %dx%d -> %dx%d\nrijen %s\nkolommen %s\n(figuurcoordinaten na 2x)\n'%(W,H,ww,hh,rows,cols))
print(T,'rijen',rows,'kolommen',cols,'->',b.shape)
