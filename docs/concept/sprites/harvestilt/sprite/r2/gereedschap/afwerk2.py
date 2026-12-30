# r2 stap 4: van de kale reductie (kaal_lab.npy) naar de sprite. Alleen opschonen + vormen uit het model nameten;
# elke stap telt zijn gewijzigde pixels.
#  a) palet: elk modellabel -> tint van zijn materiaal (op helderheid). 15 kleuren + transparant.
#  b) rugkoepel (punt 3): bovencontour van het lijf op het NATIEVE model gemeten (bovenste figuurcel per kolom, natief kol.
#     82-142, dus rechts van het uitstekende linkeroog en inclusief de plek van het torentje), via dezelfde afbeelding als
#     smal2.py naar spritecoördinaten gezet, polynoom (graad 4) erdoor; per spritekolom eerste lijfrij = afgeronde curve
#     (gelijkmatige stappen). Erboven leeg, eronder aangevuld met de tint die eronder staat.
#  c) kaaklijn (punt 5): bovenrand van het crème op het model gemeten (eerste crèmecel per kolom, natief kol. 64-103, rij 51-64; oogwit niet meegeteld;
#     ), per spritekolom het gemiddelde van de gemeten modelpunten (de U-vormige glimlach van het model, ±1 px diep); boven de curve rood, eronder crème (tint van de
#     buurpixel), de pixel boven de curve = lip (rood diep), en tussen natief kol. 80-85 zwart = de modelglimlach.
#  d) buitenlijn: lijf (rij <= BODY) 4 richtingen, poten alleen links/rechts, voeten (rij >= VOET) ook onder.
#     Rechts/onder zwart (aarde: donkerbruin), links/boven selout-tint.
#  e) ogen (punt 1): ronde oogvorm op de modelmiddens (natief (75,5;44,5) en (91;44,5)), uit de modelonderdelen: dunne
#     donkere omlijning, oogwit, donkere iris links-onder met zwarte pupil, glans linksboven in het donker (model),
#     bruine iris onder, schaduw rechts in het oogwit. Linkeroog smaller (model: gedraaid).
#  f) knieën (punt 4): de zes crème knobbels van het model (crèmecomponenten onder het lijf, middens gemeten) als ronde
#     knobbel van 4x4 met eigen tinten (licht linksboven, schaduw rechtsonder, lijn); verre poten in de donkere kniekleur.
#  g) ruis: losse pixel met vier gelijke buren van hetzelfde materiaal (niet in ogen/knieën/lijnen).
import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from groepen import groepen
L=np.load('kaal_lab.npy'); P=np.load('natief_pal.npy'); G=groepen(P); N=np.load('natief2.npy')
s,sy,ex0,ex1,ey0,ey1,x0,y0,yoff,BOOST=np.load('afbeelding.npy'); ex0,ex1,ey0,ey1,x0,y0,yoff=map(int,(ex0,ex1,ey0,ey1,x0,y0,yoff))
def stuk(a,b,sc):
    seg=[(0,a,sc),(a,b,sc*BOOST),(b,10**4,sc)]
    def f(x):
        t=0.0
        for p,q,h in seg:
            if x<=q: return t+(x-p)*h
            t+=(q-p)*h
    return f
gx,gy=stuk(ex0,ex1,s),stuk(ey0,ey1,sy)
def nat2spr(xn,yn):   # natieve cel (midden) -> spritecoördinaat (pixelmidden = geheel getal)
    return gx((xn-1)/2-x0), gy((yn-1)/2-y0)+yoff
PAL=[(152,208,160),
 (248,104,88),(224,56,56),(176,32,48),(112,24,40),     # 1-4 rood
 (248,240,216),(216,200,168),(160,136,112),            # 5-7 crème
 (144,108,76),(100,70,50),(58,40,32),                  # 8-10 aarde
 (120,40,56),(80,24,36),                               # 11-12 bordeaux
 (60,56,64),(24,16,24),                                # 13 antraciet, 14 lijn
 (108,96,86)]                                          # 15 donkere knie (verre poten)
def tint(k):
    c=P[k]; lum=.299*c[0]+.587*c[1]+.114*c[2]; g=G[k]
    if g=='R': return 1 if lum>=120 else 2 if lum>=95 else 3 if lum>=70 else 4
    if g=='C': return 5 if lum>=225 else 6 if lum>=170 else 7
    if g=='B': return 8 if lum>=90 else 9
    if g=='D': return 11 if lum>=50 else 12
    if g=='K': return 13
    return 10 if c[0]-c[2]>=12 else 14
