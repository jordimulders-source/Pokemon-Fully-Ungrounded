"""Gemini-rug (raster 8 px, vak 61x61) -> 64x256 in gamevolgorde. Alleen uitlezen; wit buiten de omlijning = doorzichtig.
omzet.py <naam>   Kleuren: grijzen van het front. Bij laten_vallen wordt alles behalve de arm rechts gelijkgemaakt aan vak 4 (stil)."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
D='docs/concept/sprites/dada_team/'; n=sys.argv[1]
a=np.asarray(Image.open(D+f'rug/gemini_{n}_r1.png').convert('L')).astype(int)
f=Image.open(D+'af/zwartwit_front.png'); P=f.getpalette()[:48]; U=sorted(set(np.array(f).flatten())-{0})
G=np.array([P[3*i] for i in U]); print('grijzen front',dict(zip(U,G.tolist())))
r=np.zeros((128,128),int); vuil=0
for y in range(128):
    for x in range(128):
        b=a[y*8+1:y*8+7,x*8+1:x*8+7]; m=int(np.median(b)); vuil+=(np.abs(b-m)>30).mean()>.25; r[y,x]=U[int(np.abs(G-m).argmin())]
print('onzuivere vakjes',vuil,'van',128*128)
F=[]; GAT={'achterstevoren':[(11,47),(8,47),(18,48),(41,48)],'laten_vallen':[(11,45),(34,50)]}[n]
for y,x in ((2,2),(2,65),(65,2),(65,65)):
    o=np.zeros((64,64),int); q=r[y:y+61,x:x+61].copy(); wit=U[int(G.argmax())]
    l,_=nd.label(q==wit); rand=(set(l[0])|set(l[:,0])|set(l[:,-1]))-{0}; q[np.isin(l,list(rand))]=0
    # wit onderaan tussen arm en romp: los aangewezen gaten
    l,m=nd.label(q==wit); print('witte vlakken onderrand',[(int(np.where(l==k)[1].min()),int(np.where(l==k)[0].min()),int((l==k).sum())) for k in range(1,m+1) if (l[-1]==k).any()])
    for k in range(1,m+1):   # gat tussen arm en romp
        c=np.where(l==k)
        if (l[-1]==k).any() and (int(c[1].min()),int(c[0].min())) in GAT: q[l==k]=0
    o[3:,1:62]=q; F.append(o)
if n=='laten_vallen':
    for k in range(3): print('vak',k+1,'verschil met stil buiten arm',int((F[k][:,:36]!=F[3][:,:36]).sum()),'hoofd rechts',int((F[k][:36,36:]!=F[3][:36,36:]).sum()))
    for k in range(3): F[k][:,:36]=F[3][:,:36]; F[k][:35,36:]=F[3][:35,36:]
if n=='achterstevoren':   # lijf op een vaste plek (stip van de ringen)
    for k,d in enumerate((0,0,3,-2)):
        rand=F[k][:,-d:] if d>0 else F[k][:,:-d]; assert d==0 or not (rand>0).any(),k
        F[k]=np.roll(F[k],d,1)
i=Image.fromarray(np.vstack(F).astype('uint8'),'P'); i.putpalette((P+[0]*768)[:768]); i.save(D+f'rug/{n}_64.png',transparency=0)
for k,o in enumerate(F): y,x=np.where(o>0); print('vak',k+1,'x',x.min(),x.max(),'y',y.min(),y.max(),'kleuren',len(set(o.flatten()))-1)
