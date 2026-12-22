#!/usr/bin/env python3
"""Fully Ungrounded: meet samenklanken per maat over ALLE toonspelende sporen, dus ook bas en begeleiding
(22 dec, na "Hoofdmelodie is dissonant en klinkt daardoor vals").
Per 16e: elk paar klinkende noten dat een kleine secunde, grote septiem of kleine none is (klasse 1/11 = 'hard') of een
grote secunde/kleine septiem/none (klasse 2/10 = 'zacht'). Uitvoer: % van de tijd met een harde botsing, en per maat welke.
Gebruik: python3 tools/grounded/dissonantie.py [--maten a b] <song zonder mus_> [...]"""
import os, sys
import mido
N = 'C C# D Eb E F F# G Ab A Bb B'.split()
nm = lambda n: N[n % 12] + str(n // 12 - 1)


def lees(song):
    m = mido.MidiFile('sound/songs/midi/mus_%s.mid' % song)
    s16, noten = m.ticks_per_beat / 4, []
    for i, t in enumerate(m.tracks):
        k, pg, on = 0, None, {}
        for x in t:
            k += x.time
            if x.type == 'program_change':
                pg = x.program
            if x.type in ('note_on', 'note_off') and pg not in (None, 47, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127):
                if x.type == 'note_on' and x.velocity:
                    on[x.note] = k
                elif x.note in on:
                    noten.append((on.pop(x.note) / s16, k / s16, x.note, '%d/p%d' % (i, pg)))
    return noten


def main():
    a = sys.argv[1:]
    rng = None
    if a[0] == '--maten':
        rng = (int(a[1]), int(a[2])); a = a[3:]
    for song in a:
        noten = lees(song)
        eind = int(max(n[1] for n in noten)); hard = zacht = tot = 0; per = {}
        for q in range(rng[0] * 16 if rng else 0, min(eind, rng[1] * 16) if rng else eind):
            nu = [n for n in noten if n[0] < q + .75 and n[1] > q + .25]
            if len(nu) < 2:
                continue
            tot += 1; h = set(); z = False
            for i, x in enumerate(nu):
                for y in nu[i + 1:]:
                    d = abs(x[2] - y[2]) % 12
                    if d in (1, 11):
                        h.add('%s(%s)-%s(%s)' % (nm(x[2]), x[3], nm(y[2]), y[3]))
                    z |= d in (2, 10)
            hard += bool(h); zacht += z
            for w in h:
                per.setdefault(q // 16, {}).setdefault(w, []).append(q % 16)
        print('%-22s hard %.0f%%  zacht %.0f%% van de tijd' % (song, 100 * hard / tot, 100 * zacht / tot))
        if rng:
            for b in sorted(per):
                print('  maat', b, '; '.join('%s @%s' % (w, ','.join(map(str, q))) for w, q in per[b].items()))


if __name__ == '__main__':
    main()
