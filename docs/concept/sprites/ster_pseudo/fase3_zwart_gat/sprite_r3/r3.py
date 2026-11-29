# r3: vanaf sprite_r2. Lijfzone (bol, nek, dijen) opnieuw uit het model op een gelijkmatige afbeelding (resample.py);
# buiten de zone diff 0. Zie NOTITIES.md.
import numpy as np, sys, px, resample as RS; from PIL import Image
TW=float(sys.argv[1]) if len(sys.argv)>1 else 0.5; TO=float(sys.argv[2]) if len(sys.argv)>2 else 0.45; OUT=sys.argv[3] if len(sys.argv)>3 else 'sprite_r3'
r2=np.array(Image.open('../sprite_r2/sprite_r2.png')); s=r2.copy(); H,W=s.shape
st=np.load('../sprite_r1/kaal_00_stuk.npy'); LIJF=6
def inzone(y,x):
    if st[y,x] not in (0,LIJF): return False                  # scherven blijven
    if any(0<=y+dy<64 and 0<=x+dx<64 and r2[y+dy,x+dx] and st[y+dy,x+dx] not in (0,LIJF) for dy in (-1,0,1) for dx in (-1,0,1)):
        return False                                           # en het gat rond elke scherf blijft (geen samensmelten)
    if 22<=y<=30 and 24<=x<=30: return True                   # nek
    if 31<=y<=54 and 18<=x<=41: return True                   # bol + dijen
    if 29<=y<=30 and 18<=x<=30: return True
    return False
ZONE=[(y,x) for y in range(H) for x in range(W) if inzone(y,x)]
def toon(g,l):
    T={'N':((35,2),(52,3),(95,4),(999,5)),'O':((70,6),(140,7),(195,8),(999,8)),'W':((150,10),(205,11),(999,12))}[g]
    for t,i in T:
        if l<t: return i
V={p:RS.venster(*p) for p in ZONE}
for p in ZONE:
    v=V[p]; a=lambda g:v.get(g,(0,0))[0]
    if a('.')>=0.5: s[p]=0; continue
    if a('W')>=TW: s[p]=toon('W',v['W'][1]); continue
    o=a('O')+a('A')
    if o>=TO: s[p]=toon('O',v['O'][1] if 'O' in v else 60); continue
    if a('N')>a('Z'): s[p]=toon('N',v['N'][1]); continue
    s[p]=1
# Brug: een pixel met >=0.2 W (of O) die tussen twee sterke W- (O-)pixels aan tegenovergestelde kanten ligt, wordt W (O): zo breken
# dunne modelbogen (<1 px op 64-maat) niet in streepjes. Alleen gaten dichten, geen verbreding.
ZS=set(ZONE)
def sterk(q,grp): return q in ZS and ((grp=='W' and s[q] in (10,11,12)) or (grp=='O' and s[q] in (6,7,8)))
for grp,idx in (('W',None),('O',None)):
    nieuw=[]
    for p in ZONE:
        if s[p]==0 or sterk(p,grp): continue
        v=V[p]; c=v.get(grp,(0,0))[0]+(v.get('A',(0,0))[0] if grp=='O' else 0)
        if c<0.2: continue
        y,x=p; nb=[(y+dy,x+dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and sterk((y+dy,x+dx),grp)]
        # alleen een echt gat in een lijn: sterke pixels aan twee TEGENOVERGESTELDE kanten
        if any(sterk((y+dy,x+dx),grp) and sterk((y-dy,x-dx),grp) for dy,dx in ((0,1),(1,0),(1,1),(1,-1))): nieuw.append(p)
    for p in nieuw:
        v=V[p]; s[p]=toon('W',v['W'][1]) if grp=='W' else toon('O',v['O'][1] if 'O' in v else 60)
    print('brug',grp,len(nieuw))
# Buitenlijn van lijfdelen (dijen, nek) zoals in r1: randpixel (grenst aan transparant) aan de schaduwkant -> zwart,
# lichtkant een tint donkerder (min. 2).
k0=s.copy()
for (y,x) in ZONE:
    if k0[y,x] not in (2,3,4,5): continue
    nb=[(dy,dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and 0<=y+dy<H and 0<=x+dx<W and k0[y+dy,x+dx]==0]
    if not any(abs(dy)+abs(dx)==1 for dy,dx in nb): continue
    if sum(dy+dx for dy,dx in nb)>0: s[y,x]=1
    else: s[y,x]=max(2,k0[y,x]-1)
np.save(OUT+'_rauw.npy',s)
pal=Image.open('../sprite_r2/sprite_r2.png').getpalette()[:48]
im=Image.fromarray(s.astype('uint8'),'P'); im.putpalette(pal); im.save(OUT+'.png',transparency=0)
exp={g:sum(V[p].get(g,(0,0))[0] for p in ZONE) for g in 'WOA'}
print('zone',len(ZONE),'W',np.isin(s[tuple(zip(*ZONE))],[10,11,12]).sum(),'verwacht %.0f'%exp['W'],'O',np.isin(s[tuple(zip(*ZONE))],[6,7,8]).sum(),'verwacht %.0f'%(exp['O']+exp['A']))
