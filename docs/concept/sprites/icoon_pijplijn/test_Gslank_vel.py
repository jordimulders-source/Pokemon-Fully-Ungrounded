"""Vel test G+ slank: per soort front | Gemini-model | icoon uit het model (gs) | icoon uit de front (gf);
Zapacha ook het goedgekeurde icoon; onderaan alle iconen op 1x (en 3x) tussen echte Gen 7-9-iconen.
python3 icoon_pijplijn/test_Gslank_vel.py [gs-map] [gf-map]"""
import sys; from PIL import Image, ImageDraw
R='/home/user/Pokemon-Fully-Ungrounded/'; S=R+'docs/concept/sprites/'
gs=sys.argv[1] if len(sys.argv)>1 else 'gs2'; gf=sys.argv[2] if len(sys.argv)>2 else 'gf2'
SOORT=[('Zapacha','viscacha','viscacha.png'),('Coathief','coathief','coathief.png'),('Princadee','awki','awki.png')]
BG=(232,240,232); C=224; G=16
def ic(p):
    im=Image.open(p); im=im.crop((0,0,32,32))
    if im.mode=='P':   # index 0 = transparant (echte iconen hebben geen tRNS)
        a=im.convert('RGBA'); px=a.load(); ip=im.load()
        for y in range(32):
            for x in range(32):
                if ip[x,y]==0: px[x,y]=(0,0,0,0)
        return a
    return im.convert('RGBA')
kol=['front','Gemini-model','icoon uit model','icoon uit front','goedgekeurd']
v=Image.new('RGB',(G+5*(C+G),40+3*(C+40)+300),BG); d=ImageDraw.Draw(v)
for i,k in enumerate(kol): d.text((G+i*(C+G),12),k,fill=(0,0,0))
for j,(n,s,f) in enumerate(SOORT):
    y=40+j*(C+40); d.text((G,y),n,fill=(0,0,0)); y+=14
    ims=[Image.open(S+f'{s}/af/{f}').convert('RGBA').crop((0,0,64,64)).resize((C,C),Image.NEAREST)]
    m=Image.open(S+f'{s}/icoon/gemini/r1_slank.png').convert('RGBA'); ims.append(m.resize((C,C),Image.LANCZOS))
    ims+= [ic(S+f'{s}/icoon/{g}/icon.png').resize((C,C),Image.NEAREST) for g in (gs,gf)]
    if s=='viscacha': ims.append(ic(S+'viscacha/icoon/af/icon.png').resize((C,C),Image.NEAREST))
    for i,im in enumerate(ims): v.paste(im,(G+i*(C+G),y),im)
echt=['yungoos','nickit','skwovet','rockruff','pikipek','trumbeak','rookidee','corvisquire']
rij=[ic(R+f'graphics/pokemon/{e}/icon.png') for e in echt[:4]]+[ic(S+'viscacha/icoon/af/icon.png')]+[ic(S+f'{s}/icoon/{g}/icon.png') for _,s,_ in SOORT for g in (gs,gf)]+[ic(R+f'graphics/pokemon/{e}/icon.png') for e in echt[4:]]
y0=40+3*(C+40); d.text((G,y0),'1x en 3x: yungoos nickit skwovet rockruff | Zapacha goedgekeurd | Zapacha model, front | Coathief model, front | Princadee model, front | pikipek trumbeak rookidee corvisquire',fill=(0,0,0))
for i,im in enumerate(rij):
    v.paste(im,(G+i*34,y0+20),im); b=im.resize((96,96),Image.NEAREST); v.paste(b,(G+(i%9)*100,y0+60+(i//9)*100),b)
v.save(S+'icoon_pijplijn/test_Gslank_vel.png'); print('ok')
