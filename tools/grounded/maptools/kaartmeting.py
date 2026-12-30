"""Meet en tekent buitenkaarten en dungeons, zodat je Sielo naast andere kaarten (bijv. Hoenn uit een oude commit) kunt leggen.
python3 kaartmeting.py <repo-map> <uitmap> [kaart ...]   -> <kaart>.png + meting.tsv
Kolommen: maat, loop% = begaanbaar land, pad = kortste weg tussen de twee verste uitgangen, bocht = pad / hemelsbreed (1,0 = recht),
lussen = obstakelblokken (>= 6 cellen) waar je helemaal omheen kunt, randdicht% = rand van 3 cellen die dicht is, richels, gras%, trainers,
items, verborgen, omweg = gemiddelde afstand van een item tot het kortste pad (0 = ligt op de route), delen = losse stukken land (>= 12 cellen)."""
import sys,os,re,json,numpy as np
from collections import deque
from PIL import Image
R,UIT=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]); os.makedirs(UIT,exist_ok=True); os.chdir(R)
rd=lambda p:open(p,encoding='utf8').read()
_e=re.sub(r'//.*','',rd('include/constants/metatile_behaviors.h')); _e=_e[_e.index('enum'):] if 'enum' in _e else _e; MB=re.findall(r'\bMB_\w+',_e); MB=list(dict.fromkeys(MB))
LAY={l['id']:l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
snake=lambda s:re.sub(r'(?<!^)(?=[A-Z])','_',s.replace('gTileset_','')).lower()
def pal(d): return np.array([[list(map(int,l.split())) for l in rd(f'{d}/palettes/{i:02}.pal').split('\n')[3:19]] for i in range(13)],np.uint8)
def tegels(p,n=512):
    a=np.array(Image.open(p))&15; h,w=a.shape; t=a.reshape(h//8,8,w//8,8).transpose(0,2,1,3).reshape(-1,8,8)[:n]; return np.concatenate([t,np.zeros((n-len(t),8,8),np.uint8)])
def tileset(p,s):
    m=re.match(r'gTileset_Sielo_(\w+)0$',p)
    if m:
        d='data/tilesets/sielo/'+m[1]; q=np.fromfile(d+'/palettes.bin','<u2').reshape(16,16)[:13]; f=lambda n,z:np.concatenate([(lambda x:np.concatenate([x,np.zeros((512-len(x),)+x.shape[1:],x.dtype)]))(np.fromfile(f'{d}/{n}{i}.bin','<u2').reshape(-1,*z)) for i in (0,1)])
        return np.concatenate([tegels(f'{d}/tiles{i}.png') for i in (0,1)]),np.stack([(q>>v&31)<<3 for v in (0,5,10)],-1).astype(np.uint8),f('metatiles',(8,)),f('metatile_attributes',())
    a,b='data/tilesets/primary/'+snake(p),'data/tilesets/secondary/'+snake(s); P=pal(a); P[6:]=pal(b)[6:]
    vul=lambda x:np.concatenate([x,np.zeros((max(0,512-len(x)),)+x.shape[1:],x.dtype)])[:512]
    return np.concatenate([tegels(d+'/tiles.png') for d in (a,b)]),P,np.concatenate([vul(np.fromfile(d+'/metatiles.bin','<u2').reshape(-1,8)) for d in (a,b)]),np.concatenate([vul(np.fromfile(d+'/metatile_attributes.bin','<u2')) for d in (a,b)])
def beeld(ts,blk):
    T,P,M,_=ts; h,w=blk.shape; im=np.zeros((h*16,w*16,3),np.uint8); cache={}
    for y in range(h):
        for x in range(w):
            m=int(blk[y,x])&1023
            if m not in cache:
                o=np.tile(P[0][0],(16,16,1))
                for i in range(8):
                    e=int(M[m][i]); q=T[e&1023]; q=q[:,::-1] if e>>10&1 else q; q=q[::-1] if e>>11&1 else q; yy,xx=i%4//2*8,i%2*8; z=o[yy:yy+8,xx:xx+8]; z[q>0]=P[min(e>>12,12)][q[q>0]]
                cache[m]=o
            im[y*16:y*16+16,x*16:x*16+16]=cache[m]
    return Image.fromarray(im)
def bfs(vrij,st):
    D=np.full(vrij.shape,-1); q=deque()
    for y,x in st:
        if vrij[y,x] and D[y,x]<0: D[y,x]=0; q.append((y,x))
    while q:
        y,x=q.popleft()
        for b,a in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)):
            if 0<=b<vrij.shape[0] and 0<=a<vrij.shape[1] and vrij[b,a] and D[b,a]<0: D[b,a]=D[y,x]+1; q.append((b,a))
    return D
