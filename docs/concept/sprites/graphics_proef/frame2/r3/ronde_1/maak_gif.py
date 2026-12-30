# Bewegend vel: per soort frame 1, frame 2 stil en de animatie met het tempo en de beweging uit de game
import os,re,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../../../../..'); sys.path.insert(0,H+'/../..')
from f2lib import ANIMS
T=open(R+'/src/data/pokemon/species_info/fu_families.h').read()
L=[('cholucha','Cholucha'),('cuychu','Cuychu'),('tillegs','Tillegs'),('princadee','Princadee'),('sunperor','Sunperor'),('bandolingo','Bandolingo'),('moonkey','Moonkey A'),('moonkey_b','Moonkey B'),('llamauler','Llamauler A'),('llamauler_b','Llamauler B')]
Z=3; W=64*Z; BG=(200,225,200); F=ImageFont.load_default(18)
def info(n):
    t=T[T.index('[SPECIES_%s]'%n.split('_')[0].upper()):]; a=re.search(r'frontAnimFrames = ANIM_FRAMES\((.*?)\),\s*\.front',t,re.S)
    return [(int(f),int(d)) for f,d in re.findall(r'ANIMCMD_FRAME\((\d), (\d+)\)',a[1])],re.search(r'frontAnimId = (\w+)',t)[1]
def af(im,s):
    from f2lib import affine
    return affine(im,s[2],s[3],s[4])
D=[]
for f,naam in L:
    a=Image.open(f'{H}/out/{f}_anim_front.png').convert('RGBA'); s,an=info(f); assert an in ANIMS,an
    D.append((naam,[np.array(a.crop((0,64*i,64,64*i+64))) for i in (0,1)],s,ANIMS[an]))
cw,ch=3*W+30,W+50; K=[]
basis=Image.new('RGB',(2*cw,5*ch),BG); dr=ImageDraw.Draw(basis)
for k,(naam,fr,s,an) in enumerate(D):
    x,y=k%2*cw+10,k//2*ch; dr.text((x+6,y+4),naam+':  frame 1  |  frame 2  |  in de game',fill=(30,40,30),font=F)
    for i in (0,1):
        q=Image.fromarray(fr[i]).resize((W,W),0); basis.paste(q,(x+i*W,y+40),q)
for t in range(-24,96,3):
    im=basis.copy()
    for k,(naam,fr,s,an) in enumerate(D):
        x,y=k%2*cw+10+2*W,k//2*ch+40; f=0; u=t
        if t>=0:
            for g,d in s:
                if u<d: f=g; break
                u-=d
        m=an(max(t,0)); q=af(fr[f],m); pad=(q.shape[0]-64)//2
        q=Image.fromarray(q).resize((q.shape[1]*Z,)*2,0); im.paste(q,(x+(m[0]-pad)*Z,y+(m[1]-pad)*Z),q)
    K.append(im.quantize(200,dither=0))
K[0].save(H+'/ronde_1.gif',save_all=True,append_images=K[1:],duration=50,loop=0); K[13].convert('RGB').save(H+'/ronde_1.png'); print(K[0].size,len(K))
