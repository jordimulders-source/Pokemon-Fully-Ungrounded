# r6 (koerswijziging): basis r3 + r3-palet. (1) verre vleugel + linker voelspriet 1-op-1 uit de eindversie;
# (2) schaduwronde: nabije vleugel (aders als dunne schuine lijnen op de modeladers, voorrand 1 px, onderrand
# volgens het model) overgenomen uit de eindversie waar het silhouet gelijk is; kop-hooglicht als bolling i.p.v.
# 1-px streep. Poten, ogen, handjes, achterlijf, borst = r3. Silhouet = r3.
import numpy as np; from PIL import Image; from scipy import ndimage as nd
R=np.array(Image.open('../r3/langpootmug.png')); E=np.array(Image.open('../eindkeuring/langpootmug.png'))
G=np.load('../r3/groepen.npy'); A=R.copy(); log={}
def zet(z,y,x,v):
    if A[y,x]!=v: A[y,x]=v; log[z]=log.get(z,0)+1
VL={1,2,10,11}
for y,x in zip(*np.where(G=='W')):
    if R[y,x] and E[y,x]: zet('verre vleugel + linker voelspriet',y,x,E[y,x])
for y,x in zip(*np.where((G=='V')|(G=='F'))):
    if y<=27 and R[y,x] and E[y,x] and E[y,x] in VL|{4,5}: zet('nabije vleugel',y,x,E[y,x])
for y in (28,29):
    for x in range(26,45):
        if R[y,x] in {2,10,11} and E[y,x] in VL: zet('onderrand nabije vleugel',y,x,E[y,x])
H0,H1=6,7
for (y,x) in ((23,18),(24,18),(25,18)): zet('kop-hooglicht',y,x,H1)
for (y,x) in ((20,19),(20,20),(21,18),(21,19),(21,20),(22,17),(22,18)): zet('kop-hooglicht',y,x,H0)
np.save('stap.npy',A)
im=Image.fromarray(A,'P'); im.putpalette(Image.open('../r3/langpootmug.png').getpalette()); im.save('langpootmug.png',transparency=0)
import shutil; shutil.copy('../r3/normal.pal','normal.pal')
print(log, 'totaal',int((A!=R).sum()))
print('silhouet-diff t.o.v. r3:',int(((A>0)!=(R>0)).sum()),' kleuren',len(set(A.ravel())))
z=np.zeros((64,64),bool); z|=(G=='W')|(G=='V')|(G=='F'); z[28:30,26:45]=True; z[19:27,16:22]=True
print('buiten de zones gewijzigd:',int(((A!=R)&~z).sum()))
print('poten (P,Q) gewijzigd:',int(((A!=R)&np.isin(G,['P','Q'])).sum()),' ogen gewijzigd:',int(((A!=R)&(G=='O')).sum()))
f=lambda v:'.' if v==0 else '%x'%v
for y in range(6,31): print('%2d '%y+''.join(f(v) for v in A[y,8:50]))
