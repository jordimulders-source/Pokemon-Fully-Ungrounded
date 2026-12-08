"""Eindkeuring hooiwagen: pootranden gelijkmatig maken (max 1 px per rij verplaatsen).
Per poot en per rand: zoek de reeks traplengtes die een gladde lijn/curve vormt
(binnenste trappen monotoon, buren verschillen hooguit 1) met de minste verplaatste rijen."""
import sys, itertools
import numpy as np
from PIL import Image

def segs(a, y):
    out = []; x = 0
    while x < 64:
        if a[y, x]:
            s = x
            while x < 64 and a[y, x]: x += 1
            out.append((s, x - 1))
        else: x += 1
    return out

def runs(v):
    r = []; c = 1
    for i in range(1, len(v)):
        if v[i] == v[i-1]: c += 1
        else: r.append(c); c = 1
    r.append(c); return r

def compositions(n, k, lo=1, hi=12):
    if k == 1:
        if lo <= n <= hi: yield (n,)
        return
    for f in range(lo, min(hi, n - (k - 1) * lo) + 1):
        for rest in compositions(n - f, k - 1, lo, hi):
            yield (f,) + rest

def smooth(rs):
    inner = rs[1:-1] if len(rs) > 2 else rs
    if any(abs(inner[i+1] - inner[i]) > 1 for i in range(len(inner) - 1)): return False
    d = [inner[i+1] - inner[i] for i in range(len(inner) - 1)]
    if any(x > 0 for x in d) and any(x < 0 for x in d): return False
    # eerste/laatste trap is een deeltrap (knie/voet): niet langer dan buur+1
    if len(rs) > 2 and (rs[0] > rs[1] + 1 or rs[-1] > rs[-2] + 1): return False
    return True

def best_edge(x):
    n = len(x); x0, x1 = x[0], x[-1]
    step = -1 if x1 < x0 else 1
    k = abs(x1 - x0) + 1
    best = None
    for rs in compositions(n, k):
        if not smooth(rs): continue
        xs = []
        for i, r in enumerate(rs): xs += [x0 + step * i] * r
        if any(abs(a - b) > 1 for a, b in zip(xs, x)): continue
        cost = sum(a != b for a, b in zip(xs, x))
        var = float(np.var(rs[1:-1])) if k > 2 else 0
        key = (cost, var)
        if best is None or key < best[0]: best = (key, xs, rs)
    return best

def smooth2(rs):
    if len(rs) <= 2:
        return True
    inner = list(rs[1:-1])
    ok = False
    if all(abs(inner[i+1]-inner[i]) <= 1 for i in range(len(inner)-1)):
        d = [inner[i+1]-inner[i] for i in range(len(inner)-1)]
        if not (any(x > 0 for x in d) and any(x < 0 for x in d)):
            ok = True
        vals = sorted(set(inner))
        if len(vals) == 2 and vals[1]-vals[0] == 1:
            mn = min(vals, key=inner.count)
            idx = [i for i, v in enumerate(inner) if v == mn]
            if all(idx[i+1]-idx[i] > 1 for i in range(len(idx)-1)):
                ok = True
    if not ok: return False
    if rs[0] > rs[1] + 1 or rs[-1] > rs[-2] + 1: return False
    return True

def cands(x, maxcost=6):
    n = len(x); x0, x1 = x[0], x[-1]
    if x0 == x1:
        return [(sum(v != x0 for v in x), [x0]*n, (n,))] if all(abs(v-x0) <= 1 for v in x) else []
    step = -1 if x1 < x0 else 1
    k = abs(x1 - x0) + 1
    out = []
    for rs in compositions(n, k):
        if not smooth2(rs): continue
        xs = []
        for i, r in enumerate(rs): xs += [x0 + step*i]*r
        if any(abs(a-b) > 1 for a, b in zip(xs, x)): continue
        c = sum(a != b for a, b in zip(xs, x))
        if c <= maxcost: out.append((c, xs, rs))
    return out

def track(a, ya, yb, x_hint):
    S = []; prev = None
    for y in range(ya, yb+1):
        ss = segs(a, y)
        if prev is None:
            s = min(ss, key=lambda s: 0 if s[0] <= x_hint <= s[1] else 99)
        else:
            s = max(ss, key=lambda s: min(s[1], prev[1]) - max(s[0], prev[0]))
        S.append(s); prev = s
    return S

def best_pair(L, R, mono=+1):
    """mono=+1: breedte mag naar onderen alleen toenemen; 0: breedte constant +-0 sprongen beperkt"""
    best = None
    for cl, xl, rl in cands(L):
        for cr, xr, rr in cands(R):
            w = [r - l + 1 for l, r in zip(xl, xr)]
            if min(w) < 3: continue
            if mono == 1 and any(w[i+1] < w[i] for i in range(len(w)-1)): continue
            var = (np.var(rl[1:-1]) if len(rl) > 2 else 0) + (np.var(rr[1:-1]) if len(rr) > 2 else 0)
            key = (cl + cr, var)
            if best is None or key < best[0]:
                best = (key, xl, xr, rl, rr)
    return best
