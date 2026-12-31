"""Leest de Gemini-modellen van ronde 2 (kaders van 16x32) uit naar een index-raster. Uit de repo-root."""
import numpy as np, sys
from PIL import Image
D='docs/concept/sprites/protagonist/ow/'
for k in (sys.argv[1:] or ('alien','v2','m4','v3','v4')):
    a=np.array(Image.open(D+f'gemini/{k}_r2.jpg').convert('RGB')).astype(int); H,W,_=a.shape
    # kaders: lichtgrijze verticale lijnen
    grijs=(abs(a-190).max(2)<25); kol=np.nonzero(grijs[:H//4].mean(0)>.5)[0]; rij=np.nonzero(grijs[:,:].mean(1)>.5)[0]
    g=[]; [g.append([x]) if not g or x-g[-1][-1]>3 else g[-1].append(x) for x in kol]; X=[np.mean(q) for q in g]; Y=(rij.min(),rij.max()); print(k,a.shape,[round(x) for x in X],Y)
    R=np.zeros((32,48,3))
    for f in range(3):
        x0,x1=X[2*f],X[2*f+1]; cx=(x1-x0)/16; cy=(Y[1]-Y[0])/32
        for y in range(32):
            for x in range(16):
                px=a[int(Y[0]+(y+.3)*cy):int(Y[0]+(y+.7)*cy),int(x0+(x+.3)*cx):int(x0+(x+.7)*cx)].reshape(-1,3); R[y,f*16+x]=np.median(px,0)
    np.save(D+f'{k}_r2_raster.npy',R.astype('uint8'))
    leeg=R.min(2)>238
    # wit in de figuur: alleen achtergrond die met de rand verbonden is, is leeg
    B=np.zeros((32,48),bool)
    for f in range(3):
        L=leeg[:,f*16:f*16+16]; s=[(0,x) for x in range(16)]; z=np.zeros((32,16),bool)
        while s:
            y,x=s.pop()
            if 0<=y<32 and 0<=x<16 and L[y,x] and not z[y,x]: z[y,x]=1; s+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
        B[:,f*16:f*16+16]=z
    P=R[~B]; n=len(P); C=[P[0]]
    for _ in range(14): C.append(P[np.argmax(np.min([((P-c)**2).sum(1) for c in C],0))])
    C=np.array(C,float)
    for _ in range(30):
        l=np.argmin([((P-c)**2).sum(1) for c in C],0); C=np.array([P[l==j].mean(0) if (l==j).any() else C[j] for j in range(15)])
    o=np.argsort(-C.sum(1)); inv=np.argsort(o); I=np.zeros((32,48),'uint8'); I[~B]=inv[l]+1; C=C[o].round().astype('uint8')
    i=Image.fromarray(I,'P'); i.putpalette([115,197,164]+C.flatten().tolist()); i.save(D+f'{k}_stil_r2.png',bits=4)
    print(' '.join('%x=%02x%02x%02x(%d)'%(j+1,*C[j],(I==j+1).sum()) for j in range(15)))
    for y in range(32):
        if I[y].any(): print(y,'  '.join(''.join('.' if v==0 else '%x'%v for v in I[y,f*16:f*16+16]) for f in range(3)))
