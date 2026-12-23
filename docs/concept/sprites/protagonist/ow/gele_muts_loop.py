"""Gele muts C (stilstaand goedgekeurd, zonder koffer): loopframes op de pasjes van Wally (lijf wijkt 3 pixels af). Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; G='graphics/object_events/pics/people/'
i=Image.open(B+'af/m3_overworld_stil.png'); A=np.array(i); pal=i.getpalette()[:48]
# rij 23-31; pas 2 van voor en achter is het spiegelbeeld van pas 1, net als bij Wally
V=["...d3dbbbbd3d9d.","..d3631dd136d9d.","..d396a11a63dd..","..d9bdaaaa3d....","..dbbdaaaa3d....","...dd3cccc3d....",".....ffccccf....",".......fd9df....","........fff....."]
R=["...d63333336d9d.","..d336666663d9d.","..d3363333363d..","..d9bd33336d....","..dbbd33336d....","...dd333333d....",".....ffccccf....",".......fdbdf....","........fff....."]
Z1=["....ddbbbbef....", ".....dddd36.....", "....d336d36.....", "....d33d99d.....", "....d36dbbd6....", "..f9cccd336cf...", "..f9dcccccc9df..", "...f9df..fff....", "....ff.........."]
Z2=["....ddbbbbef....", ".....dddd36.....", "....d3d6336.....", "....d99d336.....", "....dbbd3336....", "...fcccd336ccf..", "...fd9cccccc9f..", "....fff..fd9df..", "..........fff..."]
sp=lambda p:[l[::-1] for l in p]
F=[A[:,k*16:k*16+16] for k in range(3)]; U=list(F)
for j,p in enumerate((V,sp(V),R,sp(R),Z1,Z2)):
    assert all(len(l)==16 for l in p),(j,[len(l) for l in p])
    m=np.zeros((32,16),int); m[1:23]=F[j//2][:22]
    m[23:]=[[0 if c=='.' else int(c,16) for c in l] for l in p]; U.append(m)
S=np.hstack(U); o=Image.fromarray(S.astype('uint8'),'P'); o.putpalette(pal); o.save(D+'m3_overworld_r4.png',bits=4)
BG=(136,192,112)
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(n): x=Image.open(n); return beeld(np.array(x)[:,:144],x.getpalette())
L=[('Brendan',off(G+'brendan/walking.png')),('Wally',off(G+'wally.png')),('Oud (r1)',off(D+'m3_overworld_r1.png')),('Nieuw (r4)',beeld(S,pal))]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); s=7; h=24*s+6; fr=[]
for t in range(4):
    W=Image.new('RGB',(4*17*s+130,len(L)*h),BG); d=ImageDraw.Draw(W)
    for j,(n,r) in enumerate(L):
        d.text((8,j*h+80),n,font=f,fill=(0,0,0))
        for k,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8),(2,7,2,8))):
            v=r[8:32,q[t]*16:q[t]*16+16]; v=v[:,::-1] if k==3 else v
            W.paste(Image.fromarray(v).resize((16*s,24*s),0),(125+k*17*s,j*h))
    fr.append(W)
fr[0].save(D+'gele_muts_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
W=Image.new('RGB',(130+9*17*s,len(L)*h),BG); d=ImageDraw.Draw(W)
for j,(n,r) in enumerate(L):
    d.text((8,j*h+80),n,font=f,fill=(0,0,0))
    for k in range(9): W.paste(Image.fromarray(r[8:32,k*16:k*16+16]).resize((16*s,24*s),0),(125+k*17*s,j*h))
W.save(D+'gele_muts_frames.png')
