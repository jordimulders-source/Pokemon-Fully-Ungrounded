"""Nieves, tweede model (Jordi vond het eerste "niet echt" goed): 23 -> 21 hoog door twee haarrijen weg te halen, verder pixel voor pixel het model."""
import os, sys, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,'ow'); import r2
os.makedirs('ow/r3',exist_ok=True); i=Image.open('ow/r1/nieves_r2.png'); a=np.array(i); R=(12,15)
b=np.vstack([np.zeros((len(R),48),a.dtype),np.delete(a,R,0)]); o=Image.fromarray(b,'P'); o.putpalette(i.getpalette()); o.save('ow/r3/nieves.png',bits=4)
L=[('Eerste model (afgekeurd)','ow/r2/nieves.png'),('Nieuw model, onbewerkt: 23 hoog','ow/r1/nieves_r2.png'),('Nieuw model, 21 hoog: mijn voorstel','ow/r3/nieves.png'),('Glacia (Emerald)','../../../../graphics/object_events/pics/people/elite_four/glacia.png')]
s=12; W=Image.new('RGB',(2*(48*s+16)+16,2*(25*s+30)+70),(235,240,232)); d=ImageDraw.Draw(W)
for j,(t,p) in enumerate(L):
    x,y=16+j%2*(48*s+16),24+j//2*(25*s+30); q=r2.rgb(p); d.text((x,y-16),t,fill=(0,0,0)); W.paste(q.crop((0,1,48,26)).resize((48*s,25*s),0),(x,y)); W.paste(q.crop((0,0,48,26)).resize((96,52),0),(16+j*112,2*(25*s+30)+10))
W.save('ow/vel_r3_nieves.png')
