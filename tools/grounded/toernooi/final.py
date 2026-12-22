"""Iedereen tegen iedereen, 10x per paar, in 5 rondes van 2 (een per kant). Elke ronde = ronde_N.pkl; opnieuw starten gaat verder."""
import tour,sets,enc,json,random,time,os,pickle,sys
W=sets.W;K=sets.ORDER;S={k:v[0] for k,v in json.load(open(W+'sets.json')).items()}
E={k:enc.enc(k,(s[0],s[1],s[2],tuple(s[3]))) for k,s in S.items()}
RONDES=int(sys.argv[1]) if len(sys.argv)>1 else 5
if __name__=='__main__':
    for R in range(RONDES):
        f=W+'ronde_%d.pkl'%R
        if os.path.exists(f): continue
        rng=random.Random(20261222+R);ref=[(i,j,g) for i in range(len(K)) for j in range(i+1,len(K)) for g in(0,1)];rng.shuffle(ref)
        jobs=[(E[K[i]],E[K[j]],rng.getrandbits(32)) if g==0 else (E[K[j]],E[K[i]],rng.getrandbits(32)) for i,j,g in ref]
        t=time.time();out=tour.runmany(jobs)
        res=[]
        for (i,j,g),x in zip(ref,out):
            o,b,h0,h1,m0,m1=x
            if g: h0,h1,m0,m1=h1,h0,m1,m0;o={1:2,2:1}.get(o,o)
            res.append((i,j,g,o,b,round(h0/max(m0,1),3),round(h1/max(m1,1),3)))
        pickle.dump(res,open(f+'.t','wb'));os.replace(f+'.t',f);print('ronde',R,'klaar',round(time.time()-t),'vast',sum(x[3]==99 for x in res),flush=True)
    res=[x for R in range(RONDES) for x in pickle.load(open(W+'ronde_%d.pkl'%R,'rb'))]
    json.dump(dict(order=K,sets=S,res=res),open(W+'result.json','w'));print('klaar',len(res))
