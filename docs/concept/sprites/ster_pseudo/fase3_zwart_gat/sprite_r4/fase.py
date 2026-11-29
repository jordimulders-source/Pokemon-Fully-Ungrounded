# Meet de bolbinnenkant opnieuw uit het model met een kleiner meetvenster en een verschuifbare fase (sub-pixel),
# zodat smalle zwarte openingen tussen de armen (1-2 natieve px) niet wegvallen. Geen tekenen: groep per pixel = meting.
import numpy as np, resample as RS
G=RS.G; N=RS.N; LUM=RS.LUM
def venster(y,x,dy=0.0,dx=0.0,k=1.0):
    """aandeel per groep in een venster van k * (2,40 x 2,48) natieve px rond het (verschoven) pixelmidden"""
    cy=np.polyval(RS.CY,y+0.5+dy)-1; cx=np.polyval(RS.CX,x+0.5+dx)-1
    hy=k*RS.CY[0]/2; hx=k*RS.CX[0]/2
    y0,y1=cy-hy+0.5,cy+hy+0.5; x0,x1=cx-hx+0.5,cx+hx+0.5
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
