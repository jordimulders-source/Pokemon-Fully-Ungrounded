"""Blonde man (pasjes School Kid) en blonde vrouw (pasjes May): ogen als sombrero en gele muts (1x2, zwart, voor kolom 6 en 9, opzij kolom 5), stand verder uit r1. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; G='graphics/object_events/pics/people/'
# ogen: (frame, rij, tekst)
MAN=dict(k='m1',naam='Blonde man',ref=('School Kid','school_kid_m.png'),hoofd=23,
 oog=[(0,19,".d5953f33f3595d."),(0,20,"..d553f33f355d.."),(2,19,"..d33f34389ffff."),(2,20,"..d33f393899d...")],
 pas=[["...ca255552ac3d.","..c77b2aa2a7c5d.","..d1c7b67771c...","..d33f2b6b1f....","..d35fb66dbf....","...ddeeeeeef....",".....ffe666f....",".......f112f....","........fff....."],
 [".d3ca255552ac...",".d5c7b2aa2a77c..","...c17b6777c1d..","....f12b6bf33d..","....fb66dbf53d..","....feeeeeedd...","....f666eff.....","....f211f.......",".....fff........"],
 ["...ca2dddd2ac3d.","..c77a2222b7c5d.","..d1c7aa6b71c...","..d33fdd6b2f....","..d35f6bd66f....","...ddbbeeeef....",".....ffeeebf....",".......f222f....","........fff....."],
 [".d3ca2dddd2ac...",".d5c7a2222b77c..","...c17aa6b7c1d..","....fd6b22f33d..","....f6bd66f53d..","....fbbeeeedd...","....fbeeeff.....","....f222f.......",".....fff........"],
 ["....dd5522a.....",".....a27722a....","....dbc117ca....","....d3351c7d....","...f6d53d66bf...","...fe6dd6bbeef..","...f1eeeeee66f..","....ff...f12f...","..........ff...."],
 ["....dd5522a.....",".....a27722a....","....dbc7c72a....","....d1c1533d....","...f66d553d6f...","..f1e66ddbeeef..","..f12eeeee666f..","...f1ff...fff...","....ff.........."]])
VROUW=dict(k='v1',naam='Blonde vrouw',ref=('May','may/walking.png'),hoofd=23,
 oog=[(0,18,"..b373f33f373b.."),(0,19,"...e73f33f37e..."),(2,18,"..e33f38e8558b.."),(2,19,"..e33f373e888b..")],
 pas=[["..f3f3a6633f....","..f3fc9799c9f...","...f9ccc7cf3f...","....f2333f33f...","....f21122a7f...","....f1771aaf....",".....f99fff.....",".....f22f.......","......ff........"],
 ["....f3a6633f3f..","...f9c9799cf3f..","...f3fcc7cc9f...","...f33f333a7f...","....f21122a7f...","....ffa177aaf...",".....fff99f.....",".......f22f.....","........ff......"],
 ["....f3333a3f....","...f99997999f...","...f9cc7ccf3f...","...ff7a333f33f..","...f7a12211e3f..","...faa1771ff....","....f999fff.....",".....f22f.......","......ff........"],
 ["....f3333a3f....","...f99997999f...","...f3fc7ccc9f...","..f33fa3332ff...","..f3e7a12211f...","...faaa1771f....",".....fff999f....",".......f22f.....","........ff......"],
 ["....eee76eb.....",".....e699e......","....c7c99cf.....","...f33acf77f....","....f1122a77f...","..f179999aaaf...","...f7999999c7f..","....ff...f17f...","..........ff...."],
 ["....eee76eb.....",".....e699e......","....c7c9ccf.....","....cc7f33f.....","....f12f33a7f...","..f7199999aaff..","..f1799999cc7f..","...f77f...fff...","....ff.........."]])
BG=(136,192,112); r=lambda l:[0 if c=='.' else int(c,16) for c in l]
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(n): x=Image.open(n); return beeld(np.array(x)[:,:144],x.getpalette())
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); s=7; h=24*s+6; X=140
for P in (MAN,VROUW):
    i=Image.open(D+P['k']+'_overworld_r1.png'); A=np.array(i); pal=i.getpalette()[:48]; F=[A[:,k*16:k*16+16].copy() for k in range(3)]
    for k,y,l in P['oog']: assert len(l)==16; F[k][y]=r(l)
    U=list(F)
    for j,p in enumerate(P['pas']):
        assert len(p)==9 and all(len(l)==16 for l in p),(P['k'],j,[len(l) for l in p])
        m=np.zeros((32,16),int); m[1:23]=F[j//2][:22]; m[23:]=[r(l) for l in p]; U.append(m)
    S=np.hstack(U).astype('uint8'); o=Image.fromarray(S,'P'); o.putpalette(pal); o.save(D+P['k']+'_overworld_r2.png',bits=4)
    L=[('Brendan',off(G+'brendan/walking.png')),(P['ref'][0],off(G+P['ref'][1])),('Oud (r1)',off(D+P['k']+'_overworld_r1.png')),('Nieuw (r2)',beeld(S,pal))]; fr=[]
    for t in range(4):
        W=Image.new('RGB',(4*17*s+X,4*h),BG); d=ImageDraw.Draw(W)
        for j,(n,v0) in enumerate(L):
            d.text((8,j*h+80),n,font=f,fill=(0,0,0))
            for k,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8),(2,7,2,8))):
                v=v0[8:32,q[t]*16:q[t]*16+16]; v=v[:,::-1] if k==3 else v
                W.paste(Image.fromarray(v).resize((16*s,24*s),0),(X+k*17*s,j*h))
        fr.append(W)
    nm=P['naam'].lower().replace(' ','_'); fr[0].save(D+nm+'_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
    W=Image.new('RGB',(X+9*17*s,4*h),BG); d=ImageDraw.Draw(W)
    for j,(n,v) in enumerate(L):
        d.text((8,j*h+80),n,font=f,fill=(0,0,0))
        for k in range(9): W.paste(Image.fromarray(v[8:32,k*16:k*16+16]).resize((16*s,24*s),0),(X+k*17*s,j*h))
    W.save(D+nm+'_frames.png')
# ogenvel: alle vier, voor en opzij
s=14; W=Image.new('RGB',(4*(33*s+10),24*s+30),BG); d=ImageDraw.Draw(W)
for j,(n,p) in enumerate((('Sombrero',B+'af/m2_overworld.png'),('Gele muts',B+'af/m3_overworld.png'),('Blonde man',D+'m1_overworld_r2.png'),('Blonde vrouw',D+'v1_overworld_r2.png'))):
    v=off(p); d.text((j*(33*s+10)+8,6),n,font=f,fill=(0,0,0))
    for q,k in enumerate((0,2)): W.paste(Image.fromarray(v[8:32,k*16:k*16+16]).resize((16*s,24*s),0),(j*(33*s+10)+q*16*s,28))
W.save(D+'ogen_vier.png')
