"""Rugzak r6: donkere halsrij onder de kin (Jordi: 'De nek moet nog donkerder?'). Meet eerst de officiele sprites. Uit de repo-root."""
import numpy as np, glob, subprocess
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; G='graphics/object_events/pics/people/'; BG=(136,192,112)
def beeld(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[a].astype('uint8')
def off(p): x=Image.open(p); return beeld(np.array(x)[:,:144],x.getpalette())
lum=lambda v:(v[...,:3]*[.3,.59,.11]).sum(-1)
# maat: donkerste rij onder de kin (kolom 7-8, rij 21-24) als deel van de helderheid van het gezicht (rij 18-20)
def maat(v): L=lum(v[:,7:9].astype(float)).mean(1); return L[21:25].min()/L[18:21].max()
R=[]
for p in sorted(glob.glob(G+'**/*.png',recursive=True)):
    x=Image.open(p)
    if x.mode!='P' or x.size[1]!=32 or x.size[0] not in (144,160): continue
    v=off(p); L=lum(v[18:21,7:9].astype(float)).mean()
    if L<120: continue   # geen gezicht op die plek
    R.append((maat(v),p[len(G):]))
R.sort(); m=[r[0] for r in R]; print(len(R),'sprites; mediaan %.2f'%np.median(m),'onder 0.60:',sum(x<.6 for x in m)); print('lichtste:',[(n,round(q,2)) for q,n in R[-10:]])
U=[]
for n in 'ab':
    i=Image.open(D+f'v2_overworld_r5{n}.png'); S=np.array(i); pal=i.getpalette()[:48]; U.append((n.upper()+' (r5)',beeld(S,pal))); print(n,'oud %.2f'%maat(U[-1][1]))
    for k,r in ((0,22),(3,23),(4,23)):
        print(k,[hex(c)[2:] for c in S[r,k*16+4:k*16+12]])
        for c in (7,8):
            if S[r,k*16+c]==10: S[r,k*16+c]=12
    q=Image.fromarray(S,'P'); q.putpalette(pal); q.save(D+f'v2_overworld_r6{n}.png',bits=4); U.append((n.upper()+' + nek',beeld(S,pal))); print(n,'nieuw %.2f'%maat(U[-1][1]))
U+=[('Brendan',off(G+'brendan/walking.png')),('Lass',off(G+'lass.png')),('Gele muts',off(B+'af/m3_overworld.png'))]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); s=15; w=16*s+14; W=Image.new('RGB',(7*w,24*s+34+150),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(U):
    x=j*w+7; d.text((x,6),n,font=f,fill=(0,0,0)); W.paste(Image.fromarray(v[8:32,:16]).resize((16*s,24*s),0),(x,32))
    for q,z in enumerate((0,3,4,2)): W.paste(Image.fromarray(v[:32,z*16:z*16+16]).resize((48,96),0),(x+q*58,24*s+50))
W.save(D+'rugzak_nek_r6.png')
