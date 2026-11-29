# hulpje r3: per spritecel 3x3 subcellen van het model, dichtstbijzijnde paletindex per subcel (vlakgemiddelde). python3 subcel.py x0 y0 x1 y1
import sys, numpy as np; from PIL import Image; from geo import s2m
x0,y0,x1,y1=map(int,sys.argv[1:5]); N=3
m=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
p=Image.open('../sprite_r2/sprite_r2.png'); pal=np.array(p.getpalette()[:48]).reshape(16,3).astype(float); a=np.array(p)
def idx(c):
    if c.min()>=225: return '.'
    d=((pal[1:15]-c)**2).sum(1); return '%x'%(np.argmin(d)+1)
for y in range(y0,y1+1):
    rows=['']*N
    for x in range(x0,x1+1):
        for sy in range(N):
            s=''
            for sx in range(N):
                ya,xa=s2m(y+sy/N,x+sx/N); yb,xb=s2m(y+(sy+1)/N,x+(sx+1)/N)
                c=m[int(round(ya)):int(round(yb)),int(round(xa)):int(round(xb))].reshape(-1,3).mean(0); s+=idx(c)
            rows[sy]+=s+'|'
    print('%2d '%y+' '.join('%3d '%x for x in range(x0,x1+1)) if y==y0 else '',end='\n' if y==y0 else '')
    for r in rows: print('   '+r)
    print('   '+' '.join(' %x  '%a[y,x] if a[y,x] else ' .  ' for x in range(x0,x1+1)),'<- r2 rij',y)
