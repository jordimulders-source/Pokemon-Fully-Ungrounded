import os
import sys,re,json
sys.path.insert(0,os.environ['TOERNOOI']+'/tour/tools/grounded')
import battle_sim_check as c
sp,ls,mv=c.load()
md=open('docs/concept/NAMEN.md').read()
rows=[];sec=None
for l in md.split('\n'):
    if l.startswith('## '): sec=l[3:]
    if l.startswith('|') and '.png`' in l:
        p=[x.strip() for x in l.strip('|').split('|')]; rows.append((p[0],p[1],p[2],p[3].strip('`'),sec))
out={}
def key(n):
    b=re.sub(r'\s*\(.*','',n).strip().strip('"')
    k=re.sub(r"[.' ]+",'_',b).strip('_').upper()
    m=re.search(r'\((\w+)\)',n); v=m[1].upper() if m else ''
    cand=[k+'_REGIONAL',k+'_'+v,k,k+'_HOENN'] if v in('REGIONAL',) else [k+'_'+v,k]
    if k=='DJ_ROTOM': cand=['ROTOM_DJ']
    if k in('GRIMER','MUK'): cand=[k+'_HOENN']
    if k=='SILICOBRA': cand=['SILICOBRA_REGIONAL']
    for x in cand:
        if x in sp: return x
    return '??'+n
for r in rows:
    k=key(r[0]); 
    if k.startswith('??'): print(k); continue
    d=sp[k]; nm=re.sub(r'\s*\((?!regional|cumbia|tango|samba|gaucho|Rock|Ice|Grass).*?\)','',r[0]).replace('"','')
    out[k]=dict(name=nm,sprite=r[3],sec=r[4],types=list(dict.fromkeys(d['types'])),stats=d['stats'],abilities=d['abilities'],evos=[e for e in d['evos']],moves=c.learnable(k,sp,ls,mv))
if 'alle' in sys.argv: # alle soorten en vormen in de game; vormen met gelijke stats/types/abilities en gevechtsvormen maar 1x
    txt=c.cpp('src/pokemon.c');info={}
    for n,b in c.entries(txt[txt.index('gSpeciesInfo['):],'SPECIES_'):
        info[n]=(c.field(b,'natDexNum'),(re.findall(r'\.speciesName = .*?"(.*?)"',b) or ['?'])[0],c.field(b,'frontPic'))
    X=re.compile(r'^(NONE|EGG)$|CASTFORM_(SUNNY|RAINY|SNOWY)|MIMIKYU_BUSTED|CRAMORANT_G|EISCUE_NOICE|PALAFIN_HERO|^ARCEUS_(?!NORMAL)|MINIOR_CORE|MORPEKO_HANGRY|AEGISLASH_BLADE|WISHIWASHI_SCHOOL|ZEN|CHERRIM_SUN')
    eigen=out;out={};seen=set()
    for n in sp:
        if X.search(n) or n not in info: continue
        d=sp[n];st=[x if isinstance(x,int) else int(re.findall(r'\d+',str(x))[-1]) for x in d['stats']]
        k=(info[n][0],tuple(st),tuple(sorted(set(d['types']))),tuple(d['abilities']))
        if n in eigen: out[n]=eigen[n];seen.add(k);continue
        if k in seen: continue
        seen.add(k);nm=info[n][1];rest=n[len(re.sub(r'\W+','_',nm.upper().replace("'",'').replace('é','E').replace('É','E')).strip('_')):].strip('_')
        out[n]=dict(name=nm,vorm=rest,sprite=None,pic=info[n][2],sec='bestaand',types=list(dict.fromkeys(d['types'])),stats=st,abilities=d['abilities'],evos=list(d['evos']),moves=c.learnable(n,sp,ls,mv))
json.dump(dict(mons=out,moves=mv),open('../data.json','w'))
print(len(rows),len(out)); print([k for k in out if any(not isinstance(x,int) for x in out[k]['stats'])])
ab=set(a for d in out.values() for a in d['abilities']); print(sorted(ab))
allm=set(m for d in out.values() for m in d['moves']); print(len(allm), [ (m,mv[m]['power']) for m in allm if not isinstance(mv[m]['power'],int)][:20])
