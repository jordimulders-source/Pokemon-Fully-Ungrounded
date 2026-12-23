"""M1 versie 5, beeld 3 (frame 2): alleen de riem verplaatst, van de verkeerde schouder naar die dicht bij ons. Rest blijft pixel voor pixel gelijk."""
import numpy as np
from PIL import Image,ImageDraw
i=Image.open('rug/m1_rug_64_r3_5.png'); a=np.array(i); o=a.copy(); f=a[128:192]
for y in range(48,64):   # oude riem wordt shirt
    r=np.where(f[y]>0)[0]; rand=[x for x in range(24,32) if f[y,x]==1][:1] or [31]
    for x in range(20,rand[0]):
        if f[y,x] in (3,7,10,14) or (y<56 and f[y,x]==9 and x>=rand[0]-2):
            f[y,x]=(6 if x>=rand[0]-2 else 9) if y<56 else (13 if y<59 else 7)
for y in range(49,64):   # nieuwe riem, over het shirt heen
    x0=16+round((y-49)*.62)
    for k,c in enumerate((3,10,10 if y<56 else 7,3)):
        if f[y,x0+k] in (6,7,9,10,13,14,15): f[y,x0+k]=c
i2=Image.fromarray(a,'P'); i2.putpalette(i.getpalette()); i2.save('rug/m1_rug_64_r3_5b.png')
print('gewijzigd per frame',[int((a[64*k:64*k+64]!=o[64*k:64*k+64]).sum()) for k in range(4)])
P=np.array(i.getpalette()[:48]).reshape(-1,3); P[0]=(200,216,200); S=7
W=Image.new('RGB',(4*64*S+80,2*(64*S+6)),(230,230,230)); d=ImageDraw.Draw(W)
for r,(t,b) in enumerate((('5',o),('5b',a))):
    d.text((6,r*(64*S+6)+200),t,fill=(0,0,0),font_size=36)
    for k in range(4): W.paste(Image.fromarray(P[b[64*k:64*k+64]].astype('uint8')).resize((64*S,64*S),0),(68+k*(64*S+3),r*(64*S+6)))
W.save('rug/vel_m1_5b.png')
fr=[];du=[]
for k,t in ((3,60),(0,16),(1,6),(2,16),(0,6),(3,50)):
    fr.append(Image.fromarray(P[np.hstack([o[64*k:64*k+64],a[64*k:64*k+64]])].astype('uint8')).resize((1024,512),0)); du.append(round(t/6)*100)
fr[0].save('rug/worp_m1_5b.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
