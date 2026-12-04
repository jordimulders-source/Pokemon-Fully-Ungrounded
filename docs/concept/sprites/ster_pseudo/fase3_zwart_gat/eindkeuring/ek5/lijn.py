import numpy as np; from PIL import Image; from scipy import ndimage
im=Image.open('ek5_ruw.png'); pal=im.getpalette(); a=np.array(im)
Z=np.load('Z.npy'); Z[49:55,31:34]=False; N=np.load('N.npy')
al=(a>0).astype(float); g=ndimage.gaussian_filter(al,1.2)
gy,gx=np.gradient(g); ny,nx=-gy,-gx
def air(y,x): return y<0 or x<0 or y>63 or x>63 or a[y,x]==0
out=a.copy(); kant={}
for y,x in np.argwhere(Z&N):
    nb={'B':air(y-1,x),'O':air(y+1,x),'L':air(y,x-1),'R':air(y,x+1)}
    if not any(nb.values()): continue
    n=np.hypot(ny[y,x],nx[y,x])+1e-9; dy,dx=ny[y,x]/n,nx[y,x]/n
    if nb['O'] or nb['R'] or dy>0.35 or dx>0.5: out[y,x]=1; kant[(y,x)]='s'
    else:
        # binnenburen
        inn=[a[y+1,x] if not nb['O'] else 0, a[y,x+1] if not nb['R'] else 0]
        out[y,x]=3 if max(inn)>=4 else 2; kant[(y,x)]='l'
im2=Image.fromarray(out.astype(np.uint8),'P'); im2.putpalette(pal); im2.save('ek5_lijn.png',transparency=0)
print('    '+''.join(str(x%10) for x in range(16,60)))
for y in range(42,64):
    print('%2d  '%y+''.join(('.' if out[y,x]==0 else ('0123456789abc'[out[y,x]] if Z[y,x] else 'F')) for x in range(16,60)))
