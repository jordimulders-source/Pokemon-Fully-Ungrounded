# Stap 6: buitenlijn (zoals fase 3). Vormen blijven; alleen de kleur van randpixels verandert. Licht linksboven.
#  - randpixel (4-buur transparant) van een deel dat dik genoeg is:
#      schaduwkant (normaal wijst rechts/onder) -> zwart (1)                         [2 px dik in die richting]
#      lichtkant (links/boven) -> selout: een tint donkerder dan de eigen modeltoon (min. donkerste eigen tint) [3 px dik]
#  - ogen houden hun modelkleur (OOG-zone); dunne delen (1 px) houden hun kleur.
# Uit: afwerk.npy, afwerk.txt
import numpy as np
k=np.load('scheid.npy').copy(); H,W=k.shape; k0=k.copy()
from palet import GROEP as GR, donkerder
DON={'O':8,'Y':9}   # oranje/witgeel op de lichte buitenrand (barst raakt de rand, belichte rand rode strook): rood, geen lichte kleur op de buitenrand
OOG=[(29,31,19,22),(29,30,15,15),(33,34,16,23)]   # ogen + mondlijn (eigen kleur, geen selout)   # (y0,y1,x0,x1): nabij oog en ver oog
D0=np.load('sdelen2.npy'); import json; PUNTV={tuple(p) for p in json.load(open('vleugelpunt.json'))}
def g(y,x): return GR.get(k0[y,x],'.') if 0<=y<H and 0<=x<W else '.'
log={'schaduw->zwart':0,'licht->selout':0}
N8=((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1))
for y in range(H):
    for x in range(W):
        G=g(y,x)
        if G in '.Z': continue
        if not any(g(y+dy,x+dx)=='.' for dy,dx in ((-1,0),(1,0),(0,-1),(0,1))): continue
        if any(a<=y<=b and c<=x<=d for a,b,c,d in OOG) or (y,x) in PUNTV: continue   # ogen/mond/vleugelpunt: eigen kleuren
        ny=sum(dy for dy,dx in N8 if g(y+dy,x+dx)=='.'); nx=sum(dx for dy,dx in N8 if g(y+dy,x+dx)=='.')
        schaduw=(nx+ny)>0
        sy,sx=(-np.sign(ny),-np.sign(nx)); d1=g(y+sy,x+sx); d2=g(y+2*sy,x+2*sx)
        if schaduw and d1!='.': k[y,x]=1; log['schaduw->zwart']+=1
        elif not schaduw and d1!='.' and d2!='.':
            # selout: paars overal dezelfde donkere tint (3), anders wisselt de rand om en om van tint (ruis); rood 8
            t=DON[G] if G in 'OY' else (2 if G=='L' else (3 if G=='P' else 8))
            if t!=k0[y,x]: k[y,x]=t; log['licht->selout']+=1
        elif not schaduw and d1!='.' and D0[y,x]!=99 and k0[y,x] in (5,6,9,10,11):
            # dun deel (2 px: vleugelpunt, staartpunt, rand van de rode strook): geen lichte kleur op de buitenrand,
            # maar ook niet helemaal dichtlopen -> schaduwtint (paars 14, rood/oranje 8)
            k[y,x]=14 if G=='P' else 8; log['dun licht->schaduwtint']=log.get('dun licht->schaduwtint',0)+1
# losse 1-px-tintvlekjes in de paarse vlakken (geen 8-buur met dezelfde tint, >=5 buren in het paars, niet op de rand,
# niet in een scherf) -> meest voorkomende buurtint. Alleen ruis; barsten, gloed, ogen, mond en lijnen blijven.
D=np.load('sdelen2.npy'); log['losse tint']=0; k1=k.copy()
for y in range(1,H-1):
    for x in range(1,W-1):
        v=k1[y,x]
        if GR.get(v)!='P' or D[y,x]==99: continue
        n8=[k1[y+dy,x+dx] for dy in (-1,0,1) for dx in (-1,0,1) if dy or dx]
        if 0 in n8 or v in n8: continue
        same=[u for u in n8 if GR.get(u)=='P']
        if len(same)>=5: k[y,x]=max(set(same),key=same.count); log['losse tint']+=1
np.save('afwerk.npy',k); open('afwerk.txt','w').write('\n'.join('%s: %d'%i for i in log.items())+'\n'); print(log)
