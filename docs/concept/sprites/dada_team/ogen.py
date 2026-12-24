"""Ogen de andere kant op scheef (linkeroog lager) bij wit-zwart en blauw-roze. Alleen de oogblokken schuiven; rest blijft het Gemini-model.
Eerst front.py draaien (geeft de versie van Gemini), dan dit script."""
from PIL import Image; import numpy as np
D='docs/concept/sprites/dada_team/'
# naam: (huidkleur, oogkleuren, [(x0,x1,y0,y1,verschuiving)])
W={'witzwart':(3,{1,2},[(31,35,14,18,-3),(25,29,12,16,1)]),'blauwroze':(1,{2,7},[(33,36,13,17,-2)])}
for n,(huid,oog,bl) in W.items():
    i=Image.open(D+f'af/{n}_front.png'); i.save(D+f'r1/{n}_64_gemini.png',transparency=0); a=np.array(i); b=a.copy()
    for x0,x1,y0,y1,dy in bl:
        deel=[(y,x,a[y,x]) for y in range(y0,y1) for x in range(x0,x1) if a[y,x] in oog]
        for y,x,_ in deel: b[y,x]=huid
        for y,x,v in deel: b[y+dy,x]=v
    print(n,'gewijzigde pixels',(a!=b).sum())
    o=Image.fromarray(b,'P'); o.putpalette(i.getpalette()); o.save(D+f'af/{n}_front.png',transparency=0)
