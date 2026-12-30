# Kop (K) per pixel ingekleurd naar de modelkop (hooglicht linksboven als gebogen vorm, sikkel rechts/onder,
# H3 alleen als binnenlijn/selout); B/handjes per r2-index (r2 legde de handjes per pixel op het model).
import numpy as np; from PIL import Image
from kleur import H0,H1,H2,H3,W3,B1,B2,B3,B4,ZW
A=np.load('stap1.npy'); R=np.array(Image.open('../r2/langpootmug.png')); G=np.load('groepen.npy')
K={}
def rij(y,x0,s):
    for i,c in enumerate(s):
        if c!='-': K[(y,x0+i)]={'0':H0,'1':H1,'2':H2,'3':H3,'z':ZW,'f':B4,'e':B3,'d':B2,'c':B1}[c]
#        x17...
rij(19,17,'1333333')        # bovenrand kop = selout (lichtkant); x17 binnen
rij(20,17,'3100331z')       # x21-22 sprietvoet (binnenlijn), x24 rand rechts
rij(21,17,'10011112-2')     # x26 = r2 '6' (rand naar vleugel) -> H3, x27 vleugelvoet
rij(21,24,'2232')
rij(22,16,'11011---1123')
for y in (23,24,25):
    rij(y,17,'101'); rij(y,25,'123')
rij(26,17,'111'); rij(26,25,'123')
rij(27,17,'2112'); rij(27,24,'22333')
rij(28,17,'22f2fff2')
for (y,x),v in K.items(): A[y,x]=v
# borst/handjes: tinten per r2-index
for y,x in zip(*np.where(G=='B')):
    A[y,x]={9:B1,8:B2,7:B3,6:B3}.get(R[y,x],A[y,x])
np.save('stap2.npy',A)
# handjes: linker haak als buis (buitenkant B2, binnenkant B1), onderkant van de lus licht zodat de lus sluit
A=np.load('stap2.npy')
for (y,x),v in {(30,15):B2,(31,15):B2,(30,16):B1,(31,16):B1,(32,15):B1,(33,15):B2,(34,15):B2,(35,15):B2,
                (34,16):B1,(35,16):B1,(34,17):B2,(33,18):B1,(33,19):B2}.items(): A[y,x]=v
np.save('stap2.npy',A)
