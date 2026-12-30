# Model uniform verkleind tot de spritebox (x10-53, y7-54), zoals de keurder van r3: per spritepixel dekking,
# gemiddelde kleur (alleen figuurpixels) en aandeel donkere lijnpixels (lum<70). Uit: m_cov, m_rgb, m_lum, m_dark (.npy).
import numpy as np; from PIL import Image
a=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float)
fg=np.abs(a-255).sum(2)>=30
ys,xs=np.where(fg); Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
print('bbox',Y0,Y1,X0,X1)
lum=a@[.299,.587,.114]
cov=np.zeros((64,64)); rgb=np.zeros((64,64,3)); ml=np.full((64,64),-1.0); dk=np.zeros((64,64))
sx=(X1-X0)/44; sy=(Y1-Y0)/48
for j in range(48):
  for i in range(44):
    y0,y1=int(Y0+j*sy),int(Y0+(j+1)*sy); x0,x1=int(X0+i*sx),int(X0+(i+1)*sx)
    f=fg[y0:y1,x0:x1]; cov[7+j,10+i]=f.mean()
    if f.any():
        rgb[7+j,10+i]=a[y0:y1,x0:x1][f].mean(0); l=lum[y0:y1,x0:x1][f]; ml[7+j,10+i]=l.mean(); dk[7+j,10+i]=(l<70).mean()*f.mean()
np.save('m_cov.npy',cov); np.save('m_rgb.npy',rgb); np.save('m_lum.npy',ml); np.save('m_dark.npy',dk)
print('   '+''.join(str(x%10) for x in range(8,56)))
for y in range(26,56): print('%2d '%y+''.join('.' if cov[y,x]<0.3 else ('#' if dk[y,x]>0.4 else str(min(9,int(ml[y,x]/26)))) for x in range(8,56)))
