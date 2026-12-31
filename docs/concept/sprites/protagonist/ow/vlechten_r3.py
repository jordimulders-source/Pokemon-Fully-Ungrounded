"""Vlechten r3 (Jordi: "Shading, haren aan de achterkant te rechte lijn"): haarglans en huidlicht op de plekken van Lass, haarlijn achter. A = ronde nek als Lass, B = haar wijkt in het midden naar de twee vlechten (als haar rugsprite), C = B met meer contrast in jas en broek. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; G='graphics/object_events/pics/people/'
VOOR={12:"....ff99f9ff....",13:"...fe99f999ef...",14:"..fee99ef9eeef..",17:".d6fa6bbbb6af6d.",18:".daf6bfbbfb6fad.",20:".fefaa6666aafef."}
OPZIJ={12:"....ffe99eff....",13:"...fee999eeef...",14:"..ffeee999eeef..",15:"..fafeeee99eef..",17:"..d6bb6ffeffff..",18:"..d6bf6afffff..."}
GLANS={12:"....ffe9f9ff....",13:"...fe99f999ef...",14:"..fe99eef99eef..",15:"..feeefe99eeef.."}
ACHTER={'a':{**GLANS,18:".dfffeeffeefffd.",19:"..ffffefffefff..",20:".fe3ffffffff3ef.",21:"f5f823ffff328f5f"},
        'b':{**GLANS,18:".dfffeeffeefffd.",19:"..fffffaafffff..",20:".fefff3333fffef.",21:"f5f8232332328f5f"}}; ACHTER['c']=ACHTER['b']
BG=(136,192,112); r=lambda l:[0 if c=='.' else int(c,16) for c in l]
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(n): x=Image.open(n); return beeld(np.array(x)[:,:144],x.getpalette())
i=Image.open(D+'v3_overworld_r2.png'); A0=np.array(i); P0=i.getpalette()[:48]
R=[('Lass',off(G+'lass.png')),('Nu (r2)',off(D+'v3_overworld_r2.png'))]
for k in 'abc':
    A=A0.copy(); A[(A==9)|(A==11)]=10; p=list(P0) # tasschaduw en schoen delen de donkere huidtint; 9 = haarglans, b = huidlicht
    p[27:30]=[0x5a,0x58,0x70]; p[33:36]=[0xe8,0xa8,0x80]
    if k=='c': p[9:12]=[0xd8,0xb0,0x94]; p[24:27]=[0x90,0x62,0x54]; p[12:15]=[0x9c,0xc8,0xec]; p[33-12:36-12]=[0x52,0x7c,0xac]; p[36:39]=[0x34,0x48,0x74]
    for basis,T in ((0,VOOR),(1,ACHTER[k]),(2,OPZIJ)):
        for f,dy in ((basis,0),(3+2*basis,1),(4+2*basis,1)):
            for y,l in T.items(): assert len(l)==16,l; A[y+dy,f*16:f*16+16]=r(l)
    o=Image.fromarray(A,'P'); o.putpalette(p); o.save(D+f'v3_overworld_r3{k}.png',bits=4); R.append(('Versie '+k.upper(),beeld(A,p)))
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); s=7; h=24*s+6; X=110
W=Image.new('RGB',(X+9*17*s,5*h),BG); d=ImageDraw.Draw(W); fr=[]
for j,(n,v) in enumerate(R):
    d.text((8,j*h+80),n,font=ft,fill=(0,0,0))
    for q in range(9): W.paste(Image.fromarray(v[8:32,q*16:q*16+16]).resize((16*s,24*s),0),(X+q*17*s,j*h))
W.save(D+'vlechten_r3_frames.png')
for t in range(4):
    W=Image.new('RGB',(X+4*17*s,5*h),BG); d=ImageDraw.Draw(W)
    for j,(n,v0) in enumerate(R):
        d.text((8,j*h+80),n,font=ft,fill=(0,0,0))
        for k,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8),(2,7,2,8))):
            v=v0[8:32,q[t]*16:q[t]*16+16]; v=v[:,::-1] if k==3 else v; W.paste(Image.fromarray(v).resize((16*s,24*s),0),(X+k*17*s,j*h))
    fr.append(W)
fr[0].save(D+'vlechten_r3_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
