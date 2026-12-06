# r3 (Jordi op r2: "de hele vorm van het hoofd/lichaam klopt niet", "verhouding en vorm", "is niet rond genoeg").
# Eén UNIFORME schaal voor de hele figuur (smal2.py met oogzone x1,0: 0,677 breed / 0,685 hoog per 2x-cel = ±0,34 per
# natieve cel), dus geen zone-vervorming van kop/lijf meer.
#  1 LIJF + GEZICHT als één geheel uit het model (natieve rijen <= 77, kolommen 60-146):
#    - omtrek: per spritepixel het pixelmidden terug naar het natieve model; figuur als daar een figuurcel ligt
#      (puntbemonstering van de gladde modelomtrek op 1/3 px nauwkeurig = gelijkmatige trappen langs de echte curve);
#    - kleur: het natieve blok onder de spritepixel (±3x3 cellen): lijn als >= 3 lijncellen, anders de meest voorkomende
#      materiaalgroep en daarbinnen het meest voorkomende label (geen menging).
#  2 Buitenlijn (lijf 4 richtingen, poten links/rechts, voeten ook onder), knieën (ronde knobbels op de modelmiddens),
#    poten effen ingekleurd met één glanslijn, voetinkepingen, ruis: zoals r2/r3-eerste-poging.
#  3 Glimlachboog: rood/crème-grens als parabool door drie modelpunten (±2 px diep), lip in rood diep, geen zwart.
#  4 Ogen: ronde vormen op de modelmiddens, groter dan op modelschaal maar binnen de modelomtrek (linkeroog steekt uit
#    zoals in het model).
import numpy as np, sys, os
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from groepen import groepen
L=np.load('kaal_lab.npy'); P=np.load('natief_pal.npy'); G=groepen(P); N=np.load('natief2.npy')
s,sy,ex0,ex1,ey0,ey1,x0,y0,yoff,BOOST=np.load('afbeelding.npy'); x0,y0,yoff=int(x0),int(y0),int(yoff)
def n2s(xn,yn): return ((xn-1)/2-x0)*s, ((yn-1)/2-y0)*sy+yoff
def s2n(X,Y): return 2*(X/s+x0)+1, 2*((Y-yoff)/sy+y0)+1
PAL=[(152,208,160),(248,104,88),(224,56,56),(176,32,48),(112,24,40),(248,240,216),(216,200,168),(160,136,112),
 (144,108,76),(100,70,50),(58,40,32),(120,40,56),(80,24,36),(60,56,64),(24,16,24),(108,96,86)]
MAT={0:'.',1:'R',2:'R',3:'R',4:'R',5:'C',6:'C',7:'C',8:'B',9:'B',10:'B',11:'D',12:'D',13:'K',14:'L',15:'C'}
lum=lambda k: .299*P[k][0]+.587*P[k][1]+.114*P[k][2]
def tint(k):
    c=P[k]; l=lum(k); g=G[k]
    if g=='R': return 1 if l>=120 else 2 if l>=95 else 3 if l>=70 else 4
    if g=='C': return 5 if l>=225 else 6 if l>=170 else 7
    if g=='B': return 8 if l>=90 else 9
    if g=='D': return 11 if l>=50 else 12
    if g=='K': return 13
    return 10 if c[0]-c[2]>=12 else 14
I=np.zeros((64,64),int)
for y in range(64):
    for x in range(64):
        if L[y,x]>=0: I[y,x]=tint(L[y,x])
