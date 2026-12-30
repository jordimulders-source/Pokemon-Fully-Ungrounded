"""Speelt de dungeons van Sielo na in de emulator: voert de reeks van de oplosser (tools/concept/kaarten/dungeons.py) echt uit, met knoppen.
python3.11 dungeontest.py <map met test.gba en intro.bin> <werkmap van spel.py> <plek> [doel]
De test-ROM: testrom.py <map> "$(python3 dungeontest.py script)". Beelden komen in <map>/<plek>_<stap>.png; eindigt met OK of FOUT.
Met OPGELOST=<plek van fuDungeons in SaveBlock1> begint de puzzel als eerder opgelost: dan moet je er zonder handelingen doorheen kunnen lopen.
Met GIF=1,2 in de omgeving komen de stappen 1 en 2 als <map>/<plek>.gif (15 fps)."""
import sys,os,re,json
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
DUN=['spoortunnel','ijsgrot','lagunegrot','kratergrot','spooktunnel','gletsjergrot','zwammenrijk']
if sys.argv[1]=='script':                                       # welke dungeon: VAR_TEMP_F wordt vooraf in het geheugen gezet
    U=sys.argv[2]; print('settrainerflag TRAINER_SIELO_EMILIO; settrainerflag TRAINER_SIELO_DEMETRIO; settrainerflag TRAINER_SIELO_LORENZO; settrainerflag TRAINER_SIELO_NOEMI; settrainerflag TRAINER_SIELO_RAMON;'+''.join(f'goto_if_eq VAR_0x8004, {i}, Dbg_Dun{i};' for i in range(7))+'end;'+''.join(f'Dbg_Dun{i}:; warp MAP_{k.upper()}, {json.load(open(f"{U}/{k}.json"))[k]["dungeon"]["begin"][0]}, {json.load(open(f"{U}/{k}.json"))[k]["dungeon"]["begin"][1]}; waitstate; end;' for i,k in enumerate(DUN))); sys.exit()
from looptest import *
import subprocess; _NM={q.split()[2]:int(q.split()[0],16) for q in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.split('\n') if len(q.split())==3}; sym=_NM.get      # ook statische variabelen
MAP,W,K=sys.argv[1:4]; Q=json.load(open(f'{W}/{K}.json'))[K]; G_=Q['dungeon']; DOEL=sys.argv[4] if len(sys.argv)>4 else next(iter(G_['reeksen'])); DX=dict(UP=(0,-1),DOWN=(0,1),LEFT=(-1,0),RIGHT=(1,0)); RN=dict(N='UP',Z='DOWN',W='LEFT',O='RIGHT')
OBJ,AV,BM=sym('gObjectEvents'),sym('gPlayerAvatar'),sym('gBackupMapLayout'); s=Loper(MAP,K); L_=None
def speler(): m=s.mem(); o=OBJ+m.u8[AV+5]*OSZ; return m.s16[o+OXY]-7,m.s16[o+OXY+2]-7
OSZ,OXY=0x24,0x10
KRT={}
def cel(x,y):
    if (x,y) not in KRT: m=s.mem(); w=m.s32[BM]; KRT[x,y]=m.u16[m.u32[BM+8]+2*((x+7)+(y+7)*w)]
    return KRT[x,y]
def vrij(x,y): return not cel(x,y)>>10&3
def dichtbij():
    j=json.load(open(R+f'data/maps/{info_n}/map.json')); return {(o['x'],o['y']) for o in j['object_events']}
def pad(z,mijd=()):
    a=speler(); v={a:None}; q=[a]
    for c in q:
        if c==z: break
        for r,(dx,dy) in DX.items():
            p=(c[0]+dx,c[1]+dy)
            if p in v or not(0<=p[0]<Q['W'] and 0<=p[1]<Q['H']) or not vrij(*p) or p in OBS or p in mijd and p!=z: continue
            h,i=cel(*c)>>12,cel(*p)>>12
            if h and i and h!=i: continue
            p=TRAP.get(p,p)                                     # ladder: je komt op de andere verdieping uit
            if p not in v: v[p]=(c,r); q.append(p)
    if z not in v: return None
    u=[]
    while v[z]: z,r=v[z]; u.append(r)
    return u[::-1]
def stap(r):
    a=speler(); doel=TRAP.get((a[0]+DX[r][0],a[1]+DX[r][1])); s.e.core.set_keys(KEYS[r])
    for i in range(40):
        s.e.run(1)
        if speler()!=a: break
    s.e.core.set_keys(); s.e.run(14)
    if doel:
        for i in range(60):
            if speler()==doel: break
            s.e.run(4)
        rust(); KRT.clear(); s.zeg(f'  ladder {a} -> {speler()}')
        if doel!=speler(): s.zeg('FOUT ladder'); return False
    return speler()!=a
def rust():
    """wachten tot er niets meer beweegt en de speler vrij is"""
    p=None; n=0; T=0
    while n<14:
        T+=1
        if T>400: s.e.shot(f'{MAP}/{K}_hangt.png'); s.zeg(f'HANGT {speler()}'); sys.exit(1)
        s.e.run(4); q=(speler(),s.mem().u8[LOCK]); n=n+1 if q==p and not q[1] else 0; p=q
def loop_(z,mijd=()):
    KRT.clear(); w=None
    for _ in range(300):
        if speler()==z: return True
        w=pad(z,mijd) if not w else w
        if not w: s.zeg(f'GEEN WEG {speler()} -> {z}'); return False
        w=w[1:] if stap(w[0]) else None
    return False
