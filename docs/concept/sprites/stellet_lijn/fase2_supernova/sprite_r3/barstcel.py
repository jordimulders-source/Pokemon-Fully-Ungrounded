# hulpje r3: per spritecel: aandeel gloeiende barst (O/Y/R) in %, en helderheid van het lichtste kwart van die barstpixels
import sys, numpy as np; from PIL import Image; from geo import s2m, G
x0,y0,x1,y1=map(int,sys.argv[1:5])
m=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float); L=m@[.299,.587,.114]
a=np.array(Image.open(sys.argv[5] if len(sys.argv)>5 else '../sprite_r2/sprite_r2.png'))
print('    '+''.join('%9d'%x for x in range(x0,x1+1)))
for y in range(y0,y1+1):
    s='%2d  '%y
    for x in range(x0,x1+1):
        ya,xa=s2m(y,x); yb,xb=s2m(y+1,x+1); sl=(slice(int(round(ya)),int(round(yb))),slice(int(round(xa)),int(round(xb))))
        g=G[sl]; b=(g=='O')|(g=='Y')|(g=='R'); f=b.mean()
        hl=np.sort(L[sl][b])[-max(1,b.sum()//4):].mean() if b.sum()>3 else 0
        s+='  %x%3d/%3d'%(a[y,x],round(100*f),hl)
    print(s)
