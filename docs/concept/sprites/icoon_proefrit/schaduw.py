"""Schaduw per deel (Jordi 28 nov: "ze missen schaduw"; viscacha-les: aandeel licht/midden/donker per onderdeel
gemeten in de front en als doel gebruikt). Geen nieuwe vormen: alleen de tint van bestaande pixels binnen een deel.

Per groep: de icoonpixels van dat deel (indexen in "icoon") krijgen een tintladder (licht -> donker). Het aandeel per
trede komt uit de front (aantal frontpixels per trede in "front"). Volgorde: licht valt linksboven, dus pixels met de
hoogste score krijgen de donkerste trede; score = projectie op rechtsonder + extra bij de rand rechtsonder.

python3 schaduw.py config.json in.png uit.png     (frame 2 wordt uit frame 1 overgenomen pixel voor pixel waar dezelfde
pixel 1 rij lager staat; verder blijft frame 2 zoals hij is)
config: {"front": "...png", "groepen": [{"icoon":[3,12], "ladder":[3,12], "front":[[6,7],[5]], "rand":1.0, "masker":[[y,x],...], "aandeel":[n per trede] (beide optioneel)}]}"""
import sys,json,numpy as np; from PIL import Image
ROOT='/home/user/Pokemon-Fully-Ungrounded/'
cfg=json.load(open(sys.argv[1])); im=Image.open(sys.argv[2]); a=np.array(im)
F=np.array(Image.open(ROOT+cfg['front']))[:64]
def schaduw(f):
    f=f.copy()
    for g in cfg['groepen']:
        m=np.isin(f,g['icoon'])
        if 'masker' in g:   # alleen deze pixels [[y,x],...] van frame 1 (schaduw per onderdeel, test B)
            mk=np.zeros_like(m); mk[tuple(np.array(g['masker']).T)]=True; m&=mk
        if 'zaad' in g:   # alleen het aaneengesloten deel rond het zaadpunt
            from scipy import ndimage
            lab,_=ndimage.label(m); m=lab==lab[g['zaad'][1],g['zaad'][0]]
        if not m.any(): continue
        ys,xs=np.nonzero(m)
        cy,cx=ys.mean(),xs.mean(); h=max(1,ys.max()-ys.min()); w=max(1,xs.max()-xs.min())
        s=(ys-cy)/h+(xs-cx)/w
        # rand rechtsonder: buur rechts of onder hoort niet bij dit deel
        H,W=f.shape
        rand=np.array([ (x+1>=W or not m[y,x+1]) or (y+1>=H or not m[y+1,x]) for y,x in zip(ys,xs)],float)
        s=s+g.get('rand',1.0)*rand
        if g.get('modus')=='verschuif':
            # bestaande tinten blijven (patroon zoals ringen); in het schaduwdeel rechtsonder 1 trede donkerder
            orde=np.argsort(s); n=len(orde); grens=int(n*(1-g.get('schaduwdeel',0.4)))
            for i,idx in enumerate(orde):
                if i>=grens:
                    v=f[ys[idx],xs[idx]]; L=g['ladder']
                    if v in L: f[ys[idx],xs[idx]]=L[min(L.index(v)+1,len(L)-1)]
            continue
        # 'aandeel' (optioneel): pixels per trede in dit deel van de front
        aant=np.array(g['aandeel'] if 'aandeel' in g else [sum(int((F==k).sum()) for k in lv) for lv in g['front']],float); frac=np.cumsum(aant/aant.sum())
        orde=np.argsort(s); n=len(orde)
        for i,idx in enumerate(orde):
            trede=int(np.searchsorted(frac,(i+0.5)/n))
            f[ys[idx],xs[idx]]=g['ladder'][min(trede,len(g['ladder'])-1)]
    return f
f1=schaduw(a[:32]); f2=a[32:].copy()
# frame 2: zelfde tint als frame 1 voor pixels die 1 rij lager staan met dezelfde oude index
for y in range(31):
    for x in range(32):
        if a[y,x] and a[32+y+1,x]==a[y,x]: f2[y+1,x]=f1[y,x]
out=a.copy(); out[:32]=f1; out[32:]=f2
o=Image.fromarray(out,'P'); o.putpalette(im.getpalette()); o.save(sys.argv[3],transparency=0)
for y in range(32):
    r=''.join('.' if v==0 else '%x'%v for v in f1[y])
    if r.strip('.'): print('%2d '%y+r)
