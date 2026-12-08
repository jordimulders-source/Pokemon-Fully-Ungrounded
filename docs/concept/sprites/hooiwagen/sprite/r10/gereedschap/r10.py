# r10 = r9 met alleen andere VULKLEUREN binnen de onderpoten (rij >= 37), naar Gen 3 (Surskit/Ariados/Masquerain):
# masker en alle randpixels (selout links, lijn rechts/onder = elke pixel die aan transparant grenst) blijven exact.
# Binnenpixels effen: rood 2, aarde 8, bordeaux b, antraciet d (schaduw = de bestaande donkere lijn rechts, selout links). Overgang rood->aarde: een strakke grens met 1 trapje,
# afgeleid van waar de selout (links) en de lijn (rechts) van r9 omslaan. Voeten (onder de voetrij) ongewijzigd.
import numpy as np, os
from PIL import Image
from scipy import ndimage
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R9=np.load(os.path.join(D,'r9_idx.npy')); I=R9.copy()
PAL=[tuple(int(v) for v in p) for p in np.load(os.path.join(D,'../r3/palet.npy'))]
M=R9>0
def rand(y,x):
    return any(not(0<=y+dy<64 and 0<=x+dx<64) or not M[y+dy,x+dx] for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)))
lab,n=ndimage.label(M[37:],structure=np.ones((3,3)))
YB={9:56,17:55,24:55,39:56+3,46:55,52:56}   # beginkolom rij 37 -> voetrij (L1,L2,L3,L4,L5,L6)
VER_KL={11,12,13}
info=[]
for k in range(1,n+1):
    ys,xs=np.where(lab==k); ys=ys+37
    x37=xs[ys==37].min(); yb=YB[x37]; ver=bool(set(R9[ys,xs])&VER_KL)
    rows=range(37,yb+1)
    voet=[(y,x) for y,x in zip(ys,xs) if y>yb]
    segs={y:[x for x in range(64) if lab[y-37,x]==k] for y in rows}
    # omslagrij links (selout) en rechts (lijn) in r9
    if ver:
        yl=min(y for y in rows if R9[y,segs[y][0]]==13); yr=yl
    else:
        yl=min(y for y in rows if R9[y,segs[y][0]] in (8,9)); yr=min(y for y in rows if R9[y,segs[y][-1]]==10)
    ystep=min(yl,yr)
    tints=set()
    for y in rows:
        s=segs[y]; inn=[x for x in s if not rand(y,x)]
        for i,x in enumerate(inn):
            # aarde als de rij onder de grens ligt; in de traprij alleen de helft aan de kant die eerst omslaat
            if ver: aarde=y>=yl                       # verre poot: selout en vulling slaan samen om (rechte grens)
            elif y>=max(yl,yr): aarde=True
            elif y<ystep: aarde=False
            else: aarde=(x>=s[len(s)//2]) if yr<yl else (x<s[len(s)//2])   # trapje: de kant die eerst omslaat
            last=(i==len(inn)-1)
            if ver: c=13 if aarde else 11
            else:   c=8 if aarde else 2
            I[y,x]=c
        tints|={int(I[y,x]) for x in s}
    # voeten: binnenpixels effen (8 / antraciet d), schaduw 9 alleen naast de rechterlijn
    for y,x in voet:
        if rand(y,x): continue
        if ver: I[y,x]=13
        else: I[y,x]=8
        tints.add(int(I[y,x]))
    info.append((x37,ver,yl,yr,sorted(tints)))
for x37,ver,yl,yr,t in sorted(info): print('poot bij x%d ver=%s grens links rij %d rechts rij %d tinten (incl. rand) %s'%(x37,ver,yl,yr,t))
# bewijs
d=I!=R9
rp=np.array([[M[y,x] and rand(y,x) for x in range(64)] for y in range(64)])
print('masker gelijk:',((I>0)==M).all(),'| gewijzigde randpixels:',(d&rp).sum(),'| gewijzigd rij<=36:',d[:37].sum(),'| totaal gewijzigd:',d.sum(),'| kleuren',len(set(I[I>0].ravel())))
np.save(os.path.join(D,'sprite_idx.npy'),I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p_ in PAL for v in p_]; im.putpalette(flat+[0]*(768-len(flat)))
im.save(os.path.join(D,'sprite.png'),transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save(os.path.join(D,'sprite_8x.png'))
for y in range(37,64): print('%2d '%y+''.join('%x'%I[y,x] if I[y,x] else '.' for x in range(64)))
