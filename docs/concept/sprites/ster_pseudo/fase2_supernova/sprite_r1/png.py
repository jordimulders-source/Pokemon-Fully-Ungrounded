# hulpje: npy-indexen -> geindexeerde png met het palet van kleur.py. Gebruik: python3 png.py in.npy uit.png
import numpy as np, sys; from PIL import Image
from palet import zet_palet
a=np.load(sys.argv[1])
im=Image.fromarray(a.astype('uint8'),'P'); zet_palet(im); im.save(sys.argv[2],transparency=0)
