from PIL import Image, ImageDraw
R='docs/concept/sprites/trainers_sielo/fisherman/r3/'; T='graphics/trainers/front_pics/'
def g(p,s):
    i=Image.open(p); assert i.size==(64,64); pal=i.getpalette(); pal[:3]=[232,240,232]; i.putpalette(pal); return i.convert('RGB').resize((64*s,64*s),0)
V=Image.new('RGB',(1552,880),(232,240,232)); d=ImageDraw.Draw(V)
V.paste(Image.open(R+'gemini_front.jpg').resize((512,512)),(0,24)); V.paste(g(R+'uit/front.png',8),(520,24)); V.paste(g(T+'fisherman.png',8),(1040,24))
for x,t in((6,'Jouw model'),(526,'Sprite 64x64, 15 kleuren'),(1046,'Oude Fisherman')): d.text((x,6),t,fill=(0,0,0))
d.text((6,550),'Naast andere trainers',fill=(0,0,0))
for n,p in enumerate(['hiker','NIEUW','sailor','swimmer_m','camper']): V.paste(g(R+'uit/front.png' if p=='NIEUW' else T+p+'.png',4),(20+n*300,580))
V.save(R+'vel.png')
