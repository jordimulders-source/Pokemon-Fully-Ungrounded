"""Stap 1: pootranden gelijkmatig (per rij hooguit 1 px per rand), breedte naar onderen niet-dalend."""
from trappen import *
import json
a = np.array(Image.open('../../r9/sprite.png'))
pal = Image.open('../../r9/sprite.png').getpalette()
b = a.copy()
# poot: (rij van, rij tot, x-hint), gekozen kandidaat-index uit de lijst (0 = beste)
POTEN = {1: (37, 56, 10, 0), 2: (37, 55, 18, 0), 3: (37, 55, 25, 0),
         4: (37, 59, 40, 0), 5: (37, 55, 47, 0), 6: (37, 56, 53, 0)}
log = {}
def kies(l, r, idx):
    res = []
    for cl, xl, rl in cands(l, 10):
        for cr, xr, rr in cands(r, 10):
            w = [q-p+1 for p, q in zip(xl, xr)]
            if min(w) < 3 or any(w[i+1] < w[i] for i in range(len(w)-1)): continue
            var = (np.var(rl[1:-1]) if len(rl) > 2 else 0) + (np.var(rr[1:-1]) if len(rr) > 2 else 0)
            res.append((cl+cr+2*var, xl, xr, rl, rr))
    res.sort(key=lambda t: t[0])
    return res[idx]

def norm_rood(t):
    # zelfde rijopbouw als de rest van de poot: rood 3 px = 3,2,e; 4 px = 3,1,2,e; verre poot 3 px = b,c,e; 4 px = b,b,c,e
    t = [int(v) for v in t]
    if t == [3, 2, 2, 14]: return [3, 1, 2, 14]
    if t == [3, 1, 14]: return [3, 2, 14]
    if t == [11, 11, 14]: return [11, 12, 14]
    if t == [11, 12, 12, 14]: return [11, 11, 12, 14]
    return t

for L, (ya, yb, h, idx) in POTEN.items():
    S = track(a, ya, yb, h)
    l = [s[0] for s in S]; r = [s[1] for s in S]
    _, xl, xr, rl, rr = kies(l, r, idx)
    moved = 0
    for i, y in enumerate(range(ya, yb+1)):
        t = list(a[y, l[i]:r[i]+1])
        dl = xl[i] - l[i]; dr = xr[i] - r[i]
        if dl == 0 and dr == 0: continue
        if dl == -1:
            t.insert(1, t[0] if t[0] in (11, 12, 13) else t[1])
        elif dl == 1:
            del t[1]
        if dr == 1:
            t.insert(len(t)-1, t[-2])
        elif dr == -1:
            del t[-2]
        t = norm_rood(t)
        b[y, l[i]:r[i]+1] = 0
        b[y, xl[i]:xr[i]+1] = t
        moved += (dl != 0) + (dr != 0)
    log['L%d' % L] = dict(rijen=f'{ya}-{yb}', links_oud=runs(l), links_nieuw=list(rl),
                         rechts_oud=runs(r), rechts_nieuw=list(rr),
                         breedte=[q-p+1 for p, q in zip(xl, xr)], randverplaatsingen=moved)
# controle: lucht tussen poten (rij 37-59): aantal segmenten gelijk aan r9
for y in range(37, 60):
    if len(segs(a, y)) != len(segs(b, y)): print('LET OP: poten raken elkaar in rij', y)
im = Image.fromarray(b, 'P'); im.putpalette(pal)
im.save('../stap1.png', transparency=0)
np.save('../stap1_idx.npy', b)
print(json.dumps(log, indent=1))
print('px gewijzigd t.o.v. r9:', int((a != b).sum()), ' rij<=36:', int((a[:37] != b[:37]).sum()))
