from PIL import Image; import numpy as np
M=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
s,ox,oy=10.3,235,259
def cell(y,x):
    y0=oy+(y-16)*s; x0=ox+(x-10)*s
    blk=M[int(round(y0)):int(round(y0+s)),int(round(x0)):int(round(x0+s))].reshape(-1,3)
    fg=blk[blk.min(1)<225]
    return fg.mean(0) if len(fg) else None, len(fg)/len(blk)
def lum(c): return 0.299*c[0]+0.587*c[1]+0.114*c[2]
