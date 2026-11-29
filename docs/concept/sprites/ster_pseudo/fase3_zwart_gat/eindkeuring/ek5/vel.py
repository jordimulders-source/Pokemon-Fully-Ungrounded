from PIL import Image, ImageDraw
LICHT=(238,238,228); DONKER=(40,40,52)
def rgba(p): return Image.open(p).convert('RGBA')
def op(im,bg,f):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.resize((im.width*f,im.height*f),Image.NEAREST)
e5,e4=rgba('ek5.png'),rgba('../ek4/ek4_dij.png')
m=Image.open('../../model/model.png').convert('RGB')
W=2*520+8; vel=Image.new('RGB',(W,2000),(255,255,255)); d=ImageDraw.Draw(vel)
y=4; d.text((4,y),'8x: ek5 | ek4_dij',fill=(0,0,0)); y+=14
for i,im in enumerate((e5,e4)): vel.paste(op(im,LICHT,8),(4+i*520,y))
y+=520
box=(18,43,58,64); f=12; w,h=(box[2]-box[0])*f,(box[3]-box[1])*f
d.text((4,y),'poten + staart 12x (x18-57, y43-63): ek5 | model (fit 12,4/91/49; staart naar de spies getrokken) | ek4_dij',fill=(0,0,0)); y+=14
def raster(im):
    c=op(im.crop(box),LICHT,f); dd=ImageDraw.Draw(c)
    for k in range(box[2]-box[0]+1): dd.line([(k*f,0),(k*f,h)],fill=(205,205,205))
    for k in range(box[3]-box[1]+1): dd.line([(0,k*f),(w,k*f)],fill=(205,205,205))
    return c
vel=vel.resize((max(W,w+8),2000)) if w+8>W else vel; d=ImageDraw.Draw(vel)
vel.paste(raster(e5),(4,y)); y+=h+6
S,ox,oy=12.4,91,49
vel.paste(m.crop((int(ox+box[0]*S),int(oy+box[1]*S),int(ox+box[2]*S),int(oy+box[3]*S))).resize((w,h),Image.LANCZOS),(4,y)); y+=h+6
vel.paste(raster(e4),(4,y)); y+=h+8
d.text((4,y),'1x/2x licht en donker: ek5 | ek4_dij',fill=(0,0,0)); y+=14
x=4
for im in (e5,e4):
    for bg in (LICHT,DONKER):
        vel.paste(op(im,bg,1),(x,y)); vel.paste(op(im,bg,2),(x+70,y)); x+=210
y+=134
vel.crop((0,0,vel.width,y)).save('vel.png')
