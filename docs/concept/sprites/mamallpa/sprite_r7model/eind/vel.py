import sys,numpy as np; from PIL import Image, ImageDraw
def op(im,bgc,z):
    b=Image.new('RGBA',im.size,bgc); b.alpha_composite(im.convert('RGBA')); return b.resize((im.size[0]*z,im.size[1]*z),Image.NEAREST)
def model(box=None):
    nat=Image.open('../natief.png').convert('RGBA')
    c=Image.new('RGBA',(192,192),(255,255,255,255)); c.paste(nat,(2,-21+21+0)) if False else None
    # spritecel (y,x) = natief (-21+3y, -2+3x) -> natief verschuiven met (+2,+21)
    c=Image.new('RGBA',(192,192),(255,255,255,255)); c.paste(nat,(2,21)); return c
e=Image.open(sys.argv[1]); r=Image.open('../r12/pachamama_r12.png'); out=sys.argv[2]
mod=model()
z=8; G=(200,200,200,255)
V=Image.new('RGB',(64*z*3+40,64*z+64*z//2+150+200),(255,255,255)); d=ImageDraw.Draw(V)
V.paste(op(e,G,z),(0,20)); V.paste(op(r,G,z),(64*z+20,20)); V.paste(mod.resize((64*z,64*z),Image.LANCZOS).convert('RGB'),(2*64*z+40,20))
d.text((4,4),'eind (8x)',fill=0); d.text((64*z+24,4),'r12 (8x)',fill=0); d.text((2*64*z+44,4),'model r7 (natief, zelfde kader)',fill=0)
y=64*z+30
for i,bgc in enumerate([(255,255,255,255),(232,232,224,255),(40,40,48,255),(0,0,0,255)]):
    V.paste(op(e,bgc,1),(10+i*80,y)); V.paste(op(r,bgc,1),(10+i*80,y+70))
d.text((340,y),'1x: eind (boven) / r12 (onder) op licht en donker',fill=0)
# romp-vergelijking 8x: rijen 26-63
Y0=26; h=64-Y0; zz=6
y2=y+150
crop=lambda im:im.convert('RGBA').crop((0,Y0,64,64))
V.paste(op(crop(e),G,zz),(0,y2)); V.paste(op(crop(r),G,zz),(64*zz+20,y2)); V.paste(mod.crop((0,3*Y0,192,192)).resize((64*zz,h*zz),Image.LANCZOS).convert('RGB'),(2*(64*zz+20),y2))
d.text((4,y2-12),'romp: eind | r12 | model',fill=0)
V=V.crop((0,0,V.size[0],y2+h*zz+10)); V.save(out)
