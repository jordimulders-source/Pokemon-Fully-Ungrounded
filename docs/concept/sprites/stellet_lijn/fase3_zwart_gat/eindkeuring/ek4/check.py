from PIL import Image; import numpy as np, json
e3=np.array(Image.open('../ek3/ek3.png')); e4=np.array(Image.open('ek4.png')); d=np.array(Image.open('ek4_dij.png'))
P3=Image.open('../ek3/ek3.png').getpalette()
r={}
r['ek4_alpha_diff']=int(((e3>0)!=(e4>0)).sum())
r['ek4_pixels_anders']=int((e3!=e4).sum())
for idx,nm in [((7,8,6,9),'oranje'),((10,11,12),'spiraal_blauwwit')]:
    m=np.isin(e3,idx)|np.isin(e4,idx); r[nm+'_anders']=int((e3[m]!=e4[m]).sum())
r['palet_gelijk']=Image.open('ek4.png').getpalette()[:48]==P3[:48]
r['kleuren_ek4']=int(len(np.unique(e4[e4>0])))
r['dij_alpha_diff_vs_ek4']=int(((d>0)!=(e4>0)).sum())
r['dij_pixels_anders_vs_ek4']=int((d!=e4).sum())
ys,xs=np.nonzero(d!=e4); r['dij_zone']=[int(ys.min()),int(ys.max()),int(xs.min()),int(xs.max())]
from scipy import ndimage
r['stukken_ek3_ek4_dij']=[int(ndimage.label(x>0,np.ones((3,3)))[1]) for x in (e3,e4,d)]
json.dump(r,open('check.json','w'),indent=1); print(r)
