"""Zoekt personages in kaarten en eigen code waarvan de sprite niet in onze ROM zit: de game toont dan stil een Ninja Boy.
python3 tools/grounded/maptools/sprite_bestaat.py     (na make; leest pokeemerald.elf en .gba)"""
import re,subprocess,glob,json,os
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; os.chdir(R)
src='#include "global.h"\n#include "constants/event_objects.h"\n'; h=open('include/constants/event_objects.h').read(); N=sorted(set(re.findall(r'^\s*(OBJ_EVENT_GFX_\w+)\s*,',h,re.M)))
q=subprocess.run(['arm-none-eabi-gcc','-xc','-S','-mthumb','-mabi=apcs-gnu','-o','-','-iquote','include','-Wno-trigraphs','-DMODERN=1','-DTESTING=0','-DEMERALD','-std=gnu17','-'],input=src+'const int W[]={'+','.join(N)+'};\n',capture_output=True,text=True)
W=[int(x) for x in re.findall(r'\.(?:word|4byte)\s+(-?\d+)',q.stdout.split('W:')[-1])]; assert len(W)==len(N),(q.stderr[-500:],len(W),len(N))
NM=subprocess.run(['arm-none-eabi-nm','pokeemerald.elf'],capture_output=True,text=True).stdout; b=int(re.search(r'(\w+) \w gObjectEventGraphicsInfoPointers',NM)[1],16)-0x8000000; rom=open('pokeemerald.gba','rb').read()
leeg={n for n,w in zip(N,W) if not int.from_bytes(rom[b+4*w:b+4*w+4],'little')}; fout=0
groepen=json.load(open('data/maps/map_groups.json')); inrom={m for g in groepen['group_order'] for m in groepen[g]}
for p in sorted(glob.glob('data/maps/*/map.json')):
    j=json.load(open(p))
    if j['name'] not in inrom: continue
    for o in j.get('object_events') or []:
        if o.get('graphics_id') in leeg: print(j['name'],o['graphics_id'],o['x'],o['y']); fout+=1
for p in glob.glob('src/gym_*.c')+glob.glob('src/data/gym_*.h'):
    for n in re.findall(r'OBJ_EVENT_GFX_\w+',open(p).read()):
        if n in leeg: print(p,n); fout+=1
print(len(leeg),'sprites zitten niet in de ROM;',fout,'keer gebruikt')
