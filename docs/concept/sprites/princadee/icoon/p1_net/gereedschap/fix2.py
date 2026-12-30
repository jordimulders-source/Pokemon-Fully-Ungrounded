import numpy as np,sys
a=np.load(sys.argv[1]); H='0123456789abcdef'
def zet(r,c,s):
    for i,ch in enumerate(s):
        if ch!='_': a[r,c+i]=0 if ch=='.' else H.index(ch)
# voeten: linkervoet onder de buik zoals in het model, onderste rij alleen onder de voeten (geen dubbele zwarte plaat)
zet(22,4,'6e'); zet(23,3,'.ff...ffffff.')
v=sys.argv[3]
if v=='B':   # buik oker: M en D allebei 8, D-onderkant (rijen 19-21 waar 8) wordt 6
    a[a==7]=8
if v=='C':
    a[a==7]=8; 
    for r in (19,20,21):
        for c in range(a.shape[1]):
            if a[r,c]==8 and r>=20: a[r,c]=6
np.save(sys.argv[2],a)
