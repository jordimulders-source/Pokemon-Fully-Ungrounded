# Bewijs: r3 wijkt alleen binnen de lijfzone af van r2 (buiten: pixeldiff 0), met telling per deelzone.
import numpy as np; from PIL import Image; from scipy import ndimage
r2=np.array(Image.open('../sprite_r2/sprite_r2.png')); r3=np.array(Image.open('sprite_r3.png'))
st=np.load('../sprite_r1/kaal_00_stuk.npy')
def zone(y,x):
    if 22<=y<=30 and 24<=x<=30: return 'nek'
    if 29<=y<=30 and 18<=x<=30: return 'bol (bovenrand)'
    if 31<=y<=54 and 18<=x<=41:
        if y>=44 and x>=33 or y>=48: return 'dijen + oranje tussen de dijen'
        return 'bol: spiraal, oranje, rand'
    return None
d=np.argwhere(r2!=r3); tel={}; buiten=[]
for y,x in d:
    z=zone(y,x)
    if z: tel[z]=tel.get(z,0)+1
    else: buiten.append((int(y),int(x)))
print('gewijzigd',len(d)); [print(' ',k,v) for k,v in tel.items()]
print('buiten de zone:',len(buiten),buiten)
print('scherven-pixels gewijzigd:',int(((r2!=r3)&(st!=0)&(st!=6)).sum()))
print('losse stukken r3:',ndimage.label(r3>0,structure=np.ones((3,3)))[1],'(r2:',ndimage.label(r2>0,structure=np.ones((3,3)))[1],')')
print('kleuren',len(set(r3.ravel())-{0}),'+ transparant')
