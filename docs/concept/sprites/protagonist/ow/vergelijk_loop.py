"""Loopvergelijking: vier Emerald-personages boven, onze negen eronder (voor, achter, opzij) + vel met alleen de passen. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
P='graphics/object_events/pics/people/'; D='docs/concept/sprites/protagonist/ow/'
N=['Blonde man','Sombrero','Gele muts','Vissershoedje','Blonde vrouw','Rugzak','Vlechten','Baret','Alien']
A=[('Brendan',P+'brendan/walking.png'),('May',P+'may/walking.png'),('Norman',P+'gym_leaders/norman.png'),('Beauty',P+'beauty.png')]+[(l,D+n+'_overworld_r1.png') for l,n in zip(N,'m1 m2 m3 m4 v1 v2 v3 v4 alien'.split())]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); BG=(150,200,140)
def lees(p):
    i=Image.open(p); a=np.array(i); q=np.array((i.getpalette()+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
R=[(l,lees(p)) for l,p in A]; s=5; cw=17*3*s+20; ch=26*s+34; fr=[]
for t in range(4):
    W=Image.new('RGB',(4*cw+10,4*ch+24),BG); d=ImageDraw.Draw(W); d.line((0,ch+8,W.width,ch+8),fill=(40,60,40),width=3)
    for j,(l,r) in enumerate(R):
        x=10+j%4*cw; y=j//4*ch+(16 if j>3 else 0); d.text((x,y+4),l+(' (Emerald)' if j<4 else ''),font=f,fill=(10,10,10))
        for k,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8))): W.paste(Image.fromarray(r[6:32,q[t]*16:q[t]*16+16]).resize((16*s,26*s),0),(x+k*17*s,y+28))
    fr.append(W)
fr[0].save(D+'vergelijk_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
s=7; W=Image.new('RGB',(170+4*(17*s+8),13*(26*s+6)+12),BG); d=ImageDraw.Draw(W)
for j,(l,r) in enumerate(R):
    y=j*(26*s+6)+(12 if j>3 else 0); d.text((6,y+80),l,font=f,fill=(10,10,10))
    for i,k in enumerate((3,5,7,8)): W.paste(Image.fromarray(r[6:32,k*16:k*16+16]).resize((16*s,26*s),0),(170+i*(17*s+8),y))
d.line((0,4*(26*s+6)+5,W.width,4*(26*s+6)+5),fill=(40,60,40),width=3); W.save(D+'vergelijk_passen.png')
fr[1].save('/tmp/claude-0/s/407777217745/scratchpad/g.png')
