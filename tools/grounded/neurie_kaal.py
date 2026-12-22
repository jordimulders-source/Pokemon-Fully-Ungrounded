"""neurie_kaal.py <bron.mid> <uit.mid>: Jordi's clips van ronde 11 (22 dec) kaal, een geluid, 172 bpm. Klank en volume komen uit de bron (song P):
spoor 10 = charango (percussie), spoor 6 = strijkers (climax). Volgorde: percussie | climax, eerste toon 3 tellen | climax, eerste toon 4 tellen."""
import sys

import mido

N = {n: i for i, n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
p = lambda s: N[s[:-1]] + 12 * (int(s[-1]) + 1)
bron = mido.MidiFile(sys.argv[1])
T = bron.ticks_per_beat
noten = {6: [], 10: []}


def percussie(st):
    """Elke lijn 8 tellen: zes tellen tu-du-dum op E, dan vier achtsten."""
    for q, slot in enumerate(('E4 E4 D4 B3', 'E4 F#4 G4 A4', 'E4 E4 D4 A3', 'E4 F#4 G4 A4')):
        for k in range(6):
            for o, v in ((0, 118), (1, 90), (2, 106)):
                noten[10].append((st + q * 8 + k + o / 4, .22, p('E4'), v))
        for k, n in enumerate(slot.split()):
            noten[10].append((st + q * 8 + 6 + k / 2, .45, p(n), 120))


def climax(st, eerste):
    A = [('E5', eerste)] + [(n, 1) for n in 'D5 E5 D5 B4 D5'.split()] + [('B4', 2)] + [(n, 1) for n in 'G4 A4 B4 A4 G4 F#4 E4'.split()]
    B1 = [('E5', 2), ('F#5', 1), ('G5', 1), ('F#5', 1), ('E5', 1), ('G5', 1), ('E5', 11 - eerste)]
    B2 = [('G5', 3), ('G5', 1), ('G5', .5), ('A5', .5), ('F#5', 1), ('G5', 1), ('G5', 11 - eerste)]
    for n, d in A + B1 + A + B2:
        noten[6].append((st, d, p(n), 118))
        st += d
    return st


percussie(0)
s1 = 36
s2 = climax(s1, 3) + 4
eind = climax(s2, 4) + 4
print('start (s): percussie 0, climax3 %.2f, climax4 %.2f, einde %.2f' % tuple(x * 60 / 172 for x in (s1, s2, eind)))
uit = mido.MidiFile(type=1, ticks_per_beat=T)
for i, t in enumerate(bron.tracks):
    ev = [(0, 0, mido.MetaMessage('set_tempo', tempo=round(60e6 / 172)))] if i == 0 else []
    tk, begin = 0, {}
    for m in t:                                                  # begininstellingen van het spoor, tot de eerste noot
        tk += m.time
        if m.type == 'note_on':
            break
        if not m.is_meta:
            begin[(m.type, getattr(m, 'control', 0))] = m
    ev += [(0, 1, m) for m in begin.values()] if i else []
    ch = next((m.channel for m in t if not m.is_meta), 0)
    for a, d, n, v in noten.get(i, []):
        ev += [(round(a * T), 3, mido.Message('note_on', channel=ch, note=n, velocity=v)),
               (round((a + d) * T), 2, mido.Message('note_off', channel=ch, note=n))]
    o, l = mido.MidiTrack(), 0
    for k, _, m in sorted(ev, key=lambda e: e[:2]):
        o.append(m.copy(time=k - l))
        l = k
    o.append(mido.MetaMessage('end_of_track', time=round(eind * T) - l))
    uit.tracks.append(o)
uit.save(sys.argv[2])
