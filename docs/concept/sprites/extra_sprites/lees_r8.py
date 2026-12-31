#!/usr/bin/env python3
"""Ronde 8: de vier beelden met weinig detail. Het raster is bekend (het doek van de bijlage), dus per vakje de mediaan van het midden; bijna gelijke tinten samen; wit doorzichtig (ook ingesloten wit van 5 vakjes of meer)."""
import numpy as np
from PIL import Image
N={'batango_hangt_r4':40,'slakoth_hangt_r3':32,'smeargle_schildert_r3':32,'flamigo_vliegt_r3':48}
def lees(n,g):
    a=np.array(Image.open(f'r8_bron/{n}.jpg').convert('RGB')).astype(int); k=a.shape[0]/g; c=np.zeros((g,g,3),int); ruis=0
    for y in range(g):
        for x in range(g):
            v=a[int(y*k+k*.25):int(y*k+k*.75),int(x*k+k*.25):int(x*k+k*.75)].reshape(-1,3); c[y,x]=np.median(v,0); ruis=max(ruis,v.std(0).max())
    u,t=np.unique(c.reshape(-1,3),axis=0,return_counts=True); P=[]
    for i in np.argsort(-t):
        if all(abs(u[i]-p).max()>14 for p in P): P.append(u[i])
    P=np.array(P); idx=((c[:,:,None]-P[None,None])**2).sum(-1).argmin(-1); q=P[idx]; wit=q.min(-1)>=248; weg=np.zeros_like(wit); gez=np.zeros_like(wit)
    for y,x in zip(*np.nonzero(wit)):
        if gez[y,x]: continue
        st,L=[(y,x)],[]; gez[y,x]=1
        while st:
            b,d=st.pop(); L.append((b,d))
            for r,s in((b+1,d),(b-1,d),(b,d+1),(b,d-1)):
                if 0<=r<g and 0<=s<g and wit[r,s] and not gez[r,s]: gez[r,s]=1; st.append((r,s))
        if len(L)>=(5 if 'batango' not in n else 60):
            for b,d in L: weg[b,d]=1
    im=Image.fromarray(np.dstack([q,np.where(weg,0,255)]).astype('uint8')); im=im.crop(im.getbbox()); im.save(f'r8/{n}.png')
    print(n,im.size,'ruis %.0f'%ruis,sorted(((int((np.array(im)[...,:3]==p).all(-1)[np.array(im)[...,3]>0].sum()) if 0 else int(((np.array(im)[...,:3]==p).all(-1)&(np.array(im)[...,3]>0)).sum())),tuple(int(v) for v in p)) for p in P)[::-1]); return im
if __name__=='__main__':
    from vel_r6 import ow,sp; from r7.bijlagen import ow as OW
    B={n:lees(n,g) for n,g in N.items()}
    from collections import Counter
    E={'slakoth':[4,0],'smeargle':[2,4],'flamigo':[4],'noibat':[0]}
    K=8; V=Image.new('RGB',(130*K,4*38*K),(150,170,140))
    for r,(n,im) in enumerate(B.items()):
        s=n.split('_')[0]; x=2; e=s if s in E else 'noibat'; L=[sp,im]+[OW(e,i) for i in E[e]]; print(e,[(k,c[:3]) for c,k in Counter(p for p in OW(e,E[e][0]).get_flattened_data() if p[3]).most_common()])
        for i in L: i=i.crop(i.getbbox()); q=i.resize((i.width*K,i.height*K),0); V.paste(q,(x*K,(r*38+36)*K-q.height),q); x+=i.width+4
    V.save('/tmp/claude-0/s/155314707731/scratchpad/r8.png')
