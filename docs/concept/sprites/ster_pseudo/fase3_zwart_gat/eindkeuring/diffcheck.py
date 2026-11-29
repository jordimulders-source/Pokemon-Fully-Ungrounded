# Bewijs: alpha-diff buiten de kop = 0; telling per zone; stukken; kleuren; ogen ongewijzigd.
import numpy as np, json; from PIL import Image; from scipy import ndimage
r=np.array(Image.open('../sprite_r4/sprite_r4b.png')); e=np.array(Image.open('ek1.png'))
KOP=np.zeros((64,64),bool); KOP[16:29,11:29]=True     # kopzone (koepel, achterhoofd, snuit, kaak)
ad=(r>0)!=(e>0)
print('alpha-diff totaal', ad.sum(), '| in kopzone', (ad&KOP).sum(), '| buiten kop', (ad&~KOP).sum())
print('alpha alleen erbij (geen pixels weg):', ((r>0)&(e==0)).sum()==0)
for n,(a) in (('r4b',r),('ek1',e)):
    print(n,'stukken (8-buren):',ndimage.label(a>0,structure=np.ones((3,3)))[1],'| kleuren:',len(set(a[a>0].tolist())),'| figuurpixels',(a>0).sum())
OGEN=[(22,19),(23,18),(23,19),(24,17),(24,18),(24,19)]
print('ogen gelijk:', all(r[p]==e[p] for p in OGEN), [int(e[p]) for p in OGEN])
OR={6,7,8}; W={10,11,12}
print('oranje pixels gelijk (plek en tint):', np.array_equal(np.isin(r,list(OR)),np.isin(e,list(OR))) and (r[np.isin(r,list(OR))]==e[np.isin(r,list(OR))]).all())
print('spiraal/blauw-wit gelijk:', (np.isin(r,list(W))==np.isin(e,list(W))).all() and (r[np.isin(r,list(W))]==e[np.isin(r,list(W))]).all())
BOL=np.zeros((64,64),bool); BOL[31:48,19:40]=True
print('bol (y31-47,x19-39) pixels veranderd:', ((r!=e)&BOL).sum())
d=(r!=e); print('pixels veranderd totaal', d.sum())
log=json.load(open('ek1_log.json'))
for k,v in log.items(): print(' ',k,len(v))