KAAL=I.copy(); tel={}
# ---- 1 lijf + gezicht uit het model
LIJF=np.zeros((64,64),bool); lijfmask=np.zeros((64,64),bool)
for y in range(64):
    for x in range(64):
        xn,yn=s2n(x,y)
        if not(yn<=77.5 and 59.5<=xn<=146.5): continue
        LIJF[y,x]=True
        c=N[int(round(yn)),int(round(xn))]
        if c<0: I[y,x]=0; continue
        lijfmask[y,x]=True
        xa,xb=s2n(x-0.5,y)[0],s2n(x+0.5,y)[0]; ya,yb=s2n(x,y-0.5)[1],s2n(x,y+0.5)[1]
        b=N[int(np.ceil(ya)):int(np.floor(yb))+1,int(np.ceil(xa)):int(np.floor(xb))+1].ravel(); b=b[b>=0]
        gg=[G[k] for k in b]
        if gg.count('L')>=3: kk=[k for k in b if G[k]=='L']
        else:
            rest=[k for k in b if G[k]!='L'] or list(b); g2=[G[k] for k in rest]
            best=max(set(g2),key=lambda q:(g2.count(q),-min(lum(k) for k in rest if G[k]==q))); kk=[k for k in rest if G[k]==best]
        I[y,x]=tint(max(set(kk),key=lambda k:(kk.count(k),-lum(k))))
tel['lijf+gezicht uit model']=int((I!=KAAL)[LIJF].sum())
# ---- 3 glimlachboog: de rood/crème-grens van het model gaat van linksboven (natief 66,51) via het laagste punt
#      (81;56,5) naar rechtsboven (104,50): ±2 px diep op deze maat. Parabool door die drie modelpunten; erboven rood,
#      eronder crème, de rode pixel direct boven de grens = lip (rood diep, zoals de dunne modellijn; geen zwart).
p3=[n2s(66,51),n2s(81,56.5),n2s(104,50)]
kj=np.polyfit([q[0] for q in p3],[q[1] for q in p3],2); n=0
for x in range(int(np.ceil(p3[0][0])),int(np.floor(p3[2][0]))+1):
    b=int(round(np.polyval(kj,x)+0.5))      # eerste crèmerij
    for y in range(b-4,b+3):
        v=I[y,x]
        if v==0 or not LIJF[y,x]: continue
        if y<b-1 and MAT[v]=='C': I[y,x]=2; n+=1
        elif y==b-1 and v!=4: I[y,x]=4; n+=1
        elif y>=b and MAT[v]=='R' and any(MAT[I[yy,x]]=='C' for yy in range(y+1,y+4)): I[y,x]=5 if y<b+2 else 6; n+=1
        elif y>=b and v in (10,14): I[y,x]=5; n+=1
tel['glimlachboog']=n
# ---- 2 buitenlijn
ys=np.where(lijfmask.any(1))[0]; BODY=int(ys.max()); VOET=48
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
tel['buitenlijn']=n
# ---- poten effen: rode/bordeaux runs onder het lijf
PR={3:[3,2,14],4:[3,1,2,14],5:[3,1,2,2,14]}; PD={3:[11,12,14],4:[11,11,12,14]}; n0=I.copy()
for y in range(BODY+1,57):
    x=0
    while x<64:
        if I[y,x]==0: x+=1; continue
        e=x
        while e<64 and I[y,e]: e+=1
        run=[MAT[v] for v in I[y,x:e]]; w=e-x; kern=[m for m in run if m!='L']
        if 'C' not in run and 'B' not in run and kern and w in PR:
            if kern.count('R')*2>len(kern): I[y,x:e]=PR[w]
            elif kern.count('D')*2>len(kern) and w in PD and 'K' not in run: I[y,x:e]=PD[w]
        x=e
