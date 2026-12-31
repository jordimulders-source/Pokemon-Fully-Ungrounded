"""Switi Moksi City naar de game: de goedgekeurde tekening van switimoksi6.py met marges, botsing, uitgangen en losse figuren.
Wordt aangeroepen door spel.py (groep smeltkroes): python3 switimoksi_rom.py <uitmap> -> smeltkroes (noord) en smeltkroes_zuid.
Losse figuren van 64 px staan in de game altijd midden op een cel, dus bus (met zijn schaduw) en boten 8 px naar links."""
import sys,os,json,subprocess
import numpy as np
import switimoksi6 as m6
from switimoksi6 import z
import spel,gba
from spel import MBN,verruim,dichte_marge,zoom,gedrag,groep
P=16; L=B_=8                                                      # ook boven en onder acht: dan valt de textuur in dezelfde fase als in de tekening
DEEL=dict(smeltkroes=('noord',z.NOORD),smeltkroes_zuid=('zuid',z.ZUID))
def tekening(naam):
    nm,d=DEEL[naam]; k0=z.kaart(nm,**d); k0.busdx=-8; H,W=k0.H,k0.W; k0.dicht=k0.dicht.copy()
    s=k0.bereik((20,0) if nm=='noord' else (30,0)); rij=lambda y,a,b:[(x,y) for x in range(a,b) if k0.p[y,x] and (x,y) in s]; kol=lambda x,a,b:[(x,y) for y in range(a,b) if k0.p[y,x] and (x,y) in s]
    N,W_,Z_='MB_NORTH_ARROW_WARP','MB_WEST_ARROW_WARP','MB_SOUTH_ARROW_WARP'
    uit=dict(noord=(rij(0,16,26),N),west=(kol(0,22,34),W_),brug=(rij(H-1,28,32),Z_)) if nm=='noord' else dict(brug=(rij(0,28,32),N),zuid=(rij(H-1,34,48),Z_))
    for n,x,y in d['varen']: k0.dicht[y-1:y+1,x:x+4]=True       # niemand loopt of surft door bus of boot
    bak=k0.nat.copy()
    k=verruim(k0,L,L,B_,B_); T=lambda x,y:(x+L,y+B_); dichte_marge(k,[(*T(x,y),r) for cs,r in uit.values() for x,y in cs])
    zoom(k,[z.spul('boom')],[(x0+L,y0+B_,x0+L,y0+B_) for cs,r in uit.values() for x0,y0 in cs],1,[],0)
    for y in range(k.H):                                        # leuning van de brug loopt door buiten de kaart
        if k.marge[y,L+28] and k.nat[y*P+8,(L+27)*P+8]:
            for x,i in((28,0),(31,1)): k.zetob(z.leuning(i),x+L,y,None)
    k.zuinig=k.vastrots=True; k.padramp,k.kwart=k0.padramp,k0.kwart
    k.varend=[(n,x+L,y+B_) for n,x,y in d['varen']]; k.busdx=-8; k.leg()
    ex=[(*T(x,y),r) for cs,r in uit.values() for x,y in cs]+[(x,y-1,'MB_NON_ANIMATED_DOOR') for x,y in k.deuren]
    for x,y in k.deuren: k.over[y-1,x]=False
    v=[(a,*T(*VERZET.get((a,x,y),(x,y))),r) for a,x,y,r in d['volk']]; toon=[]         # achter een kraam: over de toonbank praten
    for a,x,y,r in v:
        if r==0 and k.dicht[y+1,x]: toon.append((x,y+1))
    g,dd,el=gedrag(k,ex)
    g[g==MBN['MB_POND_WATER']]=MBN['MB_OCEAN_WATER']            # geen spiegelbeelden: die vallen over kademuur, steiger en boten
    for x,y in toon: g[y,x]=MBN['MB_COUNTER']
    k.geb=(g,dd,el); k.uit={n:[T(x,y) for x,y in cs] for n,(cs,r) in uit.items()}; k.start=k.uit['noord' if nm=='noord' else 'brug'][2]
    deur={(x+L+z.geb_(n).w//32,y+B_):n for n,x,y in d['huizen']}; k.gebouwen=[(deur[x,y-1],x,y-1) for x,y in k.deuren]; k.mens=[]; k.npc=[]; k.borden=[]
    k.items=[T(*ITEM[nm])]; k.volk=v; k.mon=[(a,*T(x,y),r) for a,x,y,r in d['mon']]; k.los=[(n,x+1,y) for n,x,y in k.varend]
    k.zwaar=lambda:(m6.bescherm6(),nm=='noord' and m6.gebouwen_zwaar(3.)); k.k0=k0; return k
ITEM=dict(noord=(48,2),zuid=(22,16))
VERZET={('girl_1',30,15):(30,14),('little_girl',30,27):(29,27)}                                  # anders staan er meer losse figuren in beeld dan de game aankan (16)
def controle(naam,k):
    """de tekening binnen de marges moet gelijk zijn aan die van docs/.../r6 (op de bus na)"""
    from PIL import Image
    nm=DEEL[naam][0]; a=np.array(Image.open(f'{m6.p6.MAP}/../r6/tekening_{nm}.png').convert('RGB'))&0xF8; o=k.g.a.copy(); q=k.b.a[...,3]>0; o[q]=k.b.a[q]; b=o[B_*P:-B_*P,L*P:-L*P,:3]&0xF8
    e=np.argwhere((a!=b).any(-1).reshape(k.k0.H,P,-1,P).any((1,3))); print(naam,'cellen anders dan de goedgekeurde tekening',len(e),[(int(x),int(y)) for y,x in e][:40])
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True)
    if len(sys.argv)<3:                                         # noord en zuid apart: elk zijn eigen bescherming
        q=[subprocess.Popen([sys.executable,__file__,U,n]) for n in DEEL]; sys.exit(max(p.wait() for p in q))
    naam=sys.argv[2]; k=tekening(naam); controle(naam,k); groep(naam,[naam],U,{},[k]); p=f'{U}/{naam}.json'; j=json.load(open(p))
    ander=dict(smeltkroes='smeltkroes_zuid',smeltkroes_zuid='smeltkroes')[naam]; j[naam].update(naar=dict(brug=(ander,'brug')),volk=k.volk,mon=k.mon,los=k.los); json.dump(j,open(p,'w'),default=int)
