"""Schematische regioschets v1 (9 dec). Blokjes en lijnen, werktitels, geen echte plaatsnamen.
Uitvoer: docs/concept/regiokaart/regioschets1.png"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1700, 1080
img = Image.new("RGB", (W, H), (236, 242, 230))
d = ImageDraw.Draw(img)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f = ImageFont.truetype(F, 13); fb = ImageFont.truetype(FB, 14); ft = ImageFont.truetype(FB, 22); fs = ImageFont.truetype(F, 12)

# soort: gym, hub, plek, later, pg
N = {
 "start": (780, 210, "hub", "Hoge stad (start)\nteleféricos, niveaus\ngaan later open"),
 "hoogvl": (690, 320, "plek", "Hoogvlakte\nmeren, droogte"),
 "g1": (610, 420, "gym", "1 Ground\nzoutvlaktedorp"),
 "schroot": (500, 480, "plek", "Schroothoop\n(treinkerkhof)"),
 "spiegel": (640, 520, "pg", "Zoutvlakte-spiegel\n(post-game)"),
 "lagune": (470, 360, "plek", "Rode lagune\ngeisers"),
 "g3": (360, 270, "gym", "3 Fire\nAtacama-stadje"),
 "krater": (240, 200, "plek", "Kratervallei +\ndungeon (Cosmic-hints)"),
 "ruimte": (110, 90, "later", "De ruimte\n(late game)"),
 "sneeuw2": (380, 140, "later", "Meer besneeuwde\nbergen (later)"),
 "pas": (580, 170, "plek", "Hoge pas\n(terugweg na gym 3)"),
 "g2": (930, 110, "gym", "2 Ice\nsneeuwbergen"),
 "wolk": (1060, 55, "later", "Wolkendungeon\n(donderwolken)"),
 "meer": (930, 270, "plek", "Hoog meer\nverzonken stad,\ndrijvende eilanden"),
 "g4": (1110, 220, "gym", "4 Dragon\nCuzco-stad"),
 "tempel": (1240, 130, "plek", "Psychic tempel\n(layout verandert)"),
 "ruines": (1180, 320, "plek", "Ruïnes"),
 "kleur": (1030, 370, "plek", "Kleurenberg\n(kleurpuzzel)"),
 "vr": (1330, 230, "later", "Victory Road\n(deels geblokkeerd)"),
 "league": (1480, 170, "gym", "League"),
 "afdaling": (820, 420, "later", "Afdaling naar de jungle\n(later open)"),
 # middenstuk
 "cactus": (300, 400, "later", "Cactuswoestijn\n(na gym 4)"),
 "kloof": (250, 520, "plek", "Gekleurde kloven"),
 "wijn": (180, 620, "plek", "Wijnvallei"),
 "meren": (110, 720, "plek", "Zuidelijke meren"),
 "gletsjer": (60, 830, "plek", "Bewegende\ngletsjer"),
 "grot": (210, 830, "plek", "Grotten"),
 "kust": (300, 920, "plek", "Kust"),
 "g5": (440, 960, "gym", "5 Poison\nhavenmetropool"),
 "fabriek": (560, 870, "plek", "Industriële facility\n(zuurbaden, atomic)"),
 # na gym 5
 "waterval": (660, 790, "plek", "Enorme waterval\n(oversteken)"),
 "krimp": (790, 880, "plek", "Krimpwereld\n(subtropisch bos)"),
 "g6": (950, 960, "gym", "6 Bug\nstrandmetropool"),
 "glitch": (1080, 880, "later", "Glitch city\n(off the beaten path)"),
 "spook": (620, 610, "later", "Spooktrein\n(verlaten spoor)"),
 # noord
 "nevel": (1330, 470, "plek", "Nevelwoud"),
 "onweer": (1470, 400, "plek", "Onweersmoeras\n(alleen bij flits)"),
 "haven": (1580, 300, "hub", "Haven"),
 "galap": (1610, 110, "plek", "Galápagos\n(vangen zonder gevecht)"),
 "fairy": (1270, 610, "later", "Magicant-achtige\nfairy wereld"),
 "g7": (1580, 520, "gym", "7 Grass\nsmeltkroesstad"),
 "tafel": (1560, 660, "later", "Tafelberg (Mew)\nna gym 7"),
 # jungle
 "rivier": (1400, 720, "plek", "Rivier"),
 "rust": (1230, 750, "hub", "Rest houses"),
 "woud": (1080, 690, "plek", "Verdronken woud\n(twee toestanden)"),
 "g8": (900, 650, "gym", "8 Cosmic\ndiepe jungle"),
}
E = [  # (a, b, soort)  route / later / water / fly / pg / vr
 ("start","hoogvl","route"),("hoogvl","g1","route"),("g1","schroot","route"),("g1","spiegel","pg"),
 ("start","g2","route"),("g2","wolk","later"),
 ("g1","lagune","route"),("lagune","g3","route"),("g3","krater","route"),("krater","ruimte","later"),
 ("g3","sneeuw2","later"),("g3","pas","route"),("pas","start","route"),("g2","pas","route"),
 ("start","meer","route"),("meer","g4","route"),("g4","tempel","route"),("g4","ruines","route"),
 ("meer","kleur","route"),("kleur","g4","route"),("g4","vr","vr"),("vr","league","vr"),
 ("start","afdaling","later"),("afdaling","g8","later"),
 ("g3","cactus","later"),("cactus","kloof","route"),("kloof","schroot","route"),("kloof","wijn","route"),
 ("wijn","meren","route"),("meren","gletsjer","route"),("meren","grot","route"),("grot","kust","route"),
 ("gletsjer","kust","route"),("kust","g5","route"),("g5","fabriek","route"),
 ("g5","waterval","route"),("fabriek","waterval","route"),("waterval","krimp","route"),("krimp","g6","route"),
 ("g6","glitch","later"),("schroot","spook","later"),("spook","waterval","later"),
 ("g6","nevel","fly"),("nevel","onweer","route"),("onweer","haven","route"),("haven","galap","water"),
 ("haven","g7","route"),("nevel","fairy","later"),("g7","tafel","later"),("onweer","g7","route"),
 ("g7","rivier","water"),("rivier","rust","water"),("rust","woud","water"),("woud","g8","water"),
 ("g6","g7","pg"),("g8","nevel","route"),
]
COL = {"route":(214,150,40),"later":(140,140,140),"water":(60,120,210),"fly":(150,90,190),"pg":(190,190,190),"vr":(200,40,40)}

def dashed(a,b,col,w):
    (x1,y1),(x2,y2)=a,b; L=math.hypot(x2-x1,y2-y1); n=int(L//14)
    for i in range(n):
        if i%2==0:
            t1=i/n; t2=min(1,(i+1)/n)
            d.line([(x1+(x2-x1)*t1,y1+(y2-y1)*t1),(x1+(x2-x1)*t2,y1+(y2-y1)*t2)],fill=col,width=w)

for a,b,k in E:
    pa,pb=N[a][:2],N[b][:2]
    if k=="route": d.line([pa,pb],fill=COL[k],width=6)
    else: dashed(pa,pb,COL[k],4)

for key,(x,y,k,t) in N.items():
    mf = fb if k=="gym" else f
    tw = max(d.textlength(l, font=mf) for l in t.split("\n")); th = 16*len(t.split("\n"))
    bw, bh = tw/2+8, th/2+5
    if k=="gym":
        d.rounded_rectangle([x-bw,y-bh,x+bw,y+bh],8,fill=(220,60,50),outline=(110,20,20),width=2); tc=(255,255,255); font=fb
    elif k=="hub":
        d.rounded_rectangle([x-bw,y-bh,x+bw,y+bh],12,fill=(70,120,200),outline=(30,50,100),width=2); tc=(255,255,255); font=f
    elif k=="plek":
        d.rectangle([x-bw,y-bh,x+bw,y+bh],fill=(250,232,180),outline=(160,110,30),width=2); tc=(40,30,10); font=f
    elif k=="later":
        d.rectangle([x-bw,y-bh,x+bw,y+bh],fill=(245,245,245),outline=(120,120,120),width=2); tc=(60,60,60); font=f
    else:
        d.rectangle([x-bw,y-bh,x+bw,y+bh],fill=(230,230,230),outline=(170,170,170),width=1); tc=(110,110,110); font=f
    d.multiline_text((x,y),t,fill=tc,font=font,anchor="mm",align="center",spacing=3)

d.text((20,1000),"Regioschets v1 (schema, 9 dec) – voorstel Claude op basis van Jordi's besluiten; werktitels, geen echte namen",fill=(30,30,30),font=fb)
lx=20; ly=1030
for lab,k in [("route","route"),("later open / blokkade","later"),("water/boot","water"),("Fly","fly"),("post-game","pg"),("Victory Road","vr")]:
    if k=="route": d.line([(lx,ly+8),(lx+40,ly+8)],fill=COL[k],width=6)
    else: dashed((lx,ly+8),(lx+40,ly+8),COL[k],4)
    d.text((lx+48,ly),lab,fill=(30,30,30),font=fs); lx+=60+d.textlength(lab,font=fs)
for lab,c in [("gymstad",(220,60,50)),("hub/dorp",(70,120,200)),("plek/dungeon",(250,232,180)),("later bereikbaar",(245,245,245))]:
    d.rectangle([lx,ly,lx+22,ly+16],fill=c,outline=(80,80,80)); d.text((lx+28,ly),lab,fill=(30,30,30),font=fs); lx+=40+d.textlength(lab,font=fs)
out=os.path.join(os.path.dirname(__file__),"../../docs/concept/regiokaart/regioschets1.png")
img.save(out); print(out)
