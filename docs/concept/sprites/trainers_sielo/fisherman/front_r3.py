"""Fisherman r3: Gemini-front (64x64 raster, cel 24) -> GBA. Vanuit de repo-root. Palet met de hand gekozen per materiaal; vorm 1:1."""
import sys; sys.argv=['x','fisherman']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image
R='docs/concept/sprites/trainers_sielo/fisherman/r3/'
a=np.array(Image.open(R+'gemini_front.jpg').convert('RGB')).astype(float)
# rasterfout: afwijking binnen de cellen (kern)
s=[a[y*24+7:y*24+17,x*24+7:x*24+17].reshape(-1,3).std(0).max() for y in range(64) for x in range(64)]
print('spreiding in cel gem/max',np.mean(s).round(2),np.max(s).round(1),'cellen>12:',sum(v>12 for v in s))
o=z.raster(a,0,0,24,64,64); m=z.figuur(o)
ys,xs=np.where(m); print('bbox',xs.min(),ys.min(),xs.max(),ys.max())
wit=[(x,y) for y in range(64) for x in range(64) if m[y,x] and o[y,x].min()>225]; print('wit in figuur',wit)
for x,y in[(11,31),(12,32)]: m[y,x]=False          # gat tussen arm en blouse
for n in(15,18):
    P=z.palet(o[m],n,vast=[(255,255,255),(238,48,50),(62,92,72)]); print(n,P.astype(int).tolist())
    f=z.index(o,m,P)
    if n==15:
        print('rond de mond');print(f[14:21,16:26]); f[17,21]=f[17,22]   # los grijs pixeltje naast de lach weg (Jordi, 23 dec)
        print('wordt',P[f[17,21]-1])
        z.bewaar(f,P,R+'uit/front.png')
        e=np.sqrt(((o-P[f-1])**2).sum(2))*m; print('grootste',[(int(x),int(y),o[y,x].astype(int).tolist(),int(e[y,x])) for y,x in zip(*np.unravel_index(e.ravel().argsort()[::-1][:14],e.shape))])
m0=m
V=Image.new('RGB',(64*8*3,64*8),'white')
g=np.where(m[:,:,None],o,255).astype(np.uint8); V.paste(Image.fromarray(g).resize((512,512),0),(0,0))
V.paste(Image.open(R+'uit/front.png').convert('RGB').resize((512,512),0),(512,0))
V.paste(Image.open('graphics/trainers/front_pics/fisherman.png').convert('RGB').resize((512,512),0),(1024,0))
V.save('/tmp/claude-0/s/614575149804/scratchpad/f3.png')
