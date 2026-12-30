#!/usr/bin/env python3
"""Automatische keuring van losse voorwerpen in een kamer (Jordi, 30 dec: "Kan je niet een tooltje ervoor maken of gewoon een vaste eisenlijst die assets controleert").
Gebruik: python3 -B assetkeur.py [kamer ...] [--vel map]    0 fouten = mag naar de blinde keurder. --vel: genummerde vellen zonder namen (voor de keurder) + lijst.txt
         python3 -B assetkeur.py --ijk                      dezelfde metingen over de echte Emerald-meubels (daar komen de grenzen vandaan)
Eisen (uitleg: docs/concept/kaarten/ASSET_EISEN.md):
 HERKOMST staand voorwerp komt uit de 3D-camera (volume.py/meubels.py), uit de game zelf, of is door Jordi goedgekeurd (OK_JORDI)
 BINNEN   donkere lijnen om de onderdelen, zoals Emerald (Jordi, 30 dec: "je hebt nu veel lijnen uitgegumd", "Te overdreven 'zacht'")
 VLEK     te veel kleurvlekjes van 1 tot 4 pixels (Jordi, 30 dec: "veel te vlekkerig")
 LIJN     buitenlijn gesloten   VLAK  te groot stuk van een kleur   TINT  te weinig tinten   KRUIMEL losse pixels
 KNIP     voorwerp loopt recht af op de rand van zijn plaatje   SPIEGEL natuurding dat links en rechts gelijk is   KOPIE natuurding dat twee keer precies zo in de kamer staat
 ZWEEF    voet raakt de vloer te smal of heeft geen schaduw   BAL  Poke Ball die niet uit de game komt"""
import sys,os
import numpy as np
from PIL import Image,ImageDraw
import echt
OK_JORDI={'holleboom':'30 dec: "De boom rechtsmidden wel prima nu"','bladerkruin':'hoort bij de boom','reuzenhaard':'30 dec: "Rechtsonderin prima"','lange_bank':'30 dec: "Rechtsonderin prima"','luikgat':'30 dec: "wel geinig"','projector':'30 dec: "De blauwe pokemon in dat cyber ding dan wel weer tof" (licht heeft geen buitenlijn)'}
NATUUR=('kristal','plant','spar','houtstapel','berg','lemenpot','boom')
PLAT=('luikgat','spiegelvijver','kleed','matje','golfvloer')                    # liggen in de vloer
DONKER=118
def comp(m):
    """grootte van samenhangende vlakken"""
    m=m.copy(); H,W=m.shape; uit=[]
    for y,x in zip(*np.nonzero(m)):
        if not m[y,x]: continue
        st=[(y,x)]; m[y,x]=False; n=0
        while st:
            a,b=st.pop(); n+=1
            for c,d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                if 0<=c<H and 0<=d<W and m[c,d]: m[c,d]=False; st.append((c,d))
        uit.append(n)
    return uit
