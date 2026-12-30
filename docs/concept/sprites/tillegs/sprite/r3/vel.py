# vel r3: r3 | r2 | model (natief raster) op 8x, naast Skinguin en Princadee (8x); 1x en 2x op licht en donker.
import numpy as np, sys; from PIL import Image, ImageDraw
src=sys.argv[1] if len(sys.argv)>1 else 'langpootmug.png'
L=(240,240,236); D=(40,40,56)
def rgba(path):
    im=Image.open(path); t=im.info.get('transparency',0); a=np.array(im); p=np.array(im.getpalette()[:768]).reshape(-1,3)
    out=np.zeros((64,64,4),'uint8'); out[...,:3]=p[a]; out[...,3]=np.where(a==t,0,255); return Image.fromarray(out)
def op(im,s,bg):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
r3=rgba(src); r2=rgba('../r2/langpootmug.png')
N=np.load('../r2/natief.npy'); NP=np.load('../r2/natief_pal.npy')
m=np.full(N.shape+(3,),240,'uint8'); m[N>=0]=NP[N[N>=0]]; M=Image.fromarray(m).resize((99*4,109*4),Image.NEAREST)
crop=(4,4,60,58)
A=op(r3.crop(crop),8,L); B=op(r2.crop(crop),8,L)
S1=op(rgba('../../../skinguin/af/skinguin.png'),5,L); S2=op(rgba('../../../princadee/af/princadee.png'),5,L)
W=Image.new('RGB',(A.width*2+M.width+S1.width+S2.width+100,A.height+200),(255,255,255)); d=ImageDraw.Draw(W)
x=0
for im,t in ((A,'r3 (8x)'),(B,'r2 (8x)'),(M,'model (natief raster)'),(S1,'maatstaf Skinguin (5x)'),(S2,'maatstaf Princadee (5x)')):
    W.paste(im,(x,16)); d.text((x+2,2),t,fill=0); x+=im.width+20
y=A.height+30; x=0
for bg in (L,D):
    for s in (1,2):
        W.paste(op(r3,s,bg),(x,y)); x+=64*s+12
    x+=20
d.text((x,y),'r3 op 1x en 2x, licht en donker',fill=0)
W.save('vel.png'); print(W.size)
