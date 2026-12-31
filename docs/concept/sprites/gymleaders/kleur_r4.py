"""Nieves r4 = vorm van r2 in de kleuren en belijning van r3 (Jordi, 30 dec). Joaninha r4 = model r3 met de hand gekoppelde kleuren en ogen/mond in Emerald-vorm. Uit de repo-root."""
import sys; sys.argv=['x','hiker']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image
G='docs/concept/sprites/gymleaders/'; H=lambda s:[int(s[i:i+2],16) for i in(0,2,4)]
def raster(p): o=z.raster(np.array(Image.open(G+p+'/gemini_front.jpg').convert('RGB')).astype(float),0,0,16,64,64); return o,z.figuur(o)
def gat(m,o,L):
    for x,y in L:
        st=[(y,x)]
        while st:
            y,x=st.pop()
            if m[y,x] and o[y,x].min()>235: m[y,x]=0; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
def koppel(o,m,K,N):
    k=np.array([H(a) for a in K],float); f=np.array([N.index(v)+1 for v in K.values()])[((o[:,:,None]-k)**2).sum(3).argmin(2)]; f[~m]=0; return f
def schrijf(f,N,PAL,p): z.bewaar(f,np.array([H(PAL[n]) for n in N]),G+p)
# ---- Nieves
PN=dict(wit='ffffff',ijs='dcf0fa',licht='bee6fa',blauw='8cb4dc',rand='6482b4',diep='46648c',rozeL='fae0f2',roze='f0c8e6',rozeD='d28cb4',zwart='14141e',huid='dc966e',huidM='b46e50',huidD='78463c',goud='eca848',rood='e6463c')
KN={'ffffff':'wit','fafafa':'wit','fff0fa':'wit','faf0fa':'rozeL','fafffa':'wit','dcf0fa':'ijs','d2f0fa':'ijs','bed2f0':'licht','b4d2f0':'licht','aadcfa':'licht','82aadc':'blauw','78aadc':'blauw','78b4d2':'rand','6eb4d2':'rand','8ca0c8':'rand','82a0c8':'rand','5a78aa':'diep','6478aa':'diep','5a78a0':'diep',
 'fadcf0':'rozeL','e6bedc':'roze','e6c8dc':'roze','f0c8dc':'roze','b496aa':'rozeD','b496a0':'rozeD','14141e':'zwart','000000':'zwart','dc8c64':'huid','d28c64':'huid','b46e50':'huidM','be6e50':'huidM','be7850':'huidM','825050':'huidD','8c5050':'huidD','dc9664':'huid','dca05a':'goud','dca050':'goud','f0c878':'goud','aa1e3c':'huidD','fa3232':'rood','d2d2d8':'ijs','787878':'rand'}
o,m=raster('nieves/r2'); gat(m,o,[(36,30)]); N=list(PN); f=koppel(o,m,KN,N)
i=lambda n:N.index(n)+1
# goud en huid lijken op elkaar: alleen in de sjerp is het goud
for y in range(64):
    for x in range(64):
        if f[y,x]==i('goud') and not(28<=y<=32 and 27<=x<=37): f[y,x]=i('huid')
for x in range(64):
    if f[32,x] in(i('goud'),i('huid')) and 28<=x<=36: f[32,x]=i('huidM')
