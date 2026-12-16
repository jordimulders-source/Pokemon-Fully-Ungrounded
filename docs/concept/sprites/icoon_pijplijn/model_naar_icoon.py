"""Route G: Gemini-icoonmodel -> party-icoon, zonder tekenen (methodiek: docs/lessen/ICOON_WERKWIJZE.md).
Stappen (allemaal automatisch, elke ingreep gelogd):
 1. natief raster van het model terughalen (kleinste pitch met sterke randen), witte achtergrond weg;
 2. elke modelpixel naar de dichtstbijzijnde index van het icoonpalet (auto of vast; "near" = overrides per kleurtoon);
 3. exacte k×k-reductie (k = 2 tenzij de maat iets anders vraagt): omlijning wint bij >= helft, anders meerderheid;
    in een oogvak wint de pupil bij >= 1 en een glanspixel blijft (het oog is altijd een uitzondering);
 4. opschonen: alleen losse pixels weg en omlijning dicht (boven 15, onder 14);
 5. plaatsen (onderkant y 29, midden x 15), frame 2 = frame2.py (lijf 1 px omlaag, onderste 4 rijen blijven, zoals Tranquill);
 6. icoon_check.py + vel (model | front | icoon 8× f1/f2 | 1× tussen echte iconen).
python3 docs/concept/sprites/icoon_pijplijn/model_naar_icoon.py <soortmap>/icoon/config.json
config.json (paden relatief aan de repo-root):
 {"front": ".../af/x.png", "model": ".../icoon/gemini/r1.png", "uit": ".../icoon/g1",
  "pal": null, "near": {}, "k": null, "ogen": [[y,x,h,w], ...] (in natieve modelpixels), "buren": ["eevee","oddish",...]}"""
import sys as _s
if __name__ == '__main__' and '--toch' not in _s.argv: _s.exit('VERVALLEN (16 dec): gebruik de methodiek in docs/lessen/ICOON_WERKWIJZE.md (§2, §4, §8).')
import os,sys,json,subprocess,numpy as np
from PIL import Image
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../..')+'/'
cfg=json.load(open(sys.argv[1])); U=R+cfg['uit']+'/'; os.makedirs(U,exist_ok=True); LOG=[]
def lpal(i): return np.array([[int(v) for v in l.split()[:3]] for l in open(R+f'graphics/pokemon/icon_palettes/pal{i}.pal').read().split('\n')[3:19]],float)
# 1. natief raster
a=np.asarray(Image.open(R+cfg['model']).convert('RGB')).astype(float)
def fit(g,n):
    res=[]
    for p in np.arange(3.0,40.0,0.05):
        best=0
        for ph in np.arange(0,p,max(0.25,p/16)):
            idx=np.round(np.arange(ph,n-1,p)).astype(int); idx=idx[idx<len(g)]
            if len(idx)>2: best=max(best,g[idx].mean())
        res.append((p,best))
    top=max(s for _,s in res); return next(p for p,s in res if s>=0.9*top)   # kleinste pitch die bijna even sterk is
gx=np.abs(np.diff(a,axis=1)).sum(2).sum(0); gy=np.abs(np.diff(a,axis=0)).sum(2).sum(1)
if a.shape[0]<=160: px=py=1.0   # model is al natief
else: px,py=fit(gx,a.shape[1]),fit(gy,a.shape[0])
def centra(p,n,g):
    best=max(np.arange(0,p,0.25),key=lambda ph:g[np.clip(np.round(np.arange(ph,n-1,p)).astype(int),0,len(g)-1)].mean())
    return np.arange(best+p/2+0.5,n,p)
xs=centra(px,a.shape[1],gx) if px>1 else np.arange(a.shape[1]); ys=centra(py,a.shape[0],gy) if py>1 else np.arange(a.shape[0])
nat=np.zeros((len(ys),len(xs),3))
for j,y in enumerate(ys):
    for i,x in enumerate(xs):
        y0,y1=int(max(0,y-1)),int(min(a.shape[0],y+2)); x0,x1=int(max(0,x-1)),int(min(a.shape[1],x+2))
        nat[j,i]=np.median(a[y0:y1,x0:x1].reshape(-1,3),0)
