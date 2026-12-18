#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Trainer, ronde 3 (gelaagd, in drie lichte Latijnse kleuren).

Ronde 1 (salsa) en ronde 2 (één lijn per frase) zijn afgekeurd; alle feedback letterlijk in
docs/concept/muziek/TRAINER_BATTLE.md §7-9. Kern (Jordi, 18 dec): "in de hoenn battle theme, zijn er de hoorns die 1
melodie spelen, maar die worden telkens ondersteund door een lekkere percussie, 1 andere melodie op de achtergrond en op
momenten zelfs keyboards, een baslijn, wat jij doet vanaf 5 seconden is telkens 1 dominante lijn aan geluid [...] dat
maakt het heel erg budget"; Red/Blue: melodie "die een beetje op en neer gaat"; Johto: "bijna alsof die door een
keyboard gespeeld is, met meerdere tempowisselingen op de achtergrond".

Opzet (gemeten in mus_vs_trainer: 5-7 sporen tegelijk actief): in elke maat klinken tegelijk
  melodie      trompet + hoorn (octaaf lager), zoals de Emerald-melodiesporen; melodie beweegt (opmaten, omspelingen)
  2e melodie   strijkers: eigen lijn met eigen ritme, beweegt waar de melodie aanhoudt (B: hoorn)
  keyboards    orgel (A2, A4, C) / piano (B), met per frase een ander ritmepatroon (Johto)
  bas          8en grondtoon-kwint met naderingsnoten naar het volgende akkoord
  percussie    kick, snare met ghost notes, pauken als ritme (±2,5 per maat), toms in de fills, crash, hihat (PSG)
  PSG          arpeggio in 16en + aangehouden akkoordpad (achtergrond, nooit lead)
