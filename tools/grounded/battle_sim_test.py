"""Speelt in de battle sim één Random Singles-gevecht van begin tot eind (mGBA, python3.11).
Gebruik: make battlesim -j8; cd <lege map>; python3.11 tools/grounded/battle_sim_test.py
Uitvoer: tekstlog van het gevecht op stdout + log.txt, screenshots f*.png bij wissels/flauwvallen, zz_after.png.
Kiest willekeurige moves; bij flauwvallen de eerstvolgende Pokémon met HP (rustig, niet tijdens het overvloeien drukken)."""
import sys, subprocess, re
sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/tools/grounded/maptools')
from emu import Emu
R='/home/user/Pokemon-Fully-Ungrounded/'
syms={}
for l in subprocess.run(['arm-none-eabi-nm',R+'pokeemerald-sim.elf'],capture_output=True,text=True).stdout.splitlines():
    p=l.split()
    if len(p)==3: syms[p[2]]=int(p[0],16)
cm={}
for l in open(R+'charmap.txt',encoding='utf-8'):
    mm=re.match(r"^'(.+)'\s*=\s*([0-9A-F]{2})\s*$",l)
    if mm and len(mm.group(1))<=2: cm.setdefault(int(mm.group(2),16),mm.group(1).replace("\\'","'"))
cm[0]=' '
def dec(a):
    s=''; 
    for i in range(300):
        b=m.u8[a+i]
        if b==0xFF: break
        if b in (0xFE,0xFA,0xFB): s+=' '; continue
        if b>=0xF7: continue
        s+=cm.get(b,'?')
    return re.sub(' +',' ',s).strip()
e=Emu(R+'pokeemerald-sim.gba'); m=e.core.memory
def cb2(): return m.u32[syms['gMain']+4] & ~1
SIM=syms['MainCB2_Sim']&~1; PARTY=syms['CB2_UpdatePartyMenu']&~1
P=syms['gParties']
def hp(side): return [m.u16[P+side*600+i*100+86] for i in range(6)]
def mx(side): return [m.u16[P+side*600+i*100+88] for i in range(6)]
e.run(400)
for i in range(40):
    if cb2()==SIM: break
    e.press('START' if i%2 else 'A', after=40)
e.run(60)
e.press('A',after=10)   # Random Singles
for i in range(30): e.run(20)
print('start: speler', list(zip(hp(0),mx(0))), 'tegenstander', list(zip(hp(1),mx(1))))
inparty=False; entries=0; STOP=999
log=[]; last=''; frames=0; partyhits=0; k=0; shotn=0
while True:
    k+=1
    if cb2()==PARTY and not inparty:
        inparty=True; entries+=1
        print('PARTYMENU binnen, keer', entries, flush=True)
    if cb2()!=PARTY: inparty=False
    if cb2()==PARTY:
        partyhits+=1
        if partyhits>30: print('VAST IN PARTYMENU'); e.shot('vast.png'); break
        e.run(30)
        h=hp(0); alive=[i for i in range(1,6) if h[i]>0]
        tgt=alive[(partyhits-1)%len(alive)] if alive else 1
        for _ in range(tgt): e.press('DOWN',after=20)
        e.press('A',after=40); e.press('A',after=10)
        for w in range(60):
            if cb2()!=PARTY: break
            e.run(10)
        continue
    import random
    if last.startswith('TYPE/'):
        e.press(random.choice(['UP','DOWN','LEFT','RIGHT','A']),hold=2,after=8)
    e.press('A',hold=2,after=8)
    t=dec(syms['gDisplayedStringBattle'])
    if t and t!=last:
        last=t; log.append(t); print('>',t, flush=True)
        if any(w in t for w in ('fainted','sent out','Go!','defeated','won','lost','out of')) and shotn<40:
            shotn+=1; e.shot(f'f{shotn:02d}.png')
    if cb2()==SIM: break
    if k>20000: print('TIMEOUT'); break
print('einde na',k,'stappen; outcome', m.u8[syms['gBattleOutcome']], 'party-menu', partyhits)
e.run(120); e.shot('zz_after.png')
open('log.txt','w').write('\n'.join(log))
