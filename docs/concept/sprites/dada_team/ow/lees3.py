"""Overworldplaat -> indexraster 32x48 + palet. Halve vakken: meest voorkomende kleur, tenzij een kleur uit VOOR >= 35% vult."""
import collections, numpy as np
from PIL import Image
def lees(pad, voor=(), tol=26):
    a=np.asarray(Image.open(pad).convert('RGB')).astype(int); s=a.shape[1]/48; bg=a[3,3]
    vlak=a.reshape(-1,3); fijn=a[6::13,6::13].reshape(-1,3); gr=[]
    for c,n in collections.Counter(map(tuple,(fijn//6*6+3))).most_common():
        if max(abs(np.array(c)-bg))<=30: continue
        for q in gr:
            if max(abs(np.array(c)-q[0]))<=tol: q[1]+=n; break
        else: gr.append([np.array(c),n])
    gr=[q for q in gr if q[1]>=3]; P=np.array([bg]+[q[0] for q in gr]); o=np.zeros((32,48),int); half=0
    for y in range(32):
        for x in range(48):
            b=a[int(y*s)+3:int((y+1)*s)-3:4,int(x*s)+3:int((x+1)*s)-3:4].reshape(-1,3)
            t=collections.Counter(((b[:,None]-P[None])**2).sum(2).argmin(1).tolist()); n=len(b); half+=t.most_common(1)[0][1]<.8*n
            k=[v for v in voor if t[v]>=.35*n]; o[y,x]=k[0] if k else t.most_common(1)[0][0]
    return o,P,half
if __name__=='__main__':
    import sys
    for n in ('roodgeel','witzwart','blauwroze'):
        o,P,h=lees(f'docs/concept/sprites/dada_team/ow/gemini_{n}_r1.png'); print('==',n,'halve vakken',h); print({i:tuple(map(int,c)) for i,c in enumerate(P)})
        for y in range(4,31):
            if o[y].any(): print('%2d '%y+' '.join(''.join('.' if v==0 else '%X'%v for v in o[y,k*16:k*16+16]) for k in range(3)))
