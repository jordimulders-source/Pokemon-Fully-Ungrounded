"""Rugzak r4: drie zachtere gezichten (r3 'te blokkerig, zieke kaaklijn'). Werkt op v2_overworld_r3.png. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; BG=(136,192,112)
# voor: rij 15 (kol 6-9), 16 (7-8), 17-20 (4-11), 21 (hals 6-9); opzij: rij 17 (4-6), 18 (4-8), 19 (3-8), 20 (4-7), 21 (6-7)
V={'A':(["4444","44","84444448","44f44f44","44f44f44","84444448","8888"],["444","4f4e4","44f448","4444","88"]),
   'B':(["4444","66","84666648","46f66f64","44f66f44","84444448","8888"],["644","6f4e4","46f44a","4444","88"]),
   'C':(["a44a","66","a466664a","46f66f64","44f66f44","aa4444aa","8888"],["64a","6f4e4","46f44a","a44a","88"])}
i=Image.open(D+'v2_overworld_r3.png'); S0=np.array(i); pal=i.getpalette()[:48]; pal[18:21]=[0xba,0x66,0x40]
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(p): x=Image.open(p); return beeld(np.array(x)[:,:144],x.getpalette())
U=[('Model',np.load(D+'v2_r2_raster.npy')),('r2: effen',off(D+'v2_overworld_r2.png')),('r3: kaaklijn',off(D+'v2_overworld_r3.png'))]
for n,(v,o) in V.items():
    S=S0.copy()
    for k,dy in ((0,0),(3,1),(4,1)):
        for y,x,t in zip((15,16,17,18,19,20,21),(6,7,4,4,4,4,6),v): S[y+dy,k*16+x:k*16+x+len(t)]=[int(c,16) for c in t]
    for k,dy in ((2,0),(7,1),(8,1)):
        for y,x,t in zip((17,18,19,20,21),(4,4,3,4,6),o): S[y+dy,k*16+x:k*16+x+len(t)]=[int(c,16) for c in t]
    q=Image.fromarray(S,'P'); q.putpalette(pal); q.save(D+f'v2_overworld_r4{n.lower()}.png',bits=4); U.append((n,beeld(S,pal)))
U.append(('Gele muts',off(B+'af/m3_overworld.png')))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); s=13; w=33*s+10; h=24*s+34; W=Image.new('RGB',(4*w,2*h+110),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(U):
    x,y=(j%4)*w+6,(j//4)*h; d.text((x,y+6),n,font=f,fill=(0,0,0))
    for q,z in enumerate((0,2)): W.paste(Image.fromarray(v[8:32,z*16:z*16+16]).resize((16*s,24*s),0),(x+q*(16*s+4),y+32))
    if n!='Model':
        for q,z in enumerate((0,2)): W.paste(Image.fromarray(v[8:32,z*16:z*16+16]).resize((48,72),0),(j*240-200+q*50,2*h+30))
        d.text((j*240-200,2*h+4),n,font=f,fill=(0,0,0))
W.save(D+'rugzak_gezicht_r4.png')