bg=nat.min(2)>=215
yy,xx=np.nonzero(~bg); nat=nat[yy.min():yy.max()+1,xx.min():xx.max()+1]; bg=bg[yy.min():yy.max()+1,xx.min():xx.max()+1]
Image.fromarray(np.where(bg[...,None],255,nat).astype(np.uint8)).save(U+'natief.png')
# 2. palet
px_=nat[~bg]
# kleurgroepen (kwantiseer op 24 niveaus) met gewicht sqrt(aantal): kleine kleurzones (groen, marine) tellen mee
q,cnt=np.unique((px_//24).astype(int),axis=0,return_counts=True); cen=q*24+12; wgt=np.sqrt(cnt)
fout=[float((np.sqrt(((cen[:,None]-lpal(i)[None,1:])**2).sum(2)).min(1)*wgt).sum()/wgt.sum()) for i in range(6)]
PAL=cfg.get('pal'); PAL=int(np.argmin(fout)) if PAL is None else PAL; IP=lpal(PAL); lum=IP.mean(1)
idx=np.zeros(bg.shape,int)
for (j,i) in zip(*np.nonzero(~bg)): idx[j,i]=int(((IP[1:]-nat[j,i])**2).sum(1).argmin()+1)
for k,v in cfg.get('near',{}).items(): idx[idx==int(k)]=v
DONKER={i for i in range(1,16) if lum[i]<100}
# 3. exacte k×k-reductie
doel=None
if cfg.get('front'):
    fr=np.array(Image.open(R+cfg['front']).convert('RGBA'))[:64,:,3]>0; fy=np.nonzero(fr)[0]; fh=fy.max()-fy.min()+1
    doel=float(np.interp(fh,[25,35,45,54,61,64],[15,18,21,22,24,25]))
k=float(cfg.get('k') or (max(2.0,idx.shape[0]/doel) if doel else 2.0))   # reductiefactor; niet-geheel = blokken van wisselende maat (geen rijen schrappen)
ogen=np.zeros(bg.shape,bool)
for y,x,h,w in cfg.get('ogen',[]): ogen[y:y+h,x:x+w]=True   # coördinaten in natief.png
H,W=int(round(idx.shape[0]/k)),int(round(idx.shape[1]/k))
by=np.round(np.arange(H+1)*idx.shape[0]/H).astype(int); bx=np.round(np.arange(W+1)*idx.shape[1]/W).astype(int)
c=np.zeros((H,W),np.uint8)
for j in range(H):
    for i in range(W):
        blk=idx[by[j]:by[j+1],bx[i]:bx[i+1]]; b=blk.ravel(); nz=b[b>0]; n=b.size
        if len(nz)*2<n: continue
        d=[v for v in nz if v in DONKER]
        if ogen[by[j]:by[j+1],bx[i]:bx[i+1]].any():
            glans=[v for v in nz if lum[v]>=230]
            if glans and d: c[j,i]=glans[0]; LOG.append((i,j,'oog: glans')); continue
            if d: c[j,i]=min(d,key=lambda v:lum[v]); LOG.append((i,j,'oog: pupil')); continue
        if len(d)*2>=n: c[j,i]=min(d,key=lambda v:lum[v]); continue
        l=[v for v in nz if v not in DONKER] or list(nz); v,cnt=np.unique(l,return_counts=True); c[j,i]=v[cnt.argmax()]
# 4. opschonen
for _ in range(2):
    for j in range(H):
        for i in range(W):
            if c[j,i] and sum(1 for y,x in ((j-1,i),(j+1,i),(j,i-1),(j,i+1)) if 0<=y<H and 0<=x<W and c[y,x])<=1:
                c[j,i]=0; LOG.append((i,j,'los weg'))
m=c>0; p=np.pad(m,1); rand=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
ys2,_=np.nonzero(m); mid=(ys2.min()+ys2.max())/2
for j,i in zip(*np.nonzero(rand)):
    want=15 if j<mid else 14
    if (lum[c[j,i]]>=100 and c[j,i] not in cfg.get('punt_kleur',[])) or (c[j,i] in (14,15) and c[j,i]!=want):
        c[j,i]=want; LOG.append((i,j,'omlijning'))
# 5. plaatsen + frame 2
ys2,xs2=np.nonzero(c); c=c[ys2.min():ys2.max()+1,xs2.min():xs2.max()+1]; h,w=c.shape
f1=np.zeros((32,32),np.uint8); oy=max(0,30-h); ox=max(0,16-(w+1)//2); f1[oy:oy+h,ox:ox+w]=c[:32-oy,:32-ox]
import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'')); import frame2; f2=frame2.maak(f1)  # Tranquill-regel (Jordi 29 nov)
out=np.vstack([f1,f2]); im=Image.fromarray(out,'P'); im.putpalette(IP.astype(int).flatten().tolist()+[0]*720); im.save(U+'icon.png',transparency=0)
fr_im=[Image.fromarray(f,'P') for f in (f1,f2)]
for f in fr_im: f.putpalette(IP.astype(int).flatten().tolist()+[0]*720)
fr_im[0].save(U+'icon_anim.gif',save_all=True,append_images=[fr_im[1]],duration=400,loop=0,transparency=0,disposal=2)
# 6. controle en vel
chk=subprocess.run(['python3',R+'docs/concept/sprites/rug_icoon_studie/icoon_check.py',U+'icon.png',R+cfg['front']],cwd=R,capture_output=True,text=True)
rap=f"palet pal{PAL} (fout {' '.join('%.0f'%f for f in fout)}), pitch {px:.2f}x{py:.2f}, natief {nat.shape[1]}x{nat.shape[0]}, k={k:.2f}, icoon {w}x{h} (doel {doel:.0f}), ingrepen {len(LOG)}\n"+chk.stdout+chk.stderr
open(U+'rapport.txt','w').write(rap+'\n'.join(f'{x},{y}: {r}' for x,y,r in LOG)+'\n')
G=(110,190,160,255)
def rgba(path,rows):
    i=Image.open(path).convert('RGBA'); return i.crop((0,0,i.width,rows))
mod=Image.open(U+'natief.png').convert('RGBA'); s=max(1,256//max(mod.size)); mod=mod.resize((mod.width*s,mod.height*s),0)
frt=rgba(R+cfg['front'],64).resize((256,256),0); ic=im.convert('RGBA')
burenl=[]
for b in cfg.get('buren',['eevee','zigzagoon','oddish','pikachu']):
    pth=R+f'graphics/pokemon/{b}/icon.png'
    if not os.path.exists(pth): continue
    src=open(R+'src/data/pokemon/species_info/'+next(f for f in os.listdir(R+'src/data/pokemon/species_info') if f'gMonIcon_{b.capitalize()}' in open(R+'src/data/pokemon/species_info/'+f).read())).read()
    import re; mm=re.search(rf'gMonIcon_{b.capitalize()},\s*\.iconPalIndex = (?:P_GBA_STYLE_SPECIES_ICONS \? \d : )?(\d)',src)
    bi=Image.open(pth); bi.putpalette(lpal(int(mm.group(1)) if mm else 0).astype(int).flatten().tolist()+[0]*720)
    bi=np.array(bi.convert('RGBA'))[:32]; bi[np.array(Image.open(pth))[:32]==0]=0; burenl.append(Image.fromarray(bi))
f1i=ic.crop((0,0,32,32)); f2i=ic.crop((0,32,32,64))
vel=Image.new('RGBA',(mod.width+256+2*256+60,max(256,mod.height)+140),G)
vel.alpha_composite(mod,(0,0)); x0=mod.width+20; vel.alpha_composite(frt,(x0,0))
a1=np.array(f1i); a1[out[:32]==0]=0; a2=np.array(f2i); a2[out[32:]==0]=0
vel.alpha_composite(Image.fromarray(a1).resize((256,256),0),(x0+276,0)); vel.alpha_composite(Image.fromarray(a2).resize((256,256),0),(x0+532,0))
rij=[Image.fromarray(a1)]+burenl; rij.insert(min(2,len(rij)),rij.pop(0))
for n,q in enumerate(rij): vel.alpha_composite(q.resize((96,96),0),(x0+n*100,max(256,mod.height)+30))
vel.save(U+'vel.png'); print(rap.split('\n')[0]); print('\n'.join(l for l in chk.stdout.split('\n') if 'NEE' in l or 'FOUT' in l or 'X ' in l[:3]))
