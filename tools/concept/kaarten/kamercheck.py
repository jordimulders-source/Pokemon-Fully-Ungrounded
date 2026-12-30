#!/usr/bin/env python3
"""Harde controle van een interieur op getekende pixels (Jordi, 30 dec: "doe echt alles veel strenger controleren").
Gebruik: python3 -B kamercheck.py [kamer ...]   -> 0 fouten = mag naar de keurder.
 POP   poppetje niet op het celraster, in een dichte cel, of met pixels in/achter een voorwerp of een ander poppetje
 OVER  voorwerp wordt in de game over een poppetje heen getekend (nooit uitzonderen)
 RAAK  twee voorwerpen overlappen of raken elkaar (minder dan 1 px ertussen)
 KLEED voorwerp staat half op een kleed   RAND voorwerp steekt door de muur of over wandversiering
 LOOP  je kunt door de voet van een voorwerp lopen   MUUR onzichtbare muur: dichte cel zonder voorwerp
Bewuste uitzonderingen staan in k.mag: {('RAAK','ketel','boom')} of los op naam: {('RAND','kern')}; liefst een paar."""
import sys,numpy as np
from PIL import Image
import echt
P=16
def popmasker(n,cx,yb,r,H,Q):
    m=np.zeros((H,Q),bool)
    if not isinstance(n,str): f=n.a[...,3]>0; X,Y=cx-n.w//2,yb-n.h
    else:
        q=Image.open(echt.REPO+f'graphics/object_events/pics/{n}.png'); a=np.array(q); h=q.height; b=16 if h==32 else h; f=a[:,min(r,2)*b:min(r,2)*b+b]>0; f=f[:,::-1] if r==3 else f; X,Y=cx-b//2,yb-h
    m[Y:Y+f.shape[0],X:X+f.shape[1]]=f; return m
def dik(m): p=np.pad(m,1); return p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
HINDER=('luikgat','spiegelvijver')                                             # liggen plat, maar je kunt er niet op
def vel(k,o,X,Y): m=np.zeros((k.H*P,k.W*P),bool); y0,x0=max(0,-Y),max(0,-X); a=(o.a[...,3]>0)[y0:,x0:]; T=m[Y+y0:Y+o.h,X+x0:X+o.w]; T[:]=a[:T.shape[0],:T.shape[1]]; return m
def vlakken(k):
    """voet = onderste 8 px van alles wat staat; alles = elk getekend voorwerp, verhoging of gat"""
    voet=np.zeros((k.H*P,k.W*P),bool); alles=voet.copy()
    for yb,X,Y,o,_ in k.ob:
        if yb<9999: m=vel(k,o,X,Y); voet[max(0,yb-8):yb]|=m[max(0,yb-8):yb]; alles|=m
    for o,X,Y in getattr(k,'op',[]):
        n=getattr(o,'naam','')
        if n in HINDER+('podium',): alles|=vel(k,o,X,Y)
        if n in HINDER: voet|=vel(k,o,X,Y)
    for a in getattr(k,'vide',()): alles[a[1]:a[3]+26,a[0]:a[2]+1]=True
    return voet,alles
def check(k):
    H,Q=k.H*P,k.W*P; mag=getattr(k,'mag',set()); F=[]; naam=lambda o,i:getattr(o,'naam',f'ding{i}')
    def fout(soort,tekst,*wie):
        if (soort,*wie) not in mag and (soort,*wie[::-1]) not in mag and not any((soort,w) in mag for w in wie): F.append(f'{soort:5} {tekst}')
    O=[(naam(o,i),yb,X,Y,o,vel(k,o,X,Y)) for i,(yb,X,Y,o,_) in enumerate(k.ob) if yb<9999]
    L=[(naam(o,i),vel(k,o,X,Y)) for i,(o,X,Y) in enumerate(getattr(k,'op',[]))]; M=[(naam(o,i),vel(k,o,X,Y)) for i,(o,X,Y) in enumerate(getattr(k,'mu',[]))]
    binnen=np.zeros((H,Q),bool); binnen[16:(k.H-2)*P,16:Q-16]=True; loop=~k.dicht
    pop=[(n.split('/')[-1] if isinstance(n,str) else getattr(n,'naam','pokemon'),cx,yb,popmasker(n,cx,yb,r,H,Q)) for n,cx,yb,r in k.npc]
    for i,(n,cx,yb,m) in enumerate(pop):
        x,y=cx//P,(yb-1)//P
        if cx%P!=8 or yb%P: fout('POP',f'{n} staat niet op een cel ({cx},{yb})','raster',n)
        if k.dicht[y,x]: fout('POP',f'{n} staat in een dichte cel ({x},{y})',n)
        # een hoofd voor iets dat een cel achter hem staat mag
        for a,y2,_,_,_,b in O:
            if (m&b).any() and not y2<=yb-14: fout('POP',f'{n} en {a}: {int((m&b).sum())} px door elkaar bij cel ({x},{y})',n,a)
        over=np.kron(~k.dicht,np.ones((P,P),bool))
        for a,_,_,_,_,b in O:
            if (m&b&over).any(): fout('OVER',f'{a} wordt over {n} heen getekend: {int((m&b&over).sum())} px',n,a)
        for a in getattr(k,'vide',()):
            if yb-14<a[3]+26 and m[a[1]:a[3]+26,a[0]:a[2]+1].any(): fout('POP',f'{n} steekt in de verhoogde vloer',n,'vide')
        for a,_,_,b in pop[i+1:]:
            if (dik(m)&b).any(): fout('POP',f'{n} raakt {a}',n,a)
    from binnen import bereik
    alles=vlakken(k)[1]; B_=bereik(k)
    for i,(n,yb,X,Y,o,m) in enumerate(O):
        for a,yb2,_,_,_,b in O[i+1:]:
            q=int((m&b).sum())
            if q or (dik(m)&b).any(): fout('RAAK',f'{n} en {a}: '+(f'{q} px over elkaar' if q else 'raken elkaar'),n,a)
        v=np.zeros_like(m); v[max(0,yb-8):yb]=m[max(0,yb-8):yb]
        for a,b in L:
            t=(v&b).sum()/max(1,v.sum())
            if .02<t<.98: fout('KLEED',f'{n} staat {t:.0%} op {a}',n,a)
        q=int((m&~binnen).sum())
        if q: fout('RAND',f'{n} steekt {q} px buiten de kamer',n)
        for a,b in M:
            if (m&b).any(): fout('RAND',f'{n} valt over wandstuk {a}: {int((m&b).sum())} px',n,a)
        for y in range(k.H):
            for x in range(k.W):
                t=int(v[y*P:y*P+P,x*P:x*P+P].sum())
                if loop[y,x] and t>24: fout('LOOP',f'door {n} lopen op cel ({x},{y}): {t} px',n)
    for y in range(4,k.H-2):
        for x in range(1,k.W-1):
            t=int(alles[y*P:y*P+P,x*P:x*P+P].sum())
            if k.dicht[y,x] and t<25: fout('MUUR',f'lege cel waar je niet kunt komen:  ({x},{y}): {t} px',(x,y))
    print(f'== {k.naam}: {len(F)} fouten'); [print('  ',f) for f in F]; return len(F)
if __name__=='__main__':
    import huizen_binnen as h,hightech
    N=0
    for f in [hightech.center]+h.KAMERS:
        if len(sys.argv)>1 and f.__name__ not in sys.argv[1:]: continue
        N+=check(f())
    print('TOTAAL',N); sys.exit(N>0)
