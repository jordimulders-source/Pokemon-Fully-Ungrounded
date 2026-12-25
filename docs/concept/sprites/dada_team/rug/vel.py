from PIL import Image
import sys
D='docs/concept/sprites/dada_team/rug/'
V=Image.new('RGB',(4*326,3*326),(152,208,160))
for r,p in enumerate((D+'achterstevoren_64.png',D+'laten_vallen_64.png','docs/concept/sprites/protagonist/af/m3_rug.png')):
    i=Image.open(p); m=i.point(lambda v:255 if v else 0,'L'); o=Image.new('RGB',i.size,(152,208,160)); o.paste(i.convert('RGB'),(0,0),m)
    for k in range(4): V.paste(o.crop((0,64*k,64,64*k+64)).resize((320,320),0),(k*326,r*326))
V.save(D+'vel_r1.png')
