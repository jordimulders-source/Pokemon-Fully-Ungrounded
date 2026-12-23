"""Gaucho r3: Gemini-front (64x64 raster) -> GBA, vorm 1:1, 15 kleuren met de hand gekozen. Vanuit de repo-root.
A = poncho met drie roden, bal in poncho-rood; B = eigen fel balrood, poncho met twee roden.
C = elke modelkleur met de hand aan een kleur van hetzelfde materiaal gekoppeld; huid- en broeklicht delen een kleur, zo passen drie poncho-roden en het balrood."""
import sys; sys.argv=['x','gaucho']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image, ImageDraw
R='docs/concept/sprites/trainers_sielo/gaucho/r3/'; T='graphics/trainers/front_pics/'
a=np.array(Image.open(R+'gemini_front.jpg').convert('RGB')).astype(float); c=a.shape[0]/64
o=z.raster(a,0,0,c,64,64); m=z.figuur(o)
wit,blauw,grijs,zandL,zandM,huidL,huidM,huidD,bruin=(255,255,255),(214,222,231),(150,151,150),(238,218,166),(203,180,132),(252,210,185),(239,177,143),(204,140,107),(126,84,72)
hoedM,hoedD,zwart=(82,89,106),(43,50,61),(12,12,14)
PAL={'a':[wit,blauw,grijs,zandL,zandM,huidL,huidM,huidD,bruin,(176,42,54),(137,28,40),(92,25,31),hoedM,hoedD,zwart],
     'b':[wit,blauw,grijs,zandL,zandM,huidL,huidM,huidD,bruin,(250,88,76),(176,42,54),(108,26,36),hoedM,hoedD,zwart]}
for k,P in PAL.items():
    P=np.array(P,float); f=z.index(o,m,P)
    e=np.sqrt(((o-P[f-1])**2).sum(2))*m
    print(k,[(int(x),int(y),o[y,x].astype(int).tolist(),P[f[y,x]-1].astype(int).tolist()) for y,x in zip(*np.unravel_index(e.ravel().argsort()[::-1][:14],e.shape))])
    z.bewaar(f,P,R+f'uit/front_{k}.png')
# C: modelkleur -> index
Q=np.array([wit,blauw,(152,154,158),(244,215,174),zandM,huidM,huidD,bruin,(250,88,76),(176,42,54),(137,28,40),(88,26,32),hoedM,hoedD,zwart],float)
KOPPEL={(253,253,252):1,(214,222,231):2,(183,183,177):3,(154,158,168):3,(145,146,140):3,(127,135,150):3,(252,210,185):4,(236,216,165):4,(205,183,134):5,(169,141,100):5,
 (239,179,145):6,(220,156,122):7,(204,140,107):7,(147,104,72):8,(109,71,75):8,(103,62,45):8,(250,94,81):9,(220,64,65):9,(173,41,53):10,(137,28,40):11,(97,25,31):12,(67,38,35):12,(76,83,99):13,(43,50,61):14,(28,28,27):15,(1,1,1):15}
K=np.array(list(KOPPEL),float); f=np.array(list(KOPPEL.values()))[((o[:,:,None]-K)**2).sum(3).argmin(2)]; f[~m]=0
print('C fout gem',np.sqrt(((o-Q[f-1])**2).sum(2))[m].mean().round(1)); z.bewaar(f,Q,R+'uit/front_c.png')
# D: als C, maar broeklicht is de zandkleur van het model; huid heeft licht + schaduw + rand
QD=Q.copy(); QD[3]=zandL; QD[5]=(246,192,160)
KD=dict(KOPPEL); KD[(252,210,185)]=6
fd=np.array(list(KD.values()))[((o[:,:,None]-K)**2).sum(3).argmin(2)]; fd[~m]=0
print('D fout gem',np.sqrt(((o-QD[fd-1])**2).sum(2))[m].mean().round(1)); z.bewaar(fd,QD,R+'uit/front_d.png')
def g(q,s):
    i=Image.open(q).crop((0,0,64,64)); c=i.getpalette(); c[:3]=[232,240,232]; i.putpalette(c); return i.convert('RGB').resize((64*s,64*s),0)
V=Image.new('RGB',(5*330,1130),(232,240,232)); d=ImageDraw.Draw(V)
V.paste(Image.open(R+'gemini_front.jpg').resize((320,320),0),(0,24)); d.text((8,6),'Jouw model',fill=(0,0,0))
for n,k in enumerate('abcd'): V.paste(g(R+f'uit/front_{k}.png',5),(330*(n+1),24)); d.text((330*(n+1)+8,6),'Sprite '+k.upper(),fill=(0,0,0))
for r,L in enumerate((['gentleman','hiker','D','fisherman','expert_m','sailor'],['ruin_maniac','camper','black_belt','elite_four_drake','leader_wattson','collector'])):
    for k,q in enumerate(L): V.paste(g(R+'uit/front_d.png' if q=='D' else T+q+'.png',4 if r<9 else 3),(k*270+10,380+r*290)); d.text((k*270+18,362+r*290),q,fill=(0,0,0))
V=V.crop((0,0,1650,940)); V.save(R+'vel.png')
