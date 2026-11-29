# meet per modelscherf: punten (uiteinden langs de lengteas) en breedste punt aan elke kant -> vlieger (4 hoekpunten), op 64-maat
import json,numpy as np; from PIL import Image; from scipy import ndimage
M=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float); fg=M.min(2)<225
labm,nm=ndimage.label(fg,structure=np.ones((3,3))); big=[i for i in range(1,nm+1) if (labm==i).sum()>200]
e2=np.array(Image.open('../ek2b.png')); lab,n=ndimage.label(e2>0,structure=np.ones((3,3)))
K=json.load(open('scherf_keuze.json'))
S=12.4; out={}
for i in range(1,n+1):
    if i==lab[40,30]: continue
    m=labm==big[i-1]; ys,xs=np.where(m); P=np.c_[ys,xs].astype(float); c=P.mean(0)
    w,v=np.linalg.eigh(np.cov((P-c).T)); u=v[:,1]; p=v[:,0]
    t=(P-c)@u; q=(P-c)@p
    A=P[t.argmin()]; B=P[t.argmax()]
    # zijpunten: breedste punt boven/onder, op één gezamenlijke plek langs de as (gemiddelde), zodat beide randen recht van punt naar zijpunt lopen
    tm=(t[q.argmax()]+t[q.argmin()])/2; Pm=c+tm*u
    C=Pm+q.max()*p; D=Pm+q.min()*p
    cs=np.array(ndimage.center_of_mass(lab==i))+.5+[K[str(i)]['dy'],K[str(i)]['dx']]
    f=lambda X: ((X-c)/S+cs).tolist()
    out[i]=dict(A=f(A),C=f(C),B=f(B),D=f(D))
    print(i,[[round(v,1) for v in out[i][k]] for k in 'ACBD'])
json.dump(out,open('kite.json','w'),indent=0)
