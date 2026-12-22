#!/usr/bin/env python3
"""Fully Ungrounded: drie sfeernummers (Jordi, 22 dec: "Bouw een bossa nova village theme, een dembow evil team trainer
battle en een heel relaxed theme voor een regenachtig oerwoud"). Alles origineel, op de gedeelde set (`fu`).
  613 MUS_FU_BOSSA_VILLAGE  dorp, bossa nova, D-groot, 124 bpm
  614 MUS_FU_VS_GANG        gevecht tegen de gang, dembow, C-mineur (geschreven in D, 2 halve tonen omlaag), 104 bpm
  645 MUS_FU_VS_GANG_DEMBOW gevecht tegen de gang op het goedgekeurde dembow-ritme, D-mineur, 95 bpm
  647 MUS_FU_VS_GANG_CLUB   v2 daarvan: sneller, korte noten, clubriff, 104 bpm
  648 MUS_FU_VS_GANG_KRETEN v3: geen melodie; de basriff is het nummer, korte kreten eromheen
  649 MUS_FU_VS_GANG_AANVAL v4: echte intro, motor die niet stopt, kopersectie tegen strijkers
  651 MUS_FU_VS_GANG_DUISTER v5: v4 met donkere tonen, zelfde ritmes en opbouw
  652 MUS_FU_VS_GANG_CLIMAX v6: langere intro, doorlopende melodie, echte climax
  653 MUS_FU_VS_GANG_HERHAAL v7: v6, elke toonhoogte twee keer
  654 MUS_FU_VS_GANG_DRUMS v8: v7 met een climax op drums
  655 MUS_FU_VS_GANG_FINALE v9: v7 met een nieuwe climax voor het hele ensemble
  616 MUS_FU_DEMBOW        alleen het dembow-ritme, 95 bpm
  615 MUS_FU_RAINFOREST     regenachtig oerwoud, F-groot, 72 bpm
Elk nummer heeft een andere opbouw (OST-regel): bossa = AA'BA' + 4 maten adem, een motief en een dalende bas; dembow =
riff voorop, daarna twee melodieën tegelijk; regenwoud = druppelpatronen van 7 en 5 tellen die nooit gelijk lopen, met
losse frases erboven. De regen zelf is het weergeluid van de game: geen ruis in de muziek.
Gebruik: python3.11 tools/grounded/fu_sfeer.py [bossa gang gang2 gang3 gang4 gang5 gang6 gang7 gang8 gang9 gang10 ritme regen]"""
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
BO.update({'A/C#': ('C#2', 'A1', 'A3 C#4 E4'), 'F#m/A': ('A1', 'E2', 'F#3 C#4 E4'), 'A/G': ('G2', 'E2', 'A3 C#4 E4')})
# v2 (Jordi over v1: "een beetje richtingloos", "vanaf 36 sec is er ook weer een toon die teveel melodie wil spelen").
# Zoals de dorpen van Hoenn (docs/concept/muziek/DORPEN_STUDIE.md): een motief dat overal terugkomt (kort-kort-kort-lang, dan
# een stap en rust), melodie in stapjes, bas die een octaaf afdaalt, een middendeel dat stiller is, en dan weer thuis.
BO_IN = ['D9', 'Gm6', 'D9', 'A13']
BO_A = ['D9', 'A/C#', 'Bm7', 'F#m/A', 'G9', 'F#m7', 'Em9', 'A13']
BO_A2 = ['D9', 'A/C#', 'Bm7', 'F#m/A', 'G9', 'F#m7', ('Em7', 'A7'), 'D6']
BO_B = ['G9', 'A/G', 'F#m7', 'Bm7', 'G9', 'Gm6', ('F#m7', 'Bm7'), ('Em7', 'A7')]
BO_A_KOP = ('r:1 E5:1 F#5:1 E5:2 C#5:3 B4:1 C#5:4 r:3 r:1 D5:1 E5:1 D5:2 B4:3 B4:1 A4:4 r:3 '
            'r:1 B4:1 C#5:1 D5:2 F#5:3 E5:1 C#5:4 r:3 ')
BO_A_M = BO_A_KOP + 'r:1 D5:1 E5:1 D5:2 B4:3 D5:1 C#5:5 r:2'
BO_A2_M = BO_A_KOP + 'r:1 F#5:1 G5:1 E5:2 C#5:3 E5:1 D5:5 r:2'
# B: hetzelfde motief laag op de gitaar; de vibrafoon antwoordt alleen in de rust
BO_B_M = ('r:1 A4:1 B4:1 A4:2 F#4:3 F#4:1 E4:4 r:3 r:1 A4:1 B4:1 A4:2 C#5:3 C#5:1 B4:4 r:3 '
          'r:1 B4:1 C#5:1 D5:2 B4:3 A4:1 Bb4:4 r:3 r:1 A4:1 B4:1 A4:2 F#4:3 F#4:1 G4:3 A4:3 r:1')
BO_B_V = 'r:8 r:5 E5:1 C#5:2 r:8 r:5 F#5:1 D5:2 r:8 r:5 E5:1 D5:2 r:8 r:8'


def sext(text):
    """Tweede stem: een sext lager binnen D-groot, zoals de zachte onderstem van Verdanturf."""
    out, lad = [], ['D', 'E', 'F#', 'G', 'A', 'B', 'C#']
    for tok in text.split():
        nm, d = tok.split(':')
        if nm != 'r':
            i = lad.index(nm[:-1]) - 5
            o = int(nm[-1]) - (1 if i < 0 else 0)
            # octaafnummer telt vanaf C; de ladder vanaf D: C# hoort bij het volgende nummer
            if nm[:-1] == 'C#':
                o -= 1
            nm = lad[i % 7] + str(o + (1 if lad[i % 7] == 'C#' else 0))
        out.append(nm + ':' + d)
    return ' '.join(out)


def bossa():
    U = 2
    a = Arr('bossa_village', 124, [
        ('vib', 11, 82, 74, 'ds'), ('gtr', 22, 80, 44, 'ds'), ('solo', 28, 108, 56, 'ds'), ('bass', 33, 100, 64, 'ds'),
        ('str', 48, 60, 84, 'ds'), ('pno', 0, 76, 92, 'ds'), ('rho', 5, 30, 46, 'ds'), ('rim', 127, 120, 74, 'drum'),
        ('shk', 127, 110, 84, 'drum'), ('kick', 127, 116, 64, 'drum')])
    I, A, A2, B, C, R, END = 0, 4, 12, 20, 28, 36, 40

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
                a.n('rim', b, x * U, 0.6, RIM, 74 + v)
        if kick:
            for x, w in ((0, 84), (3, 56), (4, 78), (7, 56)):
                a.n('kick', b, x * U, 1.2, CAJ_B, w + v)
        for x in range(8):
            if not (C <= b < R and b % 2 == 0 and x == 3):    # daar klinken al tien stemmen
                a.n('shk', b, x * U, 0.5, SHAKER, (66, 36, 50, 40)[x % 4] + v)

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
    for start, chs, nxt in ((A, BO_A, 'D9'), (A2, BO_A2, 'G9'), (B, BO_B, 'D9'), (C, BO_A2, 'D9'), (R, BO_IN, 'D9')):
        for i, ch in enumerate(chs):
            b, n = start + i, (chs + [nxt])[i + 1]
            stil = start == B
            comp(b, ch, n, vel=66 if stil else 74, n=2 if stil or start == C else 3, eerste=False)
            bas(b, ch, n, 84 if stil else 90)
            slag(b, rim=not stil, kick=not stil, v=-8 if stil else 0)
            if stil or start == R:                        # zacht liggend rhodes-akkoord: rust in plaats van een extra melodie
                for h in ((0, 1) if not isinstance(ch, str) else (0,)):
                    for k, nm in enumerate(BO[half(ch, h)][2].split()[-2:]):
                        a.n('rho', b, 8 * h + 0.3 * k, (7.2 if not isinstance(ch, str) else 15) - 0.3 * k, p(nm), 66)
    for t, bars in ((BO_A_M, 8), (BO_A2_M, 8), (BO_B_M, 8), (BO_B_V, 8)):
        full(t, bars, U)
    seg(a, 'vib', A, BO_A_M, U, 92)
    seg(a, 'vib', A2, BO_A2_M, U, 92)                      # A': de gitaar komt er een sext onder
    seg(a, 'solo', A2, sext(BO_A2_M), U, 48)
    seg(a, 'solo', B, BO_B_M, U, 64)
    seg(a, 'vib', B, BO_B_V, U, 72)
    seg(a, 'pno', C, BO_A2_M, U, 100)                       # terug thuis: piano + vibrafoon eronder, strijkers als zachte deken
    seg(a, 'vib', C, sext(BO_A2_M), U, 74)
    for i, nm in enumerate('D4 C#4 B3 A3 B3 C#4 B3 A3'.split()):
        a.n('str', C + i, 0, 15.2, p(nm), 62)
    seg(a, 'vib', R + 1, 'r:3 D5:1 E5:1 D5:1 Bb4:2 A4:5 r:3 r:8', U, 70)
    a.strict = STRICT
    a.build(A, END, ['vib', 'solo', 'pno', 'bass', 'gtr', 'rho', 'str', 'rim', 'kick', 'shk'])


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
# 616: alleen het dembow-ritme (Jordi, 22 dec: "maak voor de dembow eerst gewoon het dembow ritme ipv de battle theme").
# Per 16e: tum op 0 4 8 12, pa op 3 6 11 14. Geen melodie, geen akkoorden. Vier proefjes van 8 maten.
# ======================================================================================================================
TUM, PA, TAK, PA2, HAT, HAT_O, TIM_H, TIM_L, OUD = range(67, 76)
# v4 (Jordi over v3: "het kenmerkende dembow ritme is nu zelfs weg, je hebt allerlei andere dingen toegevoegd, maar het belangrijkste
# is dus die dembow beat"). v1-v3 staan in git en in previews/. Regel: op 3, 6, 11 en 14 speelt ALLEEN de pa; de bas gaat met de tum
# mee en zwijgt daar. v5: zelfde noten (Jordi: "je hebt het ritme nu, netjes"), nieuwe klank. Controle op de opname: ritme_profiel.py (v1: pa 22 dB boven de rest, v2/v3: 9-10 dB).
RI_BAS = ['D2', 'D2', 'Bb1', 'C2']


DE_SPOREN = [('kick', 127, 112, 64, 'drum'), ('snare', 127, 127, 64, 'drum'), ('links', 127, 62, 64, 'drum'), ('rechts', 127, 62, 64, 'drum'),
             ('hat', 127, 60, 82, 'drum'), ('sub', 38, 60, 64, 'ds'), ('reese', 39, 44, 64, 'ds')]


def de_maat(a, b, klap, tum=True):
    """Het goedgekeurde dembow-ritme met de goedgekeurde klank (Jordi, 22 dec): niet wijzigen."""
    if tum:
        drums(a, 'kick', b, [(0, 127), (4, 118), (8, 125), (12, 118)], TUM, ln=2.9)
    for x, v in ((3, 116), (6, 127), (11, 116), (14, 127)):
        a.n('snare', b, x, 1.9, klap, v)
        a.n('links', b, x, 2.4, OUD, v)                    # brede klaplaag links en rechts: diepte in plaats van plat
        a.n('rechts', b, x + 0.12, 2.3, PA2, v)
    for x in (2, 10):
        a.n('hat', b, x, 0.7, HAT, 84)


