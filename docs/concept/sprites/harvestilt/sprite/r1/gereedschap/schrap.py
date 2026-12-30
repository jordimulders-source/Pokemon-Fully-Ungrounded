# NIET GEBRUIKT in r1 (eerste poging: gewone kolomschrapping maakte de poten 1 px dun); vervangen door smal.py.
# Stap 3: van de 2x-reductie (94x74) naar <=64 door rijen en kolommen te SCHRAPPEN (Gengas/Hanan Pacha-methode, niets
# middelen). Per as worden de rijen/kolommen gekozen die het meest op hun buur lijken; geschrapte lijnen liggen minstens
# GAP uit elkaar zodat het schrappen gelijk over de figuur verdeeld is. Beschermd (nooit geschrapt): gezicht = ogen +
# kaaklijn/glimlach, 2x-arraykolommen KX en rijen KY. Uiteinden van de figuur nooit.
# Uit: kaal_lab.npy (64x64 labels, -1 leeg), kaal.png, kaal_8x.png, schrap.txt
import numpy as np, sys
o=np.load('red2_11.npy'); PAL=np.load('natief_pal.npy')
ys,xs=np.where(o>=0); y0,x0=ys.min(),xs.min(); o=o[y0:ys.max()+1,x0:xs.max()+1]; H,W=o.shape
KX=set(range(31-x0,51-x0)); KY=set(range(18-y0,31-y0))
rgb=np.where(o[...,None]>=0,PAL[np.maximum(o,0)],400).astype(float)
def kies(A,n,verboden,gap):
    # kosten = verschil met de buur; voorkeur voor gelijkmatige spreiding: kies greedy met minimale afstand gap
    cost=np.array([np.abs(A[i]-A[i+1]).sum() for i in range(len(A)-1)])
    for g in range(gap,0,-1):
        gek=[]
        for i in np.argsort(cost,kind='stable'):
            if i in verboden or i+1 in verboden or i<2 or i>len(A)-4: continue
            if all(abs(i-j)>=g for j in gek): gek.append(int(i))
            if len(gek)==n: return sorted(gek)
    raise SystemExit('te weinig')
TW,TH=int(sys.argv[1]),int(sys.argv[2])
cols=kies(rgb.transpose(1,0,2),W-TW,KX,3) if W>TW else []
rows=kies(rgb,H-TH,KY,4) if H>TH else []
b=np.delete(np.delete(o,rows,0),cols,1)
out=np.full((64,64),-1); h,w=b.shape; xo=(64-w)//2; out[64-h:,xo:xo+w]=b
np.save('kaal_lab.npy',out)
open('schrap.txt','w').write('figuur %dx%d -> %dx%d\ngeschrapte rijen (figuurcoord.) %s\ngeschrapte kolommen %s\nbeschermd rijen %s kolommen %s\n'%(W,H,w,h,rows,cols,sorted(KY),sorted(KX)))
print(open('schrap.txt').read())
from PIL import Image
img=np.full((64,64,3),255,'uint8'); img[out>=0]=PAL[out[out>=0]]
Image.fromarray(img).save('kaal.png'); Image.fromarray(img).resize((512,512),Image.NEAREST).save('kaal_8x.png')
