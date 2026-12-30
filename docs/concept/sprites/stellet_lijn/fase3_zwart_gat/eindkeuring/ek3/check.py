# bewijs: wat is er anders dan ek2b, per zone; bevroren delen gelijk
import json,numpy as np; from PIL import Image; from scipy import ndimage
e2=np.array(Image.open('../ek2b.png')); im=Image.open('ek3.png'); a=np.array(im)
lab,n=ndimage.label(e2>0,structure=np.ones((3,3))); BODY=lab[40,30]
ZONE=np.load('zone.npy'); SH=np.load('scherf_lab.npy')
oud_scherf=(lab>0)&(lab!=BODY); nieuw_scherf=SH>0
SZ=oud_scherf|nieuw_scherf
d=a!=e2
OOG=[(22,19),(23,18),(23,19),(24,17),(24,18),(24,19)]
OR=[6,7,8,9]; SP=[11,12]
r=dict(
 totaal_anders=int(d.sum()),
 kopzone_anders=int((d&ZONE).sum()), kop_alpha_erbij=int(((e2==0)&(a>0)&ZONE).sum()), kop_alpha_weg=int(((e2>0)&(a==0)&ZONE).sum()),
 scherven_anders=int((d&SZ&~ZONE).sum()), scherven_px_ek2b=int(oud_scherf.sum()), scherven_px_ek3=int(nieuw_scherf.sum()),
 elders_anders=int((d&~ZONE&~SZ).sum()),
 ogen_gelijk=all(a[p]==e2[p] for p in OOG),
 oranje_gelijk=bool((np.isin(a,OR)==np.isin(e2,OR)).all() and (a[np.isin(e2,OR)]==e2[np.isin(e2,OR)]).all()),
 spiraal_kern_gelijk=bool((np.isin(a,SP)==np.isin(e2,SP)).all() and (a[np.isin(e2,SP)]==e2[np.isin(e2,SP)]).all()),
 bol_gelijk=bool(((a==e2)|SZ)[31:48,19:40].all()),
 stukken=int(ndimage.label(a>0,structure=np.ones((3,3)))[1]),
 kleuren=sorted(set(a[a>0].tolist())), palet_gelijk=im.getpalette()[:48]==Image.open('../ek2b.png').getpalette()[:48])
for i in sorted(set(SH[SH>0].tolist())): r['scherf_%d'%i]='%d px (ek2b %d)'%((SH==i).sum(),(lab==i).sum())
json.dump(r,open('check.json','w'),indent=1,default=str); print(json.dumps(r,indent=1,default=str))
