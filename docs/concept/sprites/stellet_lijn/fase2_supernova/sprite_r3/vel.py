# vel: r2 | r3 | model op 8x; daaronder 1x en 2x op licht en donker (r2, r3), en de maatstaf-sprites Skinguin en Dundragoon 1x/2x
import numpy as np; from PIL import Image, ImageDraw; from geo import s2m
def rgba(f):
    p=Image.open(f); a=np.array(p); c=np.array(p.convert('RGBA')); 
    if p.mode=='P': c[a==0,3]=0
    return Image.fromarray(c)
r2=rgba('../sprite_r2/sprite_r2.png'); r3=rgba('sprite_r3.png')
a0,b0=s2m(0,0); a1,b1=s2m(64,64)
M0=Image.open('../model/model.png').convert('RGB'); M=Image.new('RGB',(M0.width+800,M0.height+800),'white'); M.paste(M0,(400,400))
m=M.crop((int(round(b0))+400,int(round(a0))+400,int(round(b1))+400,int(round(a1))+400)).resize((512,512),Image.LANCZOS)
W=Image.new('RGB',(3*512+40,512+300),(255,255,255)); d=ImageDraw.Draw(W)
def plak(im,x,y,s,bg):
    b=Image.new('RGBA',(64*s,64*s),bg); b.alpha_composite(im.resize((64*s,64*s),Image.NEAREST)); W.paste(b.convert('RGB'),(x,y))
plak(r2,0,20,8,(255,255,255,255)); plak(r3,532,20,8,(255,255,255,255)); W.paste(m,(1064,20))
for x,t in ((0,'r2'),(532,'r3'),(1064,'model')): d.text((x+4,4),t,fill=(0,0,0))
y=550; x=0
for im in (r2,r3):
    for bg in ((248,248,248,255),(40,40,48,255)):
        plak(im,x,y,1,bg); plak(im,x+70,y,2,bg); x+=210
for f in ('../../../skinguin/af/skinguin.png','../../../dundragoon/af/dundragoon.png'):
    im=rgba(f)
    plak(im,x,y,1,(248,248,248,255)); plak(im,x+70,y,2,(248,248,248,255)); x+=210
d.text((0,y+135),'onder: r2 licht | r2 donker | r3 licht | r3 donker | Skinguin | Dundragoon (1x en 2x)',fill=(0,0,0))
W.save('vel.png')
