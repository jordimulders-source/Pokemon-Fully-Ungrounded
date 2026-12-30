# Handjes per spritecel overgenomen uit het model (vel hand_m: model op 48x met spriteraster, uniforme schaal):
# linker haak x13-15 (licht links, middentint rechts), gat x16-17 y30-31, haakbodem y32-34, tweede hand x18 (licht) met
# donkere schaduwkant x19, tweede gat (18,33)-(18,34). '-' = laten zoals stapA, '.' = leeg.
import numpy as np
from onder import B1,B2,B3,B4,ZW
A=np.load('stapA.npy'); C={'1':B1,'2':B2,'3':B3,'4':B4,'z':ZW}
RIJ={28:(13,'..31214'),29:(13,'.312314'),30:(13,'312..13'),31:(13,'312..13'),32:(13,'3124323'),
     33:(13,'.1223.2'),34:(13,'.224..2'),35:(13,'..z.')}
for y,(x0,s) in RIJ.items():
    for i,c in enumerate(s):
        x=x0+i
        if c=='-': continue
        A[y,x]=0 if c=='.' else C[c]
np.save('stapB.npy',A)
