import numpy as np,sys; from PIL import Image
sys.path.insert(0,'.')
from onder import PAL
def rgb(A,s=8,bg=(240,240,236)):
    a=np.zeros(A.shape+(3,),'uint8')+np.array(bg,'uint8')
    for i in range(1,16): a[A==i]=PAL[i]
    return Image.fromarray(a).resize((A.shape[1]*s,A.shape[0]*s),Image.NEAREST)
if __name__=='__main__':
    A=np.load(sys.argv[1]); rgb(A[4:58,4:60]).save(sys.argv[2])
