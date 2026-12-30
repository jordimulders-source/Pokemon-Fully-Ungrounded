# Stap 3: exacte 2x-reductie van het natieve raster met regels. Elke spritepixel = een bestaande modelkleur (label) uit zijn
# eigen 2x2-blok. Regels per blok:
#  - <=1 figuurpixel -> achtergrond; >=2 -> figuur (buitenlijn blijft dicht)
#  - meeste pixels per groep (Z zwart, A oranjelijn, N lijf, O oranje, W blauw-wit) wint
#  - gelijkspel: blauw-wit/oranje (spiraal, banden, ogen) wint; anders de groep die in de 6x6-buurt het ZELDZAAMST is
#    (dunne vorm boven groot vlak: lijn)
#  - 1 zwarte pixel tussen lijf/scherf-pixels wint als de lijn buiten het blok aan twee kanten doorloopt (lijn breekt anders)
#  - binnen de winnende groep: meest voorkomend label, gelijk -> donkerste
#  - halfl: gemiddelde modelhelderheid van de pixels van de winnende groep in het blok (meting voor de toon in stap 5)
# Gebruik: python3 half.py oy ox  -> half_<oy><ox>.npy (labels) + groep
import numpy as np, sys
N=np.load('natief_v.npy'); G=np.load('groep.npy'); PAL=np.load('natief_pal.npy'); lum=PAL@np.array([.299,.587,.114])
H,W=N.shape
from scipy import ndimage
STUK=ndimage.label(G!='.',structure=np.ones((3,3)))[0]   # losse stukken van het model (lijf + losse scherven)
def reduceer(oy,ox):
    h,w=(H-oy)//2,(W-ox)//2; o=np.full((h,w),-1); og=np.full((h,w),'.',dtype='<U1'); os_=np.zeros((h,w),int); ol=np.zeros((h,w))
    for j in range(h):
        for i in range(w):
            Y,X=oy+2*j,ox+2*i; b=N[Y:Y+2,X:X+2].ravel(); g=G[Y:Y+2,X:X+2].ravel()
            f=b>=0
            if f.sum()<=1: continue
            cnt={k:(g==k).sum() for k in 'ZANOW' if (g==k).sum()>0}
            nb=G[max(Y-2,0):Y+4,max(X-2,0):X+4]
            best=max(cnt,key=lambda k:(cnt[k],k in 'WO',-(nb==k).sum()))
            if cnt.get('Z',0)==1 and best=='N':
                yy,xx=[(Y+d//2,X+d%2) for d in range(4) if g[d]=='Z'][0]
                bu=[(yy+dy,xx+dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and not(Y<=yy+dy<Y+2 and X<=xx+dx<X+2)
                    and 0<=yy+dy<H and 0<=xx+dx<W and G[yy+dy,xx+dx]=='Z']
                if any(abs(p[0]-q[0])>1 or abs(p[1]-q[1])>1 for p in bu for q in bu): best='Z'
            kk=[k for k,gg in zip(b,g) if gg==best]
            o[j,i]=max(set(kk),key=lambda k:(kk.count(k),-lum[k])); og[j,i]=best; ol[j,i]=np.mean([lum[k] for k in kk])
            st=[v for v in STUK[Y:Y+2,X:X+2].ravel() if v>0]; os_[j,i]=max(set(st),key=st.count)
    return o,og,os_,ol
if __name__=='__main__':
    oy,ox=int(sys.argv[1]),int(sys.argv[2]); o,og,os_,ol=reduceer(oy,ox)
    np.save('half_%d%d.npy'%(oy,ox),o); np.save('halfg_%d%d.npy'%(oy,ox),og); np.save('halfs_%d%d.npy'%(oy,ox),os_); np.save('halfl_%d%d.npy'%(oy,ox),ol)
    ys,xs=np.where(o>=0); print(oy,ox,'figuur',xs.max()-xs.min()+1,'x',ys.max()-ys.min()+1)
