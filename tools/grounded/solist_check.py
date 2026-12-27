#!/usr/bin/env python3
"""Harde controle op Jordi's vaste klacht ("weer een instrument de hele melodie laten bepalen", 27 dec). Speelt elke partij los na (dominant_check).
Per twee maten, zonder slagwerk en bas; partijen met hetzelfde ritme tellen als een geluid. Een geluid is SOLIST als het minstens 55% van de kracht heeft of
harder is dan elke andere partij met een eigen lijn (3+ noten, 2+ tonen) x 1,5. Afgekeurd als
  baas    een instrument in meer dan 40% van het nummer solist is, of 8 maten of meer achter elkaar
  ratel   een partij (geen bas) meer dan 48 noten speelt zonder een pauze van een achtste
  zingt   een partij met een eigen lijn (4+ tonen, geen vast riffje) 8 maten of meer doorgaat zonder een halve maat rust
Drempels afgesteld op Discogrot ronde 1 (alle drie door Jordi afgekeurd), dus streng voor clips; niet getoetst op andere nummers.
Gebruik: python3.11 tools/grounded/solist_check.py <bpm> <midi> ...   (midi in de repo-map; fu-voicegroup). Uitgang 1 = niet naar Jordi sturen.
Meet geen smaak: goed door deze controle is nog niet goed."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dominant_check as d
import numpy as np


def check(pad, bpm):
    naam = os.path.basename(pad)[4:-4]
    o, inf, D, ls = d.speel(naam, d.data((None, naam)), None)
    P = [p for p in o if p[1] != 'SLAGWERK' and inf[p]]; mean = lambda v: float(np.mean(list(v)))
    M = 240 / bpm; E = {p: d.frames(o[p], D) for p in P}; bas = {p for p in P if mean(x[2] for x in inf[p]) < 52}
    fout, solist = [], []
    for p in P:
        if p in bas: continue
        q = sorted(x[0] for x in inf[p]); stap = M / 16; best = cur = 1
        for a, b in zip(q, q[1:]):
            if b - a < 1e-3: continue                                 # akkoord
            cur = cur + 1 if b - a < 2.5 * stap else 1; best = max(best, cur)
        if best > 48: fout.append('ratel: %s %d noten zonder pauze' % (p[1], best))
        q = sorted((x[0], x[1], x[2]) for x in inf[p]); begin, los = q[0][0], q[0][0]
        for a, b in zip(q, q[1:] + [(1e9, 0, 0)]):
            los = max(los, a[1] if a[1] > a[0] else a[0] + a[1])
            if b[0] - los >= .49 * M:
                n = [x for x in q if begin - .01 <= x[0] <= a[0] + .01]; mt = {}
                for x in n: mt.setdefault(int((x[0] + .02) / M), []).append((round(((x[0] + .02) % M) / M * 16), x[2]))
                riff = len({tuple(z[0] for z in v) for v in mt.values()}) <= max(1, len(mt) // 4)      # (bijna) elke maat hetzelfde ritme
                if los - begin > 7.4 * M and len({x[2] for x in n}) >= 4 and not riff: fout.append('zingt: %s %.0f maten zonder rust' % (p[1], (los - begin) / M))
                begin = b[0]
    eind = max(x[0] for p in P for x in inf[p])
    for k in range(int(np.ceil(eind / (2 * M)))):
        t = 2 * M * k; i, j = int(t * 2), max(int(t * 2) + 1, int((t + 2 * M) * 2)); L = []
        for p in P:
            if p in bas: continue
            q = [x for x in inf[p] if t - .02 <= x[0] < t + 2 * M - .02]; e = E[p][i:j].sum()
            if not q or e <= 0: continue
            r = {round(x[0] * 12) for x in q}
            for y in L:
                if len(r & y[0]) / len(r | y[0]) >= .6: y[1] += e; break
            else: L.append([r, e, p[1], len({x[2] for x in q})])
        L.sort(key=lambda y: -y[1])
        lijn = [y for y in L if len(y[0]) >= 3 and y[3] >= 2]
        s = None
        if L and lijn and L[0] is lijn[0]:
            ander = max([y[1] for y in lijn[1:]], default=0)
            if L[0][1] >= .55 * sum(y[1] for y in L) or L[0][1] > 1.5 * ander: s = L[0][2]
        solist.append(s)
    for w in {x for x in solist if x}:
        a = solist.count(w) / len(solist); rij = cur = 0
        for x in solist: cur = cur + 1 if x == w else 0; rij = max(rij, cur)
        if a > .4 or rij >= 4: fout.append('baas: %s solist in %d%% van het nummer, %d maten achter elkaar' % (w, 100 * a, rij * 2))
    print('%-22s %s\n    per 2 maten: %s' % (naam, 'AFGEKEURD ' + '; '.join(fout) if fout else 'door', ' '.join(x or '-' for x in solist)))
    return not fout


def paden(bpm, midis):
    """MIDI's tijdelijk in de repo zetten (dominant_check leest midi.cfg), daarna precies terug."""
    M = 'sound/songs/midi/'; oud = open(M + 'midi.cfg').read(); nieuw = [m for m in midis if not os.path.exists(M + os.path.basename(m))]
    try:
        for m in nieuw: shutil.copy(m, M)
        open(M + 'midi.cfg', 'w').write(oud.rstrip('\n') + '\n' + ''.join('%s: -E -R50 -G_fu -V100\n' % os.path.basename(m) for m in nieuw))
        return all([check(m, bpm) for m in midis])
    finally:
        open(M + 'midi.cfg', 'w').write(oud)
        for m in nieuw: os.remove(M + os.path.basename(m))


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    sys.exit(0 if paden(float(sys.argv[1]), sys.argv[2:]) else 1)
