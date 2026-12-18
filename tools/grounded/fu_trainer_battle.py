#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Trainer, schetsronde 1 (drie korte schetsen van ±30 s, elk loopbaar).

Jordi (18 dec): eerste reguliere trainer battle theme; licht pan-Latijns; "Soort van up tempo salsa ritme is tof";
lead op synth-koper; heldhaftig-dreigend; 2-3 korte schetsen. Onderzoek: docs/concept/muziek/TRAINER_BATTLE.md.

Gemeenschappelijk (uit het onderzoek): intro van 2 maten (stoten + chromatische loop) → hook van 8 maten met de melodie
in halve tijd boven een stuwende ritmesectie → herhaling met tweede stem → contrastdeel (B), dan terug naar de hook.
Synth-koper = trompet + hoorn met een PSG-blokgolf erover (zoals Emerald). Salsa-ritme: tumbao-bas (aanslagen op 2-en
en 4, de 4 loopt vooruit op het volgende akkoord), piano-montuno, conga-tumbao, clave 2-3, campana; shaker op PSG-ruis.
Geen fluitjes, cuíca of apito; claves en campana zacht.
  624 MUS_FU_VS_TRAINER_A  D-mineur + bII (Eb), 192 bpm: Pokémon-drums (kick/snare) mét salsapercussie
  625 MUS_FU_VS_TRAINER_B  A-mineur + bII (Bb), 188 bpm: puurder salsa (geen backbeat), vraag-antwoord lead/trombones
  626 MUS_FU_VS_TRAINER_C  F-majeur/mixolydisch + bII (Gb), 196 bpm: klassieke Pokémon-drive (bas in 8en) in A,
                           salsa-break (montuno + conga's) in B
Gebruik: python3 tools/grounded/fu_trainer_battle.py [a b c]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import Arr, p, place, drums, BAR, S, KICK, SNARE, CRASH, CONGA_S, CONGA_O, TUMBA, BONGO_H, BONGO_L, \
    CLAVES, COWBELL, GUIRO_S, ARO

CH = {  # akkoord -> (grondtoon-pc, akkoordtonen-pc)
    'Dm': (2, (2, 5, 9)), 'Bb': (10, (10, 2, 5)), 'C': (0, (0, 4, 7)), 'A7': (9, (9, 1, 4, 7)), 'Eb': (3, (3, 7, 10)),
    'Gm': (7, (7, 10, 2)), 'F': (5, (5, 9, 0)), 'Am': (9, (9, 0, 4)), 'G': (7, (7, 11, 2)), 'E7': (4, (4, 8, 11, 2)),
    'Ab': (8, (8, 0, 3)), 'Db': (1, (1, 5, 8)), 'G7': (7, (7, 11, 2, 5)), 'Dm7': (2, (2, 5, 9, 0)),
    'Cmaj7': (0, (0, 4, 7, 11)), 'Am7': (9, (9, 0, 4, 7)), 'Gb': (6, (6, 10, 1)), 'C7': (0, (0, 4, 7, 10)),
    'Bbmaj7': (10, (10, 2, 5, 9)), 'Gm7': (7, (7, 10, 2, 5)), 'Eb7': (3, (3, 7, 10, 1)),
}

TRACKS = [
    ('lead', 56, 112, 64, 'ds'),     # trompet: synth-koper-lead
    ('horn', 60, 100, 52, 'ds'),     # hoorn: lead-verdubbeling / tweede stem
    ('sq', 4, 46, 72, 'psg'),        # PSG-blokgolf boven op de lead (Emerald)
    ('sq2', 6, 34, 40, 'psg'),       # PSG: tegenstem / arpeggio
    ('trb', 57, 104, 80, 'ds'),      # trombones: salsa-stoten
    ('str', 48, 84, 64, 'ds'),       # strijkers (B)
    ('piano', 0, 92, 84, 'ds'),      # montuno
    ('bass', 33, 118, 64, 'ds'),
    ('kit', 127, 104, 64, 'drum'),   # kick / snare / crash
    ('conga', 127, 88, 44, 'drum'),
    ('perc', 127, 66, 88, 'drum'),   # clave / campana / güiro / bongó
    ('timp', 47, 100, 64, 'ds'),
    ('shk', 122, 40, 64, 'psg'),
]
ORDER = ['lead', 'bass', 'kit', 'trb', 'horn', 'piano', 'conga', 'str', 'timp', 'perc']


def chords_of(spec):
    return [(spec, 0, 16)] if isinstance(spec, str) else [(spec[0], 0, 8), (spec[1], 8, 8)]


def first(spec):
    return spec if isinstance(spec, str) else spec[0]


class Kit:
    def __init__(self, a):
        self.a = a

    # ---- bas ----------------------------------------------------------------------------------------------------
    def tumbao(self, b, spec, nxt, vel=112):
        """Salsabas: kwint/grondtoon op 2-en, op de 4 al de grondtoon van het volgende akkoord (vooruitlopen)."""
        a = self.a
        r = place(CH[first(spec)][0], 33)
        if b % 4 == 0:
            a.n('bass', b, 0, 2, r, vel - 14)
        a.n('bass', b, 6, 5.5, r + 7 if r + 7 <= 48 else r - 5, vel)
        a.n('bass', b, 12, 3.5, place(CH[first(nxt)][0], 33), vel + 4)

    def drive(self, b, spec, vel=112):
        """Pokémon-bas: doorlopende 8en, in octaven springend."""
        for ch, s0, ln in chords_of(spec):
            r = place(CH[ch][0], 33)
            for k in range(ln // 2):
                self.a.n('bass', b, s0 + k * 2, 1.6, r + (12 if k % 2 else 0), vel if k % 2 == 0 else vel - 14)

    # ---- piano-montuno ---------------------------------------------------------------------------------------------
    def montuno(self, b, spec, vel=84, octave=False):
        """Montuno in 8en-syncopen: grondtoon op 1 en 4, terts/kwint op de offbeats; octaven op de accenten."""
        a = self.a
        for ch, s0, ln in chords_of(spec):
            tones = CH[ch][1]
            r, t, f = place(tones[0], 67), place(tones[1], 67), place(tones[2], 67)
            pat = [(0, r, 1), (2, f, 0), (4, t, 1), (6, f, 0), (10, t, 1), (12, r, 0), (14, f, 1)]
            for pos, n, acc in pat:
                if s0 <= pos < s0 + ln:
                    a.n('piano', b, pos, 1.5, n, vel + (8 if acc else -6))
                    if octave and acc:
                        a.n('piano', b, pos, 1.5, n - 12, vel - 10)

    # ---- slagwerk --------------------------------------------------------------------------------------------------
    def conga(self, b, vel=100, fill=False):
        a = self.a
        if fill:
            for k in range(8, 16):
                a.n('conga', b, k, 0.75, (CONGA_S, CONGA_O, TUMBA)[k % 3], 70 + k * 3)
            hits = [(0, CONGA_S, 54), (4, CONGA_S, vel)]
        else:
            hits = [(0, CONGA_S, 50), (4, CONGA_S, vel), (8, CONGA_S, 48), (12, CONGA_O, vel - 4), (14, CONGA_O, vel - 8)]
        if b % 2 and not fill:
            hits[-1] = (14, TUMBA, vel - 4)
        for pos, n, v in hits:
            a.n('conga', b, pos, 0.75, n, v)

    def clave(self, b, two_side, vel=64):
        drums(self.a, 'perc', b, [4, 8] if two_side else [0, 6, 12], CLAVES, vel)

    def campana(self, b, vel=58):
        drums(self.a, 'perc', b, [(0, vel + 10), (4, vel), (8, vel + 6), (12, vel)], COWBELL)

    def shaker(self, b, vel=60):
        for k in range(8):
            self.a.n('shk', b, k * 2 + 1, 0.5, 88, vel)

    def kick_snare(self, b, style='pkmn', crash=False):
        a = self.a
        if style == 'pkmn':      # Pokémon-gevecht: kick op 1 en 2-en (tresillo-start), snare op 2 en 4
            drums(a, 'kit', b, [(0, 118), (6, 100), (8, 110)], KICK, ln=1)
            drums(a, 'kit', b, [(4, 108), (12, 110)], SNARE)
        elif style == 'salsa':   # salsa: geen backbeat; zachte kick op de 'bombo' (2-en) en op 4
            drums(a, 'kit', b, [(6, 104), (12, 84)], KICK, ln=1)
        if crash:
            a.n('kit', b, 0, 2, CRASH, 96)

    def lead(self, b, text, vel=112, shift=0, horn=-12, sq=True):
        """Synth-koper: trompet + hoorn (octaaf lager) + PSG-blokgolf erover."""
        a = self.a
        ev = a.line('lead', b, text, vel=vel, shift=shift)
        if horn is not None:
            a.copy_to('horn', ev, horn, -16)
        if sq:
            a.copy_to('sq', ev, 0, -20)
        return ev


def third_below(n, scale):
    """Diatonische terts eronder binnen `scale` (pc-set)."""
    for d in (3, 4):
        if (n - d) % 12 in scale:
            return n - d
    return n - 3


def run_down(a, b, part, start, count, vel=104, step=1, shift=0):
    for k in range(count):
        a.n(part, b, k, 0.85, start - k * step + shift, vel)


# ======================================================================================================================
# A: D-mineur, Pokémon-drums + salsapercussie, 192 bpm
# ======================================================================================================================
A_HOOK = ['D5:6 A5:6 G5:4', 'F5:6 D5:6 Bb4:4', 'E5:6 G5:6 C6:4', 'Bb5:4 A5:4 G5:2 E5:2 C#5:4',
          'D5:6 A5:6 G5:4', 'F5:6 A5:6 Bb5:4', 'G5:6 Bb5:6 Eb6:4', 'D6:4 C#6:4 r:2 A5:2 E5:2 C#5:2']
A_CH = ['Dm', 'Bb', 'C', 'A7', 'Dm', 'Bb', 'Eb', 'A7']
A_B = ['Bb4:12 C5:4', 'E5:12 G5:4', 'E5:8 C5:8', 'D5:16', 'Bb4:12 D5:4', 'E5:8 G5:8', 'G5:8 Bb5:8', 'A5:12 r:4']
A_BCH = ['Bb', 'C', 'Am', 'Dm', 'Gm', 'C', 'Eb', 'A7']
D_MIN = {2, 4, 5, 7, 9, 10, 0, 1}


def sketch_a():
    a = Arr('vs_trainer_a', 192, TRACKS)
    k = Kit(a)
    I, A1, A2, B, END = 0, 2, 10, 18, 26
    # intro: unisono-stoten in tresillo (D, dan bII), pauken; chromatische loop naar de hook
    for pos, nm in ((0, 'D'), (3, 'D'), (6, 'D'), (10, 'Eb'), (12, 'Eb'), (14, 'E')):
        n = p(nm + '4')
        a.n('lead', I, pos, 1.2, n + 12, 118)
        a.n('trb', I, pos, 1.2, n - 12, 116)
        a.n('horn', I, pos, 1.2, n, 108)
        a.n('sq', I, pos, 1.2, n + 12, 100)
        a.n('bass', I, pos, 1.2, place(p(nm + '2') % 12, 33), 118)
        a.n('timp', I, pos, 1, place(p(nm + '2') % 12, 38), 112)
    a.n('kit', I, 0, 2, CRASH, 100)
    chrom = [p('D6') - j for j in range(13)] + [None, p('C#5'), None]
    for j, n in enumerate(chrom):
        if n is not None:
            a.n('lead', I + 1, j, 0.85, n, 104 + j)
            a.n('sq', I + 1, j, 0.85, n, 90)
    drums(a, 'conga', I + 1, [(j, 70 + j * 3) for j in range(8, 16)], CONGA_S)
    drums(a, 'kit', I + 1, [(12, 90), (13, 100), (14, 110), (15, 118)], SNARE)
    for j in range(8):
        a.n('bass', I + 1, j * 2, 1.6, p('D3') - j, 110)

    for i in range(8):
        for sec, b in (('A1', A1 + i), ('A2', A2 + i)):
            nxt = A_CH[(i + 1) % 8]
            k.lead(b, A_HOOK[i], vel=112 if sec == 'A1' else 116, horn=None if sec == 'A1' else -12)
            k.tumbao(b, A_CH[i], nxt)
            k.montuno(b, A_CH[i], vel=78 if sec == 'A1' else 86)
            k.conga(b, fill=(i == 7))
            k.kick_snare(b, 'pkmn', crash=(i == 0))
            k.shaker(b)
            if sec == 'A1':
                k.clave(b, two_side=(i % 2 == 0))
            else:
                k.campana(b)
            # A2: trombones in tertsen-onder als antwoord op de lange noten, PSG-tegenstem in 8en
            if sec == 'A2':
                tones = CH[A_CH[i]][1]
                for pos in (13, 14):
                    a.n('trb', b, pos, 1, place(tones[1], 55), 108)
                arp = sorted(place(t, 74) for t in tones[:3])
                for j in range(8):
                    a.n('sq2', b, j * 2, 1.4, arp[[0, 1, 2, 1][j % 4]], 80)
    # B: contrast in F/relatief; lange noten op strijkers + hoorn, puur salsaritme (geen backbeat), bongó
    for i in range(8):
        b = B + i
        nxt = A_BCH[(i + 1) % 8] if i < 7 else 'Dm'
        ev = a.line('str', b, A_B[i], vel=100, legato=0.95)
        a.copy_to('horn', ev, -12, -8)
        k.tumbao(b, A_BCH[i], nxt, vel=104)
        k.montuno(b, A_BCH[i], vel=82)
        k.conga(b, vel=92)
        k.kick_snare(b, 'salsa')
        k.clave(b, two_side=(i % 2 == 0), vel=58)
        drums(a, 'perc', b, [(1, 60), (3, 50), (5, 60), (7, 50), (9, 60), (11, 50), (13, 60), (15, 50)], BONGO_H)
        k.shaker(b, 50)
    # laatste maat B: trombones + trompet in een opstijgende stoot naar de hook, snare-roffel
    for j, nm in enumerate(('A3', 'C#4', 'E4', 'G4', 'A4', 'C#5', 'E5', 'G5')):
        a.n('trb', B + 7, 8 + j, 0.85, p(nm) - 12 if j < 4 else p(nm) - 12, 104 + j * 2)
    drums(a, 'kit', B + 7, [(12, 92), (13, 102), (14, 110), (15, 120)], SNARE)
    a.n('timp', B + 7, 12, 1, p('A2'), 110)
    a.build(A1, END, ORDER)


# ======================================================================================================================
# B: A-mineur, puurder salsa: vraag (lead) en antwoord (trombones), mambo-riff in B, 188 bpm
# ======================================================================================================================
B_HOOK = ['A5:3 E5:3 A5:2 B5:3 C6:5', 'D6:3 C6:3 A5:2 F5:8', 'G5:3 D5:3 G5:2 A5:3 B5:5', 'C6:3 B5:3 G5:2 E5:8',
          'F5:3 A5:3 C6:2 F6:3 E6:5', 'D6:3 C6:3 Bb5:2 F5:8', 'G#5:4 B5:4 D6:4 F6:4', 'E6:6 D6:2 C6:2 B5:2 G#5:4']
B_CH = ['Am', 'Dm', 'G', 'C', 'F', 'Bb', 'E7', 'E7']
B_MAMBO = ['r:2 A4:1 r:1 A4:2 C5:2 r:2 B4:2 A4:2 E4:2', 'r:2 F4:1 r:1 F4:2 A4:2 r:2 G4:2 F4:2 D4:2']
B_BCH = ['Dm', 'Am', 'Dm', 'E7', 'F', 'G', 'Bb', 'E7']
A_MIN = {9, 11, 0, 2, 4, 5, 7, 10, 8}


def sketch_b():
    a = Arr('vs_trainer_b', 188, TRACKS)
    k = Kit(a)
    I, A1, A2, B, END = 0, 2, 10, 18, 26
    # intro: montuno + clave alleen (maat 0), dan koperstoten (bloque) in tresillo en een timbales-achtige roffel
    k.montuno(I, 'Am', vel=86)
    k.clave(I, two_side=True, vel=70)
    a.n('bass', I, 12, 3.5, p('A1') + 12, 110)
    for pos, nm in ((0, 'E5'), (3, 'E5'), (6, 'F5'), (8, 'F5'), (10, 'E5')):
        a.n('lead', I + 1, pos, 1.2, p(nm), 116)
        a.n('sq', I + 1, pos, 1.2, p(nm), 96)
        a.n('trb', I + 1, pos, 1.2, p(nm) - 12 - (4 if nm == 'E5' else 3), 112)
        a.n('timp', I + 1, pos, 1, p('E2') + (1 if nm == 'F5' else 0), 108)
    drums(a, 'perc', I + 1, [(12, 70), (13, 80), (14, 90), (15, 100)], ARO)
    drums(a, 'conga', I + 1, [(12, 80), (14, 100)], CONGA_O)
    a.n('kit', I + 1, 0, 2, CRASH, 92)

    for i in range(8):
        for sec, b in (('A1', A1 + i), ('A2', A2 + i)):
            nxt = B_CH[(i + 1) % 8]
            ev = k.lead(b, B_HOOK[i], vel=110 if sec == 'A1' else 114, horn=None)
            if sec == 'A2':   # tweede stem in de hoorn (terts onder)
                for s, e, n, v in ev:
                    a.parts['horn'].append([s, e, third_below(n, A_MIN) - 12, v - 12])
            k.tumbao(b, B_CH[i], nxt)
            k.montuno(b, B_CH[i], vel=80)
            k.conga(b, fill=(i == 7))
            k.kick_snare(b, 'salsa', crash=(i == 0))
            if sec == 'A1':
                k.clave(b, two_side=(i % 2 == 0), vel=60)
            else:
                k.campana(b, 54)
            k.shaker(b, 56)
            if i % 2 == 1 and i != 7:   # antwoord: trombones op de lange noot (bloque op de 3-kant)
                tones = CH[B_CH[i]][1]
                for pos in (10, 12, 14):
                    a.n('trb', b, pos, 1, place(tones[0], 50), 112)
                    a.n('sq2', b, pos, 1, place(tones[1], 65), 90)
    # B: mambo: trombone-riff in tertsen, trompet erboven in de tweede helft; daarna terug
    for i in range(8):
        b = B + i
        nxt = B_BCH[(i + 1) % 8] if i < 7 else 'Am'
        riff = B_MAMBO[i % 2] if i < 6 else ('E4:2 r:2 E4:2 r:2 F4:4 E4:4' if i == 6 else 'E4:8 G#4:4 B4:4')
        ev = a.line('trb', b, riff, vel=112, shift=0 if B_BCH[i] in ('Dm', 'Am', 'E7') else 0)
        for s, e, n, v in ev:   # tertsen in de hoorn (warmer dan een tweede trombone)
            a.parts['horn'].append([s, e, third_below(n, A_MIN) + 12, v - 14])
        if i >= 4:
            k.lead(b, riff, vel=108, shift=12, horn=None)
        k.tumbao(b, B_BCH[i], nxt, vel=108)
        k.montuno(b, B_BCH[i], vel=84, octave=False)
        k.conga(b)
        k.kick_snare(b, 'salsa')
        if i % 2 == 0 or i >= 6:
            drums(a, 'perc', b, [(0, 66), (8, 62)], COWBELL)
        k.shaker(b, 56)
    drums(a, 'kit', B + 7, [(12, 92), (13, 102), (14, 110), (15, 120)], SNARE)
    a.build(A1, END, ORDER)


# ======================================================================================================================
# C: F-majeur/mixolydisch (geschreven in C, -7), klassieke Pokémon-drive in A, salsa-break in B, 196 bpm
# ======================================================================================================================
C_HOOK = ['E5:2 G5:2 C6:8 B5:2 C6:2', 'D6:4 C6:2 Bb5:2 F5:8', 'A5:2 C6:2 F6:8 E6:2 F6:2', 'G6:4 F6:2 E6:2 C6:8',
          'C6:2 Eb6:2 Ab6:8 G6:2 Ab6:2', 'Bb6:4 Ab6:2 G6:2 F6:8', 'F6:4 Db6:4 Ab5:4 F5:4', 'G5:2 B5:2 D6:2 F6:2 G6:4 r:4']
C_CH = ['C', 'Bb', 'F', 'C', 'Ab', 'Bb', 'Db', 'G7']
C_BCH = ['Dm7', 'G7', 'Cmaj7', 'Am7', 'F', 'G', 'Ab', 'G7']
C_B = ['r:16', 'r:16', 'r:16', 'r:16', 'A5:12 G5:4', 'B5:12 D6:4', 'C6:8 Eb6:8', 'D6:12 r:4']
SH = -7


def sketch_c():
    a = Arr('vs_trainer_c', 196, TRACKS)
    k = Kit(a)
    I, A1, A2, B, END = 0, 2, 10, 18, 26

    def tr(spec):   # akkoordnaam transponeren (-7: C -> F)
        names = {0: 'C', 1: 'Db', 2: 'D', 3: 'Eb', 4: 'E', 5: 'F', 6: 'Gb', 7: 'G', 8: 'Ab', 9: 'A', 10: 'Bb', 11: 'B'}
        if isinstance(spec, tuple):
            return tuple(tr(s) for s in spec)
        root = [n for n in ('Db', 'Eb', 'Gb', 'Ab', 'Bb', 'C', 'D', 'E', 'F', 'G', 'A', 'B') if spec.startswith(n)][0]
        new = names[(CH[spec][0] + SH) % 12]
        out = new + spec[len(root):]
        if out not in CH:
            pcs = tuple((x + SH) % 12 for x in CH[spec][1])
            CH[out] = ((CH[spec][0] + SH) % 12, pcs)
        return out

    # intro: Emerald-achtig: hoge 16en-loop chromatisch omlaag over stoten, pauken in tresillo
    for pos in (0, 3, 6, 8, 11, 14):
        a.n('timp', I, pos, 1, p('F2'), 112)
        a.n('trb', I, pos, 1.2, p('F3'), 112)
        a.n('bass', I, pos, 1.2, p('F2'), 116)
    for j in range(16):
        n = p('C6') + SH + 12 - j if j < 12 else p('C6') + SH + 12 - 12 + [0, 2, 4, 5][j - 12] - 12
        a.n('lead', I, j, 0.85, n, 100 + j)
        a.n('sq', I, j, 0.85, n, 88)
    a.n('kit', I, 0, 2, CRASH, 96)
    for pos, nm in ((0, 'Db'), (3, 'Db'), (6, 'Eb'), (8, 'Eb'), (10, 'E'), (12, 'E')):
        n = place(p(nm + '4') % 12, 60)
        a.n('lead', I + 1, pos, 1.4, n + 12, 116)
        a.n('horn', I + 1, pos, 1.4, n, 108)
        a.n('trb', I + 1, pos, 1.4, n - 12, 110)
        a.n('bass', I + 1, pos, 1.4, place(n % 12, 33), 116)
    drums(a, 'kit', I + 1, [(12, 90), (13, 100), (14, 110), (15, 118)], SNARE)
    drums(a, 'conga', I + 1, [(14, 100), (15, 106)], CONGA_O)

    for i in range(8):
        for sec, b in (('A1', A1 + i), ('A2', A2 + i)):
            ch = tr(C_CH[i])
            k.lead(b, C_HOOK[i], vel=110 if sec == 'A1' else 114, shift=SH, horn=None if sec == 'A1' else -12)
            k.drive(b, ch)
            k.kick_snare(b, 'pkmn', crash=(i in (0, 4)))
            k.conga(b, vel=92, fill=(i == 7 and sec == 'A2'))
            k.shaker(b, 58)
            tones = CH[ch][1]
            arp = sorted(place(t, 67) for t in tones[:3])
            for j in range(16):   # PSG-arpeggio in 16en (Gen 3-motoriek), A2 een octaaf hoger
                a.n('sq2', b, j, 0.7, arp[[0, 1, 2, 1][j % 4]] + (12 if sec == 'A2' else 0), 76 if j % 4 == 0 else 60)
            if sec == 'A2':       # montuno erbij (salsa-kleur onder de Pokémon-drive)
                k.montuno(b, ch, vel=70, octave=False)
    # B: salsa-break: 4 maten alleen montuno + tumbao + conga's + clave, dan strijkers/hoorn en de opbouw
    for i in range(8):
        b = B + i
        ch = tr(C_BCH[i])
        nxt = tr(C_BCH[i + 1]) if i < 7 else tr('C')
        k.tumbao(b, ch, nxt, vel=110)
        k.montuno(b, ch, vel=90)
        k.conga(b, vel=104, fill=(i == 3))
        k.clave(b, two_side=(i % 2 == 0), vel=66)
        k.shaker(b, 54)
        if i >= 4:
            ev = a.line('str', b, C_B[i], vel=104, shift=SH, legato=0.95)
            a.copy_to('horn', ev, -12, -6)
            k.campana(b, 58)
            k.kick_snare(b, 'salsa')
        else:
            drums(a, 'perc', b, [(1, 60), (3, 50), (5, 60), (7, 50), (9, 60), (11, 50), (13, 60), (15, 50)], BONGO_H)
            drums(a, 'perc', b, [(0, 52), (2, 44), (4, 52), (6, 44), (8, 52), (10, 44), (12, 52), (14, 44)], GUIRO_S)
    drums(a, 'kit', B + 7, [(12, 92), (13, 102), (14, 110), (15, 120)], SNARE)
    a.n('timp', B + 7, 12, 1, p('C2') + 0, 110)
    a.build(A1, END, ORDER)


SONGS = {'a': sketch_a, 'b': sketch_b, 'c': sketch_c}

if __name__ == '__main__':
    for name in (sys.argv[1:] or SONGS):
        SONGS[name]()
