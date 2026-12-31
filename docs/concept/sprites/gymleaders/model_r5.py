"""Ronde 5: Salvador en Siouxsie naar 64x64 met handgekozen paletten; Siouxsie r1b = ronde 1 met alleen losse fouten eruit. Uit de repo-root."""
import sys; sys.path.insert(0,'docs/concept/sprites/gymleaders'); sys.argv=['x','hiker']
import model_r4 as m, numpy as np
G=m.G; m.PAL=dict(salvador='000000 30303a e2a272 b27256 6e4032 fa8c2c d66014 ffffff f0ece4 cad0dc 8e9db0 5a648a 34aab2 1f7078'.split(),siouxsie='000000 1a1224 32283c 54486a 5c2a70 863c9c f4d4bc d8a084 966458 1a5c18 34a020 e03028 8c1a24 ffffff 8890a8'.split())
def maak(n,gat):
    P=m.PAL[n]; K=np.array([m.H(p) for p in P],float); a=np.array(m.Image.open(G+n+'/r5/gemini_front.jpg').convert('RGB')).astype(float); mk=m.z.figuur(m.z.raster(a,0,0,16,64,64)); f=np.zeros((64,64),int); fijn=0
    for y in range(64):
        for x in range(64):
            if mk[y,x]:
                c=a[y*16+2:y*16+14,x*16+2:x*16+14].reshape(-1,3); b=np.bincount(((c[:,None]-K)**2).sum(2).argmin(1),minlength=15); f[y,x]=b.argmax()+1; fijn+=b.max()<115
    for x,y in gat: print('gat',x,y,P[f[y,x]-1] if f[y,x] else 'al leeg'); f[y,x]=0
    m.schrijf(f,P,n+'/r5/front.png'); print(n,'px',int((f>0).sum()),'cellen met fijner detail',int(fijn),'kleuren',len(set(f[f>0])))
maak('salvador',[(50,20)]); maak('siouxsie',[])
I=m.Image.open(G+'siouxsie/r1/front.png'); A=np.array(I)
for x,y,v in((35,7,14),(32,14,9),(33,17,15),(33,18,4),(35,19,14),(15,26,8)): A[y,x]=v      # huid door de pony, mond, halsband zonder ring, losse pixel, Poké Ball
O=m.Image.fromarray(A); O.putpalette(I.getpalette()); O.save(G+'siouxsie/r1b/front.png',bits=4)
