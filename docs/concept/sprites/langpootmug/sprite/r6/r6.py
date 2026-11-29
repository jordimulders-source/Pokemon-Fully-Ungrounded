# r6: eindversie + poten van r3 (pixels 1-op-1). Pootzone: x>=18, y>=34 en x<18, y>=36.
# In de pootzone: r3-pixel, behalve waar de eindversie achterlijf heeft (H-tinten 6-9, of zwart/B3 van de
# achterlijfonderrand, lijst ONDERRAND) of r3 zelf achterlijf had (H-tinten): dan de eindversie.
import numpy as np; from PIL import Image
E=np.array(Image.open('../eindkeuring/langpootmug.png')); R=np.array(Image.open('../r3/langpootmug.png'))
H={6,7,8,9}
Z=np.zeros((64,64),bool); Z[34:,18:]=True; Z[36:,:18]=True
A=E.copy()
for y,x in zip(*np.where(Z)):
    if E[y,x] in H or R[y,x] in H: continue
    A[y,x]=R[y,x]
np.save('stap.npy',A)
if __name__=='__main__':
    f=lambda v:'.' if v==0 else '%x'%v
    print('   '+''.join(str(x%10) for x in range(4,56)))
    for y in range(28,56): print('%2d '%y+''.join(f(v) for v in A[y,4:56]))
