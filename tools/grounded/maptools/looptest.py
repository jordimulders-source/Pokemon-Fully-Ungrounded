"""Loopt zelf over kaarten in de emulator (zoekt de weg met de echte botsing en hoogtes) en controleert warps.
python3.11 looptest.py <map met test.gba en intro.bin> <naam> stap stap ...
Stappen: s3 = debug-script 3 (DBG=2 in de omgeving telt er 2 bij op, zodat meer tests één ROM delen); x,y = daarheen lopen; =MAP_X = controle dat je op die kaart bent; shot:naam; A3 = 3x A; UP/DOWN/LEFT/RIGHT[xN]; w60 = wachten"""
import sys,os,re,json,numpy as np
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; sys.path.insert(0,R+'tools/grounded/maptools')
from emu import *
G=json.load(open(R+'data/maps/map_groups.json')); G=[G[g] for g in G['group_order']]; LAY={l['id']:l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if 'id' in l}
SYM=open(R+'pokeemerald.map').read(); sym=lambda n:int(re.search(r'(0x[0-9a-f]+)\s+'+n+r'\n',SYM).group(1),16)
SB,CB,OW=sym('gSaveBlock1Ptr'),sym('gMain')+4,sym('CB2_Overworld'); SH={}
def info(n):
    if n not in SH:
        j=json.load(open(R+f'data/maps/{n}/map.json')); l=LAY[j['layout']]; SH[n]=(j,np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']))
    return SH[n]
class Loper:
    def __init__(s,map_,naam): s.m,s.naam=map_,naam; s.e=Emu(map_+'/test.gba'); load(s.e,map_+'/intro.bin'); s.e.run(30); s.fout=0
    def mem(s): return s.e.core.memory
    def plek(s): m=s.mem(); p=m.u32[SB]; return G[m.u8[p+4]][m.u8[p+5]],(m.s16[p],m.s16[p+2])
    def veld(s): return s.mem().u32[CB]&~1==OW&~1
    def weg(s,z):
        n,a=s.plek(); j,b=info(n); H,W=b.shape; dicht={(o['x'],o['y']) for o in j['object_events']}|{(q['x'],q['y']) for q in j['warp_events']}; dicht.discard(z); van={a:None}; q=[a]
        for c in q:
            if c==z: break
            for r,dx,dy in (('UP',0,-1),('DOWN',0,1),('LEFT',-1,0),('RIGHT',1,0)):
                p=(c[0]+dx,c[1]+dy)
                if p in van or p in dicht or not(0<=p[0]<W and 0<=p[1]<H) or b[p[1],p[0]]>>10&3: continue
                h,i=b[c[1],c[0]]>>12,b[p[1],p[0]]>>12
                if h and i and h!=i: continue
                van[p]=(c,r); q.append(p)
        if z not in van: return None
        u=[]
        while van[z]: z,r=van[z]; u.append(r)
        return u[::-1]
    def loop(s,z):
        n0=s.plek()[0]
        for _ in range(500):
            n,p=s.plek()
            if n!=n0 or p==z: return True
            w=s.weg(z)
            if not w: s.zeg(f'GEEN WEG {n} {p} -> {z}'); s.fout+=1; return False
            k=1
            while k<len(w) and w[k]==w[0] and k<8: k+=1
            s.e.core.set_keys(KEYS[w[0]],KEYS['B'])
            for _ in range(8*k+24):
                s.e.run(1); q=s.plek()
                if q[0]!=n or abs(q[1][0]-p[0])+abs(q[1][1]-p[1])>=k: break
            s.e.core.set_keys(); s.e.run(6)
            if s.plek()==(n,p):
                s.stil=getattr(s,'stil',0)+1
                if s.stil>6: s.zeg(f'VAST {n} {p} -> {z}'); s.fout+=1; s.stil=0; s.e.shot(f'{s.m}/{s.naam}_vast.png'); return False
            else: s.stil=0
        return False
    def zeg(s,t): print(f'[{s.naam}] {t}',flush=True)
    def stap(s,t):
        if t[0]=='s' and t[1:].isdigit(): debug_script(s.e,int(t[1:])+int(os.environ.get('DBG',0))); s.e.run(60)
        elif re.fullmatch(r'-?\d+,-?\d+',t):
            z=tuple(map(int,t.split(','))); s.loop(z); s.e.run(90)
            j,b=info(s.plek()[0]); 
        elif t[0]=='=':
            n,p=s.plek(); ok=n==t[1:]; s.fout+=not ok; s.zeg(('ok  ' if ok else 'FOUT ')+f'{t[1:]}: nu {n} {p}')
            if not ok: s.e.shot(f'{s.m}/{s.naam}_fout.png')
        elif t.startswith('shot:'): s.e.shot(f'{s.m}/{t[5:]}.png')
        elif t[0]=='w' and t[1:].isdigit(): s.e.run(int(t[1:]))
        elif t=='pos': s.zeg(str(s.plek()))
        elif t[0] in 'AB' and t[1:].isdigit():
            for _ in range(int(t[1:])): s.e.press(t[0],after=40)
        else: k,_,n=t.partition('x'); s.e.press(k,hold=16*int(n or 1),after=60)
if __name__=='__main__':
    l=Loper(sys.argv[1],sys.argv[2])
    for t in sys.argv[3:]: l.stap(t)
    l.zeg(f'klaar, fouten: {l.fout}')
