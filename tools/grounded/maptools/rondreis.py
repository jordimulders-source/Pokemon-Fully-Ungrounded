"""Loopt in de emulator de hele wereld af: elke uitgang, grot en deur van elke Sielo-kaart, heen en terug.
python3.11 rondreis.py <map met test.gba en intro.bin> <scriptnummer> <grens: kaartnamen met komma, of -> [zonder huizen: 1]
De test-ROM moet in het script trainers en wilde Pokémon uitzetten en naar de startkaart warpen."""
import sys; from looptest import *
def buiten(n): return info(n)[0]['map_type']!='MAP_TYPE_INDOOR'
CAM=lambda s:re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])','_',s).upper()
NAAM={}
for g in G:
    for n in g:
        try: NAAM[json.load(open(R+f'data/maps/{n}/map.json'))['id']]=n
        except FileNotFoundError: pass
l=Loper(sys.argv[1],'reis'+sys.argv[2]); l.stap('s'+sys.argv[2]); l.e.run(200); mijn=set(sys.argv[3].split(','))-{'-'}; gezien=set(); n_ok=0
def pijl(n,x,y):
    """pijl-warp in de eigen tegelsets van Sielo: de richting staat in het gedrag"""
    j,b=info(n); T=LAY[j['layout']]['primary_tileset']
    if 'Sielo_' not in T: return None
    m=int(b[y,x]&1023); a=np.fromfile(R+f"data/tilesets/sielo/{T.split('Sielo_')[1][:-1]}/metatile_attributes{m//512}.bin",'<u2')[m%512]&255
    return {MB[q]:r for q,r in (('MB_NORTH_ARROW_WARP','UP'),('MB_SOUTH_ARROW_WARP','DOWN'),('MB_WEST_ARROW_WARP','LEFT'),('MB_EAST_ARROW_WARP','RIGHT'))}.get(int(a))
e_=open(R+'include/constants/metatile_behaviors.h').read(); MB={q:i for i,q in enumerate(re.findall(r'\bMB_\w+',re.sub(r'//.*','',e_[e_.index('enum'):])))}
def richting(n,x,y):
    j,b=info(n); H,W=b.shape
    if pijl(n,x,y): return pijl(n,x,y)
    if not buiten(n) or j['map_type']=='MAP_TYPE_UNDERGROUND': return 'DOWN'
    return 'LEFT' if x<=8 else 'RIGHT' if x>=W-9 else 'DOWN' if y>=H-7 else 'UP'
def ga(n,w):
    """loopt naar warp w van kaart n en erdoor; geeft de nieuwe kaart"""
    x,y=w['x'],w['y']; r=richting(n,x,y); 
    if r=='UP' and not pijl(n,x,y): 
        if not l.loop((x,y+1)): return None
    else:
        buren=[(t['x'],t['y']) for t in info(n)[0]['warp_events'] if (t['dest_map'],t['dest_warp_id'])==(w['dest_map'],w['dest_warp_id']) and l.weg((t['x'],t['y']))]   # brede uitgang: elke cel is goed
        if not l.loop((x,y) if l.weg((x,y)) or not buren else buren[0]): return None
    if l.plek()[0]==n: l.e.press(r,hold=20,after=150)
    else: l.e.run(150)
    return l.plek()[0]
def bezoek(n):
    global n_ok; gezien.add(n); ws=info(n)[0]['warp_events']; klaar=set(); hier=l.plek()[1]
    todo=[w for w in ws if w['dest_map'] in NAAM]
    while todo:
        p=l.plek()[1]; todo.sort(key=lambda w:abs(w['x']-p[0])+abs(w['y']-p[1])); w=todo.pop(0); d=NAAM[w['dest_map']]
        sl=(d,w['dest_warp_id']) if buiten(d) else (d,)
        if sl in klaar: continue
        klaar.add(sl)
        if buiten(d) and (d in gezien or d not in mijn and (d.lower()>n.lower())) or not buiten(d) and len(sys.argv)>4: continue
        q=ga(n,w)
        if q!=d: l.zeg(f'FOUT {n} ({w["x"]},{w["y"]}) -> {d}: nu {l.plek()}'); l.fout+=1; l.e.shot(f'{l.m}/reis_{n}_{d}.png'); 
        if q==n or q is None: continue
        n_ok+=1
        if buiten(q) and q in mijn and q not in gezien: bezoek(q)
        # terug
        a=l.plek()[1]; tw=[t for t in info(q)[0]['warp_events'] if NAAM.get(t['dest_map'])==n]; tw.sort(key=lambda t:abs(t['x']-a[0])+abs(t['y']-a[1])); t=next((t for t in tw if ws[int(t['dest_warp_id'])]['dest_map']==w['dest_map']),None)
        if not t: l.zeg(f'geen terugweg {q} -> {n}'); l.fout+=1; return
        z=ga(q,t)
        if z!=n: l.zeg(f'FOUT terug {q} -> {n}: nu {l.plek()}'); l.fout+=1; l.e.shot(f'{l.m}/reis_{q}_{n}.png'); return
    l.zeg(f'{n} klaar')
bezoek(l.plek()[0]); l.zeg(f'gelopen {n_ok} overgangen heen en terug, fouten {l.fout}, niet bezocht {sorted(mijn-gezien)}')
