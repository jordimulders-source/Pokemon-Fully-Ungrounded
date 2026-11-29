# Vals oog: dezelfde 2x-reductie, maar los voor de zone van het valse oog (natief rij 9-33, kol 52-90) in alle 4 fases,
# om de fase te kiezen waarin geel/rood/zwart de modelvorm het best houden. Puur reductie, geen tekenwerk.
import numpy as np; from PIL import Image
import half
from palet import naar_index, rgb
N0=half.N
R0,R1,C0,C1=9,34,52,91
sub=N0[R0:R1,C0:C1]
ims=[]
for oy in (0,1):
    for ox in (0,1):
        half.N=sub; o,NN=half.reduceer(oy,ox); half.vorm_terug(o,NN)
        i=naar_index(np.where(o<0,-99,o)); i[o<0]=0; i[i==2]=1
        np.save('valsoog_%d%d.npy'%(oy,ox),i); ims.append(rgb(i,12,bg=(240,240,236)))
half.N=N0
m=np.full(sub.shape+(3,),240,'uint8'); m[sub>=0]=half.PAL[sub[sub>=0]]
M=Image.fromarray(m).resize((sub.shape[1]*6,sub.shape[0]*6),Image.NEAREST)
W=Image.new('RGB',(M.width+4*(ims[0].width+10),M.height),(255,255,255)); W.paste(M,(0,0)); x=M.width+10
for i in ims: W.paste(i,(x,0)); x+=i.width+10
W.save('valsoog_fases.png')
