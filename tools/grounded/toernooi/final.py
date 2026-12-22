"""93.160 gevechten: elk paar 10x, 5x aan elke kant."""
import tour,sets,enc,json,random,time,sys
from multiprocessing import Pool
K=sets.ORDER;S={k:v[0] for k,v in json.load(open('sets.json')).items()}
E={k:enc.enc(k,(s[0],s[1],s[2],tuple(s[3]))) for k,s in S.items()}
for k,s in S.items(): assert sets.valid(k,(s[0],s[1],s[2],tuple(s[3]))),(k,s)
rng=random.Random(20261222);ref=[(i,j,g) for i in range(len(K)) for j in range(i+1,len(K)) for g in range(10)]
rng.shuffle(ref)
if len(sys.argv)>1: ref=ref[:int(sys.argv[1])]
jobs=[(E[K[i]],E[K[j]],rng.getrandbits(32)) if g%2==0 else (E[K[j]],E[K[i]],rng.getrandbits(32)) for i,j,g in ref]
t=time.time();out=[];parts=[jobs[a:a+100] for a in range(0,len(jobs),100)]
with Pool(4) as p:
    for n,r in enumerate(p.imap(tour.run,parts)):
        out+=r
        if n%100==0: print(len(out),len(jobs),round(time.time()-t),flush=True)
res=[]
for (i,j,g),x in zip(ref,out):
    o,t_,h0,h1,m0,m1=x; 
    if g%2: h0,h1,m0,m1=h1,h0,m1,m0; o={1:2,2:1}.get(o,o)
    res.append((i,j,g,o,t_,round(h0/max(m0,1),3),round(h1/max(m1,1),3)))
json.dump(dict(order=K,sets=S,res=res),open('result.json','w'));print('klaar',len(res),round(time.time()-t))
