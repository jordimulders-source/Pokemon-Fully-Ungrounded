#!/usr/bin/env python3
"""Vorm van een nummer: hoe vaak komt een melodie terug, en speelt dan een ander instrument hem?
Gebruik: python3.11 tools/grounded/vorm_studie.py <songnaam zonder mus_> ...
Per 2 maten de dragende stem (sterkste hoge stem met >= 4 aanslagen). Een letter = een stuk melodie; dezelfde letter =
>= 60% van de noten op dezelfde plek en (octaaf/transpositie genegeerd) dezelfde toon. - = geen dragende melodie.
Een ' erachter = teruggekeerd op een ander instrument dan de vorige keer. | = lusgrens uit de MIDI-markers [ en ].
Daarna: herhaling = deel van de vensters (na de eerste keer) met een al gehoorde melodie; langste reeks nieuwe vensters."""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mido
from lagen_studie import load


def lus(song):
    m = mido.MidiFile('sound/songs/midi/mus_%s.mid' % song); r = {}
    for t in m.tracks:
        k = 0
        for x in t:
            k += x.time
            if x.type in ('marker', 'text') and x.text in '[]': r.setdefault(x.text, k / m.ticks_per_beat / 4)
    return r.get('[', 0), r.get(']', 1e9)


def lijn(xs, b0):
    d = {}
    for x in xs:
        k = round(x['s']) - b0 * 16
        if 0 <= k < 32 and x['n'] > d.get(k, (0,))[0]: d[k] = (x['n'], x['w'], x['ins'])
    return d


def gelijk(a, b):
    c = collections.Counter((a[k][0] - b[k][0]) % 12 for k in a if k in b)
    return max(c.values(), default=0) / max(len(a), len(b))


def vorm(song):
    a, z = lus(song); ns = [x for x in load(song) if not x['drum']]
    end = min(z, max(x['e'] for x in ns) / 16); b = int(a) % 2; out, bieb = [], []
    while b + 1 < end:
        best = None
        for t in {x['tr'] for x in ns}:
            d = lijn([x for x in ns if x['tr'] == t], b)
            if len(d) < 4 or len({v[0] for v in d.values()}) < 3 or sum(v[0] for v in d.values()) / len(d) < 60: continue
            w = sum(v[1] for v in d.values()) / len(d)
            if best is None or w > best[0]: best = (w, d)
        if not best: out.append((b, '-', ''))
        else:
            d = best[1]; ins = next(iter(d.values()))[2]
            m = max(bieb, key=lambda e: gelijk(d, e['d']), default=None)
            if m and gelijk(d, m['d']) >= 0.6:
                out.append((b, m['l'], "'" if ins != m['ins'] else '')); m['ins'] = ins
            else:
                l = chr(65 + len(bieb)) if len(bieb) < 26 else chr(71 + len(bieb))
                bieb.append(dict(d=d, l=l, ins=ins)); out.append((b, l, ''))
        b += 2
    s = ''.join(('|' if x[0] == int(a) and a else '') + x[1] + x[2] for x in out)
    lp = [x for x in out if x[0] >= int(a) and x[1] != '-']; gz, new, run, mx, wis = set(), 0, 0, 0, 0
    for _, l, q in lp:
        run = 0 if l in gz else run + 1; mx = max(mx, run); new += l not in gz; wis += bool(q); gz.add(l)
    n = max(1, len(lp)); top = collections.Counter(x[1] for x in lp).most_common(1)
    print('%-22s lus %2d m | %-48s | %2d melodieen, herhaling %2d%%, wisselt %d van %d keer, vaakst %s' %
          (song, end - a, s, new, 100 * (n - new) / n, wis, n - new, '%dx' % top[0][1] if top else '-'))


for s in sys.argv[1:]: vorm(s)
