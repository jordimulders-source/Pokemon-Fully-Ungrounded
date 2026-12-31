"""Battle Girl r2: huid en haar van B (keuze Jordi, 31 dec), pakje in een andere kleur (index 10 licht, 11 midden, 13 schaduw).
Repo-root: python3 docs/concept/sprites/trainers_sielo/battle_girl/kleur_r2.py"""
from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/trainers_sielo/battle_girl/'; o=Image.open(D+'r1/b.png')
V={'B1':('turquoise',(115,230,213),(24,172,164),(16,106,115)),'B2':('geel',(255,238,115),(246,197,24),(164,115,16)),
'B3':('rood',(255,123,106),(213,41,49),(131,24,41)),'B4':('roze',(255,148,197),(230,65,139),(148,32,90)),
'B5':('groen',(148,222,98),(57,164,65),(32,98,57)),'B6':('paars',(197,148,246),(131,74,205),(82,41,139))}
def rgba(i):
    p=i.getpalette(); u=Image.new('RGBA',i.size); u.putdata([(0,0,0,0) if v==0 else tuple(p[v*3:v*3+3])+(255,) for v in i.get_flattened_data()]); return u
S=5; W=64*S+20; H=64*S+55; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
vel=Image.new('RGB',(W*3,H*2),(246,242,233)); d=ImageDraw.Draw(vel)
for q,(n,(t,a,b,c)) in enumerate(V.items()):
    i=o.copy(); p=i.getpalette()
    for j,k in ((10,a),(11,b),(13,c)): p[j*3:j*3+3]=k
    i.putpalette(p); i.save(D+f'r2/{n.lower()}.png')
    x=q%3*W+10; y=q//3*H+45; g=rgba(i).resize((64*S,64*S),0)
    d.rectangle((x,y,x+64*S,y+64*S),fill=(222,240,214)); vel.paste(g,(x,y),g); d.text((x,y-32),f'{n}: {t}',font=f,fill=(50,40,35))
vel.save(D+'r2/vel.png')
