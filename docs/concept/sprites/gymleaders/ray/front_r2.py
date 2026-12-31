"""Ray r2: Gemini-model -> 15 kleuren, met de hand gekozen (automatisch raakte het rood van mond en pepers kwijt). Vorm 1:1. Uit de repo-root."""
import sys; sys.argv=['x','hiker']; sys.path[:0]=['docs/concept/sprites/trainers_sielo','docs/concept/sprites/gymleaders']
import numpy as np, omzet as z
from PIL import Image
G='docs/concept/sprites/gymleaders/ray/r2/'; H=lambda s:[int(s[i:i+2],16) for i in(0,2,4)]
PAL='000000 3e3e42 6c6c6c 9c9a92 f0eccc ccc6a6 d8946a b07449 78483c 86cc56 467a32 3e6e9e 6e92c2 fcfcfc f04a38'.split()
KOP={'000000':0,'303030':1,'484848':1,'242424':1,'302424':1,'303048':1,'304878':1,'6c6c6c':2,'606060':2,'9c9c9c':3,'909090':3,'a89c84':3,'a8a884':3,'f0f0cc':4,'cccca8':5,'ccc0a8':5,'cca89c':5,
 'd8906c':6,'d89c6c':6,'c08454':7,'b47848':7,'a86c48':7,'9c543c':7,'78483c':8,'90543c':8,'905448':8,'84cc54':9,'60a848':9,'487830':10,'3c6c9c':11,'6c90c0':12,'7890c0':12,'fcfcfc':13,'d0ccd6':13,'fc4830':14,'e36c64':14,'d83030':14,'a82424':8,'902430':8,'fcb430':6}
o=z.raster(np.array(Image.open(G+'gemini_front.jpg').convert('RGB')).astype(float),0,0,16,64,64); m=z.figuur(o)
K=np.array([H(k) for k in KOP],float); f=np.array(list(KOP.values()))[((o[:,:,None]-K)**2).sum(3).argmin(2)]+1
st=[(31,42)]
while st:
    y,x=st.pop()
    if m[y,x] and o[y,x].min()>235: m[y,x]=0; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
f[~m]=0; z.bewaar(f,np.array([H(p) for p in PAL]),G+'front.png')
