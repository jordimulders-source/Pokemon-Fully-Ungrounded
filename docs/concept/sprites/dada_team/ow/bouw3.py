"""Overworld wit-zwart, blauw-roze, rood-geel: hoofd van Gemini (achteraanzicht = schone basis, ogen en neus op de plek van het model),
lijf en pasjes van af/zwartwit_overworld.png in eigen kleuren."""
import sys, numpy as np
from PIL import Image
sys.path.insert(0,'docs/concept/sprites/dada_team/ow'); from lees3 import lees
D='docs/concept/sprites/dada_team/'
B=np.array(Image.open(D+'af/zwartwit_overworld.png')); BP=Image.open(D+'af/zwartwit_overworld.png').getpalette()
def soort(i):   # index zwart-wit -> z(wart) d(onker) g(rijs) w(it)
    l=BP[3*i]; return 'z' if l<20 else 'd' if l<80 else 'g' if l<220 else 'w'
# lijfkleuren als index in het Gemini-palet van het personage; hoofdrijen: doelrij -> bronrij
C={'witzwart':dict(lijf=dict(z=2,d=5,w=1,g=3),rij={y:y for y in range(11,22)},zijkop=True,
     basis=[(13,3,'7'),(14,4,'77'),(14,6,'4444'),(15,6,'77')], voor=[(17,5,'5'),(18,5,'5'),(16,10,'5'),(17,10,'5'),(18,7,'56'),(19,6,'2562'),(20,6,'2562'),(21,7,'22')],
     opzij=[(16,5,'5'),(17,5,'5'),(18,1,'2556'),(19,0,'5562'),(20,0,'22'),(15,5,'3'),(18,5,'3')]),
   'blauwroze':dict(lijf=dict(z=3,d=4,w=1,g=2),rij={y:y for y in range(11,22)},zijkop=False,basis=[(21,2,'...'),(21,11,'...'),(19,12,'3')],
     voor=[(17,5,'5'),(18,5,'5'),(16,10,'5'),(17,10,'5'),(18,7,'45'),(19,7,'45'),(20,7,'45'),(21,7,'45'),(22,7,'55')],
     opzij=[(16,5,'5'),(17,5,'5'),(17,2,'44'),(18,0,'4445'),(19,0,'453')]),
   'roodgeel':dict(lijf=dict(z=2,d=5,w=1,g=4),rij=dict(zip(range(10,22),(5,6,8,9,11,11,12,12,12,12,18,19))),zijkop=False,basis=[],
     voor=[(15,5,'B'),(16,5,'B'),(16,10,'B'),(17,10,'B'),(17,7,'53'),(18,7,'53'),(19,7,'53'),(20,7,'33')],
     opzij=[(16,5,'B'),(17,5,'B'),(17,1,'355'),(18,0,'553'),(19,0,'33')])}
def zet(o,L):
    for y,x,s in L:
        for i,c in enumerate(s): o[y,x+i]=0 if c=='.' else int(c,16)
for n,c in C.items():
    g,P,_=lees(D+f'ow/gemini_{n}_r1.png'); L=c['lijf']
    def kop(v):
        o=np.zeros((32,16),int)
        for y,b in c['rij'].items(): o[y]=g[b,v*16:v*16+16]
        return o
    achter=kop(1); achter[:,14:]=0; zet(achter,c['basis']); voor=achter.copy(); zet(voor,c['voor'])
    opzij=kop(2) if c['zijkop'] else achter.copy()
    if c['zijkop']: opzij[17:21,0:3]=0
    zet(opzij,c['opzij']); K=[voor,achter,opzij]
    u=np.zeros((32,144),int)
    for f in range(9):
        v=f if f<3 else (f-3)//2; dy=0 if f<3 else 1; b=B[:,f*16:f*16+16]; o=np.zeros((32,16),int)
        for y in range(22+dy,32):
            for x in range(16):
                if b[y,x]: o[y,x]=L[soort(b[y,x])]
                if n=='witzwart' and y==27+dy and b[y,x] and soort(b[y,x])=='d': o[y,x]=1   # zwarte broek, zoals het model
        if v<2:
            o[21+dy,2:14]=[L['z'],L['d'],L['z']]+[L['z']]*6+[L['z'],L['d'],L['z']]; o[22+dy,6:10]=L['z']
        else: o[22+dy,4:12]=[L['z']]+[L['d']]*6+[L['z']]; o[21+dy,5:11]=L['z']
        h=np.roll(K[v],dy,0); u[:,f*16:f*16+16]=np.where(h>0,h,o)
    ix=sorted(set(u.flatten())-{0}); assert len(ix)<=15,len(ix)
    m={0:0,**{q:i+1 for i,q in enumerate(ix)}}; U=np.vectorize(m.get)(u).astype('uint8')
    pal=[152,208,160]+[min(248,round(int(w)/8)*8) for q in ix for w in P[q]]
    i=Image.fromarray(U,'P'); i.putpalette((pal+[0]*768)[:768]); i.save(D+f'af/{n}_overworld.png',transparency=0)
    y=np.where(U[:,:16].any(1))[0]; print(n,'hoog',y.max()-y.min()+1,'kleuren',len(ix))
