"""Sombrero r4 A (gekozen door Jordi): loopframes op de pasjes van de Bug Catcher (hoofd 1 pixel lager, een been eronder, het andere weg, armen zwaaien). Uit de repo-root."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/protagonist/ow/'; G='graphics/object_events/pics/people/'
i=Image.open(D+'m2_stil_r4a.png'); A=np.array(i); pal=i.getpalette()[:48]
LEEG='.'*16
# rij 23-31 per pas: voor 1/2, achter 1/2, opzij 1/2 (tas blijft aan zijn eigen kant)
PAS=[[".d5fedaaaadef...",".d5c82dddd8cd...","..dc882888c8d...","...dc2626d55d...","...fdc88cda5d9..","....f444442239..","....f44bff99....","....f56af.......",".....fff........"],
     ["...fedaaaadef5d.","...dc2dddd88c5d.","...d8c828888cd..","...d55d2622239..","...d5adc882239..","....f44444399...",".....fffb44f....",".......fa65f....","........fff....."],
     [".d5fffefeefff...",".d5c88ffff2cd...","..dc8888288cd...","..9228828cd55d..","..932288ccda5d..","...932944444f...","....f44bfff.....","....f6aaf.......",".....fff........"],
     ["...fffefeefff5d.","...dc8ffff28c5d.","...d8c888288cd..","..d55d88288cd...","..d5ad228ccdf...","..9322944444f...","...99fffb44f....",".......faa6f....","........fff....."],
     ["....ddaaaeefeff.",".....dddd8ff....","....d82888cd....","....d68d55dd9...","...f4dddaad229..","..ff444ff44b39..","..f5644bff44af..","...f5af...f6ff..","....ff.........."],
     ["....ddaaaeefeff.",".....dddd8ff....","....d8dd88cd....","...dd55d8cd9....","..ffd5addd229...","..ff4b44ff4b39..","..f6fb44444a5f..","...ff....f6af...","..........ff...."]]
F=[A[:,k*16:k*16+16] for k in range(3)]; U=list(F)
for j,p in enumerate(PAS):
    m=np.zeros((32,16),int); m[12:23]=F[j//2][11:22]; assert all(len(l)==16 for l in p),(j,[len(l) for l in p])
    m[23:32]=[[0 if c=='.' else int(c,16) for c in l] for l in p]; U.append(m)
S=np.hstack(U); o=Image.fromarray(S.astype('uint8'),'P'); o.putpalette(pal); o.save(D+'m2_overworld_r4.png',bits=4)
BG=(136,192,112)
def beeld(a,p): q=np.array((p+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(n): x=Image.open(G+n); return beeld(np.array(x)[:,:144],x.getpalette())
L=[('Brendan',off('brendan/walking.png')),('Bug Catcher',off('bug_catcher.png')),('Sombrero',beeld(S,pal))]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); s=8; fr=[]
for t in range(4):
    W=Image.new('RGB',(3*(17*3*s//1)//1+40,24*s+40),BG); W=Image.new('RGB',(4*17*s+150,3*(24*s+6)),BG); d=ImageDraw.Draw(W)
    for j,(n,r) in enumerate(L):
        y=j*(24*s+6); d.text((8,y+90),n,font=f,fill=(0,0,0))
        for k,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8),(2,7,2,8))):
            v=r[8:32,q[t]*16:q[t]*16+16]; v=v[:,::-1] if k==3 else v; W.paste(Image.fromarray(v).resize((16*s,24*s),0),(145+k*17*s,y))
    fr.append(W)
fr[0].save(D+'sombrero_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
s=7; W=Image.new('RGB',(140+9*17*s,3*25*s),BG); d=ImageDraw.Draw(W)
for j,(n,r) in enumerate(L):
    d.text((6,j*25*s+80),n,font=f,fill=(0,0,0))
    for k in range(9): W.paste(Image.fromarray(r[8:32,k*16:k*16+16]).resize((16*s,24*s),0),(140+k*17*s,j*25*s))
W.save(D+'sombrero_frames.png')
