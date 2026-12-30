"""vergelijk.png: 8x Pidgeotto-icoon | Princadee-versie | huidig p1 | model (+ front), daarna 1x en 3x tussen echte vogeliconen."""
from PIL import Image, ImageDraw
D='docs/concept/sprites/princadee/icoon/'
def rgba(p):
    im=Image.open(p)
    if im.mode=='P':
        a=im.convert('RGBA'); px=im.load(); q=a.load()
        for y in range(im.height):
            for x in range(im.width):
                if px[x,y]==0: q[x,y]=(0,0,0,0)
        return a
    return im.convert('RGBA')
def up(im,k): return im.resize((im.width*k,im.height*k),Image.NEAREST)
BG=(176,200,184,255)
top=[('Pidgeotto icoon',up(rgba('graphics/pokemon/pidgeotto/icon.png'),8)),
     ('Princadee (p_pidgeotto)',up(rgba(D+'p_pidgeotto/icon.png'),8)),
     ('huidig p1',up(rgba(D+'p1/icon.png'),8)),
     ('model r1_compact',rgba(D+'gemini/r1_compact.png').resize((256,256),Image.LANCZOS)),
     ('front awki',up(rgba('docs/concept/sprites/princadee/af/princadee.png'),4))]
W=sum(t[1].width for t in top)+12*len(top)+12
rij=['pidgey','pidgeotto','spearow','taillow','swellow','starly','fletchling','pikipek','trumbeak','P','p1']
def ic(n):
    p={'P':D+'p_pidgeotto/icon.png','p1':D+'p1/icon.png'}.get(n,f'graphics/pokemon/{n}/icon.png')
    return rgba(p).crop((0,0,32,32))
H=12+16+512+20+16+40+20+16+3*36+12
vel=Image.new('RGBA',(W,H),BG); d=ImageDraw.Draw(vel); x=12
for naam,im in top:
    d.text((x,12),naam,fill=(0,0,0,255)); vel.paste(im,(x,30),im); x+=im.width+12
y=30+512+20; d.text((12,y),'1x tussen echte vogeliconen (P = Princadee-versie, p1 = huidig):',fill=(0,0,0,255)); y+=16
for i,n in enumerate(rij):
    im=ic(n); vel.paste(im,(12+i*36,y),im)
y+=40; d.text((12,y),'3x, zelfde rij: '+' '.join(rij),fill=(0,0,0,255)); y+=16
for i,n in enumerate(rij):
    im=up(ic(n),3); vel.paste(im,(12+i*100,y),im)
vel.save(D+'p_pidgeotto/vergelijk.png')
fr=[Image.open(D+'p_pidgeotto/icon.png').convert('RGBA').crop((0,32*k,32,32*k+32)).resize((128,128),Image.NEAREST) for k in (0,1)]
fr[0].save(D+'p_pidgeotto/icon_anim.gif',save_all=True,append_images=[fr[1]],duration=300,loop=0,disposal=2)
