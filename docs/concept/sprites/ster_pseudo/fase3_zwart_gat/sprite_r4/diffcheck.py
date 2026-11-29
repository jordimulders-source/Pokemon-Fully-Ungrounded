# Bewijs: r4a/r4b wijken alleen af van r3 binnen de bolbinnenkant (zelfde zonedefinitie als open.py: y31-44, x19-39, r3-pixel
# zwart/oranje/blauw-wit en niet grenzend aan transparant, lijf, nek, dijen of scherven). Buiten: pixeldiff 0.
import numpy as np; from PIL import Image; from scipy import ndimage
r3=np.array(Image.open('../sprite_r3/sprite_r3.png'))
def inzone(y,x):
    if not(31<=y<=44 and 19<=x<=39): return False
    if r3[y,x] not in (1,6,7,8,10,11,12): return False
    return all(r3[y+dy,x+dx] not in (0,2,3,4,5) for dy in (-1,0,1) for dx in (-1,0,1))
NAAM={1:'zwart',6:'oranje d',7:'oranje',8:'oranje l',10:'bw d',11:'bw',12:'bw l'}
for f in ('sprite_r4a.png','sprite_r4b.png'):
    s=np.array(Image.open(f)); d=[tuple(map(int,p)) for p in np.argwhere(s!=r3)]
    binnen=[p for p in d if inzone(*p)]; buiten=[p for p in d if not inzone(*p)]
    print(f,'gewijzigd',len(d),'| binnen de bolbinnenkant',len(binnen),'| BUITEN',len(buiten),buiten)
    soort={}
    for p in binnen:
        k='%s -> %s'%(NAAM[int(r3[p])],NAAM[int(s[p])]); soort.setdefault(k,[]).append(p)
    for k,v in sorted(soort.items()): print('   %-22s %2d %s'%(k,len(v),v))
    w=np.isin(s,[10,11,12]); w[:28]=0; w[46:]=0; w[:,45:]=0
    print('   spiraal: stukken blauw-wit',ndimage.label(w,structure=np.ones((3,3)))[1],'| losse stukken sprite',ndimage.label(s>0,structure=np.ones((3,3)))[1],
          '(r3',ndimage.label(r3>0,structure=np.ones((3,3)))[1],') | silhouet gelijk',bool(((s>0)==(r3>0)).all()),'| kleuren',len(set(s.ravel())-{0}),'+ transparant')
