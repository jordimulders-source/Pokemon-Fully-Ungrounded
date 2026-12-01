# Stap 2: exacte gehele reductie (factor F = 2 of 3) van het natieve raster met regels; elke uitkomst is een bestaand
# modellabel (geen menging). Groepen: L lijn/pupil (bijna zwart), K antraciet (verre poot onder, mond), R rood, D bordeaux
# (verre poten), C crème (kaak, knieën, oogwit), B aarde (bruin). Regels per FxF-blok:
#  - achtergrond als > helft van het blok leeg is (dunne pootpunten: vorm_terug zet ze terug);
#  - lijn wint: L >= F (2x: >=2) -> lijn; L >= 1 en de lijn loopt buiten het blok aan twee kanten door -> lijn;
#  - anders meest voorkomende groep (vorm boven vlakkleur: bij gelijkspel de kleinere/donkerdere groep), daarbinnen het
#    meest voorkomende label (gelijk: donkerste).
#  - vorm_terug: kleine natieve vormen (oogglans, pupil, knie, stipjes, lijnstukjes; <= MAX cellen) die na de reductie
#    nergens terugkomen krijgen het blok waar het grootste deel van hun cellen ligt.
import numpy as np, sys, os
R=os.path.dirname(os.path.abspath(__file__))+'/..'
N=np.load(R+'/natief2.npy'); PAL=np.load(R+'/natief_pal.npy')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from groepen import groepen
GR=groepen(PAL)
lum=PAL@np.array([.299,.587,.114])
def reduceer(F,oy,ox):
    H,W=N.shape; h,w=(H-oy)//F,(W-ox)//F; o=np.full((h,w),-1)
    for j in range(h):
        for i in range(w):
            Y,X=oy+F*j,ox+F*i; b=N[Y:Y+F,X:X+F].ravel(); f=b[b>=0]
            if len(f)*2<=F*F: continue
            g=[GR[k] for k in f]; kk=None; nL=g.count('L')
            if nL>=F: kk=[k for k in f if GR[k]=='L']
            elif nL>=1:
                cel=[(Y+d//F,X+d%F) for d in range(F*F) if b[d]>=0 and GR[b[d]]=='L']
                buiten=set()
                for yy,xx in cel:
                    for dy in (-1,0,1):
                        for dx in (-1,0,1):
                            p=(yy+dy,xx+dx)
                            if Y<=p[0]<Y+F and X<=p[1]<X+F: continue
                            if 0<=p[0]<H and 0<=p[1]<W and N[p]>=0 and GR[N[p]]=='L': buiten.add(p)
                if any(abs(p[0]-q[0])>F-1+1 or abs(p[1]-q[1])>F-1+1 for p in buiten for q in buiten): kk=[k for k in f if GR[k]=='L']
            if kk is None:
                rest=[k for k in f if GR[k]!='L'] or list(f); gg=[GR[k] for k in rest]
                best=max(set(gg),key=lambda x:(gg.count(x),-min(lum[k] for k in rest if GR[k]==x)))
                kk=[k for k in rest if GR[k]==best]
            o[j,i]=max(set(kk),key=lambda k:(kk.count(k),-lum[k]))
    return o
def vorm_terug(o,F,oy,ox,MAX=12):
    from scipy import ndimage
    h,w=o.shape; n=0
    for G in 'LKC':
        m=np.isin(N,[k for k,g in GR.items() if g==G])
        lab,nc=ndimage.label(m,structure=np.ones((3,3)))
        for c in range(1,nc+1):
            ys,xs=np.where(lab==c)
            if len(ys)>MAX or len(ys)<2: continue
            bj=(ys-oy)//F; bi=(xs-ox)//F; ok=(bj>=0)&(bi>=0)&(bj<h)&(bi<w)
            bl=set(zip(bj[ok],bi[ok]))
            if any(o[j,i]>=0 and GR[o[j,i]]==G for j,i in bl): continue
            cnt={}
            for j,i in zip(bj[ok],bi[ok]): cnt[(j,i)]=cnt.get((j,i),0)+1
            j,i=max(cnt,key=cnt.get); kk=[N[y,x] for y,x in zip(ys,xs)]
            o[j,i]=max(set(kk),key=kk.count); n+=1
    return n
if __name__=='__main__':
    from PIL import Image
    F,oy,ox=map(int,sys.argv[1:4]); o=reduceer(F,oy,ox); n=vorm_terug(o,F,oy,ox)
    np.save(R+'/red%d_%d%d.npy'%(F,oy,ox),o)
    img=np.full(o.shape+(3,),255,'uint8'); img[o>=0]=PAL[o[o>=0]]
    Image.fromarray(img).resize((o.shape[1]*8,o.shape[0]*8),Image.NEAREST).save(R+'/red%d_%d%d_8x.png'%(F,oy,ox))
    ys,xs=np.where(o>=0); print('F',F,'off',oy,ox,'vormen terug',n,'fig',xs.max()-xs.min()+1,'x',ys.max()-ys.min()+1)
