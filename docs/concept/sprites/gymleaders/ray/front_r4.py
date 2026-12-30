"""Ray r4 af te werken: palet met echt wit (ogen, tanden, bal); schaduw van shirt en spijkerbroek delen een kleur; geen grijze spikkels in de broek. Uit de repo-root."""
import sys; sys.path.insert(0,'docs/concept/sprites/gymleaders'); sys.argv=['x','hiker']
import model_r4 as m, numpy as np
f,P=m.maak('ray'); o=m.z.raster(np.array(m.Image.open(m.G+'ray/r4/gemini_front.jpg').convert('RGB')).astype(float),0,0,16,64,64)
N='141414 282c3c 40404a fcecc6 d2c49e 8a7e64 e09a70 a86a46 6a3e2a 628cb4 466088 6aa03e 3a6a2c d8302c ffffff'.split(); W={'2a2a2a':'282c3c','283650':'282c3c'}; i=lambda n:N.index(n)+1
g=np.array([0]+[i(W.get(p,p)) for p in P])[f]
for y in range(64):
    for x in range(64):
        c=o[y,x]
        if f[y,x] and c.min()>200 and c.max()-c.min()<26 and (y<22 or x<16): g[y,x]=i('ffffff')      # ogen, tanden, bal
        if y>=40 and g[y,x]==i('40404a') and c[2]>c[0]+15: g[y,x]=i('282c3c' if c.sum()<190 else '466088')
        if g[y,x]==i('e09a70') and c[0]>230 and c[2]<90: g[y,x]=i('d8302c'); print('gele peper wordt rood',x,y)
m.schrijf(g,N,'ray/r4/front.png'); print('wit',int((g==i('ffffff')).sum()),'kleuren',len(set(g[g>0])))
