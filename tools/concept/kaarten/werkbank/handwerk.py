"""Zet de aanpassingen uit de kaartenwerkbank in de game en onthoudt ze in handwerk.json.
  handwerk.py verwerk <bestand van db_list as_file, collectie aanpassing>   nieuwe aanpassingen van Jordi doorvoeren en onthouden
  handwerk.py                                                      alles uit handwerk.json opnieuw toepassen (doet sielo_wereld.py zelf aan het eind)
Een cel wordt onthouden met de vingerafdruk van zijn tegel (uiterlijk + gedrag), dus hernummerde tegelsets zijn geen probleem."""
import sys,os,json,collections,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import maak_data as M                                       # zet ook de werkmap op de hoofdmap van de repo
BRON=M.HIER+'/handwerk.json'
kaart=lambda m:json.load(open(f'data/maps/{m}/map.json'))
def laag(m): l=M.LAY[kaart(m)['layout']]; return l,np.fromfile(l['blockdata_filepath'],'<u2')
def vinger(l,_c={}):
    k=(l['primary_tileset'],l['secondary_tileset'])
    if k not in _c: _c[k]=M.vingers(M.tileset(*k))
    return _c[k]
def bereik(c,W,wa):
    """loopbaar gebied vanaf alle uitgangen; zelfde regels als de game (hoogte 0 en 15 passen overal, water 1 <-> 3)"""
    st=[(w['x'],w['y']) for w in wa]; z=set(st); H=len(c)//W
    for x,y in st:
        a=int(c[y*W+x])>>12
        for X,Y in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if (X,Y) in z or not(0<=X<W and 0<=Y<H): continue
            v=int(c[Y*W+X]); b=v>>12
            if v>>10&3 or a not in(0,15) and b not in(0,15) and a!=b and {a,b}!={1,3}: continue
            z.add((X,Y)); st.append((X,Y))
    return z
def toepassen(m,q):
    """q: cellen {'x,y': [vingerafdruk, dicht, hoogte]}, ev [{g,scr,vl,van,naar}]; geeft meldingen terug"""
    uit=[]; j=kaart(m); l,c=laag(m); W=l['width']; voor=bereik(c,W,j['warp_events']); n=c.copy(); nr={f:i for i,f in reversed(list(enumerate(vinger(l))))}
    for k,(f,d,h) in q.get('cellen',{}).items():
        x,y=map(int,k.split(','))
        if not(0<=x<W and 0<=y<l['height']): uit.append(f'{m} {k}: valt buiten de kaart'); continue
        if f not in nr: uit.append(f'{m} {k}: tegel bestaat niet meer in de tegelset'); continue
        oud=int(c[y*W+x]); i=oud&1023 if vinger(l)[oud&1023]==f else nr[f]; n[y*W+x]=i|d<<10|h<<12
    vuil=False
    for e in q.get('ev',()):
        zelfde=lambda o,p:o['graphics_id']==e['g'] and o['script']==e['scr'] and str(o['flag'])==e['vl'] and [o['x'],o['y']]==p
        o=next((o for o in j['object_events'] if zelfde(o,e['van'])),None)
        if o is None:
            if not any(zelfde(o,e['naar']) for o in j['object_events']): uit.append(f"{m} {e['g']} op {e['van']}: niet meer gevonden")
            continue
        o['x'],o['y']=e['naar']; h=int(n[o['y']*W+o['x']])>>12; o['elevation']=3 if h==1 else h; vuil=True
    na=bereik(n,W,j['warp_events']); kwijt=[p for p in voor-na if not n[p[1]*W+p[0]]>>10&3]
    if kwijt: uit.append(f'{m}: {len(kwijt)} cellen niet meer bereikbaar, o.a. {sorted(kwijt)[:6]}')
    for o in j['object_events']:
        if n[o['y']*W+o['x']]>>10&3 and not c[o['y']*W+o['x']]>>10&3: uit.append(f"{m}: {o['graphics_id']} op {o['x']},{o['y']} staat nu in een dichte cel")
        p=(o['x'],o['y']); buur={(p[0]+a,p[1]+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0))}
        if any(b in voor for b in buur|{p}) and not any(b in na for b in buur|{p}): uit.append(f"{m}: {o['graphics_id']} op {p} is niet meer bereikbaar")
    if (n!=c).any(): n.astype('<u2').tofile(l['blockdata_filepath'])
    if vuil: open(f'data/maps/{m}/map.json','w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
    return uit
def alles():
    uit=[]
    for m,q in (json.load(open(BRON)) if os.path.exists(BRON) else {}).items(): uit+=toepassen(m,q)
    return uit
def docs(p):
    """bestand van db_list met as_file: per regel een document {id, data, version, ...}"""
    return [q['data'] for q in (json.loads(r) for r in open(p,encoding='utf8') if r.strip()) if 'data' in q]
def verwerk(p):
    B=json.load(open(BRON)) if os.path.exists(BRON) else {}; uit=[]
    for d in docs(p):
        m=d['map']; l,c=laag(m)
        if M.basis(kaart(m)['layout'])!=d['basis']: uit.append(f"{m}: OVERGESLAGEN, gemaakt op een andere versie van de kaart ({d['basis']})"); continue
        v=vinger(l); W=l['width']; q=dict(cellen={f'{int(i)%W},{int(i)//W}':[v[int(w)&1023],int(w)>>10&3,int(w)>>12] for i,w in d.get('cellen',{}).items()},ev=d.get('ev',[]))
        uit+=toepassen(m,q); b=B.setdefault(m,dict(cellen={},ev=[])); b['cellen'].update(q['cellen'])
        for e in q['ev']:                                   # iemand die al eens verplaatst is: de eerste plek blijft het vertrekpunt
            o=next((o for o in b['ev'] if (o['g'],o['scr'],o['vl'],o['naar'])==(e['g'],e['scr'],e['vl'],e['van'])),None)
            if o: o['naar']=e['naar']
            else: b['ev'].append({k:e[k] for k in ('g','scr','vl','van','naar')})
        print(m,len(q['cellen']),'cellen,',len(q['ev']),'verplaatst')
    json.dump(B,open(BRON,'w'),ensure_ascii=False,indent=1,sort_keys=True); return uit
if __name__=='__main__':
    for r in (verwerk(sys.argv[2]) if sys.argv[1:2]==['verwerk'] else alles()): print('LET OP',r)
