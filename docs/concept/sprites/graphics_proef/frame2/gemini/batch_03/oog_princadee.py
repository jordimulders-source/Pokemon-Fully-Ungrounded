# Princadee: het oog uit frame 1 terugzetten in frame 2 (kop staat in frame 2 1 rij lager). Jordi: "Princadee heeft een ander oog"
import sys, numpy as np
from PIL import Image
sys.path.insert(0, '../..'); from f2lib import render_gif
im = Image.open('princadee_anim_front.png'); a = np.array(im); pal = im.getpalette()
f1, f2 = a[:64], a[64:].copy()
f2[18:23, 28:35] = f1[17:22, 28:35]
o = Image.fromarray(np.vstack([f1, f2]), 'P'); o.putpalette(pal); o.save('princadee_anim_front.png', transparency=0)
render_gif(f1, f2, pal, 'ANIM_V_SLIDE', 'princadee_anim.gif')
for y in range(14, 25): print(y, ''.join('%x' % v if v else '.' for v in f2[y, 24:42]))
# Jordi: "kan je de onderkant van de kuif ook fixen?" / "Dus boven het oog dat stuk": rijen boven het oog ook uit frame 1 (1 rij lager)
f2[14:18, 30:38] = f1[13:17, 30:38]
o = Image.fromarray(np.vstack([f1, f2]), 'P'); o.putpalette(pal); o.save('princadee_anim_front.png', transparency=0)
render_gif(f1, f2, pal, 'ANIM_V_SLIDE', 'princadee_anim.gif')
