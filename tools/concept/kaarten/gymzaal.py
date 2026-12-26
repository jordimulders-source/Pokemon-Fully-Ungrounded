"""Binnenkant van een gym met tegels die tijdens het spel van stand wisselen.
Een zaal wordt in meerdere standen onder elkaar getekend en in één keer omgezet naar tegels (gba.py). De kaart zelf gebruikt stand 0; de andere standen
leveren alleen de metatile-nummers op voor `setmetatile`. Elke wisselende cel hoort bij een groep (bijv. één stop): zie `Zaal.eigenaar`.
Uitvoer in <uit>/: tegels, paletten, metatiles, map + zaal.json (W, H, dicht, warps, wissels per groep en stand). Voorbeeld: zandloper.py. In de ROM: tools/grounded/maptools/gymzalen.py."""
import json
from gyms import *
import gba
from spel import MBN
class Zaal:
    def __init__(s,W,H,standen,naam):
        s.W,s.H,s.n,s.naam=W,H,standen,naam; s.g=[C(W*P,H*P) for _ in range(standen)]; s.b=[C(W*P,H*P) for _ in range(standen)]
        s.dicht=np.ones((standen,H,W),bool); s.gedrag=np.zeros((H,W),int); s.eigenaar=np.full((H,W),-1); s.yy,s.xx=np.mgrid[0:H*P,0:W*P]; s.ob=[[] for _ in range(standen)]
    def cel(s,x0,y0,x1,y1): m=np.zeros((s.H*P,s.W*P),bool); m[y0*P:(y1+1)*P,x0*P:(x1+1)*P]=True; return m
    def tex(s,k,m,t,R):
        """indextegel t (herhaalt naadloos) met kleurreeks R in pixelmasker m, in stand k"""
        a=s.g[k].a; h,w=t.shape; q=np.array([tuple(c)[:3] for c in R],np.uint8)[t[s.yy[m]%h,s.xx[m]%w]]; a[m,:3]=q; a[m,3]=255
    def ding(s,k,o,x,y,dx=0,dy=0):
        """voorwerp o, onderkant op de onderrand van cel (x,y), in het midden; komt in de laag boven de vloer (en vóór de speler waar de cel open is)"""
        s.ob[k].append((y*P+P+dy,x*P+8-o.w//2+dx,y*P+P-o.h+dy,o))
    def bouw(s,uit,log=print):
        for k in range(s.n):
            for v,x,y,o in sorted(s.ob[k],key=lambda t:t[0]): s.b[k].at(o,x,y)
        W,H,n=s.W,s.H,s.n; G=np.vstack([g.a for g in s.g]); B=np.vstack([b.a for b in s.b]); leeg=G[...,3]==0; G[leeg]=(0,0,0,255); d=np.vstack(list(s.dicht))
        over=(B[...,3]>0).reshape(H*n,P,W,P).any((1,3))&~d; r=gba.compileer(G,B,uit,s.naam,over,log,np.vstack([s.gedrag]*n)); s.beeld,_=gba.render(uit)
        mp=np.fromfile(uit+'/map.bin','<u2').reshape(n,H,W); wis={}
        for y in range(H):
            for x in range(W):
                if len({(int(mp[k,y,x]),bool(s.dicht[k,y,x])) for k in range(n)})>1:
                    e=int(s.eigenaar[y,x]); assert e>=0,('wisselende cel zonder groep',x,y); wis.setdefault(e,[]).append((x,y,[(int(mp[k,y,x]),int(s.dicht[k,y,x])) for k in range(n)]))
        (mp[0]|s.dicht[0].astype('<u2')<<10|3<<12).astype('<u2').tofile(uit+'/zaal.bin'); leeg_=int(mp[0][s.dicht[0]&~(np.vstack([g.a for g in s.g[:1]])[...,3]>0).reshape(H,P,W,P).any((1,3))][0])
        s.uit=dict(W=W,H=H,rand=leeg_,wissels=wis); return r
    def klaar(s,map_,**kw): json.dump(dict(s.uit,**kw),open(map_+'/zaal.json','w')); im=Image.fromarray(s.beeld); return im
