# r9 = r8 met nieuwe onderpoten (rij >= 37): smal onder de knie, naar onderen breder uitlopend (stammetje/laars),
# randen uit de modelmeting + uitloop, als schone pixelranden; rood/aarde-grens en vlekken uit het model (per pixel
# gesampled op dezelfde relatieve plek in de modelpoot); L3 schuin naar links-onder; voeten gespreid (r8-vorm).
# Rij <= 36 (kop, lijf, ogen, bovenpoten, knieen) blijft 0 px gewijzigd.
import numpy as np, os, sys
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
R8=np.load(os.path.join(D,'r8_idx.npy')); I=R8.copy()
PAL=[tuple(int(v) for v in p) for p in np.load(os.path.join(D,'../r3/palet.npy'))]
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB')).astype(int)
FIGM=A.min(2)<200
PA=np.array(PAL[1:],int)
I[37:]=0
# ---- modelranden per poot per rij (sprite-coord, pixel X beslaat [X,X+1))
def modelrand(Y,xc):
    px,py=s2m(0,Y-0.5+0.5); py=int(py)
    if py>=1024: return None
    row=FIGM[py]; runs=[];s=None
    for x in range(1025):
        v=x<1024 and row[x]
        if v and s is None: s=x
        if not v and s is not None:
            if x-s>8: runs.append((m2s(s,py)[0]+0.5,m2s(x,py)[0]+0.5))
            s=None
    best=None
    for a,b in runs:
        if a-1<=xc<=b+1: best=(a,b)
    return best
def groep(Y,X,L,R,ML,MR):
    # sample de modelpoot op dezelfde relatieve plek; geeft (groep, lum)
    t={};lum=[]
    for j in range(5):
        for i in range(5):
            u=(X+(i+.5)/5-L)/(R-L); yy=Y+(j+.5)/5
            xm=ML+u*(MR-ML)
            px,py=s2m(xm-0.5,yy-0.5); px,py=int(px),int(py)
            if not(0<=px<1024 and 0<=py<1024) or not FIGM[py,px]: continue
            c=A[py,px]; k=1+((PA-c)**2).sum(1).argmin()
            g='R' if k in (1,2,3,4) else 'A' if k in (7,8,9,10,16) else 'B' if k in (11,12) else 'K' if k==13 else 'Z'
            t[g]=t.get(g,0)+1; lum.append(c.mean())
    return t,(np.mean(lum) if lum else 0)
# ---- poten: (naam, midden rij 37, voetrij yb, midden bij yb (model), breedte onder, P, k, aandeel uitloop binnenkant)
# Uitloop vooral aan de buitenkant (zoals in het model: L1 loopt links uit, L4/L6 rechts); midden = modelhelling.
POTEN=[('L1',10.5,56,6.0,5.5,1.3,0,0),('L2',18.5,55,15.6,5.5,1.3,0,0),('L3',25.5,55,21.6,4.4,1.0,0,0),
       ('L4',40.5,59,43.5,5.0,1.3,0,0),('L5',47.5,55,50.0,4.6,1.0,-.4,0),('L6',53.5,56,58.3,5.5,1.3,0,0)]
VER={'L3','L5'}
G={};LU={};RAND={};LEG={}
for nm,c0,yb,c1,w1,P,k,fi in POTEN:
    rij=[]; s_=np.sign(c1-c0)
    for y in range(37,yb+1):
        t=(y-37)/(yb-37); dw=(w1-3)*t**P; c=c0+(c1-c0)*(t+k*t*(1-t))
        din,dout=dw*fi,dw*(1-fi)
        L,R=(c-1.5-din,c+1.5+dout) if s_>0 else (c-1.5-dout,c+1.5+din)
        l=int(np.ceil(L-0.5)); r=int(np.floor(R-0.5))
        rij.append((y,l,r-l+1))
        mr=modelrand(y,c if nm!='L3' else 25)
        if mr is None: mr=(L,R)
        for x in range(l,r+1):
            G[(y,x)],LU[(y,x)]=groep(y,x,L,R,*mr); LEG[(y,x)]=nm
    RAND[nm]=rij
# ---- groep per pixel: rood (R/B) of aarde (A/K). Overgangsrij per poot uit het model (eerste rij waar de
# binnenpixels meest aarde zijn); in de rij erboven en die rij zelf per pixel uit het model (rafelige grens),
# daarboven alles rood, daaronder alles aarde. Randpixels volgen hun buur.
def fa(t):
    a=t.get('A',0)+t.get('K',0); r=t.get('R',0)+t.get('B',0); return a/(a+r) if a+r else 0