def de_bas(a, b, tonen):
    """Bas: samen met de tum, stil op de pa. `tonen` = 1 of 4 tonen."""
    tonen = tonen.split()
    for k, (x, ln, v) in enumerate(((0, 2.6, 118), (4, 1.6, 104), (8, 2.6, 114), (12, 1.6, 104))):
        nt = p(tonen[k % len(tonen)])
        a.n('sub', b, x, ln, nt, v)
        a.n('reese', b, x, ln, nt, v - 6)


def ritme():
    a = Arr('dembow', 95, DE_SPOREN)
    for i in range(24):
        de_maat(a, i, TAK if i < 8 or i % 8 < 4 else PA)   # vanaf 2: om de 4 maten een andere klap
        if i >= 8:
            de_bas(a, i, RI_BAS[i % 4])
    a.strict = STRICT
    a.build(0, 24, ['kick', 'snare', 'links', 'rechts', 'sub', 'reese', 'hat'])


# ======================================================================================================================
# 645: gevecht tegen de gang op die beat (Jordi over v5: "Ja, bouw het gevecht"). D-mineur, 95 bpm.
# Een motief (kort-kort-lang, een stap omhoog en terug) loopt door alle delen; de beat verandert nooit. Niets anders dan de
# klap zet in op 3, 6, 11 of 14 (assert onderaan).
# ======================================================================================================================
G2_HOOK = {'Dm': 'A4:2 Bb4:2 A4:2 r:2 F4:2 E4:2 D4:2 r:2', 'Bb': 'Bb4:2 C5:2 Bb4:2 r:2 G4:2 F4:2 D4:2 r:2',
           'C': 'C5:2 D5:2 C5:2 r:2 G4:2 F4:2 E4:2 r:2', 'A': 'A4:2 Bb4:2 A4:2 r:2 G4:2 F4:2 E4:2 r:2',
           'Gm': 'Bb4:2 C5:2 Bb4:2 r:2 A4:2 G4:2 D4:2 r:2', 'F': 'A4:2 Bb4:2 A4:2 r:2 G4:2 F4:2 C4:2 r:2'}
G2_BAS = {'Dm': 'D2 D2 A1 C2', 'Bb': 'Bb1 Bb1 F2 D2', 'C': 'C2 C2 G1 C2', 'A': 'A1 A1 E2 C#2', 'Gm': 'G1 G1 D2 Bb1', 'F': 'F2 F2 C2 E2'}
# A: strijkers met lange tonen boven het motief; de tweede keer sluit de lijn hoger af
G2_A = [('Dm', 'r:4 A4:4 D5:8'), ('Bb', 'F5:8 D5:4 F5:4'), ('Gm', 'G5:8 D5:4 Bb4:4'), ('A', 'E5:4 D5:4 C#5:8'),
        ('Dm', 'r:4 A4:4 D5:8'), ('Bb', 'F5:8 D5:4 F5:4'), ('Gm', 'G5:8 D5:4 Bb4:4'), ('A', 'E5:4 F5:4 G5:8')]
# B: koper speelt het motief in blok, de zaag antwoordt in de maat erna, het koor heeft een eigen lange lijn
G2_B = [('Bb', 'F3:2 G3:2 F3:4 D3:4 r:4', 'Bb3:2 C4:2 Bb3:4 F3:4 r:4', None, 'D4:16'),
        ('C', None, None, 'r:4 G4:1 A4:2 C5:1 D5:2 C5:2 E5:1 D5:2 C5:1', 'E4:16'),
        ('Dm', 'A3:2 Bb3:2 A3:4 F3:4 r:4', 'D4:2 E4:2 D4:4 A3:4 r:4', None, 'F4:16'),
        ('Dm', None, None, 'r:4 A4:1 C5:2 D5:1 F5:2 D5:2 A5:1 F5:2 D5:1', 'A4:8 F4:8'),
        ('Bb', 'F3:2 G3:2 F3:4 D3:4 r:4', 'Bb3:2 C4:2 Bb3:4 F3:4 r:4', None, 'D4:8 F4:8'),
        ('C', None, None, 'r:4 G4:1 A4:2 C5:1 D5:2 C5:2 E5:1 D5:2 C5:1', 'E4:8 G4:8'),
        ('A', 'E3:2 F3:2 E3:4 E3:2 F3:2 G3:4', 'A3:2 Bb3:2 A3:4 C#4:2 D4:2 E4:4', None, 'A4:16'),
        ('A', 'A3:4 r:12', 'E4:4 r:12', 'r:4 A4:1 C#5:2 E5:1 G5:2 E5:2 A5:1 G5:2 E5:1', 'A4:8 G4:8')]
# C: leeg; nylongitaar gebroken, lage strijkers. Laatste maat: alleen nog een halve maat beat, dan stilte voor de klap van D
G2_C = [('Gm', 'G3 D4 Bb4', 'Bb3:16'), ('Dm', 'F3 D4 A4', 'A3:16'), ('Bb', 'F3 D4 Bb4', 'Bb3:8 D4:8'), ('A', 'G3 C#4 A4', 'C#4:8 E4:4 r:4')]
# D: strijkers met het motief dat opklimt, trompet tegelijk met het omgekeerde ritme (begint na de tel)
G2_D = [('Dm', 'D5:2 E5:2 F5:8 D5:4', 'r:4 F4:4 A4:2 G4:2 F4:4'), ('Bb', 'D5:8 F5:4 D5:4', 'r:4 F4:4 Bb4:2 A4:2 F4:4'),
        ('F', 'C5:2 D5:2 F5:8 G5:4', 'r:4 F4:4 A4:2 Bb4:2 A4:4'), ('C', 'E5:8 G5:8', 'r:4 E4:4 G4:2 A4:2 G4:4'),
        ('Gm', 'D5:2 F5:2 G5:8 F5:4', 'r:4 G4:4 A4:2 G4:2 Bb4:4'), ('Dm', 'F5:8 D5:4 A4:4', 'r:4 F4:4 A4:2 G4:2 F4:4'),
        ('Bb', 'D5:2 E5:2 F5:8 D5:4', 'r:4 D4:4 F4:2 G4:2 F4:4'), ('A', 'E5:8 C#5:8', 'r:4 E4:4 G4:2 F4:2 E4:4')]


