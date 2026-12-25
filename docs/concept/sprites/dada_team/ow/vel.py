"""python3 vel.py <gemini.png> <vel.png>: overworldplaat (48x32) terug naar 1:1, maten per aanzicht en vel naast Emerald."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
BG=(152,208,160); f=ImageFont.load_default(18)
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); s=a.shape[1]/48; print('raster',s,a.shape[0]/s)
g=np.array([[np.median(a[int(y*s+s*.25):int(y*s+s*.75),int(x*s+s*.25):int(x*s+s*.75)].reshape(-1,3),axis=0) for x in range(48)] for y in range(int(a.shape[0]/s))]).astype(int)
m=np.abs(g-g[0,0]).max(2)>40
for v,t in enumerate(('voor','achter','opzij')):
    y,x=np.where(m[:,v*16:v*16+16]); print(t,'hoog',np.ptp(y)+1,'breed',np.ptp(x)+1,'rijen',y.min(),y.max())
g[~m]=BG; nieuw=Image.fromarray(g.astype('uint8'))
rij=[('nieuw',nieuw)]
for n in ('man_1','psychic_m','black_belt','bug_catcher'):
    i=Image.open(f'graphics/object_events/pics/people/{n}.png').crop((0,0,48,32)); k=i.point(lambda v:255 if v else 0,'L')
    o=Image.new('RGB',i.size,BG); o.paste(i.convert('RGB'),(0,0),k); rij.append((n,o))
V=Image.new('RGB',(3*300,2*230),BG); d=ImageDraw.Draw(V)
for k,(n,i) in enumerate(rij):
    x,y=k%3*300,k//3*230; V.paste(i.resize((288,192),0),(x+6,y+30)); d.text((x+10,y+6),n,font=f,fill=(0,0,0))
V.save(sys.argv[2])
