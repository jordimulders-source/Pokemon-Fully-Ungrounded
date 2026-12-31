"""Losse pixels aan de hand bij het lopen weg (Jordi, 30 dec: "Bij een paar van de protags zie ik pixels uit de hand steken bij het lopen, niet consistent?"): rugzak, vlechten en de tas van het vissershoedje; de hand eindigt zoals bij Lass in een blokje van minstens 2 hoog. Draaien na kleren_r1.py, uit de repo-root. Controle: handen_check.py."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; BG=(136,192,112)
E={'v2':{3:{24:"..c339a11a933a.."},4:{24:"..a339a11a933c.."},5:{24:"..c33b9999b33a.."},6:{24:"..a33b9999b33c.."}},
   'v3':{3:{26:"..d6caa66aa586d."},4:{26:".d68caa66aa56d.."},5:{26:"..d65aaaaaac86d."},6:{26:".d685aaaaaa6d...",27:"..d65a444444c..."}},
   'm4':{3:{27:"...74222244c9c.."}}}
def rgb(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return Image.fromarray(q[a].astype('uint8'))
s=9; W=Image.new('RGB',(150+4*17*s,6*(24*s+6)),BG); d=ImageDraw.Draw(W); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); j=0
for k,n in (('v2','Rugzak'),('v3','Vlechten'),('m4','Vissershoedje')):
    p=B+f'af/{k}_overworld.png'; i=Image.open(p); A=np.array(i); O=A.copy(); q=i.getpalette()[:48]
    for f,T in E[k].items():
        for y,l in T.items(): assert len(l)==16,(k,f,y,len(l)); A[y,f*16:f*16+16]=[0 if c=='.' else int(c,16) for c in l]
    o=Image.fromarray(A,'P'); o.putpalette(q); o.save(p,bits=4)
    for t,v in ((' voor',O),(' nu',A)):
        d.text((5,j*(24*s+6)+90),n+t,font=ft,fill=(0,0,0))
        for z,f in enumerate((3,4,5,6)): W.paste(rgb(v[8:32,f*16:f*16+16],q).resize((16*s,24*s),0),(150+z*17*s,j*(24*s+6)))
        j+=1
W.save(B+'ow/handen_voor_na.png')
