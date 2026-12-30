# vel: r1 8x | model (natief raster, 4x = zelfde schaal) | 1x en 2x op licht/donker | close-ups 12x kop+handjes en vals oog
import numpy as np; from PIL import Image, ImageDraw
from palet import PAL, rgb
S=np.load('sprite.npy'); SB=np.load('sprite_B.npy'); N=np.load('natief.npy'); NP=np.load('natief_pal.npy')
from kaart import s2n
LICHT=(240,240,236); DONK=(40,40,56)
def nat(r0,r1,c0,c1,s):
    n=N[max(r0,0):r1,max(c0,0):c1]; b=np.full(n.shape+(3,),240,'uint8'); b[n>=0]=NP[n[n>=0]]
    return Image.fromarray(b).resize((n.shape[1]*s,n.shape[0]*s),Image.NEAREST)
def mrk(y,x): return s2n(y+9,x)[0]   # sprite (na verschuiving) -> natieve cel
A=rgb(S,8,bg=LICHT); M=nat(0,109,0,99,4)
def close(Sx,y0,y1,x0,x1,s=12):
    a=np.array(PAL,'uint8')[Sx[y0:y1,x0:x1]]; a[Sx[y0:y1,x0:x1]==0]=LICHT
    im=Image.fromarray(a).resize(((x1-x0)*s,(y1-y0)*s),Image.NEAREST)
    r0,c0=mrk(y0,x0); r1,c1=mrk(y1-1,x1-1); m=nat(r0,r1+2,c0,c1+2,s//2)
    return im,m
k1,k2=close(S,18,38,10,30); kb,_=close(SB,18,38,10,30); v1,v2=close(S,10,24,32,52)
W=Image.new('RGB',(A.width+M.width+30, 512+30+max(k1.height,v1.height)+40+140),(255,255,255)); d=ImageDraw.Draw(W)
W.paste(A,(0,20)); W.paste(M,(A.width+30,20)); d.text((4,4),'r1 (8x)',fill=0); d.text((A.width+34,4),'model, natief raster (zelfde schaal)',fill=0)
y=512+40; x=0
for im,t in ((k1,'kop+handjes r1 (12x)'),(kb,'variant B: ogen = kale reductie (glans linksboven)'),(k2,'model'),(v1,'vals oog r1 (12x)'),(v2,'model')):
    W.paste(im,(x,y+14)); d.text((x+2,y),t,fill=0); x+=im.width+14
y=y+14+max(k1.height,v1.height)+16; x=0
for bg in (LICHT,DONK):
    for s in (1,2):
        W.paste(rgb(S,s,bg=bg),(x,y)); x+=64*s+12
W.paste(rgb(SB,2,bg=LICHT),(x+20,y)); d.text((x+20,y+130),'B (2x)',fill=0)
W.save('vel.png'); print(W.size)
