"""Latina nr. 8 (lichte jeans): donkere schoenen met kleuren uit haar eigen palet -> v3_schoen_<n>.png + vel_schoen_latina.png"""
import numpy as np, kleur_latina as K
from PIL import Image,ImageDraw
im=Image.open(K.F.D+'v3_kleur_8.png'); a=np.array(im); pal=im.getpalette()[:48]; P=np.array(pal).reshape(16,3)
def na(c): return 1+int(((K.F.lab(P[1:].astype(float))-K.F.lab(np.array(c,float)))**2).sum(1).argmin())
Z=(0,0,0); G=(58,58,64); D=(100,52,52); B=(176,107,74); J=(108,148,192); N=(58,84,130)
V=[('8a creme (nu)',None),('8b zwart',(G,Z,Z)),('8c donkergrijs',(G,G,Z)),('8d donkerbruin',(D,D,Z)),('8e cognac',(B,D,D)),('8f marineblauw',(N,N,Z))]
W=Image.new('RGB',(3*400,2*430),(200,216,200)); d=ImageDraw.Draw(W); o=K.o
for i,(naam,s) in enumerate(V):
    q=a.copy()
    if s:
        for y,x in zip(*np.where(K.S)): q[y,x]=na(s[0 if o[y,x,0]>228 else 1 if o[y,x,0]>170 else 2])
    u=Image.fromarray(q,'P'); u.putpalette(pal+[0]*720); u.save(K.F.D+f'v3_schoen_{"abcdef"[i]}.png',transparency=0,bits=4)
    g=u.convert('RGBA'); g.putalpha(Image.fromarray(((q>0)*255).astype(np.uint8)))
    h=g.resize((384,384),0); W.paste(h,(i%3*400-40,i//3*430+36),h)
    v=g.crop((18,48,50,64)).resize((160,80),0); W.paste(v,(i%3*400+235,i//3*430+330),v); d.text((i%3*400+20,i//3*430+8),naam,fill=(0,0,0),font_size=22)
W.save(K.F.D+'vel_schoen_latina.png')
