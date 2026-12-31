"""Cosmo af = r3/front.png; alleen in het gezicht krijgen huidpixels die op roze of paars uitkwamen weer de dichtstbijzijnde huidkleur van het palet."""
import numpy as np
from PIL import Image
G='docs/concept/sprites/gymleaders/cosmo/'; I=Image.open(G+'r3/front.png'); A=np.array(I); P=np.array(I.getpalette()[:48]).reshape(16,3)
a=np.array(Image.open(G+'r3/gemini_front.jpg').convert('RGB')).astype(float)
warm=lambda c:c[0]>c[1]+20 and c[1]>c[2]+12
H=[k for k in range(1,16) if warm(P[k].astype(int))]; print('huidkleuren',[tuple(P[k]) for k in H])
for y in range(18,30):
    for x in range(24,40):
        c=np.median(a[y*16+4:y*16+12,x*16+4:x*16+12].reshape(-1,3),axis=0)
        if A[y,x] and warm(c) and A[y,x] not in H:
            k=min(H,key=lambda k:((P[k]-c)**2).sum()); print((x,y),'model',c,'was',P[A[y,x]],'wordt',P[k]); A[y,x]=k
O=Image.fromarray(A); O.putpalette(I.getpalette()); O.save(G+'af/cosmo.png',**({'transparency':I.info['transparency']} if 'transparency' in I.info else {}))
