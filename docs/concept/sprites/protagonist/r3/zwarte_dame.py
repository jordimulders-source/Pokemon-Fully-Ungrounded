"""Zwarte dame v6: ogen gelijk, lippen eigen kleur, buitenrand zwart zoals de anderen, drie huidtinten -> v2_v6_<a..d>.png + vel_v2_v6.png"""
import numpy as np, front as F
from PIL import Image,ImageDraw
F.zet('v2',6); im,_=F.zet('v2',6,'b'); a=np.array(im); P=np.array(im.getpalette()[:48]).reshape(16,3)
def na(c): return 1+int(((F.lab(P[1:].astype(float))-F.lab(np.array(c,float)))**2).sum(1).argmin())
Z=na((0,0,0)); L=P.sum(1); o0=F.cel('v2',6)
for y,x in ((47,25),(48,25)):
    if o0[y,x].min()>150: a[y,x]=0 # half wit randpixel
lip=(np.abs(o0-(164,62,68)).max(2)<14)
pd=(np.abs(o0-(44,30,56)).max(2)<16)&(a>0); a[pd]=na((52,29,25)) # donkere lijnen in de kleding
p=np.pad(a,1); rand=(a>0)&((p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0))
donker=rand&(o0.sum(2)<215)&~lip; print('donkere randpixels naar zwart:',int((donker&(a!=Z)).sum())); a[donker]=Z
LIP=na((106,8,24)); P[LIP]=(164,41,65) # donkerrood van de bal = ook de lippen
a[lip&(a>0)]=LIP
S1,S2=na((189,107,69)),na((147,71,49))
V=[('b hersteld, huid van Gemini',None),('c huid donkerder',((165,87,54),(120,60,40))),('d huid nog donkerder',((139,78,52),(100,54,40)))]
G=(200,216,200); W=Image.new('RGB',(4*480,860),G); d=ImageDraw.Draw(W)
def toon(u,i,naam):
    b=u.convert('RGBA'); o=Image.new('RGB',(64,64),G); o.paste(b,(0,0),b)
    W.paste(o.resize((448,448),0),(i*480,30)); W.paste(o.crop((20,4,42,22)).resize((440,360),0),(i*480+10,490)); d.text((i*480+16,6),naam,fill=(0,0,0),font_size=22)
toon(Image.open(F.D+'v2_front_64_v6.png'),0,'a zoals Gemini')
for i,(naam,h) in enumerate(V):
    q=P.copy()
    if h:
        for t,c in zip((S1,S2),h): q[t]=np.round(np.array(c)/255*31).astype(int)*255//31
    u=Image.fromarray(a,'P'); u.putpalette(q.ravel().tolist()+[0]*720); u.save(F.D+f'v2_v6_{"bcd"[i]}.png',transparency=0,bits=4)
    toon(Image.open(F.D+f'v2_v6_{"bcd"[i]}.png'),i+1,naam); print(naam,len(np.unique(a))-1,'kleuren')
print('lippixels',int(lip.sum()))
W.save(F.D+'vel_v2_v6.png')
