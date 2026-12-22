import sys,re,json
sys.path.insert(0,'tools/grounded')
import battle_sim_check as c
txt=c.cpp('src/move.c'); d=json.load(open('../data.json')); used=set(m for x in d['mons'].values() for m in x['moves'])
out={}
for n,b in c.entries(txt,'MOVE_'):
    if n not in used or n in out: continue
    g=lambda f:c.field(b,f)
    ty=(re.findall(r'TYPE_(\w+)',g('type')) or ['?'])[-1]
    flags=[f for f in re.findall(r'\.(\w+) = 1\b',b)+re.findall(r'\.(\w+) = TRUE',b)]
    out[n]=dict(power=c.value(g('power') or '0'),type=ty,cat=g('category').replace('DAMAGE_CATEGORY_','')[:4],acc=c.value(g('accuracy') or '0'),pri=g('priority'),eff=g('effect').replace('EFFECT_',''),strikes=g('strikeCount'),crit=g('criticalHitStage'),flags=[f for f in flags if f in('makesContact','soundMove','slicingMove','punchingMove','bitingMove','ballisticMove','danceMove','windMove','pulseMove','healingMove')],me=re.findall(r'MOVE_EFFECT_(\w+)',b), name=(re.findall(r'\.name = .*?"(.*?)"',b) or [n])[0],desc=' '.join(re.findall(r'"([^"]*)"',b)[1:4]))
json.dump(out,open('../moves.json','w'))
from collections import Counter
print([ (n,m['power'],m['acc']) for n,m in out.items() if not isinstance(m['power'],int) or not isinstance(m['acc'],int)])
e={}
for n,m in out.items():
    if m['cat']!='STAT': e.setdefault(m['eff'],[]).append('%s:%s%s'%(n,m['power'],m['cat'][0]))
for k,v in sorted(e.items()): print(k,' '.join(v[:400]))
