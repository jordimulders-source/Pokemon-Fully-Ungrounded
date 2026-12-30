# Stap 5: palet per kleurgroep; de toon van elke pixel komt uit de gemeten modelhelderheid van zijn eigen blok (geen hand-schaduw).
# Uit: kleur_<T>.npy (64x64 indexen) en kleur_<T>.png. Gebruik: python3 kleur.py 01
import numpy as np, sys; from PIL import Image
T=sys.argv[1]; lab=np.load('kaal_%s_lab.npy'%T); grp=np.load('kaal_%s_grp.npy'%T); LUM=np.load('kaal_%s_lum.npy'%T)
PAL0=np.load('natief_pal.npy'); lum=PAL0@np.array([.299,.587,.114])
PAL=[(255,0,255),
     (10,10,18),                                            # 1 zwart: omlijning + zwarte bol/kern
     (30,36,58),(48,60,94),(76,96,140),(126,150,192),       # 2-5 blauwzwart lijf/scherven (donker -> licht)
     (112,48,24),(196,98,40),(240,146,70),(250,204,156),    # 6-9 oranje (donker -> licht/perzik)
     (88,120,156),(158,198,222),(226,246,250)]              # 10-12 blauw-wit (donker -> licht)
GRENS={"N":((35,2),(52,3),(95,4),(999,5)),'O':((70,6),(140,7),(195,8),(999,9)),'W':((150,10),(205,11),(999,12))}
out=np.zeros((64,64),int)
for y in range(64):
    for x in range(64):
        g=grp[y,x]; k=lab[y,x]
        if g=='.': continue
        if g=='Z': out[y,x]=1; continue
        if g=='A': out[y,x]=6; continue
        l=LUM[y,x]   # gemeten: gemiddelde modelhelderheid van de groep in het 2x2-blok
        for t,i in GRENS[g]:
            if l<t: out[y,x]=i; break
np.save('kleur_%s.npy'%T,out)
im=Image.fromarray(out.astype('uint8'),'P'); im.putpalette([v for c in PAL for v in c]+[0]*(768-3*len(PAL))); im.save('kleur_%s.png'%T,transparency=0)
print('kleuren',sorted(set(out.ravel())-{0}))
