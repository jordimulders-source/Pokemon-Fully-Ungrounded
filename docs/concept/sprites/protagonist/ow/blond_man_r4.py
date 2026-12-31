"""Blonde man r4 (versie D): hoofd van r3 B, kleren in hele vlakken zoals zijn front en rug (turquoise hoodie, wit, oranje, diagonale riem, blote benen) in plaats van losse pixels; aanleiding: meet_emerald.py (losse pixels op het lijf 32%, Emerald 12-28%). Uit de repo-root."""
import numpy as np, importlib.util
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'
S=[["...c72555527c...","..c7776677777c..",".d31c777667c13d.",".d35f111166f53d.","..dfb6666bbbbd..","...feeeeeeeedf..","...f35effe53f..."],
   ["...c22dddd22c...","..c77a2222667c..",".d31c7aa667c13d.",".d35f166111f53d.","..dbbb6666bbfd..","...fbbeeeeeef...","...f35effe53f..."],
   ["....dd5522a.....",".....c77772a....","....cc7117ca....","....d6633bdd....","....dbb55b66d...",".....feeedbbf...",".....f355eff...."]]
P=[["...c72555527c3d.","..c777667777c5d.","..d1c7776671c...","..d33f11166f....","..d35f66bbbf....","...ddeeeeeef....",".....ffe335f...."],
   [".d3c72555527c...",".d5c777667777c..","...c1777667c1d..","....f11166f33d..","....f66bbbf53d..","....feeeeeedd...","....f533eff....."],
   ["...c22dddd22c3d.","..c77a222267c5d.","..d1c7aa6671c...","..d33f16611f....","..d35bb666bf....","...dbbeeeeef....",".....ffe553f...."],
   [".d3c22dddd22c...",".d5c7a2222667c..","...c17aa667c1d..","....f16611f33d..","....bb666bf53d..","....fbbeeeedd...","....f355eff....."],
   ["....dd5522a.....",".....c77772a....","....cc7117ca....","....d33166bd....","...f6d55b66bf...","...feeeedbbeef..","...f15eeeee35f.."],
   ["....dd5522a.....",".....c77772a....","....cc77117a....","....d66b133d....","...f66b553d6f...","..f1eeeeddeeef..","..f12eeeee355f.."]]
BG=(136,192,112); r=lambda l:[0 if c=='.' else int(c,16) for c in l]
i=Image.open(D+'m1_overworld_r3b.png'); A=np.array(i); p=i.getpalette()[:48]
for f,L in enumerate(S+P):
    y=22 if f<3 else 23
    for j,l in enumerate(L): assert len(l)==16,(f,j,len(l)); A[y+j,f*16:f*16+16]=r(l)
o=Image.fromarray(A,'P'); o.putpalette(p); o.save(D+'m1_overworld_r4d.png',bits=4)
def off(n): x=Image.open(n); q=np.array((x.getpalette()+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[np.array(x)[:,:144]].astype('uint8')
R=[('School Kid',off('graphics/object_events/pics/people/school_kid_m.png')),('Oud',off(D+'voor_consistentie/m1.png'))]+[('Versie '+k.upper(),off(D+f'm1_overworld_r{n}{k}.png')) for n,k in ((3,'a'),(3,'b'),(3,'c'),(4,'d'))]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); s=7; h=24*s+6; X=115; W=Image.new('RGB',(X+9*17*s,len(R)*h),BG); d=ImageDraw.Draw(W); fr=[]
for j,(n,v) in enumerate(R):
    d.text((8,j*h+80),n,font=f,fill=(0,0,0))
    for q in range(9): W.paste(Image.fromarray(v[8:32,q*16:q*16+16]).resize((16*s,24*s),0),(X+q*17*s,j*h))
W.save(D+'blonde_man_r4_frames.png')
sp=importlib.util.spec_from_file_location('m',D+'meet_emerald.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
print('D',[round(x) for x in m.meet(D+'m1_overworld_r4d.png')])