GR={}; YT={}
for nm in RAND:
    fr={}
    for y,l,w in RAND[nm]:
        inn=[fa(G[(y,x)]) for x in range(l+1,l+w-1)]; fr[y]=np.mean(inn)
    yt=min(y for y in fr if fr[y]>=0.5 and np.mean([fr[yy] for yy in range(y,min(y+3,max(fr)+1))])>=0.6)
    YT[nm]=yt
    print(nm,'overgang rij',yt,' '.join('%d:%.2f'%(y,fr[y]) for y in sorted(fr) if yt-3<=y<=yt+2))
    for y,l,w in RAND[nm]:
        xs=list(range(l,l+w))
        for x in xs:
            if y<yt-1: GR[(y,x)]=False
            elif y>yt: GR[(y,x)]=True
            else: GR[(y,x)]=fa(G[(y,x)])>=0.5
        # rij yt-1 minstens 1 rood binnen, rij yt minstens de helft aarde; randen volgen buur
        if y==yt-1 and all(GR[(y,x)] for x in xs[1:-1]): GR[(y,xs[1])]=False
        if y==yt and sum(GR[(y,x)] for x in xs)<len(xs)/2:
            for x in xs[len(xs)//2:]: GR[(y,x)]=True
        GR[(y,xs[0])]=GR[(y,xs[1])]; GR[(y,xs[-1])]=GR[(y,xs[-2])]
        # rafelig als het model hier een rechte grens geeft: rood loopt links 1 rij door, aarde begint rechts 1 rij eerder
        if y==yt and all(GR[(y,x)] for x in xs): GR[(y,xs[0])]=False
        if y==yt-1 and not any(GR[(y,x)] for x in xs): GR[(y,xs[-2])]=True; GR[(y,xs[-1])]=True
TINT={('F','R'):{3:[3,2,14],4:[3,1,2,14],5:[3,1,2,2,14],6:[3,1,1,2,2,14],7:[3,1,1,2,2,2,14]},
      ('F','A'):{3:[9,8,10],4:[9,8,9,10],5:[9,8,8,9,10],6:[9,8,8,9,9,10],7:[9,8,8,8,9,9,10]},
      ('V','R'):{3:[11,12,14],4:[11,11,12,14],5:[11,11,12,12,14],6:[11,11,11,12,12,14]},
      ('V','A'):{3:[13,13,14],4:[13,13,13,14],5:[13,13,13,13,14],6:[13,13,13,13,13,14]}}
for nm in RAND:
    for y,l,w in RAND[nm]:
        for i,x in enumerate(range(l,l+w)):
            g='A' if GR[(y,x)] else 'R'
            I[y,x]=TINT[('V' if nm in VER else 'F',g)][w][i]
# ---- vlekken in de aarde (voorpoten): binnenpixels donkerder dan het pootgemiddelde in het model -> 9, lichter -> 8
for nm in RAND:
    if nm in VER: continue
    ps=[(y,x) for (y,x) in GR if LEG[(y,x)]==nm and GR[(y,x)] and I[y,x] in (8,9)]
    if not ps: continue
    m=np.median([LU[p] for p in ps])
    V={}
    for (y,x) in ps:
        l=[r for r in RAND[nm] if r[0]==y][0]
        if x==l[1]: continue
        V[(y,x)]=9 if LU[(y,x)]<m-8 else 8 if LU[(y,x)]>m+8 else I[y,x]
    for p,v in V.items():
        y,x=p
        same=[q for q in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)) if V.get(q)==v]
        if v!=I[y,x] and not same: continue
        I[y,x]=v
