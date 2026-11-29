# Hulpje: sprite-uitsnede op Z naast hetzelfde stuk model via de gelijkmatige afbeelding van resample.py (alleen weergave).
# Gebruik: python3 naast.py uit.png Z x0,y0,x1,y1 sprite1.png [sprite2.png ...]
import numpy as np, sys, resample as RS; from PIL import Image
out=sys.argv[1]; Z=int(sys.argv[2]); x0,y0,x1,y1=map(int,sys.argv[3].split(','))
m=Image.open('../model/model.png').convert('RGB')
P,PX,PY=5.12,4.0,4.25   # natief -> modelpixels: cel i begint op PX+(i-1)*P (natief.py begon bij k=-1)
def mod(yn,xn): return (PX+(xn-1)*P, PY+(yn-1)*P)
ny0=np.polyval(RS.CY,y0)-1; ny1=np.polyval(RS.CY,y1)-1; nx0=np.polyval(RS.CX,x0)-1; nx1=np.polyval(RS.CX,x1)-1
a0=mod(ny0,nx0); a1=mod(ny1,nx1)
mc=m.crop((int(a0[0]),int(a0[1]),int(a1[0]),int(a1[1]))).resize(((x1-x0)*Z,(y1-y0)*Z),Image.LANCZOS)
pans=[]
for p in sys.argv[4:]:
    im=Image.open(p); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3); r=pal[a].astype('uint8'); r[a==0]=255
    pans.append(Image.fromarray(r[y0:y1,x0:x1]).resize(((x1-x0)*Z,(y1-y0)*Z),Image.NEAREST))
pans.append(mc)
W=Image.new('RGB',(sum(p.width+8 for p in pans),pans[0].height),(190,190,190)); x=0
for p in pans: W.paste(p,(x,0)); x+=p.width+8
W.save(out)
