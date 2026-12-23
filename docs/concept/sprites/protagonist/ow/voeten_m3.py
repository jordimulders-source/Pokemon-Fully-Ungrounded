"""Voeten man met de gele muts: A zoals nu, B schoenen in twee bruinen (kleuren van zijn front), C ook de broekspijpen zo breed als bij Brendan. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/protagonist/ow/'
i=Image.open(D+'m3_overworld_r2.png'); A=np.array(i)[:,:48].copy(); q=np.array(i.getpalette()[:48]).reshape(-1,3)
B=A.copy(); B[29,[5,10]]=9; B[29,[16+5,16+10]]=11; B[29,[32+5,32+6]]=9   # 9 = lichtbruin, 11 = middelbruin
C=B.copy(); C[28,[3,12,19,28]]=15; C[28,[4,11,20,27]]=12
r=q.copy(); r[0]=(150,200,140); s=9; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
b=Image.open('graphics/object_events/pics/people/brendan/walking.png'); bq=np.array(b.getpalette()[:48]).reshape(-1,3); bq[0]=r[0]
W=Image.new('RGB',(2*(3*17*s+20),2*(23*s+34)),(150,200,140)); d=ImageDraw.Draw(W)
for j,(t,v,p) in enumerate((('Brendan',np.array(b)[:,:48],bq),('A: zoals nu',A,r),('B: schoenen met licht en schaduw',B,r),('C: B + bredere broekspijpen',C,r))):
    x=10+j%2*(3*17*s+20); y=j//2*(23*s+34); d.text((x,y+4),t,font=f,fill=(0,0,0))
    for k in range(3): W.paste(Image.fromarray(p[v[9:32,k*16:k*16+16]].astype('uint8')).resize((16*s,23*s),0),(x+k*17*s,y+28))
W.save(D+'vel_m3_voeten.png')
for n,v in(('b',B),('c',C)): o=Image.fromarray(v.astype('uint8'),'P'); o.putpalette(i.getpalette()[:48]); o.save(D+f'm3_stil_r3{n}.png')
