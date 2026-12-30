# ek2: kop als geheel uit het model (kopfit s=10.3, ox=235, oy=259), omtrek = modeldekking >= DREMPEL,
# tinten per pixel uit de modelhelderheid (mediaan per pixel, dichtstbijzijnde paletstap: <22->1, <47->2, <75->3, <120->4, rest 5), lijnen DC zoals ek1.
# Gebruik: python3 ek2.py <naam> <schaal k> [dy dx subpixel]   (k=1.0 modelmaat, 1.1 = kop 110 %, rond het oog)
import sys, json, numpy as np; from PIL import Image; from scipy import ndimage
naam=sys.argv[1]; k=float(sys.argv[2]); sdy=float(sys.argv[3]) if len(sys.argv)>3 else 0; sdx=float(sys.argv[4]) if len(sys.argv)>4 else 0
DREMPEL=0.5
r4=np.array(Image.open('../sprite_r4/sprite_r4b.png')); src=Image.open('ek1.png'); e1=np.array(src); pal=src.getpalette()
M=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
L=0.299*M[...,0]+0.587*M[...,1]+0.114*M[...,2]; fg=M.min(2)<225
oranje=fg&(M[...,0]>M[...,2]+40)&(L>60); zwart=fg&(L<22)&~oranje; blauw=fg&~oranje&~zwart
s0,ox,oy=10.3,235,259
OOG=[(22,19),(23,18),(23,19),(24,17),(24,18),(24,19)]
ey,ex=np.mean([p[0] for p in OOG])+.5, np.mean([p[1] for p in OOG])+.5      # oogmidden (spritecoord, pixelmidden)
mey,mex=oy+(ey-16)*s0, ox+(ex-10)*s0                                         # zelfde punt in het model
s=s0/k
def cel(y,x,sub=4):
    # spritepixel (y,x) -> modelvenster, rond het oog geschaald met k
    y0=mey+(y+sdy-ey)*s; x0=mex+(x+sdx-ex)*s
    ys=slice(int(round(y0)),int(round(y0+s))); xs=slice(int(round(x0)),int(round(x0+s)))
    return fg[ys,xs], blauw[ys,xs], zwart[ys,xs], oranje[ys,xs], L[ys,xs]
# --- kopzone: kader minus andere stukken (+1 px marge), nek/banden rechtsonder, en alle oranje (bevroren)
Y0,Y1,X0,X1=13,29,9,31
lab,n=ndimage.label(r4>0,structure=np.ones((3,3))); hoofdstuk=lab[20,18]
ander=(lab>0)&(lab!=hoofdstuk); ander_d=ndimage.binary_dilation(ander,structure=np.ones((3,3)))
ZONE=np.zeros((64,64),bool); ZONE[Y0:Y1,X0:X1]=True
ZONE&=~ander_d
TOP=int(__import__('os').environ.get('KOPTOP','13')); ZONE[:TOP]=False   # bovenste koprij (scherf erboven)
ZONE[24:,23:]=False; ZONE[23,29:]=False   # nek + banden blijven zoals ek1
OR={6,7,8}; BEVROREN=np.isin(e1,list(OR))  # oranje strepen + ogen: plek en tint bevroren
ZONE&=~BEVROREN
# --- nieuwe kopmaker
a=e1.copy()
cov=np.zeros((64,64)); tone=np.zeros((64,64),int)
for y in range(Y0,Y1):
    for x in range(X0,X1):
        f,b,z,o,l=cel(y,x); cov[y,x]=f.mean()
        ff=f&~o
        if ff.sum()>=3:
            m=np.median(l[ff])   # mediaan modelhelderheid; dichtstbijzijnde paletstap (lum 2=37, 3=58, 4=93, 5=146)
            tone[y,x]=1 if m<22 else 2 if m<47 else 3 if m<75 else 4 if m<120 else 5
        else: tone[y,x]=2
kop=ZONE&(cov>=DREMPEL)
# koepelboog: twijfelpixels (dekking 0,35-0,65) op de koeprand in/uit zetten zodat de rand een convexe boog wordt
# (stappen naar buiten, afnemend; geen 1-1-1-rechte stukken). Alleen pixels die het model op de rand half dekt.
def boogscore(K):
    sc=0; L=[];R=[]
    for y in range(TOP,22):
        xs=np.where(K[y,9:28])[0]
        if len(xs): L.append(-(xs.min()+9)); R.append(xs.max()+9)
    for E_ in (L,R):
        d=np.diff(E_)
        sc+=3*sum(d<0)+2*sum(d[i]>d[i-1] for i in range(1,len(d)))+sum(d[i]==d[i-1]==d[i-2]==1 for i in range(2,len(d)))
    return sc
