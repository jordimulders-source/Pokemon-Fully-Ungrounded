"""Vel + gif van de loopframes naast Man 1."""
from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/dada_team/ow/'; BG=(152,208,160); f=ImageFont.load_default(18)
def laad(p):
    i=Image.open(p); m=i.point(lambda v:255 if v else 0,'L'); o=Image.new('RGB',i.size,BG); o.paste(i.convert('RGB'),(0,0),m); return o
R=[('was: Gemini r2',laad(D+'r2_b.png')),('nu: voeten en pasjes van Emerald',laad(D+'zwartwit_loop.png')),('Emerald: man_1',laad('graphics/object_events/pics/people/man_1.png'))]
V=Image.new('RGB',(1170,3*280),BG); d=ImageDraw.Draw(V)
for k,(n,i) in enumerate(R): V.paste(i.resize((i.width*8,256),0),(8,k*280+22)); d.text((10,k*280+4),n,font=f,fill=(0,0,0))
V.save(D+'vel_loop.png')
G=[]
for s in (0,1,0,2):
    b=Image.new('RGB',(6*18,34),BG)
    for w,(_,i) in enumerate(R[1:]):
        for v in range(3): b.paste(i.crop(((v if s==0 else 3+2*v+s-1)*16,0,(v if s==0 else 3+2*v+s-1)*16+16,32)),(w*54+v*18+1,1))
    G.append(b.resize((b.width*6,b.height*6),0))
G[0].save(D+'loop.gif',save_all=True,append_images=G[1:],duration=133,loop=0)
