# Stap 2: elke natieve modelpixel naar een index van icoonpalet pal5 (vaste ankers per kleurgroep)
from PIL import Image; import numpy as np
PAL=[l.split() for l in open('../../../../../../graphics/pokemon/icon_palettes/pal5.pal').read().split('\n')[3:19]]
PAL=[tuple(map(int,p)) for p in PAL]
N=np.load('natief.npy')
A=[ # (modelkleur, index)
((22,12,12),15),((40,16,16),15),
((60,48,38),14),((72,50,44),14),((86,62,50),14),
((112,84,72),6),((125,90,76),6),((132,100,86),6),
((140,46,36),14),((112,36,36),14),((160,52,38),10),((178,62,38),10),
((204,84,48),10),((192,74,48),10),((214,108,50),13),((216,140,60),13),
((216,158,72),7),((206,180,86),8),((168,132,60),8),((158,120,60),8),
((240,216,108),9),((250,236,150),9),
((228,228,216),3),((180,175,170),2),
((120,98,182),11),((135,110,195),11),((205,192,240),12),
]
bg=(np.abs(N-250).sum(2)<25)|(N.min(2)>238)
I=np.zeros((64,64),int)
for y in range(64):
  for x in range(64):
    if bg[y,x]: continue
    c=N[y,x]; I[y,x]=min(A,key=lambda a:sum((c-np.array(a[0]))**2))[1]
np.save('klassen.npy',I)
im=Image.new('P',(64,64)); im.putpalette(sum(PAL,())); im.putdata(I.flatten().tolist()); im.save('klassen.png')
im.convert('RGB').resize((512,512),0).save('klassen_8x.png')
