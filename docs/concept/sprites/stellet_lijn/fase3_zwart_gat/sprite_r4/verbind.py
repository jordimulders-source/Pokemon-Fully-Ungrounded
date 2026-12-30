# Variant B afmaken: basis = puntmeting + openingen (t_j). Waar de puntmeting een arm in losse stukken brak, wordt per stap één
# pixel teruggezet die in r3 (venstermeting, armbreedte uit het model) blauw-wit was, géén opening is (open.py) en twee
# stukken arm verbindt. Zo blijft elke arm één doorlopende boog, met alleen tinten/pixels uit de r3-meting.
# Gebruik: python3 verbind.py basis.png uit.png
import numpy as np, sys; from PIL import Image; from scipy import ndimage
b=np.array(Image.open(sys.argv[1])); r3=np.array(Image.open('../sprite_r3/sprite_r3.png')); s=b.copy()
OPEN={(34,28),(34,29),(36,24),(41,25),(34,24),(38,32),(39,32),(40,32),(41,32)}   # openingen uit open.py (beide bases)
def stukken(a):
    w=np.isin(a,[10,11,12]); w[:28]=0; w[46:]=0; w[:,45:]=0
    return ndimage.label(w,structure=np.ones((3,3)))
gezet=[]
while True:
    lab,n=stukken(s)
    if n<=1: break
    best=None
    for y in range(28,46):
        for x in range(17,45):
            if (y,x) in OPEN or s[y,x] in (10,11,12) or r3[y,x] not in (10,11,12): continue
            buren={int(lab[y+dy,x+dx]) for dy in (-1,0,1) for dx in (-1,0,1)}-{0}
            if len(buren)>=2: best=(y,x); break
        if best: break
    if not best: break
    s[best]=r3[best]; gezet.append(best)
print('teruggezet uit r3:',gezet,'stukken nu',stukken(s)[1])
im=Image.open(sys.argv[1]); out=Image.fromarray(s.astype('uint8'),'P'); out.putpalette(im.getpalette()[:48]); out.save(sys.argv[2],transparency=0)