# belijning van r3: schaduwkant (rechts en onder) van haar en rok zwart, zoals in r3
buiten=f==0; p=np.pad(buiten,1,constant_values=True); rechts=p[1:-1,2:]; onder=p[2:,1:-1]
lijn=np.isin(f,[i('rand'),i('diep'),i('rozeD')])
haar=np.zeros((64,64),bool); haar[:16,38:]=1; rok=np.zeros((64,64),bool); rok[33:57]=1
rok[33:44,46:]=0; rok[:,:20]=0
k=lijn&((haar&rechts)|(rok&((rechts&(np.arange(64)>=40))|onder))); k[:45,:40]&=haar[:45,:40]
f2=f.copy(); f2[k]=i('zwart'); schrijf(f,N,PN,'nieves/r4/front_kleur.png'); schrijf(f2,N,PN,'nieves/r4/front.png'); print('nieves zwart gemaakt',int(k.sum()),'kleuren',len(set(f2[f2>0])))
# ---- Joaninha
PJ=dict(zwart='141414',haarD='28140a',haarM='502814',huid='a05a3c',huidD='783c28',laars='8c5028',geel='fad21e',geelD='d29600',geelR='8c5a0a',groenL='8ce66e',groen='28aa28',groenM='1e5a1e',groenD='143214',wit='fafafa',rood='e63c3c')
KJ={'141414':'zwart','28140a':'haarD','1e140a':'haarD','321e14':'haarD','3c1e14':'haarM','502814':'haarM','461e14':'haarM','462814':'haarM','643214':'huidD','783c28':'huidD','8c3c32':'huidD','82500a':'geelR','a05a3c':'huid','a0643c':'huid','8c5028':'laars','6e3c14':'huidD','fad21e':'geel','ffdc1e':'geel','d29600':'geelD','c89600':'geelD','8c5a0a':'geelR','96640a':'geelR',
 '8ce66e':'groenL','b4f0a0':'groenL','28aa28':'groen','28be28':'groen','1e5a1e':'groenM','285a1e':'groenM','288228':'groenM','143c14':'groenD','142814':'groenD','144614':'groenM','fafafa':'wit','f0d2c8':'wit','f0e6f0':'wit','c8c8dc':'wit','aaa2a2':'wit','282832':'zwart','781e28':'huidD','903a36':'huidD','e63232':'rood','e07068':'rood'}
o,m=raster('joaninha/r3'); gat(m,o,[(46,46),(44,58)]); N=list(PJ); f=koppel(o,m,KJ,N); i=lambda n:N.index(n)+1
schrijf(f,N,PJ,'joaninha/r4/front_a.png')
def zet(f,R):
    g=f.copy()
    for y,x0,t in R:
        for d,c in enumerate(t.split()):
            if c!='.': g[y,x0+d]=i(dict(s='huid',d='huidD',h='haarM',k='zwart',w='wit',r='rood')[c])
    return g
# B: oogvorm van de Battle Girl: pupil 1x2 met wit ernaast, wenkbrauw los erboven, kleine open mond zonder tanden
B=[(17,22,'s d d s s s s d d s'),(18,22,'s s s s s s s s s s'),(19,22,'h w k s s s s k w s'),(20,22,'h w k s s s s k w s'),(21,22,'h s s s s s s s s s'),(22,22,'h s s s s s s s s s'),(23,22,'h s s h h h h s s s'),(24,23,'d s s r r h s d s'),(25,24,'h s s d d s s d')]
# C: ogen zoals het model (pupil 3 hoog, wit 2 hoog), brede lach met een rij tanden en rood eronder
C=[(17,22,'s d d s s s s d d s'),(18,22,'s s s s s s s s s s'),(19,22,'h w k s s s s k w s'),(20,22,'h w k s s s s k w s'),(21,22,'h s h s s s s h s s'),(22,22,'h s s s s s s s s s'),(23,22,'h s h w w w w h s s'),(24,23,'d s h r r h s d s'),(25,24,'h s s d d s s d')]
for n,R in(('b',B),('c',C)): schrijf(zet(f,R),N,PJ,f'joaninha/r4/front_{n}.png')
# ---- Amara: per cel de kleur die het grootste deel van de cel vult (niet de mediaan: die maakt modder van fijn detail); gezicht met de hand, r4
PA=dict(zwart='1c1c28',lijn='482424',goudL='fce484',goud='e4b43c',goudM='a87830',goudD='844824',rood='9c243c',roodD='6c1830',huid='c47854',huidD='9c543c',staal='3c4860',staalL='606c84',licht='f0f0f2',grijs='b0b2b8',bal='f03030')
KA={'242430':'zwart','182430':'zwart','30303c':'zwart','482424':'lijn','3c2424':'lijn','482418':'lijn','3c2419':'lijn','9c243c':'rood','9c2430':'rood','6c1830':'roodD','781830':'roodD','e4b43c':'goud','d89c30':'goud','fce484':'goudL','a87830':'goudM','c09030':'goudM','b47830':'goudM','cc9030':'goudM','9c6024':'goudD','845424':'goudD','784824':'goudD','906024':'goudD',
 'c47854':'huid','cc7854':'huid','b46c48':'huidD','9c543c':'huidD','844830':'goudD','6c3c30':'lijn','3c4860':'staal','3c4854':'staal','303048':'staal','546c84':'staalL','606c84':'staalL','54546c':'staalL','545460':'staalL','848490':'staalL','849090':'staalL','909cb4':'grijs','b4b4c0':'grijs','9c9ca8':'grijs','e4e4e4':'licht','fcfcfc':'licht','f03030':'bal'}
