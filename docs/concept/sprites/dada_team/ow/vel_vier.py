from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/dada_team/'; BG=(152,208,160); f=ImageFont.load_default(18)
def laad(p):
    i=Image.open(p); m=i.point(lambda v:255 if v else 0,'L'); o=Image.new('RGB',i.size,BG); o.paste(i.convert('RGB'),(0,0),m); return o
N=('zwartwit','witzwart','blauwroze','roodgeel'); R=[laad(D+f'af/{n}_overworld.png') for n in N]+[laad('graphics/object_events/pics/people/man_1.png')]
V=Image.new('RGB',(9*16*7+470,5*200),BG); d=ImageDraw.Draw(V)
for k,i in enumerate(R):
    d.text((8,k*200+2),(N+('Emerald: man_1',))[k],font=f,fill=(0,0,0)); V.paste(i.resize((1008,224),0).crop((0,60,1008,224)),(4,k*200+28))
    if 0<k<4:
        g=Image.open(D+f'ow/gemini_{N[k]}_r1.png').convert('RGB'); V.paste(g.resize((288,192)).crop((0,20,288,192)),(1050,k*200+24)); d.text((1050,k*200+2),'Gemini-model',font=f,fill=(0,0,0))
V.save(D+'ow/vel_vier.png')
G=[]
for s in (0,1,0,2):
    b=Image.new('RGB',(4*20,3*34),BG)
    for w,i in enumerate(R[:4]):
        for v in range(3):
            q=v if s==0 else 3+2*v+s-1; b.paste(i.crop((q*16,0,q*16+16,32)),(w*20+2,v*34+1))
    G.append(b.resize((b.width*6,b.height*6),0))
G[0].save(D+'ow/loop_vier.gif',save_all=True,append_images=G[1:],duration=133,loop=0)
