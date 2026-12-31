"""Schuift de beelden van een overworld een paar pixels omlaag zodat de voeten midden in de schaduw staan (Jordi, 31 dec: "ja prima"); tekent niets opnieuw.
python3 docs/concept/sprites/extra_sprites/lager.py <soort>:<pixels> ...   (eenmalig draaien; meet eerst de lege rijen onder de sprite: 1 bij 64x64, 2 bij 32x32)"""
import sys,numpy as np
from PIL import Image
for q in sys.argv[1:]:
    s,n=q.split(':'); n=int(n); p=f'graphics/pokemon/{s}/overworld.png'; im=Image.open(p); a=np.array(im); assert im.mode=='P' and not a[-n:].any(),(s,'geen ruimte')
    b=np.zeros_like(a); b[n:]=a[:-n]; assert sorted(a[a>0])==sorted(b[b>0]); u=Image.fromarray(b,'P'); u.putpalette(im.getpalette()); u.save(p,bits=4); print(s,'lege rijen onder:',a.shape[0]-1-np.where(b.any(1))[0].max())
