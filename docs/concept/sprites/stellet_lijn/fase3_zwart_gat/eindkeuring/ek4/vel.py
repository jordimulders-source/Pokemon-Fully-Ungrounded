from PIL import Image, ImageDraw
LICHT=(238,238,228); DONKER=(40,40,52)
def rgba(p): return Image.open(p).convert('RGBA')
def op(im,bg,f):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.resize((im.width*f,im.height*f),Image.NEAREST)
e4,dj,e3=rgba('ek4.png'),rgba('ek4_dij.png'),rgba('../ek3/ek3.png')
dun=rgba('../../../../dundragoon/af/dundragoon.png'); awk=rgba('../../../../princadee/af/princadee.png')
m=Image.open('../../model/model.png').convert('RGB')
W=3*520+8; vel=Image.new('RGB',(W,1700),(255,255,255)); d=ImageDraw.Draw(vel)
y=4; d.text((4,y),'8x: ek4 (DC-eindkeuring) | ek4_dij (variant ronde voorste dij) | ek3 (Jordi: "ne edit is hem!")',fill=(0,0,0)); y+=14
for i,im in enumerate((e4,dj,e3)): vel.paste(op(im,LICHT,8),(4+i*520,y))
y+=520
d.text((4,y),'voorste dij 12x (x17-33, y44-60): ek3 | ek4 | ek4_dij | model (zelfde uitsnede, lokale fit S 11,8)',fill=(0,0,0)); y+=14
box=(17,44,33,60); f=12
for i,im in enumerate((e3,e4,dj)):
    c=op(im.crop(box),LICHT,f); dd=ImageDraw.Draw(c)
    for k in range(17): dd.line([(k*f,0),(k*f,16*f)],fill=(200,200,200)); dd.line([(0,k*f),(16*f,k*f)],fill=(200,200,200))
    vel.paste(c,(4+i*200,y))
S,ox,oy=11.8,108,80
vel.paste(m.crop((int(ox+17*S),int(oy+44*S),int(ox+33*S),int(oy+60*S))).resize((192,192),Image.LANCZOS),(4+3*200,y))
y+=200
d.text((4,y),'1x/2x licht en donker: ek4 | ek4_dij        maatstaf 4x: Dundragoon | Princadee (awki)',fill=(0,0,0)); y+=14
x=4
for im in (e4,dj):
    for bg in (LICHT,DONKER):
        vel.paste(op(im,bg,1),(x,y)); vel.paste(op(im,bg,2),(x+70,y)); x+=210
vel.paste(op(e4,LICHT,4),(x,y)); vel.paste(op(dun,LICHT,4),(x+262,y)); vel.paste(op(awk,LICHT,4),(x+524,y))
y+=262
vel.crop((0,0,W,y)).save('vel.png')
