# hulpje: npy-indexen -> geindexeerde png met het palet van kleur.py
import numpy as np, sys; from PIL import Image
pal=Image.open('kleur_00.png').getpalette(); a=np.load(sys.argv[1])
im=Image.fromarray(a.astype('uint8'),'P'); im.putpalette(pal); im.save(sys.argv[2],transparency=0)