def kijk(r):
    s.e.run(8)
    m=s.mem()
    if m.u8[OBJ+m.u8[AV+5]*OSZ+0x18]&15==dict(DOWN=1,UP=2,LEFT=3,RIGHT=4)[r]: return               # staat al goed: een tik zou een stap zijn
    s.e.core.set_keys(KEYS[r]); s.e.run(3); s.e.core.set_keys(); s.e.run(16)
def a_(): s.e.run(8); s.e.core.set_keys(KEYS['A']); s.e.run(3); s.e.core.set_keys(); s.e.run(10)
def bij(pt):
    """naast een van deze punten gaan staan en ernaar kijken"""
    KRT.clear()
    best=None
    for x,y in pt:
        for r,(dx,dy) in DX.items():
            c=(x-dx,y-dy)
            if vrij(*c) and c not in STAP:
                w=pad(c,STAP)
                if w is not None and (best is None or len(w)<best[0]): best=(len(w),c,r)
    if not best: s.zeg(f'NIET BIJ {pt}'); return False
    if not loop_(best[1],STAP): return False
    kijk(best[2]); return True
LOCK=sym('sLockFieldControls'); info_n=''.join(t.capitalize() for t in K.split('_')); OBS=dichtbij(); P_=G_['punten']; st=[tuple(c) for c in G_['stap']]; STAP=set(st); TRAP={}; [TRAP.update({tuple(a):tuple(b),tuple(b):tuple(a)}) for a,b in G_['trap']]
m=s.mem(); m.u16[sym('gSpecialVar_0x8004')]=DUN.index(K); KLAAR=os.environ.get('OPGELOST')
if KLAAR: m.u32[m.u32[sym('gSaveBlock1Ptr')]+int(KLAAR,0)+4*DUN.index(K)]=1<<31|G_['blijft']
debug_script(s.e,1); s.e.run(200); m.u8[sym('sWildEncountersDisabled')]=1; rust(); s.zeg(f'begin {s.plek()} speler {speler()}'); s.e.shot(f'{MAP}/{K}_00.png'); fout=0
OPN=[int(q) for q in os.environ.get('GIF','').split(',') if q]; BEELD=[]; _run=s.e.run; stapnr=0
def _opname(n):
    for _ in range(n):
        _run(1); _opname.t+=1
        if stapnr in OPN and _opname.t%4==0: BEELD.append(s.e.img.to_pil().convert('RGB'))
_opname.t=0
if OPN: s.e.run=_opname
for i,a in enumerate(() if KLAAR else G_['reeksen'][DOEL],1):
    stapnr=i; ok=True; k=re.match(r'wissel|dicht|open|kalf|sluis|sein|plant|oogst|spoor|kar|laag|hoog|terug|spiegelkamer',a); k=k[0] if k else 'ster'; n=re.findall(r'\d+',a)
    if k in('wissel','dicht','open'): ok=bij([tuple(p[:2]) for p in P_ if p[2]==int(n[0])-1]); a_()
    elif k=='kalf': ok=bij([tuple(p[:2]) for p in P_ if p[2]==int(n[0])-1]); a_()
    elif k=='sluis': ok=bij([tuple(p[:2]) for p in P_ if p[2]==128]); a_()
    elif k=='sein': ok=bij([tuple(G_['namen'][a[4:]])]); a_()
    elif k in('plant','oogst'): ok=bij([tuple(P_[G_['namen'][a[-2:]]][:2])]); a_()
    elif k=='spoor': KRT.clear(); ok=bij([tuple(p[:2]) for p in P_ if p[2]>=128 and not vrij(*p[:2])]); a_(); s.e.run(200); [(s.e.press('A',after=40)) for _ in range(6) if s.mem().u8[LOCK]]
    elif k=='kar': ok=loop_((int(n[0]),int(n[1])),STAP)
    elif k in('laag','hoog'): ok=loop_(tuple(P_[int(n[0])-1][:2]),STAP)
    elif k=='terug': KRT.clear(); ok=loop_((int(n[0]),int(n[1])),STAP)
    elif k=='ster': ok=loop_(tuple(P_[int(n[0])][:2])); kijk(RN[a[-1]]); a_()
    elif k=='spiegelkamer':
        km=G_['kamers'][int(n[0])-1]; ok=loop_((km['x']+km['start'][0],km['y']+km['h']-1)); rust(); s.e.shot(f'{MAP}/{K}_{i:02}a.png')
        for r in km['pad']: ok&=stap(RN[r])
    s.e.run(12); s.e.shot(f'{MAP}/{K}_{i:02}m.png') if k in('kar','laag','hoog','kalf','plant','ster','spiegelkamer') else None
    rust(); s.e.shot(f'{MAP}/{K}_{i:02}.png'); s.zeg(f'{i} {a} -> {speler()} {"" if ok else "FOUT"}'); fout+=not ok
    if not ok: break
z=tuple(G_['doelen'][DOEL]); ok=not fout and loop_(z,STAP-{z}); s.e.shot(f'{MAP}/{K}_eind.png'); s.zeg(('OK' if ok else 'FOUT')+f' doel {DOEL} {z}, speler {speler()}')
if BEELD:                                                       # stilstaande beelden inkorten
    uit=[]; vast=0
    for b in BEELD:
        vast=vast+1 if uit and b.tobytes()==uit[-1].tobytes() else 0
        if vast<8: uit.append(b)
    uit=[b.resize((480,320),0).quantize(64,dither=0) for b in uit]; uit[0].save(f'{MAP}/{K}.gif',save_all=True,append_images=uit[1:],duration=67,loop=0,optimize=True)
if __name__=='__main__': sys.exit(not ok)
