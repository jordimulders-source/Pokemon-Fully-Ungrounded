"""Test van de loop-ROM (make loop): steekt elke kaart dwars over (door muren en water) en probeert elke deur.
python3.11 looprom_test.py <map> <deel> <aantal delen> [MAP_X,MAP_Y]   (vier delen tegelijk: +-4 min)
<map> bevat test.gba, test.elf en intro.bin: loop-ROM met in data/scripts/debug.inc als script 1 "warp MAP_START_TOWN, 20, 20" + "waitstate"
(daarna debug.inc terugzetten); intro.bin via make_intro_state.py <rom> <uit> pokeemerald-loop.map; pokeemerald-loop.map ook in <map>.
Landingsplekken zonder terugweg (Kruinwoud onder de gaten van Kruinen) komen als DEUR in de lijst: geen fout."""
import sys,os,re,json,time,random,struct,collections
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; sys.path.insert(0,R+'tools/grounded/maptools')
import looptest as T
from looptest import *
S=sys.argv.pop(1)+'/'
T.SYM=SYM=open(S+'pokeemerald-loop.map').read(); sym=lambda n:int(re.search(r'(0x[0-9a-f]+)\s+'+n+r'\n',SYM).group(1),16)
T.SB,T.CB,T.OW=SB,CB,OW=sym('gSaveBlock1Ptr'),sym('gMain')+4,sym('CB2_Overworld')
nm=dict((l.split()[2],int(l.split()[0],16)) for l in os.popen('arm-none-eabi-nm '+S+'test.elf') if len(l.split())==3)
OBJ=nm['gObjectEvents']; LOCK=nm['sLockFieldControls']
MAPS={}
for gi,g in enumerate(G):
    for ni,n in enumerate(g):
        try: MAPS[info(n)[0]['id']]=(n,gi,ni)
        except Exception: pass
deel,van=int(sys.argv[1]),int(sys.argv[2]); alles=sorted(MAPS); mijn=alles[deel::van]
if len(sys.argv)>3: mijn=sys.argv[3].split(',')
e=Emu(S+'test.gba'); load(e,S+'intro.bin'); e.run(30)
SC=nm['Debug_EventScript_Script_1']
rom0=open(S+'test.gba','rb').read(); assert rom0[SC-0x08000000+0]==0x39,hex(rom0[SC-0x08000000])
plek=lambda:(lambda p:((e.core.memory.u8[p+4],e.core.memory.u8[p+5]),(e.core.memory.s16[p],e.core.memory.s16[p+2])))(e.core.memory.u32[SB])
veld=lambda:e.core.memory.u32[CB]&~1==OW&~1
def warp(mid,x,y):
    n,g,m=MAPS[mid]
    for i,b in enumerate(struct.pack('<BBBhh',g,m,0xff,x,y)): e.core._core.rawWrite8(e.core._core,SC+1+i,-1,b)
    load(e,S+'intro.bin'); e.run(10)
    debug_script(e,1,60)
    for _ in range(60):
        if veld() and plek()[0]==(g,m) and not e.core.memory.u8[LOCK]: break
        e.run(10)
    e.run(20); return plek()==((g,m),(x,y))
def loop(r,n):
    """n tegels rennen in richting r; geeft het aantal tegels en of het vastliep"""
    k0,p0=plek(); vast=0; pv=p0
    e.core.set_keys(KEYS[r],KEYS['B'])
    for _ in range(n*20+40):
        e.run(1); k,p=plek()
        if k!=k0: break
        d=abs(p[0]-p0[0])+abs(p[1]-p0[1])
        if d>=n: break
        vast=0 if p!=pv else vast+1; pv=p
        if vast>70: break
    e.core.set_keys(); e.run(18); return plek()
fout=0; tel=collections.Counter()
def zeg(*a): print(*a,flush=True)
D={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
OM={'UP':'DOWN','DOWN':'UP','LEFT':'RIGHT','RIGHT':'LEFT'}
t0=time.time()
for mid in mijn:
    n,g,m=MAPS[mid]; j,b=info(n); H,W=b.shape; ws=j.get('warp_events') or []; wc={(w['x'],w['y']) for w in ws}
    # 1. dwarslopen: twee rijen en twee kolommen zonder warp, van rand tot rand
    rij=[y for y in range(H) if not any((x,y) in wc for x in range(W))]; kol=[x for x in range(W) if not any((x,y) in wc for y in range(H))]
    lijn=[]
    for f in (.33,.7):
        if rij: lijn.append(('RIGHT',0,rij[int(len(rij)*f)],W-1))
        if kol: lijn.append(('DOWN',kol[int(len(kol)*f)],0,H-1))
    for r,x,y,a in lijn:
        if a<2: continue
        if not warp(mid,x,y): zeg('WARPFOUT',mid,x,y,plek()); fout+=1; e.shot(f'{S}w_{mid}.png'); continue
        k,p=loop(r,a); d=abs(p[0]-x)+abs(p[1]-y); tel['lijnen']+=1; tel['tegels']+=d
        if k!=(g,m) or d<a: zeg('LIJN',mid,r,(x,y),'wil',a,'kwam',d,'nu',k,p); fout+=1; e.shot(f'{S}l_{mid}_{r}_{x}_{y}.png')
        else:   # rand: niet van de kaart af (tenzij verbinding)
            k,p=loop(r,3)
            if k==(g,m) and not(0<=p[0]<W and 0<=p[1]<H): zeg('BUITEN',mid,p); fout+=1
    # 2. deuren
    klaar=set()
    for w in ws:
        s=(w['dest_map'],w['dest_warp_id'])
        if s in klaar or w['dest_map'] not in MAPS: continue
        klaar.add(s); ok=False; tel['deuren']+=1
        for r in ('UP','DOWN','LEFT','RIGHT'):
            dx,dy=D[r]; c=[k for k in (4,3,2,1) if all(0<=w['x']-dx*q<W and 0<=w['y']-dy*q<H and (w['x']-dx*q,w['y']-dy*q) not in wc for q in range(1,k+1))]
            if not c: continue
            if not warp(mid,w['x']-dx*c[0],w['y']-dy*c[0]): continue
            loop(r,c[0])
            if plek()[0]==(g,m): e.press(r,hold=24,after=100)
            else: e.run(100)
            if plek()[0]==MAPS[w['dest_map']][1:]: ok=True; break
            if plek()[0]==(g,m):   # pijl: vanaf de mat elke kant op
                for q in ('DOWN','LEFT','RIGHT','UP'):
                    if plek()[1]!=(w['x'],w['y']): break
                    e.press(q,hold=24,after=100)
                if plek()[0]==MAPS[w['dest_map']][1:]: ok=True; break
        if not ok: zeg('DEUR',mid,(w['x'],w['y']),'->',s,'nu',plek()); fout+=1; e.shot(f"{S}d_{mid}_{w['x']}_{w['y']}.png")
    if time.time()-t0>540: zeg('TIJD op bij',mid); break
zeg('klaar',deel,dict(tel),'fouten',fout,round(time.time()-t0),'s')
