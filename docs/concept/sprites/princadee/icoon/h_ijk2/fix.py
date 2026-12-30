"""h_ijk2: drie gelogde pixelfixes op h_ijk/icon.png (frame 1), daarna frame 2 opnieuw per script-regel
(o_naar_icoon.py: bovenkant 1 px omlaag, onderste rij blijft). Coördinaten (x,y) in frame 1 (32x32).
python3 docs/concept/sprites/princadee/icoon/h_ijk2/fix.py   (vanuit de repo-root)"""
import numpy as np, os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); BRON=H+'/../h_ijk/icon.png'
im=Image.open(BRON); pal=im.getpalette(); a=np.array(im); f1=a[:32].copy()
FIX=[
 # 1. snavel: punt naar links-onder zoals de haaksnavel in h_r2b (punt op natief rij 20-21, x=0), wig zoals Pidgeotto
 (4,20,15,'snavel: punt (omlijning) 1 px voor de snavel, op de rij van de modelpunt'),
 (5,20,6, 'snavel: was omlijning, wordt snavelkleur 6 (model 133,105,86) zodat de wig 2 px diep is'),
 (6,19,2, 'snavel: was 6, lichte bovenkant 2 (model 174,167,168, licht linksboven)'),
 # 2. oog: rechts van de pupil de gele oogring van het model (natief x12-13, y17-18: 241,221,107 / 173,130,62)
 (11,18,9,'oog: grijs 14 -> gele oogring 9 uit het model, pupil (10,18) staat nu los tussen wit en geel'),
 # 3. voeten: twee tenen zoals de rechtervoet van het model (natief x19-25, y31-37) en de linkervoet (x8-12, y31-32)
 (15,26,6,'rechtervoet: aanzet tenen, kleur 6 (model 120,92,79)'),
 (13,27,15,'rechtervoet: omlijning voorteen'),
 (14,27,6,'rechtervoet: voorteen naar linksonder (model "bb/rb" op natief x20-21, y33-34)'),
 (16,28,2,'rechtervoet: klauw achterteen lichtgrijs 2 (model 174,167,168 op natief x23, y36)'),
 (15,29,0,'rechtervoet: tenen los: onder de voorteen leeg, achterteen met klauw eindigt op (16,29) (model: tenen eindigen op verschillende hoogte)'),
 (10,27,6,'linkervoet: teen kleur 6 (model "bb/db" op natief x9-11, y31-32)'),
 (11,27,15,'linkervoet: omlijning rechts van de teen'),
 (10,28,15,'linkervoet: punt van de teen'),
]
LOG=[]
for x,y,v,r in FIX: LOG.append(f'({x},{y}) {f1[y,x]:x} -> {v:x}: {r}'); f1[y,x]=v
import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'../../../icoon_pijplijn')); import frame2; f2=frame2.maak(f1)  # Tranquill-regel (Jordi 29 nov)
out=Image.fromarray(np.vstack([f1,f2]),'P'); out.putpalette(pal); out.save(H+'/icon.png',transparency=0)
fr=[Image.fromarray(f,'P') for f in (f1,f2)]
for f in fr: f.putpalette(pal)
fr[0].save(H+'/icon_anim.gif',save_all=True,append_images=[fr[1]],duration=400,loop=0,transparency=0,disposal=2)
open(H+'/pixelfixes.txt','w').write('\n'.join(LOG)+'\n'); print('\n'.join(LOG))
for r in f1[8:31]: print(''.join('.' if v==0 else '%x'%v for v in r))
