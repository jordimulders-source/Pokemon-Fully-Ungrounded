# ek4 = eindkeuring DC op ek3 (vorm bevroren, alpha-diff 0): alleen tinten/belijning. ek4_dij = ek4 + ronde voorste dij (variant).
from PIL import Image; import numpy as np, json
src=Image.open('../ek3/ek3.png'); pal=src.getpalette(); a=np.array(src).copy()
WIJZ={  # (y,x): (oud, nieuw, zone, reden)
 (49,53):(4,3,'staart','licht op buitenrand -> outline highlight 3'),
 (49,54):(2,4,'staart','hooglicht 1 px naar binnen'),
 (50,52):(4,3,'staart','licht op buitenrand -> outline highlight 3'),
 (50,53):(2,4,'staart','hooglicht 1 px naar binnen'),
 (54,48):(1,2,'staart','dubbele zwarte hoek onderrand -> 1 px lijn'),
 (50,34):(3,2,'achterste dij','lichte strook naast oranje; model 26 (donker)'),
 (51,34):(3,2,'achterste dij','idem, model 24'),
 (52,34):(3,2,'achterste dij','idem, model 23'),
 (55,41):(1,2,'achterste dij','dubbele zwarte onderlijn -> 1 px (model 24)'),
 (55,42):(1,2,'achterste dij','idem (model 32)'),
 (58,45):(4,3,'achterste voet','te licht in de schaduw onderaan; model 45'),
 (59,46):(4,3,'achterste voet','idem; model 45'),
 (51,22):(4,3,'voorste dij','los lichtvlekje 1 px; model 57'),
 (24,22):(2,1,'kop (kaakplooi)','losse zwarte pixel (23,23) verbonden tot plooilijn; model min 0'),
 (41,20):(4,1,'bol-rand','los lichtvlekje 1 px in zwart; model 33'),
}
for (y,x),(o,n,z,r) in WIJZ.items():
    assert a[y,x]==o,(y,x,a[y,x],o); a[y,x]=n
def save(arr,naam):
    im=Image.fromarray(arr.astype(np.uint8),'P'); im.putpalette(pal); im.save(naam+'.png',transparency=0)
    im=Image.open(naam+'.png').convert('RGBA'); im.resize((512,512),Image.NEAREST).save(naam+'_8x.png')
save(a,'ek4')
d=a.copy()
DIJ={ (50,21):(0,2,'selout lichtkant (model 70 %)'), (50,22):(2,4,'nu binnen: hooglichtstreep model 109'),
      (55,23):(0,1,'onderrand bol (model 26 %)'),(55,24):(0,1,'idem'),(55,25):(0,1,'idem'),
      (54,23):(1,2,'nu binnen: vulling model 30'),(54,24):(1,2,'idem model 30'),(54,25):(1,2,'idem model 25')}
for (y,x),(o,n,r) in DIJ.items():
    assert d[y,x]==o,(y,x,d[y,x],o); d[y,x]=n
save(d,'ek4_dij')
json.dump({'ek4':{f'{k}':v for k,v in WIJZ.items()},'ek4_dij':{f'{k}':v for k,v in DIJ.items()}},open('wijzigingen.json','w'),indent=1)
