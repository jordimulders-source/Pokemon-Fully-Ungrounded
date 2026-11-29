# kopdekking zonder zone-afkap: gladde modelomtrek (SIG) via de kopfit, k en subpixel als argument
import sys,numpy as np; from PIL import Image; from scipy import ndimage
k=float(sys.argv[1]); sdy=float(sys.argv[2]); sdx=float(sys.argv[3]); SIG=3
M=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float); fg=M.min(2)<225
L=0.299*M[...,0]+0.587*M[...,1]+0.114*M[...,2]; oranje=fg&(M[...,0]>M[...,2]+40)&(L>60)
fgs=ndimage.gaussian_filter(fg.astype(float),SIG)>0.5
s0,ox,oy=10.3,235,259
OOG=[(22,19),(23,18),(23,19),(24,17),(24,18),(24,19)]
ey,ex=np.mean([p[0] for p in OOG])+.5, np.mean([p[1] for p in OOG])+.5
mey,mex=oy+(ey-16)*s0, ox+(ex-10)*s0; s=s0/k; uu=(np.arange(8)+.5)/8
e=np.array(Image.open('../ek2b.png'))
print('    '+''.join(str(x%10) for x in range(6,34)))
for y in range(11,31):
    r=''
    for x in range(6,34):
        my=np.clip(np.round(mey+(y+uu[:,None]+sdy-ey)*s).astype(int),0,1023); mx=np.clip(np.round(mex+(x+uu[None,:]+sdx-ex)*s).astype(int),0,1023)
        c=fgs[my,mx].mean(); o=oranje[my,mx].mean()
        r+= ('o' if o>.4 else '#') if c>=.5 else ('+' if c>=.3 else '.')
    print('%2d  '%y+r+'   '+''.join('.' if v==0 else '%x'%v for v in e[y,6:34]))
