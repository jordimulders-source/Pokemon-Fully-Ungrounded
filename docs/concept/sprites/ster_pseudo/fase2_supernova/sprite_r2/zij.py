# hulpje: voorbeeld (8x) naast het model op dezelfde maat. Gebruik: python3 zij.py prev.png uit.png
import sys, numpy as np; from PIL import Image
p=Image.open(sys.argv[1]); m=Image.open('../model/model.png').convert('RGB'); a=np.asarray(m); ys,xs=np.where(a.min(2)<225)
mc=m.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)).resize(p.size,Image.LANCZOS)
W=Image.new('RGB',(p.width*2+10,p.height),(255,255,255)); W.paste(p,(0,0)); W.paste(mc,(p.width+10,0)); W.save(sys.argv[2])
