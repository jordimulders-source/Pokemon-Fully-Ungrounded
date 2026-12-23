"""Rugzak r5: kin loopt in zoals bij officiele sprites (Jordi: 'onderkant van het hoofd vierkant ... lichtere kleur in de twee hoeken').
Werkt op v2_overworld_r4b.png. A = twee losse hoekpixels onder de kin weg; B = ook de kaakhoeken erboven donker. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; G='graphics/object_events/pics/people/'; BG=(136,192,112)
i=Image.open(D+'v2_overworld_r4b.png'); S0=np.array(i); pal=i.getpalette()[:48]
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(p): x=Image.open(p); return beeld(np.array(x)[:,:144],x.getpalette())
U=[('r4 B (oud)',beeld(S0,pal))]
for n in 'AB':
    S=S0.copy()
    for k,dy in ((0,0),(3,1),(4,1)):
        x=k*16; assert S[21+dy,x+4]==8 and S[21+dy,x+11]==8
        S[21+dy,x+4]=0; S[21+dy,x+11]=14
        if n=='B': S[20+dy,x+4]=12; S[20+dy,x+3]=0; S[20+dy,x+11]=12; S[20+dy,x+5]=S[20+dy,x+10]=8
    q=Image.fromarray(S,'P'); q.putpalette(pal); q.save(D+f'v2_overworld_r5{n.lower()}.png',bits=4); U.append((n,beeld(S,pal)))
U+=[('Brendan',off(G+'brendan/walking.png')),('May',off(G+'may/walking.png')),('Lass',off(G+'lass.png')),('Gele muts',off(B+'af/m3_overworld.png'))]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); s=15; w=16*s+14; W=Image.new('RGB',(7*w,24*s+34+150),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(U):
    x=j*w+7; d.text((x,6),n,font=f,fill=(0,0,0)); W.paste(Image.fromarray(v[8:32,:16]).resize((16*s,24*s),0),(x,32))
    for q,z in enumerate((0,3,2,7)): W.paste(Image.fromarray(v[:32,z*16:z*16+16]).resize((48,96),0),(x+q*58,24*s+50))
W.save(D+'rugzak_kin_r5.png')
