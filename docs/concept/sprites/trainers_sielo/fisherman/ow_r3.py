"""Fisherman-overworld: Gemini poging 2 (cel 26, 14x21) -> 9 frames 16x32. Vanuit de repo-root."""
import sys; sys.argv=['x','fisherman']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image
R='docs/concept/sprites/trainers_sielo/fisherman/r3/'
b=np.array(Image.open(R+'gemini_overworld_2.jpg').convert('RGB')).astype(float); print(b.shape)
X=(26,442,858)
s=[b[260+y*26+7:260+y*26+19,x0+x*26+7:x0+x*26+19].reshape(-1,3).std(0).max() for x0 in X for y in range(21) for x in range(14)]; print('spreiding max',max(s).round(1))
V=[z.raster(b,x,260,26,14,21) for x in X]; M=[z.figuur(v) for v in V]
Q=z.palet(np.concatenate([v[k] for v,k in zip(V,M)]),vast=[(62,92,68),(74,112,166)]); print(Q.astype(int).tolist())
F=[]
for v,k in zip(V,M):
    g=np.zeros((32,16),int); g[10:31,1:15]=z.index(v,k,Q); F.append(g)
for g in F: print('\n'.join(''.join('.' if v==0 else '%x'%v for v in r) for r in g[10:])); print()
l=Q@np.array([.299,.587,.114]); print('helderheid spreiding',[round(float(l[g[g>0]-1].std()),1) for g in F])
np.save('/tmp/claude-0/s/614575149804/scratchpad/F.npy',np.array(F)); np.save('/tmp/claude-0/s/614575149804/scratchpad/Q.npy',Q)
OP=dict(voor=["....fbdffdbf....","...fbbdfffff....","...ffff........."],
 opzij=[["....fbdffbdf....","...ffff.fbbdf...","........ffff...."],["....fbdffbdf....","...fbbdf.ffff...","...ffff........."]])
z.bewaar(z.loop(F,OP),Q,R+'uit/overworld.png')
