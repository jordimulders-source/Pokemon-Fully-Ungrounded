"""Gaucho r2: Gemini-front (64x64 raster, cel 16) -> GBA, vorm 1:1, 15 kleuren met de hand gekozen per materiaal. Vanuit de repo-root; maakt ook vel.png."""
import sys; sys.argv=['x','gaucho']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image, ImageDraw
R='docs/concept/sprites/trainers_sielo/gaucho/r2/'; T='graphics/trainers/front_pics/'
import os; os.makedirs(R+'uit',exist_ok=True)
a=np.array(Image.open(R+'gemini_front.jpg').convert('RGB')).astype(float)
o=z.raster(a,0,0,16,64,64); m=z.figuur(o)
P=np.array([(242,242,240),(196,194,208),(246,172,130),(208,130,94),(146,82,70),(255,62,40),(172,36,48),(130,28,42),(92,24,34),(224,204,150),(176,154,112),(72,40,34),(62,58,64),(38,36,42),(22,22,20)],float)
f=z.index(o,m,P)
def zonder(y0,y1,x0,x1,verboden):
    """dichtstbijzijnde kleur opnieuw kiezen in een vak, zonder de kleuren van een ander materiaal"""
    Q=P.copy(); Q[[v-1 for v in verboden]]=9999
    for y in range(y0,y1):
        for x in range(x0,x1):
            if m[y,x]: f[y,x]=((Q-o[y,x])**2).sum(1).argmin()+1
zonder(36,41,27,33,[10,11,3,4])                     # gesp: grijs, geen zandkleur
for y in range(41,56):
    for x in range(20,45):
        if f[y,x]==5: f[y,x]=11                     # broek: geen huidschaduw
e=np.sqrt(((o-P[f-1])**2).sum(2))*m
print('grootste afwijking',[(int(x),int(y),o[y,x].astype(int).tolist(),P[f[y,x]-1].astype(int).tolist()) for y,x in zip(*np.unravel_index(e.ravel().argsort()[::-1][:16],e.shape))])
print('losse pixels buiten de figuur:',int(m.sum()),[(x,y) for y in range(64) for x in range(64) if m[y,x] and m[max(0,y-1):y+2,max(0,x-1):x+2].sum()<3])
z.bewaar(f,P,R+'uit/front.png')
def g(p,s):
    i=Image.open(p).crop((0,0,64,64)); q=i.getpalette(); q[:3]=[232,240,232]; i.putpalette(q); return i.convert('RGB').resize((64*s,64*s),0)
V=Image.new('RGB',(1552,860),(232,240,232)); d=ImageDraw.Draw(V)
V.paste(Image.open(R+'gemini_front.jpg').resize((512,512),0),(0,24)); V.paste(g(R+'uit/front.png',8),(520,24)); V.paste(g(R+'uit/front.png',2),(1200,150))
for x,y,t in((6,6,'Jouw model'),(526,6,'Sprite 64x64, 15 kleuren'),(1200,130,'Klein'),(6,550,'Naast andere trainers')): d.text((x,y),t,fill=(0,0,0))
for n,p in enumerate(['hiker','NIEUW','gentleman','expert_m','leader_wattson']): V.paste(g(R+'uit/front.png' if p=='NIEUW' else T+p+'.png',4),(20+n*300,580))
V.save(R+'vel.png')
