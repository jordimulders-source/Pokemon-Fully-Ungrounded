import sys,glob,numpy as np
from PIL import Image
def binnen(p):
    a=np.array(Image.open(p))[:32]
    if a.ndim>2: return None
    op=a!=0; pad=np.pad(op,1)
    rand=op&~(pad[:-2,1:-1]&pad[2:,1:-1]&pad[1:-1,:-2]&pad[1:-1,2:])
    inn=op&~rand
    return ((a==15)&inn).sum()/max(inn.sum(),1), ((a==14)&inn).sum()/max(inn.sum(),1)
if __name__=='__main__':
    if sys.argv[1]=='ref':
        r=[binnen(p) for p in glob.glob('/home/user/Pokemon-Fully-Ungrounded/graphics/pokemon/*/icon.png')]; r=[x for x in r if x]
        for i in (0,1):
            v=sorted(x[i] for x in r); print(['15','14'][i],'p10',round(v[len(v)//10],2),'p50',round(v[len(v)//2],2),'p90',round(v[len(v)*9//10],2))
    else:
        for p in sys.argv[1:]: print(p.split('sprites/')[-1],[round(x,2) for x in binnen(p)])
