"""Vlechten (v3) en baret (v4) r2: Gemini-model exact (lees_r2.py v3 v4), loopframes op de pasjes van Lass en Rocket Grunt (vrouw). Ogen 1x2 zwart, voor kolom 6 en 9, opzij kolom 5. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; G='graphics/object_events/pics/people/'
V3=[["ef.6228dd8223.fe","..823236632328..","..d62311328328..","..d6cba66ab5386d","...d7447444956d.","...c444c744bdd..","...c747cc7cf....","...fd6dfff......","....fff........."],
 ["ef.6228dd8223.fe","..823236632328..","..82382311326d..","d683cba66ab56d..",".d6c74474449d...","..ddc4447447b...","....fc7cc747c...","......fffd6df...",".........fff...."],
 ["ef.8232222328.fe","..823233332328..","..d623222238328.","..d65aaaaaac386d","...9944444476d..","...b747777cdd...","...c744cc7cf....","...fdddfff......","....fff........."],
 ["ef.8232222328.fe","..823233332328..",".823832222326d..","d68b5aaaaaa6d...","..d6594444447d..","...ddc777747c...","....fc7cc447c...","......fffdddf...",".........fff...."],
 [".....d322228..fe","....82232328....","....82238228....","....d682228c....","....dd74474c....","...cc44cc447c...","..f6dc7cc77cdf..","...ffff..fddf...","..........ff...."],
 [".....d322228..fe","....82232328....","....82382228....",".....838228d....",".....c74476d....","....c447c447c...","..f6dc7cc47cdf..","..fddf....fff...","...ff..........."]]
V4=[["..dbe8c11d8ebd..","...e8c6ca6c8e...","..e8c88ad88c8e..","..911e8bde8e19..","..92f7bd77e129..","...9fbb77a7f9...","....f13ddddf....","....fbbffff.....",".....ff........."],
 ["..dbe8c11d8ebd..","...e8c6ca6c8e...","..e8c88ad88c8e..","..91e8bde8e119..","..921bd77eed29..","...9f7b77aaf9...","....fdddd31f....",".....ffffbbf....",".........ff....."],
 ["..dddbabaaaddd..","...e8dddddd8e...","..e88ccdbcc88e..","..913ecccdbe39..","..92daeeedb329..","...9f7a77aaf9...","....f13ddddf....","....fbbffff.....",".....ff........."],
 ["..dddbabaaaddd..","...e8dddddd8e...","..e88ccdbcc88e..","..93eccdbce319..","..923aeeedbf29..","...9fd7a77af9...","....fdddd31f....",".....ffffbbf....",".........ff....."],
 [".....dcccdb7ad..",".....e888cddd...","....e8c88ce.....","...e18e8cece....","...22deeede.....","....d777ddad....","...fbb11d11f....","...ffff..fbbf...","..........ff...."],
 [".....dcccdb7ad..",".....e888cddd...","....e8c88ce.....","....e8ce811e....","....eeedd22e....","....d777ddad....","....f11d11bbf...","...fbbf..ffff...","....ff.........."]]
BG=(136,192,112); r=lambda l:[0 if c=='.' else int(c,16) for c in l]
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(n): x=Image.open(n); return beeld(np.array(x)[:,:144],x.getpalette())
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); s=7; h=24*s+6; X=150; R=[]
for k,naam,ref,pas in (('v3','Vlechten','lass.png',V3),('v4','Baret','rocket_f.png',V4)):
    i=Image.open(D+k+'_stil_r2.png'); A=np.array(i); pal=i.getpalette()[:48]
    if k=='v3': w=A==1; w[24,7:9]=False; A[w]=0 # wit naast de figuur is achtergrond, alleen het topje blijft
    else: A[18:20,[6,9,37]]=15 # onderste oogpixel zwart
    F=[A[:,j*16:j*16+16] for j in range(3)]; U=list(F)
    for j,p in enumerate(pas):
        assert len(p)==9 and all(len(l)==16 for l in p),(k,j,[len(l) for l in p])
        m=np.zeros((32,16),int); m[1:23]=F[j//2][:22]; m[23:]=[r(l) for l in p]; U.append(m)
    S=np.hstack(U).astype('uint8'); o=Image.fromarray(S,'P'); o.putpalette(pal); o.save(D+k+'_overworld_r2.png',bits=4)
    R+=[(ref[:-4].replace('_f',' grunt').capitalize(),off(G+ref)),(naam,beeld(S,pal))]
W=Image.new('RGB',(X+9*17*s,4*h),BG); d=ImageDraw.Draw(W); fr=[]
for j,(n,v) in enumerate(R):
    d.text((8,j*h+80),n,font=f,fill=(0,0,0))
    for q in range(9): W.paste(Image.fromarray(v[8:32,q*16:q*16+16]).resize((16*s,24*s),0),(X+q*17*s,j*h))
W.save(D+'vlechten_baret_frames.png')
for t in range(4):
    W=Image.new('RGB',(4*17*s+X,4*h),BG); d=ImageDraw.Draw(W)
    for j,(n,v0) in enumerate(R):
        d.text((8,j*h+80),n,font=f,fill=(0,0,0))
        for k,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8),(2,7,2,8))):
            v=v0[8:32,q[t]*16:q[t]*16+16]; v=v[:,::-1] if k==3 else v; W.paste(Image.fromarray(v).resize((16*s,24*s),0),(X+k*17*s,j*h))
    fr.append(W)
fr[0].save(D+'vlechten_baret_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
