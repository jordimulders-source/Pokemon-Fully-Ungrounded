"""Man met de gele muts zonder koffer op de kaart (Jordi, 23 dec). Alleen de kofferpixels en hun rand weg. Uit de repo-root."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'docs/concept/sprites/protagonist/ow'); import lees as L
i=Image.open(L.D+'m3_overworld_r1.png'); a=np.array(i); q=np.array(i.getpalette()[:48]).reshape(-1,3); F=[a[:,k*16:k*16+16].copy() for k in range(3)]
F[0][27:30,1:3]=0; F[0][28,3]=0; F[1][27:30,13:15]=0; F[1][28,12]=0
S=L.loop('m3 zonder',F,*L.STAP['m3']); o=Image.fromarray(S.astype('uint8'),'P'); o.putpalette(i.getpalette()[:48]); o.save(L.D+'m3_overworld_r2.png',bits=4)
q[0]=(150,200,140); s=12; W=Image.new('RGB',(4*17*s+10,24*s+34),(150,200,140)); d=ImageDraw.Draw(W); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
for x,(t,v,k) in enumerate((('Met koffer',a,0),('',a,1),('Zonder koffer',S,0),('',S,1))): W.paste(Image.fromarray(q[v[8:32,k*16:k*16+16]].astype('uint8')).resize((16*s,24*s),0),(5+x*17*s,34)); d.text((12+x*17*s,6),t,font=f,fill=(0,0,0))
W.save(L.D+'vel_m3_koffer.png')
