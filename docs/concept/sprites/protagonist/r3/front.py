"""Ronde 3: Gemini-front in een vak van 64x64 (raster 15,05) -> 64x64, 15 kleuren + transparant.
Gebruik: python3 front.py m1 m2 ... ; LEEG = ingesloten stukken achtergrond (x,y)."""
import sys,os
import numpy as np
from PIL import Image
def label(m,acht=False):
    l=np.zeros(m.shape,int); k=0
    for y,x in zip(*np.where(m)):
        if l[y,x]: continue
        k+=1; l[y,x]=k; st=[(y,x)]
        while st:
            a,b=st.pop()
            for dy in(-1,0,1):
                for dx in(-1,0,1):
                    if (dy and dx and not acht): continue
                    p,q=a+dy,b+dx
                    if 0<=p<m.shape[0] and 0<=q<m.shape[1] and m[p,q] and not l[p,q]: l[p,q]=k; st.append((p,q))
    return l,k
D=os.path.dirname(os.path.abspath(__file__))+'/'
C=15.05; X0=30.1; Y0=30.4
LEEG={'v2v2':[(27,22),(36,25),(38,31),(39,33)],'v3v2':[(39,32),(37,33),(38,35)],'v2':[(40,19),(25,28),(35,30),(37,28),(38,29),(38,28),(39,29),(39,30),(40,31)],'v3':[(34,35)],'alien':[(22,17)],'m3':[(24,32),(18,43)]}
# vaste kleuren per materiaal (startwaarden; daarna de mediaan van de echte pixels)
PAL={
'm1':[(0,0,0),(44,44,44),(30,38,75),(125,85,80),(185,155,80),(250,112,55),(62,208,208),(25,135,150),(255,255,255),(200,208,218),(120,125,145),(253,215,195),(225,160,145),(240,222,130),(70,105,165)],
'v1':[(0,0,0),(35,42,75),(50,75,130),(250,95,145),(200,65,115),(130,40,80),(253,215,190),(225,165,140),(125,85,75),(245,215,110),(200,165,80),(255,255,255),(205,205,220),(250,95,90),(70,120,200)],
'v2':[(0,0,0),(50,50,52),(80,80,85),(253,220,95),(210,170,60),(155,120,50),(250,130,50),(215,90,45),(85,45,45),(125,70,55),(140,90,55),(180,120,85),(255,255,255),(190,195,220),(225,60,65)],
'v4':[(0,0,0),(28,62,58),(45,105,80),(65,150,100),(80,45,50),(115,70,55),(155,95,65),(250,238,200),(205,190,145),(150,130,100),(253,215,195),(220,160,145),(230,175,60),(255,255,255),(250,50,50)],
'm3':[(0,0,0),(45,45,45),(88,50,42),(140,84,56),(181,117,85),(218,163,106),(228,170,60),(185,130,40),(125,32,60),(40,50,80),(60,75,110),(255,255,255),(175,175,195),(245,70,55),(160,105,65)],
'm4':[(0,0,0),(125,75,70),(120,80,50),(60,120,100),(80,165,135),(115,205,160),(250,95,90),(175,45,65),(228,205,155),(190,160,115),(250,210,190),(222,155,140),(130,135,150),(255,255,255),(200,205,220)]}
def lab(c):
    c=np.asarray(c,float)/255; c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)
    x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/[.9505,1,1.089]
    x=np.where(x>.008856,np.cbrt(x),7.787*x+16/116); return np.stack([116*x[...,1]-16,500*(x[...,0]-x[...,1]),200*(x[...,1]-x[...,2])],-1)
def cel(n,v=1):
    f=D+f'{n}_front_v{v}'; f+='.png' if os.path.exists(f+'.png') else '.jpg'
    a=np.array(Image.open(f).convert('RGB')).astype(float); o=np.zeros((64,64,3)); k=a.shape[0]/1024
    r=lambda q:int(round(q*k))
    for y in range(64):
        for x in range(64):
            o[y,x]=np.median(a[r(Y0+y*C+4):r(Y0+y*C+12),r(X0+x*C+4):r(X0+x*C+12)].reshape(-1,3),0)
    return o
def zet(n,v=1):
    o=cel(n,v)
    if v==1: o[[0,-1]]=253; o[:,[0,-1]]=253
    wit=o.min(2)>243; l,k=label(wit); bg=l==l[0,0]
    for i in range(1,k+1):
        ys,xs=np.where(l==i)
        if i!=l[0,0] and len(ys)>1: print(n,'wit vlak',len(ys),'bij',(xs[0],ys[0]))
    for x,y in LEEG.get(n if v==1 else f'{n}v{v}',[]): bg|=(l==l[y,x])&wit
    f=o[~bg]
    # samenvoegen in Lab (Ward, gewicht = wortel van het aantal pixels): kleine maar aparte kleuren (haar, ogen) blijven
    p=lab(f); g=[[i] for i in range(len(p))]
    uq,t0=np.unique(np.round(f/6),axis=0,return_inverse=True); t0=t0.ravel(); g=[list(np.where(t0==i)[0]) for i in range(len(uq))]
    m=np.array([p[i].mean(0) for i in g]); n0=np.array([len(i) for i in g],float)
    while len(g)>15:
        w=n0**.5; d=((m[:,None]-m)**2).sum(2)*(w[:,None]*w/(w[:,None]+w)); np.fill_diagonal(d,1e9); i,j=np.unravel_index(d.argmin(),d.shape)
        g[i]+=g[j]; n0[i]+=n0[j]; m[i]=p[g[i]].mean(0); del g[j]; n0=np.delete(n0,j); m=np.delete(m,j,0)
    c=np.array([np.median(f[i],0) for i in g]); pal=np.clip(np.round(c/255*31),0,31)*255//31
    if v==1 and n in PAL:
        pal=np.array(PAL[n],float)
        for _ in range(3):
            t=((p[:,None]-lab(pal))**2).sum(2).argmin(1); pal=np.array([np.median(f[t==i],0) if (t==i).any() else pal[i] for i in range(15)])
        pal=np.round(pal/255*31).astype(int)*255//31
    pal=pal[np.argsort(pal.sum(1))]; t=((p[:,None]-lab(pal))**2).sum(2).argmin(1)
    err=np.abs(pal[t]-f); idx=np.zeros((64,64),np.uint8); idx[~bg]=t+1
    im=Image.fromarray(idx,'P'); im.putpalette([255,0,255]+pal.astype(int).ravel().tolist()+[0]*720); im.info['transparency']=0
    im.save(D+f'{n}_front_64_v{v}.png',transparency=0,bits=4)
    ys,xs=np.where(~bg); print(n,'x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'kleurfout gem',round(err.mean(),1),'max',int(err.max()),'losse delen',label(~bg,True)[1])
    return im,bg
if __name__=='__main__':
    for n in sys.argv[1:]: zet(*((n.split(':')[0],int(n.split(':')[1])) if ':' in n else (n,)))
