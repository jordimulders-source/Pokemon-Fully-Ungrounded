"""Overworldplaat van Gemini (48x32 vakken) -> 48x32 palet-PNG. omzet.py <bron> <doel> [x,y,n: oog in kolom x vanaf rij y n lager]"""
import sys, collections, numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); s=a.shape[1]/48; vuil=[]
g=np.zeros((32,48,3),int)
for y in range(32):
    for x in range(48):
        b=a[int(y*s+s*.2):int(y*s+s*.8),int(x*s+s*.2):int(x*s+s*.8)].reshape(-1,3); c=np.median(b,axis=0)
        # half vak: de donkerste kleur die minstens 35% van het vak vult (anders vallen de ringen weg), nooit een mengkleur
        t=collections.Counter(map(tuple,b//40)); k=min((q for q,n in t.items() if n>=.35*len(b)),key=sum,default=t.most_common(1)[0][0])
        c=np.median(b[(b//40==k).all(1)],axis=0)
        if b.std(axis=0).max()>20: vuil.append((x,y))
        g[y,x]=c
m=np.abs(g-g[0,0]).max(2)>45; print('raster',s,'halve vakken',vuil)
gr=[]; 
for c,n in collections.Counter(map(tuple,g[m])).most_common():
    for q in gr:
        if max(abs(c[i]-q[0][i]) for i in range(3))<=16: q[1].add(c); q[2]+=n; break
    else: gr.append([c,{c},n])
print('kleuren',[(tuple(map(int,q[0])),q[2]) for q in gr]); assert len(gr)<=15
rep={c:i+1 for i,q in enumerate(gr) for c in q[1]}
o=np.zeros((32,48),'uint8')
for y,x in zip(*np.where(m)): o[y,x]=rep[tuple(g[y,x])]
if len(sys.argv)>3:
    x,y,n=map(int,sys.argv[3].split(',')); oog=o[y:y+2,x].copy(); o[y:y+2,x]=o[y-1,x]; o[y+n:y+n+2,x]=oog
im=Image.fromarray(o,'P'); im.putpalette(([152,208,160]+[min(255,round(v/8)*8) for q in gr for v in q[0]]+[0]*768)[:768]); im.save(sys.argv[2],transparency=0)
for v,t in enumerate(('voor','achter','opzij')):
    y,x=np.where(o[:,v*16:v*16+16]); print(t,'hoog',np.ptp(y)+1,'breed',np.ptp(x)+1,'rijen',y.min(),y.max())
for r in o[10:31]: print(''.join('.' if v==0 else '%X'%v for v in r))