E-mineur met bII (F), 192 bpm. Intro 4 maten, A 16, B 8, C 8; loop A-C (40 s).
Kleuren (alleen het spoor 'tint' verschilt):
  624 MUS_FU_VS_TRAINER_A  percussie (conga's op de offbeats, bongó-opmaten, shaker)
  625 MUS_FU_VS_TRAINER_B  Andes (zachte charango-slagen op de offbeats, bombo onder de kick)
  626 MUS_FU_VS_TRAINER_C  latin rock (gedempte gitaarslagen in 8en)
Gebruik: python3 tools/grounded/fu_trainer_battle.py [perc andes rock]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import Arr, p, place, drums, BAR, S, KICK, SNARE, CRASH, CONGA_S, CONGA_O, BONGO_H, BONGO_L, BOMBO

STRINGS, HORN, TRUMPET, TROMBONE, ORGAN, PIANO, TOM = 48, 60, 56, 57, 17, 0, 117
CH = {
    'Em': (4, (4, 7, 11)), 'F': (5, (5, 9, 0)), 'D': (2, (2, 6, 9)), 'C': (0, (0, 4, 7)), 'B7': (11, (11, 3, 6, 9)),
    'G': (7, (7, 11, 2)), 'Am': (9, (9, 0, 4)),
}

# ---- melodie (beweegt op en neer: opmaten en omspelingen in de lange noten) ----------------------------------------
A_MEL = [
    ['B4:4 E5:4 G5:6 F#5:2', 'A5:6 B5:2 A5:2 G5:2 F5:4', 'E5:6 G5:2 B5:4 A5:2 G5:2', 'F#5:6 E5:2 F#5:2 A5:2 D5:4'],
    ['E5:4 G5:4 C6:6 B5:2', 'A5:6 G5:2 F#5:4 D5:4', 'G5:6 F#5:2 E5:4 G5:4', 'F#5:6 G5:2 F#5:2 E5:2 D#5:2 B4:2'],
    ['B4:4 E5:4 G5:6 F#5:2', 'A5:6 B5:2 C6:2 B5:2 A5:4', 'E5:6 G5:2 B5:4 A5:2 G5:2', 'F#5:4 A5:4 D6:6 C6:2'],
    ['E6:6 D6:2 C6:4 B5:4', 'A5:6 B5:2 C6:4 D6:4', 'D#6:6 C6:2 B5:2 A5:2 F#5:4', 'B5:4 A5:2 G5:2 F#5:4 D#5:4'],
]
A_CH = [['Em', 'F', 'Em', 'D'], ['C', 'D', 'Em', 'B7'], ['Em', 'F', 'Em', 'D'], ['C', 'D', 'B7', 'B7']]
# tweede melodie (strijkers): beweegt waar de melodie aanhoudt, eigen ritme
A_CNT = [
    ['E4:2 B3:2 G3:2 B3:2 E4:2 F#4:2 G4:4', 'C4:4 A3:2 C4:2 F4:4 E4:2 C4:2', 'G4:4 E4:4 B3:2 E4:2 G4:4',
     'A3:2 D4:2 F#4:2 A4:2 G4:2 F#4:2 E4:2 D4:2'],
    ['G4:2 E4:2 C4:2 E4:2 G4:4 E4:4', 'F#4:2 D4:2 A3:2 D4:2 F#4:4 A4:4', 'B4:4 G4:2 E4:2 B3:4 E4:4',
     'D#4:2 F#4:2 A4:2 F#4:2 B4:4 A4:4'],
    ['G4:6 F#4:2 E4:4 B3:4', 'A3:4 C4:4 F4:6 E4:2', 'E4:2 G4:2 B4:2 G4:2 E4:4 G4:4', 'D4:4 F#4:4 A4:6 F#4:2'],
    ['G4:4 E4:4 C5:4 G4:4', 'F#4:4 A4:4 D5:4 A4:4', 'D#4:2 F#4:2 A4:2 B4:2 D#5:4 B4:4', 'A4:2 F#4:2 D#4:2 B3:2 F#4:4 D#4:4'],
]
# keyboards: per frase een ander ritme (16e-posities, lengte) - 'op momenten'
KEYS_A = {1: [(2, 1.5), (6, 1.5), (10, 1.5), (14, 1.5)],                         # A2: offbeats
          3: [(0, 2.5), (3, 1.5), (6, 2.5), (10, 1.5), (12, 3.5)]}               # A4: gesyncopeerd
B_MEL = [['G5:12 E5:2 F#5:2', 'G5:4 F#5:4 D5:8', 'C5:6 D5:2 E5:4 G5:4', 'B4:12 r:4'],
         ['E5:6 F#5:2 G5:8', 'F#5:4 A5:4 D6:8', 'B5:6 C6:2 B5:4 A5:4', 'F#5:8 D#5:4 B4:4']]
B_CNT = [['E4:8 G4:8', 'D4:8 B3:8', 'E4:8 C4:8', 'G4:8 B4:4 A4:4'],
         ['G4:8 C5:8', 'A4:8 F#4:8', 'D#4:8 F#4:8', 'A4:4 B4:4 D#5:4 F#4:4']]
B_CH = [['C', 'G', 'Am', 'Em'], ['C', 'D', 'B7', 'B7']]
C_CALL = ['E5:2 r:1 E5:1 G5:2 B5:4 r:6', 'F5:2 r:1 F5:1 A5:2 C6:4 r:6', 'G5:2 r:1 G5:1 B5:2 D6:4 r:6',
          'A5:2 r:1 A5:1 C6:2 E6:4 r:6']
C_ANS = ['r:10 B4:2 A4:2 G4:2', 'r:10 C5:2 B4:2 A4:2', 'r:10 D5:2 C5:2 B4:2', 'r:10 E5:2 D5:2 C5:2']
C_CH = ['Em', 'F', 'G', 'Am', 'Em', 'F', 'B7', 'B7']

TRACKS = [   # elk instrument een eigen spoor (geen programmawissels: de stemverdeler kent dan de juiste uitklinktijd)
    ('tpt', TRUMPET, 104, 70, 'ds'), ('horn', HORN, 104, 58, 'ds'), ('str', STRINGS, 96, 40, 'ds'),
    ('horn2', HORN, 92, 80, 'ds'), ('organ', ORGAN, 76, 88, 'ds'), ('piano', PIANO, 80, 84, 'ds'),
    ('bass', 33, 114, 64, 'ds'), ('kit', 127, 100, 64, 'drum'),
    ('timp', 47, 96, 60, 'ds'), ('tom', TOM, 90, 70, 'ds'), ('tint', 127, 70, 64, 'drum'),
    ('sqA', 82, 26, 84, 'psg'), ('sqB', 83, 24, 44, 'psg'), ('hat', 122, 34, 64, 'psg'),
]
ORDER = ['tpt', 'horn', 'str', 'bass', 'kit', 'tom', 'horn2', 'timp', 'piano', 'tint', 'organ']
LAYERS = ['tpt', 'str', 'horn2', 'organ', 'piano', 'bass', 'kit', 'timp', 'sqA', 'sqB', 'tint']


def build(tint):
    prog = {'perc': 127, 'andes': 26, 'rock': 31}[tint]
    kind = 'drum' if tint == 'perc' else 'ds'
    vol = {'perc': 76, 'andes': 64, 'rock': 60}[tint]
    tracks = [t if t[0] != 'tint' else ('tint', prog, vol, 76 if tint == 'andes' else 52, kind) for t in TRACKS]
    if tint == 'andes':
        tracks.append(('tint2', 127, 72, 64, 'drum'))
    name = {'perc': 'vs_trainer_a', 'andes': 'vs_trainer_b', 'rock': 'vs_trainer_c'}[tint]
    a = Arr(name, 192, tracks)
    I, A0, B0, C0, END = 0, 4, 20, 28, 36

    def nxt_root(ch_next):
        return place(CH[ch_next][0], 28)

    # ---- ritmesectie -------------------------------------------------------------------------------------------------
    def bass_a(b, ch, nxt):
        r = place(CH[ch][0], 28)
        line = [r, r + 7, r + 12, r + 7, r, r + 7, r + 12, None]
        tgt = nxt_root(nxt)
        line[7] = tgt - 1 if tgt - 1 >= 28 and tgt - 1 != r else tgt + 1   # naderingsnoot (halve toon, nooit onder E1)
        for k, n in enumerate(line):
            a.n('bass', b, k * 2, 1.6, n, 116 if k % 2 == 0 else 100)

    def bass_b(b, ch, nxt):
        r = place(CH[ch][0], 28)
        for k, (pos, n) in enumerate(((0, r), (4, r + 7), (6, r + 12), (8, r + 7), (12, r + 10 if ch == 'B7' else r + 12),
                                      (14, nxt_root(nxt) - 1 if nxt_root(nxt) > 28 else nxt_root(nxt) + 1))):
            a.n('bass', b, pos, 1.8 if pos % 4 else 3, n, 108)

    def drums_a(b, ch, i, fill=False, crash=False):
        drums(a, 'kit', b, [(0, 118), (6, 92), (8, 112), (11, 80)], KICK, ln=1)
        drums(a, 'kit', b, [(4, 110), (12, 112)], SNARE)
        drums(a, 'kit', b, [(7, 40), (15, 44)] if not fill else [], SNARE)      # ghost notes
        r = place(CH[ch][0], 40)
        for pos, iv, v in ((0, 0, 112), (6, 7, 92), (10, 0, 96)) if i % 2 == 0 else ((0, 0, 112), (8, 7, 100)):
            a.n('timp', b, pos, 1, r + iv - (12 if r + iv > 52 else 0), v)
        if fill:                                                            # tom-fill + snare-roffel
            for k, (pos, n) in enumerate(((8, 55), (9, 52), (10, 50), (11, 47))):
                a.n('tom', b, pos, 0.9, n, 104 + k * 4)
            drums(a, 'kit', b, [(12, 96), (13, 104), (14, 112), (15, 120)], SNARE)
        if crash:
            a.n('kit', b, 0, 2, CRASH, 96)
        for k in range(8):                                                  # hihat/shaker op PSG-ruis
            a.n('hat', b, k * 2 + 1, 0.5, 88, 56)

    def drums_b(b, ch, fill=False):
        drums(a, 'kit', b, [(0, 108), (10, 90)], KICK, ln=1)
        drums(a, 'kit', b, [(8, 102)], SNARE)
        drums(a, 'kit', b, [(3, 36), (7, 40), (14, 42)], SNARE)
        a.n('timp', b, 0, 1, place(CH[ch][0], 40) - (12 if place(CH[ch][0], 40) > 52 else 0), 100)
        if fill:
            for k, (pos, n) in enumerate(((12, 55), (13, 52), (14, 50), (15, 47))):
                a.n('tom', b, pos, 0.9, n, 100 + k * 5)
        if True:
            for k in range(4):
                a.n('hat', b, k * 4 + 2, 0.5, 88, 50)

    def tint_bar(b, ch, mode):
        if tint == 'perc':
            hits = [(6, CONGA_O, 92), (14, CONGA_O, 86), (11, BONGO_H, 60), (15, BONGO_L, 64)] if mode == 'A' \
                else [(6, CONGA_S, 66), (14, CONGA_O, 70)]
            for pos, n, v in hits:
                a.n('tint', b, pos, 0.75, n, v)
        elif tint == 'andes':
            root = place(CH[ch][0], 57)
            for pos in ((2, 6, 10, 14) if mode == 'A' else (6,)):
                a.n('tint', b, pos, 0.8, root, 92)
            if mode == 'A':
                drums(a, 'tint2', b, [(0, 104)], BOMBO, ln=1)
        elif tint == 'rock':
            root = place(CH[ch][0], 52)
            step = 2 if mode == 'A' else 8
            for k in range(16 // step):
                a.n('tint', b, k * step, 1.1 if mode == 'A' else 2, root, 96 if k % 2 == 0 else 80)

    def pads(b, ch, arp_oct=0, arp_vel=68, pad=True):
        tones = sorted(place(t, 64) for t in CH[ch][1][:3])
        for j in range(16):
            a.n('sqA', b, j, 0.7, tones[[0, 1, 2, 1][j % 4]] + 12 * arp_oct, arp_vel if j % 4 == 0 else arp_vel - 14)
        if pad:
            for half in (0, 8):
                a.n('sqB', b, half, 7.6, place(CH[ch][1][1], 67), 76)

    def keys(b, ch, pattern, vel=84, inst_low=60, part='organ'):
        tones = sorted(place(t, inst_low) for t in CH[ch][1][:3])
        for pos, ln in pattern:
            for n in tones[1:]:                                              # twee noten (terts + kwint/grondtoon)
                a.n(part, b, pos, ln, n, vel)

    # ---- intro: chromatische loop op strijkers + orgel, paukenroffel, dan stoten met de hele band ----------------
    for j in range(16):
        a.n('str', I, j, 0.9, p('B5') - j, 100 + j)
        a.n('organ', I, j, 0.9, p('B4') - j, 84)
        a.n('timp', I, j, 0.9, p('E2') + 12, 64 + j * 3)
    a.n('kit', I, 0, 2, CRASH, 100)
    for j, nm in enumerate(['E4', 'G4', 'B4', 'E5', 'F5', 'E5', 'B4', 'G4', 'F4', 'A4', 'C5', 'F5', 'G5', 'F5', 'E5', 'D#5']):
        a.n('str', I + 1, j, 0.9, p(nm), 104)
        a.n('sqA', I + 1, j, 0.7, p(nm) + 12, 70)
    for k, (pos, n) in enumerate(((8, 55), (10, 52), (12, 50), (14, 47))):
        a.n('tom', I + 1, pos, 1.5, n, 104 + k * 5)
    drums(a, 'kit', I + 1, [(12, 84), (13, 96), (14, 106), (15, 118)], SNARE)
    for b in (I + 2, I + 3):
        for pos, nm in ((0, 'E'), (3, 'E'), (6, 'E'), (10, 'F'), (12, 'E')):
            n = place(p(nm + '4') % 12, 64)
            a.n('tpt', b, pos, 1.4, n + 12, 112)
            a.n('horn', b, pos, 1.4, n, 108)
            a.n('organ', b, pos, 1.4, n - 5 if nm == 'E' else n - 4, 90)
        bass_a(b, 'Em', 'Em')
        drums_a(b, 'Em', b, fill=(b == I + 3), crash=(b == I + 2))
        pads(b, 'Em')
        tint_bar(b, 'Em', 'A')

    # ---- A: melodie trompet + hoorn, strijkers tweede melodie, orgel op momenten ---------------------------------
    flat = [(ph, i) for ph in range(4) for i in range(4)]
    for k, (ph, i) in enumerate(flat):
        b = A0 + k
        ch = A_CH[ph][i]
        nxt = A_CH[flat[(k + 1) % 16][0]][flat[(k + 1) % 16][1]]
        ev = a.line('tpt', b, A_MEL[ph][i], vel=112, legato=0.9)
        a.copy_to('horn', ev, -12, -4)
        a.line('str', b, A_CNT[ph][i], vel=100 if ph != 3 else 106, legato=0.9)
        bass_a(b, ch, nxt)
        drums_a(b, ch, i, fill=(i == 3), crash=(i == 0))
        pads(b, ch, arp_oct=1 if ph == 3 else 0, pad=ph != 1)
        tint_bar(b, ch, 'A')
        if ph in KEYS_A and i != 3:                                         # niet in de fill-maat (toms)
            keys(b, ch, KEYS_A[ph], vel=86)
    # ---- B: strijkers op de melodie, hoorn tweede melodie, piano-arpeggio (keyboard), halve-tijd-drums ---------------
    bflat = [(ph, i) for ph in range(2) for i in range(4)]
    for k, (ph, i) in enumerate(bflat):
        b = B0 + k
        ch = B_CH[ph][i]
        nxt = B_CH[bflat[k + 1][0]][bflat[k + 1][1]] if k < 7 else 'Em'
        ev = a.line('str', b, B_MEL[ph][i], vel=110, legato=0.95)

        a.line('horn2', b, B_CNT[ph][i], vel=96, legato=0.95)
        tones = sorted(place(t, 60) for t in CH[ch][1][:3])
        figure = [tones[0], tones[1], tones[2], tones[1] + 12 - 12, tones[2], tones[1], tones[0] + 12, tones[2]]
        for j, n in enumerate(figure):                                       # piano: 8en-arpeggio, in B2 16en
            a.n('piano', b, j * 2, 0.9, n, 80)
        bass_b(b, ch, nxt)
        drums_b(b, ch, fill=(k == 7))
        if ph == 1:
            pads(b, ch, arp_vel=56)
        tint_bar(b, ch, 'B')
    # ---- C: koper vraagt, strijkers + orgel antwoorden, alles loopt door, opbouw -----------------------------------
    for i in range(8):
        b = C0 + i
        ch = C_CH[i]
        nxt = C_CH[i + 1] if i < 7 else 'Em'
        if i < 6:
            call = a.line('tpt', b, C_CALL[i % 4], vel=114)
            a.copy_to('horn', call, -12, -4)
            ans = a.line('str', b, C_ANS[i % 4], vel=106)
            if i != 3:
                keys(b, ch, [(0, 1.5), (3, 1.5), (6, 1.5)], vel=88)
            a.copy_to('organ', ans, 0, -14)
        bass_a(b, ch, nxt)
        drums_a(b, ch, i, fill=(i in (3, 7)), crash=(i in (0, 4)))
        pads(b, ch, arp_oct=1 if i >= 4 else 0)
        tint_bar(b, ch, 'A')
    run_up = ['B3', 'C4', 'C#4', 'D4', 'D#4', 'E4', 'F4', 'F#4', 'G4', 'G#4', 'A4', 'A#4', 'B4', 'C5', 'C#5', 'D#5']
    for j, nm in enumerate(run_up):
        a.n('tpt', C0 + 6 + j // 8, (j % 8) * 2, 1.8, p(nm) + 12, 100 + j)
        a.n('horn', C0 + 6 + j // 8, (j % 8) * 2, 1.8, p(nm), 96 + j)
        a.n('str', C0 + 6 + j // 8, (j % 8) * 2, 1.8, p(nm) - 5, 90 + j)

    order = ORDER[:-1] + (['tint2'] if tint == 'andes' else []) + ORDER[-1:]
    a.build(A0, END, order)
    # controle: aantal tegelijk actieve lagen per maat (Jordi: nooit één dominante lijn met wat percussie)
    low = []
    for b in range(A0, END):
        act = [l for l in LAYERS if any(b * BAR <= e[0] < (b + 1) * BAR for e in a.parts.get(l, []))]
        if len(act) < 6:
            low.append((b, len(act)))
    print('  maten met < 6 actieve lagen:', low or 'geen')


SONGS = {'perc': lambda: build('perc'), 'andes': lambda: build('andes'), 'rock': lambda: build('rock')}

if __name__ == '__main__':
    for name in (sys.argv[1:] or SONGS):
        SONGS[name]()
