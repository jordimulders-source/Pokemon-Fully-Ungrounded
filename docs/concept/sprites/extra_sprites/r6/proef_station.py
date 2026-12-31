"""Hexpress ronde 3 op ware grootte op het spoor van Station Unknown, met Wagogogon erachter (compositie, niet uit de game)."""
import numpy as np
from PIL import Image
b=Image.open('../../kaarten/station/perron.png').convert('RGBA'); b=b.resize((600,320),0)
def knip(p,box=None):
    im=Image.open(p).convert('RGBA'); im=im.crop(box) if box else im
    a=np.array(im); a[a[...,:3].min(-1)>228]=0; im=Image.fromarray(a); return im.crop(im.getbbox())
h=knip('r6/hexpress_trein_r3.png'); w=knip('r5/wagogogon_wagon_r2_d.png',(0,0,128,96)); w3=knip('r5/wagogogon_wagon_r2_d.png',(256,0,384,96))
G='../../../../graphics/protagonist/mads/walk.png'; s=Image.open(G).convert('RGBA').crop((0,0,16,32)); k=s.getpixel((0,0)); s.putdata([(0,0,0,0) if p==k else p for p in s.get_flattened_data()])
RAIL=171; x=70
sch=np.array(b); 
for L,R in ((x+14,x+215),(x+232,x+345),(x+352,x+465)): sch[RAIL-3:RAIL+2,L:R,:3]=(sch[RAIL-3:RAIL+2,L:R,:3]*.62).astype('uint8')
b=Image.fromarray(sch)
b.alpha_composite(w3,(x+216+116,RAIL-w3.height)); b.alpha_composite(w,(x+216,RAIL-w.height)); b.alpha_composite(h,(x,RAIL-h.height)); b.alpha_composite(s,(262,188))
b=b.crop((40,30,560,250)); b.convert('RGB').resize((b.width*3,b.height*3),0).save('r6/proef_station.png'); print(h.size,w.size)
