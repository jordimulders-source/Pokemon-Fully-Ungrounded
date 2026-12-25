from PIL import Image, ImageDraw, ImageFont
D='docs/concept/sprites/dada_team/'; BG=(232,240,232); f=ImageFont.load_default(20)
V=Image.new('RGB',(4*330,370),BG); d=ImageDraw.Draw(V)
for x,(n,t) in enumerate((('zwartwit','zwart-wit'),('witzwart','wit-zwart'),('blauwroze','blauw-roze'),('roodgeel','rood-geel'))):
    i=Image.open(D+f'af/{n}_front.png'); p=i.getpalette(); p[:3]=BG; i.putpalette(p)
    V.paste(i.convert('RGB').resize((320,320),0),(x*330+5,42)); d.text((x*330+12,10),t,font=f,fill=(0,0,0))
V.save(D+'af/vel_fronts.png')
