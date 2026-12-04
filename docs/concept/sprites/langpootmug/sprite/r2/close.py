import numpy as np, sys; from PIL import Image
from palet import PAL, rgb
from kaart import s2n
N=np.load('natief.npy'); NP=np.load('natief_pal.npy')
def close(S,y0,y1,x0,x1,s=12,bg=(240,240,236)):
    a=np.array(PAL,'uint8')[S[y0:y1,x0:x1]]; a[S[y0:y1,x0:x1]==0]=bg
    im=Image.fromarray(a).resize(((x1-x0)*s,(y1-y0)*s),Image.NEAREST)
    r0,c0=s2n(y0+9,x0)[0]; r1,c1=s2n(y1-1+9,x1-1)[3]
    n=N[max(r0,0):r1+1,max(c0,0):c1+1]; b=np.full(n.shape+(3,),240,'uint8'); b[n>=0]=NP[n[n>=0]]
    return im,Image.fromarray(b).resize((n.shape[1]*s//2,n.shape[0]*s//2),Image.NEAREST)
if __name__=='__main__':
    A=np.array(Image.open('../r1/langpootmug.png')); B=np.load(sys.argv[1])
    a,m=close(A,18,40,10,30); b,_=close(B,18,40,10,30)
    W=Image.new('RGB',(a.width*3+40,a.height+70),(255,255,255))
    W.paste(a,(0,0)); W.paste(b,(a.width+20,0)); W.paste(m,(2*a.width+40,0))
    x=0
    for S in (A,B):
        W.paste(rgb(S[14:58,6:58],1,bg=(240,240,236)),(x,a.height+10)); x+=60
    W.paste(Image.open('../../model/model.png').convert('RGB').resize((88,48),Image.LANCZOS),(x,a.height+10))
    W.save(sys.argv[2])
