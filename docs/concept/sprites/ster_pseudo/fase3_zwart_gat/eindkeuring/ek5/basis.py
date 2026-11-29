# ek5 stap A: modelomtrek (glad, sigma 3) + modeltint per spritepixel in de zone poten+staart.
# Fit 12.4 / ox 91 / oy 49 (poten); staart naar de bevroren spies toe getrokken: w=clip((x-43)/11,0,1), model = (y-0.5w, x+2.5w).
import numpy as np; from PIL import Image; from scipy import ndimage
M=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float)
L=M@[0.299,0.587,0.114]; fg=M.min(2)<200
oranje=fg&(M[...,0]>M[...,2]+40)&(L>60)
SM=ndimage.gaussian_filter(fg.astype(float),3.0)>0.5
S,OX,OY=12.4,91,49; DX,DY=2.5,-0.5
e=np.array(Image.open('../ek4/ek4_dij.png'))
def tone(m): return 1 if m<22 else 2 if m<47 else 3 if m<75 else 4 if m<120 else 5
# zone
Z=np.zeros((64,64),bool)
Z[49:64,18:34]=True; Z[45:64,35:58]=True; Z[45:49,50:58]=False
Z&=~np.isin(e,[6,7,8,9,10,11,12])
# spies + 1 px rand rond de spies bevroren
sp=np.isin(e,[10,11,12]); Z&=~ndimage.binary_dilation(sp,np.ones((3,3)))
def mp(y,x):
    w=np.clip((x-43)/11,0,1); return OY+(y+DY*w)*S, OX+(x+DX*w)*S
u=(np.arange(8)+.5)/8
C=np.zeros((64,64)); T=np.zeros((64,64),int); MIN=np.zeros((64,64))
for y in range(40,64):
    for x in range(16,60):
        ys=[];xs=[]
        for dy in u:
            for dx in u:
                my,mx=mp(y+dy,x+dx); ys.append(int(my)); xs.append(int(mx))
        ys=np.clip(ys,0,1023); xs=np.clip(xs,0,1023)
        C[y,x]=SM[ys,xs].mean()
        my0,mx0=mp(y,x); my1,mx1=mp(y+1,x+1)
        w=(slice(int(my0),int(my1)),slice(int(mx0),int(mx1)))
        f=fg[w]&~oranje[w]
        T[y,x]=tone(np.median(L[w][f])) if f.sum()>=6 else 2
        MIN[y,x]=L[w][f].min() if f.sum() else 255
np.save('C.npy',C); np.save('T.npy',T); np.save('Z.npy',Z)
if __name__=='__main__':
    print('    '+''.join(str(x%10) for x in range(16,60)))
    for y in range(42,64):
        r=''
        for x in range(16,60):
            if not Z[y,x]: r+= '·' if e[y,x]==0 else '0123456789ABC'[e[y,x]].lower() if e[y,x]>9 else '0123456789'[e[y,x]] if False else '='
            else: r+= str(T[y,x]) if C[y,x]>=.5 else ('-' if e[y,x] else ' ')
        print('%2d  '%y+r)
