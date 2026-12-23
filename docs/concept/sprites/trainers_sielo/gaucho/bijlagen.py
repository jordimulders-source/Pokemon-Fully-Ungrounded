"""Bijlagen voor de Gaucho-prompts: Wattson-front op 12x, Gentleman-overworld (3 aanzichten) op 16x."""
from PIL import Image
D='docs/concept/sprites/trainers_sielo/gaucho/'
def maak(p,box,s,uit):
    im=Image.open(p).crop(box); m=im.point(lambda v:255 if v else 0,'L')
    o=Image.new('RGB',im.size,'white'); o.paste(im.convert('RGB'),(0,0),m)
    o.resize((im.width*s,im.height*s),0).save(D+uit)
maak('graphics/trainers/front_pics/leader_wattson.png',(0,0,64,64),12,'bijlage_front.png')
maak('graphics/object_events/pics/people/gentleman.png',(0,0,48,32),16,'bijlage_overworld.png')
