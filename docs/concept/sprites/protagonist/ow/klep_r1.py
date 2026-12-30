"""Klep van de blonde man (Jordi, 30 dec: "achterkant van de pet van e blonde man klopt niet, de klep is niet goed gekleurd"): als zijn rugsprite, donker randje boven tegen de pet, vlak lichtblauw, zwarte rand eronder. Draaien na kleren_r1.py en handen_r1.py, uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; P=B+'af/m1_overworld.png'; BG=(136,192,112)
T={1:{18:".d3fbccccccbf3d.",19:".d59f777777f95d.",20:"..d99f7777f99d..",21:"...d99ffff99d..."},
   2:{17:"..d5ddbbbbbbcc..",18:"..d333949fc777c.",19:"..d33f34389f777f",20:"..d33f393899dff."}}
i=Image.open(P); A=np.array(i); O=A.copy(); q=i.getpalette()[:48]
for b,R in T.items():
    for f,dy in ((b,0),(3+2*b,1),(4+2*b,1)):
        for y,l in R.items():
            v=np.array([0 if c=='.' else int(c,16) for c in l]); z=A[y+dy,f*16:f*16+16]; assert len(v)==16 and ((v>0)==(z>0)).all(),(f,y); z[:]=v
o=Image.fromarray(A,'P'); o.putpalette(q); o.save(P,bits=4)
def rgb(a,p): p=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); p[0]=BG; return Image.fromarray(p[a].astype('uint8'))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); s=10; X=400
W=Image.new('RGB',(X+6*17*s,2*24*s+20),BG); d=ImageDraw.Draw(W); r=Image.open(B+'af/m1_rug.png'); W.paste(rgb(np.array(r)[:64,:],r.getpalette()).resize((384,384),0),(0,60)); d.text((8,10),'Zijn rugsprite',font=ft,fill=(0,0,0))
for j,(t,v) in enumerate((('Voor',O),('Nu',A))):
    for z,f in enumerate((1,5,6,2,7,8)): W.paste(rgb(v[8:32,f*16:f*16+16],q).resize((16*s,24*s),0),(X+z*17*s,j*(24*s+10)))
    d.text((X-55,j*(24*s+10)+110),t,font=ft,fill=(0,0,0))
W.save(B+'ow/klep_voor_na.png')
