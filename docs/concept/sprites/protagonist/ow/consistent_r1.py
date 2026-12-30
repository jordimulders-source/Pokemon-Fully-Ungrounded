"""Consistentie (Jordi, 30 dec: "pas allemaal maar aan indien nodig. Zodat ze consistent zijn"): contrast en rand als Emerald. Gele muts, rugzak, blonde vrouw, baret: kleuren; gele muts ook de rugnaad van zijn jas (als zijn rugsprite), baret glans op de muts. Vorm blijft gelijk. Bron = de versies van ervoor in ow/voor_consistentie/. Uit de repo-root."""
import numpy as np, os, shutil
from PIL import Image, ImageDraw, ImageFont
B='docs/concept/sprites/protagonist/'; D=B+'ow/'; V=D+'voor_consistentie/'; os.makedirs(V,exist_ok=True)
for k,src in (('m3','af/m3_overworld.png'),('v2','af/v2_overworld.png'),('v1','af/v1_overworld.png'),('v4','ow/v4_overworld_r2.png')):
    if not os.path.exists(V+k+'.png'): shutil.copy(B+src,V+k+'.png')
KL={'m3':{2:'eab444',3:'dea468',4:'c88f30',5:'b4782a',6:'9a5e30',7:'7c4e1c',8:'94601f',9:'9e6244',11:'5e3420',13:'2e1810'},
    'v2':{3:'ffd05c',4:'b8663e',6:'d0845a',9:'8a48a6',11:'55295f',13:'2c1a3c',14:'22120d'},
    'v1':{8:'dc9c3e',11:'86522a',14:'5c2c3a'},
    'v4':{1:'fff2d8',2:'ffdcc8',5:'43876a',7:'b8764e',8:'5cb27c',13:'3c1c20',14:'152e27'}}
GLANS={0:{12:"....eec55ce.....",13:"...ec555ceee...."},1:{12:".....ec55cee....",13:"....ee55cecce..."},2:{12:"....eec55cee....",13:"....eec555cce..."}}
r=lambda l:[0 if c=='.' else int(c,16) for c in l]
for k,K in KL.items():
    i=Image.open(V+k+'.png'); A=np.array(i); p=(i.getpalette()+[0]*48)[:48]
    if k=='m3':
        for f,dy in ((1,0),(5,1),(6,1)):
            z=A[24+dy:28+dy,f*16+7]; z[z==3]=6
    if k=='v4':
        A[A==5]=4
        for b,T in GLANS.items():
            for f,dy in ((b,0),(3+2*b,1),(4+2*b,1)):
                for y,l in T.items():
                    z=A[y+dy,f*16:f*16+16]; assert ((z>0)==(np.array(r(l))>0)).all(),(b,y); z[:]=r(l)
    for j,h in K.items(): p[j*3:j*3+3]=[int(h[q:q+2],16) for q in (0,2,4)]
    assert ((A>0)==(np.array(Image.open(V+k+'.png'))>0)).all() # silhouet ongewijzigd
    o=Image.fromarray(A,'P'); o.putpalette(p); o.save(B+'af/'+k+'_overworld.png',bits=4)
shutil.copy(D+'v3_overworld_r3c.png',B+'af/v3_overworld.png'); shutil.copy(D+'v3_overworld_r2.png',V+'v3.png')
# vel: voor en na, alle frames
BG=(136,192,112); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); s=5; h=24*s+6; X=175
def off(n): x=Image.open(n); q=np.array((x.getpalette()+[0]*48)[:48]).reshape(-1,3); q[0]=BG; return q[np.array(x)[:,:144]].astype('uint8')
R=[(n+t,off(q)) for k,n in (('m3','Gele muts'),('v2','Rugzak'),('v1','Blonde vrouw'),('v4','Baret'),('v3','Vlechten')) for t,q in ((' voor',V+k+'.png'),(' nu',B+'af/'+k+'_overworld.png'))]
W=Image.new('RGB',(X+9*17*s,len(R)*h),BG); d=ImageDraw.Draw(W)
for j,(n,v) in enumerate(R):
    d.text((6,j*h+55),n,font=f,fill=(0,0,0))
    for q in range(9): W.paste(Image.fromarray(v[8:32,q*16:q*16+16]).resize((16*s,24*s),0),(X+q*17*s,j*h))
W.save(D+'consistent_voor_na.png')
fr=[]
for t in range(4):
    N=['m1','m2','m3','m4','v1','v2','v3','v4','alien']; W=Image.new('RGB',(9*17*s,3*h),BG)
    for j,k in enumerate(N):
        v0=off(B+'af/'+k+'_overworld.png')
        for z,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8))): W.paste(Image.fromarray(v0[8:32,q[t]*16:q[t]*16+16]).resize((16*s,24*s),0),(j*17*s,z*h))
    fr.append(W)
fr[0].save(D+'alle_loop.gif',save_all=True,append_images=fr[1:],duration=133,loop=0)
