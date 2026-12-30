# vel: r3 | ek1 | model op 8x; daaronder 1x en 2x op licht en donker: r3, ek1, ek1_donker, Dundragoon, Princadee (awki), Salamence (Gen 3)
import numpy as np; from PIL import Image, ImageDraw
R='/home/user/Pokemon-Fully-Ungrounded/'
def own(p):
    im=Image.open(p).crop((0,0,64,64)); im.info['transparency']=0; return im.convert('RGBA')
def gba(n):
    im=Image.open(R+'graphics/pokemon/%s/anim_front_gba.png'%n).crop((0,0,64,64)).convert('P')
    v=open(R+'graphics/pokemon/%s/normal_gba.pal'%n).read().split()[3:]; im.putpalette([int(x) for x in v]); im.info['transparency']=0
    return im.convert('RGBA')
r3=own('../sprite_r3/sprite_r3.png'); e1=own('ek1.png'); e1d=own('ek1_donker.png')
m=Image.open('../model/model.png').convert('RGB')
# model: zelfde uitsnede als de sprite (geometrie uit ../sprite_r3/geo.py)
S=(968-112)/54.0; OX=112; OY=856-45*S; SX0,SY0=5,18
box=(int(OX-SX0*S),int(OY-SY0*S),int(OX+(64-SX0)*S),int(OY+(64-SY0)*S))
mc=Image.new('RGB',(box[2]-box[0],box[3]-box[1]),'white'); mc.paste(m,(-box[0],-box[1])); mc=mc.resize((512,512),Image.LANCZOS)
W=3*512+40; top=Image.new('RGB',(W,540),(230,230,230)); d=ImageDraw.Draw(top)
for i,(im,t) in enumerate([(r3,'r3'),(e1,'ek1'),(None,'model')]):
    x=i*(512+20)
    if im: b=im.resize((512,512),Image.NEAREST); top.paste(b,(x,24),b)
    else: top.paste(mc,(x,24))
    d.text((x+4,6),t,fill=(0,0,0))
refs=[r3,e1,e1d,own(R+'docs/concept/sprites/dundragoon/af/dundragoon.png'),own(R+'docs/concept/sprites/princadee/af/princadee.png'),gba('salamence')]
nm=['r3','ek1','ek1_donker','Dundragoon','Princadee','Salamence']
rij=Image.new('RGB',(W,2*(128+40)),(230,230,230)); d2=ImageDraw.Draw(rij)
for r,bg in enumerate([(232,232,232),(36,36,44)]):
    y=r*168; d2.rectangle([0,y,W,y+167],fill=bg)
    for i,im in enumerate(refs):
        x=10+i*250; rij.paste(im,(x,y+20),im); b=im.resize((128,128),Image.NEAREST); rij.paste(b,(x+72,y+20),b)
        d2.text((x,y+4),nm[i],fill=(0,0,0) if r==0 else (230,230,230))
vel=Image.new('RGB',(W,540+rij.size[1]),(230,230,230)); vel.paste(top,(0,0)); vel.paste(rij,(0,540)); vel.save('vel.png')
