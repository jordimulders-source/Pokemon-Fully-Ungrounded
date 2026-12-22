import tour,sets,enc,random,json,time,sys
T0=time.time(); TEST=len(sys.argv)>1
rng=random.Random(2212); K=sets.ORDER
cur={}; pool={k:sets.gen(k,rng,16) for k in K}
for k in K: cur[k]=pool[k][0]
score={}  # (k,set)->[punten,n]
def stage(cands,opp_n,label,field):
    """cands: {k:[sets]}; iedere kandidaat tegen dezelfde opp_n tegenstanders, afwisselend van kant"""
    jobs=[];ref=[]
    for k in cands:
        opp=[o for o in K if o!=k]; rng.shuffle(opp); ops=(opp*3)[:opp_n]; seeds=[rng.getrandbits(32) for _ in ops]
        for s in cands[k]:
            for i,o in enumerate(ops):
                a,b=enc.enc(k,s),enc.enc(o,field[o])
                jobs.append((a,b,seeds[i]) if i%2 else (b,a,seeds[i])); ref.append((k,s,i%2))
    order=list(range(len(jobs))); rng.shuffle(order)
    r=tour.runmany([jobs[i] for i in order],progress=False)
    bad=0
    for i,x in zip(order,r):
        k,s,side=ref[i]; o=x[0]
        if o==99: bad+=1; continue
        p=(1 if (o==1)==bool(side) else 0) if o in(1,2) else .5
        e=score.setdefault((k,s),[0,0]); e[0]+=p; e[1]+=1
    print(label,len(jobs),'gevechten',round(time.time()-T0),'s, vast',bad,flush=True)
def rank(k,l): return sorted(l,key=lambda s:-((score[(k,s)][0]+2)/(score[(k,s)][1]+4)))
def save(): json.dump({k:[list(cur[k])]+[[score[(k,s)][0]/score[(k,s)][1],score[(k,s)][1],list(s)] for s in rank(k,[s for q,s in score if q==k])[:6]] for k in K},open('sets.json','w'))
if __name__=='__main__':
    a,b=(6,6) if TEST else (24,48)
    stage(pool,a,'ronde1',cur)
    for k in K: cur[k]=rank(k,pool[k])[0]
    save()
    if TEST: sys.exit()
    stage({k:rank(k,pool[k])[:5] for k in K},b,'ronde2',cur)
    allc={k:list(pool[k]) for k in K}
    for k in K: cur[k]=rank(k,rank(k,pool[k])[:5])[0]
    save()
    for it in range(3):
        new={}
        for k in K:
            top=rank(k,[s for s in allc[k] if score[(k,s)][1]>=b])[:3]; l=[]
            for t in range(40):
                m=sets.mutate(k,rng.choice([top[0]]*3+top),rng)
                if m and (k,m) not in score and m not in l and not any((x[0],x[1],x[2],sorted(x[3]))==(m[0],m[1],m[2],sorted(m[3])) for x in l+allc[k]): l.append(m)
                if len(l)==9: break
            new[k]=l
        stage(new,24,'mutatie%da'%it,cur)
        fin={}
        for k in K:
            allc[k]+=new[k]
            fin[k]=rank(k,new[k])[:3]+rank(k,[s for s in allc[k] if s not in new[k] and score[(k,s)][1]>=b])[:2]
        stage(fin,b,'mutatie%db'%it,cur)
        for k in K: cur[k]=rank(k,[s for s in allc[k] if score[(k,s)][1]>=b])[0]
        save()
    print('klaar',round(time.time()-T0))
