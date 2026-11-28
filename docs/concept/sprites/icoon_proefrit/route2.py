"""Algemeen route 2-icoon (front staat al in driekwart). Alle lessen van 28 nov (zie docs/lessen/ICOON_WERKWIJZE.md):
niets tekenen; elke pixel uit de front (of, voor het gezicht, uit een bestaand icoon); dezelfde schrapfactor in beide
richtingen; ogen 1-op-1 als uitzondering; dunne diagonale delen via exacte 2x-reductie; kleur = dichtstbijzijnde
paletindex met overrides per soort (kleurtoon); opschonen = los weg / spikkel / omlijning dicht / zwart zonder kleur weg;
daarna alleen gelogde pixelfixes.

Gebruik: python3 route2.py config.json naam
config.json (paden relatief aan de repo-root):
{
 "front": "docs/concept/sprites/x/af/x.png",   # 64x64 (of 64x128: frame 1 = bovenste 64 rijen)
 "uit": "docs/concept/sprites/x/icoon",        # map voor naam.png, naam_8x.png
 "pal": 0,                                     # 0-5, of null = automatisch (laagste kleurfout)
 "twee_x": false,                              # eerst exacte 2x-reductie (stekels, kruizen, dunne diagonalen)
 "voorrang_2x": [7,8],                         # front-indexen die in een 2x-blok voorgaan (bij >=2 van 4)
 "factor": null,                               # schrapfactor; null = automatisch naar de doelhoogte
 "fase": [0.5,0.5],                            # fase rijen/kolommen bij schrappen
 "rij_wissel": {}, "kol_wissel": {},           # {"oud":nieuw} individuele rij/kolom wisselen (zelfde aantal)
 "weg": [],                                    # front-indexen weglaten (delen), daarna alleen grootste stuk houden
 "near": {},                                   # {"frontindex": icoonindex} overrides (kleurtoon)
 "ogen": [],                                   # [[fy,fx,h,w], ...] front-oogblok 1-op-1 (pupil blijft)
 "punt_kleur": [],                             # icoonindexen die aan de rand NIET zwart gemaakt worden (gekleurde punten)
 "zwart_dun": false,                           # zwart dat >1 px van kleur ligt weg (stekel-regel)
 "frame2": "omlaag",                           # "omlaag" (voet blijft) of "zweef" (alles 1 px omlaag)
 "fix": []                                     # [[x,y,index,"reden"], ...] in 32x32-coördinaten van frame 1
}"""
import sys,json,numpy as np; from PIL import Image
ROOT='/home/user/Pokemon-Fully-Ungrounded/'
cfg=json.load(open(sys.argv[1])); naam=sys.argv[2]
fr=Image.open(ROOT+cfg['front']); A=np.array(fr)[:64]; FP=np.array(fr.getpalette()[:48]).reshape(16,3)
def lpal(i): return np.array([[int(v) for v in l.split()[:3]] for l in open(ROOT+f'graphics/pokemon/icon_palettes/pal{i}.pal').read().split('\n')[3:19]])
def near(P): return {0:0}|{k:int(((P[1:]-FP[k])**2).sum(1).argmin()+1) for k in range(1,16)}
PAL=cfg.get('pal')
if PAL is None:
    PAL=min(range(6),key=lambda i:sum((A==k).sum()*((lpal(i)[1:]-FP[k])**2).sum(1).min() for k in range(1,16)))
IP=lpal(PAL); NEAR=near(IP); NEAR.update({int(k):v for k,v in cfg.get('near',{}).items()})
LOG=[]
a=A.copy()
if cfg.get('weg'):
    from scipy import ndimage
    a[np.isin(a,cfg['weg'])]=0
    lab,_=ndimage.label(a>0); a[lab!=np.bincount(lab.ravel())[1:].argmax()+1]=0
ys,xs=np.nonzero(a); Y0,X0=ys.min(),xs.min()
# 1. optioneel exacte 2x
if cfg.get('twee_x'):
    VR=cfg.get('voorrang_2x',[]); rows=[]
    for y in range(Y0,ys.max()+1,2):
        row=[]
        for x in range(X0,xs.max()+1,2):
            b=a[y:y+2,x:x+2].ravel(); nz=b[b>0]
            if len(nz)<2: row.append(0)
            elif VR and sum(1 for v in nz if v in VR)>=2:
                v,c=np.unique([v for v in nz if v in VR],return_counts=True); row.append(int(v[c.argmax()]))
            elif sum(1 for v in nz if NEAR[int(v)]==15)>=2: row.append(int([v for v in nz if NEAR[int(v)]==15][0]))
            else: v,c=np.unique(nz,return_counts=True); row.append(int(v[c.argmax()]))
        rows.append(row)
    src=np.array(rows); sy,sx=2,2
else:
    src=a[Y0:ys.max()+1,X0:xs.max()+1]; sy,sx=1,1
