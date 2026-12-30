# r3 stap 1: in de lijfzone (bol, nek, dijen) de modelpixels opnieuw toewijzen op de doelmaat met een GELIJKMATIGE afbeelding
# (geen schraprooster, dus bogen blijven gebogen). Per spritepixel: het eigen modelvenster (2,40 x 2,48 natieve px, lineair
# gefit op de r1-keten zodat de zone aansluit op de rest), aandeel per kleurgroep met oppervlakteweging. Er wordt GEEN kleur
# gemengd: de groep wordt gekozen, de tint komt uit het palet via de gemeten helderheid van die groep.
import numpy as np, px
G=np.load('../sprite_r1/groep.npy'); N=np.load('../sprite_r1/natief_v.npy'); PAL=np.load('../sprite_r1/natief_pal.npy')
LUM=PAL@np.array([.299,.587,.114])
ys=[];yn=[];xs=[];xn=[]
for y in range(22,57):
    for x in range(17,43):
        b=px.blok(y,x)
        if b: ys.append(y);yn.append(b[0]+1);xs.append(x);xn.append(b[1]+1)
CY=np.polyfit(ys,yn,1); CX=np.polyfit(xs,xn,1)
def venster(y,x):
    """aandeel per groep + gem. helderheid per groep in het natieve venster van spritepixel (y,x) (pixelmidden)"""
    cy=np.polyval(CY,y+0.5)-1; cx=np.polyval(CX,x+0.5)-1   # -1: blok(y,x)+1 is het midden van het blok
    hy=CY[0]/2; hx=CX[0]/2
    y0,y1=cy-hy+0.5,cy+hy+0.5; x0,x1=cx-hx+0.5,cx+hx+0.5   # natieve pixel j beslaat [j,j+1)
    acc={}; lum={}
    for j in range(int(np.floor(y0)),int(np.ceil(y1))):
        wy=min(y1,j+1)-max(y0,j)
        if wy<=0: continue
        for i in range(int(np.floor(x0)),int(np.ceil(x1))):
            wx=min(x1,i+1)-max(x0,i)
            if wx<=0: continue
            g=G[j,i]; w=wy*wx; acc[g]=acc.get(g,0)+w
            if g!='.': lum[g]=lum.get(g,0)+w*LUM[N[j,i]]
    tot=sum(acc.values())
    return {g:(v/tot,(lum[g]/v if g in lum else 0)) for g,v in acc.items()}
