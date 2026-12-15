import numpy as np,sys
a=np.load(sys.argv[1]); H='0123456789abcdef'
def zet(r,c,s):
    for i,ch in enumerate(s):
        if ch!='_': a[r,c+i]=0 if ch=='.' else H.index(ch)
# kuif: tip alleen 11 (12 eruit), voorkant geel
zet(2,10,'dbb'); zet(3,11,'ab')
zet(4,5,'99'); zet(5,3,'999d'); zet(6,2,'9')
# kop: maskerrij met oog (rood+glans), snavel 2x2 grijs, pupil 15, wang wit
zet(7,1,'ffff a36'.replace(' ',''))
zet(8,0,'f22ffaf6')
zet(9,0,'f2e3333f')
# staart: dubbele rand weg, grijze lijnen in rood -> rood
zet(3,20,'a'); zet(4,20,'a'); zet(5,21,'a'); zet(6,20,'a'); zet(10,17,'a'); zet(12,18,'a')
np.save(sys.argv[2],a)
for j in range(a.shape[0]): print('%2d '%j+''.join('.' if v==0 else H[v] for v in a[j]))