K2=np.array([H(a) for a in KA],float); N=list(PA); i=lambda n:N.index(n)+1; W2=np.array([i(v) for v in KA.values()])
a=np.array(Image.open(G+'amara/r3/gemini_front.jpg').convert('RGB')).astype(float); o,m=raster('amara/r3'); gat(m,o,[(45,23)])
def cel(y,x):
    c=a[y*16+2:y*16+14,x*16+2:x*16+14].reshape(-1,3); t=np.bincount(W2[((c[:,None]-K2)**2).sum(2).argmin(1)],minlength=16); return t.argmax()
f=np.array([[cel(y,x) if m[y,x] else 0 for x in range(64)] for y in range(64)]); schrijf(f,N,PA,'amara/r4/front_a.png')
C=dict(K='zwart',B='lijn',d='goudD',m='huidD',s='huid',S='staalL',M='grijs',L='licht')
GEZICHT={4:(30,'SSSSSS'),5:(28,'SMLLLMMMSS'),6:(27,'SLLMLLLLMSMS'),7:(26,'SMssssssSMMMS'),8:(26,'SMssmmmssSMMMS'),9:(26,'SsssssssSMMMS'.replace('ssS','ssmS',1)),10:(26,'SSSssSSSsmSMMS'),
 11:(26,'BBBsssBBsmSBMS'),12:(26,'BLKmssKLsmmsBS'),13:(26,'BssmssmssmmdBS'),14:(26,'BssdmssssmmmBS'),15:(27,'dssssdsmmBBMMS'),16:(27,'BsdddsssmBSSMS'),17:(28,'BsmssssBBSBBBS')}
g=f.copy()
for y,(x,t) in GEZICHT.items():
    for d,c in enumerate(t): g[y,x+d]=i(C[c])
schrijf(g,N,PA,'amara/r4/front_b.png'); print('amara gezicht',int((f!=g).sum()),'pixels met de hand')
# zonneschijf, borstplaat en vlecht: lijnen en schaduw uit het model, cel voor cel; c = b met zwarte lijn aan de schaduwkant van haar en vlecht
C.update(l='goudL',g='goud',o='goudM')
HARNAS={22:(26,'ogglggggg'),23:(25,'gggdoooogg.'),24:(25,'llgdddgglggd'),25:(24,'glldllgBggggo'),26:(24,'ggdllggoBgggod'[:14]),27:(24,'oodlggggBooood'),28:(25,'odggggoBoodd'),29:(25,'odBgggoBoodd'),30:(26,'ggBBBBooodd'),32:(26,'gglgoooodd'),33:(26,'gdldddddo'),
 30.5:(40,'MM'),31:(41,'M'),32.5:(41,'MM'),33.5:(42,'M'),34:(42,'MM'),35:(43,'M')}
for y,(x,t) in HARNAS.items():
    for d,c in enumerate(t):
        if c!='.' and g[int(y),x+d]: g[int(y),x+d]=i(C[c])
schrijf(g,N,PA,'amara/r4/front_b.png'); h=g.copy(); leeg=np.pad(g==0,1,constant_values=True)[1:-1,2:]
for y in range(4,42):
    for x in range(36,48):
        if g[y,x]==i('staalL') and leeg[y,x] and (y<18 or y>29): h[y,x]=i('zwart')
schrijf(h,N,PA,'amara/r4/front_c.png'); print('amara totaal met de hand',int((f!=g).sum()),'zwarte lijn',int((g!=h).sum()))
