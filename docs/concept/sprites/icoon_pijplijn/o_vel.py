"""Vel test O: per soort front | Gemini-model | icoon 8x (frame 1) | vergelijking (goedgekeurd icoon of niets) + 1x tussen echte iconen.
python3 icoon_pijplijn/o_vel.py uit.png  soort:front:model:icoon[:vergelijk] ...   (paden relatief aan docs/concept/sprites)"""
import sys; from PIL import Image, ImageDraw
R='/home/user/Pokemon-Fully-Ungrounded/'
def rg(p, box=None):
    im=Image.open(p); 
    if im.mode=='P': im.info['transparency']=0
    im=im.convert('RGBA'); return im.crop(box) if box else im
bg=(98,156,131,255); Z=256; G=16; T=22
rijen=[a.split(':') for a in sys.argv[2:]]
buren=['zigzagoon','sentret','rattata','linoone','eevee','raticate']
v=Image.new('RGBA',(G+5*(Z+G),len(rijen)*(Z+T+G)+G),(255,255,255,255)); d=ImageDraw.Draw(v)
for r,(naam,front,model,icoon,*verg) in enumerate(rijen):
    y=G+r*(Z+T+G)
    tegels=[(f'{naam}: front',rg(front,(0,0,64,64)).resize((Z,Z),0),True),(f'{naam}: Gemini-model',rg(model).resize((Z,Z),1),False),
            (f'{naam}: icoon (8x)',rg(icoon,(0,0,32,32)).resize((Z,Z),0),True)]
    if verg: tegels.append((f'{naam}: goedgekeurd icoon',rg(verg[0],(0,0,32,32)).resize((Z,Z),0),True))
    # 1x tussen echte iconen (x2 zodat het zichtbaar is)
    rij=Image.new('RGBA',(32*4,32*2),bg)
    for i,b in enumerate(buren[:3]):
        try: rij.alpha_composite(rg(R+f'graphics/pokemon/{b}/icon.png',(0,0,32,32)),(i*32+(32 if i else 0),0))
        except Exception: pass
    rij.alpha_composite(rg(icoon,(0,0,32,32)),(32,0))
    for i,b in enumerate(buren[3:]): 
        try: rij.alpha_composite(rg(R+f'graphics/pokemon/{b}/icon.png',(0,0,32,32)),(i*32+(32 if i else 0),32))
        except Exception: pass
    tegels.append(('1x tussen echte iconen (2x)',rij.resize((Z,Z//2),0),True))
    for i,(t,im,achter) in enumerate(tegels):
        x=G+i*(Z+G); d.text((x,y),t,fill=(0,0,0,255))
        tile=Image.new('RGBA',(Z,Z),bg if achter else (255,255,255,255)); tile.alpha_composite(im); v.paste(tile,(x,y+T))
v.save(sys.argv[1])
