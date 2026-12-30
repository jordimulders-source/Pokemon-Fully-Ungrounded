"""Vel test P Princadee: model | p1 | p1_net (netjes afgewerkt) | p_pidgeotto (uit Pidgeotto-icoon) op 8x, en op 1x/3x tussen echte vogeliconen.
python3 icoon_pijplijn/test_P_princadee_vel.py"""
from PIL import Image, ImageDraw
R='/home/user/Pokemon-Fully-Ungrounded/'; S=R+'docs/concept/sprites/'
BG=(232,240,232); C=224; G=16
def ic(p,f=0):
    im=Image.open(p); im=im.crop((0,32*f,32,32*f+32)); a=im.convert('RGBA')
    if im.mode=='P':
        px=a.load(); ip=im.load()
        for y in range(32):
            for x in range(32):
                if ip[x,y]==0: px[x,y]=(0,0,0,0)
    return a
V=[('p1','princadee/icoon/p1/icon.png'),('p1_net','princadee/icoon/p1_net/icon.png'),('p_pidgeotto','princadee/icoon/p_pidgeotto/icon.png')]
v=Image.new('RGB',(G+5*(C+G),40+2*(C+30)+260),BG); d=ImageDraw.Draw(v)
for i,k in enumerate(['front','compact model']+[n for n,_ in V]): d.text((G+i*(C+G),12),k,fill=(0,0,0))
v.paste(Image.open(S+'princadee/af/princadee.png').convert('RGBA').crop((0,0,64,64)).resize((C,C),Image.NEAREST),(G,34))
m=Image.open(S+'princadee/icoon/gemini/r1_compact.png').convert('RGBA').resize((C,C),Image.LANCZOS); v.paste(m,(G+C+G,34))
for f in (0,1):
    for i,(n,p) in enumerate(V):
        im=ic(S+p,f).resize((C,C),Image.NEAREST); v.paste(im,(G+(i+2)*(C+G),34+f*(C+30)),im)
d.text((G+C+G,34+C+40),'onder: frame 2',fill=(0,0,0))
echt=['pidgey','pidgeotto','spearow','taillow','fletchling','pikipek','trumbeak','rookidee']
rij=[ic(R+f'graphics/pokemon/{e}/icon.png') for e in echt[:4]]+[ic(S+p) for _,p in V]+[ic(R+f'graphics/pokemon/{e}/icon.png') for e in echt[4:]]
y0=40+2*(C+30); d.text((G,y0),'1x en 3x: pidgey pidgeotto spearow taillow | p1 p1_net p_pidgeotto | fletchling pikipek trumbeak rookidee',fill=(0,0,0))
for i,im in enumerate(rij):
    v.paste(im,(G+i*34,y0+20),im); b=im.resize((96,96),Image.NEAREST); v.paste(b,(G+i*100,y0+60),b)
v.save(S+'icoon_pijplijn/test_P_princadee_vel.png'); print('ok')
