"""Klep van de blonde man = de allereerste versie (Jordi, 30 dec: "de klep was eerst goed", "nu weer fout", "pak gewoon de eerste"): hoofd van achteren en opzij exact uit ow/voor_consistentie/m1.png. Niet meer aan de klep zitten. Draaien na kleren_r1.py en handen_r1.py, uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; P=B+'af/m1_overworld.png'; BG=(136,192,112)
i=Image.open(P); A=np.array(i); q=i.getpalette()[:48]; e=Image.open(B+'ow/voor_consistentie/m1.png'); O=np.array(e); assert e.getpalette()[:48]==q
for f,y in ((1,22),(2,22),(5,23),(6,23),(7,23),(8,23)): A[:y,f*16:f*16+16]=O[:y,f*16:f*16+16]
o=Image.fromarray(A,'P'); o.putpalette(q); o.save(P,bits=4)
def rgb(a): p=np.array((list(q)+[0]*48)[:48]).reshape(-1,3); p[0]=BG; return Image.fromarray(p[a].astype('uint8'))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); s=8; X=110
W=Image.new('RGB',(X+9*17*s,2*24*s+10),BG); d=ImageDraw.Draw(W)
for j,(t,v) in enumerate((('Eerste',O),('Nu',A))):
    for f in range(9): W.paste(rgb(v[8:32,f*16:f*16+16]).resize((16*s,24*s),0),(X+f*17*s,j*(24*s+10)))
    d.text((8,j*(24*s+10)+90),t,font=ft,fill=(0,0,0))
W.save(B+'ow/klep_voor_na.png')
