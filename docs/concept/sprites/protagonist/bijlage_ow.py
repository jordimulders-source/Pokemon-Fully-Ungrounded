"""Bijlagen voor de overworldprompts: eigen front+rug op 8x, en Emerald-gym leaders als grafisch voorbeeld op 16x."""
from PIL import Image
D='docs/concept/sprites/protagonist/r2/'; G='graphics/object_events/pics/people/gym_leaders/'
def rgba(p,box=None):
    im=Image.open(p)
    if box: im=im.crop(box)
    m=im.point(lambda v:255 if v else 0,'L') if im.mode=='P' else None
    r=im.convert('RGB'); o=Image.new('RGB',r.size,'white'); o.paste(r,(0,0),m); return o
for k in('v1','m2'):
    W=Image.new('RGB',(1120,576),'white')
    for i,n in enumerate(('front','rug')): W.paste(rgba(f'{D}uit/{k}_{n}.png').resize((512,512),0),(32+i*544,32))
    W.save(f'{D}bijlage_ow_{k}.png')
W=Image.new('RGB',(6*16*18+7*24,32*18+48),'white')
for j,n in enumerate(('flannery','norman')):
    for i in range(3): W.paste(rgba(f'{G}{n}.png',(i*16,0,i*16+16,32)).resize((288,576),0),(24+(j*3+i)*312,24))
W.save(D+'bijlage_ow_stijl.png')
