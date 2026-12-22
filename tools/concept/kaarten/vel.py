from maps import *
from PIL import ImageFont
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
rows=[('Elke stad: Center en Mart (Sielo-versie, links het gewone van Emerald)',PUNA[1],[lift('PetalburgCity',19,13,23,17),pc(),mart(),gym()]),
('Startstad: baksteen en golfplaat',PUNA[1],[zinc(4,ROOD,BAKSTEEN),zinc(5,ZINK,BAKSTEEN),zinc(4,GROEN,OKERM),flat('g',BAKSTEEN,ZINK),flat('t',BAKSTEEN,ZINK),STATION_L]),
('Zoutvlakte: zoutblokken en roestig dak',ZP[2],[flat('m',ZOUT,ROEST),zinc(5,ROEST,ZOUT),flat('g',ZOUT,ZINK),flat('m',ZOUT),gym(ZOUT)]),
('Sneeuwbergen: pannendak met sneeuw',(205,230,246),[snowcap(pan(5,ROEST,WIT,ROEST)),snowcap(pan(4,ROEST,WIT,BLAUW)),snowcap(pc()),snowcap(mart()),snowcap(gym(),14)]),
('Woestijndorp: leem, platte daken',ROAD[1],[flat('m',ADOBE),flat('w',OKERM),flat('n',ADOBE),flat('xl',ADOBE)]),
('Ruïnestad: wit met rode pannen, Inca-muren',(115,197,164),[pan(5,hout=BLAUW),pan(4,hout=GROEN),pan(5,hout=ROEST),temple(),INCA]),
('Havenstad (voorstel): hoge stadshuizen',(115,197,164),[flat('T',OKERM,ZINK),flat('t',ROZE,ZINK),flat('w',WIT,ZINK),flat('m',ROZE,ZINK)]),
('Strandstad (voorstel): felle pastels',(115,197,164),[pan(4,TERRA,ROZE,ROEST),zinc(5,OKER,LICHTBL),zinc(4,ROOD,ROZE),flat('g',LICHTBL,WIT),flat('t',OKERM,WIT)]),
('Smeltkroes (voorstel): wit hout, donkere daken',(115,197,164),[pan(5,ZINK,WIT,GROEN),pan(4,ROEST,WIT,GROEN),zinc(5,ROEST,WIT),flat('g',WIT,ROEST)])]
W=520;H=sum(max(s.h*16 for s in r[2])+30 for r in rows);o=Image.new('RGBA',(W,H),(32,40,64,255));o=o.resize((W*2,H*2));d=ImageDraw.Draw(o);y=0
for t,bg,ss in rows:
    h=max(s.h*16 for s in ss); d.text((12,y*2+6),t,font=F(20),fill=(255,255,255)); d.rectangle((0,(y+18)*2,W*2,(y+h+26)*2),fill=tuple(bg)); x=6
    for s in ss: i=s.img(2);o.alpha_composite(i,(x*2,(y+22+h-s.h*16)*2));x+=s.w*16+8
    if x>W+8: print('breed',t,x)
    y+=h+30
o.convert('RGB').save(OUT+'gebouwen.png')
