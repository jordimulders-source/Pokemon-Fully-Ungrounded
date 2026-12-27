"""Vlekmeting: hoeveel pixels zien er na de GBA-omzetting (paletten, tegels samenvoegen) zichtbaar anders uit dan getekend?

    cd tools/concept/kaarten; python3 keur_vlekken.py <groep van spel.py, bijv. kustpad> <uitmap>

Schrijft per kaart getekend | omgezet | afwijking in rood, en print percentage + ergste cellen.
spel.py draait echt, maar schrijft alleen in de uitmap.
"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,'.'); g=sys.argv[1]; S=os.path.join(os.path.abspath(sys.argv[2]),''); os.makedirs(S,exist_ok=True)
import numpy as np; from PIL import Image
src=open('spel.py').read(); sys.argv=['spel.py',S+'uit_'+g,g]
import gba; _c=gba.compileer; ruw=[]
def comp(gr,b,uit,*a,**k):
    ruw.append((gr.copy(),b.copy(),uit)); r=_c(gr,b,uit,*a,**k); return r
gba.compileer=comp
exec(compile(src,'spel.py','exec'),{'__name__':'__main__','__file__':os.path.abspath('spel.py')})
for gr,b,uit in ruw:
    n=os.path.basename(uit); op=gba.render(uit); op=np.array(op[0] if isinstance(op,tuple) else op); op=op[...,:3]
    van=np.where(b[...,3:]>0,b[...,:3],gr[...,:3]); h=min(len(van),len(op)); f=op.shape[1]//van.shape[1]
    if f>1: op=op[::f,::f]; h=min(len(van),len(op))
    van,op=van[:h].astype(float),op[:h].astype(float); V=lambda A:np.concatenate([A*gba.W3,(A[...,:1]-A[...,1:2])*.55,(A[...,1:2]-A[...,2:])*.42],-1)
    d=np.sqrt(((V(van//8*8)-V(op//8*8))**2).sum(-1)); z=d>30; H,W=d.shape; t=z[:H//8*8,:W//8*8].reshape(H//8,8,W//8,8).sum((1,3)); q=t[:t.shape[0]//2*2,:t.shape[1]//2*2]; c=q.reshape(q.shape[0]//2,2,-1,2).sum((1,3)); e=np.argwhere(c>=12); e=sorted(((int(c[y,x]),int(x),int(y)) for y,x in e),reverse=True)
    heat=(van*.35).astype(np.uint8); heat[z]=(255,60,40); Image.fromarray(np.hstack([van.astype(np.uint8),op.astype(np.uint8),heat])).save(S+n+'.png')
    print(f'VLEK {n}: zichtbaar anders {z.mean()*100:.2f}% van de pixels, tegels met >=3 px {int((t>=3).sum())}, cellen met >=12 px {len(e)}; ergste (px,x,y) {e[:14]}',flush=True)
