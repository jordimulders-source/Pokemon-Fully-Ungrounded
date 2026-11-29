# vel r2: r2 8x | r1 8x | model (natief, zelfde schaal) ; close-ups 12x kop+handjes r2 | r1 | model ; knieen 8x ; 1x/2x licht/donker
import numpy as np; from PIL import Image, ImageDraw
from palet import rgb
from close import close
N=np.load('natief.npy'); NP=np.load('natief_pal.npy')
S2=np.load('sprite.npy'); S1=np.array(Image.open('../r1/langpootmug.png'))
L=(240,240,236); D=(40,40,56)
m=np.full(N.shape+(3,),240,'uint8'); m[N>=0]=NP[N[N>=0]]; M=Image.fromarray(m).resize((99*4,109*4),Image.NEAREST)
A=rgb(S2[4:58,6:58],8,bg=L); B=rgb(S1[4:58,6:58],8,bg=L)
k2,km=close(S2,18,38,10,30); k1,_=close(S1,18,38,10,30)
W=Image.new('RGB',(A.width*2+M.width+60,A.height+30+k2.height+30+150),(255,255,255)); d=ImageDraw.Draw(W)
x=0
for im,t in ((A,'r2 (8x)'),(B,'r1 (8x)'),(M,'model (natief raster, zelfde schaal)')):
    W.paste(im,(x,16)); d.text((x+2,2),t,fill=0); x+=im.width+20
y=A.height+40; x=0
for im,t in ((k2,'kop+handjes r2 (12x)'),(k1,'r1'),(km,'model')):
    W.paste(im,(x,y+14)); d.text((x+2,y),t,fill=0); x+=im.width+20
y+=k2.height+30; x=0
for bg in (L,D):
    for s in (1,2):
        W.paste(rgb(S2,s,bg=bg),(x,y)); x+=64*s+12
W.save('vel.png'); print(W.size)
