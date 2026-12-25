"""Beide worpen op een vel van 64x448: 0-2 laten vallen, 3 stil (gedeeld), 4-6 achterstevoren. Plus gif waarin ze om en om gaan."""
from PIL import Image; import numpy as np
D='docs/concept/sprites/dada_team/rug/'; BG=(152,208,160)
a=Image.open(D+'achterstevoren_64.png'); b=Image.open(D+'laten_vallen_64.png'); assert a.getpalette()[:48]==b.getpalette()[:48]
A=np.array(a); A=np.vstack([A[64*k:64*k+64] for k in range(3)]); B=np.array(b)
assert not (A[:,:6]>0).any(); A=np.roll(A,-6,1)   # stip van de ringen op dezelfde plek als bij laten vallen
i=Image.fromarray(np.vstack([B,A]),'P'); i.putpalette(b.getpalette()); i.save(D+'samen_64.png',transparency=0); print(i.size)
def vak(p,k):
    i=Image.open(p); m=i.point(lambda v:255 if v else 0,'L'); c=(0,64*k,64,64*k+64); return i.convert('RGB').crop(c),m.crop(c)
T=(900,267,100,267,100,833); S=list(zip((3,0,1,2,0,3),(3,0,1,2,0,3),T))+list(zip((3,4,5,6,4,3),(3,0,1,2,0,3),T)); G=[]
for f,g,_ in S:
    V=Image.new('RGB',(140,66),BG)
    for x0,p,k in ((66,D+'samen_64.png',f),(8,'docs/concept/sprites/protagonist/af/m3_rug.png',g)):
        q,m=vak(p,k); V.paste(q,(x0,2),m)
    G.append(V.resize((840,396),0))
G[0].save(D+'worp_om_en_om.gif',save_all=True,append_images=G[1:],duration=[t for *_,t in S],loop=0)
W=Image.new('RGB',(7*200,200),BG)
for k in range(7): q,m=vak(D+'samen_64.png',k); W.paste(q.resize((192,192),0),(k*200+4,4),m.resize((192,192),0))
W.save('/tmp/claude-0/s/938552979186/scratchpad/samen.png')
