"""Route O (test O, PLAN.md fase 1): Gemini-driekwartframe in overworldstijl -> party-icoon. Niets tekenen.
 1. natief raster van het model terughalen (uit model_naar_icoon.py), witte achtergrond weg;
 2. Gemini-ruis samenvoegen (kleuren binnen dE < `dE`, standaard 8) en met kleur.py naar een icoonpalet vertalen
    (palet op de hoofdkleur, tinten op volgorde; `kleurcfg` = kleur.py-config);
 3-5. exacte k×k-reductie (omlijning wint bij >= helft, oogvak: pupil wint, glans blijft), opschonen, plaatsen,
    frame 2 (uit model_naar_icoon.py, ongewijzigd);
 6. icoon_check.py.
python3 icoon_pijplijn/o_naar_icoon.py <config.json>
config: {"front": "...", "model": ".../gemini_r2.png", "uit": ".../o2/r1", "kleuren": 16, "kleurcfg": {}, "k": null, "ogen": [[y,x,h,w] in natief.png], "donker_deel": 0.5}"""
import os,sys,json,subprocess,numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kleur
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../..')+'/'
cfg=json.load(open(sys.argv[1]))
# Recept vastgelegd (ICOON_WERKWIJZE §2, test A recept a2; gesprek 1 sloeg het over): palet met de hand op de hoofdkleur,
# met één regel reden; donker_marge 90 en verdikken standaard aan. Zonder palet + reden draait het script niet.
_kc=cfg.setdefault('kleurcfg',{})
if not isinstance(_kc.get('pal'),int) or not 0<=_kc['pal']<=5 or not str(_kc.get('pal_reden','')).strip():
    sys.exit('STOP: zet in kleurcfg "pal" (0-5, met de hand gekozen op de hoofdkleur) en "pal_reden" (één regel waarom). '
             'Automatische paletkeuze koos bij test A en gesprek 1 het verkeerde palet (ICOON_WERKWIJZE §2).')
_kc.setdefault('donker_marge',90)
if 'verdik' not in cfg: cfg['verdik']={}   # aan met standaardwaarden; uitzetten kan alleen expliciet met "verdik": false
U=R+cfg['uit']+'/'; os.makedirs(U,exist_ok=True); LOG=[]
def lpal(i): return kleur.lpal(i)
# 1. natief raster
_m=Image.open(R+cfg['model']).convert('RGBA')
if cfg.get('model_crop'): _m=_m.crop(tuple(cfg['model_crop']))   # bv. de front zelf: [0,0,64,64]
_m=np.asarray(_m).astype(float); a=np.where(_m[...,3:]>0,_m[...,:3],255.0)   # transparant = witte achtergrond
if (_m[...,3]>0).all(): a[(np.abs(_m[...,:3]-_m[0,0,:3]).sum(2)==0)]=255.0   # geen alfa: kleur van de hoek = achtergrond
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
if cfg.get('pitch'): px=py=float(cfg['pitch'])   # override als fit() een veelvoud kiest (Scrapstack: 16x31,95)
def centra(p,n,g):
    best=max(np.arange(0,p,0.25),key=lambda ph:g[np.clip(np.round(np.arange(ph,n-1,p)).astype(int),0,len(g)-1)].mean())
    return np.arange(best+p/2+0.5,n,p)
xs=centra(px,a.shape[1],gx) if px>1 else np.arange(a.shape[1]); ys=centra(py,a.shape[0],gy) if py>1 else np.arange(a.shape[0])
nat=np.zeros((len(ys),len(xs),3))
if px==1 and py==1: nat=a.copy(); ys=[]   # bron is al natief (een front als model): geen 3x3-mediaan, die vervaagde de front (gesprek 1)
for j,y in enumerate(ys):
    for i,x in enumerate(xs):
        y0,y1=int(max(0,y-1)),int(min(a.shape[0],y+2)); x0,x1=int(max(0,x-1)),int(min(a.shape[1],x+2))
        nat[j,i]=np.median(a[y0:y1,x0:x1].reshape(-1,3),0)
wit=nat.min(2)>=215
# achtergrond = wit dat met de rand verbonden is (crème in de figuur, zoals oogring en staartringen, blijft)
from collections import deque
bg=np.zeros(wit.shape,bool); dq=deque((y,x) for y in range(wit.shape[0]) for x in (0,wit.shape[1]-1) if wit[y,x])
dq.extend((y,x) for x in range(wit.shape[1]) for y in (0,wit.shape[0]-1) if wit[y,x])
for y,x in dq: bg[y,x]=True
while dq:
    y,x=dq.popleft()
    for yy,xx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
        if 0<=yy<wit.shape[0] and 0<=xx<wit.shape[1] and wit[yy,xx] and not bg[yy,xx]: bg[yy,xx]=True; dq.append((yy,xx))
