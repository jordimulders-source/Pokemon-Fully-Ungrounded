#!/usr/bin/env python3
"""Proef: de werkplaats zoals je hem in een gevecht ziet (balken uit een echte schermfoto). Na r10/zet.py: python3 r10/gevecht.py"""
from PIL import Image,ImageDraw
G='../../../../graphics/pokemon/'; o=Image.open
def spr(p):
    i=o(p).convert('RGBA').crop((0,0,64,64)); g=i.getpixel((0,0)); i.putdata([(0,0,0,0) if c==g else c for c in i.get_flattened_data()]); return i
L=o('r10/ruimte_scherp.png').convert('RGBA'); B={n:o(f'r10/beeld_{n}.png').convert('RGBA') for n in('ledinaut','whirlipede','combee')}
l=B['ledinaut']; l.putdata([(0,0,0,0) if j//l.width>=42 and min(c[:3])>235 else c for j,c in enumerate(l.get_flattened_data())]); l.save('r10/beeld_ledinaut.png')
c=B['combee']; c=c.crop((0,20,c.width,c.height)); L.paste(c,(183,0),c)
w=B['whirlipede']; L.paste(w,(84,82-w.height),w); L.paste(l,(2,102-l.height),l); L.convert('RGB').save('r10/proef.png')
F=L.copy(); e=spr(G+'ledian/anim_front.png'); F.paste(e,(144,12),e); m=spr(G+'mewtwo/back.png'); b=m.getbbox(); F.paste(m,(40,112-b[3]),m)
s=o('../../gevechtsachtergronden/r2/gevechten_r2.png').convert('RGBA').crop((0,15,480,335)).resize((240,160),0)
M=Image.new('L',(240,160),0); d=ImageDraw.Draw(M); d.polygon([(0,16),(121,16),(113,35),(0,35)],fill=255); d.polygon([(133,77),(239,77),(239,112),(123,112),(123,110)],fill=255); d.rectangle((0,112,239,159),fill=255)
V=Image.new('RGBA',(240,160)); V.paste(F,(0,0)); V.paste(s,(0,0),M); V=V.convert('RGB')
O=Image.new('RGB',(960,1100),'white'); O.paste(L.convert('RGB').resize((960,448),0),(0,0)); O.paste(V.resize((960,640),0),(0,458)); O.save('r10/proef_vel.png')
