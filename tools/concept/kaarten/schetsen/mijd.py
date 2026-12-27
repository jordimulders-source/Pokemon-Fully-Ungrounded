"""python3 mijd.py <repo-map> <kaart ...>: per route: minste graspassen en of je alle trainers kunt mijden, tussen elk paar uitgangen (verste paar gerapporteerd)"""
import json,sys,re,numpy as np,heapq
import os,tempfile
root=sys.argv[1]; ns=sys.argv[2:]
src=open(os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../../grounded/maptools/kaartmeting.py')).read().split("kop='kaart")[0]
sys.argv=['x',root,tempfile.mkdtemp()]; exec(src)
DR={'DOWN':(0,1),'UP':(0,-1),'LEFT':(-1,0),'RIGHT':(1,0)}
for n in ns:
    m=json.load(open(f'data/maps/{n}/map.json')); l=LAY[m['layout']]; w,h=l['width'],l['height']; blk=np.fromfile(l['blockdata_filepath'],'<u2').reshape(h,w); ts=tileset(l['primary_tileset'],l['secondary_tileset'])
    gd=np.array([MB[a&255] if (a&255)<len(MB) else '' for a in ts[3]])[blk&1023]; isin=lambda *q:np.vectorize(lambda s:any(z in s for z in q))(gd)
    water=isin('WATER','OCEAN','WATERFALL','CURRENT')&~isin('SHALLOW','PUDDLE','BRIDGE','DOCK'); vrij=((blk>>10&3)==0)&~water; gras=isin('GRASS'); el=blk>>12
    wp=m.get('warp_events') or []; 
    for e in wp:
        if 0<=e['y']<h and 0<=e['x']<w: vrij[e['y'],e['x']]=1
    sight=np.zeros_like(vrij); nt=0; lic=set()
    for e in m['object_events'] or []:
        if e.get('trainer_type') in (None,'0','TRAINER_TYPE_NONE',0): continue
        nt+=1; x,y=e['x'],e['y']; lic.add((y,x)); mt=e['movement_type']; ds=[k for k in DR if k in mt] or list(DR)
        try: s=int(e['trainer_sight_or_berry_tree_id'])
        except: s=3
        for k in ds:
            for i in range(1,s+1):
                a,b=x+DR[k][0]*i,y+DR[k][1]*i
                if not(0<=a<w and 0<=b<h) or not vrij[b,a]: break
                sight[b,a]=1
    for y,x in lic: vrij[y,x]=0
    ar=[(e['y'],e['x']) for e in wp if 0<=e['y']<h and 0<=e['x']<w]
    U=[k for k in ([(0,x) for x in range(w) if vrij[0,x]],[(h-1,x) for x in range(w) if vrij[h-1,x]],[(y,0) for y in range(h) if vrij[y,0]],[(y,w-1) for y in range(h) if vrij[y,w-1]]) if k]
    if len(U)<2: U+= [[a] for a in ar]
    def dijk(st,kost):
        D={}; q=[(0,0,c) for c in st if vrij[c]]; heapq.heapify(q)
        while q:
            k,d,c=heapq.heappop(q)
            if c in D: continue
            D[c]=(k,d)
            for dy,dx,J in ((1,0,'MB_JUMP_SOUTH'),(-1,0,'MB_JUMP_NORTH'),(0,1,'MB_JUMP_EAST'),(0,-1,'MB_JUMP_WEST')):
                b,a=c[0]+dy,c[1]+dx
                if 0<=b<h and 0<=a<w and gd[b,a]==J: b+=dy; a+=dx
                if 0<=b<h and 0<=a<w and vrij[b,a] and (b,a) not in D: heapq.heappush(q,(k+int(kost[b,a]),d+1,(b,a)))
        return D
    best=None
    for i,A in enumerate(U):
        for B in U[i+1:]:
            G=dijk(A,gras); T=dijk(A,sight); r=[G[c] for c in B if c in G]; t=[T[c] for c in B if c in T]
            if r: z=(min(r)[1],min(r)[0],min(t)[0]); best=max(best,z) if best else z
    print(n,f'{w}x{h}','trainers',nt,'| verste paar: stappen',best and best[0],'minst gras',best and best[1],'zichtcellen verplicht',best and best[2])