I=np.zeros((64,64),int)
for y in range(64):
    for x in range(64):
        if L[y,x]>=0: I[y,x]=tint(L[y,x])
K0=I.copy(); np.save('kaal_idx.npy',K0)
MAT={1:'R',2:'R',3:'R',4:'R',5:'C',6:'C',7:'C',8:'B',9:'B',10:'B',11:'D',12:'D',13:'K',14:'L',15:'C'}
tel={}
# b) rugkoepel
pts=[]
for xn in range(82,143):
    col=np.where(N[:,xn]>=0)[0]
    if len(col) and col[0]<=60: pts.append(nat2spr(xn,col[0]-0.5+1))   # bovenrand van de bovenste cel
px=np.array([p[0] for p in pts]); py=np.array([p[1] for p in pts]); kc=np.polyfit(px,py,4)
c0,c1=int(np.ceil(px.min())),int(np.floor(px.max())); n=0; koepel={}
for c in range(c0,c1+1):
    yt=int(round(np.polyval(kc,c)))
    col=np.where(I[:,c]>0)[0]
    if not len(col): continue
    f=col[0]
    if f>yt+4 or yt>30: continue
    koepel[c]=yt
    for y in range(f,yt):
        if I[y,c]: I[y,c]=0; n+=1
    for y in range(yt,f):
        I[y,c]=I[f,c] if MAT[I[f,c]]=='R' else 3; n+=1
tel['rugkoepel']=n
# c) kaaklijn
pts=[]
for xn in range(64,104):
    rows=[y for y in range(51,65) if N[y,xn]>=0 and G[N[y,xn]]=="C"]   # vanaf rij 51: oogwit telt niet mee
    if rows: pts.append(nat2spr(xn,rows[0]))
px=np.array([p[0] for p in pts]); py=np.array([p[1] for p in pts])
# geen polynoom: de U is op deze schaal maar ±1 px diep; per spritekolom het gemiddelde van de modelpunten erin
kaak={c:int(round(py[np.abs(px-c)<=0.5].mean())) for c in range(int(np.ceil(px.min())),int(np.floor(px.max()))+1) if (np.abs(px-c)<=0.5).any()}
kj=[kaak[c] for c in sorted(kaak)]
lo,hi=int(np.ceil(px.min())),int(np.floor(px.max())); n=0
gl0,gl1=nat2spr(80,57)[0],nat2spr(85,57)[0]   # zwarte modelglimlach 'xxxx' rij 57
for c in range(lo,hi+1):
    if c not in kaak: continue
    yc=kaak[c]
    for y in range(yc-3,yc+3):
        v=I[y,c]
        if v==0: continue
        if y<yc-1 and MAT[v]=='C': I[y,c]=2; n+=1
        elif y>=yc and MAT[v]=='R' and any(MAT.get(I[yy,c],'')=='C' for yy in range(y+1,y+4)):
            I[y,c]=6; n+=1
    want=14 if gl0-0.5<=c<=gl1+0.5 else 4
    if I[yc-1,c]!=want and I[yc-1,c]!=0: I[yc-1,c]=want; n+=1
    if MAT[I[yc,c]]=='C' and I[yc,c]==7: pass
tel['kaaklijn + glimlach']=n
# d) buitenlijn
BODY,VOET=27,51
SEL={'R':3,'C':7,'B':9,'D':12,'K':14,'L':14}; DONKER={'R':(3,4),'C':(7,15),'B':(9,10),'D':(12,),'K':(13,),'L':(14,)}
LIJN={'R':14,'C':14,'B':10,'D':14,'K':14,'L':14}
I0=I.copy(); n=0
def leeg(y,x): return not(0<=y<64 and 0<=x<64) or I0[y,x]==0
for y in range(64):
    for x in range(64):
        v=I0[y,x]
        if v==0 or v in (10,14): continue
        m=MAT[v]
        if y<=BODY: ro=leeg(y,x+1) or leeg(y+1,x); lb=leeg(y,x-1) or leeg(y-1,x)
        else: ro=leeg(y,x+1) or (y>=VOET and leeg(y+1,x)); lb=leeg(y,x-1)
        if ro: I[y,x]=LIJN[m]; n+=1
        elif lb and v not in DONKER[m]: I[y,x]=SEL[m]; n+=1
