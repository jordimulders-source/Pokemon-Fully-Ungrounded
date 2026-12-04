# Stap 4: sprite opbouwen. Onderlaag = kaal_idx.npy (2x-reductie + schrappen, palet). Daarop alleen:
#  (a) poten: assen per natieve rij uit het model (poten.json) -> sprite, 2 px breed (as = vulkleur, rechts/onder = lijn),
#      knieen op de natieve plekken waar de modelpoot breder is; verre poten (C, E) donker, nabije (A, B, D, F) bruin.
#  (b) gerichte pixelreparaties per zone (lijsten hieronder), elk tegen het model gemeten.
# Alles wordt gelogd: aantal pixels dat per zone afwijkt van de kale reductie.
import numpy as np, json
from kaart import n2s
from palet import *
K,Z,Wt,Y,R,B1,B2,B3,B4,T1,T2,T3,T4,T5,E=range(1,16)
kaal=np.load('kaal_idx.npy'); S=kaal.copy()
N=np.load('natief.npy'); P=json.load(open('poten.json'))
def lijn(a,b):
    (y0,x0),(y1,x1)=a,b; pts=[]; dy,dx=abs(y1-y0),abs(x1-x0); sy=1 if y1>y0 else -1; sx=1 if x1>x0 else -1; e=dx-dy; y,x=y0,x0
    while True:
        pts.append((y,x))
        if (y,x)==(y1,x1): break
        e2=2*e
        if e2>-dy: e-=dy; x+=sx
        if e2<dx: e+=dx; y+=sy
    return pts
# (a) poten
pootmask=np.zeros((64,64),bool)
# natieve poot-cellen: elke spritepixel waarvan het blok alleen poot of achtergrond bevat (rij >= 63) wordt eerst leeg
from poten import runs
pootcel=set()
for k,pts in P.items():
    for r,c,w in pts:
        for s,e in runs(r):
            if s<=c<=e:
                for cc in range(s,e+1): pootcel.add((r,cc))
from kaart import s2n
leeg=0
for y in range(64):
    for x in range(64):
        if S[y,x]==0: continue
        cel=[(r,c) for r,c in s2n(y,x) if 0<=r<N.shape[0] and 0<=c<N.shape[1] and N[r,c]>=0]
        if cel and all(rc in pootcel for rc in cel): S[y,x]=0; leeg+=1
