# Afwijkingen van de kale reductie (kleur.npy = verkleind model, toon uit de modelhelderheid) per zone en per stap.
import numpy as np, json
from collections import OrderedDict
S=OrderedDict([('kale reductie','kleur.npy'),('bol (cirkel + barsten/gloed/korst)','bol.npy'),('binnenlijnen','binnen.npy'),
               ('vormen/oog/mond/scherven','vorm.npy'),('vleugel (banden + punt)','vleugel.npy'),('dij + teen','dij.npy'),('scherven los','scheid.npy'),('buitenlijn + ruis','afwerk.npy')])
A=[np.load(f) for f in S.values()]; D=np.load('sdelen2.npy'); D0=np.load('sdelen.npy'); Dz=np.where(D>0,D,D0)
from scipy import ndimage   # pixels die er later bij kwamen (bolomtrek, koepel, staartboog): dichtstbijzijnde zone
idx=ndimage.distance_transform_edt(Dz==0,return_distances=False,return_indices=True); Dz=Dz[idx[0],idx[1]]
N={1:'staart',2:'verre poot',3:'bol + hals',4:'linkervleugel',5:'rechtervleugel',6:'scheen/voet',7:'dij',8:'kop',99:'losse scherven'}
stappen=list(S)[1:]; rows=[]
tot={}
for z,nm in N.items():
    r=[nm]
    for i in range(1,len(A)):
        r.append(int(((A[i]!=A[i-1])&(Dz==z)).sum()))
    r.append(int(((A[-1]!=A[0])&(Dz==z)).sum())); rows.append(r)
fig=(A[-1]>0).sum()
print('| zone | '+' | '.join(stappen)+' | totaal anders dan kale reductie |'); print('|'+'---|'*(len(stappen)+2))
for r in rows: print('| '+' | '.join(str(v) for v in r)+' |')
print('figuurpixels',fig,'totaal anders',int((A[-1]!=A[0]).sum()))

# r2 tegen r1 per zone
r1=np.array(__import__('PIL.Image',fromlist=['Image']).open('../sprite_r1/sprite_r1.png')); r2=A[-1]
print('\nr2 anders dan r1 per zone:')
for z,nm in N.items(): print('  %s: %d'%(nm,int(((r1!=r2)&(Dz==z)).sum())))
print('  totaal: %d'%int((r1!=r2).sum()))
