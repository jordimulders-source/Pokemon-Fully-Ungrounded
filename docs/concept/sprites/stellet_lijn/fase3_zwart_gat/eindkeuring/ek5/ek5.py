# ek5: poten + staart als vloeiende bogen naar de gladde modelomtrek (basis.py: C.npy/T.npy), rest van ek4_dij bevroren.
import numpy as np, json; from PIL import Image
src=Image.open('../ek4/ek4_dij.png'); pal=src.getpalette(); e=np.array(src)
C=np.load('C.npy'); T=np.load('T.npy'); Z=np.load('Z.npy')
Z[49:55,31:34]=False          # lijn langs de bevroren oranje streep blijft
# omtrek per rij (x0,x1), gekozen op de gladde modeldekking, stappen geleidelijk
SP={49:[(22,29),(35,42),(53,53)],50:[(22,28),(35,42),(51,54)],51:[(21,28),(35,44),(49,53)],52:[(21,28),(35,52)],
    53:[(22,30),(35,51)],54:[(23,30),(35,50)],55:[(24,25),(28,30),(37,49)],56:[(28,30),(40,47)],57:[(28,30),(43,45)],
    58:[(28,31),(43,46)],59:[(29,31),(43,46)],60:[(30,31),(44,47)],61:[(44,47)],62:[(44,45),(47,47)],
    45:[(35,40)],46:[(35,40)],47:[(35,41)],48:[(35,41)]}
N=np.zeros((64,64),bool)
for y,l in SP.items():
    for x0,x1 in l: N[y,x0:x1+1]=True
a=e.copy(); a[Z]=0; a[Z&N]=T[Z&N]
# tinten: was de pixel in ek4_dij al binnen (geen lucht als 4-buur), dan houdt hij zijn ek4-tint; nieuw/ex-rand = modeltint T
from scipy import ndimage
binnen_e=(e>0)&~ndimage.binary_dilation(e==0,[[0,1,0],[1,1,1],[0,1,0]])
houd=Z&N&binnen_e&(e!=1)
a[houd]=e[houd]
a[Z&N&(a==1)]=2            # zwart binnen komt alleen uit de lijnpas
# binnenlijn dij over staart: verlengt de schaduwrand van de dij en loopt door in de schenkelrand (stappen 2-2-2)
for p in [(52,43),(53,43),(54,44),(55,44),(56,45)]: a[p]=1
assert not (N&~Z&(e==0)).any(), np.argwhere(N&~Z&(e==0))
np.save('N.npy',N)
Image.fromarray(a.astype(np.uint8),'P').putpalette(pal)
im=Image.fromarray(a.astype(np.uint8),'P'); im.putpalette(pal); im.save('ek5_ruw.png',transparency=0)
print('    '+''.join(str(x%10) for x in range(16,60)))
for y in range(42,64):
    print('%2d  '%y+''.join(('.' if a[y,x]==0 else ('0123456789abc'[a[y,x]] if Z[y,x] else 'F')) for x in range(16,60)))
