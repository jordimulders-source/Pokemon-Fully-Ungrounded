# kite_hand.json uit kite.json (modelmaat) + per scherf: f = schaal om het vliegermidden (alleen waar de scherf anders een ander stuk raakt),
# dy/dx = verschuiving, d = randmarge rasteren, px = vaste pixels (alleen scherf 4: te dun voor een vlieger), weg/erbij = losse pixels
import json,numpy as np
K=json.load(open('kite.json'))
P={'1':dict(dy=-1),'2':dict(f=.9),'3':dict(f=.85),'4':dict(px=[[6,19],[7,18],[7,19],[8,18],[8,19],[9,18],[9,19],[10,17],[10,18],[11,17],[11,18],[12,17],[12,18],[13,17]]),
   '5':dict(f=.85),'7':dict(f=.85),'8':dict(dx=1.5,f=.95),'9':dict(f=.9),'10':dict(dx=1),'11':dict(),'12':dict(dx=-1),'13':dict(dy=1)}
P.update(json.load(open('kite_params.json')) if __import__('os').path.exists('kite_params.json') else {})
out={}
for i,v in K.items():
    p=P.get(i,{}); V=np.array([v[c] for c in 'ACBD']); c=V.mean(0)
    V=c+p.get('f',1)*(V-c)+[p.get('dy',0),p.get('dx',0)]
    # punten A/B op een pixelmidden (scherpe enkele punt), zijpunten C/D continu (rechte randen blijven gelijkmatig)
    o={k:([int(round(V[n][0]-.5)),int(round(V[n][1]-.5))] if k in 'AB' else [float(V[n][0]-.5),float(V[n][1]-.5)]) for n,k in enumerate('ACBD')}
    for k in ('A','B','C','D'):
        if k+'_' in p: o[k]=p[k+'_']
    o['tf']=[float(c[0]),float(c[1]),p.get('f',1),p.get('dy',0),p.get('dx',0)]
    for k in ('d','px','weg','erbij'):
        if k in p: o[k]=p[k]
    out[i]=o
json.dump(out,open('kite_hand.json','w'),indent=0)
