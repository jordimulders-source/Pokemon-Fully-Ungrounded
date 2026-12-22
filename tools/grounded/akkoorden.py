"""akkoorden.py: zet alleen de akkoorden (strijkers en bas) van een stuk achter elkaar in een midi, zonder drums en melodie, zodat Jordi de
akkoordprogressie los kan beoordelen (22 dec: "alles even weghalen en proberen puur de akkoordprogressie te spelen").
Overschrijft tijdelijk sound/songs/midi/mus_fu_vs_trio_p.mid; na de opname `python3.11 tools/grounded/trio_theme.py p` draaien."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trio_theme as T
F, p = T.F, T.p
LIG = {'Em': 'E4 G4 B4', 'G': 'D4 G4 B4', 'C': 'E4 G4 C5', 'D': 'D4 F#4 A4', 'Bm': 'D4 F#4 B4', 'Am': 'E4 A4 C5'}        # dicht bij elkaar
PERC = [('Em', 24), ('Em', 4), ('Bm', 4), ('Em', 24), ('Am', 2), ('Bm', 2), ('D', 2), ('Em', 2), ('Em', 20)] + [('Em', 2)] * 4 + [('Bm', 2)] * 2 + \
       [('Bm', 8), ('C', 8), ('D', 8), ('Em', 8)]
A = [('Em', 32), ('G', 32), ('C', 32), ('Em', 32), ('Em', 32), ('G', 32), ('Em', 32), ('C', 32)]
B = [('Em', 64), ('C', 64)] * 2
MEL = [(76, 8), (74, 4), (76, 4), (74, 4), (71, 4), (74, 4), (71, 8), (67, 4), (69, 4), (71, 4), (69, 4), (67, 4), (66, 4), (64, 4)]
E2 = [(76, 8), (78, 4), (79, 4), (78, 4), (76, 4), (79, 4), (76, 8), (76, 8), (0, 4), (76, 16)]
E4 = [(79, 8), (81, 4), (81, 4), (79, 4), (78, 4), (81, 4), (79, 8), (79, 8), (0, 4), (79, 16)]


def main():
    a = F.Arr('vs_trio_p', 172, [('str', 48, 110, 64, 'ds'), ('bass', 33, 104, 64, 'ds')])
    pos = 0
    for naam, lijst in (('percussie', PERC), ('climax a', A), ('climax b', B)):
        assert sum(d for _, d in lijst) % 16 == 0, naam
        print(naam, 'start %.2f s' % (pos / 16 * 240 / 172), 'eind %.2f s' % ((pos + sum(d for _, d in lijst)) / 16 * 240 / 172))
        for ch, d in lijst:
            for k in range(0, d, 16):                        # lange akkoorden elke maat opnieuw aangezet
                ln = min(16, d - k)
                for nm in LIG[ch].split():
                    a.n('str', 0, pos + k, ln, p(nm), 108)
                a.n('bass', 0, pos + k, ln * 0.95, F.place(p(LIG[ch].split()[0]) % 12 if ch == 'Em' else F.CHORD[ch][0] % 12, 28), 110)
            pos += d
        pos += 16
    print('melodie start %.2f s' % (pos / 16 * 240 / 172), end=' ')
    for nt, d in MEL + E2 + MEL + E4:
        if nt:
            a.n('str', 0, pos, d, nt, 118)
        pos += d
    print('eind %.2f s' % (pos / 16 * 240 / 172), pos % 16)
    a.breed = {'str': (1, 12)}
    a.strict = True
    a.build(0, pos // 16 + 1, ['str', 'bass'])


main()
