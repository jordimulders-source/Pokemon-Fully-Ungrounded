# stapH.npy -> langpootmug.png + normal.pal; diff t.o.v. r3 per zone; overlay silhouet r4 vs model (uniform verkleind).
import numpy as np; from PIL import Image
from onder import PAL
A=np.load('stapH.npy').astype('uint8')
im=Image.fromarray(A,'P'); im.putpalette(sum(PAL,())+(0,0,0)*240); im.save('langpootmug.png',transparency=0)
open('normal.pal','w').write('JASC-PAL\n0100\n16\n'+''.join('%d %d %d\n'%c for c in PAL))
R=np.array(Image.open('../r3/langpootmug.png')); G=np.load('../r3/groepen.npy'); cov=np.load('m_cov.npy')
Z={}
def box(n,x0,x1,y0,y1): m=np.zeros((64,64),bool); m[y0:y1+1,x0:x1+1]=True; Z[n]=m
box('onder de kop (poten, achterlijf, handjes; y>=29, rij 28 x<=15)',0,63,29,63); Z['onder de kop (poten, achterlijf, handjes; y>=29, rij 28 x<=15)'][28,:16]=True
box('kop + ogen (x16-28, y19-28)',16,28,19,28); box('verre oog (x13-15, y22-27)',13,15,22,27)
Z['linker voelspriet (r3-groep W)']=(G=='W')
Z['nabije vleugel aders (r3-groep V)']=(G=='V')
d=(A!=R); tot=np.zeros((64,64),bool)
for n,m in Z.items(): print('%-60s %4d px gewijzigd'%(n,(d&m&~tot).sum())); tot|=m
print('buiten de zones gewijzigd:',int((d&~tot).sum()),list(zip(*np.where(d&~tot))))
sil=(A>0); mod=cov>=0.3
print('silhouet t.o.v. r3: %d px anders, waarvan buiten de zone onder de kop %d'%(((A>0)!=(R>0)).sum(),(((A>0)!=(R>0))&~list(Z.values())[0]).sum()))
print('silhouet vs model: alleen sprite %d, alleen model %d (heel figuur); onder rij 36: %d / %d'%((sil&~mod).sum(),(mod&~sil).sum(),(sil&~mod)[36:].sum(),(mod&~sil)[36:].sum()))
o=np.full((64,64,3),255,'uint8'); o[sil&mod]=(150,150,150); o[sil&~mod]=(220,40,40); o[mod&~sil]=(40,90,220)
Image.fromarray(o).resize((512,512),Image.NEAREST).save('overlay_silhouet.png')
print('kleuren',len(set(A.ravel())))
