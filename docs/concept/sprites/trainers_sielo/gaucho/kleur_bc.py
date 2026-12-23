"""Gaucho: B = zwarte rand aan de lichtkant (links/boven) en binnenlijnen in de donkere tint van het materiaal; C = B + kleuren zoals Emerald. Vorm gelijk aan A. Vanuit de repo-root."""
import sys; sys.argv=['x','gaucho']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image, ImageDraw
R='docs/concept/sprites/trainers_sielo/gaucho/r2/'; T='graphics/trainers/front_pics/'
i=Image.open(R+'uit/front.png'); A=np.array(i); P=np.array(i.getpalette()[3:48],float).reshape(-1,3)
# index: 1 wit 2 grijs 3-5 huid 6-9 rood 10-11 zand 12 riem 13-14 hoed/laars 15 zwart
lijn={1:13,2:13,3:5,4:5,5:5,6:9,7:9,8:9,9:9,10:12,11:12,12:12,13:14,14:14}
f=A.copy(); p=np.pad(A,1); n=0
for y in range(64):
    for x in range(64):
        if A[y,x]!=15: continue
        Y,X=y+1,x+1; op,on,li,re=p[Y-1,X],p[Y+1,X],p[Y,X-1],p[Y,X+1]
        schaduw=(re==0 or on==0) and not(li==0 or op==0)
        if schaduw: continue                                   # schaduwkant blijft zwart
        rand=0 in(op,on,li,re)
        k=[v for v in((re,on,li,op) if rand else(li,op,re,on)) if v not in(0,15)]
        if not k: continue
        if not rand and k[0] in(13,14): continue               # lijnen in hoed en laarzen blijven
        f[y,x]=lijn[int(k[0])]; n+=1
print('pixels gekleurd',n)
z.bewaar(f,P,R+'uit/front_b.png')
C=np.array([(255,255,255),(190,196,220),(255,190,144),(222,140,98),(140,76,56),(255,74,48),(206,44,52),(148,28,48),(96,20,40),(240,214,146),(192,158,98),(96,64,40),(98,98,122),(58,58,80),(16,16,24)],float)
z.bewaar(f,C,R+'uit/front_c.png')
def g(q,s):
    i=Image.open(q).crop((0,0,64,64)); c=i.getpalette(); c[:3]=[232,240,232]; i.putpalette(c); return i.convert('RGB').resize((64*s,64*s),0)
V=Image.new('RGB',(1360,1010),(232,240,232)); d=ImageDraw.Draw(V)
for k,(q,t) in enumerate((('front','A  zoals je model'),('front_b','B  gekleurde rand'),('front_c','C  gekleurde rand + Emerald-kleuren'))):
    V.paste(g(R+f'uit/{q}.png',7),(k*453,24)); d.text((k*453+8,6),t,fill=(0,0,0))
for r,L in enumerate((['gentleman','A','B','C','expert_m','sailor','leader_wattson'],['ruin_maniac','camper','black_belt','bird_keeper','psychic_m','elite_four_drake','collector'])):
    for k,q in enumerate(L):
        w={'A':'front','B':'front_b','C':'front_c'}.get(q); V.paste(g(R+f'uit/{w}.png' if w else T+q+'.png',4 if 0 else 3),(k*194,500+r*230)); d.text((k*194+8,484+r*230),q,fill=(0,0,0))
V.save(R+'vel_abc.png')
