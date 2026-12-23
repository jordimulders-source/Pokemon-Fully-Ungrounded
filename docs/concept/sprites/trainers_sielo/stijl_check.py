"""Meet front en overworld van een Sielo-trainer tegen alle Emerald-trainers (p10-mediaan-p90, * = erbuiten). Vanuit de repo-root."""
import numpy as np,glob,os,re
from PIL import Image,ImageDraw
def meet(a,c):
    m=a>0; y,x=np.where(m); lum=c@[.299,.587,.114]; L=np.where(m,lum[a],0); px=c[a[m]].astype(float)
    p=np.pad(a,1); pm=p>0; h=slice(1,-1)
    buren=[p[:-2,h],p[2:,h],p[h,:-2],p[h,2:]]
    rand=m&~(pm[:-2,h]&pm[2:,h]&pm[h,:-2]&pm[h,2:])
    diag=[p[:-2,:-2],p[:-2,2:],p[2:,:-2],p[2:,2:]]
    los=m&np.all([b!=a for b in buren+diag],axis=0)
    sat=(px.max(1)-px.min(1))/np.maximum(px.max(1),1)
    zelfde=np.mean([(b==a)[m].mean() for b in buren])
    return dict(hoog=np.ptp(y)+1,kleuren=len(set(a[m])),licht=lum[a[m]].mean(),contrast=lum[a[m]].std(),verzadiging=100*sat.mean(),rand_donker=100*(L[rand]<70).mean(),donker=100*(lum[a[m]]<50).mean(),los_pct=100*los.sum()/m.sum(),vlak=100*zelfde)
def laad(p,c=None):
    i=Image.open(p); a=np.array(i)
    if i.mode!='P' : return None
    return a,(np.array(i.getpalette()).reshape(-1,3)[:16] if c is None else c)
def tabel(t,ref,nieuw):
    print('\n'+t,'n =',len(ref)); K=list(ref[0])
    print(f"{'':12s}{'Emerald p10–mediaan–p90':>28s}"+''.join(f'{n:>12s}' for n in nieuw))
    for k in K:
        v=np.array([r[k] for r in ref]); lo,mi,hi=np.percentile(v,[10,50,90])
        print(f'{k:12s}{lo:9.1f}{mi:9.1f}{hi:9.1f} '+''.join(f"{n[k]:11.1f}{' ' if lo<=n[k]<=hi else '*'}" for n in nieuw.values()))
O='docs/concept/sprites/trainers_sielo/'
T='graphics/trainers/front_pics/'
em='aqua_grunt_m sailor swimmer_m camper youngster bug_catcher black_belt psychic_m gentleman expert_m cooltrainer_m ruin_maniac triathlete_m kindler guitarist bird_keeper pokefan_m ninja_boy parasol_lady lass picnicker lady beauty collector battle_girl pokemon_ranger_m swimmer_f sailor rich_boy school_kid_m dragon_tamer aroma_lady hex_maniac'.split()
R=[];U=[]
for n in dict.fromkeys(em):
    if os.path.exists(T+n+'.png'):
        q=laad(T+n+'.png')
        if q and q[0].shape==(64,64): R.append(meet(*q)); U.append(n)
print(U)
q=laad(O+'hiker/oud/front.png') if os.path.exists(O+'hiker/oud/front.png') else None
tabel('FRONT',R+[meet(*laad(O+'fisherman/oud/front.png'))],{'Fisherman':meet(*laad(T+'fisherman.png')),'Hiker':meet(*laad(T+'hiker.png')),**{'Gaucho '+k:meet(*laad(O+'gaucho/'+q+'.png')) for k,q in(('r2','r2/uit/front'),('r3 C','r3/uit/front_c'))}})
P='graphics/object_events/pics/people/'; info=open('src/data/object_events/object_event_graphics_info.h').read(); pic=open('src/data/object_events/object_event_graphics.h').read()
pal=lambda n:np.array(open(f'graphics/object_events/palettes/npc_{n}.pal').read().split()[3:],int).reshape(-1,3)
R=[]
for n,f in re.findall(r'gObjectEventPic_(\w+)\[\] = INCGFX_U32\("graphics/object_events/pics/people/(\w+\.png)"',pic):
    g=re.search(r'gObjectEventGraphicsInfo_'+n+r' = \{(.*?)\};',info,re.S); k=re.search(r'PAL_TAG_NPC_([1-4])\b',g[1]) if g else None
    i=Image.open(P+f)
    if not k or i.height!=32 or i.width<48 or i.mode!='P': continue
    for v in range(3): R.append((v,meet(np.array(i)[:,v*16:v*16+16]%16,pal(k[1]))))
for v,t in enumerate(('VOOR','ACHTER','OPZIJ')):
    tabel('OVERWORLD '+t,[r for w,r in R if w==v],{n:meet(np.array(Image.open(P+n.lower()+'.png'))[:,v*16:v*16+16],np.array(Image.open(P+n.lower()+'.png').getpalette()).reshape(-1,3)[:16]) for n in('Fisherman','Hiker')})
# vel
V=Image.new('RGB',(8*200,2*230),(232,240,232));d=ImageDraw.Draw(V)
for k,n in enumerate(['fisherman','hiker','sailor','bird_keeper','black_belt','ruin_maniac','camper','kindler','guitarist','bug_catcher','gentleman','expert_m','triathlete_m','collector','lass','psychic_m']):
    if not os.path.exists(T+n+'.png'): continue
    i=Image.open(T+n+'.png');p=i.getpalette();p[:3]=[232,240,232];i.putpalette(p);V.paste(i.convert('RGB').resize((192,192),0),(k%8*200+4,k//8*230+26)); d.text((k%8*200+8,k//8*230+8),n,fill=(0,0,0))
V.save(O+'fisherman/r3/stijl_fronts.png')