def meet(a):
    m=a[...,3]>0; k=a[...,:3].astype(int); p=np.pad(m,1); rand=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); licht=k.max(-1)
    lijn=float((licht[rand]<=DONKER).mean()); code=(k[...,0]<<16)|(k[...,1]<<8)|k[...,2]; kl,n=np.unique(code[m],return_counts=True); vlak=0; kr=0; vlek=0
    for c in kl:
        q=comp(m&(code==c)); vlak=max(vlak,max(q)) if ((c>>16)&255)+((c>>8)&255)+(c&255)>330 else vlak
        kr+=sum(1 for v in q if v==1); vlek+=sum(v for v in q if v<=4) if max((c>>16)&255,(c>>8)&255,c&255)>DONKER else 0
    kern=m&~rand; kp=np.pad(kern,1); kern&=kp[:-2,1:-1]&kp[2:,1:-1]&kp[1:-1,:-2]&kp[1:-1,2:]; binnen=float((licht[kern]<=DONKER).mean()) if kern.any() else 0
    xs=np.flatnonzero(m.any(0)); ys=np.flatnonzero(m.any(1)); t=code[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; mm=m[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; sp=mm[:,::-1]
    zij=lambda r:(m[r] if isinstance(r,int) else m[:,r[0]])
    knip=max(int((m[:,i]&(licht[:,i]>DONKER)).sum()) for i in (0,-1)); knip=max(knip,max(int((m[i]&(licht[i]>DONKER)).sum()) for i in (0,-1)))
    lum=(k@np.array([3,6,1]))//10; L=np.where(mm,lum[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],0); gelijk=float(((mm&sp)&(np.abs(L-L[:,::-1])<26)).sum()/max(1,(mm|sp).sum()))
    f=np.flatnonzero(m[-5:].any(0)); voet=(f[-1]-f[0]+1)/max(1,m.any(0).sum())
    return dict(px=int(m.sum()),lijn=round(lijn,2),binnen=round(binnen,3),vlek=round(vlek/m.sum(),3),vlak=vlak,vlakdeel=round(vlak/m.sum(),2),tint=len(kl),kruimel=round(kr/m.sum(),3),knip=knip,spiegel=round(gelijk,2),voet=round(voet,2))
def ijk():
    R=[(n,meet(echt.stuk(n).a)) for n in echt.ST]
    for s in ('lijn','binnen','vlek','vlakdeel','tint','kruimel','spiegel','voet'): v=np.array([r[s] for _,r in R]); print(f'{s:9} 5%={np.quantile(v,.05):.2f}  midden={np.median(v):.2f}  95%={np.quantile(v,.95):.2f}')
GR=dict(lijn=.97,binnen=.05,vlek=.09,vlakdeel=.45,tint=5,kruimel=.10,spiegel=.80,voet=.45)             # vlakdeel, kruimel en voet strenger dan de 95%-grens van Emerald (--ijk)
def keur(o,naam,staat,vloer=None):
    q=meet(o.a); F=[]; bron=getattr(o,'bron',None); vrij=naam in OK_JORDI
    if staat and not vrij and bron not in ('volume','game'): F.append('HERKOMST met de hand getekend: maak hem in meubels.py/volume.py of neem het stuk uit de game')
    if getattr(o,'nepbal',0): F.append('BAL      zelfgetekende Poke Ball: gebruik spelbal() (icoon of overworldbal uit de game)')
    if vrij or not staat: return q,F
    if bron!='game':
        if q['lijn']<GR['lijn']: F.append(f"LIJN     {q['lijn']:.0%} van de buitenrand is dicht")
        if q['binnen']<GR['binnen'] and q['px']>250 and naam!='zoutberg': F.append(f"BINNEN   maar {q['binnen']:.1%} donkere lijnen binnen het voorwerp (Emerald: 15%): te zacht")     # zoutberg: een hoop heeft geen onderdelen
        if q['vlek']>GR['vlek']: F.append(f"VLEK     {q['vlek']:.1%} bestaat uit vlekjes van 1 tot 4 px: minder en grotere details")
        if q['vlakdeel']>GR['vlakdeel'] and q['vlak']>60: F.append(f"VLAK     {q['vlak']} px ({q['vlakdeel']:.0%}) in een kleur")
        if q['tint']<GR['tint']: F.append(f"TINT     maar {q['tint']} kleuren")
        if q['kruimel']>GR['kruimel']: F.append(f"KRUIMEL  {q['kruimel']:.1%} losse pixels")
        if q['knip']>3: F.append(f"KNIP     {q['knip']} px open op de rand van het plaatje")
    if bron!='game' and any(n in naam for n in NATUUR) and q['spiegel']>GR['spiegel']: F.append(f"SPIEGEL  links en rechts {q['spiegel']:.0%} gelijk")
    if q['voet']<GR['voet'] and not getattr(o,'smal',0): F.append(f"ZWEEF    onderste rand is maar {q['voet']:.0%} van de breedte")
    return q,F
def stukken(k): return [(getattr(o,'naam','ding'),o,yb<9999,(X,Y),sch) for yb,X,Y,o,sch in k.ob]+[(getattr(o,'naam','ding'),o,False,(X,Y),True) for o,X,Y in getattr(k,'op',[])+getattr(k,'mu',[])]
def check(k,vel=None):
    N=0; zien={}; print('==',k.naam)
    for n,o,staat,(X,Y),sch in stukken(k):
        staat=staat and n not in PLAT; q,F=keur(o,n,staat); s=o.a.tobytes()
        if staat and not sch and n not in OK_JORDI: F.append('ZWEEF    staat zonder schaduw')
        if s in zien and any(w in n for w in NATUUR): F.append(f'KOPIE    zelfde plaatje als {zien[s]}')
        zien.setdefault(s,n); N+=len(F)
        if F: print(f'  {n} ({o.w}x{o.h})'); [print('     ',f) for f in F]
        if vel is not None and s not in [t[2] for t in vel]: vel.append((k.naam,n,s,o))
    print(f'   {N} fouten'); return N
def vellen(L,uit):
    os.makedirs(uit,exist_ok=True); Z=4; W=1560; H=1500; B=[]; im=None; txt=[]
    for i,(kn,n,_,o) in enumerate(sorted(L,key=lambda t:-t[3].h),1):
        w,h=o.w*Z,o.h*Z
        if im is None or X+w>W-8:
            if im is not None: X=8; Y+=rij+22
            if im is None or Y+h+16>H: im=Image.new('RGB',(W,H),(206,180,140)); B.append(im); X=Y=8; rij=0
            if rij and Y==8: rij=0
            rij=0
        ImageDraw.Draw(im).text((X,Y),str(i),fill=(0,0,0)); q=Image.fromarray(o.a).resize((w,h),0); im.paste(q,(X,Y+12),q); X+=w+14; rij=max(rij,h); txt.append(f'{i} {kn} {n}')
    for i,b in enumerate(B,1): b.save(f'{uit}/assets_{i}.png')
    open(f'{uit}/lijst.txt','w').write('\n'.join(txt)); print(len(L),'voorwerpen op',len(B),'vellen')
if __name__=='__main__':
    A=sys.argv[1:]
    if '--ijk' in A: ijk(); sys.exit()
    uit=A[A.index('--vel')+1] if '--vel' in A else None; nm=[a for a in A if not a.startswith('--') and a!=uit]
    import huizen_binnen as h,hightech
    N=0; L=[] if uit else None
    for f in [hightech.center]+h.KAMERS:
        if not nm or f.__name__ in nm: N+=check(f(),L)
    if uit: vellen(L,uit)
    print('TOTAAL',N); sys.exit(N>0)