tel['buitenlijn/selout']=n
# e) ogen
W,C2,R4,X,B1,B3=5,6,4,14,8,10
# grootte uit het model: oogbreedte ±11 natieve cellen = ±4,5 px, middens 6,3 px uit elkaar -> rechteroog 5x5,
# linkeroog (gedraaid, smaller in het model) 4x5; hoeken open = rond.
RECHTS=[".ooo.","oWWWo","oGPWo","oPBco",".ooo."]
LINKS=[".oo.","oWWo","oGPo","oPBo",".oo."]
KL={'o':R4,'W':W,'G':W,'P':X,'B':B3,'c':C2}
oog_vlak=np.zeros((64,64),bool); n=0
for (xn,yn),vorm in (((91,44.5),RECHTS),((75.5,44.5),LINKS)):
    cx,cy=nat2spr(xn,yn); h,w=len(vorm),len(vorm[0]); ox=int(round(cx-(w-1)/2)); oy=int(round(cy-(h-1)/2))
    for j,r in enumerate(vorm):
        for i,ch in enumerate(r):
            if ch=='.': continue
            if I[oy+j,ox+i]!=KL[ch]: n+=1
            I[oy+j,ox+i]=KL[ch]; oog_vlak[oy+j,ox+i]=True
    print('oog',xn,'midden',round(cx,1),round(cy,1),'linksboven',ox,oy)
tel['ogen']=n
# f) knieën
from scipy import ndimage
m=np.isin(N,[k for k,g in G.items() if g=='C']); m[:62]=False
lab,nc=ndimage.label(m,structure=np.ones((3,3))); n=0
KNIE=[".aa.","a12x","a23x",".xx."]
for c in range(1,nc+1):
    ys,xs=np.where(lab==c)
    if len(ys)<30 or ys.mean()<80: continue
    lum=np.mean([.299*P[N[y,x]][0]+.587*P[N[y,x]][1]+.114*P[N[y,x]][2] for y,x in zip(ys,xs)])
    kl={'a':7,'1':5,'2':6,'3':7,'x':14} if lum>160 else {'a':15,'1':7,'2':15,'3':15,'x':14}
    cx,cy=nat2spr(xs.mean(),ys.mean()); ox=int(round(cx-1.5)); oy=int(round(cy-1.5))
    for j,r in enumerate(KNIE):
        for i,ch in enumerate(r):
            if ch=='.': continue
            if I[oy+j,ox+i]!=kl[ch]: n+=1
            I[oy+j,ox+i]=kl[ch]; oog_vlak[oy+j,ox+i]=True
tel['knieën']=n
# g) ruis
I1=I.copy(); n=0
for y in range(1,63):
    for x in range(1,63):
        v=I1[y,x]
        if v in (0,10,14) or oog_vlak[y,x]: continue
        nb=[I1[y-1,x],I1[y+1,x],I1[y,x-1],I1[y,x+1]]
        if len(set(nb))==1 and nb[0] not in (0,v) and MAT[nb[0]]==MAT[v]: I[y,x]=nb[0]; n+=1
tel['ruis']=n
np.save('sprite_idx.npy',I); np.save('palet.npy',np.array(PAL))
from PIL import Image
im=Image.fromarray(I.astype('uint8'),'P'); flat=[c for p in PAL for c in p]; im.putpalette(flat+[0]*(768-len(flat)))
im.save('sprite.png',transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save('sprite_8x.png')
d=K0!=I
zones=[('ogen (rij 12-20, kol 18-34)',(slice(12,21),slice(18,35))),('lijf rest (rij 0-27)',(slice(0,28),slice(0,64))),('poten (rij 28-63)',(slice(28,64),slice(0,64)))]
taken=np.zeros((64,64),bool); out=['wijzigingen per stap: '+', '.join('%s %d'%kv for kv in tel.items())]
for nm,(a,b) in zones:
    z=np.zeros((64,64),bool); z[a,b]=True; z&=~taken; out.append('%s: %d px afwijkend van de kale reductie'%(nm,(d&z).sum())); taken|=z
out.append('totaal %d van %d figuurpixels; kleuren %d + transparant'%(d.sum(),(I>0).sum(),len(set(I[I>0].ravel()))))
out.append('rugkoepel-polynoom %s; kaakrij per kolom %s'%(np.round(kc,5).tolist(),kaak))
open('afwijking.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