def delen(mask,acht=False):
    lab=np.zeros(mask.shape,int); uit=[]
    for y,x in zip(*np.nonzero(mask)):
        if lab[y,x]: continue
        n=len(uit)+1; lab[y,x]=n; st=[(y,x)]; k=[]
        while st:
            b,a=st.pop(); k.append((b,a))
            for j in (-1,0,1):
                for i in (-1,0,1):
                    if (i or j) and (acht or not(i and j)):
                        c,d=b+j,a+i
                        if 0<=c<mask.shape[0] and 0<=d<mask.shape[1] and mask[c,d] and not lab[c,d]: lab[c,d]=n; st.append((c,d))
        uit.append(k)
    return uit
kop='kaart maat loop% pad bocht lussen randdicht% richels gras% trainers items verborgen omweg delen metatiles'.split(); rij=[]
for n in sys.argv[3:] or sorted(k for k in os.listdir('data/maps') if os.path.isdir('data/maps/'+k)):
    try:
        m=json.load(open(f'data/maps/{n}/map.json')); l=LAY[m['layout']]
        if len(sys.argv)<4 and m['map_type'] in ('MAP_TYPE_INDOOR','MAP_TYPE_SECRET_BASE','MAP_TYPE_NONE'): continue
        w,h=l['width'],l['height']; blk=np.fromfile(l['blockdata_filepath'],'<u2').reshape(h,w); ts=tileset(l['primary_tileset'],l['secondary_tileset'])
        beeld(ts,blk).save(f'{UIT}/{n}.png')
    except Exception as e: print('overgeslagen',n,repr(e)[:90]); continue
    gd=np.array([MB[a&255] if (a&255)<len(MB) else '' for a in ts[3]])[blk&1023]; isin=lambda *q:np.vectorize(lambda s:any(z in s for z in q))(gd)
    water=isin('WATER','OCEAN','WATERFALL','CURRENT')&~isin('SHALLOW','PUDDLE','BRIDGE','DOCK'); vrij=((blk>>10&3)==0)&~water
    ev=m.get('object_events') or []; bg=m.get('bg_events') or []; wp=m.get('warp_events') or []
    items=[(e['y'],e['x']) for e in ev if 'ITEM_BALL' in str(e.get('graphics_id'))]; verb=[(e['y'],e['x']) for e in bg if e['type']=='hidden_item']
    tr=sum(e.get('trainer_type') not in (None,'0','TRAINER_TYPE_NONE',0) for e in ev)
    rnd=np.zeros_like(vrij); rnd[:3]=rnd[-3:]=1; rnd[:,:3]=rnd[:,-3:]=1
    U=[k for k in ([[(0,x) for x in range(w) if vrij[0,x]],[(h-1,x) for x in range(w) if vrij[h-1,x]],[(y,0) for y in range(h) if vrij[y,0]],[(y,w-1) for y in range(h) if vrij[y,w-1]]]) if k]+[[(e['y'],e['x'])] for e in wp if 0<=e['y']<h and 0<=e['x']<w]
    op=vrij.copy()
    for e in wp:
        if 0<=e['y']<h and 0<=e['x']<w: op[e['y'],e['x']]=1
    best=(0,None,None)
    for i,a in enumerate(U):
        D=bfs(op,a)
        for b in U[i+1:]:
            q=[(D[c],c) for c in b if D[c]>=0]
            if q and min(q)[0]>best[0]: best=(min(q)[0],D,min(q)[1])
    pad,bocht,omw=best[0],'-','-'
    if pad:
        D,c=best[1:]; P=[c]
        while D[c]:
            y,x=c; c=next((b,a) for b,a in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)) if 0<=b<h and 0<=a<w and D[b,a]==D[y,x]-1); P.append(c)
        bocht='%.1f'%(pad/max(1,abs(P[0][0]-P[-1][0])+abs(P[0][1]-P[-1][1]))); O=bfs(op,P)
        z=[min([O[b,a] for b,a in ((y,x),(y-1,x),(y+1,x),(y,x-1),(y,x+1)) if 0<=b<h and 0<=a<w and O[b,a]>=0] or [-1]) for y,x in items+verb]; z=[q for q in z if q>=0]; omw='%.0f'%np.mean(z) if z else '-'
    lus=sum(len(k)>=6 and not any(y in(0,h-1) or x in(0,w-1) for y,x in k) for k in delen(~vrij,True))
    rij.append([n,f'{w}x{h}','%.0f'%(100*vrij.mean()),pad,bocht,lus,'%.0f'%(100*(~vrij)[rnd>0].mean()),int(isin('JUMP_').sum()),'%.0f'%(100*isin('GRASS').mean()),tr,len(items),len(verb),omw,sum(len(k)>=12 for k in delen(vrij)),len(set((blk&1023).ravel().tolist()))])
open(UIT+'/meting.tsv','w').write('\n'.join('\t'.join(map(str,q)) for q in [kop]+rij)+'\n'); print(len(rij),'kaarten')
