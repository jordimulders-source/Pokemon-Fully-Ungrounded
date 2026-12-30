# hulpje r3: voorstel barstkleur per cel uit het model: aandeel >= DREMPEL -> barst, tint = dichtstbijzijnde van 8/9/a/b/c/d
# op de gemiddelde helderheid van de barstpixels in de cel. Print r2 | voorstel.
import sys, numpy as np; from PIL import Image; from geo import s2m, G
x0,y0,x1,y1=map(int,sys.argv[1:5]); DR=float(sys.argv[5]) if len(sys.argv)>5 else .5
m=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float); L=m@[.299,.587,.114]
p=Image.open('../sprite_r2/sprite_r2.png'); a=np.array(p); pal=np.array(p.getpalette()[:48]).reshape(16,3)@[.299,.587,.114]
T=[8,9,10,11,12,13]
def voorstel(y,x):
    ya,xa=s2m(y,x); yb,xb=s2m(y+1,x+1); sl=(slice(int(round(ya)),int(round(yb))),slice(int(round(xa)),int(round(xb))))
    g=G[sl]; b=(g=='O')|(g=='Y')|(g=='R')
    if b.mean()<DR: return None
    l=L[sl][b].mean(); return T[int(np.argmin([abs(pal[t]-l) for t in T]))]
for y in range(y0,y1+1):
    r=''.join('%x'%a[y,x] if a[y,x] else '.' for x in range(x0,x1+1))
    v=''.join(('%x'%voorstel(y,x)) if voorstel(y,x) is not None else '-' for x in range(x0,x1+1))
    print('%2d %s   %s'%(y,r,v))