VER={'C','E'}
volg=['C','E','A','B','D','F']
for k in volg:
    pts=P[k]; sp=[tuple(int(v) for v in n2s(r,int(round(c)))) for r,c,w in pts]
    pad=[]
    for a,b in zip(sp,sp[1:]):
        for p in lijn(a,b):
            if not pad or pad[-1]!=p: pad.append(p)
    vul,rand=(E,K) if k in VER else (B3,B1)
    for n,(y,x) in enumerate(pad):
        a=pad[max(n-2,0)]; b=pad[min(n+2,len(pad)-1)]
        horiz=abs(b[1]-a[1])>abs(b[0]-a[0])
        S[y,x]=vul
        oy,ox=(y+1,x) if horiz else (y,x+1)
        if S[oy,ox] in (0,) or k not in VER or True: 
            if not (S[oy,ox] in (B3,B4) and k in VER): S[oy,ox]=rand
    # knieen: natieve rijen waar de poot >=5 breed is (buiten de aanzet bovenaan)
    kn=[(r,c) for r,c,w in pts if w>=5 and r>=66]
    groepen=[]
    for r,c in kn:
        if groepen and r-groepen[-1][-1][0]<=1: groepen[-1].append((r,c))
        else: groepen.append([(r,c)])
    for g in groepen:
        r,c=g[len(g)//2]; y,x=n2s(r,int(round(c)))
        if k in VER:
            S[y,x-1]=E; S[y,x]=E; S[y,x+1]=K; S[y-1,x]=E; S[y+1,x]=K
        else:
            S[y,x-1]=B4; S[y,x]=B3; S[y,x+1]=B1; S[y-1,x]=B4; S[y-1,x-1]=B2 if S[y-1,x-1]==0 else S[y-1,x-1]; S[y+1,x]=B2; S[y+1,x-1]=B2
np.save('stap_poten.npy',S)
def diff(a,b,zone=None):
    m=a!=b
    if zone: y0,y1,x0,x1=zone; mm=np.zeros_like(m); mm[y0:y1,x0:x1]=True; m&=mm
    return int(m.sum())
if __name__=='__main__':
    print('poten: leeggemaakt',leeg,'afwijkend t.o.v. kaal',diff(S,kaal))
    png(S,'probeer.png'); rgb(S,10).save('/tmp/claude-0/-home-user-Pokemon-Fully-Ungrounded/cea3d59c-b2a1-5b08-a53b-5014ac7a2ed5/scratchpad/b.png')

# (b) reparaties per zone. Elke zone: (naam, lijst van (y,x,index)) of een functie. Teller per zone t.o.v. de kale reductie.
LOG={}
def zet(zone,y,x,v):
    if S[y,x]!=v:
        S[y,x]=v; LOG.setdefault(zone,set()).add((y,x))
def blok(zone,y0,x0,rijen):
    for j,r in enumerate(rijen):
        for i,c in enumerate(r):
            if c!=' ': zet(zone,y0+j,x0+i,'.KZWYRbcdeT2345E'.index(c))
OOG_NABIJ=(31,37,20,25); OOG_VER=(32,37,14,17)
def in_box(y,x,b): return b[0]<=y<b[1] and b[2]<=x<b[3]
# zwartgrijs (model 35,33,30) alleen in de ogen; elders (vals oog, monddonker, verre poten) zwart
for y,x in zip(*np.where(S==Z)):
    if not(in_box(y,x,OOG_NABIJ) or in_box(y,x,OOG_VER)): zet('zwartgrijs->zwart',y,x,K)
# nabij oog: modelvorm (rand, iris, reflectieband onderaan uit het model); pupil 2x2 naar de kijkrichting (links),
# witte pixel in de onderhoek van de pupil (SPRITE_KERN). De glans linksboven van het model vervalt (regel Jordi).
blok('oog nabij',32,20,['KZZZK',
                        'KKKZK',
                        'KKWZK',
                        'KZZZK'])
# ver oog: rand rondom, iris boven, pupil, witte pixel onderaan in de pupil
blok('oog ver',32,14,['.KK',
                      'KZK',
                      'KKK',
                      'KWK',
                      '.KK'])
# handjes/mond: gat in de lus is achtergrond in het model (bijna-wit label); vleugeltinten (label 6 = 108,84,67) in de
# handjes horen bij de bruine ramp
zet('handjes',40,17,0)
for y in range(37,46):
    for x in range(13,26):
        v=S[y,x]
        if v in (T1,T2): zet('handjes',y,x,B2 if v==T1 else B3)
        if v==E and x<26: zet('handjes',y,x,B1)
np.save('stap_b.npy',S)
if __name__=='__main__':
    for k,v in LOG.items(): print(k,len(v))
    print('totaal afwijkend t.o.v. kaal',diff(S,kaal))
    png(S,'probeer.png')
# vals oog: binnen de zwarte amandel het geel/rood/zwart uit de 2x-reductie van alleen die zone in fase (0,1) (valsoog.py:
# van de vier fases houdt deze de amandelvorm van het model: gele ring links/onder, rode binnenlijn, zwarte pupil).
# In de sprite is in deze zone 1 rij (natief 11-12) en 1 kolom (natief 56-57) geschrapt; dezelfde rij/kolom (alleen zwart)
# gaat uit de uitsnede, daarna op de bounding box van de amandel gelegd. Alleen pixels die in beide amandels liggen.
from scipy import ndimage
def alm(A):
    m=np.isin(A,[K,Y,R]); lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); return lab==(np.argmax(sz)+1)
VO=np.load('valsoog_01.npy'); VO=np.delete(np.delete(VO,0,0),1,1)
mv=alm(VO); vy,vx=np.where(mv)
sub=S[14:36,30:56]; ms=alm(sub); sy,sx=np.where(ms)
oy=sy.min()+14-vy.min(); ox=sx.min()+30-vx.min()
for j,i in zip(vy,vx):
    y,x=j+oy,i+ox
    if ms[y-14,x-30]: zet('vals oog',y,x,VO[j,i])
# vleugeladers: in de reductie vielen de 1-px modeladers uiteen in streepjes. Zelfde lijnregel als voor de zwarte lijn
# (Hanan Pacha): een spritepixel in het vleugelvlak wordt ader (T1) als zijn 2x2-blok >= 2 aderpixels heeft, of 1 aderpixel
# waarvan de ader buiten het blok aan twee kanten doorloopt. Alleen toevoegen op vlakpixels (T2-T5); lijnen/vals oog blijven.
from kaart import s2n
ADER={6,22}
for y in range(16,41):
    for x in range(10,56):
        if S[y,x] not in (T2,T3,T4,T5): continue
        if not((y<=31 and x<=20) or x>=26): continue
        cel=[(r,c) for r,c in s2n(y,x) if 0<=r<N.shape[0] and 0<=c<N.shape[1]]
        adr=[(r,c) for r,c in cel if N[r,c] in ADER]
        if len(adr)>=2: zet('vleugeladers',y,x,T1); continue
        if len(adr)==1:
            r0,c0=adr[0]; blokset=set(cel)
            buiten=[(r0+a,c0+b) for a in (-1,0,1) for b in (-1,0,1) if (a or b) and (r0+a,c0+b) not in blokset
                    and 0<=r0+a<N.shape[0] and 0<=c0+b<N.shape[1] and N[r0+a,c0+b] in ADER]
            if any(abs(p[0]-q[0])>1 or abs(p[1]-q[1])>1 for p in buiten for q in buiten): zet('vleugeladers',y,x,T1)