yy,xx=np.nonzero(~bg); nat=nat[yy.min():yy.max()+1,xx.min():xx.max()+1]; bg=bg[yy.min():yy.max()+1,xx.min():xx.max()+1]
Image.fromarray(np.where(bg[...,None],255,nat).astype(np.uint8)).save(U+'natief.png')
# 2. kwantiseren + kleur.py
# Gemini-ruis: kleuren binnen dE < `dE` (standaard 8) worden één kleur (grootste groep eerst); geen mediancut,
# die voegde Zapacha's geel samen met de vacht
px_=nat[~bg].round().astype(int); u,cnt=np.unique(px_,axis=0,return_counts=True); o_=np.argsort(-cnt)
cen=[];lab_c=[];tel=[]; ul=kleur.lab(u)
for j in o_:
    dd=[np.linalg.norm(ul[j]-l) for l in lab_c]
    if dd and min(dd)<cfg.get('dE',8): k_=int(np.argmin(dd)); tel[k_]+=cnt[j]
    else: cen.append(u[j]); lab_c.append(ul[j]); tel.append(cnt[j])
cen=np.array(cen); lab_c=np.array(lab_c)
rgba=np.zeros(bg.shape+(4,),np.uint8); al=kleur.lab(nat)
for (j,i) in zip(*np.nonzero(~bg)): rgba[j,i,:3]=cen[int(np.argmin(((lab_c-al[j,i])**2).sum(1)))]; rgba[j,i,3]=255
idx,PAL,krap=kleur.vertaal(rgba,cfg.get('kleurcfg',{})); idx=idx.astype(int); IP=lpal(PAL); lum=IP.mean(1)
kleur.bewaar(idx.astype(np.uint8),PAL,U+'natief_kleur.png')
DONKER={i for i in range(1,16) if lum[i]<100}
# 3. exacte k×k-reductie
doel=None
if cfg.get('front'):
    fr=np.array(Image.open(R+cfg['front']).convert('RGBA'))[:64,:,3]>0; fy=np.nonzero(fr)[0]; fh=fy.max()-fy.min()+1
    doel=float(np.interp(fh,[25,35,45,54,61,64],[15,18,21,22,24,25]))
k=float(cfg.get('k') or (max(2.0,idx.shape[0]/doel) if doel else 2.0))   # reductiefactor; niet-geheel = blokken van wisselende maat (geen rijen schrappen)
# 2b. C1 verdikken langs de middellijn (test G+ slank, regel uit test 2++ maar op het hele model, vóór het verkleinen):
#     waar de figuur smaller is dan w = 3 icoonpixels x `marge` komt op het skelet een schijf van w breed, alleen in lege
#     ruimte (niet in `uitsluit`-vakken, bv. snorharen) en niet binnen 1 px van figuurpixels die verder dan w van dat
#     skeletpunt liggen (tussenruimtes blijven open); nieuwe pixels en de oude rand daar krijgen de dichtstbijzijnde
#     lichte kleur, de nieuwe rand wordt omlijning (15). Coördinaten van `uitsluit` in natief.png.
VD=cfg.get('verdik'); DIKLOG=[]
if VD is not None and VD is not False:
    from scipy import ndimage
    from skimage.morphology import skeletonize
    w=VD.get('min',3)*k*VD.get('marge',1.15); P_=int(np.ceil(w))+1
    idx=np.pad(idx,P_); bg=np.pad(bg,P_,constant_values=True); M0=idx>0
    sk=skeletonize(M0); dt=ndimage.distance_transform_edt(np.pad(M0,1))[1:-1,1:-1]
    for y,x,h,w_ in VD.get('uitsluit',[]): sk[y+P_:y+P_+h,x+P_:x+P_+w_]=False
    yy,xx=np.mgrid[0:idx.shape[0],0:idx.shape[1]]; add=np.zeros_like(M0)
    from skimage.morphology import binary_opening, disk
    dun=M0&~binary_opening(M0,disk(max(1,int(w/2))))   # delen waar geen schijf van w past (staart, poten, oren); de romp niet
    dun=ndimage.binary_opening(dun,np.ones((2,2)))      # randkorrels van de romp tellen niet
    for y,x in zip(*np.nonzero(sk&(2*dt<w)&dun)):
        d2=(yy-y)**2+(xx-x)**2; schijf=d2<=(w/2)**2
        ver=M0&(d2>(w+1)**2); ver=ndimage.binary_dilation(ver,np.ones((3,3)))   # figuur die niet bij dit deel hoort
        add|=schijf&~M0&~ver
    for y,x,h,w_ in VD.get('uitsluit',[]): add[y+P_:y+P_+h,x+P_:x+P_+w_]=False
    lich=M0&(idx!=15);   # alleen de omlijning (15) is lijn; donkere vulkleur (14, zwarte poten) blijft vulkleur
    _,(iy,ix)=ndimage.distance_transform_edt(~lich,return_indices=True)
    vol=M0|add; kr=np.array([[0,1,0],[1,1,1],[0,1,0]])
    rand_oud=M0&(idx==15)&ndimage.binary_dilation(~M0,kr)&ndimage.binary_dilation(add,kr)
    rand_nieuw=vol&ndimage.binary_dilation(~vol,kr)
    binnen=(add|rand_oud)&~rand_nieuw
    idx[binnen]=idx[iy[binnen],ix[binnen]]; idx[add&rand_nieuw]=15; bg=~vol
    yy2,xx2=np.nonzero(vol); s_=np.s_[yy2.min():yy2.max()+1,xx2.min():xx2.max()+1]; idx=idx[s_]; bg=bg[s_]
    oy_v,ox_v=yy2.min()-P_,xx2.min()-P_   # verschuiving t.o.v. natief.png (voor `ogen`)
    cfg['ogen']=[[y-oy_v,x-ox_v,h,w_] for y,x,h,w_ in cfg.get('ogen',[])]
    DIKLOG.append(f'C1 verdikken: w={w:.1f} natief px, +{int(add.sum())} px, {int(binnen.sum())} px kleur van binnen')
    kleur.bewaar(idx.astype(np.uint8),PAL,U+'natief_dik.png')
    if doel and not cfg.get('k'): k=max(2.0,idx.shape[0]/doel)   # hoogte blijft op het doel (verdikken maakt de figuur groter)