def gang2():
    a = Arr('vs_gang_dembow', 95, DE_SPOREN + [
        ('pluck', 87, 56, 44, 'ds'), ('str', 48, 46, 80, 'ds'), ('trb', 57, 60, 50, 'ds'), ('horn', 60, 56, 78, 'ds'),
        ('saw', 81, 92, 88, 'ds'), ('koor', 52, 32, 64, 'ds'), ('nyl', 24, 80, 40, 'ds'), ('tpt', 56, 80, 48, 'ds')])
    I, R, A, B, C, D, END = 0, 4, 8, 16, 24, 28, 36

    def hook(b, ch, shift=0, v=104):
        seg(a, 'pluck', b, G2_HOOK[ch], 1, v, shift, 0.85)

    # intro: motief alleen met de klap, dan de tum erbij; de vierde maat valt halverwege stil
    for i, ch in enumerate(('Dm', 'Dm', 'Bb', 'A')):
        if i < 3:
            de_maat(a, I + i, TAK, tum=i > 0)
            hook(I + i, ch)
            for n in {'Dm': ('D4', 'A4'), 'Bb': ('D4', 'Bb4')}[ch]:
                a.n('koor', I + i, 0, 15.5, p(n), 76 + 12 * i)
        else:                                              # halve maat beat, dan stil: de klap van R landt
            drums(a, 'kick', I + i, [(0, 127), (4, 118)], TUM, ln=2.9)
            for x, v in ((3, 116), (6, 127)):
                a.n('snare', I + i, x, 1.9, TAK, v); a.n('links', I + i, x, 2.4, OUD, v); a.n('rechts', I + i, x + 0.12, 2.3, PA2, v)
            seg(a, 'trb', I + i, 'E3:2 F3:2 E3:4 G3:2 A3:2 r:4', 1, 104)
            seg(a, 'horn', I + i, 'A3:2 Bb3:2 A3:4 C#4:2 E4:2 r:4', 1, 104)
    a.n('sub', I, 0, 12, p('D2'), 118)
    # R: beat, bas en motief; geen leidende melodie. Koperstoot op een vaste plek, om de twee maten
    for i, ch in enumerate(('Dm', 'Dm', 'Bb', 'C')):
        de_maat(a, R + i, TAK)
        de_bas(a, R + i, G2_BAS[ch] if i == 3 else RI_BAS[i])
        hook(R + i, ch)
        if i % 2 == 0:
            for part, n in (('trb', {'Dm': 'A3', 'Bb': 'F3'}[ch]), ('horn', {'Dm': 'D4', 'Bb': 'Bb3'}[ch])):
                for x, ln in ((0, 1.5), (2, 1.0)):
                    a.n(part, R + i, x, ln, p(n), 108)
    for i, (ch, m) in enumerate(G2_A):
        de_maat(a, A + i, TAK if i < 4 else PA)
        de_bas(a, A + i, G2_BAS[ch])
        hook(A + i, ch, -12, 112)
        seg(a, 'str', A + i, m, 1, 108, 0, 0.95)
    for i, (ch, laag, hoog, zaag, koor) in enumerate(G2_B):
        de_maat(a, B + i, TAK if i < 4 else PA)
        de_bas(a, B + i, G2_BAS[ch])
        for part, tx, v in (('trb', laag, 108), ('horn', hoog, 108), ('saw', zaag, 100)):
            if tx:
                seg(a, part, B + i, tx, 1, v, 0, 0.85)
        seg(a, 'koor', B + i, koor, 1, 100, 0, 0.97)
    for i, (ch, nyl, lang) in enumerate(G2_C):
        if i < 3:
            de_maat(a, C + i, TAK, tum=i > 0)
            de_bas(a, C + i, G2_BAS[ch])
        else:
            drums(a, 'kick', C + i, [(0, 127), (4, 118), (8, 125)], TUM, ln=2.9)
            for x, v in ((3, 116), (6, 127)):
                a.n('snare', C + i, x, 1.9, TAK, v); a.n('links', C + i, x, 2.4, OUD, v); a.n('rechts', C + i, x + 0.12, 2.3, PA2, v)
            a.n('sub', C + i, 0, 8, p('A1'), 114)
        n = [p(x) for x in nyl.split()]
        for x, k in ((0, 0), (2, 1), (4, 2), (5, 1), (8, 0), (10, 1), (12, 2)):
            if i < 3 or x < 12:
                a.n('nyl', C + i, x, 2.4, n[k], 112 if x % 8 == 0 else 98)
        seg(a, 'str', C + i, lang, 1, 96, 0, 0.97)
    for i, (ch, m, t2) in enumerate(G2_D):
        de_maat(a, D + i, TAK if i < 4 else PA)
        de_bas(a, D + i, G2_BAS[ch])
        hook(D + i, ch, -12, 96)
        seg(a, 'str', D + i, m, 1, 104, 0, 0.95)
        seg(a, 'tpt', D + i, t2, 1, 96, 0, 0.9)
    for naam, *_ in DE_SPOREN[5:] + [(k,) for k in ('pluck', 'str', 'trb', 'horn', 'saw', 'koor', 'nyl', 'tpt')]:
        fout = [(e[0] // BAR, e[0] % BAR // S) for e in a.parts[naam] if e[0] % BAR // S in (3, 6, 11, 14)]
        assert not fout, 'op de pa mag alleen de pa: %s %s' % (naam, fout[:5])
    a.strict = STRICT
    a.build(R, END, ['kick', 'snare', 'links', 'rechts', 'sub', 'str', 'tpt', 'trb', 'horn', 'saw', 'pluck', 'nyl', 'koor', 'reese', 'hat'])


# ======================================================================================================================
# 647: gevecht tegen de gang, v2 (Jordi over v1: "ik ben geen fan, het is een melancholisch traag nummer, niet zoals van die
# oudere reggaeton die je nog in de club zou draaien, voelt ook niet als een battle theme"). Zelfde beat, sneller (104 = de 200 bpm van
# een Gen 3-gevecht op halve tel), korte noten, een synthriff met herhaalde tonen, akkoorden die klimmen (Dm F G, Bb C Dm) in
# plaats van dalen. Jordi, v1: "en een fluit toon die weer teveel wil doen" = waarschijnlijk fu_synthpluck (98% een boventoon): eruit. Geen nylon, koor of lange strijkers. Meting: energie_studie.py.
# ======================================================================================================================
VRIJ = (0, 1, 2, 4, 5, 7, 8, 9, 10, 12, 13, 15)            # alles behalve de pa
G3_AK = {'Dm': ('D4', 'A4', 'D5'), 'F': ('C4', 'F4', 'C5'), 'G': ('D4', 'G4', 'B4'), 'A': ('C#4', 'E4', 'A4'), 'Bb': ('D4', 'F4', 'Bb4'),
         'C': ('C4', 'G4', 'C5'), 'Eb': ('Eb4', 'G4', 'Bb4')}
G3_BAS = {'Dm': 'D2 D2 F2 D2', 'F': 'F2 F2 C2 F2', 'G': 'G1 G1 B1 D2', 'A': 'A1 A1 C#2 E2', 'Bb': 'Bb1 Bb1 D2 F2', 'C': 'C2 C2 E2 G1',
          'Eb': 'Eb2 Eb2 G1 Bb1'}
# de riff (ritme 0 1 2 4 7 8 10 12); maat 2 en 4 antwoorden
G3_R = ['D5:1 D5:1 F5:1 r:1 G5:2 r:1 F5:1 D5:1 r:1 C5:1 r:1 D5:2 r:2', 'D5:1 D5:1 F5:1 r:1 G5:2 r:1 F5:1 Ab5:1 r:1 G5:1 r:1 F5:2 r:2',
        'D5:1 D5:1 F5:1 r:1 G5:2 r:1 F5:1 D5:1 r:1 C5:1 r:1 D5:2 r:2', 'A5:1 A5:1 G5:1 r:1 F5:2 r:1 G5:1 F5:1 r:1 D5:1 r:1 C5:1 D5:1 r:2']
# A: koper voorop, strijkers staccato antwoorden met een eigen ritme
G3_A = [('Dm', 'D4:2 F4:2 A4:2 r:2 G4:1 r:1 F4:1 r:1 G4:1 A4:2 r:1', 'D5 D5 F5 E5 D5 A4'),
        ('Dm', 'A4:1 r:1 A4:1 r:1 C5:2 r:2 A4:1 r:1 G4:1 r:1 F4:1 G4:2 r:1', 'F5 F5 A5 G5 F5 D5'),
        ('F', 'A4:2 C5:2 A4:2 r:2 F4:1 r:1 G4:1 r:1 A4:1 C5:2 r:1', 'C5 C5 F5 G5 F5 C5'),
        ('G', 'B4:2 G4:2 B4:2 r:2 C5:1 r:1 B4:1 r:1 G4:1 B4:2 r:1', 'D5 D5 G5 F5 D5 B4'),
        ('Dm', 'D4:2 F4:2 A4:2 r:2 G4:1 r:1 F4:1 r:1 G4:1 A4:2 r:1', 'D5 D5 F5 E5 D5 A4'),
        ('Dm', 'A4:1 r:1 A4:1 r:1 C5:2 r:2 A4:1 r:1 G4:1 r:1 F4:1 G4:2 r:1', 'F5 F5 A5 G5 F5 D5'),
        ('F', 'A4:2 C5:2 A4:2 r:2 F4:1 r:1 G4:1 r:1 A4:1 C5:2 r:1', 'C5 C5 F5 G5 F5 C5'),
        ('A', 'A4:2 C#5:2 A4:2 r:2 G4:1 r:1 A4:1 r:1 C#5:1 E5:2 r:1', 'E5 E5 G5 A5 G5 E5')]
# B: alleen beat, bas, pauken en een lage riff met de halve toon erboven
G3_B = ['D4:1 D4:1 Eb4:1 r:1 D4:2 r:1 D4:1 F4:1 r:1 Eb4:1 r:1 D4:1 r:3', 'D4:1 D4:1 Eb4:1 r:1 D4:2 r:1 D4:1 Ab4:1 r:1 G4:1 r:1 Eb4:1 r:3']
# C: klimt elke maat; synth met het ritme van de riff, koperblok ertussendoor
G3_C = [('Bb', 'Bb4 Bb4 D5 F5 D5 C5 Bb4 D5'), ('C', 'C5 C5 E5 G5 E5 D5 C5 E5'), ('Dm', 'D5 D5 F5 A5 F5 E5 D5 F5'), ('Dm', 'F5 F5 G5 A5 G5 F5 D5 A4'),
        ('Bb', 'Bb4 Bb4 D5 F5 D5 C5 Bb4 D5'), ('C', 'C5 C5 E5 G5 E5 D5 C5 E5'), ('Eb', 'Eb5 Eb5 G5 F5 G5 F5 Eb5 G5'), ('A', 'E5 E5 G5 A5 G5 E5 C#5 A4')]


def gang3():
    a = Arr('vs_gang_club', 104, DE_SPOREN + [
        ('saw', 81, 84, 80, 'ds'), ('str', 48, 40, 90, 'ds'), ('tpt', 56, 82, 48, 'ds'), ('trb', 57, 48, 40, 'ds'),
        ('horn', 60, 46, 76, 'ds'), ('timp', 46, 100, 64, 'ds'), ('motor', 4, 28, 64, 'psg')])
    I, R, A, B, C, END = 0, 4, 12, 20, 24, 32

    def motor(b, ch, v=84):
        t = [p(x) for x in G3_AK[ch]]
        for k, x in enumerate(VRIJ):
            a.n('motor', b, x, 0.8, t[(0, 1, 2, 1, 2, 0, 1, 2, 1, 2, 1, 2)[k]], v + (14 if x % 4 == 0 else 0))

    def riff(b, noten, part='saw', v=104):
        for x, nt, ln in zip((0, 1, 2, 4, 7, 8, 10, 12), noten.split(), (.8, .8, .9, 1.7, .8, .8, .9, 1.7)):
            a.n(part, b, x, ln, p(nt), v + (8 if x % 4 == 0 else 0))

    def blok(b, ch, plekken=((0, 1.6), (5, .9), (8, 1.6), (13, .9)), v=108):
        laag, hoog = {'Dm': ('A3', 'D4'), 'Bb': ('F3', 'Bb3'), 'C': ('G3', 'C4'), 'Eb': ('Bb3', 'Eb4'), 'A': ('A3', 'E4')}[ch]
        for x, ln in plekken:
            a.n('trb', b, x, ln, p(laag), v)
            a.n('horn', b, x, ln, p(hoog), v)

    def stop(b, ch, van=8):
        """Halve maat beat met koperslagen, dan alleen een roffel op de klap die de volgende maat in slaat."""
        drums(a, 'kick', b, [(0, 127), (4, 118)], TUM, ln=2.9)
        for x, v in ((3, 116), (6, 127)):
            a.n('snare', b, x, 1.9, TAK, v); a.n('links', b, x, 2.4, OUD, v); a.n('rechts', b, x + 0.12, 2.3, PA2, v)
        for k, x in enumerate((8, 10, 12, 13, 14, 15)):
            a.n('snare', b, x, 0.9, TAK, 84 + 8 * k)
        blok(b, ch, ((0, 1.6), (4, 1.4)))
        a.n('sub', b, 0, 3, p(G3_BAS[ch].split()[0]), 118)
        a.n('sub', b, 4, 3, p(G3_BAS[ch].split()[0]), 118)

    # intro: loopje omhoog naar een klap, beat met motor, stop en roffel
    for k, x in enumerate(VRIJ):
        a.n('str', I, x, 0.8, p('D4') + k, 84 + 3 * k)
        a.n('saw', I, x, 0.8, p('D4') + k, 76 + 3 * k)
    for x in (0, 4, 8, 10, 12, 13, 15):
        a.n('timp', I, x, 0.9, p('D2'), 100 + x)
    de_maat(a, I, TAK, tum=False)
    for i in (1, 2):
        de_maat(a, I + i, TAK)
        de_bas(a, I + i, 'D2 D2 D2 D2' if i == 1 else 'Eb2 Eb2 F2 G2')
        motor(I + i, 'Dm' if i == 1 else 'Eb')
        blok(I + i, 'Dm' if i == 1 else 'Eb')
    stop(I + 3, 'A')
    # R: de riff; de tweede keer met koper ertussen
    for i in range(8):
        de_maat(a, R + i, TAK if i < 4 else PA)
        de_bas(a, R + i, ('D2 D2 F2 D2', 'D2 D2 F2 G2')[i % 2])
        seg(a, 'saw', R + i, G3_R[i % 4], 1, 104, 0, 0.8)
        motor(R + i, 'Dm')
        if i >= 4:
            blok(R + i, 'Dm', ((5, .9), (13, .9), (15, .9)) if i % 2 else ((0, 1.6), (5, .9)))
    for i, (ch, m, s2) in enumerate(G3_A):
        de_maat(a, A + i, TAK if i < 4 else PA)
        de_bas(a, A + i, G3_BAS[ch])
        motor(A + i, ch)
        seg(a, 'tpt', A + i, m, 1, 108, 0, 0.85)
        seg(a, 'horn', A + i, m, 1, 100, -12, 0.85)
        for x, nt in zip((5, 7, 8, 10, 12, 13), s2.split()):
            a.n('str', A + i, x, 0.85, p(nt), 108)
    for i in range(4):
        if i == 3:
            stop(B + i, 'A')
            continue
        de_maat(a, B + i, TAK)
        de_bas(a, B + i, 'D2 D2 Eb2 D2' if i % 2 == 0 else 'D2 D2 Ab1 Eb2')
        seg(a, 'saw', B + i, G3_B[i % 2], 1, 112, -12, 0.8)
        seg(a, 'horn', B + i, G3_B[i % 2], 1, 104, -12, 0.8)
        for x, v in ((8, 108), (10, 96), (12, 108), (13, 100), (15, 112)):
            a.n('timp', B + i, x, 0.9, p('D2') if x < 12 else p('A2'), v)
    for i, (ch, m) in enumerate(G3_C):
        if i == 7:
            stop(C + i, ch)
        else:
            de_maat(a, C + i, TAK if i < 4 else PA)
            de_bas(a, C + i, G3_BAS[ch])
            blok(C + i, ch)
            motor(C + i, ch)
        riff(C + i, m)
        if i >= 4 and i < 7:                               # tweede keer: strijkers staccato in dezelfde stoten, hoger
            for x in (0, 5, 8, 13):
                a.n('str', C + i, x, 0.9, p(G3_AK[ch][2]) + (12 if ch != 'C' else 0), 104)
    # GBA: de reese (gruis over de bas) zwijgt waar koper en riff alle kanalen vullen; de sub speelt daar gewoon door
    vol = [(I + 1, 0), (R + 6, 0)] + [(b, 12) for b in range(A, B)] + [(B, 8), (B + 1, 8), (B + 2, 8)] + [(C + 4, 8), (C + 5, 8), (C + 6, 8)]
    a.parts['reese'] = [e for e in a.parts['reese'] if (e[0] // BAR, e[0] % BAR // S) not in vol]
    for naam in ('sub', 'reese', 'saw', 'str', 'tpt', 'trb', 'horn', 'timp', 'motor'):
        fout = [(e[0] // BAR, e[0] % BAR // S) for e in a.parts[naam] if e[0] % BAR // S in (3, 6, 11, 14)]
        assert not fout, 'op de pa mag alleen de pa: %s %s' % (naam, fout[:5])
    a.strict = STRICT
    a.build(R, END, ['kick', 'snare', 'links', 'rechts', 'sub', 'saw', 'tpt', 'horn', 'trb', 'str', 'timp', 'reese', 'hat'])


# ======================================================================================================================
# 648: gevecht tegen de gang, v3 (Jordi over v2: "nee het is elke keer hetzelfde, want nu doe je het weer 1 synth de hele melodie
# laten spelen"; "je wil bijna altijd hetzelfde idee nummer maken"). Zelfde beat en tempo, ander idee: GEEN melodie, geen
# akkoordenschema, geen melodiedeel. De basriff van twee maten is het nummer. Koper, strijkers, synth, trompet en pauken roepen er
# elk hooguit drie noten tussendoor, altijd op hun eigen plek; lagen gaan aan en uit zoals bij een dj. Alleen in T spelen allen
# samen, en dan de basriff zelf. kreten() stopt het script als een instrument daarbuiten meer dan drie noten per twee maten heeft.
# ======================================================================================================================
G4_BAS = [((0, 'D2', 1.8), (2, 'D2', .9), (4, 'F2', .9), (5, 'D2', .9), (8, 'D2', 1.8), (10, 'C2', .9), (12, 'D2', 1.8)),
          ((0, 'D2', 1.8), (2, 'D2', .9), (4, 'F2', .9), (5, 'G2', .9), (8, 'Ab2', 1.8), (10, 'G2', .9), (12, 'F2', .9), (13, 'D2', .9))]
# kreet: (maat 0/1 van de riff, plek, noten); de plekken overlappen niet
G4_KREET = {'str': (0, ((7, 'A4'), (8, 'C5'), (10, 'D5'))), 'saw': (0, ((13, 'F4'), (15, 'G4'))), 'tpt': (1, ((4, 'A4'), (5, 'C5'))),
            'timp': (1, ((7, 'D2'), (9, 'D2'), (10, 'A2'))), 'koper': (1, ((12, 'D4'), (13, 'D4'), (15, 'F4')))}


def kreten(a, partijen, stukken):
    for van, tot in stukken:
        for b in range(van, tot, 2):
            for k in partijen:
                n = len({e[0] for e in a.parts[k] if b * BAR <= e[0] < (b + 2) * BAR})
                assert n <= 3, 'maat %d: %s heeft %d noten; dat wordt weer een melodie' % (b, k, n)


def gang4():
    a = Arr('vs_gang_kreten', 104, DE_SPOREN[:6] + [('reese', 39, 70, 64, 'ds'),
        ('saw', 81, 127, 96, 'ds'), ('str', 48, 88, 84, 'ds'), ('tpt', 56, 127, 36, 'ds'), ('trb', 57, 84, 40, 'ds'), ('horn', 60, 88, 72, 'ds'),
        ('timp', 46, 124, 64, 'ds'), ('tik', 121, 22, 84, 'psg')])
    I, R, D, T, P, K, END = 0, 4, 16, 20, 28, 32, 36

    def bas(b, m, tr=0, sub=True):
        for x, nt, ln in G4_BAS[m % 2]:
            if sub:
                a.n('sub', b, x, ln, p(nt) + tr, 118 if x % 4 == 0 else 106)
            a.n('reese', b, x, ln, p(nt) + tr, 118 if x % 4 == 0 else 106)

    def kreet(b, wie, tr=0, v=112):
        """Alle kreten van `wie` in de twee maten vanaf b."""
        for k in wie.split():
            m, noten = G4_KREET[k]
            for x, nt in noten:
                if k == 'koper':
                    a.n('horn', b + m, x, .9, p(nt) + tr, v)
                    if x != 13:                            # daar zijn alle kanalen bezet
                        a.n('trb', b + m, x, .9, p(nt) + tr - 5, v)
                else:
                    a.n(k, b + m, x, .9, p(nt) + (0 if k == 'timp' else tr), v)

    def halve_beat(b):
        drums(a, 'kick', b, [(0, 127), (4, 118)], TUM, ln=2.9)
        for x, v in ((3, 116), (6, 127)):
            a.n('snare', b, x, 1.9, TAK, v); a.n('links', b, x, 2.4, OUD, v); a.n('rechts', b, x + 0.12, 2.3, PA2, v)
        for k, x in enumerate((8, 10, 12, 13, 14, 15)):
            a.n('snare', b, x, 0.9, TAK, 84 + 8 * k)

    # intro: klap en basriff, koper roept meteen; stop en roffel
    for i in range(3):
        de_maat(a, I + i, TAK, tum=i > 0)
        bas(I + i, i, sub=i > 0)
    kreet(I, 'koper'); kreet(I + 1, 'timp')
    halve_beat(I + 3)
    for x in (0, 4):
        for part, nt in (('trb', 'A3'), ('horn', 'Eb4'), ('tpt', 'A4')):
            a.n(part, I + 3, x, 1.5, p(nt), 114)
        a.n('sub', I + 3, x, 2.6, p('A1'), 118)
    # R: elke vier maten een roeper erbij; in de laatste vier schuift de riff twee maten omhoog
    for i in range(12):
        tr = 3 if i in (8, 9) else 0
        de_maat(a, R + i, TAK if i % 8 < 4 else PA)
        bas(R + i, i, tr)
        if i % 2 == 0:
            kreet(R + i, 'koper str' if i < 4 else 'koper str tpt timp' if i < 8 else 'koper str saw tpt timp', tr)
    # D: tum weg, bas alleen met de klap; daarna de beat zonder bas en iedereen roept door elkaar
    for i in range(4):
        de_maat(a, D + i, TAK, tum=i >= 2)
        if i < 2:
            bas(D + i, i, sub=False)
    kreet(D + 2, 'str saw tpt timp koper')
    # T: iedereen speelt samen de basriff, twee keer; daarna de riff weer onder de kreten
    for i in range(8):
        de_maat(a, T + i, TAK if i < 4 else PA)
        bas(T + i, i, sub=i >= 4)
        if i < 4:                                          # sub alleen op de tum; op 5 en 13 (vlak na de tum) alleen de hoorn
            for x, nt, ln in G4_BAS[i % 2]:
                if x % 4 == 0:
                    a.n('sub', T + i, x, 1.4, p(nt), 118)
                for part, o in (('horn', 24),) if x in (5, 13) else (('trb', 12), ('horn', 24), ('str', 36)):
                    if (part, i, x) == ('str', 0, 0):      # het koper van de vorige maat klinkt daar nog uit
                        continue
                    a.n(part, T + i, x, min(ln, 1.2), p(nt) + o, 84 if x % 4 == 0 else 76)
        elif i % 2 == 0:
            kreet(T + i, 'str saw tpt timp koper')
    # P: alleen beat en pauken, een keer koper
    for i in range(4):
        if i == 3:
            halve_beat(P + i)
            continue
        de_maat(a, P + i, TAK)
        if i == 0:
            kreet(P, 'timp')
        if i == 2:
            for x, nt in ((0, 'D2'), (8, 'D2'), (12, 'A2')):
                a.n('timp', P + i, x, .9, p(nt), 116)
    # K: riff klimt elke maat een halve toon, blok op de eerste tel; stop en roffel
    for i in range(4):
        if i == 3:
            halve_beat(K + i)
            for x in (0, 4):
                for part, nt in (('trb', 'A3'), ('horn', 'Eb4'), ('str', 'A5')):
                    a.n(part, K + i, x, 1.5, p(nt), 114)
                a.n('sub', K + i, x, 2.6, p('A1'), 118)
            continue
        de_maat(a, K + i, TAK)
        bas(K + i, 0, i)
        for part, nt in (('trb', 'A3'), ('horn', 'D4'), ('str', 'D5')):
            a.n(part, K + i, 0, 1.4, p(nt) + i, 114)
    for b in [*range(1, 3), *range(R, D), *range(D + 2, P + 3), *range(K, K + 3)]:     # zachte motor op PSG-ruis, nooit op de pa
        for x in VRIJ:
            a.n('tik', b, x, 0.4, 90, 96 if x % 4 == 2 else 66)
    for naam in ('sub', 'reese', 'saw', 'str', 'tpt', 'trb', 'horn', 'timp'):
        fout = [(e[0] // BAR, e[0] % BAR // S) for e in a.parts[naam] if e[0] % BAR // S in (3, 6, 11, 14)]
        assert not fout, 'op de pa mag alleen de pa: %s %s' % (naam, fout[:5])
    kreten(a, ('saw', 'str', 'tpt', 'trb', 'horn', 'timp'), ((R, T), (T + 4, K)))
    a.strict = STRICT
    a.build(R, END, ['kick', 'snare', 'links', 'rechts', 'sub', 'reese', 'horn', 'trb', 'str', 'tpt', 'saw', 'timp', 'hat'])


# ======================================================================================================================
# 649: gevecht tegen de gang, v4 (Jordi over v3: "het is nog steeds erg vlak en kalm, plus het heeft geen intro"; "het is niet
# erg als een instrument wat dominanter aanwezig is, maar een nummer waar vrijwel alles bepaald wordt door 1 instrument zonder veel
# support is gewoon super chiptune en beetje saai"). Gemeten: Gen 3-gevechten openen met chromatische loopjes van 13-14 aanslagen/s
# en lopen daarna onafgebroken op 7/s; v3 haalde 1-4 en 3-5. Nu: 112 bpm, een intro zonder beat die naar de drop toewerkt, een motor
# (synthbas + twee blokgolven + ruis) die nooit stopt, akkoorden die elke maat schuiven, kopersectie driestemmig met strijkers ertegen.
# ======================================================================================================================
# akkoord: bas, (trombone, hoorn, trompet) in blok, blokgolftonen
G5_AK = {'Dm': ('D2', ('A3', 'D4', 'F4'), ('D5', 'A4', 'F4')), 'Eb': ('Eb2', ('Bb3', 'Eb4', 'G4'), ('Eb5', 'Bb4', 'G4')),
         'C': ('C2', ('G3', 'C4', 'E4'), ('C5', 'G4', 'E4')), 'A': ('A1', ('A3', 'C#4', 'G4'), ('C#5', 'A4', 'E4')),
         'Bb': ('Bb1', ('Bb3', 'D4', 'F4'), ('D5', 'Bb4', 'F4')), 'Gm': ('G1', ('G3', 'Bb3', 'D4'), ('D5', 'Bb4', 'G4')),
         'F': ('F2', ('A3', 'C4', 'F4'), ('F5', 'C5', 'A4')), 'Gb': ('Gb2', ('Bb3', 'Db4', 'Gb4'), ('Gb5', 'Db5', 'Bb4')),
         'G': ('G2', ('B3', 'D4', 'G4'), ('G5', 'D5', 'B4')), 'Ab': ('Ab2', ('C4', 'Eb4', 'Ab4'), ('Ab5', 'Eb5', 'C5'))}
# R: kopersectie driestemmig (trompet, hoorn, trombone), twee maten; strijkers antwoorden
G5_KOPER = [('A4:1 A4:1 Bb4:1 r:1 A4:2 r:1 G4:1 A4:2 r:2 C5:1 D5:2 r:1', 'F4:1 F4:1 G4:1 r:1 F4:2 r:1 E4:1 F4:2 r:2 A4:1 A4:2 r:1',
             'D4:1 D4:1 D4:1 r:1 D4:2 r:1 C4:1 r:4 F4:1 r:3'),
            ('Eb5:2 D5:1 r:1 Bb4:2 r:2 G4:1 r:15', 'Bb4:2 Bb4:1 r:1 G4:2 r:2 Eb4:1 r:15', 'G4:2 F4:1 r:1 Eb4:2 r:2 Bb3:1 r:15')]
G5_STR = ['r:16', 'r:9 D6:1 C6:1 r:1 Bb5:1 A5:1 r:1 G5:1']
# A: lange spannende lijn van strijkers en synth (octaaf), koper stoot in de gaten
G5_A = [('Gm', 'D5:4 G5:3 r:1 Bb5:5 A5:2 r:1'), ('Eb', 'G5:4 Bb5:3 r:1 Eb6:4 D6:1 Bb5:2 r:1'),
        ('Bb', 'D6:4 Bb5:3 r:1 F5:5 G5:2 r:1'), ('A', 'A5:4 C#6:3 r:1 E6:4 C#6:1 A5:2 r:1'),
        ('Gm', 'Bb5:4 A5:3 r:1 G5:5 A5:2 r:1'), ('Eb', 'Bb5:4 G5:3 r:1 Eb5:4 F5:1 G5:2 r:1'),
        ('C', 'E5:4 G5:3 r:1 C6:5 Bb5:2 r:1'), ('A', 'A5:4 C#6:3 r:1 E6:7 r:1')]


def gang5(duister=False):
    AK, KOPER, LIJN, LOOP = (G6_AK, G6_KOPER, G6_A, G6_STR) if duister else (G5_AK, G5_KOPER, G5_A, G5_STR[1])
    ak = lambda ch: G6_NAAR.get(ch, ch) if duister else ch
    a = Arr('vs_gang_duister' if duister else 'vs_gang_aanval', 112, DE_SPOREN[:5] + [('sub', 38, 74, 64, 'ds'), ('reese', 39, 52, 64, 'ds'),
        ('koor', 52, 62, 92, 'ds') if duister else ('saw', 81, 66, 92, 'ds'), ('str', 48, 74, 80, 'ds'), ('tpt', 56, 98, 48, 'ds'), ('trb', 57, 68, 36, 'ds'), ('horn', 60, 70, 72, 'ds'),
        ('timp', 46, 124, 64, 'ds'), ('blok1', 80, 22, 44, 'psg'), ('blok2', 4, 26, 88, 'psg'), ('tik', 121, 20, 84, 'psg')])
    I, R, A, B, C, END = 0, 4, 12, 20, 24, 32

    def motor(b, ch, plekken=VRIJ, v=0, bas=True):
        """Loopt altijd door: synthbas galoppeert met octaven, blokgolven tegen elkaar in, zachte ruis."""
        g, _, t = AK[ak(ch)]
        t = [p(x) for x in t]
        for k, x in enumerate(plekken):
            if bas:
                a.n('reese', b, x, 0.8, p(g) + (12 if x in (2, 7, 10, 15) else 0), 116 if x % 4 == 0 else 98)
            a.n('blok1', b, x, 0.7, t[(0, 1, 2, 1)[k % 4]] + (0 if duister else 12), 104 + v if x % 4 == 0 else 86 + v)
            a.n('blok2', b, x, 0.7, t[(2, 0, 1, 0)[k % 4]] - (12 if duister else 0), 104 + v if x % 4 == 0 else 86 + v)
            a.n('tik', b, x, 0.4, 90, 96 if x % 4 == 2 else 66)
        if bas:
            for x in (0, 4, 8, 12):
                a.n('sub', b, x, 1.6, p(g), 118)

    def stoot(b, ch, plekken, v=112, wie=('trb', 'horn', 'tpt')):
        for part, nt in zip(('trb', 'horn', 'tpt'), AK[ak(ch)][1]):
            for x, ln in plekken:
                if part in wie:
                    a.n(part, b, x, ln, p(nt), v)

    # ---- intro: geen beat. Klap van het hele ensemble en loopjes die tegen elkaar in vallen en klimmen, hoger, samen, stilte, drop
    for i, ch in ((0, 'Dm'), (1, 'Eb')):
        stoot(I + i, ch, ((0, 3), (6, 1), (12, 1), (14, 1)), 118)
        a.n('timp', I + i, 0, 3, p('D2') + i, 124)
        for x in (6, 8, 10, 11, 12, 13, 14, 15):
            a.n('timp', I + i, x, 0.9, p('D2') + i, 92 + 2 * x)
        for x in (0, 6, 12):
            a.n('sub', I + i, x, 2.4, p('D2') + i, 120)
        op = i == 1
        for k in range(32):                                # golven van acht 32sten, per golf een toon lager (maat 1) of hoger (maat 2)
            x, g, w = k / 2, k // 8, k % 8
            basis = p('D6') + (2 * g if op else -2 * g) - w
            a.n('str', I + i, x, 0.42, basis, 118 if w == 0 else 98)
            a.n('blok1', I + i, x, 0.42, basis, 110 if w == 0 else 92)
            a.n('blok2', I + i, x, 0.42, p('D5') + (2 * g if op else -2 * g) + w, 110 if w == 0 else 92)
    for x, ch in ((0, 'Dm'), (3, 'Dm'), (6, 'Eb'), (8, 'F'), (11, 'F'), (14, 'Gb')):      # 3+3+2: het ritme van de beat, door iedereen
        stoot(I + 2, ch, ((x, 1.4),), 116)
        a.n('str', I + 2, x, 1.4, p(AK[ak(ch)][1][2]) + 12, 118)
        a.n('timp', I + 2, x, 1.4, p('D2'), 122)
        a.n('sub', I + 2, x, 1.4, p(AK[ak(ch)][0]), 120)
    for x in (1, 2, 4, 5, 7, 9, 10, 12, 13, 15):
        a.n('blok1', I + 2, x, 0.7, p('D5') + x // 2, 96); a.n('blok2', I + 2, x, 0.7, p('A4') + x // 2, 96)
    for k in range(26):                                    # roffel en klim in 32sten, dan drie zestienden stil
        a.n('snare', I + 3, k / 2, 0.45, TAK, 60 + 2 * k)
        a.n('str', I + 3, k / 2, 0.42, p('A4') + k // 2 + (1 if k % 2 else 0), 92 + k)
        a.n('blok1', I + 3, k / 2, 0.42, p('A5') + k // 2, 90 + k // 2)
        a.n('blok2', I + 3, k / 2, 0.42, p('E5') + k // 2, 90 + k // 2)
    stoot(I + 3, 'A', ((0, 4), (8, 4.5)), 114)
    for x in (0, 4, 8, 10, 12):
        a.n('timp', I + 3, x, 1.2, p('A1'), 104 + x)

    if duister:                                            # koor in tritonus, alleen waar er kanalen vrij zijn: de dreiging
        for b, tonen, ln in ((B, 'D4 F4', 15), (B + 1, 'D4 Ab4', 15)):
            for t in tonen.split():
                a.n('koor', b, 0, ln, p(t), 112)

    # ---- R: kopersectie roept in blok, strijkers en synth rennen omlaag terug; tweede keer hoger slot
    for i, ch in enumerate(('Dm', 'Eb', 'Dm', 'C', 'Dm', 'Eb', 'Bm' if duister else 'F', 'A')):
        de_maat(a, R + i, TAK if i < 4 else PA)
        m = i % 2
        motor(R + i, ch)
        if i == 7:
            stoot(R + i, ch, ((0, 1.6), (4, 1.6), (8, .9)), 116)
        else:
            tr = -3 if i == 3 or (duister and i == 6) else 0
            for part, tx in zip(('tpt', 'horn', 'trb'), KOPER[m]):
                seg(a, part, R + i, tx.replace('r:15', 'r:7'), 1, 112, tr, 0.85)
        if m:
            tx, tr = LOOP if i < 7 or duister else LOOP.replace('C6', 'C#6'), -3 if i == 3 else 0
            seg(a, 'str', R + i, tx, 1, 114, tr, 0.85)
            seg(a, 'trb' if duister else 'saw', R + i, tx.replace('G5:1', 'r:1').replace('Gb4:1', 'r:1'), 1, 104, tr - 12, 0.85)
    # ---- A: strijkers en synth samen in octaven, koper stoot ertegenin, elke maat een ander akkoord
    for i, (ch, tx) in enumerate(LIJN):
        de_maat(a, A + i, TAK if i < 4 else PA)
        motor(A + i, ch)
        seg(a, 'str', A + i, tx, 1, 114, 0, 0.9)
        g, blok, _ = AK[ak(ch)]                             # eigen tegenlijn van hoorn en trombone waar de strijkers aanhouden
        h = [p(q) for q in blok]
        for x, k, o, ln in ((2, 1, 0, .9), (5, 2, 0, 1.4), (7, 1, 0, .9), (10, 0, 12, 1.4), (12, 2, 0, .9), (15, 1, 0, .9)):
            a.n('horn', A + i, x, ln, h[k] + o, 116)
            a.n('trb', A + i, x, ln, h[k - 1] - (12 if k == 0 else 0), 108)
    # ---- B: dreiging: tum weg, bas en pauken laag, klim naar de climax
    for i, ch in enumerate(('Dm', 'Dm', 'Eb', 'A')):
        de_maat(a, B + i, TAK, tum=i >= 2)
        motor(B + i, ch, v=-10 + 8 * i, bas=i > 0)
        for x in (0, 1, 2, 5, 8, 9, 10, 13) if i < 2 else (1, 2, 9, 10):
            a.n('timp', B + i, x, 0.9, p(AK[ak(ch)][0]) + (0 if i < 3 else 12), 100 + 4 * i + (10 if x in (0, 8) else 0))
        seg(a, 'trb', B + i, 'D3:4 Eb3:1 r:3 D3:4 Ab3:1 r:3', 1, 114, (0, 0, 1, 7)[i], 0.9)
        if i:
            seg(a, 'horn', B + i, 'D3:4 Eb3:1 r:3 D3:4 Ab3:1 r:3', 1, 110, (0, 12, 13, 19)[i], 0.9)
        if i >= 2:
            for k, x in enumerate(VRIJ):
                a.n('str', B + i, x, 0.8, p('A4') + 6 * (i - 2) + k // 2, 96 + 2 * k)
    # ---- C: climax: akkoorden klimmen elke maat, koper hamert het motief, strijkers en synth vullen elk gat
    for i, ch in enumerate(('Dm', 'Eb', 'F', 'Gb', 'G', 'Ab', 'A')):
        de_maat(a, C + i, PA if i % 2 else TAK)
        motor(C + i, ch, v=8)
        stoot(C + i, ch, ((0, .9), (1, .9), (2, .9), (4, 1.6), (8, .9), (9, .9), (10, .9), (12, .9)), 116)
        t = [p(x) for x in AK[ak(ch)][2]]
        for x, k, o in ((5, 1, 12), (7, 0, 12), (13, 2, 12), (15, 1, 12)):
            a.n('str', C + i, x, 0.9, t[k] + o, 116)
    # slotmaat = het loopje uit de intro, terug naar R
    b = C + 7
    stoot(b, 'A', ((0, 3), (6, 1), (12, 1)), 118, ('horn', 'tpt'))
    for x in (0, 6, 12):
        a.n('sub', b, x, 2.4, p('A1'), 120)
    for k in range(28):
        a.n('snare', b, k / 2, 0.45, TAK, 56 + 2 * k)
        w, g = k % 8, k // 8
        a.n('str', b, k / 2, 0.42, p('A5') + 2 * g - w, 118 if w == 0 else 98)
        a.n('blok1', b, k / 2, 0.42, p('A5') + 2 * g - w, 110 if w == 0 else 92)
        a.n('blok2', b, k / 2, 0.42, p('A4') + 2 * g + w, 110 if w == 0 else 92)
    for naam in ('sub', 'reese', 'koor' if duister else 'saw', 'str', 'tpt', 'trb', 'horn', 'timp', 'blok1', 'blok2', 'tik'):
        fout = [(e[0] // BAR, e[0] % BAR // S) for e in a.parts[naam] if R * BAR <= e[0] < (C + 7) * BAR and e[0] % BAR // S in (3, 6, 11, 14)]
        assert not fout, 'op de pa mag alleen de pa: %s %s' % (naam, fout[:5])
    a.strict = STRICT
    a.build(R, END, ['kick', 'snare', 'links', 'rechts', 'sub', 'reese', 'tpt', 'str', 'horn', 'trb', 'koor' if duister else 'saw', 'timp', 'hat'])


# ======================================================================================================================
# 651: v5 = v4 donkerder (Jordi: "deze battle gang begint zeker ergens op te lijken, het begin ritme vind ik sterk, net als de reprise
# rond 50 sec, maar hij mag nog wat wat meer evil in zijn geheel. Opbouw nummer is goed"). Alle ritmes en de opbouw gelijk aan v4;
# anders zijn alleen de tonen: mineur in plaats van majeur, schuivend met halve tonen, tritonus en kleine secunde, blokgolven en
# strijkers lager, lage trombone in plaats van synth, koor in tritonus in de dreiging. Meten: duister_studie.py.
# ======================================================================================================================
G6_NAAR = {'Eb': 'Ebm', 'F': 'Fm', 'Gb': 'F#m', 'G': 'Gm', 'Ab': 'G#m', 'C': 'Cm', 'A': 'A7b9'}
G6_AK = {'Dm': ('D2', ('A3', 'D4', 'F4'), ('D5', 'A4', 'F4')), 'Ebm': ('Eb2', ('Bb3', 'Eb4', 'Gb4'), ('Eb5', 'Bb4', 'Gb4')),
         'Cm': ('C2', ('G3', 'C4', 'Eb4'), ('C5', 'G4', 'Eb4')), 'A7b9': ('A1', ('Bb3', 'C#4', 'G4'), ('C#5', 'Bb4', 'E4')),
         'Gm': ('G1', ('G3', 'Bb3', 'D4'), ('D5', 'Bb4', 'G4')), 'Bm': ('B1', ('F#3', 'B3', 'D4'), ('D5', 'B4', 'F#4')),
         'Fm': ('F2', ('Ab3', 'C4', 'F4'), ('F5', 'C5', 'Ab4')), 'F#m': ('F#2', ('A3', 'C#4', 'F#4'), ('F#5', 'C#5', 'A4')),
         'G#m': ('Ab2', ('B3', 'Eb4', 'Ab4'), ('Ab5', 'Eb5', 'B4'))}
# zelfde ritme als G5_KOPER; de drie stemmen schuiven als mineurakkoord met halve tonen
G6_KOPER = [('A4:1 A4:1 Bb4:1 r:1 A4:2 r:1 Ab4:1 A4:2 r:2 C5:1 Db5:2 r:1', 'F4:1 F4:1 Gb4:1 r:1 F4:2 r:1 E4:1 F4:2 r:2 Ab4:1 Ab4:2 r:1',
             'D4:1 D4:1 Eb4:1 r:1 D4:2 r:1 C#4:1 r:4 F4:1 r:3'),
            ('Eb5:2 Db5:1 r:1 Bb4:2 r:2 Gb4:1 r:15', 'Bb4:2 Bb4:1 r:1 Gb4:2 r:2 Eb4:1 r:15', 'Gb4:2 F4:1 r:1 Eb4:2 r:2 Bb3:1 r:15')]
G6_STR = 'r:9 Eb5:1 Db5:1 r:1 B4:1 Bb4:1 r:1 Gb4:1'
G6_A = [('Gm', 'D5:4 G5:3 r:1 Bb5:5 Ab5:2 r:1'), ('Eb', 'Gb5:4 Bb5:3 r:1 Gb5:4 F5:1 Eb5:2 r:1'),
        ('Gm', 'D5:4 C#5:3 r:1 D5:5 Bb4:2 r:1'), ('A', 'A4:4 C#5:3 r:1 E5:4 F5:1 G5:2 r:1'),
        ('Gm', 'Bb5:4 Ab5:3 r:1 G5:5 D5:2 r:1'), ('Eb', 'Bb5:4 Gb5:3 r:1 Eb5:4 F5:1 Gb5:2 r:1'),
        ('Bm', 'F#5:4 D5:3 r:1 B5:5 A#5:2 r:1'), ('A', 'A5:4 Bb5:3 r:1 C#6:7 r:1')]


def gang6():
    gang5(duister=True)


# ======================================================================================================================
# 652: v6 (Jordi over v5: intro "nog 1 loop erbij"; hoofdmelodie "best ok de eerste 2 seconden, maar daarna zakt die telkens een beetje
# in en klinkt het tempo wat gek"; "vanaf 26 sec is er weer een hoge toon die te lang een melodie wil spelen met wat gekke hele korte
# hoorns"; koor "wel weer geinig"; hoogtepunt vanaf 48 s "wordt te vroeg afgekapt"; call and response "gaat uiteindelijk ook te weinig
# echt een richting op"). Tonen en beat van v5. Nieuw: derde introloop, melodie met hetzelfde ritme in elke maat en een klim naar de
# vierde, laag koperthema in plaats van de hoge lijn, opbouw van vier maten, eigen climax, call and response die steeds korter wordt.
# ======================================================================================================================
G7_AK = {**G6_AK, 'Em': ('E2', ('B3', 'E4', 'G4'), ('E5', 'B4', 'G4')),
         'A7b9': ('A1', ('Bb3', 'C#4', 'G4'), ('C#5', 'G4', 'E4'))}
G7_KOP = 'A4:1 A4:1 Bb4:1 r:1 A4:2 r:1 Ab4:1 A4:2 r:2 C5:1 Db5:2 r:1'             # de eerste twee seconden: niet wijzigen
G7_KLIM = 'G4:1 G4:1 Ab4:1 r:1 G4:1 Bb4:1 r:1 Bb4:1 A4:1 Bb4:1 C#5:1 r:1 C#5:1 E5:1 r:1 E5:1'
G7_R = [('Dm', G7_KOP, 0), ('Ebm', G7_KOP, 1), ('Dm', G7_KOP, 0), ('A7b9', G7_KLIM, 0),
        ('Dm', G7_KOP, 0), ('Fm', G7_KOP, 3), ('F#m', G7_KOP, 4), ('A7b9', G7_KLIM, 0)]
G7_LAAG = [('Gm', 'G3:4 Ab3:3 r:1 Bb3:5 A3:2 r:1'), ('Ebm', 'Bb3:4 A3:3 r:1 Gb3:5 F3:2 r:1'),
           ('Gm', 'G3:4 Bb3:3 r:1 D4:5 C#4:2 r:1'), ('A7b9', 'C#4:4 D4:3 r:1 E4:4 D4:1 C#4:2 r:1')]
G7_TOP = 'A4:2 D5:2 F5:3 r:1 E5:2 D5:2 C#5:1 D5:2 r:1'                             # climax: breed, komt nergens anders voor
G7_K = [('Dm', G7_TOP, 0), ('Ebm', G7_TOP, 1), ('Fm', G7_TOP, 3), ('A7b9', G7_KLIM, 0),
        ('Dm', G7_TOP, 0), ('Fm', G7_TOP, 3), ('F#m', G7_TOP, 4), ('A7b9', G7_KLIM, 3)]


def gang7(herhaal=False, slag=False, finale=False):
    LIJN_R, LIJN_K = (G8_R, G8_K) if herhaal else (G7_R, G7_K)
    a = Arr('vs_gang_finale' if finale else 'vs_gang_drums' if slag else 'vs_gang_herhaal' if herhaal else 'vs_gang_climax', 112, DE_SPOREN[:5] + [('sub', 38, 74, 64, 'ds'), ('reese', 39, 52, 64, 'ds'),
        ('koor', 52, 62, 92, 'ds'), ('str', 48, 74, 80, 'ds'), ('tpt', 56, 98, 48, 'ds'), ('trb', 57, 72, 36, 'ds'), ('horn', 60, 70, 72, 'ds'),
        ('timp', 46, 124, 64, 'ds'), ('blok1', 80, 22, 44, 'psg'), ('blok2', 4, 26, 88, 'psg'), ('tik', 121, 20, 84, 'psg')])
    I, R, A, B, K, C, END = 0, 5, 13, 17, 23, 31, 36
    AK = G7_AK

    def motor(b, ch, v=0, bas=True):
        g, _, t = AK[ch]
        t = [p(x) for x in t]
        for k, x in enumerate(VRIJ):
            if bas:
                a.n('reese', b, x, 0.8, p(g) + (12 if x in (2, 7, 10, 15) else 0), 116 if x % 4 == 0 else 98)
            a.n('blok1', b, x, 0.7, t[(0, 1, 2, 1)[k % 4]], (104 if x % 4 == 0 else 86) + v)
            a.n('blok2', b, x, 0.7, t[(2, 0, 1, 0)[k % 4]] - 12, (104 if x % 4 == 0 else 86) + v)
            a.n('tik', b, x, 0.4, 90, 96 if x % 4 == 2 else 66)
        if bas:
            for x in (0, 4, 8, 12):
                a.n('sub', b, x, 1.6, p(g), 118)

    def stoot(b, ch, plekken, v=112, wie=('trb', 'horn', 'tpt')):
        for part, nt in zip(('trb', 'horn', 'tpt'), AK[ch][1]):
            for x, ln in plekken:
                if part in wie:
                    a.n(part, b, x, ln, p(nt), v)

    def onder(n, ch):
        """Twee stemmen onder toon n: akkoordtonen als n in het akkoord zit, anders schuift er een mineurakkoord mee."""
        pcs = {p(x) % 12 for x in AK[ch][1]}
        if n % 12 not in pcs:
            return n - 4, n - 7
        u = [n - d for d in range(3, 12) if (n - d) % 12 in pcs]
        return u[0], u[1] if len(u) > 1 else u[0] - 5

    def blok(b, ch, tx, tr, stemmen, v=112, zonder=()):
        """Een melodie in blok: stemmen = [(partij, 0 bovenstem / 1 / 2, verschuiving)]; zonder = (partij, plek) die niet past."""
        pos = 0.0
        for tok in tx.split():
            nm, d = tok.split(':')
            d = float(d)
            if nm != 'r':
                n = p(nm) + tr
                st = (n,) + tuple(onder(n, ch))
                for part, k, o in stemmen:
                    if (part, pos) not in zonder:
                        a.n(part, b, pos, d * 0.85, st[k] + o, v + (5 if pos % 4 == 0 else 0))
            pos += d

    def loopje(b, basis, op, onderaan, v=0):
        """Een maat golven van acht 32sten; blokgolf 2 beweegt ertegenin."""
        for k in range(32):
            x, g, w = k / 2, k // 8, k % 8
            n = basis + (2 * g if op else -2 * g) - w
            a.n('str', b, x, 0.42, n, 118 if w == 0 else 98)
            a.n('blok1', b, x, 0.42, n, 110 if w == 0 else 92)
            a.n('blok2', b, x, 0.42, onderaan + (2 * g if op else -2 * g) + w, 110 if w == 0 else 92)

    # ---- intro: drie loops (omlaag, omhoog, omlaag), elke een halve toon hoger; daarna 3+3+2 samen, roffel, stilte
    for i, ch in enumerate(('Dm', 'Ebm', 'Em')):
        stoot(I + i, ch, ((0, 3), (6, 1), (12, 1), (14, 1)), 118)
        a.n('timp', I + i, 0, 3, p('D2') + i, 124)
        for x in (6, 8, 10, 11, 12, 13, 14, 15):
            a.n('timp', I + i, x, 0.9, p('D2') + i, 92 + 2 * x)
        for x in (0, 6, 12):
            a.n('sub', I + i, x, 2.4, p('D2') + i, 120)
        loopje(I + i, p('D6') + (2 if i == 2 else 0), i == 1, p('D5') + (2 if i == 2 else 0))
    for x, ch in ((0, 'Dm'), (3, 'Dm'), (6, 'Ebm'), (8, 'Fm'), (11, 'Fm'), (14, 'F#m')):
        stoot(I + 3, ch, ((x, 1.4),), 116)
        a.n('str', I + 3, x, 1.4, p(AK[ch][1][2]) + 12, 118)
        a.n('timp', I + 3, x, 1.4, p('D2'), 122)
        a.n('sub', I + 3, x, 1.4, p(AK[ch][0]), 120)
    for x in (1, 2, 4, 5, 7, 9, 10, 12, 13, 15):
        a.n('blok1', I + 3, x, 0.7, p('D5') + x // 2, 96); a.n('blok2', I + 3, x, 0.7, p('A4') + x // 2, 96)
    for k in range(26):
        a.n('snare', I + 4, k / 2, 0.45, TAK, 60 + 2 * k)
        a.n('str', I + 4, k / 2, 0.42, p('A4') + k // 2 + (1 if k % 2 else 0), 92 + k)
        a.n('blok1', I + 4, k / 2, 0.42, p('A5') + k // 2, 90 + k // 2)
        a.n('blok2', I + 4, k / 2, 0.42, p('E5') + k // 2, 90 + k // 2)
    stoot(I + 4, 'A7b9', ((0, 4), (8, 4.5)), 114)
    for x in (0, 4, 8, 10, 12):
        a.n('timp', I + 4, x, 1.2, p('A1'), 104 + x)

    # ---- R: elke maat hetzelfde drijvende ritme, om de vier maten een klim in zestienden; strijkers prikken laag in de gaten
    for i, (ch, tx, tr) in enumerate(LIJN_R):
        de_maat(a, R + i, TAK if i < 4 else PA)
        motor(R + i, ch)
        klim = tx is G7_KLIM
        blok(R + i, ch, tx, tr, [('tpt', 0, 0), ('horn', 1, 0), ('trb', 2, 0)], 112, {('trb', x) for x in (5, 8, 9, 10, 13, 15)})
        if not klim:
            t = [p(x) for x in AK[ch][1]]
            for x, k in ((5, 2), (10, 1), (15, 2)):
                a.n('str', R + i, x, 0.9, t[k] + 12, 112)
    # ---- A: laag koperthema in octaven, strijkers jagen er staccato boven
    for i, (ch, roep, antw, tr) in enumerate(G8_LAAG if herhaal else ()):      # v7: de hoofdmelodie zelf, laag, verdeeld in vraag en antwoord
        de_maat(a, A + i, TAK if i < 3 else PA)
        motor(A + i, ch, v=3 * i)
        blok(A + i, ch, roep, tr, [('trb', 0, -12), ('horn', 0, 0)], 114,
             {('trb', x) for x in ((), (), (8, 12, 13), (4, 5, 7, 8, 12, 13, 15))[i]} | ({('horn', 15)} if i == 3 else set()))
        blok(A + i, ch, antw, tr, [('str', 0, 12), ('tpt', 1, 12)][:2 if i < 2 else 1], 110 + 2 * i)
    for i, (ch, tx) in enumerate(() if herhaal else G7_LAAG):
        de_maat(a, A + i, TAK)
        motor(A + i, ch)
        seg(a, 'trb', A + i, tx.replace('D4:1 C#4:2 r:1', 'r:4') if i == 3 else tx, 1, 116, 0, 0.92)
        seg(a, 'horn', A + i, tx, 1, 112, 12 if i < 2 else 0, 0.92)
        t = [p(x) for x in AK[ch][1]]
        for k, x in enumerate((1, 2, 5, 7, 9, 10, 12, 15)):
            a.n('str', A + i, x, 0.8, t[(1, 2, 1, 2, 1, 2, 0, 1)[k]] + 12, 106 if x % 4 else 112)
    # ---- B: koor en laag koper (twee maten, tum weg), dan vier maten opbouw die niet afbreekt
    for i, ch in enumerate(('Dm', 'Dm', 'Ebm', 'Fm', 'F#m', 'A7b9')):
        de_maat(a, B + i, TAK if i < 4 else PA, tum=i >= 2)
        motor(B + i, ch, v=-10 + 4 * i, bas=i > 0)
        for x in (0, 1, 2, 5, 8, 9, 10, 13) if i < 2 else (1, 2, 9, 10):
            a.n('timp', B + i, x, 0.9, p(AK[ch][0]) + (12 if i == 5 else 0), 100 + 3 * i + (10 if x in (0, 8) else 0))
        tr = (0, 0, 1, 3, 4, 7)[i]
        seg(a, 'trb', B + i, 'D3:4 Eb3:1 r:3 D3:4 Ab3:1 r:3', 1, 114, tr, 0.9)
        if i:
            seg(a, 'horn', B + i, 'D3:4 Eb3:1 r:3 D3:4 Ab3:1 r:3', 1, 110, tr + (12 if i > 1 else 0), 0.9)
        if i >= 2:
            for k, x in enumerate(VRIJ):
                a.n('str', B + i, x, 0.8, p('F4') + 5 * (i - 2) + k // 2, 94 + 3 * (i - 2) + k)
        else:
            for t in ('D4', 'F4' if i == 0 else 'Ab4'):
                a.n('koor', B + i, 0, 15, p(t), 112)
    # ---- K: climax: eigen brede melodie in blok door strijkers, trompet en hoorn, elke maat hoger
    for i, (ch, tx, tr) in enumerate(LIJN_K if slag else ()):
        gang9_climax(a, K + i, i, ch, tr, motor, stoot, blok)
    if finale:
        gang10_climax(a, K, motor, stoot, blok)
    for i, (ch, tx, tr) in enumerate(() if slag or finale else LIJN_K):
        de_maat(a, K + i, PA if i % 2 else TAK)
        motor(K + i, ch, v=10)
        blok(K + i, ch, tx, tr, [('str', 0, 0), ('tpt', 1, 0), ('horn', 0, -12)], 116,
             {('horn', 13), *((('horn', 5), ('horn', 8)) if tx is G7_KLIM else (('horn', 0),) if i == 4 else ())})
        if tx is G7_TOP:
            for x in (5, 7, 15):
                a.n('trb', K + i, x, 0.9, p(AK[ch][1][0]), 112)
    # ---- C: call and response die steeds korter op elkaar komt: halve maat, halve maat hoger, per tel, samen, loopje
    for i, ch in enumerate(('Dm', 'Fm', 'F#m', 'A7b9')):
        de_maat(a, C + i, TAK if i % 2 else PA)
        motor(C + i, ch, v=10)
        t = [p(x) for x in AK[ch][1]]
        roep, antw = (((0, 1, 2, 4), (8, 9, 10, 12)), ((0, 1, 2, 4), (8, 9, 10, 12)), ((0, 1, 8, 9), (4, 5, 12, 13)),
                      ((0, 1, 2, 4, 5, 8, 9, 10, 12, 13), (7, 15)))[i]
        stoot(C + i, ch, [(x, .9) for x in roep], 112 + 2 * i, ('tpt',))
        stoot(C + i, ch, [(x, .9) for x in roep if i < 3 or x not in (5, 8, 13)], 112 + 2 * i, ('horn',))
        if i < 3:
            stoot(C + i, ch, [(x, .9) for x in roep if (i, x) != (0, 0)], 112 + 2 * i, ('trb',))
        else:                                              # samen: strijkers klimmen boven het koper naar het loopje toe
            for k, x in enumerate(roep):
                a.n('str', C + i, x, 0.9, p('G5') + k, 108 + k)
        for k, x in enumerate(antw):
            a.n('str', C + i, x, 0.9, t[(0, 1, 2, 0)[k % 4]] + (24 if k % 4 == 3 else 12) if i < 3 else p('E6'), 114)
            a.n('horn', C + i, x, 0.9, t[(0, 1, 2, 2)[k % 4]], 108)
    b = C + 4
    stoot(b, 'A7b9', ((0, 3), (6, 1), (12, 1)), 118, ('tpt',))
    stoot(b, 'A7b9', ((6, 1), (12, 1)), 118, ('horn',))
    for x in (0, 6, 12):
        a.n('sub', b, x, 2.4, p('A1'), 120)
    for k in range(28):
        a.n('snare', b, k / 2, 0.45, TAK, 56 + 2 * k)
        w, g = k % 8, k // 8
        a.n('str', b, k / 2, 0.42, p('A5') + 2 * g - w, 118 if w == 0 else 98)
        a.n('blok1', b, k / 2, 0.42, p('A5') + 2 * g - w, 110 if w == 0 else 92)
        a.n('blok2', b, k / 2, 0.42, p('A4') + 2 * g + w, 110 if w == 0 else 92)
    for naam in ('sub', 'reese', 'koor', 'str', 'tpt', 'trb', 'horn', 'timp', 'blok1', 'blok2', 'tik'):
        fout = [(e[0] // BAR, e[0] % BAR // S) for e in a.parts[naam] if R * BAR <= e[0] < b * BAR and e[0] % BAR // S in (3, 6, 11, 14)]
        assert not fout, 'op de pa mag alleen de pa: %s %s' % (naam, fout[:5])
    a.strict = STRICT
    a.build(R, END, ['kick', 'snare', 'links', 'rechts', 'sub', 'reese', 'tpt', 'str', 'horn', 'trb', 'koor', 'timp', 'hat'])


# 653: v7 = v6, maar elke toonhoogte van de hoofdmelodie en de climax klinkt twee keer voor hij verschuift (Jordi over v6: "de melodie
# verandert te snel van octaaf, die mag telkens 1 keer dezelfde toonhoogte herhalen").
# 0:28-0:36 is nieuw (Jordi: "nog niet helemaal tevreden met het stuk tussen 28 en 36 sec"): geen los thema meer maar de hoofdmelodie.
G8_TRAP = (('Dm', 0), ('Dm', 0), ('Ebm', 1), ('Ebm', 1), ('Fm', 3), ('Fm', 3), ('F#m', 4), ('F#m', 4))
G8_R = [(ch, G7_KOP, tr) for ch, tr in G8_TRAP]
G8_K = [(ch, G7_TOP, tr) for ch, tr in G8_TRAP]

KOP_1, KOP_2 = 'A4:1 A4:1 Bb4:1 r:1 A4:2 r:1 Ab4:1 r:8', 'r:8 A4:2 r:2 C5:1 Db5:2 r:1'      # eerste en tweede helft van G7_KOP
G8_LAAG = [('Gm', KOP_1, KOP_2, -7), ('Gm', KOP_1, KOP_2, -7), ('G#m', G7_KOP, KOP_2, -6), ('A7b9', G7_KLIM, G7_KLIM, -12)]


def gang8():
    gang7(herhaal=True)


# 654: v8 = v7 met een andere climax (Jordi over v7: "de climax is nu een beetje saaitjes en is nu alleen niks anders dan een
# toonverhoging, dat mag wat meer met drums enzo spelen als een echte reggaeton climax"; "verder is die goed"). De rest is noot voor noot v7.
# Twee keer vier maten: melodie voluit | halve melodie, timbales antwoorden | melodie voluit | alles weg behalve de beat, roffel -> drop.
K_HALF = 'A4:2 D5:2 F5:3 r:9'


def gang9_climax(a, b, i, ch, tr, motor, stoot, blok):
    deel, fase = i // 4, i % 4
    def tim(plekken, v=112):
        for x, t in plekken:                               # op of vlak na de tum op het zachtere spoor 'hat': samen met de tum loopt links anders vol
            rechts = x % 4 <= 1.5
            a.n('hat' if rechts else 'kick', b, x, 0.45 if x % 1 or rechts else 0.9, TIM_H if t == 'h' else TIM_L, 122 if rechts else v)
    de_maat(a, b, PA if fase in (0, 2) else TAK, tum=fase != 3)
    if fase in (0, 2):                                     # voluit: melodie in blok, open hihat na de tel
        motor(b, ch, v=10)
        blok(b, ch, G7_TOP, tr, [('str', 0, 0), ('tpt', 1, 0), ('horn', 0, -12)], 116, {('horn', 13), ('horn', 12), ('horn', 0)})
        if fase == 0:
            a.n('links', b, 0, 6, CRASH, 100)
        tim([(7, 'h'), (15, 'l')] if fase == 0 else [(5, 'h'), (7, 'l'), (13, 'h'), (15, 'l')], 100)
    elif fase == 1:                                        # halve melodie; timbales antwoorden, koper prikt mee
        motor(b, ch, v=4)
        for part in ('blok1', 'blok2', 'tik'):             # onder de timbales zwijgen de blokgolven
            a.parts[part] = [e for e in a.parts[part] if not (e[0] // BAR == b and e[0] % BAR >= 8 * S)]
        blok(b, ch, K_HALF, tr, [('str', 0, 0), ('tpt', 1, 0), ('horn', 0, -12)], 116, {('horn', 0)})
        tim(((8, 'h'), (9, 'h'), (10, 'l'), (12, 'h'), (12.5, 'h'), (13, 'l'), (15, 'l'), (15.5, 'l')) if deel == 0 else
            ((8, 'h'), (8.5, 'h'), (9, 'l'), (9.5, 'l'), (10, 'h'), (12, 'h'), (12.5, 'l'), (13, 'h'), (13.5, 'l'), (15, 'h'), (15.5, 'l')), 98)
        stoot(b, ch, ((8, 0.9), (12, 0.9)), 100, ('tpt',))
    else:                                                  # alles weg: een klap, kale beat met timbales, dan de roffel
        for x in (0, 4):
            a.n('kick', b, x, 2.9, TUM, 127)
            a.n('sub', b, x, 2.4, p(G7_AK[ch][0]), 122)
        stoot(b, ch, ((0, 1.5),), 120)
        tim(((2, 'h'), (5, 'h'), (7, 'l')) if deel == 0 else ((1, 'h'), (2, 'h'), (5, 'h'), (5.5, 'l'), (7, 'l'), (7.5, 'l')), 98)
        if deel == 0:                                      # roffel: 16en, dan 32sten, een gat vlak voor de drop
            rol = [8, 9, 10] + [k / 2 for k in range(24, 28)] + [15]
        else:                                              # tweede keer langer en zonder gat: hij valt in de call and response
            rol = [k / 2 for k in range(16, 32) if k / 2 not in (11, 14)]
        for x in (8, 10, 12) if deel == 0 else (8, 10, 12, 13):
            a.n('sub', b, x, 1.2 if x < 13 else 0.8, p(G7_AK[ch][0]) + (12 if x == 13 else 0), 120)
        for k, x in enumerate(rol):
            v = 72 + 44 * k // (len(rol) - 1)
            a.n('snare', b, x, 0.45, TAK, v)
            if k % 2 == 0:
                a.n('kick', b, x, 0.45, TIM_H if k % 4 < 2 else TIM_L, v)


def gang9():
    gang7(herhaal=True, slag=True)


# 655: v9 = v7 met een nieuwe climax (Jordi over v8: "de climax is geen climax, meer een dud, de laatste 2 lijnen zijn wederom herhaling,
# het bouwt op naar iets en dan een paar wimpy drums"). Een melodie van acht maten zonder herhaling, op een akkoordenreeks in plaats van
# een opschuivend stukje; vol ensemble met koor, de 32sten-golven uit de intro, pauken met de tum mee; maat 8 hamert iedereen samen.
G7_AK.update({'Bb': ('Bb1', ('F3', 'Bb3', 'D4'), ('D5', 'Bb4', 'F4')), 'Eb': ('Bb1', ('Bb3', 'Eb4', 'G4'), ('Eb5', 'Bb4', 'G4'))})
K10 = [('Dm', 'D5:2 F5:2 A5:5 G5:1 F5:2 A5:4', 'A4:16'), ('Bb', 'Bb5:5 A5:2 F5:1 D5:4 F5:4', 'Bb4:16'),
       ('Gm', 'G5:7 A5:1 Bb5:2 A5:2 G5:4', 'D5:16'), ('A7b9', 'A5:5 G5:2 E5:1 C#5:2 E5:2 G5:4', 'C#5:16'),
       ('Dm', 'D6:5 C6:2 A5:1 F5:4 A5:4', 'D5:16'), ('Eb', 'Bb5:5 G5:2 Bb5:1 Eb6:8', 'Eb5:16'),
       ('Gm', 'D6:4 Bb5:1 D6:3 C6:1 Bb5:3 G5:1 A5:3', 'r:16')]
K10_WEG = {4: {('horn', 8)}, 5: {('horn', 8)}, 6: {('horn', 5), ('horn', 12), ('horn', 13)}}    # past niet op de GBA
K10_HAMER = (0, 1, 2, 4, 5, 7, 8, 9, 10, 12, 13)


def gang10_climax(a, K, motor, stoot, blok):
    for part in a.parts:                                   # adem: de laatste zestiende van de opbouw is stil
        a.parts[part] = [e for e in a.parts[part] if not (e[0] // BAR == K - 1 and e[0] % BAR >= 15 * S)]

    def golf(b, ch, op):
        """De 32sten-golf uit de intro op akkoordtonen, over twee octaven; stil op de pa."""
        t = sorted(p(x) for x in G7_AK[ch][2])
        trap = [n + 12 * o for o in (0, 1) for n in t] + [t[0] + 24, t[2] + 12]
        for k in range(32):
            if k // 2 not in (3, 6, 11, 14):
                n = trap[k % 8] if op else trap[7 - k % 8]
                a.n('blok1', b, k / 2, 0.42, n, 112 if k % 8 == 0 else 96)
                a.n('blok2', b, k / 2, 0.42, n - 12, 112 if k % 8 == 0 else 96)

    def grond(b, ch, vol):
        g = p(G7_AK[ch][0])
        for x in VRIJ:
            a.n('reese', b, x, 0.8, g + (12 if x in (2, 7, 10, 15) else 0), 118 if x % 4 == 0 else 100)
            a.n('tik', b, x, 0.4, 90, 100 if x % 4 == 2 else 72)
        for x in (0, 4, 8, 12) if vol else (4, 12):
            a.n('sub', b, x, 1.6, g, 122)
        for x in () if vol else (0, 8):                    # pauken en sub om en om: samen passen ze niet
            a.n('timp', b, x, 1.8, g + (12 if g < p('C2') else 0), 124)

    for i, (ch, tx, koor) in enumerate(K10):
        b = K + i
        de_maat(a, b, PA)
        golf(b, ch, i % 2 == 0)
        grond(b, ch, i >= 4)
        blok(b, ch, tx, 0, [('str', 0, 0), ('tpt', 1, 0)] + ([('horn', 0, -12)] if i >= 4 else []), 120, K10_WEG.get(i, ()))
        if i < 4:                                          # eerste helft koor, tweede helft de hoorn een octaaf onder de melodie
            seg(a, 'koor', b, koor, 1, 118, 0, 0.92)
        if i in (0, 4):
            a.n('links', b, 0, 6, CRASH, 100)
        if i in (3, 6):                                    # vulling: snare in 16en de volgende maat in
            for x, v in ((12, 96), (13, 104), (15, 112), (15.5, 116))[:3 if i == 3 else 4]:
                a.n('snare', b, x, 0.45, TAK, v)
    # maat 8: iedereen hamert hetzelfde ritme, drums en pauken mee; daarna een roffel de call and response in
    b = K + 7
    de_maat(a, b, PA)
    golf(b, 'A7b9', True)
    for k, x in enumerate(K10_HAMER):
        if x in (1, 2, 9, 10):
            a.n('timp', b, x, 0.9, p('A2'), 112)
        if x in (0, 4, 8, 12):
            a.n('sub', b, x, 1.6, p('A1'), 108)
        a.n('snare', b, x, 0.9, TAK, 98 + k)
        a.n('str', b, x, 0.9, p(('A5', 'A5', 'Bb5', 'C#6', 'C#6', 'E6', 'E6', 'C#6', 'E6', 'G6', 'E6')[k]), 118)
        a.n('tpt', b, x, 0.9, p(('C#5', 'C#5', 'E5', 'G5', 'G5', 'Bb5', 'Bb5', 'G5', 'Bb5', 'C#6', 'Bb5')[k]), 118)
    for x in (15, 15.5):
        a.n('snare', b, x, 0.45, TAK, 120)


def gang10():
    gang7(herhaal=True, finale=True)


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
SONGS = {'bossa': bossa, 'gang': gang, 'gang2': gang2, 'gang3': gang3, 'gang4': gang4, 'gang5': gang5, 'gang6': gang6, 'gang7': gang7, 'gang8': gang8, 'gang9': gang9, 'gang10': gang10, 'ritme': ritme, 'regen': regen}

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--los' in args:                                     # alleen tellen wat wegvalt
        STRICT = False
        args.remove('--los')
    for name in (args or SONGS):
        SONGS[name]()
