# Bouwt beide varianten opnieuw (zelfde uitkomst):
#  r4a = r3 + openingen uit het model (open.py, radiaal profiel)
#  r4b = puntmeting k=0.4 (r4.py) + openingen (open.py) + armen weer verbonden met r3-pixels (verbind.py)
import subprocess, shutil, os
run=lambda *a: subprocess.run(['python3',*a],check=True)
run('open.py','sprite_r4a')
run('r4.py','0.4','0','0','_b0','0.85'); run('open.py','_b1','4','5','_b0.png'); run('verbind.py','_b1.png','sprite_r4b.png')
for f in ('_b0.png','_b1.png'): os.remove(f)
# Oranje in r4b terug naar r3: de puntmeting brak twee oranje strepen (1 extra los stukje) en het oranje was niet het probleem.
# r4b wijzigt dus alleen pixels waar r3 of de meting blauw-wit/zwart (spiraal of opening) heeft, nooit een r3-oranje pixel.
import numpy as np; from PIL import Image
r3=np.array(Image.open('../sprite_r3/sprite_r3.png')); im=Image.open('sprite_r4b.png'); b=np.array(im)
terug=np.isin(r3,[6,7,8])|np.isin(b,[6,7,8]); b[terug]=r3[terug]
out=Image.fromarray(b.astype('uint8'),'P'); out.putpalette(im.getpalette()[:48]); out.save('sprite_r4b.png',transparency=0)
print('r4b: oranje uit r3 teruggezet:',int((terug&(np.array(im)!=r3)).sum()),'px')