ogen=np.zeros(bg.shape,bool)
for y,x,h,w in cfg.get('ogen',[]): ogen[y:y+h,x:x+w]=True   # coördinaten in natief.png
PUPIL=[]
for y,x,h,w in cfg.get('ogen',[]):   # midden van de donkere pixels in het oogvak
    dy,dx=np.nonzero(np.isin(idx[y:y+h,x:x+w],list(DONKER)))
    if len(dy): PUPIL.append((int(round(y+dy.mean())),int(round(x+dx.mean()))))
PUPIL0=list(PUPIL)
def reduceer(idx,ogen,H,W,LOG):
    by=np.round(np.arange(H+1)*idx.shape[0]/H).astype(int); bx=np.round(np.arange(W+1)*idx.shape[1]/W).astype(int)
    c=np.zeros((H,W),np.uint8)
    for j in range(H):
        for i in range(W):
            blk=idx[by[j]:by[j+1],bx[i]:bx[i+1]]; b=blk.ravel(); nz=b[b>0]; n=b.size
            if len(nz)*2<n: continue
            d=[v for v in nz if v in DONKER]
            if ogen[by[j]:by[j+1],bx[i]:bx[i+1]].any():
                # oog: het blok met het midden van de pupil wordt pupil, de andere blokken in het oogvak houden de
                # lichtste kleur (oogring/glans), zodat pupil en ring allebei zichtbaar blijven (§0 nr. 6)
                if any(by[j]<=py_<by[j+1] and bx[i]<=px_<bx[i+1] for py_,px_ in PUPIL) and d:
                    c[j,i]=min(d,key=lambda v:lum[v]); LOG.append((i,j,'oog: pupil')); continue
                licht=[v for v in nz if v not in DONKER]
                if licht: c[j,i]=max(licht,key=lambda v:lum[v]); LOG.append((i,j,'oog: ring/glans')); continue
            if len(d)>=cfg.get('donker_deel',0.5)*n: c[j,i]=min(d,key=lambda v:lum[v]); continue   # bij k≈2,5 is een lijn van 1 px ±1/3 van het blok
            l=[v for v in nz if v not in DONKER] or list(nz); v,cnt=np.unique(l,return_counts=True); c[j,i]=v[cnt.argmax()]
    # 4. opschonen
    for _ in range(2):
        for j in range(H):
            for i in range(W):
                if c[j,i] and sum(1 for y,x in ((j-1,i),(j+1,i),(j,i-1),(j,i+1)) if 0<=y<H and 0<=x<W and c[y,x])<=1:
                    c[j,i]=0; LOG.append((i,j,'los weg'))
    # 4b. afronden (test A, §0 nr. 16 "geen enkel icoontje moet rechthoekig zijn"): een buitenhoek (vol, precies twee
    # loodrechte lege buren) tussen twee rechte randstukken van >= `afronden_min` px gaat weg; alleen weghalen, geen
    # nieuwe pixels; de nieuwe randpixels worden hieronder omlijning
    for _ in range(cfg.get('afronden',0)):
        m=c>0; weg=[]
        def vol(y,x): return 0<=y<H and 0<=x<W and m[y,x]
        for j,i in zip(*np.nonzero(m)):
            for dy,dx in ((-1,-1),(-1,1),(1,-1),(1,1)):
                if vol(j+dy,i) or vol(j,i+dx) or not vol(j-dy,i) or not vol(j,i-dx): continue
                # randstuk langs de lege rij (richting -dx) en langs de lege kolom (richting -dy)
                lh=0
                while vol(j,i-dx*(lh+1)) and not vol(j+dy,i-dx*(lh+1)): lh+=1
                lv=0
                while vol(j-dy*(lv+1),i) and not vol(j-dy*(lv+1),i+dx): lv+=1
                if min(lh,lv)>=cfg.get('afronden_min',2): weg.append((j,i)); break
        for j,i in weg: c[j,i]=0; LOG.append((i,j,'afronden'))
    m=c>0; p=np.pad(m,1); rand=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    ys2,_=np.nonzero(m); mid=(ys2.min()+ys2.max())/2
    for j,i in zip(*np.nonzero(rand)):
        want=15 if (j<mid or cfg.get('omlijn_uniform',True)) else 14   # omlijn_uniform: hele rand 15, zoals de in-game iconen (icon.png, Gen 1-9)
        if cfg.get('omlijn_uniform',True) and c[j,i]!=15 and c[j,i] not in cfg.get('punt_kleur',[]): c[j,i]=15; LOG.append((i,j,'omlijning')); continue
        if (lum[c[j,i]]>=100 and c[j,i] not in cfg.get('punt_kleur',[])) or (c[j,i] in (14,15) and c[j,i]!=want):
            c[j,i]=want; LOG.append((i,j,'omlijning'))

    return c
