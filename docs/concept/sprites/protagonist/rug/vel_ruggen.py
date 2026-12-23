"""Overzicht van alle ruggen (front + 4 vakken) en een gif met alle worpen naast elkaar."""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
L=[('m1','af/m1_rug.png','Blonde man (af)'),('m2','rug/m2_rug_64_r1.png','Man, gestreepte hoed'),('m3','rug/m3_rug_64_r1.png','Man, gele muts'),('m4','rug/m4_rug_64_r1.png','Man, vissershoedje'),
('v1','rug/v1_rug_64_r1.png','Blonde vrouw: Gemini'),('v1','rug/v1_rug_64_r1b.png','Blonde vrouw B: lok + knot'),('v1','rug/v1_rug_64_r1c.png','Blonde vrouw C: alleen lok'),
('v2','rug/v2_rug_64_r1.png','Vrouw, paarse rugzak'),('v3','rug/v3_rug_64_r1.png','Vrouw, vlechten'),('v4','rug/v4_rug_64_r1.png','Vrouw, baret (oude beeld)'),('alien','rug/alien_rug_64_r1.png','Alien')]
def rgba(p):
    i=Image.open(p);a=np.array(i);P=np.array((i.getpalette()+[0]*48)[:48]).reshape(-1,3);o=np.zeros(a.shape+(4,),'uint8');o[...,:3]=P[a];o[...,3]=(a>0)*255
    assert len(set(a.ravel())-{0})<=15; return Image.fromarray(o)
S=4;f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(64*5*S+40,len(L)*(64*S+34)),(232,240,232));d=ImageDraw.Draw(W);D=[]
for r,(n,p,t) in enumerate(L):
    y=r*(64*S+34);d.text((10,y+4),t,(20,20,20),f);fr=rgba(f'af/{n}_front.png');b=rgba(p);D.append(b)
    for k,q in enumerate([fr]+[b.crop((0,64*k,64,64*k+64)) for k in range(4)]):
        q=q.resize((64*S,64*S),0);W.paste(q,(10+k*64*S+(20 if k else 0),y+34),q)
W.save('rug/vel_ruggen_r1.png')
G=[];ms=[]
for k,t in ((3,40),(0,16),(1,6),(2,16),(0,6),(3,30)):
    w=Image.new('RGB',(4*66,3*68),(200,224,200))
    for j,b in enumerate(D):
        q=b.crop((0,64*k,64,64*k+64));w.paste(q,(j%4*66,j//4*68+4),q)
    G.append(w.resize((w.width*3,w.height*3),0));ms.append(round(t*1000/60))
G[0].save('rug/worp_ruggen_r1.gif',save_all=True,append_images=G[1:],duration=ms,loop=0,disposal=1)
