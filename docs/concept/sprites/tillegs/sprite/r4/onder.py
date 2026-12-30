# r4 zone onder de kop: vorm en tinten uit het uniform verkleinde model (model1x.py), r3-palet.
import numpy as np; from PIL import Image
from scipy import ndimage as nd
PAL=[(255,255,255),(20,14,18),(84,76,82),(248,248,240),(240,204,96),(200,72,56),(250,238,214),(228,202,168),
     (190,156,126),(128,94,82),(208,200,188),(166,156,148),(204,152,100),(152,100,62),(100,62,44),(56,34,36)]
ZW,W3,H0,H1,H2,H3,W1,W2,B1,B2,B3,B4=1,2,6,7,8,9,10,11,12,13,14,15
A=np.array(Image.open('../r3/langpootmug.png')).astype(int)
cov=np.load('m_cov.npy'); L=np.load('m_lum.npy'); DK=np.load('m_dark.npy')
Z=np.zeros((64,64),bool); Z[29:64,:]=True; Z[28,:16]=True
TH=0.3
def groep(y,x):
    if x<=20 and y<=38: return 'H'
    if x>=29 and y<=33.5+0.4*max(0,x-32) and L[y,x]>=118: return 'A'
    if 21<=x<=29 and y<=33: return 'T'
    return 'F' if L[y,x]<66 else 'P'
G=np.full((64,64),'.')
for y,x in zip(*np.where(Z)):
    A[y,x]=0
    if cov[y,x]<TH: continue
    g=groep(y,x); G[y,x]=g; l=L[y,x]
    if g=='A': A[y,x]=H1 if l>=150 else H2 if l>=128 else H3
    elif g=='F': A[y,x]=B4 if l>=42 else ZW
    else: A[y,x]=B1 if l>=112 else B2 if l>=86 else B3 if l>=62 else B4
np.save('zone.npy',Z); np.save('groep_onder.npy',G); np.save('stapA.npy',A)
if __name__=="__main__": print('   '+''.join(str(x%10) for x in range(8,56)))
if __name__=="__main__":
  for y in range(26,56): print('%2d '%y+''.join('.' if v==0 else '%x'%v for v in A[y,8:56]),' ',''.join(G[y,8:56]))
