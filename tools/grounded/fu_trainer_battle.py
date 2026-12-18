#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Trainer, ronde 4 (van scratch, rond een rolverdeling).

Ronde 1-3 zijn afgekeurd; alle feedback letterlijk in docs/concept/muziek/TRAINER_BATTLE.md. Ronde 3: "de hoorn bepaalt
de hele melodie en gaat van begin tot eind niet weg". Jordi (18 dec): "en begin gewoon van scratch he" / "dat werkt beter
dan aanpassen": niets uit ronde 1-3 hergebruikt (nieuwe toonsoort, melodieën, akkoorden, baslijn, intro).

Uitgangspunt is de gemeten rolkaart van mus_vs_trainer (TRAINER_BATTLE.md §11): de melodie verhuist tussen instrumenten,
het vorige instrument wordt begeleiding, en er is een stuk zonder melodie. D-mineur (met Eb als bII), 188 bpm.
  intro  4 maten  loopje op strijkers + orgel, koperstoten, groove
  A      8 maten  trompet melodie, hoorn antwoordt (1-4); strijkers nemen over, koper stoot mee (5-8)
  B      8 maten  F-majeur-kant: strijkers lange melodie, PSG tegenmelodie in 8en, orgel en hoorn begeleiden
  C      8 maten  geen melodie: basriff + pauken, koperstoten als ritme, PSG-riff, opbouw
  D      8 maten  PSG-duet melodie (Gen 3-kleur), piano comping, strijkers pad
  E      8 maten  climax: hoorn melodie, strijkers lopende 8en, trompet erbij in de laatste vier maten
