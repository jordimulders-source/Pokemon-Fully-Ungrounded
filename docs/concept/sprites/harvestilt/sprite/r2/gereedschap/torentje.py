# Stap 1b (Jordi: "bouw er maar een sprite van, op dat witte dingetje na"): het witte torentje met de drie stipjes weg,
# als bewerking op het NATIEVE raster vóór de reductie. Werkwijze:
#  1. torentjecellen = niet-rode labels in het vak y 22..33, x 86..113 (het torentje; het lijf eronder is rood);
#  2. de bovencontour van het rode lijf wordt gemeten op de rugboog links en rechts van het torentje
#     (bovenste rode cel per kolom, kolommen 72..86 en 113..128) en er wordt een parabool door gelegd (kleinste kwadraten);
#  3. in de torentjekolommen: boven de parabool achtergrond; daaronder rood, met in elke kolom dezelfde opbouw als de rand
#     ernaast (bovenste cel = randlabel van de buurkolommen, daaronder het vlaklabel dat in die kolom onder het torentje staat).
# Niets verzonnen buiten deze afleiding. Uit: natief2.npy, natief2_5x.png, torentje.txt (parabool + gewijzigde cellen).
import numpy as np; from PIL import Image
N=np.load('natief.npy'); P=np.load('natief_pal.npy'); O=N.copy()
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from groepen import groepen
GRP=groepen(P); ROOD={k for k,g in GRP.items() if g=='R'}
RAND=min(ROOD,key=lambda k:abs(P[k]-[170,39,40]).sum()); NARAND=min(ROOD,key=lambda k:abs(P[k]-[192,33,37]).sum())
def top(x):
    ys=[y for y in range(15,60) if N[y,x]>=0 and N[y,x] in ROOD]; return ys[0] if ys else None
ptsx,ptsy=[],[]
for x in list(range(74,87))+list(range(113,127)):
    t=top(x)
    # alleen kolommen waar de bovenste lijfcel de buitenrand is (achtergrond erboven)
    if t is not None and N[t-1,x]<0: ptsx.append(x); ptsy.append(t)
a,b,c=np.polyfit(ptsx,ptsy,2)
log=['parabool y = %.5f x^2 + %.4f x + %.3f, punten %s'%(a,b,c,list(zip(ptsx,ptsy)))]
n=0
for x in range(86,114):
    yt=int(round(a*x*x+b*x+c))
    for y in range(18,40):
        v=N[y,x]
        tor = v>=0 and v not in ROOD and y<=33 and 86<=x<=113
        if y<yt:
            if O[y,x]>=0: O[y,x]=-1; n+=1
        elif tor or (O[y,x]<0 and y<=33):
            # randcel of vlakcel: neem het label van de eerste rode cel eronder in deze kolom
            yy=y
            while yy<45 and (N[yy,x]<0 or N[yy,x] not in ROOD): yy+=1
            onder=N[yy,x]
            O[y,x]=RAND if y==yt else (NARAND if y==yt+1 else onder); n+=1
log.append('gewijzigde natieve cellen: %d'%n)
open('torentje.txt','w').write('\n'.join(log)+'\n'); print('\n'.join(log))
np.save('natief2.npy',O)
img=np.full(O.shape+(3,),255,'uint8'); img[O>=0]=P[O[O>=0]]
Image.fromarray(img).resize((1000,1000),Image.NEAREST).save('natief2_5x.png')
Image.fromarray(img[10:70,50:150]).resize((800,480),Image.NEAREST).save('torentje_zoom.png')
