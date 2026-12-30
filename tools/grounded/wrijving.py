#!/usr/bin/env python3
"""Fully Ungrounded: welke lange tonen wrijven? Zoekt per MIDI paren die minstens een kwart samen klinken op een halve toon (1, 11, 13 of 23 halve tonen), en de
hoogste toon per partij (30 dec). Kort in het voorbijgaan mag (MUZIEK_KERN §2); wat hier staat nakijken. Werkt op clips buiten de ROM.
Gebruik: python3.11 tools/grounded/wrijving.py [--bl 16] <midi> ..."""
import sys, os, mido
N = 'C C# D Eb E F F# G Ab A Bb B'.split(); nm = lambda n: N[n % 12] + str(n // 12 - 1)
a = sys.argv[1:]; bl = 16
if a[0] == '--bl': bl = int(a[1]); a = a[2:]
for f in a:
    m = mido.MidiFile(f); q = m.ticks_per_beat / 4; T = []; top = []
    for t in m.tracks:
        k, pg, on, L = 0, None, {}, []
        for x in t:
            k += x.time
            if x.type == 'program_change': pg = x.program
            if x.type == 'note_on' and x.velocity: on[x.note] = k
            elif x.type in ('note_on', 'note_off') and x.note in on: L.append((on.pop(x.note) / q, k / q, x.note, pg))
        L = [n for n in L if n[3] not in (0, ) or n[3] == 0]; L = [n for n in L if n[3] is not None and n[3] < 112]
        if L: T.append(L); top.append('p%d %s-%s' % (L[0][3], nm(min(n[2] for n in L)), nm(max(n[2] for n in L))))
    print(os.path.basename(f), '|', ' '.join(top)); uit = []
    for i in range(len(T)):
        for j in range(i, len(T)):
            for x in T[i]:
                for y in T[j]:
                    s, e = max(x[0], y[0]), min(x[1], y[1])
                    if e - s >= 3.5 and abs(x[2] - y[2]) in (1, 11, 13, 23): uit.append((s, 'm%d.%g p%d %s / p%d %s %.0f' % (s // bl, s % bl, x[3], nm(x[2]), y[3], nm(y[2]), e - s)))
    for _, u in sorted(uit): print('   ', u)
