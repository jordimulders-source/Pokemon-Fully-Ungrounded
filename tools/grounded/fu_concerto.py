#!/usr/bin/env python3
"""Fully Ungrounded: de drie orkestdelen van Concerto (signature Krickestro), gespeeld tijdens de move-animatie.
Eén doorlopend stukje in d-klein: I strijkers (vraag) en fluit (antwoord), II hoorn en trompet boven een oplopende
tremolo tot op de dominant, III tutti in D-groot. 180 bpm = 20 beeldjes per tel (animatie: src/battle_anim_fu_concerto.c).
Song-id's SE_FU_CONCERTO_1..3, speler SE2 (max. 9 sporen); de gevechtsmuziek staat dan stil. Gebruik: python3.11 dit script."""
import mido
Q = 24                                                                    # ticks per tel
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def p(s): return 12 * (int(s[-1]) + 1) + N[s[0]] + s.count('#') - s[1:].count('b')
STR, PIZZ, FLU, HARP, HOORN, TRP, TRB, TUBA, PAUK, BEK, SNARE = range(11)


class Deel:
    def __init__(s): s.sp = {}
    def spoor(s, naam, prog, vol, pan=64): s.sp[naam] = (prog, vol, pan, [])
    def __call__(s, naam, t, noten, duur, vel=100):
        """noten: 'D4' of 'D4 F4' (akkoord); t en duur in tellen"""
        for n in noten.split(): s.sp[naam][3].append((round(t * Q), max(round(duur * Q), 1), p(n), vel))
    def rij(s, naam, t, stap, noten, vel=100, duur=.9, groei=0):
        for i, n in enumerate(noten.split()):
            if n != '-': s(naam, t + i * stap, n.replace('+', ' '), stap * duur, min(127, int(vel + groei * i)))
    def schrijf(s, naam):
        assert len(s.sp) <= 9
        m = mido.MidiFile(ticks_per_beat=Q); tr = mido.MidiTrack(); m.tracks.append(tr)
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(180))); tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4))
        for k, (nm, (prog, vol, pan, nt)) in enumerate(s.sp.items()):
            ev = [(0, 0, mido.Message('program_change', program=prog)), (0, 1, mido.Message('control_change', control=7, value=vol)),
                  (0, 2, mido.Message('control_change', control=10, value=pan))]
            for t, d, n, v in nt: ev += [(t, 4, mido.Message('note_on', note=n, velocity=v)), (t + d, 3, mido.Message('note_off', note=n))]
            ev.sort(key=lambda e: e[:2]); tr = mido.MidiTrack(); m.tracks.append(tr); nu = 0
            for t, _, b in ev: tr.append(b.copy(channel=k, time=t - nu)); nu = t
        m.save('sound/songs/midi/' + naam + '.mid')


# I. Allegro (6 tellen): violen vragen, fluit antwoordt, samen besluiten
d = Deel()
d.spoor('viool', STR, 110, 50); d.spoor('alt', STR, 74, 78); d.spoor('fluit', FLU, 112, 74); d.spoor('harp', HARP, 84, 40); d.spoor('bas', PIZZ, 112)
d.rij('viool', 0, .5, 'A5 F5 D5 A5', 108); d('viool', 4, 'F5', .45, 108); d('viool', 4.5, 'E5', .45, 108); d('viool', 5, 'D5 A5', 1.1, 118)
d.rij('fluit', 2, .5, 'G5 E5 C#5 G5', 112); d('fluit', 5, 'D6', 1.1, 112)
d.rij('alt', 0, .5, '- D4+F4 - D4+F4 - C#4+E4 - C#4+E4 - D4+F4', 90, .6); d('alt', 5, 'D4 F4', 1.1, 100)
d.rij('harp', 2, .25, 'A3 C#4 E4 G4 A4 G4 E4 C#4', 92); d.rij('harp', 5, .125, 'D4 F4 A4 D5', 100)
d.rij('bas', 0, 1, 'D3 A2 A2 E3 D3 D2', 118, .5)
d.schrijf('se_fu_concerto_1')

