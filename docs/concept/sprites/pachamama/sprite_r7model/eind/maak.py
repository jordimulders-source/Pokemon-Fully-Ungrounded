# Eindkeuring Pachamama (DC): korrel weg (tinten per vlak uit de geblurde modelhelderheid van model r7),
# buitenlijn rondom, binnenlijnen in eigen donkerste tint, paletwijzigingen. Bron: ../r12/pachamama_r12.png
import numpy as np, sys
from PIL import Image
from collections import Counter
sys.path.insert(0,'..'); from gemeen import lum
R12=np.array(Image.open('../r12/pachamama_r12.png')); A=R12.copy().astype(int); H,W=A.shape
pal=Image.open('../r12/pachamama_r12.png').getpalette()[:48]
pal=[pal[i:i+3] for i in range(0,48,3)]
# --- paletwijzigingen ---
pal[2]=[90,56,54]   # gezichtslijn/rood donker: iets roder (was 90,64,57) zodat de rode schaduw rood leest; compromis met het gezicht
pal[6]=[28,68,66]    # was sneeuwschaduw blauwgrijs (19 px) -> donker turquoise (outline base + binnenlijnen turquoise)
SN_SCH=13            # sneeuwschaduw voortaan 13 (warm grijs, gaat over in het bruin van de kap)
al=A!=0
def gezicht(x,y): return 13<=y<=27 and 22<=x<=36
N4=[(0,-1),(0,1),(-1,0),(1,0)]; N8=N4+[(1,1),(-1,-1),(1,-1),(-1,1)]
def inb(x,y): return 0<=x<W and 0<=y<H
def trans(x,y): return not inb(x,y) or not al[y,x]
def edge(x,y): return al[y,x] and any(trans(x+dx,y+dy) for dx,dy in N4)
log=Counter()
# 1. index 6 -> sneeuwschaduw 13
for y,x in zip(*np.where(A==6)): A[y,x]=SN_SCH; log['6->13 sneeuwschaduw']+=1
# 2. groepen
G=np.full((H,W),'',object)
gmap={8:'rood',7:'roze',9:'roze',12:'oker',11:'oker',15:'turk',14:'turk',10:'sneeuw',5:'sneeuw'}
for y in range(H):
    for x in range(W):
        v=A[y,x]
        if gezicht(x,y) and v not in (0,): G[y,x]='gezicht'; continue
        if v in gmap: G[y,x]=gmap[v]
        elif v in (3,4,13): G[y,x]='sneeuw'
# 2-pixels buiten gezicht -> rood of roze (dichtstbijzijnde vulpixel)
for y,x in zip(*np.where((A==2))):
    if G[y,x]: continue
    for r in range(1,6):
        c=Counter(G[yy,xx] for yy in range(y-r,y+r+1) for xx in range(x-r,x+r+1) if inb(xx,yy) and G[yy,xx] in('rood','roze') )
        if c: G[y,x]=c.most_common(1)[0][0]; break
# 3. modelhelderheid per spritepixel (kaart f01: natief rij -21+3y, kolom -2+3x), geblurd binnen elk vlak
nat=np.asarray(Image.open('../natief.png').convert('RGB')).astype(float); NL=lum(nat)
bg=np.load('../fase/f01_bg.npy')
M=np.full((H,W),np.nan)
for y in range(H):
    for x in range(W):
        r0,c0=-21+3*y,-2+3*x
        if r0<0 or c0<0 or r0+3>NL.shape[0] or c0+3>NL.shape[1]: continue
        blk=NL[r0:r0+3,c0:c0+3]; m=~bg[r0:r0+3,c0:c0+3]&(blk>55)   # modellijnen tellen niet mee
        if m.sum(): M[y,x]=blk[m].mean()
SIG=float(sys.argv[1]) if len(sys.argv)>1 else 1.2
k=np.arange(-3,4); K=np.exp(-(k[:,None]**2+k[None,:]**2)/(2*SIG**2))
RAMP={'rood':[2,8],'roze':[2,9,7],'oker':[11,12],'turk':[14,15]}
# plantjes en sneeuwtopjes op de mantel blijven (eigen modelvorm)
def vast(x,y): return (10<=x<=15 and 47<=y<=51) or (44<=x<=53 and 42<=y<=49)
B=A.copy()
for g,ramp in RAMP.items():
    zone=(G==g)&np.isin(A,ramp)
    zone&=~np.array([[vast(x,y) or edge(x,y) for x in range(W)] for y in range(H)])
    ys,xs=np.where(zone)
    Mb={}
    for y,x in zip(ys,xs):
        s=w=0
        for dy in k:
            for dx in k:
                yy,xx=y+dy,x+dx
                if inb(xx,yy) and G[yy,xx]==g and not np.isnan(M[yy,xx]):
                    s+=K[dy+3,dx+3]*M[yy,xx]; w+=K[dy+3,dx+3]
        Mb[(y,x)]=s/w if w else np.nan
    # drempels: zelfde tintverhouding als r12 in dit vlak
    cur=[A[y,x] for y,x in zip(ys,xs)]; vals=np.array([Mb[p] for p in zip(ys,xs)])
    order=np.argsort(vals); n=len(order); cum=0
    for t in ramp:
        cnt=sum(1 for c in cur if c==t)
        for i in order[cum:cum+cnt]: B[ys[i],xs[i]]=t
        cum+=cnt
