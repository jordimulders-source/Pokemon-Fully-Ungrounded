# r4-methode B ("openingen uit het model"): basis = r3 (venstermeting k=1, armbreedte uit het model). Daarna per spritepixel in de
# bolbinnenkant het RADIALE modelprofiel gemeten (lijn door het pixelmidden vanuit het midden van de kern, natieve cellen).
# Ligt het midden van een zwarte opening tussen twee blauw-witte armen (zwarte run <= MAXG cellen, met W aan beide kanten binnen
# REACH cellen) binnen deze pixel, dan wordt de pixel zwart: de opening die het model toont maar die bij 2,4 natieve px per
# spritepixel wegviel. Niets getekend; alleen pixels waar het model zwart toont worden zwart.
# Gebruik: python3 open.py uitnaam [MAXG] [REACH] [basis.png] [DEK]  (DEK>0: ook zwart als een opening van >= DEK natieve cellen het pixelmidden bedekt; basis standaard r3; zone en randen blijven die van r3)
import numpy as np, sys, resample as RS; from PIL import Image
OUT=sys.argv[1]; MAXG=float(sys.argv[2]) if len(sys.argv)>2 else 4; REACH=float(sys.argv[3]) if len(sys.argv)>3 else 5
r3=np.array(Image.open('../sprite_r3/sprite_r3.png')); BASIS=sys.argv[4] if len(sys.argv)>4 else '../sprite_r3/sprite_r3.png'; DEK=float(sys.argv[5]) if len(sys.argv)>5 else 0; s=np.array(Image.open(BASIS)); H,W=s.shape; G=RS.G
def inzone(y,x):
    if not(31<=y<=44 and 19<=x<=39): return False
    if r3[y,x] not in (1,6,7,8,10,11,12): return False
    return all(r3[y+dy,x+dx] not in (0,2,3,4,5) for dy in (-1,0,1) for dx in (-1,0,1))
ZONE=[(y,x) for y in range(H) for x in range(W) if inzone(y,x)]
# midden van de kern in natieve coordinaten: zwaartepunt van het zwarte gebied binnen de binnenste ring
CJ,CI=100.5,87.0
def nat(yc,xc): return np.polyval(RS.CY,yc)-1, np.polyval(RS.CX,xc)-1   # continue sprite -> natief (celmidden = geheel getal)
def sprite(j,i): return (j+1-RS.CY[1])/RS.CY[0], (i+1-RS.CX[1])/RS.CX[0]
def profiel(j0,i0,uj,ui,t0,t1,step=0.25):
    ts=np.arange(t0,t1+1e-9,step); return ts,[G[int(round(j0+uj*t)),int(round(i0+ui*t))] for t in ts]
zwart=[]
for (y,x) in ZONE:
    j,i=nat(y+0.5,x+0.5); dj,di=j-CJ,i-CI; r=np.hypot(dj,di)
    if r<1: continue
    uj,ui=dj/r,di/r
    ts,g=profiel(j,i,uj,ui,-REACH,REACH)
    w=np.array([c=='W' for c in g]); z=np.array([c in 'ZN' for c in g])
    # zwarte runs
    k=0; hit=False
    while k<len(g):
        if z[k]:
            e=k
            while e+1<len(g) and z[e+1]: e+=1
            if k>0 and e<len(g)-1 and w[k-1] and w[e+1]:
                L=(e-k+1)*0.25
                if L<=MAXG:
                    tc=(ts[k]+ts[e])/2             # midden van de opening (natieve eenheden langs de straal)
                    # valt dat midden binnen deze spritepixel? (pixel = +-0.5 spritepixel langs de straal)
                    sy,sx=sprite(j+uj*tc,i+ui*tc)
                    if int(np.floor(sy))==y and int(np.floor(sx))==x: hit=True
                    # variant: ook als de opening het pixelmidden zelf bedekt (|t|<=0.5*RW natieve eenheden van het midden)
                    if DEK and ts[k]<=0 and ts[e]>=0 and (e-k+1)*0.25>=DEK: hit=True
            k=e+1
        else: k+=1
    if hit and s[y,x]!=1: zwart.append((y,x)); s[y,x]=1
print('openingen zwart',len(zwart),zwart)
pal=Image.open('../sprite_r3/sprite_r3.png').getpalette()[:48]
im=Image.fromarray(s.astype('uint8'),'P'); im.putpalette(pal); im.save(OUT+'.png',transparency=0)
print(OUT,'gewijzigd t.o.v. r3',int((s!=r3).sum()))
for y in range(30,46): print('%2d '%y+''.join({0:'.',1:' ',2:'n',3:'n',4:'n',5:'n',6:'o',7:'o',8:'o',10:'W',11:'W',12:'W'}[int(s[y,x])] for x in range(18,41)))
