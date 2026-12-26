#!/usr/bin/env python3
"""Meet waar de ROM-ruimte in zit, uit pokeemerald.elf (eerst make). python3 tools/grounded/ruimte.py
Per onderdeel: aantal en KB; onderaan de gemiddelde kosten per eigen Pokémon, per Sielo-kaart en per nummer (invoer voor RUIMTEBEGROTING.md)."""
import subprocess,re,json,os,collections
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../..')+'/'
rom=[]
for l in subprocess.run(['arm-none-eabi-nm','-n','-S',R+'pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines():
    q=l.split()
    if q[0].startswith(('08','09')) and len(q)>=3: rom.append((int(q[0],16),int(q[1],16) if len(q)==4 else 0,q[-1]))
m=open(R+'pokeemerald.map').read(); eind=int(re.search(r'(0x[0-9a-f]+)\s+__rom_end = ',m).group(1),16)
adr=sorted({a for a,_,_ in rom}|{eind}); volg=dict(zip(adr,adr[1:])); gr={}                 # assemblersymbolen zonder maat: tot het volgende symbool
for a,s,n in rom:
    if a<eind: gr[n]=max(s,0) or volg.get(a,a)-a
S=lambda f:(sum(1 for n in gr if f(n)),sum(v for n,v in gr.items() if f(n)))
fu=[re.sub(r'[^A-Za-z0-9]','',x) for x in re.findall(r'^\| *([^|]+?) *\|',open(R+'docs/concept/NAMEN.md').read(),re.M)]
O=dict(voorplaat=r'gMonFrontPic_',rug=r'gMonBackPic_',icoon=r'gMonIcon_',cry=r'Cry_',overworld=r'gObjectEventPic_',tilesets=r's(Tiles|Metatiles|Attributes|Palettes)_Sielo_',kaartdata=r'.*(_Layout_Blockdata|_Layout_Border|_MapBlockdata|_MapBorder)$',muziek=r'(mus|se|ph)_\w+$|\w+_[0-9]+$',samples=r'DirectSoundWaveData_')
for k,rx in O.items():
    c=re.compile(rx); n,b=S(lambda q:bool(c.match(q))); print(f'{k:12}{n:6}{b/1024:10.0f} KB')
cr=[v for n,v in gr.items() if re.match(r'Cry_\w+$',n) and any(f and f in n for f in fu)]
ks=[n for n in gr if re.match(r's(Tiles|Metatiles|Attributes)_Sielo_',n)]; groot=sum(gr[n] for n in ks)
print(f'gemiddeld: eigen cry {sum(cr)/max(len(cr),1)/1024:.1f} KB ({len(cr)}), per eigen tileset {groot/max(len([n for n in ks if "_Metatiles_" in "_"+n[1:]]),1)/1024:.1f} KB')
print('totaal gebruikt %.2f MB, vrij %.2f MB'%((eind-0x8000000)/2**20,(0xA000000-eind)/2**20)); json.dump(gr,open('/tmp/rom_symbolen.json','w'))
