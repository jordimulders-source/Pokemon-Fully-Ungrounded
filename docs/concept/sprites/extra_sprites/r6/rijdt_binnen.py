"""Hexpress met twee keer Wagogogon rijdt Station Unknown binnen: 240x160, op ware grootte (compositie van losse beelden, niet uit de game)."""
import numpy as np
from PIL import Image
b=Image.open('../../kaarten/station/perron.png').convert('RGBA').resize((600,320),0).crop((112,62,352,222))
s=Image.open('r6/hexpress_trein_r3_c.png'); w=s.width//4; H=[s.crop((i*w,0,i*w+w,s.height)) for i in range(4)]
g=Image.open('r5/wagogogon_wagon_r2_d.png'); g=[g.crop((i*128,0,i*128+128,96)) for i in range(4)]; bb=(2,0,126,95); g=[i.crop(bb) for i in g]
m=Image.open('../../../../graphics/protagonist/mads/walk.png').convert('RGBA').crop((0,0,16,32)); k=m.getpixel((0,0)); m.putdata([(0,0,0,0) if p==k else p for p in m.get_flattened_data()])
R=109; F=[]; D=[]; x=250.; v=11.; wiel=0.; doel=-216.
def plak(v,i,x,y):
    x=int(round(x))
    if x<v.width and x+i.width>0: t=Image.new('RGBA',v.size); t.paste(i,(x,y)); v.alpha_composite(t)
n=0
while n<64:
    f=b.copy(); a=np.array(f)
    for L,Q in ((x+14,x+215),(x+230,x+345),(x+346,x+461)):
        L,Q=int(max(0,L)),int(min(240,Q))
        if Q>L: a[R-3:R+2,L:Q,:3]=(a[R-3:R+2,L:Q,:3]*.62).astype('uint8')
    f=Image.fromarray(a); i=int(wiel)%4
    plak(f,g[(i+2)%4],x+332,R-94); plak(f,g[i],x+216,R-94); plak(f,H[i],x,R-H[0].height+1); f.alpha_composite(m,(74,118))
    F.append(f.convert('RGB').resize((720,480),0)); D.append(70)
    rest=x-doel; v=min(11,max(1,rest/9)) if rest>0 else 0; x=max(doel,x-v); wiel+=1; n+=1
F[0].save('r6/hexpress_rijdt_binnen.gif',save_all=True,append_images=F[1:],duration=D,loop=0)
V=Image.new('RGB',(1440,960)); [V.paste(F[i],(j%2*720,j//2*480)) for j,i in enumerate((10,24,36,63))]; V.save('/tmp/claude-0/s/155314707731/scratchpad/nw/rit.png')
