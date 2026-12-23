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
LEEG={'v3v4':[(40,28),(31,33),(21,23)],'m1v3':[(41,39)],'m2v3':[(36,14),(37,29),(24,37),(35,44),(34,43)],'m4v3':[(39,30),(24,32),(40,18)],'v1v3':[(30,17),(38,28),(39,29)],
 'v2v3':[(38,23),(30,15),(36,15),(38,14),(26,29)],'v3v3':[(40,28),(31,33)],'v2v2':[(27,22),(36,25),(38,31),(39,33)],'v3v2':[(39,32),(37,33),(38,35)],'v2':[(40,19),(25,28),(35,30),(37,28),(38,29),(38,28),(39,29),(39,30),(40,31)],'v3':[(34,35)],'alien':[(22,17)],'m3':[(24,32),(18,43)]}
# vaste kleuren per materiaal (startwaarden; daarna de mediaan van de echte pixels)
PAL={
'v3v4':[(0,0,0),(47,47,48),(218,142,104),(176,107,74),(100,52,52),(252,238,216),(228,206,182),(160,116,100),(78,183,187),(60,138,150),(36,81,103),(230,45,58),(248,183,72),(203,152,45),(255,255,255)],
'm1v3':[(0,0,0),(49,53,65),(80,88,105),(41,180,194),(43,131,153),(37,81,106),(251,130,54),(217,85,53),(110,57,58),(253,206,181),(233,160,128),(199,204,224),(255,255,255),(251,214,100),(203,150,55)],
'm2v3':[(0,0,0),(47,46,51),(204,94,79),(168,63,67),(116,55,58),(216,142,100),(176,100,68),(244,230,181),(216,184,136),(147,107,77),(138,175,203),(97,133,168),(50,65,97),(49,194,192),(255,255,255)],
'm4v3':[(0,0,0),(52,86,62),(244,229,195),(215,192,155),(148,119,94),(249,197,161),(232,167,126),(207,139,103),(117,75,55),(73,49,40),(161,69,61),(252,161,64),(105,80,128),(170,115,176),(255,255,255)],
'v1v3':[(0,0,0),(254,217,198),(240,175,141),(108,61,70),(253,125,174),(224,90,141),(173,62,111),(165,110,63),(252,210,104),(231,178,82),(195,191,210),(95,161,211),(72,99,150),(216,79,67),(255,255,255)],
'v2v3':[(0,0,0),(44,44,44),(109,43,133),(52,16,69),(76,25,99),(148,66,164),(133,73,48),(93,46,30),(53,23,17),(234,171,48),(185,115,36),(208,185,144),(43,183,197),(240,41,43),(255,255,255)],
'm1':[(0,0,0),(44,44,44),(30,38,75),(125,85,80),(185,155,80),(250,112,55),(62,208,208),(25,135,150),(255,255,255),(200,208,218),(120,125,145),(253,215,195),(225,160,145),(240,222,130),(70,105,165)],
'v1':[(0,0,0),(35,42,75),(50,75,130),(250,95,145),(200,65,115),(130,40,80),(253,215,190),(225,165,140),(125,85,75),(245,215,110),(200,165,80),(255,255,255),(205,205,220),(250,95,90),(70,120,200)],
'v2':[(0,0,0),(50,50,52),(80,80,85),(253,220,95),(210,170,60),(155,120,50),(250,130,50),(215,90,45),(85,45,45),(125,70,55),(140,90,55),(180,120,85),(255,255,255),(190,195,220),(225,60,65)],
'v4':[(0,0,0),(28,62,58),(45,105,80),(65,150,100),(80,45,50),(115,70,55),(155,95,65),(250,238,200),(205,190,145),(150,130,100),(253,215,195),(220,160,145),(230,175,60),(255,255,255),(250,50,50)],
'm3':[(0,0,0),(45,45,45),(88,50,42),(140,84,56),(181,117,85),(218,163,106),(228,170,60),(185,130,40),(125,32,60),(40,50,80),(60,75,110),(255,255,255),(175,175,195),(245,70,55),(160,105,65)],
'm4':[(0,0,0),(125,75,70),(120,80,50),(60,120,100),(80,165,135),(115,205,160),(250,95,90),(175,45,65),(228,205,155),(190,160,115),(250,210,190),(222,155,140),(130,135,150),(255,255,255),(200,205,220)]}
# losse pixels (x,y,kleur) die Gemini met halve pixels tekende, of een gekozen oogvariant; sleutel = naam+versie(+variant)
W3=(255,255,255); Z3=(0,0,0); I3=(72,99,150); H3=(254,217,198)
HAND={'m1v3':[(28,15,Z3),(28,16,(37,81,106)),(33,16,(37,81,106))],'m4v3':[(19,40,(161,69,61))],'m2v3':[(28,12,W3),(29,16,(116,55,58)),(30,16,(116,55,58))],
'v1v3b':[(33,12,Z3),(33,13,I3),(34,12,W3),(34,13,W3),(37,12,Z3),(37,13,I3),(38,12,W3),(38,13,W3)],
'v1v3c':[(37,12,W3),(37,13,W3)],
'v2v3b':[(30,11,W3),(31,11,Z3)],
'v2v3c':[(30,11,W3),(30,12,W3),(31,11,Z3),(31,12,Z3),(34,12,W3),(35,12,Z3)]}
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
def zet(n,v=1,var=''):
    o=cel(n,v)
    for x,y,c in HAND.get(f'{n}v{v}{var}',[]): o[y,x]=c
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
    K=n if v==1 else f'{n}v{v}'
    if K in PAL:
        pal=np.array(PAL[K],float)
        for _ in range(3):
            t=((p[:,None]-lab(pal))**2).sum(2).argmin(1); pal=np.array([np.median(f[t==i],0) if (t==i).any() and pal[i].min()<250 else pal[i] for i in range(15)])
        pal=np.round(pal/255*31).astype(int)*255//31
    pal=pal[np.argsort(pal.sum(1))]; t=((p[:,None]-lab(pal))**2).sum(2).argmin(1)
    err=np.abs(pal[t]-f); idx=np.zeros((64,64),np.uint8); idx[~bg]=t+1
    im=Image.fromarray(idx,'P'); im.putpalette([255,0,255]+pal.astype(int).ravel().tolist()+[0]*720); im.info['transparency']=0
    im.save(D+f'{n}_front_64_v{v}{var}.png',transparency=0,bits=4)
    ys,xs=np.where(~bg); print(n,var,'x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'kleurfout gem',round(err.mean(),1),'max',int(err.max()),'losse delen',label(~bg,True)[1])
    return im,bg
if __name__=='__main__':
    for q in sys.argv[1:]: # naam[:versie[:variant]]
        q=q.split(':'); zet(q[0],int(q[1]) if len(q)>1 else 1,q[2] if len(q)>2 else '')
