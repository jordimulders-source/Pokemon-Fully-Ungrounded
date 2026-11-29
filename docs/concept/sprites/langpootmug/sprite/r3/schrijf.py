# stap3.npy -> langpootmug.png (P, index 0 transparant) + normal.pal (JASC); controle silhouet en kleuren.
import numpy as np; from PIL import Image
from kleur import PAL
A=np.load('stap3.npy').astype('uint8')
im=Image.fromarray(A,'P'); im.putpalette(sum(PAL,())+(0,0,0)*(256-16)); im.save('langpootmug.png',transparency=0)
open('normal.pal','w').write('JASC-PAL\n0100\n16\n'+''.join('%d %d %d\n'%c for c in PAL))
R=np.array(Image.open('../r2/langpootmug.png')); B=np.array(Image.open('langpootmug.png'))
print('silhouet-diff (pixels waar leeg/gevuld verschilt):',int(((R>0)!=(B>0)).sum()),' figuur',int((B>0).sum()),' kleuren gebruikt',len(set(B.ravel())))
