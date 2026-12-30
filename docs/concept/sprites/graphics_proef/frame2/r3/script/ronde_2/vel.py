import sys; from PIL import Image,ImageDraw
import glob,os; S=os.path.dirname(os.path.abspath(__file__))+'/'
L=sys.argv[2:]; v=Image.new('RGB',(2*1000,-(-len(L)//2)*350),(120,170,120)); d=ImageDraw.Draw(v)
for i,n in enumerate(L):
    x,y=i%2*1000,i//2*350; d.text((x+4,y+2),n+'  frame 1 | oud | nieuw',fill=(0,0,0))
    a=Image.open(f'graphics/pokemon/{n}/anim_front.png'); a.info['transparency']=0; b=Image.open(S+n+'_anim_front.png'); a=a.convert('RGBA'); b=b.convert('RGBA')
    for k,(im,f) in enumerate(((a,0),(a,1),(b,1))):
        z=im.crop((0,64*f,64,64*f+64)).resize((320,320),0); v.paste(z,(x+k*328,y+20),z)
v.save(sys.argv[1])
