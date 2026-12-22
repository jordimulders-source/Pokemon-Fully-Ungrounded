"""midi_lagen.py <bron.mid> <uit.mid> <spoor,spoor,...>: laat alleen de noten van de genoemde sporen (nummer in de midi) staan, om een nummer
laag voor laag te laten horen (daarna plakken met midi_plak.py)."""
import sys

import mido

m, houd = mido.MidiFile(sys.argv[1]), {int(x) for x in sys.argv[3].split(',')}
for i, t in enumerate(m.tracks):
    if i in houd:
        continue
    rest, nw = 0, mido.MidiTrack()
    for e in t:
        rest += e.time
        if e.type not in ('note_on', 'note_off'):
            nw.append(e.copy(time=rest))
            rest = 0
    m.tracks[i] = nw
m.save(sys.argv[2])
