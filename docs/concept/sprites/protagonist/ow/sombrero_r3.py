"""Sombrero r3: hoofd en hoed van ronde 1 (goede hoed, kleuren, schaduw) op het korte lijf van ronde 2 (bouw Bug Catcher), alles in het palet van ronde 1. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/protagonist/ow/'
i=Image.open(D+'m2_overworld_r1.png'); R1=np.array(i)[:,:48]; pal=i.getpalette()[:48]
LIJF=[["..d882ddddc88d..",".d8cd828888dc8d.",".d5cd263226dd5d.","..dddc88cc2239..","....f444449239..","...f44bffb499...","...f56affa65f...","....fff..fff...."],
      ["..d888ffff288d..",".d8cd888228dc8d.",".d5dd823888dc5d.","..922388cccddd..","..932944444f....","...994bffb44f...","...f6aaffaa6f...","....fff..fff...."],
      [".....dddd8ff....","....d8888dcd....","....d6d88dcd9...","....d8d55d229...",".....b4dd4339...",".....f444bf.....","....f5655af.....",".....fffff......"]]
S=np.zeros((32,48),int)
for k in range(3):
    S[12:23,k*16:k*16+16]=R1[8:19,k*16:k*16+16]; S[23:31,k*16:k*16+16]=[[0 if c=='.' else int(c,16) for c in l] for l in LIJF[k]]
o=Image.fromarray(S.astype('uint8'),'P'); o.putpalette(pal); o.save(D+'m2_stil_r3.png',bits=4)
def beeld(a,p): q=np.array((p+[0]*48)[:48]).reshape(-1,3); q[0]=(150,200,140); return q[a].astype('uint8')
b=Image.open('graphics/object_events/pics/people/brendan/walking.png'); r2=np.load('docs/concept/sprites/protagonist/ow/m2_r2_raster.npy').astype('uint8').copy(); r2[r2.min(2)>240]=(150,200,140)
s=9; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(2*(3*17*s+20),2*(25*s+34)),(150,200,140)); d=ImageDraw.Draw(W)
for j,(t,v) in enumerate((('Brendan',beeld(np.array(b)[:,:48],b.getpalette())),('Ronde 1 (te lang)',beeld(R1,pal)),('Ronde 2 (jouw nieuwe)',r2),('Ronde 3: hoofd r1 + lijf r2',beeld(S,pal)))):
    x=10+j%2*(3*17*s+20); y=j//2*(25*s+34); d.text((x,y+4),t,font=f,fill=(0,0,0))
    for k in range(3): W.paste(Image.fromarray(v[7:32,k*16:k*16+16]).resize((16*s,25*s),0),(x+k*17*s,y+28))
W.save(D+'vel_m2_r3.png')
