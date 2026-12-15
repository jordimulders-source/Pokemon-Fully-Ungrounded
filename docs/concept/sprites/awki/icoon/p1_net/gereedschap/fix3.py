import numpy as np,sys
a=np.load(sys.argv[1]); H='0123456789abcdef'
def zet(r,c,s):
    for i,ch in enumerate(s):
        if ch!='_': a[r,c+i]=0 if ch=='.' else H.index(ch)
# staart: top smaller (model loopt toe), hoeken rechts eraf (alleen weghalen, rand schuift in)
zet(3,20,'f.')            # r3: c20 f, c21 weg
zet(5,21,'f.'); zet(6,21,'f.')
zet(10,22,'.'); zet(11,22,'.'); zet(13,21,'.')
# staart linkerrand: dubbele rand c16 r6-7 weg (model: linkerrand loopt schuin)
zet(6,16,'.'); zet(7,16,'.')
# buik links: hoeken r13/r17 c0 eraf; hals r12 een in (model: x2 op die hoogte)
zet(13,0,'.'); zet(17,0,'.'); zet(12,1,'.f')
# voeten: rand onder de tenen open tussen de tenen, hoek eraf
zet(23,10,'.'); zet(23,14,'.'); zet(22,14,'f')
# onder de gele staartpunt: hoek eraf
zet(21,19,'.')
np.save(sys.argv[2],a)
for j in range(a.shape[0]): print('%2d '%j+''.join('.' if v==0 else H[v] for v in a[j]))
