"""Siouxsie ronde 3 (Jordi, 31 dec: "siouxsie onderkant gezicht is wat hoekig, ook door de paarse streep"). Alleen rij 20 tot 22 van voren.
Kaak loopt schuin toe zoals bij haar mal Hex Maniac. A: paars stopt boven de kaak. B: paars loopt door zoals het was."""
import os, sys, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,'ow'); import r2
os.makedirs('ow/r3',exist_ok=True)
i=Image.open('ow/r2/siouxsie.png'); a=np.array(i)
for n,r20,r21 in (('A',[13,7,1,1,1,1,7,13],[13,13,7,7,7,7,13,13]),('B',[3,7,1,1,1,1,7,3],[3,13,7,7,7,7,13,3]),('C',[13,2,1,1,1,1,2,13],[13,7,2,2,2,2,7,13])):
    b=a.copy(); b[20,4:12]=r20; b[21,4:12]=r21
    if n=='C': b[22,6:10]=[7,7,7,7]   # donkere hals onder de lichte kin, anders lopen kin en schouders in elkaar
    o=Image.fromarray(b,'P'); o.putpalette(i.getpalette()); o.save(f'ow/r3/siouxsie_{n}.png',bits=4)
L=[('Ronde 2','ow/r2/siouxsie.png'),('A: ronde kaak, paars stopt erboven','ow/r3/siouxsie_A.png'),('B: ronde kaak, paars loopt door','ow/r3/siouxsie_B.png'),('C: kin zoals Hex Maniac','ow/r3/siouxsie_C.png'),('Hex Maniac (Emerald)','../../../../graphics/object_events/pics/people/hex_maniac.png')]
s=18; W=Image.new('RGB',(5*(16*s+16)+16,22*s+110),(235,240,232)); d=ImageDraw.Draw(W)
for j,(t,p) in enumerate(L):
    x=16+j*(16*s+16); q=r2.rgb(p); d.text((x,8),t,fill=(0,0,0)); W.paste(q.crop((0,4,16,26)).resize((16*s,22*s),0),(x,26)); W.paste(q.crop((0,0,48,26)).resize((144,78),0),(x,22*s+30))
W.save('ow/vel_r3_siouxsie.png')
