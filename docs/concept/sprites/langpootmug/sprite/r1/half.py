# Stap 2: exacte 2x-reductie van het natieve raster met regels (Hanan Pacha-recept); elke uitkomst is een bestaande modelkleur.
# Groepen: L zwarte lijn (8,0), D donkerbruine lijn/selout (4,14,19,10), Z zwart vlak (23: oog/vals oog), Y geel (11,13,18),
# R rood (9), W wit (12,2,16), M rest (vleugel/lijf/poot). Regels per 2x2-blok:
#  <=1 figuurpixel -> achtergrond; L >=2 -> L; D >=2 -> D; 1 L/D-pixel -> lijn als de lijn buiten het blok aan twee kanten
#  doorloopt (anders breekt hij); anders meest voorkomende groep (gelijk: donkerste), daarbinnen meest voorkomende kleur.
import numpy as np, sys, os
R=os.path.dirname(os.path.abspath(__file__))
N=np.load(os.path.join(R,'natief.npy')); PAL=np.load(os.path.join(R,'natief_pal.npy'))
GR={k:'M' for k in range(26)}
for k in (8,0): GR[k]='L'
for k in (4,14,19,10): GR[k]='D'
GR[23]='Z'
for k in (11,13,18): GR[k]='Y'
GR[9]='R'
for k in (12,2,16): GR[k]='W'
LIJN=('L',)
lum=PAL@np.array([.299,.587,.114])
def reduceer(oy,ox):
    H,W=N.shape; Np=np.full((H+2,W+2),-1); Np[oy:oy+H,ox:ox+W]=N; NN=Np; H,W=NN.shape
    h,w=H//2,W//2; o=np.full((h,w),-1)
    for j in range(h):
        for i in range(w):
            Y,X=2*j,2*i; b=NN[Y:Y+2,X:X+2].ravel(); f=b[b>=0]
            if len(f)<=1: continue
            g=[GR[k] for k in f]; kk=None
            for G in LIJN:
                nG=g.count(G)
                if nG>=2: kk=[k for k in f if GR[k]==G]; break
                if nG==1:
                    yy,xx=[(Y+d//2,X+d%2) for d in range(4) if b[d]>=0 and GR[b[d]]==G][0]
                    buiten=[(yy+dy,xx+dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and not(Y<=yy+dy<Y+2 and X<=xx+dx<X+2)
                            and 0<=yy+dy<H and 0<=xx+dx<W and NN[yy+dy,xx+dx]>=0 and GR[NN[yy+dy,xx+dx]]==G]
                    if any(abs(p[0]-q[0])>1 or abs(p[1]-q[1])>1 for p in buiten for q in buiten): kk=[k for k in f if GR[k]==G]; break
            if kk is None:
                best=max(set(g),key=lambda x:(g.count(x),-min(lum[k] for k in f if GR[k]==x)))
                kk=[k for k in f if GR[k]==best]
            o[j,i]=max(set(kk),key=lambda k:(kk.count(k),-lum[k]))
    return o,NN
def vorm_terug(o,NN,MAX=12):
    # kleine natieve vormen (glans, rode lijntjes, geel) die na de reductie verdwenen zijn: blok met de meeste pixels
    from scipy import ndimage
    h,w=o.shape; n=0
    for G in 'WRY':
        m=np.zeros(NN.shape,bool)
        for k,g in GR.items():
            if g==G: m|=NN==k
        lab,nc=ndimage.label(m,structure=np.ones((3,3)))
        for c in range(1,nc+1):
            ys,xs=np.where(lab==c)
            if len(ys)>MAX or len(ys)<1: continue
            bj,bi=ys//2,xs//2
            if any(o[j,i]>=0 and GR[o[j,i]]==G for j,i in zip(bj,bi)): continue
            cnt={}
            for j,i in zip(bj,bi): cnt[(j,i)]=cnt.get((j,i),0)+1
            j,i=max(cnt,key=cnt.get); kk=[NN[y,x] for y,x in zip(ys,xs)]
            o[j,i]=max(set(kk),key=kk.count); n+=1
    return n
def toon(o,s=8):
    from PIL import Image
    img=np.full(o.shape+(3,),255,'uint8'); img[o>=0]=PAL[o[o>=0]]
    return Image.fromarray(img).resize((o.shape[1]*s,o.shape[0]*s),Image.NEAREST)
if __name__=='__main__':
    from PIL import Image
    ims=[]
    for oy in (0,1):
        for ox in (0,1):
            o,NN=reduceer(oy,ox); n=vorm_terug(o,NN); np.save('half_%d%d.npy'%(oy,ox),o)
            ys,xs=np.where(o>=0); print(oy,ox,'terug',n,'fig',xs.max()-xs.min()+1,ys.max()-ys.min()+1)
            ims.append(toon(o,6))
    W=Image.new('RGB',(sum(i.width for i in ims)+30,max(i.height for i in ims)),(255,255,255)); x=0
    for i in ims: W.paste(i,(x,0)); x+=i.width+10
    W.save('half_vier.png')
