# Stap 4: zwart uit het model -> buitenlijn/binnenlijn, en toon per pixel uit de gemeten modelhelderheid (geen handschaduw).
#  - Z-pixels (modelomlijning) op de rand van het silhouet: krijgen hun beste niet-Z-groep; de buitenlijn komt in afwerk.py
#    opnieuw, overal 1 px. Z-pixels binnenin: binnenlijn (vorm over vorm: kop/vleugel, vleugel/bol, poot/bol, staart/bol) als
#    ze op een kam van de zwartfractie liggen, anders beste niet-Z-groep.
#  - Binnenpixels met zwartfractie >= ZK die op een kam liggen (zwart is hoger dan aan beide kanten in een richting) worden
#    ook binnenlijn: de dunne modellijnen (±0,5 spritepx) halen anders nooit de meerderheid.
#  - Toon: gemiddelde modelhelderheid van de groep in de cel -> tint (grenzen GRENS).
# Uit: kleur.npy (64x64 indexen), lijn.npy (binnenlijnmasker), kleur.png
import numpy as np; from PIL import Image
import sys; T=sys.argv[1] if len(sys.argv)>1 else '0_0_6_punt'
grp=np.load('kaal_%s_grp.npy'%T).copy(); F=np.load('frac.npy'); GL=np.load('glum.npy')
W_={'P':1.0,'R':1.4,'O':1.8,'Y':1.8}; I={'Z':0,'P':1,'R':2,'O':3,'Y':4}
from palet import PAL, GRENS, toon, zet_palet
ZK=0.22
fig=grp!='.'; H,W=grp.shape
def rand(y,x): return any(not(0<=y+dy<H and 0<=x+dx<W) or not fig[y+dy,x+dx] for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)))
def beste(y,x):
    b=max('PROY',key=lambda k:F[I[k],y,x]*W_[k])
    if F[I[b],y,x]>=0.15: return b
    # cel is bijna alleen zwarte lijn + achtergrond (anti-aliasvlekje telt niet): meest voorkomende groep van de buren
    nb=[grp[y+dy,x+dx] for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and grp[y+dy,x+dx] in 'PROY']
    return max(set(nb),key=nb.count) if nb else b
z=F[0]
def kam(y,x):
    for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
        a,b=z[y-dy,x-dx],z[y+dy,x+dx]
        if z[y,x]>=a and z[y,x]>=b and z[y,x]-min(a,b)>=0.08: return True
    return False
lijn=np.zeros((H,W),bool)
for y,x in zip(*np.where(fig)):
    if rand(y,x):
        if grp[y,x]=='Z': grp[y,x]=beste(y,x)
        continue
    if (grp[y,x]=='Z' or z[y,x]>=ZK) and kam(y,x): lijn[y,x]=True
    if grp[y,x]=='Z': grp[y,x]=beste(y,x)
out=np.zeros((H,W),int)
for y,x in zip(*np.where(fig)):
    g=grp[y,x]; l=GL[I[g],y,x]
    if l==0: l=np.load('kaal_%s_lum.npy'%T)[y,x]
    out[y,x]=toon(g,l)
# (binnenlijnen komen uit binnenlijn.py, langs de delen)
np.save('kleur.npy',out); np.save('lijn.npy',lijn); np.save('grp1.npy',grp)
im=Image.fromarray(out.astype('uint8'),'P'); zet_palet(im); im.save('kleur.png',transparency=0)
print('binnenlijn',lijn.sum(),'kleuren',sorted(set(out[fig])))