Kleuren (alleen het spoor 'tint' verschilt):
  624 MUS_FU_VS_TRAINER_A  percussie (conga's, bongó)
  625 MUS_FU_VS_TRAINER_B  Andes (zachte charango-slagen, bombo)
  626 MUS_FU_VS_TRAINER_C  latin rock (gedempte gitaar)
Gebruik: python3 tools/grounded/fu_trainer_battle.py [perc andes rock]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import Arr, p, place, drums, BAR, KICK, SNARE, CRASH, CONGA_S, CONGA_O, BONGO_H, BOMBO

STRINGS, HORN, TRUMPET, ORGAN, PIANO, TOM = 48, 60, 56, 17, 0, 117
CH = {
    'Dm': (2, (2, 5, 9)), 'Bb': (10, (10, 2, 5)), 'C': (0, (0, 4, 7)), 'A7': (9, (9, 1, 4, 7)),
    'Eb': (3, (3, 7, 10)), 'Gm': (7, (7, 10, 2)), 'F': (5, (5, 9, 0)),
}
D_MIN = {2, 4, 5, 7, 9, 10, 0, 1, 3}

A_CH = ['Dm', 'Bb', 'Gm', 'A7', 'Dm', 'Eb', 'C', 'A7']
A_MEL = ['D5:3 A4:1 D5:2 F5:2 E5:2 D5:2 A5:4', 'Bb5:6 A5:2 G5:2 F5:2 D5:4',
         'r:2 G5:2 Bb5:2 D6:4 C6:2 Bb5:2 A5:2', 'A5:8 r:2 C#5:2 E5:2 G5:2',
         'F5:4 E5:2 D5:2 A5:6 G5:2', 'G5:4 F5:2 Eb5:2 Bb5:6 A5:2',
         'G5:2 E5:2 C5:2 E5:2 G5:4 C6:4', 'C#6:6 A5:2 E5:4 C#5:4']
B_CH = ['Bb', 'F', 'C', 'Dm', 'Bb', 'F', 'Gm', 'A7']
B_MEL = ['D6:8 C6:4 Bb5:4', 'A5:12 F5:4', 'G5:8 A5:4 Bb5:4', 'A5:16',
         'D6:8 C6:4 D6:4', 'F6:8 E6:4 C6:4', 'D6:6 C6:2 Bb5:4 G5:4', 'A5:8 C#6:8']
C_CH = ['Dm', 'Dm', 'Bb', 'Bb', 'Gm', 'Gm', 'A7', 'A7']
D_CH = ['Gm', 'C', 'F', 'Bb', 'Eb', 'Bb', 'A7', 'A7']
D_MEL = ['G5:2 A5:2 Bb5:4 D6:4 C6:2 Bb5:2', 'C6:2 Bb5:2 A5:2 G5:2 E5:4 C5:4',
         'F5:2 G5:2 A5:4 C6:4 Bb5:2 A5:2', 'Bb5:6 A5:2 F5:4 D5:4',
         'G5:2 Bb5:2 Eb6:4 D6:2 C6:2 Bb5:4', 'D6:2 C6:2 Bb5:2 A5:2 F5:4 D5:4',
         'E5:2 G5:2 A5:2 C#6:2 E6:4 G6:4', 'F6:2 E6:2 D6:2 C#6:2 A5:4 E5:4']
E_CH = ['Dm', 'Bb', 'C', 'F', 'Gm', 'Eb', 'A7', 'A7']
E_MEL = ['A4:4 D5:4 F5:6 E5:2', 'D5:4 F5:2 D5:2 Bb4:8', 'C5:4 E5:4 G5:6 F5:2', 'F5:2 E5:2 F5:4 A5:8',
         'G5:4 F5:2 D5:2 Bb4:4 D5:4', 'Eb5:4 G5:4 Bb5:6 A5:2', 'A5:6 G5:2 E5:4 C#5:4', 'E5:4 F5:2 G5:2 A5:4 C#5:4']

TRACKS = [   # elk instrument een eigen spoor (geen programmawissels)
    ('tpt', TRUMPET, 104, 70, 'ds'), ('horn', HORN, 100, 58, 'ds'), ('str', STRINGS, 96, 40, 'ds'),
    ('str2', STRINGS, 86, 84, 'ds'), ('organ', ORGAN, 72, 88, 'ds'), ('piano', PIANO, 80, 76, 'ds'),
    ('bass', 33, 114, 64, 'ds'), ('kit', 127, 100, 64, 'drum'),
    ('timp', 47, 96, 60, 'ds'), ('tom', TOM, 88, 70, 'ds'), ('tint', 127, 70, 64, 'drum'),
    ('sqA', 4, 36, 84, 'psg'), ('sqB', 6, 30, 44, 'psg'), ('hat', 122, 32, 64, 'psg'),
]
ORDER = ['tpt', 'horn', 'str', 'piano', 'organ', 'bass', 'kit', 'timp', 'tom', 'str2', 'tint']
LAYERS = ['tpt', 'horn', 'str', 'str2', 'organ', 'piano', 'bass', 'kit', 'timp', 'sqA', 'sqB', 'tint']


def third_below(n):
    return n - (3 if (n - 3) % 12 in D_MIN else 4)


def build(tint):
    prog = {'perc': 127, 'andes': 26, 'rock': 31}[tint]
    kind = 'drum' if tint == 'perc' else 'ds'
    vol = {'perc': 76, 'andes': 64, 'rock': 60}[tint]
    tracks = [t if t[0] != 'tint' else ('tint', prog, vol, 76 if tint == 'andes' else 52, kind) for t in TRACKS]
    if tint == 'andes':
        tracks.append(('tint2', 127, 72, 64, 'drum'))
    name = {'perc': 'vs_trainer_a', 'andes': 'vs_trainer_b', 'rock': 'vs_trainer_c'}[tint]
    a = Arr(name, 188, tracks)

    def root(ch, lo=26):
        return place(CH[ch][0], lo)

    def tones(ch, lo):
        return sorted(place(t, lo) for t in CH[ch][1][:3])

    # ---- ritmesectie -------------------------------------------------------------------------------------------------
    def bass_drive(b, ch, nxt):
        """8en: grondtoon, octaaf, kwint; laatste 8e nadert het volgende akkoord."""
        r = root(ch)
        line = [r, r, r + 12, r, r + 7, r, r + 12 if ch != 'A7' else r + 10, None]
        t = root(nxt) if nxt else r
        line[7] = t + 1 if t + 1 != r else r + 7
        for k, n in enumerate(line):
            a.n('bass', b, k * 2, 1.5, n, 118 if k in (0, 4) else 100)

    def bass_half(b, ch, nxt):
        r = root(ch)
        t = root(nxt) if nxt else r
        for pos, n, ln in ((0, r, 5), (6, r + 7, 1.6), (8, r + 12, 3.6), (12, r + 7, 1.6),
                           (14, t - 1 if t - 1 >= 26 else t + 2, 1.6)):
            a.n('bass', b, pos, ln, n, 108)

    def bass_riff(b, ch, k):
        """Stuk C: gesyncopeerde riff (de motor van het melodieloze stuk)."""
        r = root(ch)
        pat = [(0, 0), (2, 0), (3, 12), (5, 0), (6, 10), (8, 0), (10, 0), (11, 12), (13, 7), (14, 5 if k % 2 else 3)]
        for pos, iv in pat:
            a.n('bass', b, pos, 1.2 if pos % 2 else 1.6, r + iv, 116 if pos in (0, 8) else 98)

    def drums_drive(b, fill=False, crash=False):
        drums(a, 'kit', b, [(0, 118), (3, 84), (8, 110), (10, 90)], KICK, ln=1)
        drums(a, 'kit', b, [(4, 112), (12, 112)], SNARE)
        if not fill:
            drums(a, 'kit', b, [(9, 38), (15, 46)], SNARE)
        else:
            for k, (pos, n) in enumerate(((8, 57), (10, 53), (11, 50), (12, 47))):
                a.n('tom', b, pos, 0.9, n, 100 + k * 5)
            drums(a, 'kit', b, [(13, 100), (14, 110), (15, 120)], SNARE)
        if crash:
            a.n('kit', b, 0, 2, CRASH, 96)
        for k in range(8):
            a.n('hat', b, k * 2 + 1, 0.5, 88, 54 if k % 2 else 44)

    def drums_half(b, fill=False):
        drums(a, 'kit', b, [(0, 108), (6, 80), (10, 88)], KICK, ln=1)
        drums(a, 'kit', b, [(8, 104)], SNARE)
        drums(a, 'kit', b, [(14, 38)], SNARE)
        if fill:
            for k, (pos, n) in enumerate(((12, 57), (13, 53), (14, 50), (15, 47))):
                a.n('tom', b, pos, 0.9, n, 98 + k * 6)
        for k in range(4):
            a.n('hat', b, k * 4 + 2, 0.5, 88, 48)

    def timp(b, ch, pat=((0, 0, 112), (8, 7, 96))):
        r = root(ch, 38)
        r = r - 12 if r > 49 else r
        for pos, iv, v in pat:
            a.n('timp', b, pos, 1, r + iv, v)

    def tint_bar(b, ch, mode):
        if tint == 'perc':
            hits = [(2, CONGA_S, 70), (6, CONGA_O, 90), (10, CONGA_S, 66), (14, CONGA_O, 84), (15, BONGO_H, 58)] \
                if mode == 'A' else [(6, CONGA_O, 72), (14, CONGA_O, 66)]
            for pos, n, v in hits:
                a.n('tint', b, pos, 0.75, n, v)
        elif tint == 'andes':
            r = place(CH[ch][0], 57)
            for pos in ((2, 6, 10, 14) if mode == 'A' else (6, 14)):
                a.n('tint', b, pos, 0.8, r, 90)
            if mode == 'A':
                drums(a, 'tint2', b, [(0, 104), (10, 80)], BOMBO, ln=1)
        elif tint == 'rock':
            r = place(CH[ch][0], 50)
            step = 2 if mode == 'A' else 8
            for k in range(16 // step):
                a.n('tint', b, k * step, 1.1 if mode == 'A' else 2, r, 96 if k % 2 == 0 else 78)

    def pad(b, ch, part='str', part2='str2', vel=70, lo=60):
        t = tones(ch, lo)
        a.n(part, b, 0, 15.4, t[1], vel)
        if part2:
            a.n(part2, b, 0, 15.4, t[2], vel - 6)

    def comp(b, ch, part, pat, vel=80, lo=60):
        t = tones(ch, lo)
        for pos, ln in pat:
            for n in t[1:]:
                a.n(part, b, pos, ln, n, vel)

    def stabs(b, ch, pat, vel=96):
        """Korte koperstoten (ritme, geen melodie)."""
        t = tones(ch, 62)
        for pos in pat:
            a.n('tpt', b, pos, 1.2, t[2], vel)
            a.n('horn', b, pos, 1.2, t[0], vel - 6)

    # ---- intro ---------------------------------------------------------------------------------------------------
    run = ['D6', 'C#6', 'Bb5', 'A5', 'G5', 'F5', 'E5', 'D5', 'C#5', 'D5', 'E5', 'F5', 'G5', 'A5', 'Bb5', 'C#6']
    for j, nm in enumerate(run):
        a.n('str', 0, j, 0.9, p(nm), 98 + j)
        if j % 2 == 0:
            a.n('organ', 0, j, 0.9, p(nm) - 12, 80)
        a.n('timp', 0, j, 0.9, p('A1'), 60 + j * 3)
    a.n('kit', 0, 0, 2, CRASH, 100)
    for part, sh, v in (('tpt', 0, 114), ('horn', -12, 108), ('str', 12, 100)):
        a.line(part, 1, 'D5:2 D5:2 D5:2 r:2 F5:2 E5:1 Eb5:1 D5:4', vel=v, shift=sh, legato=0.7)
    for pos in (0, 2, 4, 12):
        a.n('timp', 1, pos, 1, p('D2'), 112)
    drums(a, 'kit', 1, [(0, 116), (2, 110), (4, 116), (12, 116)], KICK, ln=1)
    a.n('kit', 1, 12, 2, CRASH, 96)
    for b in (2, 3):
        bass_drive(b, 'Dm', 'Dm')
        drums_drive(b, fill=(b == 3))
        timp(b, 'Dm')
        comp(b, 'Dm', 'organ', ((2, 1), (6, 1), (10, 1), (14, 1)), vel=76)
        tint_bar(b, 'Dm', 'A')
    stabs(2, 'Bb', (12,)); stabs(2, 'C', (14,)); stabs(3, 'Dm', (0, 3, 6))

    # ---- loop ----------------------------------------------------------------------------------------------------
    A0, B0, C0, D0, E0, END = 4, 12, 20, 28, 36, 44
    chords = A_CH + B_CH + C_CH + D_CH + E_CH
    def nxt(b):
        return chords[(b - A0 + 1) % len(chords)]
    roles = {}

    # A: trompet melodie, hoorn antwoordt; daarna strijkers melodie, koper stoot mee
    for k in range(8):
        b, ch = A0 + k, A_CH[k]
        if k < 4:
            a.line('tpt', b, A_MEL[k], vel=112, legato=0.88)
            if k % 2 == 1:                                     # hoorn antwoordt in de lange noten
                t = tones(ch, 55)
                for pos, n in ((8, t[0]), (10, t[1]), (12, t[2])):
                    a.n('horn', b, pos, 1.8 if pos < 12 else 3.4, n, 98)
            pad(b, ch, vel=64)
            roles[b] = 'trompet melodie, hoorn antwoordt, strijkers pad'
        else:
            a.line('str', b, A_MEL[k], vel=112, legato=0.92)
            stabs(b, ch, (6, 14), vel=88)
            comp(b, ch, 'organ', ((0, 7.4), (8, 7.4)), vel=64, lo=55)
            roles[b] = 'strijkers melodie, koperstoten, orgel'
        bass_drive(b, ch, nxt(b)); drums_drive(b, fill=(k % 4 == 3), crash=(k % 4 == 0)); timp(b, ch)
        tint_bar(b, ch, 'A')

    # B: majeur-kant, halve tijd: strijkers lange melodie, PSG tegenmelodie in 8en, orgel offbeats, hoorn pad
    for k in range(8):
        b, ch = B0 + k, B_CH[k]
        a.line('str', b, B_MEL[k], vel=108, legato=0.95)
        t = tones(ch, 67)
        cm = [t[0], t[1], t[2], t[1], t[0] + 12, t[2], t[1], t[0]] if k % 2 == 0 else \
             [t[2], t[1], t[0], t[1], t[2], t[0] + 12, t[1] + 12, t[0] + 12]
        for j, n in enumerate(cm):
            a.n('sqA', b, j * 2, 1.6, n, 70 if j % 2 == 0 else 60)
        comp(b, ch, 'organ', ((2, 1), (6, 1), (10, 1), (14, 1)), vel=70)
        pad(b, ch, part='horn', part2=None, vel=66, lo=50)
        bass_half(b, ch, nxt(b)); drums_half(b, fill=(k == 7))
        if k % 2 == 0:
            timp(b, ch, ((0, 0, 104),))
        tint_bar(b, ch, 'B')
        roles[b] = 'strijkers melodie, PSG tegenmelodie, orgel, hoorn pad'

    # C: geen melodie: basriff, pauken, koperstoten als ritme, PSG-riff vanaf maat 5, opbouw
    for k in range(8):
        b, ch = C0 + k, C_CH[k]
        bass_riff(b, ch, k)
        timp(b, ch, ((0, 0, 112), (3, 0, 90), (6, 7, 96), (8, 0, 108), (11, 0, 88), (14, 7, 100)))
        stabs(b, ch, (0, 3, 6) if k % 2 == 0 else (14,), vel=94)
        a.n('organ', b, 0, 15.4, tones(ch, 50)[2], 62)
        if k >= 4:
            t = tones(ch, 62)
            for j in range(16):
                a.n('sqA', b, j, 0.6, [t[0], t[2], t[0] + 12, t[2]][j % 4], 74 if j % 4 == 0 else 58)
        if k >= 2:
            a.n('str2', b, 0, 15.4, tones(ch, 55)[1], 60 + k * 3)
        drums(a, 'kit', b, [(0, 112), (8, 104)], KICK, ln=1)
        drums(a, 'kit', b, [(12, 100)] if k < 4 else [(4, 100), (12, 106)], SNARE)
        for j in range(8 if k >= 4 else 4):
            a.n('hat', b, j * (2 if k >= 4 else 4) + (1 if k >= 4 else 2), 0.5, 88, 50)
        tint_bar(b, ch, 'B' if k < 4 else 'A')
        roles[b] = 'geen melodie: basriff, pauken, koperstoten' + (', PSG-riff' if k >= 4 else '')
    a.n('kit', C0, 0, 2, CRASH, 100)
    drums(a, 'kit', C0 + 7, [(8, 88), (9, 94), (10, 100), (11, 106), (12, 110), (13, 114), (14, 118), (15, 124)], SNARE)
    for j, nm in enumerate(['A4', 'Bb4', 'B4', 'C5', 'C#5', 'D5', 'D#5', 'E5']):
        a.n('str', C0 + 7, j * 2, 1.8, p(nm), 96 + j * 3)

    # D: PSG-duet melodie, piano comping, strijkers pad
    for k in range(8):
        b, ch = D0 + k, D_CH[k]
        ev = a.line('sqA', b, D_MEL[k], vel=80, legato=0.85)
        for s, e, n, v in ev:
            a.parts['sqB'].append([s, e, third_below(n), v - 8])
        comp(b, ch, 'piano', ((0, 1), (6, 1), (10, 1)), vel=86, lo=58)
        pad(b, ch, part2=None, vel=62, lo=55)
        bass_drive(b, ch, nxt(b)); drums_drive(b, fill=(k % 4 == 3), crash=(k == 0)); timp(b, ch)
        tint_bar(b, ch, 'A')
        roles[b] = 'PSG-duet melodie, piano, strijkers pad'

    # E: climax: hoorn melodie, strijkers lopende 8en; trompet erbij (octaaf boven) in de laatste vier maten
    for k in range(8):
        b, ch = E0 + k, E_CH[k]
        ev = a.line('horn', b, E_MEL[k], vel=112, legato=0.9)
        if k >= 4:
            a.copy_to('tpt', ev, shift=12, vel=-4)
        t = tones(ch, 62)
        run8 = [t[0], t[1], t[2], t[0] + 12, t[2], t[1], t[0], t[1]] if k % 2 == 0 else \
               [t[2], t[0] + 12, t[1] + 12, t[0] + 12, t[2], t[1], t[2], t[0] + 12]
        for j, n in enumerate(run8):
            a.n('str', b, j * 2, 1.6, n, 84 if j % 2 == 0 else 72)
        if k < 4:
            comp(b, ch, 'organ', ((2, 1), (6, 1), (10, 1), (14, 1)), vel=68)
        bass_drive(b, ch, nxt(b)); drums_drive(b, fill=(k % 4 == 3), crash=(k % 4 == 0)); timp(b, ch)
        tint_bar(b, ch, 'A')
        roles[b] = 'hoorn melodie, strijkers lopende 8en' + (' + trompet' if k >= 4 else ', orgel')

    order = ORDER[:-1] + (['tint2'] if tint == 'andes' else []) + ORDER[-1:]
    a.build(A0, END, order)
    for b in range(A0, END):
        if b == A0 or roles.get(b) != roles.get(b - 1):
            print('  maat %2d: %s' % (b, roles.get(b)))
    low = []
    for b in range(A0, END):
        act = [l for l in LAYERS if any(b * BAR <= e[0] < (b + 1) * BAR for e in a.parts.get(l, []))]
        if len(act) < 5:
            low.append((b, len(act)))
    print('  maten met < 5 actieve lagen:', low or 'geen')


SONGS = {'perc': lambda: build('perc'), 'andes': lambda: build('andes'), 'rock': lambda: build('rock')}

if __name__ == '__main__':
    for name in (sys.argv[1:] or SONGS):
        SONGS[name]()
