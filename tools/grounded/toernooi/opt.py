"""Zoekt per soort de beste set met echte gevechten. Schrijft na elke ronde sets.json + opt_stand.pkl; opnieuw starten gaat verder waar hij was."""
import tour,sets,enc,random,json,time,sys,os,pickle
T0=time.time();K=sets.ORDER;W=sets.W;ST=W+'opt_stand.pkl'
HERK=json.load(open(W+'start.json')) if os.path.exists(W+'start.json') else {}  # {soort:[sets]} extra kandidaten
def rank(k,l): return sorted(l,key=lambda s:-((score[(k,s)][0]+2)/(score[(k,s)][1]+4)))
def run(c,opp_n,label,rng):
    jobs=[];ref=[];EC={o:enc.enc(o,cur[o]) for o in K}
    for k in c:
        opp=[o for o in K if o!=k];rng.shuffle(opp);opp=opp[:opp_n];sd=[rng.getrandbits(32) for _ in opp]
        for s in c[k]:
            for i,o in enumerate(opp):
                a,b=enc.enc(k,s),EC[o];jobs.append((a,b,sd[i]) if i%2 else (b,a,sd[i]));ref.append((k,s,i%2))
    o=list(range(len(jobs)));rng.shuffle(o);n=bad=0
    for x in tour.runmany([jobs[i] for i in o]):
        k,s,side=ref[o[n]];n+=1
        if x[0]==99: bad+=1;VAST.append((k,s));continue
        e=score.setdefault((k,s),[0,0]);e[1]+=1;e[0]+=(1 if (x[0]==1)==bool(side) else 0) if x[0] in(1,2) else .5
    print(label,len(jobs),'gevechten',round(time.time()-T0),'s, vast',bad,flush=True)
def klaar(k,m): return [s for s in alle[k] if score.get((k,s),[0,0])[1]>=m]
def save(st):
    pickle.dump((st,cur,alle,score,VAST),open(ST+'.t','wb'));os.replace(ST+'.t',ST)
    json.dump({k:[list(cur[k])]+[[score[(k,s)][0]/score[(k,s)][1],score[(k,s)][1],list(s)] for s in rank(k,[s for s in alle[k] if (k,s) in score])[:6]] for k in K},open(W+'sets.json','w'))
if os.path.exists(ST): st,cur,alle,score,VAST=pickle.load(open(ST,'rb'))
else:
    rng=random.Random(2212);st=0;score={};VAST=[];alle={}
    for k in K:
        h=[s for s in((s[0],s[1],s[2],tuple(s[3])) for s in HERK.get(k,[])) if sets.valid(k,s)];alle[k]=h+[s for s in sets.raster(k,rng) if s not in h]
        assert alle[k],k
    cur={k:alle[k][0] for k in K}
if __name__=='__main__':
    print('soorten',len(K),'kandidaten',sum(map(len,alle.values())),'vanaf',st,flush=True)
    PLAN=[('r1',16),('r2',30),('r3',60),('m1a',16),('m1b',40),('m2a',16),('m2b',40),('m3a',16),('m3b',40)]
    for i,(lab,opp) in enumerate(PLAN):
        if i<st: continue
        rng=random.Random(100+i)
        if lab=='r1': c=alle
        elif lab=='r2': c={k:rank(k,alle[k])[:16] for k in K}
        elif lab=='r3': c={k:rank(k,klaar(k,40))[:6] for k in K}
        elif lab[-1]=='a':
            c={}
            for k in K:
                top=rank(k,klaar(k,80))[:3] or rank(k,klaar(k,1))[:3];l=[]
                for _ in range(40):
                    m=sets.mutate(k,rng.choice([top[0]]*3+top),rng)
                    if m and (k,m) not in score and not any((x[:3],set(x[3]))==(m[:3],set(m[3])) for x in l+alle[k]): l.append(m)
                    if len(l)==10: break
                c[k]=l;alle[k]=alle[k]+l
        else: c={k:rank(k,[s for s in klaar(k,1) if score[(k,s)][1]<=16][-10:])[:3]+rank(k,klaar(k,80))[:2] for k in K}
        run(c,opp,lab,rng)
        for k in K:
            q=klaar(k,{'r1':1,'r2':40}.get(lab,56)) or klaar(k,1)
            if q: cur[k]=rank(k,q)[0]
        save(i+1)
    print('klaar',round(time.time()-T0))