# 2. schrappen, zelfde factor
DOEL={25:15,35:18,45:21,54:22,61:24}
fh=ys.max()-ys.min()+1
doelh=np.interp(fh,list(DOEL),list(DOEL.values()))
f=cfg.get('factor') or doelh/src.shape[0]
ph=cfg.get('fase',[0.5,0.5])
def kies(n,p): return [i for i in (int((k+p)/f) for k in range(int(round(n*f)))) if i<n]
RIJ=kies(src.shape[0],ph[0]); KOL=kies(src.shape[1],ph[1])
for o,n in cfg.get('rij_wissel',{}).items(): RIJ[RIJ.index(int(o))]=int(n)
for o,n in cfg.get('kol_wissel',{}).items(): KOL[KOL.index(int(o))]=int(n)
RIJ.sort(); KOL.sort()
c=np.vectorize(NEAR.get)(src[np.ix_(RIJ,KOL)]).astype(np.uint8)
def naar(fy,fx): return int(np.searchsorted(RIJ,(fy-Y0)//sy)),int(np.searchsorted(KOL,(fx-X0)//sx))
# 3. opschonen
def opschonen(c):
    c=c.copy(); h,w=c.shape
    for _ in range(2):
        for y in range(h):
            for x in range(w):
                if not c[y,x]: continue
                nb=[c[yy,xx] if 0<=yy<h and 0<=xx<w else 0 for yy,xx in ((y-1,x),(y+1,x),(y,x-1),(y,x+1))]
                if sum(1 for t in nb if t)<=1: c[y,x]=0; LOG.append((x,y,'los weg'))
                elif all(t for t in nb) and c[y,x] not in nb and c[y,x]!=15:
                    v,k=np.unique(nb,return_counts=True)
                    if k.max()>=3: c[y,x]=v[k.argmax()]; LOG.append((x,y,'spikkel'))
    return c
def sluit(c):
    c=c.copy(); m=c>0; p=np.pad(m,1); edge=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); lum=IP.mean(1)
    for y,x in zip(*np.nonzero(edge)):
        if lum[c[y,x]]>=110 and c[y,x] not in cfg.get('punt_kleur',[]): c[y,x]=15; LOG.append((x,y,'omlijning dicht'))
    return c
c=sluit(opschonen(c))
# 4. ogen 1-op-1
for fy,fx,h,w in cfg.get('ogen',[]):
    Y,X=naar(fy,fx)
    for dy in range(h):
        for dx in range(w):
            v=int(A[fy+dy,fx+dx])
            if v and 0<=Y+dy<c.shape[0] and 0<=X+dx<c.shape[1]: c[Y+dy,X+dx]=NEAR[v]; LOG.append((X+dx,Y+dy,'oog 1-op-1'))
# 5. plaatsen
ys2,xs2=np.nonzero(c); c=c[ys2.min():ys2.max()+1,xs2.min():xs2.max()+1]
h,w=c.shape; f1=np.zeros((32,32),np.uint8); oy=max(0,29-h+1); ox=max(0,15-w//2); f1[oy:oy+h,ox:ox+w]=c[:32-oy,:32-ox]
if cfg.get('zwart_dun'):
    kl=(f1>0)&(f1!=15); p=np.pad(kl,1); buur=np.zeros_like(kl)
    for dy in (-1,0,1):
        for dx in (-1,0,1): buur|=p[1+dy:33+dy,1+dx:33+dx]
    for y,x in zip(*np.nonzero((f1==15)&~buur)): f1[y,x]=0; LOG.append((x,y,'zwart zonder kleur weg'))
for x,y,v,r in cfg.get('fix',[]): f1[y,x]=v; LOG.append((x,y,'pixelfix: '+r))
# 6. frame 2
yy,_=np.nonzero(f1); top,bot=yy.min(),yy.max(); f2=np.zeros_like(f1)
if cfg.get('frame2','omlaag')=='zweef': f2[top+1:bot+1]=f1[top:bot]
else: f2[top+1:bot]=f1[top:bot-1]; f2[bot]=f1[bot]
out=np.zeros((64,32),np.uint8); out[:32]=f1; out[32:]=f2
im=Image.fromarray(out,'P'); im.putpalette(IP.flatten().tolist()+[0]*(768-48))
U=ROOT+cfg['uit']+'/'; im.save(U+naam+'.png',transparency=0)
G=(110,190,160,255); ic=im.convert('RGBA'); frr=Image.fromarray(A,'P'); frr.putpalette(fr.getpalette()); frr=frr.convert('RGBA')
frr.putdata([(0,0,0,0) if i==0 else p for i,p in zip(A.flatten(),frr.getdata())])
vel=Image.new('RGBA',(256+20+2*270,272),G); vel.alpha_composite(frr.resize((256,256),0),(0,8))
for i in range(2): vel.alpha_composite(ic.crop((0,32*i,32,32*i+32)).resize((256,256),0),(276+i*270,8))
vel.save(U+naam+'_8x.png')
print('pal',PAL,'factor %.3f'%f,'maat',w,'x',h,'ingrepen',len(LOG))
for y in range(32):
    s=''.join('.' if v==0 else '%x'%v for v in f1[y])
    if s.strip('.'): print('%2d '%y+s)
