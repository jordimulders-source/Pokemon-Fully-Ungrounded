# hulpje: geindexeerde png(s) op 8x naast het model (zelfde maat), optioneel uitsnede x0,y0,x1,y1
import numpy as np, sys; from PIL import Image
def rgb(p,bg=(255,255,255)):
    im=Image.open(p); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3); r=pal[a].astype('uint8'); r[a==0]=bg; return r,a
ims=[]; box=None
for p in sys.argv[2:]:
    if ',' in p: box=list(map(int,p.split(','))); continue
    ims.append(rgb(p))
a=ims[0][1]; ys,xs=np.where(a>0)
m=Image.open('../model/model.png').convert('RGB'); ar=np.asarray(m); my,mx=np.where(ar.min(2)<225)
mc=m.crop((mx.min(),my.min(),mx.max()+1,my.max()+1)).resize(((xs.max()-xs.min()+1)*8,(ys.max()-ys.min()+1)*8),Image.LANCZOS)
M=Image.new('RGB',(512,512),(255,255,255)); M.paste(mc,(xs.min()*8,ys.min()*8))
panels=[Image.fromarray(r).resize((512,512),Image.NEAREST) for r,_ in ims]+[M]
if box: panels=[p.crop((box[0]*8,box[1]*8,box[2]*8,box[3]*8)) for p in panels]
W=Image.new('RGB',(sum(p.width+8 for p in panels),panels[0].height),(190,190,190)); x=0
for p in panels: W.paste(p,(x,0)); x+=p.width+8
W.save(sys.argv[1])
