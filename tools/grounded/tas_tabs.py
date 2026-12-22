"""Vakiconen van de tas (graphics/bag/fu_tabs.png): vijf itemiconen op 16x16 met één palet van 15 kleuren."""
import os
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__))+'/../..'
NAMEN=['potion','poke_ball','tm','sitrus_berry','town_map']
v=Image.new('RGBA',(16,80))
for n,naam in enumerate(NAMEN):
    i=Image.open(R+'/graphics/items/icons/%s.png'%naam);a=i.convert('RGBA')
    for y in range(24):
        for x in range(24):
            if i.getpixel((x,y))==0:a.putpixel((x,y),(0,0,0,0))
    a=a.crop(a.getbbox());s=16/max(a.size) if max(a.size)>16 else 1
    a=a.resize((round(a.width*s),round(a.height*s)),0);v.paste(a,((16-a.width)//2,n*16+(16-a.height)//2),a)
vol=[p[:3] for p in v.get_flattened_data() if p[3]>128]
b=Image.new('RGB',(len(vol),1));b.putdata(vol);q=b.quantize(15,method=1,kmeans=5,dither=0);pal=q.getpalette()[:45];pal+=[0]*(45-len(pal))
it=iter(q.get_flattened_data());o=Image.new('P',v.size);o.putpalette([255,0,255]+pal);o.putdata([next(it)+1 if p[3]>128 else 0 for p in v.get_flattened_data()])
o.save(R+'/graphics/bag/fu_tabs.png',bits=4)
