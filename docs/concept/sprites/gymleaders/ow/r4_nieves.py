"""Nieves, derde model van Jordi (vakken 16x21): elke cel een gamepixel, niets ingekort. Halve pixels in het haar: de kleur met het grootste oppervlak in de cel.
Uit de map gymleaders: python3 ow/r4_nieves.py"""
import sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,'ow'); H=os.getcwd(); R=os.path.abspath('../../../..'); os.chdir(R); sys.path.insert(0,R+'/docs/concept/sprites/trainers_sielo'); sys.argv=['x','hiker']
import omzet as O
os.chdir(H); import r2
a=np.array(Image.open('ow/r1/nieves_r3_gemini.png').convert('RGB')).astype(float)
g=(abs(a-a.mean(2,keepdims=True)).max(2)<14)&(a.mean(2)>150)&(a.mean(2)<225)
def lijnen(v,n):
    u=[]
    for q in np.nonzero(v>n)[0]:
        if u and q-u[-1][1]<=3: u[-1][1]=q
        else: u.append([q,q])
    return u
X=lijnen(g.sum(0),a.shape[0]*.6); Y=lijnen(g.sum(1),a.shape[1]*.5); print(a.shape,X,Y); assert len(X)==6 and len(Y)==2
V=[];S=[]
for k in range(3):
    x0,x1=X[2*k][1]+1,X[2*k+1][0]; y0,y1=Y[0][1]+1,Y[1][0]; cx,cy=(x1-x0)/16,(y1-y0)/21; o=np.zeros((21,16,3)); half=np.zeros((21,16))
    for y in range(21):
        for x in range(16):
            b=a[int(y0+(y+.1)*cy):int(y0+(y+.9)*cy)+1,int(x0+(x+.1)*cx):int(x0+(x+.9)*cx)+1].reshape(-1,3); q=(b//24).astype(int); u,i,n=np.unique(q,axis=0,return_inverse=True,return_counts=True); m=b[i.ravel()==n.argmax()]; m=np.median(m,0)
            d=abs(b-m).max(1)<40; o[y,x]=np.median(b[d],0); half[y,x]=1-d.mean()
    V.append(o); S.append(half); print('cel %.1fx%.1f, cellen met meer dan een kwart andere kleur: %d'%(cx,cy,(half>.25).sum()))
M=[O.figuur(np.vstack([np.full((11,16,3),255.),v]))[11:] for v in V]
P=O.palet(np.concatenate([v[m] for v,m in zip(V,M)])); G=np.hstack([O.index(v,m,P) for v,m in zip(V,M)]); F=np.zeros((32,48),G.dtype); F[10:31]=G; O.bewaar(F,P,'ow/r3/nieves_r3.png')
for y in range(10,31): print('%2d '%y+'  '.join(''.join('.' if not v else '%x'%v for v in F[y,k*16:k*16+16]) for k in range(3)))
print(' '.join('%x=%d,%d,%d'%(k+1,*c) for k,c in enumerate(np.array(P)[-15:].astype(int))))
s=14; W=Image.new('RGB',(2*(48*s+12)+12,2*(22*s+26)+70),(235,240,232)); d=ImageDraw.Draw(W); W2=Image.fromarray(a.astype('uint8'))
L=[('Gemini-model (zoals aangeleverd)',None),('Sprite: elke pixel overgenomen, 21 hoog','ow/r3/nieves_r3.png'),('Vorige (leeggelopen)','ow/r3/nieves.png'),('Glacia (Emerald)','../../../../graphics/object_events/pics/people/elite_four/glacia.png')]
for j,(t,p) in enumerate(L):
    x,y=12+j%2*(48*s+12),20+j//2*(22*s+26); d.text((x,y-14),t,fill=(0,0,0)); q=W2.resize((48*s,48*s*a.shape[0]//a.shape[1])) if p is None else r2.rgb(p).crop((0,4,48,26)).resize((48*s,22*s),0); W.paste(q,(x,y))
    if p: W.paste(r2.rgb(p).crop((0,3,48,26)).resize((96,46),0),(12+(j-1)*110,2*(22*s+26)+14))
W.save('ow/vel_r4_nieves.png')
