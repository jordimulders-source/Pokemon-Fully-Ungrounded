#!/usr/bin/env python3
"""Valt er in het afrobeat battle theme een noot weg? Speelt mus_fu_afro in de emulator (eerste keer plus het begin van de herhaling) en zoekt elke noot uit
verwacht.pkl (van fu_afro.py) terug op de geluidskanalen: begint hij, op tijd, en houdt hij zijn kanaal tot het einde van de noot?
Gebruik (hoofdmap): PYTHONPATH=tools/grounded/maptools python3.11 tools/grounded/fu_afro_check.py <test.gba> <intro.bin> <scriptnummer> <verwacht.pkl> [seconden]"""
import re,sys,pickle,collections
from emu import *
rom,st,k,vp=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4];sec=float(sys.argv[5]) if len(sys.argv)>5 else 132
M=open('pokeemerald.map').read();SI,TR=(int(re.search(r'(0x[0-9a-f]+)\s+%s\n'%n,M).group(1),16) for n in('gSoundInfo','gMPlayTrack_BGM'))
e=Emu(rom);load(e,st);mem=e.core.memory
e.press('START',after=30);e.press('SELECT',after=30)
for _ in range(5):e.press('DOWN',after=6)
e.press('A',after=30)
for _ in range(k-1):e.press('DOWN',after=6)
e.core.set_keys(KEYS['A']);w=lambda b,i:int.from_bytes(b[i:i+4],'little')
G=[];nu={};druk={};vol=collections.Counter()
for f in range(int(59.7275*sec)):
    if f==4:e.core.set_keys()
    e.core.run_frame();b=bytes(mem.u8[SI+80:SI+80+12*64]);n=0
    for c in range(12):
        x=b[c*64:c*64+64];d=(w(x,44)-TR)//80
        if not(x[0]&0xC7 and 0<=d<16):nu.pop(c,None);continue
        n+=1;v=(d,x[17],w(x,36),w(x,24),x[16]);p=nu.get(c)
        if p is None or v[:3]!=p['v'][:3] or v[3]>p['v'][3] or v[4]>p['v'][4]:p=nu[c]=dict(v=v,f=f,rest=v[4],eind=f,d=d,key=x[17]);G.append(p)
        p['v']=v;p['eind']=f;p['rest']=0 if x[0]&0x40 else v[4]
    vol[n]+=1
    if n>10:druk[f]=[(x['d'],x['key'],f-x['f'],x['v'][4],'na' if x['rest']==0 else '') for x in nu.values()]
print('kanalen tegelijk',max(vol),'van 12 | frames per aantal',dict(sorted(vol.items())))
V=pickle.load(open(vp,'rb'));FT=150/122;S,E=28*6,988*6;L=E-S       # frames per tik
alle=[(s,g,sp,key,wie) for s,g,sp,key,wie in V]+[(s+L,g+L,sp,key,wie) for s,g,sp,key,wie in V if s>=S]
t0=min(g['f'] for g in G);per=collections.defaultdict(list)
for g in G:per[(g['d'],g['key'])].append(g)
mis=[];vroeg=[];af=[];telt=collections.Counter()
for s,g,sp,key,wie in alle:
    t=t0+s*FT
    if t>59.7275*sec-60:continue
    q=[x for x in per[(sp,key)] if not x.get('op') and abs(x['f']-t)<=6];telt[wie]+=1
    if not q:mis.append((wie,round(s/6,1),key));continue
    x=min(q,key=lambda x:abs(x['f']-t));x['op']=1;af.append(x['f']-t)
    if x['rest']>1 and x['eind']-x['f']<(g-s)*FT-4:vroeg.append((wie,round(s/6,1),key,x['rest'],x['eind']-x['f'],round((g-s)*FT)))
print('noten gecontroleerd',sum(telt.values()),dict(telt));print('NIET GESPEELD',len(mis),mis[:12]);print('HALVERWEGE AFGEKAPT',len(vroeg),vroeg[:12])
ex=[(x['d'],x['key'],round((x['f']-t0)/FT/6,1)) for x in G if not x.get('op') and x['f']<59.7275*sec-70]
print('extra starts',len(ex),ex[:6],'| afwijking in frames',round(min(af),1),'tot',round(max(af),1))
print('meer dan 10 kanalen:',len(druk),'frames');[print('  frame',f-t0,'plek',round((f-t0)/FT/6,1),sorted(druk[f])) for f in list(druk)[::max(1,len(druk)//6)]]
