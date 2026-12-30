# Zoekt in alle Gen 3-sprites (anim_front_gba.png, frame 1) donkere ogen met glans: witte pixel (lum>200) waarvan de
# 5x5-omgeving voor >=55% donker is (lum<110); het oog = donkere component rond die pixel (+ glans). Houdt ogen van
# 5-7 breed en 5-7 hoog. Uit: kandidaten.png (16x, met naam) en lijst.
import numpy as np, glob, os; from PIL import Image, ImageDraw
from scipy import ndimage
G='/home/user/Pokemon-Fully-Ungrounded/graphics/pokemon/'
res=[]
for p in sorted(glob.glob(G+'*/anim_front_gba.png')):
    d=os.path.dirname(p); n=os.path.basename(d)
    try:
        a=np.array(Image.open(p))[:64]
        P=np.array([[int(v) for v in l.split()] for l in open(d+'/normal_gba.pal').read().split('\n')[3:19]])
    except Exception: continue
    lum=P@[.299,.587,.114]; L=np.where(a>0,lum[a],255)
    dark=L<110; gezien=set()
    for y,x in zip(*np.where((L>200)&(a>0))):
        if y<2 or x<2 or y>61 or x>61: continue
        if dark[y-2:y+3,x-2:x+3].mean()<0.55: continue
        m=dark.copy(); m[y,x]=True
        lab,_=ndimage.label(m); c=lab[y,x]; ys,xs=np.where(lab==c)
        h=ys.max()-ys.min()+1; w=xs.max()-xs.min()+1
        key=(ys.min(),xs.min())
        if key in gezien or not(5<=w<=7 and 5<=h<=7): continue
        gezien.add(key); res.append((n,int(ys.min()),int(xs.min()),int(w),int(h)))
print(len(res))
for r in res: print(*r)
S=12; W=Image.new('RGB',(10*(11*S+6),((len(res)+9)//10)*(11*S+16)),(255,255,255)); dr=ImageDraw.Draw(W)
for k,(n,y0,x0,w,h) in enumerate(res):
    d=G+n; a=np.array(Image.open(d+'/anim_front_gba.png'))[:64]
    P=np.array([[int(v) for v in l.split()] for l in open(d+'/normal_gba.pal').read().split('\n')[3:19]],'uint8')
    c=P[a[max(y0-2,0):y0+h+2,max(x0-2,0):x0+w+2]]
    im=Image.fromarray(c).resize((c.shape[1]*S,c.shape[0]*S),Image.NEAREST)
    X=(k%10)*(11*S+6); Y=(k//10)*(11*S+16); W.paste(im,(X,Y+12)); dr.text((X,Y),'%d %s'%(k,n),fill=0)
W.save('kandidaten.png')