if __import__('os').environ.get('ROND','1')=='1':
    twijfel=[(y,x) for y in range(TOP,22) for x in range(9,28) if ZONE[y,x] and 0.35<=cov[y,x]<0.65]
    best=boogscore(kop); verbeterd=True
    while verbeterd:
        verbeterd=False
        for p in twijfel:
            K=kop.copy(); K[p]=~K[p]; sc=boogscore(K)
            if sc<best: best,kop,verbeterd=sc,K,True
    BOOG=best
a[ZONE]=0; a[kop]=tone[kop]
# alleen het grootste aaneengesloten stuk van de kop in de zone houden (geen losse pixels)
# (de kop hangt via de nek aan het lijf: losse brokjes buiten dat stuk weg)
lab2,n2=ndimage.label(a>0,structure=np.ones((3,3)))
hoofd=lab2[20,18]
for i in range(1,n2+1):
    if i!=hoofd and ((lab2==i)&ZONE).any() and not ((lab2==i)&~ZONE).any(): a[(lab2==i)]=0
# --- DC-omlijning binnen de kopzone (zoals ek1)
def T(y,x): return not(0<=y<64 and 0<=x<64) or a[y,x]==0
G=ndimage.gaussian_filter((a>0).astype(float),1.2); GY,GX=np.gradient(G)
b=a.copy()
E={(y,x) for y in range(64) for x in range(64) if a[y,x] and any(T(y+dy,x+dx) for dy,dx in((-1,0),(1,0),(0,-1),(0,1)))}
for (y,x) in E:
    if not ZONE[y,x]: continue
    gn=np.hypot(GX[y,x],GY[y,x])+1e-9; nny=-GY[y,x]/gn
    if T(y+1,x) or T(y,x+1) or nny>0.35: b[y,x]=1; continue
    ny=sum(dy for dy in(-1,0,1) for dx in(-1,0,1) if (dy or dx) and T(y+dy,x+dx))
    nx=sum(dx for dy in(-1,0,1) for dx in(-1,0,1) if (dy or dx) and T(y+dy,x+dx))
    qy,qx=y-int(np.sign(ny)),x-int(np.sign(nx)); t=int(a[y,x])
    qok=a[qy,qx] in (2,3,4,5) and (qy,qx) not in E
    if qok and t>=4 and a[qy,qx]<t: b[qy,qx]=t
    b[y,x]=3 if (qok and b[qy,qx]>=4) else 2
a=b
# --- controle
ad=(r4>0)!=(a>0); buiten=ad&~ZONE
stukken=ndimage.label(a>0,structure=np.ones((3,3)))[1]
ogen=all(a[p]==e1[p] for p in OOG)
out=Image.fromarray(a.astype('uint8'),'P'); out.putpalette(pal); out.save(naam+'.png',transparency=0)
out.convert('RGBA').resize((512,512),Image.NEAREST).save(naam+'_8x.png')
d=(a!=e1)
info=dict(boogscore=int(BOOG) if 'BOOG' in dir() else None,k=k,sub=(sdy,sdx),alpha_buiten_kop=int(buiten.sum()),alpha_kop_vs_r4b=int((ad&ZONE).sum()),
          erbij=int(((r4==0)&(a>0)).sum()),weg=int(((r4>0)&(a==0)).sum()),stukken=int(stukken),ogen_gelijk=bool(ogen),
          oranje_gelijk=bool((np.isin(a,list(OR))==np.isin(e1,list(OR))).all() and (a[BEVROREN]==e1[BEVROREN]).all()),
          px_anders_dan_ek1=int(d.sum()),px_anders_dan_ek1_buiten_kop=int((d&~ZONE).sum()),kleuren=len(set(a[a>0].tolist())))
json.dump(info,open(naam+'_info.json','w'),indent=1); print(info)
if len(sys.argv)>5:
  for y in range(12,31): print('%2d '%y+''.join('.0123456789ABCDEF'[v+1] if v else '.' for v in a[y,6:34]))
