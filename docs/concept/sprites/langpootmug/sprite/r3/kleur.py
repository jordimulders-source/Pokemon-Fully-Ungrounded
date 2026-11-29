# r3: alleen kleur/schaduw/volume/belijning binnen het bevroren r2-silhouet.
# Vlaktint = modelhelderheid (vlaklum.npy, uit het natieve raster) + vormterm uit het bevroren silhouet per groep
# (koepel: h = sqrt(afstand tot de groepsrand), licht linksboven) -> per groep in de ramp gezet.
import numpy as np; from PIL import Image
from scipy import ndimage as nd
R=np.array(Image.open('../r2/langpootmug.png')); G=np.load('groepen.npy'); V=np.load('vlaklum.npy')
PAL=[(255,255,255),(20,14,18),(116,104,104),(248,248,240),(240,204,96),(200,72,56),
     (250,238,214),(228,202,168),(190,156,126),(128,94,82),   # 6 H0 7 H1 8 H2 9 H3 (kop/achterlijf, warm->koel)
     (208,200,188),(166,156,148),                              # 10 W1 11 W2 (vleugel; W3 = 2)
     (204,152,100),(152,100,62),(100,62,44),(56,34,36)]        # 12 B1 13 B2 14 B3 15 B4 (borst/poten)
H0,H1,H2,H3,W1,W2,W3,B1,B2,B3,B4,ZW=6,7,8,9,10,11,2,12,13,14,15,1
O=np.zeros_like(R)
fill=R>0
# groepen voor lijnpixels zonder eigen groep ('?') = meest voorkomende buurgroep
G2=G.copy()
for y,x in zip(*np.where((G=='?'))):
    nb=[G[y+dy,x+dx] for dy in(-1,0,1) for dx in(-1,0,1) if G[y+dy,x+dx] not in '.?']
    G2[y,x]=max(set(nb),key=nb.count) if nb else 'P'
G=G2
def vorm(g):
    m=(G==g); d=nd.distance_transform_edt(m); h=nd.gaussian_filter(np.sqrt(d),0.8)
    gy,gx=np.gradient(h); return (gx+gy)*m, m
def z(a,m):
    v=a[m]; lo,hi=np.percentile(v,[8,92]); return np.clip((a-lo)/(hi-lo+1e-6),0,1)
DARKLINE={'K':H3,'S':H3,'A':H3,'V':W3,'W':W3,'B':B4,'P':B4,'Q':ZW}
SELOUT={'K':H3,'S':H3,'A':H3,'V':W3,'W':W3,'B':B3,'P':B3,'Q':B3}
RAMP={'K':[H2,H1,H0],'S':[H2,H1],'A':[H3,H2,H1],'V':[W2,W1],'W':[W3,W2,W1],'B':[B3,B2,B1]}
DREMPEL={'K':[0.30,0.78],'S':[0.45],'A':[0.22,0.62],'V':[0.42],'W':[0.30,0.80],'B':[0.30,0.70]}
WM={'K':0.45,'S':0.6,'A':0.55,'V':0.55,'W':0.5,'B':0.6}   # aandeel model in de score
score=np.zeros((64,64))
for g in RAMP:
    f,m=vorm(g); mm=m&(V>0)
    s=WM[g]*z(V,mm)+(1-WM[g])*z(f,m)
    score[m]=s[m]
np.save('score.npy',score)
log=[]
for y in range(64):
  for x in range(64):
    r=R[y,x]; g=G[y,x]
    if r==0: continue
    if g in 'OF': O[y,x]=r; continue
    if r==1:
        tr=lambda dy,dx: R[y+dy,x+dx]==0
        if tr(0,1) or tr(1,0) or tr(1,1): O[y,x]=ZW               # schaduwkant buitenlijn
        elif tr(0,-1) or tr(-1,0) or tr(-1,-1) or tr(-1,1) or tr(1,-1): O[y,x]=SELOUT[g]   # lichtkant: gekleurde selout
        elif any(G[y+dy,x+dx]=='Q' for dy,dx in((0,-1),(0,1),(1,0),(-1,0))): O[y,x]=ZW
        else: O[y,x]=DARKLINE[g]                                  # binnenlijn: donkere eigen tint
        continue
    if g=='A': O[y,x]={13:H1,14:H1,9:H2,12:H2,8:H2,10:H3,7:H3,6:H3}[r]; continue
    if g=='P': O[y,x]={6:B4,7:B3,8:B2,9:B1}[r]; continue
    if g=='Q': O[y,x]={15:B4,10:B3,14:B3}.get(r,B4); continue
    # oude lijntinten binnen een vlak (aders, segmentranden, kopcontour) blijven lijn
    if g=='W' and r==10: O[y,x]=W2; continue   # verre vleugel: r2-donker = vlak W2 (aders = 7/6/15)
    if g in 'VW' and r in (10,6,7,15): O[y,x]=W3; continue
    if g in 'KSA' and r in (10,6,7): O[y,x]=H3; continue
    if g=='B' and r==6: O[y,x]=B4; continue
    s=score[y,x]; ramp=RAMP[g]; k=sum(s>t for t in DREMPEL[g]); O[y,x]=ramp[k]
np.save('stap1.npy',O)
