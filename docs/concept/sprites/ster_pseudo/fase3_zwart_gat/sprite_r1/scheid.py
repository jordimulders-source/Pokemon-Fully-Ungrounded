# Stap 6: losse scherven los houden. In het model ligt tussen elk los stuk (scherf, lijf) een gat; na de reductie raken
# sommige stukken elkaar (8-buren). Raakt een scherf het lijf (met kop), dan wijkt de scherf (het lijf ligt ervoor).
# Tussen twee scherven: worden de contactpixels van het stuk dat er het minst (relatief) door
# verliest transparant, tot er overal een gat van >=1 px ligt. Er wordt niets bijgetekend.
# Uit: scheid_<T>.npy (indexen), scheid_<T>.txt (welke pixels).
import numpy as np, sys
T=sys.argv[1]; st=np.load('kaal_%s_stuk.npy'%T); k=np.load('kleur_%s.npy'%T).copy(); H,W=k.shape
log=[]
LIJF=np.bincount(st[k>0]).argmax()
for ronde in range(10):
    con={}
    for y in range(H):
        for x in range(W):
            if not k[y,x]: continue
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    yy,xx=y+dy,x+dx
                    if 0<=yy<H and 0<=xx<W and k[yy,xx] and st[yy,xx]!=st[y,x]:
                        con.setdefault((st[y,x],st[yy,xx]),set()).add((y,x))
    if not con: break
    gedaan=set()
    for (a,b) in list(con):
        if (a,b) in gedaan or (b,a) in gedaan: continue
        gedaan.add((a,b)); ca,cb=con[(a,b)],con.get((b,a),set())
        na,nb=((st==a)&(k>0)).sum(),((st==b)&(k>0)).sum()
        s,c=(a,ca) if len(ca)/na<=len(cb)/nb else (b,cb)
        if LIJF in (a,b):   # het lijf (met kop) ligt voor de scherven: de scherf wijkt
            s,c=(b,cb) if a==LIJF else (a,ca)
        for (y,x) in c: k[y,x]=0
        log.append('ronde %d: stuk %d los van %d -> %d px weg (stuk %d): %s'%(ronde,a,b,len(c),s,sorted(c)))
np.save('scheid_%s.npy'%T,k); open('scheid_%s.txt'%T,'w').write('\n'.join(log)+'\n'); print('\n'.join(log))
