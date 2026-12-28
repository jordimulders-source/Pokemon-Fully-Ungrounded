"""Meet of graphics uit één game lijken te komen: lijnkleur, lijndikte, aantal kleuren, losse pixels, pixelraster, lichtkant.
Gebruik: python3 stijlmeting.py <uit.json> <groep>=<glob> [<groep>=<glob> ...]   (1x-beelden; ;2 achter de glob = beeld staat op 2x)
Per beeld: lijn = helderheid (0-255) en tint van de omlijning, dik = deel van de donkere pixels dat bij een blok van 2x2 of meer hoort,
los = pixels zonder een gelijke buur (ruis), effen = deel van de 8x8-vakken met één kleur, licht = links/boven lichter dan rechts/onder (>0 = licht van linksboven)."""
import sys,glob,json,colorsys
import numpy as np
from PIL import Image
from collections import Counter
def meet(p,sch=1):
    im=Image.open(p); al=None
    if im.mode=='P' and 'people' in p or im.mode=='P' and 'front_pics' in p: al=np.array(im)>0
    a=np.array(im.convert('RGB'))[::sch,::sch].astype(int); al=None if al is None else al[::sch,::sch]
    if a.shape[0]*a.shape[1]>1500000: a=a[:1200,:1250]; al=None
    L=a@np.array([.299,.587,.114]); v=(a[...,0]<<16)|(a[...,1]<<8)|a[...,2]; m=np.ones(L.shape,bool) if al is None else al
    d=(L<80)&m; k=np.zeros(L.shape,bool); rand=np.zeros(L.shape,bool)
    for s,ax in((1,0),(-1,0),(1,1),(-1,1)):
        k|=np.roll(v,s,ax)==v; rand|=(np.roll(L,s,ax)>L+45)|(~np.roll(m,s,ax))
    lijn=d&rand; blok=np.zeros(L.shape,bool); b=d&np.roll(d,-1,0)&np.roll(d,-1,1)&np.roll(np.roll(d,-1,0),-1,1)
    for y in(0,1):
        for x in(0,1): blok|=np.roll(np.roll(b,y,0),x,1)
    c=Counter(v[lijn].tolist()); n=sum(c.values()) or 1; top=c.most_common(3)
    H,W=[q//8*8 for q in v.shape]; t=v[:H,:W].reshape(H//8,8,W//8,8).swapaxes(1,2).reshape(-1,64)
    gl=(L-np.roll(L,-1,1))[m&~d].mean()*0  # vlakgemiddelde is nul; lichtkant via helling naast de lijn
    links=np.roll(lijn,1,1)&m&~d; rechts=np.roll(lijn,-1,1)&m&~d; boven=np.roll(lijn,1,0)&m&~d; onder=np.roll(lijn,-1,0)&m&~d
    g=lambda q:L[q].mean() if q.any() else 0
    return dict(kleuren=int(len(np.unique(v[m]))),lijn=round(float(L[lijn].mean()),1) if lijn.any() else None,lijnkleur=[('%06x'%x,round(100*y/n)) for x,y in top],lijndeel=round(100*lijn.sum()/m.sum(),1),
        dik=round(100*(lijn&blok).sum()/max(1,lijn.sum())),los=round(100*(~k&m).sum()/m.sum(),1),effen=round(100*(t==t[:,:1]).all(1).mean()),licht=round(float(g(links)-g(rechts)+g(boven)-g(onder))/2,1))
if __name__=='__main__':
    U={}
    for q in sys.argv[2:]:
        n,g=q.split('=',1); g,_,s=g.partition(';')
        for p in sorted(glob.glob(g,recursive=True)):
            try: U.setdefault(n,{})[p.split('/')[-1]]=meet(p,int(s or 1))
            except Exception as e: print('overgeslagen',p,e)
    json.dump(U,open(sys.argv[1],'w'),indent=0,ensure_ascii=False)
    print('%-16s %5s %7s %6s %5s %4s %5s %5s %6s'%('groep','n','kleuren','lijn','±','dik','los','effen','licht'))
    for n,d in U.items():
        f=lambda k:np.array([x[k] for x in d.values() if x[k] is not None],float); print('%-16s %5d %7.0f %6.1f %5.1f %4.0f %5.1f %5.0f %6.1f'%(n,len(d),np.median(f('kleuren')),np.median(f('lijn')),f('lijn').std(),np.median(f('dik')),np.median(f('los')),np.median(f('effen')),np.median(f('licht'))))
