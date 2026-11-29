# Telling: per zone hoeveel pixels van sprite_r1 afwijken van de kale reductie (kleur_00 = stap 3-5, geen opschoning),
# per oorzaak (scheiden van scherven, buitenlijn/selout, spies, losse tint, losse reparaties).
import numpy as np
T='00'; kaal=np.load('kleur_%s.npy'%T); sch=np.load('scheid_%s.npy'%T); afw=np.load('afwerk_%s.npy'%T); fin=np.load('sprite_r1.npy')
st=np.load('kaal_%s_stuk.npy'%T); LIJF=np.bincount(st[kaal>0]).argmax()
def zone(y,x):
    if st[y,x] and st[y,x]!=LIJF: return 'losse scherven'
    if fin[y,x] in (10,11,12) and x>=50: return 'staartspies'
    if y<=29 and x<=30: return 'kop + hals'
    if 29<=y<=47 and 18<=x<=40: return 'bol + spiraal + kern'
    if y>=44: return 'poten + staart'
    return 'scherven aan het lijf'
Z={}
for y in range(64):
    for x in range(64):
        if kaal[y,x]==fin[y,x] and kaal[y,x]==sch[y,x]: continue
        if kaal[y,x]!=sch[y,x]: why='scherven los (transparant)'
        elif sch[y,x]!=afw[y,x]: why='opschoning (buitenlijn/selout/spies/losse tint)'
        else: why='losse reparatie'
        if afw[y,x]!=fin[y,x] and kaal[y,x]==sch[y,x]: why='losse reparatie'
        z=zone(y,x); Z.setdefault(z,{}); Z[z][why]=Z[z].get(why,0)+1
tot=0
for z,d in Z.items():
    print(z,d); tot+=sum(d.values())
print('totaal afwijkend',tot,'van',(fin>0).sum(),'figuurpixels')