# II. Crescendo (8 tellen): Bb - C - Dm - A7; hoorn begint, trompet neemt over, eindigt op spanning
d = Deel()
d.spoor('hoorn', HOORN, 118, 44); d.spoor('trompet', TRP, 100, 84); d.spoor('viool', STR, 84, 50); d.spoor('alt', STR, 74, 78)
d.spoor('trombone', TRB, 92, 70); d.spoor('tuba', TUBA, 108); d.spoor('pauk', PAUK, 112, 58); d.spoor('bekken', BEK, 90, 76)
d('hoorn', 0, 'D4', 1.4, 100); d('hoorn', 1.5, 'F4', .45, 104); d('hoorn', 2, 'G4', 1.4, 110); d('hoorn', 3.5, 'E4', .45, 108)
d('trompet', 4, 'F5', 1, 104); d('trompet', 5, 'A5', .9, 112); d('trompet', 6, 'G5', .9, 116); d('trompet', 7, 'A5', .95, 124)
d('hoorn', 4, 'A4', 1.9, 104); d('hoorn', 6, 'C#5', 1.9, 116)
for i, (hoog, laag) in enumerate((('F5 D5', 'Bb3 D4'), ('G5 E5', 'C4 E4'), ('A5 F5', 'D4 F4'), ('A5 C#5', 'C#4 G4'))):
    a, b = hoog.split()
    d.rij('viool', i * 2, .25, ' '.join([a, b] * 4), 70 + i * 14, .85, 1.5); d.rij('alt', i * 2, .5, ' '.join([laag.replace(' ', '+')] * 4), 70 + i * 14, .7, 2)
d.rij('trombone', 4, 1, 'F3+A3 F3+A3 E3+A3 G3+A3', 100, .7, 6)
d.rij('tuba', 0, 2, 'Bb1 C2 D2 A1', 104, .85, 6)
for t, n in ((0, 'Bb2'), (2, 'C3'), (4, 'D3')): d('pauk', t, n, .4, 104)
for i in range(16): d('pauk', 6 + i / 8, 'A2', .1, 52 + i * 5)            # roffel zwelt aan
d('bekken', 4, 'C4', .5, 84)
d.schrijf('se_fu_concerto_2')

# III. Finale (8 tellen + naklank), tutti: D - G - A - slotakkoorden
d = Deel()
d.spoor('trompet', TRP, 112, 80); d.spoor('viool', STR, 112, 48); d.spoor('alt', STR, 84, 76); d.spoor('hoorn', HOORN, 108, 44)
d.spoor('trombone', TRB, 104, 70); d.spoor('tuba', TUBA, 118); d.spoor('pauk', PAUK, 122, 58); d.spoor('bekken', BEK, 116, 76); d.spoor('snare', SNARE, 84, 64)
d('trompet', 0, 'D5', .7, 116); d('trompet', .75, 'D5', .2, 108); d('trompet', 1, 'F#5', .9, 118)   # fanfare
d('viool', 2, 'B5 G5', .95, 118); d.rij('viool', 3, .5, 'A5 G5', 114)                               # strijkers nemen over
d('hoorn', 4, 'A4', .95, 118); d('hoorn', 5, 'C#5', .95, 122); d('viool', 4, 'E5', .95, 100); d('viool', 5, 'A5', .95, 110)
d.rij('alt', 0, .25, 'D4 F#4 A4 F#4 D4 F#4 A4 F#4 D4 G4 B4 G4 D4 G4 B4 G4 C#4 E4 A4 E4 C#4 E4 G4 E4', 92, .8, .8)
d('trombone', 0, 'F#3 A3', 1.8, 104); d('trombone', 2, 'G3 B3', 1.8, 104); d('trombone', 4, 'E3 A3', 1.8, 110)
d.rij('tuba', 0, 1, 'D2 A1 G1 B1 A1 C#2', 112, .6)
for t, n in ((0, 'D3'), (1, 'A2'), (2, 'G2'), (3, 'G2'), (4, 'A2'), (5, 'A2'), (6, 'D3'), (6.5, 'D3')): d('pauk', t, n, .4, 118)
d.rij('snare', 5, .125, ' '.join(['C4'] * 8), 60, .7, 7)
for t in (6, 6.5):                                                        # twee slagen
    d('trompet', t, 'A5' if t == 6 else 'C#6', .3, 122); d('viool', t, 'D5 F#5' if t == 6 else 'C#5 G5', .3, 116); d('trombone', t, 'F#3 A3' if t == 6 else 'G3 A3', .3, 116)
    d('tuba', t, 'D2' if t == 6 else 'A1', .3, 120)
d('trompet', 7.5, 'D6', 2, 127); d('viool', 7.5, 'F#5 A5', 2, 124); d('hoorn', 7.5, 'A4', 2, 122); d('trombone', 7.5, 'F#3 A3', 2, 120)
d('tuba', 7.5, 'D2', 2, 124)
for i in range(16): d('pauk', 7.5 + i / 8, 'D3', .1, 124 - i * 5)
for t in (0, 7.5): d('bekken', t, 'C4', 1, 118)
d.schrijf('se_fu_concerto_3')
