"""Keurvel batch C: per soort front (2x) | frame 1 (4x) | frame 2 (4x) met naam; onderaan alle iconen 1x en 3x op groen."""
import json,numpy as np; from PIL import Image,ImageDraw
S='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/'; R='/home/user/Pokemon-Fully-Ungrounded/'
L=[('Alphyena','mightyena_evo'),('Bibuilder','bibarel_evo'),('Bloedmaan (kandidaat <6)','lunatone_evo'),('Salticonda','salticonda'),('Dustly','dustly'),
   ('Hauntflare','hauntflare'),('Gengas (kandidaat <6)','gengas'),('Rufflet (reg.)','rufflet_regional'),('Harpiary','harpij_braviary'),('Swablu reg. (kandidaat <6)','swablu_regional'),
   ('Lotad (gaucho)','lotad_regional'),('Ludicolo gaucho (kandidaat <6)','lotad_regional/ludicolo')]
G=(110,190,160,255)
import os
def ic_pad(d): return S+d+'/icoon/'+('af' if os.path.exists(S+d+'/icoon/af') else 'kandidaat')+'/icon.png'
def rgba(p,box):
    im=Image.open(p); a=np.array(im.crop(box)); c=np.array(im.crop(box).convert('RGBA')); c[a==0]=(0,0,0,0); return Image.fromarray(c)
CW=128+128+128+30; cols=2; rows=(len(L)+1)//2
V=Image.new('RGBA',(cols*CW+10,rows*150+20+250),G); D=ImageDraw.Draw(V)
for i,(n,d) in enumerate(L):
    cfg=json.load(open(S+d+'/icoon/config.json')); x0=10+(i%cols)*CW; y0=10+(i//cols)*150
    V.alpha_composite(rgba(R+cfg['front'],(0,0,64,64)).resize((128,128),0),(x0,y0+14))
    for k in range(2): V.alpha_composite(rgba(ic_pad(d),(0,32*k,32,32*k+32)).resize((128,128),0),(x0+128+5+k*133,y0+14))
    D.text((x0,y0),n,fill=(0,0,0,255))
y=rows*150+30
for i,(n,d) in enumerate(L):
    ic=rgba(ic_pad(d),(0,0,32,32))
    V.alpha_composite(ic,(10+i*34,y)); V.alpha_composite(ic.resize((96,96),0),(10+(i%8)*100,y+36+(i//8)*100))
V.save(S+'icoon_proefrit/batch_C.png'); print(V.size)