# ontkorrelen vleugelvlak (Krassault-regel): tintclusters < 3 px (4-buren) van T2-T5 nemen de meest voorkomende vlaktint
# van hun buren aan (binnen T2-T5). Aders (T1), lijnen, vals oog en rand blijven bevroren. Twee rondes.
def wingzone(y,x): return 16<=y<41 and ((y<=31 and x<=20) or x>=26)
for ronde in range(2):
    m=np.isin(S,[T2,T3,T4,T5])
    for t in (T2,T3,T4,T5):
        lab,n=ndimage.label(S==t)
        for c in range(1,n+1):
            ys,xs=np.where(lab==c)
            if len(ys)>=3 or not all(wingzone(y,x) for y,x in zip(ys,xs)): continue
            bur=[S[y+a,x+b] for y,x in zip(ys,xs) for a,b in ((0,1),(1,0),(0,-1),(-1,0)) if S[y+a,x+b] in (T2,T3,T4,T5) and S[y+a,x+b]!=t]
            if not bur: continue
            nieuw=max(set(bur),key=bur.count)
            for y,x in zip(ys,xs): zet('ontkorrelen vleugel',y,x,nieuw)
# buitenlijn: lichte tinten op de buitenrand (verloren modelomlijning bij de reductie). Lichtkant (achtergrond boven/links)
# -> gekleurde selout in de donkerste eigen tint (T1 voor vleugel/kop/antenne, B2 voor bruin); schaduwkant (alleen
# achtergrond rechts/onder) -> zwart. Poten (2 px, vulkleur hoort aan de rand) en geel/rood blijven.
pad=np.pad(S,1)
for y in range(64):
    for x in range(64):
        v=S[y,x]
        if v not in (T2,T3,T4,T5,B4): continue
        if y>=43 and x<36: continue
        op=pad[y,x+1]==0 or pad[y+1,x]==0  # boven of links leeg
        neer=pad[y+2,x+1]==0 or pad[y+1,x+2]==0
        if op: zet('buitenlijn',y,x,T1 if v in (T2,T3,T4,T5) else B2)
        elif neer: zet('buitenlijn',y,x,K)
# (binnenlijnen naar donkere vlaktint geprobeerd en teruggedraaid: de handjes en de kin versmolten tot een bruine klont;
#  het model scheidt ze met zwarte lijnen. Punt voor de eindkeuring.)
np.save('stap_c.npy',S)
if __name__=='__main__':
    print('vals oog',len(LOG.get('vals oog',())),'verschuiving',oy,ox,'buitenlijn',len(LOG.get('buitenlijn',())),'aders',len(LOG.get('vleugeladers',())),'ontkorrel',len(LOG.get('ontkorrelen vleugel',())))
    png(S,'probeer.png')

# (c) plaatsing: Gen 3-vliegende insecten staan niet op de onderrand (Ninjask y15-53, Beautifly 8-54, Ledyba 11-51):
# hele figuur 9 rijen omhoog -> y 7-54 (48 hoog), x 10-53 (44 breed). Verschuiving telt niet als afwijking.
SCHUIF=9
def schuif(A): B=np.zeros_like(A); B[:64-SCHUIF]=A[SCHUIF:]; return B
F=schuif(S); np.save('sprite.npy',F)
png(F,'langpootmug.png')
open('normal.pal','w').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in PAL))
# variant B (alleen ter keuze): ogen zoals de kale reductie (glans linksboven uit het model, geen aparte pupil)
VB=S.copy()
for (y,x) in LOG.get('oog nabij',set())|LOG.get('oog ver',set()): VB[y,x]=kaal[y,x] if kaal[y,x]!=Z or True else K
png(schuif(VB),'langpootmug_B_modelglans.png'); np.save('sprite_B.npy',schuif(VB))
if __name__=='__main__':
    ys,xs=np.where(F>0); print('figuur x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'px',int((F>0).sum()),'kleuren',len(np.unique(F)))
    tot={k:len(v) for k,v in LOG.items()}; print(tot)
