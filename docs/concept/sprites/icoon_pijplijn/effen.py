import sys,glob,numpy as np
from PIL import Image
def comp(a):
    h,w=a.shape; seen=np.zeros_like(a,bool); best=0
    for y in range(h):
        for x in range(w):
            v=a[y,x]
            if seen[y,x] or v in (0,15,14): continue
            st=[(y,x)]; seen[y,x]=1; n=0
            while st:
                cy,cx=st.pop(); n+=1
                for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    yy,xx=cy+dy,cx+dx
                    if 0<=yy<h and 0<=xx<w and not seen[yy,xx] and a[yy,xx]==v: seen[yy,xx]=1; st.append((yy,xx))
            best=max(best,n)
    return best
def meet(p):
    a=np.array(Image.open(p))[:32]
    if a.ndim>2: return None
    inn=((a!=0)).sum()
    return comp(a), inn
if __name__=='__main__':
    if sys.argv[1]=='ref':
        r=[]
        for p in glob.glob('/home/user/Pokemon-Fully-Ungrounded/graphics/pokemon/*/icon.png'):
            m=meet(p)
            if m and m[1]>150: r.append(m[0]/m[1])
        r.sort(); print(len(r),'p50',r[len(r)//2],'p90',r[int(len(r)*.9)],'p97',r[int(len(r)*.97)])
    else:
        for p in sys.argv[1:]:
            m=meet(p); print(p.split('sprites/')[-1], m[0], m[1], round(m[0]/m[1],2))