import importlib.util as _iu
_sp=_iu.spec_from_file_location('hk',R+'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py'); hk_=_iu.module_from_spec(_sp); _sp.loader.exec_module(hk_)
# varianten (geen tekenwerk): hoogte doel-1/doel/doel+1 (zelfde factor h en b) x rasterfase 0/1 per as; de minst hoekige wint
H0=int(round(idx.shape[0]/k)); best=None; VAR=[]
for H in sorted({H0-1,H0,H0+1}):
    W=int(round(idx.shape[1]*H/idx.shape[0]))
    for oy in (0,1):
        for ox in (0,1):
            ii=np.pad(idx,((oy,0),(ox,0))); oo=np.pad(ogen,((oy,0),(ox,0)))
            PUPIL_=PUPIL; PUPIL[:]=[(y+oy,x+ox) for y,x in PUPIL0]
            L=[]; cc=reduceer(ii,oo,H,W,L); r_,t_=hk_.maat(cc); sc=r_-t_/200
            VAR.append(f'H{H} W{W} fase {oy},{ox}: recht {r_:.2f} trapjes {t_:.0f}')
            if best is None or sc<best[0]: best=(sc,cc,L,H,W,oy,ox)
_,c,LOG,H,W,oy_,ox_=best; LOG.append((0,0,f'variant H{H} fase {oy_},{ox_}'))
# 5. plaatsen + frame 2
ys2,xs2=np.nonzero(c); c=c[ys2.min():ys2.max()+1,xs2.min():xs2.max()+1]; h,w=c.shape
f1=np.zeros((32,32),np.uint8); oy=max(0,30-h); ox=max(0,16-(w+1)//2); f1[oy:oy+h,ox:ox+w]=c[:32-oy,:32-ox]
import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'')); import frame2; f2=frame2.maak(f1)  # Tranquill-regel (Jordi 29 nov)
out=np.vstack([f1,f2]); im=Image.fromarray(out,'P'); im.putpalette(IP.astype(int).flatten().tolist()+[0]*720); im.save(U+'icon.png',transparency=0)
fr_im=[Image.fromarray(f,'P') for f in (f1,f2)]
for f in fr_im: f.putpalette(IP.astype(int).flatten().tolist()+[0]*720)
fr_im[0].save(U+'icon_anim.gif',save_all=True,append_images=[fr_im[1]],duration=400,loop=0,transparency=0,disposal=2)
chk=subprocess.run(['python3',R+'docs/concept/sprites/rug_icoon_studie/icoon_check.py',U+'icon.png',R+cfg['front']],cwd=R,capture_output=True,text=True)
hk=subprocess.run(['python3',R+'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py',U+'icon.png'],cwd=R,capture_output=True,text=True)
rap="varianten:\n  "+"\n  ".join(VAR)+"\n"+f"natief {nat.shape[1]}x{nat.shape[0]} (pitch {px:.2f}x{py:.2f}), k={k:.2f}, icoon {w}x{h} (doel {doel:.0f}), ingrepen {len(LOG)}\n{krap}\n"+''.join(d+'\n' for d in DIKLOG)+chk.stdout+chk.stderr+hk.stdout+hk.stderr
open(U+'rapport.txt','w').write(rap+'\n'.join(f'{x},{y}: {r}' for x,y,r in LOG)+'\n'); print(rap)
