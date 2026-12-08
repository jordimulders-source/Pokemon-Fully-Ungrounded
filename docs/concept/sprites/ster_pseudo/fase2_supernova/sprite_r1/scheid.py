# Stap 6: losse scherven los houden. In het model ligt tussen elk los stuk (scherf, lijf) een gat; na de reductie raken
# sommige stukken elkaar (8-buren). Raakt een scherf het lijf (met kop), dan wijkt de scherf (het lijf ligt ervoor).
# Tussen twee scherven: worden de contactpixels van het stuk dat er het minst (relatief) door
# verliest transparant, tot er overal een gat van >=1 px ligt. Er wordt niets bijgetekend.
# Fase 2: invoer kaal_0_0_stuk.npy + kleur.npy; uit: scheid.npy, scheid.txt (welke pixels).
import numpy as np, sys
import json
k=np.load('vorm.npy').copy(); H,W=k.shape
st=np.where(k>0,1,0)   # 1 = lijf (met kop, vleugels, poten, staart); scherven krijgen hun eigen nummer uit scherven.json
for v,sc in json.load(open('scherven.json')).items():
    for y,x in sc['px']: st[y,x]=int(v)+1
log=[]
LIJF=1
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
np.save('scheid.npy',k); open('scheid.txt','w').write('\n'.join(log)+'\n'); print('\n'.join(log))
