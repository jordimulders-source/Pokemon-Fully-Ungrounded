#!/usr/bin/env python3
"""Hoe bouwt een nummer op? python3.11 tools/grounded/boog_studie.py <midi> ... ; per 5 s: aanslagen, klinkende stemmen,
hoogste toon, druk (stemmen x aanslagsterkte x volume, 100 = drukste blok). Uitkomst: docs/concept/muziek/LAGEN_STUDIE.md."""
import sys, os, mido
N = 'C C# D D# E F F# G G# A A# B'.split()
for f in sys.argv[1:]:
    m = mido.MidiFile(f); T = m.ticks_per_beat; tm = sorted((sum(x.time for x in t[:i + 1]), x.tempo) for t in m.tracks for i, x in enumerate(t) if x.type == 'set_tempo')
    def sec(k):
        s = q = 0; tp = 500000
        for a, b in tm:
            if a > k: break
            s += (a - q) * tp / T / 1e6; q, tp = a, b
        return s + (k - q) * tp / T / 1e6
    ns, mk = [], []
    for t in m.tracks:
        k = pr = 0; vol = 100; on = {}
        for x in t:
            k += x.time
            if x.type == 'program_change': pr = x.program
            elif x.type == 'control_change' and x.control == 7: vol = x.value
            elif x.type == 'marker' and x.text in '[]': mk.append('%s%.0fs' % (x.text, sec(k)))
            elif x.type == 'note_on' and x.velocity: on[x.note] = (sec(k), x.velocity * vol / 16129, pr)
            elif x.type in ('note_on', 'note_off') and x.note in on: s, w, p = on.pop(x.note); ns.append((s, sec(k), x.note, w, p))
    n = int(max(x[1] for x in ns) // 5) + 1; B = []
    for i in range(n):
        a, b = 5 * i, 5 * i + 5; q = [x for x in ns if x[0] < b and x[1] > a]; st = [x for x in q if a <= x[0] < b]; mel = [x for x in st if x[4] < 118]
        d = lambda z, g: sum((min(x[1], b) - max(x[0], a)) * g(x) for x in z) / 5
        B.append((len(st), d(q, lambda x: 1), max([x[2] for x in mel] or [0]), d(q, lambda x: x[3])))
    top = max(x[3] for x in B)
    print('==', os.path.basename(f), ' '.join(mk))
    for lab, g in (('tijd', lambda i, x: 5 * i), ('aansl', lambda i, x: x[0]), ('stem', lambda i, x: '%.1f' % x[1]), ('hoog', lambda i, x: N[x[2] % 12] + str(x[2] // 12 - 1)), ('druk', lambda i, x: round(100 * x[3] / top))):
        print('  %-6s' % lab + ''.join('%5s' % g(i, x) for i, x in enumerate(B[:26])))