# ---- voeten (vorm van r8: verbreding, volle breedte, twee teentjes met inkeping, teenpunten), op de bredere onderpoot
LAB=np.full((64,64),'',object)
for (y,x),nm in LEG.items(): LAB[y,x]=nm
def voet(yb,l,w,sL,sR,donker,nm,xmin=0,xmax=63):
    m=l+(w-1)//2
    rij={yb+1:[(l-1,l+w)],
         yb+2:[(l-1-(sL+1)//2,l+w+(sR+1)//2)],
         yb+3:[(l-sL,m-1),(m+2,l+w-1+sR)],
         yb+4:[(l-sL-1,l-sL),(l+w+sR-2,l+w+sR)]}
    M=np.zeros((64,64),bool)
    for y,segs in rij.items():
        if y>63: continue
        for a,b in segs: M[y,max(a,0):min(b,63)+1]=True
    M[:,:xmin]=False; M[:,xmax+1:]=False
    lijn,sel,vul,glans=(14,13,13,13) if donker else (10,9,9,8)
    for y in range(yb+1,64):
        for x in range(64):
            if not M[y,x]: continue
            onder=y==63 or not M[y+1,x]; rechts=x==63 or not M[y,x+1]; links=x==0 or not M[y,x-1]
            LAB[y,x]=nm
            if onder or rechts: I[y,x]=lijn
            elif links: I[y,x]=sel
            else: I[y,x]=glans if (x>0 and M[y,x-1] and (x<2 or not M[y,x-2])) else vul
    return M
def voet_ver(yb,l,w,nm,sL=1,sR=1):
    # verre voet: kleiner laarsje, 3 rijen (verbreding, volle breedte, twee teentjes met inkeping), antraciet
    m=l+(w-1)//2
    M=np.zeros((64,64),bool)
    M[yb+1,l-(sL+1)//2:l+w+(sR+1)//2]=True; M[yb+2,l-sL:l+w+sR]=True; M[yb+3,l-sL:m]=True; M[yb+3,m+2:l+w+sR]=True
    for y in range(yb+1,yb+4):
        for x in range(64):
            if not M[y,x]: continue
            LAB[y,x]=nm
            onder=not M[y+1,x]; rechts=not M[y,x+1]; links=not M[y,x-1]
            I[y,x]=14 if (onder or rechts) else 13
VOET={'L1':(2,0),'L2':(1,1),'L3':(0,2),'L4':(1,2),'L5':(1,1),'L6':(1,2)}
for nm in sorted(RAND,key=lambda n:n not in VER):
    y,l,w=RAND[nm][-1]; sL,sR=VOET[nm]
    if nm in VER: voet_ver(y,l,w,nm,sL,sR)
    else: voet(y,l,w,sL,sR,False,nm)
# ---- 1 px lucht: verre poot (L3, L5) wijkt voor de voorpoten; daarna lijn rechts/onder opnieuw
VOOR={'L1','L2','L4','L6'}
for it in range(2):
    weg=[]
    for y in range(37,64):
        for x in range(64):
            if LAB[y,x] in VER and I[y,x]:
                for dy in (-1,0,1):
                    for dx in (-1,0,1):
                        yy,xx=y+dy,x+dx
                        if 0<=yy<64 and 0<=xx<64 and LAB[yy,xx] in VOOR and I[yy,xx]: weg.append((y,x))
    for y,x in weg: I[y,x]=0; LAB[y,x]=''
YB={nm:RAND[nm][-1][0] for nm in RAND}
for y in range(37,64):
    for x in range(64):
        nm=LAB[y,x]
        if nm in VER and I[y,x]:
            if x==63 or not I[y,x+1] or (y>YB[nm] and (y==63 or not I[y+1,x])): I[y,x]=14
# controle: raken voorpoten elkaar?
for y in range(37,64):
    for x in range(63):
        for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
            yy,xx=y+dy,x+dx
            if yy<64 and 0<=xx<64 and LAB[y,x] and LAB[yy,xx] and LAB[y,x]!=LAB[yy,xx] and I[y,x] and I[yy,xx]:
                print('RAAKT',LAB[y,x],LAB[yy,xx],y,x)
def runs(e):
    out=[];r=1
    for i in range(1,len(e)):
        if e[i]==e[i-1]: r+=1
        else: out.append(r); r=1
    out.append(r); return out
for nm in RAND:
    print('randen',nm,'links',runs([l for y,l,w in RAND[nm]]),'rechts',runs([l+w-1 for y,l,w in RAND[nm]]))
np.save(os.path.join(D,'sprite_idx.npy'),I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p_ in PAL for v in p_]; im.putpalette(flat+[0]*(768-len(flat)))
im.save(os.path.join(D,'sprite.png'),transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save(os.path.join(D,'sprite_8x.png'))
d=I!=R8; print('t.o.v. r8: rij<=36 %d (moet 0), rij>=37 %d, kleuren %d'%(d[:37].sum(),d[37:].sum(),len(set(I[I>0].ravel()))))
for y in range(34,64): print('%2d '%y+''.join('%x'%I[y,x] if I[y,x] else '.' for x in range(64)))
