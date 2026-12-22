"""(voeten op rij 30, zoals Emerald) Overworld uit Gemini: natief raster (ow_raster.py) -> 3 standen van 16x32 door rijen/kolommen te schrappen."""
import numpy as np, sys
from PIL import Image
sys.path.insert(0,'docs/concept/sprites/protagonist'); from omzet import index
D='docs/concept/sprites/protagonist/r2/overworld/'; G='graphics/object_events/pics/people/gym_leaders/'
# rijen weg (alle standen gelijk), kolommen weg per stand
R={'v1':([4,13,16,18,22,24],[[1,16],[1,16],[]]),'m2':([2,10,15,18,20,23,25,28],[[1],[15],[]]),
   # b = prompt zonder eigen sprites als bijlage (alleen Flannery/Norman + tekst)
   'v1b':([4,14,17,22],[[1,9,17],[1,9,17],[]]),'m2b':([2,4,5,8,14,18,20,25,27],[[1,16],[1,16],[]]),
   # c = zonder eigen sprites, personage voluit in de tekst
   'v1c':([2,5,10,14,17,20,22,24,25,28],[[0,17],[0,17],[]]),'m2c':([1,5,13,15,18,20,24,26],[[1],[15],[]]),
   # _v2: handen/bovenarmen en hoofdrand heel (kolommen uit het midden), minder rijen weg -> verhouding als Emerald (b:h 0,67)
   'v1_v2':([4,16,18,24],[[4,12],[5,13],[]]),'m2_v2':([2,15,18,20,23,28],[[5],[11],[]]),
   'v1b_v2':([4,17],[[4,9,14],[4,9,14],[]]),'m2b_v2':([2,4,8,18,20,25,27],[[7,10],[7,10],[]])}
def buiten(g):
    m=g.min(2)>=240; H,W=m.shape; bg=np.zeros_like(m); st=[(y,x) for y in range(H) for x in range(W) if m[y,x] and (y in(0,H-1) or x in(0,W-1))]
    while st:
        y,x=st.pop()
        if bg[y,x]: continue
        bg[y,x]=1; st+=[(v,u) for v,u in((y+1,x),(y-1,x),(y,x+1),(y,x-1)) if 0<=v<H and 0<=u<W and m[v,u] and not bg[v,u]]
    return ~bg
rijen=[]; K={}
for n,(rw,kw) in R.items():
    A=np.load(D+n.split('_')[0]+'_natief.npy'); f=[]; b=[]
    big=np.concatenate(list(A),1); M=np.concatenate([buiten(g) for g in A],1)
    if n.split('_')[0]=='m2':  # witte gaatjes tussen arm en broek zijn achtergrond, de sloffen zijn grijswit
        for y in range(19,24): M[y][big[y].min(1)>=240]=False
    ix,P,_=index(big.round().astype(int),M); ix=[ix[:,i*20:i*20+20] for i in range(3)]
    for g,k in zip(ix,kw):
        b.append(g); w=np.where((g>0).any(0))[0].max()+1; q=np.delete(np.delete(g[:,:w],rw,0),k,1)
        o=np.zeros((32,16),int); h,w=q.shape; o[31-h:31,(16-w)//2:(16-w)//2+w]=q; f.append(o)
    F=np.concatenate(f,1); im=Image.fromarray(F.astype(np.uint8),'P'); im.putpalette(([255,0,255]+P.flatten().tolist()+[0]*768)[:768]); im.save(D+n+'_standen.png',bits=4)
    C=np.vstack([[255,255,255],P]).astype(np.uint8); K[n]=(b,F,C,P); rijen.append((np.pad(np.concatenate(b,1),((32-b[0].shape[0],0),(0,0))),F,C)); print(n,F.shape,'hoog',32-np.where(F.any(1))[0].min())
s=8; W=Image.new('RGB',(3*122*s,69*s),'white')
def plak(a,x,y): W.paste(Image.fromarray(a.astype(np.uint8)).resize((a.shape[1]*s,a.shape[0]*s),0),(x*s,y*s))
for j,(b,F,C) in enumerate(rijen[:6]):   # a (met eigen sprites) | b (zonder) | c (zonder, uitgebreide tekst)
    x=(j//2)*122; y=(j%2)*35; plak(C[b],x,y)
    for k in range(3): plak(C[F[:,k*16:k*16+16]],x+62+k*17,y)
W.save(D+'vel_abc.png')
# De Jetlag b met de huid van a: alleen de huidtinten in het palet vervangen, op volgorde van licht naar donker
b,F,C,P=K['m2b_v2']; Q=P.copy()
huid=[i for i,(r,g,bl) in enumerate(P) if r>g>bl and r-bl>40 and r>120 and g-bl>-5 and g>50]
huid.sort(key=lambda i:-P[i].sum()); doel=[(160,96,66),(132,74,56),(104,54,46),(78,38,38),(66,32,34)]
for i,k in zip(huid,doel): Q[i]=k
print('huidtinten b',[P[i].tolist() for i in huid])
im=Image.fromarray(F.astype(np.uint8),'P'); im.putpalette(([255,0,255]+Q.flatten().tolist()+[0]*768)[:768]); im.save(D+'m2b_v2_huid_standen.png',bits=4)
K['m2b_huid']=(b,F,np.vstack([[255,255,255],Q]),Q)
def em(n):
    e=Image.open(G+n+'.png').crop((0,0,48,32)); m=np.array(e)>0; e=np.array(e.convert('RGB')); e[~m]=255; return e
s=10; W=Image.new('RGB',(5*56*s,68*s),'white')
def drie(a,x,y):
    for k in range(3): plak(a[:,k*16:k*16+16],x+k*17,y)
for y,(rij,e) in enumerate(((('v1','v1_v2','v1b_v2',None),'flannery'),(('m2','m2_v2','m2b_v2','m2b_huid'),'norman'))):
    for x,n in enumerate(rij):
        if n: drie(K[n][2][K[n][1]],x*56,y*35)
    drie(em(e),4*56,y*35)
W.save(D+'vel_v2.png')
