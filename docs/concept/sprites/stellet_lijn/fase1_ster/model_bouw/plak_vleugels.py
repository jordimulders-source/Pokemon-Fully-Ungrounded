import sys
from PIL import Image, ImageDraw
import numpy as np
G='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/stellet_lijn/fase1_ster/gemini/'
s=float(sys.argv[1]); dx=float(sys.argv[2]); dy=float(sys.argv[3])
a=np.array(Image.open(G+'r2.jpg').convert('RGB')).astype(int)
b=np.array(Image.open(G+'r6.png').convert('RGB')).astype(int)
# 1. r2-vleugel weg: niet-witte, niet-bleke pixels in de vleugelbox
y0,y1,x0,x1=345,470,560,770
sub=a[y0:y1,x0:x1]
blue=(sub[:,:,0]<150)  # blauw/donker (bol is bleek: R>150)
sub[blue]=255
# losse pixels rechts van de bolrand die nog bij de vleugel horen (bleek-blauw in vleugel)
yy,xx=np.mgrid[y0:y1,x0:x1]
far=(xx>680)|(yy<380)
sub[far]=255
orig=np.array(Image.open(G+'r2.jpg').convert('RGB')).astype(int)
a[y0:y1,x0:x1]=sub
wis=(a.sum(2)>=760)&(orig.sum(2)<760)
yy2,xx2=np.mgrid[0:1024,0:1024]
dd=np.sqrt((xx2-502)**2+(yy2-552)**2)
binnen=wis&(dd<162); rand=wis&(dd>=162)&(dd<=170)
a[binnen]=orig[560,655]; a[rand]=orig[560,668]
# 2. vleugelmasker in r6
m=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(m)
d.polygon([(542,525),(542,440),(640,300),(760,262),(860,262),(860,480),(700,500),(640,530)],fill=255)
d.polygon([(506,405),(506,300),(560,255),(595,262),(590,420)],fill=255)
mk=np.array(m)>0
yy6,xx6=np.mgrid[0:1024,0:1024]
bol=((xx6-492)**2+(yy6-600)**2)<200**2
arm=Image.new('L',(1024,1024),0); ImageDraw.Draw(arm).polygon([(548,470),(600,430),(640,440),(625,525),(575,530),(548,505)],fill=255)
mk=mk&~(bol&~(np.array(arm)>0))
nonwhite=b.sum(2)<735
sel=mk&nonwhite
# 3. verschalen + plaatsen (r6 -> r2): x2=cx2+(x6-cx6)*s
cx6,cy6=492,595; cx2,cy2=500+dx,552+dy
out=a.copy()
ys,xs=np.mgrid[0:1024,0:1024]
x6=np.round(cx6+(xs-cx2)/s).astype(int); y6=np.round(cy6+(ys-cy2)/s).astype(int)
ok=(x6>=0)&(x6<1024)&(y6>=0)&(y6<1024)
x6c=np.clip(x6,0,1023); y6c=np.clip(y6,0,1023)
take=ok&sel[y6c,x6c]
out[take]=b[y6c,x6c][take]
Image.fromarray(out.astype(np.uint8)).save(sys.argv[4])
