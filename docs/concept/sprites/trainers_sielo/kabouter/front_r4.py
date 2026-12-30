"""Kabouter r4: Gemini-front (64x64) -> 15 kleuren, elke modelkleur met de hand aan een kleur van hetzelfde materiaal gekoppeld. Alleen de ogen verschillen: A = model, B = oogwit als de Expert (man), C = hogere pupil (1x2) zonder wit, D = B met een donker ooglid erboven. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R='docs/concept/sprites/trainers_sielo/kabouter/r4/'; T='graphics/trainers/front_pics/'; BG=(115,197,164)
H=lambda s:[int(s[i:i+2],16) for i in (0,2,4)]
PAL=['d4d4d3','a4a3a3','ddc695','b79e72','7f6c54','66b45f','417c49','ffd2b0','eaa27b','b8704e','7a463c','628bbb','3e5480','f4554f','101012']
KOP={'d3d3d3':1,'ffffff':1,'fedadd':1,'d7d7df':1,'aaa9a8':2,'96907b':2,'ddc695':3,'ccb281':4,'b79e72':4,'a99068':4,'856e4e':5,'6e6454':5,'7d7c7d':5,'868689':5,'816a63':5,'7e665f':5,'70614d':5,
 '66b45f':6,'417c49':7,'386641':7,'37573e':7,'468a4e':7,'ffd2b0':8,'fec5a0':8,'eaa27b':9,'c88766':10,'bb7a5e':10,'c08152':10,'9d633e':10,'ad6b5a':10,'7d4a3a':11,'824c4b':11,'60524c':5,'7a4949':11,'724237':11,'7a2c39':11,'ac3d42':11,'64523a':11,'c94243':11,
 '628bbb':12,'4f729f':13,'46628c':13,'364360':13,'3b4d71':13,'fc554f':14,'e75c5b':14,'171717':15,'3d3c44':15,'413c42':15,'3f3e46':15,'464047':15,'545360':15}
o=np.load(R+'raster_r4.npy').astype(int); K=np.array([H(k) for k in KOP]); V=np.array(list(KOP.values()))
f=V[((o[:,:,None]-K)**2).sum(3).argmin(2)]
wit=o.min(2)>236; z=np.zeros((64,64),bool); st=[(y,x) for y in range(64) for x in range(64) if y in(0,63) or x in(0,63)]+[(y,x) for y in range(33,64) for x in range(33,48) if wit[y,x]] # ook het wit tussen stok, hoofd en knapzak
while st:
    y,x=st.pop()
    if 0<=y<64 and 0<=x<64 and wit[y,x] and not z[y,x]: z[y,x]=1; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
f[z]=0
OOG={'a':[],'b':[(32,19,1),(32,27,1)],'c':[(33,20,15),(33,26,15)],'d':[(32,19,1),(32,27,1),(31,19,11),(31,20,11),(31,26,11),(31,27,11)]}
def rgb(a,p): q=np.array((list(p)+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return Image.fromarray(q[a].astype('uint8'))
p=list(BG)+[v for h in PAL for v in H(h)]; S=[]
for k,L in OOG.items():
    a=f.copy()
    for y,x,v in L: a[y,x]=v
    i=Image.fromarray(a.astype('uint8'),'P'); i.putpalette(p); i.save(R+f'front_{k}.png',bits=4); S.append(('Versie '+k.upper(),rgb(a,p)))
def em(n): i=Image.open(T+n+'.png'); return rgb(np.array(i)[:64],i.getpalette())
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
W=Image.new('RGB',(5*330,1010),BG); d=ImageDraw.Draw(W)
W.paste(Image.fromarray(o.astype('uint8')).resize((320,320),0),(0,28)); d.text((8,4),'Jouw model',font=ft,fill=(0,0,0))
W.paste(Image.fromarray(o[24:44,12:34].astype('uint8')).resize((320,291),0),(0,356))
for j,(n,v) in enumerate(S): x=330*(j+1); d.text((x+8,4),n,font=ft,fill=(0,0,0)); W.paste(v.resize((320,320),0),(x,28)); W.paste(v.crop((12,24,34,44)).resize((320,291),0),(x,356))
for j,n in enumerate(('expert_m','expert_f','gentleman','hiker','fisherman')): W.paste(em(n).resize((320,320),0),(330*j,680)); d.text((330*j+8,655),n,font=ft,fill=(0,0,0))
W.save(R+'vel_ogen.png')