# 4. korrel: tintvlakjes < 4 px binnen een vlak opgaan in de meerderheid van de buren (zelfde vlak)
def opruim(B,min_px=4,it=6):
    n=0
    for _ in range(it):
        seen=np.zeros((H,W),bool); ch=0
        for y in range(H):
            for x in range(W):
                if seen[y,x] or not G[y,x] or G[y,x] in('gezicht',) or B[y,x] in(0,1) or vast(x,y): continue
                g,t=G[y,x],B[y,x]; st=[(y,x)]; comp=[]; seen[y,x]=1
                while st:
                    cy,cx=st.pop(); comp.append((cy,cx))
                    for dx,dy in N4:
                        yy,xx=cy+dy,cx+dx
                        if inb(xx,yy) and not seen[yy,xx] and G[yy,xx]==g and B[yy,xx]==t: seen[yy,xx]=1; st.append((yy,xx))
                if len(comp)>=min_px: continue
                if g=='sneeuw': continue   # kap: niet opruimen (dunne cremerand en sneeuwglans zijn vormen)
                c=Counter()
                for cy,cx in comp:
                    for dx,dy in N8:
                        yy,xx=cy+dy,cx+dx
                        if inb(xx,yy) and G[yy,xx]==g and B[yy,xx] not in(0,1,t) and (yy,xx) not in comp: c[B[yy,xx]]+=1
                if c:
                    nt=c.most_common(1)[0][0]
                    for cy,cx in comp: B[cy,cx]=nt
                    ch+=len(comp)
        n+=ch
        if not ch: break
    return n
korrel_voor=B.copy()
opruim(B)
for g in ('rood','roze','oker','turk','sneeuw'):
    log['korrel/hertint '+g]=int(((B!=A)&(G==g)).sum())
A2=B
# 5. buitenlijn
OB={'sneeuw':2,'rood':2,'roze':2,'oker':2,'turk':6}
def groep(x,y):
    for r in (1,2,3):
        c=Counter(G[yy,xx] for yy in range(y-r,y+r+1) for xx in range(x-r,x+r+1)
                  if inb(xx,yy) and G[yy,xx] and G[yy,xx]!='gezicht' and A2[yy,xx]!=1 and not edge(xx,yy))
        if c: return c.most_common(1)[0][0]
    return 'sneeuw'
out=A2.copy()
for y in range(H):
    for x in range(W):
        if not edge(x,y): continue
        sch=trans(x+1,y) or trans(x,y+1)
        gg=groep(x,y)
        if gg=='sneeuw' and y>=28: gg='rood'   # sneeuwtopje op de schouder: lijn van de mantel
        new=1 if sch else OB[gg]
        if new!=out[y,x]:
            log['buitenlijn: gat gedicht' if out[y,x]!=1 else 'buitenlijn: zwart->eigen tint']+=1; out[y,x]=new
# 6. binnenlijnen (zwart, niet op de rand, buiten het gezicht) -> donkerste eigen tint van het donkerste aangrenzende vlak
LUMI={2:70,3:105,6:71}
for y in range(H):
    for x in range(W):
        if A2[y,x]!=1 or edge(x,y) or gezicht(x,y): continue
        gs={G[y+dy,x+dx] for dx,dy in N8 if G[y+dy,x+dx] and G[y+dy,x+dx]!='gezicht' and A2[y+dy,x+dx]!=1}
        if not gs: continue
        out[y,x]=6 if 'turk' in gs else 2; log['binnenlijn zwart->tint']+=1
# 6b. schaduwkant roze band rechts (model 148,74,68 = donkerder dan 9): losse rode (8) pixels -> 9
for y in range(36,43):
    for x in range(43,49):
        if out[y,x]==8: out[y,x]=9; log['roze schaduw rechts 8->9']+=1
# 7. gezicht tegen de kap: zwarte contourpixels (buiten de ogen) -> gezichtslijntint 2
for y in range(13,28):
    for x in range(22,37):
        if out[y,x]!=1 or edge(x,y) or (18<=y<=20 and 23<=x<=32): continue
        if any(A2[y+dy,x+dx] in (5,10) for dx,dy in N4): out[y,x]=2; log['gezicht/kap-lijn zwart->2']+=1
np.save('pachamama_eind.npy',out)
flat=[v for c in pal for v in c]
im=Image.fromarray(out.astype(np.uint8),'P'); im.putpalette(flat+[0]*(768-48)); im.save('pachamama_eind.png',transparency=0)
for k_,v in log.items(): print(k_,v)
print('alpha-diff',int(((out>0)!=(R12>0)).sum()))
fb=np.zeros((H,W),bool); fb[13:28,22:37]=True
d=(out!=R12)&fb; print('gezichtskader gewijzigd:',int(d.sum()),'waarvan oud zwart/lijn of 6:',int((d&np.isin(R12,(1,2,6))).sum()))
print('totaal gewijzigd',int((out!=R12).sum()))
