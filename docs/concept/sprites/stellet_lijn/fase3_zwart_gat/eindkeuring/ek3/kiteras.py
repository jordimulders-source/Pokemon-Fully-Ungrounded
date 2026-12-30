# rastert de vliegers (hoekpunten op pixelmiddens, rechte randen -> gelijkmatige pixelstappen) en toont ze
import json,sys,numpy as np
def poly_mask(V,delta=0.3):
    V=np.array(V,float); m=np.zeros((64,64),bool)
    for y in range(64):
        for x in range(64):
            p=np.array([y,x],float); inside=True
            for k in range(len(V)):
                a=V[k]; b=V[(k+1)%len(V)]; e=b-a; nrm=np.array([e[1],-e[0]]); nrm/=np.linalg.norm(nrm)
                # buitenkant bepalen met zwaartepunt
                if np.dot(V.mean(0)-a,nrm)<0: nrm=-nrm
                if np.dot(p-a,nrm)< -delta: inside=False; break
            m[y,x]=inside
    return m
if __name__=='__main__':
    K=json.load(open(sys.argv[1]))
    for i,v in K.items():
        V=[v[k][:2] for k in 'ACBD']; d=v.get('d',0.3)
        m=poly_mask(V,d); ys,xs=np.where(m)
        print('==',i,V,'d',d,'px',m.sum())
        for y in range(ys.min(),ys.max()+1): print('%2d '%y+''.join('#' if m[y,x] else '.' for x in range(xs.min(),xs.max()+1)))
