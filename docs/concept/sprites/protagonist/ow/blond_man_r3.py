"""Blonde man r3 (Jordi: "Ik heb het gevoel dat de blonde man ook nog niet perfect is"): achter een ronde klep en haar met twee tinten in plaats van twee rechte balken, opzij een schuine klep zoals op zijn rug, voor de haarlok als haar in plaats van een ster. A = alles behalve de lok, B = lok loopt door in de pony, C = lok steekt ook buiten de pet. Uit de repo-root."""
import numpy as np, os, shutil
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; V=D+'voor_consistentie/m1.png'
if not os.path.exists(V): shutil.copy(B+'af/m1_overworld.png',V)
ACHTER={18:".d3fb777777bf3d.",19:".d59f777777f95d.",20:"..d99fccccf99d..",21:"...d949ff949d..."}
OPZIJ={17:"..d5ddbbbbbb7f..",18:"..d333949f7777f.",19:"..d33f34389fc77f",20:"..d33f393899dff."}
LOK={14:"...d94966666d...",15:"..d94449666bbd..",16:"..fb944496bbbf..",17:"..fdb9499bbbdf..",18:".d3994955555 93d.".replace(' ','')}
VERS={'a':{1:ACHTER,2:OPZIJ},'b':{0:LOK,1:ACHTER,2:OPZIJ},'c':{0:{**LOK,13:"...9d666666d....",14:"..9494666666d..."},1:ACHTER,2:OPZIJ}}
BG=(136,192,112); r=lambda l:[0 if c=='.' else int(c,16) for c in l]
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
i=Image.open(V); A0=np.array(i); p=i.getpalette()[:48]; R=[('Oud',beeld(A0,p))]
for k,T in VERS.items():
    A=A0.copy()
    for b,rij in T.items():
        for f,dy in ((b,0),(3+2*b,1),(4+2*b,1)):
            for y,l in rij.items(): assert len(l)==16,(k,b,y,len(l)); A[y+dy,f*16:f*16+16]=r(l)
    o=Image.fromarray(A,'P'); o.putpalette(p); o.save(D+f'm1_overworld_r3{k}.png',bits=4); R.append(('Versie '+k.upper(),beeld(A,p)))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); s=7; h=24*s+6; X=110
W=Image.new('RGB',(X+9*17*s,4*h),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(R):
    d.text((8,j*h+80),n,font=f,fill=(0,0,0))
    for q in range(9): W.paste(Image.fromarray(v[8:32,q*16:q*16+16]).resize((16*s,24*s),0),(X+q*17*s,j*h))
W.save(D+'blonde_man_r3_frames.png')
