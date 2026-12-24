from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/dada_team/ow/'; P='graphics/object_events/pics/people/'; BG=(152,208,160); f=ImageFont.load_default(18)
V=Image.new('RGB',(3*300,2*230),BG); d=ImageDraw.Draw(V)
for k,(n,p) in enumerate((('ronde 1',D+'r1.png'),('ronde 2 A (Gemini)',D+'r2_a.png'),('ronde 2 B (oog 1 lager)',D+'r2_b.png'),('Emerald: man_1',P+'man_1.png'),('Emerald: black_belt',P+'black_belt.png'),('Emerald: bug_catcher',P+'bug_catcher.png'))):
    i=Image.open(p).crop((0,0,48,32)); m=i.point(lambda v:255 if v else 0,'L'); o=Image.new('RGB',(48,32),BG); o.paste(i.convert('RGB'),(0,0),m)
    x,y=k%3*300,k//3*230; V.paste(o.resize((288,192),0),(x+6,y+30)); d.text((x+10,y+6),n,font=f,fill=(0,0,0))
V.save(D+'vel_r2.png')
