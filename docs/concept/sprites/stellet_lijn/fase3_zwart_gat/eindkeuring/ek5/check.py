import numpy as np, json; from PIL import Image
e=np.array(Image.open('../ek4/ek4_dij.png')); n=np.array(Image.open('ek5.png'))
Z=np.load('Z.npy'); Z[49:55,31:34]=False
d=e!=n
r={'pixels_anders':int(d.sum()),'buiten_zone_anders':int((d&~Z).sum()),
   'alpha_erbij':int(((n>0)&(e==0)).sum()),'alpha_weg':int(((e>0)&(n==0)).sum()),
   'oranje_anders':int((np.isin(e,[6,7,8,9])!=np.isin(n,[6,7,8,9])).sum()+((np.isin(e,[6,7,8,9]))&(e!=n)).sum()),
   'spies_spiraal_anders':int(((np.isin(e,[10,11,12]))&(e!=n)).sum()+((np.isin(n,[10,11,12]))&(e!=n)).sum()),
   'zone_rijen':[int(np.argwhere(d)[:,0].min()),int(np.argwhere(d)[:,0].max())],'zone_x':[int(np.argwhere(d)[:,1].min()),int(np.argwhere(d)[:,1].max())],
   'palet_gelijk':Image.open('ek5.png').getpalette()[:48]==Image.open('../ek4/ek4_dij.png').getpalette()[:48]}
from scipy import ndimage
r['stukken']=int(ndimage.label(n>0,np.ones((3,3)))[1])
# per deel
for nm,(y0,y1,x0,x1) in {'voorpoot':(49,64,18,34),'achterdij_scheen_voet':(45,64,35,46),'staart':(45,64,46,58)}.items():
    r[nm]=int(d[y0:y1,x0:x1].sum())
json.dump(r,open('check.json','w'),indent=1); print(r)