tel['poten effen']=int((I!=n0).sum())
# ---- knieën
from scipy import ndimage
m=np.isin(N,[k for k,g in G.items() if g=='C']); m[:62]=False
lab,nc=ndimage.label(m,structure=np.ones((3,3))); n=0; vast=np.zeros((64,64),bool)
KNIE=[".aa.","a12x","a23x",".xx."]
for c in range(1,nc+1):
    yy,xx=np.where(lab==c)
    if len(yy)<30 or yy.mean()<80: continue
    l=np.mean([lum(N[a,b]) for a,b in zip(yy,xx)])
    kl={'a':7,'1':5,'2':6,'3':7,'x':14} if l>160 else {'a':15,'1':7,'2':15,'3':15,'x':14}
    cx,cy=n2s(xx.mean(),yy.mean()); ox=int(round(cx-1.5)); oy=int(round(cy-1.5))
    for j,r in enumerate(KNIE):
        for i,ch in enumerate(r):
            if ch=='.': continue
            if I[oy+j,ox+i]!=kl[ch]: n+=1
            I[oy+j,ox+i]=kl[ch]; vast[oy+j,ox+i]=True
tel['knieën']=n
# ---- voetinkepingen (model: 2x-rij 83 kol 11 en rij 80 kol 26) -> onderste voetpixel leeg, erboven aardelijn
n=0
for xn,yn in ((23,166),(53,160)):
    X,Y=n2s(xn,yn); X=int(round(X)); col=np.where(I[:,X]>0)[0]; yb=col.max()
    I[yb,X]=0; I[yb-1,X]=10; n+=2
tel['voetinkepingen']=n
# ---- ogen
o,c,W,G_,Pp,Ir=4,6,5,5,14,8
# modelogen in spriteruimte: links x 21-25, rechts x 26-30, y 16-19,5 (±5x5 met lijn); lip op y 21.
# Iets groter (rechts 6 breed), 5 hoog zodat er tussen oog en lip één rij rood blijft zoals in het model.
RECHTS=[".oooo.","ocWWco","oIGPWo","oIPPco",".oooo."]
LINKS=[".ooo.","ocWco","oGPWo","oPPco",".ooo."]
KL={'o':o,'c':c,'W':W,'G':G_,'P':Pp,'I':Ir}; n=0
for (xn,yn),vorm in (((91,44.5),RECHTS),((75.5,44.5),LINKS)):
    cx,cy=n2s(xn,yn); h,w=len(vorm),len(vorm[0]); ox=int(round(cx-(w-1)/2)); oy=15   # rij 15-19: modeloog 16-19,5, lip op 21
    print('oog',xn,'linksboven',ox,oy)
    for j,r in enumerate(vorm):
        for i,ch in enumerate(r):
            if ch=='.': continue
            if I[oy+j,ox+i]!=KL[ch]: n+=1
            I[oy+j,ox+i]=KL[ch]; vast[oy+j,ox+i]=True
tel['ogen']=n
# ---- ruis
I1=I.copy(); n=0
for y in range(1,63):
    for x in range(1,63):
        v=I1[y,x]
        if v in (0,10,14) or vast[y,x]: continue
        nb=[I1[y-1,x],I1[y+1,x],I1[y,x-1],I1[y,x+1]]
        if len(set(nb))==1 and nb[0] not in (0,v) and MAT[nb[0]]==MAT[v]: I[y,x]=nb[0]; n+=1
tel['ruis']=n
np.save('sprite_idx.npy',I); np.save('lijfmask.npy',lijfmask|((I>0)&LIJF)); np.save('palet.npy',np.array(PAL))
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p in PAL for v in p]; im.putpalette(flat+[0]*(768-len(flat)))
im.save('sprite.png',transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save('sprite_8x.png')
d=I!=KAAL; LF=LIJF.copy()
out=['stappen (px): '+', '.join('%s %d'%kv for kv in tel.items()),
 'afwijkend van de kale uniforme reductie: lijfzone %d, poten/voeten %d, totaal %d van %d'%((d&LF).sum(),(d&~LF).sum(),d.sum(),(I>0).sum()),
 'kleuren %d + transparant'%len(set(I[I>0].ravel()))]
ys,xs=np.where(lijfmask); out.append('lijf (zonder poten): breedte %d, hoogte %d px'%(xs.max()-xs.min()+1,ys.max()-ys.min()+1))
open('afwijking.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
