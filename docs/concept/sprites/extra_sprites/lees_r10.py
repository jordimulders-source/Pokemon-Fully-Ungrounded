#!/usr/bin/env python3
"""Ronde 10: de zes praalwagens van de Bug-gym op echte pixels, op een rij naast de speler. Ingesloten wit tussen de spaken wordt doorzichtig (onder de naaf)."""
import sys; sys.dont_write_bytecode=True
import numpy as np, raster
from PIL import Image
from vel_r6 import sp
N=('ledyba','caterpie','yanma','lanymph','heracross','volcarona'); B={}
if __name__=='__main__':
    for n in N:
        try: g,i=raster.lees(f'r10_bron/wagen_{n}.jpg',k=24)
        except Exception as e: print(n,e); continue
        g=g.crop(g.getbbox()); g.save(f'r10/wagen_{n}.png'); B[n]=g; print(n,i,g.size,len(set(p for p in g.get_flattened_data() if p[3])))
    for n in ('zaal','stoet'):
        a=np.asarray(Image.open(f'r10_bron/{n}.jpg').convert('RGB')).astype(int); P=np.arange(2.2,12,.005); R=[]
        for ax in (1,0):
            d=np.abs(np.diff(a,axis=ax)).sum(2).sum(1-ax).astype(float); d=np.minimum(d,np.quantile(d,.985)*1.5); t=np.arange(1,len(d)+1); m=np.array([abs((d*np.exp(2j*np.pi*t/p)).sum()) for p in P])/d.sum(); o=np.argsort(-m); b=[]
            for i in o[:900]:
                if all(abs(P[i]-q[0])>.1 for q in b): b.append((round(float(P[i]),2),round(float(m[i]),2)))
            R.append(b[:4])
        print(n,a.shape,R)
    K=2; W=sum(g.width+6 for g in B.values())+20; H=max(g.height for g in B.values())+6; V=Image.new('RGB',(W*K,H*K),(150,170,140)); x=2
    for i in [sp.convert('RGBA')]+list(B.values()): q=i.resize((i.width*K,i.height*K),0); V.paste(q,(x*K,(H-3)*K-q.height),q); x+=i.width+6
    V.save('r10/vel.png')
