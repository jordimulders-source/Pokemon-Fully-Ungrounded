"""Alle negen protagonist-overworlds naast Emerald: vel plus metingen (hoogte, breedte, lijf, ogen, voeten, helderheid, pixels zwart, tinten in het bovenste deel, langste rechte rij aan de onderkant van het haar achter). Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; G='graphics/object_events/pics/people/'; BG=(136,192,112)
L=[('Brendan',G+'brendan/walking.png'),('May',G+'may/walking.png'),('Lass',G+'lass.png'),('School Kid',G+'school_kid_m.png'),('Bug Catcher',G+'bug_catcher.png'),('Rocket grunt',G+'rocket_f.png'),
 ('Blonde man',B+'af/m1_overworld.png'),('Sombrero',B+'af/m2_overworld.png'),('Gele muts',B+'af/m3_overworld.png'),('Vissershoedje',B+'af/m4_overworld.png'),('Blonde vrouw',B+'af/v1_overworld.png'),('Rugzak',B+'af/v2_overworld.png'),('Vlechten A',B+'ow/v3_overworld_r3a.png'),('Vlechten B',B+'ow/v3_overworld_r3b.png'),('Vlechten C',B+'ow/v3_overworld_r3c.png'),('Baret',B+'ow/v4_overworld_r2.png'),('Alien',B+'af/alien_overworld.png')]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); s=6; k=6; w=3*17*s+14; h=24*s+28
W=Image.new('RGB',(k*w,-(-len(L)//k)*h),BG); d=ImageDraw.Draw(W)
print('%-14s %-9s %-9s %-5s %-6s %-5s %-5s %-5s %s'%('','hoog','breed','onder','spreid','licht','rand','tint','ogen voor | opzij | voetrijen voor'))
for j,(n,p) in enumerate(L):
    i=Image.open(p); a=np.array(i)[:,:144]; q=np.array((i.getpalette()+[0]*48)[:48]).reshape(-1,3).astype(float); Y=q@[.299,.587,.114]; c=q.copy(); c[0]=BG
    F=[a[:,z*16:z*16+16] for z in range(3)]; H=[np.nonzero(x.any(1))[0] for x in F]; V=[np.nonzero(x.any(0))[0] for x in F]
    y=np.concatenate([Y[x[x>0]] for x in F]); hs=[int(x[-1]-x[0]+1) for x in H]; br=[int(x[-1]-x[0]+1) for x in V]
    # rand: helderheid van pixels die aan leeg grenzen
    r=[]
    for x in F:
        z=np.pad(x,1); e=(z[1:-1,1:-1]>0)&((z[:-2,1:-1]==0)|(z[2:,1:-1]==0)|(z[1:-1,:-2]==0)|(z[1:-1,2:]==0)); r+=list(Y[x[e]])
    kop=[len(set(x[H[z][0]:H[z][0]+6].ravel())-{0}) for z,x in enumerate(F)]
    def oog(x): return [(yy,xx) for yy in range(16,22) for xx in range(4,12) if x[yy,xx] and x[yy+1,xx] and Y[x[yy,xx]]<45 and Y[x[yy+1,xx]]<45 and all(Y[x[yy+t,xx+u]]>70 for t in (0,1) for u in (-1,1))]
    print('%-14s %-9s %-9s %-5d %-6.0f %-5.0f %-5.0f %-5s %s | %s | %s'%(n,'/'.join(map(str,hs)),'/'.join(map(str,br)),H[0][-1],y.std(),np.percentile(y,95),np.mean(r),'/'.join(map(str,kop)),oog(F[0]),oog(F[2]),[int((F[0][H[0][-1]-t]>0).sum()) for t in (2,1,0)]))
    x,yy=j%k*w+6,j//k*h; d.text((x,yy+5),n,font=f,fill=(0,0,0))
    for z in range(3): W.paste(Image.fromarray(c[F[z][8:32]].astype('uint8')).resize((16*s,24*s),0),(x+z*17*s,yy+26))
W.save(B+'ow/vergelijk_alle.png')
