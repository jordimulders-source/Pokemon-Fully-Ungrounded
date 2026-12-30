# Meet de breedte van linker en rechter voelspriet in het model: helderheidsprofiel loodrecht op de as
# (stap 1 modelpixel), in spritepixels omgerekend (spritebox x10-53, y7-54 zoals r4/model1x.py).
import numpy as np; from PIL import Image
a=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float); lum=a@[.299,.587,.114]
fg=np.abs(a-255).sum(2)>=30; ys,xs=np.where(fg); Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
sx=(X1-X0)/44; sy=(Y1-Y0)/48
def m(x,y): return X0+(x-10)*sx, Y0+(y-7)*sy
def prof(p0,p1,t):   # punt op de as (spritecoord) bij fractie t, profiel loodrecht
    (ax,ay),(bx,by)=m(*p0),m(*p1); cx,cy=ax+(bx-ax)*t, ay+(by-ay)*t
    d=np.array([bx-ax,by-ay]); d/=np.linalg.norm(d); n=np.array([-d[1],d[0]])
    out=[]
    for s in np.arange(-40,41,1.0):
        X,Y=cx+n[0]*s, cy+n[1]*s; out.append(lum[int(Y),int(X)])
    return np.array(out)
for naam,p0,p1 in (('links',(14.6,13.0),(16.6,18.5)),('rechts',(26.6,13.0),(21.4,18.5))):
    ws=[]
    for t in (0.2,0.35,0.5,0.65,0.8):
        p=prof(p0,p1,t); c=40
        # spriet = aaneengesloten deel rond de as met lum>=135 (licht) en de omlijning (<100) aan weerszijden
        l=c
        while l>0 and p[l-1]>=135: l-=1
        r=c
        while r<80 and p[r+1]>=135: r+=1
        lichte=(r-l+1)
        # met omlijning: tot de eerste pixel weer >=135 of achtergrond (>240) voorbij de donkere lijn
        L2=l
        while L2>0 and p[L2-1]<135: L2-=1
        R2=r
        while R2<80 and p[R2+1]<135: R2+=1
        ws.append((lichte/sx, (R2-L2+1)/sx))
        print(naam,t,'licht %.1f px'%(lichte/sx),' profiel:',' '.join('%d'%(v//10) for v in p[c-25:c+26]))
    print(naam,'gem. lichte kern %.2f spritepx'%np.mean([w[0] for w in ws]))
print('1 spritepx = %.1f modelpx'%sx)
