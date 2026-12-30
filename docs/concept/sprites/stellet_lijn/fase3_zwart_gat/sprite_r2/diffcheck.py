# Bewijs: r2 wijkt alleen binnen de genoemde zones af van r1 (buiten de zones pixeldiff 0).
import numpy as np; from PIL import Image
r1=np.array(Image.open('../sprite_r1/sprite_r1.png')); r2=np.array(Image.open('sprite_r2.png'))
Z={'1+2 bol (oranje/spiraal)':lambda y,x:29<=y<=46 and 17<=x<=41,
   '3 oranje onder bol':lambda y,x:44<=y<=52 and 22<=x<=38,
   '3 dij rechterrand':lambda y,x:44<=y<=47 and 38<=x<=41,
   '3 tenen':lambda y,x:(y,x) in ((60,47),(57,29),(58,31)),
   '4 kop':lambda y,x:16<=y<=28 and 11<=x<=27}
d=np.argwhere(r1!=r2); tel={k:0 for k in Z}; buiten=[]
for y,x in d:
    k=next((k for k,f in Z.items() if f(y,x)),None)
    if k: tel[k]+=1
    else: buiten.append((y,x))
print('gewijzigd totaal',len(d)); [print(' ',k,v) for k,v in tel.items()]
print('buiten de zones:',len(buiten),buiten)
print('kleuren r2:',len(set(r2.ravel())-{0}),'+ transparant; formaat',r2.shape)
