# Modelkaart per spritepixel met lokale verschuiving (dx,dy) zodat het model op de bevroren silhouetrand valt.
# Uit per cel: gem. helderheid, aandeel 'ader'-pixels (lum<118 en >50), aandeel zwart (<50).
import numpy as np; from PIL import Image
a=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float); lum=a@[.299,.587,.114]
fg=np.abs(a-255).sum(2)>=30; ys,xs=np.where(fg); Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
sx=(X1-X0)/44; sy=(Y1-Y0)/48
def kaart(dx=0.0,dy=0.0):
    M=np.full((64,64),-1.0); V=np.zeros((64,64)); Z=np.zeros((64,64)); C=np.zeros((64,64))
    for y in range(64):
        for x in range(64):
            x0=int(X0+(x-10-dx)*sx); x1=int(X0+(x+1-10-dx)*sx); y0=int(Y0+(y-7-dy)*sy); y1=int(Y0+(y+1-7-dy)*sy)
            if x0<0 or y0<0 or x1>a.shape[1] or y1>a.shape[0] or x1<=x0 or y1<=y0: continue
            f=fg[y0:y1,x0:x1]; C[y,x]=f.mean()
            if f.any():
                l=lum[y0:y1,x0:x1][f]; M[y,x]=l.mean(); V[y,x]=((l<118)&(l>=50)).mean(); Z[y,x]=(l<50).mean()
    return M,V,Z,C
if __name__=='__main__':
    S=np.array(Image.open('../r5/langpootmug.png'))>0; G=np.load('../r3/groepen.npy'); zone=(G=='V')
    best=[]
    for dx in np.arange(-1.5,1.6,0.25):
        for dy in np.arange(-1.5,1.6,0.25):
            M,V,Z,C=kaart(dx,dy); r=np.zeros((64,64),bool); r[5:31,25:56]=True
            iou=((C>=0.5)&S&r).sum()/(((C>=0.5)|S)&r).sum(); best.append((iou,dx,dy))
    best.sort(); print(best[-5:])
