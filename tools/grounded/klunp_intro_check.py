#!/usr/bin/env python3
"""Is de intro van Klunp noot voor noot die van de grunts? (Jordi, 26 dec: "belangrijkste is dat de intro hetzelfde blijft")
Gebruik: python3.11 tools/grounded/klunp_intro_check.py <songnaam zonder mus_> ...   (faalt bij elk verschil tot de riff, 7,67 s)"""
import sys
import mido


def intro(naam):
    m = mido.MidiFile('sound/songs/midi/mus_%s.mid' % naam)
    grens, uit = 5.5 * 4 * m.ticks_per_beat, []
    for t in m.tracks:
        n, deel = 0, []
        for x in t:
            n += x.time
            if n < grens and (not x.is_meta or x.type == 'set_tempo'):
                deel.append((n, str(x.copy(time=0))))
        if any('note_on' in y or 'set_tempo' in y for _, y in deel):     # een spoor zonder noten in de intro is niet te horen
            uit += deel
    return sorted(uit)


ref, fout = intro('fu_vs_bleb'), 0
for naam in sys.argv[1:]:
    q = intro(naam)
    print(naam, 'gelijk (%d gebeurtenissen)' % len(q) if q == ref else 'VERSCHIL %s' % sorted(set(q) ^ set(ref))[:6])
    fout |= q != ref
sys.exit(fout)
