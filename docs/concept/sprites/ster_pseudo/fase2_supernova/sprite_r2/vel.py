# vel.png: sprite_r1 | sprite_r2 | model op 8x (model op dezelfde maat, bbox van de figuur); onder: 1x/2x op licht en donker, fase 3 (ek4) 2x
# ter vergelijking van de lijn, Gen 3 Salamence/Flygon/Aerodactyl (gba) en maatstaf Dundragoon/Awki op 2x.
import numpy as np; from PIL import Image, ImageDraw
G='../../../../../../graphics/pokemon/'; S='../../../'
def rgba(p):
    im=Image.open(p); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3)
    r=np.zeros(a.shape+(4,),'uint8'); r[...,:3]=pal[a]; r[...,3]=(a!=0)*255; return Image.fromarray(r)
def gba(n):
    im=Image.open(G+n+'/anim_front_gba.png').crop((0,0,64,64)); pal=open(G+n+'/normal_gba.pal').read().split('\n')[3:19]
    im.putpalette([int(v) for l in pal for v in l.split()]); a=im.convert('RGBA'); d=np.array(a); d[np.array(im)==0,3]=0; return Image.fromarray(d)
def op(im,bg,s):
    b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
LICHT=(240,240,236,255); DONK=(40,40,56,255)
sp1=rgba('../sprite_r1/sprite_r1.png'); sp=rgba('sprite_r2.png'); a=np.array(Image.open('sprite_r2.png')); ys,xs=np.where(a>0)
m=Image.open('../model/model.png').convert('RGB'); ar=np.asarray(m); my,mx=np.where(ar.min(2)<225)
mc=m.crop((mx.min(),my.min(),mx.max()+1,my.max()+1)).resize(((xs.max()-xs.min()+1)*8,(ys.max()-ys.min()+1)*8),Image.LANCZOS)
M=Image.new('RGB',(512,512),LICHT[:3]); M.paste(mc,(xs.min()*8,ys.min()*8))
W=Image.new('RGB',(1568,512+40+170),(255,255,255)); d=ImageDraw.Draw(W)
W.paste(op(sp1,LICHT,8),(0,18)); W.paste(op(sp,LICHT,8),(528,18)); W.paste(M,(1056,18))
d.text((2,3),'sprite_r1 (8x)',fill=(0,0,0)); d.text((530,3),'sprite_r2 (8x)',fill=(0,0,0)); d.text((1058,3),'model (zelfde maat)',fill=(0,0,0))
x=0; y=560
for bg in (LICHT,DONK):
    for s in (1,2):
        W.paste(op(sp,bg,s),(x,y)); x+=64*s+8
d.text((2,y-14),'1x en 2x op licht en donker',fill=(0,0,0))
W.paste(op(sp1,LICHT,2),(x,y)); d.text((x,y-14),'r1 2x',fill=(0,0,0)); x+=136
for t,im in (('fase 3 ek4',rgba('../../fase3_zwart_gat/eindkeuring/ek4/ek4.png')),('salamence',gba('salamence')),('flygon',gba('flygon')),('aerodactyl',gba('aerodactyl')),('dundragoon',rgba(S+'dundragoon/af/dundragoon.png'))):
    W.paste(op(im,LICHT,2),(x,y)); d.text((x,y-14),t,fill=(0,0,0)); x+=132
W.save('vel.png'); print('vel.png',W.size,'silhouet',xs.max()-xs.min()+1,'x',ys.max()-ys.min()+1,'bbox x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'px',(a>0).sum())
