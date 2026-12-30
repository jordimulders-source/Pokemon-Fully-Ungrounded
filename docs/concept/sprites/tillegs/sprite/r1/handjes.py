# Handjes: 2x-reductie van alleen de handjeszone (natief rij 43-64, kol 6-30) in alle 4 fases en met/zonder
# lijnvoorrang, om de fase te kiezen die de twee gekrulde handjes + het gat het best houdt. Puur reductie.
import numpy as np; from PIL import Image
import half
from palet import naar_index, rgb
N0=half.N; R0,R1,C0,C1=43,65,6,31
sub=N0[R0:R1,C0:C1]; ims=[]
for lv in (('L',),()):
    half.LIJN=lv
    for oy in (0,1):
        for ox in (0,1):
            half.N=sub; o,NN=half.reduceer(oy,ox)
            i=naar_index(np.where(o<0,-99,o)); i[o<0]=0; i[i==2]=1
            np.save('handjes_%s%d%d.npy'%('L' if lv else 'z',oy,ox),i); ims.append(rgb(i,12,bg=(240,240,236)))
half.N=N0; half.LIJN=('L',)
m=np.full(sub.shape+(3,),240,'uint8'); m[sub>=0]=half.PAL[sub[sub>=0]]
M=Image.fromarray(m).resize((sub.shape[1]*6,sub.shape[0]*6),Image.NEAREST)
W=Image.new('RGB',(M.width+4*(ims[0].width+10),2*M.height+10),(255,255,255)); W.paste(M,(0,0))
for k,i in enumerate(ims): W.paste(i,(M.width+10+(k%4)*(i.width+10),(k//4)*(M.height+10)))
W.save('handjes_fases.png')
