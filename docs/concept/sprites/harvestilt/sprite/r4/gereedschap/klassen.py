# Stap 2: per spritepixel de meest voorkomende modelklasse onder 8x8 subpunten (geen menging):
# R1-R4 rood (helderheid 120/100/72), C5-C7 crème (225/170), L lijn (lum<60 of donkerrood r<110), W wit (oog/glans),
# B bruin (iris), . achtergrond. Lijnen tellen alleen mee als ze >=40 % van de pixel zijn (anders verdwijnen ze in de
# reductie en worden ze in stap 3 als 1-px lijn op de modelplek teruggezet).
import numpy as np, sys, os
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB')).astype(int)
def klasse(c):
    r,g,b=c; lum=.299*r+.587*g+.114*b
    if min(c)>=240: return '.'
    if lum<60: return 'L'
    if r>1.6*g and r<110: return 'L'
    if r>1.6*g: return '1' if lum>=120 else '2' if lum>=100 else '3' if lum>=72 else '4'
    if lum>=225: return '5'
    if lum>=170: return '6'
    if lum>=115: return '7'
    return 'B'
def kaart(X,Y,n=8):
    t={}
    for j in range(n):
        for i in range(n):
            px,py=s2m(X-0.5+(i+.5)/n,Y-0.5+(j+.5)/n); k=klasse(A[int(py),int(px)]); t[k]=t.get(k,0)+1
    return t
if __name__=='__main__':
    K=np.full((64,64),'.',dtype='<U1')
    for Y in range(10,30):
        for X in range(14,50):
            t=kaart(X,Y)
            if t.get('L',0)>=0.4*64: K[Y,X]='L'; continue
            t.pop('L',None)
            K[Y,X]=max(t,key=t.get) if t else 'L'
    np.save(os.path.join(D,'klassen.npy'),K)
    for Y in range(10,30): print('%2d '%Y+''.join(K[Y,14:50]))
    print('   '+''.join(str(i%10) for i in range(14,50)))
