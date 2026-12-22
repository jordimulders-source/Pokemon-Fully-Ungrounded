#!/usr/bin/env python3
"""Fully Ungrounded: drie sfeernummers (Jordi, 22 dec: "Bouw een bossa nova village theme, een dembow evil team trainer
battle en een heel relaxed theme voor een regenachtig oerwoud"). Alles origineel, op de gedeelde set (`fu`).
  613 MUS_FU_BOSSA_VILLAGE  dorp, bossa nova, D-groot, 132 bpm
  614 MUS_FU_VS_GANG        gevecht tegen de gang, dembow, C-mineur (geschreven in D, 2 halve tonen omlaag), 104 bpm
  615 MUS_FU_RAINFOREST     regenachtig oerwoud, F-groot, 72 bpm
Elk nummer heeft een andere opbouw (OST-regel): bossa = AA'BC met gitaar-comping en telkens een nieuwe melodie; dembow =
riff voorop, daarna twee melodieën tegelijk; regenwoud = druppelpatronen van 7 en 5 tellen die nooit gelijk lopen, met
losse frases erboven. De regen zelf is het weergeluid van de game: geen ruis in de muziek.
Gebruik: python3.11 tools/grounded/fu_sfeer.py [bossa gang regen]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fu_themes import (Arr, p, place, drums, S, BAR, KICK, SNARE, CLAP, ARO, CAJ_B, SHAKER, CRASH, HH_C, TUMBA, CONGA_O,
                       CONGA_S, SURDO_L)

RIM = 66                       # schone rand van de bombo = rimclick


def seg(a, part, bar, text, unit=1, vel=100, shift=0, legato=0.92, accent=5):
    """Als Arr.line, maar met `unit` 16en per tel-eenheid en een vaste, kleine variatie in aanslag. Loopt door over maten."""
    pos = 0.0
    for i, tok in enumerate(text.split()):
        nm, d = tok.split(':')
        d = float(d) * unit
        if nm != 'r':
            v = vel + (accent if pos % 4 == 0 else 0) + (0, -4, 2, -2, 3, -3)[i % 6]
            a.n(part, bar, pos, d * legato, p(nm) + shift, v)
        pos += d
    return pos / 16


def full(text, bars, unit):
    n = sum(float(t.split(':')[1]) for t in text.split()) * unit / 16
    assert abs(n - bars) < 1e-6, (n, bars, text[:40])


# ======================================================================================================================
# 613: bossa nova-dorp. Eenheid = achtste (8 per maat).
# ======================================================================================================================
# akkoord: (bas, kwint in de bas, gitaargrepen van drie noten)
BO = {'D9': ('D2', 'A1', 'F#3 C#4 E4'), 'Bm7': ('B1', 'F#2', 'A3 D4 F#4'), 'Em9': ('E2', 'B1', 'G3 D4 F#4'),
      'A13': ('A1', 'E2', 'G3 C#4 F#4'), 'A7': ('A1', 'E2', 'G3 C#4 E4'), 'Em7': ('E2', 'B1', 'G3 B3 D4'),   # zonder F#: de melodie zingt daar G
      'Asus': ('A1', 'E2', 'G3 D4 E4'), 'F#m7': ('F#2', 'C#2', 'A3 C#4 E4'),
      'Fo': ('F2', 'B1', 'G#3 B3 D4'), 'D6': ('D2', 'A1', 'F#3 B3 E4'), 'G9': ('G2', 'D2', 'F#3 B3 D4'),
      'Gm6': ('G2', 'D2', 'E3 Bb3 D4'), 'B7': ('B1', 'F#2', 'A3 D#4 F#4'), 'E9': ('E2', 'B1', 'G#3 D4 F#4'),
      'Bm/A#': ('A#1', 'F#2', 'A#3 D4 F#4'), 'Bm/A': ('A1', 'E2', 'B3 D4 F#4'), 'E9/G#': ('G#1', 'E2', 'G#3 D4 F#4')}
BO_IN = ['D9', 'Gm6', 'D9', 'A13']
BO_A = ['D9', 'Bm7', 'Em9', 'A7', 'F#m7', 'Fo', 'Em9', ('Asus', 'A13')]
BO_A2 = ['D9', 'Bm7', 'Em9', 'A7', 'F#m7', 'Fo', ('Em9', 'A7'), 'D6']
BO_B = ['G9', 'Gm6', 'F#m7', 'B7', 'Em7', 'Gm6', ('F#m7', 'Bm7'), ('E9', 'A7')]
BO_C = ['Bm7', 'Bm/A#', 'Bm/A', 'E9/G#', 'G9', 'F#m7', 'Em7', ('Asus', 'A7')]
# A: motief F#-E-C#-E-A, dan dezelfde vorm een trede lager; de lange noten komen een achtste voor de maat (bossa)
BO_A_KOP = ('F#5:3 E5:1 C#5:1 E5:2 A4:4 B4:1 C#5:1 D5:2 E5:4 D5:1 B4:1 D5:2 G4:4 A4:1 B4:1 C#5:3 '
            'E5:3 C#5:1 A4:1 C#5:2 D5:4 B4:1 G#4:1 B4:2 ')
BO_A_M = BO_A_KOP + 'F#5:4 E5:1 D5:1 B4:2 E5:3 D5:1 C#5:4 r:1'
BO_A2_M = BO_A_KOP + 'F#5:3 A5:1 G5:1 E5:2 C#5:1 D5:6 r:3'
# A': strijkers zingen een eigen lijn die beweegt waar de vibrafoon ligt
BO_A2_T = 'r:4 A4:2 C#5:2 D5:4 F#4:4 B4:6 A4:2 E4:4 C#4:4 C#4:4 E4:4 G#4:4 F4:3 r:1 B4:4 E4:4 F#4:6 r:2'
# B: strijkers met lange bogen, piano met een eigen loopje
BO_B_M = ('D5:5 B4:1 D5:2 E5:6 D5:2 C#5:5 A4:1 C#5:2 D#5:6 r:2 '
          'E5:5 D5:1 E5:2 G5:4 E5:2 Bb4:2 A4:3 C#5:1 E5:2 D5:2 F#5:3 D5:1 E5:3 r:1')
BO_B_P = ('r:3 F#4:1 A4:1 B4:2 A4:1 r:3 G4:1 Bb4:1 D5:1 Bb4:2 r:3 E4:1 A4:1 C#5:2 A4:1 r:2 A4:1 B4:1 D#5:1 F#5:1 A5:2 '
          'r:3 F#4:1 G4:1 B4:2 G4:1 r:3 G4:1 Bb4:1 E5:1 D5:2 r:3 E4:1 F#4:1 B4:1 D5:1 B4:1 r:3 G#4:1 G4:1 C#5:1 E5:1 G5:1')
# C: de gitaar zingt zelf, boven een dalende bas; vibrafoon antwoordt in de gaten
BO_C_M = ('F#4:1 B4:1 D5:1 C#5:3 B4:2 F#5:3 D5:1 C#5:4 F#4:1 B4:1 D5:1 E5:3 D5:2 B4:4 G#4:2 F#4:2 '
          'B4:1 D5:1 F#5:1 A5:3 F#5:2 E5:4 C#5:2 A4:2 G4:1 B4:1 D5:1 F#5:3 E5:2 D5:3 C#5:4 r:1')
BO_C_V = ('r:16 r:16 r:8 r:5 E5:1 C#5:1 E5:1 r:8 r:4 E5:1 G5:1 A5:2')


def bossa():
    U = 2
    a = Arr('bossa_village', 132, [
        ('vib', 11, 82, 74, 'ds'), ('gtr', 22, 80, 44, 'ds'), ('solo', 28, 108, 56, 'ds'), ('bass', 33, 100, 64, 'ds'),
        ('str', 48, 60, 84, 'ds'), ('pno', 0, 76, 92, 'ds'), ('rho', 5, 30, 46, 'ds'), ('rim', 127, 120, 74, 'drum'),
        ('shk', 127, 110, 84, 'drum'), ('kick', 127, 116, 64, 'drum')])
    I, A, A2, B, C, END = 0, 4, 12, 20, 28, 36

    def half(ch, h):
        return ch if isinstance(ch, str) else ch[h]

    def comp(b, ch, nxt, part='gtr', vel=78, n=3, anticipeer=True, eerste=True, lang=False):
        """João Gilberto-achtig: 1 . . 4 . . 7 . | . . 3 . . 6 . (8): de laatste slag is al het akkoord van de volgende maat."""
        hits = [(0, 2.6), (3, 2.6), (6, 1.8)] if (b % 2 == 0) else [(2, 2.6), (5, 1.7)]
        if b % 2 == 0 and not eerste:
            hits[0] = None
        for h in hits:
            if h:
                if lang:                                      # intro: tot vlak voor de volgende slag, geen gaten
                    h = (h[0], {0: 2.9, 3: 2.9, 6: 3.9, 2: 2.9, 5: 1.9}[h[0]])
                for k, nm in enumerate(BO[half(ch, h[0] >= 4)][2].split()[-n:]):
                    a.n(part, b, h[0] * U + 0.06 * k, h[1] * U, p(nm), vel + (6 if h[0] in (3, 2) else 0) - 3 * k)
        if b % 2 == 1 and anticipeer:
            for k, nm in enumerate(BO[half(nxt, 0)][2].split()[-n:]):
                a.n(part, b, 7 * U + 0.06 * k, 3.4 * U, p(nm), vel + 8 - 3 * k)

    def bas(b, ch, nxt, vel=92):
        """Grondtoon op 1, kwint op 3; de laatste achtste is al de grondtoon van de volgende maat, net als de gitaar."""
        c0, c1 = BO[half(ch, 0)], BO[half(ch, 1)]
        a.n('bass', b, 0, 2.7 * U, p(c0[0]), vel + 6)
        if isinstance(ch, str):
            a.n('bass', b, 3 * U, 0.8 * U, p(c0[1]), vel - 14)
            a.n('bass', b, 4 * U, 2.7 * U, p(c0[1]), vel)
        else:
            a.n('bass', b, 4 * U, 2.7 * U, p(c1[0]), vel + 2)
        a.n('bass', b, 7 * U, 0.8 * U, p(BO[half(nxt, 0)][0]), vel - 14)

    def slag(b, rim=True, kick=True, v=0):
        if rim:                                           # bossa-clave over twee maten
            for x in ((0, 3, 6) if b % 2 == 0 else (2, 5)):
                if b != C or x:                           # op de eerste tel van C klinkt het slotakkoord nog (10 stemmen)
                    a.n('rim', b, x * U, 0.6, RIM, 84 + v)
        if kick:
            for x, w in ((0, 84), (3, 56), (4, 78), (7, 56)):
                a.n('kick', b, x * U, 1.2, CAJ_B, w + v)
        for x in range(8):
            if b != C or x:
                a.n('shk', b, x * U, 0.5, SHAKER, (74, 44, 58, 48)[x % 4] + v)

    # intro: gitaar alleen, dan bas en slagwerk, vibrafoon met een opmaat
    for i, ch in enumerate(BO_IN):
        comp(I + i, ch, (BO_IN + ['D9'])[i + 1], vel=84, eerste=i == 0, lang=True)
        for k, nm in enumerate(BO[ch][2].split()):
            a.n('rho', I + i, 0.3 * k, 15.4 - 0.3 * k, p(nm), 78)
        if i < 2:
            a.n('bass', I + i, 0, 15, p(BO[ch][0]), 74)
        if i >= 2:
            bas(I + i, ch, (BO_IN + ['D9'])[i + 1])
            slag(I + i, rim=i == 3)
    seg(a, 'vib', I + 1, 'r:3 G5:1 E5:1 D5:1 Bb4:2 C#5:6 r:2 r:4 E5:1 G5:1 A5:1 G5:1', U, 84)
    for start, chs, nxt in ((A, BO_A, 'D9'), (A2, BO_A2, 'G9'), (B, BO_B, 'Bm7'), (C, BO_C, 'D9')):
        for i, ch in enumerate(chs):
            b, n = start + i, (chs + [nxt])[i + 1]
            if start == C:
                comp(b, ch, n, 'rho', 74, 3, eerste=i == 0)
                bas(b, ch, n, 88)
                slag(b, kick=i >= 4, v=-6)
            else:
                comp(b, ch, n, vel=74 if start != B else 68, n=3 if start != B else 2, eerste=False)
                bas(b, ch, n)
                slag(b)
    for t, bars in ((BO_A_M, 8), (BO_A2_M, 8), (BO_A2_T, 8), (BO_B_M, 8), (BO_B_P, 8), (BO_C_M, 8), (BO_C_V, 8)):
        full(t, bars, U)
    seg(a, 'vib', A, BO_A_M, U, 100)
    seg(a, 'vib', A2, BO_A2_M, U, 100)
    seg(a, 'str', A2, BO_A2_T, U, 84, legato=0.98)
    seg(a, 'str', B, BO_B_M, U, 104, legato=0.98)
    seg(a, 'pno', B, BO_B_P, U, 92)
    seg(a, 'solo', C, BO_C_M, U, 104)
    seg(a, 'vib', C, BO_C_V, U, 84)
    a.strict = STRICT
    a.build(A, END, ['vib', 'solo', 'bass', 'gtr', 'rho', 'str', 'pno', 'rim', 'kick', 'shk'])


# ======================================================================================================================
# 614: gevecht tegen de gang, dembow. Geschreven in D-mineur, klinkt in C-mineur (T = -2). Eenheid = 16e.
# ======================================================================================================================
T = -2
GA_CH = {'Dm': (2, (2, 5, 9)), 'Eb': (3, (3, 7, 10)), 'A': (9, (9, 1, 4)), 'Bb': (10, (10, 2, 5)), 'C': (0, (0, 4, 7)),
         'Gm': (7, (7, 10, 2))}
# riff (2 maten): halve toon boven de grondtoon en de tritonus, op het 3-3-2 van de dembow
GA_RIFF = ['D2:3 D2:3 Eb2:2 D2:3 A1:3 C2:2', 'D2:3 D2:3 Eb2:2 Ab2:3 G2:3 Eb2:2']
GA_RIFF_SLOT = 'D2:3 D2:3 Eb2:2 Bb1:3 A1:3 C#2:2'
# pluck boven de riff: kort-kort-lang, keert in het laatste refrein terug
GA_HOOK = ['D5:1 r:2 D5:1 r:2 A4:1 Bb4:1 r:1 A4:1 r:1 F4:1 r:2 A4:2', 'D5:1 r:2 D5:1 r:2 A4:1 Bb4:1 r:1 D5:1 r:1 Eb5:1 r:2 Bb4:2']
GA_A_CH = ['Dm', 'Dm', 'Bb', 'A', 'Dm', 'Dm', 'Eb', 'A']
GA_A_M1 = ['D4:6 F4:6 E4:4', 'A4:12 G4:2 F4:2', 'F4:6 D4:6 Bb3:4', 'C#4:6 E4:6 A3:4',
           'D4:6 F4:6 G4:4', 'A4:6 D5:6 A4:4', 'Bb4:6 G4:6 Eb4:4', 'E4:6 C#4:4 E4:2 A4:4']
GA_A_M2 = ['r:3 A4:1 r:1 D5:1 r:1 C#5:1 D5:2 r:1 F5:1 E5:2 D5:2', 'r:3 D5:1 r:1 F5:1 r:1 G5:1 F5:2 r:1 D5:1 E5:2 D5:2',
           'r:3 D5:1 r:1 F5:1 r:1 G5:1 F5:2 r:1 D5:1 Bb4:2 D5:2', 'r:3 C#5:1 r:1 E5:1 r:1 F5:1 E5:2 r:1 C#5:1 A4:2 C#5:2',
           'r:3 A4:1 r:1 D5:1 r:1 C#5:1 D5:2 r:1 F5:1 G5:2 E5:2', 'r:3 F5:1 r:1 A5:1 r:1 G5:1 F5:2 r:1 D5:1 F5:2 D5:2',
           'r:3 G5:1 r:1 Bb5:1 r:1 A5:1 G5:2 r:1 Eb5:1 G5:2 Bb4:2', 'r:3 E5:1 r:1 G5:1 r:1 E5:1 C#5:2 E5:1 G5:1 A5:2 r:2']
GA_B_CH = ['Gm', 'Gm', 'Dm', 'Dm', 'Eb', 'Eb', 'A', 'A']
# B: korte herhaalde noten zoals een zangregel, met een antwoord van koper; koor met een eigen lange lijn
GA_B_M1 = ['G4:1 G4:1 r:1 G4:1 Bb4:2 A4:1 G4:2 r:1 D4:2 G4:2 A4:2', 'Bb4:3 A4:3 G4:2 D4:4 r:4',
           'F4:1 F4:1 r:1 F4:1 A4:2 G4:1 F4:2 r:1 D4:2 F4:2 G4:2', 'A4:3 G4:3 F4:2 D4:4 r:4',
           'G4:1 G4:1 r:1 G4:1 Bb4:2 C5:1 Bb4:2 r:1 G4:2 Bb4:2 C5:2', 'Bb4:3 C5:3 Bb4:2 G4:4 r:4',
           'A4:1 A4:1 r:1 A4:1 C#5:2 Bb4:1 A4:2 r:1 E4:2 A4:2 C#5:2', 'E5:3 D5:3 C#5:2 A4:4 r:4']
GA_B_M2 = ['D5:12 Bb4:4', 'D5:14 r:2', 'A4:12 F4:4', 'A4:14 r:2', 'Bb4:12 C5:4', 'Bb4:14 r:2', 'C#5:15 r:1', 'E5:8 r:8']
GA_B_ANT = {1: 'r:10 G3:1 G3:1 r:1 Ab3:1 G3:2', 3: 'r:10 D3:1 D3:1 r:1 Eb3:1 D3:2', 5: 'r:10 Eb3:1 Eb3:1 r:1 F3:1 Eb3:2',
            7: 'r:8 A3:1 r:1 A3:1 r:1 Bb3:1 A3:1 G3:1 E3:1'}
GA_C_CH = ['Dm', 'Eb', 'Dm', 'A']
GA_C_PLUCK = ['D4:2 F4:1 A4:2 F4:1 D4:2 C4:2 F4:1 A4:2 F4:1 D4:2', 'Eb4:2 G4:1 Bb4:2 G4:1 Eb4:2 F4:2 G4:1 Bb4:2 G4:1 Eb4:2']
# D: dalende reeks Dm-C-Bb-A; strijkers en trompet samen de melodie, de hook van het begin loopt eronderdoor
GA_D_CH = ['Dm', 'C', 'Bb', 'A', 'Dm', 'C', 'Bb', 'A']
GA_D_M = ['A4:3 D5:3 F5:6 E5:2 D5:2', 'E5:6 C5:6 G4:4', 'D5:3 F5:3 D5:6 C5:2 Bb4:2', 'C#5:6 E5:6 C#5:4',
          'A4:3 D5:3 F5:6 E5:2 F5:2', 'G5:6 E5:6 C5:4', 'F5:3 D5:3 Bb4:4 D5:2 F5:4', 'E5:6 C#5:4 A4:6']
GA_D_HOOK = {'Dm': 'D4:1 r:2 D4:1 r:2 A3:1 D4:1 r:1 F4:1 r:1 D4:1 r:2 A3:2', 'C': 'C4:1 r:2 C4:1 r:2 G3:1 C4:1 r:1 E4:1 r:1 C4:1 r:2 G3:2',
             'Bb': 'Bb3:1 r:2 Bb3:1 r:2 F3:1 Bb3:1 r:1 D4:1 r:1 Bb3:1 r:2 F3:2', 'A': 'A3:1 r:2 A3:1 r:2 E3:1 A3:1 r:1 C#4:1 r:1 A3:1 r:2 E3:2'}


def gang():
    a = Arr('vs_gang', 104, [
        ('kick', 127, 127, 64, 'drum'), ('snare', 127, 127, 64, 'drum'), ('sub', 38, 46, 64, 'ds'), ('reese', 39, 62, 64, 'ds'),
        ('trb', 57, 60, 48, 'ds'), ('horn', 60, 60, 74, 'ds'), ('pluck', 87, 76, 88, 'ds'), ('saw', 81, 100, 52, 'ds'),
        ('koor', 52, 40, 78, 'ds'), ('str', 48, 66, 80, 'ds'), ('tpt', 56, 84, 50, 'ds'), ('timp', 47, 92, 64, 'ds'),
        ('perc', 127, 104, 44, 'drum'), ('hat', 121, 24, 80, 'psg')])
    I, R, A, B, C, D = 0, 4, 8, 16, 24, 28
    END = 36

    def dembow(b, fill=False, kick=True, v=0, clap=False):
        """Het hele punt: kick op elke tel, snare op 4 en 7 van elke acht 16en (tum-pa-tum-pa)."""
        if kick:
            drums(a, 'kick', b, [(0, 122 + v), (4, 108 + v), (8, 118 + v), (12, 108 + v)], KICK, ln=2)
        drums(a, 'snare', b, [(3, 118 + v), (6, 118 + v), (11, 118 + v), (14, 120 + v)], SNARE)
        if clap:
            drums(a, 'perc', b, [(3, 62), (6, 84), (11, 62), (14, 88)], CLAP)
        if fill:
            drums(a, 'snare', b, [(12, 96), (13, 102), (15, 116)], SNARE)

    def hats(b, zestiende=False):
        for x in range(0, 16, 1 if zestiende else 2):
            a.n('hat', b, x, 0.5, 90, (78 if x % 4 == 2 else 50) if x % 2 == 0 else 34)

    def low(b, text, reese=True, sub=True, v=0):
        if sub:
            seg(a, 'sub', b, text, 1, 108 + v, T, 0.8)
        if reese:
            seg(a, 'reese', b, text, 1, 104 + v, T, 0.72)

    def roots(b, ch, stijl):
        r = place(GA_CH[ch][0], 33) if ch != 'Gm' else 31
        nm = lambda n: 'C C# D Eb E F F# G Ab A Bb B'.split()[n % 12] + str(n // 12 - 1)
        k = r + 7 if r + 7 <= 45 else r - 5
        if stijl == 'A':                                   # loopt: grondtoon - kwint - octaaf-achtige beweging
            low(b, '%s:3 %s:3 %s:2 %s:3 %s:3 %s:2' % (nm(r), nm(r), nm(k), nm(r), nm(k), nm(r)))
        elif stijl == 'B':                                 # sparser, met een gat op de tel
            low(b, '%s:6 %s:2 r:3 %s:3 %s:2' % (nm(r), nm(r), nm(r), nm(k)), reese=b % 2 == 1)
        else:                                              # D: stuwend
            low(b, '%s:3 %s:1 %s:2 %s:2 %s:3 %s:1 %s:2 %s:2' % tuple(nm(x) for x in (r, r, r, k, r, r, k, r)))

    def stoot(b, ch, plekken, v=96):
        t = sorted(place(x, 53) for x in GA_CH[ch][1])
        for pos, ln in plekken:
            a.n('trb', b, pos, ln, t[0] + T, v)
            a.n('horn', b, pos, ln, t[1] + T, v)

    # ---- intro (9 s): klap + dalende chromatische loop, de snare tikt al dembow, dan de aanloop die op de riff landt ----
    a.n('timp', I, 0, 6, p('D2') + T, 118)
    for k in range(6):                                      # paukenroffel vult de staart van de eerste maat
        a.n('timp', I, 10 + k, 0.8, p('D2') + T, 72 + 6 * k)
    a.n('sub', I, 0, 15, p('D2') + T, 110)
    drums(a, 'perc', I, [(0, 92)], CRASH, ln=6)
    seg(a, 'str', I, 'D6:1 C#6:1 C6:1 B5:1 Bb5:1 A5:1 Ab5:1 G5:1 F#5:1 F5:1 E5:1 Eb5:1 D5:4', 1, 96, T, 0.7)
    seg(a, 'trb', I, 'r:12 D4:3 r:1', 1, 104, T)
    seg(a, 'horn', I, 'r:12 Ab4:3 r:1', 1, 104, T)
    for i in (1, 2):
        dembow(I + i, kick=i == 2, v=-14)
        hats(I + i)
        a.n('sub', I + i, 0, 15, p('D2') + T, 104)
        seg(a, 'timp', I + i, 'D2:3 D2:3 Eb2:2 D2:6 r:2' if i == 1 else 'D2:3 D2:3 Eb2:2 Ab2:3 G2:3 Eb2:2', 1, 104, T, 0.8)
        for n in ('D4', 'A4') if i == 1 else ('D4', 'Bb4'):
            a.n('koor', I + i, 0, 15.4, p(n) + T, 84 + 10 * i)
    drums(a, 'snare', I + 3, [(k, 58 + 4 * k) for k in range(0, 14, 1) if k % 2 == 0 or k >= 8], SNARE)
    drums(a, 'kick', I + 3, [(0, 112), (4, 112), (8, 116)], KICK, ln=2)
    seg(a, 'saw', I + 3, 'A3:2 Bb3:2 C#4:2 D4:2 E4:1 F4:1 G4:1 A4:1 Bb4:1 C#5:1 r:2', 1, 100, T, 0.8)
    seg(a, 'str', I + 3, 'A4:4 C#5:4 E5:2 G5:2 A5:2 r:2', 1, 96, T)
    a.n('sub', I + 3, 0, 8, p('A1') + T, 108)

    # ---- R: de riff, volle dembow; geen melodie ----
    drums(a, 'perc', R, [(0, 88)], CRASH, ln=6)
    for i in range(4):
        tx = GA_RIFF_SLOT if i == 3 else GA_RIFF[i % 2]
        dembow(R + i, fill=i == 3, clap=i != 0)
        hats(R + i)
        low(R + i, tx, v=6)
        seg(a, 'pluck', R + i, GA_HOOK[i % 2], 1, 98, T, 0.9)
        if i % 2 == 0:                                     # koper: vaste plek, om de twee maten
            stoot(R + i, 'Dm', [(0, 1.6), (3, 1.6)], 104)
            stoot(R + i, 'Eb', [(6, 1.4)], 104)
    # ---- A: trombone + hoorn zingen laag, de pluck heeft een eigen lijn erboven ----
    for i, ch in enumerate(GA_A_CH):
        dembow(A + i, fill=i in (3, 7), clap=i % 2 == 1)
        hats(A + i)
        roots(A + i, ch, 'A')
        seg(a, 'trb', A + i, GA_A_M1[i], 1, 98, T, 0.94)
        seg(a, 'horn', A + i, GA_A_M1[i], 1, 98, T, 0.94)
        seg(a, 'pluck', A + i, GA_A_M2[i], 1, 108, T, 0.9)
    # ---- B: synth-zangregel, koor met lange lijn, koper antwoordt ----
    for i, ch in enumerate(GA_B_CH):
        dembow(B + i, fill=i == 7, clap=True)
        hats(B + i, zestiende=i >= 4)
        roots(B + i, ch, 'B')
        seg(a, 'saw', B + i, GA_B_M1[i], 1, 104, T, 0.8)
        seg(a, 'koor', B + i, GA_B_M2[i], 1, 100, T, 0.96)
        if i in GA_B_ANT:
            seg(a, 'trb', B + i, GA_B_ANT[i], 1, 106, T, 0.8)
    # ---- C: leeg, geen melodie: pauken, pluck in de laagte, koor; de laatste maat loopt op ----
    for i, ch in enumerate(GA_C_CH):
        r = {'Dm': 'D2', 'Eb': 'Eb2', 'A': 'A1'}[ch]
        if i < 3:
            drums(a, 'perc', C + i, [(3, 84), (6, 92), (11, 84), (14, 92)], ARO)
            seg(a, 'pluck', C + i, GA_C_PLUCK[i % 2], 1, 96, T, 0.9)
            seg(a, 'timp', C + i, '%s:6 %s:2 %s:3 %s:3 r:2' % (r, r, r, r), 1, 104, T, 0.8)
            for x in GA_CH[ch][1][:2]:
                a.n('koor', C + i, 0, 14.5, place(x, 57) + T, 84 + 8 * i)
            if i == 2:
                drums(a, 'kick', C + i, [(0, 112), (4, 104), (8, 112), (12, 104)], KICK, ln=2)
            a.n('sub', C + i, 0, 9, p(r) + T, 112)
        else:
            drums(a, 'snare', C + i, [(k, 62 + 4 * k) for k in range(0, 14) if k % 2 == 0 or k >= 8], SNARE)
            drums(a, 'kick', C + i, [(0, 112), (4, 112), (8, 116)], KICK, ln=2)
            seg(a, 'str', C + i, 'A4:4 C#5:4 E5:2 G5:2 A5:2 r:2', 1, 96, T)
            seg(a, 'trb', C + i, 'A3:4 C#4:4 E4:4 r:4', 1, 96, T)
            a.n('sub', C + i, 0, 10, p(r) + T, 112)
    # ---- D: strijkers en trompet samen, hoorn een lange tegenlijn, de hook eronder ----
    drums(a, 'perc', D, [(0, 88)], CRASH, ln=6)
    for i, ch in enumerate(GA_D_CH):
        dembow(D + i, fill=i in (3, 7))
        hats(D + i, zestiende=True)
        roots(D + i, ch, 'D')
        seg(a, 'str', D + i, GA_D_M[i], 1, 108, T, 0.95)
        seg(a, 'tpt', D + i, GA_D_M[i], 1, 84, T - 12, 0.92)
        seg(a, 'pluck', D + i, GA_D_HOOK[ch], 1, 104, T, 0.9)
    a.strict = STRICT
    a.build(R, END, ['kick', 'snare', 'sub', 'str', 'trb', 'horn', 'saw', 'pluck', 'reese', 'koor', 'tpt', 'timp', 'perc'])


# ======================================================================================================================
# 615: regenachtig oerwoud. Eenheid = achtste.
# ======================================================================================================================
RE = {'Fmaj9': ('F2', 'A3 E4 G4'), 'Dm9': ('D2', 'F3 C4 E4'), 'Bbmaj9': ('Bb1', 'F3 A3 D4'), 'Csus': ('C2', 'G3 C4 D4'),
      'Am7': ('A1', 'G3 C4 E4'), 'Gm9': ('G1', 'F3 Bb3 D4')}
RE_IN = ['Fmaj9', 'Fmaj9', 'Bbmaj9', 'Csus']
RE_A = ['Fmaj9', 'Fmaj9', 'Dm9', 'Dm9', 'Bbmaj9', 'Bbmaj9', 'Csus', 'Csus']
RE_B = ['Am7', 'Dm9', 'Bbmaj9', 'Gm9', 'Am7', 'Dm9', 'Gm9', 'Csus']
RE_C = ['Bbmaj9', 'Am7', 'Gm9', 'Fmaj9', 'Bbmaj9', 'Am7', 'Gm9', 'Csus']
# A: nylongitaar, één ademhaling per twee maten; de echo vult de rust
RE_A_M = ('r:2 A4:1 C5:1 D5:1 C5:3 A4:5 r:3 r:2 A4:1 C5:1 G5:1 E5:3 C5:5 r:3 '
          'r:2 F5:1 D5:1 C5:1 D5:3 A4:5 r:3 r:2 G4:1 Bb4:1 D5:1 C5:3 G4:5 r:3')
# B: hoorn van ver, vibrafoon met een eigen lijn waar de hoorn ligt
RE_B_M = 'E4:3 G4:1 C5:4 A4:6 G4:2 D4:3 F4:1 A4:4 G4:6 r:2 E4:3 G4:1 C5:4 D5:4 A4:4 Bb4:3 A4:1 G4:4 G4:6 r:2'
RE_B_V = ('r:4 E5:1 G5:1 E5:1 C5:1 r:3 C5:1 D5:1 F5:1 E5:2 r:4 F5:1 D5:1 C5:1 A4:1 r:3 D5:1 F5:1 A5:1 G5:2 '
          'r:4 G5:1 E5:1 C5:1 E5:1 r:4 F5:1 E5:1 C5:1 A4:1 r:4 D5:1 F5:1 G5:1 A5:1 r:3 G5:1 F5:1 D5:1 C5:2')
# C: vibrafoon daalt met de akkoorden mee, gitaar klimt ertegenin
RE_C_M = 'D5:2 C5:2 A4:4 C5:2 G4:2 E4:4 Bb4:2 A4:2 F4:4 A4:2 G4:2 C5:4 D5:2 F5:2 A5:4 G5:2 E5:2 C5:4 D5:3 C5:1 Bb4:2 A4:2 G4:8'
RE_C_G = ('r:5 D4:1 F4:1 A4:1 r:5 E4:1 G4:1 C5:1 r:5 D4:1 F4:1 Bb4:1 r:5 E4:1 G4:1 A4:1 '
          'r:5 F4:1 A4:1 D5:1 r:5 E4:1 G4:1 C5:1 r:4 D4:1 F4:1 A4:1 D5:1 r:8')
DRUP1 = ['A5', None, 'D5', 'C5', None, 'G5', None]          # kalimba, 7 achtsten rond
DRUP2 = ['C5', None, None, 'G4', None, 'A4', None, None, 'D5', None]   # marimba, 5 achtsten (10 zestienden)


def regen():
    U = 2
    a = Arr('rainforest', 72, [
        ('kal', 108, 61, 96, 'ds'), ('mar', 12, 56, 30, 'ds'), ('rho', 5, 43, 56, 'ds'), ('bass', 33, 95, 64, 'ds'),
        ('gtr', 28, 127, 58, 'ds'), ('echo', 28, 52, 104, 'ds'), ('horn', 60, 56, 48, 'ds'), ('vib', 11, 75, 80, 'ds'),
        ('pad', 48, 41, 72, 'ds'), ('trom', 127, 113, 64, 'drum')])
    A, B, C, END = 4, 12, 20, 28
    for t in (RE_A_M, RE_B_M, RE_B_V, RE_C_M, RE_C_G):
        full(t, 8, U)
    # druppels: lopen los van de maat door het hele nummer; in de laatste maten van een deel valt er een handvol tegelijk
    k = 0
    for q in range(END * 8):
        b, x = q // 8, q % 8
        dun = 0.86 if B <= b < C else 1
        nm = DRUP1[q % 7]
        if nm:
            a.n('kal', b, x * U, 1.2, p(nm), (74 + (q * 5) % 17 + (8 if q % 7 == 0 else 0)) * dun)
    for q in range(8, END * 16):                           # marimba valt een halve maat later in
        nm = DRUP2[q % 10]
        if nm:
            a.n('mar', q // 16, q % 16, 1.1, p(nm), (70 + (q * 7) % 15) * (0.86 if B <= q // 16 < C else 1))
    for b in (3, 11, 19, 27):                              # een blad loopt leeg
        a.parts['kal'] = [e for e in a.parts['kal'] if not a.t(b, 11) <= e[0] < a.t(b, 16)]
        for j, nm in enumerate('C6 A5 G5 F5 D5'.split()):
            a.n('kal', b, 11 + j * 0.75, 0.7, p(nm), 82 - 7 * j)
    for start, chs in ((0, RE_IN), (A, RE_A), (B, RE_B), (C, RE_C)):
        for i, ch in enumerate(chs):
            b = start + i
            bas, gr = RE[ch]
            vast = i and chs[i - 1] == ch                   # tweede maat van hetzelfde akkoord: zachter
            for j, nm in enumerate(gr.split()):
                # de bovenste toon klinkt tot net over de maatstreep: anders valt het daar even stil ('hapert')
                a.n('rho', b, 0.3 * j + (4 if vast else 0), 16.3 - 0.3 * j - (4 if vast else 0) if nm == gr.split()[-1] else (15.3 if b != C + 3 and (start in (0, C) or b == C - 1) else 14.6 if start == A else 14) - (4 if vast else 0) - 0.3 * j, p(nm), (66 if vast else 78) - 2 * j)
            if True:
                a.n('bass', b, 0, 10, p(bas), 84)
                hi = p(bas) + 7 if ch != 'Csus' else p('G1')
                a.n('bass', b, 11, 4, hi, 66)
            if start in (B, C):                              # trage hartslag
                drums(a, 'trom', b, [(0, 82), (6, 60)], TUMBA, ln=2)
            if start == C or (start == B and i >= 4) or start == 0:
                top = gr.split()[-1]
                if b != 19:                                  # laatste maat van B: hoorn, vibrafoon en druppels vullen alles al
                    a.n('pad', b, 2, 12.5, p(top) + 12 if p(top) < 62 else p(top), 70 if start else 60)
    seg(a, 'gtr', A, RE_A_M, U, 98)
    seg(a, 'gtr', C, RE_C_G, U, 84)
    for s, e, n, v in list(a.parts['gtr']):                 # echo: drie achtsten later, zachter en rechts
        if s < a.t(B, 0):
            a.parts['echo'].append([s + 6 * S, e + 6 * S, n, v - 14])
            if e - s > 6 * S:                               # alleen de lange slotnoot herhaalt nog een keer
                a.parts['echo'].append([s + 12 * S, e + 12 * S, n, v - 38])
    a.parts['echo'] = [e for e in a.parts['echo'] if e[0] < a.t(B, 0)]
    seg(a, 'horn', B, RE_B_M, U, 88, legato=0.97)
    seg(a, 'vib', B, RE_B_V, U, 92, legato=1.0)
    seg(a, 'vib', C, RE_C_M, U, 100, legato=0.98)
    a.ring = ('kal', 'mar', 'rho', 'echo')
    a.strict = STRICT
    a.build(A, END, ['gtr', 'horn', 'vib', 'bass', 'rho', 'kal', 'mar', 'trom', 'pad', 'echo'])


STRICT = True
SONGS = {'bossa': bossa, 'gang': gang, 'regen': regen}

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--los' in args:                                     # alleen tellen wat wegvalt
        STRICT = False
        args.remove('--los')
    for name in (args or SONGS):
        SONGS[name]()
