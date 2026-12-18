#!/usr/bin/env python3
"""Fully Ungrounded: Battle! Trainer, ronde 2 (één nieuw nummer in drie lichte Latijnse kleuren).

Ronde 1 (drie schetsen, salsa) is afgekeurd. Jordi (18 dec): "Je doet eigenlijk consistent nummers maken waar 1 toon
vrijwel de hele melodie bepaalt waardoor het heel eentonig en chiptune achtig klinkt, de salsa variant klinkt vrijwel
volledig als Keccles zn theme, dus dat moeten we niet doen". Op de vraag of hij één klank bedoelt: "precies wat jij nu
zegt hierboven" (de melodie moet over instrumenten wisselen, zoals Emerald om de 4-8 maten). Latijnse kleur: "maak een
paar variaties, het moet heel licht zijn, zodat het wel een battle theme achtig iets blijft".

Opzet (gemeten aan mus_vs_trainer, zie docs/concept/muziek/TRAINER_BATTLE.md §7): twee melodiesporen die de melodie
samen dragen in twee verschillende klanken, en die elke frase (4 maten) van instrument wisselen; een tegenstem; bas in
8en; pauken; PSG alleen als zachte kleur (arpeggio, terts eronder), nooit als lead.
E-mineur met bII (F), 192 bpm. Vorm: intro 4 maten, A 16 (vier frasen), B 8 (lyrisch), C 8 (stoten + opbouw), loop A-C.
  frase  m1 (melodie)        m2 (verdubbeling)          tegenstem
  A1     strijkers           hoorn, octaaf lager        -
  A2     orgel               trompet, octaaf lager      hoorn
  A3     trompet             strijkers (unisono)        trombone
  A4     strijkers           orgel                      koperstoten
  B1     piano               strijkers, octaaf lager    -
  B2     orgel               hoorn, octaaf lager        trombone
  C      trompet+trombone (vraag) / strijkers+orgel (antwoord), dan een chromatische loop terug
Kleuren (alleen het spoor 'tint' verschilt, de rest is identiek):
  624 MUS_FU_VS_TRAINER_A  percussie: conga op de offbeats, bongó-opmaten, shaker i.p.v. hihat
  625 MUS_FU_VS_TRAINER_B  Andes: zachte charango-slagen op de offbeats, bombo onder de kick
  626 MUS_FU_VS_TRAINER_C  latin rock: gedempte gitaarslagen (powerchord) in 8en onder de bas
Gebruik: python3 tools/grounded/fu_trainer_battle.py [perc andes rock]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import Arr, p, place, drums, BAR, S, KICK, SNARE, CRASH, CONGA_S, CONGA_O, BONGO_H, BONGO_L, BOMBO, \
    ARO, SHAKER

STRINGS, HORN, TRUMPET, TROMBONE, ORGAN, PIANO = 48, 60, 56, 57, 17, 0
CH = {
    'Em': (4, (4, 7, 11)), 'F': (5, (5, 9, 0)), 'D': (2, (2, 6, 9)), 'C': (0, (0, 4, 7)), 'B7': (11, (11, 3, 6, 9)),
    'G': (7, (7, 11, 2)), 'Am': (9, (9, 0, 4)), 'Bm': (11, (11, 2, 6)),
}
E_MIN = {4, 6, 7, 9, 11, 0, 2, 3, 5}

# ---- melodie ---------------------------------------------------------------------------------------------------------
A_MEL = [   # vier frasen van vier maten (lengtes in 16en)
    ['B4:4 E5:4 G5:6 F#5:2', 'A5:8 G5:4 F5:4', 'E5:6 G5:2 B5:4 A5:2 G5:2', 'F#5:12 D5:4'],
    ['E5:4 G5:4 C6:6 B5:2', 'A5:8 F#5:4 D5:4', 'G5:6 F#5:2 E5:4 G5:4', 'F#5:8 D#5:4 B4:4'],
    ['B4:4 E5:4 G5:6 F#5:2', 'A5:8 G5:4 F5:4', 'E5:6 G5:2 B5:4 A5:2 G5:2', 'F#5:4 A5:4 D6:8'],
    ['E6:6 D6:2 C6:4 B5:4', 'A5:6 B5:2 C6:4 D6:4', 'D#6:8 C6:4 A5:4', 'B5:4 A5:2 G5:2 F#5:4 D#5:4'],
]
A_CH = [['Em', 'F', 'Em', 'D'], ['C', 'D', 'Em', 'B7'], ['Em', 'F', 'Em', 'D'], ['C', 'D', 'B7', 'B7']]
A_INST = [(STRINGS, HORN, -12), (ORGAN, TRUMPET, -12), (TRUMPET, STRINGS, 0), (STRINGS, ORGAN, 0)]
A_CNT = [None,                                                      # tegenstem (lange noten)
         (HORN, ['G4:8 E4:8', 'F#4:8 A4:8', 'B4:8 G4:8', 'A4:8 F#4:8']),
         (TROMBONE, ['G3:8 B3:8', 'C4:8 A3:8', 'B3:8 G3:8', 'A3:8 F#3:8']),
         None]
B_MEL = [['G5:12 E5:4', 'D5:8 B4:8', 'C5:8 E5:8', 'B4:16'], ['E5:8 G5:8', 'F#5:8 A5:8', 'B5:12 A5:4', 'F#5:8 D#5:8']]
B_CH = [['C', 'G', 'Am', 'Em'], ['C', 'D', 'B7', 'B7']]
B_INST = [(PIANO, STRINGS, -12), (ORGAN, HORN, -12)]
C_CALL = ['E5:2 r:1 E5:1 G5:2 B5:4 r:6', 'F5:2 r:1 F5:1 A5:2 C6:4 r:6', 'G5:2 r:1 G5:1 B5:2 D6:4 r:6',
          'A5:2 r:1 A5:1 C6:2 E6:4 r:6']
C_ANS = ['r:10 B5:2 A5:2 G5:2', 'r:10 C6:2 B5:2 A5:2', 'r:10 D6:2 C6:2 B5:2', 'r:10 E6:2 D6:2 C6:2']
C_CH = ['Em', 'F', 'G', 'Am', 'Em', 'F', 'B7', 'B7']

TRACKS = [
    ('m1', STRINGS, 108, 58, 'ds'), ('m2', HORN, 100, 72, 'ds'), ('cnt', HORN, 92, 40, 'ds'),
    ('brass', TRUMPET, 100, 86, 'ds'), ('bass', 33, 116, 64, 'ds'), ('kit', 127, 100, 64, 'drum'),
    ('timp', 47, 100, 64, 'ds'), ('tint', 127, 70, 64, 'drum'),
    ('sqA', 82, 30, 84, 'psg'), ('sqB', 6, 28, 44, 'psg'), ('hat', 122, 34, 64, 'psg'),
]
ORDER = ['m1', 'm2', 'bass', 'kit', 'brass', 'cnt', 'timp', 'tint']


def build(tint):
    prog = {'perc': 127, 'andes': 26, 'rock': 31}[tint]
    kind = 'drum' if tint == 'perc' else 'ds'
    vol = {'perc': 76, 'andes': 64, 'rock': 60}[tint]
    tracks = [t if t[0] != 'tint' else ('tint', prog, vol, 76 if tint == 'andes' else 52, kind) for t in TRACKS]
    if tint == 'andes':   # bombo onder de kick: apart drumspoor
        tracks.append(('tint2', 127, 72, 64, 'drum'))
    name = {'perc': 'vs_trainer_a', 'andes': 'vs_trainer_b', 'rock': 'vs_trainer_c'}[tint]
    a = Arr(name, 192, tracks)
    I, A0, B0, C0, END = 0, 4, 20, 28, 36

    def prog_at(part, b, pr):
        a.cc(part, a.t(b, 0), 'prog', pr)

    # ---- ritmesectie -------------------------------------------------------------------------------------------------
    def groove(b, ch, mode='A', fill=False, crash=False):
        r = place(CH[ch][0], 28)
        if mode == 'A':                     # pompende octaafbas in 8en
            for k in range(8):
                a.n('bass', b, k * 2, 1.6, r + (12 if k % 2 else 0), 116 if k % 2 == 0 else 100)
            drums(a, 'kit', b, [(0, 118), (6, 96), (8, 112)], KICK, ln=1)
            drums(a, 'kit', b, [(4, 108), (12, 110)], SNARE)
        else:                               # B: halve tijd, grondtoon-kwint in kwarten
            for k, iv in enumerate((0, 7, 12, 7)):
                a.n('bass', b, k * 4, 3, r + iv, 108)
            drums(a, 'kit', b, [(0, 110), (10, 90)], KICK, ln=1)
            drums(a, 'kit', b, [(8, 100)], SNARE)
        if fill:
            drums(a, 'kit', b, [(12, 84), (13, 96), (14, 106), (15, 118)], SNARE)
        if crash:
            a.n('kit', b, 0, 2, CRASH, 96)
        if tint != 'perc':                  # hihat (PSG); bij 'perc' neemt de shaker het over
            for k in range(8):
                a.n('hat', b, k * 2 + 1, 0.5, 88, 54)
        tint_bar(b, ch, mode)

    def tint_bar(b, ch, mode):
        if tint == 'perc':
            for pos, n, v in ([(6, CONGA_O, 92), (14, CONGA_O, 86), (11, BONGO_H, 60), (15, BONGO_L, 64)] if mode == 'A'
                              else [(6, CONGA_S, 66), (14, CONGA_O, 70)]):
                a.n('tint', b, pos, 0.75, n, v)
            for k in range(8):
                a.n('tint', b, k * 2 + 1, 0.5, SHAKER, 56 if mode == 'A' else 46)
        elif tint == 'andes':               # charango-kwintakkoord op de offbeats, bombo op 1 en 3
            root = place(CH[ch][0], 57)
            for pos in ((2, 6, 10, 14) if mode == 'A' else (6, 14)):
                a.n('tint', b, pos, 0.8, root, 92)
            drums(a, 'tint2', b, [(0, 104), (8, 96)] if mode == 'A' else [(0, 96)], BOMBO, ln=2)
            if mode == 'A':
                drums(a, 'tint2', b, [(4, 56), (12, 56)], ARO)
        elif tint == 'rock':                # gedempte powerchord-slagen (lage distortion klinkt een octaaf lager)
            root = place(CH[ch][0], 52)
            for k in range(8 if mode == 'A' else 4):
                step = 2 if mode == 'A' else 4
                a.n('tint', b, k * step, 1.1 if mode == 'A' else 2, root, 96 if k % 2 == 0 else 80)

    def arp(b, ch, octv=0, vel=70):         # zachte PSG-arpeggio in 16en
        tones = sorted(place(t, 64) for t in CH[ch][1][:3])
        for j in range(16):
            a.n('sqA', b, j, 0.7, tones[[0, 1, 2, 1][j % 4]] + 12 * octv, vel if j % 4 == 0 else vel - 14)

    # ---- intro -------------------------------------------------------------------------------------------------------
    prog_at('m1', I, STRINGS)
    prog_at('m2', I, ORGAN)
    run = [p('B5') - j for j in range(16)]                               # 16en chromatisch omlaag (strijkers + orgel)
    for j, n in enumerate(run):
        a.n('m1', I, j, 0.9, n, 100 + j)
        a.n('m2', I, j, 0.9, n - 12, 92 + j)
    for j, nm in enumerate(['E4', 'G4', 'B4', 'E5', 'F5', 'E5', 'B4', 'G4', 'F4', 'A4', 'C5', 'F5', 'G5', 'F5', 'E5', 'D#5']):
        a.n('m1', I + 1, j, 0.9, p(nm), 104)
        a.n('m2', I + 1, j, 0.9, p(nm) - 12, 96)
    for j in range(16):                                                  # paukenroffel E, aanzwellend
        a.n('timp', I, j, 0.9, p('E2'), 64 + j * 3)
    a.n('kit', I, 0, 2, CRASH, 100)
    drums(a, 'kit', I + 1, [(12, 84), (13, 96), (14, 106), (15, 118)], SNARE)
    for b in (I + 2, I + 3):                                             # stoten E-E-E ... F-E (bII), band erin
        for pos, nm in ((0, 'E'), (3, 'E'), (6, 'E'), (10, 'F'), (12, 'E')):
            n = place(p(nm + '4') % 12, 64)
            a.n('brass', b, pos, 1.4, n, 114)
            a.n('cnt', b, pos, 1.4, n - 12, 104)
            a.n('timp', b, pos, 1, place(n % 12, 38), 108)
        groove(b, 'Em', fill=(b == I + 3), crash=(b == I + 2))
        arp(b, 'Em')
    prog_at('cnt', I, TROMBONE)

    # ---- A: vier frasen, elke frase andere klanken -------------------------------------------------------------------
    for ph in range(4):
        inst1, inst2, sh2 = A_INST[ph]
        b0 = A0 + ph * 4
        prog_at('m1', b0, inst1)
        prog_at('m2', b0, inst2)
        for i in range(4):
            b = b0 + i
            ev = a.line('m1', b, A_MEL[ph][i], vel=112 if inst1 != STRINGS else 116, legato=0.92)
            a.copy_to('m2', ev, sh2, -8)
            groove(b, A_CH[ph][i], fill=(i == 3), crash=(i == 0))
            if ph >= 1:
                arp(b, A_CH[ph][i], octv=1 if ph == 3 else 0)
            if ph == 2:                                                   # PSG: terts onder de melodie
                for s, e, n, v in ev:
                    a.parts['sqB'].append([s, e, n - (3 if (n - 3) % 12 in E_MIN else 4), 80])
        if A_CNT[ph]:
            inst, lines = A_CNT[ph]
            prog_at('cnt', b0, inst)
            for i in range(4):
                a.line('cnt', b0 + i, lines[i], vel=96, legato=0.95)
        if ph == 3:                                                       # A4: koperstoten op de 2-en en 4-en
            prog_at('brass', b0, TRUMPET)
            for i in range(4):
                tones = CH[A_CH[ph][i]][1]
                for pos in (6, 14):
                    a.n('brass', b0 + i, pos, 1, place(tones[1], 64), 100)
                    if i == 3:
                        a.n('timp', b0 + i, pos, 1, place(tones[0], 38), 96)
    # ---- B: lyrisch, halve tijd --------------------------------------------------------------------------------------
    for ph in range(2):
        inst1, inst2, sh2 = B_INST[ph]
        b0 = B0 + ph * 4
        prog_at('m1', b0, inst1)
        prog_at('m2', b0, inst2)
        for i in range(4):
            b = b0 + i
            ev = a.line('m1', b, B_MEL[ph][i], vel=108, legato=0.95)
            a.copy_to('m2', ev, sh2, -10)
            groove(b, B_CH[ph][i], mode='B', fill=(ph == 1 and i == 3))
            if ph == 1:
                arp(b, B_CH[ph][i], vel=60)
        if ph == 1:
            prog_at('cnt', b0, TROMBONE)
            for i, ln in enumerate(['E3:16', 'F#3:16', 'D#3:8 F#3:8', 'A3:8 B3:8']):
                a.line('cnt', b0 + i, ln, vel=96, legato=0.95)
    # ---- C: vraag (koper) en antwoord (strijkers + orgel), opbouw --------------------------------------------------
    prog_at('m1', C0, STRINGS)
    prog_at('m2', C0, ORGAN)
    prog_at('brass', C0, TRUMPET)
    prog_at('cnt', C0, TROMBONE)
    for i in range(8):
        b = C0 + i
        if i < 6:
            call = a.line('brass', b, C_CALL[i % 4], vel=114)
            for s, e, n, v in call:
                a.parts['cnt'].append([s, e, n - 12, v - 6])
            ans = a.line('m1', b, C_ANS[i % 4], vel=106)
            a.copy_to('m2', ans, -12, -6)
            arp(b, C_CH[i], octv=1 if i >= 4 else 0)
        groove(b, C_CH[i], fill=(i == 3), crash=(i in (0, 4)))
    run_up = ['B3', 'C4', 'C#4', 'D4', 'D#4', 'E4', 'F4', 'F#4', 'G4', 'G#4', 'A4', 'A#4', 'B4', 'C5', 'C#5', 'D#5']
    for j, nm in enumerate(run_up):                                      # C7-C8: chromatisch omhoog naar A
        a.n('m1', C0 + 6 + j // 8, (j % 8) * 2, 1.8, p(nm) + 12, 100 + j)
        a.n('m2', C0 + 6 + j // 8, (j % 8) * 2, 1.8, p(nm), 96 + j)
    for pos in (0, 4, 8, 12):
        a.n('timp', C0 + 7, pos, 1, p('B2'), 100 + pos)
    drums(a, 'kit', C0 + 7, [(12, 90), (13, 100), (14, 110), (15, 120)], SNARE)

    order = ORDER + (['tint2'] if tint == 'andes' else [])
    a.build(A0, END, order)


SONGS = {'perc': lambda: build('perc'), 'andes': lambda: build('andes'), 'rock': lambda: build('rock')}

if __name__ == '__main__':
    for name in (sys.argv[1:] or SONGS):
        SONGS[name]()
